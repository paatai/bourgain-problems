"""Sanity test of the mechanism on a lattice analogue (1 core).

Operator on l^2(Z^2; C^3): Lieb lattice hopping (sublattices A,B,C) + diagonal potential
f_j(omega + B n), j in {A,B,C}, omega in T^2, quasi-periodic, rational approximant p/q on a q x q torus.
H^0 has a flat band at E=0: jump 1/3 of the (normalised) IDS.
Q(delta) = sup_E ( N(E+delta) - N(E-delta) ) is printed; Q(0+) is the largest jump.
"""
import os
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1'); os.environ.setdefault('MKL_NUM_THREADS','1')
import numpy as np, sys, time
from scipy.linalg import eigvalsh, eigh

def lieb(q):
    N=3*q*q; H=np.zeros((N,N))
    s=lambda j,x,y: 3*((x%q)*q+(y%q))+j
    for x in range(q):
        for y in range(q):
            a=s(0,x,y)
            for b in (s(1,x,y),s(1,x-1,y),s(2,x,y),s(2,x,y-1)):
                H[a,b]+=1; H[b,a]+=1
    return H

def field(q,p,rng,om,modes=3,eps=1.0,h=0.7):
    """three independent random trigonometric sampling functions on T^2, evaluated along the orbit"""
    x,y=np.meshgrid(np.arange(q),np.arange(q),indexing='ij')
    u=om[0]+(p[0]*x+p[1]*y)/q; v=om[1]+(p[2]*x+p[3]*y)/q
    V=np.zeros((q,q,3))
    for j in range(3):
        for k in range(-modes,modes+1):
            for l in range(-modes,modes+1):
                if (k,l)<(0,0): continue
                w=eps*np.exp(-h*(abs(k)+abs(l)))
                V[:,:,j]+=w*(rng['a'][j,k+modes,l+modes]*np.cos(2*np.pi*(k*u+l*v))+rng['b'][j,k+modes,l+modes]*np.sin(2*np.pi*(k*u+l*v)))
    return V

def Q(ev,deltas):
    ev=np.sort(ev); n=len(ev); out=[]
    for d in deltas:
        j=np.searchsorted(ev,ev+2*d,side='right'); out.append((j-np.arange(n)).max()/n)
    return out

if __name__=='__main__':
    q=int(sys.argv[1]) if len(sys.argv)>1 else 34
    fib={13:(8,5,3,5),21:(13,8,5,8),34:(21,13,8,13),55:(34,21,13,21)}[q]
    seed=np.random.default_rng(1); M=3
    par={'a':seed.uniform(-1,1,(3,2*M+1,2*M+1)),'b':seed.uniform(-1,1,(3,2*M+1,2*M+1))}
    H0=lieb(q); N=len(H0); deltas=[1e-1,3e-2,1e-2,3e-3,1e-3,3e-4,1e-4,1e-6,1e-9]
    print('q',q,'size',N,'1/size %.1e'%(1/N)); print('delta            ',' '.join('%8.0e'%d for d in deltas))
    def run(name,Vfun,phases=4):
        evs=[]
        for i in range(phases):
            om=np.random.default_rng(100+i).uniform(0,1,2); V=Vfun(om)
            evs.append(eigvalsh(H0+np.diag(V.reshape(-1))))
        print('%-17s'%name,' '.join('%8.5f'%z for z in Q(np.concatenate(evs),deltas)),flush=True); return evs
    t0=time.time()
    run('f=0',lambda om: np.zeros((q,q,3)),1)
    F=lambda om: field(q,fib,par,om)
    run('random f',F); run('0.1 * random f',lambda om:0.1*F(om)); run('0.01 * random f',lambda om:0.01*F(om))
    def only_A(om):
        V=F(om); V[:,:,1]=0.3; V[:,:,2]=0.3; return V
    run('f_A random,B=C=c',only_A)
    def sym(om):
        V=F(om); V[:,:,2]=V[:,:,1]; return V
    run('f_B=f_C random',sym)
    def bc(om):
        V=np.zeros((q,q,3)); V[:,:,1]=0.3; V[:,:,2]=-0.3; return V
    run('f=0.3(1_B-1_C)',bc,1)
    # first order: P g P on the flat band versus the splitting of the jump of H0 + s g
    w,U=eigh(H0); fl=np.abs(w)<1e-9; P=U[:,fl]; om=np.random.default_rng(100).uniform(0,1,2); g=F(om).reshape(-1)
    pgp=eigvalsh(P.T@(g[:,None]*P)); print('flat band: dim',fl.sum(),' expected q^2 (+1 or +2):',q*q)
    kap=[0.3,0.1,0.03,0.01]
    print('window kappa*s    ',' '.join('%8.2g'%k for k in kap))
    print('atoms of PgP      ',' '.join('%8.5f'%(z*len(pgp)/N) for z in Q(pgp,kap)))
    for s in (1e-2,1e-3,1e-4):
        ev=eigvalsh(H0+np.diag(s*g)); print('H0+s g, s=%.0e   '%s,' '.join('%8.5f'%z for z in Q(ev,[k*s for k in kap])),flush=True)
    print('time %.0f s'%(time.time()-t0))
