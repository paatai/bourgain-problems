# P218, audit 5B: second independent audit of the complete proof (almost-periodic solutions, random NLS)

Status: complete (22 December 2026, 15:11 UTC). Verdict on Theorems A and B in Section 6: VALID WITH MINOR FIXES. (Theorem C: separate report AUDIT5C.md.)

Audited text: `audit5/CONSTRUCTOR5-frozen-1410.md`,
sha256 a0b25a68b0db4fcd5a0c2f5c2cb9651132941bd4c4fa30c248ac7aef3362dfed (checked four times, last at 15:04 UTC: the file on disk has this checksum).
Independence: I did not open AUDIT5.md, the other AUDIT*.md / CONSTRUCTOR*.md files, or paper-draft.
Written by an AI agent (hostile referee). No human has checked this audit.

## 1. Claim as stated

Equation: i u_t = eps Delta u + V u + lam |u|^{2p}u on Z^d, d >= 1, p = 1,2,..., lam real. V_x independent, density <= D_0, |V_x| <= V_*.

**Theorem A.** There is eps_0(d,D_0,V_*) > 0 such that for 0 < |eps| <= eps_0, all lam, p and almost every V: there are sites j_1,j_2,...,
rho_i > 0, omega in R^N with k.omega != 0 for all finitely supported integer k != 0, and a continuous injective U : T^N -> l^2(Z^d) such that
all u(t) = U(theta+t omega) solve the equation; they are Bohr almost periodic, the orbit closure is homeomorphic to T^N, the Fourier-Bohr
coefficient of u_{j_i} at omega_i is not 0 for every i; |omega_i-V_{j_i}| <= |eps|; the norm of U can be made arbitrarily small; (d) with the
same sites this holds for rho_i = tau_i rho_i^0 for a set of tau in [1,2]^N of product measure >= 1-kap.
**Theorem B.** The same with b < infinity frequencies, U real analytic, |U_x| <= C exp(-|x|/2).

Quantifiers. Correct as a statement for *fixed* (eps,lam,p): the null set of V depends on them (L_0 depends on eps, lam, p). Quantitatively
the solutions are extreme: j_i is one of the points 10kR_{i-1}e_1, R_i = L^{2^i}, and rho_i is smaller than every power of 1/|j_i|. With
the constants that I could justify (script t4: L about 10^5, kap of the order of 10^4) already rho_1 is below 10^(-100000). The theorem is qualitative.

## 2. Does it answer the sheet's question

| source | text | Theorem A |
|---|---|---|
| Bourgain-Wang 2008, end of Section 1 (quoted on the sheet) | "the present method, as it stands, does not yet extend to the construction of almost-periodic solutions"; "we will need more informations on the spectrum of the linear operator" | **Yes** for small eps, every d: almost-periodic solutions exist, a.e. V. The announced "informations on the spectrum" are not needed. (The sheet uses the arXiv wording; the audited text quotes the journal wording, "to a construction of almost-periodic solutions", "more information on the spectrum of the linear operator H": both quotations are correct.) |
| the same paper, Section 1 | "almost-periodic (infinite number of frequencies)" | the notion used in Theorem A is this one (even stronger: independent frequencies, embedded torus T^N) |
| sheet, second half of the question | "Diophantine properties of Anderson eigenvalues" | **Not answered**, it is bypassed: the parameters are V_{j_i} and all divisors contain some omega_i. This must be said |
| Bourgain, Illinois J. Math. 50 (2006) 183-188, Problem (b) (not cited on the sheet, not cited in the text) | for eps != 0: "Construct time periodic solutions (1 dimensional tori), quasi-periodic solutions (finite dimensional tori), almost-periodic solutions (on a full set of frequencies)" | **Not answered in this form**: Theorem A excites only a very sparse set of sites, chosen depending on V; tori of full dimension (one mode per lattice site) are not obtained |

So: the literal question of the JEMS paper is answered positively for small |eps|; the stronger form of 2006 (full set of frequencies) and the
arithmetic question on the eigenvalues stay open. (I read the 2006 paper only through the text extraction of a search engine; there the slash
of "eps != 0" is lost, but the case eps = 0 is the Theorem 1.1 stated just before, so the meaning is clear.)

## 3. Step-by-step check

Notation of the text. "e" is the small number of Prop. 6. n_X = |X|. I rederived every formula by hand; numerical controls t1-t10 are in Section 4.

### 3.1 Section 1 of the text (linear estimates)

1. **Lemma 1. OK.** int_{-1}^{1}|t|^{-1/2}dt = 4, Schur complement with the factor eps^2, induction over |Lam|, base case x' = y included.
2. **Lemma 2. OK.** psi off x is -eps psi(x)(K-E)^{-1}chi, so F'(E) = |psi(x)|^{-2} and |psi(x)|^{3/2}|psi(y)|^{1/2} = F'(E)^{-1}|eps((K-E)^{-1}chi)(y)|^{1/2};
   change of variables v = F(E) between the poles; Lemma 1 for Lam\x at fixed E, Tonelli. Eigenvalues with an eigenvector not vanishing at x are
   simple for all but finitely many V_x, so the sum does not depend on the choice of the basis, a.s.; S(x,y) is then a.s. a Borel function
   (one sentence missing in the text). Cauchy-Schwarz and Chebyshev correct; valid for every finite set, in particular Lam_m\S_m.
3. **Good sites, Lemma 3. OK.** (a) f(E)-f(E') = -eps(E-E')G(E)G(E')chi; e^{-8(a+b)} <= e^{-6D}e^{-2(a+b)} for a+b >= D absorbs the polynomial. (b) direct.
   (c) h = v_j-id has Lipschitz constant and size <= 1/2, extension from G* (a set without structure) by McShane and truncation is legitimate;
   P(bad) <= 2D_0 E|I\G*| <= C|eps|^{1/8}, uniform in the scale l. The event "good" is measurable (E is an eigenvalue of H_B: finitely many continuous branches).
4. **Lemma 4. OK.** Uz = z-(ct/(1+c))(e+phi), <phi,Uz> = ct-ct = 0, |Uz|^2 = |z|^2-2c^2|t|^2/(1+c)+2c^2|t|^2/(1+c). Since (H_B-E)phi = 0 only
   <z-ae,(H_B-E)(z-ae)> remains; this gives exactly M^{[j]}. M^{[j]} is localized *at j* (both indices); this is what the weights need later.

### 3.2 Section 2 (Hamiltonian formalism)  [item D]

5. **Signs, gauge invariance, real coefficients. OK.** {zeta,conj zeta} = -i for zeta = (rho+y)^{1/2}e^{-i theta}, same as {z,conj z}. Coefficients of the
   Hamiltonians real, of F imaginary; {P,F} real again. (2.1) correct.
6. **Norms, (2.2), (2.3). OK.** |fg|^* <= |f|^*|g|^*. Degree m gives r^{m-2} in all four parts. In w = w_0^t every contribution is c e^{at}, c >= 0, a of any
   sign, hence convex in t.
7. **Lemma 5. OK.** (i) sup n e^{-kn} <= 1/k. (ii) loss (16/9). (iii) The two first-order pieces lose kap and tau+kap >= sig/2; in {d_xG,d_x'F} both
   derivatives in (theta,y) are paid once by kap, once by sig/2; the z-part uses w >= 1 and gives the factor 2n_X in N. (iv) n^n <= e^n n!, |G|_{sig/2} <= 2|G|_0.
   (v) |F| <= sig/8, velocities, complex times |t| <= 2; so the Taylor series in t is the Lie series and converges for |t| <= 1. Sums 2f/(1-f) <= 4f, 2/(1-f) <= 4.
   The Lipschitz part is carried along because all operations are sums and products of coefficients. No structure of Pi is used.

### 3.3 Section 3 (Proposition 6)  [items B, C]

8. **Homological equation. OK.** {N,F} = -omega.F_theta + i sum((Az)_x F_{z_x}-(A conj z)_x F_{conj z_x}); k = 0 and degree <= 2 leaves only const, y_i, conj(z_x)z_y.
9. **(3.2). OK.** 1+4n+16n^2 <= 21n^2 with n = |Lam| functions of the 2n numbers nu in {mu_a} u {E_n} (I count 1+2(2n)+4(2n)^2; correct). For two points of Pi on a line
   parallel to the axis i, |k_i| = max|k_l|: |d(xi)-d(xi')| >= (|k_i|-|k_i|/8-1/8-1/8)|Delta| >= (5/8)|Delta|. So the slice of {|d| < gam} has diameter <= (16/5)gam. Only
   the restriction of d to Pi is used, no extension and no derivative; d is continuous on Pi, so the sets are measurable. k is any vector != 0, so
   also k = 2e_new, k = e_i-e_l are covered; there is no condition with k = 0.
10. **Bootstrap, in my own words. OK.** Let L_k B = -kap B+s1 AB+s2 BA = Y, A = H_0+M, with w_x w_y|Y_xy| <= D. Nothing is known about the localization of the
   eigenvectors u_a of A; only the eigenvectors psi_n of H_0 are localized, near x_n, with rate 4 > a. The matrix M is not small, but it carries the full weight:
   w_x w_y|M_xy| <= 1. So "psi_n localized + weight at x_n" can be exchanged with "weight at x" at the cost Q^C, and w(x_n) norm(M psi_n) <= Q^C.
   Round 0: in the basis (u_a,u_b) the equation is diagonal: norm(B) <= Q D/gam, no weight. Round 1: apply the equation to psi_m only on one side:
   (-kap+s2 E_m+s1 A)B psi_m = Y psi_m - s2 B(M psi_m): the right side has the full weight w(x_m), because M psi_m has it; the inverse costs 1/gam with the *mixed*
   divisor -kap+s1 mu_a+s2 E_m. The same for B^T. Round 2: test with psi_n and psi_m; in the two error terms (M psi_n, B psi_m), (B^T psi_n, M psi_m) both factors
   carry their weight. Result Q^C D/gam^3. The argument would fail if M were only short-ranged, but it is localized near S in both indices (step 4, and (N2) for the M^).
   The mixed divisors are functions of the same type as before (E_n does not depend on xi at all), so to impose them costs nothing.
11. **Lipschitz constants. OK.** -k.om dB+s1 A dB+s2 dB A = dY+(k.d om)B'-s1 dM B'-s2 B'dM, divisors at both points are >= gam, weighted size of the right side <= Q^C K gam^{-3}D|xi-xi'|; result Q^C K gam^{-6}D.
12. **Count. OK.** sum_k D_k e^{s|k|} <= CQ^2 e (for the degree-0 terms the factor k_i of P_theta is used), |F| <= K^2Q^C e^{0.94} <= e^{0.9}; K, Q, 1/sig are <= e^{-1/kap_0} up to logarithms.
13. **New Hamiltonian. OK.** (d/dt)(N+(1-t)[R]+tR)∘X^t = {(1-t)[R]+tR,F}∘X^t. Three pieces: e^{-0.6+0.94+1} = e^{1.34}, e^{-0.6+2} = e^{1.4}, e^{1.3}; sum <= e^{1.25}. omega^, M^ <= e.

### 3.4 Section 4 (scheme)  [items A, B, E, F, G]

14. **Scales, (4.1). OK.** (5/4)^{10} = 9.31 >= 8; e_{m,n_m} in (e_{m+1}^{2.5}, e_{m+1}^2]; r_{m+1} = r_m(e_{m,n_m}/e_m)^{1.2}; upper bound e_{m+1}^{2.4}, lower bound e_{m+1}^{5.4}, both inside
   [e^6,e^{1.8}]. Theorem B (b_m constant): e_{m+1} = e_m^2, n_m = 7. s_{m-1}-s_m = 16 sig_m.
15. **Sites, (4.2), weights. OK.** |j_i| <= R_i/4, dist(B_i,Lam_{i-1}^+) >= 8R_{i-1}-1; a later site is never the nearest one for points of Lam_m^+.
16. **Logic of the parameters (A). OK; I could not break it.** Fix the *deterministic* sites j_1..j_m.
   - Before stage i the site j_i is outside Lam_{i-1}^+, V_{j_i} is only in the untouched far Hamiltonian. After O_i the number V_{j_i} does not occur any more: it is
     replaced by v_i(xi_i) in M^{[i]} and by xi_i. The set G*_i depends on V on B_i\{j_i}, and B_i contains no other site of S. Later sites are outside Lam_m.
   - So by induction all objects of the stages <= m (Pi, Pi^+, omega, M, P, F, the numbers E_n, psi_n) are functions of (V on Lam_m\S_m, xi_1..xi_m, tau). The operators H_{Lam_m'\S_m'},
     m' <= m, contain no V_{j_i} at all. tau is fixed, C_psi is a deterministic number.
   - Given V off S_m, V_{j_i} = v_i(xi_i) coordinate by coordinate, each v_i 2-Lipschitz, density of (V_{j_i}) <= D_0^m. Hence P(all j_i good, xi in Pi_m\Pi_m^+ | V off S_m) <= (2D_0)^m|Pi_m\Pi_m^+|.
   - "First good candidate" is a dangerous random choice (it depends on V_{j_i} itself), but it is not used in this estimate: the event is summed over all <= L^{2^m-1} <= R_m possible S_m. OK.
   - Joint measurability: coefficients are obtained from V, xi, tau by rational functions, eigenvalues, countable sums and limits. The text says this in one sentence; it is enough, but should be expanded.
17. **Lemma 7 (E). OK, all four parts, w = 1 and w = w_m, all p >= 1.** Exponents of r (rho = r^{4/3}): d/dy: rho^p; r^{-2}d/dtheta: rho^{p+1/2}r^{-1}, because |zeta|^2 = rho+y and
   |h|^2 do not depend on theta, only the cross term 2Re(zeta phi conj h) does; r^{-1}w d_x: rho^{p+1/2}r^{-1}, with w A <= C rho^{1/2}; w w' d_x d_x': rho^p, with (wA)^2A^{2p-2} (needs p >= 1).
   Worst: rho^{p-1/4} <= rho^{3/4} <= 2r <= 2e_m^{1.8}. T_m: factor e^{-6l}, weights cost e^{l+1}, so r^{-1/3}e^{-5l}. The exponent 4/3 is a real compromise (rho >= r^{2} for the root, rho^{p+1/2} << r): any exponent between about 1.04 and 2 works for p = 1 (one needs 1.8(1.5 beta-1) > 1 and beta < 2).
18. **Hypotheses of Prop. 6 at every step. OK.** e_m <= (sig_m/Q_m)^{kap_0} if kap >= kap_0(kap_1+1), kap_1 = 5d/2+3 is enough for Q_m. (N1), (N2): M^{[i]} depends only on xi_i, weights
   e^{2a|x-j_i|} against e^{-5(...)}; old M^ have been measured with larger weights w_m' >= w_m. Induction order kap_0 -> kap_1 -> kap -> L_0, no circle.
19. **Lemma 8 (F). OK.** {Gam,F} contains only z_{x'}^± times F_{z_x}, |x| = R_m, x' outside. w_{m+1}(x')/w_m(x) <= exp(a_{m+1}(D+1)-a_mD), D = dist(x,S_m) >= 3R_m/4: gain exp(-2^{-m-2}D). With the *same* exponent there
   would be no gain at all (confirmed in t9). All other parts (theta-derivative, derivative in x_1, mixed second derivatives) have the same factor or a better one because w_{m+1} <= w_m on Lam_m. Later steps of
   the stage: P_{(nu+1)} = P_{(nu)}∘X_F+(Gam∘X_F-Gam), the generators F_{m,nu} act on Lam_m only, Lemma 5 is used on Lam_m^+ (Q_m is chosen for that), total factor 10*4^{10}(r_m/r_{m+1})^2 <= e_{m+1}^{-12} up to a constant.
   In stage m+1 P_m^{bd} is an ordinary part of P_{m+1}, measured with w_{m+1}, size e_{m+1}^2, and Lam_m^+ does not meet B_{m+1}: harmless.
20. **(I_m) => (I_{m+1}). OK.** The quadratic forms H_{Lam_m\S_m}, Gam_m, H_{Lam_m^c} add up to H_{Z^d\S_m}, O_{m+1} acts only in B_{m+1}; new z-derivatives with w_{m+1} by (2.3). The identity (4.3) was checked numerically for m = 1, 2 (t10).
21. **One L_0 for all m (G). OK.** All conditions compare powers of R_m with exponent O(m) and exp(-2^{-m-3}R_m) or exp(-R_{m-1}); R_m = L^{2^m}. They get easier with m; the critical one is T_1 (t4).
22. **Prop. 9. OK.** F1: independent events in disjoint balls. F2: R_m sets times R_m^{-2}. F3: R_m^{Cb_m}e_m^{1/100} = R_m^{(C-kap/100)b_m}: the factor b_m in the exponent of e_m is what beats (2K+1)^{b_m}|I|^{b_m}(2D_0)^{b_m} for b_m -> infinity. Total <= 5/L.

### 3.5 Section 5 (limit)  [item H]

23. **Weight w = exp(dist(.,S)/2), (5.1). OK.** The input of O_m∘Phi^(m) stays in D_w(s_{m-1},r_m) because O_{i+1} does not touch Lam_i^+; induction downwards from m'.
24. **(5.2), convergence. OK.** 1/2+1/4 = 3/4 < s_m, |t| <= 1/(4dd): |h(1)-h(0)| <= A 4dd/(1-4dd) <= 8dd A. Domination by A in l^2, uniform in theta in T^N. For T^N continuity in the product topology follows from uniform convergence of functions of finitely many theta_i.
25. **Limit in the equation. OK.** X_H(U_m) = sum omega_i^m d_iU_m+E_m, E_m <= 2e'A_x in Lam_m, <= r_{m+1}e' on the boundary layer, zero elsewhere; X_H locally Lipschitz on l^2; integral form; omega^m -> omega coordinatewise suffices.
26. **k.omega != 0. OK.** K_{m,0} -> infinity, |k.omega^{(m)}| >= e_m^{1/100}, later changes <= 20K e_m. Finitely supported k is the right set: it is the dual group of T^N.
27. **Injectivity, (5.3). OK.** h_{i,m} depends on m variables, m dd_m summable; index i with |theta_i-theta_i'| >= M/2; 0.28M > M/100. Homeomorphism by compactness.
28. **Kronecker-Weyl on T^N, Bohr almost periodicity, coefficients >= rho_i^{1/2}(9/10-1/100), not quasi-periodic. OK.**
29. **Almost every V; (d). OK.** L = 4^n, Borel-Cantelli; for (d) Fubini in (V,tau), sites and r_i do not depend on tau.
30. **Theorem B. OK.** In stages without opening the new terms are g(|z_x|^2) only; |U_x| <= C exp(-dist(x,S)/2); uniform convergence in |Im theta_i| <= 1/2.

### 3.6 Is it trivial or empty (item J)? No.

31. A nonzero solution with eps != 0 cannot be supported on finitely many sites: take a point x of the support with maximal x_1; at x+e_1 the equation reads 0 = eps u_x. (For eps = 0 almost-periodic solutions are trivial, for eps != 0 not.)
32. For an almost-periodic function with only finitely many independent frequencies the frequency module is finitely generated. Here omega_i has a nonzero Fourier-Bohr coefficient for every i and the omega_i are independent, so infinitely many frequencies are really there.
33. The good event is not empty and the constants are consistent (t4 gives explicit L). The solutions are not limits of finitely many "breathers without interaction": T_m and Gam_m couple them; the coupling is tiny, but the divisors are treated.
34. **Remarks of Section 6 of the text: OK** (eps_0, L_0, sizes). "Uncountably many solutions": correct; the clean invariant is lim (1/T)int|u_{j_i}|^2 = rho_i(c_i^2+O(dd_i)), it determines tau_i up to O(dd_i).

**Result of Section 3: no GAP, no ERROR.**

## 4. Computations (all my own scripts, folder `audit5b/`, one core; each runs in less than 2 minutes)

| script | what is tested | result |
|---|---|---|
| `t1_lemma34.py` | Lemma 3(b), v_j' = 1+norm(f)^2, Lemma 4 (unitarity, formula for M^{[j]}), d = 1 and 2, eps = 1e-3 .. 1e-5 | identities hold to 1e-16; weighted constants of f and M bounded in eps |
| `t2_homological.py` | the equation of step 10 with non-diagonal A, 40 sites, weights exp(0.75 dist), divisors 1e-1 .. 1e-6 | identities of the bootstrap 1e-15; weighted size of B about 1/gam (text: 1/gam^3), of dB about 1/gam^2 (text: 1/gam^6). So the text is generous |
| `t3_norms.py` | Lemma 5(iii) on 400 random pairs; Lie series against the integrated flow at complex points; exact norms of Y_m (with Lipschitz part) for p = 1,2,3, both weights; T_m | ratio <= 0.007; 1e-17; exponents of r in the four parts are 4p/3, 4(p+1/2)/3-1, 4(p+1/2)/3-1, 4p/3 as in step 17; max part / rho^{p-1/4} bounded |
| `t4_scales.py` | every inequality "for L >= L_0", explicit generous constants, m = 1..40, d = 1,2,3, b = 1, 3, infinity | one L (10^4.8 .. 10^5) works for all m; critical: T_m at m = 1; n_m in {7,..,10} |
| `t5_direct.py` | the statement itself, d = 1, 29 sites, eps = 0.02, p = 1, lam = 1, 1 -> 2 -> 3 frequencies, Newton for the Fourier coefficients (independent of the scheme), 4 seeds | residual <= 4e-16; integration of the equation to T = 2000 follows U(theta+t omega) to 1e-10; Fourier-Bohr coefficients as prescribed; opening a new mode changes the old torus by 1e-18 .. 7e-8 |
| `t6_kamstep.py` | opening + Prop. 6 on explicit polynomials (up to 12000 monomials), one and two modes | only the allowed k = 0 terms; homological residual 1e-20; integral formula for P_+ exact; new norm e^{1.30} .. e^{1.31} (text: <= e^{1.25}) |
| `t7_localization.py` | Lemmas 1, 2 by Monte Carlo (20000 samples), the identity behind Lemma 2 with 80 digits, P(site good) | ratio measured/bound 0.68, 0.16, 0.08; identity 1e-18; P(good) >= 0.91 for eps = 1e-3 |
| `t8_measure.py` | (3.2) by sampling xi, b = 1,2,3, M(xi), omega(xi) that saturate (N1); slices | excluded fraction is linear in gam and 40 to 200 times below (3.2); every divisor is monotone in xi_i, slowest speed 0.66 (text 0.625) |
| `t9_boundary.py` | Lemma 8 with 50 digits, boxes R = 10 .. 25 | {Gam,F}/(eps F) follows e^{-2^{-m-2}D} for w_{m+1}; with the unchanged weight w_m it stays about 2: the decrease of a_m is really needed and really suffices |

| `t10_induction.py` | the bookkeeping identity (4.3) for m = 1 and 2 (O_1, flow of a random gauge invariant F of degree <= 2, O_2; matrices of Lemma 4, T_m, Y_m, Gam_m), d = 1 (35 sites, eps = 0.05, 0.2), d = 2 (481 sites, eps = 0.05), random points | difference = the constant xi.rho, largest deviation 1.0e-15 |
| `t11_arxiv_search.py`, `t12_arxiv_search2.py` | metadata search with the arXiv API, 24 queries (Section 5) | see Section 5 |

Not tested numerically: a full two-stage run with the constants of the text (impossible: L about 10^5).

## 5. Literature check

How I searched: web search; the sources below; 24 queries to the arXiv API on titles and abstracts (386 different papers, `t11`, `t12`), last on 22 December
2026. "Read" = I read the relevant pages in the source or in a text extraction; "abstract" = only the abstract page was accessible. **I found no earlier or
parallel proof of the existence of almost-periodic solutions for the random NLS with eps != 0.** An abstract cannot prove that a paper does *not* contain
something, so this is "no proof found", not "there is none".

### 5.1 The question and its history

- **Bourgain-Wang, JEMS 10 (2008) 1-45 (read).** nu < infinity frequencies, fixed sites, probability -> 1 as eps+delta -> 0. All quotations of the frozen text are correct.
  One sentence before the quotation gives a reason that the text omits: the starting point of their perturbation is i u_t = V u, not the operator with hopping. It
  is fairer to mention it.
- **Bourgain, Illinois J. Math. 50 (2006) 183-188, doi 10.1215/ijm/1258059474 (read in an extraction).** States the problem in a stronger form, "almost-periodic
  solutions (on a full set of frequencies)" for eps != 0. The frozen text does not cite it. **It must be cited**, with the remark that Theorem A does not answer this form.
- **Froehlich-Spencer-Wayne, J. Stat. Phys. 42 (1986) 247-274 (abstract; the paper is paywalled).** The obvious candidate for "already known since 1986". Their theorem is
  for eps = 0 (random uncoupled oscillators + short-range *quartic* coupling, no quadratic hopping). Five witnesses: Bourgain 2006, Theorem 1.1
  ("Consider (1.2) with eps = 0"); Bourgain-Wang 2008 ("not feasible"; "typically corresponds to perturbation of integrable Hamiltonian systems");
  Johansson-Kopidakis-Aubry arXiv:1007.1912 ("only in a special family of modified random DNLS-type systems not including eq."); Aubry arXiv:2212.05771, 3.1.1 (the case with
  complete Anderson localization is only *conjectured* there); Cong-Shi-Zhang arXiv:2303.01077, p. 2: "the full dimensional KAM tori were constructed in the case eps = 0 for
  most v. Later, Bourgain-Wang proved the existence of finitely dimensional KAM tori ... in the case of 0 < eps+delta << 1".
  *One witness against:* X. Yuan, arXiv:1212.4559, says that the FSW theorem "can also be applied to the discrete nonlinear Schroedinger equation with a random potential"
  with Delta. This contradicts the other five and is imprecise, but a referee can quote it. The paper should have one sentence on it. Somebody with access should read Section 4.2 of FSW.

### 5.2 Papers that must be cited or checked

| paper | status | relation |
|---|---|---|
| H. Cong, Z. Liu, Z. Zhang, J. Zhao, J. Stat. Phys. 193 (2026) 132, doi 10.1007/s10955-026-03701-3 (23 Sept 2026) | abstract, reference list, appendix | "for any fixed potential V, there are plenty of full-dimensional KAM tori in infinite-dimensional Hamiltonian systems with short-range interactions". Very probably without quadratic hopping: (i) with hopping and V = const the linear part has absolutely continuous spectrum; (ii) in arXiv:2303.01077 two of the authors use the words "fixed v", "short range" for the case that "the discrete Laplacian part is replaced by short-range interacting Hamiltonians"; (iii) it does not cite Bourgain-Wang 2008. **Must be checked by someone with access before a claim of novelty is published** |
| W. Liu, W.-M. Wang, CMP 405 (2024) 272, arXiv:2201.00173 | read | d = 1, every disorder, finite b |
| J. Geng, Y. Sun, W.-M. Wang, J. Math. Phys. 64 (2023) 032701, and Potential Analysis 65 (2026) | abstracts | finite dimension; the second with eps_n decaying in n. The first is missing in the text |
| Y. Shi, W.-M. Wang arXiv:2405.17513; W.-M. Wang, Canad. Math. Bull. 2026; S. Hu, Y. Sun arXiv:2603.09243 | read / abstract / read | finite dimension. Hu-Sun name the almost-periodic case as open ("could then also be investigated"): quotation correct |
| S. Liu, Y. Shi, Z. Zhang, arXiv:2502.16397 | read | nonlinear Maryland model: "It would be very interesting if one could prove the existence of almost-periodic solutions". Good evidence that the question was open in the sister model in 2025; add it |
| J. Poeschel, CMP 127 (1990) 351; ETDS 22 (2002) 1537 | through quotations / abstract | no quadratic hopping / one mode after the other on a finite interval; cited correctly |
| J. Bernier, B. Grebert, T. Robert, arXiv:2412.11845 and note 2505.10051 | read in part | NLS on the circle: tori homeomorphic to T^N with independent frequencies, sparse modes, "opening" step, no external parameters. **Closest in architecture; must be cited** |
| E. Fontich, R. de la Llave, Y. Sire, J. Differential Equations 259 (2015) 2180, arXiv:1406.1091 | abstract | almost-periodic breathers in lattices, placed far apart one after the other. Must be cited |
| G. Huang, arXiv:2612.03140 (2 Dec 2026) | abstract | generalized Benjamin-Ono, one high mode at a time, T^N, independent frequencies. Parallel method, other equation |
| R. Bottini, L. Corsi, arXiv:2612.20670 (13 Dec 2026); Z. Tong, Y. Li, arXiv:2508.13501 | read | infinite lattices with twist, no random linear hopping / summable couplings |
| Y. Wu, X. Yuan, arXiv:1810.03135; D. Dolgopyat, B. Fayad, J. Paradela, arXiv:2605.15928; H. Cong et al., arXiv:2607.10259 | read in part / abstracts | perturbations of integrable systems, not this equation |
| S. Aubry, arXiv:2212.05771; M. Johansson et al., arXiv:1007.1912 | read in part | conjecture and numerics for such tori with hopping. Aubry should be cited |

### 5.3 What is new, if 5.2 is confirmed

New: existence of almost-periodic solutions with infinitely many independent frequencies for eps != 0. *Not* new: opening of modes one after the other with quickly
decreasing amplitudes (Poeschel 2002; Bourgain 1996; Bernier-Grebert-Robert; Fontich-de la Llave-Sire), and random potentials at the excited sites as parameters
(Bourgain-Wang). New in the method: the parameters V_{j_i} together with normal operators that do not contain them, for infinitely many modes in growing boxes, and
the mixed-divisor bootstrap for the weights.

## 6. Verdict

**VALID WITH MINOR FIXES.** Theorems A and B are proved. In the frozen text I found no gap and no error; no estimate and no constant has to be changed. I read the
whole proof four times and rederived every step; items A-H and J of the order are OK, item I (tests t1-t10) found no contradiction.

### 6.1 The fixes

1. *Scope.* Say in the abstract that the excited sites are sparse and are chosen depending on V, that rho_i is smaller than every power of 1/|j_i|, and that eps is small. Cite Bourgain
   2006 and say that "a full set of frequencies" (one mode per lattice site) is not reached.
2. *Second half of the question.* Say that the Diophantine properties of the Anderson eigenvalues are avoided, not proved.
3. *Quantifiers.* "For every fixed eps, lam, p there is a null set of V": the null set depends on them, because L_0 does.
4. *Measurability.* (a) Lemma 2: for a.e. V_x all eigenvalues with psi(x) != 0 are simple, so the sum does not depend on the eigenbasis and is a Borel function almost surely. (b) (F3), Prop. 9,
   part (d): the sets Pi_m, Pi_m^+ are Borel in (V,xi,tau), by induction (coefficients of P, F are limits of rational functions; eigenvalues are continuous). One paragraph.
5. *Notation.* "e" is the small number of Prop. 6 and exp(1) in the same section; K has three meanings (operator in Lemma 2, cut-off in Prop. 6, exponent in Theorem A(b)).
6. *Citations.* The entries of 5.2 marked "must", and one sentence on the remark in arXiv:1212.4559.
7. *Section 6 of the text,* "uncountably many": the clean invariant is lim (1/T) int_0^T |u_{j_i}|^2 dt = rho_i(c_i^2+O(dd_i)); it determines tau_i up to O(dd_i).

### 6.2 Not covered

Large eps in d = 1; excited sites given in advance; a full set of frequencies; positive measure of initial data; Diophantine properties of the eigenvalues; bounds uniform in eps, lam, p.

### 6.3 A sentence that I would accept in public

> For every d and p, every real lambda and every sufficiently small eps != 0, and for almost every bounded random potential with independent values of bounded density, the nonlinear random
> Schroedinger equation of Bourgain and Wang has small, spatially localized, almost-periodic solutions with infinitely many rationally independent frequencies. They fill invariant
> infinite-dimensional tori built on a sparse set of sites that depends on V. This answers, for small hopping, the existence question at the end of Section 1 of their paper of 2008. It does not give
> tori on a full set of frequencies (Bourgain 2006), and it says nothing about Diophantine properties of the eigenvalues. We know of no earlier proof (search up to 22 December 2026). The proof was
> written and checked by AI agents; no human expert has checked it yet.

### 6.4 Three most serious issues

1. *Scope* (fixes 1, 2): the literal question of 2008 is answered, the stronger form of 2006 and the arithmetic question are not.
2. *Novelty* (5.2): Cong-Liu-Zhang-Zhao (J. Stat. Phys., Sept 2026) and Froehlich-Spencer-Wayne (1986) were accessible only as abstracts; everything indicates "no quadratic hopping", but a
   person with access must confirm it.
3. *Presentation* (fixes 3-5): fixed (eps,lam,p), measurability, notation.
