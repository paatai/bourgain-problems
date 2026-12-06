# STATE (resume file; keep current)

Last updated: 2026-12-05 15:21 PT.
paper.pdf. Heartbeat timer sub_3bc1b165-0f2c-414e-b7f6-8241a76d34ad (45 min; unsubscribe after deadline).
Repo /agent/repos/bourgain72 (local git, main); mirror /cursor/stores/bot/bourgain72 (scripts/sync.sh).

## Phase
Phase 1 (catalog) DONE: CATALOG.md = 429 distinct problems / 243 papers (scripts/merge_catalog.py,
scripts/catalog_curation.py). Phase 2 (status + attacks) running since 12:30 PT.
OPEN_STATUS.md DONE (14:38 PT; scripts/merge_status.py + status_curation.py; rerun to refresh target links when AUDIT.md files appear).
ALL SIX DONE (HA: 28 solved (15 claimed)/13 partial/30 open/8 unclear/1 excl). MERGE into OPEN_STATUS.md RUNNING (bc-f210b21c-0958-5afd-8f38-9ed1b122aad3).
When all six are done: merge into OPEN_STATUS.md (summary table + entries; include deep-status verdicts and
catalog corrections noted in the batch files).

## Targets (locked notes targets/<slug>/NOTE.md; audit records targets/<slug>/AUDIT.md)
1. monotone-pnt (Bourgain J. Anal. Math. 2014 open problem: PNT for monotone Boolean functions).
   PROVED as conditional on Bourgain's Prop. 2 (audit 1 VALID + blind VALID; AUDIT.md). Primary proof = blind
   reconstructor's random restriction (error 6*2^n n^{-1/14}(log n)^3) -- AUDITOR2 VALID (13:51). Numerics RUNNING
   DONE (worst case ~0.86/sqrt n exact to n=26; supports Thm A). PAPER draft DONE (12 pp, paper/monotone_pnt/); contains NEW unaudited
   Prop 6.2 (error floor 2^n/(5 sqrt(n log n))): paper audit bc-cc102f74-889c-5fea-af48-4448ac587d82 + blind
   bc-38e328e5-7c02-5d6c-a985-7046dd0697d8 DONE VALID; PAPER FINAL (15:27): paper/monotone_pnt/monotone_pnt.pdf (13 pp;
   re-audit VALID; R5 applied). Blind floor: (+ stronger elementary floor (1-o(1)) 2^n/sqrt(2 pi n) via
   composites of the middle layer, Chebyshev only, n_4 = 224; coordinator checked). NEXT: after paper audit, resume
   writer bc-93cbae4f-dde9-57d4-9a43-0b681c5d5a0f: apply audit fixes + replace Prop 6.2 by the stronger floor, update
   abstract/intro ('cannot be o(2^n/sqrt n)').
2. bb-singular (Bourgain-Brezis JEMS 2007 Open Problem 3/4). T1 r(n) = max(n#n, n+1) PROVED (audit 1 VALID WITH
   FIXES + blind VALID; AUDIT.md; three independent proofs). AUDITOR2 DONE (13:57): T2, T3 PROVED; T4 cited-verified; BLIND2 (T2, T3) DONE
   VALID (13:51; cited parts UNSURE); numerics DONE (r(2..10) certified independently); PAPER FINAL (14:41) paper/bb_singular/bb_singular.pdf (14 pp).
3. sidon-ave (Bourgain-Lewko AIF 2017 Problem 10.3, literal reading has negative answer). Killer: SURVIVES (+ reverse
   holds in finite-cotype lattices). Constructor DONE (14:08): Thm A (K >= 0.1007 sqrt(ln n)), Prop A/Cor A1, Prop D,
   C2 bounds (sharp sqrt(log n) for the family; general open), C3 formulations. PROVED (14:50): AUDITOR1 VALID (11
   minor) + BLIND1 VALID; AUDIT.md. PAPER writer bc-ddad1e61-30a6-54da-9c4f-1658c9bc547d (paper/sidon_ave/).
   (Weakest target; may be reported as side result.)
4. sl2-energy (Bourgain-Kontorovich E(S_N) << N^{4+eps}): claims N^{13/3+eps} full ball; cocompact analogue sharp;
   line classes N^3. Killer: all SURVIVE. Constructor DONE (C1, C2 (all cocompact arithmetic Fuchsian), C3; cites
   Guo-Oh cone decoupling; weakest: Lemma 4.2 part 2; corrected C4 missing lemma: E(X''(kappa*)) << N^{4+kappa*+eps}
   for some kappa* < 1/3). ALT DONE (14:48): CLAIMS FULL CONJECTURE E(S_N) << N^{4+eps} (canonical lines + layers +
   decoupling at two scales K = N and K = M^2; bounds multiply to N^8). GATE for full conjecture: KILLER2
   bc-d075aa35-c346-5ad0-8f28-d3f5c4eb474a, AUDITOR2 bc-bb7c30e0-a5b4-5dcf-83a3-2e4676d6cb90 (both pending), BLIND2 DONE
   (15:19) VALID for the full conjecture and ALT.md (decoupling transfer valid at every scale delta >= N^{-2}; own
   occupancy route; ALT overstates the level-of-distribution application -- BK already unconditional for 1/3 - eta). The 13/3 result is PROVED (14:41): AUDITOR1
   VALID WITH FIXES (closed Assumption (A) gap with explicit constants) + BLIND1 VALID; AUDIT.md. PAPER writer
   bc-bf05b642-8ad7-5e41-8bf9-5e8778c2e3af (paper/sl2_energy/). BLIND1 DONE (14:23) VALID for
   C1, C2 and the written proof; bonus: BK Thm 1.32 with 4+kappa+eps for every kappa; weighted inequality
   E(X) << R^{2+eps} sum_A (1 + R/m(A))^2.
5. besicovitch-52 (Bourgain GAFA 1991: (5,2)-Besicovitch sets have positive measure). Killer: NO OBSTRUCTION;
   literature: implication classical (Wolff 1999, Oberlin 2007), application to Guth-Zahl/Katz-Zahl R^4 bounds
   apparently unwritten. Constructor DONE (13:59): C1 proved from refereed inputs modulo 5 audit points (Katz-Zahl
   (111) + Prop. 11 with v3 misprint fixes; omitted KZ step Prop. 32 => Prop. 37 not fully reconstructed; Oberlin's
   lift proof repaired; alpha_* ~ 0.96946). GATE: AUDITOR_A (KZ chain) bc-309911c0-907f-5744-885a-2da8a49b4995,
   AUDITOR_A DONE (14:45): UNVERIFIABLE as cited -- Katz-Zahl's omitted Prop 32 => Prop 37 fails as described
   (stack of cubes not plany); Cor 36 false as stated (low-density gap); repair sketched (random cube per stack);
   M1-M11 minor; everything else confirmed (alpha_* exact, signs certified). REPAIR worker
   bc-cc649be5-8497-5a04-bb17-1f59afce68ea -> REPAIR.md (also assesses Guth-Zahl 3+1/40 route). Then audit+blind of repair.
   AUDITOR_B DONE (14:43): conversion, lift, measure theory, Thm 5.1, (5,2,t) VALID conditional on KZ (111) + Prop 11;
   S1: Oberlin's JOURNAL proof is correct (smooth cutoffs; only arXiv v1 flawed) -> fix CONSTRUCTOR lines 73, 229,
   751, 834; M1-M9 minor; notes for A: Prop 11 two unwritten technicalities; TE needed for every two-ends eps_1.
   BLIND1 DONE (14:34) VALID (claim + C1
   proof; depends on deep Katz-Zahl correctness; write-up fixes: Oberlin's MRL proof uses Schwartz cutoffs -- only
   arXiv v1 flawed; Guth-Zahl 3+1/28 'withdrawn' not 'false'; KZ v3 date 7 Oct 2025).
6. abghv-interp (ABGHV GAFA 1995 conjecture b_0 ~ log(1/por) FALSE; Thm D; Thm E 2/pi). Constructor done; killer no
   break (exact porosities). PROVED (14:25): AUDITOR1 VALID (trivial fixes) + BLIND1 VALID; AUDIT.md. PAPER draft DONE
   (15:06, 14 pp; uses exact porosities -> constants log2/36; new remarks) -> PAPER AUDIT bc-fb522a4f-bd8e-5c9f-989f-a7cbb03c9034;
   then resume writer bc-c9c82f7c-8a52-50b1-a44f-a87eb00e312d with fixes. BLIND1 DONE (14:23)
   VALID for claim + Thms A, B, D, E; blind's own sets give sharper constants (b ~ 2/por exact porosity
   delta/(2(1+delta)); b >= 0.035 por^{-2} -> log2/18). NEXT: paper (use sharper constants where proved).
7. siegel-caps (Bourgain-Demeter LNM 2256 conjecture, n = 5). RUNNING constructor bc-2212fd7e-27a7-5713-981a-88bbd25f7268,
   killer DONE (14:09): all SURVIVE; p=2 gap in BD Prop 4.2 (affects published n=4 proof) confirmed and CLOSED by
   Lemma P2 in KILLER.md; Step D miscount (2^{omega(d)} classes) harmless; numerics consistent with lambda^{3/2}.
   Constructor DONE (14:33): n=5 PROVED modulo classical citations (Lemma 2 basis-invariant local density bound
   A(I_5,T) <~ det^eps g_1 g_3 at all p incl. p=2; complement trick; circle lemma; independent n=4 proof); BD15
   Props 4.2/4.6 p=2 gap (affects published n=4). GATE: AUDITOR1 bc-568a2093-0904-52c0-83c4-57d1d505b8ac,
   BLIND1 (key-idea hint) bc-67cf4495-76ee-5df3-9d7b-101bade0fdd6.

8. bdfkk-c0 (BDFKK Duke 2011: best c_0 in Bourgain's Theorem C, sum_b E(A,bA)). Claim c_0 = 1/2 (upper bound
   conditional on Sep 2026 sharp prime-field Szemeredi-Trotter, Lean-formalized but unrefereed; lower bound
   unconditional example). Constructor DONE (14:32): Thm 1 (cond. on Lewko 2609.27023 v3) constant 179, no size
   restrictions; Thm 2 (unconditional) c_0 <= 1/2, refutes published guesses (FKS 2022, BDFKK STOC); best published
   c_0 = 1/3 (Murphy-Petridis 2017; state range restriction |A| << p^{2/3}) -- correct NOTE/catalog. GATE: AUDITOR1
   bc-5b5d978f-79f4-5d8f-856d-40370704a248 (pending); BLIND1 DONE VALID (U and C; constants 85 and 0.118).

## Deepening tasks (launched 14:32 PT)
- monotone-pnt -> unconditional: find/prove weak Prop. 2 (W) -> PROP2.md (bc-258d35dd-2a52-5b16-884c-89a98f58d5b8)
- abghv-interp -> explicit upper bound M(delta) <= C delta^{-K} -> UPPER.md (bc-a1d584e4-22bc-5e7c-9bf4-11c700737e59)

## Backups (deep-status/status-batch leads; use only if a target collapses)
P275 hidden shift (BGKS); bck-sign certified lower bounds A+(2), A+(3); kenyon-hall; P129 Gelfand focusing NLS;
P262 Kittle criterion Anderson-Bernoulli; P302 BBZ on S^2; P213 OP4 n = 3; P297 prod(x_i+sigma) cubic; kth-powers-ap
minor bound C_k(N^{1/k}+omega(q)); qw-doubling side result (targets/candidates/qw_doubling/SCOUT.md); HA: P024 (Hilbert transform constant in d-dim spaces, sqrt d vs log d), P083 (multi-frequency lemma exponent in [1/4,2]), P145 (sum-difference exponent [1.779, 1.82635]).

## Excluded / solved candidates (do not attack)
Owner's L1 question (Bourgain 1993) + parent rank-one question (ZB-039/041). Rudin/Shiffman bases (2610.29946,
2610.14160). BDFKK sumset (Goncalves-Radchenko 2607.01458). kth-powers d(q) (Konyagin-Steger 1994, Letendre 2018).

## Final deliverables plan
REPORT.md (problems checked, confirmed open, proved, failed); paper.pdf = combined notes (one section/paper per
verified result, author Paata Ivanisvili, disclosure line 'This work was done with Grok Bot and Cursor agents.');
individual PDFs under paper/<slug>/. Commit at least every 2 h (heartbeat does it).
