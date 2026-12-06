"""b_0(E_n), E_n = n-th roots of unity (Vymenets 1995, Thm 2: b_0(E_n) ~ log n).

Finite-dimensional formulation (via b_0 = b_2, ABGHV section 2, and the A-reformulation 1.4.5):
  b_0(E_n) = max_{y in V_n} P_n(y),   V_n = {y in R^n : |y_k| <= 1, sum y_k = 0},
  P_n(y)   = min { max(||phi||_inf, ||phi~||_inf) : phi in A, mean of phi~ on arc_k = y_k for all k },
  arc_k = (2 pi k/n, 2 pi (k+1)/n).  P_n is a norm, so the max is attained at a vertex of V_n
  (all y_k = +-1, n/2 of each sign, for n even).
Computed here:
  (1) LB_cert(n): rigorous lower bound from the dual certificate (truncated cot kernel, cf. certificate.py);
  (2) UB_lin(n):  upper bound from the rotation-equivariant linear extension g = sum_k y_k psi(x - 2 pi k/n),
                  phi = -g~  (Vymenets' construction); exact operator norm
                  max( max psi , sup_x min_c sum_k |psi~(x - 2 pi k/n) - c| ), best over a bump family;
  (3) P_n(two-block y) by LP (y = +1 on arcs in (0,pi), -1 on arcs in (pi,2pi)), symmetry-reduced
      (phi even, phi~ odd, only odd frequencies). Grid/truncation make (3) an estimate, not a bound.
"""
import sys
import numpy as np
import mpmath as mp
from scipy.optimize import linprog
from certificate import gap_error_and_mass, h_L1

mp.mp.dps = 30


def lb_cert(n, gam, bet):
    """certificate with g = cot(t/2) 1_{gam<|t|<bet}; E_n symmetric about 0 (0 is a root)."""
    step = 2 * mp.pi / n
    err = mp.mpf(0)
    s1 = mp.mpf(0)
    k = 0
    while k * step < bet:
        a, b = k * step, (k + 1) * step
        lo, hi = max(a, gam), min(b, bet)
        if hi > lo:
            # int over gap of |g - avg|, g = cot on (lo,hi), 0 elsewhere in (a,b)
            G = lambda t: 2 * mp.log(mp.sin(t / 2))
            mass = G(hi) - G(lo)
            m = mass / (b - a)
            ts = 2 * mp.acot(m)
            pos = mp.mpf(0)
            if ts > lo:
                tt = min(ts, hi)
                pos = G(tt) - G(lo) - m * (tt - lo)
            err += 2 * pos
            s1 += mass
        k += 1
    err *= 2
    s1 *= 2
    h1 = h_L1(gam, bet)
    return float(s1 / (h1 + err))


def best_lb_cert(n):
    best = (0, None)
    step = 2 * np.pi / n
    for gk in [0.5, 1, 2, 4]:
        for bet in [0.5, 1.0, 1.5, 2.0, 2.5]:
            gam = gk * step
            if gam >= bet / 2:
                continue
            v = lb_cert(n, mp.mpf(gam), mp.mpf(bet))
            if v > best[0]:
                best = (v, (gk, bet))
    return best


def ub_lin(n, width, shape, R=64):
    """psi supported in the middle `width` fraction of arc_0, mean 1 on arc_0."""
    M = R * n
    x = 2 * np.pi * np.arange(M) / M
    u = x / (2 * np.pi / n)  # arc-0 coordinate in [0, n)
    w0, w1 = 0.5 - width / 2, 0.5 + width / 2
    v = np.clip((u - w0) / (w1 - w0), 0, 1) * ((u >= w0) & (u <= w1))
    if shape == "cos2":
        psi = np.where((u >= w0) & (u <= w1), np.sin(np.pi * v) ** 2, 0.0)
    else:  # trapezoid with ramps 1/4 of support
        psi = np.where((u >= w0) & (u <= w1), np.minimum(1, np.minimum(4 * v, 4 * (1 - v))), 0.0)
    psi = psi / (psi[u < 1].mean())  # mean over arc_0 equals 1
    c = np.fft.fft(psi)
    k = np.fft.fftfreq(M, d=1.0 / M)
    pt = np.real(np.fft.ifft(-1j * np.sign(k) * c))
    worst = 0.0
    for i in range(R):  # x in arc_0 by equivariance
        vals = pt[(i + R * np.arange(n)) % M]  # psi~(x + 2 pi k/n) over all shifts
        med = np.median(vals)
        worst = max(worst, np.sum(np.abs(vals - med)))
    return max(psi.max(), worst)


def best_ub_lin(n):
    best = (np.inf, None)
    for shape in ["cos2", "trap"]:
        for width in [0.5, 0.7, 0.85, 1.0]:
            v = ub_lin(n, width, shape)
            if v < best[0]:
                best = (v, (shape, width))
    return best


def lp_two_block(n, Mfac=8, Gfac=16):
    assert n % 4 == 0
    M = Mfac * n
    ms = np.arange(1, M + 1, 2)
    G = Gfac * n
    xg = (np.arange(G) + 0.5) * (np.pi / 2) / G
    C = np.cos(np.outer(xg, ms))
    S = np.sin(np.outer(xg, ms))
    # arc means of sum a_m sin(m x) on arcs k = 0..n/4-1 equal +1
    ks = np.arange(n // 4)
    a0 = 2 * np.pi * ks / n
    a1 = 2 * np.pi * (ks + 1) / n
    Aeq = (n / (2 * np.pi)) * (np.cos(np.outer(a0, ms)) - np.cos(np.outer(a1, ms))) / ms
    beq = np.ones(n // 4)
    nv = len(ms) + 1
    ones = np.ones((G, 1))
    Aub = np.vstack([np.hstack([C, -ones]), np.hstack([-C, -ones]), np.hstack([S, -ones]), np.hstack([-S, -ones])])
    bub = np.zeros(4 * G)
    cost = np.zeros(nv)
    cost[-1] = 1
    res = linprog(cost, A_ub=Aub, b_ub=bub, A_eq=np.hstack([Aeq, np.zeros((n // 4, 1))]), b_eq=beq,
                  bounds=[(None, None)] * nv, method="highs")
    return res.fun if res.status == 0 else np.nan


if __name__ == "__main__":
    print(" n    LB_cert  (params)        LP(two-block)   UB_lin  (params)        log n")
    for n in [8, 16, 32, 64, 128, 256, 512]:
        lb, lbp = best_lb_cert(n)
        ub, ubp = best_ub_lin(n)
        lp = lp_two_block(n) if n <= 128 else float("nan")
        print(f"{n:4d}  {lb:7.3f}  {str(lbp):14s}  {lp:9.4f}      {ub:7.3f}  {str(ubp):18s} {np.log(n):6.3f}")
        sys.stdout.flush()
