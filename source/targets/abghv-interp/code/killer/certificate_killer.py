"""KILLER check (e): independent recomputation of the Lemma-1 certificates for Families A and B.

Certificate: g = cot(t/2) 1_{gamma<|t|<1} = h~, s = average of g on each complementary arc,
  b_0(E) >= ||s||_1 / (||h||_1 + ||s-g||_1)     (s odd => inf_c ||s-c||_1 = ||s||_1 = ||g||_1).
Per complementary arc [a,b] (g monotone there) the exact L^1 deviation is
  MAD = int_a^b |g - avg| = 2 [ (Gf(t*) - Gf(a)) - avg (t* - a) ],  g(t*) = avg   (g decreasing),
with Gf an antiderivative of g.  Half-range bound: MAD <= (b-a)/2 * (g(a) - g(b)).

Scale-invariant limit (J -> infinity): blocks 2^-j [1,2], kernel cot(t/2) dt -> (2/tau) dtau, so
  lim_J LB(J) = (per-block mass) / (per-block MAD) = 2 log 2 / e_block   (per side).
Everything in mpmath (dps 40) to avoid cancellation in the tiny MADs.
"""
import mpmath as mp
import sys

mp.mp.dps = 40
LOG2 = mp.log(2)


# ---- kernels: (g, antiderivative, inverse) ----
def k_cot():
    return (lambda t: mp.cot(t / 2), lambda t: 2 * mp.log(mp.sin(t / 2)), lambda y: 2 * mp.acot(y))


def k_inv():
    return (lambda t: 2 / t, lambda t: 2 * mp.log(t), lambda y: 2 / y)


def mad(a, b, ker):
    g, Gf, ginv = ker
    avg = (Gf(b) - Gf(a)) / (b - a)
    ts = ginv(avg)
    assert a < ts < b
    return 2 * ((Gf(ts) - Gf(a)) - avg * (ts - a)), Gf(b) - Gf(a)


def halfrange(a, b, ker):
    g = ker[0]
    return (b - a) / 2 * (g(a) - g(b))


# ---- Family A ----
def famA_block(N, j, ker):
    """positive side of block j: points 2^-j (1 + k/N); returns (mass, MAD, halfrange)."""
    sc = mp.mpf(2) ** (-j)
    pts = [sc * (1 + mp.mpf(k) / N) for k in range(N + 1)]
    M = E = H = mp.mpf(0)
    for a, b in zip(pts[:-1], pts[1:]):
        e, m = mad(a, b, ker)
        M += m
        E += e
        H += halfrange(a, b, ker)
    return M, E, H


# ---- Family B ----
def cantor_gaps(delta, mmax, lo=mp.mpf(1), hi=mp.mpf(2)):
    """gaps (a,b) of the middle-delta Cantor set in [lo,hi] up to generation mmax, plus the
    half-range tail bound for generations > mmax (valid for kernels with |g'| <= 2/a^2, a >= lo)."""
    ints = [(lo, hi)]
    gaps = []
    for m in range(mmax + 1):
        new = []
        for a, b in ints:
            L = b - a
            c1 = a + L * (1 - delta) / 2
            c2 = b - L * (1 - delta) / 2
            gaps.append((c1, c2))
            new += [(a, c1), (c2, b)]
        ints = new
    return gaps, ints


def famB_block_scaleinv(delta, mmax):
    ker = k_inv()
    gaps, ints = cantor_gaps(delta, mmax)
    E = H = mp.mpf(0)
    for a, b in gaps:
        e, _ = mad(a, b, ker)
        E += e
        H += halfrange(a, b, ker)
    # tail: gaps of generation > mmax lie inside the remaining intervals [a,b] (a>=1);
    # each such gap (c,d) has MAD <= (d-c)^2/(c d) <= (d-c)^2, and sum over gen m' of 2^{m'} (delta l_{m'})^2
    l = (1 - delta) / 2
    tail = mp.mpf(0)
    for mp_ in range(mmax + 1, mmax + 200):
        tail += 2 ** mp_ * (delta * l ** mp_) ** 2
    return 2 * LOG2, E, H, tail


if __name__ == "__main__":
    out = sys.stdout
    print("=== Family A, scale-invariant limit (per side per block): mass 2log2, exact MAD and half-range ===")
    print("   N   e_inf/mass        LB_inf=mass/MAD    LB_inf/(8N log2)   LB_halfrange   /(4N log2)   LB_inf*por(=1/(4N+2))")
    ker = k_inv()
    for N in [1, 2, 3, 4, 8, 16, 32, 64, 128, 256, 512]:
        pts = [1 + mp.mpf(k) / N for k in range(N + 1)]
        E = H = mp.mpf(0)
        for a, b in zip(pts[:-1], pts[1:]):
            e, _ = mad(a, b, ker)
            E += e
            H += halfrange(a, b, ker)
        lb = 2 * LOG2 / E
        lbh = 2 * LOG2 / H
        print(f"{N:5d}  {mp.nstr(E / (2 * LOG2), 6):>12s}  {mp.nstr(lb, 10):>16s}  {mp.nstr(lb / (8 * N * LOG2), 8):>14s}"
              f"  {mp.nstr(lbh, 8):>12s}  {mp.nstr(lbh / (4 * N * LOG2), 6):>8s}  {mp.nstr(lb / (4 * N + 2), 6):>8s}")
        out.flush()

    print("\n=== Family A, finite J with the true kernel cot(t/2) and the true h (beta=1, gamma=2^-J) ===")
    from h_norm import hnorm
    for N in [4, 16]:
        print(f" N={N}:   J   ||g||_1      ||s-g||_1    ||h||_1      LB(J)")
        kc = k_cot()
        cum_m = cum_e = mp.mpf(0)
        blocks = {}
        Jmax = 160
        for j in range(1, Jmax + 1):
            m, e, _ = famA_block(N, j, kc)
            cum_m += 2 * m
            cum_e += 2 * e
            if j in (5, 10, 20, 40, 80, 160):
                hn, _ = hnorm(mp.mpf(2) ** (-j))
                print(f"       {j:4d}  {mp.nstr(cum_m, 8):>10s}  {mp.nstr(cum_e, 8):>10s}  {mp.nstr(hn, 8):>10s}  {mp.nstr(cum_m / (hn + cum_e), 8):>10s}")
                out.flush()
        # check of the closed form of ||g||_1
        print(f"       check ||g||_1(J={Jmax}) closed form 4 log(sin(1/2)/sin(2^-{Jmax+1})) =",
              mp.nstr(4 * mp.log(mp.sin(mp.mpf(1) / 2) / mp.sin(mp.mpf(2) ** (-Jmax - 1))), 10))

    print("\n=== Family B, scale-invariant limit: mass 2log2 per side per block ===")
    print("  delta   mmax   sum MAD         tail bound     LB_inf (rigorous-numeric)  LB*delta^2   LB*por^2 (por=delta/6)  halfrange-LB  log2/delta^2")
    for delta in ["0.5", "0.4", "0.2", "0.1", "0.05", "0.025", "0.0125"]:
        d = mp.mpf(delta)
        mmax = 13
        mass, E, H, tail = famB_block_scaleinv(d, mmax)
        lb = mass / (E + tail)
        lbh = mass / (H + tail)
        print(f"  {delta:>6s}  {mmax:4d}  {mp.nstr(E, 8):>12s}  {mp.nstr(tail, 3):>10s}  {mp.nstr(lb, 10):>14s}"
              f"  {mp.nstr(lb * d ** 2, 6):>10s}  {mp.nstr(lb * d ** 2 / 36, 6):>10s}  {mp.nstr(lbh, 8):>10s}  {mp.nstr(LOG2 / d ** 2, 8):>10s}")
        out.flush()
