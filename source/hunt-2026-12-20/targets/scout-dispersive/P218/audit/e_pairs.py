# Pairs (m = 2, s = (1,-1)) in every dimension: an independent proof of Lemma 3 by linear algebra, with numerical illustrations.
# On Q_L put psi_2 = tau psi_1, tau = +-1. At interior points x (all neighbours in Q_L) the two eigenvalue equations give
#     sum_{y ~ x, tau_y != tau_x} psi_1(y) = c psi_1(x),     c = (E_1 - E_2)/(2 eps) != 0.                                       (P)
# The edges with tau_x != tau_y form a bipartite graph. Let A be its adjacency matrix on the N = (L-2)^d interior points. Conjugation with
# diag(tau) maps A to -A, so c and -c have the same multiplicity and dim ker(A - c) <= N/2. For given tau: c, E_1 and psi_1 on the
# b = L^d - (L-2)^d boundary points of Q_L are 2 + b parameters (one is lost by scaling), and psi_1 inside then lies in an affine space of
# dimension <= N/2. Since v_x = E_1 - eps sum_y psi_1(y)/psi_1(x), the interior part of v lies in a semialgebraic set of dimension
# <= 1 + b + N/2. This is < N, so D is a null set, as soon as N > 2 + 2b.
# Checked here: 1. the bound N/2 for random and structured tau (d = 1, 2, 3); 2. it is attained (dimer pattern, c = 1), so dim D is of order L^d/2;
# 3. a pair with equal squares on an 8 x 8 box built from the dimer pattern; 4. the smallest L with N > 2 + 2b.
import itertools
import numpy as np
rng = np.random.default_rng(2182)

def adjacency(tau):
    n = tau.size; idx = np.arange(n).reshape(tau.shape); A = np.zeros((n, n)); t = tau.ravel()
    for ax in range(tau.ndim):
        a = np.take(idx, range(tau.shape[ax] - 1), axis=ax).ravel(); b = np.take(idx, range(1, tau.shape[ax]), axis=ax).ravel()
        for i, j in zip(a, b):
            if t[i] != t[j]: A[i, j] = A[j, i] = 1
    return A

def max_mult(A):
    """largest multiplicity of a non-zero eigenvalue"""
    ev = np.sort(np.linalg.eigvalsh(A)); ev = ev[np.abs(ev) > 1e-7]
    best = run = 0; last = None
    for e in ev:
        run = run + 1 if last is not None and abs(e - last) < 1e-7 else 1
        best = max(best, run); last = e
    return best

for d, n in ((1, 30), (2, 6), (2, 10), (3, 4), (3, 6)):
    N = n ** d; worst = 0
    for _ in range(300 if N < 200 else 60):
        tau = np.where(rng.random((n,) * d) < rng.uniform(0.1, 0.9), 1, -1); worst = max(worst, max_mult(adjacency(tau)))
    pattern = np.array([1, -1, -1, 1])[np.arange(n) % 4]                     # + - - + + - - + ... in the first coordinate: a perfect matching
    dimer = np.broadcast_to(pattern.reshape((n,) + (1,) * (d - 1)), (n,) * d).copy()
    md = max_mult(adjacency(dimer))
    print("1. d=%d, %3d interior points: largest multiplicity of a non-zero eigenvalue, random tau %3d, dimer pattern %3d, bound N/2 = %g" % (d, N, worst, md, N / 2))
    assert worst <= N / 2 and md == N // 2

# exhaustive for small boxes
for shape in ((8,), (3, 3), (4, 3), (2, 2, 2)):
    N = int(np.prod(shape)); top = 0
    for bits in itertools.product((1, -1), repeat=N - 1):
        top = max(top, max_mult(adjacency(np.array((1,) + bits).reshape(shape))))
    print("1. all sign patterns on", shape, ": largest multiplicity", top, "<= N/2 =", N / 2)
    assert top <= N / 2

# 3. explicit pair on an 8 x 8 box, eps = 1, c = 1
L = 8; tau = np.ones((L + 2, L + 2)); tau[1:L + 1, 1:L + 1] = np.array([1, -1, -1, 1, 1, -1, -1, 1])[:, None]
# sign changes between the rows 1|2, 3|4, 5|6, 7|8 (row = first coordinate): psi_1 is equal on the two sites of each such edge
psi1 = rng.uniform(0.5, 2, (L + 2, L + 2)) * rng.choice([-1, 1], (L + 2, L + 2))
for i in (1, 3, 5, 7): psi1[i + 1, 1:L + 1] = psi1[i, 1:L + 1]
E1 = 0.7; E2 = E1 - 2.0
S = lambda f, i, j: f[i + 1, j] + f[i - 1, j] + f[i, j + 1] + f[i, j - 1]
v = np.zeros((L + 2, L + 2)); psi2 = tau * psi1
for i in range(1, L + 1):
    for j in range(1, L + 1): v[i, j] = E1 - S(psi1, i, j) / psi1[i, j]
for i in range(1, L + 1):                                                   # outer values of psi_2 from the equation at the boundary points
    for j in range(1, L + 1):
        out = [(a, b) for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)) if not (1 <= a <= L and 1 <= b <= L)]
        if out:
            a, b = out[0]; psi2[a, b] = 0; psi2[a, b] = (E2 - v[i, j]) * psi2[i, j] - S(psi2, i, j)
res = max(abs(S(p, i, j) + (v[i, j] - e) * p[i, j]) / (abs(v[i, j] * p[i, j]) + 1) for p, e in ((psi1, E1), (psi2, E2)) for i in range(1, L + 1) for j in range(1, L + 1))
dif = np.abs(psi1[1:-1, 1:-1] ** 2 - psi2[1:-1, 1:-1] ** 2).max()
print("3. 8 x 8 box, E_1 - E_2 = 2: largest relative residual of (3.1) %.1e, largest difference of the squares %.1e, smallest |psi_1| %.2f" % (res, dif, np.abs(psi1[1:-1, 1:-1]).min()))
assert res < 1e-12 and dif < 1e-12

# 4. smallest L for which the count proves that D is a null set, compared with the L of the claim (r_0 = 2, r = 5, S = 2(1+2d 5^(d-1))+1, L = 5S)
for d in (1, 2, 3, 4):
    L = 3
    while (L - 2) ** d <= 2 + 2 * (L ** d - (L - 2) ** d): L += 1
    print("4. d=%d: the count works from L = %d on (the claim takes L = %d)" % (d, L, 5 * (2 * (1 + 2 * d * 5 ** (d - 1)) + 1)))
print("all assertions passed")
