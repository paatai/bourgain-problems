#!/bin/bash
# AI-generated (Cursor agent, audit of P185).  Full runs of cell_bound.c, one core.  Output: cell_bound.txt
cd "$(dirname "$0")"; B=/tmp/cb/cell_bound; mkdir -p /tmp/cb
gcc -O3 -march=native -fno-fast-math -Wall -o $B cell_bound.c -lm || exit 1
: > cell_bound.txt
for spec in "2.0 30 300 60000 1e-7" "1.0 40 200 80000 1e-7" "0.8 50 200 60000 1e-7" "0.5 80 200 40000 1e-8"; do
  s=$(date +%s); $B $spec g >> cell_bound.txt; echo "   (g n NX NY delta = $spec, $(( $(date +%s)-s )) s)" >> cell_bound.txt
done
