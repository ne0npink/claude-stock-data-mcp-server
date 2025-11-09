"""v3 APIs for accounts and stock ownership."""

from flask import Response, request

from stock_app.route_utils.auth_utils import require_api_key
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


def register_v3_routes(app) -> None:
    """Registers v3 API routes with the Flask app."""

    @app.route(f"{BASE_URL}/accounts", methods=["GET"])
    @require_api_key
    def get_accounts_route() -> tuple[Response, int]:
        """Creates the GET /accounts endpoint.

        Returns a JSON list of all accounts.
        """
        return get_all_accounts()

    @app.route(f"{BASE_URL}/accounts", methods=["POST"])
    @require_api_key
    def create_account_route() -> tuple[Response, int]:
        """Creates the POST /accounts endpoint.

        Creates a new account with the name provided in request body.
        Request body should have JSON: {'name': str}
        """
        data = request.get_json()
        name = data.get("name")

        if not name:
            return Response("Missing 'name' in request body", status=400)

        return create_account(name)

    @app.route(f"{BASE_URL}/accounts", methods=["DELETE"])
    @require_api_key
    def delete_account_route() -> tuple[Response, int]:
        """Creates the DELETE /accounts endpoint.

        Deletes an account and all associated stocks.
        Request body should have JSON: {'account_id': int}
        """
        data = request.get_json()
        account_id = data.get("account_id")

        if account_id is None:
            return Response("Missing 'account_id' in request body", status=400)

        return delete_account(account_id)

    @app.route(f"{BASE_URL}/accounts/<int:account_id>", methods=["GET"])
    @require_api_key
    def get_account_details_route(account_id: int) -> tuple[Response, int]:
        """Creates the GET /accounts/<int> endpoint.

        Returns account details with all stock holdings.
        """
        return get_account_with_holdings(account_id)

    @app.route(f"{BASE_URL}/stocks/<symbol>", methods=["GET"])
    @require_api_key
    def get_stock_holdings_route(symbol: str) -> tuple[Response, int]:
        """Creates the GET /stocks/<symbol> endpoint.

        Returns all holdings for a specific stock across all accounts.
        """
        return get_stock_holdings(symbol)

    @app.route(f"{BASE_URL}/stocks", methods=["POST"])
    @require_api_key
    def create_stock_holding_route() -> tuple[Response, int]:
        """Creates the POST /stocks endpoint.

        Creates a new stock holding for an account.
        Request body: {'account_id': int, 'symbol': str,
                       'purchase_date': str, 'sale_date': str,
                       'number_of_shares': int}
        """
        data = request.get_json()

        account_id = data.get("account_id")
        symbol = data.get("symbol")
        purchase_date = data.get("purchase_date")
        sale_date = data.get("sale_date")
        number_of_shares = data.get("number_of_shares")

        # Validate all required fields are present
        if account_id is None:
            return Response("Missing 'account_id' in request body", status=400)
        if not symbol:
            return Response("Missing 'symbol' in request body", status=400)
        if not purchase_date:
            return Response(
                "Missing 'purchase_date' in request body", status=400
            )
        if not sale_date:
            return Response("Missing 'sale_date' in request body", status=400)
        if number_of_shares is None:
            return Response(
                "Missing 'number_of_shares' in request body", status=400
            )

        return create_stock_holding(
            account_id, symbol, purchase_date, sale_date, number_of_shares
        )

    @app.route(f"{BASE_URL}/stocks", methods=["DELETE"])
    @require_api_key
    def delete_stock_holding_route() -> tuple[Response, int]:
        """Creates the DELETE /stocks endpoint.

        Deletes a specific stock holding from an account.
        Request body: {'account_id': int, 'symbol': str,
                       'purchase_date': str, 'sale_date': str,
                       'number_of_shares': int}
        """
        data = request.get_json()

        account_id = data.get("account_id")
        symbol = data.get("symbol")
        purchase_date = data.get("purchase_date")
        sale_date = data.get("sale_date")
        number_of_shares = data.get("number_of_shares")

        # Validate all required fields are present
        if account_id is None:
            return Response("Missing 'account_id' in request body", status=400)
        if not symbol:
            return Response("Missing 'symbol' in request body", status=400)
        if not purchase_date:
            return Response(
                "Missing 'purchase_date' in request body", status=400
            )
        if not sale_date:
            return Response("Missing 'sale_date' in request body", status=400)
        if number_of_shares is None:
            return Response(
                "Missing 'number_of_shares' in request body", status=400
            )

        return delete_stock_holding(
            account_id, symbol, purchase_date, sale_date, number_of_shares
        )

    @app.route(f"{BASE_URL}/accounts/return/<int:account_id>", methods=["GET"])
    @require_api_key
    def get_account_return_route(account_id: int) -> tuple[Response, int]:
        """Creates the GET /accounts/return/<int> endpoint.

        Returns the nominal return for an account across all holdings.
        """
        return get_account_return(account_id)
