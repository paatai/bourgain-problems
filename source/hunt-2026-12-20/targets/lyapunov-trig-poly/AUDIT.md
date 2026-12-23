# P334: hostile audit (Lyapunov exponents of trigonometric polynomials, models (1.1) and (1.2))

Hostile referee, working alone, 22 December 2026. This report is AI-generated, and so are the audited texts. No human has checked them.

**Verdicts**

| Text | Verdict |
|---|---|
| CONSTRUCTOR.md (model (1.1), x -> Kx) | VALID WITH MINOR FIXES (list in Section 10) |
| TORAL_EXAMPLE.md (model (1.2), every hyperbolic A in SL_2(Z)) | VALID; "To check", item 2, must be corrected (text in 9.1) |
| TORAL_REMARK_ODD_TRACE.md | VALID |
| papers/p334-lyapunov-exponent-trigonometric-polynomials.tex, versions of 09:23:35 and 10:04:44 UTC (comparison only) | same theorems and proofs; no error in the proofs; one sentence in its Section 1.2 is not exact; small corrections in 9.3 |
| **the same paper, final version (17 pages, sha256 968b4d1d...)** | **VALID, no required fix; see the addendum** |
| **combined version with Theorem 3 (34 pages, sha256 0ca9d6c5...), comparison with its two sources only** | **merger CORRECT; four required fixes in the abstract and the introduction, none in a theorem or a proof. The proof of Theorem 3 was not checked here. See "Combined version" at the end of this file** |

I found no gap and no error in the proofs of Theorems 1 and 2 (the proof of Theorem 3 of the combined version was not my task). The objections concern the scope of the result, the missing constants, credit, and some side remarks.

The audited versions are listed in Section 12. TORAL_EXAMPLE.md was changed at 09:13:54 UTC, during the audit (new literature text in "To check", item 2). I read and checked the new file again completely. The paper was replaced at 10:04:44 UTC. I read both versions completely (9.3).

## 1. Claim as stated

**Claim 1 (CONSTRUCTOR.md).** K >= 2 is an integer, f a non-constant real trigonometric polynomial (coupling included), A_E(x) = [[E - f(x), -1], [1, 0]] over x -> Kx on the circle with Lebesgue measure, L(E) = lim (1/n) int log ||A_E(K^{n-1}x)...A_E(x)|| dx.

1. L(E) > 0 for every real E.
2. inf over real E of L(E) is > 0. If F is a compact set of non-constant real trigonometric polynomials of degree <= D, then inf { L_f(E) : f in F, E in R } > 0. So for fixed f and lambda_1 > 0 the exponent of lambda f is bounded below by a positive constant, uniformly in E and |lambda| >= lambda_1.

**Claim 2 (TORAL_EXAMPLE.md).** For every hyperbolic A in SL_2(Z) with trace t and every nonzero w in Z^2, with theta_n = 2 pi w A^n x, the function

    a(x) = U_{t-2}(cos((theta_0+theta_1)/2)) U_t(cos((theta_0-theta_1)/2)) - 1

is a non-constant real trigonometric polynomial on T^2, u_n = cos theta_n - cos theta_{n+1} solves u_{n+1} + u_{n-1} = a(A^n x) u_n, and L(0) = 0 for the potentials a(A^n x) and -a(A^n x).

**Claim 3 (TORAL_REMARK_ODD_TRACE.md).** For odd trace there is a second family, with u_n = sin(pi p_n) sin(pi q_n), p_n = w A^n x, q_n = p_{n+1} - p_{n-1}.

## 2. Does it answer the sheet's question?

| | Sheet and source | Claim 1 |
|---|---|---|
| Model | Source, Section 1: (1.1) V_x(j) = lambda f(K^j x), K >= 2; (1.2) V_x(j) = lambda f(A^j x), A in SL_2(Z) hyperbolic | only (1.1), but every K >= 2 |
| Functions | Source: "f is a non-constant function that we assume at least C^1". Sheet: "for specific f, e.g. f = cos 2 pi x over the doubling map" | every non-constant real trigonometric polynomial |
| Coupling | Source: the known methods "do not cover intermediate ranges of lambda". Sheet: open for 0 < \|lambda\| < 0.1125 and for other f | every lambda != 0, uniform for \|lambda\| >= lambda_1 |
| Energies | Sheet: "positivity at every energy (uniform positivity)" | every real E, and the infimum over E is positive |
| Method | Sheet: "The source suggests a numerically verifiable finite-scale condition" | not used; no computer, no constants |

**Settled.** What the sheet lists under "What remains" is proved for model (1.1) and all trigonometric polynomials. This includes the example named there (cosine, doubling map) at every lambda != 0. So the range 0 < |lambda| < 0.1125 left by our computer-assisted theorem is closed, but without explicit constants. Trigonometric polynomials are also the class that the source names for large coupling.

**Not settled, or false.**

- *General f in model (1.1).* The statement is false: Bjerkloev's function f = exp(phi(Kx)) + exp(-phi(x)), int phi = 0, has L(0) = 0, and f is entire if phi is a trigonometric polynomial. Which f have exceptional energies is open.
- *Model (1.2).* Positivity at every energy is false already for trigonometric polynomials (Claim 2). For which f and lambda it holds is open.
- *Constants.* The proof is by compactness. No lower bound that is uniform in the degree is possible: the Fourier partial sums of Bjerkloev's function are bounded in every C^r norm and stay away from the constants, but they converge uniformly and L is upper semicontinuous, so their exponents at E = 0 tend to 0 (numerically 0.195 for degree 4, 0.071 for degree 12, 0.031 for degree 24). So "compact set of degree <= D" in part 2 cannot be replaced by "bounded set that stays away from the constants". If "compact" is meant in the sup norm, the bound on the degree is not needed (9.3, item 1).
- *Anderson localization and Hoelder continuity of the density of states.* CONSTRUCTOR.md rightly makes no claim.

The source contains no numbered conjecture. "Solved" can only refer to the wording of the sheet.

## 3. Step-by-step check of CONSTRUCTOR.md

Every formula was derived again by hand, in several passes.

**Section 1**

1. *Notation.* OK. K x_{-n} = x_{-n+1} + omega_n, G_n(x) = M_n(x_{-n}) on [0,1), S preserves Leb x P and is the two-sided Bernoulli shift in base-K digits, That = S^{-1}.
2. *Consequence for |lambda| >= lambda_1.* OK. Herman's argument gives L >= log|lambda c_d| for every E, so only a compact range of lambda is left for part 2.

**Section 2, Lemma 1**

3. *(i), constants.* OK. R_i = 0 or infinity force a = 0. Other constants have order 0 at q = 0, which (ii) excludes, since the order must be D or -D/K.
4. *(ii), orders at 0 and infinity.* OK. All three cases re-derived. The argument at infinity is the same, because ord_inf R(q^K) = K ord_inf R and ord_inf a = -D.
5. *(iii), zeros and poles.* OK. N_1 = K P_2 holds with multiplicity because q -> q^K is unramified on C*. By (K-1)(P_1+P_2) = -2(m+m') the cases m = m' = D and {m, m'} = {D, -D/K} are impossible. So m = m' = -e with e = D/K, P_1 = P_2 = P, (K-1)P = 2e, P >= 1.
6. *(iv), formula and (2.2).* OK. At infinity the formula gives order -(KP - e - P) = -e, which agrees with (iii).
7. *(v), descent.* OK. V_2 divides V_{1,s} because V_2(0) != 0, and deg V_{1,s} <= P/K < P. What is passed on in each step is only this: (2.2) holds with monic V_i of the same degree P >= 1, V_i(0) != 0, e >= 1, a any Laurent polynomial. **The descent needs neither (K-1)P = 2e nor the extreme exponents of a.** These are used only in (iii), to get m = m' = -e and P >= 1. Each step divides e and P by K. The proof works over every field whose characteristic does not divide K, so the lemma can be tested over finite fields (Section 5).
8. *Remark after the lemma.* OK. a = c q^{Km} + c^{-1} q^{-m} has the solution R = c q^m.

**Section 3, Proposition 2**

9. *Lift and growth.* OK. W is holomorphic without zeros, [W] = Z_i (index mod 2 correct), and |log|W|| <= C_1 K^n on |x| <= K^n, since the sum of |Im(x/K^l)| over l >= 1 is at most K^n/(K-1).
10. *Jensen at the base point 0.* OK. h(0) = 0 only if c = Z_i(0), and only this value is excluded. A pole of Z_i at 0 does no harm, because W is vector valued. C(c) does not depend on n.
11. *Counting and Picard.* OK. N solutions that are different mod 2 give at least N(K^n/2 - C(N)) solutions in |x| <= K^n/2, so N <= 4C_1/log 2. Picard's theorem for maps into P^1 allows two exceptional values. Here all values but one are taken only finitely often. So 0 and infinity are not essential singularities.
12. *Reduction to Lemma 1.* OK. In p = e(x/2) the Laurent polynomial is a(p^2) with extreme exponents -2d and 2d, so D = 2d.

**Section 4, L(E) = 0 is impossible**

13. *4.1.* OK. The point 0 is not random, but 0_{-n} and x_{-n} lie in the same interval of length K^{-n}, so log||G_n(0)|| <= sum_{l<=n} phi(x_{-l}) + C for every x in [0,1). Birkhoff and Fubini give ||G_n(0)|| <= K^{n/8} for a.e. omega and large n. The correction terms are O_R(K^{-n+n/4}), also for complex x, locally uniformly.
14. *4.2.* OK. The averages lie in the unit ball of the dual of the separable space L^1(Xhat; C(P^1(R))), so a subsequence converges against all test functions that are measurable in (x,omega) and continuous in v. The limit is invariant and has the marginal Leb x P.
15. *4.3.* OK. For g in SL_2(R) the Jacobian on P^1(R) at a unit vector v is |gv|^{-2}, so the density of A(x)_* m_x^{(j)} at A(x)v is phi_j e^{2 sigma}. The sign is right. J(m^{(j)}) = I_j + 2 int sigma dm^{(j)} - I_{j+1}, I_0 = 0, I_n >= 0. The maps m -> m' and m -> m'' are affine and weakly continuous, and relative entropy is jointly convex and lower semicontinuous. So J(m) = 0. This is the one-sided form of Ledrappier's theorem, with a complete proof.
16. *4.4.* OK. shift^n(omega) is independent of (x, omega_1, ..., omega_n), and x_{-n} depends only on these. Then martingale convergence.
17. *4.5.* OK. The test function is bounded, measurable in (x,omega), continuous in v. H(x)^{-1} G_j(x) G_j(0)^{-1} -> I uniformly for x in [0,1] for a.e. omega, and dominated convergence in omega suffices. It should be said that H^omega(x) is jointly measurable (it is a limit of functions that are continuous in x and depend on finitely many omega_i).
18. *4.6, case 1.* OK. If mu is not (delta + delta')/2, there is at most one atom of mass >= 1/2. An atom of mass exactly 1/2 with a different rest is included here. Barycenter and atom are equivariant under SL_2(R), and H is real on R. Z is meromorphic (or constant infinity, which Proposition 2 allows). Comparing j = 0 and j = 1 gives period 1. This needs K >= 2.
19. *4.6, case 2.* OK. One matching holds on a set of positive measure, hence everywhere. tau^2 = 1 gives period 2. The identity and the transposition both lead to Proposition 2.

**Section 5, L(E_n) -> 0 is impossible**

20. *5.1.* OK. The cone |v_1| >= |v_2| gives L >= log 2 if |E - f| >= 3, so the energies are bounded. The limit f_0 is in F, so it is not constant. Its degree may be smaller than the degrees of the f_n, which does no harm.
21. *5.2.* OK. The stable line of the non-invertible system depends on x only and is measurable. int sigma_n dm_n = -L_n. The relation A(x)_* m_x = m_{Kx} is written with continuous test functions, so it passes to the limit.
22. *5.3.* OK. mhat = m_x is Fhat-invariant and is carried by E^u and E^s (Poincare recurrence). alpha is constant by ergodicity, and 0 = (2 alpha - 1)L_0 gives alpha = 1/2. m_x and E^s(x) do not depend on omega, so neither does E^u.
23. *Lemma 3, the numbers Q_j.* OK. Q_{j-1} c_j^{-2} <= kappa Q_j, Q_j <= C e^{4 eps j} and Q_j <= Q*(y_j) < infinity are all re-derived.
24. *Lemma 3, frames and discs.* OK. With eta = eta(Lambda, kappa) <= 1 and j large the denominator is at least kappa^{1/4} c_j in modulus, and U_j is mapped into kappa^{1/2} U_{j-1}. The inclusion kappa^{1/2}U -> U contracts the hyperbolic metric by kappa^{1/2}. So w_j(x) exists and is holomorphic, and Z does not depend on j or R.
25. *Lemma 3, Z = zeta a.e.* OK. y_n is uniformly distributed, translations are continuous in measure, and Q_n is bounded in probability. So the probabilities of the good events tend to the full value, and their limsup has full measure. Fubini over (s, x_0, omega) is used correctly.
26. *Lemma 3, equations.* OK. As in 4.6.

**Sections 6 to 8 (remarks, not part of the proof)**

27. *6, item 1 (numerics).* OK, reproduced (Section 5).
28. *6, item 2, "Where f real is used: only in the equality of the extreme exponents in Lemma 1".* **ERROR in a side remark.** Real f is also used in all of Section 4 (theta and P^1(R), the entropy formula, the barycenter in the upper half-plane) and in 5.2 and 5.3. No effect on the proof.
29. *6, item 3 (entire f).* OK. The exact form is Remark 16 of the paper.
30. *7.* The statement "if L = 0, every invariant measure is s- and u-invariant" is Proposition 4.8 of the printed version of Avila-Damanik-Zhang (4.7 in arXiv v1). Proposition 4.5 (4.4 in arXiv v1), which is cited, is Ledrappier's theorem for sigma-algebras. The numbers for Viana-Yang are correct. The quotation from Zhang agrees word for word with the printed version (arXiv v1 is worded a little differently).
31. *8, first item.* "The argument gives a rational section in two variables" is not proved anywhere, and by TORAL_EXAMPLE.md the two-variable analogue of Lemma 1 is false. **This item must be replaced.**

## 4. Does the argument prove too much?

| Case with L(E) = 0 | Step that fails |
|---|---|
| Bjerkloev, f = exp(phi(Kx)) + exp(-phi(x)), phi a trigonometric polynomial with mean 0 | All of Section 4 works and gives Z = -e^phi, entire with period 1. The growth bound in Proposition 2 fails, because log\|\|A(y)\|\| is not O(\|Im y\|). |
| The same with phi only bounded and measurable | 4.1 (A is not continuous) |
| Step functions over the doubling map with an exceptional energy (Shamis, arXiv:2610.35583, Prop. 1.6; Damanik-Gorodetski-Kleptsyn, arXiv:2504.08153, Section 6) | 4.1, "H is entire" |
| f constant, \|E - f\| <= 2 | Lemma 1 (D = 0); constant sections exist |
| K = 1 | 4.1 (no contraction of x_{-n}), ergodicity, comparison of j = 0 and j = 1 |
| Complex f with E - f = c e(Kmx) + c^{-1} e(-mx), \|c\| = 1 | Lemma 1 (exponents not symmetric), and Section 4, which needs SL_2(R) |
| Toral automorphisms (Claim 2) | the base is invertible, so "depends on x only" says nothing; and the analogue of Lemma 1 is false |

In each case the argument stops where it has to stop.

## 5. Computations

Programs and outputs are in `audit/` (one thread, short runs, no rigour for the exponents).

**Scripts of the authors.** `lyap.py`, `crit.c`, `toral_example_*.py` and `toral_remark_odd_trace.py` were run again. All numbers agree with the texts within the statistical errors.

**Lemma 1, exhaustive search over finite fields** (`lemma1_bruteforce.py`). I tested all pairs R_1, R_2 of rational functions of degree <= n over F_p for (2.1) with a Laurent polynomial a, for (p, K, n) = (3,2,5), (5,2,3), (7,2,2), (11,2,2), (2,3,8), (5,3,3), (7,3,2), (3,4,4), (2,5,6), (3,5,4). The only solutions are constants (then a is constant) and R_1 = R_2 = c q^m with a = c q^{Km} + c^{-1} q^{-m}. None has symmetric extreme exponents. So the known non-real solution is the only obstruction seen when the symmetry is dropped.

**Lemma 1 in characteristic 0** (`lemma1_groebner.py`). The ideal of system (2.2) over Q is (1), so there is no solution over C, for

- K = 2: (e,P) = (1,1), (1,2), (1,3), (2,1), (2,2), (2,3), (2,4), (3,2), (3,4), (3,6), (4,8);
- K = 3: (1,1), (2,1), (2,2), (3,1), (3,2), (3,3), (4,4);
- K = 4: (1,1), (3,2); K = 5: (2,1).

The case K = 3, (6,6) did not finish in 60 s. If V_i(0) = 0 is allowed, solutions appear, as they should.

**Exponents for x -> Kx** (`lyap_audit.c`: forward orbit with exact digits, independent of the authors' programs). Minimum over E from a full scan, then a finer grid:

| K, f | min L | at E |
|---|---|---|
| 2, 0.1 cos 2 pi x | 0.000569 | 0.00 |
| 2, 0.5 cos 2 pi x | 0.01357 | -0.04 |
| 2, cos 2 pi x | 0.04727 | 0.86 |
| 3, 0.1 cos 2 pi x | 0.000568 | 0.00 |
| 3, cos 2 pi x | 0.06449 | 0.11 |
| 2, cos 2 pi x + cos 4 pi x | 0.02397 | 0.14 |
| 2, 0.5 (cos 2 pi x + cos 4 pi x) | 0.000190 | -0.22 |
| 2, 0.3 (cos 2 pi x + cos 4 pi x) | 6.6e-6 | -0.15 |
| 2, 0.2 (cos 2 pi x + cos 4 pi x) | 5.2e-7 (+- 0.3e-7) | -0.10 |
| 3, 0.5 (cos 2 pi x + cos 6 pi x) | 0.00128 | 0.00 |
| 2, 0.5 (cos 2 pi x - cos 4 pi x) | 0.02477 | 0.03 |
| 2, 0.05 cos 2 pi x + cos 4 pi x | 0.04348 | 0.85 |
| 2, 0.05 cos 2 pi x + 0.7 cos 4 pi x + 0.7 cos 8 pi x | 0.00238 | -0.22 |

L is unchanged under f -> f(Kx), as it must be. More cases are in `numerics.out`.

In the family lambda (cos 2 pi x + cos 4 pi x), K = 2, the minimum is 0.008 to 0.010 times lambda^6 for 0.2 <= lambda <= 0.4, near E = -lambda/2: **positive, but far below the usual order lambda^2**. The second-order coefficient of L vanishes at E = 0 for this f. I scanned three other sums for which it vanishes somewhere, with g = cos 2 pi x and K = 2: lambda (g + g(2x) + g(4x)) (at E = +-1), lambda (g + g(4x)) (at E = +-sqrt 2), lambda (g + 2g(2x) + g(4x)) (at E = 0). Their minima are about 0.06, 0.12 and 0.13 times lambda^4 for small lambda. Again no zero.

**Search for a counterexample** (`search_small.py`). Minimising L over E and over all f of degree <= d with int f^2 = 1 gave, for K = 2, 0.0856 (d = 1), 0.0083 (d = 2), 0.0049 (d = 3), 0.0047 (d = 4), and for K = 3, 0.1034 (d = 1), 0.0134 (d = 3). The minimisers are close to c_1 g + c_2 g(Kx) with a cosine g. No sign of a zero.

**Controls with L = 0.** The step function gives 0.0000000 +- 0.0000001. Bjerkloev's example gives 0.026 in double precision at E = 0. This is rounding: with 53, 64 and 113 bits I get 0.0264, 0.0219, 0.0123, that is 0.97/log(2^bits), and L(E) is about 1/log(1/|E|) near 0. **So a double-precision value of about 0.02 at a single energy proves nothing.** A zero of this kind shows up as a broad logarithmic dip in the energy, and no such dip appears in the scans above.

## 6. Literature check

"Read" means that I opened the text at the cited place.

**What was known for model (1.1)**

- *Large |lambda|, f a trigonometric polynomial.* Herman 1983 (not opened; read in the source, Section 1; in Zhang, arXiv v1, Appendix B; and in Damanik's survey 2007, Section 4, which credits Bjerkloev for the remark on the doubling map).
- *Small lambda.* Chulaevsky and Spencer 1995 (not opened; described in Bjerkloev 2020, Section 1, Krueger, arXiv:0905.1791, Theorem 2.1, and Damanik-Killip) treat energies away from 0 and +-2. **Sadel and Schulz-Baldes**, Adv. Theor. Math. Phys. 12 (2008), 1377-1399 (read), Theorem 1, add formulas near E = 0 and E = +-2. The leading term at E = 2 cos k is lambda^2 D_V(2k)/(8 sin^2 k), where D_V is the spectral density of the potential (they print D_V(k), arXiv version; the argument must be 2k: at E = 0 their Theorem 1 has D_V(pi), and for 0.1(cos 2 pi x + cos 4 pi x), K = 2, E = 1, I find L = 0.00080, against 0.00083 with 2k and 0.0025 with k). They write: "Under adequate hypothesis, this shows that the Lyapunov exponent is positive on the whole spectrum". The hypothesis is that D_V is positive. Part of the argument is only indicated ("We do not provide the detailed argument here, but do claim to have presented all the essential ingredients"), and the sign of one integral is checked only numerically. **For the cosine D_V = 1/2 everywhere, so for small lambda positivity at every energy was essentially known.** Where D_V vanishes these results give nothing: for K = 2 this happens at E = 0 for cos 2 pi x + cos 4 pi x and at E = +-1 for cos 2 pi x + cos 4 pi x + cos 8 pi x. There, as far as I can see, Claim 1 is new also for small lambda. CONSTRUCTOR.md does not mention these two papers. The project's paper (9.3) does.
- *Every lambda, almost every E, f bounded and measurable.* Damanik and Killip 2005, Theorem 1 (read). They write: "it is expected that gamma(E) is strictly positive for every energy E" and "such a result is currently out of reach".
- *Every lambda, all E off a discrete set, f Hoelder.* Avila, Damanik, Zhang, Invent. Math. 231 (2023), Theorem 7.1 and Corollary 7.2 (read, arXiv v1 and printed text). The zero set is finite for small sup norm and empty for residual f, and inf_E L(E) > 0 for an open and dense set of f with small sup norm. Section 1.1 asks: "How large is Z_f? In particular, when is it discrete, finite, or even empty?" There is nothing for a given f at every energy. Part II (arXiv:2402.00215, read) proves localization for small norm or locally constant f.
- *K large.* Theorem 1 of the source (K depending on f and lambda). Bjerkloev, Comm. Math. Phys. 379 (2020), Theorem 1 (read), needs lambda >= lambda_0(f) and K >= lambda^3.
- *Monotone f, large lambda.* Zhang, Comm. Math. Phys. 405 (2024), article 231 (read).
- Bjerkloev and Rajasekar, Dyn. Syst. 40, 56-70 (online 2024), remark after Theorem 1.1 (read): uniform bounds inf L > 0 "do not seem to be known for many classes of v". For fixed K they name trigonometric polynomials as "a natural beginning", because Herman's method applies to them for large lambda.

**Is a special case of the theorem known?** Only these: large lambda; small lambda for f with positive spectral density (essentially); K large depending on f and lambda; and our own computer-assisted theorem. I found no paper with positivity at every energy for one trigonometric polynomial at all couplings. I checked the works that cite the source, Avila-Damanik-Zhang I, Bjerkloev 2006 and 2020, Zhang, Viana-Yang and Damanik-Killip (OpenAlex lists), and searched arXiv and the web for "trigonometric polynomial", "cosine", "doubling map", "every energy", "uniform positivity", "all couplings". Read for this question, with no case of the theorem: Chiem (arXiv:2502.18628, 2606.10033), Li-Wang-Zhang (2608.22626), Peng-Wang-Piao (2604.02839), Shamis (2610.35583), Damanik-Gorodetski-Kleptsyn (2504.08153), Metzger (thesis 2017, Chapter 3). The search was not exhaustive.

**What is new in the proof.** Sections 4.2-4.5 and 5.2-5.3 are known theory with short proofs (Ledrappier; Bonatti, Gomez-Mont, Viana; Avila, Viana; Avila, Damanik, Zhang; and Viana, Yang, arXiv:1612.09361, Corollary 3.4, Proposition 4.1, Lemma 4.2, Theorem 6.1, read). I found no source for the entire extension of the section, its rationality, and Lemma 1.

**Not opened:** Chulaevsky-Spencer 1995, Bourgain-Schlag 2000, Bjerkloev GAFA 16 (2006), Herman 1983, Douady-Earle 1986, the originals of Ledrappier and Bonatti-Gomez-Mont-Viana, and the appendix with open problems in Damanik-Fillman, volume II.

## 7. The toral example (TORAL_EXAMPLE.md)

**7.1 Does the source's model (1.2) allow it?** OK. (1.2) is "V_x(j) = lambda f(A^j x), x in T^2, A in SL_2(Z) hyperbolic" with f non-constant and at least C^1 and lambda real. Here f = a, lambda = +-1. For the cat map one can take f = cos 2 pi x_1 + cos 2 pi x_2 + cos 2 pi(2x_1+x_2) + cos 2 pi(3x_1+2x_2), lambda = 2, E = 1.

**7.2 Steps**

1. *Recurrence theta_{n+1} + theta_{n-1} = t theta_n.* OK (Cayley-Hamilton, det A = 1).
2. *theta_2 + theta_{-1} = (t-1)(theta_0+theta_1), theta_2 - theta_{-1} = (t+1)(theta_1-theta_0).* OK, both signs.
3. *cos p - cos q = 2 sin((q+p)/2) sin((q-p)/2).* OK, and used correctly twice.
4. *u_1 + u_{-1} = (cos theta_{-1} - cos theta_2) - u_0 = (U_{t-2} U_t - 1) u_0.* OK. The division by sin s sin d is harmless for an identity between trigonometric polynomials.
5. *Negative trace, odd or even.* OK. U_{-m-2} = -U_m, and the degrees of U_{t-2} and U_t are |t-1|-1 >= 1 and |t+1|-1 >= 1 for |t| >= 3. For t <= -3 the two signs cancel in the product.
6. *a is a function on T^2.* OK. The exponents j of s and k of d both have the parity of t, so js + kd has integer coefficients in theta_0, theta_1.
7. *a is real and not constant.* OK. w and wA are independent because the eigenvalues of A are irrational (t^2 - 4 is not a square), so s and d are independent variables. a(0) = t^2 - 2.
8. *L(0) = 0.* OK. M_n(x)W(x) = W(A^n x), and W is bounded and nonzero a.e. If L > 0, Oseledets' theorem gives |M_n(x)v| -> 0 or infinity for every v != 0, so W(A^n x) -> 0 a.e. This contradicts Poincare recurrence for the sets {|W| > 1/k}.
9. *Both signs of the potential.* OK, by u_n -> (-1)^n u_n.
10. *Cat map formula, V = 2f, E = 1.* OK.
11. *Even trace, u_n = sin theta_n.* OK, also for negative t. For A = [[2,1],[3,2]], w = (1,0): V = 4 cos(2 pi x_1) cos(2 pi x_2).
12. *Remark on Q(v) = det(v, vA).* OK. det((mu+nu)A - t mu, mu - nu) = Q(nu) - Q(mu), and with both integrality conditions each of the two sine products contains g. Not used in the proof.

**7.3 Computations.** My own exact check uses another method (`toral_check.py`: random points in F_P, P = 2^127 - 1). For 1494 pairs (A,w), 65 traces from -56 to 58, 719 pairs with negative trace, the identity and period 1 hold in every case. For the even-trace example the same holds for 1077 pairs. With a + 1 in place of a the check fails, as it must.

Numerically (`toral_lyap.c`, exact orbits modulo 2^61 - 1), for the cat map and V = 2f: L = 0.000004 +- 0.000001 at E = 1, 0.0730 at 0.99, 0.1078 at 1.01, 0.461 at 0, 0.700 at 2. For V = a and t = 4, 5, -3, -4 I get L(0) between 0.000006 and 0.000011 (standard errors 0.000003 to 0.000006). For the cat map L grows roughly like |E-1|^{1/3} near the zero, so it is easy to miss in a coarse scan.

**7.4 Consistency.** OK.

- *Theorem 2 of the source* needs A sufficiently mixing depending on f (condition (5.5)). Here the frequencies and the C^1 norm of f grow with A, and (5.5) fails.
- *Chulaevsky-Spencer, Sadel-Schulz-Baldes* let lambda tend to 0 for fixed f. The zero is at lambda = 1 (for a), which is not small.
- *Avila-Damanik-Zhang* allow a discrete zero set.
- *Claim 1*: the base is invertible here, see Section 4.

**7.5 Literature.** The reading of Avila-Damanik-Zhang given with the task is right, with one addition. After Corollary 7.8 they write that "there are plenty of examples where Z_f is not empty for locally constant and non-constant f" on a full shift (reference: Bucaj, arXiv:1608.01379), and then they give the random dimer model over a Markov chain. They say nothing about non-empty Z_f over a toral automorphism. I found no earlier trigonometric polynomial with a zero over a toral automorphism. Smooth and analytic examples follow at once from Bjerkloev's formula, see 9.1.

**Verdict on TORAL_EXAMPLE.md: VALID.** To change: "To check", item 2 (9.1), and the words "intermediate coupling" (9.2).

## 8. The remark on odd trace (TORAL_REMARK_ODD_TRACE.md)

1. *p_{+-1} = (tp +- q)/2, q_{+-1} = (+-Dp + tq)/2.* OK.
2. *(ii).* OK. All four sums and differences and both uses of the product formula re-derived. (D+-t)/2 and (t+-1)/2 are integers for odd t.
3. *(i), function on T^2.* OK. (t-1)(t+3)/2 and (t^2-5)/2 are even, and w(2A-t) = w mod 2.
4. *(i), not constant.* OK for both signs of t. The two products have different degrees in cos(pi p), and the larger one is at least 3.
5. *(iii).* OK, as in 7.2.
6. *Cat map formula, and the relation to TORAL_EXAMPLE.md.* OK. (A-1)(2A-t) = (t-2)(A+1) and (A+1)(2A-t) = (t+2)(A-1). For |t| = 3 it is the same example with another w. For the cat map the two potentials are conjugate by A - 1 = [[1,1],[1,0]].
7. *"For odd |t| >= 5 the examples are different."* OK, even in a strong sense: the number of frequencies is t^2 for the example and |t|(t^2-3)/2 for the remark (25 against 55 for |t| = 5), so no automorphism or translation of T^2 maps one to the other.

My own exact check confirms it for 417 pairs (A,w), 25 odd traces from -29 to 39, 202 pairs with negative trace. L(0) for V = a is 0.000018 +- 0.000012 for t = 5 and 0.000014 +- 0.000011 for t = -5.

**Verdict: VALID.** It is a remark. Nothing else depends on it.

## 9. The two additional points, and comparison with the paper

### 9.1 Bjerkloev's formula over every ergodic map: correct

Let T be ergodic, f = e^{phi o T} + e^{-phi}, phi bounded and measurable with int phi = 0, and Z = -e^phi. Then Z(Tx) = -f(x) - 1/Z(x), so M_n(x)(Z(x), 1) = Z(x)Z(Tx)...Z(T^{n-1}x) (Z(T^n x), 1) at E = 0. This vector has the exponent int phi = 0, and by Oseledets' theorem L(0) = 0. T has to be ergodic, not expanding. Bjerkloev states the formula for x -> bx (Comm. Math. Phys. 379 (2020), Section 1, with reference to his GAFA paper of 2006, not opened). The proof is the same for every T.

With phi a non-zero trigonometric polynomial of mean 0 on T^2, f is entire, real and not constant, over every hyperbolic toral automorphism. So Claim 2 must not be called the first smooth or analytic example over toral automorphisms. What may be new is that f is a trigonometric polynomial, explicit, for every hyperbolic A in SL_2(Z).

Corrected text for TORAL_EXAMPLE.md, "To check", item 2:

> 2. Literature (22 December 2026; the search was not exhaustive). A. Avila, D. Damanik, Z. Zhang, Invent. Math. 231 (2023), 851-927, Theorem 7.1 and Corollary 7.2: over a hyperbolic toral automorphism the set Z_f = {E : L(E) = 0} is discrete for every non-constant Hoelder f, and empty for f in a residual set. They ask when it is discrete, finite or empty (Section 1.1). They note that it can be non-empty for locally constant f over shifts (after Corollary 7.8 they refer to V. Bucaj, arXiv:1608.01379, and give the random dimer model), and they do not say whether it can be non-empty over a toral automorphism. Examples with entire f over every hyperbolic toral automorphism follow at once from a formula of K. Bjerkloev (Comm. Math. Phys. 379 (2020), 353-360, Section 1, stated there for x -> bx): for every ergodic map T and every bounded measurable phi with integral 0, the potential f(T^n x) with f = exp(phi o T) + exp(-phi) has L(0) = 0. So the theorem is not the first smooth or analytic example over a toral automorphism. What may be new is that f is a trigonometric polynomial, given explicitly for every hyperbolic A in SL_2(Z); no earlier example of this kind was found. A second family of examples (odd trace) is in TORAL_REMARK_ODD_TRACE.md; nothing here depends on it.

### 9.2 The border of Herman's range (Remark 15 of the paper): statement, proof and attribution correct

- *Coefficients.* The frequencies js + kd are pairwise different, and U_m(cos y) is a sum of exponentials with coefficient 1 (for t <= -3 the two minus signs cancel). So all non-constant coefficients of a are 1. The constant one is -1 for odd t and 0 for even t.
- *Bound.* L(E) >= log|lambda c_{k_+}| is proved correctly in the paper: there is a unique frequency k_+ with the largest value of k.v^u (v^u the expanding eigenvector), k_+ and -k_+ alternate if the expanding eigenvalue is negative, then Jensen's formula along a rational direction close to v^u (depending on n), then integration over x.
- *Attribution.* The source itself names Herman's method for trigonometric polynomials in both of its models, and so does Remark 7.3 of Avila-Damanik-Zhang.

So for the potential lambda a there is positivity at every energy if |lambda| > 1 and a zero if |lambda| = 1. In TORAL_EXAMPLE.md the sentence "positivity at every energy fails at intermediate coupling" should be replaced by this exact statement.

Two observations of my own (AI-generated, not refereed, not needed for any verdict):

- *The border position is forced.* Let u be a non-constant real trigonometric polynomial with u(Ax) + u(A^{-1}x) = g(x)u(x). Let kappa be the frequency of u with the largest k.v^u, and k_+ that of g. Compare the terms with the largest k.v^u. On the left this is the frequency kappa A with the coefficient u_kappa (for a negative expanding eigenvalue: -kappa A with the complex conjugate of u_kappa). On the right it is k_+ + kappa with the coefficient g_{k_+} u_kappa. So |g_{k_+}| = 1. (Remark 15 of the second version of the paper contains this, stated correctly.)
- *A possible next step for model (1.2).* Suppose that Z is a rational function of e(x_1), e(x_2) with Z(Ax) + 1/Z(x) = E - lambda f(x). By unique factorisation Z(x) = c e(m.x) M(Ax)/M(x) with a constant c, an integer vector m and a Laurent polynomial M, so L(E) = |log|c||. Comparing the extreme terms gives |c| = |lambda c_{k_+}| or its inverse, so L(E) = |log|lambda c_{k_+}||. If one could show, as in Claim 1, that a zero of L forces such a section, then zeros for lambda f would be possible only at the single coupling |lambda| = 1/|c_{k_+}|. **This is not proved.** The numerics agree: for the cat map example lambda a the minimum of L over E is 0.065 at lambda = 0.98 and 0.070 at 1.02, and among the couplings tested between 0.25 and 2 only lambda = 1 has a zero.

### 9.3 Comparison with the paper

I read two versions completely: the one of 09:23:35 UTC and the one of 10:04:44 UTC, which replaced it during the audit (hashes in Section 12). Theorem 1 is Claim 1, with (b) derived from (c) by Herman's bound. Theorem 2 is Claim 2. Remark 13 contains the even-trace example and Claim 3. The proofs are those of the notes with more detail. I checked them again in both versions and found no error. The false side remark and the outdated item of CONSTRUCTOR.md (steps 28 and 31 above) are not in the paper.

The second version already contains corrections suggested in an earlier draft of this report: positivity off a discrete set in the abstract, the hypotheses of Bjerkloev's Theorem 1, the small-coupling results with the reservation of Sadel and Schulz-Baldes, Proposition 4.8 of Avila-Damanik-Zhang, examples over full shifts, the forced border position (Remark 15), and my exact check (Provenance). I compared the new sentences with the sources. They are correct, except for item 1. What remains:

1. *Section 1.2, "The bound on the degree in Theorem 1(c) cannot be dropped either".* Not exact. (An earlier draft of this report had the same mistake.) The partial sums show that the infimum can be 0 for a set that is bounded in every C^r norm and stays away from the constants. They do not form a compact set, because their limit is not a trigonometric polynomial. If "compact" is meant in the sup norm, (c) is true without a bound on the degree, with the same proof: Section 6 uses only that f_n -> f uniformly and that f is a non-constant trigonometric polynomial. Suggested wording: "The lower bound in (c) cannot be uniform in the degree: the Fourier partial sums of (1.7) are bounded in every C^r norm and stay away from the constants, but their exponents at E = 0 tend to 0."
2. *Section 1.3, "Almost all energies".* Theorem 7.1 of Avila-Damanik-Zhang also gives inf_E L(E) > 0 for an open and dense set of Hoelder functions with small sup norm. This is the closest earlier statement on uniform positivity. It should be mentioned.
3. *Section 1.3, "Small coupling".* The paper has D(2k), which is correct. Sadel and Schulz-Baldes print D_V(k) (Section 6 above). One sentence should point this out.
4. *Provenance.* Two placeholders ("GATE") are still there.
5. *Not verifiable by me:* "Theorems 1-3" of Chulaevsky-Spencer (paper not opened). The range |lambda|^{1/2} < |E| < 2 - |lambda|^{1/2} agrees with Bjerkloev's description of it.

Items 1 to 4 are done in the final version (see the addendum).

*The proof of (c) gives more* (own observation, AI-generated, not refereed, not needed for any verdict). For every non-constant real trigonometric polynomial f there are delta > 0 and c > 0 such that L_g(E) >= c for every real E and every real continuous g with sup|g - f| <= delta. Suppose not. Then there are g_n -> f uniformly and bounded E_n with L_{g_n}(E_n) -> 0. If L_{g_n}(E_n) > 0, take the measure on the stable lines, as in Section 6.3 of the paper. If L_{g_n}(E_n) = 0, take the invariant measure of Sections 5.2 and 5.3, which work for every continuous potential. In both cases the limit measure satisfies (6.2), and the rest of the proof concerns only f. So inf_E L_g(E) > 0 for all g in an open and dense subset of C(T). I did not search the literature for this statement. Compare Viana-Yang, Theorem B, and Avila-Damanik-Zhang, Theorem 7.1.

Volume and pages of Chiem 2026, Sadel-Schulz-Baldes 2008, Bjerkloev 2020, Herman 1983 and the source agree with Crossref.

## 10. Verdict

**CONSTRUCTOR.md: VALID WITH MINOR FIXES.** The theorem is proved as stated. Fixes:

1. Section 6, item 2: false description of where real f is used (step 28).
2. Section 8, first item: replace it by a reference to TORAL_EXAMPLE.md (step 31).
3. "What was known": add Chulaevsky-Spencer and Sadel-Schulz-Baldes, and say that for the cosine and small lambda positivity at every energy was essentially known.
4. Section 7: Proposition 4.8 instead of 4.5 of Avila-Damanik-Zhang (printed version).
5. State that no lower bound uniform in the degree is possible (Section 2).
6. Small points: joint measurability of H^omega(x) in 4.5; eta <= 1 in Lemma 3; the degree of f_0 may drop in 5.1; the program paths in Section 6 are outside the repository.

**TORAL_EXAMPLE.md: VALID.** Replace "To check", item 2, by the text in 9.1, and "intermediate coupling" by the exact statement in 9.2.

**TORAL_REMARK_ODD_TRACE.md: VALID.**

**The three most serious issues**

1. *Scope.* The theorem covers model (1.1) and trigonometric polynomials only. Positivity at every energy is false for some entire f in both models, and for some trigonometric polynomials in model (1.2). "Solved" without these words would be wrong.
2. *Credit and novelty.* For the cosine and small lambda the result was essentially known (Sadel and Schulz-Baldes 2008). At all couplings, positivity off a discrete set of energies is due to Avila, Damanik and Zhang. Much of the proof is known theory. The toral examples are not the first analytic ones, and they lie exactly at the end of Herman's range, not strictly inside the intermediate range.
3. *No constants.* The proof is by compactness. The true infimum can be extremely small (about 5e-7 for 0.2(cos 2 pi x + cos 4 pi x), K = 2), and no bound that is uniform in the degree is possible. The computer-assisted theorem for the cosine keeps its value.

**Suggested status: SOLVED in the form asked on the sheet** ("What remains": positivity at every energy for specific f such as the cosine, at intermediate coupling), **with "for trigonometric polynomials in model (1.1)" in the same sentence.** Model (1.2) and general f should be listed as "false in general, exact range open". The sheet should say that the proof is AI-generated and not refereed.

## 11. Suggested sheet text

> For the first model of the source the question is settled for trigonometric polynomials (AI-generated proof, passed a hostile audit, not refereed): for every integer \(K\ge2\), every non-constant real trigonometric polynomial \(f\), every \(\lambda\neq0\) and every real \(E\) the Lyapunov exponent for the potential \(\lambda f(K^jx)\) is positive.
> For every \(\lambda_1>0\) it has a positive lower bound that is uniform in \(E\in\mathbb R\) and \(|\lambda|\ge\lambda_1\); this includes the cosine over the doubling map for \(0<|\lambda|<0.1125\), the range left open by our computer-assisted theorem, but the proof gives no explicit constant.
> Before this, positivity at every energy was known for large \(|\lambda|\) (Herman's method) and essentially also for small \(|\lambda|\) if the spectral density of the potential is positive, as it is for the cosine (Chulaevsky and Spencer 1995; Sadel and Schulz-Baldes 2008); for all \(\lambda\neq0\) it was known for almost every energy (Damanik and Killip 2005) and off a discrete set of energies, which is empty for generic \(f\) (Avila, Damanik and Zhang 2023).
> The proof combines the known principle that a zero of the exponent produces an invariant section (Ledrappier; Bonatti, G\'omez-Mont and Viana; Avila and Viana; Viana and Yang; Avila, Damanik and Zhang) with a new step: the section is a rational function of \(e^{2\pi ix}\) or \(e^{\pi ix}\), and no such rational function exists.
> The restriction on \(f\) is necessary: by a formula of Bjerkl\"ov, \(f=e^{\varphi\circ T}+e^{-\varphi}\) with \(\int\varphi=0\) has \(L(0)=0\) over every ergodic map \(T\), which gives entire functions \(f\) with a zero of the exponent over \(x\mapsto Kx\) and over every hyperbolic toral automorphism.
> In the second model, \(V_x(j)=\lambda f(A^jx)\) with \(A\in SL_2(\mathbb Z)\) hyperbolic, positivity at every energy fails even for trigonometric polynomials (AI-generated, passed the same audit, not refereed): for every such \(A\) there is an explicit example, and for Arnold's cat map \(L(1)=0\) for \(v=2[\cos2\pi x_1+\cos2\pi x_2+\cos2\pi(2x_1+x_2)+\cos2\pi(3x_1+2x_2)]\).
> These examples lie exactly at the end of Herman's range, since all non-constant coefficients of \(v\) are \(1\) and Herman's argument gives \(L(E)\ge\log|\lambda|\) for \(\lambda v\); by Avila, Damanik and Zhang the zeros always form a discrete set.
> Open are explicit lower bounds (the infimum can be very small, numerically about \(5\cdot10^{-7}\) for \(0.2(\cos2\pi x+\cos4\pi x)\) and \(K=2\)), the question which other functions \(f\) in the first model and which \(f\) and \(\lambda\) in the second model have exceptional energies, in particular for trigonometric polynomials below Herman's range, and Anderson localization at all couplings, which we have not checked.

With this text two passages of the sheet have to be changed: the last sentence of "Our progress" ("Uniform positivity for 0 < |lambda| < 0.1125, and for other sampling functions, remains open") and the paragraph "What remains". The label should mention a blind reconstruction only when it has been done.

## 12. Files and versions

SHA-256 of the audited files (checked again at the end of the audit):

    d37a0d70b97cbf85de2d68d5df63d6838cb7368d3cb2ec4fd07e61b78336083b  CONSTRUCTOR.md
    3729b0f2d02c31437fb8adba1de54c679d3d4b67c53754b9b501477dd452248d  TORAL_EXAMPLE.md (09:13:54 UTC; before that 0f3fca045d33b6fe22b9dcb80b3a703d3409889512be84c21ac9c5502671518b)
    635d6d8f7a88909ee7f034709374698da9635d247ed4c44bd80a832b90b55ada  TORAL_REMARK_ODD_TRACE.md
    f97534870308b6fbf17502a9a625347bac513c44d560fe472deb06987b29c4fd  toral_remark_odd_trace.py
    d1f6781d7ca3aa29e15471bc656f8159bca51688694f16327d6c87194d87508d  papers/p334-lyapunov-exponent-trigonometric-polynomials.tex (09:23:35 UTC, replaced)
    af108e96ee764423fbadc8bc0ad130380ec44801ab4670d7cff89dae59dc8c9f  the same file (10:04:44 UTC, replaced)
    968b4d1d2c9601f5c906182842f819c01f53d22a9c6a9af99d4fef98e70fcd4c  the same file, final version (see the addendum)

Own files in `audit/`:

- `lemma1_bruteforce.py`, `.out`; `lemma1_groebner.py`, `.out`: Lemma 1.
- `lyap_audit.c`, `control_precision.c`, `search_small.c`, `search_small.py`, `truncations.py`: exponents over x -> Kx.
- `toral_check.py`, `.out`; `toral_lyap.c`, `toral_gen.py`: toral automorphisms.
- `run_numerics.sh`, `numerics.out`: command lines and all numerical outputs (parts A to H).
- `p334-final-version.tex`, `p334-audited-to-final.diff`, `check_final_version.py`, `.out`: for the addendum.
- `combined/`: for the section "Combined version": copies of the compared texts; `compare_tokens.py`, `plain_context.py`, `new_sentences.py`, `lost_sentences.py`, `symbols.py`, `cross_references.py`, `shared_labels.py`, `macros.py`, `check_conventions.py`, `fixes.py`, each with its output (`.out`).
- `refs/`: downloads, not for commit.

## Addendum: the final version of the paper

22 December 2026, 12:11 to 12:35 UTC. Text: `papers/p334-lyapunov-exponent-trigonometric-polynomials.tex`, SHA-256 `968b4d1d2c9601f5c906182842f819c01f53d22a9c6a9af99d4fef98e70fcd4c`, 17 pages. Copy: `audit/p334-final-version.tex`.

**Verdict: VALID. No required fix. The Provenance may say that the audit covers the final text** (wording in F.8).

| Place | Verdict |
|---|---|
| Lemma 6 (growth along backward orbits) | OK |
| Lemma 7, first two lines of the proof | OK |
| Lemma 11 (analytic continuation of the unstable direction) | OK |
| Everything that depends on Lemma 11: Theorem 1(c) and (b), Remark 12, Remark 18 | OK |
| Remark 12 (perturbations) | OK; one sentence of credit is recommended (F.7) |
| Abstract, "Scope", Sections 1.2, 1.3, 1.5 | OK, they agree with this report |
| Provenance | correct when it was written; to be updated after this addendum |

### F.1 What was compared

I read the final text completely. I also compared it line by line with the version audited in 9.3 (`af108e96...`; a copy with this hash was in the working folder of the author of the paper). The result is `audit/p334-audited-to-final.diff`. Only these places were changed:

- the abstract; the new paragraph "Scope"; one sentence in 1.2; in 1.3 the sentences on [BR25], on formula (6) of Sadel and Schulz-Baldes and on the open and dense set; one sentence in 1.5;
- in Section 2 the definition of M_n, now for complex x (needed for Lemma 6, correct);
- the title and the first lines of 5.1, Lemma 6, the first lines of the proof of Lemma 7, Lemma 11, Remark 12;
- the Provenance, one entry of the bibliography, one unused macro.

Everything else is identical. So the rest of this report applies to the final text. The numbers have moved: the old Lemmas 6 to 10 are now Lemmas 7 to 11, and the old Remarks 13, 15 and 16 (quoted above) are now Remarks 15, 17 and 18. The PDF in `papers/` has the text of this source. All references are resolved, and nothing refers to a removed formula.

### F.2 Lemma 6: OK

Claim: for a.e. omega, limsup (1/n) log max_{|x| <= R} ||G_n(x)|| <= L(E) for all R > 0 (x complex).

1. *Choice of N and kappa.* N exists because L(E) is an infimum. log||M_N|| is continuous with period 1, hence uniformly continuous on |Im y| <= 1. So kappa exists.
2. *Factorisation.* For z = x + t we have z_{-j} = x_{-j} + t/K^j, and K^i z_{-n} differs from z_{-(n-i)} by an integer. So the formula is right, also for r = 0.
3. *The constant C.* The number of i with K^{-iN}R > kappa does not depend on n, x, omega. The arguments of these factors and of the last factor lie in |Im y| <= R, so the factors are bounded. Here log||M_N(x_{-iN})|| >= 0 is needed, and it is stated. So C depends only on N, R, kappa.
4. *Birkhoff.* S^N is ergodic, S^{iN}(x,omega) has the first coordinate x_{-iN}, and lN/n -> 1. The bound is L(E) + 2 eps.
5. *Limits and Fubini.* eps -> 0 and R -> infinity through sequences, one x for a.e. omega, and |y - x| <= R + 1. Correct.

The lemma uses neither L(E) = 0 nor that f is a polynomial. An entire f with period 1 is enough.

### F.3 Lemma 7, first two lines: OK

Lemma 6 and L(E) = 0 give limsup (1/n) log||G_n(0)|| <= 0 < (1/8) log K, and this is (5.1). The rest of the proof is the old one (step 13 above).

### F.4 Lemma 11: OK

1. *chi.* chi is real and measurable, 1/Lambda <= |chi| <= Lambda, and (1/k) log|M_k zetahat| is a Birkhoff average of log|chi|. So int log|chi| = L_0.
2. *Step 1, identities.* T y_{n+1} = y_n gives h_n(x_0) = zetahat(x_0) and the formula for h_{n+1} - h_n, for a.e. (x_0,omega) and all n, because S preserves the measure. x_{-n-1} - y_{n+1} = (x - x_0)/K^{n+1} is right, because both points are built with the same omega.
3. *Step 1, estimate.* With eps = (1/4) log K the bound is e^{2 eps n} K^{-n} = K^{-n/2}. Lemma 6 is used here at an energy with L(E) = L_0 > 0. The size of L_0 plays no role: no bunching condition is hidden.
4. *Step 2, (6.5).* G_{m+n}^omega(x) = G_m^omega(x) G_n^{shift^m omega}(x_{-m}), and chi_{m+n} is chi_m times the number chi_n that belongs to S^m(x_0,omega). The limit exists for all m and a.e. (x_0,omega), because S preserves the measure.
5. *Step 2, recurrence.* max |h| over |x - x_0| <= 1 is a finite measurable function of (x_0,omega), so B_0 exists. S is ergodic, so there are infinitely many good m. |x_{-m} - y_m| = |x - x_0|/K^m <= 1. The right-hand side of (6.5) tends to 0 because L_0 > 0.
6. *Step 2, Oseledets.* G_m^omega(x)^{-1} is the backward cocycle over That. It is applied to the vector h(x), which is real for real x. This is needed, and it is stated. The null sets are combined correctly: the Oseledets statement holds for a.e. x for all omega in a set of full measure, and a.e. (x_0,omega) has its omega in this set.
7. *Step 3.* h(x_0) != 0, so the zeros of h are isolated and Z = zeta a.e. on [0,1). Kx - j lies in (0,1). The identity theorem and j = 0, 1 give the equation and period 1. The case Z = infinity (constant) is allowed in the lemma, and Proposition 5 covers it.
8. *Hypothesis.* The old lemma was stated for every measurable zeta with (6.3), the new one only for the zeta of Section 6.4, because Step 2 uses E^u(x,omega) = zeta(x). This is enough: the lemma is applied only to this zeta. The conclusions are the same as before.

The text agrees with BLIND.md (Lemma 4 and A9, Steps 2 to 4). The translation of the notation is right.

### F.5 What depends on Lemma 11: OK

- *Theorem 1(c).* Z_1 = Z_2 = Z has period 1, hence period 2, and satisfies (4.1). This contradicts Proposition 5.
- *Theorem 1(b)* follows from (c) and Herman's bound (6.1), as before. *Theorem 1(a)* uses Lemma 6 through Lemma 7, and does not use Lemma 11.
- *Remark 12* uses Sections 6.4 and 6.5 for f only, with L_f(E) > 0 by part (a).
- *Remark 18 (entire f).* Lemmas 6, 7 and 11 use only that f is entire with period 1 and real on R. So the remark stays correct.
- *Section 8* quotes Lemmas 7 and 11 for the entire extension. This is still what they contain.

### F.6 Remark 12: OK

1. *Reduction.* If the claim fails, there are g_n -> f uniformly and E_n with L_{g_n}(E_n) -> 0. The norms of the g_n are bounded, so the cone argument of 6.2 bounds the E_n.
2. *Case L_{g_n}(E_n) > 0.* Section 6.3 needs only that A_n is continuous.
3. *Case L_{g_n}(E_n) = 0.* Sections 5.2 and 5.3 need only that A_n is continuous (F_n is continuous, the densities rho_j are continuous and positive, Q maps C(T) to C(T)). Lemma 7, which needs analyticity, is not used there.
4. *Bound for int sigma_n dm_n.* In both cases m_n is invariant under F_n. So the integral is an average of (1/k) log|M_k vhat|, which lies between -(1/k) log||M_k|| and (1/k) log||M_k||. For k -> infinity its modulus is at most L_{g_n}(E_n).
5. *Limit.* As in 6.3, every weak limit satisfies (6.2). The rest concerns only f.
6. *Consequences.* The union of the balls is open. It is dense, because the non-constant trigonometric polynomials are dense in C(T). A set that is compact in the maximum norm is covered by finitely many balls.

The remark is my own observation, so this check is not independent. There is an independent confirmation: Proposition 3 of BLIND.md is proved for arbitrary continuous A_j -> A with L(A_j) -> 0. So A9 of BLIND.md, read with any continuous functions f_j -> f, proves Remark 12. No theorem of the paper depends on the remark.

### F.7 The changed sentences, and recommendations

- *Abstract, "Scope", 1.5.* Model, class of f, "no explicit bound", "not uniform in the degree", false for general real-analytic f, false for toral automorphisms already for trigonometric polynomials, "is not decided here": all this agrees with Sections 2 and 10 above.
- *1.2.* The inexact sentence (9.3, item 1) is replaced by the wording proposed there.
- *1.3, [BR25].* Compared with the text of the journal: Theorem 1.1 (lambda > 2, b >= lambda^3, a class that contains all non-constant real-analytic functions) and Remark 1.1, item 2. The quotation is exact. Volume, year and pages agree with Crossref.
- *1.3, small coupling.* Formula (6) of the arXiv version of Sadel and Schulz-Baldes has D_V(k), and their Theorem 1(i) has D_V(pi). Correct (9.3, item 3).
- *1.3, open and dense set.* This is the last sentence of Theorem 7.1 of Avila, Damanik and Zhang. Correct (9.3, item 2).
- *Provenance.* The placeholders are gone (9.3, item 4). The description agrees with this report and with BLIND.md.

**Required fixes: none.** Recommended, not a condition for the verdict:

1. *Remark 12, credit.* Viana and Yang (arXiv:1612.09361, Introduction, Theorems A and B, read) discovered that over expanding maps the exponent can be bounded away from zero on a C^0-neighbourhood of an SL(2)-cocycle. Section 8 of the paper describes their Theorem B only as a theorem on continuity and does not name the C^0 topology. Remark 12 should have one sentence of credit, for example: "Viana and Yang [VY19, Theorems A and B] discovered that over expanding maps the exponent can be bounded away from zero on a ball in the maximum norm; they prove this for single cocycles." Remark 12 is not a direct corollary of Theorem B: that theorem assumes that the cocycle has no continuous invariant section at all, and every uniformly hyperbolic cocycle has one. In three web searches I found no earlier version of Remark 12.
2. *1.2.* "The Fourier partial sums ... stay away from the constants": the partial sum of order 0 is a constant. Exact: "the non-constant Fourier partial sums". (The inexact wording is mine.)
3. *1.3.* The open and dense set is a subset of the Hoelder functions with small maximum norm, in the Hoelder topology.
4. *Provenance.* The statement given to the blind worker contained the remark that (a) is false for general real-analytic f.

### F.8 Provenance

The audit now covers the final text. Proposed wording for the beginning of the paragraph on the audit:

> *The audit* covers the final text. In a first round the auditor checked the whole paper, with all examples and remarks, and found no error in the proofs. The corrections concern the scope of the results, the credit and the description of earlier work. After this round Lemma 6, the present proof of Lemma 11 and Remark 12 were inserted. In a second round the auditor checked these places, and everything that depends on them, line by line and found no error.

In the paragraph on the blind reconstruction the sentence "They were inserted after the audit and replace a longer argument, which the auditor had checked" should then read: "They replace a longer argument, which had passed the audit as well."

This holds for the text with the hash above. Changes of the Provenance and the four recommendations do not affect it. A change in a statement or a proof would.

### F.9 Computations

`check_final_version.py`, `.out` (floating point, no rigour):

- *Lemma 6.* The factorisation holds at random complex points for K = 2, 3, 5 (relative error at most 2e-11). For the cosine, K = 2, E = 0.86, R = 2, the left-hand side is 0.049 and 0.051 at n = 20000 for two omega; L = 0.047, statistical error about 0.002.
- *Lemma 11.* Test with a known section: f = exp(phi(Kx)) + exp(-phi(x)), E = 0, Z = -e^phi, L_0 = int phi = 0.05, 0.3, 1.5, K = 2, 3. Here the limit h can be computed by hand: h(x) = exp(sum_{i>=1} [phi(x_{-i}) - phi(y_i)]) (Z(x),1)/|(Z(x_0),1)|. The program confirms this limit at complex x, the formula for h_{n+1} - h_n, and (6.5), with relative errors of at most 5e-11. The increments decay like K^{-n(1+o(1))}, also for L_0 = 1.5 > log K.
- *Remark 12.* For cos 2 pi x + delta h, K = 2, four functions h (a sum with the frequencies 1, 3, 9, 27; cos 62 pi x; cos 4 pi x; -cos 4 pi x), the minimum of L over E is 0.0472 for delta = 0, between 0.0468 and 0.0476 for delta = 0.02, and between 0.0435 and 0.0495 for delta = 0.1.

### F.10 The notes

CONSTRUCTOR.md, TORAL_EXAMPLE.md and TORAL_REMARK_ODD_TRACE.md were changed at 10:42:42 UTC. The audited texts are unchanged (hash of CONSTRUCTOR.md recovered, the other two compared by diff). Only marks and a note at the end were added. I read the additions. They agree with this report.

## Combined version

22 December 2026, 13:45 to 14:20 UTC. Text: `source/hunt-2026-12-20/lit/refs/X2/p334-toral/next/p334-lyapunov-exponent-trigonometric-polynomials.tex`, SHA-256 `0ca9d6c50b7cce7f0d35890d5a6d5edd70ec21aaf31d8030ac9c9c486195a849`, 34 pages. Copies of all files and my scripts are in `audit/combined/`.

**Verdict on the merger: CORRECT, with four required fixes in the abstract and the introduction (C.5).** Statements and proofs of Theorems 1 and 2 are the audited ones. The text of Theorem 3, of Corollary 4 and of their proofs is the one in `P334_TORAL_THEOREM.tex` (`49d8a4f0...`). No step of a proof was changed. The four fixes concern no theorem and no proof.

**I did not check the proof of Theorem 3.** This verdict says nothing about it.

| Place | Verdict |
|---|---|
| Theorem 1, Sections 3 to 6 | OK, the audited text up to renamings and moves |
| Theorem 2, Section 7 | OK, the audited text; Remark 19 is shortened |
| Theorem 3, Corollary 4, Sections 8 to 15, Appendix A | OK as a copy; proof not judged here |
| Section 2.1 (merged notation) | OK; "almost every" is not explained for the measure beta (S3) |
| Cross references, citations, bibliography | OK |
| Notation after the merger | two real clashes, both harmless for the proofs (S1, S2) |
| Abstract, Sections 1 and 16 | four required fixes (R1 to R4) |
| Provenance | correct; the GATE mark has to be replaced after both gates (R5) |
| SHEET-TEXT.md | two required fixes (T1, T2) |

### C.1 What was compared, and how

*The accepted text.* The version that I accepted in the addendum is `968b4d1d...`. The present `papers/p334-...tex` is `4f9c6702...`. I read the difference. It consists of my own four recommendations and of my text for the Provenance, in my words. So `4f9c6702...` is accepted as well, and I compared with this file.

*Method.* `compare_tokens.py` is independent of WORD-DIFF.txt and of the author's script. Every letter, command, number and sign in a formula is one token, and every word in the text is one token. Only white space is ignored. The program `diff -d` finds all differences. Pure renamings are counted, and all other differences are printed with their context. I read all of them, and with `plain_context.py` also the context of every renamed letter: each one is the right object.

| Combined version | Source tokens | Differences | What they are |
|---|---|---|---|
| Theorem 1 | 228 | 3 | the potential is now quoted by its number (1.1) |
| Theorem 2 | 175 | 11 | only the existence statement; the formula for f, "and so is -f", and the hypotheses on w and t are now in 1.5, with the same content |
| Theorem 3 | 598 | 1 | one new sentence, "For the potentials (1.2) the following holds." |
| Corollary 4 | 355 | 1 | one new sentence, "Let A and f be as in Theorem 3." |
| its proof, and the paragraph after it | 330 | 0 | |
| Section 3 | 2311 | 4 | last sentence of Remark 6 |
| Section 4 | 1339 | 15 | A -> S, c_k -> a_k, E - f -> a |
| Section 5 | 4657 | 98 | renamings; relative entropy, barycenter and compactness are quoted from 2.1; sigma(x,v) is written out; S -> inverse of That |
| Section 6 | 3942 | 94 | the same; 6.1 is stated for a, then applied to a = E - lambda f |
| Section 7 | 3299 | 38 | U_m -> calligraphic U_m; Remark 19: Herman's bound is quoted from Lemma 20, and the remark on the forced position from Theorem 3 |
| Section 8 | 2166 | 37 | notation moved to 2.1; G_n is defined; new first paragraph |
| Sections 9 to 13 | 14457 | 131 | renamings, two references to 2.1 |
| Section 14 | 2312 | 23 | renamings, the barycenter is quoted from 2.1 |
| Section 15 | 4591 | 25 | renamings, one reference to 2.1 |
| Appendix A | 3569 | 45 | renamings |

Sections 3 to 15 and the appendix together: 42643 tokens, 510 differences.

*The rest* (Sections 1, 2, 16, Provenance). `new_sentences.py` lists the sentences that are in neither source: 164 of 322. I read all of them. `lost_sentences.py` lists the sentences of the sources that are gone. This check found R4. The 20 entries of the bibliography are those of the two sources; only two notes ("numbers of the journal version", "known to us only through ...") are now in the text of Section 16.

*CORRESPONDENCE.md* is right. I compared its table of numbers with the labels in the compiled files. Its part 5 (new passages) should also name the paragraph on Theorem 2 in 1.7, which is reworded (S5).

### C.2 Conventions of the merged text

`check_conventions.py` (exact arithmetic, 800 pairs (A,w), entries of A at most 5, 3 <= |tr A| <= 7, both signs of the trace; no failure): for the f of (1.7), lambda = 1, E = 0, equation (1.6) holds with eps = -1 and U = cos theta_0 - cos theta_1; all conditions of Theorem 3(b) hold; for tr A > 0 one has lambda c_{k_u} = lambda c_{k_s} = -eps, as in Section 14.2, and a_s = c, a_u = 1/c with a = E - lambda f and c = eps, as in Proposition 26(i). So the signs of Sections 1.5, 7, 13 and 14 fit together. The numbers in Remark 32(4) are right.

### C.3 Notation, cross references, hypotheses

- *References.* I compiled a copy: 34 pages, no undefined and no multiple label. The PDF in the folder has the text of this source.
- *Labels and macros.* A label or a macro that the two sources define in two ways would change the text without a trace in the token comparison. The sources share only one label (`sec:algebra`), and all references to it are right (`shared_labels.py`). No macro has two definitions, and none is undefined (`macros.py`).
- *Dependence.* The proofs in Sections 3 to 6 use only Sections 1, 2 and themselves. The same is true for Sections 8 to 15 with the appendix, and for the proof in Section 7. Of 319 references only 4 lead from one part to another one (`cross_references.py`), all of them in Remarks 18 and 19. So "these three parts can be read independently of each other" is right.
- *Hypotheses.* No hypothesis of one part is used in another part. Each statement says itself whether a is on T or on T^2 and whether it is not constant.
- *Two clashes that the renaming has created:* delta in Section 14 (Dirac measures in 14.1, discriminant in 14.2, and delta_0 looks like a Dirac measure; S1), and a_n in Section 6 (a_d is a Fourier coefficient in 6.1, a_n is a function from 6.2 on; S2).
- *Letters with two meanings in different parts, harmless:* varsigma (shift in 2.2; Riesz measure in Section 11; area measures in Section 15), Xi (Corollary 4(ii); 14.2), X (2.1; Section 11), G_j (Section 8; Step 1 in Section 10), c_0 (mean value of f; a constant in 14.2), L_1(E) (coupling 1) and L_n = L(a_n).

### C.4 Abstract, introduction, Section 16

I checked every sentence against the theorems, and the sentences on the literature against the texts in `audit/refs/` (Sections 1, 4 and 5 of Bourgain and Bourgain-Chang, with their Theorems 1 and 2; Section 1.1, Theorem 7.1, Corollary 7.2 and Remark 7.3 of Avila, Damanik and Zhang; Remark 1 of Sadel and Schulz-Baldes; Section 1 of Bjerkloev) and in arXiv:math/0209207v2 (Section 1 of Jarnicki and Pflug). Volume, number and pages of [JP03] agree with Crossref.

- *Real-analytic f.* Nothing is claimed for real-analytic f in general. The abstract, "Scope" and 1.5 say that positivity at every energy is false there, in both models.
- *Scope of each theorem.* Visible at once, in the abstract, in "Scope" and in the theorems, except for R3.
- *New statements that I checked by hand:* the proof of Corollary 4; the index |tr A| - 2; (1.6) as a bounded solution u(j) = eps^j U(A^j x); the coupling lambda v(A^j x) with lambda not 0, 1, -1; D(s) = 1/2 for cos 2 pi (k.x + alpha); Remark 32. All correct.
- *What is not right or not exact:* C.5 and C.6.

### C.5 Required fixes

`fixes.py` contains all fixes of C.5, C.6 and C.8 as exact strings, checks that each old wording occurs exactly once, and writes changed copies to a temporary folder. The changed paper compiles (34 pages, no undefined reference), and so does the sheet.

**R1. Section 1.4, last paragraph (line 142): false in general.** If |c_{k_s}| > |c_{k_u}|, then Lemma 20 gives positivity already for |lambda| > 1/|c_{k_s}|, and the values +-1/|c_{k_u}| lie inside Herman's range. Example: the cat map and f = 2 cos 2 pi x_1 + 6 cos 2 pi x_2. Here k_u = (1,0), c_{k_u} = 1, and c_{k_s} = 3, so the two values are +-1, but Herman's range is |lambda| > 1/3. Section 1.6 has it right ("c = c_{k_u} or c = c_{k_s}"). `P334_TORAL_THEOREM.tex` has the same sentence in its Section 1.3.

Old:

    By Herman's bound $L_\lambda(E)\ge\log|\lambda c_{k_u}|$ (Lemma~\ref{lem:herman}) these two values are the end of the range of Herman's method. So below that range positivity always holds. At the two exceptional couplings it can fail (Theorem~\ref{thm:toral}), and it can hold (Corollary~\ref{cor:cosine}).

New:

    Herman's method gives $L_\lambda(E)\ge\log|\lambda c_{k_u}|$ and $L_\lambda(E)\ge\log|\lambda c_{k_s}|$ (Lemma~\ref{lem:herman}), so it covers the couplings with $|\lambda|\max(|c_{k_u}|,|c_{k_s}|)>1$. Below this range positivity always holds. A zero is possible only if $|c_{k_u}|=|c_{k_s}|$, and then the two exceptional values are the end of the range. At these values positivity can fail (Theorem~\ref{thm:toral}), and it can hold (Corollary~\ref{cor:cosine}).

**R2. Section 1.7, paragraph on Theorem 3 (line 207): wrong equation.** With a constant c in place of eps in (1.6) one would get |lambda c_{k_s}| = |lambda c_{k_u}| = 1/|c|, and not the relation that is stated in the same sentence. The right equation is (13.2). The mistake is also in `P334_TORAL_THEOREM.tex`, Section 1.4; the proof there is not affected.

Old:

    then gives an equation of the form \eqref{eq:criterion} with a constant $c$ in place of $\eps$, and comparing the extreme frequencies on both sides one finds

New:

    then gives an equation $(E-\lambda f(x))\,U(x)=c^{-1}U(Ax)+c\,U(A^{-1}x)$ with a real constant $c\ne0$, which for $c=\eps$ is \eqref{eq:criterion}, and comparing the extreme frequencies on both sides one finds

**R3. "Scope" (line 74): "non-constant" is missing.** For constant f the next sentence ("every f and every coupling") is false. The accepted paper had these words here.

Old:

    All three theorems are about trigonometric polynomials $f$.

New:

    All three theorems are about non-constant real trigonometric polynomials $f$.

**R4. Abstract (line 67): the credit to Avila, Damanik and Zhang is gone.** The abstract of the accepted paper says that they had proved positivity outside a discrete set of energies for all couplings. This sentence was put in after my first report (9.3). It is needed more now, because their Theorem 7.1 and Corollary 7.2 cover both models.

Old:

    The lower bounds for the exponent are uniform in the energy, but not explicit.

New:

    The lower bounds for the exponent are uniform in the energy, but not explicit. Avila, Damanik and Zhang (2023) had proved in both models, for all $\lambda\ne0$, that the exponent is positive outside a discrete set of energies.

**R5. Provenance (line 1241): the GATE mark** has to be replaced by the results of the two gates for Theorem 3, and only when both are finished. Pattern:

    It passed a hostile audit by another AI worker [result, date, SHA-256 of the audited text] and a blind reconstruction by another one [result, date, what the worker was given]. The text of Sections~\ref{sec:not}--\ref{sec:unif} and of Appendix~\ref{sec:second} was compared token by token with the audited text; only the notation is different.

### C.6 Recommended and optional fixes

**S1. Section 14.2 (lines 1044 and 1046), the discriminant.** Write `\mathfrak d` for `\delta`, `\mathfrak d_0` for `\delta_0`, and `\sqrt{\mathfrak d}` for `\sqrt\delta`, at all eight places from "Let $\delta=\beta^2-4\alpha\gamma$" to the formula for `R_\pm`. The Dirac measures in 14.1 keep the letter.

**S2. Section 6.2 (line 517).**

Old:

    such that $L(a_n)\to0$ for $a_n=E_n-f_n$.

New:

    such that $L(a_n)\to0$ for the functions $a_n=E_n-f_n$ (from here on $a_n$ is not a Fourier coefficient).

**S3. Section 2.1 (line 246).** The accepted paper named the measure beta; "almost every omega" is used in Lemmas 8, 9 and 12.

Old:

    refer to the measure of $X$, or to Lebesgue measure on $\R$, $\R^2$ or $\C$.

New:

    refer to the measure of $X$, to the measure $\beta$ on the space $\Omega$ defined below, or to Lebesgue measure on $\R$, $\R^2$ or $\C$.

**S4. Section 1.1 (lines 77 and 82).** "On $\Z$" is not right for (1.1), where the potential is defined for j >= 0 only. (The source says "on Z" in its Section 1, but "on Z_+" in its Theorem 1.)

Old:

    be discrete Schr\"odinger operators on $\Z$.
    The matrix $A$ is hyperbolic if and only if $|\tr A|\ge3$.

New:

    be discrete Schr\"odinger operators.
    The matrix $A$ is hyperbolic if and only if $|\tr A|\ge3$. In \eqref{eq:model1} the potential is defined for $j\ge0$, and $H_x$ is an operator on the half-line; in \eqref{eq:model2} it is an operator on $\Z$.

**S5. Section 1.7, paragraph on Theorem 2 (line 205).** The printed equation holds for lambda = -1, E = 0 and the f of (1.7). In 1.5 the same U is used with lambda = 1 and eps = -1.

Old:

    They come from trigonometric polynomials $U$ with $U(Ax)+U(A^{-1}x)=(E-\lambda f(x))\,U(x)$, such as $U=\cos\theta_0-\cos\theta_1$; see Remark~\ref{rem:noanalogue}.

New:

    They come from trigonometric polynomials $U$ that satisfy \eqref{eq:criterion}: then $Z(x)=\eps\,U(x)/U(A^{-1}x)$ is a solution. An example is $U=\cos\theta_0-\cos\theta_1$; see Remark~\ref{rem:noanalogue}.

**S6. Section 1.3 (line 131).** The item does not say what is not settled. `P334_TORAL_THEOREM.tex` said it (its Section 1.3).

Old:

    \item \emph{More general functions $f$.} See Remarks~\ref{rem:entire} and~\ref{rem:checks} for what the proofs give for entire functions.

New:

    \item \emph{More general functions $f$.} The theorems say nothing about functions that are not trigonometric polynomials. In both models there are entire functions $f$ with a zero of the exponent (Section~\ref{subsec:examples}), and we have no criterion. See Remarks~\ref{rem:entire} and~\ref{rem:checks} for what the proofs give for entire functions.

**S7. Section 1.5 (line 175).** T is now the map of either model, but Bjerkloev states the formula for x -> bx only. The paper adds correctly that it works for every ergodic map.

Old:

    Bjerkl\"ov \cite[Section~1]{Bj20} observed the following. Let

New:

    Bjerkl\"ov \cite[Section~1]{Bj20} observed the following for the maps $x\mapsto Kx$. Let

**S8. Provenance (line 1237).** See C.7.

**Optional.**

- O1, abstract: "a zero of the exponent gives an invariant section (or an invariant pair of sections) of the projective cocycle".
- O2, "Scope": the lower bounds cannot be uniform in the degree in the second model either, by the same argument with phi = cos 2 pi x_1. So "for $x\mapsto Kx$" can be deleted there, and 1.5 can say: "The same argument works in the model \eqref{eq:model2}, with $\vphi(x)=\cos2\pi x_1$."
- O3, 1.5: "So for general real-analytic functions $f$ the statement of Theorem 1 is false."
- O4, 1.7: "These three parts can be read independently of each other; only Remarks 18 and 19 compare them."

### C.7 Provenance: what it may say

- *Theorems 1 and 2.* "The audit covers the final text of that paper" is right. The next sentence is right as well, and it can be made exact:

Old:

    For the present paper the notation was changed, so that it fits both models; the proofs in Sections~\ref{sec:algebra}--\ref{sec:toral} are otherwise the same.

New:

    For the present paper the notation was changed, so that it fits both models, some standard facts were moved to Section~\ref{subsec:common}, and Remark~\ref{rem:border} was shortened; the proofs in Sections~\ref{sec:algebra}--\ref{sec:toral} are otherwise the same. The auditor compared the two texts token by token and confirms this.

- *Theorem 3.* The GATE mark must stay until both gates are finished. My comparison may be mentioned only as a comparison (last sentence of the pattern in R5). It holds for `49d8a4f0...`. If the audit of Theorem 3 leads to corrections, they must be made in both texts, and `compare_tokens.py` has to be run again for the changed places.
- The other sentences of the Provenance agree with this report and with BLIND.md. My observation on the leading coefficient of modulus 1 is described correctly.
- If fixes R1 to R4 and S1 to S8 are made with exactly these strings and nothing else is changed, the text has the SHA-256 `d47ed5e166cf501c78d94f20809cabab39c35e1cf71fa5d6fc537800cac43f19`; with O1 to O4 as well, `61abe1dff364fc47d3ee5367104af2da31d09ed4b3fa71f186bd97592ca0337f` (both with the GATE mark still in place). My verdict covers these two texts.

### C.8 SHEET-TEXT.md

SHA-256 `51043d5de3d802041a4c56d3de6284fe178d3677d94d481d8ed1959e88c531ac`. The three theorems are stated correctly, and the credit is complete. The LaTeX text compiles in a copy of the sheet. Fixes:

**T1 (required), sheet, "Example of a zero", last sentence.** Same reason as R1.

Old:

    In general, the two exceptional couplings are the end of Herman's range: for \(|\lambda|>1/|c_{k_u}|\) positivity at every energy follows from Herman's method, and Theorem~3 adds the range \(0<|\lambda|<1/|c_{k_u}|\), where it was known only in the cases listed below.

New:

    In general, a zero is possible only at the end of Herman's range. Let \(k_s\) be defined like \(k_u\), with an eigenvector for the contracting eigenvalue. Herman's method gives positivity at every energy for \(|\lambda|>1/|c_{k_u}|\) and for \(|\lambda|>1/|c_{k_s}|\). Theorem~3 adds all \(\lambda\ne0\) below both numbers, where positivity was known only in the cases listed below.

**T2 (required), README, status cell.** Trigonometric polynomials are real-analytic, so the sentence contradicts the theorem if it is read literally. The present README has a similar sentence in two rows (lines 46 and 255), "For real-analytic f the statement is false (Bjerklov)". There "For real-analytic f" should become "For general real-analytic f" in any case, also if Theorem 3 does not pass.

Old:

    For real-analytic f positivity at every energy is false in both models (Bjerklov).

New:

    For general real-analytic f positivity at every energy is false in both models (Bjerklov).

**T3 (recommended), sheet, "What remains".** For lambda = 0 the exponent vanishes on [-2,2]. Old: "at every coupling, and for hyperbolic toral automorphisms at every coupling with the exception of at most two values". New: "at every coupling \(\lambda\ne0\), and for hyperbolic toral automorphisms at every coupling \(\lambda\ne0\) with the exception of at most two values".

**T4 (recommended), README, title cell.** Same reason. "every nonzero coupling" instead of "every coupling", twice.

**T5 (recommended), sheet, last paragraph.** The present sheet names the paper. Old: "The proofs are recorded in the project's files." New: "The proofs are written up in the paper ``The Lyapunov exponent for trigonometric polynomials over expanding circle maps and toral automorphisms'' (34 pages, 2026, \texttt{papers/}\allowbreak\texttt{p334-lyapunov-exponent-}\allowbreak\texttt{trigonometric-polynomials.pdf} in the repository)."

**T6 (recommended), sheet, first paragraph.** Old: "For trigonometric polynomials \(f\), the class of functions that the source names, the exponent is positive". New: "For non-constant real trigonometric polynomials \(f\), the class of functions that the source names, the exponent is positive".

**T7 (optional), sheet.** "no lower bound can be uniform in the degree of \(f\)" without "in the first model" (see O2).

The label and the sentence "All three theorems passed a hostile audit and a blind reconstruction" are true only after both gates.

### C.9 Not checked

The proof of Theorem 3 and its use of [JP03]. I have not read the report of the other auditor. Also not checked: the numerical experiments of `P334_TORAL_THEOREM.tex`, Section 10, which are not in the combined version, and the papers that the text itself knows only through other papers ([Her83], [BS00], [Led86], [BGV03], [DE86]).
