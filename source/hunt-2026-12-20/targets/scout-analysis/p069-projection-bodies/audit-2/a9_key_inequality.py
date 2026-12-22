# AUDIT-2, section "Final paper" (AI-generated referee code).
# Test of Lemma 7 and Proposition 9 of the paper in their present form, many n = m+1.
#  (A) Lemma 7(a): R_M(t) = min_zeta (int_D |xi_M + zeta| dy - t zeta) + gamma b, against the radius of the section of Pi M at height t
#      obtained from boundary points of Pi M (gradient of the support function, by central differences).
#  (B) (4.1) for K = B (every ellipsoid in S_1 is a Delta-image of B): int R_M R_B^{m-1} dt >= (c/kappa_m)|M|, c = kappa_m^{m+1}.
#  (C) (4.1) with K = C (cylinder, flat top) and M = double cone: must fail; Remark 11 for n = 3: 32 against 32 pi/3.
#  (D) Lemma 8(b) and Proposition 12: face radius / half-height of Pi^2 K against gamma r_0^m/a and the shadow comparison, for random K with a flat top.
import numpy as np, time
from math import pi, exp, sqrt, log
from scipy.special import gammaln
import a8_repelling as A8
from a8_repelling import g, EU, Body
rng = np.random.default_rng(69)
t0 = time.time()
def kap(d): return exp(d / 2 * log(pi) - gammaln(d / 2 + 1))

def H(m, M, z):
    """(1/kappa_m) int_D |xi_M + zeta| dy + (gamma/kappa_m) b, zeta = z >= 0"""
    z = np.asarray(z, float); out = np.full_like(z, m * EU(m) * M.b)
    for a, p in zip(M.a, M.p):
        with np.errstate(divide='ignore'):
            out += a * np.where(z > 0, z * g(m, np.where(z > 0, p / np.where(z > 0, z, 1), 1)), p * EU(m))
    return out
def vol(m, M):      # |M| / kappa_m = 2 b + 2 int p r^m dr, r = v^{1/m}
    v = np.concatenate([[0], np.cumsum(M.a)]); e = (m + 1) / m
    return 2 * M.b + 2 / (m + 1) * np.sum(M.p * np.diff(v ** e))
def R_of(m, M, t, J=6000):
    """R_M(t) / kappa_m by Lemma 7(a), t in units of kappa_m, 0 <= t < 1"""
    P = M.p.max(); z = np.concatenate([[0], np.exp(np.linspace(log(1e-7 * P), log(P * 1.0000001), J))]); h = H(m, M, z)
    out = np.empty_like(t)
    for i in range(0, len(t), 200): out[i:i + 200] = np.min(h[None, :] - np.outer(t[i:i + 200], z), axis=1)
    return out

def partA():
    print("(A) Lemma 7(a) against boundary points of Pi M: largest relative difference")
    for m in (2, 3, 5, 9, 19, 49):
        md = 0
        for k in range(12):
            M = A8.rand_body(m, k); P = M.p.max(); z = np.exp(np.linspace(log(1e-3 * P), log(.98 * P), 60)); e = 1e-5 * z
            dh = (H(m, M, z + e) - H(m, M, z - e)) / (2 * e); t = dh; rad = H(m, M, z) - z * dh          # boundary point (rad, t) with normal (e, zeta)
            ok = t < .999999
            md = max(md, np.max(np.abs(R_of(m, M, t[ok]) / rad[ok] - 1)))
        print(f"  n={m+1:3d}: {md:.1e}")
def partB():
    print("(B) (4.1) with K = B: smallest left/right over random M; value for M = B")
    x, wt = np.polynomial.legendre.leggauss(400); th = (x + 1) * pi / 4; w = wt * pi / 4
    for m in (2, 3, 4, 7, 12, 19, 29, 49, 99):
        t = np.sin(th); W = 2 * w * np.cos(th) ** m          # int_{-1}^1 F(t) (1-t^2)^{(m-1)/2} dt, t = sin(th)
        best = np.inf
        for k in range(250):
            M = A8.rand_body(m, k); L = np.sum(W * R_of(m, M, t, 2500)); best = min(best, L / vol(m, M))
        # M = B: rings with v = r^m, exact slopes r/sqrt(1-r^2), polygon with N vertices
        N = 1500; al = np.linspace(0, pi / 2, N + 1); r = np.sin(al); zz = np.cos(al); v = r ** m
        p = -np.diff(zz) / np.diff(r); Bd = Body(m, np.diff(v), p, 0.0); LB = np.sum(W * R_of(m, Bd, t, 1500)) / vol(m, Bd)
        print(f"  n={m+1:3d}: min over 250 bodies {best:.9f}; M = inscribed polygon ball: {LB:.9f}   [{time.time()-t0:.0f}s]")
def partC():
    print("(C) K = C, M = double cone: left/right of (4.1)")
    for m in (2, 3, 5, 9):
        t = (np.arange(4000) + .5) / 4000; M = Body(m, [1.0], [1.0], 0.0); gam = m * EU(m)
        # units: kappa_m = 1.  R_C = gam, Pi C = Delta(gam, 1) C, c = |Pi C|/|C| = gam^m ; left = 2 int R_M gam^{m-1}, right = gam^m |M|
        L = 2 * np.mean(R_of(m, M, t)) * gam ** (m - 1); Rr = gam ** m * vol(m, M); print(f"  n={m+1}: {L/Rr:.6f}" + ("   (3/pi = %.6f)" % (3 / pi) if m == 2 else "   (8/9 = %.6f)" % (8 / 9) if m == 3 else ""))
def partD():
    print("(D) flat tops: [face radius / half-height of Pi^2 K] / [gamma r_0^m / a] from tangent polygons, and a/(gamma r_0^{m-1} f(0)) (must be > 1 unless K is a cylinder)")
    for m in (2, 3, 5, 9):
        md = 0; mn = np.inf
        for k in range(40):
            r0 = rng.uniform(.3, .98); v0 = r0 ** m; N = int(rng.integers(1, 5)); vv = np.sort(rng.uniform(v0, 1, N - 1)); v = np.concatenate([[0, v0], vv, [1]])
            p = np.concatenate([[0], np.sort(10 ** rng.uniform(-1, 1, N))]); b = rng.choice([0, rng.random()]); K = Body(m, np.diff(v), p, b)
            r = v ** (1 / m); f0 = b + np.sum(p * np.diff(r)); a = m * EU(m) * K.w()                 # units kappa_m = 1
            s = np.exp(np.linspace(log(1e-5), log(1e8), 9000)); L = K.Pi(slopes=s / a)                # Pi K, base radius 1, half-height 1; true base radius a
            # flat top of Pi^2 K = lateral part of Pi K (Lemma 6 applied to L): radius gamma * belt * ..., half-height = (n-1)-volume of the base
            face = m * EU(m) * L.b; half = 1.0                                                        # for L with base radius 1 (unit kappa_m)
            # undo the scaling of L: base radius a  ->  face radius gamma b_L a^{m-1}, half-height a^m
            q1 = face * a ** (m - 1) / a ** m; q2 = m * EU(m) * r0 ** m / a
            md = max(md, abs(q1 / q2 - 1)); mn = min(mn, a / (m * EU(m) * r0 ** (m - 1) * f0))
        print(f"  n={m+1}: largest |ratio - 1| = {md:.1e};  smallest a/(gamma r_0^(m-1) f(0)) = {mn:.4f}")
if __name__ == "__main__":
    partA(); partB(); partC(); partD()
