# AI-generated (second audit of P027). Independent dual proof of the lower bound, tested on explicit functions.
#
# Let w(f) = ((rho*f)(s))_{s in G}, |G| = nN, norm of X_n = max( sup|x_s| , (N^-1 sum |x_s|^2)^(1/2) ).
# Take F_0 with ||F_0||_inf = sigma and negative coefficients F_0^(-4^j) = n^(-1/2), all other negative ones 0
# (Nehari: sigma = norm of the Hankel matrix with these entries; Paley says sigma <= 2).
# F = F_0 - n^(-1/2) sum_j z^(-4^j) is ANALYTIC.  For every extension V : C(T) -> X_n of w
#     (1/nN) sum_s V(F(s^-1 .))_s = (rho*F)(1)            (only V = w on analytic functions is used)
#     | same number |  <= ||V|| ( sigma + n^(-1/2) * n * n^(-1/2) ) = ||V|| (sigma + 1).
# Hence ||V|| >= |(rho*F)(1)| / (sigma+1) =: LB, no weak* limit, no theorem of F. and M. Riesz.
#
# On A:  ||w|A|| <= UB := max( ||rho||_1 , sqrt(n) sup_{k>=0} |rho^(k)| ).
# Kernels:  (R) one amplitude a:  rho^(sum eps_j 4^j) = 2 (a/2)^|eps| if sum eps_j = -1, else 0.
#           (L) the kernel of Lemma 6 of the paper.
import numpy as np, sys
from math import sqrt, pi, log

def kernel(n, L, kind):
    """values of rho on the grid of L points, from the product formula (quadrature in zeta exact for Q > n+1)"""
    Q = 2 * n + 4
    t = 2 * pi * np.arange(L) / L
    if kind == "R":
        a = min(1.0, 4 ** (1 / 3) * n ** (-1 / 6)); ys = [(a, 1.0)]
    else:
        nu = 1
        while 2.0 ** (-nu) > n ** -0.5 + 1e-15: nu += 1
        M = 8 * (n + 2 * nu) + 16; y = 2 * pi * np.arange(M) / M
        F = np.ones(M)
        for k in range(1, nu): F += 2 * (1 - k / nu) * np.cos(k * y)
        w = np.sin(nu * y) * F / M; ys = [(np.sin(y[i]), w[i]) for i in range(M) if abs(w[i]) > 1e-15]
    rho = np.zeros(L, complex)
    for q in range(Q):
        z = np.exp(2j * pi * q / Q)
        cs = [np.cos(((4 ** j * np.arange(L, dtype=np.int64)) % L) * (2 * pi / L) + 2 * pi * q / Q) for j in range(1, n + 1)]
        for a, w in ys:
            p = np.ones(L)
            for c in cs: p *= 1 + a * c
            rho += 2 * z * w / Q * p
    return rho, (ys[0][0] if kind == "R" else None)

def top_singular(n, L, iters=4000):
    """top singular pair of the Hankel matrix alpha_{i+l}, i>=1, l>=0, by power iteration with FFT"""
    K = 4 ** n; al = np.zeros(L)
    for j in range(1, n + 1): al[L - 4 ** j] = n ** -0.5            # coefficients at -4^j
    fal = np.fft.ifft(al) * L                                      # values of sum alpha z^(-4^j)
    def gam(u):                                                    # u: coefficients l=0..K-1 -> v: i=1..K
        x = np.zeros(L); x[:K] = u
        c = np.fft.fft(np.fft.ifft(x) * L * fal).real / L
        return c[L - np.arange(1, K + 1)]
    def gamT(v):
        x = np.zeros(L); x[L - np.arange(1, K + 1)] = v
        c = np.fft.fft(np.fft.ifft(x) * L * fal.conj()).real / L
        return c[:K]
    u = np.ones(K) / sqrt(K); s = 0
    for it in range(iters):
        v = gam(u); s1 = np.linalg.norm(v); u2 = gamT(v / s1); u2 /= np.linalg.norm(u2)
        if np.linalg.norm(u2 - u) < 1e-13: u = u2; break
        u = u2
    v = gam(u); s = np.linalg.norm(v)
    return s, u, v / s, fal, it

if __name__ == "__main__": print(" kind  n   a      M=||rho||_1  sup_{k>=0}  UB=||w|A||<=   sigma    F analytic?   |F_0|<=   |(rho*F)(1)|   LB    LB/UB")
RUNS = (("R", int(sys.argv[1]) if len(sys.argv) > 1 else 8), ("L", 6)) if __name__ == "__main__" else ()
for kind, nmax in RUNS:
    for n in range(1, nmax + 1):
        L = 16 * 4 ** n
        rho, a = kernel(n, L, kind)
        M = np.mean(np.abs(rho)); co = np.fft.fft(rho) / L
        kpos = co[: L // 2]; sup = np.max(np.abs(kpos))
        kap = np.array([co[L - 4 ** j] for j in range(1, n + 1)])
        UB = max(M, sqrt(n) * sup)
        s, u, v, fal, it = top_singular(n, L)
        x = np.zeros(L); x[: 4 ** n] = u; up = np.fft.ifft(x) * L
        x = np.zeros(L); x[L - np.arange(1, 4 ** n + 1)] = v; vm = np.fft.ifft(x) * L
        F0 = s * vm / up
        F = F0 - fal
        cF = np.fft.fft(F) / L
        neg = np.max(np.abs(cF[L // 2:]))
        val = abs(np.sum(co[: L // 2] * cF[: L // 2]))              # sum_{k>=0} rho^(k) F^(k) = (rho*F)(1)
        LB = val / (s + 1)
        print(f"  {kind}   {n:2d}  {a if a else 0:5.3f}   {M:8.5f}    {sup:8.5f}    {UB:8.5f}    {s:7.5f}    {neg:8.1e}   {np.max(np.abs(F0)):7.5f}   {val:9.5f}   {LB:7.4f}  {LB/UB:6.3f}   (kappa {abs(kap[0]):.4f}, it {it})")
