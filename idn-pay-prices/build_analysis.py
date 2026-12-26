"""Every quantity Post 35 states, written to results.json. Run on its own: python3 build_analysis.py"""
import json
import math
import os

import pandas as pd

import cpi
import energy
import pay
import profile_data
import rice
import windows

RESULTS_FILE = os.path.join(profile_data.BASE, "results.json")
CPI_WINDOWS = ((2004, 2024), (2017, 2024), (2021, 2024))
INDEF = "Andry Satrio Nugroho, Indef GTI"
INDEF_AVERAGE = "our average of Andry Satrio Nugroho's two steps"
WORLD_BANK = "World Bank"
MONTHS_IN_YEAR = 12
STEP_UNIT = "month of "  # scenarios.csv gives a step's unit as "month of <year>"
PETROL_NOW, PETROL_STEP1, PETROL_END = "pertalite_now", "pertalite_after_step1", "pertalite_proposal_end"
STEP1_MONTH, STEP2_MONTH = "step1_month", "step2_month"
SURVEY_MONTHS = {"august": 8, "february": 2}
PAY_ONLY_KEYS = ("crosses", "starts_on_pooled_year")  # facts about the pay survey, not about prices


def _basis(ids: list[str]) -> dict:
    return {"n": len(ids), "sample": profile_data.sid(ids)}


def _number(text: str) -> int | float | str:
    """A CSV cell as a whole number or a decimal; dates stay text."""
    try:
        value = float(text)
    except ValueError:
        return text
    return int(value) if value.is_integer() else value


def _cpi_change(index: pd.Series, y0: int, y1: int, name: str) -> dict:
    found = windows.change(index, y0, y1, name)
    return {key: value for key, value in found.items() if key not in PAY_ONLY_KEYS}


def _after_last_pay_year(indexes: dict[str, pd.Series]) -> dict:
    """The rise in yearly average prices the next pay figure has to beat, with the range over the indexes."""
    year = pay.LAST_YEAR
    changes = {key: _cpi_change(index, year, year + 1, f"cpi_{key}") for key, index in indexes.items()}
    rises = [100 * (index.loc[year + 1] / index.loc[year] - 1) for index in indexes.values()]
    return {**changes[pay.MAIN_DEFLATOR], "low_pct": float(min(rises)), "high_pct": float(max(rises))}


def _cpi() -> dict:
    indexes = cpi.deflators()
    seki = cpi.load_seki()
    month = seki["yoy"].dropna().index[-1]
    return {
        "windows": {
            f"{y0}_{y1}": {key: _cpi_change(index, y0, y1, f"cpi_{key}") for key, index in indexes.items()}
            for y0, y1 in CPI_WINDOWS
        },
        "latest": {"month": str(month), "yoy_pct": float(seki.at[month, "yoy"]), **_basis([f"cpi_month|{month}"])},
        "after_last_pay_year": _after_last_pay_year(indexes),
        "rebasings": [str(rebasing) for rebasing in cpi.REBASINGS],
    }


def _average_price(values: dict) -> float:
    """The mean of the year's twelve monthly petrol prices under the two proposed steps."""
    prices = [
        values[PETROL_END] if month >= values[STEP2_MONTH]
        else values[PETROL_STEP1] if month >= values[STEP1_MONTH]
        else values[PETROL_NOW]
        for month in range(1, MONTHS_IN_YEAR + 1)
    ]
    return sum(prices) / MONTHS_IN_YEAR


def _units_change(price_rise_pct: float, raise_pct: float) -> dict:
    """The change in units a month's pay buys after a price rise and a pay rise: arithmetic, so it has no n."""
    return windows.direction(100 * ((1 + raise_pct / 100) / (1 + price_rise_pct / 100) - 1))


def _scenario(key: str, label: str, maker: str, price_to: float | None, price_rise_pct: float,
              raises: dict) -> dict:
    return {
        "key": key,
        "label": label,
        "maker": maker,
        "price_to": price_to,
        "price_rise_pct": price_rise_pct,
        "flat_pay": _units_change(price_rise_pct, 0),
        "with_typical_raise": _units_change(price_rise_pct, raises["mean"]["rise_pct"]),
        "years_of_typical_raises": math.log1p(price_rise_pct / 100) / math.log1p(raises["mean"]["rise_pct"] / 100),
        "with_raise_since_2017": _units_change(price_rise_pct, raises["mean"]["since_2017"]["rise_pct"]),
        "with_typical_median_raise": _units_change(price_rise_pct, raises["median"]["rise_pct"]),
    }


def _scenario_values() -> dict:
    return {row["name"]: _number(row["value_numeric"]) for row in profile_data.rows("scenarios")}


def _scenario_year() -> int:
    """The year the proposed petrol steps fall in, from the unit of the step months."""
    units = {row["unit"] for row in profile_data.rows("scenarios") if row["name"] in (STEP1_MONTH, STEP2_MONTH)}
    (unit,) = units
    return int(unit.removeprefix(STEP_UNIT))


def _scenarios(raises: dict) -> list[dict]:
    """The credited 2027 scenarios, at flat pay and after a typical raise."""
    values = _scenario_values()
    now, end, average = values[PETROL_NOW], values[PETROL_END], _average_price(values)
    specs = (
        ("pertalite_full", "Pertalite after both proposed steps", INDEF, end, 100 * (end - now) / now),
        ("pertalite_2027_average", f"Pertalite, {_scenario_year()} average", INDEF_AVERAGE, average,
         100 * (average - now) / now),
        ("rice_low", "Rice, low end of the what-if", WORLD_BANK, None,
         float(values["wb_rice_rise_low"])),
        ("rice_high", "Rice, high end of the what-if", WORLD_BANK, None,
         float(values["wb_rice_rise_high"])),
    )
    return [_scenario(*spec, raises) for spec in specs]


def _proposal() -> dict:
    """The petrol proposal as made: two steps, each taken here from the first of its month."""
    values = _scenario_values()
    return {
        "price_now": values[PETROL_NOW],
        "step1_rise": values["step1_rise"],
        "step1_month": values[STEP1_MONTH],
        "price_after_step1": values[PETROL_STEP1],
        "step2_rise": values["step2_rise"],
        "step2_month": values[STEP2_MONTH],
        "price_after_both": values[PETROL_END],
        "total_rise": values[PETROL_END] - values[PETROL_NOW],
        "average_price": _average_price(values),
    }


def _scenario_litres() -> dict:
    """Litres the latest mean and median pay buys at the current and at the proposed Pertalite price."""
    values = _scenario_values()
    nominal, median = pay.load_pay("mean"), pay.load_pay("median")
    year = int(nominal.index[-1])
    now, end = values[PETROL_NOW], values[PETROL_END]
    return {
        "pay_year": year,
        "price_now": now,
        "price_proposal_end": end,
        "litres_at_now": float(nominal.loc[year] / now),
        "litres_at_proposal_end": float(nominal.loc[year] / end),
        "median_litres_at_now": float(median.loc[year] / now),
        "median_litres_at_proposal_end": float(median.loc[year] / end),
    }


def _later_pay() -> dict:
    """Statistics Indonesia's own average wage over the two years after the ILO series ends, beside consumer prices.

    The August and the February surveys disagree on which rose faster, so neither is given without the other."""
    wages = {row["name"]: float(row["value_numeric"]) for row in profile_data.rows("bps_wages")}
    first, last = pay.LAST_YEAR, pay.LAST_YEAR + 2
    pay_rises = {
        "august": 100 * (math.prod(1 + wages[f"august_rise_to_{year}"] / 100 for year in (first + 1, last)) - 1),
        "february": 100 * (wages[f"february_level_{last}"] / wages[f"february_level_{first}"] - 1),
    }
    indexes, found = cpi.monthly_deflators(), {}
    for name, month in SURVEY_MONTHS.items():
        start, end = (pd.Period(year=year, month=month, freq="M") for year in (first, last))
        moves = [float(100 * (index.loc[end] / index.loc[start] - 1)) for index in indexes.values()]
        found[name] = {"from": first, "to": last, "pay_rise_pct": pay_rises[name], "cpi_rise_pct": moves[0],
                       "cpi_low_pct": min(moves), "cpi_high_pct": max(moves), "pay_ahead": pay_rises[name] > max(moves)}
    if found["august"]["pay_ahead"] == found["february"]["pay_ahead"]:
        raise ValueError("the August and February surveys now agree: reword the paragraph on later pay")
    return found


def _world_bank() -> dict:
    """What the World Bank says beside its rice what-if."""
    values = _scenario_values()
    return {"poverty_millions": values["wb_rice_poverty_millions"], "benchmark_year": values["wb_rice_benchmark_year"]}


def _years(rice_peak: int) -> dict:
    """The years the post names, under plain keys."""
    pihps, fao = rice.WINDOWS["pihps"][0], rice.WINDOWS["fao"][0]
    return {
        "pay_first": pay.FIRST_YEAR,
        "pay_last": pay.LAST_YEAR,
        "before_jump": windows.STEP_YEAR - 1,
        "jump": windows.STEP_YEAR,
        "after_jump": windows.STEP_YEAR + 1,
        "last_break": windows.FLAGGED_BREAKS[-1],
        "rice_first": pihps[0],
        "rice_peak": rice_peak,
        "fao_first": fao[0],
        "fao_last": fao[1],
        "latest_prices": pd.Period(rice.AGAINST_MONTHS["against_cpi"][1], freq="M").year,
    }


def _span() -> dict:
    years = [int(year) for year in pay.load_pay("mean").index]
    month = cpi.load_seki()["index"].dropna().index[-1]
    return {
        "first_pay_year": years[0],
        "last_pay_year": years[-1],
        "years_between": years[-1] - years[0],
        "last_price_month": str(month),
    }


def build() -> dict:
    """Everything that goes into results.json."""
    raises, rices = pay.typical_raise(), rice.rice()
    return {
        "real_pay": pay.real_pay(),
        "raises": raises,
        "rice": rices,
        "energy": energy.energy(),
        "cpi": _cpi(),
        "scenarios": _scenarios(raises),
        "proposal": _proposal(),
        "scenario_litres": _scenario_litres(),
        "scenario_year": _scenario_year(),
        "span": _span(),
        "later_pay": _later_pay(),
        "world_bank": _world_bank(),
        "years": _years(rices["pihps"]["peak_year"]),
    }


def main(path: str = RESULTS_FILE) -> None:
    """Write the results as sorted, indented JSON; a NaN stops the write."""
    text = json.dumps(build(), indent=2, sort_keys=True, allow_nan=False)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
