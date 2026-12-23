# PCP-PARTIAL-3 — P003: what a counterexample to the PCP version must look like

Status: written 22 Dec 2026 by the constructor (AI), NOT AUDITED. The PCP version of the problem stays OPEN: I have neither a proof nor a counterexample.
This text proves necessary conditions for a counterexample. It uses Lemma H and the remark after it from `PCP-PARTIAL-2.md` (audited, AUDIT-PCP-2.md); everything else is proved here or is a quoted standard theorem.

## 0. Conventions

X is a real or complex Banach space. "Subspace" = closed linear subspace. cof(X) = set of the finite-codimensional subspaces of X. bc(E) = smallest basis constant of a basis of the finite-dimensional space E, bc({0}) = 1.
"F C-embeds in Z": there is a linear map j : F -> Z with ||x|| <= ||jx|| <= C||x||.

**Bad sets.** Let δ > 0. A nonempty bounded set A in X is *δ-bad* if every nonempty relatively weakly open subset of A has diameter > δ. X fails the PCP iff it contains a δ-bad set for some δ > 0.
For a δ-bad set A and y in A let D_A(y) = {x-y : x in A, ||x-y|| > δ/2} (the *moves* at y).

**Counterexample** = a Banach space X that fails the PCP, although every subspace of X with a Schauder basis has the PCP. (Every subspace of a counterexample that fails the PCP is again a counterexample.)

**k-null.** A set M in X is *k-null* if for all f_1,...,f_k in B_{X^*} there is w in M with |f_l(w)| < 1/k for l <= k. Facts:
(F1) A k-null set contains a finite k-null set. [The sets {(f_l) in (B_{X^*})^k : |f_l(w)| < 1/k for all l}, w in M, are weak* open and cover the weak* compact set (B_{X^*})^k.]
(F2) M is not k-null iff there are f_1,...,f_k in B_{X^*} with max_l |f_l(w)| >= 1/k for all w in M. We say: M is killed by k functionals.
(F3) If A is δ-bad, y in A and U is a weak neighbourhood of y, then {w in D_A(y) : y+w in U} is k-null for every k. [Given f_1,...,f_k, the set {x in A∩U : |f_l(x-y)| < 1/k for all l} contains a nonempty relatively weakly open subset of A that contains y. Its diameter is > δ, so it has a point x with ||x-y|| > δ/2.]
(F4) If B is a bounded set, δ' > 0, and if for all x in B and k in ℕ the set {z-x : z in B, ||z-x|| >= δ'} is k-null, then every nonempty relatively weakly open subset of B has diameter >= δ', and every subspace that contains B fails the PCP.

## 1. Statements

**The game 𝔾_C(A,y,k,η).** Let A be δ-bad, y in A, k in ℕ, η > 0, C >= 1. In round i = 1,2,...
- player II announces a number n_i in ℕ; player I chooses V_i in cof(X); player II chooses a finite-dimensional subspace E_i of V_i that has at least one of the properties
  (1) dim E_i <= n_i;  (2) E_i C-embeds in every V in cof(X);  (3) bc(E_i) <= C.
- Player II wins in round i if the set {w in D_A(y) : dist(w, E_1+...+E_i) < η} is k-null.
Player II wins the game if she wins in some round. Otherwise player I wins.

So player II tries to build a k-null family of moves at y (up to the error η) in finitely many steps. The dimension of each step must be fixed *before* the finite-codimensional subspace is chosen, or the new piece must be a space that occurs everywhere in X, or a space with a good basis.

**Theorem 1.** Let A be δ-bad in X and C >= 1. If player II has a winning strategy in 𝔾_C(A,y,k,η) for all y in A, k in ℕ and η > 0, then X has a subspace with a Schauder basis (basis constant <= 2 + 16000 C) that fails the PCP.

(One round with property (2) is Theorem Q of `PCP-PARTIAL-2.md`, one round with property (1) is Theorem Q'.)

**Theorem 2.** Let X be a counterexample, A a δ-bad set in X, and C >= 1. Then there is a weakly dense subset A_C of A such that for every y in A_C there are k in ℕ and η > 0 for which player I has a winning strategy in 𝔾_C(A,y,k,η).
In every play in which player I uses this strategy, all moves near the span Z of E_1, E_2, ... are killed by k functionals: there are f_1,...,f_k in B_{X^*} with max_l |f_l(w)| >= 1/k for all w in D_A(y) with dist(w,Z) < η.

**Corollary 3.** Let X be a counterexample, A δ-bad, C >= 1, y in A_C, and k, η as in Theorem 2.
(a) *The null families become large.* For every n there is a weak neighbourhood U of y such that no k-null subset of {w in D_A(y) : y+w in U} is contained in a subspace of dimension <= n. In particular every such k-null set has more than n elements.
(b) *y is not reached by sequences.* Let S be the smallest set that contains {x in A : ||x-y|| > δ/2} and is closed under weak limits of sequences. Then y is not in S. (But y is in the weak closure of {x in A : ||x-y|| > δ/2}, by (F3).)
(c) *The null families are not of a type that occurs everywhere.* There is V in cof(X) such that no finite-dimensional F in V has both properties: F C-embeds in every V' in cof(X), and {w in D_A(y) : dist(w,F) < η} is k-null.

**Theorem 4 (l_1-systems of moves).** Let X be a counterexample and A δ-bad in X.
(i) For every y in A and every weak neighbourhood U of y there is a sequence in {x in A ∩ U : ||x-y|| > δ/2} that is equivalent to the unit vector basis of l_1.
(ii) There is a weakly dense subset A_0 of A such that for every y in A_0 there is c > 0 with the following property: for every weak neighbourhood U of y and every m in ℕ there are x_1,...,x_m in A ∩ U with ||x_l - y|| > δ/2 and
||a_1(x_1-y) + ... + a_m(x_m-y)|| >= c(|a_1|+...+|a_m|) for all real a_1,...,a_m.

(In (i) the constant of the equivalence may depend on U. In (ii) it does not depend on U and m.)

**Corollary 5.** Suppose that X has a δ-bad set A, for some δ > 0, such that A contains no sequence equivalent to the unit vector basis of l_1. Then X has a subspace with a Schauder basis that fails the PCP.
In particular this is so if T(B_Z) contains a δ-bad set for some bounded linear operator T : Z -> X and some Banach space Z that does not contain l_1. (For Z = X, T = Id this is the known case "X does not contain l_1".)

**Theorem 6 (a countable bound).** Let X be a separable counterexample, K >= 1 and 0 < δ <= 1. Then there is a countable ordinal α = α(X,K,δ) such that for every normalized basic sequence e in X with basis constant <= K the tree T(e,δ) of all attempts to construct a δ-bad set in [e] (Section 6) has rank <= α.
So for a given separable X that fails the PCP the following is enough for a positive answer: for some K and δ and for every countable ordinal α there is a normalized basic sequence e in X with basis constant <= K and rank T(e,δ) >= α.

**Known necessary conditions** (for completeness). A counterexample has finite cotype (Girardi and Johnson 1995), contains l_1 (Ghoussoub and Maurey; this is also a consequence of Theorem 4 (i)), is not isomorphic to a subspace of a Banach lattice without c_0 (there RNP = PCP by Bourgain-Rosenthal and Ghoussoub-Maurey, and Theorem C of this project applies),
has the CPCP (Theorem B of this project, real scalars), and fails the property (*-K) of Girardi and Johnson for every K (their Proposition 5).

## 2. Proof of Theorem 1

**Lemma 7.** Suppose that player II follows some strategy in 𝔾_C(A,y,k,η), that it is player I's turn in round i, and let V be in cof(X). Then there are V' in cof(X), V' ⊂ V, and a finite-dimensional space Ẽ with E ⊂ Ẽ ⊂ V' and bc(Ẽ) <= 4000 C, where E is the answer of player II to the choice V_i = V'.

*Proof.* The number n = n_i is already announced. For V' in cof(X) let E(V') ⊂ V' be the answer of the strategy to V_i = V'. Put V^1 = V and V^{r+1} = V^r ∩ (∩_{φ in Φ_r} ker φ), where Φ_r is a finite subset of B_{X^*} with ||u|| <= 2 max_{φ in Φ_r} |φ(u)| for u in E(V^1)+...+E(V^r).
If some E(V^r) has property (3), let V' = V^r, Ẽ = E(V^r). If some F = E(V^r) ≠ {0} has property (2), put X_0 = V^{r+1}. Then ||x|| <= 2||x+z|| for x in F, z in X_0. By the remark after Lemma H and Lemma H there is a finite-dimensional G ⊂ X_0 with bc(F+G) <= 2000 C. Let V' = V^r, Ẽ = F+G.
Otherwise all E(V^r) have dimensions in {1,...,n}. The set of the d-dimensional normed spaces is compact for the Banach-Mazur distance. So there are r(0) < r(1) < r(2) < ... such that all E(V^{r(i)}) have the same dimension and mutual Banach-Mazur distances < 2. Put F = E(V^{r(0)}), X_0 = V^{r(0)+1}, and let j_i : F -> E(V^{r(i)}) ⊂ V^{r(i)} ⊂ X_0 (i >= 1) be isomorphisms with ||x|| <= ||j_i x|| <= 2||x||.
For p < q and x_i in F the vector sum_{p<i<=q} j_i x_i lies in V^{r(p)+1}, so it is annihilated by Φ_{r(p)}. Hence ||sum_{i<=p} j_i x_i|| <= 2||sum_{i<=q} j_i x_i||. By Lemma H (with the constant 2) there is a finite-dimensional G ⊂ X_0 with bc(F+G) <= 4000. Let V' = V^{r(0)}, Ẽ = F+G ⊂ V'. ∎

*Proof of Theorem 1.* Let ε_n = 2^{-n-6} min(δ,1). We construct finite trees 𝒯_0 ⊂ 𝒯_1 ⊂ ..., points y_t in A and x_t in X for the nodes t, and a sequence H_0, H_1, H_2, ... of finite-dimensional subspaces of X. Let 𝒯_0 = {root}, x_root = y_root in A∖{0}, H_0 = span{x_root}.
In step n+1 let (t,k) be the next pair in an enumeration of all pairs (node, natural number) in which every pair occurs once and every node is constructed before its pairs occur. Let H_0,...,H_q be the spaces constructed so far. We play 𝔾_C(A,y_t,k,ε_{n+1}). Player II uses a winning strategy. In round i let H_{q+1},...,H_{q+i-1} be constructed already.
Choose a finite set Φ in B_{X^*} with ||u|| <= (1+2^{-(q+i)-1}) max_{φ in Φ} |φ(u)| for all u in H_0+...+H_{q+i-1}. Apply Lemma 7 to V = ∩_{φ in Φ} ker φ. Player I chooses V_i = V'. Let E_i be the answer of player II, and let H_{q+i} = Ẽ ⊃ E_i.
After finitely many rounds, say i_0, player II wins. By (F1) there is a finite k-null set W ⊂ D_A(y_t) such that for every w in W there is w' in E_1+...+E_{i_0} ⊂ H_{q+1}+...+H_{q+i_0} with ||w-w'|| < ε_{n+1}. The new nodes are the children t_w (w in W) of t; y_{t_w} = y_t + w in A, x_{t_w} = x_t + w'. This is step n+1.

*A basis.* Let Y be the closed linear span of all H_j. If u is in H_0+...+H_j and v is in H_{j+1}+...+H_q, then ||u|| <= Π_i (1+2^{-i-1}) ||u+v|| <= 2||u+v||, because every H_i lies in the kernels of functionals that norm H_0+...+H_{i-1} up to the factor 1+2^{-i-1}. Write bases of the H_j ≠ {0} with constants <= 4000C one after the other.
A partial sum of x = u_0+...+u_q (u_i in H_i) is u_0+...+u_{p-1}+πu_p with ||u_0+...+u_{p-1}|| <= 2||x||, ||u_p|| <= 4||x||, ||π|| <= 4000C. So we get a Schauder basis of Y with constant <= 2+16000C.

*Y fails the PCP.* Let B = {x_t}. B ⊂ Y, and B is bounded, because ||x_t-y_t|| <= sum ε_{n+1} <= δ/32. Let t be a node and f_1,...,f_r in B_{X^*}, θ > 0. For large k >= r the pair (t,k) is treated in a step n+1 with ε_{n+1} < θ/2 and 1/k < θ/2. There is w in the set W of this step with |f_l(w)| < 1/k for l <= r.
So |f_l(x_{t_w}-x_t)| = |f_l(w')| < θ for l <= r and ||x_{t_w}-x_t|| = ||w'|| >= δ/2-ε_{n+1} >= δ/4. By (F4) with δ' = δ/4 the space Y fails the PCP. ∎

## 3. Proof of Theorem 2 and Corollary 3

*Theorem 2.* The game is open for player II: if she wins, she wins after finitely many rounds. So one of the players has a winning strategy (Gale and Stewart 1953). If player II had one for all y in A, k and η, then X would not be a counterexample, by Theorem 1. So there are y in A, k, η such that player I has a winning strategy.
*Density.* Let U be a weakly open set with A∩U ≠ ∅. Then A' = A∩U is δ-bad. So there are y in A', k, η and a winning strategy τ of player I in 𝔾_C(A',y,k,η). Let φ_1,...,φ_p in B_{X^*} and θ > 0 with {x : |φ_j(x-y)| < θ for j <= p} ⊂ U. In 𝔾_C(A,y,k,η'), η' = min(η,θ), let player I choose the intersection of the choice of τ and of ker φ_1,...,ker φ_p.
If player II won in round i, then M = {w in D_A(y) : dist(w,E_1+...+E_i) < η'} would be k-null. For w in M we have |φ_j(w)| < η' <= θ, so y+w in A' and w in D_{A'}(y). So player II would have won against τ. This is a contradiction. So player I wins 𝔾_C(A,y,k,η').
*The functionals.* Let player I use his winning strategy. The sets M_i = {w in D_A(y) : dist(w,E_1+...+E_i) < η} increase, are not k-null, and their union is M = {w in D_A(y) : dist(w,Z) < η}. If M were k-null, a finite subset of M would be k-null by (F1), and so would be some M_i. So M is not k-null. Use (F2). ∎

*Corollary 3.* In each case we show: if the assertion is false, then player II has a winning strategy in 𝔾_C(A,y,k,η).
(a) Suppose that for some n every weak neighbourhood of y contains y+M for a k-null set M ⊂ D_A(y) with dim span M <= n. Player II announces n. Let player I choose V_1 = ∩_{i<=g} ker φ_i with linearly independent φ_i, and let φ_i(e_l) = δ_il. Player II takes such a set M with |φ_i(w)| < η/(1+sum ||e_l||) for w in M, i <= g.
Let w' = w - sum_i φ_i(w)e_i in V_1. Player II chooses E_1 = span{w' : w in M}. As w -> w' is linear, dim E_1 <= n. And ||w-w'|| < η. So she wins in round 1.
(b) Let S_0 = {x in A : ||x-y|| > δ/2}. For z in X, k' in ℕ, η' > 0 let 𝔾(z,k',η') be the game with the same moves in which player II wins in round i if {x-z : x in S_0, dist(x-z,E_1+...+E_i) < η'} is k'-null. So 𝔾(y,k,η) = 𝔾_C(A,y,k,η). Let R be the set of all z such that player II has a winning strategy in 𝔾(z,k',η') for all k' and η'.
S_0 ⊂ R, because for z in S_0 the set contains 0, and {0} is k'-null. We show that R is closed under weak limits of sequences; then S ⊂ R, and y in S is impossible. Let z_j in R, z_j -> z weakly, and let k', η' be given. Player II plays in stages s = 1,2,.... In the first round of stage s she announces 1. Let V be the choice of player I. As z_j - z -> 0 weakly and V is in cof(X), dist(z_j - z, V) -> 0.
So there are j_s > j_{s-1} and v_s in V with ||z_{j_s} - z - v_s|| < η'/2. She chooses span{v_s}. In the next rounds of stage s she follows her winning strategy in 𝔾(z_{j_s},2k',η'/2) until she wins this game. Then stage s ends. For every infinite sequence of stages the set {z_{j_s}-z : s >= 1} would be 2k'-null, because the sequence is weakly null.
By (F1) there is a first s such that {z_{j_1}-z,...,z_{j_s}-z} is 2k'-null. At the end of stage s she wins 𝔾(z,k',η'): let f_1,...,f_{k'} in B_{X^*}. There is s' <= s with |f_l(z_{j_{s'}}-z)| < 1/(2k') for all l, and x in S_0 with |f_l(x-z_{j_{s'}})| < 1/(2k') for all l, such that x-z_{j_{s'}} has distance < η'/2 from the sum of the spaces chosen in stage s'.
So |f_l(x-z)| < 1/k', and x-z has distance < η' from the sum of all spaces chosen so far.
(c) If there is no such V, then for the choice V_1 of player I there is F ⊂ V_1 with both properties. Player II chooses E_1 = F, by property (2), and wins in round 1. ∎

## 4. Proof of Theorem 4 and Corollary 5

*Proof of Theorem 4 (i).* Let U_0 be the weak interior of U and A' = {x in A ∩ U_0 : ||x-y|| > δ/2}. The ball y+(δ/2)B_X is weakly closed, so A' is relatively weakly open in A. By (F3) it is not empty. So A' is δ-bad. Suppose that A' contains no sequence equivalent to the basis of l_1.
*A countable bad set.* Choose B_0 = {x_0} in A' and let B_{j+1} be the union of B_j and of all sets x+W_{x,k}, x in B_j, k in ℕ, where W_{x,k} ⊂ D_{A'}(x) is a finite k-null set ((F3) and (F1)). B = ∪B_j is countable, and for x in B and k in ℕ the set {z-x : z in B, ||z-x|| > δ/2} is k-null. So every nonempty relatively weakly open subset of B has diameter > δ/2 (proof as for (F4)): B is δ/2-bad.
Let X_1 be the closed linear span of B. X_1 is separable and fails the PCP, so it is a counterexample. Theorem 2 and Corollary 3 (b) for X_1, B, δ/2 and C = 1 give a point z in B that is not a weak limit of a sequence in S_0 = {x in B : ||x-z|| > δ/4}. By (F3) z is in the weak closure of S_0.
By Rosenthal's l_1-theorem (Dor's in the complex case) every sequence in B has a weakly Cauchy subsequence. Regard the elements of X_1 as continuous functions on the compact metrizable space L = (B_{X_1^*}, weak*). Then every sequence in B has a subsequence that converges pointwise on L, and the limit is a function of the first Baire class.
So B is relatively countably compact in the space B_1(L) of the functions of the first Baire class with the topology of pointwise convergence. By the theorem of Bourgain, Fremlin and Talagrand (Amer. J. Math. 100 (1978), Theorem 3F: B_1(L) is angelic) every point of B_1(L) in the closure of S_0 is the limit of a sequence in S_0. So z is a weak limit of a sequence in S_0. This is a contradiction. ∎

*Proof of Corollary 5.* If the conclusion is false, then X is a counterexample, and Theorem 4 (i) gives a sequence in A that is equivalent to the basis of l_1. If A ⊂ T(B_Z) and x_l = Tz_l (z_l in B_Z) is such a sequence, then c sum|a_l| <= ||sum a_l x_l|| <= ||T|| ||sum a_l z_l|| <= ||T|| sum|a_l|. So (z_l) is equivalent to the basis of l_1, and Z contains l_1. ∎

The rest of this section is the proof of Theorem 4 (ii).

**Theorem (Elton 1983, Pajor 1985).** For every θ in (0,1] there are ρ(θ), κ(θ) in (0,1] such that for every real normed space Z and all z_1,...,z_n in B_Z with E||sum ε_j z_j|| >= θn (ε_j independent random signs) there is σ ⊂ {1,...,n}, #σ >= ρ(θ)n, with ||sum_{j in σ} a_j z_j|| >= κ(θ) sum_{j in σ} |a_j| for all real a_j.

**Proposition 8.** For every k in ℕ there is c_k > 0, and for all k, m in ℕ there are n, k' in ℕ with the following property. Let X be a real Banach space and W a finite subset of B_X. If W is k'-null, and if no subset of W with at most n elements is k-null, then there are w_1,...,w_m in W with ||sum a_l w_l|| >= c_k sum |a_l| for all real a_l.

*Proof.* Let b = 1/(2k^2). We use two standard facts about independent identically distributed random elements ξ_1,...,ξ_n of a finite set Ω and a set 𝒢 of functions g : Ω -> [-1,1]: E sup_g |(1/n) sum_j (g(ξ_j) - E g(ξ_j))| <= 2 E sup_g |(1/n) sum_j ε_j g(ξ_j)| (symmetrization),
and E sup_g |sum_j ε_j |g(ξ_j)|| <= 2 E sup_g |sum_j ε_j g(ξ_j)| (contraction principle, Ledoux and Talagrand, *Probability in Banach Spaces*, Theorem 4.12).

*Case 1: there is a probability λ on W with sum_w λ(w)|f(w)| <= b for all f in B_{X^*}.* Let ξ_1,...,ξ_n be independent with the distribution λ. For every outcome the set {ξ_1,...,ξ_n} is not k-null. So there are f_1,...,f_k in B_{X^*} with sum_l |f_l(ξ_j)| >= 1/k for all j, and for some l we get (1/n) sum_j |f_l(ξ_j)| >= 1/k^2 = 2b.
Hence sup_f ((1/n) sum_j |f(ξ_j)| - E|f(ξ_1)|) >= b, and by the two facts b <= 4 E sup_f |(1/n) sum_j ε_j f(ξ_j)| = 4 E||(1/n) sum_j ε_j ξ_j||. So there are w_1,...,w_n in W with E||sum ε_j w_j|| >= (b/4)n.
By the theorem at least ρ(b/4)n of them satisfy the lower estimate with the constant κ(b/4); these elements are different from each other. This is enough if ρ(b/4)n >= m.

*Case 2: for every probability λ on W there is f in B_{X^*} with sum_w λ(w)|f(w)| > b.* The convex hull 𝒦 of the compact set {(|f(w)|)_{w in W} : f in B_{X^*}} in ℝ^W is compact. If 𝒦 contained no point with all coordinates >= b, then 𝒦 could be strictly separated from [b,∞)^W by a functional λ; its coordinates are >= 0 and may be normalized to a probability on W with sup_f sum λ(w)|f(w)| < b.
This is not so. So there is a probability μ with finite support in B_{X^*} such that ∫|f(w)| dμ(f) >= b for all w in W.
Let κ = κ(b/8), let m' >= m/ρ(κ), N >= 2^{m'}/ρ(b/8) and k' >= max(N, 2/b). Let f_1,...,f_N be independent with the distribution μ. As W is k'-null, for every outcome there is w in W with |f_i(w)| < 1/k' <= b/2 for all i <= N. So sup_{w in W} |(1/N) sum_i (|f_i(w)| - E|f_i(w)|)| >= b/2.
By the two facts, used for the functions f -> f(w), w in W, we get b/2 <= 4 E sup_{w in W} |(1/N) sum_i ε_i f_i(w)|. So there are f_1,...,f_N in B_{X^*} whose restrictions g_i to W satisfy E||sum ε_i g_i|| >= (b/8)N in the real space l_∞(W). By the theorem and the choice of N there are 2^{m'} of these functionals,
which we denote by f_s, s in {-1,1}^{m'}, with sup_{w in W} |sum_s a_s f_s(w)| >= κ sum_s |a_s| for all real a_s.
Let l <= m'. The functional sum_s a_s g_s -> κ sum_s a_s s_l on span{g_s} ⊂ l_∞(W) has norm <= 1. By the Hahn-Banach theorem there are real numbers τ^l_w (w in W) with sum_w |τ^l_w| <= 1 and sum_w τ^l_w f_s(w) = κ s_l for all s.
Let u_1,...,u_{m'} be independent random vectors, u_l = sign(τ^l_w) w with probability |τ^l_w|, and u_l = 0 with the remaining probability. So E f_s(u_l) = κ s_l. Let s be uniformly distributed in {-1,1}^{m'} and independent of the u_l. Then E_u E_s f_s(sum_l s_l u_l) = E_s sum_l s_l κ s_l = κm'.
So there is an outcome u_1,...,u_{m'} in W ∪ (-W) ∪ {0} with E_s ||sum_l s_l u_l|| >= κm'. By the theorem at least ρ(κ)m' >= m of the u_l satisfy the lower estimate with the constant κ(κ). So these u_l are not 0, u_l = ±w_l, and the w_l in W are different from each other.
So c_k = min(κ(b/4), κ(κ(b/8))) is possible. ∎

*Proof of Theorem 4 (ii).* Let r = 2 sup{||x|| : x in A}. We may replace A by A/r and δ by δ/r. So let A ⊂ ½B_X; then D_A(y) ⊂ B_X for y in A. Let A_0 = A_1 (Theorem 2 with C = 1), y in A_0, and k as in Theorem 2.
*Real scalars.* Let U and m be given. Take n and k' from Proposition 8 and the neighbourhood U_n from Corollary 3 (a). By (F3) and (F1) there is a finite k'-null set W ⊂ {w in D_A(y) : y+w in U∩U_n}. By Corollary 3 (a) no subset of W with at most n elements is k-null. Proposition 8 gives w_1,...,w_m in W. Let x_l = y+w_l, c = c_k.
*Complex scalars.* Regard X as a real space X_ℝ. The real functionals of norm <= 1 are the real parts of the f in B_{X^*}. If M is k'-null in X, then it is k'-null in X_ℝ. If M is not k-null in X, it is killed by f_1,...,f_k; then for every w in M one of the 2k numbers |Re f_l(w)|, |Im f_l(w)| is >= 1/(2k), so M is not 2k-null in X_ℝ.
So Proposition 8 for X_ℝ and 2k in place of k gives the assertion with c = c_{2k}. ∎

## 5. What this says about the idea "null families in steps of bounded size"

Theorem 1 makes this idea precise: a tree of null families in which the size of each single step is fixed before the next finite-codimensional subspace is chosen is exactly a winning strategy of player II with property (1). If it exists at all points of one bad set, the PCP version is true for X.
Theorem 2 says that in a counterexample this fails at a weakly dense set of points of *every* bad set: at such a point y all moves that can be reached in steps of announced size are killed by k functionals. Nevertheless the k-null families exist arbitrarily near y; they need more and more elements, and the dimensions of their spans tend to infinity. Theorem 4 (ii) is a consequence of this for the geometry of the moves near y.

## 6. Proof of Theorem 6

Let Q be the countable set of the finitely supported sequences of rational (in the complex case: complex rational) numbers. For e = (e_i) in X^ℕ and q = (q_i) in Q let e(q) = sum q_i e_i. Let 𝓕 be the countable set of the nonempty finite sequences of elements of Q. Fix an enumeration n -> (j_n,k_n), n >= 1, of ℕ×ℕ in which every pair occurs and j_n <= n.
For S_1,...,S_N in 𝓕 let q^1,q^2,... be the elements of S_1,...,S_N, written one after the other; there are at least N of them.
**Definition.** T(e,δ) is the set of all finite sequences (S_1,...,S_N) in 𝓕, N >= 0, such that S_1 has one element, ||e(q)|| <= 1 for all q in S_1,...,S_N, and for 1 <= n < N, with x = e(q^{j_n}): ||e(q)-x|| >= δ for all q in S_{n+1}, and {e(q)-x : q in S_{n+1}} is k_n-null.
T(e,δ) is a tree on 𝓕 (closed under initial segments).

(T1) *If T(e,δ) has an infinite branch, then [e] fails the PCP.* Let B be the set of all e(q), q in the sequences S_i of the branch. For every element x = e(q^j) of B and every k there is n with (j_n,k_n) = (j,k). So (F4) can be applied with δ' = δ.
(T2) *If [e] fails the PCP, then T(e,δ) has an infinite branch for some δ in (0,1].* Let A ⊂ [e] be δ_0-bad; by scaling we may assume A ⊂ ½B_X, δ_0 <= 1. Let δ = δ_0/4, ε_n = 2^{-n-6}δ_0. We construct S_n and for every q^i a point y_i in A. Let y_1 in A and S_1 = (q^1) with ||e(q^1)-y_1|| < ε_1.
Let S_1,...,S_n be constructed, (j,k) = (j_n,k_n). By (F3) and (F1) there is a finite 2k-null set W ⊂ D_A(y_j). For w in W choose q in Q with ||e(q)-e(q^j)-w|| < min(ε_{n+1},1/(2k)), and let y_j+w in A be the point that belongs to q. These q form S_{n+1}.
Then {e(q)-e(q^j)} is k-null, ||e(q)-e(q^j)|| >= δ_0/2-ε_{n+1} >= δ, and ||e(q)|| <= ½+sum ε_n <= 1, because the errors ||e(q^i)-y_i|| add up along the way from q^1 to q^i, with different n.
(T3) *For s = (S_1,...,S_N) the set {e in X^ℕ : s in T(e,δ)} is a Borel set.* The conditions on norms are closed. The condition "k-null" for {e(q)-e(q^j) : q in S} means h(e) < 1/k, where h(e) = max over (f_1,...,f_k) in (B_{X^*})^k of min_{q in S} max_{l<=k} |f_l(e(q)-e(q^j))|. The maximum exists by weak* compactness.
And |h(e)-h(e')| <= max_{q in S} ||e(q)-e'(q)|| + ||e(q^j)-e'(q^j)||, so h is continuous.

Let 𝔅_K be the set of the normalized basic sequences in X with basis constant <= K. It is a closed subset of the Polish space X^ℕ. By (T3) e -> T(e,δ) is a Borel map from 𝔅_K into the space of the trees on the countable set 𝓕. If X is a counterexample, all these trees are well-founded, by (T1). The image of 𝔅_K is an analytic set of well-founded trees.
By the boundedness theorem (Lusin and Sierpinski; see Kechris, *Classical Descriptive Set Theory*, Section 31) their ranks are bounded by a countable ordinal. The second part of Theorem 6 follows: if the ranks are not bounded by a countable ordinal, then some T(e,δ), e in 𝔅_K, is not well-founded, and [e] fails the PCP by (T1). ∎

## 7. Remarks and reasons to doubt

1. No literature search was made for these statements. Theorem 4 (i) for spaces without l_1 is the theorem of Ghoussoub and Maurey; I do not know if they or others have the version for sets. Games with finite-codimensional subspaces are standard (asymptotic structure: Maurey, Milman, Tomczak-Jaegermann). The proof of Theorem 1 is the construction of Bourgain, Rosenthal, and Girardi and Johnson; the new part is the use of Lemma H in every round. The boundedness argument is in the style of Bourgain (1980). Proposition 8 is a routine application of the Elton-Pajor theorem.
2. All conditions are necessary conditions. I do not know if a space with these properties exists. I also do not know if they are sufficient.
3. Theorem 4 (ii) does not say that the l_1^m-systems are null at y. By Corollary 3 (a) every set of m moves near y is killed by k functionals, if "near" is understood depending on m.
4. A counterexample contains a counterexample with a finite-dimensional decomposition with constant <= 2: in the proof of Theorem 1 take one round and E_1 = the span of small perturbations of the elements of a k-null family (as in the proof of Corollary 3 (a)), without any condition on the basis constant. (This is known: Bourgain, Rosenthal; Ghoussoub, Maurey.)
5. Places to check first: Lemma 7 (the order of the choices), the strategy in Corollary 3 (b) and its use for Theorem 4 (i), Case 2 of Proposition 8, (T2) and (T3).
