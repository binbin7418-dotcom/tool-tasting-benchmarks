# Tool Tasting Benchmarks

Open, reproducible benchmarks of SaaS/AI tools. Real numbers only; **N/A means not run yet**, never estimated. Where a tool is ours, it is disclosed in the table.

| # | Benchmark | Dataset | Status (2026-12-21) |
|---|-----------|---------|---------------------|
| 1 | [Image tools](image-tools/) | 12 SKU product photos, 10 tools | 1/10 measured (SnapShrink: 2,887,280 → 943,620 bytes, -67.3%) |
| 2 | [Docs to Markdown](docs-to-markdown/run.py) | 20 public documentation URLs, /10 per URL | Page2MD (ours) 157/200; Defuddle 150/200; other tools N/A |
| 3 | [Email verifiers](email-verifiers/generate.py) | 200 synthetic addresses, 5 categories x 40 | EmailCheck (ours) 160/200; Disify 160/200; other tools N/A |

Directory: https://dir.newkwlab.com/ · Corrections welcome via issues with reproducible runs.

## Benchmark results (2026-12-21)

- Docs to Markdown (/200): Page2MD (ours) 157/200; Defuddle 150/200.
- Email verifiers (/200): EmailCheck (ours) 160/200; Disify 160/200.

Tools not listed above remain N/A (not run yet).

## AI tools pricing benchmark (114 tools, December 2026)

Verified 2026-12-21: 76.3% offer a free tier; median entry price USD 15/month. Full method and caveats: https://dir.newkwlab.com/benchmarks/

- Dataset (CSV + JSON, CC BY 4.0): https://doi.org/10.5281/zenodo.25468210
- Report (PDF): https://doi.org/10.5281/zenodo.25468250
