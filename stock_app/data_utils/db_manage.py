import argparse
import os

from .loading_utils import (
    load_stock_data,
    create_stock_table,
)
from .db_utils import (
    create_empty_sqlite_db,
    rm_db,
)

DATA_DIR = os.environ["DATA_DIR"]


if __name__ == "__main__":
    command_list = ["db_create", "db_load", "db_rm", "db_clean"]
    parser = argparse.ArgumentParser(description="Manage the SQLite database.")

    parser.add_argument(
        "command", choices=command_list, help="Command to execute"
    )

    args = parser.parse_args()
    table_name = "stock_data"

    if args.command == "db_create":
        create_empty_sqlite_db()
        create_stock_table(table_name)
    if args.command == "db_load":
        load_stock_data(table_name)
    if args.command == "db_rm":
        rm_db()
    if args.command == "db_clean":
        rm_db()
        create_empty_sqlite_db()
        create_stock_table(table_name)
        load_stock_data(table_name)