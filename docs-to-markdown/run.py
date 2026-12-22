"""Benchmark #2: docs-to-markdown, 20 public documentation URLs.
NOT A SCORING RUNNER: this script only fetches raw HTML sizes. It does not call Page2MD and does not score, so a stranger cannot reproduce the published 157/200 from it. Published scores come from the 2026-12-21 run frozen in results.2026-12-21.baseline.csv.

Usage:
  python3 run.py                 # fetch raw HTML sizes only (baseline)
  PAGE2MD_API_KEY=... python3 run.py --page2md

Scoring per URL (manual/LLM judge, 0-2 each): headings preserved,
code blocks intact, tables intact, no nav/ads boilerplate, links kept.
Total /10 per URL, /200 overall. Record N/A when a tool was not run.
"""
import csv, datetime, os, sys, time, urllib.request

URLS = [
    "https://docs.python.org/3/library/urllib.request.html",
    "https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview",
    "https://docs.github.com/en/rest/repos/repos",
    "https://react.dev/learn",
    "https://vuejs.org/guide/introduction.html",
    "https://docs.djangoproject.com/en/stable/intro/overview/",
    "https://flask.palletsprojects.com/en/stable/quickstart/",
    "https://fastapi.tiangolo.com/tutorial/first-steps/",
    "https://kubernetes.io/docs/concepts/overview/",
    "https://docs.docker.com/get-started/docker-overview/",
    "https://www.postgresql.org/docs/current/tutorial-start.html",
    "https://redis.io/docs/latest/commands/get/",
    "https://stripe.com/docs/api/charges",
    "https://platform.openai.com/docs/api-reference/chat",
    "https://docs.aws.amazon.com/lambda/latest/dg/welcome.html",
    "https://cloud.google.com/run/docs/overview/what-is-cloud-run",
    "https://learn.microsoft.com/en-us/azure/azure-functions/functions-overview",
    "https://en.wikipedia.org/wiki/Markdown",
    "https://www.rfc-editor.org/rfc/rfc9110.html",
    "https://tc39.es/ecma262/",
]

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "tool-tasting-benchmarks/1.0"})
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read()
    return len(body), round(time.time() - t0, 2)

def main():
    rows = []
    for url in URLS:
        try:
            size, secs = fetch(url)
            rows.append({"url": url, "raw_html_bytes": size, "fetch_s": secs,
                         "page2md_chars": "N/A", "score_10": "N/A"})
        except Exception as e:
            rows.append({"url": url, "raw_html_bytes": "N/A", "fetch_s": "N/A",
                         "page2md_chars": "N/A", "score_10": "N/A"})
            print("ERR", url, e, file=sys.stderr)
    out = f"results.{datetime.date.today().isoformat()}.raw.csv"
    if os.path.exists(out): sys.exit(f"refusing to overwrite {out}")
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    print(f"wrote {out} with {len(rows)} rows")

if __name__ == "__main__":
    main()
