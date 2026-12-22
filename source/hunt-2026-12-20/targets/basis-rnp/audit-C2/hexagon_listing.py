"""Literature check on the preprint server Hexagon (hexagonmath.org).

Read-only use of the public API /api/v1/works (allowed by robots.txt; /search and /api/query are not used).
1. Lists all works with subject or cross-list math.FA, and all works with MSC 46Bxx.
2. Lists all works that match some words of our question.
Prints identifier, date, title, authors. "**" marks works whose title, abstract or tags contain a key word;
for these the abstract is printed at the end.
"""
import json
import re
import time
import urllib.parse
import urllib.request

BASE = "https://hexagonmath.org/api/v1/works"
KEYS = re.compile(r"radon|nikod|\brnp\b|schauder|dentab|point of continuity|\bpcp\b|krein.?milman|strongly regular|"
                  r"finite-dimensional (schauder )?decomposition|basic sequence|bourgain-rosenthal|\bbush\b|dyadic tree", re.I)


def get(params):
    url = BASE + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "literature-check"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.loads(r.read().decode())


def pages(params):
    params = dict(params, limit=100)
    total = None
    while True:
        d = get(params)
        p = d.get("page") or {}
        total = p.get("total") if total is None else total
        for w in d.get("works", []):
            yield w
        if not p.get("has_more") or not p.get("next_cursor"):
            return
        params["cursor"] = p["next_cursor"]
        time.sleep(0.4)


def names(w):
    return ", ".join(str(a.get("name")) for a in (w.get("authors") or []))


def show(w):
    return f"{w['identifier']} | {str(w.get('publishedAt'))[:10]} | {w['title']} | {names(w)}"


def text(w):
    return " ".join([w.get("title") or "", w.get("abstract") or "", " ".join(map(str, w.get("tags") or [])),
                     w.get("comments") or ""])


if __name__ == "__main__":
    seen = {}
    for label, params in [("subject math.FA", {"subject": "math.FA"}), ("msc 46B", {"msc": "46B"})]:
        n = 0
        for w in pages(params):
            n += 1
            seen[w["identifier"]] = w
        print(f"{label}: {n} works")
    for field, word in [("q", "Radon"), ("q", "Nikodym"), ("q", "Schauder basis"), ("q", "dentab"),
                        ("q", "point of continuity"), ("q", "Krein-Milman"), ("q", "strongly regular"),
                        ("q", "Banach space"), ("q", "Diestel"), ("q", "finite-dimensional decomposition")]:
        n = 0
        for w in pages({field: word}):
            n += 1
            seen[w["identifier"]] = w
        print(f"{field} = '{word}': {n} works")
        time.sleep(0.4)
    print("different works:", len(seen))
    marked = []
    for i, w in sorted(seen.items()):
        m = KEYS.search(text(w))
        if m:
            marked.append(w)
        print(("** " if m else "   ") + show(w))
    print("\n==== abstracts of the marked works ====")
    for w in marked:
        print("\n" + show(w))
        print("  msc:", w.get("mscCodes"), " tags:", w.get("tags"))
        print("  " + re.sub(r"\s+", " ", w.get("abstract") or ""))
