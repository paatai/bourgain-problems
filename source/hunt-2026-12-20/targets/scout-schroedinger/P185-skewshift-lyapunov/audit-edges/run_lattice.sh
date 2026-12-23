#!/bin/bash
# lattice exponents, tau = 0. N is chosen such that there are about 2e4 to 1e5 cells (N*q*eps)
K="0.1 0.2 0.3 0.5 1.0 1.6"
for mu in 0.5 2 4 4.5; do
 for pq in "0 1" "1 2" "1 3" "2 5"; do
  for eta in 1e-2 1e-3 1e-4; do
    set -- $pq; q=$2
    case $eta in 1e-2) N=$((q*20000000));; 1e-3) N=$((q*100000000));; 1e-4) N=$((q*400000000));; esac
    ./own_lyap $1 $2 1 $eta $mu 0 $N 7 $K
  done
 done
done
