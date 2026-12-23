# P306: the random wave model is implemented deterministically on every round sphere S^d, d >= 2, by explicit sums of zonal harmonics

scout-dispersive, 22 December 2026. Status: complete proofs below, NOT yet audited.

Correction, 22 December 2026, 11:27 UTC: the reference to condition (rho4) of Nazarov-Sodin was wrong in two places; it is in their Section 1.1.2, not 1.2.2. Both places are marked in square brackets. Nothing else was changed since the audited state (sha256 d3ea274fbe0b91f6645cb9e13c4a186b9dd084a471e3d50f93762280877273cc).

## 0. The question and the answer

Bourgain (arXiv:1303.2881 = Israel J. Math. 201 (2014) 611-630, last section) explains how the random wave model (RWM) should be read for a single
eigenfunction f with eigenvalue lambda^2 on a surface M: the rescaled functions f_x(z) = f(exp_x(z/lambda)), x random in M, should have approximately the law of the
Gaussian random function with circular spectral measure, and then the number of nodal domains is N(f) ~ nu.lambda^2 with the universal constant nu. He writes:
"in any case, we do not have examples at this point, other than the flat torus, where the RWM may be implemented deterministically."
(Romaniega-Sartori 2022 still say: "We are only aware of one instance when the RWM can be deterministically implemented to obtain information about the nodal set", the flat torus.)

We give explicit examples on the round sphere S^d for every d >= 2, with a condition on the poles that is necessary and sufficient, and we count the nodal domains.

Notation. S^d is the unit sphere in R^{d+1}, d >= 2; sigma = normalized surface measure; |S^d| = unnormalized area; dist = geodesic distance in [0,pi]. H_l = real spherical harmonics of
degree l, i.e. -Delta f = l(l+d-1)f; M_l = dim H_l. p_l(t) = C_l^{((d-1)/2)}(t)/C_l^{((d-1)/2)}(1), so x -> p_l(<x,y>) is the zonal function of H_l with pole y and value 1 at y
(d = 2: p_l = P_l, the Legendre polynomial, M_l = 2l+1). lambda = lambda_l := l + (d-1)/2.
F = the real centred stationary Gaussian field on R^d with covariance E F(z)F(z') = C(z-z') := int_{S^{d-1}} cos<z-z',w> dw (normalized measure on S^{d-1}; d = 2: C(z) = J_0(|z|)).
e_x : R^d -> T_x S^d is a linear isometry that depends smoothly on x in S^d minus one point p_0 (Section 1.1). For f in H_l, x in S^d: f^x(z) := f(exp_x(lambda^{-1} e_x z)), z in R^d.

DEFINITION (RWM). A sequence f_l in H_l (l in an infinite set of integers) satisfies the RWM if for all k >= 0, R > 0, all bounded continuous G: C^k(closed ball B_R) -> R and
all w in L^1(sigma):   int w(x) G(f_l^x) dsigma(x) -> E[G(F)] int w dsigma.
(So for every measurable U with sigma(U) > 0 the law of f_l^x, x uniform in U, converges to the law of F. This is Bourgain's requirement on the jets J_x, and it is Berry's conjecture in the
formulation of Ingremeau, transferred to S^d. It does not depend on the choice of the frame, see 1.2.)

For points y_1,...,y_N in S^d let sep(y_1,...,y_N) := min(1, min_{i<j} dist(y_i, {y_j,-y_j})).

THEOREM 1. For every l let y_1,...,y_N in S^d (N = N(l), y_j = y_j(l)) be points with separation delta_l := sep(y_1,...,y_N) > 0 and let c_1,...,c_N be real numbers
with sum_j c_j^2 = 1. Put
        psi_l(x) := M_l^{1/2} sum_{j=1}^{N} c_j p_l(<x,y_j>)   in H_l.
Assume  (S1) log N(l) = o(log l),   (S2) log(1/delta_l) = o(log l),   (S3) max_j c_j^2 -> 0.
Then: psi_l satisfies the RWM  if and only if  the measures (1/2) sum_j c_j^2 (delta_{y_j} + delta_{-y_j}) converge weakly to sigma.                           (E)
If (E) holds then also ||psi_l||_{L^2(sigma)} -> 1 and int w psi_l^2 dsigma -> int w dsigma for every w in C(S^d).

THEOREM 2. Let d >= 2 and let f_l in H_l be ANY sequence that satisfies the RWM. Then the number N(f_l) of nodal domains (connected components of {f_l != 0}) satisfies
        N(f_l)/l^d -> |S^d| nu_d,
where nu_d > 0 is the Nazarov-Sodin constant of F: nu_d = lim_{R->infty} E[number of components of {F = 0} contained in B_R]/|B_R|.
In particular this holds for the functions psi_l of Theorem 1 under (E). (|S^d|nu_d is also the limit for random spherical harmonics, Nazarov-Sodin 2009, 2016.)

COROLLARY 3 (explicit sequence on S^2). Let t_j = 2{j sqrt3} - 1, y_j = ( (1-t_j^2)^{1/2} cos(2 pi j sqrt2), (1-t_j^2)^{1/2} sin(2 pi j sqrt2), t_j ), j = 1,2,3,...
({.} = fractional part). For every sequence of integers N(l) -> infty with log N(l) = o(log l), for example N(l) = [log l], the spherical harmonics
        psi_l(x) = ((2l+1)/N(l))^{1/2} sum_{j=1}^{N(l)} P_l(<x,y_j>)
satisfy the RWM, and N(psi_l)/l^2 -> 4 pi nu_2 > 0.

COROLLARY 4 (fixed number of poles, double limit). Let (y_j)_{j>=1} be any sequence in S^d with y_i != +-y_j for i != j, such that the pairs {y_j,-y_j} are equidistributed, and let
psi_{l,N} = (M_l/N)^{1/2} sum_{j<=N} p_l(<x,y_j>). Then lim_{N->infty} limsup_{l->infty} |N(psi_{l,N})/l^d - |S^d|nu_d| = 0, and in the same sense the local laws of psi_{l,N} converge to that of F.

Remarks. (a) (S1) and (S2) say N(l) <= l^{o(1)}, delta_l >= l^{-o(1)}. (b) (E) forces (S3) (no atoms in the limit); (S3) is only needed for "only if". (c) If (E) fails and the measures in (E) converge
to nu, the proof shows that the local law converges to a mixture of Gaussian fields whose spectral measure depends on x (formula (4.2)). (d) The RWM describes typical points. At the poles psi_l is large
(c_j M_l^{1/2}(1+o(1)) for equal weights), so sup norms and high moments are not Gaussian; this happens for every finite superposition of zonal functions and does not contradict the RWM.

## 1. Preliminaries

1.1 Frame. Let p_0 in S^d and let s: R^d -> S^d \ {p_0} be the inverse stereographic projection. Ds(u) = 2(1+|u|^2)^{-1} O_u with O_u e = (e - 2<u,e>u/(1+|u|^2), 2<u,e>/(1+|u|^2)) an isometry
R^d -> T_{s(u)}S^d. Put e_{s(u)} := O_u. Since |D_u O_u| <= C/(1+|u|) and |ds| = 2(1+|u|^2)^{-1}|du|, the derivative of x -> e_x (as a map into (d+1) x d matrices) is <= C(1+|u|) <= C/dist(x,p_0).

1.2 Lemma 1 (tightness and reduction). Let f_l in H_l with ||f_l||_{L^2(sigma)} <= C_0.
(i) For all k, R there is C with int ||f_l^x||^2_{C^k(B_R)} dsigma(x) <= C C_0^2 for l >= l_0(R).
(ii) The RWM holds iff for all m, z_1..z_m in R^d, t in R^m and all w in C(S^d) (or only all Lipschitz w)
        int w(x) exp(i sum_a t_a f_l^x(z_a)) dsigma(x) -> exp( -(1/2) sum_{a,b} t_a t_b C(z_a - z_b) ) int w dsigma.                                      (1.1)
(iii) The RWM does not depend on the frame: it may be replaced by any measurable frame.
Proof. (i) In the coordinates z the function u = f_l^x solves Delta_{g}u + (l(l+d-1)/lambda^2)u = 0 on B_{2R}, where g = g_lambda is the pull back of lambda^2 times the round metric; g_lambda does not
depend on x and tends to the Euclidean metric in C^infty(B_{2R}). Interior elliptic estimates and Sobolev embedding give ||u||_{C^k(B_R)} <= C||u||_{L^2(B_{2R})}. Integrating in x and changing variables
(Jacobian of exp bounded), int int_{B_{2R}} |f_l^x(z)|^2 dz dsigma(x) <= C lambda^d int int_{dist(x,y) <= 2R/lambda} |f_l(y)|^2 dsigma(y)dsigma(x) <= C R^d ||f_l||^2.
(ii) By (i) and the compact embedding C^{k+1}(B_R) -> C^k(B_R) the laws of f_l^x under wsigma, w bounded, are tight in C^k(B_R); by density of bounded functions the general w in L^1 is included. Limits of
subsequences are determined by their finite dimensional distributions, i.e. by the left side of (1.1) with w = 1_U, and (1.1) extends from Lipschitz w to w in L^1 by density. The right side of (1.1) is the
characteristic function of (F(z_a))_a. The converse is trivial.
(iii) Let e~_x = e_x A(x), A: S^d -> O(d) measurable; then f~^x(z) = f^x(A(x)z). For eps > 0 take a finite measurable partition (U_i) of S^d and A_i in O(d) with |A(x)-A_i| <= eps on U_i. For bounded Lipschitz G on C^k(B_R),
int_{U_i} wG(f^x o A_i) dsigma -> E G(F o A_i) int_{U_i} w = E G(F) int_{U_i}w since F o A_i has the law of F, and by (i) with k+1 in place of k the error made by replacing A(x) by A_i is <= C eps uniformly in l (w bounded). QED
(In Theorem 2 no bound of ||f_l|| is assumed; there the RWM is used only as stated in the Definition.)

1.3 Zonal functions. sigma has the form dsigma = c_d sin^{d-1}(theta) dtheta dw in polar coordinates about any point, c_d^{-1} = int_0^pi sin^{d-1}. Let A_d > 0, A_d^2 c_d pi = 2. Then
        M_l^{1/2} p_l(cos theta) = A_d (sin theta)^{-(d-1)/2} { cos(lambda theta - (d-1)pi/4) + O_d(1/(l sin theta)) },      1/l <= theta <= pi - 1/l.          (1.2)
This is Szego, Orthogonal Polynomials, Theorem 8.21.13 (formula (8.21.18)) with alpha = beta = (d-2)/2, up to the value of the constant. The constant is forced: int M_l p_l^2 dsigma = 1 (M_l p_l(<x,y>) is the reproducing
kernel of H_l), the part of the integral with sin theta <= 1/l is <= M_l C l^{-d} -> 0, and the rest tends to A_d^2 c_d pi/2. Also |p_l| <= 1, and by (1.2)
        |p_l(cos theta)| <= C (l sin theta)^{-(d-1)/2}  whenever sin theta >= 2/l.                                                      (1.3)
Reproducing property: int p_l(<x,y>)p_l(<x,y'>) dsigma(x) = p_l(<y,y'>)/M_l. Hence for psi_l as in Theorem 1
        ||psi_l||^2 = 1 + sum_{i != j} c_i c_j p_l(<y_i,y_j>),   | ||psi_l||^2 - 1 | <= N max_{i != j}|p_l(<y_i,y_j>)| <= C N (l delta_l)^{-(d-1)/2} -> 0 under (S1),(S2).       (1.4)

1.4 For x, y in S^d, y != +-x, let s(x,y) := sin dist(x,y) and let (y - <x,y>x)/s(x,y) in T_x S^d be the unit tangent vector at x that points to y; omega(x,y) in S^{d-1} is defined by e_x omega(x,y) = this vector (x != p_0).
Then omega(x,-y) = -omega(x,y). In polar coordinates about x: int s(x,y)^{-(d-1)} h(omega(x,y)) dsigma(y) = c_d pi int_{S^{d-1}} h dw = (2/A_d^2) int_{S^{d-1}} h dw for h in C(S^{d-1}).      (1.5)
In particular int s(x,y)^{-(d-1)} dsigma = 2/A_d^2. Moreover sigma{x : s(x,y) <= tau} <= C tau^d.

Lemma 2. Let c_j, y_j (depending on l) be as in Theorem 1, sum c_j^2 = 1, and nu_l := sum_j c_j^2 delta_{y_j}. Let h in C(S^{d-1}) and g(x,y) := s(x,y)^{-(d-1)}h(omega(x,y)).
(i) If nu_l -> nu weakly (along a subsequence), then sum_j c_j^2 g(x,y_j) -> int g(x,y)dnu(y) in L^1(dsigma(x)). (ii) If (S3) holds, then max_j c_j^2 s(x,y_j)^{-(d-1)} -> 0 in sigma-measure.
Proof. (i) For eta > 0 let chi_eta(x,y) be a continuous function with values in [0,1], zero if s(x,y) <= eta or dist(x,p_0) <= eta, one if s(x,y) >= 2eta and dist(x,p_0) >= 2eta. g_eta = chi_eta g is continuous on S^d x S^d, so
sum_j c_j^2 g_eta(x,y_j) -> int g_eta(x,y)dnu(y) uniformly in x (weak convergence and equicontinuity). Moreover sup_y int |g-g_eta|(x,y) dsigma(x) <= ||h||_infty sup_y int_{s(x,y)<=2eta or dist(x,p_0)<=2eta} s(x,y)^{-(d-1)}dsigma(x) -> 0
as eta -> 0, because the functions s(.,y)^{-(d-1)} are rotations of one integrable function (even in L^q, q < d/(d-1)). Integrate against nu_l and nu.
(ii) sigma{x: some j has s(x,y_j)^{d-1} <= c_j^2/eps} <= C sum_j (c_j^2/eps)^{d/(d-1)} <= C_eps (max_j c_j^2)^{1/(d-1)} -> 0. QED

## 2. Transversality of the directions to the poles

Let y_1,...,y_q in S^d, delta = sep(y_1,...,y_q) > 0, and w_j(x) := (y_j - <x,y_j>x)/s_j(x) in T_xS^d subset R^{d+1}, s_j(x) = s(x,y_j).

Lemma 3. Let k_1,...,k_q be non-zero integers, |k| = sum|k_j|, V(x) = sum_j k_j w_j(x), D = (q+1)2^{q+1}. Then for 0 < kappa <= 1
        sigma{ x : |V(x)| <= kappa } <= C_d |k|^2 delta^{-1} kappa^{1/D}.

We need a Remez type inequality.
Lemma 4. (a) Let p be a trigonometric polynomial of degree <= D (D >= 1) and E in R/2piZ measurable, |E| = m > 0. Then max|p| <= (45/m)^{2D} sup_E |p|.
(b) Let P be the restriction to S^d of a polynomial of degree <= D and sigma(E) > 0. Then max|P| <= (45c_d/sigma(E))^{2D} sup_E|P|. Hence sigma{|P| <= eta max|P|} <= 45 c_d eta^{1/(2D)}.
Proof. (a) We may take E compact in [0,2pi) (inner regularity). Let theta_j := min{t in E : |E cap [0,t]| >= jm/(2D+1)}, j = 0,...,2D (the minimum exists and |E cap [0,theta_j]| = jm/(2D+1)). For i < j the arc from theta_i to theta_j
contains a part of E of measure (j-i)m/(2D+1) and the complementary arc a part of measure (2D+1-(j-i))m/(2D+1). As |sin(t/2)| >= dist(t,2piZ)/pi, |sin((theta_j-theta_i)/2)| >= m min(|j-i|, 2D+1-|j-i|)/(pi(2D+1)).
For fixed j the numbers min(|j-i|,2D+1-|j-i|), i != j, run twice through 1,...,D. By the interpolation formula p(t) = sum_j p(theta_j) prod_{i != j} sin((t-theta_i)/2)/sin((theta_j-theta_i)/2) (valid for degree <= D with 2D+1 nodes),
max|p| <= (2D+1) (pi(2D+1)/m)^{2D} (D!)^{-2} sup_E|p| <= (2D+1)(3 pi e/m)^{2D} sup_E|p|, by D! >= (D/e)^D and (2D+1)/D <= 3; and 3 pi e (2D+1)^{1/(2D)} <= 3 pi e 3^{1/2} < 45.
(b) Let |P(x_1)| = max|P|. In polar coordinates about x_1, sigma(E) <= c_d esssup_u |{theta in (0,pi): cos(theta)x_1+sin(theta)u in E}|. So some great circle through x_1 meets E in a set of length >= sigma(E)/c_d (up to an arbitrarily
small loss); on it P is a trigonometric polynomial of degree <= D; use (a). QED

Proof of Lemma 3. If q = 1 then |V| = |k_1| >= 1 and there is nothing to prove unless kappa = 1, where the bound is trivial. In general, for signs eps in {1,-1}^q let W_eps := sum_j eps_j k_j w_j and S := s_1...s_q. Define
        R(x) := prod_{eps in {1,-1}^q} | S(x)W_eps(x) |^2,     S W_eps = sum_j eps_j k_j (y_j - <x,y_j>x) prod_{i != j} s_i.
R is a polynomial of degree <= D on S^d. Indeed, treat s_1,...,s_q as indeterminates; |S W_eps|^2 is a polynomial in (x,s) of total degree <= 2(2+q-1) = 2(q+1). The substitution s_i -> -s_i changes S W_eps into -S W_{eps'}, eps' = eps with the i-th
sign reversed. So the product over all eps is even in every s_i, hence a polynomial in x and s_i^2 = 1 - <x,y_i>^2; its degree in x is <= 2^q 2(q+1) = D.
Upper bounds: |S W_eps| <= |k| as S <= 1, and W_{(1,...,1)} = V; thus R <= |V|^2 |k|^{2(2^q - 1)} and {|V| <= kappa} subset {R <= kappa^2 |k|^{2^{q+1}}}.                                                    (2.1)
Lower bound for max R. For unit vectors u in the tangent space y_1^perp let x = cos(rho)y_1 + sin(rho)u. Then w_1(x) = sin(rho)y_1 - cos(rho)u, |w_1(x)+u| <= 2rho. For i >= 2 and rho <= delta/4 all points of the segment from y_1 to x have distance >= 3delta/4 to +-y_i, so s_i >= delta/3
there; since |Dw_i| <= 3/s_i, |w_i(x) - w_i(y_1)| <= 9rho/delta. Put c_eps := sum_{i>=2} eps_i k_i w_i(y_1) in y_1^perp. Then |W_eps(x) - (c_eps - eps_1k_1u)| <= 9|k|rho/delta. The set of u in the unit sphere of y_1^perp (dimension d-1 >= 1)
with |c_eps - eps_1k_1u| < tau has diameter <= 2tau (as |k_1| >= 1), hence normalized measure <= C_d tau^{d-1} <= C_d tau for tau <= 1. With tau := c2^{-q}, c = c(d) small, the union over the 2^q signs does not cover the sphere: there is u with |c_eps - eps_1k_1u| >= tau for all
eps. Take rho := tau delta/(18|k|) (<= delta/4). Then |W_eps(x)| >= tau/2 for all eps, and S(x) >= (rho/2)(delta/3)^{q-1}. Therefore
        max R >= R_* := [ (rho/2)(delta/3)^{q-1} tau/2 ]^{2^{q+1}},   (2D)^{-1} log(1/R_*) = (2(q+1))^{-1}[ log(72|k|/(tau^2 delta)) + (q-1)log(3/delta) ] <= C_d + log|k| + log(1/delta)
(use log(1/tau) <= C + q log 2 and q >= 1). By Lemma 4(b) and (2.1), sigma{|V| <= kappa} <= 45c_d (kappa^2|k|^{2^{q+1}}/R_*)^{1/(2D)} = 45 c_d kappa^{1/D} |k|^{1/(2(q+1))} R_*^{-1/(2D)} <= C_d |k|^2 delta^{-1} kappa^{1/D}. QED

## 3. The local law for a fixed small ball

Fix m, z_1..z_m in R^d, t in R^m and put h(w) := |sum_a t_a e^{i<z_a,w>}|^2 = sum_{a,b} t_a t_b cos<z_a-z_b,w>, an even continuous function on S^{d-1}. All constants C below may depend on d, m, z, t. Let psi_l be as in Theorem 1 with (S1), (S2) and N(l) -> infty, and
        chi_l(x) := exp( i sum_a t_a psi_l^x(z_a) ),     b_j(x) := A_d |c_j| s(x,y_j)^{-(d-1)/2} h(omega(x,y_j))^{1/2}.

Proposition 5. Let r = lambda^{-2/3}. Then, as l -> infty (dash = mean value over the ball {v in T_{x_0}S^d: |v| < r}),
        int | mean_{|v|<r} chi_l(exp_{x_0}v) - prod_{j=1}^N J_0(b_j(x_0)) | dsigma(x_0) -> 0.
Consequently, for every w in C(S^d):  int w chi_l dsigma - int w prod_j J_0(b_j) dsigma -> 0.                                                   (3.1)
The second statement follows from the first: if x_0 has law sigma and v is uniform in the r-ball of T_{x_0}S^d, then exp_{x_0}v has law sigma (rotation invariance), and |w(exp_{x_0}v) - w(x_0)| is at most the modulus of continuity of w at r.

Proof. Write N = N(l). Constants c, C, and powers N^C; by (S1), N^C <= l^{o(1)}.
Step 1 (good points). G_l := {x_0 : s(x_0,y_j) >= N^{-2} for all j <= N, dist(x_0,p_0) >= N^{-2}}; sigma(S^d \ G_l) <= C N N^{-2d} -> 0. Let x_0 in G_l, |v| < r, x = exp_{x_0}v, x_a = exp_x(lambda^{-1}e_xz_a), s_j = s(x_0,y_j). For large l all points within distance
2r of x_0 have s(.,y_j) >= N^{-2}/2 and distance >= N^{-2}/2 from p_0. On this set the functions s(.,y_j), w_j, e have derivatives <= CN^2 and the second derivatives of dist(.,y_j) along unit speed geodesics are <= cot <= 2N^2 in absolute value; the gradient of dist(.,y_j) is -w_j. Hence
   lambda dist(x_a,y_j) = lambda dist(x_0,y_j) - lambda<v,w_j(x_0)> - <z_a,omega(x_0,y_j)> + O( N^2(lambda r^2 + r + lambda^{-1}) ),
   s(x_a,y_j)^{-(d-1)/2} = s_j^{-(d-1)/2} + O(N^{C}r),
and by (1.2)  psi_l^x(z_a) = M_l^{1/2} sum_j c_jp_l(cos dist(x_a,y_j)) = sum_j A_dc_j s_j^{-(d-1)/2} cos( phi_j - lambda<v,w_j(x_0)> - <z_a,omega(x_0,y_j)> ) + O(N^C lambda^{-1/3}),  phi_j := lambda dist(x_0,y_j) - (d-1)pi/4.
So, with B_j := A_dc_js_j^{-(d-1)/2} sum_a t_a e^{-i<z_a,omega(x_0,y_j)>}, |B_j| = b_j(x_0) =: b_j,
        X(v) := sum_a t_a psi_l^x(z_a) = Y(v) + O(N^C lambda^{-1/3}),    Y(v) := sum_j Re[ B_j e^{i(phi_j - lambda<v,w_j(x_0)>)} ],    |Y| <= sum_j b_j <= C N^{C}.             (3.2)
Step 2 (moments). Let n >= 1 be an integer and theta_1,...,theta_N independent and uniform in R/2piZ, Y* := sum_j Re[B_je^{i theta_j}]. Expand Y^n into a sum of 2^{-n} times products of n factors B_je^{i(...)} or their conjugates. The product has the phase
<k,phi> - lambda<v,V_k(x_0)>, V_k = sum_j k_jw_j, with an integer vector k, |k| = sum|k_j| <= n. The terms with k = 0 add up to E[(Y*)^n]. For k != 0, |mean_{|v|<r} e^{-i lambda<v,V_k>}| <= min(1, C/(lambda r|V_k(x_0)|)). So
        | mean Y^n - E (Y*)^n | <= (sum_jb_j)^n max_{0<|k|<=n} min(1, C/(lambda r |V_k(x_0)|)).
Let Bad_n := {x_0 : |V_k(x_0)| <= lambda^{-1/6} for some k in Z^N, 0 < |k| <= n}. There are at most (2N+1)^n such k, each with a support of q <= n elements; Lemma 3 applies to the points in the support, whose separation is >= delta_l. With D_n = (n+1)2^{n+1},
        sigma(Bad_n) <= (2N+1)^n C n^2 delta_l^{-1} lambda^{-1/(6D_n)} -> 0        by (S1), (S2).
For x_0 in G_l \ Bad_n we get |mean Y^n - E(Y*)^n| <= C_nN^{Cn}lambda^{-1/6} -> 0, and with (3.2) |mean X^n - E(Y*)^n| <= C_n N^{Cn}lambda^{-1/6} -> 0, uniformly in x_0 in G_l \ Bad_n.                                     (3.3)
Step 3 (characteristic functions). For real b, E exp(i b cos theta) = J_0(b); hence E exp(iY*) = prod_jJ_0(b_j). Let Q := sum_jb_j^2. For even n, E(Y*)^n <= (n-1)!!(Q/2)^{n/2}: the variables b_jcos(theta_j + const) are independent and symmetric, and
E cos^{2m}(theta) = (2m-1)!!/(2^m m!) <= (2m-1)!!/2^m, the 2m-th moment of a centred Gaussian variable of variance 1/2; expanding, E(Y*)^n is at most the n-th moment of a centred Gaussian variable of variance Q/2. From |e^{iu} - sum_{q<n}(iu)^q/q!| <= |u|^n/n!, for even n and x_0 in G_l \ (Bad_1 u ... u Bad_n):
   | mean e^{iX} - prod_jJ_0(b_j) | <= 2 sum_{q<=n} |mean X^q - E(Y*)^q|/q! + 2E(Y*)^n/n! <= o(1) + 2 (Q(x_0)/4)^{n/2}/(n/2)!.
Now int Q dsigma <= ||h||_infty A_d^2 sum_jc_j^2 int s(x,y_j)^{-(d-1)}dsigma(x) = 2||h||_infty by (1.5). Given L, split according to Q <= L or Q > L; the integrand in Proposition 5 is at most 2, so
   limsup_l int |...| dsigma <= 2 (2||h||_infty/L) + 2(L/4)^{n/2}/(n/2)!.   Let n -> infty, then L -> infty. QED

## 4. Proof of Theorem 1

Let (S1)-(S3) hold; then N(l) -> infty since 1 = sum c_j^2 <= N max c_j^2. Pass to a subsequence along which nu_l = sum_jc_j^2delta_{y_j} -> nu weakly. By Lemma 2(i) with the even function h, in L^1(sigma)
        sum_jb_j(x)^2 = A_d^2 sum_jc_j^2 s(x,y_j)^{-(d-1)}h(omega(x,y_j)) -> Q_nu(x) := A_d^2 int s(x,y)^{-(d-1)}h(omega(x,y))dnu(y),
and max_jb_j -> 0 in measure by Lemma 2(ii). Since log J_0(b) = -b^2/4 + O(b^4) near 0, prod_jJ_0(b_j) -> exp(-Q_nu/4) in measure, and all these functions are bounded by 1. With (3.1), along the subsequence and for all w in C(S^d),
        int w(x) exp( i sum_at_a psi_l^x(z_a) ) dsigma(x) -> int w(x) exp(-Q_nu(x)/4) dsigma(x).                                             (4.2)
Since h is even and omega(x,-y) = -omega(x,y), s(x,-y) = s(x,y), Q_nu depends only on the symmetrization nu^s = (nu + nu^-)/2, nu^-(A) = nu(-A).

"If". Under (E) every limit point has nu^s = sigma, so by (1.5) Q_nu = A_d^2(2/A_d^2) int h dw = 2 sum_{a,b}t_at_bC(z_a-z_b), and (4.2) is (1.1). By (1.4) ||psi_l|| -> 1, so Lemma 1 applies and the RWM holds.
Mass: the law of psi_l(x) = psi_l^x(0) under sigma tends to N(0,1) and int psi_l^2 dsigma -> 1 = E F(0)^2; hence psi_l^2 is uniformly integrable and int wpsi_l^2dsigma -> int w dsigma for w in C(S^d) (apply the RWM to min(|u(0)|^2,K)).

"Only if". Suppose the RWM holds but (E) fails. Then there is a subsequence with nu_l -> nu, nu^s != sigma. Take m = 1, z_1 = 0, t = 1, so h = 1. By the RWM and (4.2), int w e^{-Q_nu/4} = e^{-1/2} int w for all w, so
        A_d^2 int s(x,y)^{-(d-1)} dnu(y) = 2     for sigma-almost every x.                                                                     (4.3)
Let Y be a spherical harmonic of even degree n >= 2. By Funk-Hecke int s(x,y)^{-(d-1)}Y(x)dsigma(x) = mu_nY(y), mu_n = c_d int_0^pi p_n(cos theta)dtheta. By C_n^{(a)}(cos theta) = sum_{i=0}^n g_ig_{n-i}cos((n-2i)theta), g_i = a(a+1)...(a+i-1)/i! > 0, a = (d-1)/2
(Szego (4.9.19); it follows from (1-2t cos theta+t^2)^{-a} = (1-te^{i theta})^{-a}(1-te^{-i theta})^{-a}), int_0^pi C_n^{(a)}(cos theta)dtheta = pi g_{n/2}^2 > 0, so mu_n > 0. Multiply (4.3) by Y and integrate: A_d^2mu_n int Y dnu = 2 int Y dsigma = 0. Thus nu^s annihilates all
harmonics of even degree >= 2, and those of odd degree by symmetry. Spherical harmonics span a dense subspace of C(S^d), so nu^s = sigma, a contradiction. QED (Theorem 1)

Corollary 3. (E): since 1, sqrt2, sqrt3 are linearly independent over Q, the points (j sqrt2, j sqrt3) are equidistributed mod 1 (Weyl), and (phi,t) -> ((1-t^2)^{1/2}cos phi,(1-t^2)^{1/2}sin phi,t) maps the uniform measure of [0,2pi) x [-1,1] to sigma (Archimedes). So the y_j are equidistributed. (S3) is clear.
(S2): |t_i - t_j| >= 2||(i-j)sqrt3|| >= c/|i-j| and |t_i + t_j| = 2|{i sqrt3}+{j sqrt3}-1| >= 2||(i+j)sqrt3|| >= c/(i+j) (||.|| = distance to Z; sqrt3 is badly approximable), so sep(y_1..y_N) >= c/N. Then use Theorem 2. QED
Corollary 4. If the assertion fails, there are eps > 0 and N_i -> infty such that for each i the quantity in question is > eps for infinitely many l; choose l_i increasing so fast that log N_i <= (log l_i)/i and log(1/sep(y_1..y_{N_i})) <= (log l_i)/i. Along (l_i,N_i) Theorems 1 and 2 apply with
c_j = N_i^{-1/2} (the proofs use only a sequence l_i -> infty): a contradiction. (For the local laws take a fixed test functional G.) QED

## 5. Proof of Theorem 2

Let f = f_l in H_l satisfy the RWM. For x in S^d, R > 0 let n(f;x,R) = number of nodal domains of f that are contained in the open geodesic ball B(x,R/lambda). For G in C(closed B_R) let n_R(G) = number of connected components of {z in closed B_R: G(z) != 0} that do not meet the sphere dB_R.
For R/lambda < pi: n(f;x,R) = n_R(f^x), because exp_x maps B_R (scaled) diffeomorphically onto B(x,R/lambda).

Step 1 (bound). By the Faber-Krahn inequality on S^d (first Dirichlet eigenvalue of a domain >= that of the cap of equal measure >= c sigma(Omega)^{-2/d} for sigma(Omega) <= 1/2) every nodal domain has sigma(Omega) >= c_dl^{-d}; hence n(f;x,R) <= C_d(1+R)^d =: K_R. In the same way n_R(F) <= K_R a.s. (F solves Delta F + F = 0).

Step 2 (continuity). Let U_R be the set of G in C^2(closed B_R) such that G has no zero with dG = 0 in the closed ball and G restricted to dB_R has no zero with vanishing tangential gradient. U_R is open in C^2, and n_R is locally constant on it: if H is C^2-close to G, all G_tau = G + tau(H-G), 0 <= tau <= 1, are in U_R
and there is a vector field v_tau, C^1 in z, tangent to dB_R on dB_R, with d_tau G_tau + v_tau.grad G_tau = 0 near {G_tau = 0} (take a multiple of grad G_tau inside, a field whose tangential part does this near dB_R, and a partition of unity); its flow maps the closed ball to itself, dB_R to dB_R and {G = 0} onto {G_tau = 0}.
P(F in U_R) = 1 by Bulinskaya's lemma: (F(z),grad F(z)) in R^{d+1} is a non-degenerate Gaussian vector (F(z) and grad F(z) are independent with variances 1 and (1/d)Id), so a.s. it has no zero on the d-dimensional ball; likewise (F, tangential gradient) in R^d on the (d-1)-dimensional sphere dB_R.
By the RWM with k = 2, w = 1 and the continuous mapping theorem for the functional min(n_R,K_R), which is bounded and continuous at every point of U_R (use its lower and upper semicontinuous envelopes if measurability is an issue):
        int n(f_l;x,R)dsigma(x) -> E n_R(F)     for every R > 0.                                                       (5.1)

Step 3 (identification). Almost surely n_R(F) = N(R;F) := number of connected components of {F = 0} that are contained in the open ball B_R. Let F in U_R. A component Omega of {F != 0} in the closed ball that does not meet dB_R has closure in the open ball (at a zero on dB_R the zero set crosses dB_R transversally and both adjacent sides meet dB_R).
So dOmega is a finite union of compact connected C^2 hypersurfaces Gamma_1,...,Gamma_p, components of {F = 0} in B_R. By Jordan-Brouwer each Gamma_i has an interior and an exterior, and Omega lies in one of them. There is exactly one i with Omega in int(Gamma_i): if there were none, Omega together with the sets closure(int Gamma_i) would be a
non-empty bounded open and closed subset of R^d; if Omega were in int(Gamma_1) and int(Gamma_2), then Gamma_2 in int(Gamma_1) and Gamma_1 in int(Gamma_2), while the connected unbounded set Gamma_1 u ext(Gamma_1), which does not meet Gamma_2, lies in ext(Gamma_2): a contradiction. Put out(Omega) = Gamma_i.
The map out is injective (Omega contains the inner side of a neighbourhood of out(Omega)) and onto the set of components Gamma of {F = 0} in B_R: the nodal domain adjacent to Gamma from inside lies in int(Gamma), which is contained in B_R because the complement of B_R is connected and unbounded. This proves the claim.
By Nazarov-Sodin (J. Math. Phys. Anal. Geom. 12 (2016), Theorem 1; conditions (rho1)-(rho4) hold for the uniform measure on S^{d-1}, see their Section 1.2.2 for (rho4) [correction of 22 December 2026: Section 1.1.2, not 1.2.2]), E N(R;F)/|B_R| -> nu_d > 0 as R -> infty.                       (5.2)

Step 4 (lower bound). Let v(rho) = sigma(ball of radius rho) = |B_rho|(1+O(rho^2))/|S^d|. For a nodal domain Omega and p in Omega, {x: Omega in B(x,R/lambda)} is contained in B(p,R/lambda). Hence int n(f;x,R)dsigma(x) = sum_Omega sigma{x: Omega in B(x,R/lambda)} <= v(R/lambda)N(f), and by (5.1)
liminf N(f_l)/l^d >= |S^d| E n_R(F)/|B_R| for every R; by (5.2) liminf N(f_l)/l^d >= |S^d|nu_d.

Step 5 (small domains). If diam(Omega) <= delta R/lambda, 0 < delta < 1, then Omega in B(x,R/lambda) for all x with dist(x,p) < (1-delta)R/lambda. So the number of nodal domains with diameter <= delta R/lambda is at most v((1-delta)R/lambda)^{-1} int n(f;x,R)dsigma(x).

Step 6 (large domains; this is where spherical harmonics are better than general eigenfunctions). Claim: the number of nodal domains of diameter > delta R/lambda is <= C_d l^d/(delta R) + C_dl^{d-1}.
Let diam(Omega) > delta R/lambda. There are p, q in Omega with |p-q| >= (2/pi)delta R/lambda in R^{d+1}, so |p_i - q_i| >= 2h for some coordinate i, where 2h := (2/pi)delta R/(lambda(d+1)^{1/2}). There is an integer m with mh strictly between p_i and q_i. As Omega is connected, it meets S_{i,m} := S^d cap {x_i = mh}, |mh| < 1, a round sphere of
dimension d-1, and it contains a connected component of S_{i,m} \ {f = 0}. So the number of these Omega is at most sum_{i,m} beta_{i,m}, beta_{i,m} = number of components of S_{i,m} \ {f = 0}; there are at most (d+1)(2/h+1) pairs (i,m). It remains to show beta_{i,m} <= (8l+1)^{d-1}.
Remove a point from S_{i,m} and use the stereographic coordinate u in R^{d-1}: x = (quadratic polynomials in u)/(1+|u|^2). f is the restriction of a homogeneous polynomial of degree l, so (1+|u|^2)^l f(x(u)) = P(u), a polynomial of degree <= 2l. Every component of S_{i,m}\{f=0} contains a component of R^{d-1}\{P = 0}. So it suffices that
a real polynomial P of degree <= D_0 on R^n, n >= 1, has at most (2D_0+1)^n components of {P != 0} (apply with D_0 = 2l; the bound is (4l+1)^{d-1} <= (8l+1)^{d-1}). Proof: let U_1,...,U_J be distinct components, u_i in U_i, rho > max|u_i|, and T_xi(u) = P(u)^2(rho^2-|u|^2) + <xi,u>, xi in R^n. For xi = 0, T_0 vanishes on the boundary of the component U_i' of
U_i cap B_rho that contains u_i, and T_0(u_i) > 0. So for small |xi| the maximum of T_xi over the closure of U_i' is attained in U_i', which gives J distinct critical points. By Sard's theorem for almost all xi all real critical points of T_xi are non-degenerate, hence isolated solutions in C^n of n polynomial equations of degree <= 2D_0+1; by Bezout's
inequality there are at most (2D_0+1)^n of them. This proves the claim.

Step 7. By Steps 5, 6 and (5.1): limsup N(f_l)/l^d <= (1-delta)^{-d}|S^d| E n_R(F)/|B_R| + C_d/(delta R). Let R -> infty (use (5.2)), then delta -> 0. QED (Theorem 2)

## 6. Sources, what is known, what is new, what stays open

Read at the cited place (TeX sources and texts in targets/scout-dispersive/refs unless noted):
- J. Bourgain, arXiv:1303.2881, Introduction, Theorem on N_E, Section 5 "Further comments". Refereed: Israel J. Math. 201 (2014) 611-630.
- M. Ingremeau, Local weak limits of Laplace eigenfunctions, arXiv:1712.03431 (v3), Tunisian J. Math. 3 (2021) 481-515, refereed: definition of local weak limits, Berry's conjecture, Theorem on T^2, Section 5.3: lower bound for N in all dimensions; upper bound only for d = 2 ("There could be nodal domains which are much larger, and we have no
  bound on them ... we can estimate the number of large nodal domains ... if we work in dimension 2"). An earlier arXiv version (text read) has a remark on S^2: RANDOMLY chosen spherical harmonics satisfy Berry's conjecture with high probability.
- A. Romaniega, A. Sartori, Nodal set of monochromatic waves satisfying the random wave model, arXiv:2011.03467 (journal version exists: J. Differential Equations 333 (2022), reference not re-checked): explicit finite sums of plane waves in R^m, double limit; Introduction, Theorem 1.1. Our construction is the analogue with point sources instead of plane waves.
- A. Enciso, A. Garcia-Ruiz, D. Peralta-Salas, arXiv:2502.01291 (unrefereed preprint): explicit eigenfunctions on the square and other integrable polygons (all reduce to flat tori); no sphere.
- A. Sartori, On the universality of the Nazarov-Sodin constant, arXiv:2208.04208 (preprint): random non-Gaussian coefficients on S^2, expectation of the nodal count; its discussion mentions deterministic results only for T^2.
- X. Han, Spherical harmonics and point configurations on the sphere, arXiv:2209.03403 (preprint): explicit quantum ergodic spherical harmonics as sums of Gaussian beams; no statement about local Gaussian statistics or nodal domains (text searched).
- A. Garcia-Ruiz, arXiv:2305.14906 (preprint, v2 of October 2026): equivalence of two formulations of Berry's property; no example on the sphere. M. Ingremeau, A. Rivera, arXiv:2011.02943: evolved Lagrangian states, not eigenfunctions. M. Abert, N. Bergeron, E. Le Masson, arXiv:1810.05601: weak versions.
- F. Nazarov, M. Sodin, arXiv:1507.02017 = J. Math. Phys. Anal. Geom. 12 (2016) 205-278, refereed: Theorem 1 with conditions (rho1)-(rho4), Sections 1.2.1-1.2.2 [correction of 22 December 2026: Section 1.1, with 1.1.1 for (rho1)-(rho3) and 1.1.2 for (rho4)]. F. Nazarov, M. Sodin, arXiv:0706.2409 = Amer. J. Math. 131 (2009), refereed: random spherical harmonics on S^2.
- G. Szego, Orthogonal Polynomials, Theorem 8.21.13 and (4.9.19) (OCR text of the book read at Theorem 8.21.13).
Standard facts used without a page reference: Faber-Krahn on spheres, Bulinskaya's lemma, Jordan-Brouwer, Funk-Hecke, Bezout's inequality, Sard, interior elliptic estimates.

New, as far as two rounds of web search, the local arXiv index and the papers above show: (1) a deterministic implementation of the RWM on a compact manifold that is not flat, with a necessary and sufficient condition, in all dimensions d >= 2; (2) for spherical harmonics on S^d every sequence with the RWM has the full nodal count asymptotics also for d >= 3 (Step 6; the
same argument should work for eigenfunctions of T^d, which are trigonometric polynomials of degree O(lambda); remark, not proved here).

What this does not settle: the arithmetic hyperbolic case that Bourgain mentions (there the eigenvalues are expected to be simple and nothing can be superposed); any manifold without large multiplicities; statements about all or almost all eigenfunctions of S^d (false for zonal functions); sup norms and moments of order >= 2d/(d-1).
A sceptical reader may say that S^d has so much multiplicity that examples must exist; the point is that they are explicit, that the condition is sharp, and that no non-flat example was recorded.

## 7. Checks

code/checks.py (output checks.out): (1) formula (1.2) with the constant A_d for d = 2,3,4,5; (2) exact algebra: R in Lemma 3 is even in every s_i and has degree 24 = (q+1)2^{q+1} for q = 2 and 64 for q = 3 (d = 2); (3) d = 2, l = 400 and 2000, Corollary 3: mean square, two-point correlations against J_0, distribution of values against the Gaussian
(N = 200: P(|psi|<1) = .6825 against .6827). code/nodal.py (nodal_run2.out): nodal counts of the explicit functions next to those of one random spherical harmonic of the same degree, for six pairs (l,N) with 60 <= l <= 200; the two counts differ by 1 to 20 percent (the run hit its time limit before the last pair l = 260). These numbers illustrate; no proof uses them.
