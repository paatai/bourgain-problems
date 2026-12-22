<!-- Blind reconstruction: P035 by-product: Dunford-Pettis property of l_inf-sums of scalar martingale spaces and of Lip_0 of recursive graphs (betting method).
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-ec1c17d9-4866-50b1-a66e-0d30fadbeca9) that saw only the statement and one line of hint, not our proof; last part sent 18:53 UTC, 22 December 2026;
3 part(s), joined here without changes by the coordinator. No human has checked this text. -->

BLIND-DPP, PART 1 of 3 (final report; parts 2 and 3 follow at once).
VERDICTS: (A) RECONSTRUCTED (true; complete proof; finite form of the DPP with constant 10 C_0, independent of depth, number of groups and eta). (B) RECONSTRUCTED (true; complete proof from (A)). I know of no open gap. Repository, web search, git and other agents were not used. The text below is /tmp/blind/BLIND-DPP.md word for word: part 1 = Sections 0-3.3, part 2 = Sections 3.4-4, part 3 = Sections 5-8.

==================== BEGIN PART 1 ====================
# BLIND-DPP.md — blind proof: Dunford-Pettis property of l_inf-sums of martingale spaces and of Lip_0 of recursive graphs

Statement saved word for word. Time of saving: see the line "SAVED AT" below.

## 0. The statement, word for word

DEFINITIONS. A Banach space E has the Dunford-Pettis property (DPP) if x_n -> 0 weakly in E and y_n -> 0 weakly in E^* imply <x_n,y_n> -> 0.
Trees. T is a finite rooted tree. Every node Q that is not a leaf has a finite set ch(Q) of children, a probability vector p_Q on ch(Q) and a linear subspace W_Q of {w : ch(Q) -> K, sum p_Q(Q')w(Q') = 0} (K = R or C). M(T,W) = the space of all functions x on the nodes with (x(Q')-x(Q))_{Q' in ch(Q)} in W_Q for every Q which is not a leaf, with the norm max |x| over the leaves. (So these are SCALAR martingales whose increments at Q lie in a prescribed space.) C_0 >= 1 is an overshoot constant for (T,W) if for all Q, all subsets A of ch(Q) and all w in W_Q there is w* in W_Q with w* = w on A and max|w*| <= C_0 max_A|w|.
Graphs. H is a finite graph with two different vertices s, t, all edges of length 1/L, dist(s,t) = 1, every edge lies on a path of length 1 from s to t. H_0 = one edge of length 1; H_{K+1} arises from H_K if each edge e is replaced by a copy of H scaled by |e| (s, t at the ends of e). V = the union of the vertex sets of all H_K with the path metric. Examples: diamond graphs (H = 4-cycle), Laakso graphs. Lip_0(V) = Lipschitz functions on V that vanish at s, norm = Lipschitz constant.

STATEMENT.
 (A) Let (M_a) be any family of spaces M(T_a,W_a) with a common overshoot constant. Then the l_inf-sum of the M_a has the DPP.
 (B) Lip_0(V) has the DPP for every such graph H.
Essential: no bound for the depth of the trees; the DPP of the whole l_inf-sum (a dual space), not only of the c_0-sum.

HINT (one line). Look for a finite form of the DPP; choose at random a finite set J of indices i, one from each of finitely many groups on which there are probability measures such that at every node only a small proportion of the labels is active (|x_i(Q)| not small); build one bounded function F in M(T,W) that follows the sum of the x_i, i in J, while it is small, and uses small stakes on active labels that are NOT in J (they become inactive later: a sure gain, as in Doob's upcrossing argument) to bring F back.

SAVED AT: Tue Dec 22 06:34:10 PM UTC 2026
FINISHED AT: Tue Dec 22 06:52:02 PM UTC 2026
Rules followed: repository not opened, no web search, no git, no other agents; only textbook facts.

RESULT. Both parts are true. The proof follows the hint; the "sure gain" is organised as a clock that does not depend on the random set J.

---

## 1. Could the statement be false?

(i) The overshoot condition cannot be dropped. Let T have depth 1, let {g_1,...,g_N} = -{g_1,...,g_N} be a 1/2-net of the unit sphere of l_2^n, p uniform on the N leaves, W = {(<h,g_j>)_{j<=N} : h in l_2^n}. Then M(T,W) is isomorphic to the l_inf-sum of K and l_2^n with a constant that does not depend on n, and the l_inf-sum over n of these spaces contains a complemented copy of l_2 (l_2 -> l_inf(l_2^n), h -> (h restricted to the first n coordinates)_n, with the left inverse (z_n) -> weak limit of z_n along an ultrafilter). So it fails the DPP. (Consequently the overshoot constants are unbounded here.) So there is something to prove already for depth 1, and a constant C_0 must enter.

(ii) Depth. Let x_i be labels as in the hint, S_J = sum_{i in J} x_i. If the depth is large, there can be branches along which S_J leaves the ball of radius 2 again and again, for most J. (Such branches have small probability in T, but the norm of M is the maximum over ALL leaves.) Stopping S_J at the first exit gives a bounded F, but at the ends of these branches F = S_J holds for a small proportion of the J only. A counterexample would have to use this. It does not work, for the following reason: every completed activity period of a label is a sure gain for a short position in this label, and this gain can be used by F_J for all J simultaneously. Measure the total gain by a clock. If much clock time is left before the leaf, then F_J can be repaired after an exit. If little clock time is left, then only few labels are active in the rest of the branch, and a random J does not meet them. No number of steps occurs in this alternative.

(iii) l_inf-sum. l_inf-sums of finite-dimensional spaces may fail the DPP (l_inf(l_2^n)); what is needed is a finite form of the DPP with uniform constants. The finite form below is a norm estimate for finitely many vectors; therefore functionals on the l_inf-sum which do not come from the l_1-sum of the duals make no trouble.

So I found no obstruction, and the statement is true.

---

## 2. A finite form of the DPP

Scalars: K = R or C. Prob, E[.] denote probability and expectation. All index sets G_l are finite, non-empty, pairwise disjoint; lam^(l) is a probability measure on G_l with lam_i := lam^(l)({i}) > 0 for i in G_l.
J = (i_1,...,i_m) denotes a random element of G_1 x ... x G_m with the law lam^(1) x ... x lam^(m) (independent coordinates). Given vectors x_i (i in G_1 u ... u G_m) put S_J = x_{i_1} + ... + x_{i_m}.

DEFINITION (FF). Let C >= 1 and let eps_l(eta) > 0 be given for l = 1,2,3,... and 0 < eta <= 1. A Banach space X has the property FF(C, eps) if for all eta in (0,1], all m, all G_l, lam^(l) (l <= m) and all x_i in X with ||x_i|| <= 1 and

 (2.1)  sum_{i in G_l} lam_i |phi(x_i)| <= eps_l(eta)   for all phi in X^*, ||phi|| <= 1, and l = 1,...,m,

there are vectors F_J in X, J in G_1 x ... x G_m, such that

 (2.2)  ||F_J|| <= C for all J,
 (2.3)  || E[ F_J - S_J | i_l = i ] || <= eta   for all l <= m and all i in G_l.

(E[ . | i_l = i] is a finite convex combination of vectors of X.) Note: C does not depend on eta; eps_l(eta) does not depend on m.

PROPOSITION 1. Every space M(T,W) with overshoot constant C_0 has the property FF(10 C_0, eps), where eps_l(eta) depends on l, eta and C_0 only.

PROPOSITION 2. If all X_a (a in an arbitrary index set) have FF(C, eps), then their l_inf-sum has FF(C, eps).

PROPOSITION 3. FF(C, eps) implies the DPP.

Propositions 1-3 prove part (A).

---

## 3. Proof of Proposition 1

### 3.1 Constants

Given C_0 >= 1 and 0 < eta <= 1 put

    C = 10 C_0,   B_0 = 9 C_0,   B = 12 C_0,   xi = eta/16,   theta = xi/(2B),   kap = eta/(4C+6),
    d_l = 2^{-l},   eps_l = eps_l(eta) = (4^{-l} kap theta)^2,   c_l = eps_l^{-1/2} = 4^l/(kap theta).

Then theta < 1/2, xi <= 1/16, kap <= 1/46, and

 (3.1)  sum_l 2 c_l eps_l/(theta d_l) = sum_l 2 kap 2^{-l} <= 2 kap <= xi;
 (3.2)  alpha_l := eps_l/(theta d_l) + 2B/(c_l d_l) = 8^{-l} kap^2 theta + 2^{-l} kap xi <= 2^{-l} kap,   so sum_l alpha_l <= kap; also sum_l eps_l <= kap.

Fix M = M(T,W) with overshoot constant C_0, and m, G_l, lam^(l), x_i with ||x_i|| <= 1 and (2.1). Let o be the root. For nodes write Q <= Q' if Q' = Q or Q' is a descendant of Q.
For x in M and a node Q which is not a leaf, x(Q) = sum_{Q' in ch(Q)} p_Q(Q') x(Q'). By induction from the leaves to the root |x(Q)| <= ||x||. So x -> x(Q) is a functional of norm <= 1, and

 (3.3)  |x_i(Q)| <= 1,   sum_{i in G_l} lam_i |x_i(Q)| <= eps_l   for ALL nodes Q and all l <= m.

(This is the only place where the p_Q are used.) The indices i are called labels.

### 3.2 Activity periods, sure gain, the clock (nothing in 3.2 depends on J)

Let i be in G_l. By recursion from the root we define for every node Q whether i is active or inactive at Q; if it is active, it carries numbers e_i(Q) in [d_l,1] and sg_i(Q) in K with |sg_i(Q)| = 1.

 - Start rule (Q = o, or i is inactive at the parent of Q): i is active at Q if and only if |x_i(Q)| >= d_l; in this case e_i(Q) = |x_i(Q)|, sg_i(Q) = x_i(Q)/|x_i(Q)|.
 - Stop rule (i is active at the parent P of Q): if |x_i(Q)| > theta d_l, then i is active at Q with e_i(Q) = e_i(P), sg_i(Q) = sg_i(P). If |x_i(Q)| <= theta d_l, then i is inactive at Q, and we say that i finishes a period at Q, with the gain  g = e_i(P) - conj(sg_i(P)) x_i(Q).

Consequences:

 (3.4)  If i in G_l is active at Q, then |x_i(Q)| > theta d_l. Hence by (3.3)  lam^(l){i in G_l : i active at Q} <= eps_l/(theta d_l).
 (3.5)  If i in G_l is inactive at Q, then |x_i(Q)| < d_l.
 (3.6)  Every gain satisfies  Re g >= (1-theta) d_l >= d_l/2,  |g| <= 2,  |Im g| <= theta d_l <= 2 theta Re g.

Let Y_i be the function on the nodes with Y_i(o) = 0 and

    Y_i(Q') - Y_i(Q) = - conj(sg_i(Q)) (x_i(Q') - x_i(Q))  if i is active at Q,    = 0  if i is inactive at Q     (Q' in ch(Q)).

The increments of Y_i at Q are a multiple of those of x_i, so Y_i is in M. Let g_i(Q) = sum of the gains of all periods which i has finished at nodes <= Q, and let u_i(Q) = e_i(Q) - conj(sg_i(Q)) x_i(Q) if i is active at Q, u_i(Q) = 0 otherwise. Then

 (3.7)  Y_i = g_i + u_i.

Proof by induction along the tree. At o both sides are 0 (if i is active at o, then u_i(o) = |x_i(o)| - |x_i(o)| = 0). Let (3.7) hold at Q and let Q' in ch(Q). If i is active at Q, then Y_i(Q') = g_i(Q) + e_i(Q) - conj(sg_i(Q)) x_i(Q'); this is g_i(Q) + u_i(Q') if i stays active at Q', and it is g_i(Q'), with u_i(Q') = 0, if i finishes a period at Q'. If i is inactive at Q, then Y_i(Q') = g_i(Q) = g_i(Q') and u_i(Q') = 0 (also if i becomes active at Q', because then e_i(Q') = |x_i(Q')| = conj(sg_i(Q')) x_i(Q')).

Now put

    Y = sum_{l<=m} c_l sum_{i in G_l} lam_i Y_i in M,    tau = sum_l c_l sum_{i in G_l} lam_i g_i,    u = sum_l c_l sum_{i in G_l} lam_i u_i,    t = Re tau.

LEMMA 1. (a) Y = tau + u, tau(o) = 0 and |u(Q)| <= xi for all Q.
 (b) If Q' in ch(Q), then |Y(Q') - Y(Q)| <= xi and |tau(Q') - tau(Q)| <= xi.
 (c) If Q <= Q', then t(Q) <= t(Q') and |Im(tau(Q') - tau(Q))| <= 2 theta (t(Q') - t(Q)).
 (d) If Q <= Q' and every label i in a set R in G_l finishes a period at some node Q'' with Q < Q'' <= Q', then t(Q') - t(Q) >= (1/2) c_l d_l lam^(l)(R).

Proof. (a) (3.7), and |u_i(Q)| <= 2, u_i(Q) = 0 unless i is active at Q; so |u(Q)| <= sum_l c_l 2 eps_l/(theta d_l) <= xi by (3.4), (3.1). (b) Only labels that are active at Q contribute to the two differences, each with a term of modulus <= 2 (|x_i(Q') - x_i(Q)| <= 2 and |g| <= 2). So the same estimate applies. (c) and (d) follow from (3.6). QED

So Y is an element of M which is, up to xi, equal to tau, and tau is (almost real and) increasing along every branch. The function t is called the clock.

### 3.3 Drift

Let P be a node and v in K with |v| <= B_0. Put om = v/|v| (om = 1 if v = 0). On the set of all nodes Q >= P define D = D_{P,v} by D(P) = v and, for Q >= P and Q' in ch(Q),

    D(Q') - D(Q) = - om (Y(Q') - Y(Q))   if t(Q) - t(P) < |v|     ("the drift is running at Q"),
    D(Q') - D(Q) = 0                      if t(Q) - t(P) >= |v|    ("the drift is finished at Q").

LEMMA 2. The increments of D_{P,v} at Q belong to W_Q and have modulus <= xi. For all Q >= P: |D_{P,v}(Q)| <= |v| + 4 xi. If the drift is finished at Q, then |D_{P,v}(Q)| <= 4 xi.

Proof. The first assertion is clear from Lemma 1(b). Since t is nondecreasing, a finished drift stays finished. Let Z be the first node on the way from P to Q at which the drift is finished, and Z = Q if there is no such node. Then D(Q) = D(Z) = v - om (Y(Z) - Y(P)), hence with r = t(Z) - t(P)

    conj(om) D(Q) = (|v| - r) - i Im(tau(Z) - tau(P)) - (u(Z) - u(P)).

If Z is not P, then the drift is running at the parent of Z; so by Lemma 1(b) 0 <= r <= |v| + xi <= B (this is trivial if Z = P). By Lemma 1(c) the imaginary part has modulus <= 2 theta B = xi, and |u(Z) - u(P)| <= 2 xi. So |D(Q)| <= | |v| - r | + 3 xi with -xi <= |v| - r <= |v|. This gives the second assertion. If the drift is finished at Q, then it is finished at Z, so r >= |v| and | |v| - r | <= xi. QED
==================== END PART 1 ====================

BLIND-DPP, PART 2 of 3 (Sections 3.4-4: construction of F_J, end of the proof of Proposition 1, Propositions 2 and 3, part (A)).

==================== BEGIN PART 2 ====================
### 3.4 Construction of F_J

Fix J and write S = S_J in M, F = F_J. Every node will be a FOLLOW-node or a RETURN-node, and it will have a "start" (P,v), where P <= Q is a node and v in K, |v| <= B_0. The rules:

 ROOT. If |S(o)| <= 2, then o is a follow-node with start (o,0) and F(o) = S(o). If |S(o)| > 2, then o is a return-node with start (o,0) and F(o) = 0.

 RETURN-NODES. At a return-node Q with start (P,v) we have F(Q) = D_{P,v}(Q). For all Q' in ch(Q) let F(Q') = D_{P,v}(Q').
   If the drift D_{P,v} is finished at Q' and |S(Q')| <= 2, then Q' is a follow-node with the new start (Q',v'), v' = F(Q') - S(Q'). Otherwise Q' is a return-node with the old start (P,v).

 FOLLOW-NODES. At a follow-node Q with start (P,v') we have |S(Q)| <= 2 and F(Q) = S(Q) + D_{P,v'}(Q). For Q' in ch(Q) let
       w(Q') = (S(Q') - S(Q)) + (D_{P,v'}(Q') - D_{P,v'}(Q)).
   w is in W_Q. Let A = {Q' in ch(Q) : |S(Q')| <= 2}. On A we have |w| <= 4 + xi. By the overshoot property there is w* in W_Q with w* = w on A and |w*| <= C_0(4+xi) on ch(Q). Let F(Q') = F(Q) + w*(Q') for all Q' in ch(Q).
   If Q' is in A, then F(Q') = S(Q') + D_{P,v'}(Q'), and Q' is a follow-node with the old start (P,v'). If Q' is not in A ("exit"), then Q' is a return-node with the new start (Q', F(Q')).

Bounds. A follow-node gets a new start (Q',v') only with |v'| <= |F(Q')| + |S(Q')| <= 4 xi + 2 (Lemma 2), or (o,0). So at every follow-node |D_{P,v'}(Q)| <= 2 + 8 xi and |F(Q)| <= 4 + 8 xi <= 4.5. At an exit |F(Q')| <= 4.5 + C_0(4+xi) <= 9 C_0 = B_0, so the new start is admissible. At a return-node |F(Q)| <= B_0 + 4 xi <= 10 C_0. Therefore |F| <= C = 10 C_0 at all nodes.
The increments of F at every node Q are given by ONE element of W_Q for all children together. So F_J is in M and ||F_J|| <= C: this is (2.2).

### 3.5 The value of F_J at a leaf

Let q be a leaf, o = Q_0, Q_1, ..., Q_N = q the branch from o to q. Put

 (3.8)  k_0 = min{ k : t(q) - t(Q_k) <= B }.

The nodes Q_k, k_0 <= k <= N, are called the last part of the branch. It depends on q, not on J.

LEMMA 3. If |S_J(Q_k)| <= 2 for all k with k_0 <= k <= N, then |F_J(q) - S_J(q)| <= 4 xi.

Proof. Case k_0 = 0. Then o is a follow-node with start (o,0), and by induction all Q_k are follow-nodes with this start. D_{o,0} = 0, so F_J(q) = S_J(q).
Case k_0 > 0. Then t(q) - t(Q_{k_0 - 1}) > B, so t(q) - t(Q_{k_0}) >= B - xi by Lemma 1(b). None of the nodes Q_k, k >= k_0, is an exit, because |S| > 2 at exits.
Step 1: there is k_1 >= k_0 such that Q_{k_1} is a follow-node and t(Q_{k_1}) - t(Q_{k_0}) <= B_0 + xi. Let k' be the smallest k >= k_0 with t(Q_k) - t(Q_{k_0}) >= B_0; it exists because B - xi >= B_0, and t(Q_{k'}) - t(Q_{k_0}) <= B_0 + xi by Lemma 1(b). Suppose that Q_k is a return-node for all k_0 <= k < k'. They all have the same start (P,v), with P <= Q_{k_0} and |v| <= B_0. The drift D_{P,v} is finished at Q_{k'}, because t(Q_{k'}) - t(P) >= B_0 >= |v|. Since |S(Q_{k'})| <= 2, Q_{k'} is a follow-node by the rule for return-nodes. So a k_1 exists with k_0 <= k_1 <= k'.
Step 2: since there are no exits after k_0, all Q_k with k >= k_1 are follow-nodes with one and the same start (P',v'), P' <= Q_{k_1}, |v'| <= 2 + 4 xi. Now
    t(q) - t(P') >= t(q) - t(Q_{k_1}) >= (B - xi) - (B_0 + xi) = 3 C_0 - 2 xi >= 2 + 4 xi >= |v'|,
so the drift D_{P',v'} is finished at q, and |F_J(q) - S_J(q)| = |D_{P',v'}(q)| <= 4 xi by Lemma 2. QED

### 3.6 Most J are good for a given leaf

LEMMA 4. Let q be a leaf and let R_l be the set of all i in G_l that are active at Q_k for at least one k with k_0 <= k <= N. Then lam^(l)(R_l) <= alpha_l.

Proof. Let i be in R_l. Either i is active at q; the set of these i has measure <= eps_l/(theta d_l) by (3.4). Or i is active at some Q_k, k_0 <= k < N, but not at q; then i finishes a period at some Q_{k''} with k < k'' <= N, so Q_{k_0} < Q_{k''} <= q. By Lemma 1(d) the measure of the set of these i is at most 2 (t(q) - t(Q_{k_0}))/(c_l d_l) <= 2B/(c_l d_l). QED

Now fix l <= m, i in G_l and a leaf q. Condition on i_l = i; the other coordinates i_{l'} of J are still independent with the laws lam^(l'). The sets R_{l'} do not depend on J. So the event

    bad = { i_{l'} in R_{l'} for some l' != l }     satisfies   Prob(bad | i_l = i) <= sum_{l'} alpha_{l'} <= kap.

If bad does not happen, then all i_{l'}, l' != l, are inactive at Q_k for k_0 <= k <= N, so by (3.5) and (3.3)

    |S_J(Q_k)| <= |x_i(Q_k)| + sum_{l' != l} d_{l'} <= 1 + 1 = 2     (k_0 <= k <= N),

and |F_J(q) - S_J(q)| <= 4 xi by Lemma 3. In all cases |F_J(q) - S_J(q)| <= C + 1 + sum_{l' != l} |x_{i_{l'}}(q)|, and E[ |x_{i_{l'}}(q)| | i_l = i ] <= eps_{l'} by (3.3). Hence

    E[ |F_J(q) - S_J(q)| | i_l = i ] <= 4 xi + (C+1) kap + sum_{l'} eps_{l'} <= 4 xi + (C+2) kap <= eta/4 + eta/2 < eta.

The leaf q was arbitrary, and the norm of M is the maximum over the leaves. So || E[F_J - S_J | i_l = i] || <= eta, which is (2.3). Proposition 1 is proved. QED

---

## 4. Proof of Propositions 2 and 3; part (A)

PROOF OF PROPOSITION 2. Let Z be the l_inf-sum of the X_a, and let x_i = (x_i^a)_a in Z, ||x_i|| <= 1, satisfy (2.1) in Z. If phi in X_a^*, ||phi|| <= 1, then x -> phi(x^a) is a functional of norm <= 1 on Z. So the x_i^a satisfy (2.1) in X_a, for every a, with the same eps_l(eta). Take F_J^a in X_a from FF(C,eps) for X_a and put F_J = (F_J^a)_a. Then F_J is in Z, ||F_J|| <= C, and || E[F_J - S_J | i_l = i] || = sup_a || E[F_J^a - S_J^a | i_l = i] || <= eta. QED

PROOF OF PROPOSITION 3. Let X have FF(C,eps) and suppose that x_n -> 0 weakly in X, y_n -> 0 weakly in X^*, but <x_n,y_n> does not tend to 0. Weakly convergent sequences are bounded. After passing to a subsequence and multiplying by scalars we have ||x_n|| <= 1, ||y_n|| <= 1 and <x_n,y_n> real, >= b for all n, with some b in (0,1]. For fixed j, <x_n,y_j> -> 0 and <x_j,y_n> -> 0 (n -> inf); so after passing to a further subsequence

 (4.1)  |<x_i,y_j>| <= b 4^{-max(i,j)}   for i != j.

Put eta = b/4 and eps_l = eps_l(eta), l = 1,2,3,...

Step 1 (the groups). There are finite sets G_1, G_2, ... of positive integers with max G_l < min G_{l+1}, and probability measures lam^(l) on G_l (all weights > 0), such that sum_{i in G_l} lam_i |phi(x_i)| <= eps_l for all phi in X^*, ||phi|| <= 1, and ALL l = 1,2,3,...
Proof. Let U_1 be the unit ball of X^* with the weak* topology (compact) and f_n(phi) = |phi(x_n)|. The f_n are continuous on U_1, 0 <= f_n <= 1, and f_n -> 0 pointwise. By Riesz and Lebesgue f_n -> 0 weakly in C(U_1). By Mazur's theorem 0 is in the norm closure of the convex hull of {f_n : n > n_0} for every n_0. This gives G_l, lam^(l) inductively.

Step 2 (the number m). There are m and mu_1,...,mu_m >= 0, sum mu_l = 1, such that

 (4.2)  || sum_{l<=m} mu_l y_{i_l} || <= b/(4C)   for ALL (i_1,...,i_m) in G_1 x ... x G_m.

Proof. Let Om = prod_{l>=1} G_l with the product topology (compact, since the G_l are finite) and U_2 = the unit ball of X^** with the weak* topology. The functions h_l(J,Psi) = Psi(y_{i_l}) on Om x U_2 (J = (i_1,i_2,...)) are continuous (i_l takes finitely many values, each on an open and closed subset of Om), |h_l| <= 1. They tend to 0 pointwise as l -> inf: for fixed J the sequence (y_{i_l})_l is a subsequence of (y_n), hence weakly null. As in Step 1, h_l -> 0 weakly in C(Om x U_2), and by Mazur some convex combination sum_{l<=m} mu_l h_l has sup-norm <= b/(4C). Take the supremum over Psi.

Step 3 (contradiction). Apply FF(C,eps) with this eta, this m and the groups G_1,...,G_m from Step 1: (2.1) holds, and we obtain F_J, J in G_1 x ... x G_m, with (2.2), (2.3). Let l <= m. For every J we have i_1 < i_2 < ... < i_m and i_l >= l. By (4.1)

    sum_{l' != l} |<x_{i_{l'}}, y_{i_l}>| <= b ( (l-1) 4^{-l} + sum_{j>=2} 4^{-j} ) <= b (1/16 + 1/12) < b/4,     so   Re <S_J, y_{i_l}> >= 3b/4.

Further, y_{i_l} depends on J only through i_l; so by (2.3)

    | E <F_J - S_J, y_{i_l}> | = | sum_{i in G_l} lam_i < E[F_J - S_J | i_l = i], y_i > | <= eta = b/4.

Hence Re E <F_J, y_{i_l}> >= b/2 for l = 1,...,m. Multiply by mu_l, add, and use (2.2) and (4.2):

    b/2 <= Re E < F_J, sum_{l<=m} mu_l y_{i_l} > <= C b/(4C) = b/4.

This is a contradiction. QED

PROOF OF (A). Let C_0 be a common overshoot constant of the (T_a,W_a). By Proposition 1 all M_a have FF(10 C_0, eps) with the same eps_l(eta). By Proposition 2 their l_inf-sum has it, and by Proposition 3 the l_inf-sum has the DPP. QED

---
==================== END PART 2 ====================

BLIND-DPP, PART 3 of 3 (Sections 5-8: part (B), referee questions, by-products and checks, verdicts). This is the last part; the report is complete.
VERDICTS: (A) RECONSTRUCTED. (B) RECONSTRUCTED.

==================== BEGIN PART 3 ====================
## 5. Proof of (B)

### 5.1 The graph H

Every edge of H lies on a path of length 1 from s to t, i.e. on a path with L edges (L is a positive integer). Since dist(s,t) = 1, such a path s = v_0, v_1, ..., v_L = t is a geodesic: h(v_j) = j/L, where h(v) := dist(s,v) (indeed h(v_j) <= j/L and 1 <= h(v_j) + (L-j)/L). (H is connected, since distances are finite; so every vertex lies on an edge.) So every edge e of H joins two vertices with h-values j/L and (j+1)/L; we write e^- for the lower and e^+ for the upper one. A path of length 1 from s to t runs through all its edges from e^- to e^+.
For f : V(H) -> K let (Sf)(e) = L (f(e^+) - f(e^-)) be the slope of f at the edge e. In particular (Sh)(e) = 1 for all e. Let Ed(H) be the set of edges.
Choose for every edge e a path pi_e of length 1 from s to t through e, and let p(e') = #{e : e' in pi_e}/(L #Ed(H)). This is a probability vector on Ed(H), and for all f

 (5.1)  sum_{e'} p(e') (Sf)(e') = (1/#Ed(H)) sum_e sum_{e' in pi_e} (f(e'^+) - f(e'^-)) = f(t) - f(s).

Let W = { Sg : g : V(H) -> K, g(s) = g(t) = 0 }, a linear subspace of K^{Ed(H)}. By (5.1), sum p(e')w(e') = 0 for w in W.

Overshoot constant of W: for A in Ed(H) the restriction map W -> W|_A = {w|_A : w in W} is linear and onto; let j_A be a linear right inverse. Let C_0 = max(1, max_A ||j_A||) with respect to the sup-norms; it is finite, because there are finitely many A and all spaces are finite-dimensional. Then w* = j_A(w|_A) is in W, w* = w on A and max|w*| <= C_0 max_A |w|. So C_0 depends on H only.

### 5.2 The graphs H_k

Let V_k be the vertex set of H_k, d_k its path metric; the edges of H_k have length L^{-k}. In the step from H_k to H_{k+1} the edge e of H_k is replaced by a copy of H; let e^- be the end where s is put and e^+ the end where t is put, and let z_e : V(H) -> V_{k+1} be the embedding, z_e(s) = e^-, z_e(t) = e^+. The edges of this copy are the "children" of e.
(Orientation. The edges of the copy are oriented from z_e(e'^-) to z_e(e'^+). We write the proof for the case that in the next step s is put at the lower end of every edge. If at some edges s is put at the upper end, then there one inserts H* = H with s and t exchanged, with its first vertex s* = t at the lower end. H* satisfies the same assumptions, has the same edges, h* = 1 - h, S* = -S, hence W* = -W = W, and p* = p is admissible. So nothing changes in the tree, in W, p and C_0, and in 5.3 one only has to read h*, S* for h, S at these edges.)

d_{k+1} = d_k on V_k: a path of H_{k+1} between two points of V_k is cut by its visits to V_k into pieces, each of which stays in one copy of H; a piece which joins e^- and e^+ has length >= L^{-k} dist_H(s,t) = |e| and can be replaced by e; pieces from a point to itself can be omitted. So d_k <= d_{k+1} on V_k. Conversely every e can be replaced by a path of the same length in the copy. So V = union of the V_k carries a metric d with d = d_k on V_k.

### 5.3 Lip_0(V_k) = M(T_k,W) isometrically

Let T_k be the tree whose nodes are the edges of H_0, H_1, ..., H_k; root = the edge of H_0, children as in 5.2, leaves = the edges of H_k. Every node e which is not a leaf has ch(e) = Ed(H) (via z_e), p_e = p and W_e = W. So C_0 is an overshoot constant for T_k, for all k.

For f in Lip_0(V_k) let x_f(e) = (f(e^+) - f(e^-))/|e| for the nodes e of T_k.
 - x_f is in M(T_k,W): let e be a node which is not a leaf, and let f_e(v) = (f(z_e(v)) - f(e^-))/|e|, v in V(H). Then f_e(s) = 0, f_e(t) = x_f(e), and for e' in Ed(H) the value of x_f at the child e' of e is (S f_e)(e'). So (x_f(e') - x_f(e))_{e'} = Sg with g = f_e - x_f(e) h, and g(s) = 0, g(t) = f_e(t) - x_f(e) = 0. So it is in W.
 - Norm: Lip(f) = max |x_f(e)| over the edges e of H_k, because d_k is the path metric of H_k (>= is clear; <= by adding along a geodesic). So ||x_f|| = Lip(f).
 - Onto: let x be in M(T_k,W). Define f on V_0 = {s,t} by f(s) = 0, f(t) = x(root), and extend f from V_j to V_{j+1}, j < k: for an edge e of H_j the vector (x(e') - x(e))_{e'} is S g_e for some g_e with g_e(s) = g_e(t) = 0; put f(z_e(v)) = f(e^-) + |e| ( x(e) h(v) + g_e(v) ). For v = s, t this agrees with the old values f(e^-), f(e^+) = f(e^-) + |e| x(e), and different copies have only old vertices in common; so f is well defined. The slope of f at the child e' of e is x(e) + (x(e') - x(e)) = x(e'). So x_f = x.
Hence f -> x_f is an isometric isomorphism of Lip_0(V_k) onto M(T_k,W).

### 5.4 Conclusion

By (A) and 5.3 the l_inf-sum Z of the spaces Lip_0(V_k), k = 0,1,2,..., has the DPP. Define

    I : Lip_0(V) -> Z,  I f = (f|V_k)_k ;      Pi : Z -> Lip_0(V),  (Pi (f_k)_k)(v) = lim_{k -> U} f_k(v)   (v in V),

where U is a free ultrafilter on the integers (for every v, f_k(v) is defined for all large k and bounded by ||(f_k)|| d(s,v)). I and Pi are linear, ||I|| <= 1, ||Pi|| <= 1 (Lipschitz estimates pass to pointwise limits), and Pi I = identity. If x_n -> 0 weakly in Lip_0(V) and y_n -> 0 weakly in Lip_0(V)^*, then I x_n -> 0 weakly in Z, Pi^* y_n -> 0 weakly in Z^*, and <x_n,y_n> = <Pi I x_n, y_n> = <I x_n, Pi^* y_n> -> 0. So Lip_0(V) has the DPP. QED

---

## 6. Hostile referee: questions and answers

 1. "Order of the constants?" (A): C_0 -> C, B_0, B. A supposed counterexample gives b; then eta = b/4 -> xi, theta, kap -> d_l, eps_l, c_l for all l = 1,2,3,... at once -> the groups G_l, lam^(l) for ALL l (Step 1) -> m and mu (Step 2, uses all groups) -> F_J for J in G_1 x ... x G_m. m is chosen last, therefore it is essential that eps_l(eta), c_l, d_l and C do not depend on m. All sums over l <= m are estimated by the infinite sums.
 2. "What is random?" Only J. Activity, the function Y, the clock t, the last part of a branch and the sets R_l are defined before J is drawn. For a fixed leaf the event "bad" is {i_{l'} in R_{l'} for some l' != l} with fixed sets R_{l'}, so its probability is computed by independence. F_J is a deterministic function of J.
 3. "Uniformity in the depth?" The number of nodes of a branch does not occur in any estimate. S_J may exit from the ball of radius 2 any number of times along a branch. The errors do not add up: at a follow-node F_J - S_J = D_{P,v'}, where (P,v') is the LAST start; and ||F_J|| <= C because every exit starts from a follow-node, where |F_J| <= 4.5.
 4. "Is F_J in M(T,W)? Does it look into the future?" At each node one element of W_Q is chosen for all children. The rules use only t, Y, S_J at nodes on the way from the root to Q. Whether a drift stops at Q' is decided at Q'.
 5. "Unrealised losses of the short positions?" They are contained in u. |u| <= xi because at each node only a set of labels of measure <= eps_l/(theta d_l) is active, and c_l eps_l/(theta d_l) is still small although c_l = eps_l^{-1/2} is large. For the same reason one step of the clock is <= xi.
 6. "The conditioned label i_l = i may be active in the last part, even at the leaf." Yes; this is why the radius is 2: |x_i| <= 1 and the inactive labels contribute at most sum 2^{-l} <= 1.
 7. "Why conditional expectations?" y_{i_l} depends on J. The pairing E<F_J - S_J, y_{i_l}> is a sum over i in G_l of pairings of y_i with conditional expectations, and only their norm in the l_inf-sum is used. So y_i may be an arbitrary functional on the l_inf-sum.
 8. "Small steps?" A label can move from 1 to 0 in many small steps; a square function would not see this along an exceptional branch. The hysteresis (start at d_l, stop at theta d_l) takes care of it: the gain of a finished period is >= d_l/2 for any number of steps.
 9. "Complex scalars?" The gains are complex, but |Im g| <= 2 theta Re g because the stop level is theta d_l with small theta. The direction om is fixed during one drift, so the imaginary parts give at most 2 theta B = xi. W_Q is a complex subspace, and complex stakes are allowed.
10. "Large jumps of S_J?" Only at exits; there the overshoot property is used, once per node, with the bound C_0(4+xi) independent of the size of the jump and of m. (If A is empty, w* = 0.)
11. "Hint: stakes only on labels not in J." Here the stakes are on all active labels with the weights c_l lam_i, also on those in J. This makes Y independent of J and does no harm.
12. "Trees with one node?" M = K, F_J(o) = S_J(o) or 0; Lemma 3 with k_0 = 0. Fine.
13. "Mazur in C(U_1) for a non-metrizable compact space U_1?" Only sequences are used: bounded pointwise convergence of a sequence of continuous functions implies weak convergence in C(U_1) by dominated convergence for each regular Borel measure.
14. (B): "Is the metric of V the right one?" 5.2. "Is C_0 uniform in k?" Yes, there is only one W. "Why is Lip_0(V) not just the l_inf-sum?" It is only norm-one complemented in it; this suffices. L = 1 is allowed (then W = {0} for a simple graph and Lip_0(V) is one-dimensional).

Facts quoted: Mazur's theorem, Riesz representation, dominated convergence, Banach-Alaoglu, Tychonoff (countable product of finite sets), ultrafilter limits. No theorem about the DPP is quoted.

---

## 7. By-products and checks (not needed for the proof)

(a) FF passes to ultraproducts (with eps_l/2 in place of eps_l: write (2.1) as || sum_i lam_i s_i x_i || <= eps_l for all scalars |s_i| <= 1 and use compactness of the set of these (s_i)) and to norm-one complemented subspaces. By local reflexivity X^** is norm-one complemented in an ultrapower of X. So under the assumptions of (A) all even duals of the l_inf-sum have FF, and hence ALL duals of the l_inf-sum have the DPP (if X^* has the DPP, then X has it). In the same way all duals of Lip_0(V) have the DPP, and so has the predual of Lip_0(V), the Lipschitz-free space over V.
(b) Quantitatively eps_l(eta) = 16^{-l} (kap theta)^2 with kap = eta/(40 C_0+6), theta = eta/(384 C_0), i.e. of the order 16^{-l} eta^4 C_0^{-4}.
(c) Numerical checks (python, with coarser constants than in 3.1): the construction of 3.2-3.4 was simulated along branches of length 30000 of the tree with increments (a,-a,b,-b) (diamond graphs), 24000 labels, real and complex, with planted sets J whose labels are active simultaneously again and again: Y = tau + u up to rounding, max|F_J| at all visited nodes and their siblings about 5, and |F_J - S_J| <= 0.05 whenever the clock had advanced by B since the last time with |S_J| > 2 (after 67-81 exits). The same for the Laakso graph (dim W = 4, linear liftings j_A as in 5.1 with C_0 <= 3, 120000 labels, branches of length 22000 with random turns, all children of all visited nodes): increments of F_J in W, max|F_J| <= 5 (allowed: 30), 60-73 nontrivial uses of the overshoot property, |F_J - S_J| <= 0.042 after recovery. For the diamond graph, the Laakso graph and two other graphs H the statements of 5.1-5.3 were checked (d_{k+1} = d_k on V_k, Lipschitz constant = maximal slope, increments in W, (5.1)).

---

## 8. Verdicts

(A): RECONSTRUCTED (true; complete proof, constant 10 C_0 in the finite form).
(B): RECONSTRUCTED (true; complete proof from (A)).
==================== END PART 3 ====================
