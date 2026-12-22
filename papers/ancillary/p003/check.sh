#!/bin/bash
# usage: ./check.sh PATH_OF_MATHLIB [independent]
#
# PATH_OF_MATHLIB is a compiled copy of Mathlib, tag v4.36.0, for Lean 4.36.0.
# All files are compiled one after the other into ./out.  Time: about four minutes on one core.
#
# With the second argument the compiled files are then checked again by leanchecker, and the final theorems and
# everything on which they depend are checked by two other type checkers, nanoda and con-ron.  The theorems that
# nanoda prints have to agree with statements.txt.  The three programs belong to Lean 4.36.0.
# Time: about five more minutes.
#
# Another Lean binary can be given with the variable LEAN.
set -e -o pipefail
M=$(cd "$1" && pwd)
cd "$(dirname "$0")"
P=$M/.lake/build/lib/lean
for d in "$M"/.lake/packages/*/; do P=$P:${d}.lake/build/lib/lean; done
rm -rf out
mkdir out
export LEAN_PATH=$P:$PWD/out
LEAN=${LEAN:-lean}
FILES="Sec6 Sec7 Sec5a Sec5b Sec5c Sec5d Final Final2 StepC2 Final3 Sec44c
  RNPMart RNPProd RNPBush RNPCells RNPCalc RNPSigns RNPStep RNPTree RNPAvg RNPGlue
  RNPCaseA RNPCaseB Theorem1 Remarks"

if grep -n -w "sorry\|axiom\|native_decide\|admit\|unsafe\|implemented_by" *.lean; then
  echo "forbidden word"; exit 1
fi
$LEAN --version
for f in $FILES; do
  echo "== $f.lean  sha256 $(sha256sum $f.lean | cut -c1-64)"
  $LEAN -j1 -o out/$f.olean $f.lean
done
echo "All files were compiled without errors."
[ "$2" = independent ] || exit 0

BIN=$($LEAN --print-prefix)/bin
export LEAN_NUM_THREADS=1
echo
echo "== leanchecker"
for f in $FILES; do
  "$BIN/leanchecker" $f
  echo "$f: no errors"
done

echo
echo "== nanoda"
THEOREMS="theorem1_first theorem1 theorem1_basic theorem1_iff theorem2_unconditional theorem2_RNP
  no_l1n_unconditional RNP_iff RNP_real not_RNP_linfty RNP.subspace"
DEFINITIONS="RNP IsBasic WeakOpen PCP CPCP SmallSlices HasL1n"
"$BIN/leanexport" Remarks Sec44c -- $(printf 'P003.%s ' $THEOREMS RNP_universe lemma6_complex) > out/export.ndjson
NAMES=$(printf '"P003.%s", ' $DEFINITIONS $THEOREMS)
cat > out/nanoda.json <<EOF
{
  "export_file_path": "$PWD/out/export.ndjson",
  "use_stdin": false,
  "permitted_axioms": ["propext", "Classical.choice", "Quot.sound"],
  "unpermitted_axiom_hard_error": true,
  "nat_extension": true,
  "string_extension": true,
  "pp_declars": [${NAMES%, }],
  "pp_output_path": "$PWD/out/statements.txt",
  "pp_to_stdout": false,
  "print_success_message": true
}
EOF
: > out/statements.txt
"$BIN/nanoda_bin" out/nanoda.json
cmp out/statements.txt statements.txt
echo "The printed statements agree with statements.txt."

echo
echo "== con-ron"
"$BIN/con-ron" --jobs=1 out/export.ndjson
