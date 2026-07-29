"""v1 APIs for basic stock data queries."""

from flask import Response

from stock_app.route_utils.decorators import (
    log_request_response_time,
    require_api_key,
)
from stock_app.route_utils.query_utils_v1 import (
    get_row_count,
    get_unique_nasdaq_stock_count,
    get_unique_nyse_stock_count,
)

BASE_URL = "/api/v1"


def register_v1_routes(app) -> None:
    """Registers v1 API routes with the Flask app."""

    @app.route(f"{BASE_URL}/row_count", methods=["GET"])
    @require_api_key
    @log_request_response_time
    def get_row_count_route() -> tuple[Response, int]:
        """Creates the /row_count endpoint."""
        return get_row_count()

    @app.route(f"{BASE_URL}/unique_nyse_stock_count", methods=["GET"])
    @require_api_key
    @log_request_response_time
    def get_unique_nyse_stock_count_route() -> tuple[Response, int]:
        """Creates the /unique_nyse_stock_count endpoint."""
        return get_unique_nyse_stock_count()

    @app.route(f"{BASE_URL}/unique_nasdaq_stock_count", methods=["GET"])
    @require_api_key
    @log_request_response_time
    def get_unique_nasdaq_stock_count_route() -> tuple[Response, int]:
        """Creates the /unique_nasdaq_stock_count endpoint."""
        return get_unique_nasdaq_stock_count()
