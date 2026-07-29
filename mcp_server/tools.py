"""MCP tool definitions for Stock API.

This module contains all MCP tool functions, exposing your API endpoints
as tools that AI assistants can invoke asynchronously.
"""

import anyio
from fastmcp import FastMCP

from stock_app.data_utils.db_utils import execute_query, create_db_connection
from stock_app.route_utils.query_utils_v3 import check_account_exists, is_valid_trading_day
import stock_app.route_utils.query_utils_v4 as query_utils_v4

from models import (
    StockHolding,
    BackTestInput,
    ListAccountsResponse,
    CreateAccountResponse,
    AccountHoldingsResponse,
    AddStockResponse,
    AccountReturnResponse,
    BackTestResponse,
    JSONDict,
)

#Instantiate MCP
mcp = FastMCP("Stock MCP Server")


#Helper function to run blocking code async
async def run_sync(fn, *args, **kwargs):
    """Run a synchronous function in a thread pool."""
    return await anyio.to_thread.run_sync(lambda: fn(*args, **kwargs))


# MCP Tools
@mcp.tool()
async def get_row_count_by_year(year: int) -> JSONDict:
    """Return total row count for a given year from stock data."""
    def _sync_row_count(y: int) -> JSONDict:
        year_str = str(y)
        available_years = {row["year"] for row in execute_query("SELECT DISTINCT strftime('%Y', Date) as year FROM stocks")}
        if year_str not in available_years:
            raise ValueError(f"{y} is invalid year value")
        count = execute_query("SELECT COUNT(*) as count FROM stocks WHERE strftime('%Y', Date) = ?", (year_str,))[0]["count"]
        return {"year": y, "count": count}
    try:
        return await run_sync(_sync_row_count, year)
    except ValueError as ve:
        return {"error": str(ve)}
    except Exception as e: # noqa: E722
        return {"error": str(e)}

@mcp.tool()
async def list_accounts() -> ListAccountsResponse:
    """List all accounts."""
    def _sync_list_accounts() -> ListAccountsResponse:
        accounts = execute_query("SELECT id, name FROM accounts")
        return {"accounts": [{"account_id": a["id"], "name": a["name"]} for a in accounts]}
    return await run_sync(_sync_list_accounts)

@mcp.tool()
async def create_account(name: str) -> CreateAccountResponse:
    """Create a new account with the given name."""
    def _sync_create_account(n: str) -> CreateAccountResponse:
        if execute_query("SELECT id FROM accounts WHERE name = ?", (n,)):
            raise ValueError("Account name already exists")
        conn = create_db_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO accounts (name) VALUES (?)", (n,))
        conn.commit()
        account_id = cur.lastrowid
        conn.close()
        return {"account_id": account_id}
    try:
        return await run_sync(_sync_create_account, name)
    except ValueError as ve:
        return {"error": str(ve)}
    except Exception as e: # noqa: E722
        return {"error": str(e)}

@mcp.tool()
async def get_account_holdings(account_id: int) -> AccountHoldingsResponse:
    """Get account details with all stock holdings."""
    def _sync_get_account(aid: int) -> AccountHoldingsResponse:
        account_data = execute_query("SELECT id, name FROM accounts WHERE id = ?", (aid,))
        if not account_data:
            raise LookupError("Account not found")
        holdings_data = execute_query(
            "SELECT symbol, purchase_date, sale_date, number_of_shares FROM stocks_owned WHERE account_id = ?",
            (aid,),
        )
        return {
            "account_id": account_data[0]["id"],
            "name": account_data[0]["name"],
            "stock_holdings": holdings_data,
        }
    try:
        return await run_sync(_sync_get_account, account_id)
    except LookupError as le:
        return {"error": str(le)}
    except Exception as e: # noqa: E722
        return {"error": str(e)}

@mcp.tool()
async def add_stock_to_account(payload: StockHolding) -> AddStockResponse:
    """Add a stock holding to an account."""
    def _sync_add_stock(sh: StockHolding) -> AddStockResponse:
        if not check_account_exists(sh.account_id):
            raise LookupError("Account not found")
        if not is_valid_trading_day(sh.symbol, sh.purchase_date):
            raise ValueError("Invalid purchase_date: not a trading day")
        if not is_valid_trading_day(sh.symbol, sh.sale_date):
            raise ValueError("Invalid sale_date: not a trading day")
        conn = create_db_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO stocks_owned (account_id, symbol, purchase_date, sale_date, number_of_shares) VALUES (?, ?, ?, ?, ?)",
            (sh.account_id, sh.symbol, sh.purchase_date, sh.sale_date, sh.number_of_shares),
        )
        conn.commit()
        conn.close()
        return {"status": "created"}

    try:
        return await run_sync(_sync_add_stock, payload)
    except (LookupError, ValueError) as e:
        return {"error": str(e)}
    except Exception as e: # noqa: E722
        return {"error": str(e)}

@mcp.tool()
async def get_account_return(account_id: int) -> AccountReturnResponse:
    """Calculate return for an account across holdings."""
    def _sync_get_return(aid: int) -> AccountReturnResponse:
        if not check_account_exists(aid):
            raise LookupError("Account not found")
        holdings_data = execute_query(
            """
            SELECT 
                so.symbol,
                so.purchase_date,
                so.sale_date,
                so.number_of_shares,
                purchase.Open as purchase_price,
                sale.Close as sale_price
            FROM stocks_owned so
            LEFT JOIN stocks purchase 
                ON so.symbol = purchase.Symbol AND so.purchase_date = purchase.Date
            LEFT JOIN stocks sale 
                ON so.symbol = sale.Symbol AND so.sale_date = sale.Date
            WHERE so.account_id = ?
            """,
            (aid,),
        )
        total_return = sum(
            (h["sale_price"] - h["purchase_price"]) * h["number_of_shares"]
            for h in holdings_data
            if h.get("purchase_price") is not None and h.get("sale_price") is not None
        )
        return {"account_id": aid, "return": total_return}

    try:
        return await run_sync(_sync_get_return, account_id)
    except LookupError as le:
        return {"error": str(le)}
    except Exception as e:
        return {"error": str(e)} # noqa: E722

@mcp.tool()
async def run_back_test(payload: BackTestInput) -> BackTestResponse:
    """Run a v4 backtesting strategy."""
    def _sync_back_test(bt: BackTestInput) -> BackTestResponse:
        price_1 = query_utils_v4.parse_price_target(bt.value_1)
        price_2 = query_utils_v4.parse_price_target(bt.value_2)
        if not price_1 or not price_2:
            raise ValueError("Invalid price target provided")
        operator = bt.operator.upper()
        if operator not in query_utils_v4.VALID_OPERATORS:
            raise ValueError("Invalid operator. Must be 'LT' or 'LTE'.")
        purchase_type = bt.purchase_type.upper()
        if purchase_type not in query_utils_v4.VALID_PURCHASE_TYPES:
            raise ValueError("Invalid purchase_type. Must be 'B' or 'S'.")
        start_date_obj = query_utils_v4.validate_date_str(bt.start_date)
        end_date_obj = query_utils_v4.validate_date_str(bt.end_date)
        if start_date_obj > end_date_obj:
            raise ValueError("start_date must be on or before end_date.")
        query_utils_v4.ensure_backtest_indexes()
        if not query_utils_v4.is_trading_day(start_date_obj.isoformat()):
            raise ValueError("start_date is not a trading day")
        if not query_utils_v4.is_trading_day(end_date_obj.isoformat()):
            raise ValueError("end_date is not a trading day")
        trading_dates = query_utils_v4.get_trading_dates_in_range(
            start_date_obj.isoformat(), end_date_obj.isoformat()
        )
        if not trading_dates:
            raise ValueError("No trading days found in the provided range")

        total_return = 0.0
        total_observations = 0
        operator_symbol = query_utils_v4.VALID_OPERATORS[operator]

        for trading_date in trading_dates:
            date_return, num_obs = query_utils_v4._calculate_returns_for_date(
                trading_date, price_1, price_2, operator_symbol, purchase_type
            )
            total_return += date_return
            total_observations += num_obs

        return {"return": round(total_return, 2), "num_observations": total_observations}

    try:
        return await run_sync(_sync_back_test, payload)
    except ValueError as ve:
        return {"error": str(ve)}
    except Exception as e:
        return {"error": str(e)} # noqa: E722
