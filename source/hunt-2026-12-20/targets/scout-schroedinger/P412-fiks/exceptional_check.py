# Sanity check of Theorem 1(a) in finite volume (floating point, not used in the proof).
# G = ad_h on N x N matrices, Pi = diagonal part.  Find u with a second eigenvector of G+u*Pi at eigenvalue u,
# and test that the off-diagonal parts R for different u are orthogonal.
import numpy as np
from scipy.linalg import eigh
N=7; lam=1.3; om=(np.sqrt(5)-1)/2; th=0.217
n=np.arange(N); h=np.diag(2*lam*np.cos(2*np.pi*(n*om+th)))+np.diag(np.ones(N-1),1)+np.diag(np.ones(N-1),-1)
I=np.eye(N); G=np.kron(h,I)-np.kron(I,h)
Pi=np.diag(I.ravel()); Q=np.eye(N*N)-Pi
# u is exceptional iff (G - u Q) has kernel beyond the identity matrix: generalized eigenproblem.
# Feshbach on the diagonal is singular; use the pencil G x = u Q x  via QZ.
from scipy.linalg import eig
w,vr=eig(G,Q)
sol=[]
for j in range(len(w)):
    if np.isfinite(w[j]) and abs(w[j].imag)<1e-8 and abs(w[j])>1e-6 and abs(w[j])<1e3:
        x=vr[:,j]; r=Q@x
        res=np.linalg.norm(G@x-w[j]*r)/np.linalg.norm(x)
        if res<1e-8: sol.append((w[j].real,r/np.linalg.norm(r)))
sol.sort(key=lambda t:t[0])
us=np.array([s[0] for s in sol]); R=np.array([s[1] for s in sol])
print('number of exceptional u:',len(us),' of N^2=',N*N)
print('range',us.min(),us.max(),' diam sigma(h)=',np.ptp(np.linalg.eigvalsh(h)))
g=np.abs(R.conj()@R.T); 
off=[(g[i,j],us[i],us[j]) for i in range(len(us)) for j in range(i) if abs(us[i]-us[j])>1e-6]
print('max |<R,R\'>| for different u:',max(off)[0])
