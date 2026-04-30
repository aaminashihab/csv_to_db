# csv_to_db

Memory-efficient CSV to SQLite loader.
Loads 5 million rows using only ~15 MB RAM.

## Problem
- 8 GB RAM machine
- 8 GB CSV file (5 million rows)
- Loading with pandas = crash (needs 2-3x file size in RAM)

## Solution
Stream the file line-by-line and insert in batches.
Peak memory stays under 15 MB — no matter the file size.

## Files
| File | Purpose |
|------|---------|
| `generate_data.py` | Creates test CSV (5M rows) |
| `csv_to_db.py` | Loads CSV into SQLite in batches |

## How to Run

Step 1 — generate the CSV:
```bash
python generate_data.py
```

Step 2 — load into SQLite:
```bash
python csv_to_db.py
```

## Key Concept
```python
# Instead of this (loads everything into RAM):
df = pd.read_csv('data.csv')  # CRASH on large files

# Do this (streams line by line):
for row in reader:
    batch.append(row)
    if len(batch) >= 1000:
        cursor.executemany("INSERT ...", batch)
        batch = []  # free memory after each batch
```

## Tech
- Python 3 (no extra libraries needed)
- SQLite3
- csv module