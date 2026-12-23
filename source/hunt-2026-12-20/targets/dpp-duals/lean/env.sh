# Environment for checking the files with the Mathlib build that is already on this machine (read-only use).
MLROOT=/home/ubuntu/work/lean/AP_in_Hinfty-Lean-4/.lake/packages
TC=$HOME/.elan/toolchains/leanprover--lean4---v4.36.0
export LEAN_PATH="$PWD/.build"
for p in mathlib batteries aesop Qq proofwidgets importGraph LeanSearchClient plausible Cli; do
  export LEAN_PATH="$LEAN_PATH:$MLROOT/$p/.lake/build/lib/lean"
done
export LEAN_NUM_THREADS=2
LEAN="nice -n 5 $TC/bin/lean -j 2"
