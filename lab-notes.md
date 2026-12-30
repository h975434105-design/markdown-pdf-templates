# River sensor check

**Team meeting · 14 May**
Owner — Jo Park

## Question

Which light shield gives the most consistent reading on the bench?

## Method

1. Put each sensor 40 cm from the same lamp.
2. Wait 30 seconds for the reading to settle.
3. Record three measurements in lux.

## Results

| Shield | Run 1 | Run 2 | Run 3 | Range |
| --- | ---: | ---: | ---: | ---: |
| Open | 182 | 196 | 188 | 14 |
| Short | 176 | 180 | 179 | 4 |
| Long | 161 | 163 | 162 | 2 |

### Reproduce the calculation

```python
runs = [161, 163, 162]
print(max(runs) - min(runs))
```

## Decision

The long shield had the smallest spread in this trial. It also reduced the reading. Repeat the test outdoors before choosing a shield.

- Jo — repeat the test at noon.
- Lin — check readings against the reference meter.

> Practice data for a meeting handout. Replace the readings with your own.
