export OMP_NUM_THREADS=1
for A in 3 5 8 12; do ./special 0 1 1.0393746e-5 $A 1000 60 0.1 1.5 1; done
for A in 3 5 8 12; do ./special 1 3 1.0393746e-5 $A 1000 60 0.1 1.5 2; done
for A in 5 8 12; do ./special 2 5 1.0393746e-6 $A 1000 40 0.1 1.5 3; done
