import re,difflib,sys
B='/agent/repos/bourgain-problems/source/hunt-2026-12-20/targets/bidisc-cotype/audit/'
old=open(B+'CONSTRUCTOR-frozen-1323.md',encoding='utf-8').read()
new=open(B+'paper-1520/p047-cotype-dual-bidisc-algebra.tex',encoding='utf-8').read()

def common(s):
    rep=[(r'\\mathbb\s*\{?T\}?',r'\\T'),(r'\\mathbb\s*\{?D\}?',r'\\D'),(r'\\mathbb\s*\{?C\}?',r'\\C'),(r'\\mathbb\s*\{?Z\}?',r'\\Z'),(r'\\mathbb\s*\{?R\}?',r'\\R'),
         (r'\\mathbf\s*\{?E\}?',r'\\E'),(r'\\mathbf\s*\{?P\}?',r'\\P'),(r'\\mathbf\s*\{?q\}?',r'\\bq'),
         (r'\\mathcal\s*\{?I\}?',r'\\cI'),(r'\\mathcal\s*\{?K\}?',r'\\cK'),(r'\\mathcal\s*\{?M\}?',r'\\cM'),(r'\\mathcal\s*\{?N\}?',r'\\cN'),
         (r'\\mathcal\s*\{?R\}?',r'\\cR'),(r'\\mathcal\s*\{?S\}?',r'\\cS'),(r'\\mathcal\s*\{?Z\}?',r'\\cZ'),(r'\\mathfrak\s*\{?k\}?',r'\\fk'),
         (r'\\varepsilon',r'\\eps'),(r'\\varphi',r'\\vphi'),(r'\\varrho',r'\\vrho'),(r'\\operatorname\{Re\}',r'\\Re'),(r'\\operatorname\{Im\}',r'\\Im'),
         (r'\\(Bigl|Bigr|bigl|bigr|Big|big|left|right|biggl|biggr)(?![a-zA-Z])',''),(r'\\[,;:!]',''),(r'\\ ',''),(r'~',''),(r'\\(quad|qquad)',''),(r'\\one','1'),(r'\\tfrac',r'\\frac'),(r'\\dfrac',r'\\frac'),
         (r'\\(text|textrm|mbox)\{([^{}]*)\}',r' \2 '),(r'\\label\{[^}]*\}',''),(r'\\tag\{?[0-9.]*\}?',''),(r'&',''),(r'\\\\(\[[^\]]*\])?',''),(r'\\nonumber',''),(r'\\qedhere',''),(r'\\limits','')]
    for a,b in rep: s=re.sub(a,b,s)
    return s

def formulas_md(s):
    out=[]
    for m in re.finditer(r'\$\$(.+?)\$\$|\$(.+?)\$',s,flags=re.S):
        out.append((m.group(1) or m.group(2), s.count('\n',0,m.start())+1))
    return out
def formulas_tex(s):
    i=s.index(r'\section{Introduction}'); j=s.index(r'\begin{thebibliography}')
    base=s.count('\n',0,i); s2=s[i:j]
    out=[]
    pat=r'\\\[(.+?)\\\]|\\begin\{(equation|align\*|gather\*?|align)\}(.+?)\\end\{\2\}|\$(.+?)\$'
    for m in re.finditer(pat,s2,flags=re.S):
        f=m.group(1) or m.group(3) or m.group(4)
        out.append((f, base+s2.count('\n',0,m.start())+1))
    return out
def clean(f):
    f=common(f); f=re.sub(r'\s+','',f)
    f=re.sub(r'\{([A-Za-z0-9])\}',r'\1',f)
    return f.strip('.,;')
O=[(clean(f),l) for f,l in formulas_md(old)]
N=[(clean(f),l) for f,l in formulas_tex(new)]
if __name__=='__main__':
    print(len(O),len(N))
    so=set(f for f,_ in O); sn=set(f for f,_ in N)
    print('only new',len([1 for f,_ in N if f not in so]),'only old',len([1 for f,_ in O if f not in sn]))
