# P128, class U: Σε_j² < ∞ and ΣP_k = ∞ do not imply E ∈ U (Theorem F)

22 December 2026, begun 18:52 UTC. Status: **claim, not checked by anybody else.** This text does not change `CONSTRUCTOR.md` (Theorem D) and
`THEOREM-E.md` (Theorem E). "The paper" is `papers/p128-null-sets-uniqueness-harmonic-functions.tex`.

## 0. Statement

E is a symmetric Cantor set as in the paper: E_0 ⊂ T is a closed arc of length L_0 < 2π; step j removes the open middle arc of relative length ε_j ∈ (0,1) from each of
the 2^{j−1} arcs; P_k = Π_{j≤k}(1−ε_j). In the table of open cases for symmetric Cantor sets (AUDIT.md, Section 6.4) the last line is: |E| = 0, Σε_j² < ∞, ΣP_k = ∞, and no
sufficient condition for E ∈ U applies. A natural guess is that all these sets are in U. This is false.

**Theorem F.** Let e_1, e_2, … ∈ (0,½], R_i = Π_{m≤i}(1−e_m), and suppose that Σ_i R_i < ∞. Then there are integers 0 < j_1 < j_2 < … and a sequence (ε_j) in (0,1) with ε_{j_i} = e_i for all i
such that the symmetric Cantor set E is **not in U**. The differences j_{i+1}−j_i can be made as large, and the sum of all ε_j with j ∉ {j_1,j_2,…} as small as we like. More precisely, E ∉ U holds if each j_{i+1}
is large enough (depending on j_1,…,j_i and ε_1,…,ε_{j_i}) and the numbers ε_j with j_i < j < j_{i+1} are small enough (depending also on j_{i+1}). The number L_0 ∈ (0,2π) is arbitrary.

**Corollary.** There is a symmetric Cantor set E with |E| = 0, Σ_jε_j² < ∞, Σ_kP_k = ∞ and E ∉ U. So E is not a Beurling–Carleson set, it is not in S_3, and it is not in U.

*Meaning.* For Beurling–Carleson sets E ∉ U is Carleson's theorem, and for Σε_j² = ∞ it follows from E ∈ S_3. The sets in the Corollary are outside U for another reason. In Theorems D and E one cannot replace
the condition on limsup by the condition ΣP_k = ∞, if no regularity of (ε_j) is assumed. The relevant sum for these sparse sequences is ΣR_i, the sum over the *large* steps only.

## 1. Conventions

E_j, L_j, arcs and gaps of generation j are as in the paper; T∖E_0 is the gap of generation 0. ∂E_j is the finite set of all end points of the gaps of generation ≤ j. We write z = e^{iw}, ℍ = {Im w > 0} and
κ_w(θ) = cot((w−θ)/2). For a real function h on T let iH[h](w) = −(1/2π)∫_T h κ_w dθ, as in the paper. This function is analytic in the disc D, its imaginary part is the Poisson integral of h, and it is real on T∖supp h.
If h is Hölder continuous with exponent ½, so is iH[h] on the closed disc (Privalov). Let 𝓗 be the algebra of all functions that are analytic in D and Hölder continuous with exponent ½ on the closed disc.

For j ≥ 0 let **𝓕_j** be the real vector space of all f ∈ 𝓗 with
(i) f is real on E_j; (ii) ∫_ℓ Im f dθ = 0 for every gap ℓ of generation ≤ j; (iii) f = 0 on ∂E_j.

By lem:reform(b) of the paper E ∉ U if |E| = 0 and there is Φ ≠ 0 in the disc algebra with Φ(0) = 0, ∫_ℓ Im Φ = 0 for every gap ℓ of E, and Re Φ = 0 on E. We construct Φ as a limit of functions f_i ∈ 𝓕_{j_i}
that are bounded on T and very small on E_{j_i}. The gaps between the large steps cause no trouble: f_i is real on E_{j_i}, so ∫_t Im f_i = 0 for every gap t ⊂ E_{j_i}.

## 2. The cell function

**Lemma 1.** Let 0 < e < 1 and M ≥ 0. There is a function p with period 1, continuous on the closed half-plane {Im w ≥ 0} and analytic in ℍ, such that
(a) p(w) → 1 uniformly as Im w → ∞;
(b) p is real and |p| ≤ 4e^{−eM} on R_e = {x ∈ ℝ: dist(x,ℤ) ≥ e/2}, and |p| ≤ 4e^{(1−e)M} everywhere;
(c) p is Hölder continuous with exponent ½, and g = Im p|_ℝ is odd.

*Proof.* J(u) = u − (u²−1)^{1/2}, with the branch that is ~ u at ∞, maps the complement of [−1,1] in the sphere conformally onto the unit disc, J(∞) = 0. J is odd, J(ū) = conj J(u), J maps ℍ onto the lower half of the disc, and it is
continuous on ℍ ∪ ℝ ∪ {∞}, Hölder continuous with exponent ½, with |J| = 1 on [−1,1] and J real on ℝ∖(−1,1). Let τ = tan(πe/2), u(w) = tan(πw)/τ, s(w) = −J(u(w)). Since tan(πw) = −i(ζ−1)/(ζ+1) with ζ = e^{2πiw}, tan(π·) maps ℍ into ℍ, and
tan(πw) → i uniformly as Im w → ∞. So s has period 1, is analytic in ℍ with values in the upper half of the unit disc, Hölder-½ up to ℝ, real on R_e (there |u| ≥ 1), and s(w) → −J(i/τ) = i((1+τ^{−2})^{1/2} − τ^{−1}) = iσ with σ = tan(πe/4).
Let T = 2M/π, 0 < r < 1 and
 P(s) = cos( T log((1+rs)/(1−rs)) ) / cosh(2T arctan(rσ)), |s| ≤ 1.
For |s| ≤ 1 the quotient (1+rs)/(1−rs) has positive real part, so the imaginary part of its logarithm is in (−π/2,π/2), and |cos(…)| ≤ cosh(Tπ/2) = cosh M ≤ e^M. For real s ∈ [−1,1] we have |cos(…)| ≤ 1. As log((1+irσ)/(1−irσ)) = 2i arctan(rσ), P(iσ) = 1.
For r → 1 we have 2T arctan(rσ) → 2T·πe/4 = eM, and cosh(eM) ≥ ½e^{eM}. So we can fix r < 1 with cosh(2T arctan(rσ)) ≥ ¼e^{eM}. Let p = P∘s. This gives (a) and (b), and (c) without the last statement, because P is analytic in |s| < 1/r.
Finally u(−w̄) = −conj u(w), so s(−w̄) = −conj s(w); and P is even with real Taylor coefficients. So p(−w̄) = conj p(w), and g is odd. ∎

**Lemma 2.** Let p, g be as in Lemma 1, g_0 = g on [−½,½] and g_0 = 0 elsewhere. So g_0 is odd, Hölder-½ and supported in [−e/2,e/2]. Let q(w) = (1/π)∫ g_0(x)(x−w)^{−1}dx for w ∈ ℍ. Then q extends continuously to {Im w ≥ 0},
|q(w)| ≤ C_p(1+|w|²)^{−1}, and p(w) = 1 + Σ_{m∈ℤ} q(w−m).

*Proof.* The continuity is Privalov's theorem. As ∫g_0 = 0, q(w) = (1/π)∫g_0(x)·x/((x−w)w)dx = O(|w|^{−2}) for |w| ≥ 2. So the sum converges uniformly, and it tends to 0 as Im w → ∞. Its imaginary part is the Poisson integral of g,
and this is Im p, because p is bounded. So p − Σq(·−m) is a real constant, and it is 1 by (a). ∎

Here and below C_p denotes constants that depend only on p, that is, on e and M (they may change from line to line).

**Lemma 3.** Let 0 < λ ≤ 1, let θ_1,…,θ_N ∈ T have mutual distances at least λ/2, and let Q = iH[h], h(θ) = Σ_i g_0((θ−θ_i)/λ), where the supports of the summands are disjoint. For w let [w−θ_i] be the representative modulo 2π with real part in (−π,π]. Then
(a) |Q(w) − Σ_i q([w−θ_i]/λ)| ≤ C_pλ for 0 ≤ Im w ≤ 1; (b) |Q(w)| ≤ C_p for all w; (c) |Q(w)| ≤ C_pλ/ρ if λ ≤ ρ ≤ 1 and |[w−θ_i]| ≥ ρ for all i.

*Proof.* c(v) = ½cot(v/2) − 1/v is analytic with bounded derivative on {|Re v| ≤ π+½, |Im v| ≤ 1}. We have −(1/2π)κ_w(θ) = −(1/π)(1/(w−θ) + c(w−θ)). The first term gives q([w−θ_i]/λ) (substitute θ = θ_i+λx), and the second one at most C_pλ², since
∫g_0 = 0. As N ≤ C/λ, (a) follows. For Im w > 1 each summand of Q is at most C_pλ², since ∫g_0 = 0 and ∂_θκ_w is bounded; so |Q| ≤ C_pλ there. Now (b) and (c) follow from |q(w)| ≤ C_p(1+|w|²)^{−1}. ∎

## 3. One large step

**Proposition.** There is an absolute constant B ≥ 1 with the following property. Let j ≥ 0, let L_0, ε_1,…,ε_j be given, let f^{(1)}, f^{(2)} ∈ 𝓕_j and let D be a real number with |f^{(ν)}| ≤ e^{−D} on E_j (ν = 1,2).
Let 0 < e′ < e ≤ ½, s > 0, D ≥ s+B, z_1 ∈ D∖{0} (a point of the disc) and δ > 0. For all sufficiently large n, for all sufficiently small ε_{j+1},…,ε_{j+n−1} (depending on n), and for ε_{j+n} = e there are functions F^{(1)}, F^{(2)} ∈ 𝓕_{j+n} with
(a) |F^{(ν)}| ≤ e^{−D⁺} on E_{j+n}, where D⁺ = (D − e′s − B)/(1−e′);
(b) |F^{(ν)} − f^{(ν)}| ≤ e^{−s} on the closed disc;
(c) |F^{(ν)}(z_1) − f^{(ν)}(z_1)| ≤ δ.

*Proof.* The construction is the same for ν = 1, 2; we write f, F. Let M = (D−s−B)/(1−e′) ≥ 0, and let p, g_0, q be as in Lemmas 1 and 2 for **e′** and M. Let ‖f‖ be the maximum of |f| and C_f a Hölder constant of f on T (exponent ½).
We use a small number ϑ > 0 (tolerance) and choose the parameters in the order ϑ, ρ, n, (ε_{j+1},…,ε_{j+n−1}), η. We write o(1) for quantities that tend to 0 if n is fixed and ε_{j+1},…,ε_{j+n−1} → 0.

*Step 1: positions.* Let λ = 2^{−(n−1)}L_j. Let θ_1,…,θ_N be the centers of the N = 2^{j+n−1} arcs of generation j+n−1. If ε_{j+1},…,ε_{j+n−1} → 0, these arcs converge to the intervals of length λ into which the arcs of generation j are
divided; let θ_i^0 be the centers of these intervals, so θ_i = θ_i^0 + o(1), and L_{j+n−1} = λ + o(1). The gap ℓ_i of generation j+n with center θ_i has length eL_{j+n−1} > e′λ, if these ε's are small. So the closed arc σ_i ("slit") with center θ_i and length e′λ
is contained in the open gap ℓ_i. The mutual distances of the θ_i are at least λ/2. Let Q = iH[Σ_i g_0((θ−θ_i)/λ)] as in Lemma 3 and
 f̃ = f·(1+Q).
Q ∈ 𝓗 is real on T∖∪σ_i, and σ_i ⊂ ℓ_i ⊂ E_j.

*Step 2: estimates for f̃.* Let ω(ρ) be the maximum of |f| on the set of all points of T with distance at most ρ from ∂E_j. As f = 0 on ∂E_j, ω(ρ) → 0 for ρ → 0. Let λ ≤ ρ.
- If x ∈ T has distance at most ρ from ∂E_j, then |f(x)| ≤ ω(ρ), and |f̃(x)| ≤ C_pω(ρ) by Lemma 3(b).
- If x ∈ T∖E_j has distance at least ρ from E_j, or if x = w_1, where z_1 = e^{iw_1} and ρ ≤ Im w_1, then |f̃(x)−f(x)| ≤ ‖f‖C_pλ/ρ by Lemma 3(c).
- Let x be in an arc I = [a,a+L_j] of generation j, with distance at least ρ from ∂I. The points θ_i^0 ∈ I are a+(m−½)λ, 1 ≤ m ≤ 2^{n−1}. In the sum of Lemma 3(a) we keep only the terms with |[x−θ_i^0]| < ρ. For them θ_i^0 ∈ I and [x−θ_i^0] = x−θ_i^0, and by the uniform
 continuity of q they change by o(1) if θ_i is replaced by θ_i^0. The other terms have |[x−θ_i]| ≥ ρ/2 for small ε_{j+1},…,ε_{j+n−1}, so together they are at most C_pλ/ρ. In the same way, p((x−a)/λ+½) = 1+Σ_{m∈ℤ}q((x−a−(m−½)λ)/λ) by Lemma 2, and the terms with |x−a−(m−½)λ| ≥ ρ
 are together at most C_pλ/ρ; the remaining ones have 1 ≤ m ≤ 2^{n−1}, because x has distance at least ρ from ∂I. Hence
 |1 + Q(x) − p((x−a)/λ+½)| ≤ C_pλ/ρ + o(1).   (3.1)
 If moreover x ∈ E_{j+n}, then x ∉ ∪ℓ_i ⊃ ∪σ_i, so |x−θ_i^0| ≥ e′λ/2−o(1) for all i, and (x−a)/λ+½ has distance at least e′/2 − o(1) from ℤ. By Lemma 1(b) and the uniform continuity of p the value of p in (3.1) is at most 4e^{−e′M} + o(1) in absolute value. For all x it is at most 4e^{(1−e′)M}.

These cases cover T: a point of T∖E_j that has distance less than ρ from E_j has distance less than ρ from ∂E_j. So, if ρ is small, then n large, then ε_{j+1},…,ε_{j+n−1} small:
 |f̃| ≤ 4e^{−D−e′M} + ϑ on E_{j+n}; |f̃| ≤ 4e^{−D+(1−e′)M} + ϑ on E_j; |f̃−f| ≤ ϑ on T∖E_j and at z_1.   (3.2)

*Step 3: the integrals.* On a gap ℓ′ of generation ≤ j the function Q is real, so ∫_{ℓ′}Im f̃ = ∫_{ℓ′}(1+Q)Im f = ∫_{ℓ′}Q·Im f =: d_{ℓ′}. This is the integral of Im(f̃−f), so |d_{ℓ′}| ≤ 2πϑ. On the gaps of the generations j+1,…,j+n−1 the function f̃ is real, since they are in E_j and outside of
the slits. For ℓ_i we get, since f is real on ℓ_i ⊂ E_j and ∫g_0 = 0,
 d_i := ∫_{ℓ_i}Im f̃ dθ = ∫(f(θ)−f(θ_i))g_0((θ−θ_i)/λ)dθ, |d_i| ≤ C_fC_pλ^{3/2}.
Fix b ∈ C_c^∞((−½,½)), b ≥ 0, ∫b = 1, and for each of the finitely many gaps ℓ′ of generation ≤ j a function b_{ℓ′} ∈ C_c^∞(ℓ′) with ∫b_{ℓ′} = 1 (they do not depend on n). Let b_i(θ) = (e′λ)^{−1}b((θ−θ_i)/(e′λ)); its support is in σ_i. Let
 f̂ = f̃ − Σ_i d_i iH[b_i] − Σ_{ℓ′} d_{ℓ′} iH[b_{ℓ′}].
As Im iH[b_i] = b_i on T, f̂ ∈ 𝓗 is real on E_{j+n} and on the gaps of the generations j+1,…,j+n−1, and ∫_ℓ Im f̂ = 0 for all gaps ℓ of generation ≤ j+n. For x ∈ T we have |iH[b_i](x)| ≤ C(e′λ+|[x−θ_i]|)^{−1}, so on T
 Σ_i|d_i||iH[b_i]| ≤ C_fC_pλ^{3/2}·C( 1/(e′λ) + λ^{−1}log(2π/λ) ) ≤ C_fC_p′λ^{1/2}log(2π/λ),
and this tends to 0 as n → ∞. (A sum of moduli of functions in 𝓗 is subharmonic, so a bound on T holds on the closed disc.) So for large n |f̂−f̃| ≤ ϑ + C_jϑ on the closed disc, where C_j depends only on the functions b_{ℓ′}.

*Step 4: zeros at the end points.* Fix φ ∈ C_c^∞((½,3/2)), real, with ∫φ = 0 and ∫φ(x)x^{−1}dx = π. The function v(w) = (1/π)∫φ(x)(x−w)^{−1}dx satisfies v(0) = 1 and |v(w)| ≤ C_0(1+|w|²)^{−1} for Im w ≥ 0 and for Im w ≤ 0 (boundary values from the respective side), C_0 ≥ 1 absolute.
Let A = ∂E_{j+n}. For a ∈ A let φ_a(θ) = φ((θ−a)/η), if the gap with the end point a is on the right of a, and φ_a(θ) = −φ((a−θ)/η), if it is on the left. For small η the support of φ_a is in this gap. Let h_a = iH[φ_a]. As in the proof of Lemma 3,
h_a(w) = v(±[w−a]/η) + O(η²), with + in the first and − in the second case. So h_a(a) = 1+O(η²), and h_a(a′) = O(η²) for a ≠ a′ ∈ A, with constants that depend on A. These numbers are real. For small η the linear system Σ_{a∈A}c_ah_a(a′) = f̂(a′) (a′ ∈ A) therefore has a real solution with |c_a| ≤ 2max_A|f̂|. Let
 F = f̂ − Σ_{a∈A}c_ah_a.
Then F ∈ 𝓗, F = 0 on A, F is real on E_{j+n}, and ∫_ℓ Im F = 0 for all gaps of generation ≤ j+n, since ∫φ_a = 0. So F ∈ 𝓕_{j+n}. For small η we have Σ_a|h_a| ≤ C_0+1 on T, and so on the closed disc, because for x ∈ T at most one point of A has distance less than half of the smallest distance in A from x, and the other terms are O(η²). So
 |F−f̂| ≤ 2(C_0+1)·max_{E_{j+n}}|f̂| on the closed disc, and |F(z_1)−f̂(z_1)| ≤ ϑ for small η.   (3.3)

*Step 5: conclusion.* Let m = e^{−D−e′M}. We choose ϑ with (3+C_j)ϑ ≤ min(m,δ). By (3.2) and Step 3, |f̂| ≤ 5m on E_{j+n}. By (3.3) |F| ≤ 5m(1+2(C_0+1)) = 5(2C_0+3)m on E_{j+n}, and |F−f̂| ≤ 10(C_0+1)m on the closed disc. On T∖E_j we get |F−f| ≤ m + 10(C_0+1)m.
On E_j we get |F−f| ≤ |f̃|+|f|+|f̂−f̃|+|F−f̂| ≤ (4+1+1+10(C_0+1))e^{−D+(1−e′)M}. Let **B = log(16(C_0+1))**. Then on T
 |F−f| ≤ e^{B−D+(1−e′)M} = e^{−s},
and (b) follows from the maximum principle. As 5(2C_0+3) ≤ e^B, on E_{j+n} we have |F| ≤ e^{B−D−e′M}, and
 D + e′M − B = ( (1−e′)D + e′D − e′s − e′B − (1−e′)B )/(1−e′) = (D−e′s−B)/(1−e′) = D⁺. This is (a). At z_1 all errors together are at most (3+C_j)ϑ ≤ δ. ∎

## 4. Proof of Theorem F

*Numbers.* Let e′_i = (1−2^{−i})e_i and R′_i = Π_{m≤i}(1−e′_m). As e_m ≤ ½, (1−e′_m)/(1−e_m) = 1+2^{−m}e_m/(1−e_m) ≤ 1+2^{−m}. So R′_i ≤ 3R_i, and S := Σ_{i≥0}R′_i < ∞. Let s_i = 2log(i+1). Summation by parts gives
 Σ_{i≥0}R′_ie′_{i+1}s_{i+1} = Σ_{i≥0}(R′_i−R′_{i+1})s_{i+1} ≤ s_1 + Σ_{i≥1}R′_i(s_{i+1}−s_i) ≤ 2+2S.
R′_i is non-increasing, so (i+1)R′_i ≤ S, and R′_i(s_{i+1}+B) ≤ S(2+B) for all i ≥ 0. Let D_0 = 1+(2+2S)+BS+S(2+B) and D_{i+1} = (D_i−e′_{i+1}s_{i+1}−B)/(1−e′_{i+1}). For K_i = R′_iD_i this means K_{i+1} = K_i−R′_i(e′_{i+1}s_{i+1}+B). Hence
 K_i ≥ D_0−(2+2S)−BS = 1+S(2+B) for all i. So **D_i ≥ s_{i+1}+B** and **D_i ≥ 1/R′_i → ∞**.

*Start.* Let j_0 = 0 and ℓ_0 = T∖E_0 with the end points a_1, a_2. Fix z_1 = e^{iw_1} ∈ D∖{0}. The functions 1, κ_{a_1}, κ_{a_2}, Re κ_{w_1}, Im κ_{w_1} on ℓ_0 are linearly independent over ℝ: the analytic continuations in θ of κ_{a_1} and κ_{a_2} are the only ones with a pole at a_1 and at a_2, and αRe κ_{w_1}+βIm κ_{w_1} = ½(α−iβ)cot((w_1−θ)/2)+½(α+iβ)cot((w̄_1−θ)/2) has a pole at w_1 if (α,β) ≠ (0,0). So there are real functions g^{(1)}, g^{(2)} ∈ C_c^∞(ℓ_0)
with ∫g^{(ν)} = 0 for which iH[g^{(ν)}] vanishes at a_1 and a_2 and has at z_1 the values 1 (ν=1) and i (ν=2). For small t > 0 the functions f_0^{(ν)} = t·iH[g^{(ν)}] are in 𝓕_0 and satisfy |f_0^{(ν)}| ≤ e^{−D_0}.

*Induction.* Let j_i, ε_1,…,ε_{j_i} and f_i^{(1)}, f_i^{(2)} ∈ 𝓕_{j_i} with |f_i^{(ν)}| ≤ e^{−D_i} on E_{j_i} be given. We apply the Proposition with D = D_i, s = s_{i+1}, e = e_{i+1}, e′ = e′_{i+1}, δ = t2^{−i−3}. It gives j_{i+1} = j_i+n with n as large as we like, small numbers ε_j for j_i < j < j_{i+1}, ε_{j_{i+1}} = e_{i+1}, and functions f_{i+1}^{(ν)} ∈ 𝓕_{j_{i+1}} with
 |f_{i+1}^{(ν)}| ≤ e^{−D_{i+1}} on E_{j_{i+1}}, |f_{i+1}^{(ν)}−f_i^{(ν)}| ≤ e^{−s_{i+1}} = (i+2)^{−2} on the closed disc, |f_{i+1}^{(ν)}(z_1)−f_i^{(ν)}(z_1)| ≤ t2^{−i−3}.

*Limit.* So f_i^{(ν)} converges uniformly on the closed disc to a function Φ^{(ν)} in the disc algebra. Let E = ∩E_j. As P_{j_i} ≤ R_i → 0, |E| = 0. If x ∈ E, then x ∈ E_{j_i} and |f_i^{(ν)}(x)| ≤ e^{−D_i} for all i, so Φ^{(ν)}(x) = 0. If ℓ is a gap of E of generation j, then ∫_ℓ Im f_i^{(ν)} = 0 for j_i ≥ j, so ∫_ℓ Im Φ^{(ν)} = 0.
Therefore Im Φ^{(ν)}(0) = (1/2π)∫_T Im Φ^{(ν)}dθ = 0, so the numbers Φ^{(ν)}(0) are real, and there are real numbers (c_1,c_2) ≠ (0,0) with Φ(0) = 0 for Φ = c_1Φ^{(1)}+c_2Φ^{(2)}. We have |Φ^{(1)}(z_1)−t| ≤ t/4 and |Φ^{(2)}(z_1)−it| ≤ t/4, so
|Φ(z_1)| ≥ t(c_1²+c_2²)^{1/2} − (|c_1|+|c_2|)t/4 > 0. So Φ ≠ 0 has all the properties in Section 1, and E ∉ U. ∎

*Proof of the Corollary.* Let e_i = 2/(i+3). Then R_i = 6/((i+2)(i+3)), so ΣR_i < ∞. In Theorem F choose j_{i+1}−j_i ≥ (i+3)² and Σ_{j∉{j_i}}ε_j ≤ ½. Then Σε_j² ≤ Σe_i²+½ < ∞. For j_i ≤ k < j_{i+1} we have P_k ≥ ½R_i, so the sum of these P_k is at least (i+3)²·3/((i+2)(i+3)) ≥ 3, and ΣP_k = ∞.
By Section ss:BC of the paper E is not a Beurling–Carleson set, and by thm:cantor(a) E ∉ S_3. ∎

## 5. What this does and does not settle

- It settles, in the negative, the guess "|E| = 0, Σε_j² < ∞ and ΣP_k = ∞ imply E ∈ U" for symmetric Cantor sets without a regularity condition. So for these sets "E ∉ U" is not equivalent to "E ∈ S_3 or E is a Beurling–Carleson set".
- It does not say anything about regular sequences. The case ε_j = 1/(j+1), and more generally ε_j = 1/j+γ/(j log j) with 0 ≤ γ ≤ 1, stays open.
- The integers j_i are not explicit. The proof does not decide the example ε_{2^i} = β/i, ε_j = 2^{−j} for the other j (AUDIT.md, Section 6.4, "Irregular sequences"), for β ≥ ½. (For j_i that grow fast enough and small enough other ε_j Theorem F gives E ∉ U for β > 1, and Theorem D gives E ∈ U for β < ½.)
- The proof is the usual idea of correcting a function by rapidly oscillating factors; Lemma 1 is the extremal function of the two-constants theorem for functions that are real on one part of the boundary. I do not know a source where this is used for the class U, but I did not make a separate search for Theorem F.
- Checks: `sparse/cell_check.py` tests the formulas of Lemma 1 numerically for five pairs (e,M). Nobody except me has read the proof.
