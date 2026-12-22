#!/bin/bash
# Reproduces the outputs *_output.txt of the audit scripts (the reruns of the constructor's scripts are not included).
# Twelve single-threaded processes in parallel; about 20 minutes with one core per process.
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
parts=$(mktemp -d)
python3 a1_algebra.py > a1_algebra_output.txt 2>&1 &
python3 a4_lemma4_scales.py > a4_lemma4_scales_output.txt 2>&1 &
python3 a2_lemma1_1d.py 3 20.0 5,10,20,40,80,160,320,640 > a2_largeN_output.txt 2>&1 &
python3 a2_lemma1_1d.py 1 1.02,1.1 > "$parts/a2_a.txt" 2>&1 &
python3 a2_lemma1_1d.py 1 1.25,1.6 > "$parts/a2_b.txt" 2>&1 &
python3 a2_lemma1_1d.py 1 2.0,3.0 > "$parts/a2_c.txt" 2>&1 &
python3 a2_lemma1_1d.py 1 6.0,12.0,20.0 > "$parts/a2_d.txt" 2>&1 &
python3 a2_lemma1_1d.py 2,3 > "$parts/a2_e.txt" 2>&1 &
python3 a3_hodge_kernel_axial.py 0,1 > "$parts/a3_a.txt" 2>&1 &
python3 a3_hodge_kernel_axial.py 2,3 > "$parts/a3_b.txt" 2>&1 &
python3 a3_hodge_kernel_axial.py 4,5 > "$parts/a3_c.txt" 2>&1 &
python3 a3_hodge_kernel_axial.py 6,7 > "$parts/a3_d.txt" 2>&1 &
wait
cat "$parts"/a2_*.txt > a2_lemma1_1d_output.txt
cat "$parts"/a3_*.txt > a3_hodge_kernel_axial_output.txt
rm -r "$parts"
echo ALLDONE
