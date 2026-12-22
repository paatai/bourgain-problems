# PCP-PARTIAL — P003, a partial answer for the PCP version

Status: written 22 Dec 2026 by the constructor, NOT AUDITED, optional. It does not touch `CONSTRUCTOR-C.md`.
The PCP version of the problem ("if every subspace of X with a Schauder basis has the PCP, does X have the PCP?")
stays open in general. Known positive cases: X fails the CPCP (Theorem B), X has no finite cotype (Theorem A), X does not contain
l_1 (Ghoussoub–Maurey). The result below adds the case that X contains the spaces l_p^n(F), F a finite-dimensional subspace of X.
The Lemma is of the type of Pelczynski and Johnson–Rosenthal–Zippin (complementing a space with an approximation property to a space
with a basis); I do not claim that it is new.

Scalars: real or complex. "Subspace" = closed linear subspace. Norm of a direct sum U ⊕_1 V: ||u|| + ||v||.

## Statement

**Theorem P.** Let 1 <= p < ∞ and C >= 1. Let X be a Banach space that fails the PCP. Suppose that for every finite-dimensional
subspace F of X and every n the space l_p^n(F) is C-isomorphic to a subspace of X. Then X has a subspace with a Schauder basis that fails the PCP.

**Corollary.**
(a) Let X be any Banach space and 1 <= p < ∞. X has the PCP if and only if every subspace of l_p(X) with a Schauder basis has the PCP.
(b) If X contains a subspace isomorphic to l_p(X) for some 1 <= p < ∞, then X has the PCP if and only if every subspace of X with a Schauder basis has it.
(c) If X is a subspace of L_1(μ), then X has the PCP if and only if every subspace of X with a Schauder basis has it.

Proof of the Corollary from the Theorem.
(a) If X has the PCP, then l_p(X) has it (see below; this direction is only needed for "only if"), and the PCP passes to subspaces. If X fails the PCP, then Z = l_p(X) fails it,
and for every finite-dimensional subspace F of Z the space l_p^n(F) is a subspace of l_p^n(Z), which is isometric to Z. So Theorem P applies to Z with C = 1.
(b) follows in the same way: if X contains l_p(X), then it contains C-copies of all l_p^n(F).
(c) If X is reflexive, it has the PCP. If it is not reflexive, it contains l_1 (Kadec–Pelczynski). A finite-dimensional subspace F of L_1(μ) is 2-isomorphic to a subspace of l_1^m,
hence l_1^n(F) is 2-isomorphic to a subspace of l_1^{nm}, which is C-isomorphic to a subspace of X. Use Theorem P with p = 1. ∎

For the "only if" part of (a): let K be a closed bounded nonempty subset of l_p(X), X with the PCP. Finite sums X^m have the PCP. The l_p-sum of spaces with the PCP has the PCP
(standard: choose a relatively weakly open part of K on which the norm of the first m coordinates is within ε of sup of the norm; there the tails are uniformly small; then use the PCP of X^m).

## Lemma (adding a good complement)

**Lemma P1.** Let 1 <= p < ∞. There is a constant C_p such that for every finite-dimensional space F there are M and a subspace G of l_p^M(F) ⊕_1 l_2^M
such that F ⊕_1 G has a basis with basis constant <= C_p.

*Proof.* Let D = dim F and let (x_l, x_l^*), l <= D, be an Auerbach basis: ||x_l|| = ||x_l^*|| = 1, x_l^*(x_m) = δ_lm. Let N = 2^n, n chosen later. For 0 <= j <= n let 𝒟_j be the set of
the 2^j dyadic intervals of {1,...,N} with 2^{n-j} elements. For a = (a_1,...,a_N) in F^N and I in 𝒟_j put a_I = sum_{i in I} a_i.

Norms. If p = 1, put 𝒩(a) = sum_i ||a_i||. If p > 1, put α = min{(p-1)/2, p/8} and
    𝒩(a) = ( sum_{j=0}^n 2^{jα} sum_{I in 𝒟_j} ||a_I||^p )^{1/p}.
In all cases put
    ℋ(a) = ( sum_{j=0}^n 2^{j/2} sum_{I in 𝒟_j} sum_{l<=D} |x_l^*(a_I)|^2 )^{1/2},      ||a||_E = 𝒩(a) + D^{-1} ℋ(a).
Let E be F^N with this norm. E is isometric to a subspace of l_p^M(F) ⊕_1 l_2^M for large M.

(1) *F is complemented in E.* Let P a = a_{{1,...,N}} = sum_i a_i. Then ||Pa|| <= 𝒩(a) <= ||a||_E. For x in F let Jx = (x/N,...,x/N). For I in 𝒟_j we have (Jx)_I = 2^{-j} x. So 𝒩(Jx) = ||x|| if p = 1, and if p > 1
    𝒩(Jx) = ( sum_j 2^{j(α+1-p)} )^{1/p} ||x|| <= c_p ||x||,   because α + 1 - p <= -(p-1)/2 < 0.
Also ℋ(Jx) = ( sum_j 2^{-j/2} )^{1/2} (sum_l |x_l^*(x)|^2)^{1/2} <= 2 D^{1/2} ||x||. So ||J|| <= c_p + 2 (with c_1 = 1), and PJ = Id_F. Let G = ker P. Then a -> (Pa, a - JPa) is an isomorphism of E onto F ⊕_1 G,
its norm is <= c_p + 4 and the norm of its inverse is <= c_p + 2.

(2) *Stopping.* For 0 <= k <= N let T_k a = (a_1,...,a_k,0,...,0). Claim: 𝒩(T_k a) <= c'_p 𝒩(a) and ℋ(T_k a) <= 8 ℋ(a).
For p = 1 the first inequality is clear with constant 1. Let p > 1 and 1 <= k < N. Let I_j be the interval of 𝒟_j that contains k. If I in 𝒟_j lies to the left of I_j, then (T_k a)_I = a_I; if it lies to the right, (T_k a)_I = 0.
Let b_j = (T_k a)_{I_j}. The set {i in I_j : i <= k} is the disjoint union of I_n = {k} and of the left halves L_{j'} of I_{j'-1}, for those j' in {j+1,...,n} for which I_{j'} is the right half of I_{j'-1}. Note L_{j'} in 𝒟_{j'}.
Put u_{j'} = 2^{j'α/p} ||a_{L_{j'}}|| for these j' and u_{j'} = 0 for the other j' <= n, and u_{n+1} = 2^{nα/p} ||a_k||. The intervals L_{j'} and I_n are different, so sum u_{j'}^p <= 𝒩(a)^p. For 0 <= j <= n
    2^{jα/p} ||b_j|| <= sum_{j'=j+1}^{n} 2^{(j-j')α/p} u_{j'} + 2^{(j-n)α/p} u_{n+1} <= sum_{h>=0} 2^{-hα/p} u_{j+1+h}     (u_i = 0 for i > n+1).
By the triangle inequality in l_p, ( sum_j 2^{jα} ||b_j||^p )^{1/p} <= (1-2^{-α/p})^{-1} 𝒩(a). Hence 𝒩(T_k a) <= (1 + (1-2^{-α/p})^{-1}) 𝒩(a).
The same proof with p = 2, α = 1/2 and l_2^D-valued vectors gives ℋ(T_k a) <= (1 + (1-2^{-1/4})^{-1}) ℋ(a) <= 8 ℋ(a).

(3) *The basis.* Let e_{k,l} in E be the vector with x_l at place k and 0 elsewhere, in the order (1,1),...,(1,D),(2,1),...,(N,D). The partial sum operators are
    R_{k,m} a = T_{k-1} a + δ_k v,    v = sum_{l<=m} x_l^*(a_k) x_l,
where δ_k v has v at place k and 0 elsewhere. From the terms j = n of ℋ: (sum_l |x_l^*(a_k)|^2)^{1/2} <= 2^{-n/4} ℋ(a). Hence
    ||v|| <= D^{1/2} 2^{-n/4} ℋ(a),
    𝒩(δ_k v) <= c''_p 2^{nα/p} ||v|| <= c''_p D^{1/2} 2^{-n/8} ℋ(a)      (α/p <= 1/8; for p = 1: 𝒩(δ_k v) = ||v||),
    ℋ(δ_k v) = ( sum_{j<=n} 2^{j/2} )^{1/2} (sum_{l<=m} |x_l^*(a_k)|^2)^{1/2} <= 2 · 2^{n/4} · 2^{-n/4} ℋ(a) = 2 ℋ(a).
Choose n with 2^{n/8} >= c''_p D^{3/2}. Then 𝒩(δ_k v) <= D^{-1} ℋ(a), so ||δ_k v||_E <= 3 D^{-1} ℋ(a) <= 3 ||a||_E. So all R_{k,m} have norm <= max(c'_p, 8) + 3.
By (1) the space F ⊕_1 G has a basis with constant <= C_p := (c_p+4)(c_p+2)(max(c'_p,8)+3). ∎

## Proof of Theorem P

*Preparation 1.* Let X_0 be a subspace of X of finite codimension h. Then X_0 contains C-copies of all l_p^n(F), F a finite-dimensional subspace of X. Indeed, let U : l_p^{nm}(F) -> X be a C-isomorphic embedding, m > h dim F,
X_0 = ∩_{i<=h} ker φ_i. For each of the n blocks B of m coordinates the h·dim F linear equations sum_{i in B} t_i φ_g(U(e_i ⊗ x_l)) = 0 (g <= h, l <= dim F) have a solution t^B in l_p^m of norm 1. The map (z_B)_B -> (t_i^B z_B)_{B, i in B} is an isometric
embedding of l_p^n(F) into l_p^{nm}(F), and U maps its image into X_0. By Dvoretzky's theorem X_0 contains 2-copies of all l_2^n.

*Preparation 2.* X fails the PCP, so there are a bounded set A in X and δ > 0 such that every nonempty relatively weakly open subset of A has diameter > δ. Consequence: (N) for y in A, finite Φ in X^*, k in ℕ and ε' > 0 there is a finite set W in A - y with ||w|| > δ/2 and
|φ(w)| < ε' (φ in Φ) for all w in W, such that for all f_1,...,f_k in B_{X^*} there is w in W with |f_i(w)| < 1/k for i <= k. (For each (f_1,...,f_k) there is such a w in A - y; the sets {(g_i) : |g_i(w)| < 1/k for i <= k} are weak* open and cover the weak* compact set (B_{X^*})^k.)

*Construction.* We build finite trees 𝒯_0 ⊂ 𝒯_1 ⊂ ..., points y_t in A and x_t in X (t in ∪𝒯_n) and finite-dimensional spaces E_0, E_1, E_2, ... Let 𝒯_0 = {root}, x_root = y_root in A, E_0 = span{x_root}. Let ε_n = 2^{-n-6} δ' with δ' = min(δ,1).
Suppose step n is done and put Y_n = E_0 + ... + E_n. Let (t,k) be the next pair in an enumeration in which every pair (node, natural number) occurs once and in which the node is always already constructed. Choose a finite linearly independent set Φ = {φ_1,...,φ_h} in X^* with
max_{φ in span Φ, ||φ||<=1} |φ(y)| >= (1+ε_n)^{-1} ||y|| for y in Y_n, and e_1,...,e_h in X with φ_i(e_g) = δ_ig. Apply (N) to y_t, Φ, k and ε' = ε_{n+1}/(1 + sum ||e_i||). For w in W let w' = w - sum_i φ_i(w) e_i. Then ||w'-w|| <= ε_{n+1} and w' in X_0 := ∩ ker φ_i.
The new nodes are the children t_w (w in W) of t, y_{t_w} = y_t + w in A, x_{t_w} = x_t + w'. Let F = span{w' : w in W} in X_0.
Let F ⊕_1 G^0 be the space of Lemma P1, G^0 in l_p^M(F) ⊕_1 l_2^M. By Preparation 1 we find in X_0 a C-copy H_1 of l_p^M(F) and a 2-copy H_2 of l_2^M such that finitely many functionals that vanish on H_1 norm F up to the factor 2, and finitely many functionals that vanish on H_2 norm F + H_1 up to the factor 2.
Then ||f|| <= 2||f + h_1|| and ||f + h_1|| <= 2||f + h_1 + h_2|| for f in F, h_i in H_i. So F + H_1 + H_2 is isomorphic to F ⊕_1 H_1 ⊕_1 H_2 with a constant that depends only on absolute constants. Let G be the image of G^0 in H_1 + H_2 and E_{n+1} = F + G. So E_{n+1} is contained in X_0 and has a basis with constant <= C',
where C' depends only on p and C.

*The space Y = [E_n].* For y in Y_n and e in E_{n+1} ⊂ X_0 we have ||y|| <= (1+ε_n) ||y+e||. So (E_n) is an FDD of Y with constant <= Π(1+ε_n) <= 2, and the union of the bases of the E_n is a Schauder basis of Y (constant <= 2 + 4C').
All x_t lie in Y. Along a branch the errors add up: ||x_t - y_t|| <= sum_n ε_{n+1} <= δ/32. So the set B = {x_t} is bounded.

*Y fails the PCP.* Let U be a weakly open set with x_t in U for some t. There are f_1,...,f_m in B_{Y^*} and η > 0 with {x in B : |f_i(x-x_t)| < η for i <= m} ⊂ U. Extend f_i to X with the same norm. Take k >= m, 1/k < η/2 so large that also ε_{n+1} < η/2 for the step n+1 in which (t,k) is treated
(possible, since for fixed t the steps of (t,k) tend to infinity). There is w in W with |f_i(w)| < 1/k for i <= m, so |f_i(x_{t_w} - x_t)| = |f_i(w')| < η. So x_{t_w} in U and ||x_{t_w} - x_t|| >= δ/2 - ε_{n+1} >= δ/4. Hence every nonempty relatively weakly open subset of B has diameter >= δ/4, and the same is true
for the closure of B. So Y fails the PCP. ∎

## Remarks

1. The proof uses more than "X fails the PCP" only through the spaces l_p^n(F), where F is spanned by one null family of (small perturbations of) displacements. It is enough to have C-copies of l_p^n(F) for these F.
2. So a counterexample X to the PCP version must be rather rigid: it has the CPCP, finite cotype, it contains l_1, it is not a subspace of L_1, and it does not contain the spaces l_p^n(F) uniformly for the spaces F spanned by its null families. But l_p(X) is never a counterexample.
3. The set-up is flexible: Lemma P1 is applied to each block F of a finite-dimensional decomposition that is built step by step. I have not checked other properties than the PCP (for the RNP nothing of this is needed, see CONSTRUCTOR-C.md).
4. Why "X does not contain l_1" is a positive case: if 0 is in the weak closure of a bounded set W of displacements and the separable space X does not contain l_1, then a sequence in W tends weakly to 0 (Bourgain-Fremlin-Talagrand), so one can work with one vector at a time and gets a basic sequence.
