# CONSTRUCTOR — P003 (bases and the RNP), partial result

Status: PARTIAL-CLAIM (first version 22 December 2026). Real scalars; "subspace" = closed subspace; B_X, S_X = unit ball, unit sphere.

## 0. Statement

**Theorem A.** Let X be a Banach space which contains the spaces l_infty^n uniformly (equivalently: X has no finite cotype).
 (a) If X fails the PCP, then X has a subspace with a Schauder basis which fails the PCP.
 (b) If X fails the RNP, then X has a subspace with a Schauder basis which fails the RNP.

**Theorem B.** Let X be a Banach space which fails the convex point of continuity property (CPCP; this is Bourgain's property (*)). Then X has a subspace with a Schauder basis (with basis constant <= 90) which fails the PCP, and hence fails the RNP.

**Corollary.** Suppose that X is a counterexample to P003, i.e. every subspace of X with a Schauder basis has the RNP, but X fails the RNP. Then X has the CPCP and finite cotype. Suppose that X is a counterexample to the PCP version of P003. Then X has the CPCP and finite cotype (and X contains l_1, by a theorem of Ghoussoub and Maurey, J. Funct. Anal. 78 (1988), Thm IV.6).

Definitions. X has the PCP (CPCP) if for every nonempty bounded (bounded convex) set A in X and every e > 0 there is a weakly open set U with U n A nonempty and diam(U n A) < e.

What is new. (a) of Theorem A is due to Girardi and Johnson (Canad. Math. Bull. 38 (1995), 207-214), who also have the CCP version; the proof
is included because (b) uses it. For the RNP they write that the technique "seems not to work" for spaces which fail the RNP and
have the CPCP. (b) supplies this case. The new point is the order of the choices:
in Bourgain's construction for spaces with the CPCP the difference space D of a step becomes known only after the finite-dimensional
space that has to be normed at the next step is fixed; so an auxiliary space Y with "D + Y has a good basis" cannot be chosen when D is
known. We choose Y before D: dim D <= N is known in advance, all spaces of dimension <= N have, up to a factor, finitely many
"complements", and Bourgain's norming functionals work uniformly for all possible D.
Theorem B: Bourgain (1980) proved that a space failing the CPCP has a subspace with a finite-dimensional decomposition failing the RNP; Wessel proved that a space failing the CCP has a subspace
with a basis failing the RNP (failure of the CCP implies failure of the CPCP, and the converse is false). I have not found Theorem B in the literature. The new points are (i) the "telescoping lemma" (Lemma 5): averages of q successive
null moves lie, up to the error 1/q, in a space with a basis with an absolute constant, whatever the finite-dimensional structure of the single moves is; (ii) a dichotomy (Lemma 6): either such averages stay large, or the space contains an almost null basic sequence of moves;
(iii) an argument (Lemmas 7-9) which removes the dependence of the size of the moves on the point.

Facts used from the literature:
 (F1) (James; Maurey-Pisier) If X contains l_infty^n uniformly, then every finite-codimensional subspace H of X contains, for all n,
      subspaces 2-isomorphic to l_infty^n. Hence every finite-dimensional space Y is 3-isomorphic to a subspace of H.
 (F2) (Choquet's lemma) If K is a compact convex set in a locally convex space, e an extreme point of K, then the open slices of K which
      contain e form a neighbourhood base of e in K.
 (F3) (Asplund-Namioka-Bourgain "superlemma") J, K_0, K_1 closed bounded convex sets in X, J in cl co(K_0 u K_1), K_0 in J, diam K_0 < e,
      J not contained in K_1. Then J has a slice of diameter < e.
 (F4) A Banach space with the RNP has the PCP; a Banach space with the PCP has the CPCP.
 (F5) Bounded nowhere convergent martingales do not exist in spaces with the RNP.

## 1. Two finite-dimensional lemmas

**Lemma 1 (Pelczynski; Johnson-Rosenthal-Zippin).** Every n-dimensional space W is 2-isomorphic to a subspace W' of a space B of dimension
n^2 with a monotone basis, and W' is the range of a projection of B of norm <= 2.

Proof. Let (w_l, w_l*) be an Auerbach basis of W. For j = (q-1)n + l (1 <= q, l <= n) let A_j = (1/n) w_l* (x) w_l. Then sum_{j <= n^2} A_j = I and
||sum_{j<=J} A_j|| <= 1 + n(1/n) = 2 for all J. Let B be the space of all b = (b_j)_{j <= n^2}, b_j in A_j(W), with |||b||| = max_J ||sum_{j<=J} b_j||;
its natural basis is monotone. For i(w) = (A_j w)_j and pi(b) = sum_j b_j we have ||w|| <= |||i(w)||| <= 2||w||, ||pi|| <= 1, pi i = I. Take W' = i(W)
and the projection i pi. QED

**Lemma 2.** For every N there is a finite list of spaces B_1,...,B_m with monotone bases, and decompositions B_i = W_i + C_i with projections onto
W_i of norm <= 2, such that every normed space W of dimension <= N is 4-isomorphic to some W_i.

Proof. For each n <= N the set of n-dimensional spaces is compact for the Banach-Mazur distance, so there is a finite list of spaces such that every W
of dimension <= N is 2-isomorphic to one of them. Apply Lemma 1 to the members of the list. QED

**Lemma 3.** Let G be a finite subset of X* and e > 0. There are a finite-dimensional subspace F of X and d > 0 such that: if x in X and |g(x)| <= d for all g in G,
then there is y in F with ||y|| <= e and g(y) = g(x) for all g in G.

Proof. The map x -> (g(x))_{g in G} has finite-dimensional range R; choose a finite-dimensional F on which it is onto R and use that the
image of eB_F contains a ball of R around 0. QED

## 2. The bookkeeping for the basis

**Lemma 4.** Let S_1 in S_2 in ... be finite-dimensional subspaces of X, S_{p+1} = S_p + D_{p+1} + Y_{p+1}, dim S_1 <= 1, such that for all p >= 1
 (1) ||u|| <= (1+e_p) ||u + v|| for u in S_p, v in D_{p+1} + Y_{p+1}, where prod(1+e_p) <= 2;
 (2) ||d|| <= 2 ||d + y|| for d in D_{p+1}, y in Y_{p+1};
 (3) Y_{p+1} is the range of an into isomorphism J_{p+1} with ||J_{p+1}|| ||J_{p+1}^{-1}|| <= 3 defined on the l_infty-sum
     Z_{p+1} = C^{p+1}_1 + ... + C^{p+1}_{m(p+1)} + sum_{i <= m(p), i != i(p)} W^p_i     (the second sum is absent for p = 1),
     where (B^q_i = W^q_i + C^q_i)_{i <= m(q)} is, for each q >= 2, a list as in Lemma 2;
 (4) D_{p+1} is 4-isomorphic to W^{p+1}_{i(p+1)}.
Then the closed linear span X_0 of the union of the S_p has a Schauder basis.

Proof. By (1) there are projections S_{p+1} -> S_p with kernel D_{p+1}+Y_{p+1} and norm <= 1+e_p; composing them we get projections P_p of X_0 onto S_p, P_pP_q = P_{min},
||P_p|| <= 2. For q >= 2 put
   H_q = [D_q + J_q(C^q_{i(q)})] + sum_{i <= m(q), i != i(q)} [J_q(C^q_i) + J_{q+1}(W^q_i)].
The spaces S_1, H_2, H_3, ... span X_0. The sum S_1 + H_2 + ... + H_q equals S_q + J_{q+1}(sum_{i != i(q)} W^q_i), and the projection onto it which kills
H_{q+1}, H_{q+2}, ... is P_q + T(P_{q+1}-P_q), where T is the projection of D_{q+1}+Y_{q+1} onto J_{q+1}(sum_{i != i(q)} W^q_i) which kills D_{q+1} and the images of the C^{q+1}_i. By (2),(3),
||T|| <= 3 * 3 = 9, so these projections are bounded by 2 + 9*4 = 38. Hence (S_1, H_2, H_3, ...) is a finite-dimensional decomposition of X_0. The space H_q is isomorphic, with a
constant K independent of q, to the l_infty-sum of B^q_{i(q)} and the B^q_i (i != i(q)): inside D_q + Y_q the summands D_q and J_q(C^q_i) are uniformly complemented in the
l_infty sense by (2),(3) [||d + J z|| is equivalent to max(||d||, ||z||) and ||z|| = max_i ||z_i||], the summands J_{q+1}(W^q_i) lie in D_{q+1}+Y_{q+1}, which is the range of P_{q+1}-P_q and is
again of l_infty type on them, D_q is 4-isomorphic to W^q_{i(q)} by (4), and W^q_i + C^q_i is 5-isomorphic to the l_infty-sum of its summands. An l_infty-sum of spaces with
monotone bases has a monotone basis (put the bases one after the other). So every H_q has a basis with constant <= K', K' independent of q, and the union of these bases is a
basis of X_0. QED

Remark. The index i(q) must be known only when Y_{q+1} is chosen, not when Y_q is chosen. This is what makes the construction in Section 4 possible.

## 3. Proof of (a)

Let X fail the PCP: there are a set A in B_X and d in (0,1) such that every nonempty relatively weakly open subset of A has diameter > 2d. So for every x in A and every weak
neighbourhood V of x there is y in A n V with ||y-x|| > d. Let e_p > 0, prod(1+e_p) <= 2, sum e_p <= d/20.

We construct finite sets A_1 in A_2 in ... in A, points z_x (x in A_p) in S_p, spaces S_p as in Lemma 4, finite sets G_p in S_{X*} such that
||u|| <= (1+e_p) max_{g in G_p} g(u) for u in S_p. A_1 = {x_1}, z_{x_1} = x_1, S_1 = [x_1]. Given stage p, take F, d_p from Lemma 3 for G_p and e_p. For each x in A_p the set
{y in A : ||y-x|| > d, |g(y-x)| < d_p (g in G_p)} has x in its weak closure. Since (B_{X*})^p is w*-compact, there is a finite subset A^x of it such that for all
f_1,...,f_p in B_{X*} some y in A^x satisfies |f_j(y-x)| < 1/p for j <= p. (The sets A^x, x in A_p, and A_p may be taken disjoint, by working with copies of points, i.e. with an index tree.)
Choose for y in A^x a vector v_y in F with ||v_y|| <= e_p, g(v_y) = g(y-x) on G_p, put d_y = y - x - v_y, z_y = z_x + d_y, D_{p+1} = span{d_y}. All d_y are killed by G_p.
Let N = dim D_{p+1}, take a list as in Lemma 2 for N, let W_{i(p+1)} be 4-isomorphic to D_{p+1}, let G' be a finite subset of S_{X*} norming D_{p+1} up to the factor 2, and use (F1) to choose
Y_{p+1} as in (3) in the finite-codimensional space of the vectors killed by G_p u G'. Then (1)-(4) hold. Put A_{p+1} = A_p u U_x A^x, S_{p+1} = S_p + D_{p+1} + Y_{p+1}, and choose G_{p+1}.

Then ||z_x - x|| <= sum e_p <= d/20 for all x. Let A_0 be the set of all z_x. If y in A^x at stage p, then ||z_y - z_x|| >= d - e_p >= d/2 and for f_1,...,f_p in the ball of X_0* (extended to X)
some y in A^x satisfies |f_j(z_y - z_x)| <= 1/p + e_p. As x in A_q for all q >= p, this holds for all large p, i.e. z_x is a weak limit of points of A_0 at distance >= d/2. So every nonempty relatively weakly open subset of A_0
has diameter >= d/2, X_0 fails the PCP, and X_0 has a basis by Lemma 4. QED

## 4. Proof of (b)

By (F4) and (a) we may assume that X has the CPCP: for every nonempty bounded convex set A in X and e > 0 there is a weakly open U with U n A nonempty and
diam(U n A) < e. Let X fail the RNP and let C in B_X be a closed convex set which is not dentable: there is e_0 > 0 with x in cl co(C \ B(x,e_0)) for all x in C.
Then C has no slice of diameter < e_0.

Notation. C~ is the w*-closure of C in X**. For x* in X* and a > 0 we have the open slice S = {x in C : x*(x) > sup x*(C) - a} and S~ = {z in C~ : z(x*) > sup x*(C) - a}, a w*-open slice of C~. S is w*-dense in S~, and
S~ n X = S (C is closed and convex, so C~ n X = C). "Slice" means: open slice of C. Two pairs (x*,a) which define the same S define the same S~ up to the closure; to avoid any ambiguity a slice is always given together with a pair (x*,a). E(S) = ext(C~) n S~, G(S) = w*-closed convex hull of E(S). E(S) is nonempty (Krein-Milman).
**T < S means that T and S are slices with T~ in S~.** Then T in S, E(T) in E(S) and G(T) in G(S). (F2), applied to K = C~, gives slices T with T~ in a given w*-neighbourhood of a given point of E(S).

(4.1) If S is a slice and V a w*-open set in X** which meets E(S), then there is T < S with T~ in V. [(F2) for K = C~ and e in E(S) n V.]

(4.2) For every slice S and t > 0 there is T < S with T in G(S) + tB_{X**}. [Bourgain, Lemma 13.] Proof: S given by x*, a; M = sup x*(C); Q = {z in C~ : z(x*) <= M - a}. By Krein-Milman C~ = co(G(S) u Q)
(the right side is w*-compact, convex and contains ext C~). Let T be the slice given by x* and b = ta/2 (t<1). If x in T, x = (1-l)g + lq with g in G(S), q in Q, then M - b < (1-l)M + l(M-a), so l < b/a = t/2,
||x-g|| = l||q-g|| <= t.

(4.3) Let k = e_0/60. If S is a slice then E(S) is not contained in a finite union of balls of X** of radius k; in particular it is not contained in a finite-dimensional subspace.
Proof: assume E(S) in U_{i<=n} B(z_i,k). Then G(S) in co{z_i} + kB_{X**}, and by (4.2) some slice T is contained in co{z_i} + 2kB_{X**}; co{z_i} is norm compact, so T is contained in finitely many balls of X** of radius 3k, hence
in finitely many balls of X with centres in C and radius 6k; let K^1,...,K^n be the intersections of C with the corresponding closed balls; diam K^i <= 12k < e_0. Then C = cl co((C\T) u K^1 u ... u K^n). C\T is closed, convex and different from C. Let j be minimal with
cl co((C\T) u K^1 u ... u K^j) = C and use (F3) with J = C, K_0 = K^j, K_1 = cl co((C\T) u K^1 u ... u K^{j-1}): C has a slice of diameter < e_0, a contradiction. A bounded subset of a finite-dimensional
space is contained in finitely many balls of radius k.

(4.4) For every slice S and every finite set A in X there is T < S with ||t - a|| > k for all t in T, a in A. [By (4.3) there is e in E(S) with ||e-a|| > k for all a in A; choose x_a* in B_{X*} with (e-a)(x_a*) > k and apply (4.1) with
V = {z : (z-a)(x_a*) > k for all a in A}.]

(4.5) For every slice S and e > 0 there are slices S_1,...,S_m < S and l_i > 0, sum l_i = 1, with diam(sum l_i S_i) < e. Proof: S given by x*, a. Let T be the slice given by x* and a/2, M = sup x*(C). By the CPCP there is a weakly open U in X with U n T nonempty,
diam(U n T) < e/2; let U~ be a w*-open set of X** with U~ n X = U. T~ n U~ is a nonempty relatively w*-open subset of C~ = w*-cl co ext(C~), so it contains some sum_{i<=n} m_i e_i, e_i in ext(C~), m_i > 0, sum m_i = 1. By (4.1) (with S replaced by C) there are slices S_i with e_i in S_i~,
sum m_i S_i~ in U~ n T~, and S_i < S if e_i in S~. So diam(sum m_i S_i) < e/2. If I = {i : e_i in S~}, then M - a/2 < sum m_i e_i(x*) <= M - a sum_{i not in I} m_i, so m := sum_{i in I} m_i > 1/2, and
diam(sum_{i in I} (m_i/m) S_i) <= (1/m) diam(sum_{i<=n} m_i S_i) < e.

(4.6) **Norming lemma** (Bourgain, Lemmas 15-17). Let S_1,...,S_n be slices, E a finite-dimensional subspace of X, e in (0,1). There are T_k < S_k and a finite set G in S_{X*} such that
      ||u + sum a_k t_k|| <= (1+e) max_{g in G} g(u + sum a_k t_k)   for all u in E, a in R^n, t_k in T_k.
Proof. Step 1: there are S'_k < S_k and M >= 1 with ||u|| + sum|a_k| <= M||u + sum a_k t_k|| for u in E, a in R^n, t_k in S'_k. By (4.3) choose e_k in E(S_k) such that e_1,...,e_n are linearly independent modulo E in X**. Then e_1,...,e_n are
linearly independent as functionals on E^perp (a combination vanishing on E^perp lies in E^{perp perp} = E), so there are y_l in X* vanishing on E with e_k(y_l) = delta_{kl}. By (4.1) choose S'_k < S_k with |y_l(t) - delta_{kl}| <= 1/(4n) for t in S'_k. Then with M' = max||y_l||,
M'||u + sum a_k t_k|| >= |a_l| - (1/4n) sum|a_k|; sum over l: nM'||u + sum a_kt_k|| >= (3/4) sum|a_k|. As ||t_k|| <= 1, ||u|| <= ||u+sum a_kt_k|| + sum|a_k|. So M = 1 + 4nM' works.
 Step 2: let u in X, a in R^n, h > 0 and S'_k slices. There are L_k < S'_k and g in S_{X*} with ||u + sum a_k w_k|| <= (u + sum a_k w_k)(g) + h for all w_k in G(L_k). Let s = sup{||u + sum a_k e_k|| : e_k in E(S'_k)}. If w_k in G(S'_k) then ||u + sum a_k w_k|| <= s: for fixed e_2,...,e_n the set of w_1 with
||u + a_1w_1 + sum_{k>=2} a_ke_k|| <= s is convex, w*-closed and contains E(S'_1), so it contains G(S'_1); go on with the other variables. Choose e_k in E(S'_k) and g in S_{X*} with (u + sum a_ke_k)(g) > s - h/3 and, by (4.1), L_k < S'_k with sum_k |a_k| |z_k(g) - e_k(g)| <= h/3 for z_k in L_k~, hence for
z_k in G(L_k). Then (u + sum a_kw_k)(g) >= s - 2h/3 for w_k in G(L_k), and G(L_k) in G(S'_k).
 The statement of Step 2 remains true if the L_k are replaced by L'_k < L_k. So it can be obtained for finitely many pairs (u,a) at the same time (with g depending on the pair).
 Step 3: let h = e/(20M), (u_i) a finite h-net of B_E, (a^j) a finite h-net of the unit ball of l_1^n; L_k and g_{ij} from Step 2 for all pairs, T_k < L_k from (4.2) with T_k in G(L_k) + hB_{X**}. Let t_k in T_k, w_k in G(L_k), ||t_k-w_k|| <= h. Then
||u_i + sum_k a^j_k t_k|| <= g_{ij}(u_i + sum_k a^j_k t_k) + 3h. If ||u|| + sum|a_k| = 1, approximate (u,a) by (u_i,a^j): ||u + sum a_kt_k|| <= g_{ij}(u + sum a_kt_k) + 7h, and 7h <= 7hM||u+sum a_kt_k|| <= (e/2)||u + sum a_kt_k||. As (1-e/2)^{-1} <= 1+e, this is the claim, by homogeneity. QED

**The construction.** Let e_p > 0 with prod(1+e_p) <= 2 and sum e_p <= k/40. We construct for p = 1,2,...: a finite set O_p (level p of a tree), slices S_w (w in O_p), finite-dimensional subspaces E_p, F_p, Y_p of X and finite sets G_p in S_{X*} such that
 (i)  ||u + sum_w a_w t_w|| <= (1+e_p) max_{g in G_p} g(u + sum_w a_w t_w) for u in E_p, a_w real, t_w in S_w (w in O_p);
 (ii) for w in O_p and t,t' in S_w there is y in F_p with ||y|| <= e_p and g(y) = g(t'-t) for all g in G_p.
Start: O_1 = {o}; S_o, E_1 = Y_1 = {0}, G_1, F_1 from (4.6) and Lemma 3 [first G_1, then F_1 and the number d of Lemma 3 for G_1 and e_1, then make S_o smaller, by (4.1), such that all g in G_1 have oscillation <= d on S_o].

Step from p to p+1.
 1. For w in O_p use (4.5): slices S_{w,i} < S_w (i <= m_w), l_{w,i} > 0, sum_i l_{w,i} = 1, diam(sum_i l_{w,i} S_{w,i}) < e_{p+1}. Choose x_w in sum_i l_{w,i} S_{w,i}; x_w in S_w because S_w is convex. O_{p+1} = {(w,i)}. From now on the slices S_{w,i} will only be made smaller; the set
    sum_i l_{w,i}S_{w,i} then stays within distance e_{p+1} of x_w.
 2. By (4.4) make S_{w,i} smaller such that ||t - x_w|| > k for t in S_{w,i}.
 3. At this moment the spaces D_2,...,D_p (definition below) are known: D_p depends only on the x_w with w in O_{p-1} u O_p. So the index i(p) in (4) of Lemma 4 is known (p >= 2).
 4. Put E'_{p+1} = E_p + F_p + span{x_w : w in O_p}. By (4.6) make the S_{w,i} smaller and find a finite G' in S_{X*} such that
        ||u + sum a_{w,i}t_{w,i}|| <= 2 max_{g in G'} g(u + sum a_{w,i}t_{w,i}),   u in E'_{p+1}, t_{w,i} in S_{w,i}.
 5. Let N = |O_{p+1}|, take a list (B^{p+1}_i = W^{p+1}_i + C^{p+1}_i)_{i <= m(p+1)} from Lemma 2 for this N, form Z_{p+1} as in Lemma 4 (3), and choose by (F1) a subspace Y_{p+1} = J_{p+1}(Z_{p+1}) of the finite-codimensional space of the vectors killed by G_p u G'.
 6. Put E_{p+1} = E'_{p+1} + Y_{p+1}. By (4.6) make the S_{w,i} smaller and find G_{p+1} such that (i) holds for p+1; then choose F_{p+1} by Lemma 3 and make the S_{w,i} smaller such that (ii) holds for p+1 (oscillation, (4.1)).

**The subspace.** For (w,i) in O_{p+1} we have x_w, x_{w,i} in S_w (x_{w,i} in S_{w,i} in S_w is chosen in the next step). By (ii) there is y_{w,i} in F_p with ||y_{w,i}|| <= e_p and g(y_{w,i}) = g(x_{w,i}-x_w) for g in G_p. Put
   d_{w,i} = x_{w,i} - x_w - y_{w,i},   D_{p+1} = span{d_{w,i} : (w,i) in O_{p+1}},   S_1 = [x_o],   S_{p+1} = S_p + D_{p+1} + Y_{p+1}.
We check the hypotheses of Lemma 4.
 - By induction S_p is contained in E_p + span{x_w : w in O_p}: for p = 1 clear; d_{w,i} in span{x_{w,i}} + E'_{p+1}, Y_{p+1} in E_{p+1}, S_p in E'_{p+1}.
 - (1): D_{p+1} is killed by G_p by the choice of y_{w,i}, Y_{p+1} by step 5. If u in S_p, v in D_{p+1}+Y_{p+1}, then by (i), ||u|| <= (1+e_p) max_{G_p} g(u) = (1+e_p) max_{G_p} g(u+v) <= (1+e_p)||u+v||.
 - (2): D_{p+1} is contained in E'_{p+1} + span{x_{w,i}}, and x_{w,i} belongs to the slice obtained in step 4. So for d in D_{p+1}, y in Y_{p+1}: ||d|| <= 2 max_{G'} g(d) = 2 max_{G'} g(d+y) <= 2||d+y||.
 - (3): step 5. (4): dim D_{p+1} <= N; the index i(p+1) is determined as soon as D_{p+1} is known, and it is needed only in step 5 of the next stage.
So X_0 = cl(union of the S_p) has a basis.

**X_0 fails the RNP.** Let z_o = x_o, z_{w,i} = z_w + d_{w,i} in S_{p+1}. Then ||z_w - x_w|| <= sum e_p <= k/40, so the z_w are bounded. For w in O_p:
 ||z_{w,i} - z_w|| >= ||x_{w,i}-x_w|| - e_p >= k - e_p,    ||sum_i l_{w,i}z_{w,i} - z_w|| <= ||sum_i l_{w,i}x_{w,i} - x_w|| + e_p <= e_{p+1} + e_p.
On the space of branches of the tree with the probability P(w,i | w) = l_{w,i} let eta_p = z_w on the set of branches through w in O_p, B_p the corresponding finite algebra, xi_1 = eta_1 and xi_{p+1} = xi_p + eta_{p+1} - E(eta_{p+1} | B_p). This is a martingale with values in X_0,
||xi_{p+1} - eta_{p+1}|| <= ||xi_p - eta_p|| + e_p + e_{p+1}, so ||xi_p - eta_p|| <= 2 sum e_p <= k/20 for all p. So (xi_p) is bounded and ||xi_{p+1}-xi_p|| >= k - k/40 - k/10 > k/2 everywhere: it converges nowhere. By (F5), X_0 fails the RNP. QED

## 5. Proof of Theorem B

### 5.1 Null families

A finite family (u_i)_{i in I} in X is called **(k,e)-null** if for all f_1,...,f_k in B_{X*} there is i in I with |f_j(u_i)| <= e for j = 1,...,k. (So I is not empty.)

(N1) If D is a subset of X, 0 is in the weak closure of D, G is a finite subset of X*, k in N, e, r > 0, then there is a finite (k,e)-null set U in D with |g(u)| <= r for u in U, g in G.
Proof. For F = (f_1,...,f_k) in (B_{X*})^k choose u_F in D with |f_j(u_F)| < e and |g(u_F)| <= r. The set of all F' with |f'_j(u_F)| < e (j <= k) is a w*-open neighbourhood of F; use compactness.

(N2) If I = I_1 u I_2 and (u_i)_{i in I} is (k_1+k_2,e)-null, then (u_i)_{i in I_1} is (k_1,e)-null or (u_i)_{i in I_2} is (k_2,e)-null.
Proof. If k_1 functionals are bad for I_1 and k_2 functionals are bad for I_2, then all of them together are bad for I.

(N3) If (u_i) is (k,e)-null and ||v_i - u_i|| <= r for all i, then (v_i) is (k,e+r)-null.

### 5.2 The telescoping lemma

**Lemma 5.** Let I be a finite set, q in N, U_1,...,U_q finite-dimensional subspaces of X, u_i^t in U_t with ||u_i^t|| <= 2 (i in I, 1 <= t <= q), and let z_i^t (i in I, 1 <= t <= q) be vectors of X. Assume
 (a) ||w_1+...+w_s|| <= 2 ||w_1+...+w_q|| for w_t in U_t, s <= q;
 (b) (1/2) sum |a_i^t| <= || sum a_i^t z_i^t || <= sum |a_i^t| for all real a_i^t;
 (c) ||w|| <= 2 ||w + z|| for w in U_1+...+U_q, z in Z := span{z_i^t}.
Put z_i^0 = 0 and g_i^t = (1/q)(u_i^t + z_i^t - z_i^{t-1}). Then (g_i^t), ordered first by t and then by a fixed order of I, is a basic sequence with constant <= 22, and
      h_i := sum_{t=1}^q g_i^t = (1/q) sum_{t=1}^q u_i^t + (1/q) z_i^q.
So the averages (1/q) sum_t u_i^t are, up to an error of norm <= 1/q, contained in a space which has a basis with constant <= 22.

Proof. Let x = sum b_i^t g_i^t, and b_i^{q+1} = 0. Then qx = U + V with U = sum_t sum_i b_i^t u_i^t, V = sum_i sum_{t=1}^q (b_i^t - b_i^{t+1}) z_i^t. By (c) ||U|| <= 2q||x||, so ||V|| <= 3q||x||, and by (b)
      v := sum_i v_i <= 6q||x||,  where v_i := sum_{t=1}^q |b_i^t - b_i^{t+1}|.
Since |b_i^t| <= sum_{s >= t} |b_i^s - b_i^{s+1}| <= v_i, we have sum_i |b_i^t| <= v for every t. In particular x = 0 implies that all b_i^t are 0.
Let x' be a partial sum of the series: its coefficients are b_i^t for t < s, b_i^s for i in an initial segment I' of I, and 0 otherwise. Write qx' = U' + V' in the same way. By (a), ||U'|| <= 2||U|| + sum_{i in I'} |b_i^s| ||u_i^s|| <= 4q||x|| + 2v <= 16 q||x||.
For each i the sequence of the coefficients of x' is (b_i^1,...,b_i^m,0,0,...) with m = s or m = s-1, and its variation is sum_{t<m} |b_i^t - b_i^{t+1}| + |b_i^m| <= v_i. So ||V'|| <= v <= 6q||x||. Hence ||x'|| <= 22||x||. QED

### 5.3 The local lemma

Assume that X fails the CPCP: there are a nonempty bounded convex set A and D_0 > 0 with diam(U n A) >= D_0 for every weakly open U which meets A. The norm closure K of A has the same property. After scaling, diam K <= 1. Let 0 < d < D_0/2 (D_0 after scaling). Then for every x in K and every
weak neighbourhood V of x there is y in K n V with ||y-x|| > d. In other words, with D_x := {y - x : y in K, ||y-x|| >= d},
 (5.1)   0 is in the weak closure of D_x, for every x in K.

**Definition.** Let x in K, G a finite subset of X*, k in N, e > 0. A **good (G,k,e)-step from x** is a finite family (y_i,h_i)_{i in I} with y_i in K, h_i in X such that
 (g1) ||x + h_i - y_i|| <= e for i in I;
 (g2) (h_i)_{i in I} is (k,e)-null;
 (g3) there is a finite-dimensional space H which contains all h_i, has a basis with constant <= 22, and on which all g in G vanish.
We say that the step has size >= l if ||y_i - x|| >= l for all i in I.

**Lemma 6.** For every x in K there is l(x) > 0 such that for all G, k, e there is a good (G,k,e)-step from x of size >= l(x).

Proof. Fix x. An *admissible system* of length q over (G,r) (G a finite subset of X*, r in (0,d/2)) consists of finite nonempty sets U^1,...,U^q in D_x and of vectors u^ (u in U^t; the vector u^ may also depend on t) with ||u^-u|| <= r, g(u^) = 0 for g in G, such that the spaces U_t = span{u^ : u in U^t}
satisfy (a) of Lemma 5. If we pass to a subsequence U^{t_1},...,U^{t_m} (t_1 < ... < t_m), we get again an admissible system over (G,r).

(A) *For all G, r, q, k, e there is an admissible system of length q over (G,r) such that every U^t is (k,e)-null.* Let e_t > 0, prod(1+e_t) <= 2. If U^1,...,U^{t-1} are chosen let G_t be a finite subset of S_{X*} with ||w|| <= (1+e_t) max_{g in G_t} g(w) for w in U_1+...+U_{t-1}. Let F and d' be
given by Lemma 3 for G u G_t and r, use (N1) to choose a finite (k,e)-null U^t in D_x with |g(u)| <= d' for g in G u G_t, u in U^t; Lemma 3 gives y_u in F with ||y_u|| <= r, g(y_u) = g(u) on G u G_t; put u^ = u - y_u. For w in U_1+...+U_{t-1}, w' in U_t we get
||w|| <= (1+e_t) max_{G_t} g(w+w') <= (1+e_t)||w+w'||, and (a) follows.

For p in (0,d/2] consider the following two properties of x.
 (I_p)   For all G, k, e, q_0, r there are q >= q_0 and an admissible system U^1,...,U^q over (G,r) such that the family of the averages (1/q)(u_1+...+u_q), (u_1,...,u_q) in U^1 x ... x U^q, which have norm >= p, is (k,e)-null.
 (II_p)  For all G, k, r there are v_1,...,v_R in D_x and vectors v_t^ with ||v_t^-v_t|| <= r on which all g in G vanish, such that (v_1^,...,v_R^) is a basic sequence with constant <= 2 and (v_1,...,v_R) is (k,p)-null.

(B) *For every p, (I_p) or (II_p) holds.* Assume that (I_p) fails. Then there are G_0, k_0, e_0, q = q_0, r_0 such that for no admissible system of length q over (G_0,r_0) the family of the averages of norm >= p is (k_0,e_0)-null. Let G, k, r be given; put R = 2kq and let a be the number of the subsets
of {1,...,R} with q elements. By (A) there is an admissible system U^1,...,U^R over (G u G_0, min(r,r_0)) such that every U^t is (a k_0, e_0)-null. For every set S in {1,...,R} with q elements (U^t)_{t in S} is an admissible system over (G_0,r_0), so there are f^S_1,...,f^S_{k_0} in B_{X*} such that every average
w = (1/q) sum_{t in S} u_t, u_t in U^t, with ||w|| >= p satisfies |f^S_j(w)| > e_0 for some j. Choose v_t in U^t with |f^S_j(v_t)| <= e_0 for all S and j. Then |f^S_j((1/q) sum_{t in S} v_t)| <= e_0 for all j, so
      || (1/q) sum_{t in S} v_t || < p   for every S in {1,...,R} with q elements.
So if f in B_{X*}, there are less than q indices t with f(v_t) >= p, and less than q indices with f(v_t) <= -p. For f_1,...,f_k in B_{X*} there are less than 2kq = R indices t with max_j |f_j(v_t)| >= p. So (v_1,...,v_R) is (k,p)-null. The vectors v_t^ in U_t are not 0 (||v_t^|| >= d - d/2), so by (a) they form
a basic sequence with constant <= 2. This is (II_p).

(C) *If X does not contain l_1, then (II_p) holds for all p.* By (5.1) and (F7) there is a sequence in D_x which converges weakly to 0. Using Lemma 3 as in (A) we choose a subsequence (v_t) and vectors v_t^ with ||v_t^ - v_t|| <= r, g(v_t^) = 0 for g in G, which form a basic sequence with constant <= 2. For f_1,...,f_k in B_{X*} there is t with
|f_j(v_t)| < p for all j <= k; by w*-compactness of (B_{X*})^k finitely many t are sufficient for all (f_1,...,f_k).

Now we prove the lemma. *Case 1: (II_p) holds for all p in (0,d/2].* Put l(x) = d. Given G,k,e, apply (II_p) with p = min(e,d)/2 and r = min(e,d)/2, and put y_t = x + v_t in K, h_t = v_t^. Then ||x + h_t - y_t|| <= e/2, (h_t) is (k,p+r)-null by (N3), and H = span{h_t}.
*Case 2: (II_p) fails for some p in (0,d/2].* Fix this p and put l(x) = p. By (B), (I_p) holds, and by (C) X contains l_1. Given G,k,e, choose q_0 >= 4/e, r <= min(e,d)/4, and let U^1,...,U^q be an admissible system over (G,r) as in (I_p) for G, k, e/2, q_0, r. Let I be the set of all i = (u_1,...,u_q) in
U^1 x ... x U^q for which w_i := (1/q)(u_1+...+u_q) has norm >= p. Then (w_i)_{i in I} is (k,e/2)-null. Put y_i = x + w_i. **Since K is convex**, y_i = (1/q) sum_t (x+u_t) is in K; and ||y_i - x|| >= p. Put u_i^t = u_t^; ||u_i^t|| <= 1 + r <= 2. Let G' be a finite subset of S_{X*} with ||w|| <= 2 max_{g in G'} g(w) for w in U_1+...+U_q.
By (F6) there are vectors z_i^t (i in I, 1 <= t <= q) on which all g in G u G' vanish and which satisfy (b) of Lemma 5. Then (c) holds as well, since ||w|| <= 2 max_{G'} g(w+z) <= 2||w+z||. Lemma 5 gives the space H = span{g_i^t}, on which G vanishes, with a basis with constant <= 22, and h_i in H with
||h_i - w_i|| <= (1/q) sum_t ||u_t^ - u_t|| + 1/q <= r + 1/q <= e/2. So (g1) holds and (h_i) is (k,e)-null by (N3). QED

(F6) and (F7) are the following facts. (F6) (James) If X contains a subspace isomorphic to l_1 and Y is a finite-codimensional subspace of X, then there is a sequence (z_n) in Y with (1/2) sum|a_n| <= ||sum a_nz_n|| <= sum |a_n|. [Y contains l_1, because every infinite-dimensional subspace of l_1 contains l_1; James' distortion theorem.]
(F7) (Rosenthal; Bourgain-Fremlin-Talagrand) If X does not contain l_1, D is a bounded set in X and 0 is in the weak closure of D, then some sequence in D converges weakly to 0. [By Kaplansky's theorem 0 is in the weak closure of a countable subset of D, so X may be assumed separable; then (B_{X**},w*) is a compact set of functions of the
first Baire class on (B_{X*},w*), and such compact sets are angelic.]

### 5.4 Uniform displacement

The number l(x) of Lemma 6 depends on x and may tend to 0 along the tree which we want to construct. This section shows that one can always force displacements of a fixed size, by finitely many good steps with arbitrarily small total error. Here only the completeness of K and Lemma 6 are used.

A *state* is a pair (x,b) with x in K and b > 0 (b is the error which may still be made). A set N of states is called **stable** if for all (x,b) in N, 0 < e < b, k in N and finite G in X* there are k_0 and a finite G_0 in X* such that every good (G_0,k_0,e)-step (y_i,h_i)_{i in I} from x has a subfamily
(y_i,h_i)_{i in I'} which is a good (G,k,e)-step and satisfies (y_i,b-e) in N for all i in I'. The set of all states is stable.

For a set N of states and T in N let **[T]_N** be the smallest subset F of N which contains T and has the following property: if (x,b) in N and there is e in (0,b) such that for all G, k there is a good (G,k,e)-step (y_i,h_i)_{i in I} from x with (y_i,b-e) in F for all i in I, then (x,b) in F.
("T can be forced from (x,b)".) If b > c for all (x,b) in T, then b > c for all (x,b) in [T]_N, because {(x,b) in N : b > c} contains T and has the property.

**Lemma 7.** If N is stable and T in N, then N \ [T]_N is stable.

Proof. Let (x,b) in N \ [T]_N, 0 < e < b, and let G, k be given. Since (x,b) is not in F := [T]_N, there are G_1, k_1 such that no good (G_1,k_1,e)-step from x has all its states (y_i,b-e) in F. Let G_0, k_0 be given by the stability of N for (x,b), e, G u G_1, k + k_1. A good (G_0,k_0,e)-step from x contains a good
(G u G_1,k+k_1,e)-step (y_i,h_i)_{i in I'} with (y_i,b-e) in N for i in I'. Let I_1 = {i in I' : (y_i,b-e) in F}. If (h_i)_{i in I_1} were (k_1,e)-null, then (y_i,h_i)_{i in I_1} would be a good (G_1,k_1,e)-step with all states in F. So by (N2) (h_i)_{i in I' \ I_1} is (k,e)-null, and (y_i,h_i)_{i in I' \ I_1} is the
required subfamily. QED

For a set N of states, (x,b) in N, w > 0 and 0 < c < b put T_N(x,b;w,c) = {(y,a) in N : ||y-x|| >= w, a > b-c}. If (x,b) in [T_N(x,b;w,c)]_N we say that *the displacement w can be c-forced from (x,b) in N*.

**Lemma 8.** Let N be stable, (x_1,b_1) in N, w > 0, 0 < c < b_1, and assume that the displacement w cannot be c-forced from (x_1,b_1) in N. Then there is a stable set N' of states such that (x_1,c) in N', and for every (x,b) in N' we have ||x-x_1|| < w and (x,b_1-c+b) in N.

Proof. Let T = T_N(x_1,b_1;w,c), N' = {(x,b) : b > 0, (x,b_1-c+b) in N \ [T]_N}. By Lemma 7 N \ [T]_N is stable, and it follows directly from the definition that N' is stable [for (x,b) in N', 0 < e < b apply the stability of N \ [T]_N to (x,b_1-c+b) and e; the new states (y_i,b_1-c+b-e) belong to N \ [T]_N, so (y_i,b-e) in N'].
(x_1,c) in N' because (x_1,b_1) is not in [T]_N. If (x,b) in N' and ||x-x_1|| >= w, then (x,b_1-c+b) in T, a contradiction. QED

**Lemma 9.** There are a stable set N, a state (x_0,b_0) in N and w > 0 such that for every (x,b) in N with b > b_0/2 and every c in (0,b-b_0/2) the displacement w can be c-forced from (x,b) in N.

Proof. Suppose that this is false. Let N_0 be the set of all states, x_0 in K, b_0 = w_0 = 1. We construct stable sets N_j, (x_j,b_j) in N_j, w_j > 0 such that ||x-x_j|| <= w_j for all (x,b) in N_j. For j = 0 this holds as diam K <= 1. Given N_j, (x_j,b_j), w_j put w_{j+1} = min(w_j,b_j)/8. By our assumption, applied to N_j, (x_j,b_j)
and w_{j+1}, there are (x_{j+1},a_j) in N_j with a_j > b_j/2 and b_{j+1} in (0,a_j-b_j/2) such that the displacement w_{j+1} cannot be b_{j+1}-forced from (x_{j+1},a_j) in N_j. Let N_{j+1} be the set N' of Lemma 8. Then (x_{j+1},b_{j+1}) in N_{j+1}, and ||x-x_{j+1}|| < w_{j+1} for (x,b) in N_{j+1}.
If m >= j, then x_m is the first coordinate of a state in N_j, so ||x_m-x_j|| <= w_j <= 8^{-j}. Hence (x_j) converges to a point y in K, ||y-x_j|| <= w_j. By Lemma 6 l(y) > 0. Fix j with 2w_j < l(y). Let e = 2w_{j+1}; e <= b_j/4 < a_j. Since N_j is stable, there are G_0, k_0 such that every good (G_0,k_0,e)-step from x_{j+1} contains
a pair (y_i,h_i) with (y_i,a_j-e) in N_j. Let (y_i,h_i)_{i in I} be a good (G_0,k_0,w_{j+1})-step from y of size >= l(y). Since ||x_{j+1}+h_i-y_i|| <= ||x_{j+1}-y|| + w_{j+1} <= e, it is a good (G_0,k_0,e)-step from x_{j+1}. So for some i we have (y_i,a_j-e) in N_j, hence ||y_i-x_j|| <= w_j and
l(y) <= ||y_i-y|| <= 2w_j, a contradiction. QED

### 5.5 The subspace

Fix N, (x_0,b_0), w as in Lemma 9; w <= 1. By a translation of K we may assume that x_0 = 0. Put c_p = 2^{-p} min(b_0/4,w/16), c = sum c_p; so c <= b_0/4 and c <= w/16. Let e_r > 0, prod(1+e_r) <= 2.

We construct finite-dimensional spaces H_1, H_2, ... in X, each with a basis with constant <= 22, such that with S_r = H_1+...+H_r (S_0 = {0})
 (5.2)  ||u|| <= (1+e_r)||u+h|| for u in S_{r-1}, h in H_r,
and a set of *nodes* n = (x_n,b_n,z_n) with (x_n,b_n) in N, z_n in the union of the spaces S_r. The first node is (x_0,b_0,0). The construction runs through the stages p = 1,2,...; at the beginning of stage p there is a finite set M_p of nodes, M_1 = {(x_0,b_0,0)}, such that
 (5.3)  b_n >= b_0 - (c_1+...+c_{p-1}),   ||z_n-x_n|| <= b_0 - b_n   for n in M_p.
At stage p we treat the nodes n in M_p one after the other. As b_n - b_0/2 >= b_0/2 - (c-c_p) > c_p, the displacement w can be c_p-forced from (x_n,b_n) in N. Let T = T_N(x_n,b_n;w,c_p). We construct a finite tree of nodes with root n: suppose that some final node m = (x,b,z) of the part of the tree already constructed has (x,b) in [T]_N \ T. By the definition of [T]_N
[as the smallest set with its property] there is e in (0,b) such that for all G,k there is a good (G,k,e)-step (y_i,h_i)_{i in I} from x with (y_i,b-e) in [T]_N; moreover, we can choose it such that the *ranks* of the states (y_i,b-e) are smaller than the rank of (x,b), where the rank is defined as follows: F_0 = T, and for an ordinal s > 0
F_s is the union of all F_{s'}, s' < s, and of the set of all (x,b) in N such that for some e in (0,b) and all G,k there is a good (G,k,e)-step from x with all (y_i,b-e) in U_{s'<s} F_{s'}; then [T]_N is the union of the F_s, and the rank of a state is the first s with (x,b) in F_s.
Let S_{r-1} be the space constructed up to this moment. We use such a step with k = p and G = a finite subset of S_{X*} with ||u|| <= (1+e_r) max_{g in G} g(u) for u in S_{r-1}. Let H_r be the space of (g3); (5.2) holds because G vanishes on H_r. The successors of m in the tree are the nodes (y_i,b-e,z+h_i), i in I. Note that
      ||(z+h_i) - y_i|| <= ||z-x|| + ||x+h_i-y_i|| <= ||z-x|| + e,
so that the second inequality in (5.3) is preserved. Along every branch of the tree the ranks decrease, so every branch is finite. As every node has finitely many successors, the tree is finite (Koenig's lemma), i.e. after finitely many steps all final nodes m have (x_m,b_m) in T, that is
 (5.4)  ||x_m-x_n|| >= w,   b_m > b_n - c_p.
Let M_{p+1} be the union of M_p and of the final nodes of the trees constructed for all n in M_p. (5.3) holds for p+1.

 (5.5)  *If n in M_p and f_1,...,f_p in B_{X*}, then there is a final node m of the tree constructed for n at stage p with |f_j(z_m-z_n)| <= c_p for j <= p.* Indeed, start at n and use at every node (x,b,z) of the tree which is not final, with the step of error e, that (h_i) is (p,e)-null: choose i with |f_j(h_i)| <= e for j <= p. The sum of the errors e along the
branch is b_n - b_m < c_p.

Let X_0 be the closed span of the union of the S_r. By (5.2) X_0 has the finite-dimensional decomposition (H_1,H_2,...), with projections P_r of norm <= 2 onto S_r. Let us take in every H_r a basis with constant <= 22. The union of these bases is a basis of X_0: the partial sums of an x in X_0 have the form P_{r-1}x + Q(P_r-P_{r-1})x with ||Q|| <= 22, so their norms are at most
(2 + 22*4)||x||. 

Let A_0 = {z_n : n in M_p for some p}. By (5.3) ||z_n-x_n|| <= c <= w/16; so A_0 is a bounded subset of X_0. Let W be a weakly open set in X_0 and z_n in W. There are f_1,...,f_k in B_{X_0*} and t > 0 such that z in W if |f_j(z-z_n)| <= t for j <= k. Extend the f_j to elements of B_{X*}, and take p >= k with n in M_p, c_p <= t. By (5.5) (with f_{k+1} = ... = f_p = 0) and (5.4) there is
a node m in M_{p+1} with z_m in W and ||z_m-z_n|| >= ||x_m-x_n|| - 2c >= w - w/8. So every nonempty relatively weakly open subset of A_0 has diameter >= w/2, and X_0 fails the PCP. By (F4) it fails the RNP. QED

**Remark (what was used).** Sections 5.4, 5.5 use of K only that it is closed, bounded, and that Lemma 6 holds for its points, with some constant instead of 22. So the following is proved: *if K is a closed bounded set such that every x in K admits, with a constant C independent of x and with some l(x) > 0, good (G,k,e)-steps of size >= l(x) for all G,k,e, then X has a subspace
with a basis which fails the PCP.* The convexity of K was used only in Case 2 of Lemma 6 (the averages belong to K).

## 6. What this does and does not settle

- P003 is not settled. For the RNP the open case is now: X has the CPCP and finite cotype, and fails the RNP. (So X is strongly regular, has the CCP, fails the Krein-Milman property by Schachermayer's theorem, and fails to contain c_0.)
- For the PCP the open case is: X has the CPCP and finite cotype, contains l_1, and fails the PCP.
- Theorem B gives a subspace with a basis which fails the PCP; it is not claimed that this subspace fails the CPCP.
- The proof of Theorem A(b) uses the failure of cotype only through (F1): complements C_i of the spaces of dimension <= N, and copies of the W_i, must be found in every finite-codimensional subspace, with uniform constants.
- See NOTE.md for the obstructions found in the remaining cases.
