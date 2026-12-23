# Sanity check (floating point, not used in the proof).  Rational omega=p/q.  H_u on pairs (n,m), commutator gauge:
#   (HA)_{nm} = [Delta,A]_{nm} + (a(n)-a(m)+w(m)) A_{nm} + u delta_{nm} A_{nm},
# a(n)=2 lam cos 2pi(n p/q+th), second particle phase th+1/2+s.  Floquet in the diagonal direction, truncation |n-m|<=L.
# Output: sum over the q top eigenvalue branches of |E_j(phi=0) - E_j(phi=1/2)|: a LOWER bound for the total length of the q bands near u
# (each band is the range of a continuous branch E_j(phi), which need not be monotone on [0,1/2]).  Then the range of the computed edges minus u.
import numpy as np, sys
import scipy.linalg as sl
def bands(p,q,lam,u,s,th,L):
    n=np.arange(q); a=lambda k: 2*lam*np.cos(2*np.pi*(k*p/q+th)); b=lambda k:-2*lam*np.cos(2*np.pi*(k*p/q+th+s))
    dim=q*(2*L+1); idx=lambda i,l:(i%q)*(2*L+1)+(l+L)   # site (n,m)=(i,i+l)
    ed=[]
    for phi in (0.0,0.5):
        H=np.zeros((dim,dim),complex)
        for i in range(q):
            for l in range(-L,L+1):
                x=idx(i,l); H[x,x]+=a(i)+b(i+l)+(u if l==0 else 0)
                # hopping n->n+1 : (i+1, l-1) amplitude +1 ; m->m+1 : (i, l+1) amplitude -1
                if l-1>=-L:
                    ph=np.exp(2j*np.pi*phi) if i+1==q else 1
                    y=idx(i+1,l-1); H[x,y]+=ph; H[y,x]+=np.conj(ph)
                if l+1<=L:
                    y=idx(i,l+1); H[x,y]+=-1; H[y,x]+=-1
        e=np.linalg.eigvalsh(H); ed.append(e[-q:])
    e0,e1=ed
    return np.abs(e0-e1).sum(), min(e0.min(),e1.min()), max(e0.max(),e1.max())
if __name__=="__main__":
    lam=1.5; u=12.0; L=9
    for s in (0.0,0.005,0.01,0.02,0.05,0.13):
        out=[]
        for (p,q) in ((3,5),(5,8),(8,13),(13,21),(21,34)):
            m,lo,hi=bands(p,q,lam,u,s,0.1234,L); out.append('%d/%d: %.5f [%.3f,%.3f]'%(p,q,m,lo-u,hi-u))
        print('s=%.3f '%s,' | '.join(out),flush=True)
