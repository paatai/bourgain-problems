<!-- Blind reconstruction for P003, Theorem 2 (failure of the CPCP; subspace with a basis). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-e1fe9dc3-7fa6-5d9a-8742-84436270251d) that saw only
the statement (no hint), not our proof; last part sent 16:10 UTC, 22 December 2026, joined here without changes by the coordinator.
No human has checked this text. -->

RESULT: the theorem is TRUE; complete proof found; no hint asked for or received. Verdict line: RECONSTRUCTED. The complete text of BLIND.md follows (nothing is left out).

# BLIND.md

Statement copied word for word at: Tue Dec 22 11:02:40 AM UTC 2026 (`date -u`)

## THE STATEMENT (word for word)

THE STATEMENT (it may be true or false; find out which)

Notation. X is a real Banach space, "subspace" = closed subspace.
- X has the CPCP (convex point of continuity property) if for every nonempty bounded convex set A in X and every eps > 0 there is a weakly open set U in X with U n A nonempty and diam(U n A) < eps.
- X has the PCP (point of continuity property) if the same holds for every nonempty bounded set A in X.
- X has the RNP (Radon-Nikodym property) if every bounded closed convex subset is dentable, equivalently if every bounded X-valued martingale converges almost everywhere in norm. RNP implies PCP, and PCP implies CPCP.

Theorem. If X fails the CPCP, then X has a subspace with a Schauder basis that fails the PCP (and so fails the RNP).

Known facts around it that you may use without proof: (1) J. Bourgain, "Dentability and finite-dimensional decompositions", Studia Math. 67 (1980), 135-148: a space failing the CPCP has a subspace with a finite-dimensional decomposition that fails the RNP; (2) Rosenthal's l_1 theorem and the theorem of Bourgain, Fremlin and Talagrand; (3) James' distortion theorem for l_1 and c_0; (4) Pelczynski, and Johnson, Rosenthal and Zippin: every finite-dimensional space is well complemented in a finite-dimensional space with a good basis. Remark: a finite-dimensional decomposition whose summands have bases with uniformly bounded basis constants gives a basis. The difficulty is that the finite-dimensional spaces that arise in Bourgain's construction may have no good bases.

---

## ANSWER

**The theorem is TRUE as stated.** Sections 0 to 5 contain a complete proof. It gives a subspace Y whose basis has basis constant at most 1202. No hint was asked for and none was received. (Final text written on 22 December 2026, 16:00–16:15 UTC.)

**Idea.** Let A be a closed bounded convex set all of whose nonempty relatively weakly open subsets have diameter at least a fixed number. I build a countable bounded set D such that every y ∈ D has, weakly as close to y as we like, further points y+u ∈ D with ‖u‖ ≥ c_0, and such that the finite sets of vectors u that are used lie in an FDD whose summands have bases with constants ≤ 300. Near a point of A such finite sets of vectors u are found in one of two ways. Either single vectors suffice (Lemma 5), or the averages of N vectors stay large for all N. In the second case I take the averages along the branches of a finite tree of height N, and I add e_l/N to the average that belongs to the branch l, where (e_l) is an l_1-basis that is chosen last. This moves the averages only by 1/N, but it forces their span to have a basis with constant ≤ 300, no matter how bad the finite-dimensional spaces in the tree are (Lemma 6). Section 4 is a gluing argument: it produces a set of points at which one and the same c_0 works.

## 0. Conventions and tools

Scalars are real. [M] is the linear span of M. B_X is the closed unit ball of X. For a finite set Φ ⊂ X* put Φ^⊥ = {x ∈ X : φ(x) = 0 for all φ ∈ Φ}. The basis constant of a basis is the supremum of the norms of its partial sum projections; the space {0} has the empty basis. "l_1 ⊂ X" means that X has a subspace isomorphic to l_1. The letters k, m, n, N denote integers, with k ≥ 1 and N ≥ 1.

**0.1 The set A and the number δ.** Since X fails the CPCP, there are a nonempty bounded convex set A_0 ⊂ X and ε_0 > 0 such that diam(U ∩ A_0) ≥ ε_0 for every weakly open U with U ∩ A_0 ≠ ∅. Let A be the norm closure of A_0. It is bounded, closed and convex. If U is weakly open and U ∩ A ≠ ∅, then U is norm open, so U ∩ A_0 ≠ ∅ and diam(U ∩ A) ≥ diam(U ∩ A_0) ≥ ε_0. Multiplying A and ε_0 by the same positive number, we may assume that A ⊂ ½B_X. So

    (0.1)  ‖a − a'‖ ≤ 1 for all a, a' ∈ A.

Put δ = ε_0/3. Then

    (0.2)  for every x ∈ A and every weak neighbourhood W of x there is z ∈ A ∩ W with ‖z − x‖ ≥ δ.

Indeed, we may take W weakly open; if (0.2) failed for W, then A ∩ W ⊂ x + δB_X and diam(A ∩ W) ≤ 2δ < ε_0. The set A and the number δ are fixed from now on.

**0.2 Dense finite sets.** Let ε > 0. A finite set F ⊂ X is called (k,ε)-dense if for all f_1,…,f_k ∈ B_{X*} there is u ∈ F with |f_i(u)| ≤ ε for i = 1,…,k. Such a set is not empty. If F is (k,ε)-dense, k' ≤ k and ε' ≥ ε, then F is (k',ε')-dense.

**Lemma 1.** (a) If 0 belongs to the weak closure of a set U ⊂ X, then for all k and ε > 0 some finite subset of U is (k,ε)-dense. (b) If a finite set S is (1,ε)-dense, then there are numbers p(s) ≥ 0 (s ∈ S) with Σ_s p(s) = 1 and ‖Σ_s p(s)s‖ ≤ ε.

*Proof.* (a) For u ∈ U let O(u) be the set of all (f_1,…,f_k) ∈ (B_{X*})^k with |f_i(u)| < ε for all i ≤ k. It is open for the product of the weak* topologies. Since 0 is in the weak closure of U, the sets O(u), u ∈ U, cover (B_{X*})^k, which is compact by Alaoglu's theorem. If O(u), u ∈ F, is a finite subcover, then F is (k,ε)-dense. (b) Otherwise the compact convex set conv S and the closed convex set εB_X are disjoint, and by Hahn–Banach there is f ∈ X* with ‖f‖ = 1 and f(s) > sup{f(v) : v ∈ εB_X} = ε for all s ∈ S. This contradicts the (1,ε)-density of S. ∎

**0.3 Almost orthogonal vectors.**

**Lemma 2.** Let G ⊂ X be a finite-dimensional subspace and 0 < ϑ ≤ 1.
(a) There is a finite set Φ ⊂ B_{X*} which is (1+ϑ)-norming for G, that is, ‖g‖ ≤ (1+ϑ) max{|φ(g)| : φ ∈ Φ} for all g ∈ G. For such a Φ we have ‖g‖ ≤ (1+ϑ)‖g+h‖ for all g ∈ G and h ∈ Φ^⊥.
(b) For every finite Φ ⊂ X* there is a bounded linear operator Q : X → X with Q(X) ⊂ Φ^⊥ such that for every σ > 0 there is a weak neighbourhood V of 0 with ‖Qv − v‖ ≤ σ for all v ∈ V.
(c) For every d > 0 there is a weak neighbourhood V of 0 such that ‖g‖ ≤ (1+ϑ)‖g+au‖ for all g ∈ G, all real a and all u ∈ V with ‖u‖ ≥ d.

*Proof.* (a) If G = {0} take Φ = {0}. Otherwise let g_1,…,g_r be a finite ϑ/(1+ϑ)-net in the unit sphere of G and let φ_i ∈ X* satisfy ‖φ_i‖ = 1 = φ_i(g_i). If g ∈ G, ‖g‖ = 1 and ‖g − g_i‖ ≤ ϑ/(1+ϑ), then φ_i(g) ≥ 1 − ϑ/(1+ϑ) = 1/(1+ϑ). So Φ = {φ_1,…,φ_r} is (1+ϑ)-norming. If h ∈ Φ^⊥, then ‖g+h‖ ≥ max|φ(g+h)| = max|φ(g)| ≥ ‖g‖/(1+ϑ).

(b) If [Φ] = {0} take Q = Id. Otherwise let φ_1,…,φ_r be a basis of [Φ]. Since these functionals are linearly independent, there are b_1,…,b_r ∈ X with φ_i(b_j) = 1 for i = j and φ_i(b_j) = 0 for i ≠ j. Put Qv = v − Σ_i φ_i(v)b_i. Then φ_j(Qv) = 0 for all j, so Qv ∈ Φ^⊥. Moreover ‖Qv − v‖ ≤ Σ_i |φ_i(v)|·‖b_i‖ ≤ σ on the weak neighbourhood V = {v : |φ_i(v)|·(1+Σ_j ‖b_j‖) < σ for all i}.

(c) Let Φ be the set from (a) for ϑ/3 in place of ϑ. Put τ = dϑ/8 and V = {u : |φ(u)| < τ for all φ ∈ Φ}. Let u ∈ V, ‖u‖ ≥ d and g ∈ G; by homogeneity we may assume ‖g‖ = 1. If |a| ≥ 2/d, then ‖g+au‖ ≥ |a|·‖u‖ − 1 ≥ 1. If |a| < 2/d, then

    ‖g+au‖ ≥ max|φ(g)| − |a|τ ≥ 1/(1+ϑ/3) − ϑ/4 ≥ 1/(1+ϑ),

because 1/(1+ϑ/3) − 1/(1+ϑ) = (2ϑ/3)/((1+ϑ/3)(1+ϑ)) ≥ (2ϑ/3)/((4/3)·2) = ϑ/4. ∎

**0.4 Two facts about l_1.**

**Lemma 3.** The space K_m = {b ∈ l_1^m : b_1+…+b_m = 0} has a basis with constant ≤ 1. The same is true for every finite l_1-sum of such spaces.

*Proof.* Let w_1,…,w_m be the unit vectors of l_1^m. The vectors w_j − w_{j+1} (1 ≤ j < m) form a basis of K_m (the empty basis if m = 1). If b = Σ_{j=1..m−1} c_j(w_j − w_{j+1}) and c_0 = c_m = 0, then b_j = c_j − c_{j−1}, so the norm of b is Σ_{j=1..m} |c_j − c_{j−1}|. The partial sum of b with the first n < m terms has the norm Σ_{j=1..n} |c_j − c_{j−1}| + |c_n|, and |c_n| = |c_m − c_n| ≤ Σ_{j=n+1..m} |c_j − c_{j−1}|. So partial sums do not increase the norm. In an l_1-sum put the bases of the summands one after the other: a partial sum projection is the identity on some summands, a partial sum projection on one summand and 0 on the others, so its norm is ≤ 1. ∎

**Lemma 4.** Let l_1 ⊂ X. For every finite set Φ ⊂ X* and every finite set Λ there are vectors e_l ∈ Φ^⊥ (l ∈ Λ) with ½ Σ_l |a_l| ≤ ‖Σ_l a_l e_l‖ ≤ Σ_l |a_l| for all real a_l (l ∈ Λ).

*Proof.* By James' distortion theorem there are z_1, z_2, … in X with ½ Σ_n |β_n| ≤ ‖Σ_n β_n z_n‖ ≤ Σ_n |β_n| for all finitely supported (β_n). Let r be the number of elements of Φ and let I(l), l ∈ Λ, be disjoint sets of r+1 integers. For each l the r+1 vectors (φ(z_n) : φ ∈ Φ) of the r-dimensional space of functions on Φ, n ∈ I(l), are linearly dependent. So there are numbers β_n (n ∈ I(l)) with Σ_{n∈I(l)} |β_n| = 1 and e_l := Σ_{n∈I(l)} β_n z_n ∈ Φ^⊥. The coefficients of Σ_l a_l e_l with respect to (z_n) are a_l β_n (n ∈ I(l)), and the sum of their absolute values is Σ_l |a_l|. ∎

## 1. Admissible sets, good points, and how they give the theorem

Put B_0 = 300.

**Definition 1.** Let E ⊂ X be a finite-dimensional subspace, θ > 0, k ≥ 1, ε > 0. A finite set F ⊂ X is (E,θ,k,ε)-admissible if there are finitely many finite-dimensional subspaces E_1,…,E_n of X (the *blocks*, n ≥ 0) such that

- (A1) F ⊂ E_1+…+E_n;
- (A2) every E_i has a basis with basis constant ≤ B_0;
- (A3) ‖e+x_1+…+x_m‖ ≤ (1+θ)‖e+x_1+…+x_n‖ for all e ∈ E, x_i ∈ E_i and 0 ≤ m ≤ n;
- (A4) F is (k,ε)-dense.

Remarks.

(R1) If F is (E,θ,k,ε)-admissible, E' ⊂ E, θ' ≥ θ, k' ≤ k and ε' ≥ ε, then F is (E',θ',k',ε')-admissible with the same blocks. A subset of F satisfies (A1), (A2), (A3) with the same blocks; so it is admissible as soon as it is dense enough.

(R2) If the blocks E_1,…,E_n satisfy (A3) for (E,θ_1), and the blocks L_1,…,L_r satisfy (A3) for (E+E_1+…+E_n, θ_2), then the sequence E_1,…,E_n,L_1,…,L_r satisfies (A3) for (E,θ) with 1+θ = (1+θ_1)(1+θ_2). Indeed, let y = e+x_1+…+x_n and z = z_1+…+z_r with x_i ∈ E_i and z_i ∈ L_i. Then ‖y‖ ≤ (1+θ_2)‖y+z‖, so ‖e+x_1+…+x_m‖ ≤ (1+θ_1)‖y‖ ≤ (1+θ_1)(1+θ_2)‖y+z‖ for m ≤ n; and ‖y+z_1+…+z_m‖ ≤ (1+θ_2)‖y+z‖ for m ≤ r.

(R3) Let 1+θ_n = (1+θ)^(2^(−n)) for n ≥ 1, and let u_1,…,u_m be vectors with ‖g‖ ≤ (1+θ_n)‖g+au_n‖ for all n ≤ m, g ∈ E+[u_1,…,u_{n−1}] and real a. By (R2) the lines [u_1],…,[u_m] satisfy (A3) for (E,θ), since the product of the numbers 1+θ_n is ≤ 1+θ. A line has a basis with constant 1. So every (k,ε)-dense subset of {u_1,…,u_m} is (E,θ,k,ε)-admissible.

**Definition 2.** Let P ⊂ A and c > 0. A point x ∈ A is (c,P)-good if for all (E,θ,k,ε) as in Definition 1 there is an (E,θ,k,ε)-admissible set F with

    ‖u‖ ≥ c  and  dist(x+u, P) < ε   for all u ∈ F.

"c-good" means (c,A)-good. We put dist(·,∅) = ∞. By (R1) it suffices to consider θ ≤ 1 and ε ≤ 1.

**Proposition A.** Let P ⊂ A be nonempty and c_0 > 0, and let every x ∈ P be (c_0,P)-good. Then X has a subspace Y with a basis (with constant ≤ 2+4B_0) such that Y fails the PCP.

*Proof.* Fix θ_j > 0 (j ≥ 1) such that the product of all 1+θ_j is ≤ 2. We construct finite sets D_0 ⊂ D_1 ⊂ …, finite-dimensional subspaces G_0 ⊂ G_1 ⊂ … with D_j ⊂ G_j, and for every y in D := D_0 ∪ D_1 ∪ … a companion x(y) ∈ P. Start with D_0 = {0}, G_0 = {0} and an arbitrary point x(0) =: x_0 of P.

Stage j ≥ 1. We are given a task (y,m) with y ∈ D_{j−1} and m ≥ 1. We arrange the tasks such that every pair (y,m) with y ∈ D and m ≥ 1 is the task of some stage after the construction of y. (Number the points of D in the order of their construction, y_0 = 0, y_1, y_2, …. Each stage adds a new point, so y_0,…,y_{j−1} exist before stage j. Let the task of stage j be (y_i,m), where (i,m) is the j-th pair in an enumeration of all pairs i ≥ 0, m ≥ 1 whose j-th pair always has i ≤ j−1.) Put ε_j = min(1/m, 2^(−j)). Since x(y) ∈ P is (c_0,P)-good, there is a (G_{j−1},θ_j,m,ε_j)-admissible set F_j with ‖u‖ ≥ c_0 and dist(x(y)+u,P) < 2^(−j) for all u ∈ F_j. Let D_j be the union of D_{j−1} and of all points y+u, u ∈ F_j. Let G_j be the sum of G_{j−1} and of the blocks of F_j. For u ∈ F_j choose x(y+u) ∈ P with ‖x(y)+u−x(y+u)‖ < 2^(−j). This is unambiguous: by (A3) the sum of the blocks of F_j meets G_{j−1} only in 0, and u ≠ 0, so y+u ∉ G_{j−1}; in particular y+u is a new point.

D is bounded. We have ‖x_0+y−x(y)‖ ≤ Σ_{i≤j} 2^(−i) for y ∈ D_j. This is clear for y = 0, and x_0+(y+u)−x(y+u) = (x_0+y−x(y)) + (x(y)+u−x(y+u)) gives the induction step. So ‖y‖ ≤ 1+‖x(y)−x_0‖ ≤ 2 for all y ∈ D.

Basis. Write all (nonzero) blocks of F_1, then those of F_2, and so on, as one sequence M_1, M_2, … . By (R2) ‖x_1+…+x_m‖ ≤ 2‖x_1+…+x_n‖ for x_i ∈ M_i and m ≤ n. So (M_i) is a finite-dimensional decomposition of Y := closed span of all M_i, with constant ≤ 2, and every M_i has a basis with constant ≤ B_0. Put these bases one after the other. A partial sum of y = x_1+x_2+… (x_i ∈ M_i) has the form x_1+…+x_{i−1}+x', where x' is a partial sum of x_i. Its norm is ≤ 2‖y‖+B_0‖x_i‖ ≤ (2+4B_0)‖y‖. So we have a basis of Y with constant ≤ 2+4B_0. Clearly D ⊂ Y.

Y fails the PCP. Let U be weakly open in Y with U ∩ D ≠ ∅ and let y ∈ U ∩ D. There are f_1,…,f_k ∈ B_{Y*} and ε > 0 such that z ∈ U whenever z ∈ Y and |f_i(z−y)| ≤ ε for all i ≤ k. Extend the f_i to elements of B_{X*}. Choose m ≥ k with 1/m ≤ ε, and let j be the stage with the task (y,m). Since F_j is (m,1/m)-dense, there is u ∈ F_j with |f_i(u)| ≤ ε for all i ≤ k. So y+u ∈ U ∩ D and ‖(y+u)−y‖ ≥ c_0. Hence diam(U ∩ D) ≥ c_0 for every weakly open U ⊂ Y that meets the bounded set D. ∎

So the theorem follows from Proposition A and from

**Proposition B.** There are a nonempty set P ⊂ A and c_0 > 0 such that every x ∈ P is (c_0,P)-good.

(A space that fails the PCP fails the RNP, as recalled in the statement.) The rest of the proof is devoted to Proposition B.

## 2. Proof of Proposition B if X has no subspace isomorphic to l_1

We show that every x ∈ A is (δ,A)-good. So P = A and c_0 = δ will do.

Let x ∈ A and S = {z−x : z ∈ A, ‖z−x‖ ≥ δ}. By (0.2), 0 is in the weak closure of S. By (0.1), S ⊂ B_X. By Lemma 1(a) there is for each n a finite (n,1/n)-dense set S_n ⊂ S. The union S' of these sets is countable, and 0 is in the weak closure of S' (given f_1,…,f_k ∈ B_{X*} and ε > 0, take n ≥ k with 1/n < ε). Let X_0 be the closed linear span of S'. It is separable and has no subspace isomorphic to l_1. By the theorem of Odell and Rosenthal every x** ∈ X_0** is a pointwise limit on B_{X_0*} of a sequence in X_0. So B_{X_0**}, restricted to the compact metrizable space T = (B_{X_0*}, weak*), is a pointwise compact set of functions of the first Baire class on T. By the theorem of Bourgain, Fremlin and Talagrand it is angelic: each point in the closure of a subset is the limit of a sequence in this subset. We apply this to S' and to the point 0, and obtain a sequence (s_j) in S' that converges to 0 weakly in X_0, hence weakly in X.

Now let (E,θ,k,ε) be given, θ ≤ 1. Let θ_n be as in (R3). Choose inductively a subsequence (u_n) of (s_j) such that u_n belongs to the weak neighbourhood of 0 which Lemma 2(c) gives for G = E+[u_1,…,u_{n−1}], ϑ = θ_n and d = δ. Since ‖u_n‖ ≥ δ, we have ‖g‖ ≤ (1+θ_n)‖g+au_n‖ for g ∈ G and real a. Since (u_n) is weakly null, Lemma 1(a) gives a finite (k,ε)-dense set F ⊂ {u_1,u_2,…}. By (R3) F is (E,θ,k,ε)-admissible. Moreover ‖u‖ ≥ δ and x+u ∈ A for u ∈ F. So x is (δ,A)-good. ∎

(This case does not use the convexity of A.)

## 3. Big and small tuples

*Setting.* Let S ⊂ X be a nonempty set and let 𝒰 be an ultrafilter on S that converges weakly to 0; that is, S ∩ V ∈ 𝒰 for every weak neighbourhood V of 0. Such an ultrafilter exists as soon as 0 is in the weak closure of S, because then the sets S ∩ V have the finite intersection property. Note that

    (3.1)  if U ∈ 𝒰, then 0 is in the weak closure of U,

since U ∩ V = U ∩ (S ∩ V) belongs to 𝒰 and so is nonempty for every weak neighbourhood V of 0.

**Definition 3.** Let c > 0 and N ≥ 1. A tuple (u_1,…,u_N) ∈ S^N is (c,N)-big if ‖(u_1+…+u_N)/N‖ ≥ c. For i = N−1, N−2, …, 0 we define by downward induction: (u_1,…,u_i) ∈ S^i is (c,N)-big if the set {u ∈ S : (u_1,…,u_i,u) is (c,N)-big} belongs to 𝒰. A tuple of length ≤ N which is not (c,N)-big is called (c,N)-small. Since 𝒰 is an ultrafilter, a tuple (u_1,…,u_i) with i < N is small if and only if {u ∈ S : (u_1,…,u_i,u) is small} ∈ 𝒰. For i = 0 there is only the empty tuple ∅. For given c and N it is either big or small.

**Lemma 5 (small case).** Let ‖s‖ ≥ d > 0 for all s ∈ S and let ∅ be (c,N)-small. Then for all E, θ, k as in Definition 1 there is an (E,θ,k,c)-admissible set F ⊂ S.

*Proof.* We may assume θ ≤ 1. Let θ_n be as in (R3) and m = k(2N−2)+1. We choose u_1,…,u_m ∈ S one after the other such that for n = 1,…,m:

- (i) all tuples (u_{n_1},…,u_{n_i}) with 1 ≤ i ≤ N and n_1 < … < n_i ≤ n are (c,N)-small;
- (ii) u_n lies in the weak neighbourhood V_n of 0 which Lemma 2(c) gives for G = E+[u_1,…,u_{n−1}], ϑ = θ_n and d.

Suppose that u_1,…,u_{n−1} are chosen. For 0 ≤ i ≤ N−1 and n_1 < … < n_i < n the tuple (u_{n_1},…,u_{n_i}) is small, by the induction hypothesis or, if i = 0, by the assumption on ∅. So the set of all u ∈ S for which (u_{n_1},…,u_{n_i},u) is small belongs to 𝒰. The intersection of these finitely many sets with S ∩ V_n belongs to 𝒰, so it is not empty, and we take u_n in it.

Let f ∈ B_{X*}. If there were indices n_1 < … < n_N with f(u_{n_i}) ≥ c for all i, then ‖(u_{n_1}+…+u_{n_N})/N‖ ≥ c, which contradicts (i). So f(u_n) ≥ c for at most N−1 indices n. The same holds for −f. Hence |f(u_n)| ≥ c for at most 2N−2 indices n. If f_1,…,f_k ∈ B_{X*}, then at most k(2N−2) < m indices n satisfy |f_r(u_n)| ≥ c for some r ≤ k. So there is n ≤ m with |f_r(u_n)| < c for all r ≤ k. This shows that F = {u_1,…,u_m} is (k,c)-dense. By (ii) and (R3), F is (E,θ,k,c)-admissible. ∎

**Lemma 6 (big case; the key lemma).** Let l_1 ⊂ X. Let x ∈ A, let S ⊂ A−x be nonempty, let 𝒰 be an ultrafilter on S that converges weakly to 0, let c > 0, and suppose that ∅ is (c,N)-big for arbitrarily large N. Then x is c'-good for every c' with 0 < c' < c.

*Proof.* Let (E,θ,k,ε) be given, θ ≤ 1 and ε ≤ 1. We need an (E,θ,k,ε)-admissible set F with ‖u‖ ≥ c' and dist(x+u,A) < ε for all u ∈ F. By (0.1), ‖s‖ ≤ 1 for all s ∈ S.

**Step 1 (numbers).** Put ε_1 = min(ε, c−c')/4. Choose N such that ∅ is (c,N)-big and 1/N ≤ ε_1. Put 1+θ_j = (1+θ)^(2^(−j)) for j ≥ 1. N is now fixed, and "big" means (c,N)-big.

**Step 2 (the tree).** Nodes are finite sequences t = (s_1,…,s_i) in S with 0 ≤ i ≤ N. The number |t| = i is the level of t, and t⌢s = (s_1,…,s_i,s). All nodes of our tree will be big. The root is ∅; it is big. The nodes of level < N are treated one after the other, level by level: first t_1 = ∅, then all nodes of level 1, then all nodes of level 2, and so on. The treatment of a node produces its finitely many successors. Let t_j be the node that is treated at the j-th place, and suppose that the finite-dimensional spaces H_1,…,H_{j−1} have been constructed. We choose in this order:

- (a) G_{j−1} = E+H_1+…+H_{j−1}; a finite set Φ_j ⊂ B_{X*} that is (1+θ_j)-norming for G_{j−1}; the operator Q_j : X → Φ_j^⊥ of Lemma 2(b); a weak neighbourhood V_j of 0 with ‖Q_jv − v‖ ≤ ε_1/3 for v ∈ V_j; and σ_j = ε_1/(3 max(1,‖Q_j‖)), so σ_j ≤ ε_1;
- (b) U_j = {u ∈ S ∩ V_j : t_j⌢u is big}. Since t_j is big and |t_j| < N, we have U_j ∈ 𝒰. By (3.1), 0 is in the weak closure of U_j;
- (c) a finite (k,σ_j)-dense set S(t_j) ⊂ U_j, by Lemma 1(a). The successors of t_j are the nodes t_j⌢s with s ∈ S(t_j). They are big;
- (d) numbers p(t_j,s) ≥ 0 (s ∈ S(t_j)) with sum 1 such that b_j := Σ_s p(t_j,s)s has norm ≤ σ_j, by Lemma 1(b); note that S(t_j) is (1,σ_j)-dense because k ≥ 1;
- (e) the vectors v(t_j⌢s) = Q_j(s−b_j), s ∈ S(t_j), and their linear span H_j.

Then

    (3.2)  Σ_{s∈S(t_j)} p(t_j,s) v(t_j⌢s) = Q_j(b_j−b_j) = 0;
    (3.3)  ‖v(t_j⌢s) − s‖ ≤ ‖Q_js − s‖ + ‖Q_j‖·‖b_j‖ ≤ ε_1/3 + ε_1/3 < ε_1, so ‖v(t_j⌢s)‖ ≤ 2;
    (3.4)  H_j ⊂ Φ_j^⊥.

After finitely many steps, say q, all nodes of level < N have been treated. Let Λ be the finite set of all nodes of level N; we call them leaves.

**Step 3 (the l_1-vectors).** Now Λ is known. Let Φ_{q+1} ⊂ B_{X*} be a finite set that is (1+θ_{q+1})-norming for G_q = E+H_1+…+H_q. By Lemma 4 there are e_l ∈ Φ_{q+1}^⊥ (l ∈ Λ) with

    (3.5)  ½ Σ_l |a_l| ≤ ‖Σ_l a_l e_l‖ ≤ Σ_l |a_l|   for all real a_l (l ∈ Λ).

Let H_{q+1} be the linear span of the e_l. By Lemma 2(a), ‖g‖ ≤ (1+θ_j)‖g+h‖ for g ∈ E+H_1+…+H_{j−1}, h ∈ H_j and 1 ≤ j ≤ q+1. The product of all 1+θ_j is ≤ 1+θ. Hence

    (3.6)  ‖e+h_1+…+h_m‖ ≤ (1+θ)‖e+h_1+…+h_{q+1}‖   for e ∈ E, h_j ∈ H_j, 0 ≤ m ≤ q+1.

**Step 4 (the set F).** For a leaf l = (s_1,…,s_N) and i ≤ N write s_i(l) = s_i and l|i = (s_1,…,s_i); we use the notation r|i also for other nodes r with |r| ≥ i. Put m(l) = (s_1(l)+…+s_N(l))/N and

    y_l = (1/N)( v(l|1)+v(l|2)+…+v(l|N)+e_l ),   F = {y_l : l ∈ Λ},   Z = [F].

By (3.3) and (3.5)

    (3.7)  ‖y_l − m(l)‖ ≤ ε_1 + 1/N ≤ 2ε_1.

*Norm.* The leaf l is big, that is, ‖m(l)‖ ≥ c. So ‖y_l‖ ≥ c−2ε_1 > c'.

*Distance.*

    (CONV)  x+m(l) = (1/N) Σ_{i≤N} (x+s_i(l)) ∈ A, because x+s_i(l) ∈ x+S ⊂ A and because A IS CONVEX.

So dist(x+y_l,A) ≤ 2ε_1 < ε.

*(A4).* Let f_1,…,f_k ∈ B_{X*}. Since S(∅) is (k,ε_1)-dense, there is s_1 ∈ S(∅) with |f_r(s_1)| ≤ ε_1 for all r ≤ k. Since S((s_1)) is (k,ε_1)-dense, there is s_2 ∈ S((s_1)) with |f_r(s_2)| ≤ ε_1 for all r ≤ k, and so on. After N steps we have a leaf l with |f_r(s_i(l))| ≤ ε_1 for all r ≤ k and i ≤ N. By (3.7), |f_r(y_l)| ≤ ε_1+2ε_1 < ε for all r ≤ k.

*(A1), (A3).* We use the single block Z. (A1) is clear. (A3) is trivial for m = 1, and for m = 0 it says ‖e‖ ≤ (1+θ)‖e+z‖ for e ∈ E and z ∈ Z; this is (3.6) with m = 0, because Z ⊂ H_1+…+H_{q+1}.

It remains to prove (A2) for Z.

**Step 5 (Z has a basis with constant ≤ 300).** For nodes t, r write t ≤ r if |t| ≤ |r| and r extends t. For a = (a_l : l ∈ Λ) ∈ ℝ^Λ put ‖a‖₁ = Σ_l |a_l| and y(a) = Σ_l a_l y_l, and for every node t let a(t) be the sum of all a_l with l ∈ Λ, l ≥ t. So a(l) = a_l for leaves l, and a(t) = Σ_{s∈S(t)} a(t⌢s) for |t| < N. If we collect the terms that belong to the same node, we get

    (3.8)  y(a) = h_1(a)+…+h_q(a)+h_{q+1}(a), where
           h_j(a) = (1/N) Σ_{s∈S(t_j)} a(t_j⌢s) v(t_j⌢s) ∈ H_j for j ≤ q, and h_{q+1}(a) = (1/N) Σ_l a_l e_l ∈ H_{q+1}.

By (3.6) and θ ≤ 1 we have ‖h_1(a)+…+h_q(a)‖ ≤ 2‖y(a)‖, hence ‖h_{q+1}(a)‖ ≤ 3‖y(a)‖. By (3.5), ‖h_{q+1}(a)‖ ≥ ‖a‖₁/(2N). So

    (3.9)  ‖a‖₁ ≤ 6N‖y(a)‖.

In particular a ↦ y(a) is a linear bijection of ℝ^Λ onto Z.

*Projections.* For nodes t ≤ r let p(t→r) be the product of the numbers p(r|i, s_{i+1}(r)) over |t| ≤ i < |r|, where s_{i+1}(r) is the (i+1)-st term of r (so p(r→r) = 1). Since the numbers p(t,s), s ∈ S(t), have sum 1, the sum of p(r→l) over all leaves l ≥ r is 1. Hence

    (3.10)  the sum of p(t→l) over all leaves l ≥ r is p(t→r), if t ≤ r.

For 0 ≤ i ≤ N define a linear map R_i : ℝ^Λ → ℝ^Λ by (R_i a)(l) = a(l|i)·p(l|i → l) for l ∈ Λ. In words: keep the masses a(t) of the nodes t of level i, and distribute each of them over the leaves above t according to the weights p. For every node r we have

    (3.11)  (R_i a)(r) = a(r) if |r| ≤ i,   and   (R_i a)(r) = a(r|i)·p(r|i → r) if |r| ≥ i.

(For |r| ≥ i use (3.10). For |r| ≤ i the left side is the sum of a(t) over the nodes t ≥ r of level i, and this is a(r).) From (3.11) we get R_iR_j = R_{min(i,j)}: the l-th coordinate of R_iR_ja is (R_ja)(l|i)·p(l|i → l); this is a(l|i)·p(l|i → l) if i ≤ j, and a(l|j)·p(l|j → l|i)·p(l|i → l) = a(l|j)·p(l|j → l) if j ≤ i. Moreover R_N = Id, and ‖R_i a‖₁ = Σ_{|t|=i} |a(t)| ≤ ‖a‖₁.

If |t_j| ≥ i, then by (3.11) and (3.2)

    h_j(R_i a) = (1/N)·a(t_j|i)·p(t_j|i → t_j)·Σ_{s∈S(t_j)} p(t_j,s) v(t_j⌢s) = 0.

If |t_j| < i, then h_j(R_i a) = h_j(a) by (3.11). Since the nodes were treated level by level, the indices j with |t_j| < i are 1,…,j(i) for some number j(i). Therefore

    (3.12)  y(R_i a) = h_1(a)+…+h_{j(i)}(a) + (1/N) Σ_l (R_i a)(l) e_l.

By (3.6) the vector h_1(a)+…+h_{j(i)}(a) has norm ≤ 2‖y(a)‖. By (3.5) and (3.9) the last term has norm ≤ ‖R_i a‖₁/N ≤ ‖a‖₁/N ≤ 6‖y(a)‖. So the linear maps π_i : Z → Z defined by π_i y(a) = y(R_i a) satisfy

    (3.13)  ‖π_i‖ ≤ 8,   π_iπ_j = π_{min(i,j)},   π_N = Id.

Put Z_0 = π_0Z and Z_i = (π_i−π_{i−1})Z for 1 ≤ i ≤ N. Then Z = Z_0 ⊕ Z_1 ⊕ … ⊕ Z_N.

*The spaces Z_i.* Z_0 is one-dimensional, because (R_0 a)(l) = a(∅)·p(∅→l) for all l ∈ Λ. Let 1 ≤ i ≤ N. By (3.13), π_i−π_{i−1} is a projection, and y(a) ∈ Z_i if and only if π_iy(a) = y(a) and π_{i−1}y(a) = 0, that is, R_i a = a and R_{i−1}a = 0. Let y(a) ∈ Z_i. By (3.11), applied to R_{i−1}, a(r) = (R_{i−1}a)(r) = 0 for all nodes r with |r| ≤ i−1. So the family b = (b(r) : |r| = i), b(r) = a(r), satisfies

    (3.14)  Σ_{s∈S(t)} b(t⌢s) = 0   for every node t of level i−1.

Since a = R_i a, the family b determines a, namely a_l = b(l|i)·p(l|i → l), and ‖a‖₁ = ‖R_i a‖₁ = Σ_{|r|=i} |b(r)| =: ‖b‖₁. Conversely, if b satisfies (3.14) and a_l := b(l|i)·p(l|i → l), then a(r) = b(r) for |r| = i by (3.10), so R_i a = a; and a(t) = 0 for |t| = i−1 by (3.14), so R_{i−1}a = 0; hence y(a) ∈ Z_i. So y(a) ↦ b is a linear bijection of Z_i onto the space W_i of all b with (3.14). With the norm ‖b‖₁, W_i is the l_1-sum, over the nodes t of level i−1, of spaces K_m with m = |S(t)|. By Lemma 3 it has a basis with constant ≤ 1.

For y(a) ∈ Z_i only one level is active: h_j(a) = h_j(R_i a) = 0 if |t_j| ≥ i, and h_j(a) = 0 if |t_j| < i−1, because a(r) = 0 for |r| ≤ i−1. So

    y(a) = (1/N)( Σ_{|r|=i} b(r)v(r) + Σ_l a_l e_l ).

By (3.3) and (3.5), ‖y(a)‖ ≤ (2‖b‖₁+‖a‖₁)/N = 3‖b‖₁/N. By (3.9), ‖y(a)‖ ≥ ‖a‖₁/(6N) = ‖b‖₁/(6N). Therefore the basis of W_i gives a basis of Z_i with constant ≤ 3·6 = 18.

*The basis of Z.* Put the bases of Z_0, Z_1, …, Z_N one after the other. Each partial sum projection of the resulting basis of Z is 0, or π_0, or π_{i−1}+T(π_i−π_{i−1}), where 1 ≤ i ≤ N and T is a partial sum projection of the basis of Z_i. Its norm is ≤ 8+18·(8+8) = 296 ≤ 300 = B_0. This proves (A2) and the lemma. ∎

(Explicitly: if d(t) denotes the sum of p(t→l)·y_l over all leaves l ≥ t, then the basis of Z is d(∅), followed level by level by the differences d(t⌢s)−d(t⌢s'), where s, s' are neighbours in a fixed enumeration of S(t).)

## 4. Gluing

In this section we assume that Proposition B is false, that is:

**(NG)** There are no nonempty P ⊂ A and c_0 > 0 such that every x ∈ P is (c_0,P)-good.

Neither l_1 ⊂ X nor the convexity of A is used in this section.

**Lemma 7.** Assume (NG). Let c_1, c_2 > 0 and let x_1 ∈ A be a point that is not c_1-good. Then there is x_2 ∈ A with ‖x_2−x_1‖ < 2c_1 that is not c_2-good.

*Proof.* Let O = {x ∈ A : ‖x−x_1‖ < 2c_1} and suppose that every x ∈ O is c_2-good. We shall see that then x_1 is c_1-good, a contradiction.

*Rank.* Put O^0 = O; let O^{α+1} be the set of all x ∈ O^α that are (c_2,O^α)-good; and for a limit ordinal λ let O^λ be the intersection of all O^α with α < λ. These sets decrease, so O^{α+1} = O^α for some α. For this α every x ∈ O^α is (c_2,O^α)-good, and (NG) gives O^α = ∅. So for every x ∈ O there is a smallest ordinal γ with x ∉ O^γ. It is neither 0 nor a limit ordinal, so γ = β+1 and x ∈ O^β \ O^{β+1}. Put ρ(x) = β. If a ∈ O \ O^β, then ρ(a) < β.

*Claim.* For every x ∈ O and all (E,θ,k,ε) there is an (E,θ,k,ε)-admissible set F^+ with dist(x+w, A\O) < ε for all w ∈ F^+.

We use transfinite induction on β = ρ(x). Let x ∈ O, ρ(x) = β, and suppose that the claim holds for all points of O with rank < β. Let (E,θ,k,ε) be given. Since x ∈ O^β \ O^{β+1}, x is not (c_2,O^β)-good. So there is a quadruple (E_w,θ_w,k_w,ε_w) with the property

    (4.1)  no (E_w,θ_w,k_w,ε_w)-admissible set F' satisfies ‖u‖ ≥ c_2 and dist(x+u,O^β) < ε_w for all u ∈ F'.

Put θ_1 = min(θ_w, (1+θ)^(1/2)−1) and ε_1 = min(ε_w, ε/4). Since x is c_2-good, there is an (E+E_w, θ_1, k+k_w, ε_1)-admissible set F with ‖u‖ ≥ c_2 and dist(x+u,A) < ε_1 for all u ∈ F. Put F_1 = {u ∈ F : dist(x+u,O^β) < ε_1} and F_2 = F \ F_1.

By (R1), F_1 satisfies (A1), (A2), (A3) for (E_w,θ_w), with the blocks of F. So by (4.1) F_1 is not (k_w,ε_w)-dense: there are g_1, g_2, … (k_w functionals) in B_{X*} such that every u ∈ F_1 satisfies |g_i(u)| > ε_w ≥ ε_1 for some i. (This includes the case F_1 = ∅.)

F_2 is (k,ε_1)-dense. Indeed, let f_1,…,f_k ∈ B_{X*}. Since F is (k+k_w,ε_1)-dense, there is u ∈ F with |f_i(u)| ≤ ε_1 for all i ≤ k and |g_i(u)| ≤ ε_1 for all i ≤ k_w. The second property shows u ∉ F_1. So u ∈ F_2.

Let F_2 = {u_1,…,u_r}. For i ≤ r choose a_i ∈ A with ‖x+u_i−a_i‖ < ε_1. Since u_i ∉ F_1, we have a_i ∉ O^β. So either a_i ∈ A\O, or a_i ∈ O \ O^β and then ρ(a_i) < β.

Put 1+η = (1+θ)^(1/(2r)) and let M_0 be the sum of E and of the blocks of F. For i = 1,…,r, one after the other, choose F^i and M_i as follows. If a_i ∈ A\O, let F^i = {0} and M_i = M_{i−1} (no new blocks). If ρ(a_i) < β, the induction hypothesis gives an (M_{i−1},η,k,ε/4)-admissible set F^i with dist(a_i+v, A\O) < ε/4 for all v ∈ F^i; let M_i be the sum of M_{i−1} and of the blocks of F^i.

Let F^+ = {u_i+v : 1 ≤ i ≤ r, v ∈ F^i}, and take as blocks those of F, then those of F^1, then those of F^2, …, then those of F^r. (A1) and (A2) are clear. By (R2), (A3) holds for E with the constant (1+θ)^(1/2)·(1+η)^r = 1+θ. For (A4) let f_1,…,f_k ∈ B_{X*}. There is i with |f_n(u_i)| ≤ ε_1 ≤ ε/4 for all n ≤ k, and then there is v ∈ F^i with |f_n(v)| ≤ ε/4 for all n ≤ k. So |f_n(u_i+v)| ≤ ε/2 < ε. Finally dist(x+u_i+v, A\O) ≤ ‖x+u_i−a_i‖ + dist(a_i+v, A\O) < ε_1+ε/4 ≤ ε/2. This proves the claim.

*End of the proof.* Let (E,θ,k,ε) be given. We apply the claim to x_1 ∈ O and to (E,θ,k,ε') with ε' = min(ε,c_1). For each w in the resulting set F^+ there is a ∈ A\O with ‖x_1+w−a‖ < ε' ≤ c_1. Since ‖a−x_1‖ ≥ 2c_1, it follows that ‖w‖ > c_1. Moreover dist(x_1+w,A) < ε' ≤ ε. So x_1 is c_1-good, a contradiction. ∎

**Lemma 8.** Assume (NG). Let A_1 be the set of all x ∈ A with the following property: for every η > 0 there are c ∈ (0,η) and x' ∈ A such that ‖x'−x‖ ≤ 4c and x' is not c-good. Then A_1 is weakly dense in A, that is, A_1 ∩ W ≠ ∅ for every weakly open W with A ∩ W ≠ ∅.

*Proof.* Let x_0 ∈ A ∩ W. There are g_1,…,g_q ∈ B_{X*} and ξ > 0 such that z ∈ W whenever |g_i(z−x_0)| < ξ for all i ≤ q. Put P = {z ∈ A : |g_i(z−x_0)| < ξ/2 for all i ≤ q} and c_1 = ξ/16. Then x_0 ∈ P.

*Some x_1 ∈ P is not c_1-good.* Suppose that all points of P are c_1-good. We show that all points of P are (c_1,P)-good; this contradicts (NG). Let x ∈ P and let (E,θ,k,ε) be given. Put ξ' = ξ/2 − max_i |g_i(x−x_0)| > 0 and ε' = min(ε, ξ'/3). There is an (E,θ,k+q,ε')-admissible set F with ‖u‖ ≥ c_1 and dist(x+u,A) < ε' for all u ∈ F. Let F' = {u ∈ F : |g_i(u)| ≤ ε' for all i ≤ q}. Given f_1,…,f_k ∈ B_{X*}, we apply the density of F to f_1,…,f_k,g_1,…,g_q and see that F' is (k,ε')-dense. By (R1), F' is (E,θ,k,ε)-admissible. For u ∈ F' choose a ∈ A with ‖x+u−a‖ < ε'. Then |g_i(a−x_0)| ≤ |g_i(a−x−u)|+|g_i(u)|+|g_i(x−x_0)| < ε'+ε'+(ξ/2−ξ') < ξ/2 for all i ≤ q. So a ∈ P and dist(x+u,P) < ε' ≤ ε. Hence x is (c_1,P)-good.

*The limit.* Put c_m = 2^(1−m)·c_1 for m ≥ 1. Starting with x_1, Lemma 7 (with c_m, c_{m+1} in place of c_1, c_2) gives inductively points x_{m+1} ∈ A with ‖x_{m+1}−x_m‖ < 2c_m such that x_{m+1} is not c_{m+1}-good. Since 2c_m+2c_{m+1}+… = 4c_m, the sequence (x_m) converges in norm to a point x_∞ with ‖x_∞−x_m‖ ≤ 4c_m for all m. Since A is norm closed, x_∞ ∈ A. Since c_m → 0 and x_m is not c_m-good, x_∞ ∈ A_1. Finally |g_i(x_∞−x_0)| ≤ |g_i(x_1−x_0)|+4c_1 < ξ/2+ξ/4 < ξ for all i ≤ q, so x_∞ ∈ W. ∎

## 5. Proof of Proposition B if X has a subspace isomorphic to l_1

Suppose that Proposition B is false, that is, (NG) holds. Let A_1 be the set of Lemma 8. It is not empty (take W = X). We show

    (5.1)  every x ∈ A_1 is (δ/2, A_1)-good.

This contradicts (NG), with P = A_1 and c_0 = δ/2, and so it proves Proposition B.

Let x ∈ A_1 and let (E,θ,k,ε) be given. We choose in this order:

(a) c ∈ (0,ε/4) and x' ∈ A with ‖x'−x‖ ≤ 4c such that x' is not c-good. They exist by the definition of A_1 (with η = ε/4).

(b) S = {z−x' : z ∈ A_1, ‖z−x'‖ > δ/2}. Then S ⊂ A−x', and 0 is in the weak closure of S. Indeed, let V be a weakly open neighbourhood of 0. By (0.2) there is z_0 ∈ A ∩ (x'+V) with ‖z_0−x'‖ ≥ δ. The set W = {z ∈ x'+V : ‖z−x'‖ > δ/2} is weakly open, because closed balls are weakly closed, and z_0 ∈ A ∩ W. By Lemma 8 there is z ∈ A_1 ∩ W. So z−x' ∈ S ∩ V.

(c) An ultrafilter 𝒰 on S that converges weakly to 0.

(d) A number N such that ∅ is (2c,N)-small. It exists: otherwise ∅ would be (2c,N)-big for all N, and by Lemma 6 (applied to x', S, 𝒰, with 2c in place of c and with c' = c) the point x' would be c-good.

(e) An (E,θ,k,2c)-admissible set F ⊂ S, by Lemma 5 (with d = δ/2 and with 2c in place of c). Since 2c ≤ ε, F is (E,θ,k,ε)-admissible.

For u ∈ F we have ‖u‖ > δ/2 and x'+u ∈ A_1, so dist(x+u,A_1) ≤ ‖x−x'‖ ≤ 4c < ε. So x is (δ/2,A_1)-good. This proves (5.1) and Proposition B. Together with Proposition A this proves the theorem. ∎

## 6. Order of the choices (nothing is used before it is known)

- *Fixed at the start:* A and δ (0.1), then B_0 = 300.
- *Proposition A, stage j:* D_{j−1}, G_{j−1} and the companions are known → task (y,m) → ε_j → F_j (from the goodness of x(y), relative to the known space G_{j−1}) → the new points y+u → their companions → G_j. In the last paragraph y, f_1,…,f_k, ε are given first; then m; then the stage j with the task (y,m), which exists because all tasks are treated.
- *Section 2:* x → S → S' → (s_j) → (E,θ,k,ε) → u_1, u_2, … (u_n after u_1,…,u_{n−1}) → F.
- *Lemma 5:* S, 𝒰, d, c, N, E, θ, k are given → m → for n = 1,…,m: V_n (depends on u_1,…,u_{n−1}), then u_n.
- *Lemma 6:* S, 𝒰, c, c', E, θ, k, ε are given → ε_1 → N (depends only on ε_1, c, 𝒰) → all θ_j → the nodes t_1, t_2, …, one at a time, and for t_j: G_{j−1} → Φ_j → Q_j → V_j, σ_j → U_j → S(t_j) → p(t_j,·), b_j → v(t_j⌢s) → H_j → after all nodes: Λ → Φ_{q+1} → (e_l) → y_l, F, Z. The number |Λ| is not controlled by N, and no estimate needs such a control: the e_l are chosen after Λ is known, and N is not changed any more.
- *Lemma 7:* x_1, c_1, c_2 → O → the sets O^α and the ranks → for a point x: (E,θ,k,ε) → (E_w,θ_w,k_w,ε_w) → θ_1, ε_1 → F → F_1 → g_1, g_2, … → F_2 → a_1,…,a_r → η → F^1, …, F^r, each one relative to the known space M_{i−1}.
- *Lemma 8:* W, x_0 → g_1,…,g_q, ξ → P, c_1 → x_1 → x_2 → x_3 → … → x_∞.
- *Section 5:* x, (E,θ,k,ε) → c, x' → S → 𝒰 → N → F.

## 7. Report of a hostile referee (what I checked)

1. **Is Lemma 6 circular?** This was the weak point of my first attempt, so I describe it. There I took L independent random copies of (u_1+…+u_N)/N, where u_i has a finitely supported, almost weakly null distribution μ_i. The number L has to be large with respect to the spaces spanned by the supports of the μ_i (for the density), so L comes after N and the μ_i. But the good basis came from concentration of measure, which needs N large compared with log L. That is a circle. In the present proof the number of leaves also comes after N, but N need not be large with respect to it.

2. **Why does the constant 300 not depend on N, on the sets S(t) or on |Λ|?** On the range of π_i−π_{i−1} only one level of the tree is active. The tree part has norm ≤ 2‖b‖₁/N there, and the part with the e_l has norm between ‖b‖₁/(2N) and ‖b‖₁/N. So the norm is equivalent to ‖b‖₁/N; the factor N cancels, and the geometry of the vectors in S(t) plays no role. The vector y_l itself is still large, because the N+1 components of y_l in Z_0,…,Z_N add up.

3. **Exact mean zero.** (3.12) needs that the sum in (3.2) is exactly 0, not only small. This is achieved by Q_j(s−b_j); the error is absorbed in (3.3), which is possible because σ_j is chosen after Q_j and S(t_j) after σ_j.

4. **Degenerate cases.** p(t,s) = 0 is allowed: we never divide by a weight and only use that the weights of S(t) have sum 1. If S(t) has one element, the summand K_1 = {0} appears. If Z_i = {0}, its basis is empty. F_1 = ∅ in Lemma 7 and N = 1 in Lemmas 5 and 6 are allowed. A\O ≠ ∅ in Lemma 7 need not be assumed: with dist(·,∅) = ∞ the induction itself produces points of A\O. If θ > 1 or ε > 1, use (R1).

5. **Density.** The functionals in (A4) are arbitrary elements of B_{X*} and are not known when F is constructed. This is why Lemma 1(a) (compactness) is needed. In Lemma 6 the same f_1,…,f_k are used along the whole branch, and the branch is chosen after them. This is allowed, because every S(t) is dense for all k-tuples.

6. **The e_l come from X, not from A.** This is allowed: goodness requires only dist(x+u,P) < ε, and the e_l enter with the factor 1/N ≤ ε_1.

7. **Constants in Lemma 6.** c−2ε_1 ≥ c−(c−c')/2 > c'; 2ε_1 ≤ ε/2; 3ε_1 ≤ 3ε/4.

8. **Ranks.** The first ordinal γ with x ∉ O^γ is not a limit, since O^λ is an intersection; it is not 0, since x ∈ O = O^0. The induction hypothesis is used only for points a_i of strictly smaller rank, and only for finitely many of them.

9. **Constants do not grow under gluing.** In Lemma 7 and in Proposition A blocks are only put one after the other. (A2) stays true with the same B_0, and only the numbers 1+θ are multiplied.

10. **(NG) is used three times:** for the stable set O^α in Lemma 7, for the set P in Lemma 8, and for A_1 in Section 5. These sets are in general neither convex nor closed. So it matters that Proposition A is proved for arbitrary nonempty P ⊂ A. The closedness of A is used once, for x_∞ ∈ A in Lemma 8.

11. **Proposition A.** The new points are really new; every task (y,m) is treated; the errors 2^(−j) are summable, so D is bounded; every functional of B_{Y*} is a restriction of a functional of B_{X*}, so the density of F_j in X gives what is needed for the weak topology of Y.

12. **(0.2) is used** in Section 2 and in step (b) of Section 5. In step (b) the point z_0 ∈ A must be replaced by a point of A_1. This is possible because {‖z−x'‖ > δ/2} is weakly open and A_1 is weakly dense in A.

13. **Numerical test (not part of the proof).** A small program with random trees of height ≤ 5, random weights and random vectors with weighted mean zero confirmed R_iR_j = R_{min(i,j)}, (3.12), ‖R_i a‖₁ ≤ ‖a‖₁ and the formula for y(a) on Z_i up to rounding errors (< 10^(−14)). In concrete polyhedral norms the explicit vectors given after Lemma 6 were indeed a basis of Z, and a random search found no partial sum projection of norm larger than 2.1.

14. **The copy of the statement** was compared by a program with the original message, character by character: identical.

**At which line does the proof use the convexity of the set A?** At exactly one line: the line (CONV) in Step 4 of the proof of Lemma 6, where x+m(l) = (1/N) Σ_i (x+s_i(l)), an average of N points of A, is said to belong to A. (A inherits its convexity from A_0 in 0.1.) Lemmas 1–5, 7, 8, Proposition A and Section 2 hold for every bounded norm closed set A with (0.1) and (0.2), convex or not. For a nonconvex A the proof breaks down in step (d) of Section 5: x' may fail to be c-good although the averages of N vectors of S stay large for all N, because these averages may lie far from A−x'. So the proof does not show the corresponding statement for the PCP, except when l_1 does not embed into X, where Section 2 does not need convexity.

## 8. External results that are used

- Hahn–Banach, Alaoglu, existence of ultrafilters, transfinite recursion.
- R. C. James, *Uniformly non-square Banach spaces*, Ann. of Math. 80 (1964), 542–550: if X has a subspace isomorphic to l_1, then for every η > 0 there are z_1, z_2, … in X with (1−η) Σ|β_n| ≤ ‖Σ β_n z_n‖ ≤ Σ|β_n| for all finitely supported (β_n). Used in Lemma 4 with η = ½. (It is only a convenience: with κ Σ|β_n| ≤ ‖Σ β_n z_n‖ ≤ Σ|β_n| for some κ > 0 the same proof works with a larger B_0 that depends only on κ.)
- E. Odell, H. P. Rosenthal, *A double-dual characterization of separable Banach spaces containing l^1*, Israel J. Math. 20 (1975), 375–384: if X_0 is separable and has no subspace isomorphic to l_1, then every element of X_0** is the weak* limit of a sequence in X_0. Used in Section 2; X_0 is separable as the closed span of a countable set, and it does not contain l_1 because X does not.
- J. Bourgain, D. H. Fremlin, M. Talagrand, *Pointwise compact sets of Baire-measurable functions*, Amer. J. Math. 100 (1978), 845–886: for a Polish space T the space of functions of the first Baire class on T, with the topology of pointwise convergence, is angelic; in particular, if K is a pointwise compact set of such functions, M ⊂ K and f is in the pointwise closure of M, then some sequence in M converges pointwise to f. Used in Section 2 for T = (B_{X_0*}, weak*), which is compact and metrizable since X_0 is separable; K = B_{X_0**} restricted to T, which is pointwise compact as a continuous image of the weak* compact ball; M = S'; f = 0.

Not used: Bourgain's theorem on finite-dimensional decompositions (known fact 1), the theorems of Pelczynski and of Johnson, Rosenthal and Zippin (known fact 4), and anything about c_0.

## 9. Hint and verdict

No hint was asked for, and none was received. (At 13:33 UTC the coordinator asked me to save my work and offered a one-line hint. I did not take it.) I did not open the repository, did not search the web, and used no other agent.

VERDICT: RECONSTRUCTED
