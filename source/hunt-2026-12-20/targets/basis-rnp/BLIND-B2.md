<!-- Blind reconstruction for P003, Theorem B (failure of the CPCP), second blind with a hint of one line. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-92b68bd0-e183-58ce-9f04-37767e034bb0) that saw only
the statement, not our proof; final message of 14:57 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

Started: Tue Dec 22 14:13 UTC 2026 (output of `date -u`: "Tue Dec 22 02:13:05 PM UTC 2026")
Finished: "Tue Dec 22 02:53:59 PM UTC 2026" (output of `date -u`). The repository was not opened; the only web look-up was the exact wording of Theorem 3F of Bourgain-Fremlin-Talagrand.

## 1. The statement (copied word for word)

THE STATEMENT (it may be true or false; find out which)

Notation. X is a real Banach space, "subspace" = closed subspace.
- X has the CPCP (convex point of continuity property) if for every nonempty bounded convex set A in X and every eps > 0 there is a weakly open set U in X with U n A nonempty and diam(U n A) < eps.
- X has the PCP (point of continuity property) if the same holds for every nonempty bounded set A in X.
- X has the RNP (Radon-Nikodym property) if every bounded closed convex subset is dentable, equivalently if every bounded X-valued martingale converges almost everywhere in norm. RNP implies PCP, and PCP implies CPCP.

Theorem. If X fails the CPCP, then X has a subspace with a Schauder basis that fails the PCP (and so fails the RNP).

Known facts around it that you may use without proof: (1) J. Bourgain, "Dentability and finite-dimensional decompositions", Studia Math. 67 (1980), 135-148: a space failing the CPCP has a subspace with a finite-dimensional decomposition that fails the RNP; (2) Rosenthal's l_1 theorem and the theorem of Bourgain, Fremlin and Talagrand; (3) James' distortion theorem for l_1 and c_0; (4) Pelczynski, and Johnson, Rosenthal and Zippin: every finite-dimensional space is well complemented in a finite-dimensional space with a good basis. Remark: a finite-dimensional decomposition whose summands have bases with uniformly bounded basis constants gives a basis. The difficulty is that the finite-dimensional spaces that arise in Bourgain's construction may have no good bases.

HINT OF ONE LINE (it may help or not; everything needs a proof). In a convex set the averages of successive far-out moves are again moves, and they are flat; a flat sum h = h^1 + ... + h^q plus a telescoping noise eta(zeta^t - zeta^{t-1}) from a copy of l_1^n is a sum of vectors that form a basic sequence; at points where all such averages become small, use the moves themselves.

## 2. Answer

The theorem is **TRUE**. A complete proof is in Sections 3-9. It uses the known facts (2) and (3) only (not (1), not (4)). The basis that is constructed has basis constant ≤ 30.

Idea in five lines. A is a bounded convex set all of whose weakly open pieces are large. At a ∈ A a "move" is a vector h with a+h ∈ A. If X contains no l_1, there are weakly null sequences of large moves, and one new vector per step suffices. If X contains l_1, a number c(a) ≥ 0 measures how large the averages of successive far-out moves at a can be kept. If c(a) > 0, a finite tree of such averages, disturbed by a telescoping l_1-noise, is put into a space with a good basis (Lemma 4). For every c > c(a) there are sequences of large moves that are weakly null "up to c" (Lemma 3). The numbers c(a) have no positive lower bound; this does no harm if one looks at the norm closure of the set of points produced and shows that it has no point of continuity (Section 9).

## 3. Conventions and standard facts

B_X is the closed unit ball. 𝒩 = the family of all weakly open subsets of X that contain 0. For a finite set G ⊂ X* put G_⊥ = {x ∈ X : g(x) = 0 for all g ∈ G}. K_n = (B_{X*})^n with the product of the weak* topologies; K_n is compact. **ε = 1/10 is fixed throughout.** "G norms F" means: F ⊂ X is a finite-dimensional subspace, G ⊂ B_{X*} is finite, and ‖y‖ ≤ (1+ε) max_{g∈G} |g(y)| for all y ∈ F.

(F0) Every finite-dimensional F is normed by some finite G, and then by every finite G' with G ⊂ G' ⊂ B_{X*}.
*Proof.* α = ε/(1+ε); y_1,…,y_r an α-net of the unit sphere of F; g_i ∈ B_{X*}, g_i(y_i) = 1. If ‖y‖ = 1 and ‖y−y_i‖ ≤ α, then g_i(y) ≥ 1−α = 1/(1+ε). ∎

(F1) If G norms F, y ∈ F and w ∈ G_⊥, then ‖y‖ ≤ (1+ε)‖y+w‖.
*Proof.* ‖y‖ ≤ (1+ε) max|g(y)| = (1+ε) max|g(y+w)| ≤ (1+ε)‖y+w‖. ∎

(F2) For G ⊂ X* finite and θ > 0 there is σ = σ(G,θ) > 0 such that: if h ∈ X and |g(h)| < σ for all g ∈ G, then there is h' ∈ G_⊥ with ‖h−h'‖ < θ.
*Proof.* Let g_1,…,g_r ∈ G be a basis of span G and x_1,…,x_r ∈ X with g_i(x_j) = δ_ij. Put h' = h − Σ g_i(h)x_i and σ = θ/(1+Σ‖x_i‖). ∎

(F3) Suppose that X contains a subspace isomorphic to l_1. For every finite G ⊂ X* and N ∈ ℕ there are ζ_1,…,ζ_N ∈ G_⊥ with ‖ζ_i‖ ≤ 1 and ‖Σ b_iζ_i‖ ≥ (1−ε) Σ|b_i| for all real b_i.
*Proof* (James). There are e_i ∈ X and α ∈ (0,1] with α Σ|b_i| ≤ ‖Σ b_ie_i‖ ≤ Σ|b_i| (finite sums). Let r = |G|. In the span of the j-th block of r+1 consecutive e_i's there is w_j = Σ d_ie_i ∈ G_⊥ with Σ|d_i| = 1 (r linear equations, r+1 unknowns). Then α Σ|c_j| ≤ ‖Σ c_jw_j‖ ≤ Σ|c_j|. Let λ_m be the infimum of ‖Σ_{j≥m} c_jw_j‖ over finite sums with Σ|c_j| = 1. Then α ≤ λ_1 ≤ λ_2 ≤ … ≤ 1; λ := lim λ_m. Fix m with λ_m ≥ (1−ε/2)λ. As λ_{m'} ≤ λ for every m', there are v_1,…,v_N, v_i = Σ_{j∈J_i} c_jw_j, with finite sets J_1 < J_2 < … < J_N in {m, m+1, …}, Σ_{j∈J_i}|c_j| = 1 and ‖v_i‖ ≤ (1+ε/2)λ. Put ζ_i = v_i/((1+ε/2)λ). Then ‖ζ_i‖ ≤ 1 and ‖Σ b_iζ_i‖ ≥ λ_m Σ|b_i| / ((1+ε/2)λ) ≥ (1−ε) Σ|b_i|. ∎

(F4) (Grunblum) Nonzero vectors w_1, w_2, … form a basic sequence if there is K with ‖Σ_{i≤m} γ_iw_i‖ ≤ K‖Σ_{i≤N} γ_iw_i‖ for all m ≤ N and all reals γ_i.

**Lemma 1.** Let Y be a Banach space with the PCP and S ⊂ Y nonempty, bounded and norm closed. Then S has a point of continuity: a point s ∈ S such that for every κ > 0 there is a weakly open U ∋ s with diam(U∩S) < κ.

*Proof.* Put V_0 = Y. Let j ≥ 1 and let V_{j−1} be weakly open with V_{j−1}∩S ≠ ∅. By the PCP, applied to the bounded set V_{j−1}∩S, there is a weakly open U_j ⊂ V_{j−1} with U_j∩S ≠ ∅ and diam(U_j∩S) < 1/j. Choose s_j ∈ U_j∩S. U_j contains a set {y : |f_l(y−s_j)| < ρ, l ≤ m} with f_l ∈ Y*, ρ > 0; let V_j be the same set with ρ/2 in place of ρ. Then s_j ∈ V_j and the weak closure of V_j lies in U_j. For i ≥ j we have s_i ∈ U_i∩S ⊂ U_j∩S, so (s_i) is Cauchy; its limit s is in S, since S is closed. For i > j we have s_i ∈ U_i ⊂ V_j, so s lies in the closure of V_j, hence in U_j. So U_j is a weak neighbourhood of s with diam(U_j∩S) < 1/j, for every j. ∎

**Lemma 2.** Suppose that X has no subspace isomorphic to l_1. If S ⊂ X is bounded and 0 is in the weak closure of S, then some sequence in S converges weakly to 0.

*Proof.* (a) *Countable reduction (Kaplansky).* Let n ∈ ℕ. For f = (f_1,…,f_n) ∈ K_n choose s_f ∈ S with |f_l(s_f)| < 1/n for l ≤ n. The sets {f' ∈ K_n : |f'_l(s_f)| < 1/n, l ≤ n} are open and cover K_n. By compactness there is a finite S_n ⊂ S such that every f ∈ K_n has an s ∈ S_n with |f_l(s)| < 1/n for l ≤ n. So 0 is in the weak closure of the countable set S_0 = ∪S_n.
(b) Let X_1 be the closed span of S_0; it is separable and does not contain l_1. P = B_{X_1*} with the weak* topology is compact and metrizable, hence Polish. Consider the elements of S_0 as (continuous) functions on P. By Rosenthal's l_1 theorem every sequence in S_0 has a weakly Cauchy subsequence; it converges pointwise on P, and the limit is in B_1(P), the space of functions of the first Baire class on P. So S_0 is relatively countably compact in B_1(P) with the pointwise topology. Theorem 3F of J. Bourgain, D. H. Fremlin, M. Talagrand, *Pointwise compact sets of Baire-measurable functions*, Amer. J. Math. 100 (1978), 845-886, says: if P is Polish, B_1(P) is angelic in the pointwise topology, i.e. a relatively countably compact set is relatively compact and every point of its closure is the limit of a sequence from the set. By (a) and Hahn-Banach the function 0 is in the pointwise closure of S_0. So a sequence in S_0 tends to 0 pointwise on P, i.e. weakly in X_1 and in X. ∎

## 4. Moves, good points, the number c(a)

From now on X fails the CPCP. So there are a nonempty bounded convex set A ⊂ X and eps > 0 such that diam(U∩A) ≥ eps for every weakly open U with U∩A ≠ ∅. With U = X: diam A ≥ eps. Multiplying A (and eps) by a positive number we may assume diam A ≤ 1. Put **δ = eps/3**. For a ∈ A let

 M(a) = {h ∈ X : a+h ∈ A} ("moves at a"), M_δ(a) = {h ∈ M(a) : ‖h‖ ≥ δ}.

0 ∈ M(a), and ‖h‖ ≤ 1 for h ∈ M(a).

(4.1) *U∩M_δ(a) ≠ ∅ for all a ∈ A and all U ∈ 𝒩.* Otherwise all points of (a+U)∩A have distance < δ from a, so diam((a+U)∩A) ≤ 2δ < eps, although a+U is weakly open and (a+U)∩A contains a. Contradiction.

**Good points.** Let a ∈ A, q ∈ ℕ, c ≥ 0. Define sets W_t = W_t(a,q,c) ⊂ M(a)^t for t = q, q−1, …, 0 (M(a)^0 = {∅}) by

 W_q = {(h^1,…,h^q) ∈ M(a)^q : ‖(h^1+…+h^q)/q‖ ≥ c},
 W_t = {(h^1,…,h^t) ∈ M(a)^t : for every U ∈ 𝒩 there is h ∈ U∩M(a) with (h^1,…,h^t,h) ∈ W_{t+1}} (t < q).

a is called (q,c)-good if ∅ ∈ W_0(a,q,c). If c' ≤ c, then W_t(a,q,c) ⊂ W_t(a,q,c') (downward induction on t), so (q,c)-good implies (q,c')-good. Every a is (q,0)-good (all W_t(a,q,0) = M(a)^t, because 0 ∈ U∩M(a)). No a is (q,c)-good with c > 1 (W_q = ∅, hence all W_t = ∅). Put

 **c(a) = sup{c ≥ 0 : a is (q,c)-good for every q ∈ ℕ} ∈ [0,1].**

(4.2) If 0 < c < c(a), then a is (q,c)-good for every q ∈ ℕ (monotonicity).
(4.3) If c > c(a), then there is a q ∈ ℕ such that a is not (q,c)-good.

## 5. Where averages become small: the moves themselves

**Lemma 3.** Let a ∈ A and c > c(a). There are q ∈ ℕ and a rule which assigns to every finite (possibly empty) sequence (h_1,…,h_{i−1}) in M(a) a set U(h_1,…,h_{i−1}) ∈ 𝒩 such that the following holds. If (h_i)_{i≥1} is a sequence in M(a) with h_i ∈ U(h_1,…,h_{i−1}) for every i ≥ 1, then for every f ∈ B_{X*}: |f(h_i)| < c for all but at most 2q−2 indices i.

*Proof.* Take q from (4.3), so ∅ ∉ W_0(a,q,c). If t < q and p ∈ M(a)^t, p ∉ W_t, then by the definition of W_t there is a U_p ∈ 𝒩 with (p,h) ∉ W_{t+1} for all h ∈ U_p∩M(a). For p ∈ W_t put U_p = X. Let U(h_1,…,h_{i−1}) be the intersection of all U_p with p = (h_{i_1},…,h_{i_t}), 0 ≤ t < q, 1 ≤ i_1 < … < i_t ≤ i−1. This is a finite intersection, so it is in 𝒩.

Let (h_i) be as in the lemma. Claim: (h_{i_1},…,h_{i_t}) ∉ W_t for all 0 ≤ t ≤ q and i_1 < … < i_t. For t = 0 this is the choice of q. If it is true for t < q and i_1 < … < i_{t+1}, let p = (h_{i_1},…,h_{i_t}) ∉ W_t. Then h_{i_{t+1}} ∈ U(h_1,…,h_{i_{t+1}−1}) ⊂ U_p, so (p,h_{i_{t+1}}) ∉ W_{t+1}. This proves the claim. For t = q it says: ‖(h_{i_1}+…+h_{i_q})/q‖ < c whenever i_1 < … < i_q.

Let f ∈ B_{X*}. If f(h_i) ≥ c for q different indices i, then f(average of these h_i) ≥ c, but the norm of the average is < c. So f(h_i) ≥ c for at most q−1 indices; the same for −f. ∎

*Remark.* The rule needs at step i only the earlier vectors h_1,…,h_{i−1}. By (4.1) the h_i can be taken in M_δ(a), and in addition in any prescribed member of 𝒩.

## 6. Where averages can be kept large: the flat step

**Lemma 4.** Suppose that X contains a subspace isomorphic to l_1. Let a ∈ A and c > 0 be such that a is (q,c)-good for every q ∈ ℕ. Let G_0 ⊂ B_{X*} be finite, n ∈ ℕ and η ∈ (0,1]. Then there are vectors u_1,…,u_N ∈ (G_0)_⊥, a finite set V ⊂ span{u_1,…,u_N} and a map h : V → M(a) such that
 (i) u_i ≠ 0, and ‖Σ_{i≤m} γ_iu_i‖ ≤ 13‖Σ_{i≤N} γ_iu_i‖ for all m ≤ N and all reals γ_i;
 (ii) ‖h(v)‖ ≥ c and ‖v−h(v)‖ ≤ 2η for every v ∈ V;
 (iii) for every (f_1,…,f_n) ∈ K_n there is a v ∈ V with |f_l(h(v))| < 1/n for l = 1,…,n.

*Proof.* **Step 0.** Fix an integer q ≥ 1/η.

**Step 1 (the tree).** We construct finite sets 𝒯_0 = {∅}, 𝒯_1, …, 𝒯_q, the levels of a rooted tree. A node p ∈ 𝒯_t (t ≥ 1) has a predecessor p^- ∈ 𝒯_{t−1}, and it carries two vectors h_p ∈ M(a) and h'_p ∈ X. For p ∈ 𝒯_t and 1 ≤ s ≤ t let p|s be the node of level s on the branch from ∅ to p (so p|t = p), and pos(p) = (h_{p|1},…,h_{p|t}); pos(∅) = ∅. We keep

 (6.1) pos(p) ∈ W_t(a,q,c) for all p ∈ 𝒯_t.

For t = 0 this is the hypothesis on a. Let 0 ≤ t < q and suppose that the levels 0,…,t and finite sets G_0 ⊂ … ⊂ G_t ⊂ B_{X*} are constructed. Put σ_t = σ(G_t,η) from (F2). Consider a node p ∈ 𝒯_t. For f = (f_1,…,f_n) ∈ K_n the set

 {h ∈ X : |f_l(h)| < 1/n (l ≤ n), |g(h)| < σ_t (g ∈ G_t)}

is in 𝒩. So by (6.1) and the definition of W_t it contains a vector h_{p,f} ∈ M(a) with (pos(p),h_{p,f}) ∈ W_{t+1}(a,q,c). The set O_{p,f} = {f' ∈ K_n : |f'_l(h_{p,f})| < 1/n, l ≤ n} is open in K_n and contains f. By compactness K_n = ∪_{f∈Φ_p} O_{p,f} for a finite set Φ_p ⊂ K_n. The successors of p are the pairs p' = (p,f), f ∈ Φ_p, with h_{p'} = h_{p,f}, and by (F2) with a vector h'_{p'} ∈ (G_t)_⊥ such that ‖h_{p'}−h'_{p'}‖ < η. Let 𝒯_{t+1} be the set of all successors of all p ∈ 𝒯_t; (6.1) holds for t+1. Finally choose a finite set G_{t+1}, G_t ⊂ G_{t+1} ⊂ B_{X*}, that norms F^{t+1} := span{h'_p : p ∈ 𝒯_1∪…∪𝒯_{t+1}}.

So for 1 ≤ t ≤ q: h'_p ∈ (G_{t−1})_⊥ for p ∈ 𝒯_t; G_t norms F^t; ‖h'_p‖ ≤ ‖h_p‖+η ≤ 2.

**Step 2 (the noise, chosen after the whole tree).** 𝒯 := 𝒯_1∪…∪𝒯_q is now known and finite, and G_q is known. By (F3) choose ζ_p ∈ (G_q)_⊥ (p ∈ 𝒯) with ‖ζ_p‖ ≤ 1 and ‖Σ b_pζ_p‖ ≥ (1−ε)Σ|b_p|. Put ζ_∅ = 0 and

 **u_p = h'_p/q + η(ζ_p − ζ_{p^-})**, p ∈ 𝒯.

Enumerate the u_p level by level: first 𝒯_1, then 𝒯_2, and so on, in any order inside a level. All u_p are in (G_0)_⊥, because G_0 ⊂ G_t for all t.

**Step 3 (the set V; (ii) and (iii)).** For p ∈ 𝒯_q put

 v_p = Σ_{s≤q} u_{p|s} = (1/q)Σ_{s≤q} h'_{p|s} + ηζ_p, h(v_p) = (1/q)Σ_{s≤q} h_{p|s}, V = {v_p : p ∈ 𝒯_q}

(the sum telescopes; the v_p are different for different p, because the u_p are linearly independent by Step 4).

- **h(v_p) ∈ M(a): a + h(v_p) = (1/q)Σ_{s≤q}(a+h_{p|s}) is a convex combination of points of A, and A is convex.** (← the line where convexity is used)
- ‖h(v_p)‖ ≥ c, because pos(p) ∈ W_q(a,q,c). And ‖v_p−h(v_p)‖ ≤ max_s‖h'_{p|s}−h_{p|s}‖ + η ≤ 2η.
- (iii): let f = (f_1,…,f_n) ∈ K_n. Start with p_0 = ∅. If p_t ∈ 𝒯_t is found and t < q, choose f* ∈ Φ_{p_t} with f ∈ O_{p_t,f*} and let p_{t+1} = (p_t,f*); then |f_l(h_{p_{t+1}})| < 1/n for l ≤ n. For v = v_{p_q} we get |f_l(h(v))| ≤ max_{s≤q}|f_l(h_{p_s})| < 1/n for l ≤ n.

**Step 4 (the basis constant).** Let y = Σ_{p∈𝒯} γ_pu_p. Put

 e_t = (1/q)Σ_{p∈𝒯_t} γ_ph'_p, e = Σ_{t=1}^q e_t, b_p = γ_p − Σ_{p' : (p')^- = p} γ_{p'}, z = η Σ_{p∈𝒯} b_pζ_p.

Collecting the coefficients of each ζ_p we get y = e+z.

(a) For 1 ≤ m ≤ q: Σ_{t≤m} e_t ∈ F^m, G_m norms F^m, and Σ_{m<t≤q} e_t ∈ (G_m)_⊥. By (F1), ‖Σ_{t≤m} e_t‖ ≤ (1+ε)‖e‖. Also e ∈ F^q and z ∈ (G_q)_⊥, so ‖e‖ ≤ (1+ε)‖y‖.

(b) β := η Σ_{p∈𝒯}|b_p| ≤ ‖z‖/(1−ε) ≤ (‖y‖+‖e‖)/(1−ε) ≤ ((2+ε)/(1−ε))‖y‖ ≤ 2.34‖y‖.

(c) γ_p = Σ b_{p'}, the sum over p' = p and all descendants p' of p (downward induction on the level of p). Each p' ∈ 𝒯 is equal to or a descendant of at most one node of level m. Hence for 1 ≤ m ≤ q: η Σ_{p∈𝒯_m}|γ_p| + η Σ_{p∈𝒯_1∪…∪𝒯_{m−1}}|b_p| ≤ β.

(d) *Complete levels.* For 1 ≤ m ≤ q
 Σ_{p∈𝒯_1∪…∪𝒯_m} γ_pu_p = Σ_{t≤m} e_t + η(Σ_{p∈𝒯_m} γ_pζ_p + Σ_{p∈𝒯_1∪…∪𝒯_{m−1}} b_pζ_p),
 because for a node p of level < m all its successors belong to levels ≤ m. By (a) and (c) the norm is at most (1+ε)²‖y‖+β ≤ 3.55‖y‖.

(e) *Part of a level.* For I ⊂ 𝒯_m: ‖Σ_{p∈I} γ_pu_p‖ ≤ Σ_{p∈𝒯_m}|γ_p|(‖h'_p‖/q+2η) ≤ 4η Σ_{p∈𝒯_m}|γ_p| ≤ 4β ≤ 9.36‖y‖. Here ‖h'_p‖ ≤ 2 and 1/q ≤ η are used: this is the flatness.

An initial segment of the enumeration is 𝒯_1∪…∪𝒯_{m−1}∪I with I ⊂ 𝒯_m, 1 ≤ m ≤ q. By (d) (for m−1; nothing if m = 1) and (e) the partial sum has norm ≤ 12.91‖y‖ ≤ 13‖y‖. If y = 0, then β = 0, so all b_p = 0 and by (c) all γ_p = 0. So the u_p are linearly independent, in particular ≠ 0. This is (i). ∎

*Remark.* The spaces span{h'_p : p ∈ 𝒯_t} may have no good bases. They are not contained in span{u_p}. Only the vectors v_p (averages along whole branches plus the small noise ηζ_p) are needed, and these are in span{u_p}.

## 7. The construction

Put η_k = 2^{−k−3}δ (k ≥ 1), so Σ_k 2η_k = δ/4. Fix a sequence τ : ℕ → {0,1,2,…}×ℕ×{S,L} that takes every value infinitely often.

In stages k = 0,1,2,… we construct finite-dimensional subspaces F_0 ⊂ F_1 ⊂ …, finite sets D_0 ⊂ D_1 ⊂ … with D_k ⊂ F_k, points a(x) ∈ A for x ∈ D_k, and finite sets G_0 ⊂ G_1 ⊂ … ⊂ B_{X*} such that G_k norms F_k. The points are numbered x_0, x_1, … in the order of their birth.

**Stage 0.** x_0 ∈ A∖{0} (exists, diam A > 0), F_0 = ℝx_0, D_0 = {x_0}, a(x_0) = x_0, G_0 norms F_0.

**Stage k ≥ 1.** Let τ(k) = (r,j,E). If x_r is not yet born, the stage is void (nothing changes). Otherwise let x = x_r, a = a(x) ∈ A.

*Case I: X has no subspace isomorphic to l_1* (E and j are ignored). At the birth of each point x fix a sequence (h_i^x)_i in M_δ(a(x)) that converges weakly to 0 (Lemma 2 for S = M_δ(a(x)); its hypothesis is (4.1)). At stage k choose i larger than all indices used before for x, with |g(h_i^x)| < σ(G_{k−1},η_k) for g ∈ G_{k−1}. Put h = h_i^x and choose h' ∈ (G_{k−1})_⊥ with ‖h−h'‖ < η_k (F2). New vector: h'. New point: x+h', with a(x+h') = a+h ∈ A.

*Case II: X has a subspace isomorphic to l_1.*
- E = S. Use the rule U(·) of Lemma 3 for this a and for **c = c(a)+1/j** (fixed when the triple (r,j,S) is treated for the first time). Let h_1,…,h_{i−1} be the moves chosen at the earlier non-void stages k' < k with τ(k') = τ(k). By (4.1) choose h_i ∈ M_δ(a)∩U(h_1,…,h_{i−1}) with |g(h_i)| < σ(G_{k−1},η_k) for g ∈ G_{k−1}, and then h'_i ∈ (G_{k−1})_⊥ with ‖h_i−h'_i‖ < η_k. New vector: h'_i. New point: x+h'_i, with a(x+h'_i) = a+h_i ∈ A.
- E = L. If c(a) = 0, the stage is void. If c(a) > 0, apply Lemma 4 with this a, with **c = c(a)/2** (allowed by (4.2)), with G_{k−1} as the set "G_0" of the lemma, with n = k and η = η_k. New vectors: u_1,…,u_N. New points: x+v (v ∈ V), with a(x+v) = a+h(v) ∈ A.

At the end of the stage: F_k = F_{k−1}+span(new vectors), D_k = D_{k−1}∪{new points}, and G_k ⊃ G_{k−1} is a finite subset of B_{X*} that norms F_k. The new points are not in F_{k−1}, because the added vectors h', h'_i, v are nonzero elements of (G_{k−1})_⊥ (for v = v_p by the linear independence of the u_p) and F_{k−1}∩(G_{k−1})_⊥ = {0} by (F1). So a(·) is well defined.

Let D = ∪D_k. In one stage ‖x−a(x)‖ grows by at most 2η_k, hence

(7.1) ‖x−a(x)‖ ≤ δ/4 for all x ∈ D; so D is bounded.

Let w_1 = x_0, w_2, w_3, … be all new vectors in the order of their introduction (inside an L-stage in the order of Lemma 4). There are infinitely many (the triple (0,1,S) is treated infinitely often). Let Y be the closed span of all w_i. Then D ⊂ Y.

## 8. (w_i) is a Schauder basis of Y

All w_i are nonzero: x_0 ≠ 0; ‖h'‖ ≥ δ−η_k > 0 in S-stages and in Case I; Lemma 4(i) in L-stages. Let y = Σ_{i≤N} γ_iw_i and m ≤ N. Let k be the stage in which w_m was introduced; y = y_1+y_2+y_3 with the parts from the stages < k, = k, > k. The vectors of a stage k' are in (G_{k'−1})_⊥, and the G's increase. So for k ≥ 1: y_1 ∈ F_{k−1}, y_2+y_3 ∈ (G_{k−1})_⊥, hence ‖y_1‖ ≤ 1.1‖y‖ by (F1); and for k ≥ 0: y_1+y_2 ∈ F_k, y_3 ∈ (G_k)_⊥, hence ‖y_1+y_2‖ ≤ 1.1‖y‖. So ‖y_2‖ ≤ 2.2‖y‖. The m-th partial sum is y_1+y_2', where y_2' is a partial sum of y_2 and ‖y_2'‖ ≤ 13‖y_2‖ (Lemma 4(i); trivial if only one vector was introduced in stage k). So ‖Σ_{i≤m} γ_iw_i‖ ≤ (1.1+13·2.2)‖y‖ ≤ 30‖y‖. By (F4), (w_i) is a basis of Y. ∎

## 9. Y fails the PCP

Let D̄ be the norm closure of D. It is a nonempty, bounded, closed subset of Y.

**Claim.** For every x ∈ D̄ there is κ > 0 such that diam(U∩D̄) ≥ κ for every weakly open U ⊂ Y with x ∈ U.

If Y had the PCP, D̄ would have a point of continuity by Lemma 1, contrary to the claim. So Y fails the PCP; as RNP implies PCP, Y also fails the RNP. This proves the theorem.

*Proof of the claim.* Let x ∈ D̄. Choose y_i ∈ D with ‖y_i−x‖ → 0 (y_i = x is allowed). The choice of the sequence, of the case and of κ below depends on x only, not on U. Weak neighbourhoods in Y can be described by functionals from B_{X*} (Hahn-Banach and scaling). U is also norm open, so y_i ∈ U for large i.

*Case I.* κ = δ/2. Fix i with y := y_i ∈ U. At infinitely many stages k points y+h' were added, h' = h_{i(k)}^y+(error of norm < η_k), i(k) → ∞; these h' tend weakly to 0. So y+h' ∈ U∩D for some such k, and ‖h'‖ ≥ δ−η_k ≥ δ/2.

*Case II.* Pass to a subsequence so that (A) c(a(y_i)) ≥ c_0 for all i, with some c_0 > 0, or (B) c(a(y_i)) → 0.

(A) κ = c_0/4. Fix i with y := y_i ∈ U, say y = x_r. There are f_1,…,f_m ∈ B_{X*} and ρ > 0 such that y+v ∈ U whenever v ∈ Y and |f_l(v)| < ρ for l ≤ m. Choose a stage k after the birth of y with τ(k) = (r,1,L), k ≥ m, 1/k+2η_k < ρ and 2η_k ≤ c_0/4. Lemma 4(iii) for the k-tuple (f_1,…,f_m,0,…,0) gives v ∈ V with |f_l(h(v))| < 1/k, so |f_l(v)| < 1/k+2η_k < ρ for l ≤ m. So y and y+v are in U∩D, and ‖v‖ ≥ c(a(y))/2−2η_k ≥ c_0/2−c_0/4 = κ.

(B) κ = δ/2. There are f_1,…,f_m ∈ B_{X*} and ρ > 0 such that every y' ∈ Y with |f_l(y'−x)| < ρ (l ≤ m) is in U. Choose i with ‖y_i−x‖ < ρ/4 and c(a(y_i)) < ρ/4, and j > 4/ρ. Let y := y_i = x_r. The triple (r,j,S) was treated at infinitely many stages k_1 < k_2 < … after the birth of y, with moves h_s and vectors h'_s (s = 1,2,…). By construction h_s ∈ U(h_1,…,h_{s−1}) for all s. So Lemma 3 with c = c(a(y))+1/j < ρ/2 gives |f_l(h_s)| < ρ/2 for all l ≤ m and all but finitely many s. Take such an s with η_{k_s} < ρ/4. Then
 |f_l(y+h'_s−x)| ≤ ‖y−x‖+|f_l(h_s)|+‖h'_s−h_s‖ < ρ/4+ρ/2+ρ/4 = ρ (l ≤ m).
So y+h'_s ∈ U∩D; also y ∈ U∩D; and ‖h'_s‖ ≥ δ−η_{k_s} ≥ δ/2 = κ. ∎

This completes the proof of the theorem.

## 10. Order of the choices (nothing is used before it is known)

Known at the beginning of stage k: F_{k−1}, D_{k−1}, the map a(·) on D_{k−1}, G_{k−1}, η_k, τ(k), and all moves made earlier.

- *Case I:* x, a(x) → (at the birth of x) the weakly null sequence (h_i^x) → σ(G_{k−1},η_k) → i → h' → F_k, D_k, a(x+h') → G_k.
- *S-stage:* x, a → c(a), c = c(a)+1/j, and from them q and the rule U(·) of Lemma 3 (they depend on a and j only) → U(h_1,…,h_{i−1}) from the earlier moves of the same triple → σ(G_{k−1},η_k) → h_i → h'_i → F_k, D_k, a(x+h'_i) → G_k.
- *L-stage:* x, a → c = c(a)/2, n = k, η = η_k → q ≥ 1/η → for t = 0,…,q−1: [G_t is known → σ_t → for every node p of level t and every f ∈ K_n the move h_{p,f} → the finite set Φ_p → the vectors h' ∈ (G_t)_⊥ → level t+1 → G_{t+1}] → now |𝒯| and G_q are known → the noise ζ_p → u_p, v_p, h(v_p) → F_k, D_k, a(x+v) → G_k.

Points where a circle could hide: (1) q depends on η only, not on the size of the tree. (2) The number of nodes is not known before the last level is complete; it is first needed for the noise, which is chosen last. (3) The moves are not chosen far out relative to the noise of the same stage (this would be impossible, the noise does not exist yet) and this is not needed: Step 4 uses only that the noise is far out relative to all h'_p of the stage. (4) G_{t+1} is chosen after the complete level t+1, for all nodes at the same time, so the levels are in block position for the whole tree, not only along branches. (5) The numbers σ_t depend on G_t and η only; no smallness depending on span{h_{p,f}} is needed, because h' lies exactly in (G_t)_⊥.

## 11. Second reading as a hostile referee

What I checked, line by line:

1. *Negation of the CPCP and (4.1).* The quantifiers are right; (4.1) holds at every a ∈ A with the same δ. It is used at every a(x), x ∈ D, and all these points are in A.
2. *Lemma 1.* S must be norm closed (the limit s must be in S). Therefore Section 9 works with the closure of D, not with D. U_i ⊂ V_j for i > j holds because U_i ⊂ V_{i−1} ⊂ U_{i−1} ⊂ … ⊂ V_j.
3. *Lemma 2.* Hypotheses of the cited Theorem 3F: P is compact metrizable because X_1 is separable; relative countable compactness comes from Rosenthal's theorem for X_1, a subspace of X without l_1. X itself need not be separable; for this the countable reduction (a) is there.
4. *Definition of W_t and c(a).* W_t only asks for one far-out continuation in every weak neighbourhood; the negation gives one neighbourhood that forbids all continuations. This is what Lemma 3 uses. In Lemma 3 every subsequence of length ≤ q of (h_i) is a losing position; at step i only finitely many positions are involved.
5. *Lemma 4, compactness.* f' ↦ f'_l(h) is weak* continuous, so O_{p,f} is open. The finite set Φ_p depends on the node p; (iii) follows a branch that is chosen according to f.
6. *Lemma 4, true moves and corrected moves.* Positions are formed with the true moves h_p ∈ M(a); the block estimates use only h'_p. The difference η per node gives an error ≤ η in the average, because it is an average.
7. *Lemma 4, algebra.* I recomputed y = e+z, the formula γ_p = Σ b_{p'}, (d) and (e), and the constants 1.1, 2.34, 3.55, 9.36, 12.91. In addition a numerical test (random trees with 6 to 22 nodes, random block norms, noise in l_1 also in a "twisted" position, search for bad vectors by linear programming, 42 runs) gave ratios up to 3.47, below the bound 13. This search gives only lower bounds; it is a test against slips, not a part of the proof.
8. *Why (d) needs successive blocks and (e) needs flatness.* If the same h were used at all levels, Σ_{t≤m} e_t would not be controlled by e; if 1/q were not ≤ η, the vectors of one level would not be dominated by their noise and could have the bad basis constant of span{h'_p}.
9. *The final noise ηζ_p does not vanish.* It must not vanish: with ζ_p = 0 at the end nodes the noise would no longer control Σ|b_p| over the last level, and (b)-(d) would break down. It is harmless because it is ≤ η_k in norm and Σ 2η_k ≤ δ/4: smallness on functionals is only needed up to 1/k+2η_k → 0.
10. *No uniform lower bound for c(a(x)) is claimed or used.* κ in Section 9 depends on x. Points x ∈ D̄∖D have no a(x); only a(y_i) with y_i ∈ D is used. In (B) the number c(a(y_i)) may be 0 or positive; only c(a(y_i)) < ρ/4 matters. In (A) the S-stages are not needed, in (B) the L-stages are not needed. The non-uniformity is real: for X = l_1 ⊕ c_0 (maximum norm) and A = the unit ball, c((u,v)) is, before normalization, equal to 1−‖u‖ (far-out moves in the l_1-part have norm at most about 1−‖u‖ and add up like in l_1; far-out moves in the c_0-part have small averages), so inf c(a) = 0 although c(a) > 0 for ‖u‖ < 1.
11. *Every required stage exists.* τ takes every value infinitely often and a born point stays; so each triple is treated infinitely often after the birth of x_r, with k → ∞, η_k → 0, n = k → ∞.
12. *Basis constant.* The bound 13 of Lemma 4 does not depend on n, η, c, q or the size of the tree; so the blocks can be glued (Section 8).
13. *Weak topologies.* The weak topology of Y is the restriction of that of X; all functionals are taken in B_{X*}.
14. *Does it prove too much?* In l_1 (which has the RNP) (4.1) is impossible for a bounded set with a fixed δ at all points, e.g. it fails at norm-one points of the ball; so the construction does not start. For a non-convex A the proof breaks at the convexity line, so it does not decide the question whether failure of the PCP alone gives a subspace with a basis failing the PCP.

I found no gap.

## 12. Where is the convexity of A used?

At exactly one line: Lemma 4, Step 3, first bullet: a + h(v_p) = (1/q)Σ_s(a+h_{p|s}) ∈ A, i.e. the average of moves at a is again a move at a. This makes a(x+v) = a+h(v) a point of A in the L-stages, so that (4.1) holds there and the construction can go on. Without convexity a+h(v) is only in the convex hull of A, where nothing is known. The set-up, Lemmas 1, 2, 3 and the S-stages do not use convexity. In particular Case I shows: if X contains no l_1 and fails the PCP, then X has a subspace with a basis that fails the PCP.

Use of the hint: averages of far-out moves and flatness (Lemma 4, W_t), the telescoping l_1-noise (Step 2), the moves themselves where averages become small (Lemma 3). Found without the hint: the number c(a) and the tree of positions, the order "tree first, noise last", and the passage to the norm closure of D, which replaces a uniform lower bound for the flat moves.

## 13. Verdict

**RECONSTRUCTED WITH A HINT** (the theorem is true; full proof in Sections 3-9).
