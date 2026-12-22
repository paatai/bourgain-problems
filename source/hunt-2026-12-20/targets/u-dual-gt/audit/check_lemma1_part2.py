#!/usr/bin/env python3
"""Numerical check of Lemma 1 of CONSTRUCTOR-2.md (audit, not a proof).

J and P are built literally from their definitions:
  phi_l(z) = (1/n) z^{(2l+1)n} F_n(z conj(z_l)),  (Jf)(z) = sum_l phi_l(z) f_l(z^M),
  (Pg)_i(w) = (1/M) sum_{z^M = w} g(z) V(z_i conj(z)),  V = 2 F_{2N} - F_N,  N = 2n^2,  M = 4N.
Checked: properties (1), (2), (3), (5) of phi_l; PJ = I; the identity S_K(Pg)_i = (P S_L g)_i, L = KM + M/2;
||Jf||_U <= 3 max ||f_l||_U and max ||(Pg)_i||_U <= 3 ||g||_U on random and on extremal-looking data.
P is evaluated from its definition as a sum over the M-th roots, independently of formula (6).
Suprema over the circle are taken on a grid, so the printed ratios are slightly too small, never too large.
"""
import numpy as np

rng = np.random.default_rng(20261222)


def fejer_coeffs(m):
    k = np.arange(-(m - 1), m)
    return k, 1 - np.abs(k) / m


def u_norm(c, grid):
    """sup over all partial sums and over a grid of |S_j f|; c[k] = k-th coefficient."""
    c = np.asarray(c, dtype=complex)
    th = 2 * np.pi * np.arange(grid) / grid
    best = 0.0
    for start in range(0, grid, 4096):
        t = th[start:start + 4096]
        s = np.zeros(len(t), dtype=complex)
        z = np.exp(1j * t)
        zk = np.ones(len(t), dtype=complex)
        for k in range(len(c)):
            if c[k] != 0:
                s = s + c[k] * zk
                best = max(best, np.abs(s).max())
            zk = zk * z
            if k % 256 == 255:
                zk = np.exp(1j * (k + 1) * t)
    return best


def build(n):
    N = 2 * n * n
    M = 4 * N
    zl = np.exp(2j * np.pi * np.arange(n) / n)
    k, fk = fejer_coeffs(n)
    phi = np.zeros((n, N), dtype=complex)
    for l in range(n):
        phi[l, (2 * l + 1) * n + k] = fk * np.conj(zl[l]) ** k / n
    return N, M, zl, phi


def J(f, M, phi):
    n, d = f.shape
    out = np.zeros(d * M, dtype=complex)
    for k in range(d):
        out[k * M:k * M + phi.shape[1]] += f[:, k] @ phi
    return out


def V_values(N, x):
    """V at points x of the circle (x = exp(i t)), from the closed formula of the Fejer kernel."""
    def F(m):
        s = np.where(np.abs(x - 1) < 1e-13, m, (x ** m - 1) / np.where(np.abs(x - 1) < 1e-13, 1, x - 1))
        return np.abs(s) ** 2 / m
    return 2 * F(2 * N) - F(N)


def P(g, n, N, M, zl, Kmax):
    """coefficients 0..Kmax-1 and also the negative ones of (Pg)_i, from values on the M-th roots."""
    W = 2 * Kmax + 2
    R = W * M
    c = np.zeros(R, dtype=complex)
    c[:len(g)] = g
    vals = np.fft.ifft(c) * R
    x = np.exp(2j * np.pi * np.arange(R) / R)
    res = []
    for i in range(n):
        h = vals * V_values(N, zl[i] * np.conj(x))
        s = h.reshape(M, W).sum(0) / M
        a = np.fft.fft(s) / W
        res.append(a)
    return np.array(res), W


def main():
    for n in (2, 3, 4, 5):
        N, M, zl, phi = build(n)
        grid = 1 << 14
        x = np.exp(2j * np.pi * np.arange(grid) / grid)
        vals = np.array([np.fft.ifft(np.concatenate([p, np.zeros(grid - N)])) * grid for p in phi])
        e1 = np.abs(np.abs(vals).sum(0) - 1).max()
        e2 = max(abs(np.polyval(phi[l][::-1], zl[i]) - (l == i)) for l in range(n) for i in range(n))
        supp = [(np.nonzero(np.abs(p) > 1e-15)[0].min(), np.nonzero(np.abs(p) > 1e-15)[0].max()) for p in phi]
        ok3 = all(a == 2 * l * n + 1 and b == (2 * l + 2) * n - 1 for l, (a, b) in enumerate(supp))
        r5 = 0.0
        for _ in range(60):
            a = np.exp(2j * np.pi * rng.random(n)) if _ % 2 else rng.choice([-1, 1], n)
            r5 = max(r5, u_norm(a @ phi, 4096))
        rJ = rP = eI = eS = eneg = 0.0
        for trial in range(12):
            d = [3, 6, 10][trial % 3]
            f = rng.normal(size=(n, d)) + 1j * rng.normal(size=(n, d))
            if trial % 2:
                k = np.arange(d) - (d - 1) / 2
                hk = np.where(k == 0, 0, 1 / np.where(k == 0, 1, k))
                f = hk[None, :] * np.exp(2j * np.pi * rng.random((n, 1)) * np.arange(d)[None, :])
            nf = max(u_norm(fl, 2048) for fl in f)
            g = J(f, M, phi)
            rJ = max(rJ, u_norm(g, 8 * d * M if d * M < 3000 else 4 * d * M) / nf)
            a, W = P(g, n, N, M, zl, d)
            full = np.zeros((n, W), dtype=complex)
            full[:, :d] = f
            eI = max(eI, np.abs(a - full).max())
            h = rng.normal(size=d * M) + 1j * rng.normal(size=d * M)
            if trial % 2:
                k = np.arange(d * M) - (d * M) // 2 - 0.5
                h = np.exp(2j * np.pi * rng.random() * np.arange(d * M)) / k
            a, W = P(h, n, N, M, zl, d + 1)
            eneg = max(eneg, np.abs(a[:, d + 1:]).max() / np.abs(h).max())
            nh = u_norm(h, 4 * d * M)
            rP = max(rP, max(u_norm(ai[:d + 1], 2048) for ai in a) / nh)
            for K in range(d):
                L = K * M + M // 2
                hL = h.copy()
                hL[L + 1:] = 0
                b, _W = P(hL, n, N, M, zl, d + 1)
                t = a.copy()
                t[:, K + 1:] = 0
                eS = max(eS, np.abs(b - t).max() / np.abs(h).max())
        print(f"n={n} N={N} M={M}: |sum|phi_l|-1|<={e1:.1e}, |phi_l(z_i)-delta|<={e2:.1e}, spectra ok: {ok3}, "
              f"max ||sum a_l phi_l||_U={r5:.3f} (<=2), ||J||>={rJ:.3f} (<=3), ||P||>={rP:.3f} (<=3), "
              f"|PJ-I|<={eI:.1e}, |S_K P - P S_L|<={eS:.1e}, neg.coeff.<={eneg:.1e}", flush=True)


if __name__ == "__main__":
    main()
