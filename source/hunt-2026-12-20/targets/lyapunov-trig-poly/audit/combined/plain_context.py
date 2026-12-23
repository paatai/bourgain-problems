#!/usr/bin/env python3
"""P334, combined version: every one-letter renaming with its context (to see that the right object was renamed)."""
import re
import compare_tokens as ct


def run(name, a, b, plain):
    ta, tb, hs = ct.hunks(a, b)
    print("== " + name)
    for (i1, i2), (j1, j2) in hs:
        old = "".join(t[0] + ("" if t[0] in "^_{}" else " ") for t in ta[i1:i2]).strip()
        new = "".join(t[0] + ("" if t[0] in "^_{}" else " ") for t in tb[j1:j2]).strip()
        if (old, new) in plain:
            u, v = max(0, i1 - 6), min(len(ta) - 1, i2 + 6)
            s = a[ta[u][1]:ta[i1][1]] + "[" + a[ta[i1][1]:ta[i2 - 1][2]] + "->" + b[tb[j1][1]:tb[j2 - 1][2]] + "]" + a[ta[i2][1]:ta[v][2]]
            print("  " + re.sub(r"\s+", " ", s))


P, T, C = (lambda x, y: ct.cut(ct.PAPER, x, y)), (lambda x, y: ct.cut(ct.TORAL, x, y)), (lambda x, y: ct.cut(ct.COMB, x, y))
U1 = "\\section{\\texorpdfstring{Uniform lower bounds: proof of Theorem~\\ref{thm:main}"
U3 = "\\section{\\texorpdfstring{Uniform lower bounds: proof of Theorem~\\ref{thm:three}"
E1 = "\\section{\\texorpdfstring{The exponent is not"
T3 = "\\section{\\texorpdfstring{Proof of Theorem~\\ref{thm:three}"
run("4", P("\\section{There is no", E1), C("\\section{There is no", E1), ct.PLAIN_PAPER)
run("5", P(E1, U1), C(E1, U1), ct.PLAIN_PAPER)
run("6", P(U1, "\\section{\\texorpdfstring{Toral automorphisms"), C(U1, "\\section{\\texorpdfstring{Zeros over"), ct.PLAIN_PAPER)
run("7", P("\\section{\\texorpdfstring{Toral automorphisms", "\\section{Credit"), C("\\section{\\texorpdfstring{Zeros over", "\\section{Toral automorphisms: notation"), ct.PLAIN_PAPER)
run("8", T("\\section{Notation, and Herman's bound}", "\\section{Holonomies"), C("\\section{Toral automorphisms: notation", "\\section{Holonomies"), ct.PLAIN_TORAL)
for n, x, y in [("10", "\\section{An invariant measure that", "\\section{Separately"), ("11", "\\section{Separately", "\\section{The section is rational}"),
                ("12", "\\section{The section is rational}", "\\section{Rational sections"), ("13", "\\section{Rational sections", T3), ("14", T3, U3)]:
    run(n, T(x, y), C(x, y), ct.PLAIN_TORAL)
run("15", T(U3, "\\section{Consistency checks}"), C(U3, "\\section{Credit"), ct.PLAIN_TORAL)
run("A", T("\\appendix", "\\begin{thebibliography}"), C("\\appendix", "\\section*{Provenance}"), ct.PLAIN_TORAL)
