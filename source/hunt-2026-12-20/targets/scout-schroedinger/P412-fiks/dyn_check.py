# Sanity check (floating point, not used in any proof): two particles, h = Delta + 2 lam cos(2 pi(n om + th1)),
# second particle with phase th2, Hubbard interaction u.  Start at (0,0); print second moment, sum |psi(n,n)|, conserved sum.
import numpy as np, scipy.sparse as sp, sys
from scipy.sparse.linalg import expm_multiply
def run(lam,u,dth,L=45,th1=0.1234,T=400.0,steps=8):
    om=(np.sqrt(5)-1)/2
    n=np.arange(-L,L+1); N=len(n)
    D=sp.diags([np.ones(N-1),np.ones(N-1)],[1,-1],format='csr')
    I=sp.identity(N,format='csr')
    V1=2*lam*np.cos(2*np.pi*(n*om+th1)); V2=2*lam*np.cos(2*np.pi*(n*om+th1+dth))
    pot=(V1[:,None]+V2[None,:]).ravel()+u*np.eye(N).ravel()
    H=(sp.kron(D,I)+sp.kron(I,D)+sp.diags(pot)).tocsr()
    psi=np.zeros(N*N,complex); psi[(L)*N+L]=1
    X=np.abs(n)[:,None]**2+np.abs(n)[None,:]**2
    sg=(-1.0)**n
    out=[]
    dt=T/steps
    for s in range(steps):
        psi=expm_multiply(-1j*dt*H,psi)
        P=psi.reshape(N,N); d=np.diag(P)
        out.append((round((s+1)*dt,1),float((np.abs(P)**2*X).sum()),float(np.abs(d).sum()),abs((sg*d).sum())))
    return out
if __name__=="__main__":
    lam=float(sys.argv[1]);u=float(sys.argv[2])
    for dth in (0.5,0.37):
        print('lam',lam,'u',u,'theta2-theta1',dth)
        for r in run(lam,u,dth): print('  t=%7.1f  <X^2>=%9.3f  sum|psi(n,n)|=%7.3f  |conserved|=%.6f'%r)
