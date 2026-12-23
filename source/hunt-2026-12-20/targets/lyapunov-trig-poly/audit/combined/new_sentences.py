#!/usr/bin/env python3
"""P334, combined version: every sentence outside of the proof sections that is not literally in one of the two sources.

A sentence is identified after removal of all white space. For each new sentence the closest sentence of the sources
is printed as well (ratio of difflib on words).
"""
import difflib
import re

from compare_tokens import COMB, PAPER, TORAL


def sentences(s):
    s = re.sub(r"(?m)^\s*%.*$", "", s)
    parts = re.split(r"(?<=[.!?:])(?:\}|\)|'')*\s+(?=[A-Z\\(`$])|\n\s*\n|\\item(?:\[[^\]]*\])?|\\(?:begin|end)\{(?:itemize|enumerate|abstract|quote|proof|remark|theorem|corollary)\}",
                     s)
    return [re.sub(r"\s+", " ", p).strip() for p in parts if p and p.strip()]


key = lambda t: re.sub(r"\s+", "", t)
src = {}
for name, text in (("Paper", PAPER), ("Toral", TORAL)):
    body = text[text.index("\\begin{document}"):text.index("\\begin{thebibliography}")]
    for t in sentences(body):
        src.setdefault(key(t), (name, t))

ranges = [("Title, abstract, Section 1", COMB[COMB.index("\\title"):COMB.index("\\section{Notation}\\label{sec:notation}")]),
          ("Section 2", COMB[COMB.index("\\section{Notation}\\label{sec:notation}"):COMB.index("\\section{An algebraic lemma}")]),
          ("Section 16", COMB[COMB.index("\\section{Credit and further remarks}"):COMB.index("\\appendix")]),
          ("Provenance", COMB[COMB.index("\\section*{Provenance}"):COMB.index("\\begin{thebibliography}")])]
words = {k: v[1].split() for k, v in src.items()}
for name, text in ranges:
    ss = sentences(text)
    new = [t for t in ss if key(t) not in src]
    print("=" * 100)
    print(f"{name}: {len(ss)} sentences, {len(ss) - len(new)} literally in a source, {len(new)} not")
    print("=" * 100)
    for t in new:
        w = t.split()
        best, score = None, 0
        for k, v in words.items():
            m = difflib.SequenceMatcher(None, w, v, autojunk=False)
            if m.real_quick_ratio() > score and m.quick_ratio() > score:
                r = m.ratio()
                if r > score:
                    best, score = k, r
        print(f"NEW   {t}")
        if score > 0.45:
            print(f"      closest ({src[best][0]}, {score:.2f}): {src[best][1]}")
        print()
