# Testing PDF pagination when a missing row leaves the count unchanged

Open page 3 of the [US Letter playtest](playtest-letter.pdf). Its first row, `QA-040`, checks that a keyboard player’s velocity resets after respawning. Now open page 3 of the [A4 playtest](playtest-a4.pdf). That page starts at `QA-044`. Did four checks disappear?

Turn back one page. The A4 table fits four more rows before the break. Both PDFs have three pages, both contain the same 57 checks, and both are correct. A test that pins `QA-040` to page 3 for every paper size would flag a good export.

Now imagine a renderer that repeats the last row of page 2 in place of the first row of page 3. The page count, total row count and even the number of rows on each page would all pass. The tester would miss a keyboard check.

You can reproduce this failure with three fictional tables, six PDFs and a short Python script.

## Start with the source rows

Each table has a unique ID in its first column. Read those IDs in order from the Markdown source. That gives you an independent list to check after export. For these samples, the rows look like this.

```text
| QA-039 | Gamepad | Collision costs one life | PASS |
| QA-040 | Keyboard | Respawn clears velocity | PASS |
```

Download this repository and run the following commands from its root in a Python environment. The [lab script](pagination_lab.py) reads the files locally. It makes the deliberate error in a copy of the extracted IDs in memory and leaves the files untouched.

```sh
python -m pip install PyMuPDF
python pagination_lab.py
```

## Compare all six files

These are the first and last IDs on each page of the reference PDFs, measured with PyMuPDF 1.26.7. Follow a paper-size link to inspect the corresponding file.

| Markdown source | PDF | Page 1 | Page 2 | Page 3 |
| --- | --- | --- | --- | --- |
| [42 tile timings](tile-cache/tile-cache.md) | [A4](tile-cache/tile-cache-a4.pdf) | TILE-01–04 | TILE-05–31 | TILE-32–42 |
| [42 tile timings](tile-cache/tile-cache.md) | [Letter](tile-cache/tile-cache-letter.pdf) | TILE-01–03 | TILE-04–28 | TILE-29–42 |
| [52 library items](long-table.md) | [A4](long-table-a4.pdf) | LIB-001–025 | LIB-026–052 | — |
| [52 library items](long-table.md) | [Letter](long-table-letter.pdf) | LIB-001–023 | LIB-024–048 | LIB-049–052 |
| [57 playtest checks](playtest.md) | [A4](playtest-a4.pdf) | QA-001–016 | QA-017–043 | QA-044–057 |
| [57 playtest checks](playtest.md) | [Letter](playtest-letter.pdf) | QA-001–014 | QA-015–039 | QA-040–057 |

The inventory gains a page on Letter. The tile report stays at three pages, and `TILE-30` moves from page 2 to page 3. One useful regression test compares the full ID sequence on every export. A separate layout test can compare page boundaries when you have fixed the paper size, fonts, margins and content.

## Avoid two counting traps

**Notes can inflate the count.** Searching a whole playtest PDF for `QA-` followed by three digits finds 59 matches. The final section, *Retest notes*, refers back to `QA-029` and `QA-054`. Stopping at that heading leaves 57 table rows. Removing duplicates from the whole document would hide genuine repeated rows too.

**A row count ignores missing column labels.** Check that the full sequence of labels immediately precedes the first ID on each page in the extracted text. On page 3 of the Letter inventory, for example, the four items at the end of the table still need the labels *Asset ID*, *Item*, *Shelf* and *Status*.

## Inject one error at a page break

For the Letter playtest, copy the extracted page lists and replace the first ID on the last page with the previous page’s final ID.

```python
copy = [group[:] for group in rows]
copy[-1][0] = copy[-2][-1]
```

The script prints the first difference and the change in the number of occurrences of each ID.

```text
Simulation  3 pages, 57 rows, row 40 expected QA-040, got QA-039
Missing ['QA-040'], extra ['QA-039']
```

The ordered comparison also catches two rows trading places, even when every ID occurs exactly once. The script uses `zip_longest` so a missing final row is visible after the shorter sequence runs out.

## Decide what still needs a visual check

These fixtures use one table per document, stable IDs and a predictable text extraction order. For a report with IDs in captions or several tables, locate the table and its ID column first. Compare the other cells too if a wrong value would change a decision. An intact ID cannot tell you that a `RETEST` status changed to `PASS`.

Open the PDFs at the page breaks and check that the header is legible, the columns align and the first and last rows are fully visible. Text extraction can still find content under an overlapping graphic. For additional checks on these fixtures, [check_exports.py](check_exports.py) verifies the playtest bookmark destination and counts graphics and bookmarks in the tile report.

*Prepared by the BranchPaper team with AI assistance. The sample data is fictional.*
