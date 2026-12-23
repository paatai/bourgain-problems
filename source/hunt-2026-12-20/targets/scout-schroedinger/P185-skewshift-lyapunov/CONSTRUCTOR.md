# P185 (skew shift, small coupling): no lower bound for the zero-energy Lyapunov exponent that is uniform in the frequency

Author: scout-schroedinger (Cursor agent; this text is AI-generated). 22 December 2026. Status: complete proof modulo two cited refereed theorems of Avila (Acta Math. 2015). Audited on 22 December 2026 by a second AI agent (`AUDIT.md`: Theorems A and B valid with minor fixes, Theorem C and Corollary D valid); no human expert has checked it.

**The fixes of the audit are collected in Section 9, "Corrections after the audit". The marks [C1] ... [C10] in the text point to them; where a mark stands, Section 9 has priority over the text. The proofs are unchanged.**
In particular: Theorem A is to a large extent contained in published work, R. Han, W. Schlag, Adv. Math. 490 (2026), 110832, Theorem 1.7, for q >= 3, and J. Bourgain, S. Jitomirskaya, J. Stat. Phys. 108 (2002), Corollary 2, for q = 1 [C1, C2].

## 1. The question and what is answered

P185 (Bourgain 2004) asks for a positive Lyapunov exponent and localization for the skew-shift Schroedinger operator at every coupling lambda > 0. The precise form of R. Han, M. Lemm, W. Schlag ("Weyl sums and the Lyapunov exponent for the
skew-shift Schroedinger cocycle", J. Spectr. Theory 10 (2020), arXiv:1807.00233), Conjecture 1.1, is: for v_j = 2 cos 2 pi( binom(j,2) omega + j y + x ), omega irrational, L(lambda,E) > 0 for all lambda > 0 and all E. (The same for "omega irrational" in
P. Kielstra, M. Lemm, arXiv:1904.08871, Conjecture 1 [C9].) Han-Lemm-Schlag study E = 0 and write: "The Figotin-Pastur asymptotics [L(lambda,0) ~ c lambda^2 as lambda -> 0] are expected to hold if Conjecture 1.1 is true." [C6]

Answered here (the conjecture itself is **not** decided):

* Can L_omega(lambda,0) be bounded below by a positive function of lambda alone, for all irrational (or all Diophantine) omega? **No.**
* Do the Figotin-Pastur asymptotics hold at E = 0 for every irrational omega? **No** [C6]. They fail for topologically generic omega, whether or not Conjecture 1.1 is true. The same holds with lambda^2 replaced by any positive function of lambda.
* As a by-product: the main theorem of the unpublished preprint arXiv:1206.1362 (a positive lower bound at small coupling for a modified skew-shift potential, uniform in omega) is false as stated for r = 2 and 0 < g <= 1, and its proof has a gap (Section 5; exact scope in [C7]).

## 2. Statements

T_omega(x,y) = (x+y, y+omega) on T^2, T = R/Z; (x_j,y_j) = T_omega^j(x,y), so x_j = x + j y + binom(j,2) omega, y_j = y + j omega.

**(H)** f : T^2 -> R is continuous, **f(x+1/2, y) = -f(x,y)**, and there is h > 0 such that x -> f(x,y) extends holomorphically to a neighbourhood of {|Im x| <= h}, continuous in (x,y), with K := sup{ |f(x,y)| : |Im x| <= h, y in T } < infinity.

Examples: f = 2 cos 2 pi x (the skew-shift model); f = cos 2 pi x - cos 2 pi(x+y) (the model of arXiv:1206.1362 for r = 2).

H psi(j) = psi(j+1) + psi(j-1) + lambda f(x_j,y_j) psi(j). At E = 0 the transfer matrices are A(x,y) = [[-lambda f(x,y), -1],[1,0]] (rows), M_n = A(x_{n-1},y_{n-1}) ... A(x_0,y_0), and for **every** real omega

    L_omega(lambda) := lim_n (1/n) int int log||M_n|| dx dy = inf_n (1/n) int int log||M_n|| dx dy.                                                       (1)

(T_omega preserves Lebesgue measure, so the integrals are subadditive in n.) For irrational omega T_omega is ergodic, so L_omega(lambda) is the usual Lyapunov exponent at E = 0.

**Theorem A** [C1, C2]**.** Let f satisfy (H), let omega = p/q in lowest terms with **q odd**, and |lambda| < lambda_0(q) := 2 pi h/(q K). Then for every irrational y the exponent averaged over x vanishes [C4]; so L_{p/q}(lambda) = 0. For f = 2 cos 2 pi x one can take lambda_0(q) = 0.33/q.
If q = 1 and f(x,y) = 2 c(y) cos 2 pi(x+theta(y)) with |c(y)| <= 1 for all y, then L_0(lambda) = 0 for all |lambda| <= 1.

**Theorem B.** Let f satisfy (H).
(i) If q is odd and |lambda| < lambda_0(q), then L_omega(lambda) -> 0 as omega -> p/q. For f = 2 cos 2 pi x: L_omega(lambda) -> 0 as omega -> 0, for every 0 < lambda <= 1. In particular inf L_omega(lambda) = 0 over the irrational omega, and also over the Diophantine omega.
(ii) Let F : (0,1) -> (0,infinity) be any function. There is a dense G_delta set of irrational omega with  liminf_{lambda -> 0+} L_omega(lambda)/F(lambda) = 0.

**Theorem C.** Let f be continuous with f(x+1/2,y) = -f(x,y). For every irrational omega and every lambda in R, E = 0 belongs to the spectrum of H (for all (x,y)).
(For the cosine this is an immediate consequence of the known gap labelling, D. Damanik, J. Fillman, Z. Zhang, J. Spectr. Theory 13 (2023), Corollary 1.4: in a gap the integrated density of states lies in Z omega + Z, but by symmetry it equals 1/2 at E = 0. A direct proof is included.
It shows that Theorem B concerns an energy in the spectrum.)

## 3. Proofs

### 3.1 The symmetry excludes continuous invariant sections

Let D = diag(1,-1), S(x,y) = (x+1/2,y). S commutes with T_omega, and by (H)

    A(S z) = [[lambda f(z), -1],[1,0]] = - D A(z) D,        z in T^2.                                                                                   (2)

Identify the projective line with R/Z by t -> direction (cos pi t, sin pi t). Replace lambda by tau lambda, 0 <= tau <= 1. At tau = 0 the matrix is the rotation by pi/2, i.e. t -> t + 1/2. Let G_z : R -> R be the lift of the action of A(z) that is obtained from t -> t+1/2 by continuity in tau.
G_z is increasing, commutes with t -> t+1, and is continuous in z in T^2. D acts by t -> -t. Hence

    G_{Sz}(t) = 1 - G_z(-t)                                                                                                                              (3)

(both sides lift the same map by (2), they are continuous in tau, and at tau = 0 both are t + 1/2). For compositions along orbits, G^{(n)}_z := G_{T^{n-1}z} o ... o G_z, (3) and G(t+1) = G(t)+1 give by induction

    G^{(n)}_{Sz}(t) = n - G^{(n)}_z(-t).                                                                                                                   (4)

**Lemma 1.** (a) Let omega = p/q, q odd, y irrational, beta = q y, B(x) = M_q(x,y). There is no continuous u : T -> P^1(R) with B(x)u(x) = u(x+beta) for all x.
(b) Let omega be irrational. There is no continuous u : T^2 -> P^1(R) with A(z)u(z) = u(T_omega z) for all z.

*Proof.* (a) Since q is odd, binom(q,2) p/q = p(q-1)/2 is an integer, so T_omega^q(x,y) = (x + q y, y), and M_{nq}(x,y) = B(x+(n-1)beta)...B(x). Lift u to û : R -> R, û(x+1) = û(x) + k, k in Z. By continuity there is an integer m with G^{(q)}_{(x,y)}(û(x)) = û(x+beta) + m for all x.
Iterating, G^{(nq)}_{(x,y)}(û(x)) = û(x+n beta) + n m. So lim_n (1/n) G^{(nq)}_{(x,y)}(t) = k beta + m =: rho for t = û(x), hence for all t (monotone maps that commute with t -> t+1), and for every x. By (4), rho = q - rho. So 2 k beta + 2 m = q. As beta is irrational, k = 0, and then q = 2m is even. Contradiction.
(b) Write u(x,y) = k x + l y + psi(x,y) mod 1 with k, l in Z and psi : T^2 -> R continuous. By the homotopy tau -> 0, z -> A(z)u(z) is homotopic to u, whereas u o T_omega is in the class of k x + (k+l) y. So k = 0. With û(x,y) = l y + psi(x,y) on R^2 there is an integer m with G_z(û(x,y)) = û(x+y,y+omega) + m,
so G^{(n)}_z(û) = l(y+n omega) + psi(T^n z) + n m, and lim (1/n)G^{(n)}_z(t) = l omega + m for all z, t. By (4), 2(l omega + m) = 1. As omega is irrational, l = 0 and 2m = 1. Contradiction. QED

### 3.2 Proof of Theorem A

Two theorems from A. Avila, *Global theory of one-frequency Schroedinger operators*, Acta Math. 215 (2015), 1-54 (read in the journal version, Section 2.1, pp. 11-13 there [C3]; arXiv:0905.3902). For beta irrational and B real analytic on T with values in SL(2,C) let L(beta,B) be the exponent, B_eps(x) = B(x+i eps); eps -> L(beta,B_eps) is convex.

> Theorem 5: the acceleration lim_{eps -> 0+} (L(beta,B_eps) - L(beta,B))/(2 pi eps) is an integer.
> Theorem 6: assume L(beta,B) > 0. Then (beta,B) is regular (eps -> L(beta,B_eps) is affine near 0) if and only if it is uniformly hyperbolic.
> Remark 4: if B is SL(2,R)-valued, eps -> L(beta,B_eps) is even, the acceleration is >= 0, and (beta,B) is regular if and only if the acceleration is 0.

Fix y irrational and beta, B as in Lemma 1(a). B is real analytic in x and extends to a neighbourhood of {|Im x| <= h}. Since [[0,-1],[1,0]] is an isometry, ||A(x+i eps,y')|| <= 1 + |lambda| K for |eps| <= h, all y'. The imaginary part of x_j does not depend on j, so

    0 <= L(beta,B_eps) <= q log(1 + |lambda| K) <= q |lambda| K,        0 <= eps <= h.                                                                      (5)

If the acceleration at 0 were not 0, it would be >= 1, and by convexity L(beta,B_eps) >= L(beta,B) + 2 pi eps >= 2 pi eps for all eps in [0,h]; for eps = h this contradicts (5), because q|lambda|K < 2 pi h. So (beta,B) is regular. If L(beta,B) > 0, then (beta,B) is uniformly hyperbolic by Theorem 6, and its unstable direction is a
continuous map u : T -> P^1(R) with B(x)u(x) = u(x+beta) (it is real because B is real). This contradicts Lemma 1(a). So L(beta,B) = 0 for every irrational y. By (1) and dominated convergence, L_{p/q}(lambda) = (1/q) int_0^1 L(qy, M_q(.,y)) dy = 0.

For f = 2 cos 2 pi x and any h > 0, K = 2 cosh 2 pi h, so lambda_0(q) = (1/q) t/(2 cosh t), t = 2 pi h; t = 1.2 gives t/(2 cosh t) = 0.3313... > 0.33.

*The case q = 1, f = 2 c(y) cos 2 pi(x+theta(y)), |lambda c(y)| <= 1.* Put mu = |lambda c(y)|. If mu = 0 the exponent is 0. Otherwise 0 <= L(beta,B_eps) <= log(1 + 2 mu cosh 2 pi eps) for all eps >= 0. Suppose L(beta,B) > 0. By Lemma 1(a) and Theorem 6 the cocycle is not regular, so the acceleration is >= 1 and
L(beta,B) + 2 pi eps <= log(1 + 2 mu cosh 2 pi eps) for all eps >= 0. Let eps -> infinity: L(beta,B) <= log mu <= 0. Contradiction. QED

### 3.3 Proof of Theorem B

For fixed n, (omega,lambda) -> int int log||M_n|| is continuous. By (1) L_omega(lambda) is an infimum of continuous functions, so it is **upper semicontinuous** in (omega,lambda) in R^2. L >= 0 and Theorem A give (i): limsup_{omega -> p/q} L_omega(lambda) <= L_{p/q}(lambda) = 0. (Diophantine numbers are dense.)

(ii) For k = 1,2,... let U_k = union over lambda in (0,1/k) of { omega in R : L_omega(lambda) < F(lambda)/k }. Each set in the union is open by upper semicontinuity. U_k contains every p/q with q odd: take 0 < lambda < min(1/k, lambda_0(q)), then L_{p/q}(lambda) = 0 < F(lambda)/k. These rationals are dense, so U_k is open and dense, and the
intersection of all U_k with the irrational numbers is a dense G_delta. For omega in it and every k there is lambda_k in (0,1/k) with L_omega(lambda_k)/F(lambda_k) < 1/k. QED

### 3.4 Proof of Theorem C

Let omega be irrational. T_omega is minimal, so the spectrum Sigma of H_z does not depend on z in T^2. Suppose 0 is not in Sigma. Then ||H_z^{-1}|| = 1/dist(0,Sigma) for all z, by Combes-Thomas R_z := H_z^{-1} satisfies |R_z(n,m)| <= C e^{-c|n-m|} uniformly in z, and z -> R_z(n,m) is continuous (H_z is norm-bounded and strongly continuous in z).
Let E^s(z) be the space of all (psi(0),psi(-1)) for which the solution of H_z psi = 0 tends to 0 at +infinity. dim E^s(z) <= 1, because the Wronskian of two solutions is constant. For i = 1,2 the sequence phi_i = R_z(.,-i) satisfies H_z phi_i = 0 at all sites n >= 0 and decays, so w_i(z) := (phi_i(0),phi_i(-1)) is in E^s(z).
If w_1(z) = 0, then phi_1(-2) = 1 by the equation H_z phi_1 = delta_{-1} at the site -1; so R_z(-2,-1) = 1 = R_z(-1,-2) = phi_2(-1), and w_2(z) != 0. So E^s(z) is a line which depends continuously on z, and A(z)E^s(z) = E^s(T_omega z). This contradicts Lemma 1(b). QED

## 4. Remarks

1. Han-Lemm-Schlag warn that for rational omega the averaged exponent can be positive "because E = 0 lies in a spectral gap for some values of x,y", and that rational omega should be ignored. For odd q and small lambda this does not happen (Theorem A), and by semicontinuity the rational frequencies are not harmless for irrational omega close to them.
   For even q, Lemma 1(a) fails (then 2m = q is possible), and numerically L_{1/2}(0.15) = 0.022 > 0.
2. E = 0 is essential: the proof uses the symmetry (2). Nothing is claimed for E != 0.
3. Theorem B does not contradict the results of Han-Lemm-Schlag. They bound averages of ||M_n||^2 to second order in perturbation theory, i.e. an upper bound for L, and only their expectation about L itself is affected.
4. Consequence for a proof of Conjecture 1.1 at E = 0: every quantitative lower bound must depend on omega, already for each fixed lambda in (0,1] [C5].

## 5. The preprint arXiv:1206.1362

H. Krueger, *An explicit skew-shift Schroedinger operator with positive Lyapunov exponent at small coupling* (2012; only version 1 on arXiv; unpublished, and cited as such by Han-Lemm-Schlag; TeX source read). I found no correction or withdrawal [C7]. Theorem 1.1 there: for r >= 2, omega Diophantine (kappa = inf_q q^2 ||q omega|| > 0), g > 0 and
f = cos 2 pi x_r - cos 2 pi(x_r + x_{r-1}), one has L_g(E) >= (1/4) log(1+g^2) for |E| <= eps(kappa,g). Corollary 2.3: L_g(0) = (1/2) log(1+g^2).

**Corollary D** [C2, C7]**.** For r = 2 and 0 < g <= 1, L_omega(g) -> 0 as omega -> 0 (E = 0). So for all sufficiently small omega, in particular for some (almost all small) omega with kappa > 0, both statements are false.

*Proof.* For r = 2 the potential is g f(x_j,y_j) with f(x,y) = cos 2 pi x - cos 2 pi(x+y) = 2 sin(pi y) sin(2 pi x + pi y), which is of the form 2 c(y) cos 2 pi(x+theta(y)) with |c| <= 1 and satisfies (H). By Theorem A (q = 1) L_0(g) = 0 for g <= 1. Use Theorem B's semicontinuity argument at omega = 0. Almost every omega has kappa > 0 (Borel-Cantelli). QED

*Where the proof fails.* By (2.4) of the preprint with z = -1, the tridiagonal matrix -L* - M has diagonal entries alpha_{j-1} - alpha_j (j even) and the complex conjugate of alpha_{j-1} - alpha_j (j odd), alpha_j = lambda e^{2 pi i x_j}. These are not real. The proof of Corollary 2.3 starts with the identity
-(1-|lambda|^2)^{-1/2}(-L* - M) = Delta + V with V the *real part* of these entries. This is not an identity: -L* - M is not self-adjoint, and a solution of (-L* - M)psi = 0 need not solve H psi = 0. The step from the CMV operator to the Schroedinger operator in Theorem 3.1 has the same problem. The statement that 0 is in the spectrum is correct for r = 2, by Theorem C.
For r >= 3 I only claim the gap in the proof, not that the statement is false.

*Numerical check at a frequency that is not small* (multiprecision, `kruger_highprec.py`): omega = golden mean, g = 0.5: (1/n)E log||M_n|| = 0.0273 +- 0.0004 for n = 3000, which is an upper bound for L up to the sampling error; the preprint claims L >= 0.0558 and L = 0.1116.

**For the project:** the sheet of P185 lists "Kruger arXiv:1206.1362 (special examples)" as evidence for small coupling. This entry should be corrected.

## 6. What this does and does not settle

* It does not prove or disprove Conjecture 1.1 for any omega. For every irrational omega it is still possible that L_omega(lambda,E) > 0.
* It says nothing about almost every omega or about a fixed Diophantine omega: the generic set in Theorem B(ii) comes from Baire category, and I do not know its measure.
* It is about E = 0 only, and about the Lyapunov exponent, not directly about localization.

## 7. Numerical sanity checks (not part of the proof)

* `lyap_check.py` (double precision, 200 random (x,y)): L_{p/q}(lambda) for p/q = 0, 1/3, 2/5 and lambda = 0.3/q, 0.15/q is compatible with 0; for 1/2 it is positive.
* **Caution** [C8]**.** Double precision is unreliable for this question. In `lyap_check.out` the mean at omega = 0, 1/3, 2/5 does not decay with n. This comes from one sample with y within 3e-5 of 1/2 (`outlier_check.py`), where the computed exponent seems to converge to a positive value (0.19 for omega = 0, lambda = 0.3), which would contradict Theorem A.
  With 16000-bit arithmetic (`highprec_check.py`) the same products give 0.0008 at n = 110000 and 220000, and 6e-6 at n = 60000 for y = 0.501 + 1.4e-9 (double precision: 0.114). Reason: near y = 1/2 the norm grows to e^{70} ... e^{2760} and comes back, which rounding errors destroy. So values of L for the skew shift near E = 0 from double precision
  computations can be too large.

## 8. Sources

1. A. Avila, Acta Math. 215 (2015), no. 1, 1-54: Definition 3, Remark 4, Theorems 5, 6 (journal version read). Refereed.
2. R. Han, M. Lemm, W. Schlag, arXiv:1807.00233 (TeX read: Introduction, Section 2.1, remark on rational frequency). J. Spectr. Theory 10 (2020). Refereed.
3. D. Damanik, J. Fillman, Z. Zhang, J. Spectr. Theory 13 (2023), 297-318, Corollary 1.4 (read). Refereed. Used only for the remark after Theorem C.
4. H. Krueger, arXiv:1206.1362 (TeX read: Sections 1-3). **Not refereed; main theorem incorrect as stated, see Section 5.**
5. P. M. Kielstra, M. Lemm, arXiv:1904.08871, Conjecture 1 (read). Preprint version read [C9].

Literature search (22 December 2026, web) [C1: the statement on Theorem A in this paragraph is wrong]: no statement of Theorems A, B or of the problem in Section 5 found. The ingredients (semicontinuity, rational approximation, Avila's theorems) are standard, so a specialist may know Theorem B.

## 9. Corrections after the audit (22 December 2026)

Source of the corrections: `AUDIT.md` in this folder (sections quoted below). The proofs of Theorems A, B, C and Corollary D were found correct and are not changed. "Read" means: I opened the source myself at the place quoted; "auditor" means: quoted from `AUDIT.md`, not opened by me.

**[C1] Credit for Theorem A, q >= 3.** R. Han, W. Schlag, *Non-perturbative localization for quasi-periodic Jacobi block matrices*, Adv. Math. 490 (2026), 110832, arXiv:2309.03423 (arXiv version read at Theorem 1.7 and Remark 1.8), Theorem 1.7: "For any reduced rational p/q, q >= 3, there exists lambda_0 = lambda_0(p/q) > 0 such that the skew-shift operator
[potential 2 lambda cos(2 pi(x + ny + n(n-1)p/q))] has zero Lyapunov exponent for every y in DC [...] on the spectrum for 0 < |lambda| < lambda_0. The Lyapunov exponent here is averaged in x." Their frequency p/q is omega = 2p/q here, so all omega with odd denominator >= 3 are covered. Since E = 0 is in the spectrum (Lemma 1(a) excludes uniform hyperbolicity),
Theorem A for the cosine and almost every y, with a non-explicit lambda_0, is contained in it.
*What Theorem A adds:* the explicit bound 0.33/q, all irrational y, general f with (H), and a short proof. The same authors note (Remark 1.8) that energies E != 0 behave differently. *What is not in that paper:* the passage to irrational omega (Theorem B). So the sentence "no statement of Theorems A, B found" in Section 8 is replaced by: "Theorem A is essentially known; no statement of Theorem B was found."
Theorem B follows in a few lines from Theorem A and upper semicontinuity, so a specialist may regard it as known.

**[C2] Credit for q = 1.** J. Bourgain, S. Jitomirskaya, *Continuity of the Lyapunov exponent for quasiperiodic operators with analytic potential*, J. Stat. Phys. 108 (2002), 1203-1218, arXiv:math-ph/0110040, Corollary 2 (preprint read): for the potential lambda cos 2 pi(x + n omega), "L(E) = max(0, log(|lambda|/2)) for all E in sigma(H), all lambda and all irrational omega". With E = 0 in the spectrum of the almost Mathieu operator
this is the case q = 1 of Theorem A, and it proves Corollary D without Avila's theorems.
*Positive results for omega -> 0 at other energies:* J. Bourgain, *Positive Lyapounov exponents for most energies*, Lecture Notes in Math. 1745 (2000), 37-66, Proposition 5 (auditor, abstract only; also quoted as a theorem in H. Krueger, arXiv:0905.1791, which I read): for the cosine, small lambda and |omega| < eps(lambda) the exponent is positive for all E in [-2,2] outside a set whose measure tends to 0 as lambda -> 0. So for omega -> 0
the energy E = 0 is exceptional. No conflict: at E = 0 the exponents of the limiting almost Mathieu operators are 0.
*Physics forerunners of the mechanism* (a slowly varying phase; E = 0 extended for cos(pi alpha n^nu), 1 < nu < 2; effect of rounding errors): D. J. Thouless, Phys. Rev. Lett. 61 (1988), 2141; N. Brenner, S. Fishman, Nonlinearity 5 (1992), 211-235 (both: auditor).

**[C3]** Avila's Definition 3, Remark 4, Theorems 5 and 6 are in Section 2.1 (pp. 11-13) of the journal version. "Section 1.3" is the numbering of the arXiv version.

**[C4]** Old wording: "for every irrational y and all x-averages the exponent vanishes". Meant and proved: for every irrational y, the exponent averaged over x is 0.

**[C5]** Old wording: "must depend on arithmetic properties of omega (e.g. on the Diophantine constant)". This is not proved. For a fixed lambda the theorem only shows a dependence on the distance of omega to 0 and to the finitely many p/q with q odd, q < 0.33/lambda.

**[C6]** Han, Lemm and Schlag do not say for which omega they expect L ~ c lambda^2. Theorem B(ii) excludes the reading "for every irrational omega". It does not exclude the reading "for almost every omega" or "for a given Diophantine omega".

**[C7] Exact scope of the statement on arXiv:1206.1362** (AUDIT.md, Sections 6.3 to 6.7).
* *Proved:* r = 2, 0 < g <= 1, and all sufficiently small omega with kappa(omega) > 0 (almost every small omega): inequality (1.7) of Theorem 1.1 and formula (2.9) of Corollary 2.3 are false. How small omega must be is not explicit.
* *Not proved here:* that they fail for r >= 3, or at a given frequency. (The audit has a computer-assisted upper bound, unchecked by others, for the golden mean, r = 2 and g = 0.5, 0.8, 1, 2, and statistical evidence for r = 3.)
* *Also affected by the gap in the proof:* Theorem 3.1 of the preprint, which passes to the real part in the same way, hence Theorem 3.2 and the closing remark of its Section 3 on localization near E = 0 for r = 2. These are not shown to be false; they are not proved.
* *Still true:* 0 is in the spectrum for all r >= 2, g > 0 and irrational omega; and L_g(E) >= log(g/2) for all E (Herman), so (1.7) holds for g^2 >= 8 + sqrt(80).
* D. Damanik's survey (Ergodic Theory Dynam. Systems 37 (2017), 1681-1764, arXiv:1410.2445) repeats the result as Theorem 9.6.

**[C8]** The warning concerns exponents that are 0 or very small. It is no objection to published values such as those of Kielstra and Lemm: at the golden mean, lambda = 1/2, E = 0 the audit reproduces their value 0.0807.

**[C9]** P. M. Kielstra, M. Lemm: published in Commun. Math. Sci. 18 (2020), 1305-1314.

**[C10]** The repository ignores files `*.out`. Copies of the recorded outputs with names ending in `_out.txt` are in this folder.

**After these corrections the new part is:** Theorem B (at E = 0 no lower bound for the exponent that depends on lambda only, not even for Diophantine omega; failure of the law c lambda^2 for generic omega), Corollary D (error in arXiv:1206.1362), and in Theorem A the explicit constant, all irrational y, general f and the short proof. The status of P185 is unchanged (open).
