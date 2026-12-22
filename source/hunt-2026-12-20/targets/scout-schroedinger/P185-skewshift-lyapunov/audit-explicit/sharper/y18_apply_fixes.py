# Reads the fixes (blocks Old:/New: of Section 8.7 "Still to do") from the report, applies them to a copy of version 2 in /tmp and compiles it.
# Checks that every old text occurs exactly once in version 2.   usage: y18_apply_fixes.py REPORT
import re, sys, os, subprocess, hashlib
rep = open(sys.argv[1]).read(); part = rep.split('**Still to do in version 2')[1].split('**Done in version 2')[0]
src = 'paper_e64c/p185-lyapunov-exponent-skew-shift-bulk.tex'; t = open(src).read(); print('source sha256', hashlib.sha256(t.encode()).hexdigest()[:16])
blocks = re.findall(r'```latex\n(.*?)\n```', part, re.S); assert len(blocks) % 2 == 0
for old, new in zip(blocks[::2], blocks[1::2]):
    n = t.count(old); print('occurrences of the old text: %d | %s ...' % (n, old[:60].replace('\n', ' '))); assert n == 1; t = t.replace(old, new)
d = '/tmp/rot/test'; os.makedirs(d, exist_ok=True); open(d + '/p.tex', 'w').write(t)
for _ in range(3): r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'p.tex'], cwd=d, capture_output=True, text=True)
log = open(d + '/p.log', errors='replace').read(); print('exit code', r.returncode, '|', re.findall(r'Output written on.*?\)', log, re.S)[-1].replace('\n', ' '))
print('errors:', len(re.findall(r'^!', log, re.M)), '| undefined references:', len(re.findall(r'undefined', log)), '| overfull boxes:', re.findall(r'Overfull \\hbox \(([\d.]+)pt', log))
