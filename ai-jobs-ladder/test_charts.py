"""Tests for make_charts.py: four charts drawn from a results.json that build_analysis.main() wrote."""
import ast
import copy
import json
import os
import re
import tempfile
import textwrap
import unittest
from unittest import mock

import matplotlib.image as mpimg

import build_analysis
import make_charts

MAX_EDGE_PX = 2000
DASHES = [chr(c) for c in range(0x2010, 0x2016)] + [chr(0x2212)]
NUMBER = re.compile(r"(?<![A-Za-z])\d[\d,]*(?:\.\d+)?")
LABEL_FLOOR = 0.04  # the chart 4 label cut, a code constant that is never printed
PERCENT_AFTER = re.compile(r"^\s*(?:%|percent\b)")
AI_WORDING = re.compile(r"\bAI\b|artificial intelligence", re.I)
# the gate's number words (gate/checks/numbers.py _WORDS) and its non-text filter (gate/checks/charts.py _NON_TEXT)
NUMBER_WORDS = re.compile(
    r"(?<![A-Za-z0-9_])(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|"
    r"fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundreds?|"
    r"thousands?|millions?|billions?|trillions?|dozens?|half|halves|quarters?|thirds|fifths|sixths|sevenths|eighths|"
    r"ninths|tenths|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|twice|doubl\w*|tripl\w*|\w+fold)(?![A-Za-z0-9_])",
    re.I)
NON_TEXT = re.compile(r"^(?:[A-Za-z_][\w|.\-]*|#[0-9a-fA-F]{3,8}|.*\.(?:png|json|dta|csv|txt|md|py)|[^\s]*[\\/][^\s]*)$")
LEVEL_WORDS = {"LTB": "Less than basic", "BAS": "Basic", "INT": "Intermediate", "ADV": "Advanced"}

_TMP = tempfile.TemporaryDirectory()
RESULTS: dict = {}
WRITTEN: dict = {}


def setUpModule() -> None:
    path = os.path.join(_TMP.name, "results.json")
    build_analysis.main(path)
    with open(path, encoding="utf-8") as f:
        RESULTS.update(json.load(f))
    figs: list = []
    with mock.patch.object(make_charts.plt, "close", side_effect=figs.append):
        WRITTEN["records"] = make_charts.draw_all_records(RESULTS, _TMP.name)
    WRITTEN["figs"] = dict(zip(make_charts.CHART_FILES, figs))


def tearDownModule() -> None:
    for fig in WRITTEN.get("figs", {}).values():
        make_charts.plt.close(fig)
    _TMP.cleanup()


def _num(text: str) -> float:
    return float(text.replace(",", ""))


def _levels(r: dict) -> list:
    return [lv for lv in make_charts.ENTRY_ORDER if r["exposure"]["by_level"][lv]["weighted"]["beta"] is not None
            and lv != make_charts.EXPOSURE_LEFT_OUT]


def _pct0(v: float) -> str:
    return f"{v * 100:.0f}"


def _labels(r: dict) -> list:
    """Per chart, the numbers it prints for the data itself, formatted here by the same printed precision."""
    m, d, e, em = r["main_test"], r["displaced"], r["exposure"], r["education_mix"]
    cells = [d["by_education"][k]["unemployed_share"][g] for k in make_charts.EDU_KEYS
             for g in ("displaced", "not_displaced")]
    cells += [g["unemployed_share"][k] for g in d["by_age"].values() for k in ("displaced", "not_displaced")]
    cells += [d["earnings"]["by_education"][k] for k in make_charts.EDU_KEYS] + [d["earnings"]["total"]]
    stack = [_pct0(s) for a in ("IDN", "USA") for s in em[a]["levels"] if s >= LABEL_FLOOR]
    return [
        [f"{c[k]:,.0f}" for c in m["by_entry"].values() for k in ("added", "lost")],
        [f"{c['share'] * 100:.1f}" for c in cells if not c["suppressed"]],
        [_pct0(e["by_level"][lv]["weighted"]["beta"]) for lv in _levels(r)],
        stack + [f"{em[a]['bachelor_plus'] * 100:.1f}" for a in ("IDN", "USA")],
    ]


def _context(r: dict) -> list:
    """Per chart, the other numbers its text may carry (years, counts, definitions), read here from results.json
    by this file's own rules, not through make_charts helpers."""
    m, d, em = r["main_test"], r["displaced"], r["education_mix"]
    split = em["sample_report"]["split"]
    digits = [int(re.search(r"(\d)$", c).group(1)) for c in split["short_cycle"] + split["bachelor_plus"]]
    age = (str(d["age_prime"]["from"]), str(d["age_prime"]["to"]))
    tenure = str(d["long_tenure_years"])
    return [
        [re.search(r"\d{4}", m["start_key"]).group(0), re.search(r"\d{4}", m["end_key"]).group(0), str(m["n"])],
        list(age) + re.findall(r"\d+", " ".join(d["by_age"])) + [str(d["min_base"]), tenure, str(d["interval"]["level_pct"])],
        [str(r["exposure"]["by_level"][lv]["n"]) for lv in _levels(r)],
        [str(em["year"]), str(digits[0]), str(digits[1]), str(digits[-1])]
        + [f"{em[a]['short_cycle'] * 100:.1f}" for a in ("IDN", "USA")],
    ]


def _leaves(obj, out: list) -> list:
    """Every plain numeric leaf of a results object, the pool the gate checks chart figures against."""
    if isinstance(obj, dict):
        for v in obj.values():
            _leaves(v, out)
    elif isinstance(obj, list):
        for v in obj:
            _leaves(v, out)
    elif isinstance(obj, (int, float)) and not isinstance(obj, bool) and obj == obj:
        out.append(float(obj))
    return out


def _pct_keyed(obj, out: list) -> list:
    """Numeric leaves whose key ends in _pct: already percent, so a figure before 'percent' may equal them as they are."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, (int, float)) and not isinstance(v, bool) and str(k).endswith("_pct"):
                out.append(float(v))
            else:
                _pct_keyed(v, out)
    elif isinstance(obj, list):
        for v in obj:
            _pct_keyed(v, out)
    return out


def _tokens(record: dict) -> set:
    return {_num(t) for text in record["texts"] for t in NUMBER.findall(text)}


class ChartTests(unittest.TestCase):
    def test_four_charts_written(self) -> None:
        names = [r["file"] for r in WRITTEN["records"]]
        self.assertEqual(names, list(make_charts.CHART_FILES))
        paths = [os.path.join(_TMP.name, n) for n in names]
        for path in paths:
            self.assertTrue(os.path.isfile(path), path)
            height, width = mpimg.imread(path).shape[:2]
            self.assertLessEqual(max(height, width), MAX_EDGE_PX, path)

    def test_draw_all_returns_the_paths(self) -> None:
        with tempfile.TemporaryDirectory() as out:
            paths = make_charts.draw_all(RESULTS, out)
            self.assertEqual(len(paths), 4)
            self.assertTrue(all(os.path.isfile(p) for p in paths))

    def test_records_have_the_shape(self) -> None:
        for record in WRITTEN["records"]:
            self.assertEqual(set(record), {"file", "texts", "prose"})
            self.assertTrue(record["texts"])
            self.assertIsInstance(record["prose"], list)
            self.assertTrue(set(record["prose"]) <= set(record["texts"]))

    def test_no_dashes_in_chart_text(self) -> None:
        for record in WRITTEN["records"]:
            for text in record["texts"]:
                for ch in DASHES:
                    self.assertNotIn(ch, text, record["file"])

    def test_numbers_come_from_results(self) -> None:
        for record, labels, context in zip(WRITTEN["records"], _labels(RESULTS), _context(RESULTS)):
            allowed = {_num(t) for t in labels + context}
            for text in record["texts"]:
                for token in NUMBER.findall(text):
                    self.assertIn(_num(token), allowed, f"{token!r} in {text!r} ({record['file']})")

    def test_figures_are_results_at_printed_precision(self) -> None:
        """The gate's chart rule, with no allowance: a figure is a plain leaf, or a leaf times 100 before a percent."""
        plain = _leaves(RESULTS, [])
        percent = [v * 100 for v in plain] + _pct_keyed(RESULTS, [])
        for record in WRITTEN["records"]:
            for text in record["prose"]:
                for m in NUMBER.finditer(text):
                    places = len(m.group(0).split(".")[1]) if "." in m.group(0) else 0
                    pool = percent if PERCENT_AFTER.match(text[m.end():]) else plain
                    value = round(_num(m.group(0)), places)
                    self.assertTrue(any(round(k, places) == value for k in pool),
                                    f"{m.group(0)!r} in {text!r} is no result ({record['file']})")

    def test_chart_one_prints_whole_counts_not_rescaled_ones(self) -> None:
        counts = {f"{c[k]:,.0f}" for c in RESULTS["main_test"]["by_entry"].values() for k in ("added", "lost")}
        self.assertLessEqual(counts, set(WRITTEN["records"][0]["texts"]))

    def test_chart_four_note_prints_no_label_threshold(self) -> None:
        note = [t for t in WRITTEN["records"][3]["texts"] if t.startswith("Advanced includes")][0]
        self.assertIn("not labelled", note)
        self.assertIsNone(re.search(rf"(?<![\d.]){LABEL_FLOOR * 100:.0f}%", note))

    def test_every_data_label_is_printed(self) -> None:
        for record, labels in zip(WRITTEN["records"], _labels(RESULTS)):
            self.assertGreater(len(labels), 3, record["file"])
            self.assertLessEqual({_num(t) for t in labels}, _tokens(record), record["file"])

    def test_a_wrong_figure_is_caught(self) -> None:
        edited = copy.deepcopy(RESULTS)
        edited["exposure"]["by_level"][make_charts.ENTRY_ORDER[0]]["weighted"]["beta"] += 0.017
        with tempfile.TemporaryDirectory() as out:
            record = make_charts.draw_exposure(edited, out)
        self.assertFalse(_labels(RESULTS)[2] == _labels(edited)[2])
        self.assertFalse(set(_num(t) for t in _labels(RESULTS)[2]) <= _tokens(record))

    def test_exposure_text_never_says_risk_or_loss(self) -> None:
        record = WRITTEN["records"][2]
        blob = " ".join(record["texts"]).lower()
        for word in ("risk", "loss", "lost"):
            self.assertNotIn(word, blob)

    def test_chart_three_leaves_out_some_college_and_says_so(self) -> None:
        record = WRITTEN["records"][2]
        blob = " ".join(record["texts"])
        self.assertNotIn("Some college, no degree (n", blob)
        self.assertIn("Some college, no degree is not shown: a large part of its jobs has no score.", blob)
        self.assertNotIn("Some college, no degree", make_charts.exposure_levels(RESULTS["exposure"]))

    def test_chart_three_title_and_note_carry_no_exposure_definition(self) -> None:
        record = WRITTEN["records"][2]
        self.assertEqual([t for t in record["texts"] if t.startswith("Exposure by")],
                         ["Exposure by typical entry education"])
        self.assertEqual(sum(t.startswith("n is the number of occupations scored in each group.") for t in record["texts"]),
                         1)
        blob = " ".join(record["texts"]).lower()
        for phrase in ("speed up", "large language model", "exposure:"):
            self.assertNotIn(phrase, blob)
        self.assertIn("Employment-weighted mean score (beta, human-rated), by typical entry education", record["texts"])
        self.assertFalse(hasattr(make_charts, "EXPOSURE_NOTE"))

    def test_no_chart_text_is_attributed_to_ai(self) -> None:
        for record in WRITTEN["records"]:
            for text in record["texts"]:
                self.assertIsNone(AI_WORDING.search(text), f"{text!r} ({record['file']})")

    def test_advanced_note_names_short_cycle(self) -> None:
        blob = " ".join(WRITTEN["records"][3]["texts"]).lower()
        self.assertIn("short-cycle tertiary", blob)

    def test_suppressed_cell_not_drawn_as_zero(self) -> None:
        edited = copy.deepcopy(RESULTS)
        cell = edited["displaced"]["by_education"]["some_college"]["unemployed_share"]["displaced"]
        cell.update({"share": None, "se": None, "suppressed": True})
        bars = make_charts.displaced_bars(edited)
        hit = [b for b in bars if b["panel"] == "unemployed" and b["edu"] == "some_college" and b["group"] == "displaced"]
        self.assertEqual(len(hit), 1)
        self.assertEqual(hit[0]["height"], 0)
        self.assertIn("not shown", hit[0]["label"])
        self.assertIn(str(RESULTS["displaced"]["min_base"]), hit[0]["label"])
        others = [b for b in bars if b is not hit[0] and b["label"].startswith("not shown")]
        self.assertEqual(others, [])
        record, bars_drawn = self._draw_displaced_bars(edited)
        self.assertTrue(any("not shown" in t for t in record["texts"]))
        self.assertEqual(sum(t.startswith("not shown (fewer than") for t in record["texts"]), 1)
        zero = [p for p in bars_drawn if p.get_height() == 0]
        self.assertEqual(len(zero), 1)
        shares = [t for t in record["texts"] if re.fullmatch(r"\d+\.\d%", t)]
        base_record, base_bars = self._draw_displaced_bars(RESULTS)
        base_shares = [t for t in base_record["texts"] if re.fullmatch(r"\d+\.\d%", t)]
        self.assertEqual([p for p in base_bars if p.get_height() == 0], [])
        self.assertEqual(len(shares), len(base_shares) - 1)
        self.assertNotIn("0.0%", record["texts"])

    @staticmethod
    def _draw_displaced_bars(results: dict) -> tuple:
        """Draw chart 2 and return its record with the Rectangle bars actually painted on its axes."""
        captured = {}
        with tempfile.TemporaryDirectory() as out, mock.patch.object(
                make_charts.plt, "close", side_effect=lambda fig: captured.update(fig=fig)):
            record = make_charts.draw_displaced(results, out)
        bars = [p for ax in captured["fig"].axes for p in ax.patches]
        make_charts.plt.close(captured["fig"])
        return record, bars

    def test_no_typed_number_in_chart_script_literals(self) -> None:
        """The gate's literal scan (gate/checks/charts.py literal_strings): docstrings, subscript slices, assert and
        raise messages and format specs are skipped, nothing else; no remaining string holds a digit run or a number
        word of its own."""
        with open(make_charts.__file__, encoding="utf-8") as f:
            tree = ast.parse(f.read())
        skip = set()
        for node in ast.walk(tree):
            if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.body:
                first = node.body[0]
                if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant):
                    skip.add(id(first.value))
            if isinstance(node, ast.Subscript):
                skip.update(id(n) for n in ast.walk(node.slice))
            if isinstance(node, (ast.Assert, ast.Raise)):
                skip.update(id(n) for n in ast.walk(node))
            if isinstance(node, ast.FormattedValue) and node.format_spec is not None:
                skip.update(id(n) for n in ast.walk(node.format_spec))
        bad = [(n.lineno, n.value) for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
               and id(n) not in skip and n.value.strip() and not NON_TEXT.match(n.value.strip())
               and (re.search(r"(?<![A-Za-z_\d])\d", n.value) or NUMBER_WORDS.search(n.value))]
        self.assertEqual(bad, [])

    def test_records_name_the_file_by_basename(self) -> None:
        for record in WRITTEN["records"]:
            self.assertEqual(record["file"], os.path.basename(record["file"]))

    def test_chart_two_closing_text_quotes_the_bls_definition(self) -> None:
        blob = " ".join(WRITTEN["records"][1]["texts"])
        self.assertIn("closed or moved", blob)
        self.assertNotIn("a plant or company closing", blob)

    def test_chart_two_names_the_some_college_group_with_associate(self) -> None:
        """The CPS group is PEEDUCA 40 to 42, which includes associate degrees; both education panels say so."""
        left, _, right = WRITTEN["figs"][make_charts.CHART_FILES[1]].axes
        for ax in (left, right):
            names = [" ".join(t.get_text().split()) for t in ax.get_xticklabels() if t.get_text()]
            self.assertEqual(names[1], "Some college or associate")

    def test_chart_two_tick_labels_fit_without_overlap_or_clipping(self) -> None:
        """Every x tick label of chart 2 sits inside the figure, clear of every other tick label (whole wrapped blocks,
        so the widest line of each counts) and above the note, which sits inside the figure too."""
        fig = WRITTEN["figs"][make_charts.CHART_FILES[1]]
        renderer = fig.canvas.get_renderer()
        (note,) = [t.get_window_extent(renderer) for t in fig.texts if t.get_text().startswith("Whiskers are")]
        boxes = [t.get_window_extent(renderer) for ax in fig.axes for t in ax.get_xticklabels() if t.get_text()]
        self.assertEqual(len(boxes), len(make_charts.EDU_KEYS) * 2 + len(RESULTS["displaced"]["by_age"]) + 1)
        frame = fig.bbox
        self.assertTrue(frame.x0 <= note.x0 and note.x1 <= frame.x1 and frame.y0 <= note.y0)
        for i, box in enumerate(boxes):
            self.assertTrue(frame.x0 <= box.x0 and box.x1 <= frame.x1 and frame.y0 <= box.y0 and box.y1 <= frame.y1, i)
            self.assertGreater(box.y0, note.y1, i)
            for other in boxes[i + 1:]:
                self.assertFalse(box.overlaps(other), i)

    def test_chart_two_has_three_panels_with_scopes(self) -> None:
        _, _ = self._draw_displaced_bars(RESULTS)
        captured = {}
        with tempfile.TemporaryDirectory() as out, mock.patch.object(
                make_charts.plt, "close", side_effect=lambda fig: captured.update(fig=fig)):
            record = make_charts.draw_displaced(RESULTS, out)
        axes = captured["fig"].axes
        make_charts.plt.close(captured["fig"])
        self.assertEqual(len(axes), 3)
        titles = [ax.get_title(loc="left") for ax in axes]
        d = RESULTS["displaced"]
        self.assertIn(f"ages {d['age_prime']['from']} to {d['age_prime']['to']}", titles[0])
        self.assertIn("education levels combined", titles[1])
        self.assertIn("ages combined", titles[2])
        self.assertIn("long-tenured displaced workers", titles[2])
        self.assertTrue(set(titles) <= set(record["texts"]))
        ages = [t for t in record["texts"] if t in make_charts.age_names(RESULTS["displaced"])]
        self.assertEqual(len(ages), len(RESULTS["displaced"]["by_age"]))

    def test_suppressed_age_cell_not_drawn_as_zero(self) -> None:
        edited = copy.deepcopy(RESULTS)
        age = list(edited["displaced"]["by_age"])[-1]
        edited["displaced"]["by_age"][age]["unemployed_share"]["not_displaced"].update(
            {"share": None, "se": None, "suppressed": True})
        bars = make_charts.displaced_bars(edited)
        hit = [b for b in bars if b["panel"] == "age" and b["edu"] == age and b["group"] == "not_displaced"]
        self.assertEqual(len(hit), 1)
        self.assertEqual(hit[0]["height"], 0)
        self.assertEqual(hit[0]["label"], f"not shown (fewer than {RESULTS['displaced']['min_base']} records)")
        record, drawn = self._draw_displaced_bars(edited)
        self.assertEqual(len([p for p in drawn if p.get_height() == 0]), 1)
        self.assertEqual(sum(t.startswith("not shown (fewer than") for t in record["texts"]), 1)

    def test_interval_whiskers_use_the_emitted_z(self) -> None:
        edited = copy.deepcopy(RESULTS)
        edited["displaced"]["interval"] = {"level_pct": 90, "z": 2.0}
        base = [b for b in make_charts.displaced_bars(RESULTS) if not b["suppressed"]]
        wide = [b for b in make_charts.displaced_bars(edited) if not b["suppressed"]]
        for a, b in zip(base, wide):
            self.assertAlmostEqual(b["err"] / a["err"], 2.0 / 1.96)
        record = make_charts.draw_displaced(edited, tempfile.mkdtemp(dir=_TMP.name))
        self.assertIn("90 percent", " ".join(record["texts"]))

    def test_chart_three_bars_share_one_colour(self) -> None:
        captured = {}
        with tempfile.TemporaryDirectory() as out, mock.patch.object(
                make_charts.plt, "close", side_effect=lambda fig: captured.update(fig=fig)):
            make_charts.draw_exposure(RESULTS, out)
        faces = {tuple(p.get_facecolor()) for ax in captured["fig"].axes for p in ax.patches}
        make_charts.plt.close(captured["fig"])
        self.assertEqual(len(faces), 1)

    def test_chart_one_note_names_each_end_source(self) -> None:
        note = [t for t in WRITTEN["records"][0]["texts"] if t.startswith("Occupations with a net gain")][0]
        m = RESULTS["main_test"]
        start, end = re.search(r"\d{4}", m["start_key"]).group(0), re.search(r"\d{4}", m["end_key"]).group(0)
        self.assertIn(f"May {start} (MB3 research estimate)", note)
        self.assertIn(f"May {end} (official release)", note)
        self.assertEqual(note.count("MB3"), 1)

    def test_unsuppressed_bars_carry_their_share(self) -> None:
        bars = make_charts.displaced_bars(RESULTS)
        first = [b for b in bars if b["panel"] == "unemployed" and b["edu"] == "high_school_or_less"
                 and b["group"] == "displaced"][0]
        want = RESULTS["displaced"]["by_education"]["high_school_or_less"]["unemployed_share"]["displaced"]["share"]
        self.assertAlmostEqual(first["height"], want * 100)


def _ticks(ax, axis: str) -> dict:
    """Tick position -> label text of one axis, as drawn."""
    ticks = ax.yaxis.get_major_ticks() if axis == "y" else ax.xaxis.get_major_ticks()
    return {round(t.get_loc(), 6): t.label1.get_text() for t in ticks if t.label1.get_text()}


def _rects(ax) -> list:
    return [p for p in ax.patches if p.get_facecolor()[3] > 0]


def _hbar(p) -> tuple:
    """(centre y, left, width, facecolor) of a horizontal bar."""
    return (round(p.get_y() + p.get_height() / 2, 6), p.get_x(), p.get_width(), tuple(p.get_facecolor()))


def _vbar(p) -> tuple:
    """(centre x, height, facecolor) of a vertical bar."""
    return (round(p.get_x() + p.get_width() / 2, 6), p.get_height(), tuple(p.get_facecolor()))


def _legend(ax) -> dict:
    leg = ax.get_legend()
    return {t.get_text(): tuple(h.get_facecolor()) for t, h in zip(leg.get_texts(), leg.legend_handles)}


def _annotations(ax) -> list:
    """(anchor x, anchor y, text) of every annotation and text drawn on an axis."""
    return [(round(a.xy[0], 6), round(a.xy[1], 6), a.get_text()) for a in ax.texts if hasattr(a, "xy")]


class PlacementTests(unittest.TestCase):
    """Which label sits on which bar and which legend colour matches which bars, from the drawn figures."""

    def fig(self, index: int):
        return WRITTEN["figs"][make_charts.CHART_FILES[index]]

    def test_chart_one_labels_values_and_legend_sit_on_their_own_bars(self) -> None:
        ax = self.fig(0).axes[0]
        legend = _legend(ax)
        added, lost = legend["Added in growing occupations"], legend["Lost in shrinking occupations"]
        self.assertNotEqual(added, lost)
        ticks, notes = _ticks(ax, "y"), _annotations(ax)
        bars = [_hbar(p) for p in _rects(ax)]
        self.assertEqual(len(bars), 2 * len(ticks))
        self.assertEqual(sorted(ticks.values()), sorted(make_charts.ENTRY_ORDER))
        for y, level in ticks.items():
            cell = RESULTS["main_test"]["by_entry"][level]
            near = sorted((b for b in bars if abs(b[0] - y) < 0.5), key=lambda b: -b[0])
            self.assertEqual(len(near), 2, level)
            (_, _, w_up, c_up), (_, _, w_dn, c_dn) = near
            self.assertEqual((w_up, c_up), (cell["added"], added), level)
            self.assertEqual((w_dn, c_dn), (cell["lost"], lost), level)
            for yy, width in ((near[0][0], w_up), (near[1][0], w_dn)):
                self.assertIn((round(width, 6), yy, f"{width:,.0f}"), [(x, y2, t) for x, y2, t in notes], level)

    def test_chart_one_ticks_are_whole_counts_not_a_scale(self) -> None:
        ax = self.fig(0).axes[0]
        ticks = [t for t in ax.xaxis.get_major_ticks() if t.label1.get_text()]
        self.assertTrue(ticks)
        for t in ticks:
            self.assertEqual(t.label1.get_text(), f"{t.get_loc():,.0f}")
        self.assertNotIn("thousand", ax.get_xlabel().lower())

    def test_chart_two_ticks_bars_labels_and_legend_agree(self) -> None:
        d = RESULTS["displaced"]
        left, mid, right = self.fig(1).axes
        legend = _legend(left)
        disp, notdisp = legend["Displaced, long tenure"], legend["Not displaced"]
        self.assertNotEqual(disp, notdisp)
        edu = _ticks(left, "x")
        self.assertEqual(edu, {i: textwrap.fill(make_charts.EDU_NAMES[k], make_charts.TICK_WRAP)
                               for i, k in enumerate(make_charts.EDU_KEYS)})
        for i, key in enumerate(make_charts.EDU_KEYS):
            cells = d["by_education"][key]["unemployed_share"]
            self._pair_matches(left, i, cells, disp, notdisp)
        ages = _ticks(mid, "x")
        self.assertEqual(list(ages.values()), [textwrap.fill(k.replace("_", " "), make_charts.TICK_WRAP)
                                               for k in d["by_age"]])
        for i, key in enumerate(d["by_age"]):
            self._pair_matches(mid, i, d["by_age"][key]["unemployed_share"], disp, notdisp)
        earn = _ticks(right, "x")
        names = [*make_charts.EDU_KEYS, "total"]
        self.assertEqual(earn, {i: textwrap.fill(make_charts.EDU_NAMES[k], make_charts.TICK_WRAP)
                                for i, k in enumerate(names)})
        bars, notes = [_vbar(p) for p in _rects(right)], _annotations(right)
        for i, key in enumerate(names):
            cell = d["earnings"]["total"] if key == "total" else d["earnings"]["by_education"][key]
            (b,) = [x for x in bars if x[0] == i]
            self.assertAlmostEqual(b[1], cell["share"] * 100, places=9, msg=key)
            self.assertEqual(sum(1 for x, _, t in notes if x == i and t == f"{b[1]:.1f}%"), 1, key)

    def _pair_matches(self, ax, i: int, cells: dict, disp: tuple, notdisp: tuple) -> None:
        bars, notes = [_vbar(p) for p in _rects(ax)], _annotations(ax)
        for offset, group, colour in ((-0.2, "displaced", disp), (0.2, "not_displaced", notdisp)):
            (b,) = [x for x in bars if x[0] == round(i + offset, 6)]
            self.assertAlmostEqual(b[1], cells[group]["share"] * 100, places=9, msg=f"{i} {group}")
            self.assertEqual(b[2], colour, f"{i} {group}")
            self.assertEqual(sum(1 for x, _, t in notes if x == round(i + offset, 6) and t == f"{b[1]:.1f}%"), 1)

    def test_chart_three_each_tick_names_its_own_bar_and_count(self) -> None:
        ax = self.fig(2).axes[0]
        ticks, notes = _ticks(ax, "y"), _annotations(ax)
        bars = [_hbar(p) for p in _rects(ax)]
        by_level = RESULTS["exposure"]["by_level"]
        want = {f"{lv} (n {by_level[lv]['n']})": by_level[lv]["weighted"]["beta"] for lv in _levels(RESULTS)}
        self.assertEqual(sorted(ticks.values()), sorted(want))
        self.assertEqual(len({(b[3]) for b in bars}), 1)
        for y, label in ticks.items():
            (b,) = [x for x in bars if x[0] == y]
            self.assertEqual(b[2], want[label], label)
            self.assertIn((round(b[2], 6), y, f"{b[2] * 100:.0f}%"), notes, label)

    def test_chart_four_rows_segments_legend_and_definitions_agree(self) -> None:
        em = RESULTS["education_mix"]
        ax = self.fig(3).axes[0]
        split = em["sample_report"]["split"]
        order = [LEVEL_WORDS[c.rsplit("_", 1)[1]] for c in split["aggregate_levels"]]
        legend = _legend(ax)
        self.assertEqual(list(legend), order)
        digits = [int(re.search(r"(\d)$", c).group(1)) for c in split["bachelor_plus"]]
        ticks, notes = _ticks(ax, "y"), _annotations(ax)
        rows = {"Indonesia": "IDN", "United States": "USA"}
        self.assertEqual(sorted(ticks.values()), sorted(rows))
        stacked = [_hbar(p) for p in _rects(ax)]
        for y, name in ticks.items():
            area = em[rows[name]]
            segs = sorted((b for b in stacked if b[0] == y), key=lambda b: b[1])
            self.assertEqual(len(segs), 4, name)
            left = 0.0
            for seg, share, level in zip(segs, area["levels"], order):
                self.assertAlmostEqual(seg[1], left, places=9, msg=name)
                self.assertAlmostEqual(seg[2], share * 100, places=9, msg=f"{name} {level}")
                self.assertEqual(seg[3], legend[level], f"{name} {level}")
                left += share * 100
            phrase = f"Bachelor's or more (ISCED {digits[0]} to {digits[-1]}): {area['bachelor_plus'] * 100:.1f}%"
            self.assertEqual([t for _, yy, t in notes if abs(yy - (y - 0.25)) < 1e-6 and t.startswith("Bachelor")],
                             [phrase], name)

    def test_chart_four_note_gives_each_country_its_own_short_cycle_share(self) -> None:
        em = RESULTS["education_mix"]
        short = int(re.search(r"(\d)$", em["sample_report"]["split"]["short_cycle"][0]).group(1))
        note = [t for t in WRITTEN["records"][3]["texts"] if t.startswith("Advanced includes")][0]
        self.assertIn(f"(ISCED {short}), {em['IDN']['short_cycle'] * 100:.1f}% of employed people in Indonesia and "
                      f"{em['USA']['short_cycle'] * 100:.1f}% in the United States.", note)


class EdgeShapeTests(unittest.TestCase):
    def test_a_level_with_no_scored_codes_is_left_out_not_drawn_as_zero(self) -> None:
        edited = copy.deepcopy(RESULTS)
        empty = make_charts.ENTRY_ORDER[1]
        none = {"alpha": None, "beta": None, "gamma": None}
        edited["exposure"]["by_level"][empty].update({"n": 0, "weighted": dict(none), "unweighted": dict(none)})
        captured = {}
        with tempfile.TemporaryDirectory() as out, mock.patch.object(
                make_charts.plt, "close", side_effect=lambda fig: captured.update(fig=fig)):
            record = make_charts.draw_exposure(edited, out)
        ax = captured["fig"].axes[0]
        labels = list(_ticks(ax, "y").values())
        make_charts.plt.close(captured["fig"])
        self.assertEqual(len(labels), len([lv for lv in make_charts.ENTRY_ORDER if lv not in (empty, make_charts.EXPOSURE_LEFT_OUT)]))
        self.assertFalse(any(t.startswith(empty) for t in labels))
        self.assertFalse(any(t.startswith(empty) for t in record["texts"]))
        self.assertNotIn("0%", [t for t in record["texts"] if re.fullmatch(r"\d+%", t)])

    def test_a_level_with_scored_codes_but_no_weighted_mean_is_left_out_like_an_unscored_level(self) -> None:
        """build_analysis._means gives weighted None when every scored code in the level has zero 2025 employment."""
        edited = copy.deepcopy(RESULTS)
        zero_emp = make_charts.ENTRY_ORDER[1]
        none = {"alpha": None, "beta": None, "gamma": None}
        edited["exposure"]["by_level"][zero_emp]["weighted"] = dict(none)
        self.assertGreater(edited["exposure"]["by_level"][zero_emp]["n"], 0)
        captured = {}
        with tempfile.TemporaryDirectory() as out, mock.patch.object(
                make_charts.plt, "close", side_effect=lambda fig: captured.update(fig=fig)):
            record = make_charts.draw_exposure(edited, out)
        ax = captured["fig"].axes[0]
        labels = list(_ticks(ax, "y").values())
        make_charts.plt.close(captured["fig"])
        self.assertEqual(len(labels), len([lv for lv in make_charts.ENTRY_ORDER if lv not in (zero_emp, make_charts.EXPOSURE_LEFT_OUT)]))
        self.assertFalse(any(t.startswith(zero_emp) for t in labels))
        self.assertFalse(any(t.startswith(zero_emp) for t in record["texts"]))

    def test_a_cell_with_no_standard_error_is_drawn_without_a_whisker_and_said_so(self) -> None:
        edited = copy.deepcopy(RESULTS)
        cell = edited["displaced"]["by_education"]["some_college"]["unemployed_share"]["not_displaced"]
        cell["se"] = None
        bars = make_charts.displaced_bars(edited)
        (hit,) = [b for b in bars if b["panel"] == "unemployed" and b["edu"] == "some_college"
                  and b["group"] == "not_displaced"]
        self.assertIsNone(hit["err"])
        self.assertFalse(hit["suppressed"])
        self.assertAlmostEqual(hit["height"], cell["share"] * 100)
        record = make_charts.draw_displaced(edited, tempfile.mkdtemp(dir=_TMP.name))
        self.assertIn(f"{cell['share'] * 100:.1f}%", record["texts"])
        self.assertTrue(any("no interval" in t for t in record["texts"]))
        base = make_charts.displaced_bars(RESULTS)
        self.assertTrue(all(b["err"] is not None for b in base if not b["suppressed"]))
        base_record = WRITTEN["records"][1]
        self.assertFalse(any("no interval" in t for t in base_record["texts"]))

    def test_chart_two_names_the_earnings_universe_as_built(self) -> None:
        note = [t for t in WRITTEN["records"][1]["texts"] if t.startswith("Whiskers are")][0]
        for phrase in ("long-tenured displaced workers who lost a full-time wage and salary job",
                       "now work full time in a wage and salary job",
                       "reported weekly pay on the lost job; weekly pay now against pay on the lost job"):
            self.assertIn(phrase, note)
        self.assertNotIn("on the lost job and now", note)  # current pay is partly allocated, so not all reported
        rule = RESULTS["displaced"]["exclusions"]["rule"]
        for step in ("lost a wage and salary job", "lost job full time", "employed now", "wage and salary job now",
                     "full time now", "positive lost weekly earnings", "non-missing current weekly earnings"):
            self.assertIn(step, rule)

    def test_chart_two_text_has_no_universal_word_all_except_tick_names(self) -> None:
        for text in WRITTEN["records"][1]["prose"]:
            self.assertIsNone(re.search(r"\ball\b", text, re.I), text)
        self.assertIn("because", " ".join(WRITTEN["records"][1]["prose"]))


if __name__ == "__main__":
    unittest.main()
