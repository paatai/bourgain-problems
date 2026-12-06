#!/bin/bash
# AUDITOR1: build rep5 / alpha2_54 and run local54.py and reps52.py. Outputs: local54.out, reps52.out
set -e
cd "$(dirname "$0")"
gcc -O3 -march=native -fopenmp -Wall rep5.c -o /tmp/rep5_aud1 -lm
gcc -O3 -march=native -Wall alpha2_54.c -o /tmp/alpha2_54_aud1
python3 local54.py > local54.out
python3 reps52.py > reps52.out
