# AiSunStrategy Official US Financial, Prediction Markets & GovCon APIs + MCP

[![MCP Compatible](https://img.shields.io/badge/MCP-Streamable%20HTTP-38bdf8?style=flat-square)](https://apify.com/aisunstrategy)
[![Zero API Keys](https://img.shields.io/badge/Auth-Zero%20Upstream%20Keys-10b981?style=flat-square)](#12-deterministic-official-data-engines)
[![Apify Store](https://img.shields.io/badge/Apify%20Store-5%20Public%20Actors-00c853?style=flat-square)](https://apify.com/aisunstrategy)
[![RapidAPI Hub](https://img.shields.io/badge/RapidAPI-5%20Live%20APIs-2563eb?style=flat-square)](https://rapidapi.com/BradSun/api/us-financial-prediction-markets-b2b-leads-api)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b?style=flat-square)](LICENSE)

> **Deterministic, zero-API-key official US financial, prediction-market, GovCon, biotech, macro liquidity, and regulatory data APIs & MCP tools** engineered for AI agents (Claude, Cursor, LangChain, CrewAI), quant researchers, and B2B outbound teams.

No brittle HTML scrapers. No rotating proxy headaches. No LLM hallucinations. Every endpoint pulls directly from official public US government and regulated market sources with institutional data cleaning built in.

---

## Try Live Data Free in 30 Seconds (Zero Login)

- **Download 12 Fresh Official CSV & JSON Samples + MCP Config ($0 Free)**: [Payhip ($0)](https://payhip.com/b/hZ71I) | [Gumroad ($0+)](https://bradleysunai.gumroad.com/l/memucv)
- **Live Managed Cloud APIs & AI-Agent MCP (Pay-Per-Event, $0 Start Fee)**: [Apify Store (`aisunstrategy`)](https://apify.com/aisunstrategy)
- **REST APIs on Global Hubs ($0 Free Sandbox / $19-$149 mo)**:
  - [RapidAPI Flagship Bundle](https://rapidapi.com/BradSun/api/us-financial-prediction-markets-b2b-leads-api)
  - [RapidAPI Polymarket & Kalshi Odds API](https://rapidapi.com/BradSun/api/polymarket-and-kalshi-prediction-markets-api)
  - [RapidAPI SEC EDGAR XBRL Financials API](https://rapidapi.com/BradSun/api/sec-edgar-xbrl-company-financials-api)
  - [RapidAPI SAM.gov Open Federal RFPs API](https://rapidapi.com/BradSun/api/sam-gov-open-federal-rfps-and-govcon-api)
  - [RapidAPI Y Combinator & SEC Form D Startups API](https://rapidapi.com/BradSun/api/y-combinator-and-sec-form-d-funded-startups-api)
  - [Zyla API Hub (7-Day Trial, API #17988)](https://zylalabs.com/zh/api-marketplace/%e5%b8%82%e5%9c%ba%e6%95%b0%e6%8d%ae%e4%b8%8e%e4%ba%a4%e6%98%93/%e7%be%8e%e5%9b%bd%e9%87%91%e8%9e%8d%e9%a2%84%e6%b5%8b%e5%b8%82%e5%9c%ba%e4%b8%8eb2b%e6%bd%9c%e5%9c%a8%e5%ae%a2%e6%88%b7+api/17988)
- **Non-Coder Weekly Excel/CSV Intelligence Membership ($19/mo, Automated Every Monday)**: [Gumroad Membership](https://bradleysunai.gumroad.com/l/yjbcvb)
- **Full Self-Host Developer Source Kit ($29 One-Time)**: [Payhip](https://payhip.com/b/7Ipu9) | [Gumroad](https://bradleysunai.gumroad.com/l/qufhns)

---

## 12 Deterministic Official Data Engines

| # | Engine | Official Source | Institutional Edge & Cleaning | Live Access |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Polymarket Scraper & Odds API** | Polymarket Gamma API | Implied probabilities, overround %, bid-ask spread (bps), 24h/7d movers | [Apify](https://apify.com/aisunstrategy/polymarket-prediction-markets-api) / [RapidAPI](https://rapidapi.com/BradSun/api/polymarket-and-kalshi-prediction-markets-api) |
| 2 | **SEC EDGAR Financials Scraper (10-K/10-Q)** | SEC EDGAR XBRL CompanyFacts | Strictly verifies period durations (blocks Q4-in-10K & YTD accounting traps), computes FCF, ROE & margins | [Apify](https://apify.com/aisunstrategy/sec-xbrl-company-financials-api) / [RapidAPI](https://rapidapi.com/BradSun/api/sec-edgar-xbrl-company-financials-api) |
| 3 | **USAspending Federal Contracts Scraper** | US Treasury USAspending v2 | Annualized contract run-rates, agency rollups & top GovCon contractors | [Apify](https://apify.com/aisunstrategy/us-federal-contracts-intelligence) |
| 4 | **SEC 13F Holdings Scraper** | SEC EDGAR Form 13F-HR XML | Auto-fixes `$1` vs `$1,000` hedge fund filing bugs, merges split CUSIPs, computes QoQ diffs | [Apify](https://apify.com/aisunstrategy/sec-13f-institutional-holdings) |
| 5 | **CFTC COT Report Scraper** | CFTC Socrata (6 Datasets) | Strictly causal rolling COT Index & Z-score positioning extremes (zero lookahead) | [Apify](https://apify.com/aisunstrategy/cftc-cot-quant-positioning) |
| 6 | **Kalshi Regulated Event Contracts** | Kalshi Public API v2 | Macro, Fed & politics contracts with automatic sports-parlay filtering | [RapidAPI](https://rapidapi.com/BradSun/api/polymarket-and-kalshi-prediction-markets-api) |
| 7 | **SAM.gov Live Open Federal RFPs** | Official SAM.gov Search API | 42,000+ active US government solicitations & UTC deadline countdowns (zero API key) | [RapidAPI](https://rapidapi.com/BradSun/api/sam-gov-open-federal-rfps-and-govcon-api) |
| 8 | **Y Combinator 6,400+ Hiring Startups** | YC Official Index | Full roster through Fall 2026 filtered by hiring flag, batch, team size & domain | [RapidAPI](https://rapidapi.com/BradSun/api/y-combinator-and-sec-form-d-funded-startups-api) |
| 9 | **SEC Form D Freshly Funded Startups** | SEC EDGAR Reg D XML | Operating startups that just raised capital (LP shells stripped), CEO names & HQ phones | [RapidAPI](https://rapidapi.com/BradSun/api/y-combinator-and-sec-form-d-funded-startups-api) |
| 10 | **SEC Form 4 Open-Market Insider Buys** | SEC EDGAR Form 4 XML | Verified cash stock purchases (Code `P` only; strips option grants & late amendments) | [RapidAPI Flagship](https://rapidapi.com/BradSun/api/us-financial-prediction-markets-b2b-leads-api) |
| 11 | **NIH ClinicalTrials Phase 2/3 Catalysts** | NIH ClinicalTrials.gov v2 | Upcoming industry-sponsored Phase 2/3 readout countdowns, sponsors & drug names | [RapidAPI Flagship](https://rapidapi.com/BradSun/api/us-financial-prediction-markets-b2b-leads-api) |
| 12 | **US Treasury TGA Liquidity & OpenFDA Recalls** | US Treasury Fiscal Data + OpenFDA | Daily TGA cash injection/drain ($B), $40T+ US debt, and Class I/II/III FDA recalls | [RapidAPI Flagship](https://rapidapi.com/BradSun/api/us-financial-prediction-markets-b2b-leads-api) |

---

## 1-Click Claude Desktop / Cursor MCP Setup

Add all 5 public Apify MCP Actors directly to Claude Desktop, Cursor, or Windsurf (`mcpServers` config):

```json
{
  "mcpServers": {
    "aisunstrategy-us-data": {
      "url": "https://mcp.apify.com/?actors=aisunstrategy/cftc-cot-quant-positioning,aisunstrategy/sec-13f-institutional-holdings,aisunstrategy/sec-xbrl-company-financials-api,aisunstrategy/polymarket-prediction-markets-api,aisunstrategy/us-federal-contracts-intelligence",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

## Zero-Dependency Python Quickstart

Run [`examples/quickstart_zero_key.py`](examples/quickstart_zero_key.py) locally with Python 3.10+ (zero `pip install`, zero API keys) to verify live official US Treasury TGA liquidity, Polymarket odds, SAM.gov RFPs, and OpenFDA Class I recalls directly from your terminal:

```bash
python examples/quickstart_zero_key.py
```

## Included Developer Resources
- **Interactive Landing Page**: https://bradsun163.github.io/aisunstrategy-mcp-apis/
- **Postman Collection v2.1 (12 Endpoints)**: [`postman/aisunstrategy-postman-collection.json`](postman/aisunstrategy-postman-collection.json)
- **Official MCP Registry Manifest**: [`server.json`](server.json)
- **AI Agent Discovery Index**: [`llms.txt`](llms.txt)

*Disclaimer: Deterministic extraction and normalization of official public US data only. Not investment, legal, or medical advice.*
