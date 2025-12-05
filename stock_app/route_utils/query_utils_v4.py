"""v4 query utilities for backtesting."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from flask import Response, jsonify

from stock_app.data_utils.db_utils import (
    create_db_connection,
    execute_query,
    execute_sql_command,
)
from stock_app.route_utils.constants import TABLE_NAME

# Mapping of price target prefixes to their corresponding database columns
PRICE_PREFIX_TO_COLUMN = {
    "O": "Open",
    "C": "Close",
    "H": "High",
    "L": "Low",
}

VALID_OPERATORS = {"LT": "<", "LTE": "<="}
VALID_PURCHASE_TYPES = {"B", "S"}
MAX_LOOKBACK_DAYS = 10
MIN_PRICE_TARGET_LENGTH = 2


@dataclass(frozen=True)
class PriceTarget:
    """Parsed representation of a price target like 'O1' or 'C3'."""

    column: str
    offset_days: int  # number of trading days back


def ensure_backtest_indexes() -> None:
    """Create indexes needed for performant backtesting queries."""
    conn = create_db_connection()
    try:
        # Index on Date for fast range filters
        execute_sql_command(
            conn,
            f"CREATE INDEX IF NOT EXISTS idx_date ON {TABLE_NAME} (Date);",
        )
        # Index on Symbol, Date for efficient lookbacks by symbol
        execute_sql_command(
            conn,
            f"CREATE INDEX IF NOT EXISTS idx_symbol_date ON {TABLE_NAME} "
            f"(Symbol, Date);",
        )
        conn.commit()
    finally:
        conn.close()


def parse_price_target(value: str) -> PriceTarget | None:
    """Parse a price target string into its column and lookback."""
    if not value or len(value) < MIN_PRICE_TARGET_LENGTH:
        return None

    prefix = value[0].upper()
    days_part = value[1:]
    if prefix not in PRICE_PREFIX_TO_COLUMN:
        return None

    try:
        offset_days = int(days_part)
    except ValueError:
        return None

    if not (1 <= offset_days <= MAX_LOOKBACK_DAYS):
        return None

    return PriceTarget(PRICE_PREFIX_TO_COLUMN[prefix], offset_days)


def validate_date_str(date_str: str) -> datetime.date | None:
    """Validate and parse a date string in Y-m-d format."""
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").date()
    except (TypeError, ValueError):
        return None


def is_trading_day(date_str: str) -> bool:
    """Return True if the date exists in the stocks table."""
    query = f"SELECT 1 FROM {TABLE_NAME} WHERE Date = ? LIMIT 1"
    result = execute_query(query, (date_str,))
    return bool(result)


def get_trading_dates_in_range(start_date: str, end_date: str) -> list[str]:
    """Return all trading dates between start_date and end_date inclusive."""
    query = f"""
        SELECT DISTINCT Date
        FROM {TABLE_NAME}
        WHERE Date BETWEEN ? AND ?
        ORDER BY Date
    """
    rows = execute_query(query, (start_date, end_date))
    return [row["Date"] for row in rows]


def _calculate_returns_for_date(
    target_date: str,
    price_1: PriceTarget,
    price_2: PriceTarget,
    operator_symbol: str,
    purchase_type: str,
) -> tuple[float, int]:
    """Calculate return and observation count for a single trading date."""
    offset_1 = price_1.offset_days - 1
    offset_2 = price_2.offset_days - 1

    query = f"""
        WITH current_day AS (
            SELECT Symbol, Open, Close, High, Low
            FROM {TABLE_NAME}
            WHERE Date = ?
        ), evaluated AS (
            SELECT
                cd.Symbol,
                cd.Open,
                cd.Close,
                cd.High,
                cd.Low,
                (
                    SELECT s.{price_1.column}
                    FROM {TABLE_NAME} s
                    WHERE s.Symbol = cd.Symbol AND s.Date < ?
                    ORDER BY s.Date DESC
                    LIMIT 1 OFFSET ?
                ) AS value_1,
                (
                    SELECT s.{price_2.column}
                    FROM {TABLE_NAME} s
                    WHERE s.Symbol = cd.Symbol AND s.Date < ?
                    ORDER BY s.Date DESC
                    LIMIT 1 OFFSET ?
                ) AS value_2
            FROM current_day cd
        )
        SELECT
            SUM(
                CASE
                    WHEN value_1 IS NOT NULL
                         AND value_2 IS NOT NULL
                         AND value_1 {operator_symbol} value_2
                    THEN
                        CASE
                            WHEN ? = 'B' THEN (Close - Open)
                            ELSE (Open - Close)
                        END
                    ELSE 0
                END
            ) AS total_return,
            SUM(
                CASE
                    WHEN value_1 IS NOT NULL
                         AND value_2 IS NOT NULL
                         AND value_1 {operator_symbol} value_2
                    THEN 1
                    ELSE 0
                END
            ) AS num_obs
        FROM evaluated;
    """

    params = (
        target_date,
        target_date,
        offset_1,
        target_date,
        offset_2,
        purchase_type,
    )
    result = execute_query(query, params)

    if not result:
        return 0.0, 0

    row = result[0]
    total_return = float(row["total_return"] or 0.0)
    num_obs = int(row["num_obs"] or 0)
    return total_return, num_obs


def _build_error(message: str, status_code: int = 400) -> tuple[Response, int]:
    """Helper to build error responses."""
    return jsonify({"error": message}), status_code


def validate_back_test_payload(
    data: dict | None,
) -> tuple[
    tuple[PriceTarget, PriceTarget, str, str, str, str],
    tuple[Response, int] | None,
]:
    """Validate and parse the back_test request payload."""
    if data is None:
        return (), _build_error("Request body must be JSON.", 400)

    required_fields = (
        "value_1",
        "value_2",
        "operator",
        "purchase_type",
        "start_date",
        "end_date",
    )
    for field in required_fields:
        if data.get(field) is None:
            return (), _build_error(f"Missing '{field}' in request body", 400)

    price_1 = parse_price_target(str(data["value_1"]))
    price_2 = parse_price_target(str(data["value_2"]))
    if not price_1 or not price_2:
        return (), _build_error("Invalid price target provided.", 400)

    operator = str(data["operator"]).upper()
    if operator not in VALID_OPERATORS:
        return (), _build_error(
            "Invalid operator. Must be 'LT' or 'LTE'.", 400
        )

    purchase_type = str(data["purchase_type"]).upper()
    if purchase_type not in VALID_PURCHASE_TYPES:
        return (), _build_error(
            "Invalid purchase_type. Must be 'B' or 'S'.", 400
        )

    start_date_obj = validate_date_str(str(data["start_date"]))
    end_date_obj = validate_date_str(str(data["end_date"]))
    if not start_date_obj or not end_date_obj:
        return (), _build_error("Dates must be in 'Y-m-d' format.", 400)

    if start_date_obj > end_date_obj:
        return (), _build_error(
            "start_date must be on or before end_date.", 400
        )

    return (
        price_1,
        price_2,
        operator,
        purchase_type,
        start_date_obj.isoformat(),
        end_date_obj.isoformat(),
    ), None


def back_test(data: dict) -> tuple[Response, int]:
    """Run the back_test computation and build the API response."""
    (
        parsed_payload,
        error_response,
    ) = validate_back_test_payload(data)
    if error_response:
        return error_response

    price_1, price_2, operator, purchase_type, start_date, end_date = (
        parsed_payload
    )

    # Ensure we can query efficiently
    ensure_backtest_indexes()

    # Validate trading days
    if not is_trading_day(start_date):
        return _build_error("start_date is not a trading day.", 400)
    if not is_trading_day(end_date):
        return _build_error("end_date is not a trading day.", 400)

    trading_dates = get_trading_dates_in_range(start_date, end_date)
    if not trading_dates:
        return _build_error(
            "No trading days found in the provided range.", 400
        )

    operator_symbol = VALID_OPERATORS[operator]
    total_return = 0.0
    total_observations = 0

    for trading_date in trading_dates:
        date_return, num_obs = _calculate_returns_for_date(
            trading_date, price_1, price_2, operator_symbol, purchase_type
        )
        total_return += date_return
        total_observations += num_obs

    response_payload = {
        "return": round(total_return, 2),
        "num_observations": total_observations,
    }

    return jsonify(response_payload), 200
