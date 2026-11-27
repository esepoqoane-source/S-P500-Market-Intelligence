"""
S&P 500 Stock Market Analysis (2014–2017)
Script 1: Data cleaning and preparation

Run from the project root:
    python scripts/data_cleaning.py

Expected input:
    data/raw/S&P 500 Stock Prices 2014-2017.csv

Output:
    data/processed/sp500_cleaned.csv
    reports/data_quality_summary.csv
"""

from pathlib import Path
import pandas as pd
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = PROJECT_ROOT / "data" / "raw" / "S&P 500 Stock Prices 2014-2017.csv"
OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"
REPORT_DIR = PROJECT_ROOT / "reports"
OUTPUT_FILE = OUTPUT_DIR / "sp500_cleaned.csv"
QUALITY_FILE = REPORT_DIR / "data_quality_summary.csv"

REQUIRED_COLUMNS = ["symbol", "date", "open", "high", "low", "close", "volume"]


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {INPUT_FILE}\n"
            "Place the original CSV in data/raw/ or update INPUT_FILE."
        )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(INPUT_FILE)
    df.columns = df.columns.str.strip().str.lower()

    missing_columns = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_columns:
        raise ValueError(
            f"Required columns missing: {missing_columns}. "
            f"Columns found: {df.columns.tolist()}"
        )

    original_rows = len(df)

    # Standardise symbol text and convert data types.
    df["symbol"] = df["symbol"].astype("string").str.strip().str.upper()
    df["date"] = pd.to_datetime(df["date"], format="%m/%d/%Y", errors="coerce")

    numeric_columns = ["open", "high", "low", "close", "volume"]
    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    invalid_dates = int(df["date"].isna().sum())
    missing_symbol = int(df["symbol"].isna().sum())

    # Remove rows that cannot be identified by a symbol and valid trading date.
    df = df.dropna(subset=["symbol", "date"]).copy()

    # Check duplicates using the natural stock-date key.
    duplicate_stock_dates = int(df.duplicated(subset=["symbol", "date"]).sum())
    df = df.drop_duplicates(subset=["symbol", "date"], keep="first").copy()

    # Keep questionable market observations for transparency; flag rather than silently delete.
    df["invalid_high_low"] = df["high"].notna() & df["low"].notna() & (df["high"] < df["low"])
    df["invalid_open"] = (
        df["open"].notna() & df["high"].notna() & df["low"].notna()
        & ((df["open"] > df["high"]) | (df["open"] < df["low"]))
    )
    df["invalid_close"] = (
        df["close"].notna() & df["high"].notna() & df["low"].notna()
        & ((df["close"] > df["high"]) | (df["close"] < df["low"]))
    )
    df["invalid_ohlc"] = df[
        ["invalid_high_low", "invalid_open", "invalid_close"]
    ].any(axis=1)

    df["missing_ohlc"] = df[["open", "high", "low", "close"]].isna().any(axis=1)
    df["missing_volume"] = df["volume"].isna()
    df["zero_volume"] = df["volume"].eq(0)

    # Chronological ordering is essential for lag and rolling calculations.
    df = df.sort_values(["symbol", "date"]).reset_index(drop=True)

    # Recalculate prior close and daily return within each stock.
    df["previous_close"] = df.groupby("symbol")["close"].shift(1)
    df["daily_price_change"] = df["close"] - df["previous_close"]
    df["daily_return"] = (
        df.groupby("symbol")["close"].pct_change(fill_method=None) * 100
    )

    df["extreme_return"] = df["daily_return"].abs() > 20
    df["daily_trading_range"] = df["high"] - df["low"]

    # Calendar fields.
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["month_name"] = df["date"].dt.month_name()
    df["quarter"] = df["date"].dt.quarter

    df.to_csv(OUTPUT_FILE, index=False)

    quality_rows = [
        ("original_records", original_rows),
        ("records_after_removing_invalid_keys_and_duplicates", len(df)),
        ("invalid_dates_in_original_data", invalid_dates),
        ("missing_symbols_in_original_data", missing_symbol),
        ("duplicate_symbol_date_records_removed", duplicate_stock_dates),
        ("missing_ohlc_records", int(df["missing_ohlc"].sum())),
        ("invalid_ohlc_records", int(df["invalid_ohlc"].sum())),
        ("extreme_daily_return_records_abs_gt_20_percent", int(df["extreme_return"].sum())),
        ("missing_volume_records", int(df["missing_volume"].sum())),
        ("zero_volume_records", int(df["zero_volume"].sum())),
        ("unique_symbols", int(df["symbol"].nunique())),
        ("unique_trading_dates", int(df["date"].nunique())),
        ("first_trading_date", str(df["date"].min().date())),
        ("last_trading_date", str(df["date"].max().date())),
    ]
    pd.DataFrame(quality_rows, columns=["metric", "value"]).to_csv(QUALITY_FILE, index=False)

    print(f"Saved cleaned dataset: {OUTPUT_FILE}")
    print(f"Saved data-quality summary: {QUALITY_FILE}")
    print(f"Original records: {original_rows:,}")
    print(f"Prepared records: {len(df):,}")
    print(f"Unique symbols: {df['symbol'].nunique():,}")
    print(f"Trading dates: {df['date'].nunique():,}")


if __name__ == "__main__":
    main()
