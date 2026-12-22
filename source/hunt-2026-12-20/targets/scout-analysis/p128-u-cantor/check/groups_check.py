"""Sanity check of Lemmas 1 and 2 of THEOREM-E.md on finite Cantor sets (not part of the proof).

Builds all gaps up to generation J, the relation "attached", the sets G^(j), the roots and the groups Q(l), and prints the worst ratios
  ext  = max distance of a group from its root / rho_j                 (Lemma 1(b): <= 3)
  len  = max total length connected with a gap / (a_j L_{j-1})         (Lemma 1(b): <= 2)
  dmin = min over roots of dist(l, G^(j) minus Q(l)) / L_{j-1}         (Lemma 2(a): >= 0.04)
  C1   = max over roots of A M_j rho_j sum |mu| / dist(l,mu)^2         (Lemma 2(b): bounded)
and checks that the groups are a partition (Lemma 1(c)).
"""
import sys
import numpy as np

def run(J, k, A, c0, a, eps, label):
    L = [1.0]
    for j in range(1, J + 1):
        L.append(0.5 * (1 - eps(j)) * L[-1])
    Lm = lambda i: 2.0 if i == -1 else L[i]
    h = lambda j: a(j) + sum(a(m) ** 2 for m in range(j + 1, J + 1))
    M = {j: c0 / h(j) for j in range(k, J + 1)}
    rho = {j: A * M[j] * a(j) * Lm(j - 1) for j in range(k + 1, J + 1)}
    r = lambda i, j: A * M[j] * a(j) * 2 ** (-(j - i) / 4) * Lm(i - 1)
    gaps, arcs = [(0, -1.0, 0.0), (0, 1.0, 2.0)], [(0.0, 1.0)]
    for j in range(1, J + 1):
        new = []
        for (u, v) in arcs:
            g0, g1 = u + L[j], v - L[j]
            gaps.append((j, g0, g1))
            new += [(u, g0), (g1, v)]
        arcs = new
    gen = np.array([g[0] for g in gaps]); lo = np.array([g[1] for g in gaps]); hi = np.array([g[2] for g in gaps])
    ln = hi - lo
    n = len(gaps)
    parents = [[] for _ in range(n)]
    for t in range(n):
        j = gen[t]
        if j <= k:
            continue
        for i in range(j):
            idx = np.nonzero(gen == i)[0]
            d = np.maximum(lo[idx] - hi[t], lo[t] - hi[idx])
            parents[t] += list(idx[d <= r(i, j)])
    order = np.argsort(gen, kind="stable")
    level = np.zeros(n, int)
    anc = [None] * n
    for t in order:
        s = {t}
        for p in parents[t]:
            s |= anc[p]
        anc[t] = s
        level[t] = max(k, min(gen[q] for q in s))
    natt = sum(1 for t in range(n) if parents[t])
    ext = lng = c1 = 0.0
    dmin = np.inf
    desc = [[] for _ in range(n)]
    for t in range(n):
        for q in anc[t]:
            desc[q].append(t)
    for q in range(n):
        if gen[q] > k:
            lng = max(lng, ln[desc[q]].sum() / (a(gen[q]) * Lm(gen[q] - 1)))
    cover = np.zeros(n, int)
    for q in range(n):
        j = gen[q]
        if j <= k or level[q] != j:
            continue
        Q = [t for t in desc[q] if level[t] == j]
        cover[Q] += 1
        far = max(max(hi[t] - hi[q], lo[q] - lo[t], 0) for t in Q)
        ext = max(ext, far / rho[j])
        rest = np.nonzero(level <= j)[0]
        rest = np.setdiff1d(rest, Q)
        d = np.maximum(lo[rest] - hi[q], lo[q] - hi[rest])
        dmin = min(dmin, d.min() / Lm(j - 1))
        c1 = max(c1, A * M[j] * rho[j] * (ln[rest] / d ** 2).sum())
    ok = all(cover[t] == (1 if level[t] > k else 0) for t in range(n))
    print(f"{label:34s} gaps={n:6d} attached={natt:5d} ext={ext:5.2f} len={lng:5.2f} dmin={dmin:6.3f} C1={c1:7.2f} partition={ok}")

if __name__ == "__main__":
    for J in (10, 12):
        for A, c0 in ((2, 0.01), (2, 0.02), (4, 0.01)):
            run(J, 2, A, c0, lambda j: 0.002, lambda j: 0.002, f"eps=a=0.002 A={A} c0={c0} J={J}")
            run(J, 2, A, c0, lambda j: 0.02 / (j + 20) * 20, lambda j: 0.02 / (j + 20) * 20, f"eps=a=0.4/(j+20) A={A} c0={c0} J={J}")
            run(J, 2, A, c0, lambda j: 0.01, lambda j: 0.01 if j % 3 == 0 else 1e-4, f"irregular eps<=a A={A} c0={c0} J={J}")
