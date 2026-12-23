# Literature queries used in the audit (arXiv API and OpenAlex). Usage: lit_query.py arxiv "<query>" [n]   |   lit_query.py cites W123456
import json
import re
import sys
import time
import urllib.parse
import urllib.request


def get(url):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:  # network errors only: retry with backoff
            err = e
            time.sleep(3 * (attempt + 1))
    raise SystemExit(f"failed: {url}: {err}")


def arxiv(query, n):
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": query, "max_results": n, "sortBy": "submittedDate"})
    t = get(url)
    total = re.search(r"totalResults[^>]*>(\d+)<", t)
    print(f"## {query}   total={total.group(1) if total else '?'}")
    for e in re.findall(r"<entry>(.*?)</entry>", t, re.S):
        i = re.search(r"<id>(.*?)</id>", e).group(1).split("/abs/")[-1]
        ti = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1)).strip()
        d = re.search(r"<published>(.*?)</published>", e).group(1)[:10]
        au = ", ".join(re.findall(r"<name>(.*?)</name>", e)[:4])
        print(f"{d} {i:14s} {ti} [{au}]")


def cites(w):
    cur, out = "*", []
    while cur:
        d = json.loads(get("https://api.openalex.org/works?" + urllib.parse.urlencode(
            {"filter": f"cites:{w}", "per-page": 200, "cursor": cur})))
        out += d["results"]
        cur = d["meta"].get("next_cursor") if d["results"] else None
    print(f"## works citing {w}: {len(out)}")
    for r in sorted(out, key=lambda r: -(r["publication_year"] or 0)):
        print(r["publication_year"], "|", r["title"], "|", r.get("doi"))


if sys.argv[1] == "arxiv":
    arxiv(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 40)
else:
    cites(sys.argv[2])
