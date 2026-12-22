"""Audit 5B, item K: systematic metadata search with the arXiv API (titles + abstracts).  Prints only new titles, newest first."""
import re
import sys
import time
import urllib.parse
import urllib.request

Q = [
    '(abs:"almost periodic" OR abs:"almost-periodic") AND abs:nonlinear AND (abs:random OR abs:disordered OR abs:Anderson)',
    '(abs:"infinite dimensional" OR abs:"infinite-dimensional") AND (abs:tori OR abs:torus) AND (abs:random OR abs:disorder OR abs:lattice)',
    '(abs:"full dimensional" OR abs:"full-dimensional") AND (abs:KAM OR abs:tori)',
    '(abs:"almost periodic" OR abs:"almost-periodic") AND (abs:KAM OR abs:tori)',
    'abs:"nonlinear" AND abs:"Anderson localization" AND (abs:"quasi-periodic solutions" OR abs:"localized states" OR abs:tori)',
    'abs:"nonlinear random" AND abs:Schrodinger',
    'abs:"random potential" AND abs:"nonlinear" AND (abs:KAM OR abs:"invariant tori" OR abs:breathers)',
    '(ti:"almost periodic solutions" OR ti:"almost-periodic solutions") AND (abs:Schrodinger OR abs:lattice OR abs:Hamiltonian)',
    'au:Cong_Hongzi', 'au:Geng_Jiansheng', 'au:Shi_Yunfeng', 'au:"Wei-Min Wang"',
    'abs:"infinitely many frequencies"',
]
seen = {}
for q in Q:
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        dict(search_query=q, sortBy="submittedDate", sortOrder="descending", max_results=100))
    for attempt in range(3):
        try:
            txt = urllib.request.urlopen(url, timeout=60).read().decode()
            break
        except Exception as e:                                   # network hiccup or rate limit
            txt = ""
            time.sleep(8)
    ent = re.findall(r"<entry>(.*?)</entry>", txt, re.S)
    new = 0
    for e in ent:
        i = re.search(r"<id>http://arxiv.org/abs/([^<]*)</id>", e).group(1)
        t = " ".join(re.search(r"<title>(.*?)</title>", e, re.S).group(1).split())
        d = re.search(r"<published>(.{10})", e).group(1)
        s = " ".join(re.search(r"<summary>(.*?)</summary>", e, re.S).group(1).split())
        a = ", ".join(re.findall(r"<name>(.*?)</name>", e))
        b = re.sub(r"v\d+$", "", i)
        if b not in seen:
            seen[b] = (d, t, a, s)
            new += 1
    print(f"# {len(ent):3d} hits, {new:3d} new : {q}", flush=True)
    time.sleep(4)
out = sys.argv[1] if len(sys.argv) > 1 else "refs/arxiv_hits.txt"
with open(out, "w") as f:
    for b, (d, t, a, s) in sorted(seen.items(), key=lambda z: z[1][0], reverse=True):
        f.write(f"{d} {b} | {t} | {a}\n    {s}\n")
print(len(seen), "different papers ->", out)
