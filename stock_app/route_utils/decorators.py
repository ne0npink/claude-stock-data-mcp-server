"""Authentication and logging decorators for API protection and monitoring."""

import logging
import os
import time
from functools import wraps

from flask import Response, request

custom_logger = logging.getLogger("flask_app")


def require_api_key(f):
    """Decorator to protect endpoints with an API key.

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


def log_request_response_time(f):
    """Wrapper to log all requests times."""

    @wraps(f)
    def decorated_function(*args, **kwargs):
        start_time = time.time()
        custom_logger.info(
            "Request received: %s %s", request.method, request.path
        )

        response = f(*args, **kwargs)
        try:
            status_code = response[1]
        except (TypeError, IndexError):
            status_code = response.status_code
        # Convert to milliseconds
        execution_time = (time.time() - start_time) * 1000
        custom_logger.info(
            "Response: %s - %s - Execution time: %.2fms",
            status_code,
            request.path,
            execution_time,
        )
        return response

    return decorated_function
