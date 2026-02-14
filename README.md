# Egyptian Stocks Historical CSV Export

This repository includes a script that exports all Egyptian Exchange (EGX) stocks historical data from **2025-04-01** to **2026-02-12** into:

- `egyptian_stocks_historical_2025-04-01_to_2026-02-12.csv`

## Run

```bash
python fetch_egypt_stocks.py
```

Optional API key:

```bash
export FMP_API_KEY=your_key_here
python fetch_egypt_stocks.py
```

The script uses Financial Modeling Prep endpoints and writes a CSV even if zero rows are returned.
