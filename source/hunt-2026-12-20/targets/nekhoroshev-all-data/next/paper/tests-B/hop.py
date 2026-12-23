# direct counting of the linearized resonant system against (3.5), (3.15), P_n ; ordered tuples via multisets
import itertools, random
import numpy as np
from math import factorial as F
from c1c2lib import point
def mult(ix):
    d={}
    for t in ix: d[t]=d.get(t,0)+1
    m=F(len(ix))
    for x in d.values(): m//=F(x)
    return m
class Sys:
    def __init__(s,q,J,nu,kap,seed):
        rng=random.Random(seed)
        while True:
            f=point(J,rng,1500 if q<4 else 900); labs=list(f)
            modes=[(l,1) for l in labs]+([(l,-1) for l in labs] if nu==2 else [])
            v=[sg*f[l] for l,sg in modes]
            if len(set(v))==len(v) and 0 not in v: break
        s.q,s.J,s.nu,s.kap=q,J,nu,kap; s.labs=labs; s.modes=modes; n=len(v); s.v=v
        L=np.array(list(itertools.combinations_with_replacement(range(n),q+1)))
        R=np.array(list(itertools.combinations_with_replacement(range(n),q)))
        V=np.array(v,dtype=np.int64)
        s.mL=np.array([mult(t) for t in L.tolist()]); s.mR=np.array([mult(t) for t in R.tolist()])
        SL=V[L].sum(1);QL=(V[L]**2).sum(1);SR=V[R].sum(1);QR=(V[R]**2).sum(1)
        idx={x:i for i,x in enumerate(v)}
        rel=[]
        for j in range(len(R)):
            x=SL-SR[j]
            for i in np.nonzero(x*x==QL-QR[j])[0]:
                y=idx.get(int(x[i]))
                assert y is not None
                if y<len(labs): rel.append((i,j,y))
        rel=np.array(rel); s.L=L[rel[:,0]]; s.R=R[rel[:,1]]; s.y=rel[:,2]; s.w=s.mL[rel[:,0]]*s.mR[rel[:,1]]
    def full(s,x):   # x: values on labels -> values on modes
        return np.concatenate([x,s.kap*x]) if s.nu==2 else x
    def Rv(s,x):
        X=s.full(x); t=s.w*np.prod(X[s.L],axis=1)*np.conj(np.prod(X[s.R],axis=1))
        out=np.zeros(len(s.labs),complex); np.add.at(out,s.y,t); return out
def E35(S,x,N=200000,seed=0):
    # Monte Carlo of (3.5)
    rng=np.random.default_rng(seed); J=S.J; lab=S.labs; q=S.q
    def phases():
        th={l:rng.uniform(0,2*np.pi,N) for l in lab if l[0]!='M' or l[1]==0}
        for j in range(1,J+1): th[('M',j)]=th[('M',j-1)]+th[('a',j)]+th[('b',j)]-2*th[('g',j)]
        return th
    t1=phases(); E={l:np.exp(1j*t1[l]) for l in lab}
    if S.nu==2:
        t2=phases()
        for l in lab: E[l]=E[l]+S.kap*np.exp(1j*t2[l])
    X=sum(x[i]*E[l] for i,l in enumerate(lab))
    return np.array([(np.abs(X)**(2*q)*X*np.exp(-1j*t1[l])).mean() for l in lab]), np.array([(np.abs(X)**(2*q)*X).std()/np.sqrt(N) for l in lab])
def multi(n,k):
    if n==1: yield (k,); return
    for a in range(k+1):
        for r in multi(n-1,k-a): yield (a,)+r
def Hform(S,I,j,l):
    q,J,nu=S.q,S.J,S.nu
    low=[t for t in S.labs if t[0]!='M']; n=len(low); idx={t:i for i,t in enumerate(low)}
    if j<l: j,l=l,j
    s=j-l
    if 2*s>q: return 0.
    rho=[0]*(n*nu); rh2=[0]*(n*nu)
    for r in range(l+1,j+1): rho[idx[('a',r)]]=1; rho[idx[('b',r)]]=1; rh2[idx[('g',r)]]=2
    tot=0.
    for m in multi(n*nu,q-2*s):
        d=1
        for a,b,c in zip(m,rho,rh2): d*=F(a+b)*F(a+c)
        p=1.
        for i,(a,b,c) in enumerate(zip(m,rho,rh2)): p*=I[low[i%n]]**(a+(b+c)/2)
        tot+=F(q)**2/d*p
    return (q+1)*tot
def Pform(S,I,n0):
    q,nu=S.q,S.nu; low=[t for t in S.labs if t[0]!='M']; n=len(low); i0=low.index(n0); tot=0.
    for k in multi(n*nu,q):
        d=1
        for i,a in enumerate(k): d*=F(a)*F(a+(1 if i==i0 else 0))
        p=1.
        for i,a in enumerate(k): p*=I[low[i%n]]**a
        tot+=F(q+1)*F(q)/d*p
    return tot
rs=np.random.default_rng(3)
for q,J,nu,kap in ((2,2,1,1),(2,2,2,1),(2,2,2,-1),(3,2,1,1),(3,1,2,1),(3,1,2,-1),(4,2,1,1),(4,1,2,-1)):
    S=Sys(q,J,nu,kap,11); labs=S.labs
    # H
    I={l:rs.uniform(.6,1.4) for l in labs if l[0]!='M'}
    x0=np.array([0 if l[0]=='M' else np.sqrt(I[l]) for l in labs],complex)
    H=np.zeros((J+1,J+1)); Hf=np.zeros((J+1,J+1)); eps=1e-4
    for l in range(J+1):
        x=x0.copy(); x[labs.index(('M',l))]=eps
        d=S.Rv(x); 
        x[labs.index(('M',l))]=-eps; d=(d-S.Rv(x))/(2*eps)
        for j in range(J+1): H[j,l]=d[labs.index(('M',j))].real; Hf[j,l]=Hform(S,I,j,l)
    eH=np.abs(H-Hf).max()/np.abs(Hf).max()
    P=S.Rv(x0); eP=max(abs(P[labs.index(t)]-np.sqrt(I[t])*Pform(S,I,t))/abs(P[labs.index(t)]) for t in I)
    one={t:1. for t in I}; gam=[Hform(S,one,j,j-1) for j in range(1,J+1)]
    # (3.5) by Monte Carlo at a general complex point
    x=rs.normal(size=len(labs))+1j*rs.normal(size=len(labs)); x/=np.linalg.norm(x)
    a=S.Rv(x); b,sd=E35(S,x); z=np.abs(a-b)/sd
    # conservation law (3.6)
    xi={l:rs.normal() for l in labs if l[0]!='M' or l[1]==0}
    for j in range(1,J+1): xi[('M',j)]=xi[('M',j-1)]+xi[('a',j)]+xi[('b',j)]-2*xi[('g',j)]
    cl=sum(xi[l]*(np.conj(x[i])*a[i]).imag for i,l in enumerate(labs))/np.abs(a).max()
    print(f'q={q} J={J} nu={nu} kappa={kap}: rel.err H {eH:.1e}, P {eP:.1e}; gamma {gam}; (3.5) MC max deviation {z.max():.1f} sigma; (3.6) {cl:.1e}')
