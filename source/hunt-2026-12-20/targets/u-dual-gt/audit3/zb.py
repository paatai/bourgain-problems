#!/usr/bin/env python3
"""zbMATH Open search helper for the novelty check (audit of u-dual-gt).

usage: zb.py [-r] "search string" [max results]
-r prints the review text as well. Results are appended to refs/zb_log.txt.
"""
import json
import sys
import time
import urllib.parse
import urllib.request

args = sys.argv[1:]
show_review = False
if args and args[0] == "-r":
    show_review = True
    args = args[1:]
q = args[0]
n = int(args[1]) if len(args) > 1 else 20
url = ("https://api.zbmath.org/v1/document/_search?search_string="
       + urllib.parse.quote(q) + f"&results_per_page={n}&page=0")
for attempt in range(4):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = json.load(urllib.request.urlopen(req, timeout=60))
        break
    except Exception as e:
        err = e
        time.sleep(3 * (attempt + 1))
else:
    print("FAILED", q, err)
    sys.exit(1)

out = []
tot = data.get("status", {}).get("nr_total_results")
out.append(f"## {q}   [total {tot}]")
for d in data.get("result") or []:
    t = d.get("title") or {}
    title = t.get("title") if isinstance(t, dict) else t
    auth = "; ".join(a.get("name", "") for a in (d.get("contributors", {}).get("authors") or []))
    src = (d.get("source") or {}).get("source")
    out.append(f"- {d.get('identifier') or d.get('zbl_id')} | {auth} | {title} | {src} | {d.get('year')}")
    if show_review:
        for c in d.get("editorial_contributions") or []:
            txt = (c.get("text") or "").strip()
            if txt:
                out.append("    REVIEW: " + txt.replace("\n", " ")[:3500])
s = "\n".join(out)
print(s)
import os
os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), "refs"), exist_ok=True)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "refs", "zb_log.txt"), "a") as f:
    f.write(s + "\n\n")
