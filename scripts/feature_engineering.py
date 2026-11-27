"""
S&P 500 Stock Market Analysis (2014–2017)
Script 2: Feature engineering

Run from the project root:
    python scripts/feature_engineering.py

Input:
    data/processed/sp500_cleaned.csv

Output:
    data/processed/sp500_analysis_ready.csv
"""

from pathlib import Path
import pandas as pd
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = PROJECT_ROOT / "data" / "processed" / "sp500_cleaned.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "sp500_analysis_ready.csv"


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Cleaned dataset not found: {INPUT_FILE}\n"
            "Run scripts/data_cleaning.py first."
        )

    df = pd.read_csv(INPUT_FILE, parse_dates=["date"])
    required = {"symbol", "date", "close", "daily_return"}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Required columns missing from cleaned data: {sorted(missing)}")

    df = df.sort_values(["symbol", "date"]).reset_index(drop=True)

    # Recalculate key features so this script is reproducible on its own.
    grouped_close = df.groupby("symbol")["close"]
    df["previous_close"] = grouped_close.shift(1)
    df["daily_price_change"] = df["close"] - df["previous_close"]
    df["daily_return"] = grouped_close.pct_change(fill_method=None) * 100

    df["daily_trading_range"] = df["high"] - df["low"]
    df["ma_20"] = grouped_close.transform(
        lambda values: values.rolling(window=20, min_periods=20).mean()
    )
    df["ma_50"] = grouped_close.transform(
        lambda values: values.rolling(window=50, min_periods=50).mean()
    )
    df["volatility_20"] = df.groupby("symbol")["daily_return"].transform(
        lambda values: values.rolling(window=20, min_periods=20).std()
    )
    df["cumulative_return"] = df.groupby("symbol")["daily_return"].transform(
        lambda values: ((1 + values / 100).cumprod() - 1) * 100
    )

    df["extreme_return"] = df["daily_return"].abs() > 20
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["month_name"] = df["date"].dt.month_name()
    df["quarter"] = df["date"].dt.quarter

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)

    print(f"Saved analysis-ready dataset: {OUTPUT_FILE}")
    print(f"Rows: {len(df):,}")
    print(f"Symbols: {df['symbol'].nunique():,}")
    print(f"Date range: {df['date'].min().date()} to {df['date'].max().date()}")
    print("\nMissing values in engineered features:")
    print(
        df[["daily_return", "ma_20", "ma_50", "volatility_20", "cumulative_return"]]
        .isna().sum()
    )


if __name__ == "__main__":
    main()
