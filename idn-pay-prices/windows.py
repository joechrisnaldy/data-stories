"""Break years of the pay series, and the functions that turn years into a change."""
import math

import pandas as pd

import profile_data

FLAGGED_BREAKS = (2008, 2013, 2021)
STEP_YEAR = 2016  # its annual value pools a round before the step with one after
POOLED_START_YEARS = (2013, 2021)  # ILOSTAT pools a round before the flag with one after
SEGMENTS = ((2004, 2007), (2008, 2012), (2013, 2015), (2017, 2020), (2021, 2024))


def crosses(y0: int, y1: int) -> list[int]:
    """The break years a window from y0 to y1 runs across, sorted."""
    found = [year for year in FLAGGED_BREAKS if y0 < year <= y1]
    if y0 <= STEP_YEAR <= y1:
        found.append(STEP_YEAR)
    return sorted(found)


def direction(pct: float, name: str = "") -> dict:
    """A signed percentage as one key that states its direction: rise_pct or fall_pct, after name if given."""
    prefix = f"{name}_" if name else ""
    return {f"{prefix}fall_pct": -pct} if pct < 0 else {f"{prefix}rise_pct": pct}


def change(series: pd.Series, y0: int, y1: int, name: str) -> dict:
    """The change between two years of an annual series; a missing or NaN endpoint raises KeyError."""
    known = series.dropna()
    start, end = float(known.loc[y0]), float(known.loc[y1])
    pct = 100 * (end - start) / start
    years = [int(year) for year in known.index if y0 <= year <= y1]
    return {
        "from": y0,
        "to": y1,
        **direction(pct),
        "crosses": crosses(y0, y1),
        "starts_on_pooled_year": y0 in POOLED_START_YEARS,
        "n": len(years),
        "sample": profile_data.sid(f"{name}|{year}" for year in years),
    }


def within_segments(series: pd.Series, name: str, pooled_starts: bool = True) -> dict:
    """The changes inside the segments compounded, leaving out every step from one segment to the next.

    With pooled_starts False, a segment that opens on a pooled year opens a year later: the pooled year is partly
    from before the break, so its first step still holds some of it."""
    known = series.dropna()
    if not pooled_starts:
        known = known[[year not in POOLED_START_YEARS for year in known.index]]
    years = [[int(year) for year in known.index if start <= year <= end] for start, end in SEGMENTS]
    used = [group for group in years if len(group) > 1]
    factor = math.prod(float(known.loc[group[-1]] / known.loc[group[0]]) for group in used)
    ids = [f"{name}|{year}" for group in used for year in group]
    return {
        **direction(100 * (factor - 1)),
        "segments": [[group[0], group[-1]] for group in used],
        "n": len(ids),
        "sample": profile_data.sid(ids),
    }
