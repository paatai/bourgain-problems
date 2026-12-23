# LOG — P003, basis-rnp (constructor), 22 December 2026 (all times UTC)

07:09 Start. Read EXTENSION.md, ATTACK_PROTOCOL.md, the P003 sheet, ATTEMPTS.md, the L15 literature entry on P003
(verdict there: NO CHANGE, open; extra partial results: PCP for l_1-free spaces (Lopez-Mena citing "[7, Thm IV.6]"),
CPCP for l_1-free spaces (Soler Arias, thesis 2012)), and the triage note of scout-analysis (mentions Girardi-Johnson
1995 and Wessel: reduction to CPCP spaces failing the RNP; "no idea").

07:12-08:28 Openness check, part 1. Read in full (web text extracts): Bourgain 1980 (Studia 67, 135-148; Problem 1 on
p. 136; the FDD theorem is Theorems 1/2; proof splits in case I (X fails (*) = CPCP) and case II); Lopez-Mena 1997
(Cor. 4: X has PCP if every subspace with a Schauder basis {v_n} has the PCP for the topology of the coefficient
functionals; cites Ghoussoub-Maurey, JFA 78 (1988), Thm IV.6 for l_1-free spaces); Girardi-Johnson, Canad. Math. Bull.
38 (1995) 207-214 = arXiv:math/9302204; Rosenthal, Adv. Math. 70 (1988) (nondentable sets with small combinations of
slices).
Facts to use:
 (F1) Girardi-Johnson p. 5-6: if X contains l_infty^n uniformly, W finite-dimensional, Z finite-codimensional, then
      there is a finite-dimensional Y in Z with W+Y having a basis with constant < 10. Consequence for the PCP: for X
      failing cotype the PCP question has answer YES (only spaces of finite cotype matter for the PCP).
      CORRECTED 09:18 (coordinator): an earlier version of this item claimed the same for the RNP. That is NOT proved:
      G-J write (pp. 213-214) that the technique "seems not to work" for spaces failing the RNP but having the CPCP.
      For the RNP, (F1) may be used only when X fails the CPCP.
 (F2) Wessel (quoted by G-J): a space failing the CCP has a subspace with a basis failing the RNP. So for the RNP only
      spaces with the CCP matter.
 (F3) G-J in 1995: "It is open whether a space has the RNP (respectively, CCP) if every subspace with a basis has...".
 (F4) Ghoussoub-Maurey IV.6 (quoted by Lopez-Mena): PCP is determined by subspaces with a basis in l_1-free spaces.

09:04 NOTE.md written (sub-case A: spaces failing the CPCP; sub-case B: possible counterexample).
Working notes on A (not yet a proof):
 - Averages over many independent copies: good basis from concentration of measure (McDiarmid), nullness from Bessel when
   the sets D^(s) have bounded cardinality. OK.
 - Uniform size of the steps is NOT needed: a diagonal argument on K (complete) shows that it is enough to have, at every
   point x of a closed set K, null movements of some size lambda(x) > 0 with good basis constants. (Potential function
   beta_omega(x) = least total null-error with which displacement omega can be forced; choose omega_j << beta of the
   previous stage; limit point gives a contradiction.)
 - Two-sided case (x +- e_s in K, ||e_s|| >= kappa): quantitative Rosenthal l_1 theorem gives lambda(x) > 0. OK.
 - One-sided case (every convex combination of far differences with small barycentre is small on every subset): open
   sub-case when the finite sets needed for nullness have unbounded cardinality and the averages of m samples stay large
   for m up to m_s -> infinity ("plateau"). Here the l_1-sum of finite-dimensional spaces F_s with DIFFERENT, rapidly
   increasing dimensions is a natural enemy: this suggests a counterexample (sub-case B) even among simple spaces:
   X_max = completion of the direct sum of F_t (t in a tree) whose unit ball is conv{+-x_t, B(F_t)}, x_t = branch sums.

09:50 Two findings (details to be written up).
 (A) REPAIR of the RNP case for spaces failing cotype. In Bourgain's case II (X has the CPCP, fails the RNP) the difference space
     D_{p+1} = span{y_{w,i} - x_w} is known only one step after the spaces that must be killed by the norming functionals; this is
     why the Girardi-Johnson enlargement "seems not to work". Repair: choose the enlargement Y BEFORE D_{p+1} is known.
     Bourgain's Lemma 17 gives a finite set of functionals norming span(E, y_1..y_n) uniformly for ALL y_k in co V(T_k), and
     dim D_{p+1} <= N is known in advance; the spaces of dimension <= N form a compact set, so one finite direct sum
     Y = (C_1 + ... + C_m)_infty of Pelczynski complements serves all of them; the unused complements C_i get their partners
     W_i' in the next block. So: X fails cotype and the RNP ==> X has a subspace with a basis failing the RNP. TO WRITE.
 (B) The finite-dimensional lemma that would settle sub-case A is FALSE. Q1: "every sufficiently null set D of vectors of norm
     >= delta contains in its convex hull a (k,eps)-null set H of vectors of norm >= c(delta) with basis constant <= C(delta)".
     Counterexample: L_1(S^{n-1}) with the norm max(|int theta dnu|_2, c_1 ||nu||_1), D = {probability measures nu,
     |int theta dnu| >= 1/2}. Null sets of size c need >= exp(c^2 n/8)/C elements (caps), and pigeonhole in R^n gives a relation
     with coefficients in {-1,0,1}, support O(c^-2 log 1/c_1): basis constant >= c^3/(C c_1 log 1/c_1).
     But the whole space here has a good basis (coordinate filtration), so D sits in a larger space with a good basis.
     Next: replace l_2^n by a finite-dimensional space without good bases (Gluskin/Szarek) and glue along a tree:
     candidate COUNTEREXAMPLE for RNP and PCP.

09:54 CONSTRUCTOR.md: first complete version of Theorem A (spaces without finite cotype: PCP [Girardi-Johnson] and RNP [new order of choices]).

10:04 PLAN FOR A COUNTEREXAMPLE TO THE PCP VERSION (idea, not yet a proof).
  Tree T with infinite branching: node t has children (n,i), n in N_t (infinite set, different for different t), i <= n.
  F_{t,n} = R^n with norm max(||a||_2, K_t sup_{S in S_n} |<a,y_S>|, c_t ||a||_1), y_S = m^{-1/2} sum_{i in S} theta_S(i) e_i, S_n = m_t-uniform
  hypergraph on [n] (random, high girth), theta_S balanced signs, K_t -> infinity, c_t -> 0 with |t|.
  X = l_1-type gluing: unit ball = conv{+-x_t, B(F_{t,n})}, x_{t^(n,i)} = x_t + e_i^{(t,n)}.
  X fails the PCP (even the CPCP): {e_i^{(t,n)}}_i, n -> infinity, is null.
  E in X with a basis (P_i): c_t||.||_1 forces null movements in E to use a positive proportion of [n]; hence they hit edges S with any prescribed
  finite colouring. (i) if the diagonal entries e_l^*(P_i h_l) are not concentrated, an edge S with half of its points in each colour
  gives ||P_i|| >= c K_t. (ii) if they are concentrated, some i has diagonal ~1/2, and P_i^2 = P_i forces a second copy (u_l) of the
  structure of S_n elsewhere in X; excluded by colouring (smaller n') and by high girth (larger n').
  Constraints learnt: X must have finite cotype (Theorem A), and averages over many nodes must not symmetrize (so different n at different t).
  For the RNP this example does NOT work (bounded generic subsets of [n] give good bases with error eta >> c_t).

10:18 COUNTEREXAMPLE PLAN ABANDONED; it led to a POSITIVE device ("telescoping l_1-noise"), which seems to settle sub-case A.
  Device. Let u^{(tau)}_l (l in I finite, tau = 1..q) be bounded vectors such that the spaces U_tau = span{u^{(tau)}_l : l} form an FDD (const <= 2), and let
  zeta^{(tau)}_l (l in I, tau <= q) be 2-equivalent to the l_1^{|I|q} basis, chosen AFTER the u's in the kernel of functionals norming the span of all u's
  (possible if X contains l_1^n uniformly). Put zeta^{(0)} = 0,
       g_{l,tau} = (1/q)( u^{(tau)}_l + zeta^{(tau)}_l - zeta^{(tau-1)}_l ),   ordered by (tau, l).
  Then (g_{l,tau}) is basic with an ABSOLUTE constant, whatever the u's are, and
       h_l = sum_tau g_{l,tau} = (1/q) sum_tau u^{(tau)}_l + (1/q) zeta^{(q)}_l.
  Reason: ||sum b g|| >= (c/q) sum_l sum_tau |b_{l,tau} - b_{l,tau+1}| >= (c/q) sum_l max_tau |b_{l,tau}|, and a partial sum differs from a partial sum of
  the FDD by terms of size <= (C/q) sum_l max_tau |b_{l,tau}|.
  So: if averages of far-out null movements stay large (l_1^+ case) and are again movements (K convex), one gets null movements inside a space with
  a good basis, with error 1/q. If averages do not stay large, one element from each far-out set gives a null basic sequence.
  ==> CLAIM TO WRITE: X fails the CPCP ==> X has a subspace with a basis failing the PCP (so the RNP). Then P003 (RNP) is reduced to spaces with the CPCP.

10:25 THEOREM B (proof found, to be written and checked): X fails the CPCP ==> some subspace with a basis fails the PCP.
  Local step at x in K (K closed convex bounded, all weak neighbourhoods of diameter > 2 delta). For theta > 0:
   Case 1(theta): for all q, eps, E there are q successive (FDD) finite eps-null sets U_1..U_q in (K-x) n E such that the q-averages of norm >= theta
     are still eps-null. Then the telescoping device gives (eps+1/q)-null families of norm >= theta/2 in a space with basis constant <= 30.
   Case 2(theta) (negation, with q_0, eps_0): choose U_1..U_R successive and much more null, pick v_tau in U_tau killed by all the finitely many functionals
     which witness the failure for all q_0-subsets; then every q_0-average of the v_tau has norm < theta, so {v_tau} is theta-null, norm >= delta/2, basic.
   So lambda(x) > 0 at every x in K.
  Global step: no uniform tree ==> diagonal argument in the complete set K gives x_infty with lambda(x_infty) = 0. Contradiction.
  Hence P003 (RNP version): only spaces with the CPCP (and of finite cotype) remain.
 Remarks for later: for non-convex K (PCP with CPCP) averages are not available; for the RNP at points of continuity x of C, averages of independent
 far moves tend to 0, so only finite-dimensional "common parts" V_* = span{e_i - x} in X** are the obstruction there.
10:33 THEOREM B WRITTEN in CONSTRUCTOR.md, Section 5 (Lemmas 5-9), each step rechecked once while writing. Next: polish Theorem A, then the open cases (CPCP + finite cotype).

11:03 INSTRUCTIONS (coordinator): Theorem A audited (VALID WITH MINOR FIXES) and blindly reconstructed; read AUDIT.md, BLIND.md (done 11:05). Do NOT change Section 5 of CONSTRUCTOR.md
  (audit B and blind B run on sha a67894e6). Plan: (1) until 14:30 UTC open case = CPCP + finite cotype + not RNP; (2) from 14:30 write
  papers/p003-schauder-bases-radon-nikodym-property.tex/.pdf in the form of papers/p210-bounded-primitives-critical-sobolev.tex (author line "Curated by Paata Ivanisvili", no e-mail/affiliation,
  Theorem 1 = Thm B, Theorem 2 = Thm A(b) with the auditor's order of choices [put the auxiliary space of D_p into S_{p+1}, one step later], GATE placeholders for Theorem 1,
  12-16 pages, abstract's last sentences prescribed); (3) first complete version 17:30, final 19:00; report at both points.

11:30 OPEN CASE (CPCP, finite cotype, not RNP). Analysis.
 - The telescoping lemma also works for bush steps if one moves an AVERAGE of q independent nodes, y = (1/q) sum_t x_{w_t} -> (1/q) sum_t x_{w_t,i} (coupled choice of i):
   the u_i^t = d_{w_t,i} lie in different FDD blocks. So: if averages of q far moves can stay >= theta for arbitrarily large q, positive answer (to be checked). 
 - Remaining class (II): averages of q >= q_0(theta) independent far moves are < theta (B-convex behaviour of the moves). There the moves of size >= c use a single D_w.
 - Rigidity: let G contain h_i = d_i + z_i (d_i in D = D_w, z_i in the rest Z), basis projections Q_n, |Q_n| <= K. If D is rigid (every A with |A d_i| <= K is lambda I + small),
   some n has lambda_n ~ 1/2, and Q_n^2 = Q_n forces sum b_i d_i -> K-dominated by a sequence in Z: a second copy of D in Z.  If Z is much closer to Hilbert space
   than D in dimension dim D: contradiction. This is Szarek's theorem (Acta Math. 159 (1987): FDD without basis) / Mankiewicz-Nielsen (Israel J. 1990: no large subspace has a basis).
 ==> CANDIDATE COUNTEREXAMPLE TO P003 (RNP): tree of D_w's (dim D_w increasing very fast, D_w Szarek-type, exponents of non-Hilbertness decreasing to alpha_0), glued by a
   Pisier-Xu type (nonreflexive, type > 1, finite cotype) tree norm, x_w = sum_{u <= w} d_u bounded martingale. Every subspace failing the RNP should be "large".
   Constraints (Theorems A, B) are met: finite cotype, CPCP, class (II).

11:34 COUNTEREXAMPLE FAILS, BUT IT SHOWS A POSSIBLE COMPLETE POSITIVE PROOF (RNP case under CPCP). Key observations:
 (a) In the candidate (fast decay of averages of independent moves) a DYADIC SUBTREE survives: take a measure nu on the ends which uses two children of each node;
     x'_w = barycentre of nu(.|w) = x_w + sum over deeper levels of averages of 2^j independent moves; if averages of q moves tend to 0 UNIFORMLY (multi-level moves),
     the series converges in norm, x'_w is in X, and (x'_w) is a dyadic bush ==> subspace with a basis failing the RNP.
 (b) If averages of q moves (coupled choices, uniform marginals) stay >= theta for arbitrarily large q, then the bush step
     y = (1/q) sum_t x_{u_t} --> y_i = (1/q) sum_t x_{u_t, sigma_t(i)} is, up to 1/q, inside a space with basis constant 22 (telescoping lemma; u_i^t lie in different FDD blocks).
 (c) Marginal problem (Strassen/Kellerer duality): either a coupling with uniform marginals puts mass >= c' on {||average|| >= theta}, or after removing a set of children of
     small average measure ALL averages of the q nodes are < theta.
 ==> DICHOTOMY (b)/(a). TO DO: make this precise in Bourgain's framework of slices (or operators T: L_1 -> X), uniformization of theta.

11:34 INSTRUCTIONS (coordinator): I do not write the paper. Open case until 18:30 UTC (last time for new claims), stop 19:30. CONSTRUCTOR.md stays frozen; new work in CONSTRUCTOR-2.md.
11:50 CONSTRUCTOR-2.md created: idea of a positive solution with games.
11:59 MUCH SIMPLER PROOF saved in CONSTRUCTOR-2.md: node-wise FDD (D_s), two separated copies of each small combination, random dyadic subtree, flat increments, flat telescoping lemma.
12:02 INSTRUCTIONS (coordinator): write the complete proof into the new file CONSTRUCTOR-C.md (Theorem C), freeze it, send the sha256; target 13:45 UTC. After that: PCP version.
12:14 CONSTRUCTOR-C.md COMPLETE AND FROZEN. Theorem C: every real Banach space that fails the RNP has a subspace with a Schauder basis (constant <= 114) that fails the RNP.
  X fails the CPCP: Theorem B (quoted). X has the CPCP: Theorem C' (new, full proof). So P003 (RNP version, real scalars) = YES, if Theorem B and Theorem C' are right.
  sha256 of the frozen file: 918c4b7a4d1522918d4f56957ad6ed226835e06164c58765a982ead0ae5dfca7
  Reread once in full after writing (each step was also checked before writing); no gap found. Sanity check of Lemma 9: checks-C/check_flat_telescoping.py (48 random examples, largest basis constant 4.9, bound 28).
12:14 INSTRUCTIONS (coordinator): Theorem B passed the hostile audit (VALID WITH MINOR FIXES). Put the fixes ([T]_N, (F7), "real", scope, credits) into CONSTRUCTOR-C.md.
12:17 CONSTRUCTOR-C.md VERSION 2, FROZEN. sha256 679edeff244559e16eeb03c515752b15969dd81bf369abb6a961a6f3cdb77db9
  New: Appendix A (Theorem B: scope, credits, additions (1)-(6) to its proof), statement of Theorem B in Section 0, "real", one sentence each in Sections 7 and 8. Sections 1-6 and 9 are identical to version 1 (compared by script).
12:17 INSTRUCTIONS (coordinator): CONSTRUCTOR-C.md is frozen for two auditors; corrections only in CHANGES-C.md. Order: (1) second hostile reading, (2) replacement texts for Theorem B, (3) PCP version or complex scalars. New claims until 18:30 UTC, end 20:00 UTC.
12:18 The message gives 51107 bytes (= version 1, 918c4b7a) but sha256 679edeff (= version 2, 59447 bytes). On disk: version 2, not changed since 12:16:24. Version 1 saved as checks-C/CONSTRUCTOR-C.version1.md. Coordinator informed.
12:22 Second hostile reading of CONSTRUCTOR-C.md, Sections 0-6: no error, no gap.
12:24 CHANGES-C.md written: (1) reading, (2) replacement texts for Theorem B, (3) NEW: Proposition D, direct proof for spaces that fail the PCP, so Theorem B is not needed for Theorem C, (4) NEW: complex scalars, (5) structure for the paper.
12:26 Coordinator informed about CHANGES-C.md (Theorem B not needed; complex scalars).
13:14 AUDIT-C.md (another worker, 13:12): VALID WITH MINOR FIXES for the frozen text and for the paper (12:46), complex case right. Credits corrected in CHANGES-C.md, Section 6: the question is Problem 2 of Diestel-Uhl 1976.
12:26-13:14 PCP version: thinking. Result so far: see PCP-NOTES.md.
13:21-13:29 Literature check of a planned corollary ("type p > 1 and no RNP ==> bounded dyadic tree"). RESULT: THE TREE IS KNOWN (Bourgain, Studia Math. 68 (1980), 131-139, Prop. 3(2)). Not claimed as new. The paper of 13:00 already cites it.
  refs/bourgain_arbre_diadique_1979.pdf downloaded (seminar talk 1978-79, exp. 29: subspaces of L^1 without RNP and without dyadic tree).
  CHANGES-C.md: new Section 7 (basis constant: every lambda > 3 in place of 114, real and complex; same construction with other parameters; NOT audited; optional), new Section 8 (credit for trees), header table.
  Sanity check checks-C/check_three_plus_eps.py: 11 examples, largest constant 2.94, never above the bound.
  PCP-NOTES.md: (O6)-(O8) added.

## 22 Dec 2026, 13:38-14:50 UTC (PCP version, short steps)
- 13:38 instruction of the coordinator: short steps, save after at most 10 minutes to PCP-NOTES.md. Since then steps 1-12 are saved there (times in the headings).
- 14:26 PCP-PARTIAL.md written (Theorem P: positive answer for the PCP version if X contains the spaces l_p^n(F), F a f.d. subspace of X; e.g. for l_p(X) and for subspaces of L_1). Reread twice, two passages corrected at 14:27. Small numerical check: checks-C/check_lemma_P1.py, .out.
- The PCP version in general is NOT decided. Several candidates for a counterexample were discarded (reasons in PCP-NOTES.md, V4, V6, V13, V19, V24).
- CONSTRUCTOR-C.md, CONSTRUCTOR.md, CHANGES-C.md unchanged.

## 22 Dec 2026, 15:14-17:45 UTC (PCP version, second part)
- 15:14 message: PCP-PARTIAL.md with an auditor, do not change it; go on until 18:30 UTC; a list of excluded candidates is also useful.
- 15:15-15:35 Steps 14, 15 of PCP-NOTES.md (Haar trick; checks-C/check_haar_lemma.py).
- 15:43 PCP-PARTIAL-2.md written and frozen (Lemma H, Theorem Q, Theorem Q'), sha256 950f9df66a778b4fe178fcbf591572c10f616cebd6cd1adba82e4b9585dc9805.
- 15:44 message: AUDIT-PCP.md: Theorem P VALID (credit to Girardi-Johnson 1995, Prop. 5). If there is no way to the full statement: write a proved description of a counterexample into PCP-PARTIAL-3.md.
- 15:47 Step 16 and the first version of the list of excluded candidates.
- 16:17 message: AUDIT-PCP-2.md: Lemma H, Theorem Q, Q' VALID (small fixes of credit). Last new claims now 19:00 UTC.
- 16:18-16:41 Steps 17, 18 (labelled graphs, dilation trick, cotype-2 obstruction, plan for PCP-PARTIAL-3.md).
- 16:41-16:52 PCP-PARTIAL-3.md written, strengthened (Theorem 4 (i), Corollary 5), re-read, frozen; sha256 104e32dfe7cf5d3d3d9cdb9d795ee97a71eb5c7c41d0a5234baa1efc0e8d83e5. Message to the coordinator at 16:52. NOT AUDITED at that time.
- 16:53-17:14 Steps 20, 21 (question (Q), chain lemma; no claims).
- 17:14-17:33 Steps 22, 23: new candidate (James-tree amalgam of random polytopes, random graph on the leaves). It is dead (DD4).
- 17:33-17:43 Step 24: second line-by-line reading of PCP-PARTIAL-3.md, no error found; first reduction for (Q).
- 17:44 List of excluded candidates completed in PCP-NOTES.md.
- All frozen files unchanged (hashes in NOTE.md).

## 22 Dec 2026, 17:44-18:20 UTC

- 17:44-17:49 Step 25 of `PCP-NOTES.md` (thinning lemma FF1, flat relations FF2-FF4).
- 17:50-18:12 Steps 26-28: (GG) (Q) is probably false; (HH) i.i.d. samples of strongly null families are unconditional up to an l_1-error for n <= (log 1/eps)^B (sketch, not a claim); (JJ) two-level l_1-amalgam with missing middle points: at one point all null families are bad.
- 18:12 message of the coordinator (labelled 18:30): audit of `PCP-PARTIAL-3.md` finished (VALID WITH MINOR FIXES). Orders: corrected version, verdict on Theorem 4* and part E, closing report before 20:00.
- 18:13-18:20 read `AUDIT-PCP-3.md`, `audit-PCP-3/REMARKS.md`, `audit-PCP-3/READING.md`; compared with the extract of Bossard-Lopez and with the thesis of Soler Arias (statement of Teorema 2.4). Wrote `PCP-PARTIAL-3-v2.md` (frozen version 1 not changed). Verdict on Theorem 4* and part E: correct.
- 18:18 Step 28 corrected (JJ4): the two-level amalgam is no obstruction for player II. No claim had been sent.

## 22 Dec 2026, 18:20-19:15 UTC (last part)

- 18:20-18:23 Steps 29, 30; start of `PCP-PARTIAL-4.md` (Lemma S, Theorem S, Theorem S2: random samples of null families, popular points). 18:23 Section 8 of `PCP-PARTIAL-3-v2.md` completed (parts A-D of the auditor's remarks).
- 18:24-18:29 finite-dimensional statement 𝔽(K), Proposition F, Remark 7 in `PCP-PARTIAL-4.md`.
- 18:30-18:47 Steps 31, 32: 𝔽(K) is false for every K (Theorem U). 18:51-18:57 `PCP-PARTIAL-5.md` written; `PCP-PARTIAL-4.md` corrected (𝔽(K) is never satisfied).
- 18:55-18:57 Step 33: the candidate of Step 31 (c_i -> 0 along the levels of a James-type tree) is dead (jumps over levels, heuristic). A wrong description of the correction vectors in (LL2) found and corrected.
- 19:02-19:06 `PCP-PARTIAL-5.md`, Sections 1-5, re-read line by line: no error found. 19:06 Section 6 rewritten with proofs of 6.2 and 6.3 (price between c/2 and c), re-read once. This is a corrected form of what was there at 18:54, no new line of attack.
- 19:03-19:14 Steps 34, 35 of `PCP-NOTES.md`: a proof plan for the one who continues (question (U*): one family bad for all K at once), and a short lemma on robust null families in spaces with the CPCP (jump lemma). No claims.
- 19:08 Part C of `audit-PCP-3/REMARKS.md` checked line by line (radii, X_{n+1} in X_n, property (1), rank argument): correct. So Section 8 of `PCP-PARTIAL-3-v2.md` stays as it is.
- 19:09 `PCP-PARTIAL-4.md` re-read once completely: no error found. List of excluded candidates completed.
- 19:10-19:15 NOTE.md rewritten. Then closing report to the coordinator.
- 19:15 Closing report sent to the coordinator. Work on P003 stopped. PCP-PARTIAL-3-v2.md, PCP-PARTIAL-4.md, PCP-PARTIAL-5.md are final (hashes in NOTE.md).
