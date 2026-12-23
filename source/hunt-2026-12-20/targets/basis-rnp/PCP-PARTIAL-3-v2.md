# PCP-PARTIAL-3, VERSION 2 — P003: what a counterexample to the PCP version must look like

Status: 22 Dec 2026, constructor (AI). Corrected version of `PCP-PARTIAL-3.md` (frozen copy, sha256 104e32dfe7cf5d3d3d9cdb9d795ee97a71eb5c7c41d0a5234baa1efc0e8d83e5), which was audited (`AUDIT-PCP-3.md`: VALID WITH MINOR FIXES). Version 2 itself has not been audited. No human has checked this text.
The PCP version of the problem stays OPEN: there is neither a proof nor a counterexample. This text proves necessary conditions for a counterexample. It uses Lemma H and the remark after it from `PCP-PARTIAL-2.md` (audited, AUDIT-PCP-2.md); everything else is proved here or is a quoted theorem.

**Changes against version 1.** Required fixes R1, R2, R3 and the optional fixes O2 to O5 of the audit. Theorem 4 is replaced by the stronger Theorem 4* of the auditor, with his short proof (O1). Corollary 5 and the old Theorem 4 (i) are marked as known: they follow from a theorem of G. López Pérez and J. A. Soler Arias (2012). The old Theorem 4 (ii) stays only in its finite form (Corollary 9).
Section 6 contains the auditor's equivalence with the ordinal index of B. Bossard and G. López (O6, now Proposition 10). Section 8 is my verdict on the two proofs of the auditor. Theorems 1, 2, 6, Corollary 3, Lemma 7 and Proposition 8 have the same statements and proofs as in version 1.

**Origin of the statements.** Constructor: Theorem 1, Theorem 2, Corollary 3, Theorem 6, Lemma 7, Proposition 8, Corollary 9. Auditor of PCP-PARTIAL-3 (AI): Theorem 4 with its proof, Proposition 10 with its proof. Known: Corollary 5 and its consequence after Theorem 4 (López Pérez and Soler Arias). As far as the auditor found, Theorem 1 (the game), Theorem 2, Corollary 3 (a) and (c), Theorem 6 and Proposition 8 are new.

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
(F4) If B is a nonempty bounded set, δ' > 0, and if for all x in B and k in ℕ the set {z-x : z in B, ||z-x|| >= δ'} is k-null, then every nonempty relatively weakly open subset of B has diameter >= δ', and every subspace that contains B fails the PCP.

## 1. Statements

**The game 𝔾_C(A,y,k,η).** Let A be δ-bad, y in A, k in ℕ, η > 0, C >= 1. In round i = 1,2,...
- player II announces a number n_i in ℕ; player I chooses V_i in cof(X); player II chooses a finite-dimensional subspace E_i of V_i that has at least one of the properties
  (1) dim E_i <= n_i;  (2) E_i C-embeds in every V in cof(X);  (3) bc(E_i) <= C.
- Player II wins in round i if the set {w in D_A(y) : dist(w, E_1+...+E_i) < η} is k-null.
Player II wins the game if she wins in some round. Otherwise player I wins.

So player II tries to build a k-null family of moves at y (up to the error η) in finitely many steps. The dimension of each step must be fixed *before* the finite-codimensional subspace is chosen, or the new piece must be a space that occurs everywhere in X, or a space with a good basis.

**Theorem 1.** Let A be δ-bad in X and C >= 1. If player II has a winning strategy in 𝔾_C(A,y,k,η) for all y in A, k in ℕ and η > 0, then X has a subspace with a Schauder basis (basis constant <= 2 + 16000 C) that fails the PCP.

(One round with property (2) is Theorem Q of `PCP-PARTIAL-2.md`, one round with property (1) is Theorem Q', and one round with property (3) is Proposition 5 of Girardi and Johnson (1995).)

**Theorem 2.** Let X be a counterexample, A a δ-bad set in X, and C >= 1. Then there is a weakly dense subset A_C of A such that for every y in A_C there are k in ℕ and η > 0 for which player I has a winning strategy in 𝔾_C(A,y,k,η).
In every play in which player I uses this strategy, all moves near the span Z of E_1, E_2, ... are killed by k functionals: there are f_1,...,f_k in B_{X^*} with max_l |f_l(w)| >= 1/k for all w in D_A(y) with dist(w,Z) < η.

**Corollary 3.** Let X be a counterexample, A δ-bad, C >= 1, y in A_C, and k, η as in Theorem 2.
(a) *The null families become large.* For every n there is a weak neighbourhood U of y such that no k-null subset of {w in D_A(y) : y+w in U} is contained in a subspace of dimension <= n. In particular every such k-null set has more than n elements.
(b) *y is not reached by sequences.* Let S be the smallest set that contains {x in A : ||x-y|| > δ/2} and is closed under weak limits of sequences. Then y is not in S. (But y is in the weak closure of {x in A : ||x-y|| > δ/2}, by (F3).)
(c) *The null families are not of a type that occurs everywhere.* There is V in cof(X) such that no finite-dimensional F in V has both properties: F C-embeds in every V' in cof(X), and {w in D_A(y) : dist(w,F) < η} is k-null.

**Theorem 4 (l_1-sequences of moves; Theorem 4* of AUDIT-PCP-3.md).** Let X be a counterexample and A δ-bad in X. There is a weakly dense subset A_0 of A such that for every y in A_0 there is c > 0 with the following property: every weak neighbourhood U of y contains a sequence (x_l) in A ∩ U with ||x_l - y|| > δ/2 and
||sum a_l (x_l - y)|| >= c sum |a_l| for all finite families of scalars (real or complex).

One can take for A_0 the set of all y in A that are not the weak limit of a sequence in {x in A : ||x-y|| > δ/2}. By Corollary 3 (b) this set contains every set A_C of Theorem 2.

**Corollary 5** (López Pérez and Soler Arias 2012, Theorem 2.4; not a result of this project)**.** Suppose that X has a δ-bad set A, for some δ > 0, such that A contains no sequence equivalent to the unit vector basis of l_1. Then X has a subspace with a Schauder basis that fails the PCP.
In particular this is so if T(B_Z) contains a δ-bad set for some bounded linear operator T : Z -> X and some Banach space Z that does not contain l_1. (For Z = X, T = Id this is the theorem of Ghoussoub and Maurey for spaces without l_1.)
Consequence for a counterexample X and a δ-bad set A in X: for every y in A and every weak neighbourhood U of y there is a sequence in {x in A ∩ U : ||x-y|| > δ/2} that is equivalent to the unit vector basis of l_1. (This was Theorem 4 (i) of version 1. Here the constant may depend on U.)

**Theorem 6 (a countable bound).** Let X be a separable counterexample, K >= 1 and 0 < δ <= 1. Then there is a countable ordinal α = α(X,K,δ) such that for every normalized basic sequence e in X with basis constant <= K the tree T(e,δ) of all attempts to construct a δ-bad set in [e] (Section 6) has rank <= α.
So for a given separable X that fails the PCP the following is enough for a positive answer: for some K and δ and for every countable ordinal α there is a normalized basic sequence e in X with basis constant <= K and rank T(e,δ) >= α.

**Proposition 10 (equivalence with an index of Bossard and López; `audit-PCP-3/REMARKS.md`, part E).** Let X be separable and fail the PCP. Then X has a subspace with a Schauder basis that fails the PCP if and only if sup{σ(Y) : Y ⊂ X a subspace with a Schauder basis} = ω_1. Here σ is the ordinal index of the PCP of Bossard and López (definition in Section 6).
Every space that fails the PCP has a separable subspace that fails it. So the PCP version of P003 asks exactly whether σ(X) = sup{σ(Y) : Y ⊂ X a subspace with a Schauder basis} for all separable X that fail the PCP. Bossard and López proved this equality for all separable X that do not contain l_1, and for all separable X with "finite-dimensional decomposition" in place of "Schauder basis" (their Theorem 5).

**Known necessary conditions** (for completeness). A counterexample has finite cotype (Girardi and Johnson 1995), contains l_1 (Ghoussoub and Maurey), is not isomorphic to a subspace of a Banach lattice without c_0 (there RNP = PCP by Bourgain-Rosenthal and Ghoussoub-Maurey, and Theorem C of this project applies),
has the CPCP (Theorem B of this project, real scalars), and fails the property (*-K) of Girardi and Johnson for every K (their Proposition 5).

## 2. Proof of Theorem 1

**Lemma 7.** Suppose that player II follows some strategy in 𝔾_C(A,y,k,η), that it is player I's turn in round i, and let V be in cof(X). Then there are V' in cof(X), V' ⊂ V, and a finite-dimensional space Ẽ with E ⊂ Ẽ ⊂ V' and bc(Ẽ) <= 4000 C, where E is the answer of player II to the choice V_i = V'.

*Proof.* The number n = n_i is already announced. For V' in cof(X) let E(V') ⊂ V' be the answer of the strategy to V_i = V'. Put V^1 = V and V^{r+1} = V^r ∩ (∩_{φ in Φ_r} ker φ), where Φ_r is a finite subset of B_{X^*} with ||u|| <= 2 max_{φ in Φ_r} |φ(u)| for u in E(V^1)+...+E(V^r).
If some E(V^r) has property (3), for instance E(V^r) = {0}, let V' = V^r, Ẽ = E(V^r). If some F = E(V^r) ≠ {0} has property (2), put X_0 = V^{r+1}. Then ||x|| <= 2||x+z|| for x in F, z in X_0. By the remark after Lemma H and Lemma H there is a finite-dimensional G ⊂ X_0 with bc(F+G) <= 2000 C. Let V' = V^r, Ẽ = F+G.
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

*Theorem 2.* The game is open for player II: if she wins, she wins after finitely many rounds. So one of the players has a winning strategy (Gale and Stewart 1953; the sets of moves may be arbitrary). For the density and for Corollary 3 it is enough that player II has no winning strategy, and this follows from Theorem 1 without determinacy. If player II had one for all y in A, k and η, then X would not be a counterexample, by Theorem 1. So there are y in A, k, η such that player I has a winning strategy.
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

## 4. Proof of Theorem 4, Corollary 5, and a finite form of Theorem 4

**(RBFT)** *Let D be a countable bounded set in X that contains no sequence equivalent to the unit vector basis of l_1. If z in X is in the weak closure of D, then z is the weak limit of a sequence in D.*
This is known. Proof: let X_1 be the closed linear span of D ∪ {z}. By Rosenthal's l_1-theorem (Dor's in the complex case) every sequence in D has a weakly Cauchy subsequence. Regard an element x of X_1 as the continuous real function f -> Re f(x) on the compact metrizable space L = (B_{X_1^*}, weak*).
Pointwise convergence on L is weak convergence, also for complex scalars, because Im f(x) = Re((-i f)(x)). So every sequence in D has a subsequence that converges pointwise on L, and the limit is a function of the first Baire class.
So D is relatively countably compact in the space B_1(L) of the functions of the first Baire class with the topology of pointwise convergence. By the theorem of Bourgain, Fremlin and Talagrand (Amer. J. Math. 100 (1978), Theorem 3F: B_1(L) is angelic) every point of B_1(L) in the closure of D is the limit of a sequence in D. This holds for z. ∎

*Proof of Theorem 4 (from AUDIT-PCP-3.md, Section 7).* For y in A let S_0(y) = {x in A : ||x-y|| > δ/2}, and let A_0 be the set of the y in A that are not the weak limit of a sequence in S_0(y).

*Step 1. Let U be weakly open, A' = A ∩ U ≠ ∅ and A_0 ∩ U = ∅. Then X has a subspace with a Schauder basis that fails the PCP.* Every y in A' is the weak limit of a sequence in A' ∩ S_0(y). We construct nodes t one after the other, with points y_t in A' and x_t in X, x_root = y_root ≠ 0 (A' has more than one point, because its diameter is > δ), so that every node t gets children (t,1), (t,2), .... In step n we take the next child (t,j) as follows.
The vectors constructed so far span a finite-dimensional space. Take finitely many functionals φ in B_{X^*} that norm it up to the factor 1+2^{-n}. Take a late term z of the sequence that belongs to y_t, such that z - y_t = v + r with φ(v) = 0 for these φ and ||r|| < 2^{-n-6}min(δ,1). Let y_{(t,j)} = z and x_{(t,j)} = x_t + v.
The vectors v, together with x_root, form a basic sequence, because the products of the factors 1+2^{-n} are bounded; and ||v|| >= δ/4. The set B = {x_t} is bounded, because x_t - y_t is a sum of at most one vector r for every n. For fixed t we have v -> 0 weakly for j -> ∞, if the terms z are chosen later and later. A weakly null sequence is k-null for every k. By (F4) with δ' = δ/4 the closed span of the vectors v and x_root fails the PCP.
So in a counterexample A_0 is weakly dense in A.

*Step 2. The constant c.* Let y be in A_0, and suppose that no c exists. Then for every n there is a weak neighbourhood U_n of y such that no sequence (x_l) in S_0(y) ∩ U_n satisfies the estimate with c = 1/n. We may assume U_1 ⊃ U_2 ⊃ .... By (F3) and (F1) there are finite n-null sets W_n ⊂ {w in D_A(y) : y+w in U_n}. Let D = W_1 ∪ W_2 ∪ .... Then 0 is in the weak closure of D.
D contains no sequence equivalent to the basis of l_1: let (d_l) in D satisfy ||sum a_l d_l|| >= c sum |a_l| for all finite families, c > 0, and let n >= 1/c. The d_l are different from each other, and W_1 ∪ ... ∪ W_{n-1} is finite. So y + d_l is in S_0(y) ∩ U_n for all large l, and these points contradict the choice of U_n.
By (RBFT) there is a sequence in D that tends weakly to 0. So y is the weak limit of a sequence in S_0(y). This contradicts y in A_0. ∎

*Proof of Corollary 5.* The theorem of López Pérez and Soler Arias (Theorem 2.4 of the paper of 2012; Teorema 2.4 of the thesis of Soler Arias) says: a nonempty closed bounded subset C of a Banach space that contains no sequence equivalent to the basis of l_1 fails the PCP if and only if there is a seminormalized weakly null tree (x_s), s in ℕ^{<ω}, all of whose sums sum_{r<=s} x_r lie in C; and the tree can be chosen to be a basic sequence for some order.
Use it for the norm closure C of A; the closed span of the tree has a Schauder basis and fails the PCP.
The proof is also contained in what was said above: let A be δ-bad without l_1-sequences. By (F3) and (F1) every y in A is in the weak closure of a countable subset of S_0(y), so by (RBFT) it is the weak limit of a sequence in S_0(y). So A_0 = ∅, and Step 1 with U = X gives the assertion.
If A ⊂ T(B_Z) and x_l = Tz_l (z_l in B_Z) is a sequence in A that is equivalent to the basis of l_1, then c sum|a_l| <= ||sum a_l x_l|| <= ||T|| ||sum a_l z_l|| <= ||T|| sum|a_l|. So (z_l) is equivalent to the basis of l_1, and Z contains l_1.
*The consequence for a counterexample.* Let U_0 be the weak interior of U and A' = {x in A ∩ U_0 : ||x-y|| > δ/2}. The ball y+(δ/2)B_X is weakly closed, so A' is relatively weakly open in A. By (F3) it is not empty. So A' is δ-bad, and by Corollary 5 it contains a sequence that is equivalent to the basis of l_1. ∎

**A finite form.** The rest of this section gives finite l_1^m-systems with a constant that depends only on the number k of Theorem 2. This is the only information that is not contained in Theorem 4.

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

**Corollary 9 (finite form of Theorem 4).** Let X be a counterexample, A a δ-bad set in X with A ⊂ ½B_X (this is only a scaling), C >= 1, y in A_C, and k as in Theorem 2. Then for every weak neighbourhood U of y and every m in ℕ there are x_1,...,x_m in A ∩ U with ||x_l - y|| > δ/2 and ||sum a_l (x_l-y)|| >= c sum |a_l| for all real a_1,...,a_m. Here c = c_k for real spaces and c = c_{2k} for complex spaces.

*Proof.* D_A(y) ⊂ B_X.
*Real scalars.* Let U and m be given. Take n and k' from Proposition 8 and the neighbourhood U_n from Corollary 3 (a). By (F3) and (F1) there is a finite k'-null set W ⊂ {w in D_A(y) : y+w in U∩U_n}. By Corollary 3 (a) no subset of W with at most n elements is k-null. Proposition 8 gives w_1,...,w_m in W. Let x_l = y+w_l.
*Complex scalars.* Regard X as a real space X_ℝ. The real functionals of norm <= 1 are the real parts of the f in B_{X^*}. If M is k'-null in X, then it is k'-null in X_ℝ. If M is not k-null in X, it is killed by f_1,...,f_k; then for every w in M one of the 2k numbers |Re f_l(w)|, |Im f_l(w)| is >= 1/(2k), so M is not 2k-null in X_ℝ.
So Proposition 8 for X_ℝ and 2k in place of k gives the assertion with c = c_{2k}. ∎

The constant must depend on k: c_k <= 1/k (`audit-PCP-3/REMARKS.md`, part D: edges of graphs with large girth and large chromatic number in l_1).

## 5. What this says about the idea "null families in steps of bounded size"

Theorem 1 makes this idea precise: a tree of null families in which the size of each single step is fixed before the next finite-codimensional subspace is chosen is exactly a winning strategy of player II with property (1). If it exists at all points of one bad set, the PCP version is true for X.
Theorem 2 says that in a counterexample this fails at a weakly dense set of points of *every* bad set: at such a point y all moves that can be reached in steps of announced size are killed by k functionals. Nevertheless the k-null families exist arbitrarily near y; they need more and more elements, and the dimensions of their spans tend to infinity. Theorem 4 and Corollary 9 describe the geometry of the moves near y. Theorem 4 does not need the game; Corollary 9 uses Corollary 3 (a).

## 6. Proof of Theorem 6 and Proposition 10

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

**The index of Bossard and López** (Serdica Math. J. 24 (1998), 199-214). For a bounded weakly closed set C and ε > 0 let C'_ε = {x in C : diam(V ∩ C) > ε for every weak neighbourhood V of x}. Let (B_X)^0_ε = B_X, (B_X)^{α+1}_ε = ((B_X)^α_ε)'_ε, and take intersections at limit ordinals. Let σ_ε(X) be the first ordinal α with (B_X)^α_ε = ∅, and ω_1 if there is none; σ(X) = sup_{ε>0} σ_ε(X).
For separable X one has σ(X) < ω_1 if X has the PCP, and σ(X) = ω_1 if not.

*Proof of Proposition 10 (from `audit-PCP-3/REMARKS.md`, part E; two steps are written out).* If Y ⊂ X has a Schauder basis and fails the PCP, then σ(Y) = ω_1. For the other direction suppose that every subspace of X with a Schauder basis has the PCP. Then X is a counterexample; let α(K,δ) = α(X,K,δ) < ω_1 be the ordinals of Theorem 6.
Let Y ⊂ X have a normalized basis e with constant <= K in ℕ, let 0 < ε <= 1, and let (B_Y)^β_ε ≠ ∅.
*Claim: the rank of T(e,ε/8) is >= β.* Put D^γ = ½(B_Y)^γ_ε for γ <= β. Let y in D^γ and γ' < γ. Then 2y is in ((B_Y)^{γ'}_ε)'_ε, so every weak neighbourhood of 2y contains a point of (B_Y)^{γ'}_ε at distance > ε/2 from 2y (otherwise the intersection would have diameter <= ε). So every weak neighbourhood of y contains some z in D^{γ'} with ||z-y|| > ε/4.
So for every k the set of these differences z-y is 2k-null, and by (F1) there is a finite 2k-null set of them. Now use the construction in (T2) with δ_0 = ε/2 (so δ = δ_0/4 = ε/8, and the condition on the moves is ||w|| > δ_0/2 = ε/4), but with points y_i that are only required to be in B_Y/2. We say that a sequence (S_1,...,S_N), N >= 1, is of type γ if it comes from this construction and all points y_i that belong to it are in D^γ.
Then its rank in T(e,ε/8) is >= γ. This is proved by induction on γ. For γ' < γ choose the points of the next step in D^{γ'}. As D^γ ⊂ D^{γ'}, the longer sequence is of type γ', and its rank is >= γ' by induction. So the rank of (S_1,...,S_N) is >= sup{γ'+1 : γ' < γ} = γ. Start with a point y_1 in D^β. This proves the claim.
So β <= α(K,ε/8). The tree T(e,δ), hence its rank, does not increase if δ increases, and σ_ε(Y) <= σ_1(Y) for ε > 1. So σ(Y) <= sup{α(K,1/j) : K, j in ℕ} + 1 for all Y with a Schauder basis (a basis may be normalized without a change of its constant). The right-hand side is a countable ordinal, so the supremum of the σ(Y) is < ω_1. ∎

## 7. Remarks and reasons to doubt

1. *Credits.* Corollary 5 is known. It follows from Theorem 2.4 of G. López Pérez and J. A. Soler Arias, The point of continuity property in Banach spaces not containing l_1, Israel J. Math. 191 (2012), 347-361 (proof also in the thesis of Soler Arias, Granada 2012, Teorema 2.4). The consequence for a counterexample after Corollary 5 (Theorem 4 (i) of version 1) follows from the same theorem. For spaces without l_1 this is Theorem IV.6 of Ghoussoub and Maurey (J. Funct. Anal. 78 (1988), 271-305).
Games with finite-codimensional subspaces are standard: Maurey, Milman and Tomczak-Jaegermann (asymptotic structure), Odell and Schlumprecht (Trans. Amer. Math. Soc. 354 (2002)), Odell, Schlumprecht and Zsák (arXiv:0706.0651; there integers are announced, too). Deville and Matheron (Proc. London Math. Soc. 95 (2007), Theorem 3.9) characterized the PCP by a game in which one player chooses finite-codimensional affine subspaces.
The background of Theorem 6 and Proposition 10 is the ordinal index of Bossard and López (Serdica Math. J. 24 (1998), 199-214). For (F1) see Bourgain, La propriété de Radon-Nikodym (1979), Lemme 5.5, and Rosenthal, J. Funct. Anal. 76 (1988), Lemma 4.5.
The proof of Theorem 1 is the construction of Bourgain, Rosenthal, and Girardi and Johnson; the new part is the use of Lemma H in every round. The boundedness argument is in the style of Bourgain (Proc. Amer. Math. Soc. 79 (1980)). Proposition 8 combines known tools (duality of linear programming, symmetrization, the Elton-Pajor theorem).
2. All conditions are necessary conditions. I do not know if a space with these properties exists. I also do not know if they are sufficient.
3. Theorem 4 and Corollary 9 do not say that the l_1-sequences or l_1^m-systems are null at y. An l_1-sequence with a lower estimate c is killed by one functional of norm 1 (with the bound c in place of 1/k). By Corollary 3 (a) every set of m moves near y is killed by k functionals, if "near" is understood depending on m.
4. A counterexample contains a counterexample with a finite-dimensional decomposition with constant <= 2: in the proof of Theorem 1 take one round and E_1 = the span of small perturbations of the elements of a k-null family (as in the proof of Corollary 3 (a)), without any condition on the basis constant. (This is known: Bourgain, Rosenthal; Ghoussoub, Maurey.)
5. The constants in Lemma 7 and Theorem 1 are not best possible. A second reader (`audit-PCP-3/READING.md`, Section 3) proposes a shorter proof of Lemma 7 with the constant 25C (and 52C in Theorem 1) that uses the note on the CCP. I have not checked this proposal, and it is not used here.
6. Reasons to doubt. The new statements were checked only by AI workers. The literature search is not complete (no access to MathSciNet and to some of the old papers, see Section 10 of the audit). All results are conditions on a space that perhaps does not exist.

## 8. My verdict on the two proofs of the auditor (constructor, 22 Dec 2026)

I read Theorem 4* (AUDIT-PCP-3.md, Section 7) and part E of `audit-PCP-3/REMARKS.md` line by line.

**Theorem 4*: correct.** Step 1: the sequences may be taken in A', because U is weakly open; the splitting z - y_t = v + r exists, because finitely many functionals tend to 0 on z - y_t; the errors r belong to different n, so x_t - y_t is bounded; the children of a fixed node give a weakly null sequence v with ||v|| >= δ/4; (F4) applies. No property of X is used in this step, so it also gives Corollary 5.
Step 2: the negation is formed correctly (one U_n for every n, then intersections); D is bounded and countable, and 0 is in its weak closure, because W_n is n-null; an l_1-sequence in D has only finitely many terms in W_1 ∪ ... ∪ W_{n-1}, because its terms are different; so it would give an l_1-sequence in S_0(y) ∩ U_n with the forbidden constant 1/n. (RBFT) applies to the countable set D. The bullet that derives the old Theorem 4 (i) from Theorem 4* is correct, too.
It is stronger than the old Theorem 4 (ii) (infinite sequences, one constant for all U) and it does not need Lemma H, the game or Proposition 8. So it replaces Theorem 4.

**Part E (Proposition 10): correct.** The derivation is the one of Bossard and López (I compared the definitions of C'_ε, σ_ε and σ with the text of their paper). The point at distance > ε/2 exists by the diameter condition; the numbers ε/2, ε/4, ε/8 agree with (T2) for δ_0 = ε/2; the norms ||e(q)|| <= 1 hold, because all points y_i are in ½B_Y; the induction on γ is right also at limit ordinals; the monotonicity in δ and ε is right. The separable case is enough, because a countable bad set exists ((F3), (F1), (F4)).
The only additions that I made are two small explanations (the point at distance > ε/2, and the formula sup{γ'+1 : γ' < γ} = γ). The proposition completes Theorem 6: the bound of the ranks is not only necessary, but for separable X that fail the PCP its failure is equivalent to a positive answer.
**Parts A to D: I read them, too, and found no error.** A: a linearly independent subset of {e_i - e_j} is the edge set of a forest, hence bipartite, hence killed by one functional ±1. B: the first coordinates f_A(1+(r_i-r_j)/2) are >= 0 with integral 1, and (p_i) is equivalent to the basis of l_1, so A can be used at every node.
C (the PCP is characterized by the game of López Pérez and Soler Arias): the rank argument is right. The points to check were the choice of the radii (only finitely many earlier radii, so the minimum is > 0), the inclusion X_{n+1} ⊂ X_n (so φ(s_m) = φ(s_n)), and property (1) for z = c_m in jB_X. D: both remarks are right.
