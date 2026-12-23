#!/bin/bash
# Theorem C, parts 1 to 3: mean of L/L_* over energy windows of several lengths
cd "$(dirname "$0")"
for al in golden sqrt2 e cbrt3 pi; do
  for l in 0.2 0.1 0.05 0.02; do
    n=$(python3 -c "print(int(20000/$l**2))")
    for w in 10 100 1000; do
      read a b <<<$(python3 -c "
w=$w*$l**2
print(1-w/2,1+w/2) if w<1.9 else print(0,0)")
      [ "$a" = "0" ] && continue
      ./own_grid $al $l $a $b 400 $n 2 $((w+7))
    done
    ./own_grid $al $l -0.6 -0.4 400 $n 2 5
  done
done
