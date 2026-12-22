<!-- Blind reconstruction for P263, density of states at finite scales (Theorem E). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-ea5d0579-0474-52a5-ab9f-60f4a8702e3f) that saw only
the statement, not our proof; sent in parts, last one 13:47 UTC, 22 December 2026, joined here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md -- independent ("blind") proof

Statement saved: Tue Dec 22 2026, 13:26 UTC (word for word, from the task).

## 0. Statement (verbatim)

SETTING. V_n (n in Z) are independent, P(V_n = 1) = P(V_n = -1) = 1/2, and H = Δ + λV on l^2(Z), where Δ is the sum of the two shifts and λ > 0. 𝒩 is the integrated density of states of H and L(E) >= 0 its Lyapunov exponent.
S = R/2πZ, e(θ) = (cos θ, sin θ). For g in SL_2(R) the map τ_g of S is the action on directions, g e(θ) = |g e(θ)| e(τ_g θ), so τ_g'(θ) = |g e(θ)|^{-2}. ρ_g f = (τ_{g^{-1}}')^{1/2} f∘τ_{g^{-1}} is the unitary representation on L^2(S). "f has spectrum in M" means that the Fourier coefficients f^(n) vanish for n not in M. For real E let g_+ and g_- be the matrices [[E+λ, -1],[1, 0]] and [[E-λ, -1],[1, 0]].

HYPOTHESIS (G), a spectral gap in a window of frequencies. It is to be used as a known fact, do not try to prove it: for every 0 < τ < 1 there is λ_0(τ) > 0 such that, with m = ⌈8/τ⌉ + 3, for all 0 < λ < λ_0(τ), all real E, all N_2 >= λ^{-m} and all f in L^2(S) with spectrum in λ^{-m} <= |n| <= N_2
    ||f - ρ_{g_+} f|| + ||f - ρ_{g_-} f|| >= λ^τ (log N_2)^{-5} ||f||.

THEOREM. Assume (G). Let 0 < δ < 1 and let k >= 1 be an integer. There are λ_0 > 0 and C (depending on δ and k) such that for every 0 < λ < λ_0 there are functions 𝒩_λ and L_λ in C^k([-2+δ, 2-δ]) with C^k norms at most λ^{-C} and
    |𝒩(E) - 𝒩_λ(E)| <= exp(-λ^{-1/12}),   |L(E) - L_λ(E)| <= exp(-λ^{-1/12})   for all |E| <= 2-δ.

(The exponent 1/12 is not important: a proof with some other absolute constant c > 0 in place of 1/12 counts as a complete reconstruction; say which one you get.)

Standard facts may be used without proof: Furstenberg's theorem, the Thouless formula, Sobolev and interpolation inequalities, properties of the Hilbert transform, spectral theory of ergodic Schroedinger operators.

## 1. Verdict

RECONSTRUCTED. The proof below is complete and gives the exponent 1/12 of the statement; the same proof gives every c < 1/10, and with one extra observation (Remark A in §12) every c < 1/5.

Idea in five lines. After conjugation by a fixed bounded matrix the two maps are u_{±ε}R_φ (rotation plus a shear of size ε ~ λ). The stationary density solves (1-P)f = 0 with P the transfer operator on densities. 1-T (T = the same average for the unitary representation) is coercive on high frequencies by (G), with constant γ² where γ = λ^τ(log N_2)^{-5}, and d^s/dθ^s intertwines P and T up to an error Cλ, which is smaller than γ² as long as log N_2 <= λ^{-b}, 10b + 2τ < 1. The low frequencies |n| <= Cλ^{-m} are controlled, with polynomial loss, by the contraction of the projective dynamics in a Hölder-dual norm; this needs a lower bound for the growth of |g_n...g_1 x| that is uniform near E = 0. So the equation truncated at frequency N ~ exp(λ^{-b}) can be solved with polynomial bounds in every Sobolev norm, the solution is smooth in E, and the truncation error is λ^{-C}/N.

## 2. Could the statement be false?

I looked for contradictions first.
(a) E = 0. There g_± are perturbations of a rotation by π/2, all frequencies n ≡ 0 mod 4 are resonant at λ = 0, and the usual second order formula L ≈ ε²/8 fails (Kappus-Wegner anomaly). One finds L(E) = λ²Φ(E/λ²) + ... for |E| ~ λ² with a non-constant Φ (numerically Φ(0) = 0.114, Φ(∞) = 0.125). Hence (heuristically) ||L_λ||_{C^k} must be at least of order λ^{2-2k} near E = 0. This is no contradiction, since the C in λ^{-C} may depend on k. What is needed is that (1-P)^{-1} on low frequencies is only polynomially large, uniformly near E = 0. This is true (Lemma 4 below; numerically λ²||(1-ΠPΠ)^{-1}|| ≈ 0.35 at E = 0, λ = 0.2, 0.1, 0.05, and less elsewhere).
(b) C^k norms. The obstruction to smoothness of 𝒩 for Bernoulli potentials that I know (from memory: 𝒩 is not Hölder of order > 2log2/arccosh(1+λ)) only limits k <~ λ^{-1/2}; for fixed k and small λ there is no conflict. Moreover the statement does not claim that 𝒩 is C^k, only that this is so up to exp(-λ^{-1/12}). That λ_0 depends on k is necessary for this method: numerically, at λ = 0.4 the inverse of 1-ΠP in the H³ norm grows with the truncation N (from 68λ^{-2} at N = 100 to 545λ^{-2} at N = 300, E = 0), at λ <= 0.1 it does not.
(c) If (G) failed for some E the theorem would be empty, not false.
So I tried to prove it, and the proof goes through.

## 3. Conventions and order of the constants

δ in (0,1) and k >= 1 are fixed. J := [-2+δ/2, 2-δ/2] is slightly larger than I := [-2+δ, 2-δ], so that differentiation in E at the end points of I is harmless. Always E in J, E = 2cos φ, φ = φ(E) in (0,π), so sin φ >= s_* := (1-(1-δ/4)²)^{1/2} > 0. Put ε = ε(E) := λ/sin φ; then λ <= ε <= λ/s_*.
C, c > 0 and O(...) depend only on δ and k (not on E, λ) and may change from line to line. "λ small" means 0 < λ < λ_0 with λ_0 depending only on δ, k; in particular ε <= 1/2 and λ_0 <= λ_0(1/24), the number from (G).
|| || and <f,g> = ∫ f ḡ dθ refer to L²(S,dθ); e_n(θ) = e^{inθ}; f^(n) = (2π)^{-1}<f,e_n>; D = d/dθ. If f^(0) = 0 and s = 0,1,2,... put ||f||_s := ||D^s f||, which is nondecreasing in s. "Even" means π-periodic. Since τ_g(θ+π) = τ_g(θ)+π, all operators below preserve evenness. 𝔼 is the expectation over the signs V_1, V_2, ....
u_a := [[1,a],[0,1]], R_φ := rotation by φ. P_g f := τ_{g^{-1}}' · f∘τ_{g^{-1}} is the push-forward of densities, ∫ψ P_g f = ∫(ψ∘τ_g) f.

(3.1) |u_a e(θ)|² = 1 + a sin2θ + a² sin²θ.
(3.2) τ_{u_a}(θ) = θ + s_a(θ), where s_a(θ) in (-π,π) is real-analytic in (a,θ), π-periodic in θ, s_0 = 0 and s_a = 0 on πZ. From cot τ_{u_a}(θ) = cot θ + a one gets s_a(θ) = -a sin²θ + O(a²) for |a| <= 1.

Choice of constants, in this order: δ, k; then s_*, K := 2/s_*; then τ := 1/24 and m := ⌈8/τ⌉+3 = 195 (absolute numbers); then, for given λ,
    N_2 := exp(λ^{-9/100}),   γ := λ^τ (log N_2)^{-5} = λ^{1/24+9/20} = λ^{59/120},
    N_1 := 2Kλ^{-m},   N := ⌊N_2/(2K)⌋.
(3.3) γ² = λ^{59/60} >= λ and λ/γ² = λ^{1/60} -> 0.
N_1, N_2, N, γ do not depend on E. λ_0 is chosen at the very end, after all C's.

## 4. Step 1: conjugation to a small perturbation of a rotation

LEMMA 1. A = A_E := (sin φ)^{-1/2} [[sin φ, cos φ],[0, 1]] is in SL_2(R), A^{-1} g_± A = h_± := u_{±ε} R_φ, and ||A||² <= K.
Proof. g_± = u_{±λ} g_0 with g_0 = [[2cos φ, -1],[1, 0]]. Both g_0 A and A R_φ are equal to (sin φ)^{-1/2} [[sin 2φ, cos 2φ],[sin φ, cos φ]]. And A^{-1} [[0,1],[0,0]] A = (sin φ)^{-1} [[0,1],[0,0]], so A^{-1} u_{±λ} A = u_{±ε}. Finally ||A||² <= ||A||_{HS}² = 2/sin φ. ∎

Notation: P = P_E := ½(P_{h_+} + P_{h_-}), T = T_E := ½(ρ_{h_+} + ρ_{h_-}), Mψ := ½(ψ∘τ_{h_+} + ψ∘τ_{h_-}). So ∫ψ Pf = ∫(Mψ)f, ∫Pf = ∫f, M1 = 1. Put σ_± := τ_{h_±^{-1}}, that is σ_±(θ) = τ_{u_{∓ε}}(θ) - φ. By (3.2)
(4.1) σ_±' = 1 + O(ε),   D^i σ_± = O_i(ε) for i >= 2.

## 5. Step 2: hypothesis (G) in the new coordinates

LEMMA 2. For small λ, all E in J and all F in L²(S) with spectrum in N_1 <= |n| <= N:
(5.1)  Σ_± ||F - ρ_{h_±}F|| >= (γ/2)||F||,
(5.2)  Re<F - TF, F> >= (γ²/32)||F||².
Proof. Let G := ρ_A F. As ρ is a unitary representation and g_± = A h_± A^{-1}, we have ||G|| = ||F|| and ||G - ρ_{g_±}G|| = ||F - ρ_{h_±}F||. Now G^(n) = (2π)^{-1}<F, ρ_{A^{-1}}e_n> = Σ_j F^(j) b(j,n) with
    b(j,n) = (2π)^{-1} ∫ (τ_A')^{1/2} e^{iΦ} dθ,   Φ(θ) = jθ - nτ_A(θ).
Here K^{-1} <= τ_A' <= K because |Ae(θ)| lies between ||A||^{-1} and ||A||, and all derivatives of τ_A are bounded uniformly in E in J (compactness). If |j| >= 2K|n|, j ≠ 0, then |Φ'| >= |j| - K|n| >= |j|/2; if |n| >= 2K|j|, n ≠ 0, then |Φ'| >= |n|/K - |j| >= |n|/(2K). In both cases |Φ'| >= c(|j|+|n|), and |D^iΦ| <= C|n| for i = 2,3,4. Integrating by parts three times (∫ a e^{iΦ} = i∫ (a/Φ')' e^{iΦ}) gives |b(j,n)| <= C(|j|+|n|)^{-3} in both cases.
Frequencies |n| < λ^{-m} of G: if F^(j) ≠ 0 then |j| >= N_1 = 2Kλ^{-m} > 2K|n|, so |G^(n)| <= C Σ_{|j|>=N_1} |F^(j)| |j|^{-3} <= C N_1^{-5/2}||F||, and this part of G has norm <= C λ^{-m/2} N_1^{-5/2}||F|| <= C N_1^{-2}||F||.
Frequencies |n| > N_2 of G: |j| <= N <= N_2/(2K) < |n|/(2K), so |G^(n)| <= C|n|^{-3} N^{1/2}||F||, and this part has norm <= C N^{1/2} N_2^{-5/2}||F|| <= C N_2^{-2}||F||.
Thus G = G_1 + G_2, G_1 has spectrum in λ^{-m} <= |n| <= N_2, and ||G_2|| <= Cλ^{2m}||F|| <= (γ/10)||F|| for small λ. By (G), applied with τ = 1/24 to G_1 (note N_2 >= λ^{-m} for small λ, and γ <= 1),
    Σ_±||G - ρ_{g_±}G|| >= Σ_±||G_1 - ρ_{g_±}G_1|| - 4||G_2|| >= γ||G_1|| - 4||G_2|| >= γ||G|| - 5||G_2|| >= (γ/2)||G||.
This is (5.1). By unitarity ||F - ρ_hF||² = 2||F||² - 2Re<ρ_hF,F>, so Re<F-TF,F> = ¼Σ_±||F - ρ_{h_±}F||² >= ⅛(Σ_±||F - ρ_{h_±}F||)² >= (γ²/32)||F||². ∎

## 6. Step 3: derivatives almost intertwine P and T

LEMMA 3. For 0 <= s <= k+1, small λ, E in J and smooth f: ||D^s Pf - T D^s f|| <= Cλ Σ_{i<=s} ||D^i f||. In particular ||D^sPf|| <= 2||f||_s if f^(0) = 0, and ||D^s P1|| <= Cλ for s >= 1.
Proof. Let h = h_±, σ = σ_±. By induction on s
    D^s(σ'·f∘σ) = (σ')^{s+1} (D^sf)∘σ + Σ_{i<s} c_{s,i} (D^if)∘σ,
where c_{s,i} is a polynomial in σ', ..., D^{s+1}σ without constant term, each monomial of which contains a factor D^lσ with l >= 2. By (4.1) |c_{s,i}| <= Cε and |(σ')^{s+1/2} - 1| <= Cε. Since ρ_hf = (σ')^{1/2} f∘σ,
(6.1)  D^sP_hf - ρ_hD^sf = ((σ')^{s+1/2} - 1) ρ_hD^sf + Σ_{i<s} c_{s,i}(σ')^{-1/2} ρ_hD^if,
and ρ_h is unitary. The last two claims follow (T D^s1 = 0 for s >= 1). ∎

## 7. Step 4: growth of the products, uniformly in E (also near E = 0)

Write h_{+1} = h_+, h_{-1} = h_-, g_{+1} = g_+, g_{-1} = g_- and X_n(θ) := log|h_{V_n}···h_{V_1}e(θ)|.

LEMMA 4. There are C_5 and λ_0 depending only on δ such that for 0 < λ < λ_0 and n := ⌈C_5λ^{-2}⌉: 𝔼X_n(θ) >= 1 for all E in J and all θ.
Proof. Let θ_0 = θ, θ_j = τ_{h_{V_j}}(θ_{j-1}), α_j = θ_{j-1} + φ. Then θ_j = τ_{u_{V_jε}}(α_j), and X_n = Σ_{j<=n} log|u_{V_jε}e(α_j)| because R_φ is an isometry. α_j depends only on V_1,...,V_{j-1}. Hence by (3.1)
(7.1)  𝔼X_n = Σ_{j=1}^n 𝔼ℓ_ε(α_j),   ℓ_ε(α) := ¼ log[(1+ε²sin²α)² - ε²sin²2α],
(7.2)  ℓ_ε(α) = (ε²/4)(2sin²α - sin²2α) + O(ε⁴) = (ε²/8)(1 - 2cos2α + cos4α) + O(ε⁴).
Let S_q := Σ_{j=1}^n 𝔼e^{iqα_j}, q = 2, 4. We have α_{j+1} = α_j + φ + s_{V_jε}(α_j), and by (3.2) the term of s_{V_jε} that is linear in ε has mean zero given α_j. So 𝔼e^{iqα_{j+1}} = e^{iqφ}𝔼e^{iqα_j} + O(ε²), and summing over j, |1-e^{iqφ}||S_q| <= 2 + Cnε². Here |1-e^{2iφ}| = 2sin φ >= 2s_* and |1-e^{4iφ}| = 2|sin2φ| = 2|E|sin φ >= 2s_*|E|. From now on let n >= 4λ^{-2}, so nε² >= 4. Then
(7.3)  |S_2| <= C'nε²,   |S_4| <= C'nε²/|E|.
Case 1: |E| >= C_3λ² with C_3 := 4C'/s_*². Then |S_4| <= n/4 and (7.2) gives 𝔼X_n >= (ε²/8)(n - 2|S_2| - |S_4|) - Cnε⁴ >= (3/32)nε² - Cnε⁴ >= nε²/16 for small λ.
Case 2: |E| < C_3λ². Then φ = π/2 + O(ε²) (cos φ = E/2). Let χ(α) := cos²2α; so χ' = -2sin4α, |χ'| <= 4|cos2α|, χ'' = -8cos4α = 8 - 16cos²2α. By (3.2), α_{j+1} = α_j + π/2 + O(ε) and
    α_{j+2} = α_j + π + ξ_j + O(ε²),   ξ_j := -ε(V_j sin²α_j + V_{j+1}cos²α_j).
Given α_j, the variable ξ_j has mean 0 and variance ε²(sin⁴α_j + cos⁴α_j), which is in [ε²/2, ε²]. Taylor's formula gives
    𝔼[χ(α_{j+2}) | α_j] >= χ(α_j) + (4 - 8cos²2α_j)(sin⁴α_j+cos⁴α_j)ε² - Cε²|χ'(α_j)| - Cε³ >= χ(α_j) + 2ε² - C_4ε²|cos2α_j| - C_4ε³.
Sum over j = 1..n. As 0 <= χ <= 1 the telescoping sum on the left is at most 2, so 2 >= 2nε² - C_4ε²Σ_j𝔼|cos2α_j| - C_4nε³. Since 2 <= nε²/2 and C_4ε <= 1/2 this gives Σ_j𝔼|cos2α_j| >= n/C_4, and by Cauchy-Schwarz Σ_j𝔼cos²2α_j >= n/C_4². Now 1 + cos4α = 2cos²2α, so (7.2), (7.3) give 𝔼X_n >= (ε²/4)(n/C_4² - |S_2|) - Cnε⁴ >= nε²/(8C_4²) for small λ.
In both cases 𝔼X_n >= c_5nε² >= c_5nλ². Take C_5 := max(4, 1/c_5). ∎

## 8. Step 5: contraction in a weak norm

Let n be as in Lemma 4, Q := 2nλ/s_*, κ := Q^{-2}. So 1 <= Q <= Cλ^{-1}, cλ² <= κ <= 1, and Q >= 2nε for all E in J. Let d(x,y) := |sin(x-y)| <= 1. Since g in SL_2(R) preserves |e(x)∧e(y)| = d(x,y),
(8.1)  d(τ_gx, τ_gy) = d(x,y) |ge(x)|^{-1} |ge(y)|^{-1}.
For even ψ let |ψ|_κ := sup{|ψ(x)-ψ(y)| d(x,y)^{-κ} : x - y not in πZ}. For an even complex measure η on S with η(S) = 0 let ||η||_* := sup{|∫ψdη| : ψ even, continuous, complex-valued, |ψ|_κ <= 1}, and let Pη be its averaged push-forward, ∫ψ dPη = ∫Mψ dη. For f with f^(0) = 0 write ||f||_* := ||f dθ||_*.

LEMMA 5. Let λ be small and E in J.
(a) |M^jψ|_κ <= e(1-κ)^{⌊j/n⌋}|ψ|_κ for all j >= 0 and even ψ.
(b) ||η||_* <= K_0||η - Pη||_* with K_0 := en/κ <= Cλ^{-4}, for every even complex measure η with η(S) = 0.
(c) For even f in L² with f^(0) = 0: ||f||_* <= 3||f||, and |f^(l)| <= |l| ||f||_* for every l.
Proof. (a) M^jψ(x) = 𝔼ψ(τ_{h_{V_j}···h_{V_1}}x). As ||u_{±ε}^{±1}|| <= 1+ε <= e^ε we have |X_j| <= jε for every choice of signs. Let t := κ(X_n(x)+X_n(y)). Then |t| <= 2κnε <= κQ = 1/Q <= 1, so e^{-t} <= 1 - t + t², and by (8.1) and Lemma 4
    𝔼 [d(x_n,y_n)/d(x,y)]^κ = 𝔼e^{-t} <= 1 - 2κ + κ²Q² = 1 - κ   (x_n, y_n = images of x, y under h_{V_n}···h_{V_1}).
So |M^nψ|_κ <= (1-κ)|ψ|_κ. For r < n steps the same quotient is <= e^{2κrε} <= e, so |M^rψ|_κ <= e|ψ|_κ. Combine the two.
(b) For integers B >= 1, ∫ψdη = Σ_{j<B} ∫M^jψ d(η-Pη) + ∫M^Bψ dη. The last term is ∫(M^Bψ - M^Bψ(0))dη, at most |M^Bψ|_κ|η|(S), which tends to 0 as B -> ∞. And Σ_j|M^jψ|_κ <= e n Σ_i(1-κ)^i |ψ|_κ = K_0|ψ|_κ.
(c) |∫ψf| = |∫(ψ-ψ(0))f| <= ||f||_{L¹} <= (2π)^{1/2}||f||. For odd l and for l = 0, f^(l) = 0. For even l ≠ 0, |e^{ilx} - e^{ily}| = 2|sin((l/2)(x-y))| <= |l||sin(x-y)| <= |l|d(x,y)^κ. ∎

## 9. Step 6: the main a priori estimate

Let 𝒳 be the finite-dimensional space of even trigonometric polynomials f of degree <= N with f^(0) = 0, and let Π be the orthogonal projection of L²(S) onto the frequencies |n| <= N. ΠP maps 𝒳 to 𝒳.

PROPOSITION 6. There is C_6 such that for small λ, all E in J, 1 <= s <= k+1 and f in 𝒳: ||f||_s <= λ^{-C_6} ||f - ΠPf||_s.
Consequently 1 - ΠP is invertible on 𝒳 and its inverse has norm <= λ^{-C_6} in each norm || ||_s, 1 <= s <= k+1.
Proof. Put q := f - ΠPf in 𝒳, f = f_l + f_h, where f_l is the part with frequencies |n| < N_1 and f_h the part with N_1 <= |n| <= N. Put F := D^sf_h; then F also has spectrum in N_1 <= |n| <= N and ΠF = F.
High frequencies. By Lemma 3, D^sPf = TD^sf + R with ||R|| <= Cλ||f||_s. As D^sf = F + D^sf_l and F ⟂ D^sf_l,
    <D^sq, F> = <D^sf - D^sPf, F> = <F - TF, F> - <TD^sf_l, F> - <R, F>.
Taking real parts and using (5.2), (γ²/32)||F|| <= ||q||_s + ||f_l||_s + Cλ(||F|| + ||f_l||_s). By (3.3) Cλ <= γ²/64 for small λ. So ||F|| <= (128/γ²)(||q||_s + ||f_l||_s), and with γ² >= λ
(9.1)  ||f||_s <= Cλ^{-1}(||q||_s + ||f_l||_s).
Low frequencies. By Lemma 5(c), ||f_l||_s² = 2πΣ_{0<|l|<N_1} l^{2s}|f^(l)|² <= CN_1^{2s+3}||f||_*². By Lemma 5(b),(c), ||f||_* <= K_0||f-Pf||_* <= 3K_0||f - Pf||. Now f - Pf = q - (1-Π)Pf, and by Lemma 3
    ||(1-Π)Pf|| <= N^{-s}||D^sPf|| <= 2N^{-s}||f||_s.
Hence ||f_l||_s <= CN_1^{s+2}K_0(||q||_s + N^{-s}||f||_s).
Together: ||f||_s <= λ^{-C}(||q||_s + N^{-s}||f||_s), with C depending on k, δ (recall N_1 = 2Kλ^{-195}, K_0 <= Cλ^{-4}). Since N >= N_2/(4K) = exp(λ^{-9/100})/(4K), λ^{-C}N^{-s} <= 1/2 for small λ, and the last term can be absorbed. ∎

## 10. Step 7: approximate stationary density

Let q_E := ΠP_E(1/2π) - 1/2π. It is in 𝒳, and ||q_E||_s <= Cλ for 1 <= s <= k+1 by Lemma 3. Define
    w_E := (1 - ΠP_E)^{-1}q_E in 𝒳,   f_E := 1/2π + w_E.
Then f_E is real, even, ∫f_E = 1, ΠP_Ef_E = f_E, and ||w_E||_s <= λ^{-C} for 1 <= s <= k+1. (f_E need not be positive; this is not used.)

Let ν_E be a probability measure on S/{±1}, lifted to an even probability measure on S, that is stationary for h_±: Pν_E = ν_E. It exists by compactness and is unique by Lemma 5(b) (the difference η of two of them satisfies ||η||_* = 0).

LEMMA 7. For small λ, all E in J and all even C¹ functions ψ: |∫ψdν_E - ∫ψf_Edθ| <= λ^{-C}N^{-1} sup|ψ'|.
Proof. η := ν_E - f_Edθ is even, η(S) = 0, and η - Pη = -(f_E - P_Ef_E)dθ = (1-Π)P_Ef_E dθ since f_E = ΠP_Ef_E. By Lemma 3 ||(1-Π)P_Ef_E|| <= N^{-1}||DP_Ef_E|| <= N^{-1}(Cλ + 2||w_E||_1) <= λ^{-C}N^{-1}. By Lemma 5(b),(c), ||η||_* <= 3K_0λ^{-C}N^{-1}. Finally |ψ|_κ <= (π/2)sup|ψ'|, because dist(x-y, πZ) <= (π/2)d(x,y) <= (π/2)d(x,y)^κ. ∎

LEMMA 8. E -> w_E is C^∞ on J and ||∂_E^jw_E|| <= λ^{-C} for 0 <= j <= k, E in J.
Proof. σ_±(θ) = θ + s_a(θ) - φ(E) with a = ∓λ/sin φ(E); so all partial derivatives of positive order of σ_± in (E,θ) are bounded on J×S uniformly in λ <= λ_0. Hence for i >= 0 and trigonometric polynomials f, ∂_E^i(P_Ef) is a sum of terms c(θ,E)(D^lf)∘σ_±, l <= i, with smooth c whose derivatives are bounded, and
(10.1)  ||D^s∂_E^i(P_Ef)|| <= C Σ_{l<=s+i}||D^lf||.
ΠP_E, |E| < 2, is a smooth family of operators on a fixed finite-dimensional space (N does not depend on E), and so is (1-ΠP_E)^{-1} on 𝒳 for E in a neighbourhood of J. Let w^{(j)} := ∂_E^jw_E in 𝒳. Differentiating (1-ΠP_E)w_E = q_E,
    (1-ΠP_E)w^{(j)} = ∂_E^jq_E + Σ_{i=1}^j binom(j,i) Π(∂_E^iP_E)w^{(j-i)}.
Claim: ||w^{(j)}||_s <= λ^{-C} for 1 <= s <= k+1-j. For j = 0 this is known. If it is true for smaller j, then the right side (which is in 𝒳) has || ||_s-norm <= C + CΣ_{i=1}^j||w^{(j-i)}||_{s+i} <= λ^{-C}, as s+i <= k+1-(j-i); now apply Proposition 6. With s = 1 and j <= k we get ||w^{(j)}|| <= ||w^{(j)}||_1 <= λ^{-C}. ∎

## 11. Step 8: L and 𝒩 as integrals against ν_E, end of the proof

Put ψ_E(θ) := ℓ_{ε(E)}(θ+φ(E)) with ℓ_ε from (7.1) and β_E(θ) := φ(E) + ½[s_{ε(E)}(θ+φ(E)) + s_{-ε(E)}(θ+φ(E))] with s_a from (3.2). Both are even in θ, smooth in (E,θ), with all derivatives bounded on J×S uniformly in λ <= λ_0.

LEMMA 9. For all E in the interior of J: L(E) = ∫ψ_Edν_E and 1 - 𝒩(E) = π^{-1}∫β_Edν_E.
(These are Furstenberg's formula and "IDS = rotation number"; here is a proof.)
Proof. Transfer matrices of Hu = Eu are [[E-λV_j,-1],[1,0]]; as V_j is symmetric, their law is that of g_{V_j}. By Lemma 5(a), osc(M^jψ) -> 0 for even C¹ functions ψ, and ∫M^jψdν_E = ∫ψdν_E, so
(11.1)  M^jψ -> ∫ψdν_E uniformly on S.
L: Conjugation by A does not change the Lyapunov exponent, so L(E) = lim (1/n)𝔼log||h_{V_n}···h_{V_1}||. For any g in SL_2(R), |ge(θ)| >= ||g|||cos(θ-θ_g)| for some θ_g, so log||g|| - log2 <= (2π)^{-1}∫log|ge(θ)|dθ <= log||g||. Hence L(E) = lim (2π)^{-1}∫ (1/n)𝔼X_n(θ)dθ. By (7.1) 𝔼X_n(θ) = Σ_{j<n}(M^jψ_E)(θ), and (11.1) gives the claim.
𝒩: Let H_n be the restriction of H to [1,n], p_j := det(E-H_j), p_0 = 1, p_{-1} = 0. Then p_j = (E-λV_j)p_{j-1} - p_{j-2}, i.e. (p_j,p_{j-1}) = [[E-λV_j,-1],[1,0]](p_{j-1},p_{j-2}), and [[a,-1],[1,0]] = u_aR_{π/2}. Let τ~_a(ω) := ω + s_a(ω) be the lift of τ_{u_a} to R; it is increasing, fixes πZ pointwise and so maps each [lπ,(l+1)π) onto itself. Let ω_0 = 0 and ω_j = τ~_{E-λV_j}(ω_{j-1}+π/2). Then (p_j,p_{j-1}) = r_je(ω_j), r_j > 0. Let E be outside the countable set of all zeros of all p_j, j >= 1 (all choices of signs). Put l_j := ⌊ω_j/π⌋. Then l_{j+1} = ⌊(ω_j+π/2)/π⌋ is l_j or l_j+1, the latter iff ω_j - l_jπ is in [π/2,π); for j >= 1 this means cosω_j sinω_j < 0, i.e. p_jp_{j-1} < 0 (these numbers are not 0). Also l_1 = l_0 = 0. So l_{n+1} is the number of sign changes in p_0,...,p_n, which by Jacobi's rule (leading principal minors) is the number of negative eigenvalues of E-H_n, that is #{eigenvalues of H_n that are > E}. As |ω_{n+1}-πl_{n+1}| <= π and |ω_{n+1}-ω_n| <= 2π, this number is ω_n/π + O(1). Hence 1-𝒩(E) = lim 𝔼ω_n/(πn) if E is also a continuity point of 𝒩.
Now conjugate. Let A~ be the lift of τ_A with A~(0) = 0; A is upper triangular with positive diagonal, so A~ fixes πZ pointwise. The map A~^{-1}∘τ~_{E-λV}(·+π/2)∘A~ is a lift of τ of A^{-1}g_{-V}A = u_{-Vε}R_φ, and so is θ -> τ~_{-Vε}(θ+φ). The two lifts differ by a constant in 2πZ that is continuous in (E,λ) in (-2,2)×R, and at E = 0, λ = 0 (where A = 1, φ = π/2) it is 0; so they coincide. Therefore ϑ_j := A~^{-1}(ω_j) satisfies ϑ_0 = 0, ϑ_j = τ~_{-V_jε}(ϑ_{j-1}+φ), and |ϑ_j-ω_j| <= π. Given ϑ_{j-1}, the mean of ϑ_j-ϑ_{j-1} is β_E(ϑ_{j-1}); so 𝔼ϑ_n = Σ_{j<n}(M^jβ_E)(0), and by (11.1) lim 𝔼ω_n/n = ∫β_Edν_E.
So the second formula holds outside a countable set. The right side is continuous in E (ν_E is weakly continuous by uniqueness of the stationary measure), and 𝒩 is monotone; so it holds for all E in the interior of J. ∎

END OF THE PROOF. For E in J define
    L_λ(E) := ∫ψ_E f_E dθ,   𝒩_λ(E) := 1 - π^{-1}∫β_E f_E dθ,   f_E = 1/2π + w_E.
By Lemma 8 and the bounds for ψ_E, β_E, the derivatives of order <= k of both functions are at most CΣ_{j<=k}(1+||∂_E^jw_E||) <= λ^{-C} on J. By Lemma 9 and Lemma 7, for E in I,
    |L(E)-L_λ(E)|, |𝒩(E)-𝒩_λ(E)| <= λ^{-C}N^{-1} <= λ^{-C} 4K exp(-λ^{-9/100}) <= exp(-λ^{-1/12})
for small λ, because 9/100 > 1/12. ∎

## 12. Remarks

EXPONENT. For c < 1/10 take c < b < 1/10, τ < (1-10b)/2 and N_2 = exp(λ^{-b}); then λ/γ² = λ^{1-2τ-10b} -> 0 and nothing else changes. So the text above proves the theorem with every c < 1/10. (G) is used for one single value of τ only, and only for even f.

REMARK A (every c < 1/5). In Proposition 6 the condition λ << γ² can be replaced by λ << γ. The reason is that the first order term of P - T has the factor ρ_{h_+} - ρ_{h_-}, which is small where the coercivity is small. In detail: by (3.1), σ_±' = 1 ± ε sin2θ + O(ε²). Let F = D^sf_h and 𝒟 := Σ_±||F - ρ_{h_±}F|| >= (γ/2)||F||. By (6.1), D^sPf_h - TF is the sum of
  ½(s+½)ε sin2θ (ρ_{h_+}F - ρ_{h_-}F), of norm <= Cε𝒟;  of O(ε²)||F||;  and of terms bounded by CεΣ_{i<s}||D^if_h|| <= CεN_1^{-1}||F|| <= Cε²||F||.
Also ||D^sPf_l|| <= 2||f_l||_s and Re<F-TF,F> >= 𝒟²/8. So
  ||q||_s||F|| >= Re<D^sf - D^sPf, F> >= 𝒟²/8 - Cε𝒟||F|| - Cε²||F||² - 2||f_l||_s||F|| >= 𝒟²/16 - C'ε²||F||² - 2||f_l||_s||F|| >= (γ²/64 - C'ε²)||F||² - 2||f_l||_s||F||,
and it suffices that C'ε² <= γ²/128 (then (9.1) holds with λ^{-2} in place of λ^{-1}, as γ >= λ). The rest of the proof is unchanged. With N_2 = exp(λ^{-b}) the condition is λ^{1-τ-5b} -> 0, so every b < 1/5 is allowed. (For the exponent 1/12 one then needs (G) only for one τ < 7/12.)

REMARK B (𝒩 from L by the Thouless formula, not needed above). One can also prove only the statement on L (with k+1 instead of k, on J) and deduce the one on 𝒩. Let ζ in C_c^∞(int J), ζ = 1 on J_1 := [-2+3δ/4, 2-3δ/4], u := ζL, u_λ := ζL_λ, and let 𝓗 be the Hilbert transform, 𝓗u(x) = π^{-1}p.v.∫u(t)(x-t)^{-1}dt. For Im z > 0 let w(z) = ∫log(z-E')d𝒩(E') and W(z) = (i/π)∫u(t)(z-t)^{-1}dt. By Thouless, Re w is the Poisson integral of L, and Re W is that of u. So w - W = ic_0 + (i/π)∫(1-ζ(t))L(t)[(z-t)^{-1} + t(1+t²)^{-1}]dt with a real constant c_0. Let Im z -> 0: Im w -> π(1-𝒩), Im W -> 𝓗u a.e. Hence 𝒩 = a - π^{-1}𝓗u a.e. on J_1, with a smooth and ||a||_{C^k(I)} <= C(δ,k) (the derivatives of a are integrals of (1-ζ(t))L(t)(x-t)^{-j-1}, |x-t| >= c, 0 <= L(t) <= log(|t|+3); and a is bounded in L¹(I)). Put 𝒩_λ := a - π^{-1}𝓗u_λ. As 𝓗 is bounded on H^{k+1}(R), which embeds in C^k, ||𝒩_λ||_{C^k} <= λ^{-C}; and ||𝒩-𝒩_λ||_{L²(J_1)} <= ||u-u_λ||_{L²} is super-polynomially small. Since 𝒩 is monotone and |𝒩_λ'| <= Λ = λ^{-C}, a value |𝒩-𝒩_λ|(x) = a_0 forces |𝒩-𝒩_λ| >= a_0/2 on an interval of length min(a_0/(2Λ), δ/8) on one side of x; so the L² bound gives sup_I|𝒩-𝒩_λ| <= CΛ^{1/3}||𝒩-𝒩_λ||_{L²}^{2/3} (when this is < 1). No modulus of continuity of L or 𝒩 is needed.

NUMERICAL CHECKS (python; λ between 0.005 and 0.6; not part of the proof). A^{-1}g_±A = u_{±ε}R_φ: exact to 1e-12. L_λ, 𝒩_λ from the truncated equation with N = 120 against simulation of long products: λ=0.5, E=0.7: L 0.038078 / 0.03811(3), 𝒩 0.614302 / 0.614316(17); λ=0.6, E=1.3: 0.089389 / 0.089395(45), 𝒩 0.720437 / 0.720458(26); λ=0.3, E=0.02: 0.010470 / 0.010478(16), 𝒩 0.503225 / 0.503231(9). 𝒩 also against diagonalisation of 8 random matrices of size 20000 at 4 pairs (λ,E): agreement within 2 standard errors (about 2e-4). Lemma 4: min over θ of 𝔼X_n/(nε²) is >= 0.103 for n = 4λ^{-2}, λ = 0.1, 0.03, 0.01, E = tλ² with t = 0, 0.3, 1, 3, 10, 100. Proposition 6: λ²||(1-ΠP)^{-1}||_s stays <= 0.55 for s = 0..3, λ = 0.1, 0.05, N = 100, 300 (E = 0, λ², 0.5, 1.2).

## 13. Rereading as a hostile referee

1. Uniformity in E. E enters only through φ(E) and ε(E) = λ/sinφ(E), which are smooth on J with bounds depending on δ. A_E and all derivatives of τ_{A_E} are bounded on J. (G) is uniform in E by assumption. Lemma 4 is the only place where E = 0 is special; Cases 1 and 2 together cover J, C_3 depends on δ only, and C_4 is chosen after C_3 and may depend on it. n, Q, κ, K_0, N_1, N, γ do not depend on E, so the truncation Π is the same for all E; this is essential for Lemma 8.
2. Uniformity in λ and order of constants. δ, k -> s_*, K -> τ = 1/24, m = 195 -> C', C_3, C_4, C_5 -> the constants of Lemma 3 (they depend on k) -> C_6 and the exponents in Lemma 8 (finitely many inductions, j <= k) -> λ_0. The only condition that is delicate is Cλ <= γ²/64 with C = C(δ,k) from Lemma 3, that is λ^{1/60} <= c(δ,k). The numbers N_1 = 2Kλ^{-195} and K_0 only cost powers of λ.
3. Is (G) used correctly? Only in Lemma 2, for G_1, which has spectrum exactly in [λ^{-m}, N_2]. (G) says nothing about frequencies below λ^{-m}, nor about ||T|| < 1; I use only coercivity of 1-T (eigenvalue 1), so possible eigenvalues of T near other points of the unit circle (for example i, -1, -i near E = 0) do not matter.
4. Number of iterations. No power of T is used. M is iterated in Lemma 5; the whole Neumann series is summed and costs K_0 = en/κ <= Cλ^{-4}. The error (1-Π)P_Ef_E is multiplied by K_0 once.
5. Where do smooth norms come from? For s >= 1 the gap estimate holds in || ||_s with the same γ, since D^s changes the cocycle weight only by 1+O(λ). The derivative in E costs one derivative in θ; k derivatives need || ||_s for s <= k+1. That is why C depends on k.
6. Truncation. f - Pf = q - (1-Π)Pf is estimated in L² only, by 2N^{-s}||f||_s with s >= 1; for s = 0 this would not be small, and s = 0 is not used.
7. S against S/{±1}. On S there may be several stationary measures; everything is done for even functions and even measures. (G) is applied to F = D^sf_h, which is even; no harm.
8. f_E may be negative somewhere; only ∫f_E = 1 and ΠPf_E = f_E are used.
9. The C^k norm on the closed interval I: the construction works on J, which contains I in its interior.
10. Literature facts used without proof: existence of 𝒩 and L, Jacobi's signature rule, nothing else (Furstenberg's formula and the rotation number formula are proved in Lemma 9; positivity of L is not used, it follows from Lemma 4).

No gap found. Finished: 22 Dec 2026, about 13:50 UTC.
