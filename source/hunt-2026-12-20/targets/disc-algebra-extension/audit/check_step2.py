"""Referee check of the conventions and inequalities of Step 2 on extensions that are NOT rotation invariant.

U(f) = u_n^0(f) + sum_{k=1}^{D} fhat(-k) B_k  with random matrices B_k (this is an extension of u_n^0|_A for every choice of B_k).
Checked, with functions given by their coefficients on -D..D:
  (a)  E(b)_s = (b g_s)_s,  |E(b)_s| <= |b^* e_s|,  sum_s |E(b)_s|^2 <= ||b||_HS^2 <= N ||b||^2,  E(U(f))_s = (rho*f)(s) for f in A;
  (b)  Phi(f) = (1/m) sum_t V(R_{1/t} f)_t,  Phi(f) = (rho*f)(1) for f in A,  R_{1/t} R_s = R_{s/t},
       sum_s |Phi(R_s f)|^2 <= N max_r ||U(R_{1/r} f)||^2,  |Phi(f)| <= max_r ||U(R_{1/r} f)||;
  (c)  m sum_j |Fhat(-4^j)|^2 |Phi(z^{-4^j})|^2 <= sum_s |Phi(R_s F)|^2, and the shorter version with f = z^{-4^j};
  (d)  Phi(z^{-4^j}) = kappa + hhat(4^j), where h = sum_{k>=1} c_k z^k is computed separately from the B_k,
       and  Phi(f) - (rho*f)(1) = int f h  for random f;
  (e)  the direct dual argument: g with ghat(-4^j) = n^{-1/2}, no other negative frequency: G0 = g - n^{-1/2} sum z^{-4^j} is in A
       and Phi(G0) = (rho*g)(1) - n^{1/4}.
"""
import numpy as np

rng = np.random.default_rng(7)


def riesz(n):
    """coefficients of rho (dictionary) from the definition, by multiplying out"""
    kappa = n ** -0.25
    g1, g2 = {0: 1.0 + 0j}, {0: 1.0 + 0j}
    for j in range(1, n + 1):
        q = 4 ** j
        a, b = {}, {}
        for k, v in g1.items():
            for e, w in ((0, 1), (1, kappa / 2), (-1, kappa / 2)):
                a[k + e * q] = a.get(k + e * q, 0) + v * w
        for k, v in g2.items():
            for e, w in ((0, 1), (1, -1j * kappa / 2), (-1, 1j * kappa / 2)):
                b[k + e * q] = b.get(k + e * q, 0) + v * w
        g1, g2 = a, b
    rho = {k: g1[k] - 1j * g2[k] for k in g1}
    rho[0] -= 1 - 1j
    return kappa, rho


def main(n, N):
    D = sum(4 ** j for j in range(1, n + 1))
    m = n * N
    assert m > 2 * D
    k = np.arange(-D, D + 1)
    kappa, rd = riesz(n)
    rho = np.array([rd.get(int(q), 0) for q in k])
    g = rng.standard_normal((m, N)) + 1j * rng.standard_normal((m, N))
    g /= np.linalg.norm(g, axis=1, keepdims=True)
    G = g.conj()                                              # row s of G is h -> <h, g_s>
    S = np.exp(2j * np.pi * np.arange(m) / m)
    ev = lambda c, pts: np.exp(1j * np.outer(np.angle(pts), k)) @ c      # values of sum c_k z^k
    B = (rng.standard_normal((D, m, N)) + 1j * rng.standard_normal((D, m, N))) / np.sqrt(N) / D ** 0.5
    rot = lambda c, t: c * t ** k                             # coefficients of R_t f
    U = lambda c: ev(rho * c, S)[:, None] * G + np.tensordot(c[D - 1::-1], B, axes=(0, 0))    # c[D-j] = fhat(-j), j=1..D
    E = lambda b: np.einsum("sa,sa->s", b, g)
    V = lambda c: E(U(c))
    op = lambda b: np.linalg.norm(b, 2)
    # Phi on exponentials by the definition
    Phi_exp = np.empty(2 * D + 1, dtype=complex)
    for i in range(2 * D + 1):
        c = np.zeros(2 * D + 1, dtype=complex)
        c[i] = 1
        Vc = V(c)
        Phi_exp[i] = np.mean([(t ** (-k[i])) * Vc[a] for a, t in enumerate(S)])
    Phi_def = lambda c: np.mean([V(rot(c, 1 / t))[a] for a, t in enumerate(S)])
    err = 0
    for trial in range(3):
        c = rng.standard_normal(2 * D + 1) + 1j * rng.standard_normal(2 * D + 1)
        err = max(err, abs(Phi_def(c) - Phi_exp @ c))
        ca = c * (k >= 0)
        err = max(err, np.abs(V(ca) - ev(rho * ca, S)).max())                          # E(U f) = rho*f on A
        err = max(err, abs(Phi_exp @ ca - (rho * ca).sum()))                           # Phi(f) = (rho*f)(1) on A
        s, t = S[3], S[7]
        err = max(err, np.abs(rot(rot(c, s), 1 / t) - rot(c, s / t)).max())
        b = U(c)
        Eb = E(b)
        rows = np.linalg.norm(b, axis=1)
        assert (np.abs(Eb) <= rows + 1e-9).all() and rows.max() <= op(b) + 1e-9
        assert (np.abs(Eb) ** 2).sum() <= np.linalg.norm(b) ** 2 + 1e-9 <= N * op(b) ** 2 + 1e-6
        nor = [op(U(rot(c, 1 / r))) for r in S[:: max(1, m // 40)]]                     # a subset of r: a lower value of the maximum
        lhs = sum(abs(Phi_exp @ rot(c, s)) ** 2 for s in S)
        assert lhs <= N * max(nor) ** 2 and abs(Phi_exp @ c) <= max(nor)
        q24 = (lhs / (N * max(nor) ** 2)) ** 0.5
    # (c)
    F = {0: 1.0 + 0j}
    for j in range(1, n + 1):
        F2 = {}
        for kk, v in F.items():
            for e, w in ((0, 1), (1, 0.5j / n ** 0.5), (-1, 0.5j / n ** 0.5)):
                F2[kk + e * 4 ** j] = F2.get(kk + e * 4 ** j, 0) + v * w
        F = F2
    Fc = np.array([F.get(int(q), 0) for q in k])
    neg = np.array([D - 4 ** j for j in range(1, n + 1)])
    err = max(err, np.abs(Fc[neg] - 0.5j / n ** 0.5).max())
    fine = np.exp(2j * np.pi * np.arange(64 * D) / (64 * D))
    supF = np.abs(ev(Fc, fine)).max()
    assert supF <= (1 + 1 / n) ** (n / 2) + 1e-9
    left = m * (np.abs(Fc[neg]) ** 2 * np.abs(Phi_exp[neg]) ** 2).sum()
    right = sum(abs(Phi_exp @ rot(Fc, s)) ** 2 for s in S)
    assert left <= right + 1e-9
    for i in neg:                                             # shorter version: |Phi(z^{-4^j})| <= n^{-1/2} max_r ||U(R_r z^{-4^j})||
        c = np.zeros(2 * D + 1, dtype=complex)
        c[i] = 1
        assert abs(Phi_exp[i]) <= n ** -0.5 * op(U(c)) + 1e-9
    # (d): h from the B_k directly.  hhat(k) = (1/m) sum_t t^k (B_k g_t)_t
    hh = np.array([np.mean(S ** q * E(B[q - 1])) for q in range(1, D + 1)])
    err = max(err, max(abs(Phi_exp[D - 4 ** j] - (kappa + hh[4 ** j - 1])) for j in range(1, n + 1)))
    c = rng.standard_normal(2 * D + 1) + 1j * rng.standard_normal(2 * D + 1)
    hv = np.exp(1j * np.outer(np.angle(fine), np.arange(1, D + 1))) @ hh
    err = max(err, abs(Phi_exp @ c - (rho * c).sum() - np.mean(ev(c, fine) * hv)))
    # (e)
    c = (rng.standard_normal(2 * D + 1) + 1j * rng.standard_normal(2 * D + 1)) * (k >= 0)
    c[neg] = n ** -0.5
    c0 = c.copy()
    c0[neg] -= n ** -0.5
    assert np.abs(c0[:D]).max() == 0
    err = max(err, abs(Phi_exp @ c0 - ((rho * c).sum() - n ** 0.25)))
    print(f"n={n} N={N} m={m} D={D}: all inequalities of (a), (b), (c) hold; largest error in the identities of (a)-(e): {err:.1e}; "
          f"sup|F|={supF:.4f} <= {(1+1/n)**(n/2):.4f}; quotient of the two sides of (2.4) in the last trial: {q24:.3f}")


if __name__ == "__main__":
    main(2, 21)
    main(2, 30)
    main(3, 57)
