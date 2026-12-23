# Second hostile audit of Theorem 2 of the paper P003

Status: FIRST VERDICT, 22 December 2026.

## 0. Result, object, independence

**Verdict: VALID.** No error and no gap was found in the proof of Theorem 2. No change is necessary for
the proof. Two small changes of wording are recommended, and two more are optional (Section 10).

**Machine check.** Theorem 2 was also derived in Lean 4 (Mathlib), with the definitions of Section 1.2 of the
paper, from one single hypothesis: the quoted theorem of Rosenthal and of Bourgain, Fremlin and Talagrand
[Ro78, Theorem 2]. Everything else, including the ends (weak topology, closure, scaling, Hahn-Banach), is
proved there. Pisier's theorem is not needed as a hypothesis, because James's argument is included. The files
use only the three standard axioms. See Section 7 for the exact statement and for the differences from the
printed proof.

**Object.** `papers/p003-schauder-bases-radon-nikodym-property.tex`, 913 lines, file time 15:23:28 UTC, PDF of
23 pages, sha256
`9d15ef1ed7340b6493d6f9cd6c1b87ab594a1964589d610b80c0e99ba10bad13`.
Frozen copy: `audit-D/paper-frozen-1523.tex`. All line numbers below refer to this copy, all other numbers are
the printed ones. Read: the statement of Theorem 2, Section 2, Sections 5, 6, 7 with Table 2, Remark 19,
Section 4.4, and all sentences on Theorem 2 in the abstract, Sections 1.2 to 1.6 and the Provenance. (Table 1
belongs to Theorem 1 and was checked in `AUDIT-C.md`.)

**Independence.** Before this verdict I did not open `AUDIT-B.md`, `AUDIT-C2.md`, `BLIND-B2.md`,
`CONSTRUCTOR.md` or `PAPER-NOTES.md`. But I am the auditor of Theorem 1, and for that task I had been asked to
read Sections 1, 9 and 10 of `AUDIT-B.md` (result, fixes and label advice, not the check of the steps); I had
also used its literature section and had read the statement of "Theorem B" in `CONSTRUCTOR.md`. So I knew that the
first audit had been positive, and I had read the paper before. I did not use any argument of the first audit.
The checks below and the Lean files were made from the printed text only.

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
12. **Step C, l. 644. OK. Lean, with the quoted theorem as hypothesis.** See Section 4, point 2.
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
   uses the theorem only for the point 0 and for subsets of B. The scalars are real in Section 5. The quoted
   theorem was read in the source: [Ro78, Theorem 2] is exactly the quoted sentence. The subsequence is chosen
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
   dimensional: a finite-dimensional space has no bounded set like A_0.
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

## 7. Machine check

Folder `audit-D/lean/`: `Sec6.lean`, `Sec7.lean`, `Sec5a.lean`, `Sec5b.lean`, `Sec5c.lean`, `Sec5d.lean`,
`Final.lean` (2761 lines), script `run.sh`, log of a clean rebuild with the hashes `build-log.txt`. Lean 4.36.0,
Mathlib for Lean 4.36.0 (compiled copy on this machine, only read). No `sorry`, no own axioms; `#print axioms`
gives propext, Classical.choice, Quot.sound for every main theorem. The program `leanchecker` accepted all seven
modules. The external type checker `nanoda` 0.4.17, which is independent of the Lean kernel, checked the two final
theorems together with everything on which they depend, including the part of Mathlib that is used ("Checked 38535
declarations with no errors"), with only these three axioms permitted.

**Final statement** (`Final.lean`):

```
theorem theorem2 [CompleteSpace X] (hR : RosenthalBFT) (hX : ¬ CPCP X) :
    ∃ e : ℕ → X, IsBasic 58 e ∧ ¬ PCP (Submodule.span ℝ (range e)).topologicalClosure
```

Here X is a real Banach space, `PCP` and `CPCP` are the definitions of Section 1.2 (all nonempty bounded sets,
Mathlib's weak topology, `Metric.diam`, which is the usual diameter for bounded sets), for the subspace with its
own weak topology, and `IsBasic 58 e` is the definition of a basic sequence with constant at most 58 of Section
1.2. The only hypothesis is

```
def RosenthalBFT : Prop :=
  ∀ (B : Type u) [NormedAddCommGroup B] [NormedSpace ℝ B] [CompleteSpace B] [SeparableSpace B],
    ¬ ContainsL1 B → ∀ S : Set (WeakDual ℝ (B →L[ℝ] ℝ)),
      (∃ C : ℝ, ∀ φ ∈ S, ‖WeakDual.toStrongDual φ‖ ≤ C) → ∀ φ ∈ closure S,
        ∃ s : ℕ → WeakDual ℝ (B →L[ℝ] ℝ), (∀ n, s n ∈ S) ∧ Tendsto s atTop (𝓝 φ)
```

that is, [Ro78, Theorem 2]: if a separable Banach space B does not contain ℓ_1, then every bounded subset of B**
is weak* sequentially dense in its weak* closure. `remark19` is the first part of Remark 19 (X fails the PCP and
does not contain ℓ_1), with the same hypothesis. The hypothesis is a true statement, it is not stronger than the
quoted theorem, and it is used only for the image of D' in B** and for the point 0. I printed the definitions of
Mathlib that occur in these statements (diameter, weak and weak* topology, ℓ_1, closure of a subspace, convex and
separable) from the compiled library; they are the usual ones.

| Paper | Lean | Difference from the printed proof |
|---|---|---|
| (2.1), Lemma 3, Lemma 13(a), Step A | `exists_norming`, `lemma3`, `lemma13a`, `stepA` | explicit factors 1+ε_t |
| Lemma 5 | `lemma5` | none; constant 14, any h_i^t |
| Lemma 6 | `lemma6`, `hasL1n_of_containsL1` | instead of Pisier's theorem: James's argument for spaces that contain ℓ_1 |
| (I_θ), (II_θ), Step B | `PropI`, `PropII`, `stepB` | k+1 instead of k, so that k = 0 is allowed |
| Step C | `seqProp_of`, `stepC` | none |
| Cases 1 and 2, Proposition 14 | `case1`, `case2`, `prop14` | Case 2: one tuple for every value w_i instead of all tuples |
| Lemmas 13(b), 15, 16, 17, Proposition 18 | `null_union`, `Negl.union`, `Negl.move`, `not_negl`, `stable_diff`, `stuck`, `prop18` | none |
| ranks, König's lemma, trees | `tree` | induction over the smallest closed set, no ordinals |
| Lemma 4, (7.3), constant 58 | `adm_step`, `construction` | the constant is carried along block by block |
| stages, (7.4)-(7.6), A_0 | `iterate`, `construction` | offset x_0 instead of a translation |
| Section 2.4, Section 7.3 | `main` | κ is a fixed multiple of Δ |

What the machine check does not cover: the quoted theorem itself, "PCP fails ⇒ RNP fails" (textbook fact), the
statement that a basic sequence is a Schauder basis of its closed span ([LT77, Proposition 1.a.3]), Lemma 4, the
ranks and the use of König's lemma as they are printed (I checked them by hand, items 4, 22, 23), and Section 4.4.
The Lean files were written by the auditor, an AI system. A machine check is not a check by a human.

## 8. Sentences on Theorem 2 outside the proof

| Place | Sentence (shortened) | Judgement |
|---|---|---|
| Abstract, l. 46 | "every real Banach space that fails the convex point of continuity property has a subspace with a Schauder basis that fails the point of continuity property (PCP)" | right |
| Abstract | "The version of the question for the PCP stays open." | right |
| 1.2, l. 81-86 | definitions of PCP, CPCP; RNP ⇒ PCP ⇒ CPCP; the properties pass to subspaces | right |
| 1.3, l. 99 | gives more than Theorem 1 for real spaces that fail the CPCP; no claim that the subspace fails the CPCP | right |
| 1.3, l. 101 | independent of the proof of Theorem 1; uses Section 2 and Sections 5 to 7 | right; I found no reference to Sections 3 or 4 |
| 1.3, l. 101 | "The second proof uses Pisier's theorem and a theorem of Rosenthal and of Bourgain, Fremlin and Talagrand" | right; Pisier's theorem could be avoided (Section 10, no. 3) |
| 1.3, l. 101 | "We do not treat Theorem 2 for complex spaces." | right |
| 1.4, l. 112 | the conclusion was known for spaces with the (∗-K)-property, "see also [GJ95, p. 213]"; closest known result | right; [GJ95, Proposition 5] and the paragraph after it were read again |
| 1.4, l. 117 | new for Theorem 2: Lemma 5, Proposition 14, Section 6 | I found nothing that contradicts it |
| 1.5, l. 137 | "Averages of q successive moves are flat" | misleading: the moves are made at the same point (Section 10, no. 2) |
| 1.5, l. 137 | all other sentences | right |
| 1.6, l. 142 | what follows for the PCP; properties of a counterexample | right; it follows from Theorems 1 and 2, [GM88], [GJ95] and [MP76] |
| 1.6, l. 144 | CPCP version open; [LS11] for spaces without ℓ_1; the converse of Theorem 2 is false [GMS90] | right; [LS11] checked with the review only |
| Section 6, l. 662 | "We use only the completeness of K and Proposition 14." | not complete: diam K ≤ 1 is used too (Section 10, no. 1) |
| Provenance, l. 829 | "The proof of Theorem 2 was audited by one of them" | must be updated after this audit (Section 10, no. 4) |
| 1.5, l. 139 and Provenance, l. 831-833 | other proofs, blind reconstructions | not checked before the first verdict, see the next version of this file |

## 9. Sources

Read in full text or in the relevant part: [Ro78] (Theorem 2, quoted exactly), [BFT78] (3F: the space B_1(X) is
angelic for Polish X; this gives the quoted theorem together with Rosenthal's ℓ_1-theorem), [Ro88b, Lemma 4.5]
(with the remark that it is Bourgain's Lemme 5.5), [GMS90, Introduction, Theorem IV.8, Proposition IV.9(i)],
[GJ95, Proposition 5 and p. 213-214]. [LS11] only in the review of zbMATH. A search for later work on "point of
continuity property" and "subspaces with a basis" found nothing that contains Theorem 2.

## 10. Changes of wording

**No. 1 (recommended).** Section 6, first paragraph, l. 662.
Old: `We use only the completeness of $K$ and Proposition~\ref{prop:local}.`
New: `We use only Proposition~\ref{prop:local}, the completeness of $K$ and $\diam K\le1$.`

**No. 2 (recommended).** Section 1.5, l. 137.
Old: `Averages of $q$ successive moves are flat, and they are again moves, because $K$ is convex.`
New: `Averages of $q$ moves that are made at the same point and chosen one after the other are flat, and they are again moves, because $K$ is convex.`

**No. 3 (optional).** Section 1.3, l. 101.
Old: `The second proof uses Pisier's theorem and a theorem of Rosenthal and of Bourgain, Fremlin and Talagrand (see Section~\ref{subsec:dich}).`
New: `The second proof uses a theorem of Rosenthal and of Bourgain, Fremlin and Talagrand (see Section~\ref{subsec:dich}), and Pisier's theorem, but only for spaces that contain $\ell_1$, where an elementary argument of James would be enough.`
(James's argument is in Ann. of Math. 80 (1964), 542-550. I know this paper only from quotations; the argument
itself is proved in `Final.lean`.)

**No. 4 (necessary when this audit is used).** Provenance, l. 829.
Old: `The proof of Theorem~\ref{thm:cpcp} was audited by one of them, first in an older form with other constants and then as it is printed here.`
New: `The proof of Theorem~\ref{thm:cpcp} was also audited by both of them. One of them checked it first in an older form with other constants and then as it is printed here. The other one, who knew that this audit had been positive but not its details, checked it as it is printed here.`

**Sentence on the machine check**, if the paper wants to mention it (Provenance, after no. 4):
`This auditor also wrote a formal proof in Lean~4 with Mathlib. It derives Theorem~\ref{thm:cpcp}, with the definitions of Section~\ref{subsec:def}, from the theorem of Rosenthal and of Bourgain, Fremlin and Talagrand quoted in Section~\ref{subsec:dich}. This theorem is a hypothesis of the formal proof; everything else is proved. The formal proof follows Sections~\ref{sec:local}--\ref{sec:proof2}, with small changes: it replaces Pisier's theorem by an argument of James, and the ranks and K\"onig's lemma by an induction. Theorem~\ref{thm:main} has not been formalized.`

## 11. What was not checked

- The proof of the quoted theorem of Rosenthal and of Bourgain, Fremlin and Talagrand, and of Pisier's theorem.
- [SA12, Proposición 1.6]: the thesis could not be opened. It is only a second reference for the same fact.
- [GM88, Theorem IV.6], quoted from [LM97, p. 1183]: neither text was open to me in this audit.
- [MP76, Théorème 1.1] and [Bo79, Lemme 5.5] were not opened; the paper marks [Bo79] as known from quotations.
- Whether the constant 58 can be improved.
- Theorem 2 for complex scalars. The paper does not claim it.
