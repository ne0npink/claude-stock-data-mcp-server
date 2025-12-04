"""v3 APIs for accounts and stock ownership."""

from flask import Flask, Response, request

from stock_app.route_utils.decorators import (
    log_request_response_time,
    require_api_key,
)
from stock_app.route_utils.query_utils_v3 import (
    create_account,
    create_stock_holding,
    delete_account,
    delete_stock_holding,
    get_account_return,
    get_account_with_holdings,
    get_all_accounts,
    get_stock_holdings,
)

BASE_URL = "/api/v3"


def validate_stock_holding_fields(data: dict) -> tuple[Response, int] | None:
    """Validates required fields for stock holding operations.

    Args:
        data: Request data dictionary

    Returns:
        Error response tuple if validation fails, None if all fields valid.

    """
    if data.get("account_id") is None:
        return Response("Missing 'account_id' in request body", status=400)
    if not data.get("symbol"):
        return Response("Missing 'symbol' in request body", status=400)
    if not data.get("purchase_date"):
        return Response("Missing 'purchase_date' in request body", status=400)
    if not data.get("sale_date"):
        return Response("Missing 'sale_date' in request body", status=400)
    if data.get("number_of_shares") is None:
        return Response(
            "Missing 'number_of_shares' in request body", status=400
        )
    return None


def register_v3_routes(app: Flask) -> None:
    """Registers v3 API routes with the Flask app."""

    @app.route(f"{BASE_URL}/accounts", methods=["GET", "POST", "DELETE"])
    @require_api_key
    @log_request_response_time
    def accounts_route() -> tuple[Response, int]:
        """Handles the /accounts endpoint for GET, POST, and DELETE requests.

        GET:
            - Creates the GET /accounts endpoint.
            - Returns a JSON list of all accounts.

        POST:
            - Creates the POST /accounts endpoint.
            - Creates a new account with the name provided in request body.
            - Request body should have JSON: {'name': str}

        DELETE:
            - Creates the DELETE /accounts endpoint.
            - Deletes an account and all associated stocks.
            - Request body should have JSON: {'account_id': int}
        """
        if request.method == "GET":
            return get_all_accounts()

        data = request.get_json()

        if request.method == "POST":
            name = data.get("name")
            if not name:
                return Response("Missing 'name' in request body", status=400)
            return create_account(name)

        if request.method == "DELETE":
            account_id = data.get("account_id")
            if account_id is None:
                return Response(
                    "Missing 'account_id' in request body",
                    status=400,
                )
            return delete_account(int(account_id))

        return Response("Method not allowed", status=405)

    @app.route(f"{BASE_URL}/accounts/<int:account_id>", methods=["GET"])
    @require_api_key
    @log_request_response_time
    def get_account_details_route(account_id: int) -> tuple[Response, int]:
        """Creates the GET /accounts/<int> endpoint.

        Returns account details with all stock holdings.
        """
        return get_account_with_holdings(account_id)

    @app.route(f"{BASE_URL}/stocks/<string:symbol>", methods=["GET"])
    @require_api_key
    @log_request_response_time
    def get_stock_holdings_route(symbol: str) -> tuple[Response, int]:
        """Creates the GET /stocks/<symbol> endpoint.

        Returns all holdings for a specific stock across all accounts.
        """
        return get_stock_holdings(symbol)

    @app.route(f"{BASE_URL}/stocks", methods=["POST", "DELETE"])
    @require_api_key
    @log_request_response_time
    def stocks_route() -> tuple[Response, int]:
        """Handles the /stocks endpoint for creating or deleting holdings.

        POST:
            - Creates the POST /stocks endpoint.
            - Creates a new stock holding for an account.
            - Request body: {'account_id': int, 'symbol': str,
                            'purchase_date': str, 'sale_date': str,
                            'number_of_shares': int}

        DELETE:
            - Creates the DELETE /stocks endpoint.
            - Deletes a specific stock holding from an account.
            - Request body: {'account_id': int, 'symbol': str,
                            'purchase_date': str, 'sale_date': str,
                            'number_of_shares': int}
        """
        data = request.get_json()

        # Validate all required fields
        validation_error = validate_stock_holding_fields(data)
        if validation_error:
            return validation_error

        if request.method == "POST":
            return create_stock_holding(
                data["account_id"],
                data["symbol"],
                data["purchase_date"],
                data["sale_date"],
                data["number_of_shares"],
            )

        if request.method == "DELETE":
            return delete_stock_holding(
                data["account_id"],
                data["symbol"],
                data["purchase_date"],
                data["sale_date"],
                data["number_of_shares"],
            )

    @app.route(f"{BASE_URL}/accounts/return/<int:account_id>", methods=["GET"])
    @require_api_key
    @log_request_response_time
    def get_account_return_route(account_id: int) -> tuple[Response, int]:
        """Creates the GET /accounts/return/<int> endpoint.

        Returns the nominal return for an account across all holdings.
        """
        return get_account_return(account_id)
