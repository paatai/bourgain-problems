# usage: python3 cmp_final.py old.tex new.tex ; prints every changed line of the tex file with a word diff ([-old-] {+new+}), the section it belongs to,
# and says for each replacement text of fixes_e64c.py whether OLD is gone and NEW is there word by word
import sys, difflib, re, hashlib
import fixes_e64c as fx
O=open(sys.argv[1],encoding='utf8').read(); N=open(sys.argv[2],encoding='utf8').read()
print('old',hashlib.sha256(O.encode()).hexdigest()); print('new',hashlib.sha256(N.encode()).hexdigest())
print('\n== replacement texts')
for n,st,why,o,w in fx.F: print('%-4s OLD gone: %-5s NEW verbatim: %-5s (%s)'%(n,o not in N or o in w,w in N,st))
def sect(L):
    r=[]; c='preamble/abstract'
    for x in L:
        m=re.search(r'\\(?:sub)?section\*?\{(.*)',x) or re.search(r'\\begin\{thebibliography\}',x)
        if m: c=(m.group(1)[:60] if m.lastindex else 'Bibliography')
        r.append(c)
    return r
tok=lambda s: re.findall(r'\\[A-Za-z]+|[A-Za-z0-9.]+|\s+|.',s)
def wd(a,b):
    a,b=tok(a),tok(b); out=''
    for t,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if t=='equal':
            s=''.join(a[i:j]); out+=s if len(s)<260 else s[:120]+' <...> '+s[-120:]
        else:
            if j>i: out+='[-'+''.join(a[i:j])+'-]'
            if l>k: out+='{+'+''.join(b[k:l])+'+}'
    return out
o,n=O.split('\n'),N.split('\n'); so,sn=sect(o),sect(n); cnt=0
print('\n== changed lines')
for t,i,j,k,l in difflib.SequenceMatcher(None,o,n,autojunk=False).get_opcodes():
    if t=='equal': continue
    cnt+=1; m=max(j-i,l-k)
    print('\n--- block %d: old l. %d-%d, new l. %d-%d [%s]'%(cnt,i+1,j,k+1,l,(sn[k] if l>k else so[i])))
    if j-i==l-k:
        for a,b in zip(o[i:j],n[k:l]): print(wd(a,b))
    else: print(wd('\n'.join(o[i:j]),'\n'.join(n[k:l])))
print('\n%d changed blocks; lines old %d, new %d'%(cnt,len(o),len(n)))
lab=lambda s: re.findall(r'\\label\{([^}]*)\}',s); lo,ln=lab(O),lab(N); print('labels in the same order:',lo==ln,'; removed',[x for x in lo if x not in ln],'; new',[x for x in ln if x not in lo])
cit=lambda s: sorted(set(y for x in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]*)\}',s) for y in x.split(','))); bib=lambda s: re.findall(r'\\bibitem\[[^\]]*\]\{([^}]*)\}',s)
print('cited but no entry:',[c for c in cit(N) if c not in bib(N)],'; entry but not cited:',[c for c in bib(N) if c not in cit(N)]); print('new entries:',[c for c in bib(N) if c not in bib(O)])
print('environments balanced:',all(N.count(r'\begin{%s}'%e)==N.count(r'\end{%s}'%e) for e in set(re.findall(r'\\begin\{([^}]*)\}',N))),'; $ count even:',N.replace(r'\$','').count('$')%2==0)
