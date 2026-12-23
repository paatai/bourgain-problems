"""Final version of the amplitude paper (16:37 UTC) against the version that was read as a whole (16:09 UTC).

(1) sums of the files, (2) word-level list of all places that differ, (3) the companion paper on the
eigenvalues: are the statements and the proofs the same as in the version that was compared before?
Read only; prints everything.
"""
import difflib
import hashlib
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
P218 = os.path.normpath(os.path.join(HERE, "..", ".."))
REPO = os.path.normpath(os.path.join(P218, "..", "..", "..", "..", ".."))


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def text(path):
    return open(path, encoding="utf-8").read()


old = os.path.join(P218, "audit6", "paper", "paper-printed-1609.tex")
new = os.path.join(P218, "audit6", "paper", "paper-printed-1637.tex")
live = os.path.join(REPO, "papers", "p218-almost-periodic-solutions-random-nls.tex")
print("(1) sums")
for f in (old, new, live, live[:-4] + ".pdf", os.path.join(P218, "PAPER-VERSION-AMPLITUDE.txt")):
    print("   ", sha(f), os.path.relpath(f, REPO))
print("    frozen copy = file in papers/:", sha(new) == sha(live))

a, b = text(old).split("\n"), text(new).split("\n")
places = [o for o in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if o[0] != "equal"]
print("\n(2) places that differ:", len(places))
for n, (_, i1, i2, j1, j2) in enumerate(places, 1):
    print(f"\n  {n}. old lines {i1 + 1}-{i2}, new lines {j1 + 1}-{j2}")
    wa, wb = " ".join(a[i1:i2]).split(), " ".join(b[j1:j2]).split()
    for tag, p1, p2, q1, q2 in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes():
        if tag != "equal":
            print("     old: [" + " ".join(wa[p1:p2]) + "]")
            print("     new: [" + " ".join(wb[q1:q2]) + "]")

ENV = "theorem|proposition|lemma|corollary|remark|inputthm"


def statements(t):
    return [(m[1], " ".join(m[2].split())) for m in re.finditer(r"\\begin\{(%s)\}(.*?)\\end\{\1\}" % ENV, t, re.S)]


sa, sb = statements(text(old)), statements(text(new))
print("\n    numbered statements:", len(sa), len(sb), "; identical:", sa == sb)

c_old = os.path.join(P218, "audit-paper", "versions", "paper_424d00b2.tex")
c_new = os.path.join(REPO, "papers", "p218-eigenvalues-anderson-model-nonresonance.tex")
ta, tb = text(c_old), text(c_new)
print("\n(3) companion on the eigenvalues")
print("   ", sha(c_old), "\n   ", sha(c_new))
print("    numbered statements:", len(statements(ta)), len(statements(tb)), "; identical:", statements(ta) == statements(tb))


def body(t):
    second = t.index("\\section{", t.index("\\section{") + 1)
    return t[second:t.index("\\section*{Provenance}")]


print("    text from Section 2 to the section Provenance identical:", body(ta) == body(tb), f"({len(body(tb))} characters)")
for name, start, stop in (
    ("(D)", "\\item[(D)]", "\n"),
    ("(L)", "\\item[(L)]", "\\end{itemize}"),
    ("(P1) to (P3)", "\\item[(P1)]", "\\end{itemize}"),
    ("sentence with tau_r", "(P1) and (P2) are standard forms of localization.", "\n"),
):
    pa, pb = (t[t.index(start):t.index(stop, t.index(start))] for t in (ta, tb))
    print(f"    {name} identical:", pa == pb, f"({len(pb)} characters)")
print("    tau_r = d(4r+5)+1 is there:", "one can take $\\tau_r=d(4r+5)+1$" in tb)
order, k = [], 0
for m in re.finditer(r"\\begin\{(theorem|proposition|lemma|corollary|remark)\}(?:\[[^\]]*\])?(?:\\label\{([^}]*)\})?", tb):
    k += 1
    if m[2] in ("thm:linear", "thm:infinite", "prop:good"):
        order.append((m[1], k, m[2]))
print("    order of the quoted statements in the common counter:", order)

print("\n(4) titles of the companions: bibliography of the final version against the files in papers/")


def braces(t, start):
    depth, i = 0, start
    while True:
        depth += {"{": 1, "}": -1}.get(t[i], 0)
        i += 1
        if depth == 0:
            return t[start + 1:i - 1]


def norm(s):
    return " ".join(s.replace("\\\\", " ").split())


paper = text(new)
for key, name in (
    ("CP1", "p218-eigenvalues-anderson-model-nonresonance.tex"),
    ("CP2", "p218-almost-periodic-solutions-small-hopping.tex"),
    ("CP3", "p218-almost-periodic-solutions-positive-density.tex"),
):
    f = os.path.join(REPO, "papers", name)
    t = text(f)
    p = t.index("\\title[")
    title = norm(braces(t, t.index("{", t.index("]", p))))
    q = paper.index("\\bibitem[%s]" % key)
    cited = norm(braces(paper, paper.index("{", paper.index("\\emph", q))))
    print(f"    [{key}] {sha(f)}  same title: {title == cited}")
