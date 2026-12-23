"""arXiv sweep: every paper whose metadata mention "Dunford-Pettis"; key-word filter on title+abstract.
Output: audit/refs/arxiv.txt, audit/refs/arxiv.json"""
import json, os, re, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
REFS = os.path.join(HERE, "refs")
NS = {"a": "http://www.w3.org/2005/Atom", "o": "http://a9.com/-/spec/opensearch/1.1/"}


def fetch(q, start, n=100):
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": q, "start": start, "max_results": n, "sortBy": "submittedDate", "sortOrder": "descending"})
    for k in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "audit"}), timeout=60) as r:
                return ET.fromstring(r.read())
        except Exception as e:
            err = e
            time.sleep(5 * 2 ** k)
    print("FAILED", q, start, err)
    return None


docs = {}
for q in ('all:"Dunford-Pettis"', 'all:"Dunford Pettis"',
          'abs:"sufficiently Euclidean"', 'abs:"uniformly complemented" AND abs:"ell_2^n"',
          'abs:"finite-dimensional" AND abs:"ell_infty-sum" AND cat:math.FA',
          'abs:"Bourgain" AND abs:"question" AND abs:"ell_infty" AND cat:math.FA'):
    start = 0
    while True:
        root = fetch(q, start)
        if root is None:
            break
        tot = int(root.find("o:totalResults", NS).text)
        ents = root.findall("a:entry", NS)
        for e in ents:
            i = e.find("a:id", NS).text.rsplit("/abs/", 1)[-1]
            docs.setdefault(i, dict(id=i, date=e.find("a:published", NS).text[:10],
                                    title=" ".join(e.find("a:title", NS).text.split()),
                                    abs=" ".join(e.find("a:summary", NS).text.split()),
                                    auth=[a.find("a:name", NS).text for a in e.findall("a:author", NS)], q=[]))["q"].append(q)
        start += 100
        if start >= min(tot, 600) or not ents:
            break
        time.sleep(3)
    print("%-75s total %d" % (q, tot))
    time.sleep(3)

rows = sorted(docs.values(), key=lambda d: d["date"])
json.dump(rows, open(os.path.join(REFS, "arxiv.json"), "w"), indent=0)
KEY = re.compile(r"infty.{0,20}sum|sum.{0,40}infty|direct sum|ultrap|finite.dimensional|\bdual|bidual|Bourgain|counterexample", re.I)
with open(os.path.join(REFS, "arxiv.txt"), "w") as f:
    for d in rows:
        f.write("%s %s %s | %s | %s\n" % ("*" if KEY.search(d["title"] + " " + d["abs"]) else " ", d["date"], d["id"], d["title"][:150], "; ".join(d["auth"])[:80]))
print("distinct:", len(rows), " key words:", sum(1 for d in rows if KEY.search(d["title"] + " " + d["abs"])))
