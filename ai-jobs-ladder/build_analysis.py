"""Builds results.json for Post 34: every quantity the post states, with its n and sample id.
The main test (do added jobs ask for more schooling than lost jobs?), its robustness variants, the totals and the
named occupations, then the displaced-worker shares, the exposure means by entry education, the Indonesia mix and the
close. Nothing here says anything about causes. Run from the post folder: python3 build_analysis.py
"""
import json
import math
import os
import re
import tempfile
from collections.abc import Iterable

import openpyxl
import pandas as pd

import displaced
import education_mix
import occupations
import profile_data

START_KEY = "oews_mb3_2019"
END_KEY = "oews_2025"
OFFICIAL_START_KEY = "oews_2019"
EARLIER_END_KEY = "oews_2022"
PANDEMIC_START_KEY = "oews_mb3_2019"
PANDEMIC_END_KEY = "oews_mb3_2020"
PANDEMIC_DROP_SHARE = 0.10
WEIGHT_CHANGE = "change"
WEIGHT_LEVEL = "level"
WEIGHT_ATTAINMENT = "attainment"
WEIGHTS = (WEIGHT_CHANGE, WEIGHT_LEVEL, WEIGHT_ATTAINMENT)
PP = 100.0
CASHIER_CODE = "41-2011"
TELEMARKETER_CODE = "41-9041"
NAMED_CODES = {"cashiers": CASHIER_CODE, "telemarketers": TELEMARKETER_CODE}
SOC_SHEET = "Sorted by SOC"
SOC_HEADER_CODE = "2018 SOC Code"
SOC_HEADER_TITLE = "2018 SOC Title"
SOC_HEADER_DIRECT = "2018 SOC Direct Match Title"
SOC_TITLES_WANTED = ("Toll Collector", "Toll Booth Operator")
RESULTS_FILE_MODE = 0o644  # the temporary file is created 0600; results.json has been 0644
RESULTS_FILE = os.path.join(profile_data.BASE, "results.json")
PANDEMIC_REASON = (f"its percentage fall in employment from {PANDEMIC_START_KEY} to {PANDEMIC_END_KEY} is in the top "
                   f"{PANDEMIC_DROP_SHARE:.0%} of the ranked occupations")
NO_ATTAINMENT_REASON = "no workers' attainment row for the code in Table 5.3"
PANDEMIC_RULE = (f"drop the occupations in the top {PANDEMIC_DROP_SHARE:.0%} of percentage falls in employment from "
                 f"{PANDEMIC_START_KEY} to {PANDEMIC_END_KEY} (counted over the {PANDEMIC_START_KEY}/{PANDEMIC_END_KEY} "
                 "shared occupations, rounded up), then rerun the main specification")

EXPOSURE_RULE = occupations.RULE_HYBRID_BRIDGE
EXPOSURE_RULE_TEXT = (f"{EXPOSURE_RULE}: the .00 row else the mean of the children for each 6-digit code, plus each OES "
                      "aggregate code whose 2018 SOC parts are all scored (unweighted mean of the parts); means are "
                      "weighted by 2025 employment (emp_end) and shown unweighted beside it")
NO_SCORE_REASON = "no exposure score under the hybrid bridge rule"
TABLE10_PATH = os.path.join(profile_data.BASE, "sources", "eloundou", "arxiv_2303.10130v5.txt")
TABLE10_HEADER = re.compile(r"Median Income\s+Emp \(000s\)")
TABLE10_ROW = re.compile(r"^\s*(?P<label>\D+?)\s+\$[\d,]+\s+[\d,]+\s+(?P<nums>(?:\d\.\d\d\s*){6})$")
TABLE10_BETA_INDEX = 2  # columns after Emp: H alpha, M alpha, H beta, M beta, H zeta, M zeta
TABLE10_APOSTROPHES = {"\u2019": "'", "\u2018": "'"}
AS_MUCH_OR_MORE = 1.0
STATUS_KEYS = dict(zip(("employed", "unemployed", "not_in_lf"), displaced.STATUS_LABELS))
GAP_TOP, GAP_BOTTOM = displaced.EDU_LABELS[-1], displaced.EDU_LABELS[0]  # bachelor's or more minus high school or less
THOUSAND = 1000.0
INTERVAL_PERCENT = 95
TENURE_CODE_SCALE = 100  # PTSD18TN has two implied decimals, so 300 is 3.00 years
INTERVAL_Z = 1.96
YEAR_DIGITS = 4
UNIVERSE_NOTE = ("the sum of the four bands (records with a positive lost weekly earnings), not BLS's published "
                 "full-time-now line; that line is full_time_now")

sid = profile_data.sid


def _with_change(frame: pd.DataFrame) -> pd.DataFrame:
    return frame.assign(change=frame.emp_end - frame.emp_start)


def _by_entry(frame: pd.DataFrame) -> dict:
    table = {}
    for level in occupations.ENTRY_ORDER:
        part = frame[frame.entry_education == level]
        table[level] = {"added": int(part.change[part.change > 0].sum()),
                        "lost": int(-part.change[part.change < 0].sum()),
                        "grew_n": int((part.change > 0).sum()),
                        "shrank_n": int((part.change < 0).sum()),
                        "unchanged_n": int((part.change == 0).sum()),
                        "n": int(len(part)),
                        "sample": sid(part.occ_code)}
    return table


def _safe_share(numerator: float, denominator: float) -> float:
    return float(numerator / denominator) if denominator else 0.0


def _shares(frame: pd.DataFrame, weight: str) -> tuple[float, float]:
    """(share among growing occupations, share among shrinking occupations) under one weighting."""
    grew, shrank = frame[frame.change > 0], frame[frame.change < 0]
    if weight == WEIGHT_CHANGE:
        added, lost = grew.change, -shrank.change
        ba_plus = frame.entry_education.isin(occupations.BA_PLUS)
        return (_safe_share(added[ba_plus[grew.index]].sum(), added.sum()),
                _safe_share(lost[ba_plus[shrank.index]].sum(), lost.sum()))
    if weight == WEIGHT_LEVEL:
        return (_safe_share(grew.emp_start[grew.entry_education.isin(occupations.BA_PLUS)].sum(), grew.emp_start.sum()),
                _safe_share(shrank.emp_start[shrank.entry_education.isin(occupations.BA_PLUS)].sum(),
                            shrank.emp_start.sum()))
    added, lost = grew.change, -shrank.change
    return (_safe_share((added * grew.ba_plus_share).sum(), added.sum()),
            _safe_share((lost * shrank.ba_plus_share).sum(), lost.sum()))


def _with_attainment(frame: pd.DataFrame) -> pd.DataFrame:
    if "ba_plus_share" in frame.columns:
        return frame
    return frame.merge(occupations.load_attainment(), on="occ_code", how="left")


def main_test(sample: occupations.Sample, weight: str = WEIGHT_CHANGE) -> dict:
    """Compare the BA_PLUS share of jobs added with the share of jobs lost across the sample's occupations."""
    if weight not in WEIGHTS:
        raise ValueError(f"unknown weight {weight!r}; expected one of {WEIGHTS}")
    frame = _with_change(sample.frame)
    missing_n, no_attainment = 0, []
    if weight == WEIGHT_ATTAINMENT:
        frame = _with_attainment(frame)
        lacking = frame[frame.ba_plus_share.isna()]
        missing_n = int(len(lacking))
        no_attainment = [{"occ_code": r.occ_code, "occ_title": r.occ_title, "emp_start": int(r.emp_start),
                          "reason": NO_ATTAINMENT_REASON} for r in lacking.itertuples()]
        frame = frame[frame.ba_plus_share.notna()].reset_index(drop=True)
    added_share, lost_share = _shares(frame, weight)
    result = {"weight": weight,
              "by_entry": _by_entry(frame),
              "added_ba_plus_share": added_share,
              "lost_ba_plus_share": lost_share,
              "gap_pp": (added_share - lost_share) * PP,
              "supports_claim": bool(added_share > lost_share),
              "jobs_added": int(frame.change[frame.change > 0].sum()),
              "jobs_lost": int(-frame.change[frame.change < 0].sum()),
              "net_change": int(frame.change.sum()),
              "unchanged_n": int((frame.change == 0).sum()),
              "n": int(len(frame)),
              "sample": sid(frame.occ_code)}
    if weight == WEIGHT_ATTAINMENT:
        result["no_attainment_n"] = missing_n
        result["no_attainment"] = no_attainment
    return result


def pandemic_fallers(main_codes: Iterable[str]) -> dict:
    """The occupations in the top PANDEMIC_DROP_SHARE of percentage falls from 2019 to 2020 (only true falls), with
    the ranking universe's sample id, rule and dropped list, and the main-sample codes outside that universe."""
    universe = occupations.shared_sample(PANDEMIC_START_KEY, PANDEMIC_END_KEY)
    frame = universe.frame
    frame = frame.assign(pct=(frame.emp_end - frame.emp_start) / frame.emp_start)
    count = math.ceil(PANDEMIC_DROP_SHARE * len(frame))
    worst = frame.sort_values(["pct", "occ_code"]).head(count)
    worst = worst[worst.pct < 0]
    return {"rule": PANDEMIC_RULE, "ranked_n": int(len(frame)), "ranked_sample": sid(frame.occ_code),
            "ranked_rule": universe.rule, "ranked_dropped": universe.dropped,
            "not_ranked_codes": sorted(set(main_codes) - set(frame.occ_code)), "dropped_n": int(len(worst)),
            "dropped": [{"occ_code": r.occ_code, "occ_title": r.occ_title, "emp_start": int(r.emp_start),
                         "emp_end": int(r.emp_end), "start_key": PANDEMIC_START_KEY, "end_key": PANDEMIC_END_KEY,
                         "pct_change": float(r.pct) * PP, "reason": PANDEMIC_REASON, "n": 1, "sample": sid([r.occ_code])}
                        for r in worst.itertuples()]}


def _variant(sample: occupations.Sample, start_key: str, end_key: str, weight: str = WEIGHT_CHANGE) -> dict:
    """One robustness variant: the main test's fields (without by_entry) plus the years and the sample's own rule and
    dropped list, so no exclusion is left out of results.json."""
    result = main_test(sample, weight)
    return {**{k: v for k, v in result.items() if k != "by_entry"}, "start_key": start_key, "end_key": end_key,
            "sample_rule": sample.rule, "sample_dropped": sample.dropped}


def robustness() -> dict:
    """Each variant of the main specification under its own key, each with supports_claim."""
    main_sample = occupations.shared_sample(START_KEY, END_KEY)
    fallers = pandemic_fallers(main_sample.frame.occ_code)
    dropped_codes = {d["occ_code"] for d in fallers["dropped"]}
    trimmed = occupations.Sample(frame=main_sample.frame[~main_sample.frame.occ_code.isin(dropped_codes)]
                                 .reset_index(drop=True), dropped=main_sample.dropped, rule=main_sample.rule)
    return {
        "official_2019_start": _variant(occupations.shared_sample(OFFICIAL_START_KEY, END_KEY),
                                        OFFICIAL_START_KEY, END_KEY),
        "end_2022": _variant(occupations.shared_sample(START_KEY, EARLIER_END_KEY), START_KEY, EARLIER_END_KEY),
        "drop_pandemic_fallers": {**_variant(trimmed, START_KEY, END_KEY), **fallers},
        "level_weight": _variant(main_sample, START_KEY, END_KEY, WEIGHT_LEVEL),
        "attainment_weight": _variant(main_sample, START_KEY, END_KEY, WEIGHT_ATTAINMENT),
    }


def reversals(main_supports: bool, variants: dict) -> list[str]:
    """Keys of the variants whose supports_claim differs from the main specification's."""
    return [key for key, value in variants.items() if value["supports_claim"] != main_supports]


def main_test_section(sample: occupations.Sample) -> dict:
    """The main test plus the names of any robustness variants that reverse it."""
    result = main_test(sample)
    return {**result, "start_key": START_KEY, "end_key": END_KEY, "sample_rule": sample.rule,
            "dropped": sample.dropped, "depends_on": reversals(result["supports_claim"], robustness())}


def _total_row(year_key: str) -> dict:
    """One file's all-occupations total as a statistic of the single 00-0000 row."""
    return {"emp": occupations.total_employment(year_key), "year_key": year_key, "n": 1,
            "sample": sid([occupations.TOTAL_CODE])}


def totals() -> dict:
    """All-occupations employment per OEWS file, each the 00-0000 row (n 1), and the MB3 2019 to 2025 change."""
    start, end = _total_row(START_KEY), _total_row(END_KEY)
    return {"oews_mb3_2019": start, "oews_2019": _total_row(OFFICIAL_START_KEY), "oews_2025": end,
            "mb3_2019_to_2025": {"change": end["emp"] - start["emp"],
                                 "pct": (end["emp"] - start["emp"]) / start["emp"] * PP,
                                 "start_key": START_KEY, "end_key": END_KEY, "n": 1,
                                 "sample": sid([occupations.TOTAL_CODE])}}


def _soc_direct_matches() -> list[dict]:
    book = openpyxl.load_workbook(profile_data.path("soc_titles"), read_only=True)
    try:
        rows = list(book[SOC_SHEET].iter_rows(values_only=True))
    finally:
        book.close()
    header = next((i for i, r in enumerate(rows) if SOC_HEADER_CODE in r), None)
    if header is None:
        raise ValueError(f"header row with {SOC_HEADER_CODE!r} not found in sheet {SOC_SHEET!r}")
    names = list(rows[header])
    wanted = (SOC_HEADER_CODE, SOC_HEADER_TITLE, SOC_HEADER_DIRECT)
    if any(name not in names for name in wanted):
        raise ValueError(f"sheet {SOC_SHEET!r} lacks one of the columns {wanted}; its header is {names}")
    code, title, direct = (names.index(name) for name in wanted)
    return [{"soc_code": str(r[code]), "soc_title": str(r[title]), "direct_match_title": str(r[direct])}
            for r in rows[header + 1:] if r[code] == CASHIER_CODE and r[direct] in SOC_TITLES_WANTED]


def named(sample: occupations.Sample) -> dict:
    frame = _with_change(sample.frame).set_index("occ_code")
    out = {}
    for name, code in NAMED_CODES.items():
        row = frame.loc[code]
        out[name] = {"occ_code": code, "emp_start": int(row.emp_start), "emp_end": int(row.emp_end),
                     "change": int(row.change), "start_key": START_KEY, "end_key": END_KEY, "n": 1,
                     "sample": sid([code])}
    out["soc_direct_matches"] = _soc_direct_matches()
    return out


def table10_human_beta(path: str) -> dict[str, float]:
    """The paper's human-rated beta by entry education (Table 10), in the table's row order, read from the text."""
    with open(path, encoding="utf-8") as handle:
        lines = handle.read().splitlines()
    start = next((i for i, line in enumerate(lines) if TABLE10_HEADER.search(line)), None)
    if start is None:
        raise ValueError(f"Table 10 header not found in {path}")
    betas: dict[str, float] = {}
    for line in lines[start + 1:]:
        match = TABLE10_ROW.match(line)
        if match is None:
            if betas:
                break
            continue
        label = match["label"].strip()
        for mark, plain in TABLE10_APOSTROPHES.items():
            label = label.replace(mark, plain)
        betas[label] = float(match["nums"].split()[TABLE10_BETA_INDEX])
    if len(betas) != len(occupations.ENTRY_ORDER) or set(betas) != set(occupations.ENTRY_ORDER):
        raise ValueError(f"Table 10 rows {list(betas)} do not match the entry-education levels")
    return betas


def _means(part: pd.DataFrame, weight: pd.Series | None = None) -> dict:
    """Mean alpha, beta, gamma of the rows; None when there are none or the weights sum to zero (never NaN)."""
    if part.empty or (weight is not None and not float(weight.sum())):
        return {column: None for column in occupations.SCORE_COLUMNS}
    if weight is None:
        return {column: float(part[column].mean()) for column in occupations.SCORE_COLUMNS}
    return {column: float((part[column] * weight).sum() / weight.sum()) for column in occupations.SCORE_COLUMNS}


def _exposure_by_level(scored: pd.DataFrame) -> dict:
    table = {}
    for level in occupations.ENTRY_ORDER:
        part = scored[scored.entry_education == level]
        table[level] = {"weighted": _means(part, part.emp_end), "unweighted": _means(part), "n": int(len(part)),
                        "sample": sid(part.occ_code)}
    return table


def _ba_plus_above_rest(by_level: dict) -> bool:
    """Every BA_PLUS level's weighted beta exceeds every other level's (levels with no scored code are skipped)."""
    scored = {k: c["weighted"]["beta"] for k, c in by_level.items() if c["weighted"]["beta"] is not None}
    top = [v for k, v in scored.items() if k in occupations.BA_PLUS]
    rest = [v for k, v in scored.items() if k not in occupations.BA_PLUS]
    return bool(top and rest and min(top) > max(rest))


def _table10_check(by_level: dict, scored: pd.DataFrame) -> dict:
    paper = table10_human_beta(TABLE10_PATH)
    build = {level: by_level[level]["unweighted"]["beta"] for level in paper}
    diff = {level: None if build[level] is None else build[level] - paper[level] for level in paper}
    compared = [abs(v) for v in diff.values() if v is not None]
    return {"paper_human_beta": paper, "build_unweighted_beta": build, "difference": diff,
            "max_abs_difference": max(compared) if compared else None, "n": int(len(scored)),
            "sample": sid(scored.occ_code)}


def exposure_section(sample: occupations.Sample) -> dict:
    """Exposure means by entry education over the shared sample's scored codes (2025 employment weights), the
    codes without a score, the weighted-beta peak level, whether BA_PLUS levels sit above the rest, and the paper's
    Table 10 beside this build's unweighted means (emitted, not asserted: task weights and employment differ)."""
    scores = occupations.exposure_scores(rule=EXPOSURE_RULE)
    merged = sample.frame.merge(scores, on="occ_code", how="left")
    scored = merged[merged.beta.notna()].reset_index(drop=True)
    lacking = merged[merged.beta.isna()]
    by_level = _exposure_by_level(scored)
    present = {k: c["weighted"]["beta"] for k, c in by_level.items() if c["weighted"]["beta"] is not None}
    return {"rule": EXPOSURE_RULE_TEXT, "start_key": START_KEY, "end_key": END_KEY, "by_level": by_level,
            "peak_level": max(present, key=present.get), "ba_plus_above_rest": _ba_plus_above_rest(by_level),
            "table10_check": _table10_check(by_level, scored), "n": int(len(scored)), "sample": sid(scored.occ_code),
            "no_score_n": int(len(lacking)), "no_score": [
                {"occ_code": r.occ_code, "occ_title": r.occ_title, "entry_education": r.entry_education,
                 "emp_end": int(r.emp_end), "reason": NO_SCORE_REASON} for r in lacking.itertuples()]}


def _status_base(group: pd.DataFrame) -> pd.DataFrame:
    """The records with a known labour-force status, the base of every status share."""
    return group[displaced.status(group.PEMLR).notna()]


def _status_cells(group: pd.DataFrame) -> dict:
    """Employed, unemployed and not-in-labour-force shares of the records with a known labour-force status."""
    base = _status_base(group)
    return {key: displaced.cell(base, lambda f, label=label: displaced.status(f.PEMLR) == label)
            for key, label in STATUS_KEYS.items()}


def _unemployed_cell(group: pd.DataFrame) -> dict:
    """Unemployed share among the labour force (employed or unemployed records)."""
    labour = group[displaced.status(group.PEMLR).isin(displaced.STATUS_LABELS[:2])]
    return displaced.cell(labour, lambda f: displaced.status(f.PEMLR) == displaced.STATUS_LABELS[1])


def _prime(d: pd.DataFrame) -> pd.DataFrame:
    """Records aged 25 to 54, by displaced.age_group."""
    return d[displaced.age_group(d.PRTAGE) == displaced.AGE_LABELS[0]]


def _as_much_or_more(f: pd.DataFrame) -> pd.Series:
    return f.ratio >= AS_MUCH_OR_MORE


def _by_education(df: pd.DataFrame) -> dict:
    long, other = _prime(displaced.long_tenured(df)), _prime(displaced.not_displaced(df))
    out = {}
    for label in displaced.EDU_LABELS:
        mine = long[displaced.edu_group(long.PEEDUCA) == label]
        theirs = other[displaced.edu_group(other.PEEDUCA) == label]
        out[label] = {"unemployed_share": {"displaced": _unemployed_cell(mine), "not_displaced": _unemployed_cell(theirs)},
                      "status": _status_cells(mine)}
    return out


def _all_tenure(df: pd.DataFrame) -> dict:
    """Every displaced worker aged 25 to 54 whatever the tenure on the lost job, by education: the unemployed share of
    the labour force and the three status shares, built as the long-tenured by_education entries are."""
    every = _prime(displaced.all_tenure(df))
    groups = displaced.edu_group(every.PEEDUCA)
    out = {}
    for label in displaced.EDU_LABELS:
        mine = every[groups == label]
        out[label] = {"unemployed_share": {"displaced": _unemployed_cell(mine)}, "status": _status_cells(mine)}
    return {"rule": displaced.ALL_TENURE_RULE, "by_education": out}


def _employed_share(f: pd.DataFrame, weight: str) -> float:
    return displaced.weighted_share(f, displaced.status(f.PEMLR) == STATUS_KEYS["employed"], weight)


def _employed_gap(group: pd.DataFrame) -> dict:
    """The employed share of GAP_TOP minus that of GAP_BOTTOM in `group`, in percentage points, each share over the
    records with a known labour-force status (as in _status_cells), its SE from paired replicates and its interval;
    the gap, SE and interval are None when either base is below displaced.MIN_BASE."""
    base = _status_base(group)
    groups = displaced.edu_group(base.PEEDUCA)
    top, bottom = base[groups == GAP_TOP], base[groups == GAP_BOTTOM]
    out = {"gap_pp": None, "se_pp": None, "ci_low_pp": None, "ci_high_pp": None, f"n_{GAP_TOP}": int(len(top)),
           f"n_{GAP_BOTTOM}": int(len(bottom)), "sample": sid(pd.concat([top.pid, bottom.pid]))}
    if min(len(top), len(bottom)) < displaced.MIN_BASE:
        return out
    gap_pp = (_employed_share(top, "w") - _employed_share(bottom, "w")) * PP
    se_pp = displaced.difference_se(top, bottom, _employed_share) * PP
    return {**out, "gap_pp": gap_pp, "se_pp": se_pp, "ci_low_pp": gap_pp - INTERVAL_Z * se_pp,
            "ci_high_pp": gap_pp + INTERVAL_Z * se_pp}


def _employed_gaps(df: pd.DataFrame) -> dict:
    """The employed-share gap among displaced workers aged 25 to 54, long-tenured and of any tenure."""
    return {"long_tenured": _employed_gap(_prime(displaced.long_tenured(df))),
            "all_tenure": _employed_gap(_prime(displaced.all_tenure(df)))}


def _by_age(df: pd.DataFrame) -> dict:
    """By age group (all education): the unemployed share of the labour force for displaced long-tenured workers
    beside those not displaced, and the displaced workers' three status shares."""
    long, other = displaced.long_tenured(df), displaced.not_displaced(df)
    mine_groups, their_groups = displaced.age_group(long.PRTAGE), displaced.age_group(other.PRTAGE)
    out = {}
    for label in displaced.AGE_LABELS:
        mine, theirs = long[mine_groups == label], other[their_groups == label]
        out[label] = {"unemployed_share": {"displaced": _unemployed_cell(mine), "not_displaced": _unemployed_cell(theirs)},
                      "status": _status_cells(mine)}
    return out


def _earnings(df: pd.DataFrame) -> dict:
    universe = displaced.earnings_universe(df)
    groups = displaced.edu_group(universe.PEEDUCA)
    return {"by_education": {label: displaced.cell(universe[groups == label], _as_much_or_more) for label in displaced.EDU_LABELS},
            "missing_education_n": int(groups.isna().sum()), "total": displaced.cell(universe, _as_much_or_more),
            "threshold": AS_MUCH_OR_MORE}


def _total(d: pd.DataFrame, weight: str) -> float:
    return float(d[weight].sum())


def _thousands(d: pd.DataFrame) -> dict:
    """One BLS Table 7 line: its weighted total in thousands with the record count and sample id of its own records."""
    return {"thousands": float(d.w.sum() / THOUSAND), "n": int(len(d)), "sample": sid(d.pid)}


def _bands(universe: pd.DataFrame) -> dict:
    """Table 7's four bands of current over lost weekly earnings, each its own statistic in thousands."""
    ratio = universe.ratio
    masks = {"at_most_0.8": ratio <= displaced.BAND_LOW, "above_0.8_below_1": (ratio > displaced.BAND_LOW) & (ratio < AS_MUCH_OR_MORE),
             "1_to_below_1.2": (ratio >= AS_MUCH_OR_MORE) & (ratio < displaced.BAND_HIGH), "1.2_or_more": ratio >= displaced.BAND_HIGH}
    return {name: _thousands(universe[mask]) for name, mask in masks.items()}


def _bls(df: pd.DataFrame) -> dict:
    """The reproduced BLS January 2026 figures: displaced and long-tenured totals, the displaced total's replicate SE,
    the long-tenured ages 25 to 54 status shares, and Table 7 (the steps into the earnings universe, its four bands and
    its as-much-or-more share)."""
    disp, long = df[df.PRDISPWK == displaced.DISPLACED], displaced.long_tenured(df)
    universe = displaced.earnings_universe(df)
    base = displaced.table7_base(long)
    full_time_now = displaced.full_time_now(base)
    prime = _prime(long)
    return {"displaced": {"thousands": float(disp.w.sum() / THOUSAND), "se_persons": displaced.replicate_se(disp, _total),
                          "n": int(len(disp)), "sample": sid(disp.pid)},
            "long_tenured": {"thousands": float(long.w.sum() / THOUSAND), "n": int(len(long)), "sample": sid(long.pid),
                             "status_25_to_54": _status_cells(prime)},
            "earnings_universe": {**_thousands(universe), "thousands_note": UNIVERSE_NOTE,
                                  "before_full_time_now": _thousands(base), "full_time_now": _thousands(full_time_now),
                                  "bands": _bands(universe), "as_much_or_more": displaced.cell(universe, _as_much_or_more)}}


def _whole_years(threshold: int) -> int:
    """The tenure threshold (PTSD18TN code units) in years; ValueError when it is not a whole number of years."""
    years, remainder = divmod(threshold, TENURE_CODE_SCALE)
    if remainder:
        raise ValueError(f"long-tenure threshold {threshold} is not a whole number of years (scale {TENURE_CODE_SCALE})")
    return years


def definitions() -> dict:
    """The age span and tenure threshold the displaced tables use, read from displaced's constants."""
    return {"age_prime": {"from": displaced.AGE_PRIME[0], "to": displaced.AGE_PRIME[1]},
            "long_tenure_years": _whole_years(displaced.LONG_TENURE_MIN)}


def interval() -> dict:
    """The whisker level (`level_pct`, a percent) and its z."""
    return {"level_pct": INTERVAL_PERCENT, "z": INTERVAL_Z}


def displaced_section() -> dict:
    """Displaced long-tenured workers: status and unemployment by education (ages 25 to 54) and by age, the same by
    education for displaced workers of any tenure, the employed-share gap by education in both universes, the earnings
    comparison, the reproduced BLS figures and the exclusions, each share built with displaced.cell()."""
    df = displaced.load_cps()
    return {"by_education": _by_education(df), "all_tenure": _all_tenure(df), "employed_gap": _employed_gaps(df),
            "by_age": _by_age(df), "earnings": _earnings(df), "bls": _bls(df),
            "exclusions": displaced.exclusion_report(df), "min_base": displaced.MIN_BASE, "interval": interval(),
            **definitions()}


def _year(key: str) -> int:
    return int(key[-YEAR_DIGITS:])


def close_section(totals_section: dict) -> dict:
    """The all-occupation change from the start to the end year, reusing the totals section's values."""
    return {"total_change": totals_section["mb3_2019_to_2025"], "start_year": _year(START_KEY),
            "end_year": _year(END_KEY)}


def education_section() -> dict:
    """Task 4's shares for the latest year both areas report, with the year and the sample report."""
    year = education_mix.latest_common_year()
    return {**education_mix.shares(year), "year": year, "sample_report": education_mix.sample_report(year)}


def write_results(results: dict, path: str) -> None:
    """Serialise first (a NaN or other non-JSON value raises before anything is written), then replace the file whole."""
    text = json.dumps(results, indent=2, ensure_ascii=False, allow_nan=False)
    handle = tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=os.path.dirname(path) or ".", delete=False)
    try:
        with handle:
            handle.write(text)
        os.chmod(handle.name, RESULTS_FILE_MODE)
        os.replace(handle.name, path)
    except BaseException:
        if os.path.exists(handle.name):
            os.unlink(handle.name)
        raise


def main(path: str = RESULTS_FILE) -> None:
    sample = occupations.shared_sample(START_KEY, END_KEY)
    totals_section = totals()
    results = {"main_test": main_test_section(sample), "robustness": robustness(), "totals": totals_section,
               "named": named(sample), "displaced": displaced_section(), "exposure": exposure_section(sample),
               "education_mix": education_section(), "close": close_section(totals_section)}
    write_results(results, path)
    shown = {k: v for k, v in results["main_test"].items() if k not in ("by_entry", "dropped")}
    print(json.dumps(shown, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
