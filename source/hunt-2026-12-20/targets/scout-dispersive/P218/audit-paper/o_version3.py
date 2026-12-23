"""Version of 15:57 UTC (424d00b2, 09812a38) against the version of 15:45 UTC (e76615bc, 8ad76692).
1. The paper: which sections differ?  2. All differing lines, old and new.  3. Are the fixes F1-F12, S1-S4 still there?
4. Bibliography: every item cited, no citation undefined.  5. The files in papers/ and P218/ are still these versions.
usage: python3 o_version3.py"""
import difflib, hashlib, re

R = lambda f: open("versions/" + f, encoding="utf-8").read()
old, new = R("paper_e76615bc.tex"), R("paper_424d00b2.tex")
so, sn = R("SHEET-TEXT_8ad76692.md"), R("SHEET-TEXT_09812a38.md")

# sections and subsections as (title, text)
def parts(t):
    cut = [m.start() for m in re.finditer(r"^\\(?:sub)?section\*?\{|^\\begin\{thebibliography\}|^\\begin\{abstract\}", t, re.M)]
    cut = [0] + cut + [len(t)]
    return [(t[a:b].split("\n")[0][:70] if a else "preamble", t[a:b]) for a, b in zip(cut, cut[1:])]
A, B = parts(old), parts(new)
assert [a[0] for a in A] == [b[0] for b in B]
print("paper:", len(A), "parts; parts that differ:", [a[0] for a, b in zip(A, B) if a[1] != b[1]])

def show(a, b, name):
    print("\n==", name)
    a, b = a.split("\n"), b.split("\n")
    for g in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if g[0] != "equal":
            for l in a[g[1]:g[2]]: print("  - " + l)
            for l in b[g[3]:g[4]]: print("  + " + l)
            print("  ---")
show(old, new, "paper")
show(so, sn, "sheet text")

src = open("i_fixes.py", encoding="utf-8").read().split("if __name__")[0]
ns = {}; exec(compile(src, "i_fixes", "exec"), ns)
print("\nfixes in the new versions (new wording / old wording that is left):")
for lst, t in ((ns["PAPER"], new), (ns["SHEET"], sn)):
    print("  " + ", ".join(f"{x[0]} {t.count(x[5])}/{t.count(x[4]) - t.count(x[5]) * x[5].count(x[4])}" for x in lst))
s4 = "For some combinations \\(n\\cdot\\omega+E-E'\\) with two further eigenvalues see their Theorems 2.5 and 2.6 (finite volume)."
print("  S4: the sentence itself is still there:", sn.count(s4), "(the words before it were replaced)")

cited = set()
for m in re.finditer(r"\\cite(?:\[[^\]]*\])?\{([^}]*)\}", new):
    cited |= {k.strip() for k in m.group(1).split(",")}
items = re.findall(r"\\bibitem\[[^\]]*\]\{([^}]*)\}", new)
print(f"\nbibliography: {len(items)} items, not cited: {sorted(set(items) - cited)}, undefined: {sorted(cited - set(items))}")

P = "/agent/repos/bourgain-problems/papers/p218-eigenvalues-anderson-model-nonresonance.tex"
for f, t in ((P, new), ("../SHEET-TEXT.md", sn)):
    print(f.split("/")[-1], "is this version:", hashlib.sha256(open(f, "rb").read()).digest() == hashlib.sha256(t.encode()).digest())
