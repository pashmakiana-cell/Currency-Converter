"""
Currency Converter (Streamlit Web App)

A Streamlit-based UI for converting amounts between currencies.
Reuses the exchange-rate fetching and conversion logic from
solution.src.main, and displays the result with Streamlit widgets.
"""

import streamlit as st
import requests
import sys
from pathlib import Path

# Add project root to Python path
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

import streamlit as st
import requests

from solution.src.main import get_exchange_rate, convert_currency

st.title(":dollar: Currency Converter")

st.markdown("""
This tool allows you to instantly convert amounts between different currencies 🌍.
Enter the amount and choose the currencies to see the result.
""")

@st.cache_data(ttl=60 * 60)
def get_supported_currencies():
    """
    Fetch the list of currencies supported by the Frankfurter API.

    Cached with Streamlit's cache_data for 1 hour, since this list rarely
    changes and would otherwise be re-fetched on every Streamlit rerun
    (e.g. every button click or widget interaction).

    Returns:
        dict: A mapping of currency codes to their full names
              (e.g. {"USD": "United States Dollar", ...}).

    Raises:
        requests.exceptions.RequestException: If the request to the API fails.
    """
    response = requests.get("https://api.frankfurter.app/currencies", timeout=10)
    response.raise_for_status()
    return response.json()


# Fetch the list of supported currencies to populate the dropdowns.
# Wrapped in try/except so a network failure doesn't crash the app.
try:
    currencies = get_supported_currencies()
except requests.exceptions.RequestException as e:
    st.error(f"Failed to load currency list: {e}")
    st.stop()  # Stop execution here since the app can't function without this data

# --- User inputs ---
base_currency = st.selectbox("chose one", list(currencies.keys()))
target_currency = st.selectbox("chose one for pay", list(currencies.keys()))
amount = st.number_input("Choose an amount", min_value=0.0, value=1.0, step=1.0)

# --- Conversion is only triggered when the user clicks the button,
# to avoid unnecessary API calls on every widget interaction ---
if st.button("change"):
    try:
        exchange_rate = get_exchange_rate(base_currency, target_currency)
        result = convert_currency(amount, exchange_rate)

        # Display the "from" and "to" amounts side by side
        col1, col2 = st.columns(2)
        with col1:
            st.metric("From", f"{amount:.2f} {base_currency}")
        with col2:
            st.metric("To", f"{result:.2f} {target_currency}")

        st.caption(
            f"Exchange Rate: 1 {base_currency} = {exchange_rate:.4f} {target_currency}"
        )
    except (ValueError, ConnectionError) as e:
        st.error(f"Error: {e}")
