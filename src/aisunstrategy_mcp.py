from __future__ import annotations

"""
AiSunStrategy Zero-Dependency Prediction Markets & US Macro Quant Library + Local Stdio MCP Server (MIT).

Implements deterministic, zero-API-key quantitative normalization directly against official public endpoints:
1. Polymarket Gamma API: implied probabilities, overround %, bid-ask spread (bps), 24h/7d momentum shifts.
2. Kalshi CFTC-Regulated Public API v2: non-parlay event filtering, mid probability, open interest & volume.
3. US Treasury Fiscal Data API: daily TGA opening/closing cash balances, liquidity injection/drain ($B), US Debt ($T).
4. SEC EDGAR Form 4 XML: open-market insider cash purchases (Code P only, filtering out option grants/RSUs).

Usage:
  - Run as local stdio MCP server (Claude Desktop / Cursor):
      python src/aisunstrategy_mcp.py
  - Run CLI live verification:
      python src/aisunstrategy_mcp.py --demo
"""

import json
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from typing import Any

UA = "AiSunStrategy-OpenMCP/1.1 (https://github.com/bradsun163/aisunstrategy-mcp-apis)"
SEC_UA = "AiSunStrategy OpenMCP contact@aisunstrategy.com"


def _http_get_json(url: str, headers: dict[str, str] | None = None, timeout: int = 20) -> Any:
    hdrs = {"User-Agent": UA, "Accept": "application/json"}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, headers=hdrs)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _safe_float(val: Any) -> float | None:
    try:
        return float(val) if val is not None and str(val).strip() != "" else None
    except (TypeError, ValueError):
        return None


def normalize_polymarket_market(m: dict[str, Any]) -> dict[str, Any]:
    raw_prices = m.get("outcomePrices")
    if isinstance(raw_prices, str):
        try:
            raw_prices = json.loads(raw_prices)
        except Exception:
            raw_prices = []
    probs = [float(p) for p in (raw_prices or []) if _safe_float(p) is not None]
    yes_prob = round(probs[0], 4) if len(probs) >= 1 else None
    no_prob = round(probs[1], 4) if len(probs) >= 2 else None
    overround_pct = round((sum(probs) - 1.0) * 100.0, 3) if len(probs) >= 2 else None

    bid = _safe_float(m.get("bestBid"))
    ask = _safe_float(m.get("bestAsk"))
    spread_bps = round((ask - bid) * 10000.0, 1) if bid is not None and ask is not None and ask >= bid else None
    day_change = _safe_float(m.get("oneDayPriceChange"))

    return {
        "marketId": str(m.get("id") or ""),
        "question": str(m.get("question") or "").strip(),
        "slug": str(m.get("slug") or ""),
        "yesImpliedProb": yes_prob,
        "noImpliedProb": no_prob,
        "overroundPct": overround_pct,
        "bestBid": bid,
        "bestAsk": ask,
        "spreadBps": spread_bps,
        "change24hPct": round(day_change * 100.0, 2) if day_change is not None else None,
        "volume24hrUsd": round(_safe_float(m.get("volume24hr")) or 0.0, 2),
        "liquidityUsd": round(_safe_float(m.get("liquidityNum") or m.get("liquidity")) or 0.0, 2),
        "endDate": m.get("endDate"),
    }


def fetch_polymarket_odds(keywords: str = "", min_volume_24h: float = 0.0, max_results: int = 15) -> list[dict[str, Any]]:
    limit = max(20, min(100, max_results * 3))
    url = f"https://gamma-api.polymarket.com/markets?active=true&closed=false&limit={limit}&order=volume24hr&ascending=false"
    rows = _http_get_json(url)
    kws = [k.strip().lower() for k in keywords.split(",") if k.strip()]
    out = []
    for m in rows:
        rec = normalize_polymarket_market(m)
        if rec["volume24hrUsd"] < min_volume_24h:
            continue
        if kws and not any(k in rec["question"].lower() for k in kws):
            continue
        out.append(rec)
        if len(out) >= max_results:
            break
    return out


def normalize_kalshi_event(ev: dict[str, Any], exclude_parlays: bool = True) -> list[dict[str, Any]]:
    title = str(ev.get("title") or "").strip()
    category = str(ev.get("category") or "").strip()
    if exclude_parlays and (
        "multigame" in str(ev.get("event_ticker") or "").lower()
        or "combo" in title.lower()
        or "parlay" in title.lower()
        or title.count("yes ") >= 2
    ):
        return []

    out = []
    for m in ev.get("markets") or []:
        yes_bid = _safe_float(m.get("yes_bid"))
        yes_ask = _safe_float(m.get("yes_ask"))
        mid = round((yes_bid + yes_ask) / 2.0, 2) if yes_bid is not None and yes_ask is not None else yes_bid
        spread_bps = round((yes_ask - yes_bid) * 100.0, 1) if yes_bid is not None and yes_ask is not None and yes_ask >= yes_bid else None
        out.append(
            {
                "eventTicker": ev.get("event_ticker"),
                "marketTicker": m.get("ticker"),
                "title": title,
                "subtitle": m.get("subtitle") or m.get("yes_sub_title") or "",
                "category": category,
                "yesBidCents": yes_bid,
                "yesAskCents": yes_ask,
                "midProbPct": mid,
                "spreadBps": spread_bps,
                "volume24h": _safe_float(m.get("volume_24h")) or 0.0,
                "openInterest": _safe_float(m.get("open_interest")) or 0.0,
                "closeTime": m.get("close_time"),
            }
        )
    return out


def fetch_kalshi_markets(keywords: str = "", max_results: int = 15, exclude_parlays: bool = True) -> list[dict[str, Any]]:
    url = "https://api.elections.kalshi.com/trade-api/v2/events?status=open&with_nested_markets=true&limit=60"
    events = (_http_get_json(url).get("events")) or []
    kws = [k.strip().lower() for k in keywords.split(",") if k.strip()]
    out: list[dict[str, Any]] = []
    for ev in events:
        rows = normalize_kalshi_event(ev, exclude_parlays=exclude_parlays)
        for r in rows:
            if kws and not any(k in (r["title"] + " " + r["category"]).lower() for k in kws):
                continue
            out.append(r)
            if len(out) >= max_results:
                return out
    return out


def parse_treasury_tga_rows(tga_rows: list[dict[str, Any]], debt_rows: list[dict[str, Any]], days: int = 15) -> list[dict[str, Any]]:
    debt_by_date = {str(d.get("record_date")): d for d in debt_rows if d.get("record_date")}
    by_date: dict[str, dict[str, Any]] = {}
    for r in tga_rows:
        dt = str(r.get("record_date") or "").strip()
        if not dt:
            continue
        rec = by_date.setdefault(dt, {"recordDate": dt})
        kind = str(r.get("account_type") or "").lower()
        val = _safe_float(r.get("open_today_bal") if r.get("open_today_bal") is not None else r.get("close_today_bal"))
        if "closing balance" in kind:
            rec["closeM"] = val
        elif "opening balance" in kind:
            rec["openM"] = val

    ordered = sorted(
        (v for v in by_date.values() if v.get("closeM") is not None or v.get("openM") is not None),
        key=lambda x: x["recordDate"],
        reverse=True,
    )[:days]

    out = []
    for r in ordered:
        op, cl = r.get("openM"), r.get("closeM")
        delta_m = round(cl - op, 2) if op is not None and cl is not None else None
        d = debt_by_date.get(r["recordDate"])
        debt_amt = _safe_float(d.get("tot_pub_debt_out_amt")) if d else None
        out.append(
            {
                "recordDate": r["recordDate"],
                "tgaOpeningBillionsUsd": round(op / 1000.0, 3) if op is not None else None,
                "tgaClosingBillionsUsd": round(cl / 1000.0, 3) if cl is not None else None,
                "dailyTgaChangeBillionsUsd": round(delta_m / 1000.0, 3) if delta_m is not None else None,
                "liquiditySignal": (
                    "Unknown"
                    if delta_m is None
                    else ("Net Liquidity Injection (TGA Drawdown)" if delta_m < 0 else "Net Liquidity Drain (TGA Refill)")
                ),
                "totalPublicDebtTrillionsUsd": round(debt_amt / 1e12, 4) if debt_amt is not None else None,
            }
        )
    return out


def fetch_us_treasury_tga_liquidity(days: int = 15) -> list[dict[str, Any]]:
    days = max(1, min(60, int(days)))
    tga = _http_get_json(
        f"https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/operating_cash_balance?sort=-record_date&page[size]={days * 5}"
    ).get("data", [])
    debt = _http_get_json(
        f"https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny?sort=-record_date&page[size]={days}"
    ).get("data", [])
    return parse_treasury_tga_rows(tga, debt, days=days)


def fetch_sec_form4_insider_buys(days_back: int = 5, min_value_usd: float = 0.0, max_results: int = 10) -> list[dict[str, Any]]:
    end = datetime.now(timezone.utc)
    start = end - timedelta(days=max(1, min(30, int(days_back))))
    url = (
        f"https://efts.sec.gov/LATEST/search-index?forms=4&dateRange=custom"
        f"&startdt={start.strftime('%Y-%m-%d')}&enddt={end.strftime('%Y-%m-%d')}"
    )
    hits = (_http_get_json(url, headers={"User-Agent": SEC_UA}).get("hits") or {}).get("hits") or []
    out = []
    seen: set[str] = set()
    for h in hits[:25]:
        src = h.get("_source") or {}
        parts = str(h.get("_id") or "").split(":")
        adsh = src.get("adsh") or parts[0]
        fname = parts[1] if len(parts) > 1 else "primary_doc.xml"
        ciks = src.get("ciks") or []
        if not adsh or not ciks or adsh in seen:
            continue
        seen.add(adsh)
        xml, xml_url = "", ""
        for c in ciks[:2]:
            try:
                cand = f"https://www.sec.gov/Archives/edgar/data/{int(c)}/{adsh.replace('-', '')}/{fname}"
                req = urllib.request.Request(cand, headers={"User-Agent": SEC_UA, "Accept": "*/*"})
                xml = urllib.request.urlopen(req, timeout=12).read().decode("utf-8", errors="ignore")
                xml_url = cand
                break
            except Exception:
                continue
        if "<ownershipDocument" not in xml:
            continue
        mt = re.search(r"<issuerTradingSymbol>([^<]+)</issuerTradingSymbol>", xml, re.I)
        mo = re.search(r"<rptOwnerName>([^<]+)</rptOwnerName>", xml, re.I)
        mr = re.search(r"<officerTitle>([^<]+)</officerTitle>", xml, re.I)
        ticker = mt.group(1).strip().upper() if mt else ""
        if not ticker or ticker in ("NONE", "N/A"):
            continue
        shares_sum, val_sum = 0.0, 0.0
        for blk in re.findall(r"<nonDerivativeTransaction[\s\S]*?</nonDerivativeTransaction>", xml, re.I):
            if "<transactionCode>P</transactionCode>" not in blk:
                continue
            ms = re.search(r"<transactionShares>[\s\S]*?<value>([^<]+)</value>", blk, re.I)
            mp = re.search(r"<transactionPricePerShare>[\s\S]*?<value>([^<]+)</value>", blk, re.I)
            if ms and mp:
                sh, pr = _safe_float(ms.group(1)), _safe_float(mp.group(1))
                if sh and pr and sh > 0 and pr > 0:
                    shares_sum += sh
                    val_sum += sh * pr
        if shares_sum > 0 and val_sum >= min_value_usd:
            out.append(
                {
                    "ticker": ticker,
                    "insiderName": mo.group(1).strip() if mo else "Unknown",
                    "insiderRole": mr.group(1).strip() if mr else "Insider",
                    "transactionCode": "P",
                    "shares": round(shares_sum, 2),
                    "avgPriceUsd": round(val_sum / shares_sum, 4),
                    "totalValueUsd": round(val_sum, 2),
                    "filedDate": src.get("file_date"),
                    "secFilingUrl": xml_url,
                }
            )
            if len(out) >= max_results:
                break
    out.sort(key=lambda x: x["totalValueUsd"], reverse=True)
    return out


MCP_TOOLS = [
    {
        "name": "get_polymarket_odds",
        "description": "Fetch live Polymarket prediction markets with implied probabilities, overround %, bid-ask spread (bps), and 24h momentum shifts.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "keywords": {"type": "string", "description": "Optional comma-separated filter keywords"},
                "minVolume24h": {"type": "number", "default": 0},
                "maxResults": {"type": "integer", "default": 10},
            },
        },
    },
    {
        "name": "get_kalshi_markets",
        "description": "Fetch live CFTC-regulated Kalshi event contract markets (parlays filtered out) with bid/ask, mid probability, and open interest.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "keywords": {"type": "string", "description": "Optional comma-separated filter keywords"},
                "maxResults": {"type": "integer", "default": 10},
            },
        },
    },
    {
        "name": "get_us_treasury_tga_liquidity",
        "description": "Fetch daily US Treasury General Account (TGA) cash balances, daily liquidity injection vs drain ($B), and US Public Debt ($T).",
        "inputSchema": {
            "type": "object",
            "properties": {"days": {"type": "integer", "default": 10}},
        },
    },
    {
        "name": "get_sec_form4_insider_buys",
        "description": "Fetch verified US corporate insider open-market stock purchases (Code P only) from official SEC EDGAR Form 4 XML filings.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "daysBack": {"type": "integer", "default": 5},
                "minValueUsd": {"type": "number", "default": 0},
                "maxResults": {"type": "integer", "default": 10},
            },
        },
    },
]


def handle_mcp_message(msg: dict[str, Any]) -> dict[str, Any] | None:
    req_id = msg.get("id")
    method = msg.get("method")
    params = msg.get("params") or {}

    if method == "notifications/initialized":
        return None
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2025-03-26",
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": "aisunstrategy-open-mcp", "version": "1.1.0"},
            },
        }
    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": MCP_TOOLS}}
    if method == "tools/call":
        name = params.get("name")
        args = params.get("arguments") or {}
        try:
            if name == "get_polymarket_odds":
                data = fetch_polymarket_odds(
                    keywords=str(args.get("keywords") or ""),
                    min_volume_24h=float(args.get("minVolume24h") or 0.0),
                    max_results=int(args.get("maxResults") or 10),
                )
            elif name == "get_kalshi_markets":
                data = fetch_kalshi_markets(
                    keywords=str(args.get("keywords") or ""),
                    max_results=int(args.get("maxResults") or 10),
                )
            elif name == "get_us_treasury_tga_liquidity":
                data = fetch_us_treasury_tga_liquidity(days=int(args.get("days") or 10))
            elif name == "get_sec_form4_insider_buys":
                data = fetch_sec_form4_insider_buys(
                    days_back=int(args.get("daysBack") or 5),
                    min_value_usd=float(args.get("minValueUsd") or 0.0),
                    max_results=int(args.get("maxResults") or 10),
                )
            else:
                return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Unknown tool: {name}"}}
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": json.dumps({"count": len(data), "data": data}, indent=2)}], "isError": False},
            }
        except Exception as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": f"Error: {exc}"}], "isError": True},
            }
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}


def run_stdio_server() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except Exception:
            continue
        resp = handle_mcp_message(msg)
        if resp is not None:
            sys.stdout.write(json.dumps(resp) + "\n")
            sys.stdout.flush()


def main() -> None:
    if "--demo" in sys.argv:
        print("Polymarket sample:", json.dumps(fetch_polymarket_odds(max_results=2), indent=2))
        print("Treasury TGA sample:", json.dumps(fetch_us_treasury_tga_liquidity(days=2), indent=2))
    else:
        run_stdio_server()


if __name__ == "__main__":
    main()
