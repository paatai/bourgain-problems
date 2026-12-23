# Counts, for every text in refs/, the words used in the literature check of CONSTRUCTOR.md, Section 8.4.
# usage: python3 litcheck.py > litcheck.out     (run inside scripts/; refs/ holds pdftotext output and is not committed)
import glob, os, re, unicodedata

PATTERNS = [
    ("cofinal", r"co-? ?final"),
    ("nested", r"\bnested\b"),
    ("LLR", r"Long,? .{0,40}Lubotzky,? .{0,12}Reid|Lubotzky,? .{0,12}Reid[^.]{0,30}Heegaard|\[LLR|\[LLuR|\[L-L-R\]"),
    ("tau", r"[Pp]roperty ?\(? ?(?:τ|tau)"),
    ("transcend", r"transcenden"),
]
here = os.path.dirname(os.path.abspath(__file__))
print("%-28s" % "text" + "".join("%11s" % n for n, _ in PATTERNS))
files = sorted(glob.glob(os.path.join(here, "..", "refs", "*.txt")))
for f in files:
    t = unicodedata.normalize("NFKC", open(f, encoding="utf8", errors="replace").read())
    t = re.sub(r"-\s*\n\s*", "-", t)
    t = re.sub(r"\s+", " ", t)
    print("%-28s" % os.path.basename(f)[:-4] + "".join("%11d" % len(re.findall(p, t)) for _, p in PATTERNS))
print(len(files), "texts")
