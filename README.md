# csv_to_db — Batch CSV Loader

Memory-efficient CSV to SQLite loader using Python stdlib only.
Loads 5 million rows using ~15 MB RAM on an 8 GB machine.

---

## The Problem

When you have a large CSV file and try to load it with pandas:

```python
df = pd.read_csv('data.csv')  # loads EVERYTHING into RAM at once
```

pandas needs roughly 2–5x the file size in RAM (depends on dtypes,
string interning, index size). On large files — your PC slows down
or crashes before it even finishes.

---

## The Solution — Batch Processing

Stream the file line by line. Insert in chunks. Free memory after
each batch. Peak RAM stays low no matter how big the file is.

```python
for row in reader:
    batch.append(row)
    if len(batch) >= 1000:
        cursor.executemany("INSERT INTO records VALUES (?,?,?,?)", batch)
        conn.commit()
        batch = []  # free memory after each batch
```

---

## Files

| File | Purpose |
|------|---------|
| `generate_data.py` | Generates test CSV (5M rows) |
| `csv_to_db.py` | Loads CSV into SQLite in batches |

---

## How to Run

Step 1 — generate the test CSV:
```bash
python generate_data.py
```

Step 2 — load into SQLite:
```bash
python csv_to_db.py
```

---

## Results (on my machine)

| Metric | Value |
|--------|-------|
| Total rows | 5,000,000 |
| Time | 46.72 sec |
| Speed | ~107,000 rows/sec |
| Peak RAM | ~15 MB |

> Note: Numbers are hardware-dependent.
> Results will vary based on SSD vs HDD, CPU speed,
> batch size, and data types in your CSV.

---

## What About pandas chunksize?

pandas actually supports chunked reading too:

```python
for chunk in pd.read_csv('data.csv', chunksize=1000):
    # process chunk
```

This project uses pure Python stdlib (`csv` + `sqlite3`) to:
- Show the concept without any dependencies
- Work in any environment without pip install
- Keep it simple and beginner-friendly

Both approaches are valid. The core idea is the same —
never load the whole file at once.

---

## Comparison

| Approach | RAM Usage | Works on large files? |
|----------|-----------|----------------------|
| `pd.read_csv()` full load | 2–5x file size | No — crashes |
| `pd.read_csv(chunksize=N)` | Low | Yes |
| This project (stdlib batch) | ~15 MB | Yes |

---

## Tech

- Python 3 (stdlib only — no pip install needed)
- sqlite3
- csv module

---

## Learning Goal

This project demonstrates the batch processing pattern —
a fundamental concept in data engineering for handling
files larger than available RAM.
