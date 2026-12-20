# Benchmark #1 — Image tools for e-commerce product photos

Status: **1/10 tools measured** (2026-12-21). Rows marked N/A have not been run yet — no invented numbers.

## Method
Same input set for every tool: 12 product (SKU) photos, resized/compressed for marketplace listing. Record total bytes before/after, percent saved, wall-clock time, free-tier limits hit, and whether output dimensions match the target. Re-run quarterly; keep raw outputs out of git, publish aggregates here.

## Results

| # | Tool | Input bytes (12 SKU) | Output bytes | Saved | Time | Notes |
|---|------|---------------------|--------------|-------|------|-------|
| 1 | SnapShrink (ours) | 2,887,280 | 943,620 | 67.3% | N/A | Measured 2026-12; disclosure: our own tool |
| 2 | TinyPNG | N/A | N/A | N/A | N/A | Pending run |
| 3 | Squoosh | N/A | N/A | N/A | N/A | Pending run |
| 4 | iLoveIMG | N/A | N/A | N/A | N/A | Pending run |
| 5 | Convertio | N/A | N/A | N/A | N/A | Pending run |
| 6 | Cloudinary (demo) | N/A | N/A | N/A | N/A | Pending run (second batch) |
| 7 | imgix (demo) | N/A | N/A | N/A | N/A | Pending run (second batch) |
| 8 | Kraken.io | N/A | N/A | N/A | N/A | Pending run (second batch) |
| 9 | ShortPixel | N/A | N/A | N/A | N/A | Pending run (second batch) |
| 10 | Compressor.io | N/A | N/A | N/A | N/A | Pending run (second batch) |

## Badge
`Benchmarked: 1/10` — update this count only when a row has real measured bytes.

## Corrections
Open an issue with your own run (same 12-image method) and we will merge verified numbers with attribution.
