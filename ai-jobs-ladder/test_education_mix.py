"""Tests for education_mix.py: Indonesia beside the US, employment by education level (ILOSTAT, hash-pinned).
Run from the post folder: python3 -m unittest test_education_mix"""
import unittest
from unittest import mock

import pandas as pd

import education_mix
import profile_data

PERCENT = 100.0
TOTAL_TOLERANCE_THOUSANDS = 0.01


def pct(value: float) -> float:
    return round(PERCENT * value, 2)


class EducationMixRealDataTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.mix = education_mix.shares()

    def test_latest_common_year(self) -> None:
        self.assertEqual(education_mix.latest_common_year(), 2024)

    def test_advanced_share(self) -> None:
        self.assertEqual(pct(self.mix["IDN"]["levels"][3]), 12.75)
        self.assertEqual(pct(self.mix["USA"]["levels"][3]), 52.08)

    def test_levels_are_pinned_in_order(self) -> None:
        """less than basic, basic, intermediate, advanced; chart 4 zips these with its fixed names and colours."""
        self.assertEqual([pct(v) for v in self.mix["IDN"]["levels"]], [12.2, 41.85, 33.2, 12.75])
        self.assertEqual([pct(v) for v in self.mix["USA"]["levels"]], [0.15, 3.09, 44.68, 52.08])
        self.assertEqual(education_mix.AGGREGATE_CODES, ("EDU_AGGREGATE_LTB", "EDU_AGGREGATE_BAS",
                                                         "EDU_AGGREGATE_INT", "EDU_AGGREGATE_ADV"))

    def test_short_cycle_share(self) -> None:
        self.assertEqual(pct(self.mix["IDN"]["short_cycle"]), 2.36)
        self.assertEqual(pct(self.mix["USA"]["short_cycle"]), 10.72)

    def test_bachelor_plus_share(self) -> None:
        self.assertEqual(pct(self.mix["IDN"]["bachelor_plus"]), 10.39)
        self.assertEqual(pct(self.mix["USA"]["bachelor_plus"]), 41.37)

    def test_levels_sum_to_total(self) -> None:
        for area, entry in self.mix.items():
            self.assertEqual(len(entry["levels"]), 4, area)
            self.assertAlmostEqual(sum(entry["levels"]), 1.0, delta=1e-6, msg=area)
            rows = education_mix.level_rows(area, 2024)
            level_sum = sum(rows[code] for code in education_mix.AGGREGATE_CODES)
            self.assertAlmostEqual(level_sum, entry["total_thousands"], delta=TOTAL_TOLERANCE_THOUSANDS, msg=area)

    def test_n_and_sample(self) -> None:
        for area, entry in self.mix.items():
            self.assertEqual(entry["n"], 8, area)  # 4 aggregate levels + ISCED-11 levels 5, 6, 7, 8
            self.assertEqual(len(entry["sample"]), profile_data.SID_LENGTH, area)
        self.assertNotEqual(self.mix["IDN"]["sample"], self.mix["USA"]["sample"])


class SampleReportTest(unittest.TestCase):
    def test_report_states_rule_year_split_and_drops(self) -> None:
        report = education_mix.sample_report()
        self.assertEqual(report["rule"], education_mix.SAMPLE_RULE)
        for part in ("SEX_T", "IDN", "USA", "EDU_AGGREGATE_TOTAL", "ISCED11_5", "ISCED11_6+7+8"):
            self.assertIn(part, report["rule"])
        self.assertEqual(report["year"], 2024)
        self.assertEqual(report["split"]["short_cycle"], ["EDU_ISCED11_5"])
        self.assertEqual(report["split"]["bachelor_plus"], list(education_mix.BACHELOR_PLUS_CODES))
        self.assertEqual(report["split"]["denominator"], "EDU_AGGREGATE_TOTAL")
        self.assertEqual(report["dropped"], {"missing_obs_value": 0, "rows": []})  # pinned file has none

    def test_split_names_the_levels_in_order(self) -> None:
        self.assertEqual(education_mix.sample_report()["split"]["aggregate_levels"],
                         ["EDU_AGGREGATE_LTB", "EDU_AGGREGATE_BAS", "EDU_AGGREGATE_INT", "EDU_AGGREGATE_ADV"])

    def inject_missing(self, area: str, year: int, code: str) -> pd.DataFrame:
        raw = pd.read_csv(profile_data.path("ilostat"))
        mask = (raw.sex == "SEX_T") & (raw.ref_area == area) & (raw.time == year) & (raw.classif1 == code)
        self.assertEqual(int(mask.sum()), 1)
        injected = raw.copy()
        injected.loc[mask, "obs_value"] = float("nan")
        return injected

    def test_drops_outside_the_sample_are_not_reported(self) -> None:
        for area, year, code in (("IDN", 2000, "EDU_AGGREGATE_TOTAL"), ("IDN", 1996, "EDU_AGGREGATE_LTB"),
                                 ("IDN", 2024, "EDU_ISCED11_X")):
            injected = self.inject_missing(area, year, code)
            with mock.patch.object(pd, "read_csv", return_value=injected):
                report = education_mix.sample_report()
            self.assertEqual(report["year"], 2024, (area, year, code))
            self.assertEqual(report["dropped"]["missing_obs_value"], 0, (area, year, code))
            self.assertEqual(report["dropped"]["rows"], [], (area, year, code))

    def test_a_missing_used_row_is_reported_with_its_reason_and_moves_the_year(self) -> None:
        injected = self.inject_missing("IDN", 2024, "EDU_ISCED11_5")
        with mock.patch.object(pd, "read_csv", return_value=injected):
            report = education_mix.sample_report()
        self.assertEqual(report["year"], 2023)
        self.assertEqual(report["dropped"]["missing_obs_value"], 1)
        row, = report["dropped"]["rows"]
        self.assertEqual((row["ref_area"], row["classif1"], row["time"]), ("IDN", "EDU_ISCED11_5", 2024))
        self.assertIn("missing obs_value", row["reason"])

    def test_n_counts_level_rows_not_the_denominator(self) -> None:
        self.assertIn("denominator", education_mix.N_DEFINITION)
        self.assertNotIn(education_mix.TOTAL_CODE, education_mix.USED_CODES)

    def test_missing_obs_rows_in_the_sample_are_counted_when_dropped(self) -> None:
        raw = pd.read_csv(profile_data.path("ilostat"))
        mask = ((raw.sex == "SEX_T") & (raw.ref_area == "IDN") & (raw.time == 2024)
                & raw.classif1.isin(["EDU_AGGREGATE_LTB", "EDU_AGGREGATE_BAS", "EDU_AGGREGATE_INT"]))
        injected = raw.copy()
        injected.loc[mask, "obs_value"] = float("nan")
        with mock.patch.object(pd, "read_csv", return_value=injected):
            dropped = education_mix.sample_report()["dropped"]
        self.assertEqual(dropped["missing_obs_value"], 3)
        self.assertEqual([r["classif1"] for r in dropped["rows"]],
                         ["EDU_AGGREGATE_BAS", "EDU_AGGREGATE_INT", "EDU_AGGREGATE_LTB"])

    def test_report_reads_only_through_the_checked_path(self) -> None:
        with mock.patch.object(profile_data, "path", side_effect=profile_data.DataMismatch("blocked")):
            with self.assertRaises(profile_data.DataMismatch):
                education_mix.sample_report()


class UnreportedYearTest(unittest.TestCase):
    """A year that is not fully reported by both areas is refused by name, never echoed or left as a KeyError."""

    def test_a_year_only_one_area_reports_is_refused_naming_the_year_and_the_area(self) -> None:
        for call in (education_mix.shares, education_mix.sample_report):
            with self.assertRaises(ValueError, msg=call.__name__) as caught:
                call(2025)  # the file has USA 2025 but no IDN 2025
            self.assertIn("2025", str(caught.exception))
            self.assertIn("IDN", str(caught.exception))
            self.assertNotIn("USA", str(caught.exception))

    def test_a_year_neither_area_reports_names_both_areas(self) -> None:
        for call in (education_mix.shares, education_mix.sample_report):
            with self.assertRaises(ValueError, msg=call.__name__) as caught:
                call(1900)
            for part in ("1900", "IDN", "USA"):
                self.assertIn(part, str(caught.exception))

    def test_nan_year_is_refused_so_it_never_reaches_json(self) -> None:
        for call in (education_mix.shares, education_mix.sample_report):
            with self.assertRaises(ValueError, msg=call.__name__) as caught:
                call(float("nan"))
            self.assertIn("nan", str(caught.exception))

    def test_a_fully_reported_year_is_accepted(self) -> None:
        self.assertEqual(education_mix.sample_report(2023)["year"], 2023)
        self.assertEqual(set(education_mix.shares(2023)), set(education_mix.AREAS))


class HashCheckedReadTest(unittest.TestCase):
    def test_shares_reads_only_through_the_checked_path(self) -> None:
        with mock.patch.object(profile_data, "path", side_effect=profile_data.DataMismatch("blocked")):
            with self.assertRaises(profile_data.DataMismatch):
                education_mix.shares()

    def test_latest_common_year_reads_only_through_the_checked_path(self) -> None:
        with mock.patch.object(profile_data, "path", side_effect=profile_data.DataMismatch("blocked")):
            with self.assertRaises(profile_data.DataMismatch):
                education_mix.latest_common_year()


if __name__ == "__main__":
    unittest.main()
