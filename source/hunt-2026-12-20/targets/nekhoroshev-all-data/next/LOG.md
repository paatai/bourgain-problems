# LOG: continuation of P191 (phi''(0) = 0, phi not affine)

All times UTC, 22 December 2026. One CPU core, no git, no posting.

- 14:35 Message from the coordinator: P191 is finished; an optional continuation may be tried in this folder until 18:30.
- 14:40-14:48 First plan (naive normal form, exact tuning of the frequency combinations). Exact check of the cubic normal form:
  scripts/check_cubic_nf.py. Told the coordinator that there is a plan.
- 14:53-15:05 Maspero's paper (refs/1707.01668, arXiv source; published text compared) read again: Theorems 1.1, 1.2, Corollary 1.3, sections 2, 3.
  Change of the plan: work in the Birkhoff coordinates of the cubic equation. Then no resonant couplings of the cubic term exist, and the
  third conserved quantity is not needed.
- 15:05-15:10 Literature: four searches, no statement of (B2) for q >= 3 or of the equivalence.
- 15:10-15:13 First complete version of CONSTRUCTOR.md.
- 15:13 scripts/check_relations.py (exact): (R0), (R1), (R2) at random points, no violation; one exceptional point with two equal low modes.
- 15:13-15:16 scripts/nls_q.c, q = 3: without cubic term (rho = 0.3, 0.2, 0.15) and with cubic term (scan of the tuning parameter).
  Agreement with the prediction of section 6: sim_q3.out, sim_q3_prediction.out.
- 15:16-15:20 First complete reread as a referee. Corrected: hypothesis of Lemma 3 (F only has to be analytic near the point), r_3 <= r_phi/2,
  continuation argument in section 4 for general data, coefficients of Q depend on k, credit for the weights in part (A).
  Added: existence and smallness in l^1 in (B2); (B3), the exact order eps^(-2q) for phi'(0) = 0; the function T_phi in the Corollary.
- 15:20-15:22 Three more searches: nothing new on the statement.
- 15:23-15:27 Second complete reread. Added the remark on the missing factor 2 pi in Maspero's Theorem 1.1(iv) (with a proof that does not use
  the formula), and the remark on general weights for phi'(0) = 0.
- 15:28 Two citations corrected by comparison with the bibliography of the P191 paper (Haus-Thomann: journal; Haus-Procesi: volume).
  CONSTRUCTOR.md frozen and reported.

## 22 December 2026, continued (times UTC)
- 15:28 `CONSTRUCTOR.md` (sha256 1ccd5ebe...) frozen and reported. Plan for odd and even data (q >= 3 and q = 2) announced for `SYMMETRIC.md`.
- 15:30 Symmetric case worked out on paper (Birkhoff map that commutes with n -> -n by a square root of a rotation; arithmetic lemma with a shift).
- 15:34 to 15:38 New idea: growth of Sobolev norms for the quintic equation by a small packet that moves along a chain of high modes on a fixed background of low modes. Four literature searches: no result for the circle found.
- 15:38 Tests (exact closure, reduced system) with one common sink g: works, but only sigma > 4.
- 15:43 The same with own sinks g_r: sigma > 3.
- 15:49 First complete text `GROWTH.md`. New: even and odd data by Lambda u (-Lambda) (signs in Lemmas 3 and 4).
- 15:52 to 15:54 Five more literature searches. Nothing for a semilinear NLS on the circle; Haus and Procesi (2015) mention the one-dimensional case as a hope; Maspero and Murgante (2025) treat a quasilinear equation.
- 15:55 Formula (2.3) checked by brute force; Proposition 6 checked numerically in its own range; all constants checked with exact fractions.
- 15:57 Reread as a referee. Changes: shorter case 1 in Lemma 3, reason why f-f', f+f' are not zero, weights in the local theory, citations.
- 15:57 `GROWTH.md` reported (sha256 36dbf29a...). 15:59 to 16:03 `SYMMETRIC.md` written; `scripts/check_relations_sym.py`: 81 points, no violation.
- 16:10 Message from the coordinator: priority for a polynomial bound of the time in `GROWTH.md` (plan with integer chains, condition (C3), no Gronwall).
- 16:15 to 16:33 Analysis of the plan. Integer chains work (Schwartz-Zippel). Condition (C3) (no pair creation n+n'+x = y1+y2+y3 with n,n' outside) is the open arithmetic step. Exact test `scripts/growth2_c3test.py`: no configuration fails identically, sporadic failures, rarer for larger D. Reported to the coordinator.
