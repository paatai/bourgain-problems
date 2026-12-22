"""Sanity check (floating point, not used in the proofs).
u=[[1,s],[0,1]], v=[[1,0],[s,1]], rho = unitary action on L^2(circle).
Prints D(N)^2 = min over f with spectrum in N<=n<=4N of ( |f-rho_u f|^2+|f-rho_v f|^2 )/|f|^2   (even frequencies, n>0)."""
import numpy as np, sys
from scipy.linalg import eigh
def rho_block(g,ns,M):
    a,b,c,d=g[1,1],-g[0,1],-g[1,0],g[0,0]            # inverse of g
    th=2*np.pi*np.arange(M)/M
    x=a*np.cos(th)+b*np.sin(th);y=c*np.cos(th)+d*np.sin(th)
    t=np.angle(x+1j*y);t=th+np.angle(np.exp(1j*(t-th)))
    J=1/np.sqrt(x*x+y*y)
    out=np.empty((len(ns),len(ns)),complex)
    for i,n in enumerate(ns):
        F=np.fft.fft(J*np.exp(1j*n*t))/M
        out[:,i]=F[ns]
    return out
def D2(s,N):
    ns=np.arange(N+(N%2),4*N+1,2);M=1
    while M<32*N+64: M*=2
    A=4*np.eye(len(ns),dtype=complex)
    for g in (np.array([[1,s],[0,1.]]),np.array([[1,0],[s,1.]])):
        R=rho_block(g,ns,M);A-=R+R.conj().T
    return eigh(A,eigvals_only=True,subset_by_index=[0,0])[0]
if __name__=='__main__':
    for s in (0.4,0.2,0.1,0.05):
        row=[]
        for N in (2,4,8,16,32,64,128,256,512,1024):
            row.append(f"{N}:{D2(s,N):.4f}")
        print(f"s={s}  D^2: "+"  ".join(row),flush=True)
