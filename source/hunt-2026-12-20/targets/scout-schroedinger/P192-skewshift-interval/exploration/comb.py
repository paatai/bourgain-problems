"""Test of the comb mechanism: g = -A*(periodised bump of width w) + A.  Levels E_1..E_4 of W_y, very fine y grid near y=0."""
import numpy as np, sys
from scipy.linalg import eigh_tridiagonal
def gper(tau,A,w):
    # bump (1-(x/w)^2)^2*15/(16 w) on |x|<w, integral 1
    x=(tau+0.5)%1-0.5
    return A-A*np.where(np.abs(x)<w,(1-(x/w)**2)**2*15/(16*w),0)
def levels(A,w,y,T=5.0,N=6000,m=2):
    # variable grid would be better; uniform grid with N points on (0,T)
    dt=T/N;t=(np.arange(N)+0.5)*dt
    # average of potential over cell to treat narrow wells: use primitive in tau? simple point values, N large
    V=gper(y+t*t/2,A,w)
    cut=np.clip((T-t)/(0.2*T),0,1);cut=cut*cut*(3-2*cut);V=V*cut
    out=[]
    for par in (0,1):
        d=2/dt**2+V;d=d.copy();d[0]+=(-1 if par==0 else 1)/dt**2
        out.append(eigh_tridiagonal(d,-np.ones(N-1)/dt**2,select='i',select_range=(0,m-1),eigvals_only=True))
    return out
if __name__=='__main__':
    A=float(sys.argv[1]);w=float(sys.argv[2])
    ys=np.unique(np.concatenate([np.linspace(0,1,41)[:-1],1+w*np.linspace(-6,2.0,65)]))
    L=[]
    for y in ys:
        N_,D_=levels(A,w,y);L.append([N_[0],D_[0],N_[1],D_[1]])
    L=np.array(L)
    i=L[:,1].argmax();j=L[:,2].argmin()
    print(f"A={A} w={w} maxE2 {L[i,1]:.5f} at y={ys[i]:.4f}  minE3 {L[j,2]:.5f} at y={ys[j]:.4f}  gap {L[j,2]-L[i,1]:.5f}")
    if len(sys.argv)>3:
        for y,l in zip(ys,L): print(round(y,4),np.round(l,4))
