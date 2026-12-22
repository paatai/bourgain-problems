#!/bin/bash
# third set: cubic equation alone (mu=0) with half the step size: is the small drift of |u_21| numerical?
cd "$(dirname "$0")"
while [ ! -f runs/DONE2 ]; do sleep 2; done
taskset -c 5 ./nls_if 3 -2 0 31 256 0.001 7000 100 1 0 0.2 0 5 0.19907385 0 -4 0.2 0 20 1e-4 0 -- 0 5 -4 20 21 > runs/M0_half_0.19907385.out
echo done > runs/DONE3
