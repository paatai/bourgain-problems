# Reading of PCP-PARTIAL-3.md (by the writer of the paper)

Text read: `PCP-PARTIAL-3.md`, sha256 104e32dfe7cf5d3d3d9cdb9d795ee97a71eb5c7c41d0a5234baa1efc0e8d83e5, all 163 lines.
Date: 22 December 2026. I am an AI. I had no part in this text. I have not seen another report on it.

## 1. Result

1. **All statements are right as stated: Theorem 1, Theorem 2, Corollary 3 (a)-(c), Theorem 4 (i)-(ii), Corollary 5, Theorem 6, Lemma 7, Proposition 8, (F1)-(F4), (T1)-(T3).** I found no gap. Real and complex scalars are covered where this is claimed. The question for the PCP stays open; the text says so.
2. **Corollary 5 is not new.** It is contained in Theorem 2.4 of G. López-Pérez and J. A. Soler Arias, *The point of continuity property in Banach spaces not containing l_1*, Israel J. Math. 191 (2012), 347-361. Theorem 4 (i) follows from it in one line. So the text must give this credit, and neither the note nor the sheet may present Corollary 5 as ours. Details in Section 4.
3. **Recommendation.** No new theorem from this text for the CCP note and for the sheet. One sentence with the credit is useful in both (Section 5).
4. The proofs can be shortened. With Theorem 1 and Proposition 5 of the CCP note Lemma 7 is almost trivial, and the constants 4000 C and 2 + 16000 C become 25 C and 52 C (Section 3).
5. **By-product (mine, new as far as I know, not checked by others).** A question that López-Pérez and Soler Arias asked because a positive answer would solve the PCP problem has a negative answer. The example is the set of all e_i - e_j in l_1. The proof is short and elementary (Section 6).

## 2. Statement by statement

| Item | Verdict | What I checked |
|---|---|---|
| (F1)-(F4) | right | F1: weak* open cover of (B_{X^*})^k. F3: the relatively weakly open set contains y and has diameter > δ, so it has a point at distance > δ/2 from y. F4: for given functionals g_1,...,g_p and θ > 0 take k >= p with max ‖g_i‖ <= kθ. |
| Lemma 7 | right | See below. |
| Theorem 1 | right | The product of the factors 1 + 2^{-i-1}, i >= 1, is at most e^{1/2} < 2. Partial sums: 2 + 4·4000 C. The errors ε_{n+1} on a path belong to different steps, so their sum is at most δ/64 (the text says δ/32). For fixed t the pairs (t,k), k = 1,2,..., belong to different steps, so ε_{n+1} -> 0 along them. |
| Theorem 2 | right | Open game, arbitrary move sets, axiom of choice (Gale and Stewart). Density: player I adds the kernels of φ_1,...,φ_p; the answers of player II stay legal for the strategy in the smaller game; for w near the sum of the E_i we get abs(φ_j(w)) < η' <= θ, so y + w is in A'. Functionals: if the union of the increasing sets M_i were k-null, then by F1 one M_i would be k-null. |
| Corollary 3 (a) | right | The map w -> w' = w - sum φ_i(w) e_i is linear, so dim E_1 <= n. This is the reason why the bound is for the dimension and not only for the number of elements. |
| Corollary 3 (b) | right | S_0 is in R because 0 is in the set. R is closed under weak limits of sequences: the first round of a stage uses dist(z_j - z, V) -> 0; an infinite sequence of stages is impossible by F1; at the end 1/(2k') + 1/(2k') and η'/2 + η'/2. |
| Corollary 3 (c) | right | One round with property (2). |
| Theorem 4 (i) | right | B is countable and δ/2-bad; X_1 is a counterexample; Corollary 3 (b) for X_1, B, δ/2. Every sequence in B has a weakly Cauchy subsequence (Rosenthal; Dor for complex scalars), so B is relatively countably compact in B_1(L), and B_1(L) is angelic (Bourgain, Fremlin, Talagrand, Theorem 3F). |
| Corollary 5 | right, known | Section 4. |
| Proposition 8 | right | See below. |
| Theorem 4 (ii) | right | Scaling to A in ½B_X changes the constant to c = r c_k, still independent of U and m. The complex case: "not k-null" gives 2k real functionals with maximum >= 1/(2k). |
| Theorem 6 | right | (T1) and (T2) with F4, F3, F1; q^{j_n} is defined before S_{n+1} because j_n <= n and every S_i is nonempty. (T3): the function h is Lipschitz in the values e(q), so continuous. The set of the normalized basic sequences with constant <= K is closed in X^ℕ. The image under a Borel map is analytic, and an analytic set of well-founded trees on a countable set has bounded ranks. |
| Section 0, "Known necessary conditions" | right | They agree with Section 1.6 of the paper. |
| Section 5 and Remarks 1-5 | right | Remark 1: "I do not know if they or others have the version for sets": they have it, see Section 4. |

**Lemma 7, the order of the choices.** The number n_i is known before player I chooses. The strategy of player II is a function, so player I may compute its answers E(V^1), E(V^2), ... before he makes his real choice V'. In the last case V' = V^{r(0)}, and the real answer is F = E(V^{r(0)}). The later spaces E(V^{r(i)}) are only used as sources of copies of F; they lie in X_0 = V^{r(0)+1}, which is contained in V'. So G is in V'. The two hypotheses of Lemma H hold with the constant 2: Φ_{r(0)} norms F and vanishes on X_0, and Φ_{r(p)} norms all copies up to p and vanishes on the later ones. The case {0} is contained in property (3). So there is no circle.

**Proposition 8.** I checked these points.
- Case 1. For every outcome the sample has at most n elements, so it is killed by k functionals, and one of them has mean value >= 1/k² = 2b. So the deviation is at least 2b - b = b. Symmetrization and contraction give the factor 4, so θ = b/4.
- Case 2. The separation argument gives a point of the convex hull with all coordinates >= b, and by Carathéodory a measure with finite support. Since W is k'-null and k' >= N, 2/b, for every outcome some w has all abs(f_i(w)) < b/2. So the deviation is at least b/2, and θ = b/8. The vectors g_1,...,g_N are functions on W with values in [-1,1], so the Elton-Pajor theorem applies in l_∞(W).
- The last step: the functional sum a_s g_s -> κ sum a_s s_l has norm <= 1 by the lower estimate; the random vectors u_l have E f_s(u_l) = κ s_l; so the mean of ‖sum s_l u_l‖ is at least κ m'. The vectors with the lower estimate are different from 0 and from each other, also up to the sign.
- c_k depends only on k; n and k' depend only on k and m.
- A test example: W = {e_i - e_j : ij an edge} in l_1 for a graph with large girth and large chromatic number. Small subsets are forests, so one functional kills them. W is k'-null when the chromatic number is large, and it contains l_1^m-systems (matchings).

I used these quoted theorems without proof: Gale-Stewart, Rosenthal and Dor, Bourgain-Fremlin-Talagrand 3F, Elton-Pajor, the contraction principle (Ledoux and Talagrand, Theorem 4.12), the boundedness theorem (Kechris, Section 31), and Lemma H with its remark (audited in `AUDIT-PCP-2.md`).

## 3. Simplifications

**(a) Lemma 7 and Theorem 1 from the CCP note.** Let n be the announced number. By Theorem 1 of the note (Lemma 6 and Proposition 5 there) V contains a finite-codimensional V' such that for every d <= n every d-dimensional subspace of V' lies in a finite-dimensional G in V' with bc(G) <= 25. (The property of Lemma 6 passes to smaller finite-codimensional subspaces, so one can treat d = 1,...,n one after the other.) Player I plays V'. He does not have to know the strategy of player II. If the answer E has property (1), use this; if it has property (2), use Proposition 5 with Z = V', which gives 24 C; if it has property (3), take Ẽ = E. So bc(Ẽ) <= 25 C in all cases, and the basis constant in Theorem 1 is at most 1.01(1 + 50 C) <= 52 C. One round with property (1) is Remark 7 of the note.

**(b) Theorem 4 (ii) without the game.** It follows from Theorem Q' of `PCP-PARTIAL-2.md` (Remark 7 of the note) and Proposition 8. The game is needed only for the stronger form of Corollary 3 (a) (dimension in place of number) and for 3 (b), (c) at the same points y.

**(c) Corollary 5 and a form of Corollary 3 (b) without the game and without Lemma H, with basis constant 1 + ε.** Suppose that every y in A lies in the smallest set S_y that contains {x in A : ‖x-y‖ > δ/2} and is closed under weak limits of sequences. Then y is the root of a well-founded tree in which every node that is not an end node is the weak limit of the sequence of its children, and the end nodes are points x of A with ‖x-y‖ > δ/2. Continue at every end node with its own tree. Now treat all pairs (node, m) one after the other. The difference between a child and its parent is taken so far out in the weakly null sequence that it is, up to a small error, in the common kernel of finitely many functionals that norm the span of the vectors that are already chosen. The perturbed differences form a basic sequence with constant 1 + ε. Let B be the set of the perturbed versions of those points of the tree that belong to A. Every nonempty relatively weakly open subset of B has diameter at least δ/4. So the closed span of the basic sequence fails the PCP. If A contains no sequence equivalent to the basis of l_1, then one step is enough (the weak closure is reached by sequences), and this is the proof of López-Pérez and Soler Arias.
So in a counterexample, for every bad set A the points y of A that are not in S_y are weakly dense in A.

## 4. What is known

**Corollary 5.** Theorem 2.4 of López-Pérez and Soler Arias (2012): let C be a closed bounded subset of a Banach space X that contains no sequence equivalent to the basis of l_1. Then C fails the PCP if and only if there is a seminormalized weakly null tree (x_A), A in ℕ^{<ω}, such that all sums of x_B over B <= A lie in C. Moreover the tree can be chosen such that it is a basic sequence in some order.
*Corollary 5 follows.* Let A be δ-bad without such a sequence, and let C be the norm closure of A. C contains no such sequence either (perturb it into A), and C fails the PCP. The closed span Y of the tree has a basis. It contains the bounded set of all the sums. By the first part of the theorem, used in Y, the space Y fails the PCP.
*Theorem 4 (i) follows* by using this for the bad set A' in its proof. The part of Corollary 5 on operators T : Z -> X follows as in the text.
*Sources.* I read the theorem with its proof in the thesis of Soler Arias (Granada 2012, Theorem 2.4, pages 26-30; local copy `audit-B/refs/soler_thesis2012.txt`). It uses a local form of the theorem of Rosenthal and of Bourgain, Fremlin and Talagrand (Proposition 1.6 there): if a bounded set A contains no sequence equivalent to the basis of l_1, then every point of its weak closure is the weak limit of a sequence in A. The review of the Israel J. Math. paper (by M. Petrakis for zbMATH, shown in the MaRDI portal, item Q1760383) states the same theorem with the same number 2.4 and with the basic tree. The paper itself was not open to me (Springer shows a bot check; I did not go around it).

**X without l_1.** Ghoussoub and Maurey, *G_δ-embeddings in Hilbert space II*, J. Funct. Anal. 78 (1988), Theorem IV.6. Not seen; quoted by López and Mena, Rocky Mountain J. Math. 27 (1997), p. 1183, and in the thesis (introduction and p. 3).

**The construction with finite null sets.** (F1), (F3), (F4) and Remark 4 are in Bourgain's work (course of 1979, Lemme 5.5 and Proposition 5.4, as quoted; Studia Math. 67 (1980)) and in Rosenthal, *Weak*-Polish Banach spaces*, J. Funct. Anal. 76 (1988), Lemmas 4.5, 4.6 and Theorem 4.2 (read). Theorem 1 with the property (*-K) is Proposition 5 of Girardi and Johnson (1995).

**Games and trees for the PCP.** López-Pérez and Soler Arias, *Trees and point of continuity property in Banach spaces*, Extracta Math. 26 (2011), 317-325, Remark 1: a game in which one player chooses finite-codimensional subspaces and the other one vectors in them; for separable X^* it describes the PCP. For general X they leave this open. The background is Odell and Schlumprecht (2002) and Maurey, Milman and Tomczak-Jaegermann (1995). The game of Theorem 1 is different: dimensions are announced, and property (2) and (3) are allowed. I found no source for Theorems 1, 2 and Corollary 3.

**Proposition 8 and Theorem 4 (ii).** I found no source. The scheme of proof is known: a minimax alternative and then sampling on both sides, controlled by a dimension of Vapnik-Chervonenkis type. In combinatorics it bounds the transversal number by the fractional transversal number.

**Theorem 6.** The method is that of Bourgain, *On separable Banach spaces, universal for all separable reflexive spaces*, Proc. Amer. Math. Soc. 79 (1980), 241-246. I found no source for the statement.

## 5. Recommendation

- **CCP note, Section 1.5 ("What stays open").** One sentence with the credit is useful: "López-Pérez and Soler Arias proved the following stronger form of the theorem of Ghoussoub and Maurey [LS12, Theorem 2.4]: if a space has a closed bounded subset that fails the PCP and contains no sequence equivalent to the unit vector basis of l_1, then it has a subspace with a basis that fails the PCP." No theorem of `PCP-PARTIAL-3.md` in the note. Remark 7 contains the part that has a short proof.
- **Sheet.** In the paragraph on the PCP the condition "a counterexample contains l_1" can become "every closed bounded subset of a counterexample that fails the PCP contains a sequence equivalent to the basis of l_1 (López-Pérez and Soler Arias)". This is a known result, so it needs no label.
- **Theorem 2, Theorem 4 (ii) and Theorem 6** are conditions on a space that perhaps does not exist. They are right, and they are useful for a later attempt. I would keep them in the repository with the label "audit only", if the auditor agrees, and not put them on the sheet now.
- **Changes in `PCP-PARTIAL-3.md`:** the credit to López-Pérez and Soler Arias at Theorem 4 (i) and Corollary 5; Remark 1 of Section 7.

## 6. By-product: a question of López-Pérez and Soler Arias has a negative answer

**The question.** A tree (x_A), A in ℕ^{<ω}, in X is *topologically weakly null* if 0 is in the weak closure of {x_{(A,n)} : n in ℕ} for every A. A space fails the PCP if and only if it contains a seminormalized topologically weakly null tree for which the sums along the branches are uniformly bounded (Extracta Math. 2011, Theorems 2.2 and 2.3). In a *full subtree* one keeps the root and, step by step, infinitely many children of every node that is kept; so all its branches are branches of the given tree. The authors ask (Extracta Math. 2011, Remark 2; thesis, pages xii and 52-53; Studia Math. 219 (2013), after Lemma 2.9 of arXiv:1309.3862):

(Q1) Does every seminormalized topologically weakly null tree have a full subtree that is a basic sequence in some order and is still topologically weakly null?
(Q2) Let (x_n) be a sequence that has 0 in its weak closure but not in its norm closure. Is there a basic subsequence that has 0 in its weak closure?

They note that a positive answer to (Q1) would give a positive answer to the PCP problem.

**Example 1 (the answer to (Q2) is no).** Let (e_i) be the unit vector basis of l_1, and let (x_n) be an enumeration of the vectors e_i - e_j, i < j. Then ‖x_n‖ = 2.
*0 is in the weak closure.* Let f_1,...,f_k in l_∞ and β > 0. The vectors (f_1(e_i),...,f_k(e_i)), i in ℕ, form a bounded sequence in a k-dimensional space. So there are i < j with abs(f_l(e_i - e_j)) < β for all l.
*No linearly independent subset has 0 in its weak closure.* Let M be a linearly independent set of vectors x_n. The corresponding pairs {i,j} are the edges of a graph on ℕ. This graph has no cycle, because the sum of the vectors along a cycle, with suitable signs, is 0. So its vertices can be coloured with two colours such that the ends of every edge have different colours. Let f in l_∞ be 1 on the first colour and -1 on the second one. Then abs(f(x)) = 2 for all x in M.
A basic sequence is linearly independent, in every order. ∎

**Example 2 (the answer to (Q1) is no, also for trees with bounded sums along the branches).** Let (u_B) be the unit vector basis of c_0, indexed by the finite sequences B of natural numbers. In l_1 ⊕ c_0 with the maximum norm let
z_{A,i} = (2^{-|A|} e_i, u_{(A,i)}) for A in ℕ^{<ω}, i in ℕ, where |A| is the length of A.
Let n -> (i_n,j_n) be an enumeration of the pairs i < j. Let x_∅ = (0,u_∅) and x_{(A,n)} = z_{A,i_n} - z_{A,j_n}.
- All norms lie in [1,2].
- The sums along the branches have norm at most 4: the l_1-parts have the norms 2, 1, 1/2, ..., and the c_0-parts have disjoint supports.
- The tree is topologically weakly null: for fixed A the sequence (z_{A,i})_i is bounded, and the first argument in Example 1 applies.
- So the bounded set of all sums along initial parts of the branches fails the PCP.
- Let a full subtree be a basic sequence in some order. The children of the root that belong to it are linearly independent, and they are differences z_{∅,i} - z_{∅,j}. As in Example 1, the pairs {i,j} form a graph without cycles. Let f be the functional (±1) on l_1 from Example 1, extended by 0 to c_0. Then abs(f(x)) = 2 for all these children. So the subtree is not topologically weakly null. ∎

*Remarks.* (1) Example 2 is no counterexample to the PCP problem, because l_1 ⊕ c_0 has a basis. It shows that one cannot solve the problem by thinning out a given tree. One has to add vectors (as in Lemma H and in the CCP note) or to choose another bad set. (2) Example 2 was checked by a small program in exact arithmetic (norms, sums, relations along cycles, the functional). (3) A web search, a search on arXiv and a search in our local references gave no earlier answer to (Q1) and (Q2). This is not a complete literature search; we have no access to MathSciNet. (4) The appendix gives a quantitative version for trees that are linearly independent. It is not needed here.

*Possible use.* Example 1 fits as a short remark (about ten lines) into the CCP note, because it explains why the PCP question is not solved by passing to subsequences. Label at the moment: checked only by me.

## 7. What I did not check

- The proof of Lemma H (I rely on `AUDIT-PCP-2.md`; for the simplification in Section 3 (a) I rely on my own line-by-line check of the CCP note).
- The original papers of Ghoussoub and Maurey (1988), López-Pérez and Soler Arias (Israel J. Math. 2012) and Bourgain (1979): not accessible, known from the sources named above.
- Whether the necessary conditions can hold together, that is, whether they contain a contradiction.

## Appendix. A quantitative version of the examples (not needed above)

In Examples 1 and 2 the vectors are linearly dependent. The following lemma shows that this is not essential: small independent parts do not help.

**Lemma (orders of the edges of a graph).** Let G be a finite graph with chromatic number χ >= 3 and λ in (0,1]. For an edge e with ends i, j (in a fixed order) let d_e = e_i - e_j in l_1(V), and let z_e = (λ d_e, u_e) in l_1(V) ⊕_∞ l_∞(E). Then for every order of the edges the basis constant of (z_e) is at least λ(χ-2)/2.

*Proof.* (1) A subsequence does not have a larger basis constant. So we may pass to a minimal subgraph with chromatic number χ. It is connected and has no cut vertex: otherwise it is the union of two smaller graphs with one common vertex v; both have a colouring with χ-1 colours, and we may assume that v has the same colour in both.
(2) Let e_1,...,e_m be the edges in the given order. For 0 < s < m let T_s be the set of the vertices that belong to one of the edges e_1,...,e_s and also to one of the edges e_{s+1},...,e_m. *There is s with #T_s >= χ-2.* For a vertex v let s(v) be the largest index of an edge at v. Colour the vertices one after the other, in the order of decreasing s(v), always with the first colour that no coloured neighbour has. Let s = s(v), and let u be a neighbour of v that is coloured before v. Then s(u) >= s, and the edge uv has an index <= s. If s(u) > s, then u is in T_s. If s(u) = s, then uv = e_s. So v has at most #T_s + 1 coloured neighbours if s < m, and at most one if s = m. So max_s #T_s + 2 colours are enough.
(3) Fix s. Let B be the bipartite graph (with multiple edges) whose nodes are the components of the graph with the edges e_1,...,e_s and the components of the graph with the edges e_{s+1},...,e_m; every v in T_s is an edge of B that joins the two components that contain v. B is connected. No v in T_s is a bridge of B: otherwise B without v has two parts; the unions of the components in these parts have only the vertex v in common, every edge of the graph lies in one of them, and both have other vertices; so v is a cut vertex. Hence every edge of B lies on a cycle of B, and a random element of the cycle space of B over the field with two elements contains it with probability 1/2. So there is N in T_s with #N >= #T_s/2 such that every component of both kinds contains an even number of elements of N.
(4) In a connected graph every set of vertices with an even number of elements is the set of the vertices of odd degree of some set of edges. So there are J_1 in {e_1,...,e_s} and J_2 in {e_{s+1},...,e_m} for which N is the set of the vertices of odd degree. In J = J_1 ∪ J_2 all degrees are even, so J is a disjoint union of cycles. We orient these cycles and get signs a_e (e in J) with sum_{e in J} a_e d_e = 0. At every v in N the coordinate of sum_{e in J_1} a_e d_e is a sum of an odd number of signs, so it is not 0. Hence ‖sum_{e in J_1} a_e d_e‖ >= #N >= #T_s/2.
(5) So sum_{e in J} a_e z_e has norm 1, and one of its partial sums has norm at least λ #T_s/2. Use (2). ∎

*Consequence.* In Example 2 one may take x_{(A,n)} = (2^{-|A|}(e_{i_n} - e_{j_n}), u_{(A,n)}). This tree is linearly independent and has the same properties: if the children of the root in a full subtree have 0 in their weak closure, then their pairs form a graph that has no colouring with finitely many colours (otherwise the indicator functions of the colours are finitely many functionals, and one of them has modulus 1 at every child). By the theorem of de Bruijn and Erdős this graph has finite subgraphs with arbitrarily large chromatic number χ, and by the Lemma the basis constant is at least (χ-2)/2 for all of them.

*Check by computer.* With integers, on complete graphs with up to 11 vertices, on the Mycielski graphs with chromatic number 3 to 6, and on random graphs: for random orders and all s the program constructs N, J_1, J_2 and the signs and confirms (3)-(5). Step (2) was confirmed for about 400 random graphs with up to 9 vertices.
