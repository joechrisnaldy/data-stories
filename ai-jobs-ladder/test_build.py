"""Tests for build_analysis.py. The main-test cases run on small synthetic frames and read no data files.
Run from the post folder: python3 -m unittest test_build"""
import json
import math
import os
import stat
import statistics
import tempfile
import unittest
from unittest import mock

import pandas as pd

import build_analysis
import displaced
import occupations
import profile_data

STATISTIC_KEYS = {"share", "weighted", "unweighted", "added_ba_plus_share", "pct", "pct_change", "max_abs_difference",
                  "thousands"}
HS = "High school diploma or equivalent"
BA = "Bachelor's degree"
MA = "Master's degree"
AS = "Associate's degree"


def make_sample(rows: list[tuple], dropped: list[dict] | None = None, rule: str = "synthetic") -> occupations.Sample:
    """rows: (occ_code, entry_education, emp_start, emp_end[, ba_plus_share])."""
    columns = ["occ_code", "entry_education", "emp_start", "emp_end"]
    if rows and len(rows[0]) == 5:
        columns.append("ba_plus_share")
    frame = pd.DataFrame(rows, columns=columns)
    frame = frame.assign(occ_title=frame.occ_code)
    return occupations.Sample(frame=frame, dropped=dropped or [], rule=rule)


class MainTestShares(unittest.TestCase):
    def test_added_and_lost_shares(self) -> None:
        sample = make_sample([("11-0001", BA, 1000, 1100), ("11-0002", HS, 3000, 3300), ("11-0003", HS, 2000, 1800)])
        result = build_analysis.main_test(sample)
        self.assertEqual(result["added_ba_plus_share"], 0.25)
        self.assertEqual(result["lost_ba_plus_share"], 0.0)
        self.assertEqual(result["gap_pp"], 25.0)
        self.assertIs(result["supports_claim"], True)
        self.assertEqual(result["jobs_added"], 400)
        self.assertEqual(result["jobs_lost"], 200)
        self.assertEqual(result["net_change"], 200)
        self.assertEqual(result["n"], 3)
        self.assertEqual(result["by_entry"][HS]["added"], 300)
        self.assertEqual(result["by_entry"][HS]["lost"], 200)
        self.assertEqual(result["by_entry"][BA]["grew_n"], 1)
        self.assertEqual(result["by_entry"][HS]["shrank_n"], 1)

    def test_zero_change_is_neither(self) -> None:
        sample = make_sample([("11-0001", BA, 1000, 1100), ("11-0002", HS, 500, 500), ("11-0003", HS, 2000, 1800)])
        result = build_analysis.main_test(sample)
        self.assertEqual(result["unchanged_n"], 1)
        self.assertEqual(result["by_entry"][HS]["unchanged_n"], 1)
        self.assertEqual(result["by_entry"][HS]["added"], 0)
        self.assertEqual(result["by_entry"][HS]["lost"], 200)
        self.assertEqual(result["by_entry"][HS]["grew_n"], 0)
        self.assertEqual(result["by_entry"][HS]["shrank_n"], 1)
        self.assertEqual(result["jobs_added"], 100)
        self.assertEqual(result["jobs_lost"], 200)

    def test_level_weight(self) -> None:
        sample = make_sample([("11-0001", BA, 1000, 1100), ("11-0002", HS, 3000, 3300),
                              ("11-0003", HS, 2000, 1800), ("11-0004", MA, 1000, 950)])
        by_change = build_analysis.main_test(sample)
        by_level = build_analysis.main_test(sample, weight="level")
        self.assertEqual(by_change["added_ba_plus_share"], 0.25)
        self.assertEqual(by_change["lost_ba_plus_share"], 0.2)
        self.assertEqual(by_level["added_ba_plus_share"], 1000 / 4000)
        self.assertEqual(by_level["lost_ba_plus_share"], 1000 / 3000)
        self.assertIs(by_level["supports_claim"], False)
        self.assertIs(by_change["supports_claim"], True)

    def test_attainment_weight(self) -> None:
        sample = make_sample([("11-0001", BA, 1000, 1100, 0.8), ("11-0002", HS, 3000, 3300, 0.1),
                              ("11-0003", HS, 2000, 1800, 0.2)])
        result = build_analysis.main_test(sample, weight="attainment")
        self.assertAlmostEqual(result["added_ba_plus_share"], (100 * 0.8 + 300 * 0.1) / 400)
        self.assertAlmostEqual(result["lost_ba_plus_share"], 0.2)
        self.assertIs(result["supports_claim"], True)

    def test_by_entry_cells_carry_n_and_sample(self) -> None:
        sample = make_sample([("11-0001", BA, 1000, 1100), ("11-0002", HS, 3000, 3300),
                              ("11-0003", HS, 2000, 1800), ("11-0004", HS, 500, 500)])
        by_entry = build_analysis.main_test(sample)["by_entry"]
        self.assertEqual(by_entry[HS]["n"], 3)
        self.assertEqual(by_entry[HS]["sample"], profile_data.sid(["11-0002", "11-0003", "11-0004"]))
        self.assertEqual(by_entry[BA]["n"], 1)
        self.assertEqual(by_entry[BA]["sample"], profile_data.sid(["11-0001"]))
        for level, cell in by_entry.items():
            self.assertEqual(cell["n"], cell["grew_n"] + cell["shrank_n"] + cell["unchanged_n"], level)
        empty = by_entry[occupations.ENTRY_ORDER[-1] if occupations.ENTRY_ORDER[-1] not in (HS, BA) else MA]
        self.assertEqual(empty["n"], 0)
        self.assertEqual(empty["sample"], profile_data.sid([]))

    def test_unknown_weight_is_rejected(self) -> None:
        sample = make_sample([("11-0001", BA, 1000, 1100)])
        with self.assertRaises(ValueError):
            build_analysis.main_test(sample, weight="nonsense")


VARIED_ROWS = [("11-0001", BA, 1000, 1100, 0.8), ("11-0002", HS, 1000, 1300, 0.1), ("11-0003", HS, 2000, 1800, 0.2),
               ("11-0004", MA, 1000, 950, 0.9), ("11-0005", HS, 500, 500, 0.3)]


class WeightsOnVariedGrowth(unittest.TestCase):
    """Growing rows grow at different rates, two rows shrink at different sizes and one row is unchanged, so the
    change, level (start employment) and attainment weights each give their own answer on both sides."""

    def setUp(self) -> None:
        self.sample = make_sample(VARIED_ROWS)

    def shares(self, weight: str) -> tuple[float, float]:
        result = build_analysis.main_test(self.sample, weight=weight)
        return result["added_ba_plus_share"], result["lost_ba_plus_share"]

    def test_change_weight(self) -> None:
        added, lost = self.shares("change")
        self.assertAlmostEqual(added, 100 / 400)  # emp_start weights give 1000/2500, emp_end weights 1100/2400
        self.assertAlmostEqual(lost, 50 / 250)  # emp_start weights give 1000/3000

    def test_level_weight_uses_start_employment_and_leaves_out_the_unchanged_row(self) -> None:
        added, lost = self.shares("level")
        self.assertAlmostEqual(added, 1000 / 2000)  # emp_end 1100/2400, change 100/400, unchanged row counted 1000/2500
        self.assertAlmostEqual(lost, 1000 / 3000)  # emp_end 950/2750, change 50/250

    def test_attainment_weight_uses_the_change_and_the_weighted_mean_on_both_sides(self) -> None:
        added, lost = self.shares("attainment")
        self.assertAlmostEqual(added, (100 * 0.8 + 300 * 0.1) / 400)  # emp_start weights give 0.45
        self.assertAlmostEqual(lost, (200 * 0.2 + 50 * 0.9) / 250)  # emp_start weights 0.4333, unweighted mean 0.55

    def test_the_three_weights_disagree_on_this_frame(self) -> None:
        pairs = {weight: self.shares(weight) for weight in build_analysis.WEIGHTS}
        self.assertEqual(len(set(pairs.values())), len(build_analysis.WEIGHTS))


class Reversal(unittest.TestCase):
    def test_reversal_is_named(self) -> None:
        sample = make_sample([("11-0001", BA, 1000, 1100), ("11-0002", HS, 2000, 1800)])
        stub = {"keeps": {"supports_claim": True}, "flips": {"supports_claim": False}}
        with mock.patch.object(build_analysis, "robustness", return_value=stub):
            section = build_analysis.main_test_section(sample)
        self.assertEqual(section["depends_on"], ["flips"])
        self.assertIs(section["supports_claim"], True)

    def test_no_reversal_gives_empty_list(self) -> None:
        sample = make_sample([("11-0001", BA, 1000, 1100), ("11-0002", HS, 2000, 1800)])
        with mock.patch.object(build_analysis, "robustness", return_value={"keeps": {"supports_claim": True}}):
            section = build_analysis.main_test_section(sample)
        self.assertEqual(section["depends_on"], [])


class SampleIdAndDropped(unittest.TestCase):
    def test_sample_id_is_the_sorted_codes_id(self) -> None:
        sample = make_sample([("11-0002", HS, 3000, 3300), ("11-0001", BA, 1000, 1100)])
        result = build_analysis.main_test(sample)
        self.assertEqual(result["sample"], profile_data.sid(["11-0001", "11-0002"]))

    def test_attainment_sample_excludes_codes_without_attainment(self) -> None:
        nan = float("nan")
        sample = make_sample([("11-0001", BA, 1000, 1100, 0.8), ("11-0002", HS, 3000, 3300, nan),
                              ("11-0003", HS, 2000, 1800, 0.2)])
        result = build_analysis.main_test(sample, weight="attainment")
        self.assertEqual(result["n"], 2)
        self.assertEqual(result["sample"], profile_data.sid(["11-0001", "11-0003"]))
        self.assertEqual(result["no_attainment_n"], 1)
        self.assertEqual([d["occ_code"] for d in result["no_attainment"]], ["11-0002"])
        self.assertEqual(result["no_attainment"][0]["reason"], build_analysis.NO_ATTAINMENT_REASON)
        self.assertEqual(result["no_attainment"][0]["emp_start"], 3000)

    def test_section_carries_dropped_list_and_rule(self) -> None:
        dropped = [{"occ_code": "29-1024", "year_key": "k", "emp": 390, "reason": "code absent"}]
        sample = make_sample([("11-0001", BA, 1000, 1100), ("11-0002", HS, 2000, 1800)], dropped, "the rule")
        with mock.patch.object(build_analysis, "robustness", return_value={}):
            section = build_analysis.main_test_section(sample)
        self.assertEqual(section["dropped"], dropped)
        self.assertEqual(section["sample_rule"], "the rule")


MAIN_ROWS = [("11-0001", BA, 1000, 1100, 0.8), ("11-0002", HS, 3000, 3600, 0.1),
             ("11-0003", HS, 2000, 1800, 0.2), ("11-0004", MA, 500, 400, 0.9)]
UNIVERSE_ROWS = [("11-0001", BA, 1000, 1000), ("11-0002", HS, 3000, 3000), ("11-0004", MA, 500, 300)]
MAIN_CODES = [r[0] for r in MAIN_ROWS]


def dropped_entry(code: str, key: str) -> dict:
    return {"occ_code": code, "occ_title": code, "year_key": key, "emp": 5, "reason": f"absent {key}"}


class RobustnessEmitsExclusions(unittest.TestCase):
    def setUp(self) -> None:
        self.samples = {
            (build_analysis.START_KEY, build_analysis.END_KEY): make_sample(MAIN_ROWS, [dropped_entry("A", "main")], "main rule"),
            (build_analysis.OFFICIAL_START_KEY, build_analysis.END_KEY):
                make_sample(MAIN_ROWS[:3], [dropped_entry("B", "official")], "official rule"),
            (build_analysis.START_KEY, build_analysis.EARLIER_END_KEY):
                make_sample(MAIN_ROWS[1:], [dropped_entry("29-1024", "early")], "early rule"),
            (build_analysis.PANDEMIC_START_KEY, build_analysis.PANDEMIC_END_KEY):
                make_sample(UNIVERSE_ROWS, [dropped_entry("C", "pandemic")], "pandemic rule")}
        attainment = pd.DataFrame({"occ_code": [r[0] for r in MAIN_ROWS], "ba_plus_share": [r[4] for r in MAIN_ROWS]})
        patches = [mock.patch.object(occupations, "shared_sample", side_effect=lambda s, e: self.samples[(s, e)]),
                   mock.patch.object(occupations, "load_attainment", return_value=attainment)]
        for patch in patches:
            patch.start()
            self.addCleanup(patch.stop)
        self.result = build_analysis.robustness()

    def test_every_variant_carries_n_sample_rule_and_dropped(self) -> None:
        self.assertEqual(set(self.result), {"official_2019_start", "end_2022", "drop_pandemic_fallers",
                                            "level_weight", "attainment_weight"})
        for key, variant in self.result.items():
            for field in ("n", "sample", "sample_rule", "sample_dropped", "start_key", "end_key"):
                self.assertIn(field, variant, f"{key} lacks {field}")
        self.assertEqual(self.result["end_2022"]["sample_dropped"][0]["occ_code"], "29-1024")
        self.assertEqual(self.result["end_2022"]["sample_rule"], "early rule")
        self.assertEqual(self.result["official_2019_start"]["sample_dropped"][0]["occ_code"], "B")
        self.assertEqual(self.result["end_2022"]["sample"], profile_data.sid(["11-0002", "11-0003", "11-0004"]))
        self.assertEqual(self.result["end_2022"]["end_key"], build_analysis.EARLIER_END_KEY)

    def test_each_variant_pins_its_weight_years_sample_and_shares(self) -> None:
        r, sid = self.result, profile_data.sid
        official, early = r["official_2019_start"], r["end_2022"]
        self.assertEqual((official["start_key"], official["end_key"]),
                         (build_analysis.OFFICIAL_START_KEY, build_analysis.END_KEY))
        self.assertNotEqual(official["start_key"], build_analysis.START_KEY)
        self.assertEqual((early["start_key"], early["end_key"]), (build_analysis.START_KEY, build_analysis.EARLIER_END_KEY))
        self.assertEqual((official["n"], official["sample"], official["weight"]),
                         (3, sid(MAIN_CODES[:3]), "change"))
        self.assertEqual((early["n"], early["sample"], early["weight"]), (3, sid(MAIN_CODES[1:]), "change"))
        for key, added, lost in (("official_2019_start", 100 / 700, 0.0), ("end_2022", 0.0, 100 / 300)):
            self.assertAlmostEqual(r[key]["added_ba_plus_share"], added, msg=key)
            self.assertAlmostEqual(r[key]["lost_ba_plus_share"], lost, msg=key)
        for key, weight, added, lost in (("level_weight", "level", 1000 / 4000, 500 / 2500),
                                         ("attainment_weight", "attainment", 140 / 700, 130 / 300)):
            variant = r[key]
            self.assertEqual((variant["weight"], variant["n"], variant["sample"]), (weight, 4, sid(MAIN_CODES)), key)
            self.assertEqual((variant["start_key"], variant["end_key"]),
                             (build_analysis.START_KEY, build_analysis.END_KEY), key)
            self.assertEqual(variant["sample_rule"], "main rule", key)
            self.assertEqual(variant["sample_dropped"][0]["occ_code"], "A", key)
            self.assertAlmostEqual(variant["added_ba_plus_share"], added, msg=key)
            self.assertAlmostEqual(variant["lost_ba_plus_share"], lost, msg=key)

    def test_pandemic_universe_is_emitted(self) -> None:
        pandemic = self.result["drop_pandemic_fallers"]
        self.assertEqual(pandemic["ranked_n"], 3)
        self.assertEqual(pandemic["ranked_sample"], profile_data.sid(["11-0001", "11-0002", "11-0004"]))
        self.assertEqual(pandemic["ranked_rule"], "pandemic rule")
        self.assertEqual(pandemic["ranked_dropped"][0]["occ_code"], "C")
        self.assertEqual(pandemic["not_ranked_codes"], ["11-0003"])
        self.assertEqual([d["occ_code"] for d in pandemic["dropped"]], ["11-0004"])
        self.assertEqual(pandemic["rule"], build_analysis.PANDEMIC_RULE)
        row = pandemic["dropped"][0]
        self.assertEqual(row["reason"], build_analysis.PANDEMIC_REASON)
        self.assertEqual((row["emp_start"], row["emp_end"]), (500, 300))
        self.assertAlmostEqual(row["pct_change"], -40.0)  # in percent, like totals.pct
        self.assertEqual((row["n"], row["sample"]), (1, profile_data.sid(["11-0004"])))
        self.assertEqual((row["start_key"], row["end_key"]),
                         (build_analysis.PANDEMIC_START_KEY, build_analysis.PANDEMIC_END_KEY))
        self.assertIn(build_analysis.PANDEMIC_END_KEY, row["reason"])
        self.assertEqual(pandemic["n"], 3)
        self.assertEqual(pandemic["sample"], profile_data.sid(["11-0001", "11-0002", "11-0003"]))
        self.assertEqual((pandemic["weight"], pandemic["start_key"], pandemic["end_key"]),
                         ("change", build_analysis.START_KEY, build_analysis.END_KEY))
        self.assertAlmostEqual(pandemic["added_ba_plus_share"], 100 / 700)
        self.assertAlmostEqual(pandemic["lost_ba_plus_share"], 0.0)
        self.assertEqual(pandemic["sample_dropped"][0]["occ_code"], "A")

    def test_attainment_variant_lists_codes_without_attainment(self) -> None:
        self.assertEqual(self.result["attainment_weight"]["no_attainment"], [])
        self.assertEqual(self.result["attainment_weight"]["no_attainment_n"], 0)


PANDEMIC_ROWS = ([("21-0001", HS, 100, 50, 0.1), ("21-0002", HS, 200, 120, 0.1), ("21-0003", HS, 100_000, 95_000, 0.1),
                  ("21-0004", HS, 1000, 990, 0.1)]
                 + [(f"21-{i:04d}", HS, 1000, 1000 + i, 0.1) for i in range(5, 21)])


class PandemicDropRanking(unittest.TestCase):
    """20 ranked rows: two large percentage falls (small rows), one big absolute fall of 5 percent, one 1 percent fall."""

    def run_it(self) -> dict:
        universe = make_sample(PANDEMIC_ROWS)
        self.assertEqual(len(universe.frame), 20)
        with mock.patch.object(occupations, "shared_sample", return_value=universe):
            return build_analysis.pandemic_fallers([r[0] for r in PANDEMIC_ROWS] + ["99-9999"])

    def test_top_ten_percent_of_percentage_falls_are_dropped(self) -> None:
        result = self.run_it()
        self.assertEqual(result["ranked_n"], 20)
        self.assertEqual(result["dropped_n"], 2)  # ceil(0.10 * 20)
        self.assertEqual([d["occ_code"] for d in result["dropped"]], ["21-0001", "21-0002"])
        self.assertEqual([round(d["pct_change"], 6) for d in result["dropped"]], [-50.0, -40.0])
        self.assertEqual(result["not_ranked_codes"], ["99-9999"])

    def test_the_share_is_ten_percent_and_the_rule_says_so(self) -> None:
        self.assertEqual(build_analysis.PANDEMIC_DROP_SHARE, 0.10)
        self.assertIn("10%", build_analysis.PANDEMIC_RULE)
        self.assertIn("10%", build_analysis.PANDEMIC_REASON)


class AttainmentMergeOnProductionPath(unittest.TestCase):
    """A real shared_sample frame has no ba_plus_share column, so main() always merges load_attainment()."""

    def test_code_missing_from_table_is_listed_and_excluded(self) -> None:
        sample = make_sample([("11-0001", BA, 1000, 1100), ("11-0002", HS, 3000, 3300), ("11-0003", HS, 2000, 1800)])
        self.assertNotIn("ba_plus_share", sample.frame.columns)
        attainment = pd.DataFrame({"occ_code": ["11-0001", "11-0003"], "ba_plus_share": [0.8, 0.2]})
        with mock.patch.object(occupations, "load_attainment", return_value=attainment) as loader:
            result = build_analysis.main_test(sample, weight="attainment")
        loader.assert_called_once()
        self.assertEqual(result["no_attainment_n"], 1)
        self.assertEqual([d["occ_code"] for d in result["no_attainment"]], ["11-0002"])
        self.assertEqual(result["no_attainment"][0]["reason"], build_analysis.NO_ATTAINMENT_REASON)
        self.assertEqual(result["no_attainment"][0]["emp_start"], 3000)
        self.assertEqual(result["n"], 2)
        self.assertEqual(result["sample"], profile_data.sid(["11-0001", "11-0003"]))
        self.assertAlmostEqual(result["added_ba_plus_share"], 0.8)
        self.assertAlmostEqual(result["lost_ba_plus_share"], 0.2)


class SocDirectMatchRead(unittest.TestCase):
    def test_read_goes_through_the_checked_path(self) -> None:
        with mock.patch.object(profile_data, "path", side_effect=profile_data.DataMismatch("blocked")):
            with self.assertRaises(profile_data.DataMismatch):
                build_analysis._soc_direct_matches()

    def test_only_cashier_rows_are_kept(self) -> None:
        rows = [("2018 SOC Code", "2018 SOC Title", "2018 SOC Direct Match Title"),
                (build_analysis.CASHIER_CODE, "Cashiers", "Toll Collector"),
                ("53-6041", "Traffic Technicians", "Toll Collector"),
                (build_analysis.CASHIER_CODE, "Cashiers", "Cashier")]
        sheet = mock.Mock()
        sheet.iter_rows.return_value = rows
        book = mock.MagicMock()
        book.__getitem__.return_value = sheet
        with mock.patch.object(profile_data, "path", return_value="unused.xlsx"), \
                mock.patch.object(build_analysis.openpyxl, "load_workbook", return_value=book):
            result = build_analysis._soc_direct_matches()
        self.assertEqual([(r["soc_code"], r["direct_match_title"]) for r in result],
                         [(build_analysis.CASHIER_CODE, "Toll Collector")])
        book.close.assert_called_once()

    def read_rows(self, rows: list[tuple]) -> list[dict]:
        sheet = mock.Mock()
        sheet.iter_rows.return_value = rows
        book = mock.MagicMock()
        book.__getitem__.return_value = sheet
        with mock.patch.object(profile_data, "path", return_value="unused.xlsx"), \
                mock.patch.object(build_analysis.openpyxl, "load_workbook", return_value=book):
            return build_analysis._soc_direct_matches()

    def test_columns_are_found_by_the_header_row_not_by_position(self) -> None:
        rows = [("preamble",), (None,), ("Illustrative Example", "2018 SOC Direct Match Title", "2018 SOC Code",
                                         "2018 SOC Title"),
                ("x", "Toll Collector", build_analysis.CASHIER_CODE, "Cashiers"),
                ("y", "Cashier", build_analysis.CASHIER_CODE, "Cashiers")]
        result = self.read_rows(rows)
        self.assertEqual(result, [{"soc_code": build_analysis.CASHIER_CODE, "soc_title": "Cashiers",
                                   "direct_match_title": "Toll Collector"}])

    def test_a_missing_header_or_column_is_an_error_not_silent_output(self) -> None:
        with self.assertRaises(ValueError):
            self.read_rows([("a", "b", "c"), (build_analysis.CASHIER_CODE, "Cashiers", "Toll Collector")])
        with self.assertRaises(ValueError):
            self.read_rows([(build_analysis.SOC_HEADER_CODE, "2018 SOC Title", "renamed column"),
                            (build_analysis.CASHIER_CODE, "Cashiers", "Toll Collector")])

    def test_real_file_places_both_toll_titles_under_cashiers(self) -> None:
        rows = build_analysis._soc_direct_matches()
        self.assertEqual({r["direct_match_title"] for r in rows}, set(build_analysis.SOC_TITLES_WANTED))
        self.assertEqual(len(rows), 2)
        self.assertEqual({r["soc_code"] for r in rows}, {build_analysis.CASHIER_CODE})


class WriteResults(unittest.TestCase):
    def test_a_nan_leaves_the_previous_file_intact_and_no_temporary_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "results.json")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write('{"previous": "good results"}')
            with self.assertRaises(ValueError):
                build_analysis.write_results({"a": {"share": float("nan")}}, path)
            with open(path, encoding="utf-8") as handle:
                self.assertEqual(json.load(handle), {"previous": "good results"})
            self.assertEqual(os.listdir(folder), ["results.json"])

    def test_a_good_result_replaces_the_file_whole(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "results.json")
            build_analysis.write_results({"a": 1}, path)
            build_analysis.write_results({"b": "caf\u00e9"}, path)
            with open(path, encoding="utf-8") as handle:
                self.assertEqual(json.load(handle), {"b": "caf\u00e9"})
            self.assertEqual(os.listdir(folder), ["results.json"])


class WriteResultsMode(unittest.TestCase):
    def test_the_written_file_is_world_readable_0644_not_the_temporary_files_0600(self) -> None:
        old_umask = os.umask(0o077)  # a strict umask must not change the result
        self.addCleanup(os.umask, old_umask)
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "results.json")
            build_analysis.write_results({"a": 1}, path)
            self.assertEqual(oct(stat.S_IMODE(os.stat(path).st_mode)), oct(0o644))


class DefinitionsAreResults(unittest.TestCase):
    """Numbers chart 2 prints from prose today (ages, tenure threshold, interval level) are emitted as results."""

    def test_age_and_tenure_come_from_displaced_constants(self) -> None:
        self.assertEqual(build_analysis.definitions(), {"age_prime": {"from": 25, "to": 54}, "long_tenure_years": 3})
        with mock.patch.object(displaced, "AGE_PRIME", (30, 49)), mock.patch.object(displaced, "LONG_TENURE_MIN", 500):
            self.assertEqual(build_analysis.definitions(), {"age_prime": {"from": 30, "to": 49}, "long_tenure_years": 5})

    def test_a_tenure_threshold_that_is_not_whole_years_raises_instead_of_flooring(self) -> None:
        with mock.patch.object(displaced, "LONG_TENURE_MIN", 250):  # 2.50 years: must not print as 2
            with self.assertRaises(ValueError) as caught:
                build_analysis.definitions()
        self.assertIn("250", str(caught.exception))

    def test_interval_level_is_a_percent_key_with_its_z(self) -> None:
        interval = build_analysis.interval()
        self.assertEqual((interval["level_pct"], interval["z"]), (95, 1.96))
        self.assertEqual(round(statistics.NormalDist().inv_cdf(0.5 + interval["level_pct"] / 200), 2), interval["z"])


class TotalsAndNamedAreStatistics(unittest.TestCase):
    def test_totals_carry_n_sample_and_years(self) -> None:
        values = {build_analysis.START_KEY: 1000, build_analysis.OFFICIAL_START_KEY: 900, build_analysis.END_KEY: 1100}
        with mock.patch.object(occupations, "total_employment", side_effect=values.__getitem__):
            totals = build_analysis.totals()
        one_code = profile_data.sid([occupations.TOTAL_CODE])
        for key, year_key in (("oews_mb3_2019", build_analysis.START_KEY), ("oews_2019", build_analysis.OFFICIAL_START_KEY),
                              ("oews_2025", build_analysis.END_KEY)):
            self.assertEqual(totals[key]["emp"], values[year_key])
            self.assertEqual(totals[key]["n"], 1)
            self.assertEqual(totals[key]["sample"], one_code)
            self.assertEqual(totals[key]["year_key"], year_key)
        change = totals["mb3_2019_to_2025"]
        self.assertEqual((change["change"], change["pct"]), (100, 10.0))
        self.assertEqual((change["start_key"], change["end_key"], change["n"]), ("oews_mb3_2019", "oews_2025", 1))
        self.assertEqual(change["sample"], one_code)

    def test_named_entries_carry_n_sample_and_years(self) -> None:
        sample = make_sample([(build_analysis.CASHIER_CODE, HS, 100, 80), (build_analysis.TELEMARKETER_CODE, HS, 50, 20)])
        with mock.patch.object(build_analysis, "_soc_direct_matches", return_value=[]):
            named = build_analysis.named(sample)
        cashiers = named["cashiers"]
        self.assertEqual((cashiers["emp_start"], cashiers["emp_end"], cashiers["change"]), (100, 80, -20))
        self.assertEqual(cashiers["n"], 1)
        self.assertEqual(cashiers["sample"], profile_data.sid([build_analysis.CASHIER_CODE]))
        self.assertEqual((cashiers["start_key"], cashiers["end_key"]), (build_analysis.START_KEY, build_analysis.END_KEY))
        self.assertEqual(named["telemarketers"]["sample"], profile_data.sid([build_analysis.TELEMARKETER_CODE]))


REAL_EXPOSURE_SCORES = occupations.exposure_scores
TABLE10_BETAS = [0.10, 0.20, 0.19, 0.39, 0.31, 0.47, 0.46, 0.41]
BLS_DISPLACED_THOUSANDS = 7_467.2
BLS_LONG_TENURED_THOUSANDS = 3_330.6
BLS_LONG_TENURED_RECORDS = 752
BLS_SE_PERSONS = 203_837
BLS_AS_MUCH_OR_MORE_PCT = 48.8
BLS_TABLE7_BEFORE_FULL_TIME = 1_942
BLS_TABLE7_FULL_TIME_NOW = 1_593
BLS_TABLE7_BANDS = [369, 317, 354, 302]
BLS_TABLE7_BEFORE_FULL_TIME_N, BLS_TABLE7_FULL_TIME_NOW_N, BLS_DISPLACED_N = 440, 356, 1590
BLS_TABLE7_BANDS_N = [78, 64, 87, 70]
MAIN_JOBS_ADDED, MAIN_JOBS_LOST = 13_054_610, 6_635_480
NOT_DISPLACED_UNDER_25, OUTSIDE_UNIVERSE_RECORDS = 3_782, 58_411
NOT_DISPLACED_LABOUR_N_BY_EDU, NOT_DISPLACED_LABOUR_N_BY_AGE = [6_816, 5_749, 11_173], [23_738, 6_716, 3_480]
LONG_LABOUR_N_BY_AGE = [425, 148, 51]
EARNINGS_N_BY_EDU, EARNINGS_SHARE_BY_EDU = [77, 87, 135], [0.435, 0.516, 0.502]
EDU_CODE_RANGES = [(31, 39), (40, 42), (43, 46)]
AGE_RANGES = [(25, 54), (55, 64), (65, 200)]
LABOUR_FORCE = (1, 2, 3, 4)
BLS_TABLE7_BANDS_TOTAL = 1_343
BRIDGE_SCORED_CODES = 717
LONG_PRIME_STATUS_N = [120, 117, 223]  # test_displaced: long-tenured, ages 25 to 54, by education
LONG_PRIME_LABOUR_N = [106, 107, 212]
BLS_STATUS_25_54_PCT = {"employed": 72.9, "unemployed": 18.1, "not_in_lf": 9.0}
THOUSAND = 1000.0
PERCENT = 100.0
SE_TOLERANCE = 0.02
MAIN_SAMPLE_N = 758
TABLE10_LEVELS = 8
ALL_TENURE_STATUS_N = {"high_school_or_less": 302, "bachelors_or_more": 478}  # every displaced record, ages 25 to 54
ALL_TENURE_LABOUR_N = {"high_school_or_less": 262, "bachelors_or_more": 453}
ALL_TENURE_EMPLOYED = {"high_school_or_less": 0.645, "bachelors_or_more": 0.746}
ALL_TENURE_UNEMPLOYED = {"high_school_or_less": 0.236, "bachelors_or_more": 0.207}
LONG_PRIME_EMPLOYED = {"high_school_or_less": 0.732, "bachelors_or_more": 0.715}
EMPLOYED_GAP_PP = {"long_tenured": (-1.7, 5.9), "all_tenure": (10.1, 3.7)}  # (gap, se), percentage points
GAP_KEYS = ["gap_pp", "se_pp", "ci_low_pp", "ci_high_pp", "n_bachelors_or_more", "n_high_school_or_less", "sample"]
EMPLOYED_CODES, UNEMPLOYED_CODES, NOT_IN_LF_CODES = (1, 2), (3, 4), (5, 6, 7)
BA_PLUS_CODES, HS_OR_LESS_CODES = (43, 46), (31, 39)


def walk(node: object, path: str = "") -> list[tuple[str, dict]]:
    """Every dict in a nested results structure with its path."""
    found = []
    if isinstance(node, dict):
        found.append((path, node))
        for key, value in node.items():
            found.extend(walk(value, f"{path}/{key}"))
    elif isinstance(node, list):
        for index, value in enumerate(node):
            found.extend(walk(value, f"{path}[{index}]"))
    return found


class Table10Parse(unittest.TestCase):
    def test_table10_parsed(self) -> None:
        betas = build_analysis.table10_human_beta(build_analysis.TABLE10_PATH)
        self.assertEqual(len(betas), TABLE10_LEVELS)
        self.assertEqual(list(betas.values()), TABLE10_BETAS)
        self.assertEqual(set(betas), set(occupations.ENTRY_ORDER))
        self.assertEqual(list(betas)[2], "Postsecondary nondegree award")
        self.assertEqual(list(betas)[3], "Some college, no degree")

    def test_missing_table_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as scratch:
            empty = os.path.join(scratch, "empty.txt")
            with open(empty, "w", encoding="utf-8") as handle:
                handle.write("no table here\n")
            with self.assertRaises(ValueError):
                build_analysis.table10_human_beta(empty)


def exposure_sample() -> occupations.Sample:
    return make_sample([("11-0001", BA, 1000, 1100), ("11-0002", HS, 3000, 3300), ("11-0003", HS, 2000, 1800),
                        ("11-0004", MA, 1000, 950), ("11-0005", HS, 100, 100)])


def exposure_scores_frame() -> pd.DataFrame:
    return pd.DataFrame({"occ_code": ["11-0001", "11-0002", "11-0004", "11-0005"],
                         "alpha": [0.1, 0.2, 0.3, 0.4], "beta": [0.6, 0.2, 0.8, 0.4], "gamma": [0.7, 0.3, 0.9, 0.5]})


class ExposureSection(unittest.TestCase):
    def setUp(self) -> None:
        patch = mock.patch.object(occupations, "exposure_scores", return_value=exposure_scores_frame())
        self.scores = patch.start()
        self.addCleanup(patch.stop)
        self.section = build_analysis.exposure_section(exposure_sample())

    def test_uses_the_bridge_rule_and_names_it(self) -> None:
        self.scores.assert_called_once_with(rule=occupations.RULE_HYBRID_BRIDGE)
        self.assertIn(occupations.RULE_HYBRID_BRIDGE, self.section["rule"])

    def test_weighted_and_unweighted_means(self) -> None:
        cell = self.section["by_level"][HS]
        self.assertAlmostEqual(cell["weighted"]["beta"], (3300 * 0.2 + 100 * 0.4) / 3400)
        self.assertAlmostEqual(cell["unweighted"]["beta"], 0.3)
        self.assertAlmostEqual(cell["weighted"]["alpha"], (3300 * 0.2 + 100 * 0.4) / 3400)
        self.assertEqual(cell["n"], 2)
        self.assertEqual(cell["sample"], profile_data.sid(["11-0002", "11-0005"]))

    def test_unscored_codes_are_listed_with_employment(self) -> None:
        self.assertEqual([d["occ_code"] for d in self.section["no_score"]], ["11-0003"])
        self.assertEqual(self.section["no_score"][0]["emp_end"], 1800)
        self.assertEqual(self.section["no_score_n"], 1)
        self.assertEqual(self.section["n"], 4)
        self.assertEqual(self.section["sample"], profile_data.sid(["11-0001", "11-0002", "11-0004", "11-0005"]))

    def test_empty_level_has_no_mean_not_nan(self) -> None:
        cell = self.section["by_level"]["No formal educational credential"]
        self.assertEqual(cell["n"], 0)
        self.assertIsNone(cell["weighted"]["beta"])
        self.assertIsNone(cell["unweighted"]["beta"])

    def test_exposure_peak_level_is_the_highest_weighted_beta(self) -> None:
        self.assertEqual(self.section["peak_level"], MA)
        self.assertIn(self.section["peak_level"], occupations.ENTRY_ORDER)

    def test_ba_plus_above_rest_is_a_flag(self) -> None:
        self.assertIs(self.section["ba_plus_above_rest"], True)
        flipped = exposure_scores_frame().assign(beta=[0.1, 0.9, 0.2, 0.9])
        with mock.patch.object(occupations, "exposure_scores", return_value=flipped):
            self.assertIs(build_analysis.exposure_section(exposure_sample())["ba_plus_above_rest"], False)

    def test_table10_check_is_emitted_beside_the_build_means(self) -> None:
        check = self.section["table10_check"]
        self.assertEqual(set(check["paper_human_beta"]), set(occupations.ENTRY_ORDER))
        self.assertEqual(check["build_unweighted_beta"][BA], 0.6)
        self.assertIsNone(check["build_unweighted_beta"]["No formal educational credential"])
        self.assertIsNone(check["difference"]["No formal educational credential"])
        self.assertAlmostEqual(check["difference"][BA], 0.6 - check["paper_human_beta"][BA])
        compared = [abs(v) for v in check["difference"].values() if v is not None]
        self.assertAlmostEqual(check["max_abs_difference"], max(compared))
        self.assertEqual(check["n"], self.section["n"])

    def test_read_goes_through_the_checked_path(self) -> None:
        with mock.patch.object(occupations, "exposure_scores", side_effect=REAL_EXPOSURE_SCORES):
            with mock.patch.object(profile_data, "path", side_effect=profile_data.DataMismatch("blocked")):
                with self.assertRaises(profile_data.DataMismatch):
                    build_analysis.exposure_section(exposure_sample())


def arithmetic_sample() -> tuple[occupations.Sample, pd.DataFrame]:
    """Every score column differs; HS has three codes whose mean is not their median; BA has two codes of different
    employment; the Associate's code sits 0.30 below the paper's Table 10 beta (the largest gap, and negative)."""
    rows = [("12-0001", HS, 100, 100), ("12-0002", HS, 100, 300), ("12-0003", HS, 100, 600),
            ("12-0004", BA, 100, 100), ("12-0005", BA, 100, 900), ("12-0006", AS, 100, 100)]
    scores = pd.DataFrame({"occ_code": [r[0] for r in rows],
                           "alpha": [0.10, 0.20, 0.90, 0.30, 0.50, 0.05],
                           "beta": [0.20, 0.50, 0.60, 0.40, 0.80, 0.01],
                           "gamma": [0.20, 0.50, 0.70, 0.60, 0.65, 0.15]})
    return make_sample(rows), scores


class ExposureArithmetic(unittest.TestCase):
    def setUp(self) -> None:
        sample, scores = arithmetic_sample()
        with mock.patch.object(occupations, "exposure_scores", return_value=scores):
            self.section = build_analysis.exposure_section(sample)

    def test_every_column_weighted_and_unweighted(self) -> None:
        hs = self.section["by_level"][HS]
        expected = {"alpha": ((0.10 * 100 + 0.20 * 300 + 0.90 * 600) / 1000, (0.10 + 0.20 + 0.90) / 3),
                    "beta": ((0.20 * 100 + 0.50 * 300 + 0.60 * 600) / 1000, (0.20 + 0.50 + 0.60) / 3),
                    "gamma": ((0.20 * 100 + 0.50 * 300 + 0.70 * 600) / 1000, (0.20 + 0.50 + 0.70) / 3)}
        for column, (weighted, unweighted) in expected.items():
            self.assertAlmostEqual(hs["weighted"][column], weighted, msg=column)
            self.assertAlmostEqual(hs["unweighted"][column], unweighted, msg=column)
        ba = self.section["by_level"][BA]
        self.assertAlmostEqual(ba["weighted"]["alpha"], (0.30 * 100 + 0.50 * 900) / 1000)
        self.assertAlmostEqual(ba["unweighted"]["gamma"], (0.60 + 0.65) / 2)
        self.assertAlmostEqual(ba["weighted"]["gamma"], (0.60 * 100 + 0.65 * 900) / 1000)

    def test_table10_uses_unweighted_means_and_the_absolute_largest_difference(self) -> None:
        check = self.section["table10_check"]
        paper = check["paper_human_beta"]
        self.assertAlmostEqual(check["build_unweighted_beta"][BA], 0.6)  # the weighted mean is 0.76
        self.assertAlmostEqual(check["difference"][AS], 0.01 - paper[AS])
        self.assertLess(check["difference"][AS], 0.0)
        self.assertGreater(check["difference"][HS], 0.0)
        self.assertGreater(check["difference"][HS], abs(check["difference"][BA]))
        self.assertAlmostEqual(check["max_abs_difference"], abs(0.01 - paper[AS]))
        self.assertGreater(check["max_abs_difference"], max(v for v in check["difference"].values() if v is not None))

    def test_ba_plus_above_rest_needs_every_ba_plus_level_above_every_other_weighted_beta(self) -> None:
        """Weighted: BA 0.8, MA 0.504, HS 0.614 (MA is not above). Unweighted: BA 0.8, MA 0.7, HS 0.36 (all above)."""
        rows = [("13-0001", HS, 100, 10), ("13-0002", HS, 100, 1000), ("13-0003", BA, 100, 100),
                ("13-0004", MA, 100, 10), ("13-0005", MA, 100, 1000)]
        scores = pd.DataFrame({"occ_code": [r[0] for r in rows], "alpha": [0.1] * 5, "gamma": [0.1] * 5,
                               "beta": [0.10, 0.62, 0.80, 0.90, 0.50]})
        with mock.patch.object(occupations, "exposure_scores", return_value=scores):
            section = build_analysis.exposure_section(make_sample(rows))
        by_level = section["by_level"]
        self.assertAlmostEqual(by_level[MA]["weighted"]["beta"], (0.9 * 10 + 0.5 * 1000) / 1010)
        self.assertAlmostEqual(by_level[MA]["unweighted"]["beta"], 0.7)
        self.assertAlmostEqual(by_level[HS]["weighted"]["beta"], (0.10 * 10 + 0.62 * 1000) / 1010)
        self.assertAlmostEqual(by_level[HS]["unweighted"]["beta"], 0.36)
        self.assertLess(by_level[MA]["weighted"]["beta"], by_level[HS]["weighted"]["beta"])
        self.assertIs(section["ba_plus_above_rest"], False)
        raised = scores.assign(beta=[0.10, 0.62, 0.80, 0.90, 0.80])
        with mock.patch.object(occupations, "exposure_scores", return_value=raised):
            self.assertIs(build_analysis.exposure_section(make_sample(rows))["ba_plus_above_rest"], True)

    def test_peak_level_and_ba_plus_flag_follow_the_weighted_beta_not_the_unweighted(self) -> None:
        """Weighted betas: HS 0.108, BA 0.40 (peak BA, above the rest). Unweighted: HS 0.50, BA 0.40 (peak HS)."""
        rows = [("15-0001", HS, 100, 10), ("15-0002", HS, 100, 1000), ("15-0003", BA, 100, 100)]
        scores = pd.DataFrame({"occ_code": [r[0] for r in rows], "alpha": [0.1] * 3, "gamma": [0.1] * 3,
                               "beta": [0.90, 0.10, 0.40]})
        with mock.patch.object(occupations, "exposure_scores", return_value=scores):
            section = build_analysis.exposure_section(make_sample(rows))
        by_level = section["by_level"]
        self.assertAlmostEqual(by_level[HS]["weighted"]["beta"], (0.9 * 10 + 0.1 * 1000) / 1010)
        self.assertAlmostEqual(by_level[HS]["unweighted"]["beta"], 0.5)
        self.assertGreater(by_level[HS]["unweighted"]["beta"], by_level[BA]["unweighted"]["beta"])
        self.assertGreater(by_level[BA]["weighted"]["beta"], by_level[HS]["weighted"]["beta"])
        self.assertEqual(section["peak_level"], BA)
        self.assertIs(section["ba_plus_above_rest"], True)

    def test_a_level_whose_scored_codes_have_no_employment_has_no_weighted_mean_not_nan(self) -> None:
        rows = [("14-0001", HS, 100, 0), ("14-0002", BA, 100, 50)]
        scores = pd.DataFrame({"occ_code": [r[0] for r in rows], "alpha": [0.1, 0.2], "beta": [0.3, 0.4], "gamma": [0.5, 0.6]})
        with mock.patch.object(occupations, "exposure_scores", return_value=scores):
            section = build_analysis.exposure_section(make_sample(rows))
        self.assertEqual(section["by_level"][HS]["weighted"], {"alpha": None, "beta": None, "gamma": None})
        self.assertAlmostEqual(section["by_level"][HS]["unweighted"]["beta"], 0.3)
        json.dumps(section, allow_nan=False)


class DisplacedSection(unittest.TestCase):
    def test_read_goes_through_the_checked_path(self) -> None:
        with mock.patch.object(profile_data, "path", side_effect=profile_data.DataMismatch("blocked")):
            with self.assertRaises(profile_data.DataMismatch):
                build_analysis.displaced_section()

    def test_cells_are_built_with_displaced_cell(self) -> None:
        frame = pd.DataFrame(
            {"PRDISPWK": [1] * 60, "PTSD18TN": [400] * 60, "PEMLR": [1] * 30 + [3] * 30, "PEEDUCA": [40] * 60,
             "PRTAGE": [40] * 60, "PESD19": [1] * 60, "PESCOW1": [1] * 60, "PEIO1COW": [1] * 60, "PEHRUSLT": [40] * 60,
             "PRFTLF": [1] * 60, "PRSLWKLY": [1000] * 60, "PRSCWKLY": [1000] * 30 + [500] * 30, "w": [1.0] * 60,
             "pid": [f"p{i}" for i in range(60)]})
        cells = build_analysis._status_cells(frame)
        self.assertEqual(cells["employed"]["share"], 0.5)
        self.assertEqual(cells["unemployed"]["share"], 0.5)
        self.assertEqual(cells["not_in_lf"]["share"], 0.0)
        for cell in cells.values():
            self.assertEqual((cell["n"], cell["sample"]), (60, profile_data.sid(frame.pid)))
        small = build_analysis._status_cells(frame.iloc[:49])
        self.assertTrue(all(c["suppressed"] and c["share"] is None for c in small.values()))


class EmployedGap(unittest.TestCase):
    """build_analysis._employed_gap on a synthetic group: the employed share of bachelor's or more minus that of high
    school or less, each over the records with a known status, in percentage points, its SE from paired replicates."""

    @staticmethod
    def group(ba_unemployed: int = 20) -> pd.DataFrame:
        """40 employed bachelor's records plus `ba_unemployed` unemployed ones, 30 employed and 30 not-in-labour-force
        high school records, then one of each with no status and one some-college record (neither counts)."""
        codes = ([(43, 1)] * 40 + [(43, 3)] * ba_unemployed + [(39, 1)] * 30 + [(39, 5)] * 30
                 + [(43, -1), (39, -1), (40, 1)])
        size = len(codes)
        frame = pd.DataFrame({"PEEDUCA": [c[0] for c in codes], "PEMLR": [c[1] for c in codes], "w": [1.0] * size,
                              "pid": [f"p{i}" for i in range(size)]})
        reps = {f"repwgt{i}": [1.0] * size for i in range(displaced.N_REPLICATES + 1)}
        first_hs = 40 + ba_unemployed
        reps["repwgt1"][0] = 3.0  # one employed bachelor's record
        reps["repwgt2"][first_hs] = 2.0  # one employed high school record
        reps["repwgt3"][0] = reps["repwgt3"][first_hs] = 5.0  # both, by the same weight
        return pd.concat([frame, pd.DataFrame(reps)], axis=1)

    def test_gap_se_and_interval_by_hand(self) -> None:
        gap = build_analysis._employed_gap(self.group())
        base = 40 / 60 - 30 / 60
        replicate_gaps = [42 / 62 - 30 / 60, 40 / 60 - 31 / 61, 44 / 64 - 34 / 64]
        se = math.sqrt(4 / 160 * sum((g - base) ** 2 for g in replicate_gaps))
        self.assertEqual(list(gap), GAP_KEYS)
        self.assertAlmostEqual(gap["gap_pp"], 100 * base, places=10)
        self.assertAlmostEqual(gap["se_pp"], 100 * se, places=10)
        self.assertAlmostEqual(gap["ci_low_pp"], 100 * base - 1.96 * 100 * se, places=10)
        self.assertAlmostEqual(gap["ci_high_pp"], 100 * base + 1.96 * 100 * se, places=10)
        self.assertEqual((gap["n_bachelors_or_more"], gap["n_high_school_or_less"]), (60, 60))
        self.assertEqual(gap["sample"], profile_data.sid([f"p{i}" for i in range(120)]))

    def test_a_base_below_the_minimum_has_no_gap(self) -> None:
        gap = build_analysis._employed_gap(self.group(ba_unemployed=displaced.MIN_BASE - 41))
        self.assertEqual(list(gap), GAP_KEYS)
        self.assertEqual((gap["n_bachelors_or_more"], gap["n_high_school_or_less"]), (displaced.MIN_BASE - 1, 60))
        for key in ("gap_pp", "se_pp", "ci_low_pp", "ci_high_pp"):
            self.assertIsNone(gap[key], key)
        json.dumps(gap, allow_nan=False)


class RowFiltersLiveInDisplaced(unittest.TestCase):
    """Each row filter has one home in displaced.py; changing it there must move build_analysis's numbers too."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.df = displaced.load_cps()

    def test_full_time_rule_change_reaches_the_bls_block(self) -> None:
        with mock.patch.object(displaced, "FULL_TIME_HOURS", 10 ** 6), mock.patch.object(displaced, "HOURS_VARIES", -999):
            universe = build_analysis._bls(self.df)["earnings_universe"]
        self.assertEqual(universe["full_time_now"], {"thousands": 0.0, "n": 0, "sample": profile_data.sid([])})
        self.assertEqual(universe["n"], 0)
        self.assertGreater(universe["before_full_time_now"]["thousands"], 0.0)

    def test_band_cut_points_come_from_displaced(self) -> None:
        with mock.patch.object(displaced, "BAND_LOW", 0.0), mock.patch.object(displaced, "BAND_HIGH", 10 ** 6):
            bands = build_analysis._bands(displaced.earnings_universe(self.df))
        self.assertEqual(bands["at_most_0.8"]["thousands"], 0.0)
        self.assertEqual(bands["1.2_or_more"]["thousands"], 0.0)

    def test_age_cut_comes_from_displaced(self) -> None:
        with mock.patch.object(displaced, "AGE_PRIME", (25, 26)):
            prime = build_analysis._bls(self.df)["long_tenured"]["status_25_to_54"]
            by_education = build_analysis._by_education(self.df)
        full = build_analysis._bls(self.df)["long_tenured"]["status_25_to_54"]
        self.assertLess(prime["employed"]["n"], full["employed"]["n"])
        self.assertLess(sum(g["status"]["employed"]["n"] for g in by_education.values()), full["employed"]["n"])

    def test_all_tenure_universe_comes_from_displaced(self) -> None:
        with mock.patch.object(displaced, "all_tenure", displaced.long_tenured):
            section = build_analysis._all_tenure(self.df)
        self.assertEqual([g["status"]["employed"]["n"] for g in section["by_education"].values()], LONG_PRIME_STATUS_N)


class ResultsSections(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.scratch = tempfile.TemporaryDirectory()
        cls.out = os.path.join(cls.scratch.name, "results.json")
        build_analysis.main(path=cls.out)
        with open(cls.out, encoding="utf-8") as handle:
            cls.text = handle.read()
        cls.results = json.loads(cls.text)
        cls.df = displaced.load_cps()

    @classmethod
    def tearDownClass(cls) -> None:
        cls.scratch.cleanup()

    def test_displaced_interval_level_is_emitted(self) -> None:
        interval = self.results["displaced"]["interval"]
        self.assertEqual(interval, {"level_pct": 95, "z": 1.96})

    def test_definitions_chart_2_prints_are_results(self) -> None:
        displaced_results = self.results["displaced"]
        self.assertEqual(displaced_results["age_prime"], {"from": 25, "to": 54})
        self.assertEqual(displaced_results["long_tenure_years"], 3)
        self.assertEqual(self.results["main_test"]["start_key"], "oews_mb3_2019")

    def test_by_age_compares_displaced_with_not_displaced(self) -> None:
        by_age = self.results["displaced"]["by_age"]
        self.assertEqual(list(by_age), list(displaced.AGE_LABELS))
        status_bases = 0
        for label in displaced.AGE_LABELS:
            group = by_age[label]
            self.assertEqual(set(group["unemployed_share"]), {"displaced", "not_displaced"}, label)
            for side in ("displaced", "not_displaced"):
                self.assertIn("n", group["unemployed_share"][side], label)
            self.assertEqual(set(group["status"]), {"employed", "unemployed", "not_in_lf"}, label)
            status_bases += group["status"]["employed"]["n"]
        cut = self.results["displaced"]["exclusions"]["age_cut"]["long_tenured"]
        self.assertEqual(status_bases, self.results["displaced"]["bls"]["long_tenured"]["n"] - cut)

    def test_results_sections(self) -> None:
        for key in ("main_test", "robustness", "totals", "named", "displaced", "exposure", "education_mix", "close"):
            self.assertIn(key, self.results)
        for key in ("by_education", "by_age", "earnings", "bls", "exclusions"):
            self.assertIn(key, self.results["displaced"])
        self.assertEqual(self.results["main_test"]["n"], MAIN_SAMPLE_N)
        exclusions = self.results["displaced"]["exclusions"]
        self.assertIn("rule", exclusions)
        self.assertIn("earnings_universe_n", exclusions)
        self.assertEqual(self.results["exposure"]["rule"].count(occupations.RULE_HYBRID_BRIDGE), 1)
        self.assertEqual(self.results["close"]["start_year"], 2019)
        self.assertEqual(self.results["close"]["end_year"], 2025)
        change = self.results["close"]["total_change"]
        self.assertEqual(change, self.results["totals"]["mb3_2019_to_2025"])

    def test_every_statistic_has_n_and_sample(self) -> None:
        checked = 0
        for path, node in walk(self.results):
            if STATISTIC_KEYS & set(node):
                checked += 1
                self.assertIn("n", node, path)
                self.assertIn("sample", node, path)
        self.assertGreater(checked, 40)
        for area in ("IDN", "USA"):
            self.assertIn("n", self.results["education_mix"][area])
            self.assertIn("sample", self.results["education_mix"][area])

    def test_suppressed_cells_have_null_share(self) -> None:
        for path, node in walk(self.results):
            if "suppressed" in node:
                self.assertEqual(node["share"] is None, node["suppressed"], path)
                if node["suppressed"]:
                    self.assertLess(node["n"], displaced.MIN_BASE, path)

    def test_no_nan_in_results(self) -> None:
        self.assertNotIn("NaN", self.text)
        self.assertNotIn("Infinity", self.text)

    def test_bls_values_are_reproduced(self) -> None:
        bls = self.results["displaced"]["bls"]
        self.assertAlmostEqual(bls["displaced"]["thousands"], BLS_DISPLACED_THOUSANDS, delta=0.5)
        self.assertAlmostEqual(bls["long_tenured"]["thousands"], BLS_LONG_TENURED_THOUSANDS, delta=0.5)
        self.assertEqual(bls["long_tenured"]["n"], BLS_LONG_TENURED_RECORDS)
        self.assertAlmostEqual(bls["displaced"]["se_persons"], BLS_SE_PERSONS, delta=SE_TOLERANCE * BLS_SE_PERSONS)
        as_much = bls["earnings_universe"]["as_much_or_more"]["share"]
        self.assertEqual(round(PERCENT * as_much, 1), BLS_AS_MUCH_OR_MORE_PCT)
        prime = bls["long_tenured"]["status_25_to_54"]
        for name, expected in BLS_STATUS_25_54_PCT.items():
            self.assertEqual(round(PERCENT * prime[name]["share"], 1), expected, name)
            self.assertIn("sample", prime[name])
        universe = bls["earnings_universe"]
        self.assertEqual(round(universe["before_full_time_now"]["thousands"]), BLS_TABLE7_BEFORE_FULL_TIME)
        self.assertEqual(round(universe["full_time_now"]["thousands"]), BLS_TABLE7_FULL_TIME_NOW)
        self.assertEqual([round(v["thousands"]) for v in universe["bands"].values()], BLS_TABLE7_BANDS)
        self.assertEqual(list(universe["bands"]), ["at_most_0.8", "above_0.8_below_1", "1_to_below_1.2", "1.2_or_more"])
        self.assertEqual((universe["before_full_time_now"]["n"], universe["full_time_now"]["n"]),
                         (BLS_TABLE7_BEFORE_FULL_TIME_N, BLS_TABLE7_FULL_TIME_NOW_N))
        self.assertEqual([v["n"] for v in universe["bands"].values()], BLS_TABLE7_BANDS_N)
        self.assertEqual(round(universe["thousands"]), BLS_TABLE7_BANDS_TOTAL)
        self.assertIn("sum of the four bands", universe["thousands_note"])
        self.assertNotIn("bands_thousands", universe)
        self.assertNotIn("full_time_now_thousands", universe)

    def test_main_test_and_named_rows_are_pinned_as_literals(self) -> None:
        main = self.results["main_test"]
        self.assertEqual((main["start_key"], main["end_key"]), ("oews_mb3_2019", "oews_2025"))
        self.assertEqual((main["jobs_added"], main["jobs_lost"]), (MAIN_JOBS_ADDED, MAIN_JOBS_LOST))
        self.assertEqual(main["depends_on"], build_analysis.reversals(main["supports_claim"], self.results["robustness"]))
        robustness = self.results["robustness"]
        self.assertEqual(set(robustness), {"official_2019_start", "end_2022", "drop_pandemic_fallers", "level_weight",
                                           "attainment_weight"})
        for key, variant in robustness.items():
            self.assertGreater(variant["n"], 0, key)
        self.assertEqual((robustness["official_2019_start"]["start_key"], robustness["end_2022"]["end_key"]),
                         ("oews_2019", "oews_2022"))
        named = self.results["named"]
        self.assertEqual((named["cashiers"]["occ_code"], named["cashiers"]["emp_start"]), ("41-2011", 3_558_310))
        self.assertEqual(named["telemarketers"]["occ_code"], "41-9041")
        self.assertEqual(len(named["soc_direct_matches"]), 2)

    def own_base(self, mask: pd.Series) -> tuple[int, str]:
        base = self.df[mask]
        return len(base), profile_data.sid(base.pid)

    def table7_masks(self) -> dict[str, pd.Series]:
        """Table 7's lines written out from the raw codes (not through displaced.py's filters)."""
        df = self.df
        long = (df.PRDISPWK == 1) & (df.PTSD18TN >= 300)
        base = long & df.PESCOW1.between(1, 5) & (df.PESD19 == 1) & df.PEMLR.isin([1, 2])
        now = base & ((df.PEHRUSLT >= 35) | ((df.PEHRUSLT == -4) & (df.PRFTLF == 1))) & df.PEIO1COW.between(1, 5)
        universe = now & (df.PRSLWKLY > 0) & (df.PRSCWKLY >= 0)
        ratio = df.PRSCWKLY / df.PRSLWKLY.where(df.PRSLWKLY > 0)
        return {"displaced": df.PRDISPWK == 1, "long": long, "base": base, "now": now, "universe": universe,
                "at_most_0.8": universe & (ratio <= 0.8), "above_0.8_below_1": universe & (ratio > 0.8) & (ratio < 1),
                "1_to_below_1.2": universe & (ratio >= 1) & (ratio < 1.2), "1.2_or_more": universe & (ratio >= 1.2)}

    def test_each_bls_statistic_carries_the_n_and_sample_of_its_own_records(self) -> None:
        bls, masks = self.results["displaced"]["bls"], self.table7_masks()
        universe = bls["earnings_universe"]
        expected = {("displaced",): ("displaced", BLS_DISPLACED_N), ("long_tenured",): ("long", BLS_LONG_TENURED_RECORDS),
                    ("earnings_universe",): ("universe", 299),
                    ("earnings_universe", "before_full_time_now"): ("base", BLS_TABLE7_BEFORE_FULL_TIME_N),
                    ("earnings_universe", "full_time_now"): ("now", BLS_TABLE7_FULL_TIME_NOW_N)}
        for name, n in zip(universe["bands"], BLS_TABLE7_BANDS_N):
            expected[("earnings_universe", "bands", name)] = (name, n)
        samples = set()
        for path, (mask, n) in expected.items():
            node = bls
            for step in path:
                node = node[step]
            own_n, own_sample = self.own_base(masks[mask])
            self.assertEqual((node["n"], node["sample"]), (own_n, own_sample), path)
            self.assertEqual(own_n, n, path)
            samples.add(node["sample"])
        self.assertEqual(len(samples), len(expected))
        self.assertEqual(universe["as_much_or_more"]["sample"], universe["sample"])
        self.assertEqual(self.results["displaced"]["earnings"]["total"]["sample"], universe["sample"])
        self.assertEqual(self.results["displaced"]["earnings"]["total"]["share"], universe["as_much_or_more"]["share"])
        self.assertEqual(self.results["exposure"]["table10_check"]["sample"], self.results["exposure"]["sample"])
        self.assertEqual(self.results["exposure"]["table10_check"]["n"], BRIDGE_SCORED_CODES)

    def test_exclusion_counts_reach_results_and_the_by_age_bases_reconcile(self) -> None:
        exclusions = self.results["displaced"]["exclusions"]
        self.assertEqual(exclusions["age_cut"]["not_displaced"], NOT_DISPLACED_UNDER_25)
        self.assertEqual(exclusions["outside_universe"]["records"], OUTSIDE_UNIVERSE_RECORDS)
        df = self.df
        not_displaced = df[df.PRDISPWK == 0]
        labour = not_displaced.PEMLR.isin(LABOUR_FORCE)
        under_25 = not_displaced.PRTAGE < 25
        self.assertEqual(int(under_25.sum()), exclusions["age_cut"]["not_displaced"])
        by_age = self.results["displaced"]["by_age"]
        bases = sum(by_age[label]["unemployed_share"]["not_displaced"]["n"] for label in displaced.AGE_LABELS)
        self.assertEqual(bases + int((labour & under_25).sum()), int(labour.sum()))
        self.assertEqual(bases, int((labour & ~under_25).sum()))
        self.assertEqual(int((df.PRDISPWK == 0).sum()) + int((df.PRDISPWK == 1).sum()) + exclusions["outside_universe"]["records"],
                         len(df))

    def test_unemployed_share_cells_are_the_unemployed_over_the_labour_force_on_the_right_group(self) -> None:
        df = self.df
        not_displaced, long = df[df.PRDISPWK == 0], df[(df.PRDISPWK == 1) & (df.PTSD18TN >= 300)]
        by_education = self.results["displaced"]["by_education"]
        by_age = self.results["displaced"]["by_age"]
        for groups in (by_education, by_age):
            for label, group in groups.items():
                status = group["status"]
                employed, unemployed = status["employed"]["share"], status["unemployed"]["share"]
                self.assertAlmostEqual(group["unemployed_share"]["displaced"]["share"], unemployed / (employed + unemployed),
                                       places=12, msg=label)
        prime = not_displaced.PRTAGE.between(25, 54) & not_displaced.PEMLR.isin(LABOUR_FORCE)
        edu_n = [int((prime & not_displaced.PEEDUCA.between(lo, hi)).sum()) for lo, hi in EDU_CODE_RANGES]
        age_n = [int((not_displaced.PEMLR.isin(LABOUR_FORCE) & not_displaced.PRTAGE.between(lo, hi)).sum())
                 for lo, hi in AGE_RANGES]
        long_age_n = [int((long.PEMLR.isin(LABOUR_FORCE) & long.PRTAGE.between(lo, hi)).sum()) for lo, hi in AGE_RANGES]
        self.assertEqual(edu_n, NOT_DISPLACED_LABOUR_N_BY_EDU)
        self.assertEqual(age_n, NOT_DISPLACED_LABOUR_N_BY_AGE)
        self.assertEqual(long_age_n, LONG_LABOUR_N_BY_AGE)
        self.assertEqual([g["unemployed_share"]["not_displaced"]["n"] for g in by_education.values()], edu_n)
        self.assertEqual([g["unemployed_share"]["not_displaced"]["n"] for g in by_age.values()], age_n)
        self.assertEqual([g["unemployed_share"]["displaced"]["n"] for g in by_age.values()], long_age_n)
        for (lo, hi), group in zip(AGE_RANGES, by_age.values()):
            mine = long[long.PEMLR.isin(LABOUR_FORCE) & long.PRTAGE.between(lo, hi)]
            theirs = not_displaced[not_displaced.PEMLR.isin(LABOUR_FORCE) & not_displaced.PRTAGE.between(lo, hi)]
            for side, d in (("displaced", mine), ("not_displaced", theirs)):
                share = d.w[d.PEMLR.isin((3, 4))].sum() / d.w.sum()
                self.assertAlmostEqual(group["unemployed_share"][side]["share"], share, places=12, msg=side)
                self.assertEqual(group["unemployed_share"][side]["sample"], profile_data.sid(d.pid), side)

    def test_earnings_by_education_and_total_are_pinned_and_recomputed(self) -> None:
        earnings = self.results["displaced"]["earnings"]
        universe = self.df[self.table7_masks()["universe"]]
        as_much = universe.PRSCWKLY >= universe.PRSLWKLY
        cells = list(earnings["by_education"].values())
        self.assertEqual([c["n"] for c in cells], EARNINGS_N_BY_EDU)
        self.assertEqual(sum(EARNINGS_N_BY_EDU), earnings["total"]["n"] - earnings["missing_education_n"])
        for cell, (lo, hi), share in zip(cells, EDU_CODE_RANGES, EARNINGS_SHARE_BY_EDU):
            group = universe[universe.PEEDUCA.between(lo, hi)]
            plain = group.w[as_much[group.index]].sum() / group.w.sum()
            self.assertAlmostEqual(cell["share"], plain, places=12)
            self.assertEqual(round(cell["share"], 3), share)
            self.assertEqual(cell["sample"], profile_data.sid(group.pid))
        total = universe.w[as_much].sum() / universe.w.sum()
        self.assertAlmostEqual(earnings["total"]["share"], total, places=12)
        self.assertEqual(earnings["total"]["sample"], profile_data.sid(universe.pid))
        self.assertEqual(earnings["threshold"], 1.0)

    def test_exposure_ba_plus_flag_follows_the_emitted_weighted_betas(self) -> None:
        exposure = self.results["exposure"]
        beta = {level: cell["weighted"]["beta"] for level, cell in exposure["by_level"].items() if cell["n"]}
        top = [v for k, v in beta.items() if k in occupations.BA_PLUS]
        rest = [v for k, v in beta.items() if k not in occupations.BA_PLUS]
        self.assertEqual(exposure["ba_plus_above_rest"], min(top) > max(rest))
        self.assertIs(exposure["ba_plus_above_rest"], False)
        self.assertEqual(exposure["peak_level"], max(beta, key=beta.get))

    def test_minimum_cell_size_is_emitted(self) -> None:
        self.assertEqual(self.results["displaced"]["min_base"], displaced.MIN_BASE)

    def test_education_groups_and_earnings_cells(self) -> None:
        by_education = self.results["displaced"]["by_education"]
        self.assertEqual(list(by_education), list(displaced.EDU_LABELS))
        for group in by_education.values():
            self.assertIn("share", group["unemployed_share"]["displaced"])
            self.assertIn("share", group["unemployed_share"]["not_displaced"])
            self.assertEqual(set(group["status"]), {"employed", "unemployed", "not_in_lf"})
        self.assertEqual([g["status"]["employed"]["n"] for g in by_education.values()], LONG_PRIME_STATUS_N)
        self.assertEqual([g["unemployed_share"]["displaced"]["n"] for g in by_education.values()], LONG_PRIME_LABOUR_N)
        earnings = self.results["displaced"]["earnings"]
        self.assertEqual(list(earnings["by_education"]), list(displaced.EDU_LABELS))
        self.assertEqual(earnings["total"]["n"], self.results["displaced"]["exclusions"]["earnings_universe_n"])

    def test_exposure_peak_is_emitted_not_asserted(self) -> None:
        exposure = self.results["exposure"]
        self.assertIn(exposure["peak_level"], occupations.ENTRY_ORDER)
        self.assertIsInstance(exposure["ba_plus_above_rest"], bool)
        self.assertEqual(exposure["n"], BRIDGE_SCORED_CODES)
        check = exposure["table10_check"]
        self.assertEqual(list(check["paper_human_beta"].values()), TABLE10_BETAS)
        self.assertGreaterEqual(check["max_abs_difference"], 0.0)

    def test_all_tenure_by_education_is_recomputed_from_the_raw_codes(self) -> None:
        section = self.results["displaced"]["all_tenure"]
        self.assertEqual(list(section), ["rule", "by_education"])
        self.assertEqual(section["rule"], displaced.ALL_TENURE_RULE)
        self.assertEqual(list(section["by_education"]), list(displaced.EDU_LABELS))
        df, tenure_unknown = self.df, 0
        for (lo, hi), (label, group) in zip(EDU_CODE_RANGES, section["by_education"].items()):
            every = df[(df.PRDISPWK == 1) & df.PRTAGE.between(25, 54) & df.PEEDUCA.between(lo, hi)]
            known, labour = every[every.PEMLR.between(1, 7)], every[every.PEMLR.isin(LABOUR_FORCE)]
            tenure_unknown += int((known.PTSD18TN < 0).sum())
            self.assertEqual(list(group), ["unemployed_share", "status"], label)
            self.assertEqual(list(group["unemployed_share"]), ["displaced"], label)
            unemployed = group["unemployed_share"]["displaced"]
            self.assertEqual((unemployed["n"], unemployed["sample"]), (len(labour), profile_data.sid(labour.pid)), label)
            share = labour.w[labour.PEMLR.isin(UNEMPLOYED_CODES)].sum() / labour.w.sum()
            self.assertAlmostEqual(unemployed["share"], share, places=12, msg=label)
            self.assertIsNotNone(unemployed["se"], label)
            self.assertEqual(list(group["status"]), ["employed", "unemployed", "not_in_lf"], label)
            for key, codes in (("employed", EMPLOYED_CODES), ("unemployed", UNEMPLOYED_CODES),
                               ("not_in_lf", NOT_IN_LF_CODES)):
                cell = group["status"][key]
                self.assertEqual((cell["n"], cell["sample"]), (len(known), profile_data.sid(known.pid)), f"{label} {key}")
                share = known.w[known.PEMLR.isin(codes)].sum() / known.w.sum()
                self.assertAlmostEqual(cell["share"], share, places=12, msg=f"{label} {key}")
                self.assertIsNotNone(cell["se"], f"{label} {key}")
        self.assertGreater(tenure_unknown, 0)  # records with a missing tenure code are in this universe
        by_education = section["by_education"]
        for label, n in ALL_TENURE_STATUS_N.items():
            self.assertEqual(by_education[label]["status"]["employed"]["n"], n, label)
            self.assertEqual(by_education[label]["unemployed_share"]["displaced"]["n"], ALL_TENURE_LABOUR_N[label], label)
            self.assertEqual(round(by_education[label]["status"]["employed"]["share"], 3), ALL_TENURE_EMPLOYED[label])
            self.assertEqual(round(by_education[label]["unemployed_share"]["displaced"]["share"], 3),
                             ALL_TENURE_UNEMPLOYED[label])

    @staticmethod
    def _employed(d: pd.DataFrame, weight: str) -> float:
        return float(d[weight][d.PEMLR.isin(EMPLOYED_CODES)].sum() / d[weight].sum())

    def test_employed_gap_is_recomputed_with_paired_replicates(self) -> None:
        gaps = self.results["displaced"]["employed_gap"]
        self.assertEqual(list(gaps), ["long_tenured", "all_tenure"])
        df = self.df
        universes = {"long_tenured": (df.PRDISPWK == 1) & (df.PTSD18TN >= 300), "all_tenure": df.PRDISPWK == 1}
        for name, keep in universes.items():
            known = df[keep & df.PRTAGE.between(25, 54) & df.PEMLR.between(1, 7)]
            top, bottom = known[known.PEEDUCA.between(*BA_PLUS_CODES)], known[known.PEEDUCA.between(*HS_OR_LESS_CODES)]
            base = self._employed(top, "w") - self._employed(bottom, "w")
            spread = sum((self._employed(top, f"repwgt{r}") - self._employed(bottom, f"repwgt{r}") - base) ** 2
                         for r in range(1, 161))
            se = math.sqrt(4 / 160 * spread)
            gap = gaps[name]
            self.assertEqual(list(gap), GAP_KEYS, name)
            self.assertAlmostEqual(gap["gap_pp"], 100 * base, places=9, msg=name)
            self.assertAlmostEqual(gap["se_pp"], 100 * se, places=9, msg=name)
            self.assertAlmostEqual(gap["ci_low_pp"], gap["gap_pp"] - 1.96 * gap["se_pp"], places=12, msg=name)
            self.assertAlmostEqual(gap["ci_high_pp"], gap["gap_pp"] + 1.96 * gap["se_pp"], places=12, msg=name)
            self.assertEqual((gap["n_bachelors_or_more"], gap["n_high_school_or_less"]), (len(top), len(bottom)), name)
            self.assertEqual(gap["sample"], profile_data.sid(pd.concat([top.pid, bottom.pid])), name)
            self.assertEqual((round(gap["gap_pp"], 1), round(gap["se_pp"], 1)), EMPLOYED_GAP_PP[name], name)

    def test_employed_gap_matches_the_emitted_status_shares(self) -> None:
        d = self.results["displaced"]
        for name, by_education in (("long_tenured", d["by_education"]), ("all_tenure", d["all_tenure"]["by_education"])):
            top = by_education["bachelors_or_more"]["status"]["employed"]
            bottom = by_education["high_school_or_less"]["status"]["employed"]
            gap = d["employed_gap"][name]
            self.assertAlmostEqual(gap["gap_pp"], 100 * (top["share"] - bottom["share"]), places=9, msg=name)
            self.assertEqual((gap["n_bachelors_or_more"], gap["n_high_school_or_less"]), (top["n"], bottom["n"]), name)
            self.assertNotEqual(gap["sample"], top["sample"], name)
        long = d["by_education"]
        for label, share in LONG_PRIME_EMPLOYED.items():
            self.assertEqual(round(long[label]["status"]["employed"]["share"], 3), share, label)

    def test_education_mix_is_the_latest_common_year(self) -> None:
        mix = self.results["education_mix"]
        self.assertEqual(mix["year"], 2024)
        self.assertEqual(round(PERCENT * mix["USA"]["bachelor_plus"], 2), 41.37)


if __name__ == "__main__":
    unittest.main()
