"""The four charts of Post 34, drawn from results.json only (written by build_analysis.py).

aj-1-jobs-added-lost.png    jobs added and jobs lost by typical entry education, MB3 2019 to 2025
aj-2-displaced.png          unemployed share and earnings share of displaced workers, by education
aj-3-exposure.png           employment-weighted mean exposure score by typical entry education
aj-4-indonesia-us.png       employed people by education held, Indonesia beside the US
Every printed figure is formatted from a results key; nothing is typed. Each draw_* function returns a
record {"file", "texts", "prose"} for the gate's chart checks: texts holds everything a reader sees except the
numeric tick labels matplotlib computes itself, prose is the list of non-tick strings (the gate's own shape).
"""
import json
import os
import re
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402
from matplotlib.text import Text  # noqa: E402

from occupations import ENTRY_ORDER  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "charts")
RESULTS_FILE = os.path.join(HERE, "results.json")
INK, MUTED, ACCENT, LIGHT = "#222222", "#777777", "#c0392b", "#bbbbbb"
DPI = 150
TICK_WRAP = 11
WIDE = (12, 5.6)
MIN_LABEL_SHARE = 0.04
CHART_FILES = ("aj-1-jobs-added-lost.png", "aj-2-displaced.png", "aj-3-exposure.png", "aj-4-indonesia-us.png")
EDU_KEYS = ("high_school_or_less", "some_college", "bachelors_or_more")
EDU_NAMES = {"high_school_or_less": "High school or less", "some_college": "Some college or associate",
             "bachelors_or_more": "Bachelor's or more", "total": "All"}
LEVEL_NAMES = ("Less than basic", "Basic", "Intermediate", "Advanced")
LEVEL_COLORS = (LIGHT, MUTED, INK, ACCENT)
AREAS = (("IDN", "Indonesia"), ("USA", "United States"))
NUMERIC_TICK = re.compile(r"^[\d,.%]+$")
YEAR = re.compile(r"\d{4}")
ISCED_LEVEL = re.compile(r"ISCED11_(\d)$")
plt.rcParams.update({"axes.unicode_minus": False, "font.family": "DejaVu Sans", "font.size": 11,
                     "axes.spines.top": False, "axes.spines.right": False})


def load() -> dict:
    with open(RESULTS_FILE, encoding="utf-8") as f:
        return json.load(f)


def count(v: float) -> str:
    return f"{v:,.0f}"


def pct(v: float, decimals: int = 0) -> str:
    return f"{v * 100:.{decimals}f}%"


def year_of(key: str) -> str:
    return YEAR.search(key).group(0)


def isced_levels(em: dict) -> tuple[int, int, int]:
    """Short-cycle level, first and last bachelor's-or-more level, read from the emitted split rule."""
    split = em["sample_report"]["split"]

    def digit(code: str) -> int:
        return int(ISCED_LEVEL.search(code).group(1))

    return digit(split["short_cycle"][0]), digit(split["bachelor_plus"][0]), digit(split["bachelor_plus"][-1])


def prime_age(d: dict) -> str:
    """The age span chart 2 compares by education, from the emitted age_prime."""
    return f"{d['age_prime']['from']} to {d['age_prime']['to']}"


def collect_texts(fig) -> tuple[list[str], list[str]]:
    """(texts, prose): texts is every visible string except computed numeric ticks; prose leaves out all ticks."""
    fig.canvas.draw()
    ticks = {id(t) for ax in fig.axes for t in ax.get_xticklabels() + ax.get_yticklabels()}
    texts, prose = [], []
    for t in fig.findobj(Text):
        s = t.get_text().strip()
        if not s or not t.get_visible():
            continue
        if id(t) not in ticks:
            prose.append(s)
        if id(t) not in ticks or not NUMERIC_TICK.match(s):
            texts.append(s)
    return texts, prose


def save(fig, name: str, note: str, out_dir: str) -> dict:
    fig.text(0.01, 0.01, note, fontsize=8.5, color=MUTED, ha="left", va="bottom", wrap=True)
    path = os.path.join(out_dir, name)
    texts, prose = collect_texts(fig)
    fig.savefig(path, dpi=DPI)
    plt.close(fig)
    return {"file": os.path.basename(path), "texts": texts, "prose": prose}


def draw_jobs(r: dict, out_dir: str) -> dict:
    m = r["main_test"]
    start, end = year_of(m["start_key"]), year_of(m["end_key"])
    fig, ax = plt.subplots(figsize=WIDE)
    ys = list(range(len(ENTRY_ORDER)))[::-1]
    for y, level in zip(ys, ENTRY_ORDER):
        cell = m["by_entry"][level]
        for dy, key, color in ((0.2, "added", INK), (-0.2, "lost", ACCENT)):
            ax.barh(y + dy, cell[key], color=color, height=0.36)
            ax.annotate(count(cell[key]), (cell[key], y + dy), xytext=(5, 0), textcoords="offset points",
                        va="center", fontsize=9.5)
    ax.set_yticks(ys, ENTRY_ORDER)
    ax.set_xlim(0, max(c[k] for c in m["by_entry"].values() for k in ("added", "lost")) * 1.12)
    ax.xaxis.set_major_formatter(lambda v, _: count(v))
    ax.set_xlabel(f"Number of jobs, May {start} to May {end}")
    ax.set_title("Jobs added in growing occupations and jobs lost in shrinking ones,\nby typical entry education",
                 loc="left", fontsize=13.5, color=INK)
    ax.legend(handles=[Patch(color=INK, label="Added in growing occupations"),
                       Patch(color=ACCENT, label="Lost in shrinking occupations")], frameon=False, loc="lower right")
    fig.subplots_adjust(left=0.27, right=0.97, top=0.88, bottom=0.2)
    note = (f"Occupations with a net gain count as added, those with a net decline as lost; the series is the OEWS "
            f"national estimates, from the May {start} (MB3 research estimate) to the May {end} (official release). {m['n']} occupations. Typical entry education is the BLS "
            f"assignment. Sources: U.S. Bureau of Labor Statistics (OEWS, Employment Projections).")
    return save(fig, CHART_FILES[0], note, out_dir)


def _cell_bar(panel: str, edu: str, group: str, x: float, cell: dict, spec: dict) -> dict:
    if cell["suppressed"]:
        return {"panel": panel, "edu": edu, "group": group, "x": x, "height": 0, "err": 0, "suppressed": True,
                "label": f"not shown (fewer than {spec['min_base']} records)"}
    err = None if cell["se"] is None else spec["z"] * cell["se"] * 100
    return {"panel": panel, "edu": edu, "group": group, "x": x, "height": cell["share"] * 100,
            "err": err, "suppressed": False, "label": f"{cell['share'] * 100:.1f}%"}


def age_names(d: dict) -> list[str]:
    """The age group labels, as words, in the order results.json holds them."""
    return [k.replace("_", " ") for k in d["by_age"]]


def _pair(panel: str, key: str, i: int, shares: dict, spec: dict) -> list[dict]:
    return [_cell_bar(panel, key, "displaced", i - 0.2, shares["displaced"], spec),
            _cell_bar(panel, key, "not_displaced", i + 0.2, shares["not_displaced"], spec)]


def displaced_bars(r: dict) -> list[dict]:
    """The bar specification of chart 2: one dict per bar, in percent, suppressed cells at height 0."""
    d = r["displaced"]
    spec = {"min_base": d["min_base"], "z": d["interval"]["z"]}
    bars = []
    for i, edu in enumerate(EDU_KEYS):
        bars += _pair("unemployed", edu, i, d["by_education"][edu]["unemployed_share"], spec)
        bars.append(_cell_bar("earnings", edu, "all", i, d["earnings"]["by_education"][edu], spec))
    for i, age in enumerate(d["by_age"]):
        bars += _pair("age", age, i, d["by_age"][age]["unemployed_share"], spec)
    bars.append(_cell_bar("earnings", "total", "all", len(EDU_KEYS), d["earnings"]["total"], spec))
    return bars


def _paint_bars(ax, bars: list[dict], panel: str, colors: dict) -> None:
    for b in (x for x in bars if x["panel"] == panel):
        ax.bar(b["x"], b["height"], width=0.36 if panel != "earnings" else 0.55, color=colors[b["group"]])
        if b["suppressed"]:
            ax.text(b["x"], 0.6, b["label"], rotation=90, va="bottom", ha="center", fontsize=8.5, color=MUTED)
            continue
        if b["err"] is not None:
            ax.errorbar(b["x"], b["height"], yerr=b["err"], color=INK, lw=1.2, capsize=3)
        ax.annotate(b["label"], (b["x"], b["height"] + (b["err"] or 0)), xytext=(0, 4), textcoords="offset points",
                    ha="center", fontsize=9)


def _unemployed_panel(ax, bars: list[dict], panel: str, names: list[str], title: str) -> None:
    _paint_bars(ax, bars, panel, {"displaced": ACCENT, "not_displaced": LIGHT})
    ax.set_xticks(range(len(names)), [textwrap.fill(n, TICK_WRAP) for n in names])
    ax.set_title(title, loc="left", fontsize=12, color=INK)


def draw_displaced(r: dict, out_dir: str) -> dict:
    d = r["displaced"]
    bars = displaced_bars(r)
    fig, (left, mid, right) = plt.subplots(1, 3, figsize=(13, 6.4), gridspec_kw={"width_ratios": [3, 3, 3]})
    _unemployed_panel(left, bars, "unemployed", [EDU_NAMES[e] for e in EDU_KEYS],
                      f"Unemployed share by education,\nages {prime_age(d)}")
    left.set_ylabel("Percent of the labour force who are unemployed")
    left.legend(handles=[Patch(color=ACCENT, label="Displaced, long tenure"),
                         Patch(color=LIGHT, label="Not displaced")], frameon=False, loc="upper left", fontsize=9)
    _unemployed_panel(mid, bars, "age", age_names(d), "Unemployed share by age,\neducation levels combined")
    _paint_bars(right, bars, "earnings", {"all": MUTED})
    names = [EDU_NAMES[e] for e in (*EDU_KEYS, "total")]
    right.set_xticks(range(len(names)), [textwrap.fill(n, TICK_WRAP) for n in names])
    right.set_ylabel("Percent earning as much or more than before")
    right.set_title("Earnings after re-employment,\nlong-tenured displaced workers,\nages combined", loc="left", fontsize=12, color=INK)
    for ax in (left, mid, right):
        ax.set_ylim(bottom=0)
    top = max(ax.get_ylim()[1] for ax in (left, mid))
    left.set_ylim(top=top)
    mid.set_ylim(top=top)
    fig.subplots_adjust(left=0.06, right=0.99, top=0.88, bottom=0.22, wspace=0.26)
    no_interval = (" A bar without a whisker has no interval; its replicate weights are incomplete."
                   if any(b["err"] is None for b in bars) else "")
    note = (f"Whiskers are {d['interval']['level_pct']} percent intervals from replicate-weight standard errors. Long "
            f"tenure means {d['long_tenure_years']} or more years on the lost job.{no_interval} Earnings: long-tenured displaced "
            "workers who lost a full-time wage and salary job, now work full time in a wage and salary job and "
            "reported weekly pay on the lost job; weekly pay now against pay on the lost job, in current "
            "dollars. A cell with too few records is not shown. Displaced means the worker lost or left a job because "
            "the plant or company closed or moved, there was insufficient work, or the position or shift was abolished "
            "(BLS definition). Sources: Current Population Survey, Displaced Worker Supplement (U.S. Census Bureau, "
            "Bureau of Labor Statistics).")
    return save(fig, CHART_FILES[1], note, out_dir)


# Round 2 of the fact-check: the some-college level's largest occupation (25-9045, Teaching Assistants, Except
# Postsecondary) has no exposure score, so the level's bar rests on a small part of its jobs; it is not drawn.
EXPOSURE_LEFT_OUT = "Some college, no degree"


def exposure_levels(e: dict) -> list[str]:
    """Levels with a weighted beta, as build_analysis picks its peak; a level with no scored code or no 2025
    employment among its scored codes has None there and is left out, and so is EXPOSURE_LEFT_OUT."""
    return [lv for lv in ENTRY_ORDER if e["by_level"][lv]["weighted"]["beta"] is not None and lv != EXPOSURE_LEFT_OUT]


def draw_exposure(r: dict, out_dir: str) -> dict:
    e = r["exposure"]
    levels = exposure_levels(e)
    fig, ax = plt.subplots(figsize=WIDE)
    ys = list(range(len(levels)))[::-1]
    for y, lv in zip(ys, levels):
        v = e["by_level"][lv]["weighted"]["beta"]
        ax.barh(y, v, color=MUTED, height=0.6)
        ax.annotate(pct(v), (v, y), xytext=(5, 0), textcoords="offset points", va="center", fontsize=10)
    ax.set_yticks(ys, [f"{lv} (n {e['by_level'][lv]['n']})" for lv in levels])
    ax.set_xlim(0, max(e["by_level"][lv]["weighted"]["beta"] for lv in levels) * 1.15)
    ax.xaxis.set_major_formatter(lambda v, _: pct(v))
    ax.set_xlabel("Employment-weighted mean score (beta, human-rated), by typical entry education")
    ax.set_title("Exposure by typical entry education", loc="left", fontsize=13.5, color=INK)
    fig.subplots_adjust(left=0.3, right=0.97, top=0.9, bottom=0.2)
    note = (f"n is the number of occupations scored in each group. {EXPOSURE_LEFT_OUT} is not shown: a large part "
            "of its jobs has no score. Occupations are weighted by "
            "their employment. Sources: exposure scores from Eloundou, Manning, Mishkin and Rock (human ratings); "
            "U.S. Bureau of Labor Statistics (employment, typical entry education).")
    return save(fig, CHART_FILES[2], note, out_dir)


def _stack_row(ax, y: float, area: dict, ba_from: int, ba_to: int) -> None:
    left = 0.0
    for share, color in zip(area["levels"], LEVEL_COLORS):
        ax.barh(y, share * 100, left=left, color=color, height=0.5, edgecolor="white", linewidth=1.5)
        if share >= MIN_LABEL_SHARE:
            above = color == ACCENT
            ax.text(left + share * 50, y + (0.34 if above else 0), pct(share), ha="center", va="center",
                    fontsize=10, color=INK if color == LIGHT or above else "white")
        left += share * 100
    ba = area["bachelor_plus"] * 100
    ax.barh(y, ba, left=100 - ba, color="none", height=0.5, hatch="///", edgecolor="white", linewidth=0)
    ax.annotate(f"Bachelor's or more (ISCED {ba_from} to {ba_to}): {pct(area['bachelor_plus'], 1)}",
                (100 - ba / 2, y - 0.25), xytext=(100 - ba / 2, y - 0.43), ha="right", va="center", fontsize=9.5,
                arrowprops={"arrowstyle": "-", "color": INK, "lw": 0.8})


def draw_indonesia_us(r: dict, out_dir: str) -> dict:
    em = r["education_mix"]
    short, ba_from, ba_to = isced_levels(em)
    fig, ax = plt.subplots(figsize=WIDE)
    ys = [1.0, 0.0]
    for y, (code, _) in zip(ys, AREAS):
        _stack_row(ax, y, em[code], ba_from, ba_to)
    ax.set_yticks(ys, [name for _, name in AREAS])
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.75, 1.6)
    ax.xaxis.set_major_formatter(lambda v, _: f"{v:.0f}%")
    ax.set_xlabel("Percent of employed people")
    ax.set_title(f"Employed people by education held, Indonesia and the United States, {em['year']}", loc="left",
                 fontsize=14, color=INK)
    ax.legend(handles=[Patch(color=c, label=n) for c, n in zip(LEVEL_COLORS, LEVEL_NAMES)], frameon=False,
              ncol=len(LEVEL_NAMES), loc="upper left", bbox_to_anchor=(0, 1.0))
    fig.subplots_adjust(left=0.14, right=0.97, top=0.9, bottom=0.24)
    note = (f"Advanced includes short-cycle tertiary education (ISCED {short}), "
            f"{pct(em['IDN']['short_cycle'], 1)} of employed people in Indonesia and "
            f"{pct(em['USA']['short_cycle'], 1)} in the United States. The hatched part of each bar is bachelor's or "
            f"more. Small segments are not labelled. Source: ILOSTAT (International Labour "
            "Organization), employment by education, both sexes.")
    return save(fig, CHART_FILES[3], note, out_dir)


def draw_all_records(results: dict, out_dir: str) -> list[dict]:
    os.makedirs(out_dir, exist_ok=True)
    return [draw_jobs(results, out_dir), draw_displaced(results, out_dir), draw_exposure(results, out_dir),
            draw_indonesia_us(results, out_dir)]


def draw_all(results: dict, out_dir: str) -> list[str]:
    return [os.path.join(out_dir, rec["file"]) for rec in draw_all_records(results, out_dir)]


def main() -> None:
    draw_all(load(), OUT)


if __name__ == "__main__":
    main()
