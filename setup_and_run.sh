#!/usr/bin/env bash
set -euo pipefail

ENV_FILE=".env"
SCRIPT="fetch_egypt_stocks.py"
OUTPUT="egyptian_stocks_historical_2025-04-01_to_2026-02-12.csv"

if ! command -v python >/dev/null 2>&1; then
  echo "❌ Python is not installed. Please install Python 3 first."
  exit 1
fi

if [ ! -f "$ENV_FILE" ]; then
  touch "$ENV_FILE"
fi

if ! grep -q '^FMP_API_KEY=' "$ENV_FILE" 2>/dev/null; then
  echo "Paste your Financial Modeling Prep API key (or press Enter to use demo):"
  read -r KEY
  if [ -n "$KEY" ]; then
    echo "FMP_API_KEY=$KEY" >> "$ENV_FILE"
  else
    echo "FMP_API_KEY=demo" >> "$ENV_FILE"
  fi
fi

set -a
# shellcheck disable=SC1090
source "$ENV_FILE"
set +a

echo "▶ Running export..."
python "$SCRIPT"

echo "\n✅ Done. Output file: $OUTPUT"
if command -v wc >/dev/null 2>&1; then
  echo "Rows in file:"
  wc -l "$OUTPUT" || true
fi
