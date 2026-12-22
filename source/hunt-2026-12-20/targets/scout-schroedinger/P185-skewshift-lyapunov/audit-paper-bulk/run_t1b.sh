#!/bin/bash
# second part of run_t1.sh: more cells
cd "$(dirname "$0")"
( /tmp/t1_eps 0 1 1e-8 70 0.25 60 21
/tmp/t1_eps 1 2 1e-9 70 0.17 40 22
/tmp/t1_eps 2 5 1e-9 70 0.22 80 23
/tmp/t1_eps 1 2 1e-8 70 0.17 100 24
echo done ) >> t1_eps.txt 2>&1
