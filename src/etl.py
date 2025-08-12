import pandas as pd
from pathlib import Path

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
PROC_DIR = Path(__file__).resolve().parents[1] / "data" / "processed"
PROC_DIR.mkdir(parents=True, exist_ok=True)

def load_banking():
    """Load main banking CSV if present."""
    csv = RAW_DIR / "banking.csv"
    if not csv.exists():
        raise FileNotFoundError(f"{csv} not found")
    return pd.read_csv(csv)

def summarize(df: pd.DataFrame):
    """Return simple column summary."""
    return df.describe(include="all")

def save_processed(df: pd.DataFrame, name: str = "banking_clean.csv"):
    out = PROC_DIR / name
    df.to_csv(out, index=False)
    return out