from __future__ import annotations

import json
import urllib.request

HEADERS = {"User-Agent": "AiSunStrategy-Quickstart/1.0", "Accept": "*/*"}


def get_json(url: str, extra_headers: dict[str, str] | None = None):
    hdrs = dict(HEADERS)
    if extra_headers:
        hdrs.update(extra_headers)
    req = urllib.request.Request(url, headers=hdrs)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    print("1. Polymarket Top 24h Volume Markets:")
    poly = get_json("https://gamma-api.polymarket.com/markets?active=true&closed=false&limit=3&order=volume24hr&ascending=false")
    for m in poly[:3]:
        print(f"   - {m.get('question')} | 24h Vol: ${float(m.get('volume24hr') or 0):,.0f}")

    print("\n2. Official US Treasury Daily TGA Cash Balance:")
    tga = get_json("https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/operating_cash_balance?sort=-record_date&page[size]=5")
    for r in (tga.get("data") or [])[:2]:
        print(f"   - {r.get('record_date')} | {r.get('account_type')} | ${float(r.get('open_today_bal') or 0)/1000:.2f}B")

    print("\n3. Latest Official OpenFDA Class I Drug Recalls:")
    fda = get_json('https://api.fda.gov/drug/enforcement.json?search=classification:%22Class+I%22&sort=report_date:desc&limit=2')
    for r in (fda.get("results") or [])[:2]:
        print(f"   - {r.get('recall_number')} | {r.get('recalling_firm')} ({r.get('state')}) | {(r.get('reason_for_recall') or '')[:80]}")

    print("\nMore managed APIs & MCP tools: https://apify.com/aisunstrategy | https://rapidapi.com/BradSun/api/us-financial-prediction-markets-b2b-leads-api")


if __name__ == "__main__":
    main()
