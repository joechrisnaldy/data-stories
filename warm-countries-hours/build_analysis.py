"""Post 33: do people in warm countries really chill? Writes results.json, every quantity the post states.

The sample comes from profile_data.py's one rule; the split and the slope from model.py (tests: test_model.py). Run
from the post folder: python3 build_analysis.py
"""
import hashlib
import json
import math
import os

import pandas as pd

import profile_data as pdata
from model import gap_split, ols_slope, parts

BASE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(BASE, "results.json")
WEEKS = 52              # weeks a year; the same for every country, so it cancels in every gap
GROUPS = 4              # warm and cold are the warmest and coldest quarter of the sample by temperature
ALT_GROUPS = 3          # robustness: thirds
LARGEST = 10            # robustness: drop the sample's largest countries by land area
FOCUS = "IDN"           # Indonesia, marked on the charts
PER_DEGREES = 10        # the hours slope is also stated per this many degrees
UNNOTED = ("SGP",)      # robustness: Singapore's chosen 2020 row lacks the notes its usual-hours years carry


def sid(codes) -> str:
    return hashlib.sha256(",".join(sorted(codes)).encode()).hexdigest()[:12]


def stat(d: pd.DataFrame) -> dict:
    return {"n": len(d), "sample": sid(d["ref_area"])}


def with_parts(d: pd.DataFrame) -> pd.DataFrame:
    p = [parts(r.gdp_pc, r.young_pct, r.emp_ratio, r.hours, WEEKS) for r in d.itertuples()]
    return d.assign(gdp_per_hour=[x.gdp_per_hour for x in p], parts=p)


def hours_test(d: pd.DataFrame) -> dict:
    s = ols_slope(list(d["temp"]), list(d["hours"]))
    return {**stat(d), "slope": round(s.slope, 4), "low": round(s.low, 4), "high": round(s.high, 4),
            "per_degrees": PER_DEGREES, "per10": round(PER_DEGREES * s.slope, 4),
            "corr": round(d["hours"].corr(d["temp"]), 4)}


def groups(d: pd.DataFrame, k: int) -> pd.DataFrame:
    return d.assign(group=pd.qcut(d["temp"], k, labels=False))


def bounds(g: pd.DataFrame, k: int) -> dict:
    """One-decimal temperatures that split the groups exactly: the cold group is every country averaging at most
    cold_bound degrees (rounded up), the warm group every country averaging at least warm_bound (rounded down)."""
    cold_max, next_min = g.loc[g["group"] == 0, "temp"].max(), g.loc[g["group"] == 1, "temp"].min()
    warm_min, prev_max = g.loc[g["group"] == k - 1, "temp"].min(), g.loc[g["group"] == k - 2, "temp"].max()
    cold_bound, warm_bound = math.ceil(cold_max * 10) / 10, math.floor(warm_min * 10) / 10
    if not (cold_bound < next_min and warm_bound > prev_max):
        raise ValueError(f"no one-decimal temperature separates the groups: {cold_max}, {next_min}, {prev_max}, {warm_min}")
    return {"cold_bound": cold_bound, "warm_bound": warm_bound}


def split(d: pd.DataFrame, k: int, weighted: bool = False) -> dict:
    g = groups(d, k)
    warm, cold = g[g["group"] == k - 1], g[g["group"] == 0]
    w = (list(warm["population"]), list(cold["population"])) if weighted else (None, None)
    gap = gap_split(list(warm["parts"]), list(cold["parts"]), *w)
    total = gap["gdp_pc"]
    out = {"n_warm": len(warm), "n_cold": len(cold), **stat(pd.concat([warm, cold])),
           "warm_min_temp": round(warm["temp"].min(), 4), "cold_max_temp": round(cold["temp"].max(), 4)}
    for key, v in gap.items():
        r = math.exp(v)
        out[key] = {"log_gap": round(v, 4), "ratio": round(r, 4), "pct_of_gap": round(100 * v / total, 4),
                    "pct_of_gap_abs": round(abs(100 * v / total), 4), "pct_more": round(max(0.0, 100 * (r - 1)), 4),
                    "pct_less": round(max(0.0, 100 * (1 - r)), 4)}
    return out


def quarters(d: pd.DataFrame) -> list:
    g = groups(d, GROUPS)
    out = []
    for q, part in g.groupby("group"):
        out.append({**stat(part), "group": int(q) + 1, "temp_min": round(part["temp"].min(), 4),
                    "temp_max": round(part["temp"].max(), 4), "hours": round(part["hours"].mean(), 4),
                    "gdp_pc": round(math.exp(part["gdp_pc"].apply(math.log).mean()), 2),
                    "gdp_per_hour": round(math.exp(part["gdp_per_hour"].apply(math.log).mean()), 4)})
    return out


def robustness(d: pd.DataFrame) -> dict:
    land = pdata.wb("land", "land").sort_values("time").drop_duplicates("ref_area", keep="last")
    big = set(d.merge(land, on="ref_area").nlargest(LARGEST, "land")["ref_area"])
    main = d[d["hours_note"].astype(str).str.contains("T11:142")]
    doubtful = pdata.whole_number_years(d) | set(UNNOTED)
    return {"main_job": hours_test(main), "without_largest": hours_test(d[~d["ref_area"].isin(big)]),
            "without_doubtful": hours_test(d[~d["ref_area"].isin(doubtful)]), "doubtful": sorted(doubtful),
            "largest": sorted(big), "largest_n": LARGEST, "thirds": split(d, ALT_GROUPS), "weighted": split(d, GROUPS, weighted=True)}


def focus(d: pd.DataFrame) -> dict:
    r = d[d["ref_area"] == FOCUS].iloc[0]
    rank = int((d["temp"] > r["temp"]).sum()) + 1
    return {"year": int(r["time"]), "hours": round(r["hours"], 4), "emp_ratio": round(r["emp_ratio"], 4),
            "gdp_pc": round(r["gdp_pc"], 2), "temp": round(r["temp"], 4), "gdp_per_hour": round(r["gdp_per_hour"], 4),
            "temp_rank": rank}


def main() -> None:
    kept, dropped = pdata.sample()
    d = with_parts(kept)
    pattern = {**stat(d), "corr": round(d["gdp_pc"].apply(math.log).corr(d["temp"]), 4)}
    per_hour = {**stat(d), "corr": round(d["gdp_per_hour"].apply(math.log).corr(d["temp"]), 4)}
    results = {
        "sample": {**stat(d), "first_year": pdata.YEARS[0], "last_year": pdata.YEARS[1], "dropped": dropped,
                   "years": {str(k): int(v) for k, v in d["time"].value_counts().sort_index().items()},
                   "normals_from": pdata.NORMALS[0], "normals_to": pdata.NORMALS[1], "weeks": WEEKS,
                   "age_from": pdata.AGE_FROM, "groups": GROUPS, "alt_groups": ALT_GROUPS,
                   "pandemic_from": pdata.PANDEMIC[0], "pandemic_to": pdata.PANDEMIC[-1], "rise_pp": pdata.RISE_PP,
                   "age_coverage_n": int(d["emp_source_note"].apply(pdata.other_age_range).sum())},
        "pattern": pattern, "hours": hours_test(d), "per_hour": per_hour, "quarters": quarters(d),
        "split": {**split(d, GROUPS), **bounds(groups(d, GROUPS), GROUPS)}, "robust": robustness(d), "focus": focus(d),
        "quarter_hours_gap": round(quarters(d)[-1]["hours"] - quarters(d)[0]["hours"], 4),
        "countries": [{"code": r.ref_area, "year": int(r.time), "temp": round(r.temp, 4), "hours": r.hours,
                       "gdp_pc": round(r.gdp_pc, 2), "gdp_per_hour": round(r.gdp_per_hour, 4)}
                      for r in d.sort_values("ref_area").itertuples()],
    }
    with open(RESULTS, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=1)
        f.write("\n")


if __name__ == "__main__":
    main()
