"""The four charts of Post 33, drawn from results.json only (written by build_analysis.py).

wc-1-income-by-temperature.png     GDP per person against average temperature, Indonesia marked
wc-2-hours-by-temperature.png      weekly hours worked against average temperature, with the fitted line
wc-3-output-per-hour.png           GDP per hour worked against average temperature
wc-4-gap-split.png                 the warm group relative to the cold group, part by part
Every printed figure is formatted from a results key; nothing is typed.
"""
import json
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "charts")
INK, MUTED, ACCENT, LIGHT = "#222222", "#777777", "#c0392b", "#bbbbbb"
plt.rcParams.update({"axes.unicode_minus": False, "font.family": "DejaVu Sans", "font.size": 11,
                     "axes.spines.top": False, "axes.spines.right": False})


def load() -> dict:
    with open(os.path.join(HERE, "results.json"), encoding="utf-8") as f:
        return json.load(f)


def save(fig, name: str, note: str) -> None:
    fig.text(0.01, 0.01, note, fontsize=8.5, color=MUTED, ha="left", va="bottom", wrap=True)
    fig.savefig(os.path.join(OUT, name), dpi=150)
    plt.close(fig)


def scatter(ax, r: dict, key: str) -> None:
    cs = r["countries"]
    focus = r["focus"]
    colors = [ACCENT if c["temp"] == focus["temp"] and c["year"] == focus["year"] else LIGHT for c in cs]
    sizes = [70 if col == ACCENT else 28 for col in colors]
    ax.scatter([c["temp"] for c in cs], [c[key] for c in cs], c=colors, s=sizes, edgecolors="none", zorder=2)
    ax.annotate("Indonesia", (focus["temp"], focus[key]), textcoords="offset points", xytext=(-12, 10),
                ha="right", fontsize=10, color=ACCENT)
    ax.set_xlabel(f"Average temperature, {r['sample']['normals_from']} to {r['sample']['normals_to']}, degrees C")


def income(r: dict) -> None:
    fig, ax = plt.subplots(figsize=(12, 5.6))
    scatter(ax, r, "gdp_pc")
    ax.set_yscale("log")
    ax.set_ylabel("GDP per person, constant international dollars at PPP (log scale)")
    ax.set_title(f"The familiar pattern: warmer countries are poorer (correlation on the log scale minus "
                 f"{abs(r['pattern']['corr']):.2f})",
                 loc="left", fontsize=14, color=INK)
    fig.subplots_adjust(left=0.08, right=0.98, top=0.9, bottom=0.2)
    save(fig, "wc-1-income-by-temperature.png",
         "World Bank (GDP per capita at purchasing power parity); CRU CY, University of East Anglia (country "
         "average temperature, area-weighted). Each dot is a country in the post's sample, in the survey year used.")


def hours(r: dict) -> None:
    h = r["hours"]
    fig, ax = plt.subplots(figsize=(12, 5.6))
    scatter(ax, r, "hours")
    xs = [min(c["temp"] for c in r["countries"]), max(c["temp"] for c in r["countries"])]
    mx = sum(c["temp"] for c in r["countries"]) / len(r["countries"])
    my = sum(c["hours"] for c in r["countries"]) / len(r["countries"])
    ax.plot(xs, [my + h["slope"] * (x - mx) for x in xs], color=INK, lw=1.6)
    ax.set_ylabel("Weekly hours actually worked per employed person")
    ax.set_title(f"Warmer countries work longer weeks: about {h['per10']:.1f} more hours a week per {h['per_degrees']} degrees",
                 loc="left", fontsize=14, color=INK)
    fig.subplots_adjust(left=0.08, right=0.98, top=0.9, bottom=0.2)
    save(fig, "wc-2-hours-by-temperature.png",
         "ILOSTAT, labour force surveys (hours actually worked, both sexes, the whole economy); CRU CY, University "
         "of East Anglia (temperature). The line is a straight-line fit.")


def per_hour(r: dict) -> None:
    fig, ax = plt.subplots(figsize=(12, 5.6))
    scatter(ax, r, "gdp_per_hour")
    ax.set_yscale("log")
    ax.set_ylabel("GDP per hour worked, constant international\ndollars at PPP (log scale)")
    ax.set_title("What does fall with temperature: GDP per hour worked", loc="left", fontsize=14, color=INK)
    fig.subplots_adjust(left=0.08, right=0.98, top=0.9, bottom=0.2)
    save(fig, "wc-3-output-per-hour.png",
         "The author's calculation: GDP per person divided by the working-age share, the employment ratio and annual "
         f"hours ({r['sample']['weeks']} weeks of the surveyed weekly hours). Sources: World Bank, ILOSTAT and CRU CY "
         "(University of East Anglia).")


def gap(r: dict) -> None:
    s = r["split"]
    rows = (("GDP per person", s["gdp_pc"]), (f"Share aged {r['sample']['age_from']} and over", s["working_age_share"]),
            ("Share of them employed", s["employed_share"]), ("Hours per worker", s["annual_hours"]),
            ("GDP per hour worked", s["gdp_per_hour"]))
    fig, ax = plt.subplots(figsize=(12, 5.6))
    ys = list(range(len(rows)))[::-1]
    for y, (name, v) in zip(ys, rows):
        color = INK if name == rows[0][0] else (ACCENT if v["ratio"] > 1 else MUTED)
        ax.barh(y, v["ratio"], color=color, height=0.55)
        ax.annotate(f"{v['ratio']:.2f}", (v["ratio"], y), xytext=(6, 0), textcoords="offset points",
                    va="center", fontsize=10.5, bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.0})
    ax.axvline(1, color=INK, lw=0.8, ls=":")
    ax.set_yticks(ys, [name for name, _ in rows])
    ax.set_xlabel("The warm group's level as a ratio of the cold group's (dotted line: the same level)")
    ax.set_title("Workers in warm countries put in more hours; the gap is in what an hour yields", loc="left",
                 fontsize=14, color=INK)
    fig.subplots_adjust(left=0.2, right=0.96, top=0.9, bottom=0.2)
    save(fig, "wc-4-gap-split.png",
         f"Geometric means by group: the warm group is the countries averaging {s['warm_bound']:.1f} degrees C or "
         f"more, the cold group those averaging {s['cold_bound']:.1f} degrees C or less. The other bars multiply "
         "together to GDP per person. Sources: World Bank, ILOSTAT and CRU CY (University of East Anglia).")


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    r = load()
    income(r)
    hours(r)
    per_hour(r)
    gap(r)


if __name__ == "__main__":
    main()
