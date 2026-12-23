"""Referee test 3 (Proposition 9, Theorem 1).  psi_l evaluated with (2.2) for very large l (error 1/(l sin)), x random on S^d, d=2,3.
(a) E w(x) exp(i sum_a t_a psi_l^x(z_a))  against  E w(x) prod_j J_0(b_j(x)),  with the frame e_x of Section 2 (stereographic), m = 1,2,3.
    N = 3 poles: the law is far from normal, so this is a real test of the factorisation, not of the central limit theorem.
(b) Corollary 3 (N = 200, 2000): moments, and E w exp(...) against exp(-sum t_a t_b gamma(z_a-z_b)/2) E w.
(c) one large coefficient: c_1^2 = 1/2, the other N-1 equal; the law is not normal although the other poles are equidistributed."""
import numpy as np
from scipy.special import j0, gammaln
from math import pi, sqrt
rng=np.random.default_rng(11)
def sph(M,d):
    v=rng.standard_normal((M,d+1)); return v/np.linalg.norm(v,axis=1)[:,None]
def frame(x,z):             # e_x z, x = pi(u), O_u v = (v-2<u,v>u/(1+|u|^2), 2<u,v>/(1+|u|^2))
    u=x[:,:-1]/(1-x[:,-1:]); n=1+(u*u).sum(1)[:,None]; uv=(u@z)[:,None]
    return np.hstack([z-2*uv*u/n, 2*uv/n])
def Ad(d):
    cd=2.0**(1-d)*np.exp(gammaln(d)-2*gammaln(d/2)); return sqrt(2/(cd*pi))
def psi(x,ys,c,lam,d):
    out=np.zeros(len(x))
    for y,cj in zip(ys,c):
        g=np.clip(x@y,-1,1); th=np.arctan2(np.linalg.norm(y-g[:,None]*x,axis=1),g)
        out+=cj*Ad(d)*np.sin(th)**(-(d-1)/2)*np.cos(lam*th-(d-1)*pi/4)
    return out
def bprod(x,ys,c,zs,t,d):
    P=np.ones(len(x)); E=[frame(x,z) for z in zs]
    for y,cj in zip(ys,c):
        g=x@y; tau=y-g[:,None]*x; s=np.linalg.norm(tau,axis=1); tau/=s[:,None]
        S=sum(ta*np.exp(1j*(e*tau).sum(1)) for ta,e in zip(t,E))
        P*=j0(Ad(d)*abs(cj)*s**(-(d-1)/2)*np.abs(S))
    return P
M=1500000
for d in (2,3):
    ys=sph(3,d); c=np.array([.8,-.48,.36]); c/=np.linalg.norm(c); lam=3.0e7+.5*(d-1)
    x=sph(M,d); w=1+x[:,0]                       # weight
    for zs,t in [([np.zeros(d)],[1.7]),([np.zeros(d),np.r_[1.1,.7,np.zeros(d-2)]],[1.3,-1.9]),([np.zeros(d),np.r_[2.,0,np.zeros(d-2)],np.r_[0,3.,np.zeros(d-2)]],[1.,1.5,-1.2])]:
        val=np.zeros(M)
        for z,ta in zip(zs,t):
            v=frame(x,np.asarray(z))/lam; xa=x+v-x*(v*v).sum(1)[:,None]/2     # exp_x up to O(lam^-3)
            val+=ta*psi(xa,ys,c,lam,d)
        lhs=(w*np.exp(1j*val)).mean(); rhs=(w*bprod(x,ys,c,zs,t,d)).mean()
        print(f"(a) d={d} N=3 m={len(zs)}: left {lhs.real:+.5f}{lhs.imag:+.5f}i  product of J_0 {rhs:+.5f}   difference/noise {abs(lhs-rhs)*sqrt(M):.2f}")
from scipy.integrate import quad
j=np.arange(1,2001); t3=2*((j*sqrt(3))%1)-1; ph=2*pi*j*sqrt(2)
Y=np.c_[np.sqrt(1-t3**2)*np.cos(ph),np.sqrt(1-t3**2)*np.sin(ph),t3]
for N in (200,2000):
    Mx=200000 if N==200 else 40000; x=sph(Mx,2); lam=3.0e8+.5; c=np.ones(N)/sqrt(N)
    zs=[np.zeros(2),np.array([1.1,.7]),np.array([-2.,1.])]; t=[.9,-1.1,.7]
    X=[]
    for z in zs:
        v=frame(x,z)/lam; X.append(psi(x+v-x*(v*v).sum(1)[:,None]/2,Y[:N],c,lam,2))
    X=np.array(X); q=sum(t[a]*t[b]*j0(np.linalg.norm(zs[a]-zs[b])) for a in range(3) for b in range(3))
    for name,W in (("w=1",np.ones(Mx)),("w=1 on x_1>0.5",(x[:,0]>.5)*1.),("w=1 on the cap x_3>0.8",(x[:,2]>.8)*1.)):
        lhs=(W*np.exp(1j*(np.array(t)@X))).sum()/W.sum()
        print(f"(b) N={N} {name}: {lhs.real:+.4f}{lhs.imag:+.4f}i, Gaussian {np.exp(-q/2):+.4f}, noise {1/sqrt(W.sum()):.4f}; covariance (0,z1),(0,z2),(z1,z2): "+" ".join(f"{(W*X[a]*X[b]).sum()/W.sum():+.3f}/{j0(np.linalg.norm(zs[a]-zs[b])):+.3f}" for a,b in ((0,1),(0,2),(1,2))))
N=2000; x=sph(60000,2); c=np.r_[sqrt(.5),np.ones(N-1)*sqrt(.5/(N-1))]; v=psi(x,Y,c,3.0e8+.5,2)
for T in (2,3,4,6): print(f"(c) c_1^2=1/2: P(|psi|>{T}) = {np.mean(abs(v)>T):.5f}, normal {2*(1-0.5*(1+__import__('math').erf(T/sqrt(2)))):.5f}")
