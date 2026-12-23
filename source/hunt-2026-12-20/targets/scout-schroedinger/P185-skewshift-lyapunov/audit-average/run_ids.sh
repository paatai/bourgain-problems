#!/bin/bash
# density of states at small scales and visible gaps; windows of length 100 lambda^2
cd "$(dirname "$0")"
: > ids.txt
for al in golden sqrt2 e cbrt3 pi; do ./own_ids $al 0.1 0.5 1.5 4000 2000000 11 >> ids.txt; done
for al in golden sqrt2 e cbrt3 pi; do ./own_ids $al 0.1 -0.5 0.5 4000 2000000 12 >> ids.txt; done
for al in golden sqrt2 e cbrt3 pi; do ./own_ids $al 0.05 0.875 1.125 4000 8000000 13 >> ids.txt; done
for al in golden sqrt2 e cbrt3 pi; do ./own_ids $al 0.02 0.98 1.02 4000 50000000 14 >> ids.txt; done
echo "done" >> ids.txt
