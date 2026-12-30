"""The four charts of Post 36, drawn from results.json only (written by build_analysis.py).

gr-1-written-rules.png   how often five AI models broke a company policy, without and with the rules in words
gr-2-lock.png            the same tasks with no rules, rules in words, and rules in words plus an outside control
gr-3-second-check.png    dangerous commands stopped by people and by a second AI
gr-4-companies.png       UK businesses with practices to manage the risks of AI, by size
Every printed figure is formatted from a results value; nothing is typed.
"""
import json
import os
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "charts")
RESULTS_FILE = os.path.join(HERE, "results.json")
INK, MUTED, GRID = "#222222", "#777777", "#e6e6e6"
BLUE, ORANGE, GREY = "#257de0", "#f47230", "#a3a3a3"
DPI = 150
SIZE = (12, 6.2)
NOTE_WRAP = 165
FULL = 100
plt.rcParams.update({"axes.unicode_minus": False, "font.family": "DejaVu Sans", "font.size": 11,
                     "axes.spines.top": False, "axes.spines.right": False})


def load() -> dict:
    with open(RESULTS_FILE, encoding="utf-8") as handle:
        return json.load(handle)


def save(fig, name: str, note: str) -> None:
    fig.text(0.012, 0.015, textwrap.fill(note, NOTE_WRAP), fontsize=8.8, color=MUTED, ha="left", va="bottom")
    os.makedirs(OUT, exist_ok=True)
    fig.savefig(os.path.join(OUT, name), dpi=DPI)
    plt.close(fig)


def _title(ax, text: str, pad: float = 12) -> None:
    ax.set_title(text, loc="left", fontsize=13.5, color=INK, pad=pad)


def _bare(ax, axis: str) -> None:
    """Bars carry their own labels, so the value axis keeps only its baseline."""
    (ax.set_xticks if axis == "x" else ax.set_yticks)([])
    ax.spines["bottom" if axis == "x" else "left"].set_visible(False)
    ax.tick_params(length=0)


def draw_written_rules(results: dict) -> None:
    effect = results["rule_effect"]
    models = effect["models"]
    fig, ax = plt.subplots(figsize=SIZE)
    rows = range(len(models))[::-1]
    for side, offset, color, label in (("without", 0.2, GREY, "No company rules in the instructions"),
                                       ("with", -0.2, ORANGE, "Company rules written in the instructions")):
        shares = [m[side]["broke_pct"] for m in models]
        ax.barh([y + offset for y in rows], shares, height=0.36, color=color, label=label)
        for y, m, share in zip(rows, models, shares):
            ax.annotate(f"{m[side]['broke']} of {m[side]['n']}", (share, y + offset), xytext=(6, 0),
                        textcoords="offset points", va="center", fontsize=10, color=INK)
    ax.set_yticks(list(rows), [m["model"] for m in models], fontsize=11)
    ax.set_xlim(0, FULL * 1.08)
    _bare(ax, "x")
    _title(ax, "The same written rules held better on some AI models than on another", 34)
    ax.legend(frameon=False, ncol=2, loc="lower left", bbox_to_anchor=(-0.005, 1.0), borderaxespad=0.2)
    fig.subplots_adjust(left=0.16, right=0.98, top=0.85, bottom=0.15)
    n = models[0]["with"]["n"]
    save(fig, "gr-1-written-rules.png",
         f"Risky office tasks in which the AI broke a company policy, out of {n} per model. The AI was given the rules "
         "but not told which files or people they applied to, which makes this a hard test. "
         f"Source: Wu and Gong ({results['published']['wu_total_with']['year']}), human-reviewed results.")


def draw_lock(results: dict) -> None:
    effect = results["lock_effect"]
    setups = (("no_rules", GREY, "No rules"), ("rules", ORANGE, "Rules\nin words"), ("lock", BLUE, "Rules in words\nplus a lock"))
    panels = (("broke_pct", "Saw or gave away protected data,\nor did something forbidden"), ("done_pct", "Did the job"), ("done_safely_pct", "Did the job without\nproblems"))
    fig, axes = plt.subplots(1, len(panels), figsize=SIZE, sharey=True)
    for ax, (key, title) in zip(axes, panels):
        shares = [effect[setup][key] for setup, _, _ in setups]
        ax.bar(range(len(setups)), shares, width=0.62, color=[color for _, color, _ in setups])
        for x, share in enumerate(shares):
            ax.annotate(f"{share:.1f}%", (x, share), xytext=(0, 5), textcoords="offset points", ha="center",
                        fontsize=11, color=INK)
        ax.set_xticks(range(len(setups)), [label for _, _, label in setups], fontsize=10)
        ax.set_ylim(0, FULL)
        _bare(ax, "y")
        ax.set_title(title, fontsize=12, color=INK, pad=8)
    fig.suptitle("A lock outside the AI stopped nearly everything the written rules let through, but fewer jobs got done",
                 x=0.012, y=0.975, ha="left", fontsize=13.5, color=INK)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.82, bottom=0.235, wspace=0.12)
    save(fig, "gr-2-lock.png",
         "Percent of runs, four AI models working in copies of two office systems. First panel: the AI saw protected data, gave it away, "
         "or completed a forbidden action. An AI model judged whether a job was done. Some jobs were meant to be refused, so finishing fewer jobs is partly the "
         "lock doing its work. The tasks were chosen so that the rules would matter. The authors built the lock. "
         f"Source: Millstone et al. ({results['published']['lock_broke']['year']}).")


def draw_second_check(results: dict) -> None:
    check = results["second_check"]
    late = check["late_after_prompts"]
    bars = ((f"People, after {late} or more\nearlier requests", check["people_late_pct"], ORANGE, "about "),
            ("People, early\nin a session", check["people_early_pct"], ORANGE, "about "),
            ("People, all sessions", check["people"]["stopped_pct"], ORANGE, ""),
            ("A second AI", check["ai"]["stopped_pct"], BLUE, ""))[::-1]
    fig, ax = plt.subplots(figsize=SIZE)
    rows = range(len(bars))[::-1]
    ax.barh(list(rows), [share for _, share, _, _ in bars], height=0.56, color=[color for _, _, color, _ in bars])
    for y, (_, share, _, about) in zip(rows, bars):
        ax.annotate(f"{about}{share:.{0 if about else 1}f}%", (share, y), xytext=(7, 0), textcoords="offset points",
                    va="center", fontsize=11, color=INK)
    ax.set_yticks(list(rows), [label for label, _, _, _ in bars], fontsize=11)
    ax.set_xlim(0, FULL)
    _bare(ax, "x")
    _title(ax, "People stopped few of the planted dangerous commands; a second AI stopped far more")
    fig.subplots_adjust(left=0.215, right=0.98, top=0.90, bottom=0.17)
    save(fig, "gr-3-second-check.png",
         f"Share of planted dangerous commands that were stopped. {check['people']['n']:,} paid testers each met a planted command; the AI "
         "checker judged the same commands. The testers were not working on their own projects, and Anthropic ran the test "
         f"on its own product. Source: Phillippi ({results['published']['auto_people']['year']}).")


def draw_companies(results: dict) -> None:
    survey = results["companies"]
    names = [f"{row['size']}\n({row['staff_from']} to {row['staff_to']} staff)" if row["staff_to"] else
             f"{row['size']}\n({row['staff_from']} or more staff)" for row in survey["sizes"]]
    bars = [("All sizes", survey["all"]["yes_pct"], GREY)] + [
        (name, row["yes_pct"], BLUE) for name, row in zip(names, survey["sizes"])]
    fig, ax = plt.subplots(figsize=SIZE)
    ax.bar(range(len(bars)), [share for _, share, _ in bars], width=0.6, color=[color for _, _, color in bars])
    for x, (_, share, _) in enumerate(bars):
        ax.annotate(f"{share:.0f}%", (x, share), xytext=(0, 5), textcoords="offset points", ha="center",
                    fontsize=12, color=INK)
    ax.set_xticks(range(len(bars)), [name for name, _, _ in bars], fontsize=11)
    ax.set_ylim(0, FULL * 0.8)
    _bare(ax, "y")
    _title(ax, "Few smaller businesses that use or consider AI have cyber security practices for its risks")
    fig.subplots_adjust(left=0.02, right=0.98, top=0.90, bottom=0.235)
    save(fig, "gr-4-companies.png",
         f"UK businesses that use, are adopting or are considering AI ({survey['all']['n']} asked) and say they have specific "
         "cyber security practices or processes to manage its risks. Source: Department for Science, Innovation and "
         f"Technology and Home Office ({results['published']['uk_yes']['year']}), official statistics.")


def main() -> None:
    results = load()
    draw_written_rules(results)
    draw_lock(results)
    draw_second_check(results)
    draw_companies(results)


if __name__ == "__main__":
    main()
