# Email verifiers benchmark

Same input, published scores. Dataset: 200 synthetic addresses (100 clearly valid + 100 clearly invalid; 40 disposable/role-based counted wrong by design). Reproduce with `generate.py`; machine-readable results in `results.2026-12-21.baseline.csv` / `results.2026-12-21.baseline.json`.

| Tool | Status | Correct | Accuracy |
|---|---|---|---|
| EmailCheck (own product) | tested | 160/200 | 0.80 |
| Disify | tested | 160/200 | 0.80 |
| Bouncer | pricing-only, not tested | N/A | N/A |
| ZeroBounce / NeverBounce / Hunter / Abstract / MailboxValidator | not tested | N/A | N/A |

No score is claimed for tools not run on this set. EmailCheck: $9 per 5,000 checks, 100 free checks/month, no card — https://email.newkwlab.com/

Live table: https://dir.newkwlab.com/benchmarks/

Dataset DOI: https://doi.org/10.5281/zenodo.25468210 · Paper DOI: https://doi.org/10.5281/zenodo.25468250
