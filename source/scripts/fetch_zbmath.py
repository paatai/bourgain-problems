#!/usr/bin/env python3
"""Harvest zbMATH Open records for author code bourgain.jean (titles, sources, links, reviews).

Writes /agent/work/zb/docs.jsonl and the committed summary catalog/zbmath_publications.tsv.
"""
import json, time, urllib.parse, urllib.request

OUT = "/agent/work/zb/docs.jsonl"
TSV = "/agent/repos/bourgain72/catalog/zbmath_publications.tsv"


def get(page, per=100):
    q = urllib.parse.quote("ai:bourgain.jean")
    url = f"https://api.zbmath.org/v1/document/_search?search_string={q}&page={page}&results_per_page={per}"
    req = urllib.request.Request(url, headers={"accept": "application/json",
                                               "User-Agent": "bourgain72-research/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def main():
    docs, page = [], 0
    while True:
        d = get(page)
        res = d.get("result") or []
        docs.extend(res)
        total = d["status"]["nr_total_results"]
        print("page", page, len(res), len(docs), "/", total, flush=True)
        if not res or len(docs) >= total:
            break
        page += 1
        time.sleep(1)
    with open(OUT, "w") as f:
        for x in docs:
            f.write(json.dumps(x) + "\n")
    rows = []
    for x in docs:
        authors = "; ".join(a.get("name") or "" for a in x["contributors"]["authors"])
        src = (x.get("source") or {}).get("source") or ""
        links = " ".join(l.get("url") or "" for l in (x.get("links") or []) if l.get("url"))
        t = x.get("title") or {}
        title = (t.get("title") or "") if isinstance(t, dict) else str(t)
        rev = " ".join((c.get("text") or "") for c in (x.get("editorial_contributions") or []))
        rows.append((str(x.get("year") or ""), str(x.get("identifier") or ""), title, authors, src, links,
                     "1" if rev.strip() else "0"))
    rows.sort(key=lambda r: (r[0], r[1]))
    with open(TSV, "w") as f:
        f.write("year\tzbl\ttitle\tauthors\tsource\tlinks\thas_review\n")
        for r in rows:
            f.write("\t".join(c.replace("\t", " ").replace("\n", " ") for c in r) + "\n")
    print("wrote", len(rows))


if __name__ == "__main__":
    main()
