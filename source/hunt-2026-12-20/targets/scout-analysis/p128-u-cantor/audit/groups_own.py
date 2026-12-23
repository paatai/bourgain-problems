# Audit of P128, Theorem E, Section 2 (groups of gaps): own program, written before the author's check/groups_check.py was opened.
# All gaps of generation <= J of a finite symmetric Cantor set on the circle are listed (2^J gaps).  Only the product K = A c_0 enters in rho_j and r_ij:
#   u_j = a_j/(h_j+s),  rho_j = K u_j L_{j-1},  r_ij = K u_j 2^{-(j-i)/4} L_{i-1},  A M_j = K u_j / a_j.
# Tests: Lemma 1 (a), (b), (c);  Lemma 2 (a), (b);  also: no gap is connected with two gaps that are roots; roots = gaps without attachment.
# Usage: python3 groups_own.py J k K a_1 decay     (a_j = a_1 2^{-(j-1) decay}, eps_j = a_j; the gap T\E_0 has the relative length a_1)
import sys, numpy as np
J, k, K, a1, dec = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
rng = np.random.default_rng(1)
TW = 2 * np.pi
a = np.zeros(J + 400); a[1:] = a1 * 2.0 ** (-dec * np.arange(0, J + 399)); a[0] = a1
h = np.array([a[j] + np.sum(a[j + 1:] ** 2) for j in range(J + 1)]); s = h[J] * 0.1
u = a[:J + 1] / (h + s); AM = K * u / a[:J + 1]
L = np.zeros(J + 1); Lm1 = 2 * TW; gap0 = a[0] * Lm1; L[0] = TW - gap0
def Lp(i): return Lm1 if i == 0 else L[i - 1]          # L_{i-1}
arcs = np.array([gap0]); cent = [np.array([gap0 / 2])]; leng = [gap0]           # E_0 = [gap0, 2 pi]; left end points of the arcs
for j in range(1, J + 1):
    L[j] = 0.5 * (1 - a[j]) * L[j - 1]
    cent.append(np.sort(arcs + L[j - 1] / 2)); leng.append(a[j] * L[j - 1])
    arcs = np.sort(np.concatenate([arcs, arcs + L[j - 1] - L[j]]))
rho = np.array([np.nan] + [K * u[j] * L[j - 1] for j in range(1, J + 1)])
def r(i, j): return K * u[j] * 2.0 ** (-(j - i) / 4) * Lp(i)
off = np.cumsum([0] + [len(c) for c in cent]); N = off[-1]
C = np.concatenate(cent); LEN = np.concatenate([np.full(len(c), l) for c, l in zip(cent, leng)]); GEN = np.concatenate([np.full(len(c), j) for j, c in enumerate(cent)])
def dT(x, y): d = np.abs(x - y) % TW; return np.minimum(d, TW - d)
def gapdist(p, q): return np.maximum(dT(C[p], C[q]) - (LEN[p] + LEN[q]) / 2, 0)
print('J=%d k=%d K=A c0=%g  a_1=%g  gaps=%d  A M_k=%.3g  rho_j/L_{j-1}=%.3g..%.3g  |gap0|=%.3g' % (J, k, K, a1, N, AM[k], K * u[1:].min(), K * u[1:].max(), gap0))
# attachments: list of pairs (p of generation j > k, q of generation i < j)
att = [[] for _ in range(N)]; worst_a = 0; npairs = 0
for i in range(0, J):
    for j in range(max(i, k) + 1, J + 1):
        rr = r(i, j); reach = rr + (leng[i] + leng[j]) / 2; cj = cent[j]
        if rr < 0.3 * L[j - 1]: continue                                          # nothing can be attached: the distance is >= L_j
        for qi, c in enumerate(cent[i]):
            got = []
            for sh in (-TW, 0, TW):
                lo, hi = np.searchsorted(cj, [c + sh - reach, c + sh + reach]); got += list(range(lo, hi))
            if got:
                worst_a = max(worst_a, len(got) / (6 * rr / L[j - 1])); npairs += len(got)
                for g in got: att[off[j] + g].append(off[i] + qi)
print('attached pairs: %d;  Lemma 1(a): max (number attached)/(6 r/L) = %.3f  (must be <= 1)' % (npairs, worst_a))
# ancestors: all gaps with which p is connected (itself included)
anc = [None] * N
for p in range(N):                                                                # generations increase with the index
    S = {p}
    for q in att[p]: S |= anc[q]
    anc[p] = S
mg = np.array([min(GEN[q] for q in S) for S in anc]); chain = max(len(S) for S in anc)
root = np.array([(GEN[p] > k) and not att[p] for p in range(N)])
assert all((mg[p] == GEN[p]) == (len(att[p]) == 0) for p in range(N))             # root <=> no attachment
nonuniq = 0; Q = {}
for p in range(N):
    if mg[p] > k:
        t = [q for q in anc[p] if GEN[q] == mg[p]]                                # the roots of generation mg[p] with which p is connected
        rts = [q for q in anc[p] if root[q]]
        if len(t) != 1 or len(rts) != 1: nonuniq += 1
        Q.setdefault(t[0], []).append(p)
print('gaps outside G^(k): %d, roots: %d, largest number of gaps in a chain set: %d;  Lemma 1(c): gaps with not exactly one root: %d (must be 0)' % (np.sum(mg > k), root.sum(), chain, nonuniq))
# Lemma 1(b)
desc_len = {}; wb = 0; wl = 0
for p in range(N):
    for q in anc[p]:
        if GEN[q] > k:
            desc_len[q] = desc_len.get(q, 0.0) + LEN[p]
            if q != p: wb = max(wb, (gapdist(p, q) + LEN[p]) / (3 * rho[GEN[q]]))
for q, v in desc_len.items(): wl = max(wl, v / (2 * a[GEN[q]] * L[GEN[q] - 1]))
print('Lemma 1(b): max distance/(3 rho_j) = %.3f, max total length/(2 a_j L_{j-1}) = %.3f  (must be <= 1)' % (wb, wl))
# Lemma 2
wa, wC, cnt = 9e9, 0, 0; per = {}
for j in range(k + 1, J + 1):
    R = np.nonzero(root & (GEN == j))[0]
    if len(R) > 250: R = np.unique(np.concatenate([R[:40], R[-40:], rng.choice(R, 170, replace=False)]))
    G = np.nonzero(mg <= j)[0]
    for l in R:
        qs = set(Q[l]); M = G[~np.isin(G, Q[l])]
        D = gapdist(M, l); cnt += 1
        m1 = D.min() / L[j - 1]; m2 = np.sum(LEN[M] / D ** 2) * AM[j] * rho[j]
        wa = min(wa, m1); wC = max(wC, m2); per[j] = max(per.get(j, 0), m2)
print('Lemma 2 (%d roots tested): (a) min dist/L_{j-1} = %.4f (must be >= 0.04);  (b) max of the sum times A M_j rho_j = %.3f (this is C_1)' % (cnt, wa, wC))
print('   C_1 by generation:', ' '.join('%d:%.2f' % (j, per[j]) for j in sorted(per)))
# Section 7: length of the gaps of generation > k in G^(k)
extra = LEN[(mg <= k) & (GEN > k)].sum(); print('Section 7: |gaps of generation > k in G^(k)| / |E_k| = %.3g  (must be <= 1/2)' % (extra / (2 ** k * L[k])))
