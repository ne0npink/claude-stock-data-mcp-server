"""Flask application entry point for the stock data API."""

import logging

from flask import Flask

from stock_app.api.v1.routes import register_v1_routes
from stock_app.api.v2.routes import register_v2_routes
from stock_app.api.v3.routes import register_v3_routes
from stock_app.api.v4.routes import register_v4_routes


def setup_logging():
    """Set up logging and return the custom logger."""
    logger = logging.getLogger("flask_app")
    if not logger.handlers:  # Prevent duplicate handlers
        logger.setLevel(logging.INFO)  # set level to track, can be overwritten
        handler = logging.StreamHandler()
        log_format = "%(asctime)s | %(levelname)s | %(message)s"
        formatter = logging.Formatter(log_format, datefmt="%Y-%m-%d %H:%M:%S")
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger


custom_logger = setup_logging()


def create_app() -> Flask:
    """Create and configure the Flask application.

    Returns:
        Flask: Configured Flask application instance

    """
    app = Flask(__name__)

    # Debug Level:
    logging_level = logging.DEBUG
    # Initialize logger
    app.logger = custom_logger  # Attach logger to Flask app
    app.logger.setLevel(logging_level)
    werkzeug_logger = logging.getLogger("werkzeug")
    werkzeug_logger.setLevel(logging_level)
    werkzeug_logger.handlers = []
    werkzeug_logger.addHandler(app.logger.handlers[0])

    # Register routes
    register_v1_routes(app)
    register_v2_routes(app)
    register_v3_routes(app)
    register_v4_routes(app)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
