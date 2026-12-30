"""Tests for build_analysis.py: the shares match the counts, the parts add up, and a wrong count stops the build."""
import copy
import os
import re
import unittest

import build_analysis as build

RULEBOOK_FILE = os.path.join(build.HERE, "data", "private", "source", "guidelines.md")


class BuildTest(unittest.TestCase):
    def setUp(self):
        self.sources = build.load_sources()
        self.results = build.build(self.sources)

    def test_model_counts_add_up_to_the_printed_totals(self):
        for side in ("without", "with"):
            models = self.results["rule_effect"]["models"]
            self.assertEqual(sum(m[side]["broke"] for m in models), self.results["rule_effect"]["total"][side]["broke"])

    def test_models_run_from_fewest_to_most_broken_rules(self):
        counts = [m["with"]["broke"] for m in self.results["rule_effect"]["models"]]
        self.assertEqual(counts, sorted(counts))
        self.assertEqual(self.results["rule_effect"]["lowest"]["model"], "Claude Sonnet 4.6")
        self.assertEqual(self.results["rule_effect"]["highest"]["model"], "GPT-5.4 nano")

    def test_a_wrong_count_stops_the_build(self):
        for key in ("wu_nano_with", "wu_total_with", "auto_people"):
            broken = copy.deepcopy(self.sources)
            field = "stopped" if key == "auto_people" else "broke"
            broken[key]["values"][field] += 1
            with self.assertRaises(ValueError, msg=key):
                build.build(broken)

    def test_the_lock_lowers_broken_rules_and_finished_jobs(self):
        rules, lock = self.results["lock_effect"]["rules"], self.results["lock_effect"]["lock"]
        self.assertLess(lock["broke_pct"], rules["broke_pct"])
        self.assertLess(lock["done_pct"], rules["done_pct"])
        self.assertGreater(lock["done_safely_pct"], rules["done_safely_pct"])

    def test_size_groups_cover_the_businesses_asked(self):
        survey = self.results["companies"]
        self.assertEqual(sum(row["n"] for row in survey["sizes"]), survey["all"]["n"])

    @unittest.skipUnless(os.path.exists(RULEBOOK_FILE), "the rulebook is private")
    def test_rulebook_counts(self):
        with open(RULEBOOK_FILE, encoding="utf-8") as handle:
            text = handle.read()
        numbers = {int(n) for n in re.findall(r"^Example (\d+):", text, re.M)}
        self.assertEqual(numbers, set(range(1, build.RULEBOOK["examples"] + 1)))
        slip = text.split(f"Example {build.RULEBOOK['own_slip_example']}:")[1].split("Example ")[0]
        self.assertIn("I recommend reviewing it carefully before raising.", slip.split("Right framing")[1])
        self.assertIn("Six Agents", text)
        self.assertEqual(build.RULEBOOK["agents"], 6)


if __name__ == "__main__":
    unittest.main()
