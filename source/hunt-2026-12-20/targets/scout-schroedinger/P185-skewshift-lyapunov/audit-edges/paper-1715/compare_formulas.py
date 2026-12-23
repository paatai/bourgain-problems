"""Compare all formulas of the paper with those of the audited text (order-independent, after normalisation)."""
import re,sys,difflib
def norm(t):
    t=re.sub(r'\\label\{[^}]*\}|\\tag\{[^}]*\}|\\qedhere|\\qquad|\\quad|\\,|\\;|\\!|\\ |~|&|\\\\|\\square|\\nonumber',' ',t)
    for a,b in [(r'\\eps\b',r'\\varepsilon'),(r'\\vphi\b',r'\\varphi'),(r'\\cL\b',r'\\mathcal L'),(r'\\cP\b',r'\\mathcal P'),(r'\\cB\b',r'\\mathcal B'),(r'\\cK\b','K'),(r'\\cN\b',r'\\mathcal N'),(r'\\cG\b',r'\\mathcal G'),
                (r'\\R\b',r'\\mathbb R'),(r'\\Z\b',r'\\mathbb Z'),(r'\\C\b',r'\\mathbb C'),(r'\\T\b',r'\\mathbb T'),(r'\\supp\b',r'\\operatorname{supp}'),(r'\\dist\b',r'\\operatorname{dist}'),(r'\\arcosh\b',r'\\operatorname{arcosh}'),
                (r'\\[bB]ig[glr]?[glr]?\b',''),(r'\\left\b|\\right\b',''),(r'\\text\{[^}]*\}',''),(r'\\textup\{[^}]*\}',''),(r'\\mathcal K_i','M_i'),(r'\\mathcal K','M'),(r'\\in M_i','\\\\in M_i'),
                (r'\\tfrac|\\dfrac',r'\\frac'),(r'\\notag',''),(r'\\begin\{(pmatrix|smallmatrix)\}|\\end\{(pmatrix|smallmatrix)\}',''),(r'\\ldots|\\dots|\\cdots','...'),(r'\\lvert|\\rvert','|'),(r'\\geq','\\\\ge'),(r'\\leq','\\\\le')]:
        t=re.sub(a,b,t)
    t=re.sub(r'\s+','',t); t=re.sub(r'\{(\w)\}',r'\1',t); t=t.strip('.,;:')
    return t
def formulas(s,md):
    out=[]
    if md: pat=r'\\\[(.*?)\\\]|\\\((.*?)\\\)'
    else:
        s=re.sub(r'(?<!\\)%.*','',s)
        pat=r'\\\[(.*?)\\\]|\\begin\{(?:equation|align\*?|gather\*?|multline\*?)\}(.*?)\\end\{(?:equation|align\*?|gather\*?|multline\*?)\}|(?<!\\)\$(.*?)(?<!\\)\$'
    for m in re.finditer(pat,s,re.S):
        t=next(g for g in m.groups() if g is not None); out.append((norm(t),re.sub(r'\s+',' ',t).strip(),s[:m.start()].count('\n')+1))
    return out
A=open('../CONSTRUCTOR-2-edges_frozen_1600.md').read(); B=open('paper_frozen_dc249a2b.tex').read()
A3=A[A.index('## 3. Notation'):A.index('## 9. Sanity')]; offA=A[:A.index('## 3. Notation')].count('\n')
B2=B[B.index('\\section{Preparations}'):B.index('\\section{Numerical illustration}')]; offB=B[:B.index('\\section{Preparations}')].count('\n')
fa=formulas(A3,True); fb=formulas(B2,False)
sa=set(x[0] for x in fa); sb=set(x[0] for x in fb)
allA=''.join(x[0]+'#' for x in fa); allB=''.join(x[0]+'#' for x in fb)
onlyA=[x for x in fa if x[0] not in sb and x[0] not in allB and len(x[0])>3]; onlyB=[x for x in fb if x[0] not in sa and x[0] not in allA and len(x[0])>3]
print('formulas in the text',len(fa),'in the paper',len(fb),'only in the text',len(onlyA),'only in the paper',len(onlyB))
used=set()
for n,t,l in onlyA:
    best=max(onlyB,key=lambda y:difflib.SequenceMatcher(None,n,y[0],autojunk=False).ratio(),default=None)
    r=difflib.SequenceMatcher(None,n,best[0],autojunk=False).ratio() if best else 0
    print('\nTEXT  line %d: %s'%(l+offA,t[:420]))
    if r>0.6: used.add(best[0]); print('PAPER line %d (%.2f): %s'%(best[2]+offB,r,best[1][:420]))
print('\n===== only in the paper, no counterpart above')
for n,t,l in onlyB:
    if n not in used: print('PAPER line %d: %s'%(l+offB,t[:300]))
