"""Token-level comparison of the audited object with the combined version in next/ (state 15:51). Prints for every section the
distinct replacements (old -> new) with their numbers. Auditor's own program; reading only."""
import re, difflib, collections, sys
O = open("P334_TORAL_THEOREM.tex").read()
C = open("refs/combined_1551.tex").read()
tok = re.compile(r"\\[A-Za-z]+|\\.|[A-Za-z]{2,}|[A-Za-z]|\d+|[^\s\w]")


def section(T, start, end):
    i = T.index(start)
    j = T.index(end, i + 5)
    return T[i:j]


pairs = [
    ("Notation and Lemma 5", "\\section{Notation, and Herman", "\\section{Holonomies", "\\section{Toral automorphisms: notation", "\\section{Holonomies"),
    ("Theorem 3", "\\begin{theorem}\\label{thm:three}", "\\end{theorem}", "\\begin{theorem}\\label{thm:three}", "\\end{theorem}"),
    ("Corollary 4", "\\begin{corollary}\\label{cor:cosine}", "\\end{proof}", "\\begin{corollary}\\label{cor:cosine}", "\\end{proof}"),
    ("Holonomies", "\\section{Holonomies", "\\section{An invariant", "\\section{Holonomies", "\\section{An invariant"),
    ("Measure", "\\section{An invariant", "\\section{Separately", "\\section{An invariant", "\\section{Separately"),
    ("Separately", "\\section{Separately", "\\section{The section is", "\\section{Separately", "\\section{The section is"),
    ("Rational", "\\section{The section is", "\\section{Rational", "\\section{The section is", "\\section{Rational"),
    ("Frequencies", "\\section{Rational", "\\section{\\texorpdfstring{Proof of Theorem~\\ref{thm:three}", "\\section{Rational", "\\section{\\texorpdfstring{Proof of Theorem~\\ref{thm:three}"),
    ("Proof abc", "\\section{\\texorpdfstring{Proof of Theorem~\\ref{thm:three}", "\\section{\\texorpdfstring{Uniform lower bounds: proof of Theorem~\\ref{thm:three}", "\\section{\\texorpdfstring{Proof of Theorem~\\ref{thm:three}", "\\section{\\texorpdfstring{Uniform lower bounds: proof of Theorem~\\ref{thm:three}"),
    ("Proof d", "\\section{\\texorpdfstring{Uniform lower bounds: proof of Theorem~\\ref{thm:three}", "\\section{Consistency", "\\section{\\texorpdfstring{Uniform lower bounds: proof of Theorem~\\ref{thm:three}", "\\section{Credit"),
    ("Appendix A", "\\section{A second proof", "\\begin{thebibliography}", "\\section{A second proof", "\\section*{Provenance}"),
]
for name, a, b, c, d in pairs:
    x, y = tok.findall(section(O, a, b)), tok.findall(section(C, c, d))
    sm = difflib.SequenceMatcher(None, x, y, autojunk=False)
    cnt = collections.Counter()
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != "equal":
            cnt[(" ".join(x[i1:i2]), " ".join(y[j1:j2]))] += 1
    print("=====", name, "tokens", len(x), len(y))
    for (p, q), n in cnt.most_common():
        print("  %3d  [%s] -> [%s]" % (n, p, q))
