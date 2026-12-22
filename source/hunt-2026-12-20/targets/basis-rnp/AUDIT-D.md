# Second hostile audit of Theorem 2 of the paper P003

Status: FINAL, 22 December 2026, 16:40 UTC. The verdict is the same as in the first version of 16:10 UTC, which is
kept unchanged in `audit-D/AUDIT-D.first-verdict-1610.md`.

## 0. Result, object, independence

**Verdict: VALID.** No error and no gap was found in the proof of Theorem 2. No change is necessary for the proof.
Section 10 has the changes of wording: No. 1 and 2 are recommended, No. 4 and 5 correct sentences of the Provenance
that are out of date (because of this audit, and because of a new blind proof), No. 3, 6 and 7 are optional.

**New since the first verdict.**

1. *Machine check without any hypothesis.* Theorem 2 is now proved in Lean 4 with Mathlib, with the definitions of
   Section 1.2 and with Mathlib's definition of a Schauder basis, and without any unproved hypothesis. In the first
   version the quoted theorem of Rosenthal and of Bourgain, Fremlin and Talagrand was a hypothesis. An elementary
   argument replaces it (Section 15). Exact statement and limits: Section 7.
2. *Section 4.4(c)* is right, and it was checked by machine too (Section 6).
3. *Comparison with the first audit:* the same verdict, no disagreement on any step (Section 12).
4. *Blind proofs:* I read the three blind proofs line by line, also the one of 16:24 UTC, which proves Theorem 2
   without a hint. No error, no gap. The two proofs without a hint together prove Theorem 1 for all real spaces, but
   without the constant 58 (Section 13).
5. *Prepared next version of the paper:* its new sentences are right, except for one prepared text on the
   auditors that must not be used (Section 14).

**Object.** `papers/p003-schauder-bases-radon-nikodym-property.tex`, 913 lines, file time 15:23:28 UTC, PDF of
23 pages, sha256
`9d15ef1ed7340b6493d6f9cd6c1b87ab594a1964589d610b80c0e99ba10bad13` (unchanged at the end of this audit).
Frozen copy: `audit-D/paper-frozen-1523.tex`. All line numbers below refer to this copy, all other numbers are
the printed ones. Read: the statement of Theorem 2, Section 2, Sections 5, 6, 7 with Table 2, Remark 19,
Section 4.4, and all sentences on Theorem 2 in the abstract, Sections 1.2 to 1.6 and the Provenance. (Table 1
belongs to Theorem 1 and was checked in `AUDIT-C.md`.)

**Independence.** Before the first verdict I did not open `AUDIT-B.md`, `AUDIT-C2.md`, `BLIND-B2.md`,
`CONSTRUCTOR.md` or `PAPER-NOTES.md`. But I am the auditor of Theorem 1, and for that task I had been asked to
read Sections 1, 9 and 10 of `AUDIT-B.md` (result, fixes and label advice, not the check of the steps); I had
also used its literature section and had read the statement of "Theorem B" in `CONSTRUCTOR.md`. So I knew that the
first audit had been positive, and I had read the paper before. I did not use any argument of the first audit.
Sections 3 to 5 were written from the printed text only. After the first verdict I opened `AUDIT-B.md`, the parts of
`AUDIT-C2.md` on Theorem 2 and on Section 4.4, `PAPER-NOTES.md` and the blind proofs, for Sections 12 to 14.
Both auditors are AI systems of the same kind. So their agreement is weaker evidence than the agreement of two
independent people. The machine check does not have this weakness.

## 1. Claim as stated

> **Theorem 2** (l. 95-97). Let X be a real Banach space that fails the CPCP. Then X has a subspace that fails
> the PCP, and hence the RNP, and has a Schauder basis with constant at most 58.

Definitions (l. 81-86): X has the PCP if for every nonempty bounded set A in X and every ε > 0 there is a weakly
open U with U ∩ A ≠ ∅ and diam(U ∩ A) < ε; CPCP is the same for convex A. "Subspace" means closed subspace. A
basic sequence has constant at most β if ‖Σ_{n≤m} a_n e_n‖ ≤ β‖Σ_{n≤m'} a_n e_n‖ for m ≤ m'.

## 2. Does it answer the question?

Theorem 2 is not needed for the question of Diestel, Uhl and Bourgain; Theorem 1 answers it. Theorem 2 gives a
stronger conclusion (the subspace fails the PCP) under a stronger hypothesis (X fails the CPCP). The paper says
exactly this (l. 99), it does not claim that the subspace fails the CPCP, and it says that the version of the
question for the PCP stays open. All this is correct.

## 3. Step-by-step check

Every item has my own argument. "Lean" means that the item is also contained in the machine check of Section 7.

### Section 2 (as far as it is used)

1. **(2.1), (2.2), l. 155-168. OK. Lean.** Compactness of the unit sphere of E and Hahn-Banach give a finite
   set Γ ⊂ B_{X*} that norms E up to 1+η; if all g ∈ Γ vanish at h, then g(u) = g(u+h) ≤ ‖u+h‖. For E = {0} the
   set Γ = {0} is right.
2. **(2.4), l. 169-174. OK. Lean.** If Γ_m norms W_1+…+W_{m-1} up to 1+ε_m and vanishes on W_m, then
   ‖Σ_{j<m} w_j‖ ≤ (1+ε_m)‖Σ_{j≤m} w_j‖; multiply. The constant is ∏(1+ε_m).
3. **Lemma 3, l. 176. OK. Lean.** Take a right inverse S of x ↦ (g(x))_{g∈Γ} on its (finite-dimensional) range;
   y = S((g(x))_g) has norm at most ‖S‖ max|g(x)|. This gives F and τ.
4. **Lemma 4, l. 184. OK.** With n large, Σ_{j<k} w_j has norm at most 2‖x‖, and w_k = Σ_{j≤k} − Σ_{j<k} has norm
   at most 4‖x‖. A partial sum is Σ_{j<k} w_j + Q w_k, norm at most (2+4β)‖x‖. For β = 14 this is 58. In Lean
   the same estimate is made step by step; I checked the lemma as it is printed by hand.
5. **Lemma 5 (telescoping), l. 194-219. OK. Lean, with the constant 14.** ‖w‖ ≤ 2‖x‖, so η‖z‖ ≤ 3‖x‖ and
   ηv ≤ 2η‖z‖ ≤ 6‖x‖; |b_i^t| ≤ v_i because b_i^{q+1} = 0. For a partial sum x' the part in the spaces U_t has
   norm at most 2‖x‖ + 6‖x‖, and η‖z'‖ ≤ ηv ≤ 6‖x‖, because cutting off a sequence b^1,…,b^q does not increase
   its variation (with b^{q+1} = 0). Sum: 14. Nothing is used about the h_i^t except h_i^t ∈ U_t and
   ‖h_i^t‖ ≤ η, so they may be equal or zero. The vectors e_i^t are linearly independent by (2.7), so they are
   not zero.
6. **Lemma 6 for Theorem 2, l. 231-242. OK. Lean (the part after Pisier's theorem).** k linear equations in k+1
   unknowns per block, disjoint supports. If X contains ℓ_1, then X has no type p > 1, so the lemma applies in
   Case 2. In this case James's theorem would also do.
7. **Section 2.4, l. 244-253. OK. Lean.** The norm closure K of A has the same Δ, because weakly open sets are
   norm open. Closures, translates and multiples of convex sets are convex. If V is a weakly open neighbourhood
   of x ∈ K, then diam(V∩K) ≥ Δ > 2κ, so not all points of V∩K have distance at most κ from x. This is (2.9).
   κ < Δ/2 ≤ 1/2.

### Section 5

8. **Lemma 13, l. 594-606. OK. Lean.** (a) weak* compactness of (B_{X*})^k. (b) Combine the k_1 and the k_2
   functionals. The statement is also right if I_1 or I_2 is empty, because an empty family is never null. (c) is
   clear.
9. **Good steps, l. 611-617. OK. Lean.** (g1) and (g3) pass to subfamilies; (g2) is stated separately.
10. **Step A, l. 628. OK. Lean.** Order: V_{t-1} = U_1+…+U_{t-1}, then Γ_t, then τ from Lemma 3 for Γ ∪ Γ_t, then
    U^t from Lemma 13(a). With ∏(1+ε_t) ≤ 3/2 the sequence is 3/2-monotone. Subsystems: put w_t = 0 for the
    missing indices; the constant 3/2 stays. An admissible system over (Γ ∪ Γ_0, min(r,r_0)) is one over
    (Γ_0, r_0).
11. **Step B, l. 638-642. OK. Lean.** See Section 4, point 1.
12. **Step C, l. 644. OK. Lean, twice:** as it is printed, with the quoted theorem as hypothesis (`stepC`), and by
    another argument without it (`stepC'`, Section 15). See Section 4, point 2.
13. **Case 1, l. 648. OK. Lean.** θ + r = (3/4) min(ε,κ) ≤ ε; θ ≤ κ/2 and r < κ/2, as (II_θ) requires;
    ‖y_t − x‖ = ‖v_t‖ ≥ κ. The constant 2 of the basic sequence is at most 14.
14. **Case 2, l. 650-658. OK. Lean.** q ≥ 8/ε is possible, because (I_θ) allows any q_0. I is not empty, because
    a null family is not empty. y_i ∈ K by convexity. ‖h_i^t‖ ≤ (1+r)/q ≤ 2/q. U_1,…,U_q,Z is 2-monotone, because
    ‖Σ_{t≤m} w_t‖ ≤ (3/2)‖Σ_{t≤q} w_t‖ ≤ (3/2)(4/3)‖Σ_{t≤q} w_t + z‖. ‖h_i − w_i‖ ≤ 2/q + r ≤ ε/4 + ε/4. All g ∈ Γ
    vanish on H, because they vanish on all û^t and on all ζ_i^t. (h_i) is (k, ε/2+ε/2)-null.
15. **Proposition 14, l. 619. OK. Lean.** The two cases are complementary, and ℓ(x) = κ or ℓ(x) = θ depends only
    on x (and K, κ), not on Γ, k, ε.

### Section 6

16. **Lemma 15, l. 667-683. OK. Lean.** (a) If a good (Γ_1∪Γ_2, k_1+k_2, ε)-step has all its points in Y_1∪Y_2,
    then by Lemma 13(b) one of the two subfamilies is a good step for (Γ_1,k_1) or (Γ_2,k_2). The index sets may
    overlap. (b) ‖x + h_i − y_i‖ ≤ ‖x − x'‖ + ε. (c) is Proposition 14.
17. **Stable sets, forced closure, l. 685-692. OK. Lean.** "Can be forced into" is monotone in F by Lemma 15(a).
    So intersections of closed sets are closed, and the smallest closed set exists. The set of all states is
    stable, because the empty set is negligible (a good step has at least one point).
18. **Lemma 16, l. 694-700. OK. Lean.**
19. **Lemma 17, l. 709-715. OK. Lean.** For 0 < ε < b one has (y,b−ε) ∈ N' if and only if
    (y,(b_1−c+b)−ε) ∈ M; the first condition of N' is b−ε > 0, which holds. ε < b ≤ b_1−c+b, so the stability
    of M can be used.
20. **Proposition 18, l. 717-733. OK. Lean.** See Section 4, point 5.

### Section 7

21. **Parameters, l. 738-741. OK. Lean (with the offset x_0 instead of a translation).** Good steps, negligible
    sets, stable sets and ranks are carried along by a translation of K.
22. **Ranks and (7.2), l. 743-749. OK.** By induction F_s ⊂ ⟨T⟩_N, because ⟨T⟩_N is closed in N. The F_s increase
    and are subsets of a set, so F_{s+1} = F_s for some s; then F_s is closed in N and contains T, so it contains
    ⟨T⟩_N. A state outside T has rank s > 0 and can be forced into the union of the F_{s'}, s' < s. This is (7.2).
23. **The finite trees, l. 751-774. OK. Lean (by a different induction).** The successors have smaller rank, so
    every branch is finite; there are finitely many successors, so the tree is finite. The root is not in T,
    because ϱ > 0. ‖z − x‖ ≤ b_0 − b passes to the successors.
24. **(7.6), l. 776-783. OK. Lean.** Along the chosen branch |f_j(z_{ν'} − z_ν)| ≤ Σε = b_ν − b_{ν'} < c_p. All steps of
    stage p are (Γ_m,p,ε)-steps, so p functionals are allowed.
25. **Table 2, l. 785-809. OK.** I compared every row with the text.
26. **Section 7.3, l. 811-818. OK. Lean.** See Section 4, points 7 and 8.
27. **Remark 19, l. 820-824. OK. Lean (first part: theorem `remark19`; second part: theorem `construction`, for
    any constant β in (g3)).** Convexity is used only for y_i ∈ K in Case 2. The statement of Proposition 14 is
    invariant under translations and multiples of K, so the assumption diam K ≤ 1 in Section 6 is no loss.

## 4. Answers to the points of attack

1. **Step B.** *Negation.* If (I_θ) fails, there are Γ_0,k_0,ε_0,q_0,r_0 such that for every q ≥ q_0 no admissible
   system of length q over (Γ_0,r_0) has a null family of large averages. One takes q = q_0. *R and N.* R = 2kq ≥ q,
   so there are N = binom(R,q) ≥ 1 sets σ. *Subsystems.* (U^t)_{t∈σ} is admissible over (Γ_0,r_0), see item 10.
   *Empty families.* If no average over σ has norm ≥ θ, the family is empty, hence not null, and any functionals
   can be used as f_j^σ; the implication "‖w‖ ≥ θ ⇒ |f_j^σ(w)| > ε_0 for some j" is then empty. *Choice of v_t.* U^t is
   (Nk_0,ε_0)-null, so one v_t ∈ U^t serves all Nk_0 functionals. The average over σ then violates the
   implication unless its norm is < θ. This is (5.1). *Counting.* If q indices had f(v_t) ≥ θ, their average w
   would have f(w) ≥ θ and ‖w‖ < θ, a contradiction. So for k functionals at most 2k(q−1) < R indices are bad, and a
   good index exists. The number q was fixed before Γ, k, r, so R is well defined. *Basic sequence.*
   ‖v̂_t‖ ≥ κ − r > κ/2 > 0. No gap.
2. **Step C.** D' is countable, contained in D_x (so bounded by 1), and 0 is in its weak closure: for m functionals
   of norm ≤ C and δ > 0 use U'_n with n ≥ m and C/n ≤ δ. B is separable, and it does not contain ℓ_1. By
   Hahn-Banach the weak topology of B is the restriction of the weak topology of X. So 0 is in the weak* closure
   of D' in B**, and the quoted theorem gives a sequence in D' that converges weakly to 0 in B, hence in X. This
   uses the theorem only for the point 0 and for subsets of B. (It can be avoided, see Section 15.) The scalars are
   real in Section 5. The quoted theorem was read in the source: [Ro78, Theorem 2] is exactly the quoted sentence. The
   subsequence is chosen
   with n_1 < n_2 < …, so it still converges weakly to 0, and the compactness argument with the open conditions
   |f_j(v_t)| < θ gives a finite R.
3. **Order of the choices.** ℓ is a function on K that is fixed before Section 6. N, (x_0,b_0), ϱ and all c_p are
   fixed before Section 7.2. The error ε belongs to the state (by the definition of "can be forced": one ε for all
   Γ and k), so Γ_m can be chosen after it, when V_{m−1} is known. In Lean this order is forced by the
   quantifiers of the definitions `CanForce` and `GoodStep`.
4. **Negligible and stable sets, ranks.** Items 16 to 18, 22 and 23. In Lean the finite tree is obtained by
   induction over the smallest closed set, without ordinals and without König's lemma. So the existence of the
   finite trees is confirmed by an independent argument.
5. **Proposition on uniform displacements.** *Negation:* for all stable N, all (x_0,b_0) ∈ N and all ϱ > 0 there
   are (x,b) ∈ N with b > b_0/2 and c with 0 < c < b − b_0/2 such that (x,b) is not in the forced closure of
   T_N(x,b;ϱ,c). It is applied to N_j, (x_j,b_j), ϱ_{j+1} and gives (x_{j+1},a_j) and c = b_{j+1}. Then
   b_{j+1} < a_j, as Lemma 17 needs. (It does not matter that a_j may be larger than b_j.) *(6.1)* for j = 0 uses
   diam K ≤ 1; for j+1 it is the first conclusion of Lemma 17. *Nested first coordinates:* second conclusion of
   Lemma 17. *Convergence:* ϱ_{j+1} ≤ ϱ_j/8, ‖x_m − x_j‖ ≤ ϱ_j for m ≥ j, K complete. *Contradiction:* the state
   (x_{j+1},a_j) of the stable set N_j is used with ε = 2ϱ_{j+1} ≤ b_j/4 < a_j. All points z with
   ‖z − x_j‖ > ϱ_j are missing in N_j, so Y is negligible at (x_{j+1},2ϱ_{j+1}), hence at (y,ϱ_{j+1}) by Lemma
   15(b), because ‖y − x_{j+1}‖ ≤ ϱ_{j+1}. But Y contains {z ∈ K: ‖z − y‖ ≥ ℓ(y)}, because ℓ(y) > 2ϱ_j. This
   contradicts Lemma 15(c). Every quantifier is right, and the machine check of this proposition is complete.
6. **Budget.** Σc_p ≤ b_0/4 gives b_ν − b_0/2 ≥ b_0/2 − Σ_{i<p} c_i ≥ b_0/4 + c_p > c_p, so Proposition 18 applies at
   every node of M_p with cost c_p. Σc_p ≤ ϱ/16 gives ‖z_ν − x_ν‖ ≤ b_0 − b_ν ≤ ϱ/16.
7. **Constant 58.** (H_m) is 2-monotone by (7.3) and (2.4), and Lemma 4 gives 2 + 4·14 = 58. If X does not contain
   ℓ_1, then only Case 1 occurs, the blocks have constant 2, and the proof gives 2 + 4·2 = 10. X_0 is infinite-
   dimensional: a finite-dimensional space has no bounded set like A_0. The constant is not the best one of this method:
   Lemma 5 holds with 11 instead of 14 (`AUDIT-C.md`, Section 6.1), and this gives 2 + 4·11 = 46.
8. **A_0 and the weak topology of X_0.** The definition of the PCP for X_0 uses the weak topology of X_0. A basic
   neighbourhood is given by finitely many functionals on X_0; they extend to X with the same norm. ν ∈ M_p for all
   large p, because M_p ⊂ M_{p+1}; so one can take p ≥ k and c_p ≤ τ. ‖z_{ν'} − z_ν‖ ≥ ϱ − 2ϱ/16 = 7ϱ/8. A_0 is
   bounded, because K is.

## 5. Attempts to refute the theorem

- A space with the CPCP: (2.9) fails for every bounded convex set, and the proof does not start.
- A space with the CPCP that fails the PCP and has a basis ([GMS90, Theorem IV.8 and Proposition IV.9]): the
  bad set is not convex. Theorem 2 says nothing about it, and the paper says that the converse of Theorem 2 is
  false. No contradiction.
- c_0 and L_1 (fail the CPCP, basis exists): in both cases weakly null moves of fixed size exist at every point
  of a suitable convex K, (II_θ) holds for all θ, only Case 1 occurs.
- Spaces without the approximation property that fail the CPCP, for example Z ⊕ c_0: no contradiction, the
  subspace X_0 may be small.
- The number ℓ(x) could tend to 0 along the construction. This is not excluded, and without Proposition 18 the
  proof would have a gap at this place. With it there is none.
- A point x at which averages of moves can always be made small and at which no finite set of moves is both
  (k,θ)-null and close to a basic sequence would contradict Proposition 14. Step B shows that there is no such
  point: moves whose averages over all q-subsets of a set of 2kq indices are small form a (k,θ)-null family.

## 6. Section 4.4 (complex scalars), second look

**Right. No new correction.** The text differs from the version of my first audit only in its first sentence.

- *Reduction.* The real-linear functionals on X are the Re g with ‖Re g‖ = ‖g‖. So weak topology, RNP, PCP, CPCP
  and type (with real signs) are the same for X and X_ℝ. OK.
- *(a).* In (2.1), (2.2), (3.5), (3.9), (3.10), (3.11) only real parts are compared with norms. OK. Lemma 3 and
  (3.4) are statements on absolute values of values of functionals and need no change. Blocks of dimension 2 have
  a complex basis with an absolute constant. Lemma 5 is proved with the triangle inequality only, so it holds for
  complex coefficients.
- *(b).* (3.7) and (3.8) are used for real-linear functionals. Re g and Im g with η/2 give the estimate for |g|;
  −Re g and Re g in Lemma 9(c); Re(a_k^j g_j) in Lemma 10. OK.
- *(c).* Pisier's theorem for X_ℝ gives e_1,…,e_n ∈ B_X with ‖Σθ_k e_k‖ ≥ n − 1/200 for all signs (take an
  isomorphism with constant 1+η, η ≤ 1/(200n), scaled into the ball). Then Σ_k (1 − Re θ_k g_θ(e_k)) =
  n − ‖Σθ_k e_k‖ ≤ 1/200, all terms are ≥ 0, and |g_θ(e_k) − θ_k|² = |g_θ(e_k)|² + 1 − 2 Re θ_k g_θ(e_k) ≤
  2 − 2 Re θ_k g_θ(e_k) ≤ 1/100. So |g_θ(Σa_k e_k)| ≥ |Σa_kθ_k| − (1/10)Σ|a_k|. For every t the choice
  θ_k = sign Re(e^{−it}a_k) gives |Σa_kθ_k| ≥ Σ|Re(e^{−it}a_k)|, and the mean value of |cos| is 2/π.
  2/π − 1/10 = 0.5366… > 1/2. Then "the same proof" is k complex equations in k+1 complex unknowns in every block
  of a system of n = N(k+1) vectors, with ℓ_1-normalized solutions and disjoint supports. The upper estimate is the
  triangle inequality. OK. The fact that X_ℝ has no type p > 1 follows from the definition with real signs.

*Machine check of (c) (new).* `Sec44c.lean`, theorem `lemma6_complex`: suppose that for every n there are vectors
e_1,…,e_n in the unit ball with ‖Σθ_k e_k‖ ≥ n − 1/200 for all signs θ_k; this is what Pisier's theorem for X_ℝ
gives. Then for every finite set Γ of complex functionals and every N there are ζ_1,…,ζ_N on which all g ∈ Γ vanish
and which satisfy ½Σ|a_k| ≤ ‖Σa_kζ_k‖ ≤ Σ|a_k| for all complex a_k. The only difference from the text: four
directions t instead of the mean value 2/π, which gives (1+√2)/4 − 1/10 = 0.503… > 1/2. Pisier's theorem itself is
not proved there. The rest of Section 4.4 was checked by hand only.

## 7. Machine check

**Files.** Folder `audit-D/lean/`: 11 files, 3887 lines. Theorem 2 needs ten of them, in this order: `Sec6`, `Sec7`,
`Sec5a`, `Sec5b`, `Sec5c`, `Sec5d`, `Final`, `Final2`, `StepC2`, `Final3`. `Sec44c` belongs to Section 4.4(c).
`run.sh File.lean` compiles one file. Lean 4.36.0, Mathlib for Lean 4.36.0 (compiled copy on this machine, only read).

**Checks.** No `sorry`, no own axioms; `#print axioms` gives only propext, Classical.choice, Quot.sound.
- `build-log.txt`: clean rebuild of all files, with hashes. Two warnings, both on old names in Mathlib.
- `evidence/leanchecker.log`: `leanchecker` accepted all 11 modules.
- `evidence/nanoda.log`: the external type checker `nanoda` 0.4.17, which is independent of the Lean kernel, checked
  the final theorems with everything on which they depend, including the part of Mathlib that is used: "Checked 39044
  declarations with no errors", with only these three axioms permitted. For Section 4.4(c): "Checked 25582
  declarations with no errors" (`evidence/nanoda-Sec44c.log`).
- `evidence/statements.txt`: the definitions and final statements, as this checker prints them.
- To repeat it: compile the files in the order above with `run.sh` (the path of Mathlib is in its first lines), then
  `leanexport Final3 -- P003.theorem2_unconditional P003.no_l1n_unconditional`, then `nanoda_bin` with
  `evidence/nanoda-config.json`.

**Final statement** (`Final3.lean`):

```
theorem theorem2_unconditional [CompleteSpace X] (hX : ¬ CPCP X) :
    ∃ (Y : Submodule ℝ X) (b : SchauderBasis ℝ Y),
      IsClosed (Y : Set X) ∧ (∀ n, ‖b.proj n‖ ≤ 58) ∧ ¬ PCP Y ∧ ¬ SmallSlices Y
```

X is a real Banach space. `PCP` and `CPCP` are the definitions of Section 1.2 (all nonempty bounded sets, Mathlib's
weak topology, for Y its own weak topology, `Metric.diam`, which is the usual diameter for bounded sets).
`SchauderBasis` is Mathlib's definition: vectors b_i and continuous coordinate functionals, biorthogonal, with
Σ_{i<n} coord_i(x)b_i → x for every x. `b.proj n` is the projection onto the first n vectors, so the basis constant is
at most 58. `SmallSlices` is condition (R3) of Section 1.2; so `¬ SmallSlices Y` says that Y fails the RNP. This is
all of Theorem 2, and there is no other hypothesis.

Further theorems: `no_l1n_unconditional`, the same for a space that fails the PCP and does not contain the spaces ℓ_1^n
uniformly, also without hypothesis; `theorem2_schauder` and `remark19_schauder` (`Final2.lean`), Theorem 2 and the first
part of Remark 19 with Step C as it is printed. The last two have the quoted theorem as hypothesis (`RosenthalBFT` in
`Final.lean`), which says: if a separable Banach space B does not contain ℓ_1, then every bounded subset of B** is weak*
sequentially dense in its weak* closure.

| Paper | Lean | Difference from the printed proof |
|---|---|---|
| (2.1), Lemma 3, Lemma 13(a), Step A | `exists_norming`, `lemma3`, `lemma13a`, `stepA` | explicit factors 1+ε_t |
| Lemma 5 | `lemma5` | none; constant 14, any h_i^t |
| Lemma 6 | `lemma6`, `L1c.double`, `L1c.hasL1n` | instead of Pisier's theorem: James's argument for finite sequences |
| (I_θ), (II_θ), Step B | `PropI`, `PropII`, `stepB` | k+1 instead of k, so that k = 0 is allowed |
| Step C | `stepC'` (without hypothesis), `stepC` (as printed) | `stepC'`: the argument of Section 15 |
| Cases 1 and 2, Proposition 14 | `case1`, `case2`, `prop14'` | the cases: X contains the ℓ_1^n uniformly or not; in Case 2 one tuple for every value w_i |
| Lemmas 13(b), 15, 16, 17, Proposition 18 | `null_union`, `Negl.union`, `Negl.move`, `not_negl`, `stable_diff`, `stuck`, `prop18` | none |
| ranks, König's lemma, trees | `tree` | induction over the smallest closed set, no ordinals |
| Lemma 4, (7.3), constant 58 | `adm_step`, `construction` | the constant is carried along block by block |
| stages, (7.4)-(7.6), A_0 | `iterate`, `construction` | offset x_0 instead of a translation |
| Section 2.4, Section 7.3 | `main'` | κ is a fixed multiple of Δ |
| basic sequence = Schauder basis of its span; RNP ⇒ PCP | `IsBasic.exists_schauderBasis`, `SmallSlices.pcp` | textbook facts, proved |

**Limits.** The machine check confirms the theorem and a proof that differs from the printed one at the places in the
table. Lemma 4, the ranks and the use of König's lemma as they are printed, and Step C with its quoted theorem, were
checked by hand (items 4, 12, 22, 23). It does not contain the equivalence of (R3) with the martingale definition of the
RNP ([DU77]), Theorem 1, or Section 4.4 except (c). One must trust the definitions named above, Mathlib's definitions,
and one of the two type checkers. The files were written by the auditor, an AI system; no human has read them.

## 8. Sentences on Theorem 2 outside the proof

| Place | Sentence (shortened) | Judgement |
|---|---|---|
| Abstract, l. 46 | "every real Banach space that fails the convex point of continuity property has a subspace with a Schauder basis that fails the point of continuity property (PCP)" | right |
| Abstract | "The version of the question for the PCP stays open." | right |
| 1.2, l. 81-86 | definitions of PCP, CPCP; RNP ⇒ PCP ⇒ CPCP; the properties pass to subspaces | right |
| 1.3, l. 99 | gives more than Theorem 1 for real spaces that fail the CPCP; no claim that the subspace fails the CPCP | right |
| 1.3, l. 101 | independent of the proof of Theorem 1; uses Section 2 and Sections 5 to 7 | right; I found no reference to Sections 3 or 4 |
| 1.3, l. 101 | "The second proof uses Pisier's theorem and a theorem of Rosenthal and of Bourgain, Fremlin and Talagrand" | right; both could be avoided (Section 15; Section 10, No. 3 and 7) |
| 1.3, l. 101 | "We do not treat Theorem 2 for complex spaces." | right |
| 1.4, l. 112 | the conclusion was known for spaces with the (∗-K)-property, "see also [GJ95, p. 213]"; closest known result | right; [GJ95, Proposition 5] and the paragraph after it were read again |
| 1.4, l. 117 | new for Theorem 2: Lemma 5, Proposition 14, Section 6 | I found nothing that contradicts it |
| 1.5, l. 137 | "Averages of q successive moves are flat" | misleading: the moves are made at the same point (Section 10, No. 2) |
| 1.5, l. 137 | all other sentences | right |
| 1.6, l. 142 | what follows for the PCP; properties of a counterexample | right; it follows from Theorems 1 and 2, [GM88], [GJ95] and [MP76] |
| 1.6, l. 144 | CPCP version open; [LS11] for spaces without ℓ_1; the converse of Theorem 2 is false [GMS90] | right; [LS11] checked with the review only |
| Section 6, l. 662 | "We use only the completeness of K and Proposition 14." | not complete: diam K ≤ 1 is used too (Section 10, No. 1) |
| Provenance, l. 829 | "The proof of Theorem 2 was audited by one of them" | must be updated after this audit (Section 10, No. 4) |
| 1.4, l. 111 | what is quoted from [GM88, Theorem IV.6] | right: [LM97, p. 1183] says the same with this reference; [GM88] itself was not opened |
| 1.5, l. 139 | the two other proofs | right, both parts; one more proof exists now (Section 10, No. 6) |
| Provenance, l. 831-833 | blind reconstructions | right at 15:23 UTC, out of date since 16:24 UTC: the attempt for Theorem 2 without a hint has led to a proof (Section 10, No. 5) |

## 9. Sources

Read in full text or in the relevant part: [Ro78] (Theorem 2, quoted exactly), [BFT78] (3F: the space B_1(X) is
angelic for Polish X; this gives the quoted theorem together with Rosenthal's ℓ_1-theorem), [Ro88b, Lemma 4.5]
(with the remark that it is Bourgain's Lemme 5.5), [GMS90, Introduction, Theorem IV.8, Proposition IV.9(i)],
[GJ95, Proposition 5 and p. 213-214].

After the first verdict also:
- [SA12, Proposición 1.6]: a bounded set A without sequences equivalent to the basis of ℓ_1, and a in its weak closure:
  then a sequence in A converges weakly to a. This is exactly the fact for which it is quoted.
- [LM97]: p. 1178, "it is unknown if RNP (PCP) is determined by subspaces with a Schauder basis"; p. 1183, the PCP is
  determined by the subspaces with a Schauder basis for spaces that do not contain ℓ_1, with the reference
  [GM88, Theorem IV.6]; Corollary 5, p. 1184.
- [MP76, Théorème 1.1], p. 54-55 (simple form on p. 46): finite cotype if and only if E does not contain the ℓ_∞^n
  uniformly; real scalars. Right as quoted in l. 142.

Not opened: [GM88] (confirmed by [LM97, p. 1183]) and [Bo79, Lemme 5.5] (confirmed by the remark in [Ro88b, Lemma
4.5]); the paper says that it knows both only from quotations. [LS11] was checked only with the review in zbMATH. A
search for later work on "point of continuity property" and "subspaces with a basis" found nothing that contains
Theorem 2.

## 10. Changes of wording

Every "Old" text occurs exactly once in the frozen copy. `audit-D/apply_changes.py` makes the changes in a copy of the
paper. I compiled the paper with No. 1, 2, 4, 5 and with all changes: 23 pages in both cases, no warnings, no undefined
references, and the numbers of theorems and formulas do not change (No. 7 adds Remark 20 at the end of Section 7).

**No. 1 (recommended).** Section 6, first paragraph, l. 662.
Old: `We use only the completeness of $K$ and Proposition~\ref{prop:local}.`
New: `We use only Proposition~\ref{prop:local}, the completeness of $K$ and $\diam K\le1$.`

**No. 2 (recommended).** Section 1.5, l. 137.
Old: `Averages of $q$ successive moves are flat, and they are again moves, because $K$ is convex.`
New: `Averages of $q$ moves that are made at the same point and chosen one after the other are flat, and they are again moves, because $K$ is convex.`

**No. 3 (optional, only together with No. 7).** Section 1.3, l. 101. It replaces No. 3 of the first version.
Old: `The second proof uses Pisier's theorem and a theorem of Rosenthal and of Bourgain, Fremlin and Talagrand (see Section~\ref{subsec:dich}).`
New: `The second proof uses Pisier's theorem and a theorem of Rosenthal and of Bourgain, Fremlin and Talagrand (see Section~\ref{subsec:dich}); the latter can be avoided, see Remark~\ref{rem:elementary}.`

**No. 4 (necessary when this audit is used).** Provenance, l. 829. Two sentences.
Old: `The proof of Theorem~\ref{thm:cpcp} was audited by one of them, first in an older form with other constants and then as it is printed here. The formulation of Section~\ref{subsec:negl} follows a proposal that this auditor made after reading the older form.`
New: `The same two auditors checked the proof of Theorem~\ref{thm:cpcp}. One of them read it first in an older form with other constants and then as it is printed here. The formulation of Section~\ref{subsec:negl} follows a proposal that this auditor made after reading the older form. The other one read only the printed form, and knew that the first audit of this proof had been positive, but not its details.`

**Sentence on the machine check**, if the paper wants to mention it (Provenance, directly after No. 4). It replaces the
sentence of the first version of this file:
`This auditor also wrote a formal proof of Theorem~\ref{thm:cpcp} in Lean~4 with Mathlib, with the definitions of Section~\ref{subsec:def} and without any unproved hypothesis. It follows Sections~\ref{sec:local}--\ref{sec:proof2}, with small changes: the quoted theorem of Rosenthal and of Bourgain, Fremlin and Talagrand and Pisier's theorem are replaced by elementary arguments, and the ranks and K\"onig's lemma by an induction. Theorem~\ref{thm:main} has not been formalized.`
If the paper has this sentence, the ten Lean files must be available to the reader, for example as ancillary files.

**No. 5 (necessary, because the text is out of date since 16:24 UTC).** Provenance, l. 833. Four replacements. (a) and
(d) are the text "A2 and B1" of `PAPER-NOTES.md`, Section 8; (b) and (c) are new.

(a) Old: `Another one proved Theorem~\ref{thm:cpcp} with this hint:`
New: `Two others independently proved Theorem~\ref{thm:cpcp}. One of them had no hint. The other one had this hint:`

(b) Old: `Together these proofs give Theorem~\ref{thm:main} for all real spaces, but not the constant~$58$; see the end of Section~\ref{subsec:ideas}.`
New: `Already the two proofs without a hint together give Theorem~\ref{thm:main} for all real spaces, but not the constant~$58$; see the end of Section~\ref{subsec:ideas}.`

(c) Old: `They are not printed here, and they were not audited; only the AI workers who coordinated and wrote this paper have read them.`
New: `The three proofs are not printed here. One of the two auditors has read them line by line and found no error and no gap; otherwise only the AI workers who coordinated and wrote this paper have read them.`

(d) Old: `Two more attempts have not led to a proof so far: one for Theorem~\ref{thm:cpcp} without a hint, and one for Theorem~\ref{thm:main} with this hint:`
New: `One more attempt, for Theorem~\ref{thm:main}, has not led to a proof so far. This worker has the following hint:`

(b) is right because `BLIND-C.md` treats the real spaces with the CPCP and `BLIND-B.md` those without it, with the same
definition. That the workers had no hint and did not know each other's work is stated in the files and in
`PAPER-NOTES.md`; I cannot check it. If the last attempt (Theorem 1 with a hint) ends with a proof before the paper is
changed, (c) and (d) must be adapted; I have not seen that proof.

**No. 6 (optional).** Section 1.5, l. 139. Two replacements, for the third proof.

(a) Old: `Two AI workers who had not seen our proofs found different ones (see ``Provenance'').`
New: `Three AI workers who had not seen our proofs found different ones (see ``Provenance'').`

(b) Old: `no point of the norm closure $S$ of the constructed set has relatively weakly open neighbourhoods in $S$ of arbitrarily small diameter.`
New: `no point of the norm closure $S$ of the constructed set has relatively weakly open neighbourhoods in $S$ of arbitrarily small diameter. The third proof, also for Theorem~\ref{thm:cpcp}, was found without a hint. To the average of $N$ moves along a branch $l$ of a finite tree it adds $\frac1Ne_l$, where the vectors $e_l$ form a basis of a copy of $\ell_1^n$ that is chosen after the tree. It replaces Section~\ref{sec:uniform} by another argument with ranks, which leads to points near which averages of arbitrarily small norm occur; there the moves themselves can be used, and they have a uniform size.`

**No. 7 (optional).** A new Remark 20 after Remark 19, l. 824: Step C without the quoted theorem. The printed proof is
right without it. The text is at the end of Section 15.

## 11. What was not checked

- The proofs of the quoted theorem of Rosenthal and of Bourgain, Fremlin and Talagrand and of Pisier's theorem. The
  printed proof uses both; the machine-checked proof uses neither.
- The originals of [GM88] and [Bo79]; [LS11] beyond the review.
- By machine: Theorem 1, the rest of the complex case, Remark 19 for spaces that contain the ℓ_1^n uniformly but not ℓ_1
  without the quoted theorem, and Lemma 4, the ranks and König's lemma in the printed form.
- Theorem 2 for complex scalars. The paper does not claim it.
- The older form of the proof in `CONSTRUCTOR.md`: I did not read it again.
- Whether the workers of the blind proofs really saw no other material.

## 12. Comparison with the first audit

The first audit read an older form (`AUDIT-B.md`) and the printed form (`AUDIT-C2.md`, Sections 7.1 and 7.4). Its verdict
for the printed proof is the same, and there is no step on which we disagree. One small difference: item 16 of
`AUDIT-C2.md` accepts the sentence "We use only the completeness of K and Proposition 14"; `AUDIT-B.md`, Section 4, says
"the completeness of K and its boundedness", which agrees with my No. 1. Neither audit has my No. 1 or No. 2. Both audits
find Section 4.4 right.

## 13. The blind proofs

I read all three line by line. **No error and no gap.** All are for real scalars. (The first comment line of each file
has an internal identifier; it must be removed if a file is published.)

**`BLIND-B2.md`** (Theorem 2, with a hint; sha256 `215237ee2d0707d602bdab6ed43e872bc429ae244011cba0c7ea34efbb993ed3`).
Basis constant ≤ 30. Checked: James's argument, (1−ε/2)/(1+ε/2) ≥ 1−ε; the reduction to a countable set and the use of
Rosenthal's theorem and [BFT78, 3F]; (4.1), 2δ = 2ε/3 < ε; (4.2), (4.3); Lemma 3, at most 2q−2 exceptions for every
functional; Lemma 4, 1.1, 2.34, 3.55, 9.36, sum 12.91 ≤ 13; Section 8, Σ2η_k = δ/4 and 1.1 + 13·2.2 = 29.7 ≤ 30; Section 9,
both cases, where the number κ depends on x only. Convexity is used once.

**`BLIND-C.md`** (Theorem 1 for spaces with the CPCP, no hint; sha256
`91fab36534f93d8f045fb56215febd38a8e9298e2d2a06c6d47cdb7935db4034`). Constant 2 + 8/c_0, where c_0 depends on X. Checked:
Lemma 1 (operator, exhaustion, martingale); Lemma 2 (CPCP, rounding of the weights); Lemma 3 (|J| > δm/4, minimal family,
colours); Lemma 4 (functionals before points, 3η/4); Lemma 5 (7ε+5ε² ≤ 2, recursion for β); Proposition 6 (e^{5/8} < 2);
Case I (ε/2, 3ε/32, ε²/64; no CPCP); Case II (5δ/256 ≥ δ/64, alternating roles); Section 9 (increments ≥ c_0 at every
point).

**`BLIND-B.md`** (Theorem 2, no hint; file of 16:24 UTC, sha256
`753a13fd13c098b2975b9c4ec9a65c2d14e37c3de1ec2d156e46a6fdc26f2772`). Basis constant ≤ 2 + 4·300 = 1202.
- *0.1-0.4.* (0.2): diam ≤ 2δ = 2ε_0/3 < ε_0. Lemma 2(c): (2ϑ/3)/((4/3)·2) = ϑ/4. Lemma 3: |c_n| ≤ Σ_{j>n}|c_j − c_{j−1}|,
  because c_m = 0. Right.
- *Proposition A.* New points are new, because the sum of the new blocks meets G_{j−1} only in 0, by (A3). Companions:
  ‖x_0+y−x(y)‖ ≤ Σ2^{−i} ≤ 1. Every task (y,m) is treated. Density in X gives the weak topology of Y by Hahn-Banach. Right.
- *Section 2* (X without ℓ_1) corresponds to Step C and Case 1. Right.
- *Lemma 5* (small averages): m = k(2N−2)+1 vectors, at most N−1 indices with f(u_n) ≥ c. This is Step B with an
  ultrafilter. Right.
- *Lemma 6* (large averages), the key lemma. The leaves l of a finite tree of moves give the averages m(l); y_l is
  m(l) up to 2ε_1 and contains e_l/N, with an ℓ_1-basis (e_l) that is chosen after the tree. The weighted means of the
  corrected moves are exactly 0 at every node, (3.2). Then R_iR_j = R_{min(i,j)}, h_j(R_ia) = 0 for |t_j| ≥ i, so
  ‖π_i‖ ≤ 2 + 6 = 8. On Z_i only one level is active, so ‖b‖_1/(6N) ≤ ‖y(a)‖ ≤ 3‖b‖_1/N, and Z_i has a basis with constant
  ≤ 18. Together 8 + 18·16 = 296 ≤ 300. Right. No circle: N is chosen before the tree, and the number of leaves enters no
  estimate. Convexity is used only for x + m(l) ∈ A. I also tested the formulas with random trees and weights, also with
  linearly dependent vectors (`audit-D/num/blindB_lemma6.py`); this is only a plausibility check.
- *Lemma 7.* If all points of O were c_2-good, then the decreasing sets O^α end in ∅ by (NG); induction on the rank gives
  admissible sets that lead from x_1 to points outside O, so ‖w‖ > c_1. The set F is taken for E+E_w and k+k_w, so F_2 is
  dense. The errors do not add up, because the claim is proved for every ε. Right.
- *Lemma 8.* 2c_m + 2c_{m+1} + … = 4c_m, so the limit x_∞ is in A_1; 4c_1 = ξ/4. Right.
- *Section 5.* ∅ is (2c,N)-small for some N, because otherwise Lemma 6 makes x' c-good. Lemma 5 then gives moves of size
  > δ/2 that end in A_1. This contradicts (NG). Right.

The proof is really different from the printed one: another perturbation (one ℓ_1-basis for all branches, exact mean zero)
and another gluing argument (no budget, no Proposition 18). It uses the theorems of Odell and Rosenthal, of Bourgain,
Fremlin and Talagrand, and of James, as the statement given to the worker allows.

So there are four proofs of Theorem 2 that were checked: the printed one, the formal one (close to the printed one),
`BLIND-B2.md` and `BLIND-B.md`.

## 14. The prepared next version of the paper

The version D0-A2-B3 (sha256 `74f4829864f2…`), described in `PAPER-NOTES.md`, Section 13, differs from the printed one only
in l. 119 ("Sources"), l. 142 ("The PCP") and the new reference [MOP05].
- *l. 142 is right.* If X is isomorphic to a subspace of a Banach lattice without c_0 and fails the PCP, then Theorem 1
  gives a subspace with a basis that fails the RNP; it is separable, and by [GM85] it fails the PCP. [AP91, p. 20,
  Remark 4] states the result for closed bounded convex sets K in a separable Banach lattice that does not contain c_0;
  apply it to the unit ball of the subspace in the separable closed sublattice that it generates. [MOP05, p. 176]: "for
  subspaces of L1 the RNP and PCP are equivalent", with a reference to Bourgain and Rosenthal, Bull. Soc. Math. Belg. 32
  (1980), 57-82. The last sentence of l. 142 is right too, because a space with finite cotype does not contain c_0.
- *l. 119 and the entry [MOP05]* are right.
- **The text "D1" (`PAPER-NOTES.md`, Section 13.4) must not be used.** It says "There were three auditors: …". But the
  auditor of this file is the auditor of `AUDIT-C.md`. So there were two auditors, and both checked both theorems. The
  words "They worked independently of each other" are also too strong for Theorem 2, see Section 0. No. 4 is the right
  text.
- With the new blind proof the case is now "A2 and B1", not "A2 and B3". The changes No. 1 to 7 fit into these versions,
  because Sections 2 to 7 are the same there. For No. 5 only (b) and (c) are left if the text "A2 and B1" is used.

## 15. Step C without the quoted theorem

**Claim.** If X does not contain the spaces ℓ_1^n uniformly, then (II_θ) holds for every x ∈ K and every θ > 0.

So the case distinction can be: X contains the ℓ_1^n uniformly (then Lemma 6 can be used in Case 2), or not (then only
Case 1 occurs). Theorem 2 then needs neither the theorem of Rosenthal and of Bourgain, Fremlin and Talagrand nor
separability, and Pisier's theorem can be replaced by James's argument for finite sequences: if the lower ℓ_1-constant c
is possible for all n and 1/2 is not, then 2c is possible for all n. This is the argument of the formal proof (`StepC2.lean`).
Remark 19 still needs the quoted theorem for spaces that contain the ℓ_1^n uniformly but not ℓ_1. I do not know whether the
argument is in the literature; I did not search for it.

*Proof.* The proof is written out in the following text for the paper (**No. 7, optional**), which uses "type p > 1" and
Pisier's theorem, as the paper does. Place: after l. 824, the end of Remark 19.

```tex
\begin{remark}\label{rem:elementary}
The theorem of Rosenthal and of Bourgain, Fremlin and Talagrand can be avoided in the proof of Theorem~\ref{thm:cpcp}. Instead of Step~C it is enough to show: \emph{if $X$ has type $p$ for some $p>1$, then \textup{(II$_\theta$)} holds for every $\theta\in(0,\kappa/2]$.} Then Lemma~\ref{lem:pisier} applies in Case~2 as before. By \eqref{eq:wclosure} there is an ultrafilter $\mathcal U$ on $D_x$ that converges weakly to $0$. We say \emph{for most $u$} if the set of these $u$ belongs to $\mathcal U$. For a weak$^*$ compact set $B\subset B_{X^*}$ and $n\ge0$ let $I_n(B)$ be the statement: for most $u_1$, for most $u_2$, \dots, for most $u_n$ there is $f\in B$ with $f(u_i)\ge\theta$ for all $i\le n$. If $I_n(B\cup B')$ holds, then $I_n(B)$ or $I_n(B')$ holds, because $\mathcal U$ is an ultrafilter.

(a) \emph{If $I_n(B)$ holds, then $I_n(\{f\in B:f(w)\le\theta/2\})$ holds for most $w$.} Otherwise the set $W$ of all $w$ for which it fails belongs to $\mathcal U$. By induction on $m$ the statement $I_n(\{f\in B:f(w_i)\ge\theta/2\text{ for all }i\le m\})$ holds for all $w_1,\dots,w_m\in W$. In particular these sets are not empty. So by compactness there is $f\in B$ with $f(w)\ge\theta/2$ for all $w\in W$. This is impossible, because $\mathcal U$ converges weakly to $0$.

(b) \emph{If $I_n(B_{X^*})$ holds for all $n$, then $X$ does not have type $p$ for any $p>1$.} We claim that for every $n$ there are $v_1,\dots,v_n\in D_x$ such that for every $\sigma\subset\{1,\dots,n\}$ there is $f_\sigma\in B_{X^*}$ with $f_\sigma(v_i)\ge\theta$ for $i\in\sigma$ and $f_\sigma(v_i)\le\theta/2$ for $i\notin\sigma$. To see this, choose the vectors one after the other, for finitely many sets $B$ at the same time, and replace every $B$ by the two sets $\{f\in B:f(v_i)\ge\theta\}$ and $\{f\in B:f(v_i)\le\theta/2\}$; by (a) this is possible. If $\tau$ is the complement of $\sigma=\{i:a_i\ge0\}$, then $2\|\sum_ia_iv_i\|\ge(f_\sigma-f_\tau)(\sum_ia_iv_i)\ge\frac\theta2\sum_i|a_i|$ for all real $a_i$. Since $\|v_i\|\le1$, this contradicts type $p>1$ for large $n$.

(c) \emph{If $I_q(B_{X^*})$ fails for some $q$, then \textup{(II$_\theta$)} holds.} Let $\Ga,k,r$ be given, and put $R=2kq$. We choose $v_1,\dots,v_R\in D_x$ and the vectors $\hat v_t$ one after the other as in Step~A; this needs only that finitely many functionals are small at $v_t$, which is true for most $v_t$. In addition we require for all $t_1<\dots<t_j\le t$ with $j\le q$: for most $u_{j+1}$, \dots, for most $u_q$ there is no $f\in B_{X^*}$ that is at least $\theta$ at all the vectors $v_{t_1},\dots,v_{t_j},u_{j+1},\dots,u_q$. For $t=0$ this is the assumption, and if it holds for $t-1$, then it holds for $t$ for most $v_t$. So in the end no $f\in B_{X^*}$ is at least $\theta$ at $q$ of the vectors $v_1,\dots,v_R$. As at the end of Step~B, $(v_1,\dots,v_R)$ is $(k,\theta)$-null.
\end{remark}
```
