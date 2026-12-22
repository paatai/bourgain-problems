#!/bin/bash
# direct test of the next term in Remark 10; one core, about 16 minutes in all
cd "$(dirname "$0")"; O=r10_test.txt; : > $O
/tmp/r10_test 0 1 1e-7 12.96 0.25 0.25 100 8 1 >> $O
/tmp/r10_test 0 1 1e-7 20.81 0.25 0.25 100 8 3 >> $O
/tmp/r10_test 1 2 3e-8 12.96 0.30 0.40 60 8 5 >> $O
/tmp/r10_test 0 1 1e-7 12.17 0.25 0.25 60 8 2 >> $O
echo done >> $O
