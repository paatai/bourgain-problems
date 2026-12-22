# Why two lines of the first run of b5_formula.py failed: the hand picked points (certified by b4 for q=3 only) are exceptional for q=4.
import itertools
from b5lib import chain
def inV(v,J):
    m=[0]*(J+2)
    for r in range(1,J+1):
        b=J+1+3*(r-1); m[r]=-v[b]
        if v[b+1]!=-m[r] or v[b+2]!=2*m[r]: return False
    return all(v[j]==m[j]-m[j+1] for j in range(J+1))
def exceptional(q,D,st,sym):
    f=chain(D,st); J=len(st); n=len(f); val=f+([-x for x in f] if sym else [])
    L=[(sum(val[i] for i in c),sum(val[i]**2 for i in c),c) for c in itertools.combinations_with_replacement(range(len(val)),q+1)]
    by={}
    out=[]
    for c in itertools.combinations_with_replacement(range(len(val)),q):
        rs=sum(val[i] for i in c); rq=sum(val[i]**2 for i in c)
        for ls,lq,lc in L:
            x=ls-rs
            if x*x!=lq-rq: continue
            ok = x in val
            if ok:
                k=val.index(x); vp=[0]*n; vm=[0]*n
                for i in lc: (vp if i<n else vm)[i%n]+=1
                for i in c+(k,): (vp if i<n else vm)[i%n]-=1
                ok=inV(vp,J) and inV(vm,J)
            if not ok:
                l=sorted(val[i] for i in lc); r=sorted([val[i] for i in c]+[x])
                for y in list(l):
                    if y in r: l.remove(y); r.remove(y)
                out.append((len(l),tuple(l),tuple(r)))
    return sorted(set(out))
for q,D,st,sym in [(3,49,[(5,9),(8,11)],False),(4,49,[(5,9),(8,11)],False),(3,64,[(10,7)],True),(4,64,[(10,7)],True),(4,64,[(7,11),(10,12)],False)]:
    e=exceptional(q,D,st,sym)
    print(f"q={q} D={D} (s,t)={st} {'L u -L' if sym else 'L'}: {len(e)} exceptional relations (common entries removed)", e[:3])
