# dpp-duals (P014): hostile audit of the negative answer to Bourgain's question

Object: `targets/dpp-duals/CONSTRUCTOR.md`, version of 22 Dec 2026, 07:46 UTC (md5 5984a03b8126b2e5d69a96835dd2fb59).
Theorem 1 there is Proposition 3 (the sum of the duals fails the property) plus Theorem 9 (the sum of the spaces has it).
Sheet: `problems/p014-l-x-n-dpp-l-x-n-dpp/problem.tex` (6 Dec 2026). Protocol: `AUDIT_PROTOCOL.md`.

Auditor: AI referee, separate from the constructor, 22 Dec 2026. No git command was run. No file in `lean/` was read, and
nothing below relies on the Lean work that LOG.md mentions. My scripts with outputs are in `audit/`, downloads in `audit/refs/`.

The eight points of the assignment: 1 is in Section 2; 2, 3, 4 are steps 1-6, 7-16, 17-22 of Section 3; 5 is steps 23-37 and
Section 4; 6 is steps 37-42; 7 is Section 5; 8 is Section 6.

Notation is that of CONSTRUCTOR.md: η_l = 1/(4l), Π_m = Π_{l≤m}(1+η_l), ε_m = (Σ_{l>m}η_l²)^{1/2}, Y = (⊕X_L)_∞, W = (⊕X_L^*)_∞.
DPP = Dunford-Pettis property.


## 0. Bottom line

| | Statement | Verdict |
|---|---|---|
| First half | W, the ℓ_∞-sum of the duals X_L^*, fails the DPP (Proposition 3) | **VALID** |
| Second half | Y, the ℓ_∞-sum of the X_L, has the DPP (Theorem 9, for every sequence (L_n)) | **VALID** |

- Theorem 1 answers Bourgain's question exactly as he asked it. The answer is no.
- I derived every step again by hand, in two separate passes, constants included. I found no error and no gap.
- Every finite inequality on the critical path was also tested with my own code; Lemma 1(c) and Lemma 4 in the worst case, Lemma 4
  also in exact arithmetic. All hold with room.
- Five attempts to break the second half fail, each for a reason that the proof predicts. For a neighbouring family where the
  statement is false (ℓ_1-sums of many copies of X_L) the proof breaks down, at Lemma 4 and nowhere else.
- I found no earlier answer in the literature.

**The three most serious issues.** None is an error in the proof.

1. **Novelty rests on a search.** Talagrand's paper (Israel J. Math. 44 (1983)) is closed access; I saw its abstract, its
   reference list and the definition of his space, not the full text. Pages 107-109 ("Some related open problems") of
   Cembranos-Mendoza, Lecture Notes in Math. 1676, were not accessible either. The last source I found that mentions the
   question is from 1994. So the sheet may say "we found no earlier answer", not "first solution".
2. **The sheet misquotes the question.** The page image has (X_n), not (X_j). The sheet's remark "The mixed indices j/n are as
   printed" is wrong, and its Question environment contains a fragment of the quotation and of an OCR remark. This must be
   corrected together with the status (list in Section 7).
3. **Scope.** The second half stands or falls with Lemma 4. I checked it by hand, in exact arithmetic and in the worst case, but
   the whole proof is AI-generated and not peer reviewed, and the sheet must say so. Two statements in Section 6 are not proved:
   the last sentence of 6.2 (Ση_l² < ∞ is "close to necessary") and 6.4 (constant η_l). They must not be quoted as results.

**Public sentence that I would accept for the sheet:**

> Answered in the negative (AI-generated proof, December 2026, checked by a separate AI referee, not peer reviewed). For L = 1, 2, ...
> let X_L be the space of real functions f on {0,1}^L (dimension 2^L) with the norm ‖f‖ = V_∅(f), where V_t(f) = |f(t)| for
> t ∈ {0,1}^L and V_s(f) = ½(V_{s0}(f) + V_{s1}(f)) + |V_{s0}(f) − V_{s1}(f)| / (8(|s|+1)) for 0-1 sequences s of length |s| < L.
> Then the ℓ_∞-sum of the spaces X_L has the Dunford-Pettis property and the ℓ_∞-sum of their duals X_L^* does not. We found no
> earlier answer in the literature; Castillo and González (1994, Question 1(a)) list the question as open.


## 1. Claim as stated

> "**Theorem 1.** The space Y = (⊕_{L≥1} X_L)_∞ has the Dunford-Pettis property. The space W = (⊕_{L≥1} X_L^*)_∞ does not have the
> Dunford-Pettis property."

X_L is the space of real functions on {0,1}^L with the tree norm ‖f‖_L = V_∅(f), V_t = |f(t)| at the leaves,
V_s = ½(V_{s0}+V_{s1}) + ½η_{|s|+1}|V_{s0}−V_{s1}|. Only 0 < η_l ≤ 1/4, Ση_l = ∞ and Ση_l² < ∞ are used.

Quoted as known: Mazur's theorem, the Riesz representation theorem (also on βℕ), Grothendieck's theorem that ℓ_∞ has the DPP (with
a proof in 5.7). These are used correctly, see steps 23, 24, 28.


## 2. Does it answer the sheet's question?

| Source | Text |
|---|---|
| Page image (Proc. AMS 81 (1981), p. 272, Section 4, Remark 4; `audit/refs/p8q-8.png`) | "So far, we do not know the answer to the following question: Suppose (X_n) a sequence of finite dimensional Banach spaces such that ⊕_∞ X_n is D-P. Does ⊕_∞ X_n^* then have the D-P property?" |
| Sheet | "Suppose (X_j) a sequence of finite dimensional Banach spaces such that ⊕_∞ X_n is D-P. Does ⊕_∞ X_n^* then have the D-P property?" |
| Theorem 1 | (⊕_{L≥1} X_L)_∞ has the DPP and (⊕_{L≥1} X_L^*)_∞ does not have it, dim X_L = 2^L. |

**Yes, exactly.** Details:

- *Index.* It is n in both sums and in "(X_n)". The j on the sheet is an OCR artefact.
- *Spaces.* "A sequence of finite dimensional Banach spaces", with no restriction on dimension, symmetry or nestedness. The scalar
  field is not specified. Theorem 1 is for real scalars; 6.1 covers complex scalars and is correct (step 38).
- *Definition of the property* (p. 265): "for all weakly null sequences (x_n) in X and (x_n^*) in X^*, we have that lim x_n^*(x_n) =
  0". This is the definition in CONSTRUCTOR.md, Section 0. Weakly null in X^* means against X^**. Proposition 3 respects this
  (step 15).
- *Sum.* ⊕_∞ is "the l^∞-sum" (p. 266), not the c_0-sum.


## 3. Step-by-step check

### Section 1 (the spaces)

1. **(1.1), lattice norm. OK.** ½(a+b)+½η|a−b| is the maximum of two linear forms with coefficients ½(1±η) ∈ [3/8, 5/8]. Positive
   coefficients give monotonicity and the triangle inequality by backward induction. V_s(f) = 0 forces f = 0 on [s].
2. **1.2, levels. OK.** Above level m the recursion is that of X_m with the same η_1, ..., η_m. The consequence "V_s(f) ≤ V_s(g) +
   δV_s(h) on level m implies ‖f‖ ≤ ‖g‖ + δ‖h‖" needs only the monotonicity and the triangle inequality of ‖·‖_m.
3. **1.3, (1.2). OK.** q_u(0) runs through an interval whose ends are the two choices σ = ±1, and a linear function is largest at an
   end. The optimal Q takes the maximizing end in every node, so it works for all nodes at once. Q([s]) ≥ (3/8)^{|s|}.
4. **1.4, X_M is 1-complemented in X_L. OK.** V_s(Jf) = |f(s)| for |s| = M. |(Rg)(s)| ≤ V_s(g) is (1.2) for the uniform measure.
   RJ = id.
5. **1.5, atoms and (1.3). OK.** ‖1_{t}‖ = Π_l ½(1+η_l) = 2^{−L}Π_L. |w_t(f)| = ‖f1_{t}‖ ≤ ‖f‖ and w_t(y_t) = 1 give ‖w_t‖ = 1.
6. **(1.4). OK.** a+b+η|a−b| = (1+η)(a+b) − 2η min(a,b).

### Section 3 (the sum of the duals fails)

7. **Lemma 1(a). OK.** T meets both [b0] and [b1]; the larger part has at least n/2 elements; one point of the other part is added.
8. **Lemma 1(b). OK.** U does not change along nodes with one empty child. At b_i the loss is at most (2η/(1+η))a_i ≤ 0.4a_i, which
   gives the factor 0.6. The dual bound follows from f1_C = Σ_i w_{c_i}(f)y_{c_i}.
9. **Lemma 1(c). OK.** Each removed comb has more than ½log_2 n elements, so there are at most 2n/log_2 n of them; the rest is at
   most √n ≤ 2n/log_2 n. The bound is far from sharp: for n = 2^k ≤ 4096 the exact maximum is Π_k (test t2). This is harmless.
10. **Lemma 2 and (3.1). OK.** Σ_s Var(n_s) ≤ n; 2^m ≤ √n for m = ⌊½log_2 n⌋.
11. **Criterion (3.2). OK.**
12. **Proposition 3, set-up. OK.** A coincidence has probability at most ½N²2^{−L_N} ≤ ½, hence the factor 2. The injection
    (N,ω) ↦ L(N,ω) ≥ L_N exists because each ω may use any of infinitely many integers. R^* is isometric with left inverse J^*, so W'
    is a 1-complemented subspace of W up to isometry.
13. **v_i lies in (W')^*. OK.** The limit along 𝒰 of the bounded numbers E_ω⟨y_{t_i(ω)}, z(N,ω)⟩ is linear in z ∈ W' and bounded by
    ‖z‖. So v_i is a functional on the whole space W', not only an element of a predual. v_i(u_i) = 1 because every term is 1.
14. **(u_i) is weakly null in W'. OK.** The bound max(n^{−1/2}, 12/log_2 n) holds in every coordinate (N,ω), for every F.
15. **(v_i) is weakly null in (W')^*. OK.** This was the point to be checked with care. (3.2) is applied in the Banach space
    (W')^*, so it gives convergence against (W')^{**}, as the DPP requires. The norm of (1/n)Σ_F v_i is at most the limit of
    E_ω‖(1/n)Σ_F y_{t_i(ω)}‖ ≤ 2·2/Π_{⌊½log_2 n⌋}. Only the mean over ω enters.
16. **Conclusion. OK.** W' fails the DPP, and the DPP passes to complemented subspaces.

### Section 4 (near additivity)

17. **Lemma 4, kernel. OK.** q_u is a convex combination of two admissible kernels, so it is admissible and D^f_u, D^g_u ≥ 0 by (1.1).
18. **Identity for D_u. OK.** q^f−q = (1−λ)(q^f−q^g), q^g−q = −λ(q^f−q^g) and (1−λ_u)a_{ui} − λ_ub_{ui} = (λ_{ui}−λ_u)A_{ui}.
19. **(4.1). OK.** |q^f−q^g| ≤ η and q ≥ ½(1−η) ≥ 3/8.
20. **(4.2). OK.** 2λ_uD^f_u − λ_u²D_u ≤ 2D_u because 0 ≤ λ_u ≤ 1 and 0 ≤ D^f_u ≤ D_u.
21. **Summation. OK.** The telescoping sum is at most E A(L) + 2Λ = A_s + Λ ≤ 2A_s. Cauchy-Schwarz with weight A(l+1) and E A(l+1) ≤ A_s
    gives Λ ≤ (8/3)√2 ε_mA_s ≤ 3.78 ε_mA_s. Finally E A(L) ≤ V_s(f+g) by (1.2).
22. **Lemma 5. OK.** β_m depends on m only, not on L.

### Section 5 (the sum of the spaces has the property)

23. **Fact A. OK.** |φ(x_i)| → 0 pointwise and boundedly on the weak* compact dual ball, so weakly in C(K); then Mazur. It is used in
    Y and in Y^*, always for a subsequence of a weakly null sequence.
24. **Fact B and 5.7. OK.** The proof in 5.7 is complete and uses only Fact A and Lemma 7, so there is no circle.
25. **The measures |φ|. OK.** The unit ball of P_{M∪M'}Y is the sum of the unit balls of P_MY and P_{M'}Y, so |φ| is additive. No
    formula φ = (φ(n))_n is used anywhere, so functionals that are not countably additive are covered.
26. **Lemma 6. OK.** Case 1 (L_n bounded on a member of 𝒰, which includes principal 𝒰) is an argument in one finite dimensional space.
    In case 2 the limits V_s(x) along 𝒰 satisfy the same recursion, the function F_l is monotone and homogeneous, and Lemma 4 passes
    to the limit. The downward induction is correct; the constant is ¾·¾ = 9/16 ≥ ½.
27. **Lemma 7. OK.** The sets M'_k are disjoint, |φ_{i_k}|(M'_k) ≥ γ − γ/6 > γ/2, and passing to subsequences only improves 3^{−k}γ.
28. **Lemma 8. OK.** The i_k are pairwise different because ε ≤ 1. (5.2) holds because |ξ^{i_k}| > 3^kε^{−1}|ξ^{i_j}| on S^k. The set of
    ultrafilters that contain infinitely many N_k has measure at least κ, so one such 𝒰 exists. It is chosen after (i_k), which is
    legitimate, since Lemma 6 is applied to this one 𝒰. The end is ε/4 + ε/6 = 5ε/12 < ε/2.
29. **5.4, constants. OK.** γ = ε = ρ/64, then κ, then θ, then C. All of them are fixed before the induction.
30. **5.5, big and small members, (5.7). OK.** (5.6) gives 2d_jβ_mC ≤ ρ/128. If L_n < m, all members are points and are big.
31. **5.5, K = ΓA, (5.8), (5.9). OK.** ‖K_n‖ ≤ 2, ‖A‖ ≤ 1, ‖Γ‖ ≤ 2d(8/3)^m. One index i_{j+1} works for all coordinates n at once,
    because K factors through (ℓ_∞)^d with d independent of n. This is the use of Grothendieck's theorem.
32. **5.5, f^{j+1}, (5.10), (a). OK.** 1_{T∖Z}𝔼_μ[g|𝒢]θ = Kψ on the big members; |f^{j+1}| ≤ 1; at most 2/τ+1 values of g̃.
33. **5.5, (b). OK.** h = ½θ1_{D∩[s]}(1+ef) ≤ θ because |f| ≤ 1. The mean of θf over D∩[s] is 0. There are at most d_j sets D and
    c_D ≤ 2^j, so the error is 2^{j+1}d_jβ_mC ≤ 2^{−j−1}C.
34. **5.5, (c). OK.** The errors are 3ρ/64 + 3ρ/64, then ρ/64 from (5.9) and 3ρ/64 from (5.4). So ⟨2f^{j+1}θ, φ_i⟩ ≥ 54ρ/64.
35. **5.6. OK.** The f^j do not depend on the signs, so E[e_jR] = f^jθ. ‖R‖ ≤ 2C. The contradiction is ρ/4 ≤ ρ/8.
36. **Order of the choices, dependence on n. OK.**

    | Object | Chosen from | Depends on n? |
    |---|---|---|
    | d_j | step j | no |
    | m | j, d_j, C, ρ | no (β_m does not depend on L_n) |
    | 𝒢_n, Z_n, K_n | m, 𝓕^j_n, θ_n, Q_n | yes, with at most d = 2^md_j members |
    | bounds of K, A, Γ | m, d | no |
    | i_{j+1} | K, all coordinates at once | no |
    | f^{j+1}_n, 𝓕^{j+1}_n | i_{j+1}, τ = ρ/(64C) | yes, with at most d_{j+1} members |
    | d_{j+1} = ⌊d(2/τ+1)⌋ | d, τ | no |

37. **Theorem 9 for arbitrary (L_n). OK.** Bounded, repeated and zero values L_n are covered (Lemma 6, case 1; m_n = min(m, L_n)).

### Sections 6 and 7

38. **6.1, complex scalars. OK.** The constants in both isomorphisms (with Y⊕Y and W⊕W) are uniform in L.
39. **6.2, other weights.** The two statements and the case Ση_l < ∞ are OK. The last sentence is an expectation: NOT PROVED, not used.
40. **6.3, finite ℓ_1-sums destroy the property. OK.** I checked (3.2) for both sequences, including the sets F with few elements ≤ N.
41. **6.4, constant η_l.** A sketch, and marked as one: NOT PROVED, not used. I believe the statement (see 4.2, attack 2).
42. **Section 7, reverse implication. OK.** Put X'_L = X_L^*. Then (⊕X'_L^*)_∞ = Y has the DPP and (⊕X'_L)_∞ = W does not.


## 4. Where the asymmetry enters, and attempts to break the second half

### 4.1 The asymmetry

- In W the pair is: w_{t_i}, small averages for *every* ω, and y_{t_i}, small averages only in the *mean* over ω. The mean is allowed
  because the v_i live in W^*, where one can average over the coordinates ω.
- In Y the roles are exchanged: y_{t_i} would have to be weakly null in Y, so uniformly over the coordinates. It is not. For every
  finite F some coordinate ω has (t_i)_{i∈F} in comb position, and there the y_{t_i} are 2-equivalent to the basis of ℓ_1.
- Restricting to typical ω does not help. That is Lemma 6: fix an ultrafilter first, then choose a subsequence that depends on it. Far
  from the root positive elements of X_L add up (Lemma 4), so a lower ℓ_1-estimate survives.
- **Lemma 4 is the step that has no analogue for X_L^*.** The dual norm has a recursion of the same kind, n_s = max( ½(n_{s0}+n_{s1}),
  max(n_{s0},n_{s1})/(1+η) ) after normalization (my formula, test t1). But for functionals f, g carried by the two children of a
  node and normalized there, n_s(f+g) = 1 and n_s(f)+n_s(g) = 2/(1+η), at every distance from the root. On combs the w_t behave like
  the basis of c_0, so Lemma 6 is false for the duals. Lemma 4 enters Section 5 through Lemma 5 ((5.7) and (b)) and Lemma 6 (Lemma 8).

### 4.2 Attacks (`audit/t5_attacks.py`)

1. *The pair that kills W, used in Y with typical ω.* For N = 1024 random atoms the best 64 of them have an average of norm 0.86, the
   best 256 one of 0.75, against 0.62 and 0.57 for random choices. So large ℓ_1-like subfamilies are always present. Fails.
2. *One deterministic choice: independent atoms below all 2^M nodes of level M* (the mechanism of 6.3 and 6.4). For each fixed n this
   needs M → ∞. But the smallest norm of an average of n atoms below level M is 1/Π_{l=M+1}^{M+log_2 n}(1+η_l) (exact minimum over
   all n-sets, n = 4, 16, ..., 1024, 13 levels below M). For n = 1024 this is 0.50, 0.75, 0.89, 0.965, 0.991 for M = 0, 4, 16, 64,
   256. The gain disappears. Fails. For constant η it does not disappear, so the decrease of η_l is really used.
3. *Rademacher functions r_i.* They are weakly null in Y: ‖(1/n)Σ_F r_i‖ ≤ n^{−1/2} + mean_F η_i. But the functionals r_i dP are not:
   testing with Π_{i∈F}(1+r_i) gives ‖(1/n)Σ_F r_i dP‖ ≥ 1/Π_{i∈F}(1+η_i), which stays above 0.62 for F ⊂ {1, 2, 4, 8, ...}. Fails.
4. *Uniformly complemented ℓ_2^k.* They would contradict Theorem 9. The natural candidate, the orthogonal projection of X_L onto k
   Rademacher functions, has norm at least c√k/Π_k → ∞ (test function Π(1+r_i)). Fails.
5. *Negative control.* ℓ_1^{2^k}(X_L) is the same tree with k more levels on top, with η = 0 there. By 6.3 (and also by Proposition A in
   `targets/scout-analysis/p014-idea/IDEA.md`) the ℓ_∞-sum of such spaces fails the DPP for suitable k → ∞. The proof of Theorem 9
   must break for them, and it does, at one place: below level k the loss in Lemma 4 is that of X_L at its root, 0.207 in the worst
   case for L = 12, for every k. So no β_m is small uniformly in the coordinates. If k stays bounded, these spaces are uniformly
   isomorphic to X_{L+k} (the weights differ by a summable amount), and Theorem 9 applies. The border is where it should be.

### 4.3 Comparison with Bourgain's proof for ⊕_∞ L^1 (Section 2 of his paper)

| Bourgain | CONSTRUCTOR.md | Difference |
|---|---|---|
| Lemma 3 (equicontinuity of the \|η\|) | Lemma 7 | none of substance |
| Lemma 4 (control function) | Lemmas 6 and 8 | He takes sets M_i with the finite intersection property and one n in the intersection, because L^1-norms of disjoint pieces add up. For X_L this fails near the root, so one ultrafilter and a further subsequence are needed. |
| Lemma 5 (θ, martingale differences) | 5.4, 5.5 | Same operator through a finite sum of copies of ℓ_∞. New: big and small members, and mean zero on the first m levels. |
| ‖R‖ = ‖θ‖ for the Riesz products | (b) | Equality is replaced by an error 2^{−j}C in step j. |

For η_l = 0 (X_L = L^1 of a finite set) the text reduces essentially to his proof.


## 5. Computations rerun

**Constructor's scripts.** `checks/sanity.py` and `checks/sanity2.py`, copied and rerun: the outputs are identical to `sanity.out` and
`sanity2.out` (`audit/sanity.rerun.out`, `audit/sanity2.rerun.out`). They test what CONSTRUCTOR.md, Section 8 says. In
`sanity2.out` the labels "(5.6)" and "(5.8)" mean (5.8) and (5.10) of the text.

**Own scripts** (written without using the constructor's code; one core, three minutes in all; a second run gave identical outputs):

| Script | Method | Result |
|---|---|---|
| `t1_norm_duality.py` | Recursion against the maximum over all extreme admissible measures (exact, L ≤ 3). A recursion of my own for the dual norm against linear programming (L ≤ 5). All facts of Section 1 (exact, 300 cases, L ≤ 7). | all agree |
| `t2_lemma1_lemma2.py` | Exact maximum of ‖Σ_T b_tw_t‖ over ALL n-sets T by dynamic programming, L = 12, all n ≤ 4096. Combs. Lemma 2 exactly for L ≤ 3, n ≤ 4, and by simulation up to L = 60, n = 16384. | Lemma 1(c): at most 0.12 of the bound. Lemmas 1 and 2 hold. For n = 1024 the averages in Proposition 3 are 0.002 (sup, w-side) and 0.53 (mean, y-side). |
| `t3_lemma4.py` | Lemma 4: worst case over f, g by dynamic programming (L = 12 and 40); the extremal pairs rebuilt and evaluated exactly; every displayed formula of the proof in exact fractions on 3000 pairs; hill climbing. | Largest loss 0.98 ε_m; the lemma allows 4ε_m. For L = 12 the loss is 0.207 at m = 0 and 0.069 at m = 4. |
| `t4_section5.py` | Lemma 5, small members, (5.8), (5.10), steps (b) and (c), exactly on 700 trees (L ≤ 7) and with thin sets for L = 12; the combination in Lemma 6; Riesz products on one tree. | All hold. ‖K‖ ≤ 1.12 seen (2 allowed). |
| `t5_attacks.py` | Section 4.2. | see there |

- The y-side of Proposition 3 converges very slowly, like (log n)^{−1/4}, so the computations illustrate it but do not prove it.
- Small members are rare in trees of this size (14 cases in t4, 5 in the constructor's test). Their treatment rests on the proof,
  step 30, which is short and correct.


## 6. Literature check

**No earlier answer found.** What was searched (lists in `audit/refs/`):

- OpenAlex: 168 distinct works that cite Bourgain 1981, Talagrand 1983 or one of six related papers. All titles and the relevant
  abstracts read.
- zbMATH Open: 871 documents (works citing seven key papers, and everything with "Dunford-Pettis"), reviews searched by key words.
- arXiv: all 97 records with "Dunford-Pettis" in the metadata, up to December 2026. In addition a number of web searches.

| Source | What it gives | Answers the question? |
|---|---|---|
| J. M. F. Castillo, M. González, Acta Univ. Carolin. Math. Phys. 35 (1994), 5-12, Question 1(a) (dml.cz/dmlcz/702008) | States the question as open. Last source found that mentions it. | no |
| J. M. F. Castillo, M. González, Three-space Problems in Banach Space Theory, Lecture Notes in Math. 1667 (1997), Section 6.6 (text extract) | "It is an open problem to know when the DPP passes from X to X*"; sums of finite dimensional spaces are not mentioned. | no |
| J. M. F. Castillo, M. González, Bull. London Math. Soc. 27 (1995), 599-605 (abstract only) | Nothing on the question. | no |
| M. Talagrand, Israel J. Math. 44 (1983), 317-321 (abstract, reference list; definition of the space from J. Rodríguez, arXiv:1611.07199, Section 2.1) | A space E with E^* Schur such that C([0,1],E) and L^1([0,1],E^*) fail the DPP. Bourgain 1981 is not in the reference list. | no, see below |
| M. Talagrand, Ann. Sci. ENS (4) 17 (1984), 433-438 | Spreading models in L^1(E). | no |
| P. Cembranos, Bull. Austral. Math. Soc. 28 (1983), 175-186 | C(K,E) for scattered K. | no |
| C. Stegall 1972 (as quoted in several papers); C. Núñez, Portugal. Math. 46 (1989), 131-135 | ℓ_1(ℓ_2^n) and its dual; the bidual of Talagrand's space contains a complemented ℓ_2. | no |
| M. D. Contreras, S. Díaz, Bull. Austral. Math. Soc. 53 (1996), 131-134; Michigan Math. J. 46 (1999), 123-141 | L_∞(μ,X) against ℓ_∞(X); "local property (P)" for ultrapowers. The question is not mentioned in either. | no |
| M. González, J. M. Gutiérrez, Math. Proc. Cambridge Philos. Soc. 131 (2001), 185-192; F. Cabello Sánchez, R. García, Rev. Mat. Iberoam. 21 (2005), 843-861 | Question 1(b) of 1994: (c_0 ⊗_π c_0)^{**} fails the DPP. | no |
| F. Cabello Sánchez, D. Pérez-García, I. Villanueva, J. London Math. Soc. 74 (2006), 512-526 | This bidual is an ℓ_∞-sum of the spaces ℓ_∞^n ⊗_π ℓ_∞^n, which contain uniformly complemented ℓ_2^n. So both sums fail there. | no |
| R. Cilia, J. M. Gutiérrez, Publ. Math. Debrecen 69 (2006), 433-450; I. Ghenciu, Colloq. Math. 125 (2011) | Duals of tensor products and of polynomial spaces. | no |
| M. Kačena, O. Kalenda, J. Spurný, Adv. Math. 234 (2013), 488-527, Example 10.1 | c_0-sum of renormings of c_0 that separates two *quantitative* versions of the DPP. Closest known asymmetry. | no |
| S. Astashkin, K. Leśnik, L. Maligranda, arXiv:1512.03336 | Cesàro and Tandori spaces; uses Bourgain's positive results. | no |
| arXiv:2609.28842, 2610.36194, 2611.29017 (all 2026) | The DPP of Lipschitz-free spaces and of martingale spaces on a tree with the L^1 norm (single spaces, no ℓ_∞-sums). | no |

**Talagrand's space does not give the answer.** Its norm is sup_n (Σ_{|s|=n} sup_{t⪰s}|x(t)|²)^{1/2} on the dyadic tree. The unit vectors of
level n span a 1-complemented isometric copy of ℓ_2^{2^n}. Hence for the finite dimensional sections E_n both (⊕E_n)_∞ and (⊕E_n^*)_∞
contain a complemented ℓ_2 and fail the DPP. But the idea of the first half (random nodes of a tree, weakly null only in the mean) is
the mechanism of his example. CONSTRUCTOR.md, Section 9, says this, and a paper should say it, too. New here are the norm and the proof
that the other sum has the property.

**Warning.** Automatic summaries of web searches claimed three times that the question was answered (by Talagrand 1983, by
(c_0 ⊗_π c_0)^{**}, by ℓ_2^n). All three claims are wrong for the reasons given above.


## 7. Verdict

**First half (W fails the DPP): VALID. Second half (Y has the DPP): VALID.** The proof needs no change.

Optional improvements of the text (none affects correctness):
- 3, proof of Proposition 3: say that (3.2) is applied to (v_i) in the Banach space (W')^*, so against (W')^{**}.
- 5.2: say that weakly null sequences are bounded.
- 6.2 and 6.4: keep the words "I expect" and "sketch" in every later version, or leave both out.
- 9: add the reason why Talagrand's space does not answer the question (it is in LOG.md and NOTE.md only).
- `checks/sanity2.py`: adapt the two equation numbers.

**Corrections needed on the sheet, together with the public sentence of Section 0:**
1. Quotation: "(X_j)" becomes "(X_n)"; delete "The mixed indices j/n are as printed."
2. Question environment: replace the fragment by the full question: "Let (X_n) be a sequence of finite dimensional Banach spaces such
   that ⊕_∞X_n has the Dunford-Pettis property. Does ⊕_∞X_n^* then have the Dunford-Pettis property?"
3. Definitions: add the definition of the property (p. 265) and of ⊕_∞, the ℓ_∞-sum (p. 266).
4. "OPEN", "What remains", "Most recent source confirming openness" and "No progress yet" have to be updated.

**What I did not check:** the Lean files; the full text of Talagrand 1983; Lecture Notes in Math. 1676, pp. 107-109; the sketch in 6.4.
