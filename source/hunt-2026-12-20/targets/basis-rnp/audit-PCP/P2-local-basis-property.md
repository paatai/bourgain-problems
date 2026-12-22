# The stronger statement in PCP-NOTES.md, Step 14 (V31): a written-out proof

22 December 2026, written by the auditor of `PCP-PARTIAL.md` after the audit. **Not part of the audited file. Nobody else has checked this text.**
The idea (Haar functions and a spreading unconditional norm) is the constructor's: `PCP-NOTES.md`, (V31). The details and the constants are mine.
Numerical test of Steps 3 and 4: `check_P2.py`, `check_P2.out`.

Real or complex scalars. "F is C-isomorphic to a subspace of Z" means: there is a linear map J : F → Z with C^{-1}‖x‖ ≤ ‖Jx‖ ≤ ‖x‖.

## Statement

**Proposition.** Let C ≥ 1. Let X be an infinite-dimensional Banach space such that every finite-dimensional subspace of X is C-isomorphic to a subspace of every finite-codimensional subspace of X.
Let X_0 be a finite-codimensional subspace of X and F ⊂ X_0 a finite-dimensional subspace. Then there is a finite-dimensional space G with F ⊂ G ⊂ X_0 that has a basis with constant ≤ K := 16(7C+9).

So X has the property (*-K) of Girardi and Johnson (Canad. Math. Bull. 38 (1995), p. 211), with Z = X_0 itself. Their Proposition 5 gives:

**Corollary (Theorem P2 of the notes).** If such a space X fails the PCP, then X has a subspace with a Schauder basis that fails the PCP.

A complete proof of the Corollary without a reference: use the tree construction of `PCP-PARTIAL.md` and take for E_{n+1} the space G of the Proposition for F = span{w' : w ∈ W} ⊂ X_0.

This contains Theorem P: if X contains C-copies of all ℓ_p^n(F), then so does every finite-codimensional subspace (Preparation 1 in `PCP-PARTIAL.md`), and n = 1 gives F itself.
It also contains the case of Girardi and Johnson that X contains the spaces ℓ_∞^n uniformly.

## Proof

Let D = dim F ≥ 1 and let (x_l, x_l^*), l ≤ D, be an Auerbach basis of F. Put |x|_2 = (Σ_l |x_l^*(x)|²)^{1/2}. Then |x|_2 ≤ D^{1/2}‖x‖ and ‖Σ t_l x_l‖ ≤ D^{1/2}(Σ|t_l|²)^{1/2}.
Fix h with 2^{h/4} ≥ 10 D^{3/2}. Let 𝒯 be the set of the m = 2^h − 1 dyadic intervals I ⊂ [0,1) with |I| > 2^{-h}. The level of I is j if |I| = 2^{-j}; 0 ≤ j < h. Number them, i(I) ∈ {1,…,m}, such that i(I) < i(I') if the level of I is smaller.

**Step 1: copies of F and of a Hilbert space.** There are linear maps J'_1,…,J'_m : F → X_0 and S : ℓ_2^{mD} → X_0 with the following properties. For a = (a_1,…,a_m) ∈ F^m put N(a) = ‖Σ J'_i a_i‖.

- (i) ‖J'_i x‖ ≤ 2‖x‖, and max ‖a_i‖ ≤ 4C N(a).
- (ii) N((θ_i a_i)) ≤ 1.001 N(a) if all θ_i ∈ [0,1], and ≤ 2.002 N(a) if all θ_i ∈ [−1,1].
- (iii) If A ⊂ {1,…,m}, σ : A → {1,…,m} is strictly increasing and a' has the entry a_i at the place σ(i) (i ∈ A) and 0 elsewhere, then N(a') ≤ 1.003 N(a).
- (iv) ‖x + Σ J'_i a_i + Sb‖ ≤ ‖x‖ + N(a) + |b| ≤ 16 ‖x + Σ J'_i a_i + Sb‖ for x ∈ F, a ∈ F^m, b ∈ ℓ_2^{mD}.

*Proof.* Choose one after the other linear maps J_i : F → X_0, i = 1, 2, …, with C^{-1}‖x‖ ≤ ‖J_i x‖ ≤ ‖x‖, and finite sets Φ_0 ⊂ Φ_1 ⊂ … in B_{X^*}, such that ‖y‖ ≤ 2 max_{φ∈Φ_i}|φ(y)| for y ∈ F + J_1F + … + J_iF, and φ∘J_k = 0 for φ ∈ Φ_i and k > i. This is possible by the hypothesis. Hence

(1) ‖y‖ ≤ 2‖y+z‖ for y ∈ F + J_1F + … + J_iF and z ∈ span ∪_{k>i} J_kF.

Let ε > 0 and L ∈ ℕ. By Ramsey's theorem, applied to the points of finite nets, we may pass to a subsequence and assume

(2) | ‖Σ_{i≤q} J_{n_i}a_i‖ − ‖Σ_{i≤q} J_{n'_i}a_i‖ | ≤ ε max‖a_i‖ for q ≤ 2m, n_1 < … < n_q, n'_1 < … < n'_q, a_i ∈ F.

Put J'_i = J_{2i} − J_{2i−1}. The block of Σ J'_i a_i with the number 2i−1 is −J_{2i−1}a_i. By (1) block projections have norm ≤ 4. So C^{-1}‖a_i‖ ≤ 4N(a). This is (i).

Let i_0 ≤ m. By (2), for s = 1,…,L,
‖Σ_{i<i_0} J'_i a_i + (J_{2i_0−1+s} − J_{2i_0−2+s})a_{i_0} + Σ_{i>i_0} (J_{2i+L} − J_{2i−1+L})a_i‖ ≤ N(a) + ε max‖a_i‖.
Take the mean over s. The middle terms telescope to L^{-1}(J_{2i_0−1+L} − J_{2i_0−1})a_{i_0}, which has norm ≤ (2/L)‖a_{i_0}‖. With (2) again: if a_{i_0} is replaced by 0, then N increases by at most (2ε + 2/L) max‖a_i‖.
Repeat this for the elements of {1,…,m} ∖ A. By (i), N(1_A a) ≤ (1 + 4Cm(2ε + 2/L)) N(a) ≤ 1.001 N(a) for all A ⊂ {1,…,m}, if ε is small and L is large. Sequences θ in [0,1]^m are convex combinations of the sequences 1_A. This gives (ii). (iii) follows from (2), (i) and (ii).

Let Φ' ⊂ B_{X^*} be finite with ‖y‖ ≤ 2 max_{φ∈Φ'}|φ(y)| for y ∈ F + J_1F + … + J_{2m}F. By Dvoretzky's theorem there is S : ℓ_2^{mD} → X_0 ∩ ∩_{φ∈Φ'} ker φ with ½|b| ≤ ‖Sb‖ ≤ |b|. For w = x + Σ J'_i a_i + Sb we get ‖x + Σ J'_i a_i‖ ≤ 2‖w‖, ‖x‖ ≤ 4‖w‖, N(a) ≤ 6‖w‖ and |b| ≤ 2‖Sb‖ ≤ 6‖w‖. This is (iv). ∎

**Step 2: the space G.** Let h_I = |I|^{-1/2}(1_{left half of I} − 1_{right half of I}). Let E be the space of the functions a : [0,1) → F that are constant on the intervals I_k = [(k−1)2^{-h}, k2^{-h}), 1 ≤ k ≤ 2^h. Every a ∈ E has the form
a = a_∅ + Σ_{I∈𝒯} h_I a_I with a_∅ = ∫a and a_I = ∫ h_I a. Write lev(I) for the level of I, N(a) for N of the sequence (a_I) in the order i(I), and put

ℋ(a) = (Σ_I 2^{lev(I)/2} |a_I|_2²)^{1/2},  ⦀a⦀ = ‖a_∅‖ + N(a) + D^{-1}ℋ(a),
Va = a_∅ + Σ_I J'_{i(I)} a_I + D^{-1} S( (2^{lev(I)/4} x_l^*(a_I))_{I,l} ).

By (iv), ‖Va‖ ≤ ⦀a⦀ ≤ 16‖Va‖. Let G = V(E) ⊂ X_0. The constant function with value x ∈ F is mapped to x. So F ⊂ G.

**Step 3: stopping.** Let t = k2^{-h}, 1 ≤ k < 2^h, and T_t a = 1_{[0,t)}a. *Claim:* ⦀T_t a⦀ ≤ (7C+6)⦀a⦀.

Let c_1 ⊃ c_2 ⊃ … ⊃ c_h be the intervals in 𝒯 that contain t; the level of c_i is i−1. Put b = T_t a. If t ∉ I, then 1_{[0,t)}h_I is 0 or h_I. So b_I = θ_I a_I with θ_I ∈ {0,1} for the I that are not in the chain, and these a_I do not occur in the other b_{I'}. For the chain let h_{c_0} = 1, a_{c_0} = a_∅ and q_{ii'} = ∫_0^t h_{c_i}h_{c_{i'}}. Then b_{c_i} = Σ_{i'≥0} q_{ii'} a_{c_{i'}}. Let i < i'. On c_{i'} the function h_{c_i} is constant, with absolute value 2^{(i−1)/2} (or 1 if i = 0), and |∫_0^t h_{c_{i'}}| ≤ ½|c_{i'}|^{1/2}. So

(3) q_{ii} ∈ [0,1],  |q_{ii'}| ≤ ½·2^{−|i−i'|/2} (i ≠ i', both ≥ 1),  |q_{0i}| = |q_{i0}| ≤ ½·2^{−(i−1)/2} (i ≥ 1).

- ‖b_∅‖ ≤ ‖a_∅‖ + Σ_{i≥1} ½·2^{−(i−1)/2}‖a_{c_i}‖ ≤ ‖a_∅‖ + 6.83 C N(a), by (i).
- N(b): The diagonal terms (all I) have N ≤ 1.001 N(a) by (ii). Let d ≠ 0. The terms q_{i,i+d}a_{c_{i+d}} at the places c_i arise from a in three steps: restrict a to the chain; move the entry at c_{i+d} to c_i, which is an increasing map; multiply by real numbers of absolute value ≤ ½·2^{−|d|/2}. By (ii) and (iii) their N is ≤ 2.02·½·2^{−|d|/2}N(a). The sum over d ≠ 0 is ≤ 4.88 N(a). The terms q_{i0}a_∅ contribute at most Σ_{i≥1} ½·2^{−(i−1)/2}·2‖a_∅‖ ≤ 3.42‖a_∅‖. So N(b) ≤ 5.9 N(a) + 3.42‖a_∅‖.
- ℋ(b): in the same way with the weights 2^{lev/4}, ℋ(b) ≤ (1 + ½Σ_{d≥1}2^{−3d/4} + ½Σ_{d≥1}2^{−d/4})ℋ(a) + ½(Σ_{i≥1}2^{−(i−1)/2})^{1/2}|a_∅|_2 ≤ 4.4 ℋ(a) + 0.93 D^{1/2}‖a_∅‖.

The sum of the three estimates is ≤ 5.35‖a_∅‖ + (6.83C + 5.9)N(a) + 4.4 D^{-1}ℋ(a) ≤ (7C+6)⦀a⦀.

**Step 4: the basis.** Let f_{k,l} = 1_{I_k}x_l, in lexicographic order. This is a basis of the vector space E. The partial sum operators are R_{k,r}a = T_{(k−1)2^{-h}}a + 1_{I_k}v with v = Σ_{l≤r} x_l^*(a(k))x_l, where a(k) is the value of a on I_k. Let I^j be the interval of level j that contains I_k. Then a(k) = a_∅ + Σ_{j<h} ±2^{j/2}a_{I^j}, so by the Cauchy-Schwarz inequality

|v|_2 ≤ |a(k)|_2 ≤ |a_∅|_2 + (Σ_{j<h} 2^{j/2})^{1/2} ℋ(a) ≤ D^{1/2}‖a_∅‖ + 1.56·2^{h/4}ℋ(a) ≤ 1.56·2^{h/4} D ⦀a⦀.

The coefficients of 1_{I_k}v are 2^{-h}v (for ∅) and ±2^{j/2}2^{-h}v (for I^j); the others are 0. So

- ‖(1_{I_k}v)_∅‖ + N(1_{I_k}v) ≤ 2^{-h}(1 + 2Σ_{j<h}2^{j/2})‖v‖ ≤ 5.83·2^{−h/2}D^{1/2}|v|_2 ≤ 9.1 D^{3/2}2^{−h/4}⦀a⦀ ≤ ⦀a⦀,
- D^{-1}ℋ(1_{I_k}v) = D^{-1}2^{-h}(Σ_{j<h}2^{3j/2})^{1/2}|v|_2 ≤ 0.74 D^{-1}2^{−h/4}|v|_2 ≤ 1.2⦀a⦀.

Together with Step 3, ⦀R_{k,r}a⦀ ≤ (7C+9)⦀a⦀. So (V f_{k,l}) is a basis of G with constant ≤ 16(7C+9). ∎

## Remarks

1. The Proposition needs only the given space F and its copies, not all subspaces of X: it is enough that this F is C-isomorphic to a subspace of every finite-codimensional subspace. So for the PCP it suffices that this holds for the spaces F spanned by the (perturbed) null families of the construction.
2. A space X that fails the PCP and has no subspace with a Schauder basis that fails the PCP must have this property: for every C there are a finite-dimensional F ⊂ X and a finite-codimensional X_0 ⊂ X such that F is not C-isomorphic to a subspace of X_0.
3. The spaces of Szarek (Acta Math. 159 (1987), Theorem 1.1 and Proposition 1.5) do not have the local basis property. This is no contradiction: by the Proposition their finite-dimensional subspaces do not embed uniformly in the finite-codimensional subspaces.
4. I did not find the Proposition in the literature (one search on 22 December 2026).
