# P217: a direct way around [SGV12, Proposition 7] (sketch with all steps; NOT AUDITED, NOT IN THE PAPER)

22 December 2026, constructor (AI). Answer to the coordinator's question whether Proposition 7 of Salehi Golsefidy-Varjú can be avoided.
If this is used, Sections 2.2, 7.2 and 7.3 of the paper (Steps 1 and 2) are replaced by about one page, and part (G2) of Step 4 changes. No
specialization to a number field, no gap modulo p and no result of [SGV12] is needed any more.

The strategy is not new. Becker-Breuillard (arXiv:2512.15364, Section 1.5.3) call it well known and attribute it to Furstenberg (proof of
the Borel density theorem) and Shalom (J. Algebra 199 (1998)); for uniformity in the subgroup they refer to work of Hadari and Shalom. The
result of part 1 is Theorem 5.1 of [Br15], whose proof there refers to an unpublished note.

**Notation of the paper.** 𝒢 is the split semisimple group, d = dim 𝒢, 𝔤 its Lie algebra over ℚ; ψ: Γ_1 → 𝒢(A), A ⊂ ℂ a finitely generated ring,
F = Frac(A), Δ = ψ(Γ_1) is Zariski dense; S_1 = S_1^{-1} ∋ 1 generates Γ_1, k = |S_1|, μ is the uniform measure on S_1; V is the space of
restrictions to 𝒢 of polynomials of degree ≤ δ_0, D = dim V, and ξ_1, ..., ξ_D is its basis of monomials.

## Part 1. Uniform escape from algebraic subgroups

**Lemma E.** There is c_1 > 0 with μ^{*l}(ψ^{-1}(ℍ)) ≤ e^{-c_1 l} for all l ≥ 0 and all proper closed subgroups ℍ of 𝒢_ℂ.

*Proof.* Let 𝓛 be the finite list of the non-trivial irreducible constituents W of the 𝒢-modules ∧^q 𝔤, 0 ≤ q ≤ d. Since 𝒢 is split over ℚ, they
are defined over ℚ and absolutely irreducible.

(a) *For every W ∈ 𝓛 there is a local field K_W ⊃ F such that the image of Δ in GL(W ⊗ K_W) is unbounded.* The image Δ_W of Δ in GL(W ⊗ F) is infinite,
because its Zariski closure is connected and not trivial. Suppose that all eigenvalues of all elements of Δ_W are roots of unity. They have degree
at most dim W over F, hence also over the algebraic closure of ℚ in F, which is a number field. So there are finitely many of them, and the traces of the
elements of Δ_W take finitely many values. By Burnside Δ_W contains a basis g_1, g_2, ... of End(W ⊗ F), and g is determined by the
numbers tr(g g_i). So Δ_W is finite, a contradiction. Hence some element of Δ_W has an eigenvalue λ that is not a root of unity. There is an embedding of F(λ) into
a local field with |λ| ≠ 1: if λ is transcendental, take a transcendence basis of F(λ) that contains λ, and map it to algebraically
independent complex numbers with |λ| > 1. If λ is algebraic, then by Kronecker's theorem |λ|_v ≠ 1 for some place v of ℚ(λ); map a
transcendence basis of F(λ) over ℚ(λ) to algebraically independent elements of the completion, and pass to a finite extension.

(b) *Δ leaves no probability measure on the compact space P(W ⊗ K_W) invariant* (Furstenberg). Suppose that ν is invariant. Let γ_n ∈ Δ be such that their
images g_n in GL(W ⊗ K_W) are unbounded. We have det g_n = 1, because 𝒢 is perfect. After scaling and passing to a subsequence, g_n converges to a
linear map T ≠ 0 with det T = 0. Let N be its kernel and R its image. Outside of P(N) the points g_n x converge to points of P(R), and after
passing to a subsequence the subspaces g_n N converge to a subspace N'. So ν is concentrated on P(R) ∪ P(N'), and there are proper subspaces U with ν(P(U)) > 0. Among
these consider those of the smallest dimension. Two of them meet in a set of measure zero, so the largest value of ν(P(U)) among them is
attained, and only for finitely many U. The group Δ permutes these U. So a subgroup of finite index leaves a proper non-zero subspace
invariant. This subgroup is Zariski dense in the connected group 𝒢, and W is absolutely irreducible: a contradiction.

(c) *A gap.* Let X_W be the set P(W ⊗ K_W) with the discrete topology, and T_W f = Σ_γ μ(γ) γf on ℓ²(X_W). Then ‖T_W‖ < 1. Indeed, T_W is
self-adjoint, and its spectrum is contained in [-1 + 2/k, 1], because 1 ∈ S_1. If ‖T_W‖ = 1, there are unit vectors f_n with ⟨T_W f_n, f_n⟩ → 1, so
‖s f_n - f_n‖ → 0 for all s ∈ S_1. Then the probability measures ν_n = |f_n|² on the compact space P(W ⊗ K_W) satisfy
‖sν_n - ν_n‖_1 ≤ 2‖s f_n - f_n‖ → 0. Every weak limit point of the ν_n is invariant under Δ, in contradiction to (b).

Let c_1 > 0 be such that ‖T_W‖ ≤ e^{-c_1} for all W ∈ 𝓛.

(d) *A finite orbit.* Let ℍ be a proper closed subgroup, and let ℍ' be the Zariski closure of Δ ∩ ℍ. It is defined over F. *There are W ∈ 𝓛 and
x ∈ P(W ⊗ F) such that the orbit of x under Δ ∩ ℍ is finite.* Let 𝔥 ⊂ 𝔤 ⊗ F be the Lie algebra of ℍ' and q = dim 𝔥.
- If ℍ'^0 is not normal in 𝒢, then the line ∧^q 𝔥 ⊂ ∧^q 𝔤 ⊗ F is invariant under ℍ', but not under 𝒢. Let v be a vector on it. Decompose ∧^q 𝔤 into irreducible
  𝒢-modules over ℚ. The component of v in some non-trivial W is not zero, because otherwise 𝒢 would fix v. The point x that it defines is fixed by ℍ'.
- If ℍ'^0 is normal in 𝒢, then some simple factor 𝒢_i is not contained in ℍ'^0, because ℍ' ≠ 𝒢. So ℍ'^0 commutes with 𝒢_i, and ℍ' acts on the Lie
  algebra W = 𝔤_i through a finite group. Every x ∈ P(𝔤_i ⊗ F) will do.

(e) *Conclusion.* Let O be this orbit and f = |O|^{-1/2} 1_O ∈ ℓ²(X_W). For ψ(γ) ∈ ℍ we have γf = f, and ⟨γf, f⟩ ≥ 0 for all γ. Hence
μ^{*l}(ψ^{-1}(ℍ)) ≤ ⟨T_W^l f, f⟩ ≤ e^{-c_1 l}. ∎

The bound is uniform in ℍ, because ℓ²(X_W) contains the indicator functions of all finite orbits at the same time.

## Part 2. From hypersurfaces to subgroups

**Lemma L.** Let 1 ∈ Σ ⊂ 𝒢(ℂ), and let Σ generate a Zariski dense subgroup. Then no 0 ≠ f ∈ V vanishes on Σ^D.

*Proof.* Let V_j be the space of all f ∈ V that vanish on Σ^j. Since 1 ∈ Σ, we have V_1 ⊃ V_2 ⊃ ..., and dim V_1 ≤ D - 1 because of the constant functions.
Suppose that V_j = V_{j+1}. For f ∈ V_j and g ∈ Σ the function x ↦ f(gx) is in V and vanishes on Σ^j, so it is in V_j. So V_j is invariant under the
translations by Σ, hence under those by the Zariski closure of the semigroup generated by Σ. This closure is a group, so it is 𝒢. For f ∈ V_j this gives f(g) = 0 for all
g ∈ 𝒢(ℂ), since 1 ∈ Σ^j. So V_j = 0. Therefore the dimensions decrease strictly until they are 0, and V_D = 0. ∎

**New Step 4, (G2).** Choose l_p as in Step 3, but divisible by 2D, and let l' = l_p/D. *For large p, for every good φ and every proper subgroup H of H_p we have
μ_φ^{*l'}(H) ≤ e^{-c_1 l'}.* Let E be the set of all γ ∈ S_1^{l'} with ρ_φ(γ) ∈ H. Then 1 ∈ E, E^D ⊂ S_1^{l_p}, and ρ_φ(E^D) ⊂ H. As in the present proof of
(G2), with E^D in place of E, Lemma 11 and the determinants in 𝒟_{l_p} give 0 ≠ z ∈ ℂ^D such that Σ z_i ξ_i vanishes on ψ(E^D) = ψ(E)^D. By Lemma L the
group generated by ψ(E) is not Zariski dense. Let ℍ be its closure. By Lemma E, μ_φ^{*l'}(H) = μ^{*l'}(E) ≤ μ^{*l'}(ψ^{-1}(ℍ)) ≤ e^{-c_1 l'}. ∎

Step 5 is then used with l_0 = l'/2 and ε_0 = min(1, c_1c_2/(4D)). Steps 3 and 5, the criterion (Proposition 15), Lemmas 10 to 12 and Proposition 13 do not change.
Formula (7.9), the bound for hypersurfaces, is not needed any more.

## What it would change

- *Gain.* The only quoted theorem with a gap in its printed proof disappears. The inputs of the main step are then [BGGT15, Proposition A.1 and Theorem 8.1],
  Nori, Steinberg, Conrad and the point count [CM06].
- *Cost.* One page that nobody has checked except me, and new numbers in Section 7. So I propose to leave the paper as it is, and to use this only after
  a check by the referee, in a later version.
- *To check first:* (b) and the second case of (d).
