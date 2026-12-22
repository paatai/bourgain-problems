#!/bin/bash
# Compile the given modules (default: all, in the order of the imports) with the Mathlib build that is
# already on this machine; 2 threads. Output in .build/ . For a check from scratch: rm -rf .build; ./build.sh
cd "$(dirname "$0")"; . ./env.sh
mods=("$@"); [ ${#mods[@]} -eq 0 ] && mods=(Statement Weak Tree Big Theta Step Sum Duals Main StatementComplex Complex Sanity)
mkdir -p .build/DPPDuals
for m in "${mods[@]}"; do
  s=$(date +%s)
  $LEAN -DautoImplicit=false -R . -o .build/DPPDuals/$m.olean DPPDuals/$m.lean || { echo "FAILED $m"; exit 1; }
  echo "ok $m $(( $(date +%s) - s )) s"
done
