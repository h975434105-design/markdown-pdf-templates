# Tile cache benchmark

All 42 map tiles loaded faster on the second request. Of those, 39 met the 80 ms target. Tile 25 was the slowest repeat at 102 ms.

## Test method

This example uses simulated timings. For each tile, clear the cache, fetch the tile once, then fetch it again without clearing. Keep the viewport and network settings fixed.

~~~mermaid
flowchart LR
  A[Clear cache] --> B[First fetch] --> C[Repeat fetch] --> D[Log both times]
~~~

## Where did the cache help?

![First and repeat fetch times by tile. Repeat requests exceeded 80 ms for tiles 11, 25 and 39.](images/tile-times.png)

For tile 01, the repeat took $\frac{61}{173}$ of the first fetch time. The total time fell by about 70%.

$$
\frac{7158 - 2172}{7158} \times 100\% \approx 69.7\%
$$

Check the cache logs for tiles 11, 25 and 39 to see whether the server returned a cached tile.

## Timing log

All times are in milliseconds. Savings equal first fetch minus repeat fetch.

| Tile | First | Repeat | Saved | Repeat target |
| --- | ---: | ---: | ---: | --- |
| TILE-01 | 173 | 61 | 112 | Pass |
| TILE-02 | 177 | 51 | 126 | Pass |
| TILE-03 | 166 | 33 | 133 | Pass |
| TILE-04 | 188 | 43 | 145 | Pass |
| TILE-05 | 194 | 54 | 140 | Pass |
| TILE-06 | 172 | 57 | 115 | Pass |
| TILE-07 | 189 | 35 | 154 | Pass |
| TILE-08 | 192 | 42 | 150 | Pass |
| TILE-09 | 173 | 42 | 131 | Pass |
| TILE-10 | 144 | 55 | 89 | Pass |
| TILE-11 | 162 | 94 | 68 | Review |
| TILE-12 | 163 | 56 | 107 | Pass |
| TILE-13 | 138 | 45 | 93 | Pass |
| TILE-14 | 190 | 42 | 148 | Pass |
| TILE-15 | 185 | 42 | 143 | Pass |
| TILE-16 | 200 | 45 | 155 | Pass |
| TILE-17 | 158 | 64 | 94 | Pass |
| TILE-18 | 169 | 56 | 113 | Pass |
| TILE-19 | 176 | 66 | 110 | Pass |
| TILE-20 | 143 | 58 | 85 | Pass |
| TILE-21 | 199 | 48 | 151 | Pass |
| TILE-22 | 191 | 34 | 157 | Pass |
| TILE-23 | 138 | 34 | 104 | Pass |
| TILE-24 | 150 | 62 | 88 | Pass |
| TILE-25 | 139 | 102 | 37 | Review |
| TILE-26 | 154 | 53 | 101 | Pass |
| TILE-27 | 200 | 43 | 157 | Pass |
| TILE-28 | 203 | 36 | 167 | Pass |
| TILE-29 | 138 | 38 | 100 | Pass |
| TILE-30 | 193 | 32 | 161 | Pass |
| TILE-31 | 141 | 56 | 85 | Pass |
| TILE-32 | 159 | 49 | 110 | Pass |
| TILE-33 | 183 | 38 | 145 | Pass |
| TILE-34 | 199 | 32 | 167 | Pass |
| TILE-35 | 146 | 65 | 81 | Pass |
| TILE-36 | 184 | 65 | 119 | Pass |
| TILE-37 | 182 | 42 | 140 | Pass |
| TILE-38 | 157 | 54 | 103 | Pass |
| TILE-39 | 141 | 92 | 49 | Review |
| TILE-40 | 200 | 54 | 146 | Pass |
| TILE-41 | 146 | 38 | 108 | Pass |
| TILE-42 | 163 | 64 | 99 | Pass |

## Reproduce the comparison

The first fetches total 7,158 ms and repeats total 2,172 ms. If you replace the readings, recalculate the figures and update the chart before exporting with [BranchPaper](https://branchpaper.com/markdown-to-pdf).
