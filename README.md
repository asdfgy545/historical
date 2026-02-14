# Egyptian Stocks Historical CSV Export (Set up for you)

This project downloads **all Egyptian stocks (EGX)** historical data from:
- **2025-04-01** to **2026-02-12**

Output CSV:
- `egyptian_stocks_historical_2025-04-01_to_2026-02-12.csv`

## Fastest way (one command)

```bash
bash setup_and_run.sh
```

This script will:
1. Check Python exists.
2. Create `.env` if missing.
3. Ask for your API key once.
4. Run the exporter.
5. Show output row count.

## Manual way

1. Copy env template:
```bash
cp .env.example .env
```

2. Edit `.env` and set your key:
```env
FMP_API_KEY=your_key_here
```

3. Run:
```bash
python fetch_egypt_stocks.py
```

## Optional CLI options

```bash
python fetch_egypt_stocks.py \
  --start 2025-04-01 \
  --end 2026-02-12 \
  --output egyptian_stocks_historical_2025-04-01_to_2026-02-12.csv
```

You can also pass API key directly:
```bash
python fetch_egypt_stocks.py --api-key your_key_here
```

## Troubleshooting

- If you see `Tunnel connection failed: 403 Forbidden`, your network/proxy is blocking outbound internet.
- Run this on your local machine or another network.
- If CSV has only 1 line, only header was written (no data rows downloaded).
