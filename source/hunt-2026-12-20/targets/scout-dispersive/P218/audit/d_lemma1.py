# Referee's floating point illustrations for Lemma 1, part (a), and the attempts to break (b). Evidence, not proof. One core, numpy only.
import numpy as np
rng = np.random.default_rng(218)

def lap(dims):
    n = int(np.prod(dims)); idx = np.arange(n).reshape(dims); A = np.zeros((n, n))
    for ax in range(len(dims)):
        a = np.take(idx, range(dims[ax] - 1), axis=ax).ravel(); b = np.take(idx, range(1, dims[ax]), axis=ax).ravel()
        A[a, b] = A[b, a] = 1
    return A

# 1. identity (1.1) and derivative (1.2), three general bounded perturbations, matrices of size 12
n, m = 12, 3
S = lambda: (lambda X: (X + X.T) / 2)(rng.normal(size=(n, n)))
A, W = S() * 3, [S() for _ in range(m)]
H = lambda t: A + sum(t[k] * W[k] for k in range(m))
t = rng.normal(size=m); J = [1, 5, 9]; h = 1e-6; err1 = err2 = 0
E0, U0 = np.linalg.eigh(H(t))
for _ in range(20):
    s = t + 0.05 * rng.normal(size=m); E1, U1 = np.linalg.eigh(H(s))
    for j in J:
        lhs = (E1[j] - E0[j]) * (U0[:, j] @ U1[:, j]); rhs = sum((s[k] - t[k]) * (U0[:, j] @ W[k] @ U1[:, j]) for k in range(m))
        err1 = max(err1, abs(lhs - rhs))
for k in range(m):
    d = np.zeros(m); d[k] = h
    num = (np.linalg.eigh(H(t + d))[0] - np.linalg.eigh(H(t - d))[0]) / (2 * h)
    err2 = max(err2, max(abs(num[j] - U0[:, j] @ W[k] @ U0[:, j]) for j in J))
print("1. (1.1): largest error %.1e; derivative of E_j in t_k minus <phi_j,W_k phi_j>: %.1e" % (err1, err2))

# 2. part (a): phi(x) = -t phi(y) g(E), g(E) = <delta_x,(A-E)^{-1} delta_y>, on a 4 x 4 box
dims = (4, 4); N = 16; L4 = lap(dims); V = rng.random(N) * 3; y = 5; tt = V[y]; V0 = V.copy(); V0[y] = 0
E, U = np.linalg.eigh(L4 + np.diag(V)); worst = 0
for j in range(N):
    G = np.linalg.solve(L4 + np.diag(V0) - E[j] * np.eye(N), np.eye(N)[:, y])
    worst = max(worst, np.abs(U[:, j] + tt * U[y, j] * G).max())
print("2. phi(x) + t phi(y) g(E) for all x and all 16 eigenvectors: largest error %.1e" % worst)

# 3. averaged bound (Aizenman-Warzel 2009, Lemma 3.2; sum over pairs): E sum |det(|psi_i(x_k)|^2)| 1(E_1 in I_1, E_2 in I_2) <= 2 rho^2 |I_1||I_2|
Lp = lap((8,)); x1, x2 = 3, 4; T = 2000000; batch = 20000
for w, boxes in ((2.0, [((0.2, 0.5), (1.6, 1.9)), ((-0.6, -0.3), (2.3, 2.6)), ((0.9, 1.0), (1.0, 1.1))]),
                 (12.0, [((3.0, 4.0), (8.0, 9.0)), ((5.0, 6.0), (5.0, 6.0))]), (60.0, [((10.0, 16.0), (40.0, 46.0)), ((30.0, 33.0), (30.0, 33.0))])):
    rho = 1 / w; acc = np.zeros((len(boxes), 2))
    for _ in range(T // batch):
        VV = w * rng.random((batch, 8)); HH = np.broadcast_to(Lp, (batch, 8, 8)).copy(); HH[:, np.arange(8), np.arange(8)] = VV
        EE, UU = np.linalg.eigh(HH); a, b = UU[:, x1, :] ** 2, UU[:, x2, :] ** 2
        D = np.abs(a[:, :, None] * b[:, None, :] - a[:, None, :] * b[:, :, None])
        for q, (I1, I2) in enumerate(boxes):
            ind = ((EE > I1[0]) & (EE < I1[1]))[:, :, None] * ((EE > I2[0]) & (EE < I2[1]))[:, None, :]
            val = (D * ind).sum((1, 2)); acc[q] += [val.sum(), (val ** 2).sum()]
    for q, (I1, I2) in enumerate(boxes):
        mean = acc[q, 0] / T; se = np.sqrt((acc[q, 1] / T - mean ** 2) / T); bound = 2 * rho ** 2 * (I1[1] - I1[0]) * (I2[1] - I2[0])
        print("3. path of 8 sites, V uniform on [0,%g], I_1=%s I_2=%s: mean/bound = %.3f +- %.3f" % (w, I1, I2, mean / bound, se / bound))

# 4. two wells: V = 0 at the wells, V = 4 elsewhere on a path of 25 sites (symmetric); one well raised by delta. largest 2 x 2 determinant and splitting
for R in (4, 8, 12):
    for delta in (0.0, 1e-6, 1e-4, 1e-2):
        V = np.full(25, 4.0); i1 = 12 - R // 2; i2 = i1 + R; V[i1] = 0; V[i2] = delta
        E, U = np.linalg.eigh(-lap((25,)) + np.diag(V)); p, q = U[:, 0] ** 2, U[:, 1] ** 2
        det = np.abs(np.outer(p, q) - np.outer(q, p)).max(); tau = (E[1] - E[0])
        print("4. distance %2d, delta %.0e: E_2-E_1 = %.2e, max |det| = %.2e, two-level prediction for the ratio delta/(E_2-E_1): %.2e" % (R, delta, tau, det, delta / tau))

# 5. constant potential on a box: squares of the eigenfunctions of E and 2v-E agree (v is in D); after a random change they do not
dims = (4, 5); A = lap(dims); n = 20
for name, V in (("V constant", np.full(n, 0.7)), ("V random  ", 0.7 + 0.1 * rng.random(n))):
    E, U = np.linalg.eigh(A + np.diag(V)); best = min(np.abs(U[:, i] ** 2 - U[:, n - 1 - i] ** 2).max() for i in range(n // 2))
    print("5. 4 x 5 box, %s: smallest max-norm distance of |psi_E|^2 and |psi_E'|^2 over the 10 mirror pairs: %.1e" % (name, best))
