<!-- Blind reconstruction: P035, note on the betting method, Theorem 1 (the DPP of L_1[0,1]/Y, Y spanned by Haar functions, and of all its duals) and Theorem 2 (the DPP of F(V), Lip_0(V) and all further duals for increasing unions of equal-path graphs); result: RECONSTRUCTED, both theorems, real and complex scalars.
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-f57dac88-5bb4-5f43-959b-797dfda84f72) that saw only the statement, and one paragraph of hint that names the main ideas of the proof (it is quoted in Section 0), not our proof; last part sent 20:26 UTC, 22 December 2026;
3 part(s), joined here without changes by the coordinator. No human has checked this text. -->

BLIND-D, part 1 of 3. VERDICTS: THEOREM 1: quotient L_1/Y RECONSTRUCTED; first dual RECONSTRUCTED; all duals RECONSTRUCTED. THEOREM 2: RECONSTRUCTED in full generality (F(V), Lip_0(V), all further duals; arbitrary edge lengths). Real and complex scalars. No gap known to me. The complete text of BLIND-D.md follows in 3 parts (part 1: sections 0-3; part 2: sections 4-5.4; part 3: sections 5.5-8).

# BLIND-D.md -- independent proof, third task: the Dunford-Pettis property for quotients of L_1 by Haar subspaces and for Lipschitz-free spaces over equal-path graphs

Statement saved: Tue Dec 22 19:46 UTC 2026 (clock of my machine, date -u). This version: Tue Dec 22 20:23 UTC 2026.
Rules kept: repository not opened, no web search for the statement or for a paper containing it, no git, no other agents. Textbook facts are listed in section 8.

## 0. Statement (word for word, as received)

DEFINITIONS. A Banach space E (real or complex) has the Dunford-Pettis property (DPP) if x_n -> 0 weakly in E and y_n -> 0 weakly in E^* imply <x_n,y_n> -> 0. (If E^* has the DPP, then E has it; the converse is false.) "All duals" of E are E^*, E^**, E^***, ...
h_I (I a dyadic subinterval of [0,1]) are the Haar functions; the constant function 1 may be counted as one more Haar function.
For a metric space V with base point 0 let Lip_0(V) be the space of scalar Lipschitz functions f with f(0) = 0, normed by the Lipschitz constant, and F(V) in Lip_0(V)^* the closed span of the point evaluations (the Lipschitz-free space); F(V)^* = Lip_0(V).
Equal-path graphs: finite graphs with positive lengths of the edges and two terminals s != t, built from single edges (of arbitrary lengths) by finitely many compositions in series (t of the first graph is glued to s of the second) and in parallel (s is glued to s and t to t); a parallel composition is allowed only if the distances between the terminals of the two graphs are equal. The metric on the set of vertices is the path metric. Examples: diamond graphs, Laakso graphs.

THEOREM 1. Let A be an arbitrary set of dyadic subintervals of [0,1] and Y the closed linear span of {h_I : I in A} in L_1[0,1]. Then L_1[0,1]/Y and all its duals have the DPP. In particular the space of all f in L_infinity[0,1] whose Haar coefficients vanish for I in A has the DPP.

THEOREM 2. Let V be a metric space that is the union of an increasing sequence of subsets, each of which is isometric to the set of vertices of an equal-path graph (no bound for the number of compositions; the edges may have very different lengths). Then F(V), Lip_0(V) and all further duals have the DPP.

HINT (one line). Look for a finite, quantitative form of the DPP that passes to biduals by local reflexivity; for given finite systems (x_i), (y_i) choose a random finite set J of indices and build one bounded function in the space (a martingale transform of the x_i) that follows the sum of the x_i, i in J, while it is small, and uses small stakes on active labels that are NOT in J (they become inactive later: a sure gain, as in Doob's upcrossing argument) to bring it back; for very unbalanced binary splittings replace the jump of the martingale by a Brownian motion that runs until it leaves an interval.

TASK. (1) Save the statement word for word with the time. (2) First check whether it could be false. (Test: the l_infinity-sum of the spaces l_2^n fails the DPP; why do the spaces in the theorems not contain such sums in a complemented way? Which property of scalar martingales with at most two children per node is used?) (3) Prove both theorems completely, with all details, or refute them. If something resists, prove the strongest version you can (for example Theorem 1 only, or Theorem 2 for graphs with a bounded ratio of lengths, or only the DPP of the first dual) and say exactly what is missing. (4) Hostile rereading: no dependence on the depth of the tree; the choice of the bounded function for ALL random sets J with one constant; infinite trees and w*-limits; the passage to all duals; complex scalars.
Verdict separately for Theorem 1 (quotient, first dual, all duals) and Theorem 2: RECONSTRUCTED | PARTLY RECONSTRUCTED (which part) | FAILED (where) | STATEMENT FALSE (with a counterexample).

---

## 1. Verdicts

THEOREM 1. Quotient L_1/Y: RECONSTRUCTED. First dual: RECONSTRUCTED. All duals: RECONSTRUCTED.
THEOREM 2. F(V), Lip_0(V) and all further duals: RECONSTRUCTED (arbitrary lengths of the edges, no bound for the number of compositions).
Real and complex scalars. I know of no gap.

Plan. (i) E = L_1/Y or F(V) is the closure of an increasing isometric union of finite-dimensional spaces E_n, and every E_n^* is a "binary martingale space" X(Tr,P,A) (section 3). (ii) A finite quantitative property (Q) of a Banach space X implies the DPP of X; it passes from the spaces E_n^* to E^*, and from X to X^** (section 4). (iii) Main Proposition: ALL spaces X(Tr,P,A) have (Q) with the same constants (section 5). Hence E^*, E^***, ... have (Q), hence the DPP; and E, E^**, ... have the DPP because their duals have it.

Notation: Ex = expectation (or mean value), E = Banach space, J+k = J u {k}, (a)^+ = max(a,0).

## 2. Could the statement be false?

2.1 The test space. Z = l_infinity-sum of the l_2^n. The map S: l_2 -> Z, Sx = (first n coordinates of x)_n is isometric; for a free ultrafilter UU let R((z_n)) = weak limit of z_n in l_2 along UU. Then ||R|| <= 1, RS = id. So x_k = S e_k and y_k = R^* e_k are weakly null and <x_k,y_k> = 1: Z fails the DPP. So the question is whether the spaces of the theorems contain the l_2^n UNIFORMLY complemented.

2.2 They do not; this is excluded by property (Q) of section 4, which is proved for them in section 5. Suppose X has (Q) and there are a_n: l_2^n -> X, b_n: X -> l_2^n with b_n a_n = id, ||a_n|| <= 1, ||b_n|| <= c for all n. Take (Q) with eps = 1/(2c), with constants C and eta <= 1/2, and x_i = a_n e_i, q_i = q = eta/sqrt(n), i = 1..n. Then ||sum +- q x_i|| <= q sqrt(n) = eta, so there are g_J with (q2). Put u_J = b_n g_J, ||u_J|| <= cC, and let J be a random subset of {1..n} with independent P(i in J) = q. By (q2), Ex<u_{J'+k} - u_{J'}, e_k> >= 1 - c eps = 1/2, hence (computation (4.1) below)
  sum_k Ex[(1_{k in J} - q) <u_J,e_k>] >= n q(1-q)/2 >= eta sqrt(n)/4,
whereas the left side is Ex<u_J, sum_k (1_{k in J} - q)e_k> <= cC (nq)^{1/2} = cC (eta sqrt(n))^{1/2}. This is false for large n. (For E itself: if E contained the l_2^n uniformly complemented, so would E^*.)

2.3 Which property of binary martingales is used. At a node I with TWO children the increments (f(I+) - f(I), f(I-) - f(I)) of a function f are a multiple c_I(f) of ONE fixed vector (1-p_I, -p_I). So (a) a linear condition on the increments at I is either "c_I(f) = 0" or no condition; (b) at I all martingales x_i = Ex[x_i|.] move along the same line, dx_i = c_I(x_i) dB with one common scalar motion B. Hence for every transform G = sum_i int s_i dx_i with ARBITRARY nonlinear adapted stakes s_i the conditional expectation of G given the leaf again fulfils all conditions: its coefficients at the nodes of A are 0, because there all dx_i are 0 (5.3 below). So nonlinear functionals of many x_i (truncations of sums) can be corrected inside the space.
With many children per node (and linear conditions on the increments at the nodes) the statement is false. Example: let V_n in l_infinity^m be 2-isomorphic to l_2^n and consist of functions with mean 0 (replace f by (f,-f)); X_n = V_n + constants. X_n is the set of functions on a one-level tree with m children that satisfy some linear conditions Ex[f b] = 0 with functions b of mean 0, and f -> f - Ex f is a projection of norm <= 2 of X_n onto V_n. Using these nodes one after the other below a free binary tree one obtains the l_infinity-sum of the X_n as the annihilator of a set of martingale differences; it contains the l_infinity-sum of the V_n complemented, and fails the DPP by 2.1.

2.4 Extreme cases. A = empty set: L_1, L_infinity (classical). A = all intervals: scalars. One leaf: X = the reals. Very unbalanced splittings p_I (Theorem 2 with very different lengths) are the only place where jumps of size about |c_I| occur with small probability; they are removed by the Brownian model 5.1, all constants below are independent of the p_I. I found no obstruction, and the proof below shows that there is none.

## 3. Reductions

3.1 BINARY MARTINGALE SPACES. Let Tr be a finite rooted tree in which every node that is not a leaf has exactly two children; Lam = set of leaves; P a probability on Lam with P(l) > 0 for all l. A node I is identified with the set of leaves below it. If I is not a leaf, let I+, I- be its children and p_I = P(I+)/P(I), 0 < p_I < 1. For f: Lam -> reals put
  f(I) = Ex[f | I],  c_I(f) = f(I+) - f(I-),  b_I = (1-p_I) 1_{I+} - p_I 1_{I-}.
From f(I) = p_I f(I+) + (1-p_I) f(I-) we get f(I+) - f(I) = (1-p_I) c_I(f), f(I-) - f(I) = -p_I c_I(f), so
  (3.1)  f = f(root) + sum_I c_I(f) b_I,   Ex[f b_I] = P(I) p_I (1-p_I) c_I(f).
For a set A of nodes (not leaves) let, with the norm max |f|,
  X(Tr,P,A) = {f : c_I(f) = 0 for all I in A} = {f : Ex[f b_I] = 0 for all I in A}.
Nothing is assumed about the depth of Tr, about A or about the p_I. (Nodes with one child can be omitted.)

3.2 THEOREM 1, real scalars. Let Sig_n be the algebra generated by the dyadic intervals of length 2^-n, Y_n = span{h_I : I in A, |I| > 2^-n}, E_n = L_1(Sig_n)/Y_n, E = L_1/Y. The conditional expectation Ex[.|Sig_n] is a contraction of L_1, is the identity on L_1(Sig_n) and maps Y into Y_n (h_I -> h_I if |I| > 2^-n, h_I -> 0 otherwise; Y_n is closed). So for f in L_1(Sig_n), y in Y: ||f - y|| >= ||f - Ex[y|Sig_n]|| >= dist(f,Y_n). Hence the natural maps E_n -> E_{n+1} -> E are isometric; the union of the E_n is dense in E. E_n^* is the annihilator of Y_n in L_infinity(Sig_n); this is X(Tr_n,P,A_n), where Tr_n = dyadic intervals of length >= 2^-n, P = Lebesgue measure, A_n = {I in A : |I| > 2^-n}.
If the constant function 1 is also among the generators of Y, then E_n^* = X_0(Tr_n,P,A_n) := {f in X(Tr_n,P,A_n) : Ex f = 0}, by the same argument.

3.3 THEOREM 2, real scalars. CLAIM: for every equal-path graph Gr with terminals s,t there are an orientation of the edges and a space X(Tr,P,A), the leaves of Tr being the edges of Gr, such that
  f -> f', f'(e) = (f(end of e) - f(start of e))/length(e),
is a linear isometry of Lip_0(Gr) (base point s) ONTO X(Tr,P,A), and Ex f' = f(t)/d(s,t).
Induction on the number of compositions. Single edge: Tr has one node, f' = f(t)/length. Let Gr be composed of Gr_1, Gr_2 with terminals s_i,t_i, distances D_i = d(s_i,t_i), and trees Tr_i, P_i, A_i.
Series, t_1 = s_2 =: c. A path between two points of Gr_i need not leave Gr_i (it would have to return through c), so d = d_i on Gr_i; and d(u,v) = d_1(u,c) + d_2(c,v) for u in Gr_1, v in Gr_2. So D = D_1 + D_2, and f with f(s) = 0 corresponds to the pair f_1 = f|Gr_1, f_2 = f|Gr_2 - f(c), arbitrary in Lip_0(Gr_1) x Lip_0(Gr_2); Lip(f) = max Lip(f_i), since |f(u)-f(v)| <= Lip(f_1) d_1(u,c) + Lip(f_2) d_2(c,v). Let Tr have a new root with the subtrees Tr_1, Tr_2, p = D_1/(D_1+D_2), root not in A. Then Ex f' = p f_1(t_1)/D_1 + (1-p) f_2(t_2)/D_2 = f(t)/D.
Parallel, D_1 = D_2 = D. A piece of a path that leaves Gr_i runs through the other graph from s to t or from t to s (or is a loop) and has length >= D = d_i(s,t); so it can be replaced by a path in Gr_i that is not longer, and d = d_i on Gr_i; also d(s,t) = D. For u in Gr_1, v in Gr_2 a shortest path passes through s or t, so d(u,v) = min over r in {s,t} of d_1(u,r) + d_2(r,v). So f with f(s) = 0 corresponds to the pairs (f_1,f_2) with f_1(t) = f_2(t), and Lip(f) = max Lip(f_i). Let Tr have a new root with the subtrees Tr_1, Tr_2, p = 1/2, root IN A: c_root(f') = Ex f_1' - Ex f_2' = (f_1(t) - f_2(t))/D, so c_root(f') = 0 means f_1(t) = f_2(t). And Ex f' = f(t)/D. In both cases the norm of f' is the maximum of the norms of f_1', f_2', and the map is onto. The claim is proved.
Now let V be the union of the increasing sequence V_1, V_2, ..., V_n isometric to the vertex set of an equal-path graph; omitting some V_n we may assume 0 in V_1. By McShane's extension theorem F(V_n) -> F(V) is isometric; the union of the F(V_n) contains all evaluations, so it is dense in F(V) =: E. And E_n^* = F(V_n)^* = Lip_0(V_n) is isometric to some X(Tr,P,A); the change of the base point, f -> f - f(s), is an isometry.

3.4 COMPLEX SCALARS. For a complex Banach space E let E_r be the same space with real scalars. y -> Re y is a real-linear isometry of (E^*)_r onto (E_r)^*; so weak convergence in E, E_r and in E^*, (E_r)^* is the same, and <x,y> = Re<x,y> - i Re<ix,y>. Hence: if E_r has the DPP, then E has it; and by induction the k-th dual of E is, as a real space, the k-th dual of E_r. For the complex space E of Theorem 1 or 2 and the real space E_re of the same theorem we have E_r isomorphic to E_re (+) E_re. (Theorem 1: Y_complex = Y_real + iY_real, and max(dist(u,Y),dist(v,Y)) <= dist(u+iv,Y_complex) <= dist(u,Y) + dist(v,Y) for real u,v. Theorem 2: for real a_v, b_v put a = sum a_v delta_v, b = sum b_v delta_v; testing with real f gives ||a+ib|| >= max(||a||,||b||) in F_real(V), and ||a+ib|| <= ||a|| + ||b||, since for real a and complex f one can rotate f so that sum a_v f(v) = sum a_v Re f(v).) The DPP is inherited by finite direct sums and isomorphic spaces, and the k-th dual of E_re (+) E_re is the sum of the k-th duals. So it is enough to treat REAL scalars. From now on all spaces are real.

BLIND-D, part 2 of 3 (sections 4 to 5.4: property (Q), Lemmas 1-5, the functions g_J). Verdicts as in part 1: everything RECONSTRUCTED.

## 4. The property (Q)

DEFINITION. A real Banach space X has (Q) if for every eps > 0 there are eta > 0 and C such that for all N, all x_1..x_N in the unit ball B_X and all q_1..q_N in [0,1] with
  (q1)  ||sum_i theta_i q_i x_i|| <= eta for all signs theta_i = +-1
there are g_J in X, for ALL subsets J of {1..N}, with ||g_J|| <= C and
  (q2)  ||Delta_k - x_k|| <= eps for k = 1..N, where Delta_k = Ex[g_{J'+k} - g_{J'}] and J' is the random subset of {1..N}\{k} which contains i with probability q_i, independently.
(q1) says: sum_i q_i |<x_i,t>| <= eta for all t in B_{X^*}. A pair (eta,C) that works for eps may be replaced by (eta',C), eta' < eta. (Example: for X = L_infinity one can take for g_J the sum of the x_i, i in J, truncated at +-2.)

LEMMA 1. (Q) implies the DPP.
Proof. Suppose X has (Q), but not the DPP. After passing to a subsequence, scaling, and changing signs there are x_n -> 0 weakly in X, y_n -> 0 weakly in X^*, ||x_n||, ||y_n|| <= 1, <x_n,y_n> >= delta > 0 for all n. Take (Q) with eps = delta/2: constants C and eta, and we may assume eta <= delta/8.
Blocks. On the compact space K = (B_{X^*},w*) the continuous functions |<x_n,.>| are bounded by 1 and tend to 0 pointwise, so they tend to 0 weakly in C(K). By Mazur's theorem there are finite sets F_1 < F_2 < ... of indices and q_i >= 0 with sum_{i in F_l} q_i = 1 and sum_{i in F_l} q_i |<x_i,t>| <= eta 2^-l for all t in K, l = 1,2,... With t = y_k, k in F_l: q_k delta <= eta 2^-l, so q_k <= 1/8. Let P_m = F_1 u ... u F_m. The family (x_i), i in P_m, satisfies (q1). Let g^m_J (J a subset of P_m) be the elements given by (Q).
The limit. Let Pi be the set of all subsets J of the union of all F_l, with the product probability P(i in J) = q_i. Let Z be the countable set of rational linear combinations of the y_n. For w in Z let gamma^m_w(J) = <g^m_{J n P_m}, w>, |gamma^m_w| <= C||w||. L_1(Pi) is separable, so there is a subsequence of the m along which gamma^m_w -> gamma_w weak* in L_infinity(Pi) for every w in Z. Then |gamma_w| <= C||w|| a.e. and gamma_{rw+r'w'} = r gamma_w + r' gamma_{w'} a.e. for w,w' in Z and rational r,r'. Since Z is countable, for almost every J the map w -> gamma_w(J) is linear over the rationals on Z and bounded by C||w||; it extends to a bounded functional on the closed span of the y_n and then to X^*. As y_k -> 0 weakly in X^*, gamma_{y_k}(J) -> 0 for almost every J. Thus rho_l(J) = max_{k in F_l} |gamma_{y_k}(J)| -> 0 a.e., and rho_l <= C.
Lower estimate. Let k in F_l, m >= l, J' = J\{k}; J' is independent of the event {k in J}. With a = Ex<g^m_{(J' n P_m)+k},y_k>, b = Ex<g^m_{J' n P_m},y_k>:
  (4.1)  Ex[(1_{k in J} - q_k) gamma^m_{y_k}] = q_k a - q_k (q_k a + (1-q_k) b) = q_k (1-q_k)(a - b),
and a - b = <Delta^m_k,y_k> >= <x_k,y_k> - eps >= delta/2. So the left side is >= (7/16) delta q_k. Sum over k in F_l and let m -> infinity along the subsequence (1_{k in J} - q_k is in L_1(Pi)):
  Ex sum_{k in F_l} (1_{k in J} - q_k) gamma_{y_k} >= (7/16) delta for every l.
Upper estimate. The left side is <= Ex[(|J n F_l| + 1) rho_l] <= (Ex(|J n F_l| + 1)^2)^{1/2} (Ex rho_l^2)^{1/2} <= 5^{1/2} (Ex rho_l^2)^{1/2}, because |J n F_l| has mean 1 and variance <= 1. This tends to 0 by dominated convergence: a contradiction. QED

LEMMA 2 (unions). Let E_1, E_2, ... be an increasing sequence of subspaces of E with dense union, and let all E_n^* have (Q) with the same functions eta(eps), C(eps). Then E^* has (Q) with the same eta(eps), C(eps).
Proof. Let x_i in B_{E^*} and q_i satisfy (q1). The restrictions x_i^n = x_i|E_n are in the unit ball of E_n^* and satisfy (q1). Let g_J^n in E_n^*, ||g_J^n|| <= C, satisfy (q2) for them. Let UU be a free ultrafilter on the integers and g_J(z) = lim_{n,UU} g_J^n(z) for z in the union of the E_n (g_J^n(z) is defined for large n). g_J is linear and bounded by C, so it extends to g_J in E^*, ||g_J|| <= C. For z in the union, ||z|| <= 1: (Delta_k - x_k)(z) = lim_{n,UU} (Delta_k^n - x_k^n)(z), since Delta_k is a finite combination of the g_J with fixed coefficients; so it is <= eps in absolute value. By density ||Delta_k - x_k|| <= eps. QED

LEMMA 3 (biduals). If X has (Q), then X^** has (Q) with the same eta(eps), C(eps).
Proof. Let x_1..x_N in B_{X^**} and q_i satisfy (q1), G = span{x_i}. Let H run through the finite-dimensional subspaces of X^*, n = 1,2,... By local reflexivity there is a linear T = T_{H,n}: G -> X with ||T|| <= 1 + 1/n and <Tx,y> = <x,y> for x in G, y in H. Put x_i^{H,n} = T x_i/(1+1/n). These elements are in B_X and satisfy (q1), because T/(1+1/n) is a contraction. Let g_J^{H,n} in X be given by (Q), and let g_J in X^** be the w*-limit of g_J^{H,n} along an ultrafilter on the directed set of the pairs (H,n) that contains all final sections; ||g_J|| <= C. For y in X^*, ||y|| <= 1: <x_k^{H,n},y> = <x_k,y>/(1+1/n) as soon as y in H, so <Delta_k - x_k,y> = lim <Delta_k^{H,n} - x_k^{H,n},y>, which is <= eps in absolute value. QED

LEMMA 4 (mean value 0). If X = X(Tr,P,A) has (Q) with eta(eps), C(eps), then X_0 = {f in X : Ex f = 0} has (Q) with eta(eps/2), 2C(eps/2). Proof. Replace g_J by g_J - Ex g_J. Since Ex x_k = 0, Delta_k - x_k is replaced by (Delta_k - x_k) - Ex(Delta_k - x_k). QED

## 5. Main Proposition

PROPOSITION. For every eps in (0,1) there is eta = eta(eps) > 0 such that EVERY space X(Tr,P,A) fulfils the condition in the definition of (Q) with this eta and with C = 55. (eta and C do not depend on Tr, P, A, N.)

Fix X = X(Tr,P,A), x_1..x_N in B_X and q_i in [0,1] with (q1); choosing the signs for a given leaf l this gives sum_i q_i |x_i(l)| <= eta for all l. eta <= 1/112 is chosen in 5.6. Put al = eta/(8N) (a "floor").

5.1 BROWNIAN MODEL. Let B be a standard Brownian motion, B(0) = 0, with its (augmented) filtration (F_t). Put I_0 = root, S_0 = 0. If I_m is not a leaf, p = p_{I_m}, let S_{m+1} be the first time t > S_m at which B(t) - B(S_m) leaves the open interval (-p, 1-p); I_{m+1} = I_m+ if the exit is at 1-p, I_{m+1} = I_m- if it is at -p. If I_m is a leaf, stop: lam = I_m, S = S_m. The exit at 1-p has probability p, the mean exit time is p(1-p). So by the strong Markov property lam has the distribution P, and Ex S < infinity. Let I(t) = I_m for S_m <= t < S_{m+1}.
For f: Lam -> reals put f(t) = f(I_m) + c_{I_m}(f) (B(t) - B(S_m)) for S_m <= t <= S_{m+1}. At the exit times this gives f(I_m) + (1-p)c = f(I_m+), resp. f(I_m) - pc = f(I_m-); so f(t) is well defined and continuous on [0,S], f(S) = f(lam), df = c_{I(t)}(f) dB, and
  (5.1)  f(t) = th f(I_m+) + (1-th) f(I_m-),  th = p + B(t) - B(S_m) in [0,1], the same th for all f.
So f(t) is a bounded martingale, f(t) = Ex[f(lam)|F_t]. For the x_i we get from (5.1) (values at nodes are averages of values at leaves), for ALL t in [0,S]:
  (5.2)  |x_i(t)| <= 1,  sum_i q_i |x_i(t)| <= eta,  dx_i = a_i dB with a_i(t) = c_{I(t)}(x_i), |a_i| <= 2, a_i(t) = 0 if I(t) in A.
  (5.3) RETURN TO X. Let G(t) = G(0) + int_0^t sigma dB on [0,S], G(0) constant, sigma bounded, adapted (progressively measurable), sigma(t) = 0 whenever I(t) in A, and |G(S)| <= C. Then g(l) := Ex[G(S) | lam = l] is an element of X, ||g|| <= C.
Proof. |g| <= C is clear. For a node I (not a leaf) b_I(lam) = int_0^S 1_{I(t)=I} dB(t): if I is not visited, both sides are 0; if it is visited, the integral is the increment of B during the visit, 1-p_I or -p_I, which is b_I(lam). By the Ito isometry (sigma bounded, Ex S < infinity) for I in A: Ex[g b_I] = Ex[G(S) b_I(lam)] = Ex int_0^S sigma(t) 1_{I(t)=I} dt = 0. QED
(This is the place where "two children" is used: at a node there is either no condition at all, or the one condition Ex[f b_I] = 0, and then none of the x_i moves during the visit of I.)

5.2 ENVELOPES. Let w_i(t) = max(|x_i(t)|, al), so al <= w_i <= 1. The envelope v_i(t), t in [0,S], is defined by alternating phases, beginning with an up-phase at time 0.
 Up-phase beginning at time r: v_i(t) = max_{[r,t]} w_i, until the first time with w_i <= v_i/2; then a down-phase begins.
 Down-phase beginning at time r: v_i(t) = 2 min_{[r,t]} w_i, until the first time with w_i >= v_i; then an up-phase begins.
At a change from up to down w_i = v_i/2, at a change from down to up w_i = v_i; so v_i is continuous. In a down-phase that ends, w_i rises from its minimum in this phase to twice this minimum, i.e. by at least al; since w_i is uniformly continuous on [0,S], the length of these phases is bounded below (for the given path), and there are finitely many phases. Hence
  (5.4)  v_i is continuous, adapted, piecewise monotone (finitely many pieces); v_i/2 <= w_i <= v_i <= 1; v_i increases only while w_i = v_i, and decreases only while w_i = v_i/2.
(v_i <= 1: in an up-phase it is a maximum of values w_i <= 1, in a down-phase it does not increase.) Write dv_i = dv_i^+ - dv_i^- (increasing and decreasing part), and
  z_i = (v_i - 2al)^+ in [0,1],  s_i = sign(x_i) z_i.
If z_i(t) > 0, then w_i >= v_i/2 > al, so |x_i| = w_i > 0 and z_i <= v_i <= 2|x_i|. So x_i has constant sign on every interval on which z_i > 0; s_i is continuous, adapted and of finite variation; and
  (5.5)  sum_i q_i z_i(t) <= 2 eta for all t in [0,S];  v_i <= 2al + z_i.

5.3 THE SURE GAIN. Let Phi(v) = (v^2 - 4al^2)^+ / 2 and Psi_i = z_i |x_i| - Phi(v_i) = s_i x_i - Phi(v_i).
LEMMA 5. dPsi_i = s_i dx_i + dR_i with dR_i = (1/2) 1_{v_i > 2al} v_i dv_i^- >= 0. Moreover -al <= Psi_i <= |x_i|.
Proof. s_i is continuous of finite variation, so d(s_i x_i) = s_i dx_i + x_i ds_i. On {v_i > 2al} (a finite union of intervals) x_i ds_i = |x_i| dv_i and dPhi(v_i) = v_i dv_i; on the complement s_i = 0 = Phi(v_i) and both measures vanish. So dPsi_i = s_i dx_i + 1_{v_i > 2al} (|x_i| - v_i) dv_i. While v_i increases, |x_i| = w_i = v_i and the last term is 0. While v_i decreases, |x_i| = w_i = v_i/2, and the last term is (-v_i/2)(-dv_i^-). Bounds: Psi_i = 0 if v_i <= 2al. Otherwise Psi_i = (v_i - 2al)(|x_i| - v_i/2 - al) with v_i/2 <= |x_i| and 0 < v_i - 2al <= 1; so Psi_i >= -al and Psi_i <= |x_i|. QED
Put Psi = eta^{-1} sum_i q_i Psi_i, R = eta^{-1} sum_i q_i R_i. By Lemma 5, (5.2) and al = eta/(8N):
  (5.6)  dPsi = eta^{-1} sum_i q_i s_i dx_i + dR;  R is continuous, nondecreasing, R(0) = 0, R(S) < infinity;  -1/8 <= Psi <= 1.
(Meaning: the small stakes q_i s_i/eta on ALL labels i form a bounded portfolio that surely wins dR whenever an envelope comes down.)

5.4 THE FUNCTIONS g_J, FOR ALL J. Fix smooth functions: phi: [0,infinity) -> [0,1] nonincreasing, phi = 1 on [0,2], phi = 0 on [3,infinity); chi: reals -> [0,1] even, chi = 1 on [-1,1], chi = 0 outside (-26,26), |chi'| <= 1/24. For every subset J of {1..N} let
  M_J = sum_{j in J} x_j,  Z_J = sum_{j in J} v_j.
Z_J is continuous, adapted, of finite variation, and |M_J| <= Z_J, so phi(Z_J)|M_J| <= 3. The "offset" u_J is defined on [0,S] by u_J(0) = 0 and
  (5.7)  du_J = - kap^{-1} [ chi(u_J) phi'(Z_J) M_J dZ_J + u_J dR ],  kap = 1 + Psi + chi'(u_J) phi(Z_J) M_J.
By (5.6) and |chi' phi M_J| <= 3/24 = 1/8 we have 3/4 <= kap <= 17/8. For each path (5.7) is an integral equation with continuous integrators Z_J, R of finite variation and with coefficients that are continuous in t and Lipschitz in u_J; it has exactly one solution on [0,S], the limit of the Picard iterations. These are adapted, so u_J is adapted, continuous and of finite variation. No future values are used.
  (5.8)  |u_J(t)| <= 26 for all J, all t, all paths.
Indeed, as long as |u_J| >= 26 we have chi(u_J) = chi'(u_J) = 0, so du_J = -u_J dR/(1+Psi), and |u_J| does not increase.
Now let G_J = chi(u_J) phi(Z_J) M_J + u_J (1 + Psi). By the product rule (u_J and Z_J have finite variation), with chi = chi(u_J), phi = phi(Z_J):
  dG_J = chi phi dM_J + chi phi' M_J dZ_J + chi' phi M_J du_J + (1+Psi) du_J + u_J dPsi
       = chi phi dM_J + u_J eta^{-1} sum_i q_i s_i dx_i + { chi phi' M_J dZ_J + u_J dR + kap du_J },
and { ... } = 0 by (5.7). So dG_J = sigma_J dB with sigma_J = chi phi sum_{j in J} a_j + u_J eta^{-1} sum_i q_i s_i a_i. For fixed N, eta this is bounded; it is adapted; it is 0 when I(t) in A, by (5.2). G_J(0) is a constant. By (5.8) and (5.6)
  (5.9)  |G_J(t)| <= 3 + 26 * 2 = 55 for all J, all t, all paths.
By (5.3), g_J(l) := Ex[G_J(S) | lam = l] is in X and ||g_J|| <= 55, for EVERY J.

BLIND-D, part 3 of 3 (sections 5.5 to 8: last window, end of the proof, conclusion, hostile rereading). Verdicts: THEOREM 1 (quotient, first dual, all duals) RECONSTRUCTED; THEOREM 2 RECONSTRUCTED.

5.5 THE LAST WINDOW. For a path and L >= 1 let t_0 = inf{t in [0,S] : R(S) - R(t) <= L} and W = [t_0,S].
LEMMA 6. For all L >= 1 and e' in (0,1) there is eta_0 = eta_0(L,e') in (0,1/112] such that eta <= eta_0 implies, for every path and every k,
  P_{J'}( sup_{t in W} Z_{J'}(t) > 1 ) <= e',
where J' is the random set in (q2), independent of B.
Proof. The path is fixed, only J' is random. On {v_i > 2al} we have z_i <= v_i and dz_i^- = dv_i^-, so z_i dz_i^- <= 2 dR_i and
  (a)  sum_i q_i int_W z_i dz_i^- <= 2 eta (R(S) - R(t_0)) <= 2 eta L.
Layers: z_i^n = (min(z_i, 2^{1-n}) - 2^-n)^+, n = 1,2,...; 0 <= z_i^n <= 2^-n and sum_n z_i^n = z_i because 0 <= z_i <= 1. z_i^n decreases only while z_i >= 2^-n, so d(z_i^n)^- <= 2^n z_i dz_i^-. Let Var^-, Var be the decreasing and the total variation on W. By (a), and since the increasing variation is at most Var^- + z_i^n(S), and by (5.5):
  (b)  sum_i q_i Var^-(z_i^n) <= 2^{n+1} eta L,   sum_i q_i Var(z_i^n) <= 2^{n+2} eta L + 2 eta.
Low layers n <= n_0 (n_0 >= 8 is chosen below). Since sup_W z_i^n <= z_i^n(S) + Var^-(z_i^n), (5.5) and (b) give
  Ex sum_{i in J'} sum_{n <= n_0} sup_W z_i^n <= 2 eta + sum_{n <= n_0} 2^{n+1} eta L <= 2 eta + 2^{n_0+2} eta L,
so by Markov's inequality this double sum is > 1/4 with probability at most 8 eta + 2^{n_0+4} eta L.
High layers n > n_0. Let m_n(t) = sum_i q_i z_i^n(t). By (b) W can be divided into at most r_n = 1 + (2^{n+2} L + 2) 2^{n/2} intervals Q such that sum_i q_i Var_Q(z_i^n) <= eta 2^{-n/2} for each Q. Let b_i = max_Q z_i^n <= 2^-n. Then sum_i q_i b_i <= mu := min_Q m_n + eta 2^{-n/2}. As e^r - 1 <= 2r for 0 <= r <= 1,
  Ex exp(2^n sum_{i in J'} b_i) <= prod_i (1 + 2 q_i 2^n b_i) <= exp(2^{n+1} mu),  so  P( sum_{i in J'} b_i > 2 mu + 2^{-n/2} ) <= exp(-2^{n/2}).
So outside an event of probability <= sum_{n > n_0} r_n exp(-2^{n/2}) we have for all t in W and all n > n_0: sum_{i in J'} z_i^n(t) <= 2 m_n(t) + (2 eta + 1) 2^{-n/2}. Since sum_n m_n(t) = sum_i q_i z_i(t) <= 2 eta and sum_{n > n_0} 2^{-n/2} <= 2.5 * 2^{-n_0/2}, summation over n > n_0 gives at most 4 eta + 3 * 2^{-n_0/2} <= 4/112 + 3/16 < 1/4.
Together, outside the two exceptional events, for all t in W: Z_{J'}(t) <= 2 al N + sum_{i in J'} z_i(t) <= eta/4 + 1/4 + 1/4 < 1.
Choice: r_n depends only on n and L; so first choose n_0 >= 8 with sum_{n > n_0} r_n exp(-2^{n/2}) <= e'/2, and then eta_0 <= 1/112 with 8 eta_0 + 2^{n_0+4} eta_0 L <= e'/2. QED

5.6 END OF THE PROOF. Given eps in (0,1) let L = (5/2) log(208/eps), e' = eps/222, eta = eta_0(L,e'). Fix k and a path; call J' good if sup_W Z_{J'} <= 1.
Let J' be good and let J be J' or J'+k. On W: Z_J <= 1 + v_k <= 2, so phi(Z_J) = 1, phi'(Z_J) = 0 and (5.7) reads du_J = -u_J dR/kap, kap <= 17/8. If t_0 = 0, then u_J = 0 on W. If t_0 > 0, then R(S) - R(t_0) = L (R is continuous), hence |u_J(S)| <= 26 exp(-8L/17) <= 26 exp(-2L/5) = eps/8 < 1. In both cases chi(u_J(S)) = 1 and |G_J(S) - M_J(S)| = |u_J(S)| (1 + Psi(S)) <= eps/4. As M_{J'+k}(S) - M_{J'}(S) = x_k(lam), we get |G_{J'+k}(S) - G_{J'}(S) - x_k(lam)| <= eps/2.
If J' is not good, the last left side is at most 55 + 55 + 1 = 111 by (5.9). So by Lemma 6, for every path,
  | Ex_{J'}[G_{J'+k}(S) - G_{J'}(S)] - x_k(lam) | <= eps/2 + 111 e' = eps.
Take the conditional expectation given lam = l (J' is independent of B and has finitely many values): |Delta_k(l) - x_k(l)| <= eps for every leaf l. This is (q2), with C = 55. QED

## 6. Conclusion

THEOREM 1. By 3.2, E = L_1/Y is the closure of an increasing isometric union of spaces E_n, where E_n^* is a space X(Tr_n,P,A_n), or X_0(Tr_n,P,A_n) if the constant 1 is counted in A. By the Proposition (and Lemma 4) all E_n^* have (Q) with the same eta(eps) and C (55 or 110). By Lemma 2, E^* has (Q); by Lemma 3, applied again and again, E^***, E^(5), ... have (Q). By Lemma 1 all duals of odd order have the DPP. Since a space has the DPP if its dual has it, E, E^**, E^(4), ... have it too. In particular {f in L_infinity : Haar coefficients vanish on A} = (L_1/Y)^* has the DPP. QED
THEOREM 2. The same with 3.3: E = F(V), E_n = F(V_n), E_n^* = Lip_0(V_n) isometric to a space X(Tr,P,A). QED
COMPLEX SCALARS: 3.4.
By-product (2.2): none of these spaces and none of their duals contains the l_2^n, n = 1,2,..., uniformly complemented.

## 7. Hostile rereading

(H1) Depth of the tree, number N of labels, sizes of the p_I. Quantities that depend on them: the floor al = eta/(8N), the bound for sigma_J, Ex S, the number of phases of an envelope. They are used only qualitatively (finiteness), except al, which enters only through N al/eta = 1/8 and 2N al = eta/4. The constants 55 and eta(eps) depend on nothing else (eta_0 in Lemma 6: only on L and e'). Example: eps = 1/2 gives L = 15.1, n_0 = 8, eta = 1.8 * 10^-8.
(H2) One constant for ALL J. (5.8) and (5.9) hold for every J and every path; no probability is used there. If J is untypical, Z_J can cross [2,3] arbitrarily often and the offset may reach the level 26; then chi switches the copying of M_J off, and the offset can only shrink. For such J nothing is claimed about g_J except membership in X and the norm.
(H3) Is something anticipated? t_0 and W depend on the future of the path, but they occur only in the analysis (5.5, 5.6). The processes v_i, s_i, R, u_J, G_J are adapted, so G_J is a true stochastic integral and (5.3) applies.
(H4) Where does the independence of J' come in? Only in Lemma 6, for a FIXED path, with a bound that is uniform in the path. Hence conditioning on lam = l afterwards is allowed. t_0, W and the partitions into intervals Q do not depend on J'.
(H5) The heart of the matter: a typical J' may have had bad moments (Z_{J'} > 2) long before the end. They are harmless: if such a moment lies before t_0, then during W the clock R runs through L units and multiplies the offset (whatever it was, it is <= 26) by at most exp(-2L/5). Bad moments in W itself are improbable: in W the total movement of the envelopes is limited by (a), and this allows a union bound over r_n intervals. r_n is controlled by the clock, not by N, by the depth or by the number of phases.
(H6) Slow movements of envelopes near 0 are not controlled by R (the gain is proportional to v dv); this is why Lemma 6 uses layers: layer n costs the factor 2^n in (a), but its summands are <= 2^-n, and the exponential inequality gives exp(-2^{n/2}). For the finitely many low layers Markov's inequality suffices, since eta is chosen after n_0.
(H7) Changes of sign and jumps. x_i can change sign only when z_i = 0, so s_i is continuous. There are no jumps, even for extremely unbalanced p_I. The conditional expectation given lam brings everything back to the leaves; it does not increase the sup norm, keeps x_k(lam), and (5.3) gives membership in X.
(H8) "Does the proof prove too much?" For nodes with many children one could use a Brownian motion with values in a higher-dimensional space; 5.2-5.6 would work, but (5.3) would fail: the increments of the x_i at a node would point in different directions, the coefficients chi phi, u_J q_i s_i/eta vary during the visit of the node, and the conditional expectation of the increment of G_J would not satisfy the linear conditions at this node. This agrees with the counterexample in 2.3. (It would fail even if at each node the increments of all elements of X were multiples of one function h_I on more than two children: the conditional expectation of an increment of G_J given the child need not be a multiple of h_I. With two children it is automatically a multiple of b_I, so a node outside A carries no condition, and at a node of A nothing moves.)
(H9) Infinite trees and w*-limits. The infinite objects occur only in Lemma 2 (union of the E_n). There, for given x_1..x_N in E^*, one takes limits of the 2^N functionals g_J^n; norm bounds and (q2) are preserved because (q2) is a system of finitely many inequalities for norms of finite linear combinations, and dual norms are lower semicontinuous. eta and C are the same for all n.
(H10) All duals. Lemma 2 gives E^*; Lemma 3 gives the bidual of every space with (Q), so E^***, E^(5), ...; duals of even order (including E) follow from the next dual. No ultraproducts of the spaces are needed.
(H11) Lemma 1: the functions gamma_w are weak* limits in L_infinity(Pi), not pointwise limits; only expectations against functions in L_1(Pi) and a.e. inequalities are used. The exceptional null set is a countable union, because Z is countable. (q2) is needed only for the pairs (x_k,y_k), but as an estimate in norm it does not involve the y_k; so the g_J may be chosen without knowing the y_k.
(H12) The constant function: Lemma 4. Base points: 3.3. Restriction "parallel composition only for equal terminal distances": used for d = d_i on Gr_i and for the equivalence f_1(t) = f_2(t) <=> c_root(f') = 0.
(H13) Smallest case: Tr = one leaf, X = reals, S = 0, W = {0}: g_J = phi(sum_J max(|x_j|,al)) sum_J x_j, and Lemma 6 is the law of large numbers for sum_{J'} |x_i|. Correct.
(H14) Numerical plausibility test (not part of the proof): random trees, discretized Brownian paths, 12 labels, several J, offsets up to about 3: the identities of Lemma 5 and of 5.4 hold up to errors that decrease roughly like the square root of the step.

## 8. Facts used from textbooks

Mazur's theorem; bounded pointwise null sequences in C(K) are weakly null; Hahn-Banach, Banach-Alaoglu; L_infinity = (L_1)^* and separability of L_1 of a countable product; the principle of local reflexivity (Lindenstrauss-Rosenthal); McShane's extension theorem and F(V)^* = Lip_0(V); for Brownian motion: strong Markov property, exit probabilities and mean exit time of an interval, Ito isometry, product rule when one factor is continuous of finite variation; Picard iteration for integral equations driven by continuous functions of finite variation; exponential Markov inequality.
