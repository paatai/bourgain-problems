*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-CONVERGENCE-IN-LAW-CONDITIONAL.md` (Sections 3, 4 and 5). The auditor found no gap and no error that makes a statement false. His findings (a few missing sentences in the proof of Lemma 3, one condition that was required for all times and is needed and controlled only at the time 0, and wording) are corrected in the published version. In Section 6 he derives the basic identity (3.3), (3.12) twice more in other ways. The programs are in `checks/convergence-in-law-2`. sha256 of the original report: 4d532f9b3b08dc08320f0167c0ccb00ec4458c960ac8285b43662860f9868ca0.*

# Second audit of [C] = `NOTE-CONVERGENCE-IN-LAW-CONDITIONAL.md` (P165): Sections 3, 4 and 5

31 December 2026. The auditor is an AI agent.

**Object.** [C]: 68185 bytes, sha256 `df7455f024108def8ff9d642d3507bcb857e73b8b0e436d46b70f9f10182a94c`; Sections 10 and 11 of the second text [N] = `NOTE-NON-DEGENERACY-ODD-POWERS.md` as a separate file: `e74f60e5...`; `RESULT.md`: `5351c048...`.

**What was done.** I read the whole text. I re-derived Sections 3, 4 and 5 line by line, in several passes. I also checked the identities by computer on the real truncated equation (p = 3, 5, 7) and on small models. I read no other report. The notation is that of [C].

---

## 1. Result

**Sections 3, 4 and 5 as a whole: VALID WITH MINOR FIXES.** I found no gap, and no error that makes a statement false. Two short changes of the text are needed (F1, F2). The other findings are wording.

| Item | Verdict | Finding |
|---|---|---|
| Section 3, set-up: Lebesgue measure, graph of the constraints, (3.1), (3.4), (3.5) | VALID | |
| Lemma 3, with (3.2), (3.3) | VALID WITH MINOR FIXES | F1 |
| Lemma 4, (3.6) to (3.9) | VALID | |
| (3.10), (3.11), (3.12) | VALID | F3 (wording) |
| Lemma 6 (a), (b) | VALID | F5 (wording) |
| (4.1) to (4.6) | VALID | |
| Lemma 7, (4.7) | VALID | F4 (wording) |
| Proposition 5 (4.4, 4.5, 4.6; (4.8), (4.9), (4.10)) | VALID | |
| Proposition 8 ((5.1), (5.2), (5.3)) | VALID WITH MINOR FIXES | F2, F6 |
| **Sections 3 to 5 as a whole** | **VALID WITH MINOR FIXES** | |

**What this rests on.** My part uses Lemma 1, (1.2) to (1.4), (1.13) to (1.16) and Lemma 2. I re-derived these once, and Section 6 as well, and have no objection except F7; their verdict belongs to the first audit. (N\*) is a hypothesis, and nothing here says that it is true.

---

## 2. Findings

**F1. Lemma 3, Lipschitz χ (the bracket in the proof). Minor: some sentences are missing.**
(3.2) is assumed only on supp χ. The mollified function has a larger support. Its extension "so that it does not depend on y − C" also has unbounded support in y_1, ..., y_{J−1}, where ϰ need not exist. The lemma is true as stated. In the application ϰ is smooth and (3.2) holds in a neighbourhood of supp χ, so there only the factor ζ below is missing. Corrected text:

> For Lipschitz χ: the functions z_j = y_j − C_j^θ(y,h) together with (θ, y_0, h) are smooth coordinates, and where (3.2) holds the field (1,0,ϰ) does not change z. For δ > 0 let χ_δ = sgn(χ) max(|χ| − δ, 0); a neighbourhood of supp χ_δ lies in supp χ. Let χ\*\_δ(θ,y_0,h) be the restriction of χ_δ to {z = 0} (extended by reflection in θ across θ_1 and θ_2), let χ\*\_{δ,ι} be its mollification at the scale ι, let ζ ∈ C_c^∞ be 1 near 0, and put χ_{δ,ι} = ζ(|z|/r) χ\*\_{δ,ι}(θ,y_0,h). For r and ι small (depending on δ) the support of χ_{δ,ι} lies in supp χ, and the smooth case applies. On {z = 0} the derivative (∂\_θ + ϰ·∇\_h)χ_{δ,ι} = (∂\_θ + ϰ·∇\_h)χ\*\_{δ,ι} is bounded uniformly in ι and converges for almost all (θ,y_0,h) by Rademacher's theorem. Let ι → 0, then δ → 0; in the last step (∂\_θ + ϰ·∇\_h)χ_δ = 1_{|χ|>δ}(∂\_θ + ϰ·∇\_h)χ almost everywhere.

A shorter repair is to replace the proof by the derivation in 6.2, which treats Lipschitz χ directly and needs no mollification.

**F2. (H1) in Section 4 against the cut-off 𝔮 in Section 5(a). Minor: a mismatch, repaired by one line.**
(H1) asks for (T4) at all t ∈ [0,T]. The number 𝔮 contains the quantity of (T4) only at t = 0^+. So the sentence "On the constraint set and on supp χ the conditions (H1), (H2) hold" is not proved as it stands. The proof of Proposition 5 uses (T4) only for u(0) (first bullet of 4.4), so the repair is complete. Corrected text:

> (H1) u(t) satisfies (T1), (T2) (for λ ≤ Θ/8) and (T3) with 2θ^κ in place of θ^κ for all t ∈ [0,T]; u(0) satisfies (T4) with 2θ^κ in place of θ^κ; and ‖ξ_j‖ ≤ 6Θ^κ(LN)^{1/2} for all j.

**F3. The sentence after (3.10). Wording.**
"So (N\*)\_{θ,L,σ} is the statement 𝒢 := ℒℒ\* ≥ θ^{−2σ} for the solution u" is right only for θ = Θ, because in Section 3 the parameters N, K, J, ε inside 𝒢 are those of Θ. It is used only for θ = Θ. Corrected text: "For θ = Θ, (N\*)\_{Θ,L,σ} is the statement 𝒢 ≥ Θ^{−2σ} for the solution u."

**F4. Proof of Lemma 7, bound of ω^0. Wording.**
In the display for ⟨q^{hi}, b⟩ the function b must be read as b̃ = (1 − P_{≤θ/100})b, because q^{hi} = (1 − P_{≤θ/100})q_θ(u). b̃ solves the same free equation, has frequencies ≥ θ/100, and ‖b̃‖ ≤ C. Nothing else changes.

**F5. Proof of Lemma 6 (a). Wording.**
"let both be positive (the other case is symmetric)": the bounded field, too, has to be split into positive and negative frequencies. This is harmless. All frequencies lie in [θ/(100p), 2θ], so a smooth multiplier does it with a bounded norm on L^∞. For negative frequencies 𝖬 has to be replaced by −𝖬.

**F6. Section 5(b). Wording.**
The numbers in 𝔮 are suprema of norms. They are Lipschitz along the vector field, not differentiable; the bounds hold almost everywhere, which is all that (3.3) needs. Also, the bound has 1_{𝔮≥1}, but the probability estimated is P(𝔮 > 1). Either note that the derivative of φ_1(𝔮) vanishes almost everywhere on {𝔮 = 1}, or use P_θ(𝔮 ≥ 1) ≤ C_BΘ^{−B}, which the proof of Lemma 1 also gives (it has ½θ^κ on the grid).

**F7. Outside my part: (1.14). Wording.**
It is stated for 1 ≤ M ≤ θ^{1/2}, but the fourth bound of (1.13) uses it with M = λ/(8p), up to about θ. The proof of (1.14) works for all M ≥ 1.

---

## 3. Section 3, line by line

**Set-up.**
* (u(0),ξ) → (y_0,h) is the shear Pu(0) → Pu(0) + εξ_0 with (h_⊥,ξ) fixed. Its determinant is 1.
* On (t_i,t_{i+1}) u is determined by y_i − εξ_i and (1−P)u(t_i). So C_j depends only on y_0, ..., y_{j−1} and h. For fixed (y_0,h) the map (y_1..y_J) → (y_j − C_j)_j is triangular with ones on the diagonal, so its Jacobian is one. The constraint set is a graph y = Y_θ(y_0,h), and (3.1) follows.
* On the graph y_1 = Pu(t_1^−) + εξ_1, so Pu(t_1^+) = Pu(t_1^−), and so on. So u has no jumps, and (y,h) has its law under P_θ. All maps are C^∞ in (θ,y,h): finite systems, global flow, coefficients smooth in θ.
* (3.4): dim ran P_c ≤ C LK and dim (ran P)^{J+1} ≤ C LNJ ≤ C LΘ^{5ν} = C LΘ^{σ/4}. So C LΘ^σ would do, and (3.4) holds with room. It is used only through (Hilbert-Schmidt norm) ≤ dim^{1/2} · (operator norm).

**Lemma 3.**
* Smooth χ: ∂_θη_ϵ(y−C) = −∇η_ϵ·∂_θC and D_h[ϰ]η_ϵ(y−C) = −∇η_ϵ·D_hC[ϰ]. By (3.2) the two add up to 0. What is left is ∂_θ(ρ̃χ) + div_h(ρ̃χϰ); dividing by ρ̃ gives (3.3). Correct.
* *What is held fixed in div_h*: all of y = (y_0, ..., y_J), and the hidden coordinates outside ℋ (modes K < |n| ≤ 2Θ). The divergence is the trace over ℋ.
* The remark "It is important that div_h is taken at fixed y" is right as advice for the estimates. The number is the same if the divergence is taken in the graph coordinates (y_0,h); see 6.2.
* Measurable g: the bracket in (3.3) is bounded and vanishes off supp χ, so approximation in L¹ of the stated measure is enough. Correct.
* Lipschitz χ: see F1.

**Lemma 4.**
* δ_au at fixed y has the data (1−P)v(0) = a_⊥ and Pv(t_j^+) = −εα_j. Correct. (3.5) is correct, since (S_θ) is iu_t = ∇H_θ(u).
* d/dt⟨iv,Z⟩ = ⟨g,Z⟩, because D² + A_u is symmetric for ⟨·,·⟩ (V_θ is real, and Re∫U ā b̄ is symmetric in a, b).
* Jumps: ⟨iPv(t_j^−), iY_j⟩ = ⟨Pv(t_j^−), Y_j⟩, and Z(T^+) = 0. This gives (3.9). For j ≤ J−1 the term −ε⟨iα_j,PZ(t_j^+)⟩ joins ε⟨α_j,Y_j⟩ = ε⟨iα_j,PZ(t_j^−)⟩ and gives the jump in (3.6). For j = J the same holds with Z(T^+) = 0. All signs and factors i are right.
* (3.7): ω(0^+) = 0 and Pω(t_j^+) = 0, so only the source term is left. Correct.
* (3.8): h enters the data linearly and θ does not enter them. So the second derivatives have zero data and zero Pv(t_j^+), and the sources are the stated ones. Correct.

**(3.10) to (3.12).**
* ℒ\*Y has the components −iP_cZ_Y(0), iεPZ_Y(0) and −iεP(Z_Y(t_j^−) − Z_Y(t_j^+)), j = 1..J. This gives (3.10). The left side of (N\*) is Σ‖iY_j‖² = ‖Y‖².
* (3.11): ℒϰ = −𝒢𝒢^{−1}∂_θC = −∂_θC, which is (3.2).
* (3.12): D_q⟨q,ϰ⟩ = −⟨(D_qℒ)q,Y\*⟩ + ⟨ℳq,(D_q𝒢)Y\*⟩ − ⟨ℳq,D_q∂_θC⟩. By ℒ\*Y\* = −ϰ and ℒ\*ℳq = 𝒫q the middle term is −⟨(D_qℒ)ϰ,ℳq⟩ + ⟨(D_qℒ)𝒫q,Y\*⟩. This is (3.12), term by term. The basis (q) is fixed; the vectors (1−𝒫)q, ϰ, ℳq and Y\* are frozen at the point where the second derivatives are taken.
* *Role of the projection*: the part 𝒫q of the first term is cancelled by the derivative of 𝒢^{−1}. What remains is the trace over ker ℒ, that is, over the directions along the fibre {h : C(y,h) = y} (see 6.1). The estimate uses only ‖1−𝒫‖ ≤ 1.
* A numerical check is in Section 8, item 1.

---

## 4. Section 4, line by line

**Lemma 6.** For G = e^{iηx}, a = e^{ikx}, b = e^{ik'x}, η = k' − k and k, k' > 0 the multiplier of 𝖬 is 1/(iη(k+k')), and −i(k² − k'²)/(iη(k+k')) = 1. With a_t = ia_xx − iα and b̄_t = −ib̄_xx + iβ̄ the displayed identity follows. I also checked (a) for both signs of the frequencies, and (b), symbolically.
* Norms: ∂_x^{−1} on frequencies ≥ θ^{−1/3} costs Cθ^{1/3}, in L² and in L^∞. The integral over ς gives C/θ. Together Cθ^{−2/3}. In (b) k² + k'² ≥ cθ², so no lower bound on the frequencies of G is needed and the gain is θ^{−2}.
* Exactly one bounded field, Cauchy-Schwarz in (q,x) for the other two. I checked every application. The bounded field is 𝖶_c or 𝖶' in (I) with a_hi and in Lemma 7 (there E = ℝ and ‖w'‖ ≤ CL^{1/2}‖w'‖_∞), w_h in (4.8), and w' in (II).
* Frequency conditions: w_h lives on ≥ θ/(32p), w' and b' on ≥ θ/2, a_hi and b_hi on ≥ θ/(100p), b̃ in Lemma 7 on ≥ θ/100, and G on ≤ 4pM < θ^{1/2}. All are satisfied.
* Jumps: only modes ≤ N < M jump. So a_mi, a_hi, a', b' and w are continuous, and Lemma 6 can be used on [0,T]. a_lo and b_lo jump at t_j; there Lemma 6 is used on the J intervals, and the J boundary terms are counted.

**(4.1).** 𝖶_r = (1 − P_{≤θ^{−1/3}})(V_θ(w) − 𝖶) + P_{≤θ^{−1/3}}(V_θ(w) − V_0). So (1.14) and (T3) give θ^{−1/8} + L^{−1/2}. Correct.

**(4.2) to (4.6).**
* Lemma 2 (b), (d) apply with s ≤ ½ − κ: ‖a_⊥‖_{H^s} ≤ CK^s‖a_⊥‖, and the prescribed observed modes are −εα_j and iY_j. The modes > θ of δ_au and Z_Y vanish.
* (4.3): for fixed (t,x) the map q → Π_θδ_{𝖡q}u(t,x) has values in ℂ = ℝ². So its Hilbert-Schmidt norm is at most √2 times its operator norm, and dim ℋ does not enter. This saves a factor L^{1/2} in 4.4 and in (III).
* (4.4), (4.5): a product has a high frequency only if one factor has one. This gives L^{1/2}θ^{−1/2} for the source of a_hi and L^{1/2}θ^{−3/2} for that of a'. The bound ‖∂_ta_lo‖_♯ ≲ L^{1/2}M² is generous. (4.6) is correct.

**Lemma 7.**
* ω^0 solves iω^0_t + ω^0_xx = q^{hi} with zero data; the duality is correct, with b(t') = ie^{i(t'−t)∂_x²}ψ.
* Π'_θw = Π'_θw_h, and (1.15) with R = f_θ gives the second bracket. The terms with 𝖶_r give (θ^{−1/8} + L^{−1/2})L^{1/2}θ^{−3/2}. Lemma 6 gives the factor θ^{−2/3+3/8} = θ^{−7/24} for the others. The sum is Θ^{1/2}L^{−1/2}Δ.
* ω^1: Pω^0 = 0 since N < θ/100, so Pω^1(t_j^+) = 0, and Lemma 2 (c) applies with g = A_uω^0 + q^{lo}. Multiplication by V_θ, U_θ on H^{−s} is dual to multiplication on H^s, which is bounded by (2.1). ‖ω^0‖_{H^{−s}} ≤ Cθ^{−s}‖ω^0‖ ≲ L^{−1/2}Δ.
* q^{lo}: only λ ≤ θ/25 ≤ 2Θ/25 < Θ/8 occurs, so (T2) is available for all θ in the block. The sum over λ gives L^{1/2}θ^{−5/2} ≤ L^{−1/2}Δ up to constants.
* The consequences for Pω, ∂_θC and ϰ are correct.

**4.4.** At fixed (y,h) the point u(0) is fixed, so ∂_θlog ρ̃ = −(𝒬_θ(u(0)) − 𝔼𝒬_θ). The ℋ-component of ∇_hlog ρ̃ is as stated. Its norm is ≲ L^{1/2}, because ‖P_{|D|≤K}(1+D²)u(0)‖ ≲ K^{3/2}L^{1/2}. In the two sums with second derivatives two factors are bounded by sup_x(Σ_q|·|²)^{1/2} and the third by L^{1/2} times its L² norm. Correct.

**4.5 (I).** For a_lo + a_mi (frequencies ≤ θ/(50p)) against b' (≥ θ/2) the constant V_0 drops out, and only P_hi of the coefficients is seen. In (4.8) P_hi can be omitted, because b' and a_lo select frequencies ≥ θ/4 of the bracket.

*Rank argument (4.9)*: q → P_{≤θ^{−1/3}}G_q maps ℋ into the functions with frequencies ≤ 2θ^{−1/3}, a space of real dimension ≤ C(Lθ^{−1/3} + 1), and its operator norm is ≲ ‖R(w_{≤M})‖_∞ ≲ 1. So its Hilbert-Schmidt norm is ≲ (Lθ^{−1/3} + 1)^{1/2}. Correct.

**4.5 (II).** Low times low: the frequencies of a_λ^•b_{λ'}^• are ≤ 2Θ/75, so (T2) applies, and λ_\*^{1/2}λ^{−1/2}λ'^{−1/2} ≤ 1. One high factor: as in (I), with w' as the bounded function. "a high, b low" is the same case, since b_lo has the same bounds and jumps only at t_j. Correct.

**4.5 (III).** 𝖳_θ(u)[a,ω,b] = Re∫D²f_θ(w)[Πa,Πb] conj(Πω) dx, so all coefficients are in ℛ_θ. (4.10) holds. The pairing of ω^1 (in H^{−1/2+κ}) with k gives Δ for each λ. ω^0 has only frequencies ≥ θ/100, so it meets the part of k of size L^{1/2}θ^{−1/2}. Correct.

**4.6.** ⟨ℒ_1a,Y⟩ = D_a∂_θΨ_Y + D_aD_ϰΨ_Y with a, Y, ϰ frozen. All terms of D²𝒬_θ are ≲ θ^{−2}, and the terms with ω and δ_ϰu are ≲ L^{−1/2}Δ. Correct.

**The cost, term by term** (per unit of θ; factors Θ^{C_pσ} are omitted; Δ = LΘ^{−2−1/8} + L^{1/2}Θ^{−2}):

| Term | Bound | From |
|---|---|---|
| ∂_θlog ρ̃ | L^{1/2}Θ^{−5/2} | (T4) at t = 0 |
| ϰ·∇_hlog ρ̃ | L^{1/2}‖ϰ‖ ≤ Δ | Lemma 7 |
| Σ_q D_qD_{(1−𝒫)q}Ψ_{Y\*} and Σ_q D_qD_ϰΨ_{ℳq} | L^{1/2}(‖∂_θC‖ + ‖ϰ‖) ≤ Δ | (4.3), Lemma 7 |
| (I) a_hi with 𝖶_r, and with the error of U_θ | (Θ^{−1/8} + L^{−1/2})LΘ^{−2} = Δ | (T3), (1.14) |
| (I) a_hi with 𝖶_c, 𝖶' | LΘ^{−2−7/24} | Lemma 6 |
| (I) a_mi; a_lo with the error of (1.15) | LΘ^{−2−1/8} | (4.4), (1.15) |
| (I), (II) a_lo with one high factor, frequencies of G ≲ θ^{−1/3} | LΘ^{−2−1/6} + L^{1/2}Θ^{−2} | rank, (4.9) |
| (I), (II) the same, frequencies of G ≥ θ^{−1/3} | Θ^{−2/3}(J + Θ^{1/2})LΘ^{−2} = LΘ^{−2−1/6} | Lemma 6 on J intervals |
| (II) low times low | LΘ^{−5/2} | (T2) |
| (II) the e_θ-part with a high factor | LΘ^{−5/2} | \|e_θ\| ≤ Cθ^{−2} |
| (II) a_mi, a_hi with b_hi; R(w) → R(w_{≤M}) | LΘ^{−2−1/8} | (4.4), (1.14) |
| (III) | Δ log Θ | Lemma 7, (4.10) |

So the claim that the cost is at most Θ^{C_pσ}(LΘ^{−2−1/8} + L^{1/2}Θ^{−2}) on the whole circle is correct.

**Uses of ≲.** The losses are K^s ≤ Θ^{σ/2}, the factor N of Lemma 2, J ≤ CΘ^{4ν}, ‖𝒢^{−1}‖ ≤ 4Θ^{2σ}, dim^{1/2} ≤ CΘ^σL^{1/2}, θ^{C_pκ}, and logarithms. They are used a bounded number of times, so C_p depends only on p.

**Are the finer arguments needed?** Yes. The crude bound "dimension times the operator norm from 4.6" gives LΘ^{−2} for the 𝒬_θ-part (block total Θ^{1/64}, not small) and L^{1/2}Δ for the parts with ω and ϰ (block total about Θ^{0.4}). L cannot be taken smaller than Θ, because of the speed of propagation. So Lemma 6, the rank argument and (4.3) all do real work.

---

## 5. Section 5, line by line

**(a) Cut-offs.**
* u^θ\[y,h](t^±) is C^∞ in (θ,y,h), with bounds uniform in t on bounded sets, and the multipliers in (T2), (T3) are smooth in θ on finitely many modes. So 𝔮, a supremum of functions with a common Lipschitz bound, is locally Lipschitz. λ_min is Lipschitz in 𝒢 with constant 1 (Weyl's inequality), and 𝒢 is smooth. So χ is Lipschitz, with bounded support in (y_0..y_{J−1},h). It does not depend on y_J.
* On supp χ λ_min(𝒢) ≥ ¼Θ^{−2σ} > 0. So 𝒢 is invertible in a neighbourhood, and there ϰ from (3.11) is smooth and satisfies (3.2). Lemma 3 applies.
* λ ≤ 4Θ is enough in (T1), because u has only frequencies ≤ 2Θ. From 𝔮 ≤ 2 we get ‖ξ_j‖ ≤ (2πL)^{1/2}·2N^{1/2}Θ^κ ≤ 6Θ^κ(LN)^{1/2}. For (T4) at t > 0 see F2.

**(b)** Along ∂_θ + ϰ·∇_h the change of u at fixed y is ω + δ_ϰu. ϰ and ω are polynomially bounded on supp χ. |(∂_θ + ϰ·∇_h)λ_min(𝒢)| ≤ ‖(∂_θ + D_ϰ)𝒢‖ ≲ Δ almost everywhere, as L ≥ 1. P_θ(𝔮 > 1) ≤ C_BΘ^{−B} follows from Lemma 1 (its condition 1 ≤ L ≤ θ² holds) and Gaussian tails. B is chosen after the polynomial exponent. Correct up to F6.

**(c)** Θ·Θ^{C_pσ}Δ ≤ Θ^{1/32}(Θ^{−7/64} + Θ^{−1/2+1/128}) = Θ^{−5/64} + Θ^{−1/2+5/128}. This is ≤ ¼Θ^{−1/16} for large Θ, also with a constant in front. So (5.1) is correct.

*Why (N\*) is needed only at the left end*: (5.1) with g = 1 says that the mass of χ is almost constant in the block. χ_2 decreases to 0 between λ_min = ½Θ^{−2σ} and ¼Θ^{−2σ}, but its derivative along the flow is ≲ Δ. So only a small part of the mass can run into the bad set of 𝒢 while θ moves from Θ to 2Θ: 𝔼_{2Θ}[1−χ] ≤ 𝔼_Θ[1−χ] + ¼Θ^{−1/16}. Proposition 5 is used only where χ > 0. The argument is correct.

(5.2): the sum is 2𝔼_Θ[1−χ] + ½Θ^{−1/16} ≤ 2P_Θ((N\*) fails) + Θ^{−1/16}. Correct. It is a bound in total variation for the law of y.

**(d)** (1−P)u: the sharp projection costs C log(2+LN) only at λ ≈ N, so ‖(1−P)u‖_∞ ≤ CN^{−1/2}Θ^{3κ}. Pu between two observation times: τN^{3/2} ≤ N^{−5/2}, up to Θ^{C_pκ}. Noise: ε‖ξ_j‖_∞ ≤ N^{−1/2}Θ^κ. All are ≪ Θ^{−ν/4}, so (5.3) is correct, for θ = Θ and for θ = 2Θ, with the same N, J, ε. ŷ is a continuous function of y = (y_0..y_J) alone, so G(ŷ) is a measurable function of y only and an admissible g. The final bound 2Θ^{−ν/4} + C_BΘ^{−B} + 2P((N\*) fails) + Θ^{−1/16} ≤ 2P((N\*) fails) + Θ^{−ν/5} is correct, because ν/5 < 1/16.

---

## 6. Second derivations of the critical steps

I consider (3.3) with (3.12) the most critical step: a missing or wrong term there would not show up in the estimates. Here are two derivations that use neither the delta functions nor the computation of the text.

**6.1. Coarea formula; it gives 𝔇 and explains (3.12).** Fix y and the hidden coordinates outside ℋ, and let Σ_θ = {h : C^θ(y,h) = y}. By the coarea formula the density of y, with the weight χ, is

  p_θ(y) = ∫_{Σ_θ} ρ̃χ (det 𝒢)^{−1/2} dS (integrated also over the other hidden coordinates).

ϰ is orthogonal to ker ℒ = TΣ_θ, and ℒϰ = −∂_θC. So the flow of ϰ carries Σ_θ to Σ_{θ+dθ}, and dS changes at the rate Σ_e⟨e,D_eϰ⟩, where (e) is an orthonormal basis of ker ℒ. Since ϰ = −ℒ\*Y\* and ℒe = 0,

  ⟨e,D_eϰ⟩ = −⟨(D_eℒ)e,Y\*⟩ − ⟨ℒe,D_eY\*⟩ = −D_eD_eΨ_{Y\*}.

Hence

  𝔇 = (∂_θ + D_ϰ)log ρ̃ − Σ_e D_eD_eΨ_{Y\*} − ½(∂_θ + D_ϰ)log det 𝒢.

This is (3.3) with (3.12). First, 1−𝒫 is the orthogonal projection onto ker ℒ, so Σ_q D_qD_{(1−𝒫)q}Ψ_{Y\*} = Σ_e D_eD_eΨ_{Y\*}. Second, Σ_q{D_qD_ϰΨ_{ℳq} + D_q∂_θΨ_{ℳq}} = tr(𝒢^{−1}[(∂_θ+D_ϰ)ℒ]ℒ\*) = ½tr(𝒢^{−1}(∂_θ+D_ϰ)𝒢). ∎

**6.2. Transport in the coordinates (y_0,h); it gives (3.3) from a flow that keeps y.** (u(0),ξ) has the density ρ̃_θ(y_0,h), and y = Y_θ(y_0,h). Let ϰ\*(y_0,h) = ϰ(θ;Y_θ(y_0,h),h), and move h by dh/dθ = ϰ\* with y_0 fixed. By (3.2) Y_θ(y_0,h) stays constant along this flow. So

  d/dθ ∫g(Y_θ)χρ̃ dy_0dh = ∫g(Y_θ){∂_θ(ρ̃χ) + div\*(ρ̃χϰ\*)} dy_0dh,

where ∂_θ(ρ̃χ) and div\* are taken in the coordinates (y_0,h), at fixed y_0. The derivatives of χ and of ρ̃ along the flow are the same in both coordinate systems, because y does not change. It remains to compare div\* with div_h at fixed y. With 𝖭_{ji} = ∂_{y_i}C_j we have D_hY_θ = (1−𝖭)^{−1}ℒ, and

  div\*ϰ\* − div_hϰ = tr(∂_yϰ ∘ D_hY_θ) = tr((1−𝖭)^{−1}ℒ∂_yϰ).

𝖭 is strictly lower triangular. Differentiating ℒϰ = −∂_θC gives ℒ∂_{y_i}ϰ = −∂_{y_i}∂_θC − (∂_{y_i}ℒ)ϰ, whose j-th component vanishes for i ≥ j. So the matrix under the trace is strictly lower triangular, and the trace is 0. ∎

*Lipschitz χ.* The function χ(θ;Y_θ(y_0,h),h) is Lipschitz with compact support in (y_0,h). So its derivative along the flow exists almost everywhere, and the integral of the divergence of a Lipschitz field with compact support is 0. The trace identity is needed only where χ ≠ 0. This set is open, and (3.2) holds on it. So the derivation proves Lemma 3 as stated, first for smooth g and then for measurable g by approximation.

This also shows that (3.3) does not use the invariance of μ_{θ,L}. Invariance is used only to have (T1) to (T3) at all times.

**6.3. Cross-check of the gain in (I) and (II) by counting resonances. This is not an independent proof.** In ∫∫G w̄'b the phase rotates with the speed |k'² − k²| = |η||k+k'| ≥ cθ|η|, η = k' − k. For |η| ≥ θ^{−1/3} this is ≥ cθ^{2/3}, while the other factors change at a rate ≤ θ^{1/2}; one integration by parts in time gains θ^{−1/6}. For |η| ≤ θ^{−1/3} there is no oscillation, but only about Lθ^{−1/3} + 1 such η exist, which gains (θ^{−1/3} + L^{−1})^{1/2} in the Hilbert-Schmidt norm. Both numbers agree with the text, and θ^{−1/3} is the balanced threshold. For low times low, ‖P_μΣ_q a_q^•b_q^•‖_{L¹} ≲ Lμ^{−1/2+κ} against ‖P_μΓ_R‖_∞ ≲ θ^{−5/2}μ^{1/2} gives LΘ^{−5/2} again.

---

## 7. Attempts to break the argument

None succeeded. In every model in which the law changes by a fixed amount, one of the inputs fails, at the place where the proof uses it. Items 1 to 4 and 7 are computations by hand at the level of sizes; items 5 and 6 were computed.

1. **Linear equation with a mass m(θ), m(2Θ) = m(Θ) + 1.** g_L is invariant for all θ and (N\*) holds, but the laws of the paths differ by a fixed amount. Here ∇𝒬_θ = m'(θ)u, whose low modes have the size Θ^{−1}λ^{−1/2} instead of θ^{−5/2}λ^{1/2}. The analogue of (T2) fails, so Lemma 7 fails and the cost is not small. No contradiction.
2. **Both renormalisations are needed.** Without the heat flow (s_θ = 0) Γ_R has a mean of size θ^{−2}, and (T2) fails by up to θ^{1/2}. With a wrong constant V_0, (T3) fails and 𝖶_r = O(1). In both cases the bound for a block becomes about LΘ^{−1}, which is not small.
3. **Linear equation with a random potential of class C^{1/2−}.** The flow is unitary, so (N\*) holds by Cauchy-Schwarz (loss J²N² ≤ CΘ^{σ/2}). The cut-off changes the low modes only to second order in the high part of the potential. So the law should change little, which is consistent with the estimate.
4. **Cubic equation.** With sup|u|² ≲ (log θ)^{2/3} Gronwall's inequality bounds the growth by exp(C(log θ)^{2/3}). So (N\*) holds by the remark after (N\*) in Section 0, and the conclusion agrees with the known convergence for small p.
5. **An exact Gaussian model.** One observed real mode: x(t_1) = a_1x(0) + δ, x(t_2) = a_2x(t_1), y_j = x(t_j) + εξ_j, x(0) ~ N(0,1), ε = 0.1. Here δ is the change of the equation and G the growth factor.

| Flow (a_1, a_2) | G | exact size of the change of Law(y), divided by δ | cost of the scheme, divided by δ | λ_min(𝒢) |
|---|---|---|---|---|
| contraction, then expansion (1/G, G) | 10² | 708.88 | 708.89 | 2.0e−6 |
| contraction, then expansion (1/G, G) | 10⁴ | 70886 | 70887 | 2.0e−10 |
| expansion, then contraction (G, 1/G) | 10² | 0.1005 | 0.1005 | 1.0e−2 |
| expansion, then contraction (G, 1/G) | 10⁴ | 0.0010 | 0.0010 | 1.0e−2 |

  (Exact size: the length of the shift of the mean in the metric of the inverse covariance. Cost: the standard deviation of 𝔇.) In the first case a tiny change δ ≈ ε/G of the equation changes the law by a fixed amount, and this is exactly where (N\*) fails. In the second case the growth is as large, (N\*) holds, and the law hardly changes. So (N\*) is the right condition for this scheme, and growth alone is indeed harmless for the law.
6. **Double well with a saddle**, x observed, p hidden, J = 10, T = 5, ε = 0.5. The 99.9% quantile of the derivative of the observed path in θ is 37; that of |𝔇| is 2.9. 𝔼[g𝔇] agrees with d/dθ 𝔼g, computed by quadrature, within the sampling error (which is large: 0.0041 ± 0.0020 against 0.0042).
7. **Extensive quantities.** 𝔼_θ𝔇 = 0 (take g = 1 and χ = 1), and 𝔇 is a sum of about L local terms, so its typical size should be L^{1/2} times a local term. The text bounds it by its supremum, L times a local term. This is weaker, hence consistent with total variation bounds such as Lemma 9 (a).

**Where is the noise εξ_j used?**
* In 𝒢: the terms with ε² in (3.10) are the only ones that see the jumps and PZ_Y(0). For the free equation P_cZ_Y(0) = 0. So without noise 𝒢 = 0, and (N\*) is false.
* In the density: a change of ξ_j is paid by γ(ξ). Without noise the observations of the free equation satisfy y_j = e^{−i(n²+m)t_j}y_0 mode by mode, and two different masses m give mutually singular laws. With noise the cost is proportional to ε^{−1}.
* At the end the noise must be small: ε‖ξ_j‖_∞ ≤ N^{−1/2}Θ^κ in (5.3). ε = N^{−1} meets both requirements.

---

## 8. Numerical checks (evidence, not proof)

1. **Identities on the real equation (S_θ).** L = 1, |n| ≤ 4, θ = 3.4, P = {|n| ≤ 1}, P_c = {2,3}, J = 3, T = 0.6, ε = 0.35, dim ℋ = 32, dim 𝒴 = 18, at a generic point off the constraint set.

| Quantity | Automatic differentiation | Formula of [C] |
|---|---|---|
| p = 3, div_hϰ against (3.12) | 0.3108353673185742 | 0.3108353673185731 |
| p = 3, div_hϰ against (3.12) with (3.8) as time integrals | 0.31083536732 | 0.31083536697 |
| p = 5, div_hϰ against (3.12) | 0.01936652297084522 | 0.01936652297082753 |
| p = 7, div_hϰ against (3.12) | −4.58405470528 | −4.58405469855 |
| p = 3, (3.6) | −0.66832671725 | −0.66832671856 |
| p = 3, (3.7) | 0.1796155202 | 0.1796155211 |
| p = 3, (3.8), first formula | −0.1771846747 | −0.1771846744 |
| p = 3, (3.8), second formula | 0.2213886245 | 0.2213886228 |
| p = 3, (3.10) | 2.7894645255 | 2.7894645242 |

  (1.4) agrees to 15 digits. The small differences come from the time stepping. For p = 7 the solution at the test point is large, and the time-integral forms agree only to 0.01 to 0.4 per cent.
2. **(3.3) on a model with one degree of freedom** (x observed, p hidden, J = 2, θ from 0.5 to 1.1).

| χ | Left side | Right side |
|---|---|---|
| χ = 1 | 0.0321247979 | 0.0321248419 (0.018232 if div_hϰ is left out) |
| smooth χ | 0.0190240760 | 0.0190264096 (the difference shrinks with the number of nodes) |
| Lipschitz χ with kinks | 0.02652675 | 0.02652714 (integration error about 3e−7 on each side) |

3. **Section 6.** ½(∂_θ+D_ϰ)log det 𝒢: 0.25475694453289993, from (3.12): 0.2547569445328999. Trace over ker ℒ: −0.5655923118514746, from (3.12): −0.565592311851473. On the constraint set, divergence at fixed y: 0.2178681938888201, in graph coordinates: 0.21786819388882006.
4. **Size of the cost** for p = 3 with N, K, J, ε fixed. L = 1, θ = 8, 16, 32, 64, 128: ‖∂_θC‖ = 9.4e−3, 2.3e−3, 2.8e−4, 2.0e−5, 1.1e−5 and |div_hϰ| = 7.7e−2, 2.1e−2, 2.6e−3, 1.8e−4, 9.9e−5. L = θ = 8, 12, 16, 24 (first of two random data): θ²‖∂_θC‖ = 1.4, 1.5, 1.9, 1.3, and |div_hϰ| ≤ Δ in these runs; the time integral of (I) + (II) is −8.5e−3, −1.1e−3, −3.5e−3, −1.4e−3 against LΘ^{−2−1/8} = 9.6e−2, 6.1e−2, 4.4e−2, 2.8e−2. This is compatible with Proposition 5, but θ is too small to see the exponents. For L = 1 and θ ≤ 32 the runs with θ², 2θ², 4θ² and 8θ² time steps per unit of time give the same quoted digits.

---

## 9. General points

* *Constants used before they are chosen, wrong dependences*: none. The order is C_p (depends on p only), then σ_p, then σ, ν, κ, then B, then Θ_1(p,T,σ). The constant κ^{−1} from (2.1) depends on σ and is absorbed for large Θ.
* *Sentences stronger than what is proved*: F2 and F3 (and F7 outside my part). Nothing else in Sections 3 to 5.
* *Unstated assumptions*: the support condition in F1. The relations N < M, N < θ/100 and 4pM < θ^{1/2} are covered by "for large Θ".
* *Quoted theorems*: Rademacher's theorem (for a Lipschitz function of finitely many real variables), and Weyl's inequality, which is used without its name; their hypotheses hold. Lemma 2 needs (T1) with 2θ^κ at all times, which (H1) gives.
* *The other choice N = exp((log θ)^{1/5})* (Section 10 of [N], items 3 and 4, as far as they concern Sections 3 to 5; the verdict belongs to the first audit): I agree. Sections 3 and 4 use only N, J ≤ Θ^σ, N < M and N < θ/100. In 5(d) one needs 𝔩 log Θ ≪ N^{1/4}, which follows from 𝔩^C ≤ N^{1/100} and N = exp((log Θ)^{1/5}). For P_θ(𝔮 > 1) ≤ C_BΘ^{−B} one needs 𝔩²/log Θ → ∞; the definition of 𝔩 is not in the file that I had, so this should be checked there. [Added for the publication: by (0.1) of [N], 𝔩 = exp((log θ)^{1/6}), so it is true.] F1, F2, F3 and F6 apply in the same way.

## 10. What this audit settles and what it does not

* Given Sections 1 and 2, Sections 3 to 5 prove the following. For 1 ≤ L ≤ Θ^{1+1/64} the laws of the noisy observations y at θ = Θ and θ = 2Θ differ in total variation by at most 2P((N\*)_{Θ,L,σ} fails) + Θ^{−1/16}, and the laws of the paths satisfy the bound of Proposition 8.
* Not covered: the verdict on Sections 0, 1, 2 and 6 (first audit), the truth of (N\*), and novelty.
