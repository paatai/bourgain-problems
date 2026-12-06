#!/bin/bash
# D=4 class split (M in 2Z^4 vs not; small ||M||) for the Frobenius and sup norms. Output: $1/split_<norm>_<N>.txt
OUT=${1:-/agent/work/sl2energy/killer}
mkdir -p "$OUT"
cd "$(dirname "$0")"
for N in 50 100 150 200; do ./kenergy energy $N F 4 2 > "$OUT/split_F_$N.txt"; done
for N in 40 80 120; do ./kenergy energy $N S 4 2 > "$OUT/split_S_$N.txt"; done
echo done > "$OUT/split.done"
