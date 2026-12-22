# P218: hostile audit of Theorem D (tori with a positive density of excited modes)

22 December 2026, from 15:07 UTC (end time: last line). Auditor: an AI agent. No person has checked this text or the proof.

Audited versions (folder `audit5/`):
- `CONSTRUCTOR5-section10-frozen-1500.md`, sha256 `e3de7069ce3e64f011a513863824c43f910cea4c070dbca38a38f94dea71d20a` (166 lines): Theorem D, all of it.
- `CONSTRUCTOR5-section9-frozen-1500.md`, sha256 `617b7f038453c6313f54b1169aaed2416cf67b66eceaf83d178ade4524039009` (86 lines): only Lemmas 10, 11 and 12. The rest of Section 9 (Theorem C) belongs to another auditor.

Own scripts and outputs: folder `audit5d/`.

What I knew before: I audited Sections 1 to 5 (`AUDIT5.md`, verdict VALID), and Theorem D uses them. I did not read `CONSTRUCTOR4.md`, `CONSTRUCTOR6.md`, `AUDIT4*.md`, `AUDIT5B.md`, `AUDIT5D-KAM.md`, `AUDIT6.md` or `BLIND8.md`. I know that the coordinator found no error.

## 0. Verdict

**VALID.** I went through every formula of Section 10 and of Lemmas 10 to 12 three times by hand (the third time after the first draft of this report), and tested the parts that can be tested by computer. I found no error and no gap. The changes in Section 7 concern the statement, the credits and the public claims, not the proof.

## 1. The claim as stated

Equation: i du_x/dt = eps (Delta u)_x + V_x u_x + lam |u_x|^{2p} u_x on Z^d. The V_x are independent, bounded by V_*, with densities bounded by D_0.

**Theorem D.** There is eps_0(d,D_0,V_*) > 0 such that for 0 < |eps| <= eps_0, every beta in (0,1), p >= 1, lam in R and almost every V the following holds for all large L = 2^n. There are a set S of sites and numbers rho_j^0 with
- (i) lower density of S at least 1 - C|eps|^{1/8};
- (ii) exp(-C(L+|j|)^beta) <= rho_j^0 <= exp(-2|j|^beta);

and for most tau in [1,2]^S (product measure >= 1 - 1/L) there are a rationally independent omega in R^S and a continuous injective map U : T^S -> l^2 such that u(t) = U(theta+t omega) solves the equation. All modes in S are excited at the same time: |u_j(t)| >= rho_j^{1/2}/2 for all t and all j in S. Moreover |omega_j - V_j| <= |eps|, |U_x| <= C exp(-|x|^beta), and sup||U|| -> 0 as L -> infinity.

## 2. What does it answer? (place 10)

### 2.1 Theorem D and Theorem A

Theorem D implies Theorem A, (a) to (d), if one line of Section 10.4 is added to its statement: U(theta)_j = rho_j^{1/2}(Phi_jj e^{-i theta_j} + h_j(theta)) with 9/10 <= Phi_jj <= 1 and |h_j| <= 1/100. Two things in the older text are not contained in Theorem D:
- the actions of Theorem A are only slightly smaller than powers of |j|, so they are larger than exp(-|j|^beta) far away (this is in the proof of Theorem A, not in its statement);
- Theorem B (finitely many frequencies, U real analytic, |U_x| <= C e^{-|x|/2}).

Theorem A still has the much simpler proof.

### 2.2 Theorem D and the questions of Bourgain

| Source | Text | Theorem D |
|---|---|---|
| Bourgain and Wang, JEMS 10 (2008), end of Section 1 | their method "does not yet extend to a construction of almost-periodic solutions" | Answered for small hopping, already by Theorem A |
| Bourgain, Illinois J. Math. 50 (2006), p. 184, problem (b), for eps != 0 | "almost-periodic solutions (on a full set of frequencies)"; on the same page: "invariant tori of full dimension" | **Not answered.** Much closer than Theorem A: the excited modes have density >= 1 - C eps^{1/8}, and this tends to 1 as eps -> 0. But for fixed eps two kinds of modes are not excited: the bad sites (density at most C eps^{1/8}; for i.i.d. V almost surely infinitely many) and the good sites in the thin shells near \|x\| = 2^m L (density 0) |

The missing part is not a technicality of the write-up. At a bad site V_j can be in near resonance with the potential at a near site. Then the eigenvalue need not move with speed about 1 when V_j moves, and the proof loses its parameter.

**Bourgain's own yardstick.** In the long abstract of J. Funct. Anal. 229 (2005) (publisher's page) he compares two kinds of tori of full dimension. Those of GAFA 1996 and Poeschel 2002 "were obtained by successive small perturbations of finite-dimensional tori, resulting in very strong compactness properties and in fact a nonexplicit decay rate of the action variables". The other kind (Poeschel 1990, and his own) "treats all Fourier modes at once and requires explicit and realistic decay conditions". Theorem A is a construction of the first kind, with a sparse set of modes. Theorem D lies between the two: it still opens the rings one after another, but it treats all good modes of a ring at once and has an explicit decay rate. This is a fair short description of its value (the comparison is mine).

### 2.3 In which sense it is weak

1. eps_0 is extremely small. For d = 1 and V uniform on [-1,1] the single condition q <= e^{-5} already gives |eps| <= 1.3e-6; the constants of Lemmas 3, 13 and 14 were not computed and need less. L_0 is finite for each beta but tends to infinity as beta -> 0 and as beta -> 1.
2. The largest action is about exp(-c(2L)^beta) with a huge L, and the far modes are far below anything measurable. So a critic will say that ring number m is a finite-dimensional problem with R_m^d modes and a perturbation of size exp(-R_m^beta). That is right. The same can be said of every construction with rapidly decaying actions. The new difficulty is the hopping: the frequencies are eigenvalues that depend on V.
3. The sites depend on V. They are not sparse any more, and the rule is simple: all sites that are good in their ring, without the shells.
4. Existence only. The modes outside S are at rest in the final coordinates, so one cannot expect that these tori fill a set of positive measure. Nothing follows for typical data, spreading or stability.
5. The null set of V depends on eps, beta, p and lam.

## 3. Step-by-step check

### Lemmas 10 to 12 (Section 9)

1. **Lemma 10. OK.** Uniqueness of the kernel, the resolvent identity as an identity of kernels with columns in l^2, simplicity of the eigenvalue, Fatou's lemma in (c).
2. **Lemma 11 (a). OK.** (xi_i-xi_i')<psi,psi'> = sum_l (V_l-V_l')psi_l psi_l' needs only that the two end points V_S, V_S' are good. No path between them is needed, so holes in the parameter set do no harm. The sum over i gives C|eps|^{3/2}(|d xi|+|dV|) in the l^1-norm, uniformly in the number of sites.
3. **Lemma 11 (b), (c). OK.** G-G' = GDG' with a diagonal D of size at most |d xi_i|+|dV_S|. Orthogonality: equal eigenvalues would give proportional eigenvectors, which the components at j_i and j_l exclude.
4. **Lemma 12. OK.** I recomputed U^T U = 1, (s;F')^T U = 0 and all terms of M = U^T H_B U - H_{B'}. The norm || ||_e is submultiplicative, and (9.3) follows. All constants are uniform in b. Checked with 70 digits (5.2).

### 10.1 Scales, good sites, Lemmas 13 and 14 (places 1, 4)

5. **(10.1). OK.** r_{m+1} = r_m e_m^{1.2((5/4)^n-1)}, 2^{1+beta} <= (5/4)^n <= 2.5*2^beta. In fact v_m >= 2, and v_m stays below a constant C(beta).
6. **Lemma 13 (a). OK.** The n-th Neumann term is at most a(3ha|B|)^n e^{-8|x-y|}. The terms with n >= 2 need kap_2 > 14d+12. At E+2h and E-2h the function v_j(.;V')-V_j' has the signs + and -, with a margin h/2. The chain 1-good for V, 2-good for [V], 4-good for V is right.
7. **Lemma 13 (b), (c). OK.** A site lies in at most one ring, and S^(q) sees V_i only through [V_i]_q. So one moving V_i gives at most 2V_*/h_q+2 <= R_m^{kap_2+1} histories.
8. **Lemma 14. OK.** This is Lemma 11 and Lemma 12 with exact eigenvectors of H_B, so there are no truncation terms. The goodness of V and V' is used at the two end points only (4-good by Lemma 13). The distance is the l^1-distance in V_{S'}, and no constant depends on |S'|, because only sums sum_j e^{-|x-j|} occur. (10.2) follows from 4|x-j|+4|y-j| >= |x-y|+2dist(x,S')+2dist(y,S')+|x-j|. Numerically the Lipschitz quotients do not grow for up to 208 opened sites (5.1).

### 10.2 The KAM step (places 2, 3)

9. **Lemma 5'. OK.** exp(-(kap/sig)sum sigma_j|k_j|) <= e^{-kap|k|} because sigma_j >= sig. In step (v) the angle theta_j moves by at most sig/4 <= sigma_j/2. The other steps of Lemma 5 do not see the strips.
10. **(10.3). OK.** 2 zeta(2) = 3.29 <= 4.
11. **Prop. 15 (B). OK.** 1+4|Lam|+16|Lam|^2 <= 21|Lam|^2 functions. The speed in V_i is at least |k_i|(1-1/8-2/8). The argument compares two arbitrary points of the parameter set.
12. **Prop. 15 (A), bootstrap. OK and complete.** I listed all divisors that are used: k.omega; k.omega with one mu; k.omega with one E_nu (vectors); mu, mu' (Hilbert-Schmidt bound); mu with E_nu (B chi on the shell, and the transposed equation); E_nu, E_nu' (shell x shell). All are in (10.4). Hopping between shell and core occurs only where the weight is e. Entries of M in the shell are controlled by w_x w_x'|M_xx'| <= 1. Losses: gam_k^{-2} for vectors, gam_k^{-3} for matrices, gam_k^{-6}(1+|k|) for Lipschitz constants. The second factor 1+|k| is the theta-derivative. Localization is needed for H_Sh only.
13. **Power count. OK.** 0.9+1-0.6-0.01 = 1.29 and 1.3, both above 1.25. There is no tail term, because there is no cut-off in k.

### 10.3 The scheme (places 2, 5, 6)

14. **Strips. OK.** The total loss is at most (21/100)(pi^2/6) = 0.345 of Z_q, so half of the strip survives for ever.
15. **(10.5). OK.** For sigma_j >= (6d+28)log<j> the exponent of <j> is at most (14+6d)(1-a) <= 0. The other j satisfy |j| <= C m^{3/beta}. So the modes of old rings with small |j|, whose sigma_j decreases like 1/(m-q+1)^2, cost at most exp(C m^{4d/beta}), and this is far below exp(R_m^{beta/2}), since R_m = 2^m L.
16. **Lemma 16. OK.** For p = 1 the exponents of r_m are 1.293 (y), 0.627 (theta), 0.970 (z) and 1.313 (zz); the smallest gives e_m^{1.128}. The hopping terms at both edges |x'| = R_m and |x'| = R_{m-1}+1 contain a factor e^{-ell'}. w_m(x) <= exp(dist(x,S')) holds because S' lies in the core.
17. **Lemma 17. OK.** e^{-ell_m} with ell_m = R_m^{(1+beta)/2} beats r_{m+1}^{-2} = exp(C R_{m+1}^beta), because (1+beta)/2 > beta.
18. **(N1'), (N2'). OK.** The M^[q] live on disjoint rings. A change of V_i with i in B_q touches only ring q and the KAM corrections, which are summable.
19. **(J_m) => (J_{m+1}). OK.** I followed every term: Gam_m stays in the quadratic form; the new perturbation consists of T, Y and the sites |x| = R_m+1 and |x| = R_{m+1}; nothing old touches the new ring; Lam_m^+ lies in the new core, where the weight is 1.
20. **Prop. 18. OK (place 1).** Fix nu, k, the number of d, the site i, and all V_x with x != i. For each history with supp k in S_m the function d is defined on the set of the V_i that have this history and reach step nu, because V off S_m is then fixed. The diameter bound is used only inside one history. The sum over histories costs R_m^{kap_2+1}, the sum over k costs C_W, and e_m^{1/100} beats both. The localization of H_Sh does not depend on V_i. Total failure probability at most C L^{-2}.

### 10.4 End of the proof, density (places 7, 8)

21. **Convergence and equation. OK.** Lemma 5 is used with s = 2, sig = 1/4. (10.7) and (10.8) follow from Cauchy's estimate in the scaled variables. E_m -> 0 in l^2. For the limit t -> theta+t omega the differences |omega_j^(m)-omega_j| <= 10 e_m are uniform in j.
22. **Independence. OK.** For fixed k, |k.omega| >= e_m^{1/100}/W_k - 10|k|e_m > 0 for large m.
23. **Injectivity, lower bound. OK.** h_j^0 collects the other modes of the same ring. Its Lipschitz constant in the sup-distance is C|eps|^{1/2} sum_l e^{-6|l-j|}, so infinitely many angles do no harm. (9/10)(2/pi) = 0.57 > 1/100. The supremum need not be attained.
24. **(v) and (ii). OK.** r_m^{2/3} <= e_m^{1.2} and r_m^{4/3} <= e_m^{2.4}.
25. **Fubini, Borel-Cantelli over L = 2^n. OK.** S does not depend on tau, so T_V is a subset of [1,2]^S.
26. **Lemma 19. OK.** N* does not depend on V_j. In the resolvent identity |z'-j|+|y-j| > l/2, so N* applies to G(z',y), and |x-z|, |z'-y| >= l/2 give e^{-8l} against e^{-4l}. The changed value V_j' differs from V_j by at most h_m, and Lemma 13 (a) with A = 1/2 gives j in S. The events in one residue class modulo 2l_m+3 are independent. Hoeffding's inequality does not need equal probabilities.
27. **Order of the constants (place 9). OK.** eps_0 is used for Lemmas 3, 13, 14, (N1'), (N2') and the injectivity. None of these contains beta, p or lam. Then kap_2, kap_1, kap_0 (depending on d), then L_0. There is no circle.

## 4. Attempts to break it

| Attempt | What happens |
|---|---|
| No disorder (V = 0) in the shell | The weighted estimate of Prop. 15 must fail, and it does: for widths 4 to 16 the solution grows roughly like e^{width} (5.4) |
| Actions that do not decay, or decay like a power | This proof stops at (10.5): the strips must be much larger than log<j> |
| Two good sites with almost equal V_j, far apart | Allowed; k = e_j-e_l removes a small set of V_j |
| Near resonance with a near site | The site is bad and is not opened |
| All sites (full dimension) | Stops at the bad sites. The proof does not claim it |
| S' or S_m empty, d = 1 (rings with two components), lam = 0 | All steps stay true |
| Histories that are not intervals of V_i | This happens (up to 21 separate pieces in my examples), and the proof does not need intervals (5.3) |
| A set of k with large W_k supported near the origin at late stages | Covered by the exceptional factors in (10.5) |

The proof does not prove too much.

## 5. Computations (one core, scripts and outputs in `audit5d/`)

1. `lemma14.py`: rings with 54 to 474 sites (d = 1) and 168 to 468 sites (d = 2), eps from 1e-3 to 1e-5, up to 208 opened sites, V and V' different at up to 107 sites. Eigenvectors, orthogonality and the block form with the formula for M: errors 2e-15. The quotients in (a), (b), (10.2) are at most 1.3 and do not grow with |S'|.
2. `lemma12.py` (70 digits, four examples): Lemmas 11 and 12 with truncation, 2 to 5 sites. Unitarity and block form to 1e-69; |M_1|, |M_2| below e^{-3l}. The constants are not small: in the example with two sites the quotient for the tail of psi (weight e^{6|x-j|}) is 140, in the others at most 23. This is allowed, because the polynomial in (9.1) permits such constants.
3. `onevar.py`: one V_i moves through 250 or 500 points of [-1,1]. 9 to 21 histories (bound 102 or 402). For the 12 largest histories all pairs of these points were compared, for 40 or 60 random functions d: |d-d'| >= 0.976|V_i-V_i'| (needed 0.625).
4. `shell.py`: bootstrap with weight 1 on the core and exp(dist) on shells of width 4 to 80 (weights up to 5e34), M of size 1. The frequency is tuned so that the smallest divisor is at least gam and close to it; the quotients use the true smallest divisor. sup|g_w|gam^2 <= 0.34 and sup|b|gam^3 <= 1.4, without growth in the width. For shells of width 40 or more there are only 5 to 54 cases, and there b was tested with three sources per case instead of the exact norm. In the control case V = 0 there were only 2 cases of width 20 and none of width 40.
5. `paramsD.py`: all inequalities "for L >= L_0" in double logarithms, with C = 1e8, kap_0 = 1e6, d = 1, 2, 3, beta from 0.05 to 0.95, for m = 1 to 20 and a geometric grid up to 14000. For each beta there is a finite L_0, and everything stays true for the tested larger values (log L up to three times as large). For d = 1, log L_0 is 92 at beta = 1/2, 735 at 0.05 and 951 at 0.95. The critical condition is (10.5) for small beta and r_{m+1}^{-C} <= exp(ell_{m-1}/10) for beta >= 1/2.
6. `opennorm.py`: the norms of Lemma 16 with the true matrices Phi, U, for w = 1 and w = w_m. The exponents are 1.293, 0.627, 0.970, 1.313 up to a term const/log(1/r). At r = 1e-120 I measure 1.291, 0.622, 0.982 to 0.998, 1.336 to 1.367, and the differences decrease in this way.
7. `kamvec.py`, `kamvec_rest.py`: two consecutive KAM steps with three different strips, 3 angles, 3 normal sites, random sparse P of degree <= 3. No cut-off in k; Lie series up to the fourth bracket. |F| <= e^{0.9} and |P_+| <= e^{5/4} in both steps. The second step starts from the 700 largest of the 4153 to 7036 terms of the true P_+; the terms left out have norm below 5e-19 and change |P_++| by less than 1e-13, while the bound e_1^{5/4} is 4e-10 in that example (even smaller changes in the other two).
8. `density.py`: d = 1, V uniform on [-1,1], "good" in balls of radius l = 6, 12, 24, 40000 sites each. For eps <= 1e-4 at most one site was bad. So there the density is much closer to 1 than the bound 1 - C eps^{1/8} says. For larger eps the definition itself fails: at eps = 3e-4 and l = 24, 9 per cent of the sites are bad, at eps = 1e-3 it is 99.9 per cent. The reason is the decay rate 8 in the definition: for large l it needs about log(1/eps) - 1 > 8, that is eps < 1.2e-4.

These tests cannot reach the scales of the proof. They test identities, exponents and uniformity.

## 6. Literature

I repeated the searches of `AUDIT5.md` with other words (positive density, full dimension, hopping, Anderson, almost periodic; arXiv, Crossref, web). **I found no earlier or parallel result with infinitely many excited modes for the equation with hopping.** The open risk is the same as before: Section 4.2 of Froehlich, Spencer and Wayne (1986) must be read by a person.

Remark 4 of the text quotes three papers from memory. My check:

- **Poeschel, CMP 127 (1990), Section 3 (read).** The nearest-neighbour coupling must be O(|I|^lambda) with lambda > 1 ("unharmonic force"). A hopping term has lambda = 1, so it is the excluded borderline case. He says that Froehlich, Spencer and Wayne need "a very strong localization condition", actions about exp(-|i|^{d+delta}), and that Vittot and Bellissard found a similar result independently. His own tori have actions about exp(-|i|) or even exp(-log^gamma |i|), gamma > 1. So for random oscillators with an anharmonic short-range coupling and without hopping, tori of full dimension with **slower** decay than in Theorem D are known. This must be said.
- **Bourgain, J. Funct. Anal. 229 (2005).** I read the long abstract on the publisher's page (quotations in `audit5d/refs/`), not the article. It confirms: NLS on the circle, random Fourier multiplier, full dimension, explicit decay. arXiv:2607.10259 quotes from it the condition |<k,omega>| >= eta prod_j (1+k_j^2 j^4)^{-1} and actions I_n ~ exp(-|n|^{1/2}). So the credit for the products W_k is right. "Strips adapted to the actions" is an interpretation; "weights" is safer.
- **Not quoted in the text: Cong, Liu, Shi, Yuan, J. Differential Equations 264 (2018) 4504, and Cong, Math. Ann. 390 (2024) 671** (abstracts read, arXiv:1705.01658 and 2103.14777). Both concern tori of full dimension for the NLS on the circle with a convolution potential or multiplier, without hopping. By arXiv:2607.10259 the first paper has actions exp(-|n|^theta), 0 < theta < 1. This is the decay class of Theorem D. The second has the slower decay exp(-ln^sigma |n|), sigma > 2.

For eps = 0 in the present equation, Bourgain (2006, Theorem 1.1) already credits tori of full dimension to Froehlich, Spencer and Wayne. So without hopping both the full dimension and slower decay are known. The decay rate of Theorem D is not a record.

Further papers to quote: Cong, Liu, Zhang, Zhao, J. Stat. Phys. 193 (2026) 132 (full dimension for every fixed potential, short-range interactions; only the abstract and an appendix are public, no hopping visible); Bernier, Grebert, Robert, arXiv:2412.11845, and Bernier, Procesi, arXiv:2610.26044 (NLS on the circle, sites opened one after another; the second has full dimension); Dolgopyat, Fayad, Paradela, arXiv:2605.15928, and arXiv:2607.10259 (long range).

New here, as far as I can see: excited modes of positive density in the presence of hopping; the potentials at the sites as parameters for infinitely many modes at once, with a measure estimate in one variable and a count of histories; localization of the normal operator only in a thin shell.

## 7. Changes

**Required before publication (statement and positioning; the proof is not affected)**

1. If the paper says that Theorem D contains Theorem A, add the formula of 2.1 for U(theta)_j to the statement.
2. Put Bourgain's question of 2006 next to the theorem, with the words of 2.2: density close to 1, but not a full set of frequencies.
3. Correct Remark 4 as in Section 6. In particular say that without hopping full dimension and slower decay are known (Poeschel 1990; Cong 2024), and quote Cong, Liu, Shi, Yuan 2018.
4. "To our knowledge" instead of "first", until a person has read Section 4.2 of Froehlich, Spencer and Wayne.
5. State the limits next to the theorem: tiny eps_0, actions exp(-|j|^beta), sites that depend on V, existence only.

**Recommended (one line each)**

1. Lemma 13: write kap_2 > 14d+12, and h_m <= 1/2 (so that the rounded potential is bounded by V_*+1/2). The spectrum then stays in I, because q <= e^{-5} gives 2d|eps| <= 1/2.
2. Say that S depends on V, eps, L and beta, but not on tau, p, lam, and that L_0 -> infinity as beta -> 0 or beta -> 1.
3. For L = 2^n the rings with m >= 2 depend only on R_m. So two values of L give sets S that differ in finitely many sites. This is a nice remark and makes the theorem easier to read.
4. Prop. 15: add the list of divisors of item 12, and the remark that b = 0 is allowed.
5. Prop. 18: say explicitly that a history is in general not an interval of V_i and that only pairs of points of the same history are compared.
6. Lemma 16: the bound w(x_1)|U_{xx_1}| <= C w(x) e^{-|x-x_1|} follows from (10.2) and w(x_1) <= exp(dist(x_1,S')). Say so.
7. (iii): the bound |omega_j-V_j| <= |eps| needs 10 e_1 <= |eps|/2, so L_0 depends on eps. It is in the list of constants; repeat it there.

## 8. Public sentence that I accept

> For the random nonlinear Schroedinger equation on Z^d with small fixed hopping eps, almost every potential admits arbitrarily small solutions that are almost periodic in time and in which infinitely many localized modes are excited at the same time. The excited sites have density at least 1 - C|eps|^{1/8}, and the actions decay like exp(-|j|^beta), where beta in (0,1) can be chosen. The other modes are not excited, so Bourgain's question of 2006 about a full set of frequencies stays open.

It must be accompanied by: "The proof was written and checked by AI agents; no person has checked it. The hopping must be extremely small, and nothing is said about typical initial data."

I do not accept: "tori of full dimension", "almost full dimension" without the explanation of the density, "the first tori with a positive density of excited modes" (see Section 6), "nonlinear Anderson localization", or "answers Bourgain's question of 2006".

## 9. Limits of this audit

- One AI auditor, a little more than one hour, after a long audit of Sections 1 to 5 by the same auditor. A second, blind reading of Prop. 18 with Lemma 13 and of Lemma 14 is worthwhile. An error is most likely there or in (10.5).
- Constants were followed as powers. In `paramsD.py` they are replaced by 1e8.
- Bourgain 2005 (only the long abstract) and Froehlich, Spencer and Wayne 1986 (only the first two pages) were not read in full.

Finished at 16:11 UTC, 22 December 2026.
