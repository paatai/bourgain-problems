#!/usr/bin/env python3
"""Fetch reviews from the public zbMATH Open API (read only) and print the entries that match a word list."""
import json
import re
import sys
import time
import urllib.parse
import urllib.request

QUERIES = [
    "au:Ghoussoub & au:Maurey", "au:Ghoussoub & au:Godefroy", "au:Wessel & ti:Dunford", "au:Rosenthal & au:Wessel",
    "ti:\"point of continuity\"", "ti:\"strongly regular\" & cc:46B22", "ti:\"strong regularity\" & cc:46B",
    "ab:\"convex point of continuity\"", "ab:\"point of continuity property\" & ab:basis", "ab:\"Radon-Nikodym\" & ab:\"subspace with a basis\"",
    "ab:\"Radon-Nikodym\" & ab:\"Schauder basis\"", "ab:\"Radon-Nikodym\" & ab:\"finite dimensional decomposition\"",
]
seen = {}
for q in QUERIES:
    for page in range(3):
        url = "https://api.zbmath.org/v1/document/_search?" + urllib.parse.urlencode({"search_string": q, "page": page, "results_per_page": 100})
        try:
            d = json.load(urllib.request.urlopen(url, timeout=60))
        except Exception as e:
            print("#", q, page, "failed:", e)
            break
        res = d.get("result") or []
        for r in res:
            seen.setdefault(r.get("identifier"), (q, r))
        if len(res) < 100:
            break
        time.sleep(1)
    print("#", q, "- total so far", len(seen), flush=True)
    time.sleep(1)
pat = re.compile(sys.argv[1] if len(sys.argv) > 1 else r"basis|bases|basic sequence", re.I)
for i, (q, r) in sorted(seen.items(), key=lambda t: str(t[1][1].get("year"))):
    txt = " ".join((c.get("text") or "") for c in r.get("editorial_contributions") or [])
    title = (r.get("title") or {}).get("title") or ""
    if pat.search(title + " " + txt):
        au = "; ".join(a.get("name", "") for a in (r.get("contributors") or {}).get("authors") or [])
        print(f"\n[{i}] {au}: {title} -- {(r.get('source') or {}).get('source')} ({r.get('year')})  <{q}>")
        print("   ", re.sub(r"\s+", " ", txt)[:2500])
