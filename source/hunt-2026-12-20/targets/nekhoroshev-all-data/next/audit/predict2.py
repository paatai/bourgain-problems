#!/usr/bin/env python3
"""Two links with lambda != 0: the simultaneous tuning (6.8), (6.9) of two resonance functions, q = 3.
Modes 0,20,-16,28,-21 (low), 80 -> 84 -> 91 (chain), the point xi = (5,4).
Frequencies: k^2 + lam (2 sum I - I_n) + d h_6/dI_n + mu d/dI_n (average of |u|^(2q+2)/(q+1)).
Effective system (6.12) with constant detunings; prints amplitudes for nls_if and the predicted maxima."""
import math, itertools
from collections import Counter
import numpy as np
q = 3
X = [0, 20, -16, 28, -21]; M = [80, 84, 91]
links = [(20, -16), (28, -21)]                  # m_{r-1} + x_{r,1} + x_{r,2} = m_r + 0 + 0
def dh6(n, I):
    s = 0.0
    for b, Ib in I.items():
        if b != n: s += (2 * I.get(n, 0.0) * Ib + Ib ** 2) / (n - b) ** 2
    return -s / 2
def multin(c): 
    r = math.factorial(sum(c.values()))
    for v in c.values(): r //= math.factorial(v)
    return r
def dP(n, I):
    """d/dI_n of (1/(q+1)) sum_{|alpha|=q+1} multinomial^2 I^alpha (outside actions = 0)"""
    s = 0.0; modes = list(I)
    for t in itertools.combinations_with_replacement(modes, q):
        c = Counter(t); c[n] += 1
        p = 1.0
        for x in t: p *= I[x]
        s += multin(c) ** 2 * c[n] * p
    return s / (q + 1)
H8 = None
def load_h8():
    """action part of the exact normal form of degree 8 (cubic_nf_exact.py), lam = 1"""
    global H8
    from cubic_nf_exact import quartic, split, bracket, omega as om
    S = X + M
    SS = sorted(set(S) | {a - b + c for a in S for b in S for c in S})
    N, Z, chi = split(quartic(S, SS, 2))
    A = bracket(bracket(N, chi, S, 1), chi, S, 0); B = bracket(bracket(Z, chi, S, 1), chi, S, 0)
    H8 = Counter()
    for D, k in ((A, 3), (B, 2)):
        for m, v in D.items():
            if m[0] == m[1]: H8[m[0]] += float(v) / k
def dh8(n, I):
    s = 0.0
    for m, v in H8.items():
        c = m.count(n)
        if c == 0: continue
        p = v * c; l = list(m); l.remove(n)
        for x in l: p *= I.get(x, 0.0)
        s += p
    return s
ORDER = 3
def omega(n, I, lam, mu):
    S = sum(I.values())
    r = lam * (2 * S - I.get(n, 0.0)) + lam ** 2 * dh6(n, I) + mu * dP(n, I)
    return r + (lam ** 3 * dh8(n, I) if ORDER >= 3 else 0.0)
def F(I, lam, mu):
    out = []
    for r, (a, b) in enumerate(links):
        out.append(omega(M[r + 1], I, lam, mu) + 2 * omega(0, I, lam, mu) - omega(M[r], I, lam, mu) - omega(a, I, lam, mu) - omega(b, I, lam, mu))
    return np.array(out)
def tune(rho, lam, mu):
    nu = np.zeros(2)
    act = lambda nu: {0: rho ** 2, 20: rho ** 2 * (1 + nu[0]), -16: rho ** 2, 28: rho ** 2 * (1 + nu[1]), -21: rho ** 2}
    for _ in range(50):
        f = F(act(nu), lam, mu); J = np.zeros((2, 2)); h = 1e-6
        for i in range(2):
            d = nu.copy(); d[i] += h; J[:, i] = (F(act(d), lam, mu) - f) / h
        nu -= np.linalg.solve(J, f)
    return nu, act(nu)
def evolve(I, lam, mu, T, n=20000):
    """V' = -i (A + diag) V in the rotating frame where the couplings are constant"""
    f = F(I, lam, mu)
    A = np.zeros((3, 3)); 
    for r, (a, b) in enumerate(links):
        # coefficient of u_{m_r} in the equation of u_{m_{r+1}}: multinomials of (m_r,a,b,y) and (0,0,y), y in X
        c = 0.0
        for y in X:
            left = Counter([M[r], a, b, y]); right = Counter([0, 0, y])
            c += multin(left) * multin(right) * math.sqrt(I[a] * I[b]) * I[0] * I[y]
        A[r, r + 1] = A[r + 1, r] = mu * c
    D = np.array([0.0, f[0], f[0] + f[1]])
    w, U = np.linalg.eigh(A + np.diag(D))
    t = np.linspace(0, T, n); V = (U @ (np.exp(-1j * np.outer(w, t)) * (U.T @ np.array([1.0, 0, 0]))[:, None]))
    a = abs(V); k = a.argmax(axis=1)
    return A, f, [(a[j, k[j]], t[k[j]]) for j in range(3)]
if __name__ == '__main__':
    load_h8()
    rho, lam, mu, T = 0.3, 4.0, 0.005, 3200.0
    ORDER = 2; I2 = tune(rho, lam, mu)[1]
    ORDER = 3; I3 = tune(rho, lam, mu)[1]
    for name, I in (('equal', {x: rho ** 2 for x in X}), ('tuned with h_4, h_6', I2), ('tuned with h_4, h_6, h_8', I3)):
        A, f, mx = evolve(I, lam, mu, T)
        print(f'{name}: amplitudes', ' '.join(f'{x}:{math.sqrt(I[x]):.8f}' for x in X))
        print(f'   couplings {A[0,1]:.5e} {A[1,2]:.5e} (240 mu rho^6 = {240*mu*rho**6:.5e}), detunings F = {f[0]:+.4e} {f[1]:+.4e}')
        print('   predicted max |V_j|/eta:', ', '.join(f'|u_{M[j]}| {mx[j][0]:.4f} at t={mx[j][1]:.0f}' for j in range(3)))
