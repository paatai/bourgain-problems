# LOG — scout-analysis (fresh-eyes scout and constructor), 22 December 2026 (times UTC)

Protocols followed: ../../ATTACK_PROTOCOL.md, ../../EXTENSION.md. Stop time 20:00 UTC.
Writing only in this folder; downloads only in refs/.

- 05:52 Read ATTACK_PROTOCOL.md, EXTENSION.md, ATTEMPTS.md, STATE.md, the P022 example (targets/h-infinity-alpha).
- 05:55-06:05 Read all 46 pool sheets (statement, quotation, previous results, our progress) and the catalog
  entries in problems.yaml. Checked the Dec 5-11 hunt (/home/ubuntu/work/bourgain72: REPORT.md, STATE.md,
  PROGRESS.md, targets/): earlier attacks exist only for P037 (pisier-dichotomy), P068 (projection-stability),
  P178 (bbm-op1), P181 (bbm-op4), P212/P213 (bb-singular), P257 (nodal-curvature), P302 (bbz-propagator),
  P317 (pleijel-constant), P303 (candidates/qw_doubling scout), P062/P049 (lit-audits only).
- 06:05 Read the literature sweeps of this hunt that touch the pool (lit/L02, L03, L09, L10, L13, L14, L15, M2, M3,
  X1, X2). Important: the forward-citation sweep X2 (written today) already reports
  P045 RESOLVED (Kislyakov, PAMS 126 (1998)), P060 RESOLVED (Bownik-Londner 2019 + 2-line deduction),
  P162 RESOLVED (old refereed theorems), P067 RESOLVED in print (Giannopoulos-Pafis-Tziotziou survey 2025),
  P041 q = 2 answered by Pisier 1981 (q > 2 = Pisier's Conjecture 5), P168 SHEET ERROR, P049 barrier (Naor-Tao),
  P069 Q1 polyhedral case, P210 and P257 own-deduction leads. I do not duplicate these.
- 06:52 Coordinator: P014, P035, P046 taken by others. Wrote p014-idea/IDEA.md (reduction, 1 page), told the coordinator.
- 06:54 TRIAGE.md written (46 lines, top 10). Start of step 2 with P291.
- 07:09 Coordinator: P003 and P047 also taken by others (not in my plans).
- 06:55-07:12 P291: read BSSY (arXiv:1204.3927 TeX: (1.1)-(1.5), Thm 1.1-1.3, proof of Thm 1.2), DKS (arXiv:1112.3216, Remark 1.2), Hickman (1907.08131), Germain-Myerson (2104.13274, 2207.02967), Germain-Myerson-Pezzi (2508.05573), Pezzi (2603.10927), Bourgain-Demeter (1310.5244, 1205.2414), Germain survey (2306.16981). Found: DKS region R_opt fails on the square torus T^n for n = 3 and for every even n >= 4 (local mass of the kernel at rational points l/s, s | k). For n >= 6 even BSSY's counting criterion is silent, so this is not a corollary of their Theorem 1.2. Checks: p291-uniform-resolvent/check_sums.py, local_factor.py.
- 07:26 Coordinator message: P302, P168 -> dispersive scout; P408, P064, P300, P223, P062, P075, P059 -> dynamics scout. Mine after P291: P128, P089, P303, P069, P213, P049 (any order), and P018 P019 P021 P034 P037 P070 P090 P206 P317 if I get an idea. X2's remarks on P069 (polyhedral case), P213 (complexity), P041 are audited elsewhere: build on them, do not redo. Report each finished result at once; claims after 19:00 UTC can probably not be audited.
- 07:29 P291 CONSTRUCTOR.md complete (Theorem 1 square tori n = 3 and even n >= 4; Theorem 2 rational tori). Extra reading for it: DKS source (remark after the main theorem), Bourgain 1107.1129 ((0.7), (0.8), (3.8)), Germain-Rydin Myerson-Pezzi Theorem 1.2. check_limit.py confirms the limit identity of Lemma 3 numerically (n = 3, 4). Sent to the coordinator.
- 07:35 P291: added to Section 8 of CONSTRUCTOR.md the relation to Hickman's conjecture (eps = 0 impossible on these tori) and the source of r_n(k) = O(k^{n/2-1}). Proof unchanged. Next: P128.
- 07:37-07:55 P049: read the exact lemma in Bourgain's ICM 1986 text (IMU copy, refs/icm86), Stein-Stromberg 1983 (refs/steinstromberg83), Aldaz 1605.05596, Hagelstein-Nazarov-Radillo-Murguia 2610.30327 (complete), statements of Spector-Stockdale 2609.05377 and Wang-Yu-Zhang-Zhang-Zhao 2612.15441, Naor-Tao Theorem 1.4. Idea: LP duality gives weights with bounded weighted overlap; one ball changes the sum in (2.13) by at most n^{-n}, so a greedy selection with an exponential potential rounds the weights; Stein-Stromberg rule between bands of radii.
- 07:58 P049 CONSTRUCTOR.md complete: (2.13) holds with C_{1,infty}(B) in place of n log n, and this is best possible for each B. Euclidean balls: n log n -> n. General B: equivalent to improving the weak (1,1) constant (open).
- 07:59-08:28 P069: openness check (searches; Bourgain-Lindenstrauss preprint text, Saroglou-Zvavitch, Mielke-Sulz 2609.13517 read completely; Ivaki, Saroglou, Ortega-Moreno, Ortega-Moreno-Schuster searched). Nobody treats question 2 (range of all iterates) for bodies that are not polytopes. First plan (local uniqueness near the ball in the Hausdorff metric, L^p estimates) replaced by a much shorter one: the cylinder is a repelling fixed point in the connected invariant set of bodies of revolution. CONSTRUCTOR.md complete: for every n >= 3 there is a full non-periodic orbit in the range of all iterates, so question 2 has strictly more solutions than question 1 and than Pi^2 K = cK. check_cylinder.py: numerical illustration only. Deleted the two large ICM PDFs in refs/ (v2.txt kept, it is cited by P049).

**08:31–08:51 — P069, second part.** Accurate quadrature showed that √|ΠK| is convex in the slope of the profile (the earlier test that "refuted" convexity had a
quadrature error). Proof found at once: the radius of the section of ΠK at a fixed height is a supremum of linear functions of the slope. Consequences, all written in
`p069-projection-bodies/CONSTRUCTOR-2-revolution.md`: (1) for bodies of revolution in R^n, n ≥ 3, Π²K = cK only for ellipsoids and cylinders; (2) Π^kK → ball for all other
bodies of revolution; (3) question 2 answered for this class in terms of complete orbits from the cylinder to the ball. Openness check repeated for this class (NOTE.md). Checks:
`check_revolution.py/.out` (illustration only). `CONSTRUCTOR.md` (first part, in audit) was not changed. Reported to the coordinator.

**08:55–10:02 — P128 (uniqueness sets U, interpolation sets S_3).** Read ABGHV sections 0, 1.5, 4.4–5.4 (page images), Vymenets POMI 222 (text; page images of pp. 87, 88, 94, 95, 101–104, 115, 120), Vymenets Algebra i Analiz 7:4
(Math-Net.Ru, survey part). Proofs written in `p128-uniqueness-sets/CONSTRUCTOR.md`: (1) null sets in U have infinitely many points of finite Marcinkiewicz integral; (2) for E'' finite and unilateral, Blaschke and Carleson conditions on E_*, both sharp;
(3) "E'_b finite" is the exact topological condition; (4) symmetric Cantor sets. By-product: two printed examples of Vymenets (p. 102, p. 120) are wrong, and his question (p. 115) about the converse of his Theorem 2 has the answer no. `sanity_checks.py/.out`: end-to-end
test of the construction for a truncated set, Lemma 3 on random families. Reported to the coordinator.

**10:05–10:22 — P206 (reading only; stopped at the coordinator's request, P206 and P303 have their own constructors now).** Read Bourgain–Kozma (refs/bk0612192) and the public note refs/eriksson-p206/proof.tex. No result, only an idea:
with u = (f+g)/2, v = (f−g)/2 one needs disjoint spectra, |u|² + |v|² = 1 and Re(u v̄) = 0; signs of the high frequencies kL+m act as arbitrary sign multipliers on the slow variable for each fast harmonic k.

**10:22–10:33 — P128.** Hostile reread of `p128-uniqueness-sets/CONSTRUCTOR.md`: no error in a proof, six corrections of wording. They were put into the file at 10:29:18; the audit had started at 10:27, so the version of 10:00 (sha256 d29c02de…)
was restored at 10:32:02. The corrections are collected in `p128-uniqueness-sets/NOTE.md`, Section 7.

**10:31–10:40 — audit fixes P069 and P291.** Read N108 (refs/n108: paper version 4, first write-up, note G; introduction, "Dynamics", "Open problems", Theorem G2), Saroglou 1409.4347 (statements), Ortega-Moreno–Schuster 2104.11552 and Ortega-Moreno 2112.03729
(introductions), F. Dorrek's page, the Zenodo record of Chen–Feng–Li–Xi–Xu, the first pages of the OpenAI preprint; for P291 the places cited in 1107.1129, 2507.16599, 2104.13274, 2306.16981, 2508.05573v3, 2207.02967v2, 2603.10927v2, 1204.3927 (auditor's copies).
All items of `AUDIT.md` and `AUDIT-2.md` (P069) and of `AUDIT.md` (P291) are in the text, with marks, and listed at the end of each file under "Corrections after the audit". No theorem or proof was changed.

**10:41–11:40 — P089.** Read Lootgieter 2007 (introduction, Section 1), Erdős 1964 (pp. 57–58), Matsuyama 1966 (pp. 259–260), Izumi 1951 (pp. 89–91), Ho 2604.18535v2 (introduction, Section 9), erdosproblems.com/996 (refs/lootgieter, refs/p089).
New: for functions with nonnegative Fourier coefficients the correlations of f(θ^n x) decrease along common time shifts; this gives ‖A_N f − A_{RN} f‖² ≤ 20(‖A_N f‖² − ‖A_{RN} f‖²) for every real θ > 1. Consequences in `p089-riesz-raikov/CONSTRUCTOR.md`:
Theorem 1 (a.e. convergence if Σ|f̂(k)|²(1 + log⁺log⁺log⁺|k|)² < ∞), Theorem 2 (A_N f = o(log log N) a.e. for all f ∈ L²), Proposition 3 (square function and covering bounds). The question for all f ∈ L² stays open.

**11:41–12:16 — P089 bookkeeping, P128 fixes.** P089: remark on θ = a^{1/r} and the second literature search (Takahashi 1962, Fukuyama 2012) are in its NOTE.md; at 11:55 two sentences on the literature in CONSTRUCTOR.md were changed (no theorem, no proof; the audit started later, at 11:59,
and uses this version). P128: audit (12:04) VALID WITH MINOR FIXES, blind reconstruction (12:08) complete. All fixes are in `p128-uniqueness-sets/CONSTRUCTOR-corrected.md`; CONSTRUCTOR.md stays frozen until the coordinator decides. Second reading of the auditor's
Remarks C and D: correct (`SECOND-READING.md`). Read the sheets of P018, P019, P034, P090, P213 again; no idea except a small remark on P213.

**12:16–12:31 — P213 (subspaces of R^{n×n} spanned by singular elements).** `p213-even-n/CONSTRUCTOR.md` written at 12:17 and reported: for even n an indefinite determinant is sufficient; under (N) one singular element of odd corank is sufficient.
On rereading I found that the credit was wrong: Proposition 5.5 and A.9 of `source/targets/bb-singular/CONSTRUCTOR.md` (earlier hunt, audited) already have the case of corank 1 and the short proof for even n; I had looked only at STATUS.md. The audit had started at 12:25,
so the correction is in `p213-even-n/NOTE.md`, with a more general statement and full proof: for all n ≥ 2, under (N), one singular element of odd rank is sufficient. Coordinator informed at 12:31. Checks: `check_even.py`, `check_oddrank.py/.txt`.

**12:31–12:44 — P121 (cone multipliers: for which surfaces), stopped before any write-up.** Idea found from the sheet alone: for transversal real-analytic S_1, S_2 ⊂ R^3 the L²×L² → L^p bound holds for some p < 2 iff there is no planar piece and no pair of parallel segments.
Afterwards I found the same statement in `lit/X4.md` (P121(b), "own deduction", unaudited). STATE.md says of X4's deductions: they stay leads only, "nobody checks, extends or continues them" (that worker was stopped by the platform). So I stopped and asked the coordinator at 12:44.
Not opened: `lit/refs/X4/p121/appendix_A.md`. Downloaded only: arXiv sources 1601.01000 and 1707.08944 (`refs/p121`).

**12:44–12:55 — P089, audit read.** `p089-riesz-raikov/AUDIT.md` (VALID WITH MINOR FIXES) read completely; every source on which its fixes depend was read at the place cited (Erdős 1949, Izumi 1951, Fukuyama 2000 and 2001, Gaposhkin 1977, Lifshits–Weber 2000,
Talagrand 1996, Ho version 3).

**12:55–13:01 — P213 fixes entered, P089 answers.** The seven fixes of `p213-even-n/AUDIT.md`, Section 6, are in `p213-even-n/CONSTRUCTOR.md` (marks in the text, list in its Section 3; new sha256 71f78ef2…ad28); statements and proofs unchanged. Read for this: Section 5 of the project's paper,
`ALT.md` Lemma 7, 6.2, 6.5, Davidson–Marcoux–Radjavi arXiv:0706.2449v1, Proposition 5.1 (refs/p213), and the abstract of the record of 16 December 2026 (for fix 7 only; not evaluated). `p213-even-n/NOTE.md` has a new Section 5. The answers to the P089 audit (all nine fixes accepted) are in
`p089-riesz-raikov/NOTE.md`, Section 5; the frozen `CONSTRUCTOR.md` is unchanged.

**13:12 — P121 closed.** The owner's rule of 21 December, 22:01 PT (STATE.md): the scope of a worker stopped by the platform is not handed to another worker. X4 was stopped that way, P121(b) is its lead. The request of 12:44 and 13:00 to the coordinator is withdrawn;
the one sentence on P121 above is a record of what I did, not a result, and is not to be used. For the same reason the problems of the stopped dynamics scout (P408, P064, P300, P223, P062, P075, P059, P350) are closed for me.

**13:17–13:28 — P089, `SHEET-TEXT.md` and `CONSTRUCTOR-corrected.md`.** All sources for the sheet opened again at the place cited
(Erdős 1949, pp. 51–52; Izumi, pp. 89–90; Matsuyama, pp. 259–260; Fukuyama 2001, p. 295; Ho version 3; Erdős 1964, pp. 57–58). LaTeX compiled in a
copy of the sheet, YAML parsed. Corrected copy of the proof file with fixes 1–9 of the audit and fix 10 (own): the claim to have read
the pages 995 and 996 of erdosproblems.com "with their comments" cannot be confirmed from my records (only a search extract of 996), so it is
withdrawn. The frozen `CONSTRUCTOR.md` is unchanged.

**13:33–14:00 — P128, comparison with the paper.** `papers/p128-null-sets-uniqueness-harmonic-functions.tex` (bc-97d0c454) compared with `p128-uniqueness-sets/CONSTRUCTOR-corrected.md`; differences that matter were sent to the coordinator. Both files in `p128-uniqueness-sets/` are unchanged.

**13:40–14:35 — P128, class S_3, Part 1.** `p128-s3/PART1.md` (frozen at 14:20, sha256 1d461515…5365): Theorem A (necessary condition inf D_E > 0; E_* uncountable ⇒ E ∉ S_3) and Corollary B (symmetric Cantor sets: S_3 iff Σε_j² = ∞). Reported at 14:35.

**14:58–15:00 — audit of Part 1 read, credit corrected.** `p128-s3/AUDIT.md`: VALID WITH MINOR FIXES. My claim that condition (a) is new was wrong: it is the case δ_x − δ_y of the criterion in 4.5/4.5.2 of the GAFA paper and of Vymenets' Lemma 17; I had read these pages and missed it.
Second message to the coordinator; corrected text in `p128-s3/CONSTRUCTOR.md` (sha256 835af25a…c999). The audit has also read this file (Section 13 there): VALID, one wrong reference C1 (Section 4, Remark: read "label `ss:BC`: this holds if and only if Σ P_k < ∞" instead of "part (b) of the same section").
C1 is accepted and recorded here; the file is left as audited.

**15:00–15:42 — P128, class S_3, Part 2.** Proof that the condition inf D_E > 0 is also sufficient: skeleton 15:26 (`NOTES-PART2.md`), complete text `p128-s3/PART2.md` frozen at 15:41, sha256 64b11ec3…58d6b. Theorem C: E ∈ S_3 iff |E| = 0 and inf{D_E(x,y): x ≠ y in E_*} > 0. Reread twice by me only, NOT AUDITED.
Reported to the coordinator at 15:42 with a list of attack points. Consistency tests before the claim: it agrees with Theorem 2(b) and 2(c) of the paper and with S_3 ∩ U = ∅. `check/part2_checks.py`: numerical test of Lemma 3 and of the packing estimate in 5.4 (not part of the proof).

## 15:42–16:42 UTC — P128: LaTeX draft for Theorem C; new Theorem D on the class U

- 15:47: `p128-s3/paper-draft/section-sufficient.tex` (Theorem C in the notation of the paper), `PAPER-CHANGES.md`, `build_test.py`. Compiles in a
  temporary copy of the paper. Reported at 15:47. Nothing in `papers/` was changed.
- 16:38: `p128-s3/AUDIT-PART2.md` (the auditor's draft) read: all 28 items of the step-by-step check are marked OK; the verdict is not yet written.
- P089 for all of L²: thought about again, no idea that goes beyond NOTE.md. No claim.
- 16:39: new result `p128-u-cantor/CONSTRUCTOR.md`, Theorem D: for symmetric Cantor sets with Σε_j² < ∞, limsup P_k(η_k + ε̄_k)^{−1/2} = ∞ implies E ∈ U.
  This contains Theorem `thm:cantor`(b) of the paper (a power in place of log(1/η_k)). Example: ε_j = β/(j+1), 0 < β < 1/2. NOT AUDITED.

## 16:42–17:17 UTC — P128: Theorem E on the class U

- New file `p128-u-cantor/THEOREM-E.md` (sha256 b7913e17…2c78): if ε_j ≤ a_j with a regular non-increasing majorant and limsup P_k/h_k = ∞, h_k = a_k + Σ_{j>k}a_j²,
  then E ∈ U. Corollary: for ε_j = β/(j+1) the threshold is β = 1 (E ∈ U for β < 1; E ∉ U for β > 1 by Carleson). β = 1 open. NOT AUDITED. Reported at 17:16.
- `p128-u-cantor/check/groups_check.py`: computer check of Lemmas 1 and 2 on finite Cantor sets (up to 12 generations), output in `groups_check.txt`.

## 22 December 2026, 17:17 - 17:45 UTC (P128)
- 17:18 answer to the audit of Theorem C (S_3) sent: all six fixes accepted (`p128-s3/PART2-RESPONSE.md`), LaTeX section with the
  geometric form (`p128-s3/paper-draft/section-sufficient.tex`).
- 17:25 heuristics and numerics for the critical case eps_j = 1/(j+1) (`p128-u-cantor/critical/`): no claim.
- 17:27 message of the coordinator: D and E read, frozen, audit and blind reconstruction ordered. Do not change the two files.
- 17:44 LaTeX section for Theorems E and D (`p128-u-cantor/paper-draft/section-cantor-U.tex`, `intro-theorem.tex`), list of changes
  (`PAPER-CHANGES.md`), test (`build_test.py`: compiles, 33 pages, no undefined or double labels). New small remark with proof:
  if k P_k is bounded, neither condition can hold, for any choice of (a_j).
- 18:12 audit of D and E final (`p128-u-cantor/AUDIT.md`): VALID WITH MINOR FIXES, no gap, no error. 18:16 F1-F3, order of the constants (K1-K8),
  credit to Carleson for beta > 1 entered in `p128-u-cantor/paper-draft/`; sentences of Section 6.3 in `PAPER-CHANGES.md`. Frozen files unchanged.

## 22 December 2026, 18:20 - 19:15 UTC (P128, class U)
- 18:39 numerics for the regular critical case (`p128-u-cantor/critical/lu_test.py`, `.txt`): no claim. Notes: `critical/NOTES.md` (19:14).
- 18:51 `p128-u-cantor/sparse/cell_check.py`: test of the cell function of Theorem F.
- 19:00 **Theorem F** (`p128-u-cantor/THEOREM-F.md`, sha256 a55d2c1d...6bdd): symmetric Cantor sets with sum eps_j^2 < infinity,
  sum P_k = infinity and E not in U. Reported 19:00.
- 19:09 **Theorem G** (`p128-u-cantor/THEOREM-G.md`, sha256 ccafdefa...f62a): converse for sparse large steps e_i = O(1/i):
  E in U if sum R_i = infinity. Reported 19:09.
- 19:12 **Theorem H** (`p128-u-cantor/THEOREM-H.md`, sha256 ffa1ebda...4d28): eps_{2^i} = beta/i, other eps_j = 2^{-j}: E in U for
  0 < beta <= 1 (example of AUDIT.md, Section 6.4). Reported 19:12.
- Wrong reference in F and G ("AUDIT.md, T7"; correct: Section 6.4) is corrected at the top of THEOREM-H.md; F and G stay as reported.
- 19:16 (request of the coordinator, 19:14) reference "T7" replaced by "Section 6.4" in F and G, note in H adapted. Final, frozen:
  F c251f001...2abf, G 81be8455...a7d9, H 3542ac6a...ee81. Only these lines changed (old hashes above).
- 19:17 `p128-u-cantor/SUMMARY-FGH.md` for the writer.
- State at the end of my work: P128 (Theorems 1-4, A-C, D, E audited; E also reconstructed; F, G, H claims, audits and two blind
  reconstructions running), P089 (audited; blind only partly reconstructed), P291 (audited), P049, P069, P213 (both gates).
  I answer questions of the auditors until 22:30 UTC. F, G, H are frozen; corrections only in answer to the auditor.
