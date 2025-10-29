"""v1 APIs"""

from flask import jsonify, current_app

from stock_app.route_utils.auth_utils import require_api_key

BASE_URL = "/api/v1"


def get_row_count():
    """Returns the total number of rows in the dataset."""
    stock_df = current_app.stock_df
    count = len(stock_df)
    return jsonify({"row_count": count}), 200


def get_unique_nyse_stock_count():
    """Returns the count of unique NYSE stocks."""
    stock_df = current_app.stock_df
    count = stock_df[stock_df["market"] == "NYSE"]["Symbol"].nunique()
    return jsonify({"unique_nyse_stock_count": count}), 200


def get_unique_nasdaq_stock_count():
    """Returns the count of unique NASDAQ stocks."""
    stock_df = current_app.stock_df
    count = stock_df[stock_df["market"] == "NASDAQ"]["Symbol"].nunique()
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