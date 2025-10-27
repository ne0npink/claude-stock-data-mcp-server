"""v2 APIs"""

from flask import jsonify

from stock_app.auth_utils.auth import require_api_key
from stock_app.data_utils.data import get_unique_stock_count_by_market, load_stock_data

BASE_URL = "/api/v2"
stock_df = load_stock_data()
# Calculate the available years once at startup.
available_years = set(stock_df['Date'].dt.year.unique())


def get_row_count_by_year(year):
    """Returns the total row count for a specific year."""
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
    

def register_v2_routes(app):
    """Registers v2 API routes with the Flask app."""
    @app.route(f'{BASE_URL}/<int:year>', methods=['GET'])
    @require_api_key
    def get_row_count_by_year_route(year):
        """Creates the /get_row_count_by_year endpoint."""
        return get_row_count_by_year(year)