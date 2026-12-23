# (C1) and (C2) of version B by exact enumeration at random integer points, q=2,3,4
import itertools, random, sys
import numpy as np
from math import comb
def point(J,rng,B):
    M=[rng.randint(1,B)]; f={('M',0):M[0]}
    for r in range(1,J+1):
        a=rng.randint(-B,B); b=rng.randint(-B,B)
        m=M[-1]+(a-b)**2; M.append(m)
        f[('M',r)]=m; f[('a',r)]=m-b*b; f[('b',r)]=m-a*a; f[('g',r)]=m-(a*a-a*b+b*b)
    return f
def inV(c,J):
    # c: dict label->int ; membership in V: s_0=0 and hats=0
    s=[sum(c.get(('M',j),0) for j in range(r,J+1)) for r in range(J+1)]
    if s[0]!=0: return False
    return all(c.get(('a',r),0)+s[r]==0 and c.get(('b',r),0)+s[r]==0 and c.get(('g',r),0)-2*s[r]==0 for r in range(1,J+1))
def run(q,J,nu,rng,B):
    f=point(J,rng,B); labs=list(f)
    modes=[(l,1) for l in labs]+([(l,-1) for l in labs] if nu==2 else [])
    val=np.array([s*f[l] for l,s in modes],dtype=object)
    if len(set(int(x) for x in val))<len(val) or 0 in [int(x) for x in val]: return None
    mx=max(abs(int(x)) for x in val); assert (2*q+2)*mx**2*(2*q+2)<2**62
    v=np.array([int(x) for x in val],dtype=np.int64)
    n=len(v)
    L=np.array(list(itertools.combinations_with_replacement(range(n),q+1)))
    R=np.array(list(itertools.combinations_with_replacement(range(n),q)))
    SL=v[L].sum(1); QL=(v[L]**2).sum(1); SR=v[R].sum(1); QR=(v[R]**2).sum(1)
    S=set(int(x) for x in v); idx={int(x):i for i,x in enumerate(v)}
    found=0; nontriv=0
    for j in range(len(R)):
        x=SL-SR[j]; good=np.nonzero(x*x==QL-QR[j])[0]
        for i in good:
            y=int(x[i]); found+=1
            if y not in S: return ('C1 fails',q,J,nu,f,[modes[t] for t in L[i]],[modes[t] for t in R[j]],y)
            vp={};vm={}
            for t,sg in [(t,1) for t in L[i]]+[(t,-1) for t in R[j]]+[(idx[y],-1)]:
                l,s=modes[t]; d=vp if s==1 else vm; d[l]=d.get(l,0)+sg
            if not (inV(vp,J) and inV(vm,J)): return ('C2 fails',q,J,nu,f,L[i],R[j],y)
            if any(vp.values()) or any(vm.values()): nontriv+=1
    return ('ok',q,J,nu,'relations',found,'non-trivial',nontriv)
rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1)
for q,J,nu,B,rep in ((2,1,1,60,6),(2,1,2,60,6),(2,2,1,60,6),(2,2,2,200,3),(2,3,1,200,3),(2,3,2,200,1),(3,1,1,60,6),(3,1,2,200,4),(3,2,1,200,3),(4,1,1,200,4),(4,1,2,200,1),(4,2,1,300,1)):
    res=[run(q,J,nu,rng,B) for _ in range(rep)]
    print(q,J,nu,[r[0] if r else 'collision' for r in res],[(r[5],r[7]) for r in res if r and r[0]=='ok'][:2],flush=True)
