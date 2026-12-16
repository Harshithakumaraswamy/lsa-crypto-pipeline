
import sqlite3
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "data" / "crypto.db"


def load_data(df, db_path=DB_PATH):
    """
    Load cleaned cryptocurrency data into SQLite.
    Duplicate records are ignored using (coin_id, extracted_at).
    """

    if df.empty:
        print("No data to load.")
        return 0

    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    data = df.copy()

    # Convert datetime values into SQLite-friendly strings.
    for column in data.columns:
        if pd.api.types.is_datetime64_any_dtype(data[column]):
            data[column] = data[column].astype(str)

    if "coin_id" not in data.columns:
        raise ValueError("The DataFrame must contain coin_id.")

    if "extracted_at" not in data.columns:
        raise ValueError("The DataFrame must contain extracted_at.")

    # Create SQLite column definitions based on DataFrame types.
    column_definitions = []

    for column in data.columns:
        if column in ("coin_id", "extracted_at"):
            column_type = "TEXT"
        elif pd.api.types.is_integer_dtype(data[column]):
            column_type = "INTEGER"
        elif pd.api.types.is_numeric_dtype(data[column]):
            column_type = "REAL"
        else:
            column_type = "TEXT"

        column_definitions.append(f'"{column}" {column_type}')

    # Make coin_id + extracted_at the unique record key.
    create_table_sql = f"""
        CREATE TABLE IF NOT EXISTS crypto_prices (
            {", ".join(column_definitions)},
            PRIMARY KEY (coin_id, extracted_at)
        )
    """

    columns = list(data.columns)
    column_names = ", ".join(f'"{column}"' for column in columns)
    placeholders = ", ".join("?" for _ in columns)

    insert_sql = f"""
        INSERT OR IGNORE INTO crypto_prices ({column_names})
        VALUES ({placeholders})
    """

    records = [
        tuple(None if pd.isna(value) else value for value in row)
        for row in data.itertuples(index=False, name=None)
    ]

    with sqlite3.connect(db_path) as connection:
        connection.execute(create_table_sql)
        cursor = connection.executemany(insert_sql, records)
        inserted_rows = cursor.rowcount

    print(f"Rows received: {len(data)}")
    print(f"New rows inserted: {inserted_rows}")
    print(f"Duplicate rows ignored: {len(data) - inserted_rows}")
    print(f"Database location: {db_path}")

    return inserted_rows


if __name__ == "__main__":
    print("Load module is ready.")
    print(f"Database will be saved at: {DB_PATH}")
