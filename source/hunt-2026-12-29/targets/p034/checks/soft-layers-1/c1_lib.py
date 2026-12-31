"""Lemma 1, Lemma 3 (sequential coupling, exact), Theorem 1 steps 1-4 ((3.1),(3.2),(3.3), masses), Theorem 3.
Finite groups G = Z_N1 x Z_N2 ..., J random (complex transforms, not symmetric), X arbitrary (with relations).
Everything is computed exactly up to double precision; the test looks for violations of the inequalities / identities."""
import itertools, math, sys
import numpy as np

mu4 = np.array([1, 1j, -1, -1j])

def group(mods):
    els = list(itertools.product(*[range(m) for m in mods]))
    return els

def chars(mods):
    els = group(mods)
    n = len(els)
    A = np.array(els, float) / np.array(mods, float)
    B = np.array(els, float)
    return els, np.exp(2j * np.pi * (B @ A.T))      # row = character, column = point g

def hat(Ch, nu):          # nu = masses on G ; hat nu(chi)=int bar chi d nu
    return Ch.conj() @ nu

def P_matrix(Ch, X):      # P[g, w], w enumerated in itertools.product order
    n = len(X); G = Ch.shape[1]
    W = list(itertools.product(range(4), repeat=n))
    P = np.ones((G, len(W)))
    for k, w in enumerate(W):
        for i, x in enumerate(X):
            P[:, k] *= 1 + (np.conj(mu4[w[i]]) * Ch[x]).real
    return np.array(W, int).reshape(len(W), n), P

def D_of(phi):
    p = phi[phi > 1e-300]
    return float(np.sum(p * np.log(p)) / len(phi))

def coupling(phi, n):
    """Marton's sequential coupling: returns gamma[w,W] with marginals phi*u and u."""
    M = 4 ** n
    u = 1.0 / M
    law = (phi * u).reshape((4,) * n) if n else np.array([1.0])
    # marginals of prefixes
    pref = [None] * (n + 1)
    pref[n] = law
    for i in range(n - 1, -1, -1):
        pref[i] = pref[i + 1].sum(axis=i)
    gam = {((), ()): 1.0}
    for i in range(n):
        new = {}
        for (w, W), m in gam.items():
            if m <= 0: continue
            base = pref[i][w] if i else pref[0]
            if base <= 0: continue
            pi = np.array([pref[i + 1][w + (z,)] for z in range(4)]) / base
            q = np.full(4, .25)
            mn = np.minimum(pi, q); a = np.maximum(pi - q, 0); b = np.maximum(q - pi, 0); t = a.sum()
            for s in range(4):
                if mn[s] > 0:
                    k = (w + (s,), W + (s,)); new[k] = new.get(k, 0) + m * mn[s]
            if t > 1e-15:
                for s in range(4):
                    for s2 in range(4):
                        v = a[s] * b[s2] / t
                        if v > 0:
                            k = (w + (s,), W + (s2,)); new[k] = new.get(k, 0) + m * v
        gam = new
    return gam

def idx(w):
    r = 0
    for z in w: r = 4 * r + z
    return r

