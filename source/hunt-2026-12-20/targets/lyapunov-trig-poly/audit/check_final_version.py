"""Audit, addendum: numerical checks for the new places in the final version of the paper
(papers/p334-..., sha256 968b4d1d...).  Floating point, no rigour, one thread, a few seconds.

  1. Lemma 6: the factorisation of G_n(x+t) into blocks M_N, at complex points.
  2. Lemma 6: (1/n) log max_{|x|<=R} ||G_n(x)|| for the cosine, against L(E).
  3. Lemma 11: a cocycle for which the unstable direction is known and depends on x only,
     f = e^{phi(Kx)} + e^{-phi(x)}, phi = m0 + b cos 2 pi x + c sin 4 pi x, E = 0, Z = -e^phi, L(0) = m0 > 0.
     Checked at complex x: h_n(x0) = zhat(x0); the formula for h_{n+1} - h_n; the size of h_{n+1} - h_n;
     the limit, which here can be computed by hand:
        h(x) = exp( sum_{i>=1} [phi(x_{-i}) - phi(y_i)] ) (Z(x), 1) / |(Z(x0), 1)| ;
     equation (6.5), multiplied by G_m(x); h(x) in zeta(x) for real x.
  4. Remark 12: minimum over E of L_g(E) for g = cos 2 pi x + delta h (with lyap_audit.c, gcc needed).
"""
import os
import subprocess
import tempfile

import numpy as np

rng = np.random.default_rng(20261222)
TAU = 2 * np.pi


def mat(a):
    return np.array([[a, -1], [1, 0]], dtype=complex)


def backward(x, dig, K):
    """x_{-1}, x_{-2}, ... for the digits dig (x may be complex)."""
    out = []
    for w in dig:
        x = (x + w) / K
        out.append(x)
    return out


def G(x, dig, K, a):
    P = np.eye(2, dtype=complex)
    for y in backward(x, dig, K):
        P = P @ mat(a(y))
    return P


def M(n, z, K, a):
    P = np.eye(2, dtype=complex)
    for j in range(n):
        P = mat(a(K**j * z)) @ P
    return P


print("1. Factorisation in the proof of Lemma 6 (largest relative error)")
worst = 0.0
for K in (2, 3, 5):
    for N in (1, 2, 3, 5):
        for n in (N, 2 * N + 1, 4 * N + N // 2, 7 * N + max(N - 1, 0)):
            c = rng.normal(size=3)
            E = rng.normal()
            a = lambda y: E - (c[0] * np.cos(TAU * y) + c[1] * np.sin(TAU * y) + c[2] * np.cos(2 * TAU * y))
            dig = rng.integers(0, K, size=n)
            x = rng.random()
            t = 0.7 * rng.random() * np.exp(1j * TAU * rng.random())
            l, r = divmod(n, N)
            xb = [x] + backward(x, dig, K)
            P = np.eye(2, dtype=complex)
            for i in range(1, l + 1):
                P = P @ M(N, xb[i * N] + t / K ** (i * N), K, a)
            P = P @ M(r, xb[n] + t / K**n, K, a)
            Q = G(x + t, dig, K, a)
            worst = max(worst, np.linalg.norm(P - Q) / np.linalg.norm(Q))
print(f"   {worst:.1e}")

print("2. Lemma 6: K = 2, f = cos 2 pi x, R = 2 (maximum over 48 points of |x| = R)")
for E, L in ((0.86, 0.0473), (0.0, None), (2.0, None)):
    for trial in range(2):
        nmax = 20000
        dig = rng.integers(0, 2, size=nmax)
        x = 2 * np.exp(1j * TAU * np.arange(48) / 48)
        P = np.broadcast_to(np.eye(2, dtype=complex), (48, 2, 2)).copy()
        s = np.zeros(48)
        row = []
        for n in range(1, nmax + 1):
            x = (x + dig[n - 1]) / 2
            av = E - np.cos(TAU * x)
            P = np.stack([P[:, :, 0] * av[:, None] + P[:, :, 1], -P[:, :, 0]], axis=2)
            r = np.linalg.norm(P, axis=(1, 2))
            P /= r[:, None, None]
            s += np.log(r)
            if n in (200, 2000, 20000):
                row.append(s.max() / n)
        print(f"   E = {E:4.2f}  n = 200, 2000, 20000: " + "  ".join(f"{v:.4f}" for v in row)
              + (f"   (L = {L})" if L else ""))

print("3. Lemma 11 with a known section")
for K in (2, 3):
    for m0, b, c in ((0.3, 1.0, 0.0), (0.05, 0.6, 0.4), (1.5, 0.8, -0.3)):
        phi = lambda y: m0 + b * np.cos(TAU * y) + c * np.sin(2 * TAU * y)
        a = lambda y: -(np.exp(phi(K * y)) + np.exp(-phi(y)))
        Z = lambda y: -np.exp(phi(y))
        zhat = lambda y: np.array([Z(y), 1.0]) / np.sqrt(abs(Z(y)) ** 2 + 1)
        chi = lambda y: Z(y) * np.sqrt(abs(Z(K * y)) ** 2 + 1) / np.sqrt(abs(Z(y)) ** 2 + 1)
        n = 40
        dig = rng.integers(0, K, size=n + 12)
        x0 = rng.random()
        ys = [x0] + backward(x0, dig, K)

        def h_all(x, start=0, length=n):
            """h_0, ..., h_length at x for the starting point S^start(x0, omega)."""
            P = np.eye(2, dtype=complex)
            ch = 1.0
            z = x
            out = [zhat(ys[start])]
            for j in range(1, length + 1):
                z = (z + dig[start + j - 1]) / K
                P = P @ mat(a(z))
                ch *= chi(ys[start + j])
                out.append(P @ zhat(ys[start + j]) / ch)
            return out

        e0 = max(np.linalg.norm(v - zhat(x0)) for v in h_all(x0, length=12))
        pts = [complex(-1 + 3 * rng.random(), 0.2 * (2 * rng.random() - 1)) for k in range(24)] \
            + [complex(v) for v in rng.random(12)]
        e1 = e2 = e3 = e4 = 0.0
        for x in pts:
            hs = h_all(x)
            xb = [x] + backward(x, dig, K)
            for j in range(0, 10):
                ch = np.prod([chi(ys[i]) for i in range(1, j + 2)])
                rhs = G(x, dig[:j], K, a) @ (mat(a(xb[j + 1])) - mat(a(ys[j + 1]))) @ zhat(ys[j + 1]) / ch
                e1 = max(e1, np.linalg.norm(hs[j + 1] - hs[j] - rhs) / max(1.0, np.linalg.norm(hs[j])))
            lim = np.exp(sum(phi(xb[i]) - phi(ys[i]) for i in range(1, n + 1))) * np.array([Z(x), 1.0]) \
                / np.sqrt(abs(Z(x0)) ** 2 + 1)
            e2 = max(e2, np.linalg.norm(hs[n] - lim) / np.linalg.norm(lim))
            for m in (1, 2, 5, 8):
                chm = np.prod([chi(ys[i]) for i in range(1, m + 1)])
                right = G(x, dig[:m], K, a) @ h_all(xb[m], start=m)[n] / chm
                e3 = max(e3, np.linalg.norm(hs[n] - right) / np.linalg.norm(hs[n]))
            if abs(x.imag) == 0:
                v = hs[n]
                e4 = max(e4, abs(v[0] / v[1] - Z(x)) / abs(Z(x)), abs(v.imag).max())
        # size of h_{n+1} - h_n for large n, in logarithms, with a(x_{-n-1}) - a(y_{n+1}) = a'(y_{n+1}) (x - x0)/K^{n+1} (1 + o(1))
        x, y, P, s, lc, rate = complex(0.7, 0.15), x0, np.eye(2, dtype=complex), 0.0, 0.0, []
        for j in range(1, 3202):
            w = rng.integers(0, K)
            y = (y + w) / K
            lc += np.log(abs(chi(y)))
            if j - 1 in (50, 400, 3200):
                da = (a(y + 1e-5) - a(y - 1e-5)) / 2e-5
                v = np.linalg.norm(P[:, 0]) * abs(da * (complex(0.7, 0.15) - x0) * zhat(y)[0])
                rate.append((s + np.log(v) - lc - j * np.log(K)) / ((j - 1) * np.log(K)))
            x = (x + w) / K
            P = P @ mat(a(x))
            r = np.linalg.norm(P)
            P /= r
            s += np.log(r)
        print(f"   K = {K}, L0 = {m0:4.2f}: h_n(x0) {e0:.0e}; difference formula {e1:.0e}; limit {e2:.0e}; "
              f"(6.5) {e3:.0e}; h in zeta {e4:.0e}; "
              f"log_K |h_(n+1)-h_n| / n = " + ", ".join(f"{v:.2f}" for v in rate) + " (n = 50, 400, 3200)")

print("4. Remark 12: K = 2, g = cos 2 pi x + delta h, minimum over E in [-3.1, 3.1] (step 0.025, 4.2e6 steps)")
here = os.path.dirname(os.path.abspath(__file__))
H = (("0", {}),
     ("sum_{j<=3} 2^{-j} sin(2 pi 3^j x)", {1: (0, 1.0), 3: (0, 0.5), 9: (0, 0.25), 27: (0, 0.125)}),
     ("cos(2 pi 31 x)", {31: (1.0, 0)}),
     ("cos(2 pi 2 x)", {2: (1.0, 0)}),
     ("-cos(2 pi 2 x)", {2: (-1.0, 0)}))
with tempfile.TemporaryDirectory() as tmp:
    exe = os.path.join(tmp, "lyap")
    subprocess.run(["gcc", "-O3", "-o", exe, os.path.join(here, "lyap_audit.c"), "-lm"], check=True)
    for name, h in H:
        for delta in ((0.02, 0.1) if h else (0,)):
            g = {j: (0.0, 0.0) for j in range(1, 32)}
            g[1] = (1.0, 0.0)
            for j, (u, v) in h.items():
                g[j] = (g[j][0] + delta * u, g[j][1] + delta * v)
            par = [repr(float(v)) for j in range(1, max([1] + list(h)) + 1) for v in g[j]]
            out = subprocess.run([exe, "2", str(2**22), "5", "-3.1", "0.025", "249", "p"] + par,
                                 capture_output=True, text=True, check=True).stdout.strip().split("\n")
            print(f"   h = {name}, delta = {delta}: {out[-1]}")
