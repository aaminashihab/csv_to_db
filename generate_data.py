import csv
import random

rows = 5_000_000  

print("Starting CSV generation...")
print(f"Target: {rows:,} rows")
print("")

with open('data.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['id', 'name', 'age', 'salary'])

    for i in range(rows):
        writer.writerow([
            i,
            f'User_{i}',
            random.randint(18, 60),
            random.randint(30000, 100000)
        ])

        if i % 1_000 == 0 and i != 0:
            print(f"  Progress: {i:,} / {rows:,}")

print("")
print(f"Done! {rows:,} rows saved to data.csv")