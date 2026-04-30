import sqlite3
import csv
import time

CSV_PATH = 'data.csv'
DB_PATH  = 'output.db'
BATCH    = 1000

print("\n========================================")
print("  CSV → SQLite Batch Loader")
print("========================================")
print(f"  Source : {CSV_PATH}")
print(f"  Target : {DB_PATH}")
print(f"  Batch  : {BATCH} rows")
print("========================================\n")

conn   = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS records (
        id     INTEGER,
        age    INTEGER,
        salary INTEGER
    )
""")
conn.commit()

total     = 0
batch     = []
start     = time.time()

with open(CSV_PATH, 'r') as f:
    reader = csv.reader(f)
    next(reader)  # skip header

    for row in reader:
        batch.append(row)

        if len(batch) >= BATCH:
            cursor.executemany(
                "INSERT INTO records VALUES (?,?,?,?)", batch
            )
            conn.commit()
            total += len(batch)
            batch  = []

            elapsed = time.time() - start
            speed   = int(total / elapsed)
            print(f"\r  Inserted {total:,} rows | {speed:,} rows/sec", end='', flush=True)

    if batch:
        cursor.executemany("INSERT INTO records VALUES (?,?,?,?)", batch)
        conn.commit()
        total += len(batch)

conn.close()

elapsed = time.time() - start
print(f"\n\n========================================")
print(f"  Done!")
print(f"  Total rows : {total:,}")
print(f"  Time       : {elapsed:.2f} sec")
print(f"  Avg speed  : {int(total/elapsed):,} rows/sec")
print(f"========================================\n")