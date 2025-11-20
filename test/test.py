"""Tests for the Flask application."""

import os
import sys
from pathlib import Path

import pytest
from jsonschema import validate

# Add the src directory to the Python path so we can import the app
sys.path.append(str(Path(__file__).parent.parent.resolve()))

from flask_app import create_app  # noqa E402

ACCOUNT_ID = None


@pytest.fixture
def app():
    """Create and configure a test instance of the application."""
    app = create_app()
    app.config.update(
        {
            "TESTING": True,
            # Add any test-specific configuration here
        }
    )
    return app


@pytest.fixture
def client(app):
    """Create a test client for the app."""
    return app.test_client()


@pytest.fixture
def api_key():
    """Returns the API key from the environment"""
    return os.environ.get("DATA_241_API_KEY")


def test_app_exists(app):
    """Test that the app exists."""
    assert app is not None


def test_app_is_testing(app):
    """Test that the app is in testing mode."""
    assert app.config["TESTING"]


def test_0_v1_row_count(client, api_key):
    """Test the /api/v1/row_count endpoint."""
    HTTP_OK = 200
    schema = {
        "type": "object",
        "properties": {
            "row_count": {"type": "integer"},
        },
        "required": ["row_count"],
    }
    headers = {"DATA_241_API_KEY": api_key}
    response = client.get("/api/v1/row_count", headers=headers)
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"
    json_data = response.get_json()
    validate(instance=json_data, schema=schema)


def test_1_v1_unique_nyse_stock_count(client, api_key):
    """Test the /api/v1/unique_nyse_stock_count endpoint."""
    HTTP_OK = 200
    schema = {
        "type": "object",
        "properties": {
            "unique_nyse_stock_count": {"type": "integer"},
        },
        "required": ["unique_nyse_stock_count"],
    }
    headers = {"DATA_241_API_KEY": api_key}
    response = client.get("/api/v1/unique_nyse_stock_count", headers=headers)
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"
    json_data = response.get_json()
    validate(instance=json_data, schema=schema)


def test_2_v1_unique_nasdaq_stock_count(client, api_key):
    """Test the /api/v1/unique_nasdaq_stock_count endpoint."""
    HTTP_OK = 200
    schema = {
        "type": "object",
        "properties": {
            "unique_nasdaq_stock_count": {"type": "integer"},
        },
        "required": ["unique_nasdaq_stock_count"],
    }
    headers = {"DATA_241_API_KEY": api_key}
    response = client.get("/api/v1/unique_nasdaq_stock_count", headers=headers)
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"
    json_data = response.get_json()
    validate(instance=json_data, schema=schema)


def test_3_v2_get_row_count_by_year(client, api_key, year_to_test=2018):
    """Test the /api/v2/<year> endpoint."""
    HTTP_OK = 200
    schema = {
        "type": "object",
        "properties": {
            "year": {"type": "integer"},
            "count": {"type": "integer"},
        },
        "required": ["year", "count"],
    }
    headers = {"DATA_241_API_KEY": api_key}
    response = client.get(f"/api/v2/{year_to_test}", headers=headers)
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"
    json_data = response.get_json()
    validate(instance=json_data, schema=schema)


def test_4_v2_get_open_prices(client, api_key, symbol_to_test="AAPL"):
    """Test the /api/v2/open/<symbol> endpoint."""
    HTTP_OK = 200
    schema = {
        "type": "object",
        "properties": {
            "symbol": {"type": "string"},
            "price_info": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "date": {"type": "string", "format": "date"},
                        "open": {"type": "number"},
                    },
                    "required": ["date", "open"],
                },
            },
        },
        "required": ["symbol", "price_info"],
    }
    headers = {"DATA_241_API_KEY": api_key}
    response = client.get(f"/api/v2/open/{symbol_to_test}", headers=headers)
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"
    json_data = response.get_json()
    validate(instance=json_data, schema=schema)


def test_5_v2_get_close_prices(client, api_key, symbol_to_test="AAPL"):
    """Test the /api/v2/close/<symbol> endpoint."""
    HTTP_OK = 200
    schema = {
        "type": "object",
        "properties": {
            "symbol": {"type": "string"},
            "price_info": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "date": {"type": "string", "format": "date"},
                        "close": {"type": "number"},
                    },
                    "required": ["date", "close"],
                },
            },
        },
        "required": ["symbol", "price_info"],
    }
    headers = {"DATA_241_API_KEY": api_key}
    response = client.get(f"/api/v2/close/{symbol_to_test}", headers=headers)
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"
    json_data = response.get_json()
    validate(instance=json_data, schema=schema)


def test_6_v2_get_high_prices(client, api_key, symbol_to_test="AAPL"):
    """Test the /api/v2/high/<symbol> endpoint."""
    HTTP_OK = 200
    schema = {
        "type": "object",
        "properties": {
            "symbol": {"type": "string"},
            "price_info": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "date": {"type": "string", "format": "date"},
                        "high": {"type": "number"},
                    },
                    "required": ["date", "high"],
                },
            },
        },
        "required": ["symbol", "price_info"],
    }
    headers = {"DATA_241_API_KEY": api_key}
    response = client.get(f"/api/v2/high/{symbol_to_test}", headers=headers)
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"
    json_data = response.get_json()
    validate(instance=json_data, schema=schema)


def test_7_v2_get_low_prices(client, api_key, symbol_to_test="AAPL"):
    """Test the /api/v2/low/<symbol> endpoint."""
    HTTP_OK = 200
    schema = {
        "type": "object",
        "properties": {
            "symbol": {"type": "string"},
            "price_info": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "date": {"type": "string", "format": "date"},
                        "low": {"type": "number"},
                    },
                    "required": ["date", "low"],
                },
            },
        },
        "required": ["symbol", "price_info"],
    }
    headers = {"DATA_241_API_KEY": api_key}
    response = client.get(f"/api/v2/low/{symbol_to_test}", headers=headers)
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"
    json_data = response.get_json()
    validate(instance=json_data, schema=schema)


def test_8_v2_get_high_low_prices(client, api_key, symbol_to_test="AAPL"):
    """Test the /api/v2/high_low/<symbol> endpoint."""
    HTTP_OK = 200
    schema = {
        "type": "object",
        "properties": {
            "symbol": {"type": "string"},
            "price_info": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "date": {"type": "string", "format": "date"},
                        "high_low": {"type": "number"},
                    },
                    "required": ["date", "high_low"],
                },
            },
        },
        "required": ["symbol", "price_info"],
    }
    headers = {"DATA_241_API_KEY": api_key}
    response = client.get(
        f"/api/v2/high_low/{symbol_to_test}", headers=headers
    )
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"
    json_data = response.get_json()
    validate(instance=json_data, schema=schema)


def test_9_v1_v2_missing_api_key(client):
    """Test requests with no API key to v1 and v2 endpoints."""
    HTTP_UNAUTHORIZED = 401
    response_v1 = client.get("/api/v1/row_count")
    response_v2 = client.get("/api/v2/2018")
    for response in (response_v1, response_v2):
        assert response.status_code == HTTP_UNAUTHORIZED
        assert response.content_type == "text/html"
        response_text = response.get_data(as_text=True)
        assert "API Key is missing or invalid." in response_text


def test_10_v2_get_row_count_by_year_invalid_year(
    client, api_key, year_to_test=1980
):
    """Test the /api/v2/<year> endpoint with an invalid year."""
    HTTP_NOT_FOUND = 404
    schema = {
        "type": "object",
        "properties": {
            "Error": {"type": "string"},
        },
        "required": ["Error"],
    }
    headers = {"DATA_241_API_KEY": api_key}
    response = client.get(f"/api/v2/{year_to_test}", headers=headers)
    assert response.status_code == HTTP_NOT_FOUND
    assert response.content_type == "application/json"
    json_data = response.get_json()
    validate(instance=json_data, schema=schema)


def test_11_v1_v2_invalid_api_key(client):
    """Test requests with an invalid API key to v1 and v2 endpoints."""
    HTTP_UNAUTHORIZED = 401
    headers = {"DATA_241_API_KEY": "wrong_key"}
    response_v1 = client.get("/api/v1/row_count", headers=headers)
    response_v2 = client.get("/api/v2/2018", headers=headers)
    for response in (response_v1, response_v2):
        assert response.status_code == HTTP_UNAUTHORIZED
        assert response.content_type == "text/html"
        response_text = response.get_data(as_text=True)
        assert "API Key is missing or invalid." in response_text


@pytest.mark.order(1)
def test_12_v3_accounts_post(client, api_key, name_to_test="Mr. Kitty"):
    """Test the /api/v3/accounts POST endpoint to create a new account."""
    HTTP_CREATED = 201
    schema = {
        "type": "object",
        "properties": {
            "account_id": {"type": "integer"},
        },
        "required": ["account_id"],
    }
    headers = {"DATA_241_API_KEY": api_key}
    new_account_data = {"name": name_to_test}
    response = client.post(
        "/api/v3/accounts", json=new_account_data, headers=headers
    )
    assert response.status_code == HTTP_CREATED
    assert response.content_type == "application/json"
    json_data = response.get_json()
    validate(instance=json_data, schema=schema)
    account_id = json_data["account_id"]
    global ACCOUNT_ID
    ACCOUNT_ID = account_id


@pytest.mark.order(2)
def test_13_v3_stocks_post_first(client, api_key):
    """Test the /api/v3/stocks POST endpoint to add a stock holding."""
    HTTP_CREATED = 201
    schema = {
        "type": "object",
    }
    headers = {"DATA_241_API_KEY": api_key}
    new_stock_data = {
        "account_id": ACCOUNT_ID,
        "symbol": "IBM",
        "purchase_date": "2017-03-15",
        "sale_date": "2017-09-29",
        "number_of_shares": 75,
    }
    response = client.post(
        "/api/v3/stocks", json=new_stock_data, headers=headers
    )
    assert response.status_code == HTTP_CREATED
    assert response.content_type == "application/json"
    json_data = response.get_json()
    validate(instance=json_data, schema=schema)


@pytest.mark.order(2)
def test_14_v3_stocks_post_second(client, api_key):
    """Test the /api/v3/stocks POST endpoint to add another stock holding."""
    HTTP_CREATED = 201
    schema = {
        "type": "object",
    }
    headers = {"DATA_241_API_KEY": api_key}
    new_stock_data = {
        "account_id": ACCOUNT_ID,
        "symbol": "AAPL",
        "purchase_date": "2015-01-05",
        "sale_date": "2015-12-31",
        "number_of_shares": 100,
    }
    response = client.post(
        "/api/v3/stocks", json=new_stock_data, headers=headers
    )
    assert response.status_code == HTTP_CREATED
    assert response.content_type == "application/json"
    json_data = response.get_json()
    validate(instance=json_data, schema=schema)
