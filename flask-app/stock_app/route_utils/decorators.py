"""Authentication and logging decorators for API protection and monitoring."""

import logging
import os
import time
from functools import wraps

from flask import Response, request

logger = logging.getLogger("flask_app")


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
            # Log a warning for incorrect/missing API key
            logger.warning(
                "Unauthorized attempt to %s %s: Check API Key.",
                request.method,
                request.path,
            )
            return Response(
                "API Key is missing or invalid.",
                status=401,
                headers={"Content-type": "text/html"},
            )

    return decorated_function


def log_request_response_time(f):
    """Wrapper to log all requests and responses."""

    @wraps(f)
    def decorated_function(*args, **kwargs):
        start_time = time.time()
        # Log request details at DEBUG level
        logger.debug(
            "Request: %s %s - Headers: %s - Body: %s",
            request.method,
            request.path,
            dict(request.headers),
            request.get_data(as_text=True),
        )

        response = f(*args, **kwargs)

        # After the function call, extract details for logging
        response_body = ""
        status_code = 500  # Default for safety

        if isinstance(response, tuple):
            status_code = response[1]
            actual_response_obj = response[0]
        else:
            status_code = response.status_code
            actual_response_obj = response

        if hasattr(actual_response_obj, "get_data"):
            response_body = actual_response_obj.get_data(as_text=True)

        execution_time = (time.time() - start_time) * 1000

        log_message = (
            "Response: %s %s - Status: %s - Execution time: %.2fms - Body: %s"
        )
        log_args = (
            request.method,
            request.path,
            status_code,
            execution_time,
            response_body.strip(),
        )

        # Conditional logging based on status code
        sucessful = (200, 300)
        if sucessful[0] <= status_code < sucessful[1]:
            logger.debug(log_message, *log_args)
        else:
            logger.info(log_message, *log_args)

        return response

    return decorated_function
