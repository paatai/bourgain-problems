#!/usr/bin/env python3
"""P334, combined version against its two sources: token-by-token comparison.

Written for the audit, independent of WORD-DIFF.txt and of the script of the author.
In math mode every letter, command, digit string and sign is one token; in text mode every word is one token.
White space is ignored. The program `diff -d` compares the token lists. Every difference is one "hunk".
Hunks of the form old name -> new name are counted in a table; all other hunks are printed with context.

Usage: python3 compare_tokens.py            table of renamings and all other hunks
       python3 compare_tokens.py all        every hunk with context
"""
import collections
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = open(os.path.join(HERE, "paper-4f9c6702.tex"), encoding="utf-8").read()
TORAL = open(os.path.join(HERE, "toral-49d8a4f0.tex"), encoding="utf-8").read()
COMB = open(os.path.join(HERE, "combined-0ca9d6c5.tex"), encoding="utf-8").read()

MATH_ENV = {"equation", "equation*", "align", "align*", "gather", "gather*"}
ONE = re.compile(r"\\(label|ref|eqref|cite|begin|end|bibitem)(\[[^\]]*\])?\{[^}]*\}")


def tokens(s):
    """list of (token, start, end)"""
    out, i, n = [], 0, len(s)
    stack = ["t"]  # t = text, m = math
    close = []     # (brace depth, mode) for \text{...} inside of math
    depth = 0
    while i < n:
        c = s[i]
        if c.isspace():
            i += 1
            continue
        if c == "%" and (i == 0 or s[i - 1] != "\\"):
            while i < n and s[i] != "\n":
                i += 1
            continue
        m = ONE.match(s, i)
        if m:
            t = m.group(0)
            out.append((t, i, m.end()))
            env = re.match(r"\\(begin|end)\{([^}]*)\}", t)
            if env and env.group(2) in MATH_ENV:
                if env.group(1) == "begin":
                    stack.append("m")
                else:
                    stack.pop()
            i = m.end()
            continue
        if s.startswith("\\[", i):
            stack.append("m")
            out.append(("\\[", i, i + 2))
            i += 2
            continue
        if s.startswith("\\]", i):
            stack.pop()
            out.append(("\\]", i, i + 2))
            i += 2
            continue
        if c == "$":
            if stack[-1] == "m":
                stack.pop()
            else:
                stack.append("m")
            out.append(("$", i, i + 1))
            i += 1
            continue
        m = re.compile(r"\\[A-Za-z]+\*?|\\.").match(s, i)
        if m:
            t = m.group(0)
            out.append((t, i, m.end()))
            i = m.end()
            if t in ("\\text", "\\textup", "\\operatorname", "\\emph") and i < n and s[i] == "{":
                close.append(depth)
                stack.append("t")
                out.append(("{", i, i + 1))
                depth += 1
                i += 1
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if close and close[-1] == depth:
                close.pop()
                stack.pop()
        if stack[-1] == "m":
            m = re.compile(r"\d+").match(s, i)
            if m:
                out.append((m.group(0), i, m.end()))
                i = m.end()
            else:
                out.append((c, i, i + 1))
                i += 1
        else:
            m = re.compile(r"[^\W_]+(?:['\u2019-][^\W_]+)*").match(s, i)
            if m:
                out.append((m.group(0), i, m.end()))
                i = m.end()
            else:
                out.append((c, i, i + 1))
                i += 1
    return out


def hunks(a, b):
    ta, tb = tokens(a), tokens(b)
    with tempfile.TemporaryDirectory() as d:
        fa, fb = os.path.join(d, "a"), os.path.join(d, "b")
        open(fa, "w").write("\n".join(t[0] for t in ta) + "\n")
        open(fb, "w").write("\n".join(t[0] for t in tb) + "\n")
        r = subprocess.run(["diff", "-d", fa, fb], capture_output=True, text=True).stdout
    res = []
    for m in re.finditer(r"^(\d+)(?:,(\d+))?([acd])(\d+)(?:,(\d+))?$", r, re.M):
        a1, a2 = int(m.group(1)), int(m.group(2) or m.group(1))
        b1, b2 = int(m.group(4)), int(m.group(5) or m.group(4))
        k = m.group(3)
        ia = (a1 - 1, a2) if k != "a" else (a1, a1)
        ib = (b1 - 1, b2) if k != "d" else (b1, b1)
        res.append((ia, ib))
    return ta, tb, res


def cut(s, start, end):
    """part of s from the first occurrence of start to the next occurrence of end"""
    i = s.index(start)
    j = s.index(end, i + len(start))
    return s[i:j]


def env(s, kind, label):
    i = s.index("\\begin{%s}\\label{%s}" % (kind, label))
    return s[i:s.index("\\end{%s}" % kind, i) + len("\\end{%s}" % kind)]


def show(name, a, b, every=False, plain=()):
    ta, tb, hs = hunks(a, b)
    table = collections.Counter()
    rest = []
    for (i1, i2), (j1, j2) in hs:
        old = "".join(t[0] + ("" if t[0] in "^_{}" else " ") for t in ta[i1:i2]).strip()
        new = "".join(t[0] + ("" if t[0] in "^_{}" else " ") for t in tb[j1:j2]).strip()
        if (old, new) in plain and not every:
            table[(old, new)] += 1
        else:
            rest.append(((i1, i2), (j1, j2)))
    print("=" * 100)
    print(name, "| tokens", len(ta), "->", len(tb), "| hunks", len(hs))
    print("=" * 100)
    for (o, w), c in sorted(table.items(), key=lambda t: -t[1]):
        print(f"   {c:4d} x  [{o}] -> [{w}]")
    for (i1, i2), (j1, j2) in rest:
        p, q = max(0, i1 - 9), min(len(ta) - 1, i2 + 6)
        u, v = max(0, j1 - 9), min(len(tb) - 1, j2 + 6)
        olds = a[ta[i1][1]:ta[i2 - 1][2]] if i2 > i1 else ""
        news = b[tb[j1][1]:tb[j2 - 1][2]] if j2 > j1 else ""
        pre = b[tb[u][1]:tb[j1][1]] if j1 < len(tb) else ""
        post = b[tb[j2][1]:tb[v][2]] if j2 < len(tb) else ""
        print("  *", re.sub(r"\s+", " ", f"... {pre}[-{olds}-]{{+{news}+}} {post} ..."))
    return rest


PLAIN_PAPER = {
    ("A", "S"), ("E", "a"), ("c", "a"), ("\\theta", "\\vartheta"), ("Q", "\\cT"), ("J", "\\cE"),
    ("\\mu", "\\nu"), ("\\mu", "\\nu_0"), ("\\kappa", "\\delta"), ("U", "\\cU"),
}
PLAIN_TORAL = {
    ("\\theta", "\\vartheta"), ("w", "d"), ("G", "W"), ("w", "\\tilde Q"), ("d", "\\delta"), ("\\Delta", "\\Xi"),
    ("\\Omega", "\\cO"), ("Z", "\\Sigma"), ("R", "R_1"), ("T", "I"), ("T", "D_*"), ("W", "\\cO"),
}
PLAIN_TORAL = {(o, re.sub(r"\\tilde Q", r"\\tilde Q", w)) for o, w in PLAIN_TORAL}

if __name__ == "__main__":
    every = len(sys.argv) > 1 and sys.argv[1] == "all"
    P = lambda x, y: cut(PAPER, x, y)
    T = lambda x, y: cut(TORAL, x, y)
    C = lambda x, y: cut(COMB, x, y)
    print("PART 1. THEOREMS")
    show("Theorem 1", env(PAPER, "theorem", "thm:main"), env(COMB, "theorem", "thm:main"), every)
    show("Theorem 2", env(PAPER, "theorem", "thm:toral"), env(COMB, "theorem", "thm:toral"), every)
    show("Theorem 3", env(TORAL, "theorem", "thm:three"), env(COMB, "theorem", "thm:three"), every)
    show("Corollary 4", env(TORAL, "corollary", "cor:cosine"), env(COMB, "corollary", "cor:cosine"), every)
    show("Proof of Corollary 4 and the paragraph after it",
         T("\\begin{proof}\nThese conditions", "\\subsection{What is settled"),
         C("\\begin{proof}\nThese conditions", "\\emph{Real-analytic functions.}"), every)
    print("\nPART 2. PAPER, SECTIONS 3 TO 7")
    show("Section 3 (Lemma 5, Remark 6)", P("\\section{An algebraic lemma}", "\\section{There is no"),
         C("\\section{An algebraic lemma}", "\\section{There is no"), every, PLAIN_PAPER)
    show("Section 4 (Proposition 7)", P("\\section{There is no", "\\section{\\texorpdfstring{The exponent is not"),
         C("\\section{There is no", "\\section{\\texorpdfstring{The exponent is not"), every, PLAIN_PAPER)
    show("Section 5 (Lemmas 8-12, proof of Theorem 1(a))",
         P("\\section{\\texorpdfstring{The exponent is not", "\\section{\\texorpdfstring{Uniform lower bounds: proof of Theorem~\\ref{thm:main}"),
         C("\\section{\\texorpdfstring{The exponent is not", "\\section{\\texorpdfstring{Uniform lower bounds: proof of Theorem~\\ref{thm:main}"),
         every, PLAIN_PAPER)
    show("Section 6 (Lemma 13, Remark 14, proof of Theorem 1(b), (c))",
         P("\\section{\\texorpdfstring{Uniform lower bounds: proof of Theorem~\\ref{thm:main}", "\\section{\\texorpdfstring{Toral automorphisms"),
         C("\\section{\\texorpdfstring{Uniform lower bounds: proof of Theorem~\\ref{thm:main}", "\\section{\\texorpdfstring{Zeros over"),
         every, PLAIN_PAPER)
    show("Section 7 (Proposition 15, proof of Theorem 2, Remarks 16-19)",
         P("\\section{\\texorpdfstring{Toral automorphisms", "\\section{Credit"),
         C("\\section{\\texorpdfstring{Zeros over", "\\section{Toral automorphisms: notation"), every, PLAIN_PAPER)
    print("\nPART 3. TORAL, SECTIONS 2 TO 9 AND APPENDIX")
    show("Section 8 (notation, Lemma 20)", T("\\section{Notation, and Herman's bound}", "\\section{Holonomies"),
         C("\\section{Toral automorphisms: notation", "\\section{Holonomies"), every, PLAIN_TORAL)
    names = [("Section 9 (Lemmas 21, 22)", "\\section{Holonomies", "\\section{An invariant measure that"),
             ("Section 10 (Proposition 23)", "\\section{An invariant measure that", "\\section{Separately"),
             ("Section 11 (Lemma 24)", "\\section{Separately", "\\section{The section is rational}"),
             ("Section 12 (Proposition 25)", "\\section{The section is rational}", "\\section{Rational sections"),
             ("Section 13 (Proposition 26)", "\\section{Rational sections", "\\section{\\texorpdfstring{Proof of Theorem~\\ref{thm:three}"),
             ("Section 14 (Theorem 3(a), (b), (c), Remark 27)", "\\section{\\texorpdfstring{Proof of Theorem~\\ref{thm:three}",
              "\\section{\\texorpdfstring{Uniform lower bounds: proof of Theorem~\\ref{thm:three}")]
    for n, x, y in names:
        show(n, T(x, y), C(x, y), every, PLAIN_TORAL)
    show("Section 15 (Lemmas 28, 29, Proposition 30, Theorem 3(d))",
         T("\\section{\\texorpdfstring{Uniform lower bounds: proof of Theorem~\\ref{thm:three}", "\\section{Consistency checks}"),
         C("\\section{\\texorpdfstring{Uniform lower bounds: proof of Theorem~\\ref{thm:three}", "\\section{Credit"), every, PLAIN_TORAL)
    show("Appendix A (Proposition 33)", T("\\appendix", "\\begin{thebibliography}"), C("\\appendix", "\\section*{Provenance}"),
         every, PLAIN_TORAL)
