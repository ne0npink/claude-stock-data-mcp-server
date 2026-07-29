"""Core database utilities for connection, management, and querying."""

import logging
import os
import sqlite3
from pathlib import Path

logger = logging.getLogger(__name__)

DB_PATH = os.getenv("DB_PATH")


def create_db_connection(db_path=None) -> sqlite3.Connection:
    """Create SQLite database connection.

    Sqlite specific connection function that takes in the db_path.
    """
    if not db_path:
        db_path = DB_PATH

    db_path = Path(db_path)
    if not db_path.exists():
        raise FileExistsError(f"Database does not exist at: {db_path}")

    conn = sqlite3.connect(db_path)
    return conn


def create_empty_sqlite_db(db_path=None) -> bool:
    """Create an empty SQLite database at the specified path.

    Errors out if a database already exists at that path.

    Parameters:
        path (str): The file path where the SQLite database will be created.

    """
    if not db_path:
        db_path = DB_PATH

    db_file = Path(db_path)

    if db_file.exists():
        raise FileExistsError(f"Database already exists at {db_path}")

    db_file.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_file)
    conn.close()

    logger.info("Database created at %s", db_path)
    return True


def rm_db(db_path=None) -> None:
    """Delete the Database file–not recoverable, be careful"""
    if not db_path:
        db_path = DB_PATH

    db_file = Path(db_path)
    if db_file.exists():
        db_file.unlink()

    logger.info("Database at %s removed", db_file)


def execute_query(sql_query, params: tuple = None) -> list[dict]:
    """Low memory version of loading command."""
    conn = create_db_connection()
    cursor = conn.cursor()
    if params:
        cursor.execute(sql_query, params)
    else:
        cursor.execute(sql_query)

    description_info = cursor.description
    headers = [x[0] for x in description_info]
    return_dict_list = []

    while True:
        single_result = cursor.fetchone()
        if not single_result:
            break

        single_result_dict = dict(zip(headers, single_result))
        return_dict_list.append(single_result_dict)
    return return_dict_list


def execute_sql_command(conn, sql_query):
    """Execute the given SQL query"""
    cursor = conn.cursor()
    cursor.execute(sql_query)
    conn.commit()
    return None
