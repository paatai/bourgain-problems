"""zbMATH Open sweep: papers citing the key papers, and papers with "Dunford-Pettis" in title,
keywords or review.  Prints everything with a hit for one of the key words.
Output: audit/refs/zbmath.txt, audit/refs/zbmath.json"""
import json, os, re, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REFS = os.path.join(HERE, "refs")
API = "https://api.zbmath.org/v1/document/_search?"


def query(q, page=0, per=100):
    url = API + urllib.parse.urlencode({"search_string": q, "results_per_page": per, "page": page})
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "audit"}), timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return {"result": [], "status": {"nr_total_results": 0}}
            err = e
        except Exception as e:
            err = e
        time.sleep(4 * 2 ** k)
    print("FAILED", q, page, err)
    return {"result": [], "status": {"nr_total_results": 0}}


def all_docs(q, cap=1500):
    out, page = [], 0
    while True:
        d = query(q, page)
        res = d.get("result") or []
        out += res
        tot = (d.get("status") or {}).get("nr_total_results") or 0
        page += 1
        if len(out) >= min(tot, cap) or not res:
            return tot, out
        time.sleep(1)


def text(r):
    t = " ".join(str((r.get("title") or {}).get(k) or "") for k in ("title", "subtitle", "addition"))
    rev = " ".join((e.get("text") or "") for e in r.get("editorial_contributions") or [])
    return t, rev, " ".join(k for k in (r.get("keywords") or []) if k)


seeds = {
    "Bourgain 1981": "an:0463.46027",
    "Talagrand 1983": "an:0523.46015",
    "Castillo-Gonzalez 1995": "au:Castillo ti:\"New results on the Dunford-Pettis property\"",
    "Castillo-Gonzalez 1994": "au:Castillo ti:\"On the Dunford-Pettis property in Banach spaces\"",
    "Gonzalez-Gutierrez 2001": "au:Gutierrez ti:\"The Dunford-Pettis property on tensor products\"",
    "Cabello-PG-Villanueva 2006": "au:Villanueva ti:\"Unexpected subspaces of tensor products\"",
    "Contreras-Diaz 1996": "au:Contreras ti:\"On the Dunford-Pettis property in spaces of vector-valued bounded functions\"",
    "Diestel 1980": "an:0571.46013",
}
docs, src = {}, {}
for name, q in seeds.items():
    d = query(q)
    res = d.get("result") or []
    if not res:
        print("seed not found:", name)
        continue
    rid = res[0]["id"]
    tot, cit = all_docs("rf:%s" % rid)
    print("== %-28s id %s %s : cited by %s" % (name, rid, res[0]["title"]["title"][:70], tot))
    for r in cit:
        docs[r["id"]] = r
        src.setdefault(r["id"], set()).add(name)
    time.sleep(1)
for q in ('ti:"Dunford-Pettis"', 'ut:"Dunford-Pettis"', 'ab:"Dunford-Pettis"', 'any:"Dunford-Pettis"'):
    tot, res = all_docs(q)
    print("== %-28s total %s" % (q, tot))
    for r in res:
        docs[r["id"]] = r
        src.setdefault(r["id"], set()).add("DP")

rows = []
KEY = re.compile(r"ell_?\{?\\?infty|l_?\{?\\?infty|l\^\{?\\?infty|infty.?.?.?.?sum|ultrap|finite.dimensional|\bdual|bidual|Bourgain|direct sum|sums? of", re.I)
for r in docs.values():
    t, rev, kw = text(r)
    rows.append((r.get("year") or "", r["identifier"], t.strip(), [a["name"] for a in r["contributors"]["authors"]],
                 sorted(src[r["id"]]), rev, kw))
rows.sort(key=lambda x: (str(x[0]), str(x[1])))
json.dump(rows, open(os.path.join(REFS, "zbmath.json"), "w"), indent=0)
with open(os.path.join(REFS, "zbmath.txt"), "w") as f:
    for y, i, t, a, s, rev, kw in rows:
        full = t + " " + rev + " " + kw
        star = "*" if KEY.search(full) else " "
        f.write("%s %s %s | %s | %s | %s\n" % (star, y, i, t[:140], "; ".join(a)[:80], ",".join(s)))
print("distinct documents:", len(rows), " with a key word:", sum(1 for r in rows if KEY.search(r[2] + " " + r[5] + " " + r[6])),
      " with a review text:", sum(1 for r in rows if len(r[5]) > 200))
