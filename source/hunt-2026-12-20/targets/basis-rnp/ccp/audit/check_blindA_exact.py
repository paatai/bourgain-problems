"""Independent exact check of BLIND-A.md, Section 2 (Steps 4-8) and of the constants of Section 3.
Written by the CCP auditor from the text alone.  Exact rational arithmetic (w = 3/2, eta = 1/100).

Part 1: the matrix of f -> 1_[0,s) f in the basis 1, w^k h_I is computed directly (integer inner products) and
        compared entry by entry with the sum of the five pieces T_1..T_5 (all cuts s = i/2^r, r <= 7).
Part 2: Lemma D (coefficients of 1_{A_i}, and the final inequality for r <= 300).
Part 3: all numerical constants of Steps 5-8 and of Section 3.
Part 4: exact norms of the truncation in three models of (x_0, D_I x_I), valid for every F.
"""
from fractions import Fraction as Fr
import random
import numpy as np

w = Fr(3, 2)
eta = Fr(1, 100)
rho = (1 + eta) ** 2
ok_all = True


def report(name, cond):
    global ok_all
    ok_all &= bool(cond)
    print(("ok   " if cond else "FAIL ") + name)


def dyadic(r):
    return [(k, j) for k in range(r) for j in range(2 ** k)]


def haar_int(r):
    N = 2 ** r
    rows = [np.ones(N, dtype=np.int64)]
    for k, j in dyadic(r):
        L = N >> k
        v = np.zeros(N, dtype=np.int64)
        v[j * L:j * L + L // 2] = 1
        v[j * L + L // 2:(j + 1) * L] = -1
        rows.append(v)
    return np.array(rows)


def branch_data(r, i):
    """I_k, e_k, beta_k, b_k straight from the definitions in Lemma C."""
    N = 2 ** r
    out = []
    for k in range(r):
        L = N >> k
        j = i // L
        left = i < j * L + L // 2
        beta = Fr(i - j * L, L)
        plus = min(i, j * L + L // 2) - j * L
        minus = max(0, i - (j * L + L // 2))
        out.append(((k, j), 1 if left else -1, beta, Fr(plus - minus, L)))
    return out


# ---------------------------------------------------------------- Part 1
bad_entries = bad_range = cuts = 0
max_b = Fr(0)
for r in range(1, 8):
    N = 2 ** r
    H = haar_int(r)
    idx = {I: a + 1 for a, I in enumerate(dyadic(r))}
    lev = [None] + [k for k, _ in dyadic(r)]
    wt = [Fr(1)] + [w ** k for k, _ in dyadic(r)]
    inv = [Fr(1)] + [Fr(2) ** k / w ** k for k, _ in dyadic(r)]
    for i in range(1, N):
        cuts += 1
        G = H[:, :i] @ H[:, :i].T                     # N * integral over [0,s) of h_I h_J
        s = Fr(i, N)
        T = {}
        br = branch_data(r, i)
        on = {b[0]: k for k, b in enumerate(br)}
        T[(0, 0)] = s                                  # T_1
        for I, a in idx.items():
            if I not in on:
                L = N >> I[0]
                beta = 1 if (I[1] + 1) * L <= i else 0
                if not (beta == 1 or I[1] * L > i):    # I inside [0,s) or disjoint from it
                    bad_range += 1
                if beta:
                    T[(a, a)] = Fr(1)                  # T_1
        for k, (I, e, beta, b) in enumerate(br):
            a = idx[I]
            if not (0 <= b <= Fr(1, 2) and 0 <= beta < 1):
                bad_range += 1
            if b != (beta if e == 1 else 1 - beta):
                bad_range += 1
            max_b = max(max_b, b)
            T[(a, a)] = T.get((a, a), 0) + beta        # T_1
            T[(a, 0)] = b / w ** k                     # T_2
            T[(0, a)] = (w / 2) ** k * b               # T_3
            for l in range(1, k + 1):                  # T_4
                I2, e2, _, _ = br[k - l]
                T[(idx[I2], a)] = (w / 2) ** l * e2 * b
            for l in range(1, r - k):                  # T_5
                I2, _, _, b2 = br[k + l]
                T[(idx[I2], a)] = e * b2 / w ** l
        nz = {(int(x), int(y)) for x, y in zip(*np.nonzero(G))} | set(T)
        for (row, col) in nz:
            direct = Fr(int(G[row, col]), N) * wt[col] * inv[row]
            if direct != T.get((row, col), 0):
                bad_entries += 1
report("Part 1: matrix of 1_[0,s) = T_1+...+T_5, all %d cuts, r <= 7: %d wrong entries" % (cuts, bad_entries), bad_entries == 0)
report("Part 1: 0 <= b_k <= 1/2, b_k = beta_k or 1-beta_k, 0 <= beta_k < 1, (5.2); max b_k = %s" % max_b, bad_range == 0)

# ---------------------------------------------------------------- Part 2
bad = 0
for r in range(1, 8):
    N = 2 ** r
    H = haar_int(r)
    for i in range(N):
        for a, (k, j) in enumerate(dyadic(r)):
            c = Fr(2 ** k * int(H[a + 1, i]), N)
            inside = j == i // (N >> k)
            if (abs(c) != (Fr(2 ** k, N) if inside else 0)):
                bad += 1
report("Lemma D: coefficients of 1_{A_i} are +-2^{k-r} on the branch, else 0", bad == 0)
report("Lemma D: 2^-r (1 + 2(1+eta) sum_{k<r} (4/3)^k) <= 6(1+eta)(2/3)^r, r = 1..300",
       all(Fr(1, 2 ** r) * (1 + 2 * (1 + eta) * sum(Fr(4, 3) ** k for k in range(r))) <= 6 * (1 + eta) * Fr(2, 3) ** r
           for r in range(1, 301)))

# ---------------------------------------------------------------- Part 3
half = Fr(1, 2)
geo = lambda q: 1 / (1 - q)
t2 = half * geo(1 / w) * 2
t3 = half * geo(w / 2) * 2
t4 = (w / 2) * geo(w / 2) * half * 4
t5 = (1 / w) * geo(1 / w) * half * 4
print("     pieces of Lemma C in units (1+eta)^3 ||u||: T1 2, T2 %s, T3 %s, T4 %s, T5 %s" % (t2, t3, t4, t5))
report("Lemma C: 2+3+4+6+4 = 19", (t2, t3, t4, t5) == (3, 4, 6, 4) and 2 + t2 + t3 + t4 + t5 == 19)
c_basis = 19 * (1 + eta) ** 4 + (2 + eta) ** 2
report("Step 7: 19(1+eta)^4 + (2+eta)^2 = %.6f < 23.82" % c_basis, c_basis < Fr(2382, 100))
report("Step 7: 200*6(1+eta) = 1212", 200 * 6 * (1 + eta) == 1212)
report("Step 7: 2 sqrt2/3 < 1", Fr(8, 9) < 1)
sigma = (1 + eta) / 200
report("Step 8: sigma = 0.00505", sigma == Fr(505, 100000))
K = (1 + sigma) / (1 - sigma) * Fr(2382, 100)
report("Step 8: (1+sigma)/(1-sigma) < 1.0102 and constant %.6f < 24.1 < 25" % K,
       (1 + sigma) / (1 - sigma) < Fr(10102, 10000) and K < Fr(241, 10))
for n in (1, 2, 3, 10, 100, 10 ** 4):
    r = 1
    while Fr(8, 9) ** r > Fr(1, (1212 * n * n) ** 2):
        r += 1
    # (7.2) squared: 36 (1+eta)^2 (4/9)^r <= tau^2/(n^2 2^r), tau = 1/(200 n)
    good = 36 * (1 + eta) ** 2 * Fr(4, 9) ** r <= Fr(1, (200 * n) ** 2 * n * n * 2 ** r)
    report("Step 7: n = %d: least r = %d satisfies (7.2)" % (n, r), good)
report("Section 3: 1.01*(2*25+1) = 51.51 < 52", Fr(101, 100) * 51 < 52)
report("Section 3 (B1): (3/4 - 1/4) d/(2c) = d/(4c), complex d/(8c)", (Fr(3, 4) - Fr(1, 4)) / 2 == Fr(1, 4))
report("Section 3 (B2): (3/4)(2/3) delta = delta/2, (3/4)(4/3) = 1", Fr(3, 4) * Fr(2, 3) == half and Fr(3, 4) * Fr(4, 3) == 1)
gen = lambda w: 2 + w / (w - 1) + 2 / (2 - w) + 2 * w / (2 - w) + 2 / (w - 1)
report("Section 4, item 10: general w gives 19 at w = 3/2", gen(w) == 19)
ws = [1.4143 + 0.0001 * a for a in range(5800)]
print("     minimum of the general constant over sqrt2 < w < 2: %.4f at w = %.4f" % min((gen(x), x) for x in ws))

# ---------------------------------------------------------------- Part 4
# Models with exact operator norms for every F (the matrix acts on F-valued vectors):
#   "l1":  ||x_0|| + 2 sum ||x_I||;  "linf": max(||x_0||, ||x_I||);
#   "c":   J_0 x = constant sequence, J_k x = x 1_[k,oo) in c(F): max(||x_0||, ||x_0 + x_I||).
# All three satisfy Lemma B with eta = 0.  Off the branch the matrix is 0 or 1; two extra coordinates represent this.
W = 1.5


def branch_matrix(bits):
    """matrix on (x_0, x_{I_0..I_{r-1}}, x_in, x_out); s = 0.bits; exact binary fractions as floats"""
    r = len(bits)
    tail = [0.0] * (r + 1)
    for k in range(r - 1, -1, -1):
        tail[k] = (bits[k] + tail[k + 1]) / 2          # beta_k
    beta = tail[:r]
    e = [1 if b == 0 else -1 for b in bits]
    b = [beta[k] if e[k] == 1 else 1 - beta[k] for k in range(r)]
    M = np.zeros((r + 3, r + 3))
    M[0, 0] = beta[0]
    M[r + 1, r + 1] = 1.0
    for k in range(r):
        M[k + 1, 0] = b[k] * W ** -k
        M[0, k + 1] = (W / 2) ** k * b[k]
        M[k + 1, k + 1] = beta[k]
        for l in range(1, k + 1):
            M[k - l + 1, k + 1] = (W / 2) ** l * e[k - l] * b[k]
        for l in range(1, r - k):
            M[k + l + 1, k + 1] = W ** -l * e[k] * b[k + l]
    return M


def model_norms(M):
    q = M.shape[0]
    d = np.array([1.0] + [2.0] * (q - 1))
    l1 = ((d[:, None] * np.abs(M)).sum(0) / d).max()
    linf = np.abs(M).sum(1).max()
    A = np.eye(q); A[:, 0] = 1.0                       # t = A x, t_0 = x_0, t_I = x_0 + x_I
    B = np.eye(q); B[1:, 0] = -1.0                     # x = B t
    c = np.abs(A @ M @ B).sum(1).max()
    return l1, linf, c


best = [0.0, 0.0, 0.0]
for r in range(1, 12):
    for i in range(1, 2 ** r):
        v = model_norms(branch_matrix([(i >> (r - 1 - k)) & 1 for k in range(r)]))
        best = [max(x, y) for x, y in zip(best, v)]
print("     all cuts, r <= 11: exact norms  l1 %.3f  linf %.3f  c %.3f" % tuple(best))
random.seed(5)
for r in (40, 80):
    for t in range(1500):
        p = random.choice([0.5, 0.2, 0.8])
        bits = [int(random.random() < p) for _ in range(r)]
        if t < 60:
            per = [int(random.random() < 0.5) for _ in range(1 + t % 6)]
            bits = (per * r)[:r]
        if not any(bits):
            continue
        v = model_norms(branch_matrix(bits))
        best = [max(x, y) for x, y in zip(best, v)]
print("     with random and periodic cuts, r = 40, 80:   l1 %.3f  linf %.3f  c %.3f" % tuple(best))
report("Part 4: all exact model norms <= 19", max(best) <= 19)
print("ALL OK" if ok_all else "SOME CHECK FAILED")
