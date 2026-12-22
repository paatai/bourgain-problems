export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
taskset -c 0 python3 dip_shape.py > out_dip_shape.txt 2>&1
taskset -c 0 python3 scan2d.py > out_scan2d.txt 2>&1
taskset -c 0 python3 minimize_L.py 1500 > out_minimize_L.txt 2>&1
cd author
taskset -c 0 python3 explore_zeros.py -2,-1,-1,-1 4 3 > out_explore_minuscat.txt 2>&1
taskset -c 0 python3 test_dichotomy.py 60 > out_test_dichotomy.txt 2>&1
echo finished > ../out_rest_done.txt
