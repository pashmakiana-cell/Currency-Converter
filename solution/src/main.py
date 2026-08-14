"""
Currency Converter (CLI)

A simple command-line tool that converts an amount from one currency
to another using real-time exchange rates from the Frankfurter API
(https://api.frankfurter.app). Exchange rates are cached in memory
for one hour to reduce redundant network requests.
"""

import requests
from cachetools import cached, TTLCache

# Base endpoint for fetching exchange rates (free, no API key required)
BASE_API_URL = "https://api.frankfurter.app/latest"

# In-memory cache: stores up to 100 currency pairs, each valid for 1 hour
cache = TTLCache(maxsize=100, ttl=60 * 60)


@cached(cache)
def get_exchange_rate(base_currency, target_currency):
    """
    Fetch the exchange rate between two currencies.

    Results are cached for 1 hour (per base/target pair) to avoid
    making repeated API calls for the same conversion.

    Args:
        base_currency (str): The currency to convert from (e.g. "USD").
        target_currency (str): The currency to convert to (e.g. "EUR").

    Returns:
        float: The exchange rate such that
               1 unit of base_currency = rate units of target_currency.

    Raises:
        ConnectionError: If the request to the exchange rate API fails.
        ValueError: If the target currency is not found in the API response.
    """
    params = {"from": base_currency, "to": target_currency}

    try:
        response = requests.get(BASE_API_URL, params=params, timeout=30)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        raise ConnectionError(f"Failed to reach the exchange rate API: {e}")

    data = response.json()

    # Guard against invalid or unsupported currency codes
    if target_currency not in data.get("rates", {}):
        raise ValueError("Invalid target currency.")

    return data["rates"][target_currency]


def convert_currency(amount, exchange_rate):
    """
    Convert an amount using a given exchange rate.

    Args:
        amount (float): The amount of money to convert.
        exchange_rate (float): The rate to apply (target units per 1 base unit).

    Returns:
        float: The converted amount in the target currency.
    """
    return amount * exchange_rate


def main():
    """
    Run the interactive CLI currency converter.

    Prompts the user for a base currency, target currency, and amount,
    then prints the converted result. Handles invalid input and network
    errors gracefully.
    """
    base_currency = input("enter your base country ").upper()
    target_currency = input("enter your target country ").upper()

    try:
        amount = float(input("enter your amount of you want "))
    except ValueError:
        print("Invalid amount entered.")
        return

    try:
        exchange_rate = get_exchange_rate(base_currency, target_currency)
    except (ValueError, ConnectionError) as e:
        print(f"Error: {e}")
        return

    result = convert_currency(amount, exchange_rate)
    print(f"{amount} {base_currency} = {result:.2f} {target_currency}")


if __name__ == "__main__":
    main()
