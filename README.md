# Markdown templates you can check against a PDF

Seven editable documents with A4 and US Letter reference PDFs. The first three have built-in previews. For the playtest, save the Markdown and choose **Open .md / ZIP** in the converter. The links open public examples. They contain no document uploads.

## Try one edit before you download

Open the [60-row log](https://branchpaper.com/markdown-to-pdf?utm_source=github.com&utm_medium=referral&utm_campaign=pdf_handoff&utm_content=intro_trail#case-trail) or the [one-page chart](https://branchpaper.com/markdown-to-pdf?utm_source=github.com&utm_medium=referral&utm_campaign=pdf_handoff&utm_content=intro_field#case-field) in a fresh tab. Select **Edit title**, type `Willow field audit`, then choose **Download PDF**. Search the PDF for the new title to check that you have your own copy.

- **Check the table.** Find `TR-060` on the last page. Switch from A4 to US Letter and see where `TR-023` moves.
- **Check the chart.** Look for a bar for each station (Alder, Birch and Cedar). A text search for the total can pass even when the image is missing.

| Document | Markdown | A4 | US Letter | Edit in your browser |
| --- | --- | --- | --- | --- |
| Lab meeting notes with data and Python | [Source](lab-notes.md) | [1 page](lab-notes-a4.pdf) | [1 page](lab-notes-letter.pdf) | [Open lab notes](https://branchpaper.com/markdown-to-pdf#case-lab) |
| README with an acceptance check | [Source](project-readme.md) | [1 page](project-readme-a4.pdf) | [1 page](project-readme-letter.pdf) | [Open README](https://branchpaper.com/markdown-to-pdf#case-readme) |
| 52-row inventory across page breaks | [Source](long-table.md) | [2 pages](long-table-a4.pdf) | [3 pages](long-table-letter.pdf) | [Open table](https://branchpaper.com/markdown-to-pdf#case-inventory) |
| Playtest handoff with 57 checks | [Source](playtest.md) | [3 pages](playtest-a4.pdf) | [3 pages](playtest-letter.pdf) | [Open converter](https://branchpaper.com/markdown-to-pdf) |
| Map tile cache report with a PNG, Mermaid and math | [ZIP](tile-cache/tile-cache.zip) · [Source](tile-cache/tile-cache.md) | [3 pages](tile-cache/tile-cache-a4.pdf) | [3 pages](tile-cache/tile-cache-letter.pdf) | [Import the ZIP](https://branchpaper.com/markdown-to-pdf) |
| 60 trail readings with six changes of page | [Source](trail-check/trail-audit.md) | [3 pages](trail-check/trail-audit-a4.pdf) | [3 pages](trail-check/trail-audit-letter.pdf) | [Open trail log](https://branchpaper.com/markdown-to-pdf?utm_source=github.com&utm_medium=referral&utm_campaign=pdf_handoff&utm_content=index_trail#case-trail) |
| One-week chart with a missing-image control | [ZIP](trail-check/field-kit.zip) | [1 page](trail-check/field-kit-a4.pdf) | [1 page](trail-check/field-kit-letter.pdf) | [Open chart](https://branchpaper.com/markdown-to-pdf?utm_source=github.com&utm_medium=referral&utm_campaign=pdf_handoff&utm_content=index_field#case-field) |

[Two PDF checks that page counts miss](trail-check/README.md) pairs the last two examples with a Python check. Find the six records that move and compare the same report with and without its chart.

## Reproduce a report with images

[Download the report ZIP](tile-cache/tile-cache.zip) and open it intact in [Markdown to PDF](https://branchpaper.com/markdown-to-pdf). Choose **Clean** and **Pages**. Find `TILE-30` on page 2 with A4, then change to Letter and find it on page 3. Check the PNG chart, both formulas and the flowchart against the [reference copies](tile-cache/README.md). In the example, a second fetch reduced total time by 69.7%. The timings are simulated so you can check the arithmetic or replace the data.

## What to check

[Try the pagination lab](pagination-lab.md) to simulate a missing record without changing the row count. Run the Python check against all six multi-page PDFs.

- **Lab notes.** Expand Results in the PDF reader’s bookmarks panel. The nested calculation should take you to the Python block. Replace the three readings and update the range yourself. The converter formats code without running it.
- **README.** Copy the Python function into an editor. Check the indentation inside the loop. The example counts two nonempty titles.
- **Long table.** Search for `LIB-049` in both files. It appears on page 2 of the A4 copy and page 3 of the Letter copy. The second page starts at `LIB-026` on A4 and `LIB-024` on Letter. These positions apply to the supplied text and paper sizes.

To check all 52 entries, run the following in the folder containing the PDFs with Python 3 and PyMuPDF installed.

```python
import re
import fitz

expected = [f"LIB-{n:03}" for n in range(1, 53)]
for paper in ("a4", "letter"):
    with fitz.open(f"long-table-{paper}.pdf") as doc:
        text = "\n".join(page.get_text() for page in doc)
        ids = re.findall(r"LIB-\d{3}", text)
        assert ids == expected, (paper, ids)
        print(paper, len(doc), "pages,", len(ids), "rows in order")
```

## A page count can miss a layout change

The fictional [playtest handoff](playtest.md) covers 19 behaviors on three input devices. Both exports span three pages, but QA-040 lands on page 2 on A4 and page 3 on US Letter. Follow the **Retest notes** bookmark to the final page. QA-029 and QA-054 also occur in the notes, so an ID count across the whole file would report two extra rows.

To verify both tables, install PyMuPDF in a Python environment and run the [check](check_exports.py) from the downloaded repository.

```sh
python -m pip install PyMuPDF
python check_exports.py
```

The check compares the IDs in table order, looks for repeated column labels, and checks the destination of the playtest notes bookmark. It does not assess clipping, type size or visual quality. Inspect the reference PDFs for those details.

## Make a copy for your project

Use **Edit title**, replace the practice data and choose **Download PDF**. The separate Print command uses your browser’s print settings and may change pagination or bookmarks. Remote images are represented by their alternative text. Put URLs in the document text if they must appear on paper.

Prepared by the BranchPaper team with AI assistance. The examples use fictional data. You can adapt the seven Markdown templates for your own projects. These exports were generated in Chromium on December 30–31, 2026. Single-document conversion is free without an account. The optional paid batch feature is for mind maps.
