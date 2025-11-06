"""v1 query utility functions"""

import sqlite3
from flask import jsonify, Response
from typing import Tuple
from stock_app.data_utils.loading_utils import execute_query

TABLE_NAME = "stock_data"

def get_row_count() -> tuple[Response, int]:
    """Returns the total number of rows in the dataset."""
    query = f"SELECT COUNT(*) as row_count FROM {TABLE_NAME}"
    data_list = execute_query(query)
    count = data_list[0]['row_count']
    return jsonify({"row_count": count}), 200


def get_unique_nyse_stock_count() -> tuple[Response, int]:
    """Returns the count of unique NYSE stocks."""
    query = f"""
        SELECT COUNT(DISTINCT Symbol) as nyse_count 
        FROM {TABLE_NAME} 
        WHERE market = ?
    """
    params = ("NYSE",)
    data_list = execute_query(query, params)
    count = data_list[0]['nyse_count']
    return jsonify({"unique_nyse_stock_count": count}), 200


def get_unique_nasdaq_stock_count() -> tuple[Response, int]:
    """Returns the count of unique NASDAQ stocks."""
    query = f"""
        SELECT COUNT(DISTINCT Symbol) as nasdaq_count 
        FROM {TABLE_NAME} 
        WHERE market = ?
    """
    params = ("NASDAQ",)
    data_list = execute_query(query, params)
    count = data_list[0]['nasdaq_count']
    return jsonify({"unique_nasdaq_stock_count": count}), 200