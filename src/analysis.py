import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "crypto.db"
REPORT_DIR = Path(__file__).resolve().parent.parent / "reports"

def run_analysis():
    REPORT_DIR.mkdir(exist_ok=True)

    connection = sqlite3.connect(DB_PATH)

    queries = {
        "top_10_market_cap": """
            SELECT coin_id, market_cap
            FROM crypto_prices
            ORDER BY market_cap DESC
            LIMIT 10
        """,
        "average_price": """
            SELECT AVG(price_usd) AS average_price
            FROM crypto_prices
        """,
        "highest_price": """
            SELECT coin_id, price_usd
            FROM crypto_prices
            ORDER BY price_usd DESC
            LIMIT 1
        """,
        "lowest_price": """
            SELECT coin_id, price_usd
            FROM crypto_prices
            ORDER BY price_usd ASC
            LIMIT 1
        """
    }

    for name, query in queries.items():
        df = pd.read_sql_query(query, connection)
        df.to_csv(REPORT_DIR / f"{name}.csv", index=False)
        print(f"Created {name}.csv")

    connection.close()

if __name__ == "__main__":
    run_analysis()