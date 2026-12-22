<!-- Blind reconstruction for P141. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-de6b1138-7b58-5932-b88b-aec3673625a6) that saw only
the statement, not our proof; final message of 11:25 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

Statement copied word for word on Tue Dec 22 10:39:59 AM UTC 2026 (output of `date -u`), before any work on it.

## 0. THE STATEMENT (word for word)

```text
THE STATEMENT (it may be true or false; find out which)

Notation. T^d = R^d/(2 pi Z)^d, d >= 1, with normalised Lebesgue measure; n in Z^d, |n| = max |n_i|, <n> = 1+|n|; u = sum u_n e^{i n.x}; v_n = V^(n) the Fourier coefficients of V; P = probability with respect to sigma below.
Assumptions.
(A) A is the Fourier multiplier with symbol lambda_n = a_n + w_n sigma_n, where a_n >= 1 and w_n are fixed numbers with C^{-1}<n>^2 <= a_n <= C<n>^2 and C^{-1}<n>^{-m} <= w_n <= 1 for some m >= 0, and the sigma_n are independent and uniformly distributed in [0,1].
(V) v_n is real and |v_n| <= C exp(-c (log(2+|n|))^gamma) for some gamma > 2, c > 0.
(H) H(z, zbar) is a real-valued polynomial, a sum of terms h_{ab} z^a zbar^b with a+b >= 3, and bounded from below (for example H = |z|^4/2).
Equation: i u_t + A u + V * [ (dH/d ubar)(u * V) ] = 0, a Hamiltonian system with energy sum lambda_n |u_n|^2 + int H(V*u) dx.
Gibbs measure: g = product over n of (lambda_n/pi) e^{-lambda_n |u_n|^2} d^2u_n, mu = Z^{-1} exp(-int H(V*u) dx) g; it lives on H^s(T^d), s < 1 - d/2.
An infinite-dimensional Kronecker torus of the flow S_t is a set U(T^{Z^d}), where U : T^{Z^d} -> H^s is continuous (product topology) and injective and S_t U(theta) = U(theta + t Omega) for all t and theta, with a frequency vector Omega = (Omega_n) that is rationally independent (no nontrivial finite integer combination vanishes).

Theorem.
(o) For every sigma the equation has a unique global flow S_t on H^s; it is continuous and preserves mu.
(a) For P-almost every sigma there is a compact S_t-invariant set 𝒯 in H^s with mu(𝒯) > 0 that is a disjoint union of infinite-dimensional Kronecker tori. (No smallness of V or H is assumed.)
(b) If H is replaced by H(eps z), then for every eta > 0 there is eps_0 > 0 such that for 0 < eps <= eps_0, with P-probability at least 1 - eta, there is such a set 𝒯 with mu(𝒯) >= 1 - eta.
(c) The ergodic components of mu restricted to 𝒯 are the tori with their Haar measures; in particular (S_t, mu) is not ergodic.
```

## 1. ANSWER

**The theorem is TRUE as stated** (all d ≥ 1, γ > 2, m ≥ 0). Nothing has to be changed. Complete proofs of (o), (a), (b), (c) follow. No KAM theorem is quoted; the KAM step is proved here. Used without proof are only textbook facts: Picard–Lindelöf and Gronwall, Liouville's theorem, Cauchy's inequality and the Schwarz lemma for analytic functions of one variable, Stone–Weierstrass, outer regularity of Borel measures, Fubini. I opened neither the repository nor any paper.

Idea.

1. Work with z_n = u_n itself (no action-angle variables) with weights R_n(s) = (2M_n)^{1/2} e^{sρ_n}, ρ_n = (log(e+|n|))^{2+2κ}, where M_n is the largest value of |u_n|² that is admitted. The decay of V^ beats these weights, and all estimates are independent of the number of modes.
2. The randomness of the λ_n gives the small divisor bounds. γ > 2 is exactly what makes the loss of analyticity summable (Lemma 6, Step 2).
3. All maps of the iteration live on open subsets of phase space and move finitely many modes, so they preserve Lebesgue measure exactly. The Gibbs measure of the union of the tori is computed by this change of variables, and "for every action, most σ" becomes "for most σ, most actions" by Fubini.
4. Low modes in (a): only mu(𝒯) > 0 is needed, and the event "|u_n| ≤ δ for the finitely many low modes" has positive Gibbs measure. As H starts with cubic terms, the perturbation is small on this event, also relative to the small divisors.

## 2. NOTATION AND CONSTANTS

J := Z^d; ⟨n⟩ = 1+|n|. C_A ≥ 1 and m are the constants of (A); C_V ≥ 1, c, γ those of (V); p := deg H (p := 3 if H = 0); C_H := 1 + Σ|h_{ab}|. "The data" are d, m, C_A, C_V, c, γ, H. ℙ is the probability. "eps" is the coupling constant of (b); the Greek ε_ν are KAM parameters. The letter e is 2.718…, and

(2.0) y e^{−τy} ≤ 1/(eτ) for y ≥ 0, τ > 0.

l_n := log(e+|n|) ≥ 1; κ := ½ min(γ−2, 1) ∈ (0,½]; ρ_n := l_n^{2+2κ} ≥ 1.

k always denotes an integer vector (k_n), n ∈ J, with finite support; ρ(k) := Σ|k_n|ρ_n ≥ |k|₁ := Σ|k_n|.

s_0 := ¼ min(1, c(log 2)^γ) ≤ ¼; s_∞ := ¾ s_0; S_0 := Σ_n e^{−s_0ρ_n/2}.

(2.1) |v_n| ≤ C_V e^{−4s_0ρ_n}.

(For y ≥ 0 the quotient log(2+y)/log(e+y) is increasing, hence ≥ log 2. So c(log(2+|n|))^γ ≥ c(log 2)^γ l_n^γ ≥ 4s_0 l_n^{2+2κ}, as l_n ≥ 1 and 2+2κ ≤ γ.)

(2.2) Σ_n ⟨n⟩^q e^{−τρ_n} < ∞ for all real q and all τ > 0, because ρ_n ≥ l_n².

I use λ instead of σ as parameter: under ℙ the λ_n are independent and uniform on [a_n, a_n+w_n]; Λ := Π[a_n, a_n+w_n]. I write g_λ, μ_λ. Note a_n ≤ λ_n ≤ a_n + w_n ≤ 2a_n.

W(u) := ∫H(V∗u)dx and 𝒩_n(u) := ∂W/∂ū_n = v_n·[(∂H/∂z̄)(V∗u)]^(n). The equation reads

(2.3) u̇_n = iλ_n u_n + i𝒩_n(u), n ∈ J, that is u̇_n = i ∂/∂ū_n (Σλ_n|u_n|² + W(u)).

Coupling. ∂/∂z̄ [H(eps z)] = eps (∂H/∂z̄)(eps z). So the system with H(eps z) is the system with the same H and with eps·V instead of V, and (2.1) stays true for eps·V if eps ≤ 1. From now on H is fixed and V is any potential with (2.1); in (b), v_n is replaced by eps·v_n. Some or all v_n may be 0.

## 3. PROOF OF (o)

Fix λ ∈ Λ and s < 1−d/2; ‖u‖² := Σ⟨n⟩^{2s}|u_n|². C denotes constants depending on the data and s only. Since 2s−2 < −d, ∫‖u‖²dg_λ = Σ⟨n⟩^{2s}/λ_n < ∞, so g_λ lives on H^s.

**3.1 Nonlinearity.** Put q(u) := Σ|v_n||u_n| ≤ C‖u‖. The polynomial ∂H/∂z̄ has degree ≤ p−1 and the ℓ¹ norm of Fourier coefficients is submultiplicative, so

(3.1) |𝒩_n(u)| ≤ C|v_n|(1+q(u))^{p−1}, |𝒩_n(u)−𝒩_n(u')| ≤ C|v_n|(1+‖u‖+‖u'‖)^{p−2}‖u−u'‖.

Hence 𝒩 : H^s → H^s is Lipschitz on bounded sets.

**3.2 Local solutions.** With y(t) := e^{−itA}u(t), (2.3) becomes ẏ = i e^{−itA}𝒩(e^{itA}y). The e^{itA} are isometries of H^s, strongly continuous in t. So the right side is continuous in (t,y) and Lipschitz in y on bounded sets, uniformly in t. Picard–Lindelöf: there is a unique maximal solution, it depends continuously on u(0), and it is global unless ‖y(t)‖ → ∞ in finite time. ("Solution": u ∈ C(R;H^s) with (2.3) for each n; this is equivalent to the integrated equation for y in H^s.)

**3.3 No blow-up.** Let 0 ≤ t ≤ T, t < T_max (negative t in the same way); δ(t) := y(t)−y(0), X(t) := Σλ_n|δ_n(t)|², M(t) := sup_{[0,t]}X^{1/2}. By (3.1) δ_n(t) decays in n faster than every power, uniformly on compact time intervals, so X is finite and continuous.

Energy: Σλ_n(|u_n(t)|²−|u_n(0)|²) + W(u(t)) does not depend on t. Indeed 𝒩_n(u) decays faster than every power and u_n grows at most like a power, so termwise differentiation is allowed; d|u_n|²/dt = 2Re(ū_n i𝒩_n) = −2Im(ū_n𝒩_n), and dW/dt = 2ReΣ conj(𝒩_n)u̇_n = 2ReΣ iλ_n conj(𝒩_n)u_n = 2Σλ_n Im(ū_n𝒩_n).

As W ≥ inf H and |u_n(t)|² = |y_n(0)+δ_n(t)|², this gives X(t) ≤ W(u(0)) − inf H + 2Σλ_n|u_n(0)||δ_n(t)|. Split the last sum at |n| = N, N ≥ 0 an integer. For |n| ≤ N use Cauchy–Schwarz: this part is ≤ C(1+N)^{1+|s|}‖u(0)‖X^{1/2}. For |n| > N use q(u(t')) ≤ C(‖u(0)‖+M(t)) and (3.1): |δ_n(t)| ≤ CT|v_n|(1+‖u(0)‖+M)^{p−1}, while Σ_{|n|>N}λ_n|u_n(0)||v_n| ≤ C‖u(0)‖exp(−2s_0(log(e+N))^{2+2κ}) by (2.1), (2.2). So, with constants C_i depending only on T, ‖u(0)‖, s and the data, for every integer N ≥ 0

(3.2) M² ≤ C_1 + C_2(1+N)^{1+|s|}M + C_3(1+M)^{p−1}exp(−2s_0(log(e+N))^{2+2κ}).

Take the smallest N ≥ 0 with 2s_0(log(e+N))^{2+2κ} ≥ (p−1)log(1+M). Then the last term is ≤ C_3. If N ≥ 1, minimality gives (log(e+N−1))² ≤ C_4 log(1+M), C_4 = (p−1)/(2s_0), and since 1+N ≤ e+N−1, (1+N)^{1+|s|} ≤ exp((1+|s|)(C_4 log(1+M))^{1/2}) ≤ C_5(1+M)^{1/2}. Hence M² ≤ C_1+C_3+C_2C_5(1+M)^{3/2}, which bounds M by a constant depending only on T, ‖u(0)‖, s and the data. As ‖δ‖² ≤ CX (s ≤ 1), there is no blow-up. So S_t is a global flow and (t,u) ↦ S_tu is continuous on R×H^s.

**3.4 Truncated systems.** Let J_0 ⊂ J_1 ⊂ … be finite sets with union J, Π_ν the projection to the modes in J_ν, and S_t^{[ν]} the flow of u̇ = iAu + iΠ_ν𝒩(Π_νu). On C^{J_ν} this is the Hamiltonian system of Σ_{n∈J_ν}λ_n|u_n|² + W(Π_νu), which is bounded below and has bounded sublevel sets, so the flow is global; the other modes rotate, u̇_n = iλ_nu_n.

(3.3) If u^{(ν)} → u in H^s, then S_t^{[ν]}u^{(ν)} → S_tu in H^s, uniformly for |t| ≤ T.

Proof. Let b := 1+sup_{|t|≤T}‖S_tu‖ and let C_L be the Lipschitz constant of 𝒩 on the ball of radius 2b. As long as ‖S_t^{[ν]}u^{(ν)}‖ ≤ 2b, the difference D(t) of the two solutions satisfies ‖D(t)‖ ≤ ‖D(0)‖ + |∫₀ᵗ (C_L‖D‖+η_ν)dt'|, η_ν(t) := C_L‖(1−Π_ν)S_tu‖+‖(1−Π_ν)𝒩(S_tu)‖. The set {S_tu : |t| ≤ T} and its image under 𝒩 are compact, so sup_{|t|≤T}η_ν → 0. By Gronwall ‖D(t)‖ ≤ e^{C_LT}(‖D(0)‖+T sup η_ν) → 0; in particular the bound 2b is not reached for large ν. ∎

**3.5 Invariance.** Let μ_ν := Z_ν^{−1}exp(−W(Π_νu))g_λ. It is the product of Z_ν^{−1}exp(−Σ_{J_ν}λ_n|u_n|²−W)Π_{J_ν}(λ_n/π)d²u_n and of Gaussians in the other modes. The first factor is invariant under S_t^{[ν]} by Liouville and conservation of energy, the second one under rotations. For g_λ-a.e. u: q(u) < ∞, V∗Π_νu → V∗u uniformly, W(Π_νu) → W(u). As W ≥ inf H, dominated convergence gives ∫|e^{−W∘Π_ν}−e^{−W}|dg_λ → 0, Z_ν → Z ∈ (0,∞), so

(3.4) μ_ν → μ_λ in total variation.

For φ bounded and continuous on H^s, by (3.3), (3.4): ∫φ∘S_t dμ_λ = lim∫φ∘S_t^{[ν]}dμ_ν = lim∫φdμ_ν = ∫φdμ_λ. **This proves (o).** ∎

## 4. THEOREM K; (a), (b), (c) FOLLOW FROM IT

**4.1 Weights.** For a sequence M = (M_n) of positive numbers put

R_n(s) := (2M_n)^{1/2}e^{sρ_n}, ϱ_n := R_n(s_∞)² = 2M_n e^{(3/2)s_0ρ_n}, B := Σ_n 1/ϱ_n, β_n := (2M_n)^{−1/2}e^{−s_0ρ_n/2}.

M_n is the largest admitted value of the action I_n = |u_n|², R_n(s) the size of the complex domain in u_n, ϱ_n the unit of length for I_n. Hypotheses (S), with numbers h ∈ (0,1] and B_0 ≥ 1:

- (S1) |v_n|(2M_n)^{1/2} ≤ (h/S_0)e^{−2s_0ρ_n} for all n;
- (S2) B ≤ B_0h^{−2};
- (S3) Σ⟨n⟩^{2s}(M_n+β_n²) < ∞ and Σe^{−a_nM_n} < ∞.

By (S3) the event {|u_n|² ≤ M_n for all n} has probability Π(1−e^{−λ_nM_n}) > 0 under g_λ, for every λ ∈ Λ. Let g_λ^M be g_λ conditioned on this event, and let |u|² denote the sequence of all |u_n|², n ∈ J.

**THEOREM K.** For all α ∈ (0,1] and B_0 ≥ 1 there is h_0 ∈ (0,1], depending only on α, B_0 and the data, such that the following holds if 0 < h ≤ h_0 and (2.1), (S1)–(S3) are satisfied. There is a closed set 𝔼 (product topology) of pairs (λ,I), λ ∈ Λ, 0 ≤ I_n ≤ M_n, such that with G(λ) := {I : (λ,I) ∈ 𝔼}:

- (K1) ∫ℙ(dλ) g_λ^M{|u|² ∉ G(λ)} ≤ C_Kα, where C_K := 27C_A exp((π²/3)Σ_n⟨n⟩^{−d−1});
- (K2) if λ ∈ Λ and 𝒢 ⊂ G(λ) is closed (product topology) with I_n > 0 for all I ∈ 𝒢, n ∈ J, then there is a compact S_t-invariant set 𝒯 ⊂ H^s which is a disjoint union of infinite-dimensional Kronecker tori 𝒯_I, I ∈ 𝒢, and μ_λ(𝒯) ≥ Z^{−1}e^{−2C_Hh³} g_λ{|u|² ∈ 𝒢}.

The proof is in Sections 5–9.

**4.2 Proof of (b).** Let 0 < η < 1 (for η ≥ 1 there is nothing to prove). Choose A_η ≥ 1 with e^{−A_η}Σ_n(e+|n|)^{−2(d+1)} ≤ η/16 and put M_n := (2(d+1)l_n+A_η)/a_n. For every λ ∈ Λ, g_λ{|u_n|² > M_n for some n} ≤ Σe^{−λ_nM_n} ≤ Σe^{−a_nM_n} ≤ η/16. Hypotheses for the potential eps·V:

- (S1) holds with h := C_b·eps, C_b := C_VS_0 sup_n(2M_n)^{1/2}e^{−2s_0ρ_n} < ∞, if C_b·eps ≤ 1, because of (2.1).
- (S2) holds with B_0 := 1+C_AΣ⟨n⟩²e^{−(3/2)s_0ρ_n}, since 1/(2M_n) ≤ a_n ≤ C_A⟨n⟩² and h ≤ 1.
- (S3) holds since M_n ≤ C l_n⟨n⟩^{−2}, 2s−2 < −d and β_n² ≤ C⟨n⟩²e^{−s_0ρ_n}.

Let α := min(1, η²/(4C_K)) and let eps be so small that C_b·eps ≤ h_0(α,B_0). By (K1) and Chebyshev, g_λ^M{|u|² ∉ G(λ)} ≤ η/4 for all λ outside a set of ℙ-probability ≤ C_Kα·4/η ≤ η. Take such a λ. Put y_n := η⟨n⟩^{−d−3}/(16(C_A+1)Σ_j⟨j⟩^{−d−1}); then g_λ{|u_n|² < y_n for some n} ≤ Σλ_ny_n ≤ η/16. Let 𝒢 := {I ∈ G(λ) : I_n ≥ y_n for all n}. Then g_λ{|u|² ∈ 𝒢} ≥ 1−η/16−η/4−η/16 = 1−3η/8.

Z is close to 1: |e^{−y}−1| ≤ |y|e^{max(0,−y)}, W ≥ inf H and |W(u)| ≤ C_H Σ_{j=3}^p(eps·q(u))^j ≤ pC_H eps³(1+q(u))^p, so Z ≤ 1+C eps³ with C independent of λ, because the norm of q in L^p(g_λ) is ≤ Σ|v_n|λ_n^{−1/2}Γ(1+p/2)^{1/p} ≤ C (Minkowski, λ_n ≥ 1). By (K2), μ_λ(𝒯) ≥ (1+C eps³)^{−1}exp(−2C_HC_b³eps³)(1−3η/8) ≥ 1−η for all eps ≤ eps_0(η). ∎

**4.3 Proof of (a).** Now eps = 1 and nothing is small. Put M_n⁰ := (2(d+1)l_n+1)/a_n and C_a := C_VS_0(1+sup_n(2M_n⁰)^{1/2}). For h ∈ (0,1] let 𝓛_h := {n : C_ae^{−2s_0ρ_n} > h}; this is a finite set ("low modes"). Put

M_n := ½(h/(C_VS_0))² for n ∈ 𝓛_h, M_n := M_n⁰ for n ∉ 𝓛_h.

- (S1): for n ∈ 𝓛_h, |v_n|(2M_n)^{1/2} ≤ C_Ve^{−4s_0ρ_n}h/(C_VS_0) ≤ (h/S_0)e^{−2s_0ρ_n}. For n ∉ 𝓛_h, |v_n|(2M_n)^{1/2} ≤ S_0^{−1}(C_ae^{−2s_0ρ_n})e^{−2s_0ρ_n} ≤ (h/S_0)e^{−2s_0ρ_n}.
- (S2): 1/(2M_n) = (C_VS_0)²h^{−2} on 𝓛_h and 1/(2M_n) ≤ a_n ≤ C_A⟨n⟩² elsewhere. Hence B ≤ h^{−2}(C_V²S_0²+C_A)Σ⟨n⟩²e^{−(3/2)s_0ρ_n}. So (S2) holds with a B_0 that depends on the data only, **not on h and not on α**.
- (S3) holds because M_n = M_n⁰ for all but finitely many n.

Given α ∈ (0,1] take h := h_0(α,B_0). Where g_λ^M{|u|² ∈ G(λ)} = 0, the integrand in (K1) equals 1; so ℙ{λ : g_λ^M{|u|² ∈ G(λ)} > 0} ≥ 1−C_Kα. For λ in this set also g_λ{|u|² ∈ G(λ)} > 0, and 𝒢 := {I ∈ G(λ) : I_n ≥ y⟨n⟩^{−d−3} for all n} satisfies g_λ{|u|² ∈ 𝒢} > 0 if y > 0 is small, because g_λ{|u_n|² < y⟨n⟩^{−d−3} for some n} ≤ (C_A+1)yΣ⟨n⟩^{−d−1} → 0 as y → 0. By (K2) μ_λ(𝒯) > 0. Now let α = 1/i, i → ∞: the set of good λ has probability 1. ∎

**4.4 Proof of (c)** (for every 𝒯 as in (a) or (b)). Let x = U(θ) ∈ 𝒯, Ω the frequency of its torus, m_x the image under U of the Haar measure. For φ bounded and continuous on H^s

(4.1) (1/T)∫₀ᵀ φ(S_tx)dt = (1/T)∫₀ᵀ (φ∘U)(θ+tΩ)dt → ∫φ∘U dθ = m_x(φ) as T → ∞.

This is clear if φ∘U is replaced by a character e^{ik·θ}, since k·Ω ≠ 0 for k ≠ 0, and characters span a dense subspace of C(T^J) by Stone–Weierstrass. By (4.1) every invariant probability measure on the torus equals m_x; so the torus with its Haar measure is (uniquely) ergodic. Integrating (4.1) over the invariant measure μ_𝒯 := μ(·∩𝒯)/μ(𝒯) gives μ_𝒯 = ∫m_x μ_𝒯(dx). This is the ergodic decomposition of μ_𝒯.

(S_t,μ) is not ergodic: 𝒯 is invariant and μ(𝒯) > 0. The set H^s∖𝒯 is open and not empty (H^s is not compact), and g_λ, hence also μ (its density is positive), charges every non-empty open subset of H^s: finitely many coordinates have a positive density, and independently the tail is small with positive probability. So 0 < μ(𝒯) < 1. ∎

## 5. FUNCTION SPACES AND FOUR LEMMAS

M is a sequence of positive numbers with B < ∞; J' ⊂ J is finite. Note 1/ϱ_n ≤ B for each n.

**5.1 Spaces.** Let x = (λ,I) ∈ C^{J'}×C^{J'}, and |ξ| := max_n max(|ξ^λ_n|, |ξ^I_n|/ϱ_n) for ξ = (ξ^λ,ξ^I). For E ⊂ R^{J'}×Π_{n∈J'}[0,M_n] compact and 0 < r ≤ ½ let E^r := {x⁰+ξ : x⁰ ∈ E, |ξ| < r}, an open set. As 2M_n ≤ ϱ_n,

(5.1) |I_n| ≤ M_n+rϱ_n ≤ ϱ_n ≤ R_n(s)² on E^r, for s ≥ s_∞.

The complex phase space variables are (z,ζ) ∈ C^{J'}×C^{J'}; ζ stands for z̄. For k ∈ Z^{J'} put Z_k := Π_{k_n>0}z_n^{k_n}·Π_{k_n<0}ζ_n^{−k_n} and R(s)^{|k|} := Π_nR_n(s)^{|k_n|}. Then

(5.2) R(s')^{|k|} = e^{−(s−s')ρ(k)}R(s)^{|k|};

(5.3) Z_kZ_l = Z_{k+l}Π_n(z_nζ_n)^{j_n}, where j_n = min(|k_n|,|l_n|) if k_nl_n < 0, j_n = 0 otherwise; |k_n+l_n|+2j_n = |k_n|+|l_n|.

For s_∞ ≤ s ≤ s_0 let 𝒜(E,r,s) be the space of all F = Σ_kF_k, F_k = f_k(λ,zζ)Z_k(z,ζ), zζ := (z_nζ_n), with f_k analytic on E^r and

‖F‖[E,r,s] := Σ_k sup_{E^r}|f_k|·R(s)^{|k|} < ∞

(I write ‖F‖[r,s] if E is clear). The series converges with all derivatives locally uniformly on the open set (λ,zζ) ∈ E^r, |z_n| < R_n(s), |ζ_n| < R_n(s). By (5.1), (5.3):

(5.4) the norm ‖·‖[E,r,s] of a monomial in the variables z_n, ζ_n is at most the product of the numbers R_n(s), one factor R_n(s) for each factor z_n or ζ_n.

Real points: λ real, ζ = z̄. For real λ let 𝒟(E,r;λ) := {z ∈ C^{J'} : (λ,|z|²) ∈ E^r}, an open set. There |z_n| ≤ ϱ_n^{1/2} = R_n(s_∞) by (5.1), so by (5.2)

(5.5) Σ_k e^{(s−s_∞)ρ(k)}|F_k(z,z̄;λ)| ≤ ‖F‖[E,r,s] on 𝒟(E,r;λ); in particular |F(z)| ≤ ‖F‖[E,r,s], where F(z) := F(z,z̄;λ).

F is called real if it is real at all real points. F_0 = f_0(λ,I) is the part without angles.

(5.6) If J' ⊂ J'' (finite) and the projection of the compact set E'' ⊂ R^{J''}×Π_{J''}[0,M_n] lies in E, then 𝒜(E,r,s) ⊂ 𝒜(E'',r,s), and the norm does not increase.

**5.2 Bracket.** {Q,F} := iΣ_n(∂Q/∂z_n·∂F/∂ζ_n − ∂Q/∂ζ_n·∂F/∂z_n) is the derivative of Q along ż_n = i∂F/∂ζ_n, ζ̇_n = −i∂F/∂z_n; for real F and at real points this is the Hamiltonian system ż_n = i∂F/∂z̄_n, as in (2.3). ad_FQ := {Q,F}. One computes {z_nζ_n,F_k} = −ik_nF_k, so for a function N(λ,I)

(5.7) {N,F_k} = −i(k·∂N/∂I)F_k.

**LEMMA 1.** Let Q ∈ 𝒜(E,r_1,s_1), F ∈ 𝒜(E,r_2,s_2), 0 < r' < min(r_1,r_2), s_∞ ≤ s' < min(s_1,s_2). Then

‖{Q,F}‖[r',s'] ≤ B·( 1/(e(r_1−r')(s_2−s')) + 1/(e(s_1−s')(r_2−r')) + 1/(e²(s_1−s')(s_2−s')) )·‖Q‖[r_1,s_1]·‖F‖[r_2,s_2].

Proof. Let Q_l = q_lZ_l, F_k = f_kZ_k, a⁺ := max(a,0), a⁻ := max(−a,0). A direct computation (the terms with two differentiated coefficients cancel) gives

{Q_l,F_k} = iΣ_n( −k_n(∂q_l/∂I_n)f_k + l_nq_l(∂f_k/∂I_n) + q_lf_k(l_n⁺k_n⁻−l_n⁻k_n⁺)/I_n )Z_lZ_k.

The third term occurs only if k_nl_n < 0; then j_n ≥ 1 in (5.3) and I_n can be cancelled. By (5.3), (5.1) the norms of the three terms are at most R(s')^{|k|}R(s')^{|l|} times, respectively, |k_n| sup|∂q_l/∂I_n| sup|f_k|, |l_n| sup|q_l| sup|∂f_k/∂I_n|, |k_n||l_n| sup|q_l| sup|f_k|/R_n(s')² (suprema over E^{r'}). By Cauchy's inequality in the variable I_n, sup_{E^{r'}}|∂q_l/∂I_n| ≤ sup_{E^{r_1}}|q_l|/((r_1−r')ϱ_n), and the same for f_k. Now 1/R_n(s')² ≤ 1/ϱ_n ≤ B, Σ_n|k_n| ≤ ρ(k), Σ_n|k_n||l_n| ≤ ρ(k)ρ(l), and by (5.2), (2.0) ρ(k)R(s')^{|k|} ≤ R(s_2)^{|k|}/(e(s_2−s')), ρ(l)R(s')^{|l|} ≤ R(s_1)^{|l|}/(e(s_1−s')). Sum over k, l. ∎

**LEMMA 2 (Lie series).** Let 0 < r' < r ≤ ½, s_∞ ≤ s' < s ≤ s_0, r−r' ≤ s−s', r̄ := ½(r+r'), s̄ := ½(s+s'). Let F ∈ 𝒜(E,r,s) and Θ := 4eB‖F‖[r,s]/((r−r')(s−s')). For Q ∈ 𝒜(E,r̄,s̄) and j ≥ 1: (1/j!)‖ad_F^jQ‖[r',s'] ≤ Θ^j‖Q‖[r̄,s̄]. If Θ ≤ ½, then Q∘e^F := Σ_{j≥0}(1/j!)ad_F^jQ converges in 𝒜(E,r',s') and ‖Q∘e^F−Q‖[r',s'] ≤ 2Θ‖Q‖[r̄,s̄].

Proof. Fix j; let r_i := r̄−i(r−r')/(2j), s_i := s̄−i(s−s')/(2j), 0 ≤ i ≤ j; so r_j = r', s_j = s'. Apply Lemma 1 to ad_F^{i−1}Q on (r_{i−1},s_{i−1}) and F on (r,s), target (r_i,s_i). The differences are (r−r')/(2j), (s−s')/(2j) for the first function and at least ½(r−r'), ½(s−s') for F. So one bracket costs at most the factor

4jB‖F‖·( (2/e)/((r−r')(s−s')) + (1/e²)/(s−s')² ) ≤ 4jB‖F‖(2/e+1/e²)/((r−r')(s−s')) ≤ 4jB‖F‖/((r−r')(s−s')).

After j brackets: (1/j!)‖ad_F^jQ‖ ≤ (j^j/j!)(4B‖F‖/((r−r')(s−s')))^j‖Q‖ ≤ Θ^j‖Q‖, as j^j/j! ≤ e^j. ∎

**LEMMA 3 (flow).** In Lemma 2 let F be real, Θ ≤ ½, s' > s_∞, λ real. (i) For z ∈ 𝒟(E,r';λ) the solution of ż_n = i∂F/∂ζ_n (at ζ = z̄) exists for |t| ≤ 1 and stays in 𝒟(E,r'';λ), r'' := r'+(r−r')/8. The time-one map Φ_F : 𝒟(E,r';λ) → 𝒟(E,r'';λ) is injective, real analytic, symplectic and preserves Lebesgue measure of C^{J'}. (ii) Q∘Φ_F = Q∘e^F on 𝒟(E,r';λ) for Q ∈ 𝒜(E,r,s).

Proof. (i) As long as z(t) ∈ 𝒟(E,r;λ), by (5.5) and (2.0): |d|z_n|²/dt| = |Σ_kk_nF_k| ≤ Σρ(k)|F_k| ≤ ‖F‖/(e(s−s_∞)) ≤ ‖F‖/(e(s−s')) = Θ(r−r')/(4e²B) < ϱ_n(r−r')/8. So for |t| ≤ 1 the solution stays in 𝒟(E,r'';λ), whose closure is a compact subset of the open set 𝒟(E,r;λ), and it exists up to |t| = 1. With z_n = a+ib the vector field is ȧ = −½∂F/∂b, ḃ = ½∂F/∂a: real analytic, Hamiltonian, divergence free. (ii) (d/dt)^jQ(z(t)) = (ad_F^jQ)(z(t)). Lemma 2 with target (r'',s''), s'' := s'+(s−s')/8, gives (1/j!)‖ad_F^jQ‖[r'',s''] ≤ ((8/7)²Θ)^j‖Q‖ ≤ 0.66^j‖Q‖. So by (5.5) the Taylor remainder tends to 0. ∎

**LEMMA 4 (coordinate functions).** For F, r', s' as in Lemma 2 and n ∈ J': ‖{z_n,F}‖[r',s'] ≤ 2β_n‖F‖[r,s]/(r−r'). If Θ ≤ ½, also ‖z_n∘e^F−z_n‖[r',s'] ≤ 8β_n‖F‖[r,s]/(r−r').

Proof. {z_n,F} = i∂F/∂ζ_n = iΣ_k((∂f_k/∂I_n)z_nZ_k + k_n⁻f_kZ_k/ζ_n). So its norm is ≤ Σ_k( sup|f_k|R_n(s')/((r−r')ϱ_n) + |k_n|sup|f_k|/R_n(s') )R(s')^{|k|} ≤ ‖F‖( R_n(s')/((r−r')ϱ_n) + 1/(e(s−s')R_n(s')) ). Here R_n(s')/ϱ_n = (2M_n)^{−1/2}e^{(s'−(3/2)s_0)ρ_n} ≤ β_n because s' ≤ s_0, and 1/R_n(s') ≤ (2M_n)^{−1/2}e^{−(3/4)s_0ρ_n} ≤ β_n because s' ≥ s_∞. As r−r' ≤ s−s', the first claim follows. Second claim: z_n∘e^F−z_n = Σ_{j≥0}(1/(j+1)!)ad_F^j{z_n,F}; use the first claim on (r̄,s̄) (bound 4β_n‖F‖/(r−r')) and Lemma 2. ∎

## 6. SMALL DIVISORS AND ALL PARAMETERS

**6.1** Let α ∈ (0,1], b := d+1+m, and D_k := αΠ_{n∈supp k}k_n^{−2}⟨n⟩^{−b} for k ≠ 0.

**LEMMA 5.** If K ≥ e^{2d}, k ≠ 0 and ρ(k) ≤ K, then D_k ≥ α exp(−C_ΓK/(log K)^{1+2κ}), C_Γ := (b+2)(4d²+11·2^d).

Proof. log(α/D_k) = Σ_{n∈supp k}(2log|k_n|+b log⟨n⟩). Let X := (log K)/(2d) ≥ 1. If l_n ≥ X, then b log⟨n⟩ ≤ b l_n = bρ_nl_n^{−1−2κ} ≤ bρ_nX^{−1−2κ} and 2log|k_n| ≤ 2|k_n| ≤ 2|k_n|ρ_nX^{−2−2κ}; these n contribute at most (b+2)KX^{−1−2κ}. The number of n with l_n < X, i.e. |n| < e^X−e, is ≤ (2e^X)^d = 2^dK^{1/2}, and each contributes at most 2log K+bX ≤ (b+2)log K. So log(α/D_k) ≤ (b+2)( (2d)^{1+2κ}K(log K)^{−1−2κ} + 2^dK^{1/2}log K ). Finally (2d)^{1+2κ} ≤ 4d² and K^{1/2}log K ≤ K(log K)^{−1−2κ}·K^{−1/2}(log K)³ ≤ 11K(log K)^{−1−2κ}, because max y³e^{−y/2} = (6/e)³ < 11. ∎

**6.2 Parameters** (ν = 0,1,2,…).

- ε_0 := C_Hh³, L := log(1/ε_0), ε_ν := exp(−L(5/4)^ν), so ε_{ν+1} = ε_ν^{5/4}.
- S_κ := Σ_{j≥1}j^{−1−κ} ≥ 2.6 (as κ ≤ ½); τ_ν := τ_0(ν+1)^{−1−κ}, τ_0 := s_0/(4S_κ) ≤ 1/41; s_ν := s_0−Σ_{j<ν}τ_j. So Στ_j = s_0/4, s_∞ < s_ν ≤ s_0, s_ν−s_{ν+1} = τ_ν, s_ν−s_∞ ≥ τ_ν.
- K_ν := τ_ν^{−1}(¼L(5/4)^ν+log 4), so e^{−τ_νK_ν} = ε_{ν+1}/(4ε_ν). K_ν is increasing.
- J_ν := {n : ρ_n ≤ K_ν}: finite, increasing, union J. If ρ(k) ≤ K_ν, then supp k ⊂ J_ν.
- Δ_ν := (ν+1)^{−2}min{D_k : k ≠ 0, ρ(k) ≤ K_ν} (a finite set); Δ_ν ≤ α ≤ 1, non-increasing.
- r_ν := 2^{−ν}Δ_ν/(4K_ν), and r_{−1} := 1. So r_ν ≤ ½r_{ν−1} for ν ≥ 0, and r_ν ≤ 1/(4K_ν) ≤ τ_ν since K_ντ_ν ≥ log 4 > 1.
- Θ_ν := 8eBε_ν/(Δ_νr_ντ_ν).

**LEMMA 6.** For α ∈ (0,1], B_0 ≥ 1 there is h_0 ∈ (0,1], depending only on α, B_0 and the data, such that 0 < h ≤ h_0 and B ≤ B_0h^{−2} imply ε_0 < 1, pε_0 ≤ 1 and

- (6.1) Θ_ν ≤ ε_ν^{1/4}/16 for all ν;
- (6.2) Σ_ν8Bε_ν/r_ν² ≤ ½;
- (6.3) Σ_νΘ_ν ≤ ¼ and Σ_νε_ν ≤ 2ε_0.

Proof. L → ∞ as h → 0. Put Y := L(5/4)^ν.

Step 1. If L ≥ 16, then ¼Y+log 4 ≤ ½Y, hence Y ≤ Y/(4τ_0) ≤ K_ν ≤ (ν+1)^{1+κ}Y/(2τ_0). As log(5/4) > 1/5, log K_ν ≥ log Y ≥ (ν+log L)/5.

Step 2 (γ > 2 is used here). Let L ≥ e^{2d}. By Lemma 5 and Step 1, −log(Δ_ν(ν+1)²/α) ≤ C_ΓK_ν/(log K_ν)^{1+2κ} ≤ C_Γ·(ν+1)^{1+κ}Y/(2τ_0)·25/(ν+log L)^{1+2κ} ≤ ϑY with ϑ := (25C_Γ/(2τ_0))(log L)^{−κ}. So Δ_ν ≥ α(ν+1)^{−2}ε_ν^ϑ, and ϑ → 0 as L → ∞. (Summability of τ_ν needs an exponent 1+κ > 1; Lemma 5 gains the exponent 1+2κ, and κ > 0 is available because γ > 2.) Take L so large that ϑ ≤ 1/96.

Step 3. 16Θ_νε_ν^{−1/4} = 128eBε_ν^{3/4}/(Δ_νr_ντ_ν) = 512e·2^νBK_νε_ν^{3/4}/(Δ_ν²τ_ν). Insert K_ν/τ_ν ≤ (ν+1)^{2+2κ}Y/(2τ_0²), Δ_ν^{−2} ≤ α^{−2}(ν+1)⁴ε_ν^{−2ϑ}, and B ≤ B_0h^{−2} = B_0C_H^{2/3}ε_0^{−2/3} ≤ B_0C_H^{2/3}ε_ν^{−2/3}. The exponent of ε_ν is 3/4−2/3−2ϑ ≥ 1/16. So 16Θ_νε_ν^{−1/4} ≤ C_6α^{−2}2^ν(ν+1)⁷Y e^{−Y/16} with C_6 := 256eB_0C_H^{2/3}τ_0^{−2}. As 2^ν ≤ (5/4)^{4ν} ≤ Y⁴ and ν+1 ≤ 4(5/4)^ν ≤ 4Y, this is ≤ 4⁷C_6α^{−2}Y^{12}e^{−Y/16}, Y ≥ L, and tends to 0 as L → ∞, uniformly in ν. This gives (6.1) for large L.

Step 4. 8Bε_ν/r_ν² = Θ_νΔ_ντ_ν/(e r_ν) = (4/e)2^νK_ντ_νΘ_ν ≤ (2/e)2^νYΘ_ν ≤ Y⁵e^{−Y/4} by (6.1). Its sum over ν is ≤ sup_{y≥L}(y⁶e^{−y/4})·Σ_ν1/(L(5/4)^ν) → 0 as L → ∞. (6.3) follows from (6.1) and the definition of ε_ν for large L. ∎

Order of choice: α and B_0 first; then h_0(α,B_0); then h ≤ h_0; then everything in 6.2.

## 7. THE ITERATION

From now on α, B_0 are fixed, 0 < h ≤ h_0(α,B_0), and (2.1), (S1)–(S3) hold. x|J_ν is the projection of x = (λ,I) to the coordinates in J_ν; 𝒬_ν := Π_{n∈J_ν}[a_n,a_n+w_n]×Π_{n∈J_ν}[0,M_n]. Let

W_ν(z,ζ) := Σ_{a,b}h_{ab}Σ' Π_{i=1}^a v_{n(i)}z_{n(i)}·Π_{j=1}^b v_{m(j)}ζ_{m(j)}, where Σ' is over n(i), m(j) ∈ J_ν with Σn(i) = Σm(j);

at real points W_ν(z) = W(Π_νz). Let 𝓗_ν := Σ_{n∈J_ν}λ_nz_nζ_n+W_ν. By (S1), |v_n|R_n(s_0) ≤ (h/S_0)e^{−s_0ρ_n}, hence

(7.1) Σ_n|v_n|R_n(s_0) ≤ h, Σ_{ρ_n>K}|v_n|R_n(s_0) ≤ h e^{−s_0K/2}.

**PROPOSITION 7.** There are compact sets X_ν ⊃ E_ν and real functions P_ν ∈ 𝒜(X_ν,½r_{ν−1},s_ν), F_ν ∈ 𝒜(E_ν,r_ν,s_ν), ν ≥ 0, such that

- (7.2) X_0 = 𝒬_0, X_{ν+1} = {x ∈ 𝒬_{ν+1} : x|J_ν ∈ E_ν};
- (7.3) ‖P_ν‖[X_ν,½r_{ν−1},s_ν] ≤ ε_ν;
- (7.4) E_ν = {x ∈ X_ν : |k·ω_ν(x)| ≥ 2D_k(ν+1)^{−2} for all k ≠ 0 with ρ(k) ≤ K_ν}, where N_ν := Σ_{n∈J_ν}λ_nI_n+Σ_{μ<ν}P_{μ,0}(λ,I) and ω_ν := ∂N_ν/∂I;
- (7.5) |k·ω_ν| ≥ Δ_ν on E_ν^{r_ν} for all k ≠ 0 with ρ(k) ≤ K_ν;
- (7.6) ‖F_ν‖[E_ν,r_ν,s_ν] ≤ ε_ν/Δ_ν. Hence Lemmas 2–4 apply to F = F_ν, (r,s) = (r_ν,s_ν), (r',s') = (½r_ν,s_{ν+1}), with Θ ≤ Θ_ν ≤ 1/16. Let Φ_ν := Φ_{F_ν} be the time-one map;
- (7.7) 𝓗_ν∘Φ_0∘…∘Φ_{ν−1} = N_ν+P_ν on 𝒟(X_ν,½r_{ν−1};λ), for real λ.

(P_{μ,k} denotes the k-th term of P_μ. If some E_ν is empty, everything after it is empty and the claims are void.)

**7.1 Frequency shifts.** Suppose (7.3) holds for all μ < ν. Let f_{ν,m} := ω_{ν,m}−λ_m = Σ_{μ<ν}∂P_{μ,0}/∂I_m (only μ with m ∈ J_μ contribute). By Cauchy's inequality and r_{μ−1} ≥ 2r_μ,

(7.8) |∂P_{μ,0}/∂I_m| ≤ 4ε_μ/(r_{μ−1}ϱ_m) ≤ 2ε_μ/(r_μϱ_m) on X_μ^{¼r_{μ−1}}.

(7.9) If x⁰ ∈ X_μ, and |ξ| < ¼r_{μ−1} or x⁰+ξ ∈ X_μ, then |∂P_{μ,0}/∂I_m(x⁰+ξ)−∂P_{μ,0}/∂I_m(x⁰)| ≤ 32ε_μ|ξ|/(r_{μ−1}²ϱ_m) ≤ 8ε_μ|ξ|/(r_μ²ϱ_m).

(Let b_μ := 4ε_μ/(r_{μ−1}ϱ_m). If |ξ| < ¼r_{μ−1}, apply the Schwarz lemma to t ↦ ∂P_{μ,0}/∂I_m(x⁰+tξ) on |t| < r_{μ−1}/(4|ξ|), where it is bounded by b_μ: the difference is ≤ 2b_μ·4|ξ|/r_{μ−1}. If |ξ| ≥ ¼r_{μ−1} and both points are in X_μ, the difference is ≤ 2b_μ ≤ 2b_μ·4|ξ|/r_{μ−1}. No connectedness of X_μ is needed.)

Points of X_ν project into E_μ ⊂ X_μ for μ < ν, and r_ν ≤ ½r_{ν−1} ≤ ½r_μ ≤ ¼r_{μ−1}. Summing (7.9) over μ < ν and over m, with Σ_m1/ϱ_m ≤ B and (6.2):

(7.10) Σ_{m∈J_ν}|f_{ν,m}(x⁰+ξ)−f_{ν,m}(x⁰)| ≤ ½|ξ| if x⁰ ∈ X_ν and (|ξ| < r_ν or x⁰+ξ ∈ X_ν).

**7.2 (7.3) for all μ ≤ ν implies (7.5), (7.6).** N_ν is analytic on X_ν^{½r_{ν−1}}, so E_ν is compact. Let x = x⁰+ξ, x⁰ ∈ E_ν, |ξ| < r_ν, 0 < ρ(k) ≤ K_ν. By (7.10) |k·ω_ν(x)−k·ω_ν(x⁰)| ≤ Σ|k_m|(|ξ|+½|ξ|) ≤ (3/2)K_νr_ν ≤ (3/8)Δ_ν, and |k·ω_ν(x⁰)| ≥ 2D_k(ν+1)^{−2} ≥ 2Δ_ν. This is (7.5). Define

F_ν := Σ_{0<ρ(k)≤K_ν}P_{ν,k}/(i k·ω_ν).

It is real because P_ν and ω_ν are, and (7.6) is clear from (7.3), (7.5), E_ν^{r_ν} ⊂ X_ν^{½r_{ν−1}}; the number Θ of Lemma 2 is ≤ 4eB(ε_ν/Δ_ν)/(½r_ντ_ν) = Θ_ν, and ½r_ν ≤ τ_ν. With P̂_ν := Σ_{0<ρ(k)≤K_ν}P_{ν,k}, (5.7) gives {N_ν,F_ν} = −P̂_ν.

**7.3 Start.** P_0 := W_0, N_0 = Σ_{J_0}λ_nI_n. By (5.4), (7.1): ‖W_0‖[𝒬_0,½,s_0] ≤ Σ|h_{ab}|h^{a+b} ≤ C_Hh³ = ε_0, because a+b ≥ 3 and h ≤ 1.

**7.4 Step ν → ν+1.** Let λ be real and z ∈ 𝒟(X_{ν+1},½r_ν;λ). Then z|J_ν ∈ 𝒟(E_ν,½r_ν;λ), and Φ_ν maps this set into 𝒟(E_ν,(9/16)r_ν;λ) ⊂ 𝒟(X_ν,½r_{ν−1};λ), where (7.7) holds. By Lemma 3(ii), applied to N_ν and P_ν, and by {N_ν,F_ν} = −P̂_ν,

𝓗_ν∘Φ_0∘…∘Φ_ν = (N_ν+P_ν)∘e^{F_ν} = N_ν+P_{ν,0}+Y_ν,

Y_ν := (P_ν−P_{ν,0}−P̂_ν) + Σ_{j≥1}(1/j!)ad^jP_ν − Σ_{j≥1}(1/(j+1)!)ad^jP̂_ν, ad := ad_{F_ν}.

Moreover 𝓗_{ν+1} = 𝓗_ν+Σ_{n∈J_{ν+1}∖J_ν}λ_nI_n+(W_{ν+1}−W_ν), and Φ_0,…,Φ_ν do not move the modes outside J_ν. So (7.7) holds for ν+1 with

P_{ν+1} := Y_ν+T_ν, T_ν := (W_{ν+1}−W_ν)∘e^{F_0}∘…∘e^{F_ν} (= (W_{ν+1}−W_ν)∘Φ_0∘…∘Φ_ν at real points, by Lemma 3(ii)).

It remains to prove (7.3) for ν+1; norms are in 𝒜(X_{ν+1},½r_ν,s_{ν+1}).

- Tail: P_ν−P_{ν,0}−P̂_ν = Σ_{ρ(k)>K_ν}P_{ν,k} has norm ≤ e^{−τ_νK_ν}ε_ν = ¼ε_{ν+1} by (5.2).
- Lie terms: by Lemma 2 they are ≤ Σ_{j≥1}(1+½)Θ_ν^jε_ν ≤ 3Θ_νε_ν ≤ (3/16)ε_{ν+1} by (6.1).
- T_ν: every monomial of W_{ν+1}−W_ν contains an index n with ρ_n > K_ν. By (5.4), (7.1) ‖W_{ν+1}−W_ν‖[𝒬_{ν+1},½,s_0] ≤ Σ|h_{ab}|(a+b)h^{a+b−1}·h e^{−s_0K_ν/2} ≤ pε_0e^{−s_0K_ν/2}. Here s_0K_ν/2 = 2S_κ(ν+1)^{1+κ}(¼L(5/4)^ν+log 4) ≥ 5.2(¼L(5/4)^ν+log 4) ≥ L(5/4)^{ν+1}+5log 4. So the norm is ≤ ε_{ν+1}/1024 (recall pε_0 ≤ 1). Let Ê_μ := {x ∈ 𝒬_{ν+1} : x|J_μ ∈ E_μ}, μ ≤ ν; these sets decrease in μ, and Ê_ν = X_{ν+1}. By (5.6) F_μ ∈ 𝒜(Ê_μ,r_μ,s_μ) with norm ≤ ε_μ/Δ_μ. Lemma 2 (with J_{ν+1}, Ê_μ in place of J', E), used successively for μ = 0,…,ν, multiplies the norm by at most 1+2Θ_μ and leads from 𝒜(Ê_μ,r_μ,s_μ) to 𝒜(Ê_μ,½r_μ,s_{μ+1}) ⊂ 𝒜(Ê_{μ+1},r_{μ+1},s_{μ+1}) (the inclusion for μ < ν). By (6.3) ‖T_ν‖ ≤ e^{1/2}ε_{ν+1}/1024 ≤ ε_{ν+1}/512.

The sum is ≤ (1/4+3/16+1/512)ε_{ν+1} < ε_{ν+1}. P_{ν+1} is real. With 7.2 for ν+1 the induction is complete. ∎

## 8. THE BAD SET: DEFINITION OF 𝔼 AND PROOF OF (K1)

𝔼 := {(λ,I) : λ ∈ Λ, 0 ≤ I_n ≤ M_n for all n, (λ,I)|J_ν ∈ E_ν for all ν}. It is closed, since the E_ν are compact.

Let ℙ^M := ℙ(dλ)g_λ^M(du), I_n := |u_n|². Under ℙ^M the pairs (λ_n,I_n) are independent for different n, with density on [a_n,a_n+w_n]×[0,M_n]

(8.1) w_n^{−1}λ_ne^{−λ_nI_n}/(1−e^{−λ_nM_n}) ≤ 2w_n^{−1}·a_ne^{−a_nI_n}/(1−e^{−a_nM_n}) (since a_n ≤ λ_n ≤ 2a_n),

and the last factor is a probability density in I_n.

If (λ,I) ∉ 𝔼, let ν be minimal with (λ,I)|J_ν ∉ E_ν; then (λ,I)|J_ν ∈ X_ν∖E_ν, so it lies in one of the sets 𝔅_{ν,k} := {x ∈ X_ν : |k·ω_ν(x)| < 2D_k(ν+1)^{−2}}, 0 < ρ(k) ≤ K_ν. Fix ν, k and let n = n(k) be an index with |k_n| = max_j|k_j|. Let x, x̃ ∈ 𝔅_{ν,k} differ only in the coordinate λ_n. By (7.10) (x, x̃ ∈ X_ν, |ξ| = |λ_n−λ̃_n|)

4D_k(ν+1)^{−2} ≥ |k·ω_ν(x)−k·ω_ν(x̃)| ≥ |k_n||λ_n−λ̃_n|−Σ_m|k_m||f_{ν,m}(x)−f_{ν,m}(x̃)| ≥ |k_n||λ_n−λ̃_n|−|k_n|·½|λ_n−λ̃_n|.

So for fixed other coordinates the λ_n with x ∈ 𝔅_{ν,k} lie in an interval of length ≤ 8D_k(ν+1)^{−2}/|k_n|. Integrate first over λ_n with (8.1), then over I_n and all other variables:

ℙ^M(x|J_ν ∈ 𝔅_{ν,k}) ≤ 2w_n^{−1}·8D_k(ν+1)^{−2}/|k_n| ≤ 16C_A⟨n(k)⟩^mD_k(ν+1)^{−2}.

As ⟨n(k)⟩^m ≤ Π_{n∈supp k}⟨n⟩^m and b = d+1+m, summing over all k ≠ 0 and ν:

ℙ^M((λ,I) ∉ 𝔼) ≤ 16C_A(π²/6)αΣ_{k≠0}Π_{n∈supp k}k_n^{−2}⟨n⟩^{−d−1} ≤ 27C_Aα( Π_n(1+(π²/3)⟨n⟩^{−d−1})−1 ) ≤ C_Kα. **This is (K1).** ∎

## 9. THE LIMIT: PROOF OF (K2)

Fix λ ∈ Λ. Let 𝒟_ν := {z ∈ C^J : (λ,|z|²)|J_ν ∈ X_ν^{½r_{ν−1}}} and 𝒟_∞ := {z ∈ C^J : (λ,|z|²) ∈ 𝔼}. Φ_ν acts on z|J_ν and as identity on the other coordinates. It is defined on {z : (λ,|z|²)|J_ν ∈ E_ν^{½r_ν}} ⊃ 𝒟_{ν+1} and maps this set into {z : (λ,|z|²)|J_ν ∈ E_ν^{(9/16)r_ν}} ⊂ 𝒟_ν. Also 𝒟_∞ ⊂ 𝒟_{ν+1} ⊂ 𝒟_ν. For ν ≤ μ let Φ^{(ν,μ)} := Φ_ν∘…∘Φ_{μ−1} : 𝒟_μ → 𝒟_ν (identity if ν = μ). It is injective, each component is a continuous function of finitely many coordinates, and it is symplectic and preserves Lebesgue measure in the modes J_μ (the modes outside J_{μ−1} are fixed). A lower index ₙ denotes the n-th component.

**9.1 Convergence.** Let ψ_j := 16ε_j/(Δ_jr_j) = 2τ_jΘ_j/(eB), Ψ := Σψ_j < ∞, χ_ν := 2Σ_{j≥ν}(ψ_j+4ΨΘ_j) → 0. Then for all n:

(9.1) |Φ^{(ν,μ)}(z)ₙ−z_n| ≤ β_nχ_ν for z ∈ 𝒟_μ, ν ≤ μ;

(9.2) |Φ^{(ν,μ')}(z)ₙ−Φ^{(ν,μ)}(z)ₙ| ≤ β_nχ_μ for z ∈ 𝒟_{μ'}, ν ≤ μ ≤ μ'.

Proof. Fix n, ν and let y_μ := z_n∘e^{F_ν}∘…∘e^{F_{μ−1}}−z_n ∈ 𝒜(X_μ,½r_{μ−1},s_μ), y_ν := 0; at real points this is Φ^{(ν,μ)}(z)ₙ−z_n by Lemma 3(ii). As (z_n+y_μ)∘e^{F_μ} = z_n+y_{μ+1}, we have y_{μ+1}−y_μ = (z_n∘e^{F_μ}−z_n)+(y_μ∘e^{F_μ}−y_μ) (both 0 if n ∉ J_μ). By Lemma 4 and (7.6) the first bracket has norm ≤ 8β_n(ε_μ/Δ_μ)/(½r_μ) = β_nψ_μ, by Lemma 2 the second one ≤ 2Θ_μ‖y_μ‖. So ‖y_{μ+1}‖ ≤ (1+2Θ_μ)‖y_μ‖+β_nψ_μ, hence ‖y_μ‖ ≤ 2β_nΣ_{ν≤j<μ}ψ_j since Π(1+2Θ_j) ≤ e^{1/2} < 2, and ‖y_{μ+1}−y_μ‖ ≤ β_n(ψ_μ+4ΨΘ_μ). Now use (5.5). ∎

So Φ^{(ν,∞)}(z) := lim_μΦ^{(ν,μ)}(z) exists for z ∈ 𝒟_∞, uniformly in the sense of (9.2) with μ' = ∞; in particular |Φ^{(ν,∞)}(z)ₙ−z_n| ≤ β_nχ_ν. Put Φ := Φ^{(0,∞)}.

**9.2 Continuity.** On 𝒟_∞ we have |z_n|² ≤ M_n and Σ⟨n⟩^{2s}M_n < ∞. So on 𝒟_∞ the product topology and the topology of H^s coincide (dominated convergence), and every subset of 𝒟_∞ that is closed in the product topology is compact in H^s. Each component Φ(z)ₙ is continuous on 𝒟_∞ as a uniform limit of continuous functions, and |Φ(z)ₙ| ≤ M_n^{1/2}+β_nχ_0 with Σ⟨n⟩^{2s}(M_n+β_n²) < ∞. By dominated convergence Φ : 𝒟_∞ → H^s is continuous. By (9.2)

(9.3) sup_{z∈𝒟_∞}‖Φ^{(0,ν)}(z)−Φ(z)‖ ≤ χ_ν(Σ⟨n⟩^{2s}β_n²)^{1/2} → 0.

**9.3 Injectivity.** For z ∈ 𝒟_∞ and μ > ν the point z' = Φ^{(ν,μ)}(z) satisfies (λ,|z'|²)|J_ν ∈ E_ν^{(9/16)r_ν}, so the limit z' = Φ^{(ν,∞)}(z) satisfies (λ,|z'|²)|J_ν ∈ E_ν^{(5/8)r_ν}. Hence Φ^{(ν,∞)}(z) ∈ 𝒟_ν, where Φ^{(0,ν)} is continuous. Letting μ → ∞ in Φ^{(0,μ)} = Φ^{(0,ν)}∘Φ^{(ν,μ)} gives Φ = Φ^{(0,ν)}∘Φ^{(ν,∞)} on 𝒟_∞ for every ν. If Φ(z) = Φ(z'), then Φ^{(ν,∞)}(z) = Φ^{(ν,∞)}(z') for every ν because Φ^{(0,ν)} is injective, and ν → ∞ gives z = z' by χ_ν → 0. So Φ is injective on 𝒟_∞.

**9.4 Frequencies.** For x = (λ,I) ∈ 𝔼 let ω_{∞,n}(x) := λ_n+Σ_{μ:n∈J_μ}∂P_{μ,0}/∂I_n(x). By (7.8), |∂P_{μ,0}/∂I_n(x)| ≤ 2Bε_μ/r_μ = Θ_μΔ_μτ_μ/(4e) ≤ Θ_μ. So the series converges and

(9.4) |ω_{∞,n}(x)−ω_{ν,n}(x)| ≤ Σ_{μ≥ν}Θ_μ for n ∈ J_ν.

ω_∞(x) is rationally independent: let k ≠ 0. For all ν with ρ(k) ≤ K_ν, (7.4) and (9.4) give |k·ω_∞(x)| ≥ 2D_k(ν+1)^{−2}−|k|₁Σ_{μ≥ν}Θ_μ. By (6.1) the last sum decays superexponentially in ν, so the right side is > 0 for ν large.

**9.5 Conjugacy.** For z ∈ 𝒟_∞ let ω_∞ := ω_∞(λ,|z|²), and let e^{itω}z be the point with the components e^{itω_n}z_n, n ∈ J. Then

(9.5) S_tΦ(z) = Φ(e^{itω_∞}z) for all t ∈ R. (Note e^{itω_∞}z ∈ 𝒟_∞, as 𝒟_∞ depends on |z|² only.)

Proof. Let T > 0, |t| ≤ T, and ν so large that TΘ_ν ≤ 1. Let z^ν(t) solve ż_n = i∂(N_ν+P_ν)/∂z̄_n for n ∈ J_ν and ż_n = iλ_nz_n for n ∉ J_ν, z^ν(0) = z. As long as (λ,|z^ν|²)|J_ν ∈ E_ν^{½r_ν}, for n ∈ J_ν by (5.5), (2.0)

|d|z^ν_n|²/dt| = |Σ_kk_nP_{ν,k}| ≤ ε_ν/(e(s_ν−s_∞)) ≤ ε_ν/τ_ν = Θ_νΔ_νr_ν/(8eB) ≤ ϱ_nr_νΘ_ν/20.

So | |z^ν_n(t)|²−|z_n|² | ≤ ϱ_nr_ν/20 for |t| ≤ T, and z^ν(t) exists and stays in this set, hence in 𝒟_ν.

(i) Fix n; let ν be so large that n ∈ J_ν. Then ż^ν_n = iω_{ν,n}(λ,|z^ν(t)|²)z^ν_n+i∂P_ν/∂ζ_n. By (7.10) and (9.4) |ω_{ν,n}(λ,|z^ν(t)|²)−ω_{∞,n}| ≤ ½r_ν+Σ_{μ≥ν}Θ_μ. By Lemma 4 (first claim, from (r_ν,s_ν) to (½r_ν,s_{ν+1})) and (5.5), |∂P_ν/∂ζ_n| ≤ 4β_nε_ν/r_ν, and ε_ν/r_ν = Θ_νΔ_ντ_ν/(8eB) → 0. As |z^ν_n| ≤ ϱ_n^{1/2}, it follows that z^ν_n(t) → e^{itω_{∞,n}}z_n as ν → ∞, uniformly for |t| ≤ T.

(ii) Φ^{(0,ν)}(z^ν(t))ₙ → Φ(e^{itω_∞}z)ₙ for every n: let ν_1 ≤ ν. By (9.2) the left side differs from Φ^{(0,ν_1)}(z^ν(t))ₙ by at most β_nχ_{ν_1}, and the right side from Φ^{(0,ν_1)}(e^{itω_∞}z)ₙ also by at most β_nχ_{ν_1}. For fixed ν_1 the function Φ^{(0,ν_1)}(·)ₙ is continuous and depends on finitely many coordinates, so by (i) Φ^{(0,ν_1)}(z^ν(t))ₙ → Φ^{(0,ν_1)}(e^{itω_∞}z)ₙ as ν → ∞. Then let ν_1 → ∞.

(iii) By (7.7), and because Φ^{(0,ν)} is symplectic in the modes J_ν and the identity on the others, S_t^{[ν]}Φ^{(0,ν)}(z) = Φ^{(0,ν)}(z^ν(t)) for |t| ≤ T, with S_t^{[ν]} from 3.4 for the sets J_ν of 6.2. By (9.3) Φ^{(0,ν)}(z) → Φ(z) in H^s, so by (3.3) the left side tends to S_tΦ(z). With (ii), (9.5) follows. ∎

**9.6 The tori.** Let 𝒢 be as in (K2), 𝒦 := {z : |z|² ∈ 𝒢} ⊂ 𝒟_∞ (compact in H^s by 9.2) and 𝒯 := Φ(𝒦), which is compact. For I ∈ 𝒢 let U_I(θ) := Φ(z(θ)), where z(θ)ₙ := I_n^{1/2}e^{iθ_n}, θ ∈ T^J, and 𝒯_I := U_I(T^J). U_I is continuous from the product topology to H^s (9.2), injective because I_n > 0 for all n and Φ is injective, and S_tU_I(θ) = U_I(θ+tω_∞(λ,I)) by (9.5), with ω_∞(λ,I) rationally independent (9.4). So 𝒯_I is an infinite-dimensional Kronecker torus. 𝒯 is the union of the 𝒯_I, I ∈ 𝒢, disjoint because Φ is injective, and it is S_t-invariant.

**9.7 The Gibbs measure of 𝒯.** Let μ_ν be the measure of 3.5 with the sets J_ν of 6.2. It has the density Z_ν^{−1}exp(−𝓗_ν(u)) with respect to Π_{n∈J_ν}(λ_n/π)d²u_n ⊗ (g_λ in the other modes). Φ^{(0,ν)} is injective on 𝒟_ν ⊃ 𝒦 and preserves this reference measure. By (7.7), (7.3), (5.5), (6.3), on 𝒦: 𝓗_ν∘Φ^{(0,ν)} = Σ_{J_ν}λ_n|z_n|²+Σ_{μ<ν}P_{μ,0}+P_ν ≤ Σ_{J_ν}λ_n|z_n|²+2ε_0. Therefore

μ_ν(Φ^{(0,ν)}(𝒦)) = Z_ν^{−1}∫1_𝒦·exp(−Σ_{μ<ν}P_{μ,0}−P_ν)dg_λ ≥ Z_ν^{−1}e^{−2ε_0}g_λ(𝒦), where 1_𝒦 is the indicator function of 𝒦.

Let O ⊃ 𝒯 be open in H^s. By (9.3) and compactness Φ^{(0,ν)}(𝒦) ⊂ O for large ν. With (3.4): μ_λ(O) = lim μ_ν(O) ≥ Z^{−1}e^{−2ε_0}g_λ(𝒦). By outer regularity μ_λ(𝒯) ≥ Z^{−1}e^{−2ε_0}g_λ{|u|² ∈ 𝒢}, and ε_0 = C_Hh³. **This proves (K2), Theorem K, and with Section 4 parts (a), (b), (c).** ∎

## 10. HOSTILE REFEREE: WHAT I CHECKED

I reread the proof line by line after writing it and found no gap. Points attacked, and the result:

1. Circular constants. Order: η, then M_n, B_0, α, then h_0(α,B_0), then eps. In (a) the numbers M_n depend on h; this is harmless only because h_0 depends on (M_n) through B_0 alone and B_0 does not depend on h (4.3). In the first step ε_0 ~ h³ and B ~ h^{−2}, so Bε_0 ~ h; this is where a+b ≥ 3 is needed, and it is why I chose the slow rate ε_{ν+1} = ε_ν^{5/4} (exponent 3/4−2/3 > 0 in Step 3).
2. Number of modes. No constant in Lemmas 1–4 depends on the size of J'. The only sum over modes is B = Σ1/ϱ_n.
3. Measure of the bad set. (i) The resonance conditions are imposed again for all ρ(k) ≤ K_ν at every step, with factor (ν+1)^{−2}, so the sum over ν is finite. (ii) ω_{ν,m} depends on λ_n for m ≠ n; this is controlled by (7.10), which needs the sum over m, i.e. the decay of 1/ϱ_m. (iii) X_ν may be disconnected in λ_n; only a two-point inequality is used, and (7.9) covers distant points. (iv) The law of I_n depends on λ_n; only the one coordinate n(k) is integrated with the changed density, which costs a factor 2, not an infinite product.
4. From "most parameters" to "positive Gibbs measure". The action I is an independent variable on the same footing as λ: E_ν is a set of pairs (λ,I). Fubini for ℙ(dλ)g_λ^M(du) then gives, for most λ, most I. The data have |u_n|² of size (log)/λ_n, and exactly this is allowed by M_n. The weight e^{sρ_n} is only in the complex domain, never in the data.
5. Complex neighbourhoods. (7.5) is needed on the complex set E_ν^{r_ν} in both λ and I; it follows from (7.10) for |ξ| < r_ν and the definition of r_ν. λ is complex only inside norms and Lie series; flows are used for real λ only.
6. I_n = 0. There is no singularity since z_n is used, not (I_n,θ_n). Tori need I_n > 0 for all n; this is ensured by the cut-offs y_n.
7. Limit maps. Convergence is uniform with weight β_n, which decays faster than every power of n. It is not claimed that Φ is smooth, symplectic or measure preserving. Injectivity comes from Φ = Φ^{(0,ν)}∘Φ^{(ν,∞)}. The measure of Φ(𝒦) comes from finite steps, total variation convergence of μ_ν and outer regularity (the inequality goes in the right direction because 𝒯 is compact).
8. Frequencies. Nonresonance of ω_∞ does not follow from nonresonance of ω_ν by a plain limit, since the bounds contain (ν+1)^{−2}; it follows because Θ_ν decays superexponentially.
9. True flow. (9.5) is proved for S_t of the full equation, through the truncated flows and (3.3).
10. (o) for every u(0) ∈ H^s, not only almost every. The energy of the data is infinite; only differences of energies are used. The dangerous linear term is handled with a cut-off N that grows more slowly than any power of M; here only a decay of v_n with exponent > 1 of the logarithm is needed.
11. Degenerate cases: v_n = 0 for some or all n, H = 0, s < 0, d ≥ 2, all covered.
12. (c) holds for every 𝒯 with the stated properties, not only for the constructed one. Non-ergodicity needs only 0 < μ(𝒯) < 1.
13. Where the hypotheses are used. γ > 2: Lemma 6, Step 2 (for γ ≤ 2 this proof breaks down there; I claim nothing about that case). Lower bound of w_n, independence, uniform law: Section 8. H ≥ const: 3.3, 3.5, Z < ∞. a+b ≥ 3: 7.3 and item 1. v_n real: Hamiltonian structure.
14. What is not given: h_0 is not explicit in a useful way (log L must exceed a large constant to the power 1/κ), and in (a) the lower bound obtained for μ(𝒯) is positive but extremely small.

Machine checks (Python; they support the algebra, they are not part of the proof):

- The bracket identity in Lemma 1 and {I,F_k} = −ikF_k were verified symbolically for |k|,|l| ≤ 3 and cubic coefficients.
- Lemma 1 was tested on 300 random pairs of functions of two modes, Lemma 2 (j ≤ 5) and Lemma 4 on 12 random pairs: no violation, the left sides were at most 2% of the bounds. The flow and the Lie series agreed up to rounding error.
- One KAM step (7.4 with N linear, two modes, no cut-off in k): 𝓗∘Φ−(N+P_0+Y) was at most 1e−13 while Y was of size 4e−6 and scaled quadratically with the perturbation.
- Lemma 5 was compared with a numerical maximum of log(α/D_k) under ρ(k) ≤ K (fractional knapsack problem, m = 1, |k_n| ≤ 11) for d = 1, 2, κ = 0.05, 0.25, 0.5 and K up to 1e6: the maximum was at most 16% of the bound.
- The inequalities and identities of Lemma 6 (Steps 1, 3, 4) and the bound on s_0K_ν/2 in 7.4 were checked in logarithms for ν < 60 and several κ, s_0, L, with ϑ = 1/96 inserted. How large L must be for ϑ ≤ 1/96 follows from Step 2 only and was not tested.
- A truncated system (d = 1, 13 modes, H = |z|⁴/2, two random choices of (λ,u(0)) per case) was integrated up to t = 100; energy was conserved up to 1e−9. The largest value of λ_n·| |u_n(t)|²−|u_n(0)|² | was 0.43 for eps = 1, 7e−4 for eps = 0.3, 8e−6 for eps = 0.1, and 3e−4 for eps = 1 with only the modes |n| ≤ 2 multiplied by 0.1. This is an illustration of (b) and (a), not evidence for infinite time.

## 11. VERDICTS

- (o): RECONSTRUCTED
- (a): RECONSTRUCTED
- (b): RECONSTRUCTED
- (c): RECONSTRUCTED

Overall: the statement is TRUE as written; no change is needed.

Completed on Tue Dec 22 11:18:18 AM UTC 2026 (output of `date -u`).
