"""v1 query utility functions"""

from flask import Response, jsonify

from stock_app.data_utils.db_utils import execute_query
from stock_app.route_utils.constants import TABLE_NAME


def get_row_count() -> tuple[Response, int]:
    """Returns the total number of rows in the dataset."""
    query = f"SELECT COUNT(*) as row_count FROM {TABLE_NAME}"
    data_list = execute_query(query)
    count = data_list[0]["row_count"]
    return jsonify({"row_count": count}), 200


def get_unique_stock_count_by_market(market: str) -> tuple[Response, int]:
    """Return the count of unique stocks for a given market.

    Args:
        market: Market name (e.g., 'NYSE', 'NASDAQ')

    Returns:
        JSON response with count and HTTP status code

    """
    query = f"""
        SELECT COUNT(DISTINCT Symbol) as count 
        FROM {TABLE_NAME} 
        WHERE market = ?
    """
    params = (market,)
    data_list = execute_query(query, params)
    count = data_list[0]["count"]
    key_name = f"unique_{market.lower()}_stock_count"
    return jsonify({key_name: count}), 200


def get_unique_nyse_stock_count() -> tuple[Response, int]:
    """Returns the count of unique NYSE stocks."""
    return get_unique_stock_count_by_market("NYSE")


def get_unique_nasdaq_stock_count() -> tuple[Response, int]:
    """Returns the count of unique NASDAQ stocks."""
    return get_unique_stock_count_by_market("NASDAQ")
