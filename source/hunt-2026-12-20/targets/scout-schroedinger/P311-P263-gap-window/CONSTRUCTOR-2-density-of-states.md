# P311 and P263, second part: the density of states of the Anderson-Bernoulli model with small coupling is C^k at all scales above exp(−λ^{-1/12})

22 December 2026. AI-generated text. It uses Lemma 5, (5.1) and the notation of `CONSTRUCTOR.md` (sections and formulas of that file are cited with their numbers) and Corollary A' of `CHANGES.md`.

## 1. Statement

Let V_n be independent, P(V_n = 1) = P(V_n = −1) = ½, H = Δ + λV on ℓ²(Z) (Δ = sum of the two shifts), 𝒩 its integrated density of states and L ≥ 0 its Lyapunov exponent.

**Theorem E.** Let 0 < δ < 1 and k ≥ 1. There are λ_0 > 0 and C (depending on δ and k) such that for 0 < λ < λ_0 there are functions 𝒩_λ, L_λ ∈ C^k([−2+δ, 2−δ]) with C^k norms at most λ^{-C} and

  |𝒩(E) − 𝒩_λ(E)| ≤ exp(−λ^{-1/12}),  |L(E) − L_λ(E)| ≤ exp(−λ^{-1/12})  for |E| ≤ 2 − δ.

So for every small λ, without an arithmetic condition, 𝒩 looks like a C^k function at all scales h ≥ exp(−λ^{-1/12}); for example its k-th differences with step h are at most λ^{-C}h^k + 2^k exp(−λ^{-1/12}).

**Context.** In arXiv:1307.6867 Bourgain writes: "It is believed that in fact for λ → 0, 𝒩(E) becomes arbitrarily smooth and in particular d𝒩(E)/dE is bounded for |λ| small enough" (Introduction). He proves that 𝒩 is C^k on |E| < 2 − δ if λ < λ_0 is algebraic with the conditions (0.4) and (0.5) on degree, height and conjugates (Theorem), and he says that the gap (0.12) without arithmetic conditions "would enable us to show that the density of states of the A-B model is C^k-smooth provided the coupling λ ≠ 0 is sufficiently small" (Section 4). Theorem E is what the gap in the window (Theorem A, Corollary A') gives. It says nothing about scales below exp(−λ^{-1/12}); in particular it does not give that 𝒩 is Lipschitz. The proof follows the plan of Sections 2 and 3 of arXiv:1307.6867. The new point is the truncation: smooth data do not reach the frequencies above exp(λ^{-a}) in λ^{-3} steps, and λ^{-3} steps are enough for the convergence to equilibrium up to exp(−λ^{-1/12}).

**What was known at finite scales.** E. Hart, B. Virág, *Hölder continuity of the integrated density of states in the one-dimensional Anderson model*, arXiv:1506.06385 (Comm. Math. Phys. 355 (2017), 839-863), Theorem 1: for γ < |E| < 2 − γ, 𝒩[E, E+h] ≤ (2/λ³) h^{1−460λ/γ} (single-site laws with mean 0, variance 1, support in [−1,1]). For h ≥ e^{-1/λ} this is at most C_γ λ^{-3} h. So for k = 1 and away from E = 0 a statement like Theorem E follows from their theorem, even at smaller scales. For k ≥ 2 I found nothing in the literature.

## 2. Preparations

Fix δ, let |E| ≤ 2 − δ, E = 2cos κ, S = S_E as in Section 6, g̃_± = Sg_±S^{-1} = rot(κ)h_±, h_± = exp(λM_±) with M_± ∈ sl_2(R), ‖M_±‖ ≤ C. Constants depend on δ (and on s, k where this is said), not on E and λ. All functions are now π-periodic. ‖·‖ is the L² norm for the normalised measure dθ/2π, Λ = (1 − ∂_θ²)^{1/2}, ‖F‖_s = ‖Λ^sF‖ (so ‖·‖_1 is always the H¹ norm). Let

  TF = ⅓(F + F∘τ_{g̃_+} + F∘τ_{g̃_-}),  UF = ⅓(F + ρ_{g̃_+}^{-1}F + ρ_{g̃_-}^{-1}F),  ρ_g^{-1}F = (τ_g')^{1/2} F∘τ_g.

T is an average of compositions, so ‖TF‖_∞ ≤ ‖F‖_∞. U is an average of unitary operators and it is positive: F ≥ 0 implies UF ≥ 0.

**Lemma E1.** For λ ≤ λ_0(δ) and s = 0, 1, 2, …: ‖[Λ^s, T]F‖ ≤ C_sλ‖F‖_s, ‖[Λ^s, U]F‖ ≤ C_sλ‖F‖_s, and ‖TF − UF‖ ≤ Cλ‖F‖.

*Proof.* F∘τ_{g̃_±} = G∘τ_{h_±} with G(θ) = F(θ + κ). The translation commutes with Λ^s and is an isometry of all H^s. G∘τ_{exp(tM)} = e^{tX}G with X = ξ_M∂_θ, where ξ_M is a trigonometric polynomial with frequencies 0, ±2. The matrix coefficients of [Λ^s, X] go from n to n ± 2 and are O((1+|n|)^s), so ‖[Λ^s, X]G‖ ≤ C_s‖G‖_s. As X + X* = −ξ_M' is bounded, d/dt‖e^{tX}G‖_s² ≤ C_s‖e^{tX}G‖_s², so e^{tX} is bounded on H^s for |t| ≤ 1. Duhamel's formula [Λ^s, e^{λX}] = ∫_0^λ e^{(λ−r)X}[Λ^s, X]e^{rX}dr gives the first claim. For U replace X by X + ½ξ_M'. The last claim holds because τ_{g̃_±}' = 1 + O(λ). ∎

**Lemma E2.** For all f ∈ L²(S) and 0 < s ≤ 1 the functional D of Section 5 satisfies D(f) ≥ (s/36)‖f‖.

*Proof.* Let ‖f‖ = 1, ε = D(f), n = ⌈2/s⌉ ≤ 3/s, a = u^n, b = v^n, t = ns ≥ 2, and let μ be the measure |f|²dθ/2π. Let Ω_1 = {|cos θ| < |sin θ|}, Ω_2 = {|cos θ| > |sin θ|}. If |x| < |y| and j ≠ 0, then |x + jty| ≥ 2|y| − |x| > |y|. So τ_{a^j}Ω_1 ⊂ Ω_2 for j ≠ 0, and the sets τ_{a^j}Ω_1, j = 0, 1, 2, are disjoint. |ρ_gf|²dθ is the image of |f|²dθ under τ_g, so |μ(τ_{a^j}Ω_1) − μ(Ω_1)| ≤ ∫||f|² − |ρ_{a^j}f|²|dθ/2π ≤ 2‖f − ρ_{a^j}f‖ ≤ 2jnε. Hence 3μ(Ω_1) ≤ 1 + 6nε. In the same way (with b) 3μ(Ω_2) ≤ 1 + 6nε. Since μ(Ω_1) + μ(Ω_2) = 1, we get 3 ≤ 2 + 12nε, so ε ≥ 1/(12n) ≥ s/36. ∎

(An inequality of this form is (0.13) of arXiv:1307.6867, quoted there from C. Shubin, R. Vakilian, T. Wolff.)

*Parameters.* Let τ = 1/44, a = 1/11, m_A = ⌈8/τ⌉ + 3, m = m_A + 1, N_1 = λ^{-m}, N_2 = exp(λ^{-a}), ϑ = 2τ + 10a = 21/22 < 1, J = ⌈λ^{-3}⌉. Let Π be the orthogonal projection to the frequencies |n| ≤ N_2.

**Lemma E3.** For small λ: (i) ‖U‖ ≤ 1 − cλ². (ii) If F has spectrum in N_1 ≤ |n| ≤ N_2, then ‖UF‖ ≤ (1 − cλ^ϑ)‖F‖ and ‖TF‖ ≤ (1 − cλ^ϑ)‖F‖.

*Proof.* For vectors a_1, a_2, a_3 of equal norm, ‖(a_1+a_2+a_3)/3‖² = ‖a_1‖² − (1/9)Σ_{i<j}‖a_i − a_j‖². So ‖UF‖² ≤ ‖F‖² − (1/18)D_±², where D_± = ‖F − ρ_{g̃_+}F‖ + ‖F − ρ_{g̃_-}F‖ = ‖f − ρ_{g_+}f‖ + ‖f − ρ_{g_-}f‖ with f = ρ_S^{-1}F. (i) follows from (5.1) and Lemma E2 with s = 2λ. (ii) By Lemma 5, f = f' + f'' where f' has spectrum in N_1/C ≤ |n| ≤ CN_2 and ‖f''‖ ≤ CN_1^{-1}‖F‖. Corollary A' gives D_± ≥ λ^τ(log(CN_2))^{-5}‖f'‖ − 4‖f''‖ ≥ cλ^{τ+5a}‖F‖. This gives the claim for U. By Lemma E1 the claim for T follows, because λ is much smaller than λ^ϑ. ∎

## 3. Sobolev bounds that are uniform in time

**Proposition E4.** Let s ≥ 1. For λ < λ_0(δ, s), 0 ≤ j ≤ J and F ∈ H^s:

  ‖(ΠT)^jF‖_s ≤ λ^{-C}‖F‖_s,  ‖(ΠU)^jF‖_s ≤ λ^{-C}‖F‖_s,  ‖T^jF − (ΠT)^jF‖_∞ ≤ λ^{-C}N_2^{-1/2}‖F‖_s,

with C = C(δ, s).

*Proof.* Let R ∈ {T, U} and F_j = (ΠR)^jF. For j ≥ 1 write F_j = F_j^L + F_j^H with the frequencies |n| < N_1 and N_1 ≤ |n| ≤ N_2. By Lemmas E1 and E3, applied to Λ^sF_j^H,

  ‖RF_j^H‖_s ≤ ‖RΛ^sF_j^H‖ + C_sλ‖F_j^H‖_s ≤ (1 − cλ^ϑ + C_sλ)‖F_j^H‖_s ≤ (1 − (c/2)λ^ϑ)‖F_j‖_s,

and ‖RF_j^L‖_s ≤ C_s‖F_j^L‖_s ≤ C_sN_1^s‖F_j‖. So ‖F_{j+1}‖_s ≤ (1 − (c/2)λ^ϑ)‖F_j‖_s + C_sN_1^s‖F_j‖ for j ≥ 1, and ‖F_1‖_s ≤ 2‖F‖_s. By iteration

  (E4) ‖F_j‖_s ≤ 2‖F‖_s + C_sλ^{-ϑ}N_1^s max_{i<j}‖F_i‖.

For R = U we have ‖F_i‖ ≤ ‖F‖, and the second bound follows. For R = T let S_j = max_{i≤j}‖F_i‖_s. From T^i − (ΠT)^i = Σ_{r<i}T^{i−1−r}(1−Π)T(ΠT)^r, ‖T‖_{∞→∞} ≤ 1 and ‖(1−Π)G‖_∞ ≤ Σ_{|n|>N_2}|Ĝ(n)| ≤ C_sN_2^{-(s−1/2)}‖G‖_s we get

  (E5) ‖T^iF − F_i‖_∞ ≤ C_s i N_2^{-1/2} S_{i−1}, so ‖F_i‖ ≤ ‖F_i‖_∞ ≤ ‖F‖_∞ + C_sJN_2^{-1/2}S_j for i ≤ j ≤ J.

Insert this into (E4). As N_2 grows faster than every power of 1/λ, C_sλ^{-ϑ}N_1^sC_sJN_2^{-1/2} ≤ ½ for small λ. So S_j ≤ 4‖F‖_s + 2C_sλ^{-ϑ}N_1^s‖F‖_∞ ≤ λ^{-C}‖F‖_s. The last bound follows from (E5). ∎

**Proposition E5.** For small λ and 0 ≤ j ≤ J, ‖U^j1‖_∞ ≤ λ^{-C}e^{−cλ²j} + N_2^{-1/4}. For F ∈ C¹, max T^jF − min T^jF ≤ C‖F‖_{C¹}‖U^j1‖_∞.

*Proof.* Let v_j = (ΠU)^j1 and b = max_{j≤J}‖U^j1‖_∞ < ∞. As U is positive, ‖U^iG‖_∞ ≤ b‖G‖_∞ for i ≤ J. From U^j1 = v_j + Σ_{r<j}U^{j−1−r}(1−Π)Uv_r and Proposition E4 with s = 1

  ‖U^j1‖_∞ ≤ ‖v_j‖_∞ + bJ·CN_2^{-1/2}λ^{-C}.

The last term is ≤ b/2 for small λ, so b ≤ 2 max_j‖v_j‖_∞ ≤ C max_j‖v_j‖_1 ≤ λ^{-C}. With this bound for b the last term is ≤ N_2^{-1/4}. Finally ‖v_j‖_∞ ≤ C‖v_j‖^{1/2}‖v_j‖_1^{1/2}, and ‖v_j‖ ≤ ‖U‖^j ≤ e^{−cλ²j} by Lemma E3(i).

We have T^jF(θ) = E F(τ_wθ) and U^j1(θ) = E(τ_w'(θ))^{1/2} = E|we(θ)|^{-1}, where w is a product of j independent factors with the uniform distribution on {1, g̃_+, g̃_-}. For a π-periodic F, |F(φ) − F(φ')| ≤ C‖F‖_{C¹}|sin(φ−φ')|^{1/2}, and |sin(τ_wθ − τ_wθ')| = |sin(θ−θ')|/(|we(θ)||we(θ')|), because det w = 1. So |T^jF(θ) − T^jF(θ')| ≤ C‖F‖_{C¹}E(|we(θ)||we(θ')|)^{-1/2} ≤ C‖F‖_{C¹}‖U^j1‖_∞ by the Cauchy-Schwarz inequality. ∎

## 4. The Lyapunov exponent

Let Φ_E(θ) = ⅓(log|g̃_+e(θ)| + log|g̃_-e(θ)|). It is π-periodic in θ, and its derivatives in (E, θ) are bounded for |E| ≤ 2−δ, uniformly in λ ≤ λ_0. For the random product w of j factors as above, E log|we(θ)| = Σ_{i<j}T^iΦ_E(θ). The number of factors different from 1 is binomial with mean 2j/3, and log‖w‖ − log 2 ≤ ∫log|we(θ)|dθ/2π ≤ log‖w‖ (since |we(θ)| ≥ ‖w‖|cos(θ − θ_w)|). So

  (4.1) ⅔L(E) = lim_j (1/j)Σ_{i<j}∫T^iΦ_E dθ/2π.

All functions T^iΦ_E with i ≥ J have their values between min T^JΦ_E and max T^JΦ_E. By (4.1) and Proposition E5, |⅔L(E) − T^JΦ_E(0)| ≤ C(λ^{-C}e^{−c/λ} + N_2^{-1/4}) ≤ N_2^{-1/5}. Define

  L_λ(E) = (3/2)((ΠT_E)^JΦ_E)(0).

By Proposition E4 (s = 1), |L(E) − L_λ(E)| ≤ ε_1 := N_2^{-1/6} for |E| ≤ 2 − δ and small λ.

*Derivatives in E.* L_λ is a smooth function of E, because on the finite-dimensional space of the trigonometric polynomials of degree ≤ N_2 the operator ΠT_E is a matrix with smooth entries. The map (E, θ) ↦ τ_{g̃_±(E)}θ is smooth, with bounds that do not depend on λ ≤ λ_0. So ∂_E^r(F∘τ_{g̃_±(E)}) is a combination of F^{(i)}∘τ_{g̃_±(E)}, i ≤ r, with smooth bounded coefficients, and ‖(∂_E^rT_E)F‖_s ≤ C_{r,s}‖F‖_{s+r}. By Leibniz' rule ∂_E^r[(ΠT_E)^JΦ_E] is a sum of at most (J+1)^r terms

  (ΠT)^{j_0}(Π∂^{r_1}T)(ΠT)^{j_1}⋯(Π∂^{r_q}T)(ΠT)^{j_q}∂^{r_{q+1}}Φ_E,  r_1 + … + r_{q+1} = r, j_i ≤ J.

By Proposition E4 with s = 1, …, r+1 each of them has H¹ norm at most λ^{-C}: start with ∂^{r_{q+1}}Φ_E in H^{1+r_1+…+r_q}; the powers of ΠT are bounded by λ^{-C} on each H^s, and Π∂^{r_i}T loses r_i derivatives. Since J ≤ 2λ^{-3}, we get

  (4.2) |∂_E^rL_λ(E)| ≤ λ^{-C}  for r ≤ k + 1, |E| ≤ 2 − δ.

This proves the statement on L (with N_2^{-1/6} ≤ exp(−λ^{-1/12}) for small λ).

## 5. The integrated density of states

By the Thouless formula ((0.2) of arXiv:1307.6867) L(E) = ∫log|E − E'|d𝒩(E') for almost every real E, and so 0 ≤ L(E) ≤ log(|E| + 3) for almost every E. Let ℓ(E + iη) be the same integral with E + iη in place of E. As log|x + iη| is the Poisson integral of log|x|, ℓ(E + iη) = ∫P_η(t)L(E + t)dt, P_η(t) = η/(π(t²+η²)).

*Step 1 (Lipschitz bound at finite scales).* For almost every |E| ≤ 2 − 2δ and 0 < η ≤ 1

  ½log 2·𝒩([E−η, E+η]) ≤ ½∫log(1 + η²/(E−E')²)d𝒩(E') = ℓ(E+iη) − L(E) = ∫P_η(t)(L(E+t) − L(E))dt.

For |t| ≤ δ, |L(E+t) + L(E−t) − 2L(E)| ≤ λ^{-C}t² + 4ε_1 by (4.2). So the part |t| ≤ δ of the last integral is at most λ^{-C}η + 4ε_1, and the part |t| > δ is at most C_δη. Hence 𝒩([E−η, E+η]) ≤ λ^{-C}η + Cε_1, first for almost every and then for every |E| < 2 − 2δ.

*Step 2 (mollification).* Let ψ ∈ C_c^∞(−1,1), ψ ≥ 0, ∫ψ = 1, h = ε_1^{1/(k+2)}, ψ_h(x) = ψ(x/h)/h and 𝒩_λ = 𝒩∗ψ_h. By Step 1, |𝒩 − 𝒩_λ| ≤ 𝒩([E−h, E+h]) ≤ λ^{-C}h + Cε_1 ≤ N_2^{-1/(7(k+2))} ≤ exp(−λ^{-1/12}) for |E| ≤ 2 − 3δ and small λ.

*Step 3 (C^k bound).* Let ℒ = L∗ψ_h, so ℒ(E) = ∫log|E − E'|n_h(E')dE' with n_h = 𝒩_λ' ∈ C_c^∞. For |E| ≤ 2 − (3/2)δ and r ≤ k + 1

  |ℒ^{(r)}| ≤ |(∂^rL_λ)∗ψ_h| + |(L − L_λ)∗∂^rψ_h| ≤ λ^{-C} + C_rε_1h^{-r} ≤ 2λ^{-C}.

With the Hilbert transform 𝓗f(x) = (1/π)p.v.∫f(y)/(x−y)dy we have ℒ' = π𝓗n_h and 𝓗² = −1 on L², so n_h = −(1/π)𝓗ℒ'. Let χ ∈ C_c^∞ be supported in |E| < 2 − (3/2)δ and χ = 1 for |E| ≤ 2 − 2δ. Since 𝓗 commutes with derivatives and ‖𝓗f‖_∞ ≤ C(‖f‖_∞ + ‖f'‖_∞) for f supported in [−2,2], the function 𝓗(χℒ') has C^{k−1} norm at most λ^{-C}. For |E| ≤ 2 − 3δ and r ≤ k − 1 an integration by parts in E' gives

  |∂_E^r∫(1−χ(E'))ℒ'(E')/(E−E')dE'| ≤ C_{δ,r}∫|ℒ(E')|/(1+E'²)dE' ≤ C.

So n_h has C^{k−1} norm at most λ^{-C} on |E| ≤ 2 − 3δ, and 𝒩_λ has C^k norm at most λ^{-C} there. With δ/3 in place of δ this proves Theorem E. ∎

## 6. Remarks

1. The exponent 1/12 is not optimal, and I did not try to improve it. It must be smaller than 1/10, because the gain λ^{2τ}(log N_2)^{-10} in Lemma E3 must beat the loss Cλ from the comparison of T and U.
2. The power of 1/λ in the C^k norms comes from N_1^s = λ^{-ms} in (E4) and from the number J of steps. I did not look for the best power.
3. The proof shows more: for every small λ and all times j ≤ λ^{-3} the averages (ΠT)^j are bounded on all H^s, s ≤ s(λ), by powers of 1/λ. The frequencies above N_2 are never reached from smooth data, because the contraction in the window is much faster than the change of the frequencies, which is by a factor 1 + O(λ) in each step.

## 7. What this does and does not settle

Settled: for every small coupling, without arithmetic conditions, the integrated density of states and the Lyapunov exponent on |E| ≤ 2 − δ are within exp(−λ^{-1/12}) of functions with C^k norm at most λ^{-C}. Not settled: anything at smaller scales. The conjecture that 𝒩 is C^k, or only Lipschitz, for all small λ stays open.
