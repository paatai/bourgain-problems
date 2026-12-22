# P089: Riesz–Raikov averages for every real θ > 1

Constructor: scout-analysis. First complete version: 22 December 2026, 11:37 UTC.
Status: **PARTIAL-CLAIM.** The question for all f ∈ L² and transcendental θ stays open.

## 0. The question and what is proved

**Source.** J. Bourgain, *Problems of almost everywhere convergence related to harmonic
analysis and number theory*, Israel J. Math. 71 (1990), 97–127, Introduction, after
Theorem 1.3. Quotation as on the sheet `problems/p089-…/problem.tex`:

> "Theorem 1.3. Let f be a 1-periodic measurable function on the real line R satisfying
> ∫_0^1 |f|² dx < ∞. If θ > 1 is an algebraic number, then (1/N) Σ_1^N f(θ^n x) → ∫_0^1 f
> (1.4) at almost every point x ∈ R. At present, I don't know whether the restriction θ
> algebraic is needed here."

**Notation.** θ > 1 is a fixed real number. For a 1-periodic f put

    A_N f(x) = (1/N) Σ_{n=1}^N f(θ^n x),   x ∈ R,  N ≥ 1.

T = R/Z, e(t) = exp(2πit), f̂(k) = ∫_0^1 f(x) e(−kx) dx, ‖f‖_2 = ‖f‖_{L²(T)},
s_n f = Σ_{|k|≤n} f̂(k) e(kx). The weight is w(x) = exp(−πx²), so ∫_R w = 1. The norm and
inner product of L²(R, w dx) are written ‖·‖_w and ⟨·,·⟩_w. Null sets for w dx and for
Lebesgue measure are the same. log⁺t = max(log t, 0) for t > 0 and log⁺0 = 0.
Functions may be complex-valued.

**Theorem 1.** *Let θ > 1 be any real number, and let f ∈ L²(T) satisfy*

    ‖f‖_*² := Σ_{k∈Z} |f̂(k)|² (1 + log⁺log⁺log⁺|k|)² < ∞.                        (1)

*Then A_N f(x) → ∫_0^1 f for almost every x ∈ R, and*

    ‖ sup_{N≥1} |A_N f| ‖_w ≤ C_θ ‖f‖_*.                                          (2)

*In particular a.e. convergence holds if ‖f − s_n f‖_2 = O((log log log n)^{−c}) for some
c > 1.*

**Theorem 2.** *There is an absolute constant C such that for every real θ > 1, every
f ∈ L²(T) and every M ≥ 16*

    ‖ max_{1≤N≤M} |A_N f| ‖_w ≤ C · log log M · ‖f‖_2,                              (3)

*and A_N f(x) = o(log log N) for almost every x ∈ R.*

**Proposition 3.** *There is an absolute constant C such that for every θ > 1 and f ∈ L²(T)*

    Σ_{j≥0} ‖A_{2^j} f − A_{2^{j+1}} f‖_w² ≤ C ‖f‖_2²,                             (4)

*and for every δ > 0 the set {A_{2^j} f : j ≥ 0} is covered by at most 1 + C‖f‖_2²/δ² balls
of radius δ of L²(R, w dx).*

What is new compared with the literature is discussed in Section 5. In short: the best
earlier conditions known to me are a power of log n for every real lacunary sequence, so for
every real θ > 1 (Kac–Salem–Zygmund 1948), and a power of log log n for lacunary *integer*
sequences (Erdős 1949; ‖f − s_n f‖_2 = O((log log n)^{−c}), c > 1/2, Matsuyama 1966). I have not
checked whether the last two proofs extend to real sequences such as θ^n. For general lacunary
integer sequences a condition with log log log is **not** sufficient (Ho 2026). So the proof
has to use the exact geometric structure of θ^n, and it does so in Lemma 2 below.

The proof uses four facts: correlations of functions with nonnegative Fourier coefficients
decrease along a common time shift (Lemma 2); this gives a "variance drop" inequality
between A_N and A_{RN} (Lemma 3); the Rademacher–Menshov argument; and the positivity
|A_N f| ≤ A_N|f|, which is compatible with condition (1) (Lemma 6).

## 1. Correlations and the variance-drop inequality

For n ≥ 0 let V_n f(x) = f(θ^n x), so that A_N = N^{−1} Σ_{n=1}^N V_n. Since the Fourier
transform of w is ξ ↦ exp(−πξ²), we have ∫_R e(ξx) w(x) dx = exp(−πξ²).

**Lemma 1.** *For f ∈ L²(T), n ≥ 0 and N ≥ 1: ‖V_n f‖_w² ≤ C_1‖f‖_2² and
‖A_N f‖_w² ≤ C_1‖f‖_2², where C_1 = Σ_{m∈Z} exp(−πm²) < 1.09.*

*Proof.* Let λ = θ^n ≥ 1 and g = |f|². Then ∫ g(λx) w(x) dx = ∫_0^1 g(y) p(y) dy with
p(y) = λ^{−1} Σ_{k∈Z} w((y+k)/λ). By Poisson summation p(y) = Σ_m exp(−πλ²m²) e(my) ≤ C_1.
The bound for A_N follows from the triangle inequality. ∎

**Lemma 2 (monotone correlations).** *Let f ∈ L²(T) with f̂(k) ≥ 0 for every k ∈ Z. Then for
all integers n, m, t ≥ 0*

    0 ≤ ⟨V_{n+t} f, V_{m+t} f⟩_w ≤ ⟨V_n f, V_m f⟩_w.

*Proof.* If f is a trigonometric polynomial, then

    ⟨V_n f, V_m f⟩_w = Σ_{k,l} f̂(k) f̂(l) exp(−π(kθ^n − lθ^m)²).

All terms are ≥ 0. When (n,m) is replaced by (n+t, m+t), the number (kθ^n − lθ^m)² is
multiplied by θ^{2t} ≥ 1, so no term increases. For general f apply this to s_K f, which has
nonnegative coefficients, and let K → ∞: V_n s_K f → V_n f in L²(w) by Lemma 1. ∎

**Lemma 3 (variance drop).** *Let f ∈ L²(T) with f̂ ≥ 0. Then for all integers N, R ≥ 1*

    ‖A_N f − A_{RN} f‖_w² ≤ 20 ( ‖A_N f‖_w² − ‖A_{RN} f‖_w² ).                      (5)

*In particular ‖A_{RN} f‖_w ≤ ‖A_N f‖_w. For R = 2 the constant 20 can be replaced by 1.*

*Proof.* For 0 ≤ r < R let B_r = N^{−1} Σ_{n=1}^N V_{n+rN} f. Then A_N f = B_0 and
A_{RN} f = X := R^{−1} Σ_{r<R} B_r. Let G_{rs} = ⟨B_r, B_s⟩_w. By Lemma 2 these numbers are
≥ 0, in particular real, and for 0 ≤ r ≤ s < R, with the common shift t = rN,

    G_{rs} = N^{−2} Σ_{n,m=1}^N ⟨V_{n+rN} f, V_{m+sN} f⟩_w ≤ G_{0,s−r}.             (6)

Put a = G_{00} = ‖A_N f‖_w². By (6) with r = s, G_{rr} ≤ a for all r, and by Cauchy–Schwarz
0 ≤ G_{rs} ≤ a for all r, s. Put

    e_{rs} = a − G_{rs} ≥ 0,   Δ = a − ‖X‖_w² = R^{−2} Σ_{r,s<R} e_{rs} ≥ 0.

By (6), e_{rs} ≥ e_{0,s−r} for r ≤ s. Moreover

    ‖B_r − B_s‖_w² = G_{rr} + G_{ss} − 2G_{rs} ≤ 2e_{rs}.                          (7)

*Step 1: small d.* Counting the pairs r ≤ s with s − r = d,

    Σ_{d=0}^{R−1} (R−d) e_{0d} ≤ Σ_{r≤s} e_{rs} ≤ R²Δ.

Let h = ⌈R/2⌉. For 0 ≤ d < h we have d < R/2, hence R − d > R/2 and Σ_{d<h} e_{0d} ≤ 2RΔ. By (7)

    Σ_{d<h} ‖B_0 − B_d‖_w² ≤ 4RΔ.                                                 (8)

*Step 2: large d.* Let h ≤ d < R. For every q with 0 ≤ q < h,
‖B_0 − B_d‖_w² ≤ 2‖B_0 − B_q‖_w² + 2‖B_q − B_d‖_w². Average over q < h and sum over d. There are
R − h ≤ h values of d, so by (8) and (7)

    Σ_{h≤d<R} ‖B_0 − B_d‖_w² ≤ 2 · 4RΔ + (2/h) Σ_{q<h≤d} 2e_{qd} ≤ 8RΔ + (4/h) R²Δ ≤ 16RΔ,

because h ≥ R/2.

*Step 3.* By convexity ‖B_0 − X‖_w² ≤ R^{−1} Σ_{d<R} ‖B_0 − B_d‖_w² ≤ 20Δ. This is (5).

For R = 2, ‖B_0 − X‖_w² = ¼‖B_0 − B_1‖_w² = ½(G_{00} + G_{11}) − ‖X‖_w² ≤ a − ‖X‖_w². ∎

**Remark.** Lemma 3 is the place where the sequence θ^n is special. The proof uses only that
the correlations ⟨f(λ_n ·), f(λ_m ·)⟩_w do not increase under (n,m) → (n+t, m+t), and this
comes from λ_{n+t} = θ^t λ_n. For a general lacunary sequence the statement corresponding to
Theorem 1 is false (Section 5).

## 2. Two standard tools

**Lemma 4 (Rademacher–Menshov).** *Let L ≥ 1, let Z_0, …, Z_L ∈ L²(w dx), let b_0 ≥ … ≥ b_L be
real numbers and C_0 > 0 with ‖Z_p − Z_q‖_w² ≤ C_0(b_p − b_q) for 0 ≤ p ≤ q ≤ L. Then*

    ‖ max_{0≤p≤L} |Z_p − Z_0| ‖_w ≤ κ (C_0(b_0 − b_L))^{1/2},   κ = ⌈log₂(L+1)⌉.

*Proof.* We have L ≤ 2^κ − 1. Put Z_p = Z_L and b_p = b_L for L < p ≤ 2^κ; the hypothesis stays
true. Reading the binary digits of p < 2^κ from the left gives integers
0 = p_0 ≤ p_1 ≤ … ≤ p_κ = p such that p_{i−1} is a multiple of 2^{κ−i+1} and
p_i − p_{i−1} ∈ {0, 2^{κ−i}}. Hence |Z_p − Z_0| ≤ Σ_{i=1}^κ D_i with

    D_i² = Σ_{0≤m<2^i} |Z_{(m+1)2^{κ−i}} − Z_{m2^{κ−i}}|².

The function Σ_i D_i does not depend on p, and ‖D_i‖_w² ≤ C_0(b_0 − b_L) by telescoping. ∎

**Lemma 5 (decay).** *Let f ∈ L²(T) with f̂(0) = 0. For every real K ≥ 1 and every N ≥ 1*

    ‖A_N f‖_w² ≤ C_θ (1 + log K) N^{−1} ‖f‖_2² + 2C_1 Σ_{|k|>K} |f̂(k)|².             (9)

*Proof.* Let f_1 = Σ_{0<|k|≤K} f̂(k)e(kx) and f_2 = f − f_1. By Lemma 1
‖A_N f‖_w² ≤ 2‖A_N f_1‖_w² + 2C_1‖f_2‖_2². It remains to estimate
‖A_N f_1‖_w² = N^{−2} Σ_{n,m=1}^N ⟨V_n f_1, V_m f_1⟩_w.

*Pairs with θ^{|n−m|} ≥ 2K.* Let m = n + d with θ^d ≥ 2K. For 0 < |k|, |l| ≤ K we have
|kθ^n − lθ^{n+d}| ≥ θ^n(θ^d − K) ≥ Kθ^n. There are at most 2K integers k with 0 < |k| ≤ K. So

    |⟨V_n f_1, V_{n+d} f_1⟩_w| ≤ (Σ_{0<|k|≤K} |f̂(k)|)² exp(−πK²θ^{2n})
        ≤ 2K exp(−πK²) exp(−πK²(θ^{2n} − 1)) ‖f‖_2² ≤ exp(−π(θ^{2n} − 1)) ‖f‖_2²,

because 2K exp(−πK²) ≤ 1 for K ≥ 1. For every n there are at most N values of d. The pairs with
m < n are treated by symmetry. So all these pairs together contribute at most 2N c_θ‖f‖_2² to
the double sum, with c_θ = Σ_{n≥1} exp(−π(θ^{2n} − 1)) < ∞.

*The other pairs.* Here |n − m| < log(2K)/log θ. There are at most N(1 + 2 log(2K)/log θ) such
pairs, and each contributes at most C_1‖f‖_2² by Lemma 1. ∎

## 3. The condition (1) passes from f to |f|

For i ≥ 1 let

    N_i = 2^{2^i},   K_i = exp(N_i^{1/2}) = exp(2^{2^{i−1}}),
    ‖f‖_•² = ‖f‖_2² + Σ_{i≥1} i · Σ_{|k|>K_i} |f̂(k)|².                             (10)

**Lemma 6.** *(a) c‖f‖_* ≤ ‖f‖_• ≤ C‖f‖_* with absolute constants c, C > 0.
(b) ‖ |f| ‖_• ≤ C‖f‖_• with an absolute constant C.*

*Proof.* (a) ‖f‖_•² = Σ_k |f̂(k)|²(1 + T_k(T_k+1)/2), where T_k is the number of i ≥ 1 with
K_i < |k|. The inequality K_i < |k| means 2^{2^{i−1}} < log|k|. So T_k = 0 if log|k| ≤ 2 or
k = 0, and T_k = ⌈log₂log₂log|k|⌉ if log|k| > 2. In the first case log⁺log⁺log⁺|k| = 0, since
log 2 < 1. In the second case, with y = log|k| > 2,

    log₂log₂y = (log log y − log log 2)/log 2,   −log log 2 = 0.366…,

so that log⁺log y ≤ log₂log₂y ≤ T_k ≤ 1 + (log⁺log y + 0.37)/log 2. This proves (a).

(b) For K ≥ 1 let M_K(f) = K∫_0^{1/K} ‖f(· + h) − f‖_2² dh. Since
‖f(· + h) − f‖_2² = Σ_k |f̂(k)|² · 4 sin²(πkh),

    M_K(f) = Σ_k |f̂(k)|² · 2(1 − S(2π|k|/K)),   S(u) = (sin u)/u.

If |k| > K, then u = 2π|k|/K > 2π, |S(u)| < 1/(2π) < 0.16 and 1.6 ≤ 2(1 − S(u)) ≤ 4. For every k,
4 sin²(πkh) ≤ 4π²k²h² ≤ 4π²k²/K². Use this for |k| ≤ K^{1/2} and the trivial bound 4 for the
other k. Hence

    1.6 Σ_{|k|>K} |f̂(k)|² ≤ M_K(f) ≤ 4 Σ_{|k|>K^{1/2}} |f̂(k)|² + (4π²/K)‖f‖_2².     (11)

Because | |f(x+h)| − |f(x)| | ≤ |f(x+h) − f(x)|, we have M_K(|f|) ≤ M_K(f). Let g = |f|. By (11)
for g and for f,

    Σ_{|k|>K_i} |ĝ(k)|² ≤ 2.5 Σ_{|k|>K_i^{1/2}} |f̂(k)|² + 25K_i^{−1}‖f‖_2².

For i ≥ 2 we have K_i^{1/2} = exp(2^{2^{i−1}−1}) ≥ exp(2^{2^{i−2}}) = K_{i−1}, because
2^{i−1} − 1 ≥ 2^{i−2}. For i = 1 the first sum on the right is at most ‖f‖_2². Multiply by i, sum
over i, and use i ≤ 2(i−1) for i ≥ 2 and Σ_i i/K_i < ∞. With ‖g‖_2 = ‖f‖_2 this gives
‖g‖_•² ≤ C‖f‖_•². ∎

## 4. Proofs of the theorems

**Four parts.** Every g ∈ L²(T) can be written as

    g = ĝ(0) + g_1 − g_2 + i g_3 − i g_4,                                          (12)

where g_1, g_2, g_3, g_4 have the Fourier coefficients (Re ĝ(k))⁺, (Re ĝ(k))⁻, (Im ĝ(k))⁺,
(Im ĝ(k))⁻ for k ≠ 0 and 0 for k = 0. All ĝ_ν are ≥ 0, ĝ_ν(0) = 0, |ĝ_ν| ≤ |ĝ| pointwise, and
Σ_ν‖g_ν‖_2² ≤ ‖g‖_2².

**Proof of Theorem 1, inequality (2).** By Lemma 6(a) we may use ‖·‖_• in place of ‖·‖_*.

*Step 1: dyadic N and nonnegative coefficients.* Let ĝ ≥ 0, ĝ(0) = 0 and ‖g‖_• < ∞. Let
Y_j = A_{2^j} g and a_j = ‖Y_j‖_w² for j ≥ 0. By Lemma 3, applied with N = 2^p and R = 2^{q−p},

    ‖Y_p − Y_q‖_w² ≤ 20(a_p − a_q)   for 0 ≤ p ≤ q.                                (13)

For i ≥ 1 let I_i = {j : 2^i ≤ j < 2^{i+1}} and P_i = max_{j∈I_i} |Y_j − Y_{2^i}|. Lemma 4 with
Z_p = Y_{2^i+p}, b_p = a_{2^i+p}, L = 2^i − 1, κ = i and C_0 = 20 gives

    ‖P_i‖_w² ≤ 20i²(a_{2^i} − a_{2^{i+1}}),                                        (14)

where we also used that a_j is nonincreasing. For every n

    Σ_{i=1}^n i²(a_{2^i} − a_{2^{i+1}}) ≤ Σ_{i=1}^n (i² − (i−1)²) a_{2^i} ≤ Σ_{i≥1} (2i−1) a_{2^i}.

Since 2^{2^i} = N_i, Lemma 5 with N = N_i, K = K_i and log K_i = N_i^{1/2} gives

    a_{2^i} = ‖A_{N_i} g‖_w² ≤ 2C_θ N_i^{−1/2}‖g‖_2² + 2C_1 Σ_{|k|>K_i} |ĝ(k)|².      (15)

As Σ_i i N_i^{−1/2} < ∞, it follows that Σ_{i≥1}(2i−1)a_{2^i} ≤ C_θ‖g‖_•². Now

    sup_{j≥0} |Y_j| ≤ |Y_0| + |Y_1| + (Σ_{i≥1} |Y_{2^i}|²)^{1/2} + (Σ_{i≥1} P_i²)^{1/2},

because {0}, {1}, I_1, I_2, … cover all j ≥ 0. Hence

    ‖sup_{j≥0} |A_{2^j} g| ‖_w ≤ C_θ‖g‖_•.                                         (16)

*Step 2: dyadic N, all functions.* Let g ∈ L²(T) with ‖g‖_• < ∞. Use (12), (16) for each g_ν, and
‖g_ν‖_• ≤ ‖g‖_•. So (16) holds for g, with another constant C_θ.

*Step 3: all N.* Let ‖f‖_• < ∞ and g = |f|. By Lemma 6(b), ‖g‖_• ≤ C‖f‖_•. If 2^j ≤ N < 2^{j+1}, then

    |A_N f(x)| ≤ N^{−1} Σ_{n=1}^{2^{j+1}} g(θ^n x) ≤ 2A_{2^{j+1}} g(x).               (17)

So sup_N |A_N f| ≤ 2 sup_j A_{2^j} g, and (2) follows from Step 2. ∎

**Proof of Theorem 1, convergence.** Let P be a trigonometric polynomial with P̂(0) = 0. By
Lemma 5, ‖A_N P‖_w² ≤ C(θ,P)/N. So Σ_m ‖A_{m²}P‖_w² < ∞ and A_{m²}P → 0 a.e. For
m² ≤ N < (m+1)²

    |A_N P − (m²/N)A_{m²}P| ≤ ((N − m²)/N)‖P‖_∞ ≤ ((2m+1)/m²)‖P‖_∞ → 0,

so A_N P → 0 a.e. Hence A_N P → P̂(0) a.e. for every trigonometric polynomial P.

Let ‖f‖_* < ∞, P = s_n f and Λf = limsup_N |A_N f − f̂(0)|. Then
Λf ≤ sup_N |A_N(f − P)| + |f̂(0) − P̂(0)| a.e., and by (2)

    ‖Λf‖_w ≤ C_θ‖f − s_n f‖_* + |f̂(0) − P̂(0)| = C_θ‖f − s_n f‖_*  → 0   (n → ∞).

So Λf = 0 a.e.

*The last statement of Theorem 1.* Let ‖f − s_n f‖_2² ≤ B(log log log n)^{−2c} for large n, with
c > 1. We have log log log K_i = (i−1)log 2 + log log 2, which is ≥ i/2 for large i. Taking the
integer part of K_i for n, we get Σ_{|k|>K_i}|f̂(k)|² = O(i^{−2c}), so
Σ_i i Σ_{|k|>K_i}|f̂(k)|² < ∞, because 2c − 1 > 1. By Lemma 6(a), ‖f‖_* < ∞. ∎

**Proof of Theorem 2.** Let first ĝ ≥ 0, and let Y_j = A_{2^j} g, a_j = ‖Y_j‖_w² as above. (Here
ĝ(0) = 0 is not needed: Lemmas 1–4 do not use it.) By (13), Lemma 4 and Lemma 1, for J ≥ 1,

    ‖max_{0≤j≤J} |Y_j| ‖_w ≤ ‖Y_0‖_w + ⌈log₂(J+1)⌉(20a_0)^{1/2} ≤ 6(1 + ⌈log₂(J+1)⌉)‖g‖_2.   (18)

For general g ∈ L²(T) apply this to the constant ĝ(0) and to the four parts in (12). This gives
(18) with an absolute constant C in place of 6. Let M ≥ 16 and J = ⌊log₂M⌋ + 1. By (17), for
N ≤ M, |A_N f| ≤ 2 max_{j≤J} A_{2^j}|f|. Since ‖ |f| ‖_2 = ‖f‖_2 and 1 + ⌈log₂(J+1)⌉ ≤ C log log M,
(3) follows.

For the growth statement let again ĝ ≥ 0. By (14), which was derived without any condition on g,
and by Lemma 1,

    Σ_{i≥1} i^{−2}‖P_i‖_w² ≤ 20 Σ_i (a_{2^i} − a_{2^{i+1}}) ≤ 20a_2 < ∞,
    Σ_{i≥1} i^{−2}‖Y_{2^i}‖_w² ≤ C_1‖g‖_2² Σ_i i^{−2} < ∞.

So i^{−1}(P_i + |Y_{2^i}|) → 0 a.e., that is, A_{2^j} g(x) = o(log j) a.e. By (12) this holds for
every g ∈ L²(T). Apply it to g = |f| and use (17): for 2^j ≤ N < 2^{j+1},
|A_N f(x)| ≤ 2A_{2^{j+1}} g(x) = o(log(j+1)) = o(log log N) a.e. ∎

**Proof of Proposition 3.** If f̂ ≥ 0, then by Lemma 3 with R = 2 (constant 1) and Lemma 1,

    Σ_{j≥0} ‖A_{2^j}f − A_{2^{j+1}}f‖_w² ≤ ‖A_1 f‖_w² ≤ C_1‖f‖_2².

In general use (12): the constant ĝ(0) does not contribute, and the square of a sum of four norms
is at most 4 times the sum of the squares. So (4) holds with C = 4C_1.

For the covering let j_0 < j_1 < … < j_m be indices such that the points A_{2^{j_s}}f have mutual
distances > δ. For each s < m at least one of the four parts f_ν satisfies
‖A_{2^{j_s}}f_ν − A_{2^{j_{s+1}}}f_ν‖_w > δ/4. By (13) applied to f_ν, and because the numbers
a_j(f_ν) = ‖A_{2^j}f_ν‖_w² are nonincreasing in j,

    m · δ²/320 ≤ Σ_ν Σ_{s<m} (a_{j_s}(f_ν) − a_{j_{s+1}}(f_ν)) ≤ Σ_ν a_{j_0}(f_ν) ≤ C_1‖f‖_2².

So m ≤ 350‖f‖_2²/δ², and a maximal δ-separated subset of {A_{2^j}f} has at most 1 + 350‖f‖_2²/δ²
elements. The balls of radius δ around its elements cover the set. ∎

## 5. Relation to known results

What I read at the place cited is marked (read). The others are quoted from the sheet or from
the papers named.

1. *Kac, Salem, Zygmund*, Trans. AMS 63 (1948) 235–243: convergence for every lacunary sequence
   λ_k > 0 (so for every real θ > 1) if ‖f − s_n f‖_2² = O((log n)^{−σ}), σ > 0. They say about
   the general case f ∈ L_2 "We are unable to answer this question" (quoted from the sheet).
2. *Erdős*, Trans. AMS 67 (1949) 51–56: ‖f − s_n f‖_2² = O((log log n)^{−2−ε}) is sufficient, for
   lacunary integer sequences. Quoted from Theorem A of item 3 and from Erdős, *Problems and
   results on diophantine approximations*, Compositio Math. 16 (1964) 52–65, pp. 57–58 (read).
   There Erdős expects that a power of log log log n is sufficient, "but I have not been able to
   decide this", and asks whether convergence holds for all f ∈ L² for the sequence [a^k],
   a > 1 real.
3. *Matsuyama*, Tôhoku Math. J. 18 (1966) 259–269 (read: statements on pp. 259–260):
   ‖f − s_n f‖_2 = O((log log n)^{−c}) with c > 1/2 is sufficient, for integer sequences with
   n_{s+1}/n_s ≥ θ > 1. (Izumi, Tôhoku Math. J. 3 (1951) 89–103, p. 90, footnote (read), says that
   his own theorems of this kind hold for real n_k "with trivial modification of proof". I have
   not checked this for the theorems of Erdős and Matsuyama.)
4. *B. S. Ho*, arXiv:2604.18535v2, April 2026, unrefereed, written with help of an AI model (read:
   introduction and Section 9; not the proofs). Theorem 1.1 and Corollary 1.4: for every C there
   are f with ‖f − s_n f‖_2 = O((log log log n)^{−C}) and a sequence n_j = 2^{m_j} such that the
   averages have limsup = +∞ a.e. Theorem 1.6 with p = 2: there are f ∈ L² and such a sequence for
   which the averages are not O((log N)^{1/2−ε}). So for general lacunary sequences Theorems 1 and
   2 are false. (Section 9 of that paper mentions the case of exact geometric sequences only as
   "covered by Raikov's theorem", that is, for integers.)
5. *Bourgain* (1990): convergence for all f ∈ L² if θ is algebraic. *Lootgieter*, Ann. Inst.
   Fourier 57 (2007) 45–126 (read: introduction and Section 1): the same for algebraic
   endomorphisms of R^p. For algebraic θ Theorem 1 says less than these results.
6. *Rio* (2000), *Fukuyama* (2001): for a fixed f, convergence for almost every θ. The exceptional
   set of θ depends on f. Theorem 1 has no exceptional θ, but it has the condition (1).

I found no earlier paper with a condition weaker than a power of log log n for non-algebraic θ, and
no earlier version of Lemma 3. The search was: the papers above, the pages 995 and 996 of
erdosproblems.com with their comments, the survey of Aistleitner, Berkes and Tichy
(arXiv:2301.05561, search for the words Raikov, Bourgain, law of large numbers), and web searches
for Riesz–Raikov averages with real θ. The novelty check is therefore good but not complete.

## 6. What this does and does not settle

**Settled.**
- For *every* real θ > 1, algebraic or not, the convergence (1.4) holds for all f ∈ L²(T) with
  Σ|f̂(k)|²(1 + log⁺log⁺log⁺|k|)² < ∞, with a maximal inequality. The set of these f is the same for
  all θ. So a counterexample to (1.4) for a transcendental θ needs an f whose Fourier tail decays
  more slowly than every power (log log log n)^{−c} with c > 1.
- For every f ∈ L² and every real θ > 1 the averages grow at most like o(log log N) a.e., and the
  maximal function over N ≤ M has L² norm O(log log M)‖f‖_2 with a constant independent of θ.

**Not settled.**
- *Bourgain's question itself.* It is still open whether (1.4) holds for all f ∈ L² when θ is
  transcendental. As far as I know, no transcendental θ is known for which it holds for all f ∈ L²,
  and none for which it fails.
- The case of bounded f without condition (1), for example indicator functions of arbitrary
  measurable sets.
- The sequence [a^k] of Erdős. The proof uses λ_{n+t} = θ^tλ_n exactly.

**Where the triple logarithm comes from.** By (13) and the maximal argument, everything would follow
from ‖sup_j |A_{2^j}g|‖_w ≤ C‖g‖_2 for ĝ ≥ 0. Lemma 3 gives the drop of variance
Σ_j‖Y_j − Y_{j+1}‖² ≤ a_0 with no loss, but the maximal function over a long range of j on which a_j
decreases slowly costs a factor (log(length))², and the length of the range is log N. This is where
log log N, and then log log log|k|, enters. Inequality (13) alone cannot do better: the tails
Z_j = Σ_{k>j} c_kφ_k of an orthogonal series satisfy ‖Z_p − Z_q‖² = ‖Z_p‖² − ‖Z_q‖² for p ≤ q, and by
Menshov's classical example the maximal function of such tails can really lose the factor
log(length). So a proof for all of L² must use more than (13).

## 7. Sanity check

`check_lemma.py` tests inequality (5) on random trigonometric polynomials with nonnegative
coefficients for several θ (output in `check_lemma.out`). In 400 cases there is no violation; the
largest ratio of the two sides without the constant 20 is 1.42. This is only a check against
misprints, not a part of the proof.
