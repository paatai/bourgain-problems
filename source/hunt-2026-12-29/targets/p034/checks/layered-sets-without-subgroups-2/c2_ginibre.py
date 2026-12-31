# Prop 6.1: covariances C_s(a,b)>=0, F'' = K^-2 sum C_s, existence of s; monotonicity in the coefficients; also in Z^2
import numpy as np, itertools
rng=np.random.default_rng(3)
def test1d(A,J,maxc,n=4096):
    x=2*np.pi*np.arange(n)/n
    h=sum(j*np.cos(a*x) for a,j in zip(A,J))
    w=np.exp(h-h.max()); w/=w.sum()
    rho={c:float((w*np.cos(c*x)).sum()) for c in range(0,2*maxc+1)}
    return rho
bad=0; mn=1
for t in range(300):
    A=sorted(rng.choice(np.arange(1,30),size=rng.integers(1,8),replace=False)); J=rng.uniform(0,3,len(A))
    rho=test1d(A,J,60)
    for a in range(0,60):
        for b in range(0,60):
            c=0.5*(rho[a+b]+rho[abs(a-b)])-rho[a]*rho[b]
            mn=min(mn,c)
            if c<-1e-12: bad+=1
    # monotone in J
    i=rng.integers(len(A)); J2=J.copy(); J2[i]+=rng.uniform(0,2)
    rho2=test1d(A,J2,60)
    assert all(rho2[c]>=rho[c]-1e-12 for c in range(0,121))
print('Ginibre 1d: violations',bad,'min cov',mn)
# F'' identity and existence of s
for t in range(50):
    A=np.array(sorted(rng.choice(np.arange(1,25),size=rng.integers(2,10),replace=False))); D=rng.uniform(1,3); K=len(A)/D; s0=rng.uniform(0.1,3)
    n=4096; x=2*np.pi*np.arange(n)/n; X=np.cos(np.outer(A,x)).sum(0)/K
    F=lambda s: np.log(np.mean(np.exp(s*X)))
    beta=F(s0)/D
    best=0
    for s in np.linspace(1e-3,s0-1e-3,400):
        w=np.exp(s*X); w/=w.sum(); C=0
        M=np.cos(np.outer(A,x)); m=M@w; cov=(M*w)@M.T-np.outer(m,m)
        best=max(best,cov.sum()/len(A))
        assert cov.min()>-1e-12
    assert best>=2*beta/s0**2*K-1e-6,(best,2*beta/s0**2*K)
print('Prop 6.1 existence ok')
# is 0 not in A needed: F'(0)=0 fails if 0 in A
# 2-torsion counterexample to Ginibre (shows that some hypothesis on G is needed): Gamma=Z/2^k
def tors(N):
    x=np.arange(N); ch=[np.cos(2*np.pi*c*x/N) for c in range(N)]
    mnn=1
    for t in range(3000):
        J=np.zeros(N); idx=rng.choice(np.arange(1,N),size=min(3,N-1),replace=False); J[idx]=rng.uniform(0,3,len(idx))
        h=sum(J[c]*ch[c] for c in range(N)); w=np.exp(h); w/=w.sum()
        r=[float((w*ch[c]).sum()) for c in range(N)]
        for a in range(N):
            for b in range(N):
                mnn=min(mnn,0.5*(r[(a+b)%N]+r[(a-b)%N])-r[a]*r[b])
    return mnn
for N in (2,3,4,5,6,8,9): print('Z/%d min covariance'%N, tors(N))
