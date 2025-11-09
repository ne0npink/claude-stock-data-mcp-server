"""Flask application entry point for the stock data API."""

from flask import Flask

from stock_app.api.v1.routes import register_v1_routes
from stock_app.api.v2.routes import register_v2_routes
from stock_app.api.v3.routes import register_v3_routes


def create_app() -> Flask:
    """Create and configure the Flask application.

    Returns:
        Flask: Configured Flask application instance

    """
    app = Flask(__name__)
    # Register routes
    register_v1_routes(app)
    register_v2_routes(app)
    register_v3_routes(app)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
