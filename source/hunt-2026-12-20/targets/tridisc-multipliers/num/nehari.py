"""(N): D(orders) = sup_{|rho|=1} dist_infty( conj Z_rho , A_S ),  A_S = span(S u {0}).
Dual: maximise Re sum rho_k hat A(e_k) over ||A||_1<=1, hat A = 0 on -S (degree-one part). Numerical experiment."""
import numpy as np, scipy.fft as sf, sys, time, os, itertools
W=int(os.environ.get('WORK','8'))
def setup(N,m,orders):
    r=np.arange(m); r=np.where(r<=m//2 if m%2 else r<m//2, r, r-m)
    B=list(np.meshgrid(*([r]*(N-1)),indexing='ij')); last=1-sum(B)
    if m==3: last=(last+1)%3-1
    B.append(last)
    S=np.ones(B[0].shape,bool)
    for o in orders:
        sign=np.zeros(B[0].shape,int); done=np.zeros(B[0].shape,bool)
        for k in o:
            new=(~done)&(B[k]!=0); sign[new]=-np.sign(B[k][new]); done|=new   # -beta in S
        S&=(sign>0)
    E=[tuple([1 if i==k else 0 for i in range(N-1)]) for k in range(N-1)]+[tuple([0]*(N-1))]
    return S,E
def dist(N,m,SE,rho,iters=1000,g=0.5,z=None,tol=1e-3):
    S,E=SE; size=S.size; rho=np.asarray(rho,float); nr=np.sum(rho**2)
    def proj(X):
        F=sf.fftn(X,workers=W)/size; F[S]=0
        s=(1-sum(rho[k]*np.real(F[e]) for k,e in enumerate(E)))/nr
        for k,e in enumerate(E): F[e]+=s*rho[k]
        return sf.ifftn(F*size,workers=W)
    if z is None: z=proj(np.zeros(S.shape,complex))
    lo=0; up=np.inf
    for it in range(iters):
        a=np.abs(z); x=z*np.maximum(0,1-g/np.maximum(a,1e-300)); y=proj(2*x-z); z=z+y-x
        if it%50==49:
            nn=np.mean(np.abs(y)); 
            if 1/nn>lo: lo=1/nn; F=sf.fftn(y,workers=W)/size; co=np.array([np.real(F[e]) for e in E])/nn
            D=(z-x)/g; F=sf.fftn(D,workers=W)/size
            # nearest function with spectrum in {e_k} (prop. to rho) u -S
            c=np.array([F[e] for e in E]); t=np.real(np.vdot(rho,c))/nr
            G=np.where(S,F,0)
            for k,e in enumerate(E): G[e]=t*rho[k]
            H=sf.ifftn(G*size,workers=W)
            if t>0: up=min(up,np.abs(H).max()/t)
            if up-lo<tol*lo: break
    return lo,up,co,z
def D(N,m,orders,rounds=8,iters=600,tol=2e-3):
    SE=setup(N,m,orders); rho=np.ones(N)/np.sqrt(N); z=None; best=(0,0,None)
    for r in range(rounds):
        lo,up,co,z=dist(N,m,SE,rho,iters=iters,z=None if r<1 else z,tol=tol)
        if lo>best[0]*(1+1e-4): best=(lo,up,rho.copy())
        else: break
        rho=np.maximum(co,0); rho/=np.linalg.norm(rho)
    return best
if __name__=='__main__':
    for N in range(2,9):
        nat=list(range(N)); rev=nat[::-1]
        for m in (3,5,7):
            if m**(N-1)>1e6: continue
            b=D(N,m,[nat,rev]); print('two orders reversed N',N,'m',m,'D^2 = %.4f (upper %.4f)'%(b[0]**2,b[1]**2),np.round(b[2],3),flush=True)
    rng=np.random.default_rng(3)
    for N in (5,7,9):
        m=3 if N>7 else 5
        for r in range(4):
            q=[int(i) for i in rng.permutation(N)]; b=D(N,m,[list(range(N)),q]); print('two orders random',q,'m',m,'D^2=%.4f (%.4f)'%(b[0]**2,b[1]**2),flush=True)
