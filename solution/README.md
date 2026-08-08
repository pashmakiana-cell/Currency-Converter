# Currency Converter — CLI

This is the command-line version of the currency converter tool. It contains the core logic of the project, which is also used directly by the web version (`by_streamlit/app.py`).

## 📂 Structure

```
solution/
├── README.md
└── src/
    └── main.py
```

## 🔧 Main Functions (`src/main.py`)

| Function | Description |
|---|---|
| `get_exchange_rate(base_currency, target_currency)` | Gets the exchange rate between two currencies from the [Frankfurter API](https://api.frankfurter.app). The result is cached for 1 hour (`cachetools.TTLCache`). |
| `convert_currency(amount, exchange_rate)` | Converts an amount using the given exchange rate. |
| `main()` | Asks the user for the base currency, target currency, and amount, then prints the result. |

## ▶️ How to Run

Run this command from the **project root** (not from inside this folder):

```bash
python -m solution.src.main
```

### Example

```
enter your base country USD
enter your target country EUR
enter your amount of you want 100
100.0 USD = 92.34 EUR
```

## ⚠️ Possible Errors

- Invalid amount → shows an error message and stops safely, without crashing
- Invalid or unsupported currency code → raises `ValueError`
- Network error or API is unreachable → raises `ConnectionError`

## 👤 Author

**Amir Hossein Pashmakian**
- Email : pashmakiana@gmail.com
- LinkedIn: https://www.linkedin.com/in/amirhossein-pashmakian-645909415/
- GitHub: https://github.com/pashmakiana-cell