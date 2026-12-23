"""Puts intro-theorem.tex and section-cantor-U.tex into a temporary copy of the paper and compiles it there (nothing in papers/ is changed)."""
import subprocess,re,os
root='/agent/repos/bourgain-problems/'
here=os.path.dirname(os.path.abspath(__file__))
rd=lambda p:open(p,encoding='utf-8').read()
s=rd(root+'papers/p128-null-sets-uniqueness-harmonic-functions.tex')
def before(key,txt):
    global s
    assert s.count(key)==1,(s.count(key),key)
    s=s.replace(key,txt+'\n'+key)
before('The last theorem is about $S_3$. For a null set $E$ and $x,y\\in E_*$ let',rd(here+'/intro-theorem.tex'))
before('\\section{A necessary condition for \\texorpdfstring{$S_3$}{S3}}\\label{sec:necessary}',rd(here+'/section-cantor-U.tex'))
open('/tmp/p128u.tex','w',encoding='utf-8').write(s)
for _ in range(3):
    r=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','p128u.tex'],cwd='/tmp',capture_output=True,text=True,errors='replace')
print('exit',r.returncode)
L=s.splitlines()
for l in r.stdout.splitlines():
    if re.search(r'undefined|multiply|^!|^l\.\d|Output written',l): print(l)
for m in re.finditer(r'Overfull.*?\(([\d.]+)pt too wide\).*?lines (\d+)--(\d+)',r.stdout):
    print('overfull',m.group(1),m.group(2),L[int(m.group(2))-1][:140])
