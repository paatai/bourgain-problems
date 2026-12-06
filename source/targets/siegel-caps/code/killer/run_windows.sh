#!/bin/bash
# item (e): window averages of N_5(lam)/lam^1.5 at several scales (average over consecutive lam kills local-factor noise)
cd "$(dirname "$0")"
export OMP_NUM_THREADS=4
./ncount 5 $(seq 10000 10099) >> ncount_win_1e4.txt
./ncount 5 $(seq 300000 300047) >> ncount_win_3e5.txt
./ncount 5 $(seq 1000000 1000023) >> ncount_win_1e6.txt
echo DONE >> ncount_win_1e6.txt
