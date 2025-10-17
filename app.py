from pathlib import Path
from zipfile import ZipFile
from flask import (
    Flask,
    request,
    Response
)
from utils.eda_2019 import load_zip

import os
import pandas as pd
import json

# Creating a Flask Application with default
# parameters and a name.
app = Flask(__name__)

# API Endpoints
@app.route('/api/v1/row_count', methods=['GET'])
def get_row_count():
    """Returns the total number of rows in the dataset."""
    api_key_host = os.environ.get('DATA_241_API_KEY', None)
    api_key_request = request.headers.get('DATA-241-API-KEY', None)
    
    count = len(stock_df)
    result = { 'row_count' : count}
    json_response = json.dumps(result)
    if api_key_request and api_key_host == api_key_request:
        return Response(response=json_response,
                    status=200,
                    mimetype='application/json')
    else:
        return Response("Api Key Mismatch", status=401,
                        headers={'Content-type': 'text/html'})

@app.route('/api/v1/unique_nyse_stock_count', methods=['GET'])
def get_unique_nyse_stock_count():
    """Returns the count of unique NYSE stocks."""
    api_key_host = os.environ.get('DATA_241_API_KEY', None)
    api_key_request = request.headers.get('DATA-241-API-KEY', None)

    if api_key_request and api_key_host == api_key_request:
        nyse_stocks = stock_df[stock_df['market'] == 'NYSE']
        count = nyse_stocks['Symbol'].nunique()
        result = { 'unique_nyse_stock_count' : int(count)}
        json_response = json.dumps(result)
        return Response(response=json_response,
                        status=200,
                        mimetype='application/json')
    else:
        return Response("Api Key Mismatch", status=401,
                        headers={'Content-type': 'text/html'})
    
@app.route('/api/v1/unique_nasdaq_stock_count', methods=['GET'])
def get_unique_nasdaq_stock_count():
    """Returns the count of unique NASDAQ stocks."""
    api_key_host = os.environ.get('DATA_241_API_KEY', None)
    api_key_request = request.headers.get('DATA-241-API-KEY', None)

    if api_key_request and api_key_host == api_key_request:
        nasdaq_stocks = stock_df[stock_df['market'] == 'NASDAQ']
        count = nasdaq_stocks['Symbol'].nunique()
        result = { 'unique_nasdaq_stock_count' : int(count)}
        json_response = json.dumps(result)
        return Response(response=json_response,
                        status=200,
                        mimetype='application/json')
    else:
        return Response("Api Key Mismatch", status=401,
                        headers={'Content-type': 'text/html'})

if __name__ == '__main__':
    # Load and concatenate NASDAQ and NYSE data
    stock_df = pd.concat(
        [
            load_zip("NASDAQ_2019.zip", "NASDAQ"),
            load_zip("NYSE_2019.zip", "NYSE"),
        ], ignore_index=True
    )
    
    app.run(host='0.0.0.0', port=5000)