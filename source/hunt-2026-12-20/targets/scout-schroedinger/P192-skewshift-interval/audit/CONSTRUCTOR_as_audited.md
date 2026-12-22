# P192: the spectrum of the skew-shift cosine model is not always an interval. For almost every frequency there are arbitrarily small couplings with a gap

Author: scout-schroedinger (Cursor agent; this text is AI-generated). 22 December 2026. Status: complete proof; one lemma on a family of ordinary differential operators is proved with a computer (ball arithmetic). Not yet audited. No human expert has checked it.

## 1. Statement

T = R/Z, e(t) = exp(2 pi i t). For real alpha, lambda and (x,y) in T^2 let H = H_{alpha,lambda,x,y} on l^2(Z),

    (H psi)(n) = psi(n+1) + psi(n-1) + lambda cos( 2 pi ( y + n x + n(n-1) alpha/2 ) ) psi(n).

This is the skew-shift Schroedinger operator with the cosine potential. For irrational alpha the skew-shift (x,y) -> (x+alpha, y+x) is minimal, so the spectrum does not depend on (x,y); call it Sigma(alpha,lambda).

**Theorem 1.** There is an absolute constant eta_0 > 0 such that the following holds. Let p/q be a reduced fraction, q >= 1, let alpha be real with 0 < |alpha - p/q| <= eta_0/q^2, put

    eps = |alpha - p/q|,      lambda = (9 pi/2) sqrt(q) eps.

Then for every (x,y) the spectrum of H_{alpha,lambda,x,y} contains no point of the interval

    [ -2 - (77 pi/1000) eps ,  -2 - (73 pi/1000) eps ],

but it contains points to the left and points to the right of this interval. So it is not an interval.

**Corollary 2.** (a) Let alpha be irrational with unbounded partial quotients (this holds for Lebesgue almost every alpha), or more generally with infinitely many partial quotients >= 1/eta_0. Then there is a sequence lambda_j -> 0, lambda_j > 0, such that Sigma(alpha,lambda_j) is not an interval.
(b) The set of the alpha for which there is a lambda > 0 such that the spectrum has a gap contains an open dense set.
(c) For every small alpha > 0 (0 < alpha <= eta_0) the spectrum has a gap for lambda = (9 pi/2) alpha.

*What this says about P192.* The expected statement is "for every lambda > 0 the spectrum is an interval" (exact quotations in Section 7). It is false for almost every alpha, in particular for almost every Diophantine alpha, and it fails at arbitrarily small coupling. The theorem says nothing about a fixed coupling, about large coupling, or about frequencies with small partial quotients such as the golden mean.

*Remarks.* The gap is stable: for fixed alpha it persists for lambda in an open interval around the given value. As cos(2 pi(y+1/2)) = -cos(2 pi y), there is a second gap, near +2. The gap is small: its length is at least (4 pi/1000) eps, for a coupling of size about 14 sqrt(q) eps.

## 2. Idea

Near the bottom -2 of the spectrum the kinetic energy sees only the slowly varying part of the potential. The local frequency x + n alpha of the potential drifts by eps in each step (after the periodic part with denominator q is removed). Each time it passes a point of a grid of mesh 1/q, the potential is stationary and looks like (lambda/sqrt q) cos(pi eps m^2 + phi); the factor 1/sqrt q is a Gauss sum. Everything else averages out. After the scaling s = sqrt(pi eps) m the operator (H+2)/(pi eps) becomes, near each such passage,

    h_phi = -d^2/ds^2 + mu cos(s^2 + phi)   on L^2(R),   mu = lambda/(pi eps sqrt q),

with a phase phi that is different at each passage. So a gap that all the operators h_phi, phi in [0, 2 pi], have in common gives a gap of H. For mu = 9/2 there is one: every h_phi has exactly two eigenvalues below -0.077 and none in [-0.077, -0.073]. The passages are 1/(q eps) apart, which is much more than the natural length 1/sqrt(eps) if q^2 eps is small; this is why the only condition is on q^2 |alpha - p/q|, uniformly in q.

## 3. Lemma 1: the common gap of the operators h_phi (computer-assisted)

mu = 9/2, v_phi(s) = mu cos(s^2+phi), h_phi = -d^2/ds^2 + v_phi on L^2(R), E_- = -0.077, E_+ = -0.073.

**Lemma 1.** For every real phi the operator h_phi has exactly two eigenvalues below E_-, and spec(h_phi) does not meet [E_-, E_+].

(Floating point values: max over phi of the second eigenvalue = -0.0796884 at phi = 3.597; min over phi of the third eigenvalue = -0.0709827 at phi = 3.985.)

*3.1 Essential spectrum.* For s > 0 put Sigma(s) = - int_s^infinity v_phi. With r^2 = z, integration by parts and the second mean value theorem,

    | int_s^infinity cos(r^2+phi) dr + sin(s^2+phi)/(2s) | <= 1/(2 s^3),   so   |Sigma(s)| <= mu/(2s) + mu/(2s^3).      (3.1)

As v = Sigma', the form of v restricted to {|s| > R} is bounded by (C/R) times the form of -d^2/ds^2 + 1. So v_phi is a relatively form compact perturbation and the essential spectrum of h_phi is [0,infinity).

*3.2 Counting.* Let e < 0, not an eigenvalue. Up to a factor there is one solution u of -u'' + v_phi u = e u on [0,infinity) that decays at infinity. The potential is even, so e is an eigenvalue if and only if u(0) = 0 (odd) or u'(0) = 0 (even). Let Z be the number of zeros of u in (0,infinity). Then

    number of eigenvalues of h_phi below e  =  2 Z + [ u'(0)/u(0) > 0 ].        (3.2)

Proof. (This is Sturm oscillation theory; the short argument is included.) The decaying solution can be chosen real analytic in e < 0 (Weyl-Titchmarsh theory). Let M(e) = u'(0)/u(0). From (u' d_e u - u d_e u')' = u^2 one gets dM/de = int_0^infinity u^2 / u(0)^2 > 0. So zeros of M (even eigenvalues) and poles of M (odd eigenvalues) alternate. For e < -mu there are none, Z = 0 and M < 0. So the first is a zero, and the number of zeros and poles below e is 2 (number of poles) + [M(e) > 0]. A zero t of u moves to the right when e grows, dt/de = int_t^infinity u^2 / u'(t)^2 > 0, and by 3.3 zeros stay in a bounded region for e in a compact subset of (-infinity,0). So Z changes only when a zero passes through t = 0, that is at a pole of M, and then by +1. Hence Z = number of poles below e.

*3.3 The tail.* Let e = -k^2, S > 0, sg = mu/(2S) + mu/(2S^3) < k. Then u has no zero in [S,infinity) and

    -k - 2 sg  <=  u'(S)/u(S)  <=  -k + 2 sg.                                    (3.3)

Proof. |Sigma| <= sg on [S,infinity). For M = u'/u put N = M - Sigma. The Riccati equation M' = v + k^2 - M^2 becomes N' = k^2 - (N+Sigma)^2. If N = -k + sg then |N + Sigma| <= k, so the right side is >= 0; if N = -k - sg then N + Sigma <= -k, so it is <= 0. By the comparison theorem (applied backwards in s) the solution with N(R) = -k stays in [-k-sg, -k+sg] for s in [S,R]. A limit R -> infinity gives a solution on [S,infinity) with N in [-k-sg, -k+sg]. For it, u = exp int M decays exponentially, because int_S^s Sigma stays bounded (by the explicit main term of Sigma). So it is the decaying solution, and M(S) = N(S) + Sigma(S).

*3.4 Propagation.* Let u_1, u_2 be the solutions with u_i(S) = 1 and u_i'(S) equal to the two bounds in (3.3). The decaying solution, normalized by u(S) = 1, is theta u_1 + (1-theta) u_2 with some theta in [0,1]. So where u_1 and u_2 have the same sign, u has this sign. The program computes u_1, u_2 and their derivatives at grid points from s = S = 18 to s = 0 by Taylor polynomials of degree K = 32 in ball arithmetic.
Remainder: on a step from s to s - h let U(x) = u_i(s-x), U'' = w U, w(x) = mu cos(s^2 + phi - 2sx + x^2) - e. The Taylor coefficients of w satisfy sum |w_n| r^n <= W := mu exp(2sr + r^2) + |e|. If W r^2 <= K(K+1), then |U_n| <= A r^{-n} for all n, where A = max_{n <= K} |U_n| r^n: this follows by induction from (n+1)(n+2) U_{n+2} = sum_{i<=n} w_i U_{n-i}. The program takes r = 10h, checks the condition at every step and adds the resulting tail bounds.
Zeros: v_phi - e >= -mu, so two zeros of a solution are at distance >= pi/sqrt(mu) > 1.48. If the signs of u at two points at distance < 1.4 are known, u has one zero between them if the signs differ and none if they agree. So Z is determined by the signs at the grid points where u_1 and u_2 have the same decided sign, as soon as consecutive such points are at distance < 1.4 (the program checks this).

*3.5 All phi.* |v_phi - v_phi'| <= mu |phi - phi'|. So if h_{phi_i} has exactly two eigenvalues below E_- - mu d, and exactly two below E_+ + mu d, and E_+ + mu d is not an eigenvalue, then for |phi - phi_i| <= d the min-max principle gives at least two eigenvalues of h_phi below E_- and at most two that are <= E_+. So there are exactly two below E_- and none in [E_-, E_+].
The program `proof/verify_lemma1.py` (python-flint 0.9.0, 192 bits; phi_i, d and the energies are exact rationals) covers [0, 6.283186], which contains [0, 2 pi], by 1191 intervals [phi_i - d_i, phi_i + d_i] for which both counts are certified to be 2. Output: `proof/verify_lemma1_out.txt`, last line "VERIFIED: [0.0, 6.285958] covered by 1191 intervals" (985 seconds on one core). This proves Lemma 1. QED

By compactness (h_phi is norm continuous and 2 pi-periodic in phi) there is rho > 0 such that spec(h_phi) does not meet I := [E_- - rho, E_+ + rho] for any phi, and E_+ + rho < 0.

## 4. Preparations

The operator with (alpha,x,y) equals the operator with (-alpha,-x,-y). So we may assume alpha = p/q + eps, eps > 0. Put eta = q^2 eps; eta <= eta_0, and eta_0 is made small finitely often. C denotes absolute constants (mu is fixed). (D psi)(n) = psi(n+1) - psi(n), L = D*D, that is (L psi)(n) = 2 psi(n) - psi(n+1) - psi(n-1). The unitary map psi(n) -> (-1)^n psi(n) transforms H + 2 into L + V, V(n) = lambda cos(2 pi theta_n), theta_n = y + nx + n(n-1) alpha/2.

*4.1 Gauss sums.* Let b(n) = e(nx + n(n-1)p/(2q)) and kap = qx + (q-1)p/2. Then b(n+q) = b(n) e(kap). So b(n) e(-n kap/q) is q-periodic, b(n) = sum_{k mod q} beta_k e(n(kap+k)/q). For every k

    |beta_k| = q^{-1/2}:                                                         (4.1)

b(n+h)/b(n) = (constant depending on h) e(nhp/q), and the sum of e(nhp/q) over n mod q vanishes unless q | h; so |beta_k|^2 = q^{-2} sum_{h,n mod q} (...) = q^{-2} q.
Put beta_K = beta_{K mod q} for K in Z.

*4.2 Resonance centres.* For K in Z let c_K = 1/2 - (kap+K)/(q eps). These points form an arithmetic progression with step ell := 1/(q eps) = q/eta. Because n(kap+K)/q + n(n-1)eps/2 = (eps/2)(n-c_K)^2 - (eps/2)c_K^2,

    e(theta_n) = e(y - eps c_K^2/2) sum_{j in J} beta_{K+j} e(psi_j(n)),   psi_j(n) = (eps/2)(n-c_K)^2 + nj/q,   J = {j in Z: -q/2 < j <= q/2}.

So V = V_K + V_K', where V_K is the term j = 0 and V_K' is the rest. As lambda/sqrt q = pi mu eps,

    V_K(n) = pi eps mu cos( s_n^2 + phi_K ),   s_n = sqrt(pi eps)(n - c_K),      (4.2)

with a real phi_K. (s_n depends on K.) Fix a smooth zeta: R -> [0,1], zeta = 1 on [-2/3,2/3], supp zeta in [-3/4,3/4], and zeta_K(n) = zeta((n-c_K)/ell).

*4.3 Two form bounds.*

**Lemma 2.** Let eta <= 1/12. For all f, g in l^2(Z)

    | sum_n zeta_K V_K' f g |  <=  C sqrt(eta) ( ||Df|| + sqrt(eps)||f|| ) ( ||Dg|| + sqrt(eps)||g|| ).       (4.3)

**Lemma 3.** Let R >= 1, eta <= 1/C. If f in l^2(Z) is supported in {n: |s_n| >= R}, then

    | sum_n zeta_K V_K |f|^2 |  <=  (C/R) ( ||Df||^2 + eps ||f||^2 ).             (4.4)

*Proof of Lemma 2.* V_K' is the real part of an exponential sum; it is enough to estimate the sum without "real part" (apply the estimate also to the complex conjugates of f, g). For q = 1 there is no j != 0 and V_K' = 0. Let q >= 2. Let W be the set of the n with |n-c_K| <= (3/4) ell + q. For n in W and j in J, j != 0, let om_j(n) = psi_j(n+1) - psi_j(n) = eps(n - c_K + 1/2) + j/q. On W, |eps(n-c_K+1/2)| <= (3/4 + eta + eta/2)/q <= 7/(8q). So |om_j| >= (|j|-7/8)/q >= |j|/(8q) and 1 - |om_j| >= 1/2 - 7/(8q) >= 1/16 >= |j|/(8q). Hence the distance of om_j(n) to Z is >= |j|/(8q), and a_j(n) := 1/(e(om_j(n)) - 1) satisfies

    |a_j(n)| <= 2q/|j|,     |a_j(n+1) - a_j(n)| <= 2 pi eps |a_j(n) a_j(n+1)| <= 8 pi eps q^2/j^2      (n, n+1 in W).

Put P(n) = sum_{j != 0} beta_{K+j} a_j(n) e(psi_j(n)) and Q(n) = sum_{j != 0} beta_{K+j} (a_j(n+1) - a_j(n)) e(psi_j(n+1)). Since e(psi_j(n)) = a_j(n) ( e(psi_j(n+1)) - e(psi_j(n)) ), we have sum_{j != 0} beta_{K+j} e(psi_j(n)) = (DP)(n) - Q(n) on W, and |Q| <= C q^{3/2} eps.
Let I be a block of q consecutive integers in W with first element n_0. Then

    sum_{n in I} |P(n)|^2 <= C q^2.                                               (4.5)

Indeed |P(n)| = |P_0(n) + P_1(n)| with P_0(n) = sum_{j != 0} beta_{K+j} a_j(n_0) e(nj/q). By Parseval and (4.1), sum_I |P_0|^2 = sum_{j != 0} |a_j(n_0)|^2 <= C q^2. And |P_1(n)| <= q^{-1/2} sum_j q 8 pi eps q^2/j^2 <= C q^{5/2} eps = C eta q^{1/2}, so sum_I |P_1|^2 <= C q^2.
On I, |f(n)|^2 <= (2/q) ||f||_I^2 + 2q ||Df||_I^2. With (4.5), and covering by disjoint blocks,

    sum_{n in W_0} |P(n)|^2 |f(n)|^2 <= C ( q ||f||^2 + q^3 ||Df||^2 ),           (4.6)

where W_0 is the set of the n for which zeta_K(n) or zeta_K(n-1) is not 0 (it is covered by disjoint blocks of length q in W).
Now let G = zeta_K f g. Then sum G (DP) = - sum P(n)(G(n)-G(n-1)), and |G(n)-G(n-1)| <= C q eps |f(n)g(n)| + |f(n)||Dg(n-1)| + |g(n-1)||Df(n-1)|. By Cauchy-Schwarz and (4.6) (for f, and for the shifted function g(.-1)),

    | sum G (DP) | <= C sqrt q { (||f|| + q||Df||)(||Dg|| + q eps ||g||) + (||g|| + q||Dg||) ||Df|| },
    | sum G Q | <= C q^{3/2} eps ||f|| ||g||.

Multiply by lambda = pi mu sqrt(q) eps and use q sqrt(eps) = sqrt(eta): the products are bounded by C times
q eps ||f|| ||Dg|| = sqrt(eta) sqrt(eps)||f|| ||Dg||;  q^2 eps ||Df|| ||Dg|| = eta ||Df|| ||Dg||;  q^2 eps^2 ||f|| ||g|| = eta eps ||f|| ||g||;  q^3 eps^2 ||Df|| ||g|| = eta^{3/2} ||Df|| sqrt(eps)||g||; and the same with f and g exchanged. This is (4.3). QED

*Proof of Lemma 3.* The same summation by parts with the single term j = 0. Here om_0(n) = eps(n-c_K+1/2). If |s_n| >= R - sqrt(pi eps) and |n - c_K| <= (3/4) ell + 1, then R sqrt(eps)/2 <= |om_0(n)| <= 7/(8q) <= 7/8, so the distance of om_0(n) to Z is >= |om_0(n)|/7, and |a_0(n)| <= C/(R sqrt eps), |a_0(n+1)-a_0(n)| <= C/R^2. With G = zeta_K |f|^2 the sum is bounded by
pi eps mu { C/(R sqrt eps) ( 2||f|| ||Df|| + C q eps ||f||^2 ) + (C/R^2) ||f||^2 } <= (C/R)( ||Df||^2 + eps||f||^2 ), because q sqrt(eps) <= 1. QED

## 5. Proof of Theorem 1

**Step 1 (one window).** Let A_K = L + zeta_K V on l^2(Z). *Claim: there is an absolute eta_1 > 0 such that for eta <= eta_1, all p/q, x, y and K, the spectrum of A_K does not meet pi eps I.* (I is the interval from the end of Section 3.)

Suppose not. Then there are sequences (index i suppressed) with eta -> 0, hence eps -> 0, and energies e in I, with pi eps e in spec(A_K). As zeta_K V has finite support, the essential spectrum of A_K is [0,4], and pi eps e < 0 is an eigenvalue: A_K psi = pi eps e psi, ||psi|| = 1.
(i) *Bound.* By (4.2) and (4.3), <f, A_K f> >= (1/2)||Df||^2 - C eps ||f||^2 for eta small. So ||D psi||^2 <= C eps.
(ii) *No mass at infinity.* Let om(s) = 0 for |s| <= R, = 1 for |s| >= 2R, linear in between, f(n) = om(s_n) psi(n). The identity Re <om^2 psi, L psi> = <om psi, L om psi> - sum_n (om(s_{n+1}) - om(s_n))^2 Re( psi(n+1) conj psi(n) ) gives <f, (A_K - pi eps e) f> <= pi eps/R^2. By (4.3) and (4.4) the left side is >= ||Df||^2 (1 - C/R - C sqrt eta) + eps ||f||^2 ( pi|e| - C/R - C sqrt eta ). As |e| >= |E_+ + rho| > 0, we get ||f||^2 <= C/R^2 for R >= C and eta small.
(iii) *Limit.* Let u be the piecewise linear function on R with u(s_n) = (pi eps)^{-1/4} psi(n). Then ||u'||^2 = ||D psi||^2/(pi eps) <= C and ||u|| -> 1. Pass to a subsequence: u -> u_0 weakly in H^1(R) and locally uniformly, phi_K -> phi mod 2 pi, e -> e_0 in I. By (ii) the mass of u in {|s| > 2R} is at most C/R^2 + o(1), so u_0 != 0. Let g be smooth with compact support and g_i(n) = (pi eps)^{1/4} g(s_n). In the identity <g_i, (A_K - pi eps e) psi> = 0, divided by pi eps, the kinetic term is int g' u' ds (exactly, since u is linear on the cells). The term with V_K is a Riemann sum that converges to int g mu cos(s^2+phi) u_0 ds; here zeta_K = 1 on the support of g(s_n), because |s_n| <= const means |n - c_K|/ell <= C q sqrt(eps) -> 0. The term with V_K' tends to 0 by (4.3). So -u_0'' + mu cos(s^2+phi) u_0 = e_0 u_0, u_0 in L^2, u_0 != 0, and e_0 in I is an eigenvalue of h_phi. This contradicts the choice of I. The claim is proved.

**Step 2 (gluing).** Let chi: R -> [0,1] be smooth, supp chi in [-2/3,2/3], sum_{K in Z} chi(t-K)^2 = 1, and chi_K(n) = chi((n-c_K)/ell), so sum_K chi_K^2 = 1. Let e in [E_-, E_+], E = pi eps e, R_K = (A_K - E)^{-1}. By Step 1, ||R_K|| <= C/eps. For psi = R_K chi_K f we get from (i) above (1/2)||D psi||^2 <= <psi, (A_K - E) psi> + C eps ||psi||^2 <= (C/eps) ||chi_K f||^2, so ||D psi|| <= C eps^{-1/2} ||chi_K f||.
Put G = sum_K chi_K R_K chi_K (a bounded operator, by finite overlap). As zeta_K = 1 on supp chi_K, (L+V) chi_K = A_K chi_K, so

    (L + V - E) G = sum_K (A_K - E) chi_K R_K chi_K = 1 + T,    T = sum_K [L, chi_K] R_K chi_K.

The commutator is [L,chi_K] psi(n) = -(D chi_K)(n)(D psi)(n) - (D chi_K)(n-1)(D psi)(n-1) - ( (D chi_K)(n) - (D chi_K)(n-1) ) psi(n). As |D chi_K| <= C/ell = C q eps and the second difference is <= C (q eps)^2,

    || [L,chi_K] R_K chi_K f || <= C ( q eps eps^{-1/2} + q^2 eps^2 eps^{-1} ) ||chi_K f|| = C ( sqrt eta + eta ) ||chi_K f||.

At each n at most three terms of T f are not zero. So ||T f||^2 <= C eta sum_K ||chi_K f||^2 = C eta ||f||^2. If eta_0 is small, ||T|| < 1, so L + V - E is onto. A self-adjoint operator that is onto is invertible. So E is not in the spectrum of L + V. Since H + 2 is unitarily equivalent to L + V, H has no spectrum in -2 + pi eps [E_-, E_+] = [ -2 - (77 pi/1000) eps, -2 - (73 pi/1000) eps ].

**Step 3 (spectrum on both sides).** By Lemma 1 for every phi there is g in C_c^infinity(R) with <g, h_phi g> < E_- ||g||^2; by compactness finitely many g suffice for all phi. Take the g for phi_0 and psi(n) = g(s_n) (with K = 0). As in (iii), <psi, (L+V) psi> / (pi eps ||psi||^2) -> <g, h_phi g>/||g||^2 uniformly as eta -> 0. So for small eta_0 the spectrum of L + V has a point below pi eps E_-. And <delta_0, (L+V) delta_0> = 2 + V(0) >= 2 - lambda > 0, so it has a point above 0 > pi eps E_+. QED

**Proof of Corollary 2.** (a) If p_n/q_n are the convergents of alpha = [a_0; a_1, a_2, ...], then 0 < |alpha - p_n/q_n| < 1/(a_{n+1} q_n^2). If a_{n+1} >= 1/eta_0, Theorem 1 applies with p/q = p_n/q_n and lambda = (9 pi/2) sqrt(q_n) |alpha - p_n/q_n| <= (9 pi/2) eta_0 q_n^{-3/2}. For infinitely many n these lambda tend to 0. Almost every alpha has unbounded partial quotients (Borel, Bernstein). (b) The union of the punctured intervals 0 < |alpha - p/q| < eta_0/q^2 is open and dense. (c) is the case p/q = 0/1. QED

## 6. Sanity checks (floating point, not used in the proof)

1. `proof/check_lattice.py`, output `proof/check_lattice_out.txt`: dense matrices of the full operator H for rational alpha near 0, 1/2 and 1/3, all y on a grid, lambda as in Theorem 1. In the units of the theorem (E = -2 + pi eps e) the gap is (-0.0866, -0.0782) for alpha = 1/401 and for alpha = 1/2 + 1/1602, (-0.0843, -0.0756) for 1/601, (-0.0897, -0.0827) for 1/3 + 1/2400, (-0.0814, -0.0722) for 1/1601, (-0.0824, -0.0719) for 1/2 + 1/4802. The two edges depend only on eta = q^2|alpha-p/q| up to small errors and converge linearly in eta to the values -0.0797 and -0.0710 of Lemma 1. The interval of the theorem, [-0.077, -0.073], is in the gap for the last two frequencies (eta = 0.0006 and 0.0008).
2. The first test was done in another way before the proof existed (`exploration/cos_lattice2.py`): alpha = 1/241, 1/361, lambda = 14 alpha, x = 0 and x = 1/(2q), 80 values of y: common gap of length 0.017 alpha and 0.026 alpha.
3. For alpha = 1/q with q <= 161 no common gap was found for the cosine (all lambda/alpha tried). So numerically a common gap at this place needs eta below about 1/200, and the exact interval of Theorem 1 needs eta below about 1/1400. This explains why numerical work at the golden mean, or at moderate denominators, did not see gaps.
4. The eigenvalues of h_phi were also computed with finite differences (`exploration/cont_mu.py`): the extrema -0.0796884 and -0.0709827 agree with the ball arithmetic, which finds one eigenvalue below -0.0798 and two below -0.079 at phi = 3.5974, two below -0.0711 and three below -0.07 at phi = 3.9845.
5. Consistency with the gap labelling: each passage carries two states below the gap, and passages have density q eps, so the integrated density of states in the gap should be 2|q alpha - p|, an allowed value (Z + alpha Z). (Not proved here, not needed.)

## 7. Sources and credit

All read in the arXiv version at the place quoted.
0. M. Boshernitzan, D. Damanik, *Generic continuous spectrum for ergodic Schroedinger operators*, Comm. Math. Phys. 283 (2008), 647-662, arXiv:0708.1263, Introduction, quoting p. 114 of Bourgain's book: for V(n) = lambda cos(2 pi(omega_1 + omega_2 n + alpha n(n-1))) "one expects that for every lambda != 0, Diophantine alpha in T, and Lebesgue almost every omega in T^2, the operator [...] has positive Lyapunov exponents, pure point spectrum with exponentially decaying eigenfunctions, and its spectrum has no gaps." (Refereed.) Their alpha is alpha/2 here; unbounded partial quotients are a property of almost every number, so the last item fails for almost every alpha also in this normalisation.
1. D. Damanik, *Schroedinger operators with dynamically defined potentials*, Ergodic Theory Dynam. Systems 37 (2017), 1681-1764, arXiv:1410.2445, Section on the skew-shift, "Skew-Shift-Problem": "Consider the skew-shift Schroedinger operator with the sampling function f(omega_1,omega_2) = g(omega_2) = 2 lambda cos(2 pi omega_2). Show the following statements for every lambda > 0: The spectrum is an interval. The Lyapunov exponent is positive at all energies. The operator is spectrally and dynamically localized." He calls it an "expected result" and refers to Chapter 15 of Bourgain's book. (Refereed.) Theorem 1 shows that the first item is false for almost every alpha.
2. H. Krueger, *The spectrum of skew-shift Schroedinger operators contains intervals*, J. Funct. Anal. 262 (2012), 773-810, arXiv:1009.0913, Introduction: for H_h = h Delta + V, V(n) = f(alpha n^2), alpha Diophantine, f real analytic: "It is expected that for all h > 0 the spectrum of the operator H_h is an interval, see the end of Chapter 15 in Bourgain's book"; and "it is easy to produce overwhelming numerical evidence for that the spectrum [...] is an interval for all h > 0". (Refereed.) His alpha is alpha/2 here.
3. J. Bourgain, M.-C. Chang, *Spectral aspects of the skew-shift operator: a numerical perspective*, arXiv:1309.0560, Section 2: "It is conjectured that [the operator] displays a spectral behaviour similar to the random case, also for small lambda. In particular that Spec H has no gaps". Numerics at the golden mean and lambda = 2. (The journal version was not checked.)
4. K. Tao, *Non-perturbative positive Lyapunov exponent of Schroedinger equations and its applications to skew-shift mapping*, J. Differential Equations 266 (2019), 3559-3579, arXiv:1712.07900, Introduction: "Bourgain conjectured in [B] that [...] There are no gaps in the spectrum." (Refereed.)
5. Bourgain's book (Ann. of Math. Studies 158, 2005, Chapter 15) is the original source. I did not have access to it and quote it only through 1 to 4.
6. Known positive results: at large coupling the spectrum contains large intervals (sources 2 and 4). They are not in conflict with Theorem 1. For generic continuous sampling functions on T^2 the spectrum is a Cantor set (A. Avila, J. Bochi, D. Damanik, Duke Math. J. 146 (2009), 253-280, as quoted in sources 1 and 2); this does not concern a potential of the form g(omega_2).

7. H. Krueger, *Asymptotic of gaps at small coupling and applications to the skew-shift Schroedinger operator*, Discrete Contin. Dyn. Syst. Supplement 2011, 874-880 (open access, read completely): for alpha = 2a/p, p prime, and y = b/p the potential is p-periodic; the gaps near 2 cos(pi l/p) are computed to first order for lambda -> 0 (with the same Gauss sums), they are open for x in a set of measure >= 1/10. These are gaps for special phases at a rational frequency, not gaps of the union over all phases; the application there is to Lyapunov exponents for alpha near 2a/p, and gaps for irrational alpha are not claimed. This is the closest earlier work that I found.

Literature search (22 December 2026, web and arXiv): no proof and no announcement of a gap for the skew-shift cosine model found. The most recent paper found on the question, arXiv:2408.12724 (Lett. Math. Phys. 2025), proves the absence of gaps for a related CMV model and calls the absence of gaps for skew-shift models a conjecture. New here, as far as I know: Theorem 1 and Corollary 2. The tools (stationary phase regions, quadratic Gauss sums, gluing of local resolvents) are standard.

## 8. What this does and does not settle

* **Settled (if the audit confirms the proof):** the statement "for every lambda > 0 the spectrum of the skew-shift model with potential lambda cos is an interval" is false for almost every frequency, for an open dense set of frequencies and for every sufficiently small frequency. The gaps occur at special small couplings.
* **Not settled:** whether the spectrum is an interval for a fixed coupling, for all large couplings, or for frequencies with small partial quotients (golden mean); for how many lambda gaps occur; whether there can be infinitely many gaps. eta_0 is not explicit. Nothing is said about positivity of the Lyapunov exponent or about localization (P185).
* The proof depends on a computer calculation (Lemma 1) with python-flint/Arb. It should be repeated with independent code.

Files: `proof/` contains the verified computation (`verify_lemma1.py`, output), a small test of the counting function (`t0.py`) and the lattice check. `exploration/` contains the floating point search that led to the result; nothing in it is used in the proof.
