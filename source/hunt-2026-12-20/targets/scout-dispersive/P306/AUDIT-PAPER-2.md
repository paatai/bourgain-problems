# P306, second audit of the printed paper (independent)

Object: `papers/p306-random-wave-model-zonal-sums.tex`, 542 lines, 14 pages, "Explicit sums of zonal harmonics and the random wave model on round spheres".
sha256 (tex) `3ec5d92cd381e2a4ba4fb93865d0d4f23289255e751d1e20c9f80aa1cfb3f437`,
sha256 (pdf) `43584c51d45f9f3169677eda0f58a371ceaea1d8f8db28bf9c492b187513c318`.
Frozen copy: `P306/audit-paper-2/frozen-1/`. Scripts: `P306/audit-paper-2/scripts/`.
Referee: an AI agent that had no part in P306 before. Sections 1-4 were written (22 December 2026, 20:22-20:45 UTC) before
any report of this folder (AUDIT.md, AUDIT-PAPER.md, BLIND.md, BLIND-STRONG.md, CONSTRUCTOR.md) or any script of the other agents was opened;
I had seen only the paper, the problem sheet and the source texts of the cited papers.

## 1. Claim as stated

Numbering of the paper: Theorem 1, Theorem 2, Corollary 3, Corollary 4, Lemmas 5-8, Proposition 9.

- **Theorem 1.** On S^d (d >= 2) let psi_l = M_l^{1/2} sum_{j<=N(l)} c_j p_l(<x,y_j>), sum c_j^2 = 1, log N(l) = o(log l), log(1/sep) = o(log l)
  (sep: distances between y_i and +-y_j). Then (i) the random wave model (RWM, all C^k(B_R), all weights w in L^1), (ii) psi_l(x) -> N(0,1) in law for uniform x,
  (iii) (1/2) sum c_j^2 (delta_{y_j} + delta_{-y_j}) -> sigma weakly, are equivalent. There is no condition on max |c_j|.
- **Theorem 2.** On every closed Riemannian manifold M, d >= 2, every sequence of eigenfunctions with the RWM has (|M| nu_d + o(1)) lambda^d nodal domains.
- **Corollary 3.** Explicit points on S^2 ((j sqrt 2, j sqrt 3) mod 1 in the coordinates longitude, height), N(l) -> infinity with log N(l) = o(log l), equal weights: RWM and N(psi_l)/l^2 -> 4 pi nu_2.
- **Corollary 4.** Double limit (first l, then N) for a fixed equidistributed sequence of poles.

## 2. Does it answer the sheet's question

Sheet: "Deterministic implementation of the random wave model beyond flat tori". The paper answers it in the literal sense (some explicit eigenfunctions on a manifold that is
not flat), and says so itself (Section 1.1: "In this literal form we answer the question for round spheres", "They are constructed for this purpose. The arithmetic hyperbolic case remains open",
and Section 1.5). It does not claim more. OK.

## 3. Step-by-step check (my own derivation of every step)

### 3.1 Definitions and comments
1. **lambda_l = l + (d-1)/2 instead of (l(l+d-1))^{1/2}: OK.** The quotient is 1 + O(l^{-2}). A dilation u -> u(s.) with s -> 1 changes a bounded Lipschitz G by at most
   C|s-1| ||u||_{C^{k+1}(B_{2R})}, which tends to 0 in measure by Lemma 5(i). So Theorem 1 (with l+(d-1)/2) feeds Theorem 2 (with the square root of the eigenvalue), and l^d/lambda^d -> 1.
2. **Comments (a), (c): OK.** (a) one |c_j| >= N^{-1/2} = l^{-o(1)}, the other terms at y_j are O(N^{1/2}(l rho)^{-(d-1)/2}); ||psi||_p^p >= l^{-d+p(d-1)/2-o(1)}, so p > 2d/(d-1), and 4 > 2d/(d-1) iff d >= 3.
   (c) u_1 is Lipschitz, u_1(-x) = 1-u_1(x), ||m sqrt 2|| >= c/m; the square roots of different primes and 1 are linearly independent over Q.

### 3.2 Section 2
3. **e_x on S^d: OK** (D pi computed by hand; O_u is an isometry; derivative of e_x at most C/dist(x,p_0)).
4. **Lemma 5 (i), (ii): OK.** Elliptic estimate with the metric lambda^2 g, tightness in C^k from the bound in C^{k+1}, limits identified by the finite-dimensional laws; all w in L^1 by density.
5. **Lemma 5 (iii), frames that are only measurable: OK.** e'_x = e_x A(x), A measurable and independent of l, values in the compact group O(d), hence finitely many sets U_i with |A - A_i| <= eps.
   The RWM is used with the weights w 1_{U_i}, that is, for all w in L^1 and not only for w = 1; the definition contains this. F o A_i = F in law. The error functional min(2||G||, C eps ||u||_{C^{k+1}}) is bounded and continuous on C^{k+1}(closure B_R).
   The proof uses nothing of the sphere. The remark that the frames must not depend on l is right.
6. **(2.2), (2.3): OK.** Szego (8.21.18) with alpha = beta = (d-2)/2: N = lambda, gamma = -(d-1)pi/4, k(theta) = pi^{-1/2} 2^{(d-1)/2} (sin theta)^{-(d-1)/2}. K_l^2 -> 2^d Gamma(d/2)^2/(pi (d-1)!) = A_d^2, and A_d^2 c_d pi = 2.
7. **(2.4), (2.5): OK.** sum_{i != j}|c_i c_j| <= N; sin dist(y_i,y_j) >= 2 rho/pi because both dist(y_i,y_j) and dist(y_i,-y_j) are >= rho.
8. **Lemma 6: OK.** (i) uniform convergence for the cut-off kernel (a compact family in C(S^d)), the rest is small in L^1(dsigma(x)) uniformly in y. (ii) sum (c_j^2)^{d/(d-1)} <= max (c_j^2)^{1/(d-1)}.

### 3.3 Section 3, the transversality lemma
9. **Remez inequality: OK.** e^{iDz}p is an algebraic polynomial of degree 2D on the circle; [TY20, Thm 1.1] gives the exponent 2D and a constant C_0 (4 pi suffices).
10. **Lemma 7: OK.** Polar coordinates around the maximum point; some half great circle meets E in length >= sigma(E)/c_d.
11. **Lemma 8, R is a polynomial of degree <= D = (q+1)2^{q+1}: OK.** Replacing s_i by -s_i gives S W_eps -> -S W_{eps'}, so the product over all eps of |S W_eps|^2 is even in every s_i. Test 1.
12. **Lemma 8, max R: OK.** Near y_1 the direction tau_1 turns through the whole sphere of y_1^perp while the other tau_i move by at most 3t/rho; at most 2^q C eta < 1 of the directions u are bad.
    The case that a_eps is large, or that several k_i have the same modulus, needs no distinction. q = 1: sep = 1, a_eps = 0, trivial.
13. **Uniformity in N, k and in the separation: OK.** The constant depends on d only. R_* = [eta^2 rho^q/(24 3^{q-1}|k|)]^{2^{q+1}} is raised to the power 1/(2D) with 2^{q+1}/(2D) = 1/(2(q+1)), so the bound
    C (|k|/rho) kappa^{1/D} has only the first powers of |k| and 1/rho; the factors 3^{(q-1)/(2(q+1))} and eta^{-1/(q+1)} <= 2/c are bounded. N does not enter: only the at most n points with k_j != 0 are used, and their sep is >= rho_l.

### 3.4 Section 4, the local law
14. **Proposition 9, second statement from the first: OK** (rotation invariance; modulus of continuity of w at the scale r).
15. **Step 1: OK.** On G_l all of s_j and dist(.,p_0) are >= L^{-2}, L = N log l = l^{o(1)}; error of the phase O(L^2(lambda r^2 + r + 1/lambda)) with lambda r^2 = lambda^{-1/3}; (2.2) applies because sin theta >= L^{-2}/2.
16. **Step 2: OK.** At most (2N+1)^n vectors k; sigma(B_n) <= (2N+1)^n (Cn/rho_l) lambda^{-1/(6 D_n)} = l^{o(1) - 1/(6D_n)} -> 0 **for fixed n**. Off B_n every oscillating term is O((lambda r |V_k|)^{-1}) = O(lambda^{-1/6}).
17. **Step 3: OK.** E e^{iY*} = prod J_0(b_j); the even moments of Y* are bounded by those of a Gaussian of variance Q/2; int Q dsigma <= 2||h||.
18. **Order of the limits: OK.** n and T are fixed, then l -> infinity (B_n, G_l^c -> 0, moments up to n converge), then n -> infinity with T fixed, then T -> infinity. The sets B_n depend on n, but nothing is claimed uniformly in n.
    No statement on max |c_j| is used in Proposition 9; the law may be far from normal (Test 3(a) checks this case).

### 3.5 Section 5
19. **Limits under max c_j^2 -> 0: OK.** sum b_j^4 <= max b_j^2 Q -> 0 in measure, so prod J_0(b_j) -> exp(-Q_mu/4) in measure; bounded convergence.
20. **(iii) => (i): OK.** (E) excludes atoms, hence max c_j^2 -> 0. Q_mu depends on mu^s only, and Q_sigma = 2 int h. The last claim (second moments) follows from uniform integrability of psi_l^2.
21. **(ii) => (iii), a single large coefficient: OK.** Z_l = sum g_j(x) cos theta_j has characteristic function int prod J_0(t g_j) dsigma, so by Levy's theorem (ii) gives Z_l -> N(0,1). Conditioning on x and theta_j, the rest is symmetric, so
    P(|Z_l| >= T) >= (1/2)(2/3) sigma{g_j >= 2T} >= c(|c_j|/T)^{2d/(d-1)} for T >= A_d. A normal law has a smaller tail, so max|c_j| -> 0. This is the step that replaces the assumption max|c_j| -> 0. It needs no compactness and also excludes several large coefficients.
22. **Equality in Jensen: not needed.** int exp(-t^2 Q/4) dsigma = exp(-t^2/2) for all t is an identity of Laplace transforms, so Q = 2 a.e. (With a single t one would need the equality case of Jensen and int Q = 2; the printed proof avoids it.)
23. **Injectivity on even measures: OK.** kappa_n = c_d int_0^pi p_n(cos theta) dtheta, because the weight sin^{-(d-1)} cancels the volume density; C_n^{(alpha)}(cos theta) = sum a_i a_{n-i} cos((n-2i)theta), all a_i > 0, so the integral is pi a_{n/2}^2 > 0 for even n. Fubini is allowed (int int s^{-(d-1)} dmu dsigma = c_d pi).
    For odd n the multiplier is 0, and mu^s kills the odd harmonics by symmetry. Hence mu^s = sigma. Test 2.
24. **Corollary 3: OK.** |3m^2 - p^2| >= 1 and m sqrt3 + p <= 5m give ||m sqrt 3|| >= 1/(5m); |t_i - t_j| >= 2/(5N); |t_i + t_j| >= 2/(5(i+j)) >= 1/(5N). Weyl + Archimedes; the map torus -> S^2 is discontinuous on a null set only. (E) for equal weights. Test 4.
25. **Corollary 4: OK** (diagonal sequence; the points are fixed, so sep(y_1,...,y_{N_i}) > 0 does not depend on l).

### 3.6 Section 6, Theorem 2
26. **Step 1: OK.** Phi is locally constant on the open set U_R (isotopy that preserves the sphere), F in U_R a.s.; the semicontinuous envelopes are Borel and equal to Phi on U_R. Nothing is assumed on f_n: critical zeros of f_n are harmless, because only Phi_* <= Phi <= Phi^* is used for f_n.
    Measurability of x -> N_R(f_n^x) is not needed (upper and lower integrals).
27. **Step 2, what is quoted from Nazarov-Sodin: OK.** [NS16, Theorem 1] is quoted for F itself (stationary field on R^d, spectral measure = uniform measure on a sphere with centre 0): (rho1) finite 4th moment, (rho2) no atoms (d >= 2), (rho3) not on a hyperplane, (rho4) by their Section 1.1.2
    ("if spt(rho) is a sphere centered at the origin then (rho4) is still satisfied"). Their statement is about components of the zero set contained in the ball and includes convergence of the mean. No theorem for the ensembles f_n is used.
    [NS16, Lemma 6] is exactly F in U_R a.s. [NS16, Lemma 9] bounds the q-th moment (q > 1) of the number of components of S \ Z(F), which is beta_R, by C R^{q(d-1)}; so E beta_R <= C R^{d-1}. The three references are correct (arXiv version read).
28. **Step 2, zero components versus nodal domains: OK.** Gamma -> Omega(Gamma) is a bijection; I checked the clopen argument (existence of an outer boundary component) and the int/ext argument (uniqueness).
29. **Step 3: OK on every smooth closed manifold.** u = |f| 1_Omega is Lipschitz (a geodesic from Omega to its complement meets a zero of f), Delta u + lambda^2 u >= 0 weakly, v = u cosh(lambda t) is subharmonic on M x R; after scaling by lambda the metric is uniformly close to the flat one, so the
    mean value inequality has a uniform constant. The maximum of u is u(p). Result |Omega cap B(p,1/lambda)| >= c lambda^{-d}. No analyticity, no bound of the nodal volume, no doubling index. Consequence: the number of nodal domains is finite and O(lambda^d).
30. **Step 4: OK.** At most C R^d marked points in a ball of radius R/lambda, because the pieces Omega cap B(p,1/lambda) are disjoint. A nodal domain with marked point in the ball either lies in the ball (then it is counted by N_R(f^x), also when f has critical zeros: a component of {f != 0} in the closed ball
    that does not meet the sphere is a whole nodal domain), or meets the sphere, and then it owns at least one component of {f != 0} on the sphere. **Long nodal domains** (diameter much larger than 1/lambda) are not estimated at all: each of them has one marked point, and the balls that contain this point charge it to beta_R.
    So no information on their number is needed beforehand; it comes out as O(1/R) lambda^d. **Unbounded components of {F != 0} of finite or infinite volume** play no role: only N_R(F) and beta_R(F) for the ball enter.
31. **Limits: OK.** First n -> infinity for fixed R, K; then K -> infinity (monotone convergence, E N_R(F) < infinity), then R -> infinity.
32. **Manifolds that are not analytic: OK** (see 26-30; only smoothness of the metric is used). M need not be connected.

Result of the derivation: **no error and no gap found.** Every implication of Theorem 1, Theorem 2 and both corollaries follows as printed.

## 4. Computations (own scripts, one core, all short)

| Test | Object | Result |
|---|---|---|
| `t1_poly.py` | R of Lemma 8 on random great circles, d = 2,3,4, q = 1,2,3, 40 digits | R is a trigonometric polynomial; highest frequency 4, 16, 48 for D = 8, 24, 64; coefficients above D below 10^{-40}; a single factor is not a polynomial |
| `t2_zonal.py` | (2.2), (2.3), A_d for d = 2,...,6, l up to 5000; integral of p_n(cos) for n <= 12 | l sin(theta) x error bounded uniformly in l and theta; integral = pi a_{n/2}^2/C_n(1) up to 10^{-15}, zero for odd n |
| `t3_law.py` | (4.1) with N = 3 poles (law far from normal), l ~ 3 10^7, d = 2, 3, m = 1, 2, 3, weight 1+x_1; Corollary 3 with N = 200, 2000 and three weights; one large coefficient | (4.1) holds within the noise (1/1200); characteristic functions and covariances of Corollary 3 agree with the Gaussian field within the noise; with c_1^2 = 1/2 the law is not normal (P(abs > 4) = 2.5 10^{-4} against 6 10^{-5}) |
| `t4_sep.py` | separation of the points of Corollary 3, N <= 6000 | 5N sep >= 6.4, 5N min abs(t_i + t_j) >= 1.5 (claim: >= 1) |
| `t5_nodal.py` | number of nodal domains of psi_l of Corollary 3 on S^2, l = 100, 150, 200, N = 30, 40, 60 | N/l^2 = 0.053, 0.058, 0.057; numerical value of 4 pi nu_2 in the literature about 0.059; smallest area times lambda^2 = 18.04-18.17 (Faber-Krahn: pi j_{0,1}^2 = 18.17), in agreement with (6.3) |

(Sections 5 to 9 follow.)
