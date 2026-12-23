"""Audit check A3 (P128): the set printed on p. 120 of Vymenets (Zap. Nauchn. Sem. POMI 222), truncated, and a function that violates uniqueness.

   E = {1} u {e^{i pi/2^n}} u {exp[(3/2^{n+2} +- 2^{-n-2} S_n(m)) pi i] : m >= n^2 - 1},  S_n(m) = sum_{k=n^2}^m k^{-2} / sum_{k>=n^2} k^{-2}.
(The set of p. 102 has the same form with weights 1/(k log^2 k), k >= 2^{2^{2n} n^2}; it cannot be listed, but the proof is the same.)

Construction = Proof A of AUDIT.md, Section 4.4:  w^2 = tan(theta/2), F = w/(1+w)^2 prod_n (w-w_n)/(w+w_n), G = a_0 + a_1 v + a_2 v^2 + a_3 v^3 with
v = w/(1+w), local functions h_j in the gap to the right of the isolated point p_j, K = G + i sum t_j H[h_j], Phi = F K, Phi(0) = 0.

What is checked does NOT use the formula Re Phi = F Re K:  only the boundary function g = Im(F K) is computed (closed forms and quadrature), and then
   (1) the integral of g over every complementary arc is 0,
   (2) p.v. int_T g(theta) cot((p - theta)/2) dtheta = -2 pi Re Phi(p) is 0 at EVERY point p of the truncated E,
   (3) sup |Phi| and the size of g on the lower half circle stay fixed when the truncation grows.
By (1.3) and Lemma 1 of CONSTRUCTOR.md, (1) and (2) say that the harmonic function u with D_tau u = g is constant on E with D_n u = 0 on E.
"""
import numpy as np

N0 = 60                                             # factors of the Blaschke product
bn = np.pi / 2.0 ** np.arange(1, N0 + 1)
wn = np.sqrt(np.tan(bn / 2))
X, WX = np.polynomial.legendre.leggauss(24)
X, WX = (X + 1) / 2, WX / 2
dbump = lambda x: 6 * (x * (1 - x)) ** 5 * (1 - 2 * x) * 4.0 ** 6     # derivative of (4x(1-x))^6


def F(w):
    r = w / (1 + w) ** 2
    for x in wn:
        r = r * ((w - x) / (w + x))
    return r


def G(w):
    v = w / (1 + w)
    return np.array([v ** i for i in range(4)])


def cot(x):
    return 1 / np.tan(x)


def printed_set(N, M):
    iso = []
    for n in range(1, N + 1):
        k = np.arange(n * n, 200000)
        tot = np.sum(1.0 / k ** 2) + 1.0 / (200000 - 0.5)
        part = np.concatenate([[0.0], np.cumsum(1.0 / k[:M] ** 2)]) / tot
        iso += list((3 - part) / 2.0 ** (n + 2) * np.pi) + list((3 + part) / 2.0 ** (n + 2) * np.pi)
    iso = np.array(sorted(set(iso)))
    iso = iso[np.concatenate([[True], np.diff(iso) > 1e-15])]
    return iso, np.array(sorted(bn[:N + 1]))


def run(N, M, eta):
    p, lim = printed_set(N, M)
    E = np.array(sorted(np.concatenate([p, lim])))
    J = len(p)
    gap = np.array([E[np.searchsorted(E, x) + 1] - x for x in p])
    # h_j = -c v'/F with v a bump on (p_j + s_j, p_j + 2 s_j)
    s = eta * gap
    th = p[:, None] + s[:, None] * (1 + X[None, :])
    wt = s[:, None] * WX[None, :]
    Fth = F(np.sqrt(np.tan(th / 2)))
    h = -dbump(X)[None, :] / Fth
    h = h / (np.sum(wt * h * cot((p[:, None] - th) / 2), axis=1) / (2 * np.pi))[:, None]
    tilde = lambda q: np.sum(wt * h * cot((q - th) / 2), axis=1) / (2 * np.pi)          # vector (h_j)~(q)
    R = np.array([tilde(q) for q in p])
    off = np.max(np.sum(np.abs(R), axis=1) - 1)
    Gp = G(np.sqrt(np.tan(p / 2)))
    T = np.linalg.solve(R, Gp.T)                                                     # J x 4
    mean = np.sum(wt * h, axis=1) / (2 * np.pi)
    w0 = np.exp(1j * np.pi / 4)
    at0 = F(w0) * (G(w0) + 1j * mean @ T)
    ns = np.linalg.svd(np.array([at0.real, at0.imag]))[2][2:]                        # 2-dimensional null space
    a = ns.T @ np.linalg.svd(ns[:, 1:].T)[2][0]                                        # the element with the largest non-constant part
    a = a / np.sum(np.abs(a))
    t = T @ a

    # g on the lower half circle, theta = -2 arctan(e^{2 sigma}), w = i e^sigma
    edges = np.linspace(-34, 34, 681)
    X2, W2 = np.polynomial.legendre.leggauss(12)
    sig = (edges[:-1, None] + np.diff(edges)[:, None] * (X2 + 1) / 2).ravel()
    dsig = (np.diff(edges)[:, None] * W2 / 2).ravel()
    e2 = np.exp(2 * sig)
    lo_th = -2 * np.arctan(e2)
    lo_w = 4 * e2 / (1 + e2 ** 2) * dsig
    w = 1j * np.exp(sig)
    Phi_lo = F(w) * (a @ G(w) - np.array([tilde(q) @ t for q in lo_th]))
    glo = Phi_lo.imag
    gup = Fth * (t[:, None] * h)                                                     # g on supp h_j; g = 0 elsewhere on the upper half circle
    I_lo, I_gaps = np.sum(lo_w * glo), np.abs(np.sum(wt * gup, axis=1)).max()
    pv = [np.sum(wt * gup * cot((q - th) / 2)) + np.sum(lo_w * glo * cot((q - lo_th) / 2)) for q in np.concatenate([E, [0.0]])]
    # |Phi| at interior points close to the upper half circle
    sup_in = 0.0
    for r in (1 - 1e-2, 1 - 1e-3, 1 - 1e-4):
        for x in np.concatenate([p[:: max(1, J // 60)], np.linspace(0.01, 3.1, 30)]):
            z = r * np.exp(1j * x)
            wz = np.sqrt(1j * (1 - z) / (1 + z))
            e1 = np.exp(1j * th)
            Hz = np.sum(wt * h * (e1 + z) / (e1 - z), axis=1) / (2 * np.pi)
            sup_in = max(sup_in, abs(F(wz) * (a @ G(wz) + 1j * (Hz @ t))))
    print("  N=%d M=%3d: %4d isolated points, off-diagonal row sum %.3f, sup|t| = %.3f, G = %s"
          % (N, M, J, off, np.max(np.abs(t)), " + ".join("%.3f v^%d" % (c, i) for i, c in enumerate(a))))
    print("     integral of g over (pi/2, 2 pi): %.1e;  over the other complementary arcs: max %.1e" % (I_lo, I_gaps))
    print("     |p.v. int g cot((p-.)/2)| over all p in E: max %.1e   (for comparison: int|g| over the lower half circle = %.4f)"
          % (np.max(np.abs(pv)), np.sum(lo_w * np.abs(glo))))
    print("     sup|Phi| on the lower half circle %.4f, near the upper one %.4f;  max|g| on the lower half circle %.4f"
          % (np.max(np.abs(Phi_lo)), sup_in, np.max(np.abs(glo))), flush=True)


print("A3. set of p. 120 truncated to n <= N, m <= n^2 + M - 1")
for N, M, eta in ((2, 5, 0.03), (4, 12, 0.03), (6, 25, 0.03), (8, 45, 0.03), (10, 60, 0.03)):
    run(N, M, eta)
