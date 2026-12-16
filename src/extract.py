
import os
import json
import time
import logging
import argparse
from pathlib import Path
from datetime import datetime, timezone

import requests
from dotenv import load_dotenv


# --------------------------------------------------
# 1. PROJECT SETTINGS
# --------------------------------------------------

load_dotenv()

API_URL = "https://api.coingecko.com/api/v3/coins/markets"

API_KEY = os.getenv("COINGECKO_API_KEY")

MAX_RETRIES = 3
RETRY_DELAY = 5

RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 2. LOGGING
# --------------------------------------------------

LOG_DIR = Path("logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(
            LOG_DIR / "extract.log",
            encoding="utf-8"
        )
    ]
)

logger = logging.getLogger(__name__)


# --------------------------------------------------
# 3. CREATE API SESSION
# --------------------------------------------------

def get_session():

    session = requests.Session()

    if API_KEY:
        session.headers.update({
            "x-cg-demo-api-key": API_KEY
        })
    else:
        logger.warning(
            "CoinGecko API key not found in .env file."
        )

    return session


# --------------------------------------------------
# 4. CHECK API CONNECTION
# --------------------------------------------------

def ping(session):

    url = "https://api.coingecko.com/api/v3/ping"

    response = session.get(url, timeout=30)
    response.raise_for_status()

    logger.info("CoinGecko API is reachable")

    return True


# --------------------------------------------------
# 5. FETCH CRYPTOCURRENCY DATA
# --------------------------------------------------

def fetch_markets(session, currency="usd", pages=1):

    all_coins = []

    for page in range(1, pages + 1):

        params = {
            "vs_currency": currency,
            "order": "market_cap_desc",
            "per_page": 100,
            "page": page
        }

        for attempt in range(MAX_RETRIES):

            try:
                response = session.get(
                    API_URL,
                    params=params,
                    timeout=30
                )

                if response.status_code == 429:

                    wait_time = RETRY_DELAY * (attempt + 1)

                    logger.warning(
                        "Rate limit reached. Waiting %s seconds.",
                        wait_time
                    )

                    time.sleep(wait_time)
                    continue

                response.raise_for_status()
                break

            except requests.RequestException:

                if attempt == MAX_RETRIES - 1:
                    raise

                wait_time = RETRY_DELAY * (attempt + 1)

                logger.warning(
                    "Request failed. Retrying in %s seconds.",
                    wait_time
                )

                time.sleep(wait_time)

        else:
            raise RuntimeError(
                "Maximum retries reached. Request unsuccessful."
            )

        coins = response.json()

        if not isinstance(coins, list):
            raise ValueError(
                "Unexpected API response format."
            )

        logger.info(
            "Page %s: fetched %s records",
            page,
            len(coins)
        )

        all_coins.extend(coins)

        if len(coins) < 90:
            logger.warning(
                "Fewer than 90 records returned on page %s.",
                page
            )

        if page < pages:
            time.sleep(3)

    return all_coins


# --------------------------------------------------
# 6. SAVE RAW JSON DATA
# --------------------------------------------------

def save_raw(coins):

    timestamp = datetime.now(timezone.utc)

    filename_timestamp = timestamp.strftime(
        "%Y%m%dT%H%M%SZ"
    )

    filename = f"markets_{filename_timestamp}.json"

    filepath = RAW_DIR / filename

    payload = {
        "extracted_at": timestamp.isoformat(),
        "data": coins
    }

    with filepath.open("w", encoding="utf-8") as file:

        json.dump(
            payload,
            file,
            indent=2,
            ensure_ascii=False
        )

    logger.info(
        "Saved %s records to %s",
        len(coins),
        filepath
    )

    return filepath


# --------------------------------------------------
# 7. MAIN PROGRAM
# --------------------------------------------------

def main():

    parser = argparse.ArgumentParser(
        description="Extract cryptocurrency market data"
    )

    parser.add_argument(
        "--pages",
        type=int,
        default=1,
        help="Number of pages to fetch (100 coins per page)"
    )

    parser.add_argument(
        "--currency",
        choices=["usd", "gbp", "eur"],
        default="usd",
        help="Currency for cryptocurrency prices"
    )

    args = parser.parse_args()

    if not 1 <= args.pages <= 25:
        parser.error("--pages must be between 1 and 25")

    session = get_session()

    try:

        ping(session)

        coins = fetch_markets(
            session,
            currency=args.currency,
            pages=args.pages
        )

        filepath = save_raw(coins)

        logger.info("Extraction completed successfully.")
        logger.info("Total records: %s", len(coins))
        logger.info("Output file: %s", filepath)

    except Exception:

        logger.exception("Extraction failed.")
        raise

    finally:
        session.close()


# --------------------------------------------------
# 8. RUN PROGRAM
# --------------------------------------------------

if __name__ == "__main__":
    main()
