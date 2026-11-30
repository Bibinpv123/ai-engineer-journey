# week1/make_csv.py
import csv, random
random.seed(1)
cats = ["laptop", "phone", "audio"]
rows = []
for i in range(1, 31):
    price = str(round(random.uniform(20, 1500), 2))
    date = f"2025-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}"
    if i % 7 == 0: price = ""            # missing price
    if i % 9 == 0: price = "-50"         # negative price
    if i % 11 == 0: date = "31/02/2025"  # bad date
    rows.append({"name": f"Product {i}", "category": random.choice(cats),
                 "price": price, "launched": date})
with open("week1/products.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader(); w.writerows(rows)
print("wrote 30 rows")

# run: uv run python week1/make_csv.py
