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


def verify_tiles(paper):
    path = ROOT / "tile-cache" / f"tile-cache-{paper}.pdf"
    with fitz.open(path) as doc:
        pages = [page.get_text() for page in doc]
        assert len(doc) == 3
        assert all("Repeat target" in page for page in pages)
        assert re.findall(r"TILE-\d{2}", "".join(pages)) == [f"TILE-{n:02}" for n in range(1, 43)]
        guide = (path.parent / "README.md").read_text(encoding="utf8")
        row = next(line for line in guide.splitlines() if line.startswith("| [") and path.name in line)
        expected = re.findall(r"(TILE-\d{2}) to (TILE-\d{2})", row)
        actual = []
        for number, text in enumerate(pages, 1):
            ids = re.findall(r"TILE-\d{2}", text)
            if not ids:
                raise ValueError(f"{path.name}: no data on page {number}")
            actual.append((ids[0], ids[-1]))
        if actual != expected:
            raise ValueError(f"{path.name}: guide says {expected}, PDF has {actual}")
        assert "TILE-30" in pages[1 if paper == "a4" else 2]
        assert len(doc[0].get_image_info()) == 4
        assert len(doc.get_toc()) == 5
        assert any(link.get("uri") == "https://branchpaper.com/markdown-to-pdf"
                   for page in doc for link in page.get_links())
        print(f"{path.name}: 42 rows, 4 graphics, 5 bookmarks and an active link")


if __name__ == "__main__":
    for size in ("a4", "letter"):
        verify_tiles(size)
    for name in ("long-table", "playtest"):
        for size in ("a4", "letter"):
            verify(name, size)
