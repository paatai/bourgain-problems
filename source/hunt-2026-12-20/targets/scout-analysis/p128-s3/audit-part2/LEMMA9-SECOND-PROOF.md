# Lemma 9, Steps 3 and 4: a second proof of "τ = 0" (auditor's remark)

Purpose: an independent check of the only non-quantitative step of PART2.md (unique continuation for the limit functional). It replaces the function P(z), the Poisson kernel and the power series by the theorem of Weierstrass on polynomials (in C¹ on a compact interval). Notation of PART2.md, Section 6.3.

**Case w = 0.** Given: τ is continuous on 𝒳, (i) ⟨τ,G⟩ = 0 if supp G is a compact subset of W_0 = (−½,½), (ii) ⟨τ,G_η⟩ = 0 for η ∈ C_c^∞(W_0), where G_η(t) = −(2/π)∫η(s)(t−s)^{−3}ds for t ∉ supp η. Claim: τ = 0.

Fix 0 < α < ½ and the function χ_0 of (iii). By (i) ⟨τ,G⟩ = ⟨τ,χ_0G⟩, so only the values of G on {|t| ≥ α} matter.

1. Let ρ ∈ C_c^∞(R), ∫ρ = 1, n ≥ 0 and η_j(s) = j^{n+1}ρ^{(n)}(js). For large j the support of η_j is in (−α/2,α/2), and ∫η_j(s)(t−s)^{−3}ds = (−1)^n∫jρ(js)∂_s^n(t−s)^{−3}ds. For |t| ≥ α this converges to (−1)^n½(n+2)!·t^{−3−n}; the error is O(j^{−1}|t|^{−4−n}), and O(j^{−1}|t|^{−5−n}) for the derivatives. So χ_0G_{η_j} → c_nχ_0t^{−3−n} in 𝒳 with c_n ≠ 0, and (ii) gives ⟨τ,χ_0t^{−3−n}⟩ = 0 for all n ≥ 0.
2. Let G ∈ C_c^∞(R). The function g(y) = y^{−3}G(1/y), g(0) = 0, is in C^∞([−1/α,1/α]), because it is 0 near y = 0. Let p_m be polynomials with p_m → g in C¹([−1/α,1/α]). For |t| ≥ α the function t^{−3}(p_m − g)(1/t) is at most |t|^{−3}‖p_m − g‖_∞, and its derivative is at most 3|t|^{−4}‖p_m − g‖_∞ + |t|^{−5}‖p_m' − g'‖_∞. So χ_0(t)t^{−3}p_m(1/t) → χ_0G in 𝒳, and ⟨τ,G⟩ = ⟨τ,χ_0G⟩ = 0 by 1. ∎

**Case w > 0.** Given: τ is continuous on C¹(T), ⟨τ,f⟩ = 0 if supp f ⊂ W_∞, ⟨τ,R_v⟩ = 0 for v ∈ C_c^∞(W_∞). Claim: τ = 0.

As in 1. (v = mollified derivatives of δ_0) ⟨τ,χ_0 (d/dx)^n sin^{−2}(x/2)⟩ = 0 for all n ≥ 0. Let s = cot(x/2). Then sin^{−2}(x/2) = 1 + s² and d/dx = −½(1 + s²)d/ds. By induction (d/dx)^n(1 + s²) = (1 + s²)q_n(s) with q_0 = 1, q_{n+1} = −½((1 + s²)q_n)', so q_n is a polynomial of degree exactly n. Hence ⟨τ,χ_0(1 + s²)p(s)⟩ = 0 for every polynomial p. If f ∈ C^∞(T), then f/(1 + s²) is a C^∞ function of s ∈ [−cot(α/2),cot(α/2)], that is, on {α ≤ |x| ≤ π}. Approximate it in C¹ by polynomials: ⟨τ,f⟩ = ⟨τ,χ_0f⟩ = 0. ∎

Numerical illustration: `lemma9_density.py`, output `lemma9_2.txt`: the distance of φ_P to the functions y³p(y), y = 1/x, deg p < K, in the norm dual to V_0 decreases to 0 as K grows (slowly for narrow cut-offs or far arcs P; "nan" = the linear programme failed for numerical reasons). The constant ε_1 of Lemma 9 is therefore extremely small, which is harmless for the theorem.
