# AUDIT-PCP-3 — hostile audit of `PCP-PARTIAL-3.md`

Hostile auditor, 22 December 2026. AI-generated. No human has checked this report.
Audited file: `basis-rnp/PCP-PARTIAL-3.md`, 163 lines, sha256 `104e32dfe7cf5d3d3d9cdb9d795ee97a71eb5c7c41d0a5234baa1efc0e8d83e5` (frozen copy in `audit-PCP-3/`).
STATE: final.

## 0. Short result

**Verdict: VALID WITH MINOR FIXES.** I read all proofs several times line by line, the last time after this report was written. I found no gap. The fixes are about credits and wording. No formula changes.

The three most serious issues:

1. **Corollary 5 is not new.** It follows at once from Theorem 2.4 of G. López Pérez and J. A. Soler Arias, *The point of continuity property in Banach spaces not containing ℓ_1*, Israel J. Math. 191 (2012), 347–361. That theorem is about closed bounded *sets* without ℓ_1-sequences. Theorem 4 (i) follows from it, too. Also the method (a tree of points, one new vector at a time, Rosenthal and Bourgain–Fremlin–Talagrand) is the known one.
2. **Theorem 4 (ii) is weaker than what the classical method gives.** Section 7 has a proof of 15 lines that gives *infinite* ℓ_1-sequences with a constant that does not depend on the neighbourhood. It needs neither the game, nor Lemma H, nor Proposition 8 with the Elton–Pajor theorem. So Theorem 4 is no evidence for the strength of the game.
3. **Missing credits and small wording points:** Deville–Matheron (2007) for a characterization of the PCP by a game with finite-codimensional subspaces, Bossard–López (1998) for the ordinal index, Bourgain (1979) for finite k-null sets, Girardi–Johnson for "one round with property (3)"; real-valued functions in the quoted Theorem 3F; the space {0} in Lemma 7; where determinacy is needed.

**Corollary 5 deserves no sentence as a result of this project**, neither on the sheet P003 nor in the note on the CCP. As a known result it may be quoted on the sheet, and one sentence of the paper P003 should be made precise. The exact sentences are in Section 8.

As far as I know, these parts are new: Theorem 1 (the common form of Theorems Q and Q' and of Proposition 5 of Girardi and Johnson), Theorem 2, Corollary 3 (a) and (c), Theorem 6, Proposition 8.

## 1. Claim as stated

X is a *counterexample* if X fails the PCP, but all subspaces of X with a Schauder basis have it. The text claims:

- Theorem 1: if player II wins the game 𝔾_C(A,y,k,η) for all y in a δ-bad set A and all k, η, then X has a subspace with a basis (constant ≤ 2+16000C) that fails the PCP.
- Theorem 2: in a counterexample player I wins 𝔾_C(A,y,k,η) for some k, η, for a weakly dense set of y in A.
- Corollary 3: at such y (a) the k-null families near y do not lie in subspaces of bounded dimension, (b) y is not reached by iterated weak limits of sequences from {x∈A: ‖x−y‖>δ/2}, (c) the k-null families do not lie in finite-dimensional spaces that embed everywhere.
- Theorem 4: ℓ_1-sequences (i) and ℓ_1^m-systems with uniform constant (ii) in every weak neighbourhood. Corollary 5: bad sets without ℓ_1-sequences are harmless.
- Theorem 6: for separable X the ranks of the attempts to build a bad set in [e], e a basic sequence with constant ≤ K, are bounded by one countable ordinal.
- Proposition 8: a finite statement on k'-null sets without small k-null subsets.

## 2. Does it answer the question?

No, and the text says so in its first lines. It gives necessary conditions for a counterexample to the PCP version of P003. The PCP version stays open. No sentence of the text claims more than is proved.

## 3. Step-by-step check

| No. | Step | Result |
|---|---|---|
| 1 | (F1)–(F3) | OK. (F1) is weak* compactness of (B_{X*})^k. |
| 2 | (F4) | OK for nonempty B. Say "nonempty" (fix O5). |
| 3 | Rules of the game. Player II always has a legal move ({0}). | OK |
| 4 | "One round with (2) is Theorem Q, one round with (1) is Theorem Q'" | OK. Also: one round with (3) is Proposition 5 of Girardi–Johnson. |
| 5 | Lemma 7, order of the choices | OK, see 4.2 |
| 6 | Theorem 1: errors ε_n, basis, bad set in Y | OK. ∏(1+2^{−i−1}) < 1.59 < 2; ‖u_p‖ ≤ 4‖x‖; 2+4·4000C = 2+16000C; Σε_n = min(δ,1)/64; ‖w'‖ ≥ δ/2−δ/128 ≥ δ/4; the pair (t,k) comes in late steps when k is large, so ε_{n+1} < θ/2 there. |
| 7 | Theorem 2, determinacy | OK, see 4.1 |
| 8 | Theorem 2, density | OK. For w∈M we have \|φ_j(w)\| < η' ≤ θ, because w is η'-close to a vector that all φ_j annihilate. The game for A' has the same δ and the same legal moves. |
| 9 | Theorem 2, the functionals | OK. The sets M_i increase, (F1) and (F2) do the rest. |
| 10 | Corollary 3 (a) | OK. w→w' is linear, so dim E_1 ≤ n; ‖w−w'‖ < η. |
| 11 | Corollary 3 (b) | OK, see 4.3 |
| 12 | Corollary 3 (c) | OK |
| 13 | Theorem 4 (i): A' is δ-bad, countable bad set B is δ/2-bad, X_1 is again a counterexample | OK |
| 14 | Theorem 4 (i): Rosenthal, Bourgain–Fremlin–Talagrand | OK, see 4.4. Complex scalars: one more line is needed (fix R3). |
| 15 | Corollary 5 | OK (but known) |
| 16 | Proposition 8, Case 1 | OK. For every outcome some f_l has (1/n)Σ\|f_l(ξ_j)\| ≥ 1/k² = 2b; the mean is ≤ b; b ≤ 2·2·E‖(1/n)Σε_jξ_j‖. |
| 17 | Proposition 8, Case 2 | OK, see 4.5 |
| 18 | Theorem 4 (ii): scaling, real and complex case | OK. In the complex case 2k real functionals and the bound 1/(2k) are right, because 1/(√2 k) ≥ 1/(2k). |
| 19 | Section 5 | OK |
| 20 | Theorem 6: definition of T(e,δ) (j_n ≤ n, every S_i is nonempty) | OK |
| 21 | (T1), (T2) | OK. A 2k-null set changes by less than 1/(2k), so the new set is k-null; ‖e(q)‖ ≤ 1/2+1/64; the points y_i belong to positions, so equal q do no harm. |
| 22 | (T3), boundedness | OK, see 4.6 |
| 23 | "Known necessary conditions", Remarks 2–4 | OK |

## 4. The points that the coordinator and the author asked about

### 4.1 Determinacy

- The set of the plays that player II wins is **open**: a win happens in a finite round. The set of the plays that player I wins is closed.
- Gale–Stewart is enough. It holds for open games with arbitrary sets of moves. The rules may depend on the position. The moves here are sets, not proper classes.
- The proof of Gale–Stewart uses the axiom of choice: player I chooses one move at each of the uncountably many positions where player II has no winning strategy. Nothing depends on countably many choices, and separability is not needed.
- **Where it is needed:** only to say that player I *has* a winning strategy, and for the statement about his plays (all moves near Z are killed by k functionals). Corollary 3 and Theorem 4 need only "for a weakly dense set of y there are k, η such that player II has no winning strategy". This follows from Theorem 1 by contraposition; for the density player II herself replaces the choice V_i by V_i ∩ ⋂ ker φ_j.

### 4.2 Lemma 7

The order is right. The number n_i is announced before V' is chosen. The spaces E(V^1), E(V^2), … are the answers of the same strategy *at the same position*, so they are hypothetical answers, and only one of them is played.
In every case E is really the answer to V': in case (3) V' = V^r and Ẽ = E(V^r); in case (2) V' = V^r and F = E(V^r); in case (1) V' = V^{r(0)} and F = E(V^{r(0)}).
Hypotheses of Lemma H in case (1): F = E(V^{r(0)}) is normed up to 2 by Φ_{r(0)}, which vanishes on X_0 = V^{r(0)+1}. For i > p the vector j_ix_i is in V^{r(i)} ⊂ V^{r(p)+1}, so Φ_{r(p)} vanishes on it, and Φ_{r(p)} norms E(V^1)+…+E(V^{r(p)}), which contains j_1F+…+j_pF. This is (ii). Banach–Mazur distance < 2 gives (i) with C = 2, so the constant is 4000. The space G is in X_0 ⊂ V'.
In case (2) the remark after Lemma H gives the maps j_i with values in X_0. The constant is 2000C.
The case E(V^r) = {0} is in case (3).

### 4.3 The strategy in Corollary 3 (b)

- S_0 ⊂ R: for z∈S_0 the set contains 0 = z−z. Right.
- Every stage is finite, because player II follows a winning strategy. If no stage were the last one, then infinitely many differences z_{j_s}−z would form a weakly null sequence. A weakly null sequence is 2k'-null, and by (F1) finitely many terms are 2k'-null. So the play ends. This is a correct strategy: the end depends on the play, but it always comes.
- At the end: s' is chosen for f_1,…,f_{k'} with bound 1/(2k'), then x for the same functionals with bound 1/(2k'). Sum < 1/k'. Distances: η'/2 (first round of the stage) + η'/2 (rest of the stage) = η'. The sum of the spaces of stage s' is part of the sum of all spaces. Right.
- R is closed under weak limits of sequences, so S ⊂ R. For y∈R player II wins 𝔾(y,k,η) = 𝔾_C(A,y,k,η) for all k, η. Contradiction for y∈A_C.
- *Remark:* in this strategy all spaces have dimension ≤ 1. So they have property (3) with C = 1, and Theorem 1 for such strategies needs no Lemma H. So Corollary 3 (b), Theorem 4 (i) and Corollary 5 are independent of Lemma H.

### 4.4 Rosenthal's theorem for sets that are not weakly closed

No problem. Rosenthal's theorem needs only a bounded sequence. The limits of the weakly Cauchy subsequences need not be in X_1. They are functions of the first Baire class on L = (B_{X_1*},w*), and this is what "relatively countably compact in B_1(L)" needs. I checked Theorem 3F and Definition 3A in the text of the paper of Bourgain, Fremlin and Talagrand (Amer. J. Math. 100 (1978), 845–886): B_1(L) is angelic for Polish L, so every point of B_1(L) in the closure of S_0 is the limit of a sequence in S_0. The point z is in B_1(L). Pointwise convergence on L is weak convergence. Right.
The theorem is about real-valued functions. For complex scalars use f → Re f(x); see fix R3.

### 4.5 Elton–Pajor and Case 2 of Proposition 8

- The theorem is used three times, always for real spaces and vectors of norm ≤ 1: for w_1,…,w_n in X, for g_1,…,g_N in ℓ_∞(W), and for u_1,…,u_{m'} in X. The statement in the text is the usual one (Elton 1983 real, Pajor 1985 complex; I compared it with S. Mendelson and R. Vershynin, arXiv:math/0201048, Introduction, and with D. Li and H. Queffélec, *Introduction to Banach Spaces: Analysis and Probability*, Vol. 2, Corollary VI.18 of the chapter on Gaussian processes).
- The chosen vectors are different from each other and not 0, because of the lower estimate.
- Separation: 𝒦 is compact and convex, [b,∞)^W is closed and convex, so there is a strict separation; the infimum over [b,∞)^W is finite only if λ ≥ 0. After normalization sup_f Σλ(w)|f(w)| < b. This contradicts Case 2. Right.
- k' ≥ max(N,2/b) gives for every outcome one w with |f_i(w)| < 1/k' ≤ b/2 for all i ≤ N. The mean is ≥ b. So the deviation is ≥ b/2, and symmetrization and contraction give E‖Σε_ig_i‖ ≥ (b/8)N. Right.
- The functional Σa_sg_s → κΣa_ss_l is well defined and has norm ≤ 1 by the lower estimate. Hahn–Banach gives τ^l. The equation E_uE_s f_s(Σ_l s_lu_l) = κm' is right, because s and (u_l) are independent. All f_s are in B_{X*}, so ‖Σs_lu_l‖ ≥ f_s(Σs_lu_l).
- The numbers n and k' depend only on k and m. Right.

### 4.6 The boundedness theorem (Theorem 6)

- For fixed s the set {e : s∈T(e,δ)} is Borel in the Polish space X^ℕ (X separable): finitely many closed conditions and finitely many conditions h(e) < 1/k with a continuous function h. So e → T(e,δ) is a Borel map into the closed set of the trees in 2^{𝓕^{<ℕ}}, and 𝓕 is countable.
- 𝔅_K is closed. Its image is an *analytic* set of trees, perhaps not Borel. This is enough: the boundedness theorem holds for analytic sets of well-founded trees on a countable set (Lusin–Sierpiński; Kechris, Theorem 31.2, number from memory).
- All these trees are well-founded only because X is a counterexample. This is used correctly. (T2) is not needed for the theorem; it shows that the criterion is meaningful.

## 5. Computations rerun

The text contains no computations. I wrote my own exact tests: `audit-PCP-3/checks.py`, output `checks_out.txt`, one core, 8 seconds, all passed.

| Test | Result |
|---|---|
| Constants of Theorem 1 | product 1.5895 < 2, sum of the errors < δ/64 |
| Case 1 of Proposition 8 on the set system (all n-subsets of M points), (M,n) = (19,2), (40,4), (100,6) | hypotheses true, mean norm ≥ bn/4 |
| Case 2 on balanced sign vectors, m' = 2, 3, 4 | the dual vectors exist (κ = 1), E_sf_s(Σs_lu_l) = m', (u_l) is an ℓ_1^{m'}-basis |
| The hypothesis of Proposition 8 is not empty: edges (e_u−e_v)/2 of a graph in ℓ_1; k-null ⟺ chromatic number > (k+1)^k | k = 1: all 1096 labelled graphs with 3, 4, 5 vertices; k = 2: K_9 and K_10 |
| c_0: k² unit vectors are killed by k functionals, k²+1 are not | k ≤ 5 |

*Does it prove too much?* I looked for known spaces that contradict the statements. c_0 has bad sets without ℓ_1-sequences and has a basis: no contradiction. In L_1 there are bad trees in which no child sequence converges weakly (`REMARKS.md`, part B): Theorem 4 says nothing about L_1, because L_1 has a basis. I found no contradiction.

## 6. Literature check

### 6.1 Corollary 5 is known

G. López Pérez and J. A. Soler Arias, Israel J. Math. 191 (2012), 347–361, **Theorem 2.4**. I know the paper only from the abstract and the review Zbl 1258.46006 (saved in `audit-B/refs/zbmath_reviews_basis.txt`). The review states the theorem, with the number 2.4 and with the basic sequence. The full proof is in the thesis of Soler Arias (Granada 2012, hdl 10481/21726), Teorema 2.4, which I read. Statement (translated):

> Let C be a nonempty closed bounded subset of a Banach space X that contains no sequence equivalent to the usual basis of ℓ_1. Then C fails the PCP if and only if there is a seminormalized weakly null tree (x_A), A∈ℕ^{<ω}, in X such that all sums Σ_{B≤A} x_B are in C. Moreover, the tree can be chosen to be a seminormalized basic sequence for some rearrangement.

*Corollary 5 follows.* Let A be δ-bad without ℓ_1-sequences and C its norm closure. If (c_l) in C satisfies ‖Σa_lc_l‖ ≥ cΣ|a_l|, choose x_l∈A with ‖x_l−c_l‖ < c/2; then (x_l) is an ℓ_1-sequence in A. So C contains no ℓ_1-sequence. C fails the PCP, because every nonempty relatively weakly open subset of C contains such a subset of A, so its diameter is > δ. The closed span of the tree has a Schauder basis and contains the sums Σ_{B≤A}x_B. Every sum is a weak limit of a sequence of sums that stay away from it. So the span fails the PCP.

For spaces without ℓ_1 this is Theorem IV.6 of Ghoussoub and Maurey (J. Funct. Anal. 78 (1988), 271–305). Bossard and López (1998, proof of Lemma 10) describe the construction on their pages 301–302: also there the points come from the given set, one new vector at a time.

### 6.2 Theorem 4 (i) follows from the same theorem

Let y∈A and let U be a weak neighbourhood of y with weak interior U_0. The set A' = {x∈A∩U_0 : ‖x−y‖ > δ/2} is δ-bad (as in the text). If A' contained no ℓ_1-sequence, then X would have a subspace with a basis that fails the PCP. So X would not be a counterexample.

### 6.3 Other works

- **J. Bourgain**, *Dentability and finite-dimensional decompositions*, Studia Math. 67 (1980), 135–148 (source of the problem; I read a scan). It constructs subspaces with a finite-dimensional decomposition: all new vectors of a step lie in one finite-codimensional subspace, without an order inside the step. It has no game, no k-null families, no bound for the dimension of a step and no ℓ_1-sequences. It contains none of the results of the text.
- **R. Deville, É. Matheron**, *Infinite games, Banach space geometry and the eikonal equation*, Proc. London Math. Soc. 95 (2007), 49–68, Theorem 3.9: X has the PCP iff, in a bounded set with nonempty interior, the player who chooses finite-codimensional affine subspaces has a winning strategy against the player who chooses points (the first of them wins if the points form a Cauchy sequence). This is the closest earlier use of games for the PCP. The game 𝔾_C is different: it has the target "k-null family", announced dimensions and no points.
- **E. Odell, T. Schlumprecht**, *Trees and branches in Banach spaces*, Trans. Amer. Math. Soc. 354 (2002), 4085–4108, and **E. Odell, T. Schlumprecht, A. Zsák**, *A new infinite game in Banach spaces with applications* (arXiv:0706.0651, 2007): games with moves in cof(X); in the second one integers are announced, too, but by the player who chooses the subspaces.
- **S. Dutta, V. P. Fonf**, Israel J. Math. 167 (2008), 27–48, and **López Pérez, Soler Arias**, Extracta Math. 26 (2011), 317–325, and Proc. Amer. Math. Soc. 140 (2012), 4243–4245: characterizations of the PCP by trees.
- **B. Bossard, G. López**, Serdica Math. J. 24 (1998), 199–214: ordinal index of the PCP, with versions for subspaces with an FDD and (without ℓ_1) with a basis. This is the background of Theorem 6. In fact Theorem 6 gives an equivalence with their index; see `audit-PCP-3/REMARKS.md`, part E.
- **M. Girardi, W. B. Johnson**, Canad. Math. Bull. 38 (1995), Proposition 5: one round with property (3).
- (F1) and finite k-null sets: **J. Bourgain**, *La propriété de Radon–Nikodym* (1979), Lemme 5.5, by H. Rosenthal, *Weak\*-Polish Banach spaces*, J. Funct. Anal. 76 (1988), Lemma 4.5 and the remark after it. The countable bad set: Rosenthal, Corollary 2.5 (9), and thesis, Lema 1.8.

### 6.4 What seems to be new

I found no earlier version of Theorem 1 with the game, of Theorem 2, of Corollary 3 (a) and (c), of Theorem 6 or of Proposition 8 (arXiv, Crossref, OpenAlex, zbMATH reviews, web search). The proof of Proposition 8 combines known tools: duality of linear programming, symmetrization, Elton–Pajor. Theorem 6 is a standard application of the boundedness theorem, but the statement is useful.

## 7. A stronger form of Theorem 4 with a short classical proof

This is mine (AI) and **not audited**.

**Theorem 4\*.** Let X be a counterexample and A δ-bad in X. There is a weakly dense subset A_0 of A such that for every y∈A_0 there is c > 0 with the following property: every weak neighbourhood U of y contains a sequence (x_l) in A∩U with ‖x_l−y‖ > δ/2 and ‖Σa_l(x_l−y)‖ ≥ cΣ|a_l| for all finite families of scalars (real or complex).

*Proof.* For y∈A let S_0(y) = {x∈A : ‖x−y‖ > δ/2}, and let A_0 be the set of the y∈A that are not the weak limit of a sequence in S_0(y).

*Step 1: A_0 is weakly dense in A.* Suppose that A' = A∩U is not empty and A_0∩U = ∅ for a weakly open U. Then every y∈A' is the weak limit of a sequence in A'∩S_0(y). Construct nodes t one after the other, with points y_t∈A' and x_t∈X, x_root = y_root ≠ 0, so that every node t gets children (t,1), (t,2), …. In step n take the new child (t,j) as follows. The vectors constructed so far span a finite-dimensional space; take finitely many functionals φ∈B_{X*} that norm it up to the factor 1+2^{−n}. Take a late term z of the sequence that belongs to y_t, such that z−y_t = v+r with φ(v) = 0 for these φ and ‖r‖ < 2^{−n−6}min(δ,1). Let y_{(t,j)} = z, x_{(t,j)} = x_t+v. The vectors v, together with x_root ≠ 0, form a basic sequence. For fixed t we have v → 0 weakly when j → ∞ (choose the terms later and later), and ‖v‖ ≥ δ/4. The errors r add up to less than min(δ,1)/64 along every branch, so ‖x_t−y_t‖ < 1/64 and the set {x_t} is bounded. By (F4), used for {x_t} and δ/4, the closed span of the vectors v and x_root fails the PCP. So X is not a counterexample.

*Step 2.* Let y∈A_0. Suppose that no c exists. Then for every n there is a weak neighbourhood U_n of y such that no sequence in S_0(y)∩U_n satisfies the estimate with c = 1/n. We may assume U_1 ⊃ U_2 ⊃ …. By (F3) and (F1) there are finite n-null sets W_n ⊂ {w∈D_A(y) : y+w∈U_n}. Let D = ⋃W_n. Then 0 is in the weak closure of D.
D contains no ℓ_1-sequence: let (d_l) in D satisfy ‖Σa_ld_l‖ ≥ cΣ|a_l|, and let n ≥ 1/c. The d_l are different from each other, and W_1∪…∪W_{n−1} is finite. So for large l we have y+d_l∈S_0(y)∩U_n, and these points contradict the choice of U_n.
By the theorems of Rosenthal and of Bourgain, Fremlin and Talagrand (as in the text) there is a sequence in D that tends weakly to 0. So y is the weak limit of a sequence in S_0(y). This is a contradiction. ∎

- It contains Theorem 4 (ii), for all m at the same time. The set A_0 contains all sets A_C of Theorem 2, by Corollary 3 (b).
- It gives Theorem 4 (i): apply it to A' from 6.2. We get y'∈A' and (x_l) in A' such that (x_l−y') is equivalent to the basis of ℓ_1. Then (x_l)_{l≥L} is equivalent to the basis of ℓ_1 for large L. [If y' is not in the closed span of (x_l−y'), this is clear. If y' = Σb_l(x_l−y') with Σ|b_l| < ∞, take L with Σ_{l≥L}|b_l| ≤ 1/2.]
- What remains for Proposition 8 is its finite form: the constant c_k depends only on k. The constant must depend on k: c_k ≤ 1/k (`REMARKS.md`, part D).

## 8. Recommendation for the sheet P003, the paper P003 and the note on the CCP

**Corollary 5: no sentence as a result of the project.** A sentence with the label "AI-generated; audited, not reconstructed" would claim a known theorem. The note on the CCP needs nothing: Corollary 5 is about the PCP and has no relation to operators on L_1.

**As a known result** the sheet may get one sentence. Place: Section "Previous results", item on López and Mena, after "(N. Ghoussoub, B. Maurey, J. Funct. Anal. 78 (1988) 271--305, Theorem IV.6, as quoted there on p.~1183)." No label.

> There is also a version for sets: if a closed bounded subset of \(X\) fails the PCP and contains no sequence equivalent to the unit vector basis of \(\ell^1\), then \(X\) has a subspace with a Schauder basis that fails the PCP. This follows from G. L{\'{o}}pez P{\'{e}}rez, J. A. Soler Arias, Israel J. Math. 191 (2012) 347--361, Theorem 2.4.

**Paper P003, line 114.** The present sentence says less than the theorem.

- Old: `See also \cite{LS12,SA12} for the PCP in spaces that do not contain $\ell_1$, and \cite{LS13} for a weak-star version of the PCP in dual spaces.`
- New: `L\'opez-P\'erez and Soler Arias \cite[Theorem~2.4]{LS12}, \cite[Teorema~2.4]{SA12} also have a version for sets: if a closed bounded subset of $X$ fails the PCP and contains no sequence equivalent to the unit vector basis of $\ell_1$, then $X$ has a subspace with a Schauder basis that fails the PCP. See \cite{LS13} for a weak-star version of the PCP in dual spaces.`

**If the coordinator wants one project sentence on necessary conditions**, it should be Corollary 3 (a). I do not think that the sheet needs it. Exact sentence:

> Let \(X\) fail the PCP, let all subspaces of \(X\) with a Schauder basis have the PCP, and let \(A\subset X\) be a bounded set whose nonempty relatively weakly open subsets all have diameter \(>\delta\). Then for a weakly dense set of points \(y\in A\) there is a number \(k\) such that for every \(n\) the point \(y\) has a weak neighbourhood \(U\) with this property: for any \(n\) points \(x_1,\dots,x_n\in A\cap U\) with \(\|x_i-y\|>\delta/2\) there are \(f_1,\dots,f_k\) in the unit ball of \(X^*\) with \(\max_l|f_l(x_i-y)|\ge1/k\) for all \(i\le n\). (AI-generated; audited, not reconstructed.)

## 9. Fixes (old text → new text)

**Required**

**R1. Section 7, Remark 1, first part.**
Old: "No literature search was made for these statements. Theorem 4 (i) for spaces without l_1 is the theorem of Ghoussoub and Maurey; I do not know if they or others have the version for sets. Games with finite-codimensional subspaces are standard (asymptotic structure: Maurey, Milman, Tomczak-Jaegermann)."
New: "Corollary 5 is known. It follows from Theorem 2.4 of G. López Pérez and J. A. Soler Arias, The point of continuity property in Banach spaces not containing l_1, Israel J. Math. 191 (2012), 347-361 (proof also in the thesis of Soler Arias, Granada 2012, Teorema 2.4). Theorem 4 (i) follows from the same theorem. For spaces without l_1 this is Theorem IV.6 of Ghoussoub and Maurey (J. Funct. Anal. 78 (1988), 271-305). Games with finite-codimensional subspaces are standard: Maurey, Milman and Tomczak-Jaegermann (asymptotic structure), Odell and Schlumprecht (Trans. Amer. Math. Soc. 354 (2002)), Odell, Schlumprecht and Zsák (arXiv:0706.0651; there integers are announced, too). Deville and Matheron (Proc. London Math. Soc. 95 (2007), Theorem 3.9) characterized the PCP by a game in which one player chooses finite-codimensional affine subspaces. The background of Theorem 6 is the ordinal index of Bossard and López (Serdica Math. J. 24 (1998), 199-214). For (F1) see Bourgain, La propriété de Radon-Nikodym (1979), Lemme 5.5, and Rosenthal, J. Funct. Anal. 76 (1988), Lemma 4.5."

**R2. Heading of Corollary 5.**
Old: "**Corollary 5.** Suppose that X has a δ-bad set A"
New: "**Corollary 5** (López Pérez and Soler Arias 2012, Theorem 2.4)**.** Suppose that X has a δ-bad set A"

**R3. Proof of Theorem 4 (i), complex scalars.**
Old: "Regard the elements of X_1 as continuous functions on the compact metrizable space L = (B_{X_1^*}, weak*)."
New: "Regard an element x of X_1 as the continuous real function f -> Re f(x) on the compact metrizable space L = (B_{X_1^*}, weak*). Pointwise convergence on L is weak convergence, also for complex scalars, because Im f(x) = Re((-i f)(x))."

**Optional**

**O1. Theorem 4.** Replace it by Theorem 4* of Section 7 (after an audit), or add after Theorem 4: "Both parts have a direct proof with the theorems of Rosenthal and of Bourgain, Fremlin and Talagrand; it gives in (ii) infinite sequences (AUDIT-PCP-3.md, Section 7)."

**O2. Remark after Theorem 1.**
Old: "one round with property (1) is Theorem Q'.)"
New: "one round with property (1) is Theorem Q', and one round with property (3) is Proposition 5 of Girardi and Johnson (1995).)"

**O3. Proof of Theorem 2.**
Old: "So one of the players has a winning strategy (Gale and Stewart 1953)."
New: "So one of the players has a winning strategy (Gale and Stewart 1953; the sets of moves may be arbitrary). For the density, Corollary 3 and Theorem 4 it is enough that player II has no winning strategy, and this follows from Theorem 1 without determinacy."

**O4. Lemma 7.**
Old: "If some E(V^r) has property (3), let V' = V^r, Ẽ = E(V^r)."
New: "If some E(V^r) has property (3), for instance E(V^r) = {0}, let V' = V^r, Ẽ = E(V^r)."

**O5. (F4).**
Old: "If B is a bounded set, δ' > 0," New: "If B is a nonempty bounded set, δ' > 0,"

**O6. End of Theorem 6.** Possible addition (mine, not audited, proof in `REMARKS.md`, part E): "For separable X that fails the PCP the following are equivalent: X has a subspace with a Schauder basis that fails the PCP; the ordinal index σ of Bossard and López is unbounded in ω_1 on the subspaces of X with a Schauder basis."

**O7. Section 7, Remark 1, last part.** The reference "Bourgain (1980)" is not clear, because the source of the problem is also from 1980.
Old: "The boundedness argument is in the style of Bourgain (1980)."
New (if this paper is meant): "The boundedness argument is in the style of Bourgain, On separable Banach spaces, universal for all separable reflexive spaces, Proc. Amer. Math. Soc. 79 (1980), 241-246."

## 10. What I could not check

- Ghoussoub–Maurey 1985 and 1988, Bourgain's notes of 1979, Bourgain–Rosenthal 1980 (*Geometrical implications*) and the memoir of Ghoussoub, Godefroy, Maurey and Schachermayer (Mem. Amer. Math. Soc. 378) are not accessible from here. I know their results from quotations in Rosenthal (1988), Girardi–Johnson (1995), López–Mena (1997), Bossard–López (1998) and the thesis of 2012. So it is possible that Ghoussoub and Maurey already state the version for sets.
- The paper of López Pérez and Soler Arias (2012) itself: only abstract and review. The statement and proof are from the thesis.
- Bourgain's other paper of 1980 (Proc. Amer. Math. Soc. 79, 241–246), which the author probably means in Remark 1 ("in the style of Bourgain (1980)"): not read, see O7.
- Gale–Stewart 1953, Elton 1983, Pajor 1985, Theorem 4.12 of Ledoux–Talagrand, Dor 1975 and Section 31 of Kechris: textbook facts, not reread in the original. The statement of Elton–Pajor was compared with two later sources.

## 11. Independence

- I audited `PCP-PARTIAL-2.md` before (Lemma H, Theorems Q and Q'). Its sha256 is still `950f9df6…`. I used Lemma H and the remark after it as proved there.
- I found the direct proof of Corollary 5 (Step 1 above) before I read the thesis. Then I saw that it is the known proof.
- I did not read the notes of the writer (`PCP-NOTES.md`, `PAPER-NOTES.md`, `SHEET-TEXT.md`) before this verdict. I read only the present sheet P003 and lines 100–146 and 640–650, 815–830 of the paper P003, for the recommendation in Section 8.
- While I wrote this report, two files appeared that are not mine: `PCP-PARTIAL-3-v2.md` (18:15 UTC) and `audit-PCP-3/READING.md` (18:02 UTC). I saw only their names. I did not open them before this verdict. The verdict is about the version `104e32df…`.
- I did not change the audited file.

## 12. Verdict

**VALID WITH MINOR FIXES** (R1, R2, R3 required; O1–O7 optional). The PCP version of P003 stays open.

## Appendix. By-products of this audit (not audited)

Proofs in `audit-PCP-3/REMARKS.md`. They are not needed for the verdict. Parts A–C answer questions that López Pérez and Soler Arias asked in connection with the PCP version of P003 (Extracta Math. 26 (2011), Remarks 1 and 2; thesis of Soler Arias, p. 52–53).

- **A.** "Does every sequence with 0 in its weak closure, but not in its norm closure, have a basic subsequence with 0 in its weak closure?" No: {e_i−e_j : i<j} in ℓ_1.
- **B.** "Does every seminormalized topologically weakly null tree have a full subtree that is basic and still topologically weakly null?" (Full: every branch of the subtree is a branch of the tree.) No. There is an example in ℓ_1, and one with bounded sums along the branches in L_1 ⊕_1 ℓ_1. So it is not enough to pass to a full subtree; one must change the vectors, as Lemma H does.
- **C.** The PCP of an arbitrary Banach space is characterized by their game: player I can force a boundedly complete basic sequence iff X has the PCP. (Method of Deville and Matheron.)
- **D.** The hypothesis of Proposition 8 is not empty (graphs of large girth and chromatic number), and c_k ≤ 1/k.
- **E.** Equivalence of the PCP question for a separable X with a statement on the index of Bossard and López.
