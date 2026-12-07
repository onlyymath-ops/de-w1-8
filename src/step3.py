import csv, time, tracemalloc
from collections import defaultdict

def read_rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f)

tracemalloc.start()
start = time.perf_counter()
totals = defaultdict(float)
bad = 0
for r in read_rows("sales_8.csv"):
    try:
        amount = float(r["amount"])
    except ValueError:
        bad += 1
        amount = float(r["amount"].replace(",", "."))
    totals[(r["category"], r["store"])] += amount

seconds = time.perf_counter() - start
peak = tracemalloc.get_traced_memory()[1] / 1024**2
for key, value in sorted(totals.items()):
    print(key, round(value, 2))
print("Vergullu setir:", bad)
print("Cemi:", round(sum(totals.values()), 2))
print(f"Vaxt: {seconds:.2f} s, yaddas: {peak:.2f} MB")
