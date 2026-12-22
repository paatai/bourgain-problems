"""Applies the lists of changes in CHANGES-PAPER-2.md and SHEET-TEXT-4.md and compares the results.

1. CHANGES-PAPER-2.md, part A, applied to version 4 of the paper must give the file in papers/.
2. Every old text of SHEET-TEXT-4.md must occur exactly once in the sheet (or in the YAML file named in the item).
   After the sheet has been changed, the new texts must occur instead.
Nothing is written.
"""
import hashlib
import re
from pathlib import Path

T = Path(__file__).resolve().parents[1]
ROOT = T.parents[3]
PAPER = ROOT / 'papers/p032-uniformly-convergent-taylor-series-dual.tex'
SHEET = ROOT / 'problems/p032-grothendieck-property-u/problem.tex'
BLOCK = re.compile(r'^Old:\n\n```\w+\n(.*?)\n```\n\nNew:\n\n```\w+\n(.*?)\n```$', re.S | re.M)

s = (T / 'paper-versions/p032-version-final.tex').read_text(encoding='utf-8')
pairs = BLOCK.findall((T / 'CHANGES-PAPER-2.md').read_text(encoding='utf-8'))
for old, new in pairs:
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)
print(len(pairs), 'changes applied to version 4; result equals the file in papers/:', s == PAPER.read_text(encoding='utf-8'))
print('sha256 of the result', hashlib.sha256(s.encode()).hexdigest())

items = re.split(r'^## (?=\d)', (T / 'SHEET-TEXT-4.md').read_text(encoding='utf-8'), flags=re.M)[1:]
for it in items:
    old, new = BLOCK.findall(it)[0]
    f = ROOT / 'problems.yaml' if '`problems.yaml`' in it else ROOT / 'project_status.yaml' if '`project_status.yaml`' in it else SHEET
    t = f.read_text(encoding='utf-8')
    print('sheet item', it.split('.')[0], f.name, 'old:', t.count(old), 'new:', t.count(new))
