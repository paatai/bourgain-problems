*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is version 2 of `NOTE-NON-DEGENERACY-ODD-POWERS.md` (Sections 4, 8, 9 and 10 and the choice of the parameters). The auditor found no gap in his part. His findings are small (a definition that was worded as a choice, a constant, missing half-sentences, the range of sigma, the range of two estimates, a list that was not literally complete); they are corrected in the published version, except for the notation in F4. The numbers of corrections in this report refer to a list of corrections of the author to version 2, which is not published; its corrections are made in the published version. In Section 10 the auditor checks 109 of them, outside of his part as a second opinion. He derives Proposition 8.1 a second time in another way. The programs are in `checks/non-degeneracy-3`. sha256 of the original report: 36da99726e39b88ab5b12eb6a9e7bbe71695bd90fc4f9896347b9f644929cbc2.*

# Third audit of [N]: Sections 4, 8, 9 and 10 and the choice of the parameters (Section 0)

31 December 2026. The auditor is an AI agent, no human.

**Object of the verdict.** [N] = `NOTE-NON-DEGENERACY-ODD-POWERS.md`, version 2, 135795 bytes, sha256 `91aec7c3cca2b3aba980ef0b463a469179927d17dfe35ed26df5c7821e58a15a` (I computed the hash myself). [C] = `NOTE-CONVERGENCE-IN-LAW-CONDITIONAL.md`, sha256 `df7455f024108def8ff9d642d3507bcb857e73b8b0e436d46b70f9f10182a94c`.
I began with version 1 (`5055f58282386b2f…`), and read the complete difference v1 → v2 and all of v2. Where v2 repairs something that I had found in v1 this is said.
The list of the later corrections of the author (it is not published; its corrections are made in the published version) was opened only after this report had been written and stored. What I think of these corrections is said in Section 10. Added or changed after I had seen them: the findings F9–F12, 5.6, the last paragraph of Section 6, item 14 of Section 9, Section 10, a part of Section 11, and two verdicts for v2, which were VALID in the first state of this report and are now VALID WITH MINOR FIXES: Proposition 8.1 (because of F11) and Section 5 (because of F12).

---

## 1. Result

**Part 3 as a whole: VALID WITH MINOR FIXES. No gap found.**
The verdict for Proposition 4.2, Theorem 2 and Theorem 3 is conditional on the parts which others audit (Sections 1–3, 6, 7 of [N]; [C]).

| statement (v2) | verdict | how checked |
|---|---|---|
| Section 0: (0.1)–(0.3), order of the small numbers, all exponents | **VALID** | derived; 95 inequalities by program |
| 4.1: φ = ρ+G₁+G₃, covariances, constant κ, density, evenness and convexity, (4.2) | **VALID** ((4.2) as stated; for its use see F12) | derived |
| 4.1: definition of "truth", measurability of Ξ | **VALID WITH MINOR FIXES** (F1) | derived |
| Lemma 4.1 | **VALID WITH MINOR FIXES** (F3) | derived |
| 4.2: (4.3), number of cells (4.4), Cauchy–Schwarz (4.5) | **VALID** | derived |
| (4.6) | **VALID WITH MINOR FIXES** (F2, a constant) | derived |
| Theorem 2 from Proposition 4.2 | **VALID** | derived |
| Section 5 (read by all): Lemmas 5.1, 5.2, 5.3, (5.4), (5.5) | **VALID WITH MINOR FIXES** (F12, one restriction in (5.4)); second opinion only | derived |
| Section 8: Riesz basis, 𝖡₀ = Re b, Steps 1, 2, 3; **Proposition 8.1** | **VALID WITH MINOR FIXES** (F11, wording; in v1 also F7) | derived twice, see Section 6 below |
| **Lemma 9.1** | **VALID** | derived with all constants |
| **Proposition 4.2** (proof in Section 9) | **VALID**, given Lemma 5.1, 5.3 and Propositions 6.1, 7.1 | derived |
| **Theorem 2** | **VALID WITH MINOR FIXES** (F1–F3, F11, F12), given Sections 1–3, 5–7 | derived |
| **Theorem 3** / Section 10 | **VALID WITH MINOR FIXES** (F5, F6, F10), given [C] | derived; [C] only read |

---

## 2. Findings

None of them touches the idea or an exponent. F7 and F8 are repaired in v2. F1, F2, F3, F5, F6, F10, F11, F12 are repaired by the author's corrections to v2 (nos. 37; 39; 10 with 38; 19; 75; 70–73; 58–60 and 103; 36 and 66), see Section 10. F4 is cosmetic.

**F1. (Section 4.1, "we choose Z and (t₀,Q,Λ₆) as in Section 3; the pair (u,Z) is called a truth". Minor, wording that matters for the logic.)** If "the" truth of φ were selected by an arbitrary choice, Ξ(𝔮,ρ) and 𝖤_𝔫 would be the sets where the *selected* triple and the *selected* cell have a given value, and such sets need not be measurable. The next sentence of the text ("the sets are projections of Borel sets") is true only if a truth is *any* pair with the listed properties. Everything later uses only the listed properties, so this is only a matter of wording. *Corrected text:* "Let 𝔮 = (t₀,Q,Λ₆). A pair (u,Z) is called a truth with the triple 𝔮 if u is a typical trajectory and Z satisfies (3.1), (3.2), (3.4)–(3.12) and (d1)–(d7) with 𝖺_Q = 1 for this triple, with the constants of Section 3. Section 3 shows that every φ ∈ 𝔉 is the initial value of a truth for at least one of the ≤ θ^C triples." (Then Ξ and 𝖤_𝔫 are projections of Borel sets of finite dimensional spaces, 𝔉 ⊂ ∪_𝔮{…}, and the union bound over 𝔮 and 𝔫 is what is used.)

**F2. (After (4.6): "|v₂| ≤ 𝖺𝔩". Trivial.)** |I₂| = 20W and λ = 2M, so (T1) gives |v₂| ≤ (20W)^{1/2}(2M)^{-1}𝔩 = √5·a𝔩 (and once more a constant for the smooth cut-off). Write |v₂| ≤ C a𝔩. Used only inside ≲₊.

**F3. (Lemma 4.1, "the first, quadratic term of 𝒱 sees only the tails of φ̂_k". Minor, small omission.)** The difference of the quadratic terms contains V₀⟨ρ,(1−Π²)(G−G̃)⟩, and "typical" does not control the modes of ρ above θ² ((T1) is for λ ≤ θ²). *Corrected text:* in (4.1) replace φ_k by P_{≤θ/4}φ_k (and φ_k^{(1)} likewise); this changes φ_k by O(θ^{−B}) in every norm, and since the symbol of Π is 1 on |k| ≤ θ/2, (1−Π²)G_i = 0 and the quadratic term does not depend on (g¹,g³) at all. (Or add "‖u(0)‖_{H^{−1}} ≤ θ^C" to the definition of typical.)

**F4. (Notation. Trivial.)** γ is the law of g¹, the law of g³, and in Section 8 the vector g₁¹−g₀¹; C₁ is a constant in (4.1) and another one in Lemma 3.2; κ is used in (4.1), in Lemma 2.4, κ₀ and in [C]. In Proposition 4.2 "γ⊗γ(𝒢ᶜ)" refers to the g¹-marginals. No confusion arises in the proofs.

**F5. (Section 3.1 and Section 10, item 2. Minor, one sentence is missing.)** Lemma 2 (b) of [C] is stated for 0 ≤ s ≤ ½−κ with κ = σ/(2·10⁵p); [N] uses it with s = ½−κ₀, κ₀ = (c'')², and nothing says that κ₀ ≥ κ. Harmless: the only place in the proof of Lemma 2 where s < ½ enters is the commutator (2.1) of [C], whose constant is C/(½−s), and this is a fixed number. *Corrected text (Section 10, item 2):* "Lemma 2 (b) of [C] holds for every fixed s < ½ with a constant C/(½−s) in place of Cκ^{−1} in (2.1); we use it with s = ½−κ₀."

**F6. (Theorem 3. Trivial.)** Theorem 2 needs σ ≤ 1/100. [C] has this as a general assumption. One should write "fix σ = min(σ_p, 1/100)".

**F7. (Version 1 only, Section 8, Step 2. Repaired in v2.)** In v1 v₂^< was defined with a sharp cut-off although later (T3) and L^∞ bounds are used, and the shift 2V₀ of τ was not mentioned. v2 has the cut-off on the scale n₁ and τ = k₁²+k₂²+2V₀. I checked the new sentences: they are correct. (Optional remark: the multiplier which is 1 on an interval of length ~W and has transition regions of length n₁ has a kernel with L¹ norm ≤ C log(W/n₁) ≤ C log θ, so it belongs to the class 𝔐 of Section 1, and (T3) applies.)

**F8. (Version 1 only, Section 0. Repaired in v2.)** A placeholder and a reference to a box which did not exist.

**F9. (Section 0, box. No objection any more.)** The script `non-degeneracy-exponents.py` was not in the folder that I was given. I got it later, read it and ran it: 46 exponents of Section 7 and 11 inequalities of other sections, p = 5, 7, 9, 21, no violation. My own program (Section 4 below) was written before and is independent of it.

**F10. (Section 10, "In [C] the choice N=θ^ν is used in the following places only". Minor, the list is not literally complete.)** N, J, K, ε occur in [C] also in the remark on growth in Section 0, in (3.6)–(3.10), in (H1), in 4.4 (the factors ε = N^{−1}, N², K², (JN)^{1/2} in the norm of ∇_h log ρ̃_θ) and in (d) of Section 5 for the modes above 4Θ. I went through all of them: a small power of θ is *compared with a power of N* only in Section 0 (the relation θ^{C_pκ} ≤ N^{1/50}), in Section 2 (Lemma 2) and in Section 5 (𝔮 and (d)), i.e. in items 1, 2, 4 of the list; everywhere else only N, J ≤ θ^σ and J²N² ≤ Cθ^σ are used, and a smaller N is better. It is also worth saying that Section 2 of [C] uses only (T1) (with its consequences (1.13), (1.14), (1.16)): if (T2)–(T4), which keep the loss θ^κ, entered there, Lemma 2 would fail for the new N. So the conclusion of Section 10 is right, only the sentence is too strong. *Corrected text:* the author's corrections 70–73, which I checked against [C].

**F11. (Section 8, Steps 1 and 2. Trivial, wording.)** h² = E‖b‖²_{HS} and E‖𝗋‖² are expectations over γ, but the text estimates them with |Se₁| ≲₊ a, which holds only outside of a set of small probability. What is needed is E|Se₁(t,x)|² ≤ Ca², and this is the formula for E|Se₁|² in Step 2. (For h² the first formula of (8.1) is enough, too: E‖e₁‖² ≤ CW/M and a²M^{−2}·W/M = 𝖧².) Moreover the expectation of |v₂^<(t,x)|² was estimated in Lemma 3.3 only for t = 0; it does not depend on t, because E[u_nū_m] = 0 for n ≠ m by the translation invariance of μ_{θ,L}. The first point I had used in the right form in 5.4 without listing it, the second one I had overlooked. *Corrected text:* the author's nos. 58–60, 103.

**F12. (Ranges in (5.4) and (4.2). Trivial. I had overlooked both and took them from the author's corrections.)** (a) (5.4) claims an error O(M^{−30}) on |x−x_Q| ≤ Λ for all frequencies. A wave with the frequency μ comes from the distance ~μ, and there the bounds which follow from (d7) are worse by the factor (R/M)^{(1+c'')/2}, R ~ μ. So the claim is proved for the frequencies ≤ M³ only; nothing else is used. (b) (4.2) is stated for |s| ≤ T+1. That is correct, but Se₁ is used as a "wave with an amplitude" in Lemma 2.1, whose proof needs bounds at all times (with rapidly decreasing weights). *Corrected text:* the author's nos. 66 and 36.

---

## 3. Quantifiers: what depends on what

| object | depends on |
|---|---|
| 𝔮 = (t₀,Q,Λ₆), t₀ ∈ N^{−20}ℤ, Λ₆ integer; ≤ θ^C triples | φ (through Section 3); later fixed |
| P♭, s', 𝒩♭, F♭, grid 𝗍_j | 𝔮 |
| cells 𝔫, 𝖤_𝔫 | 𝔮, ρ |
| representative truth (u_𝔫,Z_𝔫), hence 𝖠 = 𝖠_𝔫 | 𝔮, ρ, 𝔫 |
| v₂ = S(t)P_{I₂}ρ | 𝔮, ρ |
| e₁ = G₁[g₁¹]−G₁[g₀¹] | g₁¹−g₀¹, linear |
| 𝒢_𝔫: an event for the vector g₁¹−g₀¹, formulated with b, i.e. with 𝖠_𝔫, v₂ | 𝔮, ρ, 𝔫 — **not** g³, not the base point, not the chosen truths |
| base point g³_\* ∈ 𝒞, truths (u_\*^{(ν)},Z_\*^{(ν)}), ν = 0,1 | 𝔮, ρ, 𝔫, g₀¹, g₁¹ |
| 𝖯^{(ν)}, 𝖥, 𝖥₀, 𝒞₀ of Lemma 9.1 | the same and g³_* — **not** the variable g³ which is integrated |
| D₀; C₉, C₉' | p, c₃; p |

There is no circle: 𝒢_𝔫 is fixed before g³ and the base point, and the polynomial map 𝖥₀ is fixed before γ(dg³) is integrated. In Lemma 4.1 the supremum is over all ρ (up to a null set) for *fixed* ρ, so no measurability in ρ of the choice of the cells and of the representative truths is needed. The constants C_*, C₁ (dependent on T) are chosen before κ; κ before M. Nothing is used before it is chosen.

---

## 4. Parameters (Section 0)

*(0.2), (0.3).* log M = min{(σ/1000) log θ, ½ log L}. So L ≥ M², θ^σ = K ≥ M^{1000}, and θ ≥ M^{1000/σ} ≥ M^{10⁵} as σ ≤ 1/100. For the smallest L = exp((log θ)^{1/3}): log M = ½(log θ)^{1/3}. In (0.3) log N = (log θ)^{1/5} ≪ (log θ)^{1/3} and log 𝔩 = (log θ)^{1/6}: every power of N, 𝔩, log θ is ≤ M^c for large θ. M ≥ exp(½(log θ)^{1/3}) ≥ (log θ)² for large θ. All correct. Also Λ ≪ L, Λ₆ ≪ L since L ≥ M².

*Exponents.* The program `params2.py` writes every quantity of [N] as a power of M and checks in exact rational arithmetic 95 inequalities: Section 0 and 4 (c+Cc'' < 2c < c₁−8b; 7b < 8b; 1 < 2−2c; Λ₆M^{2c''} ≪ Λ), 2.3, 3.1–3.5, 5.1, 5.3, every bound of 6.4 and 6.5 against M^{−3+4c₁}, every entry used in 7.5, 7.6, 7.7 against 𝖧M^{−c/20}, Section 8 (n₁ ≪ W, a n₁^{1/2}M^{−1} ≪ a², M·m₀·M^{−3/4} ≤ M^{−3/8}, W² ≪ WM, …) and Section 9 (rank of 𝖤, M^{−10} ≪ s, 4c₁+c+Cc'' < ½c₃), and five identities
```math
𝖧=M^{-\frac12}a^2=M^{-1}\eta a,\qquad aM^{-2}=𝖧(MW)^{-\frac12},\qquad 𝖧 a^{-1}M^2=(MW)^{\frac12},\qquad\varsigma\sqrt{r_0}=M^{-3+c_3-c-(C_9'+\frac12C_9)c''}.
```
With c₁ = c₃/R, b = c₁/R, c = b/R, c'' = c/(R C_p³), c₅ = C_p²c'', ε = c''/(R C_p), for R = 100, 1000, p = 5, 7, 9, 11, 21, 101 and C_p = 10, 100, 10⁴ no inequality is violated and all identities hold. So the choice 0 < ε ≪ c'' ≪ c ≪ b ≪ c₁ ≪ c₃ is consistent. (This is a check of the arithmetic of the exponents, not of the estimates.)

*Accumulation of M^{Cc''}.* In Neumann series each factor carries a gain ≥ n₁^{−1/5} or M^{−c₅/2} which beats its own loss M^{Cc''}, and the number of terms is C(B)/b, so the losses do not accumulate.

---

## 5. Line by line

### 5.1. Section 4.1
* *Covariances.* On ℝ-linear test functions f split f = f₁+f₂ (frequencies in [2M,8M]; the rest). Σ_k|⟨φ_k,f₁⟩|² ≤ C‖f₁‖² ≤ CM²⟨𝒞f₁,f₁⟩ and Σ_k|⟨φ_k,f₂⟩|² ≤ C_BM^{−B}⟨𝒞f₂,f₂⟩ since φ̂_k decreases rapidly on the scale M^{−1} (Schur's test with the weight (1+n²)^{1/2}M^{−1} ≤ C(1+M|n−k|)). With the prefactor κ²M^{−2}: Cov(G₁)+Cov(G₃) ≤ Cκ²𝒞 ≤ ½𝒞 for κ ≤ κ(C_\*,C₁). δ ≤ 1 is used for G₃. Correct. The bound Σ|⟨φ_k,f⟩|² ≤ C‖f‖² holds since for |k−k'| ≥ h_\* the functions χ₀(·)e^{ikx} are almost orthogonal (Fourier series on an interval of length 3C_\*M, with a finite overlap).
* *Density.* ρ has the covariance 𝒞−Cov(G₁)−Cov(G₃) ≥ ½𝒞 ≥ 0, so ρ+G₁+G₃ ~ g_L, and the density Z^{−1}e^{−𝒱(ρ+G₁+G₃)} with respect to Law(ρ)⊗γ gives the law μ_{θ,L} for φ. Correct. 𝒱 is even and convex ([C]: 𝒱(u) = ½V₀⟨u,(1−Π²)u⟩+∫F_θ(Πu), 0 ≤ Π ≤ 1, F_θ convex), and composition with a linear map preserves this. Brascamp–Lieb: |linear functional|^r has an expectation not larger than the Gaussian one, r ≥ 1. Correct.
* *(4.2).* Σ_{k∈𝒦₁}|S(s)φ_k^{(1)}(x)|² ≤ (2C₁M)^{−1}·C·#𝒦₁ ≤ CW, so the Gaussian variance of S(s)G₁(x) is ≤ CWM^{−2} = Ca², that of S(s)G₃(x) is ≤ Cδ²a². A grid of θ^C points and exp(−c𝔩²) ≤ θ^{−B} (𝔩² = exp(2(log θ)^{1/6}) ≫ log θ). Correct; for |s| ≤ T+1.
* *Lemma 4.1.* Let ρ be fixed. If one point of Ξ exists then for every other point with (4.2) |Π(ρ+G̃₁+G̃₃)| ≤ 𝔩+C·2a𝔩+… ≤ 4𝔩, |∇F_θ| ≤ C𝔩^p there, and the L¹ norm of Π(G₁+G₃−G̃₁−G̃₃) is ≤ CM·a𝔩: the change of 𝒱 is even ≤ CMa𝔩^{p+1}; CM𝔩^{p+1} is a fortiori true. The conditional law of (g¹,g³) given ρ has the density e^{−𝒱}/∫e^{−𝒱}dγ; restricting the integral in the denominator to the set (4.2), of measure ≥ ½, gives the factor 2exp(CM𝔩^{p+1}). Integration over ρ and the sum over 𝔮 give the Lemma. Correct up to F1, F3. Note that a loss exp(CM^{1+}) is allowed because the gain is exp(−M^{2−2c}).

### 5.2. Section 4.2
* *Number of cells.* A function with |·| ≤ M^C, supported in |x−x_Q| ≤ 4Λ and with frequencies ≤ 3n₁ up to M^{−B} is given, with accuracy M^{−200}, by its Fourier coefficients on a period 8Λ with |n| ≤ 4n₁, i.e. CΛn₁ complex numbers, each to be known with accuracy M^{−C'}: M^{C''} possibilities. There are 2(J₁+1) functions, J₁ ≤ Tn₁⁶+1. Together exp(CTΛn₁⁷ log M) ≤ exp(Λn₁⁸) = exp(M^{2−c₁+8b}). Correct. For 𝖮Z(𝗍_j) the sup bound on |x−x_Q| ≤ 4Λ is (3.8); it is a bound for all t because the second bound of (3.8) is one in X ⊂ L^∞_tL²_x.
* *(4.5).* γ(𝖤_𝔫) = ∫γ(dg³)f(g³), f(g³) = γ{g¹:(g¹,g³) ∈ 𝖤_𝔫}; γ(𝖤_𝔫)² ≤ ∫f² = right side. Correct; all sets are universally measurable (F1).
* *Region Λ.* The response waves live in |x−x_Q| ≤ CΛ₆M^{2c''} ≪ Λ; so the net has to describe u and Z only in |x−x_Q| ≤ Λ. The low modes (velocity ≤ 4n₁) and the frequencies up to Λ₆ are both covered. Correct.
* *Theorem 2.* γ(𝖤_𝔫)² ≤ γ⊗γ(𝒢ᶜ)+sup_𝒢γ(𝒞) ≤ 2exp(−M^{2−c−Cc''}), so γ(Ξ) ≤ exp(M^{2−c₁+8b}−⅓M^{2−c−Cc''}) ≤ exp(−M^{2−2c}), because c+Cc'' < 2c < c₁−8b. Then θ^C exp(CM𝔩^{p+1}−M^{2−2c}) ≤ θ^Ce^{−M} ≤ θ^{C−log θ} as M ≥ (log θ)². With P(typical) ≥ 1−2θ^{−1/2} the failure probability is ≤ 3θ^{−1/2} ≪ (log θ)^{−4}. Correct.

### 5.3. Section 5 (read by all auditors)
I derived it independently and agree, up to F12 (a): the contraction in 5.1 needs 2c₃(p−1)−½ < −⅖, true for c₃ = 1/(100p); the signs in 5.2 (a): −⟨iZ'(0),ψ⟩+Σ_j⟨iZ'(𝗍_j),𝖮h_j⟩ = ⟨⟨(A_{u'}−A♭)Z'+r',ζ⟩⟩ and Σ_j⟨iz_{*,j},h_j⟩ = −⟨⟨𝖲z_\*,A♭ζ⟩⟩ = 𝖯_ψ(e), so 𝖯_ψ(e) = ⟨⟨(A_{u'}−A♭)Z',ζ_ψ⟩⟩+O(M^{−30}), which is (5.3); 5.2 (b) by differentiation of A(1−𝖦A)^{−1}; 5.3 by Cauchy's estimate on complex lines (radius ratio M^{c₃/2}, so D₀ ≥ C/c₃ suffices).

### 5.4. Section 8
*Preparation.* e₁ = κM^{−1}Σγ_kφ_k^{(1)}, γ = g₁¹−g₀¹, E|γ_k|² = 4. A complex linear map between complex spaces, read as a real map, has each singular value twice; 𝖡₀ = Re b. On the interval |x−x_Q| ≤ C_*M (length 2C_*M, one full period of e^{ikx}, k ∈ h_*ℤ) χ₀ = 1, so ‖Σc_kφ_k‖² ≥ |c|² and ≤ C|c|². Correct.

*Step 1.* 𝖠 = D_zS♭(p)−iβS♭(p). The terms with z: (2.2) with χ_RZ_k ∈ X from (3.8), the factor M^{−1/2} comes from the transversality of frequencies ≤ 2n₁ and ~M; the term with β: |β| ≲₊ M^{−1/2} by (3.12). So ‖𝖠Sf‖_{(CM)} ≲₊ M^{−1/2}‖f‖. (h1): for fixed output k'−k (or k+k') the phase k'²∓k² has a derivative ≥ 2|k−k'| in k; the pairs of windows have |k−k'| ≥ 3.9M (3M,7M), 0.9M (6M,7M), 2.9M (6M conjugated, 3M); so the factor M^{−1/2} is there in all three cases (L^{−1/2} ≤ M^{−1}). The three lines of (8.1) follow, and κ_B ≲₊ M^{−2}·M^{−1}·a²·M^{−1} = a²M^{−4}. h² ≲₊ M^{−1}a⁴ = 𝖧². Correct.

*Step 2 (in the wording of v2).* S(t)φ_k is the plane wave (2C_\*M)^{−1/2}e^{ikx−i(k²+V₀)t} on |x−x_Q| ≤ ½C_\*M for 0 ≤ t ≤ T because the waves move by at most 2·8M·T ≪ C_\*M. Se₁ lives there because C₁ ≪ C_\*. V₀ cancels in Sφ_k·conj(Sφ_l), hence b(φ_k,φ_l) = (2C_\*M)^{−1}Ĝ(l−k,l²−k²)+O(M^{−B}). *Sampling:* in n the function Ĝ(·,τ) is band limited to an interval of length C_\*M, the grid h_\* = π/(C_\*M) is twice as fine as the critical one 2π/(C_\*M); so |Ĝ(n,τ)|² is controlled by Σ_{n'}h_\*|Ĝ(n',τ)|² K(n−n') with a kernel that decreases rapidly on the scale M^{−1}. For fixed n' the points τ = n'(n'+2k), k ∈ h_\*ℤ, have the distance 2n'h_\* ≤ 10π/C_\* ≪ 2π/T. The weights are h_\*·2n'h_\* ≤ C/M. So ‖1_𝓡Ĝ‖² ≤ CM^{−1}Σ|Ĝ(l−k,l²−k²)|²+M^{−B}, and with (2C_\*M)²: (8.2). For the order "first n, then τ" one needs that 𝓡 enlarged by M^{−1+c''} in n and by M^{c''} in τ is still inside; this is the assumption on the M^{c''}-neighbourhood. Correct.
*The map.* dn = dκ₁+dκ₂, dτ = 2k₁dκ₁+2k₂dκ₂, k₁−k₂ = 8M+κ₁−κ₂: determinant −16M−2κ₁+2κ₂, dκ₁ = (dτ−2k₂dn)/(2(k₁−k₂)). So (O(n₁),O(M)) moves κ by O(n₁). Injective since for given n, k₁²+k₂² is strictly monotone in k₁−k₂ > 0. k = 3M−¼κ₁−(9/4)κ₂+O(W²/M), l = 7M+¾κ₁−(5/4)κ₂+O(W²/M) (exact expansion by computer algebra). On 𝓡: |k−3M| ≤ 0.0107W, |l−7M| ≤ 0.0182W; the condition on 𝓡 holds with much room.
*Time frequencies of 1_{[0,T]}𝖠.* The cut-off gives an L² tail M^{−3/8} above M^{3/4}; p, z have modulations with the tails (1.1), (3.9) and their free part has time frequencies ≤ Cn₁² ≪ M^{3/4}; ∂\_tα_i⁰ = v'−2k_i∂\_xα_i⁰ = O(M·m₀) = O(M^{c/2}) (since α_i⁰ has the frequencies ≤ 2m₀ = 2M^{−1+c/2}), so β has a tail ≤ M^{c/2−3/4}. Correct.
*Splitting 1_𝓡G = 𝖠(Se₁)v₂^<+𝗋.* The κ₁-condition is automatically satisfied (|k₁−6M| ≤ W/100, and 𝓡 allows W/50); the κ₂-condition selects the frequency of v₂ up to O(n₁); the transition region has the sup bound ≲₊ n₁^{1/2}M^{−1}, hence ‖𝗋‖ ≲₊ a²M^{−3/8}+a n₁^{1/2}M^{−1}. Relative size (n₁/W)^{1/2}. Correct.
*Expectation.* E|Se₁(t,x)|² = 4κ²M^{−2}·#𝒦₁·(2C₁M)^{−1} = κ²a²/(25π)·(1+o(1)) for |x−x_Q| ≤ ½C₁M. 𝖠_𝔫 and v₂ do not depend on γ (this is where the representative truth is needed), so E can be taken inside. χ_Q|𝖠|² has frequencies ≤ Cn₁, so |v₂^<|² can be replaced by P_{≤Cn₁}|v₂^<|² = E+O₊(M^{−1}n₁^{1/2}a) ≥ ca² ((T3) for u_𝔫(0), whose I₂-part is that of ρ up to M^{−B}; E ≥ cWM^{−2} by the integration by parts (1.10) of [C]). With Lemma 3.5: ≥ N^{−C}a⁴. So h² ≥ N^{−C}M^{−1}a⁴ = N^{−C}𝖧². Correct.

*Step 3.* Wick: with E[γ_iγ̄_jγ_kγ̄_l] = 16(δ_{ij}δ_{kl}+δ_{il}δ_{jk}), E tr(bb\*bb\*) = tr((Ebb\*)²)+tr((Eb\*b)²) ≤ 2κ_Bh². Hölder/interpolation ½ = (1−t)+t/4, t = ⅔: ‖b‖²_{S₂} ≤ ‖b‖\_{S₁}^{2/3}‖b‖\_{S₄}^{4/3}; Hölder in Ω with 3/2 and 3; E‖b‖\_{S₁} ≥ h²(2κ_B)^{−1/2} ≥ M^{−Cc''}M^{−1}a⁴·a^{−1}M² = M^{−Cc''}(MW)^{1/2}𝖧. Lipschitz constants: γ ↦ ‖b‖\_{HS}: ≲₊ aM^{−1}·κM^{−1} = 𝖧(MW)^{−1/2}; γ ↦ ‖b‖\_{S₁}: times (rank)^{1/2} ≤ C(MW)^{1/2}: ≲₊ 𝖧. Concentration: exp(−c(M^{−Cc''}(MW)^{1/2}𝖧)²/(M^{Cc''}𝖧²)) = exp(−MWM^{−Cc''}). Count: ½M^{−Cc''}(MW)^{1/2}𝖧 ≤ r'^{1/2}M^{Cc''}𝖧+CMWs, so r' ≥ MWM^{−C₉c''} if C₉' > C. Correct. (Remark: concentration of ‖b‖\_{S₄} or of the singular values directly would give only exp(−(MW)^{1/2}); the detour over S₁ is really needed, and it is right.)

### 5.5. Section 9
*Lemma 9.1.* (1) Σ_{I,I'}det(…)² = e_r(σ₁²,…) ≥ ς^{2r} on 𝒞₀; there are N_r = C(d,r)C(m,r) pairs, so one minor has a modulus ≥ ς^rN_r^{−1/2}. (2) For fixed g_{I^c} the zeros of g_I ↦ 𝖥_{0,I'}(g)−y with non-zero Jacobian are isolated complex zeros of a square polynomial system of degrees ≤ D₀, so there are at most D₀^r of them (Bezout for isolated zeros; it is not needed that the whole zero set is finite). (3) Area formula: ∫\_E|det| = ∫#(E∩𝖥^{−1}(y))dy ≤ D₀^r|{|y| ≤ ε₀}|, so |E| ≤ D₀^r(Cε₀/√r)^rς^{−r}N_r^{1/2}. (4) The Gaussian density in g_I is ≤ (2π)^{−r/2} ≤ 1; Fubini in g_{I^c}. (5) Sum over N_r pairs: exponent 3/2. Correct. All sets are semi-algebraic. The case r = d = m and r < min(d,m) are both covered.
*Proof of Proposition 4.2.* γ on g³ is the standard Gaussian measure of ℝ^d (E|g|² = 2). ‖e(g)‖² ≤ Cκ²δ²M^{−2}·MW𝔩² = Cδ²M^{−c}𝔩² ≤ δ². |𝖥(g)| ≤ C sup_{‖ψ‖≤1}|𝖯^{(1)}\_ψ−𝖯^{(0)}\_ψ| because ψ ↦ 𝖯_ψ is real linear and (ψ_l) is a Riesz sequence. D𝖥(g) = κδM^{−1}(−𝖡₀+𝖤): number of singular values of 𝖤 which are ≥ s/2: ≤ 4‖𝖤‖²_{HS}s^{−2} ≤ CM^{−c/20+2C₉'c''}MW ≤ r/2−1. Weyl: σ_{i+j−1}(A) ≤ σ_i(A+E)+σ_j(E) with j−1 ≤ r/2: at least r/2 singular values of −𝖡₀+𝖤 are ≥ s/2. Taylor error M^{−10} ≪ s ~ M^{−5/2−c/2}. (N_{r₀})^{3/2} ≤ (Cd m/r₀²)^{3r₀/2} ≤ M^{Cc''r₀}. ε₀/(ς√r₀) ≤ M^{4c₁+c−c₃+Cc''} ≤ M^{−c₃/2}. So γ(𝒞) ≤ M^{−c₃r₀/3} ≤ exp(−MWM^{−Cc''}). Correct.
*Sanity check without Bezout:* if 𝖥₀ were affine, 𝒞₀ would lie in a slab {|A(g−g₀)| ≤ ε₀}, and the density of the Gaussian projection to the r₀-dimensional singular subspace gives γ ≤ (Cε₀/(ς√r₀))^{r₀}: the same bound without D₀ and the binomials.
*Room.* The proof has the room M^{c₃−4c₁−c}; it would survive the loss of any factor M^{Cc₁} in Proposition 6.1.

### 5.6. Section 10
I compared with [C] every place where N, ν, J, K, ε or θ^{C_pκ} occur: definition of (N*) and the remarks in Section 0, Section 1, Lemma 2, (3.4), (3.6)–(3.10), (H1), (4.2), end of the proof of Lemma 7, 4.4, 4.5, Section 5 (𝔮, (b), (d), (5.3), Proposition 8), 6.4. The list in Section 10 contains all places where the *size* of N matters, but not all places where N or J occur (F10). dim 𝓗+dim 𝒴 ≤ CLNJ+CLK ≤ CLΘ^{2σ} (3.4) is true a fortiori; in (H1) and 𝔮 the bound ‖ξ_j‖\_∞ ≤ N^{1/2}𝔩 has the probability ≥ 1−C_Bθ^{−B} since 𝔩² ≫ log θ, and it is needed with 𝔩, not θ^κ, in (d). The numerical conditions hold: CN^{−3/5}𝔩^C ≤ N^{−1/2}, CN^{9/5−2}𝔩^C ≤ ½N^{−1/10}, TN^{−4}𝔩^C ≤ N^{−3}, as 𝔩 = exp((log θ)^{1/6}) = N^{o(1)}. In 5 of Section 10: log θ_i ≥ ½log L, ⅕(½log L)^{1/5} = 0.174(log L)^{1/5} ≥ ⅒(log L)^{1/5}; I ≤ C(log L)³; Σ_i(log θ_\*+i log 2)^{−4} ≤ C(log θ_\*)^{−3}, summable over L = 2^k. The hypothesis L ≥ exp((log θ)^{1/3}) of Theorem 2 is the one of Theorem 1 of [C]. Up to F5, F6 correct, given [C].

---

## 6. Second derivation of the step which I find most critical: Proposition 8.1

The most critical step of my part is the lower bound for the number of large singular values of 𝖡₀: it is the only place where a *lower* bound of a random operator is needed, and everything rests on it. The following derivation uses neither the sampling theorem nor (h1) nor interpolation of Schatten norms.

**(i) An identity.** Let G ∈ L²([0,T]×ℝ) have compact support and let I, I' be disjoint sets of frequencies. For f ∈ L²_I, h ∈ L²_{I'} put b_G(f,h) = ∬G·(Sf)·conj(Sh)dxdt. With f̂(k) = (2π)^{−1/2}∫fe^{−ikx} the kernel of b_G in the Fourier variables is (2π)^{−1}Ĝ(k'−k,k'²−k²) (V₀ cancels). The map (k,k') ↦ (n,τ) = (k'−k,k'²−k²) is injective for k' ≠ k (k'+k = τ/n) and has the Jacobian 2|k'−k| = 2|n|. So by Plancherel
```math
\|b_G\|_{HS}^2=\frac1{(2\pi)^2}\iint_{\Phi(I\times I')}\frac{|\hat G(n,\tau)|^2}{2|n|}\,dn\,d\tau=\big\|(2|D_x|)^{-1/2}\,1_{\Phi(I\times I')}(D_x,i\partial_t)\,G\big\|^2_{L^2_{tx}} .\qquad\text{(*)}
```
For ∬G(Sf)(Sh) the same holds with (k+k',k²+k'²) and the Jacobian 2|k−k'|. So for windows of width O(W) around
(3M,7M): the factor is 1/(8M); (6M,7M): 1/(2M); (6M,3M), both not conjugated: 1/(6M) — each up to 1+O(W/M).
(\*) is an *equality*: it contains the upper bounds of Step 1 and the lower bound (8.2) at the same time. On 𝕋_L with L ≥ M² ≫ C_\*M nothing changes up to M^{−B}, because all functions live in an interval of length ≪ L.
*Passage to 𝓔₃×𝓔₇.* Let χ̃ = 1 on |x−x_Q| ≤ ¾C_\*M, with support in |x−x_Q| < C_\*M. For f ∈ L²_I, I = {|k−3M| ≤ W/2}, expand χ̃f in the Fourier series of the interval |x−x_Q| ≤ C_\*M (frequencies in h_\*ℤ!), drop the frequencies with |k−3M| > W (they are O(M^{−B})), and multiply with χ₀((x−x_Q)/(C_\*M)): this gives T₃f ∈ 𝓔₃, ‖T₃f‖ ≤ C‖f‖, T₃f = f+O(M^{−B}) on |x−x_Q| ≤ ¾C_\*M, hence ST₃f = Sf+O(M^{−B}) on the support of G. The same with T₇. So b_G|\_{L²_I×L²_{I'}} = b_G|\_{𝓔₃×𝓔₇}∘(T₃×T₇)+O(M^{−B}), and the singular values of b on 𝓔₃×𝓔₇ are ≥ c times those of b on L²_I×L²_{I'}, minus M^{−B}. (This replaces the sampling theorem.) Conversely 𝓔₃, 𝓔₇ consist, up to M^{−B}, of functions with frequencies in slightly larger windows, so upper bounds pass over as well.

**(ii) h².** With G = 1_{[0,T]}𝖠(Se₁)v₂, (*) gives h² = (1+O(W/M))(8M)^{−1}E‖1_{Φ(I×I')}G‖². Upper bound: ≤ M^{Cc''}M^{−1}a⁴. Lower bound: a product of a function with Fourier support in {|n| ≤ Cn₁,|τ| ≤ M^{3/4}} and of free waves with the frequencies 6M+κ₁ and −2M+κ₂ lives at k = 3M−¼κ₁−(9/4)κ₂+O(n₁), k' = 7M+¾κ₁−(5/4)κ₂+O(n₁); so for |κ₁| ≤ W/100 and |κ₂| ≤ W/400 it lies inside Φ(I×I'), I = {|k−3M| ≤ W/2}, I' = {|k'−7M| ≤ W}. Projecting to 𝓡 = {|κ₂(n,τ)| ≤ W/400} ∩ {|κ₁(n,τ)| ≤ W/50} ⊂ Φ(I×I') leaves 𝖠(Se₁)v₂^<+𝗋, and as in the text E‖·‖² ≥ N^{−C}a⁴. So h² = 𝖧² up to N^{±C}, M^{Cc''}.

**(iii) κ_B.** By (*) for fixed e': Σ_k‖b_k(e',·)‖² ≤ Cκ²M^{−2}·(2M)^{−1}(1+o(1))‖𝖠v₂Se'‖² ≲₊ M^{−3}·a²·M^{−1}‖e'‖², and for fixed ψ with 1/(6M) in place of 1/(2M). So κ_B ≲₊ a²M^{−4}.

**(iv) S₁ from below without interpolation.** For x ≥ 0 we have x−x²+x⁴ = x(1−x+x³) ≥ 0, i.e. σ ≥ λ^{−1}(σ²−λ^{−2}σ⁴) for all σ ≥ 0, λ > 0. Sum over the singular values and take the expectation; with Wick's formula E‖b‖⁴_{S₄} ≤ 2κ_Bh² and λ² = 4κ_B
```math
E\|b\|_{S_1}\ \ge\ \lambda^{-1}\big(h^2-2\kappa_B\lambda^{-2}h^2\big)=\tfrac14\,h^2\kappa_B^{-1/2}\ \ge\ M^{-Cc''}\,𝖧^2a^{-1}M^2=M^{-Cc''}(MW)^{1/2}𝖧 .
```
(The text has h²(2κ_B)^{−1/2}; the same up to a constant.)

**(v) Many singular values.** As in the text: Lipschitz constants 𝖧(MW)^{−1/2} for ‖b‖\_{HS} and 𝖧 for ‖b‖\_{S₁}, concentration with exp(−MWM^{−Cc''}), and Cauchy–Schwarz. The *effective rank* h²/κ_B ≳₊ 𝖧²a^{−2}M⁴ = MW is equal to the dimension of 𝓔₃ up to M^{Cc''}: so b is, up to these factors, as non-degenerate as it can be. ∎

This confirms Proposition 8.1 with the same exponents.

**What could break it.** By (*) the Hilbert–Schmidt norm of b sees only the L² norm of 𝖠(Se₁)v₂, so concentration of 𝖠 does not make ‖b‖_{HS} small; but it could make the rank small. If 𝖠 lived on a time interval of length Δt, the waves of 𝓔₃ would have only ~MWΔt independent degrees of freedom there, and the number of large singular values would drop by the factor Δt. This is excluded by ‖𝖠Sf‖ ≲₊ M^{−1/2}‖f‖, which enters through κ_B: the L² mass ≥ N^{−C} of 𝖠 is carried by the frequencies ≤ N^C of p and z, i.e. by times ≥ N^{−C}, and no wave with the velocity ~M stays in a unit interval longer than ~M^{−1}. In the simulation with 𝖠 concentrated at one or two points on the scale 1 (`step3_test.py`) the number of singular values ≥ x𝖧(MW)^{−1/2} stays a constant fraction of MW when M is doubled.

---

## 7. The main term seen from my side (not my part; second derivation)

Section 8 uses only that 𝖡₀ is the form with the coefficient 𝖠 = D_zS♭(p)−iβS♭(p), β = α₆⁰+α₃⁰+α₋₂⁰−α₇⁰. As everything rests on this formula I derived it in a different way. Put Z_i = iα_i^Tu_i for i = 6,3,−2 (transport along the characteristics, (α_i)_t+2k_i(α_i)_x = −v', α_i(T) = 0). For the waves near 7M write Z₇ = iα₇^Tu₇+R₇. The cubic terms of the equation of u₇ are S(p)u₆u₃u₋₂, those of the linearised equation are D_zS(p)u₆u₃u₋₂+S(p)(Z₆u₃u₋₂+…) and v'u₇ is absorbed by α₇; this gives
```math
i\partial_tR_7+\partial_x^2R_7-V_0R_7=\big[D_zS(p)+i(\alpha_6^T+\alpha_3^T+\alpha_{-2}^T-\alpha_7^T)S(p)\big]u_6u_3u_{-2},\quad R_7(T)=0,\ R_7(0)\approx0 .
```
With α^T ≈ −α⁰ this is −⟨iR₇(0),ψ⟩ = ⟨⟨𝖠u₆u₃u₋₂,Sψ⟩⟩, the formula of 7.7 with the signs of (3.11).
*Numerical test (`toy_mainterm.py`).* On 2πℤ, for iu_t+u_xx = |u|^{P−1}u with P = 5 and 7, I computed the exact derivative ∂³Z/∂ε₆∂ε₃∂ε₋₂ at 0 for u = p+ε₆u₆+ε₃u₃+ε₋₂u₋₂+… (nilpotent algebra, RK4) with a low source for Z, and compared its part near 7M at t = 0 with the solution of the equation above. Relative error: P = 5: 0.0078, 0.0028, 0.0011, 0.0005 for M = 6, 10, 16, 24; P = 7: 0.0143, 0.0052, 0.0020 for M = 6, 10, 16: it decreases like M^{−2}. Without the phases the error stays at 0.05–0.06 (P = 5), with the wrong sign of α₇ at 0.07. So the combination α₆+α₃+α₋₂−α₇ is right. (Evidence, not proof.)

---

## 8. Numerical tests (evidence only; scripts and logs in `checks/non-degeneracy-3`)
* `map_check.py` (exact): the map of Step 2, its determinant, the windows, and the phases of the 8 sign patterns of 7.5: 0 for the resonant one and 8, −24, 176, 6, 38, −162, 350 (times M²) for the others, as in the text.
* `identity_82.py`: 8M·Σ_{k,l}|b(φ_k,φ_l)|²/‖G‖² = 1.000±0.004 for M = 40, 60, 80: identity (\*) and (8.2) with the exact constant.
* `step3_test.py`, `step3_spread.py`: direct simulation of the random matrix b for M = 30–80, W = M/5: ‖b‖\_{HS}/𝖧, ‖b‖\_{S₁}/((MW)^{1/2}𝖧), κ_BM⁴/a² and the number of singular values ≥ x𝖧(MW)^{−1/2} divided by MW (0.05 for x = 0.1; 0.10–0.18 for x = 0.03) are constant in M.
* `lemma91.py`: Monte Carlo for Lemma 9.1 (random quadratic maps; products of Chebyshev polynomials of degree 3, 5, 9): the bound holds with C ≤ 0.35.
* `params2.py`: see Section 4. `params3.py`: see Section 10. `toy_mainterm.py`: see Section 7.

---

## 9. The list of 14 places in the box of v2, as far as my part is concerned
6 (cells): the representative truth depends on 𝔮, ρ, 𝔫 only; the count needs 7b < 8b and 2c < c₁−8b; nothing else has to be put into the net (times between the 𝗍_j are covered by the free evolution of the low modes and (2.6)). No objection.
7 (Lemma 5.1): the sup norm M^{2c₃} is raised to the power p−1 at most and multiplied by r_B = M^{−½+2c₃}: 2c₃(p−1)−½ < −⅖. No objection.
12 ((8.2)): confirmed twice, see 5.4 and Section 6.
13 (Lemma 9.1): D₀ depends on p, c₃ only; ς√r₀/ε₀ ≥ M^{c₃−4c₁−c−Cc''}. Confirmed.
14 (Section 10): the list contains every place where the size of N matters; it is not literally complete (F10). Own comparison with [C].

---

## 10. The author's corrections to v2

The list of the author, state with 109 corrections, 89423 bytes, sha256 `a3356ba19e0dcb420e1db9ad34352cc0ea8790c255d25143da346d891ebffc18` (before that I had read the states `5d8514aa…`, `01e0bc55…`, `589eb2ad…` with 74, 75, 105 corrections; later states I have not seen). The verdict in Section 1 is the one for v2 *without* these corrections. By program: each old text occurs exactly once in v2, the places do not overlap, and v2 with the 109 corrections is identical with the author's working file (158555 bytes, sha256 `9cb357facec1a4ac1aa6bfc4800432d7dbee64d392c2f2422add1d3f2be9bb20`).

*In my part:*

| no. | place | my result |
|---|---|---|
| 37 | 4.1, definition of a truth | = F1. Correct. |
| 10, 38 | 1.3, Lemma 4.1 | = F3, another repair. E‖u(0)‖^r ≤ (CrL)^{r/2} and L ≤ θ^{1+1/64} give P(‖u(0)‖ > θ) ≤ C_Bθ^{−B}; ‖G₁+G₃‖ ≤ 1, so ‖ρ‖ ≤ 2θ, and the tails of φ̂_k above θ/2 are ≤ θ^{−B}. Correct. |
| 65 | Lemma 4.1 | γ((4.2)) ≥ ½. Correct. |
| 39 | after (4.6) | = F2 (√5 ≤ 5). Correct. |
| 36 (with 7, 8, 12–14) | (4.2) for all \|s\| ≤ θ | = F12 (b). Correct: S(s) does not change the ℓ¹ norm of the Fourier coefficients, so \|S(s)φ_k\| ≤ CM^{−1/2} and Σ_k\|S(s)φ_k\|² ≤ C·MW·M^{−1} for all s. |
| 58–60, 103 | Section 8, Steps 1, 2 | = F11. Correct. In 59 β is also continued by v' = 0 outside of [0,T]. In 60 the error M^{−3/2}n₁^{1/2} is ≪ a² = M^{−1−c}. |
| 104 | Section 9 | From D𝖥 to D𝖥₀: the difference is ≤ CδM^{−11} ≪ δM^{−1}s. Correct (I had used it in 5.5, "Taylor error"). |
| 66 | (5.4) | = F12 (a). Correct. |
| 19 | 3.1 | = F5. Correct: ∫\|z\|^{−1/2−s}(1+N\|z\|)^{−2}dz ≤ C/(½−s) for s < ½, N ≥ 1. |
| 75 | Theorem 3 | = F6. Correct. |
| 70–73, 105, 109 | Section 10 | = F10. Correct. In 71: Lemma 1.2 with 𝔩^{1/2} in place of 𝔩 is true since 𝔩 ≫ log θ. In 73: modes ≥ 4Θ contribute Σ_λλ^{−1/2+κ} ≤ CΘ^{−1/2+κ}. 105: 𝔮 ≥ 1 in place of 𝔮 > 1, harmless. 109 (rate exp(−c(log L)^{1/5}) in the two remarks of [C] on rates, not used): correct, it is the size of the second sum in item 5. |
| 106, 107 | Section 0 | 106: C_p in ≲₊ may depend on c₁ in a few places: allowed, since c'' is chosen after c₁. 107: only a comment in the list of the 14 places; nothing depends on it, and I did not check the remark of the fourth auditor which it quotes. |
| 74 | Section 11, literature | not checked. |

**With these corrections all findings of Section 2 except the cosmetic F4 are settled.** For the corrected text (sha256 `9cb357fa…`) I would write VALID for Sections 0, 4, 5, 8, 9, 10, given the inputs named in the table of Section 1.

*Outside of my part.* This is a second opinion and not an audit of these sections: I went through every changed step in power counting; the exponents of 47, 50, 51, 54–57, 83, 84, 95, 96, 98, 102, 104 also by program (`params3.py`).

| nos. | my result |
|---|---|
| 1–4 (Remark 2.1a (i), (T2), Lemma 6.2 (b)) | They repair an argument that was really wrong in v2: the Remark claims that ∂_t^nR, n ≥ 2, is bounded by powers of M^{−2c''}Ω, but ∂_tP_y𝒩(u) contains products of waves of much higher frequency. **I had read this Remark and had not seen the error.** The new argument is correct: only the free part is differentiated repeatedly, the nonlinear part is used once and gives a part ≤ CΩ^{−1}𝖻 with time frequencies ≥ cΩ. It is used only in Lemma 6.2 (b) and only for j₀ ≤ 1, where Λ₆^{−1}(Ω^{−1/2}+Ω^{−1})𝖻 ≲₊ Λ₆^{−3/2} with 𝖻 = Cj₀^{1/2}𝔩, Ω = cj₀Λ₆. All other uses of high modulations in [N] ((1.1), (3.9), (h3), 7.2 (d), 7.6, Section 8) need one time derivative only; I went through them. |
| 5–9, 11–18, 61–63, 76–79, 108 (Sections 1, 2) | Correct. E.g. 11: Ω^{1/4}M^{3/4}Ω^{−1/2+2ε} ≤ 1 for Ω ≥ M^{10}; 15: E\|Πu−P♭u\|² ≤ CΛ₆^{−1}, and Λ₆^{−1/2} ≤ Ck^{−1/4}; 16: y > 8p(cgj₀)^{1/2} implies j₀ ≥ y/8, hence j₀ ≥ p²cg and y ≥ cg; 17: the commutator is (M/R)R^{1/2}aM^{−1/4}; 76, 77: ∫(\|ϱ_Ω\|+Ω\|ϱ'_Ω\|)(1+\|t\|)dt ≤ C; 108: no later place refers to (T4) or to Lemma 1.1 (c). |
| 20–35, 64, 80–82 (Section 3) | Correct. The order Z → t₀ on the grid → Λ₆ (from (3.3) only) → V♭, phases → Q has no circle. |
| 40–45, 67–69, 83, 84, 101, 102 (Section 6) | Correct. 45: Σ jumps² ≤ Cn₁^{−6}‖𝖮H‖², so ‖Q_{>Ω}ζ_𝖫‖ ≤ C(Ω^{−1}+Ω^{−1/2}n₁^{−3})‖𝖮H‖ for Ω ≥ n₁⁷. 84 repairs a wrong step of v2 (one wave was used for two gains in 6.5 (E)), which I had not noticed; without the second gain one still has Λ₆^{−1}(j_*Λ₆)^{−1/2} = M^{−3+3c₁/2} ≤ M^{−3+4c₁}. 69 (new form): for κ ≤ 16M₊ the bound is Λ₆^{−3/2} ≤ M^{−3+3c₁}. Remark on 42: the constant C' there depends on B, hence on c₁; harmless (no. 106). |
| 46–57, 85–100 (Section 7) | Correct. 47–53 repair a real inconsistency: with the entries of v2 for ω in 𝗌_k (op: M^{−1/2+c₅}n₁^{−1}; HS: M^{−1/2+2c₅}) the table of 7.2 is not stable under the small transitions between 𝗌_k, k ~ M₋, and 𝖭∖U₇, which cost only M^{−1/4}. With the new entries it is, in all rows. **I had not noticed this either.** The new entries are at most twice the old ones, so 7.5–7.7, 𝖡₀ and the error bound are not affected. 91 and 94 are needed, too: the parts of ẽ, ΔZ and d which come from Φ are not localised near x_Q, so the resolvent must be used in a norm with all radii R; the new argument is correct (a transition λ → λ' loses at most (λ/M)^{1/2}, and (λλ')^{−1/2}(λ/M)^{1/2} = (Mλ')^{−1/2}). 96: (2.2) gives nothing for the frequencies ~M of d, but Λ₆^{−1} ≤ M^{−7/4} is enough. Remark on 56: "exactly one wave with y² ≥ c'jM" is treated correctly for jM ≥ n₁³; for smaller j such a wave could be balanced by ΔZ_𝖫 itself, but there the trivial bound j^{1/2}aM^{c₅}n₁^{−7/2} is enough. |

The input of my part from Sections 6 and 7 is only the number M^{−3+4c₁} in Proposition 6.1 and the form 𝖡₀ with an error M^{−c/40}𝖧; Section 9 has the room M^{c₃−4c₁−c} for the first one.

---

## 11. What I did not verify myself
* Sections 1, 2, 3, 6, 7 are not my part. I re-derived what is used in Sections 4, 8, 9: (T1), (T3) for P_I, (h1), (2.2) as used, 3.1–3.2, (3.8), (3.10)–(3.12), Lemma 3.5; and I went twice through 6.2–6.5 and 7.1–7.7 in power counting, looking for a term of the order M^{−3+4c₁} resp. 𝖧 that is not in the lists. I found none. In this reading I noticed two of the points that the author has corrected (op(A) ≲₊ M^{−1} in 7.1 (A) does not follow from Lemma 2.2 as stated, no. 47; in 6.2 (b) the third big wave is only ≥ cΛ₆ with a smaller constant, no. 43), but **not** the error in Remark 2.1a (i), **not** the unstable entries in the table of 7.2, **not** the missing localisation of the parts which come from Φ (no. 91) and **not** the wrong step in 6.5 (E) (no. 84). So my second opinion on Sections 6 and 7 should not be given much weight, and I do not claim an audit of Propositions 6.1 and 7.1: **Proposition 4.2 is VALID only if they are.**
* [C] was read completely, and compared with Section 10 place by place; its statements are taken for granted. The list of corrections to [C] was only looked at (no. 10 there is F5; no. 1, (T4) only at the time 0, has no influence on Section 10 of [N]).
* Quoted theorems: Brascamp–Lieb (moments), Gaussian concentration for Lipschitz functions, Weyl's inequality, Cauchy–Binet, Bezout for isolated zeros, area formula, Wick's formula: their hypotheses are satisfied where they are applied.
* I have not read other reports. (The author's list of corrections and a message of the author, both read after this report had been stored, quote a few points of the first and the fourth auditor.)
