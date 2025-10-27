"""Data loading utilities for zipped CSV files"""

import os
from pathlib import Path
from zipfile import ZipFile

import pandas as pd

RAW_DATA_PATH = Path(os.environ.get("RAW_DATA_DIR"))

def load_zip(zip_filename: Path, market: str) -> pd.DataFrame:
    """Loads all CSV files from a zip archive into a single pandas DataFrame.

    Args:
        zip_filename (str): The name of the zip file (e.g., "NASDAQ_2019.zip")
                            located in the RAW_DATA_PATH directory.
        market (str): The market name (e.g., "NASDAQ") to add as a new column.

    Returns:
        pd.DataFrame: A concatenated DataFrame with an added 'market' column.
    """
    frames = []
    with ZipFile(RAW_DATA_PATH / zip_filename) as zf:
        frames = (
            pd.read_csv(zf.open(name), parse_dates=['Date']) 
            for name in zf.namelist()
        )
        df = pd.concat(frames, ignore_index=True)
    
    df["market"] = market
    return df


def load_stock_data() -> pd.DataFrame:
    """Loads and concatenates all required stock data from their zip files."""
    
    all_frames = []
    
    for zip_filepath in RAW_DATA_PATH.glob("*.zip"):
        # Infer market name from filename (e.g., "NASDAQ_2019.zip")
        filename_stem = zip_filepath.stem
        market_name = filename_stem.split("_")[0]        
        # Load the zip file using the modified function
        df = load_zip(zip_filepath, market_name)
        all_frames.append(df)
    # Concatenate all DataFrames into a single DataFrame
    stock_df = pd.concat(all_frames, ignore_index=True)
    return stock_df