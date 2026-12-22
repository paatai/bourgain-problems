# Second audit of Theorem U, Part A.  Global suprema (not random samples) of the sums in (A.3) and (A.4).
# A shift of the interval I and a change of x, y only change the linear terms, so the suprema over I, x, y, beta, beta' depend only on N and alpha:
#   S1(N)    = sup_xi       |sum_{0<=n<N} e(alpha n^2/2 + xi n)|
#   S2(N,s') = sup_{xi,xi'} |sum_{0<=m<n<N} e(alpha n^2/2 + xi n + s'(alpha m^2/2 + xi' m))|,  s' = +1, -1.
# Computed with FFT on grids with 4N points per variable; for polynomials of degree N the grid maximum is at least cos(pi/8) = 0.92 times the supremum in one variable, 0.85 in two.
import os; os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np, scipy.fft as sf, math, sys, time
from fractions import Fraction
def cf(digits):
    x = Fraction(0)
    for a in reversed(digits): x = 1 / (a + x)
    return x.numerator, x.denominator
def digits_of(p, q):
    d = []
    while p: d.append(q // p); p, q = q % p, p
    return d
def Mclass(d):                                   # smallest M with a_{k-j} <= M (1+j)^2, over both expansions
    m1 = max([a / (1 + j)**2 for j, a in enumerate(reversed(d))] + [1.])
    if d and d[-1] >= 2: e = d[:-1] + [d[-1] - 1, 1]; m1 = min(m1, max([a / (1 + j)**2 for j, a in enumerate(reversed(e))] + [1.]))
    return m1
def chirp(p, q, eta, N):                         # e(alpha n^2/2), alpha = p/q + eta/q^2, exact residues
    n = np.arange(N, dtype=object); r = np.array([int(p * k * k % (2 * q)) for k in range(N)], dtype=float) / (2 * q)
    k = np.arange(N, dtype=float); return np.exp(2j * np.pi * (r + .5 * eta * (k / q)**2))
def S1(c): N = len(c); return np.abs(sf.fft(c, sf.next_fast_len(4 * N))).max()
def S2(c, sg, step=1):
    N = len(c); L = sf.next_fast_len(4 * N); b = c if sg > 0 else c.conj(); best = 0.; k = np.arange(N); B = max(1, 2**22 // L)
    xs = np.arange(0, L, step)
    for i in range(0, len(xs), B):
        X = xs[i:i+B]; E = np.exp(2j * np.pi * (np.outer(X, k) % L) / L) * b; P = np.cumsum(E, axis=1); A = np.zeros_like(P); A[:, 1:] = P[:, :-1]; A *= c
        best = max(best, np.abs(sf.fft(A, L, axis=1)).max())
    return best
if __name__ == "__main__":
    eta = 1 / 64; Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 2048
    fam = []
    g = [1, 1]
    while g[-1] < 20000: g.append(g[-1] + g[-2])
    for i in (6, 8, 10, 12, 14, 16, 18, 20): fam.append(("golden", g[i-1], g[i]))
    for k in (3, 5, 7, 9, 11): fam.append(("all digits 2",) + cf([2] * k))
    for k in (4, 6, 8): fam.append(("all digits 3",) + cf([3] * k))
    for d in ([4, 1], [9, 4, 1], [16, 9, 4, 1], [25, 16, 9, 4, 1]): fam.append(("extremal, M = 1: " + str(d),) + cf(d))
    for d in ([8, 2], [18, 8, 2], [32, 18, 8, 2]): fam.append(("extremal, M = 2: " + str(d),) + cf(d))
    for d in ([14], [56, 14], [126, 56, 14]): fam.append(("extremal, M = 14: " + str(d),) + cf(d))
    for d in ([1, 1, 1, 1, 1, 1, 14, 1, 1, 1, 1, 1, 1], [2, 14, 1, 2, 1, 14, 1, 1, 2]): fam.append((str(d),) + cf(d))
    fam.append(("outside of the class", 1, 4001)); fam.append(("outside of the class", 2000, 4001))
    print("eta = 1/64.  r1 = S1/(sqrt N Lambda), r2 = S2/(N Lambda^2), Lambda = 1+log(q/N); maxima over N = 2^j, 3*2^j <= min(q,%d), and N = q if q <= %d" % (Nmax, 2 * Nmax))
    print("%-34s %6s %6s %5s | %6s %6s | %6s %6s | %6s %6s | S1/sqrt q, S2+/q, S2-/q at N = q" % ("p/q", "p", "q", "M", "r1", "N", "r2 (+)", "N", "r2 (-)", "N"))
    for name, p, q in fam:
        M = Mclass(digits_of(p, q)); Ns = sorted(set([N for j in range(1, 20) for N in (2**j, 3 * 2**j) if N <= min(q, Nmax)] + ([q] if q <= 2 * Nmax else []))); R = {}; end = ""
        c = chirp(p, q, eta, max(Ns))
        for N in Ns:
            La = 1 + math.log(q / N); a = S1(c[:N]); b = S2(c[:N], 1); d = S2(c[:N], -1)
            for key, v in (("1", a / math.sqrt(N) / La), ("+", b / N / La**2), ("-", d / N / La**2)):
                if v > R.get(key, (0, 0))[0]: R[key] = (v, N)
            if N == q: end = "%.3f %.3f %.3f" % (a / math.sqrt(q), b / q, d / q)
        print("%-34s %6d %6d %5.1f | %6.3f %6d | %6.3f %6d | %6.3f %6d | %s" % (name[:34], p, q, M, *R["1"], *R["+"], *R["-"], end), flush=True)
