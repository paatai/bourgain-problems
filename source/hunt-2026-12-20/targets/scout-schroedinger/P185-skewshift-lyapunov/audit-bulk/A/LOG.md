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
  `stats9.py`: summary of `place9b.py`. `place9c.py`: 90 more energies at eps = 1e-6.
- 18:26  Request of the coordinator: full report now, with a separate section "A direct proof of Lemma 3 and explicit constants" (mine, not checked by anybody else). Auditor B will be asked to check that section. His report is not read.
- 18:26-18:36  Section 7 worked out. First version: Lemma 3' (a) + Lemma 4 with constants: 10.5/A for A >= 70 (contains the announced A_0 = 160, 12/A). Second version: small heights tau ~ s^{-1/2}, growth averaged over y, convexity at 0, tau, 2 tau: error at most 63/A^2 for A >= 70.
  `explicit_iv.py`: all constants in interval arithmetic (53 inequalities, ALL OK). `explicit_mc.py`: the statements at random parameters and for random products of the model matrices T_K.
  Labels in these programs are older than the report: (7.2), (7.3), (7.6) there are (7.5), (7.6), (7.9)/(7.12) in the report.
- 18:34-18:39  `bigA.py`: exponent of the original operator at A = 70 and 110, eps = 1e-7, 1e-8 (21 cases, all inside the bounds of Theorem D'). The last column "1.2 s^4 q eps" is a wrong guess for the finite-eps correction; ignore it. nan = overflow in predict2.py for s > 75.
- 18:37-18:46  `bigA_dev.py`, `bigA_dev2.py`: the case 1/2, h = 0, varrho = .4 at eps = 1e-6 to 1e-9: the deviation from the prediction (+8.5, +.3, +.6, +.35, -.03(.11)) disappears with X = s^2 sqrt(q eps).
  `scaling.py`: over all 291 energies the deviation is governed by X (rms .03 for X < .03, .5 for X about .7, 9 for X about 3).
- 18:47-18:59  `bigA_tau.py`, `bigA_tau2.py`: Steps 1 and 3 of Section 7 for the original operator at complex phase, A = 70. (First run stopped: random y gave too large errors; now 16 equidistant y at fixed x.)
  q = 1: ell L(tau) minus the right side of Step 1 = -.057, +.222, -.090, +.007(.014), -.012(.007) at eps = 3e-7, 1e-7, 3e-8, 1e-8, 3e-9. So Step 1 is sharp; the finite-eps deviation is of order X.
- 18:40-18:50  Second complete reading of the object, all steps again by hand; nothing new. Second reading of my own Section 7 by hand; no error found (this is not an independent check).
  Abstract of Wang (Commun. Math. Res. 2026) read in `audit-edges/refs/wang_cmr.txt`; first two pages of Bourgain LNM 1745 and Krueger's preprint were read there too (18:16-18:17).
- 18:59-19:02  Report proofread; all 879 formulas compiled once with pdflatex in /tmp (no error). Object sha256 checked again: 799255cb..., unchanged. `out_predict2.txt` written again for Lemma 2. Hashes written (`SHA256SUMS.txt`). Final verdict sent. AUDIT-4-bulk-B.md and `audit-bulk/B/` were not opened.
