# P257: second hostile audit of "A linear bound for the total curvature of nodal lines on real-analytic surfaces"

AI-generated report (an AI agent working alone, no sub-agents), 22 December 2026.
Object: `papers/p257-total-curvature-nodal-lines-linear-bound.tex`, 19 pages, 851 lines,
sha256 `54bf1883ac712fda7127564db1f83607ac5ec0871ca1b74b4d8e4b7f504ce87e`. Frozen copy:
`audit-second/paper-54bf1883.tex`. The PDF in `papers/` (sha256 `16dcaba3...`) is the PDF of this source (I compiled
the frozen copy; the text of the two PDFs is the same).

Independence: before the first verdict I did not open AUDIT.md, BLIND.md, NOTE.md, LOG.md, CONSTRUCTOR.md or any other
working file of `nodal-curvature-log/` and `nodal-curvature/` except the folders `refs/` (papers from the literature).
Seen before the verdict: the paper, the sheet, the row of P257 in README.md, the audit protocol.

## 0. Verdict (first verdict, 22 December 2026)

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
   Largest K/((1+N) log(2+N)) for n = 2, 4, 8, 16, 32: 0.60, 0.74, 0.67, 0.63, 0.52. No growth.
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

First version of test 3 and one column of test 5 gave false large values (curvature evaluated off the nodal line; rounding error near a zero of high order). I found the cause in both cases and repaired it; the outputs in the folder are
the repaired ones, except the first column of `t5_highorder.out` for perturbation 0, which is replaced by `t5b_bessel.out`.

## 6. Proposed changes (wording and credit only; exact old and new text)

W1 and W2 I recommend. W3-W5 are optional. None of them concerns the proof. (W6: Provenance, see Section 9.)

**W1 (credit; Section 1.3, paragraph "Growth").** Lemma 16 is a version of a classical theorem. Nazarov-Polterovich-Sodin state it as (1.7) and write "This result goes back to
Gelfond"; Roy-Fortin (arXiv version, Lemma 3.2.1) derives it from Robertson's Theorem 1 (iii), an estimate with the same factor (1-r)^{-2p-1} for a function with 2p sign changes. The paper cites both
papers for other things, but not for this.
- Old: `We need one half of this result, with other radii, and we include a proof.`
- New: `We need one half of this result, with other radii, and we include a proof. The main step, the bound for the growth of a harmonic function by the number of its sign changes on a circle (Lemma~\ref{lem:carath}), is classical. It goes back to Gelfond and to Robertson; see \cite[(1.7)]{NPS05} and Lemma~3.2.1 in the arXiv version of \cite{RF15}.`

**W2 (definition (1.13); Section 1.2, after Theorem 2).** The source writes (1.13) and (1.14) "for C^2 curves in R^3". The paper replaces the length of the second derivative by |kappa|. A reader who
takes the sphere in R^3 may think of the curvature in R^3.
- Old: `The first statement is about (1.13), applied to the regular part of $Z$, and the second one covers (1.14) and (1.15).`
- New: `The first statement is about (1.13), applied to the regular part of $Z$, and the second one covers (1.14) and (1.15). (If $M$ is isometrically immersed in some $\R^k$ and the curves are regarded as curves in $\R^k$, then $\|\ddot\gamma\|\le|\kappa|+C$ with a bound $C$ for the second fundamental form. So the total curvature in $\R^k$ is at most $K_\vphi+C\,\cH^1(Z)$, and this is of order $E$, too.)`
- For (1.14) in R^k: polygons inscribed in a curve have at most the total curvature of the curve (Fenchel, Milnor); with the corners this is at most K_phi + C H^1(Z) + pi S_phi.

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

The sheet needs no change of its statements. If W2 is accepted, the same half sentence can be added there after "for the regular part of Z this is K_phi".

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
- DF88, Don92, DF90 and CL10 were read in scanned or extracted text, not in print. Gelfond's and Robertson's papers (W1) I have seen only through NPS05 and RF15.
- The proof and the Lean code of OAI26.
- Tests: double precision, finitely many examples, torus and sphere (round and deformed) only; no surface of higher genus. Theorem 3 with V different from 0 was tested only through eigenfunctions.
- The section "Special surfaces" of the sheet and the earlier notes of the project (exp(C sqrt(E)), E^{3/2}).
- Bibliography data (volumes, pages) only in part.
