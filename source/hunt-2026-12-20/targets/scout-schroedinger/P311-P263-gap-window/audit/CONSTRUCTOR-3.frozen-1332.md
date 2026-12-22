# P311 and P263, third part: the Furstenberg measure at small coupling is close to a measure with a C^k density

22 December 2026. AI-generated text. Notation and numbers of `CONSTRUCTOR.md`; Corollary A' is in `CHANGES.md`. (Answer to the question whether Theorems C and E give a statement for the measure ν_E itself: yes, it follows from Theorem C alone, if the window in Theorem C is made explicit with Corollary A'.)

## 1. Statements

**Proposition 6' (Proposition 6 with an explicit window).** Let 0 < δ < 1, 0 < τ ≤ 1, K ≥ 1. There are m, C_0, λ_0 > 0 (depending on δ, τ, K) such that for 0 < λ < λ_0, |E| ≤ 2 − δ, N_1 ≥ λ^{-m}, all f with spectrum in N_1 ≤ |n| ≤ exp(λ^{-τ/12}) and all integers j with C_0λ^{-7τ/8}log N_1 ≤ j ≤ 1/λ: ‖P_jf‖ ≤ N_1^{-K}‖f‖.

So Theorem B holds with the window λ^{-m} ≤ |n| ≤ exp(λ^{-τ/12}), and Theorem C with the window λ^{-m} ≤ |n| ≤ exp(λ^{-1/12}) for every k (m and λ_0 depend on k and δ).

**Theorem F.** Let 0 < δ < 1, k ≥ 1. There are C, λ_0 > 0 (depending on δ, k) such that for all 0 < λ < λ_0, |E| ≤ 2 − δ and every stationary probability measure ν_E on P_1(R) of ν_{λ,E} there is a smooth probability density p on P_1(R) with ‖p‖_{C^k} ≤ λ^{-C} and

  |∫F dν_E − ∫F p| ≤ exp(−½λ^{-1/12}) ‖F'‖_∞  for all F ∈ C¹(P_1(R)).

In other words, the Wasserstein distance W_1 of ν_E and p is at most exp(−½λ^{-1/12}).

(The stationary measure is unique, by Furstenberg's theorem, but this is not used.)

## 2. Proofs

*Proposition 6'.* In the proof of Proposition 6 replace Theorem A by Corollary A' with the parameter τ' = τ/48, and let m = ⌈8/τ'⌉ + 4. G_j'' has spectrum in N_1/C ≤ |n| ≤ C exp(λ^{-τ/12}), where N_1/C ≥ λ^{-m+1} for small λ. The proof of Corollary A' gives D(G_j'') ≥ λ^{τ'}(log(C exp(λ^{-τ/12})))^{-5}‖G_j''‖ ≥ cλ^{τ'+5τ/12}‖G_j''‖. So for ‖G_j‖ ≥ N_1^{-K-1}‖f‖ we get D(G_j') ≥ (c/2)λ^{τ'+5τ/12}‖G_j‖ as before (N_1^{-1} ≤ λ^m is much smaller than λ^{τ'+5τ/12}), and with ϑ = 2τ' + 10τ/12 = 7τ/8 < 1

  ‖G_{j+2}‖ ≤ (1 − c'λ^ϑ + Cλ)‖G_j‖ ≤ (1 − c_3λ^ϑ)‖G_j‖.

If ‖G_i‖ ≥ N_1^{-K-1}‖f‖ for all i ≤ j, then ‖G_j‖ ≤ C exp(−c_3λ^ϑ(j−1)/2)‖f‖ ≤ CN_1^{-K-1}‖f‖ as soon as c_3λ^ϑ(j−1)/2 ≥ (K+1)log N_1. The rest of the proof does not change. ∎

*Theorem C with the window exp(λ^{-1/12}).* Take τ = 1, K = 2k + 2, N_1 = |n|, f = e_{−n} in the proof of Theorem C, and j = ⌈C_0λ^{-7/8}log|n|⌉ ≤ C_0λ^{-23/24} + 1 ≤ 1/λ. ∎

*Theorem F.* Consider functions and measures on P_1(R) as π-periodic objects on S, so that only even frequencies occur, and densities with respect to dθ/2π. By Theorem C for k + 2 there is m with |\hat ν_E(n)| ≤ |n|^{-k-2} for λ^{-m} ≤ |n| ≤ N := ⌊exp(λ^{-1/12})⌋; for all n, |\hat ν_E(n)| ≤ 1. Let 𝔽_N(t) = Σ_{|n|<N}(1 − |n|/N)e^{int} ≥ 0 be the Fejér kernel and p = ν_E∗𝔽_N, p(θ) = ∫𝔽_N(θ − φ)dν_E(φ). Then p ≥ 0, p is a trigonometric polynomial of mean 1, and for 0 ≤ r ≤ k

  ‖p^{(r)}‖_∞ ≤ Σ_{|n|<N}|n|^r|\hat ν_E(n)| ≤ 3λ^{-m(r+1)} + Σ_{n≠0}|n|^{-2} ≤ λ^{-C}

(0^0 = 1). For F ∈ C¹, ∫F p dθ/2π = ∫(F∗𝔽_N)dν_E, and |F∗𝔽_N − F| ≤ ‖F'‖_∞∫_{−π}^{π}𝔽_N(t)|t|dt/2π ≤ C(log N/N)‖F'‖_∞, because 𝔽_N(t) ≤ min(N, π²/(Nt²)). For small λ, C log N/N ≤ N^{-1/2}/2 ≤ exp(−½λ^{-1/12}). ∎

## 3. What this does and does not settle

For every small coupling, without arithmetic conditions, the Furstenberg measure looks like a measure with a C^k density at all scales above exp(−½λ^{-1/12}). It is not claimed that ν_E is absolutely continuous. (Known: absolutely continuous with C^k density for the algebraic couplings of arXiv:1307.6867, Section 4, item 2.)

## 4. Sanity checks for CONSTRUCTOR-2-density-of-states.md

`check_dos.py`, `check_dos_out.txt` (floating point, not a part of the proof), frequencies up to 400, (E, λ) = (1, 0.4), (1, 0.2), (0, 0.3), (0.5, 0.3): the value (3/2)(ΠT)^jΦ_E is constant to six digits after j = 200 steps and agrees with a direct simulation of the Lyapunov exponent (0.02826 / 0.02825, 0.00676 / 0.00678, 0.01045 / 0.01046, 0.01222 / 0.01223) and, away from E = 0, with the leading term λ²/(2(4−E²)). The H² norm of (ΠT)^jΦ_E − mean does not grow; max U^j1 decreases like exp(−cλ²j).

In Sections 3 and 4 of that file the letter E in "E F(τ_wθ)", "E|we(θ)|^{-1}", "E log|we(θ)|" denotes the expectation, not the energy.
