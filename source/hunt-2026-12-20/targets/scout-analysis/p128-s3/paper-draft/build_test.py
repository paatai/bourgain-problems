"""Puts section-sufficient.tex into a temporary copy of the paper and compiles it there (nothing in papers/ is changed)."""
import subprocess,re,os
root='/agent/repos/bourgain-problems/'
s=open(root+'papers/p128-null-sets-uniqueness-harmonic-functions.tex',encoding='utf-8').read()
sec=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'section-sufficient.tex'),encoding='utf-8').read()
key='\\section{A correction to the literature}\\label{sec:corr}'
assert s.count(key)==1
s=s.replace(key,sec+'\n'+key)
old='\\item[(a)] If $E\\in S_3$, then there is $c>0$ such that $D_E(x,y)\\ge c$ for all $x,y\\in E_*$ with $x\\ne y$.'
assert s.count(old)==1
s=s.replace(old,'\\item[(a)] $E\\in S_3$ if and only if there is $c>0$ such that $D_E(x,y)\\ge c$ for all $x,y\\in E_*$ with $x\\ne y$.')
open('/tmp/p128test.tex','w',encoding='utf-8').write(s)
for _ in range(3):
    r=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','p128test.tex'],cwd='/tmp',capture_output=True,text=True,errors='replace')
print('exit',r.returncode)
for l in r.stdout.splitlines():
    if re.search(r'undefined|multiply|Overfull|^!|Output written',l): print(l)
L=s.splitlines()
for m in re.finditer(r'Overfull.*lines (\d+)--(\d+)',r.stdout):
    print(m.group(1),L[int(m.group(1))-1][:160])
