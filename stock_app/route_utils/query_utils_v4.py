"""v4 query utility functions for backtesting trading strategies."""

from flask import Response, jsonify


def back_test(
    value_1: str,
    value_2: str,
    operator: str,
    purchase_type: str,
    start_date: str,
    end_date: str,
) -> tuple[Response, int]:
    """Performs a backtest of a trading strategy."""
    total_return = 15.75  # Placeholder for actual backtest logic
    num_observations = 120  # Placeholder for actual number of observations
    response = {
        "return": round(total_return, 2),
        "num_observations": num_observations,
    }
    return jsonify(response), 200
