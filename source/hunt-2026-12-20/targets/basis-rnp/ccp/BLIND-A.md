<!-- Blind reconstruction for the CCP statement (P003: every infinite-dimensional Banach space has local bases far out; failure of the CCP passes to a subspace with a basis).
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-ec1c17d9-4866-50b1-a66e-0d30fadbeca9) that saw only the statements and one line of hint, not our proof; last part sent 16:36 UTC, 22 December 2026,
joined here without changes by the coordinator. No human has checked this text. -->

BLIND PROOF, FINAL REPORT, part 1 of 3 (finished 16:36 UTC; no interim report needed, no open gap that I know of).

VERDICTS
Statement 1: RECONSTRUCTED (true, with the explicit constant K = 25).
Statement 2: RECONSTRUCTED (true; the basis of Y has basis constant at most 52).
Repository not opened, no web search, no git. The complete text of BLIND.md follows in parts 1-3.

==================================================
# BLIND.md — blind proofs of two statements

Statements saved word for word at Tue Dec 22 2026, 16:17:36 UTC (`date -u`). Plan of proof found and saved 16:22 UTC, complete text 16:29 UTC, reread, corrected (heuristics in Section 1, labels) and finished 16:36 UTC.
Sources used: only the statements, the one-line hint, and textbook facts (named where they are used). Repository not opened, no web search, no git.

RESULT. Both statements are true. Statement 1 holds with K = 25. In Statement 2 the basis of Y can be chosen with basis constant at most 52.

---

## 0. The statements, word for word

SETTING. Banach spaces are real or complex; "subspace" means closed linear subspace; a basis (e_i) of a finite-dimensional space E, or a Schauder basis of a Banach space, has basis constant at most K if ||sum_{i<=m} a_i e_i|| <= K ||sum_{i<=n} a_i e_i|| for all m <= n and all scalars a_i. A bounded operator T : L_1[0,1] -> X is called completely continuous if it maps weakly convergent sequences to norm convergent sequences. A Banach space X has the complete continuity property (CCP) if every bounded operator T : L_1[0,1] -> X is completely continuous.

STATEMENT 1. There is an absolute constant K with the following property. Let X be an infinite-dimensional Banach space, n a natural number, and Z a subspace of X of finite codimension. Then there is a subspace V of Z, of finite codimension in X, such that every n-dimensional subspace F of V is contained in a finite-dimensional subspace E of V that has a basis with basis constant at most K. (K does not depend on X, n, Z or F. The dimension of E may depend on everything.)

STATEMENT 2. If a Banach space X does not have the CCP, then X has a subspace Y with a Schauder basis such that Y does not have the CCP.

HINT (one line, for Statement 1): first choose V such that every n-dimensional subspace F of V is almost isometric to a subspace of every finite-codimensional subspace of X (compactness); then look for E as a space of F-valued step functions on [0,1), where the constant functions are the given copy of F, the Haar coefficients live in a spreading and unconditional sequence of further copies of F, and a small Hilbert space is added.

---

## 1. Could Statement 1 be false?

There are Banach spaces X with finite-dimensional subspaces F_j such that the best basis constant of the finite-dimensional spaces E with F_j ⊂ E ⊂ X tends to infinity. This does not contradict Statement 1 when dim F_j -> infinity: V depends on n; only K is uniform in n. A counterexample would need: for every K some (X, n, Z) such that EVERY finite-codimensional V ⊂ Z contains an n-dimensional F for which all E with F ⊂ E ⊂ V have basis constant > K (and n -> infinity with K, because E = F always has basis constant <= n).

The natural test case is X = (sum G_k)_{l_2} with "random" finite-dimensional G_k, and F ⊂ G_k such that no E with F ⊂ E ⊂ G_k has a good basis. The way out is that E need not lie in G_k: by compactness F has almost isometric copies far out in X, and many of them can be used at the same time. Model case: in L_p^N(F) (F-valued functions on N atoms of measure 1/N) with p < 2, plus a small Hilbert space, the constant functions lie in a space with a good basis, because single atoms have norm N^{-1/p}||x||, which is much smaller than the N^{-1/2} that a small Hilbert space can control. (This is a variant of the old averaging trick id_F = sum_{i<=N} sum_j (1/N) f_j^* (x) f_j.) Problems: a general X contains no l_p-sums of copies of F with p < 2 (in the test case only p = 2, which is just not enough), and the given F is a single copy, not the constant functions in such a sum. Both problems disappear if one writes a step function as mean value + Haar part, lets the mean value live in the given F and the Haar coefficients in the further copies, and gives the Haar functions of level k the weight w^k with sqrt2 < w < 2. Then spreading + unconditionality of the further copies are sufficient (1 < w < 2: multiplication by 1_[0,s) is bounded; w > sqrt2: atoms are small compared to the small Hilbert space). So there is no obstruction, and the statement is true.

---

## 2. Proof of Statement 1, with K = 25

The scalar field is R or C. Constants fixed once and for all:

    eta = 1/100,   rho = (1+eta)^2,   w = 3/2.

### Step 1. A standard lemma (Mazur)

LEMMA A. Let G be a finite-dimensional subspace of X and theta > 0. There is a finite-codimensional subspace W of X with ||g|| <= (1+theta) ||g+z|| for all g in G, z in W.

Proof. Choose t in (0,1) with 1/(1-t) <= 1+theta, a finite t-net g_1,...,g_p of the unit sphere of G, and g_i^* in X^* with ||g_i^*|| = 1 = g_i^*(g_i). Let W be the intersection of the kernels of the g_i^*. If ||g|| = 1 and ||g-g_i|| <= t, then ||g+z|| >= |g_i^*(g+z)| = |g_i^*(g)| >= 1-t. (If G = 0 take W = X.) QED

### Step 2. The choice of V (depends on X, n, Z only)

The set M_n of all n-dimensional normed spaces over the given field (up to isometry) is compact for the Banach-Mazur distance d. So M_n = B_1 ∪ ... ∪ B_p, where d(G,G') < 1+eta whenever G, G' are in the same B_i. Call i "avoidable" if there is a finite-codimensional subspace W_i of X such that no n-dimensional subspace of W_i belongs to B_i. Choose such a W_i for each avoidable i, and put

    V = Z ∩ (intersection of all W_i, i avoidable).

V is a subspace of Z of finite codimension in X.

(2.1) If F is an n-dimensional subspace of V and W is any finite-codimensional subspace of X, then there is a linear map J : F -> W ∩ V with ||x|| <= ||Jx|| <= (1+eta)||x|| for all x in F.

Proof. F belongs to some B_i. This i is not avoidable, because F lies in V, hence in W_i for each avoidable i. So the finite-codimensional subspace W ∩ V contains an n-dimensional F' in B_i. Since d(F,F') < 1+eta there is an isomorphism J of F onto F' with ||J|| ||J^{-1}|| <= 1+eta; multiply it by a positive number such that ||J^{-1}|| = 1. QED

From now on F is a fixed n-dimensional subspace of V. We have to find E.

### Step 3. Further copies of F: spreading and unconditional

LEMMA B. For every positive integer m there are linear maps D_1,...,D_m : F -> V such that for all x, x_0, x_1, ..., x_m in F:

 (D1) ||D_i x|| <= 2(1+eta)||x||  and  ||x|| <= (1+eta)||D_i x||   (1<=i<=m);
 (D2) || x_0 + sum_{i in A} D_i x_i || <= rho || x_0 + sum_{i=1}^m D_i x_i ||   for every subset A of {1,...,m};
 (D3) || sum_{s=1}^t D_{i_s} x_s || <= (1+eta) || sum_{s=1}^t D_{j_s} x_s ||   whenever 1<=t<=m and i_1<...<i_t, j_1<...<j_t are in {1,...,m}.

Note: the constants do not depend on m or n.

Proof. (a) Copies. Take eta_k > 0 with prod_{k>=1} (1+eta_k) <= 1+eta. Let J_0 : F -> V be the inclusion, J_0 x = x. By Lemma A (for G = J_0F+...+J_{k-1}F and theta = eta_k) and (2.1) we find inductively linear maps J_k : F -> V, k = 1,2,..., with ||x|| <= ||J_k x|| <= (1+eta)||x|| for x in F and ||g|| <= (1+eta_k)||g+J_k x|| for g in J_0F+...+J_{k-1}F, x in F. Consequently, for 0 <= k <= l and x_0,...,x_l in F,

 (3.1)  || sum_{i<=k} J_i x_i || <= (1+eta) || sum_{i<=l} J_i x_i ||,
 (3.2)  ||x_k|| <= ||J_k x_k|| <= 2(1+eta) || sum_{i<=l} J_i x_i ||.

(b) Ramsey. Let q = 2m. For a q-element set kappa = {k_1<...<k_q} of positive integers define on F^{q+1} the norm

    nu_kappa(y) = || y_0 + sum_{s=1}^q J_{k_s} y_s ||,   y = (y_0,...,y_q).

With |y| = max_s ||y_s||, (3.2) gives |y|/(2(1+eta)) <= nu_kappa(y) <= (1+eta)(q+1)|y|. Hence the functions log nu_kappa are uniformly bounded and uniformly Lipschitz on the compact unit sphere of (F^{q+1},|.|). By Arzela-Ascoli they are covered by finitely many sets of sup-norm diameter <= log(1+eta). By Ramsey's theorem (q-element sets of positive integers, finitely many colours) there is an infinite set M of positive integers such that all log nu_kappa with kappa ⊂ M, |kappa| = q, lie in one of these sets; by homogeneity

 (3.3)  nu_kappa(y) <= (1+eta) nu_kappa'(y)   for all y in F^{q+1} and all q-element subsets kappa, kappa' of M.

(c) Definition. Let M = {p_1<p_2<...} and D_i = J_{p_{2i-1}} - J_{p_{2i}}, 1<=i<=m. These map F into V.

(D1): the first part is clear; the second one is ||x|| <= ||J_{p_{2i-1}}x|| <= (1+eta)||J_{p_{2i-1}}x - J_{p_{2i}}x|| by (3.1).

(D3): let y = (0, x_1,-x_1, x_2,-x_2, ..., x_t,-x_t, 0,...,0) in F^{q+1}. Let kappa consist of the 2t numbers p_{2i_s-1}, p_{2i_s} (s<=t) and of 2(m-t) elements of M larger than p_{2m}; let kappa' be the same with j_s in place of i_s. Then the two norms in (D3) are nu_kappa(y) and nu_kappa'(y). Use (3.3).

(D2): fix x_0,...,x_m and A, and let u = x_0 + sum_{i=1}^m D_i x_i. Let L be a positive integer. Choose elements a(i,0)<a(i,1)<...<a(i,L) of M, 1<=i<=m, with a(i,L) < a(i+1,0). For 1<=t<=L put

    v_t = x_0 + sum_{i in A} (J_{a(i,0)} - J_{a(i,1)}) x_i + sum_{i not in A} (J_{a(i,t-1)} - J_{a(i,t)}) x_i.

By (3.3), ||v_t|| <= (1+eta)||u||. The average of v_1,...,v_L telescopes: it is

    x_0 + sum_{i in A} (J_{a(i,0)} - J_{a(i,1)}) x_i + (1/L) sum_{i not in A} (J_{a(i,0)} - J_{a(i,L)}) x_i.

Hence || x_0 + sum_{i in A} (J_{a(i,0)} - J_{a(i,1)}) x_i || <= (1+eta)||u|| + (2(1+eta)/L) sum_i ||x_i||. By (3.3) once more (put 0 in the places that belong to i not in A), || x_0 + sum_{i in A} D_i x_i || is at most (1+eta) times the left side. Altogether

    || x_0 + sum_{i in A} D_i x_i || <= (1+eta)^2 ||u|| + (2(1+eta)^2/L) sum_i ||x_i||.

Neither the D_i nor the x_i depend on L; let L -> infinity. QED

CONSEQUENCES. Let u = x_0 + sum_{i=1}^m D_i x_i. Then

 (3.4)  ||x_0|| <= rho||u||;
 (3.5)  || theta_0 x_0 + sum_{i=1}^m theta_i D_i x_i || <= 2 rho ||u||   for all real theta_0,...,theta_m in [0,1];
 (3.6)  || sum_{i=1}^m theta_i D_i x_i || <= 4 rho ||u||   for all real theta_i in [-1,1];
 (3.7)  ||x_i|| <= 2 rho (1+eta) ||u||   (1<=i<=m).

Proof. (3.4) is (D2) with A empty. (theta_1,...,theta_m) in [0,1]^m is a convex combination of indicator vectors of sets A, so (D2) gives ||x_0 + sum theta_i D_i x_i|| <= rho||u||; subtract (1-theta_0)x_0 and use (3.4): this is (3.5). For (3.6) split theta_i = theta_i^+ - theta_i^- and use (3.5) twice with theta_0 = 0. (3.7): ||x_i|| <= (1+eta)||D_i x_i|| by (D1), and ||D_i x_i|| <= 2 rho||u|| by (3.5). QED

(Only real multipliers theta_i occur; this is why complex scalars cause no loss.)

[continued in part 2: Steps 4-8]

BLIND PROOF, FINAL REPORT, part 2 of 3 (BLIND.md, Section 2, Steps 4-8: end of the proof of Statement 1).

### Step 4. F-valued step functions and the map U

Let r be a positive integer; it is chosen in Step 7 and depends on n only. Let N = 2^r, m = N-1, and take D_1,...,D_m from Lemma B for this m.

Atoms: A_i = [(i-1)/N, i/N), 1<=i<=N. S = the space of all f : [0,1) -> F that are constant on every atom.
Dyadic intervals: I = [(j-1)2^{-k}, j2^{-k}), 1<=j<=2^k, of level k = k(I) in {0,1,...,r-1}. Their number is 2^r - 1 = m. h_I = 1 on the left half of I, -1 on the right half of I, 0 outside I.
The function 1 and the h_I are an orthogonal basis of the scalar step functions, and the integral of h_I^2 is 2^{-k(I)}. So for every scalar step function phi (constant on atoms)

 (4.1)  phi = int phi + sum_I 2^{k(I)} ( int phi h_I ) h_I,

and every f in S has a unique representation

 (4.2)  f = x_0 + sum_I w^{k(I)} h_I x_I,   x_0, x_I in F   (x_0 also denotes the constant function).

Number the m dyadic intervals such that intervals of smaller level come first, and write D_I for D_i if I has number i. Define

    U : S -> V,   U f = x_0 + sum_I D_I x_I   for f as in (4.2).

U is linear, and U maps the constant function x to x in F, for all x in F.

### Step 5. Multiplication by 1_[0,s) is bounded

LEMMA C. For f in S and s = i/N, 0<=i<=N:  ||U(1_[0,s) f)|| <= 19 (1+eta)^3 ||U f||.

Proof. The cases i = 0 and i = N are trivial. Let 0<i<N. Let I_k be the dyadic interval of level k that contains s (0<=k<=r-1); so I_0 ⊃ I_1 ⊃ ... ⊃ I_{r-1}. Let e_k = h_{I_k}(s) in {1,-1}. Then h_{I_k} = e_k on I_j for all j > k, because I_{k+1} is the half of I_k that contains s. Put

    beta_k = 2^k |[0,s) ∩ I_k| ∈ [0,1),    b_k = 2^k int_{[0,s)} h_{I_k}.

If e_k = 1, then [0,s) ∩ I_k lies in the left half of I_k, so b_k = beta_k < 1/2. If e_k = -1, then b_k = 1/2 - (beta_k - 1/2) = 1 - beta_k with beta_k >= 1/2. In both cases

 (5.1)  0 <= b_k <= 1/2.

If a dyadic interval I does not contain s, then I lies in [0,s) or is disjoint from it. So

 (5.2)  1_[0,s) h_I = beta_I h_I  with beta_I in {0,1}, and int_{[0,s)} h_I = 0,   if s is not in I.

By (4.1) and (5.2)

 (5.3)  1_[0,s) = s + sum_{k<r} b_k h_{I_k}.

Now expand phi = 1_[0,s) h_{I_k} by (4.1). Its integral is 2^{-k} b_k. Coefficient of h_I for I not containing s: it is 0, because either I is disjoint from I_k, or I is strictly contained in I_k, h_{I_k} is constant on I and int_{[0,s)} h_I = 0 (I containing I_k is impossible since s is in I_k). Coefficient of h_{I_j}: for j = k it is 2^k |[0,s) ∩ I_k| = beta_k; for j > k it is 2^j int_{[0,s)} e_k h_{I_j} = e_k b_j; for j < k it is 2^j e_j int_{[0,s)} h_{I_k} = e_j 2^{j-k} b_k. So

 (5.4)  1_[0,s) h_{I_k} = 2^{-k} b_k + beta_k h_{I_k} + sum_{j<k} e_j 2^{j-k} b_k h_{I_j} + sum_{k<j<r} e_k b_j h_{I_j}.

Let f be as in (4.2), u = U f. Multiply (4.2) by 1_[0,s), insert (5.2), (5.3), (5.4), write h_{I_j} = w^{-j} (w^j h_{I_j}) and apply U:

    U(1_[0,s) f) = T_1 + T_2 + T_3 + T_4 + T_5,
    T_1 = s x_0 + sum_{I not containing s} beta_I D_I x_I + sum_{k<r} beta_k D_{I_k} x_{I_k},
    T_2 = sum_{k<r} w^{-k} b_k D_{I_k} x_0,
    T_3 = sum_{k<r} (w/2)^k b_k x_{I_k},
    T_4 = sum_{l=1}^{r-1} (w/2)^l  sum_{k=l}^{r-1} e_{k-l} b_k D_{I_{k-l}} x_{I_k}       (terms with j = k-l < k),
    T_5 = sum_{l=1}^{r-1} w^{-l}   sum_{k=0}^{r-1-l} e_k b_{k+l} D_{I_{k+l}} x_{I_k}     (terms with j = k+l > k).

T_1: ||T_1|| <= 2 rho||u|| by (3.5).
T_2: by (5.1), (D1), (3.4): ||T_2|| <= (1/2) sum_k (2/3)^k 2(1+eta) rho||u|| <= 3(1+eta) rho||u||.
T_3: by (5.1), (3.7): ||T_3|| <= (1/2) sum_k (3/4)^k 2 rho(1+eta)||u|| <= 4(1+eta) rho||u||.
T_4: fix l. The intervals I_{k-l}, k=l,...,r-1, have increasing levels, hence increasing numbers; the same is true for I_k, k=l,...,r-1. So by (D3), applied to the vectors e_{k-l} b_k x_{I_k} in F, and then by (3.6) with (5.1),

    || sum_k e_{k-l} b_k D_{I_{k-l}} x_{I_k} || <= (1+eta) || sum_k e_{k-l} b_k D_{I_k} x_{I_k} || <= (1+eta) (1/2) 4 rho||u|| = 2(1+eta) rho||u||.

  Since sum_{l>=1} (3/4)^l = 3, ||T_4|| <= 6(1+eta) rho||u||.
T_5: in the same way the inner sum has norm <= 2(1+eta) rho||u||, and sum_{l>=1} (2/3)^l = 2, so ||T_5|| <= 4(1+eta) rho||u||.

Sum: ||U(1_[0,s) f)|| <= (2+3+4+6+4)(1+eta) rho||u|| = 19(1+eta)^3||u||. QED

(This is the point where "spreading" is indispensable: an off-diagonal of the matrix (5.4) along the branch I_0 ⊃ I_1 ⊃ ... has up to r entries that do not decrease in size (b_k is about 1/3 for all k if s is about 1/3), so a triangle inequality would cost a factor r; the l-th off-diagonal is a shift by l places along the branch, composed with a bounded real multiplier.)

### Step 6. Atoms are small

LEMMA D. ||U(1_{A_i} x)|| <= 6(1+eta)(2/3)^r ||x||   for x in F, 1<=i<=N.

Proof. Let I_k be the dyadic interval of level k that contains A_i. By (4.1), 1_{A_i} = 2^{-r} + sum_{k<r} (+-)2^{k-r} h_{I_k}. So U(1_{A_i}x) = 2^{-r}x + sum_{k<r} (+-)2^{k-r} w^{-k} D_{I_k}x, and by (D1)

    ||U(1_{A_i}x)|| <= 2^{-r} ( 1 + 2(1+eta) sum_{k<r} (4/3)^k ) ||x|| = 2^{-r} ( 1 + 6(1+eta)((4/3)^r - 1) ) ||x|| <= 6(1+eta) 2^{-r}(4/3)^r ||x||. QED

### Step 7. Adding a small Hilbert space; the space E_1 with a good basis

By Auerbach's lemma (rescaled) there are f_1,...,f_n in F and f_1^*,...,f_n^* in F^* with f_i^*(f_j) = delta_ij, ||f_j|| = n^{-1/2}, ||f_j^*|| = n^{1/2}. Put |x| = (sum_j |f_j^*(x)|^2)^{1/2}. Then

 (7.1)  ||x|| <= |x| <= n||x||   (x in F),

since ||x|| <= n^{-1/2} sum_j |f_j^*(x)| <= |x| and |x|^2 <= n * n||x||^2.

Choice of the parameters (they depend on n only):

    tau = 1/(200 n),    r a positive integer so large that (2 sqrt2/3)^r <= 1/(1212 n^2),    N = 2^r,    delta = tau/(n sqrt N).

(2 sqrt2/3 = 0.9428... < 1.) Because 6(1+eta) = 6.06 and 200*6.06 = 1212, the condition on r says

 (7.2)  6(1+eta)(2/3)^r <= delta.

With this r carry out Steps 3-6. The space U(S) is finite-dimensional. By Lemma A there is a finite-codimensional W in X with

 (7.3)  ||g|| <= (1+eta)||g+z||   for g in U(S), z in W.

W ∩ V is infinite-dimensional, so by Dvoretzky's theorem (valid for real and for complex scalars) there are e_ij ∈ W ∩ V, 1<=i<=N, 1<=j<=n, with

 (7.4)  |a|_2 <= || sum_{i,j} a_ij e_ij || <= (1+eta)|a|_2   for all scalars a_ij;   |a|_2 = (sum |a_ij|^2)^{1/2}.

Define

    u_ij = U(1_{A_i} f_j) + delta e_ij ∈ V,     E_1 = span{u_ij} ⊂ V.

CLAIM. In the lexicographic order (1,1),(1,2),...,(1,n),(2,1),...,(N,n), the u_ij are a basis of E_1 with basis constant < 24.

Proof. Let a = (a_ij) be scalars, u = sum a_ij u_ij. Put f = sum a_ij 1_{A_i} f_j in S. Then u = U f + delta sum a_ij e_ij. By (7.3) and (7.4)

 (7.5)  ||U f|| <= (1+eta)||u||,    delta|a|_2 <= ||u|| + ||U f|| <= (2+eta)||u||.

In particular the u_ij are linearly independent. Let (i_0,j_0) be given and let u' be the partial sum of u over all (i,j) <= (i_0,j_0). It belongs to the coefficients a' (a'_ij = a_ij or 0) and to the step function

    f' = 1_[0,(i_0-1)/N) f + 1_{A_{i_0}} y,   y = sum_{j<=j_0} a_{i_0 j} f_j.

By (7.1), ||y|| <= |y| = (sum_{j<=j_0} |a_{i_0 j}|^2)^{1/2} <= |a|_2. By Lemma C, Lemma D and (7.2)

    ||U f'|| <= 19(1+eta)^3||U f|| + 6(1+eta)(2/3)^r||y|| <= 19(1+eta)^3||U f|| + delta|a|_2.

With (7.4) and (7.5)

    ||u'|| <= ||U f'|| + (1+eta) delta|a|_2 <= 19(1+eta)^3||U f|| + (2+eta) delta|a|_2 <= ( 19(1+eta)^4 + (2+eta)^2 )||u||.

For eta = 1/100: 19*1.0406041 < 19.772 and 2.01^2 = 4.0401; the sum is < 23.82 < 24. QED

(The bad partial sum projections of F, whose norms can only be estimated by something like sqrt n or n, act on one atom at a time; there U is so small that the Hilbert norm with the factor delta dominates. On the other hand delta sqrt N n = tau is small, so that the Hilbert space is hardly seen by the constant functions. This is possible because (2/3)^r << 2^{-r/2}.)

### Step 8. Moving the constant functions back to F

For x in F the constant function x is sum_{i,j} f_j^*(x) 1_{A_i} f_j. Hence E_1 contains

    R x := sum_{i,j} f_j^*(x) u_ij = U(x) + delta sum_{i,j} f_j^*(x) e_ij = x + delta sum_{i,j} f_j^*(x) e_ij.

R : F -> E_1 is linear, and by (7.4), (7.1): ||Rx - x|| <= delta(1+eta) (N|x|^2)^{1/2} <= delta(1+eta) sqrt N n||x|| = (1+eta) tau||x||.

Let P : X -> F be a projection with ||P|| <= n (extend the f_j^* by Hahn-Banach; P x = sum_j f_j^*(x) f_j). Define

    S_0 = I + (R - id_F) P : X -> X,     sigma := (1+eta) tau n = 1.01/200 = 0.00505,     so ||S_0 - I|| <= sigma.

R - id_F has values in V (E_1 and F lie in V). So S_0 maps V into V, and the restriction S_0|V : V -> V differs from the identity of V by an operator of norm <= sigma < 1. Hence S_0|V is an isomorphism of V ONTO V, with ||S_0|V|| <= 1+sigma and ||(S_0|V)^{-1}|| <= 1/(1-sigma). Put

    E = (S_0|V)^{-1}(E_1) ⊂ V.

For x in F: S_0 x = x + (Rx - x) = Rx ∈ E_1. So F is contained in E. The vectors (S_0|V)^{-1}u_ij are a basis of E with basis constant at most

    ((1+sigma)/(1-sigma)) * 23.82 < 1.0102 * 23.82 < 24.1 < 25 = K.

This proves Statement 1. QED

### Order of the choices (Statement 1)

eta, rho, w absolute -> V from (X,n,Z) -> F ⊂ V given -> tau, r, N, delta from n only -> m = N-1 -> J_k (k=0,1,2,...), M, D_1..D_m from F, V, m -> U -> W from U(S) -> e_ij in W ∩ V -> E_1 -> S_0 -> E. All estimates that enter K contain only eta, rho, w.

By-products (not needed): dim E = n 2^{r(n)} depends on n only (polynomially); the theorem holds with "dimension <= n" in place of "= n" (enlarge F inside V).

[continued in part 3: Statement 2, referee section, verdicts]

BLIND PROOF, FINAL REPORT, part 3 of 3 (BLIND.md, Sections 3-5: Statement 2, referee section, verdicts).

---

## 3. Proof of Statement 2

mu = Lebesgue measure on [0,1]; L_1 = L_1[0,1], L_infty = L_infty[0,1]. Let T : L_1 -> X be bounded and not completely continuous.

### Step 1. A weak*-null sequence in the ball of L_infty

(B1) There are delta > 0 and REAL-valued g_i in L_infty with ||g_i||_infty <= 1, int g_i phi -> 0 for every phi in L_1, and ||T g_i|| >= delta for all i.

Proof. There is a sequence phi_i -> phi weakly in L_1 such that (T phi_i) is not norm convergent. In particular ||T(phi_i - phi)|| does not tend to 0. Replace phi_i by phi_i - phi and pass to a subsequence: phi_i -> 0 weakly, ||T phi_i|| >= d > 0 for all i. Let t = ||T|| > 0. A weakly convergent sequence in L_1 is uniformly integrable (Dunford-Pettis), so there is c > 0 with int_{|phi_i|>c} |phi_i| <= d/(4t) for all i. Let psi_i = phi_i 1_{|phi_i|<=c}. Then ||T psi_i|| >= 3d/4. Pass to a subsequence with psi_i -> psi weak* in L_infty, ||psi||_infty <= c. Then psi_i - phi_i -> psi weakly in L_1, so ||psi||_1 <= liminf ||psi_i - phi_i||_1 <= d/(4t) and ||T psi|| <= d/4. So gamma_i = (psi_i - psi)/(2c) satisfies ||gamma_i||_infty <= 1, gamma_i -> 0 weak*, ||T gamma_i|| >= d/(4c). If the scalars are complex, then for each i one of ||T Re gamma_i||, ||T Im gamma_i|| is >= d/(8c); pass to a subsequence for which it is always the real part or always the imaginary part. These parts are also weak*-null. Take delta = d/(8c). QED

### Step 2. Exact conditions with +-1-valued functions (Liapounoff)

(B2) For every finite set Phi ⊂ L_1 there is a measurable v : [0,1] -> {-1,1} with int v phi = 0 for all phi in Phi and ||T v|| >= delta/2.

Proof. We may replace the functions in Phi by their real and imaginary parts and then by a basis of their real linear span; so Phi = {phi_1,...,phi_p} consists of real functions that are linearly independent in L_1. There are real psi_1,...,psi_p in L_infty with int psi_i phi_j = delta_ij (the map L_infty -> R^p, psi -> (int psi phi_j)_j is onto, otherwise a nontrivial linear combination of the phi_j would be annihilated by L_infty). Let g_i' = g_i - sum_j (int g_i phi_j) psi_j. Then int g_i' phi_j = 0 for all j, and ||g_i - g_i'||_infty -> 0. So for a large i: ||g_i'||_infty <= 4/3 and ||T g_i'|| >= (2/3) delta. Put g = (3/4)g_i': real-valued, |g| <= 1, int g phi_j = 0 for all j, ||T g|| >= delta/2. Take x^* in X^* with ||x^*|| = 1 and x^*(T g) = ||T g||, and let phi^* = T^*x^* in L_infty, so that x^*(T h) = int h phi^* for h in L_1. By Liapounoff's theorem (for the nonatomic vector measure with the densities phi_1,...,phi_p, Re phi^*, Im phi^*) there is a measurable v with values in {-1,1} such that int v phi_j = int g phi_j = 0 for all j and int v phi^* = int g phi^*. [The set of vectors (int_B phi_1,...) over measurable B is convex and compact and equals the set of the vectors (int gamma phi_1,...), 0<=gamma<=1; use gamma = (1+g)/2 and v = 2*1_B - 1.] Then ||T v|| >= |x^*(T v)| = |x^*(T g)| = ||T g|| >= delta/2. QED

### Step 3. The inductive construction

Let K be the constant of Statement 1. Let eta_k > 0 with prod_{k>=1} (1+eta_k) <= 1+eps_0, eps_0 = 1/100. Let E_0 be the span of the vector T(1) (dimension 0 or 1).
(X is infinite-dimensional, since bounded operators into finite-dimensional spaces are completely continuous; so Statement 1 applies to X.)

We construct v_1, v_2, ... : [0,1] -> {-1,1} measurable and finite-dimensional subspaces E_1, E_2, ... of X. For k>=0 let pi_k be the partition of [0,1] into the sets {v_1 = s_1, ..., v_k = s_k}, s_i = +-1; pi_0 = {[0,1]}. We shall have

 (a) all 2^k sets of pi_k have measure 2^{-k};
 (b) T(v_k 1_A) ∈ E_k for all A in pi_{k-1};
 (c) ||T v_k|| >= delta/2;
 (d) ||g|| <= (1+eta_k)||g+z|| for g in E_0+...+E_{k-1}, z in E_k;
 (e) E_k has a basis with basis constant at most K.

Suppose that v_i, E_i are known for i<k (k>=1). Choose in this order:

 - Z_k: finite-codimensional subspace of X with ||g|| <= (1+eta_k)||g+z|| for g in E_0+...+E_{k-1}, z in Z_k (Lemma A of Section 2).
 - V_k: Statement 1 for X, n = 2^{k-1}, Z = Z_k. So V_k ⊂ Z_k has finite codimension in X, and every 2^{k-1}-dimensional subspace of V_k is contained in a finite-dimensional subspace of V_k that has a basis with basis constant <= K. Note that the number 2^{k-1} is known before V_k is chosen.
 - x*_{k,1},...,x*_{k,p} in X^* such that V_k is the intersection of their kernels.
 - v_k := v from (B2) for the finite set Phi = { 1_A, 1_A T^*x*_{k,j} : A in pi_{k-1}, 1<=j<=p }.

Then int_A v_k = 0 for A in pi_{k-1}, which gives (a) for k. For A in pi_{k-1} and all j: x*_{k,j}(T(v_k 1_A)) = int v_k 1_A T^*x*_{k,j} = 0, so T(v_k 1_A) ∈ V_k — exactly, not only approximately. (c) holds by (B2). The span of the 2^{k-1} vectors T(v_k 1_A), A in pi_{k-1}, has dimension <= 2^{k-1}; enlarge it to a 2^{k-1}-dimensional subspace F_k of V_k (V_k is infinite-dimensional). By the choice of V_k there is a finite-dimensional E_k with F_k ⊂ E_k ⊂ V_k that satisfies (e). (b) is clear, and (d) holds since E_k ⊂ V_k ⊂ Z_k.

### Step 4. The space Y and its basis

Let Y be the closed linear span of the union of all E_k, k>=0. If y_i in E_i and y = sum_{i<=l} y_i, then by (d)

 (B4)  || sum_{i<=k} y_i || <= (1+eps_0)||y||   (0<=k<=l),    hence ||y_k|| <= 2(1+eps_0)||y||.

Put the bases of E_0, E_1, E_2, ... from (e) one after the other (E_0: the vector T(1) if it is not 0). A partial sum of y with respect to this sequence has the form sum_{i<k} y_i + Q y_k with a partial sum projection Q of the basis of E_k, so its norm is at most (1+eps_0)||y|| + K * 2(1+eps_0)||y|| = (1+eps_0)(2K+1)||y|| <= 1.01*51||y|| < 52||y||. The sequence consists of nonzero vectors and its linear span is dense in Y. By the classical criterion (Banach, Grunblum) it is a Schauder basis of Y, with basis constant at most 52.

### Step 5. Y does not have the CCP

By (a), the functions v_k are independent and take the values 1, -1 with probability 1/2. Hence theta(t) = sum_{k>=1} 2^{-k} (1 - v_k(t))/2 is uniformly distributed on [0,1]: mu(theta^{-1}(B)) = mu(B) for Borel sets B. So

    j : L_1 -> L_1,   j(phi) = phi o theta

is a well defined linear isometric embedding. Let r_k(s) = 1 - 2*(k-th binary digit of s), the k-th Rademacher function. For almost every t the number theta(t) is not a dyadic rational, so its k-th binary digit is (1 - v_k(t))/2; hence j(r_k) = v_k a.e., and for a dyadic interval I of level k-1 (k>=1) the function j(1_I) is a.e. equal to 1_A for a set A in pi_{k-1}. So for the Haar function h_I = r_k 1_I

    T j(h_I) = T(v_k 1_A) ∈ E_k ⊂ Y   by (b);     T j(1) = T(1) ∈ E_0 ⊂ Y.

The linear span of 1 and the Haar functions h_I (all dyadic I) consists of all dyadic step functions and is dense in L_1. Since T j is bounded and Y is closed, T j(L_1) ⊂ Y. So T' := T j : L_1 -> Y is a bounded operator. The Rademacher functions tend to 0 weakly in L_1 (they are orthonormal in L_2, and L_infty is contained in L_2), but ||T' r_k|| = ||T v_k|| >= delta/2 for all k. If (T' r_k) were norm convergent, its limit would be its weak limit 0, a contradiction. So T' is not completely continuous, and Y does not have the CCP. QED

---

## 4. Hostile referee: questions and answers after rereading

Statement 1.

 1. "Does V depend on F?" No. V is fixed in Step 2 from X, n, Z (and eta = 1/100). The further copies J_k, the maps D_i, W, e_ij, S_0 depend on F, which is allowed.
 2. "Does a constant depend on n?" n enters m, r, N, delta, tau only. m = 2^r - 1 is large, but the constants in Lemma B are the same for every m: Ramsey is applied for the fixed number q = 2m of indices with the fixed precision 1+eta, and the error 2(1+eta)^2/L sum||x_i|| in the averaging argument vanishes because L -> infinity with D_i and x_i fixed. In Lemma C the r levels are summed as geometric series in l (the distance to the diagonal), never as r equal terms. (T_1 and, for fixed l, the inner sums of T_4, T_5 have about r terms and are estimated by unconditionality and spreading, not by the triangle inequality.)
 3. "Is x_0 (the given F) under control together with the D_I x_I?" Yes: y_0 is a coordinate of nu_kappa, so (3.3) and (D2) hold with x_0 present. (D3) is needed and used without x_0 only.
 4. "Is the order right in (D3)?" Along the branch I_0 ⊃ I_1 ⊃ ... the levels increase, hence the numbers increase; the shift by l places maps an increasing index sequence to an increasing index sequence. (In a general spreading sequence permutations are not allowed; none is used.)
 5. "Complex scalars?" Haar functions, the numbers beta, b, e, theta, w are real; (D2) is used with real multipliers only. The coefficients x_I in F and a_ij are arbitrary scalars/vectors. Auerbach's lemma, compactness of the Banach-Mazur space, Hahn-Banach and Dvoretzky's theorem hold over C.
 6. "Limits, compactness?" No spreading model or ultrapower is used as a space; everything takes place inside V. Compactness is used twice: finite cover of M_n (Step 2) and finite cover of the set of norms nu_kappa (Step 3).
 7. "Is E in V?" U has values in V since F ⊂ V and D_i(F) ⊂ V; e_ij ∈ W ∩ V; so E_1 ⊂ V. S_0 = I + (operator with values in V), so S_0(V) ⊂ V, and S_0|V is onto V as a perturbation of the identity of V by an operator of norm < 1; so E = (S_0|V)^{-1}(E_1) ⊂ V.
 8. "Partial sums with m <= n' < dim E?" The estimate for the full sum with a_ij = 0 beyond n' covers them.
 9. "Conflict between delta small and delta large?" Needed: 6(1+eta)(2/3)^r <= delta (atoms) and delta sqrt N n = tau <= 1/(200n) (constants). Compatible because (2/3)^r = o(2^{-r/2}); this is the reason for w > sqrt2. For w <= sqrt2 the argument breaks down here, for w >= 2 or w <= 1 in Lemma C.
10. General w in (sqrt2,2): the 19 becomes 2 + w/(w-1) + 2/(2-w) + 2w/(2-w) + 2/(w-1); no attempt to optimise.

Statement 2.

11. "Is dim F_k known before V_k is chosen?" Yes, it is 2^{k-1} = number of the sets of pi_{k-1}. (This is why the number of cells must be fixed in advance, and why a function v_k with exact conditions on each of these 2^{k-1} cells is used.)
12. "Do the T(v_k 1_A) lie in V_k exactly?" Yes, V_k is given by finitely many equations and Liapounoff's theorem solves them exactly, together with int_A v_k = 0 and x^*(T v_k) = ||T g||.
13. "Is the lower bound independent of k?" Yes, delta/2 with delta from (B1). The corrections g_i - g_i' tend to 0 in L_infty for the fixed finite set Phi, and i is chosen after Phi.
14. "T(1)?" It is put into E_0; Z_1 is chosen after E_0.
15. "Is Y infinite-dimensional?" 0 != T v_k = sum_A T(v_k 1_A) ∈ E_k for every k>=1, so all E_k (k>=1) are nonzero.
16. "Is it the same operator?" The operator that shows that Y fails the CCP is T restricted to L_1 of the sigma-algebra generated by (v_k), identified with L_1[0,1].

Facts quoted: compactness of the Banach-Mazur space, Hahn-Banach, Auerbach, Arzela-Ascoli, Ramsey, Dvoretzky; Dunford-Pettis (uniform integrability), weak* compactness of the ball of L_infty = L_1^*, Liapounoff, density of dyadic step functions, basis criterion. No published theorem about the CCP or about local basis structure is used.

Numerical sanity checks (not part of the proof; numpy). (i) The decomposition U(1_[0,s)f) = T_1+...+T_5 was compared with a direct Haar expansion for random complex f, all s, r <= 7: error < 2*10^{-15}. (ii) Norm of the multiplication by 1_[0,s) for n = 1, w = 3/2, r = 60 (random and periodic binary expansions of s): about 2.4 for l_1- and l_infty-sums, 1.06 for the l_2-sum, 6.1 in a model where x_0 interacts with the D_I (norm max(|x_0|, |x_0+x_I|): X = c, F = constant sequences, D_I = indicator functions of blocks); the values saturate as r grows and are far below 19. For w = 1 and w = 2 the l_1- and l_infty-norms grow linearly with r.

## 5. Verdicts

Statement 1: RECONSTRUCTED (true, K = 25).
Statement 2: RECONSTRUCTED (true, basis constant of Y at most 52).

==================================================
End of BLIND.md. Nothing is missing as far as I can see; if your written proof differs at some step (order of choices, weights of the Haar functions, treatment of x_0 in the unconditionality argument), I can compare a specific step on request.
