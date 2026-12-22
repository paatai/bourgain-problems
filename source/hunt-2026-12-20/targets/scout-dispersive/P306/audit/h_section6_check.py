# AI-generated check for AUDIT-PAPER.md (P306), Section 6 of the paper, d = 2, M = S^2.
# For the explicit functions psi_l of Corollary 3 it counts nodal domains on a fine grid and tests
#   (6.3)  |Omega cap B(p(Omega), 1/lambda)| >= c / lambda^2,
#   (6.4)  N_R(f^x) <= N(x) <= N_R(f^x) + beta_R(f^x),
#   the identity  int N(x) dsigma(x) = sigma(ball) * (number of nodal domains).
# A sanity check of the inequalities, not a proof and not a test of the limit. 1 core.
import os
os.environ["OMP_NUM_THREADS"] = "1"
import sys
import numpy as np
from scipy import ndimage

pi = np.pi


def poles(N):
    j = np.arange(1, N + 1)
    t = 2 * ((j * np.sqrt(3.0)) % 1) - 1
    ph = 2 * pi * ((j * np.sqrt(2.0)) % 1)
    return t, ph


def legendre_table(l, t):
    """Orthonormal associated Legendre functions Pbar_{l m}(t), m = 0..l (without the factor (2 pi)^(-1/2))."""
    s = np.sqrt(1 - t * t)
    out = np.empty((l + 1, t.size))
    pmm = np.full(t.size, np.sqrt(0.5))
    for m in range(l + 1):
        if m > 0:
            pmm = pmm * s * np.sqrt((2 * m + 1) / (2.0 * m))
        a, b = np.zeros(t.size), pmm
        for n in range(m + 1, l + 1):
            c1 = np.sqrt((4.0 * n * n - 1) / (n * n - m * m))
            c2 = np.sqrt(((n - 1.0) ** 2 - m * m) / (4.0 * (n - 1) ** 2 - 1))
            a, b = b, c1 * (t * b - c2 * a)
        out[m] = b
    return out


def grid_function(l, N, nth, nph):
    th = (np.arange(nth) + 0.5) * pi / nth
    t, ph = poles(N)
    A = legendre_table(l, np.cos(th))
    B = legendre_table(l, t)
    m = np.arange(l + 1)
    # P_l(<x,y>) = 2/(2l+1) * sum_m (2 - delta_m0) Pbar_lm(x) Pbar_lm(y) cos m(phi - phi_y)
    coef = (B * np.exp(-1j * np.outer(m, ph))).sum(axis=1)
    w = np.where(m == 0, 1.0, 2.0)
    spec = np.zeros((nth, nph // 2 + 1), dtype=complex)
    spec[:, : l + 1] = (A.T * (w * coef)[None, :]) * (2.0 / (2 * l + 1))
    spec[:, 1 : l + 1] *= 0.5
    f = np.fft.irfft(spec * nph, n=nph, axis=1)
    return th, f * np.sqrt((2 * l + 1.0) / N)


def direct(l, N, x):
    t, ph = poles(N)
    Y = np.stack([np.sqrt(1 - t * t) * np.cos(ph), np.sqrt(1 - t * t) * np.sin(ph), t])
    u = x @ Y
    p0, p1 = np.ones_like(u), u
    for n in range(1, l):
        p0, p1 = p1, ((2 * n + 1) * u * p1 - n * p0) / (n + 1)
    return np.sqrt((2 * l + 1.0) / N) * p1.sum(axis=1)


def components(f):
    lp, kp = ndimage.label(f > 0)
    ln, kn = ndimage.label(f < 0)
    lab = np.where(lp > 0, lp, np.where(ln > 0, ln + kp, 0))
    parent = np.arange(kp + kn + 1)

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union_pairs(a, b, ok):
        for i, j in set(zip(a[ok].tolist(), b[ok].tolist())):
            ri, rj = find(i), find(j)
            if ri != rj:
                parent[max(ri, rj)] = min(ri, rj)

    union_pairs(lab[:, 0], lab[:, -1], (f[:, 0] * f[:, -1]) > 0)
    half = f.shape[1] // 2
    for row in (0, -1):
        r = f[row]
        union_pairs(lab[row], np.roll(lab[row], half), r * np.roll(r, half) > 0)
    root = np.array([find(a) for a in range(parent.size)])
    uniq, new = np.unique(root[1:], return_inverse=True)
    table = np.concatenate([[0], new + 1])
    return table[lab], uniq.size


def run(l, N, nth, Rs, nx, rng):
    nph = 2 * nth
    lam = np.sqrt(l * (l + 1.0))
    th, f = grid_function(l, N, nth, nph)
    # test of the grid values against the three term recurrence
    ii, jj = rng.integers(0, nth, 200), rng.integers(0, nph, 200)
    x = np.stack([np.sin(th[ii]) * np.cos(2 * pi * jj / nph), np.sin(th[ii]) * np.sin(2 * pi * jj / nph), np.cos(th[ii])], axis=1)
    err = np.abs(direct(l, N, x) - f[ii, jj]).max()
    lab, K = components(f)
    area = np.repeat((2 * np.sin(th) * np.sin(pi / (2 * nth)) * 2 * pi / nph)[:, None], nph, axis=1)
    idx = np.arange(1, K + 1)
    pix = np.bincount(lab.ravel(), minlength=K + 1)[1:]
    pos = np.array(ndimage.maximum_position(np.abs(f), lab, idx))
    pth, pph = th[pos[:, 0]], 2 * pi * pos[:, 1] / nph
    P = np.stack([np.sin(pth) * np.cos(pph), np.sin(pth) * np.sin(pph), np.cos(pth)], axis=1)
    cosph, sinph = np.cos(2 * pi * np.arange(nph) / nph), np.sin(2 * pi * np.arange(nph) / nph)

    def ball(c, r):
        t0 = np.arccos(np.clip(c[2], -1, 1))
        rows = np.where(np.abs(th - t0) <= r)[0]
        dot = np.sin(th[rows])[:, None] * (c[0] * cosph + c[1] * sinph)[None, :] + (np.cos(th[rows]) * c[2])[:, None]
        return rows, dot > np.cos(r)

    frac = np.empty(K)
    for k in range(K):
        rows, inside = ball(P[k], 1 / lam)
        frac[k] = (area[rows] * (inside & (lab[rows] == k + 1))).sum() * lam ** 2
    print("l=%d N=%d grid %dx%d: max error of f on 200 points %.1e; nodal domains %d; N/(4 pi lambda^2) = %.5f; min lambda^2|Omega cap B(p,1/lambda)| = %.3f (full ball: pi)"
          % (l, N, nth, nph, err, K, K / (4 * pi * lam ** 2), frac.min()))
    circ = np.linspace(0, 2 * pi, 6000, endpoint=False)
    for R in Rs:
        r = R / lam
        bad_low = bad_up = 0
        S = np.zeros(3)
        for _ in range(nx):
            c = rng.normal(size=3)
            c /= np.linalg.norm(c)
            rows, inside = ball(c, r)
            cnt = np.bincount(lab[rows][inside], minlength=K + 1)[1:]
            NR = int(((cnt == pix) & (cnt > 0)).sum())
            Nx = int((P @ c > np.cos(r)).sum())
            e1 = np.cross(c, [1.0, 0, 0] if abs(c[0]) < 0.8 else [0, 1.0, 0])
            e1 /= np.linalg.norm(e1)
            e2 = np.cross(c, e1)
            q = np.cos(r) * c + np.sin(r) * (np.outer(np.cos(circ), e1) + np.outer(np.sin(circ), e2))
            sg = np.sign(direct(l, N, q))
            beta = max(1, int((sg != np.roll(sg, 1)).sum()))
            bad_low += NR > Nx
            bad_up += Nx > NR + beta
            S += [NR, Nx, beta]
        S /= nx
        br = 2 * pi * (1 - np.cos(r)) * lam ** 2
        print("   R=%4.1f: means over %d random x, divided by |B_R|: N_R %.5f, N(x) %.5f, N_R+beta_R %.5f; exact mean of N(x) %.5f; violations of (6.4): %d lower, %d upper"
              % (R, nx, S[0] / br, S[1] / br, (S[0] + S[2]) / br, K / (4 * pi * lam ** 2), bad_low, bad_up))
    sys.stdout.flush()


if __name__ == "__main__":
    rng = np.random.default_rng(20261222)
    for l, N, nth in ((40, 13, 1500), (100, 21, 2400)):
        run(l, N, nth, (5.0, 10.0, 20.0, 30.0), 300, rng)
