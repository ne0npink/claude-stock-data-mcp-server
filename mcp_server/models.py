"""
Type aliases and Pydantic models for MCP Stock Server.

This module defines input schemas (Pydantic models) and output
type aliases for all MCP tools exposed by the Stock API server.
"""

from typing import Any
from pydantic import BaseModel, Field

JSONDict = dict[str, Any]

class StockHolding(BaseModel):
    """Input for adding a stock to an account (v3 API)."""
    account_id: int = Field(..., ge=1)
    symbol: str = Field(..., min_length=1, description="Ticker symbol")
    purchase_date: str = Field(..., description="Purchase date as 'YYYY-MM-DD'")
    sale_date: str = Field(..., description="Sale date as 'YYYY-MM-DD'")
    number_of_shares: int = Field(..., ge=1, description="Number of shares purchased")

class BackTestInput(BaseModel):
    """Input for backtesting strategy (v4 API)."""
    value_1: str = Field(..., description="First price target, e.g. 'O1' or 'C3'")
    value_2: str = Field(..., description="Second price target, e.g. 'C2'")
    operator: str = Field(..., description="Comparison operator: 'LT' or 'LTE'")
    purchase_type: str = Field(..., description="'B' for buy, 'S' for short sell")
    start_date: str = Field(..., description="Start date in 'YYYY-MM-DD' format")
    end_date: str = Field(..., description="End date in 'YYYY-MM-DD' format")


ListAccountsResponse = dict[str, list[dict[str, Any]]]
CreateAccountResponse = dict[str, int]
AccountHoldingsResponse = dict[str, Any]  #{"account_id": int, "name": str, "stock_holdings": [...]}
AddStockResponse = dict[str, str]  #{"status": "created"}
AccountReturnResponse = dict[str, float | int]  #{"account_id": int, "return": float}
BackTestResponse = dict[str, float | int]  #{"return": float, "num_observations": int}
