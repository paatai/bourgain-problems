#!/usr/bin/env python3
"""Rigorous verification of the explicit tail inequality for y0 = 1/3 (CONSTRUCTOR.md, Section 15).

Claim checked here: for the parameters (I, L0) below,
    min over m in [9/100, 1/2] of  Psi_I(m) - err(m, L0)  >  0,
where (all logs natural)
    Psi_I(m) = (1/2) log(3/2) + f(m) - m (S_I + 1/(I+1)),
    S_I      = sum_{i<=I} (1/i - 2/(2i+1)),
    f(m)     = sum_{j odd >= 1} | ((2-2m)/(j+1), (2-2m)/j] cap (m, 2m] |,
    err(m,l) = (1/(2m) + 1)(C sqrt(2m)/sqrt(l) + 4 eps m) + eps m W_I + C sqrt(m) V_I/sqrt(l) + E0(l)/l,
    W_I      = sum_{i<=I} (1/i + 2/(2i+1)) + 1/(I+1),   V_I = sum_{i<=I} sqrt(2/(2i+1)),
    E0(l)    = 2 log 3 + log 2 - (1/2) log(3/2) + (1/2) log(l(l+1)) + (sqrt(2l)/3 + 3) log(2l),
    C        = 2.052819   (certified in out/theta_table.txt:  x - theta(x) <= C sqrt(x), 2 <= x <= X),
    eps      = 0.2 / log(X)^2,  X = 3594641   (Dusart, arXiv:1002.0442v1, Theorem "th:eta_k", k = 2).

Method: [9/100, 1/2] is cut at every breakpoint of f (the points 2/(k+2), 1/(k+1)), so that f, and
hence Psi_I, is linear on each cell; each cell is cut further into equal sub-cells.  On a sub-cell
[a, b]:  Psi_I >= min(Psi_I(a), Psi_I(b))  (f evaluated exactly with Fractions, log(3/2) as an
interval), and err(., L0) <= the upper end of its interval-arithmetic enclosure over [a, b].
The script prints the minimum certified lower bound of the margin.
Usage: python3 effective_tail_1_3.py [I L0 nsub]
"""
import sys
from fractions import Fraction as Fr
from mpmath import iv

iv.prec = 80


def f_exact(m):
    s = Fr(0)
    j = 1
    while True:
        lo, hi = (2 - 2*m) / (j + 1), (2 - 2*m) / j
        if hi <= m:
            break
        a, b = max(lo, m), min(hi, 2*m)
        if b > a:
            s += b - a
        j += 2
    return s


def ivfr(q):
    return iv.mpf(q.numerator) / q.denominator


def main():
    I = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    L0 = int(sys.argv[2]) if len(sys.argv) > 2 else 100000
    nsub = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    m_lo, m_hi = Fr(9, 100), Fr(1, 2)
    C = ivfr(Fr(2052819, 10**6))
    X = 3594641
    eps = iv.mpf(2) / 10 / iv.log(iv.mpf(X))**2
    S = sum(Fr(1, i) - Fr(2, 2*i + 1) for i in range(1, I + 1))
    W = sum(Fr(1, i) + Fr(2, 2*i + 1) for i in range(1, I + 1)) + Fr(1, I + 1)
    V = sum(iv.sqrt(ivfr(Fr(2, 2*i + 1))) for i in range(1, I + 1))
    l = iv.mpf(L0)
    E0 = (2*iv.log(3) + iv.log(2) - iv.log(iv.mpf(3)/2)/2 + iv.log(l*(l + 1))/2
          + (iv.sqrt(2*l)/3 + 3)*iv.log(2*l))
    half_log = iv.log(iv.mpf(3)/2) / 2
    sqL = iv.sqrt(l)

    def psi(m):
        return half_log + ivfr(f_exact(m)) - ivfr(m * (S + Fr(1, I + 1)))

    def err(mi):
        return ((1/(2*mi) + 1)*(C*iv.sqrt(2*mi)/sqL + 4*eps*mi) + eps*mi*ivfr(W)
                + C*iv.sqrt(mi)*V/sqL + E0/l)

    bps = {m_lo, m_hi}
    for k in range(1, 60):
        for q in (Fr(2, k + 2), Fr(1, k + 1)):
            if m_lo < q < m_hi:
                bps.add(q)
    bps = sorted(bps)
    worst = None
    ncell = 0
    for c0, c1 in zip(bps[:-1], bps[1:]):
        pts = [c0 + (c1 - c0) * Fr(t, nsub) for t in range(nsub + 1)]
        vals = [psi(p) for p in pts]
        for t in range(nsub):
            a, b = pts[t], pts[t + 1]
            lowpsi = min(vals[t].a, vals[t + 1].a)
            e = err(iv.mpf([ivfr(a).a, ivfr(b).b]))
            mg = lowpsi - e.b
            ncell += 1
            if worst is None or mg < worst[0]:
                worst = (mg, a, b)
    print(f"I={I}, L0={L0}: {len(bps)-1} linearity cells x {nsub} sub-cells = {ncell} sub-cells")
    print(f"  certified: min over m in [9/100,1/2] of Psi_I(m) - err(m,L0) >= {float(worst[0].a):.6f}"
          f"  (worst sub-cell [{float(worst[1]):.6f}, {float(worst[2]):.6f}])")
    print(f"  POSITIVE: {worst[0].a > 0}")


if __name__ == '__main__':
    main()
