#!/usr/bin/env python3
"""Exact-formula evaluation of the Bourgain-Demeter kernel K^Q at x (default x=0).

K^Q(x) = int_0^1 prod_j G(t,x_j) e(-lambda t) eta_Q(t) dt,  G(t,x)=sum_k gamma(k/N) e(kx+k^2 t),
eta_Q(t) = c_Q sum_{q in M} sum_{(a,q)=1} eta((t-a/q) 10 Q^2),  int eta_Q = 1.
M = all q in [Q,2Q]  ("all moduli" variant of BD Sec. 8)  or  primes in [Q,2Q] (BD Prop 1).

Fourier side (exact):  K^Q(x) = c_Q/(10Q^2) * sum_m R_x(m) hat_eta((m-lambda)/(10Q^2)) S(m-lambda),
R_x(m) = sum_{|k|^2=m} prod_j gamma(k_j/N) cos(2 pi k_j x_j),  S(l) = sum_{q in M} c_q(l)  (Ramanujan sums).
"""
import numpy as np, math, sys, argparse

def fstep(s):
    s = np.asarray(s, float)
    out = np.zeros_like(s)
    m = s > 0
    out[m] = np.exp(-1.0 / s[m])
    return out

def smoothstep(s):
    a = fstep(s); b = fstep(1 - s)
    return a / (a + b)

def gamma(z):
    return smoothstep(2 - np.abs(np.asarray(z, float)))   # =1 on [-1,1], =0 outside [-2,2]

def eta(u):
    u = np.asarray(u, float); out = np.zeros_like(u); m = np.abs(u) < 1
    out[m] = np.exp(1 - 1 / (1 - u[m] ** 2))
    return out

UU = np.linspace(-1, 1, 513); EU = eta(UU); DU = UU[1] - UU[0]
INT_ETA = EU.sum() * DU

def hat_eta(xi):
    xi = np.asarray(xi, float); out = np.empty_like(xi)
    for i in range(0, len(xi), 4000):
        ch = xi[i:i + 4000]
        out[i:i + 4000] = (np.cos(2 * np.pi * np.outer(ch, UU)) * EU).sum(1) * DU
    return out

def mobius_upto(M):
    mu = np.ones(M + 1, dtype=np.int64); isp = np.ones(M + 1, bool); isp[:2] = False
    for p in range(2, M + 1):
        if isp[p]:
            isp[2 * p::p] = False
            mu[p::p] *= -1
            mu[p * p::p * p] = 0
    mu[0] = 0
    return mu, isp

def phi_upto(M):
    ph = np.arange(M + 1, dtype=np.int64)
    for p in range(2, M + 1):
        if ph[p] == p:
            ph[p::p] -= ph[p::p] // p
    return ph

def R_array(N, n, x=None):
    kk = np.arange(-2 * N, 2 * N + 1)
    L1 = 4 * N * N + 1
    arrs = []
    for j in range(n):
        a = np.zeros(L1)
        w = gamma(kk / N)
        if x is not None and x[j] != 0:
            w = w * np.cos(2 * np.pi * kk * x[j])
        np.add.at(a, kk * kk, w)
        arrs.append(a)
    tot = n * (L1 - 1) + 1
    size = 1 << int(math.ceil(math.log2(tot)))
    F = np.ones(size // 2 + 1, complex)
    for a in arrs:
        F *= np.fft.rfft(a, size)
    R = np.fft.irfft(F, size)[:tot]
    return R

def S_all(Q, lam, Mmax, mu):
    Mc = np.cumsum(mu)
    S = np.zeros(Mmax + 1, dtype=np.int64)
    for d in range(1, 2 * Q + 1):
        lo = -(-Q // d); hi = (2 * Q) // d
        if hi < lo:
            continue
        dM = Mc[hi] - Mc[lo - 1]
        if dM != 0:
            S[lam % d::d] += d * dM
    return S

def S_prime(Q, lam, Mmax, isp):
    P = [q for q in range(Q, 2 * Q + 1) if isp[q]]
    S = np.full(Mmax + 1, -len(P), dtype=np.int64)
    for q in P:
        S[lam % q::q] += q
    return S, P

def A_q(q, lam, n):
    h = np.arange(q); cnt = np.bincount((h * h) % q, minlength=q).astype(float)
    g = np.fft.fft(cnt).conj()          # g[a] = sum_r cnt[r] e(a r/q)
    a = np.arange(q)
    cop = np.array([math.gcd(int(x), q) == 1 for x in a])
    val = (g[cop] ** n * np.exp(-2j * np.pi * a[cop] * (lam % q) / q)).sum() / q ** n
    return val

def run(N, n, lam, Qs, x=None, prime=True, main=True):
    R = R_array(N, n, x)
    Mmax = len(R) - 1
    mu, isp = mobius_upto(2 * max(Qs) + 2)
    ph = phi_upto(2 * max(Qs) + 2)
    m = np.arange(Mmax + 1)
    res = []
    for Q in Qs:
        he = hat_eta((m - lam) / (10.0 * Q * Q))
        Rw = R * he
        Sa = S_all(Q, lam, Mmax, mu)
        NQa = int(ph[Q:2 * Q + 1].sum())
        assert Sa[lam] == NQa
        cQa = 10 * Q * Q * INT_ETA / NQa
        Ka = cQa / (10 * Q * Q) * float(np.dot(Rw, Sa))
        absa = cQa / (10 * Q * Q) * float(np.dot(np.abs(Rw), np.abs(Sa)))
        out = dict(N=N, n=n, lam=lam, Q=Q, K_all=Ka, abs_all=absa)
        if prime:
            Sp, P = S_prime(Q, lam, Mmax, isp)
            NQp = sum(q - 1 for q in P)
            cQp = 10 * Q * Q * INT_ETA / NQp
            out['K_prime'] = cQp / (10 * Q * Q) * float(np.dot(Rw, Sp))
        if main and x is None:
            W0 = float(Rw.sum())
            As = sum(A_q(q, lam, n) for q in range(Q, 2 * Q + 1))
            out['M0_all'] = (cQa / (10 * Q * Q) * W0 * As).real
            if prime:
                Ap = sum(A_q(q, lam, n) for q in P)
                out['M0_prime'] = (cQp / (10 * Q * Q) * W0 * Ap).real
        res.append(out)
    return res

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--n', type=int, default=5)
    ap.add_argument('--L', type=int, default=None, help='lambda = L^2')
    ap.add_argument('--lam', type=int, default=None)
    ap.add_argument('--Qs', type=str, default='')
    ap.add_argument('--noprime', action='store_true')
    ap.add_argument('--nomain', action='store_true')
    a = ap.parse_args()
    lam = a.lam if a.lam is not None else a.L * a.L
    N = int(math.isqrt(lam)) + 1
    Qs = [int(s) for s in a.Qs.split(',')] if a.Qs else [N, 2 * N, 4 * N]
    for r in run(N, a.n, lam, Qs, prime=not a.noprime, main=not a.nomain):
        n = r['n']; Q = r['Q']
        conj = Q ** ((n - 2) / 2); p1 = Q ** ((n - 1) / 2)
        line = f"n={n} lam={lam} N={N} Q={Q}  K_all={r['K_all']:.6g}  K/Q^((n-2)/2)={r['K_all']/conj:.4g}  K/Q^((n-1)/2)={r['K_all']/p1:.4g}  sum|terms|={r['abs_all']:.3g}"
        if 'K_prime' in r:
            line += f"  K_prime={r['K_prime']:.6g} (/conj {r['K_prime']/conj:.4g})"
        if 'M0_all' in r:
            line += f"  M0_all={r['M0_all']:.6g}"
        if 'M0_prime' in r:
            line += f"  M0_prime={r['M0_prime']:.6g}"
        print(line, flush=True)
