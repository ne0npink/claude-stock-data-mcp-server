
"""Core database utilities for connection, management, and querying."""

import os
import sqlite3

DB_PATH = os.environ["DB_PATH"]

def create_db_connection(db_path=None) -> sqlite3.Connection:
    """Sqlite specific connection function
    takes in the db_path
    """
    if not db_path:
        db_path = DB_PATH

    if not os.path.exists(db_path):
        raise FileExistsError(f"Database does not exist at: {db_path}")

    conn = sqlite3.connect(db_path)
    return conn


def create_empty_sqlite_db(db_path=None) -> None:
    """Creates an empty SQLite database at the specified path.
    Errors out if a database already exists at that path.

    Parameters:
        path (str): The file path where the SQLite database will be created.

    """
    if not db_path:
        db_path = DB_PATH
        
    if os.path.exists(db_path):
        raise FileExistsError(f"Database already exists at {db_path}")

    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.close()
    
    print(f"Database created at {db_path}")


def rm_db(db_path=None) -> None:
    """Delete the Database file–not recoverable, be careful"""
    if not db_path:
        db_path = DB_PATH

    if os.path.exists(db_path):
        os.remove(db_path)

    print(f"Database at {db_path} removed")


def execute_sql_command(conn, sql_query):
    """Execute the given SQL query"""
    cursor = conn.cursor()
    cursor.execute(sql_query)
    conn.commit()
    return None