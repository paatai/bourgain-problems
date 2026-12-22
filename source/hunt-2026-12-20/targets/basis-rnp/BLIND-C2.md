<!-- Second attempt at a blind reconstruction for P003, Theorem 1 for spaces with the CPCP. RESULT: PARTLY RECONSTRUCTED (the general statement is NOT decided here; the first
blind reconstruction, BLIND-C.md, proves it completely). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-a3891ac0-e286-57e8-a330-f6b7a7092820) that saw only the statement, one
paragraph of background (Bourgain's theorem on finite-dimensional decompositions and tools for its proof) and this hint: "Build one large tree with one block of the FDD for each node, where the
children of a node come in two separated copies of the same small convex combination, and look at a random dyadic subtree." It did not see our proof. Final message of 20:34 UTC, 22 December 2026,
copied here without changes by the coordinator. No human has checked this text. -->

PARTLY RECONSTRUCTED

# BLIND.md

Output of `date -u` when this file was started: Tue Dec 22 12:37:28 PM UTC 2026

## Statement (copied word for word)

DEFINITIONS. All Banach spaces are real. X has the Radon-Nikodym property (RNP) if every bounded X-valued martingale on a probability space converges almost surely in norm. X has the convex point of continuity property (CPCP) if for every nonempty bounded convex subset C of X and every eps > 0 there is a weakly open set U such that the intersection of U and C is nonempty and has norm diameter less than eps.

THE STATEMENT (it may be true or false; find out which).

Let X be a Banach space that has the CPCP and fails the RNP. Then X has a closed infinite-dimensional subspace with a Schauder basis that fails the RNP.

## What is proved below

Notation: for a set A of positive measure, D(A) is the set of the densities on A; for g in L_infty, osc_A(g) = ess sup_A g - ess inf_A g. A family A_1,...,A_n of sets of positive measure is called c-free for an operator V: L_1 -> Z if for all subsets A'_i of A_i of positive measure and all q_i >= 0, sum q_i = 1, there is f in Z^*, ||f|| <= 1, with sum_i q_i osc_{A'_i}(V^*f) > c - eps, for every eps > 0. (Then V(D(A_1 cup ... cup A_n)) contains vectors x_1,...,x_n with ||sum a_i x_i|| >= (c/3) sum |a_i|, see Lemma 6a.)

THEOREM A. Let X have the CPCP, let T: L_1 -> X be a non-representable bounded operator and j: X -> X_1 a bounded operator such that
  (F) for every c > 0 every set A_0 of positive measure contains a set A of positive measure such that for some d no family of d subsets of A is c-free for jT;
  (R) every bounded operator R: L_1 -> X for which jR is representable is itself representable.
Then X has a closed subspace Y with a Schauder basis that fails the RNP. 

COROLLARY A1. In particular the statement is true
 - for every X that has non-trivial type (type p for some p > 1); 
 - for every X that has a closed subspace X_0 with the RNP such that X/X_0 has non-trivial type;
 - for every X that is isomorphic to a subspace of a direct sum X_1 + X_2 + L, where X_1 has non-trivial type, X_2 has the RNP and L is a Banach lattice without subspaces isomorphic to c_0.

COROLLARY A2. If the statement fails for X, then for every non-representable T: L_1 -> X there are c > 0 and a set A_0 of positive measure such that every subset A of A_0 of positive measure contains c-free families for T of every finite length; so there is c' > 0 such that for all these A and all n the set T(D(A)) contains x_1,...,x_n with ||sum a_i x_i|| >= c' sum |a_i| for all real a_i.

THEOREM B. The statement is true for every X that has no finite cotype (equivalently, by Maurey-Pisier, X contains the spaces l_infty^n uniformly).

THEOREM C. Let X have the CPCP, let L be a Banach lattice without subspaces isomorphic to c_0 and let j: X -> L be a bounded operator. Then jT is representable for every bounded operator T: L_1 -> X. In particular, if X is isomorphic to a subspace of L (for example of L_1(mu) or of any Banach lattice of finite cotype), then the CPCP implies the RNP, so that the statement is true for such X because its hypothesis is never satisfied.

COROLLARY D. The statement is true for every X that has local unconditional structure (even in the weak sense of Gordon and Lewis).

THEOREM E. Let X be a Banach space (the CPCP is not needed) and T: L_1 -> X a non-representable bounded operator such that
  (F*) for every c > 0 every set A_0 of positive measure contains a set A of positive measure in which there is no c-free branch for T, that is, no sequence of c-free families (A_1^{(n)},...,A_n^{(n)}), n = 1,2,..., of subsets of A with A_i^{(n+1)} subset A_i^{(n)} for i <= n.
Then X has a closed subspace Y with a Schauder basis that fails the RNP. (In Section 8.4 this is proved under a still weaker hypothesis.)

COROLLARY E2. If X fails the RNP and X** has no subspace isomorphic to l_1, then X has a closed subspace with a Schauder basis that fails the RNP. (The CPCP is not needed.)

(Theorem E contains Theorem A for X_1 = X, j = Id, and Corollary E2 contains the case of non-trivial type; but arbitrarily long c-free families are allowed in Theorem E. The proof is different: the successors of a node are chosen near a point of X** which is not in X, and this gives the bases.)

SECTION 8 contains, besides the proof of Theorem E, further results with proofs on the case that is not decided: an example (Proposition 9) of a space X with the point of continuity property and without the RNP and of a tree as in Proposition 7 all of whose dyadic subtrees span l_1 (so the dyadic subtree alone does not decide the general case); a lemma on bases of spans of random averages (Lemma 10); and two sufficient criteria, one with thick subtrees (Proposition 11) and one in which free families give the bases (Proposition 12, Lemma 13).

NOT DECIDED HERE: the spaces X with CPCP and without RNP which at the same time have finite cotype, do not have local unconditional structure, and for which no non-representable T: L_1 -> X satisfies (F*) or, with some j, (F) and (R). For such X and every non-representable T: L_1 -> X there are c > 0 and a set A_0 of positive measure such that every subset A of A_0 of positive measure contains a c-free branch for T, and the weak* closure of T(D(A)) in X** contains a sequence equivalent to the unit vector basis of l_1 (Corollary E1). In particular X contains l_1^n uniformly and X** contains l_1. I have neither a proof nor a counterexample for this class. See Section 8.

The proofs of A, B and E use one common construction (Proposition 7), in which all finite sets of norming functionals are chosen before the points which they have to norm.

---

## 0. Conventions

L_1 = L_1([0,1]), |.| = Lebesgue measure. "Set" means measurable subset of [0,1] of positive measure; inclusions are modulo null sets. For a set A let

  D(A) = { h in L_1 : h >= 0, int h = 1, h = 0 outside A } (densities on A).

For a bounded operator T: L_1 -> X put C_T(A) = T(D(A)). This is a bounded convex set, contained in the ball of radius ||T||; A' subset A implies C_T(A') subset C_T(A). For f in X^* the function T^*f lies in L_infty, f(Th) = int (T^*f) h, and sup f(C_T(A)) = ess sup_A T^*f, inf f(C_T(A)) = ess inf_A T^*f.

For sets C_1,...,C_n in X, (1/n) sum C_i = { (1/n) sum x_i : x_i in C_i }.

|c|_1 is the l_1-norm of a finite scalar sequence c.

An FDD (finite-dimensional decomposition) (G_k)_{k>=0} of a closed subspace Y has constant K if ||sum_{k<=m} g_k|| <= K ||sum_{k<=m'} g_k|| for m <= m', g_k in G_k. If every G_k has a basis with basis constant <= C, then the union of these bases, in the natural order, is a Schauder basis of Y with constant <= K + 2KC. (A partial sum operator is P_m + Q(P_{m+1}-P_m), Q a partial sum operator in G_{m+1}.)

## 1. Lemmas on CPCP and RNP

LEMMA 1. Let X have the CPCP, T: L_1 -> X bounded, A a set, eta > 0. Then there are n >= 1 and pairwise disjoint sets A_1,...,A_n subset A with diam (1/n) sum_i C_T(A_i) < eta.

Proof. Put C = C_T(A), M = ||T|| + 1. By the CPCP there is a weakly open U with U cap C nonempty and diam(U cap C) < eta/2.

(Bourgain's lemma.) Claim: there are slices S_j = {x in C : g_j(x) > sup_C g_j - a_j} (g_j in X^*, a_j > 0, j <= m) and lambda_j > 0, sum lambda_j = 1, with sum lambda_j S_j subset U. Let K be the weak* closure of C in X^**. Pick x_0 in U cap C and finitely many functionals and a > 0 such that U~ = {x** in K : |x**(f_l) - f_l(x_0)| < a, l <= L} satisfies U~ cap C subset U. U~ is relatively weak* open in K and nonempty. By Krein-Milman there is a convex combination sum lambda_j e_j in U~, lambda_j > 0, of extreme points e_j of K. By continuity there are relatively weak* open neighbourhoods V_j of e_j in K with sum lambda_j V_j subset U~. By Choquet's lemma the weak* open slices of K (given by elements of X^*) that contain the extreme point e_j form a neighbourhood base of e_j in K. So we may take V_j to be such slices. Then S_j = V_j cap C is a slice of C (C is weak* dense in K), and sum lambda_j S_j subset U~ cap C subset U.

Let B_j = {w in A : (T^*g_j)(w) > ess sup_A T^*g_j - a_j/2}. Then |B_j| > 0 and C_T(B_j) subset S_j. So diam sum lambda_j C_T(B_j) < eta/2. Choose integers m_j >= 0 and n = sum m_j >= 1 with sum_j |lambda_j - m_j/n| < eta/(4M). Then diam sum_j (m_j/n) C_T(B_j) < eta/2 + 2M eta/(4M) = eta. List each B_j exactly m_j times; we get B'_1,...,B'_n, and because the C_T(B_j) are convex, (1/n) sum_i C_T(B'_i) = sum_j (m_j/n) C_T(B_j). Finally choose pairwise disjoint sets A_i subset B'_i (possible because Lebesgue measure is nonatomic: choose G_i subset B'_i with |G_i| > 0 and sum_{j>i} |G_j| < |G_i|, and put A_i = G_i minus the union of the G_j, j > i). QED

LEMMA 2. (i) X fails the RNP if and only if there is a non-representable bounded operator T: L_1 -> X, that is, a bounded operator which is not of the form Th = int h phi with a bounded strongly measurable phi: [0,1] -> X.
(ii) Let T: L_1 -> X be a non-representable operator with ||T|| <= 1. Then there are a set Omega_0 and delta in (0,1] such that diam C_T(A) > delta for every set A subset Omega_0.

Proof. (i) is the classical characterisation of the RNP (Diestel-Uhl, Vector Measures, Ch. III.1 and V.2). (ii) Suppose the conclusion fails for T. Then for every k every set contains a set A with diam C_T(A) <= 1/k. By exhaustion there is for every k a countable partition pi_k of [0,1] (mod null sets) into sets A with diam C_T(A) <= 1/k; passing to common refinements we may assume that pi_{k+1} refines pi_k. Put phi_k = sum_{A in pi_k} T(1_A/|A|) 1_A. For l >= k and A' in pi_l, A' subset A in pi_k, both values lie in C_T(A), so ||phi_k - phi_l||_infty <= 1/k. Let phi = lim phi_k. If h >= 0 is supported in A in pi_k, then ||Th - int h phi_k|| <= ||h||_1 / k. Hence ||Th - int h phi_k|| <= ||h||_1/k for all h, and Th = int h phi, a contradiction. QED

REMARK 3. In the situation of Lemma 2 let S: L_1 -> X be an operator with diam C_S(A) > delta' > 0 for all A subset Omega_0. Then S(L_1(A)) is infinite-dimensional for each A subset Omega_0. Indeed, otherwise S restricted to L_1(A) is an operator into a finite-dimensional space, so it is represented by a bounded measurable phi with values in that space; there is A' subset A with diam phi(A') < delta'/2, and C_S(A') is contained in the closed convex hull of (an essential range of) phi on A', so diam C_S(A') <= delta'/2, a contradiction.

## 2. Lemmas for the choice of the functionals before the points

In this section Omega_0 is a set, delta' > 0, S: L_1 -> X is an operator with ||S|| <= 2 and

(1)  diam C_S(A) > delta' for all A subset Omega_0.

LEMMA 4 (uniform independence). Let E be a finite-dimensional subspace of X and A_1,...,A_q subset Omega_0. Then there are A'_j subset A_j and kappa > 0 such that

  || e + sum_j b_j x_j || >= kappa sum_j |b_j|  for all e in E, b_j in R, x_j in C_S(A'_j).

Proof. Let E^o = {g in X^* : g = 0 on E}. Claim: there are g_1,...,g_q in E^o such that Delta(w_1,...,w_q) = det( (S^*g_i)(w_j) )_{i,j<=q} is different from 0 on a subset of A_1 x ... x A_q of positive product measure. 

Induction on q. q = 1: by Remark 3, S(L_1(A_1)) is not contained in E, so by Hahn-Banach there is g_1 in E^o with S^*g_1 not a.e. 0 on A_1. Step q-1 -> q: let g_1,...,g_{q-1} be given by the induction hypothesis for A_1,...,A_{q-1}, with determinant Delta' different from 0 on G subset A_1 x...x A_{q-1} of positive measure. Suppose that for every g_q in E^o the determinant vanishes a.e. on A_1 x...x A_q. Fix g = g_q in E^o. Expand the determinant along the last column (S^*g_i(w_q))_{i<=q}: the coefficient of S^*g(w_q) is Delta'(w_1,...,w_{q-1}) and the coefficients of S^*g_i(w_q), i < q, depend only on w_1,...,w_{q-1}. By Fubini we can fix (w_1,...,w_{q-1}) in G such that the determinant vanishes for a.e. w_q in A_q. Hence S^*g restricted to A_q is a linear combination of the restrictions of S^*g_1,...,S^*g_{q-1} to A_q. So the operator E^o = (X/E)^* -> L_infty(A_q), g -> S^*g|A_q, has rank <= q-1. It is the adjoint of L_1(A_q) -> X -> X/E, which therefore has finite rank, so S(L_1(A_q)) is finite-dimensional. This contradicts Remark 3. The claim is proved.

Let M = max ||S^*g_i||_infty and choose kappa_0 > 0 such that G = {|Delta| > kappa_0} has positive measure in A_1 x...x A_q. The set of real q x q matrices with entries bounded by M and |det| >= kappa_0/2 is compact and consists of invertible matrices, so there is C with |b|_1 <= C max_i |sum_j t_{ij} b_j| for all such matrices (t_ij) and all b. The determinant is uniformly continuous on matrices with entries in [-M,M]; choose tau > 0 such that changing all entries by at most tau changes det by at most kappa_0/2. Divide every A_j into finitely many sets on which all S^*g_i have oscillation <= tau. Some product A'_1 x...x A'_q of such sets (of positive measure) meets G in a set of positive measure. For x_j in C_S(A'_j) the number g_i(x_j) is an average of values of S^*g_i on A'_j, so it differs by at most tau from (S^*g_i)(w_j) for almost every w_j in A'_j; taking (w_j) in G we see that |det(g_i(x_j))| >= kappa_0/2. Since g_i(e) = 0, 

  |b|_1 <= C max_i |g_i( e + sum b_j x_j )| <= C max_i ||g_i|| . || e + sum b_j x_j ||. QED

LEMMA 5 (functionals before points). Let e_1,...,e_p be linearly independent vectors of X with ||e_i|| <= 2 (p = 0 is allowed), A_1,...,A_q subset Omega_0 and 0 < eps < 1. Then there are sets A'_j subset A_j, a finite set F in the unit sphere of X^*, and kappa > 0 with the following properties. For a choice x = (x_j), x_j in C_S(A'_j), and scalars c = (a,b) put w(c,x) = sum_i a_i e_i + sum_j b_j x_j. Then for ALL choices x, x' and all c

 (a) ||w(c,x)|| >= kappa |c|_1,
 (b) max_{f in F} f(w(c,x)) >= (1+eps)^{-1} ||w(c,x)||,
 (c) ||w(c,x')|| <= (1+eps) ||w(c,x)||.

These properties remain true if the A'_j are replaced by smaller sets.

Proof. Apply Lemma 4 to E = span(e_i); this gives smaller sets and kappa_1 with ||w|| >= kappa_1 |b|_1. There is kappa_2 > 0 with ||sum a_i e_i|| >= kappa_2 |a|_1. So kappa_2 |a|_1 <= ||w|| + 2|b|_1 <= (1 + 2/kappa_1)||w||, and (a) holds with some kappa in (0,1], also for all smaller sets.

Now put tau = kappa eps/16 and let N be a finite tau-net of the unit sphere of l_1^{p+q}. Treat the elements c = (a,b) of N one after another. Let A_j denote the current sets. Put s(c) = sup{ ||w(c,x)|| : x_j in C_S(A_j) }. Choose x^0 with ||w(c,x^0)|| > s(c) - tau, and f_c in the unit sphere of X^* with f_c(w(c,x^0)) = ||w(c,x^0)||. If b_j >= 0 replace A_j by {w in A_j : S^*f_c(w) > f_c(x^0_j) - tau}, if b_j < 0 by {w in A_j : S^*f_c(w) < f_c(x^0_j) + tau}. These sets have positive measure since f_c(x^0_j) is an average of values of S^*f_c on A_j. For every choice x from the new sets, and from all later smaller sets,

  s(c) - 2 tau <= f_c(w(c,x)) <= ||w(c,x)|| <= s(c).

Let A'_j be the sets at the end and F = {f_c : c in N}. Let |c|_1 = 1 be arbitrary and c' in N with |c - c'|_1 <= tau. All vectors involved have norm <= 2, so ||w(c,x) - w(c',x)|| <= 2 tau. Hence f_{c'}(w(c,x)) >= s(c') - 4 tau >= ||w(c,x)|| - 6 tau and ||w(c,x')|| <= s(c') + 2 tau <= ||w(c,x)|| + 6 tau. As ||w(c,x)|| >= kappa and 6 tau/kappa = 3 eps/8, and 1 - 3eps/8 >= (1+eps)^{-1}, this gives (b) and (c) for |c|_1 = 1, hence for all c. QED

LEMMA 6 (making the functionals constant). Let T: L_1 -> X be bounded, let F' subset F be finite subsets of X^*, let A_1,...,A_q be pairwise disjoint sets such that T^*f is a.e. constant on every A_j for f in F', and let zeta > 0. Then there are A'_j subset A_j and an operator T': L_1 -> X with ||T' - T|| <= zeta such that T'^*f is a.e. constant on every A'_j for all f in F, and T'^*f = T^*f on [0,1] for all f in F'. Moreover T' - T = sum_b phi_b(.) g_b is a finite sum with phi_b in (L_1)^*, g_b in X, sum_b ||phi_b|| ||g_b|| <= zeta.

Proof. Choose f_1,...,f_r in F' forming a basis of span F' and f_{r+1},...,f_m in F such that f_1,...,f_m is a basis of span F. Choose g_1,...,g_m in X with f_a(g_b) = 1 if a = b and 0 otherwise. Let C = 1 + sum ||g_b||. Choose A'_j subset A_j and numbers t_{bj} such that |T^*f_b - t_{bj}| <= zeta/C on A'_j for r < b <= m. Put

  T'h = Th - sum_j sum_{b>r} ( int_{A'_j} (T^*f_b - t_{bj}) h ) g_b.

Since the A'_j are disjoint, the functionals phi_b(h) = - sum_j int_{A'_j} (T^*f_b - t_{bj}) h have norm <= zeta/C, so sum_{b>r} ||phi_b|| ||g_b|| <= zeta, in particular ||T' - T|| <= zeta. Further T'^*f = T^*f - sum_j sum_{b>r} f(g_b) (T^*f_b - t_{bj}) 1_{A'_j}. For f = f_a, a <= r, this is T^*f_a. For f = f_a, a > r, it equals t_{aj} on A'_j. By linearity the lemma follows. QED

*Free families.* For a set A and g in L_infty put osc_A(g) = ess sup_A g - ess inf_A g. This is a seminorm, osc_A(g) <= 2||g||_infty, and osc_{A'}(g) <= osc_A(g) if A' subset A. Let V: L_1 -> Z be a bounded operator into a Banach space Z. For sets A_1,...,A_n and a probability vector q = (q_1,...,q_n) we have

(F1)  diam sum_i q_i C_V(A_i) = sup{ sum_i q_i osc_{A_i}(V^*f) : f in Z^*, ||f|| <= 1 }.

For c > 0 the family (A_1,...,A_n) is called c-free for V if

(F2)  sup{ sum_i q_i osc_{A'_i}(V^*f) : ||f|| <= 1 } >= c for all sets A'_i subset A_i and all probability vectors q.

If (A_i) is c-free for V, then so are all its subfamilies and all families (A'_i) with A'_i subset A_i.

LEMMA 6a (free families contain l_1^n). Let V: L_1 -> Z, ||V|| <= 2, 0 < c <= 1, and let (A_1,...,A_n) be c-free for V. Then there are sets A*_i subset A_i such that ||sum_i a_i x_i|| >= (c/3) sum_i |a_i| for all real a_i and ALL x_i in C_V(A*_i). In particular sup{ E||(1/n) sum_i r_i V h_i|| : ||h_i||_1 <= 1 } >= c/3, where r_i are independent random signs.

Proof. Let theta = c/100 and let N be a finite theta-net (for |.|_1) in the set of probability vectors. We treat the q in N one after another; A_i denotes the current sets. Fix q. We perform steps of the following kind. Choose f, ||f|| <= 1, with sum_i q_i osc_{A_i}(V^*f) > c - theta. Let v_i = osc_{A_i}(V^*f), let t_i be the mean of the essential supremum and the essential infimum of V^*f on A_i, and let v'_i, t'_i be the largest multiples of theta which are <= v_i, <= t_i. There are at most L vectors (v'_i,t'_i)_{i<=n}, where L depends only on theta and n. Choose signs e = (e_1,...,e_n) which have not been used in an earlier step (for this q) together with the same vector (v'_i,t'_i)_i, and replace A_i by {w in A_i : e_i (V^*f(w) - t_i) > v_i/2 - theta}; this set has positive measure. After at most 2^n L steps there is a vector (v'_i,t'_i)_i which has been used with all 2^n sign vectors. Then we stop and pass to the next q.

Let f_e be the functional which was used for this vector (v'_i,t'_i)_i and the signs e. If x_i in C_V(A_i), A_i the sets at the end (or smaller sets), then e_i(f_e(x_i) - t'_i) >= v'_i/2 - 2 theta for all i. The same is true for -e, so g = (f_e - f_{-e})/2 satisfies ||g|| <= 1 and e_i g(x_i) >= v'_i/2 - 2 theta. Hence

  ||sum_i e_i q_i x_i|| >= sum_i q_i v'_i/2 - 2 theta >= (c - 2 theta)/2 - 2 theta = c/2 - 3 theta.

If sum |a_i| = 1, choose q in N with sum | |a_i| - q_i | <= theta and signs e_i with a_i = e_i|a_i|. As ||x_i|| <= 2, ||sum a_i x_i|| >= c/2 - 5 theta >= c/3. For h_i in D(A*_i) this gives E||(1/n) sum r_i V h_i|| >= c/3. QED

LEMMA 6b (stabilisation). Let V: L_1 -> Z be bounded, Omega_1 a set and d: (0,infinity) -> {1,2,...} a function such that for every c > 0 no family of d(c) subsets of Omega_1 is c-free for V. Let A_1,...,A_n subset Omega_1 and eps > 0. Then there are A'_i subset A_i such that for all A''_i subset A'_i, all f in Z^* with ||f|| <= 1 and all c > eps we have osc_{A''_i}(V^*f) > c for fewer than d(c - eps) indices i.

Proof. As osc_{A''_i} <= osc_{A'_i} it is enough to consider A''_i = A'_i. For a nonempty I subset {1,...,n}, a probability vector q on I and sets D = (D_i)_{i<=n} let G(D,I,q) = sup{ sum_{i in I} q_i osc_{D_i}(V^*f) : ||f|| <= 1 }. If the sets D_i are made smaller, then G does not increase, and |G(D,I,q) - G(D,I,q')| <= 2||V|| |q - q'|_1. For every I choose a finite set Q_I of probability vectors on I such that every q has a distance |q - q'|_1 <= eps/(8||V|| + 1) from some q' in Q_I. Treat the finitely many pairs (I,q), q in Q_I, one after another; for each of them replace the current sets D by smaller sets D' such that G(D',I,q) <= eps/4 + inf G(D'',I,q), where the infimum is taken over all D'' with D''_i subset D_i for all i. Let A' = (A'_i) be the sets at the end. Then G(D'',I,q) >= G(A',I,q) - eps/4 for all D'' with D''_i subset A'_i and all q in Q_I, hence G(D'',I,q) >= G(A',I,q) - 3eps/4 for all probability vectors q on I. Let ||f|| <= 1, c > eps and suppose that I = {i : osc_{A'_i}(V^*f) > c} is not empty. Then G(A',I,q) > c for every q, so G(D'',I,q) >= c - eps for all D'' and q as above. This means that (A'_i)_{i in I} is (c - eps)-free for V. These sets are contained in Omega_1, so I has fewer than d(c - eps) elements. QED

## 3. The large tree

A tree 𝒯 below is a set of finite sequences; the root is the empty sequence o; a node mu of level N has 2 n_mu immediate successors (mu,i,+), (mu,i,-), 1 <= i <= n_mu, of level N+1, where 1 <= n_mu < infinity. |mu| is the level.

PROPOSITION 7. Let X have the CPCP and let T: L_1 -> X be a non-representable operator with ||T|| <= 1. Let eta_0 >= eta_1 >= ... > 0 and 0 < eps < 1/2. Then there are delta_1 > 0, an operator S: L_1 -> X with ||S|| <= 2, a tree 𝒯, and for every node mu a set A_mu and a density h_mu in D(A_mu) such that with x_mu = S h_mu the following holds.

 (T0) S - T = sum_b phi_b(.) g_b with phi_b in (L_1)^*, g_b in X, sum_b ||phi_b|| ||g_b|| <= 1 (a finite or countable sum).
 (T1) A_{(mu,i,+)}, A_{(mu,i,-)} subset A_mu.
 (T2) ||u - v|| >= delta_1 for all u in C_S(A_{(mu,i,+)}), v in C_S(A_{(mu,i,-)}).
 (T3) ||(1/n_mu) sum_i x_{(mu,i,+)} - x_mu|| <= eta_{|mu|} and ||(1/n_mu) sum_i x_{(mu,i,-)} - x_mu|| <= eta_{|mu|}.
 (T4) Let mu_1 = o, mu_2, mu_3,... be the enumeration of 𝒯 level by level, and B_mu = span{ x_{(mu,i,+)} - x_mu, x_{(mu,i,-)} - x_mu : i <= n_mu }. The 2n_mu vectors which span B_mu are linearly independent, and (R x_o, B_{mu_1}, B_{mu_2}, ...) is an FDD of its closed linear span with constant 1 + eps.

If moreover X has no finite cotype, then the construction can be made such that there are finite-dimensional subspaces Z_1, Z_2,... of X with

 (T5) (R x_o, B_{mu_1} + Z_1, B_{mu_2} + Z_2, ...) is an FDD of its closed linear span with constant 1 + eps, and every B_{mu_k} + Z_k has a basis with basis constant <= 100.

For (T5) we need the following known fact (Pelczynski; Johnson-Rosenthal-Zippin), with a direct proof.

LEMMA 8. Let E be a finite-dimensional space. There are a finite-dimensional space W with a monotone basis and operators iota: E -> W, q: W -> E with q iota = Id_E, ||iota|| <= 2, ||q|| <= 1. 

Proof. Let n = dim E and (e_i, e_i^*) an Auerbach basis. For l, i in {1,...,n} put v_{(l-1)n+i} = e_i and phi_{(l-1)n+i} = e_i^*/n. For x in E and J = (l-1)n + m, 0 <= m < n or J = n^2, we have sum_{j<=J} phi_j(x) v_j = ((l-1)/n) x + (1/n) sum_{i<=m} e_i^*(x) e_i, of norm <= ((l-1)/n + m/n)||x|| <= 2||x||, and for J = n^2 the sum is x. Let W = R^{n^2} with ||a||_W = max_J || sum_{j<=J} a_j v_j ||. This is a norm (if it is 0 then all a_j v_j = 0), the unit vectors are a monotone basis, and iota(x) = (phi_j(x))_j, q(a) = sum_j a_j v_j have the required properties. QED

Proof of Proposition 7. Let Omega_0, delta be as in Lemma 2 (ii) for the given T. Put eps' = eps/4 (< 1/8).

We construct by induction on k = 0,1,2,... : a finite set P_k = {mu_1,...,mu_k} of "processed" nodes and a finite set Q_k of "active" nodes (P_0 = empty, Q_0 = {o}); pairwise disjoint sets A^k_nu subset Omega_0 for nu in Q_k; densities h_nu for nu in P_k (never changed later); operators T_k; finite sets F_0 subset F_1 subset ... of functionals of norm one; finite-dimensional spaces Z_1,...,Z_k (Z_k = {0} in the first part of the proposition); numbers kappa_k, zeta_k > 0. We put T_{-1} = T, F_{-1} = empty.

The numbers zeta_k will satisfy

(2)  zeta_k <= 2^{-k-5} min( delta, eta_{|mu_j|} (1 <= j <= k), eps' kappa_j (0 <= j <= k) ), and ||T_k - T_{k-1}|| <= zeta_k.

Consequently S = lim T_k exists, and for every k >= 0

(3)  ||S - T_{k-1}|| <= sum_{j>=k} zeta_j <= 2^{-4} min( delta, eta_{|mu_k|} (if k >= 1), eps' kappa_k ), and the same bound holds for ||T_m - T_{k-1}||, m >= k.

In particular ||T_k|| <= 2, ||S|| <= 2, and diam C_{T_k}(A) > delta - delta/8 = 7 delta/8 for all A subset Omega_0, so Lemmas 4 and 5 can be applied to T_k with delta' = 7 delta/8.

The induction hypothesis at time k is:

(I_k) For every choice of h_nu in D(A^k_nu), nu in Q_k, the system consisting of the T_{k-1}h_nu, nu in P_k cup Q_k, and of fixed bases of Z_1,...,Z_k consisting of unit vectors satisfies: if w is the linear combination of this system with coefficients c, then ||w|| >= kappa_k |c|_1 and max_{f in F_k} f(w) >= (1+eps')^{-1}||w||.

(II_k) For all f in F_k and nu in Q_k the function T_k^*f is a.e. constant on A^k_nu. T_k^*f = T_{k-1}^*f for f in F_{k-1}.

(III_k) If k >= 1, then f = 0 on Z_k for all f in F_{k-1}.

*Start k = 0.* Apply Lemma 5 to the operator T, p = 0, q = 1, the set Omega_0 and eps'. We get a set A subset Omega_0, F_0, kappa_0. Choose zeta_0 by (2) and apply Lemma 6 with F' = empty, F = F_0, zeta = zeta_0: we get A^0_o and T_0.

*Step k-1 -> k (k >= 1).* Let mu = mu_k be the active node of smallest level (the first one in some fixed order), N = |mu|. The order of the choices is the following.

(i) By Lemma 1, applied to T_{k-1} and A^{k-1}_mu, there are n = n_mu and pairwise disjoint A_1,...,A_n subset A^{k-1}_mu with diam (1/n) sum C_{T_{k-1}}(A_i) < eta_N/4. Choose g_i in D(A_i) arbitrarily and fix h_mu = (1/n) sum g_i in D(A^{k-1}_mu). Put A_mu := A^{k-1}_mu.

(ii) For every i we have diam C_{T_{k-1}}(A_i) > 7delta/8, so there is a functional f of norm one with ess sup_{A_i} T_{k-1}^*f - ess inf_{A_i} T_{k-1}^*f > 7delta/8. Hence there are disjoint A_i^+, A_i^- subset A_i such that every value of T_{k-1}^*f on A_i^+ exceeds every value on A_i^- by at least 7delta/8. So ||T_{k-1}h - T_{k-1}h'|| >= 7delta/8 for h in D(A_i^+), h' in D(A_i^-).
 The nodes (mu,i,+), (mu,i,-) with the sets A_i^+, A_i^- become active; mu becomes processed. So P_k = P_{k-1} cup {mu}, Q_k = (Q_{k-1} minus {mu}) cup {(mu,i,+),(mu,i,-) : i <= n}. The active sets are still pairwise disjoint.

(iii) First application of Lemma 5: operator T_{k-1}, the vectors e_i are the T_{k-1}h_nu, nu in P_k, together with the bases of Z_1,...,Z_{k-1}, and the sets are the current sets of the active nodes nu in Q_k; the eps of the lemma is eps'. The e_i are linearly independent: by (I_{k-1}) (used with h_mu in D(A^{k-1}_mu)) and (3) a linear combination of them with coefficients c has norm >= (kappa_{k-1} - 2^{-4} eps' kappa_{k-1})|c|_1. We get smaller active sets, a finite set F'_k, which we enlarge by F_{k-1}, and kappa'_k. 

(iv) Only for (T5): choice of Z_k. Fix one choice h^0_nu of densities on the current sets of the nodes nu = (mu,i,±) and let E = span{ T_{k-1}h^0_{(mu,i,±)} - T_{k-1}h_mu : i <= n }. Let W, iota, q be as in Lemma 8 for this E. The space H = {x in X : f(x) = 0 for all f in F'_k} has finite codimension in X, so it has no finite cotype either; by the Maurey-Pisier theorem it contains l_infty^m (1+1/2)-isomorphically for every m, hence, as every finite-dimensional space embeds (1+1/4)-isomorphically in some l_infty^m, there are a subspace Z_k of H and an isomorphism J_k: ker q -> Z_k with ||w|| <= ||J_k w|| <= 2||w|| for w in ker q. Fix a basis of Z_k consisting of unit vectors. In the first part of the proposition put Z_k = {0}.

(v) Second application of Lemma 5: the same as in (iii), but the basis of Z_k is added to the vectors e_i. (Linear independence: if e + z = 0 with z in Z_k and e in the span of the old vectors, then F'_k vanishes on z = -e, and by (b) for F'_k we get e = 0.) We get smaller active sets, a finite set F''_k and kappa''_k. Put F_k = F'_k cup F''_k and kappa_k = min(kappa'_k, kappa''_k). 

(vi) Choose zeta_k > 0 by (2) and apply Lemma 6 to T_{k-1}, F' = F_{k-1}, F = F_k, the active sets and zeta = zeta_k. We get T_k and the final sets A^k_nu, nu in Q_k. 

(I_k), (II_k), (III_k) hold: (I_k) by (v), since (a), (b) of Lemma 5 are inherited by smaller sets; (II_k) by Lemma 6 and (II_{k-1}) (which is the hypothesis on F' in Lemma 6, because the new active sets are subsets of the old ones); (III_k) because F_{k-1} subset F'_k. This finishes the induction. Every node is processed at some time, because the active node of smallest level is always processed first. 

*Verification.* Let x_nu = S h_nu for nu in 𝒯. 

(T0) follows from Lemma 6 and sum_k zeta_k <= 1. (T1) is clear, since A_{(mu,i,±)} is a subset of A_i^± subset A_mu.

(T2) By (ii), (3) and A_{(mu,i,±)} subset A_i^±: ||Sh - Sh'|| >= 7delta/8 - 2.2^{-4}delta = 3delta/4 =: delta_1.

(T3) Let mu = mu_k, N = |mu|. The densities h_{(mu,i,+)} lie in D(A_i), so by (i) ||(1/n) sum_i T_{k-1}h_{(mu,i,+)} - T_{k-1}h_mu|| <= eta_N/4, and by (3) the same expression with S is <= eta_N/4 + 2.2^{-4} eta_N < eta_N. The same for "-".

(T4), (T5). Let Y_k = span{ x_nu : nu in P_k cup Q_k } + Z_1 + ... + Z_k. For nu in Q_k the density h_nu, which is chosen later, lies in D(A^k_nu). So (I_k) can be applied to the actual densities. If w is a linear combination of the system in (I_k) with coefficients c and w^S is the same linear combination with T_{k-1}h_nu replaced by x_nu = Sh_nu, then by (3) 

(4)  ||w - w^S|| <= 2^{-4} eps' kappa_k |c|_1 <= 2^{-4} eps' ||w||.

Hence max_{f in F_k} f(w^S) >= ((1+eps')^{-1} - eps'/16)||w|| >= ((1+eps')^{-1} - eps'/16)(1+eps'/16)^{-1}||w^S|| >= (1 + 2eps')^{-1}||w^S|| (as eps' < 1/8: the left factor is at least (1 - eps' - eps'/16)(1 - eps'/16) >= 1 - 9eps'/8, and (1+2eps')^{-1} <= 1 - 2eps' + 4eps'^2 <= 1 - 3eps'/2). So

(5)  ||y|| <= (1+eps) max_{f in F_k} f(y) for y in Y_k; and the system (x_nu)_{nu in P_k cup Q_k} together with the bases of Z_1,...,Z_k is linearly independent.

Next, every f in F_k vanishes on B_{mu_j} and on Z_j for j > k. For Z_j this is (III_j) and F_k subset F_{j-1}. For B_{mu_j}: by (II) S^*f = lim_m T_m^*f = T_k^*f, which is constant on each A^k_nu, nu in Q_k. The node mu_j, j > k, is equal to or a successor of some nu in Q_k, so h_{mu_j} and all h_{(mu_j,i,±)} are densities on A^k_nu. Therefore f(x_{(mu_j,i,±)}) = f(x_{mu_j}).

So for y in Y_k and v in span of the B_{mu_j}, Z_j, j > k, (5) gives ||y|| <= (1+eps) max_{F_k} f(y+v) <= (1+eps)||y+v||. Since Y_0 = R x_o and Y_k = Y_{k-1} + B_{mu_k} + Z_k, this is the FDD property in (T4) (case Z_k = {0}) and in (T5). In (T5) the subspace generated by R x_o and the B_{mu_k} has the FDD (B_{mu_k}), so (T4) holds too. Linear independence in (T4) follows from (5).

It remains to find the basis of B_{mu_k} + Z_k in (T5). We use the notation of step k. For b in B_{mu_k} let b^0 in E be the vector with the same coefficients with respect to the vectors T_{k-1}h^0_{(mu,i,±)} - T_{k-1}h_mu. By (c) in (iii) and by (4) (which holds for the first system too because kappa_k <= kappa'_k) we have (1/2)||b^0|| <= ||b|| <= 2||b^0||. Moreover, as in (5), with F'_k in place of F_k: ||b|| <= (1+eps) max_{F'_k} f(b) = (1+eps) max_{F'_k} f(b+z) <= (3/2)||b+z|| for z in Z_k, because F'_k vanishes on Z_k. So ||z|| <= (5/2)||b+z||. Define Theta: W -> B_{mu_k} + Z_k by Theta(iota(b^0) + w) = b + J_k w for b^0 in E, w in ker q. This is a linear bijection. If a = iota(b^0) + w, then b^0 = q(a), w = a - iota q(a), so ||Theta a|| <= 2||a|| + 2.3||a|| = 8||a||. Conversely ||a|| <= 2||b^0|| + ||w|| <= 4||b|| + ||z|| <= (6 + 5/2)||Theta a||. Hence the image of the monotone basis of W is a basis of B_{mu_k} + Z_k with constant <= 8 . 8.5 = 68. QED

## 4. Theorem B

THEOREM B. Let X have the CPCP, fail the RNP and have no finite cotype. Then X has a closed subspace Y with a Schauder basis that fails the RNP.

Proof. By Lemma 2 (i) there is a non-representable T: L_1 -> X with ||T|| <= 1. Apply Proposition 7 with (T5), eps = 1/4 and eta_N = 2^{-N}. Let Y be the closed linear span of x_o and all B_{mu_k} + Z_k. By (T5) and Section 0, Y has a basis. All x_mu lie in Y. We show that Y fails the RNP.

For a node mu of level M and N >= M let y_mu^{(N)} be the average of the x_nu over the successors nu of mu of level N, where the weight of nu is the product of the numbers 1/(2n_lambda) over the nodes lambda with mu <= lambda < nu. By (T3), ||(1/(2n_nu)) sum_{i,±} x_{(nu,i,±)} - x_nu|| <= eta_{|nu|}, so ||y_mu^{(N+1)} - y_mu^{(N)}|| <= eta_N and y_mu = lim_N y_mu^{(N)} exists in Y. We have y_mu^{(N)} = (1/(2n_mu)) sum_{i,±} y_{(mu,i,±)}^{(N)} for N > M, so 

  y_mu = (1/(2n_mu)) sum_{i,±} y_{(mu,i,±)}, and ||y_mu|| <= 2.

By (T1) x_nu in C_S(A_mu) for all successors nu of mu, so y_mu lies in the closure of C_S(A_mu), and (T2) gives ||y_{(mu,i,+)} - y_{(mu,i,-)}|| >= delta_1. Let (nu_N)_{N>=0} be the random branch of 𝒯 with nu_0 = o in which nu_{N+1} is chosen uniformly among the 2n successors of nu_N. Then M_N = y_{nu_N} is a bounded Y-valued martingale. Given nu_N = mu, 

 E||M_{N+1} - M_N|| = (1/(2n_mu)) sum_i ( ||y_{(mu,i,+)} - y_mu|| + ||y_{(mu,i,-)} - y_mu|| ) >= delta_1/2.

So M_{N+1} - M_N does not tend to 0 in L_1; since (M_N) is bounded, it does not converge almost surely. So Y fails the RNP. QED

## 5. Theorem C

THEOREM C. Let X have the CPCP, let L be a Banach lattice without subspaces isomorphic to c_0, let j: X -> L and T: L_1 -> X be bounded operators. Then jT is representable. In particular, if X is isomorphic to a subspace of L, then the CPCP of X implies the RNP of X.

Proof. The last sentence follows from the first one: if j is an isomorphic embedding and jT is represented by phi, then phi has a.e. values in j(X) (it is a.e. a limit of averages jT(1_I/|I|)), so T is represented by j^{-1} phi; now use Lemma 2 (i).

Assume that X has the CPCP, ||j|| <= 1, ||T|| <= 1 and that jT is not representable.

*Step 1: reduction to L_1(mu).* Let L_0 be the closed sublattice of L generated by the separable set jT(L_1). L_0 is a separable Banach lattice without subspaces isomorphic to c_0. We use the following facts from Lindenstrauss-Tzafriri, Classical Banach Spaces II. (Theorem 1.c.4) In a Banach lattice which has no subspace isomorphic to c_0 every norm bounded increasing sequence converges in norm; in particular it is order continuous. L_0 has a weak unit: if (x_n) is dense in the unit ball of L_0, put u = sum 2^{-n}|x_n|; if v >= 0 and v ^ u = 0, then v ^ |x_n| = 0 for all n, and approximating v/||v|| by the x_n we get v = v ^ v = 0. (Theorem 1.b.14) An order continuous Banach lattice with a weak unit is order isometric to an ideal L' of L_1(mu), mu a probability measure, with a lattice norm ||.||' on L' such that L' is dense in L_1(mu) and ||f||_{L_1(mu)} <= ||f||' for f in L'. So we may assume that L_0 = L'. Since L' is separable, L_1(mu) is separable. Let i: L' -> L_1(mu) be the inclusion and V = i j T: L_1 -> L_1(mu), ||V|| <= 1.

(a) The unit ball of L' is closed in L_1(mu): let ||f_n||' <= 1 and f_n -> f in L_1(mu). Passing to a subsequence we may assume f_n -> f a.e. Let g_n = inf_{m>=n} |f_m|. Then 0 <= g_n <= |f_n|, so g_n in L', ||g_n||' <= 1, and g_n is increasing. So g_n converges in the norm of L', the limit has norm <= 1, and it is the a.e. limit |f|. So |f| in L' and f in L' with ||f||' <= 1.

(b) V is not representable. Suppose Vh = int h phi with a bounded strongly measurable phi: [0,1] -> L_1(mu). For almost every w, phi(w) is the limit in L_1(mu) of phi_n(w) = V(1_I/|I|), I = I_n(w) the dyadic interval of length 2^{-n} that contains w. As phi_n(w) lies in the unit ball of L', (a) shows phi(w) in L', ||phi(w)||' <= 1 for almost every w. The inclusion i is an injective continuous map between complete separable metric spaces, so by the Lusin-Souslin theorem i(B) is a Borel set of L_1(mu) for every Borel set B of L'. Hence phi (changed on a null set) is Borel measurable as a map into the separable space L', so it is strongly measurable and bounded as a map into L'. For h in L_1 the integral int h phi in L' is mapped by i to int h phi = Vh = i(jTh). Since i is injective, jTh = int h phi in L'. So jT is representable, a contradiction.

*Step 2.* By Lemma 2 (ii), applied to V: L_1 -> L_1(mu), there are Omega_0 and delta > 0 with diam C_V(A) > delta for all A subset Omega_0. Consequently, for no A subset Omega_0 the restriction V|L_1(A) is representable: if it were represented by phi, then there would be A' subset A with diam phi(A') < delta/2, and diam C_V(A') <= delta/2. 

For a set A put

  e(A) = lim_{s->0} sup{ int_P |x| dmu : x in C_V(A), mu(P) <= s } (between 0 and 1).

(a) If A subset B then e(A) <= e(B). If A = A_1 cup ... cup A_k then e(A) = max_i e(A_i), because C_V(A) is contained in the convex hull of the union of the C_V(A_i).

(b) e(A) > 0 for A subset Omega_0. If e(A) = 0, then the bounded set C_V(A) is equi-integrable, so it is relatively weakly compact (Dunford-Pettis). Hence V|L_1(A) is weakly compact, and by the theorem of Dunford-Pettis-Phillips (Diestel-Uhl, Ch. III.2) it is representable, a contradiction.

(c) There are Omega_1 subset Omega_0 and c > 0 with e(A) >= c for all A subset Omega_1. Otherwise for every k every subset of Omega_0 of positive measure contains a set A of positive measure with e(A) < 1/k. By exhaustion and (a) there is a finite union B_k subset Omega_0 of such sets with |Omega_0 minus B_k| < 2^{-k-1}|Omega_0| and e(B_k) < 1/k. Then B = intersection of the B_k, k >= 1, has positive measure and e(B) = 0, a contradiction to (b).

(d) Let c* = inf{ e(A) : A subset Omega_1 } >= c > 0. Choose Omega_2 subset Omega_1 with e(Omega_2) <= (1 + 1/16)c*. Then c* <= e(A) <= (1 + 1/16)c* for all A subset Omega_2.

*Step 3.* Claim: for all n and all A_1,...,A_n subset Omega_2 (disjoint or not) the diameter of (1/n) sum_i C_V(A_i) in L_1(mu) is at least (9/16)c*. 

Let eps = c*/16 and choose y_i in C_V(A_i) arbitrarily. Let d_0 > 0 be such that int_P |x| <= (1+1/16)c* + eps for all x in C_V(Omega_2) and mu(P) <= d_0. Choose successively for i = 1,...,n: a number 0 < d_i <= d_0/n such that mu(P) <= d_i implies int_P |x_j| <= eps/n for all j < i and int_P |y_l| <= eps/n for all l <= n; then x_i in C_V(A_i) and P_i with mu(P_i) <= d_i and int_{P_i} |x_i| >= c* - eps (possible since e(A_i) >= c*). Let P = union of the P_i and P'_i = P_i minus the union of the P_j, j > i. The P'_i are disjoint, and

  int_{P'_i} |x_i| >= c* - eps - sum_{j>i} int_{P_j} |x_i| >= c* - 2 eps.

Since mu(P) <= d_0, int_{P minus P'_i} |x_i| <= (1+1/16)c* + eps - (c* - 2 eps) = c*/16 + 3 eps. Moreover int_P |y_l| <= sum_j int_{P_j} |y_l| <= eps. Therefore

  || sum_i x_i - sum_i y_i || >= sum_i int_{P'_i} |x_i| - sum_i int_{P minus P'_i} |x_i| - sum_l int_P |y_l| >= n(c* - 2 eps) - n(c*/16 + 3 eps) - n eps = n c* (1 - 1/16 - 6/16) = (9/16) n c*.

This proves the claim. 

*Step 4.* Since ||ij|| <= 1, the claim gives diam (1/n) sum_i C_T(A_i) >= (9/16)c* in X for all n and all A_1,...,A_n subset Omega_2. This contradicts Lemma 1 for A = Omega_2 and eta = c*/2. QED

## 6. Theorem A

THEOREM A. Let X have the CPCP, let T: L_1 -> X be a non-representable bounded operator and let j: X -> X_1 be a bounded operator into a Banach space X_1 with the following two properties.

(F)  For every c > 0 every set A_0 contains a set A such that for some d in {1,2,...} no family of d subsets of A is c-free for jT.
(R)  Every bounded operator R: L_1 -> X for which jR is representable is itself representable.

Then X has a closed subspace Y with a Schauder basis that fails the RNP. (Y even has an FDD with constant 1+eps into spaces of dimension at most 2.) 

*When does (F) hold?* If jT has arbitrarily long c-free families, c <= 1, ||jT|| <= 2, then by Lemma 6a sup{ E||(1/n) sum_i r_i jT h_i|| : ||h_i||_1 <= 1 } >= c/3 for all n. If X_1 has type p > 1 with constant K_p, E||sum r_i v_i|| <= K_p (sum ||v_i||^p)^{1/p}, then this supremum is at most K_p ||jT|| n^{1/p - 1}, which tends to 0. So (F) holds (even with A = A_0 and with d depending only on c) for every T if X_1 has non-trivial type.

*When does (R) hold?* It is trivial for X_1 = X, j = Id. More generally we have

LEMMA 6c. Let X have the CPCP, let X_0 be a closed subspace of X with the RNP, X_2 a Banach space with the RNP, L a Banach lattice without subspaces isomorphic to c_0, and let j: X -> X_1, j_2: X -> X_2, j_3: X -> L be bounded operators with 

(6)  dist(x, X_0) <= ||jx|| + ||j_2 x|| + ||j_3 x|| for all x in X.

Then (R) holds.

Proof. Let R: L_1 -> X be bounded and jR representable. j_2R is representable by the RNP of X_2 and j_3R is representable by Theorem C. So with Jx = (jx, j_2x, j_3x) the operator JR into X_1 + X_2 + L is represented by a bounded strongly measurable function psi. Almost all values of psi lie in the closure Z_0 of J(X), because psi is a.e. a limit of averages JR(1_I/|I|). Let pi: X -> X/X_0 be the quotient map. By (6) there is a bounded operator B: Z_0 -> X/X_0 with BJ = pi. So pi R is represented by psi_1 = B psi. Write psi_1 = sum_{k>=0} g_k with countably valued measurable functions g_k, ||g_0||_infty <= ||psi_1||_infty + 1 and ||g_k||_infty <= 2^{-k+1} for k >= 1. Choose for every value v of g_k a vector x_k(v) in X with pi x_k(v) = v and ||x_k(v)|| <= 2||v||. Then phi_0 = sum_k x_k(g_k) converges uniformly, it is bounded and strongly measurable, and pi phi_0 = psi_1. Let R_0 h = int h phi_0. Then pi(R - R_0) = 0, so R - R_0 is an operator into X_0, and it is representable by the RNP of X_0. Hence R is representable. QED

COROLLARY A1. The statement is true for every X for which there are X_0, X_2, L, j, j_2, j_3 as in Lemma 6c with a space X_1 of non-trivial type. In particular it is true

 - if X has non-trivial type (X_1 = X, j = Id, X_0 = {0}, j_2 = 0, j_3 = 0);
 - if X has a closed subspace X_0 with the RNP such that X/X_0 has non-trivial type (j the quotient map, j_2 = 0, j_3 = 0);
 - if X is isomorphic to a subspace of X_1 + X_2 + L, where X_1 has non-trivial type, X_2 has the RNP and L is a Banach lattice without subspaces isomorphic to c_0 (X_0 = {0}, coordinate projections).

(If X fails the RNP, a non-representable T exists by Lemma 2 (i), and every such T can be used.)

Theorem A with X_1 = X, j = Id and Lemma 6a show what remains:

COROLLARY A2. Let X have the CPCP and fail the RNP. If X has no closed subspace with a Schauder basis that fails the RNP, then for every non-representable T: L_1 -> X there are c > 0 and a set A_0 such that every set A subset A_0 contains c-free families for T of every finite length. In particular there is c' > 0 such that for every A subset A_0 and every n the set T(D(A)) contains x_1,...,x_n with ||sum a_i x_i|| >= c' sum |a_i| for all real a_i.

Proof of Theorem A. We may assume ||T|| <= 1. Let V = jT and let Omega_0, delta be as in Lemma 2 (ii).

*Step 1.* There are a set Omega_1 subset Omega_0 and a non-increasing function d: (0,infinity) -> {1,2,...} such that for every c > 0 no family of d(c) subsets of Omega_1 is c-free for V. Let m be in {1,2,...}. Call a set A subset Omega_0 m-good with number d if no family of d subsets of A is (1/m)-free for V. A finite union of m-good sets is m-good: let A be the union of A^1,...,A^r, where A^l is m-good with number d_l, and let E_1,...,E_d subset A, d = d_1 + ... + d_r. For every i there is l(i) with |E_i cap A^{l(i)}| > 0, and there is l with l(i) = l for at least d_l indices i. The family of these E_i cap A^l is not (1/m)-free, so (E_i)_{i<=d} is not (1/m)-free. By (F) every subset of Omega_0 contains an m-good set, so by exhaustion there is an m-good set B_m subset Omega_0 with |Omega_0 minus B_m| < 2^{-m-1}|Omega_0|. The intersection Omega_1 of the B_m, m >= 1, has positive measure. If B_m has the number d'_m, then d(c) = max{ d'_1,...,d'_m }, where m is the smallest integer with 1/m <= c, has the required properties.

*Step 2.* We carry out the construction in the proof of Proposition 7 (first part) with eta_N = 2^{-N}, with Omega_1 in place of Omega_0, and with the following addition. Let N >= 1 and let mu_k be the last node of level N-1. After (ii) in the step k-1 -> k the active nodes are exactly the nodes of level N. At this moment, before (iii), we make the active sets smaller such that

 (e1) osc_A( (T_{k-1} - T)^*g ) <= 2^{-N}||g|| for all active sets A and all g in X^*;
 (e2) if f in X_1^*, ||f|| <= 1 and c > 2^{-N}, then osc_A(V^*f) > c for fewer than d(c - 2^{-N}) of the active sets A.

(e1) is possible because T_{k-1} - T has finite rank by Lemma 6, so it is represented by a bounded measurable function with values in a finite-dimensional subspace of X, and every active set contains a set on which the (essential) range of this function has a diameter <= 2^{-N}. (e2) is possible by Lemma 6b. Both properties remain true if the active sets are made still smaller. The rest of the construction is not affected, because every later part of it only requires that the active sets may be made smaller.

By (3), ||S - T_{k-1}|| <= 2^{-4} eta_{N-1} = 2^{-N-3}. So for the final sets A_nu, |nu| = N, and f in X_1^*, ||f|| <= 1, we have osc_{A_nu}((jS)^*f) <= osc_{A_nu}(V^*f) + ||j||(2^{-N} + 2 . 2^{-N-3}) <= osc_{A_nu}(V^*f) + 2||j|| 2^{-N}. Since osc_{A_nu}(V^*f) <= 2||j||, (e2) gives for arbitrary different nodes nu_1,...,nu_{2^m} of level N >= 1, for c > 2^{-N} and all f in X_1^* with ||f|| <= 1

(7)  2^{-m} sum_{i <= 2^m} osc_{A_{nu_i}}((jS)^*f) <= c + 2||j|| 2^{-m} d(c - 2^{-N}) + 2||j|| 2^{-N}.

*Step 3.* Let (i_mu)_{mu in 𝒯} be independent random variables, i_mu uniformly distributed on {1,...,n_mu}. For a finite sequence s of signs define nodes nu(s) by nu(empty) = o and nu(s±) = (nu(s), i_{nu(s)}, ±). So |nu(s)| = |s|. 

*For every realisation* let Y be the closed linear span of the x_{nu(s)}, s a finite sequence of signs. Put B'_s = span{ x_{nu(s+)} - x_{nu(s)}, x_{nu(s-)} - x_{nu(s)} }, a 2-dimensional subspace of B_{nu(s)}. Y is the closed span of R x_o and the B'_s, and by (T4) these spaces, ordered as the nodes nu(s) in the enumeration of 𝒯, form an FDD of Y with constant 1+eps. Every 2-dimensional space has a basis with constant 1 (an Auerbach basis e_1, e_2: |a| = |e_1^*(a e_1 + b e_2)| <= ||a e_1 + b e_2||). By Section 0, Y has a Schauder basis.

*Almost surely Y fails the RNP.* For N >= |s| put

  y_s^{(N)} = 2^{-(N-|s|)} sum x_{nu(t)}, the sum over all t of length N which extend s.

Let G_N be the sigma-algebra generated by the i_mu with |mu| < N. The nodes nu(t), |t| <= N, and the vectors y_s^{(N)} are G_N-measurable (they take only finitely many values). We have

  y_s^{(N+1)} - y_s^{(N)} = 2^{-(N-|s|)} sum_t u_t, u_t = (x_{nu(t+)} + x_{nu(t-)})/2 - x_{nu(t)} = S g_t, g_t = (h_{nu(t+)} + h_{nu(t-)})/2 - h_{nu(t)}, ||g_t||_1 <= 2.

For |t| = N the nodes nu(t) are pairwise different. So, conditionally on G_N, the i_{nu(t)}, |t| = N, are independent and uniformly distributed, the g_t are independent, and by (T3)

  || E(u_t | G_N) || = || (1/n) sum_i (x_{(nu,i,+)} + x_{(nu,i,-)})/2 - x_nu || <= eta_N, where nu = nu(t), n = n_nu.

Hence e_N = E( y_s^{(N+1)} - y_s^{(N)} | G_N ) satisfies ||e_N|| <= eta_N, and 

  M_N = y_s^{(N)} - sum_{|s| <= N' < N} e_{N'},  N >= |s|,

is a martingale with respect to (G_N), bounded by 2 + sum eta_N <= 4. Claim: M_N, and therefore y_s^{(N)}, converges in norm almost surely as N -> infinity. 

*First part.* We show that (j y_s^{(N)})_N is a Cauchy sequence for EVERY realisation; since sum ||e_N|| < infinity, the same is then true for (j M_N)_N. Let 1 <= N < N', |s| <= N and m = N - |s|. For |t| = N let x'_t be the average of the x_{nu(t')} over all t' of length N' which extend t. Then

  y_s^{(N')} - y_s^{(N)} = 2^{-m} sum_t ( x'_t - x_{nu(t)} ), the sum over all t of length N which extend s.

By (T1) and convexity x'_t and x_{nu(t)} lie in C_S(A_{nu(t)}), and the 2^m nodes nu(t) are pairwise different. So by (7)

  || j( y_s^{(N')} - y_s^{(N)} ) || <= sup_{||f|| <= 1} 2^{-m} sum_t osc_{A_{nu(t)}}((jS)^*f) <= c + 2||j|| 2^{-(N-|s|)} d(c - 2^{-N}) + 2||j|| 2^{-N} for c > 2^{-N}.

Fix c > 0. If 2^{-N} <= c/2, then d(c - 2^{-N}) <= d(c/2), so the right-hand side has a limes superior <= c as N -> infinity. As c is arbitrary, the first part is proved.

*Second part.* The probability space of the (i_mu) is a countable product of finite probability spaces, so there is a measure preserving map pi from [0,1] into it. Then M'_N = M_N o pi is a bounded X-valued martingale on [0,1] with respect to G'_N = pi^{-1}(G_N). For h in L_1 the limit T'h = lim_N int h M'_N exists: for h' in L_1(G'_{N_0}) we have int h' M'_N = int h' M'_{N_0} for N >= N_0; the union of the L_1(G'_{N_0}) is dense in L_1(G'), G' generated by the G'_N; and int h M'_N = int E(h|G') M'_N. T': L_1 -> X is a bounded operator. By the first part j M'_N converges everywhere to a bounded strongly measurable function psi, so jT'h = lim_N int h jM'_N = int h psi by dominated convergence. So jT' is representable, and by (R) T' is represented by a bounded strongly measurable phi: [0,1] -> X. For a set B in G'_N we have int_B phi = T'1_B = int_B M'_N. So M'_N = E(phi|G'_N), and this converges almost surely in norm to E(phi|G') by the martingale convergence theorem for Bochner integrable functions. This proves the claim.

So almost surely y_s = lim_N y_s^{(N)} exists in norm for all of the countably many s. Fix a realisation for which this holds. Then y_s in Y, ||y_s|| <= 2, and y_s^{(N)} = (y_{s+}^{(N)} + y_{s-}^{(N)})/2 for N > |s| gives

  y_s = (y_{s+} + y_{s-})/2.

By (T1) all nu(t), t extending s+, have x_{nu(t)} in C_S(A_{nu(s+)}), so y_{s+} is in the closure of C_S(A_{nu(s+)}), similarly for s-. By (T2) ||y_{s+} - y_{s-}|| >= delta_1. So y_{(theta_1,...,theta_N)}, N = 0,1,2,..., with theta_j independent uniformly distributed signs, is a bounded Y-valued martingale whose differences have norm ||y_{s+} - y_{s-}||/2 >= delta_1/2 everywhere. It does not converge, and Y fails the RNP. QED

## 7. Corollary D

X has local unconditional structure in the sense of Gordon and Lewis (GL-l.u.st.) if there is lambda such that for every finite-dimensional subspace E of X there are a finite-dimensional space U_E with a 1-unconditional basis and operators A_E: E -> U_E, B_E: U_E -> X with B_E A_E x = x for x in E and ||A_E|| ||B_E|| <= lambda. (Spaces with an unconditional basis, Banach lattices and spaces with l.u.st. in the sense of Dubinsky-Pelczynski-Rosenthal have this property.)

COROLLARY D. Let X have the CPCP, fail the RNP and have GL-l.u.st. Then X has a closed subspace Y with a Schauder basis that fails the RNP.

Proof. If X has no finite cotype, use Theorem B. Suppose that X has cotype q < infinity: (sum ||v_j||^q)^{1/q} <= C_q E||sum r_j v_j||. We show that X is isomorphic to a subspace of a Banach lattice L without subspaces isomorphic to c_0; this contradicts Theorem C, so the case does not occur. (The argument is that of Figiel, Johnson and Tzafriri.)

We may assume ||B_E|| <= 1, ||A_E|| <= lambda and B_E e_i different from 0 for all vectors e_i of the unconditional basis of U_E (otherwise omit these coordinates in U_E and in A_E). On U_E define |||u||| = max{ ||B_E(theta u)|| : theta a sequence of signs }, theta u the coordinatewise product. This is a lattice norm for the coordinatewise order (the maximum over signs is the supremum over all real theta with |theta_i| <= 1), |||u||| <= ||u||, and ||x|| = ||B_E A_E x|| <= |||A_E x||| <= lambda ||x|| for x in E. If u_1,...,u_k in U_E are disjoint, choose signs with ||B_E(theta^j u_j)|| = |||u_j|||. Then for all signs r_j the vector sum_j r_j theta^j u_j has the form theta(sum u_j), so 

  |||sum u_j||| >= E||sum_j r_j B_E(theta^j u_j)|| >= C_q^{-1} (sum |||u_j|||^q)^{1/q}.

Let L be the ultraproduct of the lattices (U_E, |||.|||) along an ultrafilter on the set of finite-dimensional subspaces E of X that contains all sets {E' : E' contains E}. Then x -> (A_E x)_E (put A_E x = 0 if x is not in E) is a linear isomorphic embedding of X into L. L satisfies the same lower q-estimate: if u_1,...,u_k in L are disjoint with representatives (u_{j,E})_E, replace u_{j,E} by sign(u_{j,E}) ( |u_{j,E}| - |u_{j,E}| ^ sum_{i different from j} |u_{i,E}| ); these are disjoint in U_E, and the class u_j is not changed because |u_j| ^ sum_{i different from j} |u_i| = 0. A Banach lattice with a lower q-estimate is r-concave for every r > q (Lindenstrauss-Tzafriri II, Theorem 1.f.7), so it has finite cotype (Proposition 1.f.3) and contains no subspace isomorphic to c_0. QED

## 8. What is missing after Theorem A, and Theorem E

*8.1. The gap.* In the proof of Theorem A the only place where more than the CPCP and the non-representability of T is used is the almost sure norm convergence of the bounded X-valued martingale (M_N) (N -> y_s^{(N)}) on the probability space of the choices (i_mu). If it converges almost surely for every s, then X has a subspace with a basis (FDD with blocks of dimension <= 2) that fails the RNP. If it does not converge, one only gets a new non-representable operator T' whose martingale has increments that are averages of 2^{N-|s|} conditionally independent vectors. The following example shows that the second case really occurs, even if X has much more than the CPCP.

PROPOSITION 9. There are a Banach space X with the point of continuity property (for every nonempty bounded C subset X and eps > 0 there is a weakly open U with U cap C nonempty and diam(U cap C) < eps; so X has the CPCP) that fails the RNP, and a contraction S: L_1 -> X and a tree 𝒯 with the properties (T0)-(T4) of Proposition 7 (with T = S, eta_N = 2^{-N}, delta_1 = 1, eps = 0), such that for EVERY choice of indices (i_mu) the space Y = closed span{ x_{nu(s)} : s } of Section 6 is isomorphic to l_1. So every Y obtained from this tree has the RNP.

(This X has a monotone Schauder basis, so it is not a counterexample to the statement. It shows only that the passage to a dyadic subtree of a tree with (T0)-(T4) does not prove the general statement.)

Proof. *Definition.* Let R_N = 2^{N+1}, N >= 0. Let T_0 = {o} and T_N = [K_0] x ... x [K_{N-1}], [K] = {1,...,K}, where the integers K_0, K_1,... are chosen successively with K_N >= 4^{N+2} R_N |T_N|. Let Gamma = prod_N [K_N], m the product of the uniform probability measures, [nu] the cylinder of nu in T_N (m[nu] = 1/|T_N|), Sigma_N the finite algebra generated by the [nu], nu in T_N, E_N the conditional expectation with respect to Sigma_N, and osc_nu(f) = ess sup_{[nu]} f - ess inf_{[nu]} f. Put

  U = { f in L_infty(Gamma) : |f| <= 1, sum_{nu in T_{N+1}} osc_nu(f)^2 <= R_N for all N >= 0 }.

Each osc_nu is a seminorm and a supremum of weak* continuous functions f -> int f(h - h') (h, h' densities on [nu]). So U is convex, symmetric and weak* compact. For nu in T_M the function 1_{[nu]} is in U, because at each level at most one cylinder has oscillation 1. Let X be the completion of L_1(Gamma) for the norm ||h|| = sup_{f in U} |int hf| (a norm, because the 1_{[nu]} are weak* total). By the bipolar theorem the closed unit ball of X^* is U. Let S: L_1(Gamma) -> X be the canonical contraction; (Gamma, m) is isomorphic to [0,1] with Lebesgue measure.

*(A) Basis.* Let Sigma_N subset P subset Sigma_{N+1} be algebras and f in U. Then E(f|P) in U: if nu in T_r, r <= N, then the values of E(f|P) on [nu] are averages of f over subsets of [nu], so osc_nu does not increase; if r >= N+1, then E(f|P) is constant on [nu]. By duality E(.|P) is a contraction on X. Going from Sigma_N to Sigma_{N+1} by splitting one atom into two at a time we get an increasing sequence of commuting norm one projections whose ranks increase by 1 and whose ranges have a dense union. So X has a monotone basis. Also E_N x -> x for all x in X.

*(B) X fails the RNP.* Let x_nu = S(1_{[nu]}/m[nu]). Then x_nu = K_N^{-1} sum_l x_{nu l} for nu in T_N, and f = 1_{[nu l]} gives ||x_{nu l} - x_nu|| >= 1 - 1/K_N >= 1/2. So N -> x_{b|N}, b in Gamma, is a bounded martingale which converges nowhere.

*(C) Lower estimate.* Let 0 <= p_1 < q_1 < p_2 < q_2 < ... < p_k < q_k and w_j in X with E_{q_j}w_j = w_j, E_{p_j}w_j = 0. Then ||sum_j w_j|| >= (1/12)(sum_j ||w_j||^2)^{1/2}.

Choose f_j in U with int w_j f_j = ||w_j|| and c_j >= 0 with sum c_j^2 = 1, sum c_j||w_j|| = (sum ||w_j||^2)^{1/2}. Put d_j = E_{q_j}f_j - E_{p_j}f_j. Since q_i < p_j for i < j, we have int w_i d_j = 0 for i different from j and int w_j d_j = ||w_j||. If g is Sigma_{q_j+1}-measurable and E_{q_j}g = 0, j < k, then int w_i g = 0 for all i (for i <= j because w_i is Sigma_{q_j}-measurable; for i > j because q_j + 1 <= p_i and E_{p_i}w_i = 0). So for every F of the form

(8)  F = sum_{j<=k} c_j d_j + sum_{j<k} g_j, g_j Sigma_{q_j+1}-measurable, E_{q_j}g_j = 0,

we have int (sum w_i)F = (sum ||w_j||^2)^{1/2}. It remains to choose the g_j such that F in 12U.

Let o_j(nu) = osc_nu(f_j) and beta_nu = (sum_j c_j^2 o_j(nu)^2)^{1/2}. Then beta_nu <= 2, beta_{nu'} <= beta_nu if [nu'] subset [nu], and sum_{nu in T_{N+1}} beta_nu^2 <= R_N. For nu in T_r we have

(9)  |c_j d_j| <= c_j o_j(nu) <= beta_nu on [nu] if r <= p_j;  osc_nu(c_j d_j) <= beta_nu if p_j <= r <= q_j.

We define Sigma_{q_j}-measurable functions F_j and for every nu in T_{q_j} a "reference" (V,B) = (V_j(nu), B_j(nu)) with

(10)  |F_j - V| <= B on [nu], and beta_nu <= B.

F_1 = c_1 d_1 and (V,B) = (0,2) for all nu in T_{q_1}; (10) holds by (9) with r = 0. Step j -> j+1, j < k: let nu in T_{q_j} have the reference (V,B), and let sigma be the value of F_j on [nu]. For a child nu l in T_{q_j+1} let (V',B') = (sigma, beta_{nu l}) if beta_{nu l} < B/2, and (V',B') = (V,B) otherwise. In both cases |sigma - V'| <= B' and beta_{nu l} <= B'. Let 

  t = c_{j+1}o_{j+1}(nu l) <= beta_{nu l} <= B', a_{nu l} = sign(sigma - V') min(|sigma - V'|, t), abar_nu = K_{q_j}^{-1} sum_l a_{nu l},

  F_{j+1} = F_j - a_{nu l} + c_{j+1}d_{j+1} and g_j = - a_{nu l} + abar_nu on [nu l].

All nodes of T_{q_{j+1}} in [nu l] get the reference (V',B'). By (9), |c_{j+1}d_{j+1}| <= t on [nu l], so |F_{j+1} - V'| <= max(|sigma - V'| - t, 0) + t = max(|sigma - V'|, t) <= B' there, and (10) holds for j+1. With this choice of the g_j, the function F in (8) is F = F_k + G, G = sum_{j<k} abar^{(j)}, where abar^{(j)} = abar_nu on [nu], nu in T_{q_j}. By the Cauchy-Schwarz inequality, for nu in T_{q_j},

(11)  |abar_nu| <= K_{q_j}^{-1} sum_l beta_{nu l} <= (K_{q_j}^{-1} sum_l beta_{nu l}^2)^{1/2} <= (R_{q_j}/K_{q_j})^{1/2} <= 2^{-q_j-2} |T_{q_j}|^{-1/2}.

If a reference (V,B) is replaced by (V',B') = (sigma, beta_{nu l}), then |V' - V| <= B and B' < B/2. So if (V,B) is the reference of nu in T_{q_j}, then all F_i, i >= j, have on [nu] a distance <= B + B/2 + B/4 + ... = 2B from V. In particular |F_k| <= 4 and |F| <= 4 + sum_j 2^{-q_j-2} <= 5.

Oscillation. Let nu in T_r, r >= 1. If r >= q_k, then F is constant on [nu]. Otherwise let q_{j-1} < r <= q_j (q_0 := 0). Then F_j - c_j d_j is constant on [nu], so osc_nu(F_j) <= 2 beta_nu by (9). All nodes of T_{q_j} in [nu] have the same reference (V,B), because it was determined at the level q_{j-1}+1 <= r (or j = 1). If beta_nu >= B/2, then all values of F_k on [nu] have distance <= 2B <= 4 beta_nu from V, so osc_nu(F_k) <= 8 beta_nu. If beta_nu < B/2 and j < k, then beta_{nu' l} <= beta_nu < B/2 for all nu' in T_{q_j}, [nu'] subset [nu], and all l, so nu' l gets the new reference (F_j(nu'), beta_{nu' l}), and F_k has on [nu' l] distance <= 2 beta_nu from F_j(nu'); hence osc_nu(F_k) <= 2 beta_nu + 4 beta_nu. If j = k, osc_nu(F_k) <= 2 beta_nu. So always osc_nu(F_k) <= 8 beta_nu. By (11), osc_nu(G) <= 2 sum_{N>r} 2^{-N-2}|T_r|^{-1/2} <= |T_r|^{-1/2}. Therefore, for N >= 0,

  sum_{nu in T_{N+1}} osc_nu(F)^2 <= 2.64 sum_{nu in T_{N+1}} beta_nu^2 + 2 <= 128 R_N + 2 <= 144 R_N,

and F in 12U. This proves (C).

*(D) X has the PCP.* Suppose that C is bounded and nonempty, eps > 0, and every nonempty relatively weakly open subset of C has diameter >= eps. Put eps_k = 2^{-k} eps/100. Choose x_0 in C and M_0 with ||x_0 - E_{M_0}x_0|| <= eps_0. If x_k and M_k are chosen, then {x in C : ||E_{M_k+1}(x - x_k)|| < eps_k} is relatively weakly open (E_{M_k+1} has finite rank) and contains x_k, so it contains a point x_{k+1} with ||x_{k+1} - x_k|| >= eps/3; choose M_{k+1} >= M_k + 2 with ||x_{k+1} - E_{M_{k+1}}x_{k+1}|| <= eps_{k+1}. Let w_{k+1} = (E_{M_{k+1}} - E_{M_k+1})(x_{k+1} - x_k). Since x_k - E_{M_{k+1}}x_k = (Id - E_{M_{k+1}})(x_k - E_{M_k}x_k), we have ||(x_{k+1} - x_k) - w_{k+1}|| <= eps_{k+1} + 2 eps_k + eps_k <= 4 eps_k. (C) with p_{k+1} = M_k + 1, q_{k+1} = M_{k+1} gives

  ||x_n - x_0|| >= (sqrt(n)/12)(eps/3 - eps/25) - 2 eps/25 -> infinity, 

a contradiction to the boundedness of C.

*(E) The tree.* Let the nodes mu in 𝒯 of level N correspond to certain nu = nu(mu) in T_{2N}: the root to o, n_mu = K_{2N}, and if mu corresponds to nu then (mu,i,+) corresponds to (nu,i,1) and (mu,i,-) to (nu,i,2). Put A_mu = [nu(mu)], h_mu = 1_{[nu]}/m[nu], x_mu = S h_mu = x_nu. (T0), (T1) are clear. (T2): f = 1_{[(nu,i,1)]} is 1 on C_S(A_{(mu,i,+)}) and 0 on C_S(A_{(mu,i,-)}), so delta_1 = 1. (T3): for f in U we have |f(x_{(nu,i,1)}) - f(x_{(nu,i)})| <= osc_{(nu,i)}(f), and x_nu is the average of the x_{(nu,i)}, so |f( (1/n)sum_i x_{(nu,i,1)} - x_nu )| <= (1/n) sum_i osc_{(nu,i)}(f) <= (R_{2N}/K_{2N})^{1/2} <= 2^{-N}; the same for 2.
(T4): let y be in the span of R x_o, B_{mu_1},...,B_{mu_k}, let v be in the span of finitely many of the later blocks, and N = |mu_k|. For f in U let f' = E_{2N+2}f on the cylinders [nu(mu_i)], i <= k, |mu_i| = N, and f' = E_{2N}f elsewhere. As in (A), f' in U. (For r = 2N+1 and nu in T_r, either f' = E_{2N+2}f on [nu] or f' is constant on [nu].) Moreover f'(y) = f(y), and f'(v) = 0 because f' is constant on [nu(mu_i)] for every i > k. So |f(y)| = |f'(y+v)| <= ||y+v|| and ||y|| <= ||y+v||. The vectors which span B_mu are linearly independent: a linear combination of the functions 1_{[(nu,i,1)]}/m[(nu,i,1)] - 1_{[nu]}/m[nu] and 1_{[(nu,i,2)]}/m[(nu,i,2)] - 1_{[nu]}/m[nu] with coefficients a_i, b_i is on [(nu,i,3)] equal to -(sum_i (a_i + b_i))/m[nu]; if it vanishes, this sum is 0, and then all a_i, b_i are 0.

*(F) Every dyadic subtree spans l_1.* Fix (i_mu). For a finite sequence s of signs let lambda_s = nu(nu(s)) in T_{2|s|} be the element corresponding to the node nu(s) and i_s = i_{nu(s)}. So lambda_{s+} = (lambda_s, i_s, 1), lambda_{s-} = (lambda_s, i_s, 2). Let theta_s in {-1,1} be arbitrary numbers, theta_s = 0 for all but finitely many s being allowed too. Let f = theta_s on [lambda_s] minus ( [lambda_{s+}] cup [lambda_{s-}] ) for all s (and f = 0 on the null set of the remaining points). Then |f| <= 1. If nu in T_{N+1} and osc_nu(f) is different from 0, then nu is the restriction of some lambda_s, |s| large, to its first N+1 coordinates; these are determined by the first (N+1)/2 (rounded down) signs of s. So there are at most 2^{(N+1)/2} such nu, and sum_{nu in T_{N+1}} osc_nu(f)^2 <= 4 . 2^{(N+1)/2} <= 4 R_N. Hence f in 2U. Further |f(x_{lambda_s}) - theta_s| <= 2 m([lambda_{s+}] cup [lambda_{s-}])/m[lambda_s] <= 2/K_{2|s|} <= 1/16. For real numbers a_s (finitely many different from 0) take theta_s = sign a_s and get

  (15/32) sum |a_s| <= (1/2) sum a_s f(x_{lambda_s}) <= || sum_s a_s x_{lambda_s} || <= sum |a_s|.

So Y is isomorphic to l_1, which has the RNP. QED

*8.2. Thick subtrees.* In the example of Proposition 9 a "thick" random subtree works: if one keeps J_N random successors of every node of level N, with J_N growing fast enough, then the averages converge. In general the blocks then have dimension J_N, and one needs bases of these blocks with uniformly bounded constants. The following lemma gives such bases, provided that the successors are replaced by averages of large groups of successors and these averages stay large.

LEMMA 10. Let z_1,...,z_n be vectors in a Banach space with ||z_i|| <= 2 and sum_i z_i = 0. Let J = 2^r, let i(j,k), j <= J, k <= g, be independent and uniformly distributed on {1,...,n}, w_j = (1/g) sum_{k<=g} z_{i(j,k)}, and rho = E||w_1||. If rho > 0 and g >= 500 J^2/rho^2, then with positive probability w_1,...,w_J are linearly independent and their span has a basis with constant <= 2.5.

Proof. |||a||| = E||sum_j a_j w_j|| is a norm on R^J that is invariant under permutations, and |||a||| >= rho |a_j| for every j (conditional expectation given w_j, E w_i = 0), so |||a||| >= rho |a|_2/sqrt(J). If one of the indices i(j,k) is changed, then ||sum_j a_j w_j|| changes by at most 4|a_j|/g. By McDiarmid's inequality P( | ||sum a_j w_j|| - |||a||| | >= t ) <= 2 exp( - t^2 g/(8 |a|_2^2) ). For |||a||| = 1 and t = 1/4 we have |a|_2^2 <= J/rho^2, so this is at most 2 exp(-500 J/128) <= 2 exp(-3.9 J). A 1/8-net of the unit sphere of |||.||| with at most 17^J points exists, and 2 . 17^J exp(-3.9 J) < 1. So with positive probability | ||sum a_j w_j|| - 1 | < 1/4 on the net. Then M = max{ ||sum a_j w_j|| : |||a||| = 1 } <= 5/4 + M/8, so M <= 10/7, and ||sum a_j w_j|| >= 3/4 - M/8 >= 4/7 for |||a||| = 1. So the two norms are equivalent with constant (10/7)(7/4) = 2.5. For the permutation invariant norm |||.||| the averaging operators over the dyadic blocks of {1,...,J}, and over partitions between two consecutive dyadic partitions, are averages of permutation operators, so they are contractions and the Haar system is a monotone basis of (R^J, |||.|||). QED

The next proposition gives a sufficient condition for thick subtrees.

PROPOSITION 11. Let X have the CPCP, let T: L_1 -> X be non-representable, ||T|| <= 1, and let S, 𝒯, A_mu, h_mu, x_mu be as in Proposition 7 (first part). Let I_mu subset {1,...,n_mu}, mu in 𝒯, be nonempty sets, let 𝒯' be the subtree of 𝒯 that contains the root and with every mu exactly the successors (mu,i,+), (mu,i,-), i in I_mu, and for nu in 𝒯' let P(nu) be the product of the numbers 1/(2|I_lambda|) over all lambda in 𝒯' with lambda < nu (P(o) = 1). Suppose that there is C < infinity such that

 (a) for every mu in 𝒯' the space B'_mu = span{ x_{(mu,i,+)} - x_mu, x_{(mu,i,-)} - x_mu : i in I_mu } has a basis with basis constant <= C;
 (b) phi_N = sup{ sum_{nu in 𝒯', |nu| = N} P(nu) osc_{A_nu}(S^*f) : f in X^*, ||f|| <= 1 } tends to 0 as N -> infinity.

Then X has a closed subspace with a Schauder basis that fails the RNP.

(By (F1), phi_{N+1} <= eta' if the sets (1/|I_mu|) sum_{i in I_mu} C_S(A_{(mu,i,+)}) and (1/|I_mu|) sum_{i in I_mu} C_S(A_{(mu,i,-)}) have a diameter <= eta' for all mu in 𝒯' with |mu| = N.)

Proof. Let Y be the closed linear span of the x_mu, mu in 𝒯'. It is the closed span of R x_o and the B'_mu subset B_mu, mu in 𝒯', so by (T4), (a) and Section 0 the space Y has a Schauder basis. For mu in 𝒯' and N >= |mu| let y_mu^{(N)} = sum P(nu)P(mu)^{-1} x_nu, the sum over the successors nu in 𝒯' of mu of level N (y_mu^{(N)} = x_mu if N = |mu|). By (T1) and convexity y_mu^{(N)} in C_S(A_mu). For N' > N we have y_mu^{(N)} - y_mu^{(N')} = sum_nu P(nu)P(mu)^{-1} (x_nu - y_nu^{(N')}), and x_nu, y_nu^{(N')} in C_S(A_nu), so ||y_mu^{(N)} - y_mu^{(N')}|| <= phi_N/P(mu). By (b) y_mu = lim_N y_mu^{(N)} exists in Y, ||y_mu|| <= 2, y_mu lies in the closure of C_S(A_mu), and y_mu = (1/(2|I_mu|)) sum_{i in I_mu, ±} y_{(mu,i,±)}. By (T2), ||y_{(mu,i,+)} - y_{(mu,i,-)}|| >= delta_1. The random branch of 𝒯' now gives, literally as at the end of the proof of Theorem B, a bounded Y-valued martingale that does not converge. QED

For I_mu = {1,...,n_mu} condition (b) always holds if eta_N -> 0 (step (i) and (3) in the proof of Proposition 7 give diam (1/n_mu) sum_i C_S(A_i) < eta_{|mu|}), and only (a) is the question. For small sets I_mu, for example |I_mu| = 1, condition (a) always holds and (b) is the question. In Proposition 9 the sets I_mu with |I_mu| >= 4^{|mu|} R_{2|mu|} satisfy (b), because the average of osc_{(nu,i)}(f) over i in I_mu is at most (R_{2|mu|}/|I_mu|)^{1/2} for f in U. So for the general statement it would be enough to find in every X (for one suitable non-representable T and one suitable tree) sets I_mu that are large enough for (b) and for which the B'_mu have uniformly good bases. I do not know how to do this in general, and I do not know whether it is always possible.

*8.3. A criterion in terms of oscillations.* The next proposition uses free families (Section 2) in the opposite way: here they give the bases.

PROPOSITION 12. Let T: L_1 -> X be non-representable, ||T|| <= 1, and let Omega_0, delta be as in Lemma 2 (ii). Suppose that there are c in (0,1] and theta < 1 such that for every set A subset Omega_0 and every eps > 0 there are pairwise disjoint sets A_1,...,A_n subset A and a probability vector p with

 (a) sum_i p_i osc_{A_i}(T^*f) <= theta osc_A(T^*f) + eps for all f in X^* with ||f|| <= 1;
 (b) (A_1,...,A_n) is c-free for T.

Then X has a closed subspace Y with a Schauder basis that fails the RNP.

Proof. We repeat the construction in the proof of Proposition 7 (first part, all Z_k = {0}, eps = 1/4) with another choice of the successors. A node mu of even level has two successors (mu,+), (mu,-). A node mu of odd level has successors (mu,i), i <= n_mu, with weights p_{mu,i} > 0, sum_i p_{mu,i} = 1. In (2) we put eta_N = 2^{-N} and require in addition zeta_k <= 2^{-k-5} c. So ||S - T_{k-1}|| <= 2^{-4} min(delta, c, 2^{-|mu_k|}) and ||T_{k-1} - T|| <= 2^{-4} c. The steps (i) and (ii) for the active node mu = mu_k, N = |mu|, are replaced as follows.

N even: Let A_mu = A^{k-1}_mu and h_mu in D(A_mu) arbitrary. As in (ii) there are disjoint sets A^+, A^- subset A_mu with ||T_{k-1}h - T_{k-1}h'|| >= 7delta/8 for h in D(A^+), h' in D(A^-). They are the sets of (mu,+), (mu,-).

N odd: By Lemma 6 the operator T_{k-1} - T has finite rank, so it is represented by a bounded measurable function rho with values in a finite-dimensional space. Choose A_mu subset A^{k-1}_mu such that diam rho(A_mu) <= 2^{-N-5}, and h_mu in D(A_mu) arbitrary. For all A' subset A_mu and ||f|| <= 1 the numbers osc_{A'}(T_{k-1}^*f) and osc_{A'}(T^*f) differ by at most 2^{-N-5}. Apply the hypothesis to A_mu and eps = 2^{-N-5}; omit the indices with p_i = 0 (this does not destroy (b)). Then

  sum_i p_i osc_{A_i}(T_{k-1}^*f) <= theta osc_{A_mu}(T_{k-1}^*f) + 3 . 2^{-N-5} for ||f|| <= 1,

and, since ||T_{k-1} - T|| <= c/16, the family (A_i) is (7c/8)-free for T_{k-1}. By Lemma 6a for V = T_{k-1} there are A*_i subset A_i with ||sum a_i T_{k-1}g_i|| >= (7c/24) sum |a_i| for all g_i in D(A*_i). The A*_i are the sets of (mu,i), and p_{mu,i} = p_i.

The rest of the step (one application of Lemma 5, which gives F_k and kappa_k, and then Lemma 6) and the proof of (T4) are unchanged: they use only that the new active sets are pairwise disjoint subsets of A^{k-1}_mu, that h_mu in D(A^{k-1}_mu), and (2), (3). So with x_nu = S h_nu and B_mu = span{ x_nu - x_mu : nu a successor of mu of level |mu|+1 }, the sequence (R x_o, B_{mu_1}, B_{mu_2},...) is an FDD of its closed linear span Y with constant 5/4.

*Bases of the B_mu.* If |mu| is even, dim B_mu <= 2 and B_mu has a basis with constant 1. Let |mu| be odd, n = n_mu, x_i = x_{(mu,i)}. As ||S - T_{k-1}|| <= c/16, we have ||sum a_i x_i|| >= (7c/24 - c/16) sum |a_i| >= (c/5) sum |a_i|. Let V = span{ x_i - x_1 : 2 <= i <= n } subset B_mu. Since (c/5) sum_{i>=2} |a_i| <= ||sum_{i>=2} a_i (x_i - x_1)|| <= 4 sum_{i>=2} |a_i|, the vectors x_i - x_1, i >= 2, are a basis of V with constant <= 20/c. V has codimension at most 1 in B_mu. If it is 1, let phi be a functional of norm one on B_mu with kernel V and w in B_mu with phi(w) = ||w|| = 1; the projection b -> b - phi(b)w onto V has norm <= 2, so w, x_2 - x_1,..., x_n - x_1 is a basis of B_mu with constant <= 1 + 40/c. By Section 0, Y has a Schauder basis.

*Y fails the RNP.* Let (nu_N) be the random branch of 𝒯 which goes from a node mu of even level to (mu,+), (mu,-) with probability 1/2 each and from a node mu of odd level to (mu,i) with probability p_{mu,i}. Let P(nu) > 0 be the probability that it passes through nu. For ||f|| <= 1 put Phi_N(f) = sum_{|nu|=N} P(nu) osc_{A_nu}(S^*f). Then Phi_0 <= 4 and Phi_{N+1} <= Phi_N, because A_{nu'} subset A_nu for every successor nu' of nu. If N is odd, then, since |osc_B(S^*f) - osc_B(T_{k-1}^*f)| <= 2 . 2^{-4-N} (k the number of the step in which the node of level N is processed),

  Phi_{N+1}(f) <= theta Phi_N(f) + 3 . 2^{-N-5} + 4 . 2^{-4-N} <= theta Phi_N(f) + 2^{-N}.

So sup_f Phi_N(f) -> 0 as N -> infinity. For a node mu and N >= |mu| let y_mu^{(N)} = sum P(nu)P(mu)^{-1} x_nu, the sum over the successors nu of mu of level N (y_mu^{(N)} = x_mu for N = |mu|). For N < N' we have y_mu^{(N)} - y_mu^{(N')} = sum_nu P(nu)P(mu)^{-1}(x_nu - y_nu^{(N')}), and x_nu, y_nu^{(N')} in C_S(A_nu). So f(y_mu^{(N)} - y_mu^{(N')}) <= Phi_N(f)/P(mu) for ||f|| <= 1. Hence y_mu = lim_N y_mu^{(N)} exists in Y, ||y_mu|| <= 2, y_mu lies in the closure of C_S(A_mu), and y_mu is the average of the y_nu over the immediate successors nu of mu with the weights P(nu)/P(mu). If |mu| is even, then ||y_{(mu,+)} - y_{(mu,-)}|| >= 7delta/8 - 2 . 2^{-4}delta = 3delta/4. So (y_{nu_N}) is a bounded Y-valued martingale with E||y_{nu_{N+1}} - y_{nu_N}|| >= 3delta/8 for all even N, and it does not converge almost surely. QED

Condition (b) can always be satisfied, together with a weaker form of (a):

LEMMA 13. Let X have the CPCP and let T, Omega_0, delta be as in Lemma 2 (ii). Then for every A subset Omega_0 and 0 < c <= delta/4 there are pairwise disjoint sets A_1,...,A_n subset A which form a c-free family for T, and a probability vector p with sum_i p_i osc_{A_i}(T^*f) <= 3c for all ||f|| <= 1.

Proof. For sets D_1,...,D_k let m(D_1,...,D_k) be the infimum of the numbers sup{ sum_i q_i osc_{D'_i}(T^*f) : ||f|| <= 1 } over all D'_i subset D_i and all probability vectors q. By Lemma 1 there are pairwise disjoint D_1,...,D_r subset A with diam (1/r) sum_i C_T(D_i) < c, so m(D_1,...,D_r) < c, while m(D_1) >= delta >= 4c. Let k be the smallest number with m(D_1,...,D_k) <= 2c. Then k >= 2 and m(D_1,...,D_{k-1}) > 2c. For D'_i subset D_i and a probability vector q the supremum above is at least max( (1-q_k) 2c, q_k 4c ) >= 4c/3. So m(D_1,...,D_k) lies in [4c/3, 2c]. Choose A_i subset D_i and p such that the supremum for (A_i), p is at most 3c. (A_i) is c-free because m(D_1,...,D_k) >= c. QED

So what is missing for a proof of the general statement along these lines is the reduction by a fixed factor theta of the functionals f for which T^*f has a small oscillation on A: Lemma 13 gives (a) only for those f with osc_A(T^*f) >= 6c (with theta = 1/2).

*8.4. Sets near a point of the bidual.* The next theorem improves the case X_1 = X, j = Id of Theorem A. Let us call a sequence of families (A_1^{(n)},...,A_n^{(n)}), n = 1,2,..., of subsets of A a c-free branch in A for T, if every family is c-free for T and A_i^{(n+1)} subset A_i^{(n)} for i <= n. For a bounded operator U: L_1 -> X and a set A let E_U(A) be the set of all y** in X** such that for every finite F subset X^* and every eps > 0 the set {t in A : |(U^*f)(t) - y**(f)| < eps for all f in F} has positive measure.

THEOREM E. Let X be a Banach space and T: L_1 -> X a non-representable bounded operator such that

(F*)  for every c > 0 every set A_0 contains a set A such that there is no c-free branch for T in A, or there is no sequence (y_i**) in E_T(A) with ||sum_i a_i y_i**|| >= c sum_i |a_i| for all finite real sequences (a_i).

Then X has a closed subspace Y with a Schauder basis that fails the RNP.

COROLLARY E1. If the statement fails for X, then for every non-representable T: L_1 -> X there are c > 0 and a set A_0 such that for every A subset A_0 there is a c-free branch for T in A, and E_T(A) (a subset of the weak* closure of T(D(A)) in X**) contains a sequence that is equivalent to the unit vector basis of l_1.

COROLLARY E2. Let X fail the RNP and suppose that X** has no subspace isomorphic to l_1. Then X has a closed subspace with a Schauder basis that fails the RNP.

(The CPCP is not needed. Both corollaries follow at once from Theorem E and Lemma 2 (i). If no family of d subsets of A is c-free, then there is no c-free branch in A; so (F) with j = Id implies (F*). But (F*) does not exclude arbitrarily long c-free families in A.) The idea: if the sets of the successors of a node are chosen near a point y** of X** which is not in X, then the block of this node automatically has a good basis.

We may assume that ||T|| <= 1 and that X is the closure of T(L_1), so X is separable. (If X_0 is the closure of T(L_1) in X, then X_0** is a subspace of X**, the functionals in X_0^* are the restrictions of those in X^*, and so E_T(A) and the property "c-free" are the same for X_0 and X.) B** denotes the unit ball of X**.

LEMMA 14. Let U: L_1 -> X be a bounded operator and A a set.
(i) E_U(A) is a nonempty weak* closed subset of ||U||B**, it is contained in the weak* closure of C_U(A), E_U(A') subset E_U(A) if A' subset A, and C_U(A) is contained in the weak* closed convex hull of E_U(A).
(ii) There are a set Omega_0 and r in (0,1] such that for every A subset Omega_0 there is y** in E_T(A) with dist(y**, X) > r.
(iii) For these Omega_0 and r we have diam C_T(A) > r for all A subset Omega_0.
(iv) If V: L_1 -> X has finite rank and U = T + V, then for every A subset Omega_0 there is y** in E_U(A) with dist(y**, X) > r.

Proof. (i) If F, eps show that y** is not in E_U(A), then F, eps/2 show the same for all points of a weak* neighbourhood of y**. So E_U(A) is weak* closed. If y**(f) > ||U|| ||f|| for some f, then y** is not in E_U(A), because |U^*f| <= ||U|| ||f|| a.e. If y** in E_U(A) and A' = {t in A : |U^*f(t) - y**(f)| < eps, f in F}, then |f(x) - y**(f)| <= eps for x in C_U(A'), f in F; so y** is in the weak* closure of C_U(A). Monotonicity is clear. Nonempty: for a finite set F' subset X^* and almost every t we have |sum_{f in F'} c_f U^*f(t)| <= ||U|| ||sum c_f f|| for all rational, hence for all real c_f, so by Hahn-Banach there is y** in ||U||B** with y**(f) = U^*f(t) for f in F'. If E_U(A) were empty, then the weak* compact set ||U||B** would be covered by finitely many sets V_l = {y** : |y**(f) - y_l**(f)| < eps_l for f in F_l} such that the sets N_l = {t in A : |U^*f(t) - y_l**(f)| < eps_l for f in F_l} are null sets. With F' = union of the F_l we see that almost every t in A lies in some N_l, a contradiction. Convex hull: let f in X^*, b = ess sup_A U^*f and eps > 0. Every point y** in the nonempty set E_U({t in A : U^*f(t) > b - eps}) subset E_U(A) satisfies y**(f) >= b - eps. So sup{ y**(f) : y** in E_U(A) } >= b = sup f(C_U(A)) for every f, and the claim follows from the Hahn-Banach theorem.

(ii) Suppose that this is false. Let A_0 be a set and k >= 1. Then there is A subset A_0 with dist(y**, X) <= 1/k for all y** in E_T(A). Let {x_1,x_2,...} be dense in X. The weak* compact set E_T(A) is the union of the weak* closed sets E_T(A) cap (x_n + (2/k)B**). By Baire's theorem there are n, y** in E_T(A), a finite F subset X^* and eps > 0 such that all u** in E_T(A) with |u**(f) - y**(f)| < 2 eps for f in F lie in x_n + (2/k)B**. Let A' = {t in A : |T^*f(t) - y**(f)| < eps for f in F}; |A'| > 0. Every u** in E_T(A') satisfies |u**(f) - y**(f)| <= eps for f in F, so E_T(A') subset x_n + (2/k)B**. By (i) C_T(A') subset x_n + (2/k)B**, and diam C_T(A') <= 4/k. So for every k every set contains a set A' with diam C_T(A') <= 4/k. As shown in the proof of Lemma 2 (ii), T is then representable, a contradiction.

(iii) Let y** be as in (ii) and x in C_T(A). By (i) y** is in the weak* closure of C_T(A), so r < ||y** - x|| <= diam C_T(A).

(iv) V is represented by a bounded measurable function rho with values in a compact subset M of a finite-dimensional subspace of X. Let y_0** in E_T(A), dist(y_0**, X) > r. There is v in M such that for all finite F and eps > 0 the set {t in A : |T^*f(t) - y_0**(f)| < eps for f in F, ||rho(t) - v|| < eps} has positive measure; otherwise every v in M has F_v, eps_v for which this set is a null set, finitely many of the balls with centres v and radii eps_v cover M, and with the union of the corresponding F_v and the minimum of the eps_v we get a contradiction to y_0** in E_T(A). As U^*f(t) = T^*f(t) + f(rho(t)), the point y** = y_0** + v is in E_U(A), and dist(y**, X) = dist(y_0**, X) > r. QED

LEMMA 15. Lemma 5 (a), (b) remain true if e_1,...,e_p are linearly independent vectors of X** with ||e_i|| <= 2 and F is a finite subset of the unit ball of X^* (norms in X**, f(w) = w(f) for w in X**).

Proof. Lemma 4 is true for finite-dimensional E subset X**, if in its proof E^o is replaced by E' = {g in X^* : e(g) = 0 for e in E}: if g -> S^*g|A_j has finite rank on E', then it has finite rank on X^*, because E' has finite codimension; so (S|L_1(A_j))^* and S|L_1(A_j) have finite rank, a contradiction to Remark 3. In the proof of Lemma 5 choose f_c in the unit ball of X^* with f_c(w(c,x^0)) > ||w(c,x^0)|| - tau. Then s(c) - 3 tau <= f_c(w(c,x)) for all later choices x, and f_{c'}(w(c,x)) >= ||w(c,x)|| - 7 tau >= (1 - 7eps/16)||w(c,x)|| >= (1+eps)^{-1}||w(c,x)||. QED

LEMMA 16. Let U: L_1 -> X, ||U|| <= 2, satisfy (1), let A subset Omega_0, y** in E_U(A), dist(y**, X) > r, 0 < r <= 1, and z in X, 0 < ||z|| <= 2. Then there are families (A_1^{(n)},...,A_n^{(n)}), n = 1,2,..., of pairwise disjoint subsets of A with A_i^{(n+1)} subset A_i^{(n)} for i <= n, such that for every n, for ALL x_i in C_U(A_i^{(n)}), i <= n, for all real a_i and all m <= n

  || sum_{i<=m} a_i(x_i - z) || <= (10/r) || sum_{i<=n} a_i(x_i - z) ||, and x_1 - z,...,x_n - z are linearly independent.

Proof. z and y** are linearly independent and ||y**|| <= 2. We construct in addition finite sets F_0 subset F_1 subset ... of the unit ball of X^* and numbers r/2 >= kappa_0 >= kappa_1 >= ... > 0 such that for all x_i in C_U(A_i^{(n)}), i <= n, and all w = c_0 z + c_1 y** + sum_{i<=n} b_i x_i

(P_n)  ||w|| >= kappa_n (|c_0| + |c_1| + sum |b_i|) and max_{f in F_n} f(w) >= (1 + 2^{-n-3})^{-1} ||w||.

n = 0: there are no sets, and F_0, kappa_0 exist because span{z,y**} is finite-dimensional. Step n -> n+1: the set D = {t in A : |U^*f(t) - y**(f)| < kappa_n 2^{-n-4} for f in F_n} has positive measure. Choose D' subset D with |D'| < min_{i<=n} |A_i^{(n)}| and apply Lemma 15 to the vectors z, y**, the sets A_i^{(n)} minus D' (i <= n) and D', and eps = 2^{-n-4}. We get the sets A_1^{(n+1)},...,A_{n+1}^{(n+1)}, the last one contained in D', and F_{n+1} (to which we add F_n) and kappa_{n+1}.

Now fix n, x_i in C_U(A_i^{(n)}) and a_1,...,a_n. For 0 <= m <= n let s_m = sum_{m<i<=n} a_i, w_m = sum_{i<=m} a_i(x_i - z) and w*_m = w_m + s_m(y** - z). Then w*_n = w_n and w*_{m+1} = w*_m + a_{m+1}(x_{m+1} - y**). Claim: ||w*_{m+1}|| >= (1 - 2^{-m-2})||w*_m|| for m < n. 
 If |a_{m+1}| kappa_m <= ||w*_m||, choose f in F_m with f(w*_m) >= (1 + 2^{-m-3})^{-1}||w*_m|| >= (1 - 2^{-m-3})||w*_m||. As x_{m+1} in C_U(A_{m+1}^{(m+1)}), we have |f(x_{m+1}) - y**(f)| <= kappa_m 2^{-m-4}, so f(w*_{m+1}) >= (1 - 2^{-m-3} - 2^{-m-4})||w*_m||. 
 If |a_{m+1}| kappa_m > ||w*_m||, then ||w*_{m+1}|| >= |a_{m+1}| ||x_{m+1} - y**|| - ||w*_m|| >= |a_{m+1}|(r - kappa_m) >= |a_{m+1}| kappa_m > ||w*_m||. 
This proves the claim. Since the product of the numbers 1 - 2^{-m-2}, m >= 0, is at least 1 - sum_{m>=0} 2^{-m-2} = 1/2, we get ||w_n|| >= (1/2)||w*_m|| for all m <= n. As w*_m - s_m y** in X, ||w*_m|| >= |s_m| r. So ||w_m|| <= ||w*_m|| + 4|s_m| <= (1 + 4/r)||w*_m|| <= (10/r)||w_n||. The linear independence follows from (P_n). QED

LEMMA 17. Let U, A, y**, z, r be as in Lemma 16, T: L_1 -> X an operator with ||T|| <= 1, and 0 < c <= 1. Then (a) or (b) holds.
(a) There are n >= 1, pairwise disjoint sets A_1,...,A_n subset A and a probability vector p with sum_i p_i osc_{A_i}(T^*f) <= c for all ||f|| <= 1, such that for ALL x_i in C_U(A_i) the vectors x_1 - z,...,x_n - z are a basis of their span with constant <= 10/r.
(b) There is a c-free branch for T in A, and there are y_1**, y_2**,... in E_T(A) with ||sum_i a_i y_i**|| >= (c/3) sum_i |a_i| for all finite real sequences (a_i).

Proof. We construct the families of Lemma 16 one after another and change the construction as follows. Suppose that the n-th family is constructed (n >= 1). If it is not c-free for T, we stop. Then there are A_i subset A_i^{(n)} and a probability vector p as in (a), and the statement on bases holds by Lemma 16 (its proof for the number n uses only the first n families, and it remains true for smaller sets). If the n-th family is c-free for T, we first replace the A_i^{(n)}, i <= n, by smaller sets such that, by Lemma 6a, 

(12)  ||sum_{i<=n} a_i x_i|| >= (c/3) sum_{i<=n} |a_i| for all x_i in C_T(A_i^{(n)}) and all real a_i;

(P_n) remains true, and then we make the step n -> n+1 as in Lemma 16. If we never stop, then we get a c-free branch for T in A. By Lemma 14 (i) the sets E_T(A_i^{(n)}), n >= i, are for every i nonempty, weak* compact and decreasing in n, so there is y_i** in E_T(A) which belongs to all of them. Let a_1,...,a_n be given and b = (c/3) sum |a_i| > 0. By (12) the convex set C = sum_{i<=n} a_i C_T(A_i^{(n)}) does not meet the open ball of X with radius b and centre 0, so there is g in X^*, ||g|| = 1, with g >= b on C. By Lemma 14 (i) y_i** is in the weak* closure of C_T(A_i^{(n)}), so sum_{i<=n} a_i y_i** is in the weak* closure of C, and ||sum a_i y_i**|| >= (sum a_i y_i**)(g) >= b. So (b) holds. QED

Proof of Theorem E. Let Omega_0 and r be as in Lemma 14 and put delta = r; by Lemma 14 (iii) the conclusion of Lemma 2 (ii) holds for these Omega_0, delta. We repeat the construction in the proof of Proposition 12 with eta_N = 2^{-N} (without the condition on zeta_k that contains c). Nodes of even level are treated as there. For a node mu = mu_k of odd level N the choice of the successors is replaced by the following one. Let U = T_{k-1}. U - T has finite rank and is represented by a bounded measurable function rho with values in a finite-dimensional space. Choose a set D_mu subset A^{k-1}_mu with diam rho(D_mu) <= 2^{-N}, then by (F*) (with c = 2^{-N}/3; a 2^{-N}-free branch is also (2^{-N}/3)-free) a set A_mu subset D_mu for which (b) of Lemma 17 with c = 2^{-N} does not hold, and h_mu in D(A_mu) arbitrary. Let z = T_{k-1}h_mu. By (I_{k-1}) and (3) z is different from 0. By Lemma 14 (iv) there is y** in E_U(A_mu) with dist(y**, X) > r. Apply Lemma 17 to U, A_mu, y**, z, T and c = 2^{-N} ((1) holds for U with 7delta/8). (b) does not hold, so (a) gives n, pairwise disjoint sets A'_1,...,A'_n subset A_mu and a probability vector p with

  sum_i p_i osc_{A'_i}(T^*f) <= 2^{-N} for all f in X^* with ||f|| <= 1.

Omit the indices with p_i = 0. The A'_i are the sets of the successors (mu,i) of mu, and p_{mu,i} = p_i. The rest of the step is unchanged. So with x_nu = S h_nu we get again (T4): (R x_o, B_{mu_1}, B_{mu_2},...) is an FDD of its closed linear span Y with constant 5/4.

*Bases.* For even |mu| B_mu has a basis with constant 1. Let |mu| = N be odd, mu = mu_k. For b = sum_i a_i (x_{(mu,i)} - x_mu) let b^0 = sum_i a_i (T_{k-1}h_{(mu,i)} - T_{k-1}h_mu). By (4) (15/16)||b^0|| <= ||b|| <= (17/16)||b^0||. T_{k-1}h_{(mu,i)} in C_U(A'_i) and T_{k-1}h_mu = z, so by Lemma 17 (a) (the omission of indices does no harm) the vectors x_{(mu,i)} - x_mu are a basis of B_mu with constant <= (17/15)(10/r) <= 12/r. By Section 0, Y has a Schauder basis.

*Y fails the RNP.* Define P(nu) and Phi_N(f) as in the proof of Proposition 12. For a node mu = mu_k of odd level N and ||f|| <= 1 we have

  sum_i p_{mu,i} osc_{A_{(mu,i)}}(S^*f) <= sum_i p_i osc_{A'_i}(T^*f) + diam rho(D_mu) + 2||S - T_{k-1}|| <= 2^{-N} + 2^{-N} + 2^{-N-3} <= 3 . 2^{-N}.

So Phi_{N+1}(f) <= 3 . 2^{-N} for odd N, and since Phi_{N+1} <= Phi_N for all N, sup_f Phi_N(f) -> 0 as N -> infinity. The rest is literally the same as in the proof of Proposition 12. QED

*8.5. Remarks which are NOT proved and not used anywhere.* I do not know whether the general statement is true. The following is only a description of where the methods of this text stop.

By Corollaries A2 and E1 one has to consider operators T for which every A subset A_0 contains arbitrarily long c-free families and even c-free branches. In spaces of the type of Proposition 9 one sees what this means: at a node nu of level l about R_0(l) successors are free, and more than R_0(l)/eps successors have averages of diameter < eps. If only one number R_0(l) (or boundedly many) is attached to every level, then all examples that I tried have a subspace as required: one uses either a thick subtree (Proposition 11), or averages over J disjoint groups of about R_0(l)/J' successors with J and J' bounded, whose span has a good basis by Lemma 10.

The most promising candidate for a counterexample that I found, for which all constructions of this text fail, has infinitely many scales. Its dual unit ball is the closed convex hull of the union of sets 2^{-s}U_s, s = 0,1,2,..., where a function f in U_s may oscillate on at most R_s(l) of the K_l successors of every node of level l, where R_0(l) tends to infinity with l and R_{s+1}(l) is much larger than every fixed power of R_s(l), as long as it is at most K_l/2, and where the values of f in U_s on the successors nu i of nu are restricted to the values <phi, z_i>, phi in R^n, of one random system of vectors z_i = z_i(nu,s) in R^n, n = n_s(l) about R_s(l) log K_l. In this space the diameter of an average of successors (or of small groups of successors) of nu can be less than 2^{-s-1} only if more than R_s(l) successors are used, and the span of so many successors (or groups) should have a basis constant that tends to infinity with s: the identity of a large part of the random space that belongs to U_0 would factor through a subspace of l_1, which is excluded by a volume argument of Gluskin type. The construction of Lemma 10 does not help, because it needs groups whose size is larger than the square of their number. A proof that this is a counterexample would need a description of all non-representable operators into this space, and I have not carried it out. I do NOT claim that the statement is true or that it is false in the general case.
