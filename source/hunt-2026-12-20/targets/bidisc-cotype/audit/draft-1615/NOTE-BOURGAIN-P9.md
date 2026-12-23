# P047: what Bourgain's Proposition 9 (1985) already gives for Theorems 1 and 2

Date: 2026-12-22, 16:15 UTC. Written by an AI constructor. **Unrefereed**; checked only by its author.

**Why this note.** While I looked for earlier results on strips I read [Bo85, Proposition 9] again. It is closer to Theorem 2 than the
paper and the audit say. Neither `CONSTRUCTOR.md`, nor the paper, nor `AUDIT.md` mentions it. No theorem of ours becomes false, and none of them is
contained in it. But the paper should give this credit.

Source: J. Bourgain, *Some results on the bidisc algebra*, Astérisque 131 (1985), p. 285, read on the page image.

> PROPOSITION 9: Assume μ a regular product measure on Π². Then there exist a regular product measure μ' on Π², μ < μ' and a projection Q in
> L²(μ'), bounded on L^r(μ') for 1 < r < ∞, such that (i) ‖μ'‖ ≤ const ‖μ‖, (ii) Spec(I−Q) ∩ Λ = ∅, (iii) for 1 < p < q and p⁻¹ = θ + (1−θ)q⁻¹
> ‖Q[α]‖_{L^p(μ')} ≤ const. (inf_β ‖α+β‖_{L¹(μ')})^θ ‖α‖_{L^q(μ')}^{1−θ},
> where Λ is the negative quadrant {(m,n) : m ≤ 0, n ≤ 0} and the infimum in (iii) is taken over functions β such that (Spec β) ∩ Λ = ∅.

The constant in (iii) depends on p and q only. This is how Bourgain uses it: on the same page he deduces a statement that is uniform in ν from the case μ = m⊗ν.
For μ = Lebesgue measure this is his Proposition 3, p. 282.

## Statement

**Claim A (one product density).** Let 0 < κ < 1. There is a constant C_κ such that: if u, V are probability densities on T, K ≥ 1, and
f_1, …, f_n are represented by F_j with |F_j(x,y)| ≤ K‖f_j‖ u(x)V(y), then

    (Σ‖f_j‖²)^{1/2} ≤ C_κ K^κ E‖Σ ε_j f_j‖.

**Claim B (densities that depend on j).** If |F_j(x,y)| ≤ K‖f_j‖ u_j(x)V_j(y) with probability densities u_j, V_j, then the inequality holds with the
constant C_κ (nK)^κ.

**Claim C (elementary tensors, rank k).** For n elementary tensors the inequality of Corollary 1.1 holds with the constant C_κ n^κ, for n functionals of rank ≤ k with
C_κ (nk)^κ. Hence for elementary tensors (Σ‖f_j‖^q)^{1/q} ≤ C_q E‖Σ ε_j f_j‖ for every q > 2.

## Proof

*Claim A.* Let Λ₀ = (Σ‖f_j‖²)^{1/2} and M = E‖Σ ε_j f_j‖ > 0. Replace u, V by ½(1+u), ½(1+V) and K by 4K. So we may assume u, V ≥ ½. Take μ', Q from
Proposition 9 for μ = u⊗V dxdy, and write dμ' = u'(x)V'(y) dxdy. Since u'(x)V'(y) ≥ ¼ a.e., u' and V' are bounded below by positive numbers. Let φ₁(x), φ₂(y) be
outer with |φ₁| = u', |φ₂| = V' on T. Then φ_i ∈ H¹ and 1/φ_i ∈ H^∞. Let Φ = φ₁(x)φ₂(y) and α_j = F_j/Φ. So |α_j| ≤ 4K‖f_j‖.

1. *The infimum is at most the norm of the functional.* Let t_j be scalars and α = Σ t_jα_j. If h is a trigonometric polynomial with ĥ = 0 on Λ, then β = h/Φ has no spectrum in Λ
   (multiplication by 1/φ₁(x) and 1/φ₂(y) only adds frequencies ≥ 0), and ‖α+β‖_{L¹(μ')} = ‖Σ t_jF_j + h‖₁. The infimum of the right side over all such h is
   ‖Σ t_jf_j‖ (Hahn–Banach and Fejér means).
2. *ΦQα_j represents f_j.* The function γ = (I−Q)α_j is in L²(μ') ⊂ L²(T²) and has no spectrum in Λ. So Φγ ∈ L¹ has no spectrum in Λ: for bounded outer
   functions in place of φ₁, φ₂ this is clear, and then one passes to the limit by dominated convergence (truncate |φ_i| at height R). Hence ‖f_j‖ ≤ ‖ΦQα_j‖₁ = ‖Qα_j‖_{L¹(μ')}.
3. Let θ = 1/(1+κ), q = 2, p⁻¹ = θ + (1−θ)/2. Apply (iii) to α = Σ ε_jα_j, use 1. and Hölder's inequality in ε:

       E‖Σ ε_jQα_j‖_{L^p(μ')} ≤ C_κ M^θ (E‖Σ ε_jα_j‖_{L²(μ')})^{1−θ} ≤ C_κ M^θ (CKΛ₀)^{1−θ},

   because E‖Σ ε_jα_j‖²_{L²(μ')} = Σ‖α_j‖²_{L²(μ')} ≤ C K²Λ₀². As μ' has mass ≤ C, the left side is at least
   c E‖Σ ε_jQα_j‖_{L¹(μ')} ≥ c ∫(Σ|Qα_j|²)^{1/2} dμ' ≥ c (Σ‖Qα_j‖²_{L¹(μ')})^{1/2} ≥ cΛ₀ (Khinchin, Minkowski, 2.).
4. So Λ₀^θ ≤ C_κ K^{1−θ} M^θ, that is Λ₀ ≤ C_κ K^{(1−θ)/θ} M = C_κ K^κ M. ∎

*Claim B.* With u = n⁻¹Σu_j and V = n⁻¹ΣV_j we have |F_j| ≤ n²K‖f_j‖ u⊗V. Use Claim A with κ/2. ∎

*Claim C.* By the reduction in 4.1 of the paper all a_j, b_j are polynomials. Representing functions A_j, B_j ∈ L¹ with ‖A_j‖₁ ≤ 2‖a_j‖, ‖B_j‖₁ ≤ 2‖b_j‖ give
|F_j| ≤ 4‖f_j‖ u_j⊗V_j. For rank ≤ k use example (ii) after Definition 2 (K = Ck²). For q > 2 let κ = ½(½ − 1/q), J_ℓ = {j : 2^ℓ ≤ ‖f_j‖ < 2^{ℓ+1}} and n_ℓ = |J_ℓ|. Then
2^ℓ n_ℓ^{1/2} ≤ C_κ n_ℓ^κ M and 2^ℓ ≤ M, so Σ‖f_j‖^q ≤ C Σ_{2^ℓ ≤ M} 2^{ℓq}(M2^{−ℓ})^{1/(½−κ)} ≤ C_q M^q, because 1/(½−κ) < q. ∎

## What is left of our results

* Corollary 1.1 is the end point q = 2: the constant does not depend on n. For q > 2 the inequality for elementary tensors follows from Bourgain's Proposition 9 (this consequence is not stated there).
* Theorem 2 and Corollary 1.2: the constant does not depend on n although the densities (subspaces) depend on j, and K^κ is replaced by 1 + log K. The first point is the work of Proposition 4.
* Corollary 1.3: Claim C gives rank ≥ c_m n^m for every m in place of exp(c√n/C₀ − 1).
* Theorem 4 and Corollary 4.1 (strips): Proposition 9 is for product measures. For a strip of width δ it gives C_κ(K/δ)^κ. So it does not give a constant independent of δ.

## Proposed text

Paper, Section 1.5: a paragraph "Product densities" (in the two files `draft/p047-corrected-2.tex` and `draft/p047-v2.tex`). Paper, abstract, after "(Bourgain, 1984 and 1985)": one sentence.
Sheet: one item in the list of known results (in `SHEET-TEXT-2.md`).
