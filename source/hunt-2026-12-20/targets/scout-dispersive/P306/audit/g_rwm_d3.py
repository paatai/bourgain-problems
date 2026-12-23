# Referee's independent numerical check of Theorem 1 / Proposition 5 (P306) for d = 3.  Evidence, not proof.
# On S^3: M_l = (l+1)^2, p_l(cos th) = sin((l+1)th)/((l+1) sin th), so M_l^{1/2} p_l = sin(lambda th)/sin th, lambda = l+1, A_3 = 1,
# and the limit field has covariance sin|z|/|z|.  Frame: x -> (xi, xj, xk) (quaternions), smooth on all of S^3.
# emp = mean of exp(i sum t_a psi^x(z_a)) over x in a base region; prop5 = mean of prod_j J_0(b_j(x)); Gauss = the random wave model.
import sys, time
import numpy as np
from math import pi, sqrt
from scipy.special import j0
np.seterr(all='ignore'); rng = np.random.default_rng(3063); T0 = time.time()
I = np.array([[0,-1,0,0],[1,0,0,0],[0,0,0,1],[0,0,-1,0]], float); J = np.array([[0,0,-1,0],[0,0,0,-1],[1,0,0,0],[0,1,0,0]], float); K = np.array([[0,0,0,-1],[0,0,1,0],[0,-1,0,0],[1,0,0,0]], float)
E = [I, J, K]
for a in E:
    assert np.allclose(a.T, -a) and np.allclose(a@a, -np.eye(4))
assert np.allclose(I@J+J@I, 0) and np.allclose(I@K+K@I, 0) and np.allclose(J@K+K@J, 0)
def zon(lam, X, Y):
    t = X@Y.T; near = np.sqrt(np.maximum(0, 2-2*np.abs(t))); a = 2*np.arcsin(np.minimum(1, near/2)); a = np.maximum(a, 1e-13)
    sg = np.where(t < 0, (-1.0)**(lam-1), 1.0); return sg*np.sin(lam*a)/np.sin(a)
def psi(lam, X, Y, c):
    out = np.empty(len(X)); B = max(1, 4000000//len(Y))
    for i in range(0, len(X), B): out[i:i+B] = zon(lam, X[i:i+B], Y)@c
    return out
def shift(X, z, lam):
    r = np.linalg.norm(z)
    if r == 0: return X
    w = sum(z[m]*(X@E[m].T) for m in range(3))/r; return np.cos(r/lam)*X+np.sin(r/lam)*w
def prop5(X, Y, c, Z, tests):
    out = np.empty((len(tests), len(X))); B = max(1, 1500000//len(Y))
    for i in range(0, len(X), B):
        x = X[i:i+B]; t = x@Y.T; s = np.sqrt(np.maximum(1e-30, 1-t*t)); om = [((x@E[m].T)@Y.T)/s for m in range(3)]
        ex = [np.exp(1j*sum(z[m]*om[m] for m in range(3))) for z in Z]
        for k, tt in enumerate(tests): out[k, i:i+B] = np.prod(j0(np.abs(c)/s*np.abs(sum(a*e for a, e in zip(tt, ex)))), axis=1)
    return out
def whole(n): x = rng.normal(size=(n, 4)); return x/np.linalg.norm(x, axis=1)[:, None]
def region(n, f):
    out = []; m = 0
    while m < n: x = whole(400000); x = x[f(x)]; out.append(x); m += len(x)
    return np.concatenate(out)[:n]
Z = [np.zeros(3), np.array([1.5, 0, 0]), np.array([0, 2.0, 1.0])]; tests = [(1, 0, 0), (2, 0, 0), (1, 1, 0), (1, -1, 0), (1, 1, 1)]
C = lambda r: 1.0 if r == 0 else np.sin(r)/r
gauss = [np.exp(-.5*sum(t[a]*t[b]*C(np.linalg.norm(Z[a]-Z[b])) for a in range(3) for b in range(3))) for t in tests]
n = 120000
for N in (10, 100):
    Y = whole(N); c = np.full(N, 1/sqrt(N)); nrm = np.linalg.svd(Y[:3])[2][3]                    # nrm: normal of the great 2-sphere through y_1,y_2,y_3
    regs = [("whole sphere", whole(n)), ("ball r=0.35 about y_1", region(n, lambda x: x@Y[0] > np.cos(.35))), ("ball r=0.35 about -y_2", region(n, lambda x: x@Y[1] < -np.cos(.35))),
            ("|<x,n>|<0.03, great 2-sphere y_1y_2y_3", region(n, lambda x: abs(x@nrm) < .03))]
    for name, X in regs:
        p = prop5(X, Y, c, Z, tests).mean(1); row = []
        for lam in (1001, 10001, 100001, 1000001):
            P = [psi(lam, shift(X, z, lam), Y, c) for z in Z]
            row.append(max(abs(np.mean(np.exp(1j*sum(a*q for a, q in zip(t, P))))-pp) for t, pp in zip(tests, p)))
        print("N=%3d %-42s sup over 5 tests |emp-prop5|, l=10^3..10^6: %s  (se %.4f) | |prop5-Gauss| %.4f" % (N, name, ' '.join("%.4f" % v for v in row), 1/sqrt(n)*.6, max(abs(a-b) for a, b in zip(p, gauss)))); sys.stdout.flush()
print("total %.0f s" % (time.time()-T0))
