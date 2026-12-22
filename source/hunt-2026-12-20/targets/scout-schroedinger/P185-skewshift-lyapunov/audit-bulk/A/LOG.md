# Log of auditor A (P185, Theorem D and Corollary E)

- 17:45  Request received. Protocol, object (sha256 799255cb...), sheet read. Copy in object_frozen.md.
- 17:46-17:55  First complete reading; every formula derived again by hand. Own verdict written (own-verdict-before-comparison.md) before opening `bulk/` or another audit.
- 17:52-17:58  `sec2_identities.py`: 182 cases, identities (2.1)-(2.6) and the paired part of Step 3 to 1.6e-58. `lemma1*.py`: exact cell matrices against the three-factor formula.
  First test (Euler error of the windows not separated): C/T + C_T sqrt(eps) in most cases, slower for 1/3 and 2/5. Second test (`lemma1_discrete.py`, `lemma1_corrected.py`): windows as discrete products with the resonant
  terms only and the known second order phase T sqrt(eps) removed: the rest decreases like 1/T in all cases, down to 0.7-0.9 percent for 2/5 and 3/7 at eps = 1e-10. Lemma 1 confirmed, open point closed.
- 17:58-18:08  Place (9), own program `lyap8.c` (16 random orbits, exact phases mod 2^-64). `place9b.py`: q = 1,2,3, 180 energies, A = 6, 8, 12, eps = 1e-4, 1e-5, compared with 1 and with an own sharper prediction
  ell L = s^2/4 - Re sum_k (kappa_1 e^{-i pi/2})^k J_2k(2ks)/k, whose phase uses (2.3), (2.6), chi_2+chi_3 (Lemma 1) and the phase of b_T (Lemma 2). Agreement within the error bars where s sqrt(q eps) is small.
  `predict2.py`: |a| e^{-s^2/8} = 1.000000 +- 1e-5 (s = 3, 5, 8). `place9_limit.py`: ratio -> 1 as eps -> 0 also in the worst cases (s = 38, ratio 0.55 at 1e-4). `place9_excluded.py`: at excluded energies the ratio is NOT near 1
  (about 2.1/s at varrho = 1/2, for example E = 0 and q odd; 5 to 7 at varrho = 0), width of the bad zone some multiples of sqrt(q eps).
- 18:08-18:12  `lemma3.py`: own formula |f_1|^2 = |kappa_1|e^{-2tau}(2 cosh D + 2 cos th) (error 5e-15); best line in [1/4,1/2]: min |f_1| >= 0.16 for s = 2..10, >= 0.85 for s >= 20 (40 phases each). So Lemma 3 holds with a constant instead of e^{-Cs log s}.
  `lemma4.py`, `lemma4b.py`, `lemma4_small_eps.py`: exact cell matrices at complex height. |f_1| from the exact matrix = predicted |f_1| with ONE constant kappa_1 for all residues K mod q (q = 3, 5; ratio 0.95-1.1 at 1e-7, no fit): direct test of (2.6).
  Cone condition (4.3) with the thresholds of the proof holds for eps <= 1e-8 in all cases; at 1e-6, 1e-7 the growth constant fails for 1/3, 2/5 (error of Lemma 1 not yet small), as expected.
- 18:12-18:15  `convexity.py`: ell L(tau) for tau in [0,1], own prediction s^2/4 + mean log|f_1| + 2 tau + log|kappa_1| fits within 0.07 / 0.14 / 0.07 with no fitted constant (q = 1, 2, 3). Slopes 3,4,5,6 as predicted; (5.1) fine.
  Author's programs copied to `rerun/`: `ltau` (A=4, 6) and `cell.py` identical output; `special` (q=1, A=5) identical. Numbers of Section 7 agree with the outputs (cell.out uses eps = 2e-4 for q = 1, text says up to 1e-4; largest spread 9.5 percent).
- 18:15  Literature begins.
- 18:15-18:18  Literature: Han-Schlag arXiv:2309.03423 Theorem 1.7 read in the source (exponent averaged over the phase only, y Diophantine and fixed, potential 2 lambda cos 2 pi(x+ny+n(n-1)p/q), so alpha = 2p/q); its remark names Bourgain's suggestion about small lambda.
  Krueger preprint 2010, Theorem 1.1 and Section 3 read (alpha_0 of order lambda^4, with his Remark 2.6 lambda^2/log^2). Krueger DCDS 2011 read (energies around 2cos(pi l/p): these are excluded energies of Theorem D, in gaps).
  Krueger arXiv:0905.1791 Theorem 2.6 and 2.8 read. OpenAlex abstracts: Griniasty-Fishman 1988 and Thouless 1988 predict the perturbative value for cos(pi alpha n^nu); both are missing in Section 8. arXiv search (skew-shift, small coupling): nothing newer that overlaps.
- 18:19-18:21  `lemma3_direct.py`: direct replacement of Lemma 3 (rule for tau, |f_1| >= 0.84 for s' >= 33 in 10500 random cases). `e0.py`: at E = 0, q odd, L/L_* depends on A only (0.66, 0.51, 0.27, 0.15 for A = 4, 8, 16, 32), so it does not tend to 0 in the regime of Theorem D;
  for q = 2 (varrho = 0) the ratio is 5 to 9 and grows when eps decreases. alpha = 1/Q exactly, fixed x: agrees with the prediction.
- 18:21  arXiv listing June 2024 to December 2026 (`refs/arx2.py`, `refs/arx_abstracts.txt`): nothing that overlaps with Theorem D.
- 18:22  FIRST VERDICT sent to the coordinator: VALID, three text fixes. (That message says "156 energies"; the right number is 180. Times in this log are system clock; the coordinator's clock is about 10 minutes ahead.)
- 18:22-18:30  Text of Griniasty-Fishman, PRL 60 (1988) 1334-1337 read (refs/griniasty_fishman_1988_academia_text.txt, machine text): eq. (4), (10): gamma = lambda^2/(8 sin^2 theta) times the mean square of the two exponential sums, = lambda^2/(16 sin^2 theta) for nu > 1; only second order perturbation theory plus numerics, no theorem.
  `stats9.py`: summary of `place9b.py`. `place9c.py`: 90 more energies at eps = 1e-6. `bigA.py`: A = 40, 80, 160.
