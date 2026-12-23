#!/usr/bin/env bash
# Run after "lake exe cache get" in a clean checkout.
set -euo pipefail
cd "$(dirname "$0")"
export LEAN_NUM_THREADS=${LEAN_NUM_THREADS:-4}
bash check-deps.sh
lake env lean --version
lake build Audit
report=$(mktemp)
trap 'rm -f "$report"' EXIT
lake env lean -DwarningAsError=true Audit.lean > "$report"
cat "$report"
test "$(grep -c '^#print axioms ' Audit.lean)" -eq \
  "$(grep -Fc 'depends on axioms: [propext, Classical.choice, Quot.sound]' "$report")"
modules=(ArcGeometry ChordData ChordLocal ChordObstruction ChordGeometry P232 AllRadii)
lake env leanchecker --verbose "${modules[@]}"
if [[ -n ${LEAN4LEAN:-} ]]; then
  lake env "$LEAN4LEAN" --verbose "${modules[@]}"
fi
