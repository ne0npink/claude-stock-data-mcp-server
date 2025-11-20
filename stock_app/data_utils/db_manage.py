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
custom_logger = logging.getLogger("db_manage")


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
    custom_logger.info("Command started: %s", args.command)

    if args.command == "db_create":
        func_start = time.time()
        create_empty_sqlite_db()
        custom_logger.debug(
            "Created empty database - Execution time: %.2fms",
            (time.time() - func_start) * 1000,
        )

        func_start = time.time()
        create_stock_table(TABLE_NAME)
        custom_logger.debug(
            "Table created: %s - Execution time: %.2fms",
            TABLE_NAME,
            (time.time() - func_start) * 1000,
        )

        func_start = time.time()
        create_accounts_table()
        custom_logger.debug(
            "Table created: accounts - Execution time: %.2fms",
            (time.time() - func_start) * 1000,
        )

        func_start = time.time()
        create_stocks_owned_table()
        custom_logger.debug(
            "Table created: stocks_owned - Execution time: %.2fms",
            (time.time() - func_start) * 1000,
        )

    if args.command == "db_load":
        func_start = time.time()
        load_stock_data(TABLE_NAME)
        custom_logger.debug(
            "Load stock data completed - Execution time: %.2fms",
            (time.time() - func_start) * 1000,
        )

    if args.command == "db_rm":
        func_start = time.time()
        rm_db()
        custom_logger.debug(
            "Database removed - Execution time: %.2fms",
            (time.time() - func_start) * 1000,
        )

    if args.command == "db_clean":
        func_start = time.time()
        rm_db()
        custom_logger.debug(
            "Database removed - Execution time: %.2fms",
            (time.time() - func_start) * 1000,
        )

        func_start = time.time()
        create_empty_sqlite_db()
        custom_logger.debug(
            "Created empty database - Execution time: %.2fms",
            (time.time() - func_start) * 1000,
        )

        func_start = time.time()
        create_stock_table(TABLE_NAME)
        custom_logger.debug(
            "Table created: %s - Execution time: %.2fms",
            TABLE_NAME,
            (time.time() - func_start) * 1000,
        )

        func_start = time.time()
        create_accounts_table()
        custom_logger.debug(
            "Table created: accounts - Execution time: %.2fms",
            (time.time() - func_start) * 1000,
        )

        func_start = time.time()
        create_stocks_owned_table()
        custom_logger.debug(
            "Table created: stocks_owned - Execution time: %.2fms",
            (time.time() - func_start) * 1000,
        )

        func_start = time.time()
        load_stock_data(TABLE_NAME)
        custom_logger.debug(
            "Load stock data completed - Execution time: %.2fms",
            (time.time() - func_start) * 1000,
        )

    if args.command == "db_clean_account":
        func_start = time.time()
        clean_account_tables()
        custom_logger.debug(
            "Account tables cleaned - Execution time: %.2fms",
            (time.time() - func_start) * 1000,
        )

    # Log command end and execution time
    execution_time = (
        time.time() - start_time
    ) * 1000  # Convert to milliseconds
    custom_logger.info(
        "Command ended: %s - Execution time: %.2fms",
        args.command,
        execution_time,
    )
