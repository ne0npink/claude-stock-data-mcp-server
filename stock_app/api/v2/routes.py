"""v2 APIs"""

from flask import jsonify

from stock_app.route_utils.auth_utils import require_api_key
from stock_app.data_utils.loading_utils import load_stock_data

BASE_URL = "/api/v2"
stock_df = load_stock_data()

available_years = set(stock_df['Date'].dt.year.unique())
available_symbols = set(stock_df['Symbol'].str.upper().unique())

def get_row_count_by_year(year):
    """Returns the total row count for a specific year."""
    if year not in available_years:
        response = jsonify({"Error": f"{year} is invalid year value."}), 404
        return response
    else:
        year_count = len(stock_df[stock_df['Date'].dt.year == year])
        return jsonify({
            "year": year,
            "count": year_count
        }), 200
        
def get_symbol_price_data(symbol, price_column, stock_df=stock_df, available_symbols=available_symbols):
    """ stock_df (pd.DataFrame): The complete stock data.
        available_symbols (set): A set of all valid uppercase symbols for fast 404 checks.
        symbol (str): The stock symbol from the URL.
        price_column (str): The name of the column in the DataFrame (e.g., "Open", "Close").
        price_key (str): The key to use in the output JSON (e.g., "open", "close").
    """
    symbol_upper = symbol.upper()
    price_key = price_column.lower()
    
    if symbol_upper not in available_symbols:
        return jsonify({"Error": f"Symbol '{symbol_upper}' not found."}), 404

    symbol_df = stock_df[stock_df['Symbol'].str.upper() == symbol_upper]
    data = symbol_df[['Date', price_column]].sort_values(by='Date')
    data['Date'] = data['Date'].dt.strftime('%Y-%m-%d')
    
    data = data.rename(columns={price_column:price_key, 'Date':'date'})
    data = data[['date', price_key]]
    price_info = data.to_dict('records')

    return jsonify({'symbol': symbol_upper, 'price_info': price_info}), 200
    

def register_v2_routes(app):
    """Registers v2 API routes with the Flask app."""
    @app.route(f'{BASE_URL}/<int:year>', methods=['GET'])
    @require_api_key
    def get_row_count_by_year_route(year):
        """Creates the /get_row_count_by_year endpoint."""
        return get_row_count_by_year(year)
    
    @app.route("/api/v2/open/<string:symbol>", methods=["GET"])
    @require_api_key
    def get_open_prices_route(symbol):
        """Returns all open prices for a symbol."""
        return get_symbol_price_data(symbol, price_column='Open')

    @app.route("/api/v2/close/<string:symbol>", methods=["GET"])
    @require_api_key
    def get_close_prices_route(symbol):
        """Returns all close prices for a symbol."""
        return get_symbol_price_data(symbol, price_column='Close')

    @app.route("/api/v2/high/<string:symbol>", methods=["GET"])
    @require_api_key
    def get_high_prices_route(symbol):
        """Returns all high prices for a symbol."""
        return get_symbol_price_data(symbol, price_column='High')

    @app.route("/api/v2/low/<string:symbol>", methods=["GET"])
    @require_api_key
    def get_low_prices_route(symbol):
        """Returns all low prices for a symbol."""
        return get_symbol_price_data(symbol, price_column='Low')

