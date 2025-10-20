"""Response helper functions for the Flask App"""

import json
from flask import Response


def create_json_response(data: dict, status_code: int = 200) -> Response:
    """Serializes a dictionary to a JSON response object."""
    json_data = json.dumps(data)
    return Response(
        response=json_data, status=status_code, mimetype="application/json"
    )