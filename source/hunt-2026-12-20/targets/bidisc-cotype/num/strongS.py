# Numerical experiment (NOT a proof): how large can
#   R(H,h) = sum_x ( sum_y H(y)^(2-q) |Pi(x,y)|^q )^(2/q),  sum H^2 = 1,
# be, Pi = orthogonal projection onto polynomials of degree <= N in l^2(h) on M equally spaced points of the circle?
# R is a necessary quantity for Pi : L^2(h;L^1(Omega)) -> L^2(h;L^q(Omega)).
import os
os.environ.setdefault("OMP_NUM_THREADS","1"); os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import numpy as np, sys, time
from scipy.optimize import minimize
def setup(N,M):
    th=2*np.pi*np.arange(M)/M
    return np.exp(1j*np.outer(th,np.arange(N+1)))
def val_grad(x,V,q,eps):
    M=V.shape[0]; s=x[:M]; u=x[M:]
    s=s-s.mean()
    A=np.exp(s/2)[:,None]*V
    Q,_=np.linalg.qr(A)
    P=Q@Q.conj().T
    nu=np.sqrt(np.sum(np.exp(2*u))); H=np.exp(u)/nu
    aP2=np.abs(P)**2+eps**2
    K=aP2**(q/2)
    w=H**(2-q)
    S=K@w
    R=np.sum(S**(2/q))
    dS=(2/q)*S**(2/q-1)
    dw=K.T@dS            # dR/dw
    dH=dw*(2-q)*H**(1-q)
    # H=e^u/nu : dH_i/du_j = H_i(delta_ij - H_j^2)
    gu=H*dH-H**2*np.sum(H*dH)
    G=(dS[:,None]*w[None,:])*q*aP2**(q/2-1)*P    # dR = Re sum conj(G) dP
    # dP = E P + P E - 2 P E P, E=diag(ds/2)
    t1=np.real(np.sum(G.conj()*P,axis=1)); t2=np.real(np.sum(G.conj()*P,axis=0))
    t3=np.real(np.diag(P@G.conj().T@P))
    gs=0.5*(t1+t2-2*t3)
    gs=gs-gs.mean()
    return -np.log(R), -np.concatenate([gs,gu])/R
def run(N,M,q,trials,seed,amp=3.0,maxiter=400):
    rng=np.random.default_rng(seed); V=setup(N,M); best=(0,None)
    for t in range(trials):
        x0=np.concatenate([amp*rng.standard_normal(M),rng.standard_normal(M)])
        for eps in (1e-2,1e-4):
            r=minimize(val_grad,x0,args=(V,q,eps),jac=True,method="L-BFGS-B",bounds=[(-25,25)]*(2*M),options=dict(maxiter=maxiter))
            x0=r.x
        R=np.exp(-r.fun)
        if R>best[0]: best=(R,r.x)
    return best
if __name__=="__main__":
    q=float(sys.argv[1]); out=[]
    for N in (2,4,8,16,32):
        t0=time.time()
        M=3*N+3
        R,x=run(N,M,q,6 if N<=16 else 3,seed=N)
        print("q=%.2f N=%d M=%d  max R=%.4f  (%.1fs)"%(q,N,M,R,time.time()-t0),flush=True)
        np.save("best_q%.2f_N%d.npy"%(q,N),x)
