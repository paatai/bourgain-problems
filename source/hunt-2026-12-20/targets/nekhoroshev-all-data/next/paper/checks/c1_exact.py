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

# (1.5) and Lemma 1 (rank of the two families at random points, mod a large prime)
p=(1<<61)-1
for J in range(1,6):
    for _ in range(20):
        ch=chain(J,rnd_generic); f=values(J,ch); M,al,be,g=ch
        c={l:random.randint(-9,9) for l in labels(J)}
        s=[sum(c[('M',j)] for j in range(r,J+1)) for r in range(J+2)]
        P=[None]+[c[('a',r)]+s[r] for r in range(1,J+1)]
        Q=[None]+[c[('b',r)]+s[r] for r in range(1,J+1)]
        R=[None]+[c[('g',r)]-2*s[r] for r in range(1,J+1)]
        assert sum(c[l]*f[l] for l in f)==s[0]+sum(P[r]*al[r]+Q[r]*be[r]+R[r]*g[r] for r in range(1,J+1))
        assert sum(c[l]*f[l]**2 for l in f)==s[0]+sum(P[r]*al[r]**2+Q[r]*be[r]**2+R[r]*g[r]**2 for r in range(1,J+1))
        assert sum(c.values())==s[0]+sum(P[r]+Q[r]+R[r] for r in range(1,J+1))
    for e in (1,2):
        rows=[]
        for _ in range(3*J+6):
            M,al,be,g=chain(J,rnd_generic)
            row=[F(1)]+[x**e for r in range(1,J+1) for x in (al[r],be[r],g[r])]
            rows.append([x.numerator*pow(x.denominator,-1,p)%p for x in row])
        assert rank_mod(rows,p)==3*J+1
print('identities (1.2)-(1.5) and ranks of Lemma 1: ok, J=1..5')

def integer_modes(J,ch):
    f=values(J,ch); d=1
    for v in f.values(): d=d*v.denominator//gcd(d,v.denominator)
    return {l:int(v*d) for l,v in f.items()},d

def closure_test(J,sym,ch):
    f,d=integer_modes(J,ch)
    vals=list(f.values())
    if len(set(vals+[-v for v in vals]))!=2*len(vals): return None
    L=set(vals)|(set(-v for v in vals) if sym else set())
    Ls=sorted(L)
    pairs=[(x+y,x*x+y*y,(x,y)) for x,y in itertools.combinations_with_replacement(Ls,2)]
    bad1=0; found=set()
    M=lambda j:f[('M',j)]
    for t in itertools.combinations_with_replacement(Ls,3):
        s=sum(t); q=sum(x*x for x in t)
        for (s2,q2,pr) in pairs:
            n=s-s2
            if n*n==q-q2:
                if n not in L: bad1+=1
                else:
                    R=tuple(sorted(pr+(n,)))
                    if R!=t: found.add((t,R))
    exp=set()
    for r in range(1,J+1):
        for th in ((1,-1) if sym else (1,)):
            A=tuple(sorted(th*x for x in (M(r),f[('g',r)],f[('g',r)])))
            B=tuple(sorted(th*x for x in (M(r-1),f[('a',r)],f[('b',r)])))
            exp.add((A,B)); exp.add((B,A))
    return bad1, len(found-exp), len(exp-found)

tot=0; exc=[]
for J,n1,n2 in ((1,300,300),(2,200,120),(3,80,24),(4,30,6),(5,12,2),(6,4,0)):
    for sym,n in ((False,n1),(True,n2)):
        res=[]
        for _ in range(n):
            r=closure_test(J,sym,chain(J,rnd_generic))
            if r is None: exc.append((J,sym,'equal modes')); continue
            tot+=1
            if r!=(0,0,0): exc.append((J,sym,r))
        print('J',J,'sym',sym,'points',n,'exceptions so far',len(exc)); sys.stdout.flush()
print('closure (C1),(C2): points',tot,'exceptional points',exc)
