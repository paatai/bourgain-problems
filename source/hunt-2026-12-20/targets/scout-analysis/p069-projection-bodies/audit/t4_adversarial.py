# Audit of P069, two hostile tests with the geometric map of t3_dynamics_geometry.py.
# Part A (truncated functional I_M, the one used in the proof): search for bodies K near C, in John position, with
#   I_M(Phi K) < (11/10) I_M(K).  For M = 4 the limiting lower bound (from (4.1)) is already 1.2117 > 11/10, so the
#   statement of Lemma 5 can be attacked with M = 4 although the proof takes a much larger M.
#   Bodies: conv of random discs = C with random conical cuts and random displacements of the vertices, size A.
# Part B (untruncated functional F = int sqrt(rz) dS_K of Section 9): is it true that F grows by 1.352 in each step
#   "as long as the body is close to C"?  Test: cylinder with two shallow cones of relative height A, A -> 0.
import numpy as np, sys
from t3_dynamics_geometry import *
rng = np.random.default_rng(20261222)
def Hof(rho, zet): return np.max(np.outer(SS, rho)+np.outer(CC, zet), axis=1)
def cut(poly, s, c, h):
    """intersect the polygon (list of (rho,zeta), from the axis to the equator) with rho*s+zeta*c <= h"""
    out = []
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i+1) % n]
        fp, fq = p[0]*s+p[1]*c-h, q[0]*s+q[1]*c-h
        if fp <= 0: out.append(p)
        if (fp < 0 < fq) or (fq < 0 < fp):
            l = fp/(fp-fq); out.append((p[0]+l*(q[0]-p[0]), p[1]+l*(q[1]-p[1])))
    return out
def randbody(A):
    poly = [(LD(0), LD(0)), (LD(0), h0), (LD(1), h0), (LD(1), LD(0))]
    for _ in range(rng.integers(1, 7)):
        t = LD(rng.uniform(-9, 9)); s, c = sc(t)
        poly = cut(poly, s, c, (s+h0*c) - A*LD(rng.uniform(0, 1))**2*min(s, c))
    P_ = np.array(poly, dtype=LD)
    if rng.random() < 0.5:
        P_ = P_*(1+A*rng.uniform(-1, 1, P_.shape).astype(LD)*LD(rng.choice([1, 0.1, 0.01])))
    rho, zet = np.maximum(P_[:, 0], 0), np.maximum(P_[:, 1], 0)
    for _ in range(4):
        a, b = john(Hof(rho, zet)); rho, zet = rho/a, zet*h0/b
    return Hof(rho, zet)
C0 = SS+h0*CC
def Iabs(H, M):
    ww, _, _ = surf(H); return float(np.sum(np.abs(ww)*np.sqrt(S*Cc)*np.maximum(M*M-(tg-d/2)**2, 0)))
Ms = (4, 6)
noise = {M: max(Iabs(C0, LD(M)), Iabs(Phi(C0)[0], LD(M))) for M in Ms}
print("Part A.  limiting lower bounds: M=4: 1.2117, M=6: 1.2610; required by Lemma 5: 1.1")
for A, n in ((LD('1e-2'), 150), (LD('1e-3'), 150), (LD('1e-4'), 150)):
    mins = {M: 9.0 for M in Ms}; cnt = {M: 0 for M in Ms}; far = 0
    for _ in range(n):
        K = randbody(A); far = max(far, float(np.max(np.abs(K-C0)))); L = K
        for step in range(2):
            L1 = Phi(L)[0]
            for M in Ms:
                i0 = float(I(L, LD(M)))
                if i0 > 1000*noise[M]:
                    cnt[M] += 1; mins[M] = min(mins[M], float(I(L1, LD(M)))/i0)
            L = L1
    print("A=%.0e: %d random bodies, 2 steps each, max |h_K-h_C| = %.1e;  smallest ratio  " % (float(A), n, far), "  ".join("M=%d: %.4f (%d ratios)" % (M, mins[M], cnt[M]) for M in Ms), flush=True)
def F(H):
    ww, _, _ = surf(H); return float(np.sum(ww*np.sqrt(S*Cc)))
print("\nPart B.  F = int sqrt(rz) dS_K (no cut-off), cylinder with shallow cones of relative height A: successive ratios")
for A in ('1e-2', '1e-3', '3e-4', '1e-4', '5e-5'):
    K = np.maximum(C0, h0*(1+LD(A))*CC); f = [F(K)]; dist = []
    for _ in range(8):
        dist.append(float(np.max(np.abs(K-C0)))); K = Phi(K)[0]; f.append(F(K))
    print("A=%s  |h_K-h_C| = %.1e .. %.1e   ratios " % (A, dist[0], max(dist)), " ".join("%.3f" % (f[i+1]/f[i]) for i in range(8)), flush=True)
