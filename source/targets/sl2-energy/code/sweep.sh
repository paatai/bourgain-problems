#!/bin/bash
# Reproduce the numerics in ../STATUS.md (about 15 minutes on 4 cores).
# Memory: about threads * 2*(4N)^3 bytes for the uint16 count arrays (about 4 GB at N=200 with 4 threads).
#   gcc -O3 -march=native -fopenmp -o energy energy.c -lm
#   ./sweep.sh runs && python3 fit.py runs F && python3 fit.py runs S
out=${1:-runs}; mkdir -p "$out"
for N in 10 14 20 28 40 56 64 80 90 100 113 128 144 160 180 200; do ./energy $N F 4 > "$out/F_$N.txt"; done
for N in 10 14 20 28 40 56 64 80 100 113 128 144 160; do ./energy $N S 4 > "$out/S_$N.txt"; done
