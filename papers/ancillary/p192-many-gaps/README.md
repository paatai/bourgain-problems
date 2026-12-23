# Ancillary files for "Many spectral gaps of the skew-shift Schrödinger operator at small coupling"

* `verify_free_arc.py`, `verify_free_arc_mu2.txt`, `verify_free_arc_mu3.txt`, `verify_free_arc_mu4.txt`, `verify_free_arc_mu9_2.txt`: the computer-assisted part of the proof (Proposition 5). For mu = 2, 3, 4, 9/2 and all real phi the angles at s = S of the even and of the odd solution of y'' = mu cos(s^2+phi) y stay away from an arc of R/(pi Z) whose half-length is larger than the error bound E_S. Rigorous ball arithmetic.
  How to run: `pip install python-flint==0.9.0`, then `python3 verify_free_arc.py 2` (76 seconds on one core), and in the same way with `3` (67 seconds), `4` (65 seconds) and `9/2` (22 minutes). The last line of the output must start with `VERIFIED`. A part of the circle can be checked with `python3 verify_free_arc.py 2 3.5 3.6`. Only the case 2 is used for Corollary 2.

The other files are floating point computations. They are not a part of the proof.

* `ode_check.py`, `ode_check_out.txt`: the same angles for 210 phases with another integrator, and their distance to the centre of the arc (`python3 ode_check.py`, needs numpy and scipy, 20 seconds).
* `free_arcs.py`, `free_arcs_out.txt`: the table of the largest free arcs in Section 7 (`python3 free_arcs.py`, needs numpy, 12 seconds).
* `model_eigenvalues.py`, `model_eigenvalues_out.txt`: the first eigenvalues of the operators h_{mu,phi} for mu = 4 and 96 phases, Section 7 and Figure 1 (`python3 model_eigenvalues.py 4 96 0.0008`, needs numpy, 4 minutes).
* `lattice_second_gap.c`, `lattice_second_gap_out.txt`: numbers of eigenvalues of the lattice operator on 60 million sites, last table of Section 7. How to run: `gcc -O2 -o lattice_second_gap lattice_second_gap.c -lm`, then `./lattice_second_gap 4 1000000 60 0.7071067811865 0.2 -0.042 -0.0375 -0.034 -0.01 -0.0012 -0.00036 -0.00032 -0.00029` (3 seconds).

Versions used: Python 3.12.3, python-flint 0.9.0 (FLINT 3.6.0), numpy, scipy, GCC 13.3.0.
