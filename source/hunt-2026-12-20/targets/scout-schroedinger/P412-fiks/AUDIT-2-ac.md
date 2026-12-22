# Hostile audit of CONSTRUCTOR-2-ac.md (P412, FIKS): Theorem 3 and Corollary 5

Auditor: independent referee agent (not the author, no contact with the author). 22 December 2026.
Audited text (final version; last check 09:12 UTC, unchanged): `CONSTRUCTOR-2-ac.md`, 31416 bytes, file time 08:23:26 UTC, sha256 `0bcea75265e7b8b9a53e59b3f84586a89fc4ae609b55921155cb9bf057b3497a`, and Section 3.1 of `CONSTRUCTOR.md` (21533 bytes, 08:04:52 UTC).
Protocol: `source/hunt-2026-12-20/AUDIT_PROTOCOL.md`. Scripts: `audit-2/`. Downloads: `audit-2/refs/` (not for commit).

## 0. Result

**Verdict: VALID WITH MINOR FIXES.** I checked every step by hand twice and found no error and no gap. Apart from the known localization theorems for u = 0, the proof uses one external theorem (Avila-Fayad-Krikorian); it is quoted and applied correctly.
Section 7 can also be based on a different, older theorem (Eliasson), see step 26, so the result does not hang on one reference.

The three most serious issues are not in the proof:

1. **Scope.** The theorem proves the literal sentence on the sheet ("there are some regimes ...") in the two-phase model of Bourgain-Kachkovskiy. It does not prove the regime on which the FIKS conjecture is based: the numerical works have both particles in
   the *same* potential (theta_1 = theta_2), and here theta_2 is close to theta_1 + 1/2 (almost *opposite* potentials). P412 stays "partially solved".
2. **Credit.** The statement is essentially the one announced by Bourgain, Jitomirskaya and Kachkovskiy in 2018-2019, including the open set of phase differences and the reduction to the diagonal. Sections 1 and 13 of the claim say something else and must be corrected.
3. **Wording.** The last sentence of Corollary 5 claims too much for general v (localization without interaction is known input only for the cosine), and a few constants are not specified (Section 6 below).

The public sentence that I accept is in Section 8.

## 1. Claim as stated

H_theta is the operator (1) on l^2(Z^2) with potential a(theta+n omega) - a(theta+m omega) + w(theta+m omega) + u 1_{n=m}; D(a) = max sigma(h) - min sigma(h) for h = Delta + a(theta+n omega).

* **Theorem 3.** omega Diophantine, |u| > D(a). For every zeta_* > 0 there is s_0 > 0 such that for all w with ||w||_{r_0} <= s_0 and every theta in T: (a) H_theta has non-trivial absolutely continuous spectrum in (u, u+zeta_*) if u > 0, in (u-zeta_*, u) if u < 0;
  more precisely, on a non-zero invariant subspace H_theta is the multiplication by a function E on L^2(K), |K| > 0, with |phi-phi'| <= C|E(phi)-E(phi')|. (b) There are k, c > 0, T_0 such that the time-averaged p-th moment of e^{-itH} delta_{(k,k)} is at least c(cT)^p for all p > 0, T >= T_0.
* **Corollary 5.** v = 2 cos 2 pi theta, lambda > 0, omega Diophantine, |u| > 4 + 4 lambda. There is s_0(lambda, omega, u) > 0 such that for all theta_1 and all theta_2 with ||theta_2 - theta_1 - 1/2|| < s_0 the operator H(theta_1,theta_2) has non-trivial absolutely continuous
  spectrum near u and ballistic pairs. If lambda > 1, then for a.e. (theta_1,theta_2) the operator with u = 0 has pure point spectrum and is dynamically localized, so the interaction creates the delocalized states. "The same holds" for every real analytic v with v(theta+1/2) = -v(theta) and |u| > D(lambda v).

## 2. Does it answer the sheet's question?

| Sheet P412 (`problem.tex`), verbatim | Corollary 5 |
|---|---|
| "They authors considered the almost Mathieu case v(theta) = cos(2 pi theta) and conjectured that there are some regimes where the addition of the interaction potential can generate some delocalized states (FIKS, that is, freed by interaction kinetic states), based on numerical evidence." Question: "FIKS conjecture: interaction-induced delocalization in the almost Mathieu two-particle model". | For the operator Delta + lambda(v(n_1 omega+theta_1) + v(n_2 omega+theta_2)) + u delta_{n_1 n_2}, v = 2 cos 2 pi theta, abs(u) > 4 + 4 lambda, every theta_1 and every theta_2 with dist(theta_2-theta_1-1/2, Z) < s_0: absolutely continuous spectrum near u and ballistic pairs. For lambda > 1 and a.e. phases the operator without interaction is localized. |

**The literal sentence: yes.** The source defines the model (its formula (1.1)) with two independent phases (theta_1,theta_2) in T^2. In this model there is a regime (lambda > 1, |u| > 4+4 lambda, a set of phases of positive measure) in which the operator without interaction is
localized and the interaction creates absolutely continuous spectrum. "Some regimes" and "some delocalized states" are both satisfied.

**The regime behind the conjecture: no.** I read the numerical papers. All differences:

| | Numerical works on FIKS | Corollary 5 |
|---|---|---|
| Phases | theta_1 = theta_2, one potential for both particles. Flach-Ivanchenko-Khomeriki (FIK, arXiv:1112.3847), eq. (2): eps_j = lambda cos(beta + 2 pi alpha j) for two bosons. Frahm-Shepelyansky (FS, arXiv:1509.02788): "V_1(x) = lambda cos(alpha x + beta)" for each particle | theta_2 near theta_1 + 1/2: the two potentials are almost opposite |
| Coupling | lambda_FIK = 2.5, i.e. lambda = 1.25 here. FIK: metallic region 3 <~ U <~ 15, lambda_FIK <~ 3. FS (Hubbard case): U = 4.5, 7.2, 7.8 | abs(u) > 4 + 4 lambda = 9 at lambda = 1.25. This overlaps the FIK region in (lambda,u), but not in the phases; the three FS values are below the threshold |
| Energies | FS, Hubbard case: E = -3.1, 1.8, -2.8, inside the non-interacting spectrum (my check `a6`: inside, or at distance 0.004 for U = 7.2). For longer interaction range FS also find energies outside | near u, outside the non-interacting spectrum |
| Mechanism | FIK: "resonant mixing of the noninteracting two particle eigenstates" | on the diagonal the two potentials cancel, the pair moves almost freely |
| Large interaction | FIK: "At even larger interaction strength the states become localized again." | delocalized for *every* u with abs(u) > 4 + 4 lambda, but only in a window s_0(u) of phase differences (expected size 1/(lambda abs(u))) |

For equal phases and strong interaction the pair band near u is even announced to be *localized* (AMS abstract 1137-47-103: the droplet band is localized for large interaction and fixed phase difference, "in particular, it covers the 'physical' regime of equal phases").
My runs agree (Section 4: theta_2 = theta_1, lambda = 1.5, u = 12: total band length 0.000000, no spreading). So Corollary 5 is not a proof of the observed effect.

In favour of the claim: two phases are natural in one of the physical derivations. In Shepelyansky, Phys. Rev. B 54 (1996) 14896 (cond-mat/9609134), eq. (3) is exactly this two-phase model, and beta_1, beta_2 are the transverse momenta of two particles on a two-dimensional lattice with magnetic flux.
But the localized phase was studied there with beta_1 = beta_2 and U <= 1 ("In the localized phase interaction gives only a decrease of localization length").

**P413** (localization or delocalization at excluded energies *inside* the non-interacting spectrum): not touched by this claim. The author says so.

**Recommended status.** P412: PARTIALLY SOLVED, as before; the entry "this partial confirmation is only announced" can be replaced by "announced by Bourgain, Jitomirskaya and Kachkovskiy; a proof is given here". P413: OPEN.

## 3. Step-by-step check

Notation of the claim. "OK" means: I derived the step again and agree. Labels (a)-(j) refer to the list of fixes in Section 6.

**Reduction and conventions**

1. *Corollary 5 from Theorem 3.* **OK.** lambda v(m omega+theta+1/2+s) = -a(theta_m+s) = -a(theta_m) + w(theta_m), w = a - a(.+s). sigma(h) lies in [-2-||a||, 2+||a||], so D(a) <= 4 + 2||a|| = 4 + 4 lambda. For a general v the bound ||w||_{r_0} <= C|s| needs a slightly larger strip: fix (a).
2. *Commutator form (2) and the identities (3)* (Section 3 and Section 3.1 of `CONSTRUCTOR.md`). **OK.** Also checked in exact arithmetic (`a7`). J*J = 2.
3. *Reduction to u > 0.* **OK.** H -> -H and conjugation by (-1)^{n+m}; D(-a) = D(a) because sigma(Delta-a) = -sigma(Delta+a).

**Section 4 (the effective equation)**

4. *Spectrum of G_{Q,theta}.* **OK.** For w = 0, theta real, G_theta = [h_theta, .] has spectrum in [-D(a), D(a)], and a compression of a self-adjoint operator does not leave the convex hull of the spectrum.
5. *(4), exponential decay for complex phases and small w.* **OK.** The hopping part changes under conjugation with e^{kappa rho} by at most 4(e^kappa-1); the complex phase and w change a multiplication operator by O(r + s_1). With rho = min(|x-x_0|, L) the conjugation is by a bounded operator with
   bounded inverse, and the constant C does not depend on L, so L -> infinity is allowed. "At least d/2" needs d_1 <= d/2: fix (d).
6. *Symmetry, positivity and invertibility of M_theta(z).* **OK.** The kernel of G_{Q,theta} is symmetric, also for complex theta, so M is symmetric. For real theta, z: (z-G_Q)^{-1} >= 1/(z - min sigma(G_Q)) > 0, hence M >= 2/(z - min sigma(G_Q)). The complex case is a perturbation. N = M^{-1} decays exponentially (Combes-Thomas).
7. *Covariance (5), Lipschitz bounds in z and w.* **OK.** Resolvent identity.
8. *Lemma 1.* **OK.** Off-diagonal part: (E-G_Q)R = J nabla D. Diagonal part: diag[Delta,R] = nabla* M N f = nabla* f. All sums converge absolutely for bounded D, f.

**Section 5 (cocycle)**

9. *(8) implies (6) for every orbit.* **OK.** The second row of (7) is the second equation of (6) with index n+1. det T = 1+q is not 0, so negative k are allowed.
10. *Scaling and bounds (9).* **OK.** With Lambda = diag(1, nu^{-1/2}): X = I + O(nu^{1/2}). C_2 depends only on sup|P| once C_* nu^{1/2} <= 1, so the choice of C_*, then nu_0, is not circular.
11. *Contraction.* **OK.** In the norm ||q|| + nu^{1/2}||p|| the constant is 2C nu^{1/2}. Real-valuedness and continuity in zeta follow from uniqueness.
12. *Lemma 3.* **OK.** g_{mn} = -g_{nm} because N is symmetric. S_{n+1}-S_n = sum_{k>n} g_{kn} - sum_{m<n} g_{nm} = -sum_m g_{nm}, and j_{n+1}-j_n = +sum_m g_{nm}. The double sum converges absolutely because the number of pairs k >= n > m with k-m = l is l and N decays exponentially faster than (9) grows. S_n = sigma(theta_n) j_n is
    the Cauchy-Binet formula. sigma = O(nu) by (9).
13. *Passage to SL(2,R).* **OK.** g = (1+sigma)^{1/2} is well defined for ||sigma|| < 1; det calA = g(theta+omega)^2 det T/g(theta)^2 = 1.

**Section 6 (normal form)**

14. *p_0 > 0.* **OK.** N >= 1/||M|| as an operator, tested on 1_{[1,L]}, and equidistribution.
15. *(10).* **OK.** b does not depend on zeta_1. Entry (2,1) of calA is -zeta + O(zeta_1^2) because w = O(zeta_1^2) and zeta q = O(zeta_1^2); after conjugation with K_zeta the error is O(zeta_1^{3/2}); the entry (1,2) has the error O(zeta_1^{1/2} zeta_1^{1/2}) = O(zeta_1); the diagonal has the error O(zeta_1). This is the point where
    ||w|| <= zeta_1^2 is used.
16. *(11).* **OK.** R_{-vartheta} is a constant real rotation (norm 1), so m = ceil(zeta_1^{-1/2}) factors give the error O(m zeta_1).
17. *Rotation number.* **OK.** Only continuity in zeta and |varrho+vartheta| <= C zeta_1 are used; monotonicity is not needed and not claimed. m vartheta(zeta) runs through an interval of length m (p_0 zeta_1)^{1/2}/(4 pi) >= p_0^{1/2}/(4 pi), and the error is m C zeta_1 = O(zeta_1^{1/2}). So the length l_0 does
    **not** depend on zeta_1. Confirmed numerically: m varrho runs from -0.184 to -0.368 for zeta_1 = 0.01, 0.0025, 0.000625 (Section 4).

**Section 7 (the theorem of Avila, Fayad, Krikorian)**

18. *Is the theorem quoted correctly?* **OK.** I read the TeX file of arXiv:1001.2878. The text before the theorem says "In the theorem alpha is only supposed to be irrational", the class is defined by "||2 q_i rho|| > eps max{q_{i+1}^{-nu}, q_i^{-tau}}" for every i, and the constant is
    "epsilon = epsilon(tau,nu,eps)".
19. *Is epsilon independent of alpha?* **OK.** The authors use this uniformity themselves: Theorem 1.3 is applied in the proof of their Theorem 1.2 with one smallness condition for all alpha, and the footnote to Theorem 1.2 says that the measure of the good energies "converges (uniformly on alpha) to 4". I also followed the constants in the proof:
    Proposition 3.1 has a constant C(h_*,eta,M) "for any irrational alpha"; the thresholds J and T in Section 4 depend on (h_*,D,eta,eps,nu,tau) only; in Section 5 the first denominator satisfies Q_{n_0} <= T^{A^4} with T, A independent of alpha, and epsilon is taken small "depending on h, eps, tau, nu".
    So epsilon may depend on h too (the author says this); h = r/3 is fixed, so this is harmless. Two details of the preprint: Section 5 assumes eps < h/2 and loses a strip of width eps, see fix (e); and at the beginning of Section 4 the class is written with ||q_n rho|| instead of ||2 q_n rho||. This is a misprint (the proof needs R_{2 phi} - id invertible);
    the claim uses the correct class.
20. *Application to (m omega, Ahat^{(m)}).* **OK.** m omega is irrational, Ahat^{(m)} is real-symmetric, holomorphic on Delta_{r/2}, homotopic to the identity, and O(zeta_1^{1/2})-close to a rotation, with a constant that does not depend on m. The order of choices is right: eps from l_0, then epsilon, then zeta_1.
21. *Measure of the complement for the frequency m omega.* **OK.** |{rho : ||2 q rho|| <= delta}| = 2 delta, and q_{i+2} >= 2 q_i for every irrational number. I get C_A <= 2(2/(1-2^{-1/4}) + 4) < 34, with no dependence on m.
22. *Lemma 4.* **OK.** calC(theta+m omega) R_{rho_*} = R_{rho_*} calC(theta) follows from the cocycle identity. The part of calC that commutes with rotations is invariant under theta -> theta + m omega, so it is constant. The other part satisfies C_2(theta+m omega) = R_{2 rho_*} C_2(theta), and it is 0 by condition (ii).
    B_1 is homotopic to the identity (||B - id|| < eps, and c is a function on T), so there is no shift of the rotation number by a multiple of omega.
23. *Size of the good set.* **OK.** The interval m varrho(I_1) contains an interval of length l_0 <= 1/2, on which m phi -> m phi mod 1 is injective; so |F_g| >= (l_0 - C_A eps)/m >= l_0/(2m). The set excluded by (ii) is countable.

**Section 8 (Bloch waves, wave packets)**

24. *zeta(phi) and y_phi are measurable.* **OK.** {zeta(phi) <= c} = varrho([zeta_1/4,c]). 2 phi is not in omega Z + Z (otherwise 2 m phi would be in m omega Z + Z), so e^{2 pi i phi} is a simple eigenvalue and the ergodic projection has rank one. d_phi is not identically 0. Lusin and a density point give K with |K| > 0.
25. *W bounded, bounded below, intertwining.* **OK.** (14) is Plancherel on an interval of length < 1. (15) follows from holomorphy of rho_{phi,l}. The lower bound uses equidistribution (uniform in theta) for the *fixed* function |d_{phi_0}|^2, and L, c_1 are chosen before eta. So everything holds for **every** real theta, and K, E do not depend on theta.
26. *Remark: a second route for Section 7.* For fixed Diophantine omega the iterate is not needed. Eliasson's theorem in the discrete form of Avila-Krikorian, Ann. of Math. 164 (2006), Theorem 2.7 (read), says: if alpha is in DC(kappa,tau), rho(alpha,A) is Diophantine with respect to alpha, and
    sup|A - Ahat| < delta(kappa,tau,strip,Ahat) for a constant Ahat in SL(2,R), then (alpha,A) is reducible. delta does not depend on the rotation number. By (10), Ahat_zeta = I + O(zeta_1^{1/2}) on Delta_{r/2}, so the theorem applies with the constant matrix I to every zeta in I_1 for which varrho(zeta) is Diophantine with respect
    to omega. varrho(I_1) contains an interval of positive length, and almost every number is Diophantine with respect to omega. This gives the conclusion of Lemma 4 on a set of phi of *full* measure in that interval (the constant matrix is elliptic because 2 varrho is not in omega Z + Z; the conjugation can be made 1-periodic and homotopic to the identity
    by a factor R_{k theta/2}; the width of the strip may depend on zeta, which only changes kappa_3 in the measurable choice). Sections 8-10 do not change. I recommend that the author adds this route or replaces Section 7 by it: it is shorter, and it removes the question about the uniformity in alpha.

**Section 9 (absolute continuity)**

27. *(16).* **OK.** Derived again and checked in exact arithmetic with random symmetric kernels (`a7`).
28. *q_0 is not 0.* **OK.** det[y, conj y] = |c|^2 det(Z^{-1}) 2i, because Z is real on R.
29. *(17).* **OK.** The integer n exists, |J_n - J_0| >= 1.6 |q_0|, and n <= 1/(2|phi-phi'|). All suprema are uniform for phi, phi' in K.
30. *Why (17) gives absolutely continuous spectrum.* **OK.** E is injective on K and its inverse is Lipschitz, so the preimage of a Lebesgue null set is a null set; hence every spectral measure of M_E on L^2(K) is absolutely continuous. ran W is not {0}. This is a rigorous substitute for "dE/dphi is not 0".

**Section 10 (ballistic pairs)**

31. *Steps 1-5.* **OK.** P_W delta_{(k,k)} is not 0 for some k because the diagonal of Wa is not 0. The density of mu_chi is bounded because a is bounded and (17) holds. |h_x|^2 <= (d mu_x^{ac}/dE)(d mu_chi/dE) gives a bound for int |<delta_x, e^{-itH} chi>|^2 dt that is uniform in x. (18) is correct and avoids the usual problem with the part of
    delta_{(k,k)} outside ran W. The numbers 1/16 + 1/16 + 3/8 <= 1/2 fit. k, c, T_0 may depend on theta: fix (c).

**Corollary 5, input for u = 0**

32. *Known theorems.* **OK for the cosine.** Jitomirskaya, Ann. of Math. 150 (1999) 1159-1175 (read: abstract and Theorem 1): for Diophantine omega, a.e. theta and coupling above 2 (here lambda > 1): only pure point spectrum with exponentially decaying eigenfunctions. Jitomirskaya-Krueger, CMP 322 (2013), Corollary 1.2 (read):
    int_0^1 sup_t |<delta_l, e^{-ith} delta_k>| d theta <= C e^{-gamma|k-l|} for lambda > 1. Since H = h_{theta_1} (x) 1 + 1 (x) h_{theta_2} for u = 0, both properties pass to the two-particle operator for a.e. (theta_1,theta_2), and also for a.e. theta_1 on each line theta_2 = theta_1 + 1/2 + s. "Almost every" cannot be replaced by "every"
    (for a dense G_delta of phases the spectrum is singular continuous). For **general v** the condition lambda > 1 has no such meaning: fix (b).

Result: 31 numbered steps OK, one remark, no GAP, no ERROR.

## 4. Computations rerun

**Scripts of the author.** I ran `cocycle_check.py`, `band_measure.py`, `band_measure_large.py`, `band_measure_u.py` again in a separate folder. All four outputs are identical to the `.out` files, byte by byte, and the table in Section 12 agrees with them. They are sanity checks, as the author says.

**My own code** (`audit-2/`; other algorithms than the author: resolvent by a layer recursion, exact rational arithmetic, Chebyshev time evolution). Parameters: lambda = 1.5 (threshold 4 + 4 lambda = 10), golden mean, unless stated.

* `a7_exact_identities.py` (exact rational and symbolic): identities (2), (3), J*J = 2; conservation law of Lemma 3 and formula (16) for random symmetric kernels; the error O(zeta_1) in (10). All true.
* `a1_lemmas_complex.py` (complex phases Im theta = 0, 0.03, 0.06, which the author did not test): N symmetric (3.5e-17), |N_{n,n+k}| from 5.9 down to 1.8e-13 for k = 0..8, min Re M >= 0.16, covariance 2.7e-15. Fixed point (8) in five cases (u = 12, -12, 10.5; also complex zeta): residual <= 5.3e-12. Lemma 3: residual <= 2.6e-13, while
  sup|q| is 1.7e-4 to 2e-3.
* `a2_normalform_bloch.py`: p_0 = 5.3314. Normal form on Im theta in {0, +-0.03}:

| zeta_1 | m | norm(Ahat - R)/zeta_1 | norm(Ahat^(m) - R)/zeta_1^{1/2} | m varrho at zeta_1/4 and at zeta_1 |
|---|---|---|---|---|
| 0.04 | 5 | 4.03 | 1.21 | -0.1843, -0.3716 |
| 0.01 | 10 | 3.59 | 0.97 | -0.1839, -0.3685 |
| 0.0025 | 20 | 3.39 | 0.90 | -0.1838, -0.3677 |
| 0.000625 | 40 | 3.30 | 0.88 | -0.1837, -0.3675 |

  The length 0.184 = p_0^{1/2}/(4 pi) does not depend on zeta_1. Bloch waves for s = 0, 0.001, 0.002: multiplier of modulus 1 up to 4e-15, exponentially decaying Fourier coefficients, |HA - EA| <= 1.2e-14. Formula (16): residual 2.5e-15 with |J_n| = 0.0876; |zeta-zeta'|/|phi-phi'| = 0.551 against 0.544 from (10).
* `a3_bands.py` (original gauge, total length of the pair bands near u for rational approximants p/q). For s = 0 the lower edge is u (error 2e-15) and E - u = kappa^2/(q^2 p_0) near the edge.

| u | s = theta_2-theta_1-1/2 | 5/8 | 8/13 | 13/21 | 21/34 | 34/55 |
|---|---|---|---|---|---|---|
| 12 | 0 | .644698 | .644371 | .644269 | .644307 | .644292 |
| 12 | 0.002 | .572119 | .569256 | .569309 | .569251 | .569269 |
| 12 | 0.01 | .348222 | .332060 | .333018 | .332247 | .332499 |
| 10.2 | 0.002 | .672634 | .667092 | .666887 | .666814 | .666822 |
| 12 | 0.05 | .000589 | .000006 | 0 | 0 | 0 |
| 12 | 1/2 (equal phases) | .000001 | 0 | 0 | 0 | 0 |

* `a4_dynamics.py` (start at (0,0), T = 1000; second moment M2 of the centre of mass, and mean mass in the region |n|+|m| >= T/10):

| u | s | M2 at t = 125, 250, 500, 1000 | growth exponents | mass far away |
|---|---|---|---|---|
| 12 | 0 | 870, 3434, 13622, 54183 | 1.98, 1.99, 1.99 | .813 |
| 12 | 0.002 | 699, 2741, 10795, 42778 | 1.97, 1.98, 1.99 | .788 |
| -12 | 0.002 | 718, 2812, 11068, 43903 | 1.97, 1.98, 1.99 | .795 |
| 10.2 | 0.002 | 981, 3817, 14976, 59220 | 1.96, 1.97, 1.98 | .788 |
| 12 | 0.02 | 78, 238, 827, 3218 | 1.62, 1.80, 1.96 | .316 |
| 12 | 0.05 | .33, .44, .47, .70 | no spreading | 0 |
| 12 | 1/2 (equal phases) | .07, .03, .05, .07 | no spreading | 0 |
| 4 (below the threshold, not covered by Theorem 3) | 0 | 87, 252, 777, 2632 | 1.53, 1.63, 1.76 | .122 |
| 0 | 0 | 1.2, 2.9, .9, 1.4 | no spreading | 0 |

* `a5_equal_phases.py`, `a5b_equal_phases_long.py` (equal phases, lambda = 1.25, i.e. the FIK coupling; symmetric pair on adjacent sites): for u = 4.5 the fastest of 12 starts has M2 = 74, 260, 976, 3235 at t = 300, 600, 1200, 2400 (exponents 1.81, 1.91, 1.73); for u = 2 it stops (11.6, 15.3, 13.3, 14.0). This reproduces
  the FIK effect (fast spreading at U = 4.5, localization at U = 2) in a regime that Corollary 5 does **not** cover. For u = 12 my run is too short to decide.
* `a6_fs_energies.py`: position of the FS energies relative to the non-interacting spectrum (used in Section 2).

These numbers agree with Theorem 3 (bands and ballistic motion for small |s|, on both sides u > 0 and u < 0, and close to the threshold). They do not prove anything for a specific s, because s_0 is not explicit.

## 5. Literature check

**The source.** Bourgain-Kachkovskiy, GAFA 29 (2019) 3-43, arXiv:1811.09692 (TeX read). FIKS wording: as on the sheet. The authors prove no delocalization ("While we do not obtain any delocalization results in the present paper, the almost Mathieu version ... is studied in [BJK] (currently in preparation)"). The announcement:
"for fixed phase difference theta_1-theta_2 and large lambda, the spectrum in the interval [u-4-4 lambda, u+4+4 lambda] is purely point, for a full measure set of frequencies omega. On the other hand, for fixed u >> lambda and some subsequent choice of theta_1-theta_2 ~ pi (depending on u), the operator (1.1) has some non-trivial absolutely continuous
spectrum in that interval." Here pi is a phase in radians, i.e. 1/2 for period 1. The first sentence must exclude the phase difference 1/2: Theorem 3 with w = 0 gives absolutely continuous spectrum there for every |u| > 4 + 4 lambda.

**Announcements of Bourgain-Jitomirskaya-Kachkovskiy (BJK).**
* AMS abstract 1137-47-103, "Localization and delocalization for two interacting 1D quasiperiodic particles" (received 29 January 2018, "Preliminary report", "several tentative results"): the droplet band is localized for large interaction and fixed phase difference, equal phases included; "there is another regime where the difference between phases is close to pi/2, in which case the droplet band has some ac spectrum".
* Abstracts of two talks of I. Kachkovskiy with the title "Localization and delocalization for interacting 1D quasiperiodic particles" (Harvard CMSA seminar, 6 March 2019, page read; IAS, 15 March 2019): "We also demonstrate that, in the symmetric case, delocalization can indeed happen if the interaction is strong, at the energies away from the bulk spectrum. The result is based on joint works with Jean Bourgain and Svetlana Jitomirskaya."
* The IAS lecture itself, 15 March 2019 (public video; I read only the automatic transcript, not the blackboard). He states a two-part theorem for the "interaction band", with a = strength of the interaction and eta = the phase-difference parameter: localization for fixed eta and a > a_0(lambda, eta);
  for fixed large a > a_1(lambda) and |eta - 1/2| smaller than a constant that depends on a, there is absolutely continuous spectrum. He notes that for eta = 1/2 "the potential completely vanishes on the diagonal", and he sketches the proof: reduction to an effective nonlinear model on the diagonal (a Lyapunov-Schmidt reduction, i.e. a Schur complement), which is a perturbation of a Laplacian for eta near 1/2.
* NSF outcome report DMS-1758326 (2019): "in the regime of strong interaction, it is shown that the system may demonstrade delocalization".
* CV of S. Jitomirskaya, item 106, under "Preprints in the final stages of preparation. Available upon request": "Localization and delocalization for interacting quasiperiodic particles at large energies (with J. Bourgain and I. Kachkovskiy)".

**Has a proof appeared?** I found none (22 December 2026): arXiv API (title, abstract and author searches, repeated today), web search with the exact titles, 17 citing works of the source in OpenCitations (none contains the result), the arXiv sources 1908.03805, 2007.00578, 2111.10902, 2206.04159, 2212.02411 (no mention), the publication lists of Kachkovskiy's NSF awards DMS-1758326 and DMS-1846114 (the second record was last amended on 29 April 2026). The list of citing works in OpenAlex was not accessible (rate limit).

**What is new compared with the announcement, as far as it is public:** a complete written proof; the explicit threshold |u| > D(a) (4 + 4 lambda) instead of "u >> lambda"; every theta_1; every Diophantine omega; all real analytic v with v(theta+1/2) = -v(theta); the ballistic lower bound.
**What is not new:** the phenomenon, absolutely continuous spectrum for all large u, the open set of phase differences near 1/2, and the reduction to the diagonal. As far as I can judge from the transcript, all of this is in the 2019 lecture.

**Physics papers (read in arXiv source).**
* FIK: S. Flach, M. Ivanchenko, R. Khomeriki, EPL 98 (2012) 66002, arXiv:1112.3847.
* FS: K. Frahm, D. Shepelyansky, Eur. Phys. J. B 88 (2015) 337, arXiv:1509.02788. They say that the exact spectral structure of FIKS pairs "is difficult to answer only on the basis of numerical simulations".
* D. Thongjaomayum, S. Flach, A. Andreanov, Phys. Rev. B 101 (2020) 174201, arXiv:2003.00698 (abstract read): "We observe multifractality of correlated extended two-particle bound states". So for equal phases even the numerical evidence for *absolutely continuous* spectrum is not clear.
* D. Shepelyansky, Phys. Rev. B 54 (1996) 14896, cond-mat/9609134: the two-phase model. "It would be quite desirable to have rigorous mathematical results about the structure of the spectrum in the presence of interaction."
* A. Barelli, J. Bellissard, P. Jacquod, D. Shepelyansky, Phys. Rev. Lett. 77 (1996) 4752, cond-mat/9609135: the same two-phase model; "We concentrate our investigations on the case lambda=1, beta_{1,2}=beta" (equal phases, critical coupling).
* G. Dufour, G. Orso, arXiv:1206.0121: tightly bound pairs at equal phases localize at Delta_cr = 2/|U|. In the notation of the claim this is lambda|u| |sin pi s| = 1 at s = 1/2, i.e. exactly the heuristic criterion x = 1 of Section 11.2.

**Cited theorems.** Avila-Fayad-Krikorian: steps 18-23. The journal version was not accessible; the arXiv text and the author's PDF have the same Theorem 1.3. Jitomirskaya, Jitomirskaya-Krueger: step 32.

## 6. Minor fixes

(a) Corollary 5, general v: say that r_0 is smaller than the width of the strip of v (needed for ||w||_{r_0} <= C|s|).
(b) Corollary 5, last sentence: "The same holds" can only mean the absolutely continuous spectrum and the ballistic pairs. For general v, localization at u = 0 is not given by lambda > 1. Write: "The statements about absolutely continuous spectrum and ballistic pairs hold for every ...".
(c) Theorem 3(b): add that k, c, T_0 may depend on theta and w. Corollary 5: say that "near u" means a prescribed distance zeta_*, on which s_0 depends too.
(d) Section 4: add d_1 <= d/2.
(e) Section 7: take also eps < r/6 (= h_* = h/2), because the proof of the cited theorem assumes eps < h/2 and gives the conjugation on Delta_{h-eps}. (The class Q_alpha grows when eps decreases, so nothing is lost.)
(f) Section 1: replace "I could not compare statements or methods" by a description of the public announcements (Section 5 above). The open set of phase differences is an improvement only over the wording in the GAFA paper, not over the lecture of 2019, so it must not be presented as new. New are the written proof, the explicit threshold, the generality in omega and v, and the ballistic bound.
(g) Section 13: "If the unpublished paper exists, the overlap has to be checked": the statement overlaps already with the public lecture. Say so.
(h) Section 11.2: cite Dufour-Orso for the criterion x = 1 at equal phases.
(i) Sections 1 and 14: the effect was found by Flach, Ivanchenko and Khomeriki (2012); Frahm and Shepelyansky (2015) gave it the name FIKS. Add FIK, FS, Shepelyansky 1996, and Eliasson's theorem (Avila-Krikorian 2006, Theorem 2.7; another published discrete version is, as far as I know, in S. Hadj Amor, Commun. Math. Phys. 287 (2009) 565-588, which I did not read)
   if the second route of step 26 is added.
(j) Optional: the statement about u = 0 also holds for a.e. theta_1 on each line theta_2 = theta_1 + 1/2 + s, |s| < s_0; so the comparison is possible for each fixed phase difference, also for exactly 1/2.

None of these changes the proof.

## 7. Verdict

**VALID WITH MINOR FIXES** (list (a)-(j)), modulo the refereed theorem of Avila-Fayad-Krikorian (or, alternatively, Eliasson's theorem).
What I could not check: the unpublished manuscript of BJK, the blackboard of the IAS lecture, the journal version of Avila-Fayad-Krikorian.

## 8. What may be written publicly

**Accepted sentence:**

> For two particles on Z in the model of Bourgain and Kachkovskiy, H(θ₁,θ₂) = Δ + λ(v(n₁ω+θ₁) + v(n₂ω+θ₂)) + u δ_{n₁n₂} with v = 2cos(2πθ) and Diophantine ω, we prove, using a reducibility theorem of Avila, Fayad and Krikorian: if |u| > 4+4λ, there is s₀ = s₀(λ,ω,u) > 0 such that for every θ₁ and every θ₂ with ‖θ₂−θ₁−1/2‖ < s₀ the operator has non-trivial absolutely continuous spectrum near the energy u, and a pair started at a suitable site (k,k) spreads ballistically, although for λ > 1 and almost all phases the operator without interaction is localized; so in this regime (almost opposite potentials) the interaction creates delocalized states. A result of this type was announced by Bourgain, Jitomirskaya and Kachkovskiy (2018–2019); we know of no published proof. The case of the numerical works on FIKS (Flach–Ivanchenko–Khomeriki, Frahm–Shepelyansky: both particles in the same potential, θ₁ = θ₂) is not covered and remains open.

**Accepted short form** (for a table or a list):

> Two particles with almost Mathieu potentials of strength λ > 1 and Diophantine frequency (model of Bourgain and Kachkovskiy) are localized without interaction for almost all phases; a Hubbard interaction with |u| > 4+4λ creates absolutely continuous spectrum and ballistic pairs if the two potentials are almost opposite (θ₂ close to θ₁+1/2, how close depends on λ, ω, u). A result of this type was announced in 2018–2019 by Bourgain, Jitomirskaya and Kachkovskiy; we know of no published proof and give one here. The case of two particles in the same potential (θ₁ = θ₂), in which FIKS were observed numerically, remains open.

**Not acceptable:** "the FIKS conjecture is solved" or "proved"; any text without the announcement of Bourgain, Jitomirskaya and Kachkovskiy; any text without the condition on the phases; "this explains the numerical results"; "first result" without the words "published proof".

**Decision for the user:** the manuscript of Bourgain-Jitomirskaya-Kachkovskiy is listed as "available upon request". Whether to ask S. Jitomirskaya or I. Kachkovskiy before anything is published is the user's decision. I contacted nobody.

## 9. Files

`audit-2/a1_lemmas_complex.py`, `a2_normalform_bloch.py`, `a3_bands.py`, `a4_dynamics.py`, `a5_equal_phases.py`, `a5b_equal_phases_long.py`, `a6_fs_energies.py`, `a7_exact_identities.py`, each with an `.out` file. All are floating-point sanity checks except `a7` (exact).
