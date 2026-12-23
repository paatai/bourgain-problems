# AUDIT: contact interaction U = u 1_{n1=n2} on the lines theta_2 = theta_1 + 1/2 + j om with j != 0.
# After the shift m = n2 + j the potential is V(n) - V(m), the interaction sits at m - n = j, and the diagonal value is f(j) = 0.
# So Theorem 1 speaks about the energy E = 0 there, and only if 0 is NOT in E(V, W), W = u 1_{m-n=j}; this is not proved in CONSTRUCTOR.md
# (for u = 0 it is false: 0 is then an eigenvalue of infinite multiplicity).  Here: numerical evidence only.
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np, sys
from scipy.special import jv
from a2_dynamics import diag_at
lam, u, j, L, R, Tmax = [float(x) for x in sys.argv[1:7]]; j, L, R = int(j), int(L), int(R)
om = (np.sqrt(5)-1)/2; th = 0.1234
n = np.arange(-L, L+1); r = np.arange(-R, R+1)
v = lambda x: 2*lam*np.cos(2*np.pi*(x*om+th))
P = v(n[:, None])-v(n[:, None]+r[None, :]); P[:, R+j] += u
a = 4+4*lam+abs(u)+0.01; K = int(a*Tmax+12*(a*Tmax)**(1/3)+60)
pad = lambda: np.zeros((len(n)+2, len(r)+2)); p0, p1, p2 = pad(), pad(), pad(); p0[1+L, 1+R] = 1
def H(x, y): y[1:-1, 1:-1] = P*x[1:-1, 1:-1]+x[2:, :-2]+x[:-2, 2:]+x[1:-1, 2:]+x[1:-1, :-2]
H(p0, p1); p1 /= a; D = np.zeros((K+1, len(n))); D[0] = p0[1:-1, 1+R]; D[1] = p1[1:-1, 1+R]
for k in range(2, K+1):
    H(p1, p2); p2 *= 2/a; p2 -= p0; D[k] = p2[1:-1, 1+R]; p0, p1, p2 = p1, p2, p0
sg = (-1.0)**np.abs(n); rng = np.random.default_rng(1)
print(f'lam={lam} u={u} line j={j} (conserved sum belongs to E = f(j) = {u if j==0 else 0.0}) L={L} R={R}')
print('   ell(psi_t) at t = Tmax:', np.round((sg*diag_at(D, a, [Tmax])[0]).sum(), 10))
print('   T,  time averages: l1-mass of the diagonal at |n|>rho for rho=0,5,10,20,40,  sum n^2 |psi(n,n)|^2')
for T in (Tmax/16, Tmax/8, Tmax/4, Tmax/2, Tmax):
    A = np.abs(diag_at(D, a, np.sort(rng.random(300))*T))
    print(f'   T={T:8.1f}  '+' '.join(f'{A[:, np.abs(n) > q].sum(1).mean():7.4f}' for q in (0, 5, 10, 20, 40))+f'   {(A**2*n**2).sum(1).mean():10.3f}')
