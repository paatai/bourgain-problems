#!/bin/bash
# Table 1, A = 70: entries whose deviation from s^2/4 is larger than 3/(2 sqrt s); smaller eps. One core.
cd "$(dirname "$0")"
( /tmp/t1_eps 2 5 1e-8 70 0.22 40 1
/tmp/t1_eps 0 1 1e-8 70 0.25 20 2
/tmp/t1_eps 1 3 1e-8 70 0.21 40 3
/tmp/t1_eps 1 2 1e-8 70 0.17 30 4
/tmp/t1_eps 1 2 1e-8 70 0.30 30 5
/tmp/t1_eps 2 5 1e-9 70 0.22 40 6
/tmp/t1_eps 1 3 1e-9 70 0.21 20 7
/tmp/t1_eps 0 1 1e-9 70 0.25 10 8
/tmp/t1_eps 1 2 1e-9 70 0.17 15 9
/tmp/t1_eps 1 2 1e-9 70 0.30 15 10
/tmp/t1_eps 2 5 1e-10 70 0.22 20 11
/tmp/t1_eps 1 3 1e-10 70 0.21 10 12
echo done ) > t1_eps.txt 2>&1
