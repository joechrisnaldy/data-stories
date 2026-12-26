"""Write the three files derived from the provenance fragments in docs/prov/.

- docs/provenance-audit.md: the group fragments in order, each a part, with the duplicate-copy list last.
- docs/data-README.src.md: the data README template (rendered to data/README.md by the gate), from the groups'
  <group>-readme.md bullets and credit lines.
- the FILES table of profile_data.py: one entry per data file listed in docs/prov/<group>-files.json, frozen at the
  sha256 the file has on disk. A downloaded file must still have the sha256 its group recorded; a transcribed CSV
  (one with doc and quote columns) is frozen at its current hash, since its numeric columns were added after.
Rerun after any change to a fragment or a data file: python3 -I assemble_docs.py
"""
import csv
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROV = os.path.join(HERE, "docs", "prov")
PARTS = (
    ("pay", "Pay: ILOSTAT mean and median monthly earnings of employees"),
    ("cpi", "Prices in general: the consumer price index (SEKI and BIS)"),
    ("rice", "Rice: Bank Indonesia PIHPS and FAO GIEWS FPMA"),
    ("energy", "Electricity and the energy handbook: HEESI and the 1,300 VA tariff"),
    ("petrol", "Petrol: Premium and Pertalite retail prices"),
    ("scenarios", "The 2027 scenarios"),
)
AUDIT_HEAD = """# Provenance audit: Post 35 (idn-pay-prices)

Every variable and external figure the post leans on, with the defining document, its place and the verbatim quote.
Documents are stored under `sources/` (gitignored), each web page and PDF with a plain-text copy written by
`store_text.py`; the quotes are copied from those text copies, where `check_provenance.py` finds each exactly once
under the gate's own rule (PDF page = 1 plus the form feeds before the quote). Quotes from data files name the field
or cell. A data file's label is not a definition: each variable below is defined by its publisher's own description.
Each entry's last line says what the post may and may not say on the strength of the quote. This file is written by
`assemble_docs.py` from `docs/prov/<group>.md`; edit the fragments, not this file.
"""
README_HEAD = """# Data for this post

The data files stay out of the repository. Download each into this folder under the name below; `profile_data.py`
checks each against the hash it records and stops if a file differs. Bank Indonesia publishes no licence for its
data, and the energy ministry, the finance ministry and PLN publish no reuse terms, so their files and the stored
copies of cited documents are not committed; the post publishes figures derived from them, with credit. A CSV
here with `doc` and `quote` columns was transcribed from stored documents: each value not marked `computed` sits
inside a verbatim quote that `check_provenance.py` finds exactly once in the stored copy. Tariffs documented by PLN alone are used in the
computations and are not printed in the post.
"""
DASHES = re.compile("[\u2010-\u2015\u2212]")


def sha256(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def demote(text: str) -> str:
    """A fragment's body with its title line dropped and every heading one level lower."""
    lines = text.splitlines()
    if lines and lines[0].startswith("# "):
        lines = lines[1:]
    return "\n".join("#" + line if line.startswith("#") else line for line in lines).strip() + "\n"


def audit() -> str:
    parts = [AUDIT_HEAD]
    for n, (group, title) in enumerate(PARTS, start=1):
        with open(os.path.join(PROV, f"{group}.md"), encoding="utf-8") as f:
            parts.append(f"\n## Part {n}. {title}\n\n" + demote(f.read()))
    with open(os.path.join(PROV, "duplicates.md"), encoding="utf-8") as f:
        parts.append("\n## Appendix. Documents stored more than once\n\n" + demote(f.read()))
    return "".join(parts)


def readme() -> str:
    bullets, credits = [], []
    for group, _ in PARTS:
        with open(os.path.join(PROV, f"{group}-readme.md"), encoding="utf-8") as f:
            for line in f.read().splitlines():
                if line.startswith("- "):
                    bullets.append(line)
                elif line.startswith("Credits:"):
                    credits.append(line[len("Credits:"):].strip().rstrip("."))
    text = README_HEAD + "\n" + "\n".join(bullets) + "\n\nCredits: " + "; ".join(credits) + ".\n"
    prose = re.sub(r"`[^`]*`", "", text)
    if DASHES.search(text) or re.search(r"\d", prose):
        raise SystemExit("data README: a dash, or a digit outside backticks, in a readme fragment")
    return text


def transcribed(path: str) -> bool:
    if not path.endswith(".csv"):
        return False
    with open(path, encoding="utf-8", newline="") as f:
        header = next(csv.reader(f), [])
    return "doc" in header and "quote" in header


def files_block() -> str:
    entries, problems = [], []
    for group, _ in PARTS:
        with open(os.path.join(PROV, f"{group}-files.json"), encoding="utf-8") as f:
            for item in json.load(f):
                name = os.path.basename(item["file"])
                full = os.path.join(HERE, "data", name)
                actual = sha256(full)
                if actual != item["sha256"] and not transcribed(full):
                    problems.append(f"{name}: sha256 {actual} differs from the {group} record {item['sha256']}")
                entries.append((os.path.splitext(name)[0], name, actual))
    if problems:
        raise SystemExit("\n".join(problems))
    keys = [k for k, _, _ in entries]
    if len(keys) != len(set(keys)):
        raise SystemExit("two data files share a key")
    body = "".join(f'    "{k}": ("{n}",\n            "{h}"),\n' for k, n, h in entries)
    return "# BEGIN FILES (written by assemble_docs.py)\nFILES: dict = {\n" + body + "}\n# END FILES"


def write(rel: str, text: str) -> None:
    with open(os.path.join(HERE, rel), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {rel}")


def main() -> int:
    write(os.path.join("docs", "provenance-audit.md"), audit())
    write(os.path.join("docs", "data-README.src.md"), readme())
    with open(os.path.join(HERE, "profile_data.py"), encoding="utf-8") as f:
        source = f.read()
    block = re.compile(r"# BEGIN FILES \(written by assemble_docs.py\)\n.*?# END FILES", re.S)
    if len(block.findall(source)) != 1:
        raise SystemExit("profile_data.py: the FILES markers are missing or repeated")
    write("profile_data.py", block.sub(lambda _: files_block(), source))
    return 0


if __name__ == "__main__":
    sys.exit(main())
