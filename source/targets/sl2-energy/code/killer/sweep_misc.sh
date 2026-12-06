#!/bin/bash
# Slab / spacing (lem:slab, F2), decoupling ratio (F3), families (F4, C3), layers, and the cocompact checks (C2).
OUT=${1:-/agent/work/sl2energy/killer}
mkdir -p "$OUT"
cd "$(dirname "$0")"
K="0.3333333333 0.5 0.6666666667 0.8"
{ ./kenergy slab 100 F 0.5 $K; ./kenergy slab 200 F 0.5 $K; ./kenergy slab 120 S 0.5 $K; } > "$OUT/slab.txt"
{ ./kenergy fam 100 F; ./kenergy fam 200 F; } > "$OUT/fam.txt"
{ for N in 50 100 200 300 400; do ./kquat energy $N 4; done; for N in 100 200 400; do ./kquat slab $N 0.5; done; } > "$OUT/quat.txt"
{ ./kenergy dec 50 F 0.5 4 0.5 0.6666666667 0.8; ./kenergy dec 100 F 0.5 4 0.5 0.6666666667 0.8; } > "$OUT/dec.txt"
./kenergy layers 60 F 4 2 > "$OUT/layers.txt"
echo done > "$OUT/misc.done"
