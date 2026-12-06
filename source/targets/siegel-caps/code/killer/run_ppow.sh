#!/bin/bash
# prime-power families for item (e): is the arithmetic enhancement at lam = p^k polynomial in k (ok) or geometric (counterexample)?
cd "$(dirname "$0")"
export OMP_NUM_THREADS=3
./ncount 5 19683 59049 177147 531441 1594321 1594325 1594327 1062882 >> ncount_ppow.txt     # 3^9..3^12, 3^13 +-, 2*3^12
./ncount 5 15625 78125 390625 1953125 >> ncount_ppow.txt          # 5^6..5^9
./ncount 5 16807 117649 823543 >> ncount_ppow.txt                 # 7^5..7^7
./ncount 5 16384 32768 65536 131072 262144 524288 >> ncount_ppow.txt  # 2^14..2^19
./ncount 5 279936 1679616 810000 >> ncount_ppow.txt               # 6^7, 6^8, 30^4
./ncount 5 1594323 >> ncount_ppow.txt
echo DONE >> ncount_ppow.txt
