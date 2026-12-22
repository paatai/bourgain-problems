export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
taskset -c 0 python3 enum_small.py 2 1 1 1 4 3 > out_enum_cat.txt 2>&1
taskset -c 0 python3 enum_small.py -2 -1 -1 -1 4 3 > out_enum_minuscat.txt 2>&1
cd author
(time taskset -c 0 python3 explore_zeros.py 2,1,1,1 4 3) > out_explore_cat.txt 2>&1
(time taskset -c 0 python3 explore_zeros.py -2,-1,-1,-1 4 3) > out_explore_minuscat.txt 2>&1
(time taskset -c 0 python3 test_dichotomy.py 60) > out_test_dichotomy.txt 2>&1
cd ..
echo finished > out_section10_done.txt
