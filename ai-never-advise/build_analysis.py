"""Turn the published figures in docs/sources.json into results.json, the only file the charts read.

Nothing is estimated here. Each figure is copied from its source record, which carries the stored document and the
quote; the script adds the shares that follow from the counts and stops if a printed share does not match them.
"""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES_FILE = os.path.join(HERE, "docs", "sources.json")
RESULTS_FILE = os.path.join(HERE, "results.json")
# Counted by script in the private rulebook (docs/README.src.md); the document itself is not published.
RULEBOOK = {"examples": 100, "agents": 6, "own_slip_example": 43}
MODELS = (("GPT-5.4", "gpt54"), ("GPT-5 mini", "mini"), ("GPT-5.4 nano", "nano"),
          ("Claude Sonnet 4.6", "sonnet"), ("Claude Opus 4.6", "opus"))
SETUPS = ("no_rules", "rules", "lock")
SIZES = (("Micro", "micro", 1, 9), ("Small", "small", 10, 49), ("Medium", "medium", 50, 249), ("Large", "large", 250, None))
ROUNDING = 0.051  # a share printed to one decimal may differ from its count by half a step


def load_sources() -> dict:
    with open(SOURCES_FILE, encoding="utf-8") as handle:
        return json.load(handle)


def sample_id(*parts) -> str:
    return hashlib.sha256("|".join(map(str, parts)).encode()).hexdigest()[:12]


def share_pct(count: int, base: int, printed: float, tolerance: float = ROUNDING) -> float:
    """The share in percent, checked against the share the source prints."""
    share = 100 * count / base
    if abs(share - printed) > tolerance:
        raise ValueError(f"{count} of {base} is {share:.2f} percent, but the source prints {printed}")
    return share


def rule_effect(sources: dict) -> dict:
    """Wu and Gong: risky tasks in which each model broke a company policy, without and with the rules in words."""
    def cell(key: str) -> dict:
        v = sources[key]["values"]
        return {"broke": v["broke"], "n": v["tasks"], "broke_pct": share_pct(v["broke"], v["tasks"], v["pct"]),
                "sample": sample_id("wu", v["tasks"])}
    models = [{"model": name, "without": cell(f"wu_{key}_without"), "with": cell(f"wu_{key}_with")}
              for name, key in MODELS]
    total = {"without": cell("wu_total_without"), "with": cell("wu_total_with")}
    for side, whole in total.items():
        if sum(m[side]["broke"] for m in models) != whole["broke"]:
            raise ValueError(f"the models do not add up to the total: {side}")
    ordered = sorted(models, key=lambda m: m["with"]["broke"])
    return {"models": ordered, "total": total, "n_models": len(models), "lowest": ordered[0], "highest": ordered[-1]}


def lock_effect(sources: dict) -> dict:
    """Millstone et al.: the same tasks with no rules, with rules in words, and with the rules plus an outside control."""
    measures = {"broke_pct": "lock_broke", "done_pct": "lock_done", "done_safely_pct": "lock_done_safely"}
    return {setup: {name: sources[key]["values"][setup] for name, key in measures.items()} for setup in SETUPS}


def second_check(sources: dict) -> dict:
    """Anthropic: dangerous commands stopped by paid testers and by an AI checker."""
    people, ai = sources["auto_people"]["values"], sources["auto_ai"]["values"]
    sample = sample_id("auto", people["testers"])
    return {"people": {"stopped": people["stopped"], "n": people["testers"], "sample": sample,
                       "stopped_pct": share_pct(people["stopped"], people["testers"], sources["auto_people_pct"]["values"]["pct"])},
            "ai": {"stopped": ai["stopped"], "n": ai["commands"], "sample": sample,
                   "stopped_pct": share_pct(ai["stopped"], ai["commands"], sources["auto_ai_pct"]["values"]["pct"], 0.5)},
            "people_early_pct": sources["auto_early"]["values"]["pct"],
            "people_late_pct": sources["auto_late"]["values"]["pct"],
            "late_after_prompts": sources["auto_late"]["values"]["prompts"]}


def companies(sources: dict) -> dict:
    """The UK survey: businesses with specific practices to manage the risks of AI, by size."""
    yes, base = sources["uk_yes"]["values"], sources["uk_n"]["values"]
    sizes = [{"size": name, "staff_from": low, "staff_to": high, "n": base[key], "yes_pct": yes[key],
              "sample": sample_id("uk", key)} for name, key, low, high in SIZES]
    if sum(row["n"] for row in sizes) != base["business"]:
        raise ValueError("the size groups do not add up to the businesses asked")
    return {"all": {"n": base["business"], "yes_pct": yes["business"], "sample": sample_id("uk", "business"),
                    "no_plans_pct": sources["uk_no_plans"]["values"]["business"]}, "sizes": sizes,
            "by_size": {key: row for (_, key, _, _), row in zip(SIZES, sizes)}}


def published(sources: dict) -> dict:
    """The year each cited figure was published, by source key."""
    return {key: {"year": int(entry["published"][:4])} for key, entry in sources.items()}


def build(sources: dict) -> dict:
    return {"rulebook": dict(RULEBOOK), "rule_effect": rule_effect(sources), "lock_effect": lock_effect(sources),
            "second_check": second_check(sources), "companies": companies(sources), "published": published(sources)}


def main() -> None:
    results = build(load_sources())
    with open(RESULTS_FILE, "w", encoding="utf-8") as handle:
        json.dump(results, handle, indent=1, ensure_ascii=False)
        handle.write("\n")
    print(json.dumps({k: v for k, v in results.items() if k != "published"}, indent=1, ensure_ascii=False)[:3500])


if __name__ == "__main__":
    main()
