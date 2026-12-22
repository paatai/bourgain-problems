"""Lambda(orders) = sup { ||Gamma_mu|| : mu prob. on T^N, hat mu = 0 on S u -S },  Gamma_mu(k,l) = E_mu[w_k conj w_l].
Degree-zero (diagonal invariant) reduction to Z_m^{N-1}, last letter = 1.  DR for the LP, alternating in rho. Numerical experiment."""
import numpy as np, scipy.fft as sf, sys, time, itertools, os
W=int(os.environ.get('WORK','8'))
def setup0(N,m,orders):
    r=np.arange(m); r=np.where(r<=m//2 if m%2 else r<m//2, r, r-m)
    B=np.meshgrid(*([r]*(N-1)),indexing='ij'); B=[b for b in B]; last=-sum(B)
    if m==3: last=(last+1)%3-1
    B.append(last)
    S=np.ones(B[0].shape,bool)
    for o in orders:
        sign=np.zeros(B[0].shape,int); done=np.zeros(B[0].shape,bool)
        for k in o:
            new=(~done)&(B[k]!=0); sign[new]=np.sign(B[k][new]); done|=new
        S&=(sign>0)
    neg=S.copy()
    for ax in range(N-1): neg=np.roll(np.flip(neg,axis=ax),1,axis=ax)
    return S|neg
def Zfun(N,m,rho):
    r=np.exp(2j*np.pi*np.arange(m)/m); Z=rho[N-1]
    for k in range(N-1):
        sh=[1]*(N-1); sh[k]=m; Z=Z+rho[k]*r.reshape(sh)
    return Z
def lpg(N,m,Zm,rho,iters=1000,g=1.0,z=None,tol=1e-3):
    size=Zm.size; w=np.abs(Zfun(N,m,rho))**2; w=np.broadcast_to(w,Zm.shape)
    def proj(X):
        F=sf.rfftn(X,workers=W)/size; F[Zmr]=0; F[(0,)*(N-1)]=1
        return sf.irfftn(F*size,s=X.shape,workers=W)
    Zmr=Zm[...,:m//2+1]
    if z is None: z=np.ones(Zm.shape)
    lo=0;up=np.inf
    for it in range(iters):
        x=np.maximum(z+g*w,0); y=proj(2*x-z); z=z+y-x
        if it%50==49:
            # primal feasible-ish: y has right spectrum; make it >=0 by mixing with 1
            mn=y.min(); t=max(0,-mn)/(1+max(0,-mn)); q=(1-t)*y+t
            lo=max(lo,np.mean(q*w))
            # dual: majorant h with h>=w, h= C + spectrum in S u -S : h = w - s, s=(x - z_old...)/g
            d=(x-(z-y+x))/g   # = w - (projection part)
            F=sf.rfftn(d,workers=W)/size; M=~Zmr; 
            keep=np.where(M,0,F); 
            h=sf.irfftn(keep*size,s=w.shape,workers=W)
            up=min(up,(w-h).max(),(w+h).max())
            if up-lo<tol*up: break
    # Gram
    Fq=sf.fftn(q,workers=W)/size
    G=np.zeros((N,N))
    for k in range(N):
        for l in range(N):
            if k==l: G[k,l]=1; continue
            idx=[0]*(N-1)
            if k<N-1: idx[k]+=1
            if l<N-1: idx[l]-=1
            G[k,l]=np.real(Fq[tuple(i%m for i in idx)])
    return lo,up,G,z
def Lam(N,m,orders,rounds=6,iters=600,seed=None,tol=2e-3):
    Zm=setup0(N,m,orders); rho=np.ones(N)/np.sqrt(N); z=None; best=0
    if seed is not None:
        rho=np.abs(np.random.default_rng(seed).normal(size=N))+0.3; rho/=np.linalg.norm(rho)
    for r in range(rounds):
        lo,up,G,z=lpg(N,m,Zm,rho,iters=iters,z=z,tol=tol)
        ev,V=np.linalg.eigh((G+G.T)/2)
        if ev[-1]>best*(1+1e-4): best=ev[-1]; br=np.abs(V[:,-1]); bu=up; bG=G
        else: break
        rho=np.abs(V[:,-1])
    return best,bu,br,bG
if __name__=='__main__':
    for N in range(2,8):
        nat=list(range(N)); rev=nat[::-1]
        for m in (3,5,7,9):
            if m**(N-1)>2.5e6: continue
            b,u,r,G=Lam(N,m,[nat,rev])
            print('two orders N',N,'m',m,'Lambda >= %.4f (upper for last rho %.4f)'%(b,u),np.round(r,3),flush=True)
    for N,o in [(3,[[0,1,2],[1,0,2],[2,0,1]]),(4,[[0,1,2,3],[2,1,3,0],[3,1,2,0]])]:
        for m in (3,5,7,9,11):
            b,u,r,G=Lam(N,m,o)
            print('three orders',o,'m',m,'Lambda >= %.4f (upper %.4f)'%(b,u),np.round(r,3),flush=True)
