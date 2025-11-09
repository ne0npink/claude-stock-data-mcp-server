"""v3 query utility functions for accounts and stock ownership."""

from flask import Response, jsonify

from stock_app.data_utils.db_utils import execute_query


def get_all_accounts() -> tuple[Response, int]:
    """Returns a list of all accounts.

    Returns:
        JSON response with list of accounts and HTTP status code 200.
        Each account has format: {'account_id': int, 'name': str}
        Returns empty list if no accounts exist.

    """
    query = "SELECT id, name FROM accounts"
    data_list = execute_query(query)

    # Transform database column names to match API spec
    accounts = [
        {"account_id": account["id"], "name": account["name"]}
        for account in data_list
    ]

    return jsonify(accounts), 200
