# Comparison v05 -> v08: every changed word with context; state of R13-R18; references, citations, conditionals, placeholders.
import re, difflib, hashlib, sys
A=open('v05.tex').read(); B=open('v08.tex').read()
print('sha256 v05', hashlib.sha256(A.encode()).hexdigest()); print('sha256 v08', hashlib.sha256(B.encode()).hexdigest())
a=A.split('\n'); b=B.split('\n')
tok=lambda s: re.findall(r'\s+|\\[a-zA-Z]+|[A-Za-z0-9]+|.',s)
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
n=0
for t,i1,i2,j1,j2 in sm.get_opcodes():
    if t=='equal': continue
    n+=1
    x='\n'.join(a[i1:i2]); y='\n'.join(b[j1:j2])
    print(f'\n### block {n}: v05 l. {i1+1}-{i2}, v08 l. {j1+1}-{j2} ({t})')
    if t!='replace': print('  - ',x); print('  + ',y); continue
    u=tok(x); v=tok(y)
    s2=difflib.SequenceMatcher(None,u,v,autojunk=False)
    # join changes that are separated by at most 6 equal tokens
    ops=[]
    for op in s2.get_opcodes():
        if op[0]=='equal': continue
        if ops and op[1]-ops[-1][1]<=6: ops[-1][1]=op[2]; ops[-1][3]=op[4]
        else: ops.append([op[1],op[2],op[3],op[4]])
    for p1,p2,q1,q2 in ops:
        print('   ...',''.join(u[max(0,p1-14):p1]).replace('\n',' '),'[[-',''.join(u[p1:p2]),'-]] [[+',''.join(v[q1:q2]),'+]]',''.join(u[p2:p2+10]).replace('\n',' '))
print('\nnumber of blocks:',n)
chk=[
('R13','with a coefficient that is not small. So','not small in comparison with $\\vr_q^p$'),
('R14','were shown in the proof of Lemma~\\ref{lem:modes}(c). The support','because $|\\psi_{n_0}|\\le1$'),
('R15','','they have nothing to do with the functions $f$ and $g$'),
('R16','R_{q-1}<|x|_\\infty\\le R_q\\}$ (see','or outside $\\{x:|x|_\\infty\\le R_1\\}$ if $q=1$ (see'),
('R17','Both agents had worked on the case','but had proved Theorem~\\ref{thm:F} before'),
('R18a','','the factor $e^{-2\\nu R_{m+1}}$ compensates $e^{3\\nu\\ell_{m+1}}$'),
('R18b','','The numbers $R_m-3\\ell_m$ and $R_{m-1}+3\\ell_m$ increase with $m$'),
('placeholder','F-REFEREES','Checks of this text'),
]
for k,o,w in chk: print(f'{k:12s} old text left: {B.count(o) if o else "-"}   new text: {B.count(w)}')
labels=re.findall(r'\\label\{([^}]*)\}',B); refs=set(re.findall(r'\\(?:eq)?ref\{([^}]*)\}',B))
print('labels defined twice:', sorted({l for l in labels if labels.count(l)>1}),' references without label:', sorted(refs-set(labels)))
c=set(x.strip() for m in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]*)\}',B) for x in m.split(','))
bi=re.findall(r'\\bibitem\[[^\]]*\]\{([^}]*)\}',B)
print('citations without entry:', sorted(c-set(bi)),' entries without citation:', sorted(set(bi)-c),' number of entries:',len(bi))
print('TODO marks:', [m for m in re.findall(r'TODO|FIXME|XXX|\?\?|\\textbf\{\[[^\]]*\]',B)])
print('conditionals:', re.findall(r'\\(?:newif\\if\w+|[GHI](?:true|false))',B)[:12], ' if/fi:', len(re.findall(r'\\if[GHI](?![a-zA-Z])',B)), len(re.findall(r'\\fi(?![a-zA-Z])',B)))
