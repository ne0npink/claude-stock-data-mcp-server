"""Database schema management for stock data."""

import logging

from .db_utils import create_db_connection, execute_sql_command

logger = logging.getLogger(__name__)


def create_stock_table(table_name: str) -> None:
    """Creates the stock data table with appropriate schema.

    Args:
        table_name: Name of the table to create
    """
    conn = create_db_connection()

    create_table_sql = f"""
    CREATE TABLE IF NOT EXISTS {table_name} (
        Symbol TEXT,
        Date DATE,
        Open REAL,
        High REAL,
        Low REAL,
        Close REAL,
        Volume INTEGER,
        market TEXT,
        PRIMARY KEY (Date, Symbol)
    );
    """

    execute_sql_command(conn, create_table_sql)
    conn.commit()
    conn.close()
    logger.debug("Table created: %s", table_name)


def create_stock_table_indexes(table_name: str) -> None:
    """Creates indexes on the stock data table for optimized queries.

    Creates indexes on:
    - Symbol column for symbol-based lookups
    - Year (extracted from Date) for year-based queries

    Args:
        table_name: Name of the table to create indexes on
    """
    conn = create_db_connection()

    # Index on Symbol for fast symbol lookups
    index_sql_symbol = f"""
        CREATE INDEX IF NOT EXISTS idx_symbol 
        ON {table_name} (Symbol)
    """
    execute_sql_command(conn, index_sql_symbol)

    # Index on year for fast year-based queries
    index_sql_year = f"""
        CREATE INDEX IF NOT EXISTS idx_year 
        ON {table_name} (strftime('%Y', Date))
    """
    execute_sql_command(conn, index_sql_year)

    conn.commit()
    conn.close()


def create_accounts_table() -> None:
    """Creates the accounts table for user account management.

    Creates an empty accounts table with id and name columns.
    """
    conn = create_db_connection()

    create_table_sql = """
    CREATE TABLE IF NOT EXISTS accounts (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL
    );
    """

    execute_sql_command(conn, create_table_sql)
    conn.commit()
    conn.close()
    logger.debug("Table created: accounts")


def create_stocks_owned_table() -> None:
    """Creates the stocks_owned table for tracking stock ownership.

    Creates an empty stocks_owned table with account_id, symbol,
    purchase_date, sale_date, and number_of_shares columns.
    """
    conn = create_db_connection()

    create_table_sql = """
    CREATE TABLE IF NOT EXISTS stocks_owned (
        account_id INTEGER,
        symbol TEXT NOT NULL,
        purchase_date DATE NOT NULL,
        sale_date DATE NOT NULL,
        number_of_shares INTEGER NOT NULL
    );
    """

    execute_sql_command(conn, create_table_sql)
    conn.commit()
    conn.close()
    logger.debug("Table created: stocks_owned")


def clean_account_tables() -> None:
    """Delete all rows from accounts and stocks_owned tables.

    Maintains the table structure but removes all data.
    """
    conn = create_db_connection()

    # Delete all rows from accounts table
    execute_sql_command(conn, "DELETE FROM accounts;")

    # Delete all rows from stocks_owned table
    execute_sql_command(conn, "DELETE FROM stocks_owned;")

    conn.commit()
    conn.close()
    logger.info("Accounts and stocks_owned tables cleaned successfully")
