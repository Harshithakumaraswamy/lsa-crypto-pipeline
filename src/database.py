
import sqlite3
import os

# Create the database folder path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "crypto_market.db")


def create_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS crypto_prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            coin_name TEXT NOT NULL,
            price_usd REAL NOT NULL,
            recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

    print("Database and table created successfully!")


if __name__ == "__main__":
    create_database()

def save_crypto_price(coin_name, price_usd):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO crypto_prices (coin_name, price_usd)
        VALUES (?, ?)
    """, (coin_name, price_usd))

    conn.commit()
    conn.close()

    print(f"{coin_name} price saved successfully!")