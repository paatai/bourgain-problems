# P032: does U* have the Grothendieck property? Working note

22 December 2026. Working note of one constructor worker. "Proved" below means proved in this
note, with the external inputs named. Text marked "heuristic" or "sketch" is not proved.
AI-generated, not refereed. The theorems are in CONSTRUCTOR.md and CONSTRUCTOR-2.md; this note keeps the reasons, corrections and open points.

## 0. The question

U = functions f in the disc algebra with uniformly convergent Taylor series, with norm
||f||_U = sup_n ||S_n f||_infty, S_n f = sum_{k<=n} f^(k) z^k.

Bourgain, ICM 1983 (Proc. Int. Congr. Math. Warszawa), p. 945: "Let us say that X has the Grothendieck
property (GP) provided B(X, l^2) = Pi_1(X, l^2)." P. 948: "It is not known whether or not U* has the
Grothendieck property. The results stated above indicate a restriction in extending the methods of disc
algebra to the space U."

So the question is whether U* is a GT space in the sense of Pisier.

Notation. K = N* x T with N* = {0,1,2,...} u {infinity}, S_infinity f = f, and Jf(n,zeta) = S_n f(zeta).
J: U -> C(K) is isometric. pi_p = p-summing norm. m = normalized Lebesgue measure on T. A Banach space X is
called GT* (Kislyakov, Algebra i Analiz 7:1 (1995), section 1) if every bounded T: X -> L^1 is 2-summing;
by a closed graph argument then pi_2(T) <= C ||T||.

## 1. Exact form of the question (proved)

**Lemma 1.** For a Banach space X the following are equivalent.
(i) X* has (GP): pi_1(v) <= C ||v|| for all v: X* -> l^2.
(ii) X is GT*: pi_2(T) <= C' ||T|| for all T: X -> L^1.
Moreover (i) with C gives (ii) with C' = C, and (ii) with C' gives (i) with C = K_G C'.

*Proof.* (i) => (ii). Let T: X -> l^1_n. Since pi_2(T) = sup pi_2(Tu) over u: l^2_m -> X with ||u|| <= 1, fix
such a u and put R = u*T*: l^infty_n -> l^2_m. Then pi_1(R) <= pi_1(u*)||T|| <= C||T||. By Pietsch
there is a probability measure mu on {1..n} with ||Rx|| <= pi_1(R) int |x| dmu, so R = B j with
j: l^infty_n -> L^1(mu) the canonical map and ||B|| <= pi_1(R). Then Tu = R* = j* B*, where
j*: L^infty(mu) -> l^1_n, g -> g mu, satisfies sum_k ||g_k mu||_1^2 <= int sum_k |g_k|^2 dmu, i.e.
pi_2(j*) <= 1. So pi_2(Tu) <= C||T||. For T: X -> L^1(nu) compose with conditional expectations onto finite
algebras and pass to the limit in the finite inequalities defining pi_2.

(ii) => (i). Let first v = u*, u: l^2_m -> X. Let x_1*,...,x_N* in X* with sup_{||x||<=1} sum |x_i*(x)| <= 1,
and w: X -> l^1_N, w x = (x_i*(x)), so ||w|| <= 1. Choose unit vectors h_i with ||u* x_i*|| = x_i*(u h_i) and
B: l^1_N -> l^2_m, B e_i = h_i. Then sum ||u* x_i*|| = tr(B w u) <= pi_2(B) pi_2(wu), because a product of
two 2-summing maps l^2 -> l^1 -> l^2 factors as (bounded)(Hilbert-Schmidt)(Hilbert-Schmidt) by two Pietsch
factorizations. Now pi_2(B) <= pi_1(B) <= K_G by Grothendieck's theorem, and pi_2(wu) <= C'||u||. So
pi_1(u*) <= K_G C' ||u||. A general v: X* -> l^2_m agrees on given x_1*,...,x_N* with some u*, ||u|| <= (1+eps)||v||,
by the principle of local reflexivity; and v: X* -> l^2 is the limit of P_m v. QED

So P032 asks exactly: **is every bounded operator U -> L^1 2-summing?**

*Remark 1 (target l^2).* l^2 embeds isometrically in L^1, so a positive answer implies that every bounded
U -> l^2 is 2-summing. For a general Banach space this last property is strictly weaker than GT*: X = L^1 has it, by
Grothendieck's theorem, but the identity of L^1 is not 2-summing. So a counterexample may be looked for among
operators into l^2, but a positive proof has to treat operators into L^1.

*Remark 2 (p-summing for p > 2 is not weaker).* If Y has cotype 2 then Pi_p(X,Y) = Pi_2(X,Y) for 2 < p < infinity
with equivalence of norms (Maurey; read in Kislyakov's survey, Algebra i Analiz 3:4 (1991), Cor. 1.2.4). So
"every operator U -> l^2 is p-summing for every p > 2" is equivalent to "every operator U -> l^2 is 2-summing".

*Remark 3 (cotype 2; corrected 22 Dec, 12:20 UTC).* P032 is EQUIVALENT to the statement "U* is GT and has cotype 2". Reason: U
contains uniformly complemented copies of (U+...+U)_infinity (lemma of the literature helper, lit/refs/X2/notes/c2.md, entry P032;
checked and written out in CONSTRUCTOR-2.md), and then the argument of Figiel and Pisier (Bourgain, Acta Math. 152, Prop. 2.9) gives
cotype 2 of U* from the Grothendieck property. An earlier version of this remark left this open. So a proof that U* fails cotype 2 would
answer P032 negatively. Kislyakov (1995, 1.2) quotes from Pisier's book: X is GT* and X* has cotype 2 if and only if every finite rank
operator from the span Rad of the Rademacher functions in L^1 to X extends to L^1 with a uniform norm bound. (Not used in the proofs.)

**Lemma 2 (logarithmic losses are harmless).** Let Y have cotype 2, q > 2, 0 <= theta < 1, beta >= 0. If for all
finite rank T: X -> Y

  pi_q(T) <= C pi_2(T)^theta ||T||^{1-theta} (1 + log(pi_2(T)/||T||))^beta,

then pi_2(T) <= C' ||T|| for all finite rank T: X -> Y, with C' = C'(C, q, theta, beta, Y).

*Proof.* pi_2(T) <= c pi_q(T) by Maurey's theorem. With r = pi_2(T)/||T|| >= 1, r^{1-theta} <= cC (1+log r)^beta,
which bounds r. (pi_2(T) is finite because T has finite rank.) QED

For X = U finite rank operators suffice: T S_N -> T pointwise on U and ||S_N: U -> U|| <= 1.

**Lemma 3 (Gaussian K-functional criterion).** Let X be a closed subspace of C(K), K compact. For a probability
measure mu on K, x in X and s >= 1 put K_mu(s; x) = inf{ ||y||_infty + s ||x-y||_{L^2(mu)} : y in X }. Suppose there is
phi: [1,inf) -> [1,inf) with phi(s)/s -> 0 as s -> inf such that

  ( E K_mu(s; G)^2 )^{1/2} <= phi(s)    for all mu, all s >= 1

and all Gaussian sums G = sum_j g_j x_j (finite, x_j in X) with sum_j |x_j(k)|^2 <= 1 for all k in K. Then for every
cotype 2 space Y there is C(Y) with pi_2(T) <= C(Y)||T|| for all finite rank T: X -> Y.

*Proof.* Let mu be a Pietsch measure for T: ||Tx|| <= pi_2(T)||x||_{L^2(mu)}. With s = pi_2(T)/||T|| we get
||Tx|| <= ||T|| K_mu(s; x). If (x_j) has weak 2-norm <= 1, i.e. sum|x_j(k)|^2 <= 1 on K, then
(sum ||Tx_j||^2)^{1/2} <= C_2(Y) (E||TG||^2)^{1/2} <= C_2(Y) ||T|| phi(s). So s <= C_2(Y) phi(s), and s is bounded. QED

So truncating Gaussian processes at height about sqrt(log s), with any error o(s^{-1}) in L^2(mu), is enough. In
particular K-closedness of (X_2(nu), X) in (L^2(nu), C(K)) for some majorant nu >= mu of comparable mass is more than
enough. Pointwise truncation x 1_{|x|<=t} works for X = C(K); for a subspace X the problem is to return to X.

## 2. A case that holds: Pietsch measures with a spread marginal on the circle

Tools used, all from the literature:

- (KX) Kislyakov-Xu, Algebra i Analiz 8:4 (1996), Proposition 4, p. 94. Let R_n f = sum_{k>=n} f^(k) z^k, J_R f = (R_n f)_{n>=0} and
  U^infty = {f : sup_n ||R_n f||_infty < infinity}. For 1 < r < infinity the couple (J_R(H^r), J_R(U^infty)) is K-closed in
  (L^r(T; l^infty), L^infty(T; l^infty)): if J_R x = F_0 + F_1 with F_0 in L^infty(l^infty), F_1 in L^r(l^infty), then x = y + z with
  ||J_R y||_{L^infty(l^infty)} <= C_0 ||F_0|| and ||J_R z||_{L^r(l^infty)} <= C_0 ||F_1||. (Their definition of K-closedness, p. 76, is this one.
  Their proof is a sketch: "remaining details left to the reader".)
- (CH) Carleson-Hunt: x^# := sup_n |R_n x| satisfies ||x^#||_q <= C_q ||x||_q for x in H^q, 1 < q < infinity (Kislyakov-Xu, p. 94: "by the
  Carleson-Hunt theorem J is an isomorphic embedding of H^p(T) into L^p(l^infty; T) for 1 < p < infinity").
- (M) Maurey: pi_2(S) <= c(q,Y) pi_q(S) for S into a cotype 2 space Y, 2 < q < infinity (Kislyakov 1991, Cor. 1.2.4).

**Theorem 1.** Let Y have cotype 2, let T: U -> Y be 2-summing, and let mu be a probability measure on K = N* x T with
||Tx|| <= pi_2(T) (int |Jx|^2 dmu)^{1/2} for x in U. Suppose that the image of mu under (n,zeta) -> zeta has a density
w in L^p(T), 1 < p <= infinity. Then for every eps > 0

  pi_2(T) <= C ||w||_p^eps ||T||,    C = C(p, eps, Y).

*Proof.* Put r = 2p' in [2, infinity) and let x* = sup_{n in N*} |S_n x|. For x in U,
int |Jx|^2 dmu <= int (x*)^2 w dm <= ||w||_p ||x*||_r^2 <= C ||w||_p ||x||_r^2 by (CH). So ||Tx|| <= D ||x||_r with
D = C pi_2(T) ||w||_p^{1/2}. Let sigma_N be the N-th Fejer mean and T_N = T sigma_N, defined on H^1. For g with bounded partial
sums, sigma_N g is a polynomial with ||sigma_N g||_U <= sup_n ||S_n g||_infty (sigma_N commutes with S_n), so
||T_N g|| <= ||T|| sup_n ||S_n g||_infty. Also ||T_N g|| <= D ||sigma_N g||_r <= D ||g||_r for g in H^r.

Fix q > r and let x_1,...,x_M in U have weak q-norm <= 1. Evaluating at the points (infinity, zeta) gives sum_i |x_i(zeta)|^q <= 1
on T, hence sum_i a_i <= C_q^q with a_i = ||x_i^#||_q^q, by (CH). For t_i > 0 split J_R x_i = 1_{x_i^# <= t_i} J_R x_i + 1_{x_i^# > t_i} J_R x_i
and apply (KX) with exponent r: x_i = y_i + z_i, sup_n ||R_n y_i||_infty <= C_0 t_i, so sup_n ||S_n y_i||_infty <= 2 C_0 t_i, and
||z_i||_r <= C_0 ||x_i^# 1_{x_i^# > t_i}||_r <= C_0 t_i^{1-q/r} a_i^{1/r}. Therefore

  ||T_N x_i|| <= 2 C_0 ||T|| t_i + C_0 D t_i^{1-q/r} a_i^{1/r}.

With t_i = (D/||T||)^{r/q} a_i^{1/q} the right side is 3 C_0 ||T||^{1-r/q} D^{r/q} a_i^{1/q}. Summing q-th powers,
pi_q(T_N) <= 3 C_0 C_q ||T||^{1-r/q} D^{r/q}, and by (M) pi_2(T_N) <= C ||T||^{1-r/q} (pi_2(T) ||w||_p^{1/2})^{r/q}.
For x in U the set {S_n x : n in N*} is compact in C(T), so sigma_N x -> x in U, T_N x -> Tx, and the same bound holds for
pi_2(T). Since pi_2(T) is finite, pi_2(T)^{1-r/q} <= C ||T||^{1-r/q} ||w||_p^{r/(2q)}, i.e. pi_2(T) <= C ||w||_p^{r/(2(q-r))} ||T||.
Let q -> infinity. QED

**Corollary 2 (rotation-invariant operators).** Let Y have cotype 2 and let T: U -> Y be bounded with ||T(f_eta)|| = ||Tf|| for all f in U,
eta in T, where f_eta(z) = f(eta z). Then ||Tf|| <= C(Y) ||T|| ||f||_{L^2(T)} for f in U. In particular T is 2-summing and
pi_2(T) <= C(Y) ||T||.

*Proof.* T_N = T sigma_N has finite rank, ||T_N|| <= ||T||, and it is rotation-invariant because sigma_N commutes with rotations. Let mu be a Pietsch
measure for T_N on K (it exists on K because the evaluations at points of K are norming for U). Rotations are isometries of U, so for each eta the rotated
measure is again a Pietsch measure for T_N with the same constant, and so is the average mu-bar over eta. Its image on T is m, i.e. w = 1. By
Theorem 1, pi_2(T_N) <= C ||T||. Moreover ||T_N f||^2 <= pi_2(T_N)^2 int |Jf|^2 dmu-bar = pi_2(T_N)^2 int ||S_n f||_2^2 dmu <= C^2 ||T||^2 ||f||_2^2.
Let N -> infinity. QED

**Corollary 3 (multipliers).** Let 1 <= p <= 2 and let (lambda_k)_{k>=0} be a sequence such that f -> sum_k lambda_k f^(k) z^k maps U into L^p(T). Then
it maps H^2 into L^p(T). So the multipliers from U to L^p, from the disc algebra to L^p, and from H^2 to L^p are the same. The same holds
with L^p(T) replaced by any Banach space of cotype 2 that is continuously embedded in the distributions on T and has a rotation-invariant norm.

*Proof.* By the closed graph theorem the map is bounded; it commutes with rotations, L^p has cotype 2, so Corollary 2 applies. The inclusions
(H^2, L^p) into (A, L^p) into (U, L^p) are trivial. (For A the statement follows from Bourgain's theorem on operators from the disc algebra.) QED

**Corollary 4 (averages over rotations, for every operator).** Let Y have cotype 2 and let T: U -> Y be bounded. Then for f in U

  ( int_T ||T(f_eta)||^2 dm(eta) )^{1/2} <= C(Y) ||T|| ||f||_{L^2(T)}.

*Proof.* For f in U the map eta -> f_eta is continuous from T to U (clear for polynomials, which are dense in U because sigma_N f -> f in U, and rotations
are isometries). So T~f(eta) = T(f_eta) defines an operator T~: U -> C(T;Y) into L^2(T;Y) with ||T~|| <= ||T|| and ||T~(f_xi)|| = ||T~f||. The space
L^2(T;Y) has cotype 2 with a constant depending only on that of Y. Apply Corollary 2 to T~. QED

So for given f the bound ||T(f_eta)|| <= C ||T|| ||f||_2 holds for most eta. P032 asks for a bound by a Pietsch measure for all f simultaneously.
(For Hilbert space Y the Corollary is elementary: int |T(f_eta)|^2 dm = sum_k |f^(k)|^2 |T z^k|^2 and |T z^k| <= ||T||.)

*Remark.* Corollary 2 is false without cotype 2: for q > 2 the inclusion U -> L^q(T) is rotation-invariant and bounded, but not bounded on H^2.

## 3. What Theorem 1 leaves open

(Corrected 22 Dec, 12:20 UTC: an earlier version of this section described Kislyakov's method wrongly.)

By Theorem 1, a sequence of operators T_i: U -> Y (Y fixed, of cotype 2) with rho_i = pi_2(T_i)/||T_i|| -> infinity must have Pietsch
measures whose circle marginals w_i are singular or have ||w_i||_p -> infinity for every p > 1; by the stronger form in Section 5 even
||w_i||_p >= exp(c_p rho_i). So the open core of P032 is the case of Pietsch measures that concentrate, in the extreme case at one point
of the circle.

For the disc algebra A, Kislyakov (survey 1991, Section 1.4) treats every Pietsch density a >= 0 as follows. By Lemma 1.4.1 there is a
majorant B >= a with int B <= 8 int a and |H(B^{1/2})| <= 2 B^{1/2} (H = Hilbert transform; B = b^2, b = sum 2^{-n} b_n, b_0 = (a + int a)^{1/2},
b_{n+1} = |H b_n|). An element f is truncated by multiplication, f -> fG, with an analytic function G built from B^{1/2} and f. This stays in
A because A is an algebra. For U the second point fails: for analytic G, S_n(xG) = G S_n x - R_{n+1}(G S_n x), and the last term is not
controlled by sup_n |S_n x|. A weighted version of our argument with A_p weights gives nothing new: a majorant W that is an A_infinity
weight with a fixed constant and mass M satisfies ||W||_{1+delta} <= C M by the reverse Hoelder inequality, so Theorem 1 covers it already.

Heuristic remark on coordinate dependent weights: after smoothing, T sigma_N is dominated by densities a_n = K_N * mu_n on N* x T of total
mass 1. It would suffice to find B_n >= a_n with sum_n int B_n <= C and, for all x, a decomposition x = y + z with sup_n |S_n y| <= Ct and
sum_n int |S_n z|^2 B_n <= C t^{2-q} sum_n int |S_n x|^q B_n. A direct Calderon-Zygmund argument needs to compensate the mass m_n of the bad
part of coordinate n on an arc I inside the same coordinate, at the cost |m_n|^2 / B_n(I); this forces B_n(I) >= c B_0(I) for all n, which
is impossible with finite total mass. So a new idea is needed.

## 4. General unitary constraints: a negative model (proved)

U is the space of f in C(T) such that all the "coordinates" S_n f(zeta) are bounded, i.e. a subspace cut out of a space C(K). One may ask
whether spaces cut out by boundedness of the coordinates in two orthonormal bases are always GT*. They are not, uniformly.

**Proposition B.** There is c > 0 such that for every L >= 2 there is a unitary L x L matrix W for which the space
X_W = (C^L, max(||Y||_infty, ||WY||_infty)) has an operator Q: X_W -> l^2 with pi_2(Q) >= c (log L)^{1/2} ||Q||. (Up to constants this is the largest
possible, since X_W embeds isometrically in l^infty_{2L}.)

*Proof.* Choose unit vectors v_1,...,v_m in C^n, m = ceil(e^{Cn}), such that max_i |<x,v_i>| >= |x|/2 and
sum_i |<x,v_i>|^2 <= (2m/n)|x|^2 for all x in C^n; independent uniform random vectors on the sphere have both properties with positive
probability when C is large. Let V x = (<x,v_i>)_i, X_0 = V(C^n), so |x|/2 <= ||Vx||_infty <= |x|, and let P_0 be the orthogonal
projection of C^m onto X_0. Let L = m^2, index C^L by {1..m} x {1..m}, write (y x 1)_{(i,j)} = y_i and (EY)_i = (1/m) sum_j Y_{(i,j)}.
Let b_1,...,b_{m-n} and a_1,...,a_n be orthonormal bases of X_0^perp and X_0. The vectors m^{-1/2} b_k x 1, m^{-1/2} a_l x 1 are orthonormal in
C^L. Let W map m^{-1/2} b_k x 1 to e_k (k <= m-n) and m^{-1/2} a_l x 1 to M^{-1/2} 1_{B_l}, where B_1,...,B_n are disjoint subsets of
{m-n+1,...,L} of size M = floor((L-m+n)/n), and extend W to a unitary.

(a) For x in C^n put jx = (Vx) x 1. If Vx = sum_l c_l a_l then ||W jx||_infty = (m/M)^{1/2} max|c_l| <= (m/M)^{1/2} |Vx|_2
<= (2m^2/(nM))^{1/2} |x| <= 4|x| for m large. So |x|/2 <= ||jx|| <= 4|x|.
(b) Let ||Y|| <= 1 and y = EY, so ||y||_infty <= 1. For k <= m-n, |<y,b_k>| = m^{-1/2} |<WY, e_k>| <= m^{-1/2}, so
|(I-P_0)y|_2 <= 1 and ||P_0 y||_infty <= 2. Put QY = V^{-1} P_0 EY. Then |QY| <= 2 ||P_0 EY||_infty <= 4, and Q j x = x.
So the identity of l^2_n is Q j with ||Q|| <= 4, ||j|| <= 4, whence sqrt(n) = pi_2(id) <= 4 pi_2(Q). For general L take
W + I on C^{m^2} + C^{L-m^2} with m^2 <= L < (m+1)^2. QED

So a proof that U is GT* must use the special structure of the Fourier matrix. On the other hand, for a random unitary W, X_W* is a quotient of
l^1_{2L} by the graph {(-W^T b, b)}, on which the l^1 norm is comparable to the normalized l^2 norm (Kashin); quotients of L^1
by such Hilbertian subspaces are GT with uniform constants (Kislyakov, Pisier). (Remark only; I did not check a source for the uniform version.)

**Problem A.** For a finite abelian group Omega with normalized Haar measure and 1 <= tau <= |Omega|^{1/2} let
Z_tau(Omega) = {Y : |Y| <= 1, |Y^| <= 1/tau}. Are the spaces Z_tau(Omega) GT* with constants independent of Omega and tau?

This is the DFT instance of Section 4. The connection with U is heuristic only: near a point of the circle, write a function as a sum of pieces F_j on
the shells |theta| ~ 2^-j; the contribution of F_j to S_n f(0) depends on n at scale 2^j and is given by Fourier coefficients of a bounded function
on the shell; if tau pieces carry copies of one function g then the constraint |S_n f(0)| <= 1 becomes |g^| <= 1/tau. I have not proved any transfer from
Problem A to U, in either direction. In particular the norm of U also controls the partial sums at the other points of each shell.

*Remark (no bounded-complexity counterexample).* As |Omega| -> infinity with tau -> infinity, functions |Y| <= 1 with sup|Y^| <= 1/tau -> 0 converge
(in an ultraproduct) to functions whose conditional expectation on the Kronecker factor vanishes; this kernel is complemented in L^infty and is
GT*. So a counterexample to Problem A must use configurations whose number of significant Fourier coefficients grows with |Omega|.

## 5. Comparison with the blind reconstruction (BLIND.md)

I read BLIND.md line by line (22 Dec, before 12:20 UTC). All steps are correct, including Section 9.

(a) Its main step, Proposition 3, is stronger than Theorem A of CONSTRUCTOR.md. For every Banach space Y and 1 < s < q < infinity: if ||Sf|| <=
beta ||f||_s for polynomials, then ||Sf|| <= C(s,q) ||S||^{1-s/q} beta^{s/q} ||f||_{L^q} for all f in U. In particular S is q-summing with the same
bound, because the inclusion U -> L^q(T) is q-summing with constant 1. The proof uses duality: y*(Sf) = int f conj(Phi) dm, Phi = sum_n P_n nu_n
with sum ||nu_n|| <= ||S||, Vinogradov's weak type (1,1) bound for Phi (proved there from the L^2 case of Carleson's theorem by a
Calderon-Zygmund decomposition), the bound ||Phi||_{s'} <= C beta, and Marcinkiewicz interpolation. No K-closedness is needed.
(b) Section 9, Remark 1 is correct: under the hypotheses of Theorem 1, pi_2(S) <= C(p,Y) (1 + log ||w||_p)^{3/2} ||S||. I checked the
constants: D <= 2 C_2(Y) B A_s q^{3/2} for q >= 2s, and q = 2s(1 + log ||w||_p) gives the factor.
(c) Section 9, Remark 2 is correct and gives the first power: pi_2(S) <= C(p,Y) (1 + log ||w||_p) ||S||. It estimates ||Phi||_1 <= s B ||S||
(1 + log^+(A_s beta/(B||S||))) and then uses Bourgain's theorem for the disc algebra (Kislyakov 1991, Theorem 1.4.5: every operator from A to a
cotype 2 space is 2-summing; the constant is uniform for fixed Y by the closed graph theorem).
(d) Stronger corollary. For a sequence S_i with rho_i = pi_2(S_i)/||S_i|| -> infinity and marginal densities w_i:
||w_i||_p >= exp(c(p,Y) rho_i) for every p > 1, instead of "faster than every power of rho_i". For operators on polynomials of degree at most N, where
rho <= C(Y)(log(N+2))^{1/2}, this says: if log ||w||_p = o((log N)^{1/2}), then rho = o((log N)^{1/2}).
(e) Suggestion for version 2 of CONSTRUCTOR.md: prove Theorem A in the form of (a) with the blind proof, credit it, state Theorem 1 with
(1 + log ||w||_p)^{3/2} (self-contained) and mention the first power with the reference for the disc algebra; keep Lemmas A and B at most as a
remark on Kislyakov-Xu.

