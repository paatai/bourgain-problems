#!/bin/bash
# Audit P192: further tests of the full operator (own Sturm count program lattice_ids.c), one core.
# A: wider energy window for larger eta: where does the gap of the full operator close (mu = 4.5)?
# B: a FIXED coupling lam = 0.001 and frequencies near different fractions p/q: mu = lam/(pi sqrt(q) eps) is put to 4.2 and 4.8.
#    Edges for eta -> 0 (float_mu_window.py): mu=4.2: (-0.05569,-0.04611), mu=4.8: (-0.10890,-0.10297).
cd "$(dirname "$0")"
for m in 4.2 4.5 4.8; do gcc -O3 -march=native -DMU=$m -o /tmp/p192_ids_$m lattice_ids.c -lm; done
echo "=== A. mu=4.5, larger eta"
W="-0.1250 -0.1200 -0.1150 -0.1120 -0.1100 -0.1080 -0.1070 -0.1060 -0.1050 -0.1040 -0.1030 -0.1020 -0.1000 -0.0980 -0.0960 -0.0950 -0.0940 -0.0930 -0.0920 -0.0910 -0.0900 -0.0880 -0.0860 -0.0840"
for eta in 0.01001 0.00803 0.00706 0.00618033988 0.00501; do /tmp/p192_ids_4.5 0 1 $eta 1e8 0.1234567 0.7654321 $W; done
/tmp/p192_ids_4.5 1 3 0.00748129 2e8 0.1234567 0.7654321 $W
echo "=== B. fixed coupling lam=0.001"
python3 - <<'PY' > /tmp/p192_B.txt
import math
for mu,es in ((4.2,"-0.0620 -0.0590 -0.0580 -0.0570 -0.0560 -0.0550 -0.0530 -0.0510 -0.0490 -0.0480 -0.0470 -0.0460 -0.0440"),(4.8,"-0.1150 -0.1130 -0.1120 -0.1110 -0.1100 -0.1090 -0.1080 -0.1070 -0.1060 -0.1050 -0.1040 -0.1030 -0.1000")):
    for p,q in ((0,1),(1,2),(1,3),(2,5),(3,7),(5,8)):
        eps=0.001/(math.pi*mu*math.sqrt(q)); print(mu,p,q,repr(q*q*eps),"6e8" if q>=5 else "4e8",es)
PY
while read mu p q eta N es; do /tmp/p192_ids_$mu $p $q $eta $N 0.1234567 0.7654321 $es; done < /tmp/p192_B.txt
