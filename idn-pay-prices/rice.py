"""Rice a month's pay buys: Bank Indonesia PIHPS and FAO GIEWS prices, kept as two separate lines."""
import json

import pandas as pd

import cpi
import pay
import profile_data
import windows

MIN_PROVINCES = 30
NATIONAL_LEVEL, PROVINCE_LEVEL = 0, 1
MISSING = "-"
PIHPS_YEARS = range(2018, 2027)
FULL_YEAR = 12
FAO_LAST_MONTH = pd.Period("2022-12", freq="M")
WINDOWS = {
    "pihps": ((2018, 2024), (2018, 2020), (2021, 2024), (2022, 2024)),
    "fao": ((2008, 2022), (2008, 2012), (2008, 2015), (2013, 2015), (2015, 2017), (2017, 2020), (2017, 2022),
            (2018, 2022)),
}
AGAINST_MONTHS = {
    "against_cpi": ("2018-01", "2026-11"),
    "against_cpi_to_2022": ("2018-01", "2022-12"),
    "against_cpi_since_2022": ("2022-12", "2026-11"),
}
MONTH_END_SLACK = 5  # days a full month's last price may sit before its last day (weekends and holidays)
YTD_YEARS = (2025, 2026)
YTD_LAST_MONTH = 11
OVERLAP_YEARS = (2018, 2022)
THIN_REASON = f"fewer than {MIN_PROVINCES} provinces hold a price"
NO_NATIONAL_REASON = "no national price"
UNPRICED_REASON = "no price in any row: a holiday, or a day not yet published"
INCOMPLETE_REASON = "the last price is well before the end of its month: left out of the annual prices"
PARTIAL_YEAR_REASON = f"fewer than {FULL_YEAR} full months: no annual price"
FAO_DROP_REASON = "from January 2023 the FAO series changes its basis"


def split_days(rows: list[dict]) -> tuple[dict[pd.Timestamp, float], list[dict], list[pd.Timestamp]]:
    """The one PIHPS day filter: national prices kept, thin days dropped, and days with no price at all."""
    national = next(row for row in rows if row["level"] == NATIONAL_LEVEL)
    provinces = [row for row in rows if row["level"] == PROVINCE_LEVEL]
    kept, dropped, unpriced = {}, [], []
    for key in (key for key in national if "/" in key):
        day = pd.to_datetime(key, format="%d/%m/%Y")
        count = sum(row.get(key, MISSING) != MISSING for row in provinces)
        if national[key] == MISSING and count == 0:
            unpriced.append(day)
        elif national[key] == MISSING or count < MIN_PROVINCES:
            reason = NO_NATIONAL_REASON if national[key] == MISSING else THIN_REASON
            dropped.append({"date": key, "provinces": count, "reason": reason})
        else:
            kept[day] = float(national[key].replace(",", ""))
    return kept, dropped, unpriced


def _read_pihps() -> tuple[pd.Series, list[dict], list[pd.Timestamp], pd.Timestamp]:
    """Monthly means of the kept days over all years, the dropped and unpriced days, and the last kept day."""
    kept, dropped, unpriced = {}, [], []
    for year in PIHPS_YEARS:
        with open(profile_data.path(f"bi_pihps_rice_daily_{year}"), encoding="utf-8") as handle:
            found = split_days(json.load(handle)["data"])
        kept, dropped, unpriced = {**kept, **found[0]}, dropped + found[1], unpriced + found[2]
    daily = pd.Series(kept).sort_index()
    monthly = daily.groupby(daily.index.to_period("M")).mean()
    return monthly.rename_axis("month").rename("pihps"), dropped, unpriced, daily.index[-1]


def load_pihps() -> tuple[pd.Series, list[dict]]:
    """Monthly PIHPS rice price and the days dropped as thinly reported."""
    monthly, dropped, _, _ = _read_pihps()
    return monthly, dropped


def _read_fao() -> pd.Series:
    """Every monthly FAO price in the file."""
    with open(profile_data.path("fao_fpma_rice_national"), encoding="utf-8") as handle:
        points = json.load(handle)["results"][0]["datapoints"]
    index = pd.PeriodIndex([point["date"] for point in points], freq="M", name="month")
    return pd.Series([float(point["price_value"]) for point in points], index=index, name="fao").sort_index()


def load_fao() -> pd.Series:
    """Monthly FAO rice price up to December 2022."""
    prices = _read_fao()
    return prices[prices.index <= FAO_LAST_MONTH]


def incomplete_month(last_day: pd.Timestamp) -> pd.Period | None:
    """The month of the last priced day, if that day is more than MONTH_END_SLACK days before the month ends."""
    month = last_day.to_period("M")
    return month if (month.end_time.normalize() - last_day).days > MONTH_END_SLACK else None


def _annual(monthly: pd.Series) -> pd.DataFrame:
    """Annual price (mean of monthly means) and the months it rests on."""
    grouped = monthly.groupby(monthly.index.year)
    return pd.DataFrame({"price": grouped.mean(), "months": grouped.count()})


def _series_rows(annual: pd.DataFrame, kilograms: dict[str, pd.Series]) -> list[dict]:
    rows = []
    for year, row in annual.iterrows():
        bought = {f"kg_{stat}": float(series.loc[year]) for stat, series in kilograms.items() if year in series.index}
        rows.append({"year": int(year), "price": float(row["price"]), "months": int(row["months"]), **bought})
    return rows


def _source_block(source: str, annual: pd.DataFrame) -> dict:
    """One source's annual series and the windows on the kilograms a month's mean and median pay buys."""
    kilograms = {stat: (pay.load_pay(stat) / annual["price"]).dropna() for stat in pay.ANNUAL_KEYS}
    changes = {
        stat: {f"{y0}_{y1}": windows.change(series, y0, y1, f"{source}_kg_{stat}") for y0, y1 in WINDOWS[source]}
        for stat, series in kilograms.items()
    }
    return {
        "series": _series_rows(annual, kilograms),
        "windows": changes["mean"],
        "windows_median": pay.mark_heaped(changes["median"]),
        "within_segments": windows.within_segments(kilograms["mean"], f"{source}_kg_mean"),
        "within_segments_without_pooled_starts": windows.within_segments(kilograms["mean"], f"{source}_kg_mean", False),
        "within_segments_median": windows.within_segments(kilograms["median"], f"{source}_kg_median"),
        "peak_year": int(kilograms["mean"].idxmax()),
    }


def _move(name: str, start: float, end: float) -> dict:
    """A change from start to end as name_rise_pct or name_fall_pct."""
    return windows.direction(float(100 * (end / start - 1)), name)


def _basis(ids: list[str]) -> dict:
    return {"n": len(ids), "sample": profile_data.sid(ids)}


def _against_cpi(prices: pd.Series, first: str, last: str) -> dict:
    """Rice against consumer prices between two months, with the range over the three deflators."""
    start, end = pd.Period(first, freq="M"), pd.Period(last, freq="M")
    indexes = cpi.monthly_deflators()
    rises = {key: float(100 * (index.loc[end] / index.loc[start] - 1)) for key, index in indexes.items()}
    main = indexes[pay.MAIN_DEFLATOR]
    months = prices.loc[start:end].index
    return {
        "from": str(start),
        "to": str(end),
        **_move("rice", prices.loc[start], prices.loc[end]),
        **_move("cpi", main.loc[start], main.loc[end]),
        "cpi_low_pct": min(rises.values()),
        "cpi_high_pct": max(rises.values()),
        **_basis([f"pihps_month|{month}" for month in months]),
    }


def _since_last_pay_year(prices: pd.Series) -> dict:
    """Rice and consumer prices from the last pay year's average to the latest month: moves no pay figure covers."""
    year, end = pay.LAST_YEAR, pd.Period(AGAINST_MONTHS["against_cpi"][1], freq="M")
    indexes = cpi.monthly_deflators()
    base = {key: index[index.index.year == year].mean() for key, index in indexes.items()}
    rises = [float(100 * (index.loc[end] / base[key] - 1)) for key, index in indexes.items()]
    months = [*prices[prices.index.year == year].index, end]
    return {
        "year": year,
        "to": str(end),
        **_move("rice", prices[prices.index.year == year].mean(), prices.loc[end]),
        **_move("cpi", base[pay.MAIN_DEFLATOR], indexes[pay.MAIN_DEFLATOR].loc[end]),
        "cpi_low_pct": min(rises),
        "cpi_high_pct": max(rises),
        **_basis([f"pihps_month|{month}" for month in months]),
    }


def _monthly_report_check(annual: pd.DataFrame) -> dict:
    """The daily-based annual prices against PIHPS's own monthly report: the largest gap in a full year."""
    gaps = {}
    for year in annual.index:
        with open(profile_data.path(f"bi_pihps_rice_monthly_t3_{year}"), encoding="utf-8") as handle:
            rows = json.load(handle)["data"]
        national = next(row for row in rows if row["level"] == NATIONAL_LEVEL)
        values = [float(cell.replace(",", "")) for key, cell in national.items() if key.endswith(f" {year}")]
        if len(values) != FULL_YEAR:
            raise ValueError(f"PIHPS monthly report {year}: {len(values)} months")
        gaps[int(year)] = 100 * (sum(values) / FULL_YEAR / annual.loc[year, "price"] - 1)
    worst = max(gaps, key=lambda year: abs(gaps[year]))
    return {"year": worst, "largest_gap_pct": abs(gaps[worst]), **_basis([f"pihps_report|{year}" for year in gaps])}


def _year_to_date(prices: pd.Series) -> dict:
    """January to November of the latest year against the same months a year earlier, rice and CPI."""
    index = cpi.chain(cpi.load_seki(), "mtm")
    spans = [
        [pd.Period(year=year, month=month, freq="M") for month in range(1, YTD_LAST_MONTH + 1)] for year in YTD_YEARS
    ]
    return {
        "year": YTD_YEARS[1],
        "against": YTD_YEARS[0],
        "months": YTD_LAST_MONTH,
        **_move("rice", *(prices.loc[span].mean() for span in spans)),
        **_move("cpi", *(index.loc[span].mean() for span in spans)),
        **_basis([f"pihps_month|{month}" for span in spans for month in span]),
    }


def _fao_over_pihps(fao: pd.Series, pihps: pd.Series) -> float:
    """How far FAO's mean sits above PIHPS's over the years both cover."""
    first, last = OVERLAP_YEARS
    means = [series[(series.index.year >= first) & (series.index.year <= last)].mean() for series in (fao, pihps)]
    return float(100 * (means[0] / means[1] - 1))


def _dropped(days: list[dict], unpriced: list[pd.Timestamp], incomplete: pd.Period | None,
             partial: pd.DataFrame) -> dict:
    """What the rice filters leave out, and why."""
    by_year = {str(year): sum(day["date"].endswith(str(year)) for day in days) for year in PIHPS_YEARS}
    fao_later = _read_fao().loc[FAO_LAST_MONTH + 1:]
    return {
        "pihps": {
            "by_year": by_year,
            "days": days,
            "unpriced": {"days": [day.strftime("%d/%m/%Y") for day in unpriced], "reason": UNPRICED_REASON},
            "partial_years": {"years": [int(year) for year in partial.index], "reason": PARTIAL_YEAR_REASON},
            "incomplete_month": {"month": str(incomplete), "reason": INCOMPLETE_REASON} if incomplete else None,
        },
        "fao": {"months": len(fao_later), "from": str(fao_later.index[0]), "reason": FAO_DROP_REASON},
    }


def rice() -> dict:
    """Everything the post states about rice."""
    monthly, days, unpriced, last_day = _read_pihps()
    fao = load_fao()
    incomplete = incomplete_month(last_day)
    annual = _annual(monthly[monthly.index != incomplete])
    full = annual[annual["months"] == FULL_YEAR]
    return {
        "pihps": _source_block("pihps", full),
        "fao": _source_block("fao", _annual(fao)),
        **{key: _against_cpi(monthly, *months) for key, months in AGAINST_MONTHS.items()},
        "since_last_pay_year": _since_last_pay_year(monthly),
        "monthly_report_check": _monthly_report_check(full),
        "year_to_date": _year_to_date(monthly),
        "fao_over_pihps_pct": _fao_over_pihps(fao, monthly),
        "dropped": _dropped(days, unpriced, incomplete, annual[annual["months"] != FULL_YEAR]),
    }
