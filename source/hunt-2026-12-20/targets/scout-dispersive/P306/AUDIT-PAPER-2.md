# P306, second audit of the printed paper (independent)

Object: `papers/p306-random-wave-model-zonal-sums.tex`, 542 lines, 14 pages, "Explicit sums of zonal harmonics and the random wave model on round spheres".
sha256 (tex) `3ec5d92cd381e2a4ba4fb93865d0d4f23289255e751d1e20c9f80aa1cfb3f437`,
sha256 (pdf) `43584c51d45f9f3169677eda0f58a371ceaea1d8f8db28bf9c492b187513c318`.
Frozen copy: `P306/audit-paper-2/frozen-1/`. Scripts: `P306/audit-paper-2/scripts/`.
Referee: an AI agent that had no part in P306 before. Sections 1-4 (with Tests 1 to 5) were written on 22 December 2026, 20:22-20:34 UTC, before any report of this folder
(AUDIT.md, AUDIT-PAPER.md, BLIND.md, BLIND-STRONG.md, CONSTRUCTOR.md) or any script of the other agents was opened; I had seen only the paper, the problem sheet and the source texts of
the cited papers. Afterwards (20:36-21:05 UTC): the reading of the reports, Tests 6 to 8, the rerun, one more complete reading of the paper, and Sections 5-9. CONSTRUCTOR.md was not opened.
**Final verdict (Section 9): Theorem 1, Theorem 2, Corollaries 3 and 4 VALID; the paper VALID WITH MINOR FIXES (credit and Provenance only).**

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
| `t1_poly.py` | R of Lemma 8 on random great circles, d = 2,3,4, q = 1,2,3, 40 digits | R is a trigonometric polynomial; highest frequency 4, 16, 48 for D = 8, 24, 64; coefficients above D below 10^{-40}; for q >= 2 a single factor is not a polynomial |
| `t2_zonal.py` | (2.2), (2.3), A_d for d = 2,...,6, l up to 5000; integral of p_n(cos) for n <= 12 | l sin(theta) x error bounded uniformly in l and theta; integral = pi a_{n/2}^2/C_n(1) up to 10^{-15}, zero for odd n |
| `t3_law.py` | (4.1) with N = 3 poles (law far from normal), l ~ 3 10^7, d = 2, 3, m = 1, 2, 3, weight 1+x_1; Corollary 3 with N = 200, 2000 and three weights; one large coefficient | (4.1) holds within the noise (1/1200); characteristic functions and covariances of Corollary 3 agree with the Gaussian field within the noise; with c_1^2 = 1/2 the law is not normal (P(abs > 4) = 2.5 10^{-4} against 6 10^{-5}) |
| `t4_sep.py` | separation of the points of Corollary 3, N <= 6000 | 5N sep >= 6.4, 5N min abs(t_i + t_j) >= 1.5 (claim: >= 1) |
| `t5_nodal.py` | number of nodal domains of psi_l of Corollary 3 on S^2, l = 100, 150, 200, N = 30, 40, 60 | N/l^2 = 0.053, 0.058, 0.057; numerical value of 4 pi nu_2 in the literature about 0.059; smallest area times lambda^2 = 18.04-18.17 (Faber-Krahn: pi j_{0,1}^2 = 18.17), in agreement with (6.3) |
| `t6_transversal.py` | lower bound for max R in Lemma 8: clusters of 2 to 6 poles, separation down to 10^{-4}, d = 2, 3, 300 cases | a good direction u for all signs always exists; min over the signs of abs(W_eps(x))/(eta/2) = 1.998 and S(x)/((t/2)(rho/3)^{q-1}) = 5.07 at worst (claims: >= 1) |
| `t7_blind.py` | the steps of BLIND-STRONG, Lemma 5: (A) degree of P_e, (B) one angle for all signs, (C) sublevel inequality | (A) degree at most 2^q (q+1) (found 4, 12, 28 and 4, 8, 32 for the bounds 4, 12, 32), coefficients above it < 10^{-39}; (B) 256 clusters down to rho = 10^{-4}, smallest value 8.9 times the claimed bound; (C) largest ratio 0.145 |
| `t8_nodal_cross.py` | my nodal counter on the parameters of the other agents | l = 40, N = 13: 105 (AUDIT-PAPER.md: 105); l = 100, N = 21: 589 on a coarser grid (583); means 0.0604, 0.0600, 0.0591 (BLIND-STRONG: 0.0608, 0.0603, 0.0592) |

**Rerun of the scripts of the other agents** (copies and outputs in `audit-paper-2/rerun/`, after Sections 1-4 were written): `code/checks.py`, `audit/a_lemma3_exact.py`, `audit/h_section6_check.py`,
`audit/i_comment_c_check.py`, `audit/e_bad_position.py`: all outputs are identical with the stored ones, up to the time stamps. In `h_section6_check` (6.4) holds at all 2400 sampled points and
the smallest value of lambda^2 |Omega cap B(p,1/lambda)| is 3.06 (the full ball has pi). The sentence of the paper on computer tests is true.

## 5. Literature check

1. **Citations.** I compared every theorem number and every attribution of the paper with the source texts (arXiv versions, and the printed text for [NS16]). All are correct. Main points: [NS16] Theorem 1, Lemma 6, Lemma 9 and Sections 1.1.2, 4.1, 6.2, 8.2
   have the same numbers in print; [In21] (version 3) Corollary 6 (lower bound) and Corollary 7 (d = 2, nodal length at most C lambda: the limit exists and is c_NS);
   [Bo14] Theorem 4 and the quotation from Section 5; [BW16] Theorem 1.3; [RS22] Theorems 1.1, 1.7, Proposition 1.5; [ABL22] Problem 2, Conjecture 1, Section 9; [GR26] (version of 18 October 2026) Definition 3.3 and Theorem 1.1;
   [EGP25] Lemmas A.17, A.18; [Me09] Theorem 3; [CMR18] Theorem 16; [Ro17] Proposition 4.6; [Ha26], [Ga23], [Sa24], [IR22], [BSSP03], [BK17], [HK20] as cited. Not read again: [DF88, Theorem 1.2] (classical).
2. **Search for a competing result** (about 14 searches, also for 2025-2026): no explicit eigenfunctions with the random wave model on a closed manifold that is not flat, no criterion like Theorem 1, and no proof of the upper bound of Theorem 2 beyond the
   special cases that the paper names. The new version of [GR26] has only local statements on nodal sets. Two search summaries claimed more; the texts do not support them.
3. **Missing credits** (nothing that touches the novelty):
   - Enciso, Peralta-Salas, Torres de Lizaur, arXiv:1810.09277, Proposition 5.1: spherical harmonics that approximate given solutions of the Helmholtz equation at finitely many points on the scale 1/l, built from sums of zonal harmonics. The first audit
     (AUDIT.md) had listed this paper under "must be cited"; it is not in the printed text. Fix F2.
   - Georgiev, Mukherjee, Anal. PDE 11 (2018), Theorem 1.6 and Remark 4.3: for d >= 3 a stronger form of (6.3), also at the maximum point. Fix F3. (For d = 2 see also Mangoubi, Canad. Math. Bull. 51 (2008).)
   - Chanillo, Logunov, Malinnikova, Mangoubi, J. Differential Geom. 126 (2024): at most C (r lambda)^d + C lambda^{d-1} nodal domains meet a ball of radius r. This does not give Theorem 2. Optional, O2.
4. **Limits of this check:** no access to MathSciNet; the theorem of Nazarov and Sodin is used as a black box (statement and hypotheses compared with the source, the proof not checked).

## 6. BLIND-STRONG.md, read as a hostile reader

**What it covers.** Its statement (Section 0) is that of the printed Theorem 1 (without a condition on max|c_j|), Theorem 2 (every closed manifold) and Corollary 3. **Corollary 4 is not covered.** The agent knew from the statement that no such condition is assumed, and it was
allowed to use the theorem of Nazarov and Sodin.

**Result: right; I found no error and no gap.** I checked every step; the places named in the order, and the other main steps:

- **Lemma 5, Step 1 (sublevel sets from the value at one point): OK.** On a great circle through x_0 the polynomial is q(e^{it}) up to a unimodular factor, q has at most 2 Dg zeros, and a point with |q(z)| <= delta |q(1)| is close to one of them:
  at most 2 Dg arcs of length 6 pi delta^{1/(2 Dg)}. I checked the constants (|z_i| < 2, factor 2 from the projection to the circle, chord against arc). Test 7(C).
- **Lemma 5, Step 2 (P_e is a polynomial in x): OK.** P_e = prod over the signs eta of S <Xi_eta, e>. The substitution s_i -> -s_i turns the factor of eta into minus the factor of eta'; the number 2^q of factors is even, so the product is even in every s_i.
  Degree at most 2^q (q+1), half of the degree in the printed proof, because there are no squares. Test 7(A).
- **Lemma 5, Step 3 (one angle for all signs): OK.** For each of the 2^q signs the condition |eta_1 k_1 cos(al) + A_eta| < 2^{-q-1} excludes an interval of values of cos(al) of length at most 2^{-q}, in total at most 1, and [-1,1] has length 2. The error of the approximation
  near the pole is at most 5mt/rho = 2^{-m-2} (the derivative of grad th_j is at most 1 + pi/rho <= 5/rho), so 2^{-q-2} remains for all signs. Two orthonormal directions e, e_2 are enough, so d = 2 is included. Test 7(B). Step 4 follows; C and kappa depend on m and d only.
- **Proposition 6 (order of the limits): OK.** m and L are fixed while l -> infinity; the good set depends on m and L; (G2) is needed for the (2N+1)^{2m} vectors k only; then m -> infinity for fixed L, then L -> infinity. The bound E T^{2m}/(2m)! <= (e tau^2 L/(2m))^m is right
  (s^2 = 2m/(tau^2 L)). The smooth frame is used, and Lemma 2(a) passes to measurable frames; this is necessary, and it is done correctly (compactness of a set A of functions instead of the Lipschitz functional of the printed proof).
- **(ii) => (iii): OK.** Step 1 is the same tail argument as in the printed proof. Step 2 uses the single value t = 1: with V = Q/2 one has int exp(-V/2) = exp(-1/2) and int V = 1 (this is (3.4), an exact identity), hence equality in Jensen's inequality for a strictly convex function
  and V = 1 almost everywhere. The passage from V_l to V is in L^1 (Lemma 3), so int V = 1 is not lost in the limit. This is right. (The printed proof uses all t and the uniqueness of the Laplace transform.) Step 3: the multipliers (1/pi) int_0^pi p_n(cos) are positive
  for even n, the same formula as in print; checked by my own computation (item 23, Test 2).
- **Lemma 7 (volume of a nodal domain): OK.** Energy identity on D with the truncation (|f|-s)^+, then the Sobolev inequality for W^{1,1} applied to the square. A bound for the whole volume |D|, not for D near the maximum point; for this proof it is enough.
- **Lemma 8 (almost surely F has no unbounded nodal domain of finite volume): OK.** (a) |F|+|grad F|+|D^2 F| <= log R and (b) |F|+|grad F| >= R^{-d-2} on B_R for all large integers R: Borel-Cantelli, with probabilities R^d e^{-c log^2 R} and R^{-2} log^d R; (b) uses that (F, grad F)
  has a bounded density. If |D| is finite, then v = |F| 1_D satisfies v(z) <= C |D cap B(z,1)| sup v over B(z,1), because v e^s is subharmonic; iterating |z|/2 times gives v(z) <= e^{-|z|}. At a point of D with |z| = R-1 the gradient is then at least R^{-d-2}/2, and along
  the gradient segment of length a/log R, which stays in D and in B_R, F grows to at least R^{-2d-4}/(8 log R). This contradicts the decay. I checked every inequality of the three steps.
- **Lemma 9 (nu_d = E[1/|D_0(F)|]): OK.** (a) the bijection between components of the zero set and nodal domains is that of the printed Step 2. (b) |B_{R-r}| E Th_r <= E N'_R <= |B_R| E(1[D_0 bounded]/|D_0|) by stationarity; the theorem of Nazarov and Sodin gives nu_d between the
  two means, monotone convergence closes the gap, and Lemma 8 removes the restriction to bounded domains. The measurability is treated.
- **7.3 and 7.4 (upper and lower bound in Theorem 2): OK.** (7.2) holds for every x, also at critical zeros of f_n and for long domains. Upper bound: vol_R is lower semicontinuous, so min(C_*, 1/vol_R) is bounded and upper semicontinuous; portmanteau; R -> infinity.
  Lower bound: the hypersurface at distance s around D^R(F), on which F < 0, traps the nodal domain of a nearby function.
- **Corollary 3: OK** (separation at least 1/(4N), a little better than in print).

**Consequence.** All parts that go back to the auditor (the equivalence with (ii), no condition on max|c_j|, Theorem 2 on every closed manifold) now have a second proof by an agent that saw only the statements. For Theorem 2 the second proof is really different
(no marked points, no beta_R); for (ii) => (iii) it is the same idea with a different end. Its nodal counts (0.0608, 0.0603, 0.0592 times l^2) agree with my counter on the same parameters (0.0604, 0.0600, 0.0591; Test 8).

## 7. The other reports and the Provenance section

1. I compared the printed text with AUDIT.md and AUDIT-PAPER.md: the eight required fixes of AUDIT-PAPER.md are in the text. The credit for arXiv:1810.09277, asked for in AUDIT.md, is not (F2).
2. The present Provenance section is true: the second agent audited the earlier version (condition max c_j^2 -> 0; Theorem 2 for round spheres), the stronger forms go back to its remarks, and it audited the paper later.
3. "it works on every closed manifold with (6.3) in place of its volume bound" (third agent's proof of Theorem 2, BLIND.md): true. That proof uses the sphere only in its volume bound and in the volume density of normal coordinates.
4. One unclear word: "which saw only the statements" can be misread as the statements of the present paper. The third agent saw those of the earlier version (F5a).
5. Formal rules: author line, date, last sentences of the abstract, no internal file names, wording of the novelty claim ("we did not find the following in the literature"): satisfied. The file compiles without warnings and without overfull boxes, 14 pages.

## 8. Fixes (exact texts)

All fixes were applied to a copy (`scripts/make_patch.py`): every old text occurs exactly once; the result compiles without warnings and without overfull boxes, 14 pages (`build/patch/patched_req.tex`, and `patched_opt.tex` with the optional ones).

**Required (credit and Provenance; no fix concerns the mathematics)**

**F1, abstract.**
Old: `for domains in $\R^d$ and flat tori the lower bound is due to Ingremeau. Our examples`
New: `for domains in $\R^d$ and flat tori the lower bound is due to Ingremeau, who also proved the upper bound for $d=2$ under an assumption on the length of the nodal set. Our examples`
Reason: without it the abstract reads as if the whole upper bound were new. The introduction and the problem sheet say it correctly.

**F2, Section 1.3, "Sums of zonal harmonics".**
Old: `Han \cite[Theorem~1.1]{Ha26} obtained`
New: `Enciso, Peralta-Salas and Torres de Lizaur \cite[Proposition~5.1]{EPT21} construct spherical harmonics that are close to given solutions of the Helmholtz equation near finitely many given points, on the scale $1/l$; they use sums of zonal harmonics with poles at distances of order $1/l$ from these points. Han \cite[Theorem~1.1]{Ha26} obtained`
and before `\bibitem[Ga23]{Ga23}`:
`\bibitem[EPT21]{EPT21} A.~Enciso, D.~Peralta-Salas and F.~Torres~de~Lizaur, \emph{High-energy eigenfunctions of the Laplacian on the torus and the sphere with nodal sets of complicated topology}, Springer Proc. Math. Stat. \textbf{346} (2021), 245--261; arXiv:1810.09277.`

**F3 and F4, Section 6, Step 3.**
Old: `Let $u=|f|$ on $\Omega$ and $u=0$ on $M\setminus\Omega$. The function $u$ is continuous and satisfies`
New: `For $d\ge3$ a stronger statement is \cite[Theorem~1.6 and Remark~4.3]{GM18}. Here is a short proof of \eqref{eq:volume}. Let $u=|f|$ on $\Omega$ and $u=0$ on $M\setminus\Omega$. The function $u$ is Lipschitz continuous and satisfies`
and before `\bibitem[GR26]{GR26}`:
`\bibitem[GM18]{GM18} B.~Georgiev and M.~Mukherjee, \emph{Nodal geometry, heat diffusion and Brownian motion}, Anal. PDE \textbf{11} (2018), no.~1, 133--148; arXiv:1602.07110.`
("Lipschitz" makes u a function in W^{1,2}, as the mean value inequality for weak subsolutions needs.)

**F5, Provenance.**
(a) Old: `A third AI agent, which saw only the statements, wrote`
New: `A third AI agent, which saw only the statements of that version, wrote`
(b) Old: `For the new parts this audit is not independent.`
New: `For the new parts this audit is not independent. A fourth AI agent, which saw only the statements of the present version and was allowed to use the theorem of Nazarov and Sodin, wrote its own proofs of Theorems~\ref{thm:main} and~\ref{thm:nodal} and of Corollary~\ref{cor:explicit}, including the new parts. A fifth AI agent, which had no part in the earlier work, derived all steps of the present paper before it saw the other proofs and reports, and then audited the complete paper and the proofs of the fourth agent (result: valid; its small additions to the credits are included here).`
Conditions for the truth of (b): F1-F3 are entered; the author of BLIND-STRONG.md is not the author of BLIND.md (otherwise write "The same agent" or "A further AI agent"; the coordinator knows it, the files do not say it). Corollary 4 must not be added to the list of the fourth agent.

**Optional**

**O1, abstract** (the equivalence with (ii) is not mentioned there).
Old: `become equidistributed. We also show`
New: `become equidistributed. It is also equivalent to the asymptotic normality of the value at a random point. We also show`

**O2, Section 1.3, "The number of nodal domains".**
Old: `The second method also works for spherical harmonics, which are restrictions of polynomials.`
New: `The second method also works for spherical harmonics, which are restrictions of polynomials. On every closed manifold at most $C(r\lambda)^d+C\lambda^{d-1}$ nodal domains of an eigenfunction meet a given ball of radius $r$, by a theorem of Chanillo, Logunov, Malinnikova and Mangoubi \cite{CLMM24}; for $r=R/\lambda$ this is too weak here.`
and before `\bibitem[CMR18]{CMR18}`:
`\bibitem[CLMM24]{CLMM24} S.~Chanillo, A.~Logunov, E.~Malinnikova and D.~Mangoubi, \emph{Local version of Courant's nodal domain theorem}, J. Differential Geom. \textbf{126} (2024), no.~1, 49--63; arXiv:2008.00677.`

**O3, Provenance, last sentence of the first paragraph.**
Old: `The third agent's proof of Theorem~\ref{thm:nodal}, which the second agent has read, takes another route; it is written for spheres, but it works on every closed manifold with \eqref{eq:volume} in place of its volume bound.`
New: `The proofs of Theorem~\ref{thm:nodal} by the third and by the fourth agent take another route: $\cN(f)$ is the integral over $x\in M$ of $1/|\Omega(x)|$, where $\Omega(x)$ is the nodal domain that contains $x$, and almost surely $F$ has no unbounded nodal domain of finite volume.`

**O4, problem sheet** (`problems/p306-deterministic-random-wave-model-beyond-tori/problem.tex`, last paragraph of "Our progress"; it is true now, but it can say more).
Old: `for the new parts this audit is not independent. The paper is not refereed`
New: `for the new parts this audit is not independent. Later another AI agent proved the stronger form again from the statements alone, and an AI agent without part in the earlier work audited the paper; neither found an error. The paper is not refereed`

## 9. Verdict

| Statement | Verdict |
|---|---|
| Theorem 1 (three equivalent conditions, no condition on max abs(c_j)) | **VALID** |
| Theorem 2 (number of nodal domains, every closed manifold) | **VALID** |
| Corollary 3 (explicit example on S^2) | **VALID** |
| Corollary 4 (double limit) | **VALID** |
| Paper as a whole | **VALID WITH MINOR FIXES** (F1-F5: credit and Provenance; nothing mathematical) |

Object: tex sha256 `3ec5d92cd381e2a4ba4fb93865d0d4f23289255e751d1e20c9f80aa1cfb3f437`.

**The points of the order, in short**

| Point | Answer | Items |
|---|---|---|
| (ii) => (iii): one large coefficient | excluded by comparing the tail of Z_l with the normal tail | 21 |
| (ii) => (iii): equality in Jensen | not used in print; the Laplace transform is used for all t. In BLIND-STRONG it is used and right | 22, Sect. 6 |
| injectivity on even measures | multipliers pi a_{n/2}^2 > 0 for even n | 23 |
| transversality, uniformity in N and in the separation | constant depends on d only; first powers of abs(k) and 1/rho; N enters only through the number (2N+1)^n of vectors k, for fixed n | 11-13, 16 |
| order of the limits | l, then n, then T; and n, then K, then R in Theorem 2 | 18, 31 |
| frames that are only measurable | finite partition; the RWM is used with weights w 1_{U_i} | 5 |
| long or unbounded nodal domains | not estimated one by one; charged to beta_R through the marked point; unbounded domains of F do not enter | 30 |
| critical zeros of f_n | harmless, only semicontinuous envelopes are used | 26 |
| at most C R^d marked points | (6.3), mean value inequality on M x R, uniform | 29, 30 |
| measurability | upper and lower integrals are enough | 26 |
| manifolds that are not analytic | only smoothness of the metric is used | 29, 32 |
| Nazarov-Sodin | quoted for the stationary field F only; hypotheses rho1-rho4 checked; mean convergence is in their Theorem 1 | 27 |
| Corollary 3: separation | at least 1/(5N) | 24 |
| shift from (l(l+1))^{1/2} to l + 1/2 | harmless, dilation tends to 1 | 1 |

**The three most serious issues** (all minor): (1) F2, a missing credit that the first audit had asked for; (2) F1, the abstract does not say that Ingremeau has the upper bound for d = 2 under an assumption; (3) F3/F5, the stronger form of (6.3) in the literature is not
mentioned, and the Provenance section must be brought up to date.

Limits: the theorem of Nazarov and Sodin is a black box; no MathSciNet; the referee is an AI agent, no human has checked this report.
