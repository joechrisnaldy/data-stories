"""Tests for rice.py: thin PIHPS days, kilograms a month's pay buys, CPI comparison and no splice."""
import unittest

import pandas as pd

import rice

TOLERANCE = 0.01


def _rows(day_provinces: dict[str, tuple[str, int]]) -> list[dict]:
    """PIHPS-shaped rows: each day is (national cell, number of the 34 provinces holding a price)."""
    national = {"name": "Semua Provinsi", "level": 0}
    provinces = [{"name": f"P{i}", "level": 1} for i in range(34)]
    for day, (cell, count) in day_provinces.items():
        national = {**national, day: cell}
        provinces = [{**row, day: "11,000" if i < count else "-"} for i, row in enumerate(provinces)]
    return [national, *provinces]


class DaysTest(unittest.TestCase):
    def test_thin_days_dropped(self) -> None:
        rows = _rows({"02/01/2018": ("11,050", 30), "03/01/2018": ("12,000", 29), "04/01/2018": ("-", 30)})
        values, dropped, unpriced = rice.split_days(rows)
        self.assertEqual({day.strftime("%d/%m/%Y"): price for day, price in values.items()}, {"02/01/2018": 11050.0})
        self.assertEqual([(d["date"], d["provinces"]) for d in dropped], [("03/01/2018", 29), ("04/01/2018", 30)])
        self.assertEqual([d["reason"] for d in dropped], [rice.THIN_REASON, rice.NO_NATIONAL_REASON])
        self.assertEqual(unpriced, [])

    def test_incomplete_month(self) -> None:
        for day in ("2020-12-30", "2020-12-31", "2023-04-28"):
            self.assertIsNone(rice.incomplete_month(pd.Timestamp(day)), day)
        for day in ("2026-12-10", "2026-12-23"):
            self.assertEqual(str(rice.incomplete_month(pd.Timestamp(day))), "2026-12", day)


class RiceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.rice = rice.rice()

    def assert_move(self, result: dict, direction: str, expected: float, msg: str) -> None:
        other = "fall_pct" if direction == "rise_pct" else "rise_pct"
        self.assertNotIn(other, result, msg)
        self.assertAlmostEqual(result[direction], expected, delta=TOLERANCE, msg=msg)

    def assert_kg(self, source: str, expected: dict[int, float]) -> None:
        rows = {row["year"]: row for row in self.rice[source]["series"]}
        for year, kilograms in expected.items():
            self.assertAlmostEqual(rows[year]["kg_mean"], kilograms, delta=TOLERANCE, msg=f"{source} {year}")

    def test_dropped_counts(self) -> None:
        by_year = self.rice["dropped"]["pihps"]["by_year"]
        expected = [12, 12, 18, 9, 8, 12, 3, 2, 2]
        self.assertEqual(by_year, {str(year): n for year, n in zip(range(2018, 2027), expected)})
        self.assertEqual(len(self.rice["dropped"]["pihps"]["days"]), sum(expected))
        self.assertEqual(self.rice["dropped"]["fao"]["months"], 46)
        self.assertEqual(self.rice["dropped"]["pihps"]["incomplete_month"]["month"], "2026-12")
        self.assertEqual(self.rice["dropped"]["pihps"]["partial_years"]["years"], [2026])
        self.assertEqual(len(self.rice["dropped"]["pihps"]["unpriced"]["days"]), 21)

    def test_pihps_kg(self) -> None:
        self.assert_kg("pihps", {2018: 209.04, 2022: 225.39, 2024: 186.29})
        windows = self.rice["pihps"]["windows"]
        self.assert_move(windows["2018_2024"], "fall_pct", 10.88, "2018_2024")
        self.assert_move(windows["2021_2024"], "fall_pct", 13.04, "2021_2024")
        self.assert_move(self.rice["pihps"]["windows_median"]["2018_2024"], "fall_pct", 7.05, "median")
        self.assertEqual(self.rice["pihps"]["peak_year"], 2022)
        self.assert_move(self.rice["pihps"]["within_segments"], "fall_pct", 10.03, "within")
        self.assert_move(self.rice["pihps"]["within_segments_median"], "fall_pct", 7.99, "within median")
        self.assert_move(self.rice["pihps"]["within_segments_without_pooled_starts"], "fall_pct", 14.50, "cleaner")
        self.assertEqual(self.rice["pihps"]["windows_median"]["2021_2024"]["heaped_ends"], [2021])
        self.assertAlmostEqual(self.rice["pihps"]["series"][0]["kg_median"], 161.28, delta=TOLERANCE)

    def test_fao_kg(self) -> None:
        self.assert_kg("fao", {2008: 178.57, 2022: 188.47})
        self.assertAlmostEqual(self.rice["fao"]["series"][0]["kg_median"], 126.35, delta=TOLERANCE)
        self.assertAlmostEqual(self.rice["fao_over_pihps_pct"], 19.54, delta=TOLERANCE)
        windows = self.rice["fao"]["windows"]
        self.assert_move(windows["2008_2022"], "rise_pct", 5.54, "2008_2022")
        self.assert_move(windows["2008_2012"], "fall_pct", 23.90, "2008_2012")
        self.assert_move(windows["2017_2020"], "fall_pct", 1.73, "2017_2020")
        self.assert_move(windows["2008_2015"], "fall_pct", 20.24, "2008_2015")
        self.assert_move(windows["2015_2017"], "rise_pct", 29.21, "2015_2017")
        self.assert_move(windows["2017_2022"], "rise_pct", 2.41, "2017_2022")
        self.assertEqual(self.rice["fao"]["peak_year"], 2009)
        self.assert_move(self.rice["fao"]["within_segments"], "fall_pct", 22.69, "within")
        self.assert_move(self.rice["fao"]["within_segments_median"], "fall_pct", 23.39, "within median")
        self.assert_move(self.rice["fao"]["within_segments_without_pooled_starts"], "fall_pct", 28.35, "cleaner")

    def test_windows_name_their_breaks(self) -> None:
        expected = {
            "pihps": {"2018_2024": [2021], "2018_2020": [], "2021_2024": [], "2022_2024": []},
            "fao": {
                "2008_2022": [2013, 2016, 2021], "2008_2012": [], "2013_2015": [],
                "2008_2015": [2013], "2015_2017": [2016], "2017_2022": [2021],
                "2017_2020": [], "2018_2022": [2021],
            },
        }
        for source, breaks in expected.items():
            for windows_key in ("windows", "windows_median"):
                found = {key: window.get("crosses") for key, window in self.rice[source][windows_key].items()}
                self.assertEqual(found, breaks, f"{source} {windows_key}")

    def test_months_emitted(self) -> None:
        fao = {row["year"]: row for row in self.rice["fao"]["series"]}
        self.assertEqual(fao[2008]["months"], 11)
        self.assertEqual([row["months"] for row in self.rice["pihps"]["series"] if row["months"] != 12], [])
        self.assertEqual([row["year"] for row in self.rice["pihps"]["series"]], list(range(2018, 2026)))
        for source in ("pihps", "fao"):
            for row in self.rice[source]["series"]:
                if row["year"] in (2025, 2026):
                    self.assertNotIn("kg_mean", row, source)

    def test_against_cpi(self) -> None:
        against = self.rice["against_cpi"]
        for key, expected in {
            "rice_rise_pct": 38.00, "cpi_rise_pct": 26.34, "cpi_low_pct": 26.34, "cpi_high_pct": 26.56,
        }.items():
            self.assertAlmostEqual(against[key], expected, delta=TOLERANCE, msg=key)
        for key, rice_rise, cpi_rise, n in (("against_cpi_to_2022", 4.60, 15.06, 60),
                                            ("against_cpi_since_2022", 31.94, 9.80, 48)):
            self.assertAlmostEqual(self.rice[key]["rice_rise_pct"], rice_rise, delta=TOLERANCE, msg=key)
            self.assertAlmostEqual(self.rice[key]["cpi_rise_pct"], cpi_rise, delta=TOLERANCE, msg=key)
            self.assertEqual(self.rice[key]["n"], n, key)
        ranges = {"against_cpi_to_2022": (14.95, 15.06), "against_cpi_since_2022": (9.80, 10.08)}
        for key, (low, high) in ranges.items():
            self.assertAlmostEqual(self.rice[key]["cpi_low_pct"], low, delta=TOLERANCE, msg=key)
            self.assertAlmostEqual(self.rice[key]["cpi_high_pct"], high, delta=TOLERANCE, msg=key)
        since = self.rice["since_last_pay_year"]
        self.assertEqual((since["year"], since["to"], since["n"]), (2024, "2026-11", 13))
        self.assertAlmostEqual(since["rice_rise_pct"], 7.47, delta=TOLERANCE)
        for key in ("cpi_rise_pct", "cpi_low_pct", "cpi_high_pct"):
            self.assertAlmostEqual(since[key], 6.04, delta=TOLERANCE, msg=key)
        year_to_date = self.rice["year_to_date"]
        self.assertAlmostEqual(year_to_date["rice_rise_pct"], 3.49, delta=TOLERANCE)
        self.assertAlmostEqual(year_to_date["cpi_rise_pct"], 3.29, delta=TOLERANCE)
        self.assertEqual((against["n"], year_to_date["n"]), (107, 22))

    def test_monthly_report_check(self) -> None:
        # the monthly report's 2018 mean is 11,766.67 rupiah against 11,796.30 from the daily file
        check = self.rice["monthly_report_check"]
        self.assertEqual((check["year"], check["n"]), (2018, 8))
        self.assertAlmostEqual(check["largest_gap_pct"], 0.25, delta=TOLERANCE)

    def test_no_splice(self) -> None:
        fao = {row["year"]: row["price"] for row in self.rice["fao"]["series"]}
        shared = [row for row in self.rice["pihps"]["series"] if row["year"] in fao]
        self.assertEqual(len(shared), 5)
        for row in shared:
            self.assertNotAlmostEqual(row["price"], fao[row["year"]], msg=row["year"])
        self.assertEqual(
            sorted(self.rice),
            ["against_cpi", "against_cpi_since_2022", "against_cpi_to_2022", "dropped", "fao", "fao_over_pihps_pct",
             "monthly_report_check", "pihps", "since_last_pay_year", "year_to_date"],
        )


if __name__ == "__main__":
    unittest.main()
