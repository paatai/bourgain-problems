#!/bin/bash
# Theorem C, part 4: L(E+it)-L0(E+it) against Re lambda^2/(4(4-z^2)) at t = B lambda^2
cd "$(dirname "$0")"
./own_complex golden 0.03 0.5 4e7 6 1 0.25 1 4 16 64
for al in golden sqrt2 e cbrt3 pi; do
  for E in 0.0 0.5 1.0 1.7; do
    for l in 0.1 0.03 0.01; do ./own_complex $al $l $E 2e7 4 3 0.25 1 4 16 64; done
  done
done
