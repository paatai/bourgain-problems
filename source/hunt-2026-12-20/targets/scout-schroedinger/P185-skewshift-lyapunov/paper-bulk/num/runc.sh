#!/bin/bash
export OMP_NUM_THREADS=1
cd /tmp/p185bulk/num
( ./a30 2 5 1e-8 30 1000 31 0.22 0.34
./a30 0 1 1e-8 30 200 32 0.15 ) > e8.out 2>&1
echo done >> e8.out
