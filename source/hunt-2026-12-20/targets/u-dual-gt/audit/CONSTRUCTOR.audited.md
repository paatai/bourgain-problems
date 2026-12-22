# P032: operators from U into cotype 2 spaces whose Pietsch measure is spread over the circle

STATUS: **PARTIAL CLAIM.** The question "does U* have the Grothendieck property?" is NOT answered. Proved here: the bound that a
positive answer needs holds for all operators whose Pietsch measure has an L^p density on the circle, p > 1 (Theorem 1), in
particular for all rotation-invariant operators and all Fourier multipliers (Corollaries 2, 3), and in the mean over rotations for
every operator (Corollary 4). Worker-generated (AI), unrefereed, written 22 December 2026. Not audited yet.

What is quoted and what is proved:
- Quoted: the Carleson-Hunt theorem and M. Riesz's theorem (input (CH)), Maurey's theorem that q-summing operators into cotype 2
  spaces are 2-summing (input (M)), the Pietsch domination theorem, Kolmogorov's theorem for the Riesz projection. For Lemma 0 only:
  Grothendieck's theorem and the principle of local reflexivity.
- Lemma B is Proposition 4 of Kislyakov-Xu (Algebra i Analiz 8:4 (1996), p. 94) in a slightly different form. Their proof is a
  sketch that leaves details to the reader, so a complete proof is given here (Lemma A and Lemma B). No novelty is claimed for it.
- I did not find Theorem A, Theorem 1 or the corollaries for the space U in the sources I read (Section 7). I made no
  systematic search for them.

Contents: §0 The question and its exact form. §1 Notation and inputs. §2 Statements. §3 Lemma A. §4 Lemma B. §5 Proofs of the
theorems. §6 What this does and does not settle. §7 Literature. §8 Where to attack.


## 0. The question and its exact form

U is the space of all f in the disc algebra whose Taylor series converges uniformly on the circle T, with the norm
‖f‖_U = sup_{n≥0} ‖S_n f‖_∞, S_n f = Σ_{k≤n} f^(k) z^k. Bourgain (ICM 1983, p. 948): "It is not known whether or not U* has the
Grothendieck property." By his definition (p. 945) a Banach space X has the Grothendieck property (GP) if B(X, ℓ²) = Π_1(X, ℓ²).
So the question is whether U* is a GT space in Pisier's terminology.

**Lemma 0.** For a Banach space X the following are equivalent: (i) X* has (GP); (ii) every bounded operator X → L^1 is 2-summing.

So the question is: *is every bounded operator from U to L^1 2-summing?* The space L^1 has cotype 2. The theorems below treat
operators from U into an arbitrary space Y of cotype 2. By the closed graph theorem (ii) gives a constant C with π_2(T) ≤ C‖T‖ for
all T: X → L^1, where the measure space is arbitrary; similarly for (i).

*Proof of Lemma 0.* (i) ⇒ (ii). Let π_1(v) ≤ C‖v‖ for all v: X* → ℓ²_m and all m. Let T: X → ℓ^1_n. Since π_2(T) is the supremum of
π_2(Tu) over all m and all u: ℓ²_m → X with ‖u‖ ≤ 1, fix such a u and put R = u*T*: ℓ^∞_n → ℓ²_m. Then π_1(R) ≤ π_1(u*)‖T‖ ≤ C‖T‖.
By Pietsch there is a probability measure μ on {1,...,n} with ‖Rx‖ ≤ C‖T‖ ∫|x|dμ. So R = Bj, where j: ℓ^∞_n → L^1(μ) is the
canonical map and ‖B‖ ≤ C‖T‖. Taking adjoints, Tu = j*B* with j*: L^∞(μ) → ℓ^1_n, j*g = gμ. For g_1, ..., g_M ∈ L^∞(μ)

    Σ_k ‖g_kμ‖² = Σ_k ( ∫|g_k|dμ )² ≤ ∫ Σ_k|g_k|² dμ ≤ ‖Σ_k|g_k|²‖_∞,

so π_2(j*) ≤ 1 and π_2(Tu) ≤ C‖T‖. Hence π_2(T) ≤ C‖T‖ for all T: X → ℓ^1_n. For T: X → L^1(ν) and finitely many x_i apply this to E T,
where E is the conditional expectation onto a finite algebra of sets of finite measure (restricted to a set of finite measure), and
let the algebra increase.

(ii) ⇒ (i). Let π_2(T) ≤ C'‖T‖ for all T: X → L^1. First let v = u* with u: ℓ²_m → X. Let x_1*, ..., x_N* ∈ X* with Σ_i|x_i*(x)| ≤ 1
for ‖x‖ ≤ 1, and w: X → ℓ^1_N, wx = (x_i*(x))_i. So ‖w‖ ≤ 1. Choose unit vectors h_i ∈ ℓ²_m with x_i*(uh_i) = ‖u*x_i*‖ and let
B: ℓ^1_N → ℓ²_m, Be_i = h_i. Then Bwu: ℓ²_m → ℓ²_m has the trace Σ_i x_i*(uh_i) = Σ_i ‖u*x_i*‖. By Pietsch, wu = A'i, where
i: ℓ²_m → L²(μ') is the canonical map for a probability measure μ' on the unit ball of (ℓ²_m)*, with Hilbert-Schmidt norm at most 1, and
A': L²(μ') → ℓ^1_N has norm ‖A'‖ ≤ π_2(wu). The operator BA' between Hilbert spaces has the Hilbert-Schmidt norm π_2(BA') ≤
π_2(B)π_2(wu). So the trace is at most π_2(B)π_2(wu) ≤ K_G C'‖u‖, because π_2(B) ≤ π_1(B) ≤ K_G by Grothendieck's theorem. This is
π_1(u*) ≤ K_G C'‖u‖ (the weak 1-norm of (x_i*) in X* can be computed on the unit ball of X). A general v: X* → ℓ²_m coincides on given
x_1*, ..., x_N* with some u*, ‖u‖ ≤ (1+ε)‖v‖, by local reflexivity. A general v: X* → ℓ² is the pointwise limit of its first m
coordinates. ∎


## 1. Notation and inputs

m is the normalized Lebesgue measure on T; |E| = m(E); L^p = L^p(T, m). f^(k) are the Fourier coefficients. H^p (1 ≤ p ≤ ∞) is the
space of all f ∈ L^p with f^(k) = 0 for k < 0. P_+ is the Riesz projection. For n ≥ 0

    R_n f = Σ_{k≥n} f^(k) z^k   (the tail),       f^# = sup_{n≥0} |R_n f|.

R_n is bounded on L^p for 1 < p < ∞. For analytic f: f = R_0 f, S_n f = R_0 f − R_{n+1} f, so sup_n |S_n f| ≤ 2f^#. For f ∈ L^1 and
0 < s < 1, P_+f ∈ L^s with ‖P_+f‖_s ≤ c_s‖f‖_1 (Kolmogorov), and R_n f = z^n P_+(z^{−n}f) is understood in this sense.

K = N* × T with N* = {0, 1, 2, ...} ∪ {∞} (one-point compactification), S_∞ f = f. For f ∈ U the function (Jf)(n,ζ) = S_nf(ζ) is
continuous on K, and J: U → C(K) is an isometric embedding. So by Pietsch, for every 2-summing T: U → Y there is a probability measure
μ on K with

    (1.1)   ‖Tx‖² ≤ π_2(T)² ∫_K |Jx|² dμ       for all x ∈ U.

σ_N is the N-th Fejér mean. It commutes with S_n and with rotations, it is a contraction on every L^p and on U, and σ_N x → x in U for
every x ∈ U: the set {S_nx : n ∈ N*} is compact in C(T), and σ_N → id uniformly on compact subsets of C(T). So polynomials are
dense in U.

ℓ^1_{N+1} and ℓ^∞_{N+1} have coordinates n = 0, ..., N. L^p(ℓ^1_{N+1}) is the space of h = (h_n)_{0≤n≤N} with the L^p-norm of Σ_n|h_n|,
similarly L^p(ℓ^∞_{N+1}).

Inputs.

(CH) For 1 < p < ∞ there is c_p with ‖f^#‖_p ≤ c_p‖f‖_p for all f ∈ L^p. (Carleson-Hunt for P_+f, since R_nf = P_+f − S_{n−1}P_+f, and
M. Riesz for P_+.)

(M) If Y has cotype 2 and 2 < q < ∞, then π_2(S) ≤ c(q,Y) π_q(S) for every q-summing operator S from a Banach space into Y (Maurey).


## 2. Statements

**Theorem A.** Let 1 < r < q < ∞. Let Y be a Banach space, T: U → Y a bounded operator, and suppose that ‖Tx‖ ≤ D‖x‖_{L^r} for all
analytic polynomials x. Then T is q-summing and

    π_q(T) ≤ C(r,q) ‖T‖^{1−r/q} D^{r/q}.

If Y has cotype 2 and q > 2, then also π_2(T) ≤ C(r,q,Y) ‖T‖^{1−r/q} D^{r/q}.

**Theorem 1.** Let Y be a Banach space of cotype 2, let T: U → Y be 2-summing and let μ be a probability measure on N* × T with (1.1).
Suppose that the image of μ under (n,ζ) ↦ ζ has a density w ∈ L^p(T), 1 < p ≤ ∞. Then for every ε > 0

    π_2(T) ≤ C(p,ε,Y) ‖w‖_p^ε ‖T‖.

**Corollary 2 (rotation-invariant operators).** Let Y have cotype 2, and let T: U → Y be a bounded operator with ‖T(f_η)‖ = ‖Tf‖ for all
f ∈ U and η ∈ T, where f_η(z) = f(ηz). Then ‖Tf‖ ≤ C(Y) ‖T‖ ‖f‖_{L²} for all f ∈ U. In particular T is 2-summing with π_2(T) ≤
C(Y)‖T‖.

**Corollary 3 (Fourier multipliers).** Let 1 ≤ p ≤ 2 and let (λ_k)_{k≥0} be a sequence of complex numbers. If for every f ∈ U the series
Σ λ_k f^(k) z^k is the Fourier series of a function in L^p, then the same is true for every f ∈ H². So U, the disc algebra and H²
have the same Fourier multipliers into L^p, 1 ≤ p ≤ 2.

**Corollary 4 (averages over rotations, every operator).** Let Y have cotype 2 and let T: U → Y be bounded. Then for every f ∈ U

    ( ∫_T ‖T(f_η)‖² dm(η) )^{1/2} ≤ C(Y) ‖T‖ ‖f‖_{L²}.

Remarks. (a) In Theorem 1 the only point is that C does not depend on T: π_2(T) < ∞ is assumed. The exponent ε cannot be the issue:
for the full question one needs a bound without any condition on w.
(b) Corollaries 2 to 4 have no a priori hypothesis that T is 2-summing.
(c) Corollary 2 is false without cotype 2: for q > 2 the inclusion U → L^q is bounded and rotation-invariant, but it is not
bounded for the L²-norm.
(d) For the disc algebra A in place of U, and with no condition on μ, the bound π_2(T) ≤ C(Y)‖T‖ is Bourgain's theorem (Kislyakov
1991, Theorem 1.4.5). It implies Corollary 3 for A, but not for the smaller space U.


## 3. Lemma A: annihilators

For h ∈ L^1(ℓ^1_{N+1}) put Vh = Σ_{n=0}^N R_nh_n. This is a function in L^{1/2}, the boundary function of the analytic function with
the coefficients Σ_{n≤min(k,N)} (h_n)^(k), k ≥ 0. "Vh = 0" means that all these numbers are 0.

**Lemma A.** For 1 < p < ∞ there is a constant C = C(p), independent of N, such that the following holds. Let h ∈ L^1(ℓ^1_{N+1}), Vh = 0
and h = u + v with u ∈ L^1(ℓ^1_{N+1}), v ∈ L^p(ℓ^1_{N+1}). Then h = u' + v' with Vu' = Vv' = 0 and

    ‖u'‖_{L^1(ℓ^1)} ≤ C‖u‖_{L^1(ℓ^1)},       ‖v'‖_{L^p(ℓ^1)} ≤ C‖v‖_{L^p(ℓ^1)}.

*Proof.* Let A = ‖u‖_{L^1(ℓ^1)} and B = ‖v‖_{L^p(ℓ^1)}. If A = 0, take u' = 0, v' = h. If B ≤ A, take u' = h, v' = 0; then ‖u'‖ ≤ A + B
≤ 2A. So let B > A > 0 and

    λ = A(B/A)^{p'} ≥ A,       so that   (A/λ)^{1/p'} = A/B.

C denotes constants that depend only on p.

*Step 1 (projection).* V is bounded from L^p(ℓ^1_{N+1}) to H^p with norm at most c_{p'}: for φ ∈ L^{p'}

    |∫ Vk φ̄ dm| = |Σ_n ∫ k_n \overline{R_nφ} dm| ≤ ∫ Σ_n|k_n| φ^# dm ≤ c_{p'} ‖k‖_{L^p(ℓ^1)} ‖φ‖_{p'}.

Let e_0⊗φ be the vector function with 0-th coordinate φ and all other coordinates 0. Put Πk = k − e_0⊗Vk for k ∈ L^p(ℓ^1_{N+1}). So
‖Πk‖_{L^p(ℓ^1)} ≤ (1 + c_{p'})‖k‖_{L^p(ℓ^1)}, and VΠk = Vk − R_0Vk = 0 because Vk is analytic.

*Step 2 (Calderón-Zygmund decomposition after a modulation).* Let g_n = z^{−n}u_n and F = Σ_n|g_n| = Σ_n|u_n|, so ‖F‖_1 = A ≤ λ. Let
I_1, I_2, ... be the maximal dyadic arcs on which the mean of F is larger than λ. Since the mean over T is at most λ, the mean
over each I_j is at most 2λ. Moreover Σ|I_j| ≤ A/λ, and F ≤ λ a.e. outside Ω = ∪I_j. Let ⟨g⟩_j ∈ ℓ^1_{N+1} be the vector of the means of
the g_n over I_j, and

    g' = g 1_{T∖Ω} + Σ_j ⟨g⟩_j 1_{I_j},       b_j = (g − ⟨g⟩_j)1_{I_j},       u^g_n = z^n g'_n,       u^b_n = z^n Σ_j b_{j,n}.

So u = u^g + u^b. Pointwise Σ_n|u^g_n| ≤ 2λ, and ‖u^g‖_{L^1(ℓ^1)} ≤ A. Hence

    (3.1)   ‖u^g‖_{L^p(ℓ^1)} ≤ (2λ)^{1/p'}A^{1/p} = 2^{1/p'}B.

Each b_{j,n} is supported in I_j and has integral 0, and Σ_j‖b_j‖_{L^1(ℓ^1)} ≤ 2A, so ‖u^b‖_{L^1(ℓ^1)} ≤ 2A.

*Step 3 (definition of u', v').* Put v' = Π(u^g + v) and u' = h − v'. By Step 1 and (3.1) Vv' = 0 and ‖v'‖_{L^p(ℓ^1)} ≤ CB. So Vu' = 0.
From V(u^g + v + u^b) = Vh = 0 we get V(u^g+v) = −Vu^b and

    (3.2)   u' = u^b + e_0⊗V(u^g + v) = u^b − e_0⊗Vu^b.

It remains to show ‖Vu^b‖_1 ≤ CA. (Vu^b = −V(u^g+v) ∈ L^p, so Vu^b is integrable.)

*Step 4 (outside the tripled arcs).* Let c_j be the centre of I_j, let 3I_j be the arc with the same centre and the triple length
(3I_j = T if |I_j| ≥ 1/3), and Ω* = ∪3I_j. We have R_n(z^nb) = z^nP_+b for b ∈ L^1, so

    Vu^b = Σ_n z^n P_+( Σ_j b_{j,n} ).

For ζ ∉ 3I_j, since b_{j,n} has integral 0,

    P_+b_{j,n}(ζ) = ∫ b_{j,n}(ω) [ (1 − ω̄ζ)^{−1} − (1 − c̄_jζ)^{−1} ] dm(ω),      |P_+b_{j,n}(ζ)| ≤ C |I_j| |ζ − c_j|^{−2} ‖b_{j,n}‖_1.

There are only finitely many n, and for each n the sum over j converges in L^1. So the partial sums over j of P_+(Σ_jb_{j,n}) converge in
L^{1/2}, hence a.e. along a subsequence, and |Vu^b| ≤ Σ_jΣ_n|P_+b_{j,n}| a.e. on T∖Ω*. As ∫_{T∖3I_j}|I_j||ζ−c_j|^{−2}dm(ζ) ≤ C, we get

    ∫_{T∖Ω*} |Vu^b| dm ≤ C Σ_jΣ_n ‖b_{j,n}‖_1 ≤ CA.

*Step 5 (on the tripled arcs).* The 0-th coordinate of (3.2) is u^b_0 − Vu^b = u'_0 = h_0 − v'_0 = u_0 + v_0 − v'_0. So

    Vu^b = u^b_0 − u_0 − v_0 + v'_0.

As |Ω*| ≤ 3A/λ, Hölder's inequality gives

    ∫_{Ω*} |Vu^b| dm ≤ 2A + A + (3A/λ)^{1/p'} ( ‖v_0‖_p + ‖v'_0‖_p ) ≤ 3A + C(A/B)B ≤ CA. ∎

The modulation in Step 2 is Vinogradov's device: R_n becomes the same operator P_+ for all n, so that the kernel estimate in Step 4 is
uniform in n. The shape of the argument (annihilator, Calderón-Zygmund decomposition, correction in one coordinate) is that of
Kislyakov-Xu.


## 4. Lemma B: truncation of all tails at once

**Lemma B (Kislyakov-Xu 1996, Proposition 4).** For 1 < r < ∞ there is C_1 = C_1(r) such that for every x ∈ H^r and t > 0 there are
y, z ∈ H^r with x = y + z and

    |R_ny| ≤ C_1t a.e. for all n ≥ 0,       ‖ sup_{n≥0}|R_nz| ‖_r ≤ C_1 ‖ x^# 1_{x^#>t} ‖_r.

*Proof.* Let b = ‖x^#1_{x^#>t}‖_r. By (CH) b < ∞. If b = 0, take y = x. Let b > 0, let C be the constant of Lemma A for the exponent
p = r', and C_1 = 1 + C.

*Step 1: finitely many tails.* Fix N and write J^Nx = (R_nx)_{0≤n≤N}. Let X_∞ = L^∞(ℓ^∞_{N+1}) and X_r = L^r(ℓ^∞_{N+1}). These are the dual
spaces of L^1(ℓ^1_{N+1}) and L^{r'}(ℓ^1_{N+1}) for the pairing ⟨F,φ⟩ = Σ_n∫F_nφ̄_n dm. Let

    Y_∞ = { J^Ny : y ∈ H^∞, R_ny ∈ L^∞ for n ≤ N } = { F ∈ X_∞ : F_n^(k) = 0 for k < n, F_n^(k) = F_0^(k) for k ≥ n }.

*Claim.* There is Y ∈ Y_∞ with ‖Y‖_{X_∞} ≤ (1+C)t and ‖J^Nx − Y‖_{X_r} ≤ (1+C)b.

Suppose not. In X_∞ × X_r, the dual of L^1(ℓ^1_{N+1}) × L^{r'}(ℓ^1_{N+1}), the affine set M = {(Y, G) : Y ∈ Y_∞, Y + G = J^Nx} is weak*-closed
(its conditions can be tested on bounded functions), and the set of all (F,G) with ‖F‖ ≤ (1+C)t, ‖G‖ ≤ (1+C)b is convex and
weak*-compact. They are disjoint. So by the Hahn-Banach theorem there are φ ∈ L^1(ℓ^1_{N+1}) and ψ ∈ L^{r'}(ℓ^1_{N+1}) with

    (4.1)   (1+C)( t‖φ‖ + b‖ψ‖ ) < Re( ⟨Y,φ⟩ + ⟨J^Nx − Y, ψ⟩ )       for all Y ∈ Y_∞

(norms in L^1(ℓ^1) and L^{r'}(ℓ^1)). Since Y_∞ is a linear space, ⟨Y, φ−ψ⟩ = 0 for all Y ∈ Y_∞. Put h = ψ − φ ∈ L^1(ℓ^1_{N+1}). With Y =
J^Nz^k, k ≥ 0, we get Σ_{n≤min(k,N)}(h_n)^(k) = 0 for all k ≥ 0, i.e. Vh = 0. Lemma A with u = −φ, v = ψ gives h = u' + v' with Vv' = 0 and
‖u'‖ ≤ C‖φ‖, ‖v'‖ ≤ C‖ψ‖. For polynomials x ∈ H^r the number ⟨J^Nx, v'⟩ is the sum of x^(k) times the complex conjugate of the k-th
coefficient of Vv', so it is 0; since J^N: H^r → X_r is bounded and v' ∈ L^{r'}(ℓ^1_{N+1}), ⟨J^Nx, v'⟩ = 0 for all x ∈ H^r. Now split

    J^Nx = f + g,       f = 1_{x^#≤t}J^Nx,   ‖f‖_{X_∞} ≤ t,       g = 1_{x^#>t}J^Nx,   ‖g‖_{X_r} ≤ b.

Since ψ − v' = φ + u',

    ⟨J^Nx, ψ⟩ = ⟨J^Nx, ψ − v'⟩ = ⟨f, φ + u'⟩ + ⟨g, ψ − v'⟩,

and the absolute value of the right side is at most (1+C)(t‖φ‖ + b‖ψ‖). This contradicts (4.1) for Y = 0 and proves the claim.

*Step 2: N → ∞.* For every N let y_N ∈ H^∞ with |R_ny_N| ≤ C_1t for n ≤ N and ‖max_{n≤N}|R_n(x−y_N)|‖_r ≤ C_1b. Since |y_N| = |R_0y_N| ≤ C_1t, a
subsequence converges weak* in L^∞ to some y ∈ H^∞. Along it, for every fixed n, R_ny_N → R_ny weakly in L^r, so |R_ny| ≤ C_1t. For fixed M,
J^M(x−y_N) → J^M(x−y) weakly in L^r(ℓ^∞_{M+1}), so ‖max_{n≤M}|R_n(x−y)|‖_r ≤ C_1b. Let M → ∞ and put z = x − y. ∎


## 5. Proofs of the theorems

**Proof of Theorem A.** Let T ≠ 0 and D > 0. Put T_Nx = Tσ_Nx for x ∈ H^1.

(a) If y ∈ H^∞ and |R_ny| ≤ κ a.e. for all n ≥ 0, then |S_ny| ≤ 2κ and ‖σ_Ny‖_U = sup_n‖σ_NS_ny‖_∞ ≤ 2κ. So ‖T_Ny‖ ≤ 2κ‖T‖.
(b) If z ∈ H^r, then ‖T_Nz‖ ≤ D‖σ_Nz‖_r ≤ D‖z‖_r ≤ D‖z^#‖_r.

Let x_1, ..., x_M ∈ U be different from 0 and Σ_i|φ(x_i)|^q ≤ 1 for all φ in the unit ball of U*. The evaluations at the points ζ ∈ T
belong to this ball, so Σ_i|x_i(ζ)|^q ≤ 1. With a_i = ‖x_i^#‖_q^q > 0, (CH) gives Σ_ia_i ≤ c_q^q.

Let t_i = (D/‖T‖)^{r/q} a_i^{1/q} and apply Lemma B to x_i with the height t_i: x_i = y_i + z_i. By Chebyshev's argument

    ‖x_i^#1_{x_i^#>t_i}‖_r^r ≤ t_i^{r−q} ∫(x_i^#)^q dm = t_i^{r−q}a_i.

So by (a) and (b)

    ‖T_Nx_i‖ ≤ 2C_1‖T‖t_i + C_1D t_i^{1−q/r}a_i^{1/r} = 3C_1 ‖T‖^{1−r/q} D^{r/q} a_i^{1/q}.

(Second term: D·(D/‖T‖)^{(r/q)(1−q/r)} = D·(D/‖T‖)^{r/q−1} = D^{r/q}‖T‖^{1−r/q}, and the exponent of a_i is (1/q)(1−q/r) + 1/r = 1/q.)
Hence Σ_i‖T_Nx_i‖^q ≤ (3C_1c_q‖T‖^{1−r/q}D^{r/q})^q. For N → ∞ we have T_Nx_i → Tx_i, because σ_Nx_i → x_i in U. This is the first statement.
The second one follows from (M). ∎

**Proof of Theorem 1.** Let r = 2p' ∈ [2,∞). For x ∈ U we have sup_{n∈N*}|S_nx| ≤ 2x^#. By (1.1), Hölder's inequality and (CH)

    ‖Tx‖² ≤ π_2(T)² ∫ 4(x^#)² w dm ≤ 4π_2(T)² ‖w‖_p ‖x^#‖_r² ≤ 4c_r² π_2(T)² ‖w‖_p ‖x‖_r².

So the hypothesis of Theorem A holds with D = 2c_rπ_2(T)‖w‖_p^{1/2}. For q > r we get

    π_2(T) ≤ C ‖T‖^{1−r/q} ( π_2(T)‖w‖_p^{1/2} )^{r/q},       C = C(p,q,Y).

Since π_2(T) < ∞, we can divide: π_2(T) ≤ C' ‖w‖_p^{r/(2(q−r))} ‖T‖. As ‖w‖_p ≥ ‖w‖_1 = 1, it suffices to choose q so large that
r/(2(q−r)) ≤ ε. ∎

**Proof of Corollary 2.** T_N = Tσ_N: U → Y has finite rank, so it is 2-summing; ‖T_N‖ ≤ ‖T‖, and ‖T_N(f_η)‖ = ‖T_Nf‖ since σ_N commutes with
rotations. Let μ be a measure as in (1.1) for T_N and let ν be its image on N*. We have S_n(f_η)(ζ) = S_nf(ηζ). So for all η

    ‖T_Nf‖² = ‖T_N(f_η)‖² ≤ π_2(T_N)² ∫ |S_nf(ηζ)|² dμ(n,ζ).

Averaging over η ∈ T we see that (1.1) holds for T_N with ν×m in place of μ. The image of ν×m on T has the density w = 1. By Theorem 1 (p = ∞,
ε = 1) π_2(T_N) ≤ C(Y)‖T_N‖ ≤ C(Y)‖T‖. Therefore

    ‖T_Nf‖² ≤ π_2(T_N)² ∫ ‖S_nf‖²_{L²} dν(n) ≤ C(Y)²‖T‖²‖f‖²_{L²}.

Let N → ∞. The last statement follows since the inclusion U → L² has the 2-summing norm at most 1. ∎

**Proof of Corollary 3.** The operator T: U → L^p, (Tf)^(k) = λ_kf^(k), is defined on U by hypothesis. Its graph is closed, since convergence in U and in
L^p implies convergence of the Fourier coefficients. So T is bounded. It commutes with rotations, and L^p has cotype 2 for 1 ≤ p ≤ 2. By
Corollary 2, ‖Tf‖_p ≤ C‖f‖_2 for f ∈ U. By density T extends to a bounded operator H² → L^p, and it is given by the same multiplier.
Finally U ⊂ A ⊂ H². ∎

**Proof of Corollary 4.** For f ∈ U the map η ↦ f_η from T to U is continuous (this is clear for polynomials, they are dense, and rotations are
isometries of U). So (T~f)(η) = T(f_η) defines an operator T~: U → L²(T;Y) with ‖T~‖ ≤ ‖T‖. We have (T~(f_ξ))(η) = (T~f)(ξη), so ‖T~(f_ξ)‖ =
‖T~f‖. The space L²(T;Y) has cotype 2 (integrate the cotype inequality of Y over T). Apply Corollary 2 to T~. ∎


## 6. What this does and does not settle

Settled (if the proofs are correct):
- For operators T from U into a cotype 2 space the inequality π_2(T) ≤ C‖T‖ holds on the classes in Theorem 1 and Corollary 2. So a
  counterexample to the Grothendieck property of U* cannot be a rotation-invariant operator, a Fourier multiplier, or a sequence of
  operators T_i whose Pietsch measures have circle marginals bounded in L^p for some p > 1. In a counterexample the L^p-norms
  of the marginals must tend to infinity for every p > 1 (or the marginals are singular), and faster than any power of π_2(T_i)/‖T_i‖.
- U and the disc algebra have the same Fourier multipliers into L^p for 1 ≤ p ≤ 2, namely those of H².

Not settled:
- Bourgain's question. Nothing here decides whether U* has the Grothendieck property. The open case is that of Pietsch measures on N*×T whose
  marginal on the circle concentrates. The extreme case is a measure on N*×{1}, i.e. the weighted sums Σ_np_n|S_nx(1)|².
- For such measures I only know the trivial bound: if T is defined on polynomials of degree at most N with the norm of U and Y has
  cotype 2, then π_2(T) ≤ C(Y)(log(N+2))^{1/2}‖T‖.
- Nothing is claimed about the cotype of U*.
- Weighted versions of the argument do not help: if the marginal has a majorant W with ‖W‖_1 ≤ M that is an A_∞ weight with a fixed constant, then
  ‖W‖_{1+δ} ≤ C M by the reverse Hölder inequality, and Theorem 1 applies already.


## 7. Literature

Read at the relevant places:
- J. Bourgain, Proc. ICM Warszawa 1983, pp. 945-951: definition of (GP), Proposition 6 to Corollary 8, the open question on p. 948.
- S. V. Kislyakov, Q. Xu, Real interpolation and singular integrals, Algebra i Analiz 8:4 (1996), 75-109, pp. 76-77 and 88-95:
  Proposition 4 (p. 94) says that for 1 < p < ∞ the couple (J(H^p), J(U_A^∞)) is K-closed in (L^p(ℓ^∞;T), L^∞(ℓ^∞;T)), where Jf is the
  sequence of the tails of f. The proof is a sketch ("remaining details left to the reader"). No statement on operators or on U*.
- S. V. Kislyakov, Absolutely summing operators on the disc algebra, Algebra i Analiz 3:4 (1991), §1.1-1.4, §4.3: Pietsch's theorem, Maurey's
  theorem (Corollary 1.2.4), Bourgain's theorem on operators from the disc algebra (Theorem 1.4.5). The space U is not mentioned.
- S. V. Kislyakov, Algebra i Analiz 7:1 (1995), §1: spaces whose dual is a GT space. The space U is not mentioned.
- S. V. Kislyakov, Fourier coefficients of continuous functions and a class of multipliers, Ann. Inst. Fourier 38:2 (1988), 147-183:
  introduction and Part II (massive sets for U_A). These results concern moduli of Fourier coefficients, not operators.
- S. F. Saccone, Proc. AMS 127 (1999): reflexive subspaces of the dual of U_A have cotype 2. No statement on the Grothendieck property.

Not read: Vinogradov's paper of 1981 (Trudy Mat. Inst. Steklov 155), quoted by Kislyakov for the L^1-L^r inequality of the functionals on
U_A.


## 8. Where to attack

1. Lemma A, Step 5: the bound on Ω* uses that Vu^b can be expressed by h_0, v'_0 and u^b_0, because Vh = 0. The choice of λ enters only here
   and in (3.1).
2. Lemma A, Step 4: the constants must not depend on N. The sum over n is taken inside the estimate, in the ℓ^1-norm.
3. Lemma B, Step 1: the separation theorem is used in the weak* topology; the functionals are pairs (φ,ψ) of functions.
4. Theorem A: only the evaluations on {∞}×T are used to bound Σa_i. The other points of N*×T enter through ‖T‖ in (a).
5. Theorem 1: the division needs π_2(T) < ∞, which is a hypothesis. In Corollary 2 it holds because T_N has finite rank.
6. (M): the constant depends only on q and the cotype 2 constant of Y, but this is not needed anywhere, because Y is fixed in all statements
   (in Corollary 4 the space L²(T;Y) is determined by Y).
