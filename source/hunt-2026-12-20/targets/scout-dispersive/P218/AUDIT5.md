# P218: hostile audit of the independent proof of almost-periodic solutions (`CONSTRUCTOR5`)

22 December 2026, 14:10 to 14:50 UTC. Auditor: an AI agent. No person has checked this text or the proof.
Audited version: `audit5/CONSTRUCTOR5-frozen-1410.md`, sha256 `a0b25a68b0db4fcd5a0c2f5c2cb9651132941bd4c4fa30c248ac7aef3362dfed` (282 lines). Own scripts and outputs: folder `audit5/`.

What I knew before: I audited `CONSTRUCTOR3.md` and the remarks R0, R1, R2, R5 of `AUDIT2.md`. I did not read `CONSTRUCTOR4.md`, `AUDIT4*.md` or the report of the other auditor of this text. For the literature (not for the proof) I read the introduction of `papers/p218-almost-periodic-solutions-random-nls.tex`, and a text search for quotations showed me single lines on the literature from texts of other agents.

## 0. Verdict

**VALID.** I went through every formula four times by hand and tested the parts that can be tested by computer. I found no error and no gap. The remarks in Section 7 concern the presentation, the credits and the public claims. They do not concern the proof.

## 1. The claim as stated

Equation: i du_x/dt = eps (Delta u)_x + V_x u_x + lam |u_x|^{2p} u_x on Z^d. The V_x are independent, bounded by V_*, with densities bounded by D_0.

- **Theorem A.** There is eps_0(d,D_0,V_*) > 0 such that for 0 < |eps| <= eps_0, every real lam and every p >= 1 almost every V has the following property. There are sites j_1, j_2, ..., actions rho_i > 0, a rationally independent omega in R^N and a continuous injective map U : T^N -> l^2 such that u(t) = U(theta + t omega) solves the equation for every theta. These solutions are Bohr almost periodic and not quasi-periodic, decay faster than every power of |x| and can be made arbitrarily small. Most amplitudes (tau in [1,2]^N, rho_i = tau_i rho_i^0) are allowed.
- **Theorem B.** The same for b frequencies, with eps_0 independent of b, U real analytic and |U_x| <= C e^{-|x|/2}.

## 2. Does it answer the question on the sheet?

### 2.1 Side by side

| Source | Text | Theorem A |
|---|---|---|
| Sheet P218 | "Almost-periodic solutions for the nonlinear random Schrodinger equation; Diophantine properties of Anderson eigenvalues" | First half: yes, for small fixed eps. Second half: not touched. The proof avoids it |
| Bourgain and Wang, JEMS 10 (2008), end of Section 1 | "the present method, as it stands, does not yet extend to a construction of almost-periodic solutions. [...] In order to construct almost-periodic solutions, we will need more information on the spectrum of the linear operator H = eps Delta + V." (eps << 1) | Yes: the same equation, the same class of potentials, the same regime of eps. No information on the spectrum is needed beyond localization. Their introduction explains the word as "almost-periodic (infinite number of frequencies)"; Theorem A has this |
| **Bourgain, Illinois J. Math. 50 (2006), 183-188, p. 184, problem (b)** | "Suppose eps != 0 in (1.1) and (1.2). Construct - time periodic solutions (1 dimensional tori), - quasi-periodic solutions (finite dimensional tori), - almost-periodic solutions (**on a full set of frequencies**)." | **Not in this form.** On the same page he explains "invariant tori of full dimension (i.e., almost periodic solutions on the full set of frequencies)". In Theorem A infinitely many modes move, but almost all modes are at rest. A torus of full dimension stays open |

The third row is missing in `CONSTRUCTOR5` and on the sheet. It must be named in every text about Theorem A.

### 2.2 In which sense it is weaker than one could wish

1. Only small |eps|. The constants of Lemma 3 are large (10^7 to 10^12 in my examples), so eps_0 is extremely small. Bourgain and Wang also have eps << 1.
2. The sites are not given in advance. They depend on V (first good candidate on a fixed list), and |j_m| > L^{2^{m-1}}. So a ball of radius R contains only about log log R excited sites. For a prescribed infinite set of sites the method does not work as it stands: for i.i.d. V a site is bad with positive probability (for example if a neighbour has almost the same potential), so almost surely infinitely many prescribed sites are bad.
3. The actions rho_m are smaller than every power of |j_m|, and the whole solution is small (depending on lam, p, eps, V).
4. The torus is not of full dimension (2.1, third row).
5. The solutions form a set of measure zero for every natural (for example, product) measure on initial data. Nothing is said about typical data, about spreading or about linear stability of the torus.
6. The exceptional null set of V depends on eps, lam, p. (By the scaling u -> cu and because p is an integer, one null set for each eps is enough. This is not in the text.)

### 2.3 Is the answer cheap?

A critic will say that each new mode is far away and tiny, so that this is the easiest infinite-dimensional case. This is true, and one should say it. But the question does not restrict sites or amplitudes. The interaction must be controlled for all times, also through the resonances of the new mode with the unknown dense spectrum, and for eps != 0 this was open even in the easiest case, as far as I know (but see 6.1). The tori of Poeschel (2002) have the same feature: their radii "are all positive, but shrink to zero very rapidly" (his Remark 1). For eps = 0 the statement is trivial.

### 2.4 Advice for the label

"Existence of almost-periodic solutions: answered for small hopping (AI proof, not checked by a person). Full set of frequencies (Bourgain 2006): open." The Diophantine half belongs to the other paper.

## 3. Step-by-step check

### Section 1 (linear estimates)

1. **Lemma 1. OK.** A_0 = 1 + 4D_0. The Schur complement is right, G_{Lam\x} does not depend on V_x, and the induction gives the factor 2d A_0 |eps|^{1/2} = q for each step.
2. **Lemma 2. OK.** V_x = F(E) with F' = 1 + eps^2 ||(K-E)^{-1}chi||^2 = |psi(x)|^{-2}. Hence |psi(x)|^{3/2}|psi(y)|^{1/2} = F'^{-1} |eps ((K-E)^{-1}chi)(y)|^{1/2}, and F' cancels in the change of variables between the poles. All eigenvalues lie in I. The Cauchy-Schwarz inequality for the sum and for E gives E S(x,y) <= D_0|I|q^{|x-y|}. The union bound uses q e^4 <= 1. The constant C_psi is right. Eigenvalues in spec(K) with psi(x) != 0 occur for finitely many V_x only; those with psi(x) = 0 contribute 0.
3. **Lemma 3 (a). OK.** sup|f_x| = O(eps^{3/4}) and Lip f_x = O(eps^{1/2}) follow from the resolvent identity for any two points of G*. So it does not matter that G* is not connected. |v_j - id|^* = O(eps^{3/2}).
4. **Lemma 3 (b). OK.** (H_{B'} - E) f = -eps chi. Also checked with 60 digits.
5. **Lemma 3 (c). OK.** The extension of h = v_j - id to I keeps |h| <= 1/2 and Lip h <= 1/2, so id + h is increasing and its image contains [-V_*,V_*]. Chebyshev's inequality for |G|^{1/2} gives the factor |eps|^{1/8}(1+...)^{-2d-2}e^{4|x-y|}, and the sum over Z^{2d} converges. So P(good) >= 1 - C|eps|^{1/8} >= 1/2. It also covers the case of an empty G*.
6. **Lemma 4. OK.** I recomputed the algebra: Uz = z - (ct/(1+c))(e+phi), <phi,Uz> = 0, |Uz| = |z|, and the quadratic form with M^{[j]} as stated. There is no cross term because H_B phi = E phi. Numerically: largest residual 1e-60 for d = 1, 2, 3.

### Section 2 (norms, Lemma 5)

7. **Signs, (2.1), (2.2), (2.3). OK.** With zeta = (rho+y)^{1/2}e^{-i theta} the equations for (theta,y) agree with i zeta' = H_{conj zeta}. A monomial of degree m contributes a constant times r^{m-2} to each of the four parts. In (2.3) each part is a sum of exponentials in t with coefficients >= 0, hence convex. | | does not see constants (editorial remark).
8. **Lemma 5 (i), (ii). OK.** (1-tau-kap) <= (1-tau)e^{-kap} and n e^{-kap n} <= 1/(e kap). The ratio of the radii gives 16/9.
9. **Lemma 5 (iii), second derivatives. OK.** Terms {d_x d_x' G, F} lose kap, terms {G, d_x d_x' F} lose tau+kap >= sig/2. In {d_xG, d_x'F} the (theta,y) part gives kap^{-1}(sig/2)^{-1} without a factor N; the z part gives 2|X| because w >= 1. So the factor N appears once per bracket, as stated. Test: largest quotient left/right 2e-4.
10. **Lemma 5 (iv), (v). OK.** n steps with kap = sig/(2n), n^n <= e^n n!, |G|_{sig/2} <= (8/7)^2|G|_0. The flow for complex |t| <= 2 stays in D_w(s-sig/2,(1-sig/2)r), because the moves are at most sig/4 (theta), (sig/4)r^2 (y), (sig/4)r/w (z). So the Taylor series in t converges for |t| <= 1 and equals the sum of the brackets. The last estimate uses int_0^1 t^n/n! dt = 1/(n+1)!.

### Section 3 (Proposition 6)

11. **Are all resonance functions in (3.3)? OK.** The proof divides by: k.omega; -k.omega + s_1 mu_a and -k.omega + s_1 E_n (vectors); -k.omega + s_1 mu_a + s_2 mu_b in (1); -k.omega + s_2 E_m + s_1 mu_a in (2); -k.omega + s_1 E_n + s_2 mu_a in (3); -k.omega + s_1 E_n + s_2 E_m in (4). All are in (3.3) with nu, nu' in {mu_a} u {E_n}, for all signs. The number of functions is 1 + 4|X| + 16|X|^2 <= 21|Lam|^2.
12. **Monotonicity. OK.** If only xi_i changes and |k_i| = max|k_l|, then k.xi changes by |k_i||Delta|, k.(omega-xi) by at most |k_i||Delta|/8 (N1), two eigenvalues of A by at most |Delta|/4 together, E_n not at all. So the change is >= (5/8)|Delta| for any two parameters in Pi; no connectedness is needed. The slice has diameter <= 3.2 gam. (3.2) follows. Monte Carlo with shifts of the size that (N1) allows: the removed measure is 1.7 to 2.6 percent of the bound.
13. **Homological equation. OK.** Recomputed, and solved numerically with residual 1e-16. The k = 0 part of R is const + omega^.y + <z,M^z>, because (2.1) excludes z_x, z_xz_y and their conjugates for k = 0.
14. **Bootstrap (1) to (4). OK.** w is e-Lipschitz in |x-x'| (a <= 1), so passing between site weights and w_n = w(x_n) costs Q^C by (3.1). The losses are gam^{-1}, gam^{-2}, gam^{-2}, gam^{-3}. The eigenvectors of A are never used with weights, only the operator bound. The equation for B^T is the transposed one. Test on chains with up to 120 sites and weights up to e^{60}, M as large as (N2) allows, smallest divisor exactly gam = 1e-2, 1e-4, 1e-6: max w_xw_x'|B_xx'| is between 7/gam and 630/gam and does not grow with the length.
15. **Lipschitz constants. OK.** The equation for dB is right (recomputed). Its right side has weighted entries <= Q^C K gam^{-3}D|xi-xi'|, so dB costs gam^{-6}K. The small divisors at xi alone are used.
16. **Power count. OK.** |F| <= K^2Q^Ce^{0.94} <= e^{0.9} and Q^{kap_0/100}|F| <= e^{0.8} for large kap_0. The three parts of P_+ are e^{1.34-o(1)}, eta^{-2}e^2 = e^{1.4}, eta e = e^{1.3}. So |P_+| <= e^{1.25}. In exact polynomial algebra (b = 2, 3 sites) |P_+| is below e^{1.25} for e = 1e-6, 1e-8, 1e-10.
17. **Reality. OK.** F has i times real coefficients, so all brackets have again real coefficients, and M^ is real symmetric.

### Section 4 (scheme)

18. **Order of the constants. OK.** kap_0 (absolute, up to the powers of Q in Lemma 8), then kap_1 (d), then kap (d), then L_0 (all other data). There is no circle. All inequalities of the form "for L >= L_0" hold with every C = 10^8, kap = 90000 to 150000, lam = 10, eps = 1e-20 from L = 2^20 (d = 1) or 2^21 (d = 2, 3) on, for m <= 9; for larger m they become easier.
19. **(4.1), n_m <= 10. OK.** r_{m+1} <= e_m^{0.6}e_{m+1}^{2.4} and r_{m+1} >= e_{m+1}^{5.4}. (5/4)^{10} = 9.3 and e_m^8 <= e_{m+1}^2. s_{m-1} - s_m = 16 sig_m.
20. **Sites, (4.2). OK.** dist(B_i, Lam_{i-1}^+) >= 8R_{i-1} - 1. The balls B_i are disjoint, lie in Lam_i and do not touch its boundary. So no variable of Gam_m is opened at stage m (inner ones) or later (outer ones).
21. **Parameters. OK.** Lam_m\S_m contains no site of S, so H_{Lam_m\S_m} depends only on V off S and not on xi. v_i, f^{(i)}, M^{[i]} depend on xi_i and V on B_i' only.
22. **Lemma 7, T_m. OK.** Every term contains f_x or phi_x with |x-j| = l = R_{m-1}, so e^{-6l} against w <= e^{l+1}, and powers of R_m are harmless against e^{-5l}.
23. **Lemma 7, Y_m. OK.** The four parts have sizes rho^p, rho^{p+1/2}/r, rho^{p+1/2}/r, rho^p. The theta-derivative gains a factor r because |zeta|^2 does not depend on theta. For p = 1 the largest part is rho^{3/4} ~ r <= e_m^{1.8}. Without the remark on theta one would have rho^{p+1}/r^2 = r^{2/3}, which is still <= e_m^{1.2}. So p = 1 is not critical. The exponents were confirmed numerically (1.335, 1.001, 1.001, 1.353 for p = 1; text 4/3, 1, 1, 4/3).
24. **(4.3) at the first stage. OK.** Checked as an identity with random data for d = 1, 2 and p = 1, 2, 3 (error 5e-13).
25. **Lemma 8. OK.** {Gam_m,F} contains only F_{z_x} and F_{conj z_x} with x at the boundary of Lam_m. F has degree <= 2, so these are functions of theta, or linear in z (y times z has degree 3). All four parts of the norm are covered; the worst quotient is w(x')/w_m(x). The gain is a_m - a_{m+1} = 2^{-m-2} times 3R_m/4. The recursion x_{nu+1} <= 4q_nu^2(x_nu + vth) is right, and exp(-2^{-m-3}R_m) is far smaller than e_{m+1}^{14} = R_{m+1}^{-14 kap b_{m+1}}. The new terms contain z_x' with x' just outside Lam_m; these are inside Lam_{m+1} and are part of P_{m+1}. So later stages treat them like all other terms.
26. **(I_m) => (I_{m+1}). OK.** B_{m+1} does not meet Lam_m^+, so O_{m+1} changes no old term. The hopping between B_{m+1} and its complement splits into the part in H_{Lam_{m+1}\S_{m+1}} and T_{m+1}. The weights change from w_m to w_{m+1} = w_m^t, t < 1, by (2.3). The sum is 2e_{m+1}^2 + e_{m+1}/2 <= e_{m+1}.
27. **(N1), (N2) at all stages. OK.** The M^{[i]} have disjoint supports, so the smallness of eps does not depend on the number of modes. The old changes contribute sum 10 Q_{m'}e_{m'}.

### Proposition 9

28. **(F1). OK.** The events "candidate k is good" depend on V in disjoint balls.
29. **(F2). OK.** There are at most L^{2^m-1} <= R_m possible sets S_m, against failure probability R_m^{-2} each.
30. **(F3), conditioning. OK.** For a deterministic choice S_m the sets Pi_m, Pi_m^+ depend only on tau and on V off S_m. This includes the conditions (3.1) for all earlier stages, because Lam_{m'}\S_{m'} contains no site of S_m. Given V off S_m the V_{j_i} are independent, and the image of a set N under (v_1,...,v_{b_m}) has probability <= (2D_0)^{b_m}|N|. The union over all possible S_m removes the conditioning on "first good candidate". The exponent works for kap >= 100(C+2), C depending on d.
31. **From (F1)-(F3) to the claim. OK.** For the sites that were chosen all v_i^{-1} exist, and induction gives (xi_1..xi_{b_m}) in Pi_m^+ for all m.
32. **Measurability. OK.** G* is compact, all sets are given by countably many inequalities between measurable functions of (V,xi,tau).

### Section 5 (limit, Theorems A and B)

33. **One weight for all stages. OK.** On Lam_m^+ the weight exp(dist(x,S)/2) is a power < 1 of w_m and of w_{m+1}.
34. **(5.1), (5.2). OK.** Stages before m do not act on x outside Lam_{m-1}. The Cauchy estimate in t needs |Im theta| <= 1/2 + 1/4 < s_m. Convergence in l^2 is uniform in theta.
35. **The equation in the limit. OK.** The gradient of all terms except omega^m.y and P' vanishes at (theta,0,0). |E_m(theta)_x| <= 2e'A_x inside, r_{m+1}e' on the outer layer, 0 elsewhere. X_H is locally Lipschitz on l^2.
36. **Rational independence. OK.** Each k satisfies |k| <= K_{m,0} and lives on the first b_m modes for all large m. Then |k.omega| >= e_m^{1/100} - 20K_{m,0}e_m > 0. All k at once, without a further exceptional set.
37. **Injectivity, coefficients. OK.** (5.3) and c_i >= 9/10 give a contradiction for two different angles. The Fourier-Bohr coefficient has modulus >= rho_i^{1/2}(9/10 - 1/100). The frequency module is not finitely generated.
38. **Almost every V, (c), (d). OK.** Borel-Cantelli with L = 4^n; Fubini in (V,tau). The sites and rho_i^0 do not depend on tau.
39. **Decay. OK.** A_x <= C(1+|x|)^{-kap m} on Lam_m\Lam_{m-1} for Theorem A; exponential for Theorem B, because S is finite.
40. **Theorem B. OK.** b_m = min(m,b). When no mode is opened, only the error terms are treated. eps_0 does not depend on b by item 27.
41. **Section 6 (constants). OK**, except that "kap_0 depends only on d" and "eps_0 must give..." do not say how small eps_0 is.

## 4. Attempts to break the proof

**Does it prove too much?** I ran the argument on cases where the claim is false, unknown, or trivial. In each case it stops at a definite place.

| Case | Where the proof stops |
|---|---|
| Nonlinearity without gauge invariance | k = 0 terms z_xz_y with divisors E_n + E_m. They do not depend on the parameters, and (3.3) cannot be imposed on them |
| Bernoulli or other V without density | Lemma 1 (A_0), Lemma 3 (c), (F3) |
| Large eps, or no localization (periodic V, V = 0) | Lemmas 1 to 3; no good sites, no (3.1). For V = 0 the parameters are missing |
| All sites excited, or a set of positive density | The new ball must lie outside the old box, where V is fresh. With dense sites (I_m) => (I_{m+1}) and (4.2) fail |
| Actions of order one, or prescribed actions | (4.1) and Lemma 7 need rho_m <= e_m^{2.4} |
| Prescribed sites | (F1) uses the free choice of the candidate |

**Places that I attacked in particular.**

- *Resonance 2 omega_new - Omega_n - Omega_m* (the well-known obstruction). It is the case k = 2e_new in (3.3) and moves with speed >= 7/4 - 1/4 in xi_new, because H_{Lam_m\S_m} does not contain V at the new site. This is the main point of the proof, and it is right.
- *k = 0.* The divisors Omega_n - Omega_m are never needed, since conj(z_x)z_y stays in the normal form. The operator A = H_0 + M is never diagonalized with weights.
- *Hidden dependence of old quantities on new parameters.* Pi_m and F_{m,nu} depend on xi_1..xi_{b_m} and on V in Lam_m off S_m. A later site j_i lies outside Lam_m^+.
- *Hidden dependence of the probability estimate on the choice of the sites.* See item 30.
- *Loss of Lipschitz control because Pi_m is a Cantor set.* All Lipschitz constants are differences of two points of the set. No derivative in xi and no extension is used, except in Lemma 3 (c), where it is elementary.
- *Uniformity in m.* Tested with explicit constants (item 18).
- *p = 1, d = 1.* No special case.
- *A mode that decouples.* Fourier-Bohr coefficients are bounded below by a multiple of rho_i^{1/2} (item 37), so the infinitely many frequencies are really present in one solution.

## 5. Computations (folder `audit5/`)

| Script | Test | Result |
|---|---|---|
| `sec1.py` | Lemma 3 (b) and Lemma 4 with 60 digits, full quadratic form, d = 1, 2, 3; Lemmas 1, 2 by Monte Carlo; size of the constants in Lemma 3 | residual 1e-60; left/right 0.67 (Lemma 1), 0.16 and 0.07 (Lemma 2); constants up to 3e12 |
| `kamstep.py` | (2.2), (2.3), Lemma 5 (iii), one whole KAM step as polynomial algebra | all hold; residual 1e-16; P_+ below e^{1.25} by a factor of 10 or more |
| `bootstrap.py` | Weighted bounds for the matrix equation on long chains, smallest divisor exactly gam; measure (3.2) | 7/gam to 630/gam, no growth with the length; 1.7 to 2.6 percent of the bound |
| `params.py` | All inequalities "for L >= L_0" in logarithms, all C = 10^8 | hold from L = 2^20 or 2^21 on |
| `stage.py` | (4.3) at the first stage; O_m symplectic; exponents in Lemma 7 | error 5e-13; 1e-9; as in the text |

A simulation of the whole construction is not possible: the proof needs L >= 2^20 and extremely small eps.

## 6. Literature (searched on 22 December 2026)

I searched arXiv, the 96 papers in OpenAlex that cite Bourgain-Wang, OpenAlex by title, abstract and full text, and the web. **I found no earlier and no parallel proof for the random equation with hopping.**

### 6.1 The one open risk: Froehlich, Spencer and Wayne, J. Stat. Phys. 42 (1986) 247-274

Their paper gives infinite-dimensional tori for lattices with random frequencies. I could read only its first two pages. The sources disagree on whether Section 4.2 covers a hopping term.

For it:
- X. Yuan, arXiv:1212.4559, Section 1: their theorem "can also be applied to the discrete nonlinear Schroedinger equation with a random potential" (written with -Delta + v). "See Section 4.2 in [F-S-W] for details."
- Cong, Shi, Zhang, J. Stat. Phys. 2021: "The first rigorous result towards nonlinear AL for NLSE with i.i.d. random potential was obtained by" these authors.

Against it:
- Bourgain 2006, Theorem 1.1, quotes the result (from their companion paper in Lecture Notes in Phys. 262) with eps = 0, and poses the case eps != 0 as problem (b) right after it.
- Bourgain and Wang 2008: a KAM method "as outlined in, e.g., [FSW] is not feasible", because no Diophantine property of the eigenvalues is known.
- Albanese and Froehlich, Comm. Math. Phys. 116 (1988) 475-502, for the equation with hopping: quasi-periodic solutions "are certainly harder than those analyzed in this paper, though not hopelessly, difficult". They construct periodic solutions only.
- Johansson, Kopidakis, Aubry, arXiv:1007.1912: "only in a special family of modified random DNLS-type systems not including eq. (1)".
- Cong, Shi, Zhang, arXiv:2303.01077, the same authors as in the first list: the tori of full dimension "were constructed in the case eps = 0 for most v".
- Poeschel 2002 describes these results as harmonic oscillators with i.i.d. frequencies "subject to anharmonic coupling forces".

The second list is much stronger, and I believe that hopping is not covered. **But a person with library access should read Section 4.2 before anybody says "first".**

### 6.2 Finitely many frequencies, equation with hopping

Bourgain-Wang 2008; Zhao-Geng, JDDE 2011; Geng-Sun-Wang, J. Math. Phys. 64 (2023) 032701 (not quoted in the text) and Potential Anal. 2026; Liu-Wang, Comm. Math. Phys. 405 (2024) (d = 1, every disorder, every finite b); Shi-Wang, Forum Math. Sigma 2026; Liu-Shi-Zhang, arXiv:2502.16397; W.-M. Wang, Canad. Math. Bull. 2026; Hu-Sun, arXiv:2603.09243 (almost-periodic states "could then also be investigated"); Dong-Jian-Yuan, arXiv:2609.22808 and 2611.26634 (white noise on an interval).

### 6.3 Infinitely many frequencies, other systems

- Poeschel, CMP 127 (1990) and ETDS 22 (2002). The second paper has the scheme "open some more oscillators, apply the finite-dimensional theorem again, almost every potential, most amplitudes". `CONSTRUCTOR5` credits it. This credit is important and must stay.
- Bourgain, GAFA 6 (1996) and J. Funct. Anal. 2005; Chierchia-Perfetti.
- Fontich, de la Llave, Sire, J. Differential Equations 2015: almost-periodic breathers from oscillations at far-away sites (translation-invariant lattices, hyperbolic rest). Not quoted; related idea.
- Bottini-Corsi, arXiv:2612.20670 (13 December 2026): infinite lattice, twist, no random operator.
- Tong-Li, arXiv:2508.13501 (decaying couplings); Cong-Liu-Zhang-Zhao, J. Stat. Phys. 193 (2026) 132 (abstract only: tori of full dimension for every fixed V with short-range interactions; no hopping visible); arXiv:2404.09025, 2605.15928, 2607.10259, 2607.17254.

### 6.4 What is new

The existence result (Theorem A) is new as far as I can see, with the reservation of 6.1. The combination of these ingredients is also new to me: V at the new site as parameter while the normal operator H_{Lam_m\S_m} does not contain it, opening each mode in fresh potential outside the old box, and weighted bounds without diagonalizing the normal operator. The parameters V_{j_k} themselves are from Bourgain-Wang, the successive opening of modes is from Poeschel.
Theorem B should be presented as a by-product. For d = 1 Liu-Wang (2024) have every finite b at every disorder, with sites given by eigenfunctions.

## 7. Changes

**7.1 Required before publication (positioning; the proof is not affected)**

1. Name Bourgain's problem (b) of 2006 with the words "on a full set of frequencies" (tori of full dimension), and say that it stays open.
2. Section 4.2 of Froehlich-Spencer-Wayne must be read by a person. Until then "to our knowledge", not "first".
3. State the limits of 2.2 next to the theorem: tiny eps_0, sites that depend on V and are doubly exponentially sparse, tiny actions, existence only.
4. Add Albanese-Froehlich 1988, Geng-Sun-Wang 2023, Fontich-de la Llave-Sire 2015, Bottini-Corsi 2026 and Cong-Liu-Zhang-Zhao 2026. Tone down the novelty of Theorem B for d = 1.

**7.2 Recommended (one line each)**

1. Lemma 2: the spectrum of H_Lam is almost surely simple. (A multiple eigenvalue has for each x an eigenvector that vanishes at x, so it is in spec(K). Then use the argument that is already there.)
2. "e_1" denotes the first unit vector and also the first error size. Rename one of them.
3. | |_{s,r,w} does not see constants. Say so at the definition.
4. Prop. 6: kap_0 is absolute, d enters only through Q. In (F3) write the condition on kap: kap >= 100(C+2).
5. Lemma 8 uses Lemma 5 with N for Lam_m^+. The condition on kap_1 stands in "Stage m"; repeat it here.
6. Section 5: omega^m has b_m components. Say how it is continued to R^N (U_m does not depend on the other angles).
7. (d): Fubini needs joint measurability in (V,tau). The remark at the end of Prop. 9 is enough; refer to it.
8. The null set of V can be chosen independent of lam and p (2.2, item 6).
9. Say that eps_0 is not optimized and extremely small.

## 8. A sentence that I accept in public

> For the random nonlinear Schroedinger equation on Z^d with small fixed hopping (0 < |eps| <= eps_0) and every nonlinearity lam |u|^{2p} u, almost every potential admits arbitrarily small, localized solutions that are almost periodic in time with infinitely many rationally independent frequencies. For small hopping this answers the existence question that Bourgain and Wang left open in 2008. Bourgain's stronger question of 2006, about a full set of frequencies, stays open.

It must be accompanied by: "The proof was written and checked by AI agents; no person has checked it. The excited sites are chosen depending on the potential and are extremely sparse, and nothing is said about typical initial data."

I do not accept: "first" (before 7.1, item 2), "KAM tori for the random NLS" without "of infinite, but not full, dimension", "nonlinear Anderson localization", or any statement about the arithmetic of the eigenvalues based on this text.

## 9. Limits of this audit

- One AI auditor, one day. A person should read at least Prop. 6 with (3.3), Lemma 8, (F3) in Prop. 9, and the first paragraph of Section 5. An error is most likely there.
- The constants "C" were followed as powers. They were not computed, except in the scripts.
- Section 8 of the text (comments on the coordinator's sketch) is not part of the proof. I did not check its claims about other approaches.
