"""Check table order, repeated headers and section bookmarks. Requires PyMuPDF."""
import re
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parent


def verify(stem, paper):
    path = ROOT / f"{stem}-{paper}.pdf"
    source = (ROOT / f"{stem}.md").read_text(encoding="utf-8")
    expected = re.findall(r"^\| ((?:LIB|QA)-\d{3}) \|", source, re.M)
    if not expected:
        raise ValueError("Cannot find table rows in the Markdown source")
    with fitz.open(path) as pdf:
        pages = [page.get_text() for page in pdf]
        table = "\n".join(pages).split("Retest notes")[0]
        actual = re.findall(r"(?:LIB|QA)-\d{3}", table)
        if actual != expected:
            first = next((i for i, pair in enumerate(zip(expected, actual))
                          if pair[0] != pair[1]), min(len(actual), len(expected)))
            raise ValueError(f"{path.name}: inspect row {first+1}, "
                             f"expected {expected[first:first+1]}, got {actual[first:first+1]}")
        header = "Expected behavior" if stem == "playtest" else "Asset ID"
        for number, page in enumerate(pages, 1):
            before_notes = page.split("Retest notes")[0]
            if re.search(r"(?:LIB|QA)-\d{3}", before_notes) and header not in before_notes:
                raise ValueError(f"{path.name}: check header on page {number}")
        if stem == "playtest":
            destinations = [p for _, title, p in pdf.get_toc() if title == "Retest notes"]
            real = [n for n, text in enumerate(pages, 1) if "Retest notes" in text]
            if not real or destinations != real:
                raise ValueError(f"{path.name}: check the Retest notes bookmark")
        print(f"{path.name}: {len(actual)} rows in order across {len(pages)} pages")


if __name__ == "__main__":
    for name in ("long-table", "playtest"):
        for size in ("a4", "letter"):
            verify(name, size)
