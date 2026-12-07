import csv, re, os, duckdb
import pyarrow.parquet as pq

F = "sales_8.csv"
rows = bad = 0
bad_sum = 0.0
for r in csv.DictReader(open(F, encoding="utf-8", newline="")):
    rows += 1
    if "," in r["amount"]:
        bad += 1
        bad_sum += float(r["amount"].replace(",", "."))
sample = next(l.strip() for l in open(F, encoding="utf-8") if "Bakı" in l)

def parse(path, pattern):
    return [m.groups() for l in open(path, encoding="utf-8") if (m := re.match(pattern, l.strip()))]

f4 = {n: tuple(map(float, v)) for n, *v in parse("step4.txt", r"(\w+): ([\d.]+) MB, yazma ([\d.]+)s, oxuma ([\d.]+)s, amount ([\d.]+)s")}
runs = parse("step5.txt", r"(\w+): qrup (\d+), cem ([\d.]+), vaxt ([\d.]+)s, yaddas (\d+)MB")
f5 = {}
for m in ["generator", "pandas", "duckdb"]:
    x = [r for r in runs if r[0] == m]
    f5[m] = (sum(float(r[3]) for r in x) / len(x), sum(float(r[4]) for r in x) / len(x), x[0][2])

gen = {(c, s): float(v) for c, s, v in parse("step3.txt", r"\('(.+?)', '(.+?)'\) ([\d.]+)$")}
q = f"""SELECT category, store, SUM(CAST(replace(amount, ',', '.') AS DOUBLE))
        FROM read_csv('{F}', header=true, all_varchar=true) GROUP BY category, store"""
duck = {(c, s): v for c, s, v in duckdb.sql(q).fetchall()}
diff = max(abs(gen[k] - duck[k]) for k in duck)
total = sum(duck.values())
types = {r[0]: r[1] for r in duckdb.sql(f"DESCRIBE SELECT * FROM '{F}'").fetchall()}
groups = pq.ParquetFile("zstd.parquet").metadata.num_row_groups
size = os.path.getsize(F) / 1024**2
small = min(f4, key=lambda n: f4[n][0])
quick = min(f4, key=lambda n: f4[n][2])
column = min(f4, key=lambda n: f4[n][3])
fast = min(f5, key=lambda m: f5[m][0])
mem = open("step3.txt", encoding="utf-8").read().strip().splitlines()[-1]

t4 = "\n".join(f"| {n} | {a:.2f} | {b:.2f} | {c:.2f} | {d:.2f} |" for n, (a, b, c, d) in f4.items())
t5 = "\n".join(f"| {m} | {a:.2f} | {b:.0f} | {c} |" for m, (a, b, c) in f5.items())

report = f"""# Həftə 1 hesabatı (ID 8)

Ölçmələr GitHub Codespaces mühitində aparılıb.
CSV: {rows} məlumat sətri, {size:.2f} MB.
Generator (tracemalloc): {mem}

## Formatlar (3 ölçmənin ortası)
| Format | MB | Yazma s | Oxuma s | amount s |
|---|---|---|---|---|
{t4}

## Üç üsul (3 işə salmanın ortası)
| Üsul | Vaxt s | Pik RSS MB | Cəm |
|---|---|---|---|
{t5}

Qruplar üzrə generator və DuckDB arasında ən böyük fərq: {diff:.4f}.

## (a) Ən səmərəli format
Ən kiçik: {small} ({f4[small][0]:.2f} MB). Ən sürətli tam oxuma: {quick} ({f4[quick][2]:.2f} s).
Ən sürətli amount oxuma: {column} ({f4[column][3]:.2f} s).

## (b) Vergüllü store dəyəri
Fayldakı sətir: `{sample}`
csv.writer vergül olan dəyəri dırnağa alıb, ona görə sütunlar sürüşməyib.

## (c) Ədədə çevrilməyən sətirlər
{bad} sətirdə onluq ayırıcı vergüldür. Vergül nöqtə ilə əvəz olundu.
Bu sətirlərin cəmi {bad_sum:.2f}, ümumi cəmin {100 * bad_sum / total:.3f}%-i. Atılsaydı, nəticə bu qədər az çıxardı.

## Sınanan alətlər
DuckDB DESCRIBE amount sütununu {types['amount']} tipi kimi təxmin etdi.
Parquet metadata: zstd faylında {groups} row group var.
"""
decisions = f"""# Qərar jurnalı
1. Vergüllü məbləğləri çevirdim, atmadım: {bad} sətir, {bad_sum:.2f} məbləğ itərdi.
2. Saxlama üçün Parquet zstd seçdim: {f4['zstd'][0]:.2f} MB (CSV {size:.2f} MB, snappy {f4['snappy'][0]:.2f} MB).
3. Aqreqasiya üçün {fast} seçdim: {f5[fast][0]:.2f} s (generator {f5['generator'][0]:.2f} s, pandas {f5['pandas'][0]:.2f} s).
"""
ai = """# AI istifadəsi
Claude istifadə etdim: addım-addım təlimatlar, step3, step4, step5, report.py kodları
və REPORT.md, DECISIONS.md mətnləri Claude tərəfindən hazırlanıb.
Mən kodları Codespaces-də işə saldım.
"""
for name, text in [("REPORT.md", report), ("DECISIONS.md", decisions), ("AI_USAGE.md", ai)]:
    open(name, "w", encoding="utf-8").write(text)
print("HAZIR")
