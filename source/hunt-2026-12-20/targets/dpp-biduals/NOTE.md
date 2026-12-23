# NOTE, target P035: Dunford-Pettis property of the biduals of A(B_d), A(D^d), C^(k)(T^d)

Status line (updated 20:51 UTC, 22 Dec 2026): no case with d >= 2 settled. Sections marked "proved" are complete; sections marked "sketch" are not proofs.
Files: CONSTRUCTOR-v3.md (decompositions, reduction to H^inf(B_d), H^inf(D^d), W^{k,inf}(T^d); audited, AUDIT.md), LOCAL-FORM.md (finite statement equivalent to the DPP of the bidual; proved, only Sections 1 and 2 audited: valid, AUDIT-BETTING.md),
MODEL.md (the special case (L0) holds for one martingale model of Lip(R^2); proved, not audited), MODEL-2.md (the full finite form (L) holds uniformly for ALL scalar tree models; proved, audited: valid with minor fixes, AUDIT-BETTING.md; contains MODEL.md),
DISC.md (the method of MODEL-2.md gives another proof of Bourgain's theorem that H^inf(D) has the DPP, and a weaker statement for the ball; proved, audited: valid with minor fixes), SHEET-TEXT.md, LOG.md.
Correction to DISC.md 3.3 (the file is frozen): in the definition of HM the condition E int |a|^2 ds < infinity must be added; without it the integral need not be a martingale and the statement on the space Y is false (AUDIT-NOTE.md, N1).
The LaTeX note "A betting argument for the Dunford-Pettis property" (work file /home/ubuntu/work/build/p035/p035-betting-dunford-pettis.tex, outside the repository) contains the results of MODEL-2.md and DISC.md with new, simplified proofs, and new results (LOG.md, entry 19:11 UTC). It decides no case of the question.
Version 2 was audited completely (AUDIT-NOTE.md: valid with minor fixes); version 3 of 20:20 UTC contains all fixes and is VALID according to the final verdict (LOG.md, entries 20:23 and 20:39 UTC). The final version (tex bf7f3807..., pdf f429f1b6..., 19 pages) differs from it in four places of wording only and is VALID, too (LOG.md, entry 20:51 UTC). Theorems 1 and 2 of the note were proved a second time by another AI agent that knew the statements and the main ideas; the auditor found this proof complete. Not all results of the note are independent of Bourgain's work of 1984: the DPP of L_1/Y_A and of F(V) themselves, but as far as we see not of their duals, also follows from it by Saccone's theorem on strongly tight subspaces.

## 1. The precise statement attacked

A Banach space Z has the Dunford-Pettis property (DPP) if x_n -> 0 weakly in Z and x_n^* -> 0 weakly in Z^* imply <x_n, x_n^*> -> 0.

Question (Bourgain, Studia Math. 77 (1984), p. 245-253). Let d >= 2, k >= 1. Do A(B_d)^**, A(D^d)^**, C^(k)(T^d)^** have the DPP?

Bourgain proved the DPP for the duals of these spaces, hence for the spaces. For d = 1 the biduals A(D)^** have it (Bourgain 1984, H^inf(D)).
One family, or one single case, would be new. The item "W^{1,1}" of the sheet is ignored, as instructed.

Openness check (details with sources in LOG.md, 06:50 and 12:34): the latest explicit statement found is Saccone, MSRI Publ. 33 (1998), p. 146: "It is not
currently known whether H^\infty(B_n) has the Dunford-Pettis property or the Pelczynski property when n > 1." No later source found. Not reached:
Cima-Timoney 1987, Cole-Gamelin 1982 (original), the printed Handbook volumes.

Credit for the decompositions (A), (B), (C) of CONSTRUCTOR.md (literature check 16:33-16:40 UTC; every source below was read at the cited place unless marked).
THE DECOMPOSITIONS ARE KNOWN, IN DUAL FORM. In detail:
 - (B), polydisc: J. Bourgain, Some results on the bidisc algebra, Asterisque 131 (1985), 279-298, Section 5, Lemma 24 (p. 296): "A(D^d)^* identifies with the direct sum
   (+)_{S in {1,...,d}} (Q_S ^(x) B_{S^c}) where Q_S = i_S^*(L^1(theta_i | i in S)) and i_S : A(theta_i | i in S) -> C(theta_i | i in S) the embedding" (^(x) = projective tensor product), B_V = band of the
   measures on T^V that are singular to every measure in A(D^V)^perp (p. 295). Take the dual: (Q_S ^(x) B_V)^* = L(B_V, H^inf(D^S)) = H^inf(D^S; B_V^*), V = S^c, and B_V^* = e_V N_V = L_V. This is
   (B) up to isomorphism. So the decomposition is Bourgain's. The proof in CONSTRUCTOR.md is different (idempotents of the algebra A(D^d)^**, no peak sets) and gives the isometric form.
   See also Prop. 15 (p. 290) there: A(D^d)^* is isomorphic to i^*(L^1(T^d)) (+) (A(D^{d-1}) (x) C)^* (injective tensor product).
 - (A), smooth functions: Bourgain, Studia Math. 77 (1984), Section 5, Remark 2 (p. 253): "It can be shown (by adaptation of G. M. Henkin's method [6], [7]) that the dual of C^(k)(Pi^d) has the form S (+) L,
   where S is some separable space and L is an L^1(mu)-space (details will appear elsewhere)." This is the dual form of (A), announced without proof. A published proof was not found.
 - (C), ball: known in exactly this form: T. W. Gamelin - S. V. Kislyakov, Uniform algebras as Banach spaces, ESI preprint 710 (1999), Theorem 4.3 ("the bidual A(D)^** is isometrically isomorphic to the direct sum of H^inf(D) and an L^inf-space", for a class of
   domains that contains the strictly pseudoconvex ones with smooth boundary); K. R. Davidson - M. Hartz, J. Eur. Math. Soc. 25 (2023), Theorem 5.1 (read in arXiv:2003.14341). In dual form it is Henkin's theorem on A(B_d)^perp (so used by Bourgain, Asterisque 131, p. 295, Remark, and by Kosiek 2004, Prop. 3.2).
 - Related: M. Kosiek, Hokkaido Math. J. 33 (2004), 707-717, Theorem 3.1: a measure orthogonal to a tensor product of two function algebras (under conditions satisfied by A(D) and A(B_k)) is a sum of three
   mutually singular orthogonal measures; it generalizes in part Theorem 1 of O. B. Bekken, Trans. AMS 191 (1974), 301-316 (only the abstract of Bekken's paper could be read). B. J. Cole - T. W. Gamelin,
   Ann. Inst. Fourier 35 (1985), 149-189: decomposition of orthogonal measures by minimal idempotents of H^inf(mu); of the polydiscs only the infinite one is treated (Section 14); no statement on A(D^d)^**.
   M. Kosiek - K. Rudol, arXiv:2505.20220v3 (UNREFEREED; claims the corona theorem for balls and polydiscs; not checked, nothing here depends on it) contains the summand g A^** = H^inf(G) for an idempotent g of A^**.
   S. Saccone (Studia 114, MSRI 33): no decomposition for the polydisc.
 - The equivalences "the bidual has the DPP iff H^inf(B_d), H^inf(D^d), W^{k,inf}(T^d) has it" were not found in these sources. For (A) and (C) they are immediate; for the polydisc they need Lemmas 5.5-5.7 of CONSTRUCTOR.md.

## 2. Why this is not constant-chasing

The question is a yes/no question about an isomorphic property. Every quantitative statement below is used only through "tends to 0" or "is bounded".
A positive answer needs one bounded element of the bidual built from infinitely many scales; a negative answer needs an infinite configuration.

## 3. Reductions (proved)

3.1. H^inf(B_d), H^inf(D^d) and W^{k,inf}(T^d) are complemented in A(B_d)^**, A(D^d)^**, C^(k)(T^d)^**.
Proof. Let A = A(B_d) or A(D^d), U an ultrafilter of r -> 1. For f in H^inf put If = w*-lim_U f_r in A^**, f_r(z) = f(rz). For F in A^** put
(PF)(z) = <F, delta_z>. If F = w*-lim F_a with F_a in A bounded, then PF is a pointwise limit of a bounded net in A, so PF is in H^inf (Montel).
P and I have norm <= 1 and PIf = f. For C^(k)(T^d) take If = w*-lim_U f * chi_r with an approximate identity chi_r, and let PF be the element h of
L^inf = (L^1)^* given by <F, g>, g in L^1 (acting on C^(k) by f -> int f g). For |a| <= k and smooth g, |<F, D^a g>| <= ||F|| ||g||_1, because
|int f D^a g| <= ||D^a f||_inf ||g||_1. So D^a h is in L^inf, h is in W^{k,inf}, and PI = id. QED.

Consequence: if one of H^inf(B_d), H^inf(D^d), W^{k,inf}(T^d) fails the DPP, then so does the corresponding bidual.

3.2. The smooth spaces: the bidual question IS the question for W^{k,inf} (proved here; self-contained).

Theorem A. Let d, k >= 1. Then C^(k)(T^d)^** is isomorphic to W^{k,inf}(T^d) (+) Z, where Z is a complemented subspace of a space L^inf(Omega;R^q), i.e. of a
C(K)-space. Consequently C^(k)(T^d)^** has the DPP if and only if W^{k,inf}(T^d) has the DPP. (The same holds for every property which is satisfied by all
C(K)-spaces that are L^inf-spaces and which passes to complemented subspaces and to finite direct sums.)

Proof. Embed X = C^(k)(T^d) in C(T^d;R^m) by Ef = (D^a f)_{|a| <= k}, m = #{a : |a| <= k}; E is an isomorphism onto a closed subspace. M(T^d) is an l_1-sum of
spaces L^1(mu_g), mu_g mutually singular probabilities (g in some index set), so N := C(T^d)^** is the l_inf-sum of the L^inf(mu_g), N = L^inf(Omega), and X^** is the
weak* closure of E(X) in C(T^d;R^m)^** = N^m (write E also for the embedding of X^**).
Step 1. For G in X^** put (RG)(x) = <G, delta_x>. Let f_b in X be a bounded net with f_b -> G weak*. Then f_b(x) -> (RG)(x) for all x. A bounded net in C^(k) is relatively
compact in C^(k-1) (Arzela-Ascoli), so f_b -> RG in C^(k-1)-norm, and RG is in W^{k,inf} with norm <= C ||G||. Fix a smooth approximate identity chi_r and an ultrafilter U of
r -> 0 and put Sf = w*-lim_U f * chi_r for f in W^{k,inf}. S is bounded and linear and RSf = f. So X^** = S(W^{k,inf}) (+) Z with Z = ker R, S(W^{k,inf}) isomorphic to W^{k,inf}.
Step 2. Z is a module over N. Let G be in Z and let f_b -> G be as in Step 1. Then f_b -> 0 in C^(k-1), so the components of EG with |a| < k are 0. Let phi be smooth. By the
Leibniz rule D^a(phi f_b) = phi D^a f_b + (terms with derivatives of f_b of order < k) for |a| = k, and the terms in brackets tend to 0 uniformly; for |a| < k everything tends to 0.
So phi f_b is a bounded net in X with E(phi f_b) -> phi EG weak*. Hence phi G is in X^**, and R(phi G) = lim phi f_b = 0, so phi G is in Z. By uniform approximation this holds
for all phi in C(T^d). Z is weak* closed (X^** is, and G -> <G, delta_x> is weak* continuous), and for fixed G the map N -> N^m, phi -> phi EG, is weak* continuous (each
component of phi EG paired with h in L^1(Omega) is <phi, h G_a>). C(T^d) is weak* dense in N. Hence N Z is contained in Z.
Step 3. Let q = #{a : |a| = k}. A weak* closed N-submodule Z of L^inf(Omega;R^q) is of the form P L^inf(Omega;R^q), P a measurable function on Omega with values in the
orthogonal projections of R^q. By the module property and weak* closedness Z is the l_inf-sum of its restrictions Z_g to the pieces mu_g, so consider one piece mu = mu_g. Let H
be the closure of Z_g in L^2(mu;R^q). H is invariant under multiplication by L^inf(mu), so the orthogonal projection onto H commutes with these multiplications and is therefore given
by a measurable matrix function P(w), which is an orthogonal projection a.e. If h is in H and bounded, take h_n in Z_g, h_n -> h in L^2 and a.e.; by Egorov there are sets A_j with
mu(A_j^c) -> 0 and h_n -> h uniformly on A_j; then 1_{A_j} h_n is in Z_g, so 1_{A_j} h is in Z_g, and h = w*-lim 1_{A_j} h is in Z_g. So Z_g = H cap L^inf = P L^inf(mu;R^q).
So G -> PG is a bounded projection from L^inf(Omega;R^q), which is a C(K)-space up to isomorphism, onto Z. C(K)-spaces have the DPP, and the DPP passes to complemented subspaces
and to finite direct sums. QED

For the ball and the polydisc see CONSTRUCTOR-v3.md: A(B_d)^** has the DPP if and only if H^inf(B_d) has it, and A(D^d)^** has the DPP if and only if H^inf(D^d) has it. For the polydisc the kernel of
A(D^d)^** -> H^inf(D^d) is not a module over C(T^d), and the complement contains the further pieces H^inf(D^{d-|V|};L_V).

3.4. Finite form (proved in LOCAL-FORM.md). Let X be one of the three spaces and H the corresponding space H^inf(B_d), H^inf(D^d), W^{k,inf}(T^d). Then the following are equivalent: X^** has the DPP; H has the DPP; l_inf(N;X) has the DPP;
for given moduli of weak nullity and given delta the length of a "bad system" x_1,...,x_N in B_X, y_1,...,y_N in B_{X^*}, |<x_i,y_i>| >= delta, is bounded. For C^(1)(T^d) one may take Lipschitz functions on finite grids.
So the question of Bourgain is whether his theorem of 1984 holds with bounds that depend only on the moduli.

3.5. One time parameter (proved in DISC.md). Theorem 1 of DISC.md: let the functions in X be read along a continuous process (Brownian motion for the disc and the ball), so that they become bounded martingales. Then the finite form (L) holds for X if the functionals are weakly null, with a given modulus,
on the larger space H_Gamma of all bounded functions that are orthogonal to the "analytic" functions of the process. For the disc H_Gamma = H^inf(D), and this is a new proof of Bourgain's theorem of 1984. For the ball it gives: <x_i,y_i> -> 0 if x_i -> 0 weakly in H^inf(B_d) and y_i -> 0 weakly in V^*,
V = (L^1(S)/H^1_0(S))^* (Proposition 3 of DISC.md); V = H^inf for d = 1, but V is much larger for d >= 2, so this is not the DPP. For the polydisc one gets H^inf of a lexicographic half plane. With two time parameters there is a sufficient condition for D^2: the space Y of bounded functions on Omega x Omega
that are conformal martingales in each variable contains H^inf(D^2) as a 1-complemented subspace; if Y has the DPP, so have H^inf(D^2) and A(D^2)^**.

3.3. No dimension-free version is true. The linear functions span a 1-complemented copy of l_2^d in A(B_d) (projection f -> f'(0)z) and in Lip_0(R^d)
(average the gradient over R^d with an invariant mean). l_2 is reflexive and infinite-dimensional, so the l_inf-sums over d of A(B_d)^** or of
Lip_0(R^d) fail the DPP. Every proof of a positive answer must use that d is fixed.

## 4. Lip(R^d): what a counterexample must look like (proved; partial information only)

Notation. M = R^d or T^d with the Euclidean (geodesic) metric, X = Lip(M) modulo constants, norm = Lipschitz constant = ||grad f||_inf.
f -> grad f embeds X isometrically and weak-star continuously in L^inf(M;R^d), so the predual F(M) is L^1(M;R^d)/{divergence-free fields}: every y in F(M)
with ||y|| < 1 has the form <f,y> = int grad f . phi d rho, rho an absolutely continuous probability, |phi| <= 1. Write L_x(u) = sup_{y != x} |u(x)-u(y)|/|x-y|.
For fixed x this is a seminorm in u.

Lemma 4.1. If f_i -> 0 weakly in X, then for every eps0 > 0 and every i_0 there is a finitely supported probability c = (c_i), i >= i_0, with max c_i <= eps0
and sum c_i |grad f_i|^2 <= eps0^2 a.e. Moreover then sum c_i |f_i(x)-f_i(y)| <= eps0 |x-y| for all x, y.
Proof. L^inf(M) = C(K). The bounded sequence grad f_i is weakly null in C(K;R^d), so it tends to 0 pointwise on K; hence |grad f_i|^2 -> 0 pointwise and
boundedly on K, i.e. weakly in C(K). Mazur's theorem gives a convex combination of norm <= eps0^2 beyond any index; average [1/eps0]+1 of them with disjoint
supports. The last statement: for a.e. (x,y) integrate |grad f_i| over the segment [x,y] for the finitely many i in supp c, use Cauchy-Schwarz, then continuity.

Proposition 4.2. Let I be finite, f_i in X, y_i in F(M) (i in I), Lip(f_i) <= 1, ||y_i|| < 1, <f_i,y_i> >= delta, 0 < delta <= 1. Let c be a probability on I with
sum c_i |grad f_i|^2 <= eps0^2 a.e., J = (i_1,...,i_n) i.i.d. with law c, 8 n eps0 <= delta, and E ||(1/n) sum_k y_{i_k}|| <= eps_n.
Write y_l = q(phi_l rho_l) as above, sigma = sum c_l rho_l, S_m = f_{i_1}+...+f_{i_m}, p_x(t) = P( max_{m<n} L_x(S_m) > t ). Then
 (i)  int P( L_x(S_{n-1}) > lambda-1 ) d sigma(x) >= delta/(2(lambda+1))   for 1 <= lambda <= delta/(4 eps_n);
 (ii) sigma{ x : p_x(t) > 1/2 } >= delta/(C t log(2t/delta))   for t >= 1, provided C t log(2t/delta) <= delta/(4 eps_n). Here C is an absolute constant.

Proof of (i). Let u = u_J = S_n and A = {x : L_x(u) <= lambda}. The restriction of u to A is lambda-Lipschitz. Let F be a lambda-Lipschitz extension to M (McShane).
F and u are Lipschitz and agree on A, so grad F = grad u a.e. on A. Put g_{k} = sum_{j != k} |grad f_{i_j}|. For each k
  <F, y_{i_k}> = int grad u . phi d rho + int_{A^c} (grad F - grad u) . phi d rho   (phi = phi_{i_k}, rho = rho_{i_k})
              >= delta - int g_k d rho - (lambda + 1) rho(A^c) - int g_k d rho.
Average over k and use |<F, (1/n) sum y_{i_k}>| <= lambda ||(1/n) sum y_{i_k}||. Taking expectations, and using that i_j and i_k are independent for j != k, so that
E int |grad f_{i_j}| d rho_{i_k} = sum_l c_l int sum_i c_i |grad f_i| d rho_l <= eps0, we get
  lambda eps_n >= delta - 2 n eps0 - (lambda+1) E (1/n) sum_k rho_{i_k}(A^c).
So E (1/n) sum_k rho_{i_k}( L_x(u_J) > lambda ) >= delta/(2(lambda+1)). By exchangeability the left side is the same for every k; take k = n. For fixed x,
L_x(u_J) <= 1 + L_x(S_{n-1}), and S_{n-1} is independent of i_n, whose rho has mean sigma. This is (i).

Proof of (ii) (Hoffmann-Jorgensen argument). Fix x. V_i = ((f_i(x)-f_i(y))/|x-y|)_{y != x} is a vector of norm <= 1 in l_inf(M\{x}), and L_x(S_m) = ||V_{i_1}+...+V_{i_m}||.
Let T_1 be the first m < n with ||S_m|| > t, and T_{j+1} the first m > T_j, m < n, with ||S_m - S_{T_j}|| > 2t (norms at x). Given the past up to T_j, the event T_{j+1} < infinity
has probability at most P(max_{m<n} ||S_m|| > t) = p_x(t): let S' be a copy of the walk, independent of S up to the time m_0 = T_j, and put S'_m = S'_{m_0} + (S_m - S_{m_0})
for m >= m_0; S' is again a copy of the walk, and ||S'_m - S'_{m_0}|| > 2t forces ||S'_m|| > t or ||S'_{m_0}|| > t. Hence P(T_{j} < infinity) <= p_x(t)^{j}. If T_{m+1} = infinity then
||S_{n-1}|| <= (t+1) + (m-1)(2t+1) + 2t <= 4mt (t, m >= 1). So P(L_x(S_{n-1}) > 4mt) <= p_x(t)^{m+1}. Apply (i) with lambda = 4mt+1:
  delta/(2(4mt+2)) <= sigma{ p_x(t) > 1/2 } + 2^{-m-1}.
Take the least m >= 1 with 2^{-m-1} <= delta/(4(4mt+2)); then m <= C' log(2t/delta), and (ii) follows. QED.

Corollary 4.3. Let f_i -> 0 weakly in X, y_i -> 0 weakly in X^*, ||f_i|| <= 1, ||y_i|| < 1, <f_i,y_i> >= delta (a failure of the DPP for Lip(M)). Assume in addition
  (BS)  b_n := sup { ||(1/n) sum_{l in J} y_l|| : J subset of N, |J| = n } -> 0.
Then for every t >= 1 and every kappa > 0 there are n, a finite family of labels, a law c on it and absolutely continuous probabilities rho_l such that, with J random as in
4.2 and S_m the partial sums of f_i over J,
 (a) sigma{ x : P(max_m L_x(S_m) > t) > 1/2 } >= delta/(C t log(2t/delta)), sigma = sum c_l rho_l;
 (b) for every x in M and r > 0: P( some i in J has |f_i(x)-f_i(y)| > kappa r for some y with r <= |x-y| <= 2r ) <= kappa.
So the partial sums over J have large difference quotients at x, although at each single scale all labels of J are flat near x with probability >= 1-kappa.
Hence the coincidences of active labels must come from a number of scales that tends to infinity as kappa -> 0 (t fixed).
Proof. Fix n with C t log(2t/delta) <= delta/(8 b_n + 8/n) (possible by (BS); coincidences i_j = i_k have small probability when max c_i is small, so
E||(1/n) sum y_{i_k}|| <= b_n + 1/n). Then choose eps0 small depending on n, kappa, d, and c by Lemma 4.1. By local reflexivity (X^* = F(M)^**) the finitely many y_l,
l in supp c, may be replaced by elements of F(M) with the same pairings with the f_i, i in supp c, and norms of all linear combinations changed by a factor <= 1+eta.
Now (a) is 4.2(ii). For (b) take a (kappa r/4)-net of {r <= |x-y| <= 2r}, with <= C_d kappa^{-d} points y'. If |f_i(x)-f_i(y)| > kappa r then |f_i(x)-f_i(y')| > kappa r/2 for one
of them. By 4.1 this has c-probability <= 4 eps0/kappa for each y'. The union over the net and over n labels has probability <= 4 C_d n eps0 kappa^{-d-1} <= kappa. QED

Remarks. (1) The dimension enters through Lemma 4.1 (the vectors grad f_i tend to 0 pointwise in R^d, so |grad f_i|^2 does) and through the net in (b). For M = l_2 and
f_i = i-th coordinate function one only has sum c_i <grad f_i, e>^2 small uniformly in the unit vector e; |grad f_i| = 1 everywhere, and 4.1 fails. This is how the
counterexample of 3.3 in infinite dimension escapes.
(2) (BS) is a real restriction. By a well known dichotomy (Rosenthal; source not re-read) a weakly null sequence has a subsequence with (BS) or one with an l_1 spreading
model. The second case (repeated averages of higher order needed to get small norms) is not covered.
(3) 4.3 does not contradict anything: "memoryless" families, where each f_i is active at a random sparse set of scales near most x, satisfy (a) and (b). To settle the
question one has to use the freedom to choose F different from a truncation of S_n: use the far labels to correct errors (Sections 5, 6).

## 5. The picture behind the search for a counterexample in Lip(R^d) (sketch; nothing in this section is used as proved)

Suppose (f_l), (y_l) is as in 4.3, y_l = q(v_l), v_l = phi_l rho_l, and D_l = the set where rho_l lives and grad f_l . phi_l >= delta/2. For a set J of n labels write
  T_J = (1/n) sum_{l in J} v_l - mu_J,   T_J divergence free, |mu_J| <= eps_n (the "gaps").
T_J is a superposition of closed loops (Smirnov). A particle on such a loop moves along pieces of the D_l, l in J; there f_l increases and the other f_i are nearly constant;
at gaps it jumps, and since the gaps have a small share, at a typical gap at least ~ delta/eps_n labels of J decrease simultaneously. For labels i outside J, f_i is nearly
constant along typical loops of T_J.

5.1. Simplest models. (a) d = 1: Lip(R) = L^inf(R), no counterexample. (b) Martingale model: Y_K = {sum_{k<=K} a_k(e_{<k}, d_{<k}) e_k} on {+-1}^{2K} with the sup norm; the l_inf-sum of the
Y_K is complemented in Lip(R^2) (lacunary scales, e_k = Rademacher functions of x, d_k = digits of y in a Cantor set, F -> int_0^x F; this sentence is only sketched). The finite form (L0) holds for the Y_K
uniformly in K: PROVED in MODEL.md, Theorem M (without the case of l_1 spreading models). The full form (L), for all tree models with scalar values and bounded overshoot, is PROVED in MODEL-2.md, Theorem 1, by a different method (betting on the labels outside J). Idea of MODEL.md: after the largest scale at which typical T_J carry flux through a point, all typical labels are inactive there; so the sum of the f_l,
l in J, started at that scale is a bounded test function.

5.2. "Roads". Fix a scale s. In a cross-section R^{d-1} of the common direction of flow let 2^N roads S, S a subset of {1..N}, move in time; f_i = s 1_{i in S} on road S. A gate for v_i is a
place where the roads S and S+{i} are close, a gap for J a place where S and S-J', J' contained in J, |J'| large, are close. On one scale this is an l_2^N-like configuration with small
gaps (for d >= 3 the roads can be rearranged in time; for d = 2 they cannot). To cover the paths by gates one has to nest such patterns on K -> infinity scales. Bookkeeping per scale k:
 theta_k = slope of the roads relative to the roads of the previous scale; length of paths (or: martingale of the direction of flow) forces sum theta_k^2 <= C;
 eta_k = relative change of the density (or velocity) of J-particles against that of typical other particles in one period; since v_l is one and the same measure for all J containing l,
         typical points of D_l see comparable densities of all T_J, l in J, on all scales, which forces sum eta_k^2 <= C(n);
 the share of gates of labels of J on scale k is at most ~ (n p)^{1/d} eta_k theta_k, where p -> 0 is the share of the labels that are active at one place and scale.
Hence the total share of gates is <= C(n) (n p)^{1/d} -> 0, although it has to be 1 - o(1). So this type of configuration does NOT give a counterexample, and the same bookkeeping
suggests that Lip(R^d) has the DPP for every fixed d (with constants that explode as d -> infinity, in agreement with 3.3). This is a heuristic statement, not a proof.
Static variants (no common direction of flow, J-dependent slow motion along roads) lead to the same balance.

## 6. Known obstacles

6.1. The balance in 5.2 is critical: both sequences are only square summable, and the number K of scales is unbounded (Corollary 4.3). Every argument that adds errors linearly over the scales,
or loses log K, fails. In particular the natural test function F = sum over start cubes Q of (f_{l(Q)} - const) times a cut-off at distance C r_Q has an error 1/C (or 1/log C) per start cube,
while there may be infinitely many start cubes over a typical point.
6.2. What a proof needs: cut-offs that vary slowly along ALL typical currents T_J at once (error theta_Q, with sum over all start cubes of all labels of theta_Q^2 <= C), and almost
orthogonality of the errors in L^2 of the averaged current. For curves the first point is the square function estimate behind the parallelogram identity
E|D_{2t}|^2 = E|D_t|^2 - (1/4) E|D_t - D_t o shift_t|^2 for the mean velocities D_t of a stationary path; what is missing is a version for the RELATIVE motion of neighbouring paths of
different currents, in a form that produces one Lipschitz function on R^d.
6.3. Relation to other open questions. The bookkeeping of 5.2 for all choices of signs would give finite cotype of the Lipschitz-free space of R^d. As far as I remember this is a well-known open
question (Bourgain; Naor-Schechtman), but I have NOT fetched a source for this, so it is only a warning about the expected difficulty.
6.4. H^inf(B_d), H^inf(D^d). The multiplicative substitute for truncation is available for one measure and for sums of boundedly many: if Re h_j >= g >= 0 (j <= N) and
h = (sum h_j^{-1/2})^{-1}, then |arg h_j^{-1/2}| <= pi/4, so Re h >= g^{1/2}/(sqrt2 N) and |h| <= sqrt2 min |h_j|^{1/2}. It breaks down for representing measures of one point that are
mutually singular; for d >= 2 these exist in abundance (for d = 1 there is only one on the boundary), and this is where the proof for the disc uses d = 1. The Hankel operator argument
gives the DPP of the spaces and of their duals only.
6.5. Case not covered even in 4.3: weakly null sequences (y_l) with an l_1 spreading model.
6.6. Where the proof of Theorem M (MODEL.md) stops for Lip(R^d) (heuristic; details in LOG.md, 16:10 and 16:57). In the model the curves of T_J and T_{J'} through one point coincide after their start, so Doob's inequality along the curves of T_{J'}
controls the labels of J. In R^d two solenoidal measures have different curves through the same point; f_l, l in J, is controlled along the curves of T_{J'} but not across them.
What remains to be excluded are "conveyors": the labels of J run one after the other on many short pieces (each at a scale r, with all other labels of J flat at scale r there), and at a gap about 1/eps_n labels of J fall together.

6.7. Where the proof of MODEL-2.md stops (heuristic; details in LOG.md, 18:16 and 18:18). The test function F follows the sum S_J of the chosen labels while |S_J| <= 2, stands still otherwise, and the offset V = F - S_J is removed by small bets on
labels outside J: such a label is active now and inactive later, which gives a sure gain. Two points use the tree: (i) the values are scalars; if x(Q) is a vector, a bet moves V only in the direction in which the label moves, and an offset in a direction in which no
other label moves cannot be removed in this way; (ii) the stopping rules are predictable; in R^d they must be replaced by smooth cut-offs. For vector-valued trees I have neither a proof nor a counterexample. LOG.md (18:31 and later) reduces this case, in a sketch, to a control
problem (*) for one function x_l and a random set of lost steps; the open point there are directions in which x_l moves much less than in the others.

## 7. What would settle something (state of 18:38 UTC)

(0) Exact targets: the DPP of H^inf(B_d), H^inf(D^d), W^{k,inf}(T^d); equivalently the finite statement (L) of LOCAL-FORM.md for the spaces A(B_d), A(D^d), C^(k)(T^d). First test: (L0).
(1) For C^(k): by Theorem A it is enough to decide the DPP for W^{k,inf}(T^d); k = 1, d = 2 is the first case. There only labels of neighbouring roads can interact, and the motion of the
    labels along typical currents has small energy sum c_i int |grad f_i . tau|^2 -> 0; a square function estimate for this energy alone would exclude configurations with a common direction of flow.
(0') For D^2: the DPP of the two-parameter space Y (3.5, DISC.md 3.3), first for finite products of two trees, uniformly in the depth. This is a combinatorial question without cut-off functions. One parameter is settled by MODEL-2.md and DISC.md.
(1') The next model: trees with values in R^h, h >= 2, and W_Q closed under real multiples only (MODEL-2.md is the case of scalars). Lip(R^d) contains this difficulty and the cut-off problem; H^inf(D^d) and H^inf(B_d) only the second one.
(2) To disprove: find a configuration in which the two square sums in 5.2 are not the true constraints.
(3) For A(B_d): decide the DPP of H^inf(B_d); no reduction to a real-variable problem found.
