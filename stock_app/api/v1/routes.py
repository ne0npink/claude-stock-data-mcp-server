"""v1 APIs"""
from flask import jsonify, Response
from typing import Tuple
from stock_app.data_utils.db_utils import execute_query
from stock_app.route_utils.auth_utils import require_api_key

TABLE_NAME = "stock_data"
BASE_URL = "/api/v1"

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
    

def register_v1_routes(app) -> None:
    """Registers v1 API routes with the Flask app."""
    @app.route(f'{BASE_URL}/row_count', methods=['GET'])
    @require_api_key
    def get_row_count_route() -> tuple[Response, int]:
        """Creates the /row_count endpoint."""
        return get_row_count()

    @app.route(f'{BASE_URL}/unique_nyse_stock_count', methods=['GET'])
    @require_api_key
    def get_unique_nyse_stock_count_route() -> tuple[Response, int]:
        """Creates the /unique_nyse_stock_count endpoint."""
        return get_unique_nyse_stock_count()
    
    @app.route(f'{BASE_URL}/unique_nasdaq_stock_count', methods=['GET'])
    @require_api_key
    def get_unique_nasdaq_stock_count_route() -> tuple[Response, int]:
        """Creates the /unique_nasdaq_stock_count endpoint."""
        return get_unique_nasdaq_stock_count()