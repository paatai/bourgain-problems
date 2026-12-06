#!/usr/bin/env python3
"""Parse the per-source catalogs in catalog/*.md into entry records.

Each entry is a '### <ID>  <short name>' block followed by '- Field: ...' lines (continuation lines are
indented).  Blocks end at the next '#'-heading or at a '---' rule.  The raw lines are kept verbatim so that
quotes can be copied exactly into CATALOG.md.
"""
import os
import re
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = os.path.join(ROOT, "catalog")

SOURCES = OrderedDict([
    ("AX1", ("arxiv_part1.md", r"AX1-\d+")),
    ("AX2", ("arxiv_part2.md", r"AX2-\d+")),
    ("AX3", ("arxiv_part3.md", r"AX3-\d+")),
    ("PL", ("problem_lists.md", r"PL-\d+")),
    ("MEM", ("memorial_and_attributions.md", r"MEM-\d+")),
    ("LD", ("attributions_from_abstracts.md", r"LD-\d+")),
    ("ZA", ("zb_pre1988.md", r"ZA-\d+")),
    ("ZB", ("zb_1988_1999.md", r"ZB-\d+")),
    ("ZC", ("zb_2000_2007.md", r"ZC-\d+")),
    ("ZD", ("zb_2008plus.md", r"ZD-\d+")),
    ("E", ("status_early.md", r"E\d[a-z]?|E\d-[A-Za-z0-9]+")),
])

FIELD_RE = re.compile(r"^- ([A-Z][^:]{0,250}?):\s?(.*)$")


def parse_file(prefix):
    fname, idpat = SOURCES[prefix]
    path = os.path.join(CAT, fname)
    if not os.path.exists(path):
        return []
    head_re = re.compile(r"^### (" + idpat + r")\s+(.*?)\s*$")
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    entries = []
    cur = None
    for ln in lines:
        m = head_re.match(ln)
        if m:
            if cur:
                entries.append(cur)
            cur = {"id": m.group(1), "title": m.group(2), "head": ln, "lines": [], "src": fname}
            continue
        if cur is None:
            continue
        if ln.startswith("#") or ln.strip() == "---":
            entries.append(cur)
            cur = None
            continue
        cur["lines"].append(ln)
    if cur:
        entries.append(cur)
    for e in entries:
        while e["lines"] and not e["lines"][-1].strip():
            e["lines"].pop()
        while e["lines"] and not e["lines"][0].strip():
            e["lines"].pop(0)
        e["fields"] = split_fields(e["lines"])
    return entries


def split_fields(lines):
    """Ordered list of (name, text) with continuation lines joined by newlines."""
    out = []
    for ln in lines:
        m = FIELD_RE.match(ln)
        if m and not ln.startswith("  "):
            out.append([m.group(1), m.group(2)])
        elif out:
            out[-1][1] += "\n" + ln
        else:
            out.append(["", ln])
    return [(a, b) for a, b in out]


def field(e, *names):
    for n, t in e["fields"]:
        for want in names:
            if n == want or n.startswith(want):
                return t
    return ""


def all_entries(include_missing=True):
    res = OrderedDict()
    for p in SOURCES:
        for e in parse_file(p):
            if e["id"] in res:
                raise SystemExit("duplicate id %s" % e["id"])
            res[e["id"]] = e
    return res


def arxiv_list():
    """arXiv id (no version) -> (date, id with version, title, authors)."""
    out = OrderedDict()
    with open(os.path.join(CAT, "arxiv_list.tsv"), encoding="utf-8") as fh:
        for ln in fh:
            parts = ln.rstrip("\n").split("\t")
            if len(parts) < 4:
                continue
            date, aid, title, authors = parts[:4]
            out[re.sub(r"v\d+$", "", aid)] = (date, aid, title, authors)
    return out


if __name__ == "__main__":
    ents = all_entries()
    from collections import Counter
    print(Counter(re.sub(r"[-\d].*", "", k) for k in ents))
