#!/bin/bash
# larger denominators, tau = 0; about 400 to 1000 cells times ... N*q*eps cells
K="0.1 0.2 0.3 0.5 1.0 1.6"
for mu in 2 4; do
 for pq in "5 13" "34 89"; do
  for eta in 1e-3 1e-4; do
    set -- $pq; q=$2
    # cells = N*eta/q ; aim at 3000 cells
    N=$(python3 -c "print(int(min(3000*$q/$eta,2.0e9)))")
    ./own_lyap $1 $2 1 $eta $mu 0 $N 11 $K
  done
 done
done
