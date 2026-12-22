#!/bin/bash
# usage: ./run.sh File.lean   (one core, Mathlib is only read)
M=/tmp/p175/mathlib-v4.36.0
P=$M/.lake/build/lib/lean
for d in $M/.lake/packages/*/; do P=$P:${d}.lake/build/lib/lean; done
export LEAN_PATH=$P:$(pwd)/out
export LEAN_NUM_THREADS=1
mkdir -p out
L=$HOME/.elan/toolchains/leanprover--lean4---v4.36.0/bin/lean
b=$(basename "$1" .lean)
taskset -c 6 $L -j1 -o out/$b.olean "$1"
