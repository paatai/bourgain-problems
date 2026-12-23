# CONSTRUCTOR-2 — P003, the case "X has the CPCP and fails the RNP" (working file, 22 December 2026)

STATUS (12:14 UTC): SUPERSEDED by CONSTRUCTOR-C.md (complete proof, frozen). This file is only the history of the idea.

OLD STATUS: idea of a POSITIVE solution (not a counterexample). Not yet a proof. To be checked: (S), (L) below; the case of B-convex X (no l_1^n in X).

## Idea (11:35-12:00 UTC)

Framework of the blind text: T: L_1(P) -> X, C(A) = {Tf : f density supported in A}, diam C(A) > delta for all A of positive measure; CPCP gives:
 SCS_e(A) = {x in C(A) : x in sum mu_i C(B_i), B_i in A finite, diam sum mu_i C(B_i) < e} is convex and norm dense in C(A).

0. FLAT TELESCOPING LEMMA (generalizes Lemma 5). Let (D_v) be an FDD (const 2), h_j = sum_v h_j(v), j in J finite, h_j(v) in D_v, ||h_j(v)|| <= eta for all j,v. If X contains l_1^n's
   far out, then there are h~_j with ||h~_j - h_j|| <= eta in a space with basis constant <= 22, whatever |J| and the number of blocks are. [Same proof: g_j^t = h_j(v_t) + eta(z_j^t - z_j^{t-1}).]
1. NODE-WISE FDD (Bourgain's order of choices): creation event v = (pending cell B shrunk to B' [small oscillation of the norming functionals G], point x_v in C(B'), finite list of declared
   cells B_{v,1..m} in B'); D_v = span{later points in the declared cells - x_v}; G' (Lemma 10) norms everything for ALL later choices of the points. So (D_v) is an FDD in the order of creation.
2. GAME G^d(theta) on positions (coordinates s with weight a_s, last point x_s, declared cells): R picks a coordinate (may split it) and one of its declared cells, O shrinks the cell, R picks a smaller
   set, a point in it and a finite list of declared cells. R wins if the value y = sum a_s x_s has moved by >= theta. Open game, so determined.
   A family F = (A_s,a_s) of pending cells is theta-SOFT if for some q O wins from every position which refines F with relative weights <= 1/q.
3. REACH GAME: B refines families (splits, picks regions), N shrinks; B wants a theta-soft family.
 (S) B can reach theta-soft families for every theta from every family ==> dyadic tree of points x_v with 2 declared cells, far apart, levels Cauchy: x'_v = lim 2^{-n} sum_{|u|=n} x_{vu}
     exists in norm, x'_v = (x'_{v0}+x'_{v1})/2, and all x'_v lie in [D_v], dim D_v <= 2: a subspace with a basis which fails the RNP.
 (L) otherwise there are theta > 0 and a set W of families, closed under arbitrary choice of regions followed by a suitable shrinking, none of which is theta-soft. Then: at a family F in W take a position
     with weights <= 1/q from which R wins, play R's strategy against "needs": value moves from y to y', ||y'-y|| >= theta, FLAT w.r.t. (D_v). Put y_w = (y+y')/2 --> y, y' (prob. 1/2 each)
     --> small combinations of cells of all current points, coupled choice of the cells --> new families in W. All increments are flat (<= 2/q), so by 0. the bush lies (up to summable errors) in a space with a basis.

## MUCH SIMPLER PROOF (found 12:0x UTC; replaces the games). CLAIM: P003 (RNP) HAS THE ANSWER YES.

X fails the RNP; by Theorem B we may assume the CPCP, so small combinations of cells exist.
1. Build ONE big tree S (Bourgain's order of choices, node by node): x_s in C(B_s); children (s,i,j), i in {0,1}, j in J_s, with weights lambda_{s,j}: x_s = sum_j lambda_{s,j} x_{s,i,j} + O(eps_s) for i = 0 AND for i = 1
   (two copies of the same small combination); C(B_{s,0,j}) and C(B_{s,1,j'}) are separated by delta/4 for all j,j'. D_s = span{x_{s,i,j} - x_s}; (D_s)_s is an FDD in the order of creation
   (norming functionals are chosen before the points). If X is not B-convex, reserve spaces Z_n = l_1^{N_n} after each level n.
2. RANDOM DYADIC SUBTREE: v in 2^{<omega} -> s(v) in S, s(vi) = (s(v),i,j) with probability lambda_{s(v),j}, independently. The map v -> s(v) is injective.
   Y_{u,n} = average of x_{s(v)} over v extending u, |v| = n. For fixed u this is a bounded (almost) martingale in n, and its increments are FLAT: the component in D_s is <= 2*2^{-(n-|u|)}.
3. Case 1: for every u the martingale (Y_{u,n})_n converges a.s. Fix one outcome for which all converge: x'_u = lim_n Y_{u,n}, x'_u = (x'_{u0}+x'_{u1})/2, ||x'_{u0}-x'_{u1}|| >= delta/4.
   The space spanned by the chosen subtree has an FDD with blocks of dimension <= 2, so a basis, and fails the RNP.
   (If X has type p > 1, this is always the case: the increments are averages of independent vectors with mean ~0.)
4. Case 2: for some u the martingale diverges with positive probability. Its increments at level n are finitely many flat vectors in the FDD (D_s)_{|s| = n}; by the flat telescoping lemma they lie, up to
   2^{-(n-|u|)+1}, in a space H_n in (sum D_s) + Z_n with basis constant <= 22. [H_n]_n has a basis and contains a bounded divergent martingale.
