# Exact checks for the chain of resonances: identities, closure (C1), (C2), equations (2.3).
# Independent of the author's scripts. Python integers / Fractions only.
import random, itertools, sys
from fractions import Fraction as F
from math import gcd
from collections import defaultdict
random.seed(20261222)

def chain(J, rnd):
    M=[F(1)]; al=[None]; be=[None]; g=[None]; ok=True
    for r in range(1,J+1):
        xi,gr=rnd(r)
        P=M[-1]-gr
        a=P/(xi-1); b=-P/xi
        assert a*b==-P*(a+b)                              # (1.2)
        M.append(M[-1]+a+b); al.append(gr+a); be.append(gr+b); g.append(gr)
        assert M[r]+2*gr==M[r-1]+al[r]+be[r]              # (1.3)
        assert M[r]**2+2*gr**2==M[r-1]**2+al[r]**2+be[r]**2
    for j in range(J+1):                                  # (1.4)
        assert M[j]==1+sum(al[r]+be[r]-2*g[r] for r in range(1,j+1))
        assert M[j]**2==1+sum(al[r]**2+be[r]**2-2*g[r]**2 for r in range(1,j+1))
    return M,al,be,g

def labels(J):
    return [('M',j) for j in range(J+1)]+[(s,r) for r in range(1,J+1) for s in 'abg']

def values(J,ch):
    M,al,be,g=ch
    d={'M':M,'a':al,'b':be,'g':g}
    return {l:d[l[0]][l[1]] for l in labels(J)}

def rnd_generic(r):
    q=random.randint(10**5,10**6); xi=1+F(random.randint(1,4*q),q)
    q=random.randint(10**5,10**6); gr=F(random.randint(-3*q,3*q),q)
    return xi,gr

def rank_mod(rows,p):
    rows=[r[:] for r in rows]; rk=0; n=len(rows[0])
    for c in range(n):
        piv=next((i for i in range(rk,len(rows)) if rows[i][c]%p),None)
        if piv is None: continue
        rows[rk],rows[piv]=rows[piv],rows[rk]
        inv=pow(rows[rk][c],-1,p); rows[rk]=[x*inv%p for x in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]%p:
                f=rows[i][c]; rows[i]=[(x-f*y)%p for x,y in zip(rows[i],rows[rk])]
        rk+=1
    return rk


def integer_modes(J,ch):
    f=values(J,ch); d=1
    for v in f.values(): d=d*v.denominator//gcd(d,v.denominator)
    return {l:int(v*d) for l,v in f.items()},d

