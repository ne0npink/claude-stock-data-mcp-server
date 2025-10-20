'''Data loading utilities for zipped CSV files'''

from pathlib import Path
from zipfile import ZipFile

import pandas as pd

RAW_DATA_PATH = Path("src/data/raw_data")

def load_zip(zip_filename: Path, market: str) -> pd.DataFrame:
    """
    Loads all CSV files from a zip archive into a single pandas DataFrame.

    Args:
        zip_filename (str): The name of the zip file (e.g., "NASDAQ_2019.zip")
                            located in the RAW_DATA_PATH directory.
        market (str): The market name (e.g., "NASDAQ") to add as a new column.

    Returns:
        pd.DataFrame: A concatenated DataFrame with an added 'market' column.
    """
    frames = []
    with ZipFile(RAW_DATA_PATH / zip_filename) as zf:
        frames = (pd.read_csv(zf.open(name)) for name in zf.namelist())
        df = pd.concat(frames, ignore_index=True)
    df["market"] = market
    return df

def load_stock_data() -> pd.DataFrame:
    """
    Loads and concatenates all required stock data from their zip files.
    """
    stock_df = pd.concat(
        [
            load_zip("NASDAQ_2019.zip", "NASDAQ"),
            load_zip("NYSE_2019.zip", "NYSE"),
        ],
        ignore_index=True,
    )
    return stock_df

def get_unique_stock_count_by_market(df: pd.DataFrame, market: str) -> int:
    """
    Calculates the number of unique stock symbols for a given market.

    Args:
        df (pd.DataFrame): The main stock DataFrame.
        market (str): The market to filter by (e.g., "NYSE", "NASDAQ").

    Returns:
        int: The count of unique symbols.
    """
    market_name = market.upper()
    market_stocks = df[df["market"] == market_name]
    count = market_stocks["Symbol"].nunique()
    return int(count)

