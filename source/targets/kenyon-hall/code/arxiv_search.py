#!/usr/bin/env python3
"""Run arXiv API keyword searches for the kenyon-hall status check; print id, date, title.

Usage: python3 arxiv_search.py OUTDIR 'query1' 'query2' ...
Each query is an arXiv API search_query string (e.g. 'abs:"partial quotients" AND abs:sum').
Raw XML is saved to OUTDIR/q<k>.xml; a summary is printed.
"""
import os
import re
import sys
import time
import urllib.parse
import urllib.request


def run(query, maxr=200):
    url = ("https://export.arxiv.org/api/query?search_query="
           + urllib.parse.quote(query) + "&start=0&max_results=%d&sortBy=submittedDate&sortOrder=descending" % maxr)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:  # network hiccup
            time.sleep(4 * 2 ** attempt)
    return ""


def parse(xml):
    out = []
    for ent in re.findall(r"<entry>(.*?)</entry>", xml, re.S):
        aid = re.search(r"<id>http[s]?://arxiv.org/abs/(.*?)</id>", ent)
        title = re.search(r"<title>(.*?)</title>", ent, re.S)
        pub = re.search(r"<published>(.*?)</published>", ent)
        auth = re.findall(r"<name>(.*?)</name>", ent)
        out.append((aid.group(1) if aid else "?", pub.group(1)[:10] if pub else "?",
                    " ".join(title.group(1).split()) if title else "?", ", ".join(auth[:4])))
    return out


if __name__ == "__main__":
    outdir = sys.argv[1]
    os.makedirs(outdir, exist_ok=True)
    for k, q in enumerate(sys.argv[2:]):
        xml = run(q)
        open(os.path.join(outdir, "q%d.xml" % k), "w").write(xml)
        res = parse(xml)
        print("=== QUERY %d: %s  (%d hits)" % (k, q, len(res)))
        for r in res:
            print("  %s | %s | %s | %s" % r)
        time.sleep(3)
