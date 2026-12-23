<!-- Blind reconstruction for P185. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-1225c44e-fb85-5e04-9406-d1333b3d241a) that saw only
the statement, not our proof; final message of 10:46 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

## 0. The statement (copied word for word)

Copied on: Tue Dec 22 09:18:47 AM UTC 2026 (`date -u`). File finished on: Tue Dec 22 10:42:26 AM UTC 2026.

> THE STATEMENT (it may be true or false; find out which)
>
> Notation. T = R/Z, T^2 with Lebesgue measure. For real omega let T_omega(x,y) = (x+y, y+omega) on T^2. For a continuous function f : T^2 -> R and a real number lambda put A(z) = [[-lambda f(z), -1], [1, 0]] (rows), z in T^2, M_n(z) = A(T_omega^{n-1} z) ... A(T_omega z) A(z), and
> L_omega(lambda) = lim_{n -> infinity} (1/n) int_{T^2} log ||M_n(z)|| dz
> (by subadditivity the limit exists for every real omega and equals the infimum over n >= 1). For irrational omega this is the Lyapunov exponent at energy 0 of the operators (H_z psi)(j) = psi(j+1) + psi(j-1) + lambda f(T_omega^j z) psi(j) on l^2(Z).
> Let f_1(x,y) = 2 cos(2 pi x) and f_2(x,y) = cos(2 pi x) - cos(2 pi (x+y)).
>
> Statement 1. (a) For f = f_1, for every rational omega = p/q in lowest terms with q ODD and every 0 < lambda < 0.33/q one has L_{p/q}(lambda) = 0. (b) For omega = 0 and 0 < lambda <= 1 one has L_0(lambda) = 0, both for f = f_1 and for f = f_2.
>
> Statement 2. For f = f_1 and for f = f_2 and for every 0 < lambda <= 1: L_omega(lambda) -> 0 as omega -> 0. In particular the infimum of L_omega(lambda) over all irrational omega is 0, and so is the infimum over all omega with inf_{q >= 1} q^2 ||q omega|| > 0 (||.|| = distance to the nearest integer).
>
> Statement 3. Let f = f_1 and let F : (0,1) -> (0,infinity) be an arbitrary function. Then there is a dense G_delta set of irrational omega with liminf_{lambda -> 0+} L_omega(lambda)/F(lambda) = 0.
>
> Statement 4. For f = f_1 and for f = f_2, for every irrational omega, every real lambda and every z in T^2, the number 0 belongs to the spectrum of H_z.

## 1. The answer

All five parts 1(a), 1(b), 2, 3, 4 are TRUE as stated. Nothing has to be changed. (The proof gives 1(a) even for 0 < λ < 0.66/q.)

- Section 3 proves Statement 1 from scratch. No deep theorem is quoted there; the tools are Fourier series, Dirichlet's approximation theorem and Borel–Cantelli.
- Sections 4 and 5 deduce Statements 2 and 3 from Statement 1 by upper semicontinuity.
- Section 6 proves Statement 4 by a topological argument (no gap labelling is quoted).
- Section 7 is a second, short proof of Statement 1 from two theorems of Avila. It is a cross-check and is not needed.

I worked only from the statement: no repository, no web search or web page, no other agent. The only network use was installing the Python packages mpmath, gmpy2, sympy and scipy from PyPI for the numerical checks.

## 2. Conventions and simple facts

e(t) = exp(2πit). ‖t‖_T is the distance from t ∈ R to Z. ‖M‖ is the operator norm of a matrix, ν(M) = (½ Σ|m_ij|²)^{1/2}. "|E|" is Lebesgue measure. I = identity matrix.

(2.1) T_ω^j(x,y) = (x + jy + ωj(j−1)/2, y + jω).

(2.2) For M ∈ SL(2,C): ‖M‖ = ‖M^{−1}‖ ≥ 1 and 1 ≤ ν(M) ≤ ‖M‖ ≤ √2 ν(M), because the singular values are s, 1/s with s ≥ 1 and ν(M)² = (s² + s^{−2})/2. Also ν(XMY) ≤ ‖X‖ ν(M) ‖Y‖ and ν(X) ≤ ‖X‖ for all 2×2 matrices.

(2.3) For v ∈ C put B_v = [[−v, −1],[1, 0]] ∈ SL(2,C). The matrix B_v^†B_v has determinant 1 and trace |v|² + 2, so ‖B_v‖ − ‖B_v‖^{−1} = |v|, that is log‖B_v‖ = arcsinh(|v|/2) ≤ |v|/2. In the statement A(z) = B_v with v = λf(z).

(2.4) Symmetry. Let S(x,y) = (x+1/2, y) and Δ = diag(1,−1). For f = f_1 and f = f_2: f(Sz) = −f(z). Also S T_ω = T_ω S and Δ B_v Δ = −B_{−v}. Hence A(Sz) = −ΔA(z)Δ and M_n(Sz) = (−1)^n Δ M_n(z) Δ.

(2.5) Upper semicontinuity. For fixed λ and n the function ω ↦ (1/n)∫log‖M_n(z)‖dz is continuous on R, because M_n(z) is jointly continuous in (ω,z) and ‖M_n‖ ≥ 1. It is ≥ 0. So L_ω(λ), the infimum over n of these functions, is ≥ 0 and upper semicontinuous in ω: the set {ω : L_ω(λ) < t} is open for every real t.

## 3. Statement 1

### 3.1 Setting

Fix q ≥ 1 odd, p ∈ Z with gcd(p,q) = 1, and a number c with 0 < c ≤ 1 and qc ≤ 1. Let φ_j = j(j−1)p/(2q). For y ∈ R, z ∈ C and j, n ≥ 0 let

    a_j(z,y) = B_v with v = 2c cos 2π(z + jy + φ_j),      M_n(z,y) = a_{n−1}(z,y) ··· a_1(z,y) a_0(z,y).

By (2.1), for c = λ and real x this is the matrix M_n(x,y) of the statement for f = f_1, ω = p/q.

(3.1) φ_{j+q} − φ_j = p(j + (q−1)/2) is an integer because q is odd. So a_{j+q}(z,y) = a_j(z+qy, y), and M_{n+rq}(z,y) = M_n(z+rqy, y) M_{rq}(z,y) for all n, r ≥ 0.

(3.2) ‖a_j(z,y)‖ ≤ exp(c cosh(2π Im z)); in particular ‖a_j‖ ≤ e^c for real z. (Use (2.3) and |cos 2πz| ≤ cosh(2π Im z).)

Put u_n(z,y) = (1/n) log ν(M_n(z,y)), U_n(y) = ∫_0^1 u_n(x,y)dx, ℓ_n(y) = (1/n)∫_0^1 log‖M_n(x,y)‖dx. By (2.2) and (3.2)

    0 ≤ U_n ≤ ℓ_n ≤ U_n + 1/n,     ℓ_n ≤ c ≤ 1.

By (3.1), (n+rq)ℓ_{n+rq}(y) ≤ nℓ_n(y) + rqℓ_{rq}(y), and |(n+1)ℓ_{n+1}(y) − nℓ_n(y)| ≤ c because ‖a_n^{−1}‖ = ‖a_n‖ ≤ e^c. So rqℓ_{rq}(y) is subadditive in r, the limit ℓ(y) = lim ℓ_n(y) exists for every real y, and ℓ_{mn}(y) ≤ ℓ_n(y) if q divides n. By Fubini and dominated convergence

(3.3) L_{p/q}(λ) = ∫_0^1 ℓ(y)dy   (f = f_1, c = λ).

Call y ∈ (0,1) good if there is κ > 0 with ‖ky‖_T ≥ κk^{−2} for all integers k ≥ 1. Almost every y is good: the sets {y ∈ (0,1) : ‖ky‖_T < k^{−2}} have measure ≤ 2k^{−2}, so by Borel–Cantelli for a.e. y only finitely many k violate ‖ky‖_T ≥ k^{−2}, and for these k one has ‖ky‖_T > 0 if y is irrational.

### 3.2 Rational approximants have small traces

**Lemma 1.** Let y ∈ (0,1) be irrational, b a prime, a the integer nearest to by, y' = a/b, N = qb. Let b be so large that b > q, b > 2, 0 < a < b. Then D(z) := tr M_N(z,y') has the form D(z) = Σ_{1≤|k|≤q} d_k e(kbz), and |d_k| ≤ 2exp(b(−|k|s + qc cosh s)) for every s > 0. Consequently |D(x)| ≤ 2 for all real x and all large b in each of these cases: (i) qc < 0.66; (ii) q = 1 (and 0 < c ≤ 1).

Proof. b is odd and gcd(a,b) = gcd(q,b) = 1. Since Ny' = qa ∈ Z, (3.1) gives a_{j+N}(·,y') = a_j(·,y'), so M_{N+q}(z,y') = M_q(z,y')M_N(z,y'). By (3.1) also M_{N+q}(z,y') = M_N(z+qy',y')M_q(z,y'). So M_N(z+qa/b,y') is conjugate to M_N(z,y') and D(z+qa/b) = D(z). Also D(z+1) = D(z), and gcd(qa,b) = 1, so D has period 1/b. The entries of M_N are trigonometric polynomials in z of degree ≤ N = qb. Hence D(z) = Σ_{|k|≤q} d_k e(kbz).

The shift z → z+1/2 changes the sign of every v in a_j; as ΔB_vΔ = −B_{−v}, M_N(z+1/2,y') = (−1)^N Δ M_N(z,y') Δ. Here N = qb is odd, so D(z+1/2) = −D(z) and d_0 = ∫_0^1 D(x)dx = 0.

For every real t, d_k = ∫_0^1 D(x+it) e(−kb(x+it))dx. Take t = −sgn(k)s/(2π) and use |D| ≤ 2‖M_N‖ ≤ 2exp(qbc cosh s), which is (3.2). This is the bound for |d_k|.

(i) Take s = 6/5. Since cosh(6/5) < 1.811 we have qc cosh s < 0.66·1.811 < 1.1953, so every exponent is ≤ −0.0047b and |D(x)| ≤ 4q exp(−0.0047b) ≤ 2 for large b.

(ii) For q = 1, D(z) = d_1e(bz) + d_{−1}e(−bz). In a_j(z,y') the functions e(±z) occur only in the (1,1) entry, with the coefficients −c e(±(jy'+φ_j)). So the coefficient of e(±bz) in M_b is Π_{j<b}(−c e(±(jy'+φ_j))) times the matrix unit E_11. Hence |d_{±1}| = c^b ≤ 1 and |D(x)| ≤ 2. ∎

### 3.3 The main proposition, and Statement 1

**Proposition 2.** Let y be good. Suppose that for all large primes b, with a = the integer nearest to by and y' = a/b, one has |tr M_{qb}(x,y')| ≤ 2 for all real x. Then ℓ(y) = 0.

Proof of Statement 1 from Lemma 1 and Proposition 2.

(a) Let c = λ, 0 < λ < 0.33/q (or only λ < 0.66/q). By Lemma 1(i) and Proposition 2, ℓ(y) = 0 for every good y, so for a.e. y. By (3.3), L_{p/q}(λ) = 0.

(b) Let ω = 0, that is q = 1, p = 0. For f_1 take c = λ ∈ (0,1] and use Lemma 1(ii), Proposition 2 and (3.3). For f_2 fix y ∈ (0,1). Then

    λf_2(x+jy, y) = 2λ sin(πy) sin(2π(x+jy)+πy) = 2c_y cos 2π(x + σ_y + jy),   c_y = λ sin(πy) ∈ (0,1],   σ_y = y/2 − 1/4.

So the matrices of the statement for f_2, ω = 0 are M_n(x+σ_y, y) in the setting q = 1, p = 0, c = c_y, and their averages (1/n)∫_0^1 log‖·‖dx converge to the number ℓ(y) computed with c = c_y. For every good y this is 0 by Lemma 1(ii) and Proposition 2. Integrate over y (dominated convergence): L_0(λ) = 0. ∎

### 3.4 Five lemmas

**Lemma 3 (Fourier coefficients).** For all real y, n ≥ 1 and k ≠ 0, the number û_n(k) = ∫_0^1 u_n(x,y)e(−kx)dx satisfies |û_n(k)| ≤ 7/|k|.

Proof. Let u(z) = u_n(z,y) = (1/2n) log(½ Σ|m_ij(z)|²), where the entries m_ij of M_n(z,y) are entire, 1-periodic and have no common zero. So u is smooth and 1-periodic in x = Re z, and its Laplacian is ≥ 0 (Cauchy–Schwarz: Σ|m|² Σ|m'|² ≥ |Σ m' m̄|²). For |Im z| ≤ t_0 := 1/(2π) we have 0 ≤ u ≤ c cosh 1 < 2. Let V_k(t) = ∫_0^1 u(x+it)e(−kx)dx. Then V_k'' − (2πk)²V_k = g_k with g_k(t) = ∫_0^1 (Laplacian u)(x+it)e(−kx)dx, and |g_k| ≤ g_0 = V_0''. V_0 is convex with values in [0,2] on [−t_0,t_0]; with t_1 = t_0/2 this gives ∫_{−t_1}^{t_1} V_0'' = V_0'(t_1) − V_0'(−t_1) ≤ 2·2/(t_0−t_1) = 16π. Let K = 2π|k| and G(s) = sinh(K(t_1−|s|))/(2K cosh(Kt_1)); this is the Dirichlet Green function: G'' − K²G = −δ_0, G(±t_1) = 0. Integration by parts gives

    V_k(0) = (V_k(t_1) + V_k(−t_1))/(2cosh(Kt_1)) − ∫_{−t_1}^{t_1} G(s)g_k(s)ds.

Here Kt_1 = |k|/2 and 0 ≤ G ≤ 1/(2K) = 1/(4π|k|). So |V_k(0)| ≤ 2/cosh(|k|/2) + 16π/(4π|k|) ≤ 3/|k| + 4/|k|, because 2/cosh(r/2) ≤ 4e^{−r/2} ≤ 8/(er) < 3/r. ∎

**Lemma 4 (arithmetic).** Let α ∈ R, let h/w be a reduced fraction with w ≥ 2 and |α − h/w| ≤ w^{−2}, let R ≥ w² be an integer, K ≥ w real, and m_R(k) = ((1/R) Σ_{r=0}^{R−1} e(rkα))². Then Σ_{1≤|k|≤K} |m_R(k)|/|k| ≤ (50/w)(1 + log K).

Proof. |m_R(k)| ≤ min(1, (2R‖kα‖_T)^{−2}).

If 1 ≤ |k| ≤ w/2, then ‖kα‖_T ≥ 1/w − |k|/w² ≥ 1/(2w), so |m_R(k)| ≤ w²/R² ≤ w^{−2}. These k contribute at most 2(1+log K)/w² ≤ (1+log K)/w.

Let J = {k_0,...,k_0+w−1} be w consecutive integers and δ ≥ 0. If ‖(k_0+i)α‖_T ≤ δ, then ‖k_0α + ih/w‖_T < δ + 1/w, since i|α−h/w| < 1/w. As i runs through 0,...,w−1, ih runs through all residues mod w. So at most 2w(δ+1/w)+1 = 2wδ+3 elements k of J satisfy ‖kα‖_T ≤ δ. Splitting J according to ‖kα‖_T ≤ 1/R and 2^i/R < ‖kα‖_T ≤ 2^{i+1}/R, i ≥ 0,

    Σ_{k∈J} |m_R(k)| ≤ (2w/R + 3) + Σ_{i≥0} (2^{i+2}w/R + 3)/(4·4^i) = 4w/R + 4 ≤ 8.

The integers k > w/2 fall into the blocks w/2+iw < k ≤ w/2+(i+1)w, i ≥ 0, of w consecutive integers, on which 1/k ≤ 1/(w(i+1/2)). Since |m_R(−k)| = |m_R(k)|, the k with w/2 < |k| ≤ K contribute at most 2 Σ_{0≤i≤K/w} 8/(w(i+1/2)) ≤ (16/w)(3 + log(K/w)) ≤ (48/w)(1+log K). ∎

**Lemma 5 (large deviations).** Let y ∈ R, n ≥ 1, and let h/w be a reduced fraction with 2 ≤ w ≤ n^{1/4} and |qy − h/w| ≤ w^{−2}. Then the set of x ∈ [0,1) with |u_n(x,y) − U_n(y)| > 705w^{−1/2} has measure ≤ 196 w e^{−√w}.

Proof. Put α = qy, u(x) = u_n(x,y). By (3.1), M_n(x+α,y)M_q(x,y) = M_{n+q}(x,y) = C(x)M_n(x,y), where C(x) = a_{n+q−1}(x,y)···a_n(x,y), and ‖C(x)‖, ‖M_q(x,y)‖ ≤ e^{qc} ≤ e for real x. By (2.2), |log ν(M_n(x+α,y)) − log ν(M_n(x,y))| ≤ 2, so |u(x+α) − u(x)| ≤ 2/n.

Let R = ⌈√n⌉ ≥ w² and K = e^{√w}; K ≥ w because √w ≥ log w for all w > 0. Let v(x) = R^{−2} Σ_{r,r'=0}^{R−1} u(x+(r+r')α). Then |u − v| ≤ (2R−2)·2/n ≤ 4/√n ≤ 4/w². The Fourier coefficients of v are û(k)m_R(k). So v − U_n(y) = v_1 + v_2, where v_1 collects 1 ≤ |k| ≤ K and v_2 collects |k| > K. By Lemmas 3 and 4, |v_1| ≤ 7·(50/w)(1+√w) ≤ 700/√w. By Parseval, ∫_0^1|v_2|² ≤ Σ_{|k|>K} 49/k² ≤ 196/K, so |v_2| ≤ w^{−1/2} outside a set of measure ≤ 196we^{−√w}. Outside this set |u − U_n(y)| ≤ 4/w² + 700/√w + 1/√w ≤ 705/√w. ∎

**Lemma 6 (avalanche).** Let m ≥ 2, A_1,...,A_m ∈ SL(2,R), μ ≥ 1, 0 < ρ ≤ 1, with ‖A_j‖ ≥ μ for all j, ‖A_{j+1}A_j‖ ≥ ρ‖A_{j+1}‖‖A_j‖ for 1 ≤ j < m, and ρμ ≥ 8. Then

    log‖A_m···A_1‖ ≥ Σ_{j=1}^{m−1} log‖A_{j+1}A_j‖ − Σ_{j=2}^{m−1} log‖A_j‖ − (m−1)log 2.

Proof. By the singular value decomposition there are orthonormal bases (e_j,e_j') and (f_j,f_j') of R² with A_je_j = ‖A_j‖f_j, A_je_j' = ‖A_j‖^{−1}f_j'. Let r_j = ‖A_{j+1}A_j‖/(‖A_{j+1}‖‖A_j‖) ≥ ρ. From ‖A_{j+1}A_j‖ ≤ ‖A_j‖‖A_{j+1}f_j‖ + ‖A_j‖^{−1}‖A_{j+1}‖ and ‖A_{j+1}f_j‖ ≤ ‖A_{j+1}‖|⟨f_j,e_{j+1}⟩| + ‖A_{j+1}‖^{−1} we get r_j ≤ |⟨f_j,e_{j+1}⟩| + 2μ^{−2}. Since 2μ^{−2} ≤ 2ρ²/64 ≤ r_j/32, |⟨f_j,e_{j+1}⟩| ≥ (31/32)r_j.

Let w_1 = e_1 and w_{j+1} = A_jw_j/‖A_jw_j‖. Claim: w_{j+1} has distance ≤ ρ/4 from f_j or from −f_j (1 ≤ j ≤ m), and ‖A_jw_j‖ ≥ ½r_{j−1}‖A_j‖ for 2 ≤ j ≤ m. For j = 1, w_2 = f_1. Suppose the first part holds for j−1. Then |⟨w_j,e_j⟩| ≥ (31/32)r_{j−1} − ρ/4 ≥ ½r_{j−1}. Hence ‖A_jw_j‖ ≥ ½r_{j−1}‖A_j‖, and the f_j'-component of A_jw_j divided by its f_j-component is in modulus ≤ ‖A_j‖^{−2}/(½r_{j−1}) ≤ 2/(ρμ²) ≤ ρ/32. So the distance from w_{j+1} to {f_j,−f_j} is ≤ √2ρ/32 ≤ ρ/4. This proves the claim. Therefore

    ‖A_m···A_1‖ ≥ Π_{j=1}^m ‖A_jw_j‖ ≥ ‖A_1‖ Π_{j=2}^m ½r_{j−1}‖A_j‖ = 2^{−(m−1)} Π_{j=1}^{m−1}‖A_{j+1}A_j‖ / Π_{j=2}^{m−1}‖A_j‖. ∎

**Lemma 7 (one step).** Let y ∈ R, n a multiple of q, m ≥ 2, τ > 0, δ ≥ 0 with U_{2n}(y) ≥ U_n(y) − δ. Suppose |u_n(x,y) − U_n(y)| ≤ τ and |u_{2n}(x,y) − U_{2n}(y)| ≤ τ for all x ∈ [0,1) outside a set E with |E| ≤ ε. If n(U_n(y) − 2δ − 5τ) ≥ log 16, then U_{mn}(y) ≥ U_n(y) − 2δ − 3τ − 2/n − mε.

Proof. Write U = U_n(y). Let x be such that x+(j−1)ny mod 1 is not in E for j = 1,...,m; the other x form a set of measure ≤ mε. Put A_j = M_n(x+(j−1)ny, y). By (3.1), A_m···A_1 = M_{mn}(x,y) and A_{j+1}A_j = M_{2n}(x+(j−1)ny,y). By (2.2), e^{n(U−τ)} ≤ ‖A_j‖ ≤ √2e^{n(U+τ)} and ‖A_{j+1}A_j‖ ≥ e^{2n(U−δ−τ)}. So Lemma 6 applies with μ = e^{n(U−τ)} and ρ = ½e^{−2nδ−4nτ}, since ρμ = ½e^{n(U−2δ−5τ)} ≥ 8. It gives, with log ν(M_{mn}) ≥ log‖M_{mn}‖ − ½log 2,

    mn·u_{mn}(x,y) ≥ 2n(m−1)(U−δ−τ) − n(m−2)(U+τ) − (3m/2)log 2 ≥ mn(U − 2δ − 3τ) − 2m.

So u_{mn}(x,y) ≥ X := U − 2δ − 3τ − 2/n for these x, and u_{mn} ≥ 0 for the others. Here 0 < X ≤ 1, because n(U − 2δ − 3τ) ≥ log 16 > 2 and U ≤ c ≤ 1. Integration gives U_{mn}(y) ≥ X − mε. ∎

### 3.5 Proof of Proposition 2

Suppose η := ℓ(y) > 0. Let b → ∞ through the primes; o(1) refers to this limit. Let a be the integer nearest to by, y' = a/b, so |y−y'| ≤ 1/(2b). Let N = qb, Λ = log b and

    n_0 = q⌈Λ/4⌉,    n_1 = ⌈Λ^{20}⌉n_0,    n_2 = b²n_1.

(A) Large deviations at y'. Let κ be the constant of y and κ_1 = (κ/2)^{1/2}/q. Let n be one of n_0, 2n_0, n_1, 2n_1 and Q = ⌊n^{1/4}⌋. By Dirichlet's theorem (Hardy–Wright, Theorem 36) there is a reduced fraction h/w with 1 ≤ w ≤ Q and |qy' − h/w| ≤ 1/(w(Q+1)) ≤ w^{−2}. Then

    1/(Q+1) ≥ ‖wqy'‖_T ≥ ‖wqy‖_T − wq/(2b) ≥ κ/(wq)² − wq/(2b) ≥ κ/(2(wq)²)

for large b, because (wq)³ ≤ q³n^{3/4} is bounded by a power of Λ, hence ≤ κb. So w² ≥ κ(Q+1)/(2q²) and w ≥ κ_1n^{1/8}. Put w_i = κ_1n_i^{1/8} → ∞ (i = 0,1). Since te^{−√t} decreases for t ≥ 4, Lemma 5 at y' for n_i and 2n_i gives: outside a set of measure ≤ ε_i := 392w_ie^{−√w_i},

    |u_{n_i}(x,y') − U_{n_i}(y')| ≤ τ_i and |u_{2n_i}(x,y') − U_{2n_i}(y')| ≤ τ_i,   τ_i := 705w_i^{−1/2} = o(1).

Since √w_0 ≥ const·Λ^{1/16} and √w_1 ≥ const·Λ^{21/16} with const > 0, we have 2⌈Λ^{20}⌉ε_0 = o(1) and b²ε_1 = e^{2Λ}ε_1 = o(1).

(B) Comparison of y and y' at the scale log b. For real x and n ≤ 2n_0, telescoping and (3.2) give

    ‖M_n(x,y) − M_n(x,y')‖ ≤ Σ_{j<n} e^{(n−1)c}·4πcj|y−y'| ≤ 2πn²e^{nc}/(2b),

and nc ≤ 2qc⌈Λ/4⌉ ≤ Λ/2 + 2. So this is O(Λ²b^{−1/2}) = o(1). Since |log ν(M) − log ν(M')| ≤ |ν(M) − ν(M')| ≤ ‖M−M'‖ on SL(2,R), U_n(y') = U_n(y) + o(1) for n = n_0, 2n_0. As U_n(y) → η for n → ∞, U_{n_0}(y') → η and U_{2n_0}(y') → η.

(C) First step. δ_0 := max(0, U_{n_0}(y') − U_{2n_0}(y')) = o(1). Lemma 7 at y' with n = n_0 and m = ⌈Λ^{20}⌉, and with m = 2⌈Λ^{20}⌉ (its condition holds because n_0(η+o(1)) → ∞), gives U_{n_1}(y') ≥ η − o(1) and U_{2n_1}(y') ≥ η − o(1). Moreover U_{n_1}(y') ≤ ℓ_{n_1}(y') ≤ ℓ_{n_0}(y') ≤ U_{n_0}(y') + 1/n_0 = η + o(1). So U_{n_1}(y') → η and δ_1 := max(0, U_{n_1}(y') − U_{2n_1}(y')) = o(1).

(D) Second step. Lemma 7 at y' with n = n_1, m = b² (its condition holds because n_1(η+o(1)) → ∞) gives U_{n_2}(y') ≥ η − o(1).

(E) Contradiction. Since Ny' = qa ∈ Z, (3.1) gives M_{kN+r}(x,y') = M_r(x,y')M_N(x,y')^k. By hypothesis D = tr M_N(x,y') ∈ [−2,2] for large b. By Cayley–Hamilton, M_N^k = P_{k−1}(D/2)M_N − P_{k−2}(D/2)I with the Chebyshev polynomials P_i of the second kind, and |P_i| ≤ i+1 on [−1,1]. So ‖M_N^k‖ ≤ 2k‖M_N‖. Write n_2 = kN + r with 0 ≤ r < N. Then ‖M_{n_2}(x,y')‖ ≤ e^{Nc}·2k·e^{Nc}, so

    U_{n_2}(y') ≤ (2Nc + log(2k))/n_2 ≤ (2b + log(2n_2))/n_2 → 0,

because Nc = b·qc ≤ b and n_2 ≥ b². This contradicts (D) and η > 0. ∎

Statement 1 is proved.

## 4. Statement 2

Let f = f_1 or f_2 and 0 < λ ≤ 1. By (2.5), 0 ≤ L_ω(λ), and limsup_{ω→0} L_ω(λ) ≤ L_0(λ) = 0 by Statement 1(b). So L_ω(λ) → 0 as ω → 0.

Let g = (√5−1)/2 and ω_N = 1/(N+g), N ≥ 1. ω_N is a quadratic irrational, so by Liouville's theorem inf_{q≥1} q‖qω_N‖_T > 0, hence inf_{q≥1} q²‖qω_N‖_T > 0. Since ω_N → 0, L_{ω_N}(λ) → 0. As all values are ≥ 0, both infima in the statement are 0. ∎

## 5. Statement 3

For odd q ≥ 1 and n ≥ 1 put λ_{n,q} = 1/(4qn). Then 0 < λ_{n,q} < 0.33/q and λ_{n,q} < 1/n. For p/q in lowest terms with q odd let V_n(p/q) = {ω ∈ R : L_ω(λ_{n,q}) < F(λ_{n,q})/n}. By (2.5) it is open. It contains p/q, because L_{p/q}(λ_{n,q}) = 0 by Statement 1(a) and F > 0. So G_n = ∪_{p/q, q odd} V_n(p/q) is open and dense in R (rationals with odd denominator are dense). By Baire, G = (R∖Q) ∩ ∩_n G_n is a dense G_δ set of irrational numbers. If ω ∈ G, then for each n there is an odd q_n such that λ_n := 1/(4q_nn) satisfies L_ω(λ_n) < F(λ_n)/n. Since λ_n → 0+ and L_ω/F ≥ 0, liminf_{λ→0+} L_ω(λ)/F(λ) = 0. No property of F except F > 0 was used. ∎

## 6. Statement 4

Let f ∈ {f_1,f_2} and λ ∈ R.

(6.1) If ω is irrational, every orbit {T_ω^n z : n ≥ 0} is dense in T². Indeed, with (x_n,y_n) = T_ω^n(x,y) and (k,l) ∈ Z²∖{0}, kx_n + ly_n is by (2.1) a polynomial in n with an irrational non-constant coefficient (kω/2 at n² if k ≠ 0, lω at n if k = 0). By Weyl's theorem (1916), (1/N)Σ_{n<N} e(kx_n+ly_n) → 0, and Weyl's criterion gives equidistribution.

**Lemma 8.** Let ω be irrational, T = T_ω, and suppose 0 ∉ σ(H_{z_0}) for some z_0 ∈ T². For z ∈ T² let E(z) = {v ∈ R² : Σ_{n≥0}‖M_n(z)v‖² < ∞}. Then E(z) is a line for every z, z ↦ E(z) ∈ RP¹ is continuous on T², A(z)E(z) = E(Tz) and E(Sz) = ΔE(z).

Proof. (1) Let β = 1/‖H_{z_0}^{−1}‖. H_{T^nz_0} is a translate of H_{z_0}, so ‖H_{T^nz_0}χ‖ ≥ β‖χ‖ for all χ ∈ ℓ²(Z) and all n. Given z, take n_i with T^{n_i}z_0 → z. For finitely supported χ, H_{T^{n_i}z_0}χ → H_zχ, so ‖H_zχ‖ ≥ β‖χ‖, and then this holds for all χ. H_z is bounded and self-adjoint, so it is invertible with ‖H_z^{−1}‖ ≤ 1/β, for every z ∈ T².

(2) Let G_z(n,m) = ⟨δ_n,H_z^{−1}δ_m⟩; it is real and symmetric. Choose γ > 0 with 2(e^γ−1) = β/2. For m ∈ Z and L ∈ N let W be multiplication by e^{γ min(|n−m|,L)}. The matrix of WH_zW^{−1} − H_z has only entries with |n−n'| = 1, of modulus ≤ e^γ−1, so its norm is ≤ β/2 and ‖(WH_zW^{−1})^{−1}‖ ≤ 2/β. The (n,m) entry of this inverse is e^{γ min(|n−m|,L)}G_z(n,m). With L → ∞: |G_z(n,m)| ≤ (2/β)e^{−γ|n−m|} for all n, m, z.

(3) For v = (ψ_0,ψ_{−1})^T let ψ_{n+1} = −λf(T^nz)ψ_n − ψ_{n−1}, n ≥ 0; then M_n(z)v = (ψ_n,ψ_{n−1})^T. If v ∈ E(z), the sequence χ with χ_n = ψ_n for n ≥ 0 and χ_n = 0 for n < 0 is in ℓ²(Z), and H_zχ = −ψ_{−1}δ_0 + ψ_0δ_{−1}. So ψ_n = −ψ_{−1}G_z(n,0) + ψ_0G_z(n,−1) for n ≥ 0, and by (2)

    (6.2)   ‖M_n(z)v‖ ≤ Ce^{−γn}‖v‖   for n ≥ 1, v ∈ E(z), with C = 8e^γ/β independent of z and v.

(4) dim E(z) = 1. If E(z) = R², then M_n(z) → 0, against det M_n(z) = 1. To see E(z) ≠ {0}, let g = H_z^{−1}δ_{−1} ∈ ℓ²(Z). It solves the homogeneous equation at all sites n ≥ 0, so (g_0,g_{−1})^T ∈ E(z). If this vector is 0, the equation at the site −1 reads g_{−2} = 1, that is G_z(−2,−1) = 1. Then h = H_z^{−1}δ_{−2} solves the homogeneous equation at all sites n ≥ −1 and h_{−1} = G_z(−1,−2) = 1. So (h_0,h_{−1})^T is a nonzero element of E(z).

(5) If z_i → z, v_i ∈ E(z_i), ‖v_i‖ = 1 and v_i → v, then (6.2) passes to the limit for each n, so v ∈ E(z). Since RP¹ is compact and E(z) is a single line, E(z_i) → E(z). So E is continuous. A(z)E(z) = E(Tz) follows from M_n(Tz)A(z) = M_{n+1}(z), and E(Sz) = ΔE(z) follows from (2.4). ∎

**Lemma 9 (topological obstruction).** Let either X = T² and ω ∈ R be arbitrary, or let ω = p/q in lowest terms with q odd and X = X_y = {(x, y+j/q) : x ∈ T, 0 ≤ j < q} for some y. There is no continuous map s : X → RP¹ with A(z)s(z) = s(T_ωz) and s(Sz) = Δs(z) for all z ∈ X.

Proof. Note T_ωX = X and SX = X. For t ∈ R let P(t) ∈ RP¹ be the line through (cos πt, sin πt). P induces a homeomorphism R/Z → RP¹, and ΔP(t) = P(−t).

Lifts of the matrices. For v ∈ R let n_v : R → R be given by n_v(t) = (1/π)arctan(tan(πt) + v) for |t| < 1/2, n_v(1/2) = 1/2, n_v(t+1) = n_v(t)+1. It is continuous in (v,t), and n_{−v}(−t) = −n_v(t). We have B_v = [[0,−1],[1,0]]·[[1,0],[v,1]]; the second factor maps P(t) to P(n_v(t)) and the first is the rotation by π/2. So B_vP(t) = P(F_v(t)) with F_v(t) = n_v(t) + 1/2, and

    (6.3)   F_v(t+1) = F_v(t) + 1,     F_{−v}(−t) = 1 − F_v(t).

For z ∈ X write F_z for F_v with v = λf(z). Then A(z)P(t) = P(F_z(t)), and F_{Sz}(−t) = 1 − F_z(t) because f(Sz) = −f(z).

Lift of s. Let C be one of the closed curves r ↦ (x+r,y), and, if X = T², also r ↦ (x,y+r), 0 ≤ r ≤ 1. S∘C is homotopic to C in X (translate by (h,0), 0 ≤ h ≤ 1/2), so s∘S∘C and s∘C have the same degree. But s∘S∘C = Δ∘s∘C has the opposite degree. So the degree is 0. Hence s lifts: there is a continuous θ : X → R with s(z) = P(θ(z)) (X is a torus or a disjoint union of q circles).

Count. Put k(z) = F_z(θ(z)) − θ(T_ωz) and m(z) = θ(Sz) + θ(z). Both are integers, because P(F_z(θ(z))) = A(z)s(z) = s(T_ωz) and P(θ(Sz)) = Δs(z) = P(−θ(z)). Both are continuous, so they are constant on each component of X. By (6.3) and ST_ω = T_ωS,

    k(Sz) = F_{Sz}(m(z) − θ(z)) − θ(ST_ωz) = m(z) + 1 − F_z(θ(z)) − m(T_ωz) + θ(T_ωz) = 1 + m(z) − m(T_ωz) − k(z).

If X = T², then k and m are constant and 2k = 1, impossible. If X = X_y, then S preserves each of the q circles, so 2k(z) = 1 + m(z) − m(T_ωz), and T_ω permutes the q circles cyclically (gcd(p,q) = 1). Adding the q equations, one for each circle, gives 2Σk = q, impossible for odd q. ∎

**Proof of Statement 4.** Let ω be irrational. If 0 ∉ σ(H_{z_0}) for some z_0 ∈ T², then s(z) = E(z) from Lemma 8 contradicts Lemma 9 with X = T². So 0 ∈ σ(H_z) for every z, every real λ and both f. ∎

## 7. A second proof of Statement 1 (cross-check, not needed)

Theorem (A. Avila, Global theory of one-frequency Schrödinger operators, Acta Math. 215 (2015), 1–54; Theorems 5 and 6, numbering from memory). Let α be irrational, B : R/Z → SL(2,C) real-analytic, B_ε(x) = B(x+iε) for small |ε|, and L(α,B_ε) = lim (1/n)∫_0^1 log‖B_ε(x+(n−1)α)···B_ε(x)‖dx. (I) The limit of (L(α,B_ε) − L(α,B))/(2πε) for ε → 0+ exists and is an integer. (II) If L(α,B) > 0, then (α,B) is uniformly hyperbolic if and only if ε ↦ L(α,B_ε) is affine in a neighbourhood of 0.

Use the setting 3.1, let y be irrational, α = qy, B(x) = M_q(x,y); B is entire and 1-periodic in x with values in SL(2,C). By (3.1) the n-step product of (α,B) is M_{nq}(x,y). Let G(ε) = (1/q)L(α,B_ε), so G(0) = ℓ(y). G is convex (log‖M_n(z,y)‖ is subharmonic and 1-periodic) and even (B is real on R).

(α,B) is not uniformly hyperbolic. Otherwise its stable direction E^s(x) = {v : M_{nq}(x,y)v → 0} is continuous in x. Then s(T_ω^i(x,y)) := M_i(x,y)E^s(x), 0 ≤ i < q, is a well-defined continuous map X_y → RP¹ with A(z)s(z) = s(T_ωz). Here s(z) = {v : M_n(z)v → 0}, so s(Sz) = Δs(z) by (2.4). This contradicts Lemma 9 (q is odd).

Suppose G(0) = ℓ(y) > 0. By (II), G is not affine near 0. By (I) applied to all B_ε, the right derivative of G takes values in (2π/q)Z. It is ≥ 0 at 0 (even and convex) and right-continuous. If it were 0 at 0, it would be 0 on some [0,ε_1], and G would be constant near 0. So it is ≥ 2π/q at 0 and G(ε) ≥ G(0) + 2πε/q for ε ≥ 0. On the other hand G(ε) ≤ arcsinh(c cosh(2πε)) by (2.3). With s = 2πε: s/q < c cosh s for all s > 0; s = 6/5 gives qc > 0.66. This proves ℓ(y) = 0 if qc ≤ 0.66, that is 1(a). If q = 1 and c ≤ 1, then G(0) ≤ arcsinh(c cosh s) − s → log c ≤ 0 for s → ∞, a contradiction again; this is 1(b). (With the cruder bound log‖B_v‖ ≤ |v| and s = 6/5 one gets qc > s/(2cosh s) = 0.3313...; this explains the constant 0.33 of the statement.)

Remark (another cross-check of 1(b), sketch, not used). For ω = 0, f_1 and fixed irrational y write H = s + s^† + λ(u + u^†) with the shift (sψ)(j) = ψ(j+1) and u = multiplication by e(x+jy). Then H = s(1+λv) + (1+λv)^†s^† with v = s^†u, and svs^† = e(y)v. In the representation in which v is diagonal, H is a Jacobi matrix with zero diagonal and off-diagonal entries 1+λe(θ+jy), with the same density of states. At energy 0 its recursion decouples into two scalar recursions, whose exponents vanish by Birkhoff's theorem. The Thouless formula then gives L_0(λ) = ∫_0^1 log|1+λe(θ)|dθ = max(0, log λ) for f_1, and L_0(λ) = ∫_0^1 max(0, log(λ sin πy))dy for f_2. This agrees with 1(b), with the numbers for λ = 1.5 below, and with the known value max(0, log λ) of the exponent on the spectrum of the almost Mathieu operator (Bourgain–Jitomirskaya 2002, from memory).

## 8. Numerical checks (not proofs)

Here g = (√5−1)/2 as in Section 4.

1. Lemma 1, 80 digits. (p/q, λ, y') = (0/1, 0.9, 5/13), (0/1, 1, 8/29), (1/3, 0.1099, 5/13), (2/3, 0.1099, 8/29), (1/5, 0.0659, 4/13), (3/7, 0.047, 3/11). D has period 1/b, d_0 and all even d_k vanish (all below 1e-78), and the bounds for d_k hold. Example q = 3, b = 29: |d_1| = 3.1e-19 (bound 5.1e-8), and M_{2N} differs from −I by 2.3e-19.
2. Random tests. Lemma 6: 155095 admissible random products, no violation. Lemma 3: largest |k||û_n(k)| seen 0.36 (bound 7). Lemma 4: largest ratio of the sum to the bound seen 0.052. Green function formula of Lemma 3: checked to 30 digits.
3. Statement 1, 12000-bit arithmetic, 240 random points (x,y), values of (1/n)∫log‖M_n‖ (Frobenius norm) for n = 500, 2000, 8000: f_1, ω = 0, λ = 1: 2.2e-2, 8.1e-3, 2.3e-3. f_2, ω = 0, λ = 1: 1.4e-2, 5.5e-3, 1.2e-3. f_1, ω = 1/3, λ = 0.1099: 1.7e-3, 3.9e-4, 1.0e-4. f_1, ω = 2/5, λ = 0.0659: 1.3e-3, 3.4e-4, 8.4e-5. All tend to 0. For even q this fails: f_1, ω = 1/2, λ = 0.1: 1.12e-2, 1.11e-2, 1.12e-2. This indicates that "q ODD" is needed.
4. Precision trap. ω = 0, λ = 1, y = 1/2 + g/500, n = 64000: with 53 bits 0.498, with 113 bits 0.395, with 500 and with 6000 bits 0.0032. The norm rises to about e^{213} and comes back; low precision gives a false positive exponent. This could be mistaken for a counterexample to 1(b).
5. λ = 1.5, ω = 0 (quadruple precision): f_1: 0.4063 (log 1.5 = 0.4055); f_2: 0.153 ± 0.008 (∫max(0, log(1.5 sin πy))dy = 0.1488).
6. Statement 2, λ = 1, ω = 1/(N+g), n = 200000, for N = 10, 100, 1000, 10^4, 10^5: f_1: 0.221, 0.131, 0.069, 0.034, 0.017; f_2: 0.125, 0.065, 0.031, 0.012, 0.0054. This was quadruple precision; for N = 100, 1000, 10^4 it was repeated with 3000 bits (24 points, n = 20000, 20000, 40000): f_1: 0.132, 0.069, 0.035; f_2: 0.065, 0.031, 0.012.
7. Statement 3, λ = 0.1, n = 400000: ω = 1/3 + g·10^{−k}, k = 2,...,6: 3.4e-3, 1.5e-3, 8.1e-4, 3.0e-4, 9.3e-5. For ω = 1/2 + g·10^{−k}, k = 3,...,6, the values stay near 0.0115 instead.
8. Statement 4: finite sections of H_z of size 500, 2000, 8000, ω = g and √2−1, λ = 0.5, 1, 3, 8, both f: the smallest |eigenvalue| tends to 0 (for example, f_2, ω = g, λ = 1: 1.8e-3, 1.6e-3, 1.8e-4), and the fraction of negative eigenvalues tends to 0.50. This fits the theory: the integrated density of states at 0 is 1/2 by symmetry, and 1/2 is not in Z + ωZ.

## 9. Second reading as a hostile referee: what I checked

- Where oddness of q enters: in φ_{j+q} − φ_j ∈ Z (3.1), in N = qb odd, hence d_0 = 0 (Lemma 1), and in 2Σk = q (Lemma 9). The numbers for q = 2 indicate that it cannot be dropped.
- Range of parameters: the hypotheses c ≤ 1 and qc ≤ 1 of 3.1 hold in 1(a) (qc < 0.33) and in 1(b) (q = 1, c ≤ 1, including λ = 1). They are used in Lemma 3 (u < 2 in the strip), in Lemma 5 (e^{qc} ≤ e), in (B) (e^{nc} ≤ e²b^{1/2}) and in (E). For f_2 the coupling c_y depends on y; this is harmless because Proposition 2 is used for one fixed y at a time and y' enters only through the frequency, with c_y kept fixed.
- "a.e. y" is enough in Statement 1, because L_{p/q} is an integral over y. No claim for all y is made in Section 3. (Section 7 gives all irrational y.)
- Lemma 5 is applied at the rational y', not at y. It needs only one fraction h/w close to qy' with w between κ_1n^{1/8} and n^{1/4}, and (A) provides it for n up to a power of log b. The constants 705 and 196 do not depend on y' or n.
- Two steps are needed in 3.5: y and y' can be compared only up to the scale (log b)/4, while the exceptional sets have to beat m = b² in the second step. This forces n_1 to be larger than (log b)^{16}; the exponent 20 is enough because 21/16 > 1.
- (E) uses only |tr| ≤ 2, not < 2, so the parabolic points at λ = 1 are covered.
- n_2 need not be a multiple of N = qb; this is why the remainder r appears in (E). n_0 and n_1 are multiples of q, as Lemma 7 requires.
- Lemma 6: the induction uses r_{j−1} ≥ ρ and 2μ^{−2} ≤ ρ/32, both consequences of ρμ ≥ 8; the exponents of the final product were recounted.
- Lemma 8: the case (g_0,g_{−1}) = 0 is treated; the constant in (6.2) is uniform in z, and this is what gives continuity. Irrationality of ω is used only through density of orbits.
- Lemma 9: no assumption on λ; the lift F_v is explicit, so no choice of homotopy is hidden. It would fail without f∘S = −f.
- Statement 2: the limit includes rational ω → 0; upper semicontinuity needs L_0(λ) = 0 also at λ = 1. Statement 3: F may be non-measurable and arbitrarily small.
- Published results used in the main proofs: Dirichlet's theorem, Borel–Cantelli, Weyl's equidistribution theorem for polynomials, Liouville's theorem for quadratic irrationals, Baire's theorem. Avila's theorems are used only in Section 7.

## 10. Verdicts

- 1(a): RECONSTRUCTED (true as stated; proved even for 0 < λ < 0.66/q).
- 1(b): RECONSTRUCTED (true as stated, for f_1 and f_2, including λ = 1).
- 2: RECONSTRUCTED (true as stated).
- 3: RECONSTRUCTED (true as stated).
- 4: RECONSTRUCTED (true as stated).
