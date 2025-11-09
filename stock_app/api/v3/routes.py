"""v3 APIs for accounts and stock ownership."""

from flask import Response

from stock_app.route_utils.auth_utils import require_api_key
from stock_app.route_utils.query_utils_v3 import get_all_accounts

BASE_URL = "/api/v3"


def register_v3_routes(app) -> None:
    """Registers v3 API routes with the Flask app."""

    @app.route(f"{BASE_URL}/accounts", methods=["GET"])
    @require_api_key
    def get_accounts_route() -> tuple[Response, int]:
        """Creates the /accounts endpoint.

        Returns a JSON list of all accounts.
        """
        return get_all_accounts()
