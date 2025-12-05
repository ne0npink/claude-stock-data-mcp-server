""" v4 API for trading strategies."""

from flask import Response, request

from stock_app.route_utils.decorators import (
    log_request_response_time,
    require_api_key,
)
from stock_app.route_utils.query_utils_v4 import run_back_test

BASE_URL = "/api/v4"


def register_v4_routes(app) -> None:
    """Registers v4 API routes with the Flask app."""

    @app.route(f"{BASE_URL}/back_test", methods=["POST"])
    @require_api_key
    @log_request_response_time
    def back_test_route() -> tuple[Response, int]:
        """Handles the /back_test endpoint for POST requests.

        POST: 
            - Returns the nominal value of a specific trading strategy.
        """

        data = request.get_json()
        return run_back_test(data)
