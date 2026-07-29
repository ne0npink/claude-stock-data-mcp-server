"""Orchestrates the loading of stock data from CSV files to database."""

import logging
import sqlite3
import time

from stock_app.route_utils.constants import TABLE_NAME

from .csv_parser import parse_csv_file
from .db_utils import create_db_connection
from .file_operations import get_market_csv_paths, unzip_all_files
from .schema_manager import create_stock_table_indexes

logger = logging.getLogger(__name__)


def load_all_csvs_to_db(conn: sqlite3.Connection, table_name: str) -> int:
    """Scan CSV directories and load all files into the database.

    Args:
        conn: Active database connection
        table_name: Name of the target database table

    Returns:
        Total number of rows loaded

    Note:
        Assumes `unzip_all_files()` has been run first.
    """
    logger.info("Loading unzipped CSVs into database")
    total_rows = 0

    # Get all market CSV files
    market_csvs = get_market_csv_paths()

    # Load each market's CSV files
    for market_name, csv_paths in market_csvs.items():
        logger.info("Loading Market: %s", market_name)

        for csv_path in csv_paths:
            file_start_time = time.time()
            batch = parse_csv_file(csv_path, market_name)
            if not batch:
                logger.info("No rows parsed from %s", csv_path.name)
                continue

            insert_sql = f"""
            INSERT INTO {table_name} (
                Symbol, Date, Open, High, Low, Close, Volume, market
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """

            cursor = conn.cursor()
            cursor.executemany(insert_sql, batch)

            rows = len(batch)
            execution_time = (
                time.time() - file_start_time
            ) * 1000  # Convert to milliseconds
            logger.debug(
                "Loaded %d rows from %s - Execution time: %.2fms",
                rows,
                csv_path.name,
                execution_time,
            )
            total_rows += rows

    conn.commit()
    logger.info("Database load complete. Loaded %d total rows", total_rows)

    return total_rows


def load_stock_data(table_name: str = TABLE_NAME) -> None:
    """Complete pipeline for loading stock data.

    Unzips files, loads to database, and creates indexes.

    Args:
        table_name: Name of the target database table
    """
    conn = create_db_connection()

    try:
        # Step 1: Unzip all data files
        unzip_all_files()

        # Step 2: Load all CSVs into database
        load_all_csvs_to_db(conn, table_name)

        # Step 3: Create indexes for performance
        create_stock_table_indexes(table_name)

    finally:
        conn.close()
