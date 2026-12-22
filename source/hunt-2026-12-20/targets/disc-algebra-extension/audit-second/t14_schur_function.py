"""Second audit of P027 (AI-generated, own program, one core): the known explicit test function (Schur's algorithm; Nehari 1957,
Fournier, Ark. Mat. 17 (1979), Section 3) in place of the function P_n of Remark 7(3).

P_0 = 0,  P_j = (P_{j-1} + b_j zbar^{q_j}) / (1 + b_j z^{q_j} P_{j-1}),  b_n = c, b_j = c / prod_{i>j}(1 - b_i^2),  c = (2n)^(-1/2).

Claims tested, with q_j = 4^j:
 (1) b_j <= (2j)^(-1/2);  (2) |P_n| <= 1;  (3) P_n^(-4^j) = c for 1 <= j <= n and all other coefficients at k <= 0 are 0;
 (4) with P = 2^(1/2) P_n, F = P - n^(-1/2) sum_j z^(-4^j) and the function rho of Lemma 6:
     (rho*F)(1) = (rho*P)(1) - n^(1/2)/(2 nu),  |(rho*P)(1)| <= 2 * 2^(1/2).
So (2^(1/2) + 1)|V| >= n^(1/2)/(2 nu) - 2*2^(1/2) for every extension V of w_n, and this gives Theorem 1(ii) as in Section 4.
"""
import numpy as np


def bs(n):
    c = (2*n)**-0.5
    b = np.zeros(n + 1)
    t = 1.0
    for j in range(n, 0, -1):
        b[j] = c/t
        t *= 1 - b[j]**2
    return b, c


print("1. the numbers b_j")
for n in (1, 2, 3, 10, 100, 10**4, 10**6):
    b, c = bs(n)
    j = np.arange(1, n + 1)
    print(f"   n={n:8d}  max b_j (2j)^(1/2) = {np.max(b[1:]*np.sqrt(2*j)):.6f}  b_1 = {b[1]:.4f}")
    assert np.all(b[1:] <= (2*j)**-0.5 + 1e-12)

print("2. sup norm for independent phases (all lacunary cases are contained in this one)")
rng = np.random.default_rng(1)
for n in (64, 1000, 20000):
    b, c = bs(n)
    P = np.zeros(20000, complex)
    worst = 0
    for j in range(1, n + 1):
        if j % 2:
            v = np.exp(2j*np.pi*rng.random(P.size))
        else:                                           # push outwards: vbar parallel to P
            e = np.where(np.abs(P) > 0, P/np.maximum(np.abs(P), 1e-300), 1)
            v = np.conj(e)
        P = (P + b[j]*np.conj(v))/(1 + b[j]*v*P)
        worst = max(worst, np.max(np.abs(P)))
    print(f"   n={n:6d}  max|P_j| = {worst:.12f}")
    assert worst <= 1 + 1e-12


def rho_lemma6(n):
    """coefficients 2^(1-|eps|) I_|eps| at k(eps), sigma(eps) = -1; I_p from the Fourier coefficients of mu"""
    from math import comb
    nu = 1
    while 2.0**-nu > n**-0.5: nu += 1
    muhat = lambda k: (max(1 - abs(k + nu)/nu, 0) - max(1 - abs(k - nu)/nu, 0))/2j      # int e^{iky} dmu
    I = [sum(comb(p, r)*(-1)**r*muhat(p - 2*r) for r in range(p + 1))/(2j)**p for p in range(n + 1)]
    coeff = {(0, 0): {0: 1}}
    cur = {(0, 0, 0): 1}                                 # (sigma, |eps|, k)
    for j in range(1, n + 1):
        new = {}
        for (s, a, k), _ in cur.items():
            for e in (-1, 0, 1):
                new[(s + e, a + abs(e), k + e*4**j)] = 1
        cur = new
    out = {}
    for (s, a, k) in cur:
        if s == -1:
            v = 2.0**(1 - a)*I[a]
            assert abs(v.imag) < 1e-12
            out[k] = v.real
    return out, nu


print("3. true functions on the circle, q_j = 4^j, and the kernel of Lemma 6")
for n, L in ((1, 10), (2, 12), (3, 14), (4, 16), (5, 18), (6, 20), (7, 22)):
    m = 1 << L
    k = np.arange(m)
    freq = np.where(k < m//2, k, k - m)
    b, c = bs(n)
    P = np.zeros(m, complex)
    for j in range(1, n + 1):
        v = np.exp(2j*np.pi*((4**j*k) % m)/m)
        P = (P + b[j]*np.conj(v))/(1 + b[j]*v*P)
    Ph = np.fft.fft(P)/m
    lac = [-(4**j) for j in range(1, n + 1)]
    e1 = max(abs(Ph[q] - c) for q in lac)
    mask = freq <= 0
    for q in lac: mask[q % m] = False
    e2 = np.max(np.abs(Ph[mask]))
    rho, nu = rho_lemma6(n)
    s2 = 2**0.5
    Fh = s2*Ph.copy()
    for q in lac: Fh[q] -= n**-0.5
    lhs = sum(v*Fh[q % m] for q, v in rho.items())
    rhoP = sum(v*s2*Ph[q % m] for q, v in rho.items())
    e3 = abs(lhs - rhoP + n**0.5/(2*nu))
    print(f"   n={n} max|P_n|={np.max(np.abs(P)):.6f}  |P_n^(-4^j) - c|<={e1:.1e}  other coefficients at k<=0: {e2:.1e}"
          f"  identity: {e3:.1e}  |(rho*P)(1)|={abs(rhoP):.4f} <= {2*s2:.4f}")
    assert np.max(np.abs(P)) <= 1 + 1e-12 and e1 < 1e-9 and e2 < 1e-9 and e3 < 1e-9 and abs(rhoP) <= 2*s2
print("all assertions passed")
