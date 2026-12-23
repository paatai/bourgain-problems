#!/bin/bash
# all calls of norm_growth.py; output: norm_growth.out
P="taskset -c 7 python3 norm_growth.py"
# runs with xi = 4 (modes in units of K, so K = 1 here)
D="0:.05,4:.05,-3:.05,12:.0025"
for r in A_K1_rho05 A2_K1_rho05_halfdt D_lamminus C_K2_rho05 P_phases E0_control_cubic; do $P runs/$r.out "$D" 1 13 1.5 2 3; done
$P runs/E_control_unequal.out "0:.06,4:.05,-3:.05,12:.0025" 1 13 1.5 2 3
# odd data (K = 4)
$P runs/G_odd.out "2:.08,-2:.08,20:.08,-20:.08,12:.08,-12:.08,65:.0064,-65:.0064" 4 69 1.25 1.5
# chains; K = 6 and K = 12 are the spacings N - m of the first link, so the value 2 means e^{6a} = 2 and e^{12a} = 2
$P runs/Chain_36_42_49.out "0:.1,18:.1,-12:.1,21:.1,-14:.1,36:.005" 6 49 2
$P runs/Chain_72_84_91.out "0:.1,36:.1,-24:.1,28:.1,-21:.1,72:.005" 12 91 2
