# strong-elton: CONSTRUCTOR (P371 = Bourgain-Lewko Problem 10.5)

Claim type: PARTIAL-CLAIM. Worker-generated (AI), unrefereed, written 2026-12-21. Novelty: not found in the
sources checked (BL Section 10; OpenAlex citers of BL; MathOverflow 220321; web searches listed in LOG.md). It is
elementary, so it may be known to experts.

## 0. Problem and notation

BL Problem 10.5 (verbatim on the sheet). Let x_1..x_n be unit vectors in a Banach space X with
    (RS_gamma)   gamma * sum_i |l_i| <= E || sum_i l_i eps_i x_i ||     for all scalars l_1..l_n,
where eps_1..eps_n are independent uniform signs. Are there M(gamma) and beta(gamma) > 0, independent of n and X, and
a partition [n] = A_1 u ... u A_M such that every A_j is beta-good, i.e.
    || sum_{i in A} l_i x_i || >= beta * sum_{i in A} |l_i|      for all scalars l ?

Write |l|_1 = sum |l_i|. Scalars are real or complex unless a statement says "real".

## 1. Statements

**Theorem 1 (L1 case).** Let (Omega, mu) be a measure space and x_1..x_n in L_1(mu) with ||x_i||_1 = 1, satisfying
RS_gamma for some gamma in (0,1]. Then [n] can be partitioned into at most ceil(8/gamma^2) sets A, each satisfying
||sum_{i in A} l_i x_i||_1 >= (gamma^2/4) * sum_{i in A} |l_i| for all scalars l. (By Proposition 3 the order
gamma^{-2} of the number of sets is optimal.)

**Corollary 2 (subspaces of L1).** Let X be a Banach space and x_1..x_n unit vectors in X satisfying RS_gamma.
Suppose there is a linear map T: span{x_i} -> L_1(mu) with ||y|| <= ||Ty|| <= d||y|| for all y in span{x_i}. Then
[n] can be partitioned into at most ceil(8d^2/gamma^2) sets, each gamma^2/(4d^3)-good in X. In particular the
conclusion of 10.5 holds, with M and beta depending only on gamma, whenever span{x_i} is isometric to a subspace of
L_1 (for real scalars: whenever the body K = {(f(x_i))_{i<=n} : f in B_{X*}} in R^n is a zonoid), e.g. whenever X
is isometric to a subspace of L_1.

**Proposition 3 (the order gamma^{-2} is needed, already in L1).** For every integer d >= 1 there are unit vectors
x_1..x_m in L_1[0,1] (m = d(d+1)/2) satisfying RS_gamma with gamma = 1/sqrt(3d) such that every partition into
beta-good sets, for any beta > 0, has at least (d+1)/2 parts. Hence any admissible M(gamma) in Theorem 1 (or in
10.5) satisfies M(gamma) >= 1/(6 gamma^2) for gamma <= 1/sqrt(3).

**Proposition 4 (gamma > 1/2 in real L1).** For real scalars and x_i as in Theorem 1 with gamma > 1/2, the whole set
[n] is (2 gamma - 1)-good. The threshold 1/2 is sharp: there are real L1 systems satisfying RS_{1/2} for which [n] is
not beta-good for any beta > 0.

**Remark 5 (contrast with C(K)).** In C(K) no analogue of Proposition 4 holds: for every t >= 2 and n there are unit
vectors in l_infinity^{2^n} satisfying RS_gamma with gamma = 1 - 2exp(-t^2/2) for which [n] is (t/sqrt n)-bad.
(Proof in Section 6.)

**Proposition 6 (Theorem 1 does not transfer through L1-minorants).** Call a linear map J: span{x_i} -> L_1(mu)
an L1-minorant if ||Jy||_1 <= ||y|| for all y. If (x_i) has an L1-minorant J with ||Jx_i||_1 > 0 and
E||sum l_i eps_i J x_i||_1 >= gamma' |l|_1 for all l, then Theorem 1 applied to Jx_i/||Jx_i||_1 gives a partition of
[n] into at most ceil(8/gamma'^2) sets that are gamma'^3/4-good for (x_i). This route cannot prove 10.5: for every
prime power q there are n = q^2+q+1 unit vectors in some l_infinity^N satisfying RS_{3/4} (real scalars) such that
every L1-minorant J has E||sum l_i eps_i J x_i||_1 >= gamma' |l|_1 for all l only if gamma'^2 <= 2 t sqrt(q+1)/q,
where t = sqrt(2 log(8n)); so gamma' = O((log q / q)^{1/4}). (Equivalently: no zonoid Z inside the body K with a
q-independent Rademacher-Sidon constant.) By Proposition 9(a) these systems split into two 1-good sets, so they are
not counterexamples to 10.5; they separate 10.5 from the L1 route.

**Remark 7 (spaces with nontrivial type are trivial).** If X has Rademacher type p > 1 with constant T, i.e.
(E||sum eps_i y_i||^2)^{1/2} <= T (sum ||y_i||^p)^{1/p}, then unit vectors satisfying RS_gamma number at most
n <= (T/gamma)^{p/(p-1)}: take l = (1,...,1) to get gamma n <= E||sum eps_i x_i|| <= T n^{1/p}. So singletons give
M <= (T/gamma)^{p/(p-1)}, beta = 1. In particular 10.5 is trivial in L_p for 1 < p < infinity, and is only of
interest in spaces without nontrivial type; L_1 (Theorem 1) and C(K) (open) are the basic cases.

**Remark 8 (equivalent infinite form).** 10.5 has a positive answer if and only if: for every gamma > 0, every
sequence (x_i)_{i >= 1} of unit vectors in a Banach space with gamma sum |l_i| <= E||sum l_i eps_i x_i|| for all
finitely supported l is a finite union of subsequences each equivalent to the unit vector basis of l_1 (that is,
N = A_1 u ... u A_M with ||sum_{A_j} l_i x_i|| >= beta sum_{A_j} |l_i|, some beta > 0). So 10.5 asks whether
"Rademacher-Sidon implies finite union of l_1-sequences", an abstract analogue of BL Problem 10.4 (P370: "is a
uniformly bounded psi_2 orthonormal system a finite union of Sidon systems?").

**Proposition 9 (dense sign sets).** Let S be a nonempty subset of {-1,1}^n, delta = |S u -S|/2^n, and
x_i(s) = s_i in l_infinity(S). These unit vectors satisfy RS_delta (real scalars). Call A shattered by S if every
pattern in {-1,1}^A is the restriction to A of an element of S u -S; shattered sets are 1-good for real scalars and
1/2-good for complex scalars.
(a) If delta > 1/2, then [n] = A u A^c with A and A^c both shattered.
(b) For every delta > 0, [n] can be partitioned into at most 4 floor(log_2(1/delta)) + 2 shattered sets.
(c) The order log(1/delta) in (b) is necessary: for S = {(1,...,1)} all x_i coincide, delta = 2^{1-n}, and every
beta-good set (beta > 0) is a singleton, so n = log_2(1/delta) + 1 sets are needed.
Part (a) covers the systems of Proposition 6 (delta >= 3/4) and of Remark 5 (delta >= 1 - 2exp(-t^2/2) > 1/2 for
t >= 2). The mechanism of (b) (Proposition 12 below) also covers every "common gate" cube system
f_i(eps) = eps_i g(eps) with g even, 0 <= g <= 1, E g >= gamma: [n] is then a union of at most
4 floor(log_2(2/gamma)) + 2 sets that are gamma/2-good for K = conv{g(eps) eps : eps in {-1,1}^n}.

**Remark 10 (group characters; from the literature, not new).** Let x_1..x_n in C(G) be characters of a compact
abelian group G, repetitions allowed, satisfying RS_gamma for complex scalars. Then [n] splits into at most
floor(1/gamma^2) sets, each beta-good with beta > 0 depending only on gamma. This rests on Rider's theorem that
randomly Sidon sets of characters are Sidon, as stated in BL's introduction ("In 1975 Rider [14] proved that the
Sidon condition (1) is equivalent to the (superficially) weaker Rademacher-Sidon condition (2)") and in Pisier,
arXiv:1602.02430, Section 2 (both fetched and read at those places; Rider's paper itself was not fetched). For
real-valued characters (groups of exponent 2) the same holds for real scalars. Example: sign-set systems
x_i(s) = s_i on S = {(-1)^c : c in C} with C a binary linear code, such as the pair-duplicate system of Section 7.

**Proposition 11 (bodies of large volume).** Real scalars. Let x_1..x_n be unit vectors in X and
K = {(f(x_i))_i : f in B_{X*}}, a compact convex symmetric subset of [-1,1]^n. If vol_n(K) >= delta 2^n, then [n]
can be partitioned into at most 4 floor(log_{4/3}(1/delta)) + 2 sets that are 1/2-good.

**Proposition 12 (chain lemma).** Real scalars. Let K be a compact convex symmetric subset of [-1,1]^n and
0 < beta <= 1 with max_{y in K} |y_i| >= beta for every i; call A beta-good for K if P_A K contains beta[-1,1]^A
(for K as in Proposition 11 this is beta-goodness of A). For A a subset of [n] let d(A) be the fraction of the
sign patterns sigma in {-1,1}^A for which some y in K has sigma_i y_i >= beta for all i in A. If d([n]) > 0, then
[n] can be partitioned into at most 4 floor(log_2(1/d([n]))) + 2 sets that are beta-good for K. (This is the
mechanism behind Proposition 9(b) and the common-gate statement. It says nothing for general RS systems: in the
pair-duplicate system of Section 7, which has RS_{1/2}, d([n]) = 2^{-n/2} for every beta.)

**Proposition 13 (Lipschitz selections).** Real scalars. Let K be a compact convex symmetric subset of [-1,1]^n and
T: {-1,1}^n -> K a map with E[eps_i T_i(eps)] >= gamma for every i. (For the body K of unit vectors x_1..x_n, such
a T exists if and only if RS_gamma holds for real scalars; see the proof.) For j != i let
l_ij = max_eps |T_i(eps) - T_i(eps^(j))|, where eps^(j) is eps with the j-th sign flipped, and suppose
sum_{j != i} l_ij <= L for every i. Then [n] can be partitioned into at most max(1, ceil(4L/gamma)) sets that are
gamma/2-good for K. Examples: linear selections T(eps) = Q eps (then sum_j |Q_ij| <= 1 and L <= 2), for which
conv T({-1,1}^n) is a zonotope; quadratic selections T_i(eps) = eps_i (gamma + sum c_ijk eps_j eps_k), the sum over
pairs j < k with j, k != i and sum |c_ijk| <= 1 - gamma (then L <= 4), for which conv T({-1,1}^n) need not be a
zonotope (see the proof).

**Remark 14 (real versus complex scalars).** The sheet does not fix the scalar field. If 10.5 has a positive answer
for complex Banach spaces with constants M(gamma), beta(gamma), then it has one for real Banach spaces with
M(gamma/2), beta(gamma/2). Equivalently, a counterexample for real scalars (some gamma > 0 such that for all M and
beta > 0 there is a real system with RS_gamma and no partition into M beta-good sets) is also a counterexample for
complex scalars, with gamma/2. So the refutation direction may be worked out over the reals, as in the reformulation
of Section 7 and Propositions 11-13. I do not know whether the real version implies the complex one: for a unit
vector x of a complex space, the pair (x, ix) has RS_{1/2} for complex scalars and is 2^{-1/2}-good for real
scalars, but not good for complex scalars (x + i(ix) = 0), so a real partition is not automatically a complex one.

## 2. Lemma A: the max-function bound

**Lemma A.** If x_1..x_n in L_1(mu) are unit vectors satisfying RS_gamma, then for all scalars l,
    int max_i |l_i x_i(t)| dmu(t) >= gamma^2 |l|_1.

Proof. Fix l with |l|_1 > 0 and put c_i = l_i x_i, m(t) = max_i |c_i(t)|, s(t) = sum_i |c_i(t)|. By Fubini
(finite sum, nonnegative integrand), E||sum eps_i c_i||_1 = int E|sum_i eps_i c_i(t)| dmu(t). For each t, by
Cauchy-Schwarz in the probability space and orthonormality of the eps_i (this also holds for complex c_i),
    E|sum eps_i c_i(t)| <= (E|sum eps_i c_i(t)|^2)^{1/2} = (sum_i |c_i(t)|^2)^{1/2} <= (m(t) s(t))^{1/2}.
Integrating and using Cauchy-Schwarz in L_2(mu):
    gamma |l|_1 <= int (m s)^{1/2} dmu <= (int m dmu)^{1/2} (int s dmu)^{1/2} = (int m dmu)^{1/2} |l|_1^{1/2},
because int s dmu = sum |l_i| ||x_i||_1 = |l|_1. Squaring gives the claim. QED

## 3. Lemma B: a fractional assignment of private mass

**Lemma B.** Let a_1..a_n >= 0 be in L_1(mu) and alpha > 0 with int max_i w_i a_i dmu >= alpha sum_i w_i for every
w in [0,infinity)^n. Then for every eta in (0, alpha) there are measurable rho_1..rho_n: Omega -> [0,1] with
sum_i rho_i <= 1 pointwise and int rho_i a_i dmu >= alpha - eta for every i.

Proof. Let F be the set of n-tuples of measurable functions rho_i >= 0 with sum_i rho_i <= 1, and
V = {(int rho_i a_i dmu)_{i<=n} : rho in F}, a convex subset of [0,infinity)^n (F is convex, the map is linear).
Let C be the closure of V - [0,infinity)^n; C is closed and convex, and C - [0,infinity)^n is contained in C.
Put p = alpha(1,..,1). Suppose p is not in C. Strict separation gives w in R^n with <w,p> > sup_{u in C} <w,u>. If
some w_j < 0, then u - s e_j lies in C for all s >= 0 and <w, u - s e_j> tends to +infinity, a contradiction. So
w >= 0, w != 0. For w >= 0, the choice rho_i = indicator of {t : i is the least index with w_i a_i(t) =
max_j w_j a_j(t)} is in F and gives sum_i w_i int rho_i a_i = int max_i w_i a_i dmu >= alpha sum_i w_i = <w,p>.
This contradicts the separation. Hence p is in C: there is u in V - [0,infinity)^n with u >= p - eta(1,..,1),
i.e. some v in V with v >= p - eta(1,..,1). QED

## 4. Lemma C: weighted digraph colouring with small own-class out-weight

**Lemma C.** Let w_ij >= 0 (i != j in [n]) with sum_{j != i} w_ij <= 1 for every i, and let t >= 1 be an integer.
There is c: [n] -> [t] such that sum_{j != i, c(j) = c(i)} w_ij <= 2/t for every i.

This is Lemma 3 of Girao, Kittipassorn, Popielarz, "Generalised majority colourings of digraphs", arXiv:1701.03780v2
(fetched and read), with c_r = 1/t; they attribute it to Alon ("Splitting digraphs", 2006) and to Keith Ball (via
Bourgain-Tzafriri). The proof below is the one they give for their Lemma 9 (list version), specialised.

Proof. For n = 1 there is nothing to prove. Replacing w by w' with w'_ij >= w_ij only makes the claim harder, so for
eps in (0,1) put w^eps_ij = (1-eps) w_ij + (eps + (1-eps)(1 - sum_{l != i} w_il))/(n-1): all entries are positive,
every row sums to 1, and w^eps >= (1-eps) w. The matrix w^eps (zero diagonal) is stochastic with positive off-diagonal
entries, so by Perron-Frobenius it has a left eigenvector u with u_i > 0 and sum_i u_i w^eps_ij = u_j. Put
b_ij = u_i w^eps_ij; then sum_j b_ij = u_i and sum_i b_ij = u_j. Take c minimising sum_{i != j, c(i) = c(j)} b_ij.
If c(i) = r, moving i to any colour s does not decrease this sum, so
    sum_{j != i, c(j) = r} (b_ij + b_ji) <= sum_{j != i, c(j) = s} (b_ij + b_ji)     for every s in [t].
Summing over s gives t * sum_{j != i, c(j) = r} (b_ij + b_ji) <= sum_{j != i} (b_ij + b_ji) = 2 u_i, hence
sum_{j != i, c(j) = r} w^eps_ij <= 2/t and so sum_{j != i, c(j) = c(i)} w_ij <= 2/(t(1-eps)). There are finitely
many colourings, so one of them occurs for a sequence eps -> 0, and it satisfies the claim. QED

(An elementary alternative with t^2 colours instead of 2t and no Perron-Frobenius: colour greedily along an order and
along the reverse order and take the product colouring, as in the proof of Theorem 1 of Kreutzer, Oum, Seymour,
van der Zypen, Wood, "Majority colourings of digraphs", arXiv:1608.03040v1, fetched and read.)

## 5. Proof of Theorem 1 and Corollary 2

Proof of Theorem 1. Put a_i = |x_i|. By Lemma A (applied with l = w >= 0), the hypothesis of Lemma B holds with
alpha = gamma^2. Lemma B with eta = gamma^2/2 gives rho_i >= 0, sum rho_i <= 1, and d_i := int rho_i |x_i| dmu >=
gamma^2/2. For i != j put w_ij = int rho_j |x_i| dmu. Then sum_{j != i} w_ij <= int (sum_j rho_j)|x_i| - d_i <= 1.

Key estimate. Let A be a subset of [n] and l scalars supported on A. Since sum_{j in A} rho_j <= 1 pointwise and, for
each j, |sum_{i in A} l_i x_i| >= |l_j x_j| - sum_{i in A, i != j} |l_i x_i| pointwise,
    ||sum_{i in A} l_i x_i||_1 >= sum_{j in A} int rho_j |sum_{i in A} l_i x_i| dmu
        >= sum_{j in A} ( |l_j| d_j - sum_{i in A, i != j} |l_i| w_ij )
        =  sum_{i in A} |l_i| ( d_i - W_A(i) ),   where W_A(i) = sum_{j in A, j != i} w_ij.
Now let t = ceil(8/gamma^2) and let c be the colouring of Lemma C. For a colour class A and i in A,
W_A(i) <= 2/t <= gamma^2/4, so d_i - W_A(i) >= gamma^2/4. Hence each of the at most t classes is
(gamma^2/4)-good. QED

Proof of Corollary 2. Put y_i = T x_i / ||T x_i||, so ||T x_i|| is in [1, d]. For scalars l,
E||sum l_i eps_i y_i|| = E||T(sum (l_i/||Tx_i||) eps_i x_i)|| >= E||sum (l_i/||Tx_i||) eps_i x_i||
>= gamma sum |l_i|/||Tx_i|| >= (gamma/d)|l|_1. Theorem 1 with gamma/d gives a partition into at most
ceil(8d^2/gamma^2) classes on which ||sum_A l_i y_i||_1 >= beta' |l|_1, beta' = gamma^2/(4d^2). Then
||sum_A l_i x_i|| >= (1/d)||T sum_A l_i x_i|| = (1/d)||sum_A l_i ||Tx_i|| y_i||_1 >= (beta'/d) sum_A |l_i| ||Tx_i||
>= (beta'/d) sum_A |l_i|. For the zonoid remark: span{x_i} is isometric to a subspace of L_1 exactly when the body
K = {(f(x_i))_i : f in B_{X*}} is a zonoid; this standard equivalence is only used as a rephrasing. QED

## 6. Proofs of Propositions 3, 4, 6, 9, 11, 12, 13 and Remarks 5, 8, 10, 14

Proof of Proposition 3. Let G = K_{d+1} (complete graph, vertex set [N], N = d+1, d-regular). Split [0,1] into
intervals J_v of length 1/N, orient each edge e = (u -> v), and put x_e = (N/2)(1_{J_u} - 1_{J_v}), so ||x_e||_1 = 1.
RS: E||sum_e eps_e l_e x_e||_1 = (1/2) sum_v E|sum_{e ni v} eps_e l_e| (signs absorbed). Littlewood's elementary bound
E|S| >= (E S^2)^{3/2} (E S^4)^{-1/2} >= |a|_2/sqrt 3 for S = sum eps_i a_i (Hoelder, and E S^4 <= 3|a|_2^4) gives
E|sum_{e ni v} eps_e l_e| >= (sum_{e ni v} |l_e|^2)^{1/2}/sqrt 3 >= sum_{e ni v}|l_e| / sqrt(3d). Summing over v
(each edge has two ends) gives E||...|| >= |l|_1/sqrt(3d). The bound E S^4 <= 3|a|_2^4 also holds for complex a
(E|S|^4 = 2|a|_2^4 + |sum a_i^2|^2 - 2 sum |a_i|^4), so RS holds for complex scalars too. Cycles: if F contains a
cycle v_0 v_1 ... v_r = v_0, take
l_e = +1 or -1 according as e is traversed along or against its orientation; then sum_{e in F} l_e x_e =
(N/2) sum_k (1_{J_{v_k}} - 1_{J_{v_{k+1}}}) = 0, so F is not beta-good for any beta > 0. So every class of a good
partition is a forest, with at most N - 1 = d edges, while G has d(d+1)/2 edges: at least (d+1)/2 classes. Given
gamma <= 1/sqrt 3 take d = floor(1/(3 gamma^2)) >= 1; then 1/sqrt(3d) >= gamma, so RS_gamma holds, and every
partition into good sets has at least (d+1)/2 >= 1/(6 gamma^2) classes. QED

Proof of Proposition 4. Real scalars. For reals c_1..c_r let p = sum_{c_i > 0} c_i and q = sum_{c_i < 0} |c_i|.
Claim: E|sum eps_i c_i| <= max(p, q). Write the sum as X + Y with X over positive c_i and Y over negative c_i;
X, Y are independent, symmetric, |X| <= p, |Y| <= q; say p >= q. The function phi(x) = E|x + Y| is convex; for
|x| >= q, x + Y has the sign of x, so phi(x) = |x| + sgn(x) E Y = |x|; for |x| < q convexity gives
phi(x) <= max(phi(-q), phi(q)) = q. So phi(x) <= max(|x|, q) and E|X + Y| = E phi(X) <= E max(|X|, q) <= p.
Since |p - q| = 2 max(p, q) - (p + q), applying the claim at each t to c_i = l_i x_i(t) and integrating:
||sum l_i x_i||_1 = int |p - q| >= 2 E||sum eps_i l_i x_i||_1 - |l|_1 >= (2 gamma - 1)|l|_1.
Sharpness: the cycle system x_i = (r/2)(1_{J_i} - 1_{J_{i+1}}) (indices mod r, J_1..J_r a partition of [0,1] into
intervals of length 1/r) has E||sum eps_i l_i x_i||_1 = (1/2) sum_i E|eps_i l_i - eps_{i-1} l_{i-1}|
= (1/2) sum_i max(|l_i|, |l_{i-1}|) >= |l|_1/2, while sum_i x_i = 0. QED

Proof of Remark 5 (real scalars). Let S = {eps in {-1,1}^n : |sum_i eps_i| <= t sqrt n} and f_i(eps) =
eps_i 1_S(eps), viewed as vectors in l_infinity({-1,1}^n); ||f_i|| = 1 since S is nonempty. Fix real l, let
sigma_i = sgn(l_i) (sigma_i = 1 if l_i = 0), let eps be uniform and eta = sigma eps (coordinatewise), which is again
uniform. Evaluating the sup-norm at the point eta, and using eps_i eta_i = sigma_i,
    ||sum_i l_i eps_i f_i|| >= |sum_i l_i eps_i eta_i 1_S(eta)| = |l|_1 1_S(eta).
Taking expectations, RS holds with gamma = P(S) >= 1 - 2exp(-t^2/2) (Hoeffding). But
||sum_i f_i|| = max_{eps in S} |sum_i eps_i| <= t sqrt n, so [n] is (t/sqrt n)-bad. QED

Proof of Proposition 6. The transfer statement: let y_i = Jx_i. Taking l = e_i in the RS hypothesis gives
||y_i||_1 >= gamma', and ||y_i||_1 <= ||x_i|| = 1. The unit vectors u_i = y_i/||y_i||_1 satisfy
E||sum l_i eps_i u_i||_1 >= gamma' sum |l_i|/||y_i||_1 >= gamma'|l|_1, so Theorem 1 gives a partition into at most
ceil(8/gamma'^2) sets A with ||sum_A c_i u_i||_1 >= (gamma'^2/4) sum_A |c_i|. Then, with c_i = l_i ||y_i||_1,
||sum_A l_i x_i|| >= ||J sum_A l_i x_i||_1 = ||sum_A c_i u_i||_1 >= (gamma'^2/4) sum_A |l_i| ||y_i||_1
>= (gamma'^3/4) sum_A |l_i|.
The example. Let P (points) and L (lines) form the projective plane of order q: |P| = |L| = n = q^2+q+1, every line
has q+1 points, every point lies on q+1 lines, two distinct points lie on exactly one common line. Index vectors by
P. Let t = sqrt(2 log(8n)) and S = {s in {-1,1}^P : |sum_{p in L} s_p| <= t sqrt(q+1) for every line L}. By
Hoeffding, P(|sum_{p in L} eps_p| > t sqrt(q+1)) <= 2exp(-t^2/2) = 1/(4n) for each line, so |S| >= (3/4)2^n. Put
x_p(s) = s_p in l_infinity(S); these are unit vectors, and the proof of Remark 5 (with this S) gives RS_{3/4} for
real scalars. For every line L, ||sum_{p in L} x_p|| = max_{s in S} |sum_{p in L} s_p| <= t sqrt(q+1).
Counting incidences gives, for every point p, the identity of vectors in R^P
    e_p = (1/q) sum_{L ni p} 1_L - (1/(q(q+1))) sum_{L in L} 1_L
(at p the coefficient is (q+1)/q - 1/q = 1; at x != p it is 1/q - (q+1)/(q(q+1)) = 0, since exactly one line
contains p and x, and q+1 lines contain x). Now let J be an L1-minorant with RS constant gamma', put z_p = Jx_p and
Z_L = sum_{p in L} z_p = J(sum_{p in L} x_p), so ||z_p||_1 <= 1 and ||Z_L||_1 <= t sqrt(q+1). Lemma A holds
verbatim for vectors of norm at most 1 (its proof only uses int s dmu <= |l|_1); with l = (1,...,1) it gives
int max_p |z_p| dmu >= gamma'^2 n. Applying the identity pointwise to the vector (z_{p'}(omega))_{p'},
z_p(omega) = (1/q) sum_{L ni p} Z_L(omega) - (1/(q(q+1))) sum_L Z_L(omega), so for all p and omega
|z_p(omega)| <= (1/q + 1/(q(q+1))) sum_L |Z_L(omega)| <= (2/q) sum_L |Z_L(omega)|. Hence
    gamma'^2 n <= int max_p |z_p| dmu <= (2/q) sum_L ||Z_L||_1 <= (2/q) n t sqrt(q+1),
which is the claimed bound. The zonoid reformulation: a zonoid {(int z_p g dmu)_p : |g| <= 1} lies in
K = {(f(x_p))_p : f in B_{X*}} iff int |sum l_p z_p| dmu <= ||sum l_p x_p|| for all l, i.e. iff x_p -> z_p extends
to an L1-minorant. QED

Proof of Remark 8. "Only if": given an infinite RS_gamma sequence, apply 10.5 to each initial segment [N] to get
labellings c_N: [N] -> [M] whose classes are beta-good. Since there are finitely many labels, a diagonal argument
gives N_1 < N_2 < ... and c: N -> [M] with c_{N_k}(i) = c(i) for all k >= k(i). If F is a finite subset of c^{-1}(j),
then for k large c_{N_k} = c on F, so F lies in one beta-good class of c_{N_k}; hence each c^{-1}(j) is beta-good.
"If": suppose 10.5 fails for some gamma. Then for each k there are a Banach space X_k and unit vectors
x^k_1..x^k_{n_k} in X_k with RS_gamma admitting no partition into k sets that are (1/k)-good. In the l_1-sum
X = (X_1 + X_2 + ...)_{l_1} list all x^k_i (placed in the k-th summand) as one sequence. Its RS_gamma constant is
inherited because the norm of X is the sum of the norms of the blocks and each block uses its own Rademacher
variables. If this sequence were a union of M sets that are beta-good with beta > 0, then for k >= max(M, 1/beta)
the traces on block k would partition [n_k] into at most k sets that are (1/k)-good in X_k (the X-norm of a vector
in the k-th summand is its X_k-norm), a contradiction. QED

Proof of Proposition 9. Replacing S by S u -S changes no norm (|sum l_i s_i| is unchanged by s -> -s), so assume
S = -S, so that |S| = delta 2^n. RS: as in the proof of Remark 5, E||sum l_i eps_i x_i|| >= |l|_1 P(sgn(l) eps in S)
= delta |l|_1. Say S shatters B if every pattern in {-1,1}^B is the restriction to B of some s in S.
Pajor's lemma (proved here to keep this self-contained): every T subset of {-1,1}^m shatters at least |T| subsets
of [m] (the empty set counts; it is shattered by every nonempty T). Induction on m; m = 0 is clear. For m >= 1 let
T_+ and T_- be the sets of s' in {-1,1}^{m-1} with (s', +1) in T, resp. (s', -1) in T. Then
|T| = |T_+| + |T_-| = |T_+ u T_-| + |T_+ n T_-|. By induction T_+ u T_- shatters at least |T_+ u T_-| subsets of [m-1],
each also shattered by T; and T_+ n T_- shatters at least |T_+ n T_-| subsets B of [m-1], and then T shatters
B u {m}. The two collections are disjoint (only the second contains sets with m), which proves the lemma.
(a): here |S| > 2^{n-1}. The family Sh of sets shattered by S has |Sh| >= |S| > 2^{n-1}, and so does {A^c : A in Sh}; two families of
more than 2^{n-1} subsets of [n] intersect, so there is A with A and A^c both shattered. If B is shattered and l is
real and supported on B, pick s in S with s_i = sgn(l_i) on B: ||sum_B l_i x_i|| >= sum_B |l_i|. For complex l,
|sum l_i s_i| >= |sum (Re l_i) s_i| and likewise for Im, so ||sum_B l_i x_i|| >= max(|Re l|_1, |Im l|_1)
>= |l|_1/2.
(b): S = -S as before; the body is K = conv(S). A pattern sigma on A is attained with margin 1 (some y in K has
sigma_i y_i >= 1 on A) iff sigma is in P_A S, the set of restrictions of elements of S to A: if y = sum_s w_s s is
a convex combination and sigma_i y_i >= 1 on A, then every s with w_s > 0 has s_A = sigma, because sigma is an
extreme point of [-1,1]^A. So in Proposition 12 with beta = 1 we have d(A) = |P_A S|/2^{|A|} and d([n]) = delta, and
the same argument shows that A is 1-good (real scalars) iff A is shattered by S. Proposition 12 gives (b).
(c): if all x_i are equal, ||x_i - x_j|| = 0 for i != j, so no beta-good set has two elements.
Common gates: K = conv{g(eps) eps} satisfies max_{y in K} |y_i| = max g >= E g >= gamma, and every sigma with
g(sigma) >= gamma/2 is attained with margin gamma/2 by the point g(sigma) sigma of K. So in Proposition 12 with
beta = gamma/2, d([n]) >= P(g >= gamma/2) >= gamma/2, because gamma <= E g <= gamma/2 + P(g >= gamma/2). QED

Cutting lemma (used for Propositions 11 and 12). Let Phi be a function on the subsets of [n] with Phi(empty) = 1,
Phi(B u B') <= Phi(B) Phi(B') for disjoint B, B', and Phi(B') <= Phi(B) whenever B is contained in B'. Let
0 < theta < 1 and Phi([n]) >= delta > 0. Then [n] is a disjoint union of at most 2 floor(log_{1/theta}(1/delta)) + 1
sets, each of which is a singleton or has Phi > theta.
Proof. Order [n] arbitrarily as r_1..r_n, let D_k = {r_1..r_k} and d_k = Phi(D_k); then d_0 = 1, d_n >= delta, and
d_k is non-increasing. For a < b, submultiplicativity applied to D_b = D_a u (D_b \ D_a) gives
Phi(D_b \ D_a) >= d_b/d_a. Cut greedily: a_0 = 0; given a_{j-1} < n, if d_{a_{j-1}+1} > theta d_{a_{j-1}} let a_j be
the largest b with d_b > theta d_{a_{j-1}} (type 1), otherwise let a_j = a_{j-1} + 1 (type 2). The block
B_j = D_{a_j} \ D_{a_{j-1}} has Phi(B_j) >= d_{a_j}/d_{a_{j-1}} > theta if it is of type 1, and is a singleton if
it is of type 2. If j < m (m = number of blocks), then d_{a_{j+1}} <= theta d_{a_{j-1}}: for type 1, maximality
gives d_{a_j + 1} <= theta d_{a_{j-1}} and a_{j+1} >= a_j + 1; for type 2, d_{a_{j+1}} <= d_{a_j} <= theta d_{a_{j-1}}.
Hence d_{a_{2k}} <= theta^k whenever 2k <= m, and d_{a_{2k}} >= d_n >= delta forces k <= log_{1/theta}(1/delta);
so m <= 2 floor(log_{1/theta}(1/delta)) + 1. QED

Corner lemma. If a convex set Q in R^A contains, for every sigma in {-1,1}^A, a point y with sigma_i y_i >= beta for
all i in A, then Q contains beta[-1,1]^A. Proof: induction on |A|; for |A| = 1 use the segment between the two
points. For the step, fix the last coordinate a and c in [-beta, beta]; for each pattern sigma' on A \ {a} the
segment between the points for (sigma', +) and (sigma', -) meets {y_a = c} in a point z with sigma'_i z_i >= beta on
A \ {a}; apply the induction hypothesis to the projection of the convex set Q n {y_a = c} onto R^{A \ {a}}. QED

Proof of Proposition 12. Let R_A be the set of patterns on A attained with margin beta, so d(A) = |R_A|/2^{|A|} and
d(empty) = 1. Restricting a pattern attained on B u B' to B and to B' gives attained patterns, so R_{B u B'} is
contained in R_B x R_{B'} for disjoint B, B'; and if B is contained in B', every element of R_{B'} restricts to an
element of R_B, so |R_{B'}| <= 2^{|B'| - |B|} |R_B|. Thus d is submultiplicative and monotone, and the cutting lemma
with theta = 1/2 splits [n] into at most 2 floor(log_2(1/d([n]))) + 1 blocks, each a singleton or with
|R_B| > 2^{|B|-1}. Singletons are beta-good because max_{y in K} |y_i| >= beta (some pattern on [n] is attained,
as d([n]) > 0) and K is convex and symmetric. If
|R_B| > 2^{|B|-1}, Pajor's lemma and the intersection argument of (a), applied to R_B, give a partition B = C u C'
with C and C' shattered by R_B. Every pattern tau on C then extends to some sigma in R_B, attained by some y in K,
so tau_i y_i >= beta on C, and the corner lemma shows that P_C K contains beta[-1,1]^C. Likewise for C'. This gives
at most 2 (2 floor(log_2(1/d([n]))) + 1) sets. QED

Proof of Proposition 11. For B a subset of [n] put d(B) = vol_{|B|}(P_B K)/2^{|B|} (d(empty) = 1). P_B K is compact,
convex and symmetric; d is submultiplicative because P_{B u B'} K is contained in P_B K x P_{B'} K for disjoint
B, B', and monotone because P_{B'} K is contained in P_B K x [-1,1]^{B' \ B} for B contained in B'. Claim: if
d(B) > 3/4 then B is the union of two 1/2-good sets. Let U be uniform in [-1,1]^B and sigma = sgn(U), uniform in {-1,1}^B; given
sigma, U is uniform on the box {u : sigma_i u_i in (0,1]}, whose law is invariant under u -> sigma - u. If
sigma/2 is not in P_B K, strict separation gives w with <u - sigma/2, w> < 0 on P_B K, and by the invariance
P(U in P_B K | sigma) <= P(<U - sigma/2, w> < 0 | sigma) <= 1/2. Hence, with q = P(sigma/2 in P_B K),
d(B) = P(U in P_B K) <= q + (1-q)/2, so q >= 2 d(B) - 1 > 1/2. So R = {sigma : sigma/2 in P_B K} has more than
2^{|B|-1} elements; by Pajor's lemma and the intersection argument in (a), B = C u C' with every pattern tau on C
(and on C') extending to some sigma in R; then tau/2 is in P_C K, so P_C K contains (1/2)[-1,1]^C (convexity),
i.e. C is 1/2-good; likewise C'. Singletons are 1-good, since ||x_i|| = 1 means P_{{i}} K = [-1,1]. The cutting
lemma with theta = 3/4 and d([n]) = vol(K)/2^n >= delta gives at most 2 floor(log_{4/3}(1/delta)) + 1 blocks, each
a singleton or with d > 3/4, hence at most 4 floor(log_{4/3}(1/delta)) + 2 sets that are 1/2-good. QED

Proof of Proposition 13. The parenthetical claim: if T exists, then for real l and sigma = sgn(l) (with sgn(0) = 1),
E h_K(l eps) = E h_K(|l| sigma eps) >= E sum_i |l_i| eta_i T_i(eta) >= gamma |l|_1, where eta = sigma eps is uniform
and h_K(v) = max_{y in K} <v, y> = ||sum v_i x_i||. Conversely, the maps T: {-1,1}^n -> K form a compact convex set,
and (T, w) -> sum_i w_i E[eps_i T_i(eps)] is bilinear and continuous on it times the simplex; for fixed w the
maximum over T is E h_K(w eps) >= gamma by RS_gamma, so the minimax theorem gives T with min_i E[eps_i T_i] >= gamma.
Main claim. Replacing T by (T(eps) - T(-eps))/2, which takes values in K, has the same E[eps_i T_i], and has no
larger l_ij (because (-eps)^(j) = -(eps^(j))), we may assume T odd. If L = 0, take t = 1 below; otherwise
t = ceil(4L/gamma). Lemma C with w_ij = l_ij/L (row sums <= 1; w = 0 if L = 0) gives c: [n] -> [t] with
sum_{j in A, j != i} l_ij <= 2L/t <= gamma/2 whenever A is a colour class and i is in A. Fix such A and
sigma in {-1,1}^A, let nu_sigma be the uniform distribution on {eps : eps_A = sigma}, and fix i in A. Let eps be
uniform and eps~ = sigma_i eps_i eps, which is uniform on {eps~_i = sigma_i}; by oddness sigma_i T_i(eps~) =
eps_i T_i(eps), so E[sigma_i T_i(eps~)] >= gamma. The point eps^ = (sigma on A, eps~ off A) has law nu_sigma and
differs from eps~ only in coordinates j in A \ {i}; flipping them one at a time,
|T_i(eps~) - T_i(eps^)| <= sum_{j in A, j != i} l_ij <= gamma/2. Hence sigma_i y_i >= gamma/2 for the point
y = E_{nu_sigma} T of K, for every i in A, and the corner lemma shows that A is gamma/2-good. For the examples:
if |sum_j Q_ij eps_j| <= 1 for all eps then sum_j |Q_ij| <= 1, and l_ij = 2|Q_ij|; in the quadratic example
|T_i| <= 1, E[eps_i T_i] = gamma, T is odd, and flipping eps_j changes T_i by at most 2 sum_k |c_i{jk}|, so
L <= 4 sum |c_ijk| <= 4. For n = 3, T_1 = eps_1 (gamma + c eps_2 eps_3), T_2 = gamma eps_2, T_3 = gamma eps_3 with
0 < c <= 1 - gamma, the face of conv T({-1,1}^3) on which y_2 is maximal is the convex hull of (+-(gamma + c), gamma,
gamma) and (+-(gamma - c), gamma, -gamma), a trapezoid with parallel sides of lengths 2(gamma + c) and 2|gamma - c|
(a triangle if c = gamma), which is not centrally symmetric; faces of zonotopes are translates of zonotopes, hence
centrally symmetric. QED

Proof of Remark 10 (given Rider's theorem in the qualitative form quoted above). Multiplicities: if a character
chi occurs r times, take l = 1 on these r indices: gamma r <= E|sum_{k<=r} eps_k| <= sqrt r, so r <= 1/gamma^2.
Distribute the copies of each character over floor(1/gamma^2) classes so that no class contains a character twice;
RS_gamma passes to subsystems (take l supported on the subsystem). It remains to show: there is beta(gamma) > 0 such
that every finite set Lambda of distinct characters of a compact abelian group with RS_gamma has
||sum_{chi in Lambda} a_chi chi||_infinity >= beta sum |a_chi| for all complex a. If not, there are finite sets
Lambda_k of distinct characters of compact abelian groups G_k with RS_gamma and coefficient vectors a^(k) with
||F_k||_infinity < (1/k) |a^(k)|_1, where F_k = sum_{chi in Lambda_k} a^(k)_chi chi. Let G = prod_k (G_k x T) and,
for chi in Lambda_k, let chi' be the character (g, z) -> chi(g_k) z_k of G; these are distinct characters. For
functions h_k on G_k and every finite sum, ||sum_k z_k h_k(g_k)||_infinity = sum_k ||h_k||_infinity (choose g_k
maximising |h_k| and then z_k rotating h_k(g_k) onto the positive axis; "<=" is the triangle inequality). Applied
to the random sums h_k = sum_{Lambda_k} a_chi eps_chi chi this shows that Lambda' = {chi' : chi in some Lambda_k}
satisfies RS_gamma, and applied to the single sum z_k F_k it shows that Lambda' is not Sidon. This contradicts
Rider's theorem. For real-valued characters and real scalars: if the x_i are real-valued and satisfy RS_gamma for
real scalars, then for complex l = a + ib, E||sum l_i eps_i x_i|| >= max(E||sum a_i eps_i x_i||,
E||sum b_i eps_i x_i||) >= (gamma/2)(|a|_1 + |b|_1) >= (gamma/2)|l|_1, so complex RS_{gamma/2} holds and the
complex conclusion applies. QED

Proof of Remark 14. Let X be a real Banach space and x_1..x_n unit vectors with RS_gamma for real scalars. Let
X_C = X x X with the complex structure i(x, y) = (-y, x), i.e. (x, y) stands for x + iy, and the norm
||(x, y)|| = sup_theta ||x cos theta - y sin theta||. This is a norm (a supremum of seminorms; theta = 0 and
theta = pi/2 give definiteness), and it is complex-homogeneous: multiplying x + iy by e^{i phi} replaces
(x, y) by (x cos phi - y sin phi, x sin phi + y cos phi), and the supremum over theta of
||(x cos phi - y sin phi) cos theta - (x sin phi + y cos phi) sin theta|| = ||x cos(theta + phi) - y sin(theta + phi)||
is unchanged. The map x -> (x, 0) is a real-linear isometry, so the (x_i, 0) are unit vectors. For complex
l = a + ib (a, b real), sum_i l_i eps_i (x_i, 0) = (sum a_i eps_i x_i, sum b_i eps_i x_i), whose norm is at least
||sum a_i eps_i x_i|| (theta = 0) and at least ||sum b_i eps_i x_i|| (theta = -pi/2). Hence
E||sum l_i eps_i (x_i, 0)|| >= max(gamma |a|_1, gamma |b|_1) >= (gamma/2)(|a|_1 + |b|_1) >= (gamma/2)|l|_1, i.e.
complex RS_{gamma/2}. A partition of [n] into sets that are beta-good for the (x_i, 0) in X_C (complex scalars) is in
particular beta-good for real scalars, and for real l, ||sum l_i (x_i, 0)|| = ||sum l_i x_i||_X. This gives both
statements. The pair (x, ix): E|l_1 eps_1 + i l_2 eps_2| = (|l_1 + i l_2| + |l_1 - i l_2|)/2 >= max(|l_1|, |l_2|)
>= (|l_1| + |l_2|)/2; for real a, ||a_1 x + a_2 ix|| = |a_1 + i a_2| >= (|a_1| + |a_2|)/sqrt 2. QED

## 7. What this does and does not settle

- Settles: Problem 10.5 for X = L_1 and for spaces whose relevant span embeds isomorphically into L_1 (Theorem 1,
  Corollary 2), with M <= ceil(8/gamma^2) and beta = gamma^2/4 in L_1; the order gamma^{-2} of M is optimal
  (Proposition 3). Together with the trivial Remark 7 (nontrivial type), what remains open is the case of spaces
  without nontrivial type whose finite-dimensional subspaces do not embed into L_1 with uniformly bounded
  distortion, with C(K) as the model case. Inside C(K), the following special classes are covered: sign sets of
  density delta > 0, with O(log(1/delta)) pieces, which is the right order (Proposition 9); common-gate cube systems
  (Proposition 9); bodies K of volume at least delta 2^n (Proposition 11); more generally every system in which a
  fraction d > 0 of all sign patterns is attained with a fixed margin (Proposition 12); systems with a Rademacher-
  Sidon selection of bounded total Lipschitz constant (Proposition 13); and group characters (Remark 10, which is
  Rider's theorem plus bookkeeping, not new). Remark 8 restates 10.5 for infinite sequences (no uniformity needed).
  Remark 14: a counterexample over the reals is also one over the complex numbers (with gamma/2), so the
  refutation direction may be worked out over the reals.
- Reformulation (real scalars, from Proposition 12). 10.5 holds if and only if there are M(gamma), beta(gamma) > 0
  and delta(gamma) > 0 such that every RS_gamma system splits into M parts A, each of which attains at least a
  fraction delta of the sign patterns on A with margin beta (some y in P_A K has sigma_i y_i >= beta on A). "Only if"
  holds with delta = 1, since a beta-good A attains every pattern with margin beta (beta sigma is in P_A K).
  "If": Proposition 12 applied to the body P_A K of (x_i)_{i in A} splits each part into at most
  4 floor(log_2(1/delta)) + 2 beta-good sets. So it would suffice to attain a fixed fraction of the patterns.
- Slab templates (the deep status, targets/sidon-union/STATUS.md Section 6.7, lists "union-bound slab templates
  are 2-decomposable" as a heuristic). Let K = {t in [-1,1]^n : |<c,t>| <= eta L for all c in C} with
  |c|_2^2 <= L for c in C and |C| < e^{eta^2 L/2}/4. By Hoeffding, S = K n {-1,1}^n has density > 1/2, and S = -S;
  by Proposition 9(a), [n] = A u A^c with A, A^c shattered by S, hence 1-good for conv(S) and so for the larger body
  K. More generally, if S has density delta, Proposition 9(b) gives at most 4 floor(log_2(1/delta)) + 2 sets that
  are 1-good for K. No net argument is needed.
- Does not settle 10.5 in general. Every Banach space embeds into l_infinity, and BL's question is really about
  C(K)-norms. The proof uses one feature of L_1 that C(K) lacks: the norm is additive over a fractional partition of
  the measure space, so different indices can be certified on different pieces of Omega (sum_j int rho_j |.|). In
  C(K) the norm is a maximum, so one functional (one point) must certify a whole class at once. Remark 5 shows that
  the C(K) case behaves differently already at the level of Proposition 4, and Proposition 6 shows that the general
  case cannot be reduced to Theorem 1 by mapping contractively into L_1 (equivalently, by finding a zonoid with a good
  Rademacher-Sidon constant inside the body K). The projective-plane system of Proposition 6 is not a counterexample:
  it is a dense sign-set system, and Proposition 9 splits it into two 1-good sets. Propositions 9, 11 and 12 are
  genuinely non-L1 cases of 10.5, but they need a density bounded below, and RS_gamma alone does not force any
  density: the pair-duplicate system x_i(s) = s_i on S = {s : s_i = s_{i+m} for i <= m}, n = 2m, has RS_{1/2},
  |S| = 2^{n/2}, and a fraction 2^{-n/2} of the sign patterns attained with any margin (that system is a linear code,
  so Remark 10 covers it).
- Equivalent formulation of the gap (standard minimax, proved in the proof of Proposition 13): for real scalars, 10.5
  is equivalent to its "cube version" with odd functions f_i on {-1,1}^n, |f_i| <= 1, hat f_i({i}) >= gamma, and
  goodness measured for K = conv{(f_i(eps))_i}. Theorem 1 covers every system whose body K is a zonoid; this
  includes every cube system with linear f_i (if f_i = sum_j Q_ij eps_j, then K = Q[-1,1]^n is the zonotope
  generated by the columns of Q). For nonlinear f_i, Proposition 13 covers f with bounded total Lipschitz constants
  and Propositions 9, 11, 12 cover bodies that are dense in the senses stated there. For sensitive f in sparse
  bodies the free coordinates must be steered, and none of the arguments above applies.
- Says nothing about Problem 10.4 (P370). 10.4 concerns bounded psi_2 orthonormal systems with the L_infinity norm;
  a positive answer to 10.5 in L_1 does not transfer, and no counterexample is claimed.

## 8. Obstacle analysis for the general case (heuristic, except the cluster bound)

- Cluster bound (proved). If N of the x_i can be written x_i = e_i + r_i with e_i in a subspace E of dimension d and
  ||r_i|| <= delta < gamma, then RS_gamma (with l = 1 on these N indices) and John's theorem (a Euclidean norm |.| on
  E with |y| <= ||y|| <= sqrt(d)|y|) give gamma N <= E||sum eps_i e_i|| + delta N <= sqrt(d) (sum |e_i|^2)^{1/2}
  + delta N <= sqrt(dN)(1 + delta) + delta N, so N <= d (1+delta)^2/(gamma - delta)^2. In words: RS forbids large
  clusters near low-dimensional subspaces.
- What a counterexample would need. Its bad sets must form a hypergraph with bounded fractional cover number (the
  coordinator's weighted-Elton remark) but unbounded chromatic number, in a system that is far from L_1
  (Proposition 6 type), not a character system (Remark 10), with vol(K)/2^n -> 0, such that for every fixed
  beta > 0 the fraction of sign patterns attained with margin beta tends to 0 (Propositions 11, 12), and such that
  every Rademacher-Sidon selection has unbounded total Lipschitz constant (Proposition 13). Kneser-type and
  projective-geometry-type conflict structures force, via chains of near-dependencies, many vectors near a fixed
  low-dimensional span, which the cluster bound forbids; structures with bounded degree and bounded edge size are
  colourable by the Lovasz Local Lemma; slab-type sign sets need non-colourable families of balance constraints,
  and density or Hoeffding counting then makes the constraints vacuous. I found no construction escaping all three.
  (The Local Lemma and slab points are in the coordinator's notes and in the deep status, Sections 6.3 and 6.7 of
  targets/sidon-union/STATUS.md; I re-checked them only heuristically, except for the slab case covered by
  Proposition 9, see Section 7.)
- What a proof would need. In L_1 one functional per point of Omega certifies one index, and the certificates add
  up. In C(K), goodness of A means that every sign pattern on A is realised with margin beta by a single functional,
  so the certificates must be joint. A naive Local Lemma argument (colour randomly and avoid monochromatic minimal bad
  sets) needs the number of minimal bad k-sets through an index to be at most C^k; this fails already for simple
  RS systems (proved, elementary: on K = {p} u {-1,1}^D put x_v = 1 at p and 1/3 on the cube, and
  x_{b_j}, x_{c_j} = 1 at p and 1/3 +- (2/3) r_j on the cube; then x_v = (x_{b_j} + x_{c_j})/2 for all j <= D, the
  system has RS_{1/3} for real scalars, and its norm max(|s|, |s|/3 + (2/3)|a|_1) in the coordinates s = value at p,
  a_j = coefficient of r_j, is within a factor 3 of an l_1-norm). Those systems are covered by Corollary 2. So a
  proof must exploit the structure of the bad sets, not only their number.
- Why the chain argument stops. Propositions 9(b), 11 and 12 rest on a submultiplicative "density" of the body
  (fraction of attained patterns, or volume of projections) that is bounded below, plus the fact that density
  above a fixed threshold splits a block into two good sets. RS_gamma with all |l_i| = 1 only says that a random
  pattern tau is attained on average, E max_{y in K} sum_i tau_i y_i >= gamma n, not coordinatewise with a margin:
  in the pair-duplicate system the fraction of patterns attained with a margin is 2^{-n/2}. To go further one
  needs a submultiplicative functional Phi with Phi([n]) >= c(gamma) under RS_gamma alone and with "Phi(B) > theta
  implies B is a union of boundedly many good sets". I tried the entropy deficiency |A| - H(sigma_A) of a random
  pattern attained with margin beta (it is superadditive but RS does not bound it: duplicates cost one bit each)
  and found no candidate.
- The smallest open cases I can isolate. Sign-set systems x_i(s) = s_i on S with RS_gamma but density
  |S u -S|/2^n -> 0, which are not linear codes (Remark 10); and cube systems with individual gates
  f_i(eps) = eps_i g_i(eps), g_i even with values in [0,1] and E g_i >= gamma, where the probability that all gates
  are open can be exponentially small.
