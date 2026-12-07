import time, os
import pandas as pd

df = pd.read_csv("sales_8.csv", dtype={"amount": str})
df["amount"] = df["amount"].str.replace(",", ".").astype(float)

def avg(fn):
    times = []
    for _ in range(3):
        t = time.perf_counter()
        fn()
        times.append(time.perf_counter() - t)
    return sum(times) / 3

def row(name, path, write, read, one):
    w, r, o = avg(write), avg(read), avg(one)
    mb = os.path.getsize(path) / 1024**2
    print(f"{name}: {mb:.2f} MB, yazma {w:.2f}s, oxuma {r:.2f}s, amount {o:.2f}s")

j = "s.jsonl"
row("JSONL", j,
    lambda: df.to_json(j, orient="records", lines=True, force_ascii=False),
    lambda: pd.read_json(j, lines=True),
    lambda: pd.read_json(j, lines=True)["amount"])
for c in ["snappy", "zstd"]:
    p = c + ".parquet"
    row(c, p,
        lambda: df.to_parquet(p, compression=c),
        lambda: pd.read_parquet(p),
        lambda: pd.read_parquet(p, columns=["amount"]))
