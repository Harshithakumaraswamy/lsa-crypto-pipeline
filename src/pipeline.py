
import argparse
import logging
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.extract import get_session, fetch_markets, save_raw
from src.transform import read_raw_files, clean, add_derived_columns, validate
from src.load import load_data

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_pipeline(skip_extract=False, backfill=False):
    print("\n========== CRYPTO ETL PIPELINE ==========")

    # 1. EXTRACT
    if not skip_extract:
        print("\nSTEP 1: EXTRACT")
        session = get_session()
        coins = fetch_markets(session, currency="usd", pages=1)

        if not coins:
            raise RuntimeError("Extraction returned no cryptocurrency data.")

        save_raw(coins)
        print(f"Extracted {len(coins)} cryptocurrency records.")
    else:
        print("\nSTEP 1: EXTRACTION SKIPPED")

    # 2. TRANSFORM
    print("\nSTEP 2: TRANSFORM")
    raw_df = read_raw_files()
    
    if raw_df.empty:
        raise RuntimeError("No raw data found to transform.")

    clean_df = clean(raw_df)
    clean_df = add_derived_columns(clean_df)

    # 3. VALIDATE
    print("\nSTEP 3: VALIDATE")
    validate(clean_df)

    # 4. LOAD
    print("\nSTEP 4: LOAD")
    inserted = load_data(clean_df)

    print(f"New rows inserted: {inserted}")
    print("\n========== PIPELINE COMPLETED ==========")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Cryptocurrency ETL pipeline")
    parser.add_argument(
        "--skip-extract",
        action="store_true",
        help="Skip the extraction step"
    )
    parser.add_argument(
        "--backfill",
        action="store_true",
        help="Process all available raw snapshots"
    )

    args = parser.parse_args()
    run_pipeline(
        skip_extract=args.skip_extract,
        backfill=args.backfill
    )
