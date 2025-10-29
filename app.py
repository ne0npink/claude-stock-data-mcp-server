"""Flask App for Part 2"""

from flask import Flask
from stock_app.api.v1.routes import register_v1_routes
from stock_app.api.v2.routes import register_v2_routes
from stock_app.data_utils.loading_utils import load_stock_data

# Load the data once
stock_df = load_stock_data()

def create_app():
    app = Flask(__name__)
    
    # Attach loaded data to the app
    app.stock_df = stock_df
    # Register routes
    register_v1_routes(app)
    register_v2_routes(app)
    
    return app

app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
