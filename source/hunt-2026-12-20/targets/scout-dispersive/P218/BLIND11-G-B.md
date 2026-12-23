<!-- Blind reconstruction: P218, Theorem G (almost-periodic solutions in which every eigenfunction is excited, for every power p >= 1 and every real analytic nonlinearity, under the localization hypothesis (Loc)); result: reconstructed.
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-e6e18e3b-36a7-5eb2-b7fd-0da37c859fd1) that saw only the statement, the facts (P2)-(P5) and (Loc) as hypotheses, and no hint; the agent had proved Theorems D, E and F before (BLIND9-B.md, BLIND10-B.md), not our proof; last part sent 19:36 UTC, 22 December 2026;
6 part(s), joined here without changes by the coordinator. No human has checked this text. -->

THEOREM G — BLIND-G.md, PART 1 OF 4 (final version, 19:27 UTC; it replaces the interim state). VERDICTS: p = 1 with analytic f: (i), (ii)-(iv), (v) RECONSTRUCTED; p >= 2: (i), (ii)-(iv), (v) RECONSTRUCTED. All under (Loc) with any rate μ > 0. The text follows after the line, word for word as in the file.
=====
# BLIND-G.md

Task received: Tuesday 22 December 2026, 19:08 UTC (time given in the task; message time stamp 18:59 UTC). Statement saved before any work on it.

## 0. The statement, word for word

SETTING. As in Theorem F: Z^d, d >= 1, V = (V_x) independent, V_x has a density bounded by D_0, |V_x| <= V_*; H = εΔ + V on l^2(Z^d), ε ≠ 0. New: f is real analytic in a neighbourhood of 0 in R, f(t) = λt^p + O(t^{p+1}), λ ≠ 0, p in {1,2,3,...}, and the equation is
 (1)  i du_x/dt = ε(Δu)_x + V_x u_x + f(|u_x|^2) u_x ,  x in Z^d.

HYPOTHESIS (Loc). There are C, μ > 0 such that for every cube Λ = {|x|_∞ <= R} and every ring Λ = {R < |x|_∞ <= R'} the real normalized eigenfunctions ψ_n of H_Λ satisfy E Σ_n |ψ_n(x)||ψ_n(y)| <= C e^{-μ|x-y|} for all x, y in Λ; C, μ do not depend on R, R'. (True for every d if |ε| is small, and for d = 1 and every ε ≠ 0; not to be proved here. In BLIND-F.md you use the rate 5; here the rate is only some μ > 0. If this costs extra work, do first the case of small |ε|, i.e. your [Q1].)

FACTS as before: (P5) with every M >= 2 (cubes, cubic annuli of thickness >= L_0, unions of two neighbouring annuli); (P2)-(P4) for almost every V under (Loc): pure point spectrum, simple eigenvalues e_j, eigenfunctions φ_j with |φ_j(y)| <= C_V(1+|x_j|)^{A_0}e^{-μ_1|y-x_j|}, the counting bound with exponents 2d+1, and |e_i - e_j| >= γ_V(1+max(|x_i|,|x_j|))^{-τ} for i ≠ j.

THEOREM G. Assume (Loc). There is ν > 0 (depending on μ) such that for every β in (0,1) and almost every V the following holds for all sufficiently large L = 2^i. There are a natural number A = A(β,p), finite sets S^(1), S^(2), ... with disjoint union S, an orthonormal basis (ψ_n)_{n in S} of l^2(Z^d) and real numbers E_n such that, with R_m := A^m L, ℓ_m := R_m^{(1+β)/2}:
 (i) as in Theorem F, with exp(-νℓ_{m-1}) and exp(-νℓ_{m-1}/3) instead of exp(-ℓ_{m-1}) and exp(-ℓ_{m-1}/3).
 Let ρ_n^0 := exp(-R_m^β) for n in S^(m).
 (ii)-(iv) word for word as in Theorem F, for the equation (1) above: a set T_V in [1,2]^S of measure >= 1 - L^{-1/2}; for every τ in T_V, ρ_n := τ_nρ_n^0 > 0 for ALL n in S; ω in R^S with k·ω ≠ 0 for every finitely supported k ≠ 0 and |ω_n - E_n| <= exp(-R_{m-1}^β/2) for n in S^(m); a continuous injective U : T^S -> l^2(Z^d) such that for every θ, u(t) = U(θ + tω) is a solution of (1) in C^1(R; l^2), Bohr almost periodic, and the closure of its orbit is U(T^S).
 (v) for EVERY n in S the Fourier-Bohr coefficient of <φ_n,u(t)> at e^{-iω_n t} differs from ρ_n^{1/2}e^{-iθ_n} by at most ρ_n^{1/2}/50; |U(θ)_x| <= C exp(-|x|_∞^β/3); sup_θ||U(θ)|| -> 0 as L -> ∞.
Other scales, constants, another basis or another law for the ρ_n^0 (stretched exponential or faster) are fine, if you say which. The essential claim: ALL eigenfunctions are excited with rationally independent frequencies, for every power p >= 1 (for p = 1 with an arbitrary analytic remainder O(t^2)).

No hint. The new point against Theorem F is clear to you: for p >= 2 the identity of your Lemma F9 (twist matrix λ(2-δ)G at the origin) is no longer available, since the lowest nonlinear terms of the frequencies have degree p in the actions. If after about ninety minutes you have no plan that you believe in, tell me where you are stuck; I send one line.

TASK. (1) Save the statement word for word with the time. (2) First check whether it could be false for p >= 2. (3) Prove it: p = 1 with analytic remainder first (short, by reference to BLIND-F.md), then p >= 2. If the full statement resists, prove the strongest version you can and say exactly what is missing. (4) Hostile rereading: which quantities depend on which part of V and of τ; the measure of the resonant set for p >= 2; the terms of degree 3,...,2p+1 which the old torus produces in the new modes; constants that must not depend on the step or on the number of modes.
Verdict separately for (i), (ii)-(iv), (v), and for p = 1 (analytic f) and p >= 2: RECONSTRUCTED | PARTLY RECONSTRUCTED (which part) | FAILED (where) | STATEMENT FALSE (with a counterexample).
Time (check `date -u`): interim state at about 21:00 UTC, finish by 23:15 UTC today. Do not think for more than about 15 minutes in one step (long single steps can be lost). Send the complete text in parts of at most 15000 characters. You report to me only.

[Reminder, the part of Theorem F referred to by "as in Theorem F": (i) for n in S^(m), ψ_n is real, supported in {R_{m-2} < |x|_∞ <= R_m} (in {|x|_∞ <= R_m} for m <= 2), and ||(H-E_n)ψ_n|| <= exp(-ℓ_{m-1}). There is a numbering (φ_n)_{n in S} of ALL eigenfunctions of H in l^2(Z^d) (real, normalized, each one occurs exactly once) with ||ψ_n - φ_n|| <= exp(-ℓ_{m-1}/3) for n in S^(m).]

## A. Result, answer to question (2), idea

**Verdicts** (all under (Loc) with an arbitrary rate μ > 0, so not only for small |ε|):
 - p = 1, f(t) = λt+O(t^2) analytic: (i) RECONSTRUCTED; (ii)-(iv) RECONSTRUCTED; (v) RECONSTRUCTED (with C = 1).
 - p >= 2, f(t) = λt^p+O(t^{p+1}) analytic: (i) RECONSTRUCTED; (ii)-(iv) RECONSTRUCTED; (v) RECONSTRUCTED (with C = 1).
The scales, the law ρ_n^0 = exp(-R_m^β), n ∈ S^(m), and the constants 1/50, 1/2, 1/3 are those of the statement. My choices: ν = μ/8 (μ <= 1 without loss of generality); A = the least natural number with A^β >= 1000p^2. Quoted without proof: (Loc), (P2)-(P4), (P5) with M = 300p^2, and my earlier texts BLIND-E.md, BLIND-F.md (their proofs are used with the changes listed line by line in sections 1, 2, 4, 6).

**Could the statement be false for p >= 2?** I looked for a persistent resonance, i.e. k ≠ 0 such that k·ω(V,τ) = 0 on a set of positive measure. At the linear level ∂_{V_x}(k·E) = y_x := Σ_nk_nψ_n(x)^2, and this can vanish at all x ∈ supp ψ_c for special V (example: two sites, V_1 = V_2, k = (1,-1)). There the nonlinearity has to move k·ω. For p = 1 the derivatives ∂ω_n/∂ρ_c are constants up to small errors. For p >= 2 they are of size ρ^{p-1}, depend on τ, and k·∂ω/∂ρ can vanish at special τ; moreover, for the outer modes of a ring the old torus creates in the frequencies terms of degree 1,...,p-1 in the new actions which are far larger than the new nonlinearity itself. So a first-order twist condition is false in general. But a vanishing at special τ is harmless: only vanishing on a set of positive measure would be fatal, and this is impossible: the coefficient of the pure power ρ_c^p in k·ω is, up to small errors,
   λ[(p+1)Σ_xψ_c(x)^{2p}y_x-p k_cΣ_xψ_c(x)^{2p+2}],
 which is -pλk_cΣ_xψ_c^{2p+2} ≠ 0 if y = 0 on supp ψ_c. (In the example with two sites, p = 2: k·(ω-E) = (λ/2)(ρ_2^2-ρ_1^2) up to higher order, zero only on the diagonal.) So k·ω moves either with V or, like ρ_c^p, with τ_c. The statement is true. (A numerical check of the coefficient for p = 2, 3 is in 7.9.)

**Idea of the proof for p >= 2.** Take the p-th derivative of k·ω in ONE variable τ_c. 
 1. It kills all terms of the normal form of degree <= p in the actions, in particular all resonant terms which the old torus creates between the new modes; their size plays no role. 
 2. On the terms of degree p+1 it is a constant, p!λ(p+1-pδ_{cn})Σ_xψ_c^{2p}ψ_n^2 (Lemma G1), provided that the terms of degree p+1 of the normal form are those of the averaged nonlinearity. They are, up to e^{-80p^2X_m}: the Birkhoff steps of the orders 3,...,2p+1 around the old torus use generating functions which come only from the exponentially small part P_m of the Hamiltonian, never from the large resonant part 𝒯_m (Lemma G3); and for the modes which were unexcited neighbours of the old torus the constant is transported from one stage to the next (Lemma G4). 
 3. So at each point either |∂_{V_x}(k·ω)| >= R^{-C} or |∂_{τ_c}^p(k·ω)| >= ρ_{(j)}^pR^{-C} (Lemma G5). The sublevel sets {|k·ω| < γ} then have measure <= C(γ/ρ^p)^{1/p}R^C (Lemma G2); with γ_m = ρ_{(m)}^{3p} this is ρ_{(m)}^2R^C (Lemma G6). 
 4. The smaller divisors γ_m = e^{-3pX_m} and Cauchy's estimate of order p for the later stages (loss ϰ^{-p} = e^{4p^2X}) are paid by a larger ratio of the scales: A^β >= 1000p^2, accuracy B = 100p^2, normal form up to order 𝔪 = 300p^2. All other parts of BLIND-F.md do not see p.

**Structure.** 0 statement. 1 linear part with the rate μ, (i). 2 nonlinearity f; end of the proof for p = 1. 3 new tools (Lemmas G1, G2). 4 induction with the new exponents (Lemma G3 replaces F6(b)). 5 twist of order p, dichotomy, measure (Lemmas G4, G5, G6 replace F8, F9, F10). 6 limit, (ii)-(v). 7 hostile rereading.
**Order of the choices.** p, β, μ → B, 𝔪, A, b, i_* → C_6, C_8 (exponents in (P5), M = 𝔪, and Lemma E2) → L_* → V outside a null set, L(V), L = 2^i >= L(V) → T_V → τ. No constant depends on a later one.

## 1. Conventions, constants, and the linear part with the rate μ

**1.1 Conventions.** "[F 3.5]", "(F 4.4)", "Lemma F6" refer to BLIND-F.md, "[E 2.2]", "Lemma E2" to BLIND-E.md. All notations of BLIND-F.md are kept (𝒩_m, χ_n, Ê_n, x_n, O_m, 𝒫_m, 𝒥_m, S^(m), 𝒵_m^i, Ψ_{m,i}, ...). *What is not mentioned below is not changed.* Only one letter is changed: the parameter (V,τ), called p in BLIND-F.md, is called w here (w^0, w|_m, 𝔓(w^0,ϰ)), because p is the power. Everywhere "BLIND-F.md with the changes of sections 1, 2, 4" means: every sentence there is read with the parameters of 1.2, 1.3.
|x-y| in (Loc) is the l^1-distance (for another norm change μ by a factor depending on d). Without loss of generality μ <= 1. ν := μ/8. ε ≠ 0 is any number for which (Loc) holds (the number ε_0 of BLIND-F.md is not used any more: there it was used only for [Q1] and (P2)-(P4)).
Υ(t) := ∫_0^tf(s)ds. There is t_0 ∈ (0,1] such that f, Υ are holomorphic for |t| < 2t_0, and |f(t)| <= C|t|^p, |f'(t)| <= C, |Υ(t)| <= C|t|^{p+1} for |t| <= t_0;
 (1.1) Υ(t) = (λ/(p+1))t^{p+1}+O(t^{p+2}).
Equation (1) is u' = -i∂_ū𝓗, 𝓗(u,ū) = (Hu)·ū+Σ_xΥ(u_xū_x) (this replaces the formula in [Q6]).

**1.2 Constants.** p >= 1 is fixed. A := the least natural number with A^β >= 1000p^2, b := A^β; as in [F 1.3], 1000p^2 <= b <= 2000p^2. B := 100p^2, 𝔪 := 300p^2, i_* := the least integer with (3/2)^{i_*}(B-1) >= (3/2)Bb (a number <= C(1+log p)). "C" denotes constants >= 1 depending on d,D_0,V_*,ε,β,f,p,μ, on the constants of (Loc) and on those of (P5) for M = 𝔪, never on m,L,V,τ. L >= L_*, L_* depending on the same quantities.

**1.3 Parameters.** X_m = R_m^β, ρ_{(m)} = e^{-X_m}, g_m = R_m^{-C_6}, r_m = e^{-(5/8)X_m} as before, and
 γ_m := e^{-3pX_m},  ϰ_m := e^{-4pX_m},  s_m := e^{-10pX_m},  h_m := (4B/μ)X_{m+1};
δ_m, K_m, σ_{m,i} are given by the formulas of [F 1.4] with the new B, 𝔪, i_*, b. (F 1.2) remains true ("numerical constants" may depend on p, μ, 𝔪, B, i_*). (F 1.3) is replaced by: for L >= L_*
 (1.2) R_{m+2}^Ce^{-μℓ_m/64} <= e^{-4BX_{m+2}},  h_{m+1}+1 <= ℓ_m/16,  2(𝔪+i_*+2)h_m <= ℓ_m/16 (m >= 0),  8ℓ_m <= R_m (m >= 1).
[True because β < (1+β)/2 < 1; a factor 1/μ in a length costs only a larger L_*.]
For p = 1 these are the parameters of BLIND-F.md, except for the factor 4/μ in h_m.

**1.4 The linear part, line by line.**
 - [Q1] is replaced by (Loc). It is used only in the proof of Lemma F1, for the sets B_m, which are cubes or rings. (𝓛1) becomes Q_{B_m}(x,y) <= R_m^{2d+4}e^{-μ|x-y|}; (𝓛2), (𝓛3) are unchanged, with the new 𝔪. Lemma F1 and its proof are unchanged [(P5) for M = 𝔪].
 - [Q3] ([E 2.2]): (𝓛1) gives |χ_n(x)||χ_n(x_n)| <= Q_{B_m}(x,x_n), so (F 1.1) becomes
 (1.3) |χ_n(x)| <= R_m^Ce^{-μ|x-x_n|}.
 The threshold rule and the statement on equal centre data do not use the rate.
 - [Q4] (Lemma E2): the bound becomes |χ_n(V)(x)| <= R_m^Ce^{-(μ/2)|x-x_n|} for complex V, |V-V^0|_∞ < R_m^{-C_8}. In the proof use the norm |||K||| := sup_xΣ_ye^{(μ/2)|x-y|}|K(x,y)|. It is submultiplicative, |||diag(V-V^0)||| <= |V-V^0|_∞, and on the circles |E-Ê_n(V^0)| = g_m/4 we have |(E-H_{B_m}(V^0))^{-1}(x,y)| <= (4/g_m)Q_{B_m}(x,y) <= R_m^Ce^{-μ|x-y|}, hence |||(E-H_{B_m}(V^0))^{-1}||| <= R_m^C, because Σ_ye^{-(μ/2)|x-y|} <= C. The Neumann series, the Riesz projections P_n(V) and all other lines are unchanged; the last one becomes |χ_n(V)(x)| <= 2Σ_y|P_n(V)(x,y)|R_m^Ce^{-μ|y-x_n|} <= R_m^C|||P_n(V)|||e^{-(μ/2)|x-x_n|}.
 - Lemma F2: in (a) the bounds are R_{m+1}^Ce^{-μℓ_m/8}, and R_{m+1}^Ce^{-μℓ_m/4} at V = V^0; in (c) R_{m+1}^Ce^{-μℓ_m/8}. (b), (d) are unchanged. [Proof: the sites at the interface have distance >= ℓ_m/4-1 from x_n, n ∉ 𝒥_m; rate μ/2, resp. μ at V^0; in (d) R_{m+1}^Ce^{-μℓ_m/4} << g_{m+1}/𝔪.]
 - (F 2.1) becomes (1.4) |ψ_n(x)| <= R_{m+1}^Cexp(-μ(t(x)-ℓ_m/4)) for n ∈ 𝒥_m.
 - Lemma F3 becomes ||(H-E_n)ψ_n|| <= exp(-νℓ_{m-1}) for n ∈ S^(m): each bound e^{-(5/4)ℓ_{m-1}} of the proof becomes e^{-μℓ_{m-1}/4} = e^{-2νℓ_{m-1}}, and R_m^Ce^{-νℓ_{m-1}} <= 1 by (1.2).
 - Lemma F4 becomes ||ψ_n-φ_n|| <= exp(-νℓ_{m-1}/3), n ∈ S^(m). In the proof: the near j, except one, have Σa_j^2 <= G_m^{-2}e^{-2νℓ_{m-1}}; for L >= L_1(V) both sums together are <= (1/2)e^{-νℓ_{m-1}} for all m; so ||ψ_n-φ_{j(n)}||^2 <= e^{-νℓ_{m-1}}, and for the surjectivity Σ_m|S^(m)|e^{-νℓ_{m-1}} < 1. The black box (P2)-(P4) is used with the rate μ_1.
**So (i) of Theorem G holds**, as soon as (𝓛_m) holds for all m and L >= L_1(V) (this is so for almost every V and large L, section 6).

**1.5 Truncation.** χ̃_n(x) := χ_n(x) for |x-x_n| <= h_m, := 0 otherwise (n ∈ 𝒩_m), as in [F 3.1]. By [Q4] |χ_n(x)-χ̃_n(x)| <= R_m^Ce^{-(μ/2)h_m} = R_m^Ce^{-2BX_{m+1}}. This is the same bound as in BLIND-F.md; there it is written e^{-2h_m}. So wherever e^{-2h_m} occurs in an estimate of BLIND-F.md, read e^{-2BX_{m+1}}. Wherever e^{-ℓ_m/2} occurs, read e^{-μℓ_m/8}; by (1.2) it is still smaller than all quantities e^{-CX_{m+1}} which are used.

[END OF PART 1 OF 4]

THEOREM G — BLIND-G.md, PART 2 OF 4 (sections 2, 3, 4)
=====
## 2. The nonlinearity Υ instead of (λ/2)t^2. Theorem G for p = 1

**2.1 Changes caused by f, for every p >= 1, in the order of BLIND-F.md.**
 - [F 3.1]: (λ/2)(u_xū_x)^2 is replaced by Υ(u_xū_x), and (λ/2)(ũ_xũ̄_x)^2 by Υ(ũ_xũ̄_x):
  𝓗_m := (H_{Λ_{m-1}}u)·ū+Σ_{x∈Λ_{m-1}}Υ(u_xū_x)+(H_{B_m}u)·ū+εΣ_{x∈Λ_{m-1},y∈B_m,x~y}(u_xũ̄_y+ũ_yū_x)+Q_m,  Q_m := Σ_{x∈B_m}Υ(ũ_xũ̄_x),
  Err_m := εΣ_{x∈Λ_{m-1},y∈B_m,x~y}(u_x(ū_y-ũ̄_y)+(u_y-ũ_y)ū_x)+Σ_{x∈B_m}[Υ(u_xū_x)-Υ(ũ_xũ̄_x)];
  (F 3.1) is unchanged. *Domain:* Υ is evaluated only at arguments of modulus <= t_0. In the range of Ψ_{m,i} this follows from (S4): |u_xū_x| <= e^{-(2/3)X_1}, |ũ_xũ̄_x| <= (R_m^Ce^{-X_m/3})^2. For the functions Q_m^∂ on D_m(1/8,2r_m) and 𝒱_{m+1} on Δ(σ_m,2s_m) the arguments are <= (R_m^C2r_m)^2, (R_{m+1}^C2s_m)^2. All this is <= t_0 for L >= L_*.
 - [F 3.2]: Q_m^{in}, Q_m^∂ are defined with the same sites. The last sentence becomes: Q_m^∂ is an analytic function of the components χ_a·u, χ_a·ū, a ∈ O_m, only; it has order >= 2p+2, and it is a sum over sites x ∈ B_m^∂ of functions of the components with χ̃_a(x) ≠ 0.
 - [F 3.5]: the bound |Q_m^∂| <= 𝔢_mr_m^4 on D_m(1/8,2r_m) holds because |Q_m^∂| <= R_m^C(2r_m)^{2p+2}.
 - [F 4.1]: 𝒱_{m+1} := Σ_{x∈𝒟_{m+1}}Υ((Σ_cq_cψ̃_c(x))(Σ_cq̄_cψ̃_c(x))), an analytic function of order >= 2p+2.
 - Lemma F5: no change in the statement. In point 4 of the proof |Err_m| <= R_m^Ce^{-2BX_{m+1}} because |Υ(t)-Υ(t')| <= C|t-t'|.
 - Lemma F6, Step 0: 𝒱_{m+1} and Q_{m+1}^∂ are sums over sites. In the term of the site x, in every order i >= 4, only modes c with ψ̃_c(x) ≠ 0 occur, and among these modes the oscillation of dep is <= 2h_m, as shown there. So their parts of order i are of type (II), in 𝓐_i, for all i >= 4. Step 1: |𝒱_{m+1}|, |Q_{m+1}^∂| <= R_{m+1}^C(2s_m)^{2p+2} <= R_{m+1}^C(2s_m)^4. Nothing else about 𝒱_{m+1}, Q_{m+1}^∂ is used in Step 1 (only: order >= 4, dependence on q,q̄ alone, the site structure).
 - Lemma F7: Q_m^∂ enters only through its bound, its order >= 4, its independence of θ, I, and the site structure ("Locality").
 - [F 8.4]: now 𝓗_m = (H_{Λ_m}u)·ū+Σ_{x∈Λ_m}Υ(u_xū_x)-Err_m. At (U_m,conj U_m) we have |∂_ūErr_m| <= R_m^Ce^{-2BX_{m+1}} <= e^{-X_m}, because ũ_x-u_x and ∂_{ū_y}ũ̄_x-δ_{xy} are <= R_m^Ce^{-2BX_{m+1}} and f, Υ are Lipschitz. In (F 8.6) and in the two integral equations λ|u|^2u is replaced by f(|u|^2)u. The map u -> Hu+f(|u|^2)u is Lipschitz continuous on {u ∈ l^2(Z^d) : ||u|| <= t_0^{1/2}}, and ||U_m(θ)||, ||U(θ)|| <= Σ_je^{-X_j/3} <= t_0^{1/2}.

**2.2 End of the proof for p = 1.** Let p = 1. Then the parameters are those of BLIND-F.md (h_m with the factor 4/μ). By (1.1) the part of order 4 of 𝒱_{m+1} is (λ/2)Σ_x(Σ_cq_cψ̃_c(x))^2(Σ_cq̄_cψ̃_c(x))^2, the same function as in BLIND-F.md; the brackets of order 4 in the proof of Lemma F6(b) contain only P_m^{(3)} and G_2. So Lemma F6(b) holds word for word. The terms of order >= 6 which come from the remainder O(t^2) of f are contained in Z_{m+1}, W_{m+1}, with the bounds of Lemma F6(a). They enter Lemma F8 only through the third derivatives in (F 4.7), which are multiplied by ρ_{(j)}. So Lemmas F8, F9, F10 hold word for word (with e^{-μℓ/8} for e^{-ℓ/2}), and so do sections 7 and 8 of BLIND-F.md with the changes in 2.1. **This proves Theorem G for p = 1 and every analytic f(t) = λt+O(t^2), under (Loc).** ∎

The rest of the text is for all p >= 1; for p = 1 it reduces to the text of BLIND-F.md.

## 3. New tools for p >= 2

**3.1 What is lost, and what replaces it.** In Lemma F9 the derivatives of the frequencies in the actions are, up to small errors, the constants λ(2-δ_{cn})G_{cn}. For p >= 2 the part of order 4 of the nonlinearity is 0. The first derivatives of the frequencies in ρ^{(j)} are of size ρ_{(j)}^{p-1}; they depend on τ and the matrix can be singular for some τ. For the modes of 𝒫_{j-1} there are, in addition, terms created by the old torus: 𝒯_{j-1} contains monomials of degree 2,...,p in (I,J) with coefficients as large as ρ_{(j-1)}^{p-1},...,ρ_{(j-1)}, and these dominate the pure terms of degree p+1 in the new actions. All these difficulties disappear if one takes the p-th derivative in ONE variable τ_c: it kills every term of degree <= p of the Hamiltonian, and on the terms of degree p+1 it is a constant, which is given by the following lemma.

**Lemma G1 (algebra of order p).** Let (a_c) be finitely many complex numbers. 
 (i) The sum of the monomials of the form q^αq̄^α in (Σ_cq_ca_c)^{p+1}(Σ_cq̄_ca_c)^{p+1} is Σ_{|α|=p+1}((p+1)!/α!)^2Π_c(a_c^2J_c)^{α_c}, J_c = q_cq̄_c.
 (ii) For M(J) := (λ/(p+1))Σ_{|α|=p+1}((p+1)!/α!)^2Π_c(a_c^2J_c)^{α_c} and all c, n: ∂_{J_c}^p∂_{J_n}M = p!λ(p+1-pδ_{cn})a_c^{2p}a_n^2.
Proof. (i) is the multinomial theorem. (ii) The derivative is α! times the coefficient of J_c^pJ_n. For n ≠ c: α = (p at c, 1 at n), ((p+1)!/α!)^2 = (p+1)^2, α! = p!; this gives (λ/(p+1))(p+1)^2p! a_c^{2p}a_n^2. For n = c: α = (p+1 at c), the coefficient is λ/(p+1), α! = (p+1)!; this gives λp! a_c^{2p+2}. ∎

*The new identity.* Let k̂ be an integer vector, y_x := Σ_nk̂_nψ_n(x)^2 (this is ∂_{V_x}Σ_nk̂_nE_n up to small errors). Then for every c
 (3.1) Σ_nk̂_n p!λ(p+1-pδ_{cn})Σ_xψ_c(x)^{2p}ψ_n(x)^2 = p!λ[(p+1)Σ_xψ_c(x)^{2p}y_x-p k̂_cΣ_xψ_c(x)^{2p+2}].
If y_x = 0 on supp ψ_c, the right side is -p!pλk̂_cΣ_xψ_c^{2p+2} ≠ 0. So: *if k̂·E does not move with V on the support of ψ_c, then the p-th derivative of k̂·ω in τ_c is not zero.* For p = 1 this is the identity used in BLIND-E.md, BLIND-F.md.

**Lemma G2 (sublevel sets).** Let T be a compact interval, g ∈ C^p(T) real, |g^{(p)}| >= s > 0 on T. Then |{t ∈ T : |g(t)| < γ}| <= C_p(γ/s)^{1/p}, C_p := p((p+1)!)^{1/p}.
Proof. Let 𝖤 be the set, e := |𝖤| > 0. Let t_0 := inf 𝖤 and t_i := min{t : |𝖤∩(-∞,t]| >= ie/p}, i = 1,...,p. The t_i are in the closure of 𝖤 and t_i-t_{i-1} >= e/p. For the divided difference we have g[t_0,...,t_p] = g^{(p)}(ξ)/p! with some ξ ∈ T, and g[t_0,...,t_p] = Σ_ig(t_i)/Π_{i'≠i}(t_i-t_{i'}), where |Π_{i'≠i}(t_i-t_{i'})| >= (e/p)^p. So s/p! <= (p+1)γ(p/e)^p. ∎

## 4. The induction with the new exponents

**4.1 The statement 𝒮(m,i)** is that of [F 3.5] (with the domains, the order and the good parameters of [F 3.3], [F 3.4]), with the parameters of 1.3 and two new exponents:
 (S2) |P_{m,i}^{<=2}| <= ϵ_{m,i} := max(exp(-(3/2)^i(B-1)X_m), exp(-(3/2)BX_{m+1})) as before, and |P_{m,i}^{>=3}| <= e^{-(B-6p)X_m};
 (S5) |ν_n^{(j,i')}| <= e^{-95p^2X_j} (and |ξ_n^{(j)}| <= ρ_{(j)}^{3/4} as before).
(SD_m) is the old condition with the new γ_m, K_m, 𝔪. Lemma F5 and its proof hold with 2.1, 1.4, 1.5 [errors R_{m+1}^C(e^{-μℓ_m/8}+e^{-2BX_{m+1}}) <= e^{-(3/2)BX_{m+1}}; (F 4.2): ϰ_m, ρ_{(m)}^{3/4} << g_{m+1}/𝔪].

**4.2 Lemma F6 (Birkhoff normal form around the old torus) with the new exponents.** The statement is unchanged except for: 
 (a) |Z_{m+1}|, |W_{m+1}| <= e^{-(40p-2)X_m};  (b) is replaced by Lemma G3 below;
 (c) (4.1) |q^♯-q|_∞, |q̄^♯-q̄|_∞ <= ς^2,  |I^♯-I|_∞ <= ς^3,  |θ^♯-θ|_∞ <= e^{-80p^2X_m}ς+e^{6pX_m}ς^2  (ς <= s_m/8).
Changes in the proof. *Step 0:* see 2.1. *Step 1:* In claim (j): |Z^{(j)}|, |W^{(j)}| <= 3^{j-2}e^{-(40p-1)X_m}. 
 j = 2: |𝒯_m| <= (2s_m/r_m)^4𝔢_mr_m^4 = 16𝔢_ms_m^4, |𝒱_{m+1}|, |Q_{m+1}^∂| <= R_{m+1}^C(2s_m)^4, s_m^4 = e^{-40pX_m}, and |P_m^{>=3}| <= (2s_m/r_m)^3e^{-(B-6p)X_m} <= e^{-(100p^2+24p-2)X_m}; so |W^{(2)}| <= e^{-(40p-1)X_m}. 
 j -> j+1: the divisors are as before (>= γ_m/2 for k ≠ 0, where only modes of 𝒫_m occur; >= g_{m+1}/2 for k = 0). (F 4.6) holds with γ_m^{-1} = e^{3pX_m}, s_m^{-2} = e^{20pX_m}. So |G_j| <= e^{-(37p-1.1)X_m}, and a bracket with G_j costs a factor <= 𝔢_ms_m^{-2}|G_j| <= e^{-(17p-1.2)X_m} <= e^{-15X_m}. All other lines are unchanged. 
 *(c):* with 4ς/s_m <= 1/2, for j >= 2: |∂_{q̄}G_j| <= (4ς/s_m)^2𝔢_ms_m^{-1}|G_j| <= e^{-5pX_m}ς^2, |∂_θG_j| <= (4ς/s_m)^3𝔢_m|G_j| <= e^{-5pX_m}ς^3; for j >= 3: |∂_IG_j| <= (4ς/s_m)^2𝔢_ms_m^{-2}|G_j| <= e^{5pX_m}ς^2; for j = 2: |G_2| <= 𝔢_mγ_m^{-1}(2s_m/r_m)^3e^{-(B-6p)X_m} <= s_m^3e^{-89p^2X_m}, |∂_IG_2| <= (4ς/s_m)𝔢_ms_m^{-2}|G_2| <= e^{-88p^2X_m}ς. The sum over the 𝔪-2 flows gives (4.1). ∎

**Lemma G3 (the part of order 2p+2).** For m >= 0
 (4.2) Z_{m+1}^{(2p+2)} = 𝒯_m^{(2p+2)}+[𝒱_{m+1}^{(2p+2)}]+Z^{err},
 (4.3) [𝒱_{m+1}^{(2p+2)}] = (λ/(p+1))Σ_{x∈𝒟_{m+1}}Σ_{|α|=p+1}((p+1)!/α!)^2Π_c(ψ̃_c(x)^2J_c)^{α_c},
where Z^{err} is a homogeneous polynomial of degree p+1 in (I,J), all partial derivatives of order p+1 of which are <= e^{-80p^2X_m} (Z^{err} = 0 for m = 0).
Proof. (4.3) follows from (1.1) and Lemma G1(i) with a_c = ψ̃_c(x). For m = 0 we have W^{(2)} = 𝒱_1; the first step which is not trivial is j = 2p+1, and it gives Z_1^{(2p+2)} = [𝒱_1^{(2p+2)}]. Let m >= 1. A function A which is homogeneous of order i in (I,q,q̄) is defined for all values of these variables; |A|_j := sup of |A| on Δ(σ^{(j)},r_m); on Δ(σ^{(j)},s) we have |A| <= (s/r_m)^i|A|_j. For 2 <= j <= 2p+1, 3 <= i <= 2p+2 let
  E_i^{(j)} := (Z^{(j)}+W^{(j)})^{(i)}-𝒯_m^{(i)}-𝒱_{m+1}^{(i)}  (𝒱_{m+1}^{(i)} = 0 for i < 2p+2).
 *Claim:* |E_i^{(j)}|_j <= e^{(4p(j-2)-B+6p)X_m}.
 j = 2: E_i^{(2)} = P_m^{(i)}, and |P_m^{(i)}|_2 <= sup_{D_m}|P_m^{>=3}|; (S2). 
 j -> j+1, 2 <= j <= 2p: here j+1 < 2p+2, and 𝒯_m^{(j+1)} is a function of (I,J); so g-[g] is a part of E_{j+1}^{(j)}, and |G_j| <= 𝔢_mγ_m^{-1}|E_{j+1}^{(j)}|_j. Brackets with G_j raise the order by j-1 >= 1. So E_i^{(j+1)}-E_i^{(j)} is a combination, with at most C terms and coefficients of modulus <= 1, of: the terms g^{all}-g, g-[g] (for i = j+1; they are parts of E_{j+1}^{(j)}), and iterated brackets with one or more factors G_j of functions A = 𝒯_m^{(i')}, E_{i'}^{(j)}, [g]-g with i' < i. The functions 𝒱_{m+1}^{(2p+2)}, Q_{m+1}^∂ do not contribute, since their brackets with G_j have order > 2p+2. By Cauchy |{A,G_j}| <= 𝔢_mr_m^{-2}|A||G_j| after the loss of a part of σ^{(j)}-σ^{(j+1)} (the loss in the size of I,q,q̄ is compensated by homogeneity, a factor <= 2). As |𝒯_m| <= 𝔢_mr_m^4 on the domain of size r_m, the bracket with A = 𝒯_m^{(i')} is <= 𝔢_m^3r_m^2γ_m^{-1}|E_{j+1}^{(j)}|_j <= e^{(3p-1.2)X_m}|E_{j+1}^{(j)}|_j; those with A = E_{i'}^{(j)}, [g]-g are much smaller, and further brackets have factors 𝔢_mr_m^{-2}|G_j| <= 1. So max_i|E_i^{(j+1)}|_{j+1} <= e^{4pX_m}max_i|E_i^{(j)}|_j. The claim is proved. 
 j = 2p+1: the part of order 2p+2 of W^{(2p+1)} is 𝒯_m^{(2p+2)}+𝒱_{m+1}^{(2p+2)}+E_{2p+2}^{(2p+1)}; its part [.] is added to Z, and the later steps do not change the order 2p+2 of Z. So Z^{err} = [E_{2p+2}^{(2p+1)}]. As [.] is an average over angles, |Z^{err}| <= e^{(4p(2p-1)-B+6p)X_m} = e^{-(92p^2-2p)X_m} for |I_n|, |J_c| < r_m^2, and by Cauchy the derivatives of order p+1 are <= Cr_m^{-2p-2}e^{-(92p^2-2p)X_m} <= e^{-80p^2X_m}. ∎
(For p = 1 this is Lemma F6(b).)

**4.3 The new angles ([F 4.3]).** Unchanged: ς_{m+1}, Γ_{m+1}, Ψ_{m+1,0}, (F 4.8), (F 4.9), P_{m+1,0}, the frequencies ω^{(m+1,0)}, μ^{(m+1,0)}. (F 4.7) becomes: for |I_n|, |J_c| < s_m^2/2 the single partial derivatives satisfy
 (4.4) |∂^iZ_{m+1}| <= e^{(20p(i-2)+3)X_m}, 2 <= i <= p+2  [Cauchy: Cs_m^{-2i}e^{-(40p-2)X_m}].
In the proof of 𝒮(m+1,0): ς_{m+1} <= s_m/8 since (3/8)b > 10p+1; |𝒯_{m+1}| <= R_{m+1}^Ce^{3X_m}(4r_{m+1}^2)^2 <= 𝔢_{m+1}r_{m+1}^4 since 3/b < 1/200; |Q_{m+1}^∂| by 2.1; |W_{m+1}∘Γ_{m+1}| <= (ς_{m+1}/s_m)^{𝔪+1} <= e^{-(B+5)X_{m+1}}, because (300p^2+1)(3/8-10p/b) > 109p^2 and 109p^2-1 > 100p^2+5; so |P_{m+1,0}| <= e^{-(B+4)X_{m+1}}. (S3)-(S6) as before; |ξ_n^{(m+1)}| <= R_{m+1}^Ce^{3X_m}2.1e^{-X_{m+1}} <= ρ_{(m+1)}^{3/4}.

**4.4 Lemma F7 (KAM steps on a fixed domain) with the new exponents.** The statement, the homological equation and the formulas are unchanged. 
 (F 5.1): between w^0 and w the combination k·ω^{(m,0)}+l·μ^{(m,0)} changes by at most (K_m+𝔪)(R_m^C+2e^{4pX_{m-1}})e^{-4pX_m} <= e^{-3.9pX_m} <= γ_m/8, and the shifts ν^{(m,i')} contribute at most (K_m+𝔪)i_*e^{-95p^2X_m} <= γ_m/8. (F 5.2) is unchanged. 
 [F 5.3]: 𝔢_mγ_m^{-1} = e^{(3p+0.01)X_m}, 𝔢_mr_m^{-2} = e^{1.26X_m}, |𝒯_m|, |Q_m^∂| <= e^{-2.49X_m}, |P^{>=3}| <= e^{-(B-6p)X_m}, ϵ <= e^{-(B-1)X_m}. Hence
  |F_0| <= e^{(3p+0.01)X_m}ϵ,  |g^{(1)}| <= 2ϵ,  |F_1| <= 2e^{(3p+0.01)X_m}ϵ,  |g^{(2)}| <= 2ϵ+e^{(1.26-2.48+3p+0.01)X_m}ϵ <= e^{(3p-1.2)X_m}ϵ,  |F_2| <= e^{(6p-1.1)X_m}ϵ,
  |g| <= e^{(3p-1.1)X_m}ϵ,  |F| <= e^{(6p-1)X_m}ϵ;  the displacements in (F 5.5) are <= e^{(6p+0.3)X_m}ϵ <= e^{-92p^2X_m}. 
 [F 5.4]: |{P^{<=2},F}| <= e^{(6p+0.3)X_m}ϵ^2; |{H,F}| <= |[g]-T_Kg|+e^{1.26X_m}(3e^{-2.49X_m}+ϵ)e^{(6p-1)X_m}ϵ <= e^{(6p-2.1)X_m}ϵ; |{{H,F},F}| <= e^{(12p-1.8)X_m}ϵ^2. So |(P^+)^{<=2}| <= e^{(12p-1)X_m}ϵ^2+e^{-3BX_{m+1}} <= ϵ_{m,i+1}, because e^{(12p-1)X_m}ϵ^{1/2} <= e^{-X_m}. 
  |(P^+)^{>=3}-P^{>=3}| <= e^{(6p-2)X_m}ϵ <= e^{-(B-6p+1)X_m}; starting from 4e^{-(B+4)X_m}, |P^{>=3}| stays below e^{-(B-6p)X_m} during all i_* steps. 
  |ν_n^{(m,i)}| <= r_m^{-2}|g^{(2)}| <= e^{(3p+0.1)X_m}ϵ <= e^{-95p^2X_m}. δ_a <= 10^{-4}r_m+i_*e^{-92p^2X_m} <= 10^{-3}r_m. 
So Lemma F7 holds, and with it: *if w ∈ 𝒢_m for all m, then 𝒮(m,i) holds for all m >= 1, 0 <= i <= i_*, with the base point w.*

(All relations between exponents in this and the following sections are quadratic inequalities in p. They were checked with exact fractions for p = 1,...,40, 50, 100, 1000, see 7.9.)

[END OF PART 2 OF 4]

THEOREM G — BLIND-G.md, PART 3 OF 4 (sections 5, 6)
=====
## 5. The twist of order p, the dichotomy, and the measure

Notation: a_{cn} := p!λ(p+1-pδ_{cn}); G_{cn} := Σ_{x∈Z^d}ψ_c(x)^{2p}ψ_n(x)^2 for c,n ∈ S; D_j(c,n) := ∂_{J_c}^p∂_nZ_j(0,ρ^{(j)},0) for c ∈ 𝒬_j, n ∈ S^(<=j)∪O_j (as in [F 4.3], ∂_n = ∂_{I_n} for n ∈ S^(<=j-1), = ∂_{J_n} for n ∈ 𝒬_j).

**Lemma G4 (transport of the twist of order p;** replaces Lemma F8). Let j >= 1, w^0 ∈ 𝒢'_j, everything at w = w^0; j_* := max(j-2,0). For every c ∈ S^(j)
 (5.1) Σ_{n∈S^(<=j)∪𝒫_j}|D_j(c,n)-a_{cn}G_{cn}| <= e^{-X_{j_*}},  and D_j(c,n) = 0 for n ∈ O_j\𝒫_j.
Proof. The last statement holds because Z_j depends only on modes of 𝒬^𝔪. For c ∈ S^(j)∪𝒫_j (⊂ 𝒬_j), n ∈ S^(<=j)∪𝒫_j let G^j_{cn} := Σ_{x∈Λ_j\B_j^∂}ψ_c(x)^{2p}ψ_n(x)^2, err_j(c) := Σ_{n∈S^(<=j)∪𝒫_j}|D_j(c,n)-a_{cn}G^j_{cn}|. 
*Claim:* err_j(c) <= e^{-2X_{j-1}} for c ∉ 𝒫_{j-1}, and err_j(c) <= 2e^{-2X_{j-2}} for c ∈ 𝒫_{j-1} (then j >= 2).
 *Tails.* "≈" means: up to errors <= R_j^C(e^{-μℓ_{j-1}/8}+e^{-2BX_j}) (j = 1: R_1^Ce^{-2BX_2}); their sum over all n is <= e^{-3X_{j-1}}. (t1)-(t4) of the proof of Lemma F8 hold in this sense: (t1) ψ̃_c ≈ ψ_c for c ∈ 𝒬_j; (t2) ψ_n^2 ≈ 0 on B_{j-1}\B_{j-1}^∂ for n ∈ 𝒥_{j-1} [there |ψ_n(x)|^2 <= R_j^Ce^{-2μ(ℓ_{j-1}/8-h_{j-1})}, h_{j-1} <= ℓ_{j-1}/9600]; (t3) ψ_n^2 ≈ 0 on B_{j-1}^∂ for n ∈ S^(<=j-1); (t4) ψ_c(x)^2ψ_n(x)^2 ≈ 0 for all x if c ∈ 𝒥_{j-1}, n ∈ S^(<=j-1). Moreover ψ_c(x)^{2p} <= ψ_c(x)^2. 
 *Reduction to the order 2p+2.* ∂_{J_c}^p∂_n is a derivative of order p+1 in (I,J). It kills all parts of Z_j of order < 2p+2 (among them all terms of degree 2,...,p which come from the old torus), and it is constant on Z_j^{(2p+2)}. The rest is estimated by the derivatives of order p+2 along the segment from 0 to (0,ρ^{(j)},0), (4.4): 
  D_j(c,n) = ∂_{J_c}^p∂_nZ_j^{(2p+2)}+O(R_j^Ce^{(20p^2+3)X_{j-1}-X_j}),  and the last exponent is <= -900X_{j-1}. By Lemmas G3 and G1(ii)
 (5.2) ∂_{J_c}^p∂_nZ_j^{(2p+2)} = ∂_{J_c}^p∂_n𝒯_{j-1}^{(2p+2)}+1_{n∈𝒬_j}a_{cn}Σ_{x∈𝒟_j}ψ̃_c(x)^{2p}ψ̃_n(x)^2+O(e^{-80p^2X_{j-1}}),  𝒟_j = B_{j-1}^∂∪(B_j\B_j^∂).
 *1. c ∈ 𝒬_j\𝒫_{j-1}*, i.e. c ∈ 𝒥_{j-1}∪𝒩_j. Then 𝒯_{j-1} does not contain J_c. If n ∈ 𝒬_j, the sum in (5.2) is ≈ G^j_{cn}: the missing sites are in Λ_{j-1}\B_{j-1}^∂, where ψ_c = 0 (c ∈ 𝒩_j\𝒥_{j-1}) or ≈ 0 (t2). If n ∈ S^(<=j-1), then G^j_{cn} ≈ 0 (t4). So err_j(c) <= e^{-2X_{j-1}}. 
 *2. c ∈ 𝒫_{j-1}, j >= 2.* ψ_c = χ_c lives on B_{j-1}. 𝒯_{j-1}^{(2p+2)} is the part of degree p+1 of 𝒯_{j-1}(I,J), so ∂_{J_c}^p∂_n𝒯_{j-1}^{(2p+2)} = ∂_{J_c}^p∂_n𝒯_{j-1}(0). By (F 4.9) and since p+1 >= 2, for n ∈ S^(<=j-1)∪𝒫_{j-1} this is ∂_{J_c}^p∂_nZ_{j-1}(0,ρ^{(j-1)},0) = D_{j-1}(c,n) [for n ∈ S^(j-1), ∂_{I_n} of 𝒯_{j-1} is ∂_{J_n} of Z_{j-1}]. As c ∈ 𝒫_{j-1} ⊂ 𝒩_{j-1} is not in 𝒫_{j-2}, part 1 for j-1 says that this is a_{cn}G^{j-1}_{cn}, up to errors with the sum err_{j-1}(c) <= e^{-2X_{j-2}}. For the other n ∈ S^(<=j)∪𝒫_j, 𝒯_{j-1} does not contain the variable of n. Compare with G^j_{cn} = Σ_{x∈B_{j-1}}ψ_c(x)^{2p}ψ_n(x)^2:
  n ∈ 𝒫_{j-1}: G^{j-1}_{cn} (sites B_{j-1}\B_{j-1}^∂) and the sum in (5.2) (sites B_{j-1}^∂) add up to ≈ G^j_{cn};
  n ∈ S^(<=j-1): the sum in (5.2) is absent, and G^{j-1}_{cn} ≈ G^j_{cn} by (t3);
  n ∈ 𝒥_{j-1}: 𝒯_{j-1} does not contribute, and the sum in (5.2) is ≈ G^j_{cn} by (t2);
  n ∈ 𝒩_j\𝒥_{j-1}: everything is 0.
 So err_j(c) <= 2e^{-2X_{j-2}}. The claim is proved. For c ∈ S^(j), G_{cn} and G^j_{cn} differ by the sites x ∈ B_j^∂, where ψ_c(x)^2 <= R_j^Ce^{-μℓ_j/8} by (t3) for j+1. This gives (5.1). ∎

**The dichotomy.** Let m >= 1, w = (V,τ) ∈ 𝒢'_m real, all objects constructed with the base point w. For k ∈ Z^{S^(<=m)}\{0}, l ∈ Z^{𝒫_m}, |l|_1 <= 𝔪: f_{k,l} := k·ω^{(m,0)}+l·μ^{(m,0)}, an analytic function on 𝔓(w,ϰ_{m-1}); κ := max_n|k_n| >= 1.

**Lemma G5** (replaces Lemma F9). At w one of the following holds: |∂_{V_x}f_{k,l}| >= 𝔰_V := κ(3R_m)^{-dp}/16 for some x ∈ Λ_m; or |∂_{τ_n}^pf_{k,l}| >= 𝔰_j := p!κ|λ|ρ_{(j)}^p(3R_j)^{-dp}/2 for some j <= m and some n ∈ S^(j).
Proof. k̂ := (k,l) ∈ Z^{S^(<=m)∪𝒫_m}, |k̂_n| <= 𝔪κ; by (S5), as in (F 6.3),
 f_{k,l} = Σ_nk̂_n[E_n+Σ_{m(n)<=j'<=m}ξ_n^{(j')}+Σ_{m(n)<=j'<m}Σ_{i'}ν_n^{(j',i')}].
 Choose n* ∈ S^(<=m) with |k_{n*}| = κ, j := j(n*) (so supp ψ_{n*} ⊂ B_{j-1}∪B_j), y_x := Σ_nk̂_nψ_n(x)^2.
 *Derivative in V_x, x ∈ supp ψ_{n*}*, x ∈ B_i, i ∈ {j-1,j}, i >= 1. As in Lemma F9: Σ_n|∂_{V_x}E_n-ψ_n(x)^2| <= R_{i+1}^C(e^{-μℓ_i/8}+1_{i>=2}e^{-μℓ_{i-1}/8}) <= e^{-X_i}; the shifts depend on V_x only for j' >= i, and by Cauchy Σ_n|∂_{V_x}ξ_n^{(j')}| <= R_{j'}^Cρ_{(j')}^{3/4}e^{4pX_{j'-1}} <= e^{-(7/10)X_{j'}}, Σ_n|∂_{V_x}ν_n^{(j',i')}| <= R_{j'}^Ce^{-(95p^2-4p)X_{j'}}. Hence, by (F 1.2) and i >= max(j-1,1),
 (5.3) |∂_{V_x}f_{k,l}-y_x| <= 3𝔪κe^{-X_i/2} <= κ(3R_j)^{-dp}/16.
 *p-th derivative in τ_{n*}.* E_n does not depend on τ; the shifts with j' < j do not depend on τ_{n*}. Z_j does not depend on (τ_c)_{c∈S^(j)}, and ρ_c = τ_cρ_{(j)}; so (F 4.8) gives
  ∂_{τ_{n*}}^pξ_n^{(j)} = ρ_{(j)}^pD_j(n*,n).
 For j' > j, by Cauchy on 𝔓(w,ϰ_{j'-1}), Σ_n|∂_{τ_{n*}}^pξ_n^{(j')}| <= R_{j'}^Cp!ϰ_{j'-1}^{-p}ρ_{(j')}^{3/4} = R_{j'}^Cp!e^{(4p^2-(3/4)b)X_{j'-1}} <= ρ_{(j)}^pe^{-700p^2X_{j'-1}}. For j' >= j, on 𝔓(w,ϰ_{j'}), Σ_n|∂_{τ_{n*}}^pν_n^{(j',i')}| <= R_{j'}^Cp!e^{(4p^2-95p^2)X_{j'}} <= ρ_{(j)}^pe^{-80p^2X_{j'}}. With Lemma G4 for c = n* (w ∈ 𝒢'_m ⊂ 𝒢'_j)
  ∂_{τ_{n*}}^pf_{k,l} = ρ_{(j)}^pΣ_{n∈S^(<=j)∪𝒫_j}a_{n*n}G_{n*n}k̂_n+O(𝔪κρ_{(j)}^p(e^{-X_{j_*}}+e^{-X_j})).
 [n ∈ O_j\𝒫_j: no contribution. For j < m the modes n ∈ 𝒫_j are excited, k̂_n = k_n; for j = m, k̂_n = l_n.] For all other n with k̂_n ≠ 0, G_{n*n} is negligible: for n ∈ 𝒥_j by (t4) for j+1; the remaining n belong to rings B_{j'}, j' > j, and not to 𝒥_j, so supp ψ_n∩supp ψ_{n*} = ∅. So the sum may be extended over all n, and the identity (3.1) gives
 (5.4) ∂_{τ_{n*}}^pf_{k,l} = p!λρ_{(j)}^p[(p+1)Σ_xψ_{n*}(x)^{2p}y_x-p k_{n*}G_{n*n*}]+O(κρ_{(j)}^pe^{-X_{j_*}/2}).
 Since Σ_xψ_{n*}(x)^2 = 1, Hölder's inequality gives G_{n*n*} = Σ_xψ_{n*}(x)^{2p+2} >= |supp ψ_{n*}|^{-p} >= (3R_j)^{-dp}, and Σ_xψ_{n*}(x)^{2p} <= 1. If |y_x| >= κ(3R_j)^{-dp}/8 for some x ∈ supp ψ_{n*}, then |∂_{V_x}f_{k,l}| >= κ(3R_j)^{-dp}/16 >= 𝔰_V by (5.3). If not, the bracket in (5.4) has modulus >= κ(3R_j)^{-dp}(p-(p+1)/8) >= (3/4)pκ(3R_j)^{-dp}; the error is negligible because R_j^C <= R_{j_*+2}^C <= e^{X_{j_*}/1000}; so |∂_{τ_{n*}}^pf_{k,l}| >= 𝔰_j. ∎

**Lemma G6 (measure;** replaces Lemma F10). Let V be random as in the theorem, τ independent of V and uniformly distributed on [1,2]^S, ℬ_m := {w ∈ 𝒢'_m : (SD_m) fails}. Then Prob(ℬ_m) <= e^{-X_m} for all m >= 1 (L >= L_*).
Proof. By Lemma G5, ℬ_m is the union of the sets ℬ_{k,l,e} of all w ∈ 𝒢'_m with |f_{k,l}(w)| < γ_m and |∂_ef_{k,l}(w)| >= 𝔰_V if e = V_x (x ∈ Λ_m), resp. |∂_e^pf_{k,l}(w)| >= 𝔰_{j(n)} if e = τ_n (m(n) <= m, n ∈ S^(<=m)). The set of the triples (k,l,e) is the one of Lemma F10; their number is a product of three numbers from (F 1.2). Fix (k,l,e) and all coordinates of w except e; e runs over an interval of length <= 2V_*+1, which we divide into intervals T of length <= ϰ'_m := e^{-5pX_{m-1}} (<= ϰ_{m-1}/2).
 (1), (2) as in Lemma F10: T∩ℬ_{k,l,e} is the union of at most |B_m|^2+1 sets Y with constant centre data; if w^0 ∈ Y, then for all w ∈ Y the numbers f_{k,l}(w), ∂_e^if_{k,l}(w), defined with the base point w, are the values at w of f := f_{k,l} and its derivatives, constructed with the base point w^0; this f is analytic on 𝔓(w^0,ϰ_{m-1}) ⊃ T.
 (3) *e = V_x:* |∂_e^2E_n| <= R_m^C, |∂_e^2ξ_n^{(j')}| <= 8ρ_{(j')}^{3/4}e^{8pX_{j'-1}} <= 1, |∂_e^2ν_n^{(j',i')}| <= 8e^{-(95p^2-8p)X_{j'}} <= 1; so ∂_ef varies on T by at most 𝔪κR_m^Cϰ'_m <= 𝔰_V/2, |∂_ef| >= 𝔰_V/2 on T, and |{t ∈ T : |f| < γ_m}| <= 4γ_m/𝔰_V <= R_m^Ce^{-3pX_m}. 
  *e = τ_n, n ∈ S^(j):* the derivatives of order p+1 on T are: |∂_e^{p+1}ξ_{n'}^{(j)}| = ρ_{(j)}^{p+1}|∂_{J_n}^{p+1}∂_{n'}Z_j| <= ρ_{(j)}^{p+1}e^{(20p^2+3)X_{j-1}} by (4.4); |∂_e^{p+1}ξ_{n'}^{(j')}| <= (p+1)!(2/ϰ_{j'-1})^{p+1}ρ_{(j')}^{3/4} <= ρ_{(j)}^pe^{-700p^2X_{j'-1}} for j' > j; |∂_e^{p+1}ν_{n'}^{(j',i')}| <= (p+1)!(2/ϰ_{j'})^{p+1}e^{-95p^2X_{j'}} <= ρ_{(j)}^pe^{-80p^2X_{j'}} for j' >= j. The sum over n' of all this is <= ρ_{(j)}^pe^{-X_j/2}, so ∂_e^pf varies on T by at most 𝔪κρ_{(j)}^pe^{-X_j/2} <= 𝔰_j/2. So |∂_e^pf| >= 𝔰_j/2 on T, and by Lemma G2
   |{t ∈ T : |f| < γ_m}| <= C_p(2γ_m/𝔰_j)^{1/p} <= C(e^{-3pX_m}e^{pX_m}(3R_m)^{dp})^{1/p} <= R_m^Ce^{-2X_m}.
 (4) So the e-section of ℬ_{k,l,e} has Lebesgue measure <= ((2V_*+1)/ϰ'_m+1)(|B_m|^2+1)R_m^Ce^{-2X_m}. V_x has a density <= D_0 and is independent of the other coordinates. By Fubini, the sum over the triples and (F 1.2)
  Prob(ℬ_m) <= 𝔢_me^{5pX_{m-1}-2X_m} = e^{(1/100+5p/b-2)X_m} <= e^{-X_m}. ∎

## 6. Almost every V, and the limit

**6.1 Section 7 of BLIND-F.md is unchanged.** By Lemma F1 (with 1.4) and Lemma G6 Prob((𝓛_m) fails for some m, or w ∈ ℬ_m for some m) <= Σ_m(R_m^{-3}+e^{-X_m}) <= L^{-2}; Markov's inequality and Borel-Cantelli over L = 2^i give, for almost every V, a number L(V) such that for all L = 2^i >= L(V) the set T_V := {τ ∈ [1,2]^S : w = (V,τ) ∈ 𝒢_m for all m} has measure >= 1-L^{-1/2} and (𝓛_m) holds for all m. We take L(V) >= max(L_*,L_1(V)). So (i) holds by 1.4. From now on w = (V,τ) with τ ∈ T_V is fixed.

**6.2 Section 8 of BLIND-F.md with the new exponents.** Ξ_m, U_m, U, y_{m,M}, y_m are defined as there. The general displacement bound on D_{m+1} is |θ_n^♯-θ_n| <= e^{-14X_m} (Lemma F6: 𝔢_ms_m^{-2}|G_j| <= e^{-(17p-1.2)X_m} per step; KAM: e^{-92p^2X_{m+1}}).
 - *[F 8.1].* (F 8.2): the i_* KAM maps displace by <= i_*e^{-92p^2X_{m+1}}; with ς := 2ρ_{(m+1)}^{1/2} and (4.1)
  |θ'_n-θ_n| <= i_*e^{-92p^2X_{m+1}}+e^{-80p^2X_m}ς+e^{6pX_m}ς^2,  |I'_n| <= 2e^{-2X_{m+1}}+ς^3,  |z'_a| <= R_{m+1}^C(ς+ς^2),
  and these are <= η_{m+1}, η_{m+1}r_m^2, η_{m+1}r_m with η_{m+1} = e^{-X_{m+1}/3}, because 6pX_m <= (6/1000)X_{m+1} and r_m^{-2} = e^{(5/4)X_m} <= e^{X_{m+1}/800}. The rest of 8.1 (convergence of U_m and of y_{m,M}, (F 8.4), (F 8.5)) uses only (F 8.2), (F 8.3), (S4), (F 8.1) and is unchanged. Thus U : T^S -> l^2(Z^d) is continuous, |U(θ)_x| <= exp(-|x|_∞^β/3), sup_θ||U(θ)|| <= Σ_je^{-R_j^β/3} -> 0.
 - *[F 8.2]* (injectivity): unchanged. This proves (ii).
 - *[F 8.3]* (frequencies): |ω_n-E_n| <= Σ_{j>=max(1,m-1)}(ρ_{(j)}^{3/4}+i_*e^{-95p^2X_j}) <= exp(-R_{m-1}^β/2) for n ∈ S^(m). If 0 ≠ k is finitely supported, choose m with supp k ⊂ S^(<=m), |k|_w <= K_m. Then |k·ω^{(m,0)}| >= γ_m = e^{-3pX_m} by (SD_m), and |k·(ω-ω^{(m,0)})| <= K_m(e^{-94p^2X_m}+2e^{-(3/4)X_{m+1}}) < e^{-3pX_m}, since (3/4)b >= 750p^2 > 3p+1. So k·ω ≠ 0. This is (iii).
 - *[F 8.4]* (the equation): with the changes in 2.1. The vector field of P_m^{<=2} is estimated as before (ϵ_{m,i_*} = e^{-(3/2)BX_{m+1}}, B >= 100). The functions 𝒯_m, Q_m^∂, P_m^{>=3} have order >= 3, so their vector fields vanish on the torus I = 0, z = z̄ = 0. This is (iv).
 - *[F 8.5]* (Fourier-Bohr coefficients), n ∈ S^(j): 
  |y^♭-0_j(φ)|_∞ <= 4η_{j+1}+i_*e^{-92p^2X_j} <= e^{-90p^2X_j}.  (a) is unchanged. (b): |q_n^♯-ρ_n^{1/2}e^{-iφ_n}| <= 4ρ_{(j)}+ρ_n^{1/2}(e^{-90p^2X_j}/ρ_n+e^{-90p^2X_j}) <= 10^{-3}ρ_n^{1/2}. 
  (c), n ∈ 𝒫_{j-1}, j >= 2: by (4.1) with ς = 2ρ_{(j)}^{1/2}
   |θ_c^♯-φ_c| <= e^{-90p^2X_j}+2e^{-80p^2X_{j-1}}ρ_{(j)}^{1/2}+4e^{6pX_{j-1}}ρ_{(j)},  |I_c^♯| <= e^{-90p^2X_j}+8ρ_{(j)}^{3/2},  |v_a^♯-v_a^0| <= R_j^C(4ρ_{(j)}+e^{-89p^2X_j}).
  As ρ_{(j)}^{1/2} = e^{-(b/2)X_{j-1}} <= e^{-500p^2X_{j-1}}, the point y_{j-1}(φ) differs from y^0(φ), in the variables θ, I/r_{j-1}^2, z/r_{j-1}, z̄/r_{j-1}, by at most e^{-70X_{j-1}}ρ_{(j)}^{1/2}; so |δ_n(y_{j-1}(φ))-δ_n(y^0(φ))| <= 10^{-4}ρ_n^{1/2}. The computation of the Fourier coefficient of δ_n(y^0(φ)) at e^{-iφ_n} (<= 2·10^{-3}ρ_n^{1/2}) does not use the nonlinearity. 
  (d): the coefficient of φ_n differs from that of ψ_n by <= ||φ_n-ψ_n|| <= e^{-νℓ_{j-1}/3} <= ρ_n^{1/2}/100, by (1.2). 
  Together: the Fourier-Bohr coefficient of <φ_n,u(t)> at e^{-iω_nt} differs from ρ_n^{1/2}e^{-iθ_n} by at most ρ_n^{1/2}/50. This is (v), with C = 1. **Theorem G is proved.** ∎

[END OF PART 3 OF 4]

THEOREM G — BLIND-G.md, PART 4 OF 4 (section 7)
=====
## 7. Rereading as a hostile referee

**7.1 Which quantity depends on which part of V and of τ.** The list of [F 9.1] remains true word for word (the new exponents, h_m, and μ, p, f are deterministic). The point which matters for section 5: 
 - Z_j, G_i, Φ_j^B depend on V|_{Λ_j} and on τ_c with c ∈ S^(<=j-1) ONLY; the actions ρ^{(j)} enter only when the new angles are introduced (Γ_j). So ∂_{τ_c}^pξ_n^{(j)} is exactly ρ_{(j)}^p∂_{J_c}^p∂_nZ_j(0,ρ^{(j)},0) for c ∈ S^(j): there is no contribution of the kind "Z_j moves with τ_c", for any order of the derivative.
 - The coefficients of 𝒯_{j-1} in the old actions and in J_a, a ∈ 𝒫_{j-1}, depend on τ_{c'}, c' ∈ S^(<=j-1), not on τ_c, c ∈ S^(j). They are constants for the derivative ∂_{τ_c}^p.
 - Later shifts (stages j' > j, and all KAM shifts ν^{(j',i')}, j' >= j) do depend on τ_c. They are controlled by Cauchy's estimate of order p, which costs ϰ^{-p} = e^{4p^2X}. This is why b, B, 𝔪 are proportional to p^2: ρ_{(j')}^{3/4}ϰ_{j'-1}^{-p} = e^{(4p^2-3b/4)X_{j'-1}} and e^{-95p^2X_{j'}}ϰ_{j'}^{-p} must be much smaller than ρ_{(j)}^p.
 - y_x and the V-derivatives: as in BLIND-F.md. The derivative ∂_{V_x} is used only at sites x ∈ supp ψ_{n*} ⊂ B_{j-1}∪B_j, where the corrections are <= e^{-X_{j-1}/2}, not at sites far outside.

**7.2 The measure of the resonant set for p >= 2.**
 - A lower bound for the p-th derivative gives only the measure (γ/𝔰)^{1/p}. With 𝔰 = ρ_{(m)}^pR^{-C} and γ_m = e^{-3pX_m} this is e^{-2X_m}R^C, as for p = 1. So γ_m has to be much smaller than ρ_{(m)}^p. The choice γ_m = ρ_{(m)}^{3p} leads to ϰ_m = e^{-4pX_m} (F 5.1) and s_m = e^{-10pX_m} (the bracket factor s_m^2γ_m^{-1} must be small); Cauchy's estimate of order p then costs ϰ^{-p} = e^{4p^2X}, and this is paid by b ~ p^2.
 - The p-th derivative must not vary on the interval T. Its variation is governed by derivatives of order p+1: own part ρ_{(j)}^{p+1}e^{(20p^2+3)X_{j-1}}, small against ρ_{(j)}^p; checked in (3) of Lemma G6. In the case e = V_x only first and second derivatives are used, as before.
 - Lemma G5 is a statement at the real point w and uses the objects constructed with the base point w; Lemma G6 (2) transfers the values f, ∂_ef, ∂_e^pf to the analytic function constructed with w^0. For this one needs that f^{(w)} and f^{(w^0)} coincide on a set with inner points in the direction e, not only at w: both are analytic on a neighbourhood of w, and by (S6) they coincide at every real parameter w' in both polydiscs [(S6) compares the functions constructed from two base points with equal centre data at all real points of the intersection of the two polydiscs, not only at base points]. So all derivatives at w coincide.
 - The number of intervals (e^{5pX_{m-1}}, 5p/b <= 1/200), of centre data and of triples (k,l,e) is e^{O(X_m/100)}.
 - Is the alternative of Lemma G5 complete? k ≠ 0 is needed (n* ∈ S^(<=m)); combinations with k = 0 are not in (SD_m), they are treated by (P5) (Lemma F5). l may be large compared with k: it enters y_x and the τ-derivative with the same coefficients (p+1), n ≠ n*.

**7.3 The terms of degree 3,...,2p+1 which the old torus produces in the new modes** (order in our counting: q, q̄ have order 1, I has order 2).
 - At the beginning of stage m+1 they are contained in P_m^{>=3} (dependence on the old angles or non-resonant) and in 𝒯_m (resonant: monomials in I_n, n ∈ S^(<=m), and J_a, a ∈ 𝒫_m). They contain only modes of 𝒫_m; no mode of 𝒥_m or of the new ring occurs in P_m, 𝒯_m (S3).
 - The part in P_m^{>=3} is <= e^{-(B-6p)X_m} on the domain of size r_m. It is not small compared with powers of ρ_{(m+1)}; it is removed by the Birkhoff steps with the divisors k·ω^{(m)}+l·μ^{(m)} (k ≠ 0, l ∈ Z^{𝒫_m}, (SD_m)) and l·μ^♮ (k = 0). In the first case type (I) guarantees l ∈ Z^{𝒫_m}. 
 - The part in 𝒯_m is NOT small: the coefficient of J_aJ_{a'} is of size ρ_{(m)}^{p-1}, that of J_a^2I_n of size ρ_{(m)}^{p-2}, etc., whereas the coefficients of the new nonlinearity appear only in degree p+1. So for p >= 2 the frequency of a mode a ∈ 𝒫_m has first derivatives of size ρ_{(m)}^{p-1} in the new actions, which are much larger than the contribution ρ_{(m+1)}^{p-1} of the new nonlinearity. Nothing about them is used except the sup norm of 𝒯_m in (S2); they are kept in Z_{m+1} and are killed by ∂_{J_c}^p∂_n.
 - What must be controlled: the terms of degree p+1 in (I,J) of Z_{m+1}. By Lemma G3 they are those of 𝒯_m, plus the averaged new nonlinearity, plus e^{-80p^2X_m}. A possible danger: iterated brackets of 𝒯_m (large) with G_j. In each such bracket there is at least one factor G_j, and G_j is built only from E^{(j)}, i.e. from P_m, not from 𝒯_m, because 𝒯_m is a function of (I,J) alone. So each term contains at least one factor e^{-(B-6p)X_m}; the loss is at most e^{4pX_m} per step and 2p-1 steps.
 - ∂_{J_c}^p∂_n of 𝒯_m^{(2p+2)} for c ∈ 𝒫_m is the constant p!λ(p+1-pδ_{cn})G_{cn} without the sites B_m^∂, by Lemma G4 for the preceding stage; the sites of B_m^∂ are added by 𝒱_{m+1}. The transport is over one stage only.
 - Mixed derivatives with old variables: n ∈ S^(<=m) is allowed in D_{m+1}(c,n) (derivative p times in J_c, once in I_n): this gives the shift of an old frequency. It is of the same order ρ_{(m+1)}^p and has to be included, since k may live mainly on the old modes.

**7.4 Constants which must not depend on the step or on the number of modes.** [F 9.5] applies. New: the numbers p!, C_p, (p+1)!, 2^{2p+2} from homogeneity, i_* <= C(1+log p), 𝔪 = 300p^2, 1/μ. All depend on p, μ only and are absorbed by L >= L_* (F 1.2). In Lemma G3 there are 2p-1 steps and a bounded number of brackets per step (order <= 2p+2). (P5) is used with M = 300p^2: C_6 and L_* depend on it. A depends only on β, p. The number of modes enters only as R_{m+1}^C, through sums over n ∈ S^(<=m)∪𝒬_{m+1} and over monomials of order <= 𝔪.

**7.5 The rate μ.** It enters in four places: (1.3), (1.4) (decay of χ_n, ψ_n), the width h_m = (4B/μ)X_{m+1} of the truncation, the error e^{-μℓ_m/8} at the interfaces, and ν = μ/8 in (i). Since X_{m+2} << ℓ_m << R_m, a factor 1/μ changes only L_*. No smallness of ε is used outside (Loc) and (P2)-(P5). For complex V the rate is μ/2 (1.4). The threshold rule of [E 2.2] uses only sums of |χ_n(x)||χ_n(y)|.

**7.6 The function f.** Only f holomorphic near 0 and f(t) = λt^p+O(t^{p+1}), λ ≠ 0 real, are used. The actions are so small that u_xū_x stays in the disc of holomorphy: |u_xū_x| <= e^{-(2/3)X_1}. The remainder O(t^{p+1}) contributes to Z_{m+1} only from degree p+2 on; there it is multiplied by ρ_{(m+1)}e^{(20p^2+3)X_m} << 1 in Lemma G4.

**7.7 Could the p-th derivative hide a loss for large k?** f_{k,l} is linear in (k,l). All estimates in Lemmas G5, G6 are relative to κ = max|k_n|, and |l|_1 <= 𝔪. The number of terms in Σ_nk̂_n(...) enters only through Σ_n of the coefficients, which are estimated as sums over all n. So |k| up to K_m is harmless.

**7.8 Quantifiers, comparison with the statement.** Scales R_m = A^mL, ℓ_m = R_m^{(1+β)/2}, A = A(β,p) and the law ρ_n^0 = exp(-R_m^β) are those of the statement. ν = μ/8 (if μ > 1 in (Loc), replace μ by 1). For fixed ε, f, β: a null set of V; for the other V all L = 2^i >= L(V); then A, S^(m), ψ_n, E_n (depending on V, L), then T_V, then ω, U. Proved in addition: C = 1 in (v), and the approximation of <ψ_n,u(t)> by ρ_n^{1/2}e^{-i(θ_n+ω_nt)} for all t up to 10^{-3}ρ_n^{1/2} for all n outside ∪_m𝒫_m. Not claimed: every τ; a description of the exceptional τ; β = 1; (Loc) itself; f only smooth.

**7.9 Numerical checks** (small python/C programs; they are not part of the proof).
 (1) All relations between exponents in sections 4, 5, 6 with exact fractions, for p = 1,...,40, 50, 100, 1000 and b = 1000p^2, 1500p^2, 2000p^2: 88557 inequalities, all true. The tightest ones are those for p = 1, e.g. 11p^2 > 9p+1.9 (bound of |G_2|).
 (2) Lemma G1 with exact rational arithmetic, three modes, p = 1,2,3,4: true.
 (3) The coefficient of the twist of order p in the nonlinear dynamics: six sites, ε = 0.25, two random V, f(t) = t^p, p = 2 and 3. Quasi-periodic solutions with prescribed actions were computed by iteration (all six modes excited), the frequencies were measured, and the p-th divided differences of ω_n in ρ_c were formed. p! times the divided difference agrees with p!λ(p+1-pδ_{cn})Σ_xψ_c^{2p}ψ_n^2 for all 36 pairs (c,n), up to 5·10^{-4} (p = 2) and 10^{-3} (p = 3) of the largest entry in the first sample, 2·10^{-5} and 4·10^{-5} in the second one. [In the first sample 2E_0+E_5-2E_1-E_2 = 3.7·10^{-4}, a small divisor of order 6; for ρ_c = 10^{-12} it disturbs the measurement of ω_c, so the smallest node of the differences was ρ_c = 10^{-5}.]

[END OF PART 4 OF 4]

THEOREM G: complete. 19:33 UTC. All 4 parts of BLIND-G.md are sent. I compared the sent messages with the file by a script: identical, apart from white space. They replace the interim state planned for 21:00 UTC.

VERDICTS (all under (Loc) with an arbitrary rate μ > 0, no smallness of ε used outside (Loc) and (P2)-(P5)):
- Could it be false for p >= 2? No, it is true (section A).
- p = 1, f analytic: (i) RECONSTRUCTED; (ii)-(iv) RECONSTRUCTED; (v) RECONSTRUCTED.
- p >= 2: (i) RECONSTRUCTED; (ii)-(iv) RECONSTRUCTED; (v) RECONSTRUCTED.
Choices: ν = μ/8 (μ <= 1 wlog), A = least natural number with A^β >= 1000p², C = 1 in (v); scales and law of ρ_n^0 as in your statement. 
Quoted, not proved: (Loc), (P2)-(P4), (P5) with M = 300p², and everything cited by number from BLIND-E.md and BLIND-F.md.

THE IDEA FOR p >= 2, in one line: differentiate k·ω p times in ONE variable τ_c. This kills all terms of degree <= p in the actions, including the large ones produced by the old torus, and gives in degree p+1 the constant p!λ[(p+1)Σ_xψ_c^{2p}y_x - p k_cΣ_xψ_c^{2p+2}], y_x = Σ_n k_nψ_n(x)². If all y_x are small on supp ψ_c, the second term is not; if some y_x is not small, use ∂_{V_x}. The sublevel sets then have measure <= C(γ/ρ^p)^{1/p}, which is paid for by γ_m = ρ_{(m)}^{3p} and A^β ~ p².

WHERE AN ERROR WOULD MOST LIKELY HIDE (check these first):
1. Lemma G3: in the Birkhoff steps of orders 3,...,2p+1 the generating functions come only from P_m, never from 𝒯_m (large, but a function of the actions alone); so the terms of degree p+1 in the actions are those of 𝒯_m plus the averaged new nonlinearity plus e^{-80p²X_m}.
2. Lemma G4, case c ∈ 𝒫_{j-1}: transport of the twist through one stage, with the boundary sites B_{j-1}^∂ added by the new nonlinearity.
3. Identity (3.1) and Lemma G5, in particular that k_c is a mode with |k_c| = max|k_n|, and that l enters with the coefficient p+1.
4. Lemma G6: exponent 1/p, variation of the p-th derivative on the intervals T, and A^β >= 1000p².
5. Section 1.4: the weighted norm with rate μ/2 for complex V.

The numerical checks (7.9) support the exponents and the coefficient p!λ(p+1-pδ_{cn})Σψ_c^{2p}ψ_n², they are not part of the proof.

I use the remaining time for one more independent rereading of the whole text against BLIND-F.md. You will hear from me only if I find something that has to be corrected.

THEOREM G: the second rereading is finished (19:38 UTC), with NO correction. The four parts of BLIND-G.md, as sent, are final. The verdicts stay: (i), (ii)-(iv), (v) RECONSTRUCTED for p = 1 with analytic f and for p >= 2, all under (Loc).

What I did: I went through sections 1-6 again, line by line, with the full text of BLIND-F.md next to it (not from memory). I looked mainly at Lemmas G3, G4 (case c ∈ 𝒫_{j-1}), G5, G6, the KAM exponents of 4.4, and the limit in 6.2. I also wrote the tightest exponent relations into a second script, independent of the first one, with explicit allowances for the sub-exponential factors: 5022 checks, no failure. The tightest relation is still 11p² > 9p + 1.9 at p = 1 (the bound of |G_2|).

This was my own rereading, so it does not replace an independent check by you. BLIND-E.md was not reread this time; its lemmas are used as quoted in BLIND-F.md, with the changes of rate in section 1.4.

I am done with Task 5.
