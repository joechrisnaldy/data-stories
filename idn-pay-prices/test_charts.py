"""Tests for make_charts.py: four charts drawn from a results.json that build_analysis.main() wrote."""
import json
import math
import os
import re
import tempfile
import unittest
from collections.abc import Iterator
from unittest import mock

import matplotlib.image as mpimg

import build_analysis
import make_charts
import test_energy

MAX_EDGE_PX = 2000
TOLERANCE = 1e-9
NAME_REACH_PT = 26  # a line's name sits at most this far from its own line
TEXT_CLEARANCE_PT = 6  # and at least this far from every other label
LINE_SAMPLES = 200
DASHES = [chr(code) for code in range(0x2010, 0x2016)] + [chr(0x2212)]
NAMES = ("RON 88", "RON 90", "1,300 VA", "CC BY-NC-SA 4.0")
NUMBER = re.compile(r"(?<![A-Za-z])\d[\d,]*(?:\.\d+)?")
FILES = ["ip-1-real-pay.png", "ip-2-rice.png", "ip-3-petrol-electricity.png", "ip-4-scenarios.png"]

_TMP = tempfile.TemporaryDirectory()
RESULTS: dict = {}
RECORDS: list = []
FIGS: list = []


def setUpModule() -> None:
    path = os.path.join(_TMP.name, "results.json")
    build_analysis.main(path)
    with open(path, encoding="utf-8") as handle:
        RESULTS.update(json.load(handle))
    with mock.patch.object(make_charts.plt, "close", side_effect=FIGS.append):
        RECORDS.extend(make_charts.draw_all_records(RESULTS, _TMP.name))


def tearDownModule() -> None:
    for figure in FIGS:
        make_charts.plt.close(figure)
    _TMP.cleanup()


def _data_lines(axes) -> list:
    return [line for line in axes.get_lines() if line.get_gid() == "data"]


def _points(line) -> list[tuple[float, float]]:
    return [(float(x), float(y)) for x, y in zip(line.get_xdata(), line.get_ydata())]


def _plotted(axes, color: str) -> list[tuple[float, float]]:
    """Every point the data lines of one colour draw, in order."""
    return sorted(point for line in _data_lines(axes) if line.get_color() == color for point in _points(line))


def _series(rows: list[dict], key: str) -> list[tuple[float, float]]:
    return [(float(row["year"]), float(row[key])) for row in rows if key in row]


def _span(figure: int, panel: int) -> tuple[int, int]:
    """First and last year a panel of charts 1 to 3 plots, read from results.json."""
    energy = RESULTS["energy"]
    rice = RESULTS["rice"]
    rows = {
        (0, 0): RESULTS["real_pay"]["mean"]["series"],
        (1, 0): [row for source in ("fao", "pihps") for row in rice[source]["series"] if "kg_mean" in row],
        (2, 0): energy["petrol"]["series"],
        (2, 1): energy["electricity"]["series"],
    }[figure, panel]
    years = [row["year"] for row in rows]
    return min(years), max(years)


def _year_labels(axes, phrase: str) -> list[tuple[int, str]]:
    """(year the label is written in, label) for every label holding the phrase."""
    return sorted((round(text.get_position()[0]), text.get_text())
                  for text in axes.texts if phrase in text.get_text())


def _box_gap(box, other) -> float:
    """Pixels between two boxes; 0 when they touch or overlap."""
    across = max(0.0, other.x0 - box.x1, box.x0 - other.x1)
    up = max(0.0, other.y0 - box.y1, box.y0 - other.y1)
    return math.hypot(across, up)


def _line_gap(box, line) -> float:
    """Pixels from a box to the nearest point of a drawn line, the line sampled between its points."""
    path = line.get_transform().transform(line.get_xydata())
    points = [start + (end - start) * step / LINE_SAMPLES
              for start, end in zip(path, path[1:]) for step in range(LINE_SAMPLES + 1)]
    return min(math.hypot(max(0.0, box.x0 - x, x - box.x1), max(0.0, box.y0 - y, y - box.y1))
               for x, y in points)


def _without_names(text: str) -> str:
    for name in NAMES:
        text = text.replace(name, "")
    return text


def _note(position: int) -> str:
    return FIGS[position].texts[-1].get_text()


class ChartTest(unittest.TestCase):
    def test_four_charts_written(self) -> None:
        self.assertEqual([record["file"] for record in RECORDS], FILES)
        for record in RECORDS:
            path = os.path.join(_TMP.name, record["file"])
            self.assertTrue(os.path.isfile(path), path)
            height, width = mpimg.imread(path).shape[:2]
            self.assertLessEqual(max(height, width), MAX_EDGE_PX, path)
            self.assertEqual(set(record), {"file", "texts", "prose"})
            self.assertTrue(set(record["prose"]) <= set(record["texts"]))

    def test_draw_all_returns_the_paths(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            paths = make_charts.draw_all(RESULTS, folder)
            self.assertEqual(paths, [os.path.join(folder, name) for name in FILES])
            self.assertTrue(all(os.path.isfile(path) for path in paths))

    def test_titles_name_the_country(self) -> None:
        for position, figure in enumerate(FIGS):
            self.assertIn("Indonesia", figure.axes[0].get_title(loc="left"), FILES[position])

    def test_no_dashes_in_chart_text(self) -> None:
        for record in RECORDS:
            self.assertGreater(len(record["texts"]), 0, record["file"])
            for text in record["texts"]:
                for character in DASHES:
                    self.assertNotIn(character, text, record["file"])

    def test_numbers_come_from_results(self) -> None:
        self.assertEqual(make_charts.NAMES, NAMES)
        values = list(test_energy._numbers(RESULTS))
        for record in RECORDS:
            found = 0
            for text in record["prose"]:
                for token in NUMBER.findall(_without_names(text)):
                    places = len(token.split(".")[1]) if "." in token else 0
                    number = round(float(token.replace(",", "")), places)
                    self.assertTrue(any(round(value, places) == number for value in values),
                                    f"{token!r} in {text!r} is no result ({record['file']})")
                    found += 1
            self.assertGreater(found, 0, record["file"])

    def test_no_solid_line_across_break(self) -> None:
        segments = RESULTS["real_pay"]["segments"]
        joins = {(2007, 2008), (2012, 2013), (2015, 2016), (2016, 2017), (2020, 2021)}
        # chart, panel, connectors per line: charts 1 to 3 all break their lines where the pay survey does
        expected = [(0, 0, 2 * sorted(joins)), (1, 0, sorted(joins - {(2007, 2008)}) + [(2020, 2021)]),
                    (2, 0, [(2015, 2016), (2016, 2017), (2020, 2021)]),
                    (2, 1, [(2015, 2016), (2016, 2017), (2020, 2021)])]
        for figure, panel, dotted in expected:
            axes = FIGS[figure].axes[panel]
            solid = [line for line in axes.get_lines() if line.get_linestyle() == "-"]
            self.assertGreater(len(solid), 0)
            for line in solid:
                years = [x for x, _ in _points(line)]
                self.assertTrue(any(start <= min(years) and max(years) <= end for start, end in segments), years)
            found = [line for line in axes.get_lines() if line.get_gid() == "connector"]
            self.assertTrue(all(line.get_linestyle() == ":" for line in found))
            self.assertEqual(sorted(tuple(x for x, _ in _points(line)) for line in found), sorted(dotted), figure)
            untagged = [line for line in axes.get_lines()
                        if line.get_gid() not in ("data", "connector", "break", "switch")]
            self.assertEqual(untagged, [], figure)
            self.assertIn("part of the change there may be the survey, not pay", _note(figure))

    def test_real_pay_points_come_from_results(self) -> None:
        axes = FIGS[0].axes[0]
        for stat in ("mean", "median"):
            self.assertEqual(_plotted(axes, make_charts.STAT_COLORS[stat]),
                             _series(RESULTS["real_pay"][stat]["series"], "index"), stat)
        # names only: the twenty-year totals sit on the survey's jump, so the chart does not print them
        ends = {text.get_text(): text.xy for text in axes.texts if hasattr(text, "xy")}
        last = {stat: RESULTS["real_pay"][stat]["series"][-1]["index"] for stat in ("mean", "median")}
        self.assertEqual(ends, {"Average": (2024, last["mean"]), "Median": (2024, last["median"])})
        for part in ("source Badan Pusat Statistik", 
                     "The values for 2013 and 2021 each mix a survey round from before the break with one after it",
                     "Over the solid stretches alone, average pay has no clear direction"):
            self.assertIn(part, _note(0))

    def test_notes_agree_with_the_figures(self) -> None:
        with self.assertRaises(ValueError):
            make_charts._no_clear_direction(RESULTS["real_pay"]["mean"]["windows"]["2017_2024"])
        for position, figure in enumerate(FIGS[:3]):
            starts_at_zero = all(axes.get_ylim()[0] == 0 for axes in figure.axes)
            self.assertEqual("does not start at zero" in " ".join(_note(position).split()), not starts_at_zero)

    def test_notes_clear_the_axes(self) -> None:
        for position, figure in enumerate(FIGS):
            figure.canvas.draw()
            renderer = figure.canvas.get_renderer()
            note = figure.texts[-1].get_window_extent(renderer)
            lowest = min(axes.get_tightbbox(renderer).y0 for axes in figure.axes)
            self.assertLess(note.y1, lowest, FILES[position])
            self.assertGreaterEqual(note.y0, 0, FILES[position])

    def test_rice_lines_not_joined(self) -> None:
        axes = FIGS[1].axes[0]
        written = {}
        for source, color in make_charts.SOURCE_COLORS.items():
            points = _series(RESULTS["rice"][source]["series"], "kg_mean")
            self.assertEqual(_plotted(axes, color), points, source)
            for line in axes.get_lines():
                if line.get_gid() == "connector" and line.get_color() == color:
                    self.assertTrue(set(_points(line)) <= set(points), source)
            wanted = {"fao": (2008, 2017, 2022), "pihps": (2018, 2024)}[source]
            written |= {(year, value): f"{value:,.0f}" for year, value in points if year in wanted}
        self.assertEqual(len(set(make_charts.SOURCE_COLORS.values())), 2)
        self.assertEqual({text.xy: text.get_text() for text in axes.texts if hasattr(text, "xy")}, written)
        self.assertEqual(axes.get_ylim()[0], 0)
        for credit in ("FAO GIEWS FPMA", "Badan Pusat Statistik", "CC BY-NC-SA 4.0", "Bank Indonesia PIHPS",
                       "different baskets of markets", "changes its basis after 2022", "(2008 from February)"):
            self.assertIn(credit, _note(1))

    def test_rice_names_sit_at_their_lines(self) -> None:
        figure = FIGS[1]
        figure.canvas.draw()
        renderer = figure.canvas.get_renderer()
        axes = figure.axes[0]
        to_points = 72 / figure.dpi
        names = {"fao": "At FAO GIEWS prices", "pihps": "At Bank Indonesia PIHPS prices"}
        for source, name in names.items():
            lines = [line for line in _data_lines(axes) if line.get_color() == make_charts.SOURCE_COLORS[source]
                     and len(line.get_xdata()) > 1]
            (label,) = [text for text in axes.texts if text.get_text() == name]
            box = label.get_window_extent(renderer)
            self.assertLessEqual(min(_line_gap(box, line) for line in lines) * to_points,
                                 NAME_REACH_PT, name)
            for other in axes.texts:
                if other is not label:
                    gap = _box_gap(box, other.get_window_extent(renderer)) * to_points
                    self.assertGreaterEqual(gap, TEXT_CLEARANCE_PT, (name, other.get_text()))

    def test_petrol_and_electricity_panels(self) -> None:
        energy = RESULTS["energy"]
        panels = (("petrol", "litres_mean"), ("electricity", "kwh_mean"))
        self.assertEqual(len(FIGS[2].axes), 2)
        for axes, (family, key) in zip(FIGS[2].axes, panels):
            self.assertEqual(_plotted(axes, make_charts.BLUE), _series(energy[family]["series"], key), family)
            self.assertEqual(axes.get_ylim()[0], 0, family)
        self.assertTrue(any("RON 90" in text.get_text() for text in FIGS[2].axes[0].texts))
        self.assertIn("best-selling petrol grade each year", _note(2))
        switches = [line for line in FIGS[2].axes[0].get_lines() if line.get_gid() == "switch"]
        self.assertEqual([list(line.get_xdata()) for line in switches],
                         [[energy["petrol"]["fuel_switch_year"] - 0.5] * 2])
        for axes, (family, key) in zip(FIGS[2].axes, panels, strict=True):
            rows = energy[family]["series"]
            written = {text.xy: text.get_text() for text in axes.texts if hasattr(text, "xy")}
            self.assertEqual(written, {(row["year"], row[key]): f"{row[key]:,.0f}"
                                       for row in rows if row["year"] in (2015, 2017, 2024)})
        for part in ("non-subsidised 1,300 VA", "outside Java, Madura and Bali", "Jakarta price (the lowest tier)",
                     "one national price from 2022", "the first two years are rounded to the nearest ten kWh"):
            self.assertIn(part, _note(2))
        self.assertIn("1,300 VA home tariff", FIGS[2].axes[1].get_title(loc="left"))

    def test_breaks_are_marked(self) -> None:
        # 2008 opens the rice years, so no line there crosses it
        expected = {(0, 0): (3, 1), (1, 0): (2, 1), (2, 0): (1, 1), (2, 1): (1, 1)}
        real = RESULTS["real_pay"]
        step = real["step_year"]
        for (figure, panel), (flagged, steps) in expected.items():
            where = (FILES[figure], panel)
            axes = FIGS[figure].axes[panel]
            first, last = _span(figure, panel)
            years = [year for year in real["flagged_breaks"] if first < year <= last]
            self.assertEqual((len(years), int(first <= step <= last)), (flagged, steps), where)
            marks = [line for line in axes.get_lines() if line.get_gid() == "break"]
            self.assertEqual([list(line.get_xdata()) for line in marks],
                             [[year - 0.5, year - 0.5] for year in years], where)
            bands = [patch for patch in axes.patches if patch.get_gid() == "step"]
            self.assertEqual([(band.get_x(), band.get_x() + band.get_width()) for band in bands],
                             [(step - 0.5, step + 0.5)], where)
            # each label is written inside the year it names
            self.assertEqual(_year_labels(axes, "ILO flags"),
                             [(year, f"ILO flags a\nbreak, {year}") for year in years], where)
            self.assertEqual(_year_labels(axes, "no ILO flag"), [(step, f"Jump in {step},\nno ILO flag")], where)

    def test_no_label_crosses_a_rule(self) -> None:
        checked = 0
        for position, figure in enumerate(FIGS):
            figure.canvas.draw()
            renderer = figure.canvas.get_renderer()
            for axes in figure.axes:
                rules = [line for line in axes.get_lines() if line.get_gid() in ("break", "switch")]
                for rule in rules:
                    path = rule.get_transform().transform(rule.get_xydata())
                    (x, bottom), (_, top) = path[0], path[-1]
                    for text in axes.texts:
                        box = text.get_window_extent(renderer)
                        crossed = box.x0 <= x <= box.x1 and box.y0 < top and box.y1 > bottom
                        self.assertFalse(crossed, (FILES[position], text.get_text()))
                        checked += 1
        self.assertGreater(checked, 0)

    def test_scenario_bars(self) -> None:
        axes = FIGS[3].axes[0]
        scenarios = RESULTS["scenarios"]
        for bars, key in zip(axes.containers, ("flat_pay", "with_typical_raise"), strict=True):
            self.assertEqual([bar.get_x() for bar in bars], [0] * len(scenarios), key)
            for bar, scenario in zip(bars, scenarios, strict=True):
                self.assertAlmostEqual(bar.get_width(), scenario[key]["fall_pct"], delta=TOLERANCE, msg=key)
        self.assertEqual(axes.get_xlim()[0], 0)
        labels = [tick.get_text() for tick in axes.get_yticklabels()]
        flat = [" ".join(label.split()) for label in labels]
        indef = "Andry Satrio Nugroho, Indef GTI"
        self.assertEqual(flat, [
            f"Pertalite after both proposed steps, Rp12,000 (+20%) {indef}",
            "Pertalite, 2027 average, Rp11,750 (+17.5%) our average of Andry Satrio Nugroho's two steps",
            "Rice, low end of the what-if (+15%) World Bank",
            "Rice, high end of the what-if (+20%) World Bank",
        ])
        ticks = [float(tick) for tick in axes.get_yticks()]
        for bars, offset in zip(axes.containers, (0.2, -0.2), strict=True):
            for bar, tick in zip(bars, ticks, strict=True):
                self.assertAlmostEqual(bar.get_y() + bar.get_height() / 2, tick + offset)
        self.assertEqual([bars.get_label() for bars in axes.containers],
                         ["If pay stays flat", "After a typical year's raise"])
        written = sorted((round(text.xy[1], 6), text.get_text()) for text in axes.texts)
        self.assertEqual(written, sorted(
            (round(bar.get_y() + bar.get_height() / 2, 6), f"{bar.get_width():.1f}%")
            for bars in axes.containers for bar in bars))
        for source in ("OWRITE and Bloomberg Technoz", "World Bank, Indonesia Economic Prospects",
                       "None of these is a forecast",
                       "one expert's proposal, not a decision"):
            self.assertIn(source, _note(3))
        for fact in ("5.0%", "2004 to 2024", "leaving out every step that touches a survey break (n = 13)",
                     "since 2017 it is 3.0% (n = 5)"):
            self.assertIn(fact, _note(3))

    def test_no_pln_tariff_in_charts(self) -> None:
        hidden = test_energy.hidden_tariffs()
        shown = list(_shown_numbers())
        self.assertGreater(len(shown), 0)
        leaks = [(number, value) for number in shown for value in hidden
                 if abs(number - value) <= test_energy.TARIFF_CLEARANCE]
        self.assertEqual(leaks, [])


def _shown_numbers() -> Iterator[float]:
    """Every number a chart writes, and every coordinate it draws."""
    for record in RECORDS:
        for text in record["texts"]:
            yield from (float(token.replace(",", "")) for token in NUMBER.findall(text))
    for figure in FIGS:
        for axes in figure.axes:
            for line in axes.get_lines():
                yield from (float(value) for value in line.get_ydata())
            yield from (float(patch.get_width()) for patch in axes.patches)


if __name__ == "__main__":
    unittest.main()
