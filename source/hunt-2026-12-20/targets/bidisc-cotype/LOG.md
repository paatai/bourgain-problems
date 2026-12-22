# LOG - P047, cotype of A(D^2)^* (constructor, 22 December 2026)

Times are UTC. Stop: 19:00 UTC at the latest.

## 07:09 Start
- Read EXTENSION.md, ATTACK_PROTOCOL.md, the sheets P045, P046, P047, P031, and the earlier sweeps (lit/L15.md, lit/X2.md on P047).
- Known before this attack (from the sweeps):
  - Bourgain, Trans. AMS 286 (1984) 313-337, Section 6, Problem 1: the same two questions; remark: cotype-2 inequality for
    elements sum x_a (tensor) y_a with y_a in a fixed reflexive subspace of A(D)^*.
  - Xu, Illinois J. Math. 37 (1993): L^1(T^d)/H^1(D^d) is a GT space of cotype 2 (dual of the LARGER space Q(T^d)); does not
    decide P047, because A(D^2)^* is a quotient of Q(T^2)^*.
  - Kislyakov 1995: Grothendieck's theorem for the bidisc algebra is open.

## 07:10-08:30 Step 1, openness
Read (place in brackets), downloads in refs/ or in ../tridisc-multipliers/refs/:
- Bourgain, Asterisque 131 (1985) 279-298: the quotation of the sheet; weak sequential completeness of A(D^2)^* is known
  (so no infinite-dimensional c_0; the question is local).
- Bourgain, Trans. AMS 286 (1984) 313-337 (text partly garbled): Section 6, Problem 1; Remark after (5.2); Cor. 4.2, 4.3, 4.6, 4.7;
  Thm 5.1; Lemma 6.5.
- Kislyakov, Algebra i Analiz 7:1 (1995) 62-91: p. 64 (Grothendieck's theorem for the bidisc algebra is "one of the main
  questions", unknown); p. 65 criterion (*) and property (**).
- Kislyakov, survey Algebra i Analiz 3:4 (1991), Section 4.3, and ESI preprint 711, Section 11: there are X_1, X_2 in C(T) with
  X_i^* GT of cotype 2 such that the injective tensor product of X_1, X_2 contains a complemented l_1. So the dual (a projective
  type tensor product) contains c_0, and no purely formal argument "GT cotype 2 is stable under projective tensor products"
  can answer the question.
- Xu, Illinois J. Math. 37 (1993) (web text): L^1(T^d)/H^1(D^d) GT of cotype 2; other space than ours.
- Bourgain-Davis, Trans. AMS 294 (1986) 501-515: direct proof that L^1/H^1_0 has cotype 2.
- arXiv:2609.31542 (unrefereed, proofs AI-generated according to the authors): L_1 modulo a subsequence of the Haar system has
  cotype 2. One-parameter martingale model of our problem.
- arXiv:2612.01294 (draft): Hardy quotients of subdiagonal algebras; does not cover H^infty(D^2).
**Outcome: nothing read settles (a) or (b). Both questions stay OPEN as far as I could see.**

## 08:30-09:45 Step 2, notes A (reformulations; not yet audited line by line)
Notation: Q = Z_+^2, K = double Riesz projection onto -Q, Z = A(D^2)^perp in L^1(T^2) = functions with spectrum outside -Q.
The norm of f in L^1/Z depends only on Kf. Z is a module over H^infty(D^2).
- Weighted projection form (this is what Bourgain-Davis and arXiv:2609.31542 use in one parameter): let w>0, let Pi_w be the
  orthogonal projection of L^2(w) onto the closure of the polynomials with spectrum in -Q, and P_w f = w Pi_w(f/w). Then P_w is
  linear, kills Z and P_w f - f is in Z. If F(eps) are almost optimal lifts of sum eps_j f_j and h = E|F(eps)|, one wants
  int (sum |P_w f_j|^2)^{1/2} <= C int h for some majorant w >= h, int w <= C int h.
  If w = |W|^2 with W cyclic in H^2(D^2), then P_w f = W K(f/W).
- "Claim p>1": if 1<p<infty, G in L^p(T^2; L^1(Omega)) and KG = sum eps_j F_j, then
  ||(sum|F_j|^2)^{1/2}||_p <= C_p ||G||_{L^p(T^2;L^1_eps)}. Route: Bourgain-Davis in x (gives R_-^x G in L^p(L^q_eps), q<1), then a
  sharp-function argument in y for functions a(y,eps) in L^p(L^q_eps) whose Riesz projection is a Rademacher sum (outer
  truncation tau with |tau| = min(1,t/|a|), S = R_-(tau a) + R_-((1-tau)S), Khintchine-Kahane, subharmonicity).
  Note: K itself is NOT bounded from L^2(L^1_eps) to L^2(L^q_eps) (it does not map L^1(T^2) to L^0); the Rademacher structure of KG
  is used in an essential way.
- Consequence: cotype-2 inequality for families for which h has a majorant |Phi|, Phi cyclic in H^1(D^2), int|Phi| <= C int h
  (for example product majorants u(x)v(y)).
- Obstacle: a general h in L^1(T^2) has no such majorant.

## 10:00-10:25 Notes B (which weights are bad)
- Test weight: h(x,y) = v(x-y), v = (1/delta) 1_{|t|<delta}. If |Phi| >= h with log|Phi| having spectrum in Q u -Q
  (Phi outer), then averaging log|Phi| over the rotations (x+s,y+s) gives a constant, so int log|Phi| >= log(1/delta) and
  int |Phi| >= 1/delta. So outer majorants fail completely for diagonal strips, although int h = 2.
- For weights v(x-y) the weighted projection Pi_w splits into the projections of L^2(T,v) onto polynomials of degree <= k,
  k >= 0 (orthogonal polynomials on the circle for the weight v), coupled by w^{-k}.
- One band is harmless: C_{[0,N]}(T)^* has cotype 2 uniformly in N (split [-N,0] smoothly into neighbourhoods of the two ends
  with multipliers bounded on L^1 and use L^1/H^1_0 at each end). The same works for boundedly many scales. For the full cone
  the splitting into the two edges is a homogeneous multiplier (isotropic Calderon-Zygmund operator), unbounded on L^1.

## 10:30-10:45 Notes C: a reduction for functionals with lacunary homogeneous degree (new candidate result)
Coordinates zeta = z/w: phi in A(D^2) is phi = sum_k w^k p_k(zeta), p_k in P_k (analytic polynomials of degree <= k).
Candidate theorem: for lacunary Lambda, the functionals f = sum_{k in Lambda} w^{-k} f_k(zeta) in A(D^2)^* satisfy the cotype-2
inequality. (Direction (0,1) instead of (1,1) is in Bourgain's remark after (5.2); direction (1,1) is where outer majorants fail,
see Notes B.)
- By rotation averaging the weight depends only on zeta: h(zeta) = E_{eps,s} |F(eps; zeta, e^{is})|.
- In L^2(T,1/h) the problem decouples over k. Single band statement (S), uniform in N and in the weight h: if
  P_{[-N,0]}F(eps) = sum eps_j f_j then there are lifts psi_j with sum_j int |psi_j|^2/h <= C int (E|F(eps)|)^2/h.
- Dual form (S'): q_j in P_N, sum int |q_j|^2 h <= 1 ==> there are U_eps in P_N, E eps_j U_eps = q_j, int sup_eps|U_eps|^2 h <= C.
- Fejer-Riesz: sum|q_j|^2 = |O|^2, O polynomial of degree N without zeros in D; q_j/O lies in the model space
  H^infty n B conj(H^infty), B = O^*/O a Blaschke product. So (S') follows from the uniform statement
  (S''): the Rademacher lifting property for K_theta^infty = H^infty n theta conj(H^infty_0), constant independent of theta.
  Related literature: Kislyakov-Zlotnikov (K-closedness for coinvariant subspaces; "Interpolation for intersections of
  Hardy-type spaces"). To be read.
- Still needed: the coupling with the other degrees k not in Lambda (statement (L): extension of (p_k)_{k in Lambda} to a bounded
  function in A(D^2)).

## 10:45-10:55 Notes D (single band with weights; peak-bulk model)
- Read Kislyakov-Zlotnikov, arXiv:1903.09959 (Israel J. Math. 239 (2020)), Theorem 2.1: K-closedness of (C_p n D_p, C n D) in (L^p, L^infty)
  if a projection P onto C^perp is bounded on L^q, of weak type (1,1), and P(D^perp) in D^perp. Covers H^p(T^2) and K_theta, no weights;
  Section 2.2.4: for D = F conj(H^infty), F unimodular and general, they say the question is open/difficult.
- Reduction: if (H^2(h), H^infty) were K-closed in (L^2(h), L^infty(T^2)) uniformly for a class of weights h that majorises L^1(T^2) with
  comparable integrals, then A(D^2)^* would have cotype 2 (truncate sum eps_j phi_j at level t, subgaussian tails). But this weighted
  K-closedness FAILS, already for weights h(z/w), by Bourgain's Lemma 6.5 (homogeneous polynomials of lacunary degrees): it would give
  psi_j near phi_j with sum |psi_j|^2 <= C, against ||sum|psi_j||| >= c n eps. So a proof has to use the Rademacher structure
  more cleverly than by scalar truncation, or the statement is false.
- (S) is equivalent (minimax) to the lifting property for K_B^infty, B finite Blaschke product, uniformly in B.
- Test family: zeros of B at height eta/N over the points i/N, eta << 1. In the limit K_B^infty becomes
  {c : ||c||_infty <= 1, eta ||Hc||_infty <= 1} (H = Hilbert transform). Its dual is the sum space with the K-functional norm
  K(s,f; L^1, H L^1) = inf{ ||a||_1 + s ||b||_1 : f = a + Hb }, s = 1/eta.
  QUESTION (K1): do the norms K(s,.; L^1, H L^1) have cotype 2 uniformly in s >= 1? A negative answer should give a counterexample to
  P047(b); a positive answer is a necessary step for a proof.

## 10:55-11:45 Notes E
- Lemma 6.5 of Bourgain refutes weighted K-closedness (and k_p < infinity), but NOT the weaker criterion
  (WI_q): for every weight h there is a majorant h~, int h~ <= C int h, with
  inf{ int |f-u|^2 h : u in A(D^2), |u| <= 1 } <= C int |f|^q h~ for all f in A(D^2), some q > 2.
  (WI_q) implies the lifting property for sum eps_j phi_j, hence GT and cotype 2 (Kislyakov's criterion (*)).
- Matrix-martingale picture: for P_N in L^2(h) (or K_beta in L^2(nu)) an interval communicates with its complement through a state
  of dimension about 2 (kernel (1 - conj(beta(xi)) beta(zeta))/(1 - conj(xi) zeta), so |kernel| <= 2/|zeta-xi| for every h).
  For state dimension 1 the change of measure b^2/w makes the weighted projection a martingale transform (arXiv:2609.31542) and
  Bourgain-Davis applies. For state dimension 2 this is not available. (S) is the first unsettled case.
- Next: numerical test whether the "strong" form of (S), Pi: L^2(h;L^1(Omega)) -> L^2(h;L^q(Omega)), q<1, can be uniform in h, N.

## 11:45-12:xx Notes F (single band (S): use of Clark measures)
Setting: beta finite Blaschke, nu isometric for K_beta (int |v|^2 dnu = int |v|^2 dm on K_beta), nu discrete = Clark measure of
Theta = beta b, C(g nu)(zeta) = int g(xi)/(1 - conj(xi) zeta) dnu(xi), C(nu) = 1/(1-Theta).
- Projection: Pi y = C(y nu) - beta C(conj(beta) y nu), y in L^2(nu).
- Norming: int_{Theta in A} |f|^2 dm = |A| ||f||^2 for f in K_Theta (Aleksandrov disintegration). So it is enough to bound
  Pi y on E = {|1-Theta| >= 1/2}, where C(nu) is bounded. So (S) follows from a Bourgain-Davis inequality for the Cauchy transform,
  C: L^2(nu; L^1(Omega)) -> L^2(m|E; L^q(Omega)), q < 1.
- Exact identity for every positive density rho: int |C(g nu)|^2/|C(rho nu)|^2 dm = int |g|^2/rho dnu / int rho dnu.
  With rho = 1 + |y_eps|/Lambda it gives int |Pi y_eps|^2/|C(rho_eps nu)|^2 dm <= 4 int |y_eps| Lambda dnu; what is missing is that
  C(|y_eps| nu/Lambda) is bounded on most of the mass of sum|v_j|^2 dm (local constants of size log can spoil this).
- Good-lambda with the Hardy-Littlewood function of nu fails by a logarithm (M: L^2(nu) -> L^2(m|E) is unbounded in general).
- Other subclass: elementary tensors a_j (x) b_j. For u: E -> l^2 of norm 1,
  E||sum eps_j a_j (x) b_j|| >= c (sum ||a_j||^2 ||u b_j||^2)^{1/2} because E (x) l^2 = L^1(l^2)/H^1_0(l^2) has cotype 2.

## 11:54-12:20 Notes G (numerics for strong (S); matrix-martingale plan)
- num/strongS.py, num/strongS2.py (NOT a proof): maximised R(H,h) = sum_x (sum_y H(y)^{2-q}|Pi(x,y)|^q)^{2/q} over H, h, for
  Pi = projection onto degree <= N in L^2(h). q = 0.5: 2.22, 2.42, 2.61, 2.41, 2.47 for N = 4, 8, 16, 32, 64 (saturates).
  q = 0.8: 2.63, 3.16, 3.63, 4.14, 4.65 (slow growth, as expected before saturation, HLS exponent 1-q = 0.2).
  So the strong form of (S) is plausible, uniformly in h and N, with constant depending on q.
- Structure to use: V subspace of L^2(X), X with a dyadic tree, B_I = V|_I minus V_I (V_I = elements supported in I), dim B_I <= r.
  Then B_I|_J is contained in B_J for J in I, M_n = sum over I in D_n of B_I increases, E_n = projection onto M_n preserves V.
  Doob: ||sup_n |E_n f| ||_2 <= 2 ||f||_2 for every r (UU* = U + U* - D argument).
- Pigeonhole lemma: T contraction with off-diagonal ranks <= r; if |T(x,y)|^2 >= R p(x)P(y) on a set of p x P measure >= c then R <= C(c) r.
- Plan: (1) maximal inequality with absolute values inside, (2) BD inequality for rank r, (3) transfer from the tree to P_N in L^2(h).

## 12:30-13:xx Notes H (new idea: tensors of finite rank, one weight in y for all x)
- Step 1 (x variable). F(eps;x,y) lift of sum eps_j f_j, u(x) = E int |F| dy, Psi(x) outer with |Psi| = u + lambda,
  a = Psi^{1/2} R_-^x (Psi^{-1/2} F). Bourgain-Davis with Omega' = (eps, y; v(y)dy) gives, for EVERY probability density v on T_y,
     int |Psi|^{-1} || a(x,.)/v ||^2_{L^q(Omega x v dy)} dx <= C_q int u,   C_q independent of v.
- Step 2 (y variable, x fixed): a(eps;x,.) = sum eps_j f~_j(x,.) + (analytic in y, mean 0). If f~_j(x,.) = alpha_j(x) b_j(.) with b_j
  independent of x, ONE weight v = average of nice majorants of |B_j| works for all x, and a truncation at height T = poly(n) gives
     || a(x,.)/v ||_{L^q(Omega x v)} >= c (sum |alpha_j(x)|^2)^{1/2}   when 1-q = 1/log n (the loss is T^{1-q}).
- Consequence (to be written carefully): E || sum_{j<=n} eps_j a_j (x) b_j ||_{A(D^2)*} >= c/log n (sum ||a_j||^2 ||b_j||^2)^{1/2};
  more generally rank(f_j) <= k gives loss log(nk). Qualitative corollary: n normalised functionals of rank <= k whose signed sums are
  bounded by C satisfy n <= C'(log k)^2. The general case fails because the weight v_x(y) must depend on x (diagonal strips).
- To do: try to remove the logarithm for elementary tensors.

## 12:45-12:52 Notes I (elementary tensors WITHOUT logarithm - sketch, to be verified line by line)
CLAIM (Theorem E): E||sum eps_j a_j (x) b_j||_{A(D^2)*} >= c (sum ||a_j||^2 ||b_j||^2)^{1/2} for all finite sequences a_j, b_j in A(D)*.
Normalise ||b_j|| = 1, lambda_j = ||a_j||, sum lambda_j^2 = 1, M = E||...||.
1. Fixed weight in y: v = sum lambda_j^2 |B_j| (B_j lifts, ||B_j||_1 <= 2), G = analytic completion of v^{1/2} (Re G >= 0), w = |G|^2 >= v,
   int w <= 2 int v.
2. x-projection + Bourgain-Davis with Omega' = (eps, y; w dy): int_x || a(x,.)/w ||_{L^q(Omega x w)} dx <= C_q M.
3. For each fixed x: a = sum eps_j alpha_j b_j + (analytic in y). Claim: || a/w ||_{L^q(Omega x w)} >= c sum_j lambda_j |alpha_j| for q close to 1.
   Dyadic level J = {j : |alpha_j| ~ 2^m lambda_j}, K = 1/sum_J lambda_j^2; enough: >= c 2^m K^{-1/2-eta}, eta < 1/2.
   Remove j not in J by averaging two sign changes. Optimal lifts of (lambda_j b_j)_J in L^1(l^2)/H^1_0(l^2): kappa_J, dual phi_j.
   Scalar analytic cutoffs: rho^{(R)} (small where kappa_J > R w), tau_eps (small where |a_eps| > T w), built from functions with values in
   a sector (powers of analytic completions of L^2 functions), so 1 - rho, 1 - tau are small in L^2(w) in the mean.
   Test function rho^{(R)} U_eps tau_eps, U_eps one-variable Rademacher lifting of (phi_j). Choose R >= K^C at a level where the tail is good.
4. int_x |alpha_j| dx >= ||a_j|| gives c <= C M.

## 12:52-12:59 Notes J (full proof of the tensor theorem worked out on paper; to be written in CONSTRUCTOR.md)
THEOREM T. f_1,...,f_n in A(D^2)*, each f_j a sum of at most k elementary tensors a (x) b, a, b in A(D)*. Then
   (sum ||f_j||^2)^{1/2} <= C log(2k) E|| sum eps_j f_j ||,   C absolute. (k = 1: absolute constant.)
Ingredients: (BD) P_- : L^2(T;L^1) -> L^2(T;L^q), norm <= C/(1-q); (L2) one-variable Rademacher lifting in H^infty;
(CF) for f >= 0, G in H^2 with Re G > 0: int |G_f|^s |G|^{2-s} <= C int f^s |G|^{2-s}, s = 7/4 (from Re(F^s G^{2-s}));
cutoffs rho = 1/(1+z), z = (G_{kappa^{1/2}}/(R^{1/2} G))^{1/2}, Re z >= 0, so |rho| <= min(1,1/|z|), |1-rho| <= min(1,|z|), Re rho >= 0.
Dichotomy with the optimal lifts of (alpha_j b_j)_J: Case I (small tail: test functions lambda_j p^{-1/2} psi_j), Case II (big mass at level R:
dual extremal functions phi_j).
Constant independent of k would be exactly P047(b), because finite rank functionals are dense.

## Notes K (13:0x) General form of the theorem, all steps re-derived; this is what goes into CONSTRUCTOR.md
DEF. f in A(D^2)* is (r,K)-dominated (1<r<oo) if f(g) = int int g psi dnu(y) dm(x), nu probability, int ||psi(x,.)||_{L^r(nu)} dm(x) <= K||f||.
     a(x)b: K=1. rank <= k: K <= k^2 (Auerbach). |psi| <= K||f|| u(x)V(y): fine.
THEOREM 1. all f_j (r,K)-dominated => (sum||f_j||^2)^{1/2} <= C_r (1+log K) E||sum eps_j f_j||.   (Constant free of K <=> P047(b).)
THEOREM 2. 1<p<oo: K H(eps) = sum eps_j F_j => ||(sum|F_j|^2)^{1/2}||_{L^p(T^2)} <= C_p || E|H| ||_{L^p(T^2)}. (New short proof with the same cutoffs.)
CUTOFF LEMMA. G in H^2, Re G>0, w=|G|^2. X>=0, int Xw<oo, level T: f=|G|(X/T)^{1/2} 1_{X>T}, z=(G_f/G)^{1/2} (Re z>=0), Z=|z|^2,
   theta=1/(1+z), rho=(1-(z/(1+z))^4)^4. |rho|<=C min(1,T/X), |theta|<=min(1,(T/X)^{1/4}), Re theta >= (1+Z^{1/2})^{-2}, |1-rho|<=C min(1,Z^2),
   int Z^{7/4} w <= C int_{X>T} (X/T)^{7/8} w   [from int Re(G_f^{7/4} G^{1/4}) >= 0].
ONE LEVEL. kappa = optimal lift of (c_j)_J in L^1(l2)/H^1_0(l2), D(s)=int min(kappa, s w).
   (M) sup_{s>=s0} (s0/s)^{1/16} D(s) >= c p^{1/2}, s0=(C1 K)^{r'}/p. R = near-maximiser => D(s) <= 2 (s/R)^{1/16} D(R), s>=R.
   test function U_eps theta[R] rho[LR] tau_eps[T], T = C R^4.
x-dependence of K_j(x): vector-valued Bourgain-Davis in L^{1/2}(lambda^2; L^r(V_j)).

## 13:14-13:20 CONSTRUCTOR.md and NOTE.md written (Theorems 1-3). Frozen by the coordinator at 13:23 (sha256 abf176d7...).
Imprecise wording noticed afterwards (no effect on any proof), to be entered only if the coordinator agrees:
- introduction, last paragraph: "functionals of finite rank are dense" should read "by Fejer means (Section 4.0) it is enough to consider functionals of finite rank"
  (finite-rank functionals are norm dense in L^1/A(D^2)^perp, not in all of A(D^2)^*);
- 8.3, third item: in ESI 711 the set is E = Z_+ u {-2^n : n >= 0}, not n > 0.

## 13:23-13:27 SHEET-TEXT.md written; Kislyakov, Trudy MIAN 155 (1981), read on page images pp. 87-90 (copy in the refs of the neighbouring target):
Theorem 4 (p. 87) = coefficients of f in A(D^2) can dominate any l^2 sequence; Lemma 4; proof = weak type in one variable, outer function in the other.

## 13:27-13:38 SHEET-TEXT.md and first version of papers/p047-cotype-dual-bidisc-algebra.{tex,pdf} (16 pages). Coordinator informed 13:38.
Bourgain 1985, Prop. 7 (p. 284) credited: elementary tensors e^{-imx} (x) b_m, one per m.

## 13:38 Notes L (the logarithm; STRIP THEOREM, sketch - not yet verified line by line)
Claim: F(eps) represents sum eps_j f_j, E||F(eps)||_1 <= 2M, F(eps) supported in {|x-y|<delta}, and f_j has a representing function F_j with
|F_j| <= K ||f_j|| delta^{-1} 1_{|x-y|<delta}. Then (sum ||f_j||^2)^{1/2} <= C (1+log K) M, C independent of delta (rank ~ 1/delta is unbounded).
Sketch: 1. u(x)=E int|F|dy, |Psi| = u + P_delta*u + M, z_y=(1-delta)e^{iy}, m_eps^Psi(y) = int Psi^{-1/2}(t) F(eps;t,y) dt; F = F^(1)+F^(2),
F^(2)(x,y) = Psi^{1/2}(x) P_delta(x-y) m_eps^Psi(y).
2. F^(2) represents g -> int m_eps^Psi(y) Psi^{1/2}(z_y) g(z_y,e^{iy}) dy. z_y analytic in y => Z-part gives H^1_0(y) => F^(2) represents sum eps_j f_j^(2);
g -> g(z_y,y) contraction A(D^2) -> A(D) with isometric section => ||f_j^(2)|| = || m_j^Psi Psi^{1/2}(z_.) ||_E; cotype 2 of A(D)*: OK without log.
3. Psi^{-1/2}F^(1) has x-mean 0 for every y; R_-^x of it is <= C delta |x-y|^{-2} int|Psi^{-1/2}F(t,y)|dt for |x-y|>=2 delta.
4. moving weight w_x = |G_{sqrt(v_x)}|^2, v_x(y) = c delta^{-1}(1+|x-y|/delta)^{-3/2}; Bourgain-Davis localised to arcs of length delta.
5. fixed x: Prop. 4 with w=w_x=V_j; int N <= C K Lambda as in Section 5.
Extensions: z_y=(1-delta)e^{ipy}; antidiagonal strips {|x+y|<delta} by Cor. 3.1 (outer majorant P_delta(x+y)); convolution type phi_j(x+y): copy of A(D)*, absolute constant.
Heuristic: loss in (4.3) for the frozen weight is real for the method: F=eps_1 P_delta(x-y), int S ~ min(1/(1-q), log(1/delta)).

## 13:58 CHANGES.md written (two wording corrections; frozen text untouched).
## 14:00-14:40 Notes M (strip theorem now with hypotheses ONLY on the f_j; all steps re-derived on paper)
THEOREM 5. b inner, b(0)=0 (e.g. b=e^{iy}), 0<delta<=1, |F_j(x,y)| <= K||f_j|| delta^{-1} 1_{|e^{ix}-b(y)|<delta}  =>  (sum||f_j||^2)^{1/2} <= C(1+log K) E||sum eps_j f_j||, C absolute.
Key new points: (1) |Psi| = 1+u/U with U = M + kappa_delta*u (only the structure of u BELOW scale delta is equalized), so averages of |Psi| over arcs >= delta are <= C, hence
T_Psi g = Psi^{-1/2}(x) Psi^{1/2}(z(y)) g(z(y),y), z=(1-delta)b, is bounded on H^infty(D^2): f_j^(2) = T_Psi^* f_j lives on a copy of A(D)^* => cotype 2 without loss, for ANY lifting F(eps).
(2) f_j^(1): R_-^x(Psi^{-1/2}F_j^(1)) decays like delta/|x-b(y)|^2. (3) moving weight w_x(y) = c delta^{-1}(delta/|1+delta-b(y)e^{-ix}|)^{3/2} = |G_x|^2, G_x analytic in y, Re G_x>0.
(4) int S dx <= CM/(1-q): local part by Lemma 1 on arcs of length delta, far parts by Hoelder with the factor d(x,y)^{-(1-q)/4}.
THEOREM 4 (short, uses Theorem 3 with p=2): if E|F(eps)| <= |Phi_0/p|^2, Phi_0^{+-1} in H^infty(D^2), p in A(D^2), then f_j = psi_j + G_j with int(sum|psi_j|^2)^{1/2} <= C int|Phi_0/p|^2
and G_j in (pA(D^2))^perp, E||sum eps_j G_j|| <= C int|Phi_0/p|^2. For p = e^{ix}-z(y), z analytic: (pA)^perp = A(D)^* => majorants V(y)P_{z(y)}(x) are good with an absolute constant.
Remark: (a) would follow if for every common density w the class |F_j|<=K||f_j||w had a constant o(sqrt K) uniformly in w (take w = average of the |F_j|, K = 2n).

## Notes N (14:45 UTC): CONSTRUCTOR-2, version 1 written; better version planned

- CONSTRUCTOR-2.md version 1 is complete (copy in /tmp/CONSTRUCTOR-2-v1.md). Numbering there: Theorem 4 = strips, Theorem 5 = majorants with an analytic pole (in Notes M the numbers are exchanged), Proposition 6 = loss for n=1.
- Lemma 6 (one weight for all functions, after the referee's EASY-VERSION, Prop. E) replaces Proposition 4 in the strip proof.
- num/check_strips.py: identities (3.4), (3.7) and boundedness of the ratios in (3.8), (3.10) as delta -> 0 (sanity check only).
- Better version: LOCALISATION. For an arbitrary density w_x(y) (mass <= 1 for each x, regular at scale delta in x) and iint |F_j|^2/w_x <= K^2 ||f_j||^2:
  Lambda <= C(1+log K) M + 2 (sum ||(eta f_j) o P_delta||^2)^{1/2}, eta in H^infty, |eta| <= C, (P_delta g)(x,y)=g((1-delta)e^{ix},y).
  Proof: kernel of (1-P_delta)R_- is O(delta/|s|^2) for |s|>delta, so only the total mass of the moving weight is needed (no Hoelder trick, no Helson-Szegoe).
  Then: dyadic bands in x cost C M each (referee's Remark D); graph parts: g -> g(z(y),y) for b inner; for conj(b) use test functions e^{iNx} theta(y), N ~ 1/(L delta).
  Result: strips around the graph of b AND of conj(b) (diagonal and antidiagonal), constant C(1+log K).

## Notes O (14:53-15:00 UTC): CONSTRUCTOR-2.md, version 2

* Version 2 is assembled and was re-read once completely, every inequality checked again against Lemma 1, Lemma 3 of the frozen text. No gap found by me. Not audited.
* Theorem 4 is now a localisation statement for arbitrary conditional densities varpi_x(y) that are regular in x at the scale delta; Corollary 4.1 covers strips around graphs of inner functions b AND of their conjugates (diagonal and antidiagonal strips), constant C(1+log K), independent of delta.
* Lemma 7: each dyadic x-scale costs an absolute constant.
* num/check_strips.py adapted to the operator (1-P_delta)R_- and to both signs; identities correct up to the discretisation error, ratio (3.5) is 0.64-0.75, ratio (3.7) stays below 0.63 as delta -> 0.

## Notes P (22 December 2026, 15:09-15:21 UTC): corrections after the final audit

- All corrections asked for by AUDIT.md (14:49 UTC) are in the paper and in SHEET-TEXT.md. List of places: CHANGES.md. CONSTRUCTOR.md was not touched.
- Sources read again at the cited places (page images): Kislyakov 1987 (all), 1991 (pp. 1, 68, 70, 71, 74, 75), 1995 (pp. 62, 64-66); Dechamps-Gondim (pp. 171, 175-180).
  Pisier 1992 only as OCR; metadata from Crossref. Kislyakov 2000: only the abstract on the publisher's page.
- New mathematical text in the paper that the auditor has not seen in this form: Section 4.6 (one functional) and the example for the sharpness of Lemma 1 in Section 7.
  Both write out remarks of the audit. The sentence in Section 1.5 on what the method of Kislyakov (1987) gives for elementary tensors is stated without proof (proof: audit/EASY-VERSION.md, Remark G).
- Label: audited, not independently reconstructed. CONSTRUCTOR-2.md is not audited and is not used.

## Notes Q (22 December 2026, 15:53-16:17 UTC): corrections 7 of the audit, credit to Bourgain's Proposition 9, version with strips

- AUDIT.md, Section 7 read completely. Corrections 1-6 and suggestions 3-7 are entered in drafts (folder draft/), nothing in papers/ was changed.
- Found while checking the literature for strips: Bourgain 1985, Proposition 9 (p. 285, page image read) gives the inequality of Corollary 1.1 with an additional factor C_kappa n^kappa, hence cotype q for elementary tensors, q > 2.
  Not stated by Bourgain, but a short consequence. Not mentioned in the public paper, on the sheet or in AUDIT.md. Our theorems stay true. Proof and comparison: NOTE-BOURGAIN-P9.md (checked by me only).
- draft/p047-corrected-2.tex/.pdf (18 pages): corrected paper with this credit. draft/SHEET-CHANGES.md: replacements for problem.tex, project_status.yaml, problems.yaml, tested on scratch copies.
- draft/p047-v2.tex/.pdf (26 pages): the same with the new Section 7. Read again completely on the page images, every inequality checked; two sentences reworded.
- Differences: CHANGES.md.
- SHEET-TEXT-2.md (16:17 UTC): additions for problem.tex, project_status.yaml, problems.yaml if the version with strips is published; tested on scratch copies (sheet: 5 pages).
- 16:17 UTC: message to the coordinator with two questions (corrected paper to papers/ now? replacements on the sheet?). Waiting for the answer and for the audit of CONSTRUCTOR-2.md.
- To do after a positive verdict (at the latest 18:45 UTC): enter its corrections in draft/p047-v2.tex and SHEET-TEXT-2.md, rebuild in /tmp, look at the pages, copy .tex and .pdf to papers/, write old and new sha256 here, message by 19:15 UTC.

## Notes R (22 December 2026, 16:31-16:50 UTC): final form of version 2

- 16:31 UTC: the coordinator installed draft/p047-corrected-2 in papers/ (tex 9083c297..., pdf 69517686..., 18 pages; before: tex 088e2414..., pdf 379f38ea..., 17 pages) and entered S1-S6, Y1, Y2. Nothing is public yet. I do not write in papers/.
- 16:36 UTC: instruction to prepare version 2 after the verdict on CONSTRUCTOR-2.md (VALID WITH MINOR FIXES).
- draft/p047-v2-final.tex 584f2c16dc6ae027885422505d4fe767d5386dd84de9a82f18ea76e814fdd686
- draft/p047-v2-final.pdf 5943ec5fd6dab56c03fb394f352b465e67841b62d8da3fbf26665146346685c3 (27 pages; all pages looked at)
- SHEET-TEXT-2.md 2ed0c75bda69a4f79d95309761380cb55a4d1f4aae1b6ee53bf8fb29f95ade2f (new; the version read by the auditor is audit/draft-1615/SHEET-TEXT-2.md; tested on scratch copies, sheet: 5 pages)
- draft/CHANGES-V2-FINAL.md: list for the comparison (until 18:30 UTC).
- Fallback without strips, only audit texts D3, D6: draft/p047-corrected-3.tex c68bc98df11b053101db1ec795d2184158e536c485c2b3408e606a1fc4abee75, .pdf ce2bd55049d1023fde92a27c6ec074114b713bc000468cea16498180bef4ed5f (18 pages).
- Stronger Proposition 8: checked completely; numerical sanity checks of the identity (7.21) and of P_rho*|phi| <= 3|phi| passed.
- Second proof of Corollary 4.1 (audit/STRIPS-SECOND-PROOF.md): steps (S1)-(S7) checked completely, correct. Recommendation: keep the present proof.
- To do: read the result of the comparison (18:30 UTC), enter what is asked for in the draft files, report by 19:15 UTC. The coordinator installs.

## Notes S (22 December 2026, 18:31-18:40 UTC): end of the work on P047

- The comparison is finished (17:50 UTC): VALID for exactly draft/p047-v2-final. No correction of the paper.
- Installed (file times 18:25:54-56 UTC, not by me): paper, sheet, project_status.yaml, problems.yaml, scripts/target_pages.py, README.md.
- Checked by me: papers/p047-*.tex and .pdf have the audited sums; the installed sheet is identical with my tested copy, compiles without overfull boxes, and its PDF has the same text; all blocks Z1-Z8, W1-W3 occur exactly once; problems.yaml and scripts/target_pages.py have the same text for P047; both YAML files parse; the credit "Bourgain (1985)" for the inequality with n^kappa is gone everywhere.
- SHEET-TEXT-2.md, NOTE.md, CHANGES.md brought in line with this. CONSTRUCTOR.md and CONSTRUCTOR-2.md are not changed.
- Verdict of the hunt: PARTIAL-CLAIM. Both questions (cotype 2, finite cotype) stay open. Nothing is left to do.
