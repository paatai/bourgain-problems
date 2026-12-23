#!/bin/bash
# Audit of GROWTH-2: the equation itself (split step, pde_split.c of the first audit) for a much longer time than J/80.
# columns: tau, |u_n|^2/rho^2 for M0, M1, alpha, beta, g, then the mass of all other modes / rho^2, mass error, energy error
# build first: gcc -O3 -march=native -o /tmp/audit3_split ../audit-growth-2/pde_split.c -l:libfftw3.so.3 -lm
P=/tmp/audit3_split
run() { echo "== $1: N=$2 dt=$3 rho=$4 tau_end=$5 modes $7"; set -- "$@"; $P $2 $3 2 1 $4 $5 $6 5 $7 2>&1; }
good="0 0.1 0 9 0 0 -16 1 0 -55 1 0 -40 1 0"      # u=3, t=5: (C1), (C2), (C3) hold
bad="0 0.1 0 1 0 0 -3 1 0 -8 1 0 -6 1 0"           # u=1, t=2: (C1), (C2) hold, (C3) fails: beta + (-2) + (-2) <-> g+g+M0 etc.
run "good chain" 256 3e-4 0.12 2 16 "$good"
run "chain without (C3)" 64 1e-3 0.12 4 16 "$bad"
run "good chain" 256 3e-4 0.09 1 8 "$good"
run "chain without (C3)" 64 1e-3 0.09 2 8 "$bad"
date -u
