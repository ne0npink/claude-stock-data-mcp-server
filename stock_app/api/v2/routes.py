"""v2 APIs"""

from flask import Flask, jsonify, Response
from typing import Tuple

from stock_app.route_utils.auth_utils import require_api_key
from stock_app.data_utils.loading_utils import execute_query


BASE_URL = "/api/v2"
TABLE_NAME = "stock_data"


def check_symbol_exists(symbol: str) -> bool:
    """Checks if a symbol exists in the database."""
    query = f"SELECT 1 FROM {TABLE_NAME} WHERE Symbol = ? LIMIT 1"
    params = (symbol.upper(),)
    return bool(execute_query(query, params))

def build_symbol_price_response(symbol: str, select_clause: str) -> tuple[Response, int]:
    """
    Generic helper to build price-related JSON responses for a symbol.
    Handles symbol checking, query execution, and JSON formatting.
    """
    symbol_upper = symbol.upper()
    if not check_symbol_exists(symbol_upper):
        return jsonify({"Error": f"Symbol '{symbol_upper}' not found."}), 404
        
    query = f"""
        SELECT {select_clause} 
        FROM {TABLE_NAME} 
        WHERE Symbol = ? 
        ORDER BY Date
    """
    params = (symbol_upper,)
    price_info = execute_query(query, params)
    
    return jsonify({
        "symbol": symbol_upper,
        "price_info": price_info
    }), 200
    

def get_row_count_by_year(year: int) -> tuple[Response, int]:
    """Returns the total row count for a specific year."""
    year_str = str(year)
    year_check_query = f"SELECT DISTINCT strftime('%Y', Date) as year FROM {TABLE_NAME}"
    available_years = {row['year'] for row in execute_query(year_check_query)}
   
    if year_str not in available_years:
        return jsonify({"Error": f"{year} is invalid year value."}), 404
    query = f"""
        SELECT COUNT(*) as count 
        FROM {TABLE_NAME} 
        WHERE strftime('%Y', Date) = ?
    """
    params = (year_str,)
    data_list = execute_query(query, params)
    count = data_list[0]['count']
    return jsonify({
        "year": year,
        "count": count
    }), 200
    

def get_open_prices(symbol: str) -> tuple[Response, int]:
    """Returns all open prices for a symbol."""
    return build_symbol_price_response(symbol, "Date as date, Open as open")

def get_close_prices(symbol: str) -> tuple[Response, int]:
    """Returns all close prices for a symbol."""
    return build_symbol_price_response(symbol, "Date as date, Close as close")

def get_high_prices(symbol: str) -> tuple[Response, int]:
    """Returns all high prices for a symbol."""
    return build_symbol_price_response(symbol, "Date as date, High as high")

def get_low_prices(symbol: str) -> tuple[Response, int]:
    """Returns all low prices for a symbol."""
    return build_symbol_price_response(symbol, "Date as date, Low as low")

def get_high_low_prices(symbol: str) -> tuple[Response, int]:
    """Returns the daily high-low difference for a symbol."""
    return build_symbol_price_response(symbol, "Date as date, (High - Low) as high_low")


def register_v2_routes(app: Flask) -> None:
    """Registers v2 API routes with the Flask app."""
    @app.route(f'{BASE_URL}/<int:year>', methods=['GET'])
    @require_api_key
    def get_row_count_by_year_route(year: int) -> tuple[Response, int]:
        """Creates the /get_row_count_by_year endpoint."""
        return get_row_count_by_year(year)
    
    @app.route(f"{BASE_URL}/open/<string:symbol>", methods=["GET"])
    @require_api_key
    def get_open_prices_route(symbol: str) -> tuple[Response, int]:
        """Returns all open prices for a symbol."""
        return get_open_prices(symbol)

    @app.route(f"{BASE_URL}/close/<string:symbol>", methods=["GET"])
    @require_api_key
    def get_close_prices_route(symbol: str) -> tuple[Response, int]:
        """Returns all close prices for a symbol."""
        return get_close_prices(symbol)
    
    @app.route(f"{BASE_URL}/high/<string:symbol>", methods=["GET"])
    @require_api_key
    def get_high_prices_route(symbol: str) -> tuple[Response, int]:
        """Returns all high prices for a symbol."""
        return get_high_prices(symbol)

    @app.route(f"{BASE_URL}/low/<string:symbol>", methods=["GET"])
    @require_api_key
    def get_low_prices_route(symbol: str) -> tuple[Response, int]:
        """Returns all low prices for a symbol."""
        return get_low_prices(symbol)
    
    @app.route(f"{BASE_URL}/high_low/<string:symbol>", methods=["GET"])
    @require_api_key
    def get_high_low_route(symbol: str) -> tuple[Response, int]:
        """Returns the daily high-low difference for a symbol."""
        return get_high_low_prices(symbol)