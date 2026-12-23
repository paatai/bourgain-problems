<!-- Blind reconstruction for P128. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-d0bf85e0-9140-5772-b802-3db3d5c71ef1) that saw only
the statement, not our proof; final message of 11:41 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

Statements copied word for word: Tue Dec 22 10:44 UTC 2026 (`date -u`).
Text finished: Tue Dec 22 11:35 UTC 2026.

## 0. THE STATEMENTS (they may be true or false; find out which)

Notation. D is the open unit disc, T its boundary (points are given by their angles), H^1_harm = all real u in
C^1(D union T) that are harmonic in D; D_n u is the normal derivative on T. Let E be a closed non-empty subset
of T.
- E is in U (uniqueness set) if: u in H^1_harm, u = 0 on E, D_n u = 0 on E imply u = 0.
- E is in S_3 if the map u -> D_n u|_E sends {u in H^1_harm : u = 0 on E} ONTO C(E).
- E' = set of limit points of E, E'' = (E')'. A point of E' that is an end point of a complementary arc of E is
  called unilateral, the other points of E' bilateral; E'_b is the set of bilateral points.
- "Null" means Lebesgue measure 0. For a closed null set E and x in E put M_E(x) = integral over T of
  dist(theta, E) / sin^2((x - theta)/2) d theta, a number in (0, infinity], and E_* = {x in E : M_E(x) <
  infinity}.

Statement 1. Let E be a closed null set. If E_* is finite, then E is in S_3, and E is not in U.

Statement 2. Let E be a closed null set such that E'' is finite and every point of E'' is a unilateral limit
point of E. (a) If the sum over b in E_* of dist(b, E'')^{1/2} is finite, then E is not in U. (b) If E'' = {a}
and E_* is finite or E_* = {b_1, b_2, ...} with sup_k |b_{k+1} - a| / |b_k - a| < 1, then E is in S_3. (c) Let
0 < c < 2 pi and let b_k in (0,c) decrease strictly to 0. If the sum of b_k^{1/2} is infinite, there is a
countable closed E in [0,c] with E' = {0} union {b_k}, E'' = {0}, E_* = {b_k} and E in U. If sup_k b_{k+1}/b_k =
1, there is a countable closed E in [0,c] with the same E', E'', E_* and E not in S_3.

Statement 3. For a closed set E the following are equivalent: E'_b is finite; h(E) is in S_3 for every
homeomorphism h of T; h(E) is not in U for every homeomorphism h of T.

Statement 4. Let E be the symmetric Cantor set obtained from an arc of length L_0 < 2 pi by removing in step j
from each of the 2^{j-1} arcs the open middle arc of relative length eps_j in (0,1), with product of (1 - eps_j)
equal to 0. (a) If the sum of eps_j^2 is infinite, then E is in S_3. (b) If the sum of eps_j^2 is finite and
limsup_k P_k log(1/eta_k) = infinity, where P_k = product_{j<=k} (1 - eps_j) and eta_k = sum_{j>k} eps_j^2, then
E is in U.

Special case (to be decided separately). The set {1} together with the points e^{i pi/2^n}, n >= 1, and between
any two neighbours pi/2^{n+1} and pi/2^n a two-sided sequence that accumulates exactly at these two points, all
points in the closed upper half circle. Is it in U for some choice of these sequences?

## 1. ANSWERS

All statements are TRUE as they stand; nothing has to be changed. Special case: NO, for no choice of the
two-sided sequences is the set in U (and it is always in S_3). (Only remark: if E'' is empty in 2(a), then E'
and hence E_* is finite, "dist(b, E'')" has no meaning, and the conclusion is Statement 1.)

## 2. PRELIMINARIES

### 2.0 Conventions and textbook facts

|x-y| is the arc length distance on T (between 0 and pi); "dist" and the length |W| of an arc refer to it (the
chordal distance changes M_E only by a factor in [2/pi, 1], so E_* is the same). A(D) = disc algebra, regarded
as a REAL Banach space with ||G|| = sup_T |G|; ||Re G||, ||Im G|| are also sups over T. C(E) = real continuous
functions, M(E) = C(E)^* = real Borel measures on E. A gap of E is a component of T \ E. C^ is the Riemann
sphere. The letter o(1) always comes with the parameter that tends to 0.

- (F1) (Rudin, Functional Analysis, Thm 4.13) A bounded linear operator T: X -> Y between Banach spaces is onto
  if and only if there is c > 0 with ||T^* y^*|| >= c ||y^*|| for all y^* in Y^*. Also the open mapping theorem.
- (F2) Hahn-Banach: if K is a closed convex subset of a real Banach space Y and y is not in K, there is y^* in
  Y^* with y^*(y) > sup_K y^*. Riesz representation, Hahn decomposition, inner and outer regularity of finite
  Borel measures on compact metric spaces.
- (F3) Schwarz formula: f in A(D) => f(z) = i Im f(0) + (1/2pi) int_T (e^{it}+z)/(e^{it}-z) Re f(e^{it}) dt.
- (F4) (F. and M. Riesz) f in H^infinity(D) with boundary values 0 on a set of positive measure is identically
  0.
- (F5) f in H^2(D), f not identically 0 => log|f(z)| <= (1/2pi) int P_z log|f| dt, where P_z is the Poisson
  kernel, (1-|z|)/(1+|z|) <= P_z <= (1+|z|)/(1-|z|).
- (F6) w measurable on T, 0 < delta <= w <= 1 => there is an (outer) k in H^infinity(D) with |k| = w a.e. on T.
- (F7) Maximum principle for subharmonic functions; Schwarz-Pick lemma.
- (F8) Every uncountable closed subset of T contains a non-empty perfect set.

### 2.1 The function G

For u in H^1_harm put G_u = z(u_x - i u_y) = r u_r - i u_t (t = angle). It is analytic in D and continuous on
the closed disc, G_u(0) = 0, and on T: Re G_u = D_n u, Im G_u = -u_t. Conversely let G in A(D), G(0) = 0, and
u_0 real. Then G(z)/z is in A(D), F(z) = int_0^z G(w)/w dw has a derivative that is continuous on the closed
disc, u = u_0 + Re F is in H^1_harm, and G_u = G. So u <-> (G_u, u(0)) is a bijection.

**Lemma 1.** Let E be a closed null set and
X = {G in A(D): G(0) = 0, int_I Im G dt = 0 for every gap I of E}.
Then u -> G_u is a bijection of {u in H^1_harm: u = 0 on E} onto X. Hence with the trace operator Tr: X -> C(E),
Tr G = Re G|_E:  E in S_3 <=> Tr is onto;  E in U <=> Tr is injective.

Proof. If u = 0 on E, integrate u_t over I. Conversely let G in X and choose u with G_u = G, u(x_0) = 0 for one
x_0 in E. On each gap u has equal values at the two end points. Let w = u on E and w = this common value on each
gap. If s < t are angles, replace s by the right end point s' of its gap if s is not in E, and t by the left end
point t' of its gap (if both lie in the same gap, w(s) = w(t)); then |w(s) - w(t)| = |u(s') - u(t')| <= L|s - t|
with L = sup|u_t|. So w is Lipschitz, and w' = 0 on the gaps, i.e. a.e. since E is null. So w is constant, =
u(x_0) = 0. Uniqueness is clear. X is closed in A(D). []

### 2.2 Kernels

For G in A(D) and h = Im G|_T, (F3) applied to -iG gives G(z) = Re G(0) + (i/2pi) int (e^{it}+z)/(e^{it}-z) h(t)
dt, hence
(2.1) Re G(re^{ix}) = Re G(0) + (1/2pi) int_T h(t) q_r(t-x) dt,  q_r(s) = Im (1+re^{is})/(1-re^{is}) = 2r sin s
/ ((1-r)^2 + 4r sin^2(s/2)).
We have 0 <= q_r(s) <= cot(s/2) on (0, pi], q_r -> cot(s/2) uniformly on |s| >= delta as r -> 1, and q_r'(s) =
Im[2i re^{is}/(1-re^{is})^2], so |q_r'(s)| <= 2r/|1-re^{is}|^2 <= 1/(2 sin^2(s/2)).
If h is in C^1(T), dominated convergence gives
(2.2) Re G(e^{ix}) = Re G(0) + Ch(x), Ch(x) := (1/2pi) int_0^pi [h(x+s) - h(x-s)] cot(s/2) ds;  Ch(x) = (1/2pi)
int h(t) cot((t-x)/2) dt if h(x) = 0 (absolutely convergent).
For every real h in C^infinity(T) the function G(z) = (i/2pi) int (e^{it}+z)/(e^{it}-z) h(t) dt is smooth on the
closed disc, Im G = h on T, Re G(0) = 0.

**Lemma 2.** Let E be closed and null, Phi a set of gaps of E, F the union of Phi, h real, bounded and
measurable on F, int_I h = 0 for all I in Phi. For x in T \ F and 0 < r < 1
|(1/2pi) int_F h(t) q_r(t-x) dt| <= (sup|h|/4pi) int_F dist(t,E)/sin^2((t-x)/2) dt,
and the same holds with cot((t-x)/2) instead of q_r(t-x) if x is not in the closure of F. In particular
(2.3) |Re G(x)| <= (M_E(x)/4pi) ||Im G|| for G in X, x in E.

Proof. Let I in Phi have midpoint m. As int_I h = 0, |int_I h(t) q_r(t-x) dt| = |int_I h(t)[q_r(t-x) - q_r(m-x)]
dt| <= sup|h| int_I |int_m^t |q_r'(s-x)| ds| dt = sup|h| int_I |q_r'(s-x)| dist(s, bd I) ds by Fubini, because
{t in I: s lies between m and t} has length dist(s, bd I) = dist(s,E). Insert |q_r'| <= 1/(2 sin^2) and sum over
I. For cot let r -> 1. For (2.3) take all gaps, use (2.1) with Re G(0) = 0 and let r -> 1. []

**The functions G_phi.** For real phi in C^infinity(T) let u be the harmonic extension of -phi and G_phi = G_u.
Then G_phi(0) = 0, Im G_phi = phi' on T, and by (2.2) and integration by parts
(2.4) Re G_phi(x) = (1/4pi) int_0^pi [phi(x+s) + phi(x-s) - 2phi(x)]/sin^2(s/2) ds for all x;  Re G_phi(x) =
(1/4pi) int phi(t)/sin^2((t-x)/2) dt for x outside supp phi.
If phi is in C_c^infinity(T \ E), then u = 0 on E, so G_phi is in X.

**Lemma 3.** If E is closed and null, Tr^*: M(E) -> X^* is injective.

Proof. Let Tr^* mu = 0. By (2.4) and Fubini, 0 = int Re G_phi dmu = (1/4pi) int phi(t) k(t) dt for all phi in
C_c^infinity(T \ E), k(t) = int_E dmu(x)/sin^2((t-x)/2). So k = 0 on T \ E. Let H(z) = int_E
(e^{ix}+z)/(e^{ix}-z) dmu(x), analytic in (C u {infinity}) \ E. For z = e^{it} in T \ E: H'(z) = int
2e^{ix}/(e^{ix}-z)^2 dmu(x) = -k(t)/(2z) = 0. T \ E contains an arc and C \ E is connected, so H is constant;
H(0) = mu(E), H(infinity) = -mu(E), so H = 0. The Taylor coefficients of H at 0 are mu(E) and 2 int e^{-inx} dmu
(n >= 1); mu is real, so all Fourier coefficients of mu vanish, mu = 0. []

### 2.3 Two functional analytic lemmas

**Lemma 4.** Let Tr^*: Y^* -> X^* be injective and bounded below on a closed subspace N of finite codimension.
Then Tr^* is bounded below on Y^*, so Tr is onto.

Proof. Otherwise there are y_n with ||y_n|| = 1, Tr^* y_n -> 0. Write y_n = p_n + q_n, p_n in N, q_n in a
finite-dimensional complement, both bounded; pass to a subsequence with q_n -> q. Then Tr^* p_n converges, so
(p_n) is Cauchy, p_n -> p, y_n -> p+q, ||p+q|| = 1, Tr^* (p+q) = 0. Contradiction. Use (F1). []

**Lemma 5.** Let Y be a real Banach space, Gr a closed linear subspace of A(D) x Y, and C, c > 0 such that for
all eps in (0,1] and y^* in Y^*:
sup{ y^*(y) : (G,y) in Gr, ||Re G|| <= C, ||Im G|| <= eps } >= c ||y^*||.
Then for every y in Y and eps > 0 there is G with (G,y) in Gr, ||Im G|| <= eps, ||Re G|| <= (2C/c)||y||.

Proof. For eps > 0 let K_eps be the (convex) set of the y that occur in the sup; it increases with eps, so the
inequality holds for all eps > 0. Its closure contains {||y|| <= c}: otherwise (F2) gives y, y^* with ||y|| <=
c, y^*(y) > sup_{K_eps} y^* >= c||y^*|| >= y^*(y). Let y != 0, l = ||y||/c. Choose y'' in K_{eps/l} with ||y/l -
y''|| <= c/2 and multiply by l: there is (G,y') in Gr with ||y-y'|| <= ||y||/2, ||Re G|| <= (C/c)||y||, ||Im
G|| <= eps. Iterate: y_0 = y, (G_n,y_n') for y_n with eps 2^{-n-1}, y_{n+1} = y_n - y_n'. Then ||y_n|| <=
2^{-n}||y||, G = sum G_n converges uniformly, sum y_n' = y, and Gr is closed. []

## 3. THE MAIN CONSTRUCTION

E is a closed null set in this section.

### 3.1 Bumps, disjoint arcs, Whitney pieces

Fix beta in C_c^infinity(-1/2,1/2), beta >= 0, |beta'| <= 1, beta not 0; b_0 = int beta, B_2 = sup|beta''|. For
an arc W with centre c and w = |W| <= pi/2 let beta_W(t) = w beta((t-c)/w). So supp beta_W is in W, 0 <=
beta_W <= w/2, |beta_W'| <= 1, |beta_W''| <= B_2/w, int beta_W = b_0 w^2. For points x and arcs V, W put
D(x,W) = |W| + dist(x,W),  D(V,W) = |V| + |W| + dist(V,W).
The triangle inequality gives
(3.1) D(V,W) <= D(x,V) + D(x,W),  D(x,V) <= D(x,W) + D(W,V).

(3.2) |Re G_{beta_W}(x)| <= C_2 |W|^2/D(x,W)^2 for all x in T, C_2 := pi(b_0 + B_2 + 2);  (3.3) Re
G_{beta_W}(x) >= (b_0/pi)|W|^2/D(x,W)^2 for x not in W.
Proof. (3.3): for t in W, sin^2((t-x)/2) <= |t-x|^2/4 <= D(x,W)^2/4; use the second formula in (2.4). (3.2) if
dist(x,W) >= w: then dist(x,W) >= D/2 and sin^2(s/2) >= s^2/pi^2 for |s| <= pi, so (2.4) gives <= (1/4pi) b_0
w^2 4pi^2/D^2 = pi b_0 w^2/D^2. If dist(x,W) < w: D < 2w, and the second difference in (2.4) is <= min(B_2
s^2/w, 2w), so |Re G| <= (pi/4)[int_0^w (B_2/w) ds + int_w^infinity 2w s^{-2} ds] = (pi/4)(B_2+2) <= pi(B_2+2)
w^2/D^2.

**Lemma 6.** Let W be an arc, |W| = l, and let Vfam be a family of pairwise disjoint arcs of length <= l. Then
sum_{V in Vfam} |V|^2/D(W,V)^2 <= 10.

Proof. All D(W,V) are >= l. The V with 2^k l <= D(W,V) < 2^{k+1} l (k >= 0) lie in the 2^{k+1}l-neighbourhood of
W, of length <= l + 4*2^k l <= 5*2^k l; so for them sum |V|^2 <= l sum |V| <= 5*2^k l^2, and sum |V|^2/D^2 <=
5*2^{-k}. Sum over k. []

Whitney pieces: for a gap I = (a,b) of length L take the arcs (a+2^{-j-1}L, a+2^{-j}L) and (b-2^{-j}L,
b-2^{-j-1}L), j >= 1. Let Wh be the family of all these arcs for all gaps of E. They are pairwise disjoint, they
cover T \ E up to a countable set, |W| = dist(W,E) <= pi/2, and |W| <= dist(t,E) <= 2|W| for t in W. For x in E
we have dist(x,W) >= |W|, so D(x,W) <= 2 dist(x,W), and with s^2/pi^2 <= sin^2(s/2) <= s^2/4
(3.4) 4 S(x) <= M_E(x) <= 8 pi^2 S(x),  S(x) := sum_{W in Wh} |W|^2/D(x,W)^2,  x in E.

Remark (used often): if x in E is isolated or an end point of a gap I, then M_E(x) = infinity, because
dist(t,E) = |t-x| on one side near x. Hence E_* is contained in E'_b. By Fatou M_E is lower semicontinuous on E,
so {M_E <= n} is closed and E_* is a Borel set.

### 3.2 Proposition A (greedy selection)

Let c_1 = b_0/(16 pi), C_1 = 44 C_2 (absolute constants).

**Proposition A.** Let K be a non-empty compact subset of E with M_E = infinity at every point of K, V an open
neighbourhood of K. There is delta_0 = delta_0(K,V) > 0 such that for all eps, delta in (0,1] there is phi in
C_c^infinity(V \ E), phi >= 0, with
(i) |phi'| <= eps, phi <= eps delta, |supp phi| <= delta, dist(supp phi, T \ V) >= delta_0;
(ii) |Re G_phi| <= C_1 on T;  (iii) Re G_phi >= c_1 on K;  (iv) |Re G_phi| <= delta on T \ V.

Proof. Choose delta_0 so that the 2delta_0-neighbourhood of K is contained in V. For delta_1 > 0 let Wh_1 be the
set of W in Wh with |W| < delta_1 that are contained in the delta_0-neighbourhood of K. Choose delta_1 <= delta
so small that sum_{W in Wh, |W| < delta_1} |W| <= delta and 2 pi C_2 delta_1/delta_0^2 <= delta.

(a) sum_{W in Wh_1} |W|^2/D(x,W)^2 = infinity for x in K. By (3.4) the sum over Wh is infinite. Only finitely
many W have |W| >= delta_1, and if |W| < delta_1 but W is not in the delta_0-neighbourhood of K, then D(x,W) >=
delta_0; these W contribute at most delta_1 2pi/delta_0^2.

(b) Selection. Enumerate Wh_1 = {W_1, W_2, ...} with |W_1| >= |W_2| >= ... (for each r > 0 only finitely many
arcs are longer than r). Decide successively: W_n is selected iff
eps * sum_{j<n, W_j selected} |W_j|^2/D(W_n,W_j)^2 <= 1.
Let Sel be the set of selected arcs, S_Sel(x) = sum_{V in Sel} |V|^2/D(x,V)^2 for x in T.

(c) Upper bound: eps S_Sel(x) <= 44 for all x in T. If W = W_n is selected, the selected V = W_j with j < n
contribute at most 1/eps to sum_{V in Sel} |V|^2/D(W,V)^2, those with j >= n at most 10 by Lemma 6. So this sum
is <= 11/eps. Let F be a finite non-empty subset of Sel and let W^* in F minimize D(x,W), W in F. By (3.1)
D(W^*,V) <= 2D(x,V) for V in F, so sum_{V in F} |V|^2/D(x,V)^2 <= 4*11/eps.

(d) Lower bound: eps S_Sel(x) >= 1/8 for x in K. Suppose eps S_Sel(x) < 1/8. Let W in Wh_1 be not selected. Then
eps sum_{V in Sel, |V| >= |W|} |V|^2/D(W,V)^2 > 1. For the V with D(W,V) >= D(x,W) we have D(x,V) <= 2D(W,V) by
(3.1), so they contribute at most 4 eps S_Sel(x) < 1/2. Hence the V in Sel with |V| >= |W|, D(W,V) < D(x,W)
contribute more than 1/2; for them D(x,V) <= 2D(x,W). So
|W|^2/D(x,W)^2 <= 2 eps sum |V|^2/D(W,V)^2 * |W|^2/D(x,W)^2 <= 8 eps sum_{V in Sel, |V| >= |W|} (|V|^2/D(x,V)^2)
(|W|^2/D(W,V)^2).
Sum over all W in Wh_1 that are not selected; by Lemma 6 (with V in the role of W) we get at most 80 eps
S_Sel(x) <= 10. So sum_{W in Wh_1} |W|^2/D(x,W)^2 <= S_Sel(x) + 10 < infinity, which contradicts (a).

(e) Let F_1, F_2, ... be finite sets increasing to Sel. The functions eps S_{F_n} are continuous and increase to
eps S_Sel >= 1/8 on the compact set K; the relatively open sets {x in K: eps S_{F_n}(x) > 1/16} increase to K,
so one of them is K. Fix this n, phi := eps sum_{W in F_n} beta_W. (i) is clear since the arcs are disjoint.
(ii) follows from (3.2) and (c), (iii) from (3.3) and K in E: Re G_phi >= (b_0/pi)(1/16). (iv): for x not in V
all D(x,W) are >= delta_0, so |Re G_phi(x)| <= C_2 sum_{Wh_1} |W|^2/delta_0^2 <= C_2 2 pi delta_1/delta_0^2 <=
delta. []

### 3.3 Corollary B (lower bound for Tr^*)

**Corollary B.** For every mu in M(E) and eps in (0,1] there is G in X with ||Im G|| <= eps, ||Re G|| <= C_1 + 1
and int Re G dmu >= (c_1/2)|mu|(E \ E_*). In particular ||Tr^* mu|| >= c_2 |mu|(E \ E_*), c_2 = c_1/(2C_1+4).

Proof. Let mu_1 = mu restricted to E \ E_*; if mu_1 = 0 take G = 0. Let mu_1 != 0. Let rho > 0. There are
disjoint compact sets K_+, K_- in E \ E_* with mu >= 0 on subsets of K_+, <= 0 on subsets of K_-, |mu_1|(E \
(K_+ u K_-)) <= rho||mu_1||, and disjoint open V_+, V_- containing K_+, K_- with |mu|(V_+ \ K_+) + |mu|(V_- \
K_-) <= rho||mu_1||. Take phi_+, phi_- from Proposition A for (K_+,V_+), (K_-,V_-) (phi = 0 if K is empty),
phi = phi_+ - phi_-, G = G_phi in X. Then |Im G| = |phi'| <= eps; |Re G| <= C_1 + delta on V_+ u V_-, <= 2delta
elsewhere; Re G >= c_1 - delta on K_+, <= -(c_1 - delta) on K_-. So int Re G dmu >= (c_1-delta)(1-rho)||mu_1|| -
(C_1+1) rho ||mu_1|| - 2 delta||mu||. Choose first rho, then delta small. []

## 4. STATEMENT 1 IS TRUE

Let E be closed and null, E_* = {b_1, ..., b_n} (n >= 0).

**E is in S_3.** N = {mu in M(E): mu({b_i}) = 0, i = 1..n} is a closed subspace of finite codimension and ||Tr^*
mu|| >= c_2||mu|| on N by Corollary B. Tr^* is injective by Lemma 3. By Lemma 4 Tr is onto.

**E is not in U.** Since Tr is onto, there are H_i in X with Re H_i(b_j) = delta_{ij}. Let Y = {f in C(E): f = 0
on E_*}, Gr = {(G, Tr G): G in X, Tr G in Y}, a closed subspace of A(D) x Y. We verify the hypothesis of Lemma 5
with C = C_1 + 2, c = c_1/4. Let y^* in Y^*, y^* != 0. Extend it to C(E) (Hahn-Banach), represent the extension
by a measure and delete the atoms at the b_i: y^*(f) = int f dmu for f in Y with mu in M(E), |mu|(E_*) = 0,
||mu|| >= ||y^*||. Let eps in (0,1] and let G be the function of Corollary B for mu and some eps' <= eps/2. By
(2.3) |Re G(b_i)| <= M_E(b_i) eps'/4pi, so for G' = G - sum_i Re G(b_i) H_i we have ||G - G'|| <= A eps' with A
independent of eps'. Now Tr G' is in Y, and for small eps': ||Im G'|| <= eps, ||Re G'|| <= C_1+2, y^*(Tr G') =
int Re G' dmu >= (c_1/2)||mu|| - A eps'||mu|| >= (c_1/4)||y^*||.
So by Lemma 5: for every f in Y and every eps > 0 there is G in X with Tr G = f and ||Im G|| <= eps.
Y != {0}: if E is finite, all points are isolated and E_* is empty; if E is infinite, E != E_*. Take f in Y,
f != 0, and G_1 in X with Tr G_1 = f. Im G_1 is not identically 0, otherwise G_1 is constant = G_1(0) = 0 and
f = 0. Take G_2 in X with Tr G_2 = f and ||Im G_2|| < ||Im G_1||. Then 0 != G_1 - G_2 is in the kernel of Tr. By
Lemma 1 E is not in U. []

## 5. STATEMENT 2(b) IS TRUE

If E_* is finite, use Statement 1. Let E_* = {b_1, b_2, ...}, q = sup |b_{k+1}-a|/|b_k-a| < 1. So b_k -> a. We
may rotate so that a = 0, and (reflecting if necessary) that the gap I_0 with end point a is I_0 = (-L,0); L <
2pi since E is infinite. Let a' = -L be the other end point of I_0. No b_k is an end point of a gap (Remark in
3.1), so all b_k lie in the open arc (0, 2pi-L) = T \ closure(I_0). Let tau be a Moebius map of D onto the upper
half plane with tau(a) = 0, tau(a') = infinity; it maps I_0 onto (-infinity,0) and T \ closure(I_0) onto
(0,infinity), and tau(e^{it}) ~ lambda t (t -> 0+), lambda > 0. So limsup tau(b_{k+1})/tau(b_k) <= q, and there
are k_1 and d > 0 with
z_k - z_{k+1} >= d for k >= k_1, where z_k := log tau(b_k) (real).

**Interpolation.** There is C_3 (depending only on d) such that for all n >= k_1 and |c_k| <= 1 there is G_c in
A(D) with ||G_c|| <= C_3, Im G_c = 0 on T \ I_0, G_c(b_k) = c_k for k_1 <= k <= n.
Proof. Choose A with 2 sum_{m>=1} e^{-A d^2 m^2} <= 1/2. As |z_k - z_j| >= d|k-j|, the matrix
(e^{-A(z_k-z_j)^2})_{k_1<=k,j<=n} is I + R with ||R|| <= 1/2 on l^infinity, so there are |c'_j| <= 2 with
F(z_k) = c_k for F(z) = sum_j c'_j e^{-A(z-z_j)^2}. For z = x+iy, 0 <= y <= pi: |F(z)| <= 2e^{A pi^2} sum_j
e^{-A(x-z_j)^2} <= 2e^{A pi^2} * 2 sum_{m>=0} e^{-A d^2 m^2/4} =: C_3, because for each m >= 0 at most two z_j
have |x-z_j| in [md/2,(m+1)d/2). F is real on R and tends to 0 as Re z -> +-infinity in the strip. G_c(z) :=
F(log tau(z)), 0 <= Im log <= pi, is analytic in D, continuous on the closed disc without {a,a'}, tends to 0 at
a and a', and is real where tau > 0.

**Correction.** Let X_1 = {G in A(D): Im G = 0 on T \ I_0}, l_1(G) = Re G(0), l_2(G) = int_{I_0} Im G dt. If
G in X_1 and l_1(G) = l_2(G) = 0, then G is in X (Im G(0) = (1/2pi) int_T Im G = 0). Let H_1 = 1; if l_2 is not
0 on X_1 choose H_2 in X_1 with l_2(H_2) = 1, l_1(H_2) = 0 (subtract a constant), otherwise H_2 = 0. For G in
X_1: G - l_1(G)H_1 - l_2(G)H_2 is in X.

**Tr^* is bounded below on a subspace of finite codimension.** For mu in M(E) let mu_* be its restriction to
E_*, mu_1 = mu - mu_*. Let N be the set of the mu with mu({b_k}) = 0 for k < k_1, int Re H_1 dmu_* = int Re H_2
dmu_* = 0; closed, of finite codimension. Let mu in N, mu_k = mu({b_k}). For rho > 0 choose n with
sum_{k>n}|mu_k| <= rho, c_k = sgn mu_k (k_1 <= k <= n), and G = G_c - l_1(G_c)H_1 - l_2(G_c)H_2 in X, ||G|| <=
C_4 := C_3(2 + 2pi||H_2||). Then int Re G dmu_* = int Re G_c dmu_* >= ||mu_*|| - (1+C_3)rho. So ||Tr^* mu_*|| >=
||mu_*||/C_4. By Corollary B ||Tr^* mu|| >= c_2||mu_1||; also ||Tr^* mu|| >= ||mu_*||/C_4 - ||mu_1||. If
||mu_1|| >= ||mu_*||/(2C_4) use the first, otherwise the second inequality: in both cases ||Tr^* mu|| >= c||mu||
with c > 0 independent of mu in N. By Lemmas 3 and 4 Tr is onto. []

## 6. STATEMENT 2(a) IS TRUE; THE SPECIAL CASE

If E_* is finite (in particular if E'' is empty), use Statement 1. Let E_* be infinite, E'' = {a_1, ..., a_m}.
By the Remark in 3.1 no point of E_* is an end point of a gap, so E_* and E'' are disjoint; all limit points of
E_* are in E'', so Z := E_* u E'' is closed. Put Y := {f in C(E): f = 0 on Z}. At every point of E \ Z we have
M_E = infinity.

### 6.1 The function B

For each j choose a gap I(j) with end point a_j, and let I'(j) be the open half of I(j) that is adjacent to a_j,
a_j' the midpoint of I(j), Gamma_j = closure of I'(j) (end points a_j, a_j'), Gamma = union of the Gamma_j. If
I(i) = I(j), i != j, then a_i, a_j are the two different end points; so the I'(j) are pairwise disjoint. E n
Gamma = E''.

Let tau_j be the Moebius transformation with tau_j(a_j) = 0, tau_j(a_j') = infinity, tau_j(T \ Gamma_j) =
(0,infinity), tau_j(I'(j)) = (-infinity,0); it maps D onto the upper or the lower half plane and C^ \ Gamma_j
onto C \ (-infinity,0]. Let s_j = tau_j^{1/2} (principal branch): analytic on C^ \ Gamma_j with Re s_j > 0,
s_j > 0 on T \ Gamma_j; from D it extends continuously to closed D \ {a_j'}, with Re s_j >= 0, s_j(a_j) = 0,
s_j != 0 elsewhere, s_j -> infinity at a_j'.
Assign to every b in E_* one index j with |b-a_j| = dist(b,E''); let E_j be the set of the b with index j and
sigma_b = s_j(b) > 0 (b in E_j). tau_j is smooth and bounded on E (a_j' is not in E) and vanishes at a_j, so
tau_j(b) <= C|b-a_j|, and
sum_{b in E_*} sigma_b <= C^{1/2} sum dist(b,E'')^{1/2} < infinity.
Put P_j(s) = prod_{b in E_j} (s-sigma_b)/(s+sigma_b) for Re s >= 0, s != 0. As |1 - (s-sigma)/(s+sigma)| =
2sigma/|s+sigma| <= 2sigma/|s|, the product converges uniformly on {Re s >= 0, |s| >= r} for all r > 0. So P_j
is continuous on {Re s >= 0} \ {0}, analytic in Re s > 0, |P_j| <= 1, real for s > 0, P_j(s) -> 1 for s ->
infinity, and its zeros are exactly the sigma_b, b in E_j. Let
B_j = (s_j/(1+s_j)) P_j(s_j), B_j(a_j) := 0, B_j(a_j') := 1;  B = B_1 B_2 ... B_m.
|s/(1+s)| <= min(1,|s|) for Re s >= 0, so B_j is in A(D), |B_j| <= 1. B is in A(D), |B| <= 1, B is analytic on
C^ \ Gamma, real on T \ Gamma, B = 0 at the a_j, and the zeros of B on T \ Gamma are exactly the points of E_*.
So B is real on E, with zero set exactly Z. B is not identically 0.

### 6.2 A larger space

Let I_1, ..., I_p be the different gaps among I(1), ..., I(m) and
X^+ = {G in A(D): int_I Im G dt = 0 for every gap I not in {I_1,...,I_p}},  Tr^+ G = Re G|_E.
X is the set of the G in X^+ with Re G(0) = 0 and int_{I_i} Im G dt = 0 (i <= p) (then Im G(0) = 0 too, since E
is null). So ker Tr is the intersection of ker Tr^+ with the kernels of p+1 linear functionals. **It suffices to
show dim ker Tr^+ = infinity.**

**Lemma 7.** For every g in Y and eps > 0 there is G in X^+ with Re G = B g on E, ||Im G|| <= eps, ||Re G|| <=
C_5||g||, where C_5 = 4(C_1+1)/c_1.

Proof. Let Gr = {(G,g) in X^+ x Y: Re G = Bg on E}; it is closed. By Lemma 5 it is enough to show for y^* in Y^*
and eps in (0,1]
(6.1) sup{ y^*(g): (G,g) in Gr, ||Re G|| <= C_1+1, ||Im G|| <= eps } >= (c_1/2)||y^*||.
As in Section 4 y^*(g) = int g dmu with mu in M(E), |mu|(Z) = 0, ||mu|| >= ||y^*|| > 0. Let rho > 0; choose
disjoint compact K_+, K_- in E \ Z with +-mu >= 0 on subsets of K_+-, |mu|(E \ (K_+ u K_-)) <= rho||mu||, and
disjoint open V_+, V_- containing K_+, K_- whose closures do not meet the closed set Gamma u Z. V = V_+ u V_-.
Then B is smooth and real in a neighbourhood of closure(V) in T and |B| >= c_V > 0 on closure(V); B is Lipschitz
on closure(V) with a constant L_V (it is C^1 near this compact set). Let phi_+, phi_- be given by Proposition A
for (K_+-, V_+-), eps/2 and delta (phi_+- = 0 if K_+- is empty); phi = phi_+ - phi_-. Everything except delta is
now fixed, and o(1) refers to delta -> 0, uniformly in all other variables. Let
psi = B phi in C_c^infinity(V \ E),  k = psi'/B^2 on V, k = 0 elsewhere (so k is in C_c^infinity(V \ E)),
G_2 in A(D) with Im G_2 = k on T, Re G_2(0) = 0 (see 2.2), and G = B^2 G_2.

- G is in X^+: on T \ Gamma B is real, so Im G = B^2 k = psi', and int_I psi' = 0 for each gap I that is not one
  of the I_i.
- Re G on E: Re G = B^2 Re G_2 = B g with g := B Re G_2|_E, g in Y (at the a_j both sides are 0). So (G,g) is in
  Gr.
- Off V: k = 0 there, dist(supp phi, T \ V) >= delta_0, |k| <= C_V, |supp phi| <= 2delta. So by (2.2) |G_2(x)| =
  |Ck(x)| <= (1/2pi) 2delta C_V cot(delta_0/2) = o(1) for x in T \ V. Hence |G| = o(1) on T \ V (this includes
  Gamma) and |g| = o(1) on E \ V.
- Im G on V: |psi'| <= |phi'| + sup_V|B'| |phi| <= eps/2 + o(1).
- Re G on V: let x be in V. Since k = phi'/B + B'phi/B^2, and C from (2.2) is linear,
 B(x)Re G_2(x) - Re G_phi(x) = C[B(x)k - phi'](x) = (1/2pi) int phi'(t) ((B(x)-B(t))/B(t)) cot((t-x)/2) dt +
B(x) C[s](x), s := B'phi/B^2.
 With |cot(y/2)| <= 2/|y| the first term is at most (1/2pi)(2L_V/c_V) 2delta = o(1). For the second, |s| <= C_V
delta and |s'| <= C_V, so |Cs(x)| <= (1/2pi)[int_0^delta 2C_V y (2/y) dy + int_delta^pi 2C_V delta (2/y) dy] =
o(1).
 So B Re G_2 = Re G_phi + o(1) on V, and |Re G| = |B| |B Re G_2| <= C_1 + o(1) on V by Proposition A (ii), (iv).

So for small delta ||Im G|| <= eps, ||Re G|| <= C_1+1. By Proposition A (iii), (iv) g >= c_1 - o(1) on K_+, g <=
-c_1 + o(1) on K_-, and |g| <= C_1+1 on E. Hence y^*(g) = int g dmu >= (c_1-o(1))(1-rho)||mu|| -
(C_1+1)rho||mu||, which is >= (c_1/2)||mu|| if first rho and then delta are small. This is (6.1). []

### 6.3 Conclusion

Suppose dim ker Tr^+ < infinity. r_1 := s_1/(1+s_1) is in A(D) (value 1 at a_1'), real on T \ Gamma_1 and at
a_1, not constant. Let R = p(r_1), p a real polynomial. B^2R is real on T \ Gamma, so B^2R is in X^+, and
Re(B^2R) = B y on E with y := BR|_E in Y. By Lemma 7 there are G_n in X^+ with Re G_n = B y on E, ||Im G_n|| <=
1/n, ||Re G_n|| <= C_5||y||. Then B^2R - G_n is a bounded sequence in the finite-dimensional space ker Tr^+; for
a subsequence it converges to some M in ker Tr^+. So G_n -> B^2R - M =: G_0 uniformly, Im G_0 = 0 on T, G_0 is a
real constant, and G_0 = Re G_0 = B^2R = 0 at a_1. So B^2R = M is in ker Tr^+ for every real polynomial p. But
these functions form an infinite-dimensional space, since B is not 0 and r_1 is not constant. Contradiction. So
dim ker Tr^+ = infinity, ker Tr != {0}, and E is not in U (Lemma 1). []

### 6.4 The special case

Let E consist of 1, the points e^{i pi/2^n} (n >= 1) and two-sided sequences between neighbours. E is countable
and closed, E' = {0} u {pi/2^n : n >= 1}, E'' = {0}, and 0 is an end point of a gap that contains the open lower
half circle. (pi/2 is an end point of the same gap.) So E_* is contained in {pi/2^n : n >= 2}, and sum
dist(b,0)^{1/2} <= sum (pi/2^n)^{1/2} < infinity. **By 2(a) E is not in U, whatever the two-sided sequences
are.** If E_* is infinite, its points in decreasing order satisfy b_{k+1} <= b_k/2, so E is in S_3 by 2(b); if
E_* is finite, by Statement 1.

## 7. STATEMENT 2(c) IS TRUE

**Theorem C.** Let 2pi > b_1 > b_2 > ... > 0, b_k -> 0. There are numbers t_j > 0 (j >= 1), depending only on
the sequence (b_k), such that the following holds. Let E be a closed null set that contains all b_k and
satisfies for all j >= 1
(7.1) int_{b_{j+1}}^{b_j} dist(t,E) [ 1/sin^2((b_j-t)/2) + 1/sin^2((t-b_{j+1})/2) ] dt <= t_j.
(i) If sum b_k^{1/2} = infinity, then E is in U. (ii) If sup b_{k+1}/b_k = 1, then E is not in S_3.

(E may have arbitrary further points in (b_1, 2pi), and 0 may be a limit point from both sides.)

### 7.1 Preparations

We always require sum t_j <= 1. For N >= 1 let U_N = (0,b_{N+1}), Gamma_N = T \ U_N (closed arc), Omega_N = C^ \
Gamma_N, tau_N = sum_{j>=N+1} t_j <= 1.

(7.2) If x in T \ U_N, or x = b_k with k >= N+2, then int_{U_N} dist(t,E)/sin^2((x-t)/2) dt <= tau_N.
Proof. Let j >= N+1; x is not in (b_{j+1},b_j). For t in (b_{j+1},b_j) we can choose the representative of x
with y = (x-t)/2 in [(b_j-t)/2, pi-(t-b_{j+1})/2], a subinterval of (0,pi); sin is concave on [0,pi], so sin y
is at least the smaller of the values at the end points, and 1/sin^2 y is at most the bracket in (7.1). Sum over
j.

Fix G in X with ||G|| <= 1, h = Im G|_T. For measurable F in T put
K_F(z) = (i/pi) int_F h(t) e^{it}/(e^{it}-z) dt, z not in closure(F).
(7.3) K_T = G in D, K_T(z) = conj(G(1/conj z)) for |z| > 1; so |K_T| <= 1 off T.
[int_T h = 2pi Im G(0) = 0, (e^{it}+z)/(e^{it}-z) = 2e^{it}/(e^{it}-z) - 1 and the formula before (2.1) give the
first part. For |z| > 1, e^{-it}/(e^{-it}-1/z) = z/(z-e^{it}) = 1 - e^{it}/(e^{it}-z), so conj(K_T(1/conj z)) =
-(i/pi) int h (1 - e^{it}/(e^{it}-z)) dt = K_T(z).]
(7.4) If int_F h = 0 and x is not in closure(F): K_F(e^{ix}) = (1/2pi) int_F h(t) cot((t-x)/2) dt, a real
number, because i e^{it}/(e^{it}-e^{ix}) = i/2 + (1/2)cot((t-x)/2).

Let A_N = K_{Gamma_N}, analytic in Omega_N, and R_N = K_{U_N}, analytic off closure(U_N); K_T = A_N + R_N off T.
Since 0 and b_{N+1} are in E and E is null, int_{U_N} h = sum over gaps in U_N = 0, hence also int_{Gamma_N} h =
0.

(7.5) For k >= N+2: |Re G(b_k) - A_N(b_k)| <= tau_N/4pi.
Proof. By (2.1) Re G(b_k) = lim_{r->1} (1/2pi)(int_{Gamma_N} + int_{U_N}) h(t) q_r(t-b_k) dt. The first part
tends to A_N(b_k) by (7.4), as dist(b_k,Gamma_N) > 0; the second is <= tau_N/4pi by Lemma 2 (b_k is in E, so in
no gap) and (7.2).

(7.6) |A_N| <= 2 in Omega_N.
Proof. (a) Let e^{ix} be in the interior of Gamma_N. By (7.4), Lemma 2 and (7.2) |R_N(e^{ix})| <= tau_N/4pi <=
1. As A_N = K_T - R_N near e^{ix} off T, limsup |A_N(z)| <= 2 for z -> e^{ix}, z in Omega_N.
(b) Growth at the end points e of Gamma_N (e = 1, e = e^{ib_{N+1}}). For z = re^{ix} we have |e^{it}-z| >=
max(|1-r|, |t-x|/pi) (for |t-x| <= pi/2 the distance of e^{it} from the ray through e^{ix} is sin|t-x|, for
|t-x| >= pi/2 it is 1). So with d = dist(z,F): |K_F(z)| <= (1/pi) int_{-pi}^{pi} ds/max(d,|s|/pi) <= 2 +
2log^+(1/d). Let z = re^{ix} in Omega_N \ T be near e = e^{ia}. If e^{ix} is on the side of closure(U_N), then
|t-x| >= |x-a| for t in Gamma_N, so dist(z,Gamma_N) >= max(|1-r|,|x-a|/pi) >= |z-e|/5, and |A_N(z)| <= 2 +
2log^+(5/|z-e|). If e^{ix} is on the side of Gamma_N, then dist(z,U_N) >= |z-e|/5 and |A_N(z)| <= |K_T(z)| +
|R_N(z)| <= 3 + 2log^+(5/|z-e|). By continuity this holds in Omega_N near e.
(c) Let w_N be the Moebius map with w_N(1) = 0, w_N(e^{ib_{N+1}}) = infinity, w_N(U_N) = (0,infinity); it maps
Omega_N onto C \ (-infinity,0], and s_N = w_N^{1/2} maps Omega_N conformally onto H_+ = {Re s > 0}. Let
f_N(s_N(z)) = A_N(z), f_N analytic in H_+. By (a) limsup|f_N| <= 2 at each point of iR \ {0}; by (b) |f_N(s)| <=
C + 4|log|s|| near 0 and near infinity, because |z-e| is comparable with |s|^2 resp. |s|^{-2}. For eta > 0 the
function |f_N| - 2 - eta Re(s^{1/2}+s^{-1/2}) is subharmonic in H_+, and Re s^{+-1/2} >= 2^{-1/2}|s|^{+-1/2}. So
its limsup is <= 0 at every point of iR \ {0}, and it tends to -infinity at 0 and infinity. By the maximum
principle it is <= 0. Let eta -> 0. []

Put s_{N,k} = s_N(b_k) > 0 for k >= N+2. Since w_N(e^{it}) ~ lambda_N t for t -> 0+ with lambda_N > 0,
(7.7) s_{N,k} ~ (lambda_N b_k)^{1/2} as k -> infinity (N fixed).

### 7.2 Proof of (i)

Let sum b_k^{1/2} = infinity. For fixed N, sum_k s_{N,k} = infinity by (7.7). Let Q_N be the compact set
s_N({|z| <= 1/2}) in H_+. As |(s-c)/(s+c)|^2 = 1 - 4c Re s/|s+c|^2 <= exp(-4c Re s/|s+c|^2) for c > 0, the
products prod_{k=N+2}^{n} (s-s_{N,k})/(s+s_{N,k}) tend to 0 uniformly on Q_N for n -> infinity. Choose n =
n_N >= N+2 such that this product, called P_N, satisfies |P_N| <= 1/N on Q_N. Let J_N = {N+2,...,n_N},
P_N^{(k)} = P_N without the factor with index k, and
l_{N,k}(s) = [P_N^{(k)}(s)/P_N^{(k)}(s_{N,k})] * 2s_{N,k}/(s+s_{N,k}),  L_N = sum_{k in J_N}
2/|P_N^{(k)}(s_{N,k})| < infinity.
Then |l_{N,k}| <= 2/|P_N^{(k)}(s_{N,k})| in H_+ and l_{N,k}(s_{N,i}) = delta_{ik} for i, k in J_N. J_N and L_N
depend only on (b_k) and N. **Choice of the t_j:**
t_j = 2^{-j} min{1, 1/(N L_N) : 1 <= N < j}. Then sum t_j <= 1 and tau_N <= 1/(N L_N) for all N >= 1.

Let E satisfy (7.1), G in X, Tr G = 0, ||G|| <= 1. By (7.5) |f_N(s_{N,k})| = |A_N(b_k)| <= tau_N/4pi for k in
J_N. So g_N := sum_{k in J_N} f_N(s_{N,k}) l_{N,k} satisfies |g_N| <= tau_N L_N <= 1/N. f_N - g_N is bounded by
3 and vanishes at the zeros of the finite Blaschke product P_N; |P_N| = 1 on iR and at infinity, so by the
maximum principle |f_N - g_N| <= 3|P_N|. On Q_N: |f_N| <= 4/N. That is |A_N(z)| <= 4/N for |z| <= 1/2. Moreover
|R_N(z)| <= (1/pi) b_{N+1}/(1-|z|) <= b_{N+1}. So |G(z)| = |A_N(z)+R_N(z)| <= 4/N + b_{N+1} for |z| <= 1/2 and
all N. Hence G = 0. Tr is injective, E is in U. []

### 7.3 Proof of (ii)

Let sup b_{k+1}/b_k = 1 (t_j as above, or t_j = 2^{-j} if sum b_k^{1/2} < infinity). All quotients are < 1, so
limsup b_{k+1}/b_k = 1. Fix N. By (7.7) limsup_k s_{N,k+1}/s_{N,k} = 1, so there is k = k(N) >= N+2 with
(s_{N,k}-s_{N,k+1})/(s_{N,k}+s_{N,k+1}) <= 1/N. Schwarz-Pick for f_N/2: H_+ -> closed unit disc gives
|f_N(s)-f_N(s')| <= 4|s-s'|/|s+conj s'|. With (7.5): |Re G(b_k) - Re G(b_{k+1})| <= 4/N + 2tau_N/4pi for all
G in X with ||G|| <= 1. So mu_N := delta_{b_k} - delta_{b_{k+1}} (k = k(N)) has ||mu_N|| = 2 and ||Tr^*
mu_N|| <= 4/N + tau_N -> 0. Tr^* is not bounded below; by (F1) Tr is not onto. []

### 7.4 The sets of Statement 2(c)

Let 0 < c < 2pi, b_k in (0,c) decreasing strictly to 0, t_j as in Theorem C. In (p,q) = (b_{j+1},b_j) let e_0 =
(p+q)/2, e_{i+1} = e_i + (v/4)(q-e_i)^2 for i >= 0, e_{i-1} = e_i - (v/4)(e_i-p)^2 for i <= 0, where 0 < v <= 1,
v(q-p) <= 1. Then q-e_{i+1} >= (3/4)(q-e_i) > 0 for i >= 0, and e_i increases to a limit e with (q-e)^2 = 0, so
e_i -> q; similarly e_i -> p for i -> -infinity. For t in [e_i,e_{i+1}], i >= 0, dist(t,{e_i}) <=
(v/4)(q-e_i)^2 <= (v/4)(16/9)(q-t)^2 <= v(q-t)^2 and q-t <= t-p; symmetrically on the left. So dist(t,{e_i}) <=
v min(t-p,q-t)^2 on (p,q), and since y/sin(y/2) increases on (0,2pi), the integral in (7.1) is at most
2v(q-p)(b_1/sin(b_1/2))^2 <= t_j if v = v_j is small. In (b_1,c] take the one-sided sequence e_0 = c, e_{i+1} =
e_i - (v/4)(e_i-b_1)^2, v(c-b_1) <= 1, v <= 1; it decreases to b_1 and dist(t, {e_i}) <= v(t-b_1)^2 on (b_1,c).
Let E consist of 0, all b_k and all these points. E is countable, closed, E in [0,c], E' = {0} u {b_k}, E'' =
{0}. 0 is an end point of the gap (c,2pi), so M_E(0) = infinity; M_E = infinity at isolated points. M_E(b_k) <
infinity: the part over (0,b_1) is <= sum t_j (as in (7.2), because b_k is in no (b_{j+1},b_j)); the part over
(b_1,c) is finite since dist(t,E) <= v(t-b_1)^2; the part over (c,2pi) is finite since 0 < b_k < c. So E_* =
{b_k}. By Theorem C: E is in U if sum b_k^{1/2} = infinity; E is not in S_3 if sup b_{k+1}/b_k = 1. []

## 8. STATEMENT 3 IS TRUE

Homeomorphisms of T map gaps to gaps, end points to end points, limit points to limit points; so h(E)'_b =
h(E'_b).

**8.1. If E'_b is finite, then h(E) is in S_3 and not in U for every h.** The points of E' \ E'_b are end points
of gaps, so they are countably many; E \ E' (isolated points) is countable. So E and h(E) are countable, h(E) is
a closed null set, and h(E)_* is contained in the finite set h(E)'_b (Remark in 3.1). Apply Statement 1.

**8.2. If E is uncountable, there is h with h(E) in U and h(E) not in S_3.**
First, there is h with |h(E)| > 0. If |E| > 0 take h = id. If |E| = 0, let P be a non-empty perfect subset of E
(F8); P is null, so nowhere dense; rotate so that 0 is not in P. P contains a homeomorphic image of the Cantor
set, so it carries a probability measure without atoms; let v(t) be its mass on [0,t]: v is continuous,
non-decreasing, v(0) = 0, v(2pi) = 1, and v is constant on every gap of P. h(t) = t/2 + pi v(t) is a
homeomorphism of [0,2pi] onto itself, so of T. The images of the gaps of P have total length pi (P is null), so
|h(P)| = pi.
Now let E be a closed set with |E| > 0 (write E for h(E)).
E in U: let u in H^1_harm, u = 0 and D_n u = 0 on E. At every limit point of E u_t = 0. E \ E' is countable, so
G_u = D_n u - i u_t = 0 on a set of positive measure, G_u = 0 by (F4), u is constant, u = 0.
E not in S_3: if E = T then {u: u = 0 on E} = {0} and the map is not onto. Let E != T; then |T \ E| > 0.
Suppose the map is onto C(E).
The space {u in H^1_harm: u = 0 on E} is a Banach space with the norm ||G_u|| (the G_u form a closed subspace of
A(D), because u(x) = -int_{x_0}^x Im G_u dt for a fixed x_0 in E), so by the open mapping theorem there is C
such that every f in C(E) is D_n u|_E for some u = 0 on E with ||G_u|| <= C||f||. Let 0 < eps < 1 and k in
H^infinity with |k| = 1 a.e. on E, |k| = eps a.e. on T \ E (F6). For G = G_u and real a, int_T G e^{ia} k dt =
2pi G(0)e^{ia}k(0) = 0, and G = D_n u is real a.e. on E. So
|int_E f Re(e^{ia}k) dt| = |Re int_{T \ E} G e^{ia}k dt| <= 2pi eps C||f|| for all f in C(E),
hence int_E |Re(e^{ia}k)| dt <= 2pi eps C. Add this for a = 0 and a = -pi/2: |E| = int_E |k| dt <= 4pi eps C for
all eps in (0,1). Contradiction.

**8.3. If E is countable and E'_b is infinite, there is h with h(E) in U and h(E) not in S_3.**
E'_b has a limit point a. After a rotation, and a reflection if necessary, a = 0 and there are d_k in E'_b,
2pi > d_1 > d_2 > ... > 0, d_k -> 0. Let b_k = k^{-2}: 2pi > b_1, sum b_k^{1/2} = infinity and b_{k+1}/b_k -> 1.
Let t_j be the numbers of Theorem C for (b_k). As d_j and d_{j+1} are bilateral limit points, E accumulates at
each of them from both sides (if E had no points in (x,x+r) or (x-r,x), x would be an end point of a gap). So
there are points e_i^{(j)} in E, i in Z, strictly increasing in i, in (d_{j+1},d_j), tending to d_j for i ->
infinity and to d_{j+1} for i -> -infinity. Let f_i^{(j)} in (b_{j+1},b_j) be the two-sided sequence
constructed in 7.4 for which (7.1) holds. Define h: [0,2pi] -> [0,2pi] by h(0) = 0, h(d_j) = b_j, h(e_i^{(j)}) =
f_i^{(j)}, h affine between neighbouring points e_i^{(j)}, e_{i+1}^{(j)}, and h affine from [d_1,2pi] onto
[b_1,2pi]. h is strictly increasing and onto, so h is a homeomorphism of T. h(E) is countable and closed, so
null; it contains all b_k and all f_i^{(j)}, so dist(t,h(E)) <= dist(t,{f_i^{(j)}: i in Z}) on (b_{j+1},b_j) and
(7.1) holds for h(E). By Theorem C h(E) is in U and not in S_3.

8.1 gives (E'_b finite) => the two other properties; 8.2 and 8.3 show that each of the two other properties
fails if E'_b is infinite (if E'_b is infinite, E is either uncountable or countable). []

## 9. STATEMENT 4 IS TRUE

Let E lie in the arc [0,L_0]; Q_k = the set of the 2^k closed arcs of generation k, each of length l_k = L_0
2^{-k} P_k (P_0 = 1). |E| = lim L_0 P_k = 0. The gap of generation i in an arc J of generation i-1 has length
eps_i l_{i-1}; it lies between the two "children" of J, which have length l_i.

### 9.1 Part (a)

Let x in E and let J_{i-1} be the arc of generation i-1 that contains x, I_i the gap of generation i in J_{i-1}.
For t in I_i: |x-t| <= l_{i-1}, sin^2((x-t)/2) <= l_{i-1}^2/4, and int_{I_i} dist(t,E) dt = |I_i|^2/4. The gaps
I_1, I_2, ... are different, so M_E(x) >= sum_i |I_i|^2/l_{i-1}^2 = sum_i eps_i^2 = infinity. So E_* is empty,
and E is in S_3 (and not in U) by Statement 1. []

### 9.2 Part (b)

Let sum eps_j^2 < infinity and limsup P_k log(1/eta_k) = infinity. Then eps_j -> 0, eta_k -> 0, eta_k > 0. For
large k put
n = n_k = the smallest integer >= log_2(1/eta_k), m = k+n, kap = 1/(32n).
Then 2^{-n} <= eta_k, n <= 1 + log_2(1/eta_k), n eta_k -> 0. We consider only k so large that eps_i <= 1/2 for
i > k, n >= 8 and n eta_k <= 1/16. Constants C depend only on L_0.

Let G in X, Tr G = 0, ||G|| <= 1, h = Im G|_T. We show G = 0. Let F_k be the union of the arcs in Q_k, |F_k| =
L_0 P_k. With K_F from 7.1 let A = K_{T \ F_k}, R = K_{F_k}, so G = A + R in D by (7.3). E is null and F_k \ E
is the union of the gaps of generation > k; so int_{F_k} h = 0 = int_{T \ F_k} h. A is analytic in a
neighbourhood of every interior point of F_k, and there by (7.4)
(9.1) A(e^{ix}) = (1/2pi) int_{T \ F_k} h(t) cot((t-x)/2) dt,  |dA(e^{ix})/dx| <= (1/4pi) int_{d <= |s| <= pi}
ds/sin^2(s/2) = (1/pi) cot(d/2) <= 1/d, d = dist(x, T \ F_k).

**Step 1: |A(x)| at points of E.** Let x be in E and in the interior of F_k. As in (7.5) (use (2.1), Re G(x) =
0, Lemma 2 for the gaps in F_k)
(9.2) |A(e^{ix})| <= (1/4pi) int_{F_k} dist(t,E)/sin^2((x-t)/2) dt <= C sum_{i>k} sum_{I gap of generation i}
|I|^2/dist(x,I)^2.
[dist(t,E) <= |I|/2 on I; |x-t| <= L_0 < 2pi, and sin(y/2) >= y sin(L_0/2)/L_0 on (0,L_0]. Here and in Steps 2,
3 distances inside [0,L_0] are ordinary distances on the line.]

**Step 2: good arcs and central points.** Let J in Q_k. An arc J' in Q_m, J' in J, is called good if dist(J', bd
J) >= kap l_k and dist(J',I) >= kap l_{i-1} for all gaps I in J of generations i in {k+1,...,m} with kap
l_{i-1} >= l_m.
The good arcs in J have total length >= l_k/2: The arcs of Q_m in J have total length 2^n l_m = l_k
prod_{k<i<=m}(1-eps_i) >= l_k(1 - sum_{k<i<=m} eps_i) >= l_k(1 - (n eta_k)^{1/2}) >= (3/4) l_k (Cauchy-Schwarz).
We have l_m <= 2^{-n} l_k <= kap l_k because n >= 8. If the first condition fails, J' lies within distance kap
l_k + l_m <= 2kap l_k of an end point of J: total length <= 4kap l_k. If the second fails for I of generation i,
J' lies in one of the two arcs of length kap l_{i-1} + l_m <= 2kap l_{i-1} adjacent to I: total length <= 4kap
l_{i-1}. J contains 2^{i-1-k} gaps of generation i, and 2^{i-1-k} l_{i-1} <= l_k. So the bad arcs have total
length <= 4kap l_k + 4kap n l_k <= 8 kap n l_k = l_k/4.
Central point: for J' in Q_m let J_m = J', J_{m+1} = left child of J_m, J_{m+2} = right child of J_{m+1},
J_{m+3} = left child of J_{m+2}, and so on alternately; {x'} = intersection of the J_i. x' is in E. For i > m
let I_i be the gap of generation i in J_{i-1}. J_i is adjacent to I_i on one side, say (the other case is
symmetric) J_i is the left child of J_{i-1}. Then J_{i+1} is the right and J_{i+2} the left child of the
respective arc, so the right child of J_{i+1} lies between x' and I_i, and dist(x',I_i) >= l_{i+2} >=
l_{i-1}/64. In the same way dist(x', bd J_m) >= l_{m+2} >= l_m/16.

**Step 3: |A| <= C n^2 eta_k on good arcs.** Let J' in Q_m be good, J' in J in Q_k, x' its central point. We
estimate the double sum in (9.2) at x = x'. Let i > k.
- Gaps I of generation i in arcs J'' of Q_{i-1} that do not contain x'. dist(I, bd J'') = l_i >= l_{i-1}/4. The
  r-th such arc J'' to the left (right) of x' has distance >= (r-1) l_{i-1} from x', so dist(x',I) >= (r-3/4)
  l_{i-1}. These gaps contribute at most 2 eps_i^2 sum_{r>=1} (r-3/4)^{-2} <= 36 eps_i^2.
- The gap I of generation i in the arc of Q_{i-1} that contains x'. If i > m: dist(x',I) >= l_{i-1}/64,
  contribution <= 64^2 eps_i^2. If k < i <= m and kap l_{i-1} >= l_m: dist(x',I) >= kap l_{i-1} since J' is
  good, contribution <= eps_i^2/kap^2. If k < i <= m and kap l_{i-1} < l_m: I is outside J', so dist(x',I) >=
  dist(x', bd J') >= l_m/16 >= kap l_{i-1}/16, contribution <= 256 eps_i^2/kap^2.
Sum over i > k: |A(x')| <= C(1 + kap^{-2}) eta_k <= C n^2 eta_k. For x in J' we have dist(x, T \ F_k) >= kap
l_k, so by (9.1) |A(x) - A(x')| <= l_m/(kap l_k) <= 32 n 2^{-n} <= 32 n eta_k. Hence |A| <= C n^2 eta_k on every
good arc, and C n^2 eta_k <= eta_k^{1/2} for all large k, as n <= 1 + log_2(1/eta_k).

**Step 4: Jensen.** Let S_k be the union of all good arcs: |S_k| >= |F_k|/2 = L_0P_k/2, |A| <= eta_k^{1/2} on
S_k. R(z) = 2i sum_{j>=0} z^j (1/2pi) int_{F_k} h(t)e^{-ijt} dt, so ||R||_{H^2} <= 2, ||A||_{H^2} =
||G-R||_{H^2} <= 3. Fix z in D, p = (1-|z|)/(1+|z|), so p <= P_z <= 1/p. If A is not identically 0, (F5) and
log^+ y <= y^2 give
log|A(z)| <= (1/2pi) int_T P_z log^+|A| dt - (1/2pi) int_{S_k} P_z (1/2)log(1/eta_k) dt <= 9/p - (p L_0/8pi) P_k
log(1/eta_k).
By hypothesis the right side tends to -infinity along a sequence of k. Along this sequence A(z) = A_k(z) -> 0.
Moreover |R(z)| <= (1/pi)|F_k|/(1-|z|) = L_0P_k/(pi(1-|z|)) -> 0. So G(z) = 0. As z in D was arbitrary, G = 0,
Tr is injective, E is in U. []

## 10. CHECKS (my own proof read as a hostile referee)

1. *Signs and kernels.* Checked by hand on G = z, iz and numerically: |q_r'| <= 1/(2 sin^2), q_r <= cot, (2.4)
(against the Fourier multiplier |n|), (7.4), H' = -k/(2z).
2. *Trivial sets.* E finite: E_* is empty, X is as in Lemma 1 (one point: one gap with equal end points),
Statement 1 applies. E = T and |E| > 0 occur only in 8.2 and are treated there without Lemma 1.
3. *Prop. A.* Uses only: the arcs are disjoint, |W| = dist(W,E), M_E = infinity on K. The constants 10, 44, 1/8,
1/16 do not depend on E, K, eps. The point where a naive argument could fail (small arcs added later might push
the potential up at arcs selected earlier) is covered by Lemma 6: arcs of length <= |W| contribute at most 10 at
W. The contradiction in (d) needs S_Sel(x) < infinity, which is (c). Simulation (two-sided geometric sequence;
Cantor sets with eps_j = 1/2 and eps_j = (j+1)^{-1/2}; eps = 1, 0.3): sup eps S_Sel <= 1.5 and eps S_Sel >= 1.0
at the test points of K.
4. *Corollary B* has an absolute constant and allows ||Im G|| <= eps for every eps; both facts are used (the
second for "not in U" and for 2(a)).
5. *Statement 1.* The lower bound on a subspace of finite codimension is not enough; injectivity of Tr^* (Lemma
3) is needed and proved for all closed null sets. In "not in U" the constant A depends on E but not on eps', and
eps' is chosen after A.
6. *2(b).* I_0 is the only gap on which G_c is not real, so all other mean value conditions are trivial; the two
remaining conditions cost codimension 2. b_k is never the other end point of I_0, because M_E = infinity there.
7. *2(a).* Only half of the gap I(j) is used as slit: otherwise B would not be real and smooth on both sides of
the second end point of I(j), which can lie in E \ Z. Exact zeros on Z are kept in every step (G = B^2G_2), so
the errors stay in the weighted class B*Y; this is what makes the iteration converge although E_* is infinite.
sum dist^{1/2} < infinity is used only for the convergence of the P_j. The mean value conditions on I_1,...,I_p
and Re G(0) = 0 are handled by dimension count, not by estimates. Numerical test of G = B^2G_2 with five zeros:
Re G/B - Re G_phi, Im G on the slit and Re G/B off V tend to 0 linearly in the size of the arcs.
8. *2(c).* No circularity: J_N, L_N depend only on (b_k), N; t_j is chosen after L_N, N < j. The contribution of
the coarse gaps (index <= N) to Re G(b_k) does not tend to 0 as k -> infinity; that is why it is put into A_N
and why N -> infinity is needed (with one fixed N the argument would be wrong). The splitting point is b_{N+1},
a limit point of E from both sides, not c: at an isolated point of E the function A_N could have a logarithmic
pole and (7.6) would fail.
9. *Consistency.* 2(a) and 2(c)(i) exclude each other exactly by sum b_k^{1/2} < infinity or = infinity; 2(b)
and 2(c)(ii) by sup b_{k+1}/b_k < 1 or = 1. The set in 8.3 has b_k = k^{-2}, so it is not covered by 2(a), 2(b).
10. *Statement 3.* Only the points b_k and the gaps in (0,b_1) enter Theorem C; so it applies to h(E) although E
can be complicated elsewhere (and between the b_k).
11. *Statement 4(b).* The hypothesis is used only in Step 4; the set S_k must have measure >= const |F_k|, which
is why bad arcs are counted by length and kap = 1/(32n) (not a constant) is needed. Simulation for three
sequences eps_i = c(i+s)^{-3/4}: proportion of good arcs 0.74 - 0.88 (needed 0.5), the double sum in (9.2) at
central points of good arcs is <= 550 n^2 eta_k. The class in (b) is not empty: eps_j = 1/(j log j loglog j) for
large j.
12. *Textbook facts used:* only (F1)-(F8). Carleson's interpolation theorem and fast approximation of boundary
values were not needed (geometric sequences are interpolated by hand in Section 5; finite Blaschke products
suffice in Section 7).

Working conditions: no file or git command of the repository was opened, no web search, no sub-agents, no hints.

## 11. VERDICTS

- 1: RECONSTRUCTED (true as stated, complete proof: Sections 2-4)
- 2(a): RECONSTRUCTED (true as stated, Section 6)
- 2(b): RECONSTRUCTED (true as stated, Section 5)
- 2(c): RECONSTRUCTED (both halves true as stated, Section 7)
- 3: RECONSTRUCTED (true as stated, Section 8)
- 4(a): RECONSTRUCTED (true as stated, Section 9.1)
- 4(b): RECONSTRUCTED (true as stated, Section 9.2)
- Special case: NEVER in U, for every choice of the two-sided sequences; always in S_3 (Section 6.4)
```
