"""Audit 5B, item K: second metadata search (other words, category restricted), prints only papers that t11 did not find."""
import re
import time
import urllib.parse
import urllib.request

old = set(re.findall(r"^\d{4}-\d\d-\d\d (\S+) \|", open("refs/arxiv_hits.txt").read(), re.M))
Q = [
    '(cat:math-ph OR cat:math.AP OR cat:math.DS) AND abs:random AND abs:nonlinear AND abs:Schrodinger AND (abs:tori OR abs:frequencies OR abs:periodic)',
    '(cat:math-ph OR cat:math.AP OR cat:math.DS) AND (abs:random OR abs:disordered) AND abs:KAM',
    '(cat:math-ph OR cat:math.AP OR cat:math.DS) AND abs:"infinite dimensional tori"',
    '(cat:math-ph OR cat:math.AP OR cat:math.DS) AND abs:"infinite-dimensional tori"',
    '(cat:math-ph OR cat:math.AP OR cat:math.DS) AND abs:"infinite dimensional" AND abs:KAM',
    '(cat:math-ph OR cat:math.AP OR cat:math.DS) AND abs:lattice AND (abs:"quasi-periodic solutions" OR abs:"quasiperiodic solutions")',
    '(cat:nlin.PS OR cat:nlin.CD OR cat:cond-mat.dis-nn) AND abs:disordered AND abs:nonlinear AND (abs:quasiperiodic OR abs:"almost periodic" OR abs:KAM OR abs:tori)',
    '(cat:math-ph OR cat:math.AP OR cat:math.DS) AND abs:breathers AND (abs:random OR abs:disorder OR abs:"almost periodic" OR abs:"almost-periodic")',
    '(cat:math-ph OR cat:math.AP OR cat:math.DS) AND abs:"discrete nonlinear" AND abs:Schrodinger AND (abs:random OR abs:Anderson)',
    'abs:"Anderson localized" AND abs:nonlinear',
    'abs:"nonlinear Anderson"',
]
for q in Q:
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        dict(search_query=q, sortBy="submittedDate", sortOrder="descending", max_results=150))
    txt = ""
    for attempt in range(3):
        try:
            txt = urllib.request.urlopen(url, timeout=60).read().decode()
            break
        except Exception:
            time.sleep(8)
    ent = re.findall(r"<entry>(.*?)</entry>", txt, re.S)
    out = []
    for e in ent:
        b = re.sub(r"v\d+$", "", re.search(r"<id>http://arxiv.org/abs/([^<]*)</id>", e).group(1))
        if b in old:
            continue
        old.add(b)
        t = " ".join(re.search(r"<title>(.*?)</title>", e, re.S).group(1).split())
        s = " ".join(re.search(r"<summary>(.*?)</summary>", e, re.S).group(1).split())
        d = re.search(r"<published>(.{10})", e).group(1)
        a = ", ".join(re.findall(r"<name>(.*?)</name>", e))
        out.append(f"{d} {b} | {t} | {a}\n    {s}\n")
    open("refs/arxiv_hits2.txt", "a").write("".join(out))
    print(f"# {len(ent):3d} hits, {len(out):3d} new : {q[:110]}", flush=True)
    time.sleep(4)
