# Reading list release 1.4

## Input

Use one book title per line. Blank lines separate sections in the draft.

## Count the titles

```python
def count_titles(lines):
    total = 0
    for line in lines:
        if line.strip():
            total += 1
    return total

print(count_titles(["Tides", "", "Dunes"]))
```

## Acceptance check

- Expected output is 2
- Keep the two titles in their original order
- Skip empty lines, even if they contain spaces
