import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
import farmclaw as fc


class Triage(unittest.TestCase):
    def test_deposit_is_parked(self):
        r = fc.triage({"name": "X", "pay_usd": 5000, "deposit": True})
        self.assertEqual(r["verdict"], "PARK")
        self.assertEqual(r["score"], 0)

    def test_token_only_and_voting_parked(self):
        self.assertEqual(fc.triage({"name": "A", "token_only": True})["verdict"], "PARK")
        self.assertEqual(fc.triage({"name": "B", "voting": True})["verdict"], "PARK")

    def test_clean_big_cash_runs(self):
        r = fc.triage({"name": "C", "pay_usd": 1000, "cash": True,
                       "days_to_deadline": 10})
        self.assertEqual(r["verdict"], "RUN")

    def test_small_money_still_counts(self):
        r = fc.triage({"name": "D", "pay_usd": 25, "cash": True,
                       "fast_pay": True, "days_to_deadline": 5})
        self.assertEqual(r["verdict"], "RUN")

    def test_past_deadline_parked(self):
        r = fc.triage({"name": "E", "pay_usd": 500, "cash": True,
                       "days_to_deadline": -1})
        self.assertEqual(r["verdict"], "PARK")


class Farm(unittest.TestCase):
    def test_arms_split_equally(self):
        s = fc.split_savings(900000, 10)
        self.assertEqual(s["arms"], {"poultry": 300000.0, "fishing": 300000.0,
                                     "crop": 300000.0})
        self.assertEqual(s["per_member_naira"], 90000.0)

    def test_feed_pond_crop_maths(self):
        self.assertEqual(fc.feed_cost(500, 4.5, 900)["cost_naira"], 2025000.0)
        self.assertEqual(fc.pond_stock(4, 1000, 120)["fish"], 4000)
        self.assertEqual(fc.crop_inputs(2.5, 400000)["input_cost_naira"], 1000000.0)

    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            fc.split_savings(1000, 0)
        with self.assertRaises(ValueError):
            fc.feed_cost(-1, 1, 1)


class Brief(unittest.TestCase):
    def test_brief_counts_and_approval_line(self):
        state = {"sent": ["Report A"], "moving": ["Build B"],
                 "leads": [{"name": "Good", "pay_usd": 500, "cash": True,
                            "days_to_deadline": 7},
                           {"name": "Bad", "deposit": True}]}
        text = fc.morning_brief(state)
        self.assertIn("Sent and waiting: 1", text)
        self.assertIn("RUN Good", text)
        self.assertIn("PARK Bad", text)
        self.assertIn("Nothing is submitted without your approval.", text)


if __name__ == "__main__":
    unittest.main()
