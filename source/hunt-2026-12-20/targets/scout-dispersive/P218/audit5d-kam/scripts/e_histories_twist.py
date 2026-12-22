#!/usr/bin/env python3
"""AUDIT5D-KAM, script e.  Lemma 13(a),(c), Prop. 15(B), Prop. 18: ONE variable V_i runs through [-1,1], all others are fixed.
Ring in Z (two arcs).  To have a visible number of bad sites at a floating point eps, goodness is used with smaller absolute constants
( |G_{B\\j}(x,y;E)| <= A eps^{-1/4} (1+|x-j|+|y-j|)^2 e^{-2|x-y|} instead of the exponents 4d+4 and 8 ): the structure of the argument is the same,
only the size of eps_0 changes.  Rounding h = 1e-7.  V_i is sampled uniformly AND close to every other V_x (distances 10^-1..10^-7).
For every sample S'(V) is computed from [V]; asserted: every j in S' is 4-good for V (this is Lemma 13(a); a first version of this
script with h = 1/64 violated the hypothesis kap_2 >= kap_2(d) and indeed the conclusion).
d(V_i) = k.xi + s1 nu + s2 nu' uses the exact xi_j and the exact eigenvalues of H_(B\\S')+M (numbered increasingly).
"""
import numpy as np
from b_opening import Ring

rng = np.random.default_rng(99)
eps, h = 3e-4, 1e-7


class R2(Ring):
    def goodness(s, V, j, E):
        idx = np.delete(np.arange(s.N), j)
        D, dj = s.D[np.ix_(idx, idx)], s.D[idx, j]
        G = np.linalg.inv(s.H(V)[np.ix_(idx, idx)] - E * np.eye(len(idx)))
        near = D <= 9                       # beyond this distance |G| is at rounding level; e^{-2*9}=1.5e-8
        return (np.abs(G) * near / (eps ** -0.25 * (1.0 + dj[:, None] + dj[None, :]) ** 2 * np.exp(-2.0 * D))).max()


Rg = R2(1, 2, 14, 2, eps)
N = Rg.N
print(f"ring: {N} sites, inner sites {len(Rg.inner)}, eps={eps}, h={h}")


def Sprime(V):
    Vr = np.floor(V / h) * h
    return tuple(int(j) for j in Rg.inner if Rg.goodness(Vr, j, Rg.energy(Vr, j)[0]) <= 2)


worst, wcase, nhist, npairs, n4, rows = 9.0, None, [], 0, 0.0, []
wx = wM = 0.0
for trial in range(5):
    V = rng.uniform(-1, 1, N)
    # plant two resonant pairs, so that bad sites exist
    for a in rng.choice(np.arange(1, N - 1), 2, replace=False):
        V[a] = V[a - 1] + eps * rng.uniform(-2, 2)
    S0 = Sprime(V)
    i = int(rng.choice(S0))
    samples = list(rng.uniform(-1, 1, 260))
    for x in range(N):
        if x != i:
            samples += [V[x] + sg * 10 ** (-rng.uniform(1, 7)) for sg in (-1, 1) for _ in range(5)]
    samples = [v for v in samples if -1 <= v <= 1]
    groups = {}
    for v in samples:
        W = V.copy(); W[i] = v
        S = Sprime(W)
        if i in S:
            g4 = max(Rg.goodness(W, j, Rg.energy(W, j)[0]) for j in S)
            n4 = max(n4, g4)
            assert g4 <= 4, "Lemma 13(a) violated"
        groups.setdefault(S, []).append(v)
    nhist.append(len(groups))
    sizes = sorted(len(S) for S in groups)
    print(f"trial {trial}: i={i}, {len(samples)} samples, {len(groups)} histories seen, |S'| from {sizes[0]} to {sizes[-1]} of {len(Rg.inner)}, i in S' in {sum(i in S for S in groups)} of them")
    for S, vals in groups.items():
        if i not in S or len(vals) < 2:
            continue
        vals = np.sort(vals)
        if len(vals) > 40:
            vals = np.sort(np.concatenate([rng.choice(vals, 25, replace=False), vals[:8], vals[-7:]]))
        Sarr, ii = np.array(S), S.index(i)
        X, NU, MM = [], [], []
        for v in vals:
            W = V.copy(); W[i] = v
            r = Rg.opening(W, Sarr)
            Bp = r['Bp']
            X.append(r['xi']); NU.append(np.linalg.eigvalsh(r['H'][np.ix_(Bp, Bp)] + r['M'])); MM.append(r['M'])
        X, NU = np.array(X), np.array(NU)
        n = len(S)
        dv = np.abs(vals[:, None] - vals[None, :])
        m = dv > 1e-8
        # (N1') for the pairs
        VS = np.tile(V[Sarr], (len(vals), 1)); VS[:, ii] = vals
        dl = X - VS
        wx = max(wx, (np.abs(dl[:, None, :] - dl[None, :, :]).sum(2)[m] / dv[m]).max() if m.any() else 0)
        for a in range(0, len(vals) - 1):
            if vals[a + 1] - vals[a] > 1e-8:
                wM = max(wM, np.linalg.norm(MM[a + 1] - MM[a], 2) / (vals[a + 1] - vals[a]))
        for _ in range(500):
            typ = int(rng.integers(0, 6))
            k = np.zeros(n)
            if typ == 0 and n >= 4:
                o = rng.choice([a for a in range(n) if a != ii], 3, replace=False)
                k[ii] += 1; k[o[0]] += 1; k[o[1]] -= 1; k[o[2]] -= 1; s = (0, 0)
            elif typ == 1:
                k[ii] = 2; s = (-1, -1)
            elif typ == 2:
                k[ii] = 1; s = (-1, 0)
            elif typ in (3, 5):
                K = int(rng.integers(1, 30 if typ == 5 else 3))
                k = rng.integers(-K, K + 1, n).astype(float); k[ii] = K * rng.choice([-1, 1]); s = tuple(int(t) for t in rng.choice([-1, 0, 1], 2))
            else:
                a = int(rng.integers(0, n))
                if a == ii:
                    continue
                k[ii] = 1; k[a] = -1; s = (1, -1)
            a, b = rng.integers(0, NU.shape[1], 2)
            d = X @ k + s[0] * NU[:, a] + s[1] * NU[:, b]
            if m.any():
                rr = (np.abs(d[:, None] - d[None, :])[m] / dv[m]).min()
                npairs += int(m.sum() // 2)
                if rr < worst:
                    worst, wcase = rr, (typ, float(k[ii]), s, n)
    # measure of one resonance over all V_i, all histories
    S = max((S for S in groups if i in S), key=lambda s: len(groups[s]))
    oth = [x for x in S if x != i]
    jj, ll, nn = [int(x) for x in rng.choice(oth, 3, replace=False)]
    g = 2e-3
    target = V[ll] + V[nn] - V[jj]
    fine = np.arange(target - 4 * g, target + 4 * g, g / 40)
    cnt, hs = 0, set()
    for v in fine:
        if abs(v) > 1:
            continue
        W = V.copy(); W[i] = v
        S = Sprime(W)
        if {i, jj, ll, nn} <= set(S):
            x = {j: Rg.energy(W, j)[0] for j in (i, jj, ll, nn)}
            if abs(x[i] + x[jj] - x[ll] - x[nn]) < g:
                cnt += 1; hs.add(S)
    rows.append((g, cnt * g / 40, len(hs), 4 * g * max(1, len(hs))))
print(f"Lemma 13(a): largest goodness for V of the 2-good sites of [V]: {n4:.4f} (must be <= 4)")
print(f"(N1') observed: sum_j |d(xi_j-V_j)|/|dV_i| <= {wx:.4g}; ||dM||/|dV_i| <= {wM:.4g}  (allowed 0.125)")
print(f"smallest |d(V)-d(V')|/|V_i-V_i'| inside one history, {npairs} comparisons: {worst:.5f} (proved: >= 0.625), case (type,k_i,s,|S'|) = {wcase}")
for r in rows:
    print("k = e_i+e_j-e_l-e_n, g = %.0e: measure of {|d|<g} = %.5f in %d histories; bound (number of these histories)*4g = %.5f" % r)
print("ALL OK" if worst >= 0.625 and all(r[1] <= r[3] for r in rows) else "PROBLEM")
