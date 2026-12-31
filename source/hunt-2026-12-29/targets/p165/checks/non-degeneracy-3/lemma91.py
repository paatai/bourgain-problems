# Monte-Carlo test of Lemma 9.1 (attempt to break it): random polynomial maps F0:R^d->R^m of degree D0,
# gamma{ |F0(g)|<=eps, at least r singular values of DF0(g) >= vs }  against
# [C(d,r)C(m,r)]^{3/2} (C D0 eps/(vs sqrt r))^r ; we print the smallest C for which the bound holds in each example.
import numpy as np
from math import comb
rng=np.random.default_rng(5)
def poly_quadratic(d,m,s):
    A=rng.normal(size=(m,d,d))*s; A=(A+A.transpose(0,2,1))/2
    B=rng.normal(size=(m,d)); c=rng.normal(size=m)*0.3
    F=lambda g: np.einsum('mij,ni,nj->nm',A,g,g)+g@B.T+c
    J=lambda g: 2*np.einsum('mij,nj->nmi',A,g)+B[None]
    return F,J,2
def poly_cheb(d,m,D,scale):
    # componentwise Chebyshev polynomials: many preimages (D^r), the extremal case for Bezout
    from numpy.polynomial import chebyshev as Ch
    c=np.zeros(D+1); c[D]=1; dc=Ch.chebder(c)
    k=min(d,m)
    def F(g):
        out=np.zeros((len(g),m)); out[:,:k]=Ch.chebval(g[:,:k]/scale,c); return out
    def J(g):
        out=np.zeros((len(g),m,d)); v=Ch.chebval(g[:,:k]/scale,dc)/scale
        for i in range(k): out[:,i,i]=v[:,i]
        return out
    return F,J,D
def test(name,F,J,D0,d,m,n=2_000_000):
    worst=0; info=None
    cnt={}
    for chunk in range(10):
        g=rng.normal(size=(n//10,d)); f=np.linalg.norm(F(g),axis=1)
        for eps in (0.3,0.1,0.03):
            idx=np.where(f<=eps)[0]
            if len(idx)==0: continue
            sv=np.linalg.svd(J(g[idx]),compute_uv=False)
            for r in range(1,min(d,m)+1):
                for vs in (0.3,1.0,3.0):
                    cnt[(eps,r,vs)]=cnt.get((eps,r,vs),0)+int(np.sum(sv[:,r-1]>=vs))
    for (eps,r,vs),k in cnt.items():
        if k<20: continue
        P=k/n
        Cmin=(P/(comb(d,r)*comb(m,r))**1.5)**(1/r)*vs*np.sqrt(r)/(D0*eps)
        if Cmin>worst: worst=Cmin; info=(eps,r,vs,P)
    print(f"{name:32s} d={d} m={m} D0={D0}: smallest admissible C = {worst:.3f}   at (eps,r,vs,prob)={info}",flush=True)
for d,m in ((1,1),(2,2),(3,3),(2,4),(4,2)):
    F,J,D=poly_quadratic(d,m,0.7); test("random quadratic",F,J,D,d,m)
for D in (3,5,9):
    for k in (1,2,3):
        F,J,_=poly_cheb(k,k,D,2.0); test("Chebyshev product",F,J,D,k,k)
