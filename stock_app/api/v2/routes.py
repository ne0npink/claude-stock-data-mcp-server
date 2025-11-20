"""v2 APIs for advanced stock data queries."""

from flask import Flask, Response

from stock_app.route_utils.decorators import (
    log_request_response_time,
    require_api_key,
)
from stock_app.route_utils.query_utils_v2 import (
    get_close_prices,
    get_high_low_prices,
    get_high_prices,
    get_low_prices,
    get_open_prices,
    get_row_count_by_year,
)

BASE_URL = "/api/v2"


def register_v2_routes(app: Flask) -> None:
    """Registers v2 API routes with the Flask app."""

    @app.route(f"{BASE_URL}/<int:year>", methods=["GET"])
    @require_api_key
    @log_request_response_time
    def get_row_count_by_year_route(year: int) -> tuple[Response, int]:
        """Creates the /get_row_count_by_year endpoint."""
        return get_row_count_by_year(year)

    @app.route(f"{BASE_URL}/open/<string:symbol>", methods=["GET"])
    @require_api_key
    @log_request_response_time
    def get_open_prices_route(symbol: str) -> tuple[Response, int]:
        """Returns all open prices for a symbol."""
        return get_open_prices(symbol)

    @app.route(f"{BASE_URL}/close/<string:symbol>", methods=["GET"])
    @require_api_key
    @log_request_response_time
    def get_close_prices_route(symbol: str) -> tuple[Response, int]:
        """Returns all close prices for a symbol."""
        return get_close_prices(symbol)

    @app.route(f"{BASE_URL}/high/<string:symbol>", methods=["GET"])
    @require_api_key
    @log_request_response_time
    def get_high_prices_route(symbol: str) -> tuple[Response, int]:
        """Returns all high prices for a symbol."""
        return get_high_prices(symbol)

    @app.route(f"{BASE_URL}/low/<string:symbol>", methods=["GET"])
    @require_api_key
    @log_request_response_time
    def get_low_prices_route(symbol: str) -> tuple[Response, int]:
        """Returns all low prices for a symbol."""
        return get_low_prices(symbol)

    @app.route(f"{BASE_URL}/high_low/<string:symbol>", methods=["GET"])
    @require_api_key
    @log_request_response_time
    def get_high_low_route(symbol: str) -> tuple[Response, int]:
        """Returns the daily high-low difference for a symbol."""
        return get_high_low_prices(symbol)
