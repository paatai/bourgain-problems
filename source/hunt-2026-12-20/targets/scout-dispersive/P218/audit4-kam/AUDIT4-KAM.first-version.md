# AUDIT4-KAM: hostile audit of CONSTRUCTOR4.md (Theorem D, Corollary E); main task: the KAM part, Sections 2 to 6

Independent sub-agent, 22 December 2026. AI-generated. First complete version 14:15 UTC, corrected 14:25 UTC; a final version follows.

Audited text: `audit4/CONSTRUCTOR4-frozen-1350.md` (sha256 1df94b02b9e746006b07993c8558dc6e766eb27771937972f65c877d68425b28, copy in `audit4-kam/`), and the six later clarifications of `CHANGES4.md` (working file sha256 6870921e...).
Taken as given (audited before): Lemmas 1, 3, 4 of CONSTRUCTOR3.md, and (P4) = Theorem B (iii) of CONSTRUCTOR2.md for all orders r <= 999p+1; the localization input (L).
This version was written without looking at `AUDIT4.md` (the other referee). Scripts and outputs: `audit4-kam/scripts/`; reruns of the author's scripts: `audit4-kam/rerun/`.

## 0. Verdict in short

- **Case (F) (S finite, quasi-periodic): VALID.**
- **Case (I) (S infinite and sparse, almost periodic): VALID.**

I looked for an error in every estimate of Sections 2 to 6 and rederived each of them. I found no gap and no wrong inequality. The verdict is conditional on the inputs named above. It covers the six clarifications of CHANGES4.md. Section 8 lists remarks on the text; none of them is needed for correctness.

## 1. Claim as stated (Theorem D, shortened)

H = eps Delta+V on l^2(Z^d) with (L) (simple pure point spectrum, exponentially decaying eigenfunction correlator with rate mu). For almost every V, all p >= 1, lam != 0: let S be a set of theta_p-good modes, theta_p = 1/(200.3^p(p+1)!), which is
(F) finite, eta_s = delta^2, or (I) infinite with |x_{s_1}| >= R_0(V,p), |x_{s_{i+1}}| >= 2|x_{s_i}|, eta_s = delta^2e^{-4a|x_s|}.
For delta <= delta_0 there is a compact set O in Y = prod[eta_s,2eta_s], with complement of relative measure <= C delta^{2p}, such that for every y in O there are a continuous injective U_y : T^S -> l^2 and om(y) in R^S with rationally independent components for which U_y(th+t om(y)) solves
i u_t = Hu+lam|u|^{2p}u for all real t; |om_s-E_s| <= C delta^{2p}; |U_y(th)(x)| <= C delta e^{-a|x|}.

## 2. Does it answer the question of the sheet? (short; the other referee treats this)

Sheet P218: "Almost-periodic solutions for the nonlinear random Schrodinger equation; Diophantine properties of Anderson eigenvalues", with the sentence of Bourgain and Wang "In order to construct almost-periodic solutions, we will need more informations on the spectrum of the linear operator H=eps Delta+V".
Theorem D, case (I), gives exact almost periodic solutions with infinitely many independent frequencies, for almost every FIXED V, at fixed small hopping, using exactly such information on the spectrum ((P4)). This is what the sentence asks for. Restrictions that should be stated with the result: the excited modes are "good" (concentrated on one site) and sparse in case (I); the amplitudes are parameters, a small set of them is excluded; delta_0 depends on V and S and is extremely small (Section 6); for d >= 2 only small hopping.

## 3. Step-by-step check

Notation of the text. J = 999, iota = 1/1000, M = 1000p+1, r_+ = 10^6p+1, a = mu/(32r_+), kap = 4a(M-1) = 4ap/iota.

### Section 2

1. **Lemma 2, (2.1). OK.** With D = diam, sum_i|x_k-x_{l_i}| <= (2r-1)D <= 2r_+D, so bD >= (mu/(4r_+)) sum_i|x_k-x_{l_i}|. The weights give e^{-2a(2r-1)|x_k|} times e^{2a sum_i|x_k-x_{l_i}|}, and 2a <= mu/(16r_+) leaves e^{-(3mu/(16r_+))sum}. Each sum over l_i is taken with (P2) centred at x_k and costs (1+|x_k|)^{2d+1}. The total power (1+|x_k|)^{A'}, A' = A+(2r-1)(2d+1), is absorbed by ONE factor e^{-2a|x_k|}. So C is of the size (A'/2a)^{A'}: huge, but the same for all modes. For every a <= a_* (in particular a_*/2) the argument is the same.
2. **(2.2). OK.** From b >= mu/2 one splits off (mu/4)|x_k-x_l|; the rest (mu/4)D >= (mu/(8r_+))(|x_k-x_l|+sum) (2r-1 distances) still beats 2a <= mu/(16r_+). The remaining factor e^{-2a(2r-2)|x_k|}, 2r-2 >= 2, absorbs the power. The Hessian is symmetric, so rows and columns are bounded.
3. **Lemma 3. OK.** v -> Hess F(v) is a bounded polynomial map into Mat, so the linear equation can be solved in 1+Mat. Mat acts on sequences with weights e^{beta|x|}, |beta| <= mu/4 (triangle inequality), and 2a <= mu/4. d/dt(A JJ A^T) = JJ Hess (A JJ A^T)-(A JJ A^T) Hess JJ is solved by the constant JJ. (2.3) has e^{-4a|x_k|} because 2a(2r-2) >= 4a.
4. **Proposition 4, bookkeeping. OK.** ad H_0 = Z_j-P_{j-1,j} has index j, so ad^{J+1}H_0 has index (J+1)j >= J+1; for G of index i >= 1, ad^{J+1}G has index i+(J+1)j >= J+2. Largest index J+(J+1)J = (J+1)^2-1, so the largest degree is <= r_+. J maps and boundedly many brackets: b stays >= mu/2, the exponents A stay bounded. (P4) is used for r <= Jp+1.
5. **(2.7). OK** (one of the three places named by the author; details in Section 4).
6. **(2.8). OK.** The difference is int sum_{k in A'\A}(d_kR)v_k; each term has the factor e^{-kap|x_k|} <= e^{-kap L}, and sum_k e^{-2a|x_k|} converges.
7. **(2.6). OK**, exact for p = 1, 2, 3 (script c, part A; also author's script). {H_0,F}+G = Z with the bracket of the text has the solution F = iG/(E.(n)-E.(m)) on the non-resonant terms.
8. **Lemma 5. OK** for complex sequences I. For r = ip+1 >= 3: (mu/2)D >= (mu/4)|x_n-x_m|+(mu/(4r_+))(...), 4a <= mu/(8r_+), so |d_nd_mZ_i| <= C(1+|x_m|)^A(he^{-4a|x_m|})^{r-2}e^{-(mu/4+c)|x_n-x_m|}. For r = 2 (only p = i = 1): 2lam T_nm, n != m, and lam T_nn; sum_nT_nm = 1. (Z3) by homogeneity (d_nZ(0) = 0).
   (Z4) has the exponent ip-1 = r-2. I tested (Z4) on the REAL Z_2 of 40 Anderson chains (script h): sum_n|d_nd_mZ_2| e^{4a|x_m|}/h does not grow with |x_m| (slope 0.017 per site in log10, against -0.26 for e^{-4a|x|}). So the twist of a far mode is not disturbed by the large amplitudes near 0. The one-mode coefficient of Z_2 agrees with the nonlinear eigenvalue to 6 digits (0.00131466).
9. **Lemma 6. OK.** (1-theta_p)^{p+1} >= 0.99 for all p. The constant p(p+1)! is right: b_al^2 <= (p+1)! b_al, and two derivatives of (p+1)!/(p+1) (sum I psi^2)^{p+1} give p(p+1)! (random test, script c, part B: ratio <= 1, equal to 1 for p = 1). Claim Sig <= 3^p theta eta_j^{p-1}: p = 1 trivial; (F): g <= 2delta^2, 2^p theta; (I): near x_j g <= 3eta_j (needs |x_s-x_j| >= max/2, which follows from the factor 2 in the sparseness), far from x_j the eigenfunction psi_j is small and 4a(p-1) < mu/16 (true with a large margin).
   Terms i >= 2: ip-1 >= (p-1)+p, so (Z4) gives C delta^{2p}eta_j^{p-1}, uniformly in j. (2.9): 1/2-1/32-2/32 = 0.406 >= 1/4; the sum over n != j runs over all modes, |k_s| <= |k_j|, and n = m is allowed. So the constant p|lam|/4 is the same for all k, n, m and all S' (finite subsets of S).
   Numbers for true Anderson eigenfunctions (chain with 240 sites, square 14 x 14, p = 1, 2, (F) and (I), script c): diagonal >= 0.998, off-diagonal sum <= 0.0028 (allowed 0.031), (2.9) >= 0.995 (needed 0.25), in units of p|lam|eta^{p-1}.

### Section 3

10. **Coordinates. OK.** {th_s,y_s} = 1; the bracket in (y,th,z,zt) equals the bracket in (q,qt) (script b, exact). The gauge rule "sum k_s = |al|-|be|" is right.
11. **(3.1), (3.2). OK.** 4aL_nu = (12iota/5p)log(1/eps_nu). eta_s >= delta^2eps_nu^{4.8iota/p} >= eps_nu^{5.8iota/p}. The sparseness gives b_nu <= 1+log_2(2L_nu/R_0), so Th_nu and #Kk_nu are exp(C(loglog(1/eps_nu))^2): slow. This is where case (I) needs the sparseness a second time.
12. **Domains. OK.** On D^{big}: |q_s| <= (5/2)^{1/2}e delta C_w w_s <= 4.4 C_w delta w_s; Re y_s > 0, so y_s^{1/2} is analytic; the set U(Y_nu;1/2) is convex.

### Section 4

13. **Start. OK.** Taylor remainder <= C r_0^4 = C eps_0^{3/2}; R <= C delta^{2M} = C delta eps_0.
14. **Step 1. OK.** The entry bound eps^{1/4-3iota} and N_nu slow give the two Hilbert-Schmidt bounds. **(4.2) is right for ANY two points of U(O;rho/8)** (Section 4 below). rho_nu <= rho_{nu'}/8 for nu' < nu. (4.3): the segment between two points stays in the convex set U(Y_nu;1/2), and only Z is estimated along the segment; the g, Qh parts use (4.2).
15. **Step 2. OK.** All L_i(y), y real, are self-adjoint in the Hilbert-Schmidt scalar product (Q Hermitian implies Q^T Hermitian). (K_nu+2)C_1rho_nu <= al_nu/2 because rho_nu = al_nu eps_nu^{iota}. O_{nu+1} is closed.
16. **Step 3. OK.** Signs: script b (exact rational arithmetic, 2 tangential and 2 normal modes, non-diagonal Hermitian Q(y) depending on y, random real gauge invariant P up to degree 4): with L_0,...,L_5 exactly as in the text, **zero terms** remain in (4.7); Er contains only degrees 3 and 4; the added term in P' has no k = 0 part. The k = 0 monomials of degree <= 2 are only 1 and z_m zt_n: |al| = |be| forces this. So there is no k = 0 term of degree 1, zz or zt zt, and everything with k = 0 is put into the normal form. Bounds: |F0| <= eps^{1-9iota}, |F1| <= c eps^{1-10iota}, |F2| <= c' eps^{1-11iota}, |F| <= eps^{1-12iota}.
17. **<zt,Qz> stays Hermitian for real y. OK.** P_nu is real, so the mean value of d^2P/dzt_ndz_m satisfies conj(Qh_nm) = Qh_mn. Reality is kept in each step because F is real (uniqueness in (4.5)).
18. **Step 4. OK.** Displacements against distances: y: eps^{1-13iota} against eps^{15iota}/8; th: 8eps^{1-27iota} against sig; z: 8eps^{1-12iota}/(r w) against r w/8, that is 64 eps^{1/4-15iota} <= 1. (4.10): the |.|_*-ball of radius r_nu/4 around points of D'_{nu+1} lies in D^{(4)}; 3/5-3/8 = 0.225 > 1/5.
19. **Step 5. OK.** (N+P)oPhi = N+{N,F}+P+int{(1-t){N,F}+P,F}oPhi^tdt with {N,F} = Nh-P_K^low+Er gives exactly the G_t of the text. Exponents against 6/5: P^{>=3}: 1.225; tail: 2; Er: 1.5; bracket: 1.233.
20. **Step 6, domains. OK.** All new modes have |x| > L_nu (new s in S even > 2L_nu). D_{nu+1} restricted to the old modes lies in D'_{nu+1}, Phi_nu(D'_{nu+1}) in D^{(3)} in D_nu. (a): C delta^{2M}eps_{nu+1}^2.
21. **Step 6 (b). OK**, all four cases (Section 4 below).
22. **Step 6 (c) and the normal form. OK.** For old normal n: (d_nZ)(I(pi_nu y))+(d_nD)(I(y)) = (d_nZ)(I(y)); for new n: d_nD = (d_nZ)(I(y)); constant terms: Z(I(pi_nu y))+D(I(y)) = Z(I(y)); new s in S bring E_sy_s. So N^{nf}_{nu+1} has exactly the form (4.1). |P_{nu+1}| <= (1/4+1/8+1/8+o(1))eps_{nu+1}.

### Section 5

23. **Zones. OK.** For y in Y\O take the first nu with pi_{nu+1}y not in O_{nu+1}; then y is in Zone_nu. Zone_nu depends on finitely many coordinates and is a Borel set.
24. **Monotonicity. OK** (Section 4 below). Section diameter <= 2al_nu/((p|lam|/8)eta_j^{p-1}).
25. **Sum. OK.** al_nu/eta_j^p <= eps_nu^{2iota}; the number of triples #Kk_nu(1+2N_nu+3N_nu^2) is slow; sum eps_nu^{iota} <= 2eps_0^{iota} = 2delta^{2p+iota}.

### Section 6

26. **Convergence. OK.** The segment from x(th) to Phi_nu(x(th)) is real and lies in D_nu (eps^{3/5} < r_nu, rho_nu). Phi_0o...oPhi_{nu-1} is defined on it and increases lengths at most by prod(1+eps_j^{1/5}) <= 2. In case (I) the angles of modes that have not yet entered are not changed; the norm |.|_* contains a supremum over all modes, so the limit is uniform in infinitely many modes.
27. **Continuity in the product topology. OK**, in ||.||_{a/2} (tails <= C delta e^{-a|x_s|}). The text correctly does not claim it in ||.||_a.
28. **Frequencies. OK.** Change <= 2eps_nu^{1-15iota}+C e^{-(mu/4)L_nu}·slow, and e^{-(mu/4)L_nu} <= eps_nu^{4.8}. |k.om| >= al_nu-2K_nu eps_nu^{1-16iota} > 0.
29. **The limit solves the FULL equation. OK.** (i) On the modes of A_nu the curve xi_nu solves the truncated system up to DPsi_nu X_{P_nu} = O(eps_nu^{3/5}) in |.|_*. (ii) The truncated vector field is that of H_0+Z+R evaluated at Pi_nu q^{(nu)}, for every n in A_nu. (iii) Pi_nu q^{(nu)} -> q in X_{a/2}, uniformly for t in bounded intervals. (iv) X_{H_0+Z+R} is continuous on a ball of X_{a/2}: E_n is bounded; |d_nZ| <= C h^p; X_R has decay kap_{a/2} = 2a(M-1) >= a and is Lipschitz by Schwarz's lemma. (v) Every mode is in A_nu for large nu. So the integral equation holds for every n with the complete Hamiltonian; nothing is dropped. Then Phi carries it to (NLS) by (2.5).
30. **Estimates, injectivity, Bohr-Fourier coefficients. OK.** eps_0^{3/5} <= delta^{2p+1} with a huge margin. In case (I) y_s^{1/2} >= delta w_s, so all errors are relative to the (tiny) amplitude of the far modes. This is essential and it is true.
31. **Sections 1 and 7 (not my main task): no error seen.** Lemma 1: the fractional moment recursion, F(E) = eps^2||(H'-E)^{-1}chi||^2, psi(0)^{-2} = 1+F(E), Chebyshev and spectral averaging are right in outline. c_d < 1/2, so the site of a good mode is an admissible centre.

## 4. The three places named by the author as the hardest

**(A) (2.7): the decay e^{-kap|x_k|} survives the compositions.** d_k(goPhi) = sum_l(d_lg)oPhi (DPhi)_{lk}: the matrix acts by its transpose; the norm of Mat is symmetric in rows and columns, so this is allowed. |(d_lg)(Phi(v))| <= C||Phi(v)||^{2M-1}e^{-kap_a|x_l|}: the decay comes from (2.1) at the point Phi(v), which is again in X_a with norm <= 2||v||.
The weight must satisfy kap_a <= mu/4: kap_a <= 4a_*r_+ = mu/8. This is where r_+ (and not only M) enters the choice of a_*. All parts of R_j are of one of three types: polynomials of index > J (then r >= M and 2a(2r-2) >= kap_a); integrals over t of (ad^{J+1}G)oPhi_j^t; R_{j-1}oPhi_j. Only J compositions occur, so the constants stay bounded.
Test with real compositions in 80-bit arithmetic (script f; p = 1; J = 1, 16 sites, 40 potentials; J = 2, 10 sites, 14 potentials): |d_kR|e^{4a(M-1)|x_k|}/||v||^{2M-1} does not grow with |x_k| (slope of the mean of log10: -0.115 and -0.083 per site; the proof predicts -0.130 plus the effect of a power), and it is independent of ||v|| to 3 digits. For J = 1 and ||v|| = 0.05 the values of |d_kR| fall from about 1e-8 to about 1e-17 over 15 sites, those of |v_k| only by the factor e^{-4.5}.

**(B) Step 6 (b).** Input: n is an old mode with first index nu(n), |I_noPsi-I_n| <= 2eps_{nu(n)}^{1-14iota}; only n in A_nu contribute because I_n does not change for new n. log(1/eps_{nu(n)}) = (5kap/12)L_{nu(n)} >= (5kap/24)|x_n| because |x_n| <= 2L_{nu(n)} in all cases.
 - m new, not in S, n arbitrary (normal or in S): the exponential e^{-(mu/4)|x_n-x_m|} moves the decay from x_n to x_m (mu/4 >= 2kap > 5kap/24): <= e^{-(5kap/24)(1-14iota)L_nu} = eps_{nu+1}^{(5/12)(1-14iota)}. With |I_m| <= eps_{nu+1}^{3/4}: exponent 1.1608.
 - m new in S, n normal: |x_n-x_m| > 2L_nu-L_nu.  - m new in S, n in S_nu: |x_n| <= |x_m|/2, so |x_n-x_m| > L_nu. Both: eps_{nu+1}^2.
 Independent check (script g): brute-force minimum over all positions and nu <= 45. Smallest exponents of eps_{nu+1}: (n in S, m normal) 1.217; (normal, normal) 1.572; (n in S, m in S) 2.467; (normal, m in S) 2.822. All > 1.1.
 Negative control: with S_nu = {|x_s| <= L_nu} the case (n normal, m in S) gives 0.822 < 1, the step fails. So the factor 2 in the definition of S_nu is necessary, and the text has it.

**(C) (4.2) for arbitrary pairs, and Lemma 8.** f = dg/dy_s or Qh, |f| <= B on U(O;rho/2), y, y' in U(O;rho/8), m = max|y_s-y'_s|/eta_s. If m >= rho/4: |f(y)-f(y')| <= 2B <= 8Bm/rho; no path between y and y' is needed, they may lie in different components. If m < rho/4: the disc y+t(y'-y)/m, |t| < 3rho/8, lies in U(O;rho/2) (1/8+3/8 = 1/2), and Schwarz's lemma gives 2Bm/(3rho/8) <= 8Bm/rho. Then B.8/rho has the exponents 1-15iota-9iota and 1/4-4iota-9iota. So (4.2) is true, also over the holes of O.
 Use in Lemma 8: y, y' in O_nu differ only in y_j. (i) The diagonal part (E and Z) is diagonal in the standard basis for all six operators; each entry increases (after multiplication by sgn(lam k_j)) by >= (p|lam|/4)|k_j|eta_j^{p-1}t, for every sign s_1, s_2, because the d_nZ and d_mZ terms enter (2.9) with absolute values. An operator that is diagonal with entries >= c is >= c as a quadratic form. The constants E_n, E_m, of either sign, cancel in the increment. (ii) The part from g_{nu'}, Qh_{nu'} depends on y_j only if nu' >= nu(j); its increment is <= |k_j|eps_{nu(j)}^{1/4-15iota}t/eta_j, and eta_j^p >= eps_{nu(j)}^{6iota}, so it is at most half of (i). (iii) Weyl: A' >= A+c implies lambda_l(A') >= lambda_l(A)+c for each l in increasing order. This compares two single points; continuity of the eigenvalue in y_j is not needed. So the y_j in the zone lie in an interval of length 2al_nu/c.
 The bound is uniform in k (|k_j| >= 1 helps), in n, m and in the step.

## 5. Coordinator's items (a), (c), (g)

### (a) The scheme with numbers

*S = {one mode}, p = 1.* Z_1 = (lam/2)[sum T_nnI_n^2+4 sum_{n<m}T_nmI_nI_m]; twist lam T_ss (about lam). By gauge invariance only k = +-1 (terms z, zt) and k = +-2 (zz, zt zt) occur in degree <= 2, with the divisors om_s-E_n-... and 2om_s-E_n-E_m-.... These are bounded below by (P4) (r = 1, 2) by a slow quantity, so for b = 1 no amplitude would have to be excluded; this agrees with the classical fact that the branch u = e^{-i om t}phi exists for all small amplitudes. The text excludes more (all k), which does no harm.
*S = {two modes}.* k_1+k_2 in {0,+-1,+-2}; the first true small divisors are j(om_1-om_2), j om_1-(j-1)om_2-E_n, ...; the two twists are lam T_11, lam T_22; the coupling is 2|lam|T_12 <= 4theta_1|lam| = |lam|/300, at any distance of the two modes.
*Case (I).* New s in S enter when 2L_nu passes |x_s|; their twist lam T_ss is of order 1 for p = 1, their amplitude range has length eta_s = delta^2e^{-4a|x_s|} >= eps_nu^{6iota}.

Actual size of the parameters (script d: p = 1, d = 1, mu = 1, ALL constants C set to 100, slow factors taken exactly as they occur; the smallest admissible log(1/eps_0) is computed, then two and more steps are followed):

| quantity | S one mode, nu = 0 | nu = 1 | nu = 2 | case (I), R_0 = 10, nu = 0 | nu = 1 | nu = 2 |
|---|---|---|---|---|---|---|
| log10 eps_nu | -1.374e5 | -1.649e5 | -1.978e5 | -3.216e5 | -3.859e5 | -4.631e5 |
| log10 r_nu | -5.15e4 | -6.18e4 | -7.42e4 | -1.21e5 | -1.45e5 | -1.74e5 |
| log10 al_nu | -1099 | -1319 | -1583 | -2573 | -3088 | -3705 |
| log10 rho_nu | -1236 | -1484 | -1780 | -2895 | -3473 | -4168 |
| K_nu | 1.27e7 | 6.07e7 | 1.64e8 | 2.96e7 | 1.42e8 | 3.84e8 |
| L_nu | 6.07e9 | 7.29e9 | 8.75e9 | 1.42e10 | 1.71e10 | 2.05e10 |
| b_nu | 1 | 1 | 1 | 32 | 32 | 32 |
| log10 of the bound of N_nu | 31.4 | 31.6 | 31.8 | 32.5 | 32.7 | 32.9 |
| log10 #Kk_nu | 7.4 | 8.1 | 8.5 | 248.7 | 270.5 | 284.3 |

Here log10 delta = -67.3 (S finite) and -157.6 (case (I)). All inequalities of Sections 3 to 6 hold at nu = 0,...,79 at this delta, with no exception, and for each of them log(left side/right side) decreases from step to step (script i). For two modes only Th_nu and #Kk_nu change (log10 #Kk_nu: 14.8, 16.2, 17.0).
So the set of admissible delta is not empty and does not shrink with nu; but delta_0 is astronomically small (a = 3.1e-8 mu for p = 1): the theorem is an existence theorem.

End-to-end run of the scheme on true small systems (script e; chain of 4 sites, for S = {s1} of 3 sites; p = 1, lam = 1, hopping 0.12, y = (0.030,0.022); one Birkhoff step, Hamiltonian kept up to degree 12, then the KAM steps with exactly the formulas of Section 4; floating point; |P| = weighted size of the part of degree <= 2):

| configuration | modes A_0, A_1, ... | size of P_nu, nu = 0, 1, 2, ... | difference of U(th+t om) and the direct solution at t = 1, 50, 300 |
|---|---|---|---|
| S = {s1} | {s1,n1}, then n2 enters | 1.8e-6, 3.0e-8, 5.4e-13, 7.0e-18 | 3e-13, 2e-11, 9e-11 |
| S = {s1,s2} | {s1,s2,n1}, then n2 enters | 3.3e-7, 3.1e-8, 8.1e-13, 2.0e-19 | 2e-15, 9e-14, 3e-13 |
| as in case (I) | {s1,n1}, then s2 (in S) enters, then n2 | 9.3e-8, 3.2e-7, 3.1e-8, 8.1e-13, 2.0e-19 | 2e-15, 9e-14, 3e-13 |

(In a step in which a new mode enters P_nu decreases little or not at all, because these systems are small and L_nu is not large; after that the decrease is quadratic.) Without the maps Phi, Psi the difference is about 1e-4 to 1e-3. This confirms on real data the signs in (4.7), the order of the compositions, the normal form (4.1) after a new mode has entered, also for a new mode in S, Hermitian Q (defect <= 1e-18), and that the torus solves the original equation.

### (c) Exponents and domains

Script a (exact fractions, written before I saw the author's script): 79 inequalities for each p in {1,...,40,100,1000}; strict where a slow factor or a constant has to be absorbed. No failure. Smallest margins for strict inequalities: 0.0005 (norm of p_k, F1) and 0.001 = iota (several); these suffice, since slow factors are beaten by any fixed positive power. J = 999 is not a special value: with the exponents of the text the list holds for every J >= 600 (script i; for J = 599 the only failure is 5/8-15iota > 3/5).

| step | y-radius / rho_nu | loss in Im th | z-radius / (r_nu w_n) |
|---|---|---|---|
| D_nu contains D^{(0)}, D^{(1)} (F), D^{(2)} (derivatives of F; G_t), D^{(3)} (flow, bracket), D^{(4)} (start of flow) | 1, 7/8, 3/4, 5/8, 1/2 | 0, 1, 2, 3, 4 sig_nu | 1, 7/8, 3/4, 5/8, 1/2 |
| D'_{nu+1} | rho_{nu+1}/rho_nu <= 1/4 | 5 sig_nu | r_{nu+1}/r_nu <= 1/4 |

Total loss in Im th: sum 5sig_nu = pi^2/24 = 0.411 < 1/2.

### (g) Constants

| constant | depends on | uniform in nu / in the mode? |
|---|---|---|
| c_d, C in (P1), (P2); A_0, C(mu_1) in (P3) | d; V, mu_1 | yes; growth (1+abs x)^{2d+1}, (1+abs x_n)^{A_0} is written explicitly |
| gamma_r, tau_r in (P4), r <= Jp+1 | V, r | yes |
| norms and exponents A of F_j, Z_i, P_{j,i} | V, p, lam, J | yes; finitely many polynomials |
| C in (2.1), (2.2) for r <= r_+ | the same and a (size (A'/2a)^{A'}) | yes; the power of 1+abs x_k is absorbed by e^{-2a abs x_k}. Used for a_* and a_*/2: two values |
| r_*, C in (2.7), (2.8) | the same; J compositions | yes |
| C, A in (Z1), (Z4) | the same | growth (1+abs x)^A is explicit; it is absorbed where used: Lemma 6 (e^{-4ap abs x_j}), Step 6 (b) (slow, abs x_n <= 2L_nu), Section 6 (slow) |
| C in (Z2), (Z3) | the same | yes (r = 2: sum T_nm = 1; r >= 3: absorbed by e^{-4a(r-2) abs x_m}) |
| R_0 | V, p | chosen once, before delta |
| C_w | (I): 1; (F): max_S 1/w_s, depends on S | yes |
| C_1 in (4.3) | (Z2), C_w | yes: old steps enter with sum eps_{nu'}^{1/4-19iota} |
| slow factors c_nu, N_nu, Th_nu, #Kk_nu, b_nu, K_nu, L_nu | formulas in nu and log(1/eps_nu) with fixed constants | not uniform, but sup_nu X_nu eps_nu^c -> 0 for each c > 0; finitely many families |
| Lipschitz constant of q(.) in Section 6 | C_w | yes |
| C in Lemma 8 | p, lam | yes; only finitely many conditions on delta |
| delta_0 | everything above, S | chosen last |

I found no constant that depends on nu or on the mode without this being written.

## 6. Computations

Mine (all pass; one core, each < 3 minutes): a_exponents (exponents, domains), b_homological (exact algebra of Step 3), c_twist ((2.6), Lemma 6, (2.9)), d_two_steps (numbers of (a)), e_toy_kam with arguments 1, F, I (end-to-end), f_remainder_decay ((2.7)), g_step6b_scan (Step 6 (b) with negative control), h_Z2_decay ((Z4) for the real Z_2), i_robustness (other J; margins as functions of nu).

The author's scripts, rerun: `code/check4_algebra.py` (9 s) and `code/check4_exponents.py`: outputs identical to the files in `code/`. I read them. check4_algebra checks (4.7) with one angle, two normal modes and general functions Q(y) (it defines P from F, so solvability is not tested; my script b goes from P to F, with two angles), Taylor's formula to third order, (2.6) for p = 1, 2. check4_exponents contains the same list of exponents as mine; the two lists agree where they overlap.

## 7. CHANGES4.md

A diff of the frozen copy and the working file shows exactly six changed places, those listed. My verdict covers them.
1. R_0 >= 1: used in b_nu <= C(1+log L_nu). Right.
2. ||DPhi-1||_{Mat} <= 1/2 in Proposition 4 (i): follows from (2.4) for J maps and small r_*. Right. It gives a Lipschitz constant <= 1/2 of Phi-id on balls of X_a and of X_{a/2}, since Mat acts on both with norm <= ||.||_{Mat}.
3. Lemma 5 for all a <= a_*: right (only 4a <= mu/(8r_+) is used).
4. S_0 not empty: harmless condition on delta.
5. X_R continuous on X_{a/2}: right; one needs kap_{a/2} = 2a(M-1) >= a.
6. Injectivity: right. Each Psi_nu(x(th))-x(th) depends on finitely many angles and is 2pi-periodic in each, so g(th'+2pi m) = g(th') for every m in Z^S, also with infinite support; then |th-th''|_infty is finite and <= half of itself. The new order of the argument is better than the old one.

## 8. Remarks on the text (none is needed for correctness)

1. Theorem D: a depends on p, but stands before "all p >= 1". Better: "for every p there is a = a(p,mu)". (a does not depend on d.)
2. eps_0 denotes the hopping threshold in Corollary E and Section 7 and the first KAM error in Section 3. The text warns about eps, not about eps_0.
3. Step 1: ||dQh/dy_s|| <= eps^{1/4-19iota} follows from the entry bound eps^{1/4-3iota}; from the rounded norm bound eps^{1/4-4iota} one would get a factor 2 too much. One word would help.
4. A sentence on the size of delta_0 and a (Section 5 (a) above) would prevent a wrong impression of the strength of the result.
5. The factor 2 in S_nu = {|x_s| <= 2L_nu} deserves a remark: without it Step 6 (b) is false.

## 9. Literature check

Left to the other referee, as ordered. (In the final version: a short search for almost periodic solutions with fixed random potential.)

## 10. What I could not check

- The inputs: Theorem B (iii) of CONSTRUCTOR2.md (non-resonance (P4) for all orders up to 999p+1), Lemmas 1, 3, 4 of CONSTRUCTOR3.md, and the localization theorem (L) in the literature. They were audited by others.
- No numerical experiment can reach the true parameters (delta < 1e-67). The experiments test signs, bookkeeping and exponential rates, not the smallness conditions; these are covered by the exponent lists and by script d with C = 100.

## 11. Verdict

**Case (F): VALID. Case (I): VALID.** Conditional on the inputs in Section 10.

The three most serious points (none is an error):
1. The whole construction rests on (P4) at all orders up to 999p+1 and on (2.7). If (P4) failed at a single order, the normal form and with it kap = 4a(M-1) would be lost. (2.7) itself I have checked by hand and by experiment.
2. Case (I) is a theorem on SPARSE sets of good modes. The sparseness is used three times (twist, slow factors, Step 6 (b)), and the factor 2 in S_nu is necessary. The result should not be announced for general infinite S.
3. delta_0 and a are extremely small (delta_0 < 1e-67, in case (I) < 1e-157, already if all constants were 100; a = 3e-8 mu for p = 1) and depend on V and S. It is an existence theorem.
