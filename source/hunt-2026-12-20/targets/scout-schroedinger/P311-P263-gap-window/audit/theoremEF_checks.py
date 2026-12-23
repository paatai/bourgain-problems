"""Audit checks for CONSTRUCTOR-2 (Theorem E) and CONSTRUCTOR-3 (Theorem F).  Floating point, one core.

pi-periodic functions, basis e^{2ik theta}, |k| <= K; g~+- = rot(kappa) +- lam [[1,cot kappa],[0,0]].
 1. Lemma E1: norms of [Lambda^s,T] Lambda^{-s} / lam and [Lambda^s,U] Lambda^{-s} / lam, uniform in E and lam?
 2. Lemma E2: smallest value of sqrt(|f-rho_u f|^2+|f-rho_v f|^2)/s over all f (lower bound for D(f)/s, claim 1/36).
 3. (4.1) and the rotation number: L(E) and N(E) from T^J Phi (lazy walk, factor 3/2) against
    (i) the non-lazy operator P_1, (ii) a direct simulation (transfer matrices, Sturm count).
 4. Proposition E5: osc(T^j F) <= C |F|_{C^1} |U^j 1|_inf : ratio.
 5. Size of the derivatives of L and N in E near the band centre E = 0 (are powers of 1/lam really needed?).
 6. Theorem C/F: Fourier coefficients of nu_E.
"""
import time

import numba
import numpy as np

T0 = time.time()


def mats(E, lam):
    k = np.arccos(E / 2)
    R = np.array([[np.cos(k), -np.sin(k)], [np.sin(k), np.cos(k)]])
    p = np.array([[1, np.cos(k) / np.sin(k)], [0, 0]])
    return k, R + lam * p, R - lam * p


def grid(K):
    G = 1
    while G < 8 * K + 64:
        G *= 2
    return G, np.pi * np.arange(G) / G


def disp(g, th, base):
    """tau_g(theta) - theta, continuous branch near base"""
    x = g[0, 0] * np.cos(th) + g[0, 1] * np.sin(th)
    y = g[1, 0] * np.cos(th) + g[1, 1] * np.sin(th)
    return base + np.angle((x + 1j * y) * np.exp(-1j * (th + base))), np.hypot(x, y)


def op(g, K, half, base):
    """F -> (tau')^half F o tau"""
    G, th = grid(K)
    d, r = disp(g, th, base)
    ks = np.arange(-K, K + 1)
    A = np.empty((2 * K + 1, 2 * K + 1), complex)
    for i, m in enumerate(ks):
        c = np.fft.fft(r ** (-2 * half) * np.exp(2j * m * d)) / G      # coefficient of e_{m+q}
        A[:, i] = c[(ks - m) % G]
    return A


def ops(E, lam, K):
    k, gp, gm = mats(E, lam)
    I = np.eye(2 * K + 1)
    P = 0.5 * (op(gp, K, 0, k) + op(gm, K, 0, k))
    Q = 0.5 * (op(gp, K, 0.5, k) + op(gm, K, 0.5, k))
    return (I + 2 * P) / 3, (I + 2 * Q) / 3, P


def coef(vals, K):
    c = np.fft.fft(vals) / len(vals)
    return c[np.arange(-K, K + 1)]


def part1():
    print("1. Lemma E1: max over E of |[Lambda^s,T]Lambda^-s|/lam (inner frequencies), then the same for U, then |T-U|/lam")
    K = 160
    ks = np.arange(-K, K + 1)
    J = (1 + 4.0 * ks ** 2) ** 0.5
    inner = np.abs(ks) <= 110
    for lam in (0.1, 0.03, 0.01):
        res = np.zeros((2, 4))
        tu = 0
        for E in (-1.5, -1.0, -0.4, 0.0, 0.3, 1.0, 1.5):
            T, U, _ = ops(E, lam, K)
            tu = max(tu, np.linalg.norm((T - U)[:, inner], 2) / lam)
            for a, R in enumerate((T, U)):
                for s in (1, 2, 3, 4):
                    C = (J[:, None] ** s * R - R * J[None, :] ** s) / J[None, :] ** s
                    res[a, s - 1] = max(res[a, s - 1], np.linalg.norm(C[:, inner], 2) / lam)
        print(f"  lam={lam}: T s=1..4 " + " ".join(f"{x:.2f}" for x in res[0]) + " | U " + " ".join(f"{x:.2f}" for x in res[1]) + f" | |T-U|/lam {tu:.2f}", flush=True)


def part2():
    print("2. Lemma E2: min sqrt(|f-rho_u f|^2+|f-rho_v f|^2)/(s|f|) over all f (lower bound for D(f)/s; claimed >= 1/36 = 0.0278)")
    for s in (1.0, 0.5, 0.2, 0.1, 0.05, 0.02):
        K = int(40 + 12 / s)
        G = 4096
        while G < 8 * K:
            G *= 2
        th = 2 * np.pi * np.arange(G) / G
        n = np.arange(-K, K + 1)
        M = 4 * np.eye(2 * K + 1, dtype=complex)
        for g in (np.array([[1, -s], [0, 1.0]]), np.array([[1.0, 0], [-s, 1]])):
            d, r = disp(g, th, 0)
            A = np.empty((2 * K + 1, 2 * K + 1), complex)
            for i, m in enumerate(n):
                A[:, i] = (np.fft.fft(np.exp(1j * m * d) / r) / G)[(n - m) % G]
            M -= A + A.conj().T
        w = np.linalg.eigvalsh(M)[0]
        print(f"  s={s}: {np.sqrt(max(w,0))/s:.4f}  (K={K}; a truncation can only increase the minimum)", flush=True)


@numba.njit
def simul(E, lam, n, seed):
    np.random.seed(seed)
    a, b, L, cnt = 1.0, 0.0, 0.0, 0
    for i in range(n):
        v = lam if np.random.random() < 0.5 else -lam
        c = (E - v) * a - b
        if (c < 0) != (a < 0):
            cnt += 1
        b = a
        a = c
        if i % 10 == 9:
            r = abs(a) + abs(b)
            L += np.log(r)
            a /= r
            b /= r
    return L / n, cnt / n


def functions(E, lam, K):
    k, gp, gm = mats(E, lam)
    G, th = grid(K)
    dp, rp = disp(gp, th, k)
    dm, rm = disp(gm, th, k)
    return coef((np.log(rp) + np.log(rm)) / 3, K), coef((dp + dm) / 3, K)


def LN(E, lam, K=120, doublings=22):
    """(3/2) T^J Phi and 1-(3/2) T^J Psi/pi, J = 2^doublings, by squaring T"""
    T, U, P = ops(E, lam, K)
    phi, psi = functions(E, lam, K)
    for _ in range(doublings):
        T = T @ T
    return 1.5 * (T @ phi)[K].real, 1 - 1.5 * (T @ psi)[K].real / np.pi


def nu(E, lam, K):
    """Fourier coefficients of nu_E in the S-coordinates from the non-lazy operator P_1: left fixed vector"""
    _, _, P = ops(E, lam, K)
    A = P.T.copy()
    m = A.shape[0]
    B = A - np.eye(m)
    B[K, :] = 0
    B[K, K] = 1                       # nu^(0) = 1
    rhs = np.zeros(m, complex)
    rhs[K] = 1
    return np.linalg.solve(B, rhs)    # entries: int e^{2ik theta} d nu


def part3():
    print("3. L(E), N(E): lazy operator with the factor 3/2 | non-lazy stationary measure | simulation, 2*10^8 steps")
    simul(0.5, 0.1, 10, 1)
    for E, lam in ((1.0, 0.4), (0.0, 0.3), (0.5, 0.3), (-1.3, 0.2)):
        l, n = LN(E, lam)
        K = 120
        v = nu(E, lam, K)
        phi, psi = functions(E, lam, K)
        l2 = 1.5 * (phi @ v).real
        n2 = 1 - 1.5 * (psi @ v).real / np.pi
        sl, sn = simul(E, lam, 200_000_000, 7)
        print(f"  E={E} lam={lam}: L {l:.8f} | {l2:.8f} | {sl:.6f}     N {n:.8f} | {n2:.8f} | {1-sn:.6f}   (lam=0: {1-np.arccos(E/2)/np.pi:.6f})", flush=True)


def part4():
    print("4. Proposition E5: osc(T^j F)/(|F|_C1 |U^j 1|_inf), F = Phi_E and F = cos(2 theta)")
    K = 150
    th = np.pi * np.arange(600) / 600
    ev = np.exp(2j * np.outer(th, np.arange(-K, K + 1)))
    for E, lam in ((0.0, 0.3), (1.0, 0.2), (0.7, 0.5)):
        T, U, _ = ops(E, lam, K)
        phi, _ = functions(E, lam, K)
        c = np.zeros(2 * K + 1, complex)
        c[K - 1] = c[K + 1] = 0.5
        one = np.zeros(2 * K + 1, complex)
        one[K] = 1
        worst = 0
        ks = np.arange(-K, K + 1)
        n1 = [np.abs(ev @ f).max() + np.abs(ev @ (2j * ks * f)).max() for f in (phi, c)]
        for j in range(400):
            u = (ev @ one).real.max()
            for f, nn in zip((phi, c), n1):
                x = (ev @ f).real
                worst = max(worst, (x.max() - x.min()) / nn / u)
            phi, c, one = T @ phi, T @ c, U @ one
        print(f"  E={E} lam={lam}: largest ratio over j<400: {worst:.3f}", flush=True)


def part5():
    print("5. max over |E|<=6 lam^2 of |difference quotients| of L and N - N_0 (step lam^2/2), orders 1,2,3")
    for lam in (0.2, 0.1, 0.05, 0.025):
        h = lam ** 2 / 2
        Es = h * np.arange(-12, 13)
        v = np.array([LN(E, lam, K=60, doublings=24) for E in Es])
        v[:, 1] -= 1 - np.arccos(Es / 2) / np.pi
        out = []
        for i in (0, 1):
            out.append([np.abs(np.diff(v[:, i], r)).max() / h ** r for r in (1, 2, 3)])
        print(f"  lam={lam}: L " + " ".join(f"{x:.3e}" for x in out[0]) + "  N-N0 " + " ".join(f"{x:.3e}" for x in out[1])
              + "   times lam^(2r-2): L " + " ".join(f"{x*lam**(2*r):.4f}" for r, x in enumerate(out[0])) + "  N " + " ".join(f"{x*lam**(2*r):.4f}" for r, x in enumerate(out[1])), flush=True)


def part6():
    print("6. |nu^_E(2k)| (S-coordinates) for k = 1,2,4,8,16,32,64,128")
    for E, lam in ((1.0, 0.1), (0.0, 0.1), (0.5, 0.2), (0.0, 0.4), (0.5, 0.8), (0.5, 1.2)):
        v = np.abs(nu(E, lam, 260))
        print(f"  E={E} lam={lam}: " + " ".join(f"{v[260+k]:.1e}" for k in (1, 2, 4, 8, 16, 32, 64, 128)), flush=True)


if __name__ == "__main__":
    for f in (part1, part2, part3, part4, part5, part6):
        f()
        print(f"   [{time.time()-T0:.0f}s]", flush=True)
