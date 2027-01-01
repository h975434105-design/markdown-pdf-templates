# Two PDF checks that page counts miss

Both versions of a 60-row table have three pages. Six records change pages. Both copies of a weekly report fit on one page and say 1,005 crossings. Only one contains a chart. These small examples use fictional trail counters and can be checked without an account.

[How to check a Markdown report before sharing the PDF](report-handoff.md) · [中文版](agent-handoff-zh.md)

## Which rows moved?

Open [the 60-row table in Markdown to PDF](https://branchpaper.com/markdown-to-pdf?utm_source=github.com&utm_medium=referral&utm_campaign=pdf_handoff&utm_content=lab_trail#case-trail) or save [trail-audit.md](trail-audit.md). Leave **Clean** selected, choose **Pages**, and use **Download PDF** for each paper size. Search for `TR-023` and `TR-050` in your reader. Check the header at the top of each continuation page.

| Paper | Page 1 | Page 2 | Page 3 |
| --- | --- | --- | --- |
| [A4](trail-audit-a4.pdf) | TR-001–024 | TR-025–051 | TR-052–060 |
| [US Letter](trail-audit-letter.pdf) | TR-001–022 | TR-023–047 | TR-048–060 |

In Letter, rows 23 and 24 moved to page 2. Rows 48 through 51 moved to page 3. The ordered IDs and their values stayed intact. These breaks apply to the supplied text and settings. For a different report, compare ordered keys before deciding whether a change in layout matters.

## Can a one-page report lose a chart?

1. In a fresh [converter](https://branchpaper.com/markdown-to-pdf) tab, open only [field-kit.md](field-kit.md). The relative reference `![Weekly station counts](images/counts.png)` names a file the browser has not received. Look for the unavailable image warning. The [text-only control](md-alone-a4.pdf) prints the alternative text.
2. Open [field-kit.zip](field-kit.zip) intact in a fresh tab. It contains exactly that Markdown file and [images/counts.png](images/counts.png). You can also [load the complete example](https://branchpaper.com/markdown-to-pdf?utm_source=github.com&utm_medium=referral&utm_campaign=pdf_handoff&utm_content=lab_field#case-field). Compare [A4](field-kit-a4.pdf) and [Letter](field-kit-letter.pdf). Each has one embedded image.
3. Cross-check the chart with the first seven days of the table. Alder has 338 crossings, Birch 335 and Cedar 332. Their sum is 1,005. The number is still there in the control, so searching for it alone would miss the problem.

## Check all five files in Python

Download the repository, then run these commands from its root in a virtual environment.

```sh
python -m pip install PyMuPDF
python trail-check/check.py
```

[check.py](check.py) reads local files. It checks ordered IDs, values, repeated headers, page membership, the ZIP contents, totals, and rendered image counts. It cannot judge clipping or whether a chart tells the truth. Open the PDFs for a visual review.

The BranchPaper team prepared this lab with AI assistance on December 31, 2026. The four positive examples came from the live converter in Chromium and the missing-image control came from the matching local build. You may adapt these two sample documents and the chart for your own reports. Single-document PDF export is free. A separate paid pass covers batch mind maps.

More detail on [long tables](https://branchpaper.com/guides/markdown-to-pdf-long-tables) and [local images](https://branchpaper.com/guides/markdown-to-pdf-images).
