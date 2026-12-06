#!/bin/bash
# Energy / max r(M) / D-class sweep (KILLER). Output: $1/energy_<norm>_<N>.txt
out=${1:-/agent/work/sl2energy/killer}
thr=${2:-4}
mkdir -p "$out"
cd "$(dirname "$0")"
for N in 25 50 75 100 125 150 175 200; do
  ./kenergy energy $N F $thr 2 > "$out/energy_F_$N.txt"
done
for N in 20 40 80 120 160; do
  ./kenergy energy $N S $thr 2 > "$out/energy_S_$N.txt"
done
echo done > "$out/energy_sweep.done"
