# AUDIT-BETTING, target P035 (by-product): the "betting method"

Audited texts (frozen copies in `audit-betting/`, sha256):
- `MODEL-2-frozen-1845.md` 478288f89c223766fa6279744b84d9307b9e20f79b786a23a6c9a3754bad38d7
- `DISC-frozen-1845.md` 64889ece8c33b3e17e6e964bf9251ea15b3f1b8b8a7ee5612b8f48062f7bafce
- `LOCAL-FORM-frozen-1845.md` 550809f244d96597e559bb18e3c6479f8587c95aa8c3cf847b223fa078f86cc1 (Sections 1 and 2 only)

Auditor: another AI agent, independent of the author (same auditor as for `AUDIT.md`). `LOG.md` (part after 16:44), `NOTE.md` and `MODEL.md` were read only after the first verdict had been sent. `BLIND-BETTING.md` (another agent, 19:00) was not read.
State: FINAL, 22 Dec 2026. First verdict 19:10 UTC, after three complete readings with my own derivation of every step. Afterwards: comparison with the author's log (Section 10), two more preprints. The verdict did not change.

## 0. Result in short

| Statement | Verdict |
|---|---|
| LOCAL-FORM, Lemma 1, definition of (L), Steps 1 and 2 | VALID |
| MODEL-2, Lemmas 4, 5, 6 and Theorem 1 | VALID |
| MODEL-2, Corollary 2 (l_inf-sums) | VALID |
| MODEL-2, Corollary 3 (Lip_0 of the limits of diamond and Laakso graphs) | VALID; five half sentences should be added |
| MODEL-2, remark 7.3 | one half sentence is FALSE (topological dimension); it is not used |
| DISC, Theorem 1 | VALID WITH A MINOR FIX (right-continuous filtration) |
| DISC, Corollary 2 (A(D)^** and H^inf(D)) | VALID; the result is known (Bourgain 1984), as the text says |
| DISC, Proposition 3 (ball) | VALID, stated correctly; for d >= 2 it is weaker than the DPP of H^inf(B_d), as the text says |
| DISC, 3.2 (lexicographic half plane) | result right, proof only sketched; NOT to be announced as new |
| DISC, 3.3 (bidisc) | VALID as a sufficient condition; it decides nothing |

OVERALL: VALID WITH MINOR FIXES. No serious error and no gap in a main statement was found. No case d >= 2 of P035 is decided, and the texts say so.
NOVELTY: Theorem 1 and Corollaries 2, 3 of MODEL-2 were not found in the literature (limited search). The results of DISC for the disc are known; only the proof seems to be new.

## 1. Claims as stated

LOCAL-FORM: property (L)_E: for all moduli F, G and delta > 0 there is N such that E contains no (F,G,delta)-system of length N. Step 1: (L)_E implies the DPP of E^**. Step 2: the DPP of l_inf(N;E) implies (L)_E.
MODEL-2, Theorem 1: for all F, G, delta, C_0 there is N such that no space M(T,W) (scalar functions on a finite forest, increments in given linear spaces W_Q, overshoot constant C_0) contains an (F,G,delta)-system of length N.
MODEL-2, Corollary 2: l_inf-sums of such spaces with a common C_0 have the DPP. Corollary 3: Lip_0(V) has the DPP, V = union of the graphs H_K, e.g. diamond and Laakso graphs.
DISC, Theorem 1: the same scheme for continuous martingales X_x(t) and the space H_Gamma. Corollary 2: A(D) has (L); A(D)^** and H^inf(D) have the DPP. Proposition 3: x_i -> 0 weakly in H^inf(B_d), y_i -> 0 weakly in V^* imply <x_i,y_i> -> 0.

## 2. Does it answer the sheet's question?

No. The sheet asks for the DPP of the biduals (and weak completeness of the duals) of A(B_d), A(D^d), C^(k)(T^d), and says "No case d >= 2 is decided". The spaces of MODEL-2 are other spaces. DISC treats d = 1 (known) and, for d >= 2, a weaker statement and a sufficient condition.
All three texts say this clearly. The sheet must keep "No case d >= 2 is decided".

## 3. Step-by-step check

### 3.1 LOCAL-FORM, Sections 1 and 2

| No. | Step | Result | Comment |
|---|---|---|---|
| 1 | Lemma 1(a) | OK | Weak* cluster point; "> 1/m" and ">= 1/m" are treated correctly. |
| 2 | Lemma 1(b) | OK | A finite subset of S is realized by a point of D (open condition). Then dominated convergence in C(K), K the weak* closure of D. |
| 3 | Step 1 | OK | Local reflexivity first for E^*, then for E; both T and S are divided by 2, hence the factor 1/4. The functional x -> <Sx,u>/2 is extended to B_{E^***}. |
| 4 | Step 2 | OK | Both norming sets are admissible in Lemma 1(b). |

### 3.2 MODEL-2

| No. | Step | Result | Comment |
|---|---|---|---|
| 5 | \|x(Q)\| <= \|\|x\|\| | OK | |
| 6 | Overshoot constant for finitely many W_Q | OK | A linear right inverse of the restriction. |
| 7 | Lemma 4 | OK | See place 1 below. |
| 8 | Lemma 5 | OK | See place 1. |
| 9 | Parameters, (3.1), total stake <= epsilon | OK | See place 2. |
| 10 | End of the work at a node | OK | Between two applications of (c) at most one of (a), (b) applies; (c) enlarges O. |
| 11 | F is in M(T,W) | OK | b and the c_i are the same for all children of Q, w* is in W_Q, W_Q is linear. |
| 12 | (4.1), (4.2), (4.3) | OK | Complex case: c_i p = s_i \|p\| D/\|D\| and s_i \|p\| <= epsilon < \|D\|. |
| 13 | (4.4) | OK | Each opening is counted with its own closing, also if a label is opened again. |
| 14 | \|F\| <= C | OK | Half a sentence is missing, see F4. |
| 15 | Lemma 6 | OK | See place 4. |
| 16 | Proof of Theorem 1 | OK | (2C+6) epsilon <= delta/8, then Markov: 1/4. F_J/C is an admissible test function because it is in the unit ball. |
| 17 | Corollary 2 | OK | The c_0-sum of finite-dimensional spaces has the l_inf-sum as bidual, for every index set. The restriction to a finite B is correct in both directions. |
| 18 | Corollary 3 | OK | See place 5. |
| 19 | Remarks 7.1, 7.2, 7.4 | OK | |
| 20 | Remark 7.3 | ERROR (minor) | See F1. |

### 3.3 DISC

| No. | Step | Result | Comment |
|---|---|---|---|
| 21 | Setting; X is contained in H_Gamma | OK | int x g dm = X_x(0) E G(0) = 0. |
| 22 | (3.1) at all times | OK | Fixed t, rational t, all t. For finitely many x the norm condition holds automatically, because X_x(t) = E[x(Z) \| F_t]. |
| 23 | Discretization | OK | sum over J of the increments <= q/N <= 1. |
| 24 | \|F(n)\| <= C and Lemma 6 path by path | OK | Both proofs use one path only. |
| 25 | E[F_J g(Z)] = 0 | OK after F2 | Needs a right-continuous version of G. |
| 26 | u_J in H_Gamma, END | OK | Fubini over a finite set of J. |
| 27 | Example: H_Gamma is contained in H^inf(D) | OK | |
| 28 | Corollary 2 | OK | h_i = Poisson integral of v_i, \|\|h_i\|\|_1 <= 1; u_s is in A(D). |
| 29 | Proposition 3 | OK | V = (L^1/H^1_0)^*; local reflexivity for Y_1; f -> f_r is a contraction, so (x_i)_r is F-null. |
| 30 | 3.2 | OK after F3 | |
| 31 | 3.3 | OK | HM: E[F G] = EF EG for two conformal martingales of the same Brownian motion. So the conditional expectation maps Y into H^inf(D^2). A(D^2)^**: by the audited Corollary of `CONSTRUCTOR.md`. |
| 32 | 3.4 | OK (remark) | Explicit example in `check_curl.py`: d = 2, F = h(B_s) M (B_T - B_s), M = diag(1,-1), h(y) = y_1 y_2: E[F \| B_T] has curl different from 0. (F is unbounded there; the remark claims no more.) |

### 3.4 Answers to the places of attack

1. LEMMAS 4, 5. Yes: sigma{A : i in A} >= gamma holds for ALL i >= i_0 after the limit. For fixed i the inequality holds for all r >= i - i_0, and {A : i in A} is open and closed. Only the admissibility of one single family is used (F_{m_j} for Lemma 4, G_{m'} for Lemma 5), nothing about the modulus as a whole.
   In Lemma 5 the inequality P(k in A_q) >= 3/4 holds for all q >= k and passes to the limit; the events "{i_k : k in A, k <= m} is in G" are open and closed and have probability 1 by heredity; the i_k are different because the I_j are disjoint.
2. PARAMETERS. Order: (F,G,delta,C_0) -> T_0, C, epsilon -> kappa_j, rho_j, S_j, gamma_j -> m_j -> (I_j,pi_j) for all j -> m' -> q -> N = max I_q. No choice depends on the tree or on the system. (3.1) holds at every node, because x -> x(Q) has norm <= 1 and 1/m_j < kappa_j/2.
3. CONSTRUCTION. All claims are right, also for complex scalars and for several labels at the same time.
4. LEMMA 6. pi_j(B_j) <= rho_j + gamma_j <= 2 rho_j. After time t there are at most three phases. The sum of the g_i is at most epsilon + 3(T_0+3+epsilon) < 3T_0+14, and 3T_0+14 is exactly the lower bound for Lambda. t = n is impossible, because Lambda is not empty. A large x_l does no harm: |S| <= 1 + epsilon <= 3/2 < 2, so (a) can apply only because of |V| > 4.
5. COROLLARY 3. The orientation is well defined (distance from s). p > 0, since every edge lies on a geodesic. The isometry holds. The restrictions are compatible, the common base point is s, and the ultrafilter limit gives a left inverse of norm 1. The DPP of the l_inf-sum follows from Corollary 2, which uses Step 1.
6. DISC. See rows 21-31. H^inf(D) is complemented in A(D)^** by phi -> (z -> phi(delta_z)); a right inverse of norm 1 is f -> lim f_r along an ultrafilter. Proposition 3 is stated correctly.
7. NOVELTY. See Section 5.

## 4. Computations

I wrote all scripts myself; the texts contain no computation. Files in `audit-betting/`.

| Script | What | Result |
|---|---|---|
| `check_path.c` | Construction along one path with the exact parameters (epsilon = 1/8) and adversarial data that satisfy (3.1); C_0 = 1, 3, 10; up to 2.75*10^9 labels in one I_j; 7606 runs | No violation of \|F\| <= C, \|G\| <= T_0+1, \|P\| <= epsilon, stake <= epsilon. Largest \|F\|: 8.4 (C = 11), 12.1 (C = 17), 32.2 (C = 38). Largest \|F - x_l\| at the leaf: 0.232, allowed 4 epsilon = 0.5. |
| the same, control | the event of Lemma 6 is violated (J exhausts its labels) | more than 99% of 60000 runs have an error > 4 epsilon. So the choice of J is needed. The bound \|F\| <= C still holds. |
| `check_tree.py` | Diamond, Laakso and a third graph: best overshoot constants 1, 3, 5 (linear programs); isometry H_{K-1} in H_K; Lip(f) = max \|x(e)\|; the whole construction on trees with up to 32760 nodes, real and complex | Increments in W_H up to 10^-14; \|F\| <= 4.03 <= C. |
| `check_nested.c` | A genuine martingale system on a binary tree where \|S\| > 2 occurs for EVERY J (relaxed parameters) | with bets \|F_J - x_l\| <= 1/2 for 2910 of 3000 and 1998 of 2000 random J; without bets for none. So the bets are essential. |
| `check_disc.c` | Brownian motion in the disc, x_i = z^i, J = {1,2,3} | 1.6 million paths: \|E F_J Z^k\| <= 0.0015 for k = 1,...,6 (standard error 0.0012), although \|S\| > 2 on a third of the paths. Control with a truncation that is not analytic: 0.069. |
| `check_curl.py` | remark 3.4 | see row 32 |

## 5. Literature check (limited search: arXiv, Hexagon, journals, open files; "read" = the relevant pages were read)

DISC, disc case: KNOWN.
- J. Bourgain, Acta Math. 152 (1984), Corollary 5.4: H^inf and its duals have the DPP; proof by ultraproducts (read). M. Contreras, S. Diaz, Proc. AMS 124 (1996): C(K,X) has the DPP for X = A, H^inf and their even duals (read).
- I did not find an earlier probabilistic proof. P. F. X. Mueller, Pacific J. Math. 169 (1995), gives a probabilistic construction of Bourgain's analytic partition of unity, without the DPP. Pelczynski's CBMS notes and Wojtaszczyk's book were not accessible. So write "another proof", not "the first probabilistic proof".

DISC, 3.2: do not claim as new.
- P. Wojtaszczyk, Studia Math. 64 (1979), 105-116, Theorem 1.4 (read), with J. Chaumat: for every weak* Dirichlet algebra the predual of H^inf(mu) has the DPP and is weakly sequentially complete. The lexicographic algebra is such an algebra. The step to H^inf(mu) itself is very likely within reach of Bourgain's argument. I found no explicit statement.

MODEL-2: NOT FOUND in the literature.
- Closest result: J. Pham, arXiv:2611.29017 (21 Nov 2026, read completely): the L^1 space of martingales on a homogeneous tree with differences in W has the DPP if and only if W is spanned by rank-one matrices; so always for scalars. Nothing on L^inf or on duals. Theorem 1 is the L^inf counterpart for scalars and must be compared with this paper in a note.
- Context: J. M. F. Castillo, M. Gonzalez, Acta Univ. Carolin. Math. Phys. 35 (1994), no. 2, p. 7, Question 1(a) (read): for finite-dimensional X_n, find conditions implying that l_inf(X_n) has the DPP; "this is a difficult question". Corollary 2 is a sufficient condition of this kind. I did not find a later answer that covers it.
- S. J. Dilworth, D. Kutzarova, M. I. Ostrovskii, Canad. J. Math. 72 (2020) (read): Lip_0 of the binary diamond graph D_n is isometric to the span of h_0 and the ODD levels of the Haar system in L^inf (Lemma 6.1, proof of Theorem 6.5); projections onto it have norm >= (2n+1)/3. The same authors, arXiv:2007.07949, Theorem 16: the projection constants of Lip_0 of the Laakso graphs tend to infinity. Since Lip_0(H_K) is 1-complemented in Lip_0(V) (extend f affinely along the edges), Lip_0(V) is not injective in these two cases, so it is not isomorphic to L^inf, and Corollary 3 is not trivial.
- T. Speckhofer, arXiv:2609.16735 (v2, 25 Nov 2026): the even (odd) Haar levels in L^1 do not span a copy of L^1. No statement on the DPP or on L^inf.
- S. J. Dilworth, D. Kutzarova, M. I. Ostrovskii, T. Speckhofer, arXiv:2609.31542 (25 Sep 2026; the authors state that the proofs were generated by an AI model and checked by them): for every set A of dyadic intervals L_1/[h_I : I in A] has cotype 2. The same authors with W. B. Johnson, arXiv:2612.21110 (13 Dec 2026): the free spaces of the Laakso graphs, and of all graphs with the "equal-path condition", have cotype 2 uniformly. These are the preduals of our spaces. No statement on the DPP in either paper (full texts searched). A note must quote both.
- Lipschitz-free spaces: F. Mason, arXiv:2609.28842 (F(M) for M in R^n has the DPP); R. J. Aliaga, C. Nous, C. Petitjean, A. Prochazka, arXiv:2004.14250, Corollary 2.10 (compact reduction for the DPP of F(M)); T. Kania, J. Kakol, arXiv:2610.36194 (property (K) of F(M)); all three only on F(M), not on Lip_0(M); S. Hamad, hexagon:2612.05193v1 (21 Dec 2026, read completely; AI-generated, not checked by a human): criterion for the DPP of F(X); a compact K in L_1 with F(K) containing a complemented l_2; Z. Silber, arXiv:2612.20229. None treats Lip_0 of the diamond or Laakso graphs. No conflict with Corollary 3.
- Trivial cases, for comparison (from memory): trees (Lip_0 = L^inf) and snowflakes (Lip_0 isomorphic to l_inf).

SANITY CHECKS. (i) The hypothesis "common overshoot constant" cannot simply be dropped: with one root and W_Q a copy of l_2^k in l_inf^n, the l_inf-sum contains a complemented l_2 and fails the DPP. (ii) For vector-valued increments the method stops; there the L^1 version of the statement is false in general (Pham). (iii) Lip_0(M) does not have the DPP for all M (Hamad; from memory already M = l_2).

## 6. Errors and required changes

No serious error. F1-F5 are required before publication; R1-R4 are recommendations.

| No. | Place | Severity | What | Repair |
|---|---|---|---|---|
| F1 | MODEL-2, 7.3 (line 122) | minor, FALSE, not used | "not 1-dimensional in the topological or metric sense". The completion of V has topological dimension 1: it contains an arc, and it has 1-Lipschitz maps with fibres of diameter <= 2 L^{-K} onto the graphs H_K. (For such inverse limits also J. Cheeger, B. Kleiner, arXiv:1312.5227, Corollary 2.16.) | "of topological dimension 1, but of larger Hausdorff dimension: log 4/log 2 = 2 for the diamond graphs, log 6/log 4 for the Laakso graphs" |
| F2 | DISC, line 46 | minor, incomplete argument in the general Theorem 1; the examples are not affected | "Take right-continuous versions of G": such a version need not exist if (F_t) is not right-continuous. | Pass to the usual augmentation (F_{t+} and null sets). The X_x stay martingales; if X_x G is a martingale for (F_t), then the same holds for the right limits. So Gamma does not become smaller and H_Gamma does not become larger. Or assume the usual conditions in the setting. |
| F3 | DISC, 3.2 (lines 65-66) | minor, sketch | "The same proof as for Corollary 2" is not literally possible. | X must be the lexicographic algebra itself, not A(D^2). X_x(t) = x_0(B^1_t) first (x_0 = mean of x over the second variable), then x(xi_1,B^2_t). The dilation f_r is replaced by the convolution with a Fejer kernel on T^2. Add the sources of Section 5. |
| F4 | MODEL-2, line 83 | minor, half a sentence | Why does the phase with b = 0 start with \|G\| <= T_0 + epsilon? | "(a) can apply only directly after (cl), because (c) in the mode b = 1 decreases \|V\| and does not change S." |
| F5 | MODEL-2, Corollary 3 | minor, presentation | Five points are used silently. | (i) In the copy that replaces e, s is put at e^- and t at e^+; (ii) H has no isolated vertices; (iii) H_K is isometrically contained in H_{K+1}, because dist(s,t) = 1; (iv) the common base point is s; (v) Lip_0(V) = Lip_0 of the completion. |
| R1 | MODEL-2, 7.3 | recommendation | "We did not search the literature" | Replace by the comparison with Pham, Dilworth-Kutzarova-Ostrovskii, Castillo-Gonzalez, Speckhofer (Section 5). |
| R2 | MODEL-2 | recommendation | A simpler main example with the same proof (C_0 = 1): for EVERY set A of dyadic intervals the space {f in L^inf[0,1] : int f h_I = 0 for I not in A} has the DPP, and so has its predual L^1/[h_I : I not in A]. | The space is 1-complemented in the l_inf-sum of its finite parts (conditional expectations; weak* limit along an ultrafilter). The binary diamond graphs are the case A = odd levels. I checked this argument. The predual is the space whose cotype is studied in arXiv:2609.31542. |
| R3 | MODEL-2, LOCAL-FORM | recommendation | (L) in the usual language: (L)_E holds if and only if the ultrapowers of E along free ultrafilters on N have the DPP. | Same proofs as Steps 1 and 2 (after a harmless change of the moduli), with the local duality of ultrapowers (S. Heinrich, J. reine angew. Math. 313 (1980), Theorem 7.3, seen only as quoted by others). So Theorem 1 says: ultraproducts of spaces M(T,W) with a common C_0 have the DPP. Bourgain states a result in this form (Proc. AMS 81 (1981), Theorem 5). Moreover (L)_E implies (L) for E^** (same proof as Step 1: local reflexivity for E^* and for E, finite systems, constants 1/2). So ALL duals of E have the DPP, and Corollaries 2 and 3 hold for all duals of the spaces named there. |
| R4 | DISC, 3.3 | recommendation | By the same proof the space HM (one time parameter) has the DPP. | Do not claim novelty: Carne (J. Funct. Anal. 45 (1982)) shows that the algebra of bounded holomorphic martingales is log-modular. |

Consequence of Corollary 3 that may be mentioned: the Lipschitz-free space F(V) has the DPP (it is the predual of Lip_0(V)). It is not a Schur space, because the completion of V contains an isometric copy of [0,1], so F(V) contains L_1.

## 7. Verdict

VALID WITH MINOR FIXES (F1-F5). No serious error. The by-product does not decide any case of P035.
Worth a short note: MODEL-2 (Theorem 1, Corollaries 2 and 3, preferably with R2 as the first example). DISC only as a section "another proof of a theorem of Bourgain".

## 8. Public sentence that I accept

"Remark (related spaces; no case of the question is decided). (a) l_inf-sums of spaces of scalar functions on finite trees, whose increments lie in given linear spaces with a common overshoot constant, have the Dunford-Pettis property. In particular Lip_0(V) has it if V is the union of the diamond graphs or of the Laakso graphs. We did not find this in the literature (limited search); the closest result is Pham's theorem on L^1 spaces of such martingales (arXiv:2611.29017).
(b) The same argument with Brownian motion gives another proof of Bourgain's theorem (Acta Math. 152 (1984), Corollary 5.4) that H^inf(D) has the Dunford-Pettis property. For d >= 2 it gives only a weaker statement, not the Dunford-Pettis property of H^inf(B_d) or H^inf(D^d). The proofs are AI-generated and were audited by another AI agent. They are not refereed, and no human has checked them."

Alternative wording of (a), easier to read, so I recommend it for the sheet (its first half is R2, which I checked, but which is not in the frozen text; the note must contain it): "(a) For every set A of dyadic intervals the space of all f in L^inf[0,1] whose Haar coefficients vanish outside A has the Dunford-Pettis property. So has Lip_0(V) if V is the union of the diamond graphs or of the Laakso graphs."

The author's draft of 19:11 UTC (`SHEET-TEXT.md`, SECOND REMARK) says more: F(V), Lip_0(V) and all further duals; L_1/Y and all its duals for the closed span Y of an arbitrary set of Haar functions; another proof for H^inf(D) and all its duals. By my checks (Corollary 3, R2, R3) these statements are right. I accept the draft with three changes:
(i) title "related examples and another proof for d = 1; no case of the question" instead of "new examples and a new proof for d = 1"; (ii) add "We did not find the examples in the literature (limited search)" and quote Pham, arXiv:2611.29017; (iii) the sentence on the audit only after the note itself has been audited.

## 9. Forbidden sentences

- "Progress on P035", "partial answer to P035", "a case d >= 2 is settled".
- "H^inf(B_d) or H^inf(D^2) has the DPP", "Lip(R^d) or W^{1,inf}(T^d) has the DPP for d >= 2", "Lip_0(M) has the DPP for every M" (false).
- "New theorem on H^inf(D)", "first probabilistic proof".
- "New result for the lexicographic algebra / for log-modular or weak* Dirichlet algebras".
- "The spaces V are not topologically 1-dimensional" (false).
- "We answer Question 1 of Castillo and Gonzalez" (it is one sufficient condition).
- "Proved" or "verified" without the words "AI-generated, not refereed"; any novelty claim without "limited search".

## 10. Comparison with `LOG.md`, `NOTE.md`, `MODEL.md` (read after the first verdict)

- The log (17:53, 18:01, 18:16, 18:20) contains earlier forms of the same proof. It names no doubt about the audited statements that the frozen texts leave open. The files `MODEL-2.md`, `DISC.md`, `LOCAL-FORM.md` are identical with the frozen copies.
- MODEL-2, line 5 (Theorem M of `MODEL.md` is contained in Theorem 1): correct. Y_K is a space M(T,W) with W_Q = {(a,-a)} and W_Q = {0} on alternate levels, C_0 = 1, without the constants; (L0) is (L) for the moduli F_m = {A : |A| <= M(m)}. I did not audit the separate proof in `MODEL.md`; it is no longer needed.
- `NOTE.md`, 3.1 (H^inf(D) is complemented in A(D)^**), used in DISC, Corollary 2: correct. `NOTE.md`, 3.5 describes DISC correctly.
- Literature: the log has the same main sources. I took arXiv:2609.31542 and arXiv:2612.21110 from it. Missing in the log: Castillo-Gonzalez 1994 (Question 1(a)), Speckhofer arXiv:2609.16735, Contreras-Diaz 1996, Cheeger-Kleiner arXiv:1312.5227 (for F1).
- Log 18:43, last lines: for all graphs with the equal-path condition "the method of DISC.md gives (L) without overshoot constants". This is NOT in the audited texts. I checked it, and it is right. The argument:
  (1) By arXiv:2612.21110, Lemma 3.2, such a graph G is built from single edges by series and parallel compositions. Let x(G') be the slope of f between the two end points of a part G'. Then Lip_0(G) is a space M(T,W) on a binary tree. Parallel composition: both parts have the slope of the whole, W_Q = {0}. Series composition of parts of lengths L_1, L_2: the increments are (c p_2, -c p_1) with p_i = L_i/(L_1+L_2).
  (2) Choose the leaf Z by a random descent. At a parallel node toss a coin. At a series node run a real Brownian motion beta from 0 to the exit from (-p_1,p_2), put X_x = x(Q) + c_x beta, and go to part 1 if beta ends at p_2 (this has probability p_1), otherwise to part 2. So all X_x have continuous paths.
  (3) If g is orthogonal to M(T,W), then E[g(Z) | F_t] is constant during each series step, and the X_x are constant during each parallel step. So X_x G is a martingale, g is in Gamma, and H_Gamma = M(T,W). DISC, Theorem 1 gives N independent of G.
  (4) A finite l_inf-sum of such spaces Lip_0(G_a) is Lip_0 of the series composition of the G_a. So the proof of MODEL-2, Corollary 2 gives the DPP of the l_inf-sum of the Lip_0(G_a) for EVERY family of such graphs, and of Lip_0(V) for every increasing union V of such graphs (isometric inclusions).
  The same argument gives R2 for all binary trees with arbitrary transition probabilities. It does not contain MODEL-2, Corollary 3, because there H need not be a series-parallel graph (third graph in `check_tree.py`). If a note uses this, it needs a written proof; I checked only the argument above.
- Log 19:11: a first version of the note exists (outside the repository). I did not read it. By the log it contains statements that are not in the frozen texts: Haar quotients (R2), all duals (R3), binary trees without overshoot constant and equal-path graphs (preceding item), infinite trees, a diamond graph with countable branching. For the first three I checked the arguments given here, not the text of the note; the last two I did not check. So the note needs its own audit. F1-F5 and the forbidden sentences apply to it as well.
