<!-- Blind reconstruction for P218, Theorem A (small hopping), no hint. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-e6e18e3b-36a7-5eb2-b7fd-0da37c859fd1) that saw only
the statement, not our proof; sent in parts, last one 15:28 UTC, 22 December 2026, joined here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

Started: Tuesday 22 December 2026, 14:11 UTC (`date -u`). Final version: same day, 15:30 UTC.

## 0. The statement (word for word)

SETTING. |x| = |x_1|+...+|x_d| on Z^d, d >= 1, (Δu)_x = Σ_{|y-x|=1} u_y. The potential V = (V_x), x in Z^d, is a family of independent real random variables; V_x has a density bounded by D_0, and |V_x| <= V_*. Let p in {1,2,...}, λ in R, and
 (1)  i du_x/dt = ε(Δu)_x + V_x u_x + λ |u_x|^{2p} u_x ,  x in Z^d.
T = R/2πZ, and T^N (N = {1,2,...}) is the infinite torus with the product topology.

THEOREM A. There is ε_0 = ε_0(d,D_0,V_*) > 0 such that for 0 < |ε| <= ε_0, every λ in R and every p >= 1 the following holds for almost every V. There are distinct sites j_1, j_2, ... in Z^d, numbers ρ_i > 0, a vector ω in R^N with k·ω ≠ 0 for every finitely supported k in Z^N\{0}, and a continuous injective map U : T^N -> l^2(Z^d) such that
 (a) for every θ in T^N the function u(t) = U(θ + tω) is a solution of (1) in C^1(R; l^2). It is Bohr almost periodic, the closure of its orbit is U(T^N), and for every i its Fourier-Bohr coefficient lim_{T->∞} (1/T) ∫_0^T u_{j_i}(t) e^{iω_i t} dt is not zero. (So u is almost periodic with infinitely many rationally independent frequencies and not quasi-periodic.)
 (b) U(θ)_{j_i} = ρ_i^{1/2} (c_i e^{-iθ_i} + h_i(θ)) with 9/10 <= c_i <= 1 and |h_i| <= 1/100; |ω_i - V_{j_i}| <= |ε|; sup_θ Σ_x (1+|x|)^K |U(θ)_x|^2 < ∞ for every K.
 (c) sup_θ ||U(θ)|| can be made arbitrarily small.
 (d) For almost every V and every κ > 0 there are sites j_i, numbers ρ_i^0 > 0 and a set T_V in [1,2]^N of product Lebesgue measure >= 1-κ such that (a), (b) hold with these j_i and with ρ_i = τ_i ρ_i^0 for every τ in T_V.

## A. Verdicts and overview

**Verdicts.** (a)-(c): RECONSTRUCTED, for all p >= 1. (d): RECONSTRUCTED. The statement is true; sections 1-10 are a complete proof, section 11 is the hostile rereading.

p = 1 and general p are treated together, because p enters only in three places: the bound |P_0| <= |λ| r_0^{2p+2}/(p+1) in section 5 (n = 0), the remark 2p+2 >= 4 in 6.3 (the part of the nonlinearity outside Λ_n has no terms of degree <= 2), and the Lipschitz bound for u -> |u|^{2p}u on balls of l^2 in 9.4. For the case p = 1 read these three places with p = 1.

**Could it be false?** I looked for an obstruction first. (i) The linear spectrum is dense, so small divisors with infinitely many eigenvalues seem unavoidable: they are avoided, since step n uses only the eigenvalues of two finite matrices and the coupling to the rest is exponentially small. (ii) Near-degenerate eigenvalues (k = 0) would need a Minami/Wegner-type estimate: not needed, all k = 0 terms zz̄ are kept in the normal form. (iii) Infinitely many frequencies: at step n there are n frequencies and |k| <= K_n ~ 2^n log(1/μ_n), so the number of k is sub-exponential in log(1/μ_n), while the small divisor γ_n is a power of μ_n. (iv) The sites must depend on V: they are taken from finite deterministic lists, with a union bound over all choices. (v) λ is arbitrary: the amplitudes are chosen after λ. No obstruction remains.

**Idea.** One KAM step per added mode. After stage n there are n angles, and the Hamiltonian is ω·I+(H_nz)·z̄+P_n with |P_n| <= μ_nr_n^2 (sup norm on a complex domain of radius r_n), where H_n is the operator H = εΔ+V, changed only in a finite box. The parameters are t_i = V_{j_i}, i <= n; all other V_x are frozen. One KAM step with n frequencies makes the perturbation <= 4μ_n^{5/4+1/30}(r_n^+)^2, r_n^+ = μ_n^{1/3}r_n. Then a new mode is added: an (almost) eigenvector of H concentrated at a far site j_{n+1}, with an amplitude ρ_{n+1}^{1/2} ~ r_n^+/10. The sup norm of the perturbation does not grow when some variable z in its domain is written in action-angle form, so the cycle closes with μ_{n+1} = μ_n^{5/4}. The new mode does not feel the old ones (exact locality of P_n), and the amplitudes decrease super-exponentially, so the infinite composition converges on T^N.
The localization of H enters through the eigenfunction correlator Q_A (Lemma 2) in annuli and through "good sites" (Lemmas 3, 4), both proved here for small |ε|.

**Order of the choices.** d,D_0,V_* -> constants C, C_1, C_2, C_8, C_0, ε_0, b_0, s_0; then ε; then δ_* (probability), κ_* (size); then L; then (with λ, p) r_0; then all other numbers are determined by the formulas in section 3.

**Standard facts used without proof:** spectral theorem, Rellich's theorem for one-parameter analytic families of Hermitian matrices, Takagi's factorization, Cauchy estimates for analytic maps between Banach spaces, analytic dependence of ODE solutions on data, Hamiltonian flows are canonical, Weyl equidistribution on compact groups, Fubini, Borel-Cantelli. No KAM theorem and no localization theorem is quoted.

## 1. Conventions

|x| is the l^1-norm on Z^d, |k| = Σ|k_i| for k ∈ Z^n, x~y means |x-y| = 1, N(j) = {y : y~j}.
Λ_l = {|x| <= l}, Λ(j,s) = {x : |x-j| <= s}; |Λ_l| <= (2l+1)^d. H = εΔ+V, H_A = restriction of H to l^2(A) (Dirichlet).
a·b = Σ a_x b_x is the BILINEAR pairing (no conjugation), <a,b> = Σ conj(a_x) b_x. ||.|| = l^2-norm or operator norm, ||.||_2 = Hilbert-Schmidt norm, M^T = transpose. Always |ε| <= 1. "C" = constant depending only on d, D_0, V_*. 𝔼, P = expectation, probability; E, E_0, E' are energies (spectral parameters); e = 2.718... only.
Exceptional null sets of V are discarded without comment (e.g.: for finite A the spectrum of H_A is simple for a.e. V, because the discriminant is a polynomial in V which is not identically 0; a given E is a.s. not an eigenvalue of H_A).

## 2. Three linear lemmas (self-contained)

**Lemma 1.** Let C_1 = 2(2D_0)^{1/2} and assume 2d C_1 |ε|^{1/2} <= e^{-2}. For all finite A ⊂ Z^d, x,y ∈ A, E ∈ R, with G_A(E) = (H_A-E)^{-1}:  𝔼|G_A(x,y;E)|^{1/2} <= C_1 e^{-2|x-y|}.

Proof. For a density g <= D_0 and α ∈ R: ∫|v-α|^{-1/2} g(v)dv <= 2D_0∫_0^{1/(2D_0)} v^{-1/2}dv = C_1. Put K = A\{x}. Schur: G_A(x,x) = (V_x - E - ε^2 Σ_{w,w'∈N(x)∩A} G_K(w,w'))^{-1}, G_K does not depend on V_x; hence 𝔼(|G_A(x,x)|^{1/2} | V_K) <= C_1. For y ≠ x: G_A(x,y) = -ε G_A(x,x) Σ_{w∈N(x)∩A} G_K(w,y). Hence 𝔼|G_A(x,y)|^{1/2} <= |ε|^{1/2} C_1 Σ_w 𝔼|G_K(w,y)|^{1/2}, and by induction on |A| this is <= |ε|^{1/2}C_1·2d·C_1 e^{-2(|x-y|-1)} <= C_1 e^{-2|x-y|}. ∎

**Lemma 2.** Let ψ_a be the orthonormal real eigenvectors of H_A and Q_A(x,y) = Σ_a |ψ_a(x)||ψ_a(y)| (<= 1). Under the assumption of Lemma 1, for all finite A:  𝔼 Q_A(x,y) <= C_2 e^{-2|x-y|}, C_2 = C_2(d,D_0,V_*) >= 1.
(So |f(H_A)(x,y)| <= sup_{spec H_A}|f| · Q_A(x,y) for every function f.)

Proof. x = y is trivial. Let x ≠ y and R(x,y) = Σ_a |ψ_a(x)|^{3/2}|ψ_a(y)|^{1/2}. By Cauchy-Schwarz Q_A(x,y) <= R(x,y)^{1/2}R(y,x)^{1/2}; so it is enough to bound 𝔼 R(x,y). Put K = A\{x}, b = 1_{N(x)∩K}, and for E ∉ spec H_K
 (2.1) w(E) = ε(E-H_K)^{-1}b ∈ R^K, v(E) = E - ε b·w(E), v'(E) = 1 + ε^2 b·(E-H_K)^{-2}b = 1+||w(E)||^2.
Then (1,w(E)) solves the eigenvalue equation of H_A with eigenvalue E iff V_x = v(E). For a.e. V_x all eigenvectors with ψ_a(x) ≠ 0 are of this form (if E_a ∈ spec H_K with eigenvector χ and ψ_a(x) ≠ 0 then b·χ = 0 for all such χ, w extends to E_a, and V_x = v(E_a) is one of finitely many values). So R(x,y) = Σ_{E: v(E)=V_x} |w_y(E)|^{1/2}/v'(E), and the substitution v = v(E) (a C^1 diffeomorphism on each component of R \ spec H_K) gives, g_x = density of V_x,
 𝔼(R(x,y)|V_K) = ∫ g_x(v(E)) |w_y(E)|^{1/2} dE.
Now G_A(x,x;E) = (V_x - v(E))^{-1} and G_A(y,x;E) = w_y(E)G_A(x,x;E). If |v(E)| <= V_* then |w_y(E)|^{1/2} = |V_x-v(E)|^{1/2}|G_A(y,x;E)|^{1/2} <= (2V_*)^{1/2}|G_A(y,x;E)|^{1/2} for a.e. V_x ∈ [-V_*,V_*]; w_y(E) does not depend on V_x, so we may average the right side over V_x. Moreover |v(E)| <= V_* forces |E| <= V_*+2d. Hence 𝔼 R(x,y) <= D_0(2V_*)^{1/2}∫_{|E|<=V_*+2d} 𝔼|G_A(y,x;E)|^{1/2}dE <= D_0(2V_*)^{1/2}·2(V_*+2d)·C_1e^{-2|x-y|}. ∎

**Good sites.** Fix a := 1/(40d). Let j ∈ Z^d, s >= 1, 0 < b < 1, K = Λ(j,s)\{j}, and let w(E), v(E) be given by (2.1) with A = Λ(j,s), x = j (so b there = 1_{N(j)}). The site j is called (s,b)-GOOD for V if
 (G1) Q_K(x,y) <= e^{-s} for all x with |x-j| = s and all y ∈ N(j);
 (G2) there is E_0 ∈ R with v(E_0) = V_j, dist(E_0, spec H_K) >= 4b, ||w(E_0)|| <= a.
This is an event which depends only on V restricted to Λ(j,s).

**Lemma 3.** There are ε_0, b_0 > 0 and s_0 depending only on d,D_0,V_* such that for |ε| <= ε_0, s >= s_0, b <= b_0(2s+1)^{-d}: P(j is (s,b)-good) >= 1/2.

Proof. By Lemma 2, P(G1 fails) <= (2s+1)^d·2d·C_2 e^{-2(s-1)}e^{s} <= 1/4 for s >= s_0. For fixed E, w(E) = -εG_K(E)1_{N(j)}, so ||w(E)|| <= |ε|Σ_{x∈K,y∈N(j)}|G_K(x,y;E)|, and by Lemma 1 𝔼||w(E)||^{1/2} <= C|ε|^{1/2} and P(||w(E)|| > a) <= C|ε|^{1/2}. Let 𝒜 = {E ∈ [-V_*-1,V_*+1] : dist(E,spec H_K) >= 4b, ||w(E)|| <= a} (random, depends on V_K only). By Fubini 𝔼|[-V_*-1,V_*+1] \ 𝒜| <= C|ε|^{1/2} + 8b(2s+1)^d. The map v is injective on 𝒜: if E ≠ E' ∈ 𝒜 and v(E) = v(E') =: t, then (1,w(E)), (1,w(E')) are eigenvectors of the symmetric matrix H_{Λ(j,s)} with V_j = t for different eigenvalues, so 0 = 1+w(E)·w(E') >= 1-a^2, a contradiction. As v' >= 1, |v(𝒜)| >= |𝒜|. As |v(E)-E| <= |ε|(2d)^{1/2}a <= |ε|, v(𝒜) ⊂ [-V_*-1-|ε|, V_*+1+|ε|]. Hence |[-V_*,V_*] \ v(𝒜)| <= 2|ε| + |[-V_*-1,V_*+1] \ 𝒜|. V_j is independent of V_K with density <= D_0, so P(G2 fails) <= D_0(2|ε| + C|ε|^{1/2} + 8b(2s+1)^d) <= 1/4 if ε_0, b_0 are small. ∎

From now on 0 < |ε| <= ε_0 with ε_0 so small that Lemmas 1-3 hold. ε_0 depends on d, D_0, V_* only.

**Lemma 4 (analytic continuation in t = V_j).** Let j be (s,b)-good for V, t_0 = V_j. Keep V_K and let V_j = t be complex, |t-t_0| < b. Then there is exactly one E = 𝔢(t) ∈ C \ spec H_K with v(E) = t and ||w(E)|| <= 2a. Moreover:
 (i) 𝔢 is analytic, real for real t, |𝔢'(t)-1| <= 1/300, |𝔢(t)-t| <= |ε|/10; |w(𝔢(t))_x| <= d b^{-1}e^{-s} for |x-j| = s.
 (ii) Put w = w(𝔢(t)), c = (1+w·w)^{-1/2}, w̃ = cw, and on C^{Λ(j,s)} = C ⊕ C^K
   S(t) = [ c , -w̃^T ; w̃ , 1 - w̃w̃^T/(1+c) ].
 Then S^T S = S S^T = 1, S^T H_{Λ(j,s)}(t) S = 𝔢(t) ⊕ H''(t) with H''(t) symmetric on C^K, S δ_j = (c,w̃), ||S(t)-1|| <= 1/10. S is analytic in t; for real t it is a real orthogonal matrix, and 99/100 <= c <= 1, ||w̃||^2 = 1-c^2 <= 1/400.

Proof. Let |E-E_0| <= 2b. For every eigenvalue e of H_K |E-e| >= |E_0-e|-2b >= |E_0-e|/2, so ||w(E)|| <= 2||w(E_0)|| <= 2a and |v'(E)-1| = |w(E)·w(E)| <= 4a^2 <= 1/400. Hence E -> E-(v(E)-t) is a contraction of the closed disc |E-E_0| <= 2b into itself: existence and analyticity (implicit function theorem). Uniqueness: two solutions E ≠ E' would give eigenvectors (1,w),(1,w') of the complex symmetric matrix H_{Λ(j,s)}(t), so 1+w·w' = 0, but |w·w'| <= 4a^2 < 1. |𝔢(t)-t| = |ε b·w| <= |ε|(2d)^{1/2}2a <= |ε|/10. Since dist(𝔢(t),spec H_K) >= 2b and by (G1), |w_x| <= |ε|Σ_{y∈N(j)} Q_K(x,y)/(2b) <= d b^{-1}e^{-s} for |x-j| = s.
(ii) c^2+w̃·w̃ = 1. First column · other columns: -cw̃^T + w̃^T(1 - (1-c^2)/(1+c)) = 0. Lower right block of S^TS: w̃w̃^T + 1 - 2w̃w̃^T/(1+c) + (1-c^2)w̃w̃^T/(1+c)^2 = 1. (c,w̃) is an eigenvector with eigenvalue 𝔢(t), so S^T H S δ_j = 𝔢 δ_j, and S^THS is symmetric. |w·w| <= 1/400 and ||w|| <= 1/20 give |c-1| <= 1/700, ||w̃|| <= 0.051, ||S-1|| <= |c-1|+||w̃||+||w̃||^2 <= 1/10. For real t: ||w̃||^2 = 1-c^2 = ||w||^2/(1+||w||^2) <= 1/400. ∎

## 3. Parameters (all deterministic, none depends on V or τ)

Given: p, λ, ε (0<|ε|<=ε_0), δ_* ∈ (0,1) (admitted probability of failure), κ_* ∈ (0,1] (bound for the size of the solution). L >= L_0(d,D_0,V_*,ε,δ_*) is a large number (it does NOT depend on λ, p). For n >= 1:

 μ_n = exp(-L(5/4)^n), so μ_{n+1} = μ_n^{5/4}, and μ_1 <= |ε|/10;  δ_n = 2^{-n-4}; σ_1 = 1, σ_{n+1} = σ_n-3δ_n (so 1/2 <= σ_n <= 1); η_n = μ_n^{1/3};
 K_n = ⌈δ_n^{-1}log(1/μ_n)⌉;  s_n = ⌈2log(1/μ_n)⌉;  b_n = b_0(2s_n+1)^{-d};
 γ_n = μ_n^{1/50} (small divisors);  g_n = μ_n^{-1/1000};  β_1 = b_1, β_{n+1} = γ_n μ_n^{1/500} = μ_n^{11/500} (radii in parameter space);
 M_n = n+4+⌈log_2(1/δ_*)⌉ (number of candidates for the n-th site);
 l_0^+ = 0, l_n = l_{n-1}^+ + 1 + 2M_n(s_n+2), l_n^+ = l_n+s_n;  Λ_n = {|x|<=l_n}, Λ_n^+ = {|x|<=l_n^+}, A_n = Λ_n^+ \ Λ_n;
 𝒞_n = { (l_{n-1}^+ + 1 + (2i-1)(s_n+2), 0,...,0) : i = 1,...,M_n } ⊂ Z^d (candidates for j_n).
 r_0 ∈ (0,κ_*] with |λ| r_0^{2p} <= 10^{-4}μ_1; r_0^+ = r_0; and for n >= 1: ρ_n^0 = (r_{n-1}^+)^2/100, r_n = r_{n-1}^+/50, r_n^+ = η_n r_n. For τ ∈ [1,2]^N: ρ_n = τ_nρ_n^0.

The boxes Λ(j,s_n+1), j ∈ 𝒞_n, are pairwise disjoint, contained in Λ_n and disjoint from {|x| <= l_{n-1}^+ +1}. Note r_n^2 = ρ_n^0/25.

Sub-exponential factors. Let Z_n = exp( C_0(n+1)(n+log L+log(2+log_2(1/δ_*))) ). If C_0 = C_0(d,D_0,V_*) is large, then each of the numbers 10^6, all constants C below, n, K_n^{10}, (2K_n+1)^n, (3/δ_n)^n, s_n^{10d}, b_n^{-1}, |Λ_n^+|^{10}, M_1M_2···M_n is <= Z_n [K_n <= 2^{2n+5}L, s_n <= 1+2L(5/4)^n, l_n^+ <= C n M_n L (5/4)^n, M_1···M_n <= (n+5+log_2(1/δ_*))^n], and
 (3.1) Z_n^{10} <= μ_n^{-1/10000} for all n >= 1, if L >= L_0,
because (n+1)(n+x)(4/5)^n <= C(1+x) for all n and x = log L + log(2+log_2(1/δ_*)). So a product of at most ten such factors is always beaten by the tiny power μ_n^{1/10000}. "By (3.1)" refers to this. L_0 is also so large that s_1 >= s_0 (Lemma 3), μ_1 <= |ε|/10 and the sum of probabilities in section 8 is <= δ_*. By (3.1) β_{n+1} <= b_{n+1} and β_{n+1} <= β_n/2 for all n >= 1.

## 4. Hamiltonian formalism and the inductive statement

For a finite set J ⊂ Z^d with n elements use variables y = (θ,I,z,z̄) ∈ (C/2πZ)^n × C^n × l^2(Z^d\J) × l^2(Z^d\J), z and z̄ independent; "real points": θ, I real, z̄ = conj z. (n = 0: only z,z̄.)
 D(σ,r) = { |Im θ_i| < σ, |I_i| < r^2 (all i), ||z|| < r, ||z̄|| < r }.
Vector field of a function G: θ' = G_I, I' = -G_θ, z' = -iG_{z̄}, z̄' = iG_z. {G,F} := derivative of G along X_F = G_θ·F_I - G_I·F_θ - iG_z·F_{z̄} + iG_{z̄}·F_z.
|G|_{σ,r} := sup of |G| over D(σ,r) and over the parameter set in question. G is "real" if it takes conjugate values at conjugate points (also with respect to parameters t), "gauge invariant" if G(θ+α(1,..,1),I,e^{-iα}z,e^{iα}z̄) = G for α ∈ R.
Equation (1) is, at real points, u' = -i∂_{ū}𝓗 for
 𝓗(u,ū) = (Hu)·ū + P_0(u,ū),  P_0 = (λ/(p+1)) Σ_x (u_xū_x)^{p+1}.
A map Ψ is called canonical if DΨ X_{G∘Ψ} = X_G∘Ψ for all analytic G. Examples: (α) z = Sζ, z̄ = Sζ̄ with S^TS = SS^T = 1 (S may be complex); (β) q = (ρ+I)^{1/2}e^{-iθ}, q̄ = (ρ+I)^{1/2}e^{iθ}, |I|<ρ, replacing one pair (q,q̄) with q' = -iG_{q̄}, q̄' = iG_q [check: θ' = (qG_q+q̄G_{q̄})/(2qq̄) = G_I, I' = (qq̄)' = iqG_q-iq̄G_{q̄} = -G_θ]; (γ) time-one maps of Hamiltonian flows.

**Inductive statement 𝒮(n), n >= 1.** Fixed: τ, a deterministic choice 𝐣 = (j_1,...,j_n) ∈ 𝒞_1×...×𝒞_n, J_n = {j_1,..,j_n}, and V' = (V_x)_{x∉J_n} ("frozen"). The variables are t = (t_1,..,t_n) = (V_{j_1},...,V_{j_n}). There is a set 𝒢_n ⊂ [-V_*,V_*]^n (it depends on V',𝐣,τ and may be empty) such that with
 𝒪_n = {t ∈ C^n : max_i|t_i-t_i^0| < β_n for some t^0 ∈ 𝒢_n}, H(t) = εΔ + (t,V'):
 (A1) For t ∈ 𝒢_n every j_i is (s_i,b_i)-good for the potential (t,V'). So Lemma 4 gives 𝔢_i(t_i), S_i(t_i), c_i(t_i), w̃_i(t_i) on 𝒪_n (β_n <= b_i). S_i is extended by 1 outside Λ(j_i,s_i); Ŝ_n = S_1S_2···S_n (commuting factors, because the boxes are disjoint).
 (A2) There are ν^{(m)}: 𝒪_m -> C^m and matrices W^{(m)} on 𝒪_m, 1 <= m < n, analytic, real resp. Hermitian for real t, functions of (t_1,..,t_m) only, with Σ_i|ν_i^{(m)}| <= μ_m, ||W^{(m)}|| <= μ_m, W^{(m)}(x,y) = 0 unless x,y ∈ Λ_m\J_m, and we put
   ω_i^{(n)}(t) = 𝔢_i(t_i) + Σ_{m=i}^{n-1} ν_i^{(m)}(t_1..t_m),
   H_n(t) = 1_{Z^d\J_n} Ŝ_n^T H(t) Ŝ_n 1_{Z^d\J_n} + Σ_{m=1}^{n-1} W^{(m)}(t_1..t_m)  (operator on l^2(Z^d\J_n)).
   Consequently H_n(x,y) = H(x,y) unless both x,y ∈ Λ_n.
 (A3) There is an analytic function P_n on D(σ_n,r_n)×𝒪_n, real, gauge invariant, |P_n|_{σ_n,r_n} <= μ_n r_n^2, with the locality property
   P_n = P_n^{in}(θ,I,(z_x,z̄_x)_{x∈Λ_n\J_n}) + (λ/(p+1)) Σ_{x∉Λ_n}(z_xz̄_x)^{p+1}.
 (A4) There is an analytic map Ψ_n: D(σ_n,r_n)×𝒪_n -> {||u||<r_0, ||ū||<r_0}, canonical for each t, mapping real points to real points for real t, with 𝓗∘Ψ_n = const(t) + ω^{(n)}(t)·I + (H_n(t)z)·z̄ + P_n.

The induction 𝒮(n) -> 𝒮(n+1) consists of a KAM step with n frequencies (section 6) followed by the addition of the mode j_{n+1} (section 5).

## 5. Adding a mode

Let n >= 0. For n >= 1 suppose that after the KAM step we have on D(σ_{n+1},r_n^+), for t in the β_{n+1}-neighbourhood of a set 𝒢_n^+ ⊂ 𝒢_n, the Hamiltonian ω^+·I + (H_n^+z)·z̄ + P_n^+ with ω^+ = ω^{(n)}+ν^{(n)}, H_n^+ = H_n+W^{(n)} (ν^{(n)}, W^{(n)} as in (A2)), and
 (5.1) |P_n^+| <= (1/5000)μ_{n+1}(r_n^+)^2, P_n^+ real, gauge invariant, P_n^+ = P_n^{+,in}(θ,I,(z_x,z̄_x)_{|x|<=l_n^+ +1}) + (λ/(p+1))Σ_{|x|>l_n^+ +1}(z_xz̄_x)^{p+1}.
For n = 0 this holds for 𝓗 itself (no θ,I; H_0^+ = H; P_0^+ = P_0) since |P_0| <= (|λ|/(p+1))(||z|| ||z̄||)^{p+1} <= (1/2)10^{-4}μ_1r_0^2.

Let j = j_{n+1} ∈ 𝒞_{n+1} be (s,b)-good, s = s_{n+1}, b = b_{n+1}, t_{n+1}^0 = V_j; |t_{n+1}-t^0_{n+1}| < β_{n+1} <= b_{n+1}; S = S_{n+1}(t_{n+1}). Define T_{n+1}: (θ,θ_{n+1},I,I_{n+1},z',z̄') -> (θ,I,z,z̄),
 z = S(qδ_j+z'), z̄ = S(q̄δ_j+z̄'), q = (ρ_{n+1}+I_{n+1})^{1/2}e^{-iθ_{n+1}}, q̄ = (ρ_{n+1}+I_{n+1})^{1/2}e^{iθ_{n+1}}, z',z̄' ∈ l^2(Z^d\J_{n+1}).
On D(σ_{n+1},r_{n+1}): |q|,|q̄| <= (2ρ^0_{n+1}+r_{n+1}^2)^{1/2}e = (0.02+0.0004)^{1/2} e r_n^+ <= 0.39 r_n^+, so ||z||,||z̄|| <= 1.1(0.39+0.02)r_n^+ < r_n^+. So T_{n+1} maps D(σ_{n+1},r_{n+1}) into D(σ_{n+1},r_n^+); it is canonical by (α),(β).
S^TH_n^+S: on l^2(Λ(j,s)) it is 𝔢_{n+1} ⊕ H'' (Lemma 4; W^{(m)} and Ŝ_n do not touch this box); the entries between j and y ∉ Λ(j,s) are εψ^∂(y), ψ^∂(y) = Σ_{x∈Λ(j,s),x~y}(Sδ_j)(x), non-zero only for |y-j| = s+1. By Lemma 4(i) and e^{-s} <= μ_{n+1}^2, (3.1):
 (5.2) ||ψ^∂|| <= 2d(2s+1)^d·1.01·d b^{-1}e^{-s} <= μ_{n+1}/100.
Therefore in the new variables the Hamiltonian is const + ω^+·I + 𝔢_{n+1}(t_{n+1})I_{n+1} + (H_{n+1}z')·z̄' + P_{n+1} with H_{n+1} exactly as in (A2) for n+1, and P_{n+1} = P_n^+∘T_{n+1} + εΣ_{|y-j|=s+1}ψ^∂(y)(q z̄'_y+q̄z'_y). Since (r_n^+)^2 = 2500r_{n+1}^2,
 |P_{n+1}| <= (2500/5000)μ_{n+1}r_{n+1}^2 + 2·0.39r_n^+·(μ_{n+1}/100)·r_{n+1} <= (0.5+0.4)μ_{n+1}r_{n+1}^2 <= μ_{n+1}r_{n+1}^2.
Reality, gauge invariance and locality (with Λ_{n+1} ⊃ {|x|<=l_n^+ +1} ∪ Λ(j,s+1)) are clear. With Ψ_{n+1} = Ψ_n∘Φ_n∘T_{n+1} (Φ_n = KAM transformation; Ψ_1 = T_1) and
 (5.3) 𝒢_{n+1} = {(t,t_{n+1}) : t ∈ 𝒢_n^+, t_{n+1} ∈ [-V_*,V_*], j_{n+1} is (s_{n+1},b_{n+1})-good if V_{j_{n+1}} = t_{n+1}} (𝒢_1 = {t_1 ∈ [-V_*,V_*] : j_1 is (s_1,b_1)-good if V_{j_1} = t_1})
we obtain 𝒮(1) (from n = 0) and 𝒮(n+1). Note that 𝒢_n^+ (see section 6) will depend only on V_x, x ∈ Λ_n^+, so it does not involve t_{n+1}.

## 6. The KAM step (n >= 1)

𝒮(n) is given. We drop the index n: μ,r,σ,δ,η,γ,g,K,Λ,Λ^+,A,J mean μ_n,r_n,...; l = l_n, l^+ = l_n^+; N = ω·I+(H_nz)·z̄, P = P_n. "e" is always 2.718... Let B = Λ^+\J (finite) and H^+(t) = 1_BH_n(t)1_B. Recall: H_n(x,y) = H(x,y) if x or y is outside Λ, and dist(J,Z^d\Λ) > 1.

**6.1 Conditions.**
 (FM_n) Q_A(x,y) <= g e^{-|x-y|} for all x,y ∈ A (a condition on V_x, x ∈ A_n, only; it does not involve t).
 (SD_n) at t^0 ∈ 𝒢_n: for all k ∈ Z^n with 0<|k|<=K, all E ∈ spec H^+(t^0) ∪ spec H_A, all E' ∈ spec H^+(t^0):
   |k·ω| >= γ, |k·ω-E| >= γ, |k·ω+E-E'| >= γ, |k·ω-E-E'| >= γ  (ω = ω^{(n)}(t^0)).
 𝒢_n^+ := {t^0 ∈ 𝒢_n : (SD_n) holds at t^0} if (FM_n) holds, and := ∅ otherwise. Only V_x with x ∈ Λ_n^+ are involved.
From now on t^0 ∈ 𝒢_n^+, t ∈ C^n, max|t_i-t_i^0| < β_{n+1}. Note β_{n+1} <= β_m/2 <= b_m/2 for m <= n.

**6.2 Variation with t.** By (5.3) (t_1^0,..,t_m^0) ∈ 𝒢_m for m <= n. Cauchy's estimate on 𝒪_m and Lemma 4 give at distance <= β_m/2 from 𝒢_m: |𝔢_i'| <= 1.01, ||∂S_i|| <= 2.2/b_i, Σ_l|∂_{t_i}ν_l^{(m)}| <= 2μ_m/β_m, ||∂_{t_i}W^{(m)}|| <= 2μ_m/β_m, and Σ_m 2mμ_m/β_m <= 1/1000. Hence |ω(t)-ω(t^0)|_∞ <= 2β_{n+1}, ||H_n(t)-H_n(t^0)|| <= C n b_n^{-1}β_{n+1}, and with C_8 := Σ_{z∈Z^d}e^{-|z|/2}, by (3.1) and β_{n+1} = γμ^{1/500}, g = μ^{-1/1000}:
 (6.1) K|ω(t)-ω(t^0)|_∞ + 2||H_n(t)-H_n(t^0)|| <= Z_n^4β_{n+1} <= γ/(4C_8g).

**6.3 Low order part.** For y = (θ,I,z,z̄) ∈ D(σ,r), ζ -> P(θ,ζ^2I,ζz,ζz̄) = Σ_m ζ^mP^{(m)}(y) is analytic in |ζ|<1, so |P^{(m)}|_{σ,r} <= μr^2. P^{low} := P^{(0)}+P^{(1)}+P^{(2)}, P^{high} := P-P^{low}. By homogeneity
 (6.2) |P^{high}|_{σ,2ηr} <= Σ_{m>=3}(2η)^mμr^2 <= 16η^3μr^2.
P^{low} = a + α·I + f·z + f'·z̄ + (Yz)·z + (Xz)·z̄ + (Y'z̄)·z̄ with coefficients depending on θ (and t), Y,Y' symmetric. Because 2p+2 >= 4 and by locality, f,f',X,Y,Y' live on Λ\J. Cauchy's estimate (scaling I, z, z̄ separately; ||Y|| = sup_{||z||=1}|(Yz)·z| for symmetric Y by Takagi's factorization) gives for |Im θ|<σ
 (6.3) |a| <= μr^2, Σ_i|α_i| <= μ, ||f||,||f'|| <= μr, ||X||,||Y||,||Y'|| <= μ;
the k-th Fourier coefficients (index k) obey the same bounds times e^{-σ|k|}. Gauge invariance: a_k,α_k,X_k ≠ 0 only if Σk_i = 0; f_k only if Σk_i = 1; f'_k: -1; Y_k: 2; Y'_k: -2. Let R = Σ_{|k|<=K}(P^{low})_k e^{ik·θ}. Its part with k = 0 is therefore
 [R] = a_0+α_0·I+(X_0z)·z̄, and we define ν^{(n)} := α_0, W^{(n)} := X_0.
These are analytic on all of 𝒪_n, |α_0|_1 <= μ, ||X_0|| <= μ, and real / Hermitian for real t since P is real. This is (A2) for m = n. (No non-resonance condition is needed for k = 0: the term (X_0z)·z̄ stays in the normal form.)

**6.4 Homological equation.** With N as above {N,F} = -ω·F_θ - i(H_n^Tz̄)·F_{z̄} + i(H_nz)·F_z. Let F = Σ_{0<|k|<=K}e^{ik·θ}(a_k^F+α_k^F·I+f_k^F·z+f'^F_k·z̄+(Y_k^Fz)·z+(X_k^Fz)·z̄+(Y'^F_kz̄)·z̄), with z-coefficients supported in B, solve
 i(k·ω)a_k^F = a_k,  i(k·ω)α_k^F = α_k,  i(k·ω-H^{+T})f_k^F = f_k,  i(k·ω+H^+)f'^F_k = f'_k,
 i(k·ω X^F+H^+X^F-X^FH^+) = X_k,  i(k·ω Y^F-H^{+T}Y^F-Y^FH^+) = Y_k,  i(k·ω Y'^F+H^+Y'^F+Y'^FH^{+T}) = Y'_k.
(H_nz)_x for x ∈ B is (H^+z_B)_x + εΣ_{y∉Λ^+,y~x}z_y, and similarly for H_n^Tz̄. Hence
 (6.4) {N,F}+R = [R]+E^∂,  E^∂ = iε Σ_{|x|=l^+,|y|=l^+ +1,x~y}( z_yF_{z_x} - z̄_yF_{z̄_x} ).
At t = t^0 the matrix H^+ is Hermitian, H^{+T} = conj H^+ has the same spectrum, and the seven linear operators (on C, C^n, l^2(B), and on B×B-matrices with the Hilbert-Schmidt norm) are i times self-adjoint operators whose eigenvalues are, up to sign and k->-k, the numbers in (SD_n). So their inverses are bounded by 1/γ, and by (6.1) (Neumann series) by 2/γ at t. The solutions are unique and analytic in t; F is real and gauge invariant because N and R are. X_k is supported on Λ×Λ, so ||X_k||_2 <= |Λ|^{1/2}||X_k||. Thus ||X_k^F||_2 <= (2/γ)|Λ|^{1/2}μe^{-σ|k|}, etc., and since Σ_{k∈Z^n}e^{-δ|k|} <= (3/δ)^n,
 (6.5) |F|_{σ-δ,r} <= Γ_1μr^2,  Σ_i|F_{I_i}| <= Γ_1μ on D(σ-δ,r),  Γ_1 := 14γ^{-1}|Λ|^{1/2}(3/δ)^n <= μ^{-1/45}.

**6.5 Tails of F.** Claim: let ϑ := 8dC_8gγ^{-1}μ. For |x| = l^+: |f_k^F(x)| <= ϑ||f_k^F||, |f'^F_k(x)| <= ϑ||f'^F_k||, and the row x and the column x of X_k^F, Y_k^F, Y'^F_k have l^2-norm <= ϑ·(Hilbert-Schmidt norm of the matrix).
Proof for the rows of X = X_k^F. For x ∈ A the row x of X_k vanishes and H_n(x,·) = H(x,·). So X_A := X|_{A×B} satisfies ℬ(t)X_A = -G, where ℬ(t)Y = k·ω(t)Y+H_AY-YH^+(t) and G(x,·) = ε1[|x|=l+1]Σ_{x'∈Λ,x'~x}X(x',·). On A×B-matrices use |||Y||| = sup_{x∈A}e^{(|x|-l)/2}||Y(x,·)||.
 - Inverse at t^0. Let H_Aψ_a = E_aψ_a, H^+φ_β = E'_βφ_β be orthonormal eigenbases (ψ_a real). For Z = ℬ(t^0)^{-1}Y we have (Zφ_β)(x) = Σ_{x'∈A}𝒦_β(x,x')(Yφ_β)(x') with 𝒦_β(x,x') = Σ_aψ_a(x)ψ_a(x')/(k·ω+E_a-E'_β), and |𝒦_β(x,x')| <= γ^{-1}Q_A(x,x') for all β by (SD_n). Since ||Z(x,·)|| is the l^2-norm of β -> (Zφ_β)(x), Minkowski's inequality gives ||Z(x,·)|| <= Σ_{x'}γ^{-1}Q_A(x,x')||Y(x',·)||. By (FM_n): |||ℬ(t^0)^{-1}||| <= γ^{-1}g sup_xΣ_{x'}e^{-|x-x'|}e^{(|x|-|x'|)/2} <= C_8gγ^{-1}. (No factor |B| or |A| appears: this is where the correlator is used.)
 - Inverse at t. H_A does not depend on t. ℬ(t)-ℬ(t^0) acts on rows by a scalar and by right multiplication with a matrix, so its |||·|||-norm is <= γ/(4C_8g) by (6.1), and |||ℬ(t)^{-1}||| <= 2C_8gγ^{-1}.
 - |||G||| <= e^{1/2}·2d·||X||_2, and for |x| = l^+ = l+s_n the weight is e^{s_n/2} >= 1/μ. So ||X(x,·)|| <= μ·2C_8gγ^{-1}·2de^{1/2}||X||_2 <= ϑ||X||_2.
Columns, and Y^F, Y'^F: the same argument (H_A is real symmetric; the denominators are ±(k·ω±E_a±E'_β), all covered by (SD_n) for k and -k). For f^F: (k·ω-H_A)f^F|_A = ε1[|x|=l+1]Σ_{x'∈Λ,x'~x}f^F(x'), and |(k·ω(t)-H_A)^{-1}(x,x')| <= (2/γ)Q_A(x,x'); same conclusion; f'^F likewise. ∎
Consequently |F_{z_x}|,|F_{z̄_x}| <= ϑΓ_1μr on D(σ-δ,r) for |x| = l^+, and
 (6.6) |E^∂|_{σ-δ,r} <= 4d|Λ^+|ϑΓ_1μr^2 <= μ^{2-1/20}r^2   (1/1000+1/50+1/45 < 1/20).

**6.6 The flow.** On D(σ-2δ,r/2), by (6.5) and Cauchy: |F_{θ_i}| <= Γ_1μr^2/δ, Σ|F_{I_i}| <= Γ_1μ, ||F_z||,||F_{z̄}|| <= 2Γ_1μr. Since Γ_1μ <= δη^2 (η = μ^{1/3}), an orbit starting in D(σ-3δ,ηr) changes θ_i by at most Γ_1μ <= δ, I_i by at most Γ_1μr^2/δ <= η^2r^2 and z, z̄ by at most 2Γ_1μr <= ηr as long as it stays in D(σ-2δ,2ηr) ⊂ D(σ-2δ,r/2); so the flow Φ^s of F, 0<=s<=1, maps D(σ-3δ,ηr) into D(σ-2δ,2ηr), with
 (6.7) |θ∘Φ^s-θ|_∞ <= Γ_1μ <= η^2.
Φ := Φ^1. F depends only on θ,I,z_B,z̄_B, so Φ^s does not change z_x, z̄_x for x ∉ Λ^+ and does not depend on them (the flow is an ODE in finitely many variables).

**6.7 The new perturbation.** N∘Φ = N+∫_0^1{N,F}∘Φ^sds and (6.4) give (N+P)∘Φ = N+[R]+P^+ with
 P^+ = ∫_0^1([R]∘Φ^s-[R])ds + ∫_0^1(R∘Φ-R∘Φ^s)ds + ∫_0^1E^∂∘Φ^sds + (P-R)∘Φ.
Estimate on D(σ-3δ,ηr) = D(σ_{n+1},r_n^+): with Γ_2 := 7(3/δ)^n, (6.3) gives |R|_{σ-δ,r} <= Γ_2μr^2, Σ|R_{I_i}| <= Γ_2μ, the same for [R]. By Cauchy, on D(σ-2δ,r/2)
 |{R,F}| <= (Γ_2μr^2/δ)Γ_1μ + Γ_2μ(Γ_1μr^2/δ) + 2(2Γ_2μr)(2Γ_1μr) <= 10δ^{-1}Γ_1Γ_2μ^2r^2;
so the first two integrals are together <= 20δ^{-1}Γ_1Γ_2μ^2r^2 <= μ^{2-1/40}r^2. The third is <= μ^{2-1/20}r^2. On D(σ-2δ,2ηr): |P^{low}-R| <= 7μr^2Σ_{|k|>K}e^{-2δ|k|} <= Γ_2e^{-δK}μr^2 <= Γ_2μ^2r^2, and |P^{high}| <= 16η^3μr^2 = 16μ^2r^2. Altogether
 |P^+| <= 4μ^{2-1/20}r^2 = 4μ^{2-1/20-2/3}(r_n^+)^2 = 4μ^{1/30}·μ^{5/4}(r_n^+)^2 <= (1/5000)μ_{n+1}(r_n^+)^2.
P^+ is real, gauge invariant, and by 6.6 and (6.4) it has the locality required in (5.1) (radius l^+ +1). So (5.1) holds (the constant a_0 is dropped) with Φ_n = Φ, and section 5 yields 𝒮(n+1). ∎

## 7. Measure of the resonant parameters

**Lemma 5.** Let n >= 1; fix τ, 𝐣, V' (with (FM_n)). For i ∈ {1,..,n} and fixed t_l (l ≠ i), the set of t_i such that t ∈ 𝒢_n and (SD_n) fails at t for some k with |k_i| = max_l|k_l| has Lebesgue measure <= Z_n^3γ_n/β_n.

Proof. The set {t_i : t ∈ 𝒢_n} ⊂ [-V_*,V_*] is covered by at most 1+4V_*/β_n intervals T = [t_i^0-β_n/2,t_i^0+β_n/2] centred at points of this set. For t_i ∈ T (other t_l fixed) t is real and lies in 𝒪_n at distance <= β_n/2 from t^0 ∈ 𝒢_n (and <= β_m/2 from 𝒢_m, m<n), so ω^{(n)} and H^+ are real analytic (real resp. Hermitian) on T and the estimates of 6.2 hold there.
(7.1) |∂_{t_i}(k·ω^{(n)})| >= 0.98|k_i| >= 0.98. Indeed the derivative is k_i𝔢_i'(t_i)+Σ_{m<n}Σ_lk_l∂_{t_i}ν_l^{(m)}; |𝔢_i'-1| <= 1/300, and the double sum is <= |k_i|Σ_m2μ_m/β_m <= |k_i|/1000, because |k_l| <= |k_i| and Σ_l|∂_{t_i}ν_l^{(m)}| <= 2μ_m/β_m.
(7.2) By Rellich the eigenvalues of H^+(t) on T are given by real analytic branches E(t_i) with analytic normalized eigenvectors φ ∈ l^2(B). Claim: |E'| <= 1/100. We have E' = <φ,(∂_{t_i}H^+)φ>. Write M' = Ŝ_n^TH(t)Ŝ_n, W = Σ_{m<n}W^{(m)}, Σ_i = S_i^T∂_{t_i}S_i; for real t S_i is orthogonal, so Σ_i is real antisymmetric, supported on Λ(j_i,s_i)^2, ||Σ_i|| <= 3/b_i, and ∂_{t_i}M' = Ŝ_n^T|j_i><j_i|Ŝ_n + M'Σ_i - Σ_iM'. Since φ is supported in B,
   E' = |(S_iφ)(j_i)|^2 + 2Re<Σ_iφ,M'φ> + <φ,∂_{t_i}Wφ>.
 First term: the row j_i of S_i is (c_i,-w̃_i^T) and φ(j_i) = 0, so it is <= ||w̃_i||^2 <= 1/400. Last term: <= Σ_m2μ_m/β_m <= 1/1000. Middle term: Σ_iφ is supported in Λ(j_i,s_i) ⊂ Λ_n, and on Λ^+: M'φ = Eφ-Wφ on B, and M'φ on J. Now Re<Σ_iφ,Eφ> = 0 by antisymmetry; |<Σ_iφ,Wφ>| <= (3/b_i)Σ_{m>=i}μ_m, because W^{(m)} with m<i vanishes on Λ(j_i,s_i); J∩Λ(j_i,s_i) = {j_i} and |(M'φ)(j_i)| <= ||ψ_i^∂|| <= μ_i/100 by (5.2) (the entries of M' between j_i and Λ(j_i,s_i)\{j_i} vanish). So the middle term is <= (6/b_i)(2μ_i+μ_i) <= 1/1000. This proves (7.2).
H_A does not depend on t. So each of the functions k·ω, k·ω-E, k·ω+E-E', k·ω-E-E' in (SD_n) has a derivative of modulus >= 0.98-0.02 >= 0.9 and constant sign on T, hence is smaller than γ_n in modulus on a set of length <= 3γ_n. There are at most (2K_n+1)^n·7|Λ_n^+|^2 such functions; the total length is <= (1+4V_*/β_n)(2K_n+1)^n7|Λ_n^+|^2·3γ_n <= Z_n^3γ_n/β_n. ∎

## 8. Probability

Fix τ. For V in a set of full measure define the events
 𝒩_n: no j ∈ 𝒞_n is (s_n,b_n)-good;  ℱ_n: (FM_n) fails;
 ℬ_n: for some 𝐣 ∈ 𝒞_1×...×𝒞_n we have (V_{j_1},..,V_{j_n}) ∈ 𝒢_n(𝐣,V',τ), (FM_n) holds, but (SD_n) fails at this point.
P(𝒩_n) <= 2^{-M_n} <= δ_*2^{-n-4}, by Lemma 3 and independence (disjoint boxes).
P(ℱ_n) <= Σ_{x,y∈A_n}C_2e^{-2|x-y|}e^{|x-y|}/g_n <= Z_n^2μ_n^{1/1000} <= μ_n^{1/2000}, by Lemma 2.
P(ℬ_n): for fixed 𝐣 use Fubini: V_{j_i} has a density <= D_0 and is independent of the other V_x; with Lemma 5, summing over i = 1..n and over the M_1···M_n sequences 𝐣: P(ℬ_n) <= M_1···M_n·n·D_0·Z_n^3γ_n/β_n <= Z_n^6γ_n/β_n. For n = 1 γ_1/β_1 = μ_1^{1/50}/b_1 <= Z_1μ_1^{1/50}. For n >= 2 γ_n/β_n = μ_{n-1}^{(5/4)/50-11/500} = μ_{n-1}^{3/1000} = μ_n^{12/5000}. So P(ℬ_n) <= Z_n^7μ_n^{1/500} <= μ_n^{1/1000}.
For L >= L_0 the sum over n >= 1 of all these probabilities is <= δ_*. [The union over 𝐣 is what allows the sites to depend on V: 𝐣 is deterministic in 𝒮(n).]
If V lies in none of these events, let j_n = j_n(V) be the first good element of 𝒞_n. By induction on n: (V_{j_1},..,V_{j_n}) ∈ 𝒢_n(𝐣,V',τ) for 𝐣 = (j_1(V),..,j_n(V)); (FM_n) holds and (SD_n) holds at this point because V ∉ ℱ_n ∪ ℬ_n; so it is in 𝒢_n^+, and by (5.3) the statement is true for n+1. So for such (τ,V), called GOOD, 𝒮(n) holds for all n with t = V_{J_n} ∈ 𝒢_n. The sites j_n(V) do not depend on τ; ρ_n^0 is deterministic.
**(8.1)** For every fixed τ ∈ [1,2]^N: P{V : (τ,V) not good} <= δ_*.
Measurability: for fixed 𝐣 the set {(τ,V) : V_{J_n} ∈ 𝒢_n} and the values of ω^{(n)}, H_n, P_n on it are obtained from (τ,V) by successively applying operations which are Borel (eigenvalues, inverses and resolvents of finite matrices, integrals, solutions of ODEs, inequalities; P_n^{in} is an analytic function of finitely many variables, so it is given by countably many coefficients), so by induction the set of good (τ,V) is Borel in [1,2]^N × [-V_*,V_*]^{Z^d}.

## 9. The limit n -> ∞ for a good (τ,V)

All objects are now evaluated at t = V_{J_n}; J = {j_1,j_2,...}. Let ω_i := lim_nω_i^{(n)} = 𝔢_i(V_{j_i})+Σ_{m>=i}ν_i^{(m)}. For θ ∈ T^N let 0_n(θ) = ((θ_1..θ_n),0,0,0) ∈ D_n := D(σ_n,r_n) and U_n(θ) = Ψ_n(0_n(θ)) (its u-component).

**9.1 Convergence.** Ψ_{m+1} = Ψ_m∘Φ_m∘T_{m+1}. Put y' = (θ',I',z',z̄') = Φ_m(T_{m+1}(0_{m+1}(θ))). As T_{m+1}(0_{m+1}(θ)) ∈ D(σ_{m+1},r_m^+) has first angles θ_1..θ_m, (6.7) and 6.6 give |θ'_i-θ_i| <= η_m^2 (i<=m), |I'_i| <= 4η_m^2r_m^2, ||z'|| <= 2η_mr_m. The curve ζ -> 0_m(θ)+ζ(y'-0_m(θ)) stays in D_m for |ζ| < 1/(4η_m). So for every analytic G on D_m with values in a Banach space and |G| <= b, Cauchy's estimate gives
 (9.1) |G(y')-G(0_m(θ))| <= b/(1/(4η_m)-1) <= 8η_mb.
With G = Ψ_m, b = r_0: ||U_{m+1}(θ)-U_m(θ)|| <= 8r_0μ_m^{1/3}. So U_n -> U uniformly on T^N. U_n is continuous in (θ_1,..,θ_n), so U: T^N -> l^2(Z^d) is continuous for the product topology, and sup||U|| <= r_0.
For fixed n and m > n put Θ_{n,m} = Φ_n∘T_{n+1}∘Φ_{n+1}∘···∘Φ_{m-1}∘T_m: D_m -> D_n, y_{n,m}(θ) = Θ_{n,m}(0_m(θ)). (9.1) applied to the components I, z, z̄ of Θ_{n,m} and to (θ_i-component)-θ_i (bounded by Σ_{l>=n}η_l^2 <= 1) shows that y_{n,m}(θ) converges for m -> ∞ to y_n(θ) = (θ^{[n]},I^{[n]},z^{[n]},conj z^{[n]}), and since y_{n,m}(θ) ∈ Φ_n(D(σ_{n+1},r_n^+)),
 (9.2) |θ_i^{[n]}-θ_i| <= Σ_{l>=n}η_l^2 <= 2η_n^2 (i<=n), |I_i^{[n]}| <= 4η_n^2r_n^2, ||z^{[n]}|| <= 2η_nr_n;  U(θ) = Ψ_n(y_n(θ)) for every n.

**9.2 Injectivity.** T_{n+1} is injective on the real points of its domain ((q,z') = S^Tz, |q|^2 = ρ+I > 0 determines I and θ_{n+1} mod 2π) and Φ_n is the time-one map of a flow. So Ψ_n is injective on real points of D_n. If U(θ) = U(θ') then y_n(θ) = y_n(θ') for all n, so by (9.2) dist(θ_i,θ'_i+2πZ) <= 4η_n^2 for all n >= i, i.e. θ = θ'.

**9.3 Frequencies.** Let 0 ≠ k ∈ Z^N be finitely supported; take n with supp k ⊂ {1..n} and |k| <= K_n. (SD_n) gives |k·ω^{(n)}| >= γ_n, and |k·(ω-ω^{(n)})| <= |k|Σ_{m>=n}μ_m <= 2K_nμ_n < γ_n/2. So k·ω ≠ 0. Also |ω_i-V_{j_i}| <= |𝔢_i(V_{j_i})-V_{j_i}|+Σ_{m>=i}μ_m <= |ε|/10+2μ_1 <= |ε|.

**9.4 The equation.** Let ξ be the vector field of P_n at 0_n(θ). Cauchy: Σ|∂_{I_i}P_n| <= μ_n, |∂_{θ_i}P_n| <= 2μ_nr_n^2, ||∂_zP_n||,||∂_{z̄}P_n|| <= μ_nr_n at 0_n(θ). So 0_n(θ)+ζξ ∈ D_n for |ζ| < 1/(4μ_n) and ||DΨ_n(0_n(θ))ξ|| <= 4μ_nr_0. The vector field of 𝓗∘Ψ_n at 0_n(θ) is (ω^{(n)},0,0,0)+ξ. As Ψ_n is canonical,
 ω^{(n)}·∂_θU_n(θ) = -i( HU_n+λ|U_n|^{2p}U_n )(θ) + O(4μ_nr_0) in l^2, uniformly in θ.
So u_n(t) = U_n(θ+tω^{(n)}) (put ω^{(n)}_i := ω_i for i>n) satisfies u_n(t) = u_n(0)-i∫_0^t(Hu_n+λ|u_n|^{2p}u_n)ds+O(4μ_nr_0|t|). For n -> ∞, u_n(t) -> u(t) := U(θ+tω) in l^2 uniformly for |t| <= T_0: ||U_n-U||_∞ -> 0, θ+tω^{(n)} -> θ+tω in T^N uniformly for |t| <= T_0, and U is uniformly continuous on the compact group T^N. u -> Hu+λ|u|^{2p}u is Lipschitz on bounded subsets of l^2. So u(t) = u(0)-i∫_0^t(Hu+λ|u|^{2p}u)ds with a continuous integrand: u ∈ C^1(R;l^2) and u solves (1).

**9.5 (a).** t -> θ+tω is a continuous homomorphism (translated) R -> T^N and U is continuous on T^N, so u is Bohr almost periodic. By 9.3 and Weyl's criterion (characters of T^N are e^{ik·θ} with finitely supported k; their linear span is dense in C(T^N) by Stone-Weierstrass) the orbit {θ+tω} is equidistributed, hence dense, in T^N. So the closure of {u(t)} is U(T^N) (compact), and lim(1/T_0)∫_0^{T_0}u_{j_i}(t)e^{iω_it}dt = ∫_{T^N}U(θ+φ)_{j_i}e^{iφ_i}dφ = e^{-iθ_i}∫U(φ)_{j_i}e^{iφ_i}dφ = e^{-iθ_i}ρ_i^{1/2}(c_i+∫h_ie^{iφ_i}dφ) ≠ 0 by (b) below. The Fourier-Bohr frequencies contain the rationally independent numbers ω_1,ω_2,..., so u is not quasi-periodic.

**9.6 (b).** The maps T_m, Φ_m with m < i do not change the coordinate at the site j_i (they act on Λ(j_m,s_m), resp. Λ_m^+, and j_i lies outside). As U(θ) = Ψ_i(y_i(θ)) and Ψ_i = T_1∘Φ_1∘···∘Φ_{i-1}∘T_i, U(θ)_{j_i} is the coordinate at j_i of S_i(qδ_{j_i}+z^{[i]}), q = (ρ_i+I_i^{[i]})^{1/2}exp(-iθ_i^{[i]}), i.e. U(θ)_{j_i} = c_iq-w̃_i·z^{[i]}. By (9.2), r_i^2 <= ρ_i and ||w̃_i|| <= 1/20:
 |U(θ)_{j_i}-c_iρ_i^{1/2}e^{-iθ_i}| <= ρ_i^{1/2}(4η_i^2+2η_i^2+η_i) <= ρ_i^{1/2}/100,  99/100 <= c_i <= 1.
This is (b) for h_i. The frequency bound is in 9.3. Decay: the maps T_m,Φ_m, m <= n, do not change the coordinates at x with |x| > l_n^+. So for these x U(θ)_x is the x-coordinate of T_{n+1}(y_{n+1}(θ)) ∈ D(σ_{n+1},r_n^+), and Σ_{|x|>l_n^+}|U(θ)_x|^2 <= (r_n^+)^2 <= μ_n^{2/3} for n >= 1. Hence sup_θΣ_x(1+|x|)^{K'}|U(θ)_x|^2 <= (1+l_1^+)^{K'}r_0^2+Σ_{n>=1}(1+l_{n+1}^+)^{K'}μ_n^{2/3} < ∞ for every K', because l_{n+1}^+ grows at most like n^2(5/4)^n and μ_n = exp(-L(5/4)^n).

**9.7 (c).** sup||U(θ)|| <= r_0 <= κ_*.

## 10. Almost every V; statement (d)

For m = 1,2,... run the construction with δ_* = 4^{-m}, κ_* = 1/m (so L, r_0, ρ_i^0, 𝒞_n depend on m) and let 𝔾_m be the Borel set of good (τ,V). By (8.1) and Fubini (Leb^N⊗P)(𝔾_m^c) <= 4^{-m}; so E_m := {V : Leb^N{τ ∈ [1,2]^N : (τ,V) ∉ 𝔾_m} <= 2^{-m}} has P(E_m^c) <= 2^{-m}. By Borel-Cantelli almost every V belongs to E_m for all m >= m_0(V). Given such a V and κ > 0 take m >= m_0(V) with 2^{-m} <= κ. Let j_i = j_i(V) be the sites of the m-th construction (they do not depend on τ), ρ_i^0 its numbers, and T_V = {τ : (τ,V) ∈ 𝔾_m}. Then Leb^N(T_V) >= 1-κ, and for each τ ∈ T_V section 9 gives ω and U with (a), (b) for ρ_i = τ_iρ_i^0. This is (d). Taking one τ ∈ T_V we get (a), (b), and because sup||U|| <= 1/m with m arbitrarily large also (c). The null set may depend on ε, λ, p; ε_0 depends on d, D_0, V_* only. ∎

## 11. Rereading as a hostile referee

**11.1 Which quantity depends on which part of V (and of τ).**
 - 𝒞_n, l_n, s_n, b_n, K_n, γ_n, β_n, μ_n, r_n, ρ_n^0: deterministic.
 - "j ∈ 𝒞_n is good": V on Λ(j,s_n). (FM_n): V on A_n. The chosen sites j_n(V) depend on goodness only, so on V, but not on τ, λ, p or on the small divisors (also L and the lists 𝒞_n do not depend on τ, λ, p). This is needed in (d): the sites are the same for all τ.
 - ν^{(n)}, W^{(n)}: V on Λ_n and τ_1..τ_n. ω^{(n)}: V on Λ_n, τ_1..τ_{n-1}. P_n^{in}: V on Λ_n, τ_1..τ_n. F_n, Φ_n: V on Λ_n^+, τ_1..τ_n.
 - 𝒢_n(𝐣): V on Λ_{n-1}^+ ∪ Λ(j_n,s_n) without V_{j_1},..,V_{j_n}; 𝒢_n^+: V on Λ_n^+ without V_{j_1},..,V_{j_n}. So (5.3) is not circular: 𝒢_n^+ is fixed before V_{j_{n+1}} is looked at, and in Lemma 5 one V_{j_i} is varied while everything else, 𝐣 included, is fixed. That is why 𝐣 has to be deterministic there; the V-dependent choice is made only after the union bound over 𝐣 in section 8.
 - The perturbation P_n depends on t in a complicated way. This is used only through analyticity in the β_n-neighbourhood and Cauchy's estimate. The derivative of the matrix H_n in t is large (of size 1/b_n, not O(1)), because the rotations S_i move fast with t; what must be small is only the derivative of its eigenvalues, and this is (7.2). (Sanity check of (7.2) without interaction: the eigenvalues of H_{Λ(j,s)} have derivatives |ψ_a(j)|^2 with sum 1, and 𝔢' = c^2 >= 1-1/400.)

**11.2 Small divisors, n -> ∞.** The complete list is (SD_n): 0<|k|<=K_n, k ∈ Z^n, against differences and sums of eigenvalues of two finite matrices H^+ (size <= |Λ_n^+|) and H_A. The conditions with H_A are needed for the tails (6.5) and nowhere else. No condition is imposed for k = 0: [R] contains only a_0, α_0·I, (X_0z)·z̄; the terms f_0, Y_0 are zero by gauge invariance (mass conservation), and the zz̄-term is absorbed in H_{n+1}. No condition couples H^+ to the infinite volume.
 Number of conditions: <= (2K_n+1)^n7|Λ_n^+|^2 <= Z_n^2, i.e. exp(O(n^2+n log L)), against γ_n = exp(-(L/50)(5/4)^n). Loss 1/β_n from the covering in Lemma 5: this is why β_n must be much bigger than γ_n; β_n is chosen by the previous step, β_n = μ_n^{(4/5)(11/500)}, γ_n/β_n = μ_n^{12/5000}. In (6.1) β_{n+1} only has to be smaller than γ_n divided by g_n and by sub-exponential factors; so there is no product of small factors over the previous steps. This uses that the gap b_n, which controls the Lipschitz constant C/b_n of H_n in t, is only polynomially small in s_n ~ log(1/μ_n) (Lemma 3).
 Sum over 𝐣: factor M_1···M_n <= Z_n. Sum over n: finite and <= δ_*.
 Rational independence of all of ω: 9.3; the sum Σ_{m>=n}μ_m of later corrections is much smaller than γ_n/K_n.

**11.3 Truncation errors.** There are four, all inside the final estimates: (i) |k| > K_n: Γ_2μ_n^2r_n^2 (loss of 2δ_n in the strip); (ii) degree >= 3 in (z,z̄,I^{1/2}): 16η_n^3μ_nr_n^2 = 16μ_n^2r_n^2, by the smaller radius r_n^+ = η_nr_n; (iii) cut of F_n at |x| = l_n^+: E^∂ <= μ_n^{2-1/20}r_n^2, by (FM_n) and s_n >= 2log(1/μ_n); (iv) the new mode is an eigenvector of H_{Λ(j,s)} only: ψ^∂ <= μ_{n+1}/100, by (G1). The operator H_n itself is never truncated: it acts on all of l^2(Z^d\J_n), and the nonlinearity outside Λ_n is kept exactly. So the equation solved in the limit is the full equation (1).

**11.4 Constants.** Constants C depend on d,D_0,V_* only. Everything that grows with n is in Z_n. In each application of (3.1) at most ten factors Z_n occur: (5.2): 4; (6.1): 5; (6.5): 3; (6.6): 4; end of 6.7: 3; section 8: 7. The exponents that have to be positive: (6.1) 1/500-1/1000; (6.5) 1/45-1/50 = 1/450; (6.6) 1/20-1/1000-1/50-1/45 = 61/9000; 6.6: 1-1/45-2/3; 6.7: 1/40-1/45 = 1/360 and 2-1/20-2/3-5/4 = 1/30; section 8: 12/5000-1/500. All are larger than 1/10000.
 The factor 1/5000 in (5.1) pays for the passage from r_n^+ to r_{n+1} = r_n^+/50 (factor 2500). ||S_i-1|| <= 1/10 is not summed over i, because the S_i act in disjoint boxes; and no product of norms of the maps T_i, Φ_i ever occurs, because each map sends its domain into the domain of the previous one and Ψ_n is always bounded by r_0.

**11.5 Infinitely many modes.** Convergence of U_n is uniform on T^N, from (9.1): the step from n to n+1 moves the argument of Ψ_n by an amount which is η_n times the size of its domain, and Ψ_n is bounded by r_0. No bound on derivatives of Ψ_n that is uniform in n is needed. Continuity of U is for the product topology because U_n depends on finitely many θ_i. Injectivity is proved from the inside coordinates y_n(θ) (9.2), not from closeness of U to a trivial map (closeness alone would not suffice).

**11.6 Limit equation.** 9.4: at (θ,0,0,0) the vector field of the transformed Hamiltonian is ω^{(n)}·∂_θ up to the vector field of P_n, which is μ_n times the size of the domain. The integrated equation passes to the limit; convergence of derivatives of U_n in θ is not needed. The quantifier "uniformly for |t| <= T_0" is enough, because the equation is local in t.

**11.7 "Almost every V" and (d).** (8.1) is for each fixed τ. The passage to a.e. V with many τ is by Fubini on [1,2]^N × Ω; this needs joint measurability (end of section 8). ρ_i^0 and 𝒞_n are deterministic for each m. The exceptional null set depends on (ε,λ,p), which is what the statement allows ("for 0<|ε|<=ε_0, every λ, every p the following holds for almost every V").

**11.8 What is not claimed.** No lower bound on ρ_i is claimed: here ρ_i^{1/2} ~ r_0·10^{-1}·50^{-(i-1)}·Π_{m<i}μ_m^{1/3} decreases super-exponentially. λ large forces r_0 small.

**11.9 Numerical checks done (python, double precision), all consistent.** Lemma 4(ii) with complex t: S^TS = 1 and S^THS = 𝔢 ⊕ H'' to 1e-16. Lemma 2: the identity 𝔼(R(x,y)|V_K) = ∫g_x(v(E))|w_y(E)|^{1/2}dE (both sides 0.69448). Signs in 6.4: {N,F}+R = E^∂ for a random example with all seven types of terms. T_{n+1} is canonical for complex orthogonal S. Equation ℬX_A = -G in 6.5 and the decay of rows and columns. d𝔢/dt = c^2, |E'| <= ||w̃||^2 for the eigenvalues of H''. The exponents above with exact fractions.
