"""Tests for energy.py: the petrol line, the 1,300 VA tariff, litres and kWh a month's pay buys, no PLN tariff."""
import unittest
from collections.abc import Iterator
from unittest import mock

import energy
import pay
import profile_data

TOLERANCE = 0.01
TARIFF_CLEARANCE = 0.005
YEARS = range(2015, 2025)
WINDOW_KEYS = ["2015_2024", "2015_2017", "2017_2020", "2017_2024", "2021_2024"]
LATER_KEYS = WINDOW_KEYS[2:]
READ_BACK_ROOM = 3.0  # rupiah: the published figures must leave a hidden yearly tariff at least this uncertain


def _numbers(value: object) -> Iterator[float]:
    """Every number anywhere inside a nested result."""
    if isinstance(value, dict):
        for item in value.values():
            yield from _numbers(item)
    elif isinstance(value, (list, tuple)):
        for item in value:
            yield from _numbers(item)
    elif isinstance(value, (int, float)) and not isinstance(value, bool):
        yield float(value)


def _tariff_file() -> list[dict]:
    return profile_data.rows("tariff_1300va")


def hidden_tariffs() -> list[float]:
    """Every tariff only PLN documents, by month and quarter, and the yearly means they make. Computed, never typed."""
    columns = ("tariff_numeric", "month1_numeric", "month2_numeric", "month3_numeric")
    rows = [row for row in _tariff_file() if row["printable"] == "no"]
    cells = [float(row[column]) for row in rows for column in columns if row[column]]
    years = sorted({row["quarter"][:4] for row in rows})
    means = [sum(float(row["tariff_numeric"]) for row in rows if row["quarter"].startswith(year)) / 4 for year in years]
    if (len(cells), years) != (8 + 5 * 3, ["2015", "2016"]):
        raise AssertionError("the PLN-only rows changed: recheck what may be published")
    return [*cells, *means]


class PetrolTest(unittest.TestCase):
    def test_main_fuel(self) -> None:
        expected = {year: "premium_ron88" if year < 2017 else "pertalite_ron90" for year in YEARS}
        self.assertEqual({year: energy.main_fuel(year) for year in YEARS}, expected)

    def test_petrol_prices(self) -> None:
        expected = [7199.18, 6578.14, 7453.56, 7749.86, 7651.64, 7650.00, 7650.00, 8422.60, 10000, 10000]
        for year, price in zip(YEARS, expected, strict=True):
            self.assertAlmostEqual(energy.petrol_price(year), price, delta=TOLERANCE, msg=str(year))
        self.assertAlmostEqual(energy.petrol_price(2017, late_2017=False), 7463.70, delta=TOLERANCE)

    def test_heesi_2016_agrees(self) -> None:
        heesi = 6579.2
        self.assertLess(abs(energy.petrol_price(2016) / heesi - 1), 0.001)


class TariffTest(unittest.TestCase):
    def test_tariff(self) -> None:
        *_, mean_2015, mean_2016 = hidden_tariffs()
        expected = {
            2015: (mean_2015, False), 2016: (mean_2016, False), 2017: (1467.28, True),
            2020: (1461.635, True), 2024: (1444.70, True),
        }
        for year, (value, printable) in expected.items():
            found, shown = energy.tariff(year)
            self.assertAlmostEqual(found, value, delta=TOLERANCE, msg=str(year))
            self.assertIs(shown, printable, msg=str(year))

    def test_computed_quarter_is_checked(self) -> None:
        rows = [
            {**row, "month3_numeric": "1600.00"} if row["quarter"] == "2015Q4" else row for row in _tariff_file()
        ]
        with mock.patch.object(profile_data, "rows", return_value=rows):
            with self.assertRaisesRegex(ValueError, "2015Q4") as raised:
                energy.tariff(2015)
        self.assertNotRegex(str(raised.exception), r"1[34]\d\d")

    def test_quarters_are_checked(self) -> None:
        rows = [row for row in _tariff_file() if row["quarter"] != "2018Q2"]
        with mock.patch.object(profile_data, "rows", return_value=rows):
            with self.assertRaisesRegex(ValueError, "3 quarters"):
                energy.tariff(2018)
        mixed = [{**row, "printable": "no"} if row["quarter"] == "2018Q2" else row for row in _tariff_file()]
        with mock.patch.object(profile_data, "rows", return_value=mixed):
            self.assertIs(energy.tariff(2018)[1], False)


class EnergyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.energy = energy.energy()

    def rows(self, block: str) -> dict[int, dict]:
        return {row["year"]: row for row in self.energy[block]["series"]}

    def assert_move(self, result: dict, direction: str, expected: float, msg: str = "") -> None:
        other = "fall_pct" if direction == "rise_pct" else "rise_pct"
        self.assertNotIn(other, result, msg)
        self.assertAlmostEqual(result[direction], expected, delta=TOLERANCE, msg=msg)

    def test_litres(self) -> None:
        rows = self.rows("petrol")
        self.assertEqual(sorted(rows), list(YEARS))
        expected = [252.5, 323.1, 326.5, 318.2, 338.4, 334.8, 328.3, 319.4, 277.8, 286.1]
        for year, litres in zip(YEARS, expected, strict=True):
            self.assertAlmostEqual(rows[year]["litres_mean"], litres, delta=0.06, msg=str(year))
            self.assertEqual(rows[year]["price"], energy.petrol_price(year), msg=str(year))
        for year, litres in ((2015, 173.54), (2017, 248.33), (2024, 230.25)):
            self.assertAlmostEqual(rows[year]["litres_median"], litres, delta=TOLERANCE, msg=str(year))
        self.assertEqual(rows[2016]["fuel"], "premium_ron88")
        self.assertEqual(rows[2017]["fuel"], "pertalite_ron90")
        self.assertAlmostEqual(rows[2022]["price"], 8422.60, delta=TOLERANCE)

    def test_litres_windows(self) -> None:
        petrol = self.energy["petrol"]
        self.assertEqual(list(petrol["windows"]), WINDOW_KEYS)
        self.assertEqual(list(petrol["windows_median"]), WINDOW_KEYS)
        mean = [("rise_pct", 13.30), ("rise_pct", 29.30), ("rise_pct", 2.55), ("fall_pct", 12.37), ("fall_pct", 12.85)]
        median = [("rise_pct", 32.68), ("rise_pct", 43.10), ("rise_pct", 5.28), ("fall_pct", 7.28), ("fall_pct", 11.93)]
        for name, expected in (("windows", mean), ("windows_median", median)):
            for key, (direction, value) in zip(WINDOW_KEYS, expected, strict=True):
                self.assert_move(petrol[name][key], direction, value, f"{name} {key}")
        for name in ("windows", "windows_median"):
            switch = {key: window["crosses_fuel_switch"] for key, window in petrol[name].items()}
            self.assertEqual(switch, {"2015_2024": True, "2015_2017": True, **dict.fromkeys(LATER_KEYS, False)}, name)
        self.assert_move(petrol["within_segments"], "fall_pct", 10.63, "within")
        self.assert_move(petrol["within_segments_median"], "fall_pct", 7.28, "within median")
        self.assert_move(petrol["within_segments_without_pooled_starts"], "fall_pct", 8.13, "cleaner")
        self.assertEqual(petrol["windows_median"]["2017_2020"]["heaped_ends"], [2020])
        self.assertEqual(list(petrol["windows_early_2017"]), ["2017_2024"])
        self.assert_move(petrol["windows_early_2017"]["2017_2024"], "fall_pct", 12.25)

    def assert_fields(self, window: dict, key: str, unit: str, crosses: list[int], n: int, label: str) -> None:
        start, end = (int(year) for year in key.split("_"))
        ids = [f"{unit}|{year}" for year in range(start, end + 1)]
        self.assertEqual((window["from"], window["to"]), (start, end), label)
        self.assertEqual(window["crosses"], crosses, label)
        self.assertEqual(window["n"], n, label)
        self.assertEqual(window["sample"], profile_data.sid(ids), label)
        self.assertIs(window["starts_on_pooled_year"], start == 2021, label)

    def test_window_fields(self) -> None:
        crosses = {"2015_2024": [2016, 2021], "2015_2017": [2016], "2017_2020": [], "2017_2024": [2021],
                   "2021_2024": []}
        counts = {"2015_2024": 10, "2015_2017": 3, "2017_2020": 4, "2017_2024": 8, "2021_2024": 4}
        for block, unit in (("petrol", "petrol_litres"), ("electricity", "kwh")):
            for name, stat in (("windows", "mean"), ("windows_median", "median")):
                for key, window in self.energy[block][name].items():
                    label = f"{block} {name} {key}"
                    self.assert_fields(window, key, f"{unit}_{stat}", crosses[key], counts[key], label)
        early = self.energy["petrol"]["windows_early_2017"]["2017_2024"]
        self.assert_fields(early, "2017_2024", "petrol_litres_mean", [2021], 8, "petrol windows_early_2017")

    def test_switch(self) -> None:
        petrol = self.energy["petrol"]
        self.assertEqual(petrol["fuel_switch_year"], 2017)
        self.assertEqual(petrol["national_price_from"], 2022)
        self.assertNotIn("main_fuel_share_pct", petrol)

    def test_kwh(self) -> None:
        rows = self.rows("electricity")
        self.assertEqual(sorted(rows), list(YEARS))
        mean = {2015: 1330, 2016: 1510, 2017: 1659, 2020: 1752, 2021: 1738, 2024: 1981}
        median = {2015: None, 2016: None, 2017: 1261, 2020: 1368, 2021: 1384, 2024: 1594}
        for year, value in mean.items():
            self.assertEqual(rows[year]["kwh_mean"], value, msg=str(year))
            self.assertEqual(rows[year]["kwh_median"], median[year], msg=str(year))
        for row in rows.values():
            self.assertIsInstance(row["kwh_mean"], int)
            self.assertIsInstance(row["kwh_median"], type(None) if row["year"] < 2017 else int)

    def test_kwh_windows(self) -> None:
        electricity = self.energy["electricity"]
        self.assertEqual(list(electricity["windows"]), WINDOW_KEYS)
        self.assertEqual(list(electricity["windows_median"]), LATER_KEYS)
        self.assert_move(electricity["within_segments"], "rise_pct", 20.37, "within")
        self.assert_move(electricity["within_segments_median"], "rise_pct", 24.88, "within median")
        self.assert_move(electricity["within_segments_without_pooled_starts"], "rise_pct", 12.38, "cleaner")
        self.assertIn("rounded to the nearest ten", electricity["rounding"])
        mean = {"2015_2024": 49.0, "2015_2017": 25.0, "2017_2020": 5.66, "2017_2024": 19.41, "2021_2024": 13.93}
        median = {"2017_2020": 8.47, "2017_2024": 26.34, "2021_2024": 15.13}
        for name, expected in (("windows", mean), ("windows_median", median)):
            for key, value in expected.items():
                self.assert_move(electricity[name][key], "rise_pct", value, f"{name} {key}")

    def test_no_pln_tariff_emitted(self) -> None:
        rows = self.rows("electricity")
        self.assertIsNone(rows[2015]["tariff"])
        self.assertIsNone(rows[2016]["tariff"])
        shown = [1467.28, 1467.28, 1467.28, 1461.635, 1444.70, 1444.70, 1444.70, 1444.70]
        for year, value in zip(range(2017, 2025), shown, strict=True):
            self.assertAlmostEqual(rows[year]["tariff"], value, delta=TOLERANCE, msg=str(year))
        leaks = [
            (number, value) for number in _numbers(self.energy) for value in hidden_tariffs()
            if abs(number - value) <= TARIFF_CLEARANCE
        ]
        self.assertEqual(leaks, [])

    def test_hidden_tariffs_cannot_be_read_back(self) -> None:
        """Intersect every range the published kWh and changes leave for the 2015 and 2016 tariffs. A reader's best
        guess can still land near a yearly mean by luck; it cannot be known to, and that mean is no published tariff."""
        electricity, wages = self.energy["electricity"], pay.load_pay("mean")
        rows = self.rows("electricity")
        ranges = {year: [(wages[year] / (rows[year]["kwh_mean"] + 5), wages[year] / (rows[year]["kwh_mean"] - 5))]
                  for year in (2015, 2016)}
        for key in ("2015_2024", "2015_2017"):
            end = int(key[-4:])
            bought = wages[end] / rows[end]["tariff"]
            rise = electricity["windows"][key]["rise_pct"]
            ranges[2015].append(tuple(wages[2015] / bought * (1 + (rise + step) / 100) for step in (-0.5, 0.5)))
        for year, hidden in zip((2015, 2016), hidden_tariffs()[-2:], strict=True):
            low, high = max(low for low, _ in ranges[year]), min(high for _, high in ranges[year])
            self.assertTrue(low <= hidden <= high, year)
            self.assertGreater((high - low) / 2, READ_BACK_ROOM, year)

    def test_heesi_check(self) -> None:
        rows = {row["year"]: row for row in self.energy["heesi_check"]["series"]}
        gains = {"2015_2024": 13.13, "2017_2024": 6.67, "2021_2024": 0.19}
        self.assertEqual(list(self.energy["heesi_check"]["windows"]), list(gains))
        for key, value in gains.items():
            self.assert_move(self.energy["heesi_check"]["windows"][key], "rise_pct", value, key)
        for year, row in rows.items():
            self.assertAlmostEqual(row["petrol_price"], energy.petrol_price(year), msg=str(year))
            self.assertAlmostEqual(row["kwh_mean"], pay.load_pay("mean")[year] / row["heesi_household_per_kwh"])
        self.assertEqual(sorted(rows), list(YEARS))
        expected = {2016: (6579.25, 843.49, 6578.14), 2024: (9999.99, 1164.09, 10000.0)}
        for year, (gasoline, electricity, price) in expected.items():
            self.assertAlmostEqual(rows[year]["heesi_gasoline_per_litre"], gasoline, delta=TOLERANCE)
            self.assertAlmostEqual(rows[year]["heesi_household_per_kwh"], electricity, delta=TOLERANCE)
            self.assertAlmostEqual(rows[year]["petrol_price"], price, delta=TOLERANCE)

    def test_dropped(self) -> None:
        dropped = self.energy["dropped"]
        self.assertEqual(dropped["petrol_rows"]["confirmation"], {"n": 10, "reason": energy.CONFIRMATION_REASON})
        self.assertEqual(dropped["petrol_rows"]["other_area"], {"n": 7, "reason": energy.OTHER_AREA_REASON})
        self.assertEqual(dropped["petrol_rows"]["not_yet_leading"], {"n": 8, "reason": energy.NOT_LEADING_REASON})
        self.assertEqual(dropped["years"], {"years": [2025, 2026], "reason": energy.YEARS_REASON})


if __name__ == "__main__":
    unittest.main()
