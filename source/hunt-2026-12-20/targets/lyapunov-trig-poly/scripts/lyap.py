import os
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, sys
rng=np.random.default_rng(5)
def orbit_digits(N,M,B=60):
    # x_n = 0.b_n b_{n+1}... with iid random bits: exact stationary orbit of the doubling map (no rounding collapse)
    return rng.integers(0,2,size=(M,N+B),dtype=np.int8)
def lyap(f,E,N=20000,M=400,B=50):
    # returns mean Lyapunov exponent and standard error from M independent orbits
    b=orbit_digits(N,M,B)
    x=np.zeros(M)
    for j in range(B-1,-1,-1): x=(x+b[:,j])/2
    # iterate forward: x_{n+1}=2x_n mod 1, refresh the last bit
    v=np.vstack([np.ones(M),rng.normal(size=M)]); s=np.zeros(M)
    p=2.0**(-B)
    for n in range(N):
        a=E-f(x)
        v=np.vstack([a*v[0]-v[1],v[0]])
        r=np.hypot(v[0],v[1]); s+=np.log(r); v/=r
        x=(2*x)%1.0
        x+=b[:,n+B]*p
    L=s/N
    return L.mean(),L.std()/np.sqrt(M)
if __name__=="__main__":
    c=lambda x:np.cos(2*np.pi*x)
    lam=0.1
    for E in (0.0,1.0,-1.0,np.sqrt(2),1.9,2.0):
        L,e=lyap(lambda x:lam*c(x),E,N=20000,M=300)
        print("cos lam=%.2f E=%.4f L=%.3e +- %.1e  L/lam^2=%.4f  born=%.4f"%(lam,E,L,e,L/lam**2,0.5/(2*(4-E*E)) if abs(E)<2 else float('nan')),flush=True)
