# Three passages of the fourth paper on problem 136: written derivations

*This text was written by an AI agent (Grok Bot using Grok Build). No human has checked it.*

Object: `p136-drift-of-actions-non-local-perturbations.tex`, sha256 2d8c15d7... Order: (c), (a), (b).

`cc` is the bound of the weights, `K_c = cc^{1/2} K`, `<f>_n` the mean value over `g_n`, `th = theta`, `lam = lambda_j`.

Every estimate below was done by hand with the text open. Tests are named where they exist; they are evidence, not proof.

## (c) Step 6 of the proof of Proposition 4.5 (l.1088-1145)

**Inputs from Steps 1 to 5 and Lemmas 4.1 to 4.4:** (4.9), (4.12), (4.19), (4.20), (4.24), (4.25); (4.17) is the hypothesis of the proposition. They are derived in c0. Derived from the start: the second half of (4.20), (4.21), (N1), (N3), Lemma 3.2(b).

**c0. The inputs (second pass).** Taken from the source [KMMT] and only read: (W1) to (W4), and in Lemma 4.2 the analyticity in (lambda, I).
- *(4.19).* The block j has at most `129 (j+1)^{1/2}` modes, each `<= 258 (j+1)^{3/2}`; `I_n <= 15 kappa rho_j`; the sums are finite by (N2).
- *(4.20).* `|v|_2^2 = 2 sum (2 pi n)^5 I_n <= C kappa`; Psi^{-1} is analytic from h^2 to H^2 and 0 at 0, so `||u||_2 <= C kappa^{1/2}`. For s in g\_n, n >= 1: `s^2 - (pi n)^2 = (lambda - (pi n)^2) - lambda_0`, modulus `<= 2 sup|u| = eta`; division by `s + pi n >= pi n`.
- *Lemma 4.4.* At `c_n + iy` the root q is `i (y^2 + delta_n^2)^{1/2}`, so `q = +i varrho_n` on the upper side and `f/q = h/varrho_n -+ i phi/varrho_n`. The circuit integral of `f/q = O(z^{-2})` vanishes: `<phi>_n = 0`. Cauchy for f/q and 1/q, subtraction, dominated convergence with `|phi(s) - phi(t)| <= max|phi'| |s - z|`: (4.11).
- *(4.12), (4.13).* The part of w that belongs to g\_n has `phi = pi n - t - W_(n)(t)`, `h = v`. `<phi>_n = 0` is (4.12). `(W_(n)(s) - W_(n)(t))/(s - t) = (1/pi) sum_{k != n} int v(sig)/((sig - s)(sig - t))`, positive because sig is outside of g\_n: (4.13).
- *(4.14), (4.15), (4.16).* For G: `phi = r_n + 3 pi n v^2 - G_(n)`, `h = Gamma`. (4.16): `-3 pi n <v^2>_n = -3n int v chi_n` and `(3/4) I_n = (3/pi) int v s`.
- *(4.22).* `|sig - s|, |sig - t| >= 2|k-n|` and `int_{g_k} v <= I_k/(3|k|)`: `chi_n - 1 <= C sum I_k/(|k|(k-n)^2)`, `|chi_n'| <= C sum I_k/(|k||k-n|^3)`. With `|n| <= |k| + |k-n|` and `|k|, |k-n| >= 1`: `|n|(chi_n - 1) <= 2C sum I_k <= C kappa`.
- *(4.23), (4.24).* `|d/dt (varrho_n^2 chi_n^2)| <= 2 delta_n chi_n^2 + 2 delta_n^2 chi_n |chi_n'| <= 3 delta_n` for small kappa; `gamma_n <= 9 pi |n| delta_n + g_*`; `int varrho_n = (pi/2) delta_n^2`; with (4.21) `|n| delta_n^3 <= C I_n^{3/2} |n|^{-1/2}`. `g_* <= (1/(4 pi)) sup_n sum (k-n)^{-2} int_{g_k}|Gamma| <= C kappa^{3/2} + C kappa g_*`; g\_\* is finite because E is finite; so `g_* <= C kappa^{3/2}`.
- *(4.25).* `|s - pi n chi_n| <= eta/n + pi n (chi_n - 1) <= C kappa^{1/2}`; times `(3/pi) int v <= C I_n/n`.
- *(4.9).* On the sides of g\_k: `Re w^3 = (pi k)^3 - 3 pi k v^2`, so (4.8). `2 z G w' = O(z^{-3})` (w' = derivative in I\_n), so the sum of the circuit integrals is 0. One circuit gives `-2i int (r_k + 3 pi k v^2) v' d lambda`; the terms with Gamma cancel. (W3): `int v' d lambda = (pi/2) delta_{kn}`. So `r_n = -6 sum k int v^2 v' d lambda`, and by (W4) `8 r_n = d/dI_n (V_3 - 3 sum I_k^2)`, i.e. (4.9).

**c1. (4.20), (4.21).** For `k != n`: `|s-t| >= pi|k-n| - 0.2 >= 2|k-n|`. On `g_n`, n >= 1: `s >= pi n - 0.1/n >= 3n`. By (W3) `I_n >= (4/pi) 3n int v`, so `int v <= pi I_n/(12 n) <= I_n/(3n)`; with `v >= varrho_n` and `int varrho_n = (pi/2) delta_n^2`: `I_n >= 6 n delta_n^2`.

**c2. (N1), (N3).** `r_j + 1 > lam/2` gives `beta_j >= (j+1)^{1/2}`; `r_j + 1 <= max(6, lam/2 + 1)` gives `beta_j <= 64 (j+1)^{1/2}`; `L_i >= 129` gives `s_j >= 129 j`; `L_i` does not decrease, so `s_i/i` does not decrease. (N3), case j' \< j: `(j'+1)/j >= s_{j'+1}/s_j > 1 - th`. `log2(1+1/j) <= 1.45/j`; `-log2(1-th)` is convex and is 0.4151 at th = 1/4, so it is `<= 1.67 th`. Hence `lam_j - lam_{j'} <= 2/j + 2 th` and `lam_j^2 - lam_{j'}^2 <= 4 lam_j/j + 4 th lam_j <= 4 + 1`, since `log2(j+1) <= j`. Ratio `<= 2^{5/8} < 2`.

**c3. (4.26).** `n_0 = 2 s_j + 1` for D\_j and `2(s_j + beta_j) + 1` for Y\_j, so `n_0 > 258 j` and `th n_0 > 64.5 j/lam`. `2 beta_j <= 128 (j+1)^{1/2} <= 25.6 j/lam` for large j. Both conditions depend on j only.

**c4. Distance and bounds.** `|k| < (1-th) n_0` gives `|s| <= pi (1-th) n_0 + 0.1` on `g_k`. The real part of a point of the disc is `>= pi n_0 (1 - 0.8 th)`. Distance `>= 0.2 pi th n_0 - 0.1 >= th n_0/2` as soon as `th n_0 >= 0.8`. This holds for negative k, too. With (4.21), (4.19): `|q|, |q'|, |q''| <= C sum I_k/|k| <= C kappa`; with (4.24): `|G_<|, |G_<'|, |G_<''| <= C kappa^{3/2}`. The bound for kappa which gives `|q| <= 1/20`, `|q'| <= 1/2` does not depend on j, m, S.

**c5. The other modes.** Block j' of |k|: `2 s_{j'} + 1 <= |k| <= 2 s_{j'+1} - 1`. So `s_{j'+1} > (1-th) s_j` and (N3) gives `I_k <= 15 kappa rho_{j'} <= 30 kappa rho_j`. This includes `k = +-b_m` (its bound in (4.17) has j(b\_m) = m). First sum: `C kappa rho_j sum 1/(|k||k-n|)`, and `1/(|k||k-n|) <= k^{-2} + (k-n)^{-2}`. Second sum: `int|Gamma| <= C((kappa rho_j)^{3/2} |k|^{-1/2} + kappa^{5/2} rho_j |k|^{-1})`; with a = |k|^{-1/2}, b = 1/|k-n|, Young gives `ab <= a^3/3 + 2 b^{3/2}/3`, both summable. Both sums are bounded uniformly in n. Since rho\_j, kappa \<= 1, the result is `C kappa^{3/2} rho_j`.

**c6. One mode.** `g_n` lies within `2 pi (beta_j - 1) + 0.1 <= 0.4 pi th n_0 + 0.1` of `pi n_0`, hence in the disc. `<s - c_n>_n = 0`, so `<q>_n - q(c_n) = O(kappa delta_n^2)` and `<G_<>_n - G_<(c_n) = O(kappa^{3/2} delta_n^2)`, `delta_n^2 <= I_n/(6n) <= C kappa rho_j` (n is in the block j). With c5 and (4.12): (4.27).

**c7. (4.28) and the residue.** `|w_<(z) - x| >= |z - x| - |q| >= 0.295 pi th n_0 - 1/20`, and this is `>= 0.29 pi th n_0` iff `th n_0 >= 3.19`. Rouche with `|q| <= 1/20 < |z - x|` on the circle: exactly one zero, simple. The residue of `G_< w_<'/(w_< - x)` there is the value of `G_<`. For `c = c_n`: `|c_n - pi n_0| <= 0.4 pi th n_0 + 0.1`, `|x_n - pi n_0| <= 0.4 pi th n_0 + 0.15 <= 0.405 pi th n_0` iff `th n_0 >= 9.55`; (4.26) gives 10. So `G(x_n) = G_<(c_n)`.

**c8. From x\_n to pi n.** `1/(w - x_n) - 1/(w - pi n) = (x_n - pi n)/((w - x_n)(w - pi n))`. The integral over the circle gives the factor `0.7 pi th n_0`; so the difference is `<= C kappa rho_j * kappa^{3/2}/(th n_0) <= C kappa^{5/2} rho_j`. With (4.25), (4.9), `S_n = 2 tau_a`, and since the support of S lies in E (D\_j for j \<= m, Y\_j for j \<= m+1): (4.29).

**c9. Lemma 3.2(b) again.** `prod_{i<=r} (1 - T_{2^i h}) = sum_{a<B} tau_a T_{ah}` by the binary expansion; every factor is an integral of a derivative over a length `2^i h`; the volume is `2^{r(r+1)/2} h^{r+1}`; Cauchy gives `(r+1)! M_g varrho^{-r-1}`. (Test t7: for `g = x^{r+1}` the sum has exactly the modulus `2^{r(r+1)/2} (r+1)!`.)

**c10. The kernel.** For x in the interval of the points `|w - x| >= 0.29 pi th n_0 = 2 varrho`, so `|w - x'| >= varrho` for `|x' - x| <= varrho`. (The text says only "by (4.28)"; the triangle inequality is needed, because (4.28) itself does not cover the points x' up to distance 0.545 pi th n\_0.) `B = 2^{r_j+1} = beta_j`, h = 2 pi, M\_g = 1/varrho. `2 pi/varrho = 13.8/(th n_0)`. Length `2 pi * 0.7 pi th n_0`; the factor `th n_0/varrho` is a constant. Result `C kappa^{3/2} Xi_j`.

**c11. Xi\_j.** For j >= 4095: `R = floor(lam/2) + 1`, `lam/2 <= R <= lam/2 + 1 <= lam`. `14/(th n_0) <= 56 lam/(258 j) <= lam/(j+1)`. `log2 Xi_j <= R^2/2 + R log2 R + R log2 lam - R lam`, `R^2/2 <= R (lam/4 + 1/2)`, so it is `<= -R (3 lam/4 - 1/2 - 2 log2 lam) <= -R lam/2 <= -lam^2/4` if `lam/4 >= 1/2 + 2 log2 lam`. This holds from lam = 46.3 on (the difference increases for lam > 11.6). So j\_1 is about 2^{46.3}, an absolute constant. `2^{-lam^2/4} <= rho_j`.

**Dependence of constants.** j\_1 is fixed by c3, c11 and `j_1 >= 4095`; it depends on nothing. The constant of Step 5 contains `1/rho_{j_1}` and is absolute. The smallness of kappa in c4 is absolute and does not depend on j\_1. No constant is used before it is chosen.

**Second derivation (no contour integral).** Let `D` be the disc of radius `0.8 pi th n_0`. `|q'| <= 1/2` on the convex set D, so `|w_<(z_1) - w_<(z_2)| >= |z_1 - z_2|/2` and w\_\< is injective. By Rouche its image contains the disc of radius `0.8 pi th n_0 - 1/20 >= 0.79 pi th n_0` around `pi n_0`. So `F = G_< o w_<^{-1}` is analytic there and `|F| <= C kappa^{3/2}`. `F(x_n) = G_<(c_n)`; `|F'| <= C kappa^{3/2}/(th n_0)` near the interval, so `F(x_n) - F(pi n) = O(kappa^{5/2} rho_j)`. Lemma 3.2(b) applied to F itself with radius `0.39 pi th n_0`: `|sum tau_a F(pi n_0 + 2 pi a)| <= 2^{r(r+1)/2} (r+1)! (5.2/(th n_0))^{r+1} C kappa^{3/2} <= C kappa^{3/2} Xi_j`. This proves the same statement.

**A shorter last step (optional).** The auditor's text does not use discs in x. By the integral formula in the proof of Lemma 3.2 and `|d^{r+1}/dx^{r+1} (w-x)^{-1}| = (r+1)! |w-x|^{-r-2}`, (4.28) alone gives `|k(w)| <= 2^{r(r+1)/2} (r+1)! (2 pi)^{r+1} (0.29 pi th n_0)^{-r-2}`. Then 6.9 stands in the place of 14 and no triangle inequality is needed. The text of the paper is right as it is.

**Tests.** t6: (N1), (N3), (4.26), Xi\_j on grids. t7 (50 digits, point masses in the place of the gaps, not a KdV solution): `G(w_<(c)) = G_<(c)` and `G = F` up to 1e-52; the sums are below both bounds.

t10 (second pass, 40 digits): a true periodic finite gap curve with 7 open gaps, n = 1, 3 (actions 0.02, 0.0125), 17 and 31, 33, 35, 37 (actions 2e-6 to 5e-6). The band edges are computed from `w = pi n` on the gaps and the prescribed actions, without a formula of Sections 4.6 and 4.7. Results: (4.9), with V\_3 from (W3), (W4) differentiated numerically, holds with relative error below 1e-13 for all seven modes; (4.12), (4.14) up to 1e-30; for S = 2(1\_31 - 1\_33 - 1\_35 + 1\_37), n\_0 = 31, theta = 0.8: residue identity up to 1e-46, `|x_n - pi n| <= 2.6e-9`, `S.dV_3 = -2.35780e-10` against `16 sum tau_a G = -2.35803e-10`, while the four derivatives themselves are about -1e-9 to -2e-9. The first run had a quadrature which was too coarse and gave wrong r\_n for n >= 17; the error decreases as predicted when the step is refined (`t10_convergence.txt`), so it was an error of my program.

**Result for (c): no error found**, also after the second pass with the inputs c0. One optional wording change (c10).

## (a) Lemma 2.2 (l.362-387)

Only two consequences of (A2) are used: `d_P^2 H >= 0.99`, and `H(0,X) <= 0.01`. So `D_X` is compact and strictly convex, 0 is an interior point, and `d_P H != 0` on its boundary `{H = 1/2}`.

**a1. (2.9).** On the boundary `|P|^2` is in [0.98, 1.02], and `{|P|^2 <= 0.98}` is contained in `D_X`. So `0.98^{1/2}|v| <= L <= 1.02^{1/2}|v|`.

**a2. Regularity.** Lagrange: at a maximum point p for v != 0, `d_P H(p,X) = lambda v`, `H = 1/2`, lambda > 0. Conversely, for P in D\_X, `0 >= H(P) - H(p) >= lambda v.(P-p)`, so these equations characterize p. Linearized system: `H_PP delta = mu v`, `lambda v.delta = 0`; so `delta.H_PP delta = 0`, delta = 0, mu = 0. It is square, hence invertible; p and lambda are smooth for v != 0. From `H(p(X,v),X) = 1/2`: `v.d_v p = 0`, `lambda v.d_X p = -d_X H`. So `d_v L = p`, `d_X L = -lambda^{-1} d_X H(p,X)`.

**a3. (i).** `|gamma_k| <= L(gamma_k)/0.98` is bounded, so the curves are equi-Lipschitz with a fixed starting point; Arzela-Ascoli, and the weak-\* limit of the derivatives is the derivative of the limit. `Q = p(gamma, gamma')` (0 where gamma' = 0) is measurable, bounded, and in `D_gamma`; so `L(gamma, u) >= Q.u` for every u. `omega_k` is the maximum over t and |v| = 1 of `|L(gamma_k,v) - L(gamma,v)|`, which tends to 0 by uniform continuity on compact sets; homogeneity gives the factor `|gamma_k'|`. Weak-\* convergence against Q in L^1: `lim L(gamma_k) >= int Q.gamma' = L(gamma)`. Complete.

**a4. T = L^2/2 is C^1.** The text states this without a reason. p is homogeneous of degree 0 in v and lambda of degree -1. So `d_v T = L p = O(|v|)` and `d_X T = L d_X L = O(|v|^2)`, locally uniformly in X, and both derivatives vanish at v = 0. Correct.

**a5. (ii), variation.** Let the arc be minimal, of positive length, with `L(gamma, gamma') = 1` on [0,T]; then T = d(X,X'). For a competitor on [0,T]: `int L^2/2 >= (int L)^2/(2T) >= T/2`, with equality for gamma. Since T is C^1, the first variation in Lipschitz directions exists and vanishes. du Bois-Reymond: `d_v T(gamma,gamma') - int d_X T = const` almost everywhere. So Q = d\_v T = L p = p has a Lipschitz representative and `Q' = d_X T`.

**a6. Inversion.** Q = d\_v T(X,v), Q != 0, forces v != 0 and `Q = L(X,v) p(X,v)`; so `tau = L(X,v)`, `q = p(X,v)`, `v = lambda^{-1} d_P H(q,X)`, and `q.v = tau` gives `lambda^{-1} = tau/(q.d_P H(q,X))`. Conversely this v satisfies the characterization of a2 with q, so `d_v T(X,v) = Q`. Convexity: `q.d_P H(q) >= H(q) - H(0) >= 0.49`. `d_tau H(Q/tau, X) = -tau^{-1} q.d_P H != 0`, so tau is smooth. `|Q|^2 >= 0.98` on the arc, so Q != 0.

**a7. The equation.** The right sides are continuous in t, so (gamma, Q) is C^1 on the closed interval, then smooth. With tau = 1: `gamma' = kap d_P H(Q,gamma)`, `Q' = d_X L = -lambda^{-1} d_X H = -kap d_X H`, `kap = 1/(Q.d_P H)`, `0 < kap <= 1/0.49`. `d sigma = kap dt` gives (2.6). P = p(X,X') because p depends on the direction only.

**a8. Gluing.** On the overlap of two minimal arcs the parameters differ by a shift and Q = p(gamma, gamma') is the same function. In Prop. 2.1 the first and the last piece are minimal up to their end points, so a7 covers the closed interval.

**a9. A degenerate case in which the statement (ii) is literally false.** "Curve" means Lipschitz curve, and pauses are allowed. Go along a minimal arc from A to B, stay at B for a time interval, go along a minimal arc from B to C in another direction. Every interior parameter has a neighbouring arc which is minimal between its end points: near both ends of the pause the arc consists of a minimal arc and a constant piece, inside the pause it is constant. But the curve has a corner at B and is not the X-component of a solution of (2.6). A constant curve is another example. The proof excludes both when it says "parametrize a minimal arc by L = 1" and lets the arcs "fit together". Where the lemma is used there is no pause: in Step 2 of the chain (l.565-571) the arcs are taken between points X\_-, X\_+ different from X\_i. Repair, complete: in (ii) write "If a curve of positive length, parametrized by the arc length, is locally minimizing ...".

**Second derivation of the last step.** Let tau(Q,X) be the gauge of D\_X. `T*(Q,X) = tau^2/2` is the Legendre transform of T in v, so the extremals solve Hamilton's equations for `tau^2/2`, which on {tau = 1} are those of tau. {tau = 1} = {H = 1/2}. Differentiate `H(Q/tau,X) = 1/2` at tau = 1: `d_Q tau = d_P H/(Q.d_P H)`, `d_X tau = d_X H/(Q.d_P H)`. So the two Hamiltonian vector fields differ on this surface by the factor kap. Same result as a7.

**Constants.** None except those of (A2). **Test** t8 (2+2 dimensions, perturbation ten times larger than (A2) allows): derivatives, inversion and P = p(X,X') hold up to rounding; the odd part of the variation of L is purely cubic (factor 100 for a step ten times smaller); the second variation is positive.

**Result for (a): the proof is correct; the statement (ii) needs the small addition of a9.**

## (b) Lemma 2.4(b) (l.461 and 471-496)

**b1. Norms, lattice.** `|sum s_k X_k| <= (sum c_k s_k^2)^{1/2} |X|` by Cauchy-Schwarz; for A\_j, B\_j at most `(2cc)^{1/2}`, `(3cc)^{1/2}`. `g_i, g_{i+1}` are in 2 pi Z^{2m+3} and the forms have integer coefficients, so g drops out modulo 2 pi. The direction is v\_i in both cases.

**b2. Reduction to eta \<= 1.** r \<= 1/10 and K\_c >= 1, so the claimed bound of eta is \< 1; for eta > 1 there is nothing to prove. (The text does not give this reason.)

**b3. Distance from the line.** `iota gamma'` and `n_i` are unit vectors: `|iota gamma' - n_i|^2 = 2(1 - cos phi)`. Cauchy-Schwarz: the distance is `<= (L_1 * 2 I)^{1/2} = (2 eta)^{1/2}`, as eta = L\_1 I. Applying a form: `delta = (3cc)^{1/2} (2 eta)^{1/2} = (6 cc eta)^{1/2}`. The form s vanishes on n\_i, the form s' grows linearly with the slope b'. Nothing is assumed about the size of delta or b'.

**b4. |a|, |b| \<= 1/4.** z = 0 and (2.14) give `|d_j| <= |e|_inf (1 - 2^{-j}) <= r_e`; `|y_{m+1}| = |e_m| <= r_e`; the worst cases are `2/10 + r_e` (j \< m) and `1/10 + 2 r_e` (j = m). `r_e <= 1/(20 K_c) <= 1/60`.

**b5. First fact.** `(al - al')^2 - al^2/2 + al'^2 = (al - 2 al')^2/2 >= 0`. With al = sin(t/2), `|al'| <= delta/2`: `1 - cos(t+t') = 2(al - al')^2 >= al^2 - 2 al'^2 >= (1 - cos t)/2 - delta^2/2`.

**b6. Second fact, (2.16).** x = |b'| L\_1/2. If x \<= |b|/4: `|s b'| <= |b|/2`, the argument has modulus between |b|/2 and 3/8, and `0.4 b^2/4 = 0.1 b^2`. If x > |b|/4: the mean value of the cosine is `cos(b + b' L_1/2) sin x/x`. For x \<= 1: `1 - sin x/x >= x^2/6 - x^4/120 >= 0.158 x^2`; for 1 \<= x \<= pi: `>= 1 - sin 1 = 0.158`; for x >= pi: `>= 1 - 1/pi`. So `>= 0.15 min(1,x^2) >= 0.15 b^2/16 = 0.0093 b^2`.

**b7. (2.15).** `10 delta^2 = 60 cc eta`, `1000 delta^2 = 6000 cc eta`, `6000^{1/2} = 77.5`; eta \<= 1 allows `eta^{1/2} <= eta^{1/4}`. In the other case `1 - cos s >= 0.4 a^2/2 - delta^2/2 >= (0.2 - 0.05) a^2`, and the mean value of `1 - cos s'` is `>= 0.0045 b^2 - delta^2/2 >= 0.004 b^2`. All terms of (2.11) are nonnegative, so one j suffices: `sqrt(w) eta >= w L_1 * 0.0006 a^2 b^2 = 0.0006 sqrt(w) a^2 b^2`. `1/0.0006 = 1667`, `1700^{1/4} = 6.42`.

**b8. Descent.** From A\_j small: `|y_j| <= |y_{j+1}| + ...`; from B\_j small: `|y_j| <= |y_{j+1}| + |d_j| + ...`, `|d_j| <= |e|_inf`. m+1 steps from `|y_{m+1}| <= |e|_inf`: `r <= (m+2)|e|_inf + (m+1) 80 cc^{1/2} eta^{1/4} <= r/2 + 80 K_c eta^{1/4}`. This is the only place where `|y|_inf >= 2K|e|_inf` is used. So `eta >= (160 K_c)^{-4} r^4`, and `I = sqrt(w) eta`.

**Constants.** c\_1 = 160^{-4} is absolute; the dependence on cc and K is only through K\_c. Lambda, u and the length of the chain do not enter. (A4) is used only for `r_e <= 1/20`.

**Second derivation of (2.15) by sublevel sets.** Let `mu = min(|a|,|b|) > 0`. If `delta > mu/32`, then `mu < 32 (6 cc eta)^{1/2} <= 78.4 cc^{1/2} eta^{1/4}`. Let `delta <= mu/32`. For all s the distance of s(gamma(s)) from 2 pi Z is `>= 31 mu/32`, so `1 - cos s >= 0.375 mu^2`. Let S be the set of the s in [0,L\_1] at which `b + s b'` has a distance `< mu/2` from 2 pi Z. If b' = 0, S is empty. Otherwise its components have length `<= mu/|b'|`, and before each of them there is a gap in [0,L\_1] of length `>= mu/(2|b'|)`: before the first one because the distance at s = 0 is |b| >= mu, between two of them because `2 pi - mu >= mu/2`. So `|S| <= 2 L_1/3`. Outside of S the distance of s' from 2 pi Z is `>= 15 mu/32`, so `1 - cos s' >= 0.087 mu^2`. Hence `eta >= 0.375 * 0.087 * mu^4/3 >= 0.0108 mu^4` and `mu <= 3.2 eta^{1/4}`. In both cases (2.15) holds, with the same constant 80 and without mean values of cosines.

**Relation to the auditors' texts (written after the comparison).** The proof in the paper is not one of theirs, see finding 12. The derivation by sublevel sets just given is close to the first auditor's derivation by time averages (AUDIT-PART-6-A, Section 4.1), which I had seen before; it is not an independent idea.

**Tests.** t6: the elementary inequalities on grids. t9: local minimization of eta over curves and starting points for m = 1, 2, weights 1 and 100: the smallest value of `eta K_c^4/r^4` found is about 11, the lemma claims 1.5e-9. This is a local search for small m only.

**Result for (b): no error found.** One optional addition (b2).

### Lemma 2.4(a) and (c) (l.459, 463, 469, 497), in the same range of lines

**(a).** `e_* = |e|_inf <= r_e <= 1/60`. e\_j vanishes on v\_i, so only the part of the unit tangent orthogonal to v\_i counts, which has the norm sin phi: `|d/ds e_j(gamma)| <= (5cc)^{1/2} sin phi`. If e\_j changes by at most e\_\*/2 on [0,L\_e] (L\_e \<= L\_1), its modulus modulo 2 pi stays in [e\_\*/2, 3e\_\*/2], and `I >= L_e u * 0.4 e_*^2/4 = sqrt(u) e_*^2/10`. Otherwise `e_*^2/4 <= 5 cc L_e int sin^2 phi`, so `int sin^2 phi >= sqrt(u) e_*^2/(20 cc)`, and `sin^2 phi <= 2(1 - cos phi)` gives `I >= sqrt(u) e_*^2/(40 cc)`. This is the smaller bound, since cc >= 1.

**(c).** `sqrt(u) r_e^2 = sqrt(w)`. If `|e|_inf = r_e`: `I >= sqrt(w)/(40 cc) >= c_2 K_c^{-4} sqrt(w)`, because `K_c^{-4} <= cc^{-2} <= cc^{-1}`. If `|y|_inf = 1/10`: `2K|e|_inf <= 2K r_e <= 1/10` by (A4), (b) applies, and `10^{-4} c_1 = c_2`. Outside of G': if `|e|_inf > r_1 r_e`, (a) gives `r_1^2 sqrt(w)/(40 cc) >= c_1 K_c^{-4} r_1^4 sqrt(w)`, as r\_1 \<= 1. Otherwise `|y|_inf > r_1 >= 2K r_1 r_e >= 2K|e|_inf` and (b) applies.

No error found.
