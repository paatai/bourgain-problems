#!/bin/bash
# item (e): primes in each residue class mod 8 across scales (separates 2-adic local factor from scale trend)
cd "$(dirname "$0")"
export OMP_NUM_THREADS=5
./ncount 5 $(cat primes_mod8.txt) >> ncount_primes.txt
./ncount 5 4000037 4000003 >> ncount_primes.txt      # 1 and 3 mod 8, ~4e6
./ncount 4 1000033 1000003 4000037 4000003 9999991 >> ncount_n4.txt
echo DONE >> ncount_primes.txt
