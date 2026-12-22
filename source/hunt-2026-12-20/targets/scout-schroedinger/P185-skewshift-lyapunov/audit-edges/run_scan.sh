#!/bin/bash
# fine scan of energies: 200 values k = 0.06, 0.07, ..., 2.05, tau = 0; is there an exceptional energy?
cd "$(dirname "$0")"
rm -f scan_lattice.txt scan_model.txt
for case in "4 0 1 1e-3 100000000" "4 2 5 1e-3 300000000" "4 0 1 1e-2 20000000" "2 1 2 1e-3 150000000" "5 1 3 1e-3 200000000"; do
  set -- $case
  for b in 0 1 2 3 4; do
    K=$(python3 -c "print(' '.join('%.2f'%(0.06+0.01*(40*$b+i)) for i in range(40)))")
    ./own_lyap $2 $3 1 $4 $1 0 $5 $((21+b)) $K >> scan_lattice.txt
  done
done
for mu in 4 2 5; do
  for i in $(seq 0 199); do
    k=$(python3 -c "print('%.2f'%(0.06+0.01*$i))")
    ./own_model $mu 0 $k 160 30 0.002 >> scan_model.txt
  done
done
