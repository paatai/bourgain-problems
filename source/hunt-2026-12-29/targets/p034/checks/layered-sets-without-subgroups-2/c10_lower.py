# lower bound f_Y(0)>=(1+2e^{-b})^m/B(m) for ARBITRARY sequences Y in T (used for the repair of Summary (2)), Z/p and {0,1}^n
import math, random, itertools
from math import comb,exp,log
random.seed(4)
def qrank(T,add,zero):
    T=[t for t in T if t!=zero]; best=0
    def rec(i,sums,size):
        nonlocal best
        best=max(best,size)
        for j in range(i,len(T)):
            if size+len(T)-j<=best: return
            new={add(s,T[j]) for s in sums}
            if new.isdisjoint(sums): rec(j+1,sums|new,size+1)
    rec(0,{zero},0); return best
n=3
cube=[c for c in itertools.product((0,1),repeat=n) if any(c)]
add=lambda s,t: tuple(x+y for x,y in zip(s,t))
q=qrank(cube,add,(0,)*n)
print('q(cube 3)=',q)
for m in (3,5,8,12):
    for b in (1.0,1.5,2.0):
        for rep in range(3):
            Y=[random.choice(cube) for _ in range(m)]
            f={(0,)*n:1.0}
            for y in Y:
                g={}
                for k in range(-3,4):
                    w=exp(-b*k*k)
                    for c,v in f.items():
                        d=tuple(a+k*x for a,x in zip(c,y)); g[d]=g.get(d,0)+w*v
                f={c:v for c,v in g.items() if v>1e-12}
            B=sum(comb(m,j) for j in range(q+1))
            assert f[(0,)*n]>=(1+2*exp(-b))**m/B*(1-1e-6),(m,b,f[(0,)*n])
print('lower bound ok')
