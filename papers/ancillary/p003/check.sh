#!/bin/bash
# usage: ./check.sh PATH_OF_MATHLIB
# PATH_OF_MATHLIB is a compiled copy of Mathlib, tag v4.36.0, for Lean 4.36.0.
# The compiled files are written to ./out. Time: about two minutes on one core.
# Another Lean binary can be given with the variable LEAN.
set -e
M=$(cd "$1" && pwd)
cd "$(dirname "$0")"
P=$M/.lake/build/lib/lean
for d in "$M"/.lake/packages/*/; do P=$P:${d}.lake/build/lib/lean; done
mkdir -p out
export LEAN_PATH=$P:$PWD/out
LEAN=${LEAN:-lean}
$LEAN --version
for f in Sec6 Sec7 Sec5a Sec5b Sec5c Sec5d Final Final2 StepC2 Final3 Sec44c; do
  echo "== $f.lean  sha256 $(sha256sum $f.lean | cut -c1-64)"
  $LEAN -j1 -o out/$f.olean $f.lean
done
echo "All files were compiled without errors."
