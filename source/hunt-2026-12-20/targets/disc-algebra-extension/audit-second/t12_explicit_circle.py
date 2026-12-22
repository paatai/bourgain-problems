"""AI-generated (second audit of P027). Section 5.2 of AUDIT-SECOND.md on the circle itself, with real trigonometric polynomials (t7 is only the
limit case of independent variables). Small n, because the degrees grow fast. Checked for each n:
  - |P_j| <= ((4j+5)/n)^(1/2) + (j-1) n^(-3/2)  for all j (maximum over a fine grid);
  - F = P_n - n^(-1/2) sum_j z^(-q_j) has only positive frequencies;
  - rho (one amplitude a, frequencies q_j): rho^(-q_j) = a, all other coefficients <= a^3/4, frequencies pairwise different;
  - (rho*F)(1) = (rho*P_n)(1) - n^(1/2) a.
"""
import itertools
import numpy as np

def run(n, L, a):
    k = np.fft.fftfreq(L, 1 / L).astype(int); z = np.exp(2j * np.pi * np.arange(L) / L)
    val = lambda c: np.fft.ifft(c) * L
    c = np.zeros(L, complex); q = [1]; c[-1 % L] = n ** -0.5; out = []; top = 1
    for j in range(2, n + 1):
        P = val(c); g = -P ** 2 / np.maximum(np.abs(P) ** 2, 1 / n); assert np.abs(g).max() <= 1 + 1e-12
        gh = np.fft.fft(g) / L; deg = 1
        while True:                                                  # de la Vallee-Poussin means of g_j
            w = np.clip(2 - np.abs(k) / deg, 0, 1); G = val(gh * w); err = np.abs(G - g).max()
            if err <= 0.97 / n: break
            deg = int(np.ceil(deg * 1.15)) + (deg < 8)
        dG = 2 * deg; qj = max(4 * q[-1], dG + 1); q.append(qj); top = qj + dG
        assert top < L / 32, f"grid too small: {top}"
        c = c + n ** -0.5 * np.roll(np.where(np.abs(k) <= dG, gh * w, 0), qj); c[-qj % L] += n ** -0.5
        mx = np.abs(val(c)).max() / np.cos(np.pi * top / L); bd = ((4 * j + 5) / n) ** 0.5 + (j - 1) * n ** -1.5
        out.append((j, qj, round(float(mx), 3), round(bd, 3))); assert mx <= bd
    F = c.copy(); F[-np.array(q) % L] -= n ** -0.5
    neg = np.abs(F[k <= 0]).max()
    co = {}
    for e in itertools.product((-1, 0, 1), repeat=n):
        if sum(e) != -1: continue
        f = sum(x * y for x, y in zip(e, q)); assert f not in co; co[f] = 2 * (a / 2) ** sum(map(abs, e))
    assert all(abs(co[-x] - a) < 1e-15 for x in q) and max(v for f, v in co.items() if -f not in q) <= a ** 3 / 4 + 1e-15
    s = lambda b: sum(v * b[f % L] for f, v in co.items())
    assert abs(s(F) - (s(c) - n ** 0.5 * a)) < 1e-12
    print(f"n={n}: (j, q_j, max|P_j|, bound) = {out}; largest |F^(k)|, k<=0: {neg:.1e}; |(rho*P_n)(1)| = {abs(s(c)):.3f} (bound 6), sqrt(n) a = {n**.5*a:.3f}", flush=True)

run(3, 2 ** 16, 0.8)
run(4, 2 ** 20, 0.8)
run(5, 2 ** 22, 0.8)
