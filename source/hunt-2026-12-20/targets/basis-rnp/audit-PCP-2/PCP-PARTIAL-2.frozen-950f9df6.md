# PCP-PARTIAL-2 — P003, a stronger partial answer for the PCP version

Status: written 22 Dec 2026 by the constructor, NOT AUDITED, optional. It does not touch `CONSTRUCTOR-C.md`, `CHANGES-C.md` or `PCP-PARTIAL.md`.
It is self-contained. It contains Theorem P of `PCP-PARTIAL.md` and the PCP part of Theorem A of `CONSTRUCTOR.md` as special cases (Corollary (a), (b)).
The PCP version of the problem in general stays open.

Scalars: real or complex. "Subspace" = closed linear subspace. Let F, Z be normed spaces and C >= 1. "F C-embeds in Z" means: there is a linear map
j : F -> Z with ||x|| <= ||jx|| <= C||x|| for all x in F. Basis constant = supremum of the norms of the partial sum projections.
**PCP:** X has the PCP if every nonempty bounded set A in X has nonempty relatively weakly open subsets of arbitrarily small diameter.
(This is equivalent to the usual definition: every nonempty closed bounded set A has a point where the identity (A, weak) -> (A, norm) is continuous. If the usual definition holds and x is such a point for the closure of A, then small weak neighbourhoods V of x
meet A, and V ∩ A has small diameter. Conversely, if A is closed, choose weakly open sets V_1 ⊃ V_2 ⊃ ... with V_n ∩ A ≠ ∅, diam(V_n ∩ A) < 1/n and such that the weak closure of V_{n+1} is in V_n: apply the property to the set V_n ∩ A.
By completeness the closures of the sets V_n ∩ A have a common point x in A; x is in every V_n, so x is a point of continuity.)

## 1. Statement

**Theorem Q.** Let C >= 1 and let X be a Banach space such that every finite-dimensional subspace of X C-embeds in every finite-codimensional subspace of X.
If X fails the PCP, then X has a subspace with a Schauder basis (basis constant <= 2 + 8000 C) that fails the PCP.

**Theorem Q'.** Let A be a nonempty bounded subset of X and δ > 0 such that every nonempty relatively weakly open subset of A has diameter > δ. For y in A and k in ℕ call a finite set W in A - y a *k-null family at y* if ||w|| > δ/2
for w in W and if for all f_1,...,f_k in B_{X^*} there is w in W with |f_i(w)| < 1/k for i <= k. Suppose that for all y in A and k in ℕ there is a number n(y,k) such that for every finite Φ in X^* and every ε' > 0 there is
a k-null family W at y with at most n(y,k) elements and with |φ(w)| < ε' for φ in Φ, w in W. Then X has a subspace with a Schauder basis that fails the PCP.

(k-null families with |φ(w)| < ε' always exist, see (N) below. The hypothesis of Theorem Q' is the bound for their cardinality.)

**Corollary.** Suppose that X fails the PCP. Each of the following conditions implies that X has a subspace with a Schauder basis that fails the PCP.
(a) X does not have finite cotype.
(b) For some 1 <= p < ∞ and C, X contains C-isomorphic copies of l_p^n(F) for all n and all finite-dimensional subspaces F of X (for instance X contains l_p(X)).
(c) X is isomorphic to a subspace of L_1(μ).

*Proof of the Corollary from Theorem Q.* We check the hypothesis. Let X_0 be the intersection of the kernels of h functionals φ_1,...,φ_h.
(a) By the theorem of Maurey and Pisier X contains 2-isomorphic copies of all l_∞^n. Let U : l_∞^{n(h+1)} -> X be such a 2-embedding. Divide the coordinates into n blocks of h+1 elements. In each block there is a vector t^B with max |t^B_i| = 1 and
φ_g(U t^B) = 0 for g <= h. The vectors t^B span an isometric copy of l_∞^n, and U maps it into X_0. Every finite-dimensional F 2-embeds in l_∞^n for large n. So C = 4 is possible.
(b) Let F be given, D = dim F with basis x_1,...,x_D, and m > hD. Let U : l_p^m(F) -> X be a C-embedding. The hD equations sum_{i<=m} t_i φ_g(U(e_i ⊗ x_l)) = 0 have a solution t in l_p^m of norm 1. Then x -> U((t_i x)_i) is a C-embedding of F in X_0.
(c) The hypothesis of Theorem Q (with some C) and the PCP are invariant under isomorphisms, so let X be a subspace of L_1(μ). X is not reflexive (reflexive spaces have the PCP), so it contains l_1 (Kadec-Pelczynski), and X_0 contains uniformly isomorphic copies of l_1^n for all n
(blocks as in (a)). Every finite-dimensional subspace of L_1(μ) 2-embeds in l_1^n for large n. ∎

## 2. The main lemma

**Lemma H.** Let F be a finite-dimensional subspace of X, dim F = D >= 1, and let X_0 be a finite-codimensional subspace of X with ||x|| <= 2||x+z|| for x in F, z in X_0. Let j_i : F -> X_0 (i = 1,2,...) be linear maps with
(i) ||x|| <= ||j_i x|| <= C||x|| for x in F, and (ii) ||sum_{i<=p} j_i x_i|| <= 2||sum_{i<=q} j_i x_i|| for p <= q and x_i in F.
Then there is a finite-dimensional subspace G of X_0 such that F ∩ G = {0} and F + G has a basis with basis constant <= 2000 C.

*Remark.* If F C-embeds in every finite-codimensional subspace of X, such maps j_i exist: if j_1,...,j_p are found, take finitely many functionals that norm j_1F+...+j_pF up to the factor 2, let X_p be the intersection of X_{p-1} with their kernels, and let j_{p+1} be a C-embedding of F in X_p.
If u = sum_{i<=p} j_i x_i and v = sum_{p<i<=q} j_i x_i, then v is in X_p, so for one of these functionals ||u|| <= 2|φ(u)| = 2|φ(u+v)| <= 2||u+v||.

### 2.1 Spreading and unconditional copies

**Claim 1.** For every m there are linear maps i_1,...,i_m : F -> X_0 such that N(x_1,...,x_m) := ||sum_l i_l x_l|| satisfies
(N1) (1/2)||x|| <= ||i_l x|| <= 2C||x||;
(N2) N(1_A(1)x_1,...,1_A(m)x_m) <= 2N(x_1,...,x_m) for every A in {1,...,m};
(N3) ||sum_{r<=p} i_{l'_r} x_r|| <= 2||sum_{r<=p} i_{l_r} x_r|| for l_1 < ... < l_p and l'_1 < ... < l'_p in {1,...,m}, x_r in F.

*Proof.* For s = (s_1 < ... < s_{2m}) in ℕ let ν_s(x) = ||sum_{r<=2m} j_{s_r} x_r||, x in F^{2m}. By (ii) ||j_{s_r} x_r|| <= 4ν_s(x), hence max_r ||x_r|| <= 4ν_s(x). The functions ν_s are uniformly bounded and equicontinuous on the compact set
{max ||x_r|| <= 1}. So they form a totally bounded set for the uniform norm on this set. By Ramsey's theorem there is an infinite set of indices such that |ν_s - ν_{s'}| <= 1/16 on {max ||x_r|| <= 1} for all s, s' in this set. We pass to this subsequence of (j_i); then for all s, s' in ℕ
(2.1)  ν_{s'}(x) <= ν_s(x) + (1/16) max ||x_r|| <= (5/4) ν_s(x).
Put i_l = j_{2l} - j_{2l-1}, l <= m. (N1) follows from (i) and (ii). (N3) is (2.1) for vectors of the form (-x_1,x_1,...,-x_p,x_p,0,...,0). For (N2) let B be the complement of A, P in ℕ and L = P+2. For q = 1,...,P the vector
u_q = sum_{l in A} (j_{lL+1} - j_{lL}) x_l + sum_{l in B} (j_{lL+q} - j_{lL+q-1}) x_l
has norm at most (5/4)N(x) by (2.1). The average over q is sum_{l in A} (j_{lL+1} - j_{lL}) x_l + (1/P) sum_{l in B} (j_{lL+P} - j_{lL}) x_l. Since ||x_l|| <= 4N(x) for all l, we get ||sum_{l in A} (j_{lL+1} - j_{lL}) x_l|| <= (5/4 + 8Cm/P)N(x).
By (2.1) again N(1_A x) <= (5/4)(5/4 + 8Cm/P)N(x) <= 2N(x) for large P. ∎

*Consequences.* (N4) If q_l are real numbers, then N(q_1x_1,...,q_mx_m) <= 2κN(x) if 0 <= q_l <= κ, and <= 4κN(x) if |q_l| <= κ. [For 0 <= q_l <= κ write q_l = κ∫_0^1 1_{A(s)}(l) ds with A(s) = {l : q_l > κs}.]
(N5) max_l ||x_l|| <= 2 max_l ||i_l x_l|| <= 4N(x).

### 2.2 Haar functions

Let h >= 1, to be chosen later. For j >= 0 let 𝒟_j be the set of the intervals [r2^{-j},(r+1)2^{-j}), 0 <= r < 2^j; let 𝒟 = 𝒟_0 ∪ ... ∪ 𝒟_{h-1} and m = #𝒟 = 2^h - 1. For I in 𝒟_j let j(I) = j and h_I = 2^{j/2}(1 on the left half of I, -1 on the right half, 0 elsewhere).
The constant 1 and the functions h_I (I in 𝒟) are an orthonormal basis (for L_2[0,1)) of the space of the scalar functions that are constant on the intervals of 𝒟_h.
We order 𝒟 by the level j(I), and from left to right within a level. In this way 𝒟 is identified with {1,...,m}, and we have the maps i_I (I in 𝒟) of Claim 1 and the norm N on F^𝒟.

Let 𝓔 be the space of the functions a : [0,1) -> F that are constant on the intervals of 𝒟_h. For a in 𝓔 let a_0 = ∫a, a_I = ∫a h_I. Then a = a_0 + sum_I h_I a_I, and a -> (a_0,(a_I)) is a linear bijection of 𝓔 onto F × F^𝒟.

*Truncation.* Let t = r2^{-h}, 0 < r < 2^h, a in 𝓔, a' = 1_{[0,t)}a. The intervals I in 𝒟 with t in the interior of I are nested, one for each of the levels 0,...,s for some s >= 0; call them I_0 ⊃ I_1 ⊃ ... ⊃ I_s. Let c_j = ∫_0^t h_{I_j}. Then 0 <= c_j <= 2^{-j/2}/2.
(2.2)  a'_0 = t a_0 + sum_{j<=s} c_j a_{I_j};
(2.3)  a'_I = θ_I a_I with θ_I in {0,1}, if I is not one of the I_j;
(2.4)  a'_{I_j} = c_j a_0 + sum_{i<=s} q_{ji} a_{I_i},  q_{ji} = ∫_0^t h_{I_j}h_{I_i},  0 <= q_{jj} <= 1,  |q_{ji}| <= 2^{-|i-j|/2}/2 for i ≠ j.
Indeed, if I is not one of the I_j, then 1_{[0,t)}h_I is h_I or 0; this gives (2.3), and it shows that these I do not contribute to (2.2) and (2.4), because h_I is orthogonal to 1 and to the h_{I_j}. If i < j, then h_{I_i} is constant on I_j with values ±2^{i/2}, so |q_{ji}| = 2^{i/2}c_j <= 2^{(i-j)/2}/2; and q_{ij} = q_{ji}.

### 2.3 The space G

Let (x_l, x_l^*)_{l<=D} be an Auerbach basis of F (||x_l|| = ||x_l^*|| = 1, x_l^*(x_k) = δ_lk), and |x| = (sum_l |x_l^*(x)|^2)^{1/2} for x in F. So |x| <= D^{1/2}||x|| and ||sum_l x_l^*(x)1_L(l) x_l|| <= D^{1/2}|x| for every set L.
For b = (b_I) in F^𝒟 let ℋ(b) = ( sum_I 2^{j(I)/2} |b_I|^2 )^{1/2}.
Let H_1 = sum_I i_I(F) in X_0. Take finitely many functionals that norm H_1 up to the factor 2, and let X_1 be the intersection of X_0 and their kernels. By Dvoretzky's theorem there is a linear map U : l_2^{mD} -> X_1 with |v| <= ||Uv|| <= 2|v|. Let
g(b) = u(b) + v(b),  u(b) = sum_I i_I b_I,  v(b) = D^{-1/2} U( (2^{j(I)/4} x_l^*(b_I))_{I,l} ),  G = {g(b) : b in F^𝒟} in X_0.
So ||u(b)|| = N(b) and D^{-1/2}ℋ(b) <= ||v(b)|| <= 2D^{-1/2}ℋ(b). On F × F^𝒟, and by the bijection above also on 𝓔, define
|||(x,b)||| = ||x|| + N(b) + D^{-1/2}ℋ(b).

(2.5)  ||x + g(b)|| <= 2|||(x,b)||| <= 34||x + g(b)||.
The first inequality is clear. By the choice of X_1, ||u(b)|| <= 2||g(b)||, so ||v(b)|| <= 3||g(b)||. By the assumption on X_0, ||x|| <= 2||x+g(b)||, so ||g(b)|| <= 3||x+g(b)||. Together |||(x,b)||| <= 2||x+g(b)|| + 5||g(b)|| <= 17||x+g(b)||.
So F ∩ G = {0}, and it is enough to find a basis of (𝓔, |||.|||) with basis constant <= 57 C.

### 2.4 The basis

Order the vectors 1_J x_l (J in 𝒟_h from left to right, for equal J: l = 1,...,D) lexicographically. They are a linear basis of 𝓔. A partial sum of a in 𝓔 has the form 1_{[0,t)}a + 1_J v, where J = [t,t+2^{-h}) in 𝒟_h and v = sum_{l<=l_0} x_l^*(a(J)) x_l; a(J) is the value of a on J.

**(A) |||1_{[0,t)}a||| <= 29 C |||a|||.** Let 0 < t < 1, a' = 1_{[0,t)}a, b = (a_I), b' = (a'_I). Note sum_{j>=0} 2^{-j/2} < 3.42 and sum_{d>=1} 2^{-d/2} < 2.42.
- By (2.2) and (N5): ||a'_0|| <= ||a_0|| + (1/2)(3.42)(4N(b)) <= ||a_0|| + 7N(b).
- N(b'): by (2.3) and (2.4) b' is the sum of the following vectors. First (θ_I a_I) with θ_{I_j} := q_{jj}; its norm is <= 2N(b) by (N4). Second, for d = 1,...,s, the vector with the entries q_{j,j-d}a_{I_{j-d}} at I_j (d <= j <= s) and 0 elsewhere. The map I_{j-d} -> I_j is increasing.
  So by (N3) and (N4) the norm is <= 2·4·2^{-d/2}/2·N(b) = 4·2^{-d/2}N(b). Third, for d = 1,...,s, the vector with the entries q_{j,j+d}a_{I_{j+d}} at I_j (0 <= j <= s-d); the norm is <= 4·2^{-d/2}N(b) for the same reason. Fourth the vector with the entries c_j a_0 at I_j; by (N1) its norm is <= sum_j (2^{-j/2}/2)·2C||a_0|| <= 4C||a_0||.
  Together N(b') <= (2 + 8·2.42)N(b) + 4C||a_0|| <= 22N(b) + 4C||a_0||.
- ℋ(b'): the same four vectors. The weight of I_j is 2^{j/2} (for the square). The first has ℋ <= ℋ(b). For the second ℋ <= (1/2)2^{-d/2}2^{d/4}ℋ(b), for the third ℋ <= (1/2)2^{-d/2}2^{-d/4}ℋ(b). The sums over d >= 1 are <= (1/2)(5.29 + 1.47)ℋ(b) <= 3.4ℋ(b).
  For the fourth ℋ <= ( sum_j 2^{j/2}2^{-j}/4 )^{1/2}|a_0| <= |a_0| <= D^{1/2}||a_0||. So
  (2.6)  D^{-1/2}ℋ(b') <= 5D^{-1/2}ℋ(b) + ||a_0||.
Adding up: |||a'||| <= (2+4C)||a_0|| + 29N(b) + 5D^{-1/2}ℋ(b) <= 29C|||a|||.

**(B) |||1_J v||| <= 28 C |||a||| if 2^{h/4} >= D.** For every w in F, (1_J w)_0 = 2^{-h}w, (1_J w)_I = ±2^{j(I)/2-h}w for I ⊃ J, and (1_J w)_I = 0 for the other I in 𝒟. Note sum_{j<h} 2^{j/2} < 2.42·2^{h/2}. So
||(1_J v)_0|| + N(((1_J v)_I)) <= 2^{-h}||v|| + 2C·2.42·2^{-h/2}||v|| <= 6C2^{-h/2}||v||.
Now ||v|| <= D^{1/2}|a(J)|, and by a(J) = a_0 + sum_{I⊃J} ±2^{j(I)/2}a_I and the Cauchy-Schwarz inequality
|a(J)| <= |a_0| + sum_{I⊃J} 2^{j(I)/4}·2^{j(I)/4}|a_I| <= D^{1/2}||a_0|| + (2.42·2^{h/2})^{1/2}ℋ(b) <= D^{1/2}(1 + 1.56·2^{h/4})|||a||| <= 3D^{1/2}2^{h/4}|||a|||.
So ||v|| <= 3D2^{h/4}|||a|||, and ||(1_J v)_0|| + N(((1_J v)_I)) <= 18CD2^{-h/4}|||a||| <= 18C|||a|||.
For the third part of the norm: x_l^*(1_J v) = x_l^*(1_J a) for l <= l_0, and = 0 for l > l_0. So ℋ(1_J v) <= ℋ(1_J a), and 1_J a = 1_{[0,t+2^{-h})}a - 1_{[0,t)}a. By (2.6) (which is trivial for t = 0 and for t + 2^{-h} = 1) D^{-1/2}ℋ(1_J v) <= 10|||a|||.
Together |||1_J v||| <= (18C+10)|||a||| <= 28C|||a|||.

Choose h with 2^{h/4} >= D. By (A) and (B) the basis constant of (1_J x_l) for |||.||| is at most 57C, and by (2.5) F + G has a basis with basis constant at most 34·57C < 2000C. ∎

## 3. Proof of Theorem Q

*Preparation.* X fails the PCP. So there are a bounded set A in X and δ > 0 such that every nonempty relatively weakly open subset of A has diameter > δ. Consequence:
(N) for y in A, a finite set Φ in X^*, k in ℕ and ε' > 0 there is a k-null family W at y with |φ(w)| < ε' for φ in Φ, w in W.
Indeed, for given f_1,...,f_k in B_{X^*} the set {x in A : |φ(x-y)| < ε' (φ in Φ), |f_i(x-y)| < 1/k (i <= k)} is relatively weakly open and contains y. Its diameter is > δ, so it contains x with ||x-y|| > δ/2. For w = x-y the set {(g_1,...,g_k) in (B_{X^*})^k : |g_i(w)| < 1/k for i <= k}
is weak* open and contains (f_1,...,f_k). Finitely many of these sets cover the weak* compact set (B_{X^*})^k. The corresponding w form W.

*Construction.* Let ε_n = 2^{-n-6}min(δ,1). We construct finite trees 𝒯_0 ⊂ 𝒯_1 ⊂ ..., points y_t in A and x_t in X for the nodes t, and finite-dimensional spaces E_0, E_1, ... in X. Let 𝒯_0 = {root}, x_root = y_root in A, E_0 = span{x_root}.
Suppose that step n is done, and let Y_n = E_0 + ... + E_n. Let (t,k) be the next pair in an enumeration of all pairs (node, natural number) in which every pair occurs once and every node is constructed before its pairs occur. Choose a finite linearly independent set Φ = {φ_1,...,φ_g} in X^* such that for every y in Y_n
there is φ in span Φ with ||φ|| <= 1 and ||y|| <= (1+ε_n)|φ(y)|, and choose e_1,...,e_g in X with φ_i(e_l) = δ_il. Let X' = ∩ ker φ_i. Apply (N) to y_t, Φ, k and ε' = ε_{n+1}/(1 + sum ||e_i||); let W be the family. For w in W let w' = w - sum_i φ_i(w)e_i. So w' in X' and ||w-w'|| <= ε_{n+1}.
The new nodes are the children t_w (w in W) of t; y_{t_w} = y_t + w in A, x_{t_w} = x_t + w'. Let F = span{w' : w in W} in X'; F ≠ {0}, because ||w'|| >= δ/2 - ε_{n+1} > 0. Take finitely many functionals that norm F up to the factor 2, and let X_0 be the intersection of X' and their kernels.
Then ||x|| <= 2||x+z|| for x in F, z in X_0. By the hypothesis of Theorem Q and the remark after Lemma H there are maps j_i as in Lemma H. Let G in X_0 be the space of Lemma H and E_{n+1} = F + G. So E_{n+1} is a subspace of X' and has a basis with basis constant <= 2000C.

*The subspace Y.* Let Y be the closed linear span of all E_n. For y in Y_n and e in E_{n+1} we have ||y|| <= (1+ε_n)||y+e||, because E_{n+1} is in the kernel of all φ in span Φ. So ||y|| <= Π(1+ε_i)||y+e|| <= 2||y+e|| for y in E_0+...+E_n, e in E_{n+1}+...+E_q.
Let the bases of E_0 (if x_root ≠ 0), E_1, E_2, ... be written one after the other. A partial sum of x = w_0+...+w_q (w_i in E_i) has the form w_0+...+w_{p-1}+πw_p with ||w_0+...+w_{p-1}|| <= 2||x||, ||w_p|| <= 4||x|| and ||π|| <= 2000C. So this is a Schauder basis of Y with basis constant <= 2+8000C.
All x_t are in Y. Along a branch the errors add up: ||x_t - y_t|| <= sum_n ε_{n+1} <= δ/32. So B = {x_t} is a bounded subset of Y.

*Y fails the PCP.* Let V be a weakly open subset of Y with V ∩ B ≠ ∅, x_t in V. There are f_1,...,f_r in B_{Y^*} and η > 0 such that every x in Y with |f_i(x-x_t)| < η (i <= r) is in V. Extend the f_i to functionals in B_{X^*}. The pairs (t,k), k in ℕ, are treated in different steps n(t,k)+1, so n(t,k) -> ∞ for k -> ∞.
Take k >= r with 1/k < η/2 and ε_{n(t,k)+1} < η/2. In the family W of this step there is w with |f_i(w)| < 1/k for i <= r, so |f_i(x_{t_w}-x_t)| = |f_i(w')| < η. So x_{t_w} in V, and ||x_{t_w}-x_t|| = ||w'|| >= δ/2 - ε_{n+1} >= δ/4. Hence every nonempty relatively weakly open subset of B has diameter >= δ/4, and Y fails the PCP. ∎

## 4. Proof of Theorem Q'

Only the choice of W and of the maps j_i in the construction is changed. Let t, k, Y_n, Φ, X' be as above and n_0 = n(y_t,k). We choose k-null families W_1, W_2, ... at y_t with at most n_0 elements, perturbations W_i' as above and finite-codimensional subspaces X' = X'_0 ⊃ X'_1 ⊃ X'_2 ⊃ ... such that
W'_i is in X'_{i-1}, ||w-w'|| <= ε_{n+1} for w in W_i, and X'_i is the intersection of X'_{i-1} with the kernels of finitely many functionals that norm F_1+...+F_i up to the factor 2, where F_i = span W'_i. (Apply the hypothesis to a linearly independent finite set of functionals whose kernels have the intersection X'_{i-1}.)
The dimensions of the F_i are between 1 and n_0. The set of the d-dimensional normed spaces with the Banach-Mazur distance is compact, so there are infinitely many indices i(0) < i(1) < i(2) < ... such that all F_{i(r)} have the same dimension and mutual Banach-Mazur distance < 2.
Put W = W_{i(0)}, F = F_{i(0)}, X_0 = X'_{i(0)}, and let j_r : F -> F_{i(r)} in X_0 (r >= 1) be isomorphisms with ||x|| <= ||j_r x|| <= 2||x||. (ii) of Lemma H holds, because F_{i(r)} is in X'_{i(r)-1}, which is contained in the kernels of functionals that norm F_{i(1)}+...+F_{i(r-1)} up to the factor 2. So Lemma H applies with C = 2.
The rest of the proof is the same. ∎

## 5. Remarks

1. In Theorem Q the hypothesis is used only for the spaces F = span{w'} that occur in the construction (spans of small perturbations of k-null families).
2. *What a counterexample to the PCP version must look like.* X fails the PCP, has the CPCP (Theorem B) and finite cotype, contains l_1 (Ghoussoub-Maurey), does not embed in L_1. For every bounded set A as in Theorem Q' there are y in A and k such that the cardinalities of the k-null families near y tend to infinity when the weak neighbourhood of y shrinks,
and the spans of the k-null families cannot always be chosen so that they embed uniformly in the finite-codimensional subspaces. I have neither a proof that this is impossible nor an example.
3. The idea of Lemma H: a finite-dimensional space F has a "path" from 0 to the identity through the operators a -> 1_{[0,t)}a on F-valued functions; the constant functions are the given copy of F, and the Haar coefficients live in other copies of F. The matrices of these operators in the Haar basis decay exponentially away from the diagonal,
so they are bounded for every spreading and unconditional way of adding the copies of F, not only for l_p-sums. The Hilbert space part makes one single step (one interval J) harmless.
4. Results of this type (making a space with an approximation property complemented in a space with a basis) go back to Pelczynski and to Johnson, Rosenthal and Zippin. I do not claim that Lemma H is new, and I have made no literature search for Theorem Q.
5. Numerical sanity check: `checks-C/check_haar_lemma.py`, output `.out`: the bounds for the matrix entries hold, and in random tests the largest ratio |||partial sum|||/|||a||| was 1.33. This is weak evidence and not a part of the proof.
6. The constants are not optimized.
