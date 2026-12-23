#!/bin/bash
# second part: 1/2 with the same s at larger and smaller eps (is the common shift at eps=3e-8 an effect of eps?); one core, about 7 minutes
cd "$(dirname "$0")"; O=r10_test_b.txt; : > $O
/tmp/r10_test 1 2 3e-7 12.96 0.30 0.40 60 8 7 >> $O
/tmp/r10_test 1 2 3e-9 12.96 0.30 0.40 8 8 8 >> $O
echo done >> $O
