from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from aisunstrategy_mcp import fetch_kalshi_markets, fetch_polymarket_odds, fetch_us_treasury_tga_liquidity


def main() -> None:
    print("1. Polymarket Top 24h Volume Markets (with overround % & spread bps):")
    for m in fetch_polymarket_odds(max_results=3):
        print(f"   - {m['question']} | YES={m['yesImpliedProb']} | Overround={m['overroundPct']}% | Spread={m['spreadBps']}bps | 24hVol=${m['volume24hrUsd']:,.0f}")

    print("\n2. Kalshi CFTC-Regulated Non-Parlay Markets:")
    for k in fetch_kalshi_markets(max_results=3):
        print(f"   - {k['title']} ({k['category']}) | Mid={k['midProbPct']}% | Spread={k['spreadBps']}bps")

    print("\n3. Official US Treasury Daily TGA Liquidity & National Debt:")
    for r in fetch_us_treasury_tga_liquidity(days=2):
        print(f"   - {r['recordDate']} | Close=${r['tgaClosingBillionsUsd']}B | Delta={r['dailyTgaChangeBillionsUsd']}B | {r['liquiditySignal']} | Debt=${r['totalPublicDebtTrillionsUsd']}T")


if __name__ == "__main__":
    main()
