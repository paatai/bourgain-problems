# AI-generated.  Compares the mathematics of two versions of the paper: theorems, propositions,
# lemmas, proofs, displays, abstract, bibliography; prints the numbers of the changed source lines.
# Usage: python3 compare_versions.py OLD.tex NEW.tex
import hashlib
import re
import sys
from pathlib import Path

old, new = (Path(p).read_text(encoding="utf-8") for p in sys.argv[1:3])


def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()[:16]


def envs(text, names):
    pat = r"\\begin\{(%s)\}.*?\\end\{\1\}" % "|".join(names)
    return [m.group(0) for m in re.finditer(pat, text, re.S)]


thm = ["theorem", "proposition", "lemma"]
for label, names in (
    ("theorems, propositions, lemmas", thm),
    ("proofs (environment)", ["proof"]),
    ("numbered displays", ["equation", "equation*", "align", "align*", "aligned"]),
    ("bibliography", ["thebibliography"]),
    ("abstract", ["abstract"]),
):
    a, b = envs(old, names), envs(new, names)
    print(f"{label:34s} {len(a):3d} {len(b):3d}  {'identical' if a == b else 'DIFFERENT'}  {sha(''.join(b))}")
a, b = re.findall(r"\\\[.*?\\\]", old, re.S), re.findall(r"\\\[.*?\\\]", new, re.S)
print(f"{'displays without number':34s} {len(a):3d} {len(b):3d}  {'identical' if a == b else 'DIFFERENT'}  {sha(''.join(b))}")

la, lb = old.split("\n"), new.split("\n")
assert len(la) == len(lb), (len(la), len(lb))
print("changed source lines:", [i + 1 for i, (x, y) in enumerate(zip(la, lb)) if x != y])
