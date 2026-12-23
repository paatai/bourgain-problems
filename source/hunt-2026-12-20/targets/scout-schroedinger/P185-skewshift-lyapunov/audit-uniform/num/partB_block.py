"""Auditor A, Lemma C.1 (sewing lemma for one block): sup over random x, y, kappa and over ALL initial pieces J of the block of
   |X_J| / (delta t^{2/5}), |XX_J| / (delta^2 t^{4/5}), |P_J - 1 - X_J - XX_J| / (delta^3 t^{6/5}),  t = #J/q,   and of the full block (t = 1).  Complex height tau = 1."""
import numpy as np, math, sys, time
sys.argv = sys.argv or [""]
rng = np.random.default_rng(7); t0 = time.time()
def val(a):
    p0, q0, p1, q1 = 1, 0, 0, 1
    for c in a: p0, q0, p1, q1 = p1, q1, c * p1 + p0, c * q1 + q0
    return p1, q1
def nrm(M): # operator norm of 2x2 complex, arrays (2,2,S)
    a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]; f = abs(a)**2 + abs(b)**2 + abs(c)**2 + abs(d)**2; g = abs(a * d - b * c)
    return np.sqrt((f + np.sqrt(np.maximum(f * f - 4 * g * g, 0))) / 2)
def mul(A, B): return np.array([[A[0, 0] * B[0, 0] + A[0, 1] * B[1, 0], A[0, 0] * B[0, 1] + A[0, 1] * B[1, 1]], [A[1, 0] * B[0, 0] + A[1, 1] * B[1, 0], A[1, 0] * B[0, 1] + A[1, 1] * B[1, 1]]])
def run(p, q, delta, eta, S=1500, tau=1.0):
    x = rng.random(S); y = rng.random(S); vt = rng.random(S); eps = eta / q**2; I = np.zeros((2, 2, S), complex); I[0, 0] = I[1, 1] = 1; P = I.copy(); X = np.zeros_like(I); XX = np.zeros_like(I); c = 1j * delta / math.sqrt(q)
    r1 = r2 = r3 = 0
    for n in range(q):
        th = y + n * x + ((n * (n - 1) // 2 * p) % q) / q + n * (n - 1) / 2 * eps; v = np.cos(2 * np.pi * th + 1j * tau); e_ = np.exp(2j * np.pi * vt * n); W = c * v * np.array([[np.ones(S), 1 / e_], [-e_, -np.ones(S)]])
        XX = XX + mul(W, X); X = X + W; P = P + mul(W, P); t = (n + 1) / q
        if n % max(1, q // 400) == 0 or n == q - 1 or n < 30:
            a, b, d = nrm(X).max() / delta, nrm(XX).max() / delta**2, nrm(P - I - X - XX).max() / delta**3; r1 = max(r1, a / t**.4); r2 = max(r2, b / t**.8); r3 = max(r3, d / t**1.2)
    return r1, r2, r3, a, b, d
print("delta = 0.1, eta = 1/64, tau = 1, 1500 random (x, y, kappa):  sup over initial pieces | full block")
for name, ds in (("golden", [[1] * k for k in (5, 8, 11, 14, 17)]), ("sqrt2", [[2] * k for k in (3, 5, 7, 9)]), ("digits (1+j)^2 from the end", [[4, 2], [9, 4, 2], [16, 9, 4, 2], [25, 16, 9, 4, 2]]), ("p = 1 (outside)", [[13], [89], [610], [4001]]), ("p/q near 1/2 (outside)", [[2, 45], [2, 305], [2, 2000]])):
    for a in ds:
        p, q = val(a)
        if q > 6000: continue
        r = run(p, q, .1, 1 / 64); print("  %-28s %5d/%-5d | %.2f %.2f %.2f | %.2f %.2f %.2f   [%.0f s]" % (name, p, q, *r, time.time() - t0)); sys.stdout.flush()
