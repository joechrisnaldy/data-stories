"""Petrol and electricity a month's pay buys: the best-selling petrol each year, and the 1,300 VA household tariff.

Tariffs documented only by PLN (printable = no) enter the maths and never leave this module."""
import functools

import pandas as pd

import pay
import profile_data
import windows

YEARS = range(2015, 2025)
WINDOWS = ((2015, 2024), (2015, 2017), (2017, 2020), (2017, 2024), (2021, 2024))
EARLY_2017_WINDOW = (2017, 2024)
PLN_ONLY_YEARS = (2015, 2016)  # kWh and windows from these years are rounded so the tariff cannot be read back
PLN_ONLY_DIGITS = -1  # to the nearest ten kWh
ROUNDING_NOTE = ("kWh for 2015 and 2016 are rounded to the nearest ten, changes from those years to a whole percent, "
                 "and their tariff and median kWh are withheld: some of the months behind them are documented only by "
                 "PLN, whose terms do not allow publishing them")
HEESI_WINDOWS = ((2015, 2024), (2017, 2024), (2021, 2024))
PREMIUM, PERTALITE = "premium_ron88", "pertalite_ron90"
NATIONAL_FROM = 2022
CONFIRMATION = "confirmation"
LINE_AREAS = {(PREMIUM, "outside_jmb"), (PERTALITE, "dki"), (PERTALITE, "national")}
# The step to 7,400 is documented only as after 5 January and by 21 March 2017.
BOUNDED_STEP = (PERTALITE, "dki", "2017-03-21")
EARLY_STEP_DATE = "2017-01-06"
QUARTERS = 4
MONTH_COLUMNS = ("month1_numeric", "month2_numeric", "month3_numeric")
COMPUTED_TOLERANCE = 0.01
CONFIRMATION_REASON = "not a price step: it shows the price still in force"
NOT_LEADING_REASON = "replaced by a later step before Pertalite became the best-selling petrol"
OTHER_AREA_REASON = "not the product and area the petrol line uses"
YEARS_REASON = f"outside {YEARS[0]} to {YEARS[-1]}, the years of the petrol and electricity lines"


@functools.lru_cache(maxsize=None)
def _sales() -> dict[int, dict[str, float]]:
    """Kilolitres sold by year and product."""
    found: dict[int, dict[str, float]] = {}
    for row in profile_data.rows("heesi_fuel_sales"):
        year = int(row["year"])
        found[year] = {**found.get(year, {}), row["product"]: float(row["sales_numeric"])}
    return found


def main_fuel(year: int) -> str:
    """The product with the larger sales that year. HEESI table 6.2.4 lists smaller grades too (RON 92 and up):
    this is the best-selling petrol, not always most of all petrol sold."""
    sold = _sales()[year]
    return max(sold, key=sold.get)


def _split_petrol(rows: list[dict]) -> tuple[list[dict], dict]:
    """The one petrol row filter: price steps of the line's products and areas, and counts of what it drops."""
    steps = [row for row in rows if row["status"] != CONFIRMATION]
    in_line = [row for row in steps if (row["product"], row["area"]) in LINE_AREAS]
    first_day = f"{next(year for year in YEARS if main_fuel(year) == PERTALITE)}-01-01"
    opening = max(row["effective_date"] for row in in_line
                  if row["product"] == PERTALITE and row["effective_date"] < first_day)
    used = [row for row in in_line if row["product"] != PERTALITE or row["effective_date"] >= opening]
    dropped = {
        "confirmation": {"n": len(rows) - len(steps), "reason": CONFIRMATION_REASON},
        "other_area": {"n": len(steps) - len(in_line), "reason": OTHER_AREA_REASON},
        "not_yet_leading": {"n": len(in_line) - len(used), "reason": NOT_LEADING_REASON},
    }
    return used, dropped


def _price_steps(product: str, area: str, late_2017: bool) -> pd.Series:
    """Prices by the date each takes effect."""
    used, _ = _split_petrol(profile_data.rows("petrol_prices"))
    steps = {
        row["effective_date"]: float(row["price_numeric"])
        for row in used
        if (row["product"], row["area"]) == (product, area)
    }
    if not late_2017 and (product, area) == BOUNDED_STEP[:2]:
        late_date = BOUNDED_STEP[2]
        moved = steps[late_date]
        steps = {**{date: price for date, price in steps.items() if date != late_date}, EARLY_STEP_DATE: moved}
    return pd.Series(list(steps.values()), index=pd.to_datetime(list(steps))).sort_index()


def petrol_price(year: int, late_2017: bool = True) -> float:
    """The day-weighted mean price in force over a calendar year, rupiah a litre."""
    product = main_fuel(year)
    if product == PREMIUM:
        area = "outside_jmb"
    else:
        area = "national" if year >= NATIONAL_FROM else "dki"
    days = pd.date_range(f"{year}-01-01", f"{year}-12-31")
    in_force = _price_steps(product, area, late_2017).reindex(days, method="ffill")
    if in_force.isna().any():
        raise ValueError(f"no {product} price in force for part of {year}")
    return float(in_force.mean())


def _quarter_value(row: dict) -> float:
    """One quarter's tariff; a computed quarter must equal the mean of its three months."""
    value = float(row["tariff_numeric"])
    if row["status"] == "computed":
        mean = sum(float(row[column]) for column in MONTH_COLUMNS) / len(MONTH_COLUMNS)
        if abs(mean - value) > COMPUTED_TOLERANCE:
            raise ValueError(f"tariff {row['quarter']}: the value is not the mean of its three months")
    return value


def tariff(year: int) -> tuple[float, bool]:
    """The mean of the year's four quarterly tariffs, and whether all four may be printed."""
    rows = [row for row in profile_data.rows("tariff_1300va") if row["quarter"].startswith(f"{year}Q")]
    if len(rows) != QUARTERS:
        raise ValueError(f"tariff {year}: {len(rows)} quarters, expected {QUARTERS}")
    value = sum(_quarter_value(row) for row in rows) / QUARTERS
    return value, all(row["printable"] == "yes" for row in rows)


def _bought(prices: dict[int, float]) -> dict[str, pd.Series]:
    """Units a month's mean and median pay buys at each year's price."""
    price = pd.Series(prices)
    return {stat: pay.load_pay(stat).loc[list(prices)] / price for stat in pay.ANNUAL_KEYS}


def _changes(series: pd.Series, name: str, spans: tuple, whole_starts: tuple[int, ...] = ()) -> dict:
    """The change over each window; windows starting in whole_starts are rounded to a whole percent."""
    found = {}
    for y0, y1 in spans:
        result = windows.change(series, y0, y1, name)
        if y0 in whole_starts:
            result = {
                key: float(round(value)) if key in ("rise_pct", "fall_pct") else value
                for key, value in result.items()
            }
        found[f"{y0}_{y1}"] = result
    return found


def _window_blocks(bought: dict[str, pd.Series], unit: str) -> dict:
    return {
        "windows": _changes(bought["mean"], f"{unit}_mean", WINDOWS),
        "windows_median": pay.mark_heaped(_changes(bought["median"], f"{unit}_median", WINDOWS)),
        "within_segments": windows.within_segments(bought["mean"], f"{unit}_mean"),
        "within_segments_without_pooled_starts": windows.within_segments(bought["mean"], f"{unit}_mean", False),
        "within_segments_median": windows.within_segments(bought["median"], f"{unit}_median"),
    }


def _mark_switch(blocks: dict, switch_year: int) -> dict:
    """The petrol windows, each saying whether it also crosses the change from Premium to Pertalite."""
    return {
        name: {key: {**window, "crosses_fuel_switch": window["from"] < switch_year <= window["to"]}
               for key, window in block.items()} if name.startswith("windows") else block
        for name, block in blocks.items()
    }


def _petrol() -> dict:
    fuels = {year: main_fuel(year) for year in YEARS}
    prices = {year: petrol_price(year) for year in YEARS}
    litres = _bought(prices)
    early = _bought({year: petrol_price(year, late_2017=False) for year in YEARS})
    switch_year = next(year for year in YEARS if fuels[year] != fuels[YEARS[0]])
    series = [
        {
            "year": year,
            "fuel": fuels[year],
            "price": prices[year],
            "litres_mean": float(litres["mean"].loc[year]),
            "litres_median": float(litres["median"].loc[year]),
        }
        for year in YEARS
    ]
    return {
        "series": series,
        **_mark_switch({
            **_window_blocks(litres, "petrol_litres"),
            "windows_early_2017": _changes(early["mean"], "petrol_litres_mean", (EARLY_2017_WINDOW,)),
        }, switch_year),
        "fuel_switch_year": switch_year,
        "national_price_from": NATIONAL_FROM,
    }


def _whole_kwh(value: float, year: int) -> int:
    return int(round(value, PLN_ONLY_DIGITS if year in PLN_ONLY_YEARS else 0))


def _electricity() -> dict:
    tariffs = {year: tariff(year) for year in YEARS}
    kwh = _bought({year: value for year, (value, _) in tariffs.items()})
    series = [
        {
            "year": year,
            "tariff": value if printable else None,
            "kwh_mean": _whole_kwh(kwh["mean"].loc[year], year),
            "kwh_median": None if year in PLN_ONLY_YEARS else _whole_kwh(kwh["median"].loc[year], year),
        }
        for year, (value, printable) in tariffs.items()
    ]
    later = tuple(span for span in WINDOWS if span[0] not in PLN_ONLY_YEARS)
    return {
        "series": series,
        **_window_blocks(kwh, "kwh"),
        "windows": _changes(kwh["mean"], "kwh_mean", WINDOWS, PLN_ONLY_YEARS),
        "windows_median": pay.mark_heaped(_changes(kwh["median"], "kwh_median", later)),
        "rounding": ROUNDING_NOTE,
    }


def _heesi_check() -> dict:
    """HEESI's average prices beside this build's petrol price, and the kWh a month's mean pay buys at the average
    price all households pay. Checks, never a chart line."""
    factors = {row["fuel"]: float(row["boe_per_unit_numeric"]) for row in profile_data.rows("heesi_conversion")}
    values = {(int(row["year"]), row["series"]): float(row["value_numeric"]) for row in profile_data.rows("heesi_t44")}
    household = {year: values[year, "household_electricity"] * factors["electricity"] for year in YEARS}
    kwh = _bought(household)["mean"]
    series = [
        {
            "year": year,
            "heesi_gasoline_per_litre": values[year, "gasoline"] * factors["gasoline (Premium)"],
            "heesi_household_per_kwh": household[year],
            "kwh_mean": float(kwh.loc[year]),
            "petrol_price": petrol_price(year),
        }
        for year in YEARS
    ]
    return {"series": series, "windows": _changes(kwh, "heesi_kwh_mean", HEESI_WINDOWS)}


def _dropped() -> dict:
    """What the energy filters leave out, and why."""
    _, petrol_rows = _split_petrol(profile_data.rows("petrol_prices"))
    found = {int(row["quarter"][:4]) for row in profile_data.rows("tariff_1300va")}
    found |= set(_sales()) | {int(row["year"]) for row in profile_data.rows("heesi_t44")}
    outside = sorted(found - set(YEARS))
    return {"petrol_rows": petrol_rows, "years": {"years": outside, "reason": YEARS_REASON}}


def energy() -> dict:
    """Everything the post states about petrol and electricity."""
    return {
        "petrol": _petrol(),
        "electricity": _electricity(),
        "heesi_check": _heesi_check(),
        "dropped": _dropped(),
    }
