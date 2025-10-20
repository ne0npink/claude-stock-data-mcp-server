import requests
import os


def make_get_request(endpoint):
    # Base URL for the Flask app running in Docker
    base_url = "http://localhost:4000"
    full_url = f"{base_url}{endpoint}"

    # Define the headers
    headers = {
        "DATA-241-API-KEY": "wrong",  # API key in the header
        "Content-Type": "application/json",
    }

    try:
        # Make the GET request
        response = requests.get(full_url, headers=headers)

        # Check if the request was successful
        response.raise_for_status()

        # Print the response status code
        print(f"Status Code: {response.status_code}")

        # Print the response content
        print("Response Content:")
        print(response.json())

        return response

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None


if __name__ == "__main__":
    make_get_request("/api/v1/row_count")
    make_get_request("/api/v1/unique_nasdaq_stock_count")
    make_get_request("/api/v1/unique_nyse_stock_count")
