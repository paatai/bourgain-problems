#!/usr/bin/env python3
"""P334, combined version: math symbols per section, to find left-over old names and double use after the renaming."""
import collections
import re

from compare_tokens import COMB, PAPER, TORAL, tokens


def math_tokens(s):
    out, math = [], False
    depth = 0
    for t, i, j in tokens(s):
        if t == "$":
            math = not math
        elif t == "\\[" or re.match(r"\\begin\{(equation|align|gather)", t):
            math = True
        elif t == "\\]" or re.match(r"\\end\{(equation|align|gather)", t):
            math = False
        elif math:
            out.append(t)
    return out


def sections(s):
    pos = [(m.start(), m.group(0)) for m in re.finditer(r"\\section\*?\{", s)]
    ends = [p for p, _ in pos[1:]] + [s.index("\\begin{thebibliography}")]
    return [s[p:e] for (p, _), e in zip(pos, ends)]


if __name__ == "__main__":
    secs = sections(COMB)
    names = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "A", "Prov"]
    assert len(secs) == len(names), len(secs)
    tab = collections.defaultdict(dict)
    for n, s in zip(names, secs):
        for t, c in collections.Counter(math_tokens(s)).items():
            if re.fullmatch(r"[A-Za-z]|\\[A-Za-z]+", t):
                tab[t][n] = c
    skip = set("""\\frac \\qquad \\quad \\log \\int \\sum \\in \\to \\le \\ge \\ne \\cdot \\cdots \\dots \\text \\Bigl \\Bigr \\bigl
    \\bigr \\left \\right \\infty \\mapsto \\times \\subset \\sup \\inf \\lim \\limsup \\liminf \\max \\min \\pm \\cos \\sin \\hat \\bar
    \\tilde \\overline \\widehat \\R \\C \\Z \\N \\Q \\T \\PR \\PC \\PNR \\PNC \\Leb \\pi \\circ \\det \\setminus \\not \\equiv \\iint
    \\partial \\cap \\cup \\bigcup \\prod \\pmatrix \\operatorname \\mathbb \\mathcal \\dist \\area \\RE \\IM \\Hol \\big \\Big \\bigm
    \\ll \\cong \\emptyset \\varnothing \\ord \\tr \\deg \\lfloor \\rfloor \\sqrt \\tfrac \\notin \\ni \\neq \\binom \\split""".split())
    for t in sorted(tab, key=lambda t: (t.startswith("\\"), t.lower(), t)):
        if t not in skip:
            print(f"{t:12s}", "  ".join(f"{n}:{c}" for n, c in tab[t].items()))
