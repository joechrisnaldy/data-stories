"""Tests for cpi.py: the Bank Indonesia cells, the two chains and the BIS check."""
import unittest

import pandas as pd

import cpi

FIRST_YEAR, LAST_YEAR = 2004, 2024
MTM_TOLERANCE = 0.02


def month(text: str) -> pd.Period:
    return pd.Period(text, freq="M")


class SekiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.seki = cpi.load_seki()
        cls.chain_a = cpi.chain(cls.seki, "mtm")

    def test_seki_rebasing_cells(self) -> None:
        cells = {"2003-12": 287.99, "2004-01": 110.45, "2008-06": 110.08, "2014-01": 110.99,
                 "2020-01": 104.330417, "2024-01": 105.19, "2026-11": 112.51}
        for when, level in cells.items():
            self.assertAlmostEqual(self.seki.loc[month(when), "index"], level, places=6, msg=when)
        self.assertAlmostEqual(self.seki.loc[month("2026-11"), "yoy"], 3.01, places=6)

    def test_seki_months_unbroken(self) -> None:
        expected = pd.period_range("2003-01", "2026-11", freq="M")
        self.assertEqual(len(self.seki), 287)
        self.assertEqual(list(self.seki.index), list(expected))

    def test_chain_a_reproduces_monthly_changes(self) -> None:
        computed = (self.chain_a / self.chain_a.shift(1) - 1).iloc[1:] * 100
        printed = self.seki["mtm"].iloc[1:]
        self.assertEqual(int((computed - printed).notna().sum()), 286)
        off = computed[(computed - printed).abs() > MTM_TOLERANCE]
        self.assertEqual(list(off.index), [month("2013-05")])

    def test_annual_levels(self) -> None:
        annual = cpi.annual(self.chain_a)
        scaled = annual / annual.loc[2010] * 100
        for year, level in {2004: 61.350, 2015: 133.112, 2017: 143.054, 2024: 173.968}.items():
            self.assertAlmostEqual(scaled.loc[year], level, delta=0.001, msg=year)


class DeflatorTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.deflators = cpi.deflators()

    def test_cumulative(self) -> None:
        for key, expected in {"seki_a": 183.57, "seki_b": 179.03, "bis": 181.51}.items():
            series = self.deflators[key]
            rise = (series.loc[LAST_YEAR] / series.loc[FIRST_YEAR] - 1) * 100
            self.assertAlmostEqual(rise, expected, delta=0.01, msg=key)

    def test_partial_year_excluded(self) -> None:
        self.assertEqual(sorted(self.deflators), ["bis", "seki_a", "seki_b"])
        for key, series in self.deflators.items():
            self.assertNotIn(2026, series.index, key)
            self.assertIn(2025, series.index, key)


class MonthlyTest(unittest.TestCase):
    def test_monthly_deflators(self) -> None:
        indexes = cpi.monthly_deflators()
        self.assertEqual(list(indexes), ["seki_a", "seki_b", "bis"])
        first, last = "2018-01", "2026-11"
        for key, rise in (("seki_a", 26.34), ("seki_b", 26.54), ("bis", 26.56)):
            self.assertAlmostEqual(100 * (indexes[key].loc[last] / indexes[key].loc[first] - 1), rise, delta=0.01)


if __name__ == "__main__":
    unittest.main()
