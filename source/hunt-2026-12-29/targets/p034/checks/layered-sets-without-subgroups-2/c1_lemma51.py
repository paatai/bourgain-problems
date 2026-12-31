# Lemma 5.1 (cloud): greedy construction in Z/p and in Z (truncated), exact-ish with mpmath-free floats + upper tails
# checks: (i) m < 12 b e^b q ; (ii) log f(0) <= 12 b q (2 tau + 3 e^{-3b}); (iii) lower bound f(0) >= (1+2e^{-b})^m / B(m)
import math, random, itertools
from math import comb, exp, log
def qi_rank_modp(T,p):
    # largest quasi-independent subset, brute force by growing subset-sum sets
    T=[t%p for t in T if t%p]
    best=0
    def rec(i,sums,size):
        nonlocal best
        best=max(best,size)
        if size+len(T)-i<=best: return
        for j in range(i,len(T)):
            t=T[j]; new={(s+t)%p for s in sums}
            if new.isdisjoint(sums):
                rec(j+1,sums|new,size+1)
    rec(0,{0},0)
    return best
def cloud(T,p,b,tau,kmax=6):
    # f as vector on Z/p
    f=[0.0]*p; f[0]=1.0; m=0
    while True:
        bad=None
        for t in T:
            if f[t%p]/f[0]<tau: bad=t;break
        if bad is None: return f,m
        g=[0.0]*p
        for k in range(-kmax,kmax+1):
            w=exp(-b*k*k); sh=(k*bad)%p
            for c in range(p):
                g[(c+sh)%p]+=w*f[c]
        f=g; m+=1
random.seed(1)
worst=0
for trial in range(60):
    p=random.choice([101,211,307,401]); n=random.randint(1,9)
    T=random.sample(range(1,p),n); q=qi_rank_modp(T,p)
    for b in (2.0,3.0):
        for tau in (0.5,0.1,math.exp(-3*b)):
            f,m=cloud(T,p,b,tau)
            B=sum(comb(m,j) for j in range(q+1))
            ok1= m<12*b*exp(b)*q
            ok2= log(f[0])<=12*b*q*(2*tau+3*exp(-3*b))+1e-9
            ok3= f[0]>=(1+2*exp(-b))**m/B-1e-9
            assert ok1 and ok2 and ok3,(p,T,q,b,tau,m,f[0])
            worst=max(worst,m/(12*b*exp(b)*q))
print('Lemma 5.1 ok, max m/(12 b e^b q)=',worst)
# elementary inequalities used in the proof
for i in range(0,20000):
    b=2+i*0.005
    assert 2*sum(exp(-b*k*k) for k in range(2,8))<=3*exp(-4*b)
    assert (1+0.5*exp(-b))*(1+exp(-b)+3*exp(-4*b))<=1+2*exp(-b)
    assert log(1+0.5*exp(-b))>=0.48*exp(-b) or b>30
    u=12*b*exp(b)
    if b<600: assert 0.48*exp(-b)*u>1+log(u)
print('inequalities ok')
