#!/usr/bin/env python3
"""
AUDITOR2 (monotone-pnt): exact rational checks of every step of Proposition A and Lemmas 2-3
of BLIND1.md, section "Independent reconstruction".

Setting: G >= 0 on {0,1}^m, F monotone (nondecreasing) with values in [0,1], delta rational in (0,1),
J a random subset of the m coordinates, each coordinate in J independently with probability delta.

Checks, all in exact rational arithmetic (fractions.Fraction):
  S0  F monotone; pointwise sandwich F(u,0_J) <= F(u,v) <= F(u,1_J) for every J and every (u,v)
  S1  averaged sandwich  E_J E_u[G_J F_J^-] <= E[GF] <= E_J E_u[G_J F_J^+]
  S2  exact replacement  E_y[G(y) F(y_{J^c},1_J)] = E_u[G_J(u) F_J^+(u)]  (each J; same for 0_J)
  S3  per-J Cauchy-Schwarz (E_u[G_J F_J^+-] - EG A_J^+-)^2 <= Var_u(F_J^+-) ||G_J-EG||^2 <= ||G_J-EG||^2/4
  S4  per-J Parseval ||G_J-EG||^2 = sum_{0 != T subset J^c} hatG(T)^2, and Lemma 2:
      sum_J w_J ||G_J-EG||^2 = sum_{T != 0} (1-delta)^{|T|} hatG(T)^2 =: V
  S5  Lemma 3 identity  sum_J w_J A_J^+- = E_{mu_p} F  with p = (1 +- delta)/2
  S6  Lemma 3 bound  (E_{mu_p}F - EF)^2 <= Var(F) a <= a/4,  a = (1+delta^2)^m - 1
  S7  Proposition A  |E[GF] - EG EF| <= EG sqrt(a)/2 + sqrt(V)/2, certified with integer square roots
  S8  Jensen step  sum_J w_J ||G_J-EG|| <= sqrt(V)  (80-digit decimal; a theorem, sanity only)
Negative controls (each is expected to FAIL; they show the checks are not vacuous):
  C1  non-monotone F = (1+w_[m])/2 with G = 1+w_[m] violates Prop. A for some delta (certified)
  C2  signed G with monotone F violates the averaged sandwich S1
  C3  wrong damping delta^{|T|} instead of (1-delta)^{|T|} in Lemma 2 (counted only when applicable:
      delta != 1/2 and G nonconstant; "pass" = the wrong formula is detected)
  C4  wrong bias p = delta instead of (1+delta)/2 in Lemma 3 (counted only when F is nonconstant)
Usage: python3 exact_propA.py [seed]
"""
import math
import random
import sys
import time
from decimal import Decimal, getcontext
from fractions import Fraction as Fr

getcontext().prec = 80


def pc(x):
    return bin(x).count("1")


def fwht(vals, m):
    """hat g(S) = 2^{-m} sum_y g(y) (-1)^{|S & y|}; note w_S(y) = prod_{j in S}(1-2y_j) = (-1)^{|S&y|}."""
    a = [Fr(v) for v in vals]
    N = 1 << m
    h = 1
    while h < N:
        for i in range(0, N, 2 * h):
            for j in range(i, i + h):
                x, y = a[j], a[j + h]
                a[j], a[j + h] = x + y, x - y
        h <<= 1
    return [c / N for c in a]


def sqrt_lo(q, K=40):
    q = Fr(q)
    assert q >= 0
    s = math.isqrt(q.numerator * q.denominator * 10 ** (2 * K))
    return Fr(s, q.denominator * 10 ** K)


def sqrt_hi(q, K=40):
    q = Fr(q)
    s = math.isqrt(q.numerator * q.denominator * 10 ** (2 * K)) + 1
    return Fr(s, q.denominator * 10 ** K)


def dec(q):
    q = Fr(q)
    return Decimal(q.numerator) / Decimal(q.denominator)


def is_monotone(F, m):
    N = 1 << m
    for y in range(N):
        for j in range(m):
            if not (y >> j) & 1 and F[y] > F[y | (1 << j)]:
                return False
    return True


def lambda_table(X):
    """von Mangoldt Lambda(x) for 0 <= x < X as (prime base or 0)."""
    base = [0] * X
    is_p = bytearray([1]) * X
    is_p[0:2] = b"\x00\x00"
    for p in range(2, X):
        if is_p[p]:
            for q in range(p * p, X, p):
                is_p[q] = 0
            pk = p
            while pk < X:
                base[pk] = p
                pk *= p
    return base


def gen_monotone(m, rng, kind):
    N = 1 << m
    full = N - 1
    if kind == "upclosure":
        pts = []
        for _ in range(rng.randint(1, 6)):
            k = min(m, max(1, int(round(rng.gauss(m / 2, max(1.0, m / 4))))))
            pts.append(sum(1 << b for b in rng.sample(range(m), k)))
        return [1 if any((z & ~y) == 0 for z in pts) else 0 for y in range(N)]
    if kind == "majority":
        t = (m + 1) // 2
        return [1 if pc(y) >= t else 0 for y in range(N)]
    if kind == "threshold":
        w = [rng.randint(1, 9) for _ in range(m)]
        t = rng.randint(1, sum(w))
        return [1 if sum(w[j] for j in range(m) if (y >> j) & 1) >= t else 0 for y in range(N)]
    if kind == "tribes":
        perm = list(range(m))
        rng.shuffle(perm)
        bs = rng.randint(1, max(1, m // 2))
        masks = [sum(1 << b for b in perm[i:i + bs]) for i in range(0, m, bs)]
        return [1 if any((y & mk) == mk for mk in masks) else 0 for y in range(N)]
    if kind == "dictator":
        j = rng.randrange(m)
        return [(y >> j) & 1 for y in range(N)]
    if kind == "and":
        return [1 if y == full else 0 for y in range(N)]
    if kind == "or":
        return [0 if y == 0 else 1 for y in range(N)]
    if kind == "midlayer":
        k = m // 2
        pts = [y for y in range(N) if pc(y) == k and rng.random() < 0.5]
        return [1 if any((z & ~y) == 0 for z in pts) else 0 for y in range(N)]
    if kind == "fractional":
        fs = [gen_monotone(m, rng, "upclosure") for _ in range(3)]
        return [Fr(fs[0][y] + fs[1][y] + fs[2][y], 3) for y in range(N)]
    raise ValueError(kind)


def gen_G(m, rng, kind, F):
    N = 1 << m
    if kind == "uniform":
        return [rng.randint(0, 20) for _ in range(N)]
    if kind == "sparse_heavy":
        q = rng.choice([0.05, 0.15, 0.3])
        return [rng.randint(1, 4 * m) if rng.random() < q else 0 for _ in range(N)]
    if kind == "pareto":
        return [int(rng.paretovariate(1.1)) for _ in range(N)]
    if kind == "pointmass":
        y0 = rng.randrange(N)
        return [N if y == y0 else 0 for y in range(N)]
    if kind == "corr_F":
        return [(10 if F[y] >= Fr(1, 2) else 0) + rng.randint(0, 3) for y in range(N)]
    if kind == "anticorr_F":
        return [(0 if F[y] >= Fr(1, 2) else 10) + rng.randint(0, 3) for y in range(N)]
    if kind == "lambda_proxy":
        base = lambda_table(1 << (m + 1))
        out = []
        for y in range(N):
            p = base[1 + 2 * y]
            out.append(Fr(round(10 ** 4 * math.log(p)), 10 ** 4) if p else 0)
        return out
    raise ValueError(kind)


def per_J(G, F, m, hatG):
    """All delta-independent per-J quantities, with the per-J exact checks S0, S2, S3, S4."""
    N = 1 << m
    full = N - 1
    EG = Fr(sum(G), N)
    rows = []
    fails = {"S0": 0, "S2": 0, "S3": 0, "S3q": 0, "S4": 0}
    for J in range(N):
        k = pc(J)
        Jc = full ^ J
        acc = {}
        for y in range(N):
            u = y & Jc
            acc[u] = acc.get(u, 0) + G[y]
        nU = 1 << (m - k)
        GJ = {u: Fr(s, 1 << k) for u, s in acc.items()}
        P_plus = Fr(sum(G[y] * F[y | J] for y in range(N)), N)
        P_minus = Fr(sum(G[y] * F[y & Jc] for y in range(N)), N)
        Q_plus = sum(GJ[u] * F[u | J] for u in GJ) / nU
        Q_minus = sum(GJ[u] * F[u] for u in GJ) / nU
        A_plus = Fr(sum(F[u | J] for u in GJ), nU)
        A_minus = Fr(sum(F[u] for u in GJ), nU)
        var = sum((GJ[u] - EG) ** 2 for u in GJ) / nU
        vFp = sum((F[u | J] - A_plus) ** 2 for u in GJ) / nU
        vFm = sum((F[u] - A_minus) ** 2 for u in GJ) / nU
        if not all(F[y & Jc] <= F[y] <= F[y | J] for y in range(N)):
            fails["S0"] += 1
        if P_plus != Q_plus or P_minus != Q_minus:
            fails["S2"] += 1
        cp, cm = Q_plus - EG * A_plus, Q_minus - EG * A_minus
        if cp * cp > vFp * var or cm * cm > vFm * var:
            fails["S3"] += 1
        if cp * cp > var / 4 or cm * cm > var / 4:
            fails["S3q"] += 1
        # per-J Parseval: subsets T of Jc, T nonempty
        par = Fr(0)
        T = Jc
        while T:
            par += hatG[T] ** 2
            T = (T - 1) & Jc
        if par != var:
            fails["S4"] += 1
        rows.append((k, Q_plus, Q_minus, A_plus, A_minus, var))
    return EG, rows, fails


def biased_mean(F, m, p):
    q = 1 - p
    return sum(p ** pc(y) * q ** (m - pc(y)) * F[y] for y in range(1 << m))


def check_delta(G, F, m, EG, rows, hatG, d):
    N = 1 << m
    EF = Fr(sum(F)) / N
    EGF = Fr(sum(G[y] * F[y] for y in range(N))) / N
    VarF = Fr(sum(Fr(f) * f for f in F)) / N - EF ** 2
    e = 1 - d
    U = Lo = Vd = Bp = Bm = Fr(0)
    js = Decimal(0)
    for (k, Q_plus, Q_minus, A_plus, A_minus, var) in rows:
        w = d ** k * e ** (m - k)
        U += w * Q_plus
        Lo += w * Q_minus
        Vd += w * var
        Bp += w * A_plus
        Bm += w * A_minus
        js += dec(w) * dec(var).sqrt()
    out = {}
    out["S1"] = Lo <= EGF <= U
    Vf = sum(e ** pc(T) * hatG[T] ** 2 for T in range(1, N))
    out["S4L2"] = Vf == Vd
    out["S5"] = (Bp == biased_mean(F, m, (1 + d) / 2)) and (Bm == biased_mean(F, m, (1 - d) / 2))
    a = (1 + d * d) ** m - 1
    out["S6"] = all(x <= VarF * a <= a / 4 for x in ((Bp - EF) ** 2, (Bm - EF) ** 2))
    out["S8"] = js <= dec(Vd).sqrt() + Decimal(10) ** -60
    LHS = abs(EGF - EG * EF)
    rhs_lo = EG * sqrt_lo(a) / 2 + sqrt_lo(Vd) / 2
    rhs_hi = EG * sqrt_hi(a) / 2 + sqrt_hi(Vd) / 2
    out["S7"] = LHS <= rhs_lo
    out["S7_genuine_violation"] = LHS > rhs_hi
    out["ratio"] = float(LHS) / float(rhs_hi) if rhs_hi > 0 else 0.0
    # negative controls C3 (wrong damping) and C4 (wrong bias)
    Vwrong = sum(d ** pc(T) * hatG[T] ** 2 for T in range(1, N))
    c3_app = d != Fr(1, 2) and any(hatG[T] != 0 for T in range(1, N))
    c4_app = len(set(F)) > 1
    out["C3_detects"] = (Vwrong != Vd) if c3_app else True
    out["C4_detects"] = (biased_mean(F, m, d) != Bp) if c4_app else True
    return out


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261205
    rng = random.Random(seed)
    t0 = time.time()
    deltas = [Fr(1, 20), Fr(1, 10), Fr(1, 5), Fr(1, 3), Fr(1, 2), Fr(3, 4)]
    fkinds = ["upclosure", "majority", "threshold", "tribes", "dictator", "and", "or", "midlayer", "fractional"]
    gkinds = ["uniform", "sparse_heavy", "pareto", "pointmass", "corr_F", "anticorr_F", "lambda_proxy"]
    plan = [(m, 6) for m in (3, 4, 5, 6)] + [(7, 3), (8, 2)]
    total = {"S0": 0, "S2": 0, "S3": 0, "S3q": 0, "S4": 0}
    agg = {k: [0, 0] for k in ("S1", "S4L2", "S5", "S6", "S7", "S8", "C3_detects", "C4_detects")}
    genuine = 0
    maxratio = (0.0, None)
    ninst = 0
    for m, reps in plan:
        for _ in range(reps):
            for fk in fkinds:
                F = gen_monotone(m, rng, fk)
                assert is_monotone(F, m)
                for gk in gkinds:
                    G = gen_G(m, rng, gk, F)
                    assert min(G) >= 0
                    hatG = fwht(G, m)
                    assert hatG[0] == Fr(sum(G), 1 << m)
                    EG, rows, fails = per_J(G, F, m, hatG)
                    for k in total:
                        total[k] += fails[k]
                    for d in deltas:
                        o = check_delta(G, F, m, EG, rows, hatG, d)
                        ninst += 1
                        for k in agg:
                            agg[k][0 if o[k] else 1] += 1
                        genuine += o["S7_genuine_violation"]
                        if o["ratio"] > maxratio[0]:
                            maxratio = (o["ratio"], (m, fk, gk, str(d)))
    # one larger case, m = 10, with the Lambda proxy (n = 11) and with majority
    for fk, gk in (("upclosure", "lambda_proxy"), ("majority", "lambda_proxy"), ("midlayer", "sparse_heavy")):
        m = 10
        F = gen_monotone(m, rng, fk)
        assert is_monotone(F, m)
        G = gen_G(m, rng, gk, F)
        hatG = fwht(G, m)
        EG, rows, fails = per_J(G, F, m, hatG)
        for k in total:
            total[k] += fails[k]
        for d in (Fr(1, 10), Fr(1, 4), Fr(1, 2)):
            o = check_delta(G, F, m, EG, rows, hatG, d)
            ninst += 1
            for k in agg:
                agg[k][0 if o[k] else 1] += 1
            genuine += o["S7_genuine_violation"]
            if o["ratio"] > maxratio[0]:
                maxratio = (o["ratio"], (m, fk, gk, str(d)))

    print(f"seed={seed}  (G,F,delta) instances={ninst}  time={time.time() - t0:.1f}s")
    print("per-J exact checks, number of FAILURES (expected 0):", total)
    print("per-(G,F,delta) checks [pass, fail]:")
    for k, v in agg.items():
        print(f"  {k:12s} {v}")
    print("certified genuine violations of Prop A (expected 0):", genuine)
    print("max ratio LHS/RHS of Prop A:", round(maxratio[0], 4), "at (m, F, G, delta) =", maxratio[1])

    # ---- control C1: non-monotone F breaks Proposition A (certified) ----
    m = 10
    N = 1 << m
    G = [1 + (-1) ** pc(y) for y in range(N)]
    F = [(1 + (-1) ** pc(y)) // 2 for y in range(N)]
    assert not is_monotone(F, m)
    hatG = fwht(G, m)
    EG, rows, _ = per_J(G, F, m, hatG)
    EGF = Fr(sum(G[y] * F[y] for y in range(N)), N)
    EF = Fr(sum(F), N)
    LHS = abs(EGF - EG * EF)
    viol = []
    for d in [Fr(j, 100) for j in range(5, 40)]:
        e = 1 - d
        V = sum(e ** pc(T) * hatG[T] ** 2 for T in range(1, N))
        a = (1 + d * d) ** m - 1
        if LHS > EG * sqrt_hi(a) / 2 + sqrt_hi(V) / 2:
            viol.append(str(d))
    U = Lo = Fr(0)
    d = Fr(15, 100)
    for (k, Q_plus, Q_minus, A_plus, A_minus, var) in rows:
        w = d ** k * (1 - d) ** (m - k)
        U += w * Q_plus
        Lo += w * Q_minus
    print(f"C1 parity control m={m}: LHS={LHS}; certified violations of Prop A at delta in {viol[:3]}..{viol[-1:]} "
          f"({len(viol)} values); averaged sandwich holds at delta=0.15? {Lo <= EGF <= U}")

    # ---- control C2: signed G breaks the averaged sandwich ----
    bad = 0
    tries = 200
    for _ in range(tries):
        m = 6
        F = gen_monotone(m, rng, rng.choice(["upclosure", "majority", "threshold"]))
        G = [rng.randint(-10, 10) for _ in range(1 << m)]
        hatG = fwht(G, m)
        EG, rows, _ = per_J(G, F, m, hatG)
        o = check_delta(G, F, m, EG, rows, hatG, Fr(1, 3))
        bad += not o["S1"]
    print(f"C2 signed-G control: averaged sandwich S1 FAILED in {bad}/{tries} random instances")


if __name__ == "__main__":
    main()
