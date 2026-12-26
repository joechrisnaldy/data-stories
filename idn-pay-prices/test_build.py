"""Tests for build_analysis.py: the sections of results.json, the scenarios and no PLN tariff."""
import json
import os
import tempfile
import unittest
from collections.abc import Iterator
from unittest import mock

import build_analysis
import energy
import pay
import profile_data
import rice
import test_energy

TOLERANCE = 0.01
SECTIONS = [
    "cpi", "energy", "later_pay", "proposal", "raises", "real_pay", "rice", "scenario_litres", "scenario_year",
    "scenarios", "span", "world_bank", "years",
]
SCENARIO_KEYS = ["pertalite_full", "pertalite_2027_average", "rice_low", "rice_high"]
CPI_WINDOWS = {
    "2004_2024": {"seki_a": 183.57, "seki_b": 179.03, "bis": 181.51},
    "2017_2024": {"seki_a": 21.61, "seki_b": 21.80, "bis": 21.82},
    "2021_2024": {"seki_a": 10.39, "seki_b": 10.67, "bis": 10.56},
}


def _build() -> bytes:
    with tempfile.TemporaryDirectory() as folder:
        target = os.path.join(folder, "results.json")
        build_analysis.main(target)
        with open(target, "rb") as handle:
            return handle.read()


def _changes(value: object, trail: str) -> Iterator[tuple[str, dict]]:
    """Every dict that states a rise or a fall, with where it sits."""
    if isinstance(value, dict):
        if "rise_pct" in value or "fall_pct" in value:
            yield trail, value
        for key, item in value.items():
            yield from _changes(item, f"{trail}.{key}")
    elif isinstance(value, list):
        for position, item in enumerate(value):
            yield from _changes(item, f"{trail}.{position}")


def _as_json(value: object) -> object:
    return json.loads(json.dumps(value))


class BuildTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.results = json.loads(_build())

    def assert_move(self, result: dict, direction: str, expected: float, msg: str) -> None:
        other = "fall_pct" if direction == "rise_pct" else "rise_pct"
        self.assertNotIn(other, result, msg)
        self.assertAlmostEqual(result[direction], expected, delta=TOLERANCE, msg=msg)

    def assert_basis(self, result: dict, ids: list[str], msg: str) -> None:
        self.assertEqual(result["n"], len(ids), msg)
        self.assertEqual(result["sample"], profile_data.sid(ids), msg)

    def test_sections(self) -> None:
        self.assertEqual(sorted(self.results), SECTIONS)
        for name in ("real_pay", "raises", "rice", "energy"):
            found = list(_changes(self.results[name], name))
            self.assertGreater(len(found), 0, name)
            for trail, result in found:
                self.assertIn("n", result, trail)
                self.assertIn("sample", result, trail)
                self.assertFalse("rise_pct" in result and "fall_pct" in result, trail)

    def test_module_sections_are_passed_through(self) -> None:
        self.assertEqual(self.results["real_pay"], _as_json(pay.real_pay()))
        self.assertEqual(self.results["raises"], _as_json(pay.typical_raise()))
        self.assertEqual(self.results["rice"], _as_json(rice.rice()))
        self.assertEqual(self.results["energy"], _as_json(energy.energy()))

    def test_cpi_windows(self) -> None:
        found = self.results["cpi"]["windows"]
        self.assertEqual(sorted(found), sorted(CPI_WINDOWS))
        for key, expected in CPI_WINDOWS.items():
            start, end = (int(year) for year in key.split("_"))
            self.assertEqual(sorted(found[key]), ["bis", "seki_a", "seki_b"], key)
            for deflator, value in expected.items():
                window, label = found[key][deflator], f"{key} {deflator}"
                self.assert_move(window, "rise_pct", value, label)
                self.assertEqual((window["from"], window["to"]), (start, end), label)
                self.assertNotIn("crosses", window, label)
                self.assertNotIn("starts_on_pooled_year", window, label)
                self.assert_basis(window, [f"cpi_{deflator}|{year}" for year in range(start, end + 1)], label)

    def test_cpi_latest_and_rebasings(self) -> None:
        cpi_section = self.results["cpi"]
        self.assertEqual(sorted(cpi_section), ["after_last_pay_year", "latest", "rebasings", "windows"])
        latest = cpi_section["latest"]
        self.assertEqual(latest["month"], "2026-11")
        self.assertAlmostEqual(latest["yoy_pct"], 3.01, delta=TOLERANCE)
        self.assert_basis(latest, ["cpi_month|2026-11"], "latest")
        self.assertEqual(cpi_section["rebasings"], ["2004-01", "2008-06", "2014-01", "2020-01", "2024-01"])

    def test_scenarios(self) -> None:
        found = self.results["scenarios"]
        self.assertEqual([item["key"] for item in found], SCENARIO_KEYS)
        flat = [16.67, 14.89, 13.04, 16.67]
        raised = [12.49, 10.63, 8.69, 12.49]
        for item, without, with_raise in zip(found, flat, raised, strict=True):
            self.assert_move(item["flat_pay"], "fall_pct", without, item["key"])
            self.assert_move(item["with_typical_raise"], "fall_pct", with_raise, item["key"])
        for key, values in (("with_raise_since_2017", [14.17, 12.35, 10.44, 14.17]),
                            ("with_typical_median_raise", [12.40, 10.53, 8.59, 12.40])):
            for item, value in zip(found, values, strict=True):
                self.assert_move(item[key], "fall_pct", value, f"{item['key']} {key}")
        for item, price_rise in zip(found, [20.0, 17.5, 15.0, 20.0], strict=True):
            self.assertEqual(item["price_rise_pct"], price_rise, msg=item["key"])

    def test_scenario_names(self) -> None:
        indef, bank = "Andry Satrio Nugroho, Indef GTI", "World Bank"
        found = self.results["scenarios"]
        self.assertEqual([item["maker"] for item in found], [
            indef, "our average of Andry Satrio Nugroho's two steps", bank, bank,
        ])
        self.assertEqual([item["label"] for item in found], [
            "Pertalite after both proposed steps",
            "Pertalite, 2027 average",
            "Rice, low end of the what-if",
            "Rice, high end of the what-if",
        ])
        self.assertEqual([item["price_to"] for item in found], [12000, 11750, None, None])
        self.assertEqual(self.results["scenario_year"], 2027)
        for item in found:
            self.assertEqual(list(item["flat_pay"]), ["fall_pct"], item["key"])  # arithmetic, not a sample: no n
            self.assertEqual(list(item["with_typical_raise"]), ["fall_pct"], item["key"])

    def test_years_of_raises(self) -> None:
        # log(1.20) / log(1.0500695) and so on, worked out apart from the build
        for item, years in zip(self.results["scenarios"], [3.73, 3.30, 2.86, 3.73], strict=True):
            self.assertAlmostEqual(item["years_of_typical_raises"], years, delta=TOLERANCE, msg=item["key"])

    def test_prices_after_the_last_pay_year(self) -> None:
        after = self.results["cpi"]["after_last_pay_year"]
        self.assertEqual((after["from"], after["to"]), (2024, 2025))
        for key in ("rise_pct", "low_pct", "high_pct"):
            self.assertAlmostEqual(after[key], 1.91, delta=TOLERANCE, msg=key)

    def test_proposal(self) -> None:
        self.assertEqual(self.results["proposal"], {
            "price_now": 10000, "step1_rise": 1000, "step1_month": 1, "price_after_step1": 11000,
            "step2_rise": 1000, "step2_month": 4, "price_after_both": 12000, "total_rise": 2000,
            "average_price": 11750,
        })

    def test_scenario_litres(self) -> None:
        litres = self.results["scenario_litres"]
        self.assertEqual(litres["pay_year"], 2024)
        self.assertEqual((litres["price_now"], litres["price_proposal_end"]), (10000, 12000))
        self.assertAlmostEqual(litres["litres_at_now"], 286.1, delta=0.05)
        self.assertAlmostEqual(litres["litres_at_proposal_end"], 238.4, delta=0.05)
        self.assertAlmostEqual(litres["median_litres_at_now"], 230.3, delta=0.05)
        self.assertAlmostEqual(litres["median_litres_at_proposal_end"], 191.9, delta=0.05)

    def test_later_pay(self) -> None:
        later = self.results["later_pay"]
        self.assertEqual(sorted(later), ["august", "february"])
        # 1.0194 x 1.027 and 3.29 / 3.04, worked out by hand
        for key, rise, prices, ahead in (("august", 4.69, 5.57, False), ("february", 8.22, 4.66, True)):
            self.assertEqual((later[key]["from"], later[key]["to"]), (2024, 2026))
            self.assertAlmostEqual(later[key]["pay_rise_pct"], rise, delta=TOLERANCE, msg=key)
            for name in ("cpi_rise_pct", "cpi_low_pct", "cpi_high_pct"):
                self.assertAlmostEqual(later[key][name], prices, delta=TOLERANCE, msg=f"{key} {name}")
            self.assertIs(later[key]["pay_ahead"], ahead, key)

    def test_years_and_world_bank(self) -> None:
        self.assertEqual(self.results["years"], {
            "pay_first": 2004, "pay_last": 2024, "before_jump": 2015, "jump": 2016, "after_jump": 2017,
            "last_break": 2021, "rice_first": 2018, "rice_peak": 2022, "fao_first": 2008, "fao_last": 2022,
            "latest_prices": 2026,
        })
        self.assertEqual(self.results["world_bank"], {"poverty_millions": 2.5, "benchmark_year": 2023})

    def test_span(self) -> None:
        span = self.results["span"]
        self.assertEqual(span["first_pay_year"], 2004)
        self.assertEqual(span["last_pay_year"], 2024)
        self.assertEqual(span["years_between"], 20)
        self.assertEqual(span["last_price_month"], "2026-11")

    def test_no_pln_tariff_in_results(self) -> None:
        numbers = list(test_energy._numbers(self.results))
        self.assertGreater(len(numbers), 0)
        leaks = [
            (number, value) for number in numbers for value in test_energy.hidden_tariffs()
            if abs(number - value) <= test_energy.TARIFF_CLEARANCE
        ]
        self.assertEqual(leaks, [])

    def test_build_is_deterministic(self) -> None:
        first, second = _build(), _build()
        self.assertGreater(len(first), 0)
        self.assertEqual(first, second)
        self.assertEqual(first.decode(), json.dumps(json.loads(first), indent=2, sort_keys=True) + "\n")

    def test_nan_stops_the_write(self) -> None:
        with mock.patch.object(build_analysis, "build", return_value={"x": float("nan")}):
            with self.assertRaises(ValueError):
                _build()


if __name__ == "__main__":
    unittest.main()
