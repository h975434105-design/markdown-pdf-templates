# How to check a Markdown report before sharing the PDF

A colleague asks for a printable report from a coding assistant. The table has 60 rows and the chart summary still says 1,005 crossings. Can you sign off on it?

Run two comparisons. Check the assistant’s files against the source data first. Then check the exported PDF against those files. This separation tells you whether to repair a data transformation, a missing attachment or a layout problem.

## Give the report a clear contract

Keep the [original readings](trail-audit.md) separate from the working copy. Here is a task you can give an assistant with local file access, using only the fictional sample.

> Preserve all 60 rows in the same order, including every ID, date, station and count. Make a separate one-page summary for May 1 through May 7, inclusive. Sum crossings by station and give the combined total. Write the summary to field-kit.md and save the bar chart to images/counts.png. Reference that relative path in Markdown. Bundle those two files in field-kit.zip. List anything you couldn't create. Leave the original untouched.

You can also use the [ready-made ZIP](field-kit.zip) and skip the assistant. This is a controlled exercise, not a benchmark of a particular model.

## Catch a missing row even when the length is right

Here is a failure you can reproduce without editing any files. Run this Python snippet from the repository root.

```python
from pathlib import Path

lines = Path("trail-check/trail-audit.md").read_text(encoding="utf-8-sig").splitlines()
source = [line for line in lines if line.startswith("| TR-")]
assert len(source) == 60
candidate = source.copy()
candidate[22] = candidate[23]
assert len(candidate) == len(source)
for position, (expected, received) in enumerate(zip(source, candidate), 1):
    if expected != received:
        print(position, expected.split("|")[1].strip(), received.split("|")[1].strip())
        break
```

The output is `23 TR-023 TR-024`. The first and last records still match, but the middle is wrong. To try your own output, replace the simulated candidate with the table from your working copy. If formatting changes are allowed, compare normalized column values instead of raw lines.

For the first week, three stations times seven days gives 21 readings. Check 338 for Alder, 335 for Birch and 332 for Cedar. Those are 1,005 crossings. Someone walking out and back can pass the same counter twice, so the data cannot tell you how many people visited.

## Separate a change of page from a change of data

[Open the 60-row log](https://branchpaper.com/markdown-to-pdf?utm_source=github.com&utm_medium=referral&utm_campaign=pdf_handoff&utm_content=handoff_trail#case-trail), use **Clean** and **Pages**, and download A4 and Letter PDFs. Search for TR-023. It moves from page one to page two. TR-050 goes from page two to page three. Six rows move, yet the IDs and values match in order.

For the second test, [preview the complete chart](https://branchpaper.com/markdown-to-pdf?utm_source=github.com&utm_medium=referral&utm_campaign=pdf_handoff&utm_content=handoff_field#case-field) as a reference. Then open [Markdown to PDF](https://branchpaper.com/markdown-to-pdf) in two fresh tabs. Select [the document alone](field-kit.md) in one tab and the complete ZIP in the other. The missing-image warning in the first tab matters. Both exports still fit on one page. Both contain the total. Only the second includes the chart.

| Check | Reference pair | Evidence |
| --- | --- | --- |
| Row identity | [A4](trail-audit-a4.pdf) and [Letter](trail-audit-letter.pdf) | All 60 records, with column labels on each page |
| Chart presence | [Text only](md-alone-a4.pdf) and [complete report](field-kit-a4.pdf) | Zero images versus one |
| Chart readability | [A4](field-kit-a4.pdf) and [Letter](field-kit-letter.pdf) | Inspect names, labels and bar lengths visually |

![Weekly crossings by station. Alder 338, Birch 335, Cedar 332.](images/counts.png)

## Decide what to automate

[Run the Python check](README.md#check-all-five-files-in-python) to verify the supplied files. It uses PyMuPDF to inspect text and count images on each page. The expectations are specific to these examples. Update them for a different source document or template. Counting images alone cannot detect a swapped label or a clipped chart.

Prepared by the BranchPaper team with AI assistance on December 31, 2026. This browser converter does not call an AI model. Single-document PDF export is free without sign-in. A separate paid feature covers batch mind maps.
