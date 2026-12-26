"""Tests for windows.py: which breaks a window crosses, and the change object."""
import unittest

import pandas as pd

import profile_data
import windows


class CrossesTest(unittest.TestCase):
    def test_crosses(self) -> None:
        self.assertEqual(windows.crosses(2017, 2020), [])
        self.assertEqual(windows.crosses(2017, 2024), [2021])
        self.assertEqual(windows.crosses(2004, 2024), [2008, 2013, 2016, 2021])
        self.assertEqual(windows.crosses(2015, 2017), [2016])
        self.assertEqual(windows.crosses(2021, 2024), [])
        self.assertEqual(windows.crosses(2017, 2021), [2021])
        self.assertEqual(windows.crosses(2015, 2016), [2016])
        self.assertEqual(windows.crosses(2016, 2020), [2016])
        series = pd.Series(100.0, index=range(2004, 2025))
        long = windows.change(series, 2004, 2024, "x")
        self.assertEqual(long["crosses"], [2008, 2013, 2016, 2021])
        self.assertEqual(windows.change(series, 2017, 2020, "x")["crosses"], [])


class ChangeTest(unittest.TestCase):
    def test_change_direction_key(self) -> None:
        down = windows.change(pd.Series({2017: 100.0, 2018: 90.0}), 2017, 2018, "x")
        self.assertEqual(down["fall_pct"], 10.0)
        self.assertNotIn("rise_pct", down)
        self.assertEqual(down["n"], 2)
        up = windows.change(pd.Series({2017: 90.0, 2018: 100.0}), 2017, 2018, "x")
        self.assertGreater(up["rise_pct"], 0)
        self.assertNotIn("fall_pct", up)
        self.assertEqual(up["n"], 2)
        self.assertAlmostEqual(up["rise_pct"], 100 / 9)

    def test_change_bookkeeping(self) -> None:
        series = pd.Series(100.0, index=range(2010, 2025))
        found = windows.change(series, 2021, 2023, "x")
        self.assertEqual((found["from"], found["to"], found["n"]), (2021, 2023, 3))
        self.assertTrue(found["starts_on_pooled_year"])
        self.assertFalse(windows.change(series, 2017, 2020, "x")["starts_on_pooled_year"])
        self.assertEqual(found["sample"], profile_data.sid(["x|2021", "x|2022", "x|2023"]))
        self.assertEqual(profile_data.sid(["b", "a"]), profile_data.sid(["a", "b"]))
        self.assertEqual(len(found["sample"]), 12)

    def test_missing_endpoint_raises(self) -> None:
        series = pd.Series({2010: 1.0, 2011: float("nan"), 2012: 2.0})
        for start, end in ((2010, 2011), (2011, 2012), (2010, 2013)):
            with self.assertRaises(KeyError):
                windows.change(series, start, end, "x")

    def test_within_segments(self) -> None:
        # +10% inside 2017 to 2020 and -20% inside 2021 to 2024; the doubling from 2020 to 2021 and 2016 are left out
        series = pd.Series({2015: 1.0, 2016: 50.0, 2017: 100.0, 2020: 110.0, 2021: 220.0, 2024: 176.0})
        found = windows.within_segments(series, "x")
        self.assertAlmostEqual(found["fall_pct"], 12.0)
        self.assertEqual(found["segments"], [[2017, 2020], [2021, 2024]])
        self.assertEqual((found["n"], found["sample"]),
                         (4, profile_data.sid(["x|2017", "x|2020", "x|2021", "x|2024"])))

    def test_within_segments_without_pooled_starts(self) -> None:
        series = pd.Series({2013: 1.0, 2014: 100.0, 2015: 110.0, 2021: 1.0, 2022: 100.0, 2024: 90.0})
        found = windows.within_segments(series, "x", pooled_starts=False)
        self.assertAlmostEqual(found["fall_pct"], 1.0)
        self.assertEqual(found["segments"], [[2014, 2015], [2022, 2024]])

    def test_pooled_years(self) -> None:
        series = pd.Series(100.0, index=range(2004, 2025))
        pooled = [start for start in range(2004, 2024)
                  if windows.change(series, start, 2024, "x")["starts_on_pooled_year"]]
        self.assertEqual(pooled, [2013, 2021])

    def test_direction(self) -> None:
        self.assertEqual(windows.direction(-2.0), {"fall_pct": 2.0})
        self.assertEqual(windows.direction(2.0, "rice"), {"rice_rise_pct": 2.0})
        self.assertEqual(windows.direction(-2.0, "rice"), {"rice_fall_pct": 2.0})


if __name__ == "__main__":
    unittest.main()
