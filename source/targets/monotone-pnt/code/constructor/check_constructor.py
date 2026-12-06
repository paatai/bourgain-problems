#!/usr/bin/env python3
"""Numerical sanity checks for targets/monotone-pnt/CONSTRUCTOR.md (tag: NUMERICAL, evidence only).

Conventions (as in CONSTRUCTOR.md, Section 1):
  x in [0, 2^n) <-> (x_0, ..., x_{n-1}), x = sum x_j 2^j;  |x| = digit sum;
  w_S(x) = prod_{j in S} (1 - 2 x_j) = (-1)^{popcount(x & S)};
  hat g(S) = 2^{-n} sum_x g(x) w_S(x);  <g, h> = 2^{-n} sum_x g(x) h(x);
  D g(y) = sum_{j: y_j = 0} g(y + 2^j),  U g(y) = sum_{j: y_j = 1} g(y - 2^j).

Checks:
  [1] Walsh identities for hat(Dg), hat(Ug)        -- exact integer arithmetic (random integer g)
  [2] adjointness <Ug, f> = <g, Df>                 -- exact integer arithmetic
  [3] E[f |x|] = (n/2) mu + I(f)/4 for monotone f    -- exact integer arithmetic
  [4] shadows of Lambda_0 = 2a x_0 (closed forms)    -- exact integer arithmetic (a = 1)
  [5] Lambda: a, beta, low-level Walsh mass, ||U Lambda||_2 / n, ||D Lambda||_2 / n
  [6] monotone test functions: comparison inequalities S1, S2; decomposition
      <U Lambda, f> = a((n-2)mu + I/2) + <UE, f>, <D Lambda, f> = a(n mu - I/2) + <DE, f>;
      Inf_0(f) = 2 mu; low/high split and the bounds used in the proof; final <Lambda, f> vs 2 mu.
  [6b] pair sums T(j,k) = sum_{u < N} Lambda(u) Lambda(u + 2^k - 2^j) against N g(2^(k-j) - 1).
  [7] Romanoff averages of g(r) := prod_{p | 2^r - 1} (p-1)/(p-2) (the r-dependent factor of the
      prime-pair singular series S(2^k - 2^j), r = k - j) with a rigorous bracket.

Usage: python3 check_constructor.py [n1 n2 ...]   (default: 14 18 22; n <= 24 recommended)
"""
import math
import sys
import time

import numpy as np

RNG = np.random.default_rng(20261205)


# ----------------------------------------------------------------------------- basic tools
def popcount_array(n):
    N = 1 << n
    x = np.arange(N, dtype=np.int64)
    pc = np.zeros(N, dtype=np.int16)
    for j in range(n):
        pc += ((x >> j) & 1).astype(np.int16)
    return pc


def wht(a):
    """Unnormalized Walsh-Hadamard transform: A[S] = sum_x a[x] (-1)^{popcount(x & S)}."""
    a = np.array(a, copy=True)
    N = a.shape[0]
    h = 1
    while h < N:
        b = a.reshape(-1, 2, h)
        x = b[:, 0, :].copy()
        y = b[:, 1, :]
        b[:, 0, :] = x + y
        b[:, 1, :] = x - y
        a = b.reshape(-1)
        h *= 2
    return a


def shadow_D(g, n):
    N = 1 << n
    x = np.arange(N, dtype=np.int64)
    out = np.zeros_like(g)
    for j in range(n):
        m = ((x >> j) & 1) == 0
        out[m] += g[x[m] | (1 << j)]
    return out


def shadow_U(g, n):
    N = 1 << n
    x = np.arange(N, dtype=np.int64)
    out = np.zeros_like(g)
    for j in range(n):
        m = ((x >> j) & 1) == 1
        out[m] += g[x[m] ^ (1 << j)]
    return out


def von_mangoldt(N):
    """Lambda(x) for 0 <= x < N, with Lambda(0) = Lambda(1) = 0 (exact support, float values log p)."""
    lam = np.zeros(N, dtype=np.float64)
    if N <= 2:
        return lam
    sieve = np.ones(N, dtype=bool)
    sieve[:2] = False
    for p in range(2, int(N ** 0.5) + 1):
        if sieve[p]:
            sieve[p * p::p] = False
    primes = np.nonzero(sieve)[0]
    for p in primes:
        lp = math.log(p)
        q = int(p)
        while q < N:
            lam[q] = lp
            if q > N // p:
                break
            q *= int(p)
    return lam


def influences(f, n):
    """Inf_j(f) = Pr_x[f(x) != f(x xor e_j)] for 0/1-valued f (exact rationals via integer counts)."""
    N = 1 << n
    x = np.arange(N, dtype=np.int64)
    counts = []
    for j in range(n):
        counts.append(int(np.count_nonzero(f != f[x ^ (1 << j)])))
    return counts  # Inf_j = counts[j] / 2^n


def is_monotone(f, n):
    N = 1 << n
    x = np.arange(N, dtype=np.int64)
    for j in range(n):
        m = ((x >> j) & 1) == 0
        if np.any(f[x[m]] > f[x[m] | (1 << j)]):
            return False
    return True


# ----------------------------------------------------------------------------- [1]-[4] exact identities
def exact_identity_checks(n=12, trials=3):
    N = 1 << n
    pc = popcount_array(n).astype(np.int64)
    idx = np.arange(N, dtype=np.int64)
    ok = True
    for _ in range(trials):
        g = RNG.integers(-7, 8, size=N).astype(np.int64)
        G = wht(g)
        GD = wht(shadow_D(g, n))
        GU = wht(shadow_U(g, n))
        rhsD = (n - 2 * pc) * G
        rhsU = (n - 2 * pc) * G
        for j in range(n):
            sgn = np.where(((idx >> j) & 1) == 1, 1, -1).astype(np.int64)
            flip = G[idx ^ (1 << j)]
            rhsD += sgn * flip
            rhsU -= sgn * flip
        ok &= bool(np.array_equal(2 * GD, rhsD))
        ok &= bool(np.array_equal(2 * GU, rhsU))
        f = RNG.integers(-5, 6, size=N).astype(np.int64)
        ok &= int(np.dot(shadow_U(g, n), f)) == int(np.dot(g, shadow_D(f, n)))
        ok &= int(np.dot(shadow_D(g, n), f)) == int(np.dot(g, shadow_U(f, n)))
    print(f"[1,2] Walsh identities for hat(Dg), hat(Ug) and adjointness <Ug,f> = <g,Df> "
          f"(n={n}, exact integers, {trials} random g): {'OK' if ok else 'FAILED'}")
    x0 = (idx & 1)
    lam0 = 2 * x0  # Lambda_0 with a = 1
    UL0 = shadow_U(lam0, n)
    DL0 = shadow_D(lam0, n)
    ok4 = np.array_equal(UL0, 2 * x0 * (pc - 1)) and np.array_equal(DL0, 2 * (x0 * (n - pc) + (1 - x0)))
    W_U = wht(UL0)
    W_D = wht(DL0)
    lvl = {
        "empty": (W_U[0] / N, W_D[0] / N, (n - 1) / 2, (n + 1) / 2),
        "{0}": (W_U[1] / N, W_D[1] / N, -(n - 1) / 2, -(n - 3) / 2),
        "{j}": (W_U[2] / N, W_D[2] / N, -1 / 2, 1 / 2),
        "{0,j}": (W_U[3] / N, W_D[3] / N, 1 / 2, -1 / 2),
    }
    hi = np.max(np.abs(W_U[pc > 2])) + np.max(np.abs(W_D[pc > 2]))
    others2 = [S for S in range(N) if pc[S] == 2 and (S & 1) == 0]
    hi += max(abs(W_U[S]) for S in others2) + max(abs(W_D[S]) for S in others2)
    ok4 = ok4 and all(abs(v[0] - v[2]) < 1e-12 and abs(v[1] - v[3]) < 1e-12 for v in lvl.values()) and hi == 0
    print(f"[4] U Lambda_0 = 2a x_0(|x|-1), D Lambda_0 = 2a(x_0(n-|x|) + 1 - x_0) and level<=2 table "
          f"(hat U, hat D) at empty,{{0}},{{j}},{{0,j}} = ((n-1)/2,(n+1)/2), (-(n-1)/2,-(n-3)/2), (-1/2,1/2), (1/2,-1/2), "
          f"zero elsewhere (n={n}, exact): {'OK' if ok4 else 'FAILED'}")
    return ok and ok4


# ----------------------------------------------------------------------------- test functions
def test_functions(n):
    N = 1 << n
    x = np.arange(N, dtype=np.int64)
    pc = popcount_array(n)
    odd = (x & 1).astype(np.uint8)
    bits = lambda j: ((x >> j) & 1).astype(np.uint8)
    fs = {}
    h = n // 2
    for k in (h - 2, h, h + 2, h + 4):
        fs[f"thr|x|>={k}"] = odd & (pc >= k).astype(np.uint8)
    fs["x>=3N/4"] = odd & (x >= 3 * N // 4).astype(np.uint8)
    fs["x>=N/2+N/8"] = odd & (x >= N // 2 + N // 8).astype(np.uint8)
    w = RNG.integers(1, 10, size=n)
    ws = np.zeros(N, dtype=np.int64)
    for j in range(1, n):
        ws += w[j] * ((x >> j) & 1)
    fs["weighted-thr"] = odd & (ws >= int(np.median(ws))).astype(np.uint8)
    width = max(2, int(round(math.log2(n))))
    tribes = np.zeros(N, dtype=np.uint8)
    for start in range(1, n - width + 1, width):
        t = np.ones(N, dtype=np.uint8)
        for j in range(start, start + width):
            t &= bits(j)
        tribes |= t
    fs[f"tribes(w={width})"] = odd & tribes
    dnf = np.zeros(N, dtype=np.uint8)
    for _ in range(3 * n):
        T = RNG.choice(np.arange(1, n), size=4, replace=False)
        t = np.ones(N, dtype=np.uint8)
        for j in T:
            t &= bits(int(j))
        dnf |= t
    fs["rand-4DNF"] = odd & dnf
    fs["subcube{1,5,n-1}"] = odd & bits(1) & bits(5) & bits(n - 1)
    hs = np.zeros(N, dtype=np.int64)
    for j in range(h, n):
        hs += (x >> j) & 1
    fs["maj(high half)"] = odd & (hs >= (n - h + 1) // 2).astype(np.uint8)
    lowdnf = np.zeros(N, dtype=np.uint8)
    for j in range(1, min(n - 1, 9), 2):
        lowdnf |= bits(j) & bits(j + 1)
    fs["low-bit DNF"] = odd & lowdnf
    fs["sparse thr"] = odd & (pc >= h + int(1.5 * math.sqrt(n))).astype(np.uint8)
    fs["odd (f=x_0)"] = odd.copy()
    return fs


# ----------------------------------------------------------------------------- [5]-[6] Lambda checks
def lambda_checks(n):
    t0 = time.time()
    N = 1 << n
    pc = popcount_array(n)
    lam = von_mangoldt(N)
    Lhat = wht(lam) / N
    a = Lhat[0]
    beta = Lhat[1] + a
    beta_exact = 2.0 * (n - 1) * math.log(2) / N
    print(f"\n=== n = {n}  (N = {N}) ===")
    print(f"[5] a = hat Lambda(empty) = {a:.6f};  beta = hat Lambda({{0}}) + a = {beta:.3e} "
          f"(exact 2^(1-n)(n-1)log2 = {beta_exact:.3e})")
    lev = np.bincount(pc, weights=Lhat ** 2, minlength=n + 1)
    lev1_excl = lev[1] - Lhat[1] ** 2
    cum = []
    run = lev1_excl
    cum.append(run)
    for k in range(2, min(n, 8) + 1):
        run += lev[k]
        cum.append(run)
    print("    eta(k) := sum_{1<=|S|<=k, S != {0}} hat Lambda(S)^2 for k = 1..: "
          + ", ".join(f"{v:.2e}" for v in cum))
    UL = shadow_U(lam, n)
    DL = shadow_D(lam, n)
    nU = math.sqrt(np.mean(UL ** 2))
    nD = math.sqrt(np.mean(DL ** 2))
    print(f"    ||U Lambda||_2 / n = {nU / n:.4f},  ||D Lambda||_2 / n = {nD / n:.4f}  "
          f"(normalized L2; ||U Lambda||_1/n = {np.mean(UL) / n:.4f})")
    ULhat = wht(UL) / N
    DLhat = wht(DL) / N
    x = np.arange(N, dtype=np.int64)
    x0 = (x & 1).astype(np.float64)
    UL0hat = wht(2 * a * x0 * (pc - 1)) / N
    DL0hat = wht(2 * a * (x0 * (n - pc) + (1 - x0))) / N
    UEhat = ULhat - UL0hat
    DEhat = DLhat - DL0hat
    Ehat = Lhat.copy()
    Ehat[0] = 0.0
    Ehat[1] = beta
    print(f"    level<=2 table check: hat U Lambda(empty) = {ULhat[0]:.4f} vs a(n-1)/2 = {a * (n - 1) / 2:.4f}; "
          f"hat D Lambda(empty) = {DLhat[0]:.4f} vs a(n+1)/2 = {a * (n + 1) / 2:.4f}")

    fs = test_functions(n)
    print("[6] monotone test functions (all supported on odd x; '<=': inequality holds):")
    hdr = (f"    {'f':18s} {'mu':>7s} {'I(f)':>7s} {'S1':>3s} {'S2':>3s} {'<UE,f>/n':>9s} {'<DE,f>/n':>9s} "
           f"{'<L,f>/2mu':>9s} {'|err|/(sqrtI n^-2/7 logn)':>26s}")
    print(hdr)
    m_list = [2, 3, 4, 6]
    rows = []
    ok_all = True
    for name, f in fs.items():
        assert is_monotone(f, n), name
        ff = f.astype(np.float64)
        mu = ff.mean()
        if mu == 0:
            continue
        cnt = influences(f, n)
        I = sum(cnt) / N
        # [3] exact: 4 sum f|x| = 2 n sum f + sum_j #{f(x) != f(x^e_j)};  Inf_0 = 2 mu (f <= x_0)
        lhs = 4 * int(np.dot(f.astype(np.int64), pc.astype(np.int64)))
        rhs = 2 * n * int(f.sum()) + sum(cnt)
        ok3 = (lhs == rhs) and (cnt[0] == 2 * int(f.sum()))
        L_f = np.dot(lam, ff) / N
        L_xf = np.dot(lam, ff * pc) / N
        L_cxf = np.dot(lam, ff * (n - pc)) / N
        Uf = np.dot(UL, ff) / N
        Df = np.dot(DL, ff) / N
        s1 = Df <= L_xf + 1e-9
        s2 = Uf >= L_cxf - 1e-9
        UEf = Uf - a * ((n - 2) * mu + I / 2)
        DEf = Df - a * (n * mu - I / 2)
        fhat = wht(ff) / N
        # tail (Lemma D1) and level-1 (Lemma L1) checks, with the constants proved in CONSTRUCTOR.md
        bt_ok = True
        for m in m_list:
            tail = float(np.sum(fhat[pc > m] ** 2))
            bt_ok &= tail <= I / (4 * (m + 1)) + 1e-12
        bt_ok &= I <= 2 * math.sqrt(n * mu * (1 - mu)) + 1e-12
        w1 = float(np.sum(fhat[pc == 1] ** 2))
        lvl1_ok = w1 <= 6 * mu ** 2 * math.log(1 / mu) + 1e-15
        # low/high split of <UE,f>, <DE,f> at m = 3 with the bounds of Lemma 6.1
        m = 3
        eta_m1 = float(np.sum(Ehat[pc <= m + 1] ** 2))
        split_ok = True
        for Ehat_sh, Ef, nrm in ((UEhat, UEf, nU), (DEhat, DEf, nD)):
            low = float(np.dot(Ehat_sh[pc <= m], fhat[pc <= m]))
            high = float(np.dot(Ehat_sh[pc > m], fhat[pc > m]))
            low_bd = n * math.sqrt(eta_m1) * math.sqrt(mu)
            high_bd = nrm * math.sqrt(I / (4 * (m + 1)))
            split_ok &= abs(low + high - Ef) < 1e-8 and abs(low) <= low_bd + 1e-12 and abs(high) <= high_bd + 1e-12
        err = abs(L_f - 2 * mu)
        scale = math.sqrt(I) * n ** (-2 / 7) * math.log(n)
        ok_all &= bool(s1 and s2 and ok3 and bt_ok and lvl1_ok and split_ok)
        flag = "" if (ok3 and bt_ok and lvl1_ok and split_ok) else "  <-- check"
        print(f"    {name:18s} {mu:7.4f} {I:7.3f} {'<=' if s1 else 'NO':>3s} {'<=' if s2 else 'NO':>3s} "
              f"{UEf / n:9.4f} {DEf / n:9.4f} {L_f / (2 * mu):9.4f} {err / scale:26.4f}{flag}")
        rows.append((name, mu, I, L_f, err / scale))
    print(f"    exact E[f|x|] = (n/2)mu + I/4 and Inf_0 = 2mu; tail <= I/(4(m+1)) (m in {m_list}); I <= 2 sqrt(n mu(1-mu)); "
          f"level-1 <= 6 mu^2 ln(1/mu); low/high split bounds (U and D) at m=3: {'all OK' if ok_all else 'SOME FAILED'}")
    pair_sums(lam, n)
    print(f"    (elapsed {time.time() - t0:.1f}s)")
    return ok_all, rows


def g_of_odd(m):
    """prod_{p | m} (p-1)/(p-2) for odd m >= 1 (exact factorization; small m only)."""
    from sympy import factorint
    out = 1.0
    for p in factorint(m):
        out *= (p - 1) / (p - 2)
    return out


def pair_sums(lam, n):
    """[6b] T(j,k) = sum_{u<N} Lambda(u) Lambda(u+h), h = 2^k - 2^j (u + h < N), vs N and N g(2^(k-j)-1)."""
    N = 1 << n
    t_odd = 0.0
    ratios_N, ratios_g = [], []
    tot = 0.0
    for k in range(1, n):
        for j in range(0, k):
            h = (1 << k) - (1 << j)
            T = float(np.dot(lam[:N - h], lam[h:]))
            tot += T
            if j == 0:
                t_odd = max(t_odd, T)
                continue
            g = g_of_odd((1 << (k - j)) - 1)
            ratios_N.append(T / (N - h))
            ratios_g.append(T / ((N - h) * g))
    npairs = n * (n - 1) // 2
    print(f"[6b] pair sums T(j,k) = sum_(u+h<N) Lambda(u)Lambda(u+h), h = 2^k - 2^j: "
          f"max_(j=0) T = {t_odd:.1f} (odd h);  over 1<=j<k<n: max T/(N-h) = {max(ratios_N):.3f}, "
          f"min T/(N-h) = {min(ratios_N):.3f}, max T/((N-h) g) = {max(ratios_g):.3f}, "
          f"min T/((N-h) g) = {min(ratios_g):.3f};  (1/N) avg_(all pairs) T = {tot / (npairs * N):.3f}")


# ----------------------------------------------------------------------------- [7] Romanoff averages
def romanoff_check(R=2000, P=200000):
    """g(r) = prod_{p | 2^r-1} (p-1)/(p-2). Primes p <= P are handled exactly via ord_p(2) | r; the cofactor
    has fewer than r/log2(P) prime factors > P, each contributing a factor in (1, 1 + 1/(P-1)]."""
    from sympy import primerange
    from sympy.ntheory import n_order
    g_lo = np.ones(R + 1)
    for p in primerange(3, P + 1):
        l = n_order(2, p)
        if l <= R:
            g_lo[l::l] *= (p - 1) / (p - 2)
    r = np.arange(R + 1)
    k_big = np.floor(r / math.log2(P)) + 1
    g_hi = g_lo * (1 + 1 / (P - 1)) ** k_big
    for rr in range(1, 41):
        ex = g_of_odd((1 << rr) - 1)
        assert g_lo[rr] * (1 - 1e-12) <= ex <= g_hi[rr] * (1 + 1e-12), rr
    print(f"\n[7] Romanoff averages, g(r) = prod_(p | 2^r-1) (p-1)/(p-2), bracket from primes <= {P} "
          f"(bracket checked against exact factorization for r <= 40):")
    for Rr in (10, 50, 100, 500, 1000, R):
        lo = g_lo[1:Rr + 1].mean()
        hi = g_hi[1:Rr + 1].mean()
        rmax = 1 + int(np.argmax(g_hi[1:Rr + 1]))
        print(f"    R = {Rr:5d}: (1/R) sum_(r<=R) g(r) in [{lo:.5f}, {hi:.5f}];  "
              f"max_(r<=R) g(r) <= {g_hi[1:Rr + 1].max():.4f} (at r = {rmax})")
    for n in (20, 24, 40, 100, 1000):
        if n > R:
            continue
        tot = 0.0
        cnt = 0
        for k in range(2, n):
            for j in range(1, k):
                tot += g_hi[k - j]
                cnt += 1
        print(f"    n = {n:5d}: average over 1<=j<k<n of g(k-j) <= {tot / cnt:.4f}")


def main():
    ns = [int(a) for a in sys.argv[1:]] or [14, 18, 22]
    ok = exact_identity_checks(12)
    for n in ns:
        ok_n, _ = lambda_checks(n)
        ok &= ok_n
    romanoff_check()
    print(f"\nSUMMARY: {'ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED'}")


if __name__ == "__main__":
    main()
