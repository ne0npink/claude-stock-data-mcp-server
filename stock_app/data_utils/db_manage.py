"""Database management CLI script."""

import argparse
import logging
import time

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
from stock_app.route_utils.constants import TABLE_NAME

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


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

    # Log command start and measure execution time
    start_time = time.time()
    logger.info("Command started: %s", args.command)

    if args.command == "db_create":
        create_empty_sqlite_db()
        create_stock_table(TABLE_NAME)
        create_accounts_table()
        create_stocks_owned_table()

    if args.command == "db_load":
        load_stock_data(TABLE_NAME)

    if args.command == "db_rm":
        rm_db()

    if args.command == "db_clean":
        rm_db()
        create_empty_sqlite_db()
        create_stock_table(TABLE_NAME)
        create_accounts_table()
        create_stocks_owned_table()
        func_start = time.time()
        load_stock_data(TABLE_NAME)

    if args.command == "db_clean_account":
        clean_account_tables()

    # Log command end and execution time
    execution_time = (
        time.time() - start_time
    ) * 1000  # Convert to milliseconds
    logger.info(
        "Command ended: %s - Execution time: %.2fms",
        args.command,
        execution_time,
    )
