"""Auditor: literal comparison of all numbered statements of the audited text with the combined text of 15:51 UTC.
Only white space and \\label{...} are normalized. Every remaining token difference is printed."""
import re, difflib, hashlib, sys
A = open("P334_TORAL_THEOREM.tex", encoding="utf-8").read()
B = open(sys.argv[1] if len(sys.argv) > 1 else "refs/combined_1551.tex", encoding="utf-8").read()
print("audited ", hashlib.sha256(A.encode()).hexdigest()); print("combined", hashlib.sha256(B.encode()).hexdigest())
ENV = "theorem|proposition|lemma|corollary|remark"
def get(t):
    out = []
    for m in re.finditer(r"\\begin\{(%s)\}(.*?)\\end\{\1\}" % ENV, t, re.S):
        lab = re.search(r"\\label\{(.*?)\}", m.group(2))
        out.append((m.group(1), lab.group(1) if lab else None, m.group(2), t[:m.start()].count("\n") + 1))
    return out
tok = lambda s: re.findall(r"\\[A-Za-z]+|\\.|[A-Za-z]+|\d+|\S", re.sub(r"\\label\{.*?\}", " ", s))
a, b = get(A), get(B)
for kind, lab, body, line in a:
    best = max((x for x in b if x[0] == kind), key=lambda x: difflib.SequenceMatcher(None, tok(body), tok(x[2]), autojunk=False).ratio())
    ta, tb = tok(body), tok(best[2])
    sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
    d = [(o, " ".join(ta[max(0, i1 - 4):i1]), " ".join(ta[i1:i2]), " ".join(tb[j1:j2]), " ".join(ta[i2:i2 + 3])) for o, i1, i2, j1, j2 in sm.get_opcodes() if o != "equal"]
    print("\n%s %s (line %d) <-> %s (line %d): %s, tokens %d / %d" % (kind, lab, line, best[1], best[3], "IDENTICAL" if not d else "%d differences" % len(d), len(ta), len(tb)))
    for x in d: print("    ... %s [ %s ] -> [ %s ] %s ..." % x[1:])
