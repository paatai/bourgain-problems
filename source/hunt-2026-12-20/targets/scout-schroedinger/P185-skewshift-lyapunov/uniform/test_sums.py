# Test of (A.3), (A.4): max over random (x,beta,beta'), signs and positions of
#   |S_I|/(sqrt(N) Lam(N)),   |T_I|/(N Lam(N)^2),   Lam(N)=1+log(q/N),  I an interval of N=2^k<=q integers,
# alpha=p/q+eps, eta=q^2 eps=1/64.  Exact rational phases for the p/q part (integers mod 2q), floats for eps part.
import numpy as np, math, random, sys
def cf(p,q):
    a=[]
    while q: a.append(p//q); p,q=q,p-(p//q)*q
    return a
def from_cf(a):
    p0,q0,p1,q1=1,0,a[0],1
    for x in a[1:]: p0,q0,p1,q1=p1,q1,x*p1+p0,x*q1+q0
    return p1,q1
def stats(p,q,ntrial,rng):
    eta=1/64; eps=eta/q**2
    n=np.arange(q,dtype=np.int64)
    quad=((n*(n-1)//2)%(2*q)*p)%(2*q)            # n(n-1)/2 * p mod 2q -> phase quad/(2q)... (n(n-1)/2 integer)
    # n(n-1)/2*p/q mod 1 = ((n(n-1)/2 mod q)*p mod q)/q
    tri=(n*(n-1)//2)%q; ph=((tri*p)%q)/q
    epsph=eps*(n*(n-1)/2.0)
    res={}
    for t in range(ntrial):
        x=rng.random(); b1=rng.random(); b2=rng.random(); s1=rng.choice([1,-1]); s2=rng.choice([1,-1])
        base=ph+epsph+n*x
        a=np.exp(2j*np.pi*(s1*base+n*b1)); b=np.exp(2j*np.pi*(s2*base+n*b2))
        A=np.concatenate([[0],np.cumsum(a)]); B=np.concatenate([[0],np.cumsum(b)])
        Bprev=B[:-1]; U=np.concatenate([[0],np.cumsum(a*Bprev)])   # U[k]=sum_{n<k} a_n B_{n-1}
        k=0
        while 2**k<=q:
            N=2**k; i=np.arange(0,q-N+1)
            S=A[i+N]-A[i]
            T=(U[i+N]-U[i])-B[i]*(A[i+N]-A[i])
            L=1+math.log(q/N)
            r1=np.abs(S).max()/(math.sqrt(N)*L); r2=np.abs(T).max()/(N*L*L)
            o=res.get(k,[0,0]); res[k]=[max(o[0],r1),max(o[1],r2)]; k+=1
    return res
rng=random.Random(5)
def fib(k):
    a,b=1,1
    for _ in range(k): a,b=b,a+b
    return a,b
cases=[]
for k in (10,15,20): p,q=fib(k); cases.append(("golden",p,q))
def randclass(M,k):   # digits a_{k-j}<=M(1+j)^2, random (heavy tail like Gauss), last digit>=2
    dig=[]
    for j in range(k):
        cap=M*(1+j)**2
        u=rng.random(); d=int(1/(2**u-1)) if u>0 else 1; d=max(1,min(d,cap)); dig.append(d)
    dig=dig[::-1]; dig[-1]=max(2,dig[-1]); return [0]+dig
for M in (2,5):
    for _ in range(3):
        a=randclass(M,rng.choice([8,9,10]));
        p,q=from_cf(a)
        while q>40000 or q<500: a=randclass(M,rng.choice([7,8,9,10])); p,q=from_cf(a)
        cases.append((f"class M={M} {a[1:]}",p,q))
cases.append(("p=1 (outside)",1,4001)); cases.append(("near 1/2 (outside)",2000,4001))
for name,p,q in cases:
    res=stats(p,q,12,rng)
    ks=sorted(res)
    print(f"{name}: p/q={p}/{q}")
    print("   log2 N :"," ".join(f"{k:5d}" for k in ks))
    print("   S ratio:"," ".join(f"{res[k][0]:5.2f}" for k in ks))
    print("   T ratio:"," ".join(f"{res[k][1]:5.2f}" for k in ks)); sys.stdout.flush()
