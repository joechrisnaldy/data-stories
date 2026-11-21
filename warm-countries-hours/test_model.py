"""Tests for model.py: the four-part split and the slope. Run from the post folder: python3 -m unittest test_model"""
import math
import unittest

from model import Parts, gap_split, ols_slope, parts

A = parts(gdp_pc=10000.0, young_pct=40.0, emp_ratio=60.0, weekly_hours=45.0, weeks=52)
B = parts(gdp_pc=50000.0, young_pct=15.0, emp_ratio=58.0, weekly_hours=36.0, weeks=52)


class PartsTest(unittest.TestCase):
    def test_the_four_parts_multiply_back_to_gdp_per_person(self):
        for p in (A, B):
            self.assertAlmostEqual(p.working_age_share * p.employed_share * p.annual_hours * p.gdp_per_hour, p.gdp_pc)

    def test_shares_are_fractions(self):
        self.assertAlmostEqual(A.working_age_share, 0.6)
        self.assertAlmostEqual(A.employed_share, 0.6)

    def test_bad_inputs_are_refused(self):
        with self.assertRaises(ValueError):
            parts(gdp_pc=1.0, young_pct=100.0, emp_ratio=50.0, weekly_hours=40.0, weeks=52)
        with self.assertRaises(ValueError):
            parts(gdp_pc=1.0, young_pct=20.0, emp_ratio=0.0, weekly_hours=40.0, weeks=52)


class GapTest(unittest.TestCase):
    def test_the_log_gaps_add_up_to_the_income_gap(self):
        g = gap_split([A], [B])
        total = g["working_age_share"] + g["employed_share"] + g["annual_hours"] + g["gdp_per_hour"]
        self.assertAlmostEqual(total, g["gdp_pc"])
        self.assertAlmostEqual(g["gdp_pc"], math.log(10000) - math.log(50000))

    def test_the_weeks_factor_cancels_in_the_gaps(self):
        a2 = parts(gdp_pc=10000.0, young_pct=40.0, emp_ratio=60.0, weekly_hours=45.0, weeks=48)
        b2 = parts(gdp_pc=50000.0, young_pct=15.0, emp_ratio=58.0, weekly_hours=36.0, weeks=48)
        g1, g2 = gap_split([A], [B]), gap_split([a2], [b2])
        for k in g1:
            self.assertAlmostEqual(g1[k], g2[k])

    def test_group_averages_are_means_of_logs(self):
        g = gap_split([A, B], [B])
        self.assertAlmostEqual(g["gdp_pc"], (math.log(10000) + math.log(50000)) / 2 - math.log(50000))
        total = g["working_age_share"] + g["employed_share"] + g["annual_hours"] + g["gdp_per_hour"]
        self.assertAlmostEqual(total, g["gdp_pc"])


class SlopeTest(unittest.TestCase):
    def test_slope_of_an_exact_line(self):
        s = ols_slope([0, 1, 2, 3, 4], [1, 3, 5, 7, 9])
        self.assertAlmostEqual(s.slope, 2)
        self.assertAlmostEqual(s.low, 2)
        self.assertAlmostEqual(s.high, 2)

    def test_interval_brackets_the_slope(self):
        s = ols_slope([0, 1, 2, 3, 4, 5], [1, 2.5, 2.9, 4.2, 5.1, 5.8])
        self.assertLess(s.low, s.slope)
        self.assertLess(s.slope, s.high)
        self.assertEqual(s.n, 6)


if __name__ == "__main__":
    unittest.main()
