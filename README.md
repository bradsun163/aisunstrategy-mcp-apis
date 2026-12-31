# AiSunStrategy Official US Financial, Prediction Markets & GovCon APIs + MCP

[![MCP Compatible](https://img.shields.io/badge/MCP-Local%20Stdio%20%2B%20Hosted-38bdf8?style=flat-square)](#run-the-open-source-local-mcp-server-0-dependencies)
[![Zero API Keys](https://img.shields.io/badge/Auth-Zero%20Upstream%20Keys-10b981?style=flat-square)](#12-deterministic-official-data-engines)
[![Apify Store](https://img.shields.io/badge/Apify%20Store-5%20Public%20Actors-00c853?style=flat-square)](https://apify.com/aisunstrategy)
[![RapidAPI Hub](https://img.shields.io/badge/RapidAPI-5%20Live%20APIs-2563eb?style=flat-square)](https://rapidapi.com/BradSun/api/us-financial-prediction-markets-b2b-leads-api)
[![Listed in Awesome MCP Servers](https://sagargupta.online/awesome-mcp-servers/badge.svg)](https://github.com/Sagargupta16/awesome-mcp-servers)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b?style=flat-square)](LICENSE)
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-bradsun163-aisunstrategy-mcp-apis-1c9a7e6f/badge.svg)](https://www.tensorblock.co/mcp/servers/github-bradsun163-aisunstrategy-mcp-apis-1c9a7e6f)


> **Zero-dependency open-source Python library and local `stdio` MCP server** (MIT) for deterministic prediction-market analytics (Polymarket & Kalshi overround %, bid-ask spread in bps, 24h momentum), US Treasury daily TGA liquidity & debt, and SEC EDGAR Form 4 open-market insider purchases, paired with optional hosted cloud APIs & MCP companions.

No brittle HTML scrapers. No rotating proxy headaches. No LLM hallucinations. Every calculation pulls directly from official public US government and regulated market sources.

---

## Run the Open-Source Local MCP Server (1-Line `uvx`, 0 Dependencies, 0 API Keys, MIT)

The core Python library and JSON-RPC 2.0 `stdio` MCP server live right in [`src/aisunstrategy_mcp.py`](src/aisunstrategy_mcp.py) with unit tests in [`tests/test_mcp.py`](tests/test_mcp.py). It uses only the Python 3.10+ standard library (zero dependencies, zero API keys).

### Option A: Zero-Clone 1-Line `uvx` Config (Claude Desktop / Cursor / Windsurf)

```json
{
  "mcpServers": {
    "aisunstrategy": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/bradsun163/aisunstrategy-mcp-apis",
        "aisunstrategy-mcp"
      ]
    }
  }
}
```

### Option B: Direct Local Python Execution

```bash
# 1. Run deterministic unit tests (Polymarket spread/overround, Kalshi parlay filter, TGA liquidity, MCP RPC)
python -m unittest discover -s tests -v

# 2. Pull live Polymarket & US Treasury TGA data directly from your terminal
python src/aisunstrategy_mcp.py --demo

# 3. Or run as a local stdio MCP server
python src/aisunstrategy_mcp.py
```

### Public MIT Scope vs Optional Hosted Cloud Companions
- **Included Free in This MIT Repo**: Local Python extractors + `stdio` MCP server (`src/aisunstrategy_mcp.py`) for Polymarket odds/spreads/overround, Kalshi parlay-filtered markets, US Treasury daily TGA liquidity & national debt, SEC EDGAR Form 4 open-market buys, plus `examples/quickstart_zero_key.py`, `postman/aisunstrategy-postman-collection.json`, and `server.json`.
- **Optional Hosted Managed Cloud Companions (Paid / Freemium)**: If you prefer managed cloud scheduling, pay-per-event billing, or additional pre-cleaned institutional engines (SEC 13F scale-bug normalization, SEC EDGAR XBRL 10-K/10-Q duration checks, CFTC COT rolling Z-scores, 42k+ SAM.gov RFPs, 6,400+ YC startups, NIH Phase 2/3 trials, OpenFDA recalls):
  - **Free 12-Dataset Live CSV & JSON Sample Pack ($0)**: [Payhip ($0)](https://payhip.com/b/hZ71I) | [Gumroad ($0+)](https://bradleysunai.gumroad.com/l/memucv)
  - **Apify Store & Hosted MCP (Pay-Per-Event, $0 Start Fee)**: [Apify Store (`aisunstrategy`)](https://apify.com/aisunstrategy)
  - **RapidAPI Hub ($0 Free Sandbox / $19-$149 mo)**:
    - [Flagship 11-Endpoint Bundle](https://rapidapi.com/BradSun/api/us-financial-prediction-markets-b2b-leads-api)
    - [Polymarket & Kalshi Odds API](https://rapidapi.com/BradSun/api/polymarket-and-kalshi-prediction-markets-api)
    - [SEC EDGAR XBRL Financials API](https://rapidapi.com/BradSun/api/sec-edgar-xbrl-company-financials-api)
    - [SAM.gov Open Federal RFPs API](https://rapidapi.com/BradSun/api/sam-gov-open-federal-rfps-and-govcon-api)
    - [Y Combinator & SEC Form D Startups API](https://rapidapi.com/BradSun/api/y-combinator-and-sec-form-d-funded-startups-api)
  - **Zyla API Hub (7-Day Trial, API #17988)**: [Zyla Listing](https://zylalabs.com/zh/api-marketplace/%e5%b8%82%e5%9c%ba%e6%95%b0%e6%8d%ae%e4%b8%8e%e4%ba%a4%e6%98%93/%e7%be%8e%e5%9b%bd%e9%87%91%e8%9e%8d%e9%a2%84%e6%b5%8b%e5%b8%82%e5%9c%ba%e4%b8%8eb2b%e6%bd%9c%e5%9c%a8%e5%ae%a2%e6%88%b7+api/17988)
  - **Weekly Excel/CSV Intelligence Membership ($19/mo, Automated Every Monday)**: [Gumroad Membership](https://bradleysunai.gumroad.com/l/yjbcvb)
  - **Full Self-Host Developer Source Kit ($29 One-Time)**: [Payhip](https://payhip.com/b/7Ipu9) | [Gumroad](https://bradleysunai.gumroad.com/l/qufhns)

---

## 12 Deterministic Official Data Engines

| # | Engine | Official Source | Institutional Edge & Cleaning | Access |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Polymarket Scraper & Odds API** | Polymarket Gamma API | Implied probabilities, overround %, bid-ask spread (bps), 24h/7d movers | Local MIT + [Apify](https://apify.com/aisunstrategy/polymarket-prediction-markets-api) / [RapidAPI](https://rapidapi.com/BradSun/api/polymarket-and-kalshi-prediction-markets-api) |
| 2 | **Kalshi Regulated Event Contracts** | Kalshi Public API v2 | Macro, Fed & politics contracts with automatic sports-parlay filtering | Local MIT + [RapidAPI](https://rapidapi.com/BradSun/api/polymarket-and-kalshi-prediction-markets-api) |
| 3 | **US Treasury TGA Liquidity & Debt** | US Treasury Fiscal Data | Daily TGA cash injection/drain ($B) & $40T+ US National Debt | Local MIT + [RapidAPI](https://rapidapi.com/BradSun/api/us-financial-prediction-markets-b2b-leads-api) |
| 4 | **SEC Form 4 Open-Market Insider Buys** | SEC EDGAR Form 4 XML | Verified cash stock purchases (Code `P` only; strips option grants) | Local MIT + [RapidAPI](https://rapidapi.com/BradSun/api/us-financial-prediction-markets-b2b-leads-api) |
| 5 | **SEC EDGAR Financials Scraper (10-K/10-Q)** | SEC EDGAR XBRL CompanyFacts | Strict period duration checks (blocks Q4-in-10K & YTD traps), FCF, ROE | [Apify](https://apify.com/aisunstrategy/sec-xbrl-company-financials-api) / [RapidAPI](https://rapidapi.com/BradSun/api/sec-edgar-xbrl-company-financials-api) |
| 6 | **SEC 13F Holdings Scraper** | SEC EDGAR Form 13F-HR XML | Auto-fixes `$1` vs `$1,000` filing bugs, merges split CUSIPs, QoQ diffs | [Apify](https://apify.com/aisunstrategy/sec-13f-institutional-holdings) |
| 7 | **CFTC COT Report Scraper** | CFTC Socrata (6 Datasets) | Strictly causal rolling COT Index & Z-score positioning extremes | [Apify](https://apify.com/aisunstrategy/cftc-cot-quant-positioning) |
| 8 | **USAspending Federal Contracts Scraper** | US Treasury USAspending v2 | Annualized contract run-rates, agency rollups & top GovCon contractors | [Apify](https://apify.com/aisunstrategy/us-federal-contracts-intelligence) |
| 9 | **SAM.gov Live Open Federal RFPs** | Official SAM.gov Search API | 42,000+ active US government solicitations & UTC deadline countdowns | [RapidAPI](https://rapidapi.com/BradSun/api/sam-gov-open-federal-rfps-and-govcon-api) |
| 10 | **Y Combinator 6,400+ Hiring Startups** | YC Official Index | Full roster through Fall 2026 filtered by hiring flag, batch & team size | [RapidAPI](https://rapidapi.com/BradSun/api/y-combinator-and-sec-form-d-funded-startups-api) |
| 11 | **SEC Form D Freshly Funded Startups** | SEC EDGAR Reg D XML | Operating startups that just raised capital (LP shells stripped) | [RapidAPI](https://rapidapi.com/BradSun/api/y-combinator-and-sec-form-d-funded-startups-api) |
| 12 | **NIH ClinicalTrials & OpenFDA Recalls** | NIH v2 + OpenFDA | Upcoming Phase 2/3 biotech readouts & Class I/II/III FDA recalls | [RapidAPI](https://rapidapi.com/BradSun/api/us-financial-prediction-markets-b2b-leads-api) |

## Support, Limitations & Resources
- **Support**: Open a GitHub Issue on this repository (`bradsun163/aisunstrategy-mcp-apis`) for bug reports, upstream API schema changes, or feature requests.
- **Known Limitations**: Upstream US government endpoints (SEC EDGAR, SAM.gov, US Treasury) enforce rate limits and occasional weekend maintenance windows; local script uses sequential stdlib requests without external caching.
- **Interactive Landing Page**: https://bradsun163.github.io/aisunstrategy-mcp-apis/
- **Postman Collection v2.1 (12 Endpoints)**: [`postman/aisunstrategy-postman-collection.json`](postman/aisunstrategy-postman-collection.json)
- **Official MCP Registry Manifest**: [`server.json`](server.json)
- **AI Agent Discovery Index**: [`llms.txt`](llms.txt)

*Disclaimer: Deterministic extraction and normalization of official public US data only. Not investment, legal, or medical advice.*
