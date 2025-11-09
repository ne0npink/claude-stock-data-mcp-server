"""Database management CLI script."""

import argparse
import logging
import os

from stock_app.data_utils.data_loader import load_stock_data
from stock_app.data_utils.db_utils import (
    create_empty_sqlite_db,
    rm_db,
)
from stock_app.data_utils.schema_manager import (
    clean_account_tables,
    create_accounts_table,
    create_stock_table,
    create_stocks_owned_table,
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

DATA_DIR = os.environ["DATA_DIR"]


if __name__ == "__main__":
    command_list = [
        "db_create",
        "db_load",
        "db_rm",
        "db_clean",
        "db_clean_account",
    ]
    parser = argparse.ArgumentParser(description="Manage the SQLite database.")

    parser.add_argument(
        "command", choices=command_list, help="Command to execute"
    )

    args = parser.parse_args()
    table_name = "stock_data"

    if args.command == "db_create":
        create_empty_sqlite_db()
        create_stock_table(table_name)
        create_accounts_table()
        create_stocks_owned_table()
    if args.command == "db_load":
        load_stock_data(table_name)
    if args.command == "db_rm":
        rm_db()
    if args.command == "db_clean":
        rm_db()
        create_empty_sqlite_db()
        create_stock_table(table_name)
        create_accounts_table()
        create_stocks_owned_table()
        load_stock_data(table_name)
    if args.command == "db_clean_account":
        clean_account_tables()
