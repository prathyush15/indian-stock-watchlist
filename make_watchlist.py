#!/usr/bin/env python3
"""Watchlist tracker for Wipro, Indian Oil Corpn., and Union Bank of India."""

import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

WATCHLIST = [
    {"name": "Wipro", "symbol": "WIPRO.NS", "sector": "IT Services"},
    {"name": "Indian Oil Corpn.", "symbol": "IOC.NS", "sector": "Oil & Gas"},
    {"name": "Union Bank of India", "symbol": "UNIONBANK.NS", "sector": "Banking"},
]

def fetch_quote(symbol: str) -> dict:
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=5d&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    meta = data["chart"]["result"][0]["meta"]
    price = meta.get("regularMarketPrice", 0.0)
    prev = meta.get("chartPreviousClose", price)
    change = round(price - prev, 2)
    pct = round((change / prev) * 100, 2) if prev else 0.0
    return {
        "price": round(price, 2),
        "prev_close": round(prev, 2),
        "change": change,
        "change_pct": pct,
        "currency": meta.get("currency", "INR"),
    }

def main() -> None:
    results = []
    for item in WATCHLIST:
        try:
            quote = fetch_quote(item["symbol"])
        except Exception as exc:
            quote = {"error": str(exc)}
        results.append({**item, **quote})
    payload = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "stocks": results,
    }
    Path("watchlist_data.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Saved watchlist_data.json with {len(results)} stocks.")

if __name__ == "__main__":
    main()
