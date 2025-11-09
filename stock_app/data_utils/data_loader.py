"""Orchestrates the loading of stock data from CSV files to database."""
import sqlite3
from pathlib import Path

from .csv_parser import parse_csv_file
from .db_utils import create_db_connection
from .file_operations import get_market_csv_paths, unzip_all_files
from .schema_manager import create_stock_table_indexes


def load_single_csv_to_db(
    conn: sqlite3.Connection,
    csv_path: Path,
    market: str,
    table_name: str
) -> int:
    """Loads a single CSV file into the database.
    
    Args:
        conn: Active database connection
        csv_path: Path to the CSV file
        market: Market name (e.g., 'NYSE', 'NASDAQ')
        table_name: Name of the target database table
    
    Returns:
        Number of rows inserted
    """
    # Parse CSV file to get batch of records
    batch = parse_csv_file(csv_path, market)
    
    # Insert batch into database
    insert_sql = f"""
    INSERT INTO {table_name} (
        Symbol, Date, Open, High, Low, Close, Volume, market
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """
    
    cursor = conn.cursor()
    cursor.executemany(insert_sql, batch)
    
    return cursor.rowcount


def load_all_csvs_to_db(conn: sqlite3.Connection, table_name: str) -> int:
    """Scans the extracted CSV directories and loads all CSV files into the database.
    
    Args:
        conn: Active database connection
        table_name: Name of the target database table
    
    Returns:
        Total number of rows loaded
    
    Note:
        Assumes `unzip_all_files()` has been run first.
    """
    print("Loading unzipped CSVs into database...")
    total_rows = 0
    
    # Get all market CSV files
    market_csvs = get_market_csv_paths()
    
    # Load each market's CSV files
    for market_name, csv_paths in market_csvs.items():
        print(f"--- Loading Market: {market_name} ---")
        
        for csv_path in csv_paths:
            rows = load_single_csv_to_db(conn, csv_path, market_name, table_name)
            if rows > 0:
                print(f"  - Loaded {rows} rows from {csv_path.name}")
                total_rows += rows
    
    conn.commit()
    print(f"Database load complete. Loaded {total_rows} total rows.")
    
    return total_rows


def load_stock_data(table_name: str) -> None:
    """Complete pipeline for loading stock data: unzip files, load to database, create indexes.
    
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
