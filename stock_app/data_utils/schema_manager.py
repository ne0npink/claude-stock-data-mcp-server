"""Database schema management for stock data."""
from .db_utils import create_db_connection, execute_sql_command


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
