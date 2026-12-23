"""Builds ../AUDIT-PAPER-EIGENVALUES.md from report_source.md: inserts the fixes of the paper and of the sheet text from i_fixes.py
(so old and new wording are exactly the tested strings) and checks that the
sha256 values of the live files (paper, PDF, sheet text) are in the report.   usage: python3 build_report.py"""
import hashlib
import subprocess
import sys

P = "/agent/repos/bourgain-problems/papers/p218-eigenvalues-anderson-model-nonresonance.tex"
S = "../SHEET-TEXT.md"
AUDITED = {P: "versions/paper_841bbe76.tex", S: "versions/SHEET-TEXT_bca374ab.md"}    # full audit; the fixes refer to these
CREDIT = {P: "versions/paper_424d00b2.tex", S: "versions/SHEET-TEXT_09812a38.md"}      # p_credit.py refers to these
sha = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
for a in (P, P.replace(".tex", ".pdf"), S):                                             # final version, compared with q_final.py
    n = open("report_source.md", encoding="utf-8").read().count(sha(a))
    print(a.split("/")[-1], sha(a)[:12], f"= final version of the report ({n}x)" if n else "CHANGED: this sum is not in the report")
md = subprocess.run([sys.executable, "i_fixes.py", AUDITED[P], AUDITED[S], "/tmp/fixed", "markdown"],
                    capture_output=True, text=True, check=True).stdout
i = md.index("**S1 ")
cr = subprocess.run([sys.executable, "p_credit.py", CREDIT[P], CREDIT[S], "/tmp/credit", "markdown"],
                    capture_output=True, text=True, check=True).stdout
k = cr.index("**S5 ")
src = open("report_source.md", encoding="utf-8").read()
for tag, text in (("<<FIXES-PAPER>>", md[:i].strip()), ("<<FIXES-SHEET>>", md[i:].strip()),
                  ("<<CREDIT-PAPER>>", cr[:k].strip()), ("<<CREDIT-SHEET>>", cr[k:].strip())):
    assert src.count(tag) == 1, tag
    src = src.replace(tag, text)
assert "<<" not in src
open("../AUDIT-PAPER-EIGENVALUES.md", "w", encoding="utf-8").write(src)
print("report:", src.count("\n"), "lines,", len(src.split()), "words")
