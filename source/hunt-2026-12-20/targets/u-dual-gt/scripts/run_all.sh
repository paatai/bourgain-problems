#!/bin/bash
# runs gap_search.py for several spaces/sizes, 8 at a time
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
jobs=()
for n in 4 8 12 16 24; do for s in U A; do jobs+=("$s $n"); done; done
for n in 4 8 16 32; do for s in Z Zh; do jobs+=("$s $n"); done; done
printf '%s\n' "${jobs[@]}" | xargs -P 8 -L 1 bash -c 'python3 gap_search.py --space $0 --n $1 --steps 60 --starts 48 > out/gap_$0_$1.txt 2>&1'
