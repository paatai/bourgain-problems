#!/bin/bash
cd "$(dirname "$0")"
( echo "convergence: fixed T, eps -> 0 (error C_{1,T} sqrt(eps)), then T larger (error C_1/T)"; for T in 10 20 40; do for e in 1e-7 1e-8 1e-9 1e-10; do timeout 1000 /tmp/s3_cell 2 5 $e 4 2 0.25 0.3 $T 2 5; done; done; echo done ) > s3_cell2.txt 2>&1
