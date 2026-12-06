"""C_0^3 on the oriented triangular lattice: conserved charge Q = a + [coin==2] (a = e_1-coordinate).
Check (i) R block on span{e0,e1} vs 2/pi (1D site return of coin [[1,1],[-1,1]]/sqrt2, paper Sec 4.1.3 formula),
(ii) third eigenvalue vs state-return probability of |0,down> for that 1D walk."""
import numpy as np
from qwR import *
from math import pi, asin, sqrt

def oneD_walk_moments(C, M):
    # 1D walk S|x,up>=|x+1,up>, S|x,down>=|x-1,down>; U(k)=diag(e^{-ik},e^{ik}) C; exact for n<M
    ks = 2*np.pi*np.arange(M)/M
    Uk = np.exp(-1j*np.outer(ks, [1, -1]))[:, :, None]*C[None]
    lam, vec = np.linalg.eig(Uk); vinv = np.linalg.inv(vec)
    n = np.arange(M)
    mu = np.zeros((M, 2, 2), complex)
    for b in range(2):
        W = vec[:, :, b][:, :, None]*vinv[:, b, :][:, None, :]
        mu += np.einsum('kn,kij->nij', lam[:, b][:, None]**n[None, :], W)/M
    return mu

M = 4096
Cd = np.array([[1, 1], [-1, 1]])/np.sqrt(2)
mu1 = oneD_walk_moments(Cd, M)
a1 = first_return(mu1)
R1 = R_partial(a1)
g = 1/np.sqrt(2); rho = 1/np.sqrt(2)
exact = 2/(pi*g**2)*(rho*g + (1-2*rho**2)*asin(g))
print("1D site R (coin [[1,1],[-1,1]]/sqrt2), N=M-1:\n", np.round(R1[-1], 7), "\n  paper closed form ||f||^2 =", exact, " 2/pi =", 2/pi)
# state return of |0,down>: scalar mu_n = <down|mu_n|down>
for s, name in [(0, "up"), (1, "down")]:
    m = mu1[:, s, s][:, None, None]
    a = first_return(m.copy())
    print("  state return prob of |0,%s> (N=%d): %.7f" % (name, M-1, R_partial(a)[-1][0, 0].real))
# 2D computation with large M
mu = moments(C03, TRI, M=2048)
a = first_return(mu)
Rc = R_partial(a)
for N in [255, 511, 1023, 2047]:
    print("2D C03 N=%d  R diag =" % N, np.round(np.diag(Rc[N]).real, 7), " max offdiag %.1e" % np.abs(Rc[N]-np.diag(np.diag(Rc[N]))).max())
