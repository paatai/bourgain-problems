#!/bin/bash
# second set of runs: (a) cubic equation alone (mu=0): no coupling at all; (b) eta not << rho^q;
# (c) tuned run with half the step size and prep=1; (d) q=3, lambda=+2, mu=0.04 (defocusing), tuned.
cd "$(dirname "$0")"
R=runs
taskset -c 5 ./nls_if 3 -2 0    31 256 0.002 7000 100 1 0 0.2 0 5 0.19907385 0 -4 0.2 0 20 1e-4 0 -- 0 5 -4 20 21 > $R/M0_0.19907385.out
taskset -c 5 ./nls_if 3 -2 0.04 31 256 0.002 7000 100 1 0 0.2 0 5 0.19907385 0 -4 0.2 0 20 1e-2 0 -- 0 5 -4 20 21 > $R/Eta1e-2.out
taskset -c 5 ./nls_if 3 -2 0.04 31 256 0.002 7000 100 1 0 0.2 0 5 0.19907385 0 -4 0.2 0 20 3e-2 0 -- 0 5 -4 20 21 > $R/Eta3e-2.out
taskset -c 5 ./nls_if 3 -2 0.04 31 256 0.001 7000 100 1 0 0.2 0 5 0.19907385 0 -4 0.2 0 20 1e-4 0 -- 0 5 -4 20 21 > $R/F_half_0.19907385.out
echo done > $R/DONE2
