from pathlib import Path
import zipfile
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw_data"

def load_zip(zip_path: Path, market: str) -> pd.DataFrame:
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
