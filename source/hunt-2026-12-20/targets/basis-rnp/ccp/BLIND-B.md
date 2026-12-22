<!-- Blind reconstruction: CCP statement (P003: every infinite-dimensional Banach space has local bases far out; failure of the CCP passes to a subspace with a basis).
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-3565b5c6-9a49-5862-82c4-c5543f043430) that saw only the statement (no hint), not our proof; last part sent 16:44 UTC, 22 December 2026;
3 part(s), joined here without changes by the coordinator. No human has checked this text. -->

BLIND REPORT, PART 1 of 3 (verdicts + BLIND.md Sections 0 - 3.3). Parts 2 and 3 follow at once.

VERDICT Statement 1: RECONSTRUCTED (true; complete proof, explicit K = 530, dim E < 2n^5).
VERDICT Statement 2: RECONSTRUCTED (true; complete proof from Statement 1 + Liapounoff).
No hint was needed. No gap is known to me. The repository, the web and git were not used.

----- BLIND.md, complete text, first part -----

# BLIND proof of two statements

Start: Tue Dec 22 2026, 16:18 UTC (`date -u`); text finished about 16:45 UTC. Only the statements were seen: no repository, no web search, no git.

## 0. The statements, word for word

SETTING. Banach spaces are real or complex; "subspace" means closed linear subspace; a basis (e_i) of a finite-dimensional space E, or a Schauder basis of a Banach space, has basis constant at most K if ||sum_{i<=m} a_i e_i|| <= K ||sum_{i<=n} a_i e_i|| for all m <= n and all scalars a_i. A bounded operator T : L_1[0,1] -> X is called completely continuous if it maps weakly convergent sequences to norm convergent sequences. A Banach space X has the complete continuity property (CCP) if every bounded operator T : L_1[0,1] -> X is completely continuous.

STATEMENT 1. There is an absolute constant K with the following property. Let X be an infinite-dimensional Banach space, n a natural number, and Z a subspace of X of finite codimension. Then there is a subspace V of Z, of finite codimension in X, such that every n-dimensional subspace F of V is contained in a finite-dimensional subspace E of V that has a basis with basis constant at most K. (K does not depend on X, n, Z or F. The dimension of E may depend on everything.)

STATEMENT 2. If a Banach space X does not have the CCP, then X has a subspace Y with a Schauder basis such that Y does not have the CCP.

VERDICTS (reasons below): Statement 1: RECONSTRUCTED (true, complete proof, K = 530). Statement 2: RECONSTRUCTED (true, complete proof from Statement 1).

## 1. Conventions and standard facts

Scalars are real or complex. "Finite-codimensional" means: closed subspace of finite codimension in X. N = {1,2,...}; [N]^L is the set of L-element subsets of N, written as increasing sequences k = (k_1 < ... < k_L). int = integral over [0,1].

(S1) Banach-Mazur. The set BM_n of all n-dimensional normed spaces (isometric spaces identified) with the metric log d(E,F), d(E,F) = min ||T|| ||T^{-1}||, is compact.

(S2) Auerbach. An n-dimensional normed space has a basis a_1,...,a_n with ||a_i|| = 1 whose coordinate functionals have norm 1.

(S3) Mazur. If G is a finite-dimensional subspace of X and eta > 0, there is a finite-codimensional W with ||g|| <= (1+eta)||g+w|| for all g in G, w in W.
Proof. Let e = eta/(1+eta), let (g_i) be a finite e-net of the unit sphere of G, x_i* norm one functionals with x_i*(g_i) = 1, W = intersection of the kernels ker x_i*. If ||g|| = 1 and ||g-g_i|| <= e, then ||g+w|| >= ||g_i+w|| - e >= |x_i*(g_i+w)| - e = 1-e = 1/(1+eta).

(S4) Dvoretzky. An infinite-dimensional Banach space W (real or complex) contains for every n a subspace H and a linear bijection u : l_2^n -> H with |xi| <= ||u xi|| <= 2|xi|.

(S5) Ramsey. If [N]^L is divided into finitely many classes, there is an infinite subset N' of N such that [N']^L lies in one class.

(S6) Liapounoff. Let u_1,...,u_m in L_1[0,1] be real and let f be real, measurable, |f| <= 1. Then there is a measurable r : [0,1] -> {-1,1} with int r u_i = int f u_i for all i.
Proof (Lindenstrauss). The set of the real g in L_oo with |g| <= 1 and int g u_i = int f u_i (all i) is convex, weak*-compact and not empty, so it has an extreme point r. If |r| <= 1-c on a set A of positive measure, c > 0, then the infinite-dimensional real space L_oo(A) contains g != 0 with |g| <= c and int g u_i = 0 for all i; then r+g and r-g are in the set, a contradiction. So |r| = 1 a.e.

(S7) Multipliers. Let w_1,...,w_k be vectors with ||sum_{r in M} w_r|| <= C for all M subset {1,...,k}. If 0 <= c_r <= c for all r, then ||sum c_r w_r|| <= cC. If the c_r are real and |c_r| <= c, then ||sum c_r w_r|| <= 2cC.
Proof. If c_r >= 0, then sum c_r w_r = int_0^c (sum_{r: c_r > t} w_r) dt. In general c_r = c_r^+ - c_r^-.

## 2. Could Statement 1 be false? (heuristics; not used in the proof)

The known spaces without local basis structure use finite-dimensional spaces B with "few operators" such that B +_2 l_2^M has a large basis constant for every M. The obstruction: let P be a basis projection of E = F + W. Its (F,F)-entry is P_11 = lambda I + (small), and lambda moves from 0 to 1 in small steps along the chain of basis projections. P^2 = P gives P_12 P_21 = lambda(1-lambda) I + (small). So for lambda near 1/2 the identity of F factors, up to something small, through W. If W is a Hilbert space and F is far from Hilbert space, this is impossible.

But an F of fixed dimension n that lies far out has, by compactness of BM_n, 2-isomorphic copies arbitrarily far out. So W may contain many copies of F, and the obstruction disappears. It also says what E should look like: W contains copies of F, which carry the middle of the chain, and at the end the blocks should be Hilbertian, because only there the coordinate projections of F are harmless. Dvoretzky gives Hilbertian blocks, and "copy of F + theta * (Hilbertian copy)" gives norms equivalent to max(||x||, theta|x|). If these norms change slowly along a Haar tree (factor 2^{1/4} per level, against the factor 2^{1/2} of the Haar functions), then the errors form geometric series. In a general X there are no upper estimates for sums along a branch of the tree; this is repaired by Ramsey's theorem: differences of a spreading sequence are unconditional, and spreading makes the shift along a branch bounded. This becomes a proof. So Statement 1 is TRUE.

## 3. Proof of Statement 1

**Theorem 1.** Statement 1 holds with K = 530. Moreover one can take dim E < 2n^5 (n >= 2), and there is a projection of E onto F of norm <= 2.

### 3.1 The choice of V (depends only on X, n, Z)

For finite-codimensional W let D(W) subset BM_n be the closure of the set of all n-dimensional subspaces of W. D(W') subset D(W) if W' subset W. Let D be the intersection of all D(W), W finite-codimensional in X. The set

O = { B in BM_n : d(B,C) < sqrt2 for some C in D }

is open and contains D. So the compact sets D(W) \ O have empty intersection, and already finitely many of them, for W_1,...,W_p say, have empty intersection. For W_0 = W_1 cap ... cap W_p we get D(W_0) subset D(W_1) cap ... cap D(W_p) subset O. Put

V = W_0 cap Z.

V is a subspace of Z of finite codimension in X.

(3.1) *Let F be an n-dimensional subspace of V and W a finite-codimensional subspace of X. Then there is a linear map A : F -> V cap W with ||x|| <= ||Ax|| <= 2||x|| for all x in F.*

Proof. F is in D(W_0) subset O, so d(F,C) < sqrt2 for some C in D. Since V cap W is finite-codimensional, C is in D(V cap W), so there is an n-dimensional subspace F' of V cap W with d(C,F') < sqrt2. Then d(F,F') < 2. Take an isomorphism A : F -> F' with ||A|| ||A^{-1}|| < 2, scaled such that ||A^{-1}|| = 1.

### 3.2 Far out copies of F and of l_2^n

From now on F is a fixed n-dimensional subspace of V. If n = 1 take E = F. Let n >= 2. Let a_1,...,a_n be an Auerbach basis of F and |sum t_i a_i| = (sum |t_i|^2)^{1/2}. Since max |t_i| <= ||sum t_i a_i|| <= sum |t_i|,

(3.2) n^{-1/2}|x| <= ||x|| <= n^{1/2}|x| for x in F.

For 0 <= i <= n let P_i(sum_j t_j a_j) = sum_{j<=i} t_j a_j. Then |P_i x| <= |x|. (This is the only property of P_i that will be used.)

We choose linear maps A_1, B_1, A_2, B_2, ... : F -> V, one after the other in this order, such that

(3.3) ||x|| <= ||A_k x|| <= 2||x|| and |x| <= ||B_k x|| <= 2|x| for x in F,

(3.4) if g_0 in F, g_{2k-1} in A_k(F), g_{2k} in B_k(F), then ||g_0+...+g_s|| <= 2||g_0+...+g_t|| for all s <= t.

Put G_0 = F, G_{2k-1} = A_k(F), G_{2k} = B_k(F). When G_0,...,G_s are chosen, (S3) gives a finite-codimensional W with ||g|| <= (1+2^{-s-2})||g+w|| for g in G_0+...+G_s, w in W. The next map is chosen with values in V cap W: a map A_k by (3.1), a map B_k by (S4) in the infinite-dimensional space V cap W, composed with an isometry of (F,|.|) onto l_2^n. Since the product of the numbers 1+2^{-s-2}, s >= 0, is <= exp(1/2) < 2, iteration gives (3.4).

(3.4) implies ||g_0|| <= 2||g_0+...+g_t|| and ||g_s|| <= 4||g_0+...+g_t|| for s <= t. (3.3) and (3.4) remain true if we pass to a subsequence of the sequence of pairs (A_k,B_k).

### 3.3 Spreading and unconditional copies

**Lemma 1.** Let q be a natural number. There are linear maps A'_j, B'_j : F -> V (1 <= j <= q) such that for all x_0, x_j, y_j in F, with v = x_0 + sum_{j<=q} (A'_j x_j + B'_j y_j):

(a) ||A'_j x|| <= 4||x|| and ||B'_j x|| <= 4|x| for x in F;

(b) ||x_0|| <= 2||v||, ||x_j|| <= 4||v||, |y_j| <= 4||v|| for all j;

(c) ||sum_{j in M} A'_j x_j + sum_{j in M'} B'_j y_j|| <= 5||v|| for all M, M' subset {1,...,q};

(d) if j_1 < ... < j_k and i_1 < ... < i_k are in {1,...,q} and z_1,...,z_k are in F, then ||sum_l A'_{j_l} z_l|| <= 2||sum_l A'_{i_l} z_l|| and ||sum_l B'_{j_l} z_l|| <= 2||sum_l B'_{i_l} z_l||.

(The constants 4, 2, 4, 5, 2 do not depend on q, n, F, X.)

Proof. Let L = 4q. For k in [N]^L and w = (x_0,(x_i)_{i<=L},(y_i)_{i<=L}) in F^{1+2L} let

nu_k(w) = ||x_0 + sum_{i<=L} (A_{k_i} x_i + B_{k_i} y_i)||, nu(w) = ||x_0|| + sum_{i<=L} (||x_i|| + |y_i|).

By (3.3) and (3.4), c nu <= nu_k <= 2 nu for all k, where c = 1/(4(1+2L)).

Finitely many classes. The nu-unit sphere of F^{1+2L} is compact; let w_1,...,w_p be a finite c/8-net of it (with respect to nu). Divide [c,2] into finitely many intervals of length <= c/4. Put k and k' into the same class if for each i <= p the numbers nu_k(w_i) and nu_{k'}(w_i) are in the same interval. If k, k' are in the same class, nu(w) = 1 and nu(w-w_i) <= c/8, then
nu_k(w) <= nu_k(w_i) + c/4 <= nu_{k'}(w_i) + c/2 <= nu_{k'}(w) + 3c/4 <= 2 nu_{k'}(w), since nu_{k'}(w) >= c.

By Ramsey's theorem, after passing to a subsequence of the pairs (A_k,B_k) we may assume

(3.5) nu_k(w) <= 2 nu_{k'}(w) for all k, k' in [N]^L and w in F^{1+2L}.

In words: the norm of x_0 + sum_i (A_{k_i} x_i + B_{k_i} y_i) changes at most by the factor 2 if k_1 < ... < k_L are replaced by other indices k'_1 < ... < k'_L and the vectors are kept. The same holds for fewer than L indices (add larger indices with zero vectors).

Let R = 32q, b_j = (2j-2)(R+1)+1, b'_j = (2j-1)(R+1)+1 for 1 <= j <= q. So b_1 < b'_1 < b_2 < b'_2 < ... < b_q < b'_q with gaps R+1. Put

A'_j = A_{b_j} - A_{b_j+1}, B'_j = B_{b'_j} - B_{b'_j+1}.

(a) follows from (3.3).

(b) In the decomposition of (3.4) the component of v in F is x_0, the component in A_{b_j}(F) is A_{b_j} x_j, the component in B_{b'_j}(F) is B_{b'_j} y_j. So ||x_0|| <= 2||v||, ||x_j|| <= ||A_{b_j} x_j|| <= 4||v||, |y_j| <= ||B_{b'_j} y_j|| <= 4||v||.

(c) For 0 <= s < R let v_s be the vector which we get from v if we replace A'_j by A_{b_j+s} - A_{b_j+s+1} for each j not in M, and B'_j by B_{b'_j+s} - B_{b'_j+s+1} for each j not in M'. Because s+1 <= R, the 4q indices that occur in v_s are in the same order as the corresponding indices in v, and the vectors are the same. By (3.5) ||v_s|| <= 2||v||. The sums over s telescope for j not in M, j not in M':

(1/R) sum_{0<=s<R} v_s = x_0 + sum_{j in M} A'_j x_j + sum_{j in M'} B'_j y_j + (1/R) e,

e = sum_{j not in M} (A_{b_j} - A_{b_j+R}) x_j + sum_{j not in M'} (B_{b'_j} - B_{b'_j+R}) y_j.

By (3.3) and (b), ||e|| <= sum_j 4||x_j|| + sum_j 4|y_j| <= 32q||v|| = R||v||. Hence ||x_0 + sum_{j in M} A'_j x_j + sum_{j in M'} B'_j y_j|| <= 2||v|| + ||v|| = 3||v||. With ||x_0|| <= 2||v|| we get (c).

(d) sum_l A'_{j_l} z_l = sum_l (A_{b_{j_l}} z_l - A_{b_{j_l}+1} z_l) has 2k <= L indices in increasing order with the vectors z_1, -z_1, z_2, -z_2, ...; for i_l we have other increasing indices and the same vectors. So (d) for A' follows from (3.5) (for at most L indices). The same for B'. QED

----- end of part 1; continued in part 2 (3.4 - 3.6) -----

BLIND REPORT, PART 2 of 3 (BLIND.md Sections 3.4 - 3.6: end of the proof of Statement 1).

----- BLIND.md, continued -----

### 3.4 The space E and its basis

Let S be the smallest integer with 2^{S/4} >= n. Since n >= 2: S >= 4, and 2^S < 2n^4. For 0 <= r <= S let Delta_r be the set of the 2^r dyadic intervals [m2^{-r},(m+1)2^{-r}), 0 <= m < 2^r. Let Delta = Delta_0 u ... u Delta_{S-1}; it has q := 2^S - 1 elements. The intervals in Delta_S are called atoms. For I in Delta_r, r < S, write r(I) = r, and let h_I = 1 on the left half of I, h_I = -1 on the right half of I, h_I = 0 elsewhere.

Enumerate Delta as I_1,...,I_q level by level: |I_1| >= |I_2| >= ... >= |I_q|. Take the maps of Lemma 1 for this q, and write A_I = A'_j, B_I = B'_j for I = I_j. (The maps A_k, B_k, k in N, are not used any more.) Put

theta_r = n^{-1/2} 2^{r/4}.

Let Sigma be the space of all functions f : [0,1) -> F that are constant on each atom. The scalar functions that are constant on atoms have the orthogonal basis 1, h_I (I in Delta), and int h_I^2 = |I| = 2^{-r(I)}. Hence with

z = int f, x_I = 2^{r(I)/2} int f h_I (I in Delta)

we have

(3.6) f = z + sum_{I in Delta} 2^{r(I)/2} h_I x_I,

and f -> (z,(x_I)) is a linear bijection of Sigma onto F^{1+q}. Define

(3.7) Phi(f) = z + sum_{I in Delta} ( A_I x_I + B_I(theta_{r(I)} x_I) ), E = Phi(Sigma).

F and all A_I(F), B_I(F) are contained in V, so E is a subspace of V. By Lemma 1(b) Phi is injective, so dim E = n 2^S < 2n^5. If f is constant, f = x in F, then all x_I are 0 and Phi(f) = x. So F is contained in E, and Phi(f) -> int f is a projection of E onto F; its norm is <= 2 by Lemma 1(b).

Let J_l = [l2^{-S},(l+1)2^{-S}), 0 <= l < 2^S. The vectors

e_{l,i} = Phi(1_{J_l} a_i), 0 <= l < 2^S, 1 <= i <= n,

in lexicographic order (l first, then i) are a basis of E. We show that its basis constant is at most 530.

A vector of E is Phi(f) with f in Sigma, and its partial sum up to e_{l,i} is Phi(g), where, with J = J_l and a = l2^{-S} (the left endpoint of J),

(3.8) g = f on [0,a), g = P_i f(J) on J, g = 0 on [a+2^{-S},1).

(f(J) is the value of f on J.) We fix f with ||Phi(f)|| = 1 and l, i, and we have to show that ||Phi(g)|| <= 530.

### 3.5 The Haar coefficients of g

Let z~ = int g and x~_I = 2^{r(I)/2} int g h_I. Let I^0, I^1, ..., I^{S-1} be the intervals of Delta that contain J, with I^r in Delta_r; they are decreasing: I^{r+1} subset I^r. Write v_r = x_{I^r}. An interval I in Delta is longer than J; so if it does not contain J, it is disjoint from J, and it is either on the left of J (I subset [0,a)) or on the right of J (I subset [a+2^{-S},1)).

* I on the left of J: x~_I = x_I. I on the right of J: x~_I = 0.

* I = I^r. Let eps_r in {1,-1} be the value of h_{I^r} on J, and beta_r = int_0^a h_{I^r}. Since h_{I^r} is first 1 and then -1 on halves of length 2^{-r-1}, 0 <= beta_r <= 2^{-r-1}. To compute int_0^a f h_{I^r} we insert (3.6):
 - z contributes beta_r z.
 - If I in Delta does not contain J, then int_0^a h_I h_{I^r} = 0. Indeed, if I and I^r are not disjoint, then I is strictly contained in I^r (I does not contain I^r because I^r contains J), so h_{I^r} is constant on I; and I is on the left or on the right of J, so int_0^a h_I = 0.
 - If s < r: h_{I^s} = eps_s on I^r, so int_0^a h_{I^s} h_{I^r} = eps_s beta_r.
 - If s = r: int_0^a h_{I^r}^2 = |I^r cap [0,a)|, a number in [0,2^{-r}].
 - If s > r: h_{I^r} = eps_r on I^s, so int_0^a h_{I^s} h_{I^r} = eps_r beta_s.
 The atom J contributes eps_r 2^{-S} P_i f(J) to int g h_{I^r}. Together:

(3.9) x~_{I^r} = 2^{r/2} beta_r z + sum_{s=0}^{S-1} gamma_{r,s} v_s + eps_r 2^{r/2-S} P_i f(J),

where gamma_{r,s} = 2^{(r+s)/2} eps_s beta_r for s < r, gamma_{r,r} = 2^r |I^r cap [0,a)|, gamma_{r,s} = 2^{(r+s)/2} eps_r beta_s for s > r. These numbers are real and

(3.10) 0 <= gamma_{r,r} <= 1, |gamma_{r,s}| <= (1/2) 2^{-|r-s|/2} for r != s.

* In the same way (int_0^a h_I = 0 if I does not contain J)

(3.11) z~ = a z + sum_{r<S} 2^{r/2} beta_r v_r + 2^{-S} P_i f(J), f(J) = z + sum_{r<S} 2^{r/2} eps_r v_r.

### 3.6 The estimate

From Lemma 1 (b), (c), (3.2) and ||Phi(f)|| = 1 we know:

(3.12) ||z|| <= 2, |z| <= 2n^{1/2}, ||v_r|| <= 4, |v_r| <= 4/theta_r = 4n^{1/2} 2^{-r/4};

(3.13) ||sum_{r in M} A_{I^r} v_r|| <= 5 and ||sum_{r in M} B_{I^r}(theta_r v_r)|| <= 5 for all M subset {0,...,S-1};

(3.14) ||sum_{I on the left of J} ( A_I x_I + B_I(theta_{r(I)} x_I) )|| <= 5.

The value f(J). By (3.11), (3.12) and 4/(2^{1/4}-1) < 21.15,
|f(J)| <= 2n^{1/2} + 4n^{1/2} sum_{r<S} 2^{r/4} <= n^{1/2}(2 + 21.15(2^{S/4}-1)) <= 22 n^{1/2} 2^{S/4}.
With |P_i x| <= |x|, (3.2) and n <= 2^{S/4}:

(3.15) |P_i f(J)| <= 22 n^{1/2} 2^{S/4}, ||P_i f(J)|| <= n^{1/2}|P_i f(J)| <= 22 n 2^{S/4} <= 22 * 2^{S/2}.

By 3.5

Phi(g) = z~ + sum_{I on the left of J} ( A_I x_I + B_I(theta_{r(I)} x_I) ) + T_A + T_B,
T_A = sum_{r<S} A_{I^r} x~_{I^r}, T_B = sum_{r<S} B_{I^r}(theta_r x~_{I^r}).

(i) z~: By (3.11), (3.12), (3.15) and S >= 4, ||z~|| <= 2 + sum_{r>=0} 2^{-r/2-1} * 4 + 22 * 2^{-S/2} <= 2 + 2(2+sqrt2) + 5.5 < 14.4.

(ii) The sum over the I on the left of J has norm <= 5 by (3.14).

(iii) T_A: insert (3.9).

First term: sum_r 2^{r/2} beta_r ||A_{I^r} z|| <= sum_{r>=0} 2^{-r/2-1} * 4 * 2 = 4(2+sqrt2) < 13.7.

Last term: sum_{r<S} 2^{r/2-S} ||A_{I^r} P_i f(J)|| <= 4 * 22 * 2^{S/2} * 2^{-S} * sum_{r<S} 2^{r/2} <= 88(sqrt2+1) < 212.5.

Middle term: it is the sum over u = r-s, -(S-1) <= u <= S-1, of T_u = sum_{r in R_u} gamma_{r,r-u} A_{I^r} v_{r-u}, R_u = {r : 0 <= r < S, 0 <= r-u < S}. For u = 0, ||T_0|| <= 5 by (3.13), (3.10), (S7). Let u != 0 and M subset R_u. In the enumeration of Delta the indices of I^0, I^1,..., I^{S-1} are increasing. So for r in M in increasing order, both the indices of I^r and the indices of I^{r-u} are increasing, and Lemma 1(d) and (3.13) give

(3.16) ||sum_{r in M} A_{I^r} v_{r-u}|| <= 2||sum_{r in M} A_{I^{r-u}} v_{r-u}|| <= 10.

By (S7) and (3.10), ||T_u|| <= 2 * (1/2) 2^{-|u|/2} * 10 = 10 * 2^{-|u|/2}. The sum over all u != 0 is <= 20(sqrt2+1) < 48.3. So the middle term has norm < 53.3.

Together ||T_A|| < 13.7 + 212.5 + 53.3 = 279.5.

(iv) T_B: insert (3.9).

First term: sum_r 2^{r/2} beta_r theta_r ||B_{I^r} z|| <= sum_{r>=0} 2^{-r/2-1} * n^{-1/2} 2^{r/4} * 4 * 2n^{1/2} = 4 sum_{r>=0} 2^{-r/4} < 25.2.

Last term: sum_{r<S} 2^{r/2-S} theta_r ||B_{I^r} P_i f(J)|| <= 2^{-S} * n^{-1/2} * 4 * 22 n^{1/2} 2^{S/4} * sum_{r<S} 2^{3r/4} <= 88/(2^{3/4}-1) < 129.1.

Middle term: Let u != 0 and M subset R_u. Since theta_r = 2^{u/4} theta_{r-u}, Lemma 1(d) and (3.13) give

||sum_{r in M} B_{I^r}(theta_r v_{r-u})|| = 2^{u/4} ||sum_{r in M} B_{I^r}(theta_{r-u} v_{r-u})|| <= 2^{u/4} * 2 ||sum_{r in M} B_{I^{r-u}}(theta_{r-u} v_{r-u})|| <= 10 * 2^{u/4}.

By (S7) and (3.10) the part with r-s = u has norm <= 10 * 2^{u/4-|u|/2}; this is 10 * 2^{-u/4} for u > 0 and 10 * 2^{-3|u|/4} for u < 0. The part with u = 0 has norm <= 5. The sum is <= 5 + 10/(2^{1/4}-1) + 10/(2^{3/4}-1) < 5 + 52.9 + 14.7 = 72.6.

Together ||T_B|| < 25.2 + 129.1 + 72.6 = 226.9.

Sum of (i)-(iv): ||Phi(g)|| < 14.4 + 5 + 279.5 + 226.9 = 525.8 < 530. This proves Theorem 1 and Statement 1. QED

Remark (not needed). 530 is not optimal. If the constants 2 in 3.1-3.3 are replaced by constants close to 1 and S is taken larger, the same computation gives a K below 100.

----- end of part 2; continued in part 3 (Sections 4, 5, 6) -----

BLIND REPORT, PART 3 of 3 (BLIND.md Sections 4 - 6: proof of Statement 2, referee check, verdicts).

VERDICT Statement 1: RECONSTRUCTED (true, K = 530). VERDICT Statement 2: RECONSTRUCTED (true).

----- BLIND.md, continued -----

## 4. Proof of Statement 2

Let X fail the CCP. Then dim X = oo, because bounded operators into finite-dimensional spaces are completely continuous. Let T : L_1[0,1] -> X be bounded and not completely continuous; by scaling ||T|| <= 1.

### 4.1 Bounded real functions

*There are delta in (0,1] and real measurable f_1, f_2, ... with |f_j| <= 1, f_j -> 0 weakly in L_1[0,1] and ||T f_j|| >= delta for all j.*

Proof. There is a sequence g_j -> g weakly in L_1 such that (T g_j) does not converge in norm; in particular it does not converge to Tg in norm. Pass to a subsequence and replace g_j by g_j - g: we may assume g_j -> 0 weakly and inf_j ||T g_j|| > 0. For complex scalars Re g_j -> 0 and Im g_j -> 0 weakly and ||T(Re g_j)|| + ||T(Im g_j)|| >= ||T g_j||; so, after passing to a subsequence, we may assume that all g_j are real. Let ||T g_j|| >= 4d > 0 for all j. Weakly convergent sequences in L_1 are uniformly integrable (Dunford-Pettis), so there is a number c >= 1 such that the functions g''_j = g_j 1_{|g_j|>c} satisfy ||g''_j||_1 <= d for all j. Let g'_j = g_j - g''_j, so |g'_j| <= c. Since L_1 is separable, we may pass to a subsequence such that g'_j -> g' weak* in L_oo = (L_1)*; g' is real and |g'| <= c. Then g'_j -> g' also weakly in L_1, so g''_j -> -g' weakly in L_1 and ||g'||_1 <= d. Put f_j = (g'_j - g')/(2c). Then |f_j| <= 1, f_j -> 0 weakly in L_1, and ||T f_j|| >= (4d - d - d)/(2c) = d/c =: delta. Since ||T f_j|| <= ||f_j||_1 <= 1, delta <= 1.

### 4.2 One splitting

**Lemma 2.** Let Pi be a finite partition of [0,1] into measurable sets of positive measure, and W a finite-codimensional subspace of X. There is a measurable r : [0,1] -> {-1,1} such that

int_A r = 0 and T(1_A r) in W for all A in Pi, and ||T r|| >= delta/2.

Proof. W is the intersection of the kernels of finitely many x_1*,...,x_p* in X*. Let phi_i = T* x_i* in L_oo[0,1], so x_i*(T h) = int h phi_i for h in L_1. Let G be the real linear span in L_oo of the functions 1_A, 1_A Re phi_i, 1_A Im phi_i (A in Pi, i <= p). G is finite-dimensional; let u_1,...,u_m in G be an orthonormal basis of G for the inner product of L_2. Since f_j -> 0 weakly in L_1 and u_i in L_oo, int f_j u_i -> 0 for j -> oo. So we can fix j such that f' = f_j - sum_i (int f_j u_i) u_i satisfies ||f_j - f'||_oo <= delta/4. Put f = f'/(1+delta/4). Then f is real, |f| <= 1, int f u = 0 for all u in G, and ||T f|| >= (delta - delta/4)/(1+delta/4) >= (3/5) delta > delta/2. Take x* in X* with ||x*|| = 1 and x*(T f) = ||T f||, and let psi = T* x*. By (S6) there is a measurable r : [0,1] -> {-1,1} with int r u_i = int f u_i = 0 for i <= m, and int r Re psi = int f Re psi. So int r u = 0 for all u in G. Hence int_A r = 0 and x_i*(T(1_A r)) = int r 1_A phi_i = 0 for all i, i.e. T(1_A r) in W, for all A in Pi. Finally ||T r|| >= Re x*(T r) = int r Re psi = int f Re psi = Re x*(T f) = ||T f|| > delta/2. QED

### 4.3 The construction

Let K be the constant of Statement 1. Let Pi_0 = {[0,1]} and E_0 = span{T(1)} (dimension 0 or 1). For k = 1,2,... suppose that finite-dimensional subspaces E_0,...,E_{k-1} of X and a partition Pi_{k-1} of [0,1] into 2^{k-1} sets of measure 2^{-(k-1)} are given. We choose in this order:

1. Z_k: finite-codimensional in X with ||e|| <= (1+4^{-k})||e+z|| for all e in E_0+...+E_{k-1}, z in Z_k (by (S3)).
2. V_k: the space given by Statement 1 for the number n = 2^{k-1} and Z = Z_k. So V_k subset Z_k.
3. r_k: the function given by Lemma 2 for Pi = Pi_{k-1} and W = V_k.
4. Pi_k: the sets A cap {r_k = 1} and A cap {r_k = -1}, A in Pi_{k-1}. Since int_A r_k = 0, these are 2^k sets of measure 2^{-k}.
5. F_k: a subspace of V_k of dimension exactly 2^{k-1} which contains the (at most 2^{k-1} linearly independent) vectors T(1_A r_k), A in Pi_{k-1}. It exists because these vectors are in V_k and dim V_k = oo.
6. E_k: a finite-dimensional space with F_k subset E_k subset V_k that has a basis with basis constant <= K (Statement 1).

Note that V_k is fixed before r_k and F_k are known. This is the reason why Statement 1 is needed with a V that does not depend on F.

### 4.4 Y and its basis

Let Y be the closed linear span of the union of all E_k, k >= 0. For e_i in E_i and k <= m we get from 1., since E_{i} subset V_i subset Z_i,

(4.1) ||e_0+...+e_k|| <= (product of 1+4^{-i}, i >= 1) * ||e_0+...+e_m|| <= e^{1/3} ||e_0+...+e_m|| <= 2||e_0+...+e_m||,

hence also ||e_k|| <= 4||e_0+...+e_m||. Write the chosen bases of E_0, E_1, E_2, ... one after the other (for E_0: the vector T(1), or nothing if T(1) = 0). This is an infinite sequence (b_i) of nonzero vectors whose linear span is dense in Y. Let y = e_0+...+e_m be a finite linear combination of the b_i, and let y' be a partial sum of it that ends in the block E_k. Then y' = e_0+...+e_{k-1} + (a partial sum of e_k), so ||y'|| <= 2||y|| + K * 4||y|| = (4K+2)||y||. By the usual criterion (b_i) is a Schauder basis of Y, with basis constant <= 4K+2.

### 4.5 Y fails the CCP

Let rho_k be the k-th Rademacher function. The dyadic intervals of length 2^{-k} are (up to endpoints) the sets {rho_1 = s_1,...,rho_k = s_k}, s in {-1,1}^k; the sets of Pi_k are the sets {r_1 = s_1,...,r_k = s_k}. All these sets have measure 2^{-k}. Hence

j(1_{rho_1 = s_1,...,rho_k = s_k}) = 1_{r_1 = s_1,...,r_k = s_k} (k >= 0, s in {-1,1}^k)

defines (consistently for different k) a linear map j from the dyadic step functions into L_1[0,1] that is isometric for the L_1-norm. It extends to an isometric embedding j : L_1[0,1] -> L_1[0,1], and j(rho_k) = r_k. Let T' = Tj : L_1[0,1] -> X. It is bounded.

T' has values in Y: the functions 1 and 1_I rho_k (k >= 1, I dyadic of length 2^{-(k-1)}) are, up to signs and factors, the Haar functions, so their linear span is dense in L_1[0,1]. T'(1) = T(1) in E_0. If I corresponds to A in Pi_{k-1}, then T'(1_I rho_k) = T(1_A r_k) in F_k subset E_k. As Y is closed, T'(L_1[0,1]) subset Y.

T' : L_1[0,1] -> Y is not completely continuous: rho_k -> 0 weakly in L_1[0,1] (for phi in L_oo subset L_2, int phi rho_k -> 0 by Bessel's inequality), but ||T'(rho_k)|| = ||T(r_k)|| >= delta/2 for all k; a norm limit of T'(rho_k) would have to be the weak limit 0. So Y is a subspace of X with a Schauder basis, and Y does not have the CCP. QED

## 5. Rereading as a hostile referee

1. Order of the choices in Statement 1. V is fixed by X, n, Z (3.1). Then F is given. Then: Auerbach basis and |.|; S and q = 2^S-1 (depend on n only); L = 4q, R = 32q; the infinite sequence (A_k,B_k) in V; the Ramsey subsequence; the differences A'_j, B'_j; E. Nothing chosen later is used earlier.

2. Constants that must not depend on n. n enters only through |.| (distance <= n between the norms ||.|| and n^{-1/2}|.|), theta_0 = n^{-1/2} and 2^{S/4} >= n. In 3.6 it cancels at three places: |z| <= 2n^{1/2} against theta_0; |f(J)| <= 22 n^{1/2} 2^{S/4} against theta_r in T_B; ||P_i f(J)|| <= 22 n 2^{S/4} <= 22 * 2^{S/2} in T_A. The depth S and the number q of nodes enter only in geometric series. The constants of Lemma 1 do not depend on q; only R and L do.

3. Is a sum over the levels of a branch hidden somewhere (this would give a factor S ~ log n)? The dangerous term is the middle term: single terms A_{I^r} v_s do not decrease in r. It is not estimated term by term but diagonal by diagonal (u = r-s), and each diagonal is estimated by 10 * 2^{-|u|/2} with Lemma 1 (c), (d). This is the only place where unconditionality and spreading are needed, and the reason for Ramsey's theorem.

4. The original F is not one of the spread copies; it is the zeroth space of the decomposition (3.4). Lemma 1 is stated and proved "over F" (x_0 is present in nu_k), so ||x_0 + ...|| is controlled.

5. Lemma 1(d) needs the same order of the indices on both sides: this is why Delta is enumerated level by level (not by position in [0,1]). A left-to-right order would be reversed on parts of a branch, and spreading would not give (3.16).

6. "The intervals on the left of J" are in general not an initial segment of the enumeration. This does not matter by Lemma 1(c) (arbitrary subsets M, M').

7. Compactness. D(W) is a closure, so C in D is only approximated by subspaces of V cap W; this is covered by the strict inequality < sqrt2. The compactness of BM_n is used once and only for a fixed n; V depends on n.

8. Does E lie in V? All maps A_k, B_k are chosen with values in V (in V cap W), F is in V, and E is the sum of images. Yes. In Statement 2 this gives E_k subset V_k subset Z_k, which is needed for (4.1).

9. Complex scalars. h_I, beta_r, eps_r, gamma_{r,s} are real, so (S7) is needed only for real multipliers. P_i is linear over the scalar field and |P_i x| <= |x|. (S1), (S2), (S4) hold for complex spaces. In Section 4 the f_j and r_k are real functions; Liapounoff's theorem is applied to the real and imaginary parts of phi_i and to Re psi.

10. n = 1 is trivial, and in Statement 2 the first step k = 1 uses n = 1.

11. Lemma 1(b) is what makes Phi injective; so the e_{l,i} are really a basis of E, and E contains F exactly (not up to a perturbation).

12. Consistency with spaces without local basis structure: there is no conflict, since V depends on n. If X contains subspaces B_k, dim B_k -> oo, such that B_k is not contained in any finite-dimensional subspace of X with a good basis, then Theorem 1 says that B_k is not contained in the V that belongs to n = dim B_k. The compactness step 3.1 cannot be omitted: V = Z is not possible in general.

13. Statement 2: the operator must be not completely continuous after the restriction to the small sigma-algebra; this is guaranteed because r_k itself (not only some element of a tree) satisfies ||T r_k|| >= delta/2 and r_k = j(rho_k). T(1_A r_k) is exactly in V_k (no perturbation argument is needed).

Numerical sanity checks (not part of the proof): the formulas (3.9)-(3.11) were tested with random f for all cuts and S <= 7 (error 1e-16). The inequality ||Phi(g)|| <= K||Phi(f)|| was tested for F = l_1^n, n = 4,...,1024, l_p-sums (p = 1, 2, oo) instead of the abstract sums, and the normalised Hadamard matrix instead of P_i (it has |Px| = |x| but norm n^{1/2} on F): largest ratio found 3.52, no growth like n^{1/2}.

## 6. Verdicts

Statement 1: RECONSTRUCTED. It is true; complete proof in Section 3, with K = 530, dim E < 2n^5 and F 2-complemented in E.

Statement 2: RECONSTRUCTED. It is true; complete proof in Section 4, using Statement 1, Liapounoff's theorem and standard facts; the basis constant of Y is at most 4K+2.

----- end of BLIND.md -----
