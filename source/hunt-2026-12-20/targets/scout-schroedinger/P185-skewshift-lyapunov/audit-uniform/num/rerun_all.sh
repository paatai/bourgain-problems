#!/bin/bash
# reruns of the author's programs (copies in num/rerun); outputs *.out are compared with uniform/*.out
cd "$(dirname "$0")/rerun"; P=../../..; export PYTHONPATH=$P/audit-bulk/B OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
r() { name=$1; shift; s=$(date +%s); timeout 1100 taskset -c 0 "$@" > $name.out 2> $name.err; echo "$name: exit $?, $(( $(date +%s) - s )) s, $(cmp -s $name.out $P/uniform/$name.out && echo identical || echo different)"; }
r test_sums python3 test_sums.py
r test_cell_uniform python3 test_cell_uniform.py
gcc -O3 -march=native test_dos.c -lm -o test_dos && r test_dos ./test_dos < test_dos.in
r test_adversarial python3 test_adversarial.py
r lyap5 $P/audit-bulk/B/own_lyap < lyap5.in
taskset -c 0 python3 $P/audit-bulk/B/own_predict.py < lyap5.out > lyap5_pred.txt; echo "lyap5_pred: $(cmp -s lyap5_pred.txt $P/uniform/lyap5_pred.txt && echo identical || echo different)"
( cd $P/audit-uniform && timeout 1100 taskset -c 0 python3 num/rerun/check_outlier.py > num/rerun/check_outlier.out 2> num/rerun/check_outlier.err; echo "check_outlier: exit $?, $(cmp -s num/rerun/check_outlier.out ../uniform/check_outlier.out && echo identical || echo different)" )
