#!/usr/bin/env python3
# AI-generated (hunt worker, 2026-12-21). Illustration only: NOT part of any proof.
"""
Illustration of Theorem 5 in CONSTRUCTOR.md (Rademacher-Sidon does not imply
tensor-2 Sidon).

Notation, as in CONSTRUCTOR.md section 5:
  L >= 1, N = 2^L - 1, Y = Z_2^L, w_n(y) = (-1)^{popcount(n & y)}, n = 1..N.
  S_x(y) = sum_n x_n w_n(y) for x in {-1,1}^N.
  U_t = {x : max_y |S_x(y)| <= t} with the uniform probability, p = |U_t|/2^N.
  u_n(x) = x_n on U_t, v_n(y) = w_n(y) on Y.
  On T = U_t x Y: f_n = (u_n + v_n)/sqrt2, g_n = (u_n - v_n)/sqrt2.
To stay in exact integer arithmetic the script uses F_n = sqrt2 f_n = x_n + w_n(y)
and G_n = sqrt2 g_n = x_n - w_n(y).

Part A (exact integers): U_t for L = 3, 4; |U_t| >= 2^(N-1) for the threshold
  t_N = sqrt(2N log(4N+4)) of the proof; invariance of U_t; exact
  orthonormality of u, f, g; the identity
  f_n(s)f_n(s') - g_n(s)g_n(s') = u_n(x)v_n(y') + v_n(y)u_n(x');
  the exact sup of the tensor-2 sum with a = -b = 1/(2N).
Part B (exact rationals, L = 3; Monte Carlo over signs, L = 4): the Rademacher
  average E||sum eps_n a_n f_n + eps'_n b_n g_n||_inf against the proved lower
  bound (p/sqrt2) sum_n max(|a_n|,|b_n|).
Part C (Monte Carlo over x, L = 6..16): p(t_N) and the proved lower bound N/t_N
  for the tensor-2 Sidon constant, next to the proved RS bound 4 sqrt2.
Part D (exact, L = 3): the tensor-3 sum with the same coefficients is not small
  (it equals sqrt2 at the diagonal point), as Theorem 1 requires.
"""
import math
from fractions import Fraction

import numpy as np

RNG = np.random.default_rng(20261221)


def walsh_matrix(L):
    """W[y, n-1] = w_n(y) for y in Z_2^L, n = 1..N."""
    N = 2 ** L - 1
    W = np.empty((N + 1, N), dtype=np.int64)
    for y in range(N + 1):
        for n in range(1, N + 1):
            W[y, n - 1] = -1 if bin(n & y).count("1") % 2 else 1
    return W


def all_sign_vectors(N):
    idx = np.arange(2 ** N, dtype=np.int64)[:, None]
    bits = (idx >> np.arange(N, dtype=np.int64)[None, :]) & 1
    return (1 - 2 * bits).astype(np.int64)


def fwht_rows(a):
    """Unnormalised Walsh-Hadamard transform of each row (length 2^L)."""
    a = a.astype(np.int64).copy()
    K, n = a.shape
    h = 1
    while h < n:
        a = a.reshape(K, n // (2 * h), 2 * h)
        lo = a[:, :, :h].copy()
        hi = a[:, :, h:].copy()
        a[:, :, :h] = lo + hi
        a[:, :, h:] = lo - hi
        a = a.reshape(K, n)
        h *= 2
    return a


def t_proof(N):
    return math.sqrt(2 * N * math.log(4 * N + 4))


def build_U(L, t):
    N = 2 ** L - 1
    W = walsh_matrix(L)
    X = all_sign_vectors(N)
    S = X @ W.T  # S[x, y] = S_x(y)
    keep = np.abs(S).max(axis=1) <= t
    return X[keep], W, S[keep]


def check_part_A(L, t, label, out):
    N = 2 ** L - 1
    U, W, S = build_U(L, t)
    nU = U.shape[0]
    p = Fraction(nU, 2 ** N)
    out.append(f"  [{label}] L={L} N={N} t={t:.4f}: |U|={nU}, p=|U|/2^N={float(p):.4f}"
               f" (>= 1/2: {p >= Fraction(1, 2)})")
    ok = True
    # invariance under x -> -x and x -> x * w(z)
    Uset = {tuple(r) for r in U.tolist()}
    inv = all(tuple((-r).tolist()) in Uset for r in U)
    for z in range(N + 1):
        inv = inv and all(tuple((r * W[z]).tolist()) in Uset for r in U)
    out.append(f"    U invariant under x->-x and x->x*w(z) for all z: {inv}")
    ok = ok and inv
    # exact orthonormality and mean zero of u on U
    G_u = U.T @ U
    mean_u = U.sum(axis=0)
    onu = np.array_equal(G_u, nU * np.eye(N, dtype=np.int64)) and not mean_u.any()
    out.append(f"    u: sum_U x_n x_k = |U| delta_nk and sum_U x_n = 0 (exact): {onu}")
    ok = ok and onu
    # exact orthonormality of (F, G) on T = U x Y (F = sqrt2 f, G = sqrt2 g)
    nY = N + 1
    Xt = np.repeat(U, nY, axis=0)          # x-part of each point of T
    Wt = np.tile(W, (nU, 1))               # w(y)-part of each point of T
    F = Xt + Wt
    Gm = Xt - Wt
    Psi = np.concatenate([F, Gm], axis=1)  # sqrt2 * psi on T, |T| x 2N
    gram = Psi.T @ Psi
    nT = nU * nY
    onpsi = np.array_equal(gram, 2 * nT * np.eye(2 * N, dtype=np.int64))
    out.append(f"    psi=(f,g): sum_T psi_i psi_j = |T| delta_ij (exact, |T|={nT}): {onpsi};"
               f" max|psi| = {np.abs(Psi).max()}/sqrt2")
    ok = ok and onpsi
    # sup of the tensor-2 sum with a = 1/(2N), b = -1/(2N):
    # Phi(s,s') = (1/(4N)) sum_n (F_n(s)F_n(s') - G_n(s)G_n(s'))
    #           = (S_x(y') + S_x'(y)) / (2N)        (identity checked below)
    maxS = int(np.abs(S).max())
    out.append(f"    max over U x Y of |S_x(y)| = {maxS}  (<= t: {maxS <= t})")
    out.append(f"    => ||sum a f(x)f + b g(x)g||_inf = 2*{maxS}/(2N) = {maxS}/{N} = {maxS / N:.4f}"
               f" with |a|_1+|b|_1 = 1, so the tensor-2 Sidon constant is >= {N / maxS:.4f}")
    return ok, U, W, S, Psi, p


def check_identity_and_sup_bruteforce(L, U, W, Psi, out):
    """L = 3 only: all pairs (s, s') in T x T."""
    N = 2 ** L - 1
    nU, nY = U.shape[0], N + 1
    F = Psi[:, :N]
    Gm = Psi[:, N:]
    lhs = np.einsum("in,jn->ij", F, F) - np.einsum("in,jn->ij", Gm, Gm)  # sum_n
    Xt = np.repeat(U, nY, axis=0)
    Wt = np.tile(W, (nU, 1))
    # per-n identity: F_n(s)F_n(s') - G_n(s)G_n(s') = 2 (x_n w_n(y') + w_n(y) x'_n)
    ident = True
    for n in range(N):
        l = np.outer(F[:, n], F[:, n]) - np.outer(Gm[:, n], Gm[:, n])
        r = 2 * (np.outer(Xt[:, n], Wt[:, n]) + np.outer(Wt[:, n], Xt[:, n]))
        ident = ident and np.array_equal(l, r)
    phi_max = Fraction(int(np.abs(lhs).max()), 4 * N)
    out.append(f"    brute force over all {lhs.shape[0]}^2 pairs: per-n identity holds exactly: {ident};"
               f" max|Phi| = {phi_max} = {float(phi_max):.4f}")
    return ident, phi_max


def rs_average_exact(U, W, a, b):
    """Q = E_{eps,eps'} max_T |sum (eps a + eps' b) x + (eps a - eps' b) w|  (exact Fraction).
    Then E||sum eps a f + eps' b g||_inf = Q / sqrt2."""
    N = U.shape[1]
    E = all_sign_vectors(N)
    total = 0
    count = 0
    for e1 in E:
        al = E * 0 + e1 * a + E * b          # rows: eps' ranges over E
        be = E * 0 + e1 * a - E * b
        A = al @ U.T                          # values on U
        B = be @ W.T                          # values on Y
        m = np.maximum(A.max(axis=1) + B.max(axis=1), -(A.min(axis=1) + B.min(axis=1)))
        total += int(m.sum())
        count += E.shape[0]
    return Fraction(total, count)


def rs_average_mc(U, W, a, b, samples):
    N = U.shape[1]
    e1 = RNG.choice([-1, 1], size=(samples, N)).astype(np.int64)
    e2 = RNG.choice([-1, 1], size=(samples, N)).astype(np.int64)
    al = e1 * a + e2 * b
    be = e1 * a - e2 * b
    A = al @ U.T
    B = be @ W.T
    m = np.maximum(A.max(axis=1) + B.max(axis=1), -(A.min(axis=1) + B.min(axis=1)))
    return float(m.mean()), float(m.std() / math.sqrt(samples))


def main():
    out = []
    out.append("check_k2_counterexample.py -- illustration of Theorem 5 (NOT part of the proof)")
    out.append("")
    # sanity of the fast transform against the direct Walsh matrix
    for L in (3, 4, 5):
        N = 2 ** L - 1
        W = walsh_matrix(L)
        x = RNG.choice([-1, 1], size=(5, N)).astype(np.int64)
        a = np.concatenate([np.zeros((5, 1), dtype=np.int64), x], axis=1)
        assert np.array_equal(fwht_rows(a), x @ W.T), "FWHT mismatch"
    out.append("FWHT agrees with the direct Walsh sums for L = 3, 4, 5.")
    out.append("")

    all_ok = True
    out.append("Part A (exact integer arithmetic)")
    keep = {}
    for L in (3, 4):
        N = 2 ** L - 1
        t = t_proof(N)
        ok, U, W, S, Psi, p = check_part_A(L, t, "proof threshold t_N", out)
        all_ok = all_ok and ok and p >= Fraction(1, 2)
        keep[(L, "proof")] = (U, W, Psi, p)
        # smallest odd threshold with p >= 1/2 (illustration of the phenomenon at small N)
        X = all_sign_vectors(N)
        Sfull = X @ walsh_matrix(L).T
        mx = np.abs(Sfull).max(axis=1)
        for tt in range(1, N + 1, 2):
            if (mx <= tt).mean() >= 0.5:
                break
        ok2, U2, W2, S2, Psi2, p2 = check_part_A(L, tt, "smallest odd t with p >= 1/2", out)
        all_ok = all_ok and ok2
        keep[(L, "small")] = (U2, W2, Psi2, p2)
    for key in ((3, "proof"), (3, "small")):
        U, W, Psi, p = keep[key]
        out.append(f"  L=3 ({key[1]} threshold):")
        ident, _ = check_identity_and_sup_bruteforce(3, U, W, Psi, out)
        all_ok = all_ok and ident
    out.append("")

    out.append("Part B (Rademacher averages; Q = sqrt2 * E||sum eps a f + eps' b g||_inf)")
    out.append("  proved: Q >= p * sum_n max(|a_n|,|b_n|) >= (p/2)(|a|_1+|b|_1)")
    vecs = []
    N3 = 7
    vecs.append(("a=1,b=-1 (the flat tensor-2 vector)", np.ones(N3, dtype=np.int64), -np.ones(N3, dtype=np.int64)))
    vecs.append(("a=1,b=0", np.ones(N3, dtype=np.int64), np.zeros(N3, dtype=np.int64)))
    vecs.append(("a=b=1", np.ones(N3, dtype=np.int64), np.ones(N3, dtype=np.int64)))
    for r in range(3):
        a = RNG.integers(-5, 6, size=N3).astype(np.int64)
        b = RNG.integers(-5, 6, size=N3).astype(np.int64)
        vecs.append((f"random integer vector #{r + 1}", a, b))
    for thr in ("proof", "small"):
        U, W, Psi, p = keep[(3, thr)]
        out.append(f"  L=3, {thr} threshold (|U|={U.shape[0]}, p={float(p):.4f}), exact over all 2^14 sign pairs:")
        for name, a, b in vecs:
            Q = rs_average_exact(U, W, a, b)
            bound = p * int(np.maximum(np.abs(a), np.abs(b)).sum())
            l1 = int(np.abs(a).sum() + np.abs(b).sum())
            okb = Q >= bound
            all_ok = all_ok and okb
            out.append(f"    {name}: Q={float(Q):.4f}, bound p*sum max={float(bound):.4f}, Q>=bound: {okb};"
                       f" RS ratio E||.||/(|a|_1+|b|_1) = {float(Q) / math.sqrt(2) / l1:.4f}"
                       f" (proved >= p/(2 sqrt2) = {float(p) / (2 * math.sqrt(2)):.4f})")
    N4 = 15
    for thr in ("proof", "small"):
        U, W, Psi, p = keep[(4, thr)]
        out.append(f"  L=4, {thr} threshold (|U|={U.shape[0]}, p={float(p):.4f}), Monte Carlo 4000 sign pairs:")
        tests = [("a=1,b=-1", np.ones(N4, dtype=np.int64), -np.ones(N4, dtype=np.int64)),
                 ("random", RNG.integers(-5, 6, size=N4).astype(np.int64),
                  RNG.integers(-5, 6, size=N4).astype(np.int64))]
        for name, a, b in tests:
            m, se = rs_average_mc(U, W, a, b, 4000)
            bound = float(p) * int(np.maximum(np.abs(a), np.abs(b)).sum())
            out.append(f"    {name}: Q ~ {m:.3f} +- {se:.3f}, bound {bound:.3f}")
    out.append("")

    out.append("Part C (Monte Carlo over x; FWHT): proof threshold t_N = sqrt(2N log(4N+4))")
    out.append("  columns: L, N, t_N, estimated p(t_N) (proved >= 1/2), proved lower bound N/t_N for the")
    out.append("  tensor-2 Sidon constant (proved RS constant <= 4 sqrt2 = 5.657 for real coefficients),")
    out.append("  empirical median m of max_y|S_x(y)| and N/m (what the threshold m would give, p ~ 1/2)")
    for L in range(6, 17, 2):
        N = 2 ** L - 1
        K = 4000 if L <= 12 else 600
        x = RNG.choice([-1, 1], size=(K, N)).astype(np.int64)
        a = np.concatenate([np.zeros((K, 1), dtype=np.int64), x], axis=1)
        mx = np.abs(fwht_rows(a)).max(axis=1)
        t = t_proof(N)
        pt = float((mx <= t).mean())
        med = float(np.median(mx))
        out.append(f"  L={L:2d} N={N:6d} t_N={t:9.2f} p~{pt:.4f} N/t_N={N / t:7.3f}  median={med:8.1f} N/median={N / med:7.3f}")
    out.append("")

    out.append("Part D (exact, L=3): tensor-3 sum with the same coefficients at the diagonal point")
    U, W, Psi, p = keep[(3, "proof")]
    N = 7
    x = U[0]
    s = np.concatenate([x + W[0], x - W[0]])  # sqrt2 * psi at s = (x, y=0)
    val = Fraction(int((s[:N] ** 3).sum() - (s[N:] ** 3).sum()), 2 * N) / 1  # times 2^{-3/2}
    # value = (1/(2N)) * 2^{-3/2} * sum_n (F_n^3 - G_n^3)
    out.append(f"  (1/(2N)) sum_n (F_n^3 - G_n^3) at (s,s,s), s=(x,0): {val} ; times 2^(-3/2) gives"
               f" {float(val) * 2 ** -1.5:.6f} (claimed sqrt2 = {math.sqrt(2):.6f})")
    all_ok = all_ok and abs(float(val) * 2 ** -1.5 - math.sqrt(2)) < 1e-12
    out.append("")
    out.append(f"ALL EXACT CHECKS PASSED: {all_ok}")
    text = "\n".join(out)
    print(text)
    with open(__file__.replace(".py", "_output.txt"), "w") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
