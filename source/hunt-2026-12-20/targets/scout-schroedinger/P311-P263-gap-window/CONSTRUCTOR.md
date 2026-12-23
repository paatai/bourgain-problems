# P311 and P263: the restricted spectral gap for the Anderson-Bernoulli matrices, without arithmetic conditions, in a window of frequencies; and lower bounds for the cut-off

22 December 2026. Partial results on P311 and P263. The full conjectures (all frequencies above a cut-off) stay open.

## 1. The two conjectures

Notation. S = R/2πZ, e(θ) = (cos θ, sin θ), e_n(θ) = e^{inθ}. For g in SL_2(R) the map τ_g of S is the action on directions, g e(θ) = |g e(θ)| e(τ_g θ); then τ_g'(θ) = |g e(θ)|^{-2}. The unitary representation on L²(S) is ρ_g f = (τ_{g^{-1}}')^{1/2} f∘τ_{g^{-1}}, and ρ_{gh} = ρ_g ρ_h. "f has spectrum in a set M" means \hat f(n) = 0 for n not in M. For E real and λ > 0

  g_± = [[E ± λ, −1],[1, 0]],  ν = ν_{λ,E} = ½δ_{g_+} + ½δ_{g_-},  P_ℓ f = Σ_g ν^{(ℓ)}(g) f∘τ_g = (P_1)^ℓ f.

Bourgain works on P_1(R) = R/Z; a function on P_1(R) is a π-periodic function on S, and the frequency n on P_1(R) is the frequency 2n on S. All results below hold on S, so they hold on P_1(R); the examples in Theorem D are π-periodic, so they are examples on P_1(R).

**(P311)** J. Bourgain, *An application of group expansion to the Anderson-Bernoulli model*, arXiv:1307.6867, (0.12) and Proposition 3: there is K = K(λ) such that

  ‖f − ρ_{g_+}f‖ + ‖f − ρ_{g_-}f‖ > (1/8) λ^τ   if ‖f‖ = 1 and \hat f(n) = 0 for |n| < K,

"Here τ > 0 is arbitrary and fixed, |λ| taken sufficiently small depending on τ". It is proved there for algebraic λ with conditions on degree, height and conjugates (there f ⊥ V, V = [e(nθ); |n| < K]). Section 4, item 1: "One could conjecture a restricted spectral gap of the form (0.12) to be valid without arithmetical assumptions on λ."

**(P263)** J. Bourgain, *On the Furstenberg measure and density of states for the Anderson-Bernoulli model at small disorder*, J. Anal. Math. 117 (2012), 273-295, arXiv:1101.2148, Section 5, (5.6): "It seems reasonable to believe that" ‖P_ℓ f‖ ≤ ½‖f‖ for \hat f(n) = 0 for |n| ≤ K(λ) [the text has |n| > K(λ), an obvious slip, because constants would violate it], "where ℓ is some positive integer independent of λ, or at least ℓ = o(λ^{-2})".

(Both places read in the arXiv sources.)

## 2. Results

**Theorem A (gap in a window, all small λ, all energies).** Let 0 < τ < 1, m = ⌈8/τ⌉ + 3 and a = τ/16. There is λ_0 = λ_0(τ) > 0 such that for all 0 < λ < λ_0, all E ∈ R and all f ∈ L²(S) with spectrum in λ^{-m} ≤ |n| ≤ exp(λ^{-a}):

  ‖f − ρ_{g_+}f‖ + ‖f − ρ_{g_-}f‖ ≥ λ^τ ‖f‖.

Moreover, for 0 < λ < λ_0, every N ≥ λ^{-m} and every f with spectrum in N ≤ |n| ≤ 4N the left side is ≥ λ^τ (log N)^{-4} ‖f‖.

**Theorem B (contraction in a window).** Let 0 < δ < 1, 0 < τ < 1, k ≥ 1. There are m, a, λ_0 > 0 (depending on δ, τ, k) such that for 0 < λ < λ_0, |E| ≤ 2 − δ, ℓ = ⌈λ^{-τ}⌉ and all f with spectrum in λ^{-m} ≤ |n| ≤ exp(λ^{-a}):

  ‖P_ℓ f‖ ≤ λ^k ‖f‖.

**Theorem C (Furstenberg measure).** Let 0 < δ < 1, k ≥ 1. There are m, a, λ_0 > 0 (depending on δ, k) such that for 0 < λ < λ_0, |E| ≤ 2 − δ, the Fourier coefficients of the stationary measure ν_E on P_1(R) of ν_{λ,E} (as a π-periodic measure on S) satisfy

  |\hat ν_E(n)| ≤ |n|^{-k}   for λ^{-m} ≤ |n| ≤ exp(λ^{-a}).

**Theorem D (the cut-off must be large).**
(a) Let E ∈ (−2,2), ℓ, k ≥ 1, η > 0. For all sufficiently small λ (depending on E, ℓ, k, η) there is a π-periodic f ≠ 0 with \hat f(n) = 0 for |n| ≤ λ^{-k} and ‖P_ℓ f − f‖ ≤ η‖f‖.
(b) Let k ≥ 2. For all sufficiently small λ (depending on k) there is, at E = 0, a π-periodic f ≠ 0 with \hat f(n) = 0 for |n| ≤ λ^{-k+1} and ‖f − ρ_{g_+}f‖ + ‖f − ρ_{g_-}f‖ ≤ λ^{1/(100k)}‖f‖. The same holds for the pair u = [[1,λ],[0,1]], v = [[1,0],[λ,1]] instead of g_±.

**What this says about the conjectures.**
1. (P263) In the form "ℓ independent of λ", (5.6) can only hold if K(λ) grows faster than every power of 1/λ (Theorem D(a)). In the form "ℓ = o(λ^{-2})", it holds even with ℓ = λ^{-τ}, for every fixed τ > 0, and with a power K(λ) = λ^{-m}, for all functions with frequencies up to exp(λ^{-a}) (Theorem B).
2. (P311) (0.12) holds for all small λ, without arithmetic conditions, for functions with frequencies between λ^{-m(τ)} and exp(λ^{-a(τ)}), where m(τ) = 8/τ + O(1). A cut-off of this form is necessary at E = 0: by D(b), K(λ) ≥ λ^{-c/τ + 2} with c = 1/100 (take the largest integer k < 1/(100τ); this says something only for τ < 1/200). So the exponent 1/τ has the right order.
3. What is missing for the full conjectures is only the range |n| > exp(λ^{-a}). There the present method gives the factor (log N)^{-4} for each dyadic block. The removal of this factor for a fixed λ is the well-known problem of a spectral gap for non-algebraic generators; nothing is claimed about it.

**Credit.** The words in Section 3 come from the Solovay-Kitaev algorithm. That it gives spectral gap estimates with logarithmic losses, without Diophantine conditions, is known: D. Dolgopyat, *On mixing properties of compact group extensions of hyperbolic systems*, Israel J. Math. 130 (2002), 157-205, Theorems A.2 and A.3 (not read by me; Varjú says about them: "an estimate for the spectral gap which is weaker than poly-logarithmic but his argument would give a poly-log estimate without significant changes. His proof consists of a version of the Solovay-Kitaev argument"), and P. Varjú, *Random walks in compact groups*, Doc. Math. 18 (2013), 1137-1175 (refereed; read in the source of arXiv:1209.1745), Theorem 6 [`th_comp`]: for a semisimple compact connected Lie group, "gap_r(G,μ) ≥ c·gap_{r_0}(G,μ)·log^{-A} r" for every probability measure μ, with A ≤ 2. For fixed λ, the second part of Theorem A is a (weaker) statement of this type for SL_2(R) acting on the circle. New, as far as we know: the uniformity in λ → 0 (gap λ^τ with a cut-off λ^{-m} and a window up to exp(λ^{-a})), the consequences B and C, and the lower bounds D. The argument that leads from (0.12) to contraction of P_ℓ is close to Section 2 of arXiv:1307.6867.

## 3. Words

X = e_12, Y = e_21, H = diag(1,−1) in sl_2(R): [X,Y] = H, [H,X] = 2X, [H,Y] = −2Y. For s ∈ (0,1) let u = exp(sX) = 1 + sX and v = exp(sY) = 1 + sY. A *word* w is a product of factors u^{±1}, v^{±1}; |w| is the number of factors. [a,b] = aba^{-1}b^{-1} for group elements. Norms of matrices are operator norms. In this section 0 < τ_1 ≤ 1/2 is fixed, R = ⌊s^{-τ_1}⌋, and "s small" means s < s_0(τ_1, …). Constants C depend only on τ_1 (and on other parameters that are named).

**Proposition 1.** Let ρ_0 = 4/τ_1 and A = log 5/log(3/2) (< 4). There is C = C(τ_1) such that for small s, all g ∈ SL_2(R) with ‖g − 1‖ ≤ s^{ρ_0} and all δ ∈ (0, s] there is a word w with

  ‖g − w‖ ≤ δ,  |w| ≤ C s^{-τ_1} (log(1/δ)/log(1/s))^A.

*Step 1 (iterated commutators).* For k ≥ 1, n_1,…,n_k ∈ {1,…,R} and letters V_1,…,V_k ∈ {X,Y} let w_1 = exp(n_1 s V_1), w_{j+1} = [w_j, exp(n_{j+1} s V_{j+1})]. Let Z_1 = V_1, Z_{j+1} = [Z_j, V_{j+1}]. Then

  (3.1) log w_k = n_1⋯n_k s^k (Z_k + O_k(s^{1−τ_1})),  |w_k| ≤ 2^{k+1} R.

For the function (P,Q) ↦ log[e^P,e^Q] is analytic near 0, it vanishes for P = 0 and for Q = 0, and its bilinear part is the commutator [P,Q]; so log[e^P,e^Q] = [P,Q] + O((‖P‖+‖Q‖)‖P‖‖Q‖) for small P, Q. Induction with P = log w_j, ‖P‖ ≤ C_k n_1⋯n_j s^j ≤ C_k s^{1−τ_1}, and Q = n_{j+1}sV_{j+1}, ‖Q‖ ≤ Rs ≤ s^{1−τ_1}, gives the first claim. The second follows from |w_1| ≤ R, |w_{j+1}| ≤ 2|w_j| + 2R.

With the letters X,Y,X,Y,X,… one gets Z_k = X, H, 2X, 2H, 4X, …; with Y,X,Y,X,Y,… one gets Y, −H, 2Y, −2H, 4Y, …. So with c_k = 2^{⌊(k−1)/2⌋} the elements c_kX and c_kY occur for odd k, and c_kH occurs for even k.

*Step 2 (one-parameter groups).* Let V ∈ {X,Y} if k is odd, V = H if k is even. For |t| ≤ c_k(Rs)^k/2 there is a word w with

  |w| ≤ k2^{k+1}R,  log w = tV + O_k(s^k + s^{1−τ_1}|t|).

Let t > 0 (for t < 0 take the inverse word). Let n = ⌊t/(c_ks^k)⌋ < R^k and n = Σ_{i<k} d_iR^i with 0 ≤ d_i < R. If d_i ≠ 0, then d_iR^i is a product of k numbers from {1,…,R} (d_i, i times R, and ones), and Step 1 gives a word w^{(i)} with log w^{(i)} = d_iR^is^k(c_kV + O(s^{1−τ_1})). Let w be the product of these at most k words. Then log w is the sum of the logarithms up to O(t²), and t² ≤ C_k(Rs)^k t ≤ C_ks^{1−τ_1}t. The sum is ns^kc_kV + O(s^{1−τ_1}t), and |ns^kc_k − t| ≤ c_ks^k.

*Step 3 (one correction step).* Let ρ ≥ ρ_0. For small s (depending on ρ) and every g with ‖g − 1‖ ≤ s^ρ there is a word w, |w| ≤ C_ρR, with ‖gw^{-1} − 1‖ ≤ s^{ρ+1/4}.

Write g = exp(xX + yY + hH), |x|,|y|,|h| ≤ 2s^ρ. Let k be the smallest odd integer ≥ ρ + 1/2; so k + 1 < ρ + 7/2. Since (7/2)(1−τ_1) < 4 ≤ τ_1ρ, we have (1−τ_1)(k+1) < ρ. As Rs ≥ ½s^{1−τ_1}, this gives 2s^ρ ≤ c_j(Rs)^j/2 for j = k, k+1 and small s. So Step 2 can be applied to xX, yY (with k) and hH (with k+1); it gives words w_X, w_Y, w_H with logarithms xX, yY, hH up to O(s^{ρ+1/2} + s^{1−τ_1}s^ρ) = O(s^{ρ+1/2}). For w = w_Xw_Yw_H we get log w = xX + yY + hH + O(s^{ρ+1/2} + s^{2ρ}), hence ‖gw^{-1} − 1‖ ≤ Cs^{ρ+1/2} ≤ s^{ρ+1/4}.

*Step 4 (base net).* For every M there is C_M such that for small s every g with ‖g − 1‖ ≤ s^{ρ_0} has a word w with |w| ≤ C_MR and ‖g − w‖ ≤ s^M. Apply Step 3 with ρ = ρ_0, ρ_0+1/4, ρ_0+1/2, … to g, g w_0^{-1}, g w_0^{-1}w_1^{-1}, …, until the exponent is ≥ M + 1. Then g = g'·w with w = w_I⋯w_0 and ‖g' − 1‖ ≤ s^{M+1}, and ‖w‖ ≤ 2.

*Step 5 (Solovay-Kitaev).* Let M = 2ρ_0 + 1, ε_0 = s^M, ε_{i+1} = C_1ε_i^{3/2} with an absolute constant C_1 ≥ 1 that is chosen below, L_i = 5^iC_MR. Claim: every g with ‖g − 1‖ ≤ s^{ρ_0} has for every i a word w_i with ‖g − w_i‖ ≤ ε_i, |w_i| ≤ L_i. For i = 0 this is Step 4. Let it be true for i, and let g be given. Let Δ = gw_i^{-1} = exp(D), tr D = 0, ‖D‖ ≤ 3ε_i. There is a unit vector x with ⟨Dx,x⟩ = 0, because the trace is 0. So in a suitable orthonormal basis D has zero diagonal: D = K(xX + yY)K^{-1} with K orthogonal, |x|,|y| ≤ ‖D‖. Since [H, (x/2)X − (y/2)Y] = xX + yY, we have D = [P,Q] with P = ‖D‖^{1/2}KHK^{-1}, Q = ‖D‖^{-1/2}K((x/2)X − (y/2)Y)K^{-1} (P = Q = 0 if D = 0), ‖P‖,‖Q‖ ≤ ‖D‖^{1/2}. For a_0 = e^P, b_0 = e^Q we have ‖a_0 − 1‖,‖b_0 − 1‖ ≤ 4ε_i^{1/2} ≤ 4s^{ρ_0+1/2} ≤ s^{ρ_0} and ‖[a_0,b_0] − Δ‖ ≤ Cε_i^{3/2}. By the claim for i there are words a, b with ‖a − a_0‖,‖b − b_0‖ ≤ ε_i and |a|,|b| ≤ L_i. Because of

  [a,b] − 1 = ((a−1)(b−1) − (b−1)(a−1)) a^{-1}b^{-1}

we have ‖[a,b] − [a_0,b_0]‖ ≤ Cε_i^{3/2}. So w_{i+1} = [a,b]w_i satisfies ‖g − w_{i+1}‖ = ‖(Δ − [a,b])w_i‖ ≤ C_1ε_i^{3/2} with an absolute constant C_1, and |w_{i+1}| ≤ 5L_i. The claim is proved.

*Step 6.* For small s, C_1²ε_0 ≤ ε_0^{1/2} < 1, and log(1/(C_1²ε_i)) = (3/2)^i log(1/(C_1²ε_0)). Let δ ≤ s. If δ ≥ ε_0 take w_0. Otherwise let i be the smallest index with ε_i ≤ δ. Then (3/2)^{i−1}·½log(1/ε_0) ≤ log(1/(C_1²ε_{i−1})) ≤ log(1/δ), and log(1/ε_0) ≥ log(1/s). So 5^i = 5((3/2)^{i−1})^A ≤ 5(2log(1/δ)/log(1/s))^A. This proves Proposition 1. ∎

## 4. One dyadic scale

The vector fields of the flows τ_{exp(tX)}, τ_{exp(tY)} are ξ_X(θ) = ⟨Xe(θ),e(θ)^⊥⟩ = −sin²θ and ξ_Y(θ) = cos²θ. So

  (4.1) |ξ_X| + |ξ_Y| = 1.

**Lemma 2.** There are absolute constants N_0, c_1, c_2 > 0 with the following property. Let N ≥ N_0, d = 1/(2N), let f have spectrum in N ≤ |n| ≤ 4N, and let g_X, g_Y ∈ SL_2(R) with ‖g_Z − exp(dZ)‖ ≤ c_2d. Then ‖f − ρ_{g_X}f‖² + ‖f − ρ_{g_Y}f‖² ≥ c_1‖f‖².

*Proof.* (i) If g, g' are in a fixed neighbourhood of 1, then ‖ρ_gf − ρ_{g'}f‖ ≤ C‖g − g'‖(‖f'‖ + ‖f‖) ≤ CN‖g − g'‖‖f‖. So the change from exp(dZ) to g_Z costs at most CNc_2d‖f‖ = Cc_2‖f‖/2. If c_2 is small, it is enough to prove the claim for g_Z = exp(dZ) (with 4c_1 instead of c_1).

(ii) Let (χ_j) be real smooth functions with Σχ_j² = 1, supported in arcs of length ≤ N^{-1/2} with centres θ_j, with bounded overlap and |χ_j'| ≤ CN^{1/2}. Let F_j = χ_jf, let Z(j) ∈ {X,Y} be such that |ξ_{Z(j)}(θ_j)| ≥ 1/2, and η_j = dξ_{Z(j)}(θ_j), so 1/(4N) ≤ |η_j| ≤ 1/(2N). On the support of χ_j we have τ_{exp(−dZ(j))}θ = θ − η_j + O(dN^{-1/2} + d²), and the Jacobian factor is 1 + O(d). So

  ‖χ_j(f − ρ_{exp(dZ(j))}f)‖ ≥ ‖χ_j(f − f(·−η_j))‖ − r_j,  Σ_jr_j² ≤ C((dN^{-1/2})²‖f'‖² + d²‖f‖²) ≤ CN^{-1}‖f‖²

(f(θ − η_j + κ(θ)) − f(θ − η_j) = ∫_0^1 κ(θ) f'(θ − η_j + tκ(θ)) dt with |κ| ≤ CdN^{-1/2} and maps θ ↦ θ − η_j + tκ(θ) that are bi-Lipschitz with constant 2; then use the bounded overlap). Next, χ_jf(·−η_j) = F_j(·−η_j) + O(|η_j|N^{1/2})|f(·−η_j)|1_{arc}, and this gives a second error of the same type. So

  Σ_Z‖f − ρ_{exp(dZ)}f‖² ≥ Σ_j‖χ_j(f − ρ_{exp(dZ(j))}f)‖² ≥ ½Σ_j‖F_j − F_j(·−η_j)‖² − CN^{-1}‖f‖².

(iii) Let b be a smooth function on R, 0 ≤ b ≤ 1, b(x) = 1 for 1 ≤ |x| ≤ 4, supported in ½ ≤ |x| ≤ 5, and B = b(D/N) the Fourier multiplier. Then Bf = f and F_j − BF_j = [χ_j,B]f. The operator f ↦ ([χ_j,B]f)_j has the kernel (k(θ−θ')(χ_j(θ) − χ_j(θ')))_j, where k is the kernel of B, ∫|k(t)||t|dt ≤ C/N, and (Σ_j|χ_j(θ) − χ_j(θ')|²)^{1/2} ≤ CN^{1/2}|θ−θ'|. So Σ_j‖F_j − BF_j‖² ≤ CN^{-1}‖f‖². On the spectrum of BF_j, N/2 ≤ |n| ≤ 5N, we have 1/16 ≤ |nη_j|/2 ≤ 5/4 < π/2, so |e^{−inη_j} − 1| = 2|sin(nη_j/2)| ≥ 2 sin(1/16) =: c. Hence ‖F_j − F_j(·−η_j)‖ ≥ c‖BF_j‖ − 2‖F_j − BF_j‖ and Σ_j‖F_j − F_j(·−η_j)‖² ≥ (c²/2)Σ_j‖BF_j‖² − CN^{-1}‖f‖² ≥ (c²/4)‖f‖² − C'N^{-1}‖f‖². For N ≥ N_0 the claim follows. ∎

## 5. Proof of Theorem A

Let D(f) = ‖f − ρ_uf‖ + ‖f − ρ_vf‖ with s = 2λ. For all E

  g_+g_-^{-1} = [[1,2λ],[0,1]] = u,  g_+^{-1}g_- = [[1,0],[2λ,1]] = v

((0.11) of arXiv:1307.6867), and ‖f − ρ_uf‖ = ‖ρ_{g_+}^{-1}f − ρ_{g_-}^{-1}f‖, ‖f − ρ_vf‖ = ‖ρ_{g_+}f − ρ_{g_-}f‖. So

  (5.1) ‖f − ρ_{g_+}f‖ + ‖f − ρ_{g_-}f‖ ≥ ½D(f).

For a word w we have ‖f − ρ_wf‖ ≤ |w|D(f).

*One scale.* Let τ_1 = τ/2, ρ_0 = 4/τ_1 = 8/τ, N ≥ λ^{-m}/4, d = 1/(2N). Then d ≤ 2λ^m ≤ s^{ρ_0}, so Proposition 1 with g = exp(dZ), ‖g − 1‖ = d, and δ = d^{3/2} gives words w_X, w_Y with ‖w_Z − exp(dZ)‖ ≤ d^{3/2} ≤ c_2d and |w_Z| ≤ Cs^{-τ/2}(log N)^A, because log(1/δ) ≤ 3 log N and log(1/s) ≥ 1. If f has spectrum in N ≤ |n| ≤ 4N, then Lemma 2 gives c_1‖f‖² ≤ 2 max|w_Z|²D(f)², so

  (5.2) D(f) ≥ c s^{τ/2}(log N)^{-A}‖f‖.

Since A < 4, (5.1) and (5.2) give the second part of Theorem A.

*All scales.* Let χ be a smooth function on (0,∞) supported in [1,4] with Σ_{j∈Z}χ(2^{-j}r)² = 1 for all r > 0, χ_j(n) = χ(2^{-j}|n|), χ_j(D) the Fourier multiplier, f_j = χ_j(D)f.

**Lemma 3.** For Z ∈ {X,Y}, s ∈ (0,1) and f with \hat f(0) = 0: Σ_{j≥0}‖[ρ_{exp(sZ)},χ_j(D)]f‖² ≤ Cs²‖f‖², C absolute.

*Proof.* ρ_{exp(sZ)} = e^{sδ}, where δ = −(ξ_Z∂_θ + ½ξ_Z') is skew-adjoint. As ξ_Z is a trigonometric polynomial with frequencies 0, ±2, δe_n is a combination of e_{n−2}, e_n, e_{n+2} with coefficients O(1+|n|). The matrix coefficient of [δ,χ_j(D)] from n to n±2 is that of δ times χ_j(n) − χ_j(n±2) = O(2^{-j}), and it vanishes unless 2^j − 2 ≤ |n| ≤ 4·2^j + 2; from n to n it is 0. So Σ_{j≥0}‖[δ,χ_j(D)]f‖² ≤ C‖f‖² for all smooth f. By Duhamel's formula [e^{sδ},χ_j(D)] = ∫_0^s e^{(s−r)δ}[δ,χ_j(D)]e^{rδ}dr, and Minkowski's inequality in L²(S;ℓ²) gives the claim for smooth f, hence for all f. ∎

Let f be as in Theorem A. If f_j ≠ 0, then 4·2^j ≥ λ^{-m} and 2^j ≤ exp(λ^{-a}). Since aA ≤ τ/4, (5.2) with N = 2^j gives D(f_j) ≥ cs^{τ/2}λ^{aA}‖f_j‖ ≥ cλ^{3τ/4}‖f_j‖. We have χ_j(D)(f − ρ_uf) = f_j − ρ_uf_j + [ρ_u,χ_j(D)]f, and the same for v. So Lemma 3 and Σ_j‖χ_j(D)h‖² ≤ ‖h‖² give Σ_jD(f_j)² ≤ 8D(f)² + Cs²‖f‖². With Σ_j‖f_j‖² = ‖f‖² we get

  8D(f)² ≥ (c²λ^{3τ/2} − C'λ²)‖f‖² ≥ 32λ^{2τ}‖f‖²

for small λ, because 3τ/2 < 2τ < 2. So D(f) ≥ 2λ^τ‖f‖, and (5.1) proves Theorem A. ∎

## 6. From the gap to contraction

In this section |E| ≤ 2 − δ. Constants C, c may depend on δ, not on E and λ. Write E = 2cos κ, 0 < κ < π, and

  S = (sin κ)^{-1/2}[[1, −cos κ],[0, sin κ]],  Sg_±S^{-1} = rot(κ) ± λ[[1, cot κ],[0,0]]

((0.16), (0.17) of arXiv:1307.6867; direct computation). So a word w of length j in the letters g_± has norm ≤ C(1 + Cλ)^j, and

  (6.0) ‖w‖ ≤ B = B(δ) for all words w of length j ≤ 1/λ in g_+, g_-.

Let σ(θ) = τ_S'(θ) = |Se(θ)|^{-2}. It is smooth and positive, with bounds that depend only on δ. For g = g_± and g̃ = SgS^{-1} the chain rule for τ_g = τ_{S^{-1}}τ_{g̃}τ_S gives τ_g'(θ) = (σ(θ)/σ(τ_gθ))·τ_{g̃}'(τ_Sθ) = (σ(θ)/σ(τ_gθ))(1 + O(λ)). Let

  Q = ½(ρ_{g_+}^{-1} + ρ_{g_-}^{-1}),  so QG = ½Σ_±(τ_{g_±}')^{1/2}G∘τ_{g_±}.

Then (τ_g')^{1/2}(σ^{1/2}F)∘τ_g = σ^{1/2}·(F∘τ_g)(1 + O(λ)) for g = g_±, hence

  (6.1) ‖σ^{1/2}P_1F − Q(σ^{1/2}F)‖ ≤ Cλ‖σ^{1/2}F‖,  ‖σ^{1/2}P_1F‖ ≤ (1 + Cλ)‖σ^{1/2}F‖,  ‖σ^{1/2}P_2F − Q²(σ^{1/2}F)‖ ≤ Cλ‖σ^{1/2}F‖.

**Lemma 4.** Let k_E = [[1, −(E+λ)],[0,1]]. For all G ∈ L²(S): ‖Q²G‖² ≤ ‖G‖² − (1/36)D(ρ_{k_E}G)², where D is the functional of Section 5 (s = 2λ).

*Proof.* Let α = ‖G − ρ_uG‖. By the parallelogram law ‖QG‖² = ‖G‖² − ¼‖ρ_{g_+}^{-1}G − ρ_{g_-}^{-1}G‖² = ‖G‖² − ¼α², because g_+g_-^{-1} = u. The same for G_1 = QG: ‖Q²G‖² = ‖G‖² − ¼α² − ¼‖G_1 − ρ_uG_1‖². Now G_1 − ρ_{g_+}^{-1}G = ½(ρ_{g_-}^{-1}G − ρ_{g_+}^{-1}G) has norm α/2. So ‖G_1 − ρ_uG_1‖ ≥ ‖ρ_{g_+}^{-1}G − ρ_uρ_{g_+}^{-1}G‖ − α = β − α with β = ‖G − ρ_hG‖, h = g_+ug_+^{-1}. If β ≤ 2α, then α² ≥ (α+β)²/9; if β > 2α, then (β−α)² ≥ (α+β)²/9. So ‖Q²G‖² ≤ ‖G‖² − (α+β)²/36. With e = E + λ, h = 1 + s[[−e,e²],[−1,e]], and k_Ehk_E^{-1} = 1 − sY = v^{-1}, k_Euk_E^{-1} = u. So for G' = ρ_{k_E}G we have α = ‖G' − ρ_uG'‖ and β = ‖G' − ρ_{v^{-1}}G'‖ = ‖G' − ρ_vG'‖, so α + β = D(G'). ∎

**Lemma 5.** Let B, K ≥ 1 and b ∈ C^∞(S). There is C (depending on B, K and bounds for the derivatives of b) such that for ‖g‖ ≤ B and f with spectrum in N_1 ≤ |n| ≤ N_2 (1 ≤ N_1 ≤ N_2 ≤ ∞) the part of b·(f∘τ_g) with frequencies outside of N_1/(2B²) ≤ |n| ≤ 2B²N_2 has norm ≤ CN_1^{-K}‖f‖.

*Proof.* ⟨b e_n∘τ_g, e_{n'}⟩ = ∫b(θ)e^{i(nτ_g(θ) − n'θ)}dθ, and B^{-2} ≤ τ_g' ≤ B². For the pairs in question |n'| > 2B²|n| or |n'| < |n|/(2B²), so |nτ_g' − n'| ≥ c(|n| + |n'|), and the higher derivatives of the phase are O(|n|). Integrating by parts K+2 times gives the bound C(|n|+|n'|)^{-K−2}. The Hilbert-Schmidt norm of this part of the matrix is ≤ CN_1^{-K}. ∎

**Proposition 6.** Let 0 < τ < 1, K ≥ 1. There are m, a, λ_0 > 0 (depending on δ, τ, K) such that for 0 < λ < λ_0, |E| ≤ 2 − δ, N_1 ≥ λ^{-m}, all f with spectrum in N_1 ≤ |n| ≤ exp(λ^{-a}) and all integers j with λ^{-τ}log N_1 ≤ j ≤ 1/λ:

  ‖P_jf‖ ≤ N_1^{-K}‖f‖.

*Proof.* Let m_A, a_A be the constants of Theorem A for τ/3, m = m_A + 1, a = a_A/2. For 0 ≤ j ≤ 1/λ let F_j = P_jf = 2^{-j}Σ_wf∘τ_w (words of length j in g_±), G_j = σ^{1/2}F_j, G_j' = ρ_{k_E}G_j. Then G_j' = 2^{-j}Σ_wb·f∘τ_{wk_E^{-1}} with a smooth function b = (τ_{k_E^{-1}}')^{1/2}σ^{1/2}∘τ_{k_E^{-1}} that is bounded in terms of δ. By (6.0) and Lemma 5, G_j' = G_j'' + T_j, where G_j'' has spectrum in N_1/C ≤ |n| ≤ C exp(λ^{-a}) and ‖T_j‖ ≤ CN_1^{-K−2}‖f‖. For small λ this range is contained in [λ^{-m_A}, exp(λ^{-a_A})], and in Section 5 it was shown that D(G_j'') ≥ 2λ^{τ/3}‖G_j''‖. As D(T) ≤ 4‖T‖, we get D(G_j') ≥ 2λ^{τ/3}‖G_j‖ − C'N_1^{-K−2}‖f‖.

Suppose ‖G_j‖ ≥ N_1^{-K−1}‖f‖. Then C'N_1^{-K−2}‖f‖ ≤ C'N_1^{-1}‖G_j‖ ≤ λ^{τ/3}‖G_j‖, so D(G_j') ≥ λ^{τ/3}‖G_j‖, and by (6.1) and Lemma 4

  ‖G_{j+2}‖ ≤ ‖Q²G_j‖ + Cλ‖G_j‖ ≤ (1 − λ^{2τ/3}/72 + Cλ)‖G_j‖ ≤ (1 − c_3λ^{2τ/3})‖G_j‖,

because 2τ/3 < 1. Moreover ‖G_{j+1}‖ ≤ (1 + Cλ)‖G_j‖ for all j. Now let λ^{-τ}log N_1 ≤ j ≤ 1/λ. If ‖G_i‖ < N_1^{-K−1}‖f‖ for some i ≤ j, then ‖G_j‖ ≤ (1+Cλ)^{1/λ}N_1^{-K−1}‖f‖. Otherwise ‖G_j‖ ≤ C exp(−c_3λ^{2τ/3}(j−1)/2)‖f‖ ≤ C exp(−(c_3/4)λ^{-τ/3}log N_1)‖f‖ ≤ CN_1^{-K−1}‖f‖ for small λ. In both cases ‖P_jf‖ ≤ C‖G_j‖ ≤ C''N_1^{-K−1}‖f‖ ≤ N_1^{-K}‖f‖. ∎

**Proof of Theorem B.** Apply Proposition 6 with τ/2 in place of τ, K = k and N_1 = λ^{-m} (we may assume m ≥ 1). For small λ, ℓ = ⌈λ^{-τ}⌉ satisfies λ^{-τ/2}m log(1/λ) ≤ ℓ ≤ 1/λ. So ‖P_ℓf‖ ≤ λ^{mk}‖f‖ ≤ λ^k‖f‖. ∎

**Proof of Theorem C.** A stationary measure satisfies ∫P_jF dν_E = ∫F dν_E for π-periodic continuous F. The odd coefficients of a π-periodic measure vanish. Let n be even and in the window. Apply Proposition 6 with τ = 1/2, K = 2k + 2, N_1 = |n|, f = e_{−n}, where a may be taken ≤ 1/4: j = ⌈λ^{-1/2}log|n|⌉ ≤ λ^{-3/4} + 1 ≤ 1/λ. So F = P_je_{−n} has ‖F‖ ≤ C|n|^{-2k−2}. By (6.0) |F'| ≤ B²|n|. The inequality ‖F‖_∞² ≤ C(‖F‖² + ‖F‖‖F'‖) gives ‖F‖_∞ ≤ C|n|^{-k−1/2} ≤ |n|^{-k} for small λ. Hence |\hat ν_E(n)| = |∫e_{−n}dν_E| = |∫F dν_E| ≤ |n|^{-k}. ∎

## 7. Proof of Theorem D: a wave packet and nearly orthogonal translates

Fix a real function a_0 ∈ C_c^∞(R) with support in |t| < 1/2, a_0 ≠ 0. For N ≥ 1 let φ = φ_N be the π-periodic function that vanishes for |tan θ| ≥ 1/2 and equals

  φ(θ) = c e^{iNΦ(θ)}a_0(tan θ), Φ(θ) = e^{tan θ},  for |tan θ| < 1/2, |θ| < π/2,

c > 0 such that ‖φ‖ = 1. It is supported (mod π) in an arc of length < π/2. For π-periodic f we have ρ_{−g}f = ρ_gf.

**Lemma 7.** (a) For g, g' in a compact set 𝒦: ‖ρ_gφ − ρ_{g'}φ‖ ≤ C_𝒦N‖g − g'‖.
(b) For every compact 𝒦 there is c_𝒦 > 0 such that for g ∈ 𝒦 and all K the part of ρ_gφ with frequencies |n| ≤ c_𝒦N has norm ≤ C_{𝒦,K}N^{-K}. If g = ±g_1rot(jπ/2) with ‖g_1 − 1‖ ≤ c for a small absolute constant c, one can take c_𝒦 = 1/2.
(c) There are absolute constants C, c_4 > 0: if g = ±(1 + μ(M + M')) ∈ SL_2(R), M ∈ sl_2(R), ‖M‖ = 1, 0 < μ ≤ c_4, ‖M'‖ ≤ c_4, Nμ ≥ 1, then |⟨ρ_gφ,φ⟩| ≤ C(Nμ)^{-1/3}.
(d) If g_λ → h for λ → 0, where h ∈ SL_2(R), h ≠ ±1, and N = N(λ) → ∞, then ⟨ρ_{g_λ}φ_N,φ_N⟩ → 0.

*Proof.* (a) ρ_gφ(θ) = (τ_{g^{-1}}'(θ))^{1/2}φ(τ_{g^{-1}}θ) is differentiable in g, with derivative O(N).

(b) On the support, Φ'(θ) = e^t(1+t²) with t = tan θ is between e^{-1/2} > 0.6 and a constant. The phase of ρ_gφ·e^{-inθ} is NΦ(τ_{g^{-1}}θ) − nθ, with derivative NΦ'(τ_{g^{-1}}θ)τ_{g^{-1}}'(θ) − n, and τ_{g^{-1}}' is bounded below on 𝒦 (and close to 1 in the second case). For |n| ≤ c_𝒦N this is ≥ cN; integrate by parts.

(c) Let ξ_M(θ) = ⟨Me(θ),e(θ)^⊥⟩. With M = [[p,q],[r,−p]] and t = tan θ, ξ_M(θ) = cos²θ(r − 2pt − qt²), and dΦ/dθ = e^t/cos²θ, so

  y_M(t) := ξ_MΦ' = (r − 2pt − qt²)e^t.

If y', y'', y''' vanish at one point for y = Pe^t, deg P ≤ 2, then P + P' = 0, P + 2P' + P'' = 0, P + 3P' + 3P'' = 0 at this point, and this gives P = P' = P'' = 0, so P = 0. By compactness there is c > 0 with max_{1≤i≤3}|y_M^{(i)}(t)| ≥ c for |t| ≤ 1/2 and ‖M‖ = 1. Now ⟨ρ_gφ,φ⟩ is an integral over θ of a smooth compactly supported amplitude with bounded derivatives times e^{iNΨ}, Ψ = Φ∘τ_{g^{-1}} − Φ, and Ψ = −μ(ξ_MΦ' + O(‖M'‖ + μ)), with the error in the C⁴-norm on the support. So in the variable t, μ^{-1}Ψ has at every point one of the first three derivatives ≥ c/2 in absolute value, and its C⁴-norm is bounded. Divide the interval into boundedly many intervals on each of which a fixed derivative of order i is ≥ c/4. The lemma of van der Corput (for i = 1: integration by parts, the second derivative is bounded) gives the bound C(Nμ)^{-1/i} on each.

(d) Let 𝒮 = supp φ ∩ τ_h(supp φ). For small λ the inner product is ∫b_λe^{iNΨ_λ}dθ, where b_λ is supported in a given neighbourhood of the compact set 𝒮 (so it is 0 for small λ if 𝒮 is empty), and on such a neighbourhood Ψ_λ = Φ∘τ_{g_λ^{-1}} − Φ → Ψ_0 = Φ∘τ_{h^{-1}} − Φ and b_λ → b_0 in C^∞. Ψ_0 is real-analytic there. It is not constant on any interval: in the variable t = tan θ the map τ_{h^{-1}} is a real Möbius transformation μ_h, and if e^{μ_h(t)} − e^t is constant on an interval, then e^{μ_h(z)} − e^z is constant for all complex z that are not the pole of μ_h. If μ_h has a finite pole t_0, then t_0 is real, μ_h(t) → +∞ if t tends to t_0 from one of the two sides, and there e^{μ_h(t)} − e^t is unbounded, a contradiction. If μ_h(t) = αt + β, then α > 0, t → −∞ shows that the constant is 0, and so α = 1, β = 0, h = ±1. So at every point of 𝒮 some derivative of Ψ_0 of order ≥ 1 is not zero, and by compactness and van der Corput's lemma the integral is O(N^{-1/q}) for some q and small λ. ∎

**Proof of Theorem D(b).** *The group.* At E = 0, g_± = (1 ± λX)J with J = [[0,−1],[1,0]] = rot(π/2), and JXJ^{-1} = −Y, JYJ^{-1} = −X, J² = −1. So a word w of length ≤ L in g_±^{±1} has the form

  (7.1) w = Π_{i≤L}(1 ± λZ_i)·J^e = (1 + Σ_{i=1}^{L}λ^iM_i)J^e, Z_i ∈ {X,Y}, M_i integer matrices, ‖M_i‖ ≤ L^i,

since M_i is a sum of at most binom(L,i) products of elements ±X, ±Y. Let x be a variable and Γ the group generated by ĝ_± = (1 ± xX)J in SL_2(Z[x]/(x^k))/{±1}. The image of w in Γ is given by e mod 2 and (up to sign) by M_1,…,M_{k−1}. Hence for 1 ≤ j ≤ k−1

  (7.2) the number of γ ∈ Γ which have a word of length ≤ L with e even and M_1 = … = M_{j−1} = 0 is at most Π_{i=j}^{k−1}(2L^i+1)^4 ≤ (3L)^{4k(k−j)},

and the ball B_L of radius L in Γ has at most 2(3L)^{4k²} elements.

*Parameters.* N = λ^{-k+1/2}, R = ⌊λ^{-1/(48k)}/15⌋, L = 5R. So (3L)^{4k} ≤ λ^{-1/12}, and Lλ ≤ λ^{1/2}. There is r with R ≤ r < 2R and |B_{r+1}| ≤ (1+ζ)|B_r|, 1 + ζ = (2(6R)^{4k²})^{1/R}, because the product of these R quotients is at most |B_{2R}|. For small λ, ζ ≤ C_kR^{-1}log R.

*Near orthogonality.* For A ⊂ Γ and words w^{(γ)} of length ≤ L/2 with image γ ∈ A consider the Gram matrix ⟨ρ_{w^{(γ)}}φ,ρ_{w^{(γ')}}φ⟩ = ⟨ρ_Wφ,φ⟩, W = (w^{(γ')})^{-1}w^{(γ)}. For γ ≠ γ' the image of W is not 1. If e is odd for W, then ρ_Wφ is supported near the support of φ shifted by π/2, and the inner product is 0. If e is even, then W = ±(1 + Σ_{i≥j}λ^iM_i) with M_j ≠ 0, 1 ≤ j ≤ k−1. Here tr M_j = 0, because det W = 1 as a polynomial in λ, and ‖M_j‖ ≥ 1, since M_j is an integer matrix; and Σ_{i>j}λ^i‖M_i‖ ≤ 2(Lλ)^{j+1} ≤ 2L^kλ·λ^j ≤ λ^{1/2}·λ^j. So Lemma 7(c) with μ = λ^j‖M_j‖ ≤ (Lλ)^j gives |⟨ρ_Wφ,φ⟩| ≤ C(Nλ^j)^{-1/3} ≤ Cλ^{(k−j)/6}. By (7.2), applied to the elements γ'^{-1}γ with fixed γ, the sum of the absolute values of the non-diagonal elements in each row of the Gram matrix is at most

  𝓔 = Σ_{j=1}^{k−1}(3L)^{4k(k−j)}Cλ^{(k−j)/6} ≤ C'λ^{1/12}.

So ‖Σ_{γ∈A'}ρ_{w^{(γ)}}φ‖² lies between (1−𝓔)|A'| and (1+𝓔)|A'| for every subset A' of A.

*The function.* For γ ∈ B_r let w_γ be a word of length ≤ r with image γ, and f = Σ_{γ∈B_r}ρ_{w_γ}φ. Then ‖f‖² ≥ ½|B_r|. For g = g_+ (or g_-)

  ρ_gf − f = Σ_{γ∈B_r, ĝγ∈B_r}ψ_γ + Σ_{γ∈B_r, ĝγ∉B_r}ρ_{gw_γ}φ − Σ_{γ∈B_r∖ĝB_r}ρ_{w_γ}φ, ψ_γ = ρ_{gw_γ}φ − ρ_{w_{ĝγ}}φ.

The second and third sums have at most |B_{r+1}∖B_r| ≤ ζ|B_r| terms each, so their norms are ≤ (2ζ|B_r|)^{1/2}. In the first sum gw_γ and ±w_{ĝγ} are words of length ≤ L/2 with the same M_1,…,M_{k−1} and the same e, so they differ by at most 2Σ_{i≥k}(Lλ)^i ≤ 4(Lλ)^k, and ‖ψ_γ‖ ≤ CN(Lλ)^k = CL^kλ^{1/2} ≤ λ^{1/4} by Lemma 7(a). For γ ≠ γ', ⟨ψ_γ,ψ_{γ'}⟩ is a sum of four inner products of the type considered above, so the sum over γ' ≠ γ of |⟨ψ_γ,ψ_{γ'}⟩| is ≤ 4𝓔. Therefore the square of the norm of the first sum is at most (λ^{1/2} + 4𝓔)|B_r|. Altogether ‖ρ_gf − f‖² ≤ C(ζ + λ^{1/12})‖f‖² ≤ C_kλ^{1/(48k)}log(1/λ)‖f‖².

*Frequencies.* By Lemma 7(b) the part f_0 of f with frequencies |n| ≤ N/2 has norm ≤ |B_r|C_KN^{-K}, and |B_r| ≤ λ^{-k}, so ‖f_0‖ ≤ λ‖f‖. Since N/2 > λ^{-k+1}, the function f − f_0 has all the properties claimed in (b): its displacement by each of g_± is at most (C_kλ^{1/(96k)}(log(1/λ))^{1/2} + 2λ)‖f‖ ≤ ½λ^{1/(100k)}‖f − f_0‖. For the pair u, v the proof is the same without J. ∎

**Proof of Theorem D(a).** Let k' = k + 1, N = λ^{-k'+1/2}, and let G be the group generated by ĝ_± = [[E ± x, −1],[1,0]] in SL_2(R[x]/(x^{k'}))/{±1}. The kernel of the reduction modulo x is a nilpotent group (the commutator of two elements that are 1 modulo x^i and x^j is 1 modulo x^{i+j}), and the image of G under the reduction is cyclic, generated by g_0 = [[E,−1],[1,0]]. So G is solvable, hence amenable, and for given ε > 0 there is a finite non-empty set A ⊂ G with |ĝ_±A ∖ A| ≤ ε|A| for both signs. Fix a word w_γ in ĝ_±^{±1} for every γ ∈ A, and let w_γ(λ) be the matrix that we get from this word with g_± = g_±(λ). All constants below may depend on A and on these words, but not on λ. Let f = Σ_{γ∈A}ρ_{w_γ(λ)}φ_N.

For γ ≠ γ' the matrix W(λ) = w_{γ'}(λ)^{-1}w_γ(λ) is a polynomial in λ, W(0) is a power of g_0, and the image of W in G is not 1. If W(0) ≠ ±1, then ⟨ρ_{W(λ)}φ_N,φ_N⟩ → 0 for λ → 0 by Lemma 7(d). If W(0) = ±1, then ±W(λ) = 1 + λ^j(M_j + O(λ)) with M_j ≠ 0, tr M_j = 0, 1 ≤ j ≤ k'−1, and the inner product is O((Nλ^j)^{-1/3}) → 0 by Lemma 7(c). So ‖Σ_{γ∈A'}ρ_{w_γ(λ)}φ_N‖² = |A'| + o(1) for all A' ⊂ A, and the same for the words ĝ_±w_γ. If γ and ĝ_±γ are in A, then g_±(λ)w_γ(λ) and w_{ĝ_±γ}(λ) agree up to sign and O(λ^{k'}), so ‖ρ_{g_±w_γ}φ_N − ρ_{w_{ĝ_±γ}}φ_N‖ = O(Nλ^{k'}) = o(1) by Lemma 7(a). As in the proof of (b) it follows that ‖ρ_{g_±}f − f‖ ≤ (2ε^{1/2} + o(1))‖f‖.

Let f_1 = σ^{-1/2}f with σ from Section 6. By (6.1), applied ℓ times, ‖σ^{1/2}(P_ℓf_1 − f_1)‖ ≤ ‖Q^ℓf − f‖ + C_ℓλ‖f‖ ≤ ℓ max_±‖ρ_{g_±}^{-1}f − f‖ + C_ℓλ‖f‖ ≤ (2ℓε^{1/2} + o(1))‖f‖. So ‖P_ℓf_1 − f_1‖ ≤ C_E(2ℓε^{1/2} + o(1))‖f_1‖. Choose ε such that this is ≤ (η/2)‖f_1‖ for small λ. Finally, σ is π-periodic, f_1 is π-periodic, and by the argument of Lemma 7(b) (the smooth factor σ^{-1/2} changes nothing) the part of f_1 with frequencies ≤ c_EN has norm O(N^{-1}); since c_EN > λ^{-k} for small λ, we may remove it. ∎

## 8. Sanity checks

- Identities g_+g_-^{-1} = u, g_+^{-1}g_- = v, Sg_±S^{-1}, k_Ehk_E^{-1} = v^{-1}: checked by hand.
- `check_gap.py` (floating point, not used in the proofs) computes the minimum of ‖f − ρ_uf‖² + ‖f − ρ_vf‖² over f with spectrum in N ≤ n ≤ 4N. For s = 0.05: 0.0078 (N=2), 0.43 (N=16), 0.066 (N=64), 0.27 (N=1024). So the quantity first grows like (sN)², it is not monotone after N = 1/s, as Theorem D(b) suggests, and it grows again slowly.
- `check_packet.py` (floating point, not used in the proofs) tests Lemma 7(c). For the slowest direction, P(t)e^t = 1 + O(t³), the inner product times (Nμ)^{1/3} is 6.413, 6.427, 6.427 for Nμ = 10³, 10⁴, 10⁵. So the exponent 1/3 is right and cannot be improved for this packet.
- Theorem A cannot hold down to |n| ~ 1/λ with exponents τ → 0: see D(b). Theorem D(b) does not contradict Theorem A: 8/τ + 3 > k − 1 for k < 1/(100τ).

## 9. What this does and does not settle

Settled: (0.12) of P311 and (5.6) of P263 (with ℓ = λ^{-τ}) for all small λ, without arithmetic conditions, for functions with frequencies between λ^{-m} and exp(λ^{-a}); the strong form of (5.6) (ℓ independent of λ) needs a cut-off K(λ) that grows faster than every power of 1/λ; the cut-off in (0.12) must be at least λ^{-c/τ+2} (at E = 0).

Not settled: the frequencies above exp(λ^{-a}) for fixed small λ. So neither conjecture is proved in full, and no smoothness of the integrated density of states or of the Furstenberg measure at all scales follows. The strong form of (5.6) with a non-explicit K(λ) stays open too.
