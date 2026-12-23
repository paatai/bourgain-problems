# CONSTRUCTOR, target P035: a reduction for the Dunford-Pettis property of the biduals (version 3, 17:12 UTC, 22 December 2026)

CHANGES of version 3 against version 2 (CONSTRUCTOR-v2.md, sha256 ed72471b..., written at 16:44; its heading says 16:50 by mistake), as required by AUDIT.md, Section 6, fix 3: only the credit for (C) in Section 1 and the last paragraph of Section 6.
CHANGES of version 2 against version 1 (CONSTRUCTOR.md of 16:30 = audit/CONSTRUCTOR-frozen-1630.md, sha256 53721580...): only the credits (end of Section 1, last paragraph of Section 6), because the decompositions (A) and (B) were
found in the literature in dual form. In both steps all statements and proofs (Sections 2-5, 7) are unchanged.
AUDIT: AI-generated proof, audited by another AI agent (AUDIT.md), who found no gap; not refereed, not checked by a human.

STATUS. This file proves a REDUCTION. It does not decide the Dunford-Pettis property (DPP) for any of Bourgain's spaces. See Section 6.

A Banach space X has the DPP if x_n -> 0 weakly in X and y_n -> 0 weakly in X^* imply <x_n, y_n> -> 0.
D = open unit disc, T = circle, B_d = open unit ball of C^d, d >= 1, k >= 1. A(.) = functions continuous on the closed domain and analytic inside.

## 1. Statement

THEOREM. Let d >= 1, k >= 1.
 (A) C^(k)(T^d)^** is isomorphic to W^{k,inf}(T^d) (+) Z, where Z is complemented in a space L^inf(Omega; C^q).
 (B) A(D^d)^** is isometric to the l_inf-sum, over all subsets V of {1,...,d}, of the spaces H^inf(D^{d-|V|}; L_V), where L_V is a commutative von Neumann algebra (an L^inf-space) and
     H^inf(D^m; L) is the space of bounded functions G : D^m -> L for which <G(.),l> is analytic for every l in the predual of L. The term V = empty set is H^inf(D^d), the term V = {1,...,d} is an L^inf-space.
 (C) A(B_d)^** is isometric to H^inf(B_d) (+)_inf L, L a commutative von Neumann algebra.
COROLLARY. C^(k)(T^d)^** has the DPP if and only if W^{k,inf}(T^d) has it; A(D^d)^** has the DPP if and only if H^inf(D^d) has it; A(B_d)^** has the DPP if and only if H^inf(B_d) has it.

CREDIT (quotations in NOTE.md, Section 1). The three decompositions are known, (A) and (B) in dual form, (C) in exactly this form:
 - (B): J. Bourgain, Some results on the bidisc algebra, Asterisque 131 (1985), 279-298, Lemma 24 (p. 296): A(D^d)^* is the direct sum over S in {1,...,d} of the projective tensor products Q_S ^(x) B_{S^c}, where Q_S = L^1(T^S)/A(D^S)_perp
   and B_V is the band of all measures on T^V which are singular to every measure in A(D^V)^perp. The dual of Q_S ^(x) B_V is L(B_V, H^inf(D^S)) = H^inf(D^S; B_V^*), and B_V^* = L_V. So (B), up to isomorphism, is the dual statement of
   Bourgain's Lemma 24. The proof below is different (idempotents in the algebra A(D^d)^**, no peak sets) and gives the isometric form.
 - (A): Bourgain, Studia Math. 77 (1984), p. 253, Remark 2, announces without proof that C^(k)(T^d)^* = S (+) L with S separable and L an L^1(mu)-space.
 - (C): T. W. Gamelin - S. V. Kislyakov, Uniform algebras as Banach spaces, ESI preprint 710 (1999), Theorem 4.3: for a class of domains that contains the strictly pseudoconvex domains with smooth boundary, A(D)^** is isometrically isomorphic to the
   direct sum of H^inf(D) and an L^inf-space; for the ball this is (C). Also K. R. Davidson - M. Hartz, J. Eur. Math. Soc. 25 (2023), 2391-2434, Theorem 5.1 (read in arXiv:2003.14341): A(H)^** = Mult(H) (+)_inf W_s with a commutative von Neumann algebra W_s;
   the Hardy space on the ball gives (C). Both go back to G. M. Henkin's theorem on the measures orthogonal to A(B_d). The proof below is included because it is short.
The Corollary (the equivalences for the DPP) was not found in the sources that could be read. It is immediate from (A) and (C); for the polydisc it needs the Lemmas 5.5-5.7. d = 1 is included only for completeness.

## 2. Conventions and two facts

For a compact metrizable space S let N(S) = C(S)^** = M(S)^*. Take a maximal family of mutually singular probability measures mu_g on S; then M(S) is the l_1-sum of the L^1(mu_g) and N(S) is the l_inf-sum of the
L^inf(mu_g). With pointwise product N(S) is a commutative C*-algebra (a commutative von Neumann algebra); multiplication is separately weak* continuous (each functional is an l_1-sum of L^1-functions), C(S) is a weak* dense
subalgebra. "Projection" means self-adjoint idempotent. "An L^inf-space" means a space e N(S), e a projection. If X is a closed subspace of C(S), then X^** is identified, isometrically, with the weak* closure of X in N(S), and
every F in X^** is the weak* limit of a net f_b in X with ||f_b|| <= ||F|| (Goldstine). If X = A is a subalgebra, then A^** is a subalgebra: for f in A, F = lim f_b in A^** we have f F = lim f f_b in A^**, and then for G = lim g_b
in A^**, G F = lim g_b F in A^**. All nets below are bounded.

FACT 1. Let Z be a weak* closed subspace of N(S) with phi Z in Z for all phi in C(S). Then Z = e N(S) for a projection e.
Proof. For F in Z the set {G in N(S) : G F in Z} is weak* closed and contains C(S), hence is N(S). So Z is an ideal. Let 1_g be the unit of L^inf(mu_g). Z_g = 1_g Z is contained in Z and is a weak* closed ideal of L^inf(mu_g). Let E
be a set of maximal mu_g-measure among the sets {f != 0}, f in Z_g (the maximum is attained: for f_n in Z_g with ||f_n|| <= 1 the function sum 2^{-n} |f_n|^2 = sum 2^{-n} conj(f_n) f_n is in Z_g). Let {f != 0} = E, f in Z_g. Then
1_{|f| > 1/m} = f . (conj(f)/|f|^2) 1_{|f|>1/m} is in Z_g and tends weak* to 1_E, so 1_E is in Z_g. By maximality every element of Z_g vanishes a.e. off E. So Z_g = 1_E L^inf(mu_g). Let e be the family of these 1_E. Every element of
e N(S) is a weak* limit of finite sums of elements of the Z_g, so e N(S) is contained in Z, and the reverse inclusion is clear. QED

FACT 2. Let B be a weak* closed subspace of N(S). There is a largest projection e with e N(S) contained in B.
Proof. Z = {F in N(S) : F N(S) contained in B} is weak* closed and an ideal. By Fact 1, Z = e N(S). If p N(S) is in B then p is in Z, so p <= e. QED

Permanence of the DPP used below: it passes to complemented subspaces, to isomorphic spaces and to finite direct sums; C(K)-spaces, in particular L^inf-spaces, have it (Grothendieck).

## 3. The smooth spaces: proof of (A)

Let m be the number of multi-indices a with |a| <= k, q the number of those with |a| = k. X = C^(k)(T^d) is embedded in C(T^d)^m by Ef = (D^a f)_{|a| <= k}; E is an isomorphism onto a closed subspace (this is the norm of X). Put
N = N(T^d). X^** is the weak* closure of E(X) in N^m; for G in X^** let G_a be its components.
Step 1. For G in X^** put (RG)(x) = <G_0, delta_x>, x in T^d. Let f_b be a bounded net in X with E f_b -> G weak*. Then f_b(x) -> (RG)(x) for all x. A bounded set of C^(k) is relatively compact in C^(k-1) (Arzela-Ascoli), so f_b -> RG
in the norm of C^(k-1), and the derivatives of RG of order k-1 are Lipschitz with constant <= C ||G||. So R maps X^** boundedly into W^{k,inf} = W^{k,inf}(T^d). Fix a smooth approximate identity chi_r (r -> 0) and an ultrafilter U
converging to r = 0; for f in W^{k,inf} let Sf be the weak* limit along U of E(f * chi_r) (bounded in X). S is linear and bounded and RSf = f, because f * chi_r -> f uniformly. Hence X^** = S(W^{k,inf}) (+) Z with Z = ker R, and S is an
isomorphism onto its range.
Step 2. Z is an N-module. Let G be in Z, f_b as in Step 1. Then f_b -> 0 in C^(k-1), so G_a = 0 for |a| < k. Let phi be smooth. By the Leibniz rule D^a(phi f_b) = phi D^a f_b + (terms with derivatives of f_b of order < k), |a| = k, and
the terms in brackets tend to 0 uniformly; for |a| < k, D^a(phi f_b) -> 0 uniformly. So phi f_b is a bounded net in X and E(phi f_b) -> phi G weak*. Hence phi G is in X^**, and R(phi G)(x) = lim phi(x) f_b(x) = 0. So phi G is in Z for
smooth phi, hence for phi in C(T^d) by norm approximation. Z is weak* closed (X^** is, and G -> <G_0, delta_x> is weak* continuous). For fixed G in Z the map N -> N^m, phi -> phi G, is weak* continuous, and C(T^d) is weak* dense in N. So N Z is in Z.
Step 3. A weak* closed N-submodule Z of N^q is the range of a bounded projection N^q -> N^q. As 1_g Z is contained in Z and Z is weak* closed, Z is the l_inf-sum of the Z_g = 1_g Z, contained in L^inf(mu; C^q), mu = mu_g. Let H be the closure
of Z_g in L^2(mu; C^q). H is invariant under multiplication by L^inf(mu), so the orthogonal projection onto H commutes with these multiplications; therefore it is given by a measurable matrix function P_g(w), an orthogonal projection of C^q for
a.e. w. If h is in H and bounded, choose h_n in Z_g with h_n -> h in L^2 and a.e.; by Egorov there are sets A_j with mu(A_j^c) -> 0 on which h_n -> h uniformly; 1_{A_j} h_n is in Z_g, so 1_{A_j} h is in Z_g (norm limit), and h is the weak* limit
of 1_{A_j} h. So Z_g = H cap L^inf(mu; C^q) = P_g L^inf(mu; C^q). The operator (h_g)_g -> (P_g h_g)_g is a bounded projection of N^q onto Z. By Step 2, Z is contained in N^q (the components with |a| = k). This proves (A) with L^inf(Omega; C^q) = N^q. QED

Corollary for C^(k): N^q is isomorphic to a C(K)-space, so Z has the DPP. Hence C^(k)(T^d)^** has the DPP iff W^{k,inf}(T^d) has it.

## 4. The ball: proof of (C)

Let S be the unit sphere, sigma its normalized measure, A = A(B_d) as a subalgebra of C(S), N = N(S), <z,w> = sum z_j conj(w_j). d >= 1. For z in B_d let P_z be the Euclidean Poisson kernel; P_z sigma represents evaluation at z on A. For F in A^**
put (RF)(z) = <F, P_z sigma>. If f_b -> F weak*, f_b in A, ||f_b|| <= ||F||, then f_b(z) -> (RF)(z) for all z in B_d; so RF is in H^inf(B_d) (Montel), ||RF|| <= ||F||, and R is multiplicative on A^** (multiplicative on A, then two weak* limits).
Z = ker R is weak* closed.
CLAIM. conj(zeta_j) Z is contained in Z, j = 1..d.
For z in the closed ball and zeta in S, zeta != z, put k_z(zeta) = (conj(zeta_j) - conj(z_j)) (1 - <z,zeta>)^{-d}. From |zeta - z|^2 <= 2 - 2 Re <z,zeta> we get |k_z(zeta)| <= 2 |1 - <z,zeta>|^{1/2-d}. Moreover
  sigma{ zeta : |1 - <z,zeta>| < t } <= C t^d for all |z| <= 1, t > 0.                                                          (4.1)
(For |z| = 1 we may take z = e_1. For d >= 2, zeta_1 has the density c_d (1-|w|^2)^{d-2} in the unit disc, and |1-w| < t implies 1-|w|^2 <= 2t; the area is at most pi t^2. For d = 1 it is the length of an arc. If |z| < 1 and |1-<z,zeta>| < t, then
1-|z| < t and |1 - <z/|z|, zeta>| < 2t; for t >= 1/2 there is nothing to prove.) Summing over dyadic shells, int_{|1-<z,zeta>| < t} |k_z| d sigma <= C t^{1/2} for all |z| <= 1. So the k_z, |z| <= 1, are uniformly integrable; if z_n -> z then
k_{z_n} -> k_z a.e.; hence z -> k_z is continuous from the closed ball to L^1(sigma) and {k_z} is norm compact in L^1(sigma).
For f in A and z in B_d let h(z) = int conj(zeta_j) f(zeta) (1-<z,zeta>)^{-d} d sigma(zeta), an analytic function. By Cauchy's formula f(z) = int f(zeta) (1-<z,zeta>)^{-d} d sigma(zeta), so
  h(z) = conj(z_j) f(z) + int k_z f d sigma,   z in B_d.
The right side is continuous on the closed ball. So h is in A and on S we have h = conj(zeta_j) f + Ef, (Ef)(z) = int k_z f d sigma.
Now let F be in Z, f_b -> F weak*, f_b in A, ||f_b|| <= ||F||. Then int f_b P_z d sigma = f_b(z) -> 0 for all z in B_d. The P_z span a dense subspace of L^1(sigma), so int f_b g d sigma -> 0 for all g in L^1(sigma), and uniformly for g in the
norm compact set {k_z}. So ||E f_b|| -> 0. The functions h_b belonging to f_b form a bounded net in A, and h_b -> conj(zeta_j) F weak*. So conj(zeta_j) F is in A^**, and R(conj(zeta_j) F)(z) = lim h_b(z) = 0, because
conj(zeta_j)(1-<z,zeta>)^{-d} is in L^1(sigma). This proves the claim.
Also zeta_j Z is in Z, because R is multiplicative. So Z is invariant under multiplication by polynomials in zeta, conj(zeta), hence by C(S). By Fact 1, Z = e N. As e is in A^**, A^** = e N (+)_inf (1-e) A^**. R is injective on (1-e)A^**. For g in
H^inf(B_d) let F be a weak* limit along an ultrafilter r -> 1 of g(r .) in A; ||F|| <= ||g||, RF = g and R((1-e)F) = g. So R is an isometry of (1-e)A^** onto H^inf(B_d). QED

## 5. The polydisc: proof of (B)

5.1. Notation. [d] = {1,...,d}. For U contained in [d]: T^U, D^U are the products over U (one point if U is empty), A_U is the closure in C(T^U) of the analytic polynomials in z_i, i in U; it is A(D^U). N_U = N(T^U); A_U^** = weak* closure of A_U in N_U.
For V contained in U the second adjoint of the inclusion C(T^V) -> C(T^U), f -> f(zeta_V), is a weak* continuous, isometric, unital *-homomorphism N_V -> N_U; it maps A_V^** into A_U^**. We regard N_V as a subalgebra of N_U and A_V^** as a subset of
A_U^**; this is consistent for V in V' in U. For empty V: N_V = A_V = A_V^** = C.
e_U = the largest projection e in N_U with e N_U contained in A_U^** (Fact 2). e_empty = 1.

(5.1) e_V e_{V'} <= e_{V u V'}.
Proof. U = V u V'. {G in N_U : e_V e_{V'} G in A_U^**} is a weak* closed subspace. It contains each monomial prod_{i in U} zeta_i^{n_i}, n_i in Z: write it as g g' with g in C(T^V), g' in C(T^{V'}); then e_V g is in A_V^**, e_{V'} g' is in A_{V'}^**, both
are in the algebra A_U^**. So it contains C(T^U), hence it is N_U. Now use that e_U is the largest such projection.

(5.2) For V in U put Q_V^U = e_V prod_{V' : V strictly in V' in U} (1 - e_{V'}). These projections are in A_U^**, and for fixed U the Q_V^U, V in U, are mutually orthogonal with sum 1. Q_U^U = e_U.
Proof. They are in A_U^** since all e_{V'} are. Let q be an atom of the finite Boolean algebra generated by the e_V, V in U. The family {V : q <= e_V} contains the empty set and is closed under unions by (5.1). So it has a largest element V(q). For V in U:
q <= Q_V^U iff q <= e_V and q <= 1-e_{V'} for all V' strictly containing V, iff V = V(q). The atoms have sum 1. QED

5.2. Evaluation. Let V in U, W = U \ V, z in D^W. For f in C(T^U) let (Phi_z f)(zeta_V) = int_{T^W} f(zeta_V, zeta_W) prod_{i in W} P_{z_i}(zeta_i) dm(zeta_W) (Poisson kernels). Denote the second adjoint N_U -> N_V also by Phi_z. It is weak* continuous,
contractive, unital, and N_V-linear: Phi_z(G F) = G Phi_z(F), G in N_V, F in N_U (true for continuous functions; then take weak* limits in G and in F). On A_U it is f -> f(. , z), so it maps A_U into A_V and is multiplicative there; hence it maps A_U^**
into A_V^** and is multiplicative on A_U^** (weak* limits in each factor). Phi_z(zeta_i) = z_i for i in W. If W is empty, Phi_z = identity.

(5.3) If V' in U is not contained in V, then Phi_z(e_{V'}) = 0. Hence e_V Phi_z(Q_V^U) = e_V.
Proof. Take i in V' \ V. conj(zeta_i) e_{V'} is in e_{V'} N_{V'}, which is contained in A_{V'}^** and so in A_U^**. By multiplicativity on A_U^**, Phi_z(e_{V'}) = Phi_z(zeta_i) Phi_z(conj(zeta_i) e_{V'}) has norm <= |z_i| < 1. But it is an idempotent in the
commutative C*-algebra N_V. So it is 0. Every V' strictly containing V is not contained in V, and Phi_z(e_V) = e_V by N_V-linearity; so e_V Phi_z(Q_V^U) = e_V e_V prod (1 - 0) = e_V.

(5.4) For F in A_U^** and l in M(T^V) the function z -> <Phi_z(F), l> is analytic on D^W and bounded by ||F|| ||l||.
Proof. F = lim f_b, f_b in A_U, ||f_b|| <= ||F||. The functions z -> int f_b(zeta_V, z) dl are analytic, bounded by ||F|| ||l||, and converge pointwise; by Montel's theorem the limit is analytic.

5.3. PROPOSITION. Let V in U, F in A_U^**, and e_V Phi_z(F) = 0 for all z in D^{U\V}. Then Q_V^U F = 0.
Proof. V is fixed; induction on m = |U \ V|. If m = 0, then Phi_z = identity, Q_V^V = e_V, and there is nothing to prove. Let m >= 1, W = U \ V, Q = Q_V^U, and
  Z = { F in A_U^** : F = QF, e_V Phi_z(F) = 0 for all z in D^W }.
Z is a weak* closed subspace. If F is as in the Proposition then QF is in A_U^** and e_V Phi_z(QF) = e_V Phi_z(Q) Phi_z(F) = e_V Phi_z(F) = 0, so QF is in Z. So it is enough to show Z = 0.
(a) zeta_i Z is in Z for i in U: Phi_z(zeta_i F) = Phi_z(zeta_i) Phi_z(F).
(b) conj(zeta_i) Z is in Z for i in V: F = QF = e_V F, so conj(zeta_i) F = (conj(zeta_i) e_V) F, and conj(zeta_i) e_V is in A_V^**, contained in A_U^**. So conj(zeta_i) F is in A_U^**; it is fixed by Q; and e_V Phi_z(conj(zeta_i) F) = conj(zeta_i) e_V Phi_z(F) = 0.
(c) conj(zeta_i) Z is in Z for i in W. Let U' = U \ {i}, W' = W \ {i}, and let Psi : N_U -> N_{U'} be the map of 5.2 for the pair U' in U and the point 0 in D^{{i}}. For f in A_U, Psi f = f|_{z_i = 0}, and conj(zeta_i)(f - Psi f) is the boundary function of
(f - f|_{z_i=0})/z_i, which is in A_U. By weak* continuity conj(zeta_i)(F - Psi F) is in A_U^** for every F in A_U^**. Let F be in Z and F0 = Psi F, an element of A_{U'}^**. For z' in D^{W'} the map Phi_{z'} (for V in U') composed with Psi is Phi_{(z',0)}
(for V in U), by Fubini on C(T^U) and weak* continuity. So e_V Phi_{z'}(F0) = 0 for all z' in D^{W'}, and by the induction hypothesis for V in U', Q_V^{U'} F0 = 0. Now Q = Q_V^{U'} prod (1 - e_{V'}), the product over all V' in U with V in V' and i in V'. So Q F0 = 0,
and   conj(zeta_i) F = Q conj(zeta_i) F = conj(zeta_i) Q F0 + Q conj(zeta_i)(F - Psi F) = Q conj(zeta_i)(F - Psi F)   is in A_U^**.
Put G = conj(zeta_i) F. Then QG = G and z_i e_V Phi_z(G) = e_V Phi_z(zeta_i) Phi_z(G) = e_V Phi_z(zeta_i G) = e_V Phi_z(F) = 0. So e_V Phi_z(G) = 0 when z_i != 0, and by (5.4) (applied to the functionals l e_V) for all z in D^W. So G is in Z.
By (a), (b), (c), Z is invariant under multiplication by trigonometric polynomials, hence by C(T^U). By Fact 1, Z = e N_U with a projection e. Since e N_U = Z is contained in A_U^**, e <= e_U. Since e is in Z, e = Qe, so e <= Q. As m >= 1, the factor 1 - e_U occurs in Q, so
Q e_U = 0. Hence e = 0 and Z = 0. QED

5.4. Proof of (B). Put L_V = e_V N_V, V in [d]; it is a commutative von Neumann algebra with predual e_V M(T^V). Write A = A_{[d]}, Q_V = Q_V^{[d]}, W = [d] \ V. For F in A^** put (R_V F)(z) = e_V Phi_z(F), z in D^W. By (5.4), R_V is a contraction from A^** to
H^inf(D^W; L_V), and R_V(F) = R_V(Q_V F) by (5.3). By (5.2), A^** is the l_inf-sum of its subspaces Q_V A^** = {F in A^** : F = Q_V F}. So it is enough to show: R_V maps Q_V A^** isometrically onto H^inf(D^W; L_V). It is a contraction and it is injective by 5.3. So let
G be in H^inf(D^W; L_V), ||G|| <= 1; we need F in Q_V A^** with ||F|| <= 1, R_V F = G.
For a multi-index a in N_0^W let G_a in N_V be the functional which assigns to l in M(T^V) the a-th Taylor coefficient of the function <G(.), l>. This function is bounded by ||l||, so ||G_a|| <= 1; and G_a = e_V G_a. So G(z) = sum_a G_a z^a, norm convergent for z in D^W.
For 0 < r < 1 put G^r = sum_a r^{|a|} G_a zeta_W^a in N_{[d]} (norm convergent). G_a is in e_V N_V, contained in A_V^**, contained in A^**; and zeta_W^a is in A. So G^r is in A^**. Norm: let chi be a character of the commutative C*-algebra N_{[d]}, omega its restriction to
N_V, w_i = chi(zeta_i) for i in W; |w_i| = 1. Then chi(G^r) = sum_a r^{|a|} omega(G_a) w^a = omega(G(r w)), so |chi(G^r)| <= ||G(rw)|| <= 1. Hence ||G^r|| <= 1. Also Phi_z(G^r) = sum_a r^{|a|} G_a z^a = G(rz) by N_V-linearity and continuity.
Let F be a weak* limit of Q_V G^r along an ultrafilter r -> 1. F is in Q_V A^**, ||F|| <= 1, and (R_V F)(z) = lim e_V Phi_z(Q_V G^r) = lim e_V Phi_z(Q_V) Phi_z(G^r) = lim e_V G(rz) = G(z). QED

5.5. LEMMA. Let L = e N(S) be an L^inf-space as in Section 2 and m >= 0. There is a set Gamma such that H^inf(D^m; L) is isometric to a 1-complemented subspace of l_inf(Gamma; H^inf(D^m)).
Proof. L is an l_inf-sum of spaces L^inf(mu), mu in a set M of probability measures or restrictions of them; normalize them. For mu in M let Gamma_mu be the set of measurable sets E (mod null sets) with mu(E) > 0, and Gamma the disjoint union. For G in H^inf(D^m; L) put
(jG)_E(z) = mu(E)^{-1} int_E G(z) d mu, E in Gamma_mu. These functions are analytic and bounded by ||G||, so j is a contraction into l_inf(Gamma; H^inf(D^m)). Conversely, for g = (g_E) let (Pg)(z) be the element of L whose L^inf(mu)-component is the weak* limit of
sum_{E in pi} g_E(z) 1_E along an ultrafilter that contains, for each finite measurable partition pi_0, the set of all partitions refining pi_0. ||Pg|| <= ||g||. For h in L^1(mu), <(Pg)(z), h> is the limit of sum_{E in pi} g_E(z) int_E h d mu; these are analytic functions of z
bounded by ||g|| ||h||_1, so the limit is analytic; elements of the predual of L are norm convergent sums of such h. So P is a contraction into H^inf(D^m; L). PjG = G, because the averages of G(z) over the partitions pi tend to G(z) in L^1(mu). QED

5.6. LEMMA. Let X be the dual of a separable Banach space. If l_inf(N; X) has the DPP, then l_inf(Gamma; X) has the DPP for every set Gamma.
Proof. Let f_n -> 0 weakly in l_inf(Gamma; X), ||f_n|| <= 1, and y_n -> 0 weakly in the dual. The unit ball B of X with the weak* topology is compact and metrizable, hence so is B^N. Let theta(g) = (f_n(g))_n in B^N, g in Gamma. Choose a sequence g_1, g_2, ... in Gamma such that
{theta(g_k)} is dense in theta(Gamma). For g in Gamma let U_g be an ultrafilter on N along which theta(g_k) -> theta(g). Put (E u)(g) = weak*-lim_{k -> U_g} u(k) for u in l_inf(N; X), and (r f)(k) = f(g_k) for f in l_inf(Gamma; X). E and r are linear contractions and E r f_n = f_n for
all n. r f_n -> 0 weakly and E^* y_n -> 0 weakly. So <f_n, y_n> = <E r f_n, y_n> = <r f_n, E^* y_n> -> 0. QED

5.7. LEMMA. l_inf(N; H^inf(D^m)) is isomorphic to a complemented subspace of H^inf(D^{m+1}), m >= 0.
Proof. Replace the last disc by the half plane P = {Im w > 0} (Cayley transform). Let L = 32, w_j = i L^j, e_j(w) = 4 i L^j w (w + i L^j)^{-2}, j >= 1. For w in P, |w + iL^j|^2 >= |w|^2 + L^{2j}, so |e_j(w)| <= 4 min(L^j/|w|, |w|/L^j) and sum_j |e_j(w)| <= 16, the sum being uniformly
convergent on compact sets. So (T g)(z,w) = sum_j e_j(w) g_j(z) defines a bounded operator from l_inf(N; H^inf(D^m)) to H^inf(D^m x P). Let (S f)_k(z) = f(z, w_k). Then (S T g)_k = sum_j e_j(w_k) g_j with e_j(w_k) = 4 L^{j+k} (L^j + L^k)^{-2}, which is 1 for j = k and at most
4 L^{-|j-k|} for j != k. So ||ST - id|| <= 8/(L-1) < 1, ST is invertible, T is an isomorphism onto its range and T (ST)^{-1} S is a projection onto this range. QED

5.8. Corollary for the polydisc. If A(D^d)^** has the DPP then so has the summand H^inf(D^d) (V empty). Conversely let H^inf(D^d) have the DPP. The summand V = [d] is an L^inf-space. Let V be neither empty nor [d], m = d - |V|, so 1 <= m <= d-1. H^inf(D^{m+1}) is complemented in
H^inf(D^d) (functions of the first m+1 variables; put the other variables equal to 0). By 5.7, l_inf(N; H^inf(D^m)) is complemented in H^inf(D^d), so it has the DPP. H^inf(D^m) is a weak* closed subspace of L^inf(T^m), so it is the dual of a separable space (a quotient of L^1(T^m)). By 5.6
and 5.5, H^inf(D^m; L_V) has the DPP. The l_inf-sum in (B) is finite. So A(D^d)^** has the DPP. QED

## 6. What this does and does not settle

Settled: Bourgain's question for the BIDUALS is the same question for the concrete spaces H^inf(B_d), H^inf(D^d), W^{k,inf}(T^d). In each family the "singular part" of the bidual is harmless. In particular
 - the first smooth case C^(1)(T^2)^** is exactly the question whether the space Lip(T^2) of Lipschitz functions has the DPP;
 - no counterexample for A(D^d)^** can come from the pieces of the bidual that live over singular sets of T^V x T^W, unless H^inf(D^d) itself fails the DPP.
NOT settled: whether any of the spaces H^inf(B_d), H^inf(D^d) (d >= 2), W^{k,inf}(T^d) (d >= 2), and hence any of the biduals, has the DPP. The theorem gives no new information about the DPP of these spaces. P035 stays open for every d >= 2.
Not claimed: priority for the decompositions. They are known: (A) Bourgain 1984 (announced), (B) Bourgain 1985, Lemma 24 (up to isomorphism), (C) Gamelin-Kislyakov 1999/2001, Davidson-Hartz 2023. The Corollary was not found in the sources that could be read; T. Gamelin - B. Cole (tight uniform algebras,
J. Funct. Anal. 46 (1982)) and J. Cima - R. Timoney (1987) could not be read.

## 7. Where a referee should look first

 1. (5.3): multiplicativity of Phi_z is used only on A_U^**, never on N_U; the elements e_{V'} and conj(zeta_i) e_{V'} are in A_U^** by the definition of e_{V'}.
 2. 5.3(c): the induction hypothesis is used for the same V and U' = U \ {i}; Q_V^U is a multiple of Q_V^{U'}.
 3. (5.2): the Q_V are a partition of 1 only because of (5.1); without (5.1) two maximal sets V could occur over the same atom.
 4. 5.6: no property of X except the metrizability of its ball is used; the DPP is a statement about sequences, which is why countable index sets suffice.
