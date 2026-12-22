# PCP-PARTIAL-4 — P003, PCP version: random samples of null families

Status: written 22 Dec 2026, 18:20-18:40 UTC, by the constructor (AI). NOT AUDITED. No literature search. The PCP version of the problem stays OPEN.
Notation as in `PCP-PARTIAL-3-v2.md` (δ-bad set, D_A(y), k-null, (F1)-(F4), the game 𝔾_C(A,y,k,η), Theorem 2, the sets A_C). Scalars are real; the complex case is in Remark 2.

For a probability λ with finite support in B_X let
ε(λ) = sup{ sum_w λ(w)|f(w)| : f in B_{X^*} }.
"A sample of size n from λ" means independent random vectors w_1,...,w_n with the distribution λ. For A ⊂ {1,...,n} and b in ℝ^n let S_A(b) = sum_{i in A} b_i w_i and S(b) = sum_{i<=n} b_i w_i, ||b||_1 = sum |b_i|.

## 1. Statements

**Lemma S (samples are unconditional up to an l_1-error).** Let s, n in ℕ, 0 < τ <= 1, and let λ be a probability with finite support in B_X with
(1) log(1/ε(λ)) >= 3 n^{1/s} log(9 s n/τ).
Then with probability >= 3/4 a sample of size n from λ has the property
(2) ||S_A(b)|| <= s ||S(b)|| + τ ||b||_1 for all A ⊂ {1,...,n} and all b in ℝ^n.

(For s = 1 the constant is 1, and n may be of the order log(1/ε)/log log(1/ε). For larger s the size n may be of the order (log(1/ε)/log log(1/ε))^s.)

**Theorem S.** Let X be a counterexample, A a δ-bad set in X with A ⊂ ½B_X, s in ℕ, C >= 2s+7, y in A_C, and let k, η (η <= 1) be as in Theorem 2, that is, player I wins 𝔾_C(A,y,k,η). Then there is a weak neighbourhood U of y with the following property.
If λ is a probability with finite support in {w in D_A(y) : y+w in U} and if
(3) log(1/ε(λ)) >= 3 n^{1/s} log(108 s(s+2)n/η),
then a sample of size n from λ is k-null with probability at most 1/4.

So in a counterexample every "strongly null" family of moves near such a point y (ε(λ) very small) becomes k-null only for sample sizes that are larger than (log 1/ε(λ))^{s-o(1)}. Theorem Q' of `PCP-PARTIAL-2.md` treats null families of bounded cardinality; here the cardinality may tend to infinity, if ε(λ) tends to 0 fast enough.

**Theorem S2 (popular points).** Let X be a counterexample, A a δ-bad set in X with A ⊂ ½B_X, C >= 11, y in A_C, k and η <= 1 as in Theorem 2, and τ = η/48. Then there is a weak neighbourhood U of y with the following property.
Let λ be a probability with finite support in {w in D_A(y) : y+w in U}, and let n be such that a sample w_1,...,w_n from λ is k-null with probability > 1/4. Then there is a vector x in X with ||x|| >= τ/2 and
P( dist(x, conv{±w_1,...,±w_n}) <= ||x||/2 ) >= ¼(τ/18)^n.

So random samples that are large enough to be null always have "popular points": fixed vectors x, not small, that are approximated by the absolutely convex hull of the sample with a probability that is not smaller than exponentially small in n. If there were no such points, then the sample itself would span (up to small errors) a space with a good basis. Theorem S2 holds for all λ, strongly null or not. (If the support of λ lies in a space whose dimension is much smaller than n, such points are to be expected.)

**A finite-dimensional statement.** For K >= 1 let 𝔽(K) be the following statement.
*For all k in ℕ and η > 0 there is k' in ℕ such that for every finite-dimensional normed space F and every finite k'-null set W ⊂ B_F there are N in ℕ, a subspace E of F ⊕_1 l_1^N with bc(E) <= K, and a k-null set J ⊂ W with dist((w,0),E) <= η for all w in J.*

**Proposition F.** If 𝔽(K) is true for some K, then the PCP version of P003 has a positive answer: every Banach space that fails the PCP has a subspace with a Schauder basis that fails the PCP. In other words: if there is a counterexample X, then 𝔽(K) is false for every K, and this can be seen in the finite-dimensional subspaces F of X.

(By Lemma S and the computation in Section 3, the conclusion of 𝔽(2s+7) holds for those W that carry a probability λ with (3) for which a sample of size n is k-null with probability > 1/4. But 𝔽(K) is **false for every K**: Theorem U of `PCP-PARTIAL-5.md`, found after this section was written. So Proposition F is true, but its hypothesis is never satisfied. It only shows which uniform statement one would like to have. Remark 7 contains two observations.)

**Remark 1 (two types of points).** Let y be in A. For a weak neighbourhood U of y let c_U = inf ε(λ), λ as in Theorem S. Then one of the following holds.
(α) c_U = 0 for every U. So there are strongly null families in every neighbourhood of y, and Theorem S says that their critical sizes are large.
(β) c = c_U > 0 for some U. Then there is a probability μ on the compact space (B_{X^*}, weak*) with ∫|f(x-y)| dμ(f) >= c for all x in A∩U with ||x-y|| > δ/2. So the operator T : X -> L_1(μ), (Tx)(f) = f(x), restricted to A, is not weak-to-norm continuous at y.
[Proof of (β): for a finite set F of moves the minimax argument in Case 2 of Proposition 8 gives a probability μ_F with ∫|f(w)| dμ_F(f) >= c for w in F. Take a weak* cluster point μ of the μ_F; the functions f -> |f(w)| are weak* continuous on B_{X^*}.]

## 2. Proof of Lemma S

Let ε = ε(λ), τ' = τ/(3s), q = 3n/τ' = 9sn/τ, L = log q, Λ = log(τ'/(nε)) and θ = 2L/Λ. By (1), Λ = log(1/ε) - log(n/τ') > 3n^{1/s}L - L >= 2n^{1/s}L. So nε < τ', 0 < θ < 1 and θ^s n < 1. Let a_r = θ^r n for r = 0,1,2,..., and let s' be the smallest r with a_r < 1. So 1 <= s' <= s, and a_r >= 1 for r < s'.

For every x in X choose a functional f_x in B_{X^*} with f_x(x) = ||x||. For every A ⊂ {1,...,n} let N_A be a τ'-net in the unit ball of l_1^A (in the l_1-norm) with at most (3/τ')^{#A} elements.

*The events.* For 0 <= r < s' let Ω_r be the event that for all A with #A <= a_r and all b in N_A the functional f = f_x, x = S_A(b), satisfies #{i not in A : |f(w_i)| >= τ'} <= a_{r+1}.
Fix A with #A = a <= a_r and b in N_A. The functional f_x depends only on the w_i with i in A. So, given these w_i, the events {|f_x(w_i)| >= τ'}, i not in A, are independent, and by Markov's inequality each of them has probability <= ε/τ'. Hence the probability that at least m of them occur is <= n^m(ε/τ')^m = e^{-mΛ}.
Use this for the smallest integer m > a_{r+1}. Then mΛ > a_{r+1}Λ = 2a_rL. The number of the pairs (A,b) with #A <= a_r, b in N_A, is at most sum_{a<=a_r} n^a(3/τ')^a <= 2q^{a_r} = 2e^{a_rL}, because q >= 9. So P(Ω_r fails) <= 2e^{-a_rL} <= 2/q.
So all events Ω_r (0 <= r < s') occur together with probability >= 1 - 2s/q = 1 - 2τ/(9n) >= 3/4.

*The estimate.* Suppose that all Ω_r occur. We show by induction on r = s', s'-1, ..., 0:
(4) ||S_A(b)|| <= (s'-r)||S(b)|| + 3(s'-r)τ'||b||_1 for all A with #A <= a_r and all b in ℝ^n.
For r = s' we have A = ∅. Let r < s', and let (4) be true for r+1. Let #A <= a_r and ||b||_1 = 1. Choose b° in N_A with ||b|_A - b°||_1 <= τ', let x = S_A(b°), f = f_x and I = {i not in A : |f(w_i)| >= τ'}. As Ω_r occurs, #I <= a_{r+1}. So
||S(b)|| >= f(S(b)) = f(S_A(b)) + f(S_I(b)) + sum_{i not in A∪I} b_i f(w_i) >= (||x|| - τ') - ||S_I(b)|| - τ' >= ||S_A(b)|| - 3τ' - ||S_I(b)||,
and by (4) for r+1 we have ||S_I(b)|| <= (s'-r-1)||S(b)|| + 3(s'-r-1)τ'. This gives (4) for r.
For r = 0 every A ⊂ {1,...,n} is allowed, and 3s'τ' <= τ. This is (2). ∎

## 3. Proof of Theorem S

Suppose that no such U exists. We show that player II wins 𝔾_C(A,y,k,η) in one round; this contradicts the choice of k and η.
Player II announces the number 1. Let V_1 be the choice of player I, V_1 = ∩_{i<=g} ker φ_i with linearly independent φ_i, and let φ_i(e_l) = δ_il. Let τ = η/(12(s+2)) and U = {x : |φ_i(x-y)| < τ/(1+sum||e_l||) for i <= g}. By assumption there are λ with finite support in {w in D_A(y) : y+w in U} ⊂ B_X and n with (3), such that a sample of size n is k-null with probability > 1/4. As 9sn/τ = 108s(s+2)n/η, Lemma S can be used.
So there are w_1,...,w_n in D_A(y) with y+w_i in U such that {w_1,...,w_n} is k-null and (2) holds.

Let w'_i = w_i - sum_l φ_l(w_i)e_l. Then w'_i is in V_1 and ||w_i-w'_i|| < τ. Let S'_A(b), S'(b) be the sums with w'_i in place of w_i. By (2)
(5) ||S'_A(b)|| <= ||S_A(b)|| + τ||b||_1 <= s||S(b)|| + 2τ||b||_1 <= s||S'(b)|| + (s+2)τ||b||_1.

A counterexample contains l_1 (Ghoussoub and Maurey). Let Φ be a finite set in B_{X^*} with ||u|| <= 2max_{φ in Φ}|φ(u)| for all u in span{w'_i}. The finite-codimensional subspace V_1 ∩ ∩_{φ in Φ} ker φ contains l_1, too, and by the theorem of James there are z_1,...,z_n in it with ½||b||_1 <= ||sum b_iz_i|| <= ||b||_1 for all b.
Let v_i = w'_i + (η/2)z_i and E_1 = span{v_1,...,v_n} ⊂ V_1. Put x(b) = sum b_iv_i and Z(b) = (η/2)sum b_iz_i. As Φ vanishes on Z(b), ||S'(b)|| <= 2||x(b)||. So (η/4)||b||_1 <= ||Z(b)|| <= ||x(b)|| + ||S'(b)|| <= 3||x(b)||, that is, ||b||_1 <= (12/η)||x(b)||. In particular the v_i are linearly independent.
For A ⊂ {1,...,n} and b_A = the restriction of b to A we get with (5)
||x(b_A)|| <= ||S'_A(b)|| + (η/2)||b||_1 <= s||S'(b)|| + ((s+2)τ + η/2)||b||_1 <= (2s + (12/η)(η/12 + η/2))||x(b)|| = (2s+7)||x(b)||.
So bc(E_1) <= 2s+7 <= C (the basis (v_i) is even unconditional), and E_1 has property (3) of the game. Moreover dist(w_i,E_1) <= ||w_i-v_i|| < τ + η/2 < η. So {w in D_A(y) : dist(w,E_1) < η} contains the k-null set {w_1,...,w_n}, and player II has won. ∎

## 4. Proof of Theorem S2

**Lemma S2.** Let λ be a probability with finite support in B_X, n in ℕ, 0 < τ <= 1, and suppose that for all x in X with ||x|| >= τ/2
(6) P( dist(x, conv{±w_1,...,±w_n}) <= ||x||/2 ) < ¼(τ/18)^n.
Then with probability >= 3/4 a sample of size n has the property
(7) ||S_A(b)|| <= 2||S(b)|| + τ||b||_1 for all A ⊂ {1,...,n} and all b in ℝ^n.

*Proof.* Let τ'' = τ/3. For A ⊂ {1,...,n} let N_A be a τ''-net in the unit ball of l_1^A with at most (3/τ'')^n = (9/τ)^n elements. Fix A and b° in N_A and put x = S_A(b°). Given the w_i with i in A, the vector x is fixed, and the w_i with i not in A are independent of it. If ||x|| >= τ/2, then by (6) the conditional probability of dist(x, conv{±w_i : i not in A}) <= ||x||/2 is < ¼(τ/18)^n, because conv{±w_i : i not in A} becomes only larger if independent copies are added for i in A. (If A = {1,...,n}, let this hull be {0}; then the distance is ||x|| > ||x||/2.)
There are at most 2^n(9/τ)^n = (18/τ)^n pairs (A,b°). So with probability >= 3/4 we have dist(S_A(b°), conv{±w_i : i not in A}) > ||S_A(b°)||/2 for all pairs with ||S_A(b°)|| >= τ/2.
In this case let ||b||_1 = 1 and A ⊂ {1,...,n}. If ||S_A(b)|| <= τ, then (7) is true. Otherwise choose b° in N_A with ||b|_A - b°||_1 <= τ'', and let x = S_A(b°). Then ||x|| >= ||S_A(b)|| - τ'' > 2τ/3 >= τ/2. The vector -S_{A^c}(b) (A^c = the complement of A) is in conv{±w_i : i not in A}, because ||b||_1 = 1. So
||S(b)|| >= ||x + S_{A^c}(b)|| - τ'' >= ||x||/2 - τ'' >= ½||S_A(b)|| - (3/2)τ'', that is, ||S_A(b)|| <= 2||S(b)|| + 3τ''. ∎

*Proof of Theorem S2.* This is the proof of Theorem S with s = 2, Lemma S2 in place of Lemma S, and τ = η/(12·4) = η/48. If no such U exists, then for the choice V_1 of player I there are λ and n as in the theorem, with (6) for all x with ||x|| >= τ/2. So there are w_1,...,w_n with (7) that form a k-null set, and Section 3 (from (5) on, with s = 2) gives E_1 ⊂ V_1 with bc(E_1) <= 11 <= C. ∎

## 5. Proof of Proposition F

Let X fail the PCP. If X does not contain l_1, the assertion is the theorem of Ghoussoub and Maurey. So let X contain l_1, and let A be δ-bad in X; by scaling we may assume A ⊂ ½B_X. Let y in A, k in ℕ, 0 < η <= 1. We show that player II wins 𝔾_{8K}(A,y,k,η) in one round. Then Theorem 1 gives the assertion.
Let k' belong to 2k and η/8 in 𝔽(K), and let τ = min(η/4, 1/(4k), 1/(2k')). Let V_1 = ∩_{i<=g} ker φ_i be the choice of player I, φ_i(e_l) = δ_il. By (F3) and (F1) there is a finite 2k'-null set W_0 ⊂ D_A(y) such that w' = w - sum_l φ_l(w)e_l satisfies ||w-w'|| < τ for w in W_0. We have w' in V_1 and ||w'|| <= 1+τ. The set W = {w'/(1+τ) : w in W_0} is in the unit ball of F = span W ⊂ V_1, and it is k'-null, because 1/(2k')+τ <= 1/k'.
[The functionals in the definition of "k-null" may be taken in F^* or in X^*, by the Hahn-Banach theorem.]
Take N, E and J from 𝔽(K) (for 2k and η/8). Let Φ be a finite set in B_{X^*} that norms F up to the factor 2, and let z_1,...,z_N in V_1 ∩ ∩_{φ in Φ} ker φ with ½||a||_1 <= ||sum a_iz_i|| <= ||a||_1 (James). For u in F, a in l_1^N let j(u,a) = u + sum a_iz_i in V_1. Then ||j(u,a)|| <= ||u||+||a||_1, ||u|| <= 2||j(u,a)|| and ½||a||_1 <= ||j(u,a)||+||u|| <= 3||j(u,a)||. So ||u||+||a||_1 <= 8||j(u,a)||.
So E_1 = j(E) ⊂ V_1 has bc(E_1) <= 8K. Let J_0 be the set of the w in W_0 with w'/(1+τ) in J. For w in J_0 we have dist(w,E_1) <= ||w-w'|| + (1+τ)η/8 < η/4+η/4 < η. And J_0 is k-null: for f_1,...,f_k in B_{X^*} there is w in J_0 with |f_l(w'/(1+τ))| < 1/(2k), so |f_l(w)| < (1+τ)/(2k)+τ <= (5/4)/(2k)+1/(4k) < 1/k. So player II has won. ∎

## 6. Remarks and reasons to doubt

2. *Complex scalars.* The nets have at most (3/τ')^{2#A} elements. So in Lemma S replace L by 2L in the proof and the factor 3 in (1) and (3) by 6; in Lemma S2 replace (τ/18)^n by (τ^2/162)^n and conv{±w_i} by the absolutely convex hull. The rest does not change.
3. *What Lemma S does not give.* For larger n (up to a small power of 1/ε) condition (1) can be satisfied only with s of the order log n/log(log(1/ε)/(3 log n)). So there is no absolute constant. For still larger n small sets A can be bad: if many of the w_i lie near one point u in the mean (w_i = u + null vectors), then u is cancelled in S(b), but not in S_A(b). These are the popular points of Theorem S2.
Such points must be added to the space E_1 as new basis vectors, and the space that they span must be good itself. This is the open part, at least for the points of type (α). In the few examples that I looked at (random polytopes, two-level l_1-sums) the difficulty disappears if λ is chosen with a critical size that is (nearly) minimal among all λ with ε(λ) <= ε. I have no proof that this is always so.
4. For points of type (β) Theorem S gives nothing if c_U is not small.
5. *Places to check first:* the independence of f_x (Section 2) and of x (Section 4) from the w_i, i not in A; the count of the pairs (A,b); the small constants in Section 5; the choice m > a_{r+1} in the last step r = s'-1, where m = 1.
6. The method (nets, one functional for each point of the net, counting) is standard. I do not know if Lemma S is in the literature. For fixed n and ε -> 0 it is close to the well-known fact that spreading models of weakly null sequences are unconditional.
7. *On 𝔽(K).* (a) If M = M_1 ∪ ... ∪ M_r is rk-null, then one of the sets M_i is k-null. [If each M_i is killed by k functionals, then these rk functionals kill M.] So in 𝔽(K) one can look for J inside one part of any given partition of W into k'/k parts.
(b) The first candidate against 𝔽(K) are the random polytopes: F = ℝ^d with the unit ball conv(±W), W = {g_1/√d,...,g_M/√d} with independent Gaussian vectors g_i, M = Cd, d -> ∞. A heuristic computation (not a proof) says that W is k'-null for k' of the order (log C)^{1/3}, and that random subsets J of W with c(k)d/log C elements are k-null and equivalent, with an absolute constant, to the unit vectors in the symmetric sequence space l_1 + R l_2, R = (d/log C)^{1/2}. So this candidate does not refute 𝔽(K), although the space F itself has no good basis.
