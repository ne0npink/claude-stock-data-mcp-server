from pathlib import Path
import zipfile
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw_data"

def load_zip(zip_path: Path, market: str) -> pd.DataFrame:
    '''
    Loads the zipped files into one merged dataframe with NASDAQ and NYSE stock data.
    '''
    frames = []
    with zipfile.ZipFile(zip_path) as zf:
        for name in zf.namelist():
            if name.lower().endswith(".csv"):
                with zf.open(name) as f:
                    df = pd.read_csv(f)
                    df["market"] = market
                    frames.append(df)
    return pd.concat(frames, ignore_index=True)

stock_df = pd.concat([
    load_zip(RAW / "NASDAQ_2019.zip", "NASDAQ"),
    load_zip(RAW / "NYSE_2019.zip", "NYSE"),
], ignore_index=True)

print(stock_df.info())

print('Total number of rows:', stock_df.shape[0])

print(stock_df.groupby('market').size())

brka_open = stock_df.loc[stock_df['Symbol'] == 'BRK.A'][['Open', 'Date']].sort_values(by='Open') # Finds all sorted opening prices 
lowest_date = brka_open['Date'].iloc[0] # finds date of the lowest opening price
print('The date on which the stock BRK.A recorded its lowest open price:', lowest_date)

IBM_close = stock_df.loc[stock_df['Symbol'] == 'IBM'][['Close', 'Date']].sort_values(by='Close', ascending=False) # Finds all sorted closing prices
highest_date = IBM_close['Date'].iloc[0] # Finds date of highest closing price 
print('The date on which the stock IBM recorded its highest close price:', highest_date)
