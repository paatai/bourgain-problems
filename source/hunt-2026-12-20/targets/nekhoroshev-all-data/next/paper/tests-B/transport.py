# numerical solution of the resonant system on the abstract chain (classes modulo V), any q ; comparison with the free particle
import itertools, sys, time
import numpy as np
from math import factorial as F
from scipy.linalg import expm
def build(q,J):
    labs=[('M',j) for j in range(J+1)]+[(n,r) for r in range(1,J+1) for n in 'abg']; n=len(labs)
    # class vector: (s_0, hats)
    P=np.zeros((n,3*J+1),dtype=np.int64)
    for i,(k,r) in enumerate(labs):
        if k=='M':
            P[i,0]=1
            for t in range(1,r+1): P[i,3*t-2]=1;P[i,3*t-1]=1;P[i,3*t]=-2
        else: P[i,3*r-2+'abg'.index(k)]=1
    rng=np.random.default_rng(1); h=rng.integers(1,2**40,size=3*J+1); H=P@h   # hash of the class
    L=np.array(list(itertools.combinations_with_replacement(range(n),q+1)),dtype=np.int32)
    R=np.array(list(itertools.combinations_with_replacement(range(n),q)),dtype=np.int32)
    def mult(A):
        m=np.full(len(A),F(A.shape[1]),float); run=np.ones(len(A))
        for k in range(1,A.shape[1]):
            same=A[:,k]==A[:,k-1]; run=np.where(same,run+1,1); m/=run
        return m
    hL=H[L].sum(1); hR=H[R].sum(1); u,inv=np.unique(hL,return_inverse=True)
    tgt=(hR[None,:]+H[:,None]); pos=np.searchsorted(u,tgt); pos[pos==len(u)]=0; assert (u[pos]==tgt).all()
    return labs,L,R,mult(L),mult(R),inv,len(u),pos
def rhs(S,v):
    labs,L,R,mL,mR,inv,nu_,pos=S
    p=mL*np.prod(v[L],axis=1); A=np.bincount(inv,p.real,nu_)+1j*np.bincount(inv,p.imag,nu_)
    b=np.conj(mR*np.prod(v[R],axis=1))
    return (A[pos]*b[None,:]).sum(1)
def gamma(q,J):
    # number of terms: (q+1) sum_{|m|=q-2} (q!)^2/((m+rho)!(m+rho')!)  via generating functions
    from numpy.polynomial import polynomial as Po
    e=np.array([1/F(k)**2 for k in range(q+1)]); e1=np.array([1/(F(k)*F(k+1)) for k in range(q+1)]); e2=np.array([1/(F(k)*F(k+2)) for k in range(q+1)])
    p=np.array([1.])
    for f in [e1,e1,e2]+[e]*(3*J-3): p=Po.polymul(p,f)[:q-1]
    return (q+1)*F(q)**2*p[q-2]
for q,J,et,tmax in ((2,24,.05,6.),(3,12,.05,4.),(4,6,.05,2.)):
    t0=time.time(); S=build(q,J); g=gamma(q,J); eta=et/J
    v=np.ones(4*J+1,complex); v[:J+1]=0; v[0]=eta
    A=np.diag(np.ones(J),1)+np.diag(np.ones(J),-1)
    # step: frequencies of size q! (3J)^q ; remove the common rotation by using rhs-c v
    r0=rhs(S,v).real; c=np.where(np.arange(4*J+1)<=J,r0[0]/eta,r0[J+1])   # exact symmetry: one frequency for the high, one for the low modes
    f=lambda x: -1j*(rhs(S,x)-c*x)/g
    dt=0.02 if q==2 else 0.02
    n=int(round(tmax/dt)); out=[]
    for i in range(1,n+1):
        k1=f(v);k2=f(v+dt/2*k1);k3=f(v+dt/2*k2);k4=f(v+dt*k3); v=v+dt/6*(k1+2*k2+2*k3+k4)
        if i%(n//4)==0:
            z=v[:J+1]; fr=eta*expm(-1j*A*i*dt)[:,0]
            T=np.cumsum(np.abs(z[::-1])**2)[::-1]
            law=max(max(abs(abs(v[J+1+3*(r-1)])**2-1+T[r]),abs(abs(v[J+3*r])**2-1-2*T[r])) for r in range(1,J+1))
            out.append((round(i*dt,2),round(float((np.arange(J+1)*np.abs(z)**2).sum()/eta**2),3),round(float((np.arange(J+1)*np.abs(fr)**2).sum()/eta**2),3),f'{law:.0e}'))
    print(f'q={q} J={J} eta={eta:.4f} gamma={g:.0f}: (tau, mean position, free particle, error in the laws)',out,f'{time.time()-t0:.0f}s',flush=True)
