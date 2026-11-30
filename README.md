# Package Sorter

A function for a robotic arm that dispatches packages to the correct stack based on their volume and mass.

## Rules

- **Bulky:** volume (Width × Height × Length) ≥ 1,000,000 cm³, **or** any single dimension ≥ 150 cm
- **Heavy:** mass ≥ 20 kg

| Stack      | Condition                         |
|------------|-----------------------------------|
| `STANDARD` | Neither bulky nor heavy           |
| `SPECIAL`  | Either bulky or heavy (not both)  |
| `REJECTED` | Both bulky and heavy              |

## Usage

```python
from package_sorter import sort

sort(10, 10, 10, 5)        # "STANDARD"
sort(150, 1, 1, 1)         # "SPECIAL"
sort(200, 200, 200, 25)    # "REJECTED"
```

- `width`, `height`, `length` are in centimeters
- `mass` is in kilograms
- Negative values raise a `ValueError`

## Running the tests

Requires Python 3.6 or newer. No external packages needed.

```bash
python package_sorter.py
```

Expected output ends with:

```
8/8 tests passed
```

The test cases cover each stack as well as the exact boundary values (1,000,000 cm³, 150 cm, 20 kg) and values just below them.
