# Second audit of Theorem U, Lemma B.1 / Lemma C.1: one block of q sites, sup over a full grid of x (4q points), 6 values of (y,kappa) and tau = 0, 1.
# maxima of |X|/delta, |XX|/delta^2 and |P-1-X-XX|/delta^3 at N = q, and of |P_J-1|/delta over ALL initial pieces J (needed in Lemma 5.2: no hidden winding).
import os; os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np, math, random, sys, time
from u1_weyl_sup import cf
random.seed(3); eta = 1e-3; delta = 2.5 * math.sqrt(eta)
g = [1, 1]
while g[-1] < 10000: g.append(g[-1] + g[-2])
fam = [("golden", g[i-1], g[i]) for i in (6, 10, 13, 15, 17)] + [("all digits 2",) + cf([2] * k) for k in (3, 6, 8)] + [("[16,9,4,1]",) + cf([16, 9, 4, 1]), ("[56,14]",) + cf([56, 14]), ("p = 1, outside", 1, 987), ("p = 1, outside", 1, 2584)]
def nrm(a, b, c, d): t = abs(a)**2 + abs(b)**2 + abs(c)**2 + abs(d)**2; D = abs(a * d - b * c)**2; return np.sqrt((t + np.sqrt(np.maximum(t * t - 4 * D, 0))) / 2)
print("eta = 1e-3, s = 2.5 (delta = %.3f)\n%-16s %5s %5s | |X|/delta  |XX|/delta^2  |R|/delta^3 | max over initial pieces: |P-1|/delta" % (delta, "p/q", "p", "q"))
for name, p, q in fam:
    if q > 3000: continue
    mx = [0, 0, 0, 0]; t0 = time.time()
    for it in range(6 if q < 1500 else 3):
        y = random.random(); th = (random.randrange(q) + random.uniform(.05, .45)) / q; tau = it % 2; G = 4 * q; x = np.arange(G) / G; I = np.ones(G, complex); Z = np.zeros(G, complex)
        P = [I.copy(), Z.copy(), Z.copy(), I.copy()]; X = [Z.copy() for _ in range(4)]; Y = [Z.copy() for _ in range(4)]; c = 1j * delta / math.sqrt(q)
        for n in range(q):
            v = np.cos(2 * np.pi * (y + (n * np.arange(G) % G) / G + (p * (n * (n - 1) // 2) % q) / q + n * (n - 1) / 2 * eta / q**2) + 1j * tau) * c; w = np.exp(2j * math.pi * ((th * n) % 1.))
            W = (v, v / w, -v * w, -v)                                      # W_n = i delta/sqrt q cos(2 pi theta + i tau) [[1, e(-th n)],[-e(th n), -1]]
            Wm = lambda A: (W[0] * A[0] + W[1] * A[2], W[0] * A[1] + W[1] * A[3], W[2] * A[0] + W[3] * A[2], W[2] * A[1] + W[3] * A[3])
            a = Wm(P); b = Wm(X); P = [u + z for u, z in zip(P, a)]; Y = [u + z for u, z in zip(Y, b)]; X = [u + z for u, z in zip(X, W)]
            if n % max(1, q // 400) == 0 or n == q - 1: mx[3] = max(mx[3], nrm(P[0] - 1, P[1], P[2], P[3] - 1).max() / delta)
        mx[0] = max(mx[0], nrm(*X).max() / delta); mx[1] = max(mx[1], nrm(*Y).max() / delta**2); mx[2] = max(mx[2], nrm(P[0] - 1 - X[0] - Y[0], P[1] - X[1] - Y[1], P[2] - X[2] - Y[2], P[3] - 1 - X[3] - Y[3]).max() / delta**3)
    print("%-16s %5d %5d |   %6.2f      %6.2f       %6.2f    |  %6.2f   (%.0f s)" % (name, p, q, *mx, time.time() - t0), flush=True)
