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
- 16:43 Message from the coordinator (blind reconstruction of Theorem 1 complete; two ideas how to avoid (C3)). 16:46 Notes checked again: they already contained a proof of (C3) for most points of a box (now Lemma 10 of `GROWTH-2.md`). So the entry "16:15 to 16:33" above is wrong where it calls (C3) an open step. 16:46 `scripts/growth2_lemmaA.py`: 5J (with signs 10J) configurations with F a square identically, all inside the chain.
- 16:50 Correction sent to the coordinator. 16:58 New text of `GROWTH-2.md`, now without hypothesis: T <= C A^(648 sigma/(sigma-3)) delta^(-4). 16:59 to 17:01 `scripts/growth2_checks.py`: 46 checks, all correct. The first version of the test of Lemma 10 said nothing (the bound was larger than the number of all integers tested); replaced by a test of the inequality in its proof. `scripts/growth2_box.*` (triangular box of the first draft) moved to `scripts/obsolete/`.
- 17:01 to 17:08 Complete reread of `GROWTH-2.md` as a referee, line by line, together with the frozen text of `GROWTH.md`. No error in the proofs. Changed: the continuation argument in 2.1 (more precise), section 5 (Guardia-Kaloshin with Erratum, Guardia-Haus-Procesi, Berti-Planchon-Tzvetkov-Visciglia now read at the cited place), description of the tests.
- 17:09 `GROWTH-2.md` frozen (copy in `frozen/GROWTH-2-frozen-1709.md`) and reported.
- 17:09 to 17:12 `GROWTH.md`: section 5 rewritten after the two audits and the literature check, list of changes in section 8. Quotations from Haus-Procesi (2015, 2017) and Guardia-Haus-Procesi (2016) compared with the arXiv versions (`refs/`). The frozen copy is unchanged.
- 17:12 to 17:18 Cubic-quintic equation, phi'(0) != 0, small data in H^sigma: no way with this method. Reasons (heuristic): the frequencies of the cubic term force I_alpha + I_beta = 2 I_g on every link; after that a link can move only a mass m <= C kappa/|phi'(0)|, kappa = I_g (I_alpha I_beta)^(1/2) the coupling; M_r^2 - M_{r-1}^2 >= 2 M_{r-1} forces two of the low modes to frequencies >= c M^(1/2). So the moved part has m M^(2 sigma) <= C delta^4/|phi'(0)|, which is much smaller than delta^2.
- 17:18 Plan for phi'(0) = 0, first non-zero derivative of order q >= 3: resonant system as an average over a torus; `GROWTH-3.md`.
- 17:18 to 17:33 `GROWTH-3.md`: statement for all phi with phi'(0) = 0, phi not constant, sigma > 3; proof; exact checks `scripts/growth3_*`.
- 17:33 to 17:39 The p151 paper of the typesetter read (not edited). `GROWTH.md` changed at 17:34. Part C of the checks: the first run deviated because the time step was too coarse (17:37 to 17:39); a second run was started.
- 17:39 Message from the coordinator: freeze `GROWTH-3.md`, then a second short note on P191 as author. 17:46 frozen copy `frozen/GROWTH-3-frozen-1746.md` (sha256 818d700c...). 17:47 reported; the last test run was stopped at 17:47.
- 17:48 to 17:51 `AUDIT.md`, `BLIND-B.md` and the sources for the credits of the note read.
- 17:51 to 17:58 First draft of the note `p191-stability-small-data-affine-nonlinearity.tex` in `/tmp/p191b` (14 pages). 18:05 to 18:13 Shortened; section 6 in a new order (one list of contributions, low modes by a phase factor); 13 pages.
- 18:13 Message from the coordinator: also correct the sentence "a condition like phi''(0) != 0 is necessary" in the first P191 paper. 18:14 to 18:15 Final file of the first paper with both changes: `paper-p191/` (24 pages). The file in `papers/` was not changed.
- 18:15 All pages of the note read as images and compared with the audited proof. No error found.
- 18:15 Message from the coordinator: `AUDIT-GROWTH-3.md` (valid with minor fixes); enter the six fixes. 18:16 to 18:22 Three new sources read at the cited places (`refs/`); fixes entered in `GROWTH-3.md` (list in its section 7) and `GROWTH.md` (section 5, list at the end). Sections 1 to 4 of `GROWTH-3.md` are identical to the frozen copy.
- 18:21 Message from the coordinator: three points of the blind reconstruction (sign of phi'(0), weights with s < 1, tuning and jumps). 18:22 to 18:24 Maspero's source, `BLIND-B.md` and the note read again at these points. The note covered all three; three sentences made more explicit (sections 1.3, 6).
- 18:24 to 18:26 Note shortened again to 13 pages, compiled without warnings, copied to `papers/`.
- 18:27 to 18:29 `SHEET-TEXT-NOTE.md`: old and new texts for the sheet P191 and the status files, compiled in copies of the sheet. No sheet was changed.
- 18:31 to 18:32 `NOTE-COMPARISON.md` for the auditor who compares the note with the audited text; last check of the final file of the first paper. About 18:33 everything reported.
- 18:41 Message from the coordinator: enter the fixes of `AUDIT-GROWTH-2-TIME.md` in `GROWTH-2.md`; glance at the two blind reconstructions of the growth theorems; final version of the note after the comparison.
- 18:41 to 18:46 Statements in `BLIND-GROWTH-3.md` and `BLIND-GROWTH-TIME.md` compared with mine: the same hypotheses on phi and the same quantifiers. The only difference is the exponent of the time bound, (280 sigma - 6)/(sigma - 3) instead of 648 sigma/(sigma - 3). The proofs were not checked. Sources for the fixes read at the cited places (list in section 6 of `GROWTH-2.md`; arXiv versions in `audit-growth-2-time/refs/`).
- 18:47 to 18:49 `GROWTH-2.md`: all nine fixes entered (Theorem 3 is kept, so that the audited text stays the same; it is not needed any more). Changed: head, remarks in section 0, sections 5 and 6, new section 8. Sections 1 to 4 are identical to the frozen copy (compared by hash). Size of the time recomputed: `scripts/growth2_size.py`.
- 18:49 Status remarks in `GROWTH.md` (section 5) and `GROWTH-3.md` (head) brought up to date. No statement and no proof changed.
- 18:50 `SHEET-TEXT-NOTE.md`: number 7 adapted to the sentence that is on the sheet since 18:42; all texts tested in a copy of the new sheet.
- 18:51 to 18:55 The proofs of the growth paper (`paper/p151-version-B-draft-2.tex`, sections 2 to 6) read line by line as the author of `GROWTH-2.md` and `GROWTH-3.md`. No error found; not edited.
- 18:56 to 18:59 The second P191 note (4e99426c...) read once more line by line. No error found, no change. The file for the case of a positive comparison is prepared in `/tmp/p191c` (13 pages, no warnings).
- 19:00 First P191 paper: the sentence "The same agent read the changed places" in Provenance is not exact for the two latest changes, because another agent reads them. Variant with one more sentence: `paper-p191/variant-provenance/` (24 pages). The coordinator decides.
- 19:13 Result of the comparison by bc-0cac4965 (`AUDIT.md`, section 8): the note is valid with minor fixes (l. 87, l. 492), no error in the proof; the variant of the first paper is released. 19:24 The coordinator installed both papers in `papers/` (note: tex 38627069..., pdf bff64d06...; first paper: tex f48dee75..., pdf 6f95416e...) and entered Theorem 5 on the sheet.
- 19:44 to 19:47 Installed files checked: the note is byte for byte the corrected file of the auditor; my compilation gives 13 pages, no warnings and the same text; pages 2 and 13 (the changed places) looked at as images; all eleven texts of `SHEET-TEXT-NOTE.md` are on the sheet. The two changed sentences are right.
- 19:48 `CONSTRUCTOR.md`: the fixes of `AUDIT.md`, section 6, entered (text around the theorems; list in its section 11). Sections 1 to 7 are identical to the frozen copy (compared by hash). 19:49 The new sentence on the example in section 10 checked exactly: only (R0) is violated there.
- 19:46 to 19:55 `SYMMETRIC.md` (odd and even data, never audited) read again line by line: no error found. 19:51 to 19:54 New simulation of the full equation with odd and with even data, q = 3 (`scripts/nls_sym.c`, `scripts/sim_sym.out`): agrees with the prediction. Status and claim of novelty adapted; sections 0 to 4 unchanged.
- 19:55 `SHEET-TEXT-NOTE.md` (status; new part (e), only for the case that `SYMMETRIC.md` passes an audit) and `NOTE-COMPARISON.md` (status) brought up to date. 19:57 Final report.
