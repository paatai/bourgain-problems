# LOG (scout-schroedinger)

- 2026-12-22, 06:35-07:50 UTC: read the instructions, ATTACK_PROTOCOL.md, EXTENSION.md, all pool sheets and the
  pool entries of lit/X2.md, L01, L02, L03, L04, L13. Ideas for each problem. Numerics for P192
  (scripts in `P192-skewshift-interval/`): no common gap found.
- 07:50 UTC: arXiv sources 1811.09692, 1807.00233, 1012.5217, 1307.6867, 1101.2148, 1308.4905, 1305.0176 fetched to `refs/`.
- 07:52 UTC: read the introduction and Section 2 of 1811.09692 (Bourgain-Kachkovskiy). Their Remark 2.4(5) notes the
  bounded solution (-1)^{n_1} delta at U = 0, E = 0 and says that "some stronger versions of localization can break
  down at zero energy". Numerical sanity check `P412-fiks/dyn_check.py`: conserved quantity exact, second moment grows for u = 1,
  phase difference 1/2; no growth for u = 0 or phase difference 0.37.
- 07:55 UTC: TRIAGE.md written.
- 08:05 UTC: literature search for P412/P413 (web): no public version of [BJK]; eta pairing with spin disorder in Yu-Luo-Clark (PRB 2018). Read Jitomirskaya-Krueger (arXiv:1208.2674).
  `P412-fiks/CONSTRUCTOR.md` written (Theorems 1, 2, Corollaries 3, 4), reread, reported to the coordinator.
- 08:20 UTC: read the complete proof of Avila-Fayad-Krikorian (arXiv:1001.2878, Sections 3-5). Their threshold does not depend on the frequency, so the theorem can be applied to the m-step iterate (frequency m omega).
- 08:23 UTC: R2 written (P412-fiks/CONSTRUCTOR-2-ac.md): absolutely continuous spectrum near E = u for |u| > 4 + 4 lambda and an open set of phase differences around 1/2. Lemmas 1-3 checked numerically (cocycle_check.py).
  Corrections made while rereading the first draft: (i) Section 10 (ballistic lower bound) rewritten, the first version compared quantities of different homogeneity; (ii) a remark claimed that the leading-order criterion
  lambda|u||sin pi s| = 1 agrees with the numbers at u = 12: it does not (the bands survive up to about 1.4); it becomes accurate only for large u (band_measure_u.py); (iii) the band sums are lower bounds, not total lengths.
- 08:24-08:37 UTC: P185. Read Avila, Acta 2015 (Theorems 5, 6), Han-Lemm-Schlag, Damanik-Fillman-Zhang Cor. 1.4, Kielstra-Lemm.
  The literature search produced an apparent contradiction: Krueger, arXiv:1206.1362, claims a lower bound that is uniform in omega for a potential with my symmetry. Resolved: that proof replaces the non-selfadjoint matrix -L* - M by its
  real part (its (2.4) has complex diagonal entries), and the statement is false for r = 2, g <= 1, small omega (rigorous argument, plus multiprecision numbers at the golden mean).
  My own double precision test did not decay at omega = p/q. Cause: rounding errors near y = 1/2 (one sample); 16000-bit arithmetic gives decay. Recorded in the file.
- 08:38 UTC: R3 written and reported (P185-skewshift-lyapunov/CONSTRUCTOR.md). The sheet of P185 cites 1206.1362 as evidence: told the coordinator.
- 08:45 UTC. P311 dropped: the soft bound that comes out is exactly (0.13) of arXiv:1307.6867; the question needs more (see ATTEMPTS.md).
- 09:05 UTC. P284: complete proof that the IDS of the continuum Anderson model (any non-degenerate law of bounded support, Bernoulli allowed) and of the repulsive Poisson model is log-Hoelder continuous in every dimension, at all energies. File P284-ids-high-dimension/CONSTRUCTOR.md. Literature search done (arXiv API, web, sources read). Hostile reread done once. Reported to the coordinator.
- Next: generic / almost every potential in d >= 4 (P284, second file).
- 09:13 UTC. Coordinator: CONSTRUCTOR.md (P284, first result) is frozen; audit, blind reconstruction and paper started.
- 09:17 UTC. P284, second result: P284-ids-high-dimension/CONSTRUCTOR-2-sampling.md. For every ergodic R^d-system the IDS is continuous for almost every (hence for generic) sampling function, in every dimension; generic frequencies for all Hoelder functions.
  While rederiving the proof I saw that unique continuation is not needed: two orthonormal states with conj(phi)psi = 0 and |phi| = |psi| are already a contradiction. Hostile reread done. Reported.
- Next: P311 / P263, then P192.
- 10:36 UTC. Fixes of the three audits (P185, P284 first and second result) entered as dated sections "Corrections after the audit" with marks in the texts; proofs unchanged. Sources opened for this: Han-Schlag arXiv:2309.03423 (Theorem 1.7), Bourgain-Jitomirskaya math-ph/0110040 (Corollary 2), Simon Ann. of Math. 141 (1995), Han-Yang arXiv:1712.01782, Dietlein-Elgart arXiv:1712.03925, Klopp arXiv:0904.2891, Avron-Simon 1983 p. 377, Rojas-Molina-Veselic arXiv:1210.5623, Klein arXiv:1209.4863, Hundertmark et al. math-ph/0412078, Klein-Tsang arXiv:1408.7111.
- P192: search for a sampling function f with a common gap at rational alpha (P192-skewshift-interval/), running.

2026-12-22 11:00-11:55 UTC. P192: negative answer found. Lemma 1 (common gap of the operators -d^2/ds^2+(9/2)cos(s^2+phi)) verified with ball arithmetic (`P192-skewshift-interval/proof/verify_lemma1_out.txt`, 1191 intervals, 985 s). Written: `P192-skewshift-interval/CONSTRUCTOR.md`. Lattice check with dense matrices agrees (`proof/check_lattice_out.txt`). Literature: conjecture quoted in arXiv:0708.1263, 1410.2445, 1009.0913, 1309.0560, 1712.07900; closest earlier work Krueger 2011 (gaps at rational frequency for special phases).
2026-12-22 12:04 UTC. Coordinator: P192 CONSTRUCTOR.md frozen, audit and blind reconstruction started; write the paper first.
12:20-12:37 UTC. P192 paper written (15 pages), `papers/p192-skew-shift-spectral-gaps.tex/.pdf`, ancillary files `papers/ancillary/p192/` (rerun of the verification: 976 s). Additions with proofs and corrections of credit: `P192-skewshift-interval/NOTE.md`. Reported 12:38 UTC.
Next: P311/P263 write-up; then extension of P192 (many gaps).
2026-12-22 12:55 UTC. P311/P263: first draft of the window theorem written (P311-P263-gap-window/CONSTRUCTOR.md), hostile reread still to be done, not reported yet. Coordinator: audit of P192 is VALID WITH MINOR FIXES; now fixes in the paper.
2026-12-22 13:05 UTC. P192 paper: all fixes of AUDIT.md (first version) entered; new version in papers/ (sha256 in P192-skewshift-interval/PAPER-VERSION.txt). New sources read: arXiv:2204.03543 Remark 1.2(e), arXiv:1904.08871 Section 1, arXiv:1610.00380 Section 1, arXiv:2309.06434 Propositions 6 and 7; the page of Bourgain's book only in the machine-made excerpt of the audit.
2026-12-22 13:08 UTC. P311/P263: hostile reread of CONSTRUCTOR.md done (all steps recomputed). One gap in wording closed (Lemma 7(d): continuation around the pole), references completed, test of Lemma 7(c) added (check_packet.py). Reported to the coordinator.
2026-12-22 13:25 UTC. P311/P263, second part: density of states at finite scales (P311-P263-gap-window/CONSTRUCTOR-2-density-of-states.md, Theorem E), from Corollary A' (CHANGES.md). Read for the credit: Theorem 1 of Hart-Virag (source of arXiv:1506.06385) and Sections 0, 3, 4 of arXiv:1307.6867. Hostile reread done, numerical check check_dos.py. SHEET-TEXT.md for P311 and P263, first version, 13:15 UTC. Next: paper on P311/P263.

## 2026-12-22, 13:30 - 13:50 UTC
- P311/P263: CONSTRUCTOR-3-furstenberg-measure.md (Theorem F, Proposition 6' with explicit windows, checks for CONSTRUCTOR-2);
  CONSTRUCTOR-2 put back to the frozen version (sha256 6c0d79a1...).
- Paper papers/p311-gap-window-anderson-bernoulli.tex/.pdf, version 1 (13:46 UTC, 17 pages), see
  P311-P263-gap-window/PAPER-VERSION.txt. All proofs written out again and reread line by line; no error found.
- 13:49 UTC, P192: paper version 3 (all fixes of AUDIT.md 11.6 and one optional sentence), ancillary files of the second proof,
  SHEET-TEXT.md with S1 to S4, NOTE.md part D.
- 13:53 UTC, P311/P263: SHEET-TEXT.md, second version (Theorem E first for P263, Theorem F, credits, paper); both sheets compile with the texts (test outside the repository).
- 13:54 UTC, P311/P263: SHEET-TEXT.md has a new Section 4 with texts for P183 (same theorem, finite scales) and one line for P262.
- 14:02 UTC, P311/P263: BLIND-E.md read (no error found); paper version 2 (Remark 21 with the second proof, Kittle, Provenance), SHEET-TEXT.md
  with the status words "Theorem E reconstructed, all others audit only".

## 2026-12-22, 14:04 - 14:54 UTC
- 14:04 UTC, P311/P263: SHEET-TEXT.md, fourth version (P183 only as a cross-reference, decision of the coordinator).
- 14:07 - 14:47 UTC, P192: many gaps. P192-skewshift-interval/CONSTRUCTOR-2-many-gaps.md, frozen 14:47 UTC (sha256 7c2624db...), with the
  verification program and its outputs for mu = 2, 3, 4, 9/2 and floating-point checks in P192-skewshift-interval/many-gaps/. Statement: near
  every rational with the right scaling at least c log(1/eta) - C gaps, so the number of gaps is unbounded for small coupling and almost every
  frequency. Reported, audit pending.
- 14:35 UTC, coordinator: the first P192 paper is final and committed; papers/p192-*, papers/ancillary/p192/ and the P192 sheet text are closed.
- 14:50 UTC, P311/P263: paper version 3 (fixes P0 to P12 of AUDIT.md, new title, 18 pages, all pages looked at), PAPER-VERSION.txt.
- 14:53 UTC, P311/P263: SHEET-TEXT.md, fifth version (fixes S1 to S19, contraction first on P263), all four sheets compile with the texts (test
  outside the repository); CHANGES.md, Section 3.
- Next: note papers/p192-many-gaps-skew-shift.tex (due 18:00 UTC).
- 15:21 UTC: note papers/p192-many-gaps-skew-shift.tex/.pdf (16 pages) and papers/ancillary/p192-many-gaps/ finished; every page looked at; the
  copy of verify_free_arc.py runs (mu = 2, VERIFIED, 75 s). Checksums in P192-skewshift-interval/NOTE-VERSION.txt.
- 15:30 - 15:47 UTC, P185: new result, positive Lyapunov exponent for all energies |E| >= 2 + omega for almost every frequency and arbitrarily
  small couplings (Theorem A: L = (k + o(1)) sqrt(pi eps) at |E| = 2 + pi eps k^2). P185-skewshift-lyapunov/CONSTRUCTOR-2-edges.md, frozen 15:47 UTC,
  sha256 db390ca91c52260ce76c05948957f56a67a0f067893164a85d6295256ef57638 (also in VERSION-2-edges.txt). Programs in P185-skewshift-lyapunov/edges/.
  Audit pending (AUDIT-2-edges.md), blind reconstruction of Theorem A on another machine.
- 15:47 UTC: AUDIT-2-many-gaps.md read (VALID WITH MINOR FIXES, M1 to M4, S1 to S3). Next: fixes in the note on many gaps.
- 15:49 UTC: note on many gaps, version 2 (audit fixes, 16 pages), papers/p192-many-gaps-skew-shift.*; checksums in NOTE-VERSION.txt.
- 15:59 UTC: SHEET-TEXT.md and RELATION-2-edges.md for P185 written (P185-skewshift-lyapunov/); paper draft compiled outside the repository (/tmp/p185edges/build, 15 pages). C. Wang (CMR 2026) read: frequencies in [N_0^{-3},2N_0^{-3}].
- 22 December 2026, 16:28 UTC: message of the coordinator: the independent reconstruction of Theorem A (P185, edges) was stopped by the platform and is not repeated. Version V2 deleted from `P185-skewshift-lyapunov/SHEET-TEXT.md` (sha256 98a9b9bbac188626009d2bdc0d77e0df0450e66347c527f0283a4591b5a868ab), required sentence put into the Provenance of the paper draft (outside the repository) and into the sheet text.
- 22 December 2026, 16:38 UTC: new result `P185-skewshift-lyapunov/CONSTRUCTOR-3-average.md` (Theorem C: for almost every frequency and every small coupling the average of L over every energy window of length at least lambda^2 log^15(1/lambda) in the interior of [-2,2] is (1+o(1)) lambda^2/(4(4-E^2)); consequences). sha256 in `VERSION-3-average.txt`. Not audited.
- 22 December 2026, 16:54 UTC: `CONSTRUCTOR-3-average.md`, second version: numbers for the fixed-energy check, source note on Chulaevsky-Spencer and Bourgain-Schlag (through arXiv:1312.6164), exact fourth moment of the Weyl sums with a remark why the statement is about averages (not used in the proof), wording of the dichotomy. The theorem and its proof are unchanged. Programs and outputs in `average/`. sha256 in `VERSION-3-average.txt`.
- 22 December 2026, 16:55 UTC: attempts on positivity at points of the spectrum and on a pointwise upper bound for special couplings stopped (see ATTEMPTS.md). No new claims after this.
- 22 December 2026, 17:17 UTC: `AUDIT-2-edges.md` (finished 16:56 UTC) read: valid with minor fixes, no error in the proof. Fixes F1 to F6 entered in `CONSTRUCTOR-2-edges.md` (Section 13), S1 to S6 in `SHEET-TEXT.md` and `RELATION-2-edges.md`. Sources of the new citations read at the cited places (first two pages of the three papers of Bourgain, introduction of Krueger's preprint of 2010, Theorem 1.1 of Wang, introduction of Han-Lemm-Schlag, ETDS 40). Paper with all fixes copied to `papers/p185-lyapunov-exponent-skew-shift-edges.tex/.pdf` (15 pages, all pages looked at). No git.

- 22 December 2026, about 17:40 UTC: new result `P185-skewshift-lyapunov/CONSTRUCTOR-4-bulk.md` (Theorem D: near every fraction p/q, for lambda = A sqrt(q eps) with large bounded A, L = (1+O(log A/A)) lambda^2/(4(4-E^2)) at every energy in (-2,2) outside explicit small intervals; Corollary E). Frozen, sha256 799255cb... Audits A and B (AUDIT-4-bulk-A.md, AUDIT-4-bulk-B.md): both VALID.
- 22 December 2026, 18:36 UTC: `NOTES-uniform-q.md` (ideas on uniformity in q). The question belongs to auditor B from 18:42 on.
- 22 December 2026, 18:45 UTC: paper on the edges, final version after the second comparison of the audit (15 pages), released by the coordinator.
- 22 December 2026, 18:55 UTC: sharper proof of Theorem D (A >= 30, relative error 34 A^(-5/2)), uses the formula for |f|^2 of AUDIT-4-bulk-A.md, Section 7. Copies for the auditors in `P185-skewshift-lyapunov/paper-bulk/` (19:01 UTC). Not audited yet.
- 22 December 2026, 19:07 UTC: floating point runs for A = 30 and 40 (`paper-bulk/num/a30.c`, `a30.out`), all inside the bound of the sharper theorem.
- 22 December 2026, 19:07 UTC: Section 7 of AUDIT-4-bulk-A.md (Theorem D', A >= 70, error 63/A^2) read completely, no error found.
- 22 December 2026, 19:15 UTC: second paper compiles in two versions (sharper theorem; Theorem D'). Constants of the second version checked again (`paper-bulk/num/check5b.py`).
- 22 December 2026, 19:26 UTC: `CONSTRUCTOR-3-average.md`, version 3 (fixes F1 to F6 of AUDIT-3-average.md; proof unchanged), sha256 in `VERSION-3-average.txt`.
- 22 December 2026, 19:23 UTC: `AUDIT-5-explicit.md` read (Theorem D' valid with minor fixes). The version of the second paper with Theorem D' (A >= 70, error 63/A^2) becomes the main version; the version with the sharper theorem stays outside of the papers folder as long as nobody has checked it.
- 22 December 2026, 19:37 UTC: first complete version of the second P185 paper installed (`papers/p185-lyapunov-exponent-skew-shift-bulk.tex`, `.pdf`, 20 pages, main theorem = Theorem D'). The version with `part5.tex` is kept ready; `part5.tex` is under audit and not changed. `SHEET-TEXT.md`, fourth version, installed (checksum 2af9cf38...).
- 22 December 2026, 19:46 UTC: sources for a possible later work on localization read (outside the repository): arXiv:1908.00229 (Shi, Yuan; complete), arXiv:1803.02034 (Han, Lemm, Schlag; Sections 2, 3 and 5: Riesz representation, splitting lemma, avalanche principle).
- 22 December 2026, 19:51 UTC: message of the coordinator: no new constructions after 20:00 UTC. The following is a REMARK FOR LATER, a plan and not a result; no step of it is written out or checked.

  **Remark for later: Anderson localization inside (-2,2) in the regime of Theorem 1 of the second P185 paper (q = 1).**
  Aim: for 0 < rho <= 1/4 and 0 < eta <= 1 a number A_0(eta), and for every A_1 > A_0 a lambda_0 > 0, such that for 0 < lambda <= lambda_0 and for
  alpha in a subset of J = [lambda^2/A_1^2, lambda^2/A_0^2] of relative measure >= 1 - eta, and almost every (x,y), the spectrum of H in
  { 2 sin(pi rho/2) <= |E| <= 2 cos(pi rho/2) } is pure point with exponentially decaying eigenfunctions. Known and close to it (to be compared):
  Bourgain, J. Anal. Math. 87 (2002), and C. Wang, CMR 2026 (some point spectrum near the upper edge, special frequencies).
  Why the usual scheme could start here although lambda is small:
  1. The cells of the proof of Theorem 1 are again a skew shift. For q = 1 put c_K = 1/2 - (x+K)/alpha and Y_K = y - (alpha/2) c_K^2. Then
     theta_n = Y_K + (alpha/2)(n - c_K)^2 mod 1 for every K, and with X_K = Y_{K-1} - Y_K the step from one cell to the next one is
     (X,Y) -> (X + omega, Y + X) with omega = -1/alpha mod 1. So the cocycle of the cell matrices T_K is a cocycle over a skew shift with a new
     frequency omega, which is Diophantine on the scale needed here for most alpha in J, and with a LARGE exponent (about A^2/(16 sin^2 kappa)).
  2. First scale: the bad set {y : |f(z_K)| small or |p_K| small} has measure <= exp(-c s^2) for real y, so m cells with m = exp(c s^2) give a
     large deviation estimate for every x; the error of the cell matrices is relative per cell and does not grow with m.
  3. Avalanche principle, averaging over the orbit (level sets are semialgebraic of degree (sm)^C, Weyl sums for the new frequency), splitting
     lemma in y for fixed x (only subharmonicity in y is needed), John-Nirenberg: large deviations on all scales, uniformly in x.
  4. Green's functions by Cramer's rule; double resonances for fixed lambda and moving alpha by a semialgebraic elimination along the directions
     (1, j, j(j-1)/2) (three different values of j span the space); then the usual paving argument.
  The weak points, where I would look first: the elimination in step 4 (the published lemmas are for d >= 3 or use both variables), the constants
  that must be polynomial in s in step 3, and the size of A_0(eta) compared with the Diophantine constant in step 2.
- 22 December 2026, 20:03 UTC: `AUDIT-6-sharper.md` read in its complete form (sha256 44701001...): the sharper theorem (A >= 30, relative error 34 A^(-5/2)) is valid with minor fixes. Fixes F1 to F5 entered in the build files of the second P185 paper, abstract shortened to about 200 words, identity `eq:sumphase` corrected to "modulo 2 pi". New version (21 pages) built outside of the papers folder, all pages looked at; copies of the build files in `P185-skewshift-lyapunov/paper-bulk/build/`. The installed paper stays unchanged until the first answer of its reader. Corollary 2, Corollary 16, Proposition 14 and Sections 2 to 5 of the paper reread, no error found. Sheet text for the new version prepared (outside the repository).
- 22 December 2026, 20:08 UTC: message of the coordinator: the version with the sharper theorem (A >= 30, relative error 34 A^(-5/2)) becomes the main version of the second P185 paper. Built with the fixes F1 to F5 of AUDIT-6 (F1 in the long form: the power A^(-5/2) is optimal; the proof is by the auditing agent, checked line by line, noted in the Provenance), 21 pages, tex 35a9d917..., pdf c2a00290..., together with the list of all changes against the installed version in /home/ubuntu/work/build/p185b/ (outside the repository). Installation in papers/ only after the answers of the two readers. Section 7 of the paper (Theorem 3, Corollary 16) unchanged until then.
- 22 December 2026, 20:21 UTC: `AUDIT-PAPER-BULK.md` (first version, on the installed second P185 paper) read. All fixes entered in the version in /home/ubuntu/work/build/p185b/ (version 2, 21 pages, tex a92ca098..., pdf b93d9359...): C1 to C3 (proof of Corollary 16), L1 to L3 (Section 1.3), K1 to K3 (the set G of Corollary 2(c) has measure 0; checked by my own computation), E not 0 for the random model (constant 0.914 L_* at E = 0 computed from the formulas of Sadel and Schulz-Baldes, Sections 2 and 8, and confirmed by a simulation), and "no lower bound" in place of "nothing" for typical frequencies. The same fault corrected at three more places that were not in the report ("Limits of Theorem 3", Section 1.6, paragraph on mixing dynamics). Sheet text corrected in the same way (outside the repository, sha256 18ec5299...). Installed files unchanged.
- 22 December 2026, 20:23 UTC: the final report `AUDIT-6-sharper.md` (Sections 8 to 11) gives two more recommended fixes, F6 (Remark 10: in which sense the power 5/2 is optimal) and F7 (Provenance). Both entered. Version 2 of the second P185 paper in /home/ubuntu/work/build/p185b/ is now tex e64cec7e..., pdf 57f0e946..., 21 pages (this replaces the hashes of the entry of 20:21). No number of a theorem, lemma or equation changed. Installed files unchanged.
- 22 December 2026, 20:26 UTC: complete rereading of version 2 of the second P185 paper; the main formulas and constants of Sections 2 to 7 were checked again (not every estimate in full detail): no error found. Three small text changes noted for the next version, to be entered together with the remarks of the readers: abstract "For irrational alpha it is open whether ..."; Section 1.3 "at single energies in (-2,2)"; Section 1.6 "at single energies in [-2,2]" (outside of the spectrum positivity is trivial).
- 22 December 2026, 21:16 UTC: messages of the coordinator (his clock 21:13): final version of the second P185 paper. All texts of `audit-paper-bulk/fixes_e64c.md` and of `AUDIT-6-sharper.md` (8.7 F9, 8.8) entered, with the merged texts of the coordinator where the paper points to the later paper on almost every frequency; "f has no real zeros" (Section 1.4). Before entering them I read the sources: Krueger 2010, Theorem 1.2 and Section 5 (complete); Bourgain 2002, pp. 37-38; Wang 2026, Theorem 1.1; Bourgain 2005, p. 114; and compared the numbers of the new text of Section 8 with the output files. Two own changes: "As far as Theorem 3 says" in "Limits of Theorem 3" (no contradiction to the later paper), and a citation of Shamis and Spencer (arXiv:1407.6433, introduction read; recommended twice by the audits). 22 pages, all pages looked at, tex 5ec08a5a..., pdf afb982bf..., in /home/ubuntu/work/build/p185b/ with `CHANGES.md` and `changes_v2_to_final.diff`. Sections 2 to 7 and all 85 labels are unchanged against version 2. `papers/` unchanged.
- 22 December 2026, 21:16 UTC: `P185-skewshift-lyapunov/SHEET-TEXT.md`, sixth version, installed (sha256 7ade9d54...): fifth version, the 16 changes U1 to U5 and V1 to V11 of `uniform/SHEET-CHANGES-U.md` (intermediate checksum 38c033b1... as given there), and small additions of mine (literal file name of the third paper, "measure 0", the audit of the whole paper, Krueger's Theorem 1.2 in "What was known" and in the list of evidence, "as far as this result says" in the remark on means). Test sheet compiled (8 pages, no overfull lines), reading steps of the script of the coordinator repeated without error. No git.
- 22 December 2026, 21:19 UTC: final report of the whole task written (`FINAL-REPORT.md`: five groups of finished results with files, statements, status and confidence; three remaining ideas) and sent to the coordinator. Exact statements copied from the theorems of the papers, checksums and page numbers of the papers checked again.
