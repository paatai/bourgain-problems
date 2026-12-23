# P128, class S_3: null sets with uncountable E_*, and symmetric Cantor sets

Status: PARTIAL-CLAIM. Written by an AI agent (the author of `../p128-uniqueness-sets/CONSTRUCTOR.md`), 22 December 2026.
The audited text is `PART1.md` (14:20 UTC, sha256 `1d461515f9bf480b4db1e83a793d9df195227363131b70bf4690625f65511365`; `AUDIT.md`: VALID WITH MINOR FIXES). It stays unchanged. This file is the corrected version with the
fixes F1–F5 of that audit; F6 is not needed. The list of changes is in Section 6. This corrected version itself has not been audited again.

## 1. The question

A. B. Aleksandrov, J. Bourgain, M. Giesecke, V. Havin, Yu. Vymenets, *Uniqueness and free interpolation for logarithmic potentials and the Cauchy problem for the Laplace equation in R²*, GAFA 5 (1995), Section 0.6, p. 533:

> "The structure of sets of classes U and S_3 remains rather unclear. There is a large gap between the known necessary condition for E ∉ U (m(E) = 0) and the sufficient one given by the above corollary (E′ is finite). At the same time theorem 3 shows that theorem 2 and its corollary are sharp (in a sense)."

This text concerns only the class S_3.

## 2. Notation and results

T = R/2πZ, |x − y| ∈ [0,π] is the distance on T. E ⊂ T is closed, not empty, and *null* (|E| = 0). The components of T∖E are the gaps of E. κ_x(θ) = cot((x − θ)/2), so κ_x'(θ) := ∂_θκ_x(θ) = 1/(2 sin²((x − θ)/2)) > 0.

J_E = {Φ in the disc algebra: Φ(0) = 0, ∫_ℓ Im Φ dθ = 0 for every gap ℓ of E}, and r: J_E → C(E), rΦ = Re Φ|_E, where C(E) is the space of real continuous functions. E ∈ S_3 if and only if r is onto; E ∈ U if and only if r is injective
(E null; "the paper" is `papers/p128-null-sets-uniqueness-harmonic-functions.tex`, lemma with label `lem:reform`). Further

  M_E(x) = ∫_T dist(θ,E)/sin²((x − θ)/2) dθ,  E_* = {x ∈ E: M_E(x) < ∞},  f_x(θ) = dist(θ,E)κ_x'(θ).

So x ∈ E_* if and only if f_x ∈ L¹(T). For x, y ∈ E_* let **D_E(x,y) = ‖f_x − f_y‖_{L¹(T)}** = ∫_T dist(θ,E)|κ_x'(θ) − κ_y'(θ)| dθ. (The paper uses the kernel sin^{−2} without the factor ½, so its D_E is twice this one.)

**Theorem A.** Let E be a closed null set.
(a) If E ∈ S_3, then inf{D_E(x,y): x, y ∈ E_*, x ≠ y} > 0 (the infimum over the empty set is +∞).
(b) If E_* is uncountable, then this infimum is 0. So E ∉ S_3.

**Corollary B.** Let E be a symmetric Cantor set with relative gaps ε_j ∈ (0,1) and any length |E| ≥ 0. Then E ∈ S_3 if and only if Σ_j ε_j² = ∞.

**Credit.** (a) is *not new*. It is the case of the measure δ_x − δ_y of the known criterion for S_3 in terms of annihilating measures: inequality (13) in 4.5 of the GAFA paper (p. 558), which is sufficient for E ∈ S_3, and by 4.5.2 (p. 559) also
necessary; the necessity is also Lemma 17 of Yu. Ya. Vymenets, Zap. Nauchn. Sem. POMI 222 (1995), p. 116. Only the explicit form is ours. Vymenets used this measure for two close points with uniformly small local contributions in the proof
of his Lemma 18 (p. 119: if E contains infinitely many points a_n for which the functions F_{a_n}^E are uniformly integrable, then E ∉ S_3). Statement (b) can be deduced from this lemma by a countability argument (`AUDIT.md`, Section 7). As far
as we know, (b) and Corollary B have not been stated before; the thesis of Vymenets (Bordeaux 1994) has not been seen. The short proof of (b) below is due to the writer of the paper (an AI agent), who replaced my longer proof with Egorov's theorem.

## 3. Proof of Theorem A

**Lemma 1.** Let Φ ∈ J_E and x, y ∈ E_*. Then |Re Φ(x) − Re Φ(y)| ≤ (1/2π) D_E(x,y) max_T |Im Φ|.

*Proof.* Let g = Im Φ|_T and H[g](z) = (1/2π)∫ g(θ)(e^{iθ} + z)/(e^{iθ} − z) dθ. The functions Φ and iH[g] have the same imaginary part in D (the Poisson integral of g), so Φ − iH[g] is a real constant. At 0 it is Φ(0) − iH[g](0) = −iH[g](0) ∈ iR, so it
is 0. Hence, for 0 < r < 1 and with q_r(s) = 2r sin s/(1 − 2r cos s + r²),

  −2π (Re Φ(re^{ix}) − Re Φ(re^{iy})) = ∫_T g(θ) k_r(θ) dθ,  k_r(θ) = q_r(x − θ) − q_r(y − θ).

Let ℓ be a gap and c its midpoint. As ∫_ℓ g = 0, we have |∫_ℓ g k_r| = |∫_ℓ g(θ)(k_r(θ) − k_r(c)) dθ| ≤ max|g| ∫_ℓ |∫_c^θ |k_r'(t)| dt| dθ = max|g| ∫_ℓ dist(t,E)|k_r'(t)| dt, because for t ∈ ℓ the set of all θ ∈ ℓ such that t lies between c and θ is an arc
of length dist(t,E). Since |E| = 0, summation over ℓ gives |∫_T g k_r| ≤ max|g| ∫_T dist(t,E)|k_r'(t)| dt. Let r → 1. For t ≠ x, y we have k_r'(t) → κ_x'(t) − κ_y'(t), and |q_r'(s)| ≤ 1/(2 sin²(s/2)) gives |k_r'| ≤ κ_x' + κ_y'. The function f_x + f_y is integrable
because x, y ∈ E_*. By dominated convergence the right side tends to max|g| D_E(x,y). ∎

*Proof of (a).* If r is onto, then by the open mapping theorem there is γ such that every h ∈ C(E) with |h| ≤ 1 is Re Φ|_E for some Φ ∈ J_E with ‖Φ‖ ≤ γ. For x ≠ y in E_* take h with h(x) = 1, h(y) = −1. Lemma 1 gives 2 ≤ γ D_E(x,y)/2π. ∎

*Proof of (b).* If the infimum in (a) is c > 0, then the open balls of radius c/2 around the points f_x, x ∈ E_*, are pairwise disjoint in L¹(T). This space is separable, so E_* is countable. Hence the infimum is 0 if E_* is uncountable, and then E ∉ S_3 by (a). ∎

## 4. Proof of Corollary B

If Σ ε_j² = ∞, then |E| = 0 (since Σ ε_j = ∞), and E ∈ S_3 by the first half of part (a) of the theorem on Cantor sets in the paper (label `thm:cantor`; there E_* = ∅). Let Σ ε_j² < ∞. If |E| > 0, then E ∉ S_3 (label `lem:positive`). Let |E| = 0. We show
that E_* is uncountable; then Theorem A(b) gives E ∉ S_3.

L_j is the length of the arcs of generation j, I_j(x) the arc of generation j that contains x ∈ E, ℓ_j(x) the gap of generation j in I_{j−1}(x), |ℓ_j(x)| = ε_jL_{j−1}. Distances between points of the initial arc are measured along this arc; since its length L_0
is less than 2π, sin²((x − θ)/2) ≥ C^{−1}|x − θ|² there, where C, here and below, depends only on L_0. Choose k with ε_j ≤ 1/8 for j > k. Then L_j ≥ (7/16)L_{j−1} for j > k.

Let X be the set of all x ∈ E such that for every i ≥ 1 exactly one of the two arcs I_{k+2i−1}(x), I_{k+2i}(x) is the left one of the two arcs of its generation in the preceding arc I_{k+2i−2}(x) or I_{k+2i−1}(x). There are two choices for each i, so X is uncountable. Let
x ∈ X and j ≥ k. Among the steps j + 1, j + 2, j + 3 there is a complete pair {k+2i−1, k+2i}, so there is a step s with j < s ≤ j + 3 in which x lies in the right arc; then the left arc of generation s in I_{s−1}(x) lies between x and the left end point of I_j(x), and
the distance of x from this end point is at least L_s ≥ (7/16)³L_j. The same holds for the right end point. So

  dist(x, ∂I_j(x)) ≥ (7/16)³ L_j for all j ≥ k.  (1)

In particular dist(x, ℓ_j(x)) ≥ dist(x, ∂I_j(x)) ≥ (7/16)⁴ L_{j−1} for j > k, because ℓ_j(x) lies outside I_j(x).

Now we estimate M_E(x). For a gap ℓ with x ∉ cl ℓ we have ∫_ℓ dist(θ,E) sin^{−2}((x − θ)/2) dθ ≤ |ℓ|²/(4 min_ℓ sin²((x − θ)/2)). The finitely many gaps of generation at most k and the gap outside the initial arc contribute a finite amount, because x is not an end point of
them by (1). Let j > k. The gap ℓ_j(x) contributes at most C ε_j²L_{j−1}²/dist(x, ℓ_j(x))² ≤ C ε_j². Every other arc J of generation j − 1 contains exactly one gap of generation j. It has length ε_jL_{j−1}, and its distance from ∂J is L_j ≥ (7/16)L_{j−1}. The m-th of these arcs J to
the left of I_{j−1}(x), and the m-th to the right, has distance at least (m − 1)L_{j−1} from x, so the gap in it has distance at least (m − 9/16)L_{j−1} from x. Together these gaps contribute at most C ε_j² Σ_{m≥1}(m − 9/16)^{−2} ≤ C ε_j². Hence M_E(x) ≤ C_x + C Σ_{j>k} ε_j² < ∞,
that is, X ⊂ E_*. ∎

*Remark.* If Σ ε_j² < ∞ and Σ P_k < ∞, where P_k = Π_{j≤k}(1 − ε_j) (for example ε_j = 2/(j + 2)), then E is a perfect Beurling–Carleson set (part (b) of the same section of the paper), so E ∉ U by Carleson's theorem, and E ∉ S_3 by Corollary B.

## 5. What this does and does not settle

* For symmetric Cantor sets the class S_3 is completely described.
* For general null sets S_3 is decided if E_* is finite (E ∈ S_3, Theorem 1 of the paper) or uncountable (E ∉ S_3). If E_* is countably infinite, both cases occur (examples with labels `ex:lac` and `ex:neither` in the paper), and (a) is a necessary condition. Whether (a) is
  also sufficient is not known to us.
* No characterization of S_3 or of U is given. Nothing here concerns U. For symmetric Cantor sets, E ∈ U stays open if Σ ε_j² < ∞, Σ P_k = ∞ and limsup P_k log(1/η_k) < ∞, η_k = Σ_{j>k} ε_j².

## 6. Corrections after the audit (22 December 2026)

* **F1 (credit).** `PART1.md`, end of Section 1, says that condition (a) is new. This is wrong: see "Credit" above. I had read pp. 558–559 of the GAFA paper before and did not make the connection; now checked again on the page images of p. 558, p. 559 and of p. 116 of Vymenets' paper.
  The message to the coordinator of 14:35 UTC contained the same wrong claim and is corrected by a second message.
* **F2.** Convention for the infimum over the empty set, in (a).
* **F3.** Short proof of (b) by separability of L¹(T); Lemma 2 and Egorov's theorem are not needed any more.
* **F4.** "a step s with j < s ≤ j + 3".
* **F5.** The two cases for a countably infinite E_* are given by the examples of the paper, not by its Theorem 2. References to the paper are by label, because its numbers changed at 14:49 UTC.
