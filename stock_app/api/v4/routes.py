"""v4 API for backtesting trading strategies."""

from flask import Flask, Response, jsonify, request

from stock_app.route_utils.decorators import (
    log_request_response_time,
    require_api_key,
)
from stock_app.route_utils.query_utils_v4 import back_test

BASE_URL = "/api/v4"


def validate_back_test_request(data: dict) -> Response | None:
    """Validates the request body for the /back_test endpoint.

    Args:
        data: The JSON request body as a dictionary.

    Returns:
        A Flask Response object with a 400 error if validation fails,
        otherwise None.
    """
    required_fields = [
        "value_1",
        "value_2",
        "operator",
        "purchase_type",
        "start_date",
        "end_date",
    ]
    missing_fields = [field for field in required_fields if field not in data]
    if missing_fields:
        return jsonify(
            {"error": f"Missing required fields: {', '.join(missing_fields)}"}
        )

    if data.get("operator") not in ["LT", "LTE"]:
        return jsonify({"error": "Invalid operator. Must be 'LT' or 'LTE'."})

    if data.get("purchase_type") not in ["B", "S"]:
        return jsonify({"error": "Invalid purchase_type. Must be 'B' or 'S'."})

    return None


def register_v4_routes(app: Flask) -> None:
    """Registers v4 API routes with the Flask app."""

    @app.route(f"{BASE_URL}/back_test", methods=["POST"])
    @require_api_key
    @log_request_response_time
    def back_test_route() -> tuple[Response, int]:
        """Creates the POST /back_test endpoint.

        Returns the nominal value of a specific trading strategy based on
        the provided parameters in the request body.

        Request body schema:
        {
            "value_1" : "O1",
            "value_2" : "C1",
            "operator" : "LT" or "LTE",
            "purchase_type": "B" or "S",
            "start_date": "YYYY-MM-DD",
            "end_date": "YYYY-MM-DD"
        }

        Returns:
            A JSON response with the calculated return and number of
            observations, or an error message.
        """
        data = request.get_json()
        if not data:
            return jsonify({"error": "Missing JSON request body"}), 400

        error_response = validate_back_test_request(data)
        if error_response:
            return error_response, 400

        return back_test(
            value_1=data["value_1"],
            value_2=data["value_2"],
            operator=data["operator"],
            purchase_type=data["purchase_type"],
            start_date=data["start_date"],
            end_date=data["end_date"],
        )
