#!/usr/bin/env python3
# compare two versions of the paper: (1) numbered statements and proofs, (2) sections, (3) sentence-level diff of everything else
import re,sys,difflib
old,new=[open(f).read() for f in sys.argv[1:3]]
def envs(t):
    out=[]
    for m in re.finditer(r'\\begin\{(theorem|lemma|proposition|corollary|remark\*?|proof|equation|align|multline\*?)\}(.*?)\\end\{\1\}',t,re.S):
        lab=re.search(r'\\label\{([^}]*)\}',m.group(2)); out.append((m.group(1),lab.group(1) if lab else None,m.group(0)))
    return out
def key(e,i): return e[1] or '%s#%d'%(e[0],i)
for kind in ('theorem','lemma','proposition','corollary','remark','remark*','proof','equation'):
    a=[e for e in envs(old) if e[0]==kind]; b=[e for e in envs(new) if e[0]==kind]
    A={key(e,i):e[2] for i,e in enumerate(a)}; B={key(e,i):e[2] for i,e in enumerate(b)}
    print('%-11s old %d new %d; changed: %s; removed: %s; added: %s'%(kind,len(a),len(b),[k for k in A if k in B and A[k]!=B[k]],[k for k in A if k not in B],[k for k in B if k not in A]))
def secs(t):
    parts=re.split(r'(?m)^(?=\\(?:sub)?section)',t); d={}
    for p in parts:
        l=re.search(r'\\label\{(sec:[^}]*|subsec:[^}]*)\}',p.split('\n')[0]); d[l.group(1) if l else p.split('\n')[0][:60]]=p
    return d
A,B=secs(old),secs(new)
print('\nsections changed:',[k for k in A if k in B and A[k]!=B[k]],'removed:',[k for k in A if k not in B],'added:',[k for k in B if k not in A])
sent=lambda t:[s for s in re.split(r'(?<=[.:;?!])\s+|\n+',t) if s.strip()]
for k in B:
    if A.get(k)==B[k]: continue
    a,b=sent(A.get(k,'')),sent(B[k]); print('\n=====',k)
    for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if tag!='equal':
            for s in a[i1:i2]: print('  - '+s)
            for s in b[j1:j2]: print('  + '+s)
            print()
