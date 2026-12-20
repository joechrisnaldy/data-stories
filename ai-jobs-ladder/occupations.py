"""The shared occupation sample for Post 34: OEWS employment by detailed occupation in two years, matched by exact
occ_code, with BLS entry education and occupation-level exposure scores. This module owns the one row filter for
OEWS (detailed rows, national cross-industry) and the one sample rule; every dropped code is listed with its
employment and a reason. Nothing here says anything about causes.
"""
import shutil
import tempfile
import zipfile
from collections.abc import Iterator
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import openpyxl
import pandas as pd

import profile_data

TOTAL_CODE = "00-0000"
DETAILED = "detailed"
NATIONAL_AREA_TYPE = "1"
CROSS_INDUSTRY_NAICS = "000000"
ALL_OWNERSHIPS = "1235"
ENTRY_ORDER: tuple[str, ...] = (
    "No formal educational credential",
    "High school diploma or equivalent",
    "Some college, no degree",
    "Postsecondary nondegree award",
    "Associate's degree",
    "Bachelor's degree",
    "Master's degree",
    "Doctoral or professional degree",
)
BA_PLUS: frozenset[str] = frozenset(ENTRY_ORDER[-3:])
ATTAINMENT_BA_PLUS_COLUMNS = ("Bachelor's degree", "Master's degree", "Doctoral or professional degree")
RULE_PARENT_CHILD = "parent_else_child_mean"
RULE_HYBRID_BRIDGE = "hybrid_bridge"
SCORE_COLUMNS = ("alpha", "beta", "gamma")
EXPOSURE_SOURCE_COLUMNS = {"alpha": "human_rating_alpha", "beta": "human_rating_beta", "gamma": "human_rating_gamma"}
SUPPRESSED_MARK = "**"
MEMBER_HINT = "all_data"
TABLE_EDUCATION = "Table 5.4"
TABLE_ATTAINMENT = "Table 5.3"
COLUMN_MATRIX_CODE = "2025 National Employment Matrix code"
COLUMN_ENTRY = "Typical education needed for entry"
COLUMN_EXPOSURE_CODE = "O*NET-SOC Code"
COLUMN_HYBRID_CODE = "OES 2019 Estimates Code"
TABLE_HEADER_ROW = 1
TABLE_FIRST_DATA_ROW = 2
TABLE_CODE_COLUMN = 1
PERCENT = 100.0
SOC_CODE_LENGTH = 7
PARENT_SUFFIX = ".00"
HYBRID_CODE_COLUMN = 0
HYBRID_PART_COLUMN = 2
NO_ENTRY_REASON = "no entry-education assignment in Table 5.4"
SAMPLE_RULE = ("Detailed OEWS occupations, national cross-industry, all ownerships; two years are matched by exact "
               "occ_code; a code present in only one year, or with no entry-education assignment in Table 5.4, is "
               "dropped and listed with its employment; a code whose employment BLS suppressed (**) in either year "
               "is dropped and listed, with employment null for the suppressed year.")
MAIN_START_KEY = "oews_mb3_2019"  # the build's main pair (build_analysis.START_KEY and END_KEY; a test keeps them equal)
MAIN_END_KEY = "oews_2025"
PROFILE_PAIRS = ((MAIN_START_KEY, MAIN_END_KEY), ("oews_2019", MAIN_END_KEY))


@dataclass(frozen=True)
class Sample:
    frame: pd.DataFrame
    dropped: list[dict]
    rule: str


def _workbook_member(names: list[str]) -> str:
    """The one workbook inside an OEWS zip: the only .xlsx, else the one whose name holds 'all_data'."""
    books = [n for n in names if n.lower().endswith(".xlsx")]
    if len(books) > 1:
        books = [n for n in books if MEMBER_HINT in n.lower()]
    if len(books) != 1:
        raise ValueError(f"expected one workbook in the archive, found {names}")
    return books[0]


def _read_rows(book_path: str) -> Iterator[dict]:
    book = openpyxl.load_workbook(book_path, read_only=True)
    try:
        rows = book.worksheets[0].iter_rows(values_only=True)
        header = [str(name).strip().lower() for name in next(rows)]
        for row in rows:
            yield dict(zip(header, row))
    finally:
        book.close()


def _sheet_rows(source: str, is_zip: bool) -> Iterator[dict]:
    """Stream the first data sheet's rows (dicts keyed by lowercase header) of a workbook path or zip. A zip member
    is unpacked to a temporary file first, so the 75 MB member is never held in memory."""
    if not is_zip:
        yield from _read_rows(source)
        return
    with tempfile.TemporaryDirectory() as scratch, zipfile.ZipFile(source) as archive:
        member = _workbook_member(archive.namelist())
        unpacked = Path(scratch) / "book.xlsx"
        with archive.open(member) as src, open(unpacked, "wb") as dst:
            shutil.copyfileobj(src, dst)
        yield from _read_rows(str(unpacked))


@lru_cache(maxsize=None)
def _national_rows(key: str) -> tuple:
    """Every national cross-industry row of one OEWS file, as a tuple of dicts (cached per process)."""
    full = profile_data.path(key)
    return tuple(row for row in _sheet_rows(full, full.endswith(".zip"))
                 if str(row["area_type"]) == NATIONAL_AREA_TYPE and str(row["naics"]) == CROSS_INDUSTRY_NAICS
                 and str(row["own_code"]) == ALL_OWNERSHIPS)


def _detailed(key: str) -> list[dict]:
    return [r for r in _national_rows(key) if str(r["o_group"]).lower() == DETAILED]


def _is_suppressed(row: dict) -> bool:
    return str(row["tot_emp"]).strip() == SUPPRESSED_MARK


def load_oews(key: str) -> pd.DataFrame:
    """Detailed occupations of one OEWS file: occ_code, occ_title, emp (int). A row whose employment BLS
    suppressed ('**') has no number and is left out here; `suppressed_oews` lists it."""
    records = [{"occ_code": str(r["occ_code"]), "occ_title": str(r["occ_title"]).strip(), "emp": int(r["tot_emp"])}
               for r in _detailed(key) if not _is_suppressed(r)]
    return pd.DataFrame(records, columns=["occ_code", "occ_title", "emp"])


def suppressed_oews(key: str) -> list[dict]:
    """Detailed occupations of one OEWS file whose employment BLS suppressed: occ_code, occ_title."""
    return [{"occ_code": str(r["occ_code"]), "occ_title": str(r["occ_title"]).strip()}
            for r in _detailed(key) if _is_suppressed(r)]


def total_employment(key: str) -> int:
    """The all-occupations employment of one OEWS file (the 00-0000 row)."""
    totals = [int(r["tot_emp"]) for r in _national_rows(key) if str(r["occ_code"]) == TOTAL_CODE]
    if len(totals) != 1:
        raise ValueError(f"{key}: expected one {TOTAL_CODE} row, found {len(totals)}")
    return totals[0]


def _table_rows(table: str) -> list:
    book = openpyxl.load_workbook(profile_data.path("ep_education"), read_only=True)
    try:
        rows = list(book[table].iter_rows(values_only=True))
    finally:
        book.close()
    header = list(rows[TABLE_HEADER_ROW])
    return [dict(zip(header, row)) for row in rows[TABLE_FIRST_DATA_ROW:]
            if row[TABLE_CODE_COLUMN] and "-" in str(row[TABLE_CODE_COLUMN])]


def load_entry_education() -> pd.DataFrame:
    """Typical entry education by occupation (Table 5.4): occ_code, entry_education."""
    records = [{"occ_code": str(r[COLUMN_MATRIX_CODE]).strip(),
                "entry_education": str(r[COLUMN_ENTRY]).strip()} for r in _table_rows(TABLE_EDUCATION)]
    return pd.DataFrame(records, columns=["occ_code", "entry_education"])


def load_attainment() -> pd.DataFrame:
    """Share of workers 25+ holding a bachelor's, master's or doctoral degree (Table 5.3), as a fraction."""
    records = [{"occ_code": str(r[COLUMN_MATRIX_CODE]).strip(),
                "ba_plus_share": sum(float(r[c]) for c in ATTAINMENT_BA_PLUS_COLUMNS) / PERCENT}
               for r in _table_rows(TABLE_ATTAINMENT)]
    return pd.DataFrame(records, columns=["occ_code", "ba_plus_share"])


def _dropped_entries(frame: pd.DataFrame, year_key: str, other_key: str, other_suppressed: set[str]) -> list[dict]:
    other_aggregates = {str(r["occ_code"]) for r in _national_rows(other_key)} - set(load_oews(other_key).occ_code)

    def reason(code: str) -> str:
        if code in other_suppressed:
            return f"employment suppressed ({SUPPRESSED_MARK}) in {other_key}"
        if code in other_aggregates:
            return f"no detailed row in {other_key}; present there only as a broad group"
        return f"code absent from {other_key}"

    return [{"occ_code": r.occ_code, "occ_title": r.occ_title, "year_key": year_key, "emp": int(r.emp),
             "reason": reason(r.occ_code)} for r in frame.itertuples()]


def _suppressed_entries(key: str) -> list[dict]:
    return [{**item, "year_key": key, "emp": None, "reason": f"employment suppressed ({SUPPRESSED_MARK}) in {key}"}
            for item in suppressed_oews(key)]


def _unassigned_entries(unassigned: pd.DataFrame, start_key: str, end_key: str) -> list[dict]:
    return [{"occ_code": r.occ_code, "occ_title": r.occ_title, "year_key": key, "emp": int(emp), "reason": NO_ENTRY_REASON}
            for r in unassigned.itertuples() for key, emp in ((start_key, r.emp_start), (end_key, r.emp_end))]


def shared_sample(start_key: str, end_key: str) -> Sample:
    """Occupations present in both years (exact occ_code) with an entry-education assignment; everything else is
    listed. A code whose employment is suppressed in a year is listed for that year with emp None, and for the other
    year as dropped because of the suppression. A shared code with no entry assignment is listed for both years."""
    start, end = load_oews(start_key), load_oews(end_key)
    shared = set(start.occ_code) & set(end.occ_code)
    merged = (start[start.occ_code.isin(shared)].rename(columns={"emp": "emp_start"})
              .merge(end[["occ_code", "emp"]].rename(columns={"emp": "emp_end"}), on="occ_code")
              .merge(load_entry_education(), on="occ_code", how="left"))
    unassigned = merged[merged.entry_education.isna()]
    frame = merged[merged.entry_education.notna()][["occ_code", "occ_title", "entry_education", "emp_start", "emp_end"]] \
        .sort_values("occ_code").reset_index(drop=True)
    start_hidden, end_hidden = _suppressed_entries(start_key), _suppressed_entries(end_key)
    dropped = (_dropped_entries(start[~start.occ_code.isin(shared)], start_key, end_key,
                                {d["occ_code"] for d in end_hidden})
               + _dropped_entries(end[~end.occ_code.isin(shared)], end_key, start_key,
                                  {d["occ_code"] for d in start_hidden})
               + _unassigned_entries(unassigned, start_key, end_key) + start_hidden + end_hidden)
    return Sample(frame=frame, dropped=dropped, rule=SAMPLE_RULE)


def _base_exposure() -> pd.DataFrame:
    raw = pd.read_csv(profile_data.path("exposure"))
    raw = raw.assign(occ_code=raw[COLUMN_EXPOSURE_CODE].str[:SOC_CODE_LENGTH],
                     is_parent=raw[COLUMN_EXPOSURE_CODE].str.endswith(PARENT_SUFFIX))
    picked = []
    for code, group in raw.groupby("occ_code"):
        parent = group[group.is_parent]
        use = parent if len(parent) else group
        picked.append({"occ_code": code, **{k: float(use[v].mean()) for k, v in EXPOSURE_SOURCE_COLUMNS.items()}})
    return pd.DataFrame(picked, columns=["occ_code", *SCORE_COLUMNS])


def _hybrid_parts() -> dict:
    """OES aggregate code -> the 2018 SOC codes it combines (only codes that combine more than themselves)."""
    book = openpyxl.load_workbook(profile_data.path("hybrid_2019"), read_only=True)
    try:
        rows = list(book.worksheets[0].iter_rows(values_only=True))
    finally:
        book.close()
    start = next(i for i, r in enumerate(rows) if r[HYBRID_CODE_COLUMN] and str(r[HYBRID_CODE_COLUMN]).startswith(COLUMN_HYBRID_CODE)) + 1
    parts: dict = {}
    for r in rows[start:]:
        if r[HYBRID_CODE_COLUMN] and r[HYBRID_PART_COLUMN]:
            parts.setdefault(str(r[HYBRID_CODE_COLUMN]).strip(), []).append(str(r[HYBRID_PART_COLUMN]).strip())
    return {code: sorted(set(p)) for code, p in parts.items() if sorted(set(p)) != [code]}


def exposure_scores(rule: str = RULE_PARENT_CHILD) -> pd.DataFrame:
    """Occupation-level exposure (alpha, beta, gamma) on 6-digit codes: the .00 row, else the mean of the children.
    The default rule leaves out the bridge (708 of the 758 shared codes scored); pass `hybrid_bridge` for the bridge
    (717). Rule `hybrid_bridge` also scores each OES aggregate code whose 2018 SOC parts are all scored (unweighted mean)."""
    if rule not in (RULE_PARENT_CHILD, RULE_HYBRID_BRIDGE):
        raise ValueError(f"unknown exposure rule {rule!r}")
    base = _base_exposure()
    if rule == RULE_PARENT_CHILD:
        return base
    scored = base.set_index("occ_code")
    extra = []
    for code, parts in _hybrid_parts().items():
        if code not in scored.index and all(p in scored.index for p in parts):
            extra.append({"occ_code": code, **scored.loc[parts, list(SCORE_COLUMNS)].mean().to_dict()})
    return pd.concat([base, pd.DataFrame(extra, columns=base.columns)], ignore_index=True)


def _profile_pair(start_key: str, end_key: str, label: str) -> None:
    sample = shared_sample(start_key, end_key)
    frame = sample.frame
    print(f"occupations: {label} {start_key} to {end_key}: sample rule:", sample.rule)
    print(f"occupations: {label}: {len(frame)} shared codes; employment {int(frame.emp_start.sum()):,} ({start_key}) "
          f"and {int(frame.emp_end.sum()):,} ({end_key}); sample id {profile_data.sid(frame.occ_code)}")
    print(f"occupations: {label}: all-occupations totals {total_employment(start_key):,} ({start_key}), "
          f"{total_employment(end_key):,} ({end_key})")
    print(f"occupations: {label}: {len(sample.dropped)} dropped codes")
    for item in sample.dropped:
        emp = "n/a" if item["emp"] is None else f"{item['emp']:,}"
        print(f"  dropped {item['year_key']} {item['occ_code']} {item['occ_title']} emp {emp}: {item['reason']}")


def profile() -> None:
    """Print, for the build's main pair and then the official-2019 pair: the sample rule, the shared count, both
    totals, the sample id and every dropped code with employment and reason."""
    for (start_key, end_key), label in zip(PROFILE_PAIRS, ("main pair", "official pair")):
        _profile_pair(start_key, end_key, label)
    for key in ("oews_mb3_2019", "oews_mb3_2020"):
        for item in suppressed_oews(key):
            print(f"occupations: employment suppressed in {key}: {item['occ_code']} {item['occ_title']}")
