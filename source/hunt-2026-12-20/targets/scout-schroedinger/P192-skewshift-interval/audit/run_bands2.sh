#!/bin/bash
# Audit P192: for which N has alpha = 1/N (mu = 9/2) a common gap between band 2 and band 3?  Does the answer depend only on eta?
B=/tmp/p192_bands
f() { awk -v n="$1" '{for(i=1;i<=NF;i++){if($i ~ /^t2=/)t=substr($i,4)+0;if($i ~ /^b3=/)b=substr($i,4)+0;if($i ~ /^eta=/)e=substr($i,5)+0};printf "%s eta=1/%.2f t2=%.5f b3=%.5f b3-t2=%+.5f %s\n",n,1/e,t,b,b-t,(b>t?"GAP":"no gap")}'; }
echo "=== alpha=1/N, mu=9/2, N=140..260"
for n in $(seq 140 260); do $B 1 $n 0 1 4.5 800 | f "N=$n"; done
echo "=== alpha = 1/2 + 1/(2N), eta = 2/N"
for N in $(seq 301 4 441); do P=$(( (N+1)/2 )); $B $P $N 1 2 4.5 800 | f "N=$N"; done
echo "=== alpha = 1/(a + r/s): J = s wells in one period, all with 1/eta between 100 and 200"
for a in 100 110 120 125 130 135 140 145 150 155 160 161 165 170 175 180 185 190 200; do for rs in "0 1" "1 2" "1 3" "1 4" "1 5" "2 5" "4 5" "3 7" "5 8"; do set -- $rs; $B $2 $((a*$2+$1)) 0 1 4.5 240 | f "a=$a+$1/$2"; done; done
