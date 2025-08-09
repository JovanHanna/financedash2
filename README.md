# Personal Finance Dashboard (Streamlit)

A lightweight Streamlit dashboard to track income, expenses, budgets, and net worth.
Works with a CSV of transactions to start, and has placeholders to plug in Plaid later.

## Quick Start

```bash
# 1) Create & activate a virtualenv (optional but recommended)
pip install -r requirements.txt

# 2) Run the app
streamlit run app.py
```

The app ships with `data/sample_transactions.csv`. Replace it with your own CSV that has columns:
`Date, Account, Type, Category, Description, Amount`

- **Type** should be one of: `Income`, `Expense`, or `Transfer`.
- **Amount** is positive for income, negative for expenses.

## Pages
- **Overview** — KPIs (Net Cash, Income, Expense), charts for cash flow and category spend.
- **Transactions** — Filterable table, bulk-edit categories, CSV export.
- **Budget** — Set monthly budgets per category; shows progress bars and alerts.
- **Settings** — Data source selection (CSV for now), Plaid/API placeholders, and theme toggles.

## Deploying
- **Streamlit Community Cloud**: Push this folder to GitHub, then deploy the repo.
- **Render/Heroku**: Works out of the box; set `PYTHON_VERSION` if needed.
- **PythonAnywhere**: Streamlit isn't a WSGI app. Use Streamlit Community Cloud for the UI and optionally host a PythonAnywhere **backend** for webhooks/APIs (e.g., Plaid).

## Roadmap
- Plaid integration (balances/transactions sync)
- Account grouping, true net worth (assets - liabilities)
- Monthly rollovers and savings goals
- Simple AI insights ("You overspent on Dining by 18% vs last month")