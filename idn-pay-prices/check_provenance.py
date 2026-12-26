"""Check every provenance quote against its stored copy, under the gate's own quote rule.

Two kinds of quote are checked. Each provenance entry in docs/prov/<group>.md (a line '- **name** (`path`, ...)'
followed by a line holding the quote in double quotes), and each quote cell of a transcribed CSV in data/ (the
columns quote, value_quote and monthN_quote, each beside its doc column). A quote passes when, after the gate's
normalise(), it occurs exactly once in its document and starts and ends on whole tokens (gate/checks/sources.py).
A transcribed value must also appear inside its own quote, except on a row whose status is 'computed' (a mean of
the row's monthly values, each inside its own quote). Prints one line per failure and a count; exits 1 on any.
Run from the post folder: python3 -I check_provenance.py
"""
import csv
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from gate.checks.sources import _clean_occurrence, normalise  # noqa: E402

GROUPS = ("pay", "cpi", "rice", "energy", "petrol", "scenarios")
ENTRY = re.compile(r"^- \*\*.+?\*\* \(`([^`]+)`")
QUOTE_LINE = re.compile(r'^\s+"(.*)"\s*$')
QUOTE_COLUMNS = (("doc", "quote", None), ("value_doc", "value_quote", None),
                 ("month1_doc", "month1_quote", "month1_rp"), ("month2_doc", "month2_quote", "month2_rp"),
                 ("month3_doc", "month3_quote", "month3_rp"))
VALUE_COLUMNS = ("value", "tariff_rp_per_kwh", "price", "sales", "boe_per_unit")
_texts = {}


def doc_text(rel: str) -> str:
    """The normalised text of a stored document, path relative to the post folder ('#' locators dropped)."""
    rel = rel.split("#", 1)[0]
    if rel not in _texts:
        with open(os.path.join(HERE, rel), encoding="utf-8", errors="replace") as f:
            _texts[rel] = normalise(f.read())
    return _texts[rel]


def quote_fails(rel: str, quote: str) -> str:
    """'' when the quote passes; otherwise the reason."""
    if not os.path.exists(os.path.join(HERE, rel.split("#", 1)[0])):
        return "document missing"
    text, q = doc_text(rel), normalise(quote)
    count = text.count(q)
    if count != 1:
        return f"occurs {count} times"
    if not _clean_occurrence(text, q):
        return "does not start and end on whole tokens"
    return ""


def md_entries(path: str) -> list:
    """(line number, document path, quote) for each provenance entry of one fragment."""
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    out = []
    for i, line in enumerate(lines):
        m = ENTRY.match(line)
        if not m:
            continue
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        q = QUOTE_LINE.match(nxt)
        out.append((i + 1, m.group(1), q.group(1) if q else None))
    return out


def csv_rows(path: str) -> list:
    """(row number, document path, quote, value or None) for each quote cell of a transcribed CSV."""
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        if "quote" not in (reader.fieldnames or []):
            return []
    out = []
    value_col = next((c for c in rows[0] if c not in ("doc", "quote") and not c.endswith("_numeric")
                      and c in VALUE_COLUMNS), None) if rows else None
    for n, row in enumerate(rows, start=2):
        for doc_col, quote_col, month_value in QUOTE_COLUMNS:
            doc, quote = row.get(doc_col), row.get(quote_col)
            if not doc or not quote:
                continue
            value = row.get(month_value) if month_value else None
            if doc_col == "doc" and value_col and row.get("status") != "computed" and not row.get("value_quote"):
                value = row.get(value_col)
            if doc_col == "value_doc" and value_col and row.get("status") != "computed":
                value = row.get(value_col)
            out.append((n, doc, quote, value))
    return out


def main() -> int:
    failures, checked = [], 0
    for group in GROUPS:
        path = os.path.join(HERE, "docs", "prov", f"{group}.md")
        for line, rel, quote in md_entries(path):
            checked += 1
            if quote is None:
                failures.append(f"docs/prov/{group}.md:{line}: entry has no quote line")
                continue
            why = quote_fails(rel, quote)
            if why:
                failures.append(f"docs/prov/{group}.md:{line}: {rel}: {why}: {quote[:70]!r}")
    for path in sorted(glob.glob(os.path.join(HERE, "data", "*.csv"))):
        name = os.path.relpath(path, HERE)
        for row, rel, quote, value in csv_rows(path):
            checked += 1
            why = quote_fails(rel, quote)
            if not why and value and normalise(value) not in normalise(quote):
                why = f"value {value!r} is not inside its quote"
            if why:
                failures.append(f"{name}:{row}: {rel}: {why}: {quote[:70]!r}")
    for f in failures:
        print(f)
    print(f"{checked} quotes checked, {len(failures)} failed")
    return 1 if failures or not checked else 0


if __name__ == "__main__":
    sys.exit(main())
