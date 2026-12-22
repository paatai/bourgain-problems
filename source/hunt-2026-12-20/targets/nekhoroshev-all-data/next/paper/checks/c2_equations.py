# Exact check of the equations (2.3): brute force evaluation of the definition (2.1) with Gaussian integers.
import random, itertools
from collections import defaultdict
from c1_exact_lib import chain, integer_modes, rnd_generic
random.seed(7)
def mul(x,y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def conj(x): return (x[0],-x[1])
def sc(c,x): return (c*x[0],c*x[1])
def ab2(x): return x[0]**2+x[1]**2
def brute(a):
    # R(a)_n for ALL integers n: sum over all ordered tuples, organised by (sum, sum of squares)
    S=list(a)
    left=defaultdict(lambda:(0,0))
    for t in itertools.product(S,repeat=3):
        k=(sum(t),sum(x*x for x in t)); left[k]=add(left[k],mul(mul(a[t[0]],a[t[1]]),a[t[2]]))
    R=defaultdict(lambda:(0,0))
    for (s,q),v in left.items():
        for t in itertools.product(S,repeat=2):
            n=s-sum(t)
            if n*n+sum(x*x for x in t)==q:
                R[n]=add(R[n],mul(v,mul(conj(a[t[0]]),conj(a[t[1]]))))
    return R
cnt=0
for J in (1,2):
  for eps in (0,1,-1):
    for trial in range(6 if J==1 else 2):
        ch=chain(J,rnd_generic); f,d=integer_modes(J,ch)
        vals=list(f.values())
        if len(set(vals+[-v for v in vals]))!=2*len(vals): continue
        a={v:(random.randint(-3,3),random.randint(-3,3)) for v in vals}
        if eps:
            a.update({-v:sc(eps,x) for v,x in list(a.items())})
        R=brute(a)
        z=[a[f[('M',j)]] for j in range(J+1)]
        B=[None]+[a[f[('a',r)]] for r in range(1,J+1)]
        C=[None]+[a[f[('b',r)]] for r in range(1,J+1)]
        D=[None]+[a[f[('g',r)]] for r in range(1,J+1)]
        p1=sum(ab2(x) for x in a.values()); p2=sum(ab2(x)**2 for x in a.values())
        om=lambda y: 6*p1**2-3*p2-6*p1*ab2(y)+4*ab2(y)**2
        G=[(0,0)]+[mul(mul(B[r],C[r]),mul(conj(D[r]),conj(D[r]))) for r in range(1,J+1)]+[(0,0)]
        zz=z+[(0,0)]
        E={}
        for j in range(J+1):
            v=sc(om(z[j]),z[j])
            if j>=1: v=add(v,sc(6,mul(G[j],z[j-1])))
            if j<J: v=add(v,sc(6,mul(conj(G[j+1]),z[j+1])))
            E[f[('M',j)]]=v
        for r in range(1,J+1):
            w=mul(z[r],conj(z[r-1])); D2=mul(D[r],D[r])
            E[f[('a',r)]]=add(sc(om(B[r]),B[r]),sc(6,mul(mul(w,D2),conj(C[r]))))
            E[f[('b',r)]]=add(sc(om(C[r]),C[r]),sc(6,mul(mul(w,D2),conj(B[r]))))
            E[f[('g',r)]]=add(sc(om(D[r]),D[r]),sc(12,mul(mul(conj(w),mul(B[r],C[r])),conj(D[r]))))
        for n,v in E.items(): assert R[n]==v,(J,eps,n,R[n],v)
        if eps:
            for n,v in E.items(): assert R[-n]==sc(eps,v)
        for n,v in R.items():
            if n not in a: assert v==(0,0)
        cnt+=1
print('(2.3) exact, brute force: configurations checked:',cnt)
