"""LP check of the lattice-point lemma behind the dyadic counterexample.

K = conv( U_{s=0..r} +-2^{-s} Delta(d,k_s)  U  eps*[-1,1]^d ),  eps = 2^{-(r+1)},  k_{s+1} >= 2 k_s.
Claim: for z in 2^s K cap Z^d (0<=s<=r): either z = +-1_A with |A| = k_s,
or |z^+|_1 <= 2 k_{s-1} and |z^-|_1 <= 2 k_{s-1}  (k_{-1}=0).
The gauge of z is computed by linear programming; z runs over all integer vectors with
entries in [-2^r, 2^r], up to coordinate permutations (K is contained in the unit cube).
Usage: python3 check_dyadic.py d k0 k1 ... kr
"""
import sys, itertools, time
import numpy as np
from scipy.optimize import linprog

d = int(sys.argv[1]); ks = [int(a) for a in sys.argv[2:]]; r = len(ks) - 1
eps = 2.0 ** (-(r + 1))
cols = []
for s, k in enumerate(ks):
    for A in itertools.combinations(range(d), k):
        v = np.zeros(d); v[list(A)] = 2.0 ** (-s)
        cols.append(v); cols.append(-v)
V = np.array(cols).T
nv = V.shape[1]
# variables: nv weights, theta, w (d entries) with |w_i| <= eps*theta ; minimise sum(weights)+theta
c = np.concatenate([np.ones(nv + 1), np.zeros(d)])
Aeq = np.hstack([V, np.zeros((d, 1)), np.eye(d)])
Aub = np.vstack([np.hstack([np.zeros((d, nv)), -eps * np.ones((d, 1)), np.eye(d)]),
                 np.hstack([np.zeros((d, nv)), -eps * np.ones((d, 1)), -np.eye(d)])])
bounds = [(0, None)] * (nv + 1) + [(None, None)] * d

def gauge(z):
    res = linprog(c, A_ub=Aub, b_ub=np.zeros(2 * d), A_eq=Aeq, b_eq=z, bounds=bounds, method="highs")
    return res.fun

t0 = time.time(); viol = 0; n = 0
found = {s: {} for s in range(r + 1)}
M = 2 ** r
for z in itertools.combinations_with_replacement(range(-M, M + 1), d):
    zp = sum(a for a in z if a > 0); zm = -sum(a for a in z if a < 0)
    if zp < zm: continue                       # symmetry z -> -z
    if zp == 0: continue
    if zp + zm > 2 ** r * max(k * 2.0 ** (-s) for s, k in enumerate(ks)) + 1e-9 and max(map(abs, z)) * d < 0:
        continue
    g = gauge(np.array(z, float)); n += 1
    for s in range(r + 1):
        if g <= 2 ** s + 1e-7:
            km = ks[s - 1] if s > 0 else 0
            top = (set(z) <= {0, 1}) and zp == ks[s]
            small = zp <= 2 * km and zm <= 2 * km
            key = "top" if top else ("small" if small else "VIOLATION")
            found[s][key] = found[s].get(key, 0) + 1
            if key == "VIOLATION":
                viol += 1; print("violation", s, z, g)
print(f"d={d} ks={ks} eps={eps}: {n} vectors up to permutation and sign, violations={viol}, time={time.time()-t0:.0f}s")
print("classes found per dyadic scale:", found)
