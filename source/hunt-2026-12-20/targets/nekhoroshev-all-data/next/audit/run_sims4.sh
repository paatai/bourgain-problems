#!/bin/bash
# Two links with a cubic term: q=3, lam=4, mu=0.005, rho=0.3, eta=1e-4, modes 0,20,-16,28,-21 and 80 -> 84 -> 91.
# Simultaneous tuning of two resonance functions; amplitudes and predictions from predict2.py.
cd "$(dirname "$0")"
gcc -O3 -march=native -ffast-math -o nls_split nls_split.c -lm
R=runs
run() { taskset -c 5 ./nls_split 3 4 0.005 256 $3 3200 160  0 0.3  20 $1  -16 0.3  28 $2  -21 0.3  80 1e-4 -- 0 20 -16 28 -21 80 84 91; }
date -u > $R/T4
run 0.29651151 0.29680243 0.0005  > $R/L2_tuned.out;  date -u >> $R/T4
run 0.3        0.3        0.0005  > $R/L2_equal.out;  date -u >> $R/T4
run 0.29640876 0.29669771 0.0005  > $R/L2_tuned6.out; date -u >> $R/T4
run 0.29651151 0.29680243 0.00025 > $R/L2_half.out;   date -u >> $R/T4
echo done > $R/DONE4
