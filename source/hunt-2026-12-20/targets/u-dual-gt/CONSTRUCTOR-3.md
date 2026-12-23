# P032: U contains uniformly complemented copies of ℓ^1_n; so U* does not have the Grothendieck property and has no finite cotype

**CLAIM: the answer to Bourgain's question is NO.** Worker-generated (AI), not refereed; audited by another AI worker (AUDIT-3.md); not checked by a human. Written 22 December 2026. This is the first version of the proof (smooth window, constant 2592); only this status line was changed after the audit, and the minor fixes to the text are listed in AUDIT-3.md, Section 8. The published version is papers/p032-uniformly-convergent-taylor-series-dual.pdf (periodic phase, constant 640).

U is the space of all f in the disc algebra whose Taylor series converges uniformly on the circle, with ‖f‖_U = sup_{n≥0}‖S_nf‖_∞, S_nf = Σ_{k≤n}f^(k)z^k.
Bourgain (ICM 1983, p. 948): "It is not known whether or not U* has the Grothendieck property", i.e. whether every bounded operator from U* to ℓ² is
1-summing (p. 945).

**Theorem 1.** There is an absolute constant C such that for every n ≥ 2 there are linear operators J: ℓ^1_n → U and Q: U → ℓ^1_n with QJ = I and
‖J‖‖Q‖ ≤ C. (The proof gives ‖J‖ ≤ 36, ‖Q‖ ≤ 72.)

**Corollary 2.** (a) U* contains subspaces that are C-isomorphic to ℓ^∞_n, for all n. So U* does not have cotype q for any q < ∞.
(b) U* does not have the Grothendieck property: some bounded operator from U* to ℓ² is not 1-summing.
(c) Some bounded operator from U to L^1 is not 2-summing.


## 1. The idea

Let D_L be the Dirichlet kernel, X = ‖D_L‖_1 (about log L), H = D_L/X. There are two bounds for the functional f ↦ ∫f·H·g on U:

    (F1)  |∫ f·H·g| ≤ (2/X) ‖g‖_A ‖f‖_U,      ‖g‖_A = Σ_k|g^(k)|,     because ∫ f·D_L·e(−r·) is a difference of two partial sums of f at the point 1;
    (F2)  |∫ f·H·g| ≤ ‖f‖_∞ ∫|H||g|,          which is about ‖f‖_∞‖g‖_1 if g is a function of ζ^M with M large.

Take functions Φ_1, ..., Φ_n with |Φ_j| ≤ 1 and the Riesz products P_θ = Π_j(1 + θ_jReΦ_j) ≥ 0, θ ∈ {±1}^n, ∫P_θ = 1. By (F2) the functionals ∫f·H·P_θ are
bounded uniformly in θ. In the expansion of P_θ the terms of degree ≥ 2 are products of at least two of the functions Φ_j, conj Φ_j. *If these products have
A-norms that are small compared with X*, then by (F1) they can be dropped, and Σ_jθ_j∫f·H·ReΦ_j is bounded for all signs θ. This means
Σ_j|∫f·H·ReΦ_j| ≤ C‖f‖_U. On the other hand the functions f_j = χΦ_j, χ ≈ sgn D_L, are biorthogonal to these functionals. They are bounded in U *if the Fourier
coefficients of Φ_j are at most 1/X* and the partial sums of Φ_j are bounded. Then ‖Φ_j‖_A ≥ cX. So we need functions Φ_j that are flat, while all products of two or
more of them are less flat. Products of quadratic exponentials ("chirps") with suitable integer parameters have this property, since the quadratic phases
can cancel.


## 2. Notation

e(t) = exp(2πit), T = R/Z with Lebesgue measure. For an integrable function g on T^d, ĝ(k) = ∫g(t)e(−k·t)dt, k ∈ Z^d; ‖g‖_A = Σ_k|ĝ(k)|. We use: ‖g_1g_2‖_A ≤
‖g_1‖_A‖g_2‖_A; ‖conj g‖_A = ‖g‖_A; ‖g‖_A = Π‖g_i‖_A for g(t) = Πg_i(t_i); if w ∈ Z^d and g is a trigonometric polynomial on T^d, then the function t ↦ g(w_1t,...,w_dt)
on T has an A-norm at most ‖g‖_A.

For a function g on T, P_{≤K}g = Σ_{k≤K}ĝ(k)e(kt), and P_{<K} = P_{≤K−1}. A function f ∈ U is written as a function of t, f(t) = Σ_{k≥0}f^(k)e(kt); so S_kf(1) is the value of
P_{≤k}f at t = 0, and S_kf = 0 for k < 0.

Van der Corput's lemma: if ψ is a real quadratic polynomial, ψ'' = λ ≠ 0, and g is absolutely continuous on [α,β], then
|∫_α^β g(t)e(ψ(t))dt| ≤ 8(2π|λ|)^{−1/2}( |g(β)| + ∫_α^β|g'| ).


## 3. Windowed chirps

Fix a function a ∈ C^∞(R) with values in [0,1] and support in (0,1), which is non-decreasing on (0,1/2] and non-increasing on [1/2,1). For s ∈ Z and N ∈ {1,2,...} let
h_s be the 1-periodic function with h_s(y) = a(y)e(sNy²/2) for y ∈ [0,1). It is of class C^∞ on T, because a vanishes near 0 and near 1.

**Lemma 3.** (i) |ĥ_s(k)| ≤ 7N^{−1/2} for all k ∈ Z and s ≠ 0.
(ii) For all m ≥ 1 and s ∈ Z let u_{m,s}(y) = a(y)^me(sNy²/2), y ∈ [0,1), extended periodically. Then ‖u_{m,s}‖_A ≤ C(a,m,s)N^{1/2}, and ‖u_{m,0}‖_A ≤ C(a,m). The constants do
not depend on N.
(iii) If N ≥ 4 + ‖a'‖_∞² and s ≠ 0, then ‖P_{≤K}h_s‖_∞ ≤ 15 for all K ∈ Z.

*Proof.* (i) Apply van der Corput's lemma on [0,1] with g = a and λ = sN; here g(1) = 0, ∫|a'| ≤ 2, and 16(2π)^{−1/2} < 7.

(ii) u_{m,0} is a C^∞ function on T that does not depend on N. For s ≠ 0 put Λ = |s|N ≥ 1 and u = u_{m,s}. Then ‖u‖_2 ≤ 1 and ‖u'‖_2 ≤ ‖(a^m)'‖_∞ + 2πΛ. By the
Cauchy-Schwarz inequality

    Σ_k|û(k)| ≤ ( Σ_k(1+|k|/Λ)^{−2} )^{1/2} ( ‖u‖_2 + ‖u'‖_2/(2πΛ) ) ≤ (1+2Λ)^{1/2} ( 2 + ‖(a^m)'‖_∞ ).

(iii) Let h = h_s, λ = sN, |λ| ≥ N. We have 1_{k≤K} = ½(1 + sgn(K−k) + 1_{k=K}), sgn 0 = 0, and Σ_k sgn(k)e(kt) = i cot(πt) in the sense of principal values. So for y ∈ [0,1)

    P_{≤K}h(y) = ½h(y) + ½ĥ(K)e(Ky) − (i/2) p.v.∫_{−1/2}^{1/2} h(y−t)e(Kt)cot(πt)dt.

Since |cot(πt) − 1/(πt)| ≤ 2/π for |t| ≤ 1/2 and |h| ≤ 1, this gives

    |P_{≤K}h(y)| ≤ 1 + 1/π + (1/2π)|p.v.∫_{|t|≤1/2} h(y−t)e(Kt)dt/t|.

For |t| ≤ 1/2 we have h(y−t) = Σ_{j∈{−1,0,1}} a(y−t−j)e(λ(y−t−j)²/2). So the last integral is the sum of three integrals

    I = p.v.∫_{|t|≤1/2} g(t)e(ψ(t))dt/t,     g(t) = a(y−j−t),     ψ(t) = λ(y−j−t)²/2 + Kt,     ψ'' = λ.

Let δ = |λ|^{−1/2} ≤ 1/2. *Part |t| ≤ δ.* We have |e(ψ(t)) − e(ψ(0)+ψ'(0)t)| ≤ 2π·|λ|t²/2 and |g(t) − g(0)| ≤ ‖a'‖_∞|t|. So this part differs from
g(0)e(ψ(0)) p.v.∫_{|t|≤δ}e(ψ'(0)t)dt/t by at most π|λ|δ² + 2δ‖a'‖_∞ ≤ π + 2δ‖a'‖_∞, and |p.v.∫_{|t|≤δ}e(ct)dt/t| = 2|∫_0^δ sin(2πct)dt/t| ≤ 2∫_0^π (sin u)/u du < 3.8 for real c.
*Part δ ≤ t ≤ 1/2.* For the amplitude g(t)/t we have |g(1/2)|·2 + ∫_δ^{1/2}|(g(t)/t)'|dt ≤ 2 + δ^{−1}∫|g'| + ∫_δ^{1/2}dt/t² ≤ 2 + 2δ^{−1} + δ^{−1} − 2 = 3δ^{−1}. By van der Corput's
lemma this part is at most 24(2π|λ|)^{−1/2}δ^{−1} = 24(2π)^{−1/2} < 9.6. The part −1/2 ≤ t ≤ −δ is treated in the same way. Altogether
|I| ≤ 3.8 + 3.2 + 19.2 + 2δ‖a'‖_∞ ≤ 28.2, because δ‖a'‖_∞ ≤ 1. Hence |P_{≤K}h(y)| ≤ 1 + 1/π + (3/2π)·28.2 < 15. ∎


## 4. Flat functions φ_1, ..., φ_n whose products are less flat

Fix n ≥ 2. For b ∈ {−1,0,1}^n let |b| be the number of non-zero coordinates. From each pair {β,−β} with β ∈ {−1,0,1}^n and |β| ≥ 2 choose one element. Let 𝓑 be the set of
the chosen elements and B = #𝓑 ≥ 1.

For every β ∈ 𝓑 choose c_β ∈ Z^n with ⟨c_β,β⟩ = 0 and with *all coordinates c_β(1), ..., c_β(n) different from 0*. This is possible: let β_p ≠ 0, β_q ≠ 0, p ≠ q. Put c_β(j) = 1
for j ≠ p,q, c_β(q) = τ and c_β(p) = −β_p(β_qτ + Σ_{j≠p,q}β_j). Then ⟨c_β,β⟩ = 0, since β_p² = 1, and all coordinates are non-zero for a suitable τ ∈ {1,2}.

Choose the function a of Section 3 such that ∫a² > 2^{−1/B}. From now on a, 𝓑 and the vectors c_β are fixed; they depend only on n. Constants that depend only on n are
denoted by C_n; they may change from line to line. N is a large integer, to be chosen at the end of Section 6 depending only on n. We assume N ≥ 4 + ‖a'‖_∞² and N ≥ 196, so
that 7N^{−1/2} ≤ 1/2.

For b ∈ {−1,0,1}^n and functions g_1, ..., g_n put g^b = Π_{b_j=1}g_j · Π_{b_j=−1}conj g_j.

*The functions h_s and trigonometric polynomials.* Let F_R be the Fejér kernel and h̃_s = h_s∗F_R, with one large R for all s in the finite set {c_β(j)}. Then

    (4.1)  |h̃_s| ≤ 1;    |(h̃_s)^(k)| ≤ 7N^{−1/2};    ‖P_{≤K}h̃_s‖_∞ ≤ 15;    (h̃_s)^(k) = 0 for |k| ≥ R.

As R → ∞, h̃_s → h_s in the norm ‖·‖_A, and A is a Banach algebra. So for R large enough (depending on n and N)

    (4.2)  ∫|h̃_s|² > 2^{−1/B};     ‖ Π_{b_j=1}h̃_{c_β(j)} Π_{b_j=−1}conj h̃_{c_β(j)} ‖_A ≤ 2‖u_{|b|,⟨c_β,b⟩}‖_A     for all β ∈ 𝓑, b ∈ {−1,0,1}^n, b ≠ 0,

because the product with h in place of h̃ is u_{|b|,⟨c_β,b⟩}. Define functions on T^𝓑 by

    φ_j(y) = Π_{β∈𝓑} h̃_{c_β(j)}(y_β),     y = (y_β)_{β∈𝓑},     j = 1, ..., n.

**Lemma 4.** (i) |φ_j| ≤ 1 and ∫|φ_j|² > 1/2.
(ii) |φ̂_j(k)| ≤ (7N^{−1/2})^B for all k ∈ Z^𝓑.
(iii) ‖φ^b‖_A ≤ C_nN^{(B−1)/2} for all b ∈ {−1,0,1}^n with |b| ≥ 2.

*Proof.* (i) and (ii) follow from (4.1) and (4.2); all numbers c_β(j) are different from 0. (iii) φ^b is the product of the functions in (4.2) of the variables y_β. So
‖φ^b‖_A ≤ 2^BΠ_β‖u_{|b|,⟨c_β,b⟩}‖_A. By Lemma 3(ii) every factor is at most C_nN^{1/2}. One of the elements β ∈ 𝓑 is b or −b. For this β we have ⟨c_β,b⟩ = 0, and by Lemma
3(ii) this factor is at most C_n. ∎


## 5. Transfer to one variable

Number the elements of 𝓑: β_1, ..., β_B, and write y_i for y_{β_i}. Put

    W = 2nR,     w_i = W^{B−i}  (1 ≤ i ≤ B),     S = nRW^B,     m_j = 3^{j−1}S  (1 ≤ j ≤ n),
    Φ_j(t) = e(m_jt) φ_j(w_1t, ..., w_Bt),     t ∈ T.

*Order.* Let k, k' ∈ Z^B with |k_i|, |k'_i| < R, and let k_i = k'_i for i < l, k_l < k'_l. Then Σk_iw_i < Σk'_iw_i, because
Σ_{i>l}|k_i−k'_i|w_i ≤ (2R−2)Σ_{i>l}W^{B−i} < W^{B−l} = w_l. So on the box |k_i| < R the map k ↦ Σk_iw_i is injective, and it is increasing for the lexicographic order.

**Lemma 5.** (i) |Φ_j| ≤ 1, |Φ̂_j(κ)| ≤ (7N^{−1/2})^B for all κ ∈ Z, and ∫_T|Φ_j|² > 1/2.
(ii) ‖P_{≤κ}Φ_j‖_∞ ≤ 31 for all κ ∈ Z.
(iii) ∫_TΦ^b = 0 for all b ∈ {−1,0,1}^n, b ≠ 0, and ∫_TΦ_j² = 0.
(iv) ‖Φ^b‖_A ≤ C_nN^{(B−1)/2} for |b| ≥ 2.

*Proof.* (i) By the injectivity each Fourier coefficient of Φ_j is a Fourier coefficient of φ_j or 0, and ∫_T|Φ_j|² = Σ|φ̂_j(k)|² = ∫|φ_j|².

(ii) Multiplication by e(m_jt) is a shift of the spectrum. So it suffices to consider the partial sums of φ_j(w_1t, ..., w_Bt). By the remark on the order such a partial sum is
0 or the sum over all k in the box with k ≤ κ* in the lexicographic order, for some κ* in the box. This set is the disjoint union of {κ*} and of the sets
{k: k_i = κ*_i for i < l, k_l < κ*_l}, l = 1, ..., B. Write φ_j(y) = Πg_i(y_i), g_i = h̃_{c_{β_i}(j)}. The partial sum is therefore the value at y = (w_1t,...,w_Bt) of

    Σ_{l=1}^B ( Π_{i<l}ĝ_i(κ*_i)e(κ*_iy_i) ) (P_{<κ*_l}g_l)(y_l) Π_{i>l}g_i(y_i)  +  Π_{i=1}^B ĝ_i(κ*_i)e(κ*_iy_i).

By (4.1) this is at most Σ_{l≥1}2^{−(l−1)}·15 + 1 ≤ 31.

(iii) Φ^b(t) = e(⟨m,b⟩t)φ^b(w_1t,...,w_Bt), and φ^b has its spectrum in {|k_i| < nR}, where |Σk_iw_i| < nRΣ_iW^{B−i} < nRW^B = S. For b ≠ 0 we have |⟨m,b⟩| = S|Σ_jb_j3^{j−1}| ≥ S. So 0
is not in the spectrum of Φ^b. In the same way, the spectrum of Φ_j² is contained in 2m_j + (−2S,2S), and 2m_j ≥ 2S. (iv) follows from Lemma 4(iii). ∎


## 6. The functions f_j and the functionals Λ_j

*The kernel.* D_L(t) = Σ_{|k|≤L}e(kt), X_L = ‖D_L‖_1, H = D_L/X_L. Let V_L = 2F_{2L} − F_L be the de la Vallée Poussin kernel: V̂_L(k) = 1 for |k| ≤ L, V̂_L(k) = 0 for |k| ≥ 2L, ‖V_L‖_1 ≤ 3.
Put χ = (1/3)V_L∗sgn(D_L). Then

    (6.1)  |χ| ≤ 1;    χ̂(k) = 0 for |k| ≥ 2L;    ∫χH = (1/(3X_L))∫sgn(D_L)·(V_L∗D_L) = (1/(3X_L))∫|D_L| = 1/3;    ‖P_{≤K}χ‖_∞ ≤ 5X_L  for all K.

For the last inequality: P_{≤K}χ is the convolution of χ with a sum of at most 4L consecutive exponentials. The L^1-norm of such a sum with m terms is
∫_{−1/2}^{1/2}|sin(πmt)/sin(πt)|dt ≤ 1 + log m (use the bounds m for |t| ≤ 1/(2m) and 1/(2|t|) for the other t). And X_L ≥ max(1, (4/π²)log(L+1)), so 1 + log(4L) ≤ 5X_L.

*Choice of L.* We have X_0 = 1, X_L → ∞ and X_{L+1} − X_L ≤ ‖2cos(2πt)‖_1 < 2. Let L be the largest integer with X_L ≤ (7N^{−1/2})^{−B} = 7^{−B}N^{B/2}. For N large (depending on n) we have
L ≥ 1 and

    (6.2)  ½·7^{−B}N^{B/2} ≤ X_L ≤ 7^{−B}N^{B/2}.

*Choice of M and q.* For θ ∈ {±1}^n let P_θ(t) = Π_{j=1}^n(1 + θ_jReΦ_j(t)). This is a trigonometric polynomial, P_θ ≥ 0, and

    (6.3)  P_θ = Σ_{b∈{−1,0,1}^n} θ^b2^{−|b|}Φ^b,     θ^b = Π_{b_j≠0}θ_j.

By Lemma 5(iii) ∫P_θ = 1. Since |H| is continuous, ∫|H(t)|P_θ(Mt)dt → ∫|H|∫P_θ = 1 as M → ∞ (Fejér's lemma). So we can choose M ≥ 4L with

    (6.4)  ∫|H(t)|P_θ(Mt)dt ≤ 2     for all θ ∈ {±1}^n.

Finally choose q ∈ N so large that the functions

    f_j(t) = e(qt)χ(t)Φ_j(Mt),     j = 1, ..., n,

have no negative frequencies. So f_j is an analytic polynomial. For f ∈ U put

    Λ_j(f) = ∫_T f(t)e(−qt)H(t)ReΦ_j(Mt)dt.

**Step 1: ‖f_j‖_U ≤ 36.** The spectrum of χ is contained in (−2L,2L), and M ≥ 4L. So the sets q + Mκ + (−2L,2L), κ ∈ Z, are disjoint and increasing in κ. Hence every partial sum of
f_j has the form

    e(qt) [ χ(t)(P_{<κ}Φ_j)(Mt) + Φ̂_j(κ)e(κMt)(P_{≤K}χ)(t) ]

for some κ ∈ Z and some K ∈ Z. By Lemma 5(i), (ii), (6.1) and (6.2) it is bounded by 31 + (7N^{−1/2})^B·5X_L ≤ 36.

**Step 2: Λ_i(f_j) = 0 for i ≠ j, and Λ_j(f_j) > 1/12.** We have

    Λ_i(f_j) = ½∫χ(t)H(t)( Φ_jconj Φ_i + Φ_jΦ_i )(Mt)dt.

The spectrum of χH is contained in (−3L,3L), and the other factor has its spectrum in MZ, M ≥ 4L. So the integral is ∫χH·∫(Φ_jconj Φ_i + Φ_jΦ_i) = (1/3)∫(Φ_jconj Φ_i + Φ_jΦ_i).
For i ≠ j this is 0 by Lemma 5(iii), applied to b = e_j − e_i and b = e_j + e_i. For i = j it is (1/3)∫|Φ_j|² > 1/6.

**Step 3: Σ_j|Λ_j(f)| ≤ 6‖f‖_U for all f ∈ U.** Let θ ∈ {±1}^n. By (6.3) Σ_jθ_jReΦ_j = P_θ − Σ_{|b|≠1}θ^b2^{−|b|}Φ^b. So

    (6.5)  Σ_jθ_jΛ_j(f) = ∫f(t)e(−qt)H(t)P_θ(Mt)dt − Σ_{|b|≠1}θ^b2^{−|b|}∫f(t)e(−qt)H(t)Φ^b(Mt)dt.

By (6.4) the first integral is at most 2‖f‖_∞ ≤ 2‖f‖_U in absolute value. For the others we use that for every r ∈ Z

    (6.6)  ∫f(t)e(−rt)D_L(t)dt = Σ_{|k|≤L}f^(r+k) = S_{r+L}f(1) − S_{r−L−1}f(1),

which is at most 2‖f‖_U in absolute value. Expand Φ^b(Mt) = Σ_κ(Φ^b)^(κ)e(κMt) and apply (6.6) with r = q − κM:

    |∫f(t)e(−qt)H(t)Φ^b(Mt)dt| ≤ (2/X_L)‖Φ^b‖_A‖f‖_U.

By Lemma 5(iv) and (6.2) the sum over all b with |b| ≠ 1 (that is, b = 0 and |b| ≥ 2) is at most

    (2/X_L)( 1 + 3^nC_nN^{(B−1)/2} )‖f‖_U ≤ 4·7^B( N^{−B/2} + 3^nC_nN^{−1/2} )‖f‖_U.

Here all constants depend only on n. So we can choose N, depending only on n, such that this is at most ‖f‖_U. Then |Σ_jθ_jΛ_j(f)| ≤ 3‖f‖_U for all θ ∈ {±1}^n. Taking real parts and
choosing the signs we get Σ_j|ReΛ_j(f)| ≤ 3‖f‖_U; the same holds for if in place of f. So Σ_j|Λ_j(f)| ≤ 6‖f‖_U.

*Order of the choices:* n; 𝓑, c_β, a (depending on n); N (depending on n); R; W, w_i, S, m_j; L (depending on n and N); M; q.

**End of the proof of Theorem 1.** Let J(x) = Σ_jx_jf_j for x ∈ ℓ^1_n and Q(f) = (Λ_j(f)/Λ_j(f_j))_j. By Steps 1-3 ‖J‖ ≤ 36, ‖Q‖ ≤ 72 and QJ = I. ∎


## 7. Proof of Corollary 2

Let J, Q be as in Theorem 1. Then J*Q* = I on ℓ^∞_n, so Q*: ℓ^∞_n → U* is an isomorphism onto its image, with ‖Q*‖‖(Q*)^{−1}‖ ≤ ‖Q‖‖J‖ ≤ C.

(a) If U* had cotype q < ∞ with constant K, then for the n unit vectors of ℓ^∞_n we would get n^{1/q} ≤ KC for all n.

(b) Suppose that every bounded operator from U* to ℓ² is 1-summing. By the open mapping theorem there is a constant K with π_1(v) ≤ K‖v‖ for all v: U* → ℓ². Let F: ℓ^∞_n → ℓ²_n be
given by (Fx)_k = n^{−1}Σ_{l=1}^nx_le(−kl/n). Then ‖Fx‖_2 = n^{−1/2}‖x‖_2 ≤ ‖x‖_∞. So v = FJ*: U* → ℓ²_n has ‖v‖ ≤ ‖J‖. Let e_l be the unit vectors of ℓ^∞_n. The functionals Q*e_l ∈ U* satisfy
‖Σ_lθ_lQ*e_l‖ ≤ ‖Q‖ for all |θ_l| ≤ 1, and v(Q*e_l) = Fe_l has the norm n^{−1/2}. Hence

    n^{1/2} = Σ_l‖v(Q*e_l)‖ ≤ π_1(v)‖Q‖ ≤ K‖J‖‖Q‖ ≤ KC     for all n,

a contradiction.

(c) Suppose that every bounded operator T: U → L^1 is 2-summing. Again π_2(T) ≤ K‖T‖. Let T = ιQ, where ι: ℓ^1_n → L^1 is an isometric embedding. For i = 1, ..., n let x_i = n^{−1}(e(il/n))_{l=1}^n ∈
ℓ^1_n. Then ‖x_i‖ = 1 and Σ_i|Σ_lη_ln^{−1}e(il/n)|² = n^{−1}Σ_l|η_l|² ≤ 1 for |η_l| ≤ 1. The vectors Jx_i ∈ U satisfy TJx_i = ιx_i, and Σ_i|φ(Jx_i)|² ≤ ‖J‖² for φ in the unit ball of U*.
So n^{1/2} = (Σ_i‖TJx_i‖²)^{1/2} ≤ K‖Q‖‖J‖ ≤ KC for all n, a contradiction. ∎


## 8. What this does and does not settle

- It answers the question of Bourgain, ICM 1983, p. 948 (P032), with NO, if the proof is correct.
- It also answers the question whether U* has cotype 2, or some finite cotype, with NO. This question is Problem 1.1 in Bourgain, Lecture Notes in Math. 1043 (1984), 5-7; that text is
  known to me only from extracts of scans.
- The copies of ℓ^1_n are finite-dimensional; nothing is said about infinite-dimensional subspaces. In particular there is no conflict with the results of Bourgain that U* is weakly
  sequentially complete and that the reflexive subspaces of U* embed in L^1: a space without finite cotype can have both properties.
- Only the partial sums at the single point 1 are used in the bound for Q.
- The degrees of the polynomials f_j are enormous. With D = the maximal degree, log D is at least of the order N^{B/2}, B = (3^n−1−2n)/2, while the upper bound π_2(T) ≤ C(log D)^{1/2}‖T‖ for
  operators from the polynomials of degree at most D (with the norm of U) to spaces of cotype 2 only requires n ≤ C log D. No attempt was made to find the true order of growth.
- Nothing here concerns the disc algebra. (F1) uses the partial sums; for the disc algebra Bourgain proved that the dual has the Grothendieck property and cotype 2.


## 9. Where to attack

1. (6.6) and Step 3: the only place where the norm of U (and not the sup norm) of f is used.
2. Lemma 4(iii): for each b with |b| ≥ 2 *one* of the B variables carries no quadratic phase. This gains the factor N^{−1/2} against X_L ~ N^{B/2}, and N is chosen after all constants C_n.
3. Lemma 3(iii): partial sums of the windowed chirps. Without the window they are not bounded (there is a term (1/2)log N at the jump of the frequency).
4. Step 1: the size (7N^{−1/2})^B of the Fourier coefficients of Φ_j against the size X_L of the partial sums of χ.
5. The order of the choices of the parameters.
