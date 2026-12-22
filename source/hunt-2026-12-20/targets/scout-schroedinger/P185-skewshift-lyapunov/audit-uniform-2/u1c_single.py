# Second audit of Theorem U, (A.3): global supremum (all I, x, y, beta) of the single sum for all dyadic N <= q and N = q, large q.
import os; os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np, scipy.fft as sf, math
from u1_weyl_sup import cf, digits_of, Mclass
def chirp(p, q, eta, N): k = np.arange(N, dtype=np.uint64); r = np.array([p * int(a) * int(a) % (2 * q) for a in range(N)], dtype=float) / (2 * q); return np.exp(2j * np.pi * (r + .5 * eta * (k.astype(float) / q)**2))
g = [1, 1]
while g[-1] < 400000: g.append(g[-1] + g[-2])
fam = [("golden", g[i-1], g[i]) for i in (12, 16, 20, 24, 28)] + [("all digits 2",) + cf([2] * k) for k in (8, 11, 14)] + [("all digits 14",) + cf([14] * k) for k in (2, 3, 4, 5)] + [("[k^2,...,4,1]",) + cf([j * j for j in range(k, 0, -1)]) for k in (4, 5, 6)] + [("[126,56,14]",) + cf([126, 56, 14]), ("[1,14,1,14,...]",) + cf([1, 14] * 4), ("p = 1, outside", 1, 10007), ("p = 1, outside", 1, 100003)]
print("%-16s %7s %7s | sup/(sqrt N Lambda(N)): at N = q, maximum over dyadic N < q (at N) | S1/sqrt q at N = q" % ("p/q", "p", "q"))
for name, p, q in fam:
    c = chirp(p, q, 1 / 64, q); f = lambda N: np.abs(sf.fft(c[:N], sf.next_fast_len(4 * N))).max() / math.sqrt(N) / (1 + math.log(q / N)); v = [(f(2**j), 2**j) for j in range(1, int(math.log2(q)) + 1)]; a = f(q); print("%-16s %7d %7d | %.3f  %.3f (%d) | %.3f" % (name, p, q, a, *max(v), a), flush=True)
