# CONSTRUCTOR — P003 (bases and the RNP), partial result

Status: PARTIAL-CLAIM (first version 22 December 2026). Real scalars; "subspace" = closed subspace; B_X, S_X = unit ball, unit sphere.

## 0. Statement

**Theorem A.** Let X be a Banach space which contains the spaces l_infty^n uniformly (equivalently: X has no finite cotype).
 (a) If X fails the PCP, then X has a subspace with a Schauder basis which fails the PCP.
 (b) If X fails the RNP, then X has a subspace with a Schauder basis which fails the RNP.

So in Problem P003 (and in its PCP version) only spaces X of finite cotype are left.

What is new. (a) is due to Girardi and Johnson (Canad. Math. Bull. 38 (1995), 207-214), who also have the CCP version; the proof
is included because (b) uses it. For the RNP they write that the technique "seems not to work" for spaces which fail the RNP and
have the convex point of continuity property (CPCP). (b) supplies this case. The new point is the order of the choices:
in Bourgain's construction for spaces with the CPCP the difference space D of a step becomes known only after the finite-dimensional
space that has to be normed at the next step is fixed; so an auxiliary space Y with "D + Y has a good basis" cannot be chosen when D is
known. We choose Y before D: dim D <= N is known in advance, all spaces of dimension <= N have, up to a factor, finitely many
"complements", and Bourgain's norming functionals work uniformly for all possible D.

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

Notation. C~ is the w*-closure of C in X**. For x* in X* and a > 0 the open slice is S = {x in C : x*(x) > sup x*(C) - a}, and S~ = {z in C~ : z(x*) > sup x*(C) - a}; S is w*-dense in S~, and
S~ n C = S. "Slice" = open slice of C. E(S) = ext(C~) n S~, G(S) = w*-closed convex hull of E(S). E(S) is nonempty (Krein-Milman). If T in S then E(T) in E(S) [T~ in the w*-closure of S; if z in E(T)
and T is a slice contained in S then T~ is contained in the w*-closure of S; to have T~ in S~ we always choose T as in (F2), i.e. with T~ in S~].

Convention: T < S means that T is a slice with T~ in S~.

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

(4.5) For every slice S and e > 0 there are slices S_1,...,S_m < S and l_i > 0, sum l_i = 1, with diam(sum l_i S_i) < e. Proof: S given by x*, a. Let T be the slice given by x* and a/2 (sic: any b <= a/2). By the CPCP there is a weakly open U in X with U n T nonempty,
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

## 5. What this does and does not settle

- It does not settle P003. It removes the spaces without finite cotype. The open case for the RNP is now: X has finite cotype and the CCP (Wessel), and fails the RNP. The open case for the PCP: X has finite cotype and contains l_1.
- The proof of (b) uses the failure of cotype only through (F1): complements C_i of the spaces of dimension <= N, and copies of the W_i, must be found in every finite-codimensional subspace, with uniform constants.
- See NOTE.md for the obstruction found in the case of finite cotype.
