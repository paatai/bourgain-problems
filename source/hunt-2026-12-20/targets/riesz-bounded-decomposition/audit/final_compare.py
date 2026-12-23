"""P168, final comparison (AUDIT.md, Section 15).

1. Rebuild the paper from the frozen version p168_paper_v1.tex and the text blocks of AUDIT.md, 13.3 (R1-R7) and Section 15 (R8), and compare with papers/.
2. Compile the .tex files of the paper and of the sheet in a temporary folder and compare the PDFs byte by byte.
3. Compare three sections of the sheet with the LaTeX blocks of SHEET-TEXT.md, and look for the texts of 13.7.
4. Take S5 back in the sheet and in SHEET-TEXT.md and compare with the versions that were checked before (sums in Section 15).
Nothing in the repository is changed.
"""
import hashlib
import os
import re
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(TARGET, *[".."] * 4))
PAPER = os.path.join(REPO, "papers", "p168-bounded-riesz-decompositions")
SHEET = os.path.join(REPO, "problems", "p168-which-spaces-x-w-d-x-bmo-admit-f-r-j-y-j-y-j-l-x", "problem.tex")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def sha(data):
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode()).hexdigest()


def once(text, old, new):
    assert text.count(old) == 1, old[:60]
    return text.replace(old, new)


# 1. The .tex file
audit = read(os.path.join(TARGET, "AUDIT.md"))
section = audit[audit.index("### 13.3 Required changes"):audit.index("### 13.4 Optional")]
tex = read(os.path.join(HERE, "p168_paper_v1.tex"))
for part in re.split(r"\n(?=\*\*R\d\.)", section)[1:]:
    name = part[2:4]
    blocks = re.findall(r"```text\n(.*?)\n```", part, flags=re.S)
    if name == "R7":
        anchor = r"and in Section~\ref{sec:strong} the exponent $\rho<p$ and the common proof for all cases."
        tex = once(tex, anchor, anchor + " " + blocks[0])
        continue
    tex = once(tex, blocks[0], blocks[1])
    if name == "R3":
        anchor = r"\bibitem[VS06]{VS06}"
        tex = once(tex, anchor, blocks[2] + "\n\n" + anchor)
s5_old, s5_new, *r8 = re.findall(r"```text\n(.*?)\n```", audit[audit.index("\n## 15. "):], flags=re.S)
print("tex: v1 + R1..R7    ", sha(tex))
for old, new in zip(r8[::2], r8[1::2]):
    tex = once(tex, old, new)
final = read(PAPER + ".tex")
print("tex: v1 + R1..R8    ", sha(tex), "IDENTICAL" if tex == final else "DIFFERENT")
print("tex: papers/        ", sha(final))

# 2. The .pdf files
def strip(data):
    data = re.sub(rb"/(CreationDate|ModDate) \(D:\d{14}[^)]*\)", b"", data)
    return re.sub(rb"/ID \[<[0-9A-F]{32}> <[0-9A-F]{32}>\]", b"", data)


for name, stem in (("papers/ ", PAPER), ("problem ", SHEET[:-4])):
    with open(stem + ".pdf", "rb") as f:
        pdf = f.read()
    with tempfile.TemporaryDirectory() as tmp:
        with open(os.path.join(tmp, "p.tex"), "w", encoding="utf-8") as f:
            f.write(read(stem + ".tex"))
        for _ in range(3):
            subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "p.tex"], cwd=tmp, check=True, stdout=subprocess.DEVNULL)
        with open(os.path.join(tmp, "p.pdf"), "rb") as f:
            mine = f.read()
        log = open(os.path.join(tmp, "p.log"), encoding="latin-1").read()
    pages = re.search(r"Output written on p\.pdf \((\d+) pages", log).group(1)
    print("pdf:", name, "      ", sha(pdf))
    print("pdf:", name, "without dates and ID:", "IDENTICAL" if strip(pdf) == strip(mine) else "DIFFERENT",
          "(%d bytes, %s pages, %d LaTeX warnings)" % (len(pdf), pages, log.count("LaTeX Warning")))

# 3. The sheet and SHEET-TEXT.md
text = read(os.path.join(TARGET, "SHEET-TEXT.md"))
sheet = read(SHEET)
print("SHEET-TEXT.md       ", sha(text))
print("problem.tex         ", sha(sheet))
progress, evidence, remains = re.findall(r"```latex\n(.*?)\n```", text, flags=re.S)
marks = {
    "Evidence": ("\\paragraph{Evidence}", "\\paragraph{What remains}", evidence, 0),
    "What remains": ("\\paragraph{What remains}", "\\section{Our progress}", remains, 0),
    "Our progress": ("\\section{Our progress}", "\\bigskip\\noindent\\footnotesize Prepared", progress, len("\\section{Our progress}")),
}
for name, (start, end, block, skip) in marks.items():
    piece = sheet[sheet.index(start) + skip:sheet.index(end)]
    print("sheet, %-13s" % name, "= SHEET-TEXT.md" if piece.strip() == block.strip() else "DIFFERENT")
for new in (
    "(the F scale, the torus, and the missing strong form of B^{1/p}_{p,1} for p > d and for p = 1 passed the audit only)",
    "The F scale, the rearrangement-invariant spaces, the torus, and the missing strong property of B^{1/p}_{p,1} for p > d and for p = 1 passed the audit only.",
    "(22 pages, 2026,",
):
    print("SHEET-TEXT.md has", text.count(new), "x", new[:70])
print("SHEET-TEXT.md: '21 pages' occurs", text.count("21 pages"), "times")

# 4. S5
print("SHEET-TEXT.md without S5:", sha(once(text, s5_new, s5_old)))
print("problem.tex without S5:  ", sha(once(sheet, s5_new, s5_old)))
