"""Bibliographic data of the paper against Crossref (journal, volume, first page or article number, year, title)
and arXiv (title, authors).  Read only; two short requests per item.  Raw answers go to refs/bib/ (not committed)."""
import json
import os
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request

paper = sys.argv[1]
raw = "refs/bib"
os.makedirs(raw, exist_ok=True)
t = open(paper, encoding="utf-8").read()
bib = t[t.index("\\begin{thebibliography}"):t.index("\\end{thebibliography}")]
items = re.findall(r"\\bibitem\[[^\]]*\]\{([^}]*)\}\s*(.*?)(?=\n\s*\n|\Z)", bib, re.S)


def plain(s):
    s = re.sub(r"\\[`'^\"~=.]\{?\\?([A-Za-z])\}?", r"\1", s)
    s = re.sub(r"\\emph|\\textbf|\\mathbb|[{}$\\~]", " ", s)
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def get(url, name):
    fn = f"{raw}/{name}"
    if not os.path.exists(fn):
        for k in range(4):
            try:
                with urllib.request.urlopen(url, timeout=25) as r:
                    data = r.read()
                open(fn, "wb").write(data)
                break
            except Exception as e:                                     # noqa: BLE001
                time.sleep(4 * 2 ** k)
        else:
            return None
        time.sleep(3 if "arxiv" in url else 0.5)
    return open(fn, encoding="utf-8", errors="replace").read()


for key, body in items:
    title = re.search(r"\\emph\{(.*?)\}\s*,", body, re.S)
    title = plain(title.group(1)) if title else ""
    authors = plain(body.split("\\emph")[0])
    vol = re.search(r"\\textbf\{([0-9A-Za-z]+)\}", body)
    vol = vol.group(1) if vol else None
    year = re.search(r"\((\d{4})\)|, (\d{4})[,.]", body)
    year = (year.group(1) or year.group(2)) if year else None
    ax = re.search(r"arXiv:([a-z\-]*/?\d[\d.]*\d)", body)
    out = []
    if vol:
        q = urllib.parse.urlencode({"query.bibliographic": title + " " + authors, "rows": 5})
        a = get("https://api.crossref.org/works?" + q, key + ".crossref.json")
        if a is None:
            out.append("Crossref: no answer")
        else:
            best = None
            for w in json.loads(a)["message"]["items"]:
                wt = plain(" ".join(w.get("title", [""])))
                if wt and (wt == title or wt in title or title in wt) and w.get("volume", vol) == vol:
                    best = w
                    break
            if best is None:
                cand = [plain(" ".join(w.get("title", [""])))[:60] + " v" + str(w.get("volume")) for w in json.loads(a)["message"]["items"]][:3]
                out.append("Crossref: NOT FOUND; candidates " + " | ".join(cand))
            else:
                pg = best.get("page") or best.get("article-number") or ""
                yr = (best.get("published-print") or best.get("published") or best.get("issued"))["date-parts"][0][0]
                fam = [plain(x.get("family", "")) for x in best.get("author", [])]
                miss = [f for f in fam if f and f.split()[-1] not in authors]
                first = re.split(r"[-–]", pg)[0]
                okp = bool(first) and re.search(r"(?<!\d)" + re.escape(first) + r"(?!\d)", body) is not None
                oki = best.get("issue") is None or re.search(r"no\.~" + re.escape(best["issue"].replace("-", "--")), body) is not None
                out.append(f"Crossref: {best.get('container-title', [''])[0]} {best.get('volume')}({best.get('issue')}) {pg} [{yr}]"
                           f"; page {'ok' if okp else 'CHECK'}; issue {'ok' if oki else 'not printed or other'}"
                           f"; year {'ok' if str(yr) == year else 'CHECK ' + str(year)}; authors {'ok' if not miss else 'CHECK ' + str(miss)}")
    if ax:
        a = get("https://export.arxiv.org/api/query?id_list=" + ax.group(1), key + ".arxiv.xml")
        if a is None:
            out.append("arXiv: no answer")
        else:
            e = a[a.index("<entry>"):] if "<entry>" in a else ""
            at = re.search(r"<title>(.*?)</title>", e, re.S)
            at = plain(at.group(1)) if at else "?"
            an = [plain(x) for x in re.findall(r"<name>(.*?)</name>", e)]
            miss = [x for x in an if x.split()[-1] not in authors]
            jr = re.search(r"<arxiv:journal_ref[^>]*>(.*?)</arxiv:journal_ref>", e, re.S)
            same = at == title or at in title or title in at
            out.append(f"arXiv {ax.group(1)}: title {'ok' if same else 'CHECK: ' + at}; authors {'ok' if an and not miss else 'CHECK ' + str(miss)}"
                       + (f"; journal_ref {jr.group(1).strip()}" if jr else ""))
    if not out:
        out = ["no volume and no arXiv number (companion paper)"]
    print(f"[{key}] " + "\n      ".join(out))
