"""Check the supplied trail PDFs. Requires Python 3 and PyMuPDF."""
from pathlib import Path
from collections import Counter
import re
import zipfile
import fitz

HERE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_pdf(name, pages, images):
    with fitz.open(HERE / name) as pdf:
        require(len(pdf) == pages, f"{name} page count")
        count = sum(len(page.get_image_info()) for page in pdf)
        require(count == images, f"{name} expected {images} images, got {count}")
        return [" ".join(page.get_text().split()) for page in pdf]


def check():
    rows = [[s.strip() for s in line.strip("|").split("|")]
            for line in (HERE / "trail-audit.md").read_text(encoding="utf-8-sig").splitlines()
            if line.startswith("| TR-")]
    ids = [r[0] for r in rows]
    require(ids == [f"TR-{i:03}" for i in range(1, 61)], "Check the source IDs")
    locations = {}
    for paper in ("a4", "letter"):
        text = read_pdf(f"trail-audit-{paper}.pdf", 3, 0)
        ordered = []
        for n, page in enumerate(text, 1):
            found = re.findall(r"TR-\d{3}", page)
            require(found and "Record Date Station Crossings" in page,
                    f"{paper} p{n} missing rows or header")
            ordered.extend((key, n) for key in found)
            print(paper, n, found[0], found[-1])
        require([key for key, _ in ordered] == ids, f"{paper} missing, extra or reordered IDs")
        locations[paper] = dict(ordered)
        for row in rows:
            require(" ".join(row) in text[locations[paper][row[0]] - 1], f"{paper} {row[0]}")
    moved = [key for key in ids if locations["a4"][key] != locations["letter"][key]]
    print("Changed pages:", ", ".join(moved))
    require(moved == [f"TR-{i:03}" for i in (23, 24, 48, 49, 50, 51)], "Page break change")
    totals = Counter()
    for _, date, station, count in rows:
        if 1 <= int(date.split()[1]) <= 7:
            totals[station] += int(count)
    require(totals == {"Alder": 338, "Birch": 335, "Cedar": 332}, "Check first week")
    with zipfile.ZipFile(HERE / "field-kit.zip") as z:
        md = z.read("field-kit.md").decode("utf-8-sig").splitlines()
        require(md == (HERE / "field-kit.md").read_text(encoding="utf-8-sig").splitlines(), "Text changed")
        path = "images/counts.png"
        require(any(f"]({path})" in line for line in md), "Relative image path")
        require(z.read(path) == (HERE / path).read_bytes(), "Different chart in ZIP")
    for name, images in [("md-alone-a4.pdf", 0), ("field-kit-a4.pdf", 1), ("field-kit-letter.pdf", 1)]:
        page = read_pdf(name, 1, images)[0]
        require(all(str(n) in page for n in [*totals.values(), sum(totals.values())]), name)
        if images == 0:
            require("Weekly station counts" in page, "Missing alt text")
        print(name, "images", images, "crossings", sum(totals.values()))


if __name__ == "__main__":
    check()
