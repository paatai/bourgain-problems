# MODEL-2, target P035: all SCALAR tree models have the finite form (L) of the Dunford-Pettis property (DPP), uniformly

Written by the constructor (AI), 22 Dec 2026 (time stamp at the end). Not refereed, not covered by the audit. Checked by the author only.
ONLY MODELS: no case of P035 is decided here. Compared with MODEL.md the class of models is much larger, and the full property (L) of LOCAL-FORM.md is proved, not only its special case (L0). Theorem M of MODEL.md is contained in Theorem 1 (Y_K is the subspace {x(root) = 0} of a space M(T,W) with C_0 = 1, and x -> x - x(root) is a projection of norm <= 2).

Notation from LOCAL-FORM.md: admissible family, modulus, F-null, (F,G,delta)-system of length N, property (L). K is R or C.

## 1. The models and the results

T is a finite forest (finitely many rooted trees; every branch is finite). Every node Q that is not a leaf has a finite set ch(Q) of children, a probability vector p_Q on ch(Q) and a linear subspace W_Q of {w in K^{ch(Q)} : sum_{Q'} p_Q(Q') w(Q') = 0}.
M(T,W) is the space of all functions x on the nodes with (x(Q') - x(Q))_{Q' in ch(Q)} in W_Q for all Q which are not leaves. The norm is the maximum of |x| over the leaves.
x(Q) is a convex combination of the values of x at the leaves below Q. So |x(Q)| <= ||x|| for all nodes, and x -> x(Q) is a functional of norm <= 1.

OVERSHOOT CONSTANT. C_0 >= 1 is an overshoot constant for (T,W) if for all Q, all A in ch(Q) and all w in W_Q there is w* in W_Q with w* = w on A and max |w*| <= C_0 max_A |w| (w* = 0 if A is empty).
If only finitely many different spaces W_Q occur, there is such a constant: for each A take a linear right inverse of the restriction map W_Q -> W_Q|_A.

THEOREM 1. For all moduli F, G, all delta > 0 and all C_0 there is a number N such that no space M(T,W) with overshoot constant C_0 contains an (F,G,delta)-system of length N.

COROLLARY 2. Let (M_a)_{a in A} be a family of such spaces with a common overshoot constant. Then the l_inf-sum of the M_a has the DPP.

COROLLARY 3. Let H be a finite graph with two different vertices s, t, all edges of length 1/L, such that every edge lies on a path from s to t of length 1 and dist(s,t) = 1. Let H_0 be one edge of length 1 and let H_{K+1} arise from H_K if each edge is replaced by a copy of H, scaled by the length of the edge.
Let V be the union of the vertex sets of all H_K, with the path metric. Then Lip_0(V) has the DPP, and the spaces Lip_0(H_K) have the property (L) uniformly in K. Examples: the diamond graphs (H = 4-cycle) and the Laakso graphs.

## 2. Two lemmas on admissible families

LEMMA 4. Let F be admissible, gamma > 0 and i_0 in N. There are a finite set I in {i_0, i_0+1, ...} and a probability pi on I with pi(A) <= gamma for all A in F (pi(A) = pi(A cap I)).
Proof. Let I_r = {i_0,...,i_0+r}. If the lemma is false, then for every r and every probability pi on I_r there is A in F, A in I_r, with pi(A) > gamma. By the minimax theorem for finite games there is a probability sigma_r on the family of all A in F with A in I_r, such that sigma_r{A : i in A} >= gamma for all i in I_r.
Let sigma be a weak* cluster point of (sigma_r) in the probabilities on the compact space 2^N. The sets {A : i in A} and {A : A cap {1,...,m} in F} are open and closed. So sigma{A : i in A} >= gamma for all i >= i_0, and for sigma-almost all A every finite subset of A is in F. By admissibility sigma-almost all A are finite.
But sigma{A infinite} = sigma(limsup_i {A : i in A}) >= gamma by Fatou's lemma. Contradiction. QED

LEMMA 5. Let G be admissible, let I_1, I_2, ... be disjoint finite subsets of N with probabilities pi_j on I_j, and J = (i_1,i_2,...) with independent i_j of law pi_j. There is q such that there is NO map A_q from I_1 x ... x I_q to the subsets of {1,...,q} with
 {i_k : k in A_q(i_1,...,i_q)} in G always, and P(k in A_q) >= 3/4 for k = 1,...,q.
Proof. Suppose that there is such a map for every q. Let L_q be the law of (J, A_q(i_1,...,i_q)) on the compact space (prod I_j) x 2^N and L a weak* cluster point. As before L(k in A) >= 3/4 for all k, and L-almost surely all finite subsets of {i_k : k in A} are in G (this family is hereditary). So L-almost surely A is finite. But L(A infinite) >= 3/4 by Fatou's lemma. Contradiction. QED

## 3. Parameters

Given F, G, delta, C_0. Let T_0 = 6 + 3 C_0, C = T_0 + 2 = 8 + 3 C_0 and epsilon = min(1/8, delta/(8(2C+6))). For j = 1, 2, ... put

    kappa_j = rho_j = 2^{-j} epsilon,    S_j = 2(3 T_0 + 14)/(rho_j kappa_j),    gamma_j = min(rho_j, 2^{-j} epsilon / S_j).

Choose integers m_j > 2/kappa_j. By Lemma 4 choose finite sets I_1, I_2, ..., max I_j < min I_{j+1}, and probabilities pi_j on I_j with pi_j(A) <= gamma_j for all A in F_{m_j}.
Let m' > 2C/delta be an integer and let q be the number of Lemma 5 for G_{m'} and (I_j,pi_j). Put N = max I_q. These choices depend on F, G, delta, C_0 only.

Suppose that M(T,W) has the overshoot constant C_0 and contains an (F,G,delta)-system (x_i), (y_i) of length N. We construct a map A_q as in Lemma 5. This is a contradiction and proves Theorem 1.
By Hahn-Banach y_i is given by a measure v_i on the set of leaves with ||v_i|| <= 1. For every node Q we have {i <= N : |x_i(Q)| > kappa_j/2} in F_{m_j}, so

(3.1)   pi_j{i in I_j : |x_i(Q)| > kappa_j/2} <= gamma_j       for all nodes Q and all j.

The STAKE of a label i in I_j is s_i = S_j pi_j(i). By (3.1), for each node Q the sum of the stakes of all i in the union of the I_j (j <= q) with |x_i(Q)| > kappa_{j(i)}/2 is at most sum_j S_j gamma_j <= epsilon. Here j(i) is the index with i in I_{j(i)}.

## 4. Construction of the test function F = F_J

Fix J = (i_1,...,i_q), i_j in I_j. We identify J with the set {i_1,...,i_q}. S = sum_j x_{i_j}. We go down each tree and define F(Q) and at each node Q
 - a finite set O of OPEN BETS, labels i in I_1 u ... u I_q, i not in J, with coefficients c_i, |c_i| = s_i;
 - a MODE b in {0,1} (1: F follows S; 0: F does not follow S).
Put P = sum_{i in O} c_i x_i(Q) (open part), G = F(Q) - P, V = G - S(Q). So F = S + V + P.

START at a root Q: O is empty. If |S(Q)| <= 2, then F(Q) = S(Q) and b = 1. If |S(Q)| > 2, then F(Q) = 0 and b = 0.

WORK AT A NODE Q (F(Q) is given; only O, c, b change):
 (cl) Remove from O all i with |x_i(Q)| <= kappa_{j(i)}/2.
 Then apply the following rules as long as one of them applies.
 (a) If b = 1 and (|S(Q)| > 2 or |V| > 4), put b = 0.
 (b) If b = 0 and |S(Q)| <= 2 and |G| <= 1, put b = 1.
 (c) Let D = G, theta = 1 if b = 0, and D = V, theta = epsilon if b = 1. If (a), (b) do not apply, |D| > theta, and there is a label i in I_1 u ... u I_q, not in J and not in O, with |x_i(Q)| >= kappa_{j(i)}, take the smallest one and OPEN it: put it into O with c_i = s_i (D/|D|) conj(p)/|p|, p = x_i(Q).
 After (a) rule (b) does not apply (if |S| <= 2 and |V| > 4, then |G| > 2), and after (b) rule (a) does not apply (|V| <= 3). Rule (c) enlarges O. So the work ends.

MOVE from Q to its children Q':
    F(Q') = F(Q) + b w*(Q') + sum_{i in O} c_i (x_i(Q') - x_i(Q)),
where w* belongs to w = (S(Q') - S(Q))_{Q'} in W_Q and to the set A of GOOD children, those Q' with sum_{i in J} |x_i(Q') - x_i(Q)| <= 3. So |w*| <= 3 C_0. O, c, b are passed on to Q'.
All increments of F are in W_Q. So F is in M(T,W).

SIMPLE FACTS.
(4.1) At all times sum_{i in O} s_i <= epsilon and |P| <= epsilon. (After (cl) all i in O satisfy |x_i(Q)| > kappa_{j(i)}/2; use (3.1). A move does not change O, and |x_i| <= 1.)
(4.2) Opening a bet i replaces D by D - s_i |p| D/|D|, where s_i |p| <= epsilon < |D|. So |D| decreases by s_i |p| >= s_i kappa_{j(i)}. Closing a bet i changes G and V by c_i x_i(Q), of modulus <= s_i kappa_{j(i)}/2.
(4.3) A move with b = 0 does not change G. A move with b = 1 changes G by w*(Q'), and it does not change V if Q' is a good child.

Put g_i = s_i kappa_{j(i)}/2. A PHASE is a time interval (not necessarily maximal) on a path from a root to a leaf in which b is constant. Suppose that in a phase the moves do not change D (D = G if b = 0, D = V if b = 1). The bets that are open at the start of the phase have total stake <= epsilon, so their closings change |D| by at most epsilon altogether. A bet opened in the phase decreases |D| by at least 2 g_i, and its closing increases |D| by at most g_i. Hence at each time of the phase

(4.4)   |D| <= |D at the start| + epsilon - sum g_i,      sum over all openings in this phase up to this time.

BOUND. |F| <= C at all nodes. Proof. If b = 1 at the end of the work at Q, then |S(Q)| <= 2, |V| <= 4, so |G| <= 6, and |G| <= 6 + 3 C_0 = T_0 after the move. Then (cl) adds at most epsilon.
If the mode is still 1 at the end of the work, |G| <= 6 again. Otherwise rule (a) starts a phase with b = 0 and |G| <= T_0 + epsilon, and by (4.3), (4.4) |G| <= T_0 + 2 epsilon in this phase. (A phase with b = 0 that starts at a root has G = 0 at the start.) So |G| <= T_0 + 1 at all times and |F| <= |G| + |P| <= T_0 + 2 = C.

## 5. F_J is close to x_l at typical points

LEMMA 6. Let k <= q, l in I_k, and let w be a leaf. Let i_j (j <= q, j != k) be independent with laws pi_j, i_k = l and J = (i_1,...,i_q). Then |F_J(w) - x_l(w)| <= 4 epsilon with probability >= 1 - 2 epsilon.
Proof. Let Q_0, ..., Q_n = w be the path from the root to w. For j != k and i in I_j let e_i be the largest r with |x_i(Q_r)| >= kappa_j, and e_i = -infinity if there is none.
Let B_j be the set of all i in I_j with e_i > -infinity and pi_j{i' in I_j : e_{i'} > e_i} < rho_j. If B_j is not empty, let i_0 be an element with the smallest e_i. Then B_j is contained in {e_{i'} > e_{i_0}} u {e_{i'} = e_{i_0}}. The first set has measure < rho_j, the second <= gamma_j by (3.1) at the node Q_r, r = e_{i_0}. So pi_j(B_j) <= 2 rho_j.
Hence with probability >= 1 - 2 sum rho_j >= 1 - 2 epsilon no i_j (j != k) is in B_j. We assume this from now on. Let t = max_{j != k} e_{i_j}. At all nodes Q_r with r > t

(5.1)   sum_{j != k} |x_{i_j}(Q_r)| <= sum kappa_j <= epsilon,   |S(Q_r)| <= 1 + epsilon <= 3/2,   and Q_{r+1} is a good child of Q_r, because 2 + 2 epsilon <= 3.

CASE A: t = -infinity. Then (5.1) holds on the whole path. At the root F = S, b = 1, V = 0. No bet is opened because |V| <= epsilon, V stays 0 by (4.3), and b stays 1. So F(w) = S(w), and |F(w) - x_l(w)| <= epsilon.

CASE B: t >= 0. Let j_0 != k with e_{i_{j_0}} = t and Lambda = {i in I_{j_0} : e_i > t}. By assumption pi_{j_0}(Lambda) >= rho_{j_0}, and no element of Lambda is in J. In particular t < n. We look at the time from the arrival at Q_{t+1} on.
By (5.1) and (4.3) the moves do not change D in any phase, so (4.4) holds.
Number of phases. Rule (b) gives |V| <= 1 + 3/2, and in the phase with b = 1 that starts then |V| <= 5/2 + epsilon < 4, so rule (a) does not apply any more. So there are at most three maximal phases (b = 1, then 0, then 1; some of them may be missing).
At the arrival and at each later time |G| <= T_0 + 1 and |V| <= T_0 + 3. By (4.4) the sum of g_i over all openings in one phase is at most T_0 + 3 + epsilon, so over all openings after the arrival at Q_{t+1} it is at most 3 T_0 + 12.
Suppose that each i in Lambda is in O at the end of the work at the node Q_{e_i}. Then each i in Lambda was already open at the arrival at Q_{t+1}, or it was opened later. So sum_{i in Lambda} g_i <= epsilon + 3 T_0 + 12 < 3 T_0 + 14. But sum_{i in Lambda} g_i = S_{j_0} pi_{j_0}(Lambda) kappa_{j_0}/2 >= S_{j_0} rho_{j_0} kappa_{j_0}/2 = 3 T_0 + 14. Contradiction.
So there is i in Lambda which is not in O at the end of the work at Q_r, r = e_i > t. Since |x_i(Q_r)| >= kappa_{j_0} and rule (c) does not apply, |D| <= theta. If b = 0, then |G| <= 1 and |S| <= 2, and rule (b) would apply. So b = 1 and |V| <= epsilon at this time.
From then on, as long as b = 1, (4.4) (for the time interval that starts now) gives |V| <= 2 epsilon; so rule (a) never applies, b = 1 until the end and |V| <= 2 epsilon at w. With (4.1) and (5.1): |F(w) - x_l(w)| <= sum_{j != k} |x_{i_j}(w)| + |V| + |P| <= 4 epsilon. QED

PROOF OF THEOREM 1. By Lemma 6 and |F_J| <= C, |x_l| <= 1 we have E |F_J(w) - x_l(w)| <= 4 epsilon + 2 epsilon (C+1) = (2C+6) epsilon <= delta/8 for every leaf w, every k and every l in I_k (expectation over i_j, j != k).
Integration with respect to |v_l| (a finite sum) and then over l = i_k with law pi_k gives E |<F_J,y_{i_k}> - <x_{i_k},y_{i_k}>| <= delta/8. Since |<x_{i_k},y_{i_k}>| >= delta, P(|<F_J,y_{i_k}>| >= delta/2) >= 3/4 for every k <= q.
Let A_q(J) = {k <= q : |<F_J,y_{i_k}>| >= delta/2}. Since F_J/C is in the unit ball and delta/(2C) > 1/m', the set {i_k : k in A_q(J)} is in G_{m'}. So A_q has the two properties that are excluded by Lemma 5. QED

## 6. Proof of the corollaries

COROLLARY 2. Let E_0 be the c_0-sum of the M_a. All M_a have finite dimension, so E_0^{**} is the l_inf-sum. By Step 1 in LOCAL-FORM.md (valid for every Banach space) it is enough to prove (L) for E_0. Let (x_i), (y_i) be an (F,G,delta)-system of length N in E_0. For a finite set B of indices let R be the restriction to the coordinates in B.
If B is large, |<R x_i,y_i>| >= delta/2 for all i <= N. (R x_i) is F-null and (y_i o R) is G-null in the sum over B, because <R x_i,u> = <x_i,u o R> and <f,y_i o R> = <Rf,y_i>. The finite l_inf-sum over B is a space M(T,W), T the union of the forests. So N is smaller than the number of Theorem 1 for F, G, delta/2, C_0. QED

COROLLARY 3. We orient the edges of H from s to t (each edge lies on a shortest path from s to t). For a function f on the vertices of H_K and an edge e of H_r, r <= K, let x(e) = (f(e^+) - f(e^-))/|e|. The edges of all generations form a tree; the children of e are the edges e' of the copy of H that replaces e.
On each directed path of length 1 from s to t in H the mean of the numbers x(e') is x(e). So (x(e') - x(e))_{e'} is in W_H = {w : the sum of w over each directed path from s to t is 0}. Conversely each x with increments in W_H comes from a function f, unique up to a constant: two directed paths from s to a vertex v give the same sum, because both can be continued by the same path from v to t.
The mean over all these paths gives a probability vector p > 0 on the edges with sum p w = 0 on W_H. The Lipschitz constant of f is the maximum of |x(e)| over the edges of H_K, because the metric is a path metric. So Lip_0(H_K) is isometric to M(T_K,W_H), and there is one overshoot constant for all K. This gives the second statement.
Let E be the l_inf-sum of the Lip_0(H_K). f -> (f restricted to H_K)_K is an isometric embedding of Lip_0(V) into E, and (f_K)_K -> (v -> lim_{K -> U} f_K(v)), U a free ultrafilter, is a left inverse of norm 1. So Lip_0(V) is complemented in E and has the DPP by Corollary 2. QED

## 7. Remarks

7.1 What is used: (i) the values are SCALARS, so a bet on any active label moves F in the wanted direction; (ii) the multipliers b and c_i are predictable and otherwise free, because W_Q is a linear space and there is no condition between neighbouring nodes.
7.2 In Lip(R^d), d >= 2, both points fail: the gradient is a vector, and the multipliers must be replaced by smooth cut-off functions, which give errors in the direction of their gradients. In H^inf(D^d), H^inf(B_d) the values are scalars, but cut-offs give errors that have to be corrected by a d-bar argument. So Theorem 1 does not decide any case of P035.
7.3 The spaces in Corollary 3 are spaces of Lipschitz functions on metric spaces that are not 1-dimensional in the topological or metric sense, but the "gradient" of a function is a scalar. We did not search the literature for the DPP of these spaces.
7.4 The idea is Doob's upcrossing strategy, applied to the labels that are NOT chosen in J: an active label becomes inactive later, and this gives a sure gain. For a randomly chosen J such labels exist after the last activity of J, at most points.
Time stamp: 22 Dec 2026, 18:13 UTC.
