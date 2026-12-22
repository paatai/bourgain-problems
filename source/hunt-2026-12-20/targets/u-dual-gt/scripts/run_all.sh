#!/bin/bash
# runs gap_search.py for several spaces/sizes, 3 at a time (the machine is shared)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
jobs=("U 12" "U 16" "U 24" "Z 64" "Zh 64" "A 32" "U 32")
printf '%s\n' "${jobs[@]}" | xargs -P 3 -L 1 bash -c 'nice -n 10 python3 gap_search.py --space $0 --n $1 --steps 60 --starts 48 > out/gap_$0_$1.txt 2>&1'
