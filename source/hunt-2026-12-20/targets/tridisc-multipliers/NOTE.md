# NOTE, P046: l^1-multipliers of A(D^3) and the 3-fold Riesz projection

Source: J. Bourgain, "Some results on the bidisc algebra", Colloque en l'honneur de Laurent Schwartz, vol. 1,
Asterisque 131 (1985), 279-298. Read on the page images of the Numdam scan (`refs/bourgain-ast131.pdf`, `refs/img/`).

## 1. Definitions

- T = R/2piZ with normalized Haar measure m; Bourgain writes Pi for the circle. d >= 1 is an integer. Z_+ = {0,1,2,...}.
  For f in L^1(T^d) (or a finite measure on T^d) and n in Z^d, hat f(n) = int f(x) e^{-i n.x} dm(x).
- A(D^d) = polydisc algebra = the closed subspace of C(T^d) of the functions f with hat f(n) = 0 for n outside Z_+^d.
  H^p(T^d) = the subspace of L^p(T^d) defined by the same condition.
- R = Riesz projection on T: R[sum a_n e^{inx}] = sum_{n>=0} a_n e^{inx}. On T^d, R_k is R acting in the k-th variable,
  and the d-fold Riesz projection is K_d = R_1 R_2 ... R_d, i.e. the restriction of the Fourier series to Z_+^d.
  Bourgain's K is K_2 = R tensor R. For 1 < q < infinity, K_d is bounded on L^q(T^d) (M. Riesz, one variable at a time).
- L^{1,inf} quasi-norm: ||f||_{1,inf} = sup_{s>0} s m(|f| > s).
- l^1-multiplier of A(D^d) (p. 282-283 for d = 2): a system lambda = (lambda_n), n in Z_+^d, lambda_n >= 0, such that
  sum lambda_n |hat f(n)| < infinity for every f in A(D^d). Notation M(A(D^d), l^1). By the closed graph theorem
  ||lambda||_M := sup { sum lambda_n |hat f(n)| : f in A(D^d), ||f||_inf <= 1 } is finite.
  Fournier (Studia Math. 64 (1979)) calls these systems Paley multipliers.

## 2. The two results of the paper

**Proposition 3 (p. 282).** If 1 < p < q and 1/p = theta + (1-theta)/q, then
    ||K[alpha]||_p <= C ||alpha||_1^theta ||K[alpha]||_q^{1-theta}   for alpha in L^q(T x T), C = C(p,q).

**Corollary 4 (p. 282-283).** lambda = (lambda_{mn}) (positive) belongs to M(A(D^2), l^1) if and only if lambda is square summable.

Credit: both are theorems of S. V. Kislyakov, Trudy Mat. Inst. Steklov. 155 (1981), 77-94 (Theorems 4 and 5, Lemma 4, pp. 87-90). Bourgain says
so on p. 282 and gives another proof (also in Trans. AMS 286 (1984), Section 4, Corollaries 4.2 and 4.3).

(Corollary 5: for every positive square summable (a_{mn}) there is f in A(D^2) with a_{mn} <= |hat f(m,n)| for all m, n >= 0.)

The "if" part of Corollary 4 is trivial in every dimension (Cauchy-Schwarz and Parseval).

## 3. The two questions (p. 283)

"Curiously, the characterization of l^1-multipliers given in Cor. 4 seems unknown for the algebra A(D^3). The validity of
Prop. 3 for the 3-fold Riesz-projection is not settled. The extension of the result is not obvious, since again the argument
depends on the log-modular property of the one-variable space."

- **(a)** Is every l^1-multiplier of A(D^3) square summable? (Same question for A(D^d), d >= 3.)
  Quantitative form (equivalent, by the uniform boundedness principle): is there C with ||lambda||_{l^2} <= C ||lambda||_M ?
- **(b)** Given 1 < p < q, 1/p = theta + (1-theta)/q, is there C = C(p,q) with
      ||K_3[alpha]||_p <= C ||alpha||_1^theta ||K_3[alpha]||_q^{1-theta}   for all alpha in L^q(T^3) ?

(b) implies (a): this is Bourgain's own argument for d = 2 (he says so in Trans. AMS 286 (1984), Section 6, Problem 2;
the proof is reproduced in CONSTRUCTOR.md, Section 4, because the partial result needs it).

## 4. Openness (checked 22 December 2026)

Everything below was fetched and read at the place cited (copies in `refs/`).

| Source | What it says |
|---|---|
| J. J. F. Fournier, Studia Math. 64 (1979), 33-63 | abstract: "it remains unknown, when 1 < N < infinity, whether every Paley multiplier belong to l^2". Partial results: square summability on totally ordered sets (Cor. 2, p. 37) and on proper cones, i.e. sets where ALL coordinates are comparable (Thm 5, p. 40) |
| S. V. Kislyakov, Trudy MIAN 155 (1981), 77-94 (Russian), pp. 87, 91-93 | p. 87: "I know almost nothing about the case n >= 3". **Theorem 6, p. 92, the best general bound:** if sum abs(a_k) abs(hat f(k)) <= K norm(f)_inf on C_A(T^n), then ( sum_{max k_i <= N} abs(a_k)^2 )^{1/2} <= C K (n log(Nn))^{1/2}, C independent of n |
| S. V. Kislyakov, Ann. Inst. Fourier 38:2 (1988), p. 157 | "the most natural questions on interpolation inequalities for multipliers in the case of multidimensional tori T^n are open"; the inequality for M = 1_{(Z_+)^n}, n >= 3, is unknown |
| Q. Xu, Illinois J. Math. 37 (1993), 437-454 | treats L^1(T^d)/H^1: this is the easy side (functions with no spectrum in one orthant); nothing about A(D^3) |
| S. V. Kislyakov, I. K. Zlotnikov, arXiv:1903.09959, introduction | K-closedness of (H^p(T^n), H^inf(T^n)) for n > 2 "is an open problem" |
| O. Bakas, arXiv:2001.09368 | the interpolation result "is not yet available for d >= 3" |
| A. Borovitskiy, S. V. Kislyakov, J. Math. Sci. (2022), introduction | "It is unknown whether a similar statement is true for d > 2" |
| D. V. Rutsky, Zap. Nauchn. Sem. POMI 527 (2023), 155-182, p. 158 | massive sets (this is (a)) and K-closedness (this is (b)): the case of the polydisc n >= 3 "remains an open problem" (in Russian). Section 6: obstacles to Bourgain's method for H^inf(T^3) |
| A. Kulikov, M. Saucedo, S. Tikhonov, arXiv:2605.06025 (preprint, May 2026) | massive sets on the circle; nothing on the polydisc |

Conclusion: both questions are open in everything I could find.

## 5. What is attacked here

1. The full questions (a) and (b), in both directions (LOG.md).
2. A clearly named sub-case. For 0 < c <= 1 let
      Lambda_c = { n in Z_+^3 : there are i != j with n_i, n_j >= 1 and c <= n_i/n_j <= 1/c }
   (two of the three coordinates are comparable, the third one is arbitrary). Prove Proposition 3 for alpha with
   K_3[alpha] spectrally supported in Lambda_c, and sum_{Lambda_c} lambda_n^2 <= C_c ||lambda||_M^2 for l^1-multipliers.
   I did not find this class of sets in the literature (it is neither a proper cone nor totally ordered); the proof is an application of
   Bourgain 1984, Corollary 4.2. The gain over the known bounds (Kislyakov 1981, Theorem 6; Fournier 1979, Theorem 6) is a factor log N.

## 6. Known obstacles

- For d = 2 the proof is: weak type (1,1) in one variable, then an outer function in the other variable. For d = 3 two variables
  are left after the weak-type step, and the outer-function step fails for two variables: Bourgain remarks on p. 289 that his
  Prop. 12 (the inequality with ||alpha||_{1,inf} in place of ||alpha||_1) fails for R tensor R.
- log-modularity fails in the bidisc: a small neighbourhood of the diagonal {x_1 = x_2} supports (almost) a representing measure
  of the origin, so an analytic function that is small there is small at 0.
- K_2 has no weak-type inequality on L^1(T^2) at all, so K_2[alpha] need not be a function.
- Aleksandrov's example (Kislyakov 1981, pp. 91-92): for every polynomial p with spectrum in the negative octant V of Z^3 and every d > 0
  there is a polynomial s with spectrum in {n_3 <= 0} \ V and m(|p + s| > t) <= d/t for all t > 0. So the weak type estimate for one
  Riesz projection gives no information about p when there are three variables.
- Averaging over all orders of the variables, or Calderon-Zygmund arguments on homogeneous cones, only see the part of the
  spectrum where two coordinates are comparable. The part n_1 >> n_2 >> n_3 (and permutations) is where the problem lives.

## 7. Results so far (statements; proofs in CONSTRUCTOR.md). (a) and (b) stay OPEN

- Theorems A, B, Corollary C (audited): the inequality of (b) and square summability on Lambda_c.
- Added 22 December 2026, 11:50-12:20 UTC, not audited:
  - Theorem E: the same on every dyadic slab {2^B <= n_i < 2^{B+1}}, constant independent of B and i.
  - Corollary F: sum_{min n_i <= N} lambda_n^2 <= C log(N+2) ||lambda||_M^2 (Kislyakov 1981, Theorem 6, has max n_i <= N).
  - Corollary G: (a) <=> sum_B ||lambda 1_{slab B}||_M^2 <= C ||lambda||_M^2 for the dyadic slabs of one coordinate.
  - Corollary H: monomial substitutions n = Am with a nonnegative integer matrix A.
  - Proposition D: sum_E lambda_n^2 <= Gamma(E) ||lambda||_M^2 for antichains E.
  - Section 8, (R1)-(R4): why random test functions give exactly log N.
- Unconditionally the rate log N on the cube [0,N]^3 is NOT improved.

## 8. Working notes of the attack (saved in short steps; not proofs unless marked "checked")

**W1 (13:40 UTC, checked; conditional).** If A(D^3)* has cotype q, 2 <= q < infinity, with constant C_q, then
sum_{min n_i <= N} lambda_n^2 <= C C_q^2 (log(N+2))^{1-2/q} ||lambda||_M^2. For q = 2 this is (a).
Proof: V_0 = {n_2 = 0}, V_{B+1} = slab B of n_2, 0 <= B <= L = [log_2 N]. The sets V_j are disjoint, so there is ONE unimodular system eps with
xi_j(f) = sum_{V_j} eps_n lambda_n hat f(n), ||xi_j|| >= (1/2) ||lambda 1_{V_j}||_M for all j. By Theorem E, ||xi_j|| >= c (sum_{V_j} lambda^2)^{1/2}.
For signs delta_j, ||sum delta_j xi_j|| <= ||lambda||_M. Cotype q: sum_j (sum_{V_j} lambda^2)^{q/2} <= (C_q ||lambda||_M/c)^q; Hoelder with L + 2 terms.
Hypothesis open: Bourgain 1985, p. 285, does not know whether A(D^2)* has finite cotype; nothing newer found (searches of 22 December).

**W2 (13:44 UTC; where exactly the factor log N is lost).** Vector-valued route: g = K[alpha], beta_B = R_1 Phi_B alpha (Phi_B = dyadic block in x_2),
g_B = Phi_B g = R_3 beta_B. Lemma 2 holds for l^2-valued beta (tau is scalar), so ||(sum_B |R_1 Phi_B alpha|^2)^{1/2}||_{1,inf} <= A ||alpha||_1 would give
(b) with constant ~ A^theta. But "Riesz in x_1 times square function in x_2" is a product operator: for a point mass (scale 1/N) it is 1/(|x_1||x_2|), and A ~ log N.
So this gives Theorem 6 again. Changing beta by functions anti-analytic in x_3 does not help: a kernel k(x_3) with R_3 k = R_3 delta_N cannot live
on a set much smaller than 1/N (Jensen), and counting the pairs of scales (i,j) of (x_1,x_2) against heights in [0,3M], M = log N, leaves multiplicity >= M/3.
- Reformulation: (a) for three TOTAL orders P_1, P_2, P_3 on a discrete abelian group (letters: lexicographic orders). For two total orders it is a theorem
  (weak type for one order, outer functions for the other).
- Bourgain 1984, Section 6: Problem 1 (cotype of A(D^2)*), Problem 2 (a), (b) = our questions; (5.2) there: cotype-2 inequality in A(D^2)* for elements
  sum x_a (x) y_a with y_a in a fixed REFLEXIVE subspace of A(D)*. (OCR text only partly readable.)

**W3 (13:49 UTC; reformulations, sketch).**
- Lacunary (x_2,x_3): W = span{e(2^b x_2 + 2^c x_3)} in E = A(D^2)* is ~ l^2 (theorem for d = 2). Then (b) on Z_+ x lac x lac follows from
  (*): R_1 is bounded on {F in L^2(T;E) : hat F(n) in W for n >= 0} into L^2(T;W). Reason: multiply by conj. outer functions of x_1 only (the class is a
  module over conj H^inf(x_1)). The class is invariant under Moebius maps of x_1. Each dyadic block of x_1 is bounded (Theorem E); the sum over
  M = log N blocks is the problem. (*) is false for general E containing W, e.g. E = l_inf(ball of W), so the structure of E is needed.
- Bellman form of (*): is there a bounded function phi on the ball of E with avg_z phi(y + w z + e conj z) >= phi(y) + c|w|^2 (y, e in E, w in W)?
  E = L^1: phi(y) = int (1+|y|^2)^{1/2} works. E = L^1/H^1: the infimum over representatives works (weights with log-integrable density, outer functions).
  E = A(D^2)*: the same phi fails: near y = e(-K t) on the diagonal {x_2 = x_3} every representing density is ~K on a 1/K-neighbourhood of the diagonal, and
  the weighted distance of w from the annihilator degenerates.
- Correction by one outer function + projections in the other two variables, iterated, applied to random F: the exceptional set does not shrink fast enough
  (L^p constants p^3 against gains (.)^{q/p}); no improvement of (log N)^{1/2}.
- Sharper use of (R2): Gamma_eps(E) = sup_{nu in Rep_3} int |F_eps|^2 dnu / |E| for RANDOM signs eps on a lacunary layer a+b+c = s. If Gamma_eps <= M^{1-delta}
  (M = log N), then the exponent improves on layers. Natural enemy: nu_1 = law of (x,y,z), (y,z) Haar, x_a = e^{i theta} conj(phase of G_a(y,z)),
  G_a = sum_b eps_ab y_b z_{s-a-b}: int |F|^2 dnu_1 ~ M^3 = M |E|, but nu_1 is not in Rep_3 (small nonzero coefficients on analytic monomials).

**W4 (13:54 UTC; NEW IDEA, promising: unitary product constructions of test functions).** Letter model: letters z_1..z_N independent on T, three linear orders on
the letters; wanted f = sum c_i z_i + (monomials of degree 1 whose first letter in EACH order has positive exponent), ||f||_inf <= C ||c||_2.
General device: Hilbert space V, vectors v_0, w, operators A_i with A_i^2 = 0, ||A_i|| <= 1, and
    f = <w, prod_i (1 + c_i (z_i A_i - conj(z_i) A_i^*)) v_0>   (product in some order of the letters),
then |f|^2 <= ||w||^2 ||v_0||^2 prod (1 + c_i^2) <= ||w||^2 ||v_0||^2 e^{||c||^2}. Need: every word with a wrong sign has coefficient 0, and <w, A_i v_0> = 1.
- One order / two reversed orders: V = C^2, A = |a><v_0|, w = a (this is SU(2)): words z_{i1} conj z_{i2} z_{i3} ... alternate, first and last letter positive.
- "MOUNTAIN" order (first, last, highest; heights increase to the centre; i.e. letters inserted at the centre, x-letters left, y-letters right;
  condition: earliest x-letter +, earliest y-letter +, latest letter +): V = span(v_0,a,b) = C^3, A_x = |a><v_0|, A_y = |b><v_0|, w = a + b.
  The words are concatenations of pairs (x conj x'), (y conj y') followed by one + letter. So the constant is bounded: C^2 <= 2e. So the slow growth of the
  proxy Gamma seen in numerics for the mountain order does not come from a growing constant.
- To do: general three orders on independent letters; then ties (grids x_a y_b z_c); then dyadic blocks.

**W5 (13:57 UTC; insertion scheme; "checked" for two orders).** Insert the letters one by one, in increasing P_3-rank (the newest letter T is P_3-first in every word that
contains it). Put f' = f + c z_T X, where X has X^(0) = 1 and its spectrum in D_T = {m : z_T m satisfies the P_1- and P_2-conditions}. If |f| <= B and
|X| <= kappa g, g = (B^2 - |f|^2)^{1/2}, then |f'| <= B (1 + c^2 kappa^2)^{1/2} =: B'.
- TWO orders (P_1, P_3): D_T is a one-order (Dirichlet type) algebra, the letters below T in P_1 are free. X = outer function with |X| = kappa g,
  kappa <= exp(- int log g dm). With omega = X/|X|: B'^2 - |f'|^2 = |g - c kappa conj(f) omega z_T|^2, and int log|g - (..) z_T| dz_T >= log g. So
  int log g' dm >= int log g dm. Start with f = 0, B = 1: kappa <= 1 at all steps, hence ||f||_inf^2 <= prod (1 + c_i^2) <= e^{||c||^2}.
  So for two ARBITRARY orders on independent letters C^2 <= e (elementary proof, no weak type inequality, no duality).
- THREE orders: D_T is a two-order algebra; X exists with kappa = exp( - inf_{nu in Rep(D_T)} int log g dnu ) (Hahn-Banach as in Prop. D). All that is needed:
  a lower bound for int log g dnu over nu in Rep(D_T), for all T. SU(2) structure: with G = X/kappa: f' = f + eps z_T G, G' = G - eps conj(z_T) f, |f'|^2+|G'|^2 =
  (1+eps^2)(|f|^2+|G|^2), but G' need not be in the next algebra D_{T'}; it has to be replaced by X' in D_{T'} with |X'| <= kappa' |G'|.
- Vector-valued version: F' = F + eps z_T G a_T, G' = G - eps conj(z_T) <F, a_T>, f = <F,w>. Mountain: a_T in {e_1, e_2}, G' stays in the algebra.

**W6 (13:59 UTC; three orders = (first, last, latest)).** Letters have positions p and times t; words must have leftmost +, rightmost +, latest +. Inserting u at
position p: X_p in A_first(letters left of p) (x) A_last(letters right of p), X_p(0) = 1, small where |f| is close to its maximum.
- Degree 3 words z_s conj z_t z_u (times s < t < u) are allowed iff p_t lies between p_s and p_u. In a "unitary product" construction the coefficient is
  <w_u, A_t^* a_s>; as a function of (u,t) it is a triangular truncation, whose Schur (gamma_2) norm is ~ log N. So bounded operators A_t cannot do it for
  generic positions; outer-function constructions (nonlinear) avoid this for two orders.
- Second order in c: |f|^2 = |f_L|^2 + |f_R|^2 + 2 Re f_L conj f_R; the cross term has no analytic counterpart in the algebra at p, but
  |f|^2 <= 2|f_L|^2 + 2|f_R|^2 and |f_L|^2, |f_R|^2 are real parts of allowed functions. So no obstruction at second order (cost: a factor 2).
- What is needed: functions Q_p in the algebra at p, for every cut p, with |f|^2 <= C + Re Q_p, Q_p(0) = 0 (or an exponential version), propagated by the insertions.

**W7 (14:02 UTC).** (i) CORRECTION of an earlier caveat (checked): the letter model is EXACTLY the limit R -> infinity of the tridisc. Let n_1..n_N in Z_+^3 be R-lacunary in each
coordinate, with three given orders of size, N fixed. If f is in A(D^3), ||f||_inf <= 1, convolve with P(x) = prod_i Fejer_K(n_i.x) >= 0, int P = 1: f*P =
sum_b hat f(sum b_i n_i) prod(1-|b_i|/K) e_{sum b_i n_i} = g(e_{n_1}(x),...,e_{n_N}(x)), g has "letter-analytic" spectrum (R >> K) and ||g||_{T^N} <= 1 + o(1)
by equidistribution. So ||lambda||_{tridisc} -> ||lambda||_{letters}. Hence unbounded constants C_N in the letter model with three orders DISPROVE (a), and
(a) implies that they are bounded. Upper bound in the letter model: C_N^2 <= C N^{2/3} (every pair of letters is ordered in the same way by two of the three orders; Dilworth +
Erdos-Szekeres give subsets of size N^{1/3} on which two orders agree; there use the two-order theorem; greedy partition into O(N^{2/3}) such sets).
Trivial cases: letters that split into boundedly many "two-order" groups (mountain = 2 groups).
(ii) DUAL SCHEME (lower bounds for C_N). Measures mu = h P, |h| = 1, P probability on T^N, with int z_i dmu = c_i and int m dmu = 0 for the other m in S;
then C_N^2 >= sum c_i^2. Adding the P_3-top letter T: if 2 eta nu <= P for some nu in Rep(D_T) (nu = representing measure for the two-order algebra D_T on the old letters), then
P' = P (1 + 2 eta Re( (dnu/dP) conj(h z_T) )) dz_T, h' = h works, with c_T = eta and NO loss of mass. General cost: int Phi(|mu_0|, eta nu),
Phi(a,b) = a if a >= 2b, = b + a^2/(4b) if a <= 2b. So: (a) fails if P_{<T} dominates const * nu_T, nu_T in Rep(D_T), for many T.

**W8 (14:06 UTC; Gamma as a combinatorial exchange number).** Letter model, S_0 = {words of degree 0 with all tops +}. If A in Z^N is an ANTICHAIN for S_0 (a - a' not in S_0 for
a, a' in A) and Phi is supported in A, then |sum_A Phi_a z^a|^2 / ||Phi||^2 is in Rep. With c_i = N^{-1/2}, Phi = 1_A: int |F|^2 dnu = E_{a in A, i} #{ j : a + e_i - e_j in A }
(exchange number K(A)). So Gamma >= sup_A K(A).
- TWO orders: K(A) <= 5. Proof: fix a; for each i let J_i = {j : a+e_i-e_j in A, j <_1 i} (then j >_2 i). For i >_1 k, j in J_i, l in J_k: a+e_i-e_j and a+e_k-e_l are not comparable,
  the P_1-top of e_i-e_j-e_k+e_l is i (+), so the P_2-top (one of j,l) must be j (-): j >=_2 l. So the sets J_i are ordered intervals in P_2, sum (|J_i|-1) <= N.
  The same for j >_1 i. (So this type of measure gives only a bounded Gamma for two orders.)
- THREE orders: the same argument gives only: i > k in P_1 and P_2 => J_i >=_3 J_k for J_i = {j lower than i in P_1, P_2, higher in P_3}. Along chains of the 2-dimensional order only, so
  |J_i| ~ sqrt(N) is not excluded for generic orders. OPEN: is there an antichain A with K(A) -> infinity (then Gamma_3 = infinity), and can it be turned into a complex measure
  mu = hP as in W7 (then (a) is false)?

**W9 (14:09 UTC; second-level constraints for antichains A, three orders).** Moves of type (+i, -j) with j lower than i in P_1, P_2 and higher in P_3; J_i(a) = {j : a+e_i-e_j in A}.
- (star) If i >_1 m, k >_2 m, r in J_m(a), j in J_i(a), l in J_k(a+e_i-e_j), then r <=_3 max_3(j,l) (compare a+e_i-e_j+e_k-e_l with a+e_m-e_r).
  So, roughly, each m is either "P_1-monotone" or "P_2-monotone"; if the sets J_i did not change under one move this would give average |J_i| = O(1), i.e. K(A) bounded also for
  three orders. But the sets do move: for a' = a+e_i-e_j in A with i >_1 m and i >_2 m, every r' in J_m(a') satisfies r' >=_3 r for every r in J_m(a) with r >_3 j
  (compare a'+e_m-e_r' with a+e_m-e_r). This is an order relation between elements, not an inclusion of sets. NOT decided.
  Proof of (star), checked: D = e_i-e_j+e_k-e_l-e_m+e_r. In P_1 and in P_2 the top of D is i or k (j < i, l < k in both; m <_1 i, m <_2 k; r < m in both), not cancelled, positive.
  In P_3 the top is among j, l, r; if r >_3 j and r >_3 l it is r, positive, so D is in S_0, which is excluded for an antichain.
- If the letters split into g groups on each of which two of the three orders AGREE, then C_N^2 <= e g (W5 on each group, then Cauchy-Schwarz over the groups). Groups on which two
  orders are REVERSED are not covered by this: with the third order they are still a three-order problem.

**W10 (14:18 UTC; K(A) IS BOUNDED for three orders, checked by hand once).** Claim: if A in Z^N is a finite antichain for S_0 (three orders), then the number of ordered pairs
(a,b) in A x A with b-a = e_i-e_j, i != j, is <= 12 N |A|. Hence K(A) <= 13, and measures of the type |sum_A z^a|^2 cannot show Gamma_3 = infinity.
Proof. Every pair i,j with e_i-e_j not in S_0, -S_0 has, up to exchanging i and j, exactly one order P_k with i <_k j while i > j in the two other orders ("type k"). Count the edges
a -> b = a+e_i-e_j of type 3 (i > j in P_1, P_2; i <_3 j). For fixed (a,i) let j_0 be the P_3-lowest j with a+e_i-e_j in A, type 3. Edges with j = j_0: at most N|A|. Let the edge have
j != j_0, put b' = a+e_i-e_{j_0} = b+e_j-e_{j_0} in A. Let l be any index of type 3 with b-e_i+e_l in A, l <_3 j. Then b'-(b-e_i+e_l) = e_i+e_j-e_{j_0}-e_l: its top in P_1 and in P_2 is i
(+), its top in P_3 is j (+): it is in S_0, impossible in an antichain. So j is the P_3-lowest index of its kind for (b,i): again at most N|A| edges. Total 2N|A| for each type, 6N|A| edges, 12N|A|
ordered pairs. QED
- Also: Gaussian measures with covariance I+M, M >= 0 entrywise, that lie in Rep: M is supported on a graph where one of the three top letters always has degree <= 4 (Hall), so the graph is
  4-degenerate, chromatic number <= 5, ||I+M|| <= theta(complement) <= 5. Bounded too, for every number d of orders (bound O(d)).
- These two facts point to Gamma_3 < infinity in the letter model. NEXT: an analytic version for all nu in Rep and all weights c.

**W11 (14:30 UTC; CONSTRUCTION that may give C_N <= C for three orders. NOT YET VERIFIED, outline only).** Model (first, last, latest): letter i has position x_i and time i; uniform weights c_i.
Test function f = sum_i c_i z_i P(x_i, i), P(x,i) = exp(-G(x,i)), where G(x,i) = sum over dyadic time intervals J inside [1,i-1] of g^L_J(x) + g^R_J(x);
g^L_J(x) is "first"-analytic (leftmost letter +) in the letters of J at positions < x, g^R_J(x) is "last"-analytic in the letters of J at positions > x. Then z_i P(x_i,i) has only words of S.
Wanted properties of g: (i) g^L_J(x) increases with x with increments in a sector |Im| <= C Re, same for g^R_J in the other direction; (ii) DOUBLING: sup_x |g^L_J|+|g^R_J| <= C min_x Re(g^L_J+g^R_J);
(iii) Re(g^L_J+g^R_J)(x) >= (M_J/(B a_J))^m with M_J = sup_I |sum_{i in J, x_i in I} c_i z_i| (RAW sums), a_J = |J|^{beta}, 0 < beta < 1/2, m large; (iv) sum_J g_J(0) <= 1/4 (needs 2^k 2^{-km(1/2-beta)}
summable, so m > 2).
Then: Psi_i = sum_{J in [1,i-1]} (size of J) is increasing in i, |P(.,i)| and its variation in x are <= C(1+Psi_i) exp(-c Psi_i), the raw maximal sum up to time i-1 is <= C B Psi_i^{1/m} (dyadic
decomposition of [1,i-1]), and Abel summation in time gives |f| <= sum_i C B exp(-c' Psi_i) min(1, Delta Psi_i) <= C(m,B) for EVERY point z. The coefficient of z_i is c_i P^(0) >= c_i/2.
Candidate for g^L_J(x): sum over dyadic position intervals Q left of x of (h_Q)^{1/2}, h_Q = (1+iH_first) of a positive polynomial of degree 2m in F_Q and the second-level iterated sum A_Q
(Levy area); the square root gives the sector; doubling should follow from the rough-path (Lyons) extension theorem: iterated sums of all levels are controlled by levels 1 and 2 on dyadic
subintervals. General three orders: P_1-analytic cut-offs from letters {y < y_i, t < i}, P_2-analytic ones from {x < x_i, t < i} (their product lies in D_i).
TO CHECK: every one of these points, in particular doubling, single letters, and general orders (two different position orders).

**W12 (14:35 UTC; details of W11 for (first, last, latest) = P_1, P_2 REVERSED; went through once by hand, needs a second reading before it is a claim).**
Sizes: |Q| = sum_{i in Q} c_i^2 (total 1). Trees: an interval is split as Q^- + {one letter} + Q^+ with |Q^-|,|Q^+| <= |Q|/2 (handles arbitrary weights). Time tree: J; for each J a position tree Q_J of its letters.
Exponents: 1/3 < beta < beta_1 < 1/2, m even with m(1/2-beta_1) > 1 (e.g. .4, .45, m = 24).
- Generalized iterated sums S_alpha(Q) = sum_{i_1<...<i_r in Q} prod c^{|alpha_j|} z^{alpha_j^+ - alpha_j^-}, alpha_j in N^2 minus 0, level |alpha| = sum |alpha_j|. N_Q = max(|F_Q|, |S_{+-}(Q)|^{1/2}, |S_{(2,0)}(Q)|^{1/2}, |Q|^{1/2}).
- Extension lemma: |S_alpha(Q)| <= C ( sup_{Q' in Q} N_{Q'} (|Q|/|Q'|)^beta )^{|alpha|} for all levels <= 2m: levels 1, 2 by definition, level n >= 3 by splitting down the tree, sum over depth j of |Q'|^{beta n}, beta n > 1.
- u_Q = |F_Q|^{2m} + |S_{+-}|^m + |S_{(2,0)}|^m, h_Q = |Q|^m + (1+iH_first) u_Q is a combination of S_alpha of level 2m; N_Q^{2m} <= Re h_Q <= |h_Q| <= C (sup ...)^{2m}; E: h_Q(0) <= C |Q|^m.
- g^L_J(x) = sum_{Q in Q_J, Q < x} h_Q^{1/2} / (B |Q|^{beta_1})^m, g^R_J(x) the same with H_last and Q > x. psi_J = sum_{Q in Q_J} (N_Q/(B|Q|^{beta_1}))^m.
  Upper: sum_Q |h_Q|^{1/2}/(B|Q|^{beta_1})^m <= C psi_J (geometric gain beta_1 - beta). Lower: for every x that is not the position of a letter of J, Q containing x is the union of the off-path nodes, N_Q <= C sum N_{off-path},
  so Re(g^L_J+g^R_J)(x) >= c psi_J (DOUBLING). Mean: sum_{J,Q} |Q|^{m(1/2-beta_1)} B^{-m} <= C B^{-m}.
- Then W11 gives |f| <= C B at every point and hat f(z_i) = c_i rho_i, rho_i in [1/2,1].
**General three orders: MAJORITY rule.** z_l Y1 Y2 Y3 has only words of S if Yk is P_k-analytic in letters that are below l in the two other orders. So l can be cut off by every letter i that is below l in at least
two of the three orders; of two letters exactly one sees the other (majority tournament). For reversed P_1, P_2 the tournament is the order P_3. In general it has cycles (Condorcet). Raw sums are used in the cut-offs, so cycles are
not a problem of definition. OPEN: the summation argument (doubling, Abel summation) for non-transitive tournaments; then ties (dyadic blocks) for the full question (a).
