import sys, csv, time, resource
from collections import defaultdict

m = sys.argv[1]
t = time.perf_counter()
if m == "generator":
    res = defaultdict(float)
    with open("sales_8.csv", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            res[(r["category"], r["store"])] += float(r["amount"].replace(",", "."))
elif m == "pandas":
    import pandas as pd
    res = defaultdict(float)
    for ch in pd.read_csv("sales_8.csv", chunksize=100000, dtype={"amount": str}):
        ch["amount"] = ch["amount"].str.replace(",", ".").astype(float)
        for k, v in ch.groupby(["category", "store"])["amount"].sum().items():
            res[k] += v
else:
    import duckdb
    q = """SELECT category, store, SUM(CAST(replace(amount, ',', '.') AS DOUBLE))
           FROM read_csv('sales_8.csv', header=true, all_varchar=true)
           GROUP BY category, store"""
    res = {(c, s): v for c, s, v in duckdb.sql(q).fetchall()}
sec = time.perf_counter() - t
mem = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
total = sum(res.values())
print(f"{m}: qrup {len(res)}, cem {total:.2f}, vaxt {sec:.2f}s, yaddas {mem:.0f}MB")
