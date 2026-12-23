#!/bin/bash
# all simulations of the audit, one core
cd "$(dirname "$0")"
gcc -O3 -march=native -ffast-math -o nls_if nls_if.c -lm
# F: focusing, one link, q=3, lam=-2, mu=0.04, rho=0.2, eta=1e-4; amplitude of the mode 5 varied (tuning)
for a in 0.19907385 0.20000000 0.19813127 0.20099751; do
  ./nls_if 3 -2 0.04 31 256 0.002 7000 70 1  0 0.2 0  5 $a 0  -4 0.2 0  20 1e-4 0 -- 0 5 -4 20 21 > runs/F_$a.out
done
# C: two links, q=3, lam=0, mu=1, rho=0.2, eta=1e-4
./nls_if 3 0 1 127 1024 1e-4 170 85 0  0 0.2 0  20 0.2 0  -16 0.2 0  28 0.2 0  -21 0.2 0  80 1e-4 0 -- 0 20 -16 28 -21 80 84 91 > runs/C_0.2.out
# Q: q=4, one link xi=6 (0,6,-5; 30->31), lam=0, mu=1
./nls_if 4 0 1 47 512 5e-4 1200 60 0  0 0.2 0  6 0.2 0  -5 0.2 0  30 1e-4 0 -- 0 6 -5 30 31 > runs/Q_0.2.out
echo done > runs/DONE1
