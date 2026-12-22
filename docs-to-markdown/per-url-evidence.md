# Benchmark #2 per-URL evidence — run 2026-12-21 (data as of 2026-12-21)

Five dimensions 0-2 each: Headings/Code/Tables/Boilerplate/Links. Completed = usable Markdown returned.
Page2MD (ours) 157/200, completed 19/20. Defuddle 150/200, completed 19/20.
Jina Reader (no key) 20/30 on the 3 completed URLs, completed 3/20 — PARTIAL, not comparable, never 20/200; 17/20 returned per-IP 429 (availability, not quality).
Untested tools: N/A.

| URL | Page2MD | Defuddle | Jina |
|---|---|---|---|
| https://docs.python.org/3/library/urllib.request.html | 9/10 (H2 C2 T2 B1 L2, 74436 chars, 1.39s) | 10/10 (H2 C2 T2 B2 L2, 76191 chars, 3.27s) | FAIL 429 (0 chars) |
| https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview | 6/10 (H2 C0 T2 B1 L1, 17658 chars, 1.05s) | 6/10 (H2 C0 T2 B1 L1, 17932 chars, 2.04s) | FAIL 429 (0 chars) |
| https://docs.github.com/en/rest/repos/repos | 10/10 (H2 C2 T2 B2 L2, 306749 chars, 1.86s) | 4/10 (H0 C2 T0 B2 L0, 235 chars, 9.33s) | FAIL 429 (0 chars) |
| https://react.dev/learn | 9/10 (H2 C2 T2 B2 L1, 16981 chars, 1.08s) | 9/10 (H2 C2 T2 B2 L1, 17291 chars, 2.58s) | FAIL 429 (0 chars) |
| https://vuejs.org/guide/introduction.html | 9/10 (H2 C2 T2 B2 L1, 10778 chars, 1.23s) | 9/10 (H2 C2 T2 B2 L1, 10652 chars, 2.04s) | FAIL 429 (0 chars) |
| https://docs.djangoproject.com/en/stable/intro/overview/ | 9/10 (H2 C2 T2 B2 L1, 13840 chars, 1.25s) | 9/10 (H2 C2 T2 B2 L1, 13332 chars, 2.25s) | FAIL 429 (0 chars) |
| https://flask.palletsprojects.com/en/stable/quickstart/ | 8/10 (H2 C2 T2 B0 L2, 36095 chars, 1.2s) | 8/10 (H2 C2 T2 B0 L2, 35489 chars, 1.87s) | FAIL 429 (0 chars) |
| https://fastapi.tiangolo.com/tutorial/first-steps/ | 9/10 (H2 C2 T2 B2 L1, 15716 chars, 1.17s) | 9/10 (H2 C2 T2 B2 L1, 14184 chars, 2.43s) | FAIL 429 (0 chars) |
| https://kubernetes.io/docs/concepts/overview/ | 8/10 (H2 C2 T2 B2 L0, 10430 chars, 1.24s) | 8/10 (H2 C2 T2 B2 L0, 10805 chars, 3.87s) | FAIL 429 (0 chars) |
| https://docs.docker.com/get-started/docker-overview/ | 9/10 (H2 C2 T2 B2 L1, 10736 chars, 1.11s) | 10/10 (H2 C2 T2 B2 L2, 27539 chars, 2.05s) | 7/10 (H2 C0 T2 B2 L1, 10924 chars, 9.64s) |
| https://www.postgresql.org/docs/current/tutorial-start.html | 6/10 (H2 C2 T0 B2 L0, 306 chars, 1.51s) | 8/10 (H2 C2 T0 B2 L2, 4417 chars, 3.09s) | 9/10 (H2 C2 T2 B1 L2, 5980 chars, 1.78s) |
| https://redis.io/docs/latest/commands/get/ | 8/10 (H2 C2 T1 B2 L1, 30909 chars, 2.06s) | 8/10 (H2 C2 T2 B2 L0, 8435 chars, 4.97s) | FAIL 429 (0 chars) |
| https://stripe.com/docs/api/charges | 7/10 (H2 C2 T0 B2 L1, 13655 chars, 1.88s) | 7/10 (H2 C2 T0 B2 L1, 13503 chars, 3.94s) | FAIL 429 (0 chars) |
| https://platform.openai.com/docs/api-reference/chat | 5/10 (H1 C0 T2 B2 L0, 6225 chars, 1.19s) | 5/10 (H1 C0 T2 B2 L0, 10636 chars, 10.46s) | FAIL 429 (0 chars) |
| https://docs.aws.amazon.com/lambda/latest/dg/welcome.html | 10/10 (H2 C2 T2 B2 L2, 6112 chars, 1.07s) | 10/10 (H2 C2 T2 B2 L2, 6584 chars, 1.9s) | FAIL 429 (0 chars) |
| https://cloud.google.com/run/docs/overview/what-is-cloud-run | 9/10 (H2 C2 T2 B2 L1, 19799 chars, 1.44s) | 9/10 (H2 C2 T2 B2 L1, 20925 chars, 2.84s) | FAIL 429 (0 chars) |
| https://learn.microsoft.com/en-us/azure/azure-functions/functions-overview | 9/10 (H1 C2 T2 B2 L2, 5793 chars, 1.06s) | 10/10 (H2 C2 T2 B2 L2, 6163 chars, 2.15s) | FAIL 429 (0 chars) |
| https://en.wikipedia.org/wiki/Markdown | 7/10 (H1 C0 T2 B2 L2, 45803 chars, 0.86s) | 8/10 (H2 C0 T2 B2 L2, 34416 chars, 3.31s) | FAIL 429 (0 chars) |
| https://www.rfc-editor.org/rfc/rfc9110.html | 10/10 (H2 C2 T2 B2 L2, 753519 chars, 2.73s) | 3/10 (H1 C0 T0 B2 L0, 6114 chars, 4.67s) | FAIL 429 (0 chars) |
| https://tc39.es/ecma262/ | FAIL 413 (0 chars) | FAIL 502 (0 chars) | 4/10 (H1 C0 T1 B2 L0, 2136729 chars, 37.09s) |

Unique measured failure mode: redis.io GET docs — Page2MD completeness check found 18 tab panels, included 17, flagged possibly_partial=true; extractors returning only the default tab present truncated docs as complete.
Baseline file: docs-to-markdown/results.2026-12-21.baseline.csv (formerly results.csv), 60 rows, sha256 2d3b31a6d7808256b8063cb69c7bd62b8dd59f70856c98c02762e95ed9194d27.
