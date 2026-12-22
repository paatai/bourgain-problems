"""Independent check of Lemmas 1-3 and of (3.1) of CONSTRUCTOR.md (auditor's code, nothing imported from scripts/).

Part A  Lemma 2 in cases where ALL its hypotheses hold, in particular (iii) d_2 >= 4 Pi_2^2 (the constructor's 12 cases violate it).
        Q = Z/a x SL(2,p), Gamma = free group on u, v, S_1 = {1, u^+-1, v^+-1}; psi_1(u) = i, psi_1(v) = j in Z/a,
        psi_2(u) = (1 1; 0 1), psi_2(v) = (1 0; t 1).
        V = sum over characters chi of Z/a of chi (x) l^2_0(SL(2,p)), so the norm on V is the maximum over chi of the norm of the
        twisted average (1/5) sum_s chi(psi_1(s)) lambda(psi_2(s)) on l^2_0(SL(2,p)).
Part B  (3.1), Lemma 1(a), Lemma 1(b), Lemma 1(c) on small groups by brute force.
Part C  Lemma 3 (finite index) on small groups with a normal subgroup.
"""
import itertools
import math
import sys
import time
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh

rng = np.random.default_rng(20261222)


def sl2_elements(p):
    """Elements as rows (a,b,c,d); lookup table from code to index."""
    r = np.arange(p)
    a, b, c, d = [z.ravel() for z in np.meshgrid(r, r, r, r, indexing="ij")]
    ok = (a * d - b * c) % p == 1
    E = np.stack([a, b, c, d], 1)[ok].astype(np.int64)
    w = np.array([p ** 3, p ** 2, p, 1], dtype=np.int64)
    look = np.full(p ** 4, -1, dtype=np.int64)
    look[E @ w] = np.arange(len(E))
    return E, look, w


def perm_left_inverse(E, look, w, g, p):
    """index array q with (lambda(g) f)(x) = f(g^{-1} x) = f[q]"""
    a, b, c, d = g
    ig = (d % p, -b % p, -c % p, a % p)
    X = np.stack([ig[0] * E[:, 0] + ig[1] * E[:, 2], ig[0] * E[:, 1] + ig[1] * E[:, 3],
                  ig[2] * E[:, 0] + ig[3] * E[:, 2], ig[2] * E[:, 1] + ig[3] * E[:, 3]], 1) % p
    return look[X @ w]


def top_abs(apply, n, dtype):
    def mv(x):
        x = x.ravel()
        x = x - x.mean()
        y = apply(x)
        return y - y.mean()
    A = LinearOperator((n, n), matvec=mv, dtype=dtype)
    v0 = rng.standard_normal(n).astype(dtype)
    v0 -= v0.mean()
    val = eigsh(A, k=1, which="LM", v0=v0, tol=1e-8, return_eigenvectors=False)
    return float(abs(val[0]))


def part_A():
    print("Part A: Lemma 2 with (i)-(iii) satisfied")
    for a, i, j, p, t in [(2, 1, 0, 37, 5), (2, 0, 1, 37, 2), (2, 1, 1, 37, 1), (2, 1, 1, 41, 3), (3, 1, 0, 73, 5), (3, 1, 1, 73, 2)]:
        t0 = time.time()
        E, look, w = sl2_elements(p)
        n = len(E)
        gens = [(1, 1, 0, 1), (1, -1, 0, 1), (1, 0, t, 1), (1, 0, -t, 1)]
        cls = [i, -i, j, -j]
        Q = [perm_left_inverse(E, look, w, g, p) for g in gens]
        norms = []
        for chi in range(a):
            z = [np.exp(2j * np.pi * chi * c / a) for c in cls]
            if all(abs(x.imag) < 1e-12 for x in z):
                z = [x.real for x in z]
                dt = np.float64
            else:
                dt = np.complex128
            norms.append(top_abs(lambda f: (f + sum(zz * f[q] for zz, q in zip(z, Q))) / 5, n, dt))
        g1 = max(abs(1 + 2 * math.cos(2 * math.pi * c * i / a) + 2 * math.cos(2 * math.pi * c * j / a)) / 5 for c in range(1, a))
        g2 = norms[0]
        kappa = 1 - max(g1, g2)
        d = (p - 1) // 2
        B = math.log(n) / math.log(d)
        hyp = d >= 4 * a * a and a <= n
        bound = math.exp(-kappa / (4 * B))
        V = max(norms)
        print(f"  Z/{a} x SL(2,{p}), (i,j)=({i},{j}), t={t}: |Q|={a*n}, d={d} >= 4Pi^2={4*a*a}: {hyp}; norms {g1:.4f}, {g2:.4f}; "
              f"V={V:.5f} <= exp(-kappa/4B)={bound:.5f}: {V <= bound}  [{time.time()-t0:.0f}s]", flush=True)
        assert hyp and V <= bound


# ---------- small groups as permutation groups / explicit tables ----------
def closure(gens, mul, e):
    seen = {e: 0}
    order = [e]
    k = 0
    while k < len(order):
        x = order[k]
        k += 1
        for g in gens:
            y = mul(g, x)
            if y not in seen:
                seen[y] = len(order)
                order.append(y)
    return order, seen


def pmul(a, b):
    return tuple(a[i] for i in b)


def pinv(a):
    r = [0] * len(a)
    for i, x in enumerate(a):
        r[x] = i
    return tuple(r)


def left_matrix(g, order, idx, mul):
    n = len(order)
    M = np.zeros((n, n))
    for x in range(n):
        M[idx[mul(g, order[x])], x] = 1
    return M


def part_B(trials=60):
    print("Part B: (3.1) and Lemma 1 by brute force on small groups")
    bad = 0
    count = 0
    minratio = 9
    while count < trials:
        deg = int(rng.integers(3, 7))
        gens = [tuple(int(z) for z in rng.permutation(deg)) for _ in range(int(rng.integers(1, 4)))]
        e = tuple(range(deg))
        S1 = [e] + [h for g in gens for h in (g, pinv(g))]            # a multiset, as images of a set S_1 may coincide
        order, idx = closure(S1, pmul, e)
        n = len(order)
        if n < 2 or n > 18:
            continue
        count += 1
        k = len(S1)
        L = [left_matrix(g, order, idx, pmul) for g in S1]
        Av = sum(L) / k
        ev = np.linalg.eigvalsh(Av - np.ones((n, n)) / n)
        nrm = max(abs(ev))
        # (3.1)
        for ell in range(1, 7):
            P = np.linalg.matrix_power(Av, ell)
            col = P[:, idx[e]]
            if abs(np.trace(P) - n * col[idx[e]]) > 1e-9 or col.max() > 1 / n + nrm ** ell + 1e-9:
                bad += 1
        # Lemma 1(a): the optimal h over all A with |A| <= n/2, edges counted with multiplicity
        h = 9.0
        c_tau = 9.0
        vec = np.arange(1, 2 ** n, dtype=np.int64) if n <= 16 else rng.integers(1, 2 ** n, size=60000)
        bits = ((vec[:, None] >> np.arange(n)) & 1).astype(np.int8)
        sz = bits.sum(1)
        edge = np.zeros(len(vec))
        union = np.zeros_like(bits)
        for M in L:
            tgt = np.argmax(M, axis=0)
            moved = np.zeros_like(bits)
            moved[:, tgt] = bits
            edge += ((moved == 1) & (bits == 0)).sum(1)
            union |= moved
        half = (2 * sz <= n)
        h = min(1.0, (edge[half] / sz[half]).min())
        if nrm > 1 - min(h * h / (2 * k * k), 2 / k) + 1e-9:
            bad += 1
        # Lemma 1(c): |SA \ A| >= (1/2) kappa_S^2 (1-|A|/n) |A|, kappa_S replaced by a lower bound from (b): kappa_S^2 >= 2(1-norm)
        proper = sz < n
        bd = ((union == 1) & (bits == 0)).sum(1)[proper]
        rhs = (1 - nrm) * (1 - sz[proper] / n) * sz[proper]
        if (bd < rhs - 1e-9).any():
            bad += 1
        minratio = min(minratio, float((bd / np.maximum(rhs, 1e-300)).min()) if (rhs > 1e-12).any() else 9)
    print(f"  {count} random groups (order 2..18): violations = {bad}; smallest quotient (left side)/(right side) in Lemma 1(c): {minratio:.3f}")
    assert bad == 0


def kappa_lower_upper(Ls, n, tries=400):
    """kappa_S = inf_f max_s |sf-f| over unit f of sum zero: numerical upper bound by random search + descent."""
    best = 9
    Avg = sum(Ls) / len(Ls)
    w, U = np.linalg.eigh((Avg + Avg.T) / 2 - np.ones((n, n)) / n)
    cands = [U[:, -1 - i] for i in range(min(n - 1, 6))]
    for _ in range(tries):
        c = rng.standard_normal(min(n - 1, 8))
        cands.append(U[:, -min(n - 1, 8):] @ c)
    for f in cands:
        f = f - f.mean()
        nf = np.linalg.norm(f)
        if nf < 1e-9:
            continue
        f = f / nf
        for step in range(60):
            v = [np.linalg.norm(M @ f - f) for M in Ls]
            m = max(v)
            best = min(best, m)
            M = Ls[int(np.argmax(v))]
            gr = 2 * (2 * f - M @ f - M.T @ f)
            f = f - 0.05 * gr
            f = f - f.mean()
            nf = np.linalg.norm(f)
            if nf < 1e-9:
                break
            f = f / nf
    return best


def part_C(trials=40):
    print("Part C: Lemma 3 (normal subgroup of finite index)")
    count = bad = 0
    tight = 0
    while count < trials:
        deg = int(rng.integers(4, 7))
        gens = [tuple(int(z) for z in rng.permutation(deg)) for _ in range(2)]
        e = tuple(range(deg))
        S = sorted(set([e] + [h for g in gens for h in (g, pinv(g))]))
        order, idx = closure(S, pmul, e)
        n = len(order)
        if n < 6 or n > 130:
            continue
        sgn = lambda x: sum(1 for a, b in itertools.combinations(range(deg), 2) if x[a] > x[b]) % 2
        Q1 = [x for x in order if sgn(x) == 0]
        m1 = n // len(Q1)
        if len(Q1) < 2:
            continue
        # generators of the even subgroup as words of length <= Lw in S
        words = {e: 0}
        layer = [e]
        Lw = 0
        while True:
            Lw += 1
            new = []
            for x in layer:
                for s in S:
                    y = pmul(s, x)
                    if y not in words:
                        words[y] = Lw
                        new.append(y)
            layer = new
            S1 = [x for x in words if sgn(x) == 0]
            sub, _ = closure(S1, pmul, e)
            if len(sub) == len(Q1):
                break
        sidx = {x: i for i, x in enumerate(Q1)}
        Av1 = sum(left_matrix(g, Q1, sidx, pmul) for g in S1) / len(S1)
        nq = len(Q1)
        k1 = 1 - max(abs(np.linalg.eigvalsh((Av1 + Av1.T) / 2 - np.ones((nq, nq)) / nq)))
        if k1 <= 1e-9:
            continue
        count += 1
        Ls = [left_matrix(g, order, idx, pmul) for g in S]
        up = kappa_lower_upper(Ls, n, tries=30)
        low = min(math.sqrt(k1) / Lw, 1 / m1)
        tight = max(tight, low / up)
        if up < low - 1e-9:
            bad += 1
    print(f"  {count} examples: numerical upper bound for kappa_S(Gamma/N) below the claimed lower bound: {bad} times; largest quotient claimed/numerical = {tight:.3f}")
    assert bad == 0


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "ABC"
    if "B" in which:
        part_B()
    if "C" in which:
        part_C()
    if "A" in which:
        part_A()
    print("all assertions passed")
