import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import aisunstrategy_mcp as mod


class TestAiSunStrategyOpenMcp(unittest.TestCase):
    def test_polymarket_overround_and_spread_bps(self):
        raw = {
            "id": "123",
            "question": "Will the Fed cut rates in March?",
            "slug": "fed-cut-march",
            "outcomePrices": '["0.62", "0.40"]',
            "bestBid": "0.61",
            "bestAsk": "0.63",
            "oneDayPriceChange": 0.055,
            "volume24hr": 250000.5,
            "liquidityNum": 80000.0,
        }
        rec = mod.normalize_polymarket_market(raw)
        self.assertEqual(rec["yesImpliedProb"], 0.62)
        self.assertEqual(rec["overroundPct"], 2.0)
        self.assertEqual(rec["spreadBps"], 200.0)
        self.assertEqual(rec["change24hPct"], 5.5)

    def test_kalshi_filters_parlays_and_computes_mid(self):
        parlay = {"event_ticker": "KXMVESPORTSMULTIGAMEEXTENDED-1", "title": "yes Team A,yes Team B", "markets": [{"ticker": "X"}]}
        self.assertEqual(mod.normalize_kalshi_event(parlay, exclude_parlays=True), [])

        macro = {
            "event_ticker": "KXFED-27MAR",
            "title": "Fed Funds Rate March 2027",
            "category": "Economics",
            "markets": [{"ticker": "KXFED-27MAR-T400", "yes_bid": 44, "yes_ask": 48, "volume_24h": 1200, "open_interest": 9000}],
        }
        rows = mod.normalize_kalshi_event(macro, exclude_parlays=True)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["midProbPct"], 46.0)
        self.assertEqual(rows[0]["spreadBps"], 400.0)

    def test_treasury_tga_liquidity_injection_and_debt(self):
        tga = [
            {"record_date": "2026-12-28", "account_type": "Treasury General Account (TGA) Opening Balance", "open_today_bal": "890000"},
            {"record_date": "2026-12-28", "account_type": "Treasury General Account (TGA) Closing Balance", "open_today_bal": "875000"},
        ]
        debt = [{"record_date": "2026-12-28", "tot_pub_debt_out_amt": "40913900000000.00"}]
        rows = mod.parse_treasury_tga_rows(tga, debt, days=5)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["dailyTgaChangeBillionsUsd"], -15.0)
        self.assertIn("Injection", rows[0]["liquiditySignal"])
        self.assertEqual(rows[0]["totalPublicDebtTrillionsUsd"], 40.9139)

    def test_mcp_jsonrpc_initialize_and_tools_list(self):
        init = mod.handle_mcp_message({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
        self.assertEqual(init["result"]["serverInfo"]["name"], "aisunstrategy-open-mcp")
        tl = mod.handle_mcp_message({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        names = [t["name"] for t in tl["result"]["tools"]]
        self.assertIn("get_polymarket_odds", names)
        self.assertIn("get_kalshi_markets", names)
        self.assertIn("get_us_treasury_tga_liquidity", names)
        self.assertIn("get_sec_form4_insider_buys", names)


if __name__ == "__main__":
    unittest.main()
