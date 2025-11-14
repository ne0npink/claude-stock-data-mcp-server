"""v3 query utility functions for accounts and stock ownership."""

from flask import Response, jsonify

from stock_app.data_utils.db_utils import (
    create_db_connection,
    execute_query,
)
from stock_app.route_utils.constants import TABLE_NAME


def _check_account_exists(account_id: int) -> bool:
    """Checks if an account exists in the database.

    Args:
        account_id: The ID of the account to check

    Returns:
        True if the account exists, False otherwise.

    """
    query = "SELECT id FROM accounts WHERE id = ?"
    result = execute_query(query, (account_id,))
    return bool(result)


def _is_valid_trading_day(symbol: str, date: str) -> bool:
    """Checks if a symbol-date combination exists in stock_data.

    Args:
        symbol: The stock symbol
        date: The date in Y-m-d format

    Returns:
        True if the symbol-date combination exists, False otherwise.

    """
    query = f"""
        SELECT COUNT(*) as count 
        FROM {TABLE_NAME} 
        WHERE Date = ? AND Symbol = ?
    """
    result = execute_query(query, (date, symbol))
    return result[0]["count"] > 0


def get_all_accounts() -> tuple[Response, int]:
    """Returns a list of all accounts.

    Returns:
        JSON response with list of accounts and HTTP status code 200.
        Each account has format: {'account_id': int, 'name': str}
        Returns empty list if no accounts exist.

    """
    query = "SELECT id, name FROM accounts"
    data_list = execute_query(query)

    # Transform database column names to match API spec
    accounts = [
        {"account_id": account["id"], "name": account["name"]}
        for account in data_list
    ]

    return jsonify(accounts), 200


def create_account(name: str) -> tuple[Response, int]:
    """Creates a new account with the given name.

    Args:
        name: The name for the new account

    Returns:
        JSON response with account_id and HTTP status code.
        Returns 201 if account created successfully.
        Returns 409 if account name already exists.

    """
    # Check if account with this name already exists
    check_query = "SELECT id FROM accounts WHERE name = ?"
    existing = execute_query(check_query, (name,))

    if existing:
        return jsonify({"error": "Account name already exists"}), 409

    # Create new account
    conn = create_db_connection()
    cursor = conn.cursor()

    insert_query = "INSERT INTO accounts (name) VALUES (?)"
    cursor.execute(insert_query, (name,))
    conn.commit()

    # Get the ID of the newly created account
    account_id = cursor.lastrowid
    conn.close()

    return jsonify({"account_id": account_id}), 201


def delete_account(account_id: int) -> tuple[Response, int]:
    """Deletes an account and all associated stocks.

    Args:
        account_id: The ID of the account to delete

    Returns:
        JSON response with account_id and HTTP status code.
        Returns 204 if account deleted successfully.
        Returns 404 if account does not exist.

    """
    # Check if account exists
    if not _check_account_exists(account_id):
        return jsonify({"error": "Account not found"}), 404

    # Delete account and associated stocks
    conn = create_db_connection()
    cursor = conn.cursor()

    # First delete all stocks owned by this account
    delete_stocks_query = "DELETE FROM stocks_owned WHERE account_id = ?"
    cursor.execute(delete_stocks_query, (account_id,))

    # Then delete the account
    delete_account_query = "DELETE FROM accounts WHERE id = ?"
    cursor.execute(delete_account_query, (account_id,))

    conn.commit()
    conn.close()

    return jsonify({"account_id": account_id}), 204


def get_account_with_holdings(account_id: int) -> tuple[Response, int]:
    """Returns account details with all stock holdings.

    Args:
        account_id: The ID of the account to retrieve

    Returns:
        JSON response with account details and stock holdings.
        Returns 200 if account exists.
        Returns 404 if account does not exist.

    """
    # Check if account exists and get account details
    account_query = "SELECT id, name FROM accounts WHERE id = ?"
    account_data = execute_query(account_query, (account_id,))

    if not account_data:
        return jsonify({"error": "Account not found"}), 404

    account = account_data[0]

    # Get all stock holdings for this account
    holdings_query = """
        SELECT symbol, purchase_date, sale_date, number_of_shares
        FROM stocks_owned
        WHERE account_id = ?
    """
    holdings_data = execute_query(holdings_query, (account_id,))

    # Build response
    response = {
        "account_id": account["id"],
        "name": account["name"],
        "stock_holdings": holdings_data,
    }

    return jsonify(response), 200


def get_stock_holdings(symbol: str) -> tuple[Response, int]:
    """Returns all holdings for a specific stock across all accounts.

    Args:
        symbol: The stock symbol to query

    Returns:
        JSON response with symbol and list of holdings.
        Returns 200 always (empty list if no holdings).

    """
    # Get all holdings for this symbol across all accounts
    holdings_query = """
        SELECT account_id, purchase_date, sale_date, number_of_shares
        FROM stocks_owned
        WHERE symbol = ?
    """
    holdings_data = execute_query(holdings_query, (symbol,))

    # Build response
    response = {"symbol": symbol, "holdings": holdings_data}

    return jsonify(response), 200


def create_stock_holding(
    account_id: int,
    symbol: str,
    purchase_date: str,
    sale_date: str,
    number_of_shares: int,
) -> tuple[Response, int]:
    """Creates a new stock holding for an account.

    Args:
        account_id: The ID of the account
        symbol: The stock symbol
        purchase_date: Purchase date in Y-m-d format
        sale_date: Sale date in Y-m-d format
        number_of_shares: Number of shares

    Returns:
        Empty response with HTTP status code.
        Returns 201 if stock holding created successfully.
        Returns 400 if purchase_date or sale_date is not a valid trading day.
        Returns 404 if account does not exist.

    """
    # Check if account exists
    if not _check_account_exists(account_id):
        return jsonify({"error": "Account not found"}), 404

    # Check if purchase_date is a valid trading day
    if not _is_valid_trading_day(symbol, purchase_date):
        return (
            jsonify({"error": "Invalid purchase_date: not a trading day"}),
            400,
        )

    # Check if sale_date is a valid trading day
    if not _is_valid_trading_day(symbol, sale_date):
        return (
            jsonify({"error": "Invalid sale_date: not a trading day"}),
            400,
        )

    # Insert the stock holding
    conn = create_db_connection()
    cursor = conn.cursor()

    insert_query = """
        INSERT INTO stocks_owned 
        (account_id, symbol, purchase_date, sale_date, number_of_shares)
        VALUES (?, ?, ?, ?, ?)
    """
    cursor.execute(
        insert_query,
        (account_id, symbol, purchase_date, sale_date, number_of_shares),
    )
    conn.commit()
    conn.close()

    return jsonify({}), 201


def delete_stock_holding(
    account_id: int,
    symbol: str,
    purchase_date: str,
    sale_date: str,
    number_of_shares: int,
) -> tuple[Response, int]:
    """Deletes a specific stock holding from an account.

    Args:
        account_id: The ID of the account
        symbol: The stock symbol
        purchase_date: Purchase date in Y-m-d format
        sale_date: Sale date in Y-m-d format
        number_of_shares: Number of shares

    Returns:
        Empty response with HTTP status code.
        Returns 204 if stock holding deleted successfully.
        Returns 404 if no matching holding found.

    """
    # Check if the exact holding exists
    check_query = """
        SELECT COUNT(*) as count
        FROM stocks_owned
        WHERE account_id = ? 
        AND symbol = ? 
        AND purchase_date = ? 
        AND sale_date = ?
        AND number_of_shares = ?
    """
    result = execute_query(
        check_query,
        (account_id, symbol, purchase_date, sale_date, number_of_shares),
    )

    if result[0]["count"] == 0:
        return jsonify({"error": "Stock holding not found"}), 404

    # Delete the stock holding (deletes only one matching row)
    conn = create_db_connection()
    cursor = conn.cursor()

    delete_query = """
        DELETE FROM stocks_owned
        WHERE rowid = (
            SELECT rowid FROM stocks_owned
            WHERE account_id = ? 
            AND symbol = ? 
            AND purchase_date = ? 
            AND sale_date = ?
            AND number_of_shares = ?
            LIMIT 1
        )
    """
    cursor.execute(
        delete_query,
        (account_id, symbol, purchase_date, sale_date, number_of_shares),
    )
    conn.commit()
    conn.close()

    return jsonify({}), 204


def get_account_return(account_id: int) -> tuple[Response, int]:
    """Calculates the nominal return for an account across all holdings.

    Args:
        account_id: The ID of the account

    Returns:
        JSON response with account_id and return value.
        Returns 200 if account exists.
        Returns 404 if account does not exist.

    """
    # Check if account exists
    if not _check_account_exists(account_id):
        return jsonify({"error": "Account not found"}), 404

    # Get all stock holdings for this account with price data
    holdings_query = f"""
        SELECT 
            so.symbol,
            so.purchase_date,
            so.sale_date,
            so.number_of_shares,
            purchase.Open as purchase_price,
            sale.Close as sale_price
        FROM stocks_owned so
        LEFT JOIN {TABLE_NAME} purchase 
            ON so.symbol = purchase.Symbol 
            AND so.purchase_date = purchase.Date
        LEFT JOIN {TABLE_NAME} sale 
            ON so.symbol = sale.Symbol 
            AND so.sale_date = sale.Date
        WHERE so.account_id = ?
    """
    holdings_data = execute_query(holdings_query, (account_id,))

    # Calculate total return
    total_return = 0.0
    for holding in holdings_data:
        if holding["purchase_price"] and holding["sale_price"]:
            profit_per_share = (
                holding["sale_price"] - holding["purchase_price"]
            )
            total_return += profit_per_share * holding["number_of_shares"]

    response = {"account_id": account_id, "return": total_return}

    return jsonify(response), 200
