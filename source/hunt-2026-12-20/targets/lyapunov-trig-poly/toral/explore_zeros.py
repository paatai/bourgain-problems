# enumeration of small potentials with coefficients +-1 that have a zero (exploration only)
import itertools, sys, subprocess
from zeros import *
A = tuple(int(x) for x in sys.argv[1].split(',')); mmax = int(sys.argv[2]); B = int(sys.argv[3])
pairs = [(i, j) for i in range(-B, B + 1) for j in range(-B, B + 1) if (i, j) > (0, 0)]
found = []; tested = passed = 0
for m in range(1, mmax + 1):
    for S in itertools.combinations(pairs, m):
        f = real({k: 1 for k in S}); tested += 1
        if necessary(A, f): continue
        for signs in itertools.product((1, -1), repeat=m):
            g = real({k: s for k, s in zip(S, signs)})
            if necessary(A, g): continue
            passed += 1
            z = zeros(A, g)
            if z: found.append((S, signs, [(e, float(x)) for e, x in z]))
print("A", A, "tested sets", tested, "signed potentials that satisfy the necessary conditions", passed, "with a zero", len(found))
for x in found[:80]: print(x)
