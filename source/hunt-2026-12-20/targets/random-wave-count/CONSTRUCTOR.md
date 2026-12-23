# P318 (related: P307): the number of nodal domains of random waves, upper bounds below 1/(sqrt2 pi)

**Status.** Written by an AI worker, 22 December 2026; not refereed. This is version 1.1: version 1 (kept as audit/CONSTRUCTOR.audited.md) was audited by an AI
auditor (AUDIT.md: VALID WITH MINOR FIXES), and the fixes F1 to F6 of the audit are entered here; Section 14 lists them. The number 0.1924 and the inequality with an exact
term are not new (L. Eriksson, 15 December 2026, see Section 1). The sheet P318 stays open.

**Results in one paragraph.** Let c_LS be the density of the closed components (loops) of a level line of a stationary Gaussian field in the
plane. (1) 2 pi c_LS is the infimum over all "exact terms" phi' of the mean of |k + phi'| over the level line (k = curvature); the infimum is
reached in the limit by explicit local functions phi_T, so c_LS is the long-time rate of turning of the tangent of the level line, while the
known bound of Swerling and Berry (phi = 0) is its short-time rate. (2) For every C^2 field with nondegenerate Hessian and every level the bound
with phi = 0 is not sharp. (3) For the random plane wave one explicit phi gives, with a certificate in ball arithmetic,

    lim N/n = 4 pi c_LS <= 0.1924          (refereed literature: 1/(sqrt2 pi) = 0.2251; L. Eriksson, unrefereed, 15 December 2026: 0.18856; simulations: 0.0589).

Contents: 1 the question; 2 the results; 3 preliminaries on level lines; 4 proof of Theorem 1; 5 proof of Theorem 2; 6 the random plane wave:
reduction to a two-dimensional integral; 7 the certificate; 8 consequences for spherical harmonics and toral eigenfunctions; 9 Faber-Krahn gives
nothing more here; 10 remarks; 11 literature and what was opened; 12 reasons to doubt; 13 what this does and does not settle; 14 corrections after the audit.

---

## 1. The question

J. Bourgain, "On Pleijel's nodal domain theorem", arXiv:1308.4422, introduction. After the improvement of Pleijel's constant and after quoting the
prediction 0.0624... of Bogomolny and Schmit for lim N/n in the random wave model, he writes: "From a rigorous point of view, it is not
unreasonable to expect further improvements related to the application of the Faber-Krahn inequality for random models".

N is the number of nodal domains, n the number of the eigenvalue. For the random plane wave with wave number 1 (covariance J_0(|x-y|), so
Delta f = -f) Weyl's law gives n = area/(4 pi), so the random model says lim N/n = 4 pi c_LS, where c_LS is the number of nodal loops per unit area.
The best refereed upper bound that we found is 4 pi c_LS <= 1/(sqrt2 pi) = 0.2251: Swerling 1962; Beliaev, McAuley, Muirhead (BMM), arXiv:1807.10209,
Proposition 1.15. A better bound, 4 pi c_LS < 0.18856, together with the lower bound 0.02628, is in L. Eriksson, "Two-sided bounds for the random plane wave nodal
count and a sharp circle criterion", AIRR.SCIENCE, ARR-2026-5EYKERMBNP98WVZJ, v1, 15 December 2026 (working paper, AI-assisted, not refereed), Theorem 1. Its
Section 4 uses the same idea as Theorem 1(a) below: an exact derivative along the nodal line is added to the curvature before absolute values are taken. The number
in Theorem 3 below is weaker. See NOTE.md for the search.

## 2. The results

**Setting.** f is a real, centred, stationary Gaussian field on R^2, with

- (A1) f is of class C^2 almost surely;
- (A2) the vector grad f(0) is nondegenerate.

rho is the spectral measure, E f(0)f(x) = int e^{i<x,xi>} d rho(xi); rho is a finite measure, symmetric under xi -> -xi. (A1) implies
int |xi|^4 d rho < infinity. For l in R let Z = Z_l = {f = l}. Almost surely grad f is not 0 on Z (Lemma 1), so Z is a C^2 curve; its components are
closed curves ("loops") and lines that go to infinity at both ends.

*Orientation.* At x in Z let nu = grad f/|grad f| and let tau be the unit tangent such that (tau, nu) is positively oriented. So Z is run through
with {f > l} on the left side. s is arc length and k the signed curvature, tau' = k nu. Differentiating f(gamma(s)) = l twice,

    k = - D^2 f(tau,tau)/|grad f| .                                                                                    (2.1)

S_t x is the point that is reached from x in Z after arc length t (t < 0: backwards).

*Averages.* For a nonnegative measurable function F of the field seen from a point of Z, F(x) = F(f(x + .)), put

    <F> = E int_{Z cap [0,1]^2} F(x) ds(x) .                                                                             (2.2)

By stationarity E int_{Z cap B} F ds = |B| <F> for every Borel set B. For signed F the same with <|F|> < infinity.

*Density of loops.* Let L(x) in (0,infinity] be the length of the component of Z through x, and c_LS(l) = <1/L>. Let N_R be the number of loops of Z
that are contained in Q_R = [0,R]^2. Lemma 3 below: |E N_R - c_LS(l) R^2| <= C R, and N_R/R^2 -> c_LS(l) almost surely and in L^1 if f is ergodic. So
c_LS(l) is the constant c_LS(rho,l) of BMM, Theorem 1.2, and for l = 0 the constant nu of Nazarov and Sodin, arXiv:1507.02017, Theorem 1.

*Admissible functions.* A real function phi on Z, phi(x) = Phi(f(x + .)) with Phi measurable, is called admissible if almost surely s -> phi(S_s x) is
locally absolutely continuous for every x in Z. Then phi'(x) = d/ds phi(S_s x) at s = 0 exists for almost every point of Z (with respect to length).
Examples: smooth functions of the jet of f at x in the frame (tau,nu), for fields that are smooth enough.

**Theorem 1.** Assume (A1), (A2), and let l in R.

(a) For every admissible phi:   2 pi c_LS(l) <= < |k + phi'| > .

(b) For T > 0 put phi_T(x) = (1/T) int_0^T theta_u(x) du, where theta_u(x) = int_0^u k(S_v x) dv is the angle by which the tangent turns between x
and S_u x. Then phi_T is admissible, it depends only on f in the disc of radius T about x, and k + phi_T' = theta_T/T. Hence

    2 pi c_LS(l) <= K(T),        K(T) = < |theta_T| > / T .

(c) K(T) <= <|k|> for every T, K(T) -> <|k|> for T -> 0, and K(T) -> 2 pi c_LS(l) for T -> infinity. In particular

    2 pi c_LS(l) = inf_phi < |k + phi'| > = inf_{T>0} K(T) = lim_{T->infinity} < |theta_T| > / T .

**Theorem 2.** Assume (A1) and that the vector (f_11, f_12, f_22)(0) of the second derivatives is nondegenerate (equivalently: supp rho is not
contained in the union of two lines through 0). Then for every level l

    c_LS(l) < (1/2pi) <|k|> .

For isotropic f the right side is Swerling's bound (half the mean number of points of Z per unit area with a given direction of the tangent), so
Swerling's bound is never sharp. For fields that are not isotropic the bound by the points with tangent direction u is strict for every
direction u outside a set of at most five lines, and for every u if supp rho contains a circle about 0 or a nonempty open set (Section 5.4).

**Theorem 3.** Let f be the random plane wave, E f(x)f(y) = J_0(|x-y|), l = 0. Then

    c_LS < 0.01532,          4 pi c_LS < 0.1924 < 0.2251 = 1/(sqrt2 pi).

The function phi is

    phi = - (8/5) f_{tau tau tau} / sqrt( |grad f|^2 + 24 f_{tau tau}^2 + 16 f_{tau tau tau}^2 ) .                           (2.3)

**Corollary.** (i) Let f_n be the random spherical harmonic of degree n. The limit a of N(f_n)/n^2 (Nazarov-Sodin, arXiv:0706.2409, Theorem 1.1)
satisfies a <= 0.1924. (ii) For the toral eigenfunctions in Bourgain, arXiv:1303.2881, Proposition 1 and Theorems 2, 3, 4, and for every sequence of
eigenfunctions with lim N/n = 4 pi c_LS, one has lim N/n <= 0.1924.

---

## 3. Preliminaries on level lines

C denotes constants that depend on the law of f and on l only. p is the density of f(0). By stationarity f(0) and grad f(0) are uncorrelated, hence
independent; f(0) is not constant because grad f(0) is nondegenerate. So (f(0), grad f(0)) has a bounded density.

**Lemma 1.** Almost surely:
(i) grad f is not 0 at any point of Z;
(ii) for each fixed R > 0, Z contains no corner of Q_R and Z is transversal to the sides of Q_R at all common points.
Moreover (iii) E #(Z cap boundary Q_R) <= C R.

*Proof.* (i) Let K be a unit square, M > 0, and consider the event ||f||_{C^2(K)} <= M. Divide K into N^2 squares of side 1/N. If f(x) = l and
grad f(x) = 0 at some x in K, then at the centre y of the small square that contains x we have |f(y) - l| <= C M/N^2 and |grad f(y)| <= C M/N. Since
(f(y), grad f(y)) has a bounded density, the probability is at most N^2 C_M N^{-2} N^{-2} -> 0. Let M -> infinity and take countably many K.
(ii) The same argument on a side in direction e_1 with the pair (f, f_1) and N intervals: the probability is at most N C_M N^{-2} N^{-1} -> 0. A corner is
on Z with probability 0.
(iii) Let I be a side, say in direction e_1. For continuous h >= 0 with compact support int h(t) #{x in I: f(x) = t} dt = int_I h(f)|f_1| dx, hence
E #(Z_t cap I) = R p(t) E|f_1(0)| for almost every t. By (ii) all points of Z_l cap I are transversal zeros of f - l in the interior of I, so
#(Z_l cap I) <= liminf_{t -> l} #(Z_t cap I), and Fatou's lemma gives E #(Z_l cap I) <= R p(l) E|f_1(0)|. QED

So Z is a closed one-dimensional C^2 submanifold of the plane, and its noncompact components leave every compact set at both ends.

**Lemma 2 (upper half of the Kac-Rice formula).** Let f be of class C^m almost surely, let W >= 0 be a function of the m-jet that is continuous where
grad f is not 0, and let G(t) = E[ |grad f(0)| W(j^m f(0)) | f(0) = t ] be finite and continuous near t = l. Then E int_{Z_l cap (0,1)^2} W ds <= p(l) G(l).

*Proof.* By the coarea formula, for continuous h >= 0 with compact support,
int h(t) int_{Z_t cap (0,1)^2} W 1_{grad f != 0} ds dt = int_{(0,1)^2} h(f)|grad f| W dx. Taking expectations, E int_{Z_t cap (0,1)^2} W 1 ds = p(t) G(t) for almost
every t. Let t_j -> l be a sequence of such levels. Almost surely grad f is not 0 on Z_l, so by the implicit function theorem every compact piece of
Z_l cap (0,1)^2 is the C^1 limit of pieces of Z_{t_j}; since W >= 0 is continuous there, int_{Z_l cap (0,1)^2} W ds <= liminf_j int_{Z_{t_j} cap (0,1)^2} W 1 ds.
Fatou's lemma gives the claim. QED

(Equality holds in general; see Armentano, Azais, Leon, arXiv:2304.07424, Theorem 6.1. We need equality only for the comparison with the
literature, not in the proofs.)

With W = 1 and W = |k| = |D^2 f(tau,tau)|/|grad f| we get

    <1> <= p(l) E|grad f(0)| < infinity,      <|k|> <= p(l) E[ |D^2 f(0)(tau,tau)| | f(0) = l ] < infinity .                   (3.1)

(The conditional law of (grad f, D^2 f)(0) given f(0) = t is Gaussian with a mean that is affine in t and a covariance that does not depend on t, so G is
continuous by dominated convergence.) The set Z cap boundary[0,1]^2 is finite, so it does not matter whether the square is open or closed.

**Lemma 3.** |E N_R - c_LS(l) R^2| <= C R, where c_LS(l) = <1/L> < infinity. If f is ergodic, N_R/R^2 -> c_LS(l) almost surely and in L^1.

*Proof.* A loop gamma contributes length(gamma cap Q_R)/length(gamma) to int_{Z cap Q_R} ds/L. This is 1 if gamma is in Q_R, it is at most 1 if gamma meets
the boundary of Q_R, and it is 0 otherwise. Lines contribute 0. So

    N_R <= int_{Z cap Q_R} ds/L <= N_R + #(Z cap boundary Q_R) .

The expectation of the middle term is R^2 <1/L>. It is finite, because every loop in Q_R has int |k| ds >= 2 pi, so 2 pi E N_R <= R^2 <|k|>. With Lemma 1
(iii) this gives the first claim. If f is ergodic, the multiparameter ergodic theorem applied to B -> int_{Z cap B} ds/L gives convergence of the
middle term divided by R^2, almost surely and in L^1; the last term divided by R^2 tends to 0 in L^1, and almost surely along R = 1, 4, 9, ... because
sum_j E #(Z cap boundary Q_{j^2})/j^4 < infinity. As N_R is nondecreasing in R and (j+1)^2/j^2 -> 1, the convergence holds along all R. QED

**Lemma 4 (invariance).** <F(S_t .)> = <F> for every t and every measurable F >= 0.

*Proof.* Let F be bounded. x -> S_t x is a bijection of Z onto Z that preserves length and moves points by at most |t|. So the integrals of F(S_t x) and of
F(x) over Z cap Q_R differ by at most sup F times the length of Z in the |t|-neighbourhood of the boundary of Q_R. Take expectations: the difference
is at most C sup F (1+|t|)^2 R. Divide by R^2 and let R -> infinity. For unbounded F use monotone convergence. QED

So P^(A) = <1_A>/<1> is a probability measure on the set of functions g = f(x + .), g(0) = l (the Palm measure of the length measure of Z), and S_t is a
measurable flow that preserves P^. By (3.1), k is integrable with respect to P^.

**Lemma 5 (turning of an arc in a square).** Let gamma be a simple C^2 arc in the closed square Q, with its endpoints on the boundary of Q but not at
corners, transversal to the boundary of Q there, and otherwise in the interior of Q. Then |int_gamma k ds| < 2 pi.

*Proof.* Let gamma run from p to q and let sigma be the arc of the boundary of Q from q to p in the counterclockwise sense. Then gamma sigma is a Jordan curve
in Q. Its inner domain lies in Q, hence on the left of sigma, so gamma sigma is run through counterclockwise. By the theorem of turning tangents for piecewise C^2
Jordan curves, int_gamma k ds + (turning of sigma, corners included) + theta_p + theta_q = 2 pi, where theta_p, theta_q are the exterior angles at p and q.
At q the curve gamma arrives from the interior of Q and sigma continues along the boundary with Q on its left; at p it leaves the boundary into Q. So both exterior
angles are left turns, theta_p, theta_q in (0,pi). The turning of sigma is in [0, 2 pi]. Hence -2 pi < int_gamma k ds < 2 pi. QED

---

## 4. Proof of Theorem 1

**(a)** Let gamma be a loop in Q_R. By Hopf's theorem of turning tangents int_gamma k ds = +-2 pi. Since phi is absolutely continuous along the closed curve
gamma, int_gamma phi' ds = 0. So 2 pi = |int_gamma (k + phi') ds| <= int_gamma |k + phi'| ds. Summing over the loops in Q_R,

    2 pi N_R <= int_{Z cap Q_R} |k + phi'| ds .

Take expectations: 2 pi E N_R <= R^2 <|k+phi'|>. Divide by R^2 and use Lemma 3. QED

**(b)** k is continuous on Z by (2.1), so u -> theta_u(S_s x) = int_s^{s+u} k(S_v x) dv is C^1 in s, with derivative k(S_{s+u} x) - k(S_s x). Hence phi_T is
C^1 along Z and phi_T'(x) = (1/T) int_0^T ( k(S_u x) - k(x) ) du = theta_T(x)/T - k(x). On a loop phi_T is a function of the point, so nothing else has to be
checked there. |S_u x - x| <= u, so phi_T(x) depends on f in B(x,T) only. Now apply (a). QED

**(c)** |theta_T| <= int_0^T |k(S_u x)| du and Lemma 4 give K(T) <= <|k|>. For T -> 0, theta_T/T -> k pointwise, so liminf K(T) >= <|k|> by Fatou's lemma.

*T -> infinity.* By the ergodic theorem for the flow S_t on the probability space of P^ (Birkhoff-Khinchin, convergence in L^1),

    theta_T/T = (1/T) int_0^T k(S_u x) du  ->  k^ = E^[ k | I ]        in L^1(P^),

where I is the sigma-algebra of the S-invariant sets. So K(T) -> <|k^|>. On a loop of length L we have k^ = +-2 pi/L. We show that

    k^ = 0 almost everywhere on the unbounded components of Z.                                                              (4.1)

Then K(T) -> 2 pi <1/L> = 2 pi c_LS(l), and together with (a) all equalities of (c) follow.

*Proof of (4.1).* Let U be the set of the points x of Z that lie on an unbounded component and satisfy k^(x) > 0. U is invariant, so <k^ 1_U> = <k 1_U>. By
stationarity R^2 <k 1_U> = E int_{Z cap Q_R cap U} k ds. By Lemma 1 the set Z cap Q_R cap U is a finite union of disjoint arcs with both endpoints on the
boundary of Q_R, since an unbounded component leaves Q_R at both ends. There are at most (1/2) #(Z cap boundary Q_R) of them, and by Lemma 5 each has
|int k ds| < 2 pi. So R^2 <k^ 1_U> <= pi E #(Z cap boundary Q_R) <= C R. For R -> infinity we get <k^ 1_U> = 0, that is <1_U> = 0. The set where k^ < 0 is
treated in the same way. QED

**Remark 4.1.** K(jT) <= K(T) for j = 1, 2, ..., by the triangle inequality and Lemma 4. So K(T), K(2T), K(4T), ... is a nonincreasing sequence of upper
bounds that converges to 2 pi c_LS. In words: <|k|> is the short-time rate and 2 pi c_LS the long-time rate of the change of the tangent angle.

**Remark 4.2.** phi may also depend on an additional random field that is jointly stationary with f. The proof of (a) does not change.

**Remark 4.3.** Gaussianity is used only in Lemmas 1 and 2. Theorem 1 holds for every stationary random field with C^2 paths for which the conclusions of Lemma
1 and (3.1) hold.

---

## 5. Proof of Theorem 2

**5.1 Functions with an inflection point.** For a bounded complex function psi with bounded support on R^2 and psi(-xi) = conj psi(xi) let
h_psi(x) = int e^{i<x,xi>} psi(xi) d rho(xi). h_psi is real and real-analytic.

*Claim 1.* The second derivatives of f at 0 are degenerate if and only if supp rho is contained in the union of two lines through 0.
Indeed E (sum a_ij f_ij(0))^2 = int q(xi)^2 d rho with q(xi) = sum a_ij xi_i xi_j, and the zero set of a quadratic form q != 0 is contained in two lines
through 0 and, conversely, the union of two lines through 0 is the zero set of a product of two linear forms.

*Claim 2.* Under the assumption of Theorem 2 there are a positively oriented orthonormal basis (e, e*) and, for every l and every eta in R, a function
h = h_psi with

    h(0) = l,   h_e(0) = 0,   h_{e*}(0) = 1,   h_ee(0) = eta,   h_eee(0) = 1 .                                                (5.1)

This holds for all unit vectors e outside at most five lines.

*Proof.* Write xi_1 = <xi,e>, xi_2 = <xi,e*>. The five numbers in (5.1) are real linear functionals of psi. If they could not be prescribed arbitrarily,
there would be a relation, that is real numbers a_0, a_1, a_2, a_3, a_4, not all 0, with

    int ( a_0 + i a_1 xi_1 + i a_2 xi_2 - a_3 xi_1^2 - i a_4 xi_1^3 ) psi d rho = 0     for all psi as above.

The polynomial in the bracket takes conjugate values at xi and -xi, so it vanishes rho-almost everywhere and by continuity on supp rho. So on supp rho

    a_0 = a_3 xi_1^2     and     a_1 xi_1 + a_2 xi_2 = a_4 xi_1^3 .                                                          (5.2)

By assumption supp rho contains three vectors p_1, p_2, p_3, any two of which are linearly independent. If <p_1,e>^2 != <p_2,e>^2, which excludes only the two
lines of e orthogonal to p_1 - p_2 or p_1 + p_2, then the first equation in (5.2) gives a_3 = 0 and a_0 = 0. For the second equation write p_3 = alpha p_1 + beta p_2, alpha
beta != 0, and u = <p_1,e>, v = <p_2,e>. The left side is linear in xi, so a_4 ( (alpha u + beta v)^3 - alpha u^3 - beta v^3 ) = 0. The bracket is a cubic form in
(u,v), hence in e, and it is not 0 because the coefficient of u^2 v is 3 alpha^2 beta. It vanishes for at most three lines of e. For the other e we get
a_4 = 0, and then a_1 = a_2 = 0 since p_1, p_2 are independent. QED

**5.2 Such functions are in the support of f.** *Claim 3.* For every h = h_psi, compact K and eps > 0: P( ||f - h||_{C^2(K)} < eps ) > 0.

*Proof.* Let H be the closed span of the variables f(x) in L^2(P). The map f(x) -> e^{i<x,.>} extends to an isometry of H onto the real Hilbert space of all
psi in L^2(rho) with psi(-xi) = conj psi(xi). So h_psi(x) = E[X f(x)] for some X in H. Under the measure e^{X - E X^2/2} dP the field f has the law of
f + h_psi under P (compare the Laplace transforms of finite dimensional distributions). So the laws of f and f + h_psi are equivalent, and we may assume h = 0.
Let f', f'' be independent copies of f. C^2(K) is separable, so there is g with P(||f' - g||_{C^2(K)} < eps/2) > 0. Hence
P(||f' - f''||_{C^2(K)} < eps) > 0. As (f' - f'')/sqrt2 has the law of f, the claim follows. QED

**5.3 End of the proof.** Take h from Claim 2 with eta = 0. By (2.1) the level line {h = l} through 0 has tangent e at 0 and curvature k(0) = -h_ee(0)/h_{e*}(0) = 0 there.
Along the line (h_{tau tau})' = h_{tau tau tau} + 2 k h_{tau nu}, so k'(0) = -h_eee(0)/h_{e*}(0) = -1. So k changes its sign at 0. Fix T > 0. For small t_0 > 0 (t_0 < T/4) we have
k(S_{-t_0} 0) > 0 > k(S_{t_0} 0) for h. By the implicit function theorem there are eps > 0 and delta > 0 such that for every f in C^2 with
||f - h||_{C^2(B(0,2T+2))} < eps the set {f = l} contains in B(0,T+1) an arc of length at least delta of points x such that k takes values of both signs on the
arc {S_u x: 0 <= u <= T}. Let V be the set of points x of Z with this last property. By Claim 3 the mean length of V cap B(0,T+1) is positive, so
<1_V> > 0. On V we have |theta_T| < int_0^T |k(S_u x)| du since k is continuous. With Lemma 4 and (3.1)

    T K(T) = <|theta_T|>  <  < int_0^T |k(S_u x)| du >  =  T <|k|> ,

and 2 pi c_LS(l) <= K(T) < <|k|> by Theorem 1(b). QED

**5.4 Bounds by points with a given tangent.** Let u be a unit vector and let F(u) be the mean number per unit area of the points of Z with tau = u or tau = -u
(Swerling's flip points: f = l, derivative of f in direction u equal to 0). By the coarea formula for the map tau: Z -> S^1 the mean of F(u) over all directions u
is (1/pi)<|k|>. For isotropic f, F(u) does not depend on u, so F(u)/2 = <|k|>/(2 pi): the bound (a) with phi = 0 is Swerling's bound c_LS <= F(u)/2.

*Strictness for a fixed u in the general case.* Let e = u be a direction for which Claim 2 holds. (This is the case for all u outside at most five lines. If
supp rho contains a circle about 0, or a nonempty open set, then 1, xi_1^2 are linearly independent on supp rho and so are xi_1, xi_2, xi_1^3, so by (5.2) Claim 2
holds for every u.) If F(u) = infinity there is nothing to prove, so let F(u) < infinity. By Lemma 8 almost surely k != 0 at all points of Z with tau = +-u; so these
points are isolated, and a loop contains only finitely many of them. The tangent of a loop has degree +-1, so sum sgn k(x) = +-1, where the sum is over the points of the loop with
tau = u. Call (y,y') a pair if y, y' are consecutive points with tau = u on a component of Z, y' after y, k(y) > 0 > k(y'), and the arc from y to y'
is at most 1. Two different pairs have no common point. If a loop contains m pairs, then removing them does not change the sum, so there are at least 1 + 2m
points with tau = u on it, and at least one point with tau = -u. On every component there are at least 2m such points. Counting in Q_R,
R^2 F(u) >= 2 E N_R + 2 E #(pairs in Q_R). So c_LS(l) <= F(u)/2 - (mean number of pairs per unit area). The last number is positive: take h from Claim 2 with
0 < |eta| small; near 0 the tangent angle of {h = l} is -eta s - s^2/2 + O(|s|^3 + |eta| s^2), so there are two points with tau = u at distance about 2|eta|, with
opposite signs of k and transversal passage through the direction u; since k'(0) = -1 + O(|eta|) < 0, the first of the two points has k > 0 and the second k < 0.
This is stable under small perturbations in C^2, and Claim 3 applies as in 5.3. QED

**Lemma 8** (from the audit)**.** Assume (A1), (A2) and let u be a unit vector. Almost surely k != 0 at every point of Z with tau = u or tau = -u.

*Proof.* Let u* be u turned by a right angle, v_0 = (l,0) and H = (f, f_u): R^2 -> R^2, a C^1 map. By (A2) and stationarity H(x) has a bounded density that does not
depend on x (Section 3). The points in question are the solutions of H(x) = v_0. At such a point f_{u*} != 0 by Lemma 1, det DH = f_u f_{uu*} - f_{u*} f_uu = -f_{u*} f_uu and
|k| = |f_uu|/|f_{u*}|. So k(x) = 0 would mean det DH(x) = 0. Suppose that this happens at some point x of a bounded open square K. Let w be a unit vector with DH(x) w = 0, and
let M be a bound for |DH| on K. Let B > 0. Since H(x + s w) = v_0 + o(|s|), for all small delta > 0 one has |H - v_0| <= delta on the rectangle with centre x, half side
B delta in direction w and half side delta/(2M) in the orthogonal direction. Its area is 2 B delta^2/M, and B is arbitrary. So delta^{-2} |{y in K : |H(y) - v_0| <= delta}| -> infinity
for delta -> 0. But the expectation of this quantity is bounded, because the density is bounded. By Fatou's lemma its lower limit is finite almost surely. So the event has
probability 0. Take countably many K. QED

---

## 6. The random plane wave: reduction to a two-dimensional integral

From now on E f(x)f(y) = J_0(|x-y|) and l = 0. rho is the uniform probability measure on the unit circle; f is real-analytic, Delta f = -f; the
assumptions of Theorems 1 and 2 hold; f is ergodic because rho has no atoms.

**6.1 The jet along the nodal line.** At a point of Z put g = |grad f| > 0 and

    a = f_{tau tau},  b = f_{tau nu},  c = f_{tau tau tau},  d = f_{tau tau nu},  e = f_{tau tau tau tau} .

Then k = -a/g, tau' = k nu, nu' = -k tau. For a covariant tensor D^j f evaluated on tau and nu the derivative along Z is D^{j+1} f with one more argument tau, plus the
terms from tau' and nu'. With f_tau = 0:

    g' = b,      a' = c + 2 k b,      c' = e + 3 k d .                                                                      (6.1)

In the ratios alpha = a/g, beta = b/g, gamma = c/g, delta = d/g, eps = e/g (so k = -alpha):

    alpha' = gamma - 3 alpha beta,          gamma' = eps - 3 alpha delta - beta gamma .                                             (6.2)

**6.2 The law of the jet.** Let xi = (cos t, sin t) with t uniform. For derivatives at one point, E d^I f d^J f = (-1)^{(|I|-|J|)/2} E xi^{I+J} if |I| - |J| is even, and
0 if it is odd. With E cos^2 = 1/2, E cos^4 = 3/8, E cos^6 = 5/16, E cos^8 = 35/128, E cos^2 sin^2 = 1/8, E cos^4 sin^2 = 1/16 one finds:
grad f(0) has the density pi^{-1} e^{-|v|^2}, independent of f(0) ~ N(0,1); and conditionally on f(0) = 0, f_1(0) = 0, f_2(0) = g the derivatives in the frame (e_1,e_2) satisfy

    a ~ N(0,1/8),   b ~ N(0,1/8),   c ~ N(0,1/32),   d = -g/4 + N(0,1/32),   e = -a + N(0,1/128),                              (6.3)

where a, b, c and the last two noises are independent. (For example Var(c) = 5/16 - (3/8)^2/(1/2) = 1/32; E[d|g] = -(1/8)/(1/2) g = -g/4;
Var(d) = 1/16 - (1/8)^2/(1/2) = 1/32; Cov(e,a | f) = -5/16 + 3/16 = -1/8 = -Var(a|f), Var(e|f) = 35/128 - 9/64 = 17/128, Var(e|f,a) = 1/128. Pairs of derivatives with
different parity of the number of indices 2, or of the order, are uncorrelated.)

By isotropy, the same holds for the frame (tau,nu) at a point where f = 0. So for a function W of the jet in the moving frame, Lemma 2 gives

    <W> <= p(0) E[ |grad f(0)| W | f(0) = 0 ] = Lambda E_P W,      Lambda = p(0) E|grad f(0)| = (2 pi)^{-1/2} pi^{1/2}/2 = 1/(2 sqrt2),           (6.4)

where under E_P the variable g has the density (4/sqrt(pi)) g^2 e^{-g^2} on (0,infinity) (this is the density 2 g e^{-g^2} of |grad f(0)| multiplied by g and normalised) and the
other variables have the conditional law (6.3). So with A = E_P|k + phi'|

    2 pi c_LS <= Lambda A,       4 pi c_LS <= 2 Lambda A = A/sqrt2 .                                                         (6.5)

For phi = 0: A = E|a| E_P(1/g) = (1/sqrt(4 pi)) (2/sqrt(pi)) = 1/pi, and (6.5) is Swerling's bound 1/(sqrt2 pi).

**6.3 Functions of alpha and gamma.** Put x = 2 alpha = 2a/g, y = 4 gamma = 4c/g and let phi = phi(x,y) be a C^1 function on R^2 with

    |grad phi(x,y)| <= C/(1+|x|+|y|) .                                                                                    (6.6)

By (6.2), phi' = 2 phi_x (gamma - 3 alpha beta) + 4 phi_y (eps - 3 alpha delta - beta gamma). Insert (6.3): d = -g/4 + d~, e = -a + e~. Then

    k + phi' = -alpha + 2 gamma phi_x - alpha phi_y  -  (b/g)(6 alpha phi_x + 4 gamma phi_y)  -  12 alpha phi_y d~/g  +  4 phi_y e~/g ,

because 4 phi_y (-alpha + 3 alpha/4) = -alpha phi_y. Given (g,a,c) this is a Gaussian variable with

    mean = -m/2,     m = x + x phi_y - y phi_x,
    variance = s^2/(4 g^2),    s^2 = (1/2) [ (3 x phi_x + y phi_y)^2 + (9 x^2 + 1) phi_y^2 ] .                                        (6.7)

(Variance times g^2: (3 x phi_x + y phi_y)^2/8 + 36 x^2 phi_y^2/32 + 16 phi_y^2/128.)

Now 2a and 4c are independent N(0,1/2) variables, so (g,x,y) has the density (4/pi^{3/2}) g^4 e^{-q g^2}, q = 1 + x^2 + y^2, on (0,infinity) x R^2, and

    A = (2/pi^{3/2}) int int_{R^2} dx dy int_0^infinity g^3 e^{-q g^2} E| m g + s Z | dg,        Z ~ N(0,1).

In the inner integral put g = r cos(w)/sqrt(2q), Z = r sin(w), w in (-pi/2, pi/2), r > 0. With int_0^infinity r^5 e^{-r^2/2} dr = 8 it becomes
8 (2q)^{-5/2} (2 pi)^{-1/2} J(m, s sqrt(2q)), where

    J(m,t) = int_{-pi/2}^{pi/2} cos^3(w) | m cos w + t sin w | dw .                                                          (6.8)

So A = (2/pi^2) int int q^{-5/2} J(m, s sqrt(2q)) dx dy. Finally substitute (x,y) = (X,Y)/G with G = sqrt(1 - X^2 - Y^2), X^2 + Y^2 < 1: then q = G^{-2}, dx dy = G^{-4} dX dY, and J is
homogeneous of degree 1. The result is

    A = (2/pi^2) int int_{X^2+Y^2<1} J(m^, t^) dX dY,      m^ = G m,    t^ = sqrt2 s = sqrt( (3x phi_x + y phi_y)^2 + (9x^2+1) phi_y^2 ) .            (6.9)

**Lemma 6.** J is even in m and in t, convex, homogeneous of degree 1, nondecreasing in |m| and in |t|, and

    4 J(m,t) = Psi(m,t) := t (2 t^2 + 3 m^2)/(t^2 + m^2) + 3 |m| arctan(|m|/t)       for t > 0 .                                       (6.10)

*Proof.* Everything except (6.10) is clear from (6.8) (evenness in t: w -> -w; an even convex function of one variable is nondecreasing on [0,infinity)). Let m, t > 0 and
chi = arctan(m/t). The integrand without modulus is negative exactly for w < -chi. So J = m int cos^4 - 2 m int_chi^{pi/2} cos^4 w dw + 2 t int_chi^{pi/2} cos^3 w sin w dw
= 2m int_0^chi cos^4 w dw + (t/2) cos^4 chi = 2m ( 3 chi/8 + sin(2 chi)/4 + sin(4 chi)/32 ) + (t/2) cos^4 chi. With cos chi = t/r, sin chi = m/r, r^2 = m^2 + t^2, one gets
4J = 3 m chi + t (2t^4 + 5 m^2 t^2 + 3 m^4)/r^4, and 2t^4 + 5m^2t^2 + 3m^4 = (2t^2 + 3m^2)(t^2 + m^2). QED

Check: phi = 0 gives m^ = X, t^ = 0, J = 3 pi|X|/8, int int |X| = 4/3, A = 1/pi.

**6.4 The function (2.3).** phi_1(x,y) = -(2/5) y D^{-1/2}, D = 1 + 6x^2 + y^2. In the jet this is -(8/5) c/sqrt(g^2 + 24 a^2 + 16 c^2), formula (2.3). It is a real-analytic function of the
jet where g > 0, hence real-analytic along Z; it satisfies (6.6). It is admissible, and W = |k + phi_1'| satisfies the assumptions of Lemma 2: by (6.6)
g W <= C ( g + |a| + |b| + |d| + |e| ), and the conditional law of the jet given f(0) = t depends continuously on t.

    phi_x = (12/5) x y D^{-3/2},      phi_y = -(2/5)(1 + 6x^2) D^{-3/2},
    m = x [ 1 - (2/5)(1 + 6x^2 + 6y^2) D^{-3/2} ],       3x phi_x + y phi_y = (2/5) y (12 x^2 - 1) D^{-3/2} .

In the coordinates X, Y, G one has D = P/G^2 with P = G^2 + 6X^2 + Y^2 = 1 + 5X^2 and G^2 + 6X^2 + 6Y^2 = 6 - 5G^2. So

    m^ = X [ 1 - (2/5) G (6 - 5 G^2) P^{-3/2} ],
    t^ = (2/5) P^{-3/2} sqrt( Y^2 (12 X^2 - G^2)^2 + (9 X^2 + G^2)(G^2 + 6 X^2)^2 ) .                                             (6.11)

|m^| and t^ are even in X and in Y. Hence

    A = (2/pi^2) int int_{X,Y >= 0, X^2+Y^2 <= 1} Psi(m^, t^) dX dY .                                                        (6.12)

---

## 7. The certificate

**Statement.** The integral (6.12) satisfies A <= 0.27203, hence 4 pi c_LS <= A/sqrt2 <= 0.19236 and c_LS <= 0.01531.

**Method.** Put Y = sqrt(1-X^2) v, (X,v) in [0,1]^2, dX dY = sqrt(1-X^2) dX dv. Divide [0,1]^2 into n x n equal cells. On every cell compute with ball arithmetic (the library Arb,
through python-flint 0.9.0) an upper bound of |m^|, of t^ and of sqrt(1-X^2). By Lemma 6, Psi of the upper bounds is an upper bound of Psi on the cell. Add the upper bounds, multiply
by the area n^{-2}. This is only an upper Riemann sum, no quadrature error has to be estimated.

**Script.** scripts/cert2d.py (about 30 lines). Correspondence: X2 = X^2, c2 = 1 - X^2, c = sqrt(1-X^2), Y2 = Y^2 = (1-X^2) v^2, G2 = G^2 = (1-X^2)(1-v^2), P32 = P^{3/2}, m = m^, t = t^ as in
(6.11), Psi as in (6.10) with arctan(m/t) = atan2(m,t). `cell(i)` is a ball that contains [i/n,(i+1)/n]; `root(x)` encloses the square roots of the nonnegative numbers in the ball x
(the exact quantities are nonnegative, the ball may contain negative numbers). `Psi(m,t)` first replaces the balls by their upper end points, then evaluates (6.10); this is allowed by Lemma 6.

**Output** (scripts/cert2d.out):

    n = 1600   A <= 0.2720202...   N/n <= 0.1923474...   c_LS <= 0.0153066
    n = 3200   A <= 0.2717165...   N/n <= 0.1921326...   c_LS <= 0.0152895
    test: kappa = 0 (that is phi = 0) with n = 800 gives A <= 0.31924; the exact value is 1/pi = 0.31831.

The bound in Theorem 3 needs n = 1600 only (24 seconds). A quadrature without rigour gives A = 0.27141, A/sqrt2 = 0.19192, and the infimum of A/sqrt2 over all phi(alpha,gamma) is
about 0.1915 (numerically), so (2.3) is nearly optimal among functions of (f_{tau tau}, f_{tau tau tau})/|grad f|.

**Independent numerical checks (not part of the proof).** scripts/check_formulas.py works with explicit sums of 60 or 300 plane waves: (A) k + phi_1' from (6.2) agrees with finite differences
along a traced nodal line up to 3e-7; (B) on traced loops int k ds and int (k+phi_1') ds are +-2 pi, while int |k| ds drops, for example, from 2.75 x 2 pi to 2.26 x 2 pi; (C) the mean of |k| over the
nodal line is 0.3191 (exact 0.3183) and the mean of |k+phi_1'| is 0.2718 (quadrature 0.2714).

---

## 8. Consequences

**8.1 Spherical harmonics.** Let f_n be the Gaussian spherical harmonic of degree n on S^2, normalised by E f_n^2 = 1; its covariance is P_n(cos Theta(x,y)). Nazarov and Sodin
(arXiv:0706.2409, Theorem 1.1) prove that N(f_n)/n^2 -> a, exponentially fast in probability. In 1507.02017 (Theorem 3, Sections 1.5.2 and 1.6.3) they obtain for parametric Gaussian
ensembles on a compact surface X that the number of components is (nu vol(X) + o(1)) L^2, for typical functions and in the mean, where nu is the constant of the translation invariant
limit; for spherical harmonics L = n and the limit is the random plane wave (the scaled kernels converge to J_0(|u-v|) with all derivatives, locally uniformly, and the limit measure
has no atoms, so the ensemble is "tame" in their sense). So a = 4 pi c_LS. The same identification follows from the scaled inequality in Section 5.2 of 0706.2409 for n -> infinity. The number of the eigenvalue n(n+1) is n^2 (1+o(1)), so a = lim N/n in the sense of Section 1.
Theorem 3 gives a <= 0.1924.

**8.2 Toral eigenfunctions.** Bourgain (arXiv:1303.2881, Proposition 1, Theorems 2, 3, 4) proves for sequences of eigenfunctions f_E = sum_{|xi|^2 = E} a_xi e(<x,xi>) of the flat torus R^2/Z^2 (for
example a_xi = 1, for almost all E of the form considered there) that the number of nodal domains follows the random wave model. In our normalisation: the eigenvalue is 4 pi^2 E, its number is
n = pi E (1+o(1)), the wave number is 2 pi sqrt(E), so N_E = c_LS 4 pi^2 E (1+o(1)) and N_E/n -> 4 pi c_LS. (In his formula 4 pi N_E/E -> sigma the letter E has to be read as the Laplace
eigenvalue.) So N_E/n has a limit <= 0.1924 for these deterministic sequences.

## 9. The Faber-Krahn inequality as an additional constraint

Bourgain's sentence mentions the Faber-Krahn inequality. For the random plane wave it says that every nodal domain has area at least pi j_0^2, j_0 = 2.4048..., the first zero of J_0. A loop
encloses at least one nodal domain, so by the isoperimetric inequality

    every loop of Z has length L >= L_0 = 2 pi j_0 = 15.1 .                                                                   (9.1)

One can add this to the variational problem. Call a loop positive if f > 0 on its inner side near the loop, so int k ds = +2 pi. The map f -> -f exchanges positive and negative loops, so the
density of the positive loops is c_LS/2. For t >= 0 and admissible phi put

    F(t,phi) = < ( (1-t) k/(2 pi) + t/L_0 + phi' )_+ > .

On a positive loop the integral of the function in the bracket is 1 - t + t L/L_0 >= 1. So c_LS/2 <= F(t,phi) for all t >= 0 and all phi. For t = 0 this is Theorem 1(a) in the form
c_LS/2 <= <(k/(2 pi) + phi')_+>.

**Proposition 7.** Let V be a linear space of admissible functions with <|phi'|> < infinity which is invariant under the symmetry phi(f) -> phi(-f). Let phi_0 in V minimise F(0,.) on V, phi_0
symmetric, and <1_{k + 2 pi phi_0' = 0}> = 0. Then F(t,phi) >= F(0,phi_0) for all t >= 0 and phi in V. So the constraint (9.1) does not improve the bound.

*Proof.* F is convex in (t,phi). It is enough that the one-sided derivative D of F at (0,phi_0) in every direction (1,psi), psi in V, is nonnegative (in the directions (0,psi) it is 0). Put
Y = k/(2 pi) + phi_0'. Then D = <1_{Y>0} (1/L_0 - k/(2 pi) + psi')>. Since phi_0 is a minimum for t = 0 and Y != 0 almost everywhere, <1_{Y>0} psi'> = 0 for all psi in V, also for psi = phi_0. So
<1_{Y>0} k/(2 pi)> = <Y_+>. Under f -> -f the orientation is reversed, k and phi_0' change sign, so Y has a symmetric law: <1_{Y>0}> = <1>/2 and <Y_+> = <|Y|>/2. Hence
D = <1>/(2 L_0) - <|k + 2 pi phi_0'|>/(4 pi). As phi_0 is at least as good as phi = 0, <|k + 2 pi phi_0'|> <= <|k|> = <1>/pi (exact Kac-Rice formula
for <1> and <|k|>). So D >= (<1>/(4 pi)) (1/j_0 - 1/pi) > 0, because j_0 < pi. QED

In the limit of all phi no additional constraint can help, since by Theorem 1(c) the infimum is already the exact value. The proposition says that (9.1) does not help at a finite level
either. (Alone, (9.1) gives c_LS <= Lambda/L_0, that is N/n <= 1/(sqrt2 j_0) = 0.294, already better than Pleijel's 4/j_0^2 = 0.69.) We did not study constraints that couple the area of a domain with
its boundary.

## 10. Remarks

**10.1 Why a function like (2.3).** Replace the window [0,T] in Theorem 1(b) by the symmetric window [-T/2,T/2]. For small T the corresponding function is phi = (T^2/24) k' + O(T^3). The first variation of
<|k + phi'|> at phi = 0 is -2 E sum phi sgn(k') over the inflection points, so phi must have the sign of k' there. Since k' = -(gamma - 3 alpha beta), (2.3) is a window of this kind whose length adapts
to the local geometry.

**10.2 The Bogomolny-Schmit value.** Their value for 4 pi c_LS is (3 sqrt3 - 5)/pi = 0.0624; simulations give 0.0589. If the simulations are right, then by Theorem 1(c) there is a T with 2K(T) < 0.0624, and
K(T) is the mean of an explicit functional of the field in a disc of radius T. So a finite rigorous computation of this kind would refute the value 0.0624. (In principle this is also true
for the elementary sandwich N_R <= int_{Z cap Q_R} ds/L <= N_R + #(Z cap boundary Q_R), whose error is only O(1/R).) We do not claim that such a computation is feasible.

**10.3 Convergence for functions of finitely many derivatives.** We did not prove that the infimum over all functions of the N-jet tends to 2 pi c_LS for N -> infinity. For analytic fields this is plausible,
since phi_T can be approximated by functions of high jets.

## 11. Literature and what was opened

See NOTE.md for the table. Opened at the cited places: Bourgain 1308.4422 (introduction), 1303.2881 (introduction, Proposition 1, Theorems 2-4); BMM 1807.10209 (Conditions 1.1, Theorem 1.2, Remark 1.4, Proposition 1.15,
Remark 1.16, text before Corollary 1.19); Nazarov-Sodin 0706.2409 (introduction, Theorem 1.1, Section 5) and 1507.02017 (Theorems 1, 3, Sections 1.1.3, 1.5, 1.6); Armentano-Azais-Leon 2304.07424 (Theorem 6.1).
That phi = 0 gives Swerling's constant through the total curvature is known (Bourgain 1303.2881, who refers to Berry 2002). The inequality with phi, for the random plane wave and a polynomial phi in third derivatives, and a better number are in Eriksson's working paper (Section 1). The identity in Theorem 1(b) and
the limit in (c) are the standard description of the L^1 distance to coboundaries (for maps: Adams, Rosenblatt, arXiv:1701.03546, Section 2), applied to the arc length flow. As far as we know the exact
formula for c_LS (which also needs Lemma 3 and (4.1)), Theorem 2 and Proposition 7 are new.
Not read: Swerling 1962, Malevich, Krishnapur's note, Nastasescu's thesis.

## 12. Reasons to doubt

- The sign conventions of Section 6.1 and the covariances (6.3) were checked by hand twice and by the simulation in Section 7, which does not use (6.3).
- Lemma 2 is only the inequality that is needed (Fatou); if a reader prefers the full Kac-Rice formula, the hypotheses of arXiv:2304.07424, Theorem 6.1, are satisfied by the lower semicontinuous
  function W 1_{grad f != 0}.
- Integrability for g -> 0: the weight |grad f| in Lemma 2 cancels the factor 1/g in k and in phi'; see the bound of g W in Section 6.4.
- phi_1 is defined at every point of Z, because grad f != 0 on Z almost surely; there is no exceptional loop.
- The certificate depends on the correctness of Arb and of its Python interface. The script contains no quadrature rule, only an upper sum.
- The corollary depends on the cited theorems of Nazarov-Sodin and Bourgain.

## 13. What this does and does not settle

Settled (if the proofs above are correct):
- a rigorous upper bound 0.1924 for lim N/n of the random plane wave and of the models that follow it, below 1/(sqrt2 pi) = 0.2251 but above the bound 0.18856 of
  Eriksson's working paper, so it is not the best known bound;
- an exact variational formula for c_LS at every level, with explicit local functions that approach the infimum;
- strictness of the total-curvature (Swerling) bound for a large class of fields.

Not settled:
- the value of the constant: 0.1924 is far from the simulated 0.0589, and nothing is said about the Bogomolny-Schmit prediction;
- lower bounds;
- deterministic eigenfunctions without an input that they follow the random wave model; in particular Pleijel's constant for a given domain is not touched;
- the exact optimum among functions of a given jet.

---

## 14. Corrections after the audit, 22 December 2026

Version 1 (sha256 d3b237e3117492f391d6ff666f580526a748b4aa07957016015b58180c30a87d) is kept unchanged as audit/CONSTRUCTOR.audited.md. The audit is AUDIT.md; its verdict is VALID WITH MINOR FIXES. The
fixes, in the numbering of AUDIT.md, Section 7, are entered in the text above:

- **F1** (first paragraph): the comparison line now names the bound 0.18856 of L. Eriksson.
- **F2** (Section 1, last paragraph): "best rigorous upper bound that we found in the literature" was wrong. Eriksson's working paper of 15 December 2026 has 0.02628 < lim N/n < 0.18856 for the random plane
  wave, with the same idea as Theorem 1(a). My search had missed it; the auditor found it.
- **F3** (Section 11): the sentence that called the inequality with phi and the number new is withdrawn. New as far as we know: the exact formula for c_LS (Theorem 1(b), (c) with Lemma 3 and (4.1)),
  Theorem 2 and Proposition 7.
- **F4** (Section 13, first item): 0.1924 is not the best known bound.
- **F5** concerns NOTE.md (Section 6 there).
- **F6** (Section 5.4): the strictness for a fixed direction u used without proof that almost surely k != 0 at the points with tau = +-u. This is now Lemma 8, found and proved by the auditor. I checked the proof.

No other statement, number or proof was changed. The header (status line) and the table of contents were adapted. The second proof of the base case 0.2251 (Proposition 0) and a bound with a function of the
full 3-jet were written after version 1; they stand in CHANGES.md, not here, and are not covered by the audit of version 1.
