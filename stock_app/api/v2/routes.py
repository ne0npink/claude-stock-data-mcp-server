"""v2 APIs"""

from flask import jsonify, current_app
import pandas as pd

from stock_app.route_utils.auth_utils import require_api_key

BASE_URL = "/api/v2"


def get_row_count_by_year(year):
    """Returns the total row count for a specific year."""
    stock_df = current_app.stock_df
    available_years = set(stock_df['Date'].dt.year.unique())
    if year not in available_years:
        response = jsonify({"Error": f"{year} is invalid year value."}), 404
        return response
    else:
        year_count = len(stock_df[stock_df['Date'].dt.year == year])
        return jsonify({
            "year": year,
            "count": year_count
        }), 200
        
def build_symbol_response(symbol: str, processing_func, *args, **kwargs) -> pd.DataFrame:
    """Handles repeated logic across different endpoints."""
    stock_df = current_app.stock_df
    available_symbols = set(stock_df['Symbol'].str.upper().unique())
    # Check symbol validity.
    symbol_upper = symbol.upper()
    if symbol_upper not in available_symbols:
        return jsonify({"Error": f"Symbol '{symbol_upper}' not found."}), 404
    # Filter the main DataFrame once
    symbol_df = stock_df[stock_df['Symbol'].str.upper() == symbol_upper]
    data = processing_func(symbol_df, *args, **kwargs)
    price_info = data.to_dict('records')
    response_data = {}
    response_data['symbol'] = symbol_upper
    response_data['price_info'] = price_info

    return jsonify(response_data), 200

def process_single_column(symbol_df: pd.DataFrame, price_column: str) -> pd.DataFrame:
    """Processing function for single-column lookups (Open, Close, High, Low)"""
    price_key = price_column.lower()
    data = symbol_df[['Date', price_column]].sort_values(by='Date')
    data['date'] = data['Date'].dt.strftime('%Y-%m-%d')
    data = data.rename(columns={price_column: price_key})
    data = data[['date', price_key]]
    return data


def process_high_low(symbol_df: pd.DataFrame) -> pd.DataFrame:
    """Processing function for the High-Low calculation"""
    data = pd.DataFrame()
    data['high_low'] = symbol_df['High'] - symbol_df['Low']
    data['date'] = symbol_df['Date'].dt.strftime('%Y-%m-%d')
    data = data[['date', 'high_low']].sort_values(by='date')
    return data


def register_v2_routes(app):
    """Registers v2 API routes with the Flask app."""
    @app.route(f'{BASE_URL}/<int:year>', methods=['GET'])
    @require_api_key
    def get_row_count_by_year_route(year):
        """Creates the /get_row_count_by_year endpoint."""
        return get_row_count_by_year(year)
    
    @app.route(f"{BASE_URL}/open/<string:symbol>", methods=["GET"])
    @require_api_key
    def get_open_prices_route(symbol):
        """Returns all open prices for a symbol."""
        return build_symbol_response(symbol, process_single_column, 'Open')

    @app.route(f"{BASE_URL}/close/<string:symbol>", methods=["GET"])
    @require_api_key
    def get_close_prices_route(symbol):
        """Returns all close prices for a symbol."""
        return build_symbol_response(symbol, process_single_column, 'Close')
    
    @app.route(f"{BASE_URL}/high/<string:symbol>", methods=["GET"])
    @require_api_key
    def get_high_prices_route(symbol):
        """Returns all high prices for a symbol."""
        return build_symbol_response(symbol, process_single_column, 'High')

    @app.route(f"{BASE_URL}/low/<string:symbol>", methods=["GET"])
    @require_api_key
    def get_low_prices_route(symbol):
        """Returns all low prices for a symbol."""
        return build_symbol_response(symbol, process_single_column, 'Low')
    
    @app.route(f"{BASE_URL}/high_low/<string:symbol>", methods=["GET"])
    @require_api_key
    def get_high_low_route(symbol):
        """Returns the daily high-low difference for a symbol."""
        return build_symbol_response(symbol, process_high_low)

