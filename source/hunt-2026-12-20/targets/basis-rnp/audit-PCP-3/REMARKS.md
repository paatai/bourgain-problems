# Remarks found during the audit of PCP-PARTIAL-3

Hostile auditor (AI), 22 December 2026. AI-generated, NOT AUDITED, no human has checked this.
These are by-products. The report `../AUDIT-PCP-3.md` does not depend on them. Notation: as in `PCP-PARTIAL-3.md` (δ-bad set, D_A(y), k-null, (F1)-(F4), T(e,δ)).

## A. A question of López Pérez and Soler Arias on basic subsequences: the answer is no

*Question* (Extracta Math. 26 (2011), 317-325, Remark 2, p. 324; also in the thesis of Soler Arias, Granada 2012, introduction and p. 53): "In relation with this problem we consider interesting to know if every sequence {x_n} in a Banach space X such that 0 ∈ [weak closure of {x_n}] and 0 ∉ [norm closure of {x_n}] has a basic subsequence {y_n} such that 0 ∈ [weak closure of {y_n}]." ("This problem" is the PCP version of P003.)

*Example.* X = l_1 and {x_n} = {e_i - e_j : i < j}, in any order.

- 0 is in the weak closure: for f_1,...,f_k in l_∞ and θ > 0 there are, by the pigeonhole principle, i < j with |f_l(e_i) - f_l(e_j)| < θ for all l. All norms are 2.
- Let {y_n} be a linearly independent subset. Regard e_i - e_j as the edge {i,j} of a graph on ℕ. This graph has no cycle, because the sum of the edges along a cycle, with suitable signs, is 0. So it is a forest, and a forest is bipartite. Let f = 1 on one class and f = -1 on the other class. Then f is in the unit ball of l_∞ and |f(y_n)| = 2 for all n. So 0 is not in the weak closure of {y_n}.

A basic sequence is linearly independent. So no basic subsequence has 0 in its weak closure. ∎
(That 0 is in the weak closure of this set is well known. I did not find the second part in the literature. It is elementary.)

## B. "Is it possible to construct a basic subtree?" Not in general

*Question* (same place): if X fails the PCP, then there is a topologically weakly null tree in S_X without boundedly complete branches; "The question then is if it is possible to construct a basic subtree from this tree." "Topologically weakly null" means: for every node, 0 is in the weak closure of the set of its children.
The thesis (p. 52) asks more precisely: does every seminormalized topologically weakly null tree have a *full* subtree that is basic (in some order) and still topologically weakly null? Definition 2.14 there: a subtree is full if each of its branches is a branch of the given tree. So the children of a node in a full subtree are children of this node in the given tree. The thesis says that a positive answer would solve the PCP version of P003.

*Simple example.* In l_1 let the children of every node be the vectors e_i - e_j, i < j. By A this tree has no such full subtree. But its sums along branches are not bounded. The next example has bounded sums, as the trees that come from the failure of the PCP.

*Example.* X = L_1[0,1] ⊕_1 l_1, which is isometric to a subspace of L_1. Let r_1, r_2, ... be the Rademacher functions. Let y_∅ = (1,0). Suppose that y_A = (f_A,s_A) is given for a node A of level n, with f_A >= 0, ∫f_A = 1, and f_A depends only on r_1,...,r_N. Put p_i = (f_A r_i/2, 2^{-n}e_i) for i > N. The children of A belong to the pairs i < j with i > N: x_{A,(i,j)} = p_i - p_j and y_{A,(i,j)} = y_A + p_i - p_j.

- The first coordinate of the child is f_A(1 + (r_i-r_j)/2) >= 0, its integral is 1. So ||y_A|| <= 1 + 4 for all A.
- ||p_i - p_j|| = 1/2 + 2^{1-n}. So the tree (x_A) is seminormalized, and all its partial sums along branches are bounded. So no branch is boundedly complete.
- 2^{-n} Σ|a_i| <= ||Σ a_i p_i|| <= (1/2 + 2^{-n}) Σ|a_i|. So (p_i) is equivalent to the basis of l_1. By A, 0 is in the weak closure of the children of every node, but not in the weak closure of any linearly independent set of children of one node.

So no full subtree is both topologically weakly null and a basic sequence (in any order). ∎
The space X has a Schauder basis, so this is no counterexample to the PCP problem. It shows only that one must change the vectors or add new ones, as Lemma H does. Passing to a full subtree is not enough. (Subtrees that skip levels are not treated here.)

## C. The PCP is characterized by the game of López Pérez and Soler Arias

*Question* (same paper, Remark 1). Game G on an infinite-dimensional space X: player I chooses X_1 in cof(X), player II chooses x_1 in X_1 with ||x_1|| = 1, player I chooses X_2 in cof(X), player II chooses x_2 in X_2 with ||x_2|| = 1, and so on. Player I wins if (x_n) is a boundedly complete basic sequence. If X^* is separable, then X has the PCP iff player I can always win. "We don't know if PCP can be characterized in this way for general Banach spaces."

**Proposition.** If X has the PCP, then player I has a winning strategy in G. If X fails the PCP, then player II has a winning strategy in G.

*Proof. X fails the PCP.* Let A be δ-bad, y_0 in A, ε_n = 2^{-n-3}min(δ,1). If y_{n-1} in A is constructed and player I has chosen X_n, then by (F3) there is w_n in D_A(y_{n-1}) with dist(w_n,X_n) < ε_n. Take v_n in X_n with ||w_n-v_n|| < ε_n. Then ||v_n|| >= δ/4. Player II plays x_n = v_n/||v_n||, and y_n = y_{n-1}+w_n is in A. So Σ_{i<=n} ||v_i||x_i = y_n - y_0 - Σ_{i<=n}(w_i-v_i) is bounded, and the series does not converge. So (x_n) is not a boundedly complete basic sequence.

*X has the PCP.* For a weakly closed set C and ε > 0 let C' be the set of the x in C such that diam(V∩C) > ε for every weak neighbourhood V of x. C' is weakly closed, and C' ≠ C if C is bounded and not empty. For j in ℕ start with jB_X, take ε = 1/j, and iterate (intersections at limit ordinals). We get decreasing weakly closed sets C_j^α, and C_j^α = ∅ for some α. For x in jB_X let ρ_j(x) be the ordinal α with x in C_j^α, x not in C_j^{α+1}. Then there are a finite set Φ_j(x) in B_{X^*} and θ_j(x) > 0 such that for all z in jB_X with |φ(z-x)| < θ_j(x) for φ in Φ_j(x):

(1) ρ_j(z) <= ρ_j(x), and if ρ_j(z) = ρ_j(x), then ||z-x|| <= 1/j.

(Take a weak neighbourhood of x that does not meet C_j^{α+1} and in which C_j^α has diameter <= 1/j.)

*Strategy.* After x_1,...,x_n let E_n be their span. For each j <= n choose finitely many centres c in the compact set jB_X∩E_n, with radii θ_{j,n}(c) such that the balls B(c,θ_{j,n}(c)/2) cover jB_X∩E_n, θ_{j,n}(c) <= θ_j(c), θ_{j,n}(c) <= 1/n, and θ_{j,n}(c) <= θ_{j,m}(c') for all centres c' that were chosen for the same j in earlier steps m < n. This is possible: only finitely many radii were chosen before. Player I chooses X_{n+1} in X_n, in the kernels of all φ in Φ_j(c) for all these centres c and all j <= n, and in the kernels of finitely many functionals that norm E_n up to the factor 1+2^{-n}. By the last condition (x_n) is a basic sequence.

*Player I wins.* Let s_n = Σ_{i<=n} a_i x_i be bounded and j >= sup ||s_n||. For n >= j there is a centre c_n of step n for j with ||s_n-c_n|| < θ_{j,n}(c_n)/2. Let m > n >= j and φ in Φ_j(c_n). As s_m-s_n is in X_{n+1}, we have φ(s_m) = φ(s_n). So
|φ(c_m-c_n)| <= ||c_m-s_m|| + |φ(s_n-c_n)| < θ_{j,m}(c_m)/2 + θ_{j,n}(c_n)/2 <= θ_{j,n}(c_n) <= θ_j(c_n).
By (1) ρ_j(c_m) <= ρ_j(c_n). A non-increasing sequence of ordinals is constant from some n_0 >= j on. For m >= n_0 (1) gives ||c_m-c_{n_0}|| <= 1/j, so ||s_m-s_{n_0}|| <= 1/j + 1/n_0 <= 2/j. This holds for every j >= sup ||s_n||. So (s_n) is a Cauchy sequence. ∎

*Source of the idea.* R. Deville and É. Matheron, Infinite games, Banach space geometry and the eikonal equation, Proc. London Math. Soc. 95 (2007), 49-68: Theorem 3.9 characterizes the PCP by the game in which one player chooses points a_n of a bounded set and the other one finite-codimensional affine subspaces A_n (a_n in A_n, a_{n+1} in A_n); the second player wins if (a_n) is a Cauchy sequence. Their proof of Theorem 2.1 uses the same rank argument. New is only the treatment of all scalar sequences (a_i) at the same time, by compactness.

## D. Two remarks on Proposition 8

1. *The hypothesis is not empty.* Let G be a finite graph with vertex set V and W_G = {(e_u-e_v)/2 : uv an edge} in the unit ball of real l_1(V). Then: W_G is k-null if and only if the chromatic number χ(G) is > (k+1)^k. [k functionals are a map V -> [-1,1]^k. They kill W_G iff for every edge some coordinate differs by at least 2/k. If so, divide [-1,1] into the k intervals [-1+2i/k,-1+2(i+1)/k) and the point 1; the cells give a colouring with (k+1)^k colours. Conversely use the points of {-1,-1+2/k,...,1}^k as colours.] By Erdős (1959) there are graphs with arbitrarily large chromatic number and without cycles of length <= n. For such a graph W_G is k'-null, but every subset with at most n elements is the edge set of a forest and is killed by one functional.
2. *c_k <= 1/k.* Take W = (1/k)W_G for such a graph. W is k'-null. A subset with at most n elements is killed by one functional f with |f| = 1/k on it, so it is not k-null. All elements have norm 1/k. So c_k <= 1/k, and the constant must depend on k.

## E. Theorem 6 and the ordinal index of Bossard and López

B. Bossard and G. López, The point of continuity property: descriptive complexity and ordinal index, Serdica Math. J. 24 (1998), 199-214, study σ(X) = sup_ε σ_ε(X), where σ_ε(X) is the first ordinal α with (B_X)^α_ε = ∅ (the derivation C -> C' of part C above) and ω_1 if there is none. For separable X: σ(X) < ω_1 iff X has the PCP. Their Theorem 5: σ(X) is the supremum of σ(Y) over the subspaces Y with a finite-dimensional decomposition; if X contains no copy of l_1, it is the supremum over the subspaces with a basis.

**Proposition.** Let X be separable and fail the PCP. Then X has a subspace with a Schauder basis that fails the PCP if and only if sup{σ(Y) : Y in X a subspace with a Schauder basis} = ω_1.

So the PCP version of P003 asks exactly whether the second part of their Theorem 5 is true for all separable spaces that fail the PCP.

*Proof.* "Only if" is clear. For "if" suppose that every subspace with a Schauder basis has the PCP. Then Theorem 6 gives α(K,δ) = α(X,K,δ) < ω_1. Let Y have a normalized basis e with constant <= K in ℕ, let 0 < ε <= 1 and (B_Y)^β_ε ≠ ∅.

*Claim: T(e,ε/8) has rank >= β.* Put D^γ = ½(B_Y)^γ_ε. If y is in D^γ and γ' < γ, then every weak neighbourhood of y contains some z in D^{γ'} with ||z-y|| > ε/4. So for every k there is a finite 2k-null set of such differences z-y. Now use the construction (T2) with δ_0 = ε/2. We say that (S_1,...,S_N) is of type γ if it comes from (T2) and all points y_i that belong to it are in D^γ. Then its rank in T(e,ε/8) is >= γ. This follows by induction on γ: for γ' < γ choose the next points in D^{γ'}; as D^γ is contained in D^{γ'}, the longer sequence is of type γ' and has rank >= γ' by induction. Start with y_1 in D^β.

So β <= α(K,ε/8). The rank of T(e,δ) does not increase if δ increases, and σ_ε(Y) <= σ_1(Y) for ε > 1. So σ(Y) <= sup{α(K,1/j) : K, j in ℕ} + 1 for all Y with a Schauder basis, and the right-hand side is a countable ordinal. ∎
