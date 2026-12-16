
import requests

from database import create_database, save_crypto_price


def get_crypto_prices():
    url = "https://api.coingecko.com/api/v3/simple/price"

    params = {
        "ids": "bitcoin,ethereum,solana",
        "vs_currencies": "usd"
    }

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()

        data = response.json()

        print("\nCryptocurrency Market Prices")
        print("----------------------------")

        for coin, price in data.items():
            print(f"{coin.title()}: ${price['usd']}")
            save_crypto_price(coin.title(), price['usd'])

    except requests.RequestException as error:
        print("API request failed:", error)


if __name__ == "__main__":
    create_database()
    get_crypto_prices()
