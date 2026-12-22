#!/bin/bash
# Audit P192: independent check of Table 1, Remark (constants) and Section 6 item 3 / note B4.  One core.
B=/tmp/p192_bands; gcc -O3 -march=native -o $B "$(dirname "$0")/lattice_bands.c" -lm
echo "=== rows of Table 1 and of lattice_table_out.txt, 160 values of y"
for r in "1 400 0 1" "401 801 1 2" "401 1202 1 3" "801 2002 2 5" "1 1600 0 1" "1601 3201 1 2" "1601 4802 1 3" "3201 8002 2 5" "1 6400 0 1" "134 401 1 3" "1 160 0 1" "1 180 0 1" "1 1300 0 1"; do $B $r 4.5 160; done
echo "=== the same with 1600 values of y"
for r in "1 400 0 1" "401 801 1 2" "401 1202 1 3" "801 2002 2 5" "1 1600 0 1" "1601 3201 1 2" "1601 4802 1 3" "3201 8002 2 5" "1 6400 0 1" "134 401 1 3" "1 160 0 1" "1 180 0 1" "1 1300 0 1"; do $B $r 4.5 1600; done
echo "=== other numerators and larger q (uniformity in q), eta close to 1/1600"
$B 4801 11202 3 7 4.5 800; $B 8002 12803 5 8 4.5 800; $B 1601 20814 1 13 4.5 400
echo "=== where does the gap close for alpha = 1/N, mu = 9/2 ?"
for n in 150 160 165 168 170 172 174 175 176 177 178 179 180 185 190 200 220 250 300; do $B 1 $n 0 1 4.5 800; done
echo "=== alpha = 1/N, other mu"
for n in 120 130 140 150 160 170; do for m in 3.6 3.8 4.0 4.1 4.2 4.3 4.4 4.6 4.8 5.0; do $B 1 $n 0 1 $m 800; done; done
echo "=== when does the gap contain [-0.077,-0.073] ?  (need b3 > -0.073)"
for n in 1200 1250 1280 1290 1300 1310 1320 1350 1400; do $B 1 $n 0 1 4.5 1600; done
