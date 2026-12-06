# BLIND1 — blind reconstruction for target `sl2-energy`

Reconstructor: BLIND1 (project BOURGAIN72).

Sources consulted before the section "Independent reconstruction" was saved:
the TeX of J. Bourgain, A. Kontorovich, *Beyond Expansion IV: Traces of Thin Semigroups*
(arXiv:1310.7190v3; Section 6, Theorem 1.32); C. Oh, *Remarks on Wolff's inequality for
hypersurfaces* (arXiv:1602.05861v2, Theorem 1.1 and its Section 2); J. Bourgain, C. Demeter,
*The proof of the l^2 decoupling conjecture* (arXiv:1403.5335) and *Decouplings for curves and
hypersurfaces with nonzero Gaussian curvature* (arXiv:1409.1634); standard facts on quaternion
orders and lattices in SL_2(R). No file under `targets/` or `catalog/` was opened before that
section was written and saved. Scratch numerics (outside the repository) were used only as sanity
checks; they are summarised in §8.

---------------------------------------------------------------------------------------------------

## Independent reconstruction

### Summary of results

* **C1 is true and is proved below**: for every eps > 0, E(S_N) <<_eps N^{13/3+eps}.
* **C2 is true and is proved below**: N^4 << E(Gamma ∩ B_N) <<_eps N^{4+eps}. In fact
  E(X) <<_eps N^{2+eps}|X| for *every* X ⊂ Gamma ∩ B_N.
* The only non-elementary input is the l^4 decoupling inequality for the cone {det = 0} in
  M_2(R) = R^4 (Oh, Thm 1.1 with n = 3, p = 4), the same input that BK use (their Lemma 6.4).
* By-product: BK's Theorem 1.32 holds for **every** kappa in (0,1), and with the better exponent
  4 + kappa + eps instead of 4 + 2kappa + eps (Corollary 10).
* BK §6 is sound up to one genuine (easily repaired) gap: the decoupling Lemma 6.6 is stated for
  frequencies in one dyadic shell ||xi|| ~ N but is applied to all of S_N' (norms from
  N^{1-kappa_1} to N). Repair: dyadic decomposition plus decoupling at scale R in the shell of
  radius R, with slabs of angular size ~1/R. Other issues are cosmetic (§6).

The key new point for C1 is to weight each element A by the length m(A) of the shortest integral
line through A inside SL_2(Z). Decoupling then gives E(X) << R^{2+eps} sum_{A in X}(R/m(A))^2
for X in the shell of radius R. Few elements have small m(A): #{m(A) <= lambda} << N lambda log N.
Those few are handled by the trivial bound r(M) << N^{1+eps}. Balancing N^5/mu against N^3 mu^2
at mu = N^{2/3} gives 13/3.

### 0. Notation and elementary facts

* M_2(R) carries the Frobenius inner product <X,Y> = tr(X^T Y) and norm ||X||; ||X||_op is the
  operator norm; ||X||_op <= ||X|| <= sqrt2 ||X||_op. |.| is the Euclidean norm on R^2.
* S_N = {A in SL_2(Z): ||A|| < N}. For finite X ⊂ M_2(R): r_X(M) = #{(A,A') in X^2 : A + A' = M},
  E(X) = sum_M r_X(M)^2 = #{(A_1,..,A_4) in X^4 : A_1 + A_2 = A_3 + A_4}.
* Cartan decomposition: A = k_theta a_t k_phi, with k_theta = [[cos, sin],[-sin, cos]](theta),
  a_t = diag(e^t, e^{-t}), and t >= 0. Then e^t = ||A||_op and ||A||^2 = e^{2t} + e^{-2t}. For each A
  we fix one admissible pair (theta(A), phi(A)) in [0,2pi)^2.
* Shells: for R in {2,4,8,...}, Sh_R = {A in SL_2(R): R/2 <= ||A||_op < R}. Every A in SL_2(R) has
  ||A||_op >= 1, so S_N is covered by J <= log_2 N + 2 shells with 2 <= R < 2N.
* Slabs at scale R: K_R = ceil(4 pi R), I_i = [2 pi i/K_R, 2 pi (i+1)/K_R), and
  sigma^R_{ij} = {A in Sh_R : theta(A) in I_i, phi(A) in I_j}. The side length is 2pi/K_R <= 1/(2R).
* For A in SL_2(Z): **m(A) = min{ |w|·|Aw| : w in Z^2 \ {0} }**. Then 1 <= m(A) <= |A e_1| <= ||A||_op.
  By Lemma 4, m(A) is the Frobenius length of the shortest nonzero rank-one integer matrix D with
  A + D in SL_2(Z), i.e. the length of the shortest integral line through A inside SL_2(Z).

Elementary facts used throughout:

* (E1) X ⊂ Y implies E(X) <= E(Y); |X|^2 <= E(X) <= |X|^3.
* (E2) If X ⊂ Lambda for a lattice Lambda ⊂ M_2(R) and F_X(x) = sum_{xi in X} e(<x,xi>), then
  E(X) = vol(P)^{-1} ∫_P |F_X|^4. Here P is a fundamental domain of the dual lattice
  Lambda* = {x : <x,lambda> in Z for all lambda in Lambda}.
* (E3) If X = X_1 ⊔ ... ⊔ X_J, then E(X) <= J^3 sum_j E(X_j). This follows from
  |sum_j F_j|^4 <= J^3 sum_j |F_j|^4. In particular E(X ⊔ Y) <= 8E(X) + 8E(Y).
* (E4) E(X) <= r_X(0)^2 + max_{M≠0} r_X(M) · sum_M r_X(M) <= |X|^2 (1 + max_{M≠0} r_X(M)).
* (E5) |S_R| <= C R^2. For primitive (a,b) with |(a,b)| < R, the solutions of ad - bc = 1 form a
  coset (c_0,d_0) + Z(a,b), so at most 1 + 2R/|(a,b)| of them have |(c,d)| < R. Summing over
  (a,b) gives <= C R^2 + 2R · C R.

### 1. Algebraic lemmas

**Lemma 1 (determinants and lines).**

* (a) For X, Y in M_2(R): det(X+Y) = det X + det Y + tr(adj(X) Y), where
  adj([[x,y],[z,w]]) = [[w,-y],[-z,x]].
* (b) For A, B in SL_2(R): det(A - B) = 2 - tr(A^{-1}B).
* (c) For A in SL_2(R) and D in M_2(R), the following are equivalent: A + tD in SL_2(R) for all
  real t; det D = 0 and tr(A^{-1}D) = 0; det D = 0 and A + D in SL_2(R). In particular the line
  through A, B in SL_2(R) lies in SL_2(R) iff det(A-B) = 0. This is BK's first lemma of §6.

*Proof.* (a) is a direct expansion. (b) is (a) with X = A, Y = -B and adj(A) = A^{-1}.
(c) follows from det(A + tD) = 1 + t tr(A^{-1}D) + t^2 det D. ∎

**Lemma 2 (slab lemma at scale R; any R >= 2, any pair).** Let R >= 2 and A_1, A_2 in Sh_R with
Cartan data (theta_i, t_i, phi_i) satisfying |theta_1 - theta_2| <= 1/(2R) and
|phi_1 - phi_2| <= 1/(2R). Then |det(A_1 - A_2)| < 1. Consequently:

* (i) if A_1, A_2 are in SL_2(Z), then det(A_1 - A_2) = 0;
* (ii) if det takes integer values on A_1 - A_2 and vanishes only at 0 there (the setting of C2),
  then A_1 = A_2.

*Proof.* Write th' = theta_2 - theta_1 and ph' = phi_2 - phi_1. By cyclicity,
tr(A_1^{-1}A_2) = tr(k_{th'} a_{t_2} k_{ph'} a_{-t_1}), and multiplying out gives

  tr(A_1^{-1}A_2) = 2cosh(t_1 - t_2) cos th' cos ph' - 2cosh(t_1 + t_2) sin th' sin ph'.

(This identity was checked symbolically.) We have e^{t_i} in [R/2, R), so
2 <= 2cosh(t_1 - t_2) < 5/2 and 2cosh(t_1 + t_2) < R^2 + 1. Also
1 >= cos th' cos ph' >= 1 - 1/(4R^2) and |sin th' sin ph'| <= 1/(4R^2). By Lemma 1(b),

  det(A_1 - A_2) = 2 - 2cosh(t_1-t_2) cos th' cos ph' + 2cosh(t_1+t_2) sin th' sin ph'
                 in ( -1/2 - 5/16 , 1/(2R^2) + 5/16 ) ⊂ (-0.82, 0.45).

∎ (Numerically the maximum of |det| over random admissible pairs is about 0.58.)

*Remark.* Only |det| < 1 and integrality are used. Hence the lemma holds for arbitrary subsets of
SL_2(Z) and every N, with no condition on kappa. Inside a dyadic shell no further restriction of t
is needed, unlike BK's t-intervals of length c.

**Lemma 3 (collinearity).** If P ⊂ SL_2(R) and det(A - B) = 0 for all A, B in P, then P lies on a
single affine line, and that line lies in SL_2(R).

*Proof.* Let A, B, C in P be distinct, D_1 = B - A, D_2 = C - A. Then D_1, D_2 and D_2 - D_1 are
rank one. Write D_i = x_i y_i^T. If x_1, x_2 were independent and y_1, y_2 were independent, then
x_1 y_1^T - x_2 y_2^T would have rank 2. So either x_2 ∥ x_1 or y_2 ∥ y_1.

* If x_2 ∥ x_1: Lemma 1(c) gives y_i^T A^{-1} x_i = 0, so y_1 and y_2 are both orthogonal to the
  nonzero vector A^{-1} x_1 in R^2. Hence y_1 ∥ y_2 and D_1 ∥ D_2.
* If y_2 ∥ y_1: symmetrically, x_1 and x_2 are both orthogonal to A^{-T} y_1 ≠ 0. Hence
  x_1 ∥ x_2 and D_1 ∥ D_2.

So any three points of P are collinear. The line lies in SL_2(R) by Lemma 1(c). ∎

**Lemma 4 (integral lines through integral points).**

* (a) Let A in SL_2(Z) and D in M_2(Z) \ {0} with det D = 0 and A + D in SL_2(Z). Then
  ||D|| >= m(A).
* (b) For primitive v, w in Z^2, L(v,w) := {A in SL_2(Z) : Aw = v} is empty or equal to
  A_0 + Z·D_{v,w}, where D_{v,w} = v w^perp, w^perp = (-w_2, w_1) is a row vector, and
  ||D_{v,w}|| = |v||w|. Hence #{A in L(v,w): ||A|| < R} <= 1 + 2R/(|v||w|).
* (c) m(A) <= lambda iff A is in L(v,w) for some primitive v, w with |v||w| <= lambda.
* (d) For every primitive w, D = (Aw) w^perp satisfies A + D in SL_2(Z) and ||D|| = |w||Aw|. So
  m(A) = min{ ||D|| : D in M_2(Z) of rank one, A + D in SL_2(Z) }.

*Proof.*

* (a) Write D = x rho with x in Z^2 a primitive column and rho in Z^2 a nonzero row. By
  Lemma 1(c), rho A^{-1} x = 0. The vector w = A^{-1}x is integral and primitive and rho·w = 0, so
  rho is in Z w^perp and |rho| >= |w|. Thus ||D|| = |x||rho| >= |Aw||w| >= m(A).
* (b) Suppose A, A' are in L(v,w). Then (A'-A)w = 0, and every row of A'-A is an integer multiple of
  w^perp, so A' = A + y w^perp with y in Z^2. Then det A' = 1 + w^perp A^{-1} y by Lemma 1(a).
  This forces A^{-1}y in Z w, i.e. y in Z v. Conversely,
  det(A + n v w^perp) = 1 + n w^perp w = 1. The n with ||A_0 + nD|| < R form an interval of length
  < 2R/||D||.
* (c) The minimum defining m(A) is attained at a primitive w, since |gw||A gw| = g^2|w||Aw|.
* (d) A + (Aw)w^perp = A(I + w w^perp), and det(I + w w^perp) = 1. ∎

**Lemma 5 (few points have short lines).** There is an absolute C such that for R, lambda >= 1:

  #{A in SL_2(Z) : ||A|| < R, m(A) <= lambda} <= C (lambda^2 + R lambda)(1 + log lambda).

In particular the count is at most 2C R lambda (1 + log R) when lambda <= R.

*Proof.* By Lemma 4(b),(c) the count is at most sum_{v,w ≠ 0, |v||w| <= lambda}
(1 + 2R/(|v||w|)). Use sum_{0<|v|<=X} 1 <= C X^2 and sum_{0<|v|<=X} |v|^{-1} <= C X for X >= 1,
and sum_{0<|w|<=lambda} |w|^{-2} <= C(1 + log lambda). Summing over v first gives
<= C lambda^2 (1+log lambda) + C R lambda (1+log lambda). ∎

**Lemma 6 (uniform bound on representations).** For each eps > 0 there is C_eps such that for all
N >= 2 and all M in M_2(Z) \ {0} with ||M|| < 2N:

  #{A in SL_2(Z) : ||A|| < N, det(M - A) = 1} <= C_eps N^{1+eps}.

Hence r_X(M) <= C_eps N^{1+eps} for all X ⊂ S_N and M ≠ 0; also r_X(M) = 0 when ||M|| >= 2N.

*Proof.* The maps A ↦ UAV with U, V in {I, J}, J = [[0,1],[-1,0]], preserve SL_2(Z) and ||·||,
and det(UMV - UAV) = det(M - A). They move any entry of M to position (1,1) up to sign. So we may
assume M = [[p,q],[r,s]] with p ≠ 0. Write m = det M and A = [[a,b],[c,d]].

Given ad - bc = 1, the condition det(M - A) = 1 is equivalent to pd + as - qc - br = m. Fix a,
with |a| < N. Then d = (m - as + qc + br)/p, and substituting into ad - bc = 1 gives the identity
(checked symbolically)

  (pb - aq)(pc - ar) = G(a) := a p m - a^2 m - p^2,   with |G(a)| <= 13 N^4.

* If G(a) ≠ 0: each ordered factorisation of G(a) determines (b,c) and then d. That gives
  <= 2 tau(|G(a)|) <= C_eps N^{eps} solutions.
* If G(a) = 0: then m ≠ 0, because G(a) = -p^2 when m = 0. So a is one of <= 2 roots. For each
  such a, either pb = aq (b fixed, c free) or pc = ar (c fixed, b free): <= 8N solutions in total.

Summing over the < 2N values of a gives the bound. ∎

(This is the source of the trivial bound E(S_N) << N^{5+eps}. It is sharp up to N^eps:
M = 2I has >> N representations A = [[1,n],[0,1]], 2I - A = [[1,-n],[0,1]].)

### 2. The decoupling input and its discrete form

**Theorem D (l^4 decoupling for the cone {det = 0}).** Let
C = {eta in M_2(R) : det eta = 0, 1/3 <= ||eta||_op <= 2}. For 0 < delta <= 1 and angles theta_0,
phi_0, the *delta-plate* is

  P(theta_0, phi_0; delta) = k_{theta_0} X_delta k_{phi_0},
  X_delta = {X : x_11 in [1/3, 2], |x_12|, |x_21| <= 2 delta^{1/2}, |x_22| <= 4 delta}.

This box has its long side along the generating ray, two sides of size delta^{1/2} along the tangent
directions orthogonal to the ray, and its short side along the normal. Let the angle pairs of a
family of plates form a grid of mesh ~ delta^{1/2}. Then for every eps > 0 there is C_eps such that
whenever f = sum_tau f_tau with supp f_tau^ ⊂ P_tau ∩ N_{16 delta}(C):

  ||f||_{L^4(R^4)} <= C_eps delta^{-1/4-eps} ( sum_tau ||f_tau||_{L^4(R^4)}^4 )^{1/4}.

*Source and derivation.* This is Oh, arXiv:1602.05861, Theorem 1.1, with n = 3 and p = 4. Then
p = 4 = 2 + 4/(n-1) is the endpoint and the exponent n/p - (n-1)/2 = -1/4. It is exactly what BK
use as their Lemma 6.4.

Let S^nat = {s[[1,b],[c,bc]] : s in [1/4,3], |b|,|c| <= 1/4}. This is a conical surface in Oh's
sense, induced by S_0 = {[[1,b],[c,bc]]} in the affine hyperplane {eta_11 = 1}. In the orthonormal
coordinates (eta_12, eta_21, eta_22), S_0 is the graph of h(b,c) = bc, with Gaussian curvature
-(1+b^2+c^2)^{-2} ≠ 0. In the orthonormal coordinates xi_1 = (eta_12+eta_21)/sqrt2,
xi_2 = (eta_12 - eta_21)/sqrt2, tau = eta_11 it is literally Oh's model surface
{(xi_1, xi_2, (xi_1^2 - xi_2^2)/(2 tau), tau)}, with v = (1/2,-1/2). Oh reduces that case to the
Bourgain–Demeter l^p decoupling for the hyperbolic paraboloid in R^3 at p = 4.

The isometries eta ↦ k eta k' (k, k' in SO(2)) preserve det, ||·||_op and the plates. Finitely many
translates of S^nat cover C, with every plate meeting N_{16 delta}(C) assigned to one translate
that contains its centre ray deep inside. Oh's delta-sectors are, up to fixed dilations, these
plates.

Passing from Oh's smooth partition functions Xi_a to arbitrary pieces supported in single plates is
standard. Use ||Xi_a * f||_4 <= sum_{tau: P_tau ∩ Pi_a ≠ ∅} ||Xi_a||_1 ||f_tau||_4 with
||Xi_a||_1 ~ 1; each sum has O(1) terms and each tau occurs for O(1) values of a. Finally
||sum_m f_m||_4^4 <= M_0^3 sum_m ||f_m||_4^4 over the M_0 = O(1) translates.

I accept Theorem D as the external input, as BK do; everything else below is elementary.

**Proposition 7 (discrete decoupling in one shell; arbitrary subsets).** Let Lambda ⊂ M_2(R) be a
lattice of rank 4. For every eps > 0 there is C = C(eps, Lambda) such that for all R >= 2 and all
finite X ⊂ Lambda ∩ Sh_R:

  E(X) <= C R^{2+eps} sum_{i,j} E(X ∩ sigma^R_{ij}).

*Proof.* If R is below a constant R_0(Lambda), then |X| = O(1) and the claim is trivial. Assume
R >= R_0 and put delta = R^{-2}.

*Step 1 (geometry).* Let A be in sigma^R_{ij} and write A = k_theta a_t k_phi. Put
Delta = theta - theta_i and Delta' = phi - phi_j, both in [0, 1/(2R)). Then

  A/R = k_{theta_i} X k_{phi_j},
  X = (e^t/R) k_Delta e_11 k_{Delta'} + (e^{-t}/R) k_Delta e_22 k_{Delta'}.

Here e^t/R is in [1/2, 1) and e^{-t}/R <= 2 delta. Reading off entries:

* x_11 = (e^t/R) cos Delta cos Delta' + O(delta) lies in [0.42, 1.05];
* |x_12|, |x_21| <= delta^{1/2}/2 + 2 delta;
* |x_22| <= delta/4 + 2 delta.

So A/R + B(0, delta) lies in P(theta_i, phi_j; delta) ∩ N_{16 delta}(C). Points of a plate have top
singular vectors within O(delta^{1/2}) of (u_{theta_i}, v_{phi_j}), and the grid has mesh
~ delta^{1/2}. So the plates have bounded overlap.

*Step 2 (localisation).* Choose a Schwartz phi with supp phi^ ⊂ B(0,1) and |phi| >= 1 on B(0,1).
For example, phi = (2/psi(0)) psi(r_0 ·), where psi^ is a nonnegative even bump supported in
B(0,1/2) and r_0 <= 1 is such that psi >= psi(0)/2 on B(0,r_0). Put
phi_B(y) = phi(y/R^2), G(y) = sum_{A in X} e(<y, A/R>), and G_{ij} the same sum over
X ∩ sigma^R_{ij}. Then phi_B G_{ij} has Fourier support in the plate of (i,j) inside
N_{16 delta}(C). Theorem D, together with |phi_B| >= 1 on B(0,R^2) and
|phi_B(y)| <= C(1 + |y|/R^2)^{-25}, gives

  ∫_{B(0,R^2)} |G|^4 <= C_eps R^{2+8eps} sum_{ij} ∫ |G_{ij}(y)|^4 (1+|y|/R^2)^{-100} dy.

*Step 3 (periodicity).* Substitute y = Rx, so G(Rx) = F_X(x). Then

  ∫_{B(0,R)} |F_X|^4 <= C_eps R^{2+8eps} sum_{ij} ∫ |F_{X_{ij}}(x)|^4 (1+|x|/R)^{-100} dx.

F_X and F_{X_ij} are Lambda*-periodic. By (E2), with R larger than the diameter of P:

* the left side is >= c_Lambda R^4 E(X), because B(0,R) contains >> R^4 disjoint translates of P;
* each integral on the right is <= C_Lambda R^4 E(X_ij), by a lattice sum of the weight.

Hence E(X) <= C R^{2+8eps} sum_{ij} E(X_ij); rename eps. ∎

*Remark.* Prop. 7 is the correct form of BK's (6.9): one shell at a time, with slabs of angular size
~1/R in the shell of radius R. It holds for arbitrary subsets of a dyadic shell and for any fixed
lattice Lambda. It is also used with Lambda = iota(O) in C2.

### 3. The weighted energy inequality

**Proposition 8.** For every eps > 0, R >= 2 and X ⊂ SL_2(Z) ∩ Sh_R:

  E(X) <= C_eps R^{2+eps} sum_{A in X} (1 + 3R/m(A))^2.

*Proof.* Apply Prop. 7 with Lambda = M_2(Z). Fix a slab sigma and let n = |X ∩ sigma|.

* If n = 1, then E(X ∩ sigma) = 1.
* If n >= 2: by Lemma 2(i) all pairwise differences have determinant 0. By Lemma 3, X ∩ sigma lies
  on a line l ⊂ SL_2(R). Its integer points are A + Z D, where D is the primitive integral vector
  in the direction of l. Then det D = 0 and A + D is in SL_2(Z), so by Lemma 4(a),
  ||D|| >= m(A) for every A in X ∩ sigma. The points lie in {||Y|| < sqrt2 R}, which meets l in a
  segment of length < 2 sqrt2 R. Hence n <= 1 + 2 sqrt2 R/||D|| <= 1 + 3R/m(A) for each A in
  X ∩ sigma.

In both cases E(X ∩ sigma) <= n^3 = sum_{A in X∩sigma} n^2 <= sum_{A in X∩sigma} (1+3R/m(A))^2.
Sum over the slabs. ∎

**Corollary 9 (the good part).** For N >= 2 and 1 <= mu <= N let
G_mu = {A in S_N : m(A) > mu}. Then E(G_mu) <= C_eps N^{5+eps}/mu.

*Proof.* For A in G_mu ∩ Sh_R we have mu < m(A) <= ||A||_op < R, so only shells with
mu < R < 2N occur. By Prop. 8 and (1 + x)^2 <= 2 + 2x^2:

  E(G_mu ∩ Sh_R) <= C_eps R^{2+eps} ( 2|S_{sqrt2 R}| + 18 R^2 sum_{A in Sh_R, m(A) > mu} m(A)^{-2} ).

Split m(A) in (2^k mu, 2^{k+1} mu] and apply Lemma 5 at radius sqrt2 R, using 2^{k+1}mu <= 2R:

  sum_{A in Sh_R, m(A) > mu} m(A)^{-2}
    <= sum_k (2^k mu)^{-2} · C R 2^{k+1} mu (1 + log R)
    <= C' R (1+log R)/mu.

With (E5) and R > mu this gives E(G_mu ∩ Sh_R) <= C_eps R^{5+2eps}/mu. Then (E3) over the
J <= log_2 N + 2 shells gives E(G_mu) <= J^3 · C (2N)^{5+2eps}/mu <= C_eps N^{5+3eps}/mu. ∎

**Corollary 10 (BK Theorem 1.32 for every kappa in (0,1), sharper).** Let kappa be in (0,1) and
S_N^flat = G_{N^{1-kappa}}. Then |S_N \ S_N^flat| <= C N^{2-kappa} log N (Lemma 5) and
E(S_N^flat) <<_eps N^{4+kappa+eps} (Cor. 9).

BK's own set S_N' (6.22) satisfies S_N' ⊂ {m(A) >= N^{1-kappa_1}}. Indeed, BK's spacing argument
shows ||D|| >= N^{1-kappa_1} for every rank-one integral D with A + D in SL_2(Z); now use
Lemma 4(d). Hence E(S_N') <<_eps N^{4+kappa_1+eps}. BK's excision bound
|S_N \ S_N'| << N^{2-kappa_1+eps} also holds for every kappa_1 in (0,1) (§6).

### 4. Proof of C1

Let N >= 2, mu in [1, N], G = G_mu and B = S_N \ G = {A in S_N : m(A) <= mu}.

1. E(G) <= C_eps N^{5+eps}/mu, by Cor. 9.
2. |B| <= C N mu (1 + log N), by Lemma 5 with R = N and lambda = mu.
3. E(B) <= |B|^2 (1 + C_eps N^{1+eps}) <= C_eps N^{3+3eps} mu^2, by (E4) and Lemma 6.
4. E(S_N) <= 8E(G) + 8E(B), by (E3).

Taking mu = N^{2/3}:

  **E(S_N) <= C_eps ( N^{5+eps} N^{-2/3} + N^{3+3eps} N^{4/3} ) <= C_eps N^{13/3+3eps}.**

Since eps is arbitrary, C1 follows. ∎

*Equivalent layer form; the bottleneck.* For dyadic lambda in [1, N] let
L_lambda = {A in S_N : lambda < m(A) <= 2 lambda}. Cor. 9 and steps 2–3 give

  E(L_lambda) <<_eps N^eps min(N^5/lambda, N^3 lambda^2),

and (E3) over the O(log N) layers gives E(S_N) << N^eps max_lambda min(...) = N^{13/3+eps}.

The worst layer is lambda ~ N^{2/3}. These are about N^{5/3} elements, each on an integral line of
length ~ N^{1/3} with direction of size ~ N^{2/3}. Decoupling loses N^2, while the trivial bound
uses max r(M) ~ N, which is attained, for instance, at M = 2I. Any improvement of 13/3 needs a new
estimate for this layer, e.g. a level-set bound for r_X(M) when X consists of elements with short
integral lines. Decoupling alone cannot reach BK's conjecture N^{4+eps}.

### 5. Proof of C2

*Setting.*

* B is a quaternion division algebra over Q with B ⊗ R ≅ M_2(R), via a fixed iota.
* O ⊂ B is an order; Lambda = iota(O) is a lattice in M_2(R) = R^4; Gamma = iota(O^1) =
  Lambda ∩ SL_2(R).
* B_N = {g in M_2(R) : ||g|| < N}. Changing iota conjugates by a fixed element of GL_2(R). That
  distorts norms by bounded factors and preserves additive energy, so by (E1) the statement does
  not depend on iota.

*Standard facts.*

* (Q1) nrd(O) ⊂ Z. Elements of an order are integral over Z, so their reduced characteristic
  polynomial X^2 - trd(x) X + nrd(x) lies in Z[X].
* (Q2) nrd(y) ≠ 0 for y ≠ 0, because B is a division algebra and y·ybar = nrd(y).
* (Q3) det(iota(y)) = nrd(y).
* (Q4) c N^2 <= |Gamma ∩ B_N| <= C N^2.
  - Lower bound: take a compact F with Gamma F = SL_2(R) (cocompactness) and
    c_F = max_F ||f^{-1}||_op. Then {g : ||g|| < N/c_F} ⊂ union of gamma F over
    gamma in Gamma ∩ B_N. Haar measure in KAK coordinates gives
    m_G{||g|| < T} = c_0 (T^2 - 2)/4.
  - Upper bound: take a neighbourhood U of I with the gamma U pairwise disjoint (discreteness)
    and U ⊂ {||u||_op <= 2}. Then the union of gamma U over gamma in Gamma ∩ B_N lies in B_{2N}.

*Upper bound.* Let X ⊂ Gamma ∩ B_N, X_R = X ∩ Sh_R, with 2 <= R < 2N. For distinct A_1, A_2 in
X_R, (Q1)–(Q3) give det(A_1 - A_2) = nrd(x_1 - x_2) in Z \ {0}. By Lemma 2(ii), A_1 and A_2 lie in
different slabs. So every slab contains at most one point and sum_{ij} E(X_R ∩ sigma^R_{ij}) = |X_R|.
Prop. 7 with Lambda = iota(O) gives E(X_R) <= C_eps R^{2+eps} |X_R|. By (E3),

  E(X) <= J^3 C_eps (2N)^{2+eps} |X| <<_eps N^{2+2eps} |X|,

and for X = Gamma ∩ B_N, (Q4) gives **E(Gamma ∩ B_N) <<_eps N^{4+eps}**.

*Lower bound.* By (E1) and (Q4), **E(Gamma ∩ B_N) >= |Gamma ∩ B_N|^2 >= c^2 N^4**. ∎

*Remarks.*

* The difference from SL_2(Z) is exactly that Gamma contains no two points with rank-one
  difference, i.e. no integral lines. In SL_2(Z) integral lines come from unipotents and cusp
  excursions: A in L(v,w) with |v||w| small.
* The same proof works for Fuchsian groups from quaternion algebras over totally real fields
  ramified at all but one real place. The norm from F to Q of nrd(x - y) is a nonzero rational
  integer, and the other embeddings are bounded, so |nrd(x - y)| >= c_Gamma > 0. Lemma 2 then
  holds with slabs shrunk by a constant factor. Non-arithmetic cocompact lattices are not covered.

### 6. Where each of BK's lemmas is used and in what generality

| BK statement | Status in the generality needed |
|---|---|
| Lines in G iff det(A-B) = 0 | correct (Lemma 1(c)) |
| Slab lemma | correct for all pairs in S_N, any N; scale-R version (Lemma 2) with c = 1/2 and shells e^t in [R/2,R) needs no t-restriction |
| "slab points snap to a single line" | asserted without proof in BK; true (Lemma 3) |
| (6.19)–(6.21) | correct up to a sign: r v_1 = (a v_2 - c v_1)(br - as), not (c v_1 + a v_2)(...) (checked symbolically); harmless since (6.22) ranges over all k |
| Excision lemma (6.23) | correct for every kappa_1 in (0,1); the WLOG \|a\| >= \|b\| is justified by A ↦ AJ, the column case by transposition |
| Spacing claim / Cor. (6.25) | correct for every kappa_1 in (0,1); moreover S_N' ⊂ {m(A) >= N^{1-kappa_1}} and S_N' contains no A with \|\|A\|\| < N^{1-kappa_1} (take k = (b,-a)) |
| Decoupling (6.5)/(6.7) | correct citation (Oh Thm 1.1, n = 3, p = 4, constant N^{1/2+eps}) |
| Theorem 6.9 (6.9) | **gap**: Lemma 6.6 needs one dyadic shell but is applied to S_N', whose norms range over about kappa_1 log_2 N shells; fixed by Prop. 7 shell by shell (slabs of size 1/R in shell R) plus (E3). (6.9) with N-scale slabs for all shells is not what the argument yields, but the conclusion E(S_N') << N^{4+2kappa+eps} survives (indeed N^{4+kappa+eps}) |
| "O(N^2) slabs" | O(N^2 log N) if t-intervals of length c are used; harmless |
| Remark: rank-one M contribute ~N^4 | inaccurate and not used: for M = gD (D primitive rank one), N_N(M) <= 2 + 4gN/\|\|M\|\|, so rank-one M contribute O(N^3) in total |
| Theorem 1.32 "for sufficiently small kappa" | holds for all kappa in (0,1) (Cor. 10) |

### 7. Status

* C1: **proved** (E(S_N) <<_eps N^{13/3+eps}), modulo Theorem D, the same decoupling input BK use.
* C2: **proved** (N^4 << E(Gamma ∩ B_N) <<_eps N^{4+eps}), modulo Theorem D.
* Both claims are consistent with the numerics; neither seems false.

### 8. Sanity numerics (scratch, not part of the proofs)

* Exact symbolic checks:
  - the trace identity of Lemma 2;
  - Lemma 1(a);
  - the factorisation in Lemma 6;
  - the corrected (6.21), together with BK's sign residue -2 c v_1 (br - as).
* Random admissible slab pairs: max |det(A_1 - A_2)| ≈ 0.58 < 1.
* Shells R = 32, 64, 128, 256 of SL_2(Z) (up to 296,096 elements): every slab is collinear, and
  |slab| <= 1 + 3R/m(A) always holds. sum |slab|^3 / |shell| ≈ R/8, so decoupling the full shell
  gives ~R^5, as BK remark.
* #{A in S_200 : m(A) <= lambda} / (200 lambda log 2lambda) stays in [1, 17] for lambda in [2, 200].
* E(S_N)/N^4 ≈ 261, 288, 314, 307, 308 for N = 16, 24, 32, 40, 48. E/|S_N|^2 is 7.9 to 8.9, slowly
  increasing. max_{M≠0} r(M) ≈ 9.8N.
* C2 example: B = (-1,3)_Q (ramified at 2 and 3), O = Z<1,i,j,k>. For N = 16, ..., 80:
  |Gamma ∩ B_N| ≈ N^2 and E/|Gamma ∩ B_N|^2 is 7.7 to 8.6.

---------------------------------------------------------------------------------------------------

## Comparison and rating

This section was written after the section "Independent reconstruction" had been saved. `CONSTRUCTOR.md`
(pass 1) was opened only at this point. The reconstruction above is left as saved, and errata found
during the comparison are listed below.

### Ratings

| Item | Rating |
|---|---|
| C1: E(S_N) <<_eps N^{13/3+eps} | **VALID** |
| C2: N^4 << E(Gamma ∩ B_N) <<_eps N^{4+eps} | **VALID** |
| Written proof (CONSTRUCTOR.md, proofs of C1 and C2) | **VALID** |

* **C1 is VALID.** Two independent write-ups prove it by the same mechanism. I re-derived every step of
  the constructor's proof that the bound depends on (list at the end). The only external input is
  the l^4 decoupling theorem for the cone {det = 0}, which BK also use.
* **C2 is VALID.** Both write-ups use the same argument. Integrality of nrd and the division
  property allow at most one lattice point per slab; decoupling over the lattice iota(O) then costs
  N^{2+eps} per point. The lower bound is |Gamma ∩ B_N|^2 ≍ N^4.
* **The written proof is VALID.** I found no mathematical error in the constructor's proofs of C1 and
  C2. One routine step is only sketched, as the report itself says: its Lemma 4.2, which checks that
  the explicit plates satisfy Assumption (A) of the decoupling theorem. My own derivation of that
  input (§2) is also a sketch. This is not a gap of substance, because the surface is, after an
  orthonormal change of coordinates, the model conical surface of the cited paper.

### Same route

The two proofs have the same architecture:

| Constructor | This reconstruction |
|---|---|
| spacing function sigma(A) = min over primitive u of \|u\|·\|Au\| | m(A) |
| Lemma 2.3 (collinearity), Lemma 2.4 (integral lines) | Lemmas 3 and 4 |
| Lemma 3.3: #X''(kappa) << N^{2-kappa} log N | Lemma 5 |
| Lemma 5.1: r(M) << N^{1+eps}, same factorisation identity | Lemma 6 |
| Prop. 4.7: decoupling for every subset of a shell, any lattice | Prop. 7 |
| Cor. 4.8: at most 1 + 2N/L points per slab | occupancy step in Prop. 8 |
| layers Q_j with kappa_j = j/(3m); deep part X''(1/3) | Prop. 8 and Cor. 9 (dyadic in m(A)); bad set B_mu with mu = N^{2/3} |
| Lemma 7.1 (one point per slab), Thm. 7.3 | §5 |

The balance is the same in both. Decoupling costs N^{4+kappa} on the layer m(A) ≈ N^{1-kappa}, and
the divisor bound costs N^{5-2kappa} on everything below that layer. The two costs meet at
kappa = 1/3, i.e. at m(A) ≈ N^{2/3}.

### Discrepancies

None of these affects C1 or C2.

1. **Slabs.** The constructor's slabs are N-dilates of sub-boxes of the decoupling plates, with a
   plate-form slab lemma (its Lemma 4.4, giving |det| ≤ 0.79 at scale N). Mine are KAK boxes of
   angular size 1/(2R) spanning a whole dyadic shell (Lemma 2, giving |det| < 0.82), shown to lie in
   single plates (Prop. 7, Step 1). These are equivalent. The constructor also restates BK's KAK
   slab lemma with t-windows (any c < 1/2 works); I show that no t-window is needed inside a dyadic
   shell.
2. **Shells.** The constructor uses Frobenius shells and I use operator-norm shells. This is
   immaterial.
3. **Citation.** The constructor quotes Guo–Oh, Theorem 1.2 (arXiv:1602.05861v3; Math. Proc. Camb.
   Phil. Soc. 168 (2020) 249–259). I cite Oh, arXiv:1602.05861v2, Theorem 1.1, which is what BK cite.
   During the comparison I checked the v3 source: the quoted statement is verbatim its Theorem 1.2,
   and it is the same inequality as v2 Theorem 1.1. The constructor checks Assumption (A) in more
   detail than I do (explicit constants, A1–A4).
4. **BK Theorem 1.32 for every kappa.** Both prove it for every kappa in (0,1). The constructor's
   Cor. 6.3 keeps BK's exponent 4 + 2kappa + eps. My Cor. 10 gets 4 + kappa + eps, both for the set
   {m(A) > N^{1-kappa}} and for BK's own S_N', by applying the m(A)-weighting inside the flat set.
   The constructor's framework gives the same (its §6.2 says that a layer at level kappa costs
   N^{4+kappa}), but it does not state it. There is no conflict.
5. **The gap in BK's proof of (6.9).** Both write-ups find it. The decoupling is stated for one shell
   but applied to all of S_N': BK's Lemma 6.4 needs ||xi|| ≍ 1, and its rescaling, Lemma 6.6, needs
   ||xi|| ≍ N. The constructor names Lemma 6.4 and I name Lemma 6.6. Both repair it the same way:
   decouple one shell at a time, with slabs at that shell's own scale, and recombine with the
   quasi-triangle inequality.
6. **BK slips found by both.**
   * The sign in (6.21). The correct identity is r v_1 = (br - as)(a v_2 - c v_1).
   * The missing proof that slab points are collinear.
   * The validity of (6.23) and (6.25) for every kappa_1 in (0,1).
   * Remark 6.1's "around N^4" for rank-one M. The true contribution is of order N^3.
7. **BK slips found only by the constructor.** I confirmed each of these in the TeX:
   * l.2196: "ad = 1 - bc" should be "ad = 1 + bc". This is the origin of the sign slip.
   * l.2333: the vector (v_2, v_1) should be (v_2, -v_1).
   * l.2317: "N^{1-kappa-1}" should be "N^{1-kappa_1}".
   * Caps versus slabs: BK's N tau_alpha are full radial plates. They correspond to KAK slabs only
     up to unions of O(c^{-3}) pieces.

   I noted a related bookkeeping point instead: with t-windows of length c there are O(N^2 log N)
   slabs, not O(N^2).
8. **Size of max r(M).** The constructor shows r(2I) >> N log N, using the unipotents I + s u ū^T.
   My bottleneck remark in §4 says "max r(M) ~ N", and the remark after Lemma 6 says only ">> N".
   Mine is imprecise but harmless: the proofs use only the upper bound N^{1+eps}.
9. **Degenerate case of the divisor bound.** The constructor shows that R(a) = 0 forces det M = 4 and
   a = p/2. I used only that there are at most two roots. Both suffice.
10. **Excision lemma.** The constructor gives a new proof of BK's (6.23) with a (log N)^2 loss, and
    also checks that BK's own proof works for every kappa_1. I checked only BK's proof. Neither proof
    of C1 needs (6.23), since both use the intrinsic set {m(A) < lambda}.
11. **Counting Gamma ∩ B_N.** The constructor gets the upper bound from one point per slab; I get it
    from discreteness. Both are fine.
12. **Results beyond the claims.** The constructor also proves:
    * C1 for every norm;
    * C2 for commensurable groups and conjugates;
    * C2 for orders over totally real fields, via a lift to R^{4n};
    * C2 for all cocompact arithmetic Fuchsian groups, via Takeuchi's characterization;
    * its C3: collinear triples on {g : g, M - g in SL_2(Z)} occur only when det M is 0 or 4, and
      these two classes contribute N^{3+o(1)};
    * a missing-lemma formulation ML(kappa_*) for going below 13/3.

    I did not reconstruct these, and checked them only in outline. Both write-ups agree that the
    layer m(A) ≈ N^{2/3} is the bottleneck, and that decoupling plus the divisor bound cannot go
    below 13/3. The constructor's statement is more precise than mine: what is needed is a bound for
    {m(A) < N^{1-kappa_*}} with kappa_* < 1/3, and a bound at exactly kappa = 1/3 does not help.

### Errata to the reconstruction, found during the comparison

* **(e1)** The remark in §5 on totally real fields is incomplete. If [F:Q] >= 2, then iota_1(O) is
  dense in M_2(R) rather than a lattice, so Prop. 7 does not apply as stated. The repair is the
  constructor's Prop. 7.5: use the lattice (iota_1, ..., iota_n)(O) in R^{4n}, and decouple in the
  M_2(R) variables with the remaining variables as parameters. This lies outside C2, which is over Q.
* **(e2)** In §4, "max r(M) ~ N" should read: max_{M≠0} r(M) is >> N log N (attained at M = ±2I)
  and <<_eps N^{1+eps}.

### What was re-derived in CONSTRUCTOR.md

* Lemma 2.1 (the quasi-triangle inequality, via E(X,Y) <= E(X)^{1/2} E(Y)^{1/2}).
* Lemma 2.3 (no planes in SL_2(R); collinearity).
* Lemma 2.4 (n^2 = 0; the step |u||Au|).
* Lemmas 3.2 and 3.3 (the counts, including the condition H > K/2).
* Lemma 3.5 (the spacing claim with the corrected identity).
* Lemma 4.1 (nearest cone point; |g/N - m_g/N| <= 4N^{-2}).
* Lemma 4.4 and the numeric bound (4.1): 5/16 + 1/4 + 7.91 C_*/N + 50 C_*^2/N^2 <= 0.79 for
  N >= 40 C_*.
* Lemma 4.6 (transference).
* Prop. 4.7, Steps 1–5 (half-sides delta/2 > N^{-2}; Young; Hölder over the K_0 sub-boxes).
* Cor. 4.8.
* Lemma 5.1 (the identity, and the argument that D(D-4) is a square only for D = 0, 4).
* The bookkeeping in Thm. 6.1: 2kappa_j - kappa_{j-1} = kappa_j + 1/(3m) <= 1/3 + eps, and the deep
  part costs N^{1+eps}(N^{5/3})^2.
* Lemmas 7.1 and 7.2, and Thm. 7.3.

Not checked in detail: the constants in Lemma 4.2 and Prop. 4.3, and Prop. 7.5, Cor. 7.6 and §§8–11.

The numerics agree:
* E(S_N)/|S_N|^2 is about 8 to 9 for N <= 48 in both.
* max r(M) is about 9.8N at N = 36 to 48 in both.
* For O = Z<1,i,j,ij> in (-1,3)_Q, both find |Gamma ∩ B_N|/N^2 ≈ 1 and E/|Gamma ∩ B_N|^2 between
  about 7.7 and 8.6.
