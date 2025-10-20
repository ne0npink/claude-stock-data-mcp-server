"""Flask App for Part 2"""

from flask import Flask

from utils.auth import require_api_key
from utils.data import get_unique_stock_count_by_market, load_stock_data
from utils.responses import create_json_response

# Creating a Flask Application
app = Flask(__name__)

# Load stock data
stock_df = load_stock_data()


# API Endpoints
@app.route("/api/v1/row_count", methods=["GET"])
@require_api_key
def get_row_count():
    """Returns the total number of rows in the dataset."""
    count = len(stock_df)
    return create_json_response({"row_count": count})


@app.route("/api/v1/unique_nyse_stock_count", methods=["GET"])
@require_api_key
def get_unique_nyse_stock_count():
    """Returns the count of unique NYSE stocks."""
    count = get_unique_stock_count_by_market(stock_df, "NYSE")
    return create_json_response({"unique_nyse_stock_count": count})


@app.route("/api/v1/unique_nasdaq_stock_count", methods=["GET"])
@require_api_key
def get_unique_nasdaq_stock_count():
    """Returns the count of unique NASDAQ stocks."""
    count = get_unique_stock_count_by_market(stock_df, "NASDAQ")
    return create_json_response({"unique_nasdaq_stock_count": count})


# App Startup
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
