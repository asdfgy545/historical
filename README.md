# Egyptian Stocks Historical CSV Export (Beginner Friendly)

This project helps you download **historical prices for Egyptian stocks (EGX)** for this period:

- **Start:** `2025-04-01`
- **End:** `2026-02-12`

It creates this file:

- `egyptian_stocks_historical_2025-04-01_to_2026-02-12.csv`

---

## 1) What you need

- Python 3.10+ (or any modern Python 3)
- Internet access
- (Recommended) a free API key from Financial Modeling Prep

---

## 2) Get a free API key (recommended)

1. Go to: https://site.financialmodelingprep.com/
2. Create a free account.
3. Copy your API key.

---

## 3) Run the script

From this folder, run:

```bash
python fetch_egypt_stocks.py
```

If you have an API key, run:

```bash
export FMP_API_KEY=your_key_here
python fetch_egypt_stocks.py
```

> On Windows PowerShell:
>
> ```powershell
> $env:FMP_API_KEY="your_key_here"
> python fetch_egypt_stocks.py
> ```

---

## 4) Check that it worked

Run:

```bash
wc -l egyptian_stocks_historical_2025-04-01_to_2026-02-12.csv
```

- If the number is **more than 1**, you have data rows.
- If it is **1**, only the header exists (usually network/API issue).

---

## 5) Common problems

### Problem: `Tunnel connection failed: 403 Forbidden`
This usually means your environment blocks outbound internet.

What to do:
- Run the script on your local machine/home internet.
- Or use a network without that proxy restriction.

### Problem: Empty CSV (only header)
- Make sure your API key is valid.
- Try again after a minute (rate limit).
- Run on a network with internet access to the API.

---

## Notes

- The script is intentionally simple and uses only Python standard library modules.
- It always writes a CSV file, even when no data could be downloaded.
