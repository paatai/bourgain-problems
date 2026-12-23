"""Audit: list the works that cite the relevant papers (OpenAlex), with abstracts scanned for key words.
Downloads go to audit/refs/ only."""
import json, sys, time, urllib.parse, urllib.request, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "refs")
UA = {"User-Agent": "Mozilla/5.0 (audit script; literature check)"}
def get(url):
    for k in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r: return json.load(r)
        except Exception as e:
            err = e; time.sleep(3*(k+1))
    print("FAILED", url, err); return None
def abstract(w):
    inv = w.get("abstract_inverted_index")
    if not inv: return ""
    pos = {}
    for word, ps in inv.items():
        for p in ps: pos[p] = word
    return " ".join(pos[i] for i in sorted(pos))
seeds = {
 "Bourgain 1981 (PAMS 81)": "10.1090/s0002-9939-1981-0593470-8",
 "Talagrand 1983 (Israel J. 44)": "10.1007/bf02761990",
 "Gonzalez-Gutierrez 2001": "10.1017/s0305004101005175",
 "Cabello-PerezGarcia-Villanueva 2006": "10.1112/s0024610706023118",
 "Cabello-Garcia 2005 (bidual of a tensor product)": "10.4171/rmi/437",
 "Contreras-Diaz 1996": "10.1017/s0004972700016798",
 "Kacena-Kalenda-Spurny 2013": "10.1016/j.aim.2012.10.019",
 "Bourgain 1984 (Studia 77, ball algebras)": "10.4064/sm-77-3-245-253",
 "Castillo-Gonzalez 1993 (three-space)": "10.1007/bf02764834",
}
keys = ["dunford", "pettis", "ultraproduct", "ultrapower", "finite-dimensional", "finite dimensional", "ell_\\infty", "l_\\infty", "bidual"]
allw = {}
def citing(wid):
    res, cur = [], "*"
    while cur:
        d = get("https://api.openalex.org/works?filter=cites:%s&per-page=200&cursor=%s&select=id,doi,title,publication_year,abstract_inverted_index,primary_location" % (wid, urllib.parse.quote(cur)))
        if not d: break
        res += d["results"]; cur = d["meta"].get("next_cursor")
        if not d["results"]: break
    return res
for name, doi in seeds.items():
    w = get("https://api.openalex.org/works/doi:" + doi)
    if not w: print("==", name, "not found"); continue
    wid = w["id"].split("/")[-1]; c = citing(wid)
    print("== %s: %s, cited by %d (listed %d)" % (name, wid, w["cited_by_count"], len(c)))
    for x in c: allw.setdefault(x["id"], (x, set()))[1].add(name)
# Castillo-Gonzalez 1994 (Acta Univ. Carolin.) has no DOI: search by title
d = get("https://api.openalex.org/works?search=%s&per-page=10&select=id,title,publication_year,cited_by_count" % urllib.parse.quote("On the Dunford-Pettis property in Banach spaces"))
for x in (d or {}).get("results", []):
    if "Dunford" in (x["title"] or "") and x["publication_year"] == 1994:
        c = citing(x["id"].split("/")[-1]); print("== Castillo-Gonzalez 1994 candidate:", x["id"], x["title"], "cited by", x["cited_by_count"], "listed", len(c))
        for y in c: allw.setdefault(y["id"], (y, set()))[1].add("Castillo-Gonzalez 1994")
rows = []
for x, src in allw.values():
    a = abstract(x); rows.append((x["publication_year"] or 0, x["title"] or "", x.get("doi") or x["id"], sorted(src), a))
rows.sort(key=lambda r: (r[0], r[1]))
with open(os.path.join(OUT, "citers.json"), "w") as f: json.dump(rows, f, indent=1)
print("total distinct citing works:", len(rows))
for r in rows:
    flag = "*" if any(k in (r[1]+" "+r[4]).lower() for k in keys) else " "
    print("%s %d | %s | %s | %s" % (flag, r[0], r[1][:140], r[2], ", ".join(s.split(" ")[0] for s in r[3])))
