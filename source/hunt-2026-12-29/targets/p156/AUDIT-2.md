*Written by an independent AI agent (Grok Bot using Grok Build) about the text in `RESULT.md` of this folder (the published file has an additional heading with the corrections). This report covers Sections 7 to 11; for the rest see `AUDIT-1.md`. The programs are in `checks/audit-2`. No human has checked the proof or this report.*

# Audit of P156 v1, part B (Sections 7 to 11)

Object: `RESULT.md`, version 1, sha256 `fd7660e21275d487e21c434a93f4735c938aa4b4a8af8b5b36c9db1eebc77434` (checked).
Referee: AI agent, audit 2, 30 December 2026.

## 1. Verdict

**My part as a whole: VALID WITH MINOR FIXES.**

I found no error in the mathematics of Sections 7 to 10. Every inequality there was re-derived twice. All fixes concern text: one statement about the literature is wrong (finding F1), and some credits and remarks are incomplete or too strong (F2 to F8).

| Item | Verdict |
|---|---|
| Lemma 13 (non-degeneracy) | VALID |
| 7.3 Step 1 (from the datum to an interval of length λ^{-Cc_0}) | VALID |
| 7.4 Step 2 (exactly one resonant site) | VALID |
| 7.5 Step 3 (second order perturbation theory) | VALID |
| 7.6 Step 4 (elimination) | VALID |
| **Proposition D** (base lemma) | **VALID** |
| Lemma 14 (branches) | VALID |
| Lemma 15 (determinants) | VALID |
| 8.2 and Lemma 16 | VALID |
| **Proposition E** (counting) | **VALID** |
| **Proposition F** (induction) | **VALID**, given Propositions A, B, C |
| **Theorem 2** | **VALID**, given Propositions A, B, C |
| 9.2 Equidistribution, existence of the IDS | VALID |
| Lemma 17 | VALID |
| **Theorem 1** | **VALID**, given Propositions A, B, C |
| **Proposition G** (the set F_v) | **VALID** |
| Section 11 (scope, sources, novelty) | VALID WITH MINOR FIXES |

Propositions A, B and C belong to the other referee. Because Proposition F rests on them, I also went once through all estimates of Sections 1 to 6. I found no error, but the verdict on them is not mine.

## 2. Findings

**F1. Section 11.2, and the same idea in 0.3: a wrong statement about Liu's theorem.** *Must be corrected; no effect on the proofs.*
The note says: "Liu [1] for the optimal loss: a bound N^{1-δ} gives the exponent δ−". This is not what [1] proves. Theorem 2.3 of arXiv:2007.00578v1 (Theorem 2.7 in the published paper) turns a bound L^{1-δ} for the number of bad blocks into a large deviation estimate with exponent (σ-1)δ/b_i + δ²/b_i − ε, that is δ²/b_i − ε as σ → 1. The numbers quoted in 11.3 show this: for the skew shift with v on T one has δ = 1/2, b_i = 1, and the exponent is 1/4 = δ². In the same paper "1/18 comes from (1/3)²/b" with b = 2. (Only Theorem 2.2 there, which bounds the set where the norm of the Green's function is large, has the exponent δ/b_i−.)
In 0.3 the note says that N^δ bad blocks give the exponent 1−δ−. Neither [1] nor the note proves this. [1] gives (1−δ)²−. The note gets 1−7ε' from N^{ε'}, and its method can give at best 1−2δ− (one needs β+δ<1 in Lemma 2, and then the exponent is β−δ).
Corrected text for 11.2: "Known before: the Schur complement/Cartan scheme which turns a sublinear bound for the number of bad blocks into a large deviation estimate (Bourgain, Goldstein and Schlag for the skew shift; Liu [1] with explicit exponents: by [1, Theorem 2.3] a bound N^{1−δ} gives the exponent δ²/b_i − ε, where b_i is the dimension of the phase variable in which Cartan's estimate is used; here b_i = 1 and δ = 1/2, which gives the exponent 1/4 of 11.3), and the standard step from a large deviation estimate to the modulus of continuity of the IDS (Bourgain, Lett. Math. Phys. 51 (2000) 83–118; Schlag, Comm. Math. Phys. 223 (2001) 47–65; [1, Theorem 2.5])."
Corrected text for 0.3: "A bound N^δ with small δ … gives … a large deviation estimate with exponent 1−O(δ) (here N^{ε'} gives 1−7ε'), and then the modulus exp(−(log 1/h)^{1−O(δ)})."

**F2. Section 11.3: what is not improved should be said.** *Minor, but needed for a fair comparison.*
In [1, Theorem 3.19] the threshold is λ_0(v). It depends neither on ω nor on ε. Theorem 1 needs λ ≥ λ_0(v,ω,ε). So Theorem 1 does not contain that result.
Text to add: "In [1] the threshold λ_0(v) depends neither on ω nor on ε. For λ between λ_0(v) and λ_0(v,ω,ε) Theorem 1 says nothing, and [1] remains the best result."
Optional remark: for the cosine λ_0 can be taken uniform on each class {ω : ‖nω‖ ≥ c|n|^{-A} for all n ≠ 0}. Such a class is closed and does not meet F_cos = {0}, and the compactness argument of Lemma 13 works with ω as one more parameter; the other constants depend on ω only through c and A.

**F3. Section 11.3, reference [1]: theorem numbers.** *Minor.*
"Theorem 3.19" is the number in arXiv v1. In the published paper the same theorem is Theorem 3.25 and the remark is Remark 3.26; the published Theorem 3.19 is a different statement. The exponent 1/30 is not in reference [2].
Corrected text: "Theorem 3.19 (Theorem 3.25 in the published paper) …; the remark after it (Remark 7, published Remark 3.26) says that 1/4 can be improved to 1/3 …, and that 1/30 was obtained by K. Tao, Electron. J. Differential Equations 2019, no. 81, Theorem 1.1."

**F4. Section 11.2: credit for the determinant method.** *Minor.*
The exposition [5] treats curves only (one parameter). Section 8.3 uses the version with two parameters (Lemma 15 with g = 2, polynomials in three variables). For this [5] itself points to Pila and Wilkie (Duke Math. J. 133 (2006) 591–616) and Marmon (J. Math. Sci. 171 (2010) 736–744); see also Pila (Ann. Inst. Fourier 55 (2005) 1501–1516). Within spectral theory, the closest earlier argument is Lemma 3.3 of Bourgain, Goldstein and Schlag (Acta Math. 188 (2002) 41–86): it bounds by N^{1−δ} the number of points (n_1ω_1, n_2ω_2) near an algebraic curve by looking at small triangles, that is at 3×3 determinants. The best earlier sublinear bounds for the skew shift that I found are Theorems 3.1 and 4.1 of Liu, Powell and Wang, arXiv:2411.00176.
Text to add: "The version with two parameters used in 8.3 goes back to Pila and to Pila and Wilkie; see also Marmon. Bourgain, Goldstein and Schlag (Acta Math. 188 (2002), Lemma 3.3) used small triangles near an algebraic curve to bound the number of resonant sites for an operator on Z²."

**F5. Section 11.3, reference [3].** *Minor.*
The title given is that of v2, the content that of v1. In v2 (4 October 2026) the theorem holds for all ω in a vector Diophantine class, and the exponents b, σ ∈ (0,1) are not specified; the bound σ < 1/(24d), for a set of ω of positive measure, is only in v1.
Corrected text: "v1 (22 June 2026): σ < 1/(24d), for a set of ω of positive measure; v2 (4 October 2026): all ω in a vector Diophantine class, σ ∈ (0,1) not specified."

**F6. Section 10, Remark 1: "for most v, F_v = ∅".** *Minor: stated without proof.*
Either write "one expects", or replace it by the following, which is easy to prove. *If v is a trigonometric polynomial, then F_v ≠ ∅ if and only if v − ∫v is odd about some point p; F_v is then the set of all 2p − 2x_\* with such p and v(x_\*) = ∫v.* Proof: a nonconstant real trigonometric polynomial takes every complex value on C/Z, and (10.1) extends to complex x. So M has no finite pole and is affine. M fixes v(x_\*) with derivative −1, so v(s−x) + v(x) = 2v(x_\*). Integrate. The converse is immediate.

**F7. Section 11.4.** *Wording.*
The logs agree with the numbers in the text. But `visits.py` uses the linearised curve x = ζ + λ^{-2}R/v'(ζ) with λ = 8, e = 0.3, and the poles of R are cut off smoothly. This should be said. "So the counting statement is far from sharp, and algebraic curves are indeed the obstruction" should read "This suggests that …".

**F8. Small points.** *Cosmetic.*
(a) In 8.4 the case that Lemma 14 gives no pairs for P^{(2)} is not mentioned. It is trivial: then |𝔑_4| ≤ 𝒟^{17}, and the final count holds.
(b) κ is the parameter ε'/8 in 3.1 and the density of states measure in 9.2. Rename one.
(c) "Target (A), (B), (B')" in 0.2 and 11.1 refer to an internal task and should be removed from a public version.

**On the task description.** The summary "known before: the exponent 1/18" is not the right comparison. 1/18 (Corollary 3.17 of arXiv v1) is for potentials v(x,y) on T². For v on T, the model of the note, the known exponent is 1/4 (and 1/3 by a remark), with λ_0 = λ_0(v). The note itself says this correctly in 11.3.

## 3. Section 7

**Lemma 13.** (1) χ = (1,1) is the definition of F_v; for χ = (1,0), (0,1) a constant 1/f_± would make v constant. (2) W(ζ,·) ≢ 0 for every complex ζ, so "R_χ(ζ,·) is constant" is the closed condition N(Y)W(Y') = N(Y')W(Y) for all real Y, Y'. The set of these ζ is compact and misses R/Z; hence ρ_2 exists. (3) If F ≡ 0, then for fixed Y with W ≠ 0 the shifts Y+p, p ∈ Z, give infinitely many zeros of a polynomial with coefficients Σ_j c_{ij}w^j, w = R_χ(ζ,Y). So w lies in a finite set, R_χ is constant on an interval, and N − w_0W ≡ 0, against (2). This is the exact meaning of "periodic and not constant, hence not algebraic". It also works at points Y_0 where R_χ has a pole, because F has none. (4) The parameter set is compact and F is periodic in ζ and Y_0. Correct.

**7.3.** (D3) points satisfy (1+b)λ^{-q^{1/3}} ≤ λ^{-2c_0}. The forbidden radii have measure ≤ 4M²λ^{-4c_0} < ½λ^{-3c_0}. On the circle |v(x_k)−e| ≥ C_R^{-1}λ^{-4Mc_0} − C_vλ^{-5Mc_0} ≥ λ^{-5Mc_0} ≥ λ^{-1/4}, so diag + tK has smallest singular value ≥ λ^{3/4} − 3, the number of zeros is constant in t and in y, and n ≤ 2M·M. On ℰ_1 a zero lies within λ^{-b^β/(4M²)} ≤ λ^{-q^4} of x, so |R| ≤ λ^{-q³/2}. Lemma 5 with a = M_R log λ, K = λ^{c_0} gives at most 4M_R/c_0 discs with exponent (½q³−2M_R)c_0/(4M_R) ≥ 12.5q − ½ if q² ≥ 100M_R/c_0; this beats λ^{-q}b^{-2}. |I_0| = ½b^{-1}λ^{-(5M+1)c_0} ≥ λ^{-7Mc_0}. The trivial datum Q = (y−y_0)^d of 3.3 is excluded, since q_D² ≥ 100M_R/c_0 > d. Correct.

**7.4.** x_l − x_k is real and has the nonzero coefficient l−k in y. The exceptional set has measure ≤ Cb²λ^{-20Mc_0}, against |I_0| ≥ λ^{-7Mc_0}. (3C_R/λ)^{1/M} + (C_Rλ^{-c_2})^{1/M} < 3C_R^{1/M}λ^{-c_2/M} because c_2 ≤ ½. Correct.

**7.5.** x_{k+1} = X+Y and x_{k−1} = X−Y+ω. The first order Neumann term has zero diagonal, so the error in (7.4) is O(λ^{-2+3c_2}). Replacing X by ζ costs λ^{2c_2−1/M} ≤ λ^{-3/(4M)}. End sites give χ = (1,0) or (0,1), and |Λ'| ≥ √b ≥ 2 excludes (0,0). Critical energies: the argument uses only |X−ζ| ≤ λ^{-1/M}, which Lemma 8 gives with the multiplicity bound M, uniformly in e. For fixed (k,j) the set of y is a projection of a compact set, and there are at most 2M² pairs, so (7.7) holds. The representative ζ in C is the same for all y, and |Im ζ| ≤ ρ_2. Correct.

**7.6.** The Taylor remainder is Cλ^{2−(3M+1)/M} ≤ Cλ^{-1}. The quotient space has dimension d̂(2K_3+3−d̂)/2 ≤ d̂(K_3+1) ≤ d_3²+d < (d_3+1)², so the relation exists for every Q̂ of degree d̂ between 1 and d; vertical or reducible Q̂ need no special case, and linear independence of the Y'^iT^j is not needed. The exponent is 2d_3+1−m = −2. c_2d_3 ≤ 1/(4M) gives |F| ≤ Cλ^{-1/(4M)} on ℰ_2 − y_0. Lemmas 6 and 13 give |ℰ_2| ≤ Cλ^{-1/(4Mr_0)}, against |ℰ_2| ≥ λ^{-8Mc_0} ≥ λ^{-1/(8Mr_0)}. Correct.

Order of constants: v, ω, ε → M, C_R, d → d_3 → ρ_2, r_0, c' → c_0 → m, M_R → q_D → q_max → λ_D. No constant is used before it is chosen. None depends on e, z_0, Q or the chosen q.

## 4. Section 8

**Lemma 14.** Resultant bound: the Sylvester determinant has degree ≤ 2𝒟𝒟' ≤ (𝒟+𝒟')². The recursion for U_r is right (I also checked it by computer algebra). On each I_2 the derivatives up to order r_1+1 have constant sign, which gives |ξ^{(r)}(s)| ≤ C_rB_0 dist(s,∂I_2)^{-r} by induction. The dyadic pieces have length > t_0/4, and what is left has length ≤ t_0. Vertical components (factors in s only) go into I_exc. Count: C𝒟² intervals × 𝒟 branches × C𝒟² pieces × a logarithm. The case ξ ≡ ±B_0 is kept. Correct.

**Lemma 15.** In the multilinear expansion, k rows with different monomials and n_0−k remainders give at least e_g(k) + (n_0−k)n_0 ≥ e_g(n_0). Correct for g = 1, 2; I also confirmed the exponents numerically.

**8.2.** Degree of P: ≤ 2D²·CD⁴ log λ ≤ C(log N)^{37} < (log N)^{40}, with D = D(N). (8.3) uses Lemma 7 in both directions with s = ¼ and s = ½. In (8.4), 5D(D)+2+log_λ8 < ½D^σ, since D(D) is polylogarithmic in D. The intermediate value argument produces X_j'' and shows P ≢ 0. (8.7) holds since P_0 divides one of the P_i. Correct.

**Lemma 16.** The set {s ∈ I' : |B(s,ξ(s))| ≤ δ_1} has at most max(1, 2(𝒟+d)²) components. More than 𝒟³ points give two in one component, so its length is ≥ 2t_0. The datum: |ℰ| = ℓ_1 = N^{-2A−2}λ^{-q^{1/3}} ≥ λ^{-q}, because (2A+2)log N ≤ q/2 and λ ≥ e; |ξ(y)−x_0| ≤ Cℓ_1/t_0 ≤ CN^{-A−2}λ^{-q^{1/3}}. The case B(s,ξ(s)) ≡ 0 is covered: P(q) also excludes exactly algebraic pieces. Correct.

**8.3.** Σw(α) = 4·C(d_1+3,4), e_2(n_1) ≥ 0.06d_1^{9/2} and κe_2(n_1) ≥ 0.36d_1⁴ ≥ Σw + 1 hold for d_1 ≥ 100 as claimed; I checked them in exact arithmetic for 100 ≤ d_1 < 3000 and for the actual values 36·320² and 36·640². The point (j,s_j) is treated as a point of a rectangle, so the jumps of j ↦ s_j do no harm. The scaling u = u_0+Nτ_1, s = s_0+|I'|τ_2 makes the bounds independent of |I'|, even if |I'| ~ N^{-A}. The determinant is an integer of modulus < 1. Correct.

**8.4.** The shift to u_j with |F_j(u_j)| = 2η makes the relation exact. If |F_j| < 2η on [j,j+δ_2], the coefficients of F_j are ≤ N^Cλ^{2d_1q³−½D^σ}, too small, as D^σ ≥ q^{4.9}. G_± ≢ 0 by Gauss' lemma and the lower bound for a_{i_0}. deg P^{(2)} ≤ 6d_1𝒟 ≤ 𝒟³. Correct.

**8.5.** n_2 ≥ C(d_1+2,2), and κ(n_2−1)/2 ≥ 9d_1 against Σw ≤ 2d_1n_2. Coprimality passes from Q to R by the linear system argument. deg_uΠ* ≥ 1, because otherwise a_0(s_j,X_j) = 0, against the definition of 𝔑_4. B_2 ≢ 0, deg B_2 ≤ 4d_1² = d, and B_2(s_j,X_j) = 0 holds exactly, not only approximately. Final count: N^{3κ}𝒟^{31} ≤ N^{4κ} = N^{ε'/2}. Correct.

The quantifiers of the final contradiction are right: P(q) is used for one q = q(N), with b(q) = D(N), for all polynomials of degree ≤ d and at the same energy; LDT is used only at the scale D(N).

## 5. Section 9

**Proposition F.** N_0 (thresholds of A, B, E) → q_\* (threshold of C, q_D, D_1(b(q_\*)) ≥ N_0, Φ(q_\*) ≥ q_D) → λ_0. None of the thresholds in N or q depends on λ. For N > λ^{a'}: N > D(N) = b(q(N)) ≥ b(q_\*) ≥ N_0 and D_1(N) < N, so the induction hypothesis covers all scales used. Φ has integer values and Φ(q) < q for q ≥ q_\*, so the inner chain ends in [q_D, q_\*), where Proposition D holds. Induction on N with a true start at N_0 ≤ N ≤ λ^{a'}. The thresholds can be met at the same time; for A = 1, ε' = 1/40, (6.1) holds from about log q = 225 and the last step of 8.5 from about log N = 6·10⁶.

**From N^{ε'} bad blocks to LDT(N)** (Proposition B): H = 6N^{ε'}DD_1 ≤ N^{2ε'}/40 and (½N^β−2H)/(4H) ≥ N^{β−2ε'} = N^{σ+ε'}, for every real y and every |e| ≤ e_0. Correct.

**Theorem 2.** (9.1) is right: at most ρ_N^{-1} intervals, trace of a disc ≤ 2 × radius, σ − (1−ε) = ε − 7ε' ≥ 0.3ε.

**9.2.** The Weyl difference bound gives equidistribution for every z. Moments converge with error O(1/L), so the limit measure exists for every z and does not depend on z. No atoms by (9.2), so the limit in 0.1 exists for every E.

**Lemma 17.** The energy E can be chosen with |E| ≤ λe_0 (this needs λ ≥ 2). |E_ψ−E| ≤ λ^{-4N} against ‖G‖ ≤ λ^{N^β}. |m−q| ≥ N/2−1 ≥ N/10. Each site is q' for at most two m. Boundary blocks cost ≤ 2N and vanish after division by L. The bad set is closed, so its frequency is at most its measure in the limit. Correct.

**Theorem 1.** Maximality of N gives N+1 > log(1/(2h))/(4 log λ), hence N^σ log λ ≥ c_λ(log 1/h)^σ, and σ > 1−ε. For h ≥ λ^{-4N_0}/2 the constant C (which may depend on λ) does the rest. Energies outside the spectrum are trivial. Correct.

## 6. Section 10

From f + g = cfg one gets g = f/(cf−1), where cf−1 has no zero. So (10.1) holds with M(v_\*) = v_\* and M'(v_\*) = −1. For given s, M_s is unique and x_\* lies in finitely many level sets. If 𝒮_v were infinite, 𝒢 would be an infinite closed subgroup, so 𝒢 = T, and v' = p(v) with deg p ≤ 2; at a critical point of v uniqueness makes v constant. All steps are right, including closedness of 𝒢 (three point values) and analyticity of A_τ. For the cosine: s ∈ {0,½}; s = 0 gives M = id; s = ½ gives M(u) = −u, x_\* = ±¼, ω = 0. The example in 0.1 is right: cos 2πx_\* = −5/8 gives 4z²+5z+4 = 0 for z = e^{2πix_\*}, so z is not an algebraic integer.

## 7. Answers to the five questions

(a) Section 7 is correct for interior sites, end sites, critical energies and complex roots, uniformly in the energy. (b) Section 8 is correct, including vertical components, degenerate curves and the quantifiers. (c) Both steps in Section 9 are correct for every y and every energy; the IDS exists for every z and E. (d) F_v is finite for every nonconstant real analytic v, and F_cos = {0}. (e) I found no earlier result with an exponent above 1/4 (1/3) for this model, so the result appears to be new. The credit needs the corrections F1 to F5. Sentences stronger than what is proved: the one on Liu in 11.2, the exponent 1−δ− in 0.3, "for most v" in Section 10, and the last conclusion on `visits.py`.

General points. No constant is used before it is chosen. No constant depends on the scale, the energy, z or the datum where it must not; the only constants that depend on a scale are those of Section 7 (on q_max), and the note says so. The induction is on N with a true start (Proposition A), and the inner chain q → Φ(q) ends in the range of Proposition D. All estimates are uniform in y and in |e| ≤ e_0.

Attempts to break the lemmas: cosine; a trigonometric polynomial with several critical points; cos 4πx (period ½; F_v = {0,½}, both rational); sin³2πx at a triple root; critical values of v; energies just above max v (complex roots); end sites; near double resonances. Nothing broke. Near a double resonance R_χ is large, and the set 𝒳 of 7.4 removes exactly these y.

## 8. Numerical checks (not proof; scripts in `checks/audit-2`)

* (7.4)–(7.6) at 60 digits, λ up to 10⁵: error O(λ^{-2}) at simple roots, real or complex, for interior and end sites; O(λ^{-2/m}) at roots of multiplicity m = 2, 3. The note claims only O(λ^{-1/(2M)}).
* Lemma 13 for the cosine, d_3 = 1, 2: the smallest singular values stay positive for the golden mean and are 0 to working precision for ω = 0, ζ = ¼.
* Exponents and dimensions in 7.6, 8.3, 8.5: exact arithmetic, no failure. Recursion for U_r: symbolic. Lemma 15: measured exponents agree with e_g(n_0).
* Elimination in 8.5 in exact rational arithmetic for an orbit: B_2 ≠ 0 vanishes at all chosen orbit points, and the degrees respect the bounds.
* Lemma 14: derivative bounds on random polynomials of degree 2 to 5 (60 samples): largest observed constants 0.8 and 0.7, against 4 and 32 from the proof.
* Proposition G and 11.4: the minimal oscillation of arctan of (0.1) is 0.464 (ω = ½) to 0.785 (ω = 0.01), and 0 for ω = 0, x_* = ¼. The statement in F6 was tested on a polynomial of degree 3. For v = w/(1+aw) with w odd about a point and w(x_*) = 0, (0.1) is constant with the value 2a ≠ 0, so Möbius maps with c ≠ 0 in (10.1) do occur.

## 9. Literature read

Liu, arXiv:2007.00578v1, and the published version (NSF public access copy): main theorems, Section 3 and the proofs in question. Tao, arXiv:1712.07900v2 and EJDE 2019 no. 81: introductions and theorems. Wang, Peng and Piao, arXiv:2606.23316, v1 and v2: main theorems. Jian, Shi and Yan, arXiv:2612.36474v1: main theorems; monotone potentials with a jump, no overlap. Cao, Shi and Zhang, arXiv:2603.07180v2: introduction; rotations on Z^d, no skew shift. Liu, Powell and Wang, arXiv:2411.00176: introduction and Theorems 3.1, 4.1. Bloom and Lichtman, arXiv:2312.12890v3: introduction. Bourgain, Goldstein and Schlag, Acta Math. 188 (2002): Sections 1 and 3. Han, Lemm and Schlag, arXiv:1803.02034 and 1807.00233: abstracts only; they concern positivity of the Lyapunov exponent at small coupling, no overlap.
Searches (arXiv, zbMATH Open, web) on 30 December 2026 gave no competing result.

## 10. Limits of this audit

* I could not read Bourgain–Goldstein–Schlag, Comm. Math. Phys. 220 (2001), or Schlag, Comm. Math. Phys. 223 (2001): OpenAlex lists both as closed, and I found no open copy. I know their content only through Liu's paper. The papers of Pila, Pila–Wilkie, Marmon and Bourgain (2000) I know only from bibliographic data and from [5] and [1].
* Propositions A, B, C: see Section 1.
* I did not read the three helper reports. Of the author's files I opened only the logs and one script in `num/`, after forming my opinion.
