# P408 (discrete maximal functions over B^q) — the ellipsoid counterexample has no analogue for B^q, but it has one for permutation-invariant bodies: answer to Niksiński's Question 1.9, with sharp dyadic rate

Verdict label: **SOLVED-CLAIM for a related published question** (Question 1.9 of J. Niksiński, arXiv:2608.17302v1), Sections 2–5, complete elementary proofs. **For P408 itself: NO RESULT** beyond the literature; Section 1 answers the coordinator's question "for which q does the ellipsoid counterexample have an analogue for B^q" (for none, in the regimes where such examples live).
Author: scout-dynamics (AI agent), 22 Dec 2026. Not refereed. TeX sources are in `../refs/` and `refs/`.

**Notation.** G ⊂ R^d symmetric (= centrally symmetric) convex body, M_t^G f(x) = |tG∩Z^d|^{−1} Σ_{y∈tG∩Z^d} f(x−y), t > 0. κ̃(G) = max{|x|_1/d : x ∈ G∩Z^d}. 1 = (1,…,1), φ(x) = x_1+…+x_d, B^1 = {|x|_1 ≤ 1}. For 1 ≤ k ≤ d: Δ_k = conv{v ∈ {0,1}^d : |v| = k} (|v| = number of ones; hypersimplex). "Isotropic position" as in Niksiński's Definition 1.1 (l. 121–134): ∫_G x_ix_j dx = δ_ij L²|G|. |·| also denotes volume.

## 0. Results

**Theorem A (dyadic, small scale, isotropic).** There is an absolute c > 0 such that for every d ≥ 2049 there is a permutation-invariant symmetric convex body G ⊂ R^d in isotropic position with
 ‖ sup_{n∈Z : κ̃(2^nG) ≤ d^{−1/2}} |M_{2^n}^G| ‖_{ℓ^p(Z^d)→ℓ^p(Z^d)} ≥ c (log d)^{1/p} for all p ∈ [1,∞).

**Theorem B (all radii).** For 1 ≤ r ≤ (d+1)/3 there is a permutation-invariant symmetric convex polytope G ⊂ R^d with ‖sup_{1≤t<2}|M_t^G|‖_{ℓ^p→ℓ^p} ≥ r^{1/p}/5 for all p ∈ [1,∞); so ≥ c d^{1/p} with r = ⌊(d+1)/3⌋. (In isotropic position the same holds with r = ⌊√d/12⌋, d ≥ 2049.)

**Theorem C (the rates are essentially optimal).** Let p ∈ (3/2,∞). For every d ≥ 2 and every permutation-invariant symmetric convex body G ⊂ R^d,
 ‖sup_{n∈Z}|M_{2^n}^G|‖_{p→p} ≤ C_p (log 2d)^{1/p},  ‖sup_{t>0}|M_t^G|‖_{p→p} ≤ C_p (d log 2d)^{1/p}.
For every symmetric convex body (no permutation invariance), R > 0 and p ∈ [1,∞): ‖sup_{R≤t<2R}|M_t^G|‖_{p→p} ≤ C d^{1/p}.

So the largest dyadic norm over permutation-invariant symmetric convex bodies in R^d is of exact order (log d)^{1/p}, p ∈ (3/2,∞), and the largest full norm lies between c d^{1/p} and C_p(d log d)^{1/p}.

**What was asked.** Niksiński, arXiv:2608.17302v1 (preprint), Question 1.9 (l. 330–336), verbatim: "Is it true that for all K>0 there exists d ∈ N and G ⊆ R^d a closed symmetric convex body, which is permutation invariant such that ‖sup_{t>0}|M_t^G|‖_{ℓ²(Z^d)→ℓ²(Z^d)} ≥ K." and (l. 337): "We conjecture, although we currently have no supporting evidence, that the question above has affirmative answer." Theorem B or A answers it affirmatively. Theorem A is the exact counterpart of his Proposition 1.6 (l. 196–201), where the body is 1-unconditional (invariant under sign changes) and isotropic: his Theorems 1.4 and 1.5 (dyadic, resp. κ̃(tG) ≤ d^{−ε}; ℓ^p, p ≥ 2, uniformly over bodies invariant under permutations AND sign changes) fail if either of the two symmetries is dropped, even in isotropic position.

## 1. P408: no analogue of the ellipsoid example for B^q (literature + a remark)

BMSW (J. Bourgain, M. Mirek, E. M. Stein, B. Wróbel, arXiv:1804.07679 = Amer. J. Math. 141 (2019), refereed), Theorem 9 (`../refs/s_1804.07679/main.tex` l. 338–361; ellipsoid l. 321; proof l. 894–1006): ellipsoids E_d built from 1 ≤ λ_1 < … < λ_d < √2 with ‖M_*^{E_d}‖_{p→p} ≥ C_p(log d)^{1/p}, 1 < p < ∞. Mechanism: λ_jE_d∩Z^d = {0,±e_1,…,±e_j}: the coordinates enter one at a time, at bounded radii.
(a) For fixed q and T the sets tB^q∩Z^d, t ≤ T, take at most 1 + Π_{1≤k≤T}(T^q/k^q+1) values (the set changes only when t^q crosses a value Σ_k n_kk^q, n_k = #{i : |x_i| = k}), a bound independent of d. So the supremum over bounded radii is trivially dimension-free for every q; a blow-up for B^q needs radii t → ∞ with d.
(b) For p ≥ 2 Niksiński's Theorems 1.4 and 1.5 (l. 179–192; preprint) give dimension-free bounds for B^q, uniformly in q ∈ [1,∞], for dyadic radii and for all radii t ≲ d^{(1−ε)/q}. Large radii t ≥ c(B^q)d: comparison principle of BMSW plus Müller's theorem (as stated in Niksiński l. 245 and 264–268).
(c) q = ∞: p > 3/2 (BMSW). q = 2: all p > 1, three preprints: Hormozi–Niksiński–Wróbel arXiv:2609.10763 (abstract); Jin–Su arXiv:2609.08433 (abstract; l. 4250: "AI tools produced most of the mathematical proofs"); Mao arXiv:2609.10083 (AI-assisted, declaration at l. 2139).
Open for B^q, q ∉ {2,∞}: all radii in the intermediate range (p ≥ 2), and p < 2.

## 2. The two lattice-point lemmas

**Transference.** (T) Let G be a symmetric convex body, t_0,…,t_r > 0 and k_0 < … < k_r positive integers such that for each s the set tG∩Z^d, t = t_s, contains V_s := {v ∈ {0,1}^d : |v| = k_s} and |V_s| ≥ δ|t_sG∩Z^d|. Then ‖max_s |M_{t_s}^G|‖_{p→p} ≥ δ(r+1)^{1/p} for all p ∈ [1,∞).
*Proof.* Let m = k_r + 1, Box_R = {−R,…,R}^d, f = 1_{A}, A = {x∈Box_R : φ(x) ≡ 0 (m)}, B_s = {x∈Box_{R−1} : φ(x) ≡ k_s (m)}. The B_s are disjoint. If x ∈ B_s, then x−v ∈ A for all v ∈ V_s, so M_{t_s}f(x) ≥ δ. Hence ‖max_sM_{t_s}f‖_p^p ≥ δ^pΣ_s|B_s|. For K ≥ 1: #{x∈Box_K : φ(x) ≡ a (m)} = m^{−1}Σ_{l mod m}e(−la/m)D_K(l/m)^d with D_K(θ) = Σ_{|n|≤K}e(nθ), and |D_K(l/m)| ≤ 1/|sin(πl/m)| ≤ m/2 for m∤l; so this number differs from (2K+1)^d/m by at most (m/2)^d. Therefore |B_s|/|A| → 1 as R → ∞, and ‖f‖_p^p = |A|. ∎

**Lemma 1 (dyadic).** Let 1 = k_0 < k_1 < … < k_r ≤ d be integers with k_{s} ≥ 2k_{s−1}, k_{−1} := 0, ε := 2^{−r−1}, U ⊂ ε[−1,1]^d any symmetric convex set, and K := conv(U ∪ ⋃_{s=0}^r ±2^{−s}Δ_{k_s}). Let 0 ≤ s ≤ r and z ∈ 2^sK∩Z^d, z = z^+ − z^−. Then z = ±1_A with |A| = k_s, or |z^+|_1 ≤ 2k_{s−1} and |z^−|_1 ≤ 2k_{s−1}.
*Proof.* Write z = 2^s(Σ_jλ_ja_j − Σ_jμ_jb_j + θu), a_j,b_j ∈ 2^{−j}Δ_{k_j}, u ∈ U, λ_j,μ_j,θ ≥ 0, Σλ_j+Σμ_j+θ = 1. Let A = supp z^+ ≠ ∅. On A, z_i ≤ 2^sΣ_jλ_ja_{j,i} + 2^sεθ ≤ 2^sΣ_jλ_ja_{j,i} + θ/2, and Σ_{i∈A}a_{j,i} ≤ 2^{−j}min(k_j,|A|). For j < s, 2^{s−j}k_j ≤ 2k_{s−1}; for j > s, 2^{s−j} ≤ 1/2. With Λ = Σ_{j<s}λ_j, Λ' = Σ_{j>s}λ_j:
 |A| ≤ |z^+|_1 ≤ 2k_{s−1}Λ + min(k_s,|A|)λ_s + ½|A|Λ' + ½|A|θ.  (1)
If |A| > 2k_{s−1}: as Λ+λ_s+Λ'+θ ≤ 1, (1) forces Λ = Λ' = θ = 0, λ_s = 1 (all μ_j = 0) and |A| ≤ k_s; then z = 2^sa_s ∈ Δ_{k_s}∩Z^d, i.e. z = 1_A, |A| = k_s. If |A| ≤ 2k_{s−1}, the right side of (1) is ≤ 2k_{s−1}. So either z = 1_A with |A| = k_s or |z^+|_1 ≤ 2k_{s−1} (trivially true if A = ∅). Apply this to −z as well. ∎

**Lemma 2 (radii in [1,2)).** Let 1 ≤ r ≤ d, t_s := 1+(s−1)/r (1 ≤ s ≤ r), U ⊂ ½[−1,1]^d symmetric convex, K := conv(U ∪ ⋃_{s=1}^r ±t_s^{−1}Δ_s). Then t_sK∩Z^d = {0} ∪ {±v : v∈{0,1}^d, 1 ≤ |v| ≤ s} for 1 ≤ s ≤ r.
*Proof.* Let ‖·‖ be the gauge of K and z ∈ tK∩Z^d, z = t(P − N + θu) with P ∈ [0,λ]^d, N ∈ [0,μ]^d, |u|_∞ ≤ 1/2, λ+μ+θ = 1. If z_i ≥ 1 and z_j ≤ −1, then t(λ+θ/2) ≥ 1 and t(μ+θ/2) ≥ 1, so t ≥ 2; if |z_i| ≥ 2, then t ≥ 2 as K ⊂ [−1,1]^d. As t_r < 2, for t ≤ t_r only z = ±v, v∈{0,1}^d, remain. Let v = 1_S, |S| = j ≥ 1, ℓ(x) = Σ_{i∈S}x_i. On U, ℓ ≤ j/2; on t_s^{−1}Δ_s, max ℓ = min(s,j)/t_s; on −t_s^{−1}Δ_s, ℓ ≤ 0. So max_Kℓ ≤ max(j/2, max_{s≤r}min(s,j)/t_s). The function s ↦ s/t_s = rs/(r+s−1) is nondecreasing (increments r(r−1)/((r+s)(r+s−1))) and t_s is increasing, so max_{s≤r}min(s,j)/t_s = min(j,r)/t_{min(j,r)}. Hence ‖v‖ ≥ j/max_Kℓ ≥ min(2, j t_{min(j,r)}/min(j,r)), which is ≥ t_j if j ≤ r and > t_r if j > r. Conversely v/t_j ∈ t_j^{−1}Δ_j ⊂ K for j ≤ r. So for j ≤ r, ‖v‖ = t_j, and for j > r, ‖v‖ > t_r. ∎

## 3. Proof of Theorem B
Lemma 2 with U = ∅ (or {0}): for s ≤ r ≤ (d+1)/3, C(d,j−1)/C(d,j) = j/(d−j+1) ≤ 1/2 for j ≤ s, so |t_sK∩Z^d| = 1+2Σ_{j=1}^sC(d,j) ≤ 1+4C(d,s) ≤ 5C(d,s). Apply (T) with k_s = s, δ = 1/5 (r levels). K is a permutation-invariant symmetric polytope and contains ±e_i, so it has interior points. The isotropic version is in Section 4, last paragraph. ∎

## 4. Proof of Theorem A
Let d ≥ 2049, r := ⌊log_8(√d/12)⌋ ≥ 0, k_s := 8^s (0 ≤ s ≤ r), ε := 2^{−r−1}, G_0 := conv⋃_{s=0}^r ±2^{−s}Δ_{k_s}. So 8^r ≤ √d/12.

**Step 1 (the lower bound for all bodies K = conv(G_0∪U), U ⊂ ε[−1,1]^d symmetric convex).** By Lemma 1, 2^sK∩Z^d ⊂ {±v : v∈V_s} ∪ {|z|_1 ≤ 4k_{s−1}}, and it contains ±V_s. For s ≥ 1, 4k_{s−1} = k_s/2, and #{z∈Z^d : |z|_1 ≤ k_s/2} ≤ (2d+1)^{k_s/2} ≤ (3d)^{k_s/2} ≤ (d/k_s)^{k_s} ≤ C(d,k_s), because 3k_s² ≤ d. For s = 0 the set is {0,±e_i}. So |2^sK∩Z^d| ≤ 3C(d,k_s) and (T) gives ‖max_{0≤s≤r}|M_{2^s}^K|‖_{p→p} ≥ (r+1)^{1/p}/3. Also κ̃(2^sK) = k_s/d ≤ d^{−1/2}. Since r+1 ≥ c log d for d ≥ 2049, it remains to choose U permutation invariant such that K is in isotropic position.

**Step 2 (interpolation).** Let U_− := ε[−1,1]^d∩1^⊥, Y := ½U_−, U_+ := Y+[−ε/2,ε/2]·1, U_τ := (1−τ)U_+ + τU_− ⊂ ε[−1,1]^d, K_τ := conv(G_0∪U_τ), 0 ≤ τ ≤ 1. All K_τ are permutation-invariant symmetric convex bodies, they contain B^1 and depend continuously on τ in the Hausdorff metric, so the averages E_τ over K_τ (normalized Lebesgue measure) of polynomials are continuous in τ. By symmetry E_τx_i² does not depend on i and E_τx_ix_j (i≠j) does not depend on (i,j), so K_τ is in isotropic position iff D(τ) := E_τφ² − E_τ|x|² = d(d−1)E_τx_1x_2 vanishes. I show D(1) < 0 < D(0); the intermediate value theorem finishes the proof.
Let ρ := 4^r. Then G_0 ⊂ ρB^1 (the vertex 2^{−s}1_A has ℓ^1-norm 4^s), and ρ/ε = 2·8^r ≤ √d/6. Two facts:
(F1) |1^⊥∩½[−1,1]^d|_{d−1} ≥ 0.6. (The density g of Σx_i, x_i independent uniform on [−½,½], is even and log-concave, so maximal at 0; its variance is d/12; by Chebyshev 3/4 ≤ 4√(d/12) g(0); the section has volume √d g(0) ≥ 0.64.)
(F2) |ρB^1+η[−1,1]^d| = Σ_{j=0}^dC(d,j)(2η)^{d−j}(2ρ)^j/j! ≤ (2η)^dΣ_j(dρ/η)^j/(j!)² ≤ (2η)^d exp(2√(dρ/η)). (The set is {Σ_i(|x_i|−η)_+ ≤ ρ}; split according to {i : |x_i| > η}.)

*D(1) < 0.* x ∈ K_1 is x = (1−θ)g+θu, g∈G_0, u∈U_−, φ(u) = 0; so |φ(x)| ≤ |g|_1 ≤ ρ and E_1φ² ≤ 16^r. K_1 contains the double pyramid over U_− with apices ±e_1, whose distance from 1^⊥ is d^{−1/2}; so |K_1| ≥ (2/d)d^{−1/2}·0.6(2ε)^{d−1} ≥ ε^d (use ε ≤ 1/2 and 1.2·2^d ≥ d^{3/2}). Among sets of given volume the centred ball minimizes ∫|x|², and |{|x| ≤ R}|^{1/d} ≤ R√(2πe/d), so E_1|x|² ≥ (d/(d+2))(d/(2πe))ε² ≥ ε²d/35 = d/(140·4^r). As 64^r ≤ d/144, 16^r < d/(140·4^r).

*D(0) > 0.* Upper bound: |x|² is convex, so E_0|x|² ≤ max(max_s4^{−s}8^s, dε²) = max(2^r,dε²) = dε² (as 4·8^r ≤ d). Lower bound for E_0φ²: let π be the orthogonal projection onto 1^⊥, and h(y) := |{x∈K_0 : φ(x) = y}|_{d−1}; φ has density h/∫h. A point of K_0 is x = (1−θ)g+θ(y'+c1), g∈G_0, y'∈Y, |c| ≤ ε/2; so π(x) = (1−θ)π(g)+θy' and φ(x) = (1−θ)φ(g)+θcd. Put
 W_1 := ⋃_{½≤θ≤1}((1−θ)π(G_0)+θY), W_0 := ⋃_{0≤θ≤½}((1−θ)π(G_0)+θY).
Always h(y) ≤ |W_0|+|W_1|. If |y| ≤ dε/8 then h(y) ≥ |W_1|: given θ ≥ ½, g, y', the choice c = (y−(1−θ)φ(g))/(θd) satisfies |c| ≤ (dε/8+ρ/2)/(d/2) = ε/4+ρ/d ≤ ε/2.
Claim |W_0| ≤ |W_1|. By (F1), |W_1| ≥ |Y| ≥ 0.6ε^{d−1}. Next W_0 ⊂ π(G_0)+½Y, and (π(G_0)+½Y)+[−ε/100,ε/100]·1 ⊂ ρB^1+η[−1,1]^d with η := ε/4+ε/100+ρ/d ≤ 0.3ε (since π(g) = g−(φ(g)/d)1, |φ(g)| ≤ ρ, and ρ/d ≤ ε/(6√d)). The left side has volume |π(G_0)+½Y|_{d−1}·(ε/50)√d. By (F2) and dρ/η ≤ 4dρ/ε ≤ (2/3)d^{3/2},
 |W_0| ≤ (50/(ε√d))(0.6ε)^d exp(1.64 d^{3/4}) ≤ 0.6ε^{d−1} for d ≥ 2049 (0.51·2049 > 1040, 1.64·2049^{3/4} < 500). This proves the claim.
So for every y_0 > 0, P_0(|φ| ≤ y_0) ≤ 2y_0·2|W_1|/((dε/4)|W_1|) = 16y_0/(dε); with y_0 = dε/32, E_0φ² ≥ ½(dε/32)² = d²ε²/2048 > dε² ≥ E_0|x|² for d ≥ 2049. ∎

**Isotropic version of Theorem B.** Take Lemma 2 with r = ⌊√d/12⌋, ε = 1/2, G_0 = conv⋃±t_s^{−1}Δ_s, ρ = r/t_r ≤ r and the same U_τ. Step 2 used only: G_0 ⊂ ρB^1, ±e_i ∈ G_0, ρ/ε ≤ √d/6, ρ² < ε²d/35, max_{G_0}|x|² ≤ dε². These hold (ρ² ≤ d/144 < d/140; |t_s^{−1}1_A|² ≤ r ≤ d/4). ∎

## 5. Proof of Theorem C
**Comparison lemma** (the argument of BMSW's comparison principle, for general lattices). Let E be a k-dimensional space, Λ ⊂ E a lattice, H ⊂ E a symmetric convex body, Q a bounded measurable fundamental domain of Λ with Q ⊂ cH. Then for t ≥ 2ck, f ≥ 0 on Λ, F := f(λ) on λ+Q: M_t^{H,Λ}f(λ) ≤ 2e·|(t+2c)H|^{−1}∫_{(t+2c)H}F(x−y)dy for all x∈λ+Q; so ‖sup_{t≥2ck}|M_t^{H,Λ}|‖_{ℓ^p(Λ)} ≤ 2e‖M_*^{H,cont}‖_{L^p(E)}.
*Proof.* (t−c)H ⊂ ⋃_{μ∈tH∩Λ}(μ+Q) gives |tH∩Λ||Q| ≥ |(t−c)H|. For μ∈tH∩Λ, u∈Q, x∈λ+Q: x−(λ−μ+u) ∈ Q+tH−Q ⊂ (t+2c)H, so |Q|Σ_μf(λ−μ) = Σ_μ∫_QF(λ−μ+u)du ≤ ∫_{(t+2c)H}F(x−y)dy. Finally ((t+2c)/(t−c))^k ≤ ((1+1/k)/(1−1/(2k)))^k ≤ 2e. ∎
**Trivial bounds.** (i) N radii: ‖max_{j≤N}|M_{t_j}|‖_{p→p} ≤ N^{1/p}. (ii) |RG∩Λ| ≤ (2R/R'+1)^k|R'G∩Λ| for R ≥ R' (maximal family of disjoint translates x_i+(R'/2)G, x_i∈RG∩Λ). If the numbers |tG∩Λ|, t∈I, lie in N dyadic intervals [2^j,2^{j+1}), then sup_{t∈I}M_t|f| ≤ 2max_{j≤N}M_{t_j}|f|, t_j = a largest radius in the j-th class (finitely many sets), so ‖sup_{t∈I}|M_t|‖_{p→p} ≤ 2N^{1/p}. With I = [R,2R): |tG∩Z^d| varies by a factor ≤ 5^d on I, so N ≤ d log_25+2; this is the last statement of Theorem C.
**Permutation-invariant G.** E(t) := span(tG∩Z^d) is increasing in t and invariant under permutations, so E(t) ∈ {0, R1, 1^⊥, R^d}. Let t_0 be the first radius with E ≠ 0 and t_1 ≥ t_0 the first with E = R^d. For t < t_0, M_t = Id.
(1) If E(t) = R1, M_t is an average over {j1 : |j| ≤ J(t)}: one-dimensional Hardy–Littlewood, norm ≤ C_p.
(2) If E(t) = 1^⊥ on [t_0,t_1): a nonzero z∈t_0G∩Z^d∩1^⊥ has z_i ≠ z_j for some i,j, and z−σ_{ij}z = (z_i−z_j)(e_i−e_j) ∈ 2t_0G; so e_i−e_j ∈ 2t_0G for all i≠j. For Λ = Z^d∩1^⊥, H = G∩1^⊥, k = d−1, the fundamental domain {Σ_{i<d}u_i(e_i−e_d) : u_i∈[−½,½)} lies in (d−1)t_0H. The comparison lemma covers t ≥ 2(d−1)²t_0. In [t_0,2(d−1)²t_0) there are O(log 2d) dyadic radii, and by (ii) N = O(d log 2d).
(3) On [t_1,∞): some z∈t_1G∩Z^d is not in R1, so e_i−e_j∈2t_1G as before; some z' has φ(z') ≠ 0, and averaging over permutations gives (φ(z')/d)1∈t_1G, so (1/d)1∈t_1G. For x∈[−½,½)^d, x = φ(x)·(1/d)1 + y, |φ(x)| ≤ d/2, y∈1^⊥, |y|_1 ≤ d, and y = Σw_{ij}(e_i−e_j) with w ≥ 0, Σw_{ij} = |y|_1/2 ≤ d/2; so [−½,½)^d ⊂ (3d/2)t_1G. The comparison lemma covers t ≥ 3d²t_1; [t_1,3d²t_1) has O(log 2d) dyadic radii and N = O(d log 2d).
The continuous maximal functions are bounded on L^p(R^k), p > 3/2, uniformly in k and in the symmetric convex body (Bourgain, Carbery; quoted from Niksiński l. 245 — I did not read the originals). Adding the at most five pieces proves Theorem C. ∎

## 6. Sanity checks (the proofs do not depend on them)
- `scripts/check_dyadic.py` (output `out_check_dyadic.txt`): Lemma 1 with U = ε[−1,1]^d, gauge computed by linear programming for all integer vectors with entries in {−4,…,4} up to symmetry: (d;k_s) = (6;1,2,5), (7;1,3,6), (9;1,3,8): 0 violations.
- `scripts/check_body.py` (`out_check_body.txt`): Lemma 2 with U = ∅, d = 8 (r = 3), d = 11 (r = 4), entries in {−3,…,3}: 0 violations.
- `scripts/check_volume_formula.py` (`out_check_volume_formula.txt`): (F2) by Monte Carlo (d = 3,4,5) and (F1) (d = 2,…,50).
- `scripts/maxratio.py` (`out_maxratio.txt`): for the bodies of Theorem B the pushed-forward one-dimensional ratio (Σ_jmax_sμ_s(j)²)^{1/2} is 1.78, 3.24, 10.3, 32.5 for d = 30, 100, 1000, 10000 (the proof gives r^{1/2}/5 = 11.5 for d = 10000).

## What this does and does not settle
Settled: Question 1.9 of arXiv:2608.17302v1 (yes), for every p ∈ [1,∞) and already for dyadic radii with κ̃ ≤ d^{−1/2} and bodies in isotropic position; hence invariance under sign changes cannot be dropped in Niksiński's Theorems 1.4 and 1.5 or in his Conjecture 1.7; the exact order (log d)^{1/p} of the worst dyadic norm for permutation-invariant bodies (p > 3/2).
Not settled: P408 (B^q at intermediate radii; p < 2) and Conjecture 1.7 — the examples are far from 1-symmetric and say nothing about them; the factor (log d)^{1/p} between the lower and the upper bound for all radii; Theorem C for p ≤ 3/2; the best rate for all radii in isotropic position.
Why sign changes matter: if all sign patterns of v are in tG, the level |v| = k pushes forward under φ to a law of width √k instead of the atom k, and the disjointness of the sets B_s is lost.
Novelty: no answer to Question 1.9 in the later papers that I read (arXiv:2609.10763 l. 205–215; arXiv:2609.10083 l. 40–440; arXiv:2612.25621 — Mirek–Niksiński–Szarek–Wróbel, preprint, continuous setting, AI-assisted per its l. 804–808 — l. 270–285, 796–808), nor in an arXiv listing search on 22 Dec 2026; arXiv:2608.17302 had only version 1. No exhaustive literature search.
