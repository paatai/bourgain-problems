#!/bin/bash
export OMP_NUM_THREADS=1
cd /tmp/p185bulk/num
( ./a30 0 1 1e-8 70 60 41 0.15 0.25 0.35 0.42
./a30 1 2 1e-8 70 120 42 0.17 0.30 0.41
./a30 1 3 1e-8 70 180 43 0.21 0.27 0.38
./a30 2 5 1e-8 70 300 44 0.22 0.34 ) > a70.out 2>&1
echo done >> a70.out
