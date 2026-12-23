"""One-sided problem: P>=0 on Z_m^N, hat P(0)=1, hat P=0 on S\{e_k}, hat P(e_k)=lam*c_k; maximise lam.
Solved by Douglas-Rachford on: minimise -lam. Homogeneous reduction is not available, so full Z_m^N is used.
Alternative used here: maximise sum c_k Re hat P(e_k) subject to P>=0, spectrum constraint, then update c (power-type iteration for max of the convex function sum rho^2)."""
import numpy as np, scipy.fft as sf, sys, time, itertools, os
W=int(os.environ.get('WORK','8'))
def setup(N,m,orders):
    r=np.arange(m); r=np.where(r<=m//2 if m%2 else r<m//2, r, r-m)
    B=np.meshgrid(*([r]*N),indexing='ij')
    S=np.ones(B[0].shape,bool)
    for o in orders:
        sign=np.zeros(B[0].shape,int); done=np.zeros(B[0].shape,bool)
        for k in o:
            new=(~done)&(B[k]!=0); sign[new]=np.sign(B[k][new]); done|=new
        S&=(sign>0)
    E=[tuple(1 if i==k else 0 for i in range(N)) for k in range(N)]
    for e in E: S[e]=False
    idx=tuple(slice(None) for _ in range(N))
    # -S
    neg=S.copy()
    for ax in range(N): neg=np.roll(np.flip(neg,axis=ax),1,axis=ax)
    return S|neg,E
def lp(N,m,orders,c,iters=3000,gamma=None,z=None,SE=None,tol=1e-4):
    Z,E=SE
    size=Z.size
    # objective: maximise sum c_k Re hatP(e_k) = mean(P * Re sum c_k omega_k)
    r=np.arange(m)*2*np.pi/m
    W0=0
    for k in range(N):
        sh=[1]*N; sh[k]=m
        W0=W0+c[k]*np.cos(r).reshape(sh)
    obj=np.broadcast_to(W0,Z.shape)
    g=gamma or 1.0
    def proj(X):
        F=sf.fftn(X,workers=W)/size
        F[Z]=0; F[(0,)*N]=1
        return np.real(sf.ifftn(F*size,workers=W))
    if z is None: z=np.ones(Z.shape)
    for it in range(iters):
        x=np.maximum(z+g*obj,0)      # prox of -<obj,.>+ind(>=0)
        y=proj(2*x-z)
        z=z+y-x
    F=sf.fftn(x,workers=W)/size
    rho=np.array([np.real(F[e]) for e in E]); mass=np.real(F[(0,)*N])
    viol=np.abs(np.where(Z,F,0)).max()
    return x,z,rho,mass,viol
if __name__=='__main__':
    nat=[0,1,2,3]
    for name,N,orders in [('two2',2,[[0,1],[1,0]]),('two3',3,[[0,1,2],[2,1,0]]),('two4',4,[nat,nat[::-1]]),('best4',4,[nat,[2,1,3,0],[3,1,2,0]])]:
        for m in (3,5,8):
            SE=setup(N,m,orders); c=np.ones(N)/np.sqrt(N); z=None
            best=0
            for r in range(8):
                x,z,rho,mass,viol=lp(N,m,orders,c,iters=1500,z=z,SE=SE)
                val=np.sum(rho**2)
                if val>best and viol<1e-4: best=val; br=rho.copy()
                c=np.maximum(rho,0)/np.linalg.norm(rho)
            print(name,m,'max sum rho^2 = %.4f'%best,np.round(br,4),'viol %.1e mass %.4f'%(viol,mass),flush=True)
