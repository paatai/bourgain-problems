# P218, second note (a Wegner estimate for m-tuples of eigenvalues; Diophantine bounds in the localized regime): hostile audit, round 2

Referee report, 22 December 2026 (UTC). Protocol: `source/hunt-2026-12-20/AUDIT_PROTOCOL.md`. The audited text and this report were both written by AI agents of the project. No person has checked either of them.

Audited file: `CONSTRUCTOR2.md`, sha256 `85f58658fcedc0dde2516f1c28e20557671bbd8f7421aeca6d3c34b5eb1ae31e`. I worked on the copy `audit2/CONSTRUCTOR2_frozen.md`; when this report was finished the two files were equal. Line numbers refer to this file. The correction C1 of `NOTE.md` (Liu-Wang) is contained in M3.

**Not part of this audit:** `CONSTRUCTOR3.md` (another auditor), `CONSTRUCTOR4.md` (written at 13:24 UTC; I read only its statements) and `paper-draft/`.

**History.** The first verdict was sent at 13:02 UTC. At 13:08 UTC the coordinator accepted remark R0 for the paper, ordered a separate check of it (`AUDIT-R0.md`), and asked how the constants depend on m. The answer is in remark R5, which also improves the exponents.

**Verdict: VALID WITH MINOR FIXES.** Theorems A and B, Lemmas 1, 2, 3, 4 and 6 and Proposition 5 are correct as stated. I derived every step twice and found no error and no gap. The fixes concern the size of the exponents, credit, and wording. They change what may be said in public.

The three most serious issues:

1. **Size of the exponents.** "Our exponents s are very small" (line 218) is not enough. The proof gives s = 10^(-401) and tau_* = 10^402 for d = 1, m = 2, and s = 10^(-358208) for d = 3, m = 4 (table in Section 4). With such numbers Theorem A (iii) is weaker than an elementary inequality for polynomials as long as the box has fewer than 10^200 sites (d = 1, m = 2, uniform law; remark R4). The numbers must be printed, or the proof must be changed. Remark R0 removes the problem with one lemma of about 15 lines: every s < 1/(m^2+m+1) and every tau_* > dm^3+dm^2+(4d+3)m. Remark R5 is better still for linear forms: every s < 1/4 for every m, and every tau_* > d(2m+5). Both are my own additions, not part of the claim.
2. **Credit.** The case of pairs is known. Bourgain and Wang say so in the same remark that the note quotes, and Nakano (2006) has an almost sure version with localization centres. The theorem of De Roeck et al. holds in every dimension by its own proof. Liu-Wang is missing. In the author's favour: Lemma 4 answers a question of Aizenman and Warzel, and the note does not say it.
3. **Wording.** "(ii) is the bound (66)" (line 43) is too strong: only small s, another assignment of eigenvalues to sites, and (66) is only one part of the open problem. The word "centre" is not used in its usual sense.

**Suggested status:** the question of the sheet, almost-periodic solutions of the non-linear equation, stays open. For its second half (Diophantine properties) Theorem B justifies the half disk ("audited partial progress") after the fixes M1-M8, and better than the first note does. Details in Section 7.

**What this report changes in `AUDIT.md`:** Section 2.1, rows Aizenman-Warzel and Fishman et al. 2009 (see the rows below); Section 2.2, the table and the bullet "Where the quantitative version is stuck" (replaced by Section 2.2 below); in M1 the words "'quantify' stays open" and "their question is not settled", which are true for the first note alone; the public sentence, if both notes are published together. The rest of `AUDIT.md` stays valid.

## 1. Claim as stated

H = eps Delta + V on l^2(Z^d), d >= 1, eps != 0. The V_x are independent, with densities bounded by rho and supports in [-W,W]; the laws may differ. |Lam| is the number of sites of Lam.

- **Theorem A** (finite volume, no localization). For every m there are L_0, beta >= 1, s in (0,1), depending only on m and d, and C such that for all finite sets Lam that are unions of cubes of side L_0: (i) outside an event G_u with P(G_u) <= C|Lam|^beta u, the probability that some m-tuple of distinct eigenvalues of H_Lam lies in B is at most C|Lam|^beta u^{-beta}|B|, with the same G_u for all Borel sets B in R^m; (ii) without exceptional event the bound is C|Lam|^beta|B|^s; (iii) P(|c.E-c_0| <= eta for some m-tuple) <= C|Lam|^beta eta^s if |c| >= 1; (iv) P(|k.E| < gamma|k|^{-tau} for some k != 0 in Z^m and some m-tuple) <= C(tau)|Lam|^beta gamma^s for tau > m-1.
- **Theorem B** (infinite volume, under the localization hypothesis (L): pure point simple spectrum and E sum_n |psi_n(x)||psi_n(y)| <= C_L e^{-mu|x-y|}). (i) Bound C h^{-beta}|B|^s for m-tuples of distinct eigenvalues in B with |psi_j(x_j)|^2 >= h at given sites x_j. (ii) E sup |c.E-c_0|^{-s'} <= C h^{-beta} for s' < s over these tuples, and a weighted sum over all tuples. (iii) Almost surely, for every m and tau > m-1 there is gamma > 0 with |k.E| >= gamma|k|^{-tau}(1+max|x_j|)^{-tau_*} for all k != 0 and all m-tuples of distinct eigenvalues, x_j any "centre" of psi_j. (iv) The same for k_1E_1+...+k_bE_b+s_1E_n+s_2E_n', s_i in {-1,0,1}, tau > b-1.
- **Lemma 1:** E int G d|D_y| <= m^m rho^m int G, D_y = the determinant of the spectral measures at m sites. **Lemma 2:** P(some eigenfunction has |psi(y)|^2 >= h and |psi(x)|^2 <= theta) <= C h^{-1}(theta/h)^a for neighbours x, y. **Lemma 3:** the probability that some combination of m squares of solutions is <= del on a cube of side L_0 is at most C del^{P_0}. **Lemma 4:** with high probability m squares have a minor >= c(hu kap)^{beta_0} near the given sites.

## 2. Does it answer the sheet's question?

**First half (almost-periodic solutions): no.** Nothing is claimed. **Second half (Diophantine properties): yes in the localized regime, for finitely many eigenvalues at a time.** This is what the first note could not give: lower bounds for all tuples at once, with a controlled dependence on the positions.

### 2.1 Side by side

| Source | Text | What the claim gives |
|---|---|---|
| Sheet P218, question | "Almost-periodic solutions for the nonlinear random Schrodinger equation; Diophantine properties of Anderson eigenvalues" | first half: nothing; second half: Theorem B (iii), (iv), and Theorem A in finite volume for every eps != 0 |
| Bourgain-Wang, remark at the end of Section 1 (Q1) | "no Diophantine property of the eigenvalues seems to be known at present. So a possible extension of the standard KAM method, as outlined in e.g., [FSW] is not feasible. It is known following [Mi] however, that the eigenvalue statistics is Poisson and that in a box of size N, the eigenvalue spacing is N^{-p} (p >= d)." | first sentence: (iii) is a quantitative property of this kind for eps << 1, the case of the remark. Second sentence: not changed, no KAM step is carried out. Third sentence: the case m = 2, k = (1,-1) was known to them. The note leaves this sentence out |
| Bourgain-Wang, same place (Q2) | "In order to construct almost-periodic solutions, we will need more informations on the spectrum of the linear operator H = eps Delta + V." | information of this kind; no solutions |
| Bourgain-Wang, (1.17), "a tentative formulation" of a "spectral separation property" | \|lambda_i-lambda_i'\| >> K(i,i') for l <= \|i-i'\| <= L, lambda_i = n.omega+mu_j, K = overlap of eigenfunctions near the origin | at the frequencies omega = (E_1,...,E_b) of the linear problem it follows for large l, apart from the trivial cases mu_j = omega_k: (iv) is a polynomial bound and K is exponentially small. Not for frequencies that move with the amplitude. The note does not mention (1.17) |
| Aizenman-Warzel 2009, after Theorem 3.1 | "Regrettably, the results presented here do not address the corresponding question for eigenvalues with overlapping eigenfunctions. One may wonder whether even in that case the eigenfunctions' profiles should typically be distinguishable, in the sense of (3.1)" [their Definition 3.1, "alpha-distinct profiles"] | **yes**: by Lemma 4 with h = 1/\|Lam\|, kap = u and Minami's estimate, outside an event of probability C\|Lam\|^beta u every m-tuple of eigenfunctions of H_Lam has a minor >= c(u/\|Lam\|)^beta, so the profiles are alpha-distinct with a power alpha. The note does not say this |
| Aizenman-Warzel 2009, Section 2 | "It will be of interest to clarify how far can such a bound be extended." (max(\|I_j\|^{1/2},\|I_j\|) in the place of \|I_j\|, shown for 2 x 2 matrices) | Theorem A (ii) is a bound of this type for every m, with a much smaller exponent |
| Fishman-Krivolapov-Soffer 2009, after Conjecture 3 | "It is not known how to prove that for the Anderson model the profiles of the wave functions are distinct and how to quantify this." (misprint corrected) | Lemma 4 does both. Their conjecture (bounded joint density) stays open |
| the same authors 2012, open problem (iv) | "Can one prove the bound of the terms of the perturbation theory [...]? [...] In particular, one would like to prove that" < 1/\|f_l\|^s > < infinity for 0 < s < 1 (66) | finite for all small s > 0, depending on l and d. Not for all s < 1. The terms of the perturbation theory are not treated |

### 2.2 How far is it from what a KAM construction needs? (replaces the table in `AUDIT.md`, Section 2.2)

omega = (E_1,...,E_b), mu_i the other eigenvalues, x_i their centres.

| Needed | Given by Theorem B and its proof | Missing |
|---|---|---|
| \|k.omega\| >= gamma\|k\|^{-tau}, size and law of gamma | yes, for all choices of the E_j at once; the proof also gives P(gamma < g) <= C g^s (remark R1) | nothing for the linear operator, if the exponents are improved (R0, R5) |
| first and second Melnikov conditions for all i, j | (iv), with a power of max\|x\|; the case k.omega+2mu_i is not in (iv) but has the same proof | for each k infinitely many divisors are small, because the mu_i are dense in intervals. A KAM step must absorb the power of \|x_i\| by exponential decay |
| twist: det(2G-diag G) != 0, G_ij = sum_x psi_i^2 psi_j^2 | det G >= the square of the minor in Lemma 4 | the determinant with diag G |
| the frequencies move at every step | Lemma 4 bounds the Jacobian of (V_{y_k}) -> (E_j) below by a power, outside an event of probability C u: this is the non-degeneracy in external parameters for the linear operator | the same after the non-linear corrections; or a proof with amplitudes as the only parameters |
| almost-periodic solutions: infinitely many frequencies, one condition for all finitely supported k | one condition for each m, no control of the constants in m. With R5: one condition for all k, with an explicit dependence on m | the factor exp(-C m^{d+1} log(m+1)) in R5 is too small for dense sets of sites; R6 says what would remove it |

### 2.3 Which part has content?

- **m = 1:** Wegner's estimate (with exponent 1). **m = 2, k = +-(1,-1), c_0 = 0:** Minami's estimate; almost sure version: Nakano 2006. Here the exponent of the note is worse than the known one by hundreds of orders of magnitude.
- **sum c_j != 0:** easy for densities of bounded variation (lines 45-47, correct). Then even tau > m-1 with s = 1.
- **|Lam| fixed:** easy, with the exponent |Lam|^{-m} (remark R4).
- **New:** an exponent that does not depend on Lam, for sum c_j = 0 and m >= 3, or m = 2 and c_0 != 0; arbitrary thin sets B; and the almost sure bound for all tuples at once with a *polynomial* loss in the centres. The elementary method would lose exp(L^{dm} log L) instead of L^{tau_*}. These are the combinations that occur in the gauge invariant non-linear equation.

## 3. Step-by-step check

Marks: OK, GAP, ERROR. "Note" = a cosmetic point or a missing line. **No step is marked GAP or ERROR.**

### Lemma 1 (joint spectral averaging)

1. **Null sets. OK.** The discriminant of the characteristic polynomial is a polynomial in V that is not zero (V = sV_0, s -> infinity). For almost every choice of the other V_x the bad set of t = (V_{y_1},...,V_{y_m}) is null.
2. **|D_y| = sum_I |J_I(t)| times the unit mass at F_I(t). OK.** On T the eigenvalues are simple, so the points F_I(t) are different for different I; tuples with equal entries have two equal rows.
3. **Area formula and Sard. OK.** F_I is real-analytic on the open set T. Critical points contribute 0 on the left and a null set on the right.
4. **The Bezout count. OK.** p_j(t) = det(H_t-E_j) has degree <= 1 in each t_k, so total degree <= m. At a counted point the Jacobian of (p_1,...,p_m) is g_1...g_mJ_I(t) != 0. Such zeros are isolated and simple in C^m, and Bezout's theorem gives at most m^m of them. (Bernstein's theorem gives m!, the constant of Aizenman-Warzel. m^m is enough.) Every t counts for at most one I, because the E_j are different.
5. **Total variation. OK.** The mass is at most m!, so all measures are finite and signed; |D| is used only through |D|(O) = sup of int f dD, f in C_c(O), |f| <= 1.
6. **Lam = Z^d. OK.** H_N -> H strongly, all norms <= W_1, so the spectral measures at y converge weakly, and so do their products (all supports lie in [-W_1,W_1]). |D|(O) <= liminf |D^N|(O) for open O; Fatou; nu = E|D| is a finite measure, hence outer regular, and (1.2) follows for Borel sets and then for functions G. V -> D_y is continuous for the product topology by the same argument, which gives measurability.
7. **The case m = 1 with fixed other V_x. OK.** Steps 1-6 use only the randomness of V_{y_1},...,V_{y_m}. *Note:* Lemma 1 is stated for finite Lam and for Z^d, but Lemma 2 uses it for every non-empty Lam. The proof is the same (exhaust Lam by finite sets).

### Lemma 2

8. **Rank-one formula at E+i0. OK.** (A-E)psi = (K_0-V_y)psi(y)delta_y; the term i eta(A-E-i eta)^{-1}psi tends to 0 because E is not an eigenvalue of A. K_0-V_y >= 2W_1. If psi(y) != 0 then E is almost surely not in N_1, because mu_y(N_1) = 0 by Lemma 1. Numerically exact to 6e-13. The formula does not need that x and y are neighbours (used in R0).
9. **Independence of V_y. OK.** A contains K_0 at y, so g, N_1 and S are functions of V off y, and E mu_y(S) <= rho E|S| is the case m = 1 of Lemma 1.
10. **Schur complement. OK.** Two neighbours of x have the same parity, so they are not adjacent. All neighbours of x in Lam lie in U, so f_x = 0. If x has only some of its neighbours in Lam, p is smaller, nothing else changes. p = 0: det M' = eps. d = 1: p <= 1, the exponent 4^{-(d-1)} is 1. (2.1) and the top coefficient eps were checked on 1200 random sets with d <= 3 and p = 0,...,5 (errors 7e-16 and 1e-13).
11. **What depends on what. OK.** M' contains neither V_x nor V_y. Gam depends only on V off U. So for fixed E and fixed V off {w_1,...,w_p} the coefficients of det M' are fixed and (2.2) applies; whether E is in Ex_lam is also decided by V off U.
12. **Weak type bound. OK.** For |w| >= lam the segment [-lam,lam] is seen under an angle <= pi/2 (Thales), so h(w) >= 1/2. h(F(z)) is bounded and harmonic, hence the Poisson integral of its boundary values. In my examples lam|{|F| > lam}|/nu(R) is at most 3.73; the bound is 4. Polarization works because f_v and B' are real.
13. **(2.2) and the exponents. OK.** 2(p+2) <= 4d+2; half of 4^{-(d-1)} is 2 . 4^{-d}; theta_1 is of the order (theta/h)^{1/2}, which halves both numbers: a = min(4^{-d}, 1/(8d+4)). Small theta_1 may be assumed. **theta = 0:** let theta -> 0; the probability is 0. *Note:* the exponent 2^{-(p-1)} in (2.2) can be replaced by every number < 1 (R0, step 1).

### Lemma 3

14. **What the net parametrizes. OK.** For each j: E_j, sig_j, the values on layer 0 and on layer 1, and the values at the points of Q+ beside Q. So q = m(2+L_0^{d-1}+L_0^{d-1}+2(d-1)L_0^{d-1}) = m(2+2dL_0^{d-1}). The recursion (3.5) reaches every other point of Q once. Counted by program for d <= 4. V is not a parameter.
15. **The initial layers depend on V. OK.** In a true solution they do. This is the reason for the net: for a fixed net point th the functions Psi_j(.;th,v) are defined by the recursion with *fixed* initial data. They need not solve an equation with small error; only the Lipschitz bound in th is used for (3.6). K_1 is huge, but it does not depend on del.
16. **Independent trials. OK.** Psi_j(x) depends on v_y with y_1 < x_1 only. So Bad_i depends on the earlier slabs and on the sites z_i+kb_1+(0,w), 0 <= k < l, |w|_1 <= l-1-k <= r_0-1, which lie in Q_i. Given the earlier slabs, the S^{d-1} events of one slab are independent. Both facts were checked in exact arithmetic for nine cases (d <= 3).
17. **(3.8). OK.** Derived again by superposition; exact in the same nine cases with a general potential in the cone.
18. **Monic polynomials. OK.** A_1 = 1, B_1 = 0, B_2 = 1. A_l^2 and A_lB_l have the degrees 2l-2 and 2l-3, so 0,...,2r_0-2 occur once each, and 2r_0-2 >= m-1. The coefficients are bounded because |e_j| <= W_1/|eps|.
19. **(3.9), (3.10), (3.7). OK.** al = (del kap_3)^{1/2} balances the two terms and gives (del/kap_3)^{1/4}; (3.1) gives del/kap_3 <= C del^{1/2}. The choice of (l,iota) uses only fixed quantities. For adversarial data (m = 2, d = 1) one layer is not enough, |Phi(z+b_1)| = 0 identically, so two layers are needed; the quotient P/(del/kap_3)^{1/4} stayed below 0.12.
20. **Order of the choices. OK.** m -> r_0 -> r -> S(m,d,P_0) -> L_0 = rS -> K_1, C_2, c -> del. No circle: S^d/8 grows faster than q = O(S^{d-1}).
21. **d = 1, m = 1. OK.** d = 1: q = 4m, slabs are intervals. m = 1: Bad is empty for del < kap_1.

### Lemma 4 and Proposition 5

22. **The path argument. OK.** Every x in Q_{x_j} is reached in at most n_0 = d(L_0-1) steps inside the cube. G_1 is a union over j, over neighbouring pairs in Q_{x_j} and over i. The h_i decrease, h_{i+1} = h_i(h_iu)^{1/a}, and h_* = h^Au^{A-1} with A = (1+1/a)^{n_0}. This is where the exponents explode.
23. **psi_j extended by 0. OK.** Q is contained in Lam, so (3.2) holds at all x in Q with the extended functions.
24. **All sig at once. OK.** Bad is defined by the *existence* of E, sig, psi, so one event covers all sig. After renumbering, j_0 is the first index.
25. **Cauchy-Binet. OK.** |sig P| >= del_0 max|sig_j| gives det(PP^T) >= (del_0^2/m)^m. Repeated x_j are allowed; the columns of a non-zero minor belong to different sites.
26. **Proposition 5. OK.** G depends on x_1,...,x_m, h, kap, u, not on B.

### Theorem A

27. **(5.1), (5.2). OK.** This is the proof of Combes-Germinet-Klein; it allows different laws and every finite set D.
28. **(i)-(iv). OK.** G_u depends neither on B nor on k. The constants are uniform in Lam, because only the cubes Q_{x_j} enter and Lemmas 1-3 are uniform in Lam. (iii): |B| <= 2 eta(2W_1)^{m-1}. (iv): the sum over k converges for tau+1 > m.

### Theorem B

29. **Lemma 6. OK.** The cut-off functions have norm and scalar product errors eta^2, the residual is at most 2kap, and two eigenvalues of H_D fall into an interval of length 4kap. The choice of R makes P(eta > c_0kap) <= C kap. x_1 = x_2 is allowed.
30. **(6.1), (i). OK.** If a gap is < kap = u^2, the tuple is in an event of Lemma 6 for the pair (x_i,x_j). h^{-beta_0}u^{-beta_0}kap^{-beta_0} = h^{-beta_0}u^{-3beta_0}.
31. **(ii). OK.** Layer cake with s/s' > 1; at most 2^{im} tuples in the i-th class. *Note:* the supremum is measurable by a routine argument, or read E as an outer expectation.
32. **(iii). OK.** I recomputed A_1 = dm+(d+1)/2+1 and A_2 = dm+(d+1)beta_0+3beta_0A_1. The first Borel-Cantelli sum runs over L = 2^i, the second one over (k,L). For the finitely many small L there are finitely many tuples, and each one is Diophantine by the remark after Proposition 5. tau_* does not depend on tau; countably many tau are enough. *Note:* remark R1 makes the separate argument for small L unnecessary.
33. **Definition of a centre. OK, but unusual.** Every eigenfunction has a centre. It is a site with |psi(x)|^2 >= c_d(1+|x|)^{-d-1}, which prefers sites far from the origin. A site of the maximum need not be a centre in this sense. See M7 and R2.
34. **(iv). OK.** Same proof with m = b+2; the sum over (k,s_1,s_2) converges for tau+1 > b.

### The hypothesis (L)

35. **OK for i.i.d. laws with bounded density of compact support**, on the full spectrum: (a) d = 1, every eps != 0: Damanik's notes, Section 4.1 (Kunz-Souillard; correlators bounded uniformly in the volume), then Fatou. (b) d >= 2, |eps| <= eps_0: Stolz's notes, first theorem of Section 4 with the remark at its end (finite volume, real energies), first proposition of Section 6 (any bounded open interval, so the interval may contain the spectrum), pure point spectrum by the proposition at the end of Section 5. (c) Simple spectrum: Naboko-Nichols-Stolz, Theorem 1. Then |mu_{x,y}| = Q(x,y), and eigenfunctions of a real operator with simple spectrum may be taken real.

### Attempts to break it

- **m = 1.** (ii) gives |B|^s, Wegner gives |B|. No conflict.
- **m = 2, two sites.** E_1-E_2 = ((V_1-V_2)^2+4eps^2)^{1/2} up to sign. Near c_0 = 2|eps| the probability in (iii) is of order eta^{1/2} (measured slope 0.48). So s = 1 is false for small sets, as Aizenman and Warzel observed. For paths with 3 to 10 sites the slopes are 0.96 to 0.82 and fall with the length, because the probabilities are no longer small.
- **Repeated sites.** x_1 = ... = x_m in the middle of a path with 24 sites, gaps >= 0.02, |psi_j|^2 >= 0.05 there: P(largest minor <= 1e-3) for m = 2 is 0.020, 0.0005, 0.0000 for windows of 5, 9, 13 sites; for m = 3, P(<= 1e-4) = 0.20, 0.004, 0.000. A larger window helps, as the proof says.
- **Eigenfunctions with equal squares.** For V = v constant on a box, psi_E^2 = psi_{2v-E}^2 and all minors vanish. For V = v+t . (fixed vector) on 9 sites the best minor is 0.199 t. So this set has a small probability and is contained in Bad. On up to 6 neighbouring sites (d = 1, m = 2) equal squares are possible for an open set of potentials (`AUDIT.md`, Section 3); the cube in Lemma 3 has 360 sites in this case.
- **Lattice symmetries.** If V has a reflection symmetry and two equal wells at distance R, the even and the odd state have almost equal squares. On a path with 24 sites the median gap falls from 3e-2 (R = 3) to 1e-10 (R = 15), and the largest 2 x 2 minor is about gap^{1.5} to gap^{1.06}. So it is bounded below by a power of the gap, as Lemma 4 says. Symmetries that force double eigenvalues (the square, d = 2) are a null event, and near them the gaps are small.
- **Four eigenvalues.** d = 1, eps = 0.5, 60 sites, x_1 = ... = x_4: P(|E_1-E_2+E_3-E_4| <= eta) = 0.129 and 0.017 for eta = 1e-2 and 1e-3, so roughly linear in eta.
- **Is a loss in the centres necessary?** Yes. At least cL^d eigenvalues in a bounded interval have centres in |x| <= 2L, so the smallest gap is at most C L^{-d}: (iii) is false for tau_* < d. In a simulation (d = 1, 600 sites) the smallest gap decays like L^{-2.3} and the smallest |E_1+E_2-E_3-E_4| like L^{-3.9}.

### Referee's remarks (AI-generated, not part of the claim)

**R0. One lemma that removes the astronomical exponents (optional change of the proof).** The size of the exponents comes only from Lemma 4, Step 1: up to n_0 = d(L_0-1) steps, each of them multiplies the exponent by 1+1/a >= 13. One step is enough:

*Lemma R.* Let n >= 1 and 0 < t < 1. There is C = C(n,t,d,eps,W,rho) such that for every non-empty Lam in Z^d, all x, y in Lam with distance n in the graph Lam, A = H_Lam with V_y replaced by K_0 = 3W_1, and all z with |Re z| <= W_1, 0 < Im z <= 1:  E |<delta_x,(A-z)^{-1}delta_y>|^{-t} <= C.

*Proof.* (1) Let R be a complex polynomial in v_1,...,v_q, of degree <= 1 in each variable, let c be one of its coefficients, and let the v_i be independent with densities <= rho and |v_i| <= W. Then E|R|^{-t} <= C|c|^{-t}. For q = 1, R = vp_1+p_0: if |p_0| >= 2W|p_1| then |R| >= |p_0|/2; otherwise E|R|^{-t} = |p_1|^{-t}E|v+p_0/p_1|^{-t} <= C|p_1|^{-t}. So E|R|^{-t} <= C max(|p_0|,|p_1|)^{-t}. Induction on q.
(2) Let Z be a complex symmetric matrix of size k, and mu(Z) the largest modulus of its minors of all sizes (the empty minor is 1). Then |det Z_KK| >= c_k mu(Z) for some index set K. Take K with |det Z_KK| maximal and let Z' be the principal pivot transform of Z on K. Up to signs, its minors are the minors of Z divided by det Z_KK, and principal minors correspond to principal minors. So the principal minors of Z' have modulus <= 1. Since Z'_ij = +-Z'_ji, the sizes 1 and 2 give |Z'_ij| <= 2^{1/2} for all i, j, and all minors of Z' are at most C_k.
(3) Let x = x^0,x^1,...,x^n = y be a shortest path in Lam, F the union of the path and of all neighbours in Lam of x^0,...,x^{n-1}, and N the set of all sites of Lam\F with a neighbour in F. So no x^i with i < n has a neighbour in N. The N x N block of the resolvent of A restricted to Lam\F is (D+Z)^{-1}, D = diag(V_u), u in N, with a complex symmetric matrix Z that does not depend on V on F u N. Let T be the adjacency matrix between N and F, and let M be the matrix with the blocks A_FF-z, eps T^t in the first row and eps T, D+Z in the second row. By the Schur complement <delta_x,(A-z)^{-1}delta_y> = +-det M'/det M, where M' is M without the row y and the column x.
(4) |det M| <= C mu(Z), by expansion, because all entries outside Z are bounded.
(5) det M' has degree <= 1 in each V_v, v in F u N, v != x, y. Let K in N be as in (2). The coefficient of the product of all V_v, v in (F \ path) u (N \ K), is the determinant with the rows x^0,...,x^{n-1}, K and the columns x^1,...,x^n, K. The block with rows x^i and columns K is zero by (3). The block with rows x^{i-1} and columns x^j, 1 <= i, j <= n, is triangular with eps on the diagonal, because a shortest path has no shortcuts. So the coefficient is eps^n det Z_KK. By (1), given V off F u N, the expectation of |det M'|^{-t} is at most C mu(Z)^{-t}. With (4) the lemma follows. QED

*Consequences.* Step 1 of Lemma 2 does not use that x and y are neighbours. By Lemma R and Fatou's lemma E|S| <= C theta_1^t. So the bound of Lemma 2 holds for all x, y at distance <= n with every a < 1/2 (1/2 is also the slope in my simulations). Let nu > 0 be small. In Lemma 4 put h_* = h(hu)^{2+nu}, without a chain. In Lemma 3 replace (3.1) by del <= c(kap_1kap_2^{m-1})^{1+nu}; then (3.7) has the exponent nu/(4(1+nu)), and only L_0 changes. With del_0 = c_2(h_*kap^{m-1})^{1+nu} <= C u the minor in Lemma 4 is at least c(h^{3+nu}u^{2+nu}kap^{m-1})^{m(1+nu)}. Lemma 6 gives C h^{-nu}kap^{1-nu}, so kap = u^{1+2nu} is allowed in (6.1). The rest of the text then gives **every s < 1/(m^2+m+1) in Theorems A and B** (with |Lam|^{4m+1} in A) **and every tau_* > dm^3+dm^2+(4d+3)m**. Examples: s < 1/7, tau_* > 26 for d = 1, m = 2; s < 1/21, tau_* > 300 for d = 3, m = 4. For square roots of eigenvalues this exponent would be better than the 1/(2m(m+1)) of De Roeck et al. L_0 and the constants then depend on s; for their dependence on m see R5.

*Status.* I found this while checking the exponents. The algebra in (2), (3) and (5) was tested in `audit2/k_onestep.py` (errors below 1e-13). The coordinator has read the proof and recomputed the exponents; a separate check is under way (`AUDIT-R0.md`). I am not an independent referee for this part.

**R1. The law of gamma.** Fix tau > m-1. Take u_L = g^sL^{-A_1}, s = 1/(3beta_0+1), and the constant g in the event Viol. The proof of (iii) gives P(the bound (iii) with the constant g fails for some k and some tuple) <= C(tau)g^s for all g in (0,1]. This is stronger than (iii), it implies (iii), and it avoids the separate treatment of small L. A KAM construction needs this form.

**R2. The usual centres are allowed.** Almost surely Q(x,y) <= C(V)(1+|x|)^{d+1}e^{-mu|x-y|/2} for all x, y. Let x_m be a site where |psi| is maximal and x_* a centre in the sense of the note. Then c_d(1+|x_*|)^{-d-1} <= |psi(x_m)||psi(x_*)| <= Q(x_m,x_*). So |x_m-x_*| <= C log(2+|x_m|)+C(V) and 1+|x_*| <= C'(V)(1+|x_m|). Hence (iii) and (iv) hold with sites of the maximum in the place of the centres, with the same tau_* and another gamma.

**R3. The assignment of Fishman et al.** They assign an eigenvalue to the site next to the centre of mass of |psi|^2. The bound (ii) holds for this assignment too, for the same range s' < s: a function with centre of mass near i has a site x with |psi(x)|^2 >= c_d(1+|x-i|)^{-d-1}; by Jensen |x_E-x|^p <= |psi(x)|^{-1} sum_y |y-x|^pQ(x,y) for the centre of mass x_E, so |x-i| ~ 2^k has probability O(2^{-kp'}) for every p'; use Hoelder's inequality.

**R4. What is elementary.** Let the V_x be uniformly distributed on [-W,W], N = |Lam|, and let P(V) be the product of c.(lam_{i_1},...,lam_{i_m})-c_0 over all D <= N^m ordered m-tuples of different indices. It is symmetric in the eigenvalues, so it is a polynomial in V, of degree D, and its top part is the product of the numbers c.(V_{x_1},...,V_{x_m}). So max|P| over the cube is at least (c'|c|)^D (Chebyshev on lines through 0, then Jensen). The one-dimensional Remez inequality on the segments through a maximum point gives P(|c.E-c_0| <= eta for some m-tuple) <= C N eta^{1/D} with C independent of N. This is better than Theorem A (iii) with the exponents of the text as long as N^m < 1/s, for example for N < 10^200 if d = 1, m = 2. The content of Theorem A is that s does not depend on Lam. With R0 or R5 the comparison is in favour of Theorem A for all admissible Lam.

**R5. How the constants depend on m** (question of the coordinator).

*Answer.* There is no obstacle to a bound exp(C m^K) with K = K(d). With R0 and a fixed nu the proof gives explicit constants (C depends on d, eps, W, rho, nu):

| Source | Cost |
|---|---|
| Bezout, density of the m parameters, \|Y\|^m, number of minors, Cauchy-Binet | e^{C m log(m+1)} |
| side of the cube in Lemma 3 | r <= 4m and S = C m r^{d-1}, so L_0 = rS <= C m^{d+1} |
| net with q = m(2+2dL_0^{d-1}) parameters; growth of the solutions, K_1 <= e^{C L_0} | Let theta be the exponent in (3.7). If S^d theta >= 2q+1 and C K_1 del <= 1, then (C K_1/del)^q del^{S^d theta} <= del. So the net costs only the condition del <= e^{-C L_0}, not a factor e^{C L_0 q} |
| prod_{j>=2}(X-e_j) as a combination of the A_l^2 and A_lB_l | e^{C m^2} (about e^{1.2m} in my tests) |
| Lemma R at distance n <= dL_0 | e^{C n log(n+1)} <= e^{C m^{d+1} log(m+1)}; this is the constant in P(G_u) |
| the minor in Lemma 4 is of size del_0^m | e^{C m^{d+2}}; it enters the final bounds only with the power s of order m^{-2} |

So P(gamma(V,m) < g) <= e^{C m^{d+1} log(m+1)} g^s with s of order m^{-2}. By Borel-Cantelli gamma(V,m) >= exp(-C m^{d+3} log(m+1)) for all large m (for tau = m), with a loss exponent tau_* of order m^3. For linear forms k.E one does not need the whole Jacobian, and the result is much better:

*Theorem R5.* There are L_0(m) <= C m^{d+1} and C, depending only on d, eps, W, rho (in (c) also on mu, C_L), such that:
(a) Let D be a finite L_0(m)-regular set with n sites and 0 < u <= 1. There is an event G_u with P(G_u) <= e^{C m^{d+1} log(m+1)} u such that for all k in R^m \ {0}, c_0 in R and eta > 0
  P( {|k.E-c_0| <= eta|k| for some m-tuple of distinct eigenvalues of H_D} \ G_u ) <= e^{C m^{d+1}} n^{Cm} u^{-7} eta.
(b) For every s < 1/4 there are L_0(m,s) and C(m,s) such that P( |k.E-c_0| <= eta|k| for some m-tuple of distinct eigenvalues of H_D ) <= C(m,s)(n^{2m+6} eta)^s. **So the exponent does not depend on m:** every s < 1/4 is allowed in Theorem A (iii), (iv) and in Theorem B (ii), and every loss exponent > d(2m+5) in Theorem B (iii) and (iv) (in (iv) with m = b+2).
(c) Assume (L). Almost surely there is g > 0 such that for ALL m >= 1, ALL k in Z^m \ {0} and ALL distinct eigenvalues E_1,...,E_m of H with centres x_1,...,x_m
  |k_1E_1+...+k_mE_m| >= g exp(-C m^{d+1} log(m+1)) ( |k|(1+max|x_j|) )^{-Cm}.

*Proof.* Step 1 (one parameter instead of m). Let y in D and t = V_y. For an ordered m-tuple I of different indices put f_I(t) = k.E_I(t); then f_I'(t) = sum_j k_j psi_{i_j}(y)^2. For fixed c the product of the numbers f_I(t)-c over all I is symmetric in the eigenvalues, so it is a polynomial in t. For large |t| all eigenvalues but one stay bounded, and at most m n^{m-1} tuples contain the index of the unbounded one. So the degree is at most m n^{m-1}. For all but finitely many c the polynomial is not zero, and then there are at most m n^{m-1} pairs (I,t) with f_I(t) = c. The area formula in one variable gives
  (R5.1)  E sum_I |sum_j k_j psi_{i_j}(y)^2| 1{|k.E_I-c_0| <= eta} <= 2 rho m n^{m-1} eta.
Step 2 (products of gaps). For nested intervals A_1, A_2, ..., A_m (each contained in the next) and X_j = Tr 1_{A_j}(H_D) one has E X_1(X_2-1)...(X_m-m+1) <= prod_j rho|A_j|n (Combes-Germinet-Klein, Theorem 2.3, second part; the proof is that of (5.1)). Cover [-W_1,W_1] by short intervals A_1. It follows that for integers a_2,...,a_m >= 0 the expected number of m-tuples with |E_1-E_j| <= 2W_1 2^{-a_j}, j >= 2, is at most (Cn)^m 2^{-(a_2+...+a_m)}. Summation over all a with 2^{-(a_2+...+a_m)} <= W_1^{1-m} pi gives for 0 < nu < 1
  (R5.2)  P( prod_{j>=2}|E_1-E_j| <= pi for some m-tuple of distinct eigenvalues ) <= (Cn/nu)^m pi^{1-nu}.
Step 3 (Lemma 3 with a product). The proof of Lemma 3 uses the gaps only through prod_{j>=2}|E_1-E_j|. So the gap condition in (3.3) may be replaced by prod_{j>=2}|E_1-E_j| >= pi. Take S = 144dm r^{d-1}, L_0 = rS and 0 < del <= e^{-C m^{d+1}}(kap_1 pi)^{3/2}. Then (3.7) holds with C_2 = 1 and the exponent 1/12, S^d/12 >= 2q+1, and P(Bad) <= del by the third row of the table.
Step 4 (finite volume). Put h_* = n^{-6}u^{5/2}, pi = (Cn)^{-2m}u^2, del_0 = e^{-C m^{d+1}}(h_*pi)^{3/2}. G_u is the union of three events. (1) There are y in D, x in Q_y and a normalized eigenfunction with |psi(y)|^2 >= 1/n and |psi(x)|^2 <= h_*. By Lemma R with t = 4/5 the probability is at most n^2L_0^d e^{C m^{d+1} log(m+1)}(n h_*)^{2/5} = L_0^d e^{C m^{d+1} log(m+1)}u. (2) The event in (R5.2) with nu = 1/2; probability <= u. (3) V|_{Q_y} is in Bad(h_*,pi,del_0) for some y in D; probability <= n del_0 <= u. Every normalized eigenfunction has a site y with |psi(y)|^2 >= 1/n. So, as in Lemma 4 (applied to an index with |k_j| = |k|), outside G_u we have max_y|sum_j k_j psi_j(y)^2| > |k|del_0 for all k != 0 and all m-tuples. By (R5.1), summed over y in D, and Chebyshev's inequality the probability in (a) is at most 2 rho m n^m eta/del_0. This proves (a). For (b) let t -> 1 in Lemma R, nu -> 0 in (R5.2), and replace 3/2 by 1+nu. Up to constants and small powers h_* = n^{-5}u^2, pi = n^{-m}u, del_0 = n^{-5-m}u^3, and the probability is at most C(u+n^{2m+5}u^{-3}eta). Take u = (n^{2m+5}eta)^{1/4}. In Theorem A (iv) sum over k first: G_u does not depend on k, so tau > m-1 is enough, as in the text.
Step 5 (infinite volume). For m >= 1 and M = 2^p, p >= 0, put Z = m^{d+1} log(m+1)+m log(2M), eta = e^{-AZ}, R = A^2Z, D = {|x| <= M+R}, zeta = eta/(4W_1mM), with a large constant A. Let Viol(m,M) be the event that |k.E| < eta for some k in Z^m, 0 < |k| <= M, and some distinct eigenvalues of H with centres in |x| <= M. By (L), outside an event of probability <= e^{-Z} every eigenfunction with a centre in |x| <= M has norm <= zeta outside D. As in Lemma 6, outside a further event of probability <= C n^2zeta the operator H_D has distinct eigenvalues E_j' with |E_j-E_j'| <= 2W_1zeta, so |k.E'| <= 2eta. Apply (a) to the at most (3M)^m vectors k, with u = e^{-C m^{d+1} log(m+1)}2^{-m}(2M)^{-1}. Since log n <= C(1+log A+log(m+1)+log(2M)), all factors in (a) except eta are at most e^{C(1+log A)Z}. So P(Viol(m,M)) <= C 2^{-m}M^{-1} if A is large, and the sum over m and M is finite. By Borel-Cantelli almost surely only finitely many of these events occur; for each of the exceptional pairs (m,M) only finitely many numbers k.E occur, and none of them is 0 (Theorem B (iii)). For given k and E_1,...,E_m use the smallest M >= max(|k|,|x_1|,...,|x_m|). This proves (c). The statements on Theorem B in (b) follow in the same way for fixed m: R is a multiple of a logarithm, so n is about L^d in (iii) and only a power of a logarithm in (ii); in (iii) |k| runs through dyadic shells. QED

*What it means for infinitely many frequencies.*
- Exponents of order m for |k| and 1+|x_j| have the right order. For |k| this is Dirichlet's theorem. For the centres: at least cX^d eigenvalues have centres in |x| <= X (X large), so by the pigeonhole principle two different sets of m of them have sums that differ by at most C m(m/(cX^d))^m.
- The factor exp(-C m^{d+1} log(m+1)) is probably not necessary; for dense sets of sites the pigeonhole principle only shows that a loss e^{-cm} is. A KAM scheme with weights exp(r sum_j|k_j|(1+|x_j|)^theta), 0 < theta <= 1, can absorb a loss C(delta)exp(delta sum_j|k_j|(1+|x_j|)^theta) for each small delta > 0. For m different sites the sum can be as small as C m^{1+theta/d}, which is less than m^{d+1} log(m+1) for large m. So, as far as the size of the divisors is concerned, (c) is good enough for tangential sites with at most X^{theta/(d+2)} points in |x| <= X for each X >= 1 (then the sum is at least m^{d+2}), but not for dense sets.
- The factor comes only from the side L_0 of the cube in Lemma 3. There one factor del^{1/12} costs a cube of side about m. The number of parameters alone would require only L_0 of order m. So there are two ways to improve (c): a better Lemma 3, or R6.

*Status.* My own, found today, not part of the claim; it needs a check by another agent, like R0. Tests (`audit2/l_oneparam.py`): the degree in Step 1 (exact integers; equality with m(n-1)...(n-m+1) in five of six cases), and Monte Carlo for the two sides of (R5.1) (quotients 0.19 to 0.48) and of the nested estimate (at most 0.10). For general Borel sets B only Step 2 helps: in Theorem A (ii) it should give every s < 1/(3m+1) in the place of 1/(m^2+m+1) for m >= 2 (not written out).

**R6. The dependence on m comes from the method: a two-particle problem without m.** Let D be finite, n = |D|. On the matrices B = (B(x,y)), x, y in D, with zero diagonal let L_oB be the off-diagonal part of [H_D,B]. For x != y
  (L_oB)(x,y) = (V_x-V_y)B(x,y) + eps( sum_{x'~x, x' != y} B(x',y) - sum_{y'~y, y' != x} B(x,y') ).
This is a symmetric operator for the Hilbert-Schmidt product (two particles with a hard core). Let lam_o be the distance from 0 to its spectrum. If H_D has simple spectrum, then for all real sig_1,...,sig_n
  (R6.1)  ( sum_x |sum_i sig_i psi_i(x)^2|^2 )^{1/2} >= lam_o (lam_o^2+8d eps^2)^{-1/2} |sig|_2.
*Proof.* A = sum_i sig_i psi_i psi_i^T commutes with H_D. Let f be its diagonal and A_o the rest. The off-diagonal part of [H_D,A] = 0 says (L_oA_o)(x,y) = eps(f(x)-f(y)) for neighbours x, y, and 0 otherwise. So lam_o|A_o|_2 <= |eps|(8d)^{1/2}|f|_2, and |A_o|_2^2 = |sig|_2^2-|f|_2^2. QED

So one estimate for one operator, P(lam_o <= s) <= C n^C s^c for cubes D with constants that do not depend on n (a Wegner estimate at energy 0), would replace Lemma 3, Lemma R and the products of gaps for all m at once. Steps 1 and 5 of R5 would then give |k.E| >= g( (m+1)|k|(1+max|x_j|) )^{-Cm} for all finitely supported k. The weights above absorb this for every set of sites. I do not have this estimate: V_x-V_y is not monotone in V, so the usual proof works only for boxes away from the diagonal. Evidence for the consequence: the smallest singular value of the full matrix (psi_i(x)^2), that is m = n, decays like a power of n, between n^{-0.8} and n^{-1.8}, in my simulations (d = 1, 2, up to 256 sites), not exponentially (`audit2/m_twobody.py`; (R6.1) holds in all 1500 samples).

## 4. Computations

Evidence, not proof, except where "exact" is written. One core. All my scripts were run twice with identical output, apart from lines with running times (`audit2/rerun/`).

| Script | What it does | Result |
|---|---|---|
| author, `code/check2_cone.py` | (3.8), (3.9), degrees; exact | rerun, output identical |
| author, `code/check2_averaging.py` | left side of (1.2), Monte Carlo | rerun, output identical |
| `audit2/f_lemma2.py` | rank-one formula, (2.1), top coefficient, weak type constant, frequency of small neighbours | errors 6e-13, 7e-16, 1e-13; constant 3.73 <= 4; slopes 0.4 to 0.8 against a = 0.083, 0.050, 0.016 |
| `audit2/g_lemma3.py` | parameter count, cones and independence, (3.8) (exact rationals), degrees, (3.7) for random and adversarial data | exact in nine cases; quotient <= 0.12 |
| `audit2/h_exponents.py` | size of L_0, beta_0, s, tau_* | table below |
| `audit2/i_smallcases.py` | the attempts to break it in Section 3 | as quoted there |
| `audit2/j_loss.py` | necessity of a loss in the centres | as quoted there |
| `audit2/k_onestep.py` | Lemma R | algebra to 1e-13; E\|g\|^{-0.45} stable in the volume; P(\|g\| <= t) about linear in t |
| `audit2/l_oneparam.py` | R5: degree in t (exact), (R5.1), nested intervals, products of gaps, constants of Lemma 3; double wells with a symmetry | degree <= m(n-1)...(n-m+1), equality in five of six cases; all quotients < 1 |
| `audit2/m_twobody.py` | R6: (R6.1), size of the smallest singular value | (R6.1) holds in all samples; powers of n |

**Exponents that the text gives** (S = smallest integer with S^d/8-q >= 1, L_0 = rS, beta_1 = (1+1/a)^{n_0}, beta_0 = 2m beta_1+m, s = 1/(3beta_0+1) in Theorem B, about the same in Theorem A):

| d, m | 1, 1 | 1, 2 | 1, 3 | 1, 4 | 2, 2 | 2, 4 | 3, 2 | 3, 4 |
|---|---|---|---|---|---|---|---|---|
| L_0 | 120 | 360 | 520 | 952 | 1605 | 6279 | 12005 | 65863 |
| log10(1/s) | 133 | 401 | 579 | 1061 | 4243 | 16603 | 65288 | 358208 |
| log10(tau_*) | 134 | 402 | 580 | 1062 | 4244 | 16604 | 65289 | 358209 |

## 5. Literature check

**Result.** I found nothing like Theorem A for m >= 3 with overlapping eigenfunctions, except De Roeck et al. for square roots, and nothing like Theorem B (iii) for m >= 3 except Liu-Wang for special tuples. For m = 2 and differences of two eigenvalues both theorems are known in stronger form. This describes my search. It does not prove novelty.

### Must be cited or described better

1. **F. Nakano**, J. Stat. Phys. 123 (2006) 803-810, arXiv:math-ph/0603029, **Theorem 1.2.** Almost surely, for every site x, for the scales L_k = L_{k-1}^alpha and all large k, every interval of length |Lam_k|^{-2}k^{-2} in the localized region contains at most one eigenvalue localized in Lam_k(x), the cube with centre x and side L_k. (Localized: a site of the maximum of |psi| lies in the cube.) The proof uses multiscale analysis and Minami's estimate. This is (iii) for m = 2, k = +-(1,-1), with a far better exponent. **A. Klein, S. Molchanov**, J. Stat. Phys. 122 (2006) 95-99, arXiv:math-ph/0503061: the argument of Lemma 6 (localized eigenfunctions give two close eigenvalues in a box).
2. **Bourgain-Wang**, end of Section 1: the sentence on the spacing N^{-p}, quoted in Section 2.1.
3. **W. Liu, W.-M. Wang**, Comm. Math. Phys. 405 (2024) 272, arXiv:2201.00173, **Theorem 3.5** (d = 1): see `AUDIT.md`, Section 5, item 1, and C1 of `NOTE.md`. Quantitative bounds for |n.omega+mu_j| for b tangential eigenvalues in separated positions, probability >= 1-eps. New in Theorem B: all tuples, all positions, probability one, all d.
4. **W. De Roeck, F. Huveneers, O. A. Prosniak**, Comm. Math. Phys. 406 (2025) 155, arXiv:2308.11243, **Theorem 5**: integers 0 < |sigma_k| <= m, m even, not only signs. The proof moves all site energies by the same amount (every eigenvalue nu^2 has derivative 1), expands the square roots by Taylor's formula and uses a Vandermonde determinant and Minami's estimate. It uses the dimension nowhere, so their bound C_m|I|^m eta^{1/(2m(m+1))} holds in every d with |I| = number of sites. "In all dimensions" (line 206) is therefore no advantage of Theorem A. What Theorem A adds for square roots: densities that are only bounded (they assume C^1), real coefficients, other sets B.
5. **M. Aizenman, S. Warzel**, J. Phys. A 42 (2009) 045201, arXiv:0804.4231. (3.12) only defines a set. Lemma 3.2 is the bound (3.5); its main step is (3.9), and the number of solutions is estimated in (3.20). The two questions quoted in Section 2.1 should be quoted at Lemma 4 and at Theorem A.
6. **Fishman-Krivolapov-Soffer** 2009 and 2012: see M6.

### Optional

- H. Abdul-Rahman, G. Stolz, J. Math. Phys. 56 (2015) 121901, arXiv:1505.02117, Appendix A, Proposition A.1: in finite volume, for almost every field, all sums of +-lambda_j are different (qualitative; the spectrum of the XY chain). It belongs to the finite-volume remark of the first note.
- J. Z. Imbrie, J. Stat. Phys. 163 (2016) 998-1048, arXiv:1403.7837, assumption LLA (1.3): a bound of the same type for a many-body operator is an *assumption* there. For the free-fermion case it is a question about sums of +-E_j.
- V. Chulaevsky, Y. Suhov, J. Spectr. Theory 7 (2017) 269-320, arXiv:1404.3978, Theorem 2.2: eigenvalue concentration for two separated N-particle boxes. J. Z. Imbrie, R. Mavi, J. Stat. Phys. 162 (2016) 1451-1484: level spacing for a non-monotone model.
- J. Ding, C. K. Smart, Invent. Math. 219 (2020) 467-506, arXiv:1809.09041, Theorem 1.6: with high probability eigenfunctions are not too small on many sites of a square (d = 2, Bernoulli). It is the closest relative of Lemma 2 that I know. Negative moments of the Green function as in R0 are used for trees in M. Aizenman, S. Warzel, arXiv:1104.0969, Section 3.

### Citations of the note that I confirmed at the cited place

Bourgain-Wang; Fishman et al. 2012, problem (iv), and 2009, Conjecture 3 and Corollary 4; De Roeck et al., Section 1.4 (the two quotations); Klopp; Combes-Germinet-Klein (proof of (5.1)); Bellissard-Hislop-Stolz; Stolz's and Damanik's notes; Naboko-Nichols-Stolz, Theorem 1; arXiv:2612.26818 (both quotations; "The missing input is a bound like Theorem B", line 212, is the author's interpretation and not in that paper). Minami's paper I know only through the others, like the author.

On "Minami for several energies": Klopp treats eigenvalues near two *fixed* different energies, as the note says; there is no statement on all pairs with a given difference. Combes-Germinet-Klein, Theorem 2.3, allows several intervals, but for two disjoint intervals the bound with the product |I_1||I_2| is false in general (their Remark 2.5, with reference to Aizenman-Warzel). So neither contains Theorem A for m = 2, c_0 != 0.

**Searched** (22 December 2026): Wegner and Minami estimates for several energies, linear combinations of Anderson eigenvalues, free fermions and XY chain, limited level attraction, multi-particle Wegner bounds, joint distribution at several energies, distinct profiles, Diophantine conditions for random operators, lower bounds for eigenfunctions at neighbouring sites, localization centres and level separation, resonant tunnelling, recent papers on the non-linear equation.

## 6. Verdict and required fixes

**VALID WITH MINOR FIXES.** The mathematics can stay as it is.

- **M1 (size of the exponents; Theorems A and B, lines 43 and 218).** Print the table of Section 4 or its formulas next to the theorems. Say that L_0 is between 120 and 10^5 in the first cases, so Theorem A says nothing about smaller cubes, and that for bounded |Lam| there are better elementary bounds (R4). Alternative: change the proof as in R0 (decided by the coordinator; the separate check must be positive). For Theorem A (iii), (iv) and Theorem B (ii)-(iv) I recommend R5, after a check: it gives every s < 1/4 for every m, and it needs no m x m minors, no Bezout count, no Cauchy-Binet formula and Lemma 1 only for m = 1 in finite volume. Theorem A (i), (ii) and Theorem B (i), for general sets B, still need the minors. "Very small" alone is not acceptable.
- **M2 (pairs; lines 8, 45-47, 178-184, 213-215).** Cite Nakano, Theorem 1.2, and quote the sentence of Bourgain and Wang on the spacing. Credit Klein-Molchanov for the argument of Lemma 6. Say in the remark "what is easy" where new content begins: sum c_j = 0 with m >= 3, or m = 2 with c_0 != 0.
- **M3 (Liu-Wang; Section 7).** Add C1 of `NOTE.md`.
- **M4 (De Roeck et al.; lines 205-206, 213).** Integers, every dimension by the same proof, as in Section 5, item 4. Delete the suggested advantage.
- **M5 (Aizenman-Warzel; lines 10, 75, 203).** Correct the reference "(3.12)". Quote the question after Theorem 3.1 and say that Lemma 4 answers it, with power laws.
- **M6 (Fishman et al.; lines 9, 43, 217).** Replace "(ii) is the bound (66)" by: "In the localized regime the expectation in (66) is finite for all sufficiently small s > 0, depending on the number of eigenvalues and on d. Fishman, Krivolapov and Soffer ask for all s < 1, as a part of their open problem (iv); that problem also asks for bounds of the terms of their perturbation series, which we do not consider." Mention the different assignment of eigenvalues to sites, or add R3. Change "What this settles" accordingly. (With R5: "for all 0 < s < 1/4, for every number of eigenvalues and every d".)
- **M7 (centres; lines 38-41, 43).** Say that this is not the usual definition, or add R2 (recommended).
- **M8 (scope; line 218).** Add to "What stays open": stability of the bounds when the frequencies change with the amplitudes; infinitely many small divisors for each k; the twist condition. Mark the sentence in line 212 as the author's interpretation.
- **M9 (small corrections).** (a) Lemma 1: "for every non-empty Lam". (b) Line 40: "-tau_*(b+2)" looks like a product; it means tau_* for m = b+2. (c) (iv) does not contain the divisor k.E+2E_n; add it (same proof). (d) Lines 223-224: the output files are called `*.out.txt`.

Optional: R1 as part of the statement of Theorem B (recommended, it is the form that applications need); (1.17) of Bourgain-Wang as in Section 2.1; the optional citations of Section 5.

## 7. Label and public text

**Label.** P218 stays OPEN, not green and not yellow: neither the two notes nor the literature give almost-periodic solutions. **The half disk is justified** by Theorem B, for the second half of the question, after M1-M8. Conditions: the text next to the disk says "localized regime", says that almost-periodic solutions are open, and discloses the size of the exponents if neither R0 nor R5 is used. As for the first note I recommend a blind reconstruction, at least of Lemma 3 and Lemma 4 (and of R0 and R5 if they are used). `CONSTRUCTOR4.md` claims almost-periodic solutions; if it passes an audit of its own, the label and the public sentence must be decided again.

**One public sentence that I accept** (for the text as it is):

> For the Anderson model on Z^d in the localized regime (i.i.d. potential, bounded density of compact support), almost
> surely |k_1E_1+...+k_mE_m| >= gamma |k|^{-tau} (1+max|x_j|)^{-T} for all k != 0 in Z^m and all distinct eigenvalues E_j with
> centres x_j (tau > m-1, gamma = gamma(V,m,tau) > 0, T = T(m,d) astronomically large); almost-periodic solutions of
> the non-linear equation stay open (AI-generated, AI-checked, not refereed).

If R0 is used and has passed its check, replace "astronomically large" by "of order m^3". If R5 is used and has passed a check, replace the bracket by "(tau > m-1, T > d(2m+5), gamma = gamma(V,m,tau,T) > 0)". If R2 is added, "centres" may be read as sites where |psi_j| is maximal.

**Not acceptable in public:**

- "The question of Bourgain and Wang is answered" or "solved". Acceptable: "the Diophantine half of the question, in the localized regime", with almost-periodic solutions named as open in the same sentence.
- "The bound (66) of Fishman-Krivolapov-Soffer is proved" without "for sufficiently small s > 0" (with R5: "for 0 < s < 1/4").
- "The first Diophantine result", "the first separation result" or "nothing was known before". See Nakano, Liu-Wang, De Roeck et al. and the remark of Bourgain and Wang.
- "KAM is now possible" or "the missing ingredient for almost-periodic solutions".
- "Improves De Roeck et al." (With the exponents of the text it does not. With R0 it would, for the exponent only. R5 is about linear forms and says nothing on square roots.)
- Every sentence that hides the localized regime, the size of T, or that the proof was made and checked by AI agents only.
- Every sentence on Bernoulli or other singular potentials.

## 8. Limits of this audit

One AI agent checked the proof by hand; there is no formal verification and no human check. The same agent wrote `AUDIT.md`, so the two reports are not independent of each other. Of most papers I read the cited statements and their proofs or surroundings, mostly in the arXiv version. (L) was checked in lecture notes, not in the original papers. Textbook facts (area formula, Sard, Bezout, Fatou's theorem on boundary values, Cauchy-Binet, Remez, Chebyshev, principal pivot transforms) were not looked up. R0-R6 are my own. R0 was read by the coordinator and is being checked by another agent; R1-R6 have been checked by nobody else, and I am not an independent referee for any of them.
