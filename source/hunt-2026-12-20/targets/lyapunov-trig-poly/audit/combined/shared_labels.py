#!/usr/bin/env python3
"""P334, combined version: labels that occur in both sources.

Such a label could point to the wrong object after the merger without any warning of LaTeX. For every shared label
the object behind it is printed (first 110 characters after the label) in Paper, Toral and the combined version,
and all references to it in the combined version. The number of references is compared with the sources.
"""
import re

read = lambda f: re.sub(r"(?m)(?<!\\)%.*$", "", open(f, encoding="utf-8").read())
P, T, C = read("paper-4f9c6702.tex"), read("toral-49d8a4f0.tex"), read("combined-0ca9d6c5.tex")
lab = lambda s: {m.group(1): m.start() for m in re.finditer(r"\\label\{([^}]*)\}", s)}
LP, LT, LC = lab(P), lab(T), lab(C)
one = lambda s: re.sub(r"\s+", " ", s)
heads = [(m.start(), m.group(1)) for m in re.finditer(r"\\section\*?\{(.*?)\}(?:\\label|\n)", C)]
def sec(pos):
    r = [h for p, h in heads if p <= pos]
    return re.sub(r"\\texorpdfstring\{|\\ref\{|\}", "", r[-1])[:45] if r else "-"
print("labels: Paper", len(LP), " Toral", len(LT), " combined", len(LC), " shared by both sources", len(set(LP) & set(LT)))
for k in sorted(set(LP) & set(LT)):
    print("=" * 110)
    print(k, "| in the combined version:", "yes" if k in LC else "no")
    for n, s, L in (("Paper   ", P, LP), ("Toral   ", T, LT), ("combined", C, LC)):
        if k in L:
            print("  ", n, one(s[max(0, L[k] - 60):L[k] + 110]))
    pat = r"\\(?:eq)?ref\{" + re.escape(k) + r"\}"
    print("   references: Paper", len(re.findall(pat, P)), " Toral", len(re.findall(pat, T)), " combined", len(re.findall(pat, C)))
    for m in re.finditer(pat, C):
        print("     [" + sec(m.start()) + "]", one(C[m.start() - 60:m.end() + 45]))
