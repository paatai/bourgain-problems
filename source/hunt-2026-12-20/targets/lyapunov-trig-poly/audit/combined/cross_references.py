#!/usr/bin/env python3
"""P334, combined version: every reference from one part of the paper to another one.

Parts: common = Sections 1, 2; I = Sections 3-6 (Theorem 1); II = Section 7 (Theorem 2);
III = Sections 8-15 and Appendix A (Theorem 3); credit = Section 16 and Provenance.
References to common are not printed. For the theorems of Section 1 the part that proves them is used.
"""
import re

C = open("combined-0ca9d6c5.tex", encoding="utf-8").read()
C = re.sub(r"(?m)(?<!\\)%.*$", "", C)
C = C[C.index("\\begin{document}"):C.index("\\begin{thebibliography}")]
secs, num, app = [], 0, False
for m in re.finditer(r"\\appendix|\\section(\*?)\{", C):
    if m.group(0) == "\\appendix":
        app = True
    elif m.group(1):
        secs.append((m.start(), "Provenance"))
    elif app:
        secs.append((m.start(), "A"))
    else:
        num += 1
        secs.append((m.start(), str(num)))

def section(pos):
    s = "0"
    for p, n in secs:
        if p <= pos:
            s = n
    return s

def part(s):
    if s in ("0", "1", "2"):
        return "common"
    if s in ("3", "4", "5", "6"):
        return "I"
    if s == "7":
        return "II"
    if s in ("16", "Provenance"):
        return "credit"
    return "III"

labels = {m.group(1): m.start() for m in re.finditer(r"\\label\{([^}]*)\}", C)}
special = {"thm:main": "I", "thm:toral": "II", "thm:three": "III", "cor:cosine": "III"}
envs = [(m.start(), m.group(1), m.end()) for m in re.finditer(r"\\begin\{(lemma|proposition|theorem|corollary|remark|proof)\}", C)]
total = cross = 0
for m in re.finditer(r"\\(?:eq)?ref\{([^}]*)\}", C):
    total += 1
    here, lab = part(section(m.start())), m.group(1)
    assert lab in labels, lab
    there = special.get(lab, part(section(labels[lab])))
    if here in ("common", "credit") or there in ("common", here):
        continue
    cross += 1
    inside = [e for e in envs if e[0] < m.start() and C.find("\\end{" + e[1] + "}", e[0]) > m.start()]
    env = inside[-1][1] if inside else "text"
    lb = re.search(r"\\label\{([^}]*)\}", C[inside[-1][0]:inside[-1][0] + 400]) if inside and env != "proof" else None
    print(f"Section {section(m.start())} (part {here}), {env} {lb.group(1) if lb else ''} -> {lab} (part {there}):",
          re.sub(r"\s+", " ", C[m.start() - 70:m.end() + 40]))
print("references:", total, " between the parts I, II, III:", cross)
