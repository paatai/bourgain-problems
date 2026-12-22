# Exact arithmetic (Gaussian integers / Fractions): (2.5), (2.6), (3.6), gamma, the formula for P_n and the exchange argument,
# for nu=1 and nu=2, epsilon=+1,-1.   No use of (C2): the left side of (2.5) is the sum over all relations found by brute force.
import itertools, random, sys, time
from fractions import Fraction as Fr
from math import factorial as fac
from collections import Counter, defaultdict
random.seed(7)
def cmul(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def cadd(a,b): return (a[0]+b[0],a[1]+b[1])
def conj(a): return (a[0],-a[1])
def chain(D,st):
    M=[D]; low=[]
    for s,t in st:
        m=M[-1]; low+=[m+s*s-2*s*t,m+t*t-2*s*t,m-s*t]; M.append(m+(s-t)**2)
    return M+low
def multisets_with_weight(k,elems,amp):
    out=[]
    for c in itertools.combinations_with_replacement(range(len(elems)),k):
        w=fac(k)
        for v in Counter(c).values(): w//=fac(v)
        z=(w,0)
        for i in c: z=cmul(z,amp[i])
        out.append((sum(elems[i] for i in c),sum(elems[i]**2 for i in c),z))
    return out
def brute(q,elems,amp):
    L=multisets_with_weight(q+1,elems,amp); R=multisets_with_weight(q,elems,[conj(a) for a in amp])
    res=defaultdict(lambda:(0,0))
    for rs,rq,rz in R:
        for ls,lq,lz in L:
            n=ls-rs
            if n*n==lq-rq: res[n]=cadd(res[n],cmul(lz,rz))
    return res
def exponents(J,nu):
    # exponent vectors of e^{i theta_l} in the independent angles (theta_{M_0}, low); second copy for nu=2
    d=3*J+1; E=[]
    cur=[0]*d; cur[0]=1; E.append(tuple(cur))
    for r in range(J):
        cur=cur[:]; cur[1+3*r]+=1; cur[2+3*r]+=1; cur[3+3*r]-=2; E.append(tuple(cur))
    for i in range(3*J):
        v=[0]*d; v[1+i]=1; E.append(tuple(v))
    if nu==1: return E,None
    z=(0,)*d; return [e+z for e in E],[z+e for e in E]
def power(terms,k):
    # (sum amp e^{i ex})^k as dict
    out=defaultdict(lambda:(0,0)); n=len(terms); dim=len(terms[0][0])
    for c in itertools.combinations_with_replacement(range(n),k):
        w=fac(k)
        for v in Counter(c).values(): w//=fac(v)
        z=(w,0); e=[0]*dim
        for i in c:
            z=cmul(z,terms[i][1]); e=[x+y for x,y in zip(e,terms[i][0])]
        e=tuple(e); out[e]=cadd(out[e],z)
    return out
def average(A,B,shift):
    # E[ A * conj(B) * e^{-i shift} ]
    s=(0,0)
    for e,z in B.items():
        k=tuple(x+y for x,y in zip(e,shift))
        if k in A: s=cadd(s,cmul(A[k],conj(z)))
    return s
