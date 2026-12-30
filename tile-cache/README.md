# Tile cache benchmark

Compare a first request with a repeat request for 42 simulated map tiles. The report combines a local PNG chart, a Mermaid flowchart, two LaTeX formulas, a clickable link and a table that spans three pages.

1. Download [tile-cache.zip](tile-cache.zip). Keep the ZIP intact.
2. Open [BranchPaper Markdown to PDF](https://branchpaper.com/markdown-to-pdf) and select the ZIP with the file picker. It contains [tile-cache.md](tile-cache.md) and [images/tile-times.png](images/tile-times.png).
3. Choose the **Clean** theme, select A4 or US Letter and use **Pages** to check the breaks. Select **Download PDF**.

## Check the output

| Reference | Page 1 | Page 2 | Page 3 |
| --- | --- | --- | --- |
| [A4](tile-cache-a4.pdf) | TILE-01 to TILE-05 | TILE-06 to TILE-32 | TILE-33 to TILE-42 |
| [US Letter](tile-cache-letter.pdf) | TILE-01 to TILE-03 | TILE-04 to TILE-28 | TILE-29 to TILE-42 |

Look for TILE-30. It falls on page 2 of the A4 copy and page 3 of the Letter copy. Each page repeats the column headings. The final bookmark opens the reproduction notes on page 3.

The first requests total 7,158 ms. Repeats total 2,172 ms, a reduction of 69.7%. Tiles 11, 25 and 39 exceed the 80 ms repeat target. Recalculate the figures and replace the PNG if you edit the data.

These reference files use the original text and Chromium. Changing the theme, fonts or print settings can shift page breaks. The BranchPaper team prepared this example with AI assistance. You may adapt the template and chart for your own reports.
