#!/bin/bash
# AUDITOR1: table of exhaustive box sums (box_sum.c). Output: box_sum.out
set -e
cd "$(dirname "$0")"
gcc -O3 -march=native -fopenmp -Wall box_sum.c -o /tmp/box_sum_aud1 -lm
{
echo "# grid: lam x L (L fixed, lam varied over primes, prime powers, highly composite numbers)"
for L in 4 6 8 10 12 14 16; do
  for lam in 10007 1000003 65536 1048576 59049 1594323 390625 720720 1081080 4324320 735134400 3600 46656 2985984; do
    /tmp/box_sum_aud1 $lam $L
  done
done
echo "# natural scale L = lam^{1/4}/2"
for lam in 4096 10000 65536 160000 531441 1000000 1048576 2985984 4000000 4194304 4324320 9765625; do
  L=$(python3 -c "print($lam**0.25/2)")
  /tmp/box_sum_aud1 $lam $L
done
echo "# large L"
for lam in 720720 1048576 1594323 1000003; do
  /tmp/box_sum_aud1 $lam 20
done
} > box_sum.out
