"""Bank Indonesia's general CPI (SEKI table VIII.1), its chaining across bases, and the BIS check series."""
import pandas as pd
import xlrd

import profile_data

REBASINGS = tuple(pd.Period(month, freq="M") for month in ("2004-01", "2008-06", "2014-01", "2020-01", "2024-01"))
BIS_INDEX_UNIT = "628"
MONTH_NAMES = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "mei": 5, "jun": 6, "jul": 7,
    "aug": 8, "ags": 8, "agu": 8, "sep": 9, "oct": 10, "okt": 10, "nov": 11, "dec": 12, "des": 12,
}
LABEL_COLUMNS = 4
MIN_EXCEL_DATE = 20000
MONTH_ROW, DATE_ROW, FIRST_DATA_COL = 5, 6, 3
OLD_SHEET, OLD_YEAR_ROW, OLD_FIRST_DATA_COL = "Th 1996-2002", 3, 4
OLD_ROWS = {"index": "1.1 ihk dengan tahun dasar 1996", "mtm": "1.1. inflasi bulanan", "yoy": "1.2. inflasi tahunan"}
UMUM_ROWS = {"index": "indeks", "mtm": "bulanan", "yoy": "tahun ke tahun"}
NAMED_YEAR_ROW = 4
# sheet name, first and last year taken from it
SHEET_YEARS = ((OLD_SHEET, 2003, 2003), ("Th 2002-2010", 2004, 2009), ("Th 2010-2019", 2010, 2019), ("8.1", 2020, 2026))


def _label(sheet: xlrd.sheet.Sheet, row: int, col: int) -> str:
    return str(sheet.cell_value(row, col)).strip().lower()


def _find_row(sheet: xlrd.sheet.Sheet, prefix: str, start: int = 0) -> int:
    for row in range(start, sheet.nrows):
        if any(_label(sheet, row, col).startswith(prefix) for col in range(min(LABEL_COLUMNS, sheet.ncols))):
            return row
    raise ValueError(f"row {prefix!r} not found in sheet {sheet.name!r}")


def _named_months(sheet: xlrd.sheet.Sheet, year_row: int, first_col: int) -> list[tuple[int, pd.Period]]:
    """Month-named columns; years are counted by Januaries from the first label, as some labels sit wrong."""
    year = next(int(value) for value in sheet.row_values(year_row) if isinstance(value, float)) - 1
    columns = []
    for col in range(first_col, sheet.ncols):
        month = MONTH_NAMES.get(_label(sheet, MONTH_ROW, col)[:3])
        if month is None:
            continue
        year += month == 1
        columns.append((col, pd.Period(year=year, month=month, freq="M")))
    return columns


def _dated_months(sheet: xlrd.sheet.Sheet, datemode: int) -> list[tuple[int, pd.Period]]:
    columns = []
    for col in range(FIRST_DATA_COL, sheet.ncols):
        value = sheet.cell_value(DATE_ROW, col)
        if isinstance(value, float) and value > MIN_EXCEL_DATE:
            year, month = xlrd.xldate_as_tuple(value, datemode)[:2]
            columns.append((col, pd.Period(year=year, month=month, freq="M")))
    return columns


def _number(value: object) -> float:
    text = str(value).strip()
    return float("nan") if text in ("", "-") else float(text)


def _sheet_records(book: xlrd.Book, name: str) -> list[dict]:
    sheet = book.sheet_by_name(name)
    if name == OLD_SHEET:
        rows = {key: _find_row(sheet, label) for key, label in OLD_ROWS.items()}
        columns = _named_months(sheet, OLD_YEAR_ROW, OLD_FIRST_DATA_COL)
    else:
        umum = _find_row(sheet, "umum")
        rows = {key: _find_row(sheet, label, umum) for key, label in UMUM_ROWS.items()}
        dated = name == "Th 2002-2010"
        columns = _dated_months(sheet, book.datemode) if dated else _named_months(sheet, NAMED_YEAR_ROW, FIRST_DATA_COL)
    return [
        {"month": month, **{key: _number(sheet.cell_value(row, col)) for key, row in rows.items()}, "sheet": name}
        for col, month in columns
    ]


def load_seki() -> pd.DataFrame:
    """Monthly observations as published: columns index, mtm, yoy, sheet."""
    book = xlrd.open_workbook(profile_data.path("bi_seki_TABEL8_1"))
    records = [
        record
        for name, first, last in SHEET_YEARS
        for record in _sheet_records(book, name)
        if first <= record["month"].year <= last
    ]
    return pd.DataFrame(records).set_index("month").sort_index()


def chain(seki: pd.DataFrame, link: str) -> pd.Series:
    """One continuous monthly index; link is 'mtm' (chain A) or 'yoy' (chain B) at each rebasing."""
    if link not in ("mtm", "yoy"):
        raise ValueError(f"unknown link {link!r}")
    printed = seki["index"]
    values: dict = {seki.index[0]: printed.iloc[0]}
    for previous, month in zip(seki.index[:-1], seki.index[1:]):
        if month not in REBASINGS:
            values[month] = values[previous] * printed[month] / printed[previous]
        else:
            base = previous if link == "mtm" else month - 12
            values[month] = values[base] * (1 + seki.at[month, link] / 100)
    return pd.Series(values, name=f"chain_{link}").rename_axis("month")


def annual(monthly: pd.Series) -> pd.Series:
    """Calendar-year means, for years with 12 months only."""
    grouped = monthly.groupby(monthly.index.year)
    return grouped.mean()[grouped.count() == 12].rename_axis("year")


def load_bis() -> tuple[pd.Series, pd.Series]:
    """The BIS index (2010 = 100): monthly, and annual as the file prints it."""
    table = pd.read_csv(profile_data.path("bis_cpi_long_id"), dtype=str)
    rows = table[table["UNIT_MEASURE:Unit of measure"].str.startswith(BIS_INDEX_UNIT)]
    series = {}
    for frequency in ("M", "A"):
        part = rows[rows["FREQ:Frequency"].str.startswith(frequency)]
        periods = part["TIME_PERIOD:Time period or range"]
        index = pd.PeriodIndex(periods, freq="M") if frequency == "M" else periods.astype(int)
        values = part["OBS_VALUE:Observation Value"].astype(float).to_numpy()
        name = "month" if frequency == "M" else "year"
        series[frequency] = pd.Series(values, index=pd.Index(index, name=name), name="bis").sort_index()
    return series["M"], series["A"]


def deflators() -> dict[str, pd.Series]:
    """Annual price indexes by key: seki_a, seki_b, bis."""
    seki = load_seki()
    return {
        "seki_a": annual(chain(seki, "mtm")),
        "seki_b": annual(chain(seki, "yoy")),
        "bis": load_bis()[1],
    }


def monthly_deflators() -> dict[str, pd.Series]:
    """The three monthly price indexes: chain A, chain B and the BIS series."""
    seki = load_seki()
    return {"seki_a": chain(seki, "mtm"), "seki_b": chain(seki, "yoy"), "bis": load_bis()[0]}
