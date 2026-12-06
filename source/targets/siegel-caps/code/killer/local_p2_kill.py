#!/usr/bin/env python3
"""KILLER item (c): exact A(I_5,T) for 4x4 T vs the Bourgain-Demeter local bound.

Siegel (genus of I_5 = one class, m = n+1 = 5, eps = 1/2):
   A(I_5,T) = (1/2) alpha_inf prod_p alpha_p(T),  (1/2)alpha_inf = 4 pi^6/3,
   alpha_p = (1-p^-2)(1-p^-4) for odd p not dividing det T,
 so  A(I_5,T) = 1024 * alpha_2(T) * prod_{p odd | det} alpha_p(T)/((1-p^-2)(1-p^-4)).
 (Checked: A(I_5,I_4) = 1920 = 1024 * 15/8.)
For det T = 2^k this gives alpha_2(T) = A/1024 exactly.

We compare alpha_2 (or the full bad-prime product) with
   S_p(T)  = BD Prop 4.2 sum, minimised over the 24 orderings  (claimed: alpha_p <~ S_p),
   F_p(T)  = (o_p(det)+1)^3 p^{flag exponent of Prop 'divisorcasefived'} (claimed: alpha_p <~ F_p).
Families are 2-adic Jordan forms (diagonal 2^e*u, and 2^e*[[2,1],[1,2]] / 2^e*[[2,1],[1,4]] blocks),
for which the diagonal basis minimises the bound, i.e. the strongest test of the claim.
"""
import itertools, math, sys, time
import numpy as np
from reps import count_reps, prop42_sum, flag_bound_4, det_int, vp, primes_of

def blockdiag(blocks):
    n = sum(len(b) for b in blocks)
    T = [[0] * n for _ in range(n)]
    o = 0
    for b in blocks:
        k = len(b)
        for i in range(k):
            for j in range(k):
                T[o + i][o + j] = b[i][j]
        o += k
    return T

def analyse(T, label):
    A = count_reps(T)
    D = det_int(T)
    out = dict(label=label, T=T, A=A, det=D)
    if A == 0:
        return out
    ps = primes_of(D)
    prodS = 1.0; prodF = 1.0
    per = {}
    for p in ps:
        S, order = prop42_sum(T, p)
        fe = flag_bound_4(T, p)
        F = (vp(D, p) + 1) ** 3 * float(p) ** fe
        per[p] = (S, F, fe)
        prodS *= S; prodF *= F
    out.update(ratioS=A / (1024.0 * prodS), ratioF=A / (1024.0 * prodF), per=per,
               alpha2=(A / 1024.0 if ps == [2] else None))
    return out

def fam_diag(emax, units=(1,), maxnorm=512):
    for es in itertools.combinations_with_replacement(range(emax + 1), 4):
        for us in itertools.product(units, repeat=4):
            T = [[0] * 4 for _ in range(4)]
            ok = True
            for i in range(4):
                T[i][i] = us[i] * 2 ** es[i]
                if T[i][i] > maxnorm: ok = False
            if ok:
                yield T, f"diag{tuple(T[i][i] for i in range(4))}"

def fam_blocks(emax, maxnorm=512):
    E2 = [[2, 1], [1, 2]]; E7 = [[2, 1], [1, 4]]
    for B in (E2, E7):
        for e in range(emax + 1):
            blk = [[x * 2 ** e for x in r] for r in B]
            if max(blk[0][0], blk[1][1]) > maxnorm: continue
            for f1, f2 in itertools.combinations_with_replacement(range(emax + 1), 2):
                if 2 ** f2 > maxnorm: continue
                yield blockdiag([blk, [[2 ** f1]], [[2 ** f2]]]), f"2^{e}{'E3' if B is E2 else 'E7'}+diag(2^{f1},2^{f2})"
            for B2 in (E2, E7):
                for f in range(e, emax + 1):
                    blk2 = [[x * 2 ** f for x in r] for r in B2]
                    if max(blk2[0][0], blk2[1][1]) > maxnorm: continue
                    yield blockdiag([blk, blk2]), f"2^{e}{'E3' if B is E2 else 'E7'}+2^{f}{'E3' if B2 is E2 else 'E7'}"

if __name__ == '__main__':
    emax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    maxnorm = int(sys.argv[2]) if len(sys.argv) > 2 else 2 ** emax
    t0 = time.time()
    rows = []
    for gen in (fam_diag(emax, (1,), maxnorm), fam_diag(min(emax, 5), (1, 3), maxnorm), fam_blocks(emax, maxnorm)):
        for T, lab in gen:
            r = analyse(T, lab)
            rows.append(r)
            if r['A'] and len(rows) % 25 == 0:
                print(f"  [{len(rows)}] {time.time()-t0:.0f}s  {lab} A={r['A']} ratioS={r['ratioS']:.3g}", flush=True)
    nz = [r for r in rows if r['A']]
    print(f"tested {len(rows)} T, represented {len(nz)}, time {time.time()-t0:.0f}s")
    # growth with o_2(det)
    byk = {}
    for r in nz:
        k = vp(r['det'], 2)
        byk.setdefault(k, []).append(r)
    print(" k=o_2(det) | #T | max A/(1024 prod S_p) | max A/(1024 prod F_p) | max alpha_2 (pure 2-power det) | worst T")
    for k in sorted(byk):
        rr = byk[k]
        wS = max(rr, key=lambda r: r['ratioS']); wF = max(rr, key=lambda r: r['ratioF'])
        a2 = [r['alpha2'] for r in rr if r['alpha2'] is not None]
        print(f" {k:3d} | {len(rr):4d} | {wS['ratioS']:.4f} | {wF['ratioF']:.4f} | {max(a2) if a2 else float('nan'):.4g} | {wS['label']}")
    worst = sorted(nz, key=lambda r: -r['ratioS'])[:8]
    print("worst by Prop-4.2 ratio:")
    for r in worst:
        print("  ", r['label'], 'A=', r['A'], 'det=', r['det'], 'ratioS=%.4f ratioF=%.4f' % (r['ratioS'], r['ratioF']),
              {p: ('S=%.4g' % v[0], 'F=%.4g' % v[1], 'fe=%d' % v[2]) for p, v in r['per'].items()})
