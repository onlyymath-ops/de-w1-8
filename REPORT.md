# Həftə 1 hesabatı (ID 8)

Ölçmələr GitHub Codespaces mühitində aparılıb.
CSV: 863352 məlumat sətri, 35.96 MB.
Generator (tracemalloc): Vaxt: 8.71 s, yaddas: 0.19 MB

## Formatlar (3 ölçmənin ortası)
| Format | MB | Yazma s | Oxuma s | amount s |
|---|---|---|---|---|
| JSONL | 76.71 | 3.48 | 4.03 | 3.74 |
| snappy | 6.66 | 0.23 | 0.08 | 0.00 |
| zstd | 4.12 | 0.20 | 0.09 | 0.01 |

## Üç üsul (3 işə salmanın ortası)
| Üsul | Vaxt s | Pik RSS MB | Cəm |
|---|---|---|---|
| generator | 3.32 | 11 | 28512728.25 |
| pandas | 0.99 | 156 | 28512728.25 |
| duckdb | 0.43 | 113 | 28512728.25 |

Qruplar üzrə generator və DuckDB arasında ən böyük fərq: 0.0000.

## (a) Ən səmərəli format
Ən kiçik: zstd (4.12 MB). Ən sürətli tam oxuma: snappy (0.08 s).
Ən sürətli amount oxuma: snappy (0.00 s).

## (b) Vergüllü store dəyəri
Fayldakı sətir: `4,kosmetika,"Bakı, Nərimanov",6.4,2026-06-08`
csv.writer vergül olan dəyəri dırnağa alıb, ona görə sütunlar sürüşməyib.

## (c) Ədədə çevrilməyən sətirlər
2631 sətirdə onluq ayırıcı vergüldür. Vergül nöqtə ilə əvəz olundu.
Bu sətirlərin cəmi 90853.32, ümumi cəmin 0.319%-i. Atılsaydı, nəticə bu qədər az çıxardı.

## Sınanan alətlər
DuckDB DESCRIBE amount sütununu VARCHAR tipi kimi təxmin etdi.
Parquet metadata: zstd faylında 1 row group var.
