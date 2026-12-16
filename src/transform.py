
import json
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"


def read_raw_files():
    """Read all raw cryptocurrency JSON snapshots."""
    frames = []

    files = sorted(RAW_DIR.glob("markets_*.json"))

    if not files:
        raise FileNotFoundError(f"No raw JSON files found in {RAW_DIR}")

    for file_path in files:
        with open(file_path, "r", encoding="utf-8") as file:
            content = json.load(file)

        if isinstance(content, dict):
            records = content.get("data", [])
            extracted_at = content.get("extracted_at")
        elif isinstance(content, list):
            records = content
            extracted_at = None
        else:
            continue

        if not extracted_at:
            extracted_at = file_path.stem.replace("markets_", "")

        if records:
            df = pd.DataFrame(records)
            df["extracted_at"] = extracted_at
            frames.append(df)

    if not frames:
        raise ValueError("No cryptocurrency records were found.")

    return pd.concat(frames, ignore_index=True)


def clean(df):
    """Clean and standardise cryptocurrency data."""
    df = df.copy()

    rename_columns = {
        "id": "coin_id",
        "current_price": "price_usd",
        "total_volume": "volume_24h_usd",
        "high_24h": "high_24h_usd",
        "low_24h": "low_24h_usd",
        "price_change_percentage_24h": "pct_change_24h",
    }

    df = df.rename(columns=rename_columns)

    required_columns = [
        "coin_id",
        "symbol",
        "name",
        "price_usd",
        "market_cap",
        "market_cap_rank",
        "volume_24h_usd",
        "high_24h_usd",
        "low_24h_usd",
        "pct_change_24h",
        "circulating_supply",
        "last_updated",
        "extracted_at",
    ]

    for column in required_columns:
        if column not in df.columns:
            df[column] = None

    df["symbol"] = df["symbol"].astype("string").str.strip().str.upper()
    df["name"] = df["name"].astype("string").str.strip()

    numeric_columns = [
        "price_usd",
        "market_cap",
        "market_cap_rank",
        "volume_24h_usd",
        "high_24h_usd",
        "low_24h_usd",
        "pct_change_24h",
        "circulating_supply",
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df["last_updated"] = pd.to_datetime(
        df["last_updated"], errors="coerce", utc=True
    )

    df["extracted_at"] = pd.to_datetime(
        df["extracted_at"], errors="coerce", utc=True
    )

    before = len(df)

    df = df.dropna(
        subset=["coin_id", "price_usd", "extracted_at"]
    )

    df = df[df["price_usd"] > 0]

    df = df.drop_duplicates(
        subset=["coin_id", "extracted_at"],
        keep="last"
    )

    print(f"Rows before cleaning: {before}")
    print(f"Rows after cleaning: {len(df)}")
    print(f"Rows removed during cleaning: {before - len(df)}")

    return df[required_columns]


def add_derived_columns(df):
    """Calculate additional market-data measurements."""
    df = df.copy()

    if all(
        column in df.columns
        for column in ["high_24h_usd", "low_24h_usd", "price_usd"]
    ):
        df["price_range_24h_pct"] = (
            (df["high_24h_usd"] - df["low_24h_usd"])
            / df["price_usd"]
        ) * 100

    if all(
        column in df.columns
        for column in ["volume_24h_usd", "market_cap"]
    ):
        df["volume_to_mcap"] = (
            df["volume_24h_usd"]
            / df["market_cap"].replace(0, pd.NA)
        )

    return df


def validate(df):
    """Check the cleaned data for common quality problems."""
    print("\nValidation results:")

    if df["coin_id"].isna().any():
        raise ValueError("Missing coin IDs found.")

    if df["price_usd"].isna().any() or (df["price_usd"] <= 0).any():
        raise ValueError("Invalid or non-positive prices found.")

    if df["extracted_at"].isna().any():
        raise ValueError("Missing extraction timestamps found.")

    if df.duplicated(["coin_id", "extracted_at"]).any():
        raise ValueError("Duplicate coin and snapshot records found.")

    # Extra check 1: rank must be unique within each snapshot.
    ranked = df.dropna(subset=["market_cap_rank"])

    if ranked.duplicated(
        ["extracted_at", "market_cap_rank"]
    ).any():
        raise ValueError("Duplicate market-cap ranks found in a snapshot.")

    # Extra check 2: warn about unusually large percentage changes.
    unusual = df["pct_change_24h"].abs() > 90

    if unusual.any():
        print(
            f"WARNING: {unusual.sum()} records have "
            "24-hour price changes outside +/-90%."
        )

    print("All validation checks passed!")
    return True


def test_invalid_price(df):
    """Test that invalid prices are detected."""
    print("\nTesting invalid price detection...")

    test_df = df.copy()

    if test_df.empty:
        print("Test skipped: no records available.")
        return

    test_df.loc[test_df.index[0], "price_usd"] = -1

    try:
        validate(test_df)
    except ValueError as error:
        print(f"SUCCESS: Invalid price correctly detected: {error}")
        return

    raise AssertionError("Invalid price was not detected!")


if __name__ == "__main__":
    raw_df = read_raw_files()
    clean_df = clean(raw_df)
    clean_df = add_derived_columns(clean_df)
    validate(clean_df)
    test_invalid_price(clean_df)

    print("\nTRANSFORMATION COMPLETED SUCCESSFULLY!")
