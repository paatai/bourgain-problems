#!/bin/bash
# AUDITOR1: exact N_5(lam) table (nd_count.c, orbit mode) and Gram tables for gram_table.py.
# Output: nd_count.out, gram_<lam>.txt
set -e
cd "$(dirname "$0")"
gcc -O3 -march=native -fopenmp -Wall nd_count.c -o /tmp/nd_count_aud1 -lm
{
for lam in 50 100 257 2000 3001; do
  /tmp/nd_count_aud1 full $lam
done
for lam in 10000 10001 10002 10003 10004 10005 10006 10007 10008 10009; do
  /tmp/nd_count_aud1 orbit $lam gram_$lam.txt
done
for lam in 20000 50000 100000 177147 200000; do
  /tmp/nd_count_aud1 orbit $lam gram_$lam.txt
done
for lam in 500000 720720 746496 1000000 1000001 1048576 1594323 2000000; do
  /tmp/nd_count_aud1 orbit $lam
done
} > nd_count.out
