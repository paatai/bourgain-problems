export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
taskset -c 0 python3 check_minima.py > out_check_minima.txt 2>&1
taskset -c 0 python3 small_coupling2.py > out_small_coupling2.txt 2>&1
taskset -c 0 python3 elliptic_trunc.py > out_elliptic_trunc.txt 2>&1
taskset -c 0 python3 bjerkloev_trunc.py > out_bjerkloev_trunc.txt 2>&1
echo finished > out_last_done.txt
