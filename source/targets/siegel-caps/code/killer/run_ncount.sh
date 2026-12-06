#!/bin/bash
# KILLER item (e) driver: N_5(lam), N_4(lam) scans.  Outputs in ncount_n5.txt / ncount_n4.txt / ncount_window.txt
cd "$(dirname "$0")"
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-5}
# n = 4 sanity (proved case)
./ncount 4 10000 100000 1000000 1048576 720720 2000000 4782969 8388608 10000000 >> ncount_n4.txt
# n = 5 main scan
./ncount 5 10000 20000 50000 100000 200000 500000 720720 746496 1000000 1000001 1048576 1594323 2000000 2097152 >> ncount_n5.txt
# windows of consecutive lam (fluctuations / worst lam)
for l in $(seq 100000 100099); do ./ncount 5 $l; done >> ncount_window.txt
for l in $(seq 1000000 1000023); do ./ncount 5 $l; done >> ncount_window.txt
./ncount 5 4000000 4194304 >> ncount_n5.txt
./ncount 5 8000000 >> ncount_n5.txt
echo DONE >> ncount_n5.txt
