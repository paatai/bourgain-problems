# AUDIT5D-KAM: second, independent hostile audit of Theorem D (tori with a positive density of excited modes)

Independent sub-agent, 22 December 2026. AI audit of an AI-generated proof; no person has checked this text. FIRST VERSION, 15:53 UTC.

Audited text: `audit5/CONSTRUCTOR5-section10-frozen-1500.md` (sha256 e3de7069ce3e64f011a513863824c43f910cea4c070dbca38a38f94dea71d20a).
Also read completely, because Section 10 uses it:
- `audit5/CONSTRUCTOR5-frozen-1410.md` (sha256 a0b25a68b0db4fcd5a0c2f5c2cb9651132941bd4c4fa30c248ac7aef3362dfed). I rederived Lemmas 1-5, Prop. 6, Lemma 8 and Section 5.
- `audit5/CONSTRUCTOR5-section9-frozen-1500.md` (sha256 617b7f038453c6313f54b1169aaed2416cf67b66eceaf83d178ade4524039009). I rederived Lemmas 11 and 12.

Not read before this version: AUDIT5.md, AUDIT5B.md, AUDIT5C.md, AUDIT5D.md and the scripts of the other auditors.
My scripts and their outputs: `audit5d-kam/scripts/` (Section 6). The author's scripts were not supplied with Section 10, so all computations are my own.

Notation: LL_m, X, NN, HH stand for the script letters L_m, X, N, H of the text; dd_m = 2e_m^{0.9}.

## 0. Verdict in short

**Theorem D is VALID.** I assumed that it contains an error and rederived every estimate of Section 10 twice, with the parts of Sections 1-5 and 9 that it uses. I found no error and no gap. Section 7 lists six remarks on the text; none of them is needed for correctness.

The two questions of the order:
- **Is there a resonance that cannot be removed by varying one V_i? No.** For every k != 0 and every sign pattern the combination moves with speed >= 5/8 in the V_i with |k_i| maximal, for ANY two values of V_i with the same history. The combinations with k = 0 do not move, but they are never divided by: they stay in the normal form (Section 3.1).
- **Is anything infinite when the number of modes in a box is comparable to its volume? No.** The number of modes enters only through powers of R_m, which e_m = exp(-R_m^beta) beats. The dangerous quantity is LL_m; it stays below exp(R_m^{beta/2}) only because the strips are proportional to log(1/rho_j) (Section 3.2).

The three most serious points (none is an error): the result is purely qualitative (eps_0, L_0); the torus is not of full dimension, and the Diophantine half of the sheet is not answered; one old paper could not be read (Section 10).

## 1. Claim as stated (Theorem D, shortened)

i du_x/dt = eps(Delta u)_x+V_xu_x+lam|u_x|^{2p}u_x on Z^d; V_x independent, density <= D_0, |V_x| <= V_*.
There is eps_0(d,D_0,V_*) > 0 such that for 0 < |eps| <= eps_0, every beta in (0,1), p >= 1, lam in R, almost every V and all sufficiently large L = 2^n there are S in Z^d and rho_j^0 (depending on V and L) with
(i) lower density of S >= 1-C|eps|^{1/8}; (ii) exp(-C(L+|j|)^beta) <= rho_j^0 <= exp(-2|j|^beta);
and a set T_V in [1,2]^S of product measure >= 1-1/L such that for tau in T_V, rho_j = tau_jrho_j^0, there are omega in R^S and a continuous injective U : T^S -> l^2 with
(iii) k.omega != 0 for every finitely supported k != 0, |omega_j-V_j| <= |eps|;
(iv) U(theta+t omega) solves the equation, is Bohr almost periodic, and its orbit closure U(T^S) is homeomorphic to T^S;
(v) |u_j(t)| >= rho_j^{1/2}/2 for all t and all j in S, the Fourier-Bohr coefficient of u_j at e^{-i omega_jt} is not 0, |U(theta)_x| <= Ce^{-|x|^beta}, sup||U|| -> 0 as L -> infinity.

## 2. Does it answer the question of the sheet?

| Sheet P218 (Bourgain-Wang 2008, end of Section 1) | Theorem D |
|---|---|
| "Almost-periodic solutions for the nonlinear random Schrodinger equation" | Yes: exact solutions with infinitely many rationally independent frequencies, every d, fixed small eps, almost every V, fixed lam and small amplitudes. |
| "In order to construct almost-periodic solutions, we will need more informations on the spectrum of the linear operator H = eps Delta+V." | Bypassed. The potentials V_j at the excited sites are the parameters; of the spectrum only the localization of H in thin boundary shells is used. |
| "Diophantine properties of Anderson eigenvalues"; "no Diophantine property of the eigenvalues seems to be known at present" | Not answered. (10.4) concerns the frequencies omega of the nonlinear torus and the normal operator H_X+M of a finite box, not the eigenvalues of H. |

- The first half of the sheet is already answered by Theorem A of the same author (sparse S; audited by others, not by me). Theorem D is a much stronger form of that answer.
- Small amplitude replaces the small constant of Bourgain and Wang: v = u/c solves the equation with lam c^{2p} in place of lam.
- **A caution for the public wording.** Bourgain himself stated the problem more sharply in "Nonlinear Schroedinger equation with a random potential", Illinois J. Math. 50 (2006) 183-188, p. 184: "(b) Suppose eps != 0 in (1.1) and (1.2). Construct [...] almost-periodic solutions (on a full set of frequencies)". Theorem D gives density >= 1-C|eps|^{1/8}, not the full set. It should not be called a solution of the problem in this form. The author's Remark 10.5(2) says this correctly.

## 3. The two questions of the order

### 3.1 Resonances

Let V, V' differ only in V_i, i in S_m, and have the same history. Three facts decide the question.

1. *V_i does not occur in H_X or H_Sh.* X = Lam_m\S_m, and S_m does not meet the shells, because S^{(m)} is in B_m^{in}. So the normal frequencies feel V_i only through M.
2. *Column sums.* H_B psi^{(j)} = xi_jpsi^{(j)} for V and V' gives (xi_j-xi_j')<psi^{(j)},psi'^{(j)}> = (V_i-V_i')psi^{(j)}_ipsi'^{(j)}_i. Since psi^{(j)}_i = delta_{ij}+O(|eps|^{3/4}e^{-7|i-j|}), summation over all j gives sum_j|(xi_j-V_j)-(xi_j-V_j)'| <= C|eps|^{3/2}|V_i-V_i'|, with C independent of the number of modes. In the same way ||M-M'|| <= C|eps||V_i-V_i'|. The KAM corrections add at most sum_q 7Q_q^2e_q. This proves (N1').
3. *Slope.* Let |k_i| = max|k_l|. Then k.omega changes by at least (7/8)|k_i||dV_i|, and each eigenvalue of H_X+M (ordered, Weyl) by at most |dV_i|/8. So |d(V)-d(V')| >= (7/8-2/8)|V_i-V_i'| = (5/8)|V_i-V_i'|.

These are inequalities for two arbitrary points, not statements about derivatives. This is essential, because the set of V_i with a given history need not be an interval. Crossings of the ordered eigenvalues do no harm, since Weyl's inequality holds for them too.

Special cases that I looked at one by one:

| Combination | Speed in V_i (i with maximal abs(k_i)) |
|---|---|
| k = e_i+e_j-e_l-e_n | 1+O(eps^{3/2}), for each of the four sites (up to the KAM corrections, which are tiny) |
| omega_i-mu_a, a next to i | 1+O(eps) |
| 2omega_i-mu_a-mu_b (the case that needs information on the spectrum in other approaches) | 2+O(eps) |
| omega_i-omega_j+mu_a-mu_b | 1+O(eps) |
| long k, or k on far sites | >= (7/8)abs(k_i)-1/4 |
| k = 0: mu_a-mu_b | 0, but no division: [R] keeps every term conj(z_x)z_{x'} with k = 0. Gauge invariance excludes k = 0 for terms z, zz and their conjugates |

*Where could such an argument fail?* At an avoided crossing. If two sites i, l close to each other had nearly equal potentials, their eigenvectors would be mixed, both frequencies would move with speed about 1/2 in V_i and in V_l, and k = e_i-e_l would have slope about 0. Goodness excludes this. By (1.1) with A = 4 the mode psi^{(i)} has at l only the size C|eps|^{3/4}e^{-7|i-l|}, for every V in the history. So the definition of S removes exactly this obstruction. Script c tests clusters at the edge of the allowed set.

### 3.2 Infinite or too large quantities

b = |S_m| is comparable to R_m^d. All places where b could enter:

| Quantity | Behaviour | Reason |
|---|---|---|
| sum over all k of 1/W_k | finite, independent of b | product formula; limit e^{2.89}, e^{3.43}, e^{2.49} for d = 1, 2, 3 (script a) |
| LL_m = sup_k(1+abs(k))^2W_k^6e^{-sigma.k} | <= exp(R_m^{beta/2}) | a factor of the product can exceed 1 only if Z_q < Cm^2log R_q, so only for at most Cm^{3d/beta} modes. With strips of equal width it would be exp(cR_m^d), and the scheme would fail |
| norms of vector fields | powers of R_m | maxima over the modes; b enters only through N = 1+b+2abs(X) <= Q_m |
| (N1') | independent of b | column sums, 3.1 |
| removed measure in stage m | <= R_m^{-2} | one variable V_i at a time: no factor (2D_0)^b; at most R_m^{kap_2+1} histories instead of 2^{cR_m^d} sets S |
| total loss of the strips over infinitely many stages | <= 0.3454Z_q < Z_q/2 | sum of 1/(m-q+1)^2 |
| sup of the l^2 norm | finite, -> 0 as L -> infinity | sum_m abs(Lam_m)A_m^2, A_m = Cr_m^{2/3} |
| injectivity on T^S, S infinite | uniform in j | sup-distance on T^S; h_j^0 by the row sums of Phi, h_j^1 by sum_{m'}abs(S_{m'})dd_{m'} |

## 4. Attempts to break the claim

1. **Far-apart values of V_i with the same history.** See 3.1. Lemma 14 gives the Lipschitz bounds for all pairs; the resolvent identity G-G' = GDG' needs only that both potentials have 4-good sites.
2. **Rounding.** It gives the bound R_m^{kap_2+1} for the number of histories at once; without it one would need a semi-algebraic argument. The price is Lemma 13(a). With a = A|eps|^{-1/4}(1+4R_m)^{4d+4} its proof needs h_ma^3|B_m|^2 << 1, so kap_2 >= 14d+13 is enough. If h_m is too coarse the lemma is false (rounding can then turn a good site into a bad one). The hypothesis L >= L_0(eps) excludes this, and the text has it.
3. **No cut-off in k.** For long k the divisor gam/W_k is extremely small. The only compensation is the strip, and the part of it that stage m may use for the modes of ring 1 decreases like 1/m^2. So the critical stages for (10.5) are late ones. I maximized the factors of LL_m exactly over a (script a). For L just below the threshold L_0 the bound fails between m = 84 and m = 4527 (depending on d and beta), when the modes of ring 1 become slow. For L >= L_0 it holds for all m, because R_m^{beta/2} grows exponentially in m and log LL_m only like a power of m.
4. **Weight only in the shell.** In the core no localization is available, and none is used: w = 1 there and the l^2 bound suffices. The transfer into the shell passes through sites with w = e, and M is weighted. In the matrix equation one needs both one-sided bounds before the two-sided bound; the text has this order.
5. **Hopping from the shell to an excited site of the core.** It is not in H_X; the opening has removed it. So the sum in step (1) over x' in X\Sh is complete.
6. **Boundary against the next radius.** Lemma 17 needs exp(-ell_m) << r_{m+1}^C: ell_m = R_m^{(1+beta)/2} against CR_{m+1}^beta. Lemma 16 needs the same with ell_{m-1}. Both hold because (1+beta)/2 > beta. For beta -> 1 only L_0 grows.
7. **Large unexcited clusters, S^{(m)} empty, disconnected rings (d = 1).** No step assumes anything about the unexcited sites of the core. For S^{(m)} empty one has T_m = 0. Lemmas 13 and 14 do not use that B is connected.
8. **Conditioning.** V_i is independent of all other V_x, and the shell property depends only on V in the shells. In Prop. 18 the site i depends only on k, not on the history. So the order "fix nu, k, the number of d, then all V_x with x != i, then sum over the histories" is legitimate.
9. **Quantifiers in tau.** The set S and the numbers rho_j^0 do not depend on tau, and the construction uses only tau_j with j in S. So T_V is a set in [1,2]^S, as claimed.
10. **Trivial reading.** Could the modes be excited only formally? No: (v) gives |u_j(t)| >= rho_j^{1/2}/2 for all t, a non-zero coefficient at omega_j for every j in S, and injectivity on the whole torus.

None of these attempts succeeded.

## 5. Step-by-step check

### Section 10.1

1. **Scales and (10.1). OK.** prod_nu e_{m,nu}^{0.3} = e_m^{1.2((5/4)^n-1)}, so v_{m+1} = 2^{-beta}(v_m+1.2((5/4)^n-1)). With 2^{1+beta} <= (5/4)^n <= 2.5*2^beta: 2.4+2^{-beta}(v_m-1.2) <= v_{m+1} <= 3+2^{-beta}v_m. n is 4 to 7, since (5/4)^3 < 2 and (5/4)^7 = 4.77 > 4. (ii) follows: r_m^{4/3} <= e_m^{2.4} and R_m <= 2|j| for m >= 2, R_1 = 2L.
2. **Comparisons "used without comment". OK.** ell_{m-1} = (2^{m-1}L)^{(1+beta)/2} beats C(2^{m+1}L)^beta uniformly in m for L >= L_0.
3. **Good sites in a general finite B, A <= 4. OK.** The proofs of Lemmas 1-3 use only finite sets; the sums over x, y converge on Z^d. So the constants do not depend on B.
4. **Lemma 13(a). OK.** D = (V'-V)-(E'-E), |D| <= 3h. The n-th Neumann term is <= a(3ha|B|)^ne^{-8|x-y|}. For x, y next to j the first term is C|eps|^{-1/2}h, so eps^2<chi,(G'-G)chi> is C|eps|^{3/2}h. The sign change at E±2h gives the zero, and the whole interval lies in G*_j(2A;B_m,V'). The rounded potential satisfies |V_x| <= V_*+1/2.
5. **Lemma 13(b). OK**, from (a) and Lemma 3(c).
6. **Lemma 13(c). OK.** The rings are disjoint, so V_i enters one S^{(q)} only, through [V_i]_q.
7. **Lemma 14(a). OK.** See 3.1. xi_j is unique, because v_j is strictly increasing on G*_j(4;B,V). It is a simple eigenvalue of H_B, because a second eigenvector could be chosen with component 0 at j and would be an eigenvector of H_{B\j}. xi_i != xi_l, because psi^{(i)} and psi^{(l)} are not proportional; hence orthogonality.
8. **Lemma 14(b), (10.2). OK.** With Gr = diag(||psi^{(j)}||^2) and s^2+F'^TF' = 1, g = (1+s)^{-1}, I recomputed U^TU = 1 and the zero cross term, and the formula for M. H_B maps the span of the psi^{(j)} into itself, so M_1 = M_2 = 0. 4|x-j|+4|y-j| >= |x-y|+2dist(x,S')+2dist(y,S')+|x-j| holds term by term. The sums over j are bounded by sum_je^{-|x-j|}.

### Section 10.2

9. **Lemma 5, Lemma 5'. OK.** I rederived (i)-(v) of Lemma 5. For Lemma 5', e^{-(kap/sig)sum sigma_j|k_j|} <= e^{-kap|k|}, because sigma_j >= sig. The theta_j move by at most |F| <= sig/8.
10. **(10.3). OK.** sum_{q>=1}(1+q^2a)^{-1} <= (pi^2/6)/a <= 2/a and log(1+x) <= x.
11. **Homological equation. OK.** Signs, gauge invariance and reality are as in Prop. 6. F has coefficients i times real numbers, so {.,F} preserves real coefficients. With k = 0 and degree <= 2 only 1, y_j and conj(z_x)z_{x'} occur.
12. **Step (1), vectors. OK.** ||g|| <= gam_k^{-1}QD from the divisors -k.omega+s_1mu; then the equation on Sh with the divisors -k.omega+s_1E_nu. w(x) <= w(x_nu)e^{|x-x_nu|} against e^{-4|x-x_nu|} gives the passage to the basis psi_nu and back. Result gam_k^{-2}.
13. **Step (2), matrices. OK.** B chi solves a vector equation with -k.omega+s_2mu in place of -k.omega, and its divisors against spec(H_Sh) are mixed ones (nu in spec(H_X+M), nu' in spec(H_Sh)), which (10.4) contains. Summation over chi gives w_x|B_{xy}|, the transposed equation w_y|B_{xy}|, and the equation on Sh x Sh gives gam_k^{-3}.
14. **Step (3), Lipschitz constants. OK.** The difference of two equations has the right side dY+(k.d omega)B'-s_1(dM)B'-s_2B'dM, with weighted entries <= Q^C(1+|k|)gam_k^{-3}D. Applying (1), (2) again gives gam_k^{-6}. Here (10.4) is needed for both parameters only, not in between.
15. **Bound for F. OK.** Q^Cgam^{-6}LL e = Q^CLL e^{0.94} <= e^{0.9} if Q^CLL <= e^{-0.04}, which the smallness condition gives for kap_0 >= 25C.
16. **New Hamiltonian. OK.** {NN,F} = [R]-R and Taylor's formula give P_+ exactly as in the text; P-R has only terms of degree >= 3, because there is no cut-off. Exponents 1.29 and 1.30 against 1.25.
17. **Part (B). OK.** 1+4|Lam|+16|Lam|^2 <= 21|Lam|^2; the diameter is <= (8/5)2gam/W_k <= 4gam/W_k.

### Section 10.3

18. **Strips. OK.** Two sigma are lost in Prop. 15 and one in Lemma 17, so three per step, 3n <= 21. (21/100)(pi^2/6) = 0.3454.
19. **(10.5). OK.** If sigma_j >= (6d+28)log<j>, then q_j(a) <= <j>^{8+14a+6d+6-(6d+28)a} <= 1 for a >= 1. Otherwise R_q^beta <= Cm^2log(2+R_q), so R_q <= Cm^{3/beta}. log LL_m <= Cm^{4d/beta} is below (2^mL)^{beta/2} for all m at once, if L >= L_0, because sup_m m^{4d/beta}2^{-m beta/2} is finite.
20. **Opening map. OK.** It is canonical and gauge equivariant, since Phi, U are real and the map is unitary.
21. **Lemma 16, T_m. OK.** x and x' lie at the boundary of the ring, at distance >= ell_{m-1}-2 from S' on both sides. x is not in S', because S' is in B_m^{in}.
22. **Lemma 16, Y_m. OK.** I recomputed the four parts. The exponents are (2p+1)(2/3-1/100)-0.677, (2p+2)(2/3-1/100)-2, (2p+1)(2/3-1/100)-1 and 2p(2/3-1/100). For p = 1 they are 1.293, 0.6267, 0.970 and 1.313, and they increase with p. The theta-derivative does not use any cancellation.
23. **(J_1), stage m. OK.** (N2') uses w_m = 1 on the rings B_q with q < m and w_m(x) <= e^{dist(x,S'_m)} on B_m. The smallness condition of Prop. 15 follows from (10.5), since R_m^{beta/2} << R_m^beta.
24. **Lemma 17. OK.** At |x| = R_m the coefficient of z_x^± in F is <= r'|F|/w_m(x), and w_m(x) >= e^{ell_m}. The recursion a_{nu+1} <= 4(r_{m,nu}/r_{m,nu+1})^2(a_nu+e^{-ell_m}) gives the claim.
25. **(J_m) => (J_{m+1}). OK.** B_{m+1} does not meet Lam_m^+, and w_{m+1} = 1 on Lam_m^+. The new linear terms are exactly T_{m+1}. I also checked the identity (10.6) numerically (script g).
26. **Prop. 18. OK.** See attempts 1 and 8. The sum is <= CR_m^{2d+kap_2+1}exp(-R_m^beta/100).

### Section 10.4

27. **Domains, (10.7), (10.8). OK.** All strips are >= Z_q/2 >= 2, so Lemma 5 with s = 2 applies. The values of Psi_m at real or slightly complex theta stay in D'(1,r_m) by summing dd_q. (10.8) is Cauchy's estimate on |t| <= 1/(4dd_{m+1}).
28. **Equation. OK.** At (theta,0,0) only omega^m.y and P' have a gradient. E_m has the three parts of the text. The passage to the limit uses the integral equation in l^2 and |omega^m_j-omega_j| -> 0 for every fixed j.
29. **Independence. OK.** For fixed k: |k.omega| >= e_m^{1/100}/W_k-10|k|e_m > 0 for m large.
30. **Lower bounds, injectivity. OK.** (9/10)(2/pi)(M/2) = 0.286M > M/100. rho_l/rho_j <= 2 inside one ring; the modes of other rings enter only through h_j^1, which is O(e_m^{0.9}).
31. **Almost every V, most tau. OK.** Fubini, Markov with threshold 1/L, Borel-Cantelli over L = 2^n.
32. **Lemma 19. OK.** (1) N* does not contain V_j, so Lemma 3(c) applies conditionally on V off j. The resolvent identity between B(j,l) and B_m has two factors with distances >= l/2, and the pair (z',y) is in the range where N* gives a bound. The change of V_j is C l^Ce^{-16l} <= h_m, so Lemma 13(a) closes the step from 1/2-good to 1-good. (2) Markov and sum R_m^{-1/8} < infinity. (3) Hoeffding in residue classes modulo 2l_m+3; the inner rings q < m are counted at R = R_q. (4) The shells have o(R^d) sites.
33. **Remarks 10.5. OK.** Order of the constants: eps_0(d,D_0,V_*), then kap_2, kap_1, kap_0 (d only), then L_0. There is no circle.

### Sections 1-5 and 9, as far as used

34. **Lemmas 1, 2, 3, 4 and Section 5. OK.** In Lemma 2 the change of variables uses F'(E) = |psi(x)|^{-2}; the exponent 3/2 of |psi_n(x)| leaves the bound D_0|I|q^{|x-y|}.
35. **Lemmas 11, 12. OK.** Only the estimates (9.3) and the algebra are used in Section 10.

## 6. Computations

One core, `OMP_NUM_THREADS=1`. Each script has its output next to it.

| Script | What it tests | Result |
|---|---|---|
| a_parameters | (10.1), all exponents, strips, (10.5) with exact maxima, (10.3), size of L_0 | all OK; inf v_m = 2.82; smallest exponent in Lemma 16 is 47/75; (10.5) holds for all m from L_0 = 2^174, 2^75, 2^45 on (d = 1, beta = 1/4, 1/2, 3/4), 2^186, 2^81, 2^49 (d = 2) and 2^193, 2^85, 2^52 (d = 3): each m <= 20000 separately, larger m by the argument of the text |
| b_opening | Lemmas 13, 14 with the literal definition of goodness; up to 252 sites with 120 opened (d = 2), 118 with 104 opened (d = 1) | identities to 8.2e-15; for eps <= 1e-6 max_i sum_j abs(d(xi_j-V_j)/dV_i) <= 7.9e-8 and norm of dM/dV_i <= 3.4e-9; allowed 1/8 |
| c_worst_case_opening | clusters at the edge of 4-goodness, eps = 1e-16 to 1e-64, 160 digits | all ratios to the claimed powers of eps are bounded; the constants are large (sum_j abs(d(xi_j-V_j)) is about 4e8 eps^{3/2} abs(dV)) |
| d_homological_shell | steps (1)-(3) of Prop. 15 with core-core, core-shell and shell-shell divisors tuned to gam | growth gam^{-1} (vectors), gam^{-1} to gam^{-2} (matrices); claimed gam^{-2}, gam^{-3}, gam^{-6} |
| e_histories_twist | one V_i runs through all histories, eps = 3e-4 | smallest slope inside one history 0.99946 in 1,930,926 comparisons (proved 5/8), including e_i+e_j-e_l-e_n, 2e_i-mu_a-mu_b, e_i-mu_a, long k; goodness of V for rounded 2-good sites <= 2.0008 (allowed 4) |
| f_toy_kam (C++ and Python) | the whole algorithm end to end: 4 of 6 and 5 of 7 sites excited, eps = 0.05, a resonant pair of unexcited sites, no cut-off in k | errors abs(P_+) = e^{1.86}, e^{1.42}, e^{1.30} and e^{1.96}, e^{1.45}, e^{1.30} (claimed e^{1.25}); up to 3694 vectors k with abs(k) <= 14; the torus solves the equation: at t = 3000 the l^2-distance to a direct integration is 6e-13 (2.5e-11 relative to rho^{1/2}); for the linear flow alone it is 3.8e-2 |
| g_bookkeeping | identity (10.6) and (J_1) => (J_2) pointwise, with boundary terms and sites in no ring, p = 1 and 2 | relative error <= 2.2e-15 |

In case f the later steps show an exponent near 1 only because the script has a floor for the radius (r >= 1e-7) and drops terms below 1e-19. These steps are not a test of the claim.

What these computations can and cannot show: they confirm the algebra, the powers of eps and gam, the slopes and the convergence of the scheme on small systems. They cannot reach the asymptotic regime L >= L_0 of the theorem; for this only the proof counts.

## 7. Remarks on the text (none affects validity)

1. In "Equation" (10.4) the vector omega^{m,fin} has only the components j in S_m. For u_m(t) = U_m(theta+t omega^m) with theta in T^S one should add: omega^m_j := omega_j for j not in S_m (U_m does not depend on these theta_j).
2. The constant C in (10.1) grows like 1/beta as beta -> 0 (sup v_m = 5.9, 24, 498 for beta = 0.5, 0.1, 0.005). Only L_0 sees it.
3. It may help the reader to say in Prop. 18 that the set of V_i with a given history need not be an interval, and that (N1') and Prop. 15(B) are therefore stated for pairs of parameters.
4. Lemma 13(a) needs h_m small compared with a power of |eps|, not only of R_m. This is in "L >= L_0", since L_0 depends on eps; one clause would make it visible.
5. In the injectivity estimate the factor |S_{m'}| is not needed: apply Cauchy's estimate on the segment from theta to theta'. It is harmless.
6. eps_0 is extremely small. For the worst cluster of script c the condition sum_j|d(xi_j-V_j)| <= |dV|/16 alone needs |eps| <= 3e-7 (d = 1), because the constants in Lemma 14 contain 3^{8d+8}. L_0 is between 2^32 and 2^193 in the cases of script a; (10.5) is the strongest condition. A public text should say that the theorem is qualitative.

## 8. Literature check

Read in the original today:
- Bourgain, Illinois J. Math. 50 (2006) 183-188. Theorem 1.1 there quotes Froehlich-Spencer-Wayne for "eps = 0" with actions I_j < e^{-|j|^{1+delta}}; Poeschel reached e^{-c|j|} and "we may go up to decay I_j < exp(-(log|j|)^{1+delta}), but the case of polynomial decay rate remains open". The case eps != 0, almost-periodic solutions, is listed as a problem.
- Bourgain-Wang, arXiv:0805.4632, end of Section 1 (the passage of the sheet).
- Johansson-Kopidakis-Aubry, arXiv:1007.1912: numerical evidence for infinite-dimensional tori in the random DNLS; Froehlich-Spencer-Wayne proved them "only in a special family of modified random DNLS-type systems not including" the equation with hopping.
- Liu-Shi-Zhang, arXiv:2502.16397, Remark 1.1: "It would be very interesting if one could prove the existence of almost-periodic solutions for the nonlinear Maryland model." Hu-Sun, arXiv:2603.09243: "the existence of time almost-periodic localized states could then also be investigated."
- Cong-Liu-Shi-Yuan, arXiv:1705.01658, (1.8), (1.9): it quotes from Bourgain, J. Funct. Anal. 229 (2005), the condition ||sum l_nV_n|| >= gam prod(1+l_n^2|n|^4)^{-1}. This confirms the author's Remark 10.5(4), written from memory.
- Yuan, arXiv:1212.4559, Section 1.

Results with hopping have finitely many frequencies: Liu-Wang (arXiv:2201.00173), Shi-Wang (arXiv:2405.17513), Geng-Sun-Wang (Potential Analysis 2026), W.-M. Wang (Canad. Math. Bull. 2026). Results with infinitely many frequencies have no hopping: Froehlich-Spencer-Wayne 1986, Poeschel 1990, Bourgain 2005 and its successors (arXiv:1903.00127, 2106.13160, 1810.03135, 2405.01864, 2512.16283).

**Conclusion.** I found no earlier theorem with infinitely many frequencies for the random NLS with hopping. One reservation remains: Yuan writes that the theorem of Froehlich, Spencer and Wayne "can also be applied to the discrete nonlinear Schroedinger equation with a random potential", with the term -Delta, and refers to their Section 4.2. I could not read that section. Bourgain (2006), Bourgain-Wang (2008) and Johansson et al. (2010) all treat the case with hopping as open.

## 9. What I could not check

- MathSciNet and zbMATH; the full texts of Froehlich-Spencer-Wayne 1986, Poeschel 1990 and Bourgain 2005 (known only through quotations).
- The asymptotic regime by computation (Section 6).
- Theorems B, C and Section 9 beyond Lemmas 11 and 12; they are not used in Theorem D.
- This is an AI audit of an AI-generated proof. A human expert should read at least Sections 10.2 and 10.3 before publication.

## 10. Verdict

**VALID.** Fixes needed: none. Remarks 1-6 of Section 7 are optional.

The three most serious points:
1. **The result is qualitative.** The proof needs |eps| of order 1e-7 or less (d = 1), L_0 is astronomically large (2^45 and more in the cases computed), and the amplitudes are below exp(-L^beta).
2. **The torus is not of full dimension, and only one half of the sheet is answered.** The bad sites (density <= C|eps|^{1/8}) and the shells are not excited, S depends on V and L, and nothing is proved about Diophantine properties of the eigenvalues of H. Bourgain's own wording of 2006 asks for "a full set of frequencies".
3. **Priority.** Section 4.2 of Froehlich-Spencer-Wayne (1986) should be read before the word "first" is used in public.
