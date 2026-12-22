"""Second version of the paper (e76615bc, 15:45 UTC) and of the sheet text (8ad76692) against the audited ones (841bbe76, bca374ab):
1. every fix F1-F12, S1-S4 entered (new wording once, old wording not left)?  2. what else differs: apply the fixes to the old text, delete the
lines with GATE and expand the two macros, then diff.   usage: python3 n_newversion.py"""
import difflib, re, sys
sys.argv = ["x"]
src = open("i_fixes.py", encoding="utf-8").read().split('if __name__')[0]
ns = {}; exec(compile(src, "i_fixes", "exec"), ns)
R = lambda f: open("versions/" + f, encoding="utf-8").read()
old, new = R("paper_841bbe76.tex"), R("paper_e76615bc.tex")
so, sn = R("SHEET-TEXT_bca374ab.md"), R("SHEET-TEXT_8ad76692.md")
for fixes, o, n, nm in ((ns["PAPER"], old, new, "paper"), (ns["SHEET"], so, sn, "sheet text")):
    for lab, kind, place, why, a, b in fixes:
        print(f"{nm} {lab:4} {kind:12} new wording: {n.count(b)} time(s); old wording left: {n.count(a) if a not in b else n.count(a)-n.count(b)*b.count(a)}")
def body(t, fix):
    if fix:
        for lab, kind, place, why, a, b in ns["PAPER"]:
            assert t.count(a) == 1, lab
            t = t.replace(a, b)
        ex = re.search(r"\\newcommand\{\\ExactSolutions\}\{(.*)\}\n", t).group(1)
        t = re.sub(r"\\newcommand\{\\(ExactSolutions|Companions)\}\{.*\}\n", "", t).replace(r"\ExactSolutions{}", ex)
    return [l for l in t.split("\n") if not l.startswith("%")]
A, B = body(old, True), body(new, False)
print("\nGATE left in the new source:", new.count("GATE"), "  comments left:", sum(l.startswith("%") for l in new.split("\n")))
print("Lines that still differ after the fixes, the removal of the comments and the expansion of \\ExactSolutions:")
for g in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
    if g[0] != "equal":
        for l in A[g[1]:g[2]]: print("  - " + l[:4000])
        for l in B[g[3]:g[4]]: print("  + " + l[:4000])
        print("  ---")
