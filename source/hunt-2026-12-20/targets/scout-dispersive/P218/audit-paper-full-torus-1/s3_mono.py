"""Lemma 12 (mono) of v02.tex: numerical test of (mono1), (mono2) on random monomials (own script).

Variables: one old mode (theta_1,y_1), two new modes c=1,2 (q_c -> (rp*tau_c+y_c)^(1/2) e^{-i theta_c}),
two outer modes a=1,2 with weights w_a>=1.  All norms are computed from the series, with |.|^* = sup+Lip in tau
(l^1 distance) for the products tau_1^p1 tau_2^p2 on [1,2]^2.
Printed: the largest value of  LHS / [ (1/sigma)(1+D)^2 (q_*/rf)^{j'} (r/rf)^{2|l|+j-2} b(M) t_w(M) ]  and of
the inequality 'b t_w <= largest term of |||M|||_{s',rf,w}' (must be <= 1 in both cases).
"""
import numpy as np, itertools, math
from math import log, exp

rng = np.random.default_rng(5)


def binom(p, i):
    out = 1.0
    for k in range(i):
        out *= (p - k) / (k + 1)
    return out


def star(ps):
    """sup + Lip (l^1 distance) of prod tau_c^{p_c} on [1,2]^2."""
    sup = [max(1.0, 2.0**p) for p in ps]
    lip = 0
    for c, p in enumerate(ps):
        d = abs(p) * max(1.0, 2.0**(p - 1))
        lip = max(lip, d * np.prod([sup[e] for e in range(len(ps)) if e != c]))
    return np.prod(sup) + lip


def tn_series(terms, s, r, w):
    """terms: list of (coef*, k-vector, l-vector (y), alpha (z), alphab (zbar)); triple norm."""
    nth = len(s); nz = len(w)
    def mon(c, k, l, a, ab, dl=None, da=()):
        l = list(l); a = list(a); ab = list(ab); f = 1.0
        if dl is not None:
            f *= l[dl]; l[dl] -= 1
            if f == 0: return 0.0
        for (which, i) in da:
            v = a if which == 0 else ab
            f *= v[i]; v[i] -= 1
            if f == 0: return 0.0
        e = c * f * exp(sum(s[i] * abs(k[i]) for i in range(nth))) * r**(2 * sum(l))
        for i in range(nz):
            e *= (r / w[i])**(a[i] + ab[i])
        return e
    best = 0
    for n in range(nth):
        best = max(best, sum(mon(*t, dl=n) for t in terms))
        best = max(best, sum(abs(t[1][n]) * mon(*t) for t in terms) / r**2)
    ders = [(t, i) for t in (0, 1) for i in range(nz)]
    for d in ders:
        best = max(best, w[d[1]] * sum(mon(*t, da=(d,)) for t in terms) / r)
        for e in ders:
            best = max(best, w[d[1]] * w[e[1]] * sum(mon(*t, da=(d, e)) for t in terms))
    return best


worst2 = worst1 = 0; skipped = 0
for rp, rf in ((1e-12, 0.3), (1e-20, 0.5), (1e-40, 0.05)):
    qs = 3 * rp**0.4
    snew = 0.1 * log(1 / rp)
    for trial in range(3000):
        sig = 0.05
        s1p = rng.uniform(4, 8)
        s = [s1p - 2 * sig, snew, snew]
        k1 = int(rng.integers(-6, 7)); l1 = int(rng.integers(0, 4))
        pc = rng.integers(0, 4, 2); pcb = rng.integers(0, 4, 2)
        pa = rng.integers(0, 3, 2); pab = rng.integers(0, 3, 2)
        jp = int(pc.sum() + pcb.sum()); j = int(pa.sum() + pab.sum())
        D = 2 * l1 + jp + j
        if D == 0 and k1 == 0: continue
        w = [1 + 10**rng.uniform(-1, 3), 1 + 10**rng.uniform(-1, 3)]
        r = rp * 10**rng.uniform(-3, 0)
        # t_w: best choice of at most two factors
        fac = sorted([w[0]] * int(pa[0] + pab[0]) + [w[1]] * int(pa[1] + pab[1]), reverse=True)
        tw = np.prod(fac[:2]) / np.prod(fac[2:]) if fac else 1.0
        b = exp(s1p * abs(k1)) * rf**(D - 2)
        # (mono1): the norm of M itself at rf with the q_c as z-variables of weight 1
        M = [(1.0, [k1], [l1], [pa[0], pa[1], pc[0], pc[1]], [pab[0], pab[1], pcb[0], pcb[1]])]
        nM = tn_series(M, [s1p], rf, w + [1.0, 1.0])
        worst1 = max(worst1, b * tw / nM)
        # M o Op: expansion in y_1^{c}, y_2^{c}
        m = pc + pcb; net = pc - pcb
        terms = []
        for i1, i2 in itertools.product(range(5), repeat=2):
            cf = binom(m[0] / 2, i1) * binom(m[1] / 2, i2)
            if cf == 0: continue
            cst = abs(cf) * star([m[0] / 2 - i1, m[1] / 2 - i2]) * rp**((m[0] + m[1]) / 2 - i1 - i2)
            terms.append((cst, [k1, -int(net[0]), -int(net[1])], [l1, i1, i2], list(pa), list(pab)))
        lhs = tn_series(terms, s, r, w)
        rhs = (1 / sig) * (1 + D)**2 * (qs / rf)**jp * (r / rf)**(2 * l1 + j - 2) * b * tw
        if rhs < 1e-290 or lhs < 1e-290: skipped += 1; continue   # underflow
        worst2 = max(worst2, lhs / rhs)
print("(mono1) max b t_w / |||M||| =", worst1, "(<=1)")
print("(mono2) max LHS/RHS with R^C replaced by 1/sigma =", worst2, "(<=1)")
print("skipped because of underflow:", skipped)
print("|tau^(1/2-i)|^* <= 2+i:", [round(float(star([0.5 - i])), 3) for i in range(6)])
