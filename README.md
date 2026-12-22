# Tool Tasting Benchmarks

Open, reproducible benchmarks of SaaS/AI tools. Real numbers only; **N/A means not run yet**, never estimated. Where a tool is ours, it is disclosed in the table.

| # | Benchmark | Dataset | Status (2026-12-21) |
|---|-----------|---------|---------------------|
| 1 | [Image tools](image-tools/) | 12 SKU product photos, 10 tools | 6/10 measured (ImageBulk/iLoveIMG/ResizeImage.dev/Batch Images/weserv 12/12 set; SnapShrink -67.3%); remaining 4 N/A |
| 2 | [Docs to Markdown](docs-to-markdown/run.py) | 20 public documentation URLs, /10 per URL | Page2MD (ours) 157/200; Defuddle 150/200; Jina (no key) 20/30 on 3 completed, 3/20 PARTIAL not comparable; other tools N/A |
| 3 | [Email verifiers](email-verifiers/generate.py) | 200 synthetic addresses, 5 categories x 40 | EmailCheck (ours) 160/200; Disify 160/200; other tools N/A |

Directory: https://dir.newkwlab.com/ · Corrections welcome via issues with reproducible runs.

## Benchmark results (2026-12-21)

- Docs to Markdown (/200): Page2MD (ours) 157/200; Defuddle 150/200.
- Email verifiers (/200): EmailCheck (ours) 160/200; Disify 160/200.

Tools not listed above remain N/A (not run yet).

## Baseline files (frozen 2026-12-21 run)
Data as of 2026-12-21. docs-to-markdown/results.2026-12-21.baseline.csv (formerly results.csv, 60 rows = 3 tools x 20 URLs, sha256 2d3b31a6d7808256b8063cb69c7bd62b8dd59f70856c98c02762e95ed9194d27) and email-verifiers/results.2026-12-21.baseline.csv (formerly results.csv, 400 rows = 2 tools x 200, sha256 67a40825275db46947a440f70e81cc31df2546643b7d9320f363ed60bd5d95a9). Scores: Page2MD (ours) 157/200 completed 19/20; Defuddle 150/200 completed 19/20; Jina 20/30 on 3 completed (PARTIAL, never 20/200); EmailCheck (ours) 160/200; Disify 160/200. Per-URL/per-signal evidence: docs-to-markdown/per-url-evidence.md, email-verifiers/evidence-split.md. The public runner does NOT reproduce these scores: it only fetches raw HTML sizes, does not call Page2MD and does not score. Never rerun it over the baseline files.

## AI tools pricing benchmark (114 tools, December 2026)

Verified 2026-12-21: 76.3% offer a free tier; median entry price USD 15/month. Full method and caveats: https://dir.newkwlab.com/benchmarks/

- Dataset (CSV + JSON, CC BY 4.0): https://doi.org/10.5281/zenodo.25468210
- Report (PDF): https://doi.org/10.5281/zenodo.25468250
