"""Employment by education level for Indonesia and the US (ILOSTAT EMP_TEMP_SEX_EDU_NB_A, hash-pinned, read only
through profile_data.path). Both sexes (SEX_T) only. The four aggregate levels are the ILO's own grouping; ISCED-11
level 5 is short-cycle tertiary and levels 6, 7 and 8 together are bachelor's or above. Values are thousands of
employed people. sample_report() states the sample rule, the year, the level split and what the filter dropped.
"""
import pandas as pd

import profile_data

AREAS = ("IDN", "USA")
BOTH_SEXES = "SEX_T"
DEFAULT_YEAR = 2024
TOTAL_CODE = "EDU_AGGREGATE_TOTAL"
AGGREGATE_CODES = ("EDU_AGGREGATE_LTB", "EDU_AGGREGATE_BAS", "EDU_AGGREGATE_INT", "EDU_AGGREGATE_ADV")
SHORT_CYCLE_CODE = "EDU_ISCED11_5"
BACHELOR_PLUS_CODES = ("EDU_ISCED11_6", "EDU_ISCED11_7", "EDU_ISCED11_8")
USED_CODES = AGGREGATE_CODES + (SHORT_CYCLE_CODE,) + BACHELOR_PLUS_CODES

SAMPLE_RULE = (
    "ILOSTAT EMP_TEMP_SEX_EDU_NB_A, sex SEX_T (both sexes), ref_area IDN and USA, one year (the latest in which both "
    "report the total and every level used). Denominator = EDU_AGGREGATE_TOTAL. Four aggregate levels (less than "
    "basic, basic, intermediate, advanced) as shares of the denominator; ISCED11_5 is short-cycle tertiary and "
    "ISCED11_6+7+8 (the three codes summed) is bachelor's or above. A row of the denominator or a level used, in the "
    "reported year or a later one, whose obs_value is missing is dropped and listed with its reason (a later year "
    "with such a gap is why the reported year is not the latest in the file); rows of other codes or earlier years "
    "are not part of this sample and are not reported.")
MISSING_VALUE_REASON = "missing obs_value"
N_DEFINITION = ("n = number of level rows used per area (4 aggregate levels plus ISCED-11 levels 5, 6, 7, 8 = 8); "
                "the EDU_AGGREGATE_TOTAL denominator row is not counted and is not in the sample id")


def _scope() -> pd.DataFrame:
    """Both-sexes rows for the two areas (missing values still in), read through the hash-checked path."""
    frame = pd.read_csv(profile_data.path("ilostat"))
    return frame[(frame.sex == BOTH_SEXES) & frame.ref_area.isin(AREAS)]


def load() -> pd.DataFrame:
    """Both-sexes rows for the two areas with a value; rows with a missing obs_value are dropped (and counted by
    sample_report)."""
    scope = _scope()
    return scope[scope.obs_value.notna()].reset_index(drop=True)


def _complete_years(frame: pd.DataFrame) -> dict[str, set[int]]:
    """Per area, the years in which it reports the total and every level the post uses."""
    needed = set(USED_CODES) | {TOTAL_CODE}
    complete = {}
    for area in AREAS:
        by_year = frame[frame.ref_area == area].groupby("time").classif1.agg(set)
        complete[area] = {int(year) for year, codes in by_year.items() if needed <= codes}
    return complete


def latest_common_year() -> int:
    """The most recent year in which both areas report the total and every level the post uses."""
    return max(set.intersection(*_complete_years(load()).values()))


def require_common_year(year: float) -> int:
    """`year` as an int when both areas fully report it (latest_common_year's own rule); otherwise ValueError naming
    the year and each area that does not report it (a NaN or non-whole year is named as given)."""
    complete = _complete_years(load())
    missing = [area for area in AREAS if not (year == year and float(year).is_integer() and int(year) in complete[area])]
    if missing:
        raise ValueError(f"year {year} is not fully reported (total and every level) by: {', '.join(missing)}")
    return int(year)


def level_rows(area: str, year: int) -> dict[str, float]:
    """Thousands employed by classif1 code (total and used levels) for one area and year."""
    frame = load()
    rows = frame[(frame.ref_area == area) & (frame.time == year) & frame.classif1.isin(USED_CODES + (TOTAL_CODE,))]
    return {code: float(value) for code, value in zip(rows.classif1, rows.obs_value)}


def area_shares(area: str, year: int) -> dict:
    rows = level_rows(area, year)
    total = rows[TOTAL_CODE]
    used = [f"{area}|{code}" for code in USED_CODES]
    return {
        "levels": [rows[code] / total for code in AGGREGATE_CODES],
        "short_cycle": rows[SHORT_CYCLE_CODE] / total,
        "bachelor_plus": sum(rows[code] for code in BACHELOR_PLUS_CODES) / total,
        "total_thousands": total,
        "n": len(used),
        "sample": profile_data.sid(used),
    }


def shares(year: int = DEFAULT_YEAR) -> dict:
    """Education shares of employment for IDN and USA in the given year (ValueError if either area does not fully
    report it)."""
    used_year = require_common_year(year)
    return {area: area_shares(area, used_year) for area in AREAS}


def sample_report(year: int | None = None) -> dict:
    """The sample rule, the year used, the level split, the meaning of n and every dropped row with its reason. Only
    rows that could enter the sample are reported: the denominator and level codes, in the reported year or later."""
    used_year = latest_common_year() if year is None else require_common_year(year)
    return {
        "rule": SAMPLE_RULE,
        "year": used_year,
        "split": {"denominator": TOTAL_CODE, "aggregate_levels": list(AGGREGATE_CODES),
                  "short_cycle": [SHORT_CYCLE_CODE], "bachelor_plus": list(BACHELOR_PLUS_CODES)},
        "n_definition": N_DEFINITION,
        "dropped": _dropped_rows(used_year),
    }


def _dropped_rows(year: int) -> dict:
    """Rows of the denominator and used levels with a missing obs_value, in `year` or later, each with its reason."""
    scope = _scope()
    gaps = scope[scope.obs_value.isna() & scope.classif1.isin(USED_CODES + (TOTAL_CODE,)) & (scope.time >= year)]
    rows = [{"ref_area": str(r.ref_area), "classif1": str(r.classif1), "time": int(r.time),
             "reason": MISSING_VALUE_REASON} for r in gaps.sort_values(["ref_area", "time", "classif1"]).itertuples()]
    return {"missing_obs_value": len(rows), "rows": rows}
