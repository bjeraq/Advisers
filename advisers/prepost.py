"""Price moves for a few symbols, including pre-market and after-hours.

Used by the weekly earnings watch to see how the market reacted to a report
right after it came out. Reads the public TradingView scanner endpoint (no
connector needed), like advisers.quotes, but for an explicit symbol list.

    python3 -m advisers.prepost --symbols NASDAQ:MU,NYSE:NKE
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Optional

from advisers.quotes import _scan_page

COLUMNS = [
    "name", "description", "close", "change",
    "premarket_close", "premarket_change",
    "postmarket_close", "postmarket_change",
    "market_cap_basic", "volume",
]


def fetch(symbols: list[str], timeout: float = 30.0) -> list[dict]:
    body = {"symbols": {"tickers": symbols}, "columns": COLUMNS}
    payload = _scan_page(body, timeout)
    out = []
    for item in payload.get("data") or []:
        row = dict(zip(COLUMNS, item.get("d", [])))
        row["symbol"] = item.get("s", "")
        out.append(row)
    return out


def main(argv: Optional[list[str]] = None) -> int:
    p = argparse.ArgumentParser(description="سعر وتغير قبل الافتتاح وبعد الإغلاق لرموز محددة")
    p.add_argument("--symbols", required=True,
                   help="رموز كاملة مفصولة بفاصلة، مثل NASDAQ:MU,NYSE:NKE")
    args = p.parse_args(argv)
    syms = [s.strip() for s in args.symbols.split(",") if s.strip()]
    json.dump(fetch(syms), sys.stdout, ensure_ascii=False, indent=1)
    print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
