#!/bin/bash
# #X(kappa) growth (KILLER check of BK Lemma (6.23) beyond 'small kappa'). Output: $1/xcount_<norm>.txt
out=${1:-/agent/work/sl2energy/killer}
mkdir -p "$out"
cd "$(dirname "$0")"
for norm in F S; do
  : > "$out/xcount_$norm.txt"
  for N in 100 200 400 800 1600 3200; do
    ./kenergy xcount $N $norm 0.1 0.2 0.25 0.3333333333333333 0.4 0.5 0.6666666666666666 0.8 >> "$out/xcount_$norm.txt"
  done
done
echo done > "$out/xcount.done"
