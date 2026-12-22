<!-- Blind reconstruction: P306, stronger form of the theorems on sums of zonal harmonics (Theorem 1: the equivalence without any condition on max|c_j|; Theorem 2: number of nodal domains on every closed manifold; Corollary 3: explicit example on S^2); result: RECONSTRUCTED, all parts.
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-3dbaf12d-501e-51a0-bdb3-8cc5cddfa758) that saw only the statement, and no hint (the statement contained a note that there is no assumption max|c_j| -> 0, and it allowed one known fact of Nazarov and Sodin without proof), not our proof; last part sent 20:12 UTC, 22 December 2026;
3 part(s), joined here without changes by the coordinator. No human has checked this text. -->

TASK 3 (random waves), FINAL RESULT, PART 1 of 3. No interim state will follow; the work is finished.

VERDICTS
- Theorem 1, (ii) => (iii): RECONSTRUCTED
- Theorem 1, (iii) => (i): RECONSTRUCTED
- Theorem 1, (i) => (ii): RECONSTRUCTED (the last claim about int w psi_l^2 too)
- Theorem 2, lower bound: RECONSTRUCTED
- Theorem 2, upper bound: RECONSTRUCTED
- Corollary 3: RECONSTRUCTED
I found nothing false in the statement. Quoted without proof: see the header. The rereading is my own, not an independent check.
Part 1: Sections 0-3. Part 2: Sections 4-6 and 7 up to 7.2. Part 3: Lemma 8 to the end, and where to look first for an error.

===== BLIND-W.md, beginning =====

# BLIND-W: random wave model for sums of zonal harmonics, and nodal domains

Statement saved: 22 December 2026, 19:38 UTC (date -u). First complete text: 19:51 UTC; corrected after rereading: 20:09 UTC.
Verdict: Theorem 1: (ii) => (iii) RECONSTRUCTED, (iii) => (i) RECONSTRUCTED, (i) => (ii) RECONSTRUCTED, last claim RECONSTRUCTED. Theorem 2: lower bound RECONSTRUCTED, upper bound RECONSTRUCTED. Corollary 3: RECONSTRUCTED.
Quoted without proof: Szego's asymptotic formula for Jacobi polynomials, interior elliptic estimates, the Sobolev inequality for W^{1,1}, Jordan-Brouwer separation, Weyl equidistribution, standard probability theorems, and the given FACT.

## 0. Statement (word for word)

SETTING. M is a closed Riemannian manifold of dimension d >= 2, |M| its volume, sigma its normalized volume measure. For every x in M fix a linear isometry e_x : R^d -> T_xM that depends measurably on x. For a function f on M and lam > 0 let f^x(z) = f(exp_x(lam^{-1} e_x z)), z in R^d. F is the real centred stationary Gaussian field on R^d with covariance gamma(z-z'), gamma(z) = integral over S^{d-1} of cos<z,w> dw (normalized measure); it is smooth and Delta F + F = 0. B_R = {|z| < R}.
Let f_n be real eigenfunctions, -Delta f_n = lam_n^2 f_n, lam_n -> infinity. The sequence "satisfies the RWM" if for all k >= 0, R > 0, every bounded continuous G : C^k(closure of B_R) -> R and every w in L^1(sigma)
   int_M w(x) G(f_n^x) dsigma(x) -> E G(F) int_M w dsigma     (f_n^x formed with lam = lam_n).
On the unit sphere S^d in R^{d+1} (dist = geodesic distance) let H_l be the space of real spherical harmonics of degree l, M_l = dim H_l, p_l = the Gegenbauer polynomial C_l^{((d-1)/2)} normalized by p_l(1) = 1 (d = 2: Legendre polynomial). For f in H_l always use lam = l+(d-1)/2 (this does not change the notion). For points y_1,...,y_N in S^d let sep be the minimum of 1 and of all dist(y_i,y_j), dist(y_i,-y_j), i < j.

THEOREM 1. For every l in an infinite set of positive integers let y_1,...,y_N in S^d (N = N(l), y_j = y_j(l)) with rho_l = sep(y_1,...,y_N) > 0 and let c_1,...,c_N be real with sum c_j^2 = 1. Let psi_l(x) = M_l^{1/2} sum_j c_j p_l(<x,y_j>). Suppose that log N(l) = o(log l) and log(1/rho_l) = o(log l) as l -> infinity. Then the following are equivalent:
 (i) psi_l satisfies the RWM;
 (ii) if x is uniformly distributed in S^d, then psi_l(x) converges in law to a standard normal variable;
 (iii) (1/2) sum_j c_j^2 (delta_{y_j} + delta_{-y_j}) -> sigma weakly.
If they hold, then also int w psi_l^2 dsigma -> int w dsigma for every continuous w.
(Note: there is NO assumption that max|c_j| -> 0.)

THEOREM 2. Let M be any closed (smooth) Riemannian manifold of dimension d >= 2 and f_n eigenfunctions with lam_n -> infinity that satisfy the RWM. Let N(f) be the number of connected components of {f != 0}. Then N(f_n)/lam_n^d -> |M| nu_d, where nu_d is the Nazarov-Sodin constant of F.

COROLLARY 3. d = 2; t_j = 2{j sqrt3}-1 ({.} fractional part), y_j = ((1-t_j^2)^{1/2} cos(2 pi j sqrt2), (1-t_j^2)^{1/2} sin(2 pi j sqrt2), t_j). If N(l) -> infinity are integers with log N(l) = o(log l), then psi_l(x) = ((2l+1)/N(l))^{1/2} sum_{j <= N(l)} P_l(<x,y_j>) satisfies the RWM, and N(psi_l)/l^2 -> 4 pi nu_2 > 0.

FACT that you may use without proof (Nazarov-Sodin): if N_R is the number of connected components of {F = 0} that are contained in B_R, then E|N_R/|B_R| - nu_d| -> 0 as R -> infinity, with nu_d > 0.

## 1. Could something be false? (heuristics, not part of the proof)

- A weight c_1 that does not tend to 0. Then the measures in (iii) have, along a subsequence, a weak limit with an atom, so (iii) contains max|c_j| -> 0. For (ii) low moments do not show it clearly, because the bounded cosine and the mixture of variances work in opposite directions. Example (numerical; d = 2, l = 1500, c_1^2 = 1/2, 39 other points): int cos(t psi_l) dsigma = 0.608, 0.114, -0.014 for t = 1, 2, 3; normal law: 0.607, 0.135, 0.011. But |psi_l| is large near +-y_1, so P(|psi_l| > s) >= c s^{-2d/(d-1)}. The tail excludes this case.
- int psi_l^4 dsigma need not be bounded, since int_0^pi (sin th)^{-2(d-1)} (sin th)^{d-1} dth = infinity. So moments are used only on small balls around good points, never globally.
- y and -y give the same function up to the sign (-1)^l; this is why sep contains dist(y_i,-y_j). N and 1/rho_l must enter only polynomially (that is, as l^{o(1)}) against a gain l^{-c}.
- Points x near some +-y_j: {min_j sin dist(x,y_j) < h} has measure <= C N h^d, which tends to 0 for h = min(1/N,1/log l).
- k-jets: tightness in C^k follows from the L^2 bound by elliptic regularity.
- Theorem 2. M need not be analytic and f_n may have critical zeros: nothing about {f_n = 0} is used below, not even that its measure is 0. Small domains: the volume is >= c lam^{-d}. Large or long domains: a domain of volume V lam^{-d} is counted through 1/V, so only long domains of bounded volume could do harm. They exist for other equations: Im exp(z^3) is harmonic in R^2 and its nodal domain {0 < arg z < pi/3, Im z^3 < pi} is unbounded with finite area. So it has to be proved that F a.s. has no unbounded nodal domain of finite volume (Lemma 8).
All statements should be true.

## 2. The RWM: tightness, frames, finite dimensional laws

C denotes constants that depend only on d, M and on parameters that are fixed in the respective proof; never on n, l, N, y_j, c_j, x.

LEMMA 1 (tightness). Let f_n be eigenfunctions on M, sup_n int f_n^2 dsigma < infinity, lam_n -> infinity, and form f_n^x with lam = lam_n(1+o(1)). For k, R, eta > 0 there is a compact set A in C^k(closure B_R) with sigma{x: f_n^x not in A} <= eta for all large n.
Proof. For large n z -> exp_x(lam^{-1}e_x z) is a diffeomorphism on B_{2R}. The metric pulled back by it and multiplied by lam^2 converges to the Euclidean metric in C^infinity(closure B_{2R}), uniformly in x, and f_n^x solves Lap f + (lam_n/lam)^2 f = 0 for this metric. Interior elliptic estimates give ||f_n^x||_{C^{k+1}(closure B_R)} <= C ||f_n^x||_{L^2(B_{2R})}. Moreover int_M ||f_n^x||^2_{L^2(B_{2R})} dsigma(x) <= 2 lam^d int_M int_{dist(x,y)<2R/lam} f_n(y)^2 dvol(y) dsigma(x) <= C int f_n^2 dsigma. Use Chebyshev and Arzela-Ascoli. QED

LEMMA 2. (a) If the convergence in the definition of the RWM holds for one measurable choice of frames, it holds for every other one. (b) If lam'_n/lam_n -> 1, the RWM with lam_n implies the RWM with lam'_n. (c) Let f_n be as in Lemma 1, and suppose that for all q, z_1..z_q in R^d, t_1..t_q in R and all w in a dense subset of L^1(sigma)
(2.1)  int w exp(i sum_a t_a f_n^x(z_a)) dsigma(x) -> exp(-(1/2) sum_{a,b} t_a t_b gamma(z_a-z_b)) int w dsigma.
Then f_n satisfies the RWM (with these frames and this lam).
Proof. (c) The exponentials are bounded by 1, so (2.1) holds for all w in L^1. Let w >= 0, int w dsigma = 1 (enough by linearity). By Levy's theorem (f_n^x(z_a))_a converges in law under w sigma to (F(z_a))_a. By Lemma 1 and absolute continuity the laws of f_n^x on C^k(closure B_R) under w sigma are tight. Every limit law has the finite dimensional laws of F, and these determine a Borel probability measure on C^k(closure B_R). So the laws converge to the law of F.
(b) f^x formed with lam'_n is H_n(f^x formed with lam_n), H_n(f) = f(s_n .), s_n = lam_n/lam'_n -> 1. If f_n -> f in C^k(closure B_{R+1}), then H_n(f_n) -> f in C^k(closure B_R). Apply the extended continuous mapping theorem.
(a) Let e' be the good frame, e_x = e'_x O_x with O_x in O(d) measurable; then f^{x,e} = f^{x,e'} o O_x. Let w in L^1, G bounded and continuous. Split O(d) into finitely many Borel sets of diameter < delta, choose O_i in the i-th set and let E_i be the set of x with O_x in the i-th set. The RWM for e' with weight w 1_{E_i} and functional f -> G(f o O_i) gives sum_i int_{E_i} w G(f_n^{x,e'} o O_i) dsigma -> E G(F) int w, because F o O_i has the law of F (gamma is radial). It remains to replace O_i by O_x. The laws of f_n^{x,e'} under |w| sigma converge, so they are tight: for eta > 0 there is a compact A with int |w| 1[f_n^{x,e'} not in A] dsigma <= eta for all n. (f,O) -> G(f o O) is uniformly continuous on A x O(d). So for small delta the error is <= eta int |w| + 2 eta sup|G|. QED

## 3. Zonal functions

om_d = |S^d|, th_j(x) = dist(x,y_j), s_j = sin th_j, lam = l+(d-1)/2, g_0 = -(d-1) pi/4. Szego's formula (Orthogonal Polynomials, Thm 8.21.13, alpha = beta = (d-2)/2) and M_l = (2l+d-1)/(d-1) binom(l+d-2,d-2) give, with a constant a_d > 0,
(3.1)  M_l^{1/2} p_l(cos th) = a_d (sin th)^{-(d-1)/2} [ cos(lam th+g_0) + O(1/(l sin th)) ],   1/l <= th <= pi-1/l.
Since |p_l| <= 1 and M_l <= C l^{d-1}, also M_l^{1/2}|p_l(cos th)| <= C (sin th)^{-(d-1)/2} for all th in (0,pi). As int M_l p_l(<x,y>)^2 dsigma(x) = 1 and th has the density (om_{d-1}/om_d)(sin th)^{d-1}, letting l -> infinity we get
(3.2)  (1/2) a_d^2 (om_{d-1}/om_d) pi = 1.
By the reproducing property int psi_l^2 dsigma = sum_{i,j} c_i c_j p_l(<y_i,y_j>). For i != j sin dist(y_i,y_j) >= 2 rho_l/pi, so the terms with i != j add up to at most C N (l rho_l)^{-(d-1)/2} = l^{-(d-1)/2+o(1)}. Hence
(3.3)  int psi_l^2 dsigma -> 1.

Kernel. For x != +-y and z in R^d let K_z(x,y) = (1/2) a_d^2 (sin dist(x,y))^{-(d-1)} cos<grad_x dist(x,y), e_x z>, K = K_0. As grad_x dist(x,-y) = -grad_x dist(x,y), K_z(x,.) is even; it is continuous on S^d \ {x,-x}. In polar coordinates y = exp_x(th v), |v| = 1, we have grad_x dist(x,y) = -v, so by (3.2)
(3.4)  int K_z(x,y) dsigma(y) = gamma(z) for all x,   int K(x,y) dsigma(x) = 1 for all y.

LEMMA 3. If probability measures mu_l -> mu weakly on S^d, then int K_z(.,y) dmu_l(y) -> int K_z(.,y) dmu(y) in L^1(sigma).
Proof. Let K_z^h = K_z chi(sin dist(x,y)/h), chi continuous, chi = 0 on [0,1], chi = 1 on [2,infinity). For fixed x K_z^h(x,.) is continuous on S^d, so int K_z^h(x,y) dmu_l(y) converges for every x, boundedly, hence in L^1(sigma). By Fubini the error of replacing K_z by K_z^h is, for every probability measure, at most sup_y int_{sin dist(x,y)<2h} K(x,y) dsigma(x) = |{th in (0,pi): sin th < 2h}|/pi <= C h. QED

For x != +-y_j let b_j(x) = a_d s_j(x)^{-(d-1)/2}, V_l(x) = (1/2) sum_j c_j^2 b_j(x)^2, mu_l = the measure in (iii). Then V_l = int K(.,y) dmu_l(y), int V_l dsigma = 1. Since b_j >= u means s_j <= (a_d/u)^{2/(d-1)},
(3.5)  sigma{b_j >= u} <= C u^{-2d/(d-1)} for u > 0,   sigma{b_j >= u} >= c u^{-2d/(d-1)} for u >= a_d.

LEMMA 4. Suppose c^*_l = max_j|c_j| -> 0. Let beta_j(x) be measurable with |beta_j| <= tau |c_j| b_j, tau fixed, Q_l = (1/2) sum_j beta_j^2. Then prod_j J_0(beta_j(x)) - exp(-Q_l(x)/2) -> 0 in sigma-measure.
Proof. By (3.5) sigma{max_j |c_j| b_j >= s} <= C sum_j (|c_j|/s)^{2+2/(d-1)} <= C s^{-2d/(d-1)} (c^*_l)^{2/(d-1)} -> 0 for each s > 0. So max_j|beta_j| -> 0 in measure. For |b| <= 1 |log J_0(b)+b^2/4| <= C b^4; so where max_j|beta_j| <= 1, |sum_j log J_0(beta_j)+Q_l/2| <= 2C Q_l max_j beta_j^2. Q_l <= tau^2 V_l is bounded in L^1. QED

===== END OF PART 1 (Section 4 follows in part 2) =====

TASK 3 (random waves), PART 2 of 3: BLIND-W.md, Sections 4-6 and Section 7 up to 7.2.

## 4. Non-resonance

For k in Z^N let |k|_1 = sum|k_j|, Phi_k = sum_j k_j th_j.

LEMMA 5. For m >= 1 there are C, kappa > 0 depending only on m, d such that for all points with sep >= rho in (0,1], all k in Z^N with 0 < |k|_1 <= m and all e' > 0:   sigma{x: |grad Phi_k(x)| < e'} <= C rho^{-C} e'^kappa.
Proof. Step 1 (sublevel sets). Let P be a polynomial on R^{d+1} of degree <= Dg, x_0 in S^d, P(x_0) != 0. Then sigma{x in S^d: |P(x)| <= delta |P(x_0)|} <= C(d) Dg delta^{1/(2 Dg)} for delta > 0.
In polar coordinates around x_0 sigma(E) <= C(d) sup_v |{t in (0,pi): cos t x_0+sin t v in E}|. On such a great circle P = e^{-i Dg t} q(e^{it}) with a polynomial q of degree <= 2 Dg, |q(1)| = |P(x_0)|. Let z_i be the zeros of q. For |z| = 1 |q(z)|/|q(1)| = prod|z-z_i|/|1-z_i| >= prod |z-z_i|/(1+|z_i|). So if |q(z)| <= delta|q(1)|, then |z-z_i| <= delta'(1+|z_i|) for some i, delta' = delta^{1/(2 Dg)} (delta < 1). If delta' < 1/3, then ||z_i|-1| <= |z-z_i| gives 0 < |z_i| < 2, so |z-z_i/|z_i|| <= 2|z-z_i| <= 6 delta'. So z lies in one of at most 2 Dg arcs of length <= 6 pi delta'. For delta' >= 1/3 the claim is trivial.
Step 2 (a polynomial). Let supp k = {1,..,q}, q <= m (renumber). For signs eta in {1,-1}^q let Xi_eta(x) = sum_j eta_j k_j grad th_j(x) = -sum_j eta_j k_j s_j^{-1}(y_j-<x,y_j>x), S = s_1...s_q. For a unit vector e in R^{d+1} put P_e = prod_eta ( S <Xi_eta,e> ). The factor -sum_j eta_j k_j (prod_{i!=j} s_i)(<y_j,e>-<x,y_j><x,e>) is a polynomial in x, s_1..s_q. If s_i is replaced by -s_i, the factor of eta becomes minus the factor of eta', eta' = eta with the i-th sign changed. There are 2^q factors, an even number, so P_e does not change. Hence P_e contains only even powers of s_i, and with s_i^2 = 1-<x,y_i>^2 it is on S^d a polynomial in x of degree <= Dg := 2^m(m+1). Since |y_j-<x,y_j>x| = s_j <= 1, every factor is <= m in modulus, and the factor of eta = (1,..,1) is <= |grad Phi_k|. So
(4.1)  |P_e(x)| <= m^{2^m} |grad Phi_k(x)|.
Step 3 (a point where P_e is not small). Let e, e_2 be orthonormal in T_{y_1}S^d (d >= 2), v = cos(al) e+sin(al) e_2, t = 2^{-m-2} rho/(5m), x_0 = exp_{y_1}(t v). Then |grad th_1(x_0)-v| <= t. In B(y_1,rho/2) we have s_j >= rho/pi for j >= 2, and the derivative of the R^{d+1}-valued map grad th_j is <= 1+1/s_j <= 5/rho. So <Xi_eta(x_0),e> = eta_1 k_1 cos(al)+A_eta+(error <= 5mt/rho = 2^{-m-2}), A_eta = sum_{j>=2} eta_j k_j <grad th_j(y_1),e> independent of al. The set of values cos(al) in [-1,1] with |eta_1 k_1 cos(al)+A_eta| < 2^{-q-1} for at least one eta has length <= 2^q 2^{-q} = 1 < 2. So for some al |<Xi_eta(x_0),e>| >= 2^{-q-1}-2^{-m-2} >= 2^{-q-2} for ALL eta. As S(x_0) >= c rho^m, |P_e(x_0)| >= c rho^C, with c, C depending on m, d.
Step 4. By (4.1) |grad Phi_k(x)| < e' implies |P_e(x)| <= C rho^{-C} e' |P_e(x_0)|. Use Step 1. QED

## 5. The phases become independent

h_l = min(1/N(l),1/log l), r = l^{-2/3}. "l^{o(1)}" is a quantity that is <= l^eta for every eta > 0 and l >= l(eta), uniformly in x. By assumption N, 1/rho_l, 1/h_l are l^{o(1)}. In this section e_x is the smooth frame on S^d \ {-p} given by parallel transport of a fixed isometry e_p along the geodesics from p. Fix z_1..z_q, t_1..t_q, tau = sum|t_a|, and put
   X_l(x) = sum_a t_a psi_l^x(z_a),   zeta_j(x) = sum_a t_a exp(i<grad th_j(x),e_x z_a>),   beta_j(x) = c_j b_j(x)|zeta_j(x)|,   |zeta_j| <= tau.

PROPOSITION 6. For every continuous w with compact support in S^d \ {-p}:   int w [ e^{i X_l} - prod_j J_0(beta_j) ] dsigma -> 0.   If all z_a = 0, this holds for all w in C(S^d).
Proof. C may depend on z_a, t_a, w, m.
(1) Good points. Fix m, L >= 1. Call x_0 in supp w good if
 (G1) s_j(x_0) >= 2h_l for all j;  (G2) |grad Phi_k(x_0)| >= l^{-1/6} for all k in Z^N, 0 < |k|_1 <= 2m;  (G3) V_l(x_0) <= L.
There are at most (2N+1)^{2m} such k. By Lemma 5 and Chebyshev the bad points have measure <= C N h_l^d+(2N+1)^{2m} C rho_l^{-C} l^{-kappa/6}+1/L = 1/L+o(1).
(2) Linearization. Let x_0 be good, x in B(x_0,r), l large, x^a = exp_x(lam^{-1}e_x z_a). On B(x_0,2r) s_j >= h_l, so |Hess th_j| <= 1/h_l, |grad b_j| <= C h_l^{-(d+1)/2}. Hence
   lam th_j(x^a) = lam th_j(x)+<grad th_j(x),e_x z_a>+O(1/(l h_l)),   <grad th_j(x),e_x z_a> = <grad th_j(x_0),e_{x_0} z_a>+O(r/h_l),
and b_j(x^a) = b_j(x_0)+O(r h_l^{-(d+1)/2}). With (3.1) and sum|c_j| <= N^{1/2} we get, uniformly in good x_0,
(5.1)  X_l(x) = T(phi(x))+O(l^{-2/3+o(1)}),   phi_j(x) = lam th_j(x)+g_0,   T(phi) = sum_j c_j b_j(x_0) Re( e^{i phi_j} zeta_j(x_0) ).
(3) Moments on the ball. Let < . >_r be the sigma-average over x in B(x_0,r), and E the expectation for independent uniform phases phi_j. For n <= 2m T^n = sum_k A_k e^{i<k,phi>}, |k|_1 <= n, with sum_k|A_k| <= (sum_j|beta_j(x_0)|)^n <= (tau N^{1/2} a_d (2h_l)^{-(d-1)/2})^n = l^{o(1)}. For k != 0 E e^{i<k,phi>} = 0. In normal coordinates x = exp_{x_0}(v), |v| < r,
   <k,phi(x)> = const+lam <grad Phi_k(x_0),v>+O(lam r^2/h_l),   lam r^2/h_l = l^{-1/3+o(1)},
the volume density is const (1+O(r^2)), and |B_r|^{-1}|int_{|v|<r} e^{i lam<xi,v>} dv| <= C/(lam r|xi|). By (G2) |<e^{i<k,phi(x)>}>_r| <= C l^{-1/3+1/6}+l^{-1/3+o(1)}. So
(5.2)  <T(phi(x))^n>_r = E T^n+O(l^{-1/6+o(1)}),   0 <= n <= 2m,   uniformly in good x_0.
(4) Characteristic function. Under E T is a sum of independent variables beta_j(x_0) cos(phi_j+const). So E e^{iT} = prod_j J_0(beta_j(x_0)), and E cosh(sT) <= prod_j I_0(s beta_j) <= exp(s^2 sum_j beta_j^2/4) <= exp(s^2 tau^2 L/2), because I_0(x) <= e^{x^2/4} and (1/2) sum beta_j^2 <= tau^2 V_l(x_0). From y^{2m}/(2m)! <= cosh y with s^2 = 2m/(tau^2 L) we get E T^{2m}/(2m)! <= (e tau^2 L/(2m))^m. Now |e^{iy}-sum_{n<2m}(iy)^n/n!| <= y^{2m}/(2m)!, (5.1) and (5.2) give
(5.3)  |<e^{i X_l}>_r - prod_j J_0(beta_j(x_0))| <= 2(e tau^2 L/(2m))^m + o(1),   uniformly in good x_0.
(5) Conclusion. All balls of radius r have the same measure, so int w(x_0) <e^{iX_l}>_{B(x_0,r)} dsigma(x_0) = int e^{i X_l(x)} <w>_{B(x,r)} dsigma(x) = int w e^{iX_l} dsigma+o(1), since w is uniformly continuous. Hence limsup_l |int w[e^{iX_l}-prod_j J_0(beta_j)] dsigma| <= sup|w| ( 2/L+2(e tau^2 L/(2m))^m ). Let m -> infinity, then L -> infinity. (If all z_a = 0, no frame occurs.) QED

## 6. Proof of Theorem 1

(iii) => (i). First c^*_l -> 0: otherwise c_{j(l)}^2 >= eta > 0 for infinitely many l, and y_{j(l)} -> y along a subsequence; then sigma(closed ball B(y,s)) >= limsup mu_l(closed ball B(y,s)) >= eta/2 for every s > 0, which is false. Take the frame of Section 5. From |zeta_j|^2 = sum_{a,b} t_a t_b cos<grad th_j,e_x(z_a-z_b)> and the evenness of K_z(x,.)
   Q_l(x) = (1/2) sum_j beta_j(x)^2 = sum_{a,b} t_a t_b int K_{z_a-z_b}(x,y) dmu_l(y) -> Q := sum_{a,b} t_a t_b gamma(z_a-z_b)   in L^1(sigma)
by Lemma 3 and (3.4). By Lemma 4 prod_j J_0(beta_j) -> e^{-Q/2} in measure, so by Proposition 6 int w e^{iX_l} dsigma -> e^{-Q/2} int w dsigma for all continuous w with compact support in S^d \ {-p}. These w are dense in L^1(sigma). By (3.3) and Lemma 2(c) the RWM holds for this frame, by Lemma 2(a) for the given one.

(i) => (ii). Take G(f) = g(f(0)), g bounded and continuous, w = 1; F(0) is standard normal because gamma(0) = 1.

(ii) => (iii). Proposition 6 with q = 1, z_1 = 0, t_1 = t, w = 1 gives int e^{it psi_l} dsigma - int prod_j J_0(t c_j b_j) dsigma -> 0 for every real t. The second integral is the characteristic function of Y_l(x,phi) = sum_j c_j b_j(x) cos phi_j, x with law sigma, phi_j independent uniform phases, independent of x. So by (ii) Y_l -> Z in law, Z standard normal.
Step 1: c^*_l -> 0. Number the points so that |c_1| = c^*_l. For fixed x Y_l = A+B, A = c_1 b_1 cos phi_1, B independent of A and symmetric; so P(|Y_l| >= s | x) >= (1/2) P(|A| >= s | x) >= (1/3) 1[c^*_l b_1(x) >= 2s], because P(|cos phi_1| >= 1/2) = 2/3. By (3.5) P(|Y_l| >= s) >= c (c^*_l/s)^{2d/(d-1)} for s >= a_d/2. If limsup c^*_l = eta > 0, then P(|Z| >= s) >= c (eta/s)^{2d/(d-1)} for all s >= a_d/2, which contradicts the Gaussian tail.
Step 2. Now Lemma 4 applies with beta_j = c_j b_j: int e^{-V_l/2} dsigma - int prod_j J_0(c_j b_j) dsigma -> 0, so int e^{-V_l/2} dsigma -> e^{-1/2}. Let mu be the weak limit of a subsequence of mu_l. Along it V_l -> V = int K(.,y) dmu(y) in L^1(sigma) (Lemma 3). So int e^{-V/2} dsigma = e^{-1/2}, while int V dsigma = 1 by (3.4). This is equality in Jensen's inequality for a strictly convex function, so V = 1 a.e.
Step 3 (injectivity). Let Y be a spherical harmonic of degree n. By Funk-Hecke int K(x,y) Y(x) dsigma(x) = chi_n Y(y), and by (3.2) chi_n = (1/pi) int_0^pi p_n(cos th) dth. With nu = (d-1)/2 > 0, C_n^{(nu)}(cos th) = sum_{i=0}^n (nu)_i (nu)_{n-i}/(i!(n-i)!) cos((n-2i)th), so for even n chi_n = [ (nu)_{n/2}/(n/2)! ]^2/C_n^{(nu)}(1) > 0. Hence for even n chi_n int Y dmu = int V Y dsigma = int Y dsigma = chi_n int Y dsigma (n >= 2: all are 0; n = 0: chi_0 = 1). For odd n int Y dmu = 0 = int Y dsigma, since mu and sigma are even. Spherical harmonics span a dense subspace of C(S^d), so mu = sigma. Every subsequence of mu_l has a further subsequence with limit sigma; this is (iii).

Last claim. psi_l -> Z in law and int psi_l^2 dsigma -> 1 = E Z^2 by (3.3), so psi_l^2 is uniformly integrable. For continuous w and u > 0 int w min(psi_l^2,u) dsigma -> E min(Z^2,u) int w dsigma by (i); let u -> infinity. (This works for all bounded measurable w.) QED

## 7. Proof of Theorem 2

LEMMA 7 (volume). There is C_* >= 1, depending on M, with lam_n^d |D| >= 1/C_* for every nodal domain D of f_n with lam_n >= 1, and |D| >= 1/C_* for every bounded nodal domain D of a smooth solution of Lap F+F = 0 in R^d.
Proof. Let u_s = (|f_n|-s)^+ 1_D, s > 0. {x in D: |f_n| >= s} is compact, so u_s is Lipschitz on M. Testing the equation with +-u_s and letting s -> 0 gives int_D |grad f_n|^2 = lam_n^2 int_D f_n^2. The Sobolev inequality ||h||_{L^{d/(d-1)}} <= C(||grad h||_{L^1}+||h||_{L^1}) for h = u_s^2 and ||h||_{L^1} <= |D|^{1/d} ||h||_{L^{d/(d-1)}} give, as s -> 0, 1 <= C|D|^{1/d}(2 lam_n+1). In R^d the same proof works without the term ||h||_{L^1}. QED

7.1 Local formula. For f_n(x) != 0 let D_n(x) be the nodal domain of f_n that contains x, Th_n(x) = 1/(lam_n^d |D_n(x)|); Th_n(x) = 0 if f_n(x) = 0. The number of nodal domains is finite by Lemma 7, and 1 = int_D dvol/|D|, so
(7.1)  N(f_n)/(lam_n^d |M|) = int_M Th_n dsigma,   0 <= Th_n <= C_*   (lam_n >= 1).
For g in C(closure B_R) with g(0) != 0 let D^R(g) be the component of {z in B_R: g(z) != 0} that contains 0, vol_R(g) = |D^R(g)|; vol_R(g) = 0 if g(0) = 0. Let
   Psi_R(g) = min(C_*, 1/vol_R(g)),   Th_R(g) = 1/vol_R(g) if g(0) != 0 and closure D^R(g) is contained in B_R,  Th_R(g) = 0 otherwise.
For lam_n >= lam(R) E_x(z) = exp_x(lam_n^{-1}e_x z) is a diffeomorphism near closure B_R with Jacobian lam_n^{-d}(1+o(1)), uniformly in x. E_x(D^R(f_n^x)) is contained in D_n(x). If closure D^R(f_n^x) is contained in B_R, then the boundary of E_x(D^R(f_n^x)) lies in {f_n = 0}, so E_x(D^R(f_n^x)) = D_n(x). Hence with eta_n -> 0 (for fixed R)
(7.2)  (1-eta_n) Th_R(f_n^x) <= Th_n(x) <= (1+eta_n) Psi_R(f_n^x)   for all x in M.
By the RWM with k = 0, w = 1 the laws of f_n^x on C(closure B_R) under sigma converge weakly to the law of F.

7.2 The field F. F(z) and grad F(z) are independent, F(z) has variance 1, grad F(z) has covariance (1/d) Id; so a.s. 0 is a regular value of F (Bulinskaya). D_0(F) = nodal domain of F that contains 0 (F(0) != 0 a.s.).

===== END OF PART 2 (Lemma 8 follows in part 3) =====

TASK 3 (random waves), PART 3 of 3: BLIND-W.md, Lemma 8 to the end, then a note for your own check.

LEMMA 8. Almost surely every unbounded nodal domain of F has infinite volume.
Proof. Step 1. A.s. there is R_0 such that for all integers R >= R_0
 (a) |F|+|grad F|+|D^2 F| <= log R on closure B_R;   (b) |F|+|grad F| >= R^{-d-2} on closure B_R.
(a): by elliptic estimates the sup over B(z_0,2) of this sum is <= C(int_{B(z_0,3)} F^2)^{1/2}, and by Jensen E exp(c int_{B(z_0,3)} F^2) < infinity for small c > 0. So P(sup_{B(z_0,2)} > u) <= C e^{-c u^2}. Closure B_R is covered by C R^d unit balls, and R^d e^{-c log^2 R} is summable. (b): let z_0 in closure B_R, u = log(R+3) >= 1, delta = R^{-d-2}. If the sum in (a) is <= u on B(z_0,2) and |F(z)|+|grad F(z)| < delta for some z in B(z_0,1), then |F|, |grad F| <= 2 delta on B(z,delta/u), which is contained in B(z_0,2). The expected measure of {z' in B(z_0,2): |F(z')|, |grad F(z')| <= 2 delta} is <= C delta^{d+1}, because (F,grad F)(z') has a bounded density on R^{d+1}. By Markov this has probability <= C delta^{d+1}(u/delta)^d = C u^d delta. Summing over C R^d unit balls: the probability that (a) holds for R+3 and (b) fails for R is <= C R^{-2} log^d(R+3), which is summable. As a.s. (a) holds for all large integers, Borel-Cantelli gives (b).
Step 2. Fix a realization with Step 1 and regular value 0. Let D be an unbounded nodal domain with |D| < infinity, F > 0 on D (otherwise take -F), v = F 1_D. By Green's formula Lap v+v >= 0 in the sense of distributions, so v(z)e^s is continuous and subharmonic in (z,s) in R^{d+1}. The mean value inequality on unit balls gives v(z) <= C int_{B(z,1)} v <= C_d |D cap B(z,1)| sup_{B(z,1)} v. Choose rho_0 with C_d |D \ B_{rho_0}| <= e^{-4}. If |z| >= 2 rho_0+2 and j = floor(|z|/2), then all points of B(z,i), i < j, have modulus >= rho_0+1, and j iterations give v(z) <= e^{-4j} sup_{B(z,j)} v <= e^{4-2|z|} log(2|z|+1) (by (a), |z| large). So v(z) <= e^{-|z|} for |z| >= R_1.
Step 3. D is connected and unbounded, so for every large integer R there is z in D with |z| = R-1. F(z) = v(z) <= e^{1-R} < R^{-d-2}/2, so by (b) a := |grad F(z)| >= R^{-d-2}/2. Let z(t) = z+t grad F(z)/a, 0 <= t <= t_0 = a/log R <= 1. By (a) F(z(t)) >= F(z)+at-(1/2)t^2 log R >= F(z)+at/2 > 0. So the segment stays in D and v(z(t_0)) >= a^2/(2 log R) >= R^{-2d-4}/(8 log R). But |z(t_0)| >= R-2, so v(z(t_0)) <= e^{2-R}. This is a contradiction for large R. QED

LEMMA 9. nu_d = E[ 1/|D_0(F)| ] (1/infinity = 0), and E Th_R(F) increases to nu_d as R -> infinity.
Proof. (a) A.s. N_R = N'_R := number of nodal domains D of F with closure D contained in B_R. Let 0 be a regular value and let Gam be a component of {F = 0} contained in B_R: a compact connected smooth hypersurface. By Jordan-Brouwer R^d \ Gam has two components, int Gam (bounded) and ext Gam, both with boundary Gam; int Gam is in B_R, because R^d \ B_R is connected, unbounded and disjoint from Gam. The points close to Gam in int Gam form a connected collar on which F != 0; let D(Gam) be the nodal domain that contains it. Then D(Gam) is in int Gam and closure D(Gam) is in B_R.
Injective: let D(Gam) = D(Gam') = D, Gam != Gam'. Gam is in the boundary of D, hence in closure(int Gam'), hence in int Gam'; and Gam' is in int Gam. But then ext Gam' with Gam' is connected, unbounded and disjoint from Gam, so Gam' is in ext Gam: contradiction.
Surjective: let D be a nodal domain with closure in B_R. If a component Gam of {F = 0} meets the boundary of D, then D contains one of the two collars of Gam locally, and by connectedness along all of Gam; so Gam is in the boundary of D, and it is compact. The boundary of D consists of finitely many such Gam_i. If D were in ext Gam_i for all i, then D together with all Gam_i and all int Gam_i would be nonempty, bounded, closed and open in R^d: impossible. So D is in int Gam_i for some i, and D = D(Gam_i).
(b) Let D_z be the nodal domain of z. N'_R = int_{B_R} 1[closure D_z in B_R]/|D_z| dz. By stationarity, for r < R,   |B_{R-r}| E Th_r(F) <= E N'_R <= |B_R| E( 1[D_0(F) bounded]/|D_0(F)| ).   Divide by |B_R|, let R -> infinity and use (a) and the FACT: E Th_r(F) <= nu_d <= E(1[D_0(F) bounded]/|D_0(F)|). As r -> infinity Th_r(F) increases to 1[D_0(F) bounded]/|D_0(F)|; so by monotone convergence nu_d = E(1[D_0(F) bounded]/|D_0(F)|), and this is E[1/|D_0(F)|] by Lemma 8. QED
(Measurability: vol_R is lower semicontinuous, see 7.3. The set of (z,g) for which the nodal domain of z is not contained in closure B(0,rho) is open for locally uniform convergence, because this means that a compact connected set containing z leaves closure B(0,rho) and g != 0 on it.)

7.3 Upper bound. vol_R is lower semicontinuous on C(closure B_R): if g(0) != 0 and A is a compact connected subset of D^R(g) with 0 in A, then for g' close to g also g' != 0 on A, so A is contained in D^R(g'); and |A| can be chosen arbitrarily close to vol_R(g). So Psi_R is bounded and upper semicontinuous. By (7.1), (7.2) and the portmanteau theorem limsup_n N(f_n)/(lam_n^d|M|) <= E Psi_R(F) for every R. Let R -> infinity: D^R(F) increases to D_0(F) (a path from 0 in D_0(F) lies in some B_R), so by dominated convergence E Psi_R(F) -> E min(C_*,1/|D_0(F)|). This is E[1/|D_0(F)|] = nu_d, by Lemma 7 if D_0(F) is bounded and by Lemma 8 if it is unbounded.

7.4 Lower bound. Claim: if 0 is a regular value of F and g_n -> F uniformly on closure B_R, then liminf Th_R(g_n) >= Th_R(F). Let Th_R(F) > 0, D = D^R(F), F > 0 on D. For small s > 0 the compact set A_s = {z: dist(z,D) = s} lies in B_R and F < 0 on A_s: if p in the boundary of D is a nearest point to z in A_s, then the ball B(z,s) touches D at p from outside, so z = p-s grad F(p)/|grad F(p)| and F(z) <= -s|grad F(p)|+C s^2. For large n g_n < 0 on A_s and g_n(0) > 0. D^R(g_n) is connected, contains 0 and does not meet A_s, so it is contained in {dist(.,D) < s}. Hence closure D^R(g_n) is in B_R and limsup vol_R(g_n) <= |{dist(.,D) < s}|, which tends to |D| as s -> 0. This proves the claim.
By Skorokhod's theorem there are g_n with the laws of f_n^x under sigma and a copy F' of F with g_n -> F' a.s. in C(closure B_R). Fatou's lemma, (7.1), (7.2) and the claim give liminf_n N(f_n)/(lam_n^d|M|) >= liminf_n E Th_R(g_n) >= E Th_R(F) for every R. Let R -> infinity and use Lemma 9. QED (Theorem 2)

## 8. Proof of Corollary 3

Here M_l = 2l+1, c_j = N^{-1/2}.
Separation. Let ||a|| be the distance of a to the nearest integer. For n >= 1 and the integer p nearest to n sqrt3: 1 <= |3n^2-p^2| = ||n sqrt3|| (n sqrt3+p) <= 4n ||n sqrt3||. For i < j <= N |t_i-t_j| = 2|{i sqrt3}-{j sqrt3}| >= 2||(j-i) sqrt3|| and |t_i+t_j| = 2|{i sqrt3}+{j sqrt3}-1| >= 2||(i+j) sqrt3||. So dist(y_i,+-y_j) >= |t_i-+t_j| >= 2/(4*2N) = 1/(4N), hence rho_l >= 1/(4N) > 0 and log(1/rho_l) <= log(4N) = o(log l).
(iii). 1, sqrt2, sqrt3 are linearly independent over Q, so by Weyl (j sqrt3, j sqrt2) is equidistributed mod 1. (a,b) -> ((1-t^2)^{1/2} cos 2 pi b, (1-t^2)^{1/2} sin 2 pi b, t), t = 2a-1, maps Lebesgue measure on [0,1)^2 to sigma (Archimedes) and is continuous except on {a = 0 mod 1}. As N(l) -> infinity, N^{-1} sum_{j<=N} delta_{y_j} -> sigma, and the same for -y_j. So (iii) holds, and by Theorem 1 psi_l satisfies the RWM with lam = l+1/2. By Lemma 2(b) it satisfies the RWM with lam_l = (l(l+1))^{1/2}; psi_l != 0 for large l by (3.3). Theorem 2 with |S^2| = 4 pi gives N(psi_l)/(l(l+1)) -> 4 pi nu_2 > 0. QED

## 9. Hostile rereading

1. Uniformity in l. N, rho_l, h_l enter only through finitely many powers (the exponents depend on m, d), so as l^{o(1)}, against l^{-1/6}, l^{-1/3}, l^{-kappa/6}. m and L are fixed while l -> infinity; then m -> infinity, then L -> infinity. If N were a power of l, this argument would fail; nothing is claimed there.
2. The amplitude is not bounded: b_j(x_0) is up to l^{o(1)}, and only V_l(x_0) <= L is used for the size of T (sub-Gaussian bound). (5.2) compares moments with error l^{-1/6+o(1)}, so large coefficients do no harm.
3. No phase depends on the measurable frame: Prop. 6 uses a smooth frame, Lemma 2(a) passes to measurable frames. Without this step (5.1) would be wrong, since e_x need not be close to e_{x_0}.
4. (ii) is used only for the values of psi_l; the jets come back through (iii) => (i). In Step 1 of (ii) => (iii) s is fixed while l -> infinity, then s -> infinity.
5. Test functions: continuous w first, then w in L^1 by density, because the functionals are bounded. In Lemma 2(a) weights w 1_{E_i} are needed, so L^1 is used.
6. Theorem 2: the order is n -> infinity for fixed R, then R -> infinity. (7.2) holds for every x, also at critical zeros and if D_n(x) leaves the ball. The RWM is used only for k = 0 and w = 1. No L^2 normalization of f_n is needed, no analyticity, no unique continuation, no connectedness of M.
7. The FACT counts components of {F = 0}, the theorem counts components of {f_n != 0}. For F they agree in balls (Lemma 9(a)); for f_n no such comparison is made.
8. Theorem 2 needs from F: stationarity, smoothness, bounded density of (F,grad F), the equation, the FACT. nu_d > 0 is needed only for the last sign in Corollary 3.
9. Numerical checks (Python; not part of the proof). (3.1) with a_d from (3.2): l sin th |error| stays bounded for d = 2,3,4,5,7 and l = 200, 800, 3200. chi_n: formula against quadrature, n <= 8, d = 2,3,4,6, difference < 1e-14. Prop. 6, d = 2, N = 40, t = 1, 2, l = 1500 and 6000, two point sets (Corollary 3; a cluster at the poles): the differences int cos(t psi_l) dsigma - int prod J_0 have modulus 0.0015 to 0.0087 with Monte Carlo errors 0.0006 to 0.0014. So they are not only noise: there are real effects at finite l. They have the sign and about the size of -(t^2/2)(int psi_l^2 dsigma-1)e^{-t^2/2}, that is, of the terms i != j in (3.3). Between these two l they do not visibly decrease, so this test supports Prop. 6 only up to about 0.01. The terms i != j themselves do decrease: the root mean square over l of int psi_l^2 dsigma-1 is 0.0250, 0.0127, 0.0062 (Corollary 3) and 0.0297, 0.0141, 0.0069 (cluster) for l in [1000,2000), [4000,8000), [16000,32000), as l^{-1/2} in (3.3) predicts. Lemma 5: power decay in e' and power loss in rho for clusters of 2, 3, 4 points; degree bound of P_e and Step 3 confirmed. Corollary 3: N(psi_l)/l^2, mean over four consecutive l, is 0.0608, 0.0603, 0.0592 for l = 100..103 (N = 24), 160..163 (N = 48), 240..243 (N = 48). Simulated planar F: 4 pi E[1/|D_0|; width of D_0 < 40] = 0.056 +- 0.002, a lower bound for 4 pi nu_2; 4 pi times the number of nodal domains per area in a square of side 100, 200, 400 is 0.050, 0.054, 0.057 without and 0.109, 0.083, 0.071 with the domains that meet the boundary; both extrapolate linearly in 1/side to 0.059. This agrees with the counts on the sphere.

===== END OF BLIND-W.md =====

NOTE FOR YOUR CHECK
1. I reread the complete text twice as a hostile referee and found no mathematical error. The corrections at 20:09 UTC changed wording and Section 9 item 9 only. An earlier version of item 9 said that Prop. 6 agrees with the simulation "within Monte Carlo error"; a larger test showed that this was wrong, and item 9 now says what the numbers support.
2. If there is an error, I expect it in one of these places, so please look there first: Lemma 5 Steps 2-3 (P_e is a polynomial in x; one angle works for all signs), Prop. 6 (3)-(4) (order of the limits l, m, L), (ii) => (iii) Steps 1-2 (tail argument, then equality in Jensen), Lemma 8 (no unbounded domain of finite volume), Lemma 9(a) (the bijection).
3. Lemma 8 is the step that is easiest to overlook in the upper bound of Theorem 2: the FACT counts only bounded components, so without it one gets only limsup <= nu_d + E[1/|D_0(F)|; D_0(F) unbounded].
4. By-products: Theorem 2 uses only the convergence in law of f_n^x in C^0 under sigma (k = 0, w = 1), and the last claim of Theorem 1 holds for all bounded measurable w.
5. Rules kept: repository not opened, no web search, no git, no other agents.
