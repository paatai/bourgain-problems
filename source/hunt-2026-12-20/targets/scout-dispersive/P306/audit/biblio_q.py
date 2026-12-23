import json, sys, time, urllib.request, urllib.parse
UA = {"User-Agent": "Mozilla/5.0 bibliography-check"}
def get(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=15) as r:
            return json.load(r)
    except Exception as e:
        return {"error": str(e)}
for q in sys.argv[1:]:
    d = get("https://api.openalex.org/works?per-page=3&select=id,doi,title,publication_year,biblio,primary_location,authorships,type&search=" + urllib.parse.quote(q))
    print("##", q, flush=True)
    if "error" in d:
        print("   ERROR", d["error"], flush=True); time.sleep(2); continue
    for w in d.get("results", []):
        b = w.get("biblio") or {}
        src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name")
        au = ", ".join(a["author"]["display_name"].split()[-1] for a in w.get("authorships", [])[:5])
        print("   ", au, "|", (w.get("title") or "")[:100], "|", src, "|", b.get("volume"), "no.", b.get("issue"), "pp.", b.get("first_page"), "-", b.get("last_page"), "|", w.get("publication_year"), "|", w.get("doi"), flush=True)
    time.sleep(1.5)
