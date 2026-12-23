# P412 / P413, paper "Interaction-induced delocalization for two quasi-periodic particles in almost opposite potentials": hostile audit

This report was written by an AI agent that had no part in the constructor's, the first auditor's or the blind texts. No human has checked it. 22 December 2026.

**Verdicts**

- **Theorem 1 (almost opposite potentials): VALID WITH MINOR FIXES.**
- **Theorem 2 (opposite potentials): VALID.** Its proof needs no change. One paragraph of credit is required (F1).

I found no gap and no error in the proofs. The changed places (Lemma 4, the constants of Theorem 6, Sections 3.5 to 3.8) are correct. One auxiliary statement
is wrong as written: the constants in Theorem 11 also depend on L(a), hence on omega (F3). Theorems 1 and 2 are not affected.

**The three most serious issues**

1. **Missing credit (F1, F4).** W. De Roeck, A. Hannani, A. Lerose and N. Vandenbosch, arXiv:2602.23352v2 of 15 December 2026, prove dynamical delocalization
   for two particles with a real interaction in a linear potential by the argument of Theorem 2(b) (their Theorem 2.3 and Lemma 8.1). Their Lemma 7.1 also gives
   the countability of the exceptional u for fixed theta_1. For Theorem 1, Jitomirskaya's CV lists the manuscript of Bourgain, Jitomirskaya and Kachkovskiy as
   "Available upon request"; the paper does not say so.
2. **The only external input of Theorem 1 is cited from papers that state it without proof (F2).** Avila and Krikorian (Theorem 2.7) and Puig (Theorem 11) both
   refer to Eliasson 1992, who treats the Schroedinger equation in continuous time. There is a published proof for cocycles that covers what is needed: You and
   Zhou, Comm. Math. Phys. 323 (2013), Theorem 1.4.
3. **Theorem 11 states a wrong dependence of its constants (F3)**, two half-sentences are missing in proofs (F5, F6), and one arXiv number belongs to another
   paper (F7).

## 0. What was audited

- `papers/p412-two-interacting-quasiperiodic-particles.tex`, 71226 bytes, file time 10:19:29 UTC, sha256
  `fd8037fddff8a159b397fb374a4f3ac02867e61a94ae48b4dcd9b2f59d0fd7f0`.
- `papers/p412-two-interacting-quasiperiodic-particles.pdf`, 16 pages, same time, sha256 `f826abaf23e6d778b34347d9c9a2a5781153d32d6d00628459a2b8573441b386`.
- Sheets: P412 `problem.tex`, sha256 `f58d2bffdffba2d1e6883303914ff1fefe56b78629a0c738aa966519ba6555bd`; P413 `problem.tex`, sha256
  `90fb2d207dfebb1fea0120f309e6d55ade57dad1500f676f0f4b11e8aa159bcc`.
- "l. 140" means line 140 of the tex file. Numbers of theorems and formulas are those of the PDF.
- In this report v = cos 2 pi theta as in the paper, so the non-interacting spectrum lies in [-4-2 lambda, 4+2 lambda].

## 1. Claims as stated

**Theorem 1.** Let lambda > 0, omega Diophantine (||j omega|| >= gamma |j|^{-tau}, tau >= 1), U = u 1_{n1=n2}, |u| > 4+2 lambda. There is c > 0, which depends
only on lambda, omega and u: let zeta_* > 0, s_0 = c min(1, zeta_*) and ||theta_2 - theta_1 - 1/2|| <= s_0. (a) H(theta_1, theta_2) has non-trivial absolutely
continuous spectrum in (u, u+zeta_*) if u > 0 and in (u-zeta_*, u) if u < 0. (b) There are c_0, c_1, T_0 > 0, which depend on lambda, omega, u and
theta_2-theta_1 but not on theta_1, such that for all k and all T >= T_0 the average over 0 <= t <= T of the probability of |x-(k,k)| >= c_0 T is at least c_1.

**Theorem 2.** Let theta_2 = theta_1 + 1/2. (a) Known: u = 0, lambda > 2, omega Diophantine: bounded moments for a.e. theta_1. (b) For every omega there is a
countable E_* in [-4-2 lambda, 4+2 lambda] such that for u not in E_* and a.e. theta_1, all k and all p > 1, M_p(k,T) tends to infinity, also after a smooth
restriction to a window around the energy u. (c) For |u| > 4+2 lambda there is c = c(lambda, u) > 0 such that for all omega, theta_1, k, p > 1 and T >= c^{-2}:
M_p(k,T) >= (p-1)/(8p) (c T^{1/2})^{p-1}.

## 2. Do the theorems answer the sheets? Are they stronger than what is proved?

| Source | Paper | Judgement |
|---|---|---|
| Sheet P412: "...conjectured that there are some regimes where the addition of the interaction potential can generate some delocalized states (FIKS, that is, freed by interaction kinetic states), based on numerical evidence." | Theorem 1 for lambda > 2: a.c. spectrum and ballistic escape for every theta_1 and all theta_2 close to theta_1+1/2, while for u = 0 and a.e. pair of phases the spectrum is pure point and all moments are bounded | Partial answer. "Some regimes" is met for almost opposite potentials. The numerical evidence is about theta_1 = theta_2, which is not covered. PARTIALLY SOLVED stays |
| Sheet P413: "In the case where excluded energies belong to the non-interacting spectrum, the question of localization/delocalization remains largely open." | Theorem 5 with Remark 7: theta_2 = theta_1+1/2, f(0) outside a countable set, every energy window around f(0); inside the non-interacting spectrum if lambda > 6 and abs(f(0)) < 2 lambda-12 | Partial: only dynamical localization and only a null set of phases. OPEN stays |
| Bourgain-Kachkovskiy, Section 1: "for fixed u >> lambda and some subsequent choice of theta_1-theta_2 ~ pi (depending on u), the operator (1.1) has some non-trivial absolutely continuous spectrum in that interval" | Theorem 1(a) with zeta_* = 1 | Contained in Theorem 1 for Diophantine omega. The paper says that the result was announced |
| AMS abstract 1137-47-103: "...another regime where the difference between phases is close to pi/2, in which case the droplet band has some ac spectrum"; the band is localized for "large interaction and fixed difference between phases" | Theorem 1; localization is not treated, and Section 1.5 says so | Correctly reported. By Theorem 1 the difference 1/2 has to be excluded from the second statement (O1) |

Nothing in the statements is stronger than what is proved, except the sentence on constants in Theorem 11 (F3). The differences from the audited versions:

- *Every site (k,k), constants independent of theta_1 and k:* proved. K, E and the vectors y_phi come from the cocycle and do not depend on theta. theta and k
  enter only through kappa(theta_k) in (3.17), and this function is continuous, positive and has period 1.
- *The interval (u, u+zeta_*):* proved, since I_1 = [zeta_1/4, zeta_1] with zeta_1 <= zeta_*/2. It is sharper than the announced interval centred at u.
- *lambda > 0:* no restriction. -v(theta) = v(theta+1/2) shifts both phases by 1/2 and leaves theta_2-theta_1 unchanged.
- *s_0 linear in zeta_*:* proved, see step 17.
- *Condition with L(a) for general v:* proved. My tests with u only 0.3 above L(a) agree (Section 5).

## 3. Step-by-step check

### 3.1 The changed places

| No. | Step | Result |
|---|---|---|
| 1 | Lemma 4, set-up | OK. Pi G Pi = 0, and for a diagonal D the potentials act only on the diagonal, where V(n)-V(n)+W(n,n) = 0. For m = n+e the two remaining terms are D_m and -D_n, which is (2.3). So B and K = ker B* do not depend on V, W |
| 2 | Lemma 4(i) | OK. The diagonal part of (H_u-u)A = 0 is B*R = 0, the other part is BD + G_Q R = uR. P_K B = 0, so G_K R = uR. If R = 0, then BD = 0 and D = 0. Only this direction is used; E(V,W) may be larger than the set of eigenvalues |
| 3 | Lemma 4(ii) | OK. Matrix elements in a basis of K, powers and lim exp(-j(G-u)^2) are measurable in x. For fixed x the P_x(u) are mutually orthogonal, so the integrals over X sum to at most 1 over any finite F. Countable union over the basis, then a countable union of null sets |
| 4 | E_* in [-4-2 lambda, 4+2 lambda] | OK. If u is in E_*, then u is in E(V_x,0) for a set of x of positive measure, and E(V_x,0) lies in [s_-, s_+] |
| 5 | Theorem 6, identity before (2.12) | OK. Pi F = B*R and QF = BD-(u-G_Q)R give <D, Pi F> = <BD, R>, and R = (u-G_Q)^{-1}(BD-QF) |
| 6 | Bound for grad D | OK. ||BD||^2 = 2||grad D||^2 <= 8. With (u-G_Q)^{-1} >= (u-s_-)^{-1}: ||grad D||^2 <= (eps/2)(u-s_-)(1+2 sqrt 2/(u-s_+)) <= C_0 eps/2 |
| 7 | (2.12) | OK. D_k = mu(I)^{1/2}, and the mean of the two telescoping sums gives D_k^2 <= ||grad D|| ||D|| |
| 8 | Time average | OK. min(1, 4T^{-2}/(E-u)^2) > s means abs(E-u) < 2T^{-1}s^{-1/2}. The integral of s^{-1/4} over (0,1) is 4/3, so the bound is (4/3) C_0^{1/2} T^{-1/2} |
| 9 | c = C_0^{-1/2}/16 and (p-1)/(8p) | OK. (3l)^{1/2} times the norm is at most (4c C_0^{1/2})^{1/2} = 1/2; S_l <= (2p/(p-1)) l^{1-p} uses l >= 1; (1/4)/S_l gives the factor |
| 10 | u < s_- and Theorem 2(c) | OK. (-1)^{n+m} maps to (-V,-W,-u), and C_0 is symmetric. A larger C_0 makes c smaller, and both inequalities of (2.11) survive this |
| 11 | (R1) | OK. Angle at most arcsin(eta) <= pi eta/2, that is eta/4 turns; (1-t)R_x + tA is invertible for eta <= 1/2, so A is homotopic to a constant |
| 12 | (R2), (R3) | OK. Avila-Krikorian Section 2.2, Puig Proposition 10; the sign agrees with the case B = R_{j theta/2} |
| 13 | Theorem 15 (Eliasson) | OK as a statement; sources: F2. Details in Section 4 |
| 14 | (3.10) | OK. All four entries recomputed; det = 1 follows from (3.8) |
| 15 | p_0 >= beta/4 | OK. N_theta(u) >= beta/4 is applied to the indicator function of [1,l]; the rows are summable, so the error is O(1); equidistribution |
| 16 | (3.11), (3.12) | OK. After K_zeta the error in the upper right entry is C(eps+zeta_1^2)zeta_1^{-1/2}, in the lower left entry C zeta_1^{1/2} zeta_1^{1/2}. Both, and cos, sin of (zeta p_0)^{1/2}, fit into C(zeta_1+eps zeta_1^{-1/2}) |
| 17 | Choice of zeta_1, s_0 linear in zeta_* | OK. abs(varrho-vartheta) <= C(c_2^{1/2}+c_3)zeta_1^{1/2}, while vartheta varies by (zeta_1 p_0)^{1/2}/(4 pi) on I_1: both scale like zeta_1^{1/2}, so c_2, c_3 can be fixed once. This is not circular, because delta does not depend on gamma', tau'. min(c_2, zeta_*/2) >= (c_2/2)min(1,zeta_*) gives eps <= c_3 zeta_1. The condition zeta_1 <= nu_0/4 is forgotten: F5 |
| 18 | Lemma 16 | OK. For period 2 the multipliers are e^{pi i j omega}; mu = e^{+-4 pi i phi} would need 4 phi in Z + omega Z |
| 19 | Lemma 17 | OK. A_* has no real eigenvector, so it is elliptic and conjugate in SL(2,R) to a rotation. After R_{-j theta/2} the degree is 0; P = -1 would make it odd. So the period is 1 |
| 20 | Lemma 18, choice of K by compactness | OK. Z_mu is closed by Montel's theorem (bound mu, determinant 1, realness and (3.14) pass to the limit). The sets varrho(Z_mu) cover the Borel set F of full measure. {zeta(phi) <= t} is compact, so E is a Borel function |
| 21 | Lemma 18(i), (ii) | OK. F(theta+omega) X F(theta)^{-1} = R_phi. d_phi is not zero on R, because F^{-1} is real and invertible there. After d_phi(0) > 0 the vector is unique by Lemma 16, hence continuous in zeta(phi) |
| 22 | Lemma 18(iii) | OK. The degree of Z is zero, varrho(zeta') = phi' is the rotation number of the conjugated cocycle, and (R1) gives the Lipschitz bound. (R1) needs a right side of at most 1/2: F6 |
| 23 | W is bounded | OK. Decay e^{-kappa abs(j)/2 - pi r' abs(m)} of the Fourier coefficients and Parseval in n, uniformly in theta |
| 24 | (3.16) | OK. H_theta has finite range, so the case g(E) = E follows from (3.15); then polynomials, continuous functions, bounded limits |
| 25 | (3.17), kappa >= kappa_0 | OK. d_phi(theta) is not zero for real theta and |K| > 0; dominated convergence; period 1 |
| 26 | (a) | OK. For a null set S the set E^{-1}(S) is null by 22. The support lies in [u+zeta_1/4, u+zeta_1], inside (u, u+zeta_*) |
| 27 | (3.18) | OK. The image measure has a density of at most C_K e^{-kappa abs(j)/2} on an interval of length less than 1; Plancherel; at most 2l+1 values of n |
| 28 | (b) | OK. 2C_K(c_0+1/T) <= kappa_0^2/2 for the stated c_0 and T_0. So the average is at least kappa_0^2/(4 sup||chi||^2), and ||chi|| <= ||W||^2 |

### 3.2 The rest

| No. | Step | Result |
|---|---|---|
| 29 | (2.1), (2.2), Lemma 3 | OK. (-1)^{abs(m)} turns -A(n,m+e) into +psi(n,m+e); the power series converges in l^1 |
| 30 | Theorem 5, Step 1 | OK. Norm of the perturbation at most 4d(e-1); l^1 norm at most C(1+abs(s))^d; tr A_0 = g(u) = 1 |
| 31 | Theorem 5, Steps 2, 3 | OK. Mean ergodic theorem with 1_{u}(H_u) = 0; split of the trace; Cauchy-Schwarz in n and t; S_l is finite exactly for p > d |
| 32 | Theorem 2(a), (b) | OK. (1.5) for a.e. theta follows from the integrated bound of Jitomirskaya-Krueger, Corollary 1.2 |
| 33 | Theorem 1 from Theorem 11 | OK. w = a-a(.+s), ||w|| <= abs(s) ||a'||; the constants in (b) depend on s but not on theta_1 |
| 34 | Reduction to u > 0 | OK. -H_theta becomes the operator for (-a,-w,-u), L(-a) = L(a), H_theta is real |
| 35 | (3.2) | OK. All signs recomputed at (n,n), (n,n+1), (n+1,n) |
| 36 | Lemma 12 | OK. (i) Combes-Thomas with total error at most beta/2. (ii) M is close to its value at real arguments, N = M^{-1} decays, covariance under the diagonal shift. (iii) beta/2 <= z-G_Q <= 2u gives 1/u <= M <= 4/beta |
| 37 | Lemma 13 | OK. The three inverses act on bounded sequences, J*R = M grad D = f |
| 38 | (3.5) to (3.7) | OK |
| 39 | Lemma 14(i) | OK. In the scaled norm the map changes distances by a factor O(nu^{1/2}); the bounds (3.9) hold also for k < 0 |
| 40 | Lemma 14(ii) | OK. j_{n+1}-j_n = sum_m g_{nm}, S_{n+1}-S_n = -sum_m g_{nm}, S_n = sigma(theta_n) j_n. This uses the symmetry of N and that f_{n+1}-f_n is a multiple of D_{n+1} |
| 41 | Theorem 11, sentence on c | **ERROR in the statement (F3).** beta = u-L(a) enters all constants, and L(a) depends on omega. For fixed gamma, tau, u the number beta can be arbitrarily small. Theorem 1 says "depends on lambda, omega and u" and is right |
| 42 | Remarks 7 to 10 | OK. 4 lambda-8 <= 4+2 lambda+abs(E); Fatou's lemma; the Haar functions are complete and have the eigenvalues sum_{r<j} p_r < u |
| 43 | Remark 19 | OK. m steps of (3.12) give an error C(zeta_1^{1/2}+eps/zeta_1) and a rotation number of order 1. So the theorem of Avila, Fayad and Krikorian also gives s_0 linear in zeta_*, and Theorem 1 does not depend on the sources of Theorem 15 |
| 44 | Remark 20 | OK as a heuristic. The bands in my test close where it predicts |
| 45 | Abstract, Section 1 | OK. "Spreads ballistically" says slightly more than (b): O2 |

## 4. Eliasson's theorem

**What is stated.** Avila-Krikorian, Theorem 2.7: for (alpha, A) in R x C^omega(R/Z, SL(2,R)) assume alpha in DC(kappa,tau), rho(alpha,A) Diophantine with respect
to alpha, a holomorphic extension to a strip of width eps, and sup|A-A^| < delta = delta(kappa, tau, eps, A^) for a constant A^. Then (alpha, A) is reducible.
So it is about discrete time, one frequency and SL(2,R) cocycles. The Diophantine condition on rho is ||2 rho-k alpha|| >= kappa'(1+|k|)^{-tau'}. The smallness
does not depend on kappa', tau'. "Reducible" means a real analytic conjugacy on R/2Z. This is Theorem 15 with A^ = 1.

**It is not proved there.** The text after it is: "This theorem was originally proved in the case of differential equations, but the adaptation to our setting is
immediate."

| Reference | Time | What it gives |
|---|---|---|
| Eliasson, CMP 146 (1992), Theorem A | continuous, Schroedinger equation | rho Diophantine or rational; smallness free of the constants of rho. His Lemmas 2 and 3 treat general systems near constants |
| Puig, Nonlinearity 19 (2006), Theorem 11 | discrete | quoted; Remark 12: "it extends to the setting of Theorem 11" |
| Avila-Jitomirskaya, JEMS 12 (2010), Theorem A.1 | discrete | quoted; the case of discrete time is "carried out in the thesis of his student Sana Ben Hadj Amor" |
| Hadj Amor, C. R. Acad. Sci. Paris 343 (2006) 423-426, and CMP 287 (2009) 565-588 | discrete | announcement for Schroedinger cocycles (read), full paper (I read only the abstract) |
| **You-Zhou, CMP 323 (2013) 975-1005, Theorem 1.4** | **discrete** | **proof by embedding into continuous time and Hou-You, Invent. Math. 190 (2012). Every irrational alpha, rho Diophantine, ||A-R||_h < C min(h^{2 chi},1) e^{-12 pi h/(1+alpha)} with numerical C, chi. Part (2): reducible if limsup q_n^{-1} log q_{n+1} = 0** |
| Leguil-You-Zhao-Zhou, Camb. J. Math. 12 (2024) | continuous | "There is a parallel result for the quasi-periodic cocycle" |
| Cai-Chavaudret-You-Zhou, Math. Z. 291 (2019) | discrete | one KAM step with proof (Proposition 3.1); the usual iteration would give Theorem 15, but it is not stated there |
| Chavaudret-Marmi, J. Mod. Dyn. 6 (2012), Theorem 1.2 | continuous | **not suitable:** the smallness depends on rho |
| Marmi-Yoccoz, "Some open problems related to small divisors", Lecture Notes in Math. 1784 (2002) 175-191 | ? | a list of open problems; I could not get the text, and I would not cite it for a proof |

**Hypotheses where it is applied** (Lemma 17): omega satisfies (1.2); A^_zeta has period 1, is real on R, has determinant 1 and is holomorphic on the strip of width
r/2; sup|A^_zeta-1| < delta(gamma, tau, r/2) by (3.13); varrho(zeta) is Diophantine for almost every value. The possible period 2 of the conjugacy is allowed and
is removed in Lemma 17. All satisfied.

## 5. Computations (own code, one core, floating point)

Nothing contradicts the theorems. The code uses the original operator (1.1) in a strip |n_1-n_2| <= L with L between 3 and 5, or in a full square (`t8`, `t9`). `t1`
uses the commutator form (2.1); `t4` and `t5` test the cocycle against the operator.

| File in `audit-paper/` | Test | Result |
|---|---|---|
| `t1_lemma4` | Lemma 4 in finite volume, 5 choices of V, W | u is an eigenvalue of H_u exactly for u in spec(G_K): 250 of 250 values |
| `t2_thm6_spectral` | (2.12) and the bound for the time average, 10 cases, 11 sites each | largest ratio to the bound .426 and .239 |
| `t3_thm6_dynamics` | (2.11), lambda = 2.5, u = 12, T up to 6800 > c^{-2} = 6271; random V, u = 14, T up to 8000 | l^1 mass outside c T^{1/2} at least 34 (bound 1/2); moments at least 5.8e4 times the bound; trace conserved up to 2e-11 (6e-2 for random V, where the wave reaches the ends of the strip) |
| `t4_cocycle` | Lemmas 12 to 14 and (3.8), 6 pairs (s, zeta) | (3.8) up to 7e-16 while abs(det X-1) is up to 1.5e-2; the resulting psi solves (H-E)psi = 0 up to 3e-14 |
| `t5_normalform_rotation` | (3.12) for zeta_1 from .1 to .003, eps = .2 zeta_1 | the ratio to zeta_1+eps zeta_1^{-1/2} stays below 3.8. 2 varrho(zeta) equals the eigenvalue count of H below u+zeta, 7 cases, difference below 1e-4 |
| `t6_bands`, `t10_bands_other` | Theorem 1(a) with s = c zeta_*, periodic approximants with q up to 169, u = 12, -12, 16.3, 5.2, 9.1, 30 | for c = .01 and .02 the part of the one-sided interval that is covered by bands approaches 1 for small zeta_* (at zeta_* = .0125 it is at least .999). For c = .1, zeta_* = .4 it is 0, so c has to be small, as the theorem allows |
| `t11_other_v` | the same for a = lambda(cos 2 pi t + g cos(6 pi t+h)), u = L(a)+.3 | the same behaviour |
| `t7_ballistic`, `t9_strip_check` | Theorem 1(b), 11 pairs (theta_1,k), T = 300 and 1200, s = .003, -.006, 0 | average mass beyond .05T between .51 and .69 for all pairs and both T. Controls: 0 for s = .05, at most .003 for equal phases, at most .008 for u = 0. The strip agrees with the full square (T = 150: up to .011 at distance 5, up to 2e-5 from distance 20 on) |
| `t8_small_u` | Theorem 2(b), lambda = 2.5, u = .3, 1, 3 | second moment grows from T = 500 to 8000 (u = .3: 41 to 135); for u = 0 it stays near 14 |

## 6. Quotations, citations, credit, novelty

- All quotations are verbatim correct, and the theorem numbers are correct. I compared with the sources: Bourgain-Kachkovskiy, AMS abstract, Yu-Luo-Clark,
  Jitomirskaya 1999, Germinet-Jitomirskaya, Jitomirskaya-Krueger, Jitomirskaya-Krasovsky, Avila-Krikorian, Jitomirskaya-Simon, Damanik-Tcheremchantsev,
  Jitomirskaya-Schulz-Baldes-Stolz, Aizenman-Warzel, Froehlich-Schenker, Shepelyansky, Dufour-Orso, Avila-Fayad-Krikorian. The remark on the misprint
  theta_1 = theta_2 = 1/4 is right.
- Bibliographic data agree with Crossref. One arXiv number is wrong (F7).
- **De Roeck, Hannani, Lerose, Vandenbosch, arXiv:2602.23352v2.** N = 2, linear potential of slope 2h, interaction u on |x_1-x_2| = 1 with 0 < |u| < 2|h|, both
  particles start at 0. Theorem 2.3: the moments of order p > 1 are unbounded; Theorem 2.1: the spectrum is pure point. Proof (Lemma 8.1): bounded solution
  (-1)^{m_1} on m_1+m_2 = 0, conserved pairing, time averages tend to 0, Cauchy-Schwarz. With x_2 -> -x_2 this is the scheme of Theorem 5 with V(n) = -2hn, contact
  strength 0 and W = u on |n+m| = 1. The first version (26 February 2026) leaves the dynamics open. Their Lemma 7.1 with A = H_0 and B = -Q gives the countability in
  Lemma 4 for fixed V, W. Not there: quasi-periodic potentials, "for a.e. theta_1", a rate.
- The sentence "We found no earlier proof of delocalization for two quasi-periodic particles with a real interaction" stays true. Search until 22 December 2026
  (arXiv by subject and by author, web, the 22 papers that cite Bourgain-Kachkovskiy in OpenAlex): no other overlap. I found no public version of the manuscript of
  Bourgain, Jitomirskaya and Kachkovskiy.

## 7. Required fixes

`audit-paper/apply_fixes.py` contains the same texts. It applies them to a copy of the paper and stops if an old text does not occur exactly once. The result
compiles without warnings (16 pages).

**F1. Credit, l. 140.** Insert before "We found no earlier proof of delocalization for two quasi-periodic particles with a real interaction.":

```
An argument of the same kind for two particles with a real interaction is in a recent preprint of De Roeck, Hannani, Lerose and Vandenbosch \cite[Theorem~2.3 and Lemma~8.1]{DHLV26}. Their particles are in a linear potential and start at the same site. The moments of order $p>1$ are unbounded in time, although the spectrum is pure point. The proof uses a bounded solution on a line, the conservation of the pairing with it, the decay of the time averages and the Cauchy--Schwarz inequality, as in Section~\ref{subsec:growth} below. After the reflection $x_2\mapsto-x_2$ the two particles are in opposite potentials. That the energy of the bounded solution is not an eigenvalue is checked there directly, for an interaction that is weak compared with the slope of the potential. The general Lemma~7.1 of \cite{DHLV26}, which is used there for another purpose, also shows for fixed $\theta_1$ that $u$ is an eigenvalue of $H$ for at most countably many $u$. A rate as in (c) does not appear there.
```

and in the bibliography

```
\bibitem[DHLV26]{DHLV26} W.~De Roeck, A.~Hannani, A.~Lerose and N.~Vandenbosch, \emph{Stark localization of interacting particles}, arXiv:2602.23352v2, 15 December 2026. Theorem~2.3 is not in the first version of 26 February 2026.
```

**F2. Sources of Theorem 15, l. 472.** Replace everything after "It is important that $\delta$ does not depend on $\gamma'$ and $\tau'$." by

```
Eliasson proved a theorem of this kind for the Schr\"odinger equation in continuous time \cite[Theorem~A]{Eli92}. The version for cocycles is stated in \cite[Theorem~2.7]{AK06}, \cite[Theorem~11]{Pui06} and \cite[Theorem~A.1]{AJ10}, where $A$ can be close to an arbitrary constant matrix. These papers do not write out the proof for cocycles; according to \cite[Appendix~A]{AJ10} this was done in the thesis of S.~Hadj Amor. A published proof for cocycles, by embedding them into linear differential equations, is \cite[Theorem~1.4]{YZ13}. It contains Theorem~\ref{thm:eliasson}, because the number $\limsup_nq_n^{-1}\log q_{n+1}$ in part~(2) there, with the denominators $q_n$ of the convergents of $\omega$, is zero if $\omega$ is Diophantine. A different route is described in Remark~\ref{rem:routes}.
```

with

```
\bibitem[AJ10]{AJ10} A.~Avila and S.~Jitomirskaya, \emph{Almost localization and almost reducibility}, J. Eur. Math. Soc. \textbf{12} (2010), no.~1, 93--131; arXiv:0805.1761.
\bibitem[YZ13]{YZ13} J.~You and Q.~Zhou, \emph{Embedding of analytic quasi-periodic cocycles into analytic quasi-periodic linear systems and its applications}, Comm. Math. Phys. \textbf{323} (2013), no.~3, 975--1005; arXiv:1202.2911.
```

**F3. Constants of Theorem 11, ll. 336, 339, 361, 500.** Replace "$a$, $r_0$, $u$, $\gamma$ and $\tau$" by "$a$, $r_0$, $u$, $L(a)$, $\gamma$ and $\tau$" in ll. 339, 361 and 500.
In l. 336 replace "It does not depend on $\theta$, because $\omega$ is irrational." by "It depends on $\omega$, but not on $\theta$, because $\omega$ is irrational."

**F4. Credit, l. 136.** After "We know of no published proof, and we have not seen the manuscript." add

```
A curriculum vitae of Jitomirskaya\footnote{\url{https://www.math.uci.edu/~szhitomi/wvita.pdf}, file of September 2022, item~106; seen on 22 December 2026.} lists a manuscript of the three authors with the title \emph{Localization and delocalization for interacting quasiperiodic particles at large energies} under ``Preprints in the final stages of preparation. Available upon request''.
```

Whether to ask the two living authors for the manuscript before the paper becomes public is the owner's decision. I contacted nobody.

**F5. l. 496.** Replace "with small constants $c_2,c_3\in(0,1)$." by "with small constants $c_2\in(0,\nu_0/4]$ and $c_3\in(0,1)$."

**F6. l. 551.** Replace "By (R1), and because $\vphi$ and $\vphi'$ are in $(0,\frac14)$," by

```
If the last bound is at most $\frac12$, then (R1) applies, and because $\vphi$ and $\vphi'$ are in $(0,\frac14)$ we obtain the next estimate. Otherwise it is trivial, because $|\vphi-\vphi'|<\frac14$.
```

**F7. l. 646.** `arXiv:math-ph/0204005` is another paper. Replace it by `arXiv:math-ph/0405024`.

**F8. Provenance, l. 610.** Replace "All these changes were checked again during the writing, but they were not audited separately." by

```
All these changes were checked again during the writing. After that another AI worker audited the whole note, first of all these changes. It found the proofs correct up to minor points, which have been repaired (22 December 2026).
```

**F9. [BJK18], l. 620.** Replace "The file was not accessible to us; we read its text in a search result." by

```
Printed in Abstracts of Papers Presented to the American Mathematical Society \textbf{39} (2018), no.~2, p.~735. We read an archived copy of the file.
```

(Archived copy: web.archive.org, `www.ams.org/amsmtgs/2248_abstracts/1137-47-103.pdf`, sha256
`5f54c4c47fd2feaabb94b5413755c0cab73fb22ec84c9a83fe7b4ad98221fa3e`; the text agrees with the volume.)

## 8. The sheets: sentences that I accept

These texts are correct once F1 to F4 are in the paper. The status lines (PARTIALLY SOLVED for P412, OPEN for P413) and the label "partial progress, verified" can stay. The
present text of Theorem 1 on the P412 sheet is also correct, but weaker.

**P412, Theorem 1**

```
\emph{Theorem 1 (almost opposite potentials).} Let \(\lambda>0\), let \(\omega\) be Diophantine and let \(|u|>4+2\lambda\). There is \(c>0\), which depends only on \(\lambda\), \(\omega\) and \(u\), such that the following holds for every \(\zeta_*>0\), every \(\theta_1\) and every \(\theta_2\) with \(\|\theta_2-\theta_1-1/2\|\le c\min(1,\zeta_*)\).
\begin{itemize}
\item[(a)] \(H(\theta_1,\theta_2)\) has non-trivial absolutely continuous spectrum in \((u,u+\zeta_*)\) if \(u>0\), and in \((u-\zeta_*,u)\) if \(u<0\).
\item[(b)] There are \(c_0,c_1,T_0>0\), which depend on \(\lambda,\omega,u\) and \(\theta_2-\theta_1\) but not on \(\theta_1\), such that for every \(k\in\Z\) the wave packet \(\psi_t\) that starts at \(n_1=n_2=k\) satisfies
\[\frac1T\int_0^T\ \sum_{|x-(k,k)|\ge c_0T}|\psi_t(x)|^2\,dt\ \ge\ c_1\qquad\text{for all }T\ge T_0.\]
So the average over \(0\le t\le T\) of its \(p\)-th moment about \((k,k)\) is at least \(c_1(c_0T)^p\) for all \(p>0\).
\end{itemize}
```

**P412, Theorem 2:** the present text is correct and agrees with the paper. No change needed.

**P412, Ideas of the proofs.** Replace the two sentences on the theorem of Avila, Fayad and Krikorian and on the blind reconstruction by

```
Eliasson's reducibility theorem, in the form for cocycles (A.~Avila, R.~Krikorian, Ann. of Math. 164 (2006) 911--940, Theorem 2.7; a proof for cocycles is in J.~You, Q.~Zhou, Comm. Math. Phys. 323 (2013) 975--1005, Theorem 1.4), gives Bloch waves on a set of energies of positive measure. A theorem of A.~Avila, B.~Fayad and R.~Krikorian (Geom. Funct. Anal. 21 (2011) 1001--1019, Theorem 1.3) can be used instead, and the blind reconstruction uses neither of the two.
```

In the same paragraph "An orthogonality argument shows" describes the audited version. The paper uses another argument, so write "A compression argument shows".

**P412, credit.** After "we have not seen their manuscript." add

```
In S.~Jitomirskaya's CV of September 2022 a manuscript of the three authors, ``Localization and delocalization for interacting quasiperiodic particles at large energies'', is listed as available upon request.
```

and before "We found no earlier proof of delocalization for two quasi-periodic particles with a real interaction." add

```
W.~De Roeck, A.~Hannani, A.~Lerose and N.~Vandenbosch (arXiv:2602.23352v2, 15~December 2026, Theorem 2.3) use the same kind of argument for two interacting particles in a linear potential: the moments of order \(p>1\) are unbounded, although the spectrum is pure point.
```

**P412, "What the theorems do not say":** "\(s_0\) is not explicit" becomes "\(c\) is not explicit". "What stays open" is correct as it stands.

**P412, last line**

```
The proofs are in the paper \emph{Interaction-induced delocalization for two quasi-periodic particles in almost opposite potentials} (16 pages).
```

**P413:** the theorem and the other paragraphs are correct (Theorem 5 and Remark 7 of the paper). Add the sentence on De Roeck et al. to the credit paragraph, and replace the
last line by

```
The proofs are in the paper \emph{Interaction-induced delocalization for two quasi-periodic particles in almost opposite potentials} (16 pages), Theorem 5 and Remark 7.
```

**One sentence for lists:** "For two particles in almost opposite almost Mathieu potentials with a strong contact interaction there is absolutely continuous spectrum near the
interaction energy, and a positive part of a pair moves away ballistically (a result of this type was announced by Bourgain, Jitomirskaya and Kachkovskiy; we know of no
published proof). For exactly opposite potentials and almost every phase, all but countably many contact interactions destroy dynamical localization. Equal phases stay
open."

**Not acceptable:** "the FIKS conjecture is solved" or "proved"; any text without the condition on the phases or without the announcement; "this explains the numerical
results" (these have equal phases); "first proof" for Theorem 1 (write "we know of no published proof"); "new method" for Theorem 2(b); any statement on the type of the
spectrum in Theorem 2; for P413 "localization fails" without the word "dynamical".

## 9. Optional suggestions

- **O1.** l. 143, at the end: "; by Theorem~\ref{thm:ac} the difference $\frac12$ has to be excluded there."
- **O2.** Abstract, l. 53: "a pair that starts at one site spreads ballistically" -> "a positive part of a pair that starts at one site moves away ballistically".
- **O3.** Remark 10: cite [DHLV26, Theorems 2.1 and 2.3] as a natural example with pure point spectrum and unbounded moments.
- **O4.** Remark 19: add that this route also gives a condition that is linear in zeta_* (step 43).
- **O5.** The AMS abstract prints "close to pi/2". This is the opposite phase if the phase has period pi. One clause would prevent questions.
- **O6.** Physics of opposite fields: P. Prelovsek, O. S. Barisic, M. Znidaric, Phys. Rev. B 94 (2016) 241104 (arXiv:1610.02267); arXiv:2208.11731.

## 10. Limits of this audit

- Not seen: the manuscript of Bourgain, Jitomirskaya and Kachkovskiy; the blackboard of the 2019 lecture (I used the published abstract and the
  automatic transcript in `audit-2/refs/`); the full text of Hadj Amor 2009 and her thesis; Marmi-Yoccoz 2002; Yang 1989.
- I did not re-prove the external theorems (Eliasson, You-Zhou, Avila-Fayad-Krikorian, localization of the almost Mathieu operator). I compared their statements with their use.
- The computations illustrate the statements. They prove nothing about a.c. spectrum.
