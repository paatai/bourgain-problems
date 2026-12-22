import sys, json, time, urllib.parse, urllib.request
UA = {"User-Agent": "bibliography-check/1.0 (mailto:noreply@example.org)"}
def get(url, tries=5):
    for t in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                return json.load(r)
        except Exception as e:
            err = e
            time.sleep(6 * (t + 1))
    return {"error": str(err)}
def show(q, rows=3):
    u = "https://api.crossref.org/works?rows=%d&query.bibliographic=%s&select=DOI,title,author,container-title,volume,issue,page,published,article-number,type" % (rows, urllib.parse.quote(q))
    d = get(u)
    print("##", q)
    if "error" in d:
        print("   ERROR", d["error"]); return
    for it in d["message"]["items"]:
        a = ", ".join(x.get("family", "?") for x in it.get("author", []))
        y = it.get("published", {}).get("date-parts", [[None]])[0]
        print("   ", a, "|", (it.get("title") or ["?"])[0][:110], "|", (it.get("container-title") or ["-"])[0], "|", it.get("volume"), "no.", it.get("issue"), "pp.", it.get("page"), it.get("article-number") or "", "|", y, "|", it.get("DOI"), "|", it.get("type"))
if __name__ == "__main__":
    for q in sys.argv[1:]:
        show(q); time.sleep(3)
