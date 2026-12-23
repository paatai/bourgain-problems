"""Check of the explicit test function (second proof of Theorem 1(i)), own program.

Part 1: the recursion in the limit case of independent unimodular variables, with an adversarial error of size n^(-3/2)
        in every step, and also with an adversarial choice of the phases; compared with the bound |P_j|^2 <= 5(j+1)/n.
Part 2: the construction with true trigonometric polynomials for small n (Fejer means as G_j), on a grid with FFT:
        sup norm of P_n, spectrum of F, coefficients and norm of rho, and the identity (rho*F)(1) = (rho*P_n)(1) - n^(1/2) a.
"""
import numpy as np
rng = np.random.default_rng(20261222)

def step(P, v, c, err):
    g = -P**2/np.maximum(np.abs(P)**2, c*c)
    return P + c*(np.conj(v) + g*v) + err

print("Part 1: max over samples of n|P_j|^2/(5(j+1)), and max |P_n|")
for n in (64, 1000, 20000):
    c = n**-0.5
    m = 4000
    for mode in ("random", "adversarial"):
        P = c*np.exp(2j*np.pi*rng.random(m))
        worst = np.max(np.abs(P)**2)*n/10
        for j in range(2, n + 1):
            if mode == "random":
                v = np.exp(2j*np.pi*rng.random(m))
            else:                                   # maximal growth: e v = +- i
                e = np.where(np.abs(P) > 0, P/np.maximum(np.abs(P), 1e-300), 1)
                v = np.conj(e)*1j*np.where(rng.random(m) < .5, 1, -1)
            Q = step(P, v, c, 0)
            err = n**-1.5*np.where(np.abs(Q) > 0, Q/np.maximum(np.abs(Q), 1e-300), 1)   # pushes outward
            P = Q + err
            worst = max(worst, np.max(np.abs(P)**2)*n/(5*(j + 1)))
        print(f"  n={n:6d} {mode:11s} ratio {worst:.3f}   max|P_n| {np.max(np.abs(P)):.3f}")
        assert worst <= 1 and np.max(np.abs(P)) <= 3

print("Part 2: true polynomials")
def build(n, L):
    M = 2**L
    th = 2*np.pi*np.arange(M)/M
    c = n**-0.5
    freq = np.fft.fftfreq(M, 1/M).astype(np.int64)
    q = [1]; P = c*np.exp(-1j*th); F = np.zeros(M, complex)
    for j in range(2, n + 1):
        g = -P**2/np.maximum(np.abs(P)**2, 1/n)
        gh = np.fft.fft(g)/M
        # best cut-off: partial sums (g is Lipschitz) with uniform error at most 1/n on the grid
        D = 1
        while True:
            Gh = np.where(np.abs(freq) <= D, gh, 0)
            G = np.fft.ifft(Gh*M)
            if np.max(np.abs(G - g)) <= 1/n: break
            D = int(D*1.3) + 1
            if D > M//8: return None
        qj = max(4*q[-1], D + 1)
        if qj + D > M//3: return None
        z = np.exp(1j*((qj*np.arange(M)) % M)*2*np.pi/M)
        add = c*G*z
        P = P + c*np.conj(z) + add
        F = F + add
        q.append(qj)
    return q, P, F, freq, M, c, th

for n, L in ((2, 12), (3, 14), (4, 18), (5, 22), (6, 24)):
    r = build(n, L)
    if r is None:
        print("  n =", n, "grid too small"); continue
    q, P, F, freq, M, c, th = r
    Fh = np.fft.fft(F)/M
    neg = np.max(np.abs(Fh[freq <= 0]))
    Ph = np.fft.fft(P)/M
    lac = max(abs(Ph[-qq] - c) for qq in q)
    other = np.abs(Ph[freq < 0]).copy()
    # kernel rho with frequencies q_j, a <= 1
    a = 0.9
    # rho = 2 int zeta prod(1 + a Re(zeta z^{q_j})) dm(zeta), exact with n+2 nodes or more (degree <= n+1 in zeta)
    K = 2*n + 4
    rho = np.zeros(M, complex)
    zz = [np.exp(1j*((qq*np.arange(M)) % M)*2*np.pi/M) for qq in q]
    for k in range(K):
        ze = np.exp(2j*np.pi*k/K)
        pr = np.ones(M)
        for w in zz: pr = pr*(1 + a*np.real(ze*w))
        rho += 2*ze*pr/K
    rh = np.fft.fft(rho)/M
    c1 = max(abs(rh[-qq] - a) for qq in q)
    mask = np.ones(M, bool)
    for qq in q: mask[-qq] = False
    c2 = np.max(np.abs(rh[mask]))
    lhs = np.sum(rh*Fh)                 # (rho*F)(1)
    rhs = np.sum(rh*Ph) - n**.5*a
    print(f"  n={n} q={q}  |P_n|={np.max(np.abs(P)):.4f} (bound {(5*(n+1)/n)**.5:.3f})  F^ at k<=0: {neg:.1e}  P^(-q_j)-n^-1/2: {lac:.1e}"
          f"  |rho|_1={np.mean(np.abs(rho)):.4f}  rho^(-q_j)-a: {c1:.1e}  other coeff {c2:.4f} <= {a**3/4:.4f}  identity err {abs(lhs-rhs):.1e}")
    assert neg < 1e-10 and lac < 1e-10 and c1 < 1e-10 and c2 <= a**3/4 + 1e-10 and np.mean(np.abs(rho)) <= 2 + 1e-12 and abs(lhs - rhs) < 1e-9
print("all assertions passed")
