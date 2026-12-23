#!/usr/bin/env python3
"""P334, combined version: do the macros have the same definition in the sources and in the combined version?

A macro with two definitions would change a formula without any trace in compare_tokens.py.
"""
import re

def preamble(f):
    s = open(f, encoding="utf-8").read()
    return s[:s.index("\\begin{document}")]

def balanced(s, i):
    d = 0
    for j in range(i, len(s)):
        d += (s[j] == "{") - (s[j] == "}")
        if d == 0:
            return s[i:j + 1], j + 1

def macros(s):
    out = {}
    for m in re.finditer(r"\\(newcommand|renewcommand|providecommand|DeclareMathOperator|def)\*?\s*\{?(\\[A-Za-z]+)\}?(\[\d\])?", s):
        i = s.index("{", m.end()) if s[m.end():m.end() + 1] != "{" else m.end()
        body, _ = balanced(s, i)
        out[m.group(2)] = (m.group(1) + (m.group(3) or ""), re.sub(r"\s+", "", body))
    return out

def rest(s):
    return [re.sub(r"\s+", " ", x) for x in re.findall(r"\\(?:documentclass|usepackage|newtheorem|theoremstyle|numberwithin|setcounter)[^\n]*", s)]

files = {"Paper": "paper-4f9c6702.tex", "Toral": "toral-49d8a4f0.tex", "combined": "combined-0ca9d6c5.tex"}
pre = {n: preamble(f) for n, f in files.items()}
M = {n: macros(s) for n, s in pre.items()}
body = {n: open(f, encoding="utf-8").read()[len(pre[n]):] for n, f in files.items()}
bad = 0
for k in sorted(set().union(*M.values())):
    row = [M[n].get(k) for n in files]
    defs = {r for r in row if r}
    use = [len(re.findall(re.escape(k) + r"(?![A-Za-z])", body[n])) for n in files]
    flag = "" if len(defs) == 1 else "  <-- DIFFERENT"
    if row[2] is None and use[2]:
        flag += "  <-- used in the combined version, but not defined"
    bad += bool(flag)
    print(f"{k:10s} uses {use}  " + " | ".join(f"{n}: {r[0]} {r[1]}" if r else f"{n}: -" for n, r in zip(files, row)) + flag)
print("macros:", len(set().union(*M.values())), " problems:", bad)
for n in files:
    print("\n" + n); print("  " + "\n  ".join(rest(pre[n])))
