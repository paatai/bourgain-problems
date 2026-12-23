#!/bin/bash
# Record of all runs of nls_ifrk4.c that are used in AUDIT.md (one after the other, pinned to one core).
# (They were started from several scripts on 22 December 2026; this file collects them.)
set -e
gcc -O3 -o nls_ifrk4 nls_ifrk4.c -lm
gcc -O3 -DG=512 -DLG=9 -o nls_ifrk4_512 nls_ifrk4.c -lm
gcc -O3 -DG=1024 -DLG=10 -o nls_ifrk4_1024 nls_ifrk4.c -lm
C="taskset -c 7"
mkdir -p runs

# One resonance, xi = 4: modes 0, 4K, -3K with rho, 12K with eta, target 13K
export NMODE=13
# A: K = 1, lambda = mu = 1, rho = 0.05, eta = rho^2;  A2: half the time step
$C ./nls_ifrk4 1 1 1 44000 0.004 44 40  0 .05 0 4 .05 0 -3 .05 0 12 .0025 0 > runs/A_K1_rho05.out
$C ./nls_ifrk4 1 1 1 44000 0.002 44 40  0 .05 0 4 .05 0 -3 .05 0 12 .0025 0 > runs/A2_K1_rho05_halfdt.out
# D: lambda = -1
$C ./nls_ifrk4 -1 1 1 44000 0.004 44 40  0 .05 0 4 .05 0 -3 .05 0 12 .0025 0 > runs/D_lamminus.out
# E: control, unequal low amplitudes;  E0: control, mu = 0 (integrable cubic equation)
$C ./nls_ifrk4 1 1 1 44000 0.004 44 40  0 .06 0 4 .05 0 -3 .05 0 12 .0025 0 > runs/E_control_unequal.out
$C ./nls_ifrk4 1 0 1 44000 0.004 44 40  0 .05 0 4 .05 0 -3 .05 0 12 .0025 0 > runs/E0_control_cubic.out
# C: K = 2
$C ./nls_ifrk4 1 1 2 44000 0.001 44 40  0 .05 0 4 .05 0 -3 .05 0 12 .0025 0 > runs/C_K2_rho05.out
# P: arbitrary phases of the four data
$C ./nls_ifrk4 1 1 1 44000 0.004 44 40  0 .03 .04 4 -.05 0 -3 .0 .05 12 .0015 -.002 > runs/P_phases.out
# H8, H4: eta = 8 rho^2 and 4 rho^2 (the extreme cases of the condition eta <= 8 rho^2);  H8 also with rho = 0.03
$C ./nls_ifrk4 1 1 1 44000 0.004 88 40  0 .05 0 4 .05 0 -3 .05 0 12 .02 0 > runs/H8_rho05_eta8.out
$C ./nls_ifrk4 1 1 1 44000 0.004 88 40  0 .05 0 4 .05 0 -3 .05 0 12 .01 0 > runs/H4_rho05_eta4.out
$C ./nls_ifrk4 1 1 1 100000 0.004 50 40  0 .03 0 4 .03 0 -3 .03 0 12 .0072 0 > runs/H8_rho03_eta8.out

# G: odd data at an admissible point (zeta,xi) = (1/2,9/2), K = 4: modes 2, 20, -12, 65 -> 69
NMODE=69,-69 $C ./nls_ifrk4_1024 1 1 1 6600 0.0005 33 150  2 .08 0 -2 -.08 0 20 .08 0 -20 -.08 0 -12 .08 0 12 -.08 0 65 .0064 0 -65 -.0064 0 > runs/G_odd.out

# X: the configuration xi = 3 of Section 9 of the paper, eta = rho^2/2, the four columns of its table
export NMODE=7
$C ./nls_ifrk4 1 1 1 40000 0.004 8 40  0 .05 0 3 .05 0 -2 .05 0 6 .00125 0 > runs/X_xi3.out
$C ./nls_ifrk4 -1 1 1 20000 0.004 4 40  0 .05 0 3 .05 0 -2 .05 0 6 .00125 0 > runs/X_xi3_lamminus.out
$C ./nls_ifrk4 0 1 1 20000 0.004 4 40  0 .05 0 3 .05 0 -2 .05 0 6 .00125 0 > runs/X_xi3_lam0.out
$C ./nls_ifrk4 1 0 1 20000 0.004 4 40  0 .05 0 3 .05 0 -2 .05 0 6 .00125 0 > runs/X_xi3_cubic.out

# T: the four modes 0,1,3 (equal amplitudes) -> 4 of Grebert-Thomann, nothing in the mode 4 (remark on Theorem 1(iii))
export NMODE=4
$C ./nls_ifrk4 0 1 1 16000 0.004 16 40  0 .05 0 1 .05 0 3 .05 0 > runs/T_fourmode_lam0.out
$C ./nls_ifrk4 1 1 1 16000 0.004 160 40  0 .05 0 1 .05 0 3 .05 0 > runs/T_fourmode_lam1.out

# Chains of two resonances (Theorem 4), lambda = mu = 1, rho = 0.1, eta = rho^2/2
# xi_1 = xi_2 = 3, times 36: low modes 0,18,-12,21,-14, high modes 36 -> 42 -> 49; leading order eta sin^2(3 sqrt(2) rho^4 t)
NMODE=42,49 $C ./nls_ifrk4_512 1 1 1 3700 0.0005 37 85  0 .1 0 18 .1 0 -12 .1 0 21 .1 0 -14 .1 0 36 .005 0 > runs/Chain_36_42_49.out
# xi_1 = 3, xi_2 = 4, times 72 (Section 9 of the paper): low modes 0,36,-24,28,-21, high modes 72 -> 84 -> 91
NMODE=84,91 $C ./nls_ifrk4_1024 1 1 1 3600 0.0004 36 140  0 .1 0 36 .1 0 -24 .1 0 28 .1 0 -21 .1 0 72 .005 0 > runs/Chain_72_84_91.out
