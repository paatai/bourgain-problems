# P218: almost surely every finite set of eigenvalues of the random Schroedinger operator on Z^d is a Diophantine vector

scout-dispersive, 22 December 2026. AI-generated, not yet audited. Self-contained up to textbook theorems (named in the proofs).

## 0. Question and result

Bourgain and Wang (J. Eur. Math. Soc. 10 (2008) 1-45, arXiv:0805.4632) construct quasi-periodic solutions of i u_t = (eps Delta + V)u + delta |u|^{2p}u on Z^d with random V. Problem P218 is their question about
almost-periodic solutions. They name what is missing (Section 1, last remarks):
 (Q1) "For the random Schroedinger operator H = eps Delta + V (eps << 1), no Diophantine property of the eigenvalues seems to be known at present. So a possible extension of the standard KAM method [...] is not feasible."
 (Q2) "In order to construct almost-periodic solutions, we will need more informations on the spectrum of the linear operator H = eps Delta + V."
Related questions: Aizenman-Warzel (J. Phys. A 42 (2009) 045201, after Theorem 3.1) ask whether the profiles |psi_j|^2 of overlapping eigenfunctions are "typically distinguishable"; Fishman-Krivolapov-Soffer
(Nonlinearity 22 (2009) 2861, after Conjecture 3) write: "It is not known how to prove that for the Anderson model the profiles of the wave functions are distinct and how to quantify this."

This note answers the qualitative part of these questions, for every d, every eps != 0 and without any assumption of localization. The question about almost-periodic solutions of the non-linear equation stays open.

SETTING. d >= 1, eps real, eps != 0, (Delta u)(x) = sum_{|y-x|_1 = 1} u(y). V = (V_x), x in Z^d, are independent real random variables, and the law of each V_x is absolutely continuous with respect to Lebesgue measure
(the laws may depend on x; they need not be bounded or have moments). P is the product measure on R^{Z^d}. H = H_V = eps Delta + V is self-adjoint on {u in l^2 : Vu in l^2}. Eigenvalue means: with an eigenfunction in l^2(Z^d).

THEOREM 1. Almost surely:
 (a) no eigenfunction of H vanishes at any site; hence all eigenvalues are simple (this part is known: Simon 1994, Jaksic-Last 2000 and 2006, see Section 5; a short proof is included);
 (b) if E_1,...,E_m are distinct eigenvalues with normalized eigenfunctions psi_1,...,psi_m, then the functions |psi_1|^2,...,|psi_m|^2 on Z^d are linearly independent (over R, equivalently over C).
 (c) Let m >= 1 and let B in R^m be a set of Lebesgue measure zero, fixed in advance. Then almost surely no m-tuple (E_1,...,E_m) of distinct eigenvalues of H belongs to B.
In words: a property that holds for Lebesgue-almost every vector of R^m holds almost surely for ALL m-tuples of distinct eigenvalues.

COROLLARY 2. Almost surely the following holds for all m >= 1 and all distinct eigenvalues E_1,...,E_m of H (gamma > 0 depends on V, on the eigenvalues and on tau, but not on k and n):
 (i) Diophantine property: for every tau > m-1 there is gamma > 0 with |k_1E_1+...+k_mE_m| >= gamma |k|^{-tau} for all k in Z^m \ {0}; for every tau > m there is gamma > 0 with |k_1E_1+...+k_mE_m - n| >= gamma |k|^{-tau}
     for all k in Z^m \ {0} and n in Z.
 (ii) E_1,...,E_m are algebraically independent over Q, and over any countable subfield of R that is fixed in advance; in particular 1,E_1,...,E_m are linearly independent over Q.
 (iii) There are no non-trivial resonances of any order: if E_{i_1}+...+E_{i_r} = E_{j_1}+...+E_{j_r} for eigenvalues of H, then the two lists agree up to the order.
 (iv) If u_0 = sum c_j psi_j is in the closed span of the eigenfunctions (all of l^2(Z^d) if the spectrum is pure point), then the closure of the orbit {e^{-itH}u_0 : t in R} is the full torus {sum c_j e^{i a_j}psi_j : a_j real}.
Proof. (i) For fixed tau > m-1 the set {w in R^m : inf_{k != 0}|k|^tau|k.w| = 0} is null: |{w in [-M,M]^m : |k.w| < gamma|k|^{-tau}}| <= C(M,m) gamma |k|^{-tau-1}, the sum over k != 0 is finite, and gamma -> 0. In the
inhomogeneous case only C(M)|k| values of n matter, so tau > m is enough. Use (c) for these null sets with rational tau. (The range tau > m-1 is optimal: for m >= 2 the set of w with inf_k |k|^{m-1}|k.w| > 0 is null
by the theorem of Khinchin and Groshev, so by (c) almost surely no m-tuple of eigenvalues has the property with tau = m-1.) (ii) The zero set of a non-zero polynomial is null, and there are countably many polynomials; use (c).
(iii) follows from (ii) after cancelling equal terms. (iv) For finite sums this is Kronecker's theorem and (ii); the tails are small in l^2 uniformly in t. QED

In finite volume all this is easy, because exceptional potentials form a proper algebraic set. (For H restricted to a finite set Lam the square of det(|psi_j(x)|^2), j = 1..|Lam|, x in Lam, is a rational function of V; it tends to 1 for V = sV_0,
s -> infty, if V_0 has distinct entries; so it is not 0 for almost every V, and V -> (E_j) is a local diffeomorphism there.) The content is infinite volume, where (in the localized regime) the eigenvalues are dense in intervals and are not smooth
functions of V.

Idea. Eigenvectors can be chosen as measurable functions of the potential, so by Lusin's theorem they are continuous on a compact set K of positive measure, and along K the eigenvalues are differentiable with the usual derivative
dE_j/dV_x = |psi_j(x)|^2 (Lemma 1). So (c) follows from (b). For (b) we show that a linear relation between the squares cannot hold even locally: in a large box V has L^d degrees of freedom, but solutions of the eigenvalue
equations have only O(L^{d-1}) free parameters (Lemma 3).

## 1. Eigenvalues avoid null sets

LEMMA 1. Let A be a self-adjoint operator in a separable complex Hilbert space h, let W_1,...,W_m be bounded self-adjoint operators, H_t = A + t_1W_1+...+t_mW_m for t in R^m, and let B in R^m be a Lebesgue null set. For almost every
t in R^m there are NO normalized eigenvectors phi_1,...,phi_m of H_t, H_t phi_j = E_j phi_j, such that (E_1,...,E_m) in B and det( <phi_j,W_k phi_j> )_{j,k=1..m} != 0.

Proof. We may enlarge B to a Borel null set. Let X be the set of all (t,E,phi_1,...,phi_m) in R^m x R^m x h^m with ||phi_j|| = 1, phi_j in D(A), H_t phi_j = E_j phi_j, E in B and det(<phi_j,W_k phi_j>) != 0. The conditions phi in D(A),
H_t phi = E phi together are equivalent to phi = (A+i)^{-1}(E+i-sum_k t_kW_k)phi, which is a closed condition on (t,E,phi). So X is a Borel subset of a Polish space. Its projection T to the t-space R^m is an analytic set, hence
Lebesgue measurable. Suppose |T| > 0.
By the selection theorem of Jankov and von Neumann there is a Lebesgue measurable map t -> (E(t),phi_1(t),...,phi_m(t)) on T with (t,E(t),phi(t)) in X. By Lusin's theorem there is a compact set K in T with |K| > 0 on which this map
is continuous (norm topology in h). All H_t have the domain D(A). So for t,t' in K
  (1.1)  (E_j(t')-E_j(t)) <phi_j(t),phi_j(t')> = <phi_j(t),H_{t'}phi_j(t')> - <H_t phi_j(t),phi_j(t')> = sum_k (t'_k-t_k) <phi_j(t),W_k phi_j(t')>.
Let t' -> t in K. By continuity <phi_j(t),phi_j(t')> -> 1 and <phi_j(t),W_k phi_j(t')> -> M_jk(t) := <phi_j(t),W_k phi_j(t)>. Hence
  (1.2)  E(t')-E(t) = M(t)(t'-t) + o(|t'-t|)     for t' -> t, t' in K.
M(t) is invertible, so for every t in K there is an integer n with |E(t')-E(t)| >= |t'-t|/n for all t' in K with |t'-t| < 1/n. For fixed n the set K_n of these t is closed, and K is the union of the K_n. So some K_n has positive measure, and
then some subset K' of K_n with |K'| > 0 has diameter < 1/n. On K' the map E is injective and its inverse is Lipschitz with constant n. Since E(K') in B is a null set and Lipschitz maps between subsets of R^m map null sets to null sets,
|K'| = 0, a contradiction. QED

(For m = 1 and W = <delta_x,.>delta_x this is the well-known consequence of the spectral averaging formula: int mu_t(B)dt = |B|; Simon-Wolff 1986, Aizenman-Warzel, Random Operators, Theorem 5.4.)

## 2. Eigenfunctions do not vanish: proof of (a)

Fix two different sites x, y and fix all V_w with w != y. Let A be the operator H_V with V_y replaced by 0, A_t = A + t<delta_y,.>delta_y, and g(z) = <delta_x,(A-z)^{-1}delta_y>, Im z > 0.
 g is not identically 0. Let n = |x-y|_1. A maps functions of finite support to functions of finite support, so delta_y is in the domain of all powers of A. Iterating (A-z)^{-1} = -z^{-1} + z^{-1}(A-z)^{-1}A on D(A) we get
 (A-z)^{-1}delta_y = - sum_{i=0}^{n} z^{-i-1}A^i delta_y + z^{-n-1}(A-z)^{-1}A^{n+1}delta_y. Here <delta_x,A^i delta_y> = 0 for i < n, and <delta_x,A^n delta_y> = eps^n N, N >= 1 the number of paths of length n from y to x. As
 ||(A-is)^{-1}|| <= 1/s, g(is) = -(is)^{-n-1}eps^n N + O(s^{-n-2}) for s -> infty. This is not 0 for large s.
 Boundary values. By polarization g is a linear combination of four functions h(z) = <u,(A-z)^{-1}u>, which satisfy Im h >= 0. Such an h is a quotient of two bounded holomorphic functions (b = (h-i)/(h+i) satisfies |b| <= 1, and
 h = i(1+b)/(1-b); if h is constant this is trivial). So g is a quotient of two bounded holomorphic functions on the upper half plane, not identically 0. By the theorems of Fatou and of F. and M. Riesz the limit g(E+i0) = lim g(E+is),
 s -> 0+, exists, is finite and is not 0 for almost every real E.
Let N_0 be the set of all E that are eigenvalues of A or for which g(E+i0) does not exist or is 0. The eigenvalues of A are countably many, so |N_0| = 0. By Lemma 1 (m = 1, W = <delta_y,.>delta_y, B = N_0), for almost every t the operator
A_t has no eigenvector phi with phi(y) != 0 and eigenvalue in N_0. Take such a t, and let A_t phi = E phi, phi(y) != 0. Then E is not in N_0, and (A-E)phi = -t phi(y)delta_y. With z = E+is, applying (A-z)^{-1} gives
        phi + (z-E)(A-z)^{-1}phi = - t phi(y)(A-z)^{-1}delta_y.
As s -> 0+, is(A-E-is)^{-1}phi tends to -1_{{E}}(A)phi = 0, because E is not an eigenvalue of A. The value at x gives phi(x) = -t phi(y)g(E+i0). Here t != 0 (for t = 0, E would be an eigenvalue of A), so phi(x) != 0.
So for all fixed values V_w, w != y, and almost every value of V_y, H_V has no eigenfunction phi with phi(y) != 0 and phi(x) = 0. The set of V in R^{Z^d} for which there is such an eigenfunction is the projection of a Borel subset of
R^{Z^d} x R x l^2(Z^d) (the equation H_V phi = E phi is a closed condition, site by site; it implies V phi in l^2). So it is analytic, hence P-measurable, and by Fubini's theorem it has probability 0. There are countably many pairs (x,y),
so almost surely an eigenfunction that is not zero at one site is not zero at all sites. If an eigenvalue had two linearly independent eigenfunctions phi, phi', then phi'(0)phi-phi(0)phi' would be an eigenfunction that vanishes at 0. So almost
surely all eigenvalues are simple. Since H is real, eigenfunctions can then be chosen real. This proves (a).

## 3. A linear relation between the squares cannot hold in a large box

LEMMA 3. Let m >= 1 and s_1,...,s_m in {1,-1}. Put r_0 = ceil((m+1)/2), r = 2r_0+1, choose an integer S > m(1+2d r^{d-1}), L = rS, Q_L = {1,...,L}^d, and let Q_L^+ be the union of Q_L and of all nearest neighbours of its points.
Let D be the set of all v in R^{Q_L} for which there are pairwise different real numbers E_1,...,E_m and functions psi_1,...,psi_m : Q_L^+ -> R with
  (3.1)  eps sum_{|y-x|_1=1} psi_j(y) + v_x psi_j(x) = E_j psi_j(x)     for x in Q_L, 1 <= j <= m,
  (3.2)  psi_j(x) != 0                                                 for x in Q_L, 1 <= j <= m,
  (3.3)  sum_{j=1}^m s_j psi_j(x)^2 = 0                                for x in Q_L.
Then D has Lebesgue measure 0 in R^{Q_L}.

Proof. Step 1 (parameters). Write x = (x_1,x') with x' in Z^{d-1}, and e_j = E_j/eps. Let u_1 be the first unit vector and u_2,...,u_d the others. (3.1) at x is
  (3.4)  psi_j(x+u_1) = (e_j - v_x/eps)psi_j(x) - psi_j(x-u_1) - sum_{i=2}^d ( psi_j(x+u_i)+psi_j(x-u_i) ).
Let th_j consist of E_j, of the values of psi_j at the points of Q_L^+ with x_1 = 0, of the values at the points of Q_L with x_1 = 1, and of the values at the points of Q_L^+ with 1 <= x_1 <= L and x' not in {1,...,L}^{d-1}. These are
1 + L^{d-1} + L^{d-1} + 2(d-1)L^{d-2}L = 1+2dL^{d-1} real numbers. By (3.4), psi_j(x) is a polynomial in th_j and in the v_y with y in Q_L, y_1 < x_1, for every x in Q_L^+. Put th = (th_1,...,th_m) in R^q, q = m(1+2dL^{d-1}).
So D is the projection to R^{Q_L} of a subset of R^{Q_L} x R^q given by finitely many polynomial equations and inequalities. By the theorem of Tarski and Seidenberg D is semialgebraic. Suppose that D is not a null set. Then D has interior
points; there is a semialgebraic choice v -> th(v) on D, and a semialgebraic map is real-analytic on an open dense subset of the interior of its domain. So there are a connected non-empty open set U in R^{Q_L} and a real-analytic map
th : U -> R^q such that for every v in U the numbers E_j(v) and the functions psi_j = psi_j(.;v) belonging to (v,th(v)) satisfy (3.1), (3.2), (3.3), and the E_j(v) are pairwise different.

Step 2 (free sites). Let F be the field of quotients of real-analytic functions on U (U is connected, so the ring of real-analytic functions on U has no zero divisors). The coordinate functions v_x, x in Q_L, are elements of F and are
algebraically independent over R. Let k_0 in F be the field generated over R by the q components of th. Order Q_L linearly so that x comes before y whenever x_1 < y_1. Call a site x free if v_x is transcendental over the field k_0(v_y : y before x). Then
        L^d <= trdeg_R k_0(v_x : x in Q_L) = trdeg_R k_0 + #{free sites} <= q + #{free sites}.
So at most q sites are not free. Divide Q_L into S^d disjoint cubes of side r. Since q = m(1+2d r^{d-1}S^{d-1}) <= m(1+2d r^{d-1})S^{d-1} < S^d, in at least one of these cubes, Q = a+{1,...,r}^d, all sites are free. Let
z = a+(1,r_0+1,...,r_0+1) be the centre of the first layer of Q, and k_1 = k_0(v_y : y in Q_L, y_1 < z_1). Then
 (i) the v_x, x in Q, are algebraically independent over k_1 (for x in Q the field k_0(v_y : y before x) contains k_1 and all v_y with y in Q before x);
 (ii) psi_j(x) in k_1 for all x in Q_L^+ with x_1 <= z_1, and E_j in k_1 (Step 1).

Step 3 (two coefficients). Let 1 <= l <= r_0. By (3.4) and (ii), psi_j(z+l u_1) is a polynomial with coefficients in k_1 in the variables v_x, where x runs through the sites x = z+i u_1+(0,w), 0 <= i < l, w in Z^{d-1}, |w|_1 <= l-1-i. All of
these sites are in Q. By (i) the equation (3.3) at the site z+l u_1 in Q is an identity between polynomials in independent variables over k_1. So it remains true if we put v_x = 0 for all x in Q except z and z+u_1. Write
        p_1 = -v_z/eps,    p_2 = -v_{z+u_1}/eps,    c_j = psi_j(z) in k_1.
Claim: after this specialization
  (3.5)  psi_j(z+l u_1) = a_{j,l} + q_l(e_j)c_j p_1 + b_{j,l}p_2 + q_{l-1}(e_j)c_j p_1p_2,        a_{j,l}, b_{j,l} in k_1,
where q_0 = 0 and, for l >= 1, q_l is a polynomial with real coefficients of degree l-1 with leading coefficient 1.
Proof of the claim. Let Delta' be the operator Delta on Z^{d-1} (Delta' = 0 on functions on one point if d = 1), and Psi_i(w) = psi_j(z+i u_1+(0,w)). By (3.4), Psi_{i+1} = (e_j-Delta')Psi_i - Psi_{i-1} + S_i with S_0 = p_1c_j delta_0,
S_1 = p_2 Psi_1(0)delta_0, S_i = 0 for i >= 2. (Only values in the finite cone below z+l u_1 matter.) Let U_0 = 1, U_1(X) = X, U_{i+1} = X U_i-U_{i-1}. Then Y_i = U_{i-1}(e_j-Delta'), Y_0 = 0, solves Y_{i+1} = (e_j-Delta')Y_i-Y_{i-1}, Y_1 = 1. By
superposition Psi_l = Psi_l^0 + Y_lS_0 + Y_{l-1}S_1, where Psi^0 is the solution without sources with the same Psi_{-1}, Psi_0; in particular Psi_1(0) = Psi_1^0(0)+p_1c_j. With q_l(e) := <delta_0,U_{l-1}(e-Delta')delta_0> the value at w = 0 is (3.5),
with a_{j,l} = Psi_l^0(0) and b_{j,l} = q_{l-1}(e_j)Psi_1^0(0). U_{l-1}(e-Delta') = e^{l-1} + (lower powers of e, with coefficients that are polynomials in Delta'), so q_l is monic of degree l-1.
Insert (3.5) into sum_j s_j psi_j(z+l u_1)^2 = 0. The coefficients of p_1^2 and of p_1^2p_2 are
  (3.6)  sum_j s_j q_l(e_j)^2 c_j^2 = 0  (1 <= l <= r_0),        sum_j s_j q_l(e_j)q_{l-1}(e_j)c_j^2 = 0  (2 <= l <= r_0).
The polynomials q_l^2 (degree 2l-2) and q_lq_{l-1} (degree 2l-3) have the degrees 0,1,2,...,2r_0-2, each one once. So they span the polynomials of degree <= 2r_0-2, and 2r_0-2 >= m-1. Hence sum_j s_j p(e_j)c_j^2 = 0 for all real polynomials p
of degree <= m-1. The e_j and c_j are real-analytic functions on U, so this holds at every v in U. Fix v in U and j, and take p(X) = prod_{i != j}(X-e_i(v)). We get s_j prod_{i != j}(e_j(v)-e_i(v)) c_j(v)^2 = 0, so c_j(v) = psi_j(z;v) = 0. This
contradicts (3.2). QED

## 4. Proof of (b) and (c)

(b) For every m and every choice of signs s let Q_L = Q_{L(m)} and D = D(m,s) be as in Lemma 3. The restriction of V to Q_L has an absolutely continuous law on R^{Q_L}, so almost surely V|_{Q_{L(m)}} is not in D(m,s) for all m and s. Let V be such a
potential for which also (a) holds. Let E_1,...,E_M be distinct eigenvalues, and suppose that sum_j kap_j|psi_j(x)|^2 = 0 for all x in Z^d with real kap_j, not all 0. (Real coefficients are enough because the functions are real.) Omit the indices with
kap_j = 0; let m >= 1 be the number of the others, s_j = sign kap_j, and replace psi_j, chosen real, by |kap_j|^{1/2}psi_j. Then (3.1), (3.2) and (3.3) hold for v = V|_{Q_{L(m)}}, a contradiction. This proves (b).

(c) We may assume that B is a Borel set. For different sites x_1,...,x_m let T(x_1,...,x_m) be the set of all V in R^{Z^d} such that H_V has normalized eigenfunctions phi_1,...,phi_m with eigenvalues (E_1,...,E_m) in B and det( |phi_j(x_k)|^2 ) != 0. If V is such
that (b) holds and (E_1,...,E_m) in B are distinct eigenvalues, then V is in T(x_1,...,x_m) for some x_1,...,x_m, because m linearly independent functions on a set have a non-zero m x m determinant of values. So it is enough to show P(T(x_1,...,x_m)) = 0.
As in Section 2, T(x_1,...,x_m) is the projection of a Borel subset of R^{Z^d} x R^m x l^2(Z^d)^m, hence P-measurable. Fix all V_x with x not in {x_1,...,x_m} and apply Lemma 1 to A = (H_V with V_{x_1} = ... = V_{x_m} = 0), W_k = <delta_{x_k},.>delta_{x_k}: for almost
every (V_{x_1},...,V_{x_m}) in R^m the potential V is not in T(x_1,...,x_m). The law of (V_{x_1},...,V_{x_m}) is absolutely continuous. So P(T(x_1,...,x_m)) = 0 by Fubini's theorem. QED

## 5. What was known, what is new, what stays open

Read for this note (at the cited places):
- J. Bourgain, W.-M. Wang, JEMS 10 (2008) (REFEREED), arXiv:0805.4632, Section 1: the two quotations. They quote [Mi] for the spacing of eigenvalues in a box and [Si] for the simplicity.
- M. Aizenman, S. Warzel, J. Phys. A 42 (2009) 045201 (REFEREED), arXiv:0804.4231: Definition 3.1, Theorem 3.1 and the remark after it. Theorem 3.1 bounds the probability of n eigenvalues in given intervals in finite volume, for eigenfunctions with alpha-distinct profiles
  (sum |det(|psi_j(x_k)|^2)| >= alpha^n). They do not show that profiles of overlapping eigenfunctions are distinct. By (b), for eigenvalues of H in infinite volume, almost surely alpha > 0 for every finite set of eigenfunctions (alpha depends on V and on the set).
- S. Fishman, Y. Krivolapov, A. Soffer, Nonlinearity 22 (2009) (REFEREED), arXiv:0901.4951, Section 5: Conjecture 3 (bounded joint density of R eigenvalues) and Corollary 4 (then <|sum c_kE_k|^{-s}> < infty for 0 < s < 1), with the sentence quoted above. In their review, Nonlinearity 25 (2012)
  R53, the bound for <|sum c_iE_i|^{-s}> is open problem (iv). Their preprint arXiv:0809.0121 (2008, unrefereed, d = 1 only) claims such a bound outside a set of small probability; the argument there is heuristic at several places ("we assume that there is a finite number of points",
  "in the worst case ..."), and in the later papers the authors state the bound as conjecture. Our Theorem 1 is qualitative and does not imply these bounds.
- F. Klopp, Comm. Math. Phys. 303 (2011) (REFEREED), arXiv:1004.1261, Lemma 2.4: for TWO eigenvalues of a finite box the gradients |psi|^2, |psi'|^2 are quantitatively different, if d = 1, or if |E-E'| > 2d. C. Shirley, arXiv:1409.8376, extends this to other models with d = 1.
- Part (a): B. Simon, Cyclic vectors in the Anderson model, Rev. Math. Phys. 6 (1994) (REFEREED; I know it through the descriptions in the papers named below): in the localized regime every delta_x is cyclic for H almost surely. For pure point spectrum this says exactly that the
  spectrum is simple and that no eigenfunction vanishes at x. V. Jaksic, Y. Last, Invent. Math. 141 (2000) 561-577 (REFEREED; Theorem 1.1 read in the authors' version): for independent absolutely continuous V_n the spectral measures of delta_x and delta_y are almost surely equivalent, without localization. Together with the
  simplicity of the singular spectrum (Jaksic-Last, Duke 2006, quoted by Naboko-Nichols-Stolz) this contains (a). So (a) is known; the proof in Section 2 is included because it is short and uses the same Lemma 1. Finite volume: E. Guerrero Alvarez, O. Lindblad, Anal. Math. Phys. 16, 141 (2026) (REFEREED), arXiv:2512.00278, Theorem 1.1 (simple spectrum and non-vanishing eigenvectors on finite graphs, for all but
  finitely many couplings, with probability 1); they do not treat linear independence of squares or relations between eigenvalues. Simplicity: A. Klein, S. Molchanov, J. Stat. Phys. 122 (2006), arXiv:math-ph/0503061; S. Naboko, R. Nichols, G. Stolz, Ark. Mat. 51 (2013), arXiv:1001.3440, Theorem 1; M. Aizenman, S. Warzel,
  Random Operators, GSM 168 (2015), Theorem 5.8. Spectral averaging: the same book, Theorem 5.4; B. Simon, T. Wolff, CPAM 39 (1986).
- Generic (Baire category) statements for operators with discrete spectrum: Y. Privat, M. Sigalotti, ESAIM COCV 16 (2010), arXiv:0809.2889 (the squares of the Dirichlet eigenfunctions are linearly independent and the spectrum is non-resonant for generic domains); P. Mason, M. Sigalotti, Comm. PDE 35 (2010),
  arXiv:0911.5650, Proposition 3.2 (non-resonant spectrum for generic potentials). There the eigenvalues are isolated and analytic perturbation theory applies. These papers do not treat dense point spectrum or almost sure statements.
- A. Rivkind, Y. Krivolapov, S. Fishman, A. Soffer, J. Phys. A 44 (2011) 305206 (REFEREED), arXiv:1102.2109: lower bound C e^{-bN} for the distance of two eigenvalues, d = 1, N sites; for combinations of more eigenvalues they refer to Aizenman-Warzel.
- Quasi-periodic solutions for random V: Bourgain-Wang; W. Liu, W.-M. Wang, Comm. Math. Phys. 405 (2024), arXiv:2201.00173 (potentials in a set of probability >= 1-eta, tangential sites far apart); J. Geng, Y. Sun, W.-M. Wang, J. Math. Phys. 64 (2023) 032701 (abstract read only: "We fix the random potential V in a good set");
  W.-M. Wang, Canad. Math. Bull. (2026), doi 10.4153/S0008439526102884 (first page read). All of these are statements on sets of potentials of large, not full, probability, and for finitely many frequencies.
Searches (22 December 2026): rational independence, non-resonance, Diophantine properties, joint distribution, distinct profiles, for eigenvalues of the Anderson model. No statement like (b) for m >= 3 (or m = 2, d >= 2 without a condition on E-E'), and no statement like (c) for m >= 2 or Corollary 2 was found.

New, as far as we know: (b), (c), Corollary 2. Lemma 1 is elementary; for one parameter it is known (spectral averaging).

What this settles. (Q1) for finite sets of eigenvalues: with probability one every finite set of distinct eigenvalues of H is Diophantine with the best possible range of exponents (tau > m-1), in every dimension and for every eps != 0. The profiles question of Aizenman-Warzel and Fishman-Krivolapov-Soffer in
its qualitative form.
What stays open. (1) Explicit lower bounds: how small can |k.E| be for m eigenvalues with localization centres in a box of side L, or on an event of probability 1-eta? A KAM construction of almost-periodic solutions (infinitely many frequencies) needs such information. (2) Almost-periodic solutions of the
non-linear equation (P218 itself). (3) Potentials with singular laws (for example Bernoulli) are not treated. (Independence is used only in this form: the conditional law of V on finitely many sites, given V at the other sites, is absolutely
continuous. So the theorem holds for all random fields with this property.) (4) The continuum model: Lemma 1 applies (W_k = the single-site potentials), but (b) must be replaced by the linear independence of
the numbers <psi_j,W_k psi_j>, which is not proved here.

## 6. Checks

- code/check_box_lemma.py (sympy, exact): formula (3.5), the degrees of q_l and the two coefficients in (3.6), for d = 1 (l <= 4), d = 2, 3 (l <= 3). Output in code/check_box_lemma.out; all differences are 0.
- Example for the necessity of a random V in (b): for V = 0 on Z^d there are no eigenvalues, but on a finite path with V = 0 the eigenfunctions of E and -E have the same squares. For two sites with V_1 = V_2 the squares of the two eigenfunctions agree. Both are null sets of potentials.
- Lemma 3 by hand for d = 1, m = 2, s = (1,-1): (3.3) says psi_2(x) = tau_x psi_1(x), tau_x in {1,-1}. The two equations at x give: tau_x tau_{x+1} = tau_x tau_{x-1} = 1 is impossible (E_1 != E_2); if both products are -1, then v_x = (E_1+E_2)/2; if exactly one is -1, at x+1 say, then
  psi_1(x+1) = -((E_2-E_1)/(2 eps)) psi_1(x). In the third case the next site x+1 is of one of the last two types as well, so on a path of length L at least a fixed fraction of the sites carries one additional equation, with only 6 free parameters (E_j and two initial values for each j): a null set for L large, as stated.
- Test of Lemma 1 on a trivial case: h = C^2, A = 0, W_k = the two coordinate projections: E = t, M = identity.
- code/check_rank.py (floating point, illustration only): for random V on boxes with 12 to 27 sites the full matrix (|psi_j(x)|^2) has positive smallest singular value; for V = 0 on a path it is singular.
