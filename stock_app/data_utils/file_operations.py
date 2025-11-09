"""File system operations for data loading."""

import logging
import os
from pathlib import Path
from zipfile import ZipFile

logger = logging.getLogger(__name__)

DATA_DIR = os.environ["DATA_DIR"]
RAW_DATA_DIR = Path(os.environ.get("RAW_DATA_DIR"))
RAW_CSV_DIR = Path(DATA_DIR) / "raw_csvs"


def unzip_all_files() -> None:
    """Unzip all .zip files from RAW_DATA_DIR into structured folders.

    Unzips all .zip files from RAW_DATA_DIR into DATA_DIR (at RAW_CSV_DIR).
    Each zip file is extracted into a subdirectory named after the market
    (extracted from the zip filename prefix before the first underscore).

    """
    RAW_CSV_DIR.mkdir(parents=True, exist_ok=True)
    logger.info("Unzipping files to %s", RAW_CSV_DIR)

    for zip_filepath in RAW_DATA_DIR.glob("*.zip"):
        market_name = zip_filepath.stem.split("_")[0]
        market_dir = RAW_CSV_DIR / market_name
        market_dir.mkdir(parents=True, exist_ok=True)

        with ZipFile(zip_filepath) as zf:
            zf.extractall(market_dir)

    logger.info("All raw data files successfully unzipped")


def get_market_csv_paths() -> dict[str, list[Path]]:
    """Get dictionary mapping market names to CSV file paths.

    Scans RAW_CSV_DIR and returns a dictionary mapping market names
    to lists of CSV file paths.

    Returns:
        Dictionary with market names as keys and lists of CSV Path
        objects as values

    """
    market_csvs = {}

    for market_dir in RAW_CSV_DIR.iterdir():
        if market_dir.is_dir():
            market_name = market_dir.name
            csv_files = list(market_dir.glob("*.csv"))
            if csv_files:
                market_csvs[market_name] = csv_files

    return market_csvs
