"""Read six local PDFs, then simulate a dropped row and a duplicate in memory."""
from collections import Counter
from itertools import zip_longest
from pathlib import Path
import re
import sys

import pymupdf

SAMPLES = (
    ("tile-cache/tile-cache", r"TILE-\d{2}", "Tile First Repeat Saved Repeat target"),
    ("long-table", r"LIB-\d{3}", "Asset ID Item Shelf Status"),
    ("playtest", r"QA-\d{3}", "ID Input Expected behavior Status"),
)


def first_difference(expected, actual):
    for pos, (want, got) in enumerate(zip_longest(expected, actual), 1):
        if want != got:
            return f"row {pos} expected {want or '<end>'}, got {got or '<end>'}"
    return None


def inspect(stem, pattern, header, paper):
    source = stem.with_suffix(".md").read_text(encoding="utf-8")
    expected = re.findall(rf"^\|\s*({pattern})\s*\|", source, re.M)
    if not expected or len(expected) != len(set(expected)):
        raise ValueError(f"{stem.name} needs a nonempty list of unique source IDs")
    path = stem.with_name(f"{stem.name}-{paper}.pdf")
    with pymupdf.open(path) as doc:
        pages = [page.get_text() for page in doc]

    rows = []
    for number, text in enumerate(pages, 1):
        # Each sample has a single table. The playtest's notes repeat two IDs.
        table = text.partition("Retest notes")[0] if stem.name == "playtest" else text
        ids = re.findall(rf"\b{pattern}\b", table)
        if not ids:
            raise ValueError(f"{path.name} page {number} has no table IDs")
        above = " ".join(table.partition(ids[0])[0].split())
        if not above.endswith(header):
            raise ValueError(f"{path.name} page {number} needs its column labels")
        rows.append(ids)

    actual = [item for group in rows for item in group]
    error = first_difference(expected, actual)
    if error:
        raise ValueError(f"{path.name} {error}")
    spans = " | ".join(f"{group[0]}..{group[-1]}" for group in rows)
    mentions = sum(len(re.findall(rf"\b{pattern}\b", text)) for text in pages)
    print(f"{path.name}  {len(actual)} rows, {mentions} mentions  {spans}")
    return expected, rows


def simulate(expected, rows):
    # Replace the first ID on the last page with the previous page's final ID.
    copy = [group[:] for group in rows]
    copy[-1][0] = copy[-2][-1]
    broken = [item for group in copy for item in group]
    missing = list((Counter(expected) - Counter(broken)).elements())
    extra = list((Counter(broken) - Counter(expected)).elements())
    error = first_difference(expected, broken)
    if not error or not missing or not extra:
        raise RuntimeError("The test missed the injected error")
    print(f"Simulation  {len(copy)} pages, {len(broken)} rows, {error}")
    print(f"Missing {missing}, extra {extra}")


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    for name, pattern, header in SAMPLES:
        for size in ("a4", "letter"):
            source_ids, groups = inspect(root / name, pattern, header, size)
            if name == "playtest" and size == "letter":
                simulate(source_ids, groups)
