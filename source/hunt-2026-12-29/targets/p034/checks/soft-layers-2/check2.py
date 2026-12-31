# floating point tests: D_J(X)<=D(J||dg) for quasi-independent X (my proof of Lemma 1(d)); Lemma 5; the two bounds for the norm step
import itertools, random, math, cmath
import numpy as np
rng=np.random.default_rng(2); random.seed(2)
def grp(ns):
    els=list(itertools.product(*[range(n) for n in ns])); return els
def chars(ns):
    els=grp(ns); A=np.array(els);
    M=np.exp(2j*np.pi*sum(np.outer(A[:,c],A[:,c])/ns[c] for c in range(len(ns))))  # M[chi,g]
    return els,M
def add(ns,a,b): return tuple((x+y)%n for x,y,n in zip(a,b,ns))
def qind(ns,B):
    z=tuple(0 for _ in ns); s={z}
    for b in B:
        n={add(ns,x,b) for x in s}
        if n&s: return False
        s|=n
    return True
def qmax(ns,T):
    z=tuple(0 for _ in ns); T=[t for t in T if t!=z]; best=0
    def rec(i,s,k):
        nonlocal best
        best=max(best,k)
        for j in range(i,len(T)):
            if k+len(T)-j<=best: return
            n={add(ns,x,T[j]) for x in s}
            if not(n&s): rec(j+1,s|n,k+1)
    rec(0,{z},0); return best
mu4=[1,1j,-1,-1j]
rat=0
for it in range(300):
    ns=random.choice([(2,2,2),(2,2,2,2),(16,),(31,),(4,4),(12,2),(3,3)])
    els,M=chars(ns); N=len(els)
    X=[els[i] for i in rng.choice(N,size=random.randint(1,4),replace=False)]
    if not qind(ns,X): continue
    j=rng.exponential(size=N)**random.choice([1,3,6]); j/=j.mean()
    D=float(np.mean(np.where(j>0,j*np.log(np.maximum(j,1e-300)),0)))
    ix=[els.index(x) for x in X]
    DJ=0
    for w in itertools.product(mu4,repeat=len(X)):
        P=np.ones(N)
        for wx,i in zip(w,ix): P=P*(1+np.real(np.conj(wx)*M[i]))
        ph=float(np.mean(P*j));
        if ph>1e-15: DJ+=ph*math.log(ph)/4**len(X)
    assert -1e-12<=DJ<=D+1e-9<=math.log(j.max())+2e-9
    rat=max(rat,DJ/D)
print("D_J(X)<=D(J||dg)<=log||J||: ok, largest ratio D_J/D:",round(rat,4))
# Lemma 5
wa=wb=0
for it in range(120):
    ns=random.choice([(2,)*5,(2,)*6,(64,),(31,),(8,8),(4,4,2),(3,3,3)])
    els,M=chars(ns); N=len(els); z=tuple(0 for _ in ns)
    j=np.zeros(N);
    # J: density concentrated near 0 / on a random set
    s=random.randint(1,N); idx=rng.choice(N,size=s,replace=False); j[idx]=rng.exponential(size=s); j[0]+=1; j=j/j.mean()
    Jh=(np.conj(M)@j)/N
    tau=random.choice([.1,.2,.4,.6])
    B=[i for i in range(N) if els[i]!=z and abs(Jh[i])>=tau]
    if not B: continue
    lam=max(1,math.log(j.max()))
    g=rng.normal(size=(400,len(B)))+1j*rng.normal(size=(400,len(B)))
    m=np.abs(g@M[B]).max(axis=1).mean(); d=max(1,m*m/len(B))
    wa=max(wa,d/(2*math.e*lam/tau**2))
    if len(B)<=12:
        qq=qmax(ns,[els[i] for i in B]); wb=max(wb,d/(48*math.e*qq))
print("Lemma 5: largest d(B)/bound in (a):",round(wa,4)," in (b):",round(wb,4))
# Gamma(1+l)<=l^l for l>=1
print("Gamma(1+l)<=l^l:",all(math.lgamma(1+l)<=l*math.log(l)+1e-12 for l in np.linspace(1,60,60001)))
print("norm step: 20*sqrt(2e)=",20*math.sqrt(2*math.e)," c(2,tau,tau/4)=tau^3/",25600*math.sqrt(2)," 48e/256=",48*math.e/256)
c0=2*math.sqrt(2)/math.pi
print("Theorem 1: (sqrt2-1/2)/pi=",(math.sqrt(2)-.5)/math.pi, " c0/2-2c0/(8sqrt2)=",c0/2-2*c0/(8*math.sqrt(2)))
