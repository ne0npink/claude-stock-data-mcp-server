"""CSV parsing and data transformation utilities."""

import csv
from pathlib import Path

# Month abbreviation to number mapping - defined as a module constant
MONTH_MAP = {
    "Jan": "01",
    "Feb": "02",
    "Mar": "03",
    "Apr": "04",
    "May": "05",
    "Jun": "06",
    "Jul": "07",
    "Aug": "08",
    "Sep": "09",
    "Oct": "10",
    "Nov": "11",
    "Dec": "12",
}


def parse_date(date_str: str) -> str:
    """Converts date string from 'DD-MMM-YYYY' format to 'YYYY-MM-DD' format.

    Args:
        date_str: Date string in format like '01-Jan-2010'

    Returns:
        Date string in ISO format 'YYYY-MM-DD'
    """
    day, mon_abbr, year = date_str.split("-")
    mon_num = MONTH_MAP[mon_abbr]
    return f"{year}-{mon_num}-{day}"


def parse_csv_file(csv_path: Path, market: str) -> list[tuple]:
    """Parse a CSV file and return tuples for database insertion.

    Args:
        csv_path: Path to the CSV file
        market: Market name (e.g., 'NYSE', 'NASDAQ')

    Returns:
        List of tuples containing (Symbol, Date, Open, High, Low,
        Close, Volume, market)
    """
    batch = []

    with csv_path.open() as f:
        reader = csv.reader(f)
        header = next(reader)

        # Build index mapping for columns
        indices = {
            "Symbol": header.index("Symbol"),
            "Date": header.index("Date"),
            "Open": header.index("Open"),
            "High": header.index("High"),
            "Low": header.index("Low"),
            "Close": header.index("Close"),
            "Volume": header.index("Volume"),
        }

        # Parse each row
        for row in reader:
            open_val = float(row[indices["Open"]])
            high_val = float(row[indices["High"]])
            low_val = float(row[indices["Low"]])
            close_val = float(row[indices["Close"]])
            volume_val = int(row[indices["Volume"]])

            date_str = row[indices["Date"]]
            formatted_date = parse_date(date_str)

            batch.append(
                (
                    row[indices["Symbol"]],
                    formatted_date,
                    open_val,
                    high_val,
                    low_val,
                    close_val,
                    volume_val,
                    market,
                )
            )

    return batch
