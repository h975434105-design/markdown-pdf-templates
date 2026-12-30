# Markdown templates you can check against a PDF

Three editable documents, each with an A4 and a US Letter export. Use the source with your own Markdown editor or open a prefilled example in BranchPaper. The links open public examples. They contain no document uploads.

| Document | Markdown | A4 | US Letter | Edit in your browser |
| --- | --- | --- | --- | --- |
| Lab meeting notes with data and Python | [Source](lab-notes.md) | [1 page](lab-notes-a4.pdf) | [1 page](lab-notes-letter.pdf) | [Open lab notes](https://branchpaper.com/markdown-to-pdf#case-lab) |
| README with an acceptance check | [Source](project-readme.md) | [1 page](project-readme-a4.pdf) | [1 page](project-readme-letter.pdf) | [Open README](https://branchpaper.com/markdown-to-pdf#case-readme) |
| 52-row inventory across page breaks | [Source](long-table.md) | [2 pages](long-table-a4.pdf) | [3 pages](long-table-letter.pdf) | [Open table](https://branchpaper.com/markdown-to-pdf#case-inventory) |

## What to check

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

## Make a copy for your project

Use **Edit title**, replace the practice data and choose **Download PDF**. The separate Print command uses your browser’s print settings and may change pagination or bookmarks. Remote images are represented by their alternative text. Put URLs in the document text if they must appear on paper.

Prepared by the BranchPaper team with AI assistance. The examples use fictional data. You can adapt the three Markdown templates for your own projects. These exports were generated in Chromium on December 30, 2026. Single-document conversion is free without an account. The optional paid batch feature is for mind maps.
