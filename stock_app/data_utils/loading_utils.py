"""Data loading utilities for zipped CSV files"""
import csv
import os
import sqlite3
import locale

from datetime import datetime
from pathlib import Path
from zipfile import ZipFile

DB_PATH = os.environ["DB_PATH"]
DATA_DIR = os.environ["DATA_DIR"]
RAW_DATA_DIR = Path(os.environ.get("RAW_DATA_DIR"))
RAW_CSV_DIR = Path(DATA_DIR) / "raw_csvs"

def execute_query(sql_query, params:tuple = None) -> list[dict]:
    """
    Low memory version of loading command command
    """
    conn = create_db_connection()
    try:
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
    finally:
        if conn:
            conn.close()

def unzip_all_files():
    """
    Unzips all .zip files from RAW_DATA_DIR into a structured
    folder inside DATA_DIR (at RAW_CSV_DIR).
    """
    os.makedirs(RAW_CSV_DIR, exist_ok=True)
    print(f"Unzipping files to {RAW_CSV_DIR}...")
    for zip_filepath in RAW_DATA_DIR.glob("*.zip"):
        market_name = zip_filepath.stem.split("_")[0]
        market_dir = RAW_CSV_DIR / market_name
        os.makedirs(market_dir, exist_ok=True)
        with ZipFile(zip_filepath) as zf:
            zf.extractall(market_dir)    
    print("All raw data files successfully unzipped.")


def create_empty_sqlite_db(db_path=None) -> bool:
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
    return True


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


def rm_db(db_path=None) -> None:
    """Delete the Database file–not recoverable, be careful"""
    if not db_path:
        db_path = DB_PATH

    if os.path.exists(db_path):
        os.remove(db_path)

    print(f"Database at {db_path} removed")
    return None


def load_single_csv_to_db(conn: sqlite3.Connection,
                          csv_path: Path,
                          market: str,
                          table_name: str) -> int:
    """
    Adds market column and load one csv file into the database
    """
    symbol = csv_path.stem
    with open(csv_path) as f:
        reader = csv.reader(f)
        header = next(reader)
        indices = {
            'Symbol': header.index('Symbol'),
            'Date': header.index('Date'),
            'Open': header.index('Open'),
            'High': header.index('High'),
            'Low': header.index('Low'),
            'Close': header.index('Close'),
            'Volume': header.index('Volume'),
        }
        batch = []
        month_map = {
            'Jan': '01', 'Feb': '02', 'Mar': '03', 'Apr': '04',
            'May': '05', 'Jun': '06', 'Jul': '07', 'Aug': '08',
            'Sep': '09', 'Oct': '10', 'Nov': '11', 'Dec': '12'
        }
        for row in reader:
            open_val = float(row[indices['Open']])
            high_val = float(row[indices['High']])
            low_val = float(row[indices['Low']])
            close_val = float(row[indices['Close']])
            volume_val = int(row[indices['Volume']])
            date_str = row[indices['Date']]
            day, mon_abbr, year = date_str.split('-')
            mon_num = month_map[mon_abbr]
            formatted_date = f"{year}-{mon_num}-{day}"
            batch.append((
                        row[indices['Symbol']],
                        formatted_date,
                        open_val,
                        high_val,
                        low_val,
                        close_val,
                        volume_val,
                        market
                    ))
    insert_sql = f"""
    INSERT INTO {table_name} (
        Symbol, Date, Open, High, Low, Close, Volume, market
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """
    cur = conn.cursor()
    cur.executemany(insert_sql, batch)
    conn.commit()
    return cur.rowcount


def load_all_csvs_to_db(conn: sqlite3.Connection, table_name: str):
    """
    Scans the RAW_CSV_DIR for market folders and loads all
    CSV files found within into the database.
    
    Assumes `unzip_all_files` has been run first.
    """
    print("Loading unzipped CSVs into database...")
    total_rows = 0
    
    # Iterate through market subdirectories
    for market_dir in RAW_CSV_DIR.iterdir():
        if market_dir.is_dir():
            market_name = market_dir.name
            print(f"--- Loading Market: {market_name} ---")
            for csv_path in market_dir.glob("*.csv"):
                rows = load_single_csv_to_db(conn, csv_path, market_name, table_name)
                if rows > 0:
                    print(f"  - Loaded {rows} rows from {csv_path.name}")
                    total_rows += rows
    print(f"Database load complete. Loaded {total_rows} total rows.")



def execute_sql_command(conn, sql_query):
    """Execute the given SQL query"""
    cur = conn.cursor()
    cur.execute(sql_query)
    conn.commit()
    return None


def create_stock_table(conn: sqlite3.Connection, table_name: str) -> None:
    """Create an table for stock data"""
    create_table_stock = f"""
    CREATE TABLE IF NOT EXISTS {table_name} (
        Symbol TEXT,
        Date TEXT,
        Open REAL,
        High REAL,
        Low REAL,
        Close REAL,
        Volume INTEGER,
        market TEXT,
        PRIMARY KEY (Date, Symbol)
    )
    """
    execute_sql_command(conn, create_table_stock)
    index_sql = f"CREATE INDEX IF NOT EXISTS idx_symbol ON {table_name} (Symbol)"
    execute_sql_command(conn, index_sql)
    index_sql_year = f"CREATE INDEX IF NOT EXISTS idx_year ON {table_name} (strftime('%Y', Date))"
    execute_sql_command(conn, index_sql_year)


def create_and_load_stock_data(table_name) -> None:
    unzip_all_files()
    conn = create_db_connection()
    create_stock_table(conn, table_name)
    load_all_csvs_to_db(conn, table_name)
    conn.close()