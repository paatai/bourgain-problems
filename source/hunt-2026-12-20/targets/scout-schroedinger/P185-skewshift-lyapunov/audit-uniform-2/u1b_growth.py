# Second audit of Theorem U: does the supremum of the iterated sum at N = q grow like log q?  (case (c3) of Prop. A.4: opposite signs)
# Coarse grid (N points in xi', 4N points in xi), then refinement in xi' around the 40 best lines (step 1/(8N)).
import os; os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np, scipy.fft as sf, math, sys, time
from u1_weyl_sup import cf, chirp, digits_of, Mclass
def lines(c, sg, X):
    """for each xi' in X: max over xi of the iterated sum"""
    N = len(c); L = sf.next_fast_len(4 * N); b = c if sg > 0 else c.conj(); k = np.arange(N, dtype=float); out = np.empty(len(X)); B = max(1, 2**21 // L)
    for i in range(0, len(X), B):
        E = np.exp(2j * np.pi * np.outer(X[i:i+B], k)) * b; P = np.cumsum(E, axis=1); A = np.zeros_like(P); A[:, 1:] = P[:, :-1]; A *= c; out[i:i+B] = np.abs(sf.fft(A, L, axis=1)).max(axis=1)
    return out
def sup(c, sg):
    N = len(c); X = np.arange(N) / N; v = lines(c, sg, X); top = X[np.argsort(-v)[:40]]; Y = np.unique((top[:, None] + np.arange(-4, 5) / (8 * N)).ravel()); return max(v.max(), lines(c, sg, Y).max())
if __name__ == "__main__":
    g = [1, 1]
    while g[-1] < 40000: g.append(g[-1] + g[-2])
    fam = [("golden", g[i-1], g[i]) for i in (6, 8, 10, 12, 14, 16, 18, 20)] + [("all digits 2",) + cf([2] * k) for k in (3, 5, 7, 9, 10)] + [("all digits 14",) + cf([14] * k) for k in (1, 2, 3)] + [("[k^2, ..., 9, 4, 1]",) + cf([j * j for j in range(k, 0, -1)]) for k in (3, 4, 5)] + [("p = 1, outside",) + (1, q) for q in (100, 1000, 10000)]
    print("%-22s %6s %6s | S2(+)/q  S2(-)/q | increments per unit of log q" % ("p/q", "p", "q")); last = None
    for name, p, q in fam:
        t = time.time(); c = chirp(p, q, 1 / 64, q); a, b = sup(c, 1) / q, sup(c, -1) / q
        s = "" if last is None or last[0] != name else "%.3f %.3f" % ((a - last[2]) / math.log(q / last[1]), (b - last[3]) / math.log(q / last[1])); last = (name, q, a, b)
        print("%-22s %6d %6d | %.3f    %.3f   | %s   (%.0f s)" % (name, p, q, a, b, s, time.time() - t), flush=True)
