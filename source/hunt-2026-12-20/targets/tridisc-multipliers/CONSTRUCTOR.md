# CONSTRUCTOR, P046 (l^1-multipliers of A(D^3), 3-fold Riesz projection)

Verdict: **PARTIAL-CLAIM** (draft of 22 December 2026, 09:20 UTC; questions (a) and (b) themselves are NOT settled).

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

The hypothesis of Theorem A is on K[alpha], not on alpha: alpha is arbitrary outside Z_+^3.

## 2. Two lemmas

Fix psi in C^infinity((0,infinity)) with 0 <= psi <= 1, psi = 1 on [c, 1/c], psi = 0 outside [c/2, 2/c]. For 1 <= i < j <= 3 let
T_ij be the Fourier multiplier operator on T^3 with symbol

    a_ij(n) = psi(n_i/n_j) if n_i >= 1 and n_j >= 1,      a_ij(n) = 0 otherwise.

**Lemma 1.** Let {i,j,k} = {1,2,3}, i < j.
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

**Lemma 2 (Bourgain's Proposition 12, on fibres).** Let 1 < p < q < infinity, 1/p = theta + (1-theta)/q, k in {1,2,3},
beta in L^q(T^3), g = R_k beta. Then ||g||_p <= C(p,q) ||beta||_{1,inf}^theta ||g||_q^{1-theta}.

*Proof.* Take k = 3 and write x = (x', t). Put B = ||beta||_{1,inf} (finite, since beta is in L^1) and G = ||g||_q; we may assume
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

**Proof of Corollary C.** Let lambda be in M(A(D^3), l^1). Z_+^3 is the union of Lambda_c, Sigma_c and the set of the n with at most one
nonzero coordinate (if n has a zero coordinate and two nonzero coordinates with ratio outside [c,1/c], n is in neither set; these n
lie in the coordinate planes and are treated now). On a coordinate plane, say n_3 = 0: for f in A(D^2), F(x) = f(x_1,x_2) is in A(D^3)
with the same norm and hat F(n_1,n_2,0) = hat f(n_1,n_2), so (lambda_{n_1,n_2,0}) is in M(A(D^2), l^1) and is square summable by
Bourgain's Corollary 4. On Lambda_c use Theorem B, on Sigma_c the hypothesis. QED

## 5. Remarks on the generality of the method

(1) *Dimension d >= 3.* The proof gives the following. Let E' be a subset of Z_+^{d-1} for which there is a function a on Z^{d-1} with
a = 1 on E' and a = 0 outside Z_+^{d-1} whose multiplier operator is of weak type (1,1) on T^{d-1} and bounded on L^q(T^{d-1}),
1 < q < infinity. Then the conclusions of Theorems A and B hold for E' x Z_+ (the free coordinate can be any of the d coordinates),
and for finite unions of such sets. For E' one can take {n' : n'_i >= 1 and c <= n'_i/n'_j <= 1/c for all i, j}: the symbol
a(n') = prod_{i<j} psi(n'_i/n'_j) on the open orthant, 0 elsewhere, is the restriction of a function that is smooth on R^{d-1} \ {0} and
homogeneous of degree 0. So: in Z_+^d, sets on which all but one of the coordinates are comparable.
(For d = 2, E' = {n_1 >= 1} and a = 1[n_1 >= 1] give Bourgain's Proposition 3 and his proof.)

(2) *What is used about two of the three variables* is only the weak type (1,1) of the localized double projection T_ij. The full double
projection R_i R_j has no such property.
