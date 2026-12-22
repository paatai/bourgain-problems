#!/bin/bash
# Recomputes the numbers used in ../AUDIT.md.
#   ./run_all.sh fast    exact checks only (exact_lambda.py, exact_forms.py, exact_energy.c), about 2 minutes on one core
#   ./run_all.sh         everything, about 15 minutes of CPU time on one core
# New outputs go to $W (default /tmp/p291_audit); compare them with the .out files and with out/ .
# Expected differences: run times in exact_lambda.out, rounding in n4_p4_quadrature.txt, comment lines.
set -e
cd "$(dirname "$0")"
W=${W:-/tmp/p291_audit}
mkdir -p "$W"
for f in lpnorm localfac avgkernel; do gcc -O3 -march=native -ffast-math -o "$W/$f" $f.c -lm; done
gcc -O3 -march=native -o "$W/exact_energy" exact_energy.c

# exact arithmetic: N_M, S_M(l), Lambda(M), Lemma 5, Lemma 4 for M = 15, Theorem 2
python3 exact_lambda.py > "$W/exact_lambda.out"
python3 exact_forms.py > "$W/exact_forms.out"
"$W/exact_energy" 4 1 3 15 97 105 113 1155 1163 3465 3457 3449 > "$W/n4_p4_exact.txt"
"$W/exact_energy" 3 1 9 25 49 121 169 441 529 3969 3721 11025 10201 11881 > "$W/n3_p6_exact.txt"
[ "$1" = fast ] && exit 0

# ||K_k||_p by quadrature: exact up to rounding for n = 4 (p = 4) and n = 3 (p = 6), two grids for n = 6 (p = 3)
"$W/lpnorm" 4 140 0 4 1 3 15 105 315 945 1155 97 113 89 137 331 283 1163 1123 1171 1187 1091 > "$W/n4_p4_quadrature.txt"
"$W/lpnorm" 4 492 0 4 15015 10395 3465 15031 14983 14951 3457 3449 3433 >> "$W/n4_p4_quadrature.txt"
"$W/lpnorm" 3 1387 0 6 53361 52441 11025 10201 11881 441 1 3969 > "$W/n3_p6_quadrature.txt"
for t in 0 1; do
    "$W/lpnorm" 6 138 $t 3 1155 1163 1171 1123 1187 1091 945 953 937 > "$W/n6_p3_G138_theta$t.txt"
    "$W/lpnorm" 6 84 $t 3 $(seq 1 420) > "$W/n6_p3_all_G84_theta$t.txt"
done
"$W/lpnorm" 6 138 0 3 1105 1097 1129 1153 1049 1033 > "$W/n6_p3_G138b_theta0.txt"

# direct test of Lemma 3
"$W/avgkernel" 3 540 0 6 4000 1 9 25 225 > "$W/avgkernel_n3_p6.txt"
"$W/avgkernel" 4 180 0 4 1000 1 3 5 15 105 > "$W/avgkernel_n4_p4.txt"
"$W/avgkernel" 6 82 0 3 200 1 3 5 15 > "$W/avgkernel_n6_p3.txt"
"$W/avgkernel" 6 114 0 3 400 1 3 5 15 >> "$W/avgkernel_n6_p3.txt"

# local factors of one kernel K_k (cross-check of the formulas in n6_model.py)
: > "$W/localfac_n4_p4.txt"
for a in "3 1 3 9 27" "9 1 3 9 27" "27 1 3 9 27" "81 1 3 9 27" "5 1 5 25" "25 1 5 25" "125 1 5 25" "7 1 7 49" "49 1 7 49"; do
    "$W/localfac" 4 4 $a >> "$W/localfac_n4_p4.txt"
done
for s in 11 13 17 19 23 29 31 37 41 43 47; do "$W/localfac" 4 4 $s 1 $s >> "$W/localfac_n4_p4.txt"; done
: > "$W/localfac_n6_p3.txt"
for a in "3 1 3 9" "9 1 3 9" "27 1 3 9" "5 1 5 25" "25 1 5 25" "7 1 7 49" "49 1 7 49"; do
    "$W/localfac" 6 3 $a >> "$W/localfac_n6_p3.txt"
done
for s in 11 13 17 19 23; do "$W/localfac" 6 3 $s 1 $s >> "$W/localfac_n6_p3.txt"; done

# tables and models; they read the stored files in out/
python3 growth.py > "$W/growth.out"
python3 n6_model.py > "$W/n6_model.out"
python3 tables.py > "$W/tables.out"
