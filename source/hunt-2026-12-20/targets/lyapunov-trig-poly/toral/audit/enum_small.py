"""Section 10 of the object, last item, with the auditor's own exact program (crit.py): all potentials with at most four
cosines, coefficients of e(+-k.x) equal to 1 or -1, |k_1|, |k_2| <= 3, for the matrix given on the command line.
First filter: the conditions of (b). Then the exact linear algebra of (c).
Usage: enum_small.py a b c d mmax B"""
import itertools, sys, time
from crit import Aut, cond_b, zeros

A = Aut(*map(int, sys.argv[1:5]))
mmax, B = int(sys.argv[5]), int(sys.argv[6])
half = [(i, j) for i in range(-B, B + 1) for j in range(-B, B + 1) if (i, j) > (0, 0)]
t0 = time.time()
total = ok = 0
found = []
for m in range(1, mmax + 1):
    for S in itertools.combinations(half, m):
        plus = {}
        for k in S:
            plus[k] = 1
            plus[(-k[0], -k[1])] = 1
        base = cond_b(A, plus)
        total += 2 ** m
        if not (base['ineq1'] and base['ineq2'] and base['latt']):
            continue
        for sg in itertools.product((1, -1), repeat=m):
            f = {}
            for k, s in zip(S, sg):
                f[k] = s
                f[(-k[0], -k[1])] = s
            if not cond_b(A, f)['all']:
                continue
            ok += 1
            z = zeros(A, f)
            if z:
                found.append((S, sg, [(e, str(E)) for e, E, _ in z]))
print("A", sys.argv[1:5], "cosines <=", mmax, "|k_i| <=", B, ": potentials", total, ", satisfying (b)", ok, ", with a zero", len(found), " [%.0fs]" % (time.time() - t0))
for x in found:
    print("   ", x)
