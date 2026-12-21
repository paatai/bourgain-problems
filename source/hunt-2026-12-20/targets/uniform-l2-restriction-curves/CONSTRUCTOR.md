# Uniform L^2 restriction of toral eigenfunctions to curves (P231): constructor's write-up

Written by literature worker L03, 21 December 2026 (about 03:50-04:30 UTC). The general-curve deduction
(Theorem A, section 3) is ours; we found no written version of it (section 5). The only non-elementary input is
Radomskii's Corollary 1.2 (arXiv:2612.26799v1, unrefereed). Everything here needs a hostile audit and a blind
reconstruction. Downloads cited below are in `source/hunt-2026-12-20/lit/refs/L03/` (not committed).

## 0. Summary

- Radomskii's Corollary 1.2 (the Cilleruelo-Granville conjecture) with eps = 1/4: every arc of length at most
  lambda^{3/4} of the circle |x| = lambda contains at most B lattice points, with B absolute.
- From this, a localized version of Huang-Zhang's argument for geodesic segments gives a uniform L^2 restriction bound
  for every compact C^2 (indeed C^{1,1}) curve on T^2. The curve is cut into pieces of length about
  (lambda K)^{-1/2}. The constant depends only on the length L and the curvature bound K, and the bound holds for
  every eigenvalue (Theorem A).
- Geodesic segments: this case of the deduction is already in print. Huang-Zhang (Anal. PDE 14 (2021), Theorem 1)
  prove ||e_lambda||_{L^2(gamma)} <~ sqrt(N_{1,lambda}) ||e_lambda||_2 with a constant independent of gamma and
  lambda, and Radomskii gives N_{1,lambda} = O(1). I found no written version of this combination; Radomskii's
  preprint is 5 days old.
- Real-analytic curves that are not geodesics were already unconditional. Bourgain-Rudnick's proof covers them, as
  Zhang-Zhu (arXiv:2606.08650, section 6) state explicitly; I re-checked the argument (section 5, item 5).
- New here: arbitrary smooth curves (points of infinite-order contact with the tangent, accumulating inflection
  points, straight pieces glued smoothly to curved ones), with an explicit dependence on (L, K) only.

## 1. Precise statement

### 1.1 Normalization
T^2 = R^2/Z^2 and e(t) = exp(2 pi i t). For an integer n >= 0 let E_n = {xi in Z^2 : |xi|^2 = n} and
lambda = sqrt(n). The eigenspace of -Delta for the eigenvalue 4 pi^2 n = 4 pi^2 lambda^2 is exactly
{ phi = sum_{xi in E_n} a_xi e(xi . x) : a_xi in C }, and ||phi||_{L^2(T^2)}^2 = sum |a_xi|^2.
Complex eigenfunctions are allowed, and every n >= 0 is covered.

Bourgain-Rudnick write -Delta phi_lambda = lambda^2 phi_lambda while working on R^2/Z^2 with frequencies |xi| = lambda.
Huang-Zhang work on R^2/(2 pi Z)^2 with e^{i xi . x}. Passing between the two conventions rescales lengths by 2 pi and
curvatures by 1/(2 pi), which changes only the constant below.

### 1.2 Admissible arcs
An admissible arc is a map gamma : [0, L] -> R^2, composed with the projection R^2 -> T^2 without further mention
(phi is Z^2-periodic), such that:
- L > 0 is the length;
- |gamma'(t)| = 1 for all t (unit speed);
- gamma' is Lipschitz with constant K >= 0, i.e. |gamma'(s) - gamma'(t)| <= K |s - t|.
For gamma in C^2 the last condition says exactly that the curvature satisfies |gamma''| <= K.

Every compact regular C^2 curve in T^2 becomes an admissible arc (or a closed loop, which we cut at one point) after
reparametrization by arclength, with K = max curvature < infinity. This holds whether the curve is embedded or only
immersed, closed or with endpoints, and with or without self-intersections. In particular it covers:
- geodesic segments of any direction and any length (K = 0), including ones that wrap around T^2 many times;
- inflection points, and points where the curvature vanishes to infinite order;
- straight pieces joined smoothly to curved ones, and accumulating inflection points.
A finite union of admissible arcs is also allowed, e.g. polygons, or curves with corners or cusps between C^2 pieces.

The following are not covered by this proof:
- curves of infinite length;
- C^1 or C^{1,alpha} curves with unbounded curvature that do not split into finitely many admissible arcs;
- lower bounds, which are false for segments: sin(2 pi n x_1) vanishes on {x_1 = 0};
- dimensions d >= 3.

### 1.3 Theorem A
Let B := B_{1/4} >= 1 be the constant of Radomskii's Corollary 1.2 with eps = 1/4 (section 2). For every integer
n >= 1, every eigenfunction phi = sum_{xi in E_n} a_xi e(xi . x), and every admissible arc gamma with length L and
Lipschitz constant K of gamma',

    int_0^L |phi(gamma(t))|^2 dt  <=  138 * B * max(1, K)^{1/4} * (L + 1/2) * ||phi||_{L^2(T^2)}^2 .

For n = 0, phi is constant and the left side equals L ||phi||_2^2.

### 1.4 Corollary (answer to the BGT question, P231)
Let Sigma in T^2 be a finite union of admissible arcs gamma_1, ..., gamma_r with lengths L_i and curvature bounds K_i.
Then for every eigenfunction phi of the Laplacian on T^2, of any eigenvalue,

    ||phi||_{L^2(Sigma)}^2 <= C_Sigma^2 ||phi||_{L^2(T^2)}^2,   C_Sigma^2 := 138 B sum_i max(1, K_i)^{1/4} (L_i + 1/2).

Here L^2(Sigma) is taken with respect to arclength, i.e. 1-dimensional Hausdorff measure on Sigma. For an immersed
curve, int_Sigma f dH^1 <= sum_i int_0^{L_i} f(gamma_i(t)) dt for f >= 0, by the area formula: the multiplicity is
at least 1 on the image.

What the constant depends on:
- only the lengths and curvature bounds of the pieces, and the absolute constant B;
- not on n, on phi, on the position or direction of the curve, or on any higher derivative of gamma;
- no threshold lambda > Lambda_Sigma is needed.

B is ineffective, because Radomskii's Proposition 1.1 only asserts that P and C_0 exist. In particular, every geodesic
segment of length at most L satisfies ||phi||_{L^2(gamma)}^2 <= 138 B (L + 1/2) ||phi||_2^2, uniformly in its
direction and position.

### 1.5 Reduction form (no arithmetic input)
Let M_n be the maximal number of points of E_n on an arc of length at most lambda^{3/4} of the circle |x| = lambda.
The proof in section 3, word for word with B replaced by M_n, gives

    int_0^L |phi(gamma(t))|^2 dt <= 138 * M_n * max(1, K)^{1/4} * (L + 1/2) * ||phi||_2^2 .

So uniform restriction to all C^2 curves follows from the arc bound at the single scale lambda^{3/4}, i.e.
Cilleruelo-Granville with eps = 1/4. For geodesic segments the scale lambda^{1/2} suffices, and it is also necessary
there (Huang-Zhang, (T2) and (T2sharp); section 5).

## 2. Black-box inputs (exact citations)

### (R) Radomskii's Corollary 1.2
A. Radomskii, "Lattice points on short arcs and divisors in short intervals", arXiv:2612.26799v1, submitted
16 December 2026. Human author (HSE University, Moscow); unrefereed; no statement about AI use. TeX source
`lit/refs/L03/rad2612.26799/DIVISORS_FINAL.tex`, read in full through section 1.

> Corollary 1.2 (label C.CIRCLE). "For any eps in (0,1) the number of lattice points on an arc of length at most
> R^{1-eps} of the circle u^2+v^2=R^2 is O_eps(1), uniformly in R>0 and in the choice of the arc."

How Radomskii derives it:
- Corollary 1.2 follows from Corollary 1.1 (label T.ELLIPSE): for a fixed positive definite integral binary form Q,
  any positive integer m and any E in R^2 with diam E <= m^{1/2-eps},
  #{(u,v) in E cap Z^2 : Q(u,v) = m} <<_{Q,eps} 1. He takes Q = u^2+v^2, m = R^2, replaces eps by eps/2, and uses
  that the diameter of an arc is at most its length.
- Corollary 1.1 follows from Theorem 1.1 (label T.ELLIPSE.UNIFORM): "Let eps>0. For any integer m>=2, any positive
  definite binary quadratic form Q(u,v)=au^2+buv+cv^2 with integer coefficients, and any set E in R^2 with
  diam_Q E <= m^{1/2-eps}, we have #{(u,v) in E cap Z^2 : Q(u,v)=m} <<_eps 1."
- The proof of Theorem 1.1 rests on Proposition 1.1 (label P.VOJTA): "For any positive integer r and any rational
  number eta in (0,1) there exist a nonzero polynomial P in Q[t_1,...,t_r] and a positive constant C_0 with the
  following property. Let z_j=a_j/b_j, where a_j,b_j are positive integers with a_j>b_j and (a_j,b_j)=1 for
  1<=j<=r. If P(z_1,...,z_r) != 0, then (1-eta) sum_j log a_j <= log rad(prod_j a_j b_j (a_j-b_j)) + C_0."

Formal status of Proposition 1.1:
- Radomskii derives it as the case K = Q, u = 1 of OpenAI's `jointRadicalBound`, citing
  "Theorem jointRadicalBound in Bounds.lean ... openai/math/tree/0a7d702ba75d/lean/OAI/NumberTheory/Vojta/Unbounded/LinearForms".
- `jointRadicalBound : JointRadicalBound` is proved in `LinearForms/Bounds.lean`. It is used in
  `Unbounded/RelativeJacobian.lean` (relativeJacobianBound), which is used in `Unbounded/RelativeTruncatedHeight.lean`
  line 31 to prove the UnboundedVojta challenge theorem
  `OAI.NumberTheory.Vojta.Unbounded.relative_truncated_height_inequality`.
- Sutherland's page (math.mit.edu/~drew/vojta/, updated 2026-12-15 15:13 UTC; openai/math commit d8a83e95f278,
  Lean v4.34.1) reports that this theorem "depends on axioms: [propext, Classical.choice, Quot.sound]". It also
  reports that all 1789 modules pass leanchecker and lean4lean replay, and the source scan finds 0 `axiom` and
  0 `sorry`. The scan also counts 19 matches for the word `admit`. The ones I inspected, in the Vojta tree, are in
  comments; in any case the axiom print above rules out `sorryAx` in the dependency cone.
- The `lean/OAI/NumberTheory/Vojta` tree is identical (git tree 026b3822...) at the commit Radomskii cites
  (0a7d702, 12 Dec) and at the commit Sutherland checked (d8a83e9, 15 Dec).
- So the Lean theorem Radomskii uses has a kernel-checked proof on standard axioms.
- Not machine-checked: that the Lean statement `JointRadicalBound` says what Proposition 1.1 says. Sutherland: "The
  statements checked are those in OpenAI's challenge files; whether they say what the papers claim is a separate
  question". Radomskii's paper gives the translation, and I checked it against the Lean definitions:
  - height is the absolute logarithmic height, so h(a/b) = log a when a > b >= 1 and (a, b) = 1;
  - `Gauge.mean (jointRad z)` over Q is sum_{p | prod a_j b_j (a_j - b_j)} log p = log rad(...);
  - `cost 1 Q` = 1.
- Radomskii's derivation Prop 1.1 => Thm 1.1 => Cor 1.1 => Cor 1.2 is human-written and not formalized. A second
  reader is checking it.

What is used here is only:

> (R') For every n >= 1, every arc of length at most lambda^{3/4} (lambda = sqrt n) of the circle |x| = lambda
> contains at most B points of Z^2.

This is Corollary 1.2 with eps = 1/4 and R = lambda. Theorem 1.1 (uniformity in the form) is not needed for the
standard torus. It would matter only for the remark on other flat tori in section 3.9.

### (E) Elementary facts, all proved in section 3
- Lemma 1: a strip meets a circle in at most two short arcs.
- Lemma 3: one integration by parts.
- Lemma 4: Schur's test.

Nothing else is used: no divisor bound #E_n << n^{o(1)}, no stationary phase, no Jarnik, no Cilleruelo-Cordoba.

## 3. Proof of Theorem A

Fix n >= 1, lambda = sqrt(n) >= 1, E = E_n, phi = sum_{xi in E} a_xi e(xi . x), and an admissible arc gamma with
parameters L and K. Put

    Kt := max(1, K),    delta := (1/2) (lambda Kt)^{-1/2}  in (0, 1/2].

We use repeatedly that lambda Kt = 1/(4 delta^2). Hence 2 lambda Kt delta = 1/(2 delta) and
2 lambda Kt = 1/(2 delta^2).

### 3.1 Decomposition of the curve
Let J := ceil(L/delta). Split [0, L] into J consecutive closed intervals I_1, ..., I_J of common length
L/J <= delta. Let t_j be the left endpoint of I_j and omega_j := gamma'(t_j), a unit vector. Then

    (3.1)  int_0^L |phi(gamma(t))|^2 dt = sum_{j=1}^J int_{I_j} |phi(gamma(t))|^2 dt.

Curved and flat parts are not treated separately. Every piece gets the same estimate, which uses only that gamma'
moves by at most K delta on a piece; at this scale every C^{1,1} curve is "straight at the wavelength level".
Expanding |phi|^2 = sum_{xi,eta} a_xi conj(a_eta) e((xi - eta) . x) gives

    (3.2)  int_{I_j} |phi(gamma(t))|^2 dt = sum_{xi, eta in E} a_xi conj(a_eta) M_j(xi, eta),
           M_j(xi, eta) := int_{I_j} e((xi - eta) . gamma(t)) dt,

and M_j(eta, xi) = conj(M_j(xi, eta)).

### 3.2 Lemma 3 (one piece, one integration by parts)
For all j and all xi, eta in E,

    (3.3)  |M_j(xi, eta)| <= 2 delta / (1 + delta |(xi - eta) . omega_j|).

Proof. Put h(t) := (xi - eta) . gamma(t). Then M_j = int_{I_j} e(h(t)) dt, h'(t) = (xi - eta) . gamma'(t), and
h'(t_j) = (xi - eta) . omega_j. Since |xi - eta| <= 2 lambda and gamma' is K-Lipschitz, h' is Lipschitz with
constant 2 lambda K <= 2 lambda Kt = 1/(2 delta^2). For t in I_j,

    (3.4)  |h'(t) - h'(t_j)| <= 2 lambda K |t - t_j| <= 2 lambda Kt delta = 1/(2 delta).

Case delta |h'(t_j)| <= 1. Trivially |M_j| <= |I_j| <= delta <= 2 delta / (1 + delta |h'(t_j)|).

Case delta |h'(t_j)| > 1. By (3.4), on I_j = [alpha, beta] we have
|h'(t)| >= |h'(t_j)| - 1/(2 delta) >= |h'(t_j)|/2 =: A > 0. So 1/h' is Lipschitz on I_j, and
(d/dt) e(h(t)) = 2 pi i h'(t) e(h(t)). Integration by parts (valid for absolutely continuous functions) gives

    int_alpha^beta e(h) dt = [ e(h) / (2 pi i h') ]_alpha^beta + (1/(2 pi i)) int_alpha^beta e(h(t)) h''(t) / h'(t)^2 dt,

where h'' exists a.e. and |h''| <= 1/(2 delta^2). Using beta - alpha <= delta and A = |h'(t_j)|/2,

    |M_j| <= 1/(pi A) + (beta - alpha) (1/(2 delta^2)) / (2 pi A^2)
          <= 2/(pi |h'(t_j)|) + 1/(pi delta |h'(t_j)|^2)
          <= 3/(pi |h'(t_j)|),

where the last step uses delta |h'(t_j)| > 1. That condition also gives delta |h'(t_j)| >= (1 + delta |h'(t_j)|)/2,
hence 3/(pi |h'(t_j)|) <= (6/pi) delta / (1 + delta |h'(t_j)|) <= 2 delta / (1 + delta |h'(t_j)|). QED

### 3.3 Lemma 1 (a strip meets a circle in at most two short arcs)
Let lambda > 0, omega in S^1, s in R and T > 0. The set S := {x in R^2 : |x| = lambda, |x . omega - s| <= T} is
contained in the union of at most two closed arcs of the circle |x| = lambda, each of length at most pi sqrt(lambda T).

Proof. Write x = lambda (cos(theta) omega + sin(theta) omega_perp) with theta in [-pi, pi], so that
x . omega = lambda cos(theta). Let [u, v] := [(s - T)/lambda, (s + T)/lambda] cap [-1, 1]; if it is empty, S is
empty. Otherwise S corresponds to theta in Theta_+ union (-Theta_+), where
Theta_+ := {theta in [0, pi] : cos(theta) in [u, v]} = [arccos v, arccos u], because cos is a decreasing bijection
[0, pi] -> [-1, 1].

The length of Theta_+ is int_u^v g(y) dy with g(y) = (1 - y^2)^{-1/2} and h := v - u <= min(2T/lambda, 2).
- g is even and increasing in |y|, so among intervals [u, u + h] in [-1, 1] the integral is largest for [1 - h, 1].
  Indeed F(u) := int_u^{u+h} g has F'(u) = g(u + h) - g(u), which is <= 0 for u <= -h/2 and >= 0 for u >= -h/2.
  So F is maximal at u = -1 or at u = 1 - h, and both give int_{1-h}^1 g by symmetry.
- int_{1-h}^1 g = arccos(1 - h) = 2 arcsin(sqrt(h/2)) <= pi sqrt(h/2) <= pi sqrt(T/lambda). This uses
  arcsin(y) <= (pi/2) y on [0, 1], which holds because arcsin is convex there.

The two arcs lambda Theta_+ and its mirror image have length lambda |Theta_+| <= pi sqrt(lambda T). QED

### 3.4 Lemma 2 (lattice points in a strip)
For T > 0 let N(T) := sup_{omega in S^1, s in R} #{eta in E : |eta . omega - s| <= T}. Then

    (3.5)  N(T) <= 2 B (1 + pi T^{1/2} lambda^{-1/4}).

Proof. By Lemma 1 these eta lie on at most two arcs of length at most l := pi sqrt(lambda T). An arc of length l is the
union of ceil(l / lambda^{3/4}) arcs of length at most lambda^{3/4}, and each of these contains at most B points of
E by (R'). So the count is at most 2 B ceil(l lambda^{-3/4}) <= 2 B (1 + pi T^{1/2} lambda^{1/2 - 3/4}). If l exceeds
the circumference, the "arc" is the whole circle and the same covering argument applies. QED

### 3.5 Lemma 4 (Schur's test)
Let E be finite and let M : E x E -> C satisfy |M(eta, xi)| = |M(xi, eta)|. Then
|sum_{xi,eta} a_xi conj(a_eta) M(xi, eta)| <= (max_xi sum_eta |M(xi, eta)|) sum_xi |a_xi|^2.

Proof. Use |a_xi| |a_eta| <= (|a_xi|^2 + |a_eta|^2)/2 and the symmetry of |M| for the second half. QED

### 3.6 Dyadic counting of the row sums
Fix j and xi in E, and let D(eta) := |(eta - xi) . omega_j|. Split E into

    S_0 := {eta : D(eta) <= 1/delta},   S_k := {eta : 2^{k-1}/delta < D(eta) <= 2^k/delta}  (k >= 1).

On S_k we have 1/(1 + delta D(eta)) <= 2^{1-k}: for k = 0 because 1 <= 2, and for k >= 1 because
1 + delta D > 2^{k-1}. Also S_k is contained in {eta : |eta . omega_j - xi . omega_j| <= 2^k/delta}, so
#S_k <= N(2^k/delta). Only k <= log_2(2 lambda delta) + 1 actually occur, since D(eta) <= |eta - xi| <= 2 lambda, but
this is not needed. By (3.3) and (3.5),

    sum_{eta in E} |M_j(xi, eta)| <= 2 delta sum_{k>=0} 2^{1-k} N(2^k/delta)
                                 <= 2 delta sum_{k>=0} 2^{1-k} * 2B (1 + pi 2^{k/2} delta^{-1/2} lambda^{-1/4})
                                  = 4 B delta (4 + pi delta^{-1/2} lambda^{-1/4} sum_{k>=0} 2^{1-k/2})
                                  = 4 B delta (4 + pi (2/(1 - 2^{-1/2})) delta^{-1/2} lambda^{-1/4}).

Now delta^{-1/2} = sqrt(2) (lambda Kt)^{1/4}, so delta^{-1/2} lambda^{-1/4} = sqrt(2) Kt^{1/4}: the dependence on
lambda cancels exactly. Since 2/(1 - 2^{-1/2}) < 6.83, pi sqrt(2) 6.83 < 30.35 and Kt >= 1,

    (3.6)  sum_{eta in E} |M_j(xi, eta)| <= 4 B delta (4 + 30.35 Kt^{1/4}) <= 138 B Kt^{1/4} delta.

### 3.7 Conclusion
By (3.2), Lemma 4 (which applies because |M_j(eta, xi)| = |M_j(xi, eta)|) and (3.6),
int_{I_j} |phi o gamma|^2 <= 138 B Kt^{1/4} delta sum |a_xi|^2. Sum over j using (3.1) and
J delta <= (L/delta + 1) delta = L + delta <= L + 1/2:

    int_0^L |phi(gamma(t))|^2 dt <= 138 B Kt^{1/4} (L + 1/2) ||phi||_{L^2(T^2)}^2.   QED

### 3.8 Sanity checks
(a) Horizontal segment of length 1. Directly,
    int_0^1 |phi(x, y_0)|^2 dx = sum_{xi_1} |sum_{xi_2 : (xi_1, xi_2) in E} a_xi e(xi_2 y_0)|^2 <= 2 ||phi||_2^2,
    since each xi_1 has at most two partners xi_2. This is consistent with Theorem A.
(b) Long segments. For irrational omega, (1/L) int_0^L |phi(x_0 + t omega)|^2 dt -> ||phi||_2^2 as L -> infinity
    (Weyl), so linear growth in L is necessary.
(c) Segments (K = 0). One may instead take a single piece (delta replaced by L); the strips then have width 2^k/L and
    the arcs have length about (lambda 2^k / L)^{1/2}. This is exactly Huang-Zhang's proof of (T2), which needs only
    the scale lambda^{1/2}.
(d) Consistency at the segment level. Huang-Zhang (T2sharp): for each lambda there is a segment and an eigenfunction
    with ||e_lambda||_{L^2(gamma)} ~ sqrt(N_{1,lambda}) ||e_lambda||. So any uniform bound for unit segments forces
    N_{1,lambda} = O(1), and (R) indeed gives N_{1,lambda} <= B (1 + pi c) for caps of radius c lambda^{1/2}.
(e) Curves with nonvanishing curvature. Theorem A reproves the upper half of Bourgain-Rudnick's Theorem 1 for d = 2,
    with a constant depending only on (L, K). It uses the much stronger input (R) where B-R needed only Jarnik's
    theorem.

### 3.9 Remarks
- Immersed or closed curves and self-intersections: the argument is local in t and never uses injectivity.
- Piecewise curves: add the bounds of the pieces.
- Regularity: only the Lipschitz constant of gamma' enters, never a higher derivative. One integration by parts is
  enough because the dyadic counts grow like 2^{k/2} while the kernel decays like 2^{-k}.
- Other flat tori (not needed for P231, not audited): if the Gram matrix of the dual lattice is proportional to an
  integral binary form Q, the same proof works with Radomskii's Corollary 1.1 / Theorem 1.1 in place of
  Corollary 1.2, with B depending on the torus.

### 3.10 Numerical sanity checks (not part of the proof)
Scripts: `lit/refs/L03/check_restriction.py` and `lit/refs/L03/check_lemma1b.py`.

- Lemma 1, 20,000 random (lambda, T, s) with lambda in [1, 10^4] and T in [10^{-3}, 10^{4.5}]: Theta_+ is always an
  interval, and the sampled max of lambda |Theta_+| / (pi sqrt(lambda T)) was 0.969. CORRECTION (audit): the analytic
  supremum of this ratio is exactly 1, attained in the limit T -> lambda, s -> 0 (where half the circle is cut out);
  the random search did not reach the boundary case. The bound (ratio <= 1) holds, so Lemma 1 is unaffected. Separately,
  scripts/check_restriction.py prints 1.6548 for "Lemma 1" because it measures the merged arc rather than the per-arc
  quantity Lemma 1 bounds; that is a script-reporting artifact, not a counterexample.
- Lemma 3: max of |M_j| / (2 delta / (1 + delta |h'(t_j)|)) is between 0.55 and 0.64. Tested with n = 4225, 160225 and
  359125, 400 random pairs each, on three unit-speed curves of length 2 built from their curvature:
  - kappa = 3 sin(7t), with inflection points;
  - a curve whose curvature vanishes to infinite order at t = 1;
  - a segment.
- Top eigenvalue of the restriction Gram matrix (xi, eta) -> int_0^2 e((xi - eta) . gamma(t)) dt, i.e. the sup of
  int |phi o gamma|^2 / ||phi||_2^2, for the same three curves:
  - n = 65 (#E = 16): 4.02 / 3.78 / 4.00;
  - n = 4225 (#E = 36): 3.55 / 3.63 / 4.00;
  - n = 71825 (#E = 72): 3.12 / 3.99 / 4.00;
  - n = 160225 (#E = 96): 3.73 / 3.63 / 4.00.
  There is no growth in n. The horizontal segment of length 2 gives exactly 4 = 2 x 2, as in 3.8(a).

## 4. Uniformity over all eigenvalues: checklist
1. delta depends on lambda, but lambda enters the final bound only through delta^{-1/2} lambda^{-1/4} = sqrt(2) Kt^{1/4}
   (section 3.6) and J delta <= L + delta (section 3.7). Both are free of lambda.
2. lambda >= 1 is used only to get delta <= 1/2 in J delta <= L + 1/2. The case n = 0 is trivial. No condition
   lambda > Lambda_Sigma appears.
3. (R') is used for every n >= 1 and for arcs of length at most lambda^{3/4}. This is covered by "uniformly in R>0
   and in the choice of the arc" with R = lambda and eps = 1/4 (R^{1-eps} = lambda^{3/4}). For R^2 = n not a sum of
   two squares, E is empty and there is nothing to prove.
4. The strip widths T = 2^k/delta range over all T >= 1/delta, and Lemmas 1 and 2 hold for every T > 0. When
   T >= lambda, the bound pi sqrt(lambda T) already exceeds half the circumference, and Lemma 2 just bounds #E by
   2B(1 + pi T^{1/2} lambda^{-1/4}). No cutoff in k is needed because sum_k 2^{-k/2} converges.
5. Regime K >> lambda (pieces shorter than a wavelength): nothing changes. Then delta < 1/(2 lambda), and (3.6) holds
   as written.
6. Fixed gamma and lambda -> infinity: the bound is constant.
7. The diagonal xi = eta is included: M_j(xi, xi) = |I_j| <= delta, consistent with (3.3).

## 5. Literature check: is this deduction already written?
All sources below were fetched and read; the files are in `lit/refs/L03/`.

1. P. Sarnak, letter to A. Reznikov, June 2008 (publications.ias.edu/sites/default/files/SarnakJun08LtrNEW.pdf;
   `sarnak2008/`), point 7. "B-G-T ask if for the standard flat torus the L2 restriction of an eigenfunction to a
   fixed curve is uniformly bounded. I looked at this for the case that curve is a geodesic segment and found after
   some analysis and reductions that this is equivalent to the question of whether there is a universal constant K
   such that for any arc of length sqrt(R) of any circle radius R centered at 0, the number of integer lattice points
   on the arc is bounded by K."
   Geodesic segments only; the equivalence is stated but no proof is written.
2. Bourgain-Rudnick, C. R. Math. 347 (2009) 1249-1253, arXiv:0907.4824 (`src_0907.4824/main.tex`).
   - Introduction: Sarnak's equivalence as quoted on the P231 sheet.
   - Then: "It is reasonable to believe that Theorem 1 holds in any dimension, and one could further conjecture an
     upper bound without curvature assumptions."
   - Theorem 1 covers d = 2, 3 and smooth hypersurfaces with non-zero curvature; the constants depend on Sigma and
     lambda > Lambda is required.
   - No conditional statement for general curves.
3. Bourgain-Rudnick, GAFA 22 (2012) 878-937, arXiv:1105.0018 (`src_1105.0018/retriction3dimrev.tex`).
   - Conjecture (lines 422-432): "Let d>=2 be arbitrary and Sigma in T^d a real analytic hypersurface. Then, for some
     constant C_Sigma, all eigenfunctions phi_lambda of T^d satisfy ||phi_lambda||_{L^2(Sigma)} <= C_Sigma
     ||phi_lambda||_2 ..."
   - Lines 448-452: "As said earlier, even for d=2 and Sigma a straight line segment in T^2, (eq23) remains open and
     is roughly equivalent with the arithmetic statement that the number of lattice points on an arc of size
     sqrt(lambda) on the circle |x|=lambda is bounded by an absolute constant."
   - PRIOR ART (corrected after audit): section 11 (Theorem 6 and Lemma 11.4) already proves uniform L^2 restriction
     for every C^2 curve on T^2 for the eigenvalues whose lattice points E_n are lambda^{1-eps}-separated, i.e. for
     almost all eigenvalues, by the same localization idea used here. What is genuinely new in Theorem A is only the
     extension to EVERY eigenvalue, replacing the separation hypothesis by bounded multiplicity at scale lambda^{3/4}
     (Radomskii Cor 1.2 at eps=1/4), with an explicit constant depending only on (L, K). This is short-deduction-level
     novelty, and it is conditional: Radomskii's preprint is unrefereed (Dec 2026) and its arithmetic input is the
     AI-generated Lean `jointRadicalBound` (kernel-checked, but the statement's meaning checked only by human readers);
     the constant B is ineffective.
4. X. Huang, C. Zhang, "Restriction of toral eigenfunctions to totally geodesic submanifolds", Anal. PDE 14 (2021)
   861-880, arXiv:1902.09019 (`src_1902.09019/paper.tex`). Refereed.
   - Theorem 1 (label prop1): "Let gamma in T^2 be a geodesic segment. Then ||e_lambda||_{L^2(gamma)} <~
     sqrt(N_{1,lambda}) ||e_lambda||_{L^2(T^2)}, where the constant is independent of gamma and lambda. Moreover,
     for any fixed eigenvalue lambda, there exist a geodesic segment gamma and an eigenfunction e_lambda such that
     ||e_lambda||_{L^2(gamma)} ~ sqrt(N_{1,lambda}) ||e_lambda||_{L^2(T^2)}."
   - Conventions: segments have unit length; T^2 = R^2/(2 pi Z)^2; N_{1,lambda} is the maximal number of lattice
     points in a lambda^{1/2}-cap, i.e. the intersection of lambda S^1 with a ball of radius about lambda^{1/2}.
   - After the theorem: "To prove uniform L^2 geodesic restriction bound on T^2 is equivalent to prove
     N_{1,lambda} <~ 1, which is a currently open problem. Of course, this result is already known to experts (see
     e.g. [BR2011, page 1]), but we also give a short proof here for the sake of completeness."
   - Their proof of (T2), in their section 2, is the dyadic strip count of our section 3.6 with delta = 1.
   - Theorem 2 treats rational slopes unconditionally; for slope p/q their proof gives int_gamma |e_lambda|^2 <~ |q|,
     an upper bound from the method, not a sharpness claim.
   - Consequence: the geodesic-segment case of our deduction is written, in a refereed paper. Only Radomskii needs to
     be plugged in. A cap of radius c lambda^{1/2} is an arc of length at most pi c lambda^{1/2}, which is covered by
     at most 1 + pi c arcs of length lambda^{3/4} once lambda >= 1; so N_{1,lambda} <= B (1 + pi c).
5. C. Zhang, Z. Zhu, "Restriction estimates for toral eigenfunctions and lattice points in spherical regions",
   arXiv:2606.08650 (June 2026; Tsinghua; preprint) (`src_2606.08650/paper3.tex`).
   - Section 6, after their statement of B-R's results: "It is conjectured that the uniform bound should hold for any
     real-analytic curve. Bourgain-Rudnick's proof in [BR2011] actually gives the uniform bound (unf) for any
     real-analytic curve that is not a geodesic. Thus geodesics are the only unsolved case for (unf) among all
     real-analytic curves."
   - Their Remark (line 831): "For 1<=L<=lambda^{1/2}, we conjecture that the correct bounds should be
     T_{d,1}(lambda,L;C) <~ 1 ... Bourgain-Rudnick [Lemma 2.1] proved that T_{2,1}(lambda,lambda^{1/2};C) <~ log lambda."
   - My check of their claim: in B-R's d = 2 argument the off-diagonal terms are bounded by
     #E_n * sup_{|zeta| >= c lambda^{1/3}} |sigma^(zeta)|. A real-analytic arc that is not a segment has finite-order
     contact with every line, so |sigma^(zeta)| <~ |zeta|^{-1/m} by van der Corput, and the off-diagonal part is
     <~ lambda^{o(1) - 1/(3m)} -> 0. The diagonal blocks have at most 2 points each. (The constant depends on Sigma.)
   - The argument fails for C^infinity curves with a point of infinite-order contact: there sigma^ need not decay
     polynomially, while #E_n can be as large as exp(c log lambda / log log lambda). That case is exactly where
     Theorem A is new.
6. N. Burq, P. Germain, M. Sorella, H. Zhu, "Trace and observability inequalities for Laplace eigenfunctions on the
   torus", arXiv:2507.16599 (2025) (`src_2507.16599/main.tex`).
   - Their "State of the art" lists, for the trace inequality, only: d = 2 with f in L^2 (Zygmund); Fourier
     coefficients in l^{d/(d-1)}; "d=2,3 and mu is the superficial measure on a nonempty open subset of a smooth
     (d=2) or analytic (d=3) hypersurface with non-vanishing Gaussian curvature" (B-R); and rational hyperplanes
     (Huang-Zhang).
   - Their open questions concern d >= 3. Nothing on Cilleruelo-Granville => curves.
7. Radomskii 2612.26799. A grep of the TeX for eigenfunction, restriction, Bourgain, Rudnick, Sarnak, Burq, nodal,
   torus and Laplac finds nothing; the one "restriction" is an equation label. His stated applications are divisors
   in short intervals, Ruzsa's conjecture, Gabdullin's conjecture and L^4 norms.
8. Searches for later uses, 21 Dec 2026:
   - Semantic Scholar citations of 2612.26799: none.
   - Citations of Huang-Zhang: 12. The 2026 ones are Demeter 2611.29806 (paraboloid in T^4), Wang-Zhang 2609.18290
     (codimension two, general manifolds; abstract read), 2608.08893 (discrete spherical averages) and Zhang-Zhu
     2606.08650. None concerns curves in T^2 after Radomskii.
   - Our arXiv math and math-ph harvest (1 Nov - 21 Dec 2026), grep for restrict + torus + eigenfunction: only
     Demeter 2611.29806.
   - Same harvest, Cilleruelo|Granville: Radomskii is the only relevant hit.
   - Same harvest, "Radomskii": only Ding 2503.22700, which cites an older Radomskii result.
   - Palomar (3,612 entries) and Hexagon (7,130 works) dumps: no entry on toral eigenfunction restriction or on
     lattice points on arcs.

Conclusion of the literature check:
- Geodesic segments: Radomskii Cor 1.2 plus Huang-Zhang Thm 1 (published) give a uniform bound for all geodesic
  segments, with a constant independent of the segment. This is a direct substitution that I have not found written
  anywhere.
- Real-analytic curves, i.e. the d = 2 upper bound (eq23) of Bourgain-Rudnick's Conjecture: segments as above, and
  non-geodesic curves by B-R's proof (Zhang-Zhu's remark, re-checked). So that conjecture in d = 2 now follows from
  posted results, with the lower bound for nonvanishing curvature already due to B-R.
- All compact C^2 curves, with constants depending only on (L, K): Theorem A. It localizes Huang-Zhang's proof at
  scale (lambda K)^{-1/2} and needs the arc bound at scale lambda^{3/4}, beyond the lambda^{1/2} of the segment case.
  Cilleruelo-Cordoba is not enough; Radomskii is. NOTE (audit): Bourgain-Rudnick section 11 already proves this for
  almost all eigenvalues (the lambda^{1-eps}-separated ones) by the same localization; the novelty here is the
  extension to every eigenvalue, conditional on Radomskii. Modest, short-deduction-level novelty.

## 6. What a hostile auditor should attack
1. Input (R):
   - Radomskii's quantifiers ("uniformly in R>0 and in the choice of the arc"; arcs of length at most R^{1-eps});
   - his proof of Theorem 1.1 from Proposition 1.1 (with the second reader);
   - the match between Lean `JointRadicalBound` and Proposition 1.1 (K = Q, u = 1, cost = 1, `Gauge.mean (jointRad z)`
     = log rad(...), height = log a_j). I checked this match; Sutherland's checks cover the proof, not the meaning of
     the statement.
2. Lemma 1: the arc length bound pi sqrt(lambda T), in particular the endpoint maximization of int g.
3. Lemma 3: the case split, the factor 2 in A = |h'(t_j)|/2 coming from (3.4), and the constants.
4. The choice delta = (1/2)(lambda Kt)^{-1/2} and the cancellation delta^{-1/2} lambda^{-1/4} = sqrt(2) Kt^{1/4}.
5. Measures: L^2(Sigma) is taken with arclength, and immersed curves are handled by the area formula.
6. Reading of the BGT question: a fixed smooth curve, with a constant allowed to depend on it. Theorem A gives more,
   since its constant depends only on (L, K).
7. Failure mode: if (R) failed at scale lambda^{3/4} but held at lambda^{1/2}, the segment case would survive through
   Huang-Zhang, but Theorem A's proof for pieces of small curvature would not. C^infinity curves with points of
   infinite-order contact would then stay open (B-R's argument handles finite type only).

## 7. Effect on other problems in the L03 batch (details in lit/L03.md)
- P315: B-R arXiv:1308.4247 Theorem 1.1, N >> lambda / B_lambda^{5/2}, combined with B_lambda = O(1) from (R).
- P233 (B-R conjecture in every dimension): affected, but only in d = 2. The upper bound (eq23) holds for every
  real-analytic curve (section 5, items 4 and 5, or Theorem A), and B-R already proved the lower bound for nowhere
  vanishing curvature, so the d = 2 conjecture is complete given (R). Not affected for d >= 3: Radomskii is about
  binary forms, while d = 3 needs counts in caps and bands on spheres.
- P256 (widths of nodal arcs): affected, but through the B-R 2011 remark (arXiv:1012.3843) that the exponent in their
  Theorem 2 improves under Cilleruelo-Granville, not through Theorem A.
