# PCP-PARTIAL-5 — P003, PCP version: there is no uniform constant for one step (the statement 𝔽(K) of PCP-PARTIAL-4 is false for every K)

Status: found 22 Dec 2026, 18:30-18:47 UTC, written 18:51-18:57 UTC, Sections 1-5 re-read once line by line 19:02-19:06 UTC (no error found), Section 6 rewritten 19:06 UTC and re-read once. By the constructor (AI). NOT AUDITED. No literature search. The PCP version of the problem stays OPEN.
Notation as in `PCP-PARTIAL-3-v2.md` (k-null, bc(E)). Real scalars. C, C_5, C_6, ... and c_5, c_7, ... are absolute positive constants. g = (g_j) is a vector of independent standard Gaussian variables, γ a standard Gaussian vector in ℝ^d. |x|, |x|_1 are the Euclidean norm and the l_1-norm.

## 1. Statement

**Theorem U.** For every K >= 1 there are k in ℕ and η > 0 such that for every k' in ℕ there are a finite-dimensional normed space F and a finite k'-null set W ⊂ B_F with the following property.
If N in ℕ, E is a subspace of Z = F ⊕_1 l_1^N, J ⊂ W is k-null, and dist((w,0),E) <= η for all w in J, then bc(E) > K.

Meaning. In all positive results of this project player II wins the game 𝔾_C(A,y,k,η) in one round with a constant C that does not depend on k and η, and Theorem 1 needs one constant C for all steps. Theorem U says that for general k'-null families such a constant does not exist, not even with the help of l_1^N-vectors, and however large k' is. It does not give a counterexample: for the families W below the constant C = 1/c (c = c(K) from Section 2) is enough, because F is (1/c)-isomorphic to l_1^M.

**Where it comes from.** W consists of differences (e_t-e_t')/2, where tt' runs through the edges of a sparse graph Γ of large chromatic number on the leaves of a tree. The norm has a term c|x|_1, which forces a k-null part J of W (k >= 1/c) to be large; a large set of leaves contains all directions of a random polytope at some node of the tree; and random polytopes have few operators (Gluskin, Szarek, Mankiewicz).

## 2. The space F and the set W

Let d, q, h in ℕ, q even, 0 < c <= 1. Nodes: the finite sequences s in [q]^i, 0 <= i <= h; leaves: Λ = [q]^h, M = q^h. For an inner node s (i < h) and j in [q] let T_{s,j} be the set of the leaves that extend (s,j). For x in ℝ^Λ and T ⊂ Λ let x(T) = sum_{t in T} x_t.
For every inner node s let u^s_1,...,u^s_q be independent random points with the uniform distribution on the sphere S^{d-1}, all independent. G^s is ℝ^d with the unit ball conv{±u^s_1,...,±u^s_q}. Put
Q_s x = sum_j x(T_{s,j}) u^s_j,  |||x||| = max( max_s ||Q_s x||_{G^s}, c|x|_1 ),  F = (ℝ^Λ, |||.|||).
Then c|x|_1 <= |||x||| <= |x|_1, ||Q_s : F -> G^s|| <= 1, and Q_s e_t = u^s_j if t is in T_{s,j}, Q_s e_t = 0 if t does not extend s.

(a) Let τ_1,...,τ_n be different nodes of level 1, t_a a leaf that extends τ_a, and ē_τ the average of the e_t over all leaves t that extend τ. Then |||(1/n) sum_a (e_{t_a} - ē_{τ_a})||| <= 2/n + 2c.
[For the root s, Q_s(e_{t_a}-ē_{τ_a}) = 0. A node s of level >= 1 extends at most one τ_a, so ||Q_s(...)|| <= 2/n.]
(b) Let s be an inner node, I ⊂ [q], t_j in T_{s,j} for j in I, b in ℝ^I, sum b_j = 0, sum b_ju^s_j = 0. Then |||sum b_je_{t_j}||| <= max_j|b_j| + c|b|_1.
[Q_s gives 0; a node before s gives (sum b_j)u = 0; a node that extends (s,j) gives at most |b_j|; all other nodes give 0.]

**Graph.** For r in ℕ there are ε_0 = ε_0(r) > 0 and q_0(r), such that for all q >= q_0(r) and h >= 2 there is a graph Γ on Λ with
(G1) χ(Γ) > r; (G2) every set of at most ε_0M leaves spans a 4-colourable graph; (G3) the neighbours of every leaf extend different nodes of level 1.
[Random graph with edge probability D/M, D = 8r^2. Independent sets with M/(2r) elements: expected number <= 2^M exp(-(D/M)(M/2r)^2/2 (1-o(1))) -> 0. Sets of a <= ε_0M vertices with >= 2a edges: expected number <= sum_a (e^3aD^2/(16M))^a -> 0 if ε_0 = 8/(e^3D^2); so all subgraphs on <= ε_0M vertices are 3-degenerate. The expected number of the leaves with two neighbours below one node of level 1 is <= MD^2/(2q) <= M/(16r) for q >= 8rD^2. Delete all edges at these leaves; then independent sets have <= M/(2r)+M/(4r) < M/r elements with positive probability.]

W = {(e_t-e_t')/2 : tt' an edge of Γ} ⊂ B_F.
(c) If r = (k'+1)^{k'}, then W is k'-null. [For f_1,...,f_{k'} in B_{F^*} divide [-1,1] into k'+1 intervals of equal length and colour t by the intervals of f_l(e_t), l <= k'. Some edge has both ends in one class, so |f_l(e_t-e_t')/2| < 1/k' for all l.]
(d) If J ⊂ W is k-null and k >= 1/c, then the graph Γ_J of the edges tt' with (e_t-e_t')/2 in J has χ(Γ_J) > 2^k. [Otherwise there are sign vectors ε^1,...,ε^k in {±1}^Λ such that every edge of Γ_J is separated by one of them. The functionals cε^l are in B_{F^*} and max_l |cε^l(w)| = c >= 1/k for w in J.]

## 3. The lemma on random polytopes

**Lemma R.** Let K_1 >= 1 and 0 < θ <= 1. There are c_1 in ℕ and β_0, ρ_1, κ_0 > 0 such that for all large d the following holds. Let q = 2c_1d, N_0 = c_1d, let u_1,...,u_q, u'_1,...,u'_q be independent and uniformly distributed on S^{d-1}, and let G, G' be ℝ^d with the unit balls conv{±u_i}, conv{±u'_i}.
For I ⊂ [q] with #I = N_0 let S(b) = sum_{j in I} b_ju_j (b in ℝ^I) and H_0 = {b in ℝ^I : sum b_j = 0, S(b) = 0}. With probability >= 1-e^{-κ_0d} we have for all such I:
(R0) E||S(g)||_G >= β_0N_0.
(R1) If A : ℝ^I -> G is linear, ||Ae_j||_G <= K_1 for j in I, and ||Ab||_G <= ρ_1|b|_1 for b in H_0, then there is λ in [-K_1,K_1] with E||A(g)-λS(g)||_G <= θβ_0N_0.
(R2) If A : ℝ^I -> G' is linear, ||Ae_j||_{G'} <= K_1 for j in I, and ||Ab||_{G'} <= ρ_1|b|_1 for b in H_0, then E||A(g)||_{G'} <= θβ_0N_0.
(R3) If R : ℝ^I -> l_1^{N'} is linear (N' arbitrary), |Re_j|_1 <= K_1 for j in I, and |Rb|_1 <= ρ_1|b|_1 for b in H_0, then E|R(g)|_1 <= θβ_0N_0.

The proof is in Section 5.

## 4. Proof of Theorem U

**Choice of the parameters.** Let K >= 1. Put K_1 = 3(K+1), θ = 1/(30(K+1)), and take c_1, β_0, ρ_1, κ_0 from Lemma R. Put r_1 = min(ρ_1/(4(K+1)), θβ_0/6, 1/3), c = η = r_1/8, and let k >= 2 be an integer with k >= 1/c and 2·2^{-k} <= r_1/8. Put n = 2^k. So k and η depend only on K, and 2η + 2/n + 2c < r_1.
Let k' be given. Put r = (k'+1)^{k'}, ε_0 = ε_0(r), q = 2c_1d, N_0 = c_1d and h = ⌈n log_2 q + log_2(1/ε_0)⌉+1, with d so large that q >= q_0(r) and all the statements "for large d" below hold. As h log q <= C(K,k')(log q)^2, the number of pairs of nodes, at most q^{2h}, is much smaller than e^{κ_0d} and than e^{√d/2}/q^2. So with positive probability
(E1) the conclusions of Lemma R hold for u = u^s, u' = u^{s'} for all inner nodes s ≠ s'; (E2) |<u^s_i,u^s_j>| <= d^{-1/4} for all s and i ≠ j. [P(|<u_i,u_j>| > t) <= 2e^{-dt^2/2}.]
We fix such points and the graph Γ. By (c), W is k'-null. Suppose that J ⊂ W is k-null, that dist((w,0),E) <= η for w in J, and that bc(E) <= K. We look for a contradiction. We write x for (x,0) in Z.

**Step 1 (many leaves are close to each other modulo E).** By (d), χ(Γ_J) > n. Let Γ'' be a minimal subgraph of Γ_J with χ(Γ'') = n+1. Then every vertex of Γ'' has at least n neighbours in Γ''. As n+1 >= 5, by (G2) the vertex set V'' of Γ'' has more than ε_0M elements.
Let π : Z -> Z/E be the quotient map. For an edge tt' of Γ'' we have ||π(e_t)-π(e_t')|| <= 2η. Let t be in V'' and let t_1,...,t_n be neighbours of t in Γ''. By (G3) they extend different nodes τ_1,...,τ_n of level 1. By (a)
||π(e_t) - (1/n)sum_a π(ē_{τ_a})|| <= 2η + 2/n + 2c < r_1.
There are at most q^n sequences (τ_a). So there is S' ⊂ V'' with #S' > ε_0q^{-n}M and ||π(e_t)-π(e_{t'})|| < 2r_1 for all t,t' in S'. By the choice of h, #S' > 2^{-h}M = (q/2)^h. So there is an inner node s such that S' meets T_{s,j} for more than q/2 numbers j. [Otherwise at most (q/2)^i nodes of level i are extended by elements of S', by induction on i.] We fix such an s, a set I of N_0 = q/2 such j, and t_j in S' ∩ T_{s,j} for j in I. Let u_j = u^s_j, G = G^s, and S, H_0 as in Lemma R.

**Step 2 (the vectors v_j in E).** For i,j in I there is v_{ji} in E with ||v_{ji}-(e_{t_j}-e_{t_i})|| <= 2r_1. Let v_j = N_0^{-1} sum_{i in I} v_{ji}, ē = N_0^{-1} sum_{i in I} e_{t_i} and v(b) = sum_{j in I} b_jv_j in E. Then ||v_j|| <= 3 and
(1) ||v(b) - (sum b_je_{t_j} - (sum b_j)ē)|| <= 2r_1|b|_1 for b in ℝ^I.
Let Q : Z -> G, Q(x,a) = Q_sx; ||Q|| <= 1. By (1), ||Qv(b)-S(b)||_G <= |sum b_j| + 2r_1|b|_1. As E|sum g_j| <= √N_0 and 2r_1 <= θβ_0/3, for large d
(2) E||Qv(g)-S(g)||_G <= θβ_0N_0.
For b in H_0 we have b_j = <u_j,b_ju_j> = -sum_{i≠j} b_i<u_j,u_i>, so |b_j| <= d^{-1/4}|b|_1 by (E2). By (b) and (1), for large d
(3) ||v(b)|| <= (d^{-1/4}+c+2r_1)|b|_1 <= 4r_1|b|_1 <= (ρ_1/(K+1))|b|_1 for b in H_0.

**Step 3 (a projection with a middle eigenvalue).** Let P_0 = 0, P_1,...,P_m = Id_E be the partial sum projections of a basis of E with ||P_i|| <= K. The operators A_i = QP_iv : ℝ^I -> G satisfy ||A_ie_j||_G <= 3K <= K_1 and, by (3), ||A_ib||_G <= ρ_1|b|_1 on H_0. By (R1) there are λ_i in [-K_1,K_1] with E||A_i(g)-λ_iS(g)||_G <= θβ_0N_0. For i = 0 we can take λ_0 = 0, and for i = m we can take λ_m = 1 by (2).
A_i-A_{i-1} has rank <= 1, so it has the form b -> <b,z>x, and |z_j| ||x||_G <= 6K for all j. So E||(A_i-A_{i-1})(g)||_G <= |z| ||x||_G <= 6K√N_0. With (R0),
|λ_i-λ_{i-1}| β_0N_0 <= |λ_i-λ_{i-1}| E||S(g)||_G <= 2θβ_0N_0 + 6K√N_0,
so |λ_i-λ_{i-1}| <= 1/3 for large d (θ <= 1/60). Hence there is i with λ = λ_i in [1/3,2/3]. Let P = P_i.

**Step 4 (the part a').** Let a' = Pv - λv : ℝ^I -> E. From P^2 = P we get (P-(1-λ))(P-λ) = λ(1-λ)Id_E, so (P-(1-λ))a'(b) = λ(1-λ)v(b). As λ(1-λ) >= 2/9,
||v(b)|| <= (9/2)(K+1)||a'(b)|| for all b in ℝ^I.
With (2) and (R0), E||v(g)|| >= E||Qv(g)||_G >= E||S(g)||_G - θβ_0N_0 >= (1-θ)β_0N_0. So
(4) E||a'(g)|| >= (1-θ)β_0N_0/(4.5(K+1)) >= β_0N_0/(5(K+1)).

**Step 5 (upper estimate of a').** We have ||a'(e_j)|| <= 3(K+1) = K_1 and ||a'(b)|| <= (K+1)||v(b)|| <= ρ_1|b|_1 for b in H_0. Write a'(b) = (x(b),y(b)) with x(b) in F, y(b) in l_1^N. Then
||a'(b)|| <= max_{s'}||Q_{s'}x(b)||_{G^{s'}} + |R(b)|_1, R(b) = (c x(b), y(b)) in l_1^{Λ∪[N]},
and all the maps A^{s'} = Q_{s'}x and R satisfy the hypotheses of Lemma R, because ||Q_{s'}x(b)|| <= ||a'(b)|| and |R(b)|_1 = c|x(b)|_1+|y(b)|_1 <= ||a'(b)||.
By (R3), E|R(g)|_1 <= θβ_0N_0. For s' ≠ s, (R2) gives E||A^{s'}(g)|| <= θβ_0N_0. For s' = s we have A^s = Qa' = A_i-λQv, so E||A^s(g)||_G <= E||A_i(g)-λS(g)||_G + E||S(g)-Qv(g)||_G <= 2θβ_0N_0.
Each function b -> ||A^{s'}(b)|| has the Lipschitz constant sup_f(sum_j f(A^{s'}e_j)^2)^{1/2} <= K_1√N_0 for the Euclidean norm. By Gaussian concentration and as there are at most q^h nodes,
E max_{s'}||A^{s'}(g)|| <= 2θβ_0N_0 + C K_1(N_0h log q)^{1/2} <= 3θβ_0N_0 for large d.
Together E||a'(g)|| <= 4θβ_0N_0 = (4/30)β_0N_0/(K+1). This contradicts (4). ∎

**Remark.** The proof uses of the sup-type tree norm only (a), (b), ||Q_s|| <= 1, and the fact that the part a' (which is invisible at the node s) is small in the Gaussian mean. So l_1^N can be replaced by any space for which (R3) holds.

## 5. Proof of Lemma R

We identify functionals on ℝ^d with vectors. B_{G^*} = {f : |<f,u_i>| <= 1 for all i}. Always c_1 >= C_6, q = 2c_1d, N_0 = c_1d.

**5.1 Facts about the points.** With probability >= 1-e^{-d} we have, for (u_i) and for (u'_i),
(P1) sum_{j in I_1} |<y,u_j>+α| >= c_5 #I_1 (|y|/√d + |α|) for all I_1 ⊂ [q] with #I_1 >= q/5, y in ℝ^d, α in ℝ; and sum_{j<=q} <y,u_j>^2 <= C_5(q/d)|y|^2 for all y.
[The second part is standard (net of S^{d-1}, Bernstein). First part: let |y|^2/d+α^2 = 1 and ξ_j = |<y,u_j>+α|. The density of √d<y/|y|,u_j> is at most 1. If |y| >= √d/20, then P(ξ_j < c_7) <= 40c_7; if |y| < √d/20, then |α| > 0.99 and P(ξ_j < 0.09) <= (1/400)/0.81. So P(ξ_j < c_7) <= 1/100 for a small c_7. Hence P(#{j : ξ_j < c_7} >= q/20) <= (20e/100)^{q/20} <= e^{-0.03q}. Use a net of e^{C d} pairs (y,α); if (y,α), (y°,α°) are so close that |y-y°|^2 <= c_8d, |α-α°| <= c_7/4, then |<y-y°,u_j>| >= c_7/4 for at most q/40 numbers j, by the second part. So ξ_j < c_7/2 for at most q/10 numbers j, for all (y,α).]
Consequences: (P2) (c_5/√d)B_2^d ⊂ B_G ⊂ B_2^d, so |f| <= √d/c_5 for f in B_{G^*}, and |x| <= ||x||_G <= (√d/c_5)|x|. The same for G'.
(P3) (no probability) Let x_1,...,x_q be in B_2^p, C_9 log(2+2q/p) <= p. Then (vol conv{±x_i}/vol B_2^p)^{1/p} <= C_9 (log(2+2q/p)/p)^{1/2}. [Maurey's lemma: the hull is covered by the balls of radius R^{-1/2} around the averages of R elements of {±x_i}; their number is at most (e(2q+R)/R)^R; take R about p/log(2+2q/p).]

**5.2 Proof of (R0).** S(g) is Gaussian with covariance >= c_5^2(N_0/d)Id, by (P1) and Cauchy-Schwarz. So E||S(g)||_G >= c_5√c_1 E||γ||_G. By (P3) with p = d, P(||γ||_G <= t) <= (2π)^{-d/2}t^d vol(B_G) <= (C t(log(2+4c_1))^{1/2}/d)^d. So E||γ||_G >= c_{10}d/(log(2+4c_1))^{1/2}, and (R0) holds with β_0 = c_{11}/(c_1 log(2+4c_1))^{1/2}.

**5.3 Proof of (R3).** Let L = H_0^⊥ = {(<y,u_j>+α)_{j in I}}, Π the orthogonal projection of ℝ^I onto L. By (P1), |z| <= (C_12/√N_0)|z|_1 for z in L. Let r_τ in ℝ^I be the rows of R. Then sum_τ|r_τ|_1 = sum_j|Re_j|_1 <= K_1N_0, and
(2/π)^{1/2} sum_τ|(1-Π)r_τ| = E|R(1-Π)g|_1 <= ρ_1E|(1-Π)g|_1 <= ρ_1N_0.
|Πr_τ| <= (C_12/√N_0)|Πr_τ|_1 <= (C_12/√N_0)|r_τ|_1 + C_12|(1-Π)r_τ|. So E|R(g)|_1 <= sum_τ|r_τ| <= C_12K_1√N_0 + 2(1+C_12)ρ_1N_0 <= θβ_0N_0 if ρ_1 <= θβ_0/(4(1+C_12)) and d is large. ∎

**5.4 The operator T.** Now let Ĝ be G or G', û_i = u_i or u'_i, and let A : ℝ^I -> Ĝ be as in (R1) or (R2). For f in B_{Ĝ^*} let a_f = (<f,Ae_j>)_{j in I}, so |a_f|_∞ <= K_1. With z = (1-Π)a_f in H_0 we have |z|^2 = <a_f,z> = <f,Az> <= ρ_1|z|_1 <= ρ_1√N_0|z|. So |(1-Π)a_f| <= ρ_1√N_0.
Πa_f is in L, so Πa_f = (<T^*f,u_j>+<f,w_0>)_j with a linear operator T on ℝ^d and w_0 in ℝ^d (the representation is unique by (P1)). So
(5) Ae_j = Tu_j + w_0 + δ_j (j in I), sum_{j in I}<f,δ_j>^2 <= ρ_1^2N_0 for all f in B_{Ĝ^*}.
From (P1) and |Πa_f|_1 <= √N_0|a_f| <= K_1N_0 we get |T^*f| <= (K_1/c_5)√d and |<f,w_0>| <= K_1/c_5 for f in B_{Ĝ^*}.

**Claim.** Let β in (0,1/2), τ_0 = K_1√β, κ = K_1β^2/C_17, m = ⌈(K_1/κ)^2⌉, c_1 = ⌈40(2m+1)/β⌉+C_6, c_3 = c_13(β/log(2+16c_1/β))^{1/2}, ρ_1 <= κc_3/4. If d is large, then with probability >= 1-2e^{-d} the following holds for all I and A: there is λ in [-K_1,K_1] (λ = 0, if Ĝ = G') such that T-λ has fewer than βd singular values >= τ_0.

**5.5 The claim implies (R1) and (R2).** A(g)-λS(g) = (T-λ)S(g) + (sum g_j)w_0 + sum g_jδ_j. We have ||w_0||_Ĝ <= K_1/c_5, so the second term has mean norm <= K_1√N_0/c_5. By (5), the vectors (<f,δ_j>)_j, f in B_{Ĝ^*}, lie in a ball of radius ρ_1√N_0 of a subspace of dimension <= d; so E||sum g_jδ_j||_Ĝ <= ρ_1(N_0d)^{1/2} = ρ_1N_0/√c_1.
The covariance of S(g) is <= 2C_5c_1Id, so E||(T-λ)S(g)||_Ĝ <= (2C_5c_1)^{1/2}E||(T-λ)γ||_Ĝ. Let P_1 be the orthogonal projection onto the span of the right singular vectors of T-λ for the singular values >= τ_0; rank P_1 < βd. By (P2), E||(T-λ)(1-P_1)γ||_Ĝ <= (√d/c_5)τ_0√d. And E||(T-λ)P_1γ||_Ĝ = E sup_f<P_1(T-λ)^*f,γ> <= sup_f|(T-λ)^*f| (βd)^{1/2} <= (2K_1/c_5)√β d.
As d = N_0/c_1, altogether
E||A(g)-λS(g)||_Ĝ <= (N_0/√c_1)( C K_1√β + ρ_1 ) + C K_1√N_0.
This is <= θβ_0N_0 = θc_11N_0/(c_1 log(2+4c_1))^{1/2} for large d, if (C K_1√β + ρ_1)(log(2+4c_1))^{1/2} <= θc_11/2. By the definitions log(2+4c_1) <= C log(1/β) for small β, so this is true if β is small enough (depending on K_1, θ) and then ρ_1 is small enough. This fixes β, and then κ, m, c_1, β_0, c_3, ρ_1.

**5.6 Proof of the claim, deterministic part.** Assume (P1) for (u_i) and (u'_i).
*(i) The errors δ_j are small on a large subspace.* Let V'' be a subspace of ℝ^d with p = dim V'' >= βd/4 and let r = max{|f| : f in V''∩B_{Ĝ^*}}. The polar set of V''∩B_{Ĝ^*} in V'' is P_{V''}B_Ĝ, so P_{V''}B_Ĝ ⊃ (1/r)B_{V''}, and by (P3) 1/r <= C_9(log(2+2q/p)/p)^{1/2}, that is, r >= c_3√d. So we find successively orthogonal vectors f_1,...,f_{p'} in B_{Ĝ^*} with |f_a| = c_3√d and p' >= (1-β/4)d. Let V' be their span and P_{V'} the orthogonal projection. By (5)
sum_{j in I}|P_{V'}δ_j|^2 = sum_a sum_j <f_a,δ_j>^2/(c_3^2d) <= (ρ_1/c_3)^2N_0 <= κ^2N_0/16.
So |P_{V'}δ_j| <= κ for all j in a set I_1 ⊂ I with #I_1 >= 0.9N_0.
*(ii) Few vertices.* As Ae_j is in K_1conv{±û_i} and |û_i| = 1, by Maurey's lemma there is an average a_j of m elements of {±K_1û_i} with |Ae_j-a_j| <= K_1/√m <= κ. Let Σ_j be the set of the indices i that occur; #Σ_j <= m. With (5)
(6) |P_{V'}(Tu_j+w_0) - P_{V'}a_j| <= 2κ for j in I_1.
*(iii) Size of P_{V'}T.* |a_j| <= K_1, so |P_{V'}(Tu_j+w_0)| <= 2K_1 for j in I_1. For an orthonormal basis (z_a) of V', (P1) and Cauchy-Schwarz give
4K_1^2#I_1 >= sum_a sum_{j in I_1}(<T^*z_a,u_j>+<z_a,w_0>)^2 >= c_5^2#I_1 sum_a(|T^*z_a|^2/d+<z_a,w_0>^2).
So the Hilbert-Schmidt norm of P_{V'}T is <= (2K_1/c_5)√d, and |P_{V'}w_0| <= 2K_1/c_5.
*(iv) Nets.* For 0 < t <= r the set {R : ||R||_{HS} <= r√d} has a t-net for the operator norm with at most (C r/t)^{d^2} elements. [Volumes: tB_{op} ⊂ t√d B_{HS}, and vol(B_{op})^{1/d^2} >= c√d vol(B_{HS})^{1/d^2}, because the norm of a Gaussian d×d matrix is <= 3√d with probability >= 1/2.] So there are nets 𝒯, 𝒬, 𝒲 with at most (C_14K_1/κ)^{d^2}, (C_14K_1/κ)^{d^2}, (C_14K_1/κ)^d elements, such that for all data as above there are R in 𝒯, Q° in 𝒬, w° in 𝒲 with ||R-P_{V'}T||_{op} <= κ, ||Q°-P_{V'}||_{op} <= κ/K_1, |w°-P_{V'}w_0| <= κ. With (6)
(7) |Ru_j + w° - Q°a_j| <= 5κ for j in I_1.

**5.7 Small balls.** Let u be uniformly distributed on S^{d-1}, let R' be a d×d matrix with at least p singular values >= τ, p <= d-2, w in ℝ^d and t > 0. Then P(|R'u+w| <= t) <= ((t/τ)(ed/p)^{1/2})^p.
[Let x_1,...,x_p and z_1,...,z_p be right and left singular vectors for singular values s_a >= τ. The event implies sum_a(s_a<x_a,u>+<z_a,w>)^2 <= t^2. So the vector (<x_a,u>)_a lies in an ellipsoid of volume <= (t/τ)^p vol(B_2^p) <= (t/τ)^p(2πe/p)^{p/2}, and its density is at most Γ(d/2)/(π^{p/2}Γ((d-p)/2)) <= (d/2π)^{p/2}.]

**5.8 Proof of the claim, probabilistic part.** *Case Ĝ = G'.* Suppose that T has at least βd singular values >= τ_0. As rank(1-P_{V'}) <= βd/4, P_{V'}T has at least 3βd/4-1 singular values >= τ_0, so R has at least 3βd/4-1 singular values >= τ_0-κ >= τ_0/2. Let U_j = Q°(span{u'_i : i in Σ_j}), dim U_j <= m. For large d the matrix (1-P_{U_j})R has at least βd/2 singular values >= τ_0/2, and (7) gives |(1-P_{U_j})(Ru_j+w°)| <= 5κ for j in I_1.
Fix the points u'_i, and fix R, Q°, w°, I_1 and the sets Σ_j (j in I_1). Then these events are independent for different j, and by 5.7 (p = ⌈βd/2⌉, t = 5κ, τ = τ_0/2) each of them has probability <= (C_16κ/(τ_0√β))^{βd/2} = (C_16β/C_17)^{βd/2}. The number of the choices of (R,Q°,w°,I_1,(Σ_j)) is at most (C_14K_1/κ)^{3d^2}2^q(q+1)^{mq} = (C_14C_17/β^2)^{3d^2}e^{O(d log d)}.
If C_17 is a large absolute constant and β <= 1/C_17, then C_16β/C_17 <= β and C_14C_17/β^2 <= β^{-4}. So the probability that the case occurs for some I and A is at most
β^{(βd/2)(0.9c_1d) - 12d^2}e^{O(d log d)} <= e^{-d} for large d, because 0.45βc_1 >= 18.
*Case Ĝ = G.* Suppose that for every λ in [-K_1,K_1] the matrix T-λ has at least βd singular values >= τ_0. Now a_j = α_ju_j + a'_j with a'_j in span{u_i : i in Σ_j\{j}} and α_j in {iK_1/m : i = -m,...,m}. (7) says |(R-α_jQ°)u_j + w° - Q°a'_j| <= 5κ for j in I_1. As before P_{V'}(T-α_j) has at least 3βd/4-1 singular values >= τ_0, and ||R-α_jQ°-P_{V'}(T-α_j)||_{op} <= 2κ <= τ_0/2.
Consider the directed graph on I_1 with the arrows j -> i for i in Σ_j∩I_1, i ≠ j. All out-degrees are <= m, so the graph is (2m+1)-colourable and there is I_2 ⊂ I_1 with #I_2 >= #I_1/(2m+1) and Σ_j∩I_2 ⊂ {j} for j in I_2. Fix R, Q°, w°, I_2, (Σ_j,α_j)_{j in I_2} and the points u_i with i not in I_2. Then the spaces U_j = Q°(span{u_i : i in Σ_j\{j}}), j in I_2, are fixed, and the events |(1-P_{U_j})((R-α_jQ°)u_j+w°)| <= 5κ, j in I_2, are independent, each of probability <= (C_16κ/(τ_0√β))^{βd/2} <= β^{βd/2}. The number of choices is at most β^{-12d^2}e^{O(d log d)}. So the probability of this case is at most
β^{(βd/2)(0.9c_1d/(2m+1)) - 12d^2}e^{O(d log d)} <= e^{-d} for large d, because 0.45βc_1/(2m+1) >= 18.
This proves the claim, and with 5.2, 5.3 and 5.5 Lemma R. ∎

## 6. Consequences and limits

**6.1.** 𝔽(K) of `PCP-PARTIAL-4.md` is false for every K. So the PCP version cannot be proved by treating all k'-null families alike, one step at a time, with one constant. A positive proof must use more: the freedom to choose other points and other moves of the bad set, or special properties of X.

**6.2 Corrections of norm c/2 do not help.** Let F, W, k, c = η be as in the proof of Theorem U, and k >= 2/c. If a subspace E of Z = F ⊕_1 l_1^N contains a k-null set J~ ⊂ W + (c/2)B_Z, then bc(E) > K.
[Choose for every w~ in J~ one w in W with ||w~-(w,0)|| <= c/2, and let J be the set of these w. If χ(Γ_J) <= 2^k, then the k functionals (cε^l,0) of (d) satisfy max_l |cε^l(w~)| >= c-c/2 >= 1/k on J~, a contradiction. So χ(Γ_J) > 2^k. The proof of Theorem U uses of J only this and dist((w,0),E) <= η = c.]

**6.3 Corrections of norm c are enough.** Let K and c = c(K) be fixed. For every k and all large d the graph Γ can be chosen such that, in addition, there are a subspace E of F with bc(E) <= 6 and a finite k-null set J~ ⊂ E with J~ ⊂ W + cB_F.
Proof. Let d' = ⌊d^{1/4}/4⌋. We choose Γ such that for all i < j <= d' it has an edge between a leaf t_{ij} below the node i of level 1 and a leaf t_{ji} below the node j of level 1, where the leaves t_{ij} (j ≠ i) lie below different nodes of level 2. [In the random graph of Section 2 the number of edges between the leaves below i and those below j has mean μ = Dq^{h-2}, h >= 5. The expected number of those which are deleted is <= μ(2D+D^2)/q, and there are only d'^2 <= √d pairs. A node of level 2 has at most 2μ/q edges to the leaves below j, for all such nodes and all j. So after the deletion and after excluding the at most d'^2 nodes of level 2 used before, there is an edge left, with probability close to 1.]
Let J = {w_{ij} = (e_{t_{ij}}-e_{t_{ji}})/2 : i < j <= d'}, V_i = {t_{ij} : j ≠ i}, V = ∪V_i, E = span{e_t : t in V}.
*E is good.* Let s be a node, D' ⊂ [q], #D' <= d^{1/4}/4, ε_j = ±1, f = (1/2)sum_{j in D'} ε_ju^s_j. By (E2) |<f,u^s_i>| <= 5/8 for all i and ε_j<f,u^s_j> >= 3/8 for j in D'. So ||sum_{D'} b_ju^s_j||_{G^s} >= (3/8)sum|b_j|. We use this at the root and at the nodes of level 1; a deeper node meets at most one leaf of V. So for x in E we have (3/8)N(x) <= |||x||| <= N(x) with N(x) = max( sum_i|x(V_i)|, max_i|x1_{V_i}|_1, c|x|_1 ). If (e_t), t in V, is ordered such that each V_i is an interval, then its constant for N is at most 2 (a cut inside V_i adds at most |x1_{V_i}|_1 to the first term). So bc(E) <= 16/3.
*J is null for ||x||_0 = max_s||Q_sx||.* Let f_l = sum_s f_{l,s}∘Q_s, sum_s||f_{l,s}|| <= 1, l <= k_0. For a node i of level 1 let μ_i^l be the sum of the ||f_{l,s}|| over the nodes s that extend i or are equal to i. Then f_l(e_t) = f_{l,∅}(u_i)+r with |r| <= μ_i^l for t below i, and sum_i μ_i^l <= 1. Fewer than 4k_0^2 of the i have μ_i^l > 1/(4k_0) for some l. If d' > 4k_0^2+(4k_0)^{k_0}, there are two other i < j such that |f_{l,∅}(u_i)-f_{l,∅}(u_j)| <= 1/(2k_0) for all l. So |f_l(w_{ij})| <= 1/(2k_0) for all l <= k_0.
*The corrections.* Let k_0 >= max((4k+2)^k, 1/c) and d' > 4k_0^2+(4k_0)^{k_0}. Let f_1,...,f_k be in B_{F^*}. Divide J into at most (4k+2)^k classes, on each of which all f_l vary by at most 1/(2k+1). For one class A the set conv A contains v with ||v||_0 <= c. [Otherwise, by Hahn-Banach, for every class there is g in the dual ball of ||.||_0 with g >= c on the class; these at most k_0 functionals contradict the nullness just proved, as c >= 1/k_0.] As |v|_1 <= 1, |||v||| <= c. For w in A we get |f_l(w-v)| <= 1/(2k+1) < 1/k for all l. So {w-v : w in J, v in conv J, |||v||| <= c} is k-null. By compactness a finite subset is k-null. ∎
So for K >= 6 the price of a k-null family in a K-good space is, for these W, between c(K)/2 (k >= 2/c(K), all subspaces E) and c(K) (d large), and at the price c(K) the constant 6 is possible.

**6.4 Why this does not give a counterexample at once (heuristic, no proof).** One would like to use such families with c = c_i -> 0 at the points of level i of a tree-like bad set, with sum c_i^2 = infinity, so that the prices along a branch cannot be summed. This does not work in this form: in a James-tree-type space the parts of the moves behind the first step are invisible for a large family (each functional is large only on few of the disjoint tails). So the adversary can jump from level i directly to level i+p for the price c_i, and he visits only a sparse sequence of levels with a finite sum of prices.
In an L_1-type tree the later steps are visible, but then the CPCP fails, and Theorem B applies.

**6.5 What a candidate of tree type needs (heuristic, no proof).** The price at the constant K should be >= ε(K) > 0 for all K at the same point. The one-step question behind this is:
(U*) Are there k(K) in ℕ and ε(K) > 0 (K = 1,2,...) such that for all I, k' in ℕ there are a finite-dimensional F and a finite k'-null set W ⊂ B_F with: for every K <= I, every subspace E of F ⊕_1 l_1^N that contains a k(K)-null subset of W + ε(K)B has bc(E) > K?
Direct sums of the families of Theorem U do not give this, because the relations of one summand are destroyed by the other summands. A proof plan that I have not carried out (so no claim) is in `PCP-NOTES.md`, Step 34: one tree with I blocks of levels and a tower of random coverings of the graph.
After (U*) one needs: (R1') the same against the whole space X instead of l_1^N; (R2') the reduction of arbitrary bad sets in a K-good subspace to moves along finitely many heavy branches; (R3') finite cotype and the CPCP of X, which are necessary (Girardi-Johnson 1995; Theorem B). For (R3') the sup-type tree norm must be changed to a James type.
(For a fixed K finite cotype is no obstacle: F is (1/c)-isomorphic to l_1^M with c = c(K), so the cotype 2 constants of all these F are at most C/c(K). But c(K) -> 0 for K -> infinity.)

## 7. Reasons to doubt, places to check first

- Written in half an hour, re-read once by myself (Sections 1-5 before, Section 6 while rewriting it). Not audited.
- Step 4 (the identity (P-(1-λ))(P-λ) = λ(1-λ)Id) and the use of (R1) for all i with the same exceptional event.
- 5.8, case Ĝ = G: the decoupling, and that the nets contain approximations for the (random) data V', T, w_0.
- The order of the parameters: K -> K_1, θ -> β -> κ, m, c_1 -> β_0, c_3, ρ_1 -> r_1, c, η, k, n; then k' -> r, ε_0 -> d -> q, h.
- (G3) and the count q^n in Step 1: the averages ē_τ belong to F, and only the first level of the tree is used there.
- Lemma R is of the type of the results of Gluskin (1981), Szarek (1983, 1986) and Mankiewicz (1984) on random quotients of l_1^n with few operators. I did not look for a version with errors in the literature.
