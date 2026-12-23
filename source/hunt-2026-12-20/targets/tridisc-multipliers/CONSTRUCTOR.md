# CONSTRUCTOR, P046 (l^1-multipliers of A(D^3), 3-fold Riesz projection)

Verdict: **PARTIAL-CLAIM** (22 December 2026). Questions (a) and (b) themselves are NOT settled.
AI-generated, unrefereed. Version 3. Theorems A, B and Corollary C were audited (AUDIT.md: VALID WITH MINOR FIXES) and reconstructed
blindly; the auditor's fixes (AUDIT.md, Section 7) are included. Theorem E, Corollaries F, G, H, Proposition D and (R1)-(R4) of Section 8
were added on 22 December 2026 between 11:50 and 12:20 UTC, the CONDITIONAL remark (R5) later on the same day (before 13:40 UTC). None of these
additions has been audited.

**What is known and what is added.**
- Proposition 3 and Corollary 4 of Bourgain's paper (the case of two variables) are theorems of S. V. Kislyakov: Trudy Mat. Inst.
  Steklov. 155 (1981), 77-94, Theorems 4 and 5 and Lemma 4, pp. 87-90 (Bourgain says so on p. 282). Bourgain gave another proof
  (Trans. AMS 286 (1984), Section 4; Asterisque 131 (1985)).
- For every n, Kislyakov 1981, Theorem 6, p. 92: if sum |a_k| |hat f(k)| <= K ||f||_inf on C_A(T^n), then
  ( sum_{max k_i <= N} |a_k|^2 )^{1/2} <= C K (n log(Nn))^{1/2}. This is the strongest general bound that I know for n >= 3.
- J. J. F. Fournier, Studia Math. 64 (1979): square summability on chains (Corollary 2, p. 37), on proper cones, i.e. where ALL
  coordinates are comparable (Theorem 5, p. 40), and on translated chains of dyadic boxes, with a constant that does not depend on
  the chain (Theorem 6, p. 42). About (1 + log(1/c)) log N such chains cover the set Lambda_c below in [0,N]^3, so Theorem B with an
  additional factor log N was known.
- Lemma 2 below is Corollary 4.2 of Bourgain, Trans. AMS 286 (1984), with Omega = T^2. Theorem A is an application of it, and
  Theorem B follows from Theorem A by Bourgain's own argument. What Theorems A and B add is the removal of the factor log N on
  Lambda_c, nothing else. Theorem E and Corollary F use the same Lemma 2 with a different multiplier; what they add is a uniform
  constant on every dyadic slab and, for n = 3, Kislyakov's bound with min(n) <= N instead of max(n) <= N. Proposition D uses a different
  argument (Hahn-Banach duality with representing measures and one multiplicative analytic correction). The nearest related work is Kislyakov, Oper. Theory Adv. Appl. 113 (2000), 135-149 (not accessible to me; known to me only
  through the audit) and D. S. Anisimov, S. V. Kislyakov, St. Petersburg Math. J. 16 (2005), Sections 0.3-0.4 (read).

Notation as in NOTE.md: T = R/2piZ, m = normalized Haar measure on T^d, e_n(x) = e^{i n.x}, R_k = Riesz projection
(n_k >= 0) in the k-th variable, K = R_1 R_2 R_3 on T^3, ||f||_{1,inf} = sup_{s>0} s m(|f| > s). M(A(D^3), l^1) = the set of
systems lambda = (lambda_n)_{n in Z_+^3}, lambda_n >= 0, with ||lambda||_M = sup{ sum lambda_n |hat f(n)| : f in A(D^3), ||f||_inf <= 1 } < infinity.

For 0 < c <= 1 put

    Lambda_c = { n in Z_+^3 : there are i != j with n_i >= 1, n_j >= 1 and c <= n_i/n_j <= 1/c }.

So in Lambda_c two of the three coordinates are comparable, and the third coordinate is arbitrary (it can be 0, or much smaller,
or much larger, or oscillate between these).

## 1. Statements

**Theorem A.** Let 0 < c <= 1, 1 < p < q < infinity, 1/p = theta + (1-theta)/q. There is C = C(p,q,c) such that for every
alpha in L^q(T^3) for which K[alpha] has its spectrum in Lambda_c,

    ||K[alpha]||_p <= C ||alpha||_1^theta ||K[alpha]||_q^{1-theta}.

**Theorem B.** Let 0 < c <= 1. There is C = C(c) such that for every lambda in M(A(D^3), l^1)

    sum_{n in Lambda_c} lambda_n^2 <= C ||lambda||_M^2.

**Corollary C (reduction of question (a)).** For 0 < c <= 1 let Sigma_c be the set of n in Z_+^3 with all n_i >= 1 and with
n_i/n_j < c or n_i/n_j > 1/c for all i != j. If, for one value of c, every lambda in M(A(D^3), l^1) is square summable on Sigma_c,
then M(A(D^3), l^1) is contained in l^2(Z_+^3), i.e. the answer to (a) is yes.

The hypothesis of Theorem A is on K[alpha], not on alpha: alpha is arbitrary outside Z_+^3. The constants C(p,q,c) and C(c) depend on c,
and the proof gives no bound that is uniform in c. This cannot be avoided cheaply: the union of the sets Lambda_c, c > 0, contains every
n with two positive coordinates, so Theorem B with a constant independent of c is equivalent to a positive answer to (a).

**Added in version 3 (22 December 2026, 11:50-12:20 UTC, not yet audited).** For i in {1,2,3} and an integer B >= 0 let

    U_B^(i) = { n in Z_+^3 : 2^B <= n_i < 2^{B+1} }        (a dyadic slab: one coordinate in one dyadic block, the two others free).

**Theorem E (dyadic slabs, uniform constants).** (i) Let 1 < p < q < infinity, 1/p = theta + (1-theta)/q. There is C = C(p,q) such that
for every i, every B >= 0 and every alpha in L^q(T^3) for which K[alpha] has its spectrum in U_B^(i),

    ||K[alpha]||_p <= C ||alpha||_1^theta ||K[alpha]||_q^{1-theta}.

(ii) There is an absolute constant C such that for every lambda in M(A(D^3), l^1), every i and every B >= 0

    sum_{n in U_B^(i)} lambda_n^2 <= C ||lambda||_M^2.

**Corollary F.** There are an absolute constant C and, for every eps > 0, a constant C_eps such that for every lambda in M(A(D^3), l^1)

    (i)  sum_{min(n_1,n_2,n_3) <= N} lambda_n^2 <= C log(N+2) ||lambda||_M^2                      for every N >= 1,
    (ii) sum_{n in Z_+^3} lambda_n^2 (1 + log(1 + min(n_1,n_2,n_3)))^{-1-eps} <= C_eps ||lambda||_M^2.

For n = 3, (i) is Kislyakov's Theorem 6 (1981) with the condition max(n_1,n_2,n_3) <= N replaced by the weaker condition
min(n_1,n_2,n_3) <= N. The growth rate log N is the same.

**Corollary G (second reduction of (a)).** Let ||mu||_M be the norm of mu >= 0 as an l^1-multiplier of A(D^3) (possibly +infinity), and
write U_B = U_B^(2). The answer to (a) is yes if and only if there is a constant C with

    sum_{B >= 0} ||lambda 1_{U_B}||_M^2 <= C ||lambda||_M^2      for every lambda in M(A(D^3), l^1),

i.e. if and only if the multiplier norm satisfies an l^2-inequality for the dyadic slabs of ONE coordinate. (Any coordinate can be used.)

**Corollary H (monomial substitutions).** Let 1 <= d' <= 3 and let A be a 3 x d' matrix with entries in Z_+ and rank d'. For
lambda in M(A(D^3), l^1), the system (lambda_{Am})_{m in Z_+^{d'}} belongs to M(A(D^{d'}), l^1), with norm <= ||lambda||_M. Hence
(i) if d' = 2, sum_{m in Z_+^2} lambda_{Am}^2 <= C ||lambda||_M^2 with the constant C of the theorem of Kislyakov and Bourgain;
(ii) if d' = 3, for every set S for which Theorem B, Theorem E or Corollary F gives sum_S lambda_n^2 <= C_S ||lambda||_M^2 for all lambda,
also sum_{m in S} lambda_{Am}^2 <= C_S ||lambda||_M^2, with the same constant C_S, for every such A.

For example, for every integer t >= 1 (A maps m to (m_1 + t m_2, m_2, m_3))

    sum { lambda_n^2 : n in Z_+^3, n_1 >= t n_2, (n_1 - t n_2, n_2, n_3) in Lambda_c } <= C(c) ||lambda||_M^2,

uniformly in t; these sets contain points with n_1 >> n_2 >> n_3, e.g. (2^30 + 1, 2^10, 1) with t = 2^20.

**Proposition D (antichains; a criterion).** Let d >= 2 and let Rep_d be the set of the probability measures nu on T^d with
hat nu(n) = 0 for every n in Z_+^d \ {0} (then also hat nu(-n) = 0). Let E be a finite subset of Z_+^d in which no element is <= another one
coordinatewise, and let Gamma(E) be the supremum over nu in Rep_d of the norm of the matrix (hat nu(m-n))_{m,n in E} on l^2(E). Then

    sum_{n in E} lambda_n^2 <= Gamma(E) ||lambda||_M^2      for every lambda in M(A(D^d), l^1).

## 2. Two lemmas

Fix psi in C^infinity((0,infinity)) with 0 <= psi <= 1, psi = 1 on [c, 1/c], psi = 0 outside [c/2, 2/c]. For 1 <= i < j <= 3 let
T_ij be the Fourier multiplier operator on T^3 with symbol

    a_ij(n) = psi(n_i/n_j) if n_i >= 1 and n_j >= 1,      a_ij(n) = 0 otherwise.

**Lemma 1** (a multiplier of the type used by Fournier 1979, (17)-(19), Section 6, for proper cones)**.** Let {i,j,k} = {1,2,3}, i < j.
(i) T_ij is bounded on L^q(T^3), 1 < q < infinity.
(ii) ||T_ij alpha||_{1,inf} <= C ||alpha||_1 for alpha in L^q(T^3), q > 1, with C = C(c).
(iii) T_ij K = R_k T_ij.

*Proof.* The function Psi(xi) = psi(xi_1/xi_2) for xi_1, xi_2 > 0 and Psi(xi) = 0 for the other xi in R^2 \ {0} is C^infinity on
R^2 \ {0} (it vanishes when xi_1/xi_2 is outside [c/2, 2/c], hence in a neighbourhood of each boundary ray of the quadrant), and it
is homogeneous of degree 0. Hence |d^gamma Psi(xi)| <= C_gamma |xi|^{-|gamma|}. Let sigma be the restriction of Psi to
Z^2 \ {0}, sigma(0) = 0. For |gamma| <= 2 the differences of order |gamma| of sigma with steps +-e_1, +-e_2 are
O((1+|n|)^{-|gamma|}): for |n| >= 4 by the mean value theorem, since the points involved and the convex hull of these points stay
at distance >= |n|/2 from 0, and for |n| < 4 trivially, since |sigma| <= 1. This is the hypothesis of the multiplier theorem on the
torus: M. Ruzhansky, J. Wirth, L^p Fourier multipliers on compact Lie groups, Math. Z. 280 (2015), Theorem 2.1 (read in
arXiv:1102.3988v3, p. 5; for T^2 the number kappa there is 2; see also Remark 2.9 there for tori). So the operator with symbol sigma
is of weak type (1,1) and bounded on L^q(T^2), 1 < q < infinity. T_ij is this operator acting in the variables (x_i, x_j) for
almost every fixed x_k. Integrating the L^q bound in x_k gives (i). For (ii),
s m(|T_ij alpha| > s) = int s m_2(|T_ij alpha(., ., x_k)| > s) dx_k <= C int ||alpha(., ., x_k)||_1 dx_k = C ||alpha||_1.
(iii): a_ij(n) != 0 implies n_i, n_j >= 1, so a_ij(n) 1[n in Z_+^3] = a_ij(n) 1[n_k >= 0]. QED

**Lemma 2 (Bourgain, Trans. AMS 286 (1984), Corollary 4.2, with Omega = T^2; one variable: Asterisque 131, Proposition 12).** Let 1 < p < q < infinity, 1/p = theta + (1-theta)/q, k in {1,2,3},
beta in L^q(T^3), g = R_k beta. Then ||g||_p <= C(p,q) ||beta||_{1,inf}^theta ||g||_q^{1-theta}.

*Proof* (Bourgain's, written out for completeness). Take k = 3 and write x = (x', t). Put B = ||beta||_{1,inf} (finite, since beta is in L^1) and G = ||g||_q; we may assume
B, G > 0. Let Lam > 0, to be chosen, and

    u = - log^+ (|beta|/Lam) <= 0.

u is in L^r(T^3) for every r < infinity because beta is in L^q, and

    ||u||_{L^1(T^3)} = int_Lam^inf m(|beta| > s) ds/s <= B int_Lam^inf ds/s^2 = B/Lam.                                    (1)

For almost every x' the function u(x', .) is in L^2(T); let u~(x', .) be its conjugate function (mean zero) and

    tau = exp(u + i u~).

u~ is a measurable function on T^3 (it is obtained from u by a bounded operator on L^2(T^3)). For almost every x', tau(x', .) is the
boundary function of an outer function, so tau(x', .) is in H^inf(T) and |tau| = e^u = min(1, Lam/|beta|).

*Step 1: g = R_k[conj(tau) beta] + R_k[(1 - conj(tau)) g].* Put h = beta - g. For almost every x', h(x', .) is in L^q(T) and has its
spectrum in {n < 0}. For n >= 0, tau(x', .) e_n is in H^inf(T), which is contained in the L^{q'}-closure of span{e_m : m >= 0}, so
int h conj(tau) conj(e_n) dt = 0. Hence R_k[conj(tau) h] = 0, i.e. R_k[conj(tau) beta] = R_k[conj(tau) g], and
g = R_k g = R_k[conj(tau) g] + R_k[(1 - conj(tau)) g].

*Step 2.* |conj(tau) beta| = min(|beta|, Lam), so
||conj(tau) beta||_p^p = p int_0^Lam s^{p-1} m(|beta| > s) ds <= p B int_0^Lam s^{p-2} ds = (p/(p-1)) B Lam^{p-1}.

*Step 3.* Let 1/s = 1/p - 1/q, so 1 < s < infinity. Since Re(u + i u~) <= 0, |1 - tau| <= min(2, |u| + |u~|). By Kolmogorov's weak
type (1,1) inequality for the conjugate function, for almost every x', with v = u(x', .),

    int_T min(2, |v| + |v~|)^s dt = s int_0^2 y^{s-1} m(|v| + |v~| > y) dy <= s int_0^2 y^{s-2} C_0 ||v||_1 dy = C_s ||v||_1.

Integrate in x' and use (1): ||1 - tau||_s^s <= C_s B/Lam. By Hoelder, ||(1 - conj(tau)) g||_p <= (C_s B/Lam)^{1/s} G.

*Step 4.* By steps 1-3 and M. Riesz' theorem, ||g||_p <= C [ B^{1/p} Lam^{1-1/p} + B^{1/s} Lam^{-1/s} G ]. The two terms are equal for
Lam^{1-1/q} = B^{-1/q} G, i.e. Lam = (B^{-1/q} G)^{q'}, and then ||g||_p <= 2 C B^{1/p} (B^{-1/q} G)^{q'/p'}. From
1/p = theta + (1-theta)/q we get 1/p' = (1-theta)/q', i.e. q'/p' = 1 - theta, and 1/p - (1-theta)/q = theta. QED

## 3. Proof of Theorem A

*Step 1 (one pair).* Let {i,j,k} = {1,2,3}, i < j, alpha in L^q(T^3). By Lemma 1 (iii), T_ij K[alpha] = R_k[T_ij alpha]. T_ij alpha is
in L^q(T^3), and ||T_ij alpha||_{1,inf} <= C ||alpha||_1. Lemma 2 with beta = T_ij alpha gives

    ||T_ij K[alpha]||_p <= C(p,q,c) ||alpha||_1^theta ||T_ij K[alpha]||_q^{1-theta}.                                      (2)

This holds for every alpha in L^q(T^3), without any condition on the spectrum.

*Step 2 (the union).* Let g = K[alpha] have its spectrum in Lambda_c, and let I be the identity. For n in Lambda_c at least one of
a_12(n), a_13(n), a_23(n) equals 1, so (I - T_12)(I - T_13)(I - T_23) g = 0, that is

    g = T_12 g + (I - T_12) T_13 g + (I - T_12)(I - T_13) T_23 g.

The operators T_ij commute and are bounded on L^p and on L^q (Lemma 1 (i)). So by (2)

    ||g||_p <= C sum_{i<j} ||T_ij g||_p <= C' ||alpha||_1^theta sum_{i<j} ||T_ij g||_q^{1-theta} <= C'' ||alpha||_1^theta ||g||_q^{1-theta}. QED

## 4. Proof of Theorem B

This is Bourgain's deduction of Corollary 4 from Proposition 3, with the regularization written out. Let lambda be in M(A(D^3), l^1),
L = ||lambda||_M, F a finite subset of Lambda_c, eps in {-1,1}^F.

*Step 1.* The functional f -> sum_{n in F} eps_n lambda_n hat f(n) on A(D^3) (a subspace of C(T^3)) has norm <= L. By the
Hahn-Banach and Riesz theorems there is a complex measure mu on T^3, ||mu|| <= L, with int e_n dmu = eps_n lambda_n 1_F(n) for all
n in Z_+^3. Let nu be the complex conjugate measure: hat nu(n) = conj( int e_n dmu ) = eps_n lambda_n 1_F(n) for n in Z_+^3.

*Step 2.* For 0 < r < 1 let P_r(x) = sum_{n in Z^3} r^{|n_1|+|n_2|+|n_3|} e_n(x) (product Poisson kernel; P_r >= 0, int P_r = 1), and
alpha = nu * P_r. Then alpha is a bounded function, ||alpha||_1 <= L, and
K[alpha] = sum_{n in F} eps_n lambda_n r^{n_1+n_2+n_3} e_n has its spectrum in F, which is contained in Lambda_c. Apply Theorem A with
p = 4/3, q = 2, theta = 1/2 and let r -> 1 (finite sums):

    || sum_{n in F} eps_n lambda_n e_n ||_{4/3} <= C L^{1/2} S^{1/4},     S = sum_{n in F} lambda_n^2.                      (3)

*Step 3.* Average the power 4/3 of (3) over independent random signs. By Fubini and Khintchine's inequality at each point x (the
coefficients lambda_n e_n(x) have moduli lambda_n), the average of || sum eps_n lambda_n e_n ||_{4/3}^{4/3} is at least c_0 S^{2/3}. So
c_1 S^{1/2} <= C L^{1/2} S^{1/4}, i.e. S <= C' L^2. C' does not depend on F. QED

**Proof of Corollary C.** Let lambda be in M(A(D^3), l^1). Z_+^3 is the union of Lambda_c, Sigma_c and the three coordinate
planes. On a coordinate plane, say n_3 = 0: for f in A(D^2), F(x) = f(x_1,x_2) is in A(D^3)
with the same norm and hat F(n_1,n_2,0) = hat f(n_1,n_2), so (lambda_{n_1,n_2,0}) is in M(A(D^2), l^1) and is square summable by
the theorem of Kislyakov and Bourgain for A(D^2). On Lambda_c use Theorem B, on Sigma_c the hypothesis. QED

## 5. Proof of Theorem E and of Corollaries F, G and H

*Theorem E.* By permuting the coordinates we may take i = 2. Fix phi in C^infinity(R), 0 <= phi <= 1, phi = 1 on [1,2], phi = 0 outside
[1/2,4]. For B >= 0 let Phi_B be the multiplier operator on T^3 in the variable x_2 with symbol phi(n_2/2^B), and let S_B = R_3 Phi_B; its
symbol is s_B(n) = phi(n_2/2^B) 1[n_3 >= 0].

(1) *Phi_B is bounded on L^r(T^3), 1 <= r <= infinity, with a norm that does not depend on B.* Its kernel in x_2 is
k_B(y) = sum_{n in Z} phi(n/2^B) e^{iny}. By Poisson's formula k_B(y) = sum_{j in Z} 2^B Phi^(2^B (y + 2 pi j)) with
Phi^(y) = int_R phi(xi) e^{i xi y} d xi, a Schwartz function. So (2 pi)^{-1} int_T |k_B| <= (2 pi)^{-1} ||Phi^||_{L^1(R)} for every B.

(2) *||S_B alpha||_{1,inf} <= C ||alpha||_1 for alpha in L^q(T^3), q > 1, with C independent of B.* Kolmogorov's weak type (1,1)
inequality for R_3, applied on almost every fibre in x_3 and integrated over (x_1,x_2) as in the proof of Lemma 1 (ii), gives
||S_B alpha||_{1,inf} = ||R_3 Phi_B alpha||_{1,inf} <= C ||Phi_B alpha||_1, and (1) with r = 1 finishes. S_B is also bounded on L^q.

(3) *S_B K = R_1 S_B.* s_B(n) != 0 implies n_2 > 2^{B-1} > 0, hence s_B(n) 1[n in Z_+^3] = s_B(n) 1[n_1 >= 0].

(4) Let alpha be in L^q(T^3) with K[alpha] spectrally supported in U_B. Since phi(n_2/2^B) = 1 for 2^B <= n_2 < 2^{B+1}, S_B K[alpha] = K[alpha],
so K[alpha] = R_1[S_B alpha] by (3). Lemma 2 with k = 1 and beta = S_B alpha (which is in L^q), and (2), give
||K[alpha]||_p <= C ||S_B alpha||_{1,inf}^theta ||K[alpha]||_q^{1-theta} <= C' ||alpha||_1^theta ||K[alpha]||_q^{1-theta}. This is (i).

(ii) The proof of Theorem B (Section 4) uses only the inequality of Theorem A for functions K[alpha] with spectrum in a finite subset F of
the set in question. With (i) in place of Theorem A it gives sum_F lambda_n^2 <= C ||lambda||_M^2 for every finite F contained in U_B^(i), with
C independent of F, B and i. QED

*Corollary F.* (i) {n : n_i <= N} is the union of the plane {n_i = 0} and of the slabs U_B^(i), 0 <= B <= log_2 N. On the plane, as in the
proof of Corollary C, (lambda_n) restricted is in M(A(D^2), l^1) with norm <= ||lambda||_M, so its square sum is <= C ||lambda||_M^2
(Kislyakov; Bourgain, Corollary 4). The at most 1 + log_2 N slabs give <= C (1 + log_2 N) ||lambda||_M^2 by Theorem E (ii). Finally
{min n_i <= N} is the union of the three sets {n_i <= N}. (ii) Let w(t) = (1 + log(1+t))^{-1-eps}, a decreasing function. Then
w(min n_i) = max_i w(n_i) <= sum_i w(n_i), and for each i

    sum_n lambda_n^2 w(n_i) <= sum_{n_i = 0} lambda_n^2 + sum_{B>=0} w(2^B) sum_{U_B^(i)} lambda_n^2
                            <= C ||lambda||_M^2 ( 1 + sum_{B>=0} (1 + B log 2)^{-1-eps} ). QED

*Corollary G.* By the closed graph theorem (a) is equivalent to ||lambda||_2 <= C_0 ||lambda||_M for all lambda in M(A(D^3), l^1). For every mu >= 0
we have ||mu||_M <= ||mu||_2 (Cauchy-Schwarz and Parseval). So, if (a) holds, sum_B ||lambda 1_{U_B}||_M^2 <= sum_B sum_{U_B} lambda_n^2
<= ||lambda||_2^2 <= C_0^2 ||lambda||_M^2. Conversely, Theorem E (ii) applied to the multiplier lambda 1_{U_B} (its norm is <= ||lambda||_M)
gives sum_{U_B} lambda_n^2 <= C ||lambda 1_{U_B}||_M^2; add these inequalities and the plane {n_2 = 0} (treated as in Corollary F). QED

*Finite version.* Let E_L be the best constant in sum_{1 <= n_2 < 2^L} lambda_n^2 <= E_L ||lambda||_M^2 and D_L the best constant in
sum_{0 <= B < L} ||lambda 1_{U_B}||_M^2 <= D_L ||lambda||_M^2. Then D_L <= E_L <= C D_L and 1 <= E_L <= C L, and (a) holds if and only if
sup_L E_L < infinity. (The upper bound C L is Theorem E.)

*Remark (d >= 3).* With the symbol prod_{j not in {i,k}} phi(n_j/2^{B_j}) 1[n_k >= 0] the same proof gives uniform constants for the sets
{n in Z_+^d : 2^{B_j} <= n_j < 2^{B_j+1} for all j other than i and k}, i.e. for all sets where all but two coordinates lie in fixed dyadic blocks.

*Corollary H.* Let g be in A(D^{d'}). The transposed matrix defines a continuous homomorphism A^T : T^3 -> T^{d'}, which is onto because
A has rank d'. Put G(x) = g(A^T x). For a polynomial g = sum_m hat g(m) e_m we get G = sum_m hat g(m) e_{Am}, a polynomial with spectrum in
A(Z_+^{d'}), a subset of Z_+^3; since A is injective on Z^{d'}, hat G(Am) = hat g(m) and hat G(n) = 0 for n outside A(Z^{d'}). By approximation
G is in A(D^3) for every g in A(D^{d'}), and ||G||_inf = ||g||_inf because A^T is onto. So
sum_m lambda_{Am} |hat g(m)| = sum_m lambda_{Am} |hat G(Am)| <= ||lambda||_M ||G||_inf = ||lambda||_M ||g||_inf. This is the first claim; (i) and (ii)
follow from the results for A(D^2) and A(D^3) applied to the multiplier (lambda_{Am})_m. QED

## 6. Proof of Proposition D

Let c_n = lambda_n for n in E, S = sum_{n in E} c_n^2; we may assume S > 0. Put F = sum_{n in E} c_n e_n, delta > 0 and
u = (1/2) log(|F|^2 + delta), a continuous real function on T^d.

*Step 1.* For nu in Rep_d, int |F|^2 dnu = sum_{m,n in E} c_m c_n hat nu(n-m) <= Gamma(E) S. By Jensen's inequality (log is concave)
int u dnu <= C_0 := (1/2) log(Gamma(E) S + delta).

*Step 2. For every eps > 0 there is a trigonometric polynomial Q with spectrum in Z_+^d \ {0} and u <= C_0 + eps + Re Q on T^d.*
Let V = { Re Q : Q a trigonometric polynomial with spectrum in Z_+^d \ {0} }, and for w in C_R(T^d) let
p(w) = inf{ s : w <= s + v for some v in V }. p is sublinear; p(w) <= max w, and p(w) >= int w dm, because int v dm = 0 for v in V.
By the Hahn-Banach theorem there is a linear functional ell on C_R(T^d) with ell <= p and ell(u) = p(u). From ell(w) <= max w we get that
ell is positive with ell(1) <= 1, and ell(-1) <= p(-1) <= -1 gives ell(1) = 1. So ell is a probability measure nu. For v in V,
ell(v) <= p(v) <= 0 and ell(-v) <= 0, so int v dnu = 0; with Q = e_n and Q = i e_n we get hat nu(-n) = 0 and hat nu(n) = 0 for
n in Z_+^d \ {0}, i.e. nu is in Rep_d. Hence p(u) = int u dnu <= C_0 by Step 1, which is the claim.

*Step 3.* Let X = e^{-Q}. The series sum (-Q)^k/k! converges uniformly, so X is in A(D^d), and hat X(0) = 1 because every sum of at least one
element of Z_+^d \ {0} is in Z_+^d \ {0}. On T^d we have |F| <= e^u, hence |F X| = |F| e^{-Re Q} <= e^{C_0 + eps} = e^eps (Gamma(E) S + delta)^{1/2}.

*Step 4.* f = F X is in A(D^d). For n in E, hat f(n) = sum_{m in E} c_m hat X(n-m) = c_n, because hat X(k) = 0 unless k is in Z_+^d, and
n - m in Z_+^d with m in E, m != n, would mean m <= n.

*Step 5.* S = sum_{n in E} lambda_n hat f(n) <= ||lambda||_M ||f||_inf <= ||lambda||_M e^eps (Gamma(E) S + delta)^{1/2}. Let eps, delta tend to 0:
S <= ||lambda||_M (Gamma(E) S)^{1/2}, i.e. S <= Gamma(E) ||lambda||_M^2. QED

## 7. Remarks on the generality of Theorems A and B

(1) *Dimension d >= 3.* The proof gives the following. Let E' be a subset of Z_+^{d-1} for which there is a function a on Z^{d-1} with
a = 1 on E' and a = 0 outside Z_+^{d-1} whose multiplier operator is of weak type (1,1) on T^{d-1} and bounded on L^q(T^{d-1}),
1 < q < infinity. Then the conclusions of Theorems A and B hold for E' x Z_+ (the free coordinate can be any of the d coordinates),
and for finite unions of such sets. For E' one can take {n' : n'_i >= 1 and c <= n'_i/n'_j <= 1/c for all i, j}: the symbol
a(n') = prod_{i<j} psi(n'_i/n'_j) on the open orthant, 0 elsewhere, is the restriction of a function that is smooth on R^{d-1} \ {0} and
homogeneous of degree 0. So: in Z_+^d, sets on which all but one of the coordinates are comparable.
(For d = 2, E' = Z_+ and a = 1[n_1 >= 0] give Proposition 3 and Bourgain's proof.)

(2) *What is used about two of the three variables* is only the weak type (1,1) of the localized double projection T_ij and its
boundedness on L^p and L^q. The full double projection R_i R_j is not of weak type (1,1).

## 8. The rate log N: random signs, and what an improvement needs

These remarks are elementary; they explain where the bound log N comes from and why the hard sets resist.

**(R1) Kislyakov's bound is the Salem-Zygmund bound.** Let lambda be supported in [0,N]^3, S = sum lambda_n^2, and let eps_n be independent
random signs, P = sum_n eps_n lambda_n e_n. For fixed x, Re P(x) and Im P(x) are sums of independent symmetric terms with sum of squares
<= S, so Prob(|P(x)| > t) <= 4 exp(-t^2/(4S)). Let G be a grid in T^3 with spacing delta = 1/(3N) in each coordinate, |G| <= (6 pi N + 1)^3.
Bernstein's inequality in each variable gives |P(x) - P(y)| <= 3 (delta/2) N ||P||_inf when y is the nearest grid point, so
||P||_inf <= 2 max_G |P|. By the union bound there are signs with max_G |P| <= 2 (S log(4|G|))^{1/2}. With f = P (an analytic polynomial),
S = sum lambda_n |hat f(n)| <= ||lambda||_M ||P||_inf <= C ||lambda||_M (S log(N+2))^{1/2}, i.e. S <= C^2 log(N+2) ||lambda||_M^2. The same
argument in n variables gives Kislyakov's (n log(Nn))^{1/2}. So log N is what test functions with random coefficients give; an improvement
needs better test functions.

**(R2) Better test functions on antichains (a variant of Proposition D).** Let E be a finite antichain in Z_+^d, lambda >= 0 on E, S = sum_E lambda_n^2,
and suppose that for some unimodular numbers eps_n and some X in A(D^d) with hat X(0) = 1, ||X F||_inf <= K S^{1/2}, where F = sum_E eps_n lambda_n e_n.
Then S <= K^2 ||lambda||_M^2: by Step 4 of Section 6, hat(XF)(n) = eps_n lambda_n for n in E. Proposition D gives such X = e^{-Q} with K^2 <= Gamma(E) + eta
(any eps). The choice of eps matters: for E = {(k, N-k) : 0 <= k <= N} in Z_+^2, N + 1 = 2^m, and lambda = 1, Gamma(E) = N + 1 (Section 9), but
Rudin-Shapiro signs and X = 1 give K^2 <= 2. (If p_0 = q_0 = 1, p_{j+1} = p_j + w^{2^j} q_j, q_{j+1} = p_j - w^{2^j} q_j, then
|p_{j+1}|^2 + |q_{j+1}|^2 = 2(|p_j|^2 + |q_j|^2) on |w| = 1, so ||p_m||_inf^2 <= 2^{m+1}; take F(z) = z_2^N p_m(z_1/z_2).)

**(R3) On lacunary layers, test functions with spectrum in the layer are no better than random ones.** Let R >= 3, M >= 1,
0 <= s <= 3M - 3, I_s = {(a,b,c) in {0, ..., M-1}^3 : a + b + c = s}, E = {(R^a, R^b, R^c) : (a,b,c) in I_s} and
m_k = #{(a,b,c) in I_s : c = k}. For every trigonometric polynomial F with spectrum in E

    sum_{n in E} |hat F(n)| <= 8 sqrt(3) (max_k m_k)^{1/2} ||F||_inf <= 8 sqrt(3) M^{1/2} ||F||_inf.

So test functions with spectrum in E show at most ||1_E||_M >= 8 sqrt(3) M^{1/2}; for s = M - 1, where |E| = M(M+1)/2, this gives no more than
|E| <= C M ||1_E||_M^2, the rate log N again (N = R^M). An improvement on E needs other test functions, e.g. a correction X as in (R2).
*Proof.* Write c_{abc} = hat F(R^a, R^b, R^c). For unimodular numbers psi_0, ..., psi_{M-1} let mu_psi be the measure
prod_{a<M} (1 + Re(psi_a e^{-i R^a t})) dt/(2 pi) on T; it is a probability measure. Expanding the product, every term other than the constant one
has a frequency sum_j +-R^{a_j} with distinct a_j; since R >= 3 the largest term dominates the others, so such a sum is never 0, and it equals
-R^a only for the single term (psi_a/2) e^{-i R^a t}. Hence int e^{i R^a t} dmu_psi(t) = psi_a/2. For unimodular psi, phi, chi the probability
measure mu_psi x mu_phi x mu_chi on T^3 gives |sum_{I_s} c_{abc} psi_a phi_b chi_c| = 8 |int F d(mu_psi x mu_phi x mu_chi)| <= 8 ||F||_inf.
Take psi, phi independent random signs and, for each k, chi_k unimodular such that chi_k sum_{(a,b,k) in I_s} c_{abk} psi_a phi_b >= 0. Then
8 ||F||_inf >= E sum_k |sum_{(a,b,k) in I_s} c_{abk} psi_a phi_b|. For fixed phi and k the inner sum is sum_a (c_{a,s-k-a,k} phi_{s-k-a}) psi_a, a Rademacher
sum, whose expected modulus is >= (sum_a |c_{a,s-k-a,k}|^2)^{1/2}/sqrt 3 (Hoelder, E|X|^2 <= (E|X|)^{2/3} (E|X|^4)^{1/3}, and E|X|^4 <= 3 (E|X|^2)^2).
By Cauchy-Schwarz, (sum_a |c_{a,s-k-a,k}|^2)^{1/2} >= m_k^{-1/2} sum_a |c_{a,s-k-a,k}|. Summing over k gives the claim. QED

**(R4) Monomial substitutions do not help with the rate.** Corollary H moves the sets of Sections 1-5 by linear maps of the frequencies.
For n with log_2 n_i uniformly distributed (heuristically), each moved slab or band contains a proportion O(1/log N) of the points
of [1,N]^3, as before. So a covering of [1,N]^3 by such sets, even a fractional one, still needs about log N of them.

**(R5) A CONDITIONAL improvement: finite cotype of the dual.** Let X = A(D^3)* and suppose that X has cotype q for some 2 <= q < infinity. We use
only the following consequence, with a constant C_q: ( sum_j ||xi_j||^q )^{1/q} <= C_q max_{delta_j = +-1} || sum_j delta_j xi_j || for all finite
sequences in X. Then for every lambda in M(A(D^3), l^1) and every N >= 1

    sum_{min(n_1,n_2,n_3) <= N} lambda_n^2 <= C C_q^2 (log(N+2))^{1-2/q} ||lambda||_M^2,      C an absolute constant.

The hypothesis is an open problem: Bourgain (1985, p. 285) writes that it seems unknown whether A(D^2)* has finite cotype, and I found no later
answer. Read backwards: if the rate log N in Kislyakov's Theorem 6 were sharp for n = 3 up to factors (log N)^{o(1)}, then A(D^3)* would not have
finite cotype, i.e. it would contain the spaces l_inf^k uniformly. For q = 2 the conclusion is a positive answer to (a); in that case it is
immediate, with xi_n(f) = lambda_n hat f(n), because ||xi_n|| = lambda_n and || sum +-xi_n || <= ||lambda||_M.
*Proof.* Put L = [log_2 N], V_0 = {n : n_2 = 0}, V_{B+1} = U_B^(2) for 0 <= B <= L. For mu >= 0 with ||mu||_M finite,
||mu||_M = sup { || sum_n eps_n mu_n hat f(n) ||_X : |eps_n| = 1 } (choose eps_n so that eps_n hat f(n) = |hat f(n)| for a nearly extremal f). The sets
V_j are disjoint, so there is one system (eps_n), |eps_n| = 1, such that the functionals xi_j(f) = sum_{n in V_j} eps_n lambda_n hat f(n) satisfy
||xi_j|| >= (1/2) ||lambda 1_{V_j}||_M for all j. By Theorem E (ii), applied to the multiplier lambda 1_{V_j}, and for j = 0 by the theorem for A(D^2),
||lambda 1_{V_j}||_M >= c a_j with a_j^2 = sum_{V_j} lambda_n^2. For signs delta_j the functional sum_j delta_j xi_j has the unimodular
coefficients delta_{j(n)} eps_n in front of lambda_n, so its norm is <= ||lambda||_M. The hypothesis gives sum_j a_j^q <= (2 C_q ||lambda||_M/c)^q.
There are L + 2 values of j, so by Hoelder's inequality sum_j a_j^2 <= (L+2)^{1-2/q} (sum_j a_j^q)^{2/q} <= (L+2)^{1-2/q} (2 C_q/c)^2 ||lambda||_M^2.
This bounds the sum over {n_2 <= N}; the coordinates 1 and 3 are treated in the same way. QED

## 9. What this does and does not settle

**Not settled.** Neither (a) nor (b). In particular nothing here improves the rate log N of Kislyakov's Theorem 6 on the cube [0,N]^3.

**Settled (as proved above).** Square summability of l^1-multipliers of A(D^3), and the inequality of (b), on Lambda_c (constant
depending on c) and on every dyadic slab {2^B <= n_i < 2^{B+1}} (constant independent of B and i); the bound log N on {min n_i <= N};
the same for the images of these sets under nonnegative integer matrices (Corollary H), and square summability on every two-dimensional
cone A(Z_+^2). Section 8 shows that the rate log N is what random test functions give, and that on lacunary layers test functions
supported in the layer cannot do better.

**Conditional.** (R5): if A(D^3)* has finite cotype q, the rate log N on {min n_i <= N} improves to (log N)^{1-2/q}. The hypothesis is an open
problem (Bourgain 1985, p. 285), so this is not an improvement of Kislyakov's Theorem 6; it links the two questions.

**Where a counterexample to (a) would have to live.** By Theorem B, Theorem E and Corollary G, a multiplier lambda in M(A(D^3), l^1) that is not
square summable has, for every i, uniformly bounded square sums over the slabs U_B^(i), a divergent sum of these square sums over B, and a
divergent square sum on Sigma_c for every c. So its mass is spread over infinitely many dyadic levels of each of the three coordinates, off
every Lambda_c. The lacunary points (2^a, 2^b, 2^c) with a + b + c = s, or with a + b + c = 0 mod M (a,b,c < M), have this shape; I
could neither prove nor disprove (a) for them.

**Why this method stops at log N (heuristic, not a proof).** The method handles sets V x Z_+ where V in Z_+^2 carries a multiplier of weak
type (1,1) that is 1 on V and 0 off Z_+^2. For V = L consecutive dyadic blocks in one variable times Z_+, the double Riesz projection restricted
to V has a weak (1,1) constant of order L (kernel 1/(x_1 x_2) on L dyadic scales). In the box coordinates (log_2 n_1, log_2 n_2, log_2 n_3)
in [0,M]^3, M = log_2 N, a set V x Z_+ of cost O(1) contains O(M^2) of the M^3 boxes, so covering the cube costs about M = log_2 N. Fournier's
Theorem 1 (sums over order-increasing sets) does not help, because the slabs are not order-increasing. A better rate needs an argument that
uses all three analytic variables at once.

**About Proposition D.** It reduces square summability on an antichain E to a bound for Gamma(E), a quantity that depends only on E. It is
useful only for sparse antichains: for E = {(k, N-k) : 0 <= k <= N} in Z_+^2 the diagonal measure on {x_1 = x_2} is in Rep_2 and gives
Gamma(E) = N + 1, although the problem for A(D^2) is solved. If Gamma(E) were bounded for the lacunary layers
{(R^a, R^b, R^c) : a + b + c = s}, the natural lacunary candidates for a counterexample would be excluded. I could not prove this.

**Novelty.** I did not find Theorem E, Corollaries F, G, H, Proposition D or (R2), (R3), (R5) in the sources that I read (Kislyakov 1981, 1988;
Fournier 1979; Bourgain 1984, 1985; Kislyakov-Xu 1996 (introduction); Rutsky 2023). Theorem E is again an application of Bourgain 1984,
Corollary 4.2, and Corollary H is a change of variables; an expert may consider both remarks. (R1) is surely folklore (it is the
Salem-Zygmund argument), although Kislyakov proves his Theorem 6 differently (2-summing norms, pp. 92-93). Kislyakov, Oper. Theory Adv. Appl. 113 (2000), and his notes in Lecture Notes in Math. 1043 and 1574
(cited in AUDIT.md) were not accessible to me and could contain statements of this type.

**Numerics (not proofs; scripts and outputs in `num/`).** For three independent superlacunary linear orders (letters z_1, ..., z_N, one
frequency per dyadic scale in every coordinate) the finite models on Z_3^N gave Gamma between 2.3 (N = 5) and 3.6 (N = 12, worst order
found, "mountain", `mountain_m3.txt`), against 2.7 for two orders; a slow growth like log N is not excluded. These values on small groups
are not reliable. Example: let E_R = {(R^a, R^b, R^c) : (a,b,c) a permutation of (0,1,2)}, R >= 2.
Then Gamma(E_R) >= 6: the six points have the same coordinate sum, and the image nu of the Lebesgue measure under t -> (t,t,t) has
hat nu(k) = 1[k_1 + k_2 + k_3 = 0], so nu is in Rep_3 and its Gram matrix on E_R is the all-ones matrix. (More generally, Gamma(E) >= |E cap (k + L)|
for every subgroup L of Z^3 with L cap Z_+^3 = {0} and every k.) The finite models gave, for the layer
a + b + c = 3 of {0,1,2}^3, which contains these six points, 2.3 (Z_3), 4.0 (Z_5) and 4.5 (Z_7) (`grid_layers.txt`).

**Strongest reasons to doubt.** (1) Theorems A, B, E and Corollary H are short consequences of a published corollary and of a change of
variables; the difficulty that Bourgain and Kislyakov point at (three separated frequencies) is not touched, and the rate log N on the
cube is not improved. (2) Theorem E, Corollaries F, G, H, Proposition D and Section 8 have not been audited. (3) The sources named above
that I could not read may contain them.
