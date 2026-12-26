"""Tests for pay.py: ILOSTAT pay, real pay over three deflators, survey rounds and the typical raise."""
import unittest
from unittest import mock

import pandas as pd

import pay
import windows

TOLERANCE = 0.01


class RealPayTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.real = pay.real_pay()

    def assert_move(self, result: dict, direction: str, expected: float, msg: str) -> None:
        other = "fall_pct" if direction == "rise_pct" else "rise_pct"
        self.assertNotIn(other, result, msg)
        self.assertAlmostEqual(result[direction], expected, delta=TOLERANCE, msg=msg)

    def test_flags_match_constant(self) -> None:
        self.assertEqual(pay.flagged_years(), [2008, 2013, 2021])
        self.assertEqual(tuple(pay.flagged_years()), windows.FLAGGED_BREAKS)

    def test_mean_windows(self) -> None:
        cases = {
            "2004_2007": ("fall_pct", 3.70), "2008_2012": ("rise_pct", 2.60),
            "2013_2015": ("rise_pct", 1.91), "2015_2017": ("rise_pct", 24.56),
            "2017_2020": ("fall_pct", 2.97), "2021_2024": ("rise_pct", 3.21),
            "2017_2024": ("fall_pct", 3.32), "2004_2024": ("rise_pct", 20.12),
        }
        found = self.real["mean"]["windows"]
        for key, (direction, expected) in cases.items():
            self.assert_move(found[key], direction, expected, key)
        self.assertAlmostEqual(found["2004_2024"]["low_pct"], 20.12, delta=TOLERANCE)
        self.assertAlmostEqual(found["2004_2024"]["high_pct"], 22.07, delta=TOLERANCE)

    def test_windows_name_their_breaks(self) -> None:
        cases = {
            "2017_2024": [2021], "2015_2017": [2016],
            "2004_2024": [2008, 2013, 2016, 2021], "2017_2020": [],
        }
        found = self.real["mean"]["windows"]
        for key, breaks in cases.items():
            self.assertEqual(found[key]["crosses"], breaks, key)

    def test_unstable_sign_is_marked(self) -> None:
        unstable = pay.real_change("mean", 2004, 2015)
        self.assertAlmostEqual(unstable["low_pct"], -0.25, delta=TOLERANCE)
        self.assertAlmostEqual(unstable["high_pct"], 1.53, delta=TOLERANCE)
        self.assertFalse(unstable["sign_stable"])
        self.assertTrue(pay.real_change("mean", 2017, 2024)["sign_stable"])

    def test_series_rows(self) -> None:
        rows = {row["year"]: row for row in self.real["mean"]["series"]}
        self.assertEqual(len(rows), 21)
        self.assertAlmostEqual(rows[2004]["index"], 100.0)
        self.assertAlmostEqual(rows[2024]["index"], 120.12, delta=TOLERANCE)
        self.assertAlmostEqual(rows[2024]["real"], rows[2024]["nominal"])
        self.assertAlmostEqual(rows[2004]["real"], 2382010, delta=1)
        self.assertEqual(self.real["dropped"]["years"], list(range(1996, 2004)))

    def test_within_segments(self) -> None:
        mean, median = (self.real[stat]["within_segments"] for stat in ("mean", "median"))
        self.assert_move(mean, "rise_pct", 0.83, "mean")
        self.assertAlmostEqual(mean["high_pct"], 1.50, delta=TOLERANCE)
        self.assert_move(median, "fall_pct", 8.12, "median")
        self.assertAlmostEqual(median["high_pct"], -7.50, delta=TOLERANCE)
        self.assertEqual((mean["n"], median["n"]), (20, 20))
        cleaner = self.real["mean"]["within_segments_without_pooled_starts"]
        self.assert_move(cleaner, "fall_pct", 3.43, "mean without pooled starts")
        self.assertAlmostEqual(cleaner["high_pct"], -2.97, delta=TOLERANCE)
        self.assertEqual(cleaner["segments"][2], [2014, 2015])
        spread = self.real["mean"]["within_segments_range"]
        self.assertAlmostEqual(spread["low_pct"], -3.43, delta=TOLERANCE)
        self.assertAlmostEqual(spread["high_pct"], 1.50, delta=TOLERANCE)
        self.assertFalse(spread["sign_stable"])

    def test_heaped_ends_are_named(self) -> None:
        found = {key: window["heaped_ends"] for key, window in self.real["median"]["windows"].items()}
        self.assertEqual(found, {
            "2004_2007": [2004, 2007], "2008_2012": [], "2013_2015": [], "2017_2020": [2020], "2021_2024": [2021],
            "2004_2015": [2004], "2015_2017": [], "2017_2024": [], "2019_2024": [2019], "2004_2024": [2004],
        })
        self.assertEqual(self.real["pooled_years"], [2013, 2021])

    def test_unstable_whole_percents_are_marked(self) -> None:
        marked = {stat: sorted(key for key, found in self.real[stat]["windows"].items()
                               if not (found["whole_pct_stable"] and found["sign_stable"]))
                  for stat in ("mean", "median")}
        self.assertEqual(marked["mean"], ["2004_2015", "2004_2024", "2019_2024"])
        self.assertEqual(marked["median"],
                         ["2004_2015", "2004_2024", "2008_2012", "2013_2015", "2019_2024"])

    def test_coverage(self) -> None:
        # 67,281.579 of 143,257.260 thousand
        self.assertEqual(self.real["coverage"]["year"], 2024)
        self.assertAlmostEqual(self.real["coverage"]["employees_share_pct"], 46.97, delta=TOLERANCE)

    def test_a_later_pay_year_is_not_ignored(self) -> None:
        table = pd.read_csv(pay.profile_data.path(pay.ANNUAL_KEYS["mean"]))
        newer = pd.concat([table, table[table["time"] == 2024].assign(time=2025)])
        with mock.patch.object(pay.pd, "read_csv", return_value=newer):
            with self.assertRaisesRegex(ValueError, "2025"):
                pay.load_pay("mean")

    def test_median_windows(self) -> None:
        found = self.real["median"]["windows"]
        for key, expected in {"2017_2024": 2.29, "2004_2024": 16.00, "2019_2024": 0.66}.items():
            self.assert_move(found[key], "rise_pct", expected, key)

    def test_heaping(self) -> None:
        median = self.real["median"]
        self.assertEqual(median["flat_runs"], [[2004, 2005], [2019, 2020, 2021]])
        self.assertAlmostEqual(median["jump_2016_pct"], 31.66, delta=TOLERANCE)
        self.assertEqual(median["heaped_years"], [2004, 2005, 2006, 2007, 2019, 2020, 2021])

    def test_rounds(self) -> None:
        cases = {
            "2021Q3_2024Q3": ("rise_pct", 9.65), "2017Q3_2024Q3": ("rise_pct", 0.11),
            "2017Q3_2020Q3": ("fall_pct", 6.77), "2016Q1_2016Q3": ("rise_pct", 14.57),
            "2015Q3_2016Q1": ("rise_pct", 4.30), "2017Q1_2020Q1": ("rise_pct", 0.33),
            "2017Q1_2024Q1": ("fall_pct", 6.93), "2022Q1_2024Q1": ("fall_pct", 2.23),
            "2022Q3_2024Q3": ("rise_pct", 1.42),
        }
        self.assertEqual(sorted(self.real["rounds"]), sorted(cases))
        counts = {"2015Q3_2016Q1": 2, "2016Q1_2016Q3": 2, "2017Q1_2020Q1": 7, "2017Q3_2020Q3": 7, "2017Q1_2024Q1": 15,
                  "2017Q3_2024Q3": 15, "2021Q3_2024Q3": 7, "2022Q1_2024Q1": 5, "2022Q3_2024Q3": 5}
        self.assertEqual({key: found["n"] for key, found in self.real["rounds"].items()}, counts)
        flips = self.real["rounds"]["2017Q3_2024Q3"]
        self.assertAlmostEqual(flips["low_pct"], -0.06, delta=TOLERANCE)
        self.assertAlmostEqual(flips["high_pct"], 0.11, delta=TOLERANCE)
        unstable = [key for key, found in self.real["rounds"].items() if not found["sign_stable"]]
        self.assertEqual(unstable, ["2017Q3_2024Q3"])
        for key, (direction, expected) in cases.items():
            self.assert_move(self.real["rounds"][key], direction, expected, key)

    def test_rounds_name_their_breaks(self) -> None:
        cases = {
            "2015Q3_2016Q1": [2016], "2016Q1_2016Q3": [2016], "2017Q3_2020Q3": [],
            "2017Q3_2024Q3": [2021], "2021Q3_2024Q3": [], "2017Q1_2020Q1": [],
            "2017Q1_2024Q1": [2021], "2022Q1_2024Q1": [], "2022Q3_2024Q3": [],
        }
        found = self.real["rounds"]
        self.assertEqual({key: found[key].get("crosses") for key in found}, cases)


class TypicalRaiseTest(unittest.TestCase):
    def test_typical_raise(self) -> None:
        raises = pay.typical_raise()
        self.assertAlmostEqual(raises["mean"]["rise_pct"], 5.01, delta=TOLERANCE)
        self.assertEqual(raises["mean"]["n"], 13)
        self.assertAlmostEqual(raises["mean"]["since_2017"]["rise_pct"], 2.99, delta=TOLERANCE)
        self.assertEqual(raises["mean"]["since_2017"]["n"], 5)
        self.assertAlmostEqual(raises["median"]["rise_pct"], 5.13, delta=TOLERANCE)
        self.assertAlmostEqual(raises["mean"]["lowest_pct"], -3.02, delta=TOLERANCE)
        self.assertAlmostEqual(raises["mean"]["highest_pct"], 17.00, delta=TOLERANCE)
        by_segment = {key: (round(found["rise_pct"], 2), found["n"])
                      for key, found in raises["mean"]["by_segment"].items()}
        for key, value, n in (("with_pooled_starts", 5.23, 15), ("since_2017_with_pooled_starts", 3.13, 6)):
            self.assertAlmostEqual(raises["mean"][key]["rise_pct"], value, delta=TOLERANCE, msg=key)
            self.assertEqual(raises["mean"][key]["n"], n, key)
        # median changes: 2.78, 5.13, 0, 5.07, 6.88, 2.51 since 2017; 2021 to 2022 (5.07) starts on a pooled year
        for key, value, n in (("since_2017", 2.78, 5), ("since_2017_with_pooled_starts", 3.93, 6)):
            self.assertAlmostEqual(raises["median"][key]["rise_pct"], value, delta=TOLERANCE, msg=key)
            self.assertEqual(raises["median"][key]["n"], n, key)
        self.assertEqual(by_segment, {
            "2004_2007": (8.03, 3), "2008_2012": (5.81, 4), "2013_2015": (7.43, 2),
            "2017_2020": (1.32, 3), "2021_2024": (3.27, 3),
        })


if __name__ == "__main__":
    unittest.main()
