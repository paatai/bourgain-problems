# Audit of P089, script A4: why known theorems on stationary sequences do not apply directly,
# why the proof fails for general lacunary sequences, and the size of the constant in Lemma 3.
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
rng = np.random.default_rng(11)

# (a) f(x) = e(x): the shift V_n f -> V_{n+1} f is not a contraction for the norm of L^2(w)
for th in (1.1, 1.5, 2.0, np.e):
    d = lambda n: 2 - 2 * np.exp(-np.pi * (th ** (n + 1) - th ** n) ** 2)
    print("(a) theta = %.3f: |V_0f-V_1f|^2 = %.4f, |V_1f-V_2f|^2 = %.4f, |V_2f-V_3f|^2 = %.4f" % (th, d(0), d(1), d(2)))

# (b) V-boundedness.  Frequencies k_j = kappa theta^j + delta_j (they exist for transcendental theta by Kronecker,
# with any small delta_j), f = J^(-1/2) sum e(k_j x).  G(n,m) = J^(-1) sum_{j+n=i+m} exp(-pi(delta_j th^n - delta_i th^m)^2),
# up to exponentially small terms.  Test c_n = 1/(L-n), n != L, whose trigonometric sum is bounded by pi-ish.
th = np.e / 2
for L in (4, 8, 16, 32, 64, 128):
    J = 20 * L; S = 3 * L
    delta = th ** (-float(L)) * rng.uniform(-1, 1, J)
    n = np.arange(1, S + 1)
    A = delta[:, None] * th ** n[None, :]                    # A[j, n-1]
    G = np.empty((S, S))
    for a in range(S):
        for b in range(a, S):
            q = b - a                                        # j + n = i + m  =>  j = i + q
            x = A[q:, a] - A[:J - q, b]
            G[a, b] = G[b, a] = np.exp(-np.pi * x ** 2).sum() / J
    c = np.array([0 if k == L else 1.0 / (L - k) for k in n])
    al = np.linspace(0, 1, 20001)
    sup = np.abs(np.exp(2j * np.pi * np.outer(al, n)) @ c).max()
    print("(b) L = %3d: |sum c_n V_n f| = %.3f, sup|sum c_n e(n a)| = %.3f, quotient %.3f, log L = %.2f" % (L, np.sqrt(c @ G @ c), sup, np.sqrt(c @ G @ c) / sup, np.log(L)))

# (c) general lacunary integers: first N exponents spaced by D >= J, next N exponents consecutive.
# f = J^(-1/2) sum_{j<=J} e(2^j x), f^ >= 0, Lebesgue measure on T: <f(2^a x), f(2^b x)> = (1-|a-b|/J)^+
for N, J in ((8, 64), (32, 1024), (128, 2 ** 14)):
    m = np.concatenate([np.arange(1, N + 1) * J, N * J + np.arange(1, N + 1)])
    g = np.maximum(0, 1 - np.abs(np.subtract.outer(m, m)) / J)
    aN, a2N = g[:N, :N].sum() / N ** 2, g.sum() / (2 * N) ** 2
    print("(c) N = %3d: |A_N f|^2 = %.4f, |A_2N f|^2 = %.4f: the norm grows, so Lemma 3 fails for this sequence" % (N, aN, a2N))

# (d) theta = 2, f = sum c_j e(2^j x) with slowly varying c_j: the ratio in (5) against 3(R-1)/(R+1)
J = 6000
c = np.sin(np.pi * (np.arange(J) + 0.5) / J)
r = np.correlate(c, c, "full")[J - 1:]
r = r / r[0]
for R in (2, 3, 4, 8, 16, 32, 64):
    N = 4
    k = np.arange(R * N)
    G = r[np.abs(np.subtract.outer(k, k))]
    u = np.zeros(R * N); u[:N] = 1.0 / N
    v = np.full(R * N, 1.0 / (R * N))
    print("(d) R = %2d: |A_N f - A_RN f|^2/(|A_N f|^2 - |A_RN f|^2) = %.4f, 3(R-1)/(R+1) = %.4f" % (R, (u - v) @ G @ (u - v) / (u @ G @ u - v @ G @ v), 3 * (R - 1) / (R + 1)))

# (e) spike blocks: law of the maximum over the ends of l = h^2 independent blocks, N_i = 2^i
for a in (1, 2, 3, 4, 5):
    h = 2 ** a; l = h * h; T = 4000
    X = h * rng.poisson(h ** -2.0, size=(T, l)) - 1 / h      # block averages (b -> infinity)
    A = np.zeros(T); M = np.zeros(T)
    for i in range(l):
        A = A / 2 + X[:, i] / 2                              # average up to the end of block i (N_i ~ half of all)
        M = np.maximum(M, np.abs(A))
    print("(e) h = %2d, log2 M ~ %4d: |max |A_N F| |_2 >= %.3f,  divided by sqrt(log2 M): %.3f, by loglog M: %.3f" % (h, l, np.sqrt((M ** 2).mean()), np.sqrt((M ** 2).mean()) / h, np.sqrt((M ** 2).mean()) / np.log(l * np.log(2))))
