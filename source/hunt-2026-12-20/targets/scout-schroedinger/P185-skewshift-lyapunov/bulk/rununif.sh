export OMP_NUM_THREADS=1
eta() { python3 -c "print($1/($2*$2))"; }
for A in 8 12; do
for pq in "8 13" "21 34" "55 89" "144 233" "1 34" "1 89"; do set -- $pq; ./special $1 $2 $(eta 0.01 $2) $A 1000 30 0.1 1.5 7; done
done
for e in 0.04 0.0025; do for pq in "21 34" "55 89"; do set -- $pq; ./special $1 $2 $(eta $e $2) 8 1000 30 0.1 1.5 7; done; done
echo done
