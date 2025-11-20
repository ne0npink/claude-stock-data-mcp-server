"""Tests for the Flask application."""

import sys
from pathlib import Path

import pytest

# Add the src directory to the Python path so we can import the app
sys.path.append(str(Path(__file__).parent.parent.resolve()))

from flask_app import create_app  # noqa E402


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


def test_app_exists(app):
    """Test that the app exists."""
    assert app is not None


def test_app_is_testing(app):
    """Test that the app is in testing mode."""
    assert app.config["TESTING"]


def test_0_v1_row_count(client):
    """Test the /api/v1/row_count endpoint."""
    HTTP_OK = 200
    """
    schema = {
        "type": "object",
        "properties": {
            "row_count": {"type": "integer"},
        },
        "required": ["row_count"],
    }
    """

    response = client.get("/api/v1/row_count")
    # Assert response is JSON
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"

    # Assert we can parse the response as JSON
    json_data = response.get_json()
    assert "row_count" in json_data
    assert isinstance(json_data["row_count"], int)


def test_1_v1_unique_nyse_stock_count(client):
    """Test the /api/v1/unique_nyse_stock_count endpoint."""
    HTTP_OK = 200

    response = client.get("/api/v1/unique_nyse_stock_count")
    # Assert response is JSON
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"

    # Assert we can parse the response as JSON
    json_data = response.get_json()
    assert "unique_nyse_stock_count" in json_data
    assert isinstance(json_data["unique_nyse_stock_count"], int)


def test_2_v1_unique_nasdaq_stock_count(client):
    """Test the /api/v1/unique_nasdaq_stock_count endpoint."""
    HTTP_OK = 200

    response = client.get("/api/v1/unique_nasdaq_stock_count")
    # Assert response is JSON
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"

    # Assert we can parse the response as JSON
    json_data = response.get_json()
    assert "unique_nasdaq_stock_count" in json_data
    assert isinstance(json_data["unique_nasdaq_stock_count"], int)


def test_3_v2_get_row_count_by_year(client):
    """Test the /api/v2/stock_summary endpoint."""
    HTTP_OK = 200

    response = client.get("/api/v2/stock_summary")
    # Assert response is JSON
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"

    # Assert we can parse the response as JSON
    json_data = response.get_json()
    assert "stock_summary" in json_data
    assert isinstance(json_data["stock_summary"], list)


def test_4_v2_get_open_prices(client):
    """Test the /api/v2/open/<symbol> endpoint."""
    HTTP_OK = 200
    test_symbol = "AAPL"

    response = client.get(f"/api/v2/open/{test_symbol}")
    # Assert response is JSON
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"

    # Assert we can parse the response as JSON
    json_data = response.get_json()
    assert "open_prices" in json_data
    assert isinstance(json_data["open_prices"], list)


def test_5_v2_get_close_prices(client):
    """Test the /api/v2/close/<symbol> endpoint."""
    HTTP_OK = 200
    test_symbol = "AAPL"

    response = client.get(f"/api/v2/close/{test_symbol}")
    # Assert response is JSON
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"

    # Assert we can parse the response as JSON
    json_data = response.get_json()
    assert "close_prices" in json_data
    assert isinstance(json_data["close_prices"], list)


def test_6_v2_get_high_prices(client):
    """Test the /api/v2/high/<symbol> endpoint."""
    HTTP_OK = 200
    test_symbol = "AAPL"

    response = client.get(f"/api/v2/high/{test_symbol}")
    # Assert response is JSON
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"

    # Assert we can parse the response as JSON
    json_data = response.get_json()
    assert "high_prices" in json_data
    assert isinstance(json_data["high_prices"], list)


def test_7_v2_get_low_prices(client):
    """Test the /api/v2/low/<symbol> endpoint."""
    HTTP_OK = 200
    test_symbol = "AAPL"

    response = client.get(f"/api/v2/low/{test_symbol}")
    # Assert response is JSON
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"

    # Assert we can parse the response as JSON
    json_data = response.get_json()
    assert "low_prices" in json_data
    assert isinstance(json_data["low_prices"], list)


def test_8_v2_get_high_low_prices(client):
    """Test the /api/v2/high_low/<symbol> endpoint."""
    HTTP_OK = 200
    test_symbol = "AAPL"

    response = client.get(f"/api/v2/high_low/{test_symbol}")
    # Assert response is JSON
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"

    # Assert we can parse the response as JSON
    json_data = response.get_json()
    assert "high_low_prices" in json_data
    assert isinstance(json_data["high_low_prices"], list)


'''
def test_player_response(client):
    """Test the /api/players endpoint."""
    HTTP_OK = 200

    schema = {
        "type": "object",
        "properties": {
            "players": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "number"},
                        "player_name": {"type": "string"},
                    },
                    "required": ["id", "player_name"],
                },
            }
        },
        "required": ["players"],
    }
    response = client.get("/api/players")
    # Assert response is JSON
    assert response.status_code == HTTP_OK
    assert response.content_type == "application/json"

    # Assert we can parse the response as JSON
    json_data = response.get_json()
    validate(instance=json_data, schema=schema)



@pytest.mark.order(1)
def test_12_create_account(client):
    # Test code here
    pass


@pytest.mark.order(1)
def test_13_add_stock(client):
    # Test code here
    pass
'''
