# Audit script 3 (independent of band_measure.py). Floating point.
# Original gauge of Corollary 5: H = Delta + lam(2cos2pi(n w+th1)+2cos2pi(m w+th2)) + u delta_{nm}, th2 = th1+1/2+s, w = p/q.
# Bloch: psi(n+q,m+q) = e^{i kappa} psi(n,m).  Pair band = the q largest eigenvalues (u > 4+4 lam).
# (A) exact lower edge E=u at s=0 and the effective mass:  E_1(kappa) = u + kappa^2/(q^2 p_0)+...  against p_0 from script 2;
# (B) total length of the q bands over a grid of kappa (max-min per branch), for increasing q, s fixed small / s=0 / s=1/2 (equal phases);
# (C) the same branches from the reduced q x q nonlinear problem F(E) = (E-u-w) - nabla^* M(E) nabla (layer recursion): cross-check.
import os
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, sys
from scipy.linalg import eigh
lam=1.5

def Hbloch(p,q,u,s,th,kappa,W):
    """basis (n mod q, r=n-m)"""
    d=2*W+1; dim=q*d; H=np.zeros((dim,dim),complex); w=p/q; ix=lambda n,r:(n%q)*d+(r+W)
    for n in range(q):
        for r in range(-W,W+1):
            i=ix(n,r); m=n-r
            H[i,i]=lam*(2*np.cos(2*np.pi*(n*w+th))+2*np.cos(2*np.pi*(m*w+th+0.5+s)))+(u if r==0 else 0)
            if r+1<=W:      # (n,m)->(n+1,m): r+1
                j=ix(n+1,r+1); ph=np.exp(1j*kappa) if n+1==q else 1.0
                H[i,j]+=ph; H[j,i]+=np.conj(ph)
            if r-1>=-W:     # (n,m)->(n,m+1): r-1, same n
                j=ix(n,r-1); H[i,j]+=1; H[j,i]+=1
    return H

def topbands(p,q,u,s,th,W,kap):
    out=[]
    for k in kap:
        H=Hbloch(p,q,u,s,th,k,W); n=H.shape[0]
        out.append(eigh(H,eigvals_only=True,subset_by_index=[n-q,n-1],driver='evr'))
    return np.array(out)

def Fnl(E,p,q,u,s,th,kappa,W):
    """commutator gauge, q x q reduced problem; total quasi-momentum kappa' : A=(-1)^m psi changes kappa by pi q"""
    w=p/q; t=th+np.arange(q)*w; a=lambda x:2*lam*np.cos(2*np.pi*x); I=np.eye(q)
    S=np.roll(np.eye(q),1,axis=1).astype(complex); S[q-1,0]*=np.exp(1j*(kappa+np.pi*q)); Si=S.conj().T
    wf=lambda x:a(x)-a(x+s); gp=np.zeros((q,q),complex); gm=gp.copy()
    for l in range(W,0,-1):
        gp=np.linalg.inv(np.diag(E-(a(t)-a(t+l*w)+wf(t+l*w)))-(Si-I)@gp@(S-I))
        gm=np.linalg.inv(np.diag(E-(a(t+l*w)-a(t)+wf(t)))-(I-Si)@gm@(I-S))
    return np.diag(E-u-wf(t))-(Si-I)@(gp+gm)@(S-I)

if __name__=="__main__":
    th=0.1234
    print('(A) s=0: lowest pair band, E_1(kappa)-u  (kappa measured in the commutator gauge)')
    p0=5.331418
    for (p,q) in ((8,13),(13,21)):
        for dk in (0.0,0.2,0.4):
            H=Hbloch(p,q,12.,0.,th,dk+np.pi*q,9); n=H.shape[0]
            e=eigh(H,eigvals_only=True,subset_by_index=[n-q-1,n-q+1])
            print('  q=%d kappa=%.1f: E-u=%.3e, kappa^2/(q^2 p_0)=%.3e; next eigenvalue below the pair band: %.4f'%(q,dk,e[1]-12.,dk**2/q**2/p0,e[0]),flush=True)
    print('(C) reduced nonlinear problem: smallest singular value of F(E_j) for the 21 branches at kappa=0.7, s=0.004')
    E=topbands(13,21,12.,0.004,th,9,[0.7])[0]
    print('  max_j smin F(E_j) = %.1e'%max(np.linalg.svd(Fnl(e,13,21,12.,0.004,th,0.7,9),compute_uv=False)[-1] for e in E),flush=True)
    print('(B) total band length (sum over q branches of max-min over 5 values of kappa in [0,pi])')
    kap=np.linspace(0,np.pi,5)
    for (u,s) in ((12.,0.),(12.,0.002),(12.,0.01),(10.2,0.002),(12.,0.05),(12.,0.5)):
        row=[]
        for (p,q) in ((5,8),(8,13),(13,21),(21,34),(34,55)):
            B=topbands(p,q,u,s,th,7,kap); row.append('%d/%d: %.6f'%(p,q,(B.max(0)-B.min(0)).sum()))
        print('  u=%g s=%g: '%(u,s)+' | '.join(row),flush=True)
