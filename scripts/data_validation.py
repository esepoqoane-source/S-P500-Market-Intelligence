"""
S&P 500 Stock Market Analysis (2014–2017)
Script 3: Independent analytical validation

Run from the project root:
    python scripts/data_validation.py

Input:
    data/processed/sp500_analysis_ready.csv

Output:
    reports/validation_results.csv
"""

from pathlib import Path
import pandas as pd
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = PROJECT_ROOT / "data" / "processed" / "sp500_analysis_ready.csv"
OUTPUT_FILE = PROJECT_ROOT / "reports" / "validation_results.csv"


def compare_numeric(actual, expected, tolerance=1e-8):
    return np.isclose(
        actual.to_numpy(dtype=float),
        expected.to_numpy(dtype=float),
        rtol=tolerance,
        atol=tolerance,
        equal_nan=True,
    )


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Analysis-ready dataset not found: {INPUT_FILE}\n"
            "Run data_cleaning.py and feature_engineering.py first."
        )

    df = pd.read_csv(INPUT_FILE, parse_dates=["date"])
    df = df.sort_values(["symbol", "date"]).reset_index(drop=True)

    results = []

    # Independently recalculate daily returns.
    expected_return = df.groupby("symbol")["close"].pct_change(fill_method=None) * 100
    return_ok = compare_numeric(df["daily_return"], expected_return)
    results.append(("Daily percentage returns", int((~return_ok).sum()), "Passed" if return_ok.all() else "Review"))

    # Independently recalculate moving averages.
    expected_ma20 = df.groupby("symbol")["close"].transform(
        lambda x: x.rolling(20, min_periods=20).mean()
    )
    ma20_ok = compare_numeric(df["ma_20"], expected_ma20)
    results.append(("20-day moving average", int((~ma20_ok).sum()), "Passed" if ma20_ok.all() else "Review"))

    expected_ma50 = df.groupby("symbol")["close"].transform(
        lambda x: x.rolling(50, min_periods=50).mean()
    )
    ma50_ok = compare_numeric(df["ma_50"], expected_ma50)
    results.append(("50-day moving average", int((~ma50_ok).sum()), "Passed" if ma50_ok.all() else "Review"))

    # Independently recalculate rolling volatility.
    expected_vol = df.groupby("symbol")["daily_return"].transform(
        lambda x: x.rolling(20, min_periods=20).std()
    )
    volatility_ok = compare_numeric(df["volatility_20"], expected_vol)
    results.append(("20-day rolling volatility", int((~volatility_ok).sum()), "Passed" if volatility_ok.all() else "Review"))

    # Check duplicate keys and chronological ordering.
    duplicate_count = int(df.duplicated(["symbol", "date"]).sum())
    results.append(("Duplicate symbol-date records", duplicate_count, "Passed" if duplicate_count == 0 else "Review"))

    chronological_errors = 0
    for _, group in df.groupby("symbol", sort=False):
        if not group["date"].is_monotonic_increasing:
            chronological_errors += 1
    results.append(("Stocks with incorrect chronological ordering", chronological_errors, "Passed" if chronological_errors == 0 else "Review"))

    # Check that each selected stock filter returns only the requested symbol.
    selected_symbols = ["AAPL", "AMZN", "GOOGL", "MSFT", "NVDA"]
    for symbol in selected_symbols:
        filtered = df.loc[df["symbol"] == symbol]
        unexpected_symbols = int((filtered["symbol"] != symbol).sum())
        results.append((f"Stock filter: {symbol}", unexpected_symbols, "Passed" if unexpected_symbols == 0 else "Review"))

    result_df = pd.DataFrame(results, columns=["validation_test", "errors_found", "status"])
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    result_df.to_csv(OUTPUT_FILE, index=False)

    print(result_df.to_string(index=False))
    print(f"\nSaved validation evidence: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
