#!/usr/bin/env python3
"""P334: sentences of the two sources that are not literally in the combined version (introduction, notation,
credit, Provenance; the other sections are covered by compare_tokens.py). Was a hypothesis or a reservation lost?"""
import difflib
import re

def read(fn):
    return open(fn, encoding="utf-8").read()

def norm(s):
    return re.sub(r"\s+", " ", s).strip()

def sentences(s):
    s = re.sub(r"(?<!\\)%.*", "", s)
    s = re.sub(r"\\(begin|end)\{(itemize|enumerate|proof|remark|theorem|corollary|quote)\}(\\small)?", " ", s)
    s = s.replace("\\item", " ")
    return [t for t in (norm(x) for x in re.split(r"(?<=[.:;?!])\s+(?=[A-Z\\(`])", s)) if len(t) > 12]

P, T, C = read("paper-4f9c6702.tex"), read("toral-49d8a4f0.tex"), read("combined-0ca9d6c5.tex")
CN = norm(C)
CS = sentences(C)

def part(s, a, b):
    i = s.index(a)
    return s[i:s.index(b, i + 1)]

parts = [("Paper, abstract to Section 2", part(P, "\\begin{abstract}", "\\section{An algebraic lemma}")),
         ("Paper, Section 8 and Provenance", part(P, "\\section{Credit", "\\begin{thebibliography}")),
         ("Toral, abstract to Section 2", part(T, "\\begin{document}", "\\section{Holonomies")),
         ("Toral, Sections 10 and 11", part(T, "\\section{Consistency checks}", "\\appendix"))]
for name, s in parts:
    ss = sentences(s)
    lost = [x for x in ss if x not in CN]
    print("=" * 100)
    print(f"{name}: {len(ss)} sentences, {len(lost)} not literally in the combined version")
    print("=" * 100)
    for x in lost:
        best = max(CS, key=lambda y: difflib.SequenceMatcher(None, x, y, autojunk=False).quick_ratio())
        r = difflib.SequenceMatcher(None, x, best, autojunk=False).ratio()
        if r > 0.93:
            continue
        print("LOST ", x)
        print(f"   closest ({r:.2f}): {best[:400]}\n")
