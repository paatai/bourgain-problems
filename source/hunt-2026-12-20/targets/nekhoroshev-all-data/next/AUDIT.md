# P191, continuation: stability of all small data beyond every power of 1/ε if and only if φ is affine. Hostile audit

Hostile referee, working alone, 22 December 2026. **Final version, 17:05 UTC** (first verdict 16:38 UTC). Section 8 (19:13 UTC) is new: the printed note and the changed lines of the first paper. AI-generated, like the audited text. No human has checked either.

Audited text: `frozen/CONSTRUCTOR-frozen-1528.md`, sha256 `1ccd5ebe14231bb8ee3c12f7607c2337c36a80ddaaddf431c26588c9ffdd9a75` (checked). Numbers in brackets are those of this text. [M] = A. Maspero, Nonlinearity 31 (2018), 1981-2030, arXiv:1707.01668.

## Verdict

**VALID WITH MINOR FIXES.** I found no gap and no error in the statements or in the proofs. All fixes concern the text around the theorems.

The most serious points:

1. *Too much is called new.* (B3) is an easy variant of Grébert and Thomann and must not be on the list of new results. (B1) is an easy consequence of [M]. New are only (B2) for q ≥ 3 and with it the "only if" part of the equivalence in the case φ''(0) = 0.
2. *One black box carries everything:* [M], Theorems 1.1 and 1.2. I compared the use with the printed theorems, and it is correct (steps 4 to 9). Its consequence, a cubic part that depends only on the actions, I tested without [M] in the degrees 6, 8 and 10 on finite sets of modes (section 4, item 6). All results agree with it. The black box can also be made smaller: Theorem 1.2 of [M], the case p = 1, is not needed (section 6, item 7). Then the result rests only on analytic Birkhoff coordinates near 0 in L² and H¹. This theorem has two different proofs in print (Grébert and Kappeler 2014; [M], Theorem 1.1).
3. *One sentence in the paragraph "Idea" (section 0) is wrong for q = 3 and 4.* It is not used in the proof. It says that the normal form of the cubic term contains resonant couplings which are larger than ρ^{2q}. In the usual normal form the couplings of degree 6 and 8 vanish. The first ones that do not vanish have degree 10, with the formal size ρ^8. So the sentence is right only for q ≥ 5. (In my first message I called it simply false. That was too strong.)
4. *Scope.* (A), (B1) and the Corollary are for p = 1 only. (B2), (B3) are for periodic data only, not for odd or even data if q ≥ 3. The statements are about all data in one fixed Gevrey or analytic norm. For φ'(0) ≠ 0 the exponent 2q is reached only up to δ. Public texts must say this.

**Label:** P191 stays *partial progress*. **Novelty:** see section 5.

## 1. Claim as stated

(NLS) i u_t + u_xx = φ(|u|²)u on R/2πZ, φ real-valued and real analytic near 0, ‖u‖_{a,s,p} = ‖(e^{a|n|^s} u_n)‖_{ℓ^p}, a > 0, 0 < s ≤ 1. If φ is not affine near 0, q ≥ 2 is the least j ≥ 2 with φ^{(j)}(0) ≠ 0.

- **(A)** φ affine: for every A > 1 there is ε_0(φ, A) such that ‖u_0‖_{a,s,1} ≤ ε ≤ ε_0 implies ‖u(t)‖_{a,s,1} ≤ Aε for all t.
- **(B1)** φ not affine: ‖u_0‖_{a,s,1} ≤ ε implies ‖u(t)‖_{a,s,1} ≤ Aε for |t| ≤ c ε^{-2q}; c and ε_0 depend only on φ and A.
- **(B2)** φ not affine: for all a, s, ϑ ∈ (0,1), B > 0, δ > 0 and all small ε some trigonometric polynomial with ‖u_0‖_{a,s,1} ≤ ε has a solution with ‖u(T)‖_{ϑa,s,∞} ≥ ε^{-B} at a time T ≤ ε^{-2q-δ}, while Σ|u_n(t)| ≤ ε on [0,T].
- **(B3)** if in addition φ'(0) = 0: growth to Aε in the norm ‖·‖_{ϑa,s,∞} at a time T ≤ C ε^{-2q}.
- **Corollary.** With T_φ(ε) = the stability time of all data for ‖·‖_{a,s,1} and the factor 2: T_φ(ε) = ∞ for small ε if φ is affine; c ε^{-2q} ≤ T_φ(ε) ≤ ε^{-2q-δ} if not (≤ C ε^{-2q} if φ'(0) = 0). "All small data are stable beyond every power of 1/ε if and only if φ is affine near 0."

## 2. Does it answer the sheet's question?

| | Sheet P191 | Claim |
|---|---|---|
| Statement | "Bourgain's conjectured optimal Nekhoroshev-type stability time", exp(α\|log ε\|²/log\|log ε\|) | not touched: nothing on most data, nothing on whether this time is reached or optimal |
| Item (3) of "What remains" | "all (not "most") data for equations without parameters"; "for the NLS on the circle with φ''(0) ≠ 0 the answer is no in Gevrey and analytic norms, see "Our progress"" | the condition φ''(0) ≠ 0 is replaced by "φ is not affine", and this is necessary and sufficient for the norms ‖·‖_{a,s,1} |
| "What stays open" | "The case that φ''(0) = 0 and φ is not affine." | answered for periodic data. Not for odd or even data (Dirichlet, Neumann) |
| Also open on the sheet | nonlocal equations; Sobolev norms for φ'(0) ≠ 0; solutions measured in a much weaker norm | not touched |

So the claim closes one line of the list "What stays open", completely for periodic data and these norms. It does not change the status of the sheet: **partial progress**.

## 3. Step-by-step check

Every formula was derived again by hand. The whole proof was read three times, the last time after the first verdict.

**Section 1**

1. *1.1-1.3, local theory.* OK. The linear group is isometric in ℓ^1_w, the Lipschitz constant on {‖U‖_w ≤ r_φ} comes from Σ|φ_j| r^{2j} and does not depend on w ∈ 𝒲 and k. The bound with (2j+1)² for w^♯ is right (Cauchy-Schwarz), so solutions with data in ℓ^1_{w^♯} are C^1 into ℓ^1.
2. *1.4, sign of (1.2).* OK. σ(X_F, ζ') = Σ(∂F/∂ξ_n ξ'_n + ∂F/∂η_n η'_n) with X_F = (-i∂_η F, i∂_ξ F). For real pairs σ is Maspero's ω_0, that is 2 Re Σ iξ^1_j conj ξ^2_j.
3. *Lemma 1.* OK. The polarisation constant is d^d/d! ≤ e^d. A monomial has one charge and one momentum, so F̃_d(β_1..β_d) has at most one non-zero component in all, and w_{±n} ≤ Π w_{n_i} (weights symmetric, submultiplicative). This is the point that makes all later constants independent of a and s. It is right.

**Section 2 (black box and what is derived from it)**

4. *Is [M] used as printed?* OK. Theorem 1.1: Φ: B²_r(ρ_0) → ℓ²_r is real analytic, canonical, dΦ(0) = 1; (iv) on B²_r(ρ_1) ∩ ℓ^{2,1}_r the Hamiltonian, the mass and the momentum are functions of the actions, mass = ΣI_j. Theorem 1.2: "With ρ_0 as in Theorem 1.1, ∀ 1 ≤ p ≤ 2, s, a ≥ 0, the map Φ-1 of Theorem 1.1 restricts to a majorant analytic map B^{p,s,a}(ρ_0) → ℓ_c^{p,s,a}", with the bound Cρ³ on complex balls, "The same is true for Φ^{-1}-1". So p = 1, s = 0 and a = 0 are allowed, and a = 1 as well. The claim uses only (p,s,a) = (1,0,0) and (1,0,1); all other weights come from Lemma 1. (Even these two cases follow from Theorem 1.1 with p = 2, see section 6, item 7. So the part of [M] that is used for p = 1 is checked independently of the proof of Theorem 1.2.)
5. *Normalisation.* OK. [M] has iφ_t = -φ_xx + 2|φ|²φ on R/Z. In Fourier variables H_NLS = 4π²Σj²ξ_jη_j + Σξηξη, and H^c(ζ) = (4π²κ²)^{-1}H_NLS(κζ) needs κ²/(4π²) = λ/2, that is κ = π√(2λ). The conjugation ζ ↦ κ^{-1}Φ^M(κζ) is again canonical.
6. *Momentum and the factor 2π.* OK. The printed formula in [M] (P = Σ jI_j) lacks the factor 2π; with P = ∫φ̄ i∂_xφ one gets 2πΣ j|ξ_j|². The claim says so, and its second argument (integer frequencies of a periodic flow, constant by continuity) does not need this formula at all.
7. *Equivariance.* OK. dΦ(ζ)X_L(ζ) = X_L(Φ(ζ)) follows from L∘Φ = L, (c) and the surjectivity of dΦ(ζ) on E_b; then Φ∘R_τ = R_τ∘Φ for finitely supported small ζ, and the monomials with the wrong charge or momentum drop out.
8. *(a)-(d).* OK. (a) from Lemma 1 for Φ-1, Ψ-1 (the parts of degree 1 and 2 vanish). (d) from the invariance of h under all rotations (ξ_n,η_n) ↦ (e^{iα_n}ξ_n, e^{-iα_n}η_n).
9. *λ < 0.* OK. S(ξ,η) = (ξ,-η) changes the sign of σ twice, H^c_+∘S = -H^c, so H^c∘Ψ = -h_+∘S contains only products ξ_nη_n. Real pairs go to real pairs because all monomials of Φ_+ have odd degree. (Kappeler and Topalov, arXiv:1807.02455, prove that the focusing equation has no gauge invariant Birkhoff coordinates near certain constant solutions. These solutions are large, |c| > π in the normalisation of [M], so this is no contradiction.)
10. *Dilation Φ_k(ζ) = kΦ(ζ/k), (2.1).* OK, same constants for all k.
11. *Lemma 3.* OK, for w = 1 and w = b, also if X_F(ζ) is only in E.
12. *Lemma 4.* OK. h_4 is the average of H_4 over the linear flow, and only {n_1,n_3} = {n_2,n_4} survives. The signs were checked separately. (3.4): ω*_{k,m} = k²ω*_m(·/k) = O(k^{-2}), so uniform in k.

**Section 3**

13. *Lemma 5(a), (b).* OK.
14. *Lemma 5(c).* OK. U ∈ C¹([0,T]; ℓ^1) is enough for the chain rule, because dΦ_k(U) is bounded on ℓ^1; the first term is computed with Lemma 3 for w = b.
15. *Lemma 5(d), (3.3).* OK. This is the only delicate regularity point, because h is analytic only on E_b. On sequences with support in [-N,N] the left side of (3.3) is real analytic on a convex set and vanishes near 0. The passage N → ∞ needs only Σm²|U_m| < ∞ and the continuity of dΦ_k in the operator norm of ℓ^1.

**Section 4**

16. *(A), (B1).* OK for every w ∈ 𝒲, constants depend only on φ and A. The continuation argument, general data by approximation, and negative times by conj u(-t) are right.

**Section 5**

17. *Lemmas 6-8.* OK (by hand; both cases in 8(b), poles at ξ_i = 1 and ξ_i = 0).
18. *Lemma 9.* OK. The list of polynomials is finite, (R1) is needed up to length 2q and is proved up to there (Σ|e_ℓ| ≤ 4q-1), repeated entries are included because only the differences e_ℓ of multiplicities enter. The use of (5.3) in (R2) is necessary: without it a second outside entry can be on the same side (example in section 4 below).

**Section 6**

19. *6.1.* OK. 𝒜 is symmetric with entries ≥ 0, a_{j,j±1} > 0 because q ≥ 2; (𝒜^J)_{J0} ≥ Πa_{j+1,j} > 0. The number of orderings is right: q+1 places for the outside factor, N_l(𝒞) orderings of the q other left entries, N_r(𝒞) of the q right entries; the factor 1/(q+1) of P is cancelled by the q+1 factors Z̄.
20. *6.2, (6.3), (6.4).* OK. T·sup|Θ''| ≤ Cρ².
21. *(6.5)-(6.7).* OK. All five lists of monomials are complete (number of outside factors 0, 1, ≥ 2; degree ≤ 4q, > 4q; resonant or not).
22. *Tuning (6.8), (6.9).* OK. The map for ν is a contraction with constant Cρ² uniformly in k, because E_{k,r}(I) = k²E_{1,r}(I/k²). (6.9) uses that F_r is even in the outside variables, and that the terms k²m² cancel.
23. *(6.10).* OK. This is the only place where η ≤ ϱρ^q is used. For λ = 0 it is not needed.
24. *(6.11), (6.12), (6.13).* OK. The lowest part of 𝒬 is symmetric in the I_x, so all low modes turn with the same speed, and this phase cancels in 𝒢_ji (two factors Y, two factors Ȳ for each r).
25. *6.8.* OK, with (R0).

**Section 7**

26. *Order of the choices.* OK: r (from s, δ, q), J (from ϑ, B, r), generic rational point, constants of Proposition 10, then ε → 0 with k = k(ε).
27. *(6.1), time, growth.* OK. η/ρ^q ≤ C_3^{q-1}ε^{1/2}; ρ^{2q+1}/η ≤ C'^{1/γ}ε since γ > 1/2; the exponent of the time is 2q + q(2q-1)L_0^s/γ < 2q+δ; the growth is at least cε^{-B-1}.
28. *7.4 (trigonometric polynomials), 7.5 (B3), the remark with (7.4), 7.6 (Corollary).* OK.

## 4. Computations rerun

All programs here are my own and share no code with `scripts/`. The files are in `audit/`, the outputs of the simulations in `audit/runs/`. The configurations of modes were chosen with `search_small_chains.py` and `select_configs.py`.

1. *Lemma 9, complete enumeration.* `lemma8_modp.c`: all integer vectors e in the ranges of (R0), (R1), (R2), at random points modulo 2^61-1, for (q,J) = (2,1..4), (3,1..3), (4,1..3), (5,1), (5,2), (6,1), (6,2), (7,2), up to 353,248 vectors. Exactly the solutions of Lemma 8 occur, in the right number.
2. *Lemma 9 and the matrix 𝒜, exact integers.* `relations_bruteforce.py`: brute force over tuples at random rational points; the coefficients s_ji are counted from ordered tuples, monomial by monomial. They agree with (q+1)N_l N_r, and with the numbers of the claim (q = 3: 372, 96; q = 4, J = 2: a_20 = 120).
3. *Exceptional points.* ξ_1 = q+1 violates (R0) (then m_1 = x_{(1,1)} - q x_{(1,2)}). ξ_1 = 5/2 with q = 3 violates (5.3) and (R2). ξ = (4,4) with q = 4 violates (R1) at length 8. So the word "generic" in Lemma 9 is needed. The numerical example of the claim (section 10: q = 3, ξ_1 = 4) is such a point for (R0): 13 = 0+0+0+4-3·(-3).
4. *Second order of the resonance function.* My closed formula h_6 = -(λ²/2)Σ_{a≠b} I_a²I_b/(a-b)² gives F_2 = -1689414301/8585740800 = -0.19677 for the configuration of the claim, exactly the number in section 10.
5. *Direct simulation of the PDE.* `nls_if.c`, integrating-factor Runge-Kutta method, no aliasing, other configurations than those of the claim. Predictions computed beforehand (`predict.py`).

| run | prediction | simulation |
|---|---|---|
| q = 3, λ = -2 (focusing), μ = 0.04, modes 0,5,-4; 20→21, ρ = 0.2, η = 10^{-4}, amplitude of mode 5 tuned (0.19907) | max \|u_21\|/η = 1.000 at t = 6392 | 0.992 at t = 6323 |
| the same, not tuned (0.20000) | 0.551 at t = 3523 | 0.551 at t = 3479 |
| the same, 0.19813 | 0.546 at t = 3492 | 0.549 at t = 3520 |
| the same, 0.20100 | 0.302 at t = 1933 | 0.308 at t = 1922 |
| q = 3, λ = 0, two links, ξ = (5,4), modes 0,20,-16,28,-21; 80→84→91, η = 10^{-4} | \|u_91\| = η sin²(gt/√2), maximum at t = 144.6, max \|u_84\| = 0.707η | maximum 1.007η at t = 144.7, max \|u_84\| = 0.718η |
| q = 4, λ = 0, modes 0,6,-5; 30→31 | \|u_31\| = η sin(1140ρ^8 t), maximum at t = 538.2 | 1.000η at t = 538.5 |

*Two links with a cubic term* (`predict2.py`, `nls_split.c`, `run_sims4.sh`): q = 3, λ = 4, μ = 0.005, modes 0,20,-16,28,-21, chain 80→84→91, ρ = 0.3, η = 10^{-4}. Here two resonance functions must be tuned at the same time, by the amplitudes of the modes 20 and 28. This is the situation of (6.8)-(6.13) with J = 2. The program is a splitting method of order 4 that conserves the mass.

| amplitudes of modes 20 and 28 | prediction for \|u_84\|/η and \|u_91\|/η | simulation |
|---|---|---|
| tuned with h_4, h_6, h_8: 0.296512, 0.296802 | 0.707 at t = 1297, 1.000 at t = 2594 | 0.710 at t = 1306, 0.998 at t = 2619 |
| tuned with h_4, h_6: 0.296409, 0.296698 | 0.707 at t = 1306, 0.959 at t = 2542 | 0.711 at t = 1321, 0.963 at t = 2575 |
| not tuned: 0.3, 0.3 | maximum 0.203 and 0.023 | maximum 0.201 and 0.022 |

With half the time step the first row gives the same numbers (0.711 at t = 1306, 0.998 at t = 2619). So the delay of 1 % is a real effect of higher order in ρ, as the terms o(1) in (6.12) allow.

These runs confirm the tuning, the chain and the numbers 96, 240 and 1140. They are not part of the proof. The tuned run with one link was repeated with half the time step: maximum 0.9996 at t = 6339, so the missing 0.8 % in the first table is an error of the time stepping.

*Control runs* (same data as the tuned run in the first table; `run_sims2.sh`, `run_sims3.sh`):

| run | result |
|---|---|
| μ = 0, the cubic equation alone | max \|u_21\| = 1.5·10^{-7} with dt = 0.002 and 8.9·10^{-9} with dt = 0.001 (η = 10^{-4}). It falls by the factor 17 when dt is halved, so it is only the error of the method of order 4. So here the cubic equation alone moves nothing from mode 20 to mode 21. |
| η = 0.01 and η = 0.03 (ρ³ = 0.008) | max \|u_21\|/η = 0.82 and 0.59. The condition η ≪ ρ^q is really needed for a complete transfer if λ ≠ 0. |

6. *The normal form of the cubic equation without [M].* I computed the usual normal form (Lie series, generators without resonant terms) on finite sets of external modes, all inner modes included.
   - Degree 6 and 8, `cubic_nf_exact.py`, rational arithmetic. Degree 6, modes [-6,6], [-10,10], {-4,0,5,20,21}, {-21,-16,0,20,28,80,84,91}: there are 90, 514, 2, 4 resonant monomials that are not products of the |z_n|². Degree 8, six sets of modes (among them the chain with 8 modes and [-4,4]): 10, 10, 10, 34, 76, 266 such monomials. *All coefficients are 0*, in degree 8 by exact cancellations, for example -49/41472 + 49/41472. The action part in degree 6 is my formula h_6.
   - Degree 10, `cubic_nf_deg10.py`, modulo 2^61-1. *Here many coefficients are not 0*, for example 41/2400 and 111/512 for the resonance {-2,1,1} ↔ {-1,-1,2}. This does not contradict integrability, because the usual normal form is not yet the Birkhoff normal form. If degree 8 has only action terms, integrability demands that the polynomial C_r(I) in front of a resonance r is divisible by L_r(I) = Σ_left I_n - Σ_right I_n (the other terms of degree 10 are then the bracket of h_4 with a resonant function of degree 8). I tested this for every r in all sets: it is always true.
   - Generic resonances, `cubic_nf_generic.py`: the same computation at three random points of the quadric a+b+c = d+e+f, a²+b²+c² = d²+e²+f² modulo 2^61-1. The coefficients are rational functions on this quadric, so one random point decides (up to a probability of about 10^{-15}) whether they vanish identically. They do in degree 6 and 8. They do not in degree 10, neither with two successive generators nor with one single generator; L_r divides them in both cases.
   - Consequence: for q ≥ 5 the usual normal form alone would not be enough for the proof, because it has resonant couplings of the formal size ρ^8, larger than ρ^{2q}. Proposition 2(d), the strong form of integrability, is used in an essential way.
7. *h_6 is in print:* it is the first term of (37) in Bernier, Faou, Grébert, Ann. PDE 6 (2020), arXiv:1812.11414.
8. *Section 7.* `check_section7.py`: the choices (7.1)-(7.3) and all inequalities that follow from them, in logarithms, for 1536 sets of parameters: no violation. Also (q+1)/(4q²) < 1 (used in 7.5) and the example of a weight in the remark with (7.4).
9. *The example in section 10 of the claim, again with my code* (`runs/Con_*.out`): φ(y) = y³, modes 0, 4, -3 and 12 → 13. I get max |u_13|/η = 1.42 (ρ = 0.3) and 1.028 (ρ = 0.2), as in the claim. The excess over 1 has a simple reason: the low modes alone force the mode 12 in degree 7 (12 = 4+4+4-0-0), with the amplitude 19ρ^7/96, and this part is transferred together with η. It predicts 1.43, 1.025 and 1.003 for ρ = 0.3, 0.2, 0.15; the claim observes 1.42, 1.028, 1.004. With η = 0 I get |u_13| = 0.42·10^{-4} for ρ = 0.3 at the same time. So this is the term which the condition ρ^{2q+1} ≪ η in (6.1) excludes.

## 5. Literature check

**Result.** I found no earlier statement of the equivalence, and none of (B2) for q ≥ 3. Parts of the claim are in print or close to print:

- *(A), defocusing:* [M], Corollary 1.3, as the claim says. *(A), focusing:* Kappeler, Lohrmann, Topalov, Zung, Comm. Math. Phys. 285 (2009), 1087-1107, Theorem 1.1 with Remark 1.1 (Birkhoff coordinates near 0 for the focusing equation, also in spaces with subexponential weights). This should be the reference for "well known". Bernier and Procesi (arXiv:2610.26044, Section 1) write: "for algebraic reasons, in the completely integrable case for which f''=0, the actions of (LS) are almost preserved for all times and all sufficiently small initial data [GK14]". So the "if" part is known to the experts.
- *(B1):* Maspero writes that his result "might be useful in the study of long time stability of perturbed dNLS" ([M], introduction). (B1) is such a use, with a short proof.
- *(B2) as an expectation:* Bernier and Camps (J. Éc. polytech. Math. 12 (2025), Section 1) "expect" the statement for all data "to be false after some polynomial time scales" (in H^s, for tori). Camps (Journées EDP 2025, Section 3) points to Bourgain and Kaloshin (J. Funct. Anal. 229 (2005)). Bernier, Faou and Grébert (introduction) write that the quintic equation on the circle does not satisfy it, by Grébert and Thomann.
- *(B3):* mechanism of Grébert and Thomann (2012), Haus and Thomann (2013).
- *Vanishing of the resonant coefficients of the cubic equation:* K. Jin, X. Ma, arXiv:1910.06875, prove by hand that they vanish in every order outside some lower-dimensional sets, for the equation on [0,L]. In physics: Zakharov and Schulman (Physica D 1980, 1982), on the relation between non-zero resonant matrix elements and the absence of further integrals. These texts are close to the message "stable if and only if integrable", but they do not state or prove a result on the stability of all small data.
- *All small data, other norms:* Bambusi, Math. Z. 230 (1999), Corollary 1.4: a positive result for data in spaces of entire functions, with the actions measured in a norm of H^1 type. The claim must name it, because it shows that the answer depends on the norm.
- *Time of stability of all data as a question:* Biasco, Massetti, Procesi (Comm. Math. Phys. 375 (2020), Section 1) define it for equations with parameters and write: "Computing the stability time T(δ) is out of reach, so the goal is to give lower (and possibly upper) bounds." The Corollary gives the exponent of this time for the equation without parameters.

- *The black box:* I found no corrigendum to [M]. Bambusi and Stolovitch (Comm. Math. Phys. 2020, arXiv:1903.11375) construct Birkhoff coordinates by another method under the assumptions of the theorem of Kuksin and Perelman, and they name [M] as an application. They work in Hilbert spaces. By section 6, item 7, a theorem in Hilbert spaces is enough here.

**Searches.** 28 queries on arXiv, and web searches. Lists of citing papers: [M] (11), Grébert-Thomann (62), Bernier-Faou-Grébert (61), Kappeler et al. (30), Biasco-Massetti-Procesi (6, incomplete), Faou-Grébert (first 100). I checked titles, and abstracts or texts where the title was close. **Not seen in full:** Bourgain, J. Anal. Math. 80 (2000), 1-35 (only the first two pages) and Ergodic Theory Dynam. Systems 24 (2004), 1331-1357; Bourgain-Kaloshin 2005. A remark there cannot be excluded.

**Novelty, in one sentence:** the growth beyond every power in (B2) for q ≥ 3, above all with φ'(0) ≠ 0 (Birkhoff coordinates and tuning of the low modes), and hence the "only if" part for φ''(0) = 0, seem to be new. The rest is known or easy.

## 6. Fixes (all in the text, none in the proofs)

1. *Section 0, "Idea".* "For q ≥ 3 [...] also the normal form of the cubic term contains resonant couplings which are larger than ρ^{2q}" is not true for q = 3 and 4 (section 4, item 6). Write: "For q ≥ 5 the usual normal form of the cubic term also contains resonant couplings which are formally larger than ρ^{2q}; the first ones have degree 10." The other half of the sentence (corrections of the frequencies of order ρ^4) is right.
2. *Section 8, "New".* Take (B3) off the list. The paper on P191 says of its Theorem 1(iii): "We do not count Theorem 1(iii), the case φ'(0) = 0, as new. It is an easy variant of the mechanism of Grébert and Thomann". For q ≥ 3 and ϑ = 1 the modes 0, k, 3k → 4k with q-2 spectators do the same.
3. *Section 0, last paragraph.* "For q = 2 the statements (B1) to (B3) are contained in the note P191" is true for (B1), and for (B2) after a small change of ϑ and B. It is not true for (B3) with ϑ < 1: Theorem 1(iii) there has the full width.
4. *Section 8, "Known".* Add Bambusi 1999, Bernier-Procesi 2026, Bernier-Camps 2025, Kappeler et al. 2009 (section 5 above). For Yu and Li, arXiv:2610.29307, the abstract speaks of two nonlocal equations, one for each class of weights, not of one.
5. *Section 10.* (a) Say that the point ξ_1 = 4 with q = 3 violates (R0): 13 = 0+0+0+4-3·(-3), a sum with 2q+1 = 7 terms. (b) Say why the first row of the table gives 1.42 instead of 1: ρ = 0.3 violates the condition ρ^{2q+1} ≪ η in (6.1) (ρ^7 = 2.2·10^{-4}, η = 10^{-4}). This is explained in section 4, item 9. The example confirms the theory, but it does not satisfy its hypotheses.
6. *Title, abstract, public texts.* Always name the norm, "all data", p = 1 and "periodic data".
7. *Recommended, not necessary: a smaller black box.* Lemma 1 stays true if F is analytic and bounded by M on a ball of ℓ²×ℓ² instead of E, and the conclusion for all E_w is the same. Reason: the unit vectors (δ_n,0), (0,δ_n) have norm 1 in ℓ² too, F̃_d(β_1..β_d) has at most one non-zero component because F is equivariant, so its modulus is at most ‖F̃_d‖ ≤ (e/r)^d M, and the rest of the proof does not change. The equivariance can be proved in ℓ² first: for the mass with ℓ² in place of E_b, for the momentum with ℓ^{2,1} (the space H¹) in place of E_b. So Proposition 2 needs only this: near 0 there are Birkhoff coordinates that are real analytic in ℓ² and in ℓ^{2,1}, canonical, with derivative 1 at 0, and the Hamiltonian, the mass and the momentum are functions of the actions. This is [M], Theorem 1.1 with p = 2. It is also the theorem of Grébert and Kappeler (book, 2014, Overview and Theorem 20.2, as quoted in Kappeler, Schaad, Topalov, arXiv:1505.04455, Theorem 2.1; I did not open the book), with a different proof. [M] takes the formulas for the mass and the momentum from this book. Theorem 1.2 of [M] is then not used at all.

## 7. Texts

**A sentence that I accept on the sheet P191 (addition to "Our progress"):**

> *Theorem 5.* The condition φ''(0) ≠ 0 can be removed for periodic data. Let φ be real analytic near 0 and not affine, and let q be the least j ≥ 2 with φ^{(j)}(0) ≠ 0. (i) For p = 1 and every A > 1 there is c > 0 such that for all small ε all data with ‖u_0‖_{a,s,1} ≤ ε satisfy ‖u(t)‖_{a,s,1} ≤ Aε for |t| ≤ cε^{-2q}. (ii) For all 0 < a' < a, B > 0, δ > 0 and all small ε there is a trigonometric polynomial u_0 with ‖u_0‖_{a,s,p} ≤ ε whose solution satisfies ‖u(t)‖_{a',s,p} ≥ ε^{-B} for some 0 < t ≤ ε^{-2q-δ}. (iii) If φ is affine (linear or cubic equation), then all small data are stable for all times in the norm ‖·‖_{a,s,1}; for the defocusing cubic equation this is Maspero's Corollary 1.3. So in these norms (p = 1) all small data are stable for longer than every power of 1/ε if and only if φ is affine near 0. The proof uses the Birkhoff coordinates of the cubic equation (Maspero 2018, Theorems 1.1 and 1.2) as a black box. It was generated by an AI system and audited by a second AI agent; it was not reconstructed independently, and no human has checked it.

A LaTeX version that compiles in the sheet is in `audit/sheet_sentence.tex`.

With it, on the sheet: in the label line write "Theorems 4 and 5 below passed only the audit"; in "What stays open" replace "The case that φ''(0) = 0 and φ is not affine" by "Odd and even data if φ''(0) = 0 and φ is not affine"; in item (3) of "What remains" replace "with φ''(0) ≠ 0 the answer is no" by "with φ not affine the answer is no"; replace "A condition like φ''(0) ≠ 0 is necessary" by "The condition that φ is not affine is necessary"; in "In which sense this answers the item" the first sentence can become "Let φ'(0) ≠ 0 and let φ be not affine", and then "By Theorem 1" must become "By Theorems 1 and 5"; in the last paragraph add "Theorem 5 is proved in a separate note. It was only audited, by one AI agent."

There is a supplement for odd and even data with q ≥ 3, `SYMMETRIC.md` in this folder. It was not part of my task, and I did not check it. Until it has its own audit, the texts must say "periodic data".

**Sentences that must not be used:**

- "Bourgain's conjecture is false / decided", "P191 is solved", "Bourgain's time is not optimal". The claim says nothing on most data.
- "The NLS on the circle is stable if and only if it is integrable" without "all small data" and the norm. (Bambusi 1999 has a positive result for all small data in another norm. Bernier-Faou-Grébert and Liu-Xiang have positive results for most data.)
- "Small solutions of non-affine equations are unstable" without "some".
- "The optimal time is ε^{-2q}" for φ'(0) ≠ 0. True is: the exponent is 2q (up to δ).
- "Also for Dirichlet and Neumann conditions" for q ≥ 3.
- Anything on Sobolev norms, on blow-up, on growth of the L^∞ or H^1 norm, or on an energy cascade. The unstable solutions stay ≤ ε in ℓ^1, and a finite set of modes takes part.
- "A new proof that the equation is not integrable".
- "The normal form of the cubic equation contains no resonant couplings". This is true in Birkhoff coordinates, and for the usual normal form only in the degrees 6 and 8.
- "New: growth for φ'(0) = 0" and "new: stability up to ε^{-2q}".
- "Independently verified" or "confirmed by simulation". Correct is: audited by another AI agent; simulations agree with the predicted transfer for q = 3 and 4.

**Paper or second note?** A second, short note. Reasons: (1) The paper has 24 pages, is self-contained, frozen and audited, and its Theorems 1 to 3 have an independent second proof. The new result has only this audit. (2) The method is different (Birkhoff coordinates, one published theorem as a black box, tuning). (3) The title and the abstract of the paper are about the cubic-quintic equation, and it treats odd and even data, which the new result does not for q ≥ 3. In the paper only one sentence should change, in Section 1.6: "We do not treat the case that φ''(0) = 0 and φ is not affine", with a pointer to the note. The note can be called "All small analytic data are stable beyond every power of 1/ε only for affine nonlinearities" and must quote the paper for the chains (Lemmas 6 to 8).

## 8. The printed note and the first paper (22 December 2026, 19:13 UTC)

Final version. Same auditor as in sections 1 to 7. "l." means a line of the tex file. No human has checked this.

### 8.1 Texts

| Text | sha256 | Copy |
|---|---|---|
| Note, `papers/p191-stability-small-data-affine-nonlinearity.tex`, 520 lines, 13 pages | `4e99426cec7e38ac51574d31eccf4690692537a58fa0a097c488654e03631603` | `audit/note-4e99426c.tex` |
| pdf of the note | `1431515816a515398495a77c43da9ff1b836cc5dbd6ea55fb9050274aa990c95` | |
| First paper, new variant, `next/paper-p191/variant-provenance/p191-small-analytic-data-nls-circle.tex`, 939 lines, 24 pages | `f48dee75048472aff635137880b982ef2c28c5f1aa6744da3a9586298ce0966c` | `audit/paper-f48dee75.tex` |
| pdf of the variant | `6f95416e9726a4f70bc5e2d38017b3803b00a99fb42d97473fc761b4afaa7085` | |
| First paper, version in `papers/` | `5631733c1686aaa9d904550df57a6b7bc42562757dada9e3ea767da762b49f28` | |

I compiled both tex files. There are no warnings, and both pdf files show the text of their tex file.

### 8.2 Verdicts

- **Note: VALID WITH MINOR FIXES.** The statements are those of the audited text. I found no error and no gap in the proof. Two sentences outside the proof must be changed (8.6, numbers 1 and 2), one more change is optional. With them the note can be released.
- **First paper, variant `f48dee75…`: RELEASED.** The three changed lines are right (8.7).

### 8.3 The note against the audited text

I read the note four times from the first to the last line and computed every formula again. `NOTE-COMPARISON.md` describes the differences correctly.

| Note | Result |
|---|---|
| Theorem 1, Corollary 2 | Same statements, same quantifiers. The Corollary follows as in l. 80. |
| Lemma 3 (l. 125-131) | OK. The coefficient of a monomial has at most one non-zero component. The factors are (e/r)^d M (polarization) and 2^d (sum over the two halves). |
| Proposition 4 (l. 141-165) | OK. Scaling κ = π√(2λ): the quadratic part gets the factor 1, the quartic part κ²/(4π²) = λ/2. *Case λ < 0 (l. 164):* H^c_+∘S = -H^c, H^c∘Ψ = -h_+∘S, σ(Sζ',Sζ'') = -σ(ζ',ζ''), and real pairs go to real pairs, because all monomials have odd degree. |
| Remark 5 (l. 168) | OK. This is my fix 7. Weights with s < 1 are covered by Lemma 3. |
| Lemma 6, Lemma 8, (4.4), proof of (A) and (B1) | OK, same proofs. |
| **Lemma 7 (l. 195-200), new computation of h_4** | OK. (c) in order two gives σ(dΨ_(3)(ζ)ζ',ζ) = 3σ(Ψ_(3)(ζ),ζ'), so χ = ¼σ(Ψ_(3)(ζ),ζ) has dχ[ζ'] = σ(Ψ_(3)(ζ),ζ'), and dH_2[Ψ_(3)] = -dχ[X_{H_2}] contains no monomial with Σn_i² = Σn_i'². Hence h_4 = (λ/2)(2(Σu_nv_n)² - Σ(u_nv_n)²), and (3.2) follows. Tested exactly (8.4). |
| Lemma 9, Lemma 10 | OK. *(R2) (l. 312-326):* links may be jumped over, with 2\|i-j\| ≤ q. The multisets in both lines are right, also for i > j. |
| Proposition 11, Step 1 (l. 344-348) | OK. The matrix is symmetric, because c_l and c_r change places if i and j do. |
| **Step 4 (l. 361-376), one list (6.3)** | OK. All four lines are right. Every monomial is in one of them, except the resonant ones of degree 2l ≤ 4q with o = 0 (they are in 𝒬) or o = 1; and among the latter those with 2l ≥ 2q+4 are in line 3. The order is not circular: y ≤ Cη uses only line 1 and Lemma 8(a). The tail bound Cρ^{d-o}y^o follows from Cauchy's estimate in two variables. |
| **Step 5 (l. 378-389), phase factor B_x** | OK. For x ∈ X a resonant monomial with one outside factor does not exist up to degree 4q (R1). So the rest g_x has the integral C(ρ^{2q+1}+η²/ρ). T sup\|B_x'\| ≤ C gives (6.4). 𝒬_{q+1} is symmetric, so κ_0 does not depend on x, and (6.5) holds. The new error η²/ρ is better than the old one (η). |
| Step 6 (l. 391-409) | OK. The actions of Z(0) are tuned, not those of U(0) (l. 403). This distinction is needed, because ρ⁴ is not small compared with ρ^{2q}. |
| Step 7 (l. 411-427) | OK. *Phases (l. 415-423):* they cancel for every number of links between i and j, also for i > j. The powers of ρ add up to 2q. |
| Step 8, proofs of (B2), (B3) | OK. C_3 = 8J+6 gives ‖Z^0‖_w ≤ ε/2. The constants 1 and A in the proof of (B3) are enough, because U(0) = Z^0 has finite support and nothing is truncated. |

### 8.4 Computations for the changed places

Programs are my own. They are sanity checks; the proof does not need them.

1. *Exact tests, `note_checks.py`, output `note_checks.out`: all OK.*
   - Lemma 7: the four identities for Ψ_(3) and χ at random points in Gaussian rationals; h_4 and (3.2) in degree 4 as polynomials with rational coefficients, for the modes -4..4 (λ = 8/7) and -6..6 (λ = 3/7).
   - Lemma 10 and Step 1: at 319 random rational points (q = 2,…,6, J ≤ 3) every relation has the stated form, and the counted matrix is the matrix (a_{ji}) of Step 1. At the other random points one of the conditions fails, as it must on a zero set.
   - Step 5: κ_0 counted for q = 2,…,6 and J ≤ 3; it is the same for all x ∈ X.
2. *Simulation, `note_steps.c`, `note_steps_run.py`, output `note_steps.out`.* λ = 0, μ = 1, q = 2, 3, 4, modes 0, 5, -4 and 20 → 21, T = time of the full transfer. (For q = 4 these modes violate (R0), but (R0) is needed only for λ ≠ 0.) For λ = 0 one has Z = U, so (6.4), (6.5) and (6.8) can be measured directly.
   - The quotients in (6.4) stay bounded as ρ decreases, both for η = ρ/20 (η² dominates) and for η = ρ^{q+1}.
   - For η = ρ^{q+1} the errors in (6.5) and (6.8) tend to 0. Example q = 3: 2.9·10^{-2} and 1.1·10^{-1} for ρ = 0.3; 9.6·10^{-4} and 3.5·10^{-3} for ρ = 0.17.
   - |V_1(T)|/η = 1.00001 for q = 3, ρ = 0.17 (predicted: 1).
   - The case λ ≠ 0 was simulated in section 4.

### 8.5 Introduction, credits, Provenance

- *Sources.* I compared every quotation and every cited theorem of Section 1.2 with the source: Maspero (Theorems 1.1, 1.2, Corollary 1.3), Kappeler et al. (Theorem 1.1, Remark 1.1), Bernier-Procesi (Section 1), Bernier-Camps (Section 1), Liu-Xiang (Theorem 2.1), Bambusi (Corollary 1.4), Grébert-Thomann, and the first paper. All are right. The data in the list of references agree with Crossref and arXiv.
- *What is called new.* Only (B2) for q ≥ 3 and the "only if" part. (A), (B1), (B3) are credited correctly. One restriction is missing (8.6, number 1). The inexact wording comes from my own section 5.
- *Idea (l. 90-92), "What is not proved" (l. 95).* Right. My fixes 1 to 4, 6 and 7 are done; fix 5 does not apply.
- *Provenance.* "Independent proof" is right: I compared it with the statement, the hint, the outline and Sections 2, 3, 5 and 6 of `BLIND-B.md` (methods only; I did not check that proof). "Computations" and "Sources" are right.

### 8.6 Corrections for the note

1. **l. 87 (needed).** If φ'(0) = φ''(0) = 0, the "only if" part follows already from (B3), and the note itself does not count (B3) as new.
   - Old: "`and therefore also the ``only if'' part of the equivalence if $\vphi''(0)=0$.`"
   - New: "`and therefore also the ``only if'' part of the equivalence if $\vphi''(0)=0$ and $\vphi'(0)\ne0$. (If $\vphi'(0)=0$, then (B3) is enough for this part.)`"
2. **l. 492 (needed).**
   - Old: "`[GATE: comparison with the audited version]`"
   - New: "`The same agent compared the two versions, read the present text line by line, and found no error in the proof.`"
3. **l. 87 (optional).** The statement of Theorem 4 of the first paper contains no bound for Σ|u_n(t)|. Its proof does (‖h‖_1 + ‖v‖_1 ≤ Cρ with ρ = ε/(κE), E → ∞).
   - Old: "`after a small change of $\vth$ and $B$.`"
   - New: "`after a small change of $\vth$ and $B$; the bound for $\sum_n|u_n(t)|$ follows from the proof there.`"

`audit/note-corrected.tex` is the note with these three changes and no other one: sha256 `38627069447c404899fea6fa4257908a41cd50f4be81eb8d660efb3b96b7b5ef`, 13 pages, no warnings; the pdf is next to it. With the changes 1 and 2 only, the sha256 is `bf3cf1d3e3183e0b2b805853b830d73f6087711fcb622abdfa835179a949e1e5`. If the final file has one of these two hashes, no further comparison is needed.

### 8.7 The first paper: three changed lines

The variant differs from the version in `papers/` in the lines 120, 153 and 881 only. The version in `papers/` is the one that the first auditor released by its hash (`../AUDIT.md`, section 13.4).

1. **l. 120 (Section 1.3): right.**
   - Old: "`It shows that a condition like $\vphi''(0)\ne0$ is necessary.`"
   - New: "`It shows that some condition that excludes the cubic equation is necessary.`"
   - The new sentence is more exact. By the note the condition φ''(0) ≠ 0 itself is not necessary, but "not affine" is.
2. **l. 153 (Section 1.6): right.** Added after "We do not treat the case that φ''(0) = 0 and φ is not affine.":
   - "`For periodic data it is treated in the note ``All small analytic data are stable beyond every power of $1/\eps$ only for affine nonlinearities'' (22 December 2026, generated by the same AI system, not refereed). There the exponent $4$ becomes $2q$, where $q$ is the least integer $j\ge2$ with $\vphi^{(j)}(0)\ne0$.`"
   - The title is quoted exactly. The exponent agrees with (B1) and (B2). "For periodic data" is needed and is there. Since the sentence names the note, both files should appear together.
3. **l. 881 (Provenance): right.** Added after "The same agent read the changed places and found no error.":
   - "`Two later changes, in Sections~\ref{subsec:consequences} and~\ref{subsec:open}, were read by another AI agent.`"
   - The labels print as 1.3 and 1.6, and these are the sections of the lines 120 and 153. I am this other agent. Without the new sentence the old one would not be exact, because the first auditor did not see the two changes.

I did not audit the rest of the first paper. For the comparison I read its Sections 1.2 to 1.6, 8.3, 8.4 and Provenance, and nothing there contradicts the new sentences.
