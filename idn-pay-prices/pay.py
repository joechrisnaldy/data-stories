"""ILOSTAT pay of employees (mean and median, nominal rupiah a month), real pay and the typical raise."""
import functools
from collections.abc import Iterable

import pandas as pd

import cpi
import profile_data
import windows

FIRST_YEAR, LAST_YEAR = 2004, 2024
TOTAL_SEX = "SEX_T"
BREAK_STATUS = "B"
ANNUAL_KEYS = {"mean": "ilostat_EAR_EMTA_SEX_NB_A_IDN", "median": "ilostat_EAR_EMTM_SEX_NB_A_IDN"}
ROUND_KEY = "ilostat_EAR_EMTA_SEX_NB_Q_IDN"
ROUND_MONTHS = {1: 2, 3: 8}  # quarter to survey month: February and August
MAIN_DEFLATOR = "seki_a"
EXTRA_WINDOWS = ((2004, 2015), (2015, 2017), (2017, 2024), (2019, 2024), (2004, 2024))
ROUND_PAIRS = (
    ("2015Q3", "2016Q1"), ("2016Q1", "2016Q3"),
    ("2017Q1", "2020Q1"), ("2017Q3", "2020Q3"), ("2017Q1", "2024Q1"), ("2017Q3", "2024Q3"),
    ("2021Q3", "2024Q3"), ("2022Q1", "2024Q1"), ("2022Q3", "2024Q3"),
)
RECENT_SEGMENTS = windows.SEGMENTS[-2:]  # from 2017 on
STATUS_KEY = "ilostat_EMP_TEMP_SEX_STE_NB_A_IDN"
ALL_WORKERS, EMPLOYEES = "STE_AGGREGATE_TOTAL", "STE_AGGREGATE_EES"
HEAP = 50_000  # a median that is an exact multiple of this many rupiah sits on a round reported value
DROP_REASON = f"before {FIRST_YEAR}: outside the post's window, {FIRST_YEAR} to {LAST_YEAR}"


def _split_rows(key: str) -> tuple[pd.DataFrame, list[int]]:
    """The one row filter: total-sex rows from 2004 to 2024, and the earlier years it drops."""
    table = pd.read_csv(profile_data.path(key))
    total = table[table["sex"] == TOTAL_SEX]
    years = total["time"].astype(str).str[:4].astype(int)
    if years.max() > LAST_YEAR:
        raise ValueError(f"{key} holds {years.max()}: set LAST_YEAR and recheck every window before using it")
    dropped = sorted({int(year) for year in years[years < FIRST_YEAR]})
    return total[years.between(FIRST_YEAR, LAST_YEAR)], dropped


def load_pay(stat: str) -> pd.Series:
    """Annual pay by year; stat is 'mean' or 'median'."""
    rows, _ = _split_rows(ANNUAL_KEYS[stat])
    values = rows["obs_value"].astype(float).to_numpy()
    index = pd.Index(rows["time"].astype(int), name="year")
    return pd.Series(values, index=index, name=f"pay_{stat}").sort_index()


def flagged_years() -> list[int]:
    """Years ILOSTAT flags as a break in either annual series."""
    found: set[int] = set()
    for key in ANNUAL_KEYS.values():
        rows, _ = _split_rows(key)
        found |= {int(year) for year in rows.loc[rows["obs_status"] == BREAK_STATUS, "time"]}
    return sorted(found)


def load_rounds() -> pd.Series:
    """Mean pay by survey round, indexed by quarter."""
    rows, _ = _split_rows(ROUND_KEY)
    index = pd.PeriodIndex(rows["time"], freq="Q", name="round")
    return pd.Series(rows["obs_value"].astype(float).to_numpy(), index=index, name="pay_round").sort_index()


@functools.lru_cache(maxsize=None)
def _deflators() -> dict[str, pd.Series]:
    return cpi.deflators()


def _real(nominal: pd.Series, deflator: pd.Series) -> pd.Series:
    """Pay in 2024 rupiah."""
    return nominal * deflator.loc[LAST_YEAR] / deflator.loc[nominal.index]


def _signed(result: dict) -> float:
    return result["rise_pct"] if "rise_pct" in result else -result["fall_pct"]


def _with_range(results: dict[str, dict]) -> dict:
    """The chain A result with the range over the deflators. A figure whose sign or whole percent is not stable
    is given as the range, never alone."""
    signed = [_signed(result) for result in results.values()]
    low, high = min(signed), max(signed)
    return {
        **results[MAIN_DEFLATOR],
        "low_pct": low,
        "high_pct": high,
        "sign_stable": low > 0 or high < 0,
        "whole_pct_stable": round(low) == round(high),
    }


def real_change(stat: str, y0: int, y1: int) -> dict:
    """The real change over a window on chain A, with the range over the three deflators."""
    nominal = load_pay(stat)
    return _with_range({
        key: windows.change(_real(nominal, deflator), y0, y1, f"pay_{stat}")
        for key, deflator in _deflators().items()
    })


def _real_within_segments(stat: str, pooled_starts: bool) -> dict:
    nominal = load_pay(stat)
    return _with_range({
        key: windows.within_segments(_real(nominal, deflator), f"pay_{stat}", pooled_starts)
        for key, deflator in _deflators().items()
    })


def _spread(*changes: dict) -> dict:
    """The range over several versions of one figure, and whether they agree on the direction."""
    low, high = min(change["low_pct"] for change in changes), max(change["high_pct"] for change in changes)
    return {"low_pct": low, "high_pct": high, "sign_stable": low > 0 or high < 0}


@functools.lru_cache(maxsize=None)
def heaped_years() -> tuple[int, ...]:
    """Years whose median sits on a round reported value."""
    return tuple(int(year) for year, value in load_pay("median").items() if value % HEAP == 0)


def mark_heaped(changes: dict[str, dict]) -> dict[str, dict]:
    """Median windows, each naming the ends that sit on a heaped year: such a change is never led with."""
    return {
        key: {**change, "heaped_ends": [year for year in (change["from"], change["to"]) if year in heaped_years()]}
        for key, change in changes.items()
    }


def _series_rows(stat: str) -> list[dict]:
    nominal = load_pay(stat)
    real = _real(nominal, _deflators()[MAIN_DEFLATOR])
    return [
        {
            "year": int(year),
            "nominal": float(nominal.loc[year]),
            "real": float(real.loc[year]),
            "index": float(100 * real.loc[year] / real.loc[FIRST_YEAR]),
        }
        for year in nominal.index
    ]


def _flat_runs(series: pd.Series) -> list[list[int]]:
    """Runs of two or more years with the same nominal value."""
    runs = series.groupby((series != series.shift()).cumsum())
    return [[int(year) for year in run.index] for _, run in runs if len(run) > 1]


def _stat_block(stat: str) -> dict:
    spans = dict.fromkeys(windows.SEGMENTS + EXTRA_WINDOWS)
    within = {"within_segments": _real_within_segments(stat, True),
              "within_segments_without_pooled_starts": _real_within_segments(stat, False)}
    block = {
        "series": _series_rows(stat),
        "windows": {f"{y0}_{y1}": real_change(stat, y0, y1) for y0, y1 in spans},
        **within,
        "within_segments_range": _spread(*within.values()),
    }
    if stat != "median":
        return block
    nominal = load_pay(stat)
    jump = 100 * (nominal.loc[windows.STEP_YEAR] / nominal.loc[windows.STEP_YEAR - 1] - 1)
    return {
        **block,
        "windows": mark_heaped(block["windows"]),
        "flat_runs": _flat_runs(nominal),
        "heaped_years": list(heaped_years()),
        "jump_2016_pct": float(jump),
    }


def _round_change(pay: pd.Series, prices: pd.Series, start: str, end: str) -> dict:
    """The real change of mean pay between two rounds, deflated by one index in the round's month.

    Breaks are named by year, so a pair inside one flagged year would name none: do not add one."""
    first, last = pd.Period(start, freq="Q"), pd.Period(end, freq="Q")
    real = [
        pay.loc[when] / prices.loc[pd.Period(year=when.year, month=ROUND_MONTHS[when.quarter], freq="M")]
        for when in (first, last)
    ]
    used = pay.loc[first:last].index
    return {
        **windows.direction(float(100 * (real[1] / real[0] - 1))),
        "crosses": windows.crosses(first.year, last.year),
        "n": len(used),
        "sample": profile_data.sid(f"pay_round|{when}" for when in used),
    }


def _round_changes() -> dict:
    pay, indexes = load_rounds(), cpi.monthly_deflators()
    return {
        f"{start}_{end}": _with_range({
            key: _round_change(pay, prices, start, end) for key, prices in indexes.items()
        })
        for start, end in ROUND_PAIRS
    }


def _coverage() -> dict:
    """The employees' share of everyone employed in the last pay year: the workers the pay series describes."""
    table = pd.read_csv(profile_data.path(STATUS_KEY))
    rows = table[(table["sex"] == TOTAL_SEX) & (table["time"] == LAST_YEAR)].set_index("classif1")["obs_value"]
    return {"year": LAST_YEAR, "employees_share_pct": float(100 * rows.loc[EMPLOYEES] / rows.loc[ALL_WORKERS])}


def real_pay() -> dict:
    """Everything the post states about real pay."""
    _, dropped = _split_rows(ANNUAL_KEYS["mean"])
    return {
        "mean": _stat_block("mean"),
        "median": _stat_block("median"),
        "flagged_breaks": flagged_years(),
        "step_year": windows.STEP_YEAR,
        "pooled_years": list(windows.POOLED_START_YEARS),
        "segments": [list(segment) for segment in windows.SEGMENTS],
        "rounds": _round_changes(),
        "coverage": _coverage(),
        "dropped": {"years": dropped, "reason": DROP_REASON},
    }


def _raise_over(nominal: pd.Series, segments: Iterable[tuple[int, int]], skip: tuple[int, ...] = ()) -> dict:
    """The median year-on-year nominal change inside the given segments, leaving out changes from years in skip."""
    years = [year for start, end in segments for year in range(start + 1, end + 1) if year - 1 not in skip]
    changes = pd.Series([100 * (nominal.loc[year] / nominal.loc[year - 1] - 1) for year in years])
    return {
        **windows.direction(float(changes.median())),
        "lowest_pct": float(changes.min()),
        "highest_pct": float(changes.max()),
        "n": len(years),
        "sample": profile_data.sid(f"{nominal.name}|{year}" for year in years),
    }


def _stat_raise(stat: str) -> dict:
    """The typical raise leaves out every change that touches a break, so also those that start on a pooled year."""
    nominal, pooled = load_pay(stat), windows.POOLED_START_YEARS
    return {
        **_raise_over(nominal, windows.SEGMENTS, pooled),
        "by_segment": {f"{y0}_{y1}": _raise_over(nominal, [(y0, y1)]) for y0, y1 in windows.SEGMENTS},
        "since_2017": _raise_over(nominal, RECENT_SEGMENTS, pooled),
        "with_pooled_starts": _raise_over(nominal, windows.SEGMENTS),
        "since_2017_with_pooled_starts": _raise_over(nominal, RECENT_SEGMENTS),
    }


def typical_raise() -> dict:
    """The typical yearly raise for the mean and the median."""
    return {stat: _stat_raise(stat) for stat in ANNUAL_KEYS}
