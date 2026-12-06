"""Dual certificates for lower bounds on b_0(E) (= gamma_{H_1}(E) of Vymenets).

Lower-bound inequality (self-contained proof in STATUS.md, section 5):
for every real h in H^1 (h, h~ in L^1) and every step function s (constant on each
complementary arc of E, zero on E),
        b_0(E) >= b_2(E) >= inf_c ||s - c||_1 / ( ||h||_1 + ||s - h~||_1 ).

Choice (ABGHV Sublemma 1): h~ = g := cot(t/2) 1_{gam<|t|<bet},  h = -(1/pi) cot(x/2)[L_gam - L_bet],
s := average of g on every complementary arc of E.  For E symmetric under t -> -t, s is odd and
inf_c ||s - c||_1 = ||s||_1.

Families tested (all contain 1 = e^{i0} as an accumulation point, all symmetric):
  grid(N):      E = {1} U {exp(+-i 2^-j (1 + k/N)) : j >= 1, 0 <= k <= N}
  cantor(d,D):  E = {1} U {exp(+-i t) : t in C_j}, C_j = middle-d Cantor set (depth D) on [2^-j, 2^-j+1]
Gaps of grid(N) at distance t from 1 have length <= t/N; porosity ~ 1/(2N).
"""
import sys
import numpy as np
import mpmath as mp
from common import porosity

mp.mp.dps = 40


# ---------- block geometry (positive side, one dyadic block scaled to [1,2]) ----------
def grid_block_gaps(N):
    pts = [mp.mpf(1) + mp.mpf(k) / N for k in range(N + 1)]
    return [(pts[k], pts[k + 1]) for k in range(N)]


def cantor_block_gaps(d, D):
    """complementary intervals inside [1,2] of the depth-D middle-d Cantor set's endpoint set
    (removed middle gaps of generations 0..D-1, plus the 2^D depth-D intervals themselves)."""
    d = mp.mpf(d)
    ivs = [(mp.mpf(1), mp.mpf(2))]
    gaps = []
    for _ in range(D):
        new = []
        for a, b in ivs:
            L = b - a
            l1 = a + L * (1 - d) / 2
            r1 = b - L * (1 - d) / 2
            gaps.append((l1, r1))
            new += [(a, l1), (r1, b)]
        ivs = new
    gaps += ivs  # final generation intervals contain no point of E in their interior
    return gaps


# ---------- exact integrals for the kernel w(t) = cot(t/2) (or its scale-invariant model 2/t) ----------
def gap_error_and_mass(a, b, kernel="cot"):
    """returns ( int_a^b |w - avg w| dt ,  |int_a^b w dt| ) for w = cot(t/2) or 2/t on (a,b), 0<a<b."""
    if kernel == "cot":
        G = lambda t: 2 * mp.log(mp.sin(t / 2))
        inv = lambda m: 2 * mp.acot(m)
    else:
        G = lambda t: 2 * mp.log(t)
        inv = lambda m: 2 / m
    mass = G(b) - G(a)
    m = mass / (b - a)
    ts = inv(m)  # w(ts) = m, w decreasing
    ts = min(max(ts, a), b)
    pos = G(ts) - G(a) - m * (ts - a)  # int (w - m)_+
    return 2 * pos, mass


def scale_invariant_ratio(gaps):
    """e_inf = (step error per dyadic block) / (L^1 mass per block) for w = 2/t on [1,2]."""
    err = mp.mpf(0)
    mass = mp.mpf(0)
    for a, b in gaps:
        e, m = gap_error_and_mass(a, b, kernel="2/t")
        err += e
        mass += m
    return err / mass


# ---------- full finite-J certificate with the true kernel and the true h ----------
def h_L1(gam, bet):
    """||h||_1 over (-pi,pi), h = (1/pi) cot(x/2)[L_gam - L_bet]  (even function)."""
    gam = mp.mpf(gam)
    bet = mp.mpf(bet)

    def f(x):
        L = lambda a: mp.log(abs(mp.sin((x - a) / 2) / mp.sin((x + a) / 2)))
        return abs(mp.cot(x / 2) * (L(gam) - L(bet))) / mp.pi

    # integrate in log scale on (0, pi), breakpoints at gam, bet and geometric points in between
    pts = [mp.mpf(0)]
    lo = gam / mp.mpf(2) ** 30
    pts.append(lo)
    x = lo
    while x < mp.pi:
        x = x * 4
        if x < mp.pi:
            pts.append(x)
    pts += [gam, bet, mp.pi]
    pts = sorted(set(pts))
    tot = mp.mpf(0)
    for u, v in zip(pts[:-1], pts[1:]):
        tot += mp.quad(f, [u, v])
    return 2 * tot


def certificate(block_gaps, J, bet_block=1):
    """E = {1} U symmetric copies of block_gaps scaled to [2^-j, 2^-j+1], j = bet_block .. ;
    gam = 2^-(bet_block+J-1)... we take bet = 2^-(bet_block-1), gam = 2^-(bet_block-1+J).
    returns dict with all norms (K = 1) and the lower bound."""
    bet = mp.mpf(2) ** (-(bet_block - 1))
    gam = bet / mp.mpf(2) ** J
    err = mp.mpf(0)
    s1 = mp.mpf(0)
    for j in range(bet_block, bet_block + J):
        sc = mp.mpf(2) ** (-j)
        for a, b in block_gaps:
            e, m = gap_error_and_mass(a * sc, b * sc, kernel="cot")
            err += e
            s1 += m  # |avg| * length = mass (w > 0 on (0, pi))
    err *= 2
    s1 *= 2
    g1 = 4 * (mp.log(mp.sin(bet / 2)) - mp.log(mp.sin(gam / 2)))
    h1 = h_L1(gam, bet)
    return dict(J=J, gam=gam, bet=bet, g1=g1, s1=s1, err=err, h1=h1, LB=s1 / (h1 + err))


def set_points(block_pts_fn, nblocks):
    th = [0.0]
    for j in range(1, nblocks + 1):
        for p in block_pts_fn():
            t = float(p) * 2.0 ** (-j)
            th += [t, -t]
    return np.unique(np.round(np.array(th), 15))


if __name__ == "__main__":
    out = []
    print("=== geometric grids grid(N): porosity (5-block truncation) and asymptotic certificate ===")
    print(" N   por(E)    log(1/por)  e_inf(=err/mass)   LB_inf=(1-e)/e   LB_inf*por   LB_inf/log(1/por)")
    for N in [2, 4, 8, 16, 32, 64, 128, 256]:
        gaps = grid_block_gaps(N)
        e = scale_invariant_ratio(gaps)
        pts = lambda: [1 + k / N for k in range(N + 1)]
        por, _ = porosity(set_points(pts, 6 if N <= 64 else 4))
        LB = (1 - e) / e
        print(f"{N:4d}  {por:.5f}  {np.log(1/por):8.3f}   {float(e):.6e}     {float(LB):10.3f}   {float(LB)*por:8.4f}   {float(LB)/np.log(1/por):8.3f}")
    print()
    print("=== Cantor-filled blocks cantor(d,D): porosity and asymptotic certificate ===")
    print("  d      D   por(E)    log(1/por)  e_inf           LB_inf      LB_inf*por^2  LB_inf/log(1/por)")
    for d, D in [(0.4, 12), (0.2, 13), (0.1, 14), (0.05, 14), (0.025, 15)]:
        gaps = cantor_block_gaps(d, D)
        e = scale_invariant_ratio(gaps)
        # porosity on a truncation: 3 blocks, Cantor depth min(D, 8)
        Dp = min(D, 8)
        cg = cantor_block_gaps(d, Dp)
        bpts = sorted(set([float(a) for a, b in cg] + [float(b) for a, b in cg]))
        por, _ = porosity(set_points(lambda: bpts, 3))
        LB = (1 - e) / e
        print(f"{d:6.3f} {D:3d}  {por:.5f}  {np.log(1/por):8.3f}   {float(e):.6e}   {float(LB):10.2f}   {float(LB)*por**2:8.4f}   {float(LB)/np.log(1/por):8.2f}")
    sys.stdout.flush()
    print()
    print("=== finite-J certificates, true kernel cot(t/2), true h (grid(16)) ===")
    gaps = grid_block_gaps(16)
    for J in [5, 10, 20, 40, 80, 160]:
        c = certificate(gaps, J)
        print(f"J={J:4d}  ||g||={float(c['g1']):9.3f} ||s||={float(c['s1']):9.3f} ||s-g||={float(c['err']):8.4f} "
              f"||h||={float(c['h1']):7.3f}  LB={float(c['LB']):8.3f}")
