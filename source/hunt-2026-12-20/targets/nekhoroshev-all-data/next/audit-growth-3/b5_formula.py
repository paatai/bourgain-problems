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
allok=True
def rep(name,ok):
    global allok; allok&=ok; print(("OK   " if ok else "BAD  ")+name,flush=True)
# small points, each certified by b4_points.cpp for exactly this (q,J,symmetric); otherwise random integers of size 10^6
# (first run: the points for q=3 were used for q=4 too; two lines failed, see b5x_exceptional.py: exceptional points)
pts={(2,1,0):(25,[(4,7)]),(3,1,0):(25,[(4,7)]),(4,1,0):(25,[(4,7)]),(2,1,1):(64,[(10,7)]),(3,1,1):(64,[(10,7)]),
     (2,2,0):(49,[(5,9),(8,11)]),(3,2,0):(49,[(5,9),(8,11)]),(4,2,0):(64,[(7,11),(10,12)]),(2,2,1):(256,[(20,11),(19,12)])}
def testpoint(J,sym):
    if (q,J,int(sym)) in pts and random.random()<0.5: return pts[(q,J,int(sym))]
    return (random.randint(10**3,10**6)**2,[(random.randint(-10**6,10**6),random.randint(-10**6,10**6)) for _ in range(J)])
print("A. (2.5) and (2.6), exact Gaussian integers, amplitudes random in {-3..3}+i{-3..3}")
for q,J,nu,eps,reps in [(2,1,1,1,3),(2,2,1,1,3),(3,1,1,1,3),(3,2,1,1,2),(4,1,1,1,3),(4,2,1,1,1),(5,1,1,1,2),(2,1,2,1,2),(2,1,2,-1,2),(3,1,2,1,2),(3,1,2,-1,2),(2,2,2,1,1),(2,2,2,-1,1),(4,1,2,-1,1),(4,1,2,1,1)]:
    ok1=ok2=ok3=True; t=time.time()
    for _ in range(reps):
        D,st=testpoint(J,nu==2); f=chain(D,st); n=len(f)
        a=[(random.randint(-3,3),random.randint(-3,3)) for _ in f]
        elems=f[:]; amp=a[:]
        if nu==2: elems+=[-x for x in f]; amp+=[(eps*z[0],eps*z[1]) for z in a]
        if len(set(elems))<len(elems): continue
        B=brute(q,elems,amp)
        E1,E2=exponents(J,nu); terms=list(zip(E1,a))
        if nu==2: terms+=[(e,(eps*z[0],eps*z[1])) for e,z in zip(E2,a)]
        A1=power(terms,q+1); A0=power(terms,q)
        R=[average(A1,A0,E1[i]) for i in range(n)]
        ok1&=all(B.get(f[i],(0,0))==R[i] for i in range(n))
        if nu==2: ok1&=all(B.get(-f[i],(0,0))==(eps*R[i][0],eps*R[i][1]) for i in range(n))
        ok2&=all(z==(0,0) or k in set(elems) for k,z in B.items())
        im=[cmul(conj(a[i]),R[i])[1] for i in range(n)]     # d/dt|a|^2 = 2 im
        T=[sum(im[r:J+1]) for r in range(J+1)]
        ok3&= T[0]==0 and all(im[J+1+3*(r-1)]+T[r]==0 and im[J+2+3*(r-1)]+T[r]==0 and im[J+3+3*(r-1)]-2*T[r]==0 for r in range(1,J+1))
    rep(f"q={q} J={J} nu={nu} eps={eps:+d}: (2.5) {ok1}, nothing outside Lambda_* {ok2}, conservation laws (2.6) {ok3}   ({time.time()-t:.1f} s)",ok1 and ok2 and ok3)
print("B. kappa_jl against (3.6), gamma independent of j, P_n, exchange of variables (sqrt(I) random in {1,2,3,1/2})")
def multi(n,k):
    for c in itertools.combinations_with_replacement(range(n),k):
        v=[0]*n
        for i in c: v[i]+=1
        yield v
for q,J,nu,eps in [(2,1,1,1),(2,3,1,1),(3,1,1,1),(3,2,1,1),(3,3,1,1),(4,1,1,1),(4,2,1,1),(4,3,1,1),(5,2,1,1),(3,2,2,-1),(3,2,2,1),(4,1,2,-1),(2,3,2,-1),(4,2,2,-1)]:
    t=time.time(); L=3*J; ok=True
    for allone in (True,False):
        rt=[Fr(1)]*L if allone else [random.choice([Fr(1),Fr(2),Fr(3),Fr(1,2)]) for _ in range(L)]
        E1,E2=exponents(J,nu); low1=E1[J+1:]; terms=[(e,(x,Fr(0))) for e,x in zip(low1,rt)]
        if nu==2: terms+=[(e,(eps*x,Fr(0))) for e,x in zip(E2[J+1:],rt)]
        Wq=power(terms,q); Wq1=power(terms,q+1)
        I=[x*x for x in rt]*nu; rtt=rt*nu
        gam=[]
        for j in range(J+1):
            for l in range(J+1):
                sh=tuple(x-y for x,y in zip(E1[j],E1[l]))
                k=average(Wq,Wq,sh); val=(q+1)*k[0]; ok&=(k[1]==0)
                s=abs(j-l)
                if 2*s>q: ok&=(val==0); continue
                lo=min(j,l); rho=[0]*(L*nu); rhop=[0]*(L*nu)
                for r in range(lo+1,lo+s+1): rho[3*(r-1)]+=1; rho[3*(r-1)+1]+=1; rhop[3*(r-1)+2]+=2
                tot=Fr(0)
                for m in multi(L*nu,q-2*s):
                    den=1; mon=Fr(1)
                    for i in range(L*nu):
                        den*=fac(m[i]+rho[i])*fac(m[i]+rhop[i]); mon*=rtt[i]**(2*m[i]+rho[i]+rhop[i])
                    tot+=Fr(fac(q)**2,den)*mon
                ok&=(val==(q+1)*tot)
                if s==1 and allone: gam.append(val)
        if allone: ok&=(len(set(gam))==1); g=gam[0]
        # P_n
        def P(n,I):
            tot=Fr(0)
            for k in multi(L*nu,q):
                den=1; mon=Fr(1)
                for i in range(L*nu): den*=fac(k[i])*fac(k[i]+(1 if i==n else 0)); mon*=I[i]**k[i]
                tot+=Fr(fac(q+1)*fac(q),den)*mon
            return tot
        if L*nu<=9 or q<=3:
            for n in range(min(L,4)):
                k=average(Wq1,Wq,low1[n]); ok&=(k[1]==0 and k[0]/rt[n]==P(n,I))
            I2=I[:]; 
            for c in range(nu): I2[0+L*c],I2[2+L*c]=I2[2+L*c],I2[0+L*c]
            ok&=(P(2,I)==P(0,I2))
    N=L*nu
    lower=Fr((q+1)*N**(q-2),fac(q-2)); upper=(q+1)*fac(q)**2*N**(q-2)
    ok&= lower<=g<=upper
    rep(f"q={q} J={J} nu={nu} eps={eps:+d}: gamma = {g} (bounds {float(lower):.4g} <= gamma <= {upper})   ({time.time()-t:.1f} s)",ok)
print("ALL OK" if allok else "SOMETHING FAILED")
