"""Tests for build_analysis.py's group bounds. Run from the post folder: python3 -m unittest test_build"""
import unittest

import pandas as pd

from build_analysis import bounds


def grouped(temps_by_group: list) -> pd.DataFrame:
    return pd.DataFrame([{"group": g, "temp": t} for g, temps in enumerate(temps_by_group) for t in temps])


class BoundsTest(unittest.TestCase):
    def test_bounds_round_outward_and_split_the_groups(self):
        g = grouped([[1.0, 10.2333], [10.3667, 15.0], [20.0, 25.4967], [25.5133, 29.0]])
        self.assertEqual(bounds(g, 4), {"cold_bound": 10.3, "warm_bound": 25.5})

    def test_no_one_decimal_bound_between_close_groups_raises(self):
        g = grouped([[1.0, 12.25], [12.28, 15.0], [24.12, 30.0]])
        with self.assertRaises(ValueError):
            bounds(g, 3)


if __name__ == "__main__":
    unittest.main()
