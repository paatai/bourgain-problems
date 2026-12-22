# AI-generated.  Audited paper + PAPER-CORRECTIONS.md = final paper.
# Applies all pairs "old / new" of PAPER-CORRECTIONS.md to the audited copy
# audit/paper/paper_v1.tex, writes the result to OUT.tex and compares it with
# the tex file in papers/.
# Usage: python3 apply_paper_corrections.py OUT.tex
import hashlib
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent.parent
root = here.parents[3]
audited = (here / "audit/paper/paper_v1.tex").read_text(encoding="utf-8")
final = (root / "papers/p257-total-curvature-nodal-lines-linear-bound.tex").read_text(encoding="utf-8")
notes = (here / "PAPER-CORRECTIONS.md").read_text(encoding="utf-8")

pairs = re.findall(r"\nold\n\n```latex\n(.*?)\n```\n\nnew\n\n```latex\n(.*?)\n```", notes, re.S)
text = audited
for old, new in pairs:
    assert text.count(old) == 1, (text.count(old), old[:80])
    text = text.replace(old, new)
Path(sys.argv[1]).write_text(text, encoding="utf-8")


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


print(len(pairs), "pairs applied")
print("audited", sha(audited))
print("result ", sha(text))
print("papers/", sha(final), "same" if final == text else "DIFFERENT")
