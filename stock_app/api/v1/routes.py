"""v1 APIs"""

from flask import jsonify

from stock_app.auth_utils.auth import require_api_key
from stock_app.data_utils.data import get_unique_stock_count_by_market, load_stock_data

BASE_URL = "/api/v1"
stock_df = load_stock_data()


def get_row_count():
    """Returns the total number of rows in the dataset."""
    count = len(stock_df)
    return jsonify({"row_count": count}), 200


def get_unique_nyse_stock_count():
    """Returns the count of unique NYSE stocks."""
    count = get_unique_stock_count_by_market(stock_df, "NYSE")
    return jsonify({"unique_nyse_stock_count": count}), 200


def get_unique_nasdaq_stock_count():
    """Returns the count of unique NASDAQ stocks."""
    count = get_unique_stock_count_by_market(stock_df, "NASDAQ")
    return jsonify({"unique_nasdaq_stock_count": count}), 200
    

def register_v1_routes(app):
    """Registers v1 API routes with the Flask app."""
    @app.route(f'{BASE_URL}/row_count', methods=['GET'])
    @require_api_key
    def get_row_count_route():
        """Creates the /row_count endpoint."""
        return get_row_count()

    @app.route(f'{BASE_URL}/unique_nyse_stock_count', methods=['GET'])
    @require_api_key
    def get_unique_nyse_stock_count_route():
        """Creates the /unique_nyse_stock_count endpoint."""
        return get_unique_nyse_stock_count()
    
    @app.route(f'{BASE_URL}/unique_nasdaq_stock_count', methods=['GET'])
    @require_api_key
    def get_unique_nasdaq_stock_count_route():
        """Creates the /unique_nasdaq_stock_count endpoint."""
        return get_unique_nasdaq_stock_count()