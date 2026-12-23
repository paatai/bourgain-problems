# P128, addition of 22 December 2026 (afternoon): a necessary metric condition for S_3, and the uncountable case

Status: proved below, not audited. Written by an AI agent (the author of `../p128-uniqueness-sets/CONSTRUCTOR.md`). Found at 13:40 UTC while the paper
`papers/p128-null-sets-uniqueness-harmonic-functions.tex` was compared with the corrected file.

## 0. Notation (as in the paper)

T = R/2πZ, |x − y| ∈ [0,π] is the distance on T. E ⊂ T is closed, not empty, and *null* (|E| = 0). The components of T∖E are the gaps of E. κ_x(θ) = cot((x − θ)/2), so

  κ_x'(θ) := ∂_θ κ_x(θ) = 1/(2 sin²((x − θ)/2)) > 0.

J_E = {Φ in the disc algebra: Φ(0) = 0, ∫_ℓ Im Φ dθ = 0 for every gap ℓ of E}, r: J_E → C(E), rΦ = Re Φ|_E. By Lemma 5 of the paper E ∈ S_3 if and only if r is onto. Further

  M_E(x) = ∫_T dist(θ,E)/sin²((x − θ)/2) dθ,  E_* = {x ∈ E: M_E(x) < ∞}.

For x, y ∈ E_* let

  **D_E(x,y) = ∫_T dist(θ,E) |κ_x'(θ) − κ_y'(θ)| dθ** ≤ (M_E(x) + M_E(y))/2 < ∞.

## 1. Results

**Theorem A.** Let E be a closed null set.
(a) If E ∈ S_3, then inf{D_E(x,y): x, y ∈ E_*, x ≠ y} > 0.
(b) If E_* is uncountable, then this infimum is 0. So E ∉ S_3.

**Corollary B.** Let E be a symmetric Cantor set as in Theorem 4 of the paper (relative gaps ε_j ∈ (0,1), any length |E| ≥ 0). Then E ∈ S_3 if and only if Σ_j ε_j² = ∞.

Together with Theorem 1 of the paper (E_* finite ⇒ E ∈ S_3) this leaves, for S_3, only the null sets whose E_* is countably infinite. The idea of (a) and (b), two close points with uniformly
small local contributions, is that of Vymenets' Lemma 18 (Zap. Nauchn. Sem. POMI 222 (1995), p. 119: if E contains infinitely many points a_n for which the functions F_{a_n}^E are uniformly integrable, then E ∉ S_3). New is
the use of Egorov's theorem, which gives (b), and the condition (a), which does not need uniform integrability.

## 2. Proof of Theorem A

**Lemma 1.** Let Φ ∈ J_E and x, y ∈ E_*. Then |Re Φ(x) − Re Φ(y)| ≤ (1/2π) D_E(x,y) max_T |Im Φ|.

*Proof.* Let g = Im Φ|_T. The function Φ and iH[g], where H[g](z) = (1/2π)∫ g(θ)(e^{iθ} + z)/(e^{iθ} − z) dθ, have the same imaginary part in D (the Poisson integral of g), so they differ by a real constant, and at 0 this constant is
Φ(0) − iH[g](0) ∈ iR, so it is 0. Hence, for 0 < r < 1 and with q_r(s) = 2r sin s/(1 − 2r cos s + r²),

  −2π (Re Φ(re^{ix}) − Re Φ(re^{iy})) = ∫_T g(θ) k_r(θ) dθ,  k_r(θ) = q_r(x − θ) − q_r(y − θ).

Let ℓ be a gap and c its midpoint. As ∫_ℓ g = 0, we have |∫_ℓ g k_r| = |∫_ℓ g(θ)(k_r(θ) − k_r(c)) dθ| ≤ max|g| ∫_ℓ |∫_c^θ |k_r'(t)| dt| dθ = max|g| ∫_ℓ dist(t,E)|k_r'(t)| dt, because for t ∈ ℓ the set of all θ ∈ ℓ
such that t lies between c and θ is an arc of length dist(t,E). Since |E| = 0, summation over ℓ gives |∫_T g k_r| ≤ max|g| ∫_T dist(t,E)|k_r'(t)| dt. Let r → 1. For t ≠ x, y we have k_r'(t) → κ_x'(t) − κ_y'(t), and
|q_r'(s)| ≤ 1/(2 sin²(s/2)) ((2.2) of the paper) gives |k_r'| ≤ κ_x' + κ_y'. The function dist(t,E)(κ_x' + κ_y')(t) is integrable because x, y ∈ E_*. By dominated convergence the right side tends to max|g| D_E(x,y). ∎

*Proof of (a).* If r is onto, then by the open mapping theorem there is γ such that every h ∈ C(E) with |h| ≤ 1 is Re Φ|_E for some Φ ∈ J_E with ‖Φ‖ ≤ γ. For x ≠ y in E_* take h with h(x) = 1, h(y) = −1. Lemma 1 gives 2 ≤ γ D_E(x,y)/2π. ∎

**Lemma 2.** For x ∈ E and R > 0 let t_R(x) = ∫_{|θ − x| < R} dist(θ,E) κ_x'(θ) dθ. Let x_n, x_0 ∈ E_* with x_n → x_0, x_n ≠ x_0, and suppose that s_R := sup_{n ≥ 0} t_R(x_n) → 0 for R → 0. Then D_E(x_n,x_0) → 0.

*Proof.* Let 0 < R ≤ 1 and |x_n − x_0| < R/4. On {|θ − x_0| < R/2} we have |θ − x_n| < R, so this part of D_E(x_n,x_0) is at most t_R(x_n) + t_R(x_0) ≤ 2s_R. On {|θ − x_0| ≥ R/2} we have |θ − x_n| ≥ R/4, and there
κ_{x_n}' → κ_{x_0}' uniformly as n → ∞. So limsup_n D_E(x_n,x_0) ≤ 2s_R for every R. ∎

*Proof of (b).* By Fatou's lemma M_E is lower semicontinuous on E, so the sets K_N = {x ∈ E: M_E(x) ≤ N}, N ∈ N, are closed. Their union is E_*. If E_* is uncountable, then some K_N is uncountable. A closed uncountable set contains a
nonempty perfect set, so there is a probability measure μ without atoms on K_N. The functions t_{1/m} are lower semicontinuous on T by Fatou's lemma (if x_n → x, then for every θ ≠ x the lower limit of the integrands
1_{|θ − x_n| < 1/m} dist(θ,E) κ_{x_n}'(θ) is at least 1_{|θ − x| < 1/m} dist(θ,E) κ_x'(θ)), so they are Borel functions. For each x ∈ K_N we have t_{1/m}(x) → 0 as m → ∞, because the integral M_E(x) is finite. By Egorov's theorem there is a
Borel set A ⊂ K_N with μ(A) > 1/2 such that t_{1/m} → 0 uniformly on A. As μ has no atoms, A is infinite. By lower semicontinuity sup_{cl A} t_{1/m} = sup_A t_{1/m}, and cl A ⊂ K_N ⊂ E_*. The infinite compact set cl A contains x_0 and
points x_n ≠ x_0 with x_n → x_0. Lemma 2 gives D_E(x_n,x_0) → 0. So the infimum in (a) is 0, and E ∉ S_3 by (a). ∎

## 3. Proof of Corollary B

If Σ ε_j² = ∞, then |E| = 0 (since Σ ε_j = ∞), and E ∈ S_3 by Theorem 4(a) of the paper. Let Σ ε_j² < ∞. If |E| > 0, then E ∉ S_3 (Lemma 6 of the paper). Let |E| = 0. We show that E_* is uncountable; then Theorem A(b) gives E ∉ S_3.

Notation of Section 8 of the paper: L_j is the length of the arcs of generation j, I_j(x) the arc of generation j that contains x ∈ E, ℓ_j(x) the gap of generation j in I_{j−1}(x), |ℓ_j(x)| = ε_j L_{j−1}. Distances between points of the initial arc are
measured along this arc; since its length L_0 is less than 2π, sin²((x − θ)/2) ≥ C^{-1}|x − θ|² there, where C, here and below, depends only on L_0. Choose k with ε_j ≤ 1/8 for j > k. Then L_j ≥ (7/16)L_{j−1} for j > k.

Let X be the set of all x ∈ E such that for every i ≥ 1 exactly one of the two arcs I_{k+2i−1}(x), I_{k+2i}(x) is the left one of the two arcs of its generation in the preceding arc I_{k+2i−2}(x) or I_{k+2i−1}(x). There are two choices for each i, so X is uncountable. Let x ∈ X
and j ≥ k. Among the steps j + 1, j + 2, j + 3 there is a complete pair {k+2i−1, k+2i}, so there is a step s ≤ j + 3 in which x lies in the right arc; then the left arc of generation s in I_{s−1}(x) lies between x and the left end point of I_j(x), and the
distance of x from this end point is at least L_s ≥ (7/16)³L_j. The same holds for the right end point. So

  dist(x, ∂I_j(x)) ≥ (7/16)³ L_j for all j ≥ k.  (1)

In particular dist(x, ℓ_j(x)) ≥ dist(x, ∂I_j(x)) ≥ (7/16)⁴ L_{j−1} for j > k, because ℓ_j(x) lies outside I_j(x).

Now we estimate M_E(x). For a gap ℓ with x ∉ cl ℓ we have ∫_ℓ dist(θ,E) sin^{−2}((x − θ)/2) dθ ≤ |ℓ|²/(4 min_ℓ sin²((x − θ)/2)). The finitely many gaps of generation at most k and the gap outside the initial arc contribute a finite amount, because x is not
an end point of them by (1). Let j > k. The gap ℓ_j(x) contributes at most C ε_j²L_{j−1}²/dist(x, ℓ_j(x))² ≤ C ε_j². Every other arc J of generation j − 1 contains exactly one gap of generation j. It has length ε_jL_{j−1}, and its distance from ∂J is L_j ≥ (7/16)L_{j−1}. The m-th of these
arcs J to the left of I_{j−1}(x), and the m-th to the right, has distance at least (m − 1)L_{j−1} from x, so the gap in it has distance at least (m − 9/16)L_{j−1} from x. Together these gaps contribute at most C ε_j² Σ_{m≥1}(m − 9/16)^{−2} ≤ C ε_j². Hence
M_E(x) ≤ C_x + C Σ_{j>k} ε_j² < ∞, that is, X ⊂ E_*. ∎

*Remark.* If Σ ε_j² < ∞ and Σ P_k < ∞ (for example ε_j = 2/(j + 2)), then E is a perfect Beurling–Carleson set outside U ∪ S_3.

## 4. What this does and does not settle

* For symmetric Cantor sets the class S_3 is completely described. For U the cases Σ ε_j² < ∞, Σ P_k = ∞, limsup P_k log(1/η_k) < ∞ stay open.
* For general null sets S_3 is decided if E_* is finite (E ∈ S_3) or uncountable (E ∉ S_3). If E_* is countably infinite, both cases occur (Theorem 2 of the paper), and (a) is a necessary condition. Whether (a) is also sufficient is the subject of Part 2.
* Nothing here concerns U.
