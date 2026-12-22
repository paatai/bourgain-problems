# Ancillary files for "Spectral gaps of the skew-shift Schrödinger operator at small coupling"

* `verify_lemma1.py`, `verify_lemma1_out.txt`: the computer-assisted part of the proof (Proposition 3). For all real phi the operator -d^2/ds^2 + (9/2) cos(s^2+phi) on L^2(R) has exactly two eigenvalues below -0.077 and no spectrum in [-0.077, -0.073]. Rigorous ball arithmetic.
  How to run: `pip install python-flint==0.9.0`, then `python3 verify_lemma1.py` (about 16 minutes on one core). The last line of the output must start with `VERIFIED`. A part of the circle can be checked with `python3 verify_lemma1.py 3.5 3.6`.
* `lemma1_bracket.c`, `lemma1_bracket_strong_out.txt`: the second proof of Proposition 3, made by the audit (comparison with step functions, Pruefer angles, directed rounding), for the larger interval [-0.0790, -0.0716]. It is not used in the paper.
  How to run: `gcc -O2 -frounding-math -ffp-contract=off -o lemma1_bracket lemma1_bracket.c -lm`, then `./lemma1_bracket -79000 -71600 14 9 15 22` (x86-64, GCC, about 2 minutes on one core). The last line must start with `CERTIFIED`. The interval of Proposition 3 itself: `./lemma1_bracket -77000 -73000 12 8 13 20` (15 seconds).
* `lattice_table.py`, `lattice_table_out.txt`: floating point illustration for Section 8 (Table 1). It is not a part of the proof.
  How to run: `python3 lattice_table.py` (needs numpy and scipy, about 3 minutes).
* `lattice_ids.c`, `lattice_ids_out.txt`, `lattice_ids_largeq_out.txt`, `lattice_bigq_out.txt`: the second numerical test of Section 8, made by the audit (numbers of eigenvalues on long boxes). Floating point, not a part of the proof.
  How to run: `gcc -O2 -o lattice_ids lattice_ids.c -lm`, then for example `./lattice_ids 1 3 0.000618 1e8 0.1 0.2 -0.085 -0.079 -0.075 -0.07`; the arguments are p, q, eta, the number of sites, x, y and the values of t.

Versions used: Python 3.12.3, python-flint 0.9.0 (FLINT 3.6.0), GCC 13.3.0.
