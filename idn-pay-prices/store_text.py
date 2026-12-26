"""Write a plain-text copy of each stored source document, for the gate's source check and the provenance audit.

docs/sources.json pins each copy's sha256. A web page (.htm, .html) loses its scripts, styles and markup and gets
its own <title> as the first line; a transcript a page carries only in a JSON-LD script is kept at the end. A PDF is converted by pdftotext -layout, which keeps table rows on one line and
separates pages with form feeds, so a quote's PDF page is one plus the number of form feeds before it. Each copy is
written beside its original with the extension .txt. Run after capturing: python3 -I store_text.py [sources/<folder> ...]
(no argument: every folder under sources/).
"""
import hashlib
import html
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = os.path.join(HERE, "sources")
PAGE_EXTS = (".htm", ".html")
CHARSET = re.compile(rb"charset=[\"']?([\w-]+)", re.I)
TITLE = re.compile(r"<title[^>]*>(.*?)</title>", re.S | re.I)
LD_JSON = re.compile(r"<script[^>]*application/ld\+json[^>]*>(.*?)</script>", re.S | re.I)


def ld_transcripts(text: str) -> list:
    """The 'transcript' strings of a page's JSON-LD blocks."""
    found = []
    for block in LD_JSON.findall(text):
        try:
            data = json.loads(block)
        except json.JSONDecodeError:
            continue
        for item in data if isinstance(data, list) else [data]:
            if isinstance(item, dict) and isinstance(item.get("transcript"), str):
                found.append(" ".join(item["transcript"].split()))
    return found


def page_text(path: str) -> str:
    """The visible text of a web page, its <title> first."""
    with open(path, "rb") as f:
        raw = f.read()
    found = CHARSET.search(raw[:4096])
    text = raw.decode(found.group(1).decode() if found else "utf-8", "replace")
    title = TITLE.search(text)
    body = re.sub(r"<(script|style|noscript)\b.*?</\1>", " ", text, flags=re.S | re.I)
    body = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", body)).split())
    head = " ".join(html.unescape(title.group(1)).split()) if title else ""
    tail = "".join("\n\nTranscript: " + t for t in ld_transcripts(text))
    return (head + "\n\n" if head else "") + body + tail + "\n"


def pdf_text(path: str) -> str:
    done = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, check=True)
    return done.stdout.decode("utf-8", "replace")


def write(out: str, text: str) -> None:
    with open(out, "w", encoding="utf-8") as f:
        f.write(text if text.endswith("\n") else text + "\n")
    with open(out, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    print(f"{digest[:12]}  {len(text):>9} chars  {os.path.relpath(out, HERE)}")


def main(folders: list) -> None:
    count = 0
    if not folders:
        folders = [os.path.join(SOURCES, name) for name in sorted(os.listdir(SOURCES))]
    for base in folders:
        base = os.path.abspath(base)
        if not os.path.isdir(base) or os.path.dirname(base) != SOURCES:
            raise SystemExit(f"not a folder under sources/: {base}")
        for name in sorted(os.listdir(base)):
            stem, ext = os.path.splitext(name)
            source = os.path.join(base, name)
            if ext.lower() in PAGE_EXTS:
                write(os.path.join(base, stem + ".txt"), page_text(source))
            elif ext.lower() == ".pdf":
                write(os.path.join(base, stem + ".txt"), pdf_text(source))
            else:
                continue
            count += 1
    print(f"{count} text copies written")


if __name__ == "__main__":
    main(sys.argv[1:])
