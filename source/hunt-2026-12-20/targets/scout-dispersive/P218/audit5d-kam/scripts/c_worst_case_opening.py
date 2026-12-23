#!/usr/bin/env python3
"""AUDIT5D-KAM, script c.  Worst case for Lemma 14: clusters of near-resonant sites that are still 4-good (literal definition, d = 1),
with a resonant pair of bad sites inside.  Ratios of the quantities in Lemma 14 to the claimed powers of eps must stay bounded as eps -> 0.
Arithmetic: mpmath, 160 digits.  Pairs V, V' differ in many coordinates (finite differences, not derivatives)."""
import random
import mpmath as mp

mp.mp.dps = 160
random.seed(5)
N = 11                       # B = {0,...,10}, chain
SITES = list(range(N))


def ham(V, eps, idx):
    n = len(idx)
    H = mp.zeros(n)
    for a in range(n):
        H[a, a] = V[idx[a]]
        for b in range(n):
            if abs(idx[a] - idx[b]) == 1:
                H[a, b] = eps
    return H


def green(V, eps, j, E):
    idx = [x for x in SITES if x != j]
    K = ham(V, eps, idx)
    for a in range(len(idx)):
        K[a, a] -= E
    return idx, K ** -1


def solve(V, eps, j):
    E = V[j]
    for _ in range(80):
        idx, G = green(V, eps, j, E)
        c = [a for a, x in enumerate(idx) if abs(x - j) == 1]
        E2 = V[j] - eps ** 2 * sum(G[a, b] for a in c for b in c)
        if abs(E2 - E) < mp.mpf(10) ** (-140):
            break
        E = E2
    worst = max(abs(G[a, b]) / (eps ** mp.mpf('-0.25') * (1 + abs(idx[a] - j) + abs(idx[b] - j)) ** 8 * mp.e ** (-8 * abs(idx[a] - idx[b])))
                for a in range(len(idx)) for b in range(len(idx)))
    psi = [mp.mpf(0)] * N
    psi[j] = mp.mpf(1)
    for a, x in enumerate(idx):
        psi[x] = -eps * sum(G[a, b] for b in c)
    return E, worst, psi


def msqrt_inv(A):
    """A symmetric close to 1: A^{1/2} by Newton (Denman-Beavers)"""
    n = A.rows
    Y, Z = A.copy(), mp.eye(n)
    for _ in range(12):
        Y, Z = (Y + Z ** -1) / 2, (Z + Y ** -1) / 2
    return Y


def opening(V, eps, S):
    Bp = [x for x in SITES if x not in S]
    n, k = len(S), len(Bp)
    psis, xi, good = [], [], []
    for j in S:
        E, w, p = solve(V, eps, j)
        psis.append(p); xi.append(E); good.append(w)
    nrm = [mp.sqrt(sum(t * t for t in p)) for p in psis]
    A1 = mp.matrix(n, n); F1 = mp.matrix(k, n)
    for c in range(n):
        for a in range(n):
            A1[a, c] = psis[c][S[a]] / nrm[c]
        for a in range(k):
            F1[a, c] = psis[c][Bp[a]] / nrm[c]
    s = msqrt_inv(A1 * A1.T)
    o = s ** -1 * A1
    Fp = F1 * o.T
    g = (mp.eye(n) + s) ** -1
    D = mp.eye(k) - Fp * g * Fp.T
    HS, HB = ham(V, eps, S), ham(V, eps, Bp)
    X = mp.zeros(k, n)
    for a in range(k):
        for c in range(n):
            if abs(Bp[a] - S[c]) == 1:
                X[a, c] = eps
    # M by the formula of Lemma 12 (sum of six terms) and directly
    M1 = Fp * HS * Fp.T - Fp * X.T * D - D * X * Fp.T - Fp * g * (HB * Fp).T - (HB * Fp) * g * Fp.T + Fp * g * (Fp.T * HB * Fp) * g * Fp.T
    M2 = Fp * HS * Fp.T - Fp * X.T * D - D * X * Fp.T + D * HB * D - HB
    return dict(xi=xi, good=good, psi=psis, M=M1, dM=mp.mnorm(M1 - M2, 1), Bp=Bp, D=D, Fp=Fp)


def opnorm(M):
    """upper bound of the operator norm of a symmetric matrix by the max row sum, lower bound by the max entry"""
    return max(sum(abs(M[a, b]) for b in range(M.cols)) for a in range(M.rows))


print("eps      goodness(max)  |psi-1|/e^.75  Lip psi/eps^.5   sum_j|d(xi_j-V_j)|/(eps^1.5|dV|)   max|xi-V|/eps^1.75   |M|/eps(10.2)   ||dM||/(eps|dV|)   Lip U_jy/eps^.5   M formula")
bads = [5, 6]
for ex in (16, 24, 32, 48, 64):
    eps = mp.mpf(10) ** (-ex)
    delta = eps ** mp.mpf('0.25') / (4 * 3 ** 8) * mp.mpf('2.6')
    S = [x for x in SITES if x not in bads]
    res = [mp.mpf(0)] * 9
    trial, done, rejected = -1, 0, 0
    while done < 6:
        trial += 1
        perm = random.sample(range(1, 40), N)
        # neighbouring sites have consecutive levels: the strongest allowed resonance
        base = {0: 0, 1: 1, 2: 2, 3: 1, 4: 0, 5: 1, 6: 1, 7: 2, 8: 1, 9: 2, 10: 3}
        if trial % 2:
            base = {0: 3, 1: 2, 2: 1, 3: 2, 4: 3, 5: 4, 6: 4, 7: 3, 8: 2, 9: 3, 10: 4}
        V = [mp.mpf('0.3') + delta * base[x] for x in SITES]
        V[6] = V[5] + eps * mp.mpf('0.7')                       # resonant bad pair
        jit = lambda: mp.mpf(random.uniform(-0.2, 0.2))
        V1, V2 = V[:], V[:]
        for j in S:
            V1[j] += delta * jit()
            V2[j] += delta * jit()
        a, b = opening(V1, eps, S), opening(V2, eps, S)
        if max(a['good'] + b['good']) > 4:
            rejected += 1
            continue
        done += 1
        dV = sum(abs(V1[j] - V2[j]) for j in S)
        res[0] = max([res[0]] + a['good'] + b['good'])
        n = len(S)
        for c, j in enumerate(S):
            for x in SITES:
                if x != j:
                    res[1] = max(res[1], abs(a['psi'][c][x]) * mp.e ** (6 * abs(x - j)) / eps ** mp.mpf('0.75'))
                    res[2] = max(res[2], abs(a['psi'][c][x] - b['psi'][c][x]) * mp.e ** (6 * abs(x - j)) / dV / eps ** mp.mpf('0.5'))
        res[3] = max(res[3], sum(abs((a['xi'][c] - V1[j]) - (b['xi'][c] - V2[j])) for c, j in enumerate(S)) / dV / eps ** mp.mpf('1.5'))
        res[4] = max(res[4], max(abs(a['xi'][c] - V1[j]) for c, j in enumerate(S)) / eps ** mp.mpf('1.75'))
        Bp = a['Bp']
        dist = {x: min(abs(x - j) for j in S) for x in Bp}
        res[5] = max(res[5], max(abs(a['M'][u, v]) * mp.e ** (abs(Bp[u] - Bp[v]) + 2 * dist[Bp[u]] + 2 * dist[Bp[v]]) for u in range(len(Bp)) for v in range(len(Bp))) / eps)
        res[6] = max(res[6], opnorm(a['M'] - b['M']) / dV / eps)
        res[7] = max(res[7], max(abs(a['Fp'][u, c] - b['Fp'][u, c]) * mp.e ** (4 * abs(Bp[u] - S[c])) for u in range(len(Bp)) for c in range(n)) / dV / eps ** mp.mpf('0.5'))
        res[8] = max(res[8], a['dM'])
    print(f"1e-{ex}   " + "   ".join(mp.nstr(v, 4).rjust(11) for v in res) + f"   (rejected {rejected})", flush=True)
print("goodness must be <= 4 (literal definition with A = 4).  All other columns must stay bounded as eps -> 0 (the constants C of the text contain 3^{8d+8}).")
