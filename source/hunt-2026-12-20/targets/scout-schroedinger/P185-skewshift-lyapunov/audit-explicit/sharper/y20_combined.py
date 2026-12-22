# Are the fixes of the other reader (audit-paper-bulk/fixes_e64c.md) and mine compatible?  Applies all of his OLD/NEW pairs except R7, then my text for line 806 and F9,
# to a copy of version 2 in /tmp, and compiles it.   usage: y20_combined.py REPORT
import re, sys, os, subprocess, hashlib
fx = open('../../audit-paper-bulk/fixes_e64c.md').read(); print('fixes_e64c.md sha256', hashlib.sha256(fx.encode()).hexdigest()[:16])
t = open('paper_e64c/p185-lyapunov-exponent-skew-shift-bulk.tex').read(); lines = t.split('\n'); l806 = lines[805]; assert l806.startswith('Some of the deviations of')
rep = open(sys.argv[1]).read(); mine = re.findall(r'```latex\n(.*?)\n```', rep.split('### 8.8')[1].split('\n## 9.')[0], re.S); assert len(mine) == 1
for head, body in re.findall(r'\*\*(\w+) \(l\. \d+\)(.*?)(?=\n\*\*\w+ \(l\. \d+\)|\Z)', fx, re.S):
    b = re.findall(r'```latex\n(.*?)\n```', body, re.S); assert len(b) == 2, (head, len(b))
    if head == 'R7': print('R7: not applied (replaced by my text)'); continue
    n = t.count(b[0]); print('%s: old text found %d time(s)' % (head, n)); assert n == 1; t = t.replace(b[0], b[1])
assert t.count(l806) == 1; t = t.replace(l806, mine[0]); a, b = '$1/2$ & 1.722 & 217.08', '$1/2$ & 1.721 & 217.08'; assert t.count(a) == 1; t = t.replace(a, b); print('line 806 and F9: applied')
d = '/tmp/rot/test2'; os.makedirs(d, exist_ok=True); open(d + '/p.tex', 'w').write(t)
for _ in range(3): r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'p.tex'], cwd=d, capture_output=True, text=True)
log = open(d + '/p.log', errors='replace').read(); print('exit code', r.returncode, '|', re.findall(r'Output written on.*?\)', log, re.S)[-1].replace('\n', ' '))
print('errors:', len(re.findall(r'^!', log, re.M)), '| undefined references:', len(re.findall(r'undefined', log)), '| overfull boxes:', re.findall(r'Overfull \\hbox \(([\d.]+)pt', log))
