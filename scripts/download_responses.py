#!/usr/bin/env python3
"""Download every saved response (or feedback note) from the site's /api/export.

    EXPORT_KEY=your-key python3 scripts/download_responses.py https://YOUR-SITE.netlify.app
    EXPORT_KEY=your-key python3 scripts/download_responses.py https://YOUR-SITE.netlify.app --feedback

Writes responses.jsonl (or feedback.jsonl) in the current folder, following the
x-next-cursor header until every page is in. The key is read from the EXPORT_KEY
environment variable so it never appears in your shell history or the URL.
Then: python3 scripts/pilot_responses.py responses.jsonl
"""
import argparse
import os
import sys
import urllib.parse
import urllib.request


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("site", help="the site's address, e.g. https://example.netlify.app")
    ap.add_argument("--feedback", action="store_true", help="download results-page feedback instead of responses")
    ap.add_argument("--out", help="output file (default responses.jsonl or feedback.jsonl)")
    a = ap.parse_args()
    key = os.environ.get("EXPORT_KEY")
    if not key:
        sys.exit("Set EXPORT_KEY first, e.g. EXPORT_KEY=your-key python3 scripts/download_responses.py ...")
    what = "feedback" if a.feedback else "responses"
    out = a.out or f"{what}.jsonl"
    base = a.site.rstrip("/") + "/api/export"
    cursor, pages, lines = "", 0, 0
    with open(out, "w", encoding="utf-8") as f:
        while True:
            q = {"what": what}
            if cursor:
                q["cursor"] = cursor
            req = urllib.request.Request(base + "?" + urllib.parse.urlencode(q), headers={"Authorization": "Bearer " + key})
            with urllib.request.urlopen(req) as res:
                body = res.read().decode("utf-8")
                cursor = res.headers.get("x-next-cursor") or ""
            f.write(body)
            pages += 1
            lines += sum(1 for line in body.splitlines() if line.strip())
            if not cursor:
                break
    print(f"{lines} {what} in {pages} page(s) -> {out}")


if __name__ == "__main__":
    main()
