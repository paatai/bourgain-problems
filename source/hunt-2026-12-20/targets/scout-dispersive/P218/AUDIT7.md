# P218: hostile audit of Theorem F (tori of full dimension, all modes excited, cubic equation)

22 December 2026, from 17:36 UTC (end time: last line). Auditor: an AI agent. No person has checked this text or the proof.

Audited version: `audit7/CONSTRUCTOR5-section12-frozen-1732.md`, sha256 `5f43fcbcccf08677440954eac184a5f64e34b07c95f1eae664ad9a9986d7d765` (243 lines): all of it, with the remarks in 12.9.
It uses Sections 1, 2, 10 and 11 of the same author (audited by me in `AUDIT5.md`, `AUDIT5D.md`, `AUDIT5E.md`; no error was found there) and facts from outside, (P5) and (P2)-(P4) (items 2 and 40).

Own scripts, outputs and log: folder `audit7b/`.

What I knew before: I audited Theorems A, D and E of the same author and part 2 of the theorem on linear forms (`AUDIT-R0.md`). I have not read `AUDIT7-KAM.md`, the folder `audit7-kam/`, `CONSTRUCTOR4.md`, `CONSTRUCTOR6.md`, `AUDIT4*.md`, `AUDIT5B.md`, `AUDIT5D-KAM.md`, `AUDIT6.md` or `BLIND8.md`.

STATUS: FINAL (closed; see Section 10).

## 0. Verdict

**VALID WITH MINOR FIXES**, given (P5), and given (P2)-(P4) for statement (i).

I followed every formula of 12.1 to 12.8 three times by hand, the second and third time with a list of possible errors, and tested the new steps by computer. I found no error and no gap. The fixes are missing sentences and citations (Section 7). They do not change the proof.

The heart of the result is right: the coefficient 2 lam (1 - delta_{nn'}/2) T_{nn'} for all pairs of modes, shell modes included. I derived it again and confirmed it on complete tori of small chains (5.2, 5.4, 5.6).

Theorem F answers, for small hopping and almost every potential, the third item of Bourgain's problem (b) of 2006 for his equation (1.1). It does not answer it for his general models (1.2).

## 1. The claim as stated

Equation: i du_x/dt = eps (Delta u)_x + V_x u_x + lam |u_x|^2 u_x on Z^d. The V_x are independent, bounded by V_*, with densities bounded by D_0. H = eps Delta + V.

Scales: A is the least integer with A^beta >= 10^7, R_m = A^m L, ell_m = R_m^{(1+beta)/2}, rho_m = exp(-R_m^beta).

**Theorem F.** There is eps_0(d,D_0,V_*) > 0 such that for 0 < |eps| <= eps_0, lam != 0, every beta in (0,1) and almost every V the following holds for all large L = 2^i. There are finite sets S^(1), S^(2), ... with union S and an orthonormal basis (psi_n), n in S, of l^2(Z^d) such that
- (i) psi_n lives in {R_{m-2} < |x|_inf <= R_m} for n in S^(m), and there is a numbering (phi_n), n in S, of ALL eigenfunctions of H, each used exactly once, with ||psi_n - phi_n|| <= exp(-ell_{m-1}/3).
- (ii) For most tau in [1,2]^S (product measure >= 1 - L^{-1/2}) and rho_n = tau_n exp(-R_m^beta) > 0 for ALL n in S^(m), all m, there are omega in R^S and a continuous injective map U : T^S -> l^2 with
- (iii) k.omega != 0 for every finitely supported k != 0, |omega_n - E_n| <= exp(-R_{m-1}^beta/2);
- (iv) u(t) = U(theta + t omega) solves the equation, is Bohr almost periodic, and the closure of its orbit is U(T^S), homeomorphic to T^S;
- (v) the Fourier-Bohr coefficient of <psi_n,u(t)> at e^{-i omega_n t} is rho_n^{1/2} e^{-i theta_n} up to 1%, the one of <phi_n,u(t)> up to 2%, for EVERY n; |U_x| <= C exp(-|x|_inf^beta/3); sup||U|| -> 0 as L -> infinity.

## 2. What does it answer?

I read pages 183-185 again in the original (J. Bourgain, Nonlinear Schroedinger equation with a random potential, Illinois J. Math. 50 (2006), 183-188).

| Text of Bourgain | Theorem F |
|---|---|
| (1.1): i q_j' + V_j q_j + eps(q_{j-1}+q_{j+1}) + delta q_j \|q_j\|^2 = 0, d = 1, V random | This equation (up to signs and names), in every dimension d |
| p. 184: "invariant tori of full dimension (i.e., almost periodic solutions on the full set of frequencies)" | Exactly this: one frequency and one positive action for each eigenfunction of H |
| p. 184, problem (b): "Suppose eps != 0 in (1.1) and (1.2). Construct - time periodic solutions (1 dimensional tori), - quasi-periodic solutions (finite dimensional tori), - almost-periodic solutions (on a full set of frequencies)." | Third item: **answered for (1.1)**, for 0 < \|eps\| <= eps_0, almost every V, every delta != 0 |
| (1.2): models with finite range interactions, sum lambda_j prod q_k^{n_k} conj q_k^{n'_k} | **Not answered.** The proof needs the on-site cubic term (item 21) |
| Section 2: periodic solutions: Albanese, Froehlich, Spencer; quasi-periodic: Bourgain, Wang | So the third item is the one that this paper leaves without an answer |
| Theorem 1.1 (Froehlich, Spencer, Wayne, eps = 0): "an 'abundance' of invariant tori" | Not matched literally: here one gets, for almost every V, a family of tori with a parameter set of almost full measure in a product [1,2]^S of tiny actions |
| (a): actions bounded only by exp -(log\|j\|)^{1+delta}, or by a power | Not reached: the actions are exp(-\|x\|^beta), up to constants, beta in (0,1) arbitrary |

Scaling: v = rho_1^{-1/2} u solves the same equation with lam replaced by delta = lam rho_1, and its actions in the first ring are in [1,2]. So the theorem can also be read as a statement on (1.1) with very small delta and data of size one near the origin.

Where it is weak:
1. p = 1 only. For p >= 2 the identity behind the second twist is missing (items 21, 26).
2. |eps| <= eps_0 with a very small eps_0 (Lemma 2: |eps| about 1e-6 for d = 1 and V uniform on [-1,1]). Only localization is used, so eps_0 can probably be replaced by a localization hypothesis (recommended change 6).
3. Extremely small actions. A >= 10^7; for d = 1, beta = 1/2 one has A = 10^14, L_0 about 10^79 to 10^85, and the largest action is about 10^(-10^46) (5.1).
4. Existence only. Nothing follows for typical data, spreading or stability.
5. The null set of V depends on eps, beta, lam; S, psi_n and the tori depend on V and L.

## 3. Step-by-step check (the eleven places of the order)

### Place 1: Prop. 29, the KAM step with two radii

1. **OK.** The degree of y is 2 and the degree of z is 1. A bracket of terms of degree D' and D'' has degree D'+D''-2. So {P^high, F} contributes to the degrees <= 2 only through the parts of F of degree 0 and 1. At the small radius r these are measured with |P^high|_r <= r/rhob <= e. So the contribution is quadratically small, and Prop. 24 can be applied at the radius r with 2e in place of e.
   - F has degree <= 2. For such functions the norm does not increase with the radius (theta-terms decrease like r^{-2}, z-terms like r^{-1}, y- and zz-terms are constant), for every weight w. So |F| <= eh^{0.9} also at the large radius, and Lemma 5' needs nothing more than this.
   - P_+ - P^high = int {(1-t)[P^low]+tP^low,F} o X^t dt + (P^high o X^1 - P^high). The first part has degree <= 2. So the high part changes only through the second one, which is bounded at the large radius by 4f|P^high|.
   - Actions: |y| < rhob^2 with rhob about rho_{m+1}, and I_c = rho tau_c + y_c is >= rho/2. The y^2-terms have coefficients R^C r_f^{-2}, r_f = rho^{0.0026}. In the norm at radius rho they give rho^{1.99}. The domain shrinks by the factor (1-sig)^N >= 7/8 in all N steps, the small radius by eh^{0.3} per step. The condition r <= e rhob is kept, since eh^{1.3} <= eh^{1.25} times a constant factor.
   - Computer algebra (5.5): |P_+^low| = 0.0039 e^2 and |P_+^high - P^high| = 0.014 e at the large radius. The claims are e^{5/4} and e^{0.85}.

### Place 2: order of the constants, all numbers

2. **No circle. OK.** J = 1300 is absolute. A and N depend on beta only. Then the exponents of (P5) for M = 2602, then kap_2, kap_3, kap_1, kap_0, then L_0. The fixed exponents 300, 310, 2000, 20J+2 do not contain any kap_i, and all powers R^C are below rho_m^{-1/1000}.
3. **All numbers recomputed with exact fractions for A^beta = 10^7 and 10^9 (5.1). OK.** The tightest ones:

| Quantity | Exponent (of rho = rho_{m+1}, if nothing else is said) | Needed |
|---|---|---|
| r_f = rho_m^{20J+2} | 0.0026 | <= 0.005, i.e. A^beta >= 5.2e6 |
| class (E) at r = rho^{310} | 0.38 * 2598 - 620 = 367.2 | >= 366 (true for J >= 1299; for the bound rho^{360} J >= 1291 is enough, and later only rho^{300} is used) |
| class (E) at r = rho | 985.2 | >= 980 |
| terms of order >= 2 in Lemma 31(c) | 1.9896 | >= 1.9 |
| quartic terms with nu >= 2 | 0.7748 | >= 0.76 |
| chi_D at its radius (exponent of rho_m) | 3.899 | >= 3.5 |
| eh_N | rho_{m+2}^{3565} | rho_{m+2}^{2990} |
| all losses of the strips | (pi^2/24) Str_q = 0.411 Str_q | <= Str_q/2 |

   The number 2N_* = 2N+4J+2 counts 2N for the KAM steps, 4J for the normal form and 2 for Op. OK.
4. **Geometry. OK.** in_m and out_m are disjoint and the two boundaries of a ring are far apart, because ell_m/R_m <= A^{-2 beta}/10. This follows from the second relation in 12.1.

### Place 3: Prop. 30, normal form of order 2602 around the torus

5. **(12.5) for all k != 0. OK.** There is no truncation. The loss (1+|k|)^2 W_k^6 is paid by the strips, whose width grows like R_q^beta with the ring, so 𝓛_m <= exp(R_m^{beta/2}), far below every power of 1/rho_m (computed, 5.1). The number of j is <= R_{m+1}^C.
6. **Losses. OK.** One step costs rho_m^{-6.1} (divisor and its Lipschitz constant) and gains rho_m^{10(D-2)} from the smaller radius. 2J steps bring the radius from rho_m^{1.1} to at least r_f.
7. **Gauge invariance. OK.** For k = 0 the monomial has sum(alpha-beta) = 0, so Lemma 28(a) applies. For k != 0 no such condition is used, since (12.5) is required for all j with |j|_1 <= 2602.
8. **Monomials that are not removed. OK.** They have |l| >= 2, or an inactive variable, or degree > 2602. In a later step D' they are bracketed with chi_{D'}. The result has degree >= D'+1 (for example y_1y_2 of degree 4 gives degree D'+2). So nothing appears in a degree that was already treated, and what appears in a higher degree is removed in its own step, wherever it comes from. This proves (b).
9. **Terms of degree 4. OK.** They change only in step 3, by kap_4 = {K_3,chi_3} - (1/2){K_3',chi_3}, and in step 4, by the removal of K_4'. By |P_3| <= rho_m^{200} and |chi_3| <= rho_m^{190} r all coefficients of kap_4 are <= rho_m^{300}. The formula with the factor 1/2 is right, because {N_0,chi_3} = -K_3'. The bound |P_3| <= rho_m^{200} is reproduced at the next stage: no term of the classes (A), (B), (D) has degree 3, the other ones and the KAM steps give <= rho^{250}.
10. **Boundary terms (d). OK.** Phi^nf changes only theta, y and the active q_n. An active q_n carries |psi_n(x)| <= R^C e^{-2 ell_{m+1}} at the outer boundary.

### Place 4: Lemma 31, five classes

11. **The classes are disjoint and complete. OK.** |l| >= 2 (A); then j >= 4 (B); then an inactive variable (C); then k = 0 and alpha = beta (D); the rest (E).
12. **(12.6). OK.** I checked each kind of derivative (y_c, y_l, theta_c, theta_l, z_a, z_az_b), also for nu = 0 and j = 0. 20000 random monomials in logarithms: always true (5.5).
13. **Class (C). OK, and yes, it is small only because of w^{3/2}.** The maximum of the weights is e^{tg} for w = w_{m+1}^t with g >= h_1 >= ell_{m+1}/2. K^f is bounded for t = 3/2, the KAM steps use t = 0 and 1. So the gain is e^{-g/2} <= e^{-ell_{m+1}/4}, and this beats (r_f/r)^2 = exp(O(R_{m+1}^beta)). The case of one inactive z_a with old angles only is y_l e^{ik.theta} z_a: nu = 0, |l| = 1, g = h_1, the same gain. The bound (12.4) for t = 3/2 is true, because |psi_n(x)| <= R^C e^{-4|x-x_n|} and the weights compare with 3h(x)/2 (Lemma 28(d)).
14. **Class (E). OK.** Degree >= 2J+3, |l| <= 1, j <= 3 give nu >= 2603 - 5 = 2598, and each of these factors is worth q_*/r_f <= rho^{0.39}.
15. **Class (D). OK.** Expansion around I^0 = rho tau. The terms of order 1 are the new frequencies, each term of order >= 2 has degree >= 4 and is bounded by R^C (r/r_f)^2. So no term of low degree is forgotten.

### Place 5: the coefficients, (E_m)(c) and Prop. 30(e)

This is the place where an error would be fatal. I derived the coefficients again without looking at the text.

16. **y_l I_n, n = (m+1,c)^* a shell mode. OK.** The coefficient is sum_{a,b} c_{lab} eta_c(a) eta_c(b) = 2 lam sum_a T_{la} eta_c(a)^2 + small. The wanted number is 2 lam T_{ln} = 2 lam sum_{a,b} eta_c(a) eta_c(b) sum_x psi_l^2 psi_a psi_b. The terms a != b are exponentially small: psi_l does not see an inactive a (distance >= ell_m/2), and for two active ones eta_c(a)eta_c(b) is small, since an active mode does not mix with the other side.
17. **I_n I_{n'} for two new modes. OK.** The quartic term is (lam/2) sum_x |u_x|^4 over B_{m+1} (new) plus the same expression over B_m from the stage m, with the same functions psi^D. The mean over the phases of |sum a_n e^{i phi_n}|^4 is 2(sum|a_n|^2)^2 - sum|a_n|^4. So the coefficient is (lam/2)(2T - diag T), and the second derivative is 2 lam (1 - delta_{nn'}/2) T_{nn'} with T over the double ring.
18. **The missing monomials (set A). OK.** They were removed at stage m, but only those with active variables and alpha != beta. After the rotation an active z_a is +-q_{c(a)} up to e^{-ell_m}, with different c(a) for different a. So alpha != beta goes over into alpha' != beta', and nothing is lost in the terms I_nI_{n'}. I tested the counterfactual: if the inactive monomials with alpha != beta were also missing, the twist would be wrong by 7e-3 (5.5). So the distinction active/inactive in (E_m)(c) is necessary, and it is made in the right way.
19. **Transfer to the stage m+1, Lemma 31(b). OK.** For l in S^(m+1): C_{la} = 2 lam T_{la}; for old l and a in out_{m+1}: T_{la} = 0, and K contains no term with y_l and q_a.
20. **Symmetry test. OK.** On a torus the twist must be the Hessian of the averaged Hamiltonian in the canonical actions, so it must be symmetric. The formula is symmetric in (n,n'), although the two modes are opened at different stages and by different maps. On complete numerical tori d omega/dI agrees with lam (2T - diag T) up to 5e-4. It is symmetric up to 2e-6 (two rings) and 3e-5 (three rings) (5.2, 5.4).
21. **Where p = 1 enters. OK.** Only here: the averaged quartic term is a quadratic form in the actions. For general finite range interactions T would be replaced by another matrix without the lower bound T_{nn} >= 1/|Bh_q| and without the product form sum_x psi_n^2 psi_{n'}^2.

### Place 6: Prop. 33 and (12.2), (12.7), (12.8)

22. **Two contributions for modes of a shell block. OK.** delta_{q-1}(n) comes from the eigenvalue mu_c of the block (through D_a, a in out_{q-1}), delta_q(n) from the opening. Together they give the full T_{nn_0} for n_0 in S^(q-1) and in S^(q). For n in N_{q+1}\in_{q+1} there is no delta_q(n), and T_{nn_0} = 0, since the supports are disjoint.
23. **Speed in V_x. OK.** dE_n/dV_x = psi_n(x)^2 up to e^{-ell_{q(n)-1}} by Hellmann-Feynman, for ring modes exactly. All delta's that depend on V_x belong to stages >= q'-1 and have Lipschitz constants <= rho^{0.9}. The sum over n costs R^C. The error rho_{q'-1}^{0.7} is far below 0.07/|Bh_q|, the room between 1/4.1 and 1/6, also for q' = q-1, because rho_{q-2} still beats all powers of R_q. For q = 1 one has rho_0 = exp(-L^beta) and delta_0 = 0.
24. **Speed in tau_{n_0}. OK.** The bracket in (12.8) is 2 sum_x psi_{n_0}(x)^2 D_x - k_{n_0}T_{n_0n_0}. The normal modes in X enter only through D_x, with the right factor (no diagonal correction, because n_0 is not in X). For q(n) >= q+2 only stages >= q+1 occur.
25. **D_x on a cell. OK.** psi_n(x)^2 changes by at most R_{q(n)}^{-4d-10}, the number of n in two rings is <= C R^d. So D_x changes by at most kap R_q^{-2d-1}. The constants 1/4, 1/4.1, 1/3.9, 0.48, 1/6, 1/3 are consistent (1 - 2/3.9 = 0.487).
26. **The dichotomy. OK.** Case 2 needs T_{n_0n_0} >= 1/|Bh_q| (Cauchy-Schwarz) and |k_{n_0}| = kap. n_0 may be a ring mode or a shell mode. The choice of n_0, x and of the case depends only on the cell and on (k,j): D_x is formed with the unperturbed psi_n at a fixed point V* of the cell.
   Test: 15090 vectors k and j, among them rounded null vectors of the matrix psi_n(x)^2, five potentials, d = 1 and 2. The larger of the two speeds, divided by the bound of Prop. 33, is always >= 1.7 (5.3).

### Place 7: Prop. 34

27. **OK.** Thresholds <= 2 rho_m^3, twist >= |lam| rho_m/(3|Bh_q|) or >= 1/(6|Bh_q|). So the bad set on a line has length <= R^C rho_m^2/W_k in each cell. A line in V_x meets R^C cells; for tau one cell is enough. sum_k 1/W_k <= 2 over all k in Z^U with finite support; the labels in U do not depend on V. First violated condition: the frequencies of a step are defined and have the Lipschitz bounds on the set of all parameters that reached this step, and no structure of this set is used. All sets are Borel, because they are built step by step from finitely many cells and closed conditions on Lipschitz functions.
28. **Stage 0. OK.** (E_0) has no angles, so (12.5) is empty, and k = 0 is covered by (G2').
29. **Fubini. OK.** P x Leb(failure) <= C/L, so P(Leb(failure) > L^{-1/2}) <= C L^{-1/2}, summable along L = 2^i.

### Place 8: 12.7, end of the proof

30. **Domains and (12.9)-(12.11). OK.** T_{m+1} moves the old angles by chi_* = rho_m^{180} rho_{m+1}^{1/2}, and z'_a is <= rho_{m+1}^{0.49}. The complex time t_0 = rho_{m+1}^{-0.4} keeps the point in the domain. So U_{m+1} - U_m <= A_q rho_{m+1}^{0.3} on B_q.
31. **Equation. OK.** At (theta,0,0), with u = 0 outside Lam_m, the vector fields of P^high (degree >= 3), of Gam_m (bilinear in z and u) and of the outer Hamiltonian vanish. What remains is P^low + P^bd, and it is <= rho_{m+1}^{1000}.
32. **Independence for EVERY k. OK.** This was the question in the order. For fixed k and every m with supp k in S_m the condition (12.5) with j = 0 gives |k.omega^(m)| >= rho_m^3/W_k. The later changes are <= 2|k| rho_{m+1}^{0.9} = 2|k| rho_m^{9e6}. For m large (depending on k) the difference is positive. No uniform bound is needed or claimed.
33. **(12.12) for shell modes. OK.** The part g_n is a function of the old angles only. It can be much larger than rho_n^{1/2}: in my examples up to 157 times (5.2). It is what the old torus does at the place of the new mode. The rest is linear in the new amplitudes up to a factor 1+O(rho_{q-1}^{0.15}): the derivative of f_a - z_a is <= rho_{q-1}^{0.3} by Cauchy's estimate in discs of radius rho_{q-1}^{1/2}, which are much larger than the new amplitudes. So the coefficient at e^{-i theta_n} is not disturbed.
34. **Injectivity. OK.** Uniqueness in l^2, Kronecker, continuity give U(phi) = U(phi + theta' - theta) for all phi; the non-zero Fourier coefficients give theta = theta'. This argument is better than the one of Theorem E, since |<psi_n,u(t)>| need not be bounded below.
35. **Bohr almost periodicity in l^2 and the closure of the orbit. OK.** U is continuous on a compact group, and the orbit is dense.
36. **Real solutions. OK.** All maps are real for real arguments; Op is analytic, since rho tau + y > 0.

### Place 9: Lemma 35, all eigenfunctions of H exactly once

37. **(a). OK**, with one wording to change: "distance <= ell_m from the surface" is <= ell_{m-1} on the inner side; otherwise one would need ell_m << R_{m-1}, which is true but not needed.
38. **(b), existence and uniqueness of j(n). OK.** Chebyshev for (H-E_n)psi_n; eigenfunctions with far centres have a tiny overlap; among the others at most one eigenvalue is within delta^{1/2} of E_n. Here the power R_m^{-tau} of (P4) is compared with exp(-ell_{m-1}), for all m at once if L >= L_1(V). There is no union over m to pay for: gam_V > 0 is one number for all pairs.
39. **Bijection. OK.** Injective: two orthonormal vectors cannot both be within 1/4 of the same line. Surjective: if phi_j is missing, then 1 = sum_n <phi_j,psi_n>^2 <= sum_n ||psi_n - phi_{j(n)}||^2 < 1. This uses that (psi_n) is complete, which is clear from the construction.
40. **Inputs.** (P2)-(P4) are cited as "your first message". They are: Lemma `lem:centre`, Lemma `lem:count` and Proposition `prop:good` of `papers/p218-eigenvalues-anderson-model-nonresonance.tex` ((P1), (P2), and (P3) with r = 1). They need the hypothesis (L), localization on Z^d. For the V of Theorem F (independent, not identical laws) (L) follows from Lemma 2 of Section 1 for cubes and Fatou's lemma.

### Place 10: hidden use of i.i.d., hypotheses of (P5)

41. **OK.** Only independence, the bound V_* and the bound D_0 of the densities are used. Not used: identical laws, stationarity, a density that is positive somewhere.
42. **(P5) inside its hypotheses. OK.** It is Theorem "finite volume" (iii) (s < 1/(m^2+m+1)) or Theorem "linear forms" (iv) (s < 1/4) of the companion paper, for m <= 2602 and integer vectors c. Both are for finite L_0-regular sets. The ring B_m = {R_{m-1} < |x|_inf <= R_m} is l-regular for every l <= R_m - R_{m-1} (put the i-th side of the cube into one of the two intervals), also for d = 1. B_1 and Bh_2 are cubes, Bh_m is a ring. The number L_0(m,d,s) is absorbed in L >= L_0.
43. **One missing word.** (P5) speaks of *different* eigenvalues. See the first required change.

### Place 11: attempts to break the statement

See Sections 4 and 5.

44. **Count. OK.** |S_m| + |out_m| = |Lam_m| for every m, since |Y_m| = |out_{m-1}| + |in_m|. So "full dimension" is literally true: no mode is lost or counted twice.

## 4. Attempts to break it

| Attempt | What happens |
|---|---|
| Two sites in resonance on a shell, one in each ring (V_x - V_y much smaller than eps) | The two modes are eigenvectors of the block and live on both sites. V alone gives no twist for k = e_1 - e_2 (psi_1^2 = psi_2^2), the amplitude gives T_{n_0n_0}, about 1/2. I computed complete tori for one and for two such pairs, with all modes excited (5.2, 5.4). They exist, with the predicted twist |
| Two eigenvalues that are extremely close | In one ring and in two neighbouring rings the gaps are >= R_m^{-C} by (G2'), (G3'), and the nonlinear terms are <= exp(-R_m^beta). This is why L must be so large. For modes in distant rings nothing is assumed: the difference is one of the forms in (12.5) (k = e_n, j = -e_{n'}), and the bad set of V is small |
| beta near 1 or near 0 | Nothing breaks, only L_0 grows: about 10^395 to 10^428 for beta = 0.9, 10^105 to 10^120 for beta = 0.1 (d = 1) |
| V = 0 or V periodic | The dichotomy still holds (5.3), but (G1) and (G2') fail. This is necessary: for V = 0, d >= 3 small solutions disperse (Stefanov and Kevrekidis 2005, Theorem 3) |
| lam -> 0 | The second twist is \|lam\| rho, so L_0 grows. For lam = 0 the statement is trivial (the E_n are independent almost surely). No contradiction |
| p >= 2 | The averaged term is not quadratic in the actions; the bracket in (12.8) can vanish. The proof stops at Prop. 33 |
| V with two values (Bernoulli) | (P5) needs a density. The proof stops at (G2') |
| Every V, or one given V | Not possible: (G1), (G2'), (G3') and case 1 of Prop. 33 use the randomness |
| Actions that decay only like a power | rho_m must beat all powers R_m^C and the constant 𝓛_m. The proof stops at the first estimate of 12.1 |
| All tau in [1,2]^S | No: the exceptional set of tau is needed for case 2 |
| Terms of low degree that are forgotten | The five classes are complete (item 11), and every term of degree <= 2 is <= rho^{360} (items 13 to 15) |
| Wrong twist for a pair (old mode, shell mode) | Tested on complete tori (5.2, 5.4) and with difference quotients (5.3) |

The proof does not prove too much.

## 5. Computations (one core, scripts and outputs in `audit7b/`)

1. `paramsF.py`. All fixed exponents with exact fractions (item 3), and all conditions "for L >= L_0" in double logarithms, m = 0 to 60. With the exponents of Theorem "linear forms" (iv) one gets kap_2 about 1.6e4 (d = 1), and L_0 = 10^79 to 10^85 for d = 1, beta = 1/2 (two choices for the other constants), 10^53 to 10^57 for beta = 1/4. The largest action is then 10^(-10^46) to 10^(-10^49), respectively 10^(-10^20). The last conditions to become true are rho_{m+2}^{-C} <= exp(ell_m/10) and, for small beta, R_{m+2}^C <= rho_m^{-1/1000}.
2. `torusF.py`. A chain with 6 sites and rings {1,2,3}, {4,5,6}: complete tori with 6 frequencies by a renormalized fixed point iteration in Fourier space. Case A: V_3 - V_4 = 0.004, eps = 0.02 (the shell modes are mixed 45 to 55). Case B: no resonance, eps = 0.05. max|d omega/dI - lam(2T - diag T)| = 4e-4, 1e-4, 5e-5 for decreasing amplitudes in case A; 4e-4 in case B, where it comes from psi_n - phi_n. New amplitudes of size 1e-6 next to old ones of size 1e-2: the coefficient at e^{-i theta_n} is I_n^{1/2} up to 3e-5, while the forced part g_n is up to 157 I_n^{1/2}, and h_n <= 3e-3. Direct integration up to t = 3000 agrees up to 3e-10.
3. `twistF.py`. Three rings, all modes with the shell modes of both shells opened, d = 1 (129 and 189 modes) and d = 2 (290 modes). Difference quotients of k.omega + j.Omega against (12.8) and (12.7): errors <= 5e-4 kap (tau) and <= 8e-5 kap (V). Lemma 28(b), (c): c(a) is injective in all cases, |sum eta_c(a)^2 T_{la} - T_{ln}| <= 1e-4. Dichotomy: item 26.
4. `torus3.py`. Three rings, 9 sites, 9 frequencies, TWO nearly resonant pairs at the two shells (0.004 and -0.003 against eps = 0.02), 4437 Fourier modes. psi_n <-> eigenfunctions of H is a bijection, ||psi_n - phi_n|| <= 1e-3. d omega/dI = lam(2T - diag T) up to 5e-4, also for the amplitudes 3e-2, 2e-4, 2e-6 in the three rings. The coefficient at e^{-i theta_n} is I_n^{1/2} up to 5e-7 for all 9 modes. Direct integration up to t = 2000 agrees up to 1e-11.
5. `kamF.py`. (1) Prop. 29 in exact algebra for e = 1e-2 to 1e-5 (item 1). (2) The quartic form after the rotation, with and without the monomials of the set A (item 18): the contribution of A is 4e-5, 5e-9, 1e-13 for ell = 4, 8, 12 (eps = 0.1). (3) (12.6) for 20000 random monomials.
6. `torus3rand.py`. The same 9-site chain with random V, uniform on [-1,1], eps = 0.05, all 9 modes excited, 60 potentials for each choice of the amplitudes. psi_n <-> eigenfunctions of H is a bijection in all cases. Amplitudes 1e-2, 1e-4, 1e-6 in the three rings: the torus was found in 60 of 60 cases; the coefficient at e^{-i theta_n} is I_n^{1/2} up to 3e-5; twist error (first 12 cases) median 6e-4, maximum 5e-3; direct integration up to t = 300: the error of each mode relative to its own amplitude is below 1e-3 in all cases, median 7e-11. Amplitudes 3e-2, 3e-3, 3e-4: the iteration found the torus in 48 cases and did not converge in 12 (these amplitudes are far above the sizes of the theorem); in the 48 cases the coefficient is right up to 2e-3, twist error median 1e-3, maximum 3e-3, median error of the direct integration 8e-9.

These tests cannot reach the scales of the proof. They test identities, coefficients, signs and exponents.

## 6. Literature

**Froehlich, Spencer, Wayne 1986: the one open risk for the word "first".** Two texts: J. Stat. Phys. 42, 247-274, and a lecture note, Lecture Notes in Phys. 262, 256-268 (Bourgain quotes this one). I could read p. 247-248 and p. 256-257 only. The sources disagree on the question whether a linear coupling is covered. The full list is in `AUDIT5.md`, 6.1. For tori of full dimension the question is more important than for the Theorems A to E, because their tori have full dimension.
- *For it.* Equation (1.1) of the paper contains random harmonic couplings f_{ij}(q_i - q_j). Yuan (arXiv:1212.4559, Section 1; read again today) takes the eigenfunctions of -Delta_f + v and their actions, says that the theorem gives tori with actions about exp(-|j|^{d+alpha}) for them, and that it "can also be applied to the discrete nonlinear Schroedinger equation with a random potential", written with -Delta + v: "See Section 4.2 in [9] for details." If Section 4.2 contains a complete proof for this equation, then Theorem F is not the first torus of full dimension with hopping. New would then be the slower decay of the actions and the proof.
- *Against it.* (1) Wayne himself, Commun. Math. Phys. 127 (1990), p. 480 (read today): "In [FSW, BV, and P1], for instance, infinite dimensional invariant tori were constructed for some approximate models of anharmonic, disordered, crystals. More recently, in [AF and AFS] [...] the existence of periodic orbits in other, more realistic, models of these phenomena." The models of AF and AFS are the ones with hopping. (2) Bourgain and Wang (2008), end of Section 1: a KAM method "as outlined in, e.g., [FSW] is not feasible", since no Diophantine property of the eigenvalues is known; "In order to construct almost-periodic solutions, we will need more information on the spectrum of the linear operator H". (3) Bourgain (2006) states the theorem for eps = 0 and then asks for eps != 0. (4) The theorem, as Yuan states it, needs frequencies that are "weakly correlated, e.g., to be i.i.d. random variables"; for the eigenvalues of -Delta + v this was not known, and here (P5) takes this role. (5) Johansson, Kopidakis and Aubry: "only in a special family of modified random DNLS-type systems not including eq. (1)". (6) Aubry (arXiv:2212.05771, Section 3.1): "They also conjecture that their theorem remains still valid in general for lattice Hamiltonian where the linear spectrum exhibits complete Anderson localization and when raising the fast decay conditions".

The second list is much stronger, and I believe that hopping is not covered. But a person must read Section 4.2 and the lecture note before the word "first" is used. If Aubry reports them correctly, Theorem F is a case of what these authors expected.

**Poeschel, Commun. Math. Phys. 127 (1990)** (Section 3 read for `AUDIT5D.md`): oscillators with free frequencies omega_j and a coupling of neighbours of size O(|I|^lambda), lambda > 1; full dimension, actions down to exp(-(log|j|)^{1+delta}). The decay is slower than in Theorem F. A hopping term has lambda = 1 and is excluded, and with hopping the eigenvalues are not free parameters.

**Bourgain, J. Funct. Anal. 229 (2005)** (Theorem 4.1 of the survey): NLS on the circle with a random Fourier multiplier, I_n about exp(-|n|^alpha), 0 < alpha <= 1. One free parameter for each frequency, no hopping.

**Cong, Liu, Zhang, Zhao, J. Stat. Phys. 193 (2026) 132**, p. 1-2: H = sum v_jI_j + sum I_j^2 + P(I,theta), P of short range; any fixed v; full dimension for most initial actions, decay exp(-ln^sigma|j|), sigma > 1. They use the twist of the amplitudes only. No linear hopping of fixed size. No overlap on these pages; a person with access should read the rest.

**Johansson, Kopidakis, Aubry, EPL 91 (2010) 50001** (arXiv:1007.1912): "We provide empirical arguments for the existence of square summable infinite-dimensional invariant tori in the random discrete nonlinear Schroedinger equation, appearing with a finite probability for a given initial condition with sufficiently small norm." This is the closest statement about our equation. Theorem F proves the existence for small hopping. It does not prove the "finite probability for a given initial condition". It must be quoted.

**Tong, Li, arXiv:2610.22072v4** (20 December 2026; abstract): for the quintic NLS on the circle and almost every multiplier a full torus with actions decaying like a power M > 4 persists; for one multiplier it does not. So do not write that polynomial decay is open without naming the class of equations.

**Others without linear hopping** (see `AUDIT5D.md` and `AUDIT5E.md`): Vittot and Bellissard; Cong, Liu, Shi, Yuan 2018; Dolgopyat, Fayad, Paradela, arXiv:2605.15928; Bottini, Corsi, arXiv:2612.20670; Corsi, Procesi, arXiv:2607.17254; Bernier, Procesi, arXiv:2610.26044; Cong et al., arXiv:2607.10259.

**Random equation with hopping:** so far only finitely many frequencies (Bourgain and Wang 2008; Geng, Sun, Wang; Wang 2026). arXiv queries at 18:03 UTC today (full-dimensional tori, almost periodic solutions, infinite-dimensional tori; newest first) gave no earlier or parallel result with fixed hopping.

New here, as far as I can see and with the reservation about Froehlich, Spencer and Wayne: full dimension for an equation with linear hopping, that is, with the eigenvalues of one random operator as frequencies; the normal form of high order around the torus of each stage; the two radii.

## 7. Changes

**Required before publication (the proof does not change)**

1. **Simple spectrum.** (P5) speaks of *different* eigenvalues. Before (G2') and (G3') are derived from it, say that almost surely all eigenvalues of H_{B_m} and H_{Bh_m} are simple (companion paper, Lemma `lem:minami`; or: the discriminant is a non-zero polynomial in V).
2. **Facts from outside.** The text refers to "your first message". Replace this by exact statements with numbers: (P5) = Theorem "finite volume" (iii), or "linear forms" (iv), with m <= 2602, for finite L_0-regular sets; one sentence that B_m and Bh_m are regular for all sides <= R_m/2, also for d = 1; (P2)-(P4) = item 40, with the hypothesis (L) and the reason why it holds here.
3. **Quantifiers.** Say that the null set of V depends on eps, beta and lam, that L >= L_1(V) is used for (i), and that S and psi_n depend on V and L.
4. **Range.** Say next to the theorem what it does not give: p = 1 only; small hopping; not the general models (1.2); existence only; extremely small actions; no statement about typical data.
5. **"First".** Only "to our knowledge", and only after a person has read Section 4.2 and the lecture note of Froehlich, Spencer and Wayne 1986 (Section 6).

**Recommended**

1. Give the sizes of 5.1, so that nobody looks for a physical meaning of the constants.
2. Say next to (v) that <psi_n,u(t)> of a shell mode contains a forced part that can be much larger than rho_n^{1/2}. "Every mode is excited" means: it has its own action rho_n and its own frequency omega_n.
3. Lemma 35(a): the centres of the modes in out_{m-1} are at distance <= ell_{m-1} from the surface (not ell_m).
4. Names: kap = max|k_n| and the constants kap_i; A, A_q and the set A; h_m, h(n), h(x), h_n.
5. Add the scaling remark of Section 2: it is the form of (1.1) with small delta.
6. Replace |eps| <= eps_0 by the hypothesis E sum_n |psi_n(x)||psi_n(y)| <= C e^{-mu|x-y|}, uniformly for the sets B_m, Bh_m, after a check. Then d = 1 with every eps != 0 may be an example.
7. Remark 3 (higher order terms c|u|^4u + ...) looks right: such terms add only monomials of degree >= 6 and do not change C_{nn'}. But it is not proved. Either write it out or call it an expectation.
8. Quote Johansson, Kopidakis and Aubry 2010, and the conjecture of Froehlich, Spencer and Wayne as reported by Aubry.
9. Prop. 29: say that only the parts of F of degree 0 and 1 bring P^high down to degree <= 2 (item 1). Prop. 30: add the sentence of item 8. Section 12.1: add the count of item 44.

## 8. Public sentence that I accept

> For the cubic random Schroedinger equation on Z^d with small fixed hopping, almost every potential admits arbitrarily small almost-periodic solutions on a full set of frequencies: every eigenfunction of the linear operator is excited and has its own frequency. The actions decay like a stretched exponential. For this equation and small hopping this answers the last item of problem (b) in Bourgain's survey of 2006 (Illinois J. Math. 50, p. 184). The more general finite range models that he names there stay open.

It must be accompanied by: "The proof, and the theorem on the eigenvalues of the linear operator that it uses, were written and checked by AI agents; no person has checked them. The hopping and the solutions must be extremely small, and nothing is said about typical initial data."

I do not accept:
- "solves Bourgain's problem (b)" or "answers Bourgain's question of 2006" without "cubic", "small hopping" and "almost every potential";
- "for every hopping", "for general short range interactions", "for every power of the nonlinearity";
- "the first ..." (see the fifth required change);
- "proves the conjecture of Froehlich, Spencer and Wayne";
- "nonlinear Anderson localization", "no spreading", "stability";
- "most initial data", "typical initial data", "positive measure" without saying: in the parameters tau in [1,2]^S;
- "the case of polynomial decay is open" without naming the equation.

## 9. Limits of this audit

- One AI auditor, who has also audited the earlier sections of the same text. So a common blind spot is possible. A blind reconstruction of Prop. 30(e), Lemma 31 and Prop. 33 by somebody who has not seen the text is worthwhile. If there is an error, I would look for it there.
- The result depends on (P5), a theorem of another text of this project that no person has checked. (P5) was checked here for its use only. I audited the proof of Theorem "linear forms" today (`AUDIT-R0.md`, part 2), not the one of Theorem "finite volume" (iii). One of the two is enough.
- Lemmas 2, 5', 20, 23 and Prop. 24 come from earlier sections. I audited them there and read them again for the new scales.
- Constants were followed as powers.
- Literature: of Froehlich, Spencer, Wayne 1986 and of Cong, Liu, Zhang, Zhao 2026 I could read two pages each, of Poeschel 1990 one section, of Bourgain 2005 the abstract.

## 10. Final note

The coordinator has read and accepted the first verdict. After it only item 6 of Section 5 (the last computation) was added. The verdict, the required changes and the accepted sentence are the same: **VALID WITH MINOR FIXES**. No further work on Theorem F is planned.

First verdict: 18:24 UTC. Closed: 18:27 UTC, 22 December 2026.
