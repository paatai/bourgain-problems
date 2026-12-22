# P257: second hostile audit of "A linear bound for the total curvature of nodal lines on real-analytic surfaces"

AI-generated report (an AI agent working alone, no sub-agents), 22 December 2026.
Object: `papers/p257-total-curvature-nodal-lines-linear-bound.tex`, 19 pages, 851 lines,
sha256 `54bf1883ac712fda7127564db1f83607ac5ec0871ca1b74b4d8e4b7f504ce87e`. Frozen copy:
`audit-second/paper-54bf1883.tex`. The PDF in `papers/` (sha256 `16dcaba3...`) is the PDF of this source (I compiled
the frozen copy; the text of the two PDFs is the same).
New version with W1-W6: sha256 `3fad0ce9c073d90e37cc18082384687dc43303d295de7e48cbb603be821a1676`; compared in Section 10, same verdict.

Independence: before the first verdict I did not open AUDIT.md, BLIND.md, NOTE.md, LOG.md, CONSTRUCTOR.md or any other
working file of `nodal-curvature-log/` and `nodal-curvature/` except the folders `refs/` (papers from the literature).
Seen before the verdict: the paper, the sheet, the row of P257 in README.md, the audit protocol.

## 0. Final verdict (first verdict sent 22 December 2026, 16:24 UTC; unchanged after the comparison with the first audit and the reconstruction, Section 9)

**VALID.** I read Sections 2-8 three times and recomputed every formula and every constant. I found no error and no gap.
The bound K_phi <= C_M E for compact real-analytic surfaces is proved, for all three definitions, under one theorem that
is taken from the literature (Donnelly-Fefferman 1988, Theorem 1.2, length of Z at most C_M sqrt(E)). For smooth metrics
K_phi <= C_M(E + sqrt(E) L) is proved without this theorem.

No fix of the mathematics is needed. I propose changes of wording and credit (Section 6). The three most serious points:

1. (credit) Lemma 16, growth of a harmonic function bounded by the number of its sign changes on a circle, is classical
   (Gelfond 1934, Robertson 1939). The paper proves it and names nobody. See W1.
2. (dependence) The order E for real-analytic metrics rests completely on Donnelly-Fefferman, Theorem 1.2. The paper says
   so. I checked the statement at the cited place, not its proof.
3. (definition) Formula (1.13) of the source is written for curves in R^3. The paper takes the geodesic curvature. For
   curves on a surface in R^k the extrinsic reading follows in one line, but the paper does not say it. See W2.

Points 1 and 3 describe the audited version. In the new version of the paper W1-W6 are done (Section 10).

## 1. Claim as stated in the paper

M compact connected surface without boundary, phi real, Delta phi + E phi = 0, E >= 1, Z = {phi = 0}, Sing = the points
of Z with grad phi = 0, m_x = order of vanishing, K_phi = integral of |kappa| over the regular part of Z (kappa geodesic
curvature), S_phi = sum over Sing of (m_x - 1), H^1 = length, C_M depends only on M and its metric.

- Theorem 1 (smooth metric): K_phi <= C_M (E + sqrt(E) H^1(Z)), S_phi <= C_M E.
- Theorem 2 (real-analytic): K_phi <= C_M E, and sum_i K(P_i) <= C_M E for geodesic polygons P_i inscribed in the curves
  Gamma_i of any decomposition of Z into closed curves.
- Theorem 3 (one disc): for Delta u + V u = 0 near |z| <= 12, 0 <= V <= 1/400, |grad V| <= 1,
  N = log(max_{|z|<=8}|u| / max_{|z|<=1}|u|): total curvature in |z| < 1 is <= C (1+N) log(2+N).
- Proposition 4: the logarithm in Theorem 3 is necessary, already for harmonic functions.
- Proposition 5: on the torus (R/2 pi Z)^2, for each a >= 3, an eigenfunction with E = a^2 + (a-1)^2 and K_phi >= E.

## 2. Does it answer the question?

| Source (Bourgain-Rudnick, arXiv:1012.3843v2, Section 1.3, Remark (3)) | Sheet, `Question` | Paper |
|---|---|---|
| "At the time of this writing, it is not clear to us if there is an estimate of the type (1.16) for general real-analytic surfaces, or even, more modestly, any explicit bound K_phi < K(E) for the total curvature." (1.16) is K_phi << E. | "Total curvature of nodal sets on general real-analytic surfaces: K_phi << E, or any explicit bound K(E)" | Theorem 2: K_phi <= C_M E on every compact real-analytic surface without boundary |

Yes, in the stronger form (estimate of the type (1.16)). Points I checked:

- *Quantifiers.* C_M depends only on M and its metric, not on phi and E. Multiplicities of eigenvalues play no role:
  the bound is for every real eigenfunction. In the source the constant for the torus is absolute; for a general M a
  constant that depends on M is the natural form of "<<".
- *"Explicit bound K(E)".* C_M is not computed. The function of E is explicit, the constant is not. The paper and the
  sheet say this. Since the first alternative (type (1.16)) is proved, this does not matter for the question.
- *Three definitions.* (1.13): first part of Theorem 2, for the regular part of Z. (1.14) and (1.15): second part. The
  polygons are bounded one by one with a constant that does not depend on the polygon, so the supremum and the limit are
  bounded. The limit over smooth perturbations in the eigenspace is covered because C_M does not depend on phi.
- *"General real-analytic surfaces".* Compact, without boundary, connected; orientable or not. Orientability is never
  used: all local work is in charts, and Lemma 12 (total mass 0 of Delta_M v) holds on non-orientable surfaces. The source
  has closed surfaces in mind (torus, sphere). Surfaces with boundary are excluded in Section 1.5 of the paper and on the
  sheet.
- *Curves in R^3.* See W2: (1.13) and (1.14) are stated in the source for curves in R^3.
- The sheet states the results correctly. Its Theorem 1 is Theorem 2 of the paper, its Theorem 2 is Theorem 1; it says so.

## 3. Step-by-step check

Notation of the paper. "OK" means: I derived the statement again and the constants fit.

1. **Section 2.2, charts and scaling: OK.** Finitely many isothermal charts, |psi| + |grad psi| <= B_1. With r = eps E^{-1/2}
   and 120 eps <= 1 the disc D(z_0, 12 r) lies in D_{2.1}. V = eps^2 e^{2 psi} satisfies 0 < V_0 <= V <= 1/400 and
   |grad V| <= 2 B_1 r/400 <= 1. eps depends only on M.
2. **Lemma 6 (positive solution): OK.** Norm of the Green operator times V: 36/400 = 0.09; 1/0.91 < 1.1; 0.09/0.91 < 0.1.
   For w = u/p: div(p^2 grad w) = 0, so the maximum principle holds for w. (2.6) follows from the interior estimate.
3. **Section 2.4: OK.** dbar g = beta g + conj(beta) conj(g), beta = -dbar log p. s is the Cauchy transform of a bounded
   function: |s| <= B_0, Hoelder 1/2, and its d-derivative is in L^3. F = e^{-s} g is holomorphic in D_8. This is true for every
   *smooth* metric. No holomorphic extension of the metric or of phi is used here.
4. **Lemma 7 (number n of critical points, W = F'/F): OK.** ||g||_1 >= ||u||_1/2.2; Jensen in D(x_*,6), each term >= log 2;
   F_1 = F/prod(z - zeta_j) has no zero near |z| <= 2; Harnack for log(||F||_7/|F_1|). So n <= H, |h| + |h'| <= H, H = C_0(1+N).
5. **Lemma 8 (singular points): OK.** 2m arcs of class C^1 up to the point, equal angles pi/m, multiplicity m-1 of the zero of F.
6. **Lemma 9, integral of Q <= C(n log(2+n) + H): OK.** x lambda'(x) = min(x,1/x); L_j(0+) >= 2; quotient of the values of L_j
   at 7/2 and 0+ at most n + 2H; |z - zeta_k| >= max(t_j,d_k)/2 if |a_k| <= |a_j|; A >= L_j(t_j)/(4 t_j); constants 8 and 32; in polar
   coordinates the weight 1/t_j cancels the Jacobian. The two cases n^2 <= H, n^2 > H give the form of the bound.
   This is the only place where the logarithm enters.
7. **Lemma 10 (dichotomy): OK.** Choice of the index k by averaging; A|a| >= (1-3 delta) S; errors 7 delta and 10 delta;
   |W| >= 0.93 A; |arg Y'| < pi/2. (b): the double sum is antisymmetrised, which gives |W| T; the rest is 2|W|HS + H|W|^2;
   total <= 3Q. The good and the bad set in (3.8) are correct.
8. **Lemma 11 (cells): OK.** |grad(1/rho)| <= 2S <= 2 rho^{-2}, so rho is 2-Lipschitz, also across the zeta_j. The variation of arg g in
   D(z, c_1 rho) is <= 1/2, so Z is a graph there with length <= 2c_1 rho/cos(1/2) <= 3 c_1 rho. (4/5)^4 * 3/4 = 0.307 >= 1/4. Tonelli
   constant 6 c_1.
9. **Section 4.2, formula for the curvature: OK.** The unit tangent is tau = i conj(g)/|g|, so |kappa_0| = |d arg g/dl|. d arg F/dl = |g| Re(1/X),
   X = g/W; dX/X = (1+Y') W tau + ds. The function theta(X) = arctan(Im X/|Re X|) is Lipschitz in arg X with constant 1. (4.7) is right for all signs
   of Re X and of 1 + Re Y', and on the set Re X = 0.
10. **Section 4.3, cut-off: OK.** |grad chi| <= 4 * 2.414 sqrt(S) < 10 sqrt(S); 5.5|W| + 5 pi sqrt(S) <= 16/rho. At zeros of W the cut-off is 0.
11. **Section 4.4, integration along Z: OK.** Closed components give 0. An end of an open component either tends to a singular point (boundary term
    <= pi/2) or eta tends to 0 along it. Number of ends at singular points: sum of 2 m_x <= 4 sum of (m_x - 1) <= 4n. Infinitely many
    components near the boundary of D_{5/4} do no harm, because only nonnegative terms are summed.
12. **Section 4.5, estimates (i)-(iv): OK.** (i) length <= CH. (ii) local comparison function s_1 for ds, then Hoelder L^3-L^{3/2}. (iii) Im Y' is
    harmonic in the cell, mean value property and Lemma 10(b). (iv) on the bad set rho^{-2} <= 6S <= 600 Q. All four integrals over Z become
    area integrals by (4.3). So (4.1): curvature <= C(1 + N + n log(2+n)), length <= C(1+N). Theorem 3 follows from n <= H.
13. **Lemma 12 (Dong): OK.** Bochner formula with the trace-free part J of the Hessian: |J xi|^2 = |J|^2|xi|^2/2, grad Lambda = 2J grad phi, so
    Delta v >= -(E + 2 b_M). Atoms 4 pi (m_x - 1). The singularity at x in Sing is removed correctly (v + smooth function is subharmonic). Total mass 0.
14. **Lemma 13, n <= C + nu: OK.** Pseudo-hyperbolic distance <= 28/53, log(53/28) = 0.638 > 1/2; (log 14 + 1 + log 2)/(2 pi) = 0.69 < 1.
    If n > C_4 + nu, then w has no zero on a circle of radius t in (1,2), and the maximum principle gives a contradiction. Points where g = w = 0 are
    excluded, because U is infinite there.
15. **Lemma 14, integral of |grad v| over D(z_0,r) <= C r (1+N): OK.** Riesz formula in D_7 with sup minus Poisson integral >= 0; Harnack; (5.6) with 7/9 and 5/44.
16. **Lemma 15 (discs with large nu are rare): OK.** See Section 4 A below. Constants: 16 pi C_3 eps^2 c_2^2 <= 1/2; R_k >= 7r; D(y,4R_k) inside D_{7/4};
    integral of nu over Omega_k <= C (r/R_k) I <= C(2^{-k/2} + r) I; the sum over k <= k_1 <= C log(2+E) is at most C(1 + r log^2(2+E)) I <= C I.
17. **Lemma 16: OK.** Theta is real on the circle and has the sign changes of Re Phi. Phi_1 has real part >= 0 and Phi_1(0) = d_0. |d_{-k}| <= a^k K.
    The factors (4/a)^m and (1-b)^{-2m} are right. The case m = 0 is included.
18. **Lemma 17, N <= C(1 + |Z in D_11|): OK.** f = pw + (i/p) w~, dbar f = (dbar log p) conj(f). sigma is real on the circle |z| = R (reflection of the Cauchy
    transform), so Re Phi has the zeros and signs of u there. R in (10,11) is chosen by Eilenberg's inequality.
19. **Section 7.1: OK.** Integration over z_0 in D_{5/4}; (1/r^2) I <= C(E + sqrt(E) H^1(Z)). Passage to the metric e^{2 psi}|dz|^2 changes the integral of |kappa| by
    at most C H^1(Z), and H^1(Z) <= sqrt(E) H^1(Z).
20. **Section 7.2: OK.** The only input is Donnelly-Fefferman, Theorem 1.2. The remark on small eigenvalues is right.
21. **Lemma 18 and Section 7.3 (polygons): OK.** Exterior angle of P at x_j <= alpha' + omega + alpha. Long arcs: at most H^1(Gamma)/t_M of them. Short arcs: the arc and the side
    have the same chord in a conformal chart; the convex-cone argument gives an angle <= 2K_0 at each end. Sum of the exterior angles of the Gamma_i <= pi S_phi.
    The Remark after the proof (exact formula for (1.15), failure for (1.14), the term H^1(Z) cannot be omitted) is right: for sin(kx) both sides are 4 pi k.
22. **Proposition 4: OK.** The coarea identity (8.1); 4 - 0.05*2 pi = 3.686 > 3; Borel-Caratheodory with f(0) = 0 gives |f(1/2)| <= 2a; |f(1/2)| >= e^{C_5 n/2} 4^{-n}.
23. **Proposition 5: OK.** 4(a-1)(a-2) crossings are resolved, two arcs at each, total curvature of each at least pi/2 - o(1); (a-1)(a-2) >= 2a^2/9; 4 pi/9 > 1.

## 4. The points that I was asked to attack

**A. Scaling and summation: why C E, and not E log E or E^{3/2}?**
The discs have radius r = eps E^{-1/2}; there are about E of them; N can be as large as C sqrt(E) in some of them.
- The bound N <= C sqrt(E) in single discs is never used. (With it one would get only E^{3/2}.) What is used is the *mean value*:
  by Lemma 17 and Tonelli the integral I of 1 + N over z_0 is at most C(1 + E^{-1/2} H^1(Z)), and this is <= C_M by Donnelly-Fefferman.
  So the sum of N over the discs is at most C E.
- The bound C(1+N) log(2+N) in each disc would give only E log E. The paper never counts discs with large N. It uses that the logarithm
  comes only with the number n of critical points, that n <= C + nu, and that discs with large nu are rare (Lemma 15).
- Lemma 15 in my own words. Let nu(z_0) be about 2^k. In all circles around z_0 with radius d up to about 2^{k/2} r the flux of grad v is at least
  half of nu, because the negative part of Delta v has density at most C E and so has mass <= nu/2 there. So near such a circle the mean of |grad v| is >= c nu/d,
  and by Lemma 14 the mean of 1 + N is >= c nu r/d. Summed over the discs inside radius 2^{k/2} r this is >= c nu^{3/2}. But the sum over all discs is <= C E. So
  there are at most C E 2^{-3k/2} separated discs of this kind (discs that are close to each other are treated together, through the mass of D(y,2R_k)); they contribute at most C E k 2^{-k/2} to the sum of nu log nu; the sum over k converges. The paper's
  proof is this argument with integrals instead of counting. I checked that no logarithm is hidden in it: the cut-off R_k <= 1/16 costs the
  term r, and r log^2(2+E) is bounded.
- The number k_1 of dyadic levels is at most C log(2+E). It enters only through r (k_1+2)^2.

**B. Complexification, radius of analyticity, constants.**
The paper does not use a complexification of M or an extension of phi. The number of zeros is estimated for the holomorphic function F = e^{-s} g of
one variable, which exists for every smooth metric; Jensen's formula is applied in a disc of fixed size with an absolute constant. Real-analyticity enters
at one place only, through Donnelly-Fefferman, Theorem 1.2. There the constant depends only on M and its metric (I read the statement: compact connected
real-analytic manifold, real-analytic metric). All other constants depend on M through B_1, eps, b_M, the area, the number of charts and t_M. None depends on phi.

**C. Singular points, polygons, limits, inflection points, closed curves.**
- K_phi is the integral over the regular part. The corners are bounded separately: S_phi <= C E holds for all smooth metrics, the sum of the exterior angles is <= pi S_phi.
  So K_phi + pi S_phi <= C E too; this bounds the limit (1.15), where corners count.
- Infinitely many inflection points: the proof never counts inflection points or arcs of constant sign of the curvature. It bounds the integral of |kappa_0| by the total
  increase of a bounded function plus integrals. So analyticity is not needed at this place, and smooth metrics are covered.
- Finitely many singular points: zeros of F are isolated, M is compact.
- M has no boundary: used in Lemma 12 (total mass 0) and for the covering. Closed curves: every component of the regular part is a closed curve or an arc between
  singular points; at each singular point an even number of arcs ends.
- A nodal curve without singular points that is a closed geodesic (sin kx) shows that polygons can have more total curvature than the curve. The paper has the term H^1(Z) for this.

**D. Curvature formula, coarea, absolute values.** See steps 9-12. The absolute value is kept from the beginning; the only cancellation that is used is inside the bounded
function theta, whose total increase along a component is at most pi. Near critical points outside Z the cells of size rho are used; no integral of |second derivatives|/|gradient| over Z is
taken without this decomposition. Coarea is used only in Proposition 4, there with equality.

**E. Sharpness and known cases.** See Section 5. All agree.

**F. Question on the sheet and in the source.** See Section 2.

**G. Credit and Provenance.** See W1-W4 (credit) and W6 (Provenance).

## 5. Computations (consistency tests; all scripts and outputs are mine, in `audit-second/`)

They are tests in double precision, not proofs. K = computed total curvature, L = length. "Random waves": my own Kac-Rice value for the mean, K = E Area/(2 sqrt(2) pi).

1. `t1_pointwise`: all pointwise inequalities of Sections 3 and 4 (87276 points, n <= 40, clusters, multiple zeros, points near zeros of W). No ratio
   (left side)/(right side) exceeds 1. The largest non-trivial ones: bound for Q 0.950, |grad rho|/2 0.985, |grad chi|/(10 sqrt S) 0.937, 0.93A/|W| 0.942.
2. `t2_torus`: flat torus, full eigenspaces, random coefficients, E = 5, 25, 65, 325, 1105, 5525 (dimension up to 48). Mean of K/E: 4.25, 4.23, 4.53, 4.49, 4.52, 4.51.
   Kac-Rice: 4.443. The integral of |kappa| and the sum of the exterior angles of inscribed polygons agree to 0.4 %. L/sqrt(E) = 13.8-14.1 (Kac-Rice 13.96). For comparison,
   the Bernstein-Kushnirenko bound for {phi = 0, d_alpha phi = 0} gives K <= 2 pi^2 E = 19.7 E on this torus.
3. `t3_local`, `t3b_climb`: harmonic u = Re(integral of F), nine kinds of configurations of n = 2, 4, 8, 16, 32 critical points, then hill climbing that tries to make K large.
   Largest K/((1+N) log(2+N)) for n = 2, 4, 8, 16, 32: 0.60, 0.74, 0.67, 0.63, 0.52. No growth in these families. These values are not the largest possible ones: see Test 9 (nested clusters).
4. `t7_log` (Proposition 4): square grid in D_{1/4}, n = 29 ... 30001. The mean over theta of K in D_1, divided by n, is 5.75, 6.75, 7.81, 8.50, 9.35, 10.25 for C_5 = 3 and
   7.92, 8.81, 9.66, 10.58, 11.49, 12.36 for C_5 = 20: linear in log n with slope 0.64-0.65. My asymptotic value for the slope is 2/pi = 0.637. The lower bound in the paper
   (3/(4 pi) = 0.239) is below it. So the logarithm in Theorem 3 is really there, and it must disappear in the sum over the discs, as the paper says.
5. `t5_highorder`, `t5b_bessel` (hard case for the global part): torus eigenfunctions with the largest possible order of vanishing at one point (order 12, 16, 24, 32 for
   E = 325, 1105, 5525, 27625), exact and with small perturbations. K/E = 3.1-4.6, not larger than for random coefficients. There are exactly 2m arcs at the point (Lemma 8), and
   K in |x| < m/sqrt(E) is at most 4.6 (random waves: 43 for E = 325, 340-362 for E = 27625). So a point with large n costs nothing here.
6. `t4_consphere`: sphere with a non-symmetric real-analytic metric e^{2 psi} g_0 (spectral method, 2025 basis functions), the first 728 eigenfunctions, E <= 676. Mean of K/E in 8 windows:
   1.31, 1.36, 1.31, 1.36, 1.26, 1.26, 1.25, 1.23; maximum 1.82; no growth. L/sqrt(E) <= 5.4. Test of the code: zonal harmonic l = 7 on the round sphere, 26.346, exact 26.345.
7. `t6_sphere`: round sphere, l = 6, 12, 24, 40: zonal, sectoral, tesseral, random, and small perturbations in the eigenspace. K/E <= 1.77. If a singular nodal set is
   perturbed a little (10^-2), then for the tesseral functions with l >= 12 K agrees with K_0 + pi S_phi up to 7 %, as the corner term in (7.5) predicts. S_phi/E <= 0.53 (Dong's bound here: 1 + 2/E).
   Random: 1.41 at l = 40, Kac-Rice sqrt(2).
8. By hand. Sectoral harmonic sin^l(theta) cos(l lambda): n = l-1 in the disc around a pole, N(z_0) about l r/d at distance d, so the sum of N over the discs is of order l/r, that is, of order E,
   although N is of order sqrt(E) at the poles: this fits the bound for the mean value of N. Delta v has atoms 4 pi (l-1) at the poles, and S_phi = 2(l-1) <= E + 2. All nodal lines are geodesics, K_phi = 0. Short closed geodesics as nodal lines (sin kx) have K = 0, too.
9. `t8_nested` (added after the first verdict; the family is taken from the first audit, the method is mine). m = 2^k zeros of f at the leaves of a binary tree, the distances shrink by the factor q from level to level, random
   directions; the mean of K over theta is computed as an area integral. q = 1/12: K/((1+N) log(2+N)) = 0.33, 0.52, 0.64, 0.70, 0.75, 0.78, 0.78, 0.79 for m = 2, 4, ..., 256 (m = 64: mean K = 497; the first audit traced one function: 490).
   q = 1/100: 0.86 for m = 32. If the scales are far apart, each tree node with 2M zeros below it has 2M branches of hyperbolas and each branch turns by pi/2, so K is about (pi/2) m log_2 m (computed for q = 1/1000: 1.51-1.54
   instead of 1.571), N is about 2.04 m, and the quotient tends to 1.11. So Theorem 3 holds with room, the logarithm is there also without an exponential factor, and this family comes closer to the extreme than those of Test 3.

First version of test 3 and one column of test 5 gave false large values (curvature evaluated off the nodal line; rounding error near a zero of high order). I found the cause in both cases and repaired it; the outputs in the folder are
the repaired ones, except the first column of `t5_highorder.out` for perturbation 0, which is replaced by `t5b_bessel.out`.

## 6. Proposed changes (wording and credit only; exact old and new text)

W1, W2 and W6 I recommend. W3-W5 are optional. None of them concerns the proof. (W1-W5 were accepted by the coordinator after the first verdict; W6 was written after the comparison in Section 9.)

**W1 (credit; Section 1.3, paragraph "Growth").** Lemma 16 is a version of a classical theorem. Nazarov-Polterovich-Sodin state it as (1.7) and write "This result goes back to
Gelfond"; Roy-Fortin (arXiv version, Lemma 3.2.1) derives it from Robertson's Theorem 1 (iii), an estimate with the same factor (1-r)^{-2p-1} for a function with 2p sign changes. The paper cites both
papers for other things, but not for this.
- Old: `We need one half of this result, with other radii, and we include a proof.`
- New: `We need one half of this result, with other radii, and we include a proof. The main step, the bound for the growth of a harmonic function by the number of its sign changes on a circle (Lemma~\ref{lem:carath}), is classical. It goes back to Gelfond and to Robertson; see \cite[(1.7)]{NPS05} and Lemma~3.2.1 in the arXiv version of \cite{RF15}.`
- Added after the first verdict: I opened Gelfond's paper (Trudy Fiz.-Mat. Inst. Steklov 5 (1934), 149-158, full text on Math-Net.Ru, https://www.mathnet.ru/eng/tm872). His theorem is about the order of an entire function f: the number Z(r) of sign changes of Re f on |z| = r satisfies
  lim sup log Z(r)/log r = order of f. His proof (page 152, (10)-(13)) uses the trigonometric polynomial with the same sign changes as Re f, so that the product has one sign. This is the first step of the proof of Lemma 16. So the words "goes back to Gelfond" are right also for the method.
  Robertson's paper is behind a paywall; I know its Theorem 1 (iii) only from Roy-Fortin.

**W2 (definition (1.13); Section 1.2, after Theorem 2).** The source writes (1.13) and (1.14) "for C^2 curves in R^3". The paper replaces the length of the second derivative by |kappa|. A reader who
takes the sphere in R^3 may think of the curvature in R^3.
- Old: `The first statement is about (1.13), applied to the regular part of $Z$, and the second one covers (1.14) and (1.15).`
- New (first proposal; the end is corrected below): `The first statement is about (1.13), applied to the regular part of $Z$, and the second one covers (1.14) and (1.15). (If $M$ is isometrically immersed in some $\R^k$ and the curves are regarded as curves in $\R^k$, then $\|\ddot\gamma\|\le|\kappa|+C$ with a bound $C$ for the second fundamental form. So the total curvature in $\R^k$ is at most $K_\vphi+C\,\cH^1(Z)$, and this is of order $E$, too.)`
- For (1.14) in R^k: polygons inscribed in a curve have at most the total curvature of the curve (Fenchel, Milnor); with the corners this is at most K_phi + C H^1(Z) + pi S_phi.
- Two corrections of my own wording. (i) "this is of order $E$, too" is too much, because it is only an upper bound. (ii) My second proposal, "this is at most $C_ME$ with another constant $C_M$", was wrong in the meaning that the paper gives to C_M (it depends only on M and its metric): C depends also on
  the immersion. The writer noticed this and gave an example: the isometric immersion (x,y) -> (cos(nx)/n, sin(nx)/n, cos y, sin y) of the torus (R/2 pi Z)^2 and phi = sin y; here E = 1, K_phi = 0, but the total curvature of Z in R^4 is 4 pi n. I checked the example. The right end of the new text is his:
  `So the total curvature in $\R^k$ is at most $K_\vphi+C\,\cH^1(Z)$, and this is at most $C'E$, where $C'$ depends also on the immersion.)`
- The audit of the earlier note (`../nodal-curvature/AUDIT.md`, item 5 and F2) had already asked for this remark. It was not taken into the paper.

**W3 (exact statement; Section 1.3, "Growth").** The lower bound in Roy-Fortin's theorem has no summand 1.
- Old: `Roy-Fortin \cite[Theorem~1]{RF15} proved that $\cH^1(Z)$ is comparable to $\sqrt E(1+\text{this mean value})$.`
- New: `Roy-Fortin \cite[Theorem~1]{RF15} proved that $c_M\sqrt E\,a\le\cH^1(Z)\le C_M\sqrt E(1+a)$, where $a$ is this mean value.`
- (With the lower bound of Bruening and Yau the old sentence is also true.)

**W4 (credit; Section 1.3, "Growth").** Formula (4) of Logunov-Malinnikova contains both halves for one disc, so also Lemma 17.
- Old: `this bound is known, too, see formula~(4) in \cite[Section~3.4]{LM19}.`
- New: `this bound is known, too, see formula~(4) in \cite[Section~3.4]{LM19}. The left inequality there is a version of Lemma~\ref{lem:growth}.`

**W5 (precision; Section 1.2, after Theorem 2).** On a general surface an eigenspace is often one-dimensional. Then a singular nodal set cannot be perturbed inside the eigenspace.
- Old: `Since $C_M$ does not depend on the eigenfunction, the first statement covers limits of this kind, too.`
- New: `Since $C_M$ does not depend on the eigenfunction, the first statement covers limits of this kind, too. (If the eigenspace is one-dimensional, then there is no such perturbation, but the second statement applies.)`

**W6 (Provenance, sheet, README; who checked what).**

W6a. Paper, section Provenance, second paragraph, two places and one optional sentence.
- Old: `Another AI agent checked every step of the paper and found no gap. After this check only credits, remarks and the wording about the logarithm were changed. A further AI agent, which had seen only the statements,`
- New: `Two other AI agents checked every step of the paper, the second one without having seen the report of the first one. Neither of them found a gap. After the first check only credits, remarks and the wording about the logarithm were changed, and after the second check only credits, quotations and remarks. A further AI agent, which had seen only the statements, with the local bound in the form of the first inequality in \eqref{eq:localsharp},`
- Optional, after `are the same.`: `The two agents that checked the paper also read the second proof and found no gap in it.`
- Old: `and Propositions~\ref{prop:log} and~\ref{prop:order} passed the first check only.`
- New: `and Propositions~\ref{prop:log} and~\ref{prop:order} passed the two checks, but they are not part of the second proof.`

W6b. Sheet `problem.tex`, section "Our progress", four places (the third one belongs to W1, the fourth one to W2; these two are optional).
- Old (label): `passed a hostile audit and a blind reconstruction; on the other statements see the end of the first subsection`
- New: `passed two hostile audits and a blind reconstruction; on the other statements see the end of the first subsection`
- Old (last paragraph of the first subsection): `Theorem~3 passed a hostile audit and a blind reconstruction by other AI agents. The second part of Theorem~1 (polygons), Theorem~3 with \(V\ne0\), the necessity of the logarithm and the example on the torus passed the audit only.`
- New: `Theorem~3 passed two hostile audits and a blind reconstruction by other AI agents. The second part of Theorem~1 (polygons), Theorem~3 with \(V\ne0\), the necessity of the logarithm and the example on the torus passed the two audits only.`
- Old ("What was known"): `and of G.~Roy-Fortin (2015).`
- New: `and of G.~Roy-Fortin (2015), and a classical estimate of A.~Gelfond (1934) and M.~S.~Robertson (1939) for harmonic functions with few sign changes on a circle.`
- Old ("The three definitions"): `for the regular part of \(Z\) this is \(K_\varphi\).`
- New: `for the regular part of \(Z\) this is \(K_\varphi\). (If \(M\) is isometrically immersed in some \(\R^k\) and the curvature in \(\R^k\) is meant, then the integral is at most \(K_\varphi+C\mathcal H^1(Z)\le C'E\), where \(C\) and \(C'\) depend also on the immersion.)` (corrected, see W2)

W6c. README.md, the two rows of P257 (lines 46 and 247). These rows are made from `our_progress` in `problems.yaml`. The same line is also in `scripts/target_pages.py` (dictionary `OUR`, key P257); it has to be changed there too, because a later run of `scripts/generate_collection.py` writes this line into `problems.yaml`.
- Old: `verified (passed hostile audit and blind reconstruction): on every compact real-analytic surface`
- New: `verified (passed two hostile audits and a blind reconstruction): on every compact real-analytic surface`
- Old: `the necessity of the logarithm and the example on the torus passed the audit only.`
- New: `the necessity of the logarithm and the example on the torus passed the two audits only.`
- In `project_status.yaml` (P257), old: `passed hostile audit and blind reconstruction (the two definitions with polygons and the example on the torus passed the audit only)`; new: `passed two hostile audits and a blind reconstruction (the two definitions with polygons and the example on the torus passed the two audits only)`

The mathematical statements of the sheet need no change.

## 7. Literature check

I opened every place that the paper cites. All quotations and all statements agree, up to W3 and W4.

| Citation | What I read | Result |
|---|---|---|
| BR11, Sections 1.2, 1.3 | arXiv v2, TeX and PDF | (1.13)-(1.16), footnote with (1.15), Remark (3): quoted correctly |
| DF88, Theorem 1.2 | scan with OCR text | compact connected real-analytic manifold and metric; c_1 sqrt(lambda) <= H^{n-1}(N) <= c_2 sqrt(lambda): usable as cited |
| Don92, Theorem 3.3, Corollary 3.6, Theorem 4.2, lower bound by Bruening and Yau | extracted text | as cited |
| DF90, Corollaries 1.3, 3.4 | extracted text | as cited |
| RF15, Theorem 1 | arXiv TeX | see W3; the paper needs the left inequality and proves it |
| LM18, (1.1) | arXiv PDF | exponent 3/4 - beta, beta in (0,1/4): as cited |
| LM19, Section 3.4, (4) | arXiv | see W4 |
| NPS05, Sections 3, 7.3, (1.7) | arXiv TeX | as cited; (1.7) is missing in the paper, see W1 |
| CL10, Definition of K(P), Corollary 3.6, example after Theorem 4.5 | text of the version in the Madrid repository | as cited; sides are minimising geodesics |
| DR18, Section 2.3 | arXiv v2 | last question: upper bounds for the conormal cycle: as cited |
| Zel17, (13.5), Remark 13.2 | excerpt of the manuscript | as cited |
| OAI26, Theorem 1.1 | PDF and repository | as cited. The repository has a Lean statement `OAI.SharpNodal.Main` and a solution module `OAI.Analysis.NodalLength.Main`; so "its authors report a formalization in Lean" is supported. I did not check the Lean code |

Novelty: four searches (total curvature of nodal sets, nodal lines, eigenfunctions, real-analytic surface; citations of BR11). I found no earlier bound for K_phi on general real-analytic
surfaces. Found: pointwise bounds for the curvature of nodal lines of harmonic functions (arXiv:2304.09022, Kuran 1969) and the remark in Zel17.

The dependence on [OAI26] is only conditional ("If this result is correct"). No theorem of the paper uses it.

## 8. What was not checked

- The proof of Donnelly-Fefferman, Theorem 1.2 (used as a black box; the only one for Theorem 2). Also not the proofs of the other cited results; the paper does not use them.
- Standard facts taken as known: isothermal coordinates with bounds, boundedness of the Beurling transform on L^3, Harnack, Jensen, Riesz and Poisson-Jensen formulas, Eilenberg's inequality,
  Borel-Caratheodory, unique continuation.
- DF88, Don92, DF90 and CL10 were read in scanned or extracted text, not in print. Robertson's paper (W1) I have seen only through RF15.
- The proof and the Lean code of OAI26.
- Tests: double precision, finitely many examples, torus and sphere (round and deformed) only; no surface of higher genus. Theorem 3 with V different from 0 was tested only through eigenfunctions.
- The earlier notes of the project (the bounds exp(C sqrt(E)) and C_M E^{3/2}); I used them only to check the Provenance.

Checked after the first verdict (these three points were on this list before):
- Bibliography data: volume, issue, pages and year of all entries except [OAI26] agree with Crossref (for [LM18] Crossref does not show the volume number 261).
- Sheet, "Special surfaces": I did not open the note of 32 pages, but its statements follow from short arguments. (a) Round sphere: |kappa| is the speed of the dual curve, so K_phi is pi times the mean number of points of Z whose tangent great circle passes through a
  random point p. These points satisfy P = d_p P = 0 for a homogeneous polynomial P of degree l, so there are at most 2l(l-1) of them, and K_phi <= 2 pi l(l-1). (b) Flat torus of any lattice: K_phi is the integral over alpha in (0, pi) of the number of points with
  phi = d_alpha phi = 0; by Bernstein-Kushnirenko this number is at most E Area/(2 pi), so K_phi <= E Area/2 (19.7 E for the torus of Section 5). A flat Klein bottle has a flat torus as double cover, which gives the same formula with its own area. (c) Separable eigenfunctions: at most
  C sqrt(E) coordinate lines, each with bounded total curvature; meridians are geodesics.
- Sheet, remark on Zelditch's survey arXiv:1808.03342: right. In the TeX file "total curvature" occurs once, in a line that is commented out.

## 9. Comparison with the first audit and with the blind reconstruction (written after the first verdict)

After 16:24 UTC I opened for the first time: `AUDIT.md` (first audit, an AI agent, final 12:49 UTC), `BLIND.md` (blind reconstruction, another AI agent), `LOG.md`, `NOTE.md`, `PAPER-CORRECTIONS.md`,
`COORDINATOR_NOTES.md`, parts of `CONSTRUCTOR.md`, and in `../nodal-curvature/` the audit and the reconstruction of the older bound C_M E^{3/2}. Before that I knew only what the paper and the order say: that one auditor had found
no gap and that a reconstruction exists.

### 9.1 Same text?

The first audit read `CONSTRUCTOR.md` (five passes) and the paper in the version of 11:38 UTC (three passes; sha256 `9e152e0d...`, 18 pages). I read the version of 12:59 UTC (`54bf1883...`, 19 pages). The script `audit/paper/part_hashes.sh`
gives for my frozen copy `756ddb23...` (Section 1.2, statements) and `921e49d1...` (Sections 2-8, proofs). These are the two values that Section 8.5 of the first audit accepts. So both verdicts cover the same statements and the same proofs. The versions differ
in the abstract, in one sentence of 1.2, in 1.3-1.5, in the remark on small eigenvalues in 7.2, in the Provenance and in the bibliography.

### 9.2 Point by point

| Point | First audit | This audit |
|---|---|---|
| Verdict | VALID WITH MINOR FIXES, no gap. F1-F8: wording, credit, placeholders; all done in the present text, except the optional F3 (c) (Talenti 1983) and two cosmetic remarks on `CONSTRUCTOR.md` | VALID, no gap. W1-W6: wording and credit |
| Why C E and not E log E | at most C E s^{-3/2} discs with nu about s | the same (Section 4 A), found before I read it |
| Constants of Sections 2-8 | recomputed; all right | recomputed; all right; the same values (28/53, 0.69, 7/9, 5/44, 3.686, 4 pi/9) |
| Input from the literature | Donnelly-Fefferman 1988, Theorem 1.2, only | the same |
| Polygons, (1.14), (1.15) | false formula for (1.14) in early versions of `CONSTRUCTOR.md`; repaired there; Lemma 18 of the paper is right | Lemma 18 is right |
| Local bound, tests | K/(1+N+n log(2+n)) <= 1.25, largest for nested clusters | other families, hill climbing; nested clusters only after the comparison (Test 9) |
| Local bound with V > 0 | tested directly with V = 1/400 | only through eigenfunctions |
| Metric without symmetry | torus, 1256 eigenfunctions, mean K/E 3.2-3.4 (flat torus, random: 4.4), no growth | sphere, 728 eigenfunctions, mean K/E 1.23-1.36, no growth |
| Large n in one disc | nested clusters, perturbed sectoral harmonics | torus eigenfunctions with zeros of maximal order (up to 32) |
| Proposition 4 | mean of K/(1+N) grows like log for up to 64 zeros | slope 2/pi confirmed for up to 30001 zeros |
| Lemma 16 | right; classical source not mentioned | right; Gelfond and Robertson should be named (W1) |
| Roy-Fortin, Theorem 1 | "right" | right, but not the exact form (W3) |

There is no contradiction in the mathematics. Where both of us computed the same quantity, the results agree: the limit sqrt(2) of K/E for random spherical harmonics, the limit 4 pi(a-1)(a-2) of K in Proposition 5, K for nested clusters with m = 64 (490 for one function, mean 497).

### 9.3 The blind reconstruction

I read `BLIND.md` completely, derived every step again and recomputed its explicit constants. **It is a complete and correct proof; I found no gap.** It proves Theorem 1, the first part of Theorem 2 (with Donnelly-Fefferman, Theorem 1.2) and,
for harmonic functions, the first bound in (4.1), so Theorem 3 for V = 0. Its local theorem also holds for the quotient phi/phi_0 of an eigenfunction and the positive solution, which is the case that Theorem 1 needs.

| Step | Paper | `BLIND.md` |
|---|---|---|
| Curvature | bounded function theta(X), X = g/W, along each nodal line; integration by parts along Z | Green's formula for d(eta(theta)) and d(alpha) on {u > 0}, alpha = direction of grad u, theta = arg H + alpha, H = F'/F |
| Why n log n | functional Q, sums over the zeros ordered by distance, integral in polar coordinates | H' + H^2/m is small near a cluster of m zeros; shifted dyadic squares and two telescoping sums |
| Exceptional set | points where Re Y' < -1/2, paid by the integral of Q | discs with r_i^2 Q > 10^{-9}, cut out, number paid by the integral of Q |
| n <= C + nu | Poisson-Jensen formula and maximum principle for w | Jensen's formula with centre at a zero of u on a good circle: n <= 7 + mu(D_8) |
| Summation | levels nu about 2^k, average over all centres | n log(2+n) <= C(1 + mu^{3/2}), stopping radius R_j, disjoint balls (Vitali) |
| The same in both | charts, positive solution, F, Dong's function, integral of its gradient bounded by the growth, growth bounded by sign changes on a circle, Donnelly-Fefferman | |

So the two critical steps, the local bound and the summation, have two different proofs, and I checked both. One reservation: the statement given to that agent contained the sharper local bound C(1 + N + n log(2+n)) and the remark that Theorem 3 is a step on the way. So the *plan* (the logarithm
only together with n, then a global argument) was suggested to it; the proofs of both steps are its own. W6a says this in a few words.

Not in `BLIND.md`: the polygons (second part of Theorem 2), Theorem 3 for a general potential V as in the paper, Propositions 4 and 5. For these there are only the two audits.

### 9.4 Provenance of the paper, sentence by sentence

- "The local set-up in Section 2 ... and the two lemmas in Section 6 come from the earlier proof of the weaker bound C_M E^{3/2}": right. `../nodal-curvature/CONSTRUCTOR.md` (4.2 and Lemma 7 there) has the positive solution and the function F; `../nodal-curvature/BLIND.md` has Lemma 7 (= Lemma 16) and Proposition 8 (= Lemma 17, other radii).
- "Another AI agent checked every step of the paper and found no gap. After this check only credits, remarks and the wording about the logarithm were changed": right, by 9.1.
- "A further AI agent, which had seen only the statements, found a different proof ... The two proofs differ in the local bound and in the summation over the discs. The charts, the function F, the use of Dong's function and the idea of Section 6 are the same": right, by 9.3.
- "... passed the first check only": right for the state of 12:59 UTC; W6a brings it up to date.
- "were tested numerically for many configurations": right (`scripts/`, Section 10 of `CONSTRUCTOR.md`).

### 9.5 What the three checks are worth

All texts (proof, two audits, reconstruction) come from AI agents of the same kind, so they can share a blind spot. The next useful step is a human reader. I agree with the first audit on where to begin: Lemma 9 with (3.5) and (3.6); (4.7)-(4.9); Lemma 13; Lemma 15.

## 10. The new version of the paper (22 December 2026, 16:38 UTC)

Object: `papers/p257-total-curvature-nodal-lines-linear-bound.tex`, sha256 `3fad0ce9c073d90e37cc18082384687dc43303d295de7e48cbb603be821a1676`; PDF, sha256 `639ed686ef3ad90853a627da5f0cad5eacb788a92c529d50b5472a600537304f`. Frozen copy: `audit-second/paper-3fad0ce9.tex`. The writer's list of
changes is Section F of `PAPER-CORRECTIONS.md`. I compared the new file with the audited one (`diff`). There are three changed paragraphs: Section 1.2 after Theorem 2 (W2, W5), Section 1.3 "Growth" (W1, W3, W4), and the second paragraph of Provenance (W6a with the optional sentence). Everything else is identical. The proofs (Sections 2-8) are unchanged: part
hash `921e49d19bfd192acc79af993532e005bffd90b1f8bebe348899e9322318fc1b`, as before; the part hash of Section 1.2 is now `d5d9434d9ac51dd907440a5437c288f9345538600f74d0d3bca1226dbd78addf` because of the two remarks W2 and W5. The statements of the theorems and propositions are unchanged. Two places are not in my words, and both are right and better than mine: the end
of W2 ("at most C'E, where C' depends also on the immersion"; I checked the example that the writer gives), and the first sentence of W6a ("The second one gave its verdict before it had read the report of the first one"; this is exactly what happened). I compiled the file once (pdflatex, three passes): 19 pages, no warning, no undefined reference, no overfull box; the text of my
PDF is the same as the text of the PDF in `papers/`. **The verdict VALID holds for this version.**

*Sheet and status files.* The writer's texts are in `SHEET-TEXT.md`, part (e). They agree with W6b and W6c; S4 has "goes back to" instead of my "a classical estimate of", which is more exact. Each old text of S1-S4 occurs exactly once in `problem.tex` (sha256 `1b43b0b6...`), and each old text for the status files exactly once in `problems.yaml` and `project_status.yaml`.
With all four pairs the sheet compiles: 4 pages as before, no overfull box. One place is missing in part (e): `scripts/target_pages.py`, see W6c. At 16:44 UTC these texts were not yet on the sheet and in the status files; I have not seen a later state.

*Fourth reading.* After the comparison I read Sections 1-8 of the new version once more from the beginning and derived every step again, with the constants. Result: no error, no gap.
