#!/bin/bash
# Audit P192: the test of the full operator (lattice_ids.c, mu = 9/2) for large denominators q, one core.
# Theorem 1 claims a gap at the same place for all q with one constant eta_0. Predicted count: 2 q eps N.
cd "$(dirname "$0")"
gcc -O3 -march=native -DMU=4.5 -o /tmp/p192_ids_bigq lattice_ids.c -lm
W="-0.0850 -0.0820 -0.0810 -0.0790 -0.0770 -0.0750 -0.0730 -0.0720 -0.0700"
/tmp/p192_ids_bigq 233 377 -0.000618034 3e9 0.1234567 0.7654321 $W
/tmp/p192_ids_bigq 333 1000 0.000618034 6e9 0.1234567 0.7654321 $W
/tmp/p192_ids_bigq 382 1009 0.000618034 6e9 0.3141592 0.2718281 $W
