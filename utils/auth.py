'''Authentication utilities for API key protection'''

import os
from functools import wraps
from flask import request, Response

def require_api_key(f):
    """
    Decorator to protect endpoints with an API key.

    Checks for 'DATA-241-API-KEY' in the request headers and
    validates it against the 'DATA_241_API_KEY' environment variable.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key_host = os.environ.get("DATA_241_API_KEY")
        api_key_request = request.headers.get("DATA-241-API-KEY")

        if api_key_host and api_key_host == api_key_request:
            return f(*args, **kwargs)
        else:
            return Response(
                "API Key is missing or invalid.",
                status=401,
                headers={"Content-type": "text/html"},
            )
    return decorated_function