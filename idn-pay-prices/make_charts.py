"""The four charts of Post 35, drawn from results.json only (written by build_analysis.py).

ip-1-real-pay.png            average and median pay after inflation, index, broken where the pay survey breaks
ip-2-rice.png                kilograms of rice a month's mean pay buys, two sources never joined
ip-3-petrol-electricity.png  litres of petrol and kWh a month's mean pay buys
ip-4-scenarios.png           units lost under each price scenario, at flat pay and after a typical raise
Every printed figure is formatted from a results value; nothing is typed, except the product names in NAMES.
Each draw_* function returns a record {"file", "texts", "prose"} for the gate's chart checks: texts holds
everything a reader sees except the numeric tick labels matplotlib computes, prose is the non-tick strings.
"""
import json
import os
import re
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.text import Text  # noqa: E402
from matplotlib.ticker import MultipleLocator  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "charts")
RESULTS_FILE = os.path.join(HERE, "results.json")
CHART_FILES = ("ip-1-real-pay.png", "ip-2-rice.png", "ip-3-petrol-electricity.png", "ip-4-scenarios.png")
NAMES = ("RON 88", "RON 90", "1,300 VA", "CC BY-NC-SA 4.0")
INK, MUTED, GRID, BAND = "#222222", "#777777", "#e6e6e6", "#eeeeee"
BLUE, ORANGE = "#257de0", "#f47230"
STAT_COLORS = {"mean": BLUE, "median": ORANGE}
STAT_NAMES = {"mean": "Average", "median": "Median"}
SURVEY_NOTE = ("Dashed lines mark years when the ILO flags a break in the pay series (methodology revised); the shaded "
               "year is a jump it does not flag. Dotted stretches cross one of these, so part of the change there may "
               "be the survey, not pay.")
SOURCE_COLORS = {"fao": ORANGE, "pihps": BLUE}
DPI = 150
WIDE = (12, 6.1)
PANELS = (13, 6.3)
SCENARIO_SIZE = (12, 6.6)
LABEL_WRAP = 44
SWITCH_TOP = 0.84  # the fuel switch rule stops under the break labels
LOSS_TICK = 5
NUMERIC_TICK = re.compile(r"^[\d,.%]+$")
plt.rcParams.update({"axes.unicode_minus": False, "font.family": "DejaVu Sans", "font.size": 11,
                     "axes.spines.top": False, "axes.spines.right": False})


def load() -> dict:
    with open(RESULTS_FILE, encoding="utf-8") as handle:
        return json.load(handle)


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


def _title(ax, text: str) -> None:
    ax.set_title(text, loc="left", fontsize=13.5, color=INK, pad=10)


def _year_axis(ax, first: int, last: int, room: float, step: int = 2) -> None:
    ax.set_xlim(first - 0.6, last + room)
    ax.set_xticks(range(first, last + 1, step))
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def _label(ax, text: str, xy: tuple, offset: tuple, ha: str = "left", va: str = "center") -> None:
    ax.annotate(text, xy, xytext=offset, textcoords="offset points", ha=ha, va=va, fontsize=10, color=INK)


def _mark_breaks(ax, real_pay: dict, first: int, last: int) -> None:
    """The breaks of the pay survey inside the plotted years: ILO flags as dashed lines, the step as a band."""
    along = ax.get_xaxis_transform()
    style = {"transform": along, "va": "top", "fontsize": 9, "color": INK}
    for year in real_pay["flagged_breaks"]:
        if first < year <= last:
            ax.axvline(year - 0.5, color=MUTED, linestyle="--", linewidth=1.2, gid="break", zorder=1)
            ax.text(year - 0.38, 0.98, f"ILO flags a\nbreak, {year}", ha="left", **style)
    step = real_pay["step_year"]
    if first <= step <= last:
        ax.axvspan(step - 0.5, step + 0.5, color=BAND, gid="step", zorder=0)
        ax.text(step, 0.98, f"Jump in {step},\nno ILO flag", ha="center", **style)


def _survey_line(ax, values: dict[int, float], segments: list[list[int]], color: str,
                 marker: str | None = None) -> None:
    """Solid inside a segment of the pay survey, a dotted connector across a break, a lone marker for a year in no
    segment or alone in one; marker, if given, marks every point."""
    groups = [[year for year in values if start <= year <= end] for start, end in segments]
    groups = [group for group in groups if group]
    lone = [[year] for year in values if not any(year in group for group in groups)]
    ordered = sorted(groups + lone)
    for group in ordered:
        style = {"linestyle": "-", "linewidth": 2, "marker": marker, "markersize": 5} if len(group) > 1 else {
            "linestyle": "None", "marker": "o", "markersize": 5 if marker else 8}
        ax.plot(group, [values[year] for year in group], color=color, gid="data", **style)
    for before, after in zip(ordered, ordered[1:]):
        ends = [before[-1], after[0]]
        ax.plot(ends, [values[year] for year in ends], color=color, linestyle=":", linewidth=1.4, gid="connector")


def _no_clear_direction(change: dict) -> str:
    """The words for a figure whose versions disagree on the direction; raises if they come to agree."""
    if change["sign_stable"]:
        raise ValueError("the versions now agree on a direction: reword the note")
    return "has no clear direction"


def draw_real_pay(results: dict, out_dir: str) -> dict:
    real = results["real_pay"]
    series = {stat: real[stat]["series"] for stat in STAT_COLORS}
    first, last = series["mean"][0]["year"], series["mean"][-1]["year"]
    fig, ax = plt.subplots(figsize=WIDE)
    for stat, rows in series.items():
        index = {row["year"]: row["index"] for row in rows}
        _survey_line(ax, index, real["segments"], STAT_COLORS[stat])
        _label(ax, STAT_NAMES[stat], (last, index[last]), (7, 0))
    values = [row["index"] for rows in series.values() for row in rows]
    ax.set_ylim(min(values) - 8, max(values) + 18)
    _year_axis(ax, first, last, room=2.2)
    _mark_breaks(ax, real, first, last)
    base = series["mean"][0]["index"]
    _title(ax, f"Average and median monthly pay of Indonesian employees after inflation, {first} = {base:,.0f}")
    fig.subplots_adjust(left=0.06, right=0.97, top=0.92, bottom=0.21)
    mixed = " and ".join(str(year) for year in real["pooled_years"])
    note = (f"Monthly earnings of employees, mean and median, divided by consumer prices. {SURVEY_NOTE} The values "
            f"for {mixed} each mix a survey round from before the break with one after it. Over the solid stretches "
            f"alone, average pay {_no_clear_direction(real['mean']['within_segments_range'])}. The median often "
            "sits on round amounts. The vertical axis does not start at zero. Sources: ILOSTAT (International "
            "Labour Organization); Bank Indonesia, SEKI (source Badan Pusat Statistik).")
    return save(fig, CHART_FILES[0], note, out_dir)


def _rice_line(ax, source: str, rows: list[dict], segments: list[list[int]]) -> dict[int, float]:
    """One source's kilograms by year; years without pay are not in the line."""
    kilograms = {row["year"]: row["kg_mean"] for row in rows if "kg_mean" in row}
    _survey_line(ax, kilograms, segments, SOURCE_COLORS[source], marker="o")
    return kilograms


def draw_rice(results: dict, out_dir: str) -> dict:
    fig, ax = plt.subplots(figsize=WIDE)
    real = results["real_pay"]
    fao = _rice_line(ax, "fao", results["rice"]["fao"]["series"], real["segments"])
    pihps = _rice_line(ax, "pihps", results["rice"]["pihps"]["series"], real["segments"])
    first, last = min(fao), max(pihps)
    ax.set_ylim(0, max([*fao.values(), *pihps.values()]) * 1.3)
    _year_axis(ax, first, last, room=1.2)
    _mark_breaks(ax, real, first, last)
    for year in (first, real["step_year"] + 1):
        _label(ax, f"{fao[year]:,.0f}", (year, fao[year]), (0, 9), ha="center", va="bottom")
    _label(ax, f"{fao[max(fao)]:,.0f}", (max(fao), fao[max(fao)]), (0, -9), ha="center", va="top")
    _label(ax, f"{pihps[min(pihps)]:,.0f}", (min(pihps), pihps[min(pihps)]), (0, 9), ha="center", va="bottom")
    _label(ax, f"{pihps[last]:,.0f}", (last, pihps[last]), (8, 0))
    ax.text(first + 3, min(fao.values()) - 24, "At FAO GIEWS prices", ha="center", va="top", fontsize=10.5, color=INK)
    # above its first three years, the clear room between the step band and the next break rule
    ax.text(min(pihps) + 0.5, max(list(pihps.values())[:3]) + 16, "At Bank Indonesia PIHPS prices", ha="center",
            va="bottom", fontsize=10.5, color=INK)
    ax.set_ylabel("Kilograms a month")
    _title(ax, "Kilograms of rice a month's average pay buys in Indonesia")
    fig.subplots_adjust(left=0.07, right=0.97, top=0.92, bottom=0.21)
    note = (f"Mean monthly pay of employees divided by the year's average rice price ({first} from February). The "
            "two price series cover different baskets of markets, so read each line only against itself; the FAO "
            f"series changes its basis after {max(fao)}, so its line stops there. {SURVEY_NOTE} Sources: ILOSTAT "
            "(International Labour Organization); FAO GIEWS FPMA (source Badan Pusat Statistik, CC BY-NC-SA 4.0); "
            "Bank Indonesia PIHPS.")
    return save(fig, CHART_FILES[1], note, out_dir)


def _units_panel(ax, real_pay: dict, rows: list[dict], key: str, title: str) -> None:
    values = {row["year"]: row[key] for row in rows}
    first, last = min(values), max(values)
    _survey_line(ax, values, real_pay["segments"], BLUE, marker="o")
    ax.set_ylim(0, max(values.values()) * 1.3)
    _year_axis(ax, first, last, room=0.9, step=3)
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}")
    _mark_breaks(ax, real_pay, first, last)
    for year in (first, real_pay["step_year"] + 1, last):
        _label(ax, f"{values[year]:,.0f}", (year, values[year]), (0, -10), ha="center", va="top")
    _title(ax, title)


def _mark_switch(ax, year: int) -> None:
    ax.axvline(year - 0.5, ymax=SWITCH_TOP, color=INK, linestyle="-.", linewidth=1, gid="switch", zorder=1)
    along = ax.get_xaxis_transform()
    ax.text(year - 0.65, 0.05, "Premium\n(RON 88)", transform=along, ha="right", va="bottom", fontsize=9, color=INK)
    ax.text(year - 0.35, 0.05, f"From {year}: Pertalite (RON 90)", transform=along, ha="left", va="bottom",
            fontsize=9, color=INK)


def draw_petrol_electricity(results: dict, out_dir: str) -> dict:
    energy, real = results["energy"], results["real_pay"]
    fig, (left, right) = plt.subplots(1, 2, figsize=PANELS)
    _units_panel(left, real, energy["petrol"]["series"], "litres_mean",
                 "Litres of petrol a month's average pay buys in Indonesia")
    _mark_switch(left, energy["petrol"]["fuel_switch_year"])
    _units_panel(right, real, energy["electricity"]["series"], "kwh_mean",
                 "kWh a month's average pay buys at the 1,300 VA home tariff")
    fig.subplots_adjust(left=0.045, right=0.985, top=0.92, bottom=0.235, wspace=0.14)
    note = ("Mean monthly pay of employees divided by the price. Petrol is the best-selling petrol grade each year: "
            "Premium at the government price outside Java, Madura and Bali, then Pertalite at the Jakarta price (the "
            f"lowest tier) until one national price from {energy['petrol']['national_price_from']}. Electricity is the "
            f"non-subsidised 1,300 VA household tariff; the first two years are rounded to the nearest ten kWh. "
            f"{SURVEY_NOTE} Sources: ILOSTAT (International Labour Organization); the energy ministry's Handbook of "
            "Energy and Economic Statistics of Indonesia (fuel sales); price decisions and price lists of the "
            "government and Pertamina, and news reports of them; tariff publications of the energy ministry and PLN.")
    return save(fig, CHART_FILES[2], note, out_dir)


def _scenario_bars(ax, scenarios: list[dict], key: str, offset: float, color: str, label: str) -> None:
    """One bar a scenario; a scenario that stops being a loss raises KeyError instead of drawing backwards."""
    ys = [len(scenarios) - 1 - i + offset for i in range(len(scenarios))]
    losses = [scenario[key]["fall_pct"] for scenario in scenarios]
    ax.barh(ys, losses, height=0.36, color=color, label=label)
    for y, loss in zip(ys, losses):
        _label(ax, f"{loss:.1f}%", (loss, y), (5, 0))


def _scenario_label(scenario: dict) -> str:
    """What happens, the price it leads to where there is one, the rise it assumes, and whose scenario it is."""
    price = f", Rp{scenario['price_to']:,.0f}" if scenario["price_to"] else ""
    what = f"{scenario['label']}{price} (+{scenario['price_rise_pct']:g}%)"
    return f"{textwrap.fill(what, LABEL_WRAP)}\n{scenario['maker']}"


def _scenario_note(results: dict) -> str:
    raised, span = results["raises"]["mean"], results["span"]
    since, recent = results["real_pay"]["segments"][-2][0], raised["since_2017"]
    return ("None of these is a forecast: the petrol prices come from one expert's proposal, not a decision, and "
            f"the rice rises are a World Bank what-if. The {results['scenario_year']} average takes each step from "
            f"the first of its month. A typical year's raise is {raised['rise_pct']:.1f}%, the median yearly change "
            f"in average pay before inflation, {span['first_pay_year']} to {span['last_pay_year']}, leaving out "
            f"every step that touches a survey break (n = {raised['n']}); since {since} it is "
            f"{recent['rise_pct']:.1f}% (n = {recent['n']}). Sources: the petrol proposal as reported by OWRITE and "
            "Bloomberg Technoz; World Bank, Indonesia Economic Prospects; ILOSTAT (International Labour "
            "Organization).")


def draw_scenarios(results: dict, out_dir: str) -> dict:
    scenarios = results["scenarios"]
    fig, ax = plt.subplots(figsize=SCENARIO_SIZE)
    _scenario_bars(ax, scenarios, "flat_pay", 0.2, BLUE, "If pay stays flat")
    _scenario_bars(ax, scenarios, "with_typical_raise", -0.2, ORANGE, "After a typical year's raise")
    names = [_scenario_label(scenario) for scenario in scenarios]
    ax.set_yticks(range(len(scenarios))[::-1], names, fontsize=10)
    ax.set_xlim(0, max(s["flat_pay"]["fall_pct"] for s in scenarios) * 1.12)
    ax.xaxis.set_major_locator(MultipleLocator(LOSS_TICK))
    ax.xaxis.set_major_formatter(lambda v, _: f"{v:.0f}%")
    ax.set_xlabel("Percent fewer litres or kilograms")
    ax.set_title("If these price rises happened: how much less petrol or rice\n"
                 "a month's average pay in Indonesia would buy",
                 loc="left", fontsize=13.5, color=INK, pad=32)
    ax.legend(frameon=False, ncol=2, loc="lower left", bbox_to_anchor=(0, 1.0), borderaxespad=0.2)
    fig.subplots_adjust(left=0.31, right=0.97, top=0.84, bottom=0.215)
    return save(fig, CHART_FILES[3], _scenario_note(results), out_dir)


def draw_all_records(results: dict, out_dir: str) -> list[dict]:
    os.makedirs(out_dir, exist_ok=True)
    return [draw_real_pay(results, out_dir), draw_rice(results, out_dir),
            draw_petrol_electricity(results, out_dir), draw_scenarios(results, out_dir)]


def draw_all(results: dict, out_dir: str) -> list[str]:
    return [os.path.join(out_dir, record["file"]) for record in draw_all_records(results, out_dir)]


def main() -> None:
    draw_all(load(), OUT)


if __name__ == "__main__":
    main()
