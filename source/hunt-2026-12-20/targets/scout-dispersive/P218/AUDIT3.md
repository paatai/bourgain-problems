# P218, hostile audit of CONSTRUCTOR3.md (Theorem C)

22 December 2026, final version. AI audit of an AI-generated proof; no human referee has read either.
Audited version: `audit3/CONSTRUCTOR3_frozen.md`, sha256 `6f2e847149304452e6ca073054cbe3a53b0d31369344ab0ce3c5fae70571fb2f` (identical to CONSTRUCTOR3.md at the time of the audit). Line numbers refer to this file.
Not audited here: Theorem B (iii) of CONSTRUCTOR2.md (sha256 `85f58658...`; it has its own audit, AUDIT2.md). It is treated as a hypothesis. I checked only that (P4) follows from it.

**Verdict: VALID WITH MINOR FIXES, conditional on Theorem B (iii).** No step of the proof failed. All fixes concern the text around the theorem: what was known before, how the result is described, and what it depends on.

## 1. Claim as stated

Equation i u_t = Hu + lam|u|^{2p}u on Z^d, H = eps Delta + V with fixed eps, V_x independent with bounded densities of compact support. Assumption (L): almost surely simple pure point spectrum and E sum_n |psi_n(x)||psi_n(y)| <= C_L e^{-mu|x-y|}. Norm |||u|||_w = sum_n w(x_n)|<u,psi_n>|, x_n a centre of psi_n. Theorem C (lines 22-28), for almost every V and every p >= 1:

- (i) data of size delta in |||.|||_w stay of size 2 delta for |t| <= delta^{-M}, and sum_n w(x_n) ||q_n(t)|-|q_n(0)|| <= C delta^{2p+1};
- (ii) if sum_x e^{a'|x|}|u(0,x)| <= R_0 and |lam| <= lam_0, then sum_x e^{a|x|}|u(t,x)| <= C_* sum_x e^{a'|x|}|u(0,x)| for |t| <= |lam|^{-M};
- (iii) for every small localized initial value there is an almost-periodic U with U(0) = u(0) that solves the equation up to delta^N for all times and stays delta^N-close to u for |t| <= delta^{-M}.

## 2. Does it answer the question on the sheet?

| Sheet (`problems/p218-*/problem.tex`) | Theorem C |
| --- | --- |
| "Almost-periodic solutions for the nonlinear random Schrodinger equation; Diophantine properties of Anderson eigenvalues" | (iii): almost-periodic functions that solve the equation up to an error delta^N, not solutions |
| "In order to construct almost-periodic solutions, we will need more informations on the spectrum of the linear operator H = eps Delta + V." | uses such information (Theorem B (iii)), but only for a normal form of finite order, not for KAM |

**No.** An exact almost-periodic solution is not constructed, and the file says so (lines 7 and 148). Theorem C answers a weaker and different question (long times, approximate solutions). P218 stays open.

## 3. Step-by-step check

Every formula was recomputed independently, twice.

1. **(P1), (P2): OK.** At most c_d^{-1}(1+|y|)^{d+1} centres lie at y, since sum_n |psi_n(y)|^2 = 1. Summation over |y-x| <= j gives C(1+|x|)^{d+1}(1+j)^{2d+1}, which is better than claimed. Coinciding centres are allowed.
2. **(P3): OK, (L) is enough.** The expectation bound gives Q(x,y) <= C(1+|x|)^{d+1}(1+|y|)^{d+1}e^{-mu|x-y|} almost surely. Division by |psi_n(x_n)| costs (1+|x_n|)^{(d+1)/2}. With 1+|y| <= (1+|x_n|)(1+|y-x_n|) the exponent is (d+1)/2 + 2(d+1) = 5(d+1)/2 = A_0; the factor (1+|y-x_n|)^{d+1} is absorbed by mu_1 < mu. This holds for all mu_1 < mu at once and for every admissible choice of the centres.
3. **(P4) from Theorem B (iii): OK.** After cancellation there are m' <= 2r distinct indices with an integer vector k that is not zero because the multisets differ; |k| <= 2r and sum k_i = 0. Distinct indices have distinct eigenvalues by (P1). B (iii) with tau = m' > m'-1 holds for all tuples and all centres, with an exponent that depends only on m' and d. Repeated indices and n_1 = m_1 are covered (see 4.1). For given M and N only finitely many r are used (r = jp+1, j <= J), and only vectors k with sum k_i = 0.
4. **The good set: OK.** It is the intersection of (P1), (P3) and (P4) for r = 1, 2, ..., so it does not depend on p, lam, M, N, a, w or on the solution.
5. **Class (W): OK.** e^{a|x|} and (1+|x|)^s belong to it with the stated parameters.
6. **Lemma 1: OK.** dP/d(conj q_k) = lam sum_x |u|^{2p}u psi_k, so the factor 1/(p+1) is right. The coefficients are real and symmetric. S(y) >= diam(n,m), because every pair of centres has two terms in S(y). Exponent (2p+2)A_0 is right.
7. **Lemma 2: OK.** l_1 carries the weight and l_2 pays for (1+max|x|)^A and for the sum over k (another 2d+1). This needs two input factors, that is 2r-1 >= 3. It does not matter whether k, l_1, l_2 belong to conjugated variables, or whether l_1 and l_2 have the same centre. Real multilinearity is enough for the bound of DX_F.
8. **Lemma 3: OK.** Both sets contain x_k, so D <= D_1+D_2. m' and n'' are not empty because r, r' >= 2. The loss is an arbitrarily small part of b and 2d+1 in A.
9. **Lemma 4: OK.** {H_0, q_n qb_m} = i Om q_n qb_m with Om = sum E_n - sum E_m, and i Om (iG/Om) = -G. F is real because Om changes sign under n <-> m. Z contains exactly the monomials with {n} = {m}, so it is a real function of the |q_k|^2.
10. **(2.1): OK.** dK.X_F = {K,F} uses only that F is real. The component k of [X_F,X_G] is -i d/d(conj q_k){G,F}. The passage to infinitely many variables by truncation is right: all sums converge absolutely. X_{H_0} is bounded on l^1_w because |E_k| <= ||H||.
11. **(2.2), (2.3): OK.** d/dt Phi^{t*}X = Phi^{t*}[X_F,X] has the right sign for [X,Y] = DY.X - DX.Y. The Taylor remainder is right.
12. **Proposition 5: OK.** ad H_0 = Z_j - P_{j-1,j} removes P_{j-1,j}. The terms ad^i H_0 (i >= 2) have index ij >= 2j >= j+1. Everything of index > J, the integral remainders and Phi_j^* R_{j-1} have order 2(J+1)p+1. The number of steps and all losses in A depend only on J, p, d, so s_1 does too. The domains fit after the radius is reduced finitely often. The radius and the constants depend on w only through a, C_0, c_0 and s (used in S1 below).
13. **Section 4: OK.** 2(J+1)p+1-M >= 2p+1 is equivalent to 2Jp >= M. The sum over k of the supremum in time is bounded by the time integral of ||R||_w (Tonelli). The bootstrap closes; uniqueness in l^2 identifies the solution.
14. **Section 5: OK.** V is a uniform limit of trigonometric polynomials in l^1_w, so U = Phi(V) is almost periodic. The residual is -DPhi(V)R(V), for all times. U(0) = u(0) because V(0) = v(0). In the comparison the frequency difference is multiplied by |v_k(t)|, which gives sums as in Lemma 2; the exponent 2(J+1)p+1-2M is right. Om_k - E_k = O(delta^{2p}) uniformly in k is right.
15. **Section 6: OK.** The scaling, M_1 = 2p(M+1) and the quantifiers are right: C_* = 2C_1^2 depends only on V, a, a', and lam_0 carries the dependence on M, R_0 and p.
16. **Remarks (1)-(3): OK.** In (1) the powers s-A_0 and s+A_0+2d+1 are right.

## 4. Attempts to break the statement

1. **Resonances with n = m.** The terms P_{nn',nm'}|q_n|^2 q_{n'} conj(q_{m'}) with n' != m' are an effective hopping created by the non-linear term. Their divisor is E_{n'}-E_{m'}. They are covered by (P4) and are removed. No contradiction.
2. **Two separated bumps.** Covered: delta contains the weight of the distant bump.
3. **Data far from the origin.** This is the real limit of the theorem. The weight is centred at 0 and s_* grows with M, so data of amplitude delta' at the site y have delta about delta' w(y). I expect that some loss of this kind cannot be avoided in the second estimate of (i): by ergodicity there are, far away, near-resonant quadruples with arbitrarily small divisors. This is not a proof. Numerically (Section 5, item 5): at one of the worst of 20000 sites (|Om| = 3.0e-4) the sum of the changes of the |q_n| (without weight) is 1.1 to 1.2 times delta for delta = 0.2, 0.1, 0.05, while at a typical site it is 5.4 delta^3 for the same three values. The theorem is honest about this, because the weight is explicit. The paragraph "In words" is not (F2).
4. **p = 1, d = 1.** Tested numerically. No contradiction.
5. **Does the proof show too much?** For V = 0 or for periodic V assumption (L) fails; for V with two equal eigenvalue sums (P4) fails. The proof stops at the right place in both cases.
6. **Is (iii) cheap?** For N <= 2p the first property in (iii) already holds for U = e^{-itH}u(0). The content is N > 2p.

## 5. Computations (one core; floating point, so illustrations and tests, not proofs)

1. `code/check3_algebra.py` and `code/check3_simulation.py` rerun: output identical to the stored output.
2. `audit3/check_normal_form.py` (own check by a different method: coefficient tensors, numerically integrated flows with their derivatives, chains of 4 and 6 sites). Fitted exponents of ||R(v)||:

| p, J | predicted 2(J+1)p+1 | found (last two values of each run) |
| --- | --- | --- |
| 1, 1 (both signs of lam) | 5 | 5.00, 5.00; 5.00, 5.00 |
| 1, 2 (both signs of lam) | 7 | 7.00, 7.00; 7.01, 7.00 |
| 1, 3 | 9 | 8.81, 8.96 |
| 2, 1 | 9 | 8.99, 9.00 |

   The residual of U in (iii) has the same order at random times up to 10^6. Lemma 1, the homological equation and the reality of F hold up to 1e-14 to 1e-13.
3. `audit3/check_first_order_constant.py`: to first order an upper bound for the constant C is computable from V. For the three potentials of the author it is 12.8, 32.8 and 4.6; the observed ratios (at most 6.0, 10.5 and 2.5) are below.
4. `audit3/check_regime.py`: the couplings in the author's simulation (0.4 to 0.025) are larger than the smallest divisors that matter for his potentials (about 7e-5, 3e-5 and 5e-3). So it does not test the regime of the theorem. In that regime (two other potentials, five values of lam from 4e-3 to 1.25e-4 with a common final time T) the ratio is nearly independent of lam: at T = 4e6 it is 2.30 to 2.36 for the first (bound from item 3: 6.8) and 12.1 to 12.5 for the second (bound: 45.3). This is what Theorem C predicts. For larger lam (0.4 to 0.07) and times up to lam^{-4} the ratio stays below 14.5 for three potentials (`audit3/check_longer_times.py`).
5. `audit3/check_position.py`: constants at 20000 sites of one chain. The size of the first generating function near x has median 0.42, but its maximum over 0 <= x < R grows: 13.7, 50.1, 2681 for R = 100, 1000, 5000.

## 6. Literature (searches of 22 December 2026)

**Is Theorem C new?** I found no earlier theorem with fixed hopping, random potential and arbitrary powers of time. The following must be cited or cited differently.

- **Maryland model.** H. Cong, Y. Sun, Z. Zhang, J. Zhao, "Power law long time localization for nonlinear Maryland model", J. Differential Equations 490 (2027) 114957 (refereed; not accessible to me, not even the abstract). According to arXiv:2612.26818 it treats Z^d "exploiting the explicit diagonalization of the underlying linear Maryland operator", for "sufficiently localized initial data on arbitrarily long polynomial time scales". R. Cui, Z. Zhao, arXiv:2605.16624v1 (read; withdrawn with the comment "The result is covered by a submitted preprint (not on arXiv)", so cite the journal article), Theorem 1.1: hopping at most eps_0(M_*,gamma,tau,d), a bound that does not depend on the size of the data; weighted l^2 data; times eps^{-1}varepsilon^{-M_*}. This is the same type of theorem, with the same method (Birkhoff normal form in the eigenbasis), for a quasi-periodic potential. (X. Wu, Z. Zhang, DCDS 56 (2026) 476-500, d = 1, tangent potential, is not of this type: Theorem 1.1 has hopping and coupling both small.) So the statement in lines 7-8, that all earlier results on long times are in the atomic limit, is not correct as written.
- **Fishman-Krivolapov-Soffer.** 2008 (J. Stat. Phys. 131, 843-865; first two pages read): fixed hopping, d = 1, times of order beta^{-2}; formula (1.2) there is the question for all times. 2009 (Nonlinearity 22, 2861-2887): higher orders, "only partly rigorous", as the file says. 2012 (Nonlinearity 25; arXiv:1108.2956), Section 5.1, open problem (iv): "Can one prove the bound of the terms of the perturbation theory ...? In this theory it is difficult to control denominators of the form f_l = sum c_i E_i where E_i are the eigenvalues of the Anderson Hamiltonian". This is the older source of the question; problem (vi) there is "Are there KAM tori?".
- **Benettin-Froehlich-Giorgilli** (Comm. Math. Phys. 119 (1988) 95-108; read): the first theorem of this type. Oscillators with independent Gaussian frequencies, no harmonic coupling, data localized around an "(arbitrarily chosen) origin", times exp(c (ln 1/eps)^2/ln ln 1/eps), large probability. It does not contain Theorem C: after diagonalization of H the frequencies are not independent.
- **Bambusi-Grebert** (Duke Math. J. 135 (2006) 507-567; Definition 2.12 and Theorem 2.13 read): normal form with at most two large indices per monomial. In Theorem C, (P4) and localization play this role. The normal form part is standard; the new input is (P4).
- **Liu-Wang** (Comm. Math. Phys. 405 (2024) 272): fixed hopping, special quasi-periodic solutions. Must be named in Sections 0 and 7 (this is correction C1 in NOTE.md).
- **Wang-Zhang 2009, Cong-Shi-Zhang 2021, Cong-Shi-Wang 2025, arXiv:2612.26818, De Roeck-Huveneers-Prosniak 2025, Hu-Sun 2026:** described correctly; all quotations in the file are exact. Cong-Shi-Wu 2024: the publisher shows the first two pages; Theorem 1.1 there has eps_1+eps_2 small, as the file says.
- **A neighbour of P218 itself (not of Theorem C):** H. Cong, Z. Liu, Z. Zhang, J. Zhao, "The Existence of Full Dimensional KAM Tori for Infinite Dimensional Hamiltonian Systems Without External Parameters", J. Stat. Phys. 193 (2026) 132, doi 10.1007/s10955-026-03701-3. The publisher shows the first two pages. The Hamiltonian is H = sum v_j I_j + sum I_j^2 + P(I,theta), P of short range and small in a weighted norm, "without any assumptions on the potential V"; tori with I_j ~ e^{-ln^sigma|j|}. This cannot include the hopping eps Delta of fixed size: V = 0 is allowed, and there the hopping would change the small actions I_j far away by a relative amount of order one. So, as far as the first two pages show, it does not answer P218. It should be cited on the sheet as related.

## 7. Required fixes

- **F1 (dependence).** Say in Section 0 that Theorem C is conditional on Theorem B (iii) until AUDIT2.md is positive. Better: state it as a deterministic theorem ("let V satisfy (P1)-(P4)") plus the statement that almost every V does. State the localized regime: d = 1 every eps != 0; d >= 2 small fixed eps.
- **F2 (lines 30-31, "In words").** Replace by: "At fixed hopping in the localized regime, for almost every potential: data that are exponentially localized around the origin stay localized for times |lam|^{-M}, if |lam| is small enough. The threshold depends on V, M, and the size and position of the data." The present text suggests "for every M" at fixed lam, and "all localized solutions of small size" hides the weight centred at 0.
- **F3 (lines 7-8 and Section 7).** Restrict the sentence to random potentials and add the Maryland result (J. Differential Equations 490; open it before citing it), Fishman-Krivolapov-Soffer 2008 and 2009 (fixed hopping; the second conditional) and Liu-Wang. The remark that Cong-Shi-Wu could not be opened can be replaced by their Theorem 1.1.
- **F4 (line 147).** Replace "it answers the problem quoted in Section 0 on power-law time scales" by the words in Section 8.
- **F5 (Section 0).** Cite Fishman-Krivolapov-Soffer 2012, open problem (iv).
- **F6 (lines 28, 30, 147).** "Infinitely many frequencies": rational independence of the Om_k is not shown. Write "possibly infinitely many". Say that the content of (iii) is N > 2p.
- **F7 (ii).** Write lam_0 = lam_0(V,p,M,R_0,a,a').
- **F8 (cosmetic).** (P2) holds with d+1 in the first exponent. In Section 5 the telescoping gives 2(r-1) products, not r-1. Say in Section 8 that the couplings of the simulation are not in the regime of the theorem. s_* is not explicit and very large.
- **F9 (Section 7).** Cite Benettin-Froehlich-Giorgilli 1988 and Bambusi-Grebert 2006.

**Optional strengthening S1.** The constants in (i) depend on w only through a, C_0, c_0, s. The weights w_y(x) = e^{a|x-y|}(1+|x|)^s satisfy (W), with a slightly larger a, uniformly in y. So the same proof gives (ii) for data localized around ANY site y, for all y at once, if |lam| <= lam_0(1+|y|)^{-sigma} and C_* is replaced by C(1+|y|)^B, where sigma and B depend only on M, p, d. This would make the position dependence explicit, and polynomial instead of exponential.

## 8. What may be said about arXiv:2612.26818

Accepted: "For strongly localized data this gives long-time localization beyond the atomic limit on every power-law time scale |lam|^{-M}. This is a partial answer to a problem named in Section 1.3 of arXiv:2612.26818; times of order |lam|^{-2} were reached by Fishman, Krivolapov and Soffer in 2008."
Not accepted: "solves", "settles", or "answers" without these restrictions. Their own theorem at small hopping (d = 1) holds for all data with ||q(0)||_{H_1} <= 1, reaches times beyond every power, and has an explicit probability. Theorem C needs much stronger localization of the data, reaches only power-law times, and has constants that depend on V in an uncontrolled way. The authors say that they "intend to investigate" the problem, so a dated comparison is needed at the time of any publication.

## 9. Label advice

- P218 stays **OPEN**. No green, no yellow.
- Is it partial progress on the sheet's question? Only in a weak sense: it gives approximate almost-periodic solutions to every finite order, and it shows what the new information on the spectrum is good for. It is not a step of a construction of exact solutions. My advice: list it as a **related result** under the question, with the words "approximate almost-periodic solutions; exact ones are not obtained", and only after AUDIT2.md accepts Theorem B (iii). If a half disk is shown for P218, it should rest on the Diophantine part (CONSTRUCTOR.md, CONSTRUCTOR2.md), not on Theorem C alone.
- If Theorem B (iii) fails, Theorem C survives only as "(P4) implies ...".

## 10. Accepted public sentence (58 words)

"For almost every random potential in the localized regime and at fixed hopping, solutions of the discrete nonlinear Schrödinger equation with exponentially localized data stay localized for times |λ|^{-M}, for every M, if the coupling λ is small enough depending on the potential, the data and M; exact almost-periodic solutions are not obtained (AI-generated and AI-checked, not refereed)."

Use it only after AUDIT2.md has accepted Theorem B (iii): the sentence is unconditional.

## 11. Verdict

**VALID WITH MINOR FIXES (F1-F9), conditional on Theorem B (iii) of CONSTRUCTOR2.md.** The three most serious points, none of them mathematical: F3 (the statement about earlier results is not correct as written); F4 with F1 ("answers the problem" claims too much, and the theorem depends on one that is still being audited); F2 (the description hides the dependence on M and on the position of the data).

## 12. What I could not check

- Theorem B (iii) and the exact places in the literature for (L): left to AUDIT2.md.
- Closed or not reachable from here: Cong-Sun-Zhang-Zhao (JDE 2027; not even the abstract), Cong-Cui-Shi-Zhang (J. Math. Phys. 67 (2026) 012701). Only the first two pages: Cong-Shi-Wu 2024, Fishman-Krivolapov-Soffer 2008, J. Stat. Phys. 193, 132.
- A negative literature search does not prove novelty.
