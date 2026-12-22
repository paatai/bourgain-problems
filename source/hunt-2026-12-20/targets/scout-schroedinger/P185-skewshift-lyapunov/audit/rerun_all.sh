#!/bin/bash
# AI-generated: reruns the constructor's four scripts unchanged, one core, output to audit/rerun/
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")/.."
for s in kruger_highprec lyap_check outlier_check highprec_check; do
  t0=$SECONDS
  nice -n 5 python3 $s.py > audit/rerun/$s.out 2> audit/rerun/$s.err; rc=$?
  echo "$s exit $rc, $((SECONDS-t0)) s" >> audit/rerun/status.txt
done
echo done >> audit/rerun/status.txt
