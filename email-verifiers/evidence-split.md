# Benchmark #3 evidence split — run 2026-12-21 (data as of 2026-12-21)

Public score only: EmailCheck (ours) 160/200, Disify 160/200. Never quote 100% or 160/160 externally (different denominator).

| Signal (read separately) | EmailCheck | Disify |
|---|---:|---:|
| Format correctness (syntax-invalid caught) | 40/40 | 40/40 |
| Domain mail routing (no-MX caught) | 40/40 | 40/40 |
| Disposable signal | 40/40 | 40/40 |
| Role signal (numbered infoNN variants) | 0/40 | 0/40 |
| valid-format rows (syntax ok, example.com/.org null MX = undeliverable) | 40/40 signal-level | 40/40 signal-level |

This benchmark never claims a mailbox exists. Dataset flaws kept as measured; v2 will use canonical role names on a real MX domain.
ZeroBounce / NeverBounce / MillionVerifier / Hunter: N/A (not run).
Baseline file: email-verifiers/results.2026-12-21.baseline.csv (formerly results.csv), 400 rows, sha256 67a40825275db46947a440f70e81cc31df2546643b7d9320f363ed60bd5d95a9.
