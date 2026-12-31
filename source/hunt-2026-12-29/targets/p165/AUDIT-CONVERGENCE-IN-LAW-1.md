*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-CONVERGENCE-IN-LAW-CONDITIONAL.md` (Sections 0, 1, 2 and 6). The auditor found no gap and no wrong step. His ten findings (a wrong index, missing references, half-sentences that were missing in two proofs, and sentences that were too strong or could be misread) are corrected in the published versions of the two notes. In Section 4 he derives the estimate (2.3) again in another way. Numbers of lines refer to the audited version; there Sections 0 to 7 began at the lines 9, 47, 111, 147, 197, 300, 326, 371. The programs are in `checks/convergence-in-law-1`. sha256 of the original report: d905e6151724f27bd485bee167ff592750bee1620266ee3c47386f2e230bf236.*

# First audit of [C] = `NOTE-CONVERGENCE-IN-LAW-CONDITIONAL.md` (P165)

Part: Sections 0, 1, 2 and 6 of [C], and items 1 to 5 of Section 10 (another choice of the number N) of the second text [N] = `NOTE-NON-DEGENERACY-ODD-POWERS.md`; this section is in the file `NOTE-NON-DEGENERACY-ODD-POWERS-3.md`.

31 December 2026. The auditor is an AI agent. No other audit was read.

Objects (hashes checked): [C], 68185 bytes, sha256 df7455f0…; Sections 10 and 11 of [N] as a separate file, 4807 bytes, sha256 e74f60e5… (the same words as in the audited version of [N]); `RESULT.md`, 58111 bytes, sha256 5351c048…. "l. n" means line n of the file [C].

## 1. Result

**My part as a whole: VALID WITH MINOR FIXES.** I found no gap and no wrong step in a proof. The findings are a wrong index, missing references, half-sentences that are missing in two proofs (the repairs are complete), and sentences that are too strong or can be misread. None of them changes a statement that is used later.

| Statement | Verdict |
|---|---|
| Section 0: (S_θ) as the equation of H_θ, invariance of μ_{θ,L}, F_θ convex and even, V_0 | VALID |
| Section 0: (N\*) well defined and measurable | VALID |
| Section 0: "growth ≤ θ^{σ/4} implies (N\*)" | VALID WITH MINOR FIXES (finding 3) |
| Theorem 1: its deduction from Proposition 8 and the lemmas of Section 6 | VALID (Proposition 8 belongs to the second audit) |
| (1.1) to (1.4) | VALID |
| Lemma 1, with (1.5) to (1.12) | VALID WITH MINOR FIXES (findings 1, 4, 5) |
| (1.13) to (1.16) | VALID WITH MINOR FIXES (finding 6) |
| Lemma 2 (a), (b), (c), (d), with (2.1) to (2.3) | VALID |
| Lemma 9 (a), (b) | VALID |
| Lemma 10 | VALID WITH MINOR FIXES (finding 7) |
| Lemma 11 | VALID |
| 6.4, (6.1), end of the proof of Theorem 1 | VALID |
| Remarks (i) and (iii) of 6.4 | VALID |
| Remark (ii) of 6.4 | VALID WITH MINOR FIXES (finding 8) |
| Section 7 | VALID WITH MINOR FIXES (findings 2, 9) |
| Items 1 to 5 of the other choice of N | VALID WITH MINOR FIXES (finding 10) |

Sections 3 to 5 I read once, as asked, and re-derived (3.1) to (3.12), Lemmas 6 and 7 and the arithmetic of Proposition 8 on the way. I saw no error, but this is not a verdict on them.

## 2. Findings

**1. l. 70, proof of Lemma 1 (a). Trivial.** "the coefficients (u_n)\_{|n| ≤ 4θ}". P_λ with λ ≤ 4θ lives on |k| ≤ 8θ, and part (e) uses the modes ≤ 8θ. *Correct:* "(u_n)\_{|n| ≤ 8θ}".

**2. l. 4 and l. 375. Wording, but it should be changed before publication.** "(N\*) is not proved here for p > 6" and "Not proved: the hypothesis (N\*) for any p ≥ 7". In [C] the condition (N\*) is not proved for any p, also not for p = 3 and 5. A reader can think that [C] contains a proof for p ≤ 6. *Correct:* "(N\*) is not proved in this text for any p" (l. 4) and "**Not proved in this text:** the hypothesis (N\*), for any p" (l. 375).

**3. l. 33, growth remark. Minor.** The statement is true, but the norm is not named and the count is missing. *Text:* "If all propagators S(t,s) of (0.1), s, t ∈ [0,T], have norm ≤ θ^{σ/4} on L²(T_L), then (N\*) holds for large θ. Indeed, with d_i = P(Z_Y(t_i^-) − Z_Y(t_i^+)) one has Z_Y(t_j^-) = Σ_{i≥j} S(t_j,t_i) d_i. So the left side of (N\*) is ≤ θ^{σ/2} J² Σ‖d_i‖², and θ^{σ/2} J² N² ≤ 4T² θ^{σ/2} N^{10} = 4T² θ^σ ≤ θ^{2σ}."

**4. l. 71, (1.5). Minor, missing reference.** (Q3) is only the first inequality of (1.5). The second one is the variance inequality of Brascamp and Lieb, J. Funct. Anal. 22 (1976), 366–389, Theorem 4.1: for a density e^{−Φ} with Φ ∈ C², strictly convex and with a minimum, and G ∈ C¹ with finite variance, Var G ≤ E⟨(D²Φ)^{-1}∇G, ∇G⟩. (I read the statement in an online copy of Lieb's Selecta.) The hypotheses hold: finitely many modes, D²Φ ≥ 1 + D², G smooth of polynomial growth. So (D²Φ)^{-1} ≤ 𝒞. *Add this sentence.*

**5. l. 68, Lemma 1. Trivial.** C_B depends on B, p, T and also on σ, through κ (Chebyshev with q ≈ B/κ). This is harmless, because σ is fixed first. *Add "C_B depends on B, p, T, σ".*

**6. l. 101 to 107. Trivial.** (1.14) is stated for 1 ≤ M ≤ θ^{1/2}, but the proof of (1.13) uses it with M = λ/(8p) for all λ. (1.14) is true for all M > 0. *Text:* "all M > 0 in (1.14), and 1 ≤ M ≤ θ^{1/2} in (1.15), (1.16)".

**7. l. 341 to 347, Lemma 10. Minor: two half-sentences are missing.**
(i) The bound |k(x)| ≤ Cθ exp(−c|θx|^{1/2}) is used also for θ^{-1}∂_x of the kernel of m(D/4θ). Section 0 assumes the decay only for the inverse Fourier transform m̌, not for its derivative. *Repair, complete:* in Section 0 take m in a Gevrey class of order between 1 and 2 and write "|∂_x^j m̌(x)| ≤ C_j exp(−c|x|^{1/2})". Such m exist; the existence of m is not mentioned in the text either.
(ii) The bound |v(0,x)| ≤ Cθ^κ exp(−c(θL)^{1/2}) and the estimate for |x| ≥ L/2 use the sup norms of the full functions u(0), ũ(0), not only of their modes ≤ 8θ. *Repair, complete:* add "by (T1) and its extension to all dyadic λ ≥ 4θ, see part (d) of the proof of Proposition 8". The text refers to it only in the last line of the proof.

**8. l. 367, Remark (ii) of 6.4. Minor: stronger than what is written.** For periods L that are not powers of 2, Lemma 10 is indeed the same. But (0.3) must then be assumed for these L, and Lemma 0, (Q1), (Q2), (Q4) are needed for them. Lemma 0 of `RESULT.md` is stated for L ∈ 2^{ℕ_0}, and Bringmann and Staffilani introduce the measures and the solutions for these L. *Text:* "The restriction to L ∈ 2^{ℕ_0} is not essential: Lemma 10 holds in the same way for periods L and L'' ∈ [L,2L]. For other periods one has to assume (0.3) for them, and one needs Lemma 0, (Q1), (Q2), (Q4) for them."

**9. Section 7 and the introduction. Wording.**
(a) l. 379: "For convergence in probability one needs that the linearised flow does not amplify …". This is what the known proofs need, not a proved necessity. *Text:* "The known proofs of convergence in probability need …".
(b) l. 377: "it is smaller by a fixed power of the cut-off at both ends". At t = 0 the failure of (N\*) controls only the modes |n| ≤ K. The modes > K are small as well, but by Lemma 2 (b), (d), for u with (T1): their L² norm is ≤ K^{−1/2+κ} N θ^{C_pκ}, a smaller power of θ than J^{−1/2}. *Add this half-sentence.*
(c) l. 375: the name of the cited file is not the public one. Correct: `RESULT-LARGER-P.md`.
(d) l. 381: the infinite-volume measure is not due to Bringmann and Staffilani alone; Bourgain (2000) already works with it. Better: "quoted from Bringmann and Staffilani".
(e) l. 41 and the title of Section 2: "does not grow" means "grows at most by the small power N θ^{C_pκ}" (Lemma 2).
(f) The status lines (l. 3 to 5, l. 373) must be updated when the text is published.

**10. Items 1 to 5 of the other choice of N. Minor.** The conclusion is correct, but the sentence "the choice N = θ^ν is used in the following places only" is not exact, and three definitions should be said once. *Text to add:* "J, τ, t_j, ε, P, P_c are defined as before with the new N, and K = θ^σ is unchanged. κ is now *defined* as σ/(2·10⁵p); the relation θ^{C_pκ} ≤ N^{1/50} of [C], Section 0, is no longer true and is replaced by 𝔩^C ≤ N^{1/100}. (H1) of Section 4 is taken with the new (T1), so that Lemma 2 can be applied there. N and J enter also in (H1) (‖ξ_j‖ ≤ 6Θ^κ(LN)^{1/2}), in the norm of ∇_h log ρ̃ in 4.4, through ε = N^{-1} in (3.6) and (3.10), and in the growth remark of Section 0. Only N, J ≤ Θ^σ and J²N² ≤ CΘ^σ are used there. The rate in Remark (a) of Section 0 and in Remark (iii) of 6.4 becomes exp(−c(log L)^{1/5})."

## 3. What was re-derived

**(a) Section 0.** With ⟨g,h⟩ = Re∫g h̄ and f_θ = 2∂_{z̄}F_θ one gets ∇H_θ(u) = −u_xx + V_0(1−Π_θ²)u + Π_θ f_θ(Π_θu), so (S_θ) has the signs and factors as written. E|ζ|² = 4s_θ is the variance that Π_θ removes from φ(0) on the line (under g_L, E|u_n|² = 2⟨n⟩^{-2}); that it is not exactly the value for the circle does no harm, because only e^L_θ − e_θ enters in the proofs. F_θ is a mean of translates of the convex even function F, hence convex and even; it is radial, so ‖u‖ is conserved. The density of μ_{θ,L} is exp(−H_θ − ½‖u‖²) on each finite set of modes, so Liouville's theorem gives the invariance. m(±1) = 0, so the modes |n| ≥ θ decouple. V_0 is defined by μ alone. (N\*) compares two real quadratic forms on the finite-dimensional space (ran P)^J, with coefficients that are continuous in u(0). So the set of the u(0) with (N\*) is closed. (N\*) is not contradictory: for u = 0 the propagators are isometries, and it holds by finding 3.

**(b) Section 1.**
- ∂_θ s_θ = −½e_θ, ∂_θF_θ = −e_θV_θ, ∂_θV_θ = −2e_θ∂_z∂_{z̄}V_θ, and (1.1) to (1.4), all as written.
- (1.6): the step q → 2q uses |G|^q, Hölder and Young. C_q depends only on q. It is applied only to real functionals (P_{≤θ^{-1/3}}V_θ(w)(x) and 𝒬_θ); the complex quantities Γ_R are treated by (1.9).
- (1.9): (1.10) follows from ∂_{u_n}𝒱 = ½ h̄_n. The derivative of R(w)(x) gives e^L_θ ∂_zR(w)(x). The derivatives of X̄ and X give B_1 and B_2 with the factors q and q−1, the numbers c_1, c_2 and the indices n, −n exactly as written. Poisson summation: e^L_θ − e_θ is the sum over j ≠ 0 of the inverse Fourier transform of c_1 at 2πLj, which is O(θ^{-2}(θL)^{-B}); L ≥ 1 is enough. Sizes: B_1, B_2 = O(θ^{-5})‖ψ‖²_{L²}, third term O(θ^{-4})‖ψ‖_{L¹}. This gives (1.9), (1.11), (1.12), with constants that do not depend on L.
- Part (d): the formula for Ξ' is correct. The first term is O(θ^{-5/2}), the second is O(L^{1/2}θ^{-5/2}), and the integral from θ to ∞ is O(L^{1/2}θ^{-3/2}) for every L ≥ 1, so in particular for L ≤ θ^{1+1/64}. The limit θ → ∞ at fixed L is dominated convergence (F_θ ≥ 0) with uniform moments. In the trace formula the kernels of e^{−𝖧/2} and Ve^{−𝖧/2} are bounded by the Mehler kernel (times V), and the gap gives the error Ce^{−cL}.
- Part (e): a number of grid points that is a power of θ is enough, because the L² norm of the modes ≤ 8θ is conserved and controls all derivatives by powers of θ.
- (1.13) to (1.16) are correct. In (1.15) all products without the factor w_h have frequencies ≤ θ/16 and are killed by P_hi.

**(c) Section 2.**
- (2.1): W is periodic, so the commutator is an integral over ℝ with the factor W(y) − W(x), and Schur's test with the periodised kernel gives the integral over ℝ in (2.1). The δ-part of the kernel drops out. So the constant does not depend on L; the integral is ≤ C N^{s−1/2}/(½−s) ≤ C/κ.
- Energy identity: V_0(1−Π_θ²) and V_θ drop out, Re∫a·conj(−iU ā) = Re∫iŪa², and d𝓑/dt = −i∫Ū_1(Π_θR)² + 𝓑_1 + 𝓑_2. The two main terms cancel.
- With N' = N^{6/5}: ‖U_2‖_∞ ≤ CN^{−3/5}θ^{C_pκ} ≤ N^{−1/2} and ‖∂_tU_1‖_∞N^{−2} ≤ CN^{−1/5}θ^{C_pκ} ≤ N^{−1/10}/4. This gives (2.2), and (2.3) by absorbing T N^{−1/10}sup‖R‖².
- Observed modes: the term τθ^{C_pκ}sup‖v‖ is absorbed because τ ≤ N^{−4}. (b) follows from (a) with the factor CN^{1/2}θ^{C_pκ}.
- (c): d/dt⟨iv,Z⟩ = ⟨g,Z⟩, and there is no jump at t_j because Pv(t_j^+) = 0 and PZ(t_j^-) = 0. The last interval is only shorter, and only τ ≤ N^{−4} is used.
- (d): the conjugate of v(T−t) solves the forward problem along the conjugate of u(T−t), because m is even, V_θ(z̄) = V_θ(z), U_θ(z̄) is the conjugate of U_θ(z), and the grid t_j is symmetric.
- *Is Lemma 2 restricted to special solutions?* No, it holds for every solution u of (S_θ) that satisfies (T1) (with 2θ^κ) at all times. That u solves (S_θ) is used only in (1.16). "θ large" depends on p, T, σ, and no constant depends on L.

**(d) Section 6.**
- Lemma 9 (a): integrate (1.12); the densities with respect to g_L converge with values in [0,1]. (b): the density with respect to the stationary diffusion is c𝖪_{2πL'−2L}(b,a)/(ψ_0(a)ψ_0(b)), with 2πL' − 2L ≥ 4L; the Hilbert-Schmidt bounds are correct.
- Lemma 10: L'^{1/2}θ^{−3/2} ≤ θ^{−127/128} for both periods. Both functions have the period 4πL, so v is well defined on ℝ. W = L/2 ≥ θ for large L and W ≤ θ², so min(|y|,W)/θ ≤ (c/2)(θ|y|)^{1/2} for large θ, and the weight is compatible with the kernels. The loss exp(CTθ^{C_pκ}) is small against exp(−L/(2θ)) = exp(−θ^{1/64}/4), because C_pκ < 1/100 < 1/64.
- Lemma 11: the decomposition of E is correct. (Q1), (Q2) are used with R = 4L' (more than one period), T ≥ 1 and Hölder exponent 1/4 in x, which their hypotheses allow. 2(p−1)/(p+3) < 2 < 3, so the Gronwall factor is smaller than every power of θ.
- 6.4: for L' ∈ {L,2L} and 0 ≤ i < I one has exp((log θ_i)^{1/3}) ≤ L ≤ L' ≤ 2L = θ_\*^{65/64} ≤ θ_i^{65/64}, so (0.3) may be used for both periods. Σ_i(log θ_\* + i log 2)^{−4} ≤ C(log L)^{−3}, whatever the number of blocks is, and Σ_k k^{−3} < ∞. (0.3) is used only at the left ends θ_i of the blocks and for the periods L and 2L. d_BL is a complete metric on the laws on a separable Banach space. Tightness on C([0,T]×ℝ), the continuity of Φ_η, the countable dense set and the law at time t are correct.
- *Order of the constants:* σ_p (from Proposition 8), then σ, then ν and κ, then θ_1(p,T,σ), then L_1(A). Nothing is used before it is chosen. The constant in (6.1) does not depend on A.

**Quoted theorems.** (Q1) to (Q4) agree with Propositions 4.1, 4.2, Lemma 3.9 and Lemma 3.15/Proposition 3.12 of arXiv:2505.22478v2 (22 December 2026), with the same ranges of the parameters, and the hypotheses are satisfied where they are used.

## 4. Second derivation of the most critical steps

**(A) Estimate (2.3) by a normal form instead of an energy correction.** Notation of Section 2 of [C]: R = λ_s(D)(1−P)v, and U_θ(w) = U_1 + U_2 with U_1 = U_θ(w_{≤N'}). Put Q = (1−P)Π_θ, and for functions φ with frequencies > N

B(t)φ = Q ∫_0^∞ e^{−ςD²}( U_1(t) · conj(e^{−ςD²}Π_θφ) ) dς.

B is antilinear, and its multiplier between the input frequency k and the output frequency k' is 1/(k²+k'²). Hence

1. ‖Bφ‖ ≤ ‖U_1‖_∞‖φ‖/(2N²) and ‖(∂_tB)φ‖ ≤ ‖∂_tU_1‖_∞‖φ‖/(2N²);
2. D²Bφ + BD²φ = Q(U_1 conj(Π_θφ)).

The equation for R is R_t = −iD²R + ρ with ρ = −iQ(U_1 conj(Π_θR)) + ρ_1. Here ρ_1 contains −iV_0(1−Π_θ²)R, −iQ(V_θΠ_θR), −iQ(U_2 conj(Π_θR)) and the terms ρ_2 with the commutators, Pv and g. Let S = R + BR. As B(−iD²R) = +iBD²R, property 2 gives

S_t + iD²S = ρ_1 + (∂_tB)R + Bρ,

so the dangerous term has disappeared. In ½ d/dt‖S‖² the operators V_0(1−Π_θ²) and V_θ give zero on S and leave errors ≤ θ^{C_pκ}N^{−2}‖S‖‖R‖. The term with U_2 gives N^{−1/2}, (∂_tB)R gives CN^{−1/5}θ^{C_pκ}, and Bρ gives θ^{C_pκ}N^{−2}(‖R‖+‖ρ_2‖). As ‖S−R‖ ≤ θ^{C_pκ}N^{−2}‖R‖, Gronwall on [0,T] gives (2.3) again. Only the L^∞ norms of U_1, U_2, ∂_tU_1 and the C^{1/2} norms of V_θ, U_θ were used, and L does not appear. The relation with the text is ⟨R,BR⟩ = Re 𝓑, that is E = ½‖S‖² − ½‖BR‖². This confirms the sign of the correction term.

**(B) The size in (1.9) and (1.12).** Under the Gaussian measure alone Γ_R is, up to e^L_θ − e_θ, a divergence (Skorokhod integral) of R(w) in the direction of the modes [θ/2,θ]. The isometry E|δ(F)|² = E‖F‖² + E tr(DF·DF) gives the two sums of B_1, with c_2 and with c_1; the interaction adds the term with h. For 𝒬_θ write w = w_lo + w_hi. The conditional mean of ⟨f_θ(w),w'⟩ given w_lo is e_θ∫V_θ(w_lo) up to smaller terms and cancels −e_θ∫V_θ. What remains, up to a deterministic constant, is ∫(V_θ(w_lo)−V_0)(Re w_hi w̄' − e_θ) and Re∫U_θ w̄_hi w̄'. This is an integral over about Lθ nearly independent cells of length 1/θ, with an integrand of size θ^{−1/2}·θ^{−3/2}. So its size is (Lθ)^{1/2}·θ^{−1}·θ^{−2} = L^{1/2}θ^{−5/2}, as in (1.12). (Part (B) is a heuristic check of the size; the proof is the one in the text.)

## 5. The other choice of N: my own list

N = exp((log Θ)^{1/5}), 𝔩 = exp((log Θ)^{1/6}). I went through all lines of [C] in which N, ν, κ, J, τ, ε or K occur.

**A. Places where a small power θ^{C_pκ} is beaten by a power of N.** Here θ^{C_pκ} must become 𝔩^C, and 𝔩^C ≤ N^{1/100} is enough.
- l. 43: θ^{C_pκ} ≤ N^{1/50}.
- l. 63: (T1); l. 102 to 106: the powers θ^{C_pκ} in (1.13) to (1.16).
- l. 117 to 121: the constants of Lemma 2.
- l. 131: ‖U_2‖ ≤ N^{−1/2}.
- l. 135: |E − ½‖R‖²| ≤ N^{−1}‖R‖², and ‖∂_tU_1‖N^{−2}.
- l. 136: the factor N^{−1/10} in (2.2).
- l. 139: absorption of τθ^{C_pκ}, and the step from (a) to (b).
- l. 307 and 311: the threshold for ξ_j; l. 321 and 322: (5.3).

Items 1, 2 and 4 treat all of them, except the bound of 𝓑 in l. 135, which is trivial (N^{−2}𝔩^C ≤ N^{−1}).

**B. Places where only N, J ≤ Θ^σ, JN ≤ Θ^{2σ} or J²N² ≤ CΘ^σ is used.** A smaller N is only better here.
- l. 24 to 32: definitions; l. 33: growth remark.
- l. 169: (3.4), dimension ≤ CL(K+JN); l. 170 to 186: ε in (3.6) to (3.10).
- l. 201: (H1), ‖ξ_j‖; l. 230 and 231: (4.2).
- l. 258: ‖Pω‖ ≤ CN‖ω^1‖_{H^{−s}}, and J ≲ 1.
- l. 263: norm of ∇_h log ρ̃; l. 280: Lemma 6 on J intervals.
- l. 377: Nθ^{−σ} and J^{−1/2}.

Item 3 names l. 169, 231, 258 and 280, but not l. 170 to 186, 201 and 263.

**C. Places with κ only.** They are unchanged with κ = σ/(2·10⁵p): l. 64 to 66, 99, 126, 231 to 233, 249, 258, 284 to 291, and Lemmas 10 and 11. Lemmas 9, 10, 11 do not contain N.

**D. Error terms.** l. 305, 321, 322, 362: Θ^{−ν/5} becomes N^{−1/5} and Θ^{−ν/4} becomes N^{−1/4}.

**Is N^{−1/100}𝔩^C ≤ 1 used correctly? Yes.** It means (log θ)^{1/30} ≥ 100C. This is true for large θ, because C depends only on p. It is used for CN^{−3/5}𝔩^C ≤ N^{−1/2}, CN^{−1/5}𝔩^C ≤ ½N^{−1/10} and TN^{−4}𝔩^C ≤ N^{−3}. The new (T1) has probability ≥ 1 − C_Bθ^{−B}: by (1.5) the tails are Gaussian, exp(−c𝔩²), and 𝔩² = exp(2(log θ)^{1/6}) is larger than every multiple of log θ. The same holds for ξ_j. The factor log Θ of the sharp projection in (5.3) is ≤ 𝔩.

**Is exp(−(1/5)(log Θ)^{1/5}) summable over the blocks as claimed? Yes.** log θ_i ≥ ½log L and (1/5)(1/2)^{1/5} = 0.174 > 1/10. The number of blocks is ≤ C(log L)³, and (log L)^6 exp(−(log L)^{1/5}/10) is bounded (by a huge constant, which does not matter). The sum over L = 2^k converges as before.

So the conclusion of the items is correct: if (0.3) holds with this N, then (6.1) and Theorem 1 hold. Whether (0.3) holds is the subject of the second text and was not checked here. "Lemma 1.2" of the second text was not available; I used my own argument for the new (T1).

## 6. Remarks (i) to (iii) of 6.4 and Section 7, sentence by sentence

- (i) True, on [0,T−s]: by Lemma 0 and the invariance of μ_L the law of u_L(s+·) is the law of u_L, and this passes to the limit.
- (ii) True only with the additions of finding 8.
- (iii) True. Lemma 10 gives θ_*^{−1/5}, Lemma 11 gives L^{−1}, and the blocks give Σ(θ_i^{−c} + θ_i^{−ν/5}). The same holds for Remark (a) of Section 0.
- Section 7, "Proved here …": true. "(N\*) is implied by such a bound, but it is weaker": true in the sense of finding 3.
- "Not proved …": finding 2. "For p ≤ 6 convergence in probability is proved by another method …": this agrees with Theorem A' of `RESULT-LARGER-P.md` (1 < p ≤ 6), whose proof I did not check; for the file name see finding 9 (c).
- "What (N\*) says": the sizes Nθ^{−σ} and J^{−1/2} and the dimension ≈ LJN are correct. "At both ends": finding 9 (b). The sentences on the mechanism are marked as expectations.
- "Relation to the known obstruction": finding 9 (a). The last sentence, that for the law the amplification alone is harmless, is an acceptable interpretation of Theorem 1.
- "What is due to others": finding 9 (d).

## 7. Literature

**I found no paper of the last two years that proves convergence or uniqueness, in law or in a stronger sense, of the infinite-volume Gibbs dynamics of the one-dimensional defocusing NLS for a power above 5.** A search of this kind can miss a paper.

*Searched on 31 December 2026:* arXiv API, about 45 queries (combinations of Gibbs, invariant measure, infinite volume, real line, thermodynamic limit, uniqueness, KMS, random data, septic with Schrödinger, NLS, dispersive; authors Bringmann and Staffilani); zbMATH Open, 6 queries for 2024 to 2026 (2 of them returned an error); Crossref, 1 query from 2025 on; Hexagon, about 25 queries ("Gibbs measure": 29 works, by their titles statistical mechanics and probability; "nonlinear Schrödinger": 2 works, both on the deterministic cubic equation on the square torus); 4 general web searches. OpenAlex (daily limit) and MathSciNet were not used.

*Closest results:*
- B. Bringmann, G. Staffilani, arXiv:2505.22478, v1 28 May 2025, v2 22 December 2026: 3 ≤ p ≤ 5. After (1.12) of v2: "At present, we know of neither a proof nor an obstruction beyond this threshold."
- N. Barashkov, P. Laarne, arXiv:2211.16111v5 (13 January 2026), Theorem 1.2: the cubic equation on the plane; existence of a solution whose law at each time is the Gibbs measure. They write that they are not able to comment on the uniqueness.
- Z. Lee, X. Yu, arXiv:2407.07234v2 (2 November 2026; abstract only): the septic equation on the line for deterministic data in H^s, s > 39/89; no Gibbs measure.
- F. Klaus, arXiv:2609.29147v2 (17 October 2026; abstract only): the defocusing cubic equation on the line for deterministic data without decay, in M^{∞,1}.
- J. Forlano, F. Höfer, L. Tolomeo, arXiv:2612.22922v1 (abstract only): infinite-volume limits of focusing Gibbs measures.

## 8. Numerical checks (evidence, not proof; the programs are in `checks/convergence-in-law-1`)

- `check_sec1.py`: (1.1) to (1.4) and ∂_θs_θ against finite differences for p = 3, 5, 7, L = 1, 2: 7 to 9 digits. The whole integration by parts with e^L_θ, B_1, B_2 and h, for q = 1, 2 and several polynomials R: relative errors 10^{−13} to 10^{−6}. e^L_θ − e_θ at L = 1: 4·10^{−4} for θ = 8 and 10^{−15} for θ = 128.
- `check_scaling.py` (Monte Carlo for μ_{θ,L}): the standard deviation of 𝒬_θ times θ^{5/2}L^{−1/2} is 4.6 to 6.5 for p = 3 and 10.7 to 19.8 for p = 5, for θ = 8 to 64. It is almost the same for L = 1 and L = 4.
- `check_sec2.py`: dE/dt with 𝓑 and all signs agrees with finite differences for p = 3, 5, 7 and s = 0, 0.3, 0.4, 0.45. The commutator norm in (2.1) is the same for L = 1 and L = 2.
- `check_flow.py`: (S_θ) as written conserves ‖u‖ and H_θ. The duality of Lemma 2 (c) with a shorter last interval: 9 digits. The derivative of C_j in the hidden data, from the nonlinear flow with jumps, agrees with the expression with Z_Y from (0.2) and (3.6) to 8 digits for p = 3, 5, 7. So (N\*) is the statement ℒℒ\* ≥ θ^{−2σ}.
- `check_flow.py`, Lemma 2: largest L² norm over [0,1] of the linearised flow, without observation and with the modes ≤ N set to 0 at the times t_j (samples of μ_{θ,L}):

| p, θ, L (samples) | free | N = 2 | N = 4 | N = 8 |
|---|---|---|---|---|
| 3, 16, 1 (3) | 1.8 to 2.6 | 1.2 to 1.4 | 1.1 to 1.2 | 1.0 |
| 5, 16, 1 (3) | 3.3 to 6.3 | 1.9 to 2.4 | 1.3 to 1.8 | 1.1 to 1.2 |
| 7, 16, 1 (3) | 8.0 to 9.2 | 3.4 to 4.6 | 2.6 to 2.7 | 1.2 to 1.5 |
| 7, 16, 2 (3) | 6.4 to 10.2 | 3.0 to 4.8 | 2.1 to 2.8 | 1.2 to 1.3 |
| 7, 32, 1 (first sample, sup\|u\| = 2.05) | 20.9 | 12.7 | 11.5 | 3.7 |
| 7, 32, 1 (two more samples) | 4.7 and 5.4 | 2.0 and 2.5 | 1.6 and 2.2 | 1.3 and 1.5 |

  The norms in H^s and H^{−s}, s = 0.45, and the backward problem behave in the same way. The growth disappears as N increases, as Lemma 2 says, and no dependence on L is visible. In the first sample with θ = 32 the maximum of |U_θ| is about 220, larger than N² = 64, so N = 8 is not yet in the range of the lemma.

## 9. What was not checked

Sections 3 to 5 beyond one careful reading; the hypothesis (0.3) and the other sections of the second text [N]; the proofs in the cited papers; `RESULT-LARGER-P.md`. Lemma 0 of `RESULT.md` was read and used as a quoted, audited statement.
