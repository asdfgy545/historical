#!/usr/bin/env python3
"""Fetch historical data for all Egyptian-listed stocks into a CSV.

Data source: Financial Modeling Prep API.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass

BASE = "https://financialmodelingprep.com"
DEFAULT_START = "2025-04-01"
DEFAULT_END = "2026-02-12"
DEFAULT_OUTPUT = "egyptian_stocks_historical_2025-04-01_to_2026-02-12.csv"


@dataclass
class Stock:
    symbol: str
    name: str
    exchange: str


def get_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "historical-egx-fetcher/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_egx_symbols(api_key: str) -> list[Stock]:
    url = f"{BASE}/api/v3/available-traded/list?apikey={urllib.parse.quote(api_key)}"
    data = get_json(url)
    stocks: list[Stock] = []
    for item in data:
        ex_short = (item.get("exchangeShortName") or "").upper()
        ex_name = (item.get("exchange") or "")
        if ex_short == "EGX" or "egypt" in ex_name.lower() or "cairo" in ex_name.lower():
            symbol = (item.get("symbol") or "").strip()
            if symbol:
                stocks.append(Stock(symbol=symbol, name=item.get("name") or "", exchange=ex_name))
    uniq = {s.symbol: s for s in stocks}
    return [uniq[k] for k in sorted(uniq)]


def fetch_historical(symbol: str, start_date: str, end_date: str, api_key: str):
    symbol_q = urllib.parse.quote(symbol, safe="")
    url = (
        f"{BASE}/api/v3/historical-price-full/{symbol_q}"
        f"?from={start_date}&to={end_date}&apikey={urllib.parse.quote(api_key)}"
    )
    data = get_json(url)
    return data.get("historical") or []


def load_env_file(path: str = ".env") -> None:
    if not os.path.exists(path):
        return
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                key = key.strip()
                value = value.strip().strip('"').strip("'")
                os.environ.setdefault(key, value)
    except OSError:
        pass


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Download Egyptian stocks historical data to CSV")
    parser.add_argument("--start", default=DEFAULT_START, help=f"Start date YYYY-MM-DD (default: {DEFAULT_START})")
    parser.add_argument("--end", default=DEFAULT_END, help=f"End date YYYY-MM-DD (default: {DEFAULT_END})")
    parser.add_argument("--output", default=DEFAULT_OUTPUT, help=f"Output CSV path (default: {DEFAULT_OUTPUT})")
    parser.add_argument("--api-key", default=None, help="FMP API key (overrides FMP_API_KEY env var)")
    return parser.parse_args()


def main() -> int:
    load_env_file()
    args = parse_args()

    start_date = args.start
    end_date = args.end
    out_csv = args.output
    api_key = args.api_key or os.getenv("FMP_API_KEY", "demo")

    print("Fetching EGX symbol list...")
    try:
        symbols = fetch_egx_symbols(api_key)
    except urllib.error.URLError as e:
        symbols = []
        print(f"Network error while fetching symbols: {e}", file=sys.stderr)
        print("Tip: run this script on a network with direct internet access and set FMP_API_KEY.", file=sys.stderr)
    if not symbols:
        print("No Egyptian symbols found from API response.", file=sys.stderr)

    headers = [
        "symbol",
        "name",
        "exchange",
        "date",
        "open",
        "high",
        "low",
        "close",
        "adjClose",
        "volume",
        "unadjustedVolume",
        "change",
        "changePercent",
        "vwap",
        "label",
        "changeOverTime",
    ]

    rows = []
    for idx, stock in enumerate(symbols, 1):
        try:
            hist = fetch_historical(stock.symbol, start_date, end_date, api_key)
        except urllib.error.HTTPError as e:
            print(f"[{idx}/{len(symbols)}] {stock.symbol}: HTTP {e.code}; skipped", file=sys.stderr)
            continue
        except Exception as e:
            print(f"[{idx}/{len(symbols)}] {stock.symbol}: {e}; skipped", file=sys.stderr)
            continue

        print(f"[{idx}/{len(symbols)}] {stock.symbol}: {len(hist)} rows")
        for d in hist:
            row = {"symbol": stock.symbol, "name": stock.name, "exchange": stock.exchange}
            for key in headers[3:]:
                row[key] = d.get(key)
            rows.append(row)
        time.sleep(0.12)

    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {out_csv}")
    if len(rows) == 0:
        print("No rows were downloaded. If you are a beginner: check internet access, then set FMP_API_KEY and run again.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
