# P306, random wave model on round spheres: hostile audit, round 1

Referee report, 22 December 2026 (UTC). Protocol: `source/hunt-2026-12-20/AUDIT_PROTOCOL.md`. The audited text and this report were both written by AI agents
of the project. No person has checked either of them.

Audited file: `CONSTRUCTOR.md`, sha256 `d3ea274fbe0b91f6645cb9e13c4a186b9dd084a471e3d50f93762280877273cc` (state of 09:22 UTC), with `NOTE.md` and `code/checks.py`. The
line-by-line check was made on the state of 08:32 UTC (sha256 `ed8752f72831daff...`). The author's log says that only Section 7 was changed after that. I read the complete new
text again; Sections 0 to 6 are as I had checked them.

**Not part of the claim:** the nodal-count numbers of Section 7 (`code/nodal.py`). The author withdrew the first numbers at about 09:00 UTC and put in the numbers of a rerun
at 09:22 UTC. As instructed, I checked neither. No proof uses them.

**Verdict: VALID WITH MINOR FIXES.** Theorems 1 and 2, Corollaries 3 and 4 and all lemmas are correct as stated. I found no error and no gap in the proofs; a few one-line
justifications are missing. The fixes concern credit, scope and side remarks. They change what may be said in public.

The three most serious issues:

1. **Scope.** The literal sentence of Bourgain is answered, by functions that are built by hand: N(l) = l^{o(1)} zonal functions in an eigenspace of dimension about l^{d-1}.
   They are Gaussian at typical points only. All their moments of order p > 2d/(d-1) tend to infinity, so already the fourth moment for every d >= 3. The arithmetic
   hyperbolic case, Hecke eigenfunctions and other natural bases, and manifolds without large multiplicities are not touched. That such sequences exist on S^d was clear
   before (random harmonics); what is added is an explicit sequence and an exact condition on the poles.
2. **Credit.** Novelty claim (2) in Section 6 (nodal count for d >= 3) is overstated. The method of Step 6 (hyperplane sections and Bezout against long thin domains) is in
   Y. Rozenshein, IMRN (online 2016), arXiv:1604.00638, Proposition 4.6, for trigonometric polynomials on T^d. He is not cited. Four more relevant works are not cited (Section 5).
3. **Statements around the theorems that must be corrected.** (a) "Moments of order >= 2d/(d-1)" are listed as not settled; for p > 2d/(d-1) they diverge for every
   choice of poles and weights. (b) "This is Bourgain's requirement": the Definition is stronger (every base set instead of the whole manifold). (c) The heading of Step 6 says that spherical harmonics are
   needed there; they are not (remark R). (d) No rate is given, and for the example N(l) = [log l] the convergence is extremely slow.

**Suggested status:** solved in the literal reading of the sheet (AI-generated proof, audited by an AI, not refereed by a person). The arithmetic hyperbolic case and natural
eigenbases stay open and should be listed as such.

## 1. Claim as stated

Notation: S^d, d >= 2, sigma = normalized measure, H_l = real spherical harmonics of degree l, M_l = dim H_l, lambda = l + (d-1)/2, p_l(<x,y>) = zonal function of H_l with
pole y and value 1 at y; F = Gaussian field on R^d with covariance int_{S^{d-1}} cos<z-z',w> dw; f^x(z) = f(exp_x(lambda^{-1} e_x z)), e_x an isometry R^d -> T_x S^d.

- **Definition (RWM).** f_l in H_l satisfies the RWM if for all k >= 0, R > 0, all bounded continuous G on C^k(closed B_R) and all w in L^1(sigma):
  int w(x) G(f_l^x) dsigma(x) -> E[G(F)] int w dsigma.
- **Theorem 1.** psi_l = M_l^{1/2} sum_{j<=N} c_j p_l(<x,y_j>), sum c_j^2 = 1, N = N(l), y_j = y_j(l), delta_l = min(1, min_{i<j} dist(y_i, {y_j,-y_j})) > 0. Assume
  (S1) log N(l) = o(log l), (S2) log(1/delta_l) = o(log l), (S3) max c_j^2 -> 0. Then psi_l satisfies the RWM if and only if
  (E) the measures (1/2) sum c_j^2 (delta_{y_j} + delta_{-y_j}) converge weakly to sigma. If (E) holds, then ||psi_l|| -> 1 and int w psi_l^2 -> int w for w in C(S^d).
- **Theorem 2.** For every sequence f_l in H_l with the RWM, (number of nodal domains of f_l)/l^d -> |S^d| nu_d, where |S^d| is the area and nu_d > 0 the Nazarov-Sodin constant of F.
- **Corollary 3 (S^2, explicit).** t_j = 2{j sqrt3} - 1, y_j = ((1-t_j^2)^{1/2} cos(2 pi j sqrt2), (1-t_j^2)^{1/2} sin(2 pi j sqrt2), t_j), N(l) -> infinity, log N(l) = o(log l):
  psi_l = ((2l+1)/N)^{1/2} sum_{j<=N} P_l(<x,y_j>) satisfies the RWM and has 4 pi nu_2 l^2 (1+o(1)) nodal domains.
- **Corollary 4.** N poles fixed, then l -> infinity, then N -> infinity: the same limits, for any fixed sequence (y_j) with y_i != +-y_j and equidistributed pairs +-y_j.

## 2. Does it answer the sheet's question?

### 2.1 Side by side

| Bourgain, arXiv:1303.2881, Section 5 (TeX source read) | Sheet P306 | Claim |
|---|---|---|
| "J_x = {D^alpha phi_x\|_{y=0}}_{\|alpha\|<B}. Consider J_x as a random vector in x in T^2. Under assumptions (D) and (I), one may then show that the distribution of (J_x)_{x in T^2} is approximatively the same as for the Gaussian random function with circular spectral measure and derive from this that N_E/E -> nu-bar." On a surface M he takes phi_x(y) = f(Phi_x(lambda^{-1}y)), Phi_x = exp_x o I_x, I_x "a linear Euclidean isometry". | Question: "Deterministic implementation of the random wave model beyond flat tori" | Definition (RWM): the law of f^x = phi_x in C^k(B_R), for all k and R, x distributed with any density w |
| "... in any case, we do not have examples at this point, other than the flat torus, where the RWM may be implemented deterministically." | What remains: "an explicit sequence of eigenfunctions with Gaussian local limits on a closed manifold that is not a flat torus." | Theorem 1 and Corollary 3 |
| "derive from this that N_E/E -> nu-bar" | - | Theorem 2 |
| "This discussion may however be of interest in the (arithmetic) hyperbolic case." "Basically, the required behavior of the (J_x)_{x in M} may here in some sense be seen as a far generalization of the Gaussian distribution conjecture of the eigenfunctions." | quoted | nothing |

Bourgain does not pose a problem in these lines. He reports that he has no other example.

**The Definition against the requirement on J_x.** The rescaled function is the same, and both ask for derivatives of all orders and for all R (Bourgain: order B = B(R, epsilon); in his Introduction R
may also grow slowly, which follows from fixed R by a diagonal argument). There is one difference. The Definition allows every density w, so it speaks about every set of positive measure; Bourgain
takes x uniform in M. So the Definition implies his requirement. For the functions of Theorem 1 the two are equivalent (remark S(a) in Section 3). On a closed manifold the
Definition is, up to the choice of base sets and frames, the local weak limit formulation (i) of Garcia-Ruiz, arXiv:2305.14906v2, Theorem 1.1 (stated there for an eigenbasis); for S^2 it is in Ingremeau,
arXiv:1712.03431v2, Section 5.4 ("for any U and any frame on U").

### 2.2 Is it a fair "deterministic implementation", or a cheat?

By Bourgain's own standard it is fair. On T^2 he also superposes explicit eigenfunctions inside one multi-dimensional eigenspace, with coefficients that he chooses. Enciso, Garcia-Ruiz and
Peralta-Salas (arXiv:2502.01291) say that his trick "exploits the high multiplicity of certain eigenvalues, a feature characteristic of integrable systems". But a referee would insist
that the following is said openly:

- **Thin families.** On T^2, for suitable energies, his Theorem 4 covers all eigenfunctions whose coefficients equidistribute, and Proposition 1 the natural function sum e(x.xi). Here only
  sums of l^{o(1)} zonal functions are covered, in a space of dimension about l^{d-1}. Nothing is said about most elements of H_l, about an orthonormal basis or about a positive proportion of one.
- **Peaks at the poles.** |psi_l(y_j)| is about |c_j| M_l^{1/2}, for equal weights about N^{-1/2} l^{(d-1)/2}. The L^2 mass still equidistributes (Theorem 1), but high moments do not converge.
  Let p > 2d/(d-1). Some |c_j| >= N^{-1/2}. For dist(x,y_j) <= 1/(2l) we have p_l(<x,y_j>) >= 1/2, and the other terms add at most C N^{1/2}(l delta_l)^{-(d-1)/2}, which is much smaller than N^{-1/2} by
  (S1), (S2). So int |psi_l|^p >= c_p l^{p(d-1)/2 - d} N^{-p/2} -> infinity. For d >= 3 this includes p = 4 (for d = 3 the fourth moment of one normalized zonal function is exactly l+1).
  For the functions of Corollary 3 (d = 2) the fourth moment is 3 + (6/pi^2)(log l)/N + o(1) (my sketch, supported by quadrature, Section 4): it tends to 3 + 6/pi^2 = 3.61 for N = [log l] and to 3 if N/log l -> infinity.
  On T^2, for coefficients of equal modulus, condition (I) (few additive relations between the frequencies) gives the convergence of every fixed moment. So the examples satisfy the random wave model as a statement about local laws, not in the
  moment form that is used for Maass forms.
- **Existence was soft.** Let f be a random Gaussian element of H_l. Its covariance p_l(<x,x'>) tends to 0 for all x' != +-x, so the variance of int w exp(i sum t_a f^x(z_a)) dsigma tends to 0, and most
  elements of H_l are close to the RWM. Ingremeau states this for S^2 as a remark (v2, Section 5.4). The content of the claim is therefore: an explicit sequence, and the exact condition (E).

### 2.3 Which reading is answered

| Reading | After the claim |
|---|---|
| Some non-flat closed manifold with explicit eigenfunctions whose local laws are Gaussian (the literal sentence; the sheet's "What remains") | **answered**: S^d, d >= 2; poles are written out for d = 2 |
| The consequence N_E/E -> nu-bar for these functions | **answered**, for every d >= 2 |
| The arithmetic hyperbolic case | **not answered**; the method cannot start there if the eigenvalues are simple, as is expected |
| "Gaussian distribution conjecture of the eigenfunctions" for natural eigenfunctions (Maass forms, Hecke eigenfunctions on S^2, a given orthonormal basis) | **not answered** |

**Correction to the sheet.** "Not a flat torus" should be "not flat". The flat Klein bottle is a quotient of a flat torus; choosing phases with a_{(m,-n)} = (-1)^m a_{(m,n)} in Bourgain's
Proposition 1 (E not a square) gives examples there at once.

## 3. Step-by-step check

Marks: OK, GAP, ERROR. "Note" = a missing line or a cosmetic point. I went through every line several times by hand.

### Preliminaries

1. **1.1 Frame. OK.** |O_u e| = |e| by direct computation; |D_u O_u| <= C/(1+|u|) and |du/dx| = (1+|u|^2)/2 give |D_x e_x| <= C/dist(x,p_0).
2. **Lemma 1(i), rescaled equation. OK.** In the coordinates z the metric is d rho^2 + lambda^2 sin^2(rho/lambda) d omega^2, the same for all x, and tends to the flat metric. The zero order coefficient
   l(l+d-1)/lambda^2 tends to 1. So the elliptic constants depend neither on x nor on l. The change of variables costs lambda^d sigma(ball of radius 2R/lambda) <= C R^d.
3. **Lemma 1(ii), reduction to characteristic functions. OK.** Tightness in C^k follows from (i) with k+1. Point evaluations determine a law on C^k(B_R). Lipschitz functions are dense in L^1.
4. **Lemma 1(iii), frame. OK** under the assumption ||f_l|| <= C_0. *Note:* the Definition says without this assumption that the frame does not matter. One line is missing: the RWM for k+1 gives tightness in
   C^{k+1}, and this replaces (i). Theorem 2 does not need it, because n_R is invariant under rotations of B_R. One should also say that the frame must not depend on l (in the proof it does not); otherwise the statement is
   false, as `BLIND.md` points out.
5. **(1.2). OK.** I read Szego, Theorem 8.21.13 (pp. 197-198): for alpha, beta > -1 and c/n <= theta <= pi - c/n the error is (n sin theta)^{-1} O(1), uniformly. With alpha = beta = (d-2)/2 one gets N = lambda and
   gamma = -(d-1) pi/4, for every d >= 2. From Gamma functions A_d^2 = 2^d Gamma(d/2)^2/(pi (d-1)!), which satisfies A_d^2 c_d pi = 2 (A_2^2 = 4/pi, A_3^2 = 1). *Note:* the normalization argument in the
   text gives the constant only up to a factor 1 + O((log l)/l); the Gamma functions give 1 + O(1/l). Nothing depends on this.
6. **(1.3), (1.4). OK.** *Note:* (1.4) uses (1.3) at the distance dist(y_i,y_j). For this one needs sin dist(y_i,y_j) >= (2/pi) delta_l >= 2/l, true for large l by (S2). It is not said.
7. **(1.5). OK.** dsigma = c_d sin^{d-1}(theta) dtheta dw about x, so the integral is c_d pi int h = (2/A_d^2) int h.
8. **Lemma 2, also for poles that depend on l. OK.** The cut-off kernel is continuous on the compact space S^d x S^d, so weak convergence of nu_l gives uniform convergence in x. The rest is bounded, uniformly in the position of the
   poles, by the integral of rotations of one integrable function over small sets. (ii) is a union bound with the exponent d/(d-1) > 1.

### Transversality

9. **Lemma 4(a), Remez. OK.** The nodes theta_j exist for compact E, both arcs between two nodes are long enough, 2D+1 nodes suffice for degree D, and 3 pi e sqrt3 = 44.4 < 45. (Weaker than the sharp inequality of
   Tikhonov-Yuditskii, arXiv:1809.09726, abstract read; compared numerically.)
10. **Lemma 4(b), great circles. OK.** sin^{d-1} <= 1 gives a great circle through the maximum point that meets E in length >= sigma(E)/c_d, up to an arbitrarily small loss.
11. **Lemma 3, algebra. OK.** The change s_i -> -s_i turns S W_eps into -S W_{eps'}; the product over all signs is even in every s_i; the degree is 2^q 2(q+1) = D. Confirmed in exact arithmetic for q = 1, 2, 3 and d = 2, 3.
    (2.1) is right since |S W_eps| <= |k|. (On the sphere the degree is even <= q 2^{q+1}, because <w_i,w_j> = (<y_i,y_j> - <x,y_i><x,y_j>)/(s_i s_j). Not needed.)
12. **Lemma 3, lower bound for the maximum. OK.** |w_1 + u| <= rho; s_i >= sin(3 delta/4) >= delta/3 on the segment; |D w_i| <= 1/s_i as a map into R^{d+1} (the text uses 3/s_i); total error 9|k| rho/delta = tau/2. The bad u for one
    sign vector have measure <= C_d tau^{d-1} <= C_d tau, so tau = c 2^{-q} handles all 2^q signs. S >= (rho/2)(delta/3)^{q-1}.
13. **Lemma 3, constants. OK.** (2D)^{-1} log(1/R_*) is as stated; |k| and 1/delta enter with exponents at most 5/4 and 1, and C_d does not depend on q. q = 1 is trivial.

### Proposition 5

14. **Reduction to balls of radius r = lambda^{-2/3}, (3.1). OK** (rotation invariance; modulus of continuity of w).
15. **Step 1. OK.** sigma(S^d \ G_l) <= C N^{1-2d}. The errors are N^C (lambda r^2 + r + 1/lambda) = O(N^C lambda^{-1/3}), and N^C = l^{o(1)} by (S1). *Poles near x or -x:* they are excluded by G_l. For theta near pi, (1.2) holds with the
    same phase; this is consistent with p_l(-t) = (-1)^l p_l(t).
16. **Step 2. OK.** The k = 0 terms are exactly E(Y*)^n. For FIXED n there are at most (2N+1)^n vectors k, each with at most n non-zero entries, and
    sigma(Bad_n) <= (2N+1)^n C n^2 delta_l^{-1} lambda^{-1/(6 D_n)} -> 0, because N^n and delta_l^{-1} are l^{o(1)} and 1/(6 D_n) > 0 is fixed. Off Bad_n, lambda r |V_k| >= lambda^{1/6}, which beats N^{Cn}.
17. **Step 3. OK.** E cos^{2m} = (2m-1)!!/(2^m m!), comparison with a Gaussian variable of variance Q/2, (n-1)!!/n! = 1/(2^{n/2}(n/2)!), int Q <= 2||h||_infinity. Order of limits: l -> infinity with n and L fixed, then n -> infinity,
    then L -> infinity. Correct.

### Theorem 1 and the corollaries

18. **"If". OK.** sum b_j^4 <= max b_j^2 sum b_j^2 -> 0 in measure, so prod J_0(b_j) -> exp(-Q_nu/4) in measure and boundedly. L^1 convergence of sum b_j^2 is Lemma 2(i). Every subsequence is covered, since (E) fixes the symmetrized limit.
19. **Mass. OK.** Convergence in law to N(0,1) together with int psi_l^2 -> 1 gives uniform integrability of psi_l^2.
20. **"Only if". OK.** Since w is arbitrary, Q_nu = 2 almost everywhere. mu_n = c_d int_0^pi p_n(cos theta) dtheta > 0 for all even n and all d >= 2: only one term of Szego (4.9.19) survives, with a positive coefficient (p. 93 read).
    Odd harmonics vanish by symmetry.
21. **Remarks (a) to (d). OK.** (E) forces (S3), because otherwise a limit of the measures has an atom. (4.2) proves (c).
22. **Corollary 3. OK.** 1, sqrt2, sqrt3 are independent over Q (Weyl). sqrt3 is badly approximable, so |t_i -+ t_j| >= c/N, which controls the distances to both y_j and -y_j.
23. **Corollary 4. OK.** The diagonal choice of l_i satisfies (S1), (S2) along the sequence.

### Theorem 2

24. **n(f;x,R) = n_R(f^x). OK.** A component of {f^x != 0} in the closed ball that avoids the sphere is a whole nodal domain.
25. **Step 1. OK.** Only |Omega| >= c lambda^{-d} is used. I did not look up Faber-Krahn on the sphere; the bound also follows from the mean value inequality (remark R(a)).
26. **Step 2, continuity of n_R on U_R. OK.** U_R is open, the field v_tau is C^1 because the functions are C^2, it is tangent to the sphere, and its flow carries zero set to zero set. *Note (cosmetic):* the partition of unity has to be taken in (tau,z).
27. **P(F in U_R) = 1. OK.** F(z) and grad F(z) are independent with variances 1 and 1/d; Bulinskaya's lemma applies in the ball (d+1 equations, d parameters) and on the sphere (d equations, d-1 parameters).
28. **(5.1). OK.** Bounded functional, continuous almost surely at F.
29. **Step 3, n_R(F) = number of components of {F = 0} inside B_R. OK.** Exactly one outer boundary (none: a non-empty bounded open and closed set; two: contradiction by connectedness of the exterior); the map is injective and onto.
30. **Nazarov-Sodin, Theorem 1. OK.** Read in the TeX source of arXiv:1507.02017. Hypotheses: (rho1) fourth moment, (rho2) no atoms, (rho3) not on a hyperplane; nu > 0 under (rho4). All hold for the uniform measure on a sphere in R^d,
    d >= 2; for (rho4) the authors say so: "if spt(rho) is a sphere in R^m centered at the origin then (rho4) is still satisfied". N(R;F) counts components of the zero set contained in the open ball, as used here. The convergence holds in L^1.
31. **Step 4, lower bound. OK.** {x : Omega in B(x,R/lambda)} is contained in B(p,R/lambda).
32. **Step 5, small domains. OK.**
33. **Step 6, large domains. OK.** A connected Omega with |p_i - q_i| >= 2h meets a section {x_i = mh} with |mh| < 1. Different domains contain different components of (section minus zero set). If f vanishes identically on a section, that section has no
    component and no Omega meets it. In stereographic coordinates the degree is <= 2l. Removing a point can only split components. The maxima of P^2(rho^2-|u|^2) + <xi,u> are distinct critical points, non-degenerate for almost all xi (Sard), and
    Bezout bounds the isolated complex solutions by (4l+1)^{d-1}. Total C l^d/(delta R) + C l^{d-1}.
34. **Heading of Step 6 ("this is where spherical harmonics are better than general eigenfunctions"). Not needed**, see remark R. Section 6, "statements about all or almost all eigenfunctions of S^d (false for zonal functions)": zonal functions refute "all", not "almost all".
35. **Step 7. OK.** l -> infinity, then R -> infinity, then delta -> 0.
36. *Note (cosmetic):* the numbers (4.2) and (4.3) exist without a (4.1).

No step is marked GAP or ERROR.

Standard facts that I accepted without looking up a page: Faber-Krahn on spheres, Bulinskaya, Jordan-Brouwer, Funk-Hecke, Bezout, Sard, interior elliptic estimates, Weyl equidistribution.

### Two remarks of the referee (AI-generated, not part of the claim, not checked by a person)

**S. The hypotheses of Theorem 1 can be weakened.** (a) Under (S1)-(S3) the "only if" part needs only w = 1, which is Bourgain's form: int exp(-t^2 Q_nu/4) dsigma = exp(-t^2/2) for all t forces Q_nu = 2 almost everywhere (uniqueness of the Laplace
transform). (b) (S3) can be dropped. If some c_j^2 >= eps along a subsequence, choose t so that J_0(t b_j(x)) is close to 0 on a fixed open set of x; there the product in (3.1) is small, while the RWM gives exp(-t^2/2).
(If N stays bounded, replace N^{-2} in Step 1 by a slowly vanishing number.) So under (S1) and (S2) alone the RWM is equivalent to (E).

**R. The upper bound in Theorem 2 holds on every closed manifold.** Let M be closed, d = dim M >= 2, -Delta f = lambda^2 f with the RWM. For each nodal domain Omega let p(Omega) be a point where |f| is maximal on Omega.
(a) u = |f| 1_Omega satisfies Delta u + lambda^2 u >= 0 weakly, so u(y) cosh(lambda t) is subharmonic on M x R. The mean value inequality on the ball of radius 1/lambda about (p,0) gives |Omega cap B(p,1/lambda)| >= c lambda^{-d}. So at most K = C(R+1)^d domains
have p(Omega) in B(x,R/lambda). (b) Those that are not contained in B(x,R/lambda) meet its boundary sphere. Their number is at most beta_R(f^x), the number of components of {z in dB_R : f^x(z) != 0}. (c) So
#{Omega : p(Omega) in B(x,R/lambda)} <= min(K, n_R(f^x)) + min(K, beta_R(f^x)). Both terms are bounded and almost surely continuous at F. Integrating over x and using E beta_R(F) <= C R^{d-1} (Kac-Rice for critical points of F on dB_R) gives
limsup N(f)/lambda^d <= Vol(M)(E n_R(F) + C R^{d-1})/|B_R|, and R -> infinity gives Vol(M) nu_d. With the lower bound of Step 4 the count N(f) = Vol(M) nu_d lambda^d (1+o(1)) follows for every sequence with the RWM on every closed manifold, without Step 6.
I did not find this in the papers that I read. Ingremeau (arXiv v3, Section 5.3) has the upper bound only for d = 2. *Second route:* `BLIND.md`, Section 8 (another AI worker, from the statement alone) proves the upper bound from N(f) = int dx/|Omega(x)|,
Omega(x) = nodal domain of x, and from the fact that almost surely F has no unbounded nodal domain of finite volume. It does not use Step 6 either, and apart from the lower bound for |Omega| nothing in it is special to the sphere. I read it once and found no error, but I did not audit it.

## 4. Computations

All of this is evidence, not proof. One core, short runs. Scripts and outputs are in `audit/`.

1. **Author's script.** `code/checks.py` rerun: output identical to `code/checks.out` (`audit/checks_rerun.txt`). It confirms (1.2) for d = 2, ..., 5 and the degrees 24 and 64. Its test with N = 200, l = 2000 has (log N)/(log l) = 0.70 and is outside the
   regime of the theorem. It tests only x uniform on the whole sphere.
2. **Lemma 3, exact algebra** (`a_lemma3_exact`): R computed as a field norm in the extension generated by the s_i, exact rational arithmetic, d = 2, 3, q = 1, 2, 3, random rational poles, 12 cases. The product over signs agrees, and the degree on random
   rational great circles is <= 8, 24, 64 in all cases.
3. **Lemma 3, sublevel sets** (`b_sublevel`): 1.5 million points, d = 2, 3; pairs with delta = 0.3, 0.03, 0.003, nearly equal and nearly antipodal; three poles on a great circle, also all three close; orthogonal frames; a tetrahedron. No violation. The largest
   ratio (measure)/(|k|^2 kappa^{1/D}/delta) is 0.027. max R >= R_* by many orders of magnitude. For pairs in d = 2 the measure is about kappa/(2 delta) for small kappa. Worst case: three poles within 2 delta, k = (1,-2,1), delta = 0.03:
   measure 1.0, 0.96, 0.59, 0.078 for kappa = 10^{-1}, ..., 10^{-4} (about kappa/delta^2, still far below the bound of Lemma 3). *Caveat:* the bound of Lemma 3 with C_d = 1 is >= 1 for every kappa that can be sampled, so this test excludes only gross mistakes.
4. **Independent check of the local law, d = 2** (`c_rwm_d2`, Corollary 3, P_l by Hilb's formula, checked against exact values; 200 000 points per region). Joint characteristic function at three points z_a, five vectors t. Largest |Re(empirical) - prod J_0(b_j)| over the five (standard error of one entry .001 to .0016; the imaginary parts,
   whose limit is 0, are at most .0048 for l = 10^3 and at most .0039 for the larger l):

   | l, N | sphere | cap 0.2 at y_1 | cap 0.3 at -y_2 | cap 0.3 at (0,0,1) | cap 0.15 at (.6,-.5,.3) | band 0.02 on the circle y_1 y_2 |
   |---|---|---|---|---|---|---|
   | 10^3, 10 | .0109 | .0258 | .0301 | .0624 | .0319 | .0563 |
   | 10^4, 10 | .0045 | .0078 | .0054 | .0108 | .0049 | .0094 |
   | 10^5, 10 | .0022 | .0012 | .0041 | .0049 | .0014 | .0083 |
   | 10^6, 10 | .0016 | .0017 | .0014 | .0032 | .0018 | .0038 |
   | 10^5, 100 | .0044 | .0026 | .0018 | .0019 | .0066 | .0023 |

   The deviation from Proposition 5 decays to about the sampling error in every region. The entry .0066 is a finite-l effect and not noise: two new samples give .0084 and .0063 at the same l. It decays: for N = 100 the same cap gives
   .0901, .0057, .0084, .0040, .0030 for l = 10^3, ..., 10^7 (`e_bad_position`) and .0063, .0033, .0023, .0022, .0021 for l = 10^5, ..., 10^9 (`e2_large_l`; root mean square error of one complex mean at most .0018).
   *Against the Gaussian limit* the error is a finite-N effect. Whole sphere, N = 100, l = 10^5: second moment 1.009, two-point function minus J_0 = +.002, -.003, +.000 (standard error .003), Kolmogorov distance of the one-point law .0022 (95 per cent level
   .0030), P(both values positive) .3053 against .3049. But for N = 10 the local laws are visibly not Gaussian even at l = 10^6: near y_1 the second moment is 1.46, near -y_2 the two-point error is up to .35. For N = 100 these numbers are 1.056 and .014 (largest two-point error in any region: .092).
   With N(l) = [log l] one has N = 10 for l between 2.2 10^4 and 6.0 10^4, and N = 100 only at l = e^100.
5. **Poles in bad position, d = 2** (`e_bad_position`, l = 10^3, 10^4, 10^5, 10^6, sampling error .0013): pair with delta = .05, band of width .05 around the great circle through the poles: .387, .558, .044, .022; antipodal pair: the same size;
   three poles 0, .1, 1.1 on a great circle: .30, .047, .034, .0078; orthogonal frame: .19, .049, .016, .0036. On the whole sphere all are <= .0044 at l = 10^6.
   For larger l (`e2_large_l`, new sample points, l = 10^5, ..., 10^9) the band around the pair gives .045, .024, .009, .003, .004, and from l = 10^8 on all configurations are <= .0041 (root mean square error of one complex mean at most .0018).
   So Proposition 5 is slow exactly where Lemma 3 says that it can be, and I see no deviation that stays.
6. **d = 3** (`g_rwm_d3`, `g2_outlier`), exact zonal functions, random poles, N = 10 and 100, l = 10^3 to 10^6, four regions: all deviations are of the size of the sampling error (120 000 points, root mean square error of a complex mean up to .0029). The largest entry (.0069) does not reappear in two new samples with
   480 000 points each (all <= .0027, error .0014).
7. **Moments** (`d_moment`, exact quadrature; `f_high_moments`). Fourth moment divided by the square of the second, S^2, Corollary 3: 3.63, 3.27, 3.35 for (l,N) = (100,4), (400,5), (1000,6), and 3.03 for (1000,36). The fourth moment of one normalized zonal function grows with slope
   .6078 in log l (predicted 6/pi^2 = .6079). Sixth moment (Gauss: 15): 42, 39, 53, 74 for (100,4), (200,5), (400,5), (800,6). d = 3: exactly l+1 for l = 3, 10, 40.

**Conclusion.** In d = 2 and d = 3, in every region and also for poles in bad position, I saw no deviation from Proposition 5 that persists as l grows. For moderate l (up to 10^5, for the close pair up to 10^7) there are deviations well above the sampling error; the theorem gives no rate, so this
does not contradict it.

## 5. Literature check

**Result.** I found no earlier deterministic or explicit sequence of eigenfunctions with Gaussian local limits on a sphere or on another non-flat closed manifold. This describes my search; it does not prove novelty. Novelty claim (1) is acceptable in the form "we found no earlier example". Enciso, Garcia-Ruiz and Peralta-Salas
(2025) write that "the only manifold for which the local limits of a sequence of high energy eigenfunctions are rigorously known to be given by random waves is the flat torus".

**Must be cited (not cited in the claim):**

- **Y. Rozenshein**, The number of nodal components of arithmetic random waves, IMRN, online 25 October 2016, doi:10.1093/imrn/rnw226, arXiv:1604.00638. Proposition 4.6: a trigonometric polynomial of degree <= D on T^d with stable nodal set has O(D^d) nodal components, and the
  sum of their diameters is O(D^{d-1}). Proof: sections by hyperplanes x_j = const (Crofton) and Bezout. He names the obstacle for d > 2 (a "long, thin 'noodle'") and uses the bound O(L^d/R) for the number of components of diameter > R/L. This is the content of Step 6 on T^d. So novelty claim (2)
  must be reduced to "the same method on S^d", and what the claim remarks about T^d ("the same argument should work for eigenfunctions of T^d") is his result, up to the stability condition.
- **S. Bourguin, C. Durastanti, D. Marinucci, A. P. Todino**, Spherical Poisson waves, Electron. J. Probab. 29 (2024) 1-27, arXiv:2203.04721. The same sums of zonal functions on S^2 with random (Poisson) poles; central limit theorems with rate ((log l)/nu_t)^{1/2}. Randomness is
  over the poles, not over the base point.
- **L. Gass**, Almost-sure asymptotics for Riemannian random waves, Bernoulli 29 (2023) 625-651, arXiv:2005.06389. For almost every choice of Gaussian coefficients, sums of eigenfunctions with eigenvalues in [0,lambda] or in long windows on any compact manifold, seen from a uniform random
  point, converge to the Gaussian field in C^infinity. Not single eigenfunctions, not explicit.
- **S. Campese, D. Marinucci, M. Rossi**, J. Math. Anal. Appl. 461 (2018) 500-522, arXiv:1507.03463. For typical coefficient vectors the one-point law of a harmonic on S^d at a uniform random point is asymptotically normal. One-point law only.
- **A. Enciso, D. Peralta-Salas, F. Torres de Lizaur**, Springer Proc. Math. Stat. 346 (2021) 245-261, arXiv:1810.09277, Proposition 5.1. For every large degree a finite sum of zonal functions on S^n approximates prescribed Helmholtz solutions at finitely many given points. Same
  building blocks, deterministic, but nothing about typical points.

**Cited, with additions:**

- **M. Ingremeau**, Tunisian J. Math. 3 (2021) 481-515, arXiv:1712.03431. Version 2, Section 5.4: "If (phi_n) is a sequence of randomly chosen spherical harmonics (as in [NS09]), then one can show that, with high probability, (phi_n) satisfy Berry's conjecture"; adding a small zonal
  function keeps this and nearly saturates the sup norm bound. This is presented as a heuristic example; it is absent from versions 1 and 3. The claim mentions it; the public text should too.
- **A. Garcia-Ruiz**, arXiv:2305.14906v2 (preprint), Theorem 1.1: equivalence of the local weak and the Benjamini-Schramm formulation on closed manifolds. Should be cited for the Definition. No example on a sphere.
- **X. Han**, arXiv:2209.03403 (preprint): deterministic sums of Gaussian beams on the sphere with separated, equidistributed poles; quantum ergodicity and sup norm bounds. No local law and no nodal count (text searched). The closest deterministic construction on the sphere.
- **A. Romaniega, A. Sartori**, J. Differential Equations 333 (2022) 1-54: R^m only. **A. Sartori**, arXiv:2208.04208: random coefficients on S^2. **J. Buckley, I. Wigman**, Ann. Henri Poincare 17 (2016) 3027-3062: T^2; it belongs in the list of earlier results.

**Other works read or searched; none contains the claim:** S. Chanillo, A. Logunov, E. Malinnikova, D. Mangoubi, J. Differential Geom. 126 (2024) 49-63 (local Courant theorem; it does not give Step 6 directly); S. Bocherer, P. Sarnak, R. Schulze-Pillot, math/0212100 (Gaussian moments
conjectured for Hecke eigenfunctions on S^2, third moments proved); M. Magee, arXiv:1310.7977; S. Verdasco, arXiv:2601.19701; X. Wang, C. Zhang, arXiv:2610.16157; P. Humphries, R. Khan, GAFA 30 (2020) (fourth moment of dihedral Maass newforms). Search result or abstract only: M. Sanchez Garza, arXiv:2603.00790 (equidistribution
of Hecke eigenfunctions on S^2, conditional), Bourgain-Rudnick arXiv:1105.0018 (order lambda^d of the nodal count for typical random toral eigenfunctions, d >= 3), S. Verdasco, arXiv:2606.10847 (quantum limits), arXiv:2606.07842, 2604.22567, 2611.06218, 2607.08314 (random fields).
Harmonics with about l^2/2 nodal domains are classical (sin(m phi) P_l^m has 2m(l-m+1) of them; take m = l/2); what is new in Corollary 3 is the constant and the local law, not the order l^2.

**Nodal count for d >= 3 under the RWM:** apart from theorems about random functions (Nazarov-Sodin, Rozenshein) I found only the lower bound of Ingremeau. I found no published upper bound for all sequences with the RWM.

**Searched:** the works citing Bourgain (37), Ingremeau (18), Romaniega-Sartori (4) and Buckley-Wigman (31) in OpenAlex, by title; about 25 arXiv queries and 11 web searches with the phrases of the task and variants. For journal papers I read the arXiv sources, not the printed versions.

## 6. Verdict

**VALID WITH MINOR FIXES.** Theorem 1, Theorem 2, Corollaries 3 and 4 are proved. No repair of a proof is needed.

Required before anything is made public:

- **M1.** Credit Rozenshein for the method of Step 6. Reduce novelty claim (2) to: "the full count for every sequence with the RWM on S^d, d >= 3, with his method". Delete the remark about T^d or replace it by the citation.
- **M2.** Add the other missing references of Section 5, and Garcia-Ruiz v2 at the Definition.
- **M3.** Say the scope openly (Section 2.2): few zonal functions in a large eigenspace, typical points only, no statement about bases or most eigenfunctions, existence known softly from random harmonics, arithmetic hyperbolic case untouched.
- **M4.** Section 6: moments of order p > 2d/(d-1) are not "unsettled"; they tend to infinity. The convergence of moments of order 2 < p < 2d/(d-1) is not proved in the file. For S^2 mention that N(l) = [(log l)^2] is a better example than [log l] (fourth moment).
- **M5.** "This is Bourgain's requirement" -> "This implies Bourgain's requirement".
- **M6.** Section 7: keep the nodal-count illustration out of the claim, and say that N = 200, l = 2000 is outside the regime. Say that no rate is proved and that convergence for N = [log l] is extremely slow.
- **M7.** Add the missing lines: frame independence without an L^2 bound (step 4), sin dist(y_i,y_j) >= 2/l (step 6), error of the constant in (1.2) (step 5), partition of unity in (tau,z) (step 26), equation number (4.1).
- **M8.** Correct the heading of Step 6 and the parenthesis "(false for zonal functions)" (step 34).
- **M9.** For d >= 3 say how explicit poles are obtained: any explicit sequence without equal or antipodal terms whose pairs +-y_j equidistribute, with N(l) growing slowly enough for (S1), (S2).

Optional: remarks S and R (Section 3), after an independent check.

Not acceptable in public: "Bourgain's problem is solved" without the words "in the literal reading, on round spheres"; "spherical harmonics satisfy the random wave model"; "first nodal count in dimension >= 3"; any use of the nodal-count numbers of Section 7 as evidence.

## 7. Suggested sheet text

> On 22 December 2026 an AI agent of this project wrote a proof that the random wave model can be implemented deterministically on the round sphere S^d for every d >= 2; a second AI agent checked it line by line and found no error, but no person has refereed it.
> Let p_l be the zonal harmonic of degree l with p_l(1) = 1, M_l the dimension of the space of spherical harmonics of degree l, and psi_l(x) = M_l^{1/2} sum_{j<=N} c_j p_l(<x,y_j>), where N = N(l), sum c_j^2 = 1, max_j c_j^2 -> 0, log N = o(log l) and
> log(1/delta_l) = o(log l), delta_l being the smallest distance from y_i to y_j or -y_j, i != j; then the rescaled functions z -> psi_l(exp_x(z/l)), with x uniformly distributed in any fixed set of positive measure, converge in law to the isotropic
> Gaussian field with uniform spectral measure on S^{d-1} if and only if the measures (1/2) sum_j c_j^2 (delta_{y_j} + delta_{-y_j}) converge weakly to the uniform measure on S^d.
> On S^2 an explicit example is ((2l+1)/N)^{1/2} sum_{j<=N} P_l(<x,y_j>), where y_j has height 2{j sqrt3} - 1 and longitude 2 pi j sqrt2, and N = N(l) -> infinity with log N = o(log l).
> The same file proves that every sequence of spherical harmonics of degree l on S^d with these Gaussian local limits has |S^d| nu_d l^d (1+o(1)) nodal domains, where |S^d| is the area of the sphere and nu_d the Nazarov-Sodin constant.
> The proof combines Bourgain's de-randomization, Szego's asymptotics for Jacobi polynomials, a transversality estimate for the directions from a point to the poles, the theorem of Nazarov and Sodin (2016) and, for large nodal domains, the method of Rozenshein (arXiv:1604.00638); before, deterministic
> examples were known only on flat tori and on domains that reduce to them (Bourgain 2014, Buckley-Wigman 2016, Ingremeau 2021, Enciso-Garcia-Ruiz-Peralta-Salas 2025), and Ingremeau had remarked, without proof, that randomly chosen spherical harmonics on S^2 have the property with high probability.
> The examples use the large multiplicity of the eigenvalues of the sphere and are Gaussian at typical points only: they are large at the poles y_j, and their moments of order p > 2d/(d-1) tend to infinity, in particular the fourth moment for every d >= 3.
> Open: the arithmetic hyperbolic case that Bourgain mentions, Hecke eigenfunctions on S^2 and other natural bases, and every closed manifold without large multiplicities.

In "What remains" replace "a closed manifold that is not a flat torus" by the open cases of the last sentence. If the blind reconstruction (`BLIND.md`) is to be mentioned, add to the first sentence: "a third AI agent, given only the statement, found a proof of its own".

## 8. Limits of this audit

This is a check by one AI agent. It does not replace a referee. After my checks were finished, the file `BLIND.md` appeared in the folder: an independent AI worker proved Theorems 1 and 2 and Corollary 3 from the statement alone, for all d >= 2, partly by other means (truncation near the
poles, moments of the truncated field, a nodal count without sections). I did not use it for the verdict. It agrees with the claim. The central points for a human reader are Lemma 3, Proposition 5 (Step 2, fixed n) and Theorem 2 (Steps 3 and 6). I did not compare the arXiv texts with the printed versions, did not look up the standard facts listed in
Section 3, and did not examine `code/nodal.py`.
