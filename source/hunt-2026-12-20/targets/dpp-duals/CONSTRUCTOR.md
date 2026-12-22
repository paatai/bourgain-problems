# P014: the Dunford-Pettis property of an ℓ_∞-sum of finite dimensional spaces does not pass to the ℓ_∞-sum of the duals

STATUS: **SOLVED CLAIM. The answer to Bourgain's question is NO.** One explicit sequence X_1, X_2, ... with dim X_L = 2^L
(Theorem 1). Worker-generated (AI), unrefereed, written 22 December 2026. Hostile audit: AUDIT.md (valid). Blind
reconstruction: BLIND.md. Formal proof in Lean 4: lean/. Shorter version: papers/p014-dunford-pettis-property-duals.pdf. The text
below is the audited version; only this status line was changed afterwards.

What is new and what is not:
- Quoted as known: Mazur's theorem, the Riesz representation theorem (also on βℕ), and Grothendieck's theorem that ℓ_∞ has the
  Dunford-Pettis property (a short proof is in 5.7). Everything else is proved here.
- Section 5 follows the plan of Bourgain's proof that the ℓ_∞-sum of L^1-spaces has the Dunford-Pettis property (Proc. AMS 81
  (1981), Section 2: control measure, control function θ, martingale differences, Riesz products). Nothing is quoted from there.
  His argument uses that the L^1-norm is additive on positive functions. The new points are the spaces X_L, the replacement for
  additivity (Lemma 4), and the way the Riesz products avoid the first levels of the tree (5.5).

Reading order for an auditor: Section 1 (definition), Section 3 (easy half), Lemma 4 (the heart, one page), Section 5.

Contents: §0 Statement. §1 The spaces. §2 The idea. §3 The sum of the duals fails the property. §4 Far from the root the norm is
almost additive. §5 The sum of the spaces has the property. §6 Remarks. §7 What this does and does not settle. §8 Checks. §9
Literature. §10 Where to attack.


## 0. Statement

A Banach space X has the Dunford-Pettis property (DPP) if ⟨x_i, φ_i⟩ → 0 whenever x_i → 0 weakly in X and φ_i → 0 weakly in X^*.
For Banach spaces X_1, X_2, ... let (⊕X_n)_∞ be the ℓ_∞-sum: all x = (x_n)_n with x_n ∈ X_n and ‖x‖ = sup_n ‖x_n‖ < ∞.

Question (J. Bourgain, On the Dunford-Pettis property, Proc. AMS 81 (1981), 265-272, Section 4, Remark 4, read on the page
image): "So far, we do not know the answer to the following question: Suppose (X_n) a sequence of finite dimensional Banach
spaces such that ⊕_∞ X_n is D-P. Does ⊕_∞ X_n^* then have the D-P property?"

Let η_l = 1/(4l) for l = 1, 2, 3, ... We only use

    (0.1)   0 < η_l ≤ 1/4,     Σ_l η_l = ∞,     Σ_l η_l² < ∞.

For L ≥ 0 let X_L be the space of all real functions f on {0,1}^L with the norm ‖f‖_L = V_∅(f), where the numbers V_s(f) are
computed backwards along the dyadic tree:

    (0.2)   V_t(f) = |f(t)|                                                              for t ∈ {0,1}^L,
            V_s(f) = ½( V_{s0}(f) + V_{s1}(f) ) + ½ η_{m+1} | V_{s0}(f) − V_{s1}(f) |      for s ∈ {0,1}^m, m < L.

Here s0 and s1 are the two children of the node s, and ∅ is the root.

**Theorem 1.** The space Y = (⊕_{L≥1} X_L)_∞ has the Dunford-Pettis property. The space W = (⊕_{L≥1} X_L^*)_∞ does not have the
Dunford-Pettis property.

So the answer to the question is negative. The two halves are Theorem 9 and Proposition 3. Scalars are real; complex scalars are
treated in 6.1.


## 1. The spaces X_L: notation and elementary facts

A node is a finite 0-1 sequence s; its length |s| is its level. For |s| ≤ L let [s] be the set of all t ∈ {0,1}^L that extend s
(the leaves below s). 1_B is the indicator function of a set B.

**1.1 Max form.** For |s| < L and η = η_{|s|+1}, (0.2) says

    (1.1)   V_s(f) = max_{σ=±1} [ ½(1+ση) V_{s0}(f) + ½(1−ση) V_{s1}(f) ].

Both coefficients are positive. By backward induction over the levels: V_s(f) depends only on the restriction of |f| to [s];
V_s(f) ≤ V_s(g) if |f| ≤ |g| on [s]; V_s(f+g) ≤ V_s(f) + V_s(g); V_s(cf) = |c| V_s(f); V_s(1) = 1; and V_s(f) = 0 only if f = 0
on [s]. So ‖·‖_L is a norm, and it is a lattice norm: ‖f‖_L depends only on |f| and is monotone in |f|.

**1.2 Levels.** For m ≤ L

    ‖f‖_L = ‖ (V_s(f))_{s∈{0,1}^m} ‖_m,

because the recursion for the levels m, m−1, ..., 0 is the same in X_L and in X_m. In particular an inequality V_s(f) ≤ V_s(g)
for all |s| = m implies ‖f‖_L ≤ ‖g‖_L, and V_s(f) ≤ V_s(g) + δ V_s(h) for all |s| = m implies ‖f‖_L ≤ ‖g‖_L + δ‖h‖_L.

**1.3 Admissible measures.** An admissible kernel is a choice, for every node u with |u| < L, of numbers q_u(0), q_u(1) with
q_u(0) + q_u(1) = 1 and ½(1−η_{|u|+1}) ≤ q_u(i) ≤ ½(1+η_{|u|+1}). It defines a probability measure Q on {0,1}^L: start at the
root and go from u to ui with probability q_u(i). We call Q admissible. Every point has positive mass, and Q([s]) ≥ (3/8)^{|s|}.
Let E_Q[f|s] = Q([s])^{-1} Σ_{t∈[s]} Q(t) f(t). Then E_Q[f|u] = q_u(0) E_Q[f|u0] + q_u(1) E_Q[f|u1], and by (1.1) and backward
induction

    (1.2)   |E_Q[f|s]| ≤ E_Q[|f| | s] ≤ V_s(f)      for all nodes s and all admissible Q.

For given f there is an admissible Q with E_Q[|f| | s] = V_s(f) for all nodes s at once: in every node take the maximizing σ of
(1.1). We call such a Q *optimal for f*. The uniform measure is admissible.

**1.4 X_M is 1-complemented in X_L for M ≤ L.** Define J: X_M → X_L by (Jf)(t) = f(t_1...t_M). Then V_s(Jf) = |f(s)| for |s| =
M, so J is an isometry by 1.2. Define R: X_L → X_M by letting (Rg)(s) be the uniform mean of g over [s]. By (1.2) |(Rg)(s)| ≤
V_s(g), so ‖R‖ ≤ 1 by 1.2. Clearly RJ = id.

**1.5 Normalized atoms.** Let Π_m = (1+η_1)(1+η_2)···(1+η_m). By (0.1), Π_m → ∞. For t ∈ {0,1}^L we have ‖1_{t}‖_L = 2^{−L}Π_L.
Put

    y_t = 2^L Π_L^{-1} 1_{t} ∈ X_L,        w_t ∈ X_L^*,  w_t(f) = 2^{−L} Π_L f(t).

Then ‖y_t‖ = 1, w_t(y_t) = 1, and ‖w_t‖ = 1 because |w_t(f)| = ‖f 1_{t}‖_L ≤ ‖f‖_L. For |s| = m ≤ L

    (1.3)   V_s(y_t) = 2^m Π_m^{-1} if t ∈ [s],     V_s(y_t) = 0 if t ∉ [s].

**1.6 Normalized recursion.** Put U_s(f) = 2^{−m} Π_m V_s(f) for |s| = m. So U_∅(f) = ‖f‖_L, and U_s(y_t) = 1 for t ∈ [s]. With
a = U_{s0}(f), b = U_{s1}(f), η = η_{m+1} the recursion (0.2) becomes

    (1.4)   U_s(f) = (1+η)^{-1} ( a + b + η|a−b| ) = a + b − (2η/(1+η)) min(a,b).


## 2. The idea (not part of the proof)

Roughly, the DPP fails for (⊕X_n^*)_∞ if there are random sequences y_i ∈ X_n and w_i ∈ X_n^* with ⟨y_i, w_i⟩ = 1 such that
(w_i) is weakly null for every value of the random parameter, uniformly, while (y_i) has to be weakly null only in the mean. For
(⊕X_n)_∞ the roles of y_i and w_i are exchanged. So we need an asymmetry between "surely" and "in the mean".

In X_L take y_i = y_{t_i} with random leaves t_i. The law of large numbers acts on the first levels of the tree: n random leaves
are equidistributed over the first ½ log_2 n levels, and this costs a factor Π_{½ log_2 n}^{-1} → 0. A sequence that is weakly
null for every value of the parameter cannot use this: one can pass to subsequences and convex combinations that depend on the
parameter, and so push the sequence far away from the root, where the η_l are small and X_L looks like an L^1-space. This is
Lemma 4: on level m the norm is additive on positive functions up to the factor 1 − 4(Σ_{l>m} η_l²)^{1/2}. The gain is Ση_l to
the first power, the loss is Ση_l² (as in Kakutani's dichotomy for product measures), and (0.1) lets the first sum diverge and
the second converge.


## 3. The sum of the duals fails the DPP

**Definition.** Distinct leaves c_1, ..., c_k of {0,1}^L form a *comb* if for every i < k there is a node b_i such that c_i lies
below one child of b_i and all c_j with j > i lie below the other child of b_i.

**Lemma 1.** (a) Every set T of n ≥ 1 leaves contains a comb with at least 1 + log_2 n elements.
(b) If c_1, ..., c_k is a comb, then ‖Σ_i a_i y_{c_i}‖_L ≥ ½ Σ_i |a_i| for all real a_i, and ‖Σ_i b_i w_{c_i}‖ ≤ 2 max_i |b_i|
    in X_L^* for all real b_i.
(c) If T is a set of n ≥ 2 leaves and |b_t| ≤ 1 for t ∈ T, then ‖Σ_{t∈T} b_t w_t‖ ≤ 6n/log_2 n in X_L^*.

*Proof.* (a) Induction on n; n = 1 is clear. Let n ≥ 2 and let b be the longest common initial segment of the elements of T.
Then T meets [b0] and [b1]. One of these two parts of T, say T', has at least n/2 elements. Let c_1 be an element of the other
part, followed by a comb in T' with at least 1 + log_2(n/2) = log_2 n elements.

(b) The norm depends only on |f|, so we may assume a_i ≥ 0. Claim: if [b] contains c_i, ..., c_k, then U_b(Σ_{j≥i} a_j y_{c_j})
    ≥ 0.6 Σ_{j≥i} a_j. We use downward induction on i. For i = k the left side is a_k. Let i < k. The node b_i is the longest
    common initial segment of c_i, ..., c_k, so b_i is b or lies below b, and on the way from b to b_i one child always contains
    all of c_i, ..., c_k, while U vanishes at the other child. By (1.4) U does not change on this way. So we may take b = b_i.
    The child of b_i above c_i has the value a_i, the other child has a value B ≥ 0.6 Σ_{j>i} a_j by the induction hypothesis.
    By (1.4) U_{b_i} ≥ a_i + B − (2η/(1+η)) a_i ≥ 0.6 a_i + B, since 2η/(1+η) ≤ 0.4 for η ≤ 1/4. This proves the claim. The case
    i = 1, b = ∅ is the first inequality of (b). For the second one let ‖f‖_L ≤ 1 and C = {c_1, ..., c_k}. Then f 1_C = Σ_i
    w_{c_i}(f) y_{c_i}, so Σ_i |w_{c_i}(f)| ≤ 2 ‖f 1_C‖_L ≤ 2.

(c) As long as more than √n leaves remain, remove a comb with at least 1 + ½ log_2 n elements (possible by (a)). This happens at
    most 2n/log_2 n times, and each of these combs contributes at most 2 by (b). The remaining at most √n leaves contribute at
    most √n. Finally √n ≤ 2n/log_2 n because log_2 n ≤ 2√n for n ≥ 2. ∎

**Lemma 2.** Let t_1, ..., t_n be independent and uniformly distributed in {0,1}^L, and let m ≤ L. Then

    E ‖ (1/n) Σ_{i≤n} y_{t_i} ‖_L ≤ Π_m^{-1} (1 + 2^m n^{-1/2}).

*Proof.* For |s| = m let n_s be the number of i with t_i ∈ [s]. By (1.3) V_s(Σ_i y_{t_i}) ≤ 2^m n_s Π_m^{-1}. By 1.2 and ‖1‖_m =
1 this gives ‖Σ_i y_{t_i}‖_L ≤ Π_m^{-1} max_s 2^m n_s. Since the mean of n_s is 2^{−m} n and Σ_s Var(n_s) ≤ n,

    E max_s 2^m n_s ≤ n + 2^m E max_s |n_s − 2^{−m} n| ≤ n + 2^m ( Σ_s Var(n_s) )^{1/2} ≤ n + 2^m n^{1/2}. ∎

For m = ⌊½ log_2 n⌋ this gives

    (3.1)   E ‖ (1/n) Σ_{i≤n} y_{t_i} ‖_L ≤ 2/Π_{⌊½ log_2 n⌋}       if L ≥ ½ log_2 n.

**(3.2) A criterion.** If (x_i) is a bounded sequence in a Banach space and sup_{|F|=n} ‖(1/n) Σ_{i∈F} x_i‖ → 0 as n → ∞, then
x_i → 0 weakly. (Otherwise there are a functional φ, a number c > 0 and an infinite set A with φ(x_i) ≥ c for all i ∈ A or
φ(x_i) ≤ −c for all i ∈ A. Then all averages over finite subsets of A have norm at least c/‖φ‖.)

**Proposition 3.** W = (⊕_{L≥1} X_L^*)_∞ does not have the DPP.

*Proof.* For N ≥ 1 choose L_N ≥ 1 with 2^{L_N} ≥ N². Let Ω_N be the finite set of all N-tuples ω = (t_1(ω), ..., t_N(ω)) of
pairwise different elements of {0,1}^{L_N}, with the uniform probability; its expectation is E_ω. For independent uniform t_1,
..., t_N the probability that two of them coincide is at most ½N² 2^{−L_N} ≤ ½. So for a nonnegative function E_ω is at most
twice the expectation over independent uniform t_1, ..., t_N.

Let I be the countable set of all pairs (N,ω) with N ≥ 1, ω ∈ Ω_N, and let W' be the ℓ_∞-sum over (N,ω) ∈ I of the spaces
X_{L_N}^*. There is an injective map (N,ω) ↦ L(N,ω) from I to the positive integers with L(N,ω) ≥ L_N. By 1.4 the adjoint R^*:
X_{L_N}^* → X_{L(N,ω)}^* is an isometric embedding with left inverse J^* of norm 1. So W' is isometric to a 1-complemented
subspace of W. The DPP passes to complemented subspaces. Hence it suffices to show that W' fails the DPP.

Let u_i ∈ W' have the coordinates u_i(N,ω) = w_{t_i(ω)} for i ≤ N and u_i(N,ω) = 0 for i > N. Let 𝒰 be a free ultrafilter on the
positive integers and define v_i ∈ (W')^* by

    v_i(z) = lim_{N→𝒰} E_ω ⟨ y_{t_i(ω)}, z(N,ω) ⟩,       z ∈ W'        (E_ω over Ω_N; the expression makes sense for N ≥ i).

Then ‖u_i‖ ≤ 1, ‖v_i‖ ≤ 1 and v_i(u_i) = 1 for all i.

*(u_i) is weakly null.* Let |F| = n ≥ 4. In the coordinate (N,ω) the element Σ_{i∈F} u_i is a sum of n' ≤ n functionals w_t with
different leaves t. If n' ≤ √n, its norm is at most √n. If n' > √n, its norm is at most 6n'/log_2 n' ≤ 12n/log_2 n by Lemma
1(c). So ‖(1/n) Σ_{i∈F} u_i‖ ≤ max(n^{−1/2}, 12/log_2 n), and (3.2) applies.

*(v_i) is weakly null.* Let |F| = n. By (3.1) and the comparison of E_ω with independent leaves,

    ‖(1/n) Σ_{i∈F} v_i‖ ≤ limsup_{N→∞} E_ω ‖(1/n) Σ_{i∈F} y_{t_i(ω)}‖ ≤ 4/Π_{⌊½ log_2 n⌋} → 0     (n → ∞),

and (3.2) applies. Since v_i(u_i) = 1 for all i, W' fails the DPP. ∎


## 4. Far from the root the norm is almost additive

Put ε_m = ( Σ_{l>m} η_l² )^{1/2}. By (0.1), ε_m → 0.

**Lemma 4.** Let f, g ≥ 0 be functions on {0,1}^L and let s be a node of level m ≤ L. Then

    V_s(f+g) ≥ (1 − 4ε_m) ( V_s(f) + V_s(g) ).

*Proof.* If m = L, there is nothing to prove. For the nodes u below s (u = s included) put a_u = V_u(f), b_u = V_u(g), A_u =
a_u + b_u, and λ_u = a_u/A_u if A_u > 0, λ_u = 0 if A_u = 0. So a_u = λ_u A_u and 0 ≤ λ_u ≤ 1 in all cases. Let |u| < L and η =
η_{|u|+1}. Let q^f_u(i) and q^g_u(i), i = 0, 1, be the maximizing coefficients in (1.1) for f and for g. So

    a_u = Σ_i q^f_u(i) a_{ui},     b_u = Σ_i q^g_u(i) b_{ui},     |q^f_u(i) − q^g_u(i)| ≤ η.

Define the admissible kernel q_u = λ_u q^f_u + (1−λ_u) q^g_u for the nodes u below s (elsewhere take ½, ½), and let Q be its
measure. By (1.1) the numbers

    D^f_u = a_u − Σ_i q_u(i) a_{ui},     D^g_u = b_u − Σ_i q_u(i) b_{ui},     D_u = D^f_u + D^g_u = A_u − Σ_i q_u(i) A_{ui}

are nonnegative. Since q^f_u − q_u = (1−λ_u)(q^f_u − q^g_u) and q^g_u − q_u = −λ_u(q^f_u − q^g_u), and since (1−λ_u)a_{ui} − λ_u
b_{ui} = a_{ui} − λ_u A_{ui},

    D_u = Σ_i (q^f_u − q^g_u)(i) [ (1−λ_u) a_{ui} − λ_u b_{ui} ] = Σ_i (q^f_u − q^g_u)(i) (λ_{ui} − λ_u) A_{ui}.

As q_u(i) ≥ ½(1−η) ≥ 3/8, we have |q^f_u − q^g_u|(i) ≤ η ≤ (8/3) η q_u(i). Therefore

    (4.1)   D_u ≤ (8/3) η_{|u|+1} Σ_i q_u(i) |λ_{ui} − λ_u| A_{ui}.

Next we use λ_{ui}A_{ui} = a_{ui}, Σ_i q_u(i)a_{ui} = a_u − D^f_u = λ_u A_u − D^f_u and Σ_i q_u(i)A_{ui} = A_u − D_u:

    Σ_i q_u(i)(λ_{ui} − λ_u)² A_{ui} = Σ_i q_u(i) λ_{ui}² A_{ui} − 2λ_u(λ_u A_u − D^f_u) + λ_u²(A_u − D_u)
                                    = Σ_i q_u(i) λ_{ui}² A_{ui} − λ_u² A_u + 2λ_u D^f_u − λ_u² D_u,

    (4.2)   Σ_i q_u(i)(λ_{ui} − λ_u)² A_{ui} ≤ Σ_i q_u(i) λ_{ui}² A_{ui} − λ_u² A_u + 2D_u.

Let s = u_m, u_{m+1}, ..., u_L be the random path that starts at s and goes from u to ui with probability q_u(i); E is its
expectation. Write A(l), λ(l), D(l) for A_u, λ_u, D_u at u = u_l. Then E A(l+1) = E A(l) − E D(l) for m ≤ l < L. So E A(l) ≤
A(m) = A_s for all l, and for

    Λ := A_s − E A(L)      we have      Λ = Σ_{l=m}^{L−1} E D(l),     0 ≤ Λ ≤ A_s.

At the leaves A_t = f(t) + g(t). So E A(L) = E_Q[f+g | s] ≤ V_s(f+g) by (1.2), and it remains to show that Λ ≤ 4ε_m A_s. Summing
(4.2) along the path (the first two terms on the right telescope) we get

    Σ_{l=m}^{L−1} E (λ(l+1)−λ(l))² A(l+1) ≤ E λ(L)² A(L) + 2Λ ≤ E A(L) + 2Λ = A_s + Λ ≤ 2A_s.

Summing (4.1) along the path and using the Cauchy-Schwarz inequality for Σ_l E with the weight A(l+1) we get

    Λ ≤ (8/3) Σ_{l=m}^{L−1} η_{l+1} E |λ(l+1)−λ(l)| A(l+1)
        ≤ (8/3) ( Σ_l η_{l+1}² E A(l+1) )^{1/2} ( Σ_l E (λ(l+1)−λ(l))² A(l+1) )^{1/2}
        ≤ (8/3) ( ε_m² A_s )^{1/2} ( 2A_s )^{1/2} ≤ 4ε_m A_s. ∎

**Lemma 5 (linearization below θ).** Let θ > 0 be a function on {0,1}^L and let Q be admissible and optimal for θ, so E_Q[θ|s] =
V_s(θ) for all nodes s. Let 4ε_m < 1 and β_m = 4ε_m/(1−4ε_m). If |s| = m ≤ L and 0 ≤ h ≤ θ on [s], then

    E_Q[h|s] ≤ V_s(h) ≤ E_Q[h|s] + β_m V_s(θ).

If |s| = L, then V_s(h) = E_Q[h|s].

*Proof.* The left inequality is (1.2). By Lemma 4 and (1.2)

    (1+β_m) V_s(θ) = (1−4ε_m)^{-1} V_s(θ) ≥ V_s(h) + V_s(θ−h) ≥ V_s(h) + E_Q[θ−h | s] = V_s(h) + V_s(θ) − E_Q[h|s].

If |s| = L, then V_s(h) = h(s) = E_Q[h|s]. ∎

Note that β_m → 0 as m → ∞, and that β_m does not depend on L.


## 5. The sum of the spaces has the DPP

We prove a little more than needed. Let (L_n)_{n≥1} be ANY sequence of integers L_n ≥ 0 and Y = (⊕_n X_{L_n})_∞. (Theorem 1 is
the case L_n = n.) Write T_n = {0,1}^{L_n}. The elements of Y are the bounded sequences x = (x_n), x_n a function on T_n. |x|, x
≤ y and products are understood coordinatewise and pointwise. Y is a Banach lattice: ‖x‖ depends only on |x| and is monotone in
|x|. No constant below depends on n.

### 5.0 Preliminaries

**Fact A.** Let x_i → 0 weakly in a Banach space X, let A be an infinite set of indices and δ > 0. Then there are finitely many
indices i ∈ A and numbers a_i ≥ 0 with Σa_i = 1 such that ‖Σ_i a_i e_i x_i‖ ≤ δ for ALL choices of signs e_i = ±1.

*Proof.* Let K be the unit ball of X^* with the weak* topology, and G_i(φ) = |φ(x_i)|. The G_i are continuous functions on the
compact space K, uniformly bounded, and tend to 0 pointwise. By the Riesz representation theorem and dominated convergence G_i →
0 weakly in C(K). By Mazur's theorem some convex combination Σa_iG_i with i ∈ A has sup norm at most δ. And ‖Σ_i a_i e_i x_i‖ ≤
sup_K Σ_i a_i G_i. ∎

**Fact B.** (ℓ_∞)^d with the maximum of the norms is isometric to ℓ_∞, so it has the DPP (Grothendieck; see also 5.7).

**The measures |φ|.** For a set M of positive integers let P_M: Y → Y be the coordinate projection onto M. For φ ∈ Y^* let
|φ|(M) = ‖φ∘P_M‖. For disjoint M, M' the unit ball of P_{M∪M'}Y is the sum of the unit balls of P_M Y and P_{M'} Y, so |φ|(M∪M')
= |φ|(M) + |φ|(M'). So |φ| is a finitely additive measure on the subsets of the positive integers, with total mass ‖φ‖.

**The seminorms p_𝒰.** For an ultrafilter 𝒰 on the positive integers (free or principal) and x ∈ Y let p_𝒰(x) = lim_{n→𝒰} ‖x_n‖
≤ ‖x‖.

### 5.1 Positive sequences that do not tend to zero contain ℓ_1

**Lemma 6.** Let 𝒰 be an ultrafilter on the positive integers, 0 < ε ≤ 1, and let h^1, h^2, ... ∈ Y with h^k ≥ 0, ‖h^k‖ ≤ 1 and
p_𝒰(h^k) ≥ ε. Then there is an infinite set A of indices such that

    p_𝒰( Σ_{k∈A} a_k h^k ) ≥ ½ε Σ_{k∈A} a_k       for all finitely supported families (a_k)_{k∈A}, a_k ≥ 0.

*Proof.* Case 1: L_n is bounded on some member of 𝒰. Then {n : L_n = L} ∈ 𝒰 for some L. For x ∈ Y let x_𝒰 ∈ X_L be the pointwise
limit of x_n along 𝒰 (restricted to L_n = L); then p_𝒰(x) = ‖x_𝒰‖_L. The sequence (h^k_𝒰)_k is bounded in the finite dimensional
space X_L, so a subsequence converges to some h with ‖h‖_L ≥ ε. Let A be the set of all k in this subsequence with ‖h^k_𝒰 − h‖_L
≤ ½ε. Then p_𝒰(Σa_kh^k) ≥ Σa_k ‖h‖_L − ½ε Σa_k ≥ ½ε Σa_k.

Case 2: {n : L_n ≥ m} ∈ 𝒰 for every m. For a node s and x ∈ Y put V_s(x) = lim_{n→𝒰} V_s(x_n). This is defined because L_n ≥ |s|
for 𝒰-almost all n and because V_s(x_n) ≤ 2^{|s|}‖x_n‖ (use 1.2 and (1.2) for the uniform measure on {0,1}^{|s|}). Passing to
the limit we have for x, x' ≥ 0:

 (i) p_𝒰(x) = V_∅(x), and V_s(x) = F_{|s|+1}( V_{s0}(x), V_{s1}(x) ) with F_l(a,b) = ½(a+b) + ½η_l|a−b|. The function F_l is
     monotone in a, b ≥ 0 and positively homogeneous.
 (ii) V_s(x+x') ≥ (1−4ε_m)( V_s(x) + V_s(x') ) for |s| = m, by Lemma 4.

There are countably many nodes. So, passing to a subsequence of (h^k), we may assume that H(s) = lim_{k→∞} V_s(h^k) exists for
every node s. Then H(s) = F_{|s|+1}(H(s0), H(s1)) for all s, and H(∅) ≥ ε.

Choose m_1 < m_2 < ... with 4ε_{m_j} < 1 and Π_{j≥1}(1−4ε_{m_j}) ≥ 3/4. Then choose k_1 < k_2 < ... with V_s(h^{k_j}) ≥ ¾H(s)
for all (finitely many) nodes s with |s| = m_j. We claim: for all r ≥ 1, a_1, ..., a_r ≥ 0, 1 ≤ j ≤ r and |s| = m_j

    V_s( Σ_{i=j}^r a_i h^{k_i} ) ≥ c_j ( Σ_{i=j}^r a_i ) H(s),        c_j = ¾ Π_{i=j}^r (1−4ε_{m_i}).

For j = r this is clear. Suppose the claim holds for j+1 ≤ r. Let x = Σ_{i>j} a_ih^{k_i} and b = Σ_{i>j} a_i. So V_{s'}(x) ≥
c_{j+1} b H(s') for |s'| = m_{j+1}. Because of (i) for V_•(x) and for H, this inequality passes from the two children of a node
to the node; so it holds for all s' with |s'| ≤ m_{j+1}, in particular for |s'| = m_j. By (ii), for |s| = m_j,

    V_s(a_jh^{k_j} + x) ≥ (1−4ε_{m_j}) ( ¾a_jH(s) + c_{j+1} b H(s) ) ≥ (1−4ε_{m_j}) c_{j+1} (a_j + b) H(s) = c_j (a_j+b) H(s),

because c_{j+1} ≤ ¾. This proves the claim. From the claim for j = 1 we go down to the root in the same way and get p_𝒰(Σ_i
a_ih^{k_i}) ≥ c_1 (Σa_i) H(∅) ≥ ¾·¾·ε Σa_i ≥ ½ε Σa_i. So A = {k_1, k_2, ...} has the required property. ∎

### 5.2 Set-up and the control measure

From now on suppose that Y fails the DPP. After scaling, passing to a subsequence and changing signs there are ρ ∈ (0,1], ξ^i →
0 weakly in Y and φ_i → 0 weakly in Y^* with

    (5.1)   ‖ξ^i‖ ≤ 1,   ‖φ_i‖ ≤ 1,   ⟨ξ^i, φ_i⟩ ≥ ρ       for i = 1, 2, 3, ...

We derive a contradiction. Let ν = Σ_i 2^{−i}|φ_i|, a finitely additive measure on the subsets of the positive integers with
total mass at most 1.

**Lemma 7.** For every γ > 0 there is κ > 0 such that ν(M) < κ implies |φ_i|(M) ≤ γ for all i.

*Proof.* Suppose this fails for some γ. Since |φ_i| ≤ 2^iν, we can choose inductively sets M_1, M_2, ... and indices i_1, i_2,
... with |φ_{i_k}|(M_k) > γ and |φ_{i_j}|(M_k) ≤ 3^{−k}γ for all j < k. So the i_k are pairwise different. If we pass to a
subsequence of the k's and renumber, both inequalities remain true; so we may assume i_1 < i_2 < ... By Fact A for the weakly
null sequence (φ_{i_k})_k there are a finite set F of k's and a_k ≥ 0 (k ∈ F) with Σa_k = 1 and ‖Σ_{k∈F} a_ke_kφ_{i_k}‖ ≤ γ/4
for all signs. For k ∈ F let M'_k be M_k minus the union of all M_{k'} with k' ∈ F, k' > k. The sets M'_k are disjoint, and
|φ_{i_k}|(M'_k) ≥ γ − Σ_{k'≥2}3^{−k'}γ > γ/2. So there is x^k ∈ Y with ‖x^k‖ ≤ 1, x^k = P_{M'_k}x^k and ⟨x^k, φ_{i_k}⟩ ≥ γ/2.
For independent random signs e_k we have ‖Σ_{k∈F}e_kx^k‖ ≤ 1 (disjoint coordinates), hence

    γ/4 ≥ E ⟨ Σ_k e_kx^k, Σ_k a_ke_kφ_{i_k} ⟩ = Σ_k a_k⟨x^k, φ_{i_k}⟩ ≥ γ/2,

a contradiction. ∎

### 5.3 The control function θ

**Lemma 8.** For all ε ∈ (0,1] and κ > 0 there is θ ∈ Y with θ_n ≥ 1 on T_n for all n, such that for every i

    ν(M_i) < κ,      where   M_i = { n : ‖ ξ^i_n 1_{|ξ^i_n| > θ_n} ‖ > ε }.

*Proof.* Suppose there is no such θ. Choose indices i_1, i_2, ... inductively: given i_1, ..., i_{k−1}, the element θ^k = 1 +
3^kε^{-1} Σ_{j<k}|ξ^{i_j}| of Y does not have the required property, so there is an index i_k such that with

    S^k_n = { t ∈ T_n : |ξ^{i_k}_n(t)| > θ^k_n(t) },       N_k = { n : ‖ξ^{i_k}_n 1_{S^k_n}‖ > ε }

we have ν(N_k) ≥ κ. The i_k are pairwise different: if i_k = i_j with j < k, then |ξ^{i_k}| ≤ θ^k, all S^k_n are empty and N_k
is empty. On S^k_n we have |ξ^{i_j}_n| ≤ 3^{−k}ε|ξ^{i_k}_n| for j < k. Hence

    (5.2)   ‖ξ^{i_j}_n 1_{S^k_n}‖ ≤ 3^{−k}ε        for all j < k and all n.

If we pass to a subsequence of the k's and renumber, then (5.2) and ν(N_k) ≥ κ remain true. So we may assume i_1 < i_2 < ...

Integration against ν is a positive functional on ℓ_∞ = C(βℕ), so it is given by a Radon measure ν̂ on the space βℕ of all
ultrafilters on the positive integers, and ν̂({𝒰 : N ∈ 𝒰}) = ν(N) for every set N. As ν(N_k) ≥ κ for all k, the set of all 𝒰
that contain N_k for infinitely many k has ν̂-measure at least κ. So there is an ultrafilter 𝒰 with N_k ∈ 𝒰 for infinitely many
k. We pass to these k and renumber.

Let h^k ∈ Y, h^k_n = |ξ^{i_k}_n| 1_{S^k_n}. Then h^k ≥ 0, ‖h^k‖ ≤ 1, and p_𝒰(h^k) ≥ ε because N_k ∈ 𝒰. Let A be the infinite set
given by Lemma 6. By Fact A for the weakly null sequence (ξ^{i_k})_{k∈A} there are a finite set F ⊂ A and a_k ≥ 0 (k ∈ F) with
Σa_k = 1 and

    (5.3)   ‖ Σ_{k∈F} a_ke_kξ^{i_k} ‖ ≤ ε/4        for all signs e_k = ±1.

Let e_k (k ∈ F) be independent random signs. For all n, t ∈ T_n and k ∈ F

    E | Σ_{j∈F} a_je_jξ^{i_j}_n(t) | ≥ | E e_k Σ_{j∈F} a_je_jξ^{i_j}_n(t) | = a_k|ξ^{i_k}_n(t)|.

For k ∈ F let S'^k_n be S^k_n minus the union of all S^{k'}_n with k' ∈ F, k' > k. For fixed n these sets are disjoint. So,
pointwise on T_n,

    E | Σ_{j∈F} a_je_jξ^{i_j}_n | ≥ Σ_{k∈F} a_k|ξ^{i_k}_n| 1_{S'^k_n} ≥ Σ_{k∈F} a_kh^k_n − Σ_{k∈F} a_k Σ_{k'∈F, k'>k} |ξ^{i_k}_n| 1_{S^{k'}_n}.

We take norms in X_{L_n} (a lattice norm; the norm of a mean is at most the mean of the norms) and use (5.3) and (5.2):

    ‖ Σ_{k∈F} a_kh^k_n ‖ ≤ ε/4 + Σ_{k∈F} a_k Σ_{k'≥2} 3^{−k'}ε = ε/4 + ε/6 = 5ε/12      for all n.

So p_𝒰(Σ_{k∈F}a_kh^k) ≤ 5ε/12 < ε/2. This contradicts Lemma 6. ∎

### 5.4 Constants

Let γ = ε = ρ/64, let κ be the number from Lemma 7 for this γ, let θ be the function from Lemma 8 for these ε and κ, and C = ‖θ‖
= sup_n‖θ_n‖_{L_n} ≥ 1. M_i is the set in Lemma 8. By Lemma 7

    (5.4)   |φ_i|(M_i) ≤ ρ/64      for all i.

Put ψ^i_n = ξ^i_n 1_{|ξ^i_n| ≤ θ_n} and g^i_n = ψ^i_n/θ_n. So |g^i_n| ≤ 1, |ψ^i_n| ≤ |ξ^i_n|, and

    (5.5)   ‖ξ^i_n − ψ^i_n‖ ≤ ρ/64      for all n ∉ M_i.

For each n let Q_n be an admissible measure on T_n that is optimal for θ_n (see 1.3). E_n is the expectation with respect to
Q_n, and μ_n(B) = E_n[θ_n1_B]. So μ_n(B) > 0 for B ≠ ∅. For a partition 𝒢 of T_n let 𝔼_{μ_n}[g|𝒢] be the function that on I ∈ 𝒢
is equal to E_n[gθ_n1_I]/μ_n(I).

### 5.5 The inductive construction

We construct indices i_1 < i_2 < ..., functions f^j_n: T_n → [−1,1] (j ≥ 1, n ≥ 1), partitions 𝓕^j_n of T_n (j ≥ 0, n ≥ 1) and
integers d_j (j ≥ 0, independent of n) such that for all n and all j ≥ 1

 (a) 𝓕^0_n = {T_n}, d_0 = 1; 𝓕^j_n is a refinement of 𝓕^{j−1}_n with at most d_j members, and f^j_n is constant on each member
     of 𝓕^j_n;
 (b) for all signs e_1, ..., e_j = ±1 the functions R^j_n = θ_n(1+e_1f^1_n)(1+e_2f^2_n)···(1+e_jf^j_n) and R^{j−1}_n (R^0_n =
     θ_n) satisfy

        ‖R^j_n‖ ≤ ‖R^{j−1}_n‖ + 2^{−j}C;

 (c) ⟨f^jθ, φ_{i_j}⟩ ≥ ρ/4, where f^jθ = (f^j_nθ_n)_n ∈ Y.

Let j ≥ 0 and suppose that the objects with indices up to j are constructed (for j = 0 there is nothing to do; put i_0 = 0). We
construct those with index j+1.

*Choice of m.* Choose m with 4ε_m < 1 and

    (5.6)   2^{j+1} d_j β_m C ≤ 2^{−j−1} ρ/64.

Let m_n = min(m, L_n), and let 𝒢_n be the common refinement of 𝓕^j_n and the partition of T_n into the sets [s], |s| = m_n. It
has at most d = 2^m d_j members; we list them as I_{n,1}, ..., I_{n,d}, adding empty sets if necessary. Every nonempty member of
𝒢_n lies in exactly one [s] with |s| = m_n, and each such [s] contains at most d_j of them.

*Big and small members.* Let I ∈ 𝒢_n be nonempty, I ⊂ [s], |s| = m_n. We call I *big* if V_s(θ_n1_I) ≤ 2E_n[θ_n1_I|s], and
*small* otherwise. If I is small, then Lemma 5 with h = θ_n1_I gives E_n[θ_n1_I|s] < V_s(θ_n1_I) − E_n[θ_n1_I|s] ≤ β_mV_s(θ_n)
and so V_s(θ_n1_I) ≤ 2β_mV_s(θ_n). (If L_n < m, then m_n = L_n and all nonempty members are big by the last statement of Lemma
5.) Let Z_n be the union of the small members of 𝒢_n. Then V_s(θ_n1_{Z_n}) ≤ 2d_jβ_mV_s(θ_n) for all |s| = m_n, and by 1.2 and
(5.6)

    (5.7)   ‖θ_n1_{Z_n}‖ ≤ 2d_jβ_mC ≤ ρ/64.

*An operator that factors through ℓ_∞.* For a function u on T_n put

    K_nu = Σ_{I∈𝒢_n big} ( E_n[u1_I]/μ_n(I) ) θ_n1_I.

If I ⊂ [s] is big, then V_s(θ_n1_I) ≤ 2E_n[θ_n1_I|s] = 2μ_n(I)/Q_n([s]). Hence for |s| = m_n

    V_s(K_nu) ≤ Σ_{I⊂[s] big} ( E_n[|u|1_I]/μ_n(I) ) · 2μ_n(I)/Q_n([s]) ≤ 2E_n[|u| | s] ≤ 2V_s(u),

    (5.8)   ‖K_nu‖ ≤ 2‖u‖.

Let K: Y → Y, (Kx)_n = K_nx_n. Then K = ΓA with the linear operators

    A: Y → (ℓ_∞)^d,    Ax = ( (E_n[x_n1_{I_{n,r}}])_n )_{r≤d},
    Γ: (ℓ_∞)^d → Y,    ( Γ(α_1,...,α_d) )_n = Σ_{r: I_{n,r} big} ( α_r(n)/μ_n(I_{n,r}) ) θ_n1_{I_{n,r}}.

By (1.2) for s = ∅, ‖A‖ ≤ 1. For a big I ⊂ [s] the function θ_n1_I/μ_n(I) vanishes outside [s] and has V_s at most 2/Q_n([s]) ≤
2(8/3)^m; by 1.2 its norm is at most 2(8/3)^m. So ‖Γ‖ ≤ 2d(8/3)^m < ∞. Now Aξ^i → 0 weakly in (ℓ_∞)^d and Γ^*φ_i → 0 weakly in
the dual of (ℓ_∞)^d as i → ∞. By Fact B, ⟨Kξ^i, φ_i⟩ = ⟨Aξ^i, Γ^*φ_i⟩ → 0. So we can choose an index i = i_{j+1} > i_j with

    (5.9)   |⟨Kξ^i, φ_i⟩| ≤ ρ/64.

*Definition of f^{j+1}.* Let τ = ρ/(64C). Let g̃_n be the function that we get from g^i_n by rounding its values towards 0 to
integer multiples of τ. So |g̃_n| ≤ |g^i_n| ≤ 1, |g̃_n − g^i_n| ≤ τ, and g̃_n takes at most 2/τ + 1 values. Put

    f^{j+1}_n = ½ 1_{T_n∖Z_n} ( g̃_n − 𝔼_{μ_n}[g̃_n|𝒢_n] )   if n ∉ M_i,         f^{j+1}_n = 0   if n ∈ M_i.

Let 𝓕^{j+1}_n be the common refinement of 𝒢_n and the partition of T_n into the level sets of g̃_n. It has at most d_{j+1} :=
⌊d(2/τ+1)⌋ members, a number that does not depend on n. We have |f^{j+1}_n| ≤ 1, and (a) holds. Since Z_n is a union of members
of 𝒢_n,

    (5.10)  E_n[θ_nf^{j+1}_n1_I] = 0       for all I ∈ 𝒢_n.

*Proof of (b).* Fix n and the signs. Write e = e_{j+1}, f = f^{j+1}_n, R = R^j_n. If L_n < m, then all members of 𝒢_n are single
points, so f = 0 and there is nothing to prove. Let L_n ≥ m, so m_n = m. By (a) for the indices up to j, R = c_Dθ_n on each D ∈
𝓕^j_n, with a constant 0 ≤ c_D ≤ 2^j. Let |s| = m and D ∈ 𝓕^j_n. The function h = ½θ_n1_{D∩[s]}(1+ef) satisfies 0 ≤ h ≤ θ_n. The
set D∩[s] is empty or a member of 𝒢_n. So by Lemma 5 and (5.10)

    V_s(θ_n1_{D∩[s]}(1+ef)) = 2V_s(h) ≤ 2E_n[h|s] + 2β_mV_s(θ_n) = E_n[θ_n1_D|s] + 2β_mV_s(θ_n).

We multiply by c_D ≤ 2^j and add over the at most d_j sets D ∈ 𝓕^j_n:

    V_s(R(1+ef)) ≤ E_n[R|s] + 2^{j+1}d_jβ_mV_s(θ_n) ≤ V_s(R) + 2^{j+1}d_jβ_mV_s(θ_n).

This holds for all |s| = m. By 1.2 and (5.6), ‖R^{j+1}_n‖ ≤ ‖R^j_n‖ + 2^{j+1}d_jβ_mC ≤ ‖R^j_n‖ + 2^{−j−1}C.

*Proof of (c).* Let n ∉ M_i. Then

    2f^{j+1}_nθ_n = 1_{T_n∖Z_n} g̃_nθ_n − 1_{T_n∖Z_n} 𝔼_{μ_n}[g̃_n|𝒢_n] θ_n.

The first term differs from ψ^i_n = g^i_nθ_n by at most τθ_n + θ_n1_{Z_n} pointwise, so by at most τC + ρ/64 = 2ρ/64 in norm, by
(5.7). With (5.5): its distance to ξ^i_n is at most 3ρ/64. The second term differs from 1_{T_n∖Z_n}𝔼_{μ_n}[g^i_n|𝒢_n]θ_n by at
most τθ_n pointwise, so by at most ρ/64 in norm. And 1_{T_n∖Z_n}𝔼_{μ_n}[g^i_n|𝒢_n]θ_n = Σ_{I big}(E_n[ψ^i_n1_I]/μ_n(I))θ_n1_I =
K_nψ^i_n, which differs from K_nξ^i_n by at most 2‖ψ^i_n − ξ^i_n‖ ≤ 2ρ/64 in norm, by (5.8) and (5.5). So its distance to
K_nξ^i_n is at most 3ρ/64. Together

    ‖ 2f^{j+1}_nθ_n − (ξ^i_n − K_nξ^i_n) ‖ ≤ 6ρ/64      for n ∉ M_i.

Let P be the coordinate projection onto the complement of M_i. As f^{j+1}_n = 0 for n ∈ M_i, 2f^{j+1}θ = P(2f^{j+1}θ). Since
‖ξ^i − Kξ^i‖ ≤ 3, (5.1), (5.9) and (5.4) give

    ⟨2f^{j+1}θ, φ_i⟩ ≥ ⟨P(ξ^i − Kξ^i), φ_i⟩ − 6ρ/64
                    = ⟨ξ^i, φ_i⟩ − ⟨Kξ^i, φ_i⟩ − ⟨P_{M_i}(ξ^i − Kξ^i), φ_i⟩ − 6ρ/64
                    ≥ ρ − ρ/64 − 3|φ_i|(M_i) − 6ρ/64 ≥ ρ − 10ρ/64 ≥ ρ/2.

This is (c), and the induction is complete.

### 5.6 Conclusion

By (b), ‖R^J_n‖ ≤ ‖θ_n‖ + CΣ_{j≥1}2^{−j} ≤ 2C for all n, J and all signs. By Fact A for the weakly null sequence (φ_{i_j})_j
there are J and a_1, ..., a_J ≥ 0 with Σa_j = 1 and ‖Σ_{j≤J}a_je_jφ_{i_j}‖ ≤ ρ/(16C) for all signs. Let e_1, ..., e_J be
independent random signs and R = (R^J_n)_n, a random element of Y with finitely many values and ‖R‖ ≤ 2C. By independence
E[e_jR] = f^jθ for j ≤ J, because E e_j(1+e_jf^j) = f^j and E(1+e_kf^k) = 1. So by (c)

    ρ/4 ≤ Σ_{j≤J} a_j⟨f^jθ, φ_{i_j}⟩ = E ⟨R, Σ_{j≤J} a_je_jφ_{i_j}⟩ ≤ 2C · ρ/(16C) = ρ/8,

a contradiction. This proves

**Theorem 9.** For every sequence (L_n) of integers L_n ≥ 0 the space (⊕_n X_{L_n})_∞ has the Dunford-Pettis property.

With Proposition 3 this proves Theorem 1. ∎

### 5.7 Appendix: Fact B from the lemmas above

Let x^i and φ_i be weakly null in the unit balls of ℓ_∞ and (ℓ_∞)^*, and δ > 0. ℓ_∞ is the space Y for L_n = 0, so Lemma 7
applies to ν = Σ2^{−i}|φ_i| (its proof uses only Fact A). Let B_i = {k : |x^i(k)| > δ}. Then ν(B_i) → 0: otherwise ν(B_i) ≥ c >
0 for i in an infinite set A; by Fact A there are a_i ≥ 0, i ∈ A, Σa_i = 1, with Σa_i|x^i(k)| ≤ δc/2 for all k (choose the signs
depending on k), so Σa_i1_{B_i} ≤ c/2 and Σa_iν(B_i) ≤ c/2, a contradiction. By Lemma 7 |φ_i|(B_i) → 0. So limsup|φ_i(x^i)| ≤
limsup(δ + |φ_i|(B_i)) = δ. ∎


## 6. Remarks (not used above)

**6.1 Complex scalars.** Let X_L^ℂ be the space of complex functions on {0,1}^L with the norm ‖|f|‖_L. A complex Banach space
has the DPP if and only if the underlying real space has it: φ ↦ Re φ is a real-linear isometry from X^* onto the dual of the
real space, and Im φ(x) = −Re φ(ix). As a real space (⊕X_L^ℂ)_∞ is isomorphic to Y⊕Y, and (⊕(X_L^ℂ)^*)_∞ is isomorphic to W⊕W.
So Theorem 1 holds for complex scalars, too.

**6.2 Other weights.** Let 0 ≤ η_l ≤ 1/4. The proofs show: if Ση_l² < ∞, then every ℓ_∞-sum of spaces X_L has the DPP; if Ση_l =
∞, then (⊕X_L^*)_∞ fails the DPP. (If Ση_l < ∞, then ‖f‖_L is equivalent to the mean of |f|, uniformly in L, the X_L are
uniformly isomorphic to ℓ_1^{2^L}, and both sums have the DPP.) I expect that the condition Ση_l² < ∞ is close to necessary for
the first statement, but I have not proved this.

**6.3 By-product: finite ℓ_1-sums can destroy the property.** By Theorem 9 every ℓ_∞-sum of spaces X_L has the DPP. But for
suitable M_N the space (⊕_N ℓ_1^{M_N}(X_{L_N}))_∞ fails it (L_N as in Proposition 3). *Proof.* Let ω^1, ω^2, ... be independent
random elements of Ω_N. For i ≤ N let x_i(N) = M^{-1}(y_{t_i(ω^1)}, ..., y_{t_i(ω^M)}) ∈ ℓ_1^M(X_{L_N}) and z_i(N) =
(w_{t_i(ω^1)}, ..., w_{t_i(ω^M)}) in the dual space ℓ_∞^M(X_{L_N}^*). By the law of large numbers (M → ∞, N fixed, finitely many
sets F) we can fix M = M_N and ω^1, ..., ω^M such that ‖|F|^{-1}Σ_{i∈F}x_i(N)‖ ≤ 2E_ω‖|F|^{-1}Σ_{i∈F}y_{t_i(ω)}‖ for all
nonempty F ⊂ {1,...,N}. As in Proposition 3, the elements x_i = (x_i(N))_N (with x_i(N) = 0 for i > N) and the functionals z ↦
lim_{N→𝒰}⟨z(N), z_i(N)⟩ satisfy (3.2), and their pairing is 1. ∎

**6.4 The numbers η_l have to decrease.** For constant η_l = η > 0 the space X_{M+L} is the X_M-valued version X_M(X_L) with the
same rule on all levels. If one places independent random pairs (y_{t_i}, w_{t_i}) below the 2^M nodes of level M and lets M →
∞, a law of large numbers over the nodes seems to give fixed (non-random) sequences in X_{M+L} and X_{M+L}^* that violate the
DPP of (⊕X_L)_∞. This is only a sketch. It explains why a self-similar tree is not enough.

**6.5 Where the hypotheses are used.** Ση_l = ∞: only Π_m → ∞ in Proposition 3. Ση_l² < ∞: only ε_m → 0 in Section 5. η_l ≤ 1/4:
constants in Lemma 1(b) and Lemma 4.


## 7. What this does and does not settle

Settled (if the proof is correct):
- Bourgain's question in Section 4, Remark 4 of the 1981 paper, exactly as stated, has a negative answer, for an explicit
  sequence with dim X_L = 2^L. The spaces are lattices: the indicator functions of points form a 1-unconditional basis.
- Since X_L^** = X_L, the sequence (X_L^*) shows that the other implication is false, too: (⊕X_L^*)_∞ fails the DPP and
  (⊕X_L^**)_∞ has it. So for sequences of finite dimensional spaces the DPP of (⊕X_n)_∞ and the DPP of (⊕X_n^*)_∞ are
  independent of each other. (Both hold for ℓ_1^n, by Bourgain's theorem and since (⊕ℓ_∞^n)_∞ = ℓ_∞. Both fail for ℓ_2^n.)

Not settled:
- The general problem of finding conditions on (X_n) for the DPP of (⊕X_n)_∞ (Castillo-González 1994, Question 1(a), first
  part). Theorem 9 only adds a class of examples.
- Positive results for restricted classes, for example symmetric spaces, or spaces with uniform control of the growth of all
  sequences. In particular nothing is said about a single space X and its finite dimensional subspaces.
- Quantitative versions. No constant here is optimized.


## 8. Checks (not part of the proof)

- checks/sanity.py, sanity.out (exact rational arithmetic): the recursion equals the supremum over admissible measures (60 small
  trees); Lemma 4 (4000 random pairs; the largest observed loss is 0.98 ε_m, the lemma allows 4ε_m); Lemma 1(a), (b) (400 random
  sets). Floating point: the averages in (3.1) for n up to 10^5 (0.72, 0.60, 0.53, 0.49, 0.46 for n = 10, ..., 10^5; the decay
  is slow because Π_m grows like m^{1/4}).
- checks/sanity2.py, sanity2.out (floating point, 1500 random trees with at most 11 levels): optimality of Q, Lemma 5, the bound
  for small members before (5.7), (5.8), (5.10) and the inequality for V_s(R(1+ef)) in the proof of (b). All hold with room.
  Small members are rare in such shallow trees (5 cases), so the bound for them is hardly tested.


## 9. Literature

Read for this note:
- J. Bourgain, On the Dunford-Pettis property, Proc. AMS 81 (1981), 265-272: complete, page images. (The indices in Remark 4 are
  n throughout; the mixed j/n on the problem sheet is an OCR artefact.)
- J. M. F. Castillo, M. González, On the Dunford-Pettis property in Banach spaces, Acta Univ. Carolin. Math. Phys. 35 (1994),
  Question 1(a): the question is listed as open.
- M. D. Contreras, S. Díaz, Bull. Austral. Math. Soc. 53 (1996), 131-134: L_∞(μ,X) and ℓ_∞(X); the question is not mentioned.
- J. Rodríguez, A class of weakly compact sets in Lebesgue-Bochner spaces, arXiv:1611.07199, Section 2.1: definition of
  Talagrand's space.

Not read: M. Talagrand, Israel J. Math. 44 (1983), 317-321 (closed access, no open copy found). Random points of a tree that are
weakly null only in the mean are also the mechanism of his example, as described in Rodríguez, proof of Theorem 2.9.

Search: titles of the works citing Bourgain 1981 (36) and Talagrand 1983 (52) in OpenAlex, six web searches, local copies of the
Palomar and Hexagon registries. Nothing on the question after 1994.


## 10. Where to attack

1. Lemma 4: the identity for D_u and inequality (4.2). Section 5 stands or falls with it.
2. Lemma 8: the ultrafilter 𝒰 is chosen after the infinite sequence (i_k), and Lemma 6 is used only for this 𝒰.
3. Section 5.5, order of the choices: d_j, then m, then 𝒢_n and K, then i_{j+1}, then f^{j+1} and d_{j+1}. No constant may
   depend on n.
4. Lemma 5 is applied to functions h ≤ θ_n only. In the proof of (b) this is why the sum over the d_j sets D appears.
5. Proposition 3: (u_i) is weakly null for every ω, (v_i) only in the mean; v_i is in the dual of W', not in a predual.
