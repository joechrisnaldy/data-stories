"""Post 33's model: GDP per person split into four parts, the gap between two groups of countries, and an OLS slope.

GDP per person = working-age share x employed share x annual hours per employed person x GDP per hour worked. The
working-age share is the population aged 15 and over (100 minus the share aged 0 to 14); the employed share is the
employment-to-population ratio for ages 15 and over; annual hours are weekly hours times a stated number of weeks;
GDP per hour worked is what is left. The gap between two groups is the difference of their mean logs, so the four
part gaps add up to the gap in log GDP per person, and a weeks factor common to all countries cancels in every gap.
"""
import math
from dataclasses import dataclass

Z95 = 1.96          # normal approximation for a 95 percent interval
KEYS = ("gdp_pc", "working_age_share", "employed_share", "annual_hours", "gdp_per_hour")


@dataclass(frozen=True)
class Parts:
    gdp_pc: float
    working_age_share: float
    employed_share: float
    annual_hours: float
    gdp_per_hour: float


@dataclass(frozen=True)
class Slope:
    slope: float
    low: float
    high: float
    n: int


def parts(gdp_pc: float, young_pct: float, emp_ratio: float, weekly_hours: float, weeks: float) -> Parts:
    if gdp_pc <= 0 or not 0 <= young_pct < 100 or not 0 < emp_ratio <= 100 or weekly_hours <= 0 or weeks <= 0:
        raise ValueError(f"inputs out of range: {gdp_pc}, {young_pct}, {emp_ratio}, {weekly_hours}, {weeks}")
    working_age = (100 - young_pct) / 100
    employed = emp_ratio / 100
    annual = weekly_hours * weeks
    return Parts(gdp_pc, working_age, employed, annual, gdp_pc / (working_age * employed * annual))


def gap_split(a: list, b: list, wa: list = None, wb: list = None) -> dict:
    """Mean log of each part in group a minus group b, unweighted or weighted (wa, wb)."""
    def mean_log(group: list, weights: list, key: str) -> float:
        w = weights or [1.0] * len(group)
        return sum(wi * math.log(getattr(p, key)) for wi, p in zip(w, group)) / sum(w)
    return {k: mean_log(a, wa, k) - mean_log(b, wb, k) for k in KEYS}


def ols_slope(x: list, y: list) -> Slope:
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((xi - mx) ** 2 for xi in x)
    b = sum((xi - mx) * (yi - my) for xi, yi in zip(x, y)) / sxx
    a = my - b * mx
    se = math.sqrt(sum((yi - a - b * xi) ** 2 for xi, yi in zip(x, y)) / (n - 2) / sxx) if n > 2 else 0.0
    return Slope(b, b - Z95 * se, b + Z95 * se, n)
