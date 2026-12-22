r"""Final version against 424d00b2 (paper) and 09812a38 (SHEET-TEXT.md).
1. Copies the two live files to versions/ and prints the sha256 values.
2. Expected text = old version + F13, F14, (F15), S5, S6 of p_credit.py + the sentence on the common AI model in the Provenance
   + number of pages.  Prints for every fix whether the new wording is there and whether an old wording is left, and every
   difference between the live text and the expected text, word by word.
3. Compiles the paper once (three runs) in a clean folder: pages, warnings, numbers of all labels and of all theorems against
   the old version, bibliography, text of the PDF in papers/ against the text of the compiled PDF.
4. What the companion papers quote: Theorem 5(iii), Proposition 6, titles.
usage: python3 q_final.py"""
import difflib
import hashlib
import os
import re
import shutil
import subprocess

ROOT = "/agent/repos/bourgain-problems/"
PAPER = ROOT + "papers/p218-eigenvalues-anderson-model-nonresonance"
SHEET = "../SHEET-TEXT.md"
MODEL = "Several of these agents use the same AI model, so common errors are possible."
rd = lambda f: open(f, encoding="utf-8").read()
sha = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()

old, olds = rd("versions/paper_424d00b2.tex"), rd("versions/SHEET-TEXT_09812a38.md")
new, news = rd(PAPER + ".tex"), rd(SHEET)
hp, hs = sha(PAPER + ".tex"), sha(SHEET)
print("paper      ", hp, "(unchanged)" if hp[:8] == "424d00b2" else "")
print("SHEET-TEXT ", hs, "(unchanged)" if hs[:8] == "09812a38" else "")
print("pdf        ", sha(PAPER + ".pdf"))
shutil.copy(PAPER + ".tex", f"versions/paper_{hp[:8]}.tex")
shutil.copy(SHEET, f"versions/SHEET-TEXT_{hs[:8]}.md")

# ---------------------------------------------------------------- 2. fixes and other differences
ns = {}
exec(compile(rd("p_credit.py").split("if __name__")[0], "p_credit", "exec"), ns)


def expected(text, live, fixes):
    for lab, kind, place, why, a, b in fixes:
        n_new, n_old = live.count(b), live.count(a) - live.count(b) * b.count(a)
        print(f"  {lab:9} {kind:12} new wording {n_new}x, old wording left {n_old}x   {place}")
        if n_new:
            text = text.replace(a, b)
    return text


def words(a, b, name):
    print(f"\n== {name}: differences from the expected text (- expected, + live)")
    A, B = (re.findall(r"\s+|[^\s]+", x) for x in (a, b))
    k = 0
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if op != "equal":
            k += 1
            line = "".join(B[:j1]).count("\n") + 1
            print(f"  [{k}] line {line}: ...{''.join(A[max(0, i1 - 16):i1])[-90:]!r}")
            print("     - " + "".join(A[i1:i2]).strip())
            print("     + " + "".join(B[j1:j2]).strip())
    print(f"  {k} differences")


def lines(a, b):
    """pairs of differing lines, to keep the word comparison fast"""
    A, B = a.split("\n"), b.split("\n")
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if op != "equal":
            yield "\n".join(A[i1:i2]), "\n".join(B[j1:j2]), j1 + 1


print("\nfixes in the live files")
P = expected(old, new, ns["PAPER"])
S = expected(olds, news, ns["SHEET"])
print(f"  sentence on the common model: {new.count(MODEL)}x in the paper, {news.count(MODEL)}x in SHEET-TEXT.md")
for name, a, b in (("paper", P, new), ("SHEET-TEXT.md", S, news)):
    print(f"\n#### {name}: lines that differ from old version + fixes")
    for x, y, n in lines(a, b):
        print(f"\n-- live line {n}")
        words(x, y, name)


def parts(t):
    cut = [m.start() for m in re.finditer(r"^\\(?:sub)?section\*?\{|^\\begin\{thebibliography\}|^\\begin\{abstract\}", t, re.M)]
    cut = [0] + cut + [len(t)]
    return [(t[a:b].split("\n")[0][:60] if a else "preamble", t[a:b]) for a, b in zip(cut, cut[1:])]


A, B = parts(old), parts(new)
print("\nsame sections:", [a[0] for a in A] == [b[0] for b in B], "| parts that differ from 424d00b2:",
      [b[0] for a, b in zip(A, B) if a[1] != b[1]])
ENV = r"\\begin\{(theorem|corollary|proposition|lemma|remark|definition|equation|align\*?|gather|proof)\}.*?\\end\{\1\}"
ea, eb = ([m.group(0) for m in re.finditer(ENV, t, re.S)] for t in (old, new))
print(f"theorem, proof and formula environments: {len(ea)} / {len(eb)}, identical: {ea == eb}")

# ---------------------------------------------------------------- 3. compilation


def compile_(tex, d):
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    open(d + "/pp.tex", "w", encoding="utf-8").write(tex)
    for _ in range(3):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "pp.tex"], cwd=d, capture_output=True)
    log = open(d + "/pp.log", encoding="latin-1").read()
    pages = re.search(r"Output written on pp\.pdf \((\d+) pages", log.replace("\n", ""))
    warn = re.findall(r"^(?:!.*|.*Warning.*|Overfull.*)$", log, re.M)
    aux = open(d + "/pp.aux", encoding="utf-8", errors="replace").read()
    lab = {m.group(1): m.group(2) for m in re.finditer(r"\\newlabel\{([^}]*)\}\{\{((?:[^{}]|\{[^{}]*\})*)\}\{\d+\}", aux)}
    print(f"compiled: exit code {r.returncode}, {pages.group(1) if pages else '?'} pages, {len(warn)} warnings", warn[:5])
    return lab, int(pages.group(1)) if pages else None


print()
la, _ = compile_(old, "/tmp/final_old")
lb, npages = compile_(new, "/tmp/final_new")
print(f"labels: {len(la)} / {len(lb)}; missing {sorted(la.keys() - lb.keys())}, new {sorted(lb.keys() - la.keys())}, "
      f"other number {[(k, la[k], lb[k]) for k in la if k in lb and la[k] != lb[k]]}")
print("quoted by the amplitude paper: thm:infinite =", lb.get("thm:infinite"), ", prop:good =", lb.get("prop:good"))
txt = lambda f: re.sub(r"\s+", " ", subprocess.run(["pdftotext", "-layout", f, "-"], capture_output=True, text=True).stdout)
print("text of the PDF in papers/ = text of the compiled PDF:", txt(PAPER + ".pdf") == txt("/tmp/final_new/pp.pdf"))
cited = {k.strip() for m in re.finditer(r"\\cite(?:\[[^\]]*\])?\{([^}]*)\}", new) for k in m.group(1).split(",")}
items = re.findall(r"\\bibitem\[[^\]]*\]\{([^}]*)\}", new)
print(f"bibliography: {len(items)} items, not cited {sorted(set(items) - cited)}, undefined {sorted(cited - set(items))}")
print("comments left in the source:", [l for l in new.split("\n") if re.match(r"\s*%", l)][:10])
print("page numbers in SHEET-TEXT.md:", re.findall(r"\(?\b\d+ pages", news), "| compiled:", npages)

# ---------------------------------------------------------------- 4. companion papers
print()
bib = dict(re.findall(r"\\bibitem\[CP\d\]\{(CP\d)\} \\emph\{(.*?)\}, curated", new))
title = re.sub(r"\s+", " ", re.search(r"\\title(?:\[[^\]]*\])?\{(.*?)\}\s*\n\s*\n|\\title(?:\[[^\]]*\])?\{(.*?)\}\n", new, re.S).group(0))
print("title of this paper:", title[:200])
for f in sorted(os.listdir(ROOT + "papers")):
    if f.startswith("p218-almost") and f.endswith(".tex"):
        t = rd(ROOT + "papers/" + f)
        ti = re.search(r"\\title(?:\[[^\]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}", t).group(1)
        ti = re.sub(r"\s+", " ", ti.replace("\\\\", " ")).strip()
        hit = [k for k, v in bib.items() if re.sub(r"\s+", " ", v) == ti]
        thm = re.findall(r"\\newcommand\{\\CompThm\}\{(.*?)\}", t)
        me = re.findall(r"\\bibitem\[CP\d\]\{CP\d\} \\emph\{(Non-resonance.*?)\}, curated", t)
        print(f"{f} {sha(ROOT + 'papers/' + f)[:8]}\n   title in our bibliography: {hit or 'NOT NAMED'}; quotes {thm or 'no theorem number'}; our title there: {me}")
