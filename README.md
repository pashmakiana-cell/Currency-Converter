# 💱 Currency Converter

A simple tool that converts an amount from one currency to another using live exchange rates. This project has two versions:

- **CLI** (command line) — in the [`solution/`](./solution) folder
- **Web App** (Streamlit interface) — in the [`by_streamlit/`](./by_streamlit) folder

Both versions use the [Frankfurter API](https://www.frankfurter.app/), a free service that does not require an API key.

## 🚀 Live Demo

Try the Currency Converter online:

👉 [Currency Converter](https://pashmakiana-currency-converter.streamlit.app/)

The application allows you to enter an amount, select a source currency and a target currency, and get the converted amount using current exchange rates.

> **Note:** Exchange rates are retrieved from the Frankfurter API. If the API is temporarily unavailable or slow, the application may not be able to load the currency list or exchange rates.

## 📁 Project Structure

```
.
├── by_streamlit/
│   └── app.py          # Web interface (Streamlit)
└── solution/
    ├── README.md        # Documentation for the CLI version
    └── src/
        └── main.py      # Core conversion logic + CLI version
```

## ⚙️ Requirements

- Python 3.9+
- Required packages:

```bash
pip install requests cachetools streamlit
```

## 🚀 How to Run

### CLI version

```bash
python -m solution.src.main
```

### Web version (Streamlit)

Run this command from the **project root** (not from inside the `by_streamlit` folder), because `app.py` imports from `solution.src.main`:

```bash
streamlit run by_streamlit/app.py
```

> ⚠️ For the import `from solution.src.main import ...` to work, you need empty `__init__.py` files inside `solution/` and `solution/src/`.

## ✨ Features

- Fetches live exchange rates from the [Frankfurter API](https://www.frankfurter.app/)
- Caches exchange rates for 1 hour (using `cachetools` in the CLI version and `st.cache_data` in the web version) to reduce repeated API calls
- Handles errors for network issues and invalid currency codes

## 📄 License

This project was built for learning and practice purposes.

## 👤 Author

**Amir Hossein Pashmakian**
- Email : pashmakiana@gmail.com
- LinkedIn: https://www.linkedin.com/in/amirhossein-pashmakian-645909415/
- GitHub: https://github.com/pashmakiana-cell
