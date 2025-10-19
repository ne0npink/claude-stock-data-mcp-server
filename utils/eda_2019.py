"""Functions and code for Part 1 Task"""

from pathlib import Path
from zipfile import ZipFile

import pandas as pd

path_in_src = Path("src/data/raw_data")
path_in_root = Path("data/raw_data")
if path_in_src.exists():
    RAW_DATA_PATH = path_in_src
elif path_in_root.exists():
    RAW_DATA_PATH = path_in_root


def load_zip(zip_path: Path, market: str) -> pd.DataFrame:
    """Loads the zipped files into one dataframe with added market column"""
    frames = []
    with ZipFile(RAW_DATA_PATH / zip_path) as zf:
        frames = (pd.read_csv(zf.open(name)) for name in zf.namelist())
        df = pd.concat(frames, ignore_index=True)
    df["market"] = market
    return df


def sum_stat(df: pd.DataFrame) -> None:
    """Prints summary statistics of the stock dataframe"""

    def lowest_open_date(symbol: str) -> pd.Timestamp:
        """Returns the date when the stock had the lowest open price"""
        return df[df["Symbol"] == symbol].sort_values("Open").iloc[0]["Date"]

    def highest_close_date(symbol: str) -> pd.Timestamp:
        """Returns the date when the stock had the highest close price"""
        return (
            df[df["Symbol"] == symbol]
            .sort_values("Close", ascending=False)
            .iloc[0]["Date"]
        )

    # Print summary statistics
    print(f"Total number of rows: {len(df):,}")
    print("Rows per market:")
    print(df["market"].value_counts().to_string(header=False))
    print(
        f"BRK.A recorded the lowest open price in: {lowest_open_date('BRK.A')}"
    )
    print(
        f"IBM recorded the highest close price in: {highest_close_date('IBM')}"
    )


if __name__ == "__main__":
    # Concatenate NASDAQ and NYSE data
    stock_df = pd.concat(
        [
            load_zip("NASDAQ_2019.zip", "NASDAQ"),
            load_zip("NYSE_2019.zip", "NYSE"),
        ],
        ignore_index=True,
    )
    # Display summary statistics
    sum_stat(stock_df)
