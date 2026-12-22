<!-- Blind reconstruction: P181, Theorem B (weighted energy up to the boundary).
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-3dbaf12d-501e-51a0-bdb3-8cc5cddfa758) that saw only the statement (no hint), not our proof; last part sent 18:44 UTC, 22 December 2026;
2 part(s), joined here without changes by the coordinator. No human has checked this text. -->

VERDICT: RECONSTRUCTED. Theorem B is true. I have a complete proof of the full statement (general smooth G, every g in H^{1/2}, every eps in (0,1), every minimizer). Nothing is missing that I know of. I did not open the repository, search the web or use git.

Idea in 5 lines: S(s) = energy in {d<s}, k = log(s/eps). For every s, u is compared in {d<s} with ut = R_A(Q), one random centre A, Q = heat flow of u(.,s), then a homotopy to w(.,s), then w(y,2t). Only the relative phase of u and w on slice s costs a factor k with a constant that is not small. A vortex-sharp retraction, a tuned density for A and Hardy (u = g at t = 0) give S(s) <= 0.95 k [s e_T(s) + H(s)^2/(8s)] + affordable terms. The constant is 8/(3 pi) = 0.849 plus small errors. Integrating against ds/(s k^2) with a weighted Hardy inequality absorbs everything, because the constant is < 1.

Full text of BLIND.md in two parts. PART 1 of 2 (Sections 0-3):

# BLIND proof of Theorem B

Started: 22 December 2026, 17:57 UTC. Plan saved 18:29 UTC, complete text 18:42 UTC. Verdict: RECONSTRUCTED (full statement, general smooth G).

## 0. Statement (word for word)

SETTING. G is a bounded domain in R^3 with smooth boundary, d(x) = dist(x,dG). g: dG -> S^1 (the unit circle in R^2 = C) is in H^{1/2}(dG;S^1). w = harmonic extension of g to G (both components), ||g||^2 := int_G |grad w|^2 (equivalent to the squared H^{1/2} seminorm). For 0 < eps < 1 and u in H^1(G;R^2)
   e_eps(u) = |grad u|^2/2 + (1-|u|^2)^2/(4 eps^2),   E_eps(u;A) = int_A e_eps(u) dx.
u_eps is ANY minimizer of E_eps(.;G) among all u in H^1(G;R^2) with trace g on dG.

THEOREM B. There is a constant C_G that depends only on G such that for all g in H^{1/2}(dG;S^1), all eps in (0,1) and all minimizers u_eps
   int_G e_eps(u_eps) / log(2 + d(x)/eps) dx <= C_G (1 + ||g||^2).

BACKGROUND that I use (given without proof): |u_eps| <= 1; u_eps is smooth in G; E_eps(u_eps;G) <= C_G (1+||g||^2)(1+log(1/eps)).

## 1. Could it be false? (heuristics, not part of the proof)

Let A_j be the energy of u_eps in the layer 2^j eps < d < 2^{j+1} eps. Theorem B says: sum_j A_j/(j+1) <= C(1+||g||^2).
- Projecting w to S^1 from a random centre gives a map with energy <= C (j+1) W_j in layer j (W_j = Dirichlet energy of w in the layer). So a COMPETITOR satisfies Theorem B. But u_eps minimizes the unweighted energy, so the weighted bound is not automatic.
- A bound S(h) <= C(1+||g||^2) log(h/eps) for every single layer {d<h} is not enough; it loses loglog(1/eps). The critical enemy is A_j ~ 1 for all j. It is realised by a vortex line that runs along dG at height ~eps over data g ~ const: in the half-plane section u = e^{2 i theta}, with energy 2 pi log(s/eps) per unit length in {d<s}.
- This enemy is not minimal: the same line at height s costs only pi log(s/eps) + O(1). The ratio is 1/2. So a numerical constant decides. A competitor that is worse than optimal by a factor C gives only S <= C k s S'(s) with k = log(s/eps). This allows S ~ k^{1/C}, which is good enough if and only if C < 1.
- Many small dipoles: a dipole of length r adds ~r to ||g||^2 and a line of length ~r at height <~ r. Both sides add up; no contradiction.
So the statement should be true, and the proof needs a competitor with a sharp enough constant. Below the constant is 8/(3 pi) = 0.849 (plus small errors).

## 2. Notation and reduction to one inequality

Coordinates. Sigma = dG with the induced metric g_0 and area dy. There is h_* in (0,1), depending on G, such that (y,t) -> y + t n(y) (n = inner normal) is a diffeomorphism of Sigma x (0,h_*) onto {d<h_*}, smooth up to t=0, and d = t. The Euclidean metric is dt^2 + g_t with (1+C_0 t)^{-1} g_0 <= g_t <= (1+C_0 t) g_0. From now on |grad f|^2 = |grad_y f|^2 + |d_t f|^2 is taken in the PRODUCT metric g_0 + dt^2, and for h_0 <= h_*, I in (0,h_0),
  EE(v;I) = int_I int_Sigma [ |grad v|^2/2 + (1-|v|^2)^2/(4 eps^2) ] dy dt.
(2.1)  K^{-1/2} EE(v;I) <= E_eps(v;{d in I}) <= K^{1/2} EE(v;I),   K = K(h_0) -> 1 as h_0 -> 0.

Slices. u = u_eps is a fixed minimizer.
  e_T(t) = (1/2) int_Sigma |grad_y u(y,t)|^2 dy,  e_N(t) = (1/2) int |d_t u|^2 dy,  e_P(t) = int (1-|u|^2)^2/(4 eps^2) dy,
  e = e_T+e_N+e_P,  S(s) = int_0^s e dt = EE(u;(0,s)).
These are finite for every t in (0,h_0), because u is smooth in G. w is smooth in G and |w| <= 1.
  om(t) = int_Sigma |grad w(y,t)|^2 dy (full gradient),  so int_0^{h_0} om dt <= C ||g||^2.
(2.2) u and w are in H^1(Sigma x (0,h_0)) with trace g. So for a.e. y the functions t -> u(y,t), w(y,t) are absolutely continuous on [0,h_0) with value g(y) at t=0 and with derivative in L^2.

Weight. kappa_1 >= 1 is a constant to be chosen (it will depend only on G), s_1 = eps e^{kappa_1}, k(t) = max(kappa_1, log(t/eps)). So k is nondecreasing, k = kappa_1 on (0,s_1], and (1/k)' = -1/(t k^2) for t > s_1.
  N = int_0^{h_0} e/k dt;  N_T, N_N = the same with e_T, e_N.   N <= S(h_0)/kappa_1 < infinity.

Reduction. Let eps_0 = (h_0/2) e^{-kappa_1}.
(a) If eps >= eps_0, then the left side of Theorem B is <= E_eps(u;G)/log 2 <= C(1+||g||^2)(1+log(1/eps_0)). Done.
(b) Let eps < eps_0. Then s_1 < h_0/2 and log(h_0/eps) >= 1, 1+log(1/eps) <= (2+log(1/h_0)) log(h_0/eps). The part {d >= h_0} contributes at most E_eps(u;G)/log(h_0/eps) <= C(1+||g||^2). For t < h_0 we have 1/log(2+t/eps) <= (kappa_1/log 2)/k(t) (for t >= s_1 even <= 1/k(t)). So it suffices to prove N <= C(1+||g||^2).
Integration by parts gives
(2.3)  N = S(h_0)/k(h_0) + int_{s_1}^{h_0} S(s) ds/(s k(s)^2),   S(h_0)/k(h_0) <= C(1+||g||^2) (background bound).
For functions R >= 0 write J[R] = int_{s_1}^{h_0} R(s) ds/(s k(s)^2). By (2.3), J[S] <= N.

PROPOSITION 1. Let H(s) = int_0^s (2 e_N(t))^{1/2} dt, Y(s) = (int_0^s om(t)^{1/2} dt)^2, k^(t) = 1 + max(0,log(t/eps)). There are h_0, kappa_*, C_1 depending only on G such that for all kappa_1 >= kappa_*, eps < eps_0 and all s in [s_1,h_0)
  S(s) <= 0.95 k(s) [ s e_T(s) + H(s)^2/(8s) ] + 0.02 k(s) s e(s) + 0.01 S(s)
          + C_1 [ s e(s) + H(s)^2/s ] + C_1 [ k(s) s om(s) + k(s) Y(s)/s + int_0^s k^ om dt ].
(C_1 does not depend on kappa_1.)

Proposition 1 implies Theorem B. Weighted Hardy inequality: for f >= 0,
(2.4)  int_0^{h_0} (int_0^s f dt)^2 ds/(s^2 k(s)) <= 4 int_0^{h_0} f^2/k dt;
indeed 1/k is nonincreasing, so k(s)^{-1/2} int_0^s f <= int_0^s f k^{-1/2} dt, and the classical Hardy inequality applies to f k^{-1/2}. Hence
  J[k s e_T] <= N_T,   J[k H^2/(8s)] <= (1/8) 4 int 2 e_N/k = N_N,   J[k s e] <= N,
  J[s e] <= N/kappa_1,   J[H^2/s] <= 8 N/kappa_1,
  J[k s om] <= int om/k <= C||g||^2,   J[k Y/s] <= 4 int om/k <= C||g||^2,
  J[int_0^s k^ om] <= int_0^{h_0} k^(t) om(t) ( int_{max(t,s_1)}^{h_0} ds/(s k^2) ) dt <= int k^ om/k dt <= 2 int om <= C||g||^2,
because int_{max(t,s_1)}^infinity ds/(s log^2(s/eps)) = 1/k(t) and k^ <= 1+k <= 2k. Since N_T+N_N <= N, (2.3) gives
  N <= C(1+||g||^2) + (0.95+0.02+0.01+9 C_1/kappa_1) N + C||g||^2.
Choose kappa_1 = max(kappa_*, 900 C_1). N is finite, so N <= C(1+||g||^2). QED (Theorem B from Prop. 1).

It remains to prove Proposition 1.

## 3. Tools

Fixed numbers: delta_1 = 1/100, beta_1 = 1/50, beta_2 = 1/200, b_0 = 1/200, c_1 = 1/400, eta = 1/100, r_0 = e^{-1/8} = 0.8825, beta_* = 3 pi/4. D = closed unit disc in C, q^ = q/|q|. C denotes constants that depend only on G, on these numbers and on the fixed functions p, f, F below; C(delta,I) may also depend on the parameters delta, I of Section 4. <.,.> is the real scalar product in C = R^2.

3.1 Retraction. For |a| < 1, z in D, z != a:  R_a(z) = (z-a)(1-conj(a) z) / |(z-a)(1-conj(a) z)|.
If |z| = 1 then 1-conj(a) z = z conj(z-a), so R_a(z) = z. If |q| = 1 then R_{aq}(zq) = q R_a(z). For 0 < rho <= 1 let R_a^rho(z) = min(1,|z-a|/rho) R_a(z), R_a^rho(a) = 0. For |a| <= 1-delta_1/2 we have |1-conj(a) z| >= delta_1/2, so (z,a,rho) -> R_a^rho(z) is locally Lipschitz on D x {|a| <= 1-delta_1/2} x (0,1].

3.2 Density P. beta(e^{i phi}) = |phi| for -pi < phi <= pi (geodesic distance to 1). p(e^{i phi}) = A_0 min(beta_*, (beta-beta_1)_+)^2 with A_0 such that int_{-pi}^{pi} p dphi = 1. This integral is 2 A_0 beta_*^2 (pi - beta_1 - 2 beta_*/3) = 2 A_0 beta_*^2 (pi/2 - beta_1). Put c_0 = A_0, M_0 = A_0 beta_*^2. Then
(3.1)  p <= M_0,  p <= c_0 beta^2,  alpha := 2 pi (c_0 M_0)^{1/2} = 2 pi A_0 beta_* = (8/(3 pi))/(1-2 beta_1/pi) = 0.8598 < 0.86.
f >= 0 is a Lipschitz function with compact support in (r_0, 1-delta_1) and int f(r) r dr = 1. P(r e^{i phi}) = p(e^{i phi}) f(r) is a Lipschitz probability density on C, with supp P in {r_0 < r < 1-delta_1, beta >= beta_1}. So
(3.2)  dist(x, supp P) >= r_0 sin(beta_1) > 0.017 for all real x in [0,1].

3.3 Random centre. a has density P, b is uniform in {|b| <= b_0}, a and b are independent; E = expectation. For q in D: m(q) = q^ if |q| >= 3/4, m(q) = 4q/3 if |q| <= 3/4; nu(q) = 1 if |q| <= 3/4, nu(q) = 0 if |q| >= 7/8, linear in |q| between. A(q) = a m(q) + b nu(q). Then:
 - |A(q)| <= 1-delta_1+b_0 = 1-delta_1/2, and q -> A(q) is Lipschitz with a constant C for all a, b;
 - for EVERY q in D the law of A(q) has a density <= M_A := max(sup P, 1/(pi b_0^2)). (For |q| >= 3/4 the law of a m(q) is a rotation of P; for |q| <= 3/4 b nu(q) = b. Adding an independent variable does not increase the sup of a density.)
 - A(q) = a q^ if |q| >= 7/8.

LEMMA 2. Let Q, W: Sigma x (0,s) -> D and rho = rho(t) in (0,c_1] be locally Lipschitz, ut = R^rho_{A(W)}(Q). For a.e. point x = (y,t):
(i) E|grad ut|^2 <= C(1+log(1/rho))(|grad Q|^2+|grad W|^2) + C|rho'|^2 1_{|Q|<1-delta_1/4},  E(1-|ut|^2)^2 <= C rho^2 1_{|Q|<1-delta_1/4}.
(ii) If |W(x)| >= 7/8, let Q' = Q conj(W^) and chi = 1 if dist(Q',supp P) < rho, chi = 0 otherwise. Then
  E (1/2)|grad ut|^2 <= (1+eta)^2 (pi/2) P(Q') log(2/rho) |grad Q|^2 + C|grad Q|^2 + C(1+log(1/rho))|grad W|^2 + C|rho'|^2 chi,   E(1-|ut|^2)^2 <= C rho^2 chi.
(iii) If |W(x)| >= 7/8 and dist(Q',supp P) >= 1/100, then |ut| = 1 and |grad ut| <= C(|grad Q|+|grad W|) for a.e. (a,b).
Proof. For a.e. x the maps Q, m(W), nu(W), rho are differentiable at x. For such x and all (a,b) with |Q-A| not in {0,rho} (this excludes a null set of (a,b), because A = A(W(x)) has a density) the chain rule holds at x, with |grad A| <= C|grad W|:
  if |Q-A| > rho: ut = e^{i Theta} locally, Theta = arg(Q-A)+arg(1-conj(A)Q), |grad ut| = |grad Theta| <= (|grad Q|+|grad A|)(1/|Q-A| + 2/delta_1);
  if |Q-A| < rho: |grad ut| <= (|grad Q|+|grad A|)(1/rho + 2/delta_1) + |rho'|/rho.
(i): int_{rho<|z|<1} M_A |z|^{-2} dz = 2 pi M_A log(1/rho) and Prob(|Q-A| < rho) <= pi M_A rho^2. If |Q| >= 1-delta_1/4, then |Q-A| >= delta_1/4 = c_1 >= rho and the second case does not occur.
(ii): Now A = a W^ and ut = W^ R_a^rho(Q'). (On the set {|W| >= 7/8} nu(W) = 0, so grad nu(W) = 0 a.e. there.) On |Q'-a| > rho we have Theta = arg W^ + arg(Q'-a) + arg(1-conj(a)Q'), so |grad Theta|^2 <= (1+eta)|grad arg(Q'-a)|^2 + C(|grad Q'|^2+|grad W|^2). Substitute a = Q'-r e^{i th}. Then d_j arg(Q'-a) = <d_j Q', i e^{i th}>/r, and P(a) <= P(Q')+L r, L = Lip(P). So
  int_{|a-Q'|>rho} P(a) (1/2)|grad arg(Q'-a)|^2 da <= (1/2) sum_j int_rho^2 (P(Q')+L r) dr/r int_0^{2 pi} <d_j Q', i e^{i th}>^2 dth <= (pi/2)|grad Q'|^2 [P(Q') log(2/rho) + 2L].
The event |Q'-a| < rho has probability <= pi rho^2 sup P, and 0 if chi = 0; there use the bound from (i). Finally |grad Q'|^2 <= (1+eta)|grad Q|^2 + C|grad W|^2, since |Q| <= 1 and |grad W^| <= (8/7)|grad W|.
(iii): |Q-A| = |Q'-a| >= 1/100 > rho; use the first case. QED

(Lemmas 3, 4 and Sections 4-8 follow in PART 2.)

BLIND.md, PART 2 of 2 (Lemmas 3, 4, Sections 4-8). VERDICT: RECONSTRUCTED (full Theorem B).

LEMMA 3 (homotopy). There is a Lipschitz map F: D x D x [0,1/2] -> D, (z,q,x) -> F(z,q,x), with
(F1) F(z,q,0) = z, F(z,q,1/2) = q.   (F2) |d_x F| <= C|z-q|.
(F3) Let |z| >= 1-delta_1, |q| >= 7/8, z^ = q^ e^{i phi}, -pi < phi <= pi. If |phi| > beta_1 and 0 <= x <= 1/8, then F = z e^{-x}, also for all (z',q') near (z,q). In all other cases (|phi| <= beta_1, or x >= 1/8) P(F conj(q^)) = 0.
(F4) If |q| >= 7/8 and |z-q| <= beta_2, then dist(F conj(q^), supp P) >= 1/100.
Proof. Let Pi = z e^{-x} on [0,1/8]; Pi = r_0((2-8x)z+(8x-1)q) on [1/8,1/4]; Pi = (r_0+(1-r_0)(4x-1))q on [1/4,1/2]. Let mu = min(1,max(0,|z-q|/beta_2-1)) and F = (1-mu)((1-2x)z+2xq) + mu Pi. F is Lipschitz with values in D, and (F1) holds. |d_x F| <= 2|z-q|+16 mu <= (2+16/beta_2)|z-q|, because mu = 0 for |z-q| <= beta_2.
(F3): If |phi| <= beta_1, the convex sector {r e^{i psi} q^: 0 <= r <= 1, |psi| <= beta_1} contains 0, z, q, hence F; there P(. conj(q^)) = 0. If |phi| > beta_1, then |z-q| >= dist(z, ray of q) >= 0.99 sin(beta_1) > 0.019 > 2 beta_2, so mu = 1 near (z,q) and F = Pi. For x in [1/8,1/4] |F| <= r_0, where P = 0; for x in [1/4,1/2] F is on the ray of q, where P(. conj(q^)) = 0.
(F4): mu = 0, |F-q| <= beta_2, and (3.2) gives distance >= 0.017-0.005. QED

LEMMA 4 (heat flow on Sigma). Let U in C^infinity(Sigma;R^2), |U| <= 1, T_0 = (1/2) int |grad U|^2, V(.,tau) = e^{tau Lap} U with the Laplace-Beltrami operator of g_0. For 0 < tau <= 1:
(H1) |V| <= 1, |grad V| <= C tau^{-1/2}.
(H2) int |grad V|^2 <= 2 T_0,  int_0^infinity int |Lap V|^2 dy dtau <= T_0,  int |V(tau)-U|^2 dy <= 2 tau T_0.
(H3) int_0^1 int |grad V|^4 dy dtau <= C T_0.
Proof. (H1): maximum principle for <V,xi>, |xi| = 1. With c = max |Gauss curvature|, Bochner's formula gives (d_tau-Lap)|grad V|^2 <= 2c|grad V|^2, and (d_tau-Lap)|V|^2 = -2|grad V|^2. So (d_tau-Lap)(tau|grad V|^2+(c+1/2)|V|^2) <= 0 for tau <= 1, and tau|grad V|^2 <= c+1/2. (H2): d/dtau (1/2) int|grad V|^2 = -int|Lap V|^2; and in an eigenbasis int|V(tau)-U|^2 = sum (1-e^{-lam tau})^2 |c_lam|^2 <= tau sum lam |c_lam|^2. (H3): int|grad V|^4 = -sum_i int V^i div(|grad V|^2 grad V^i) <= 4 int |Hess V| |grad V|^2, since |V| <= 1; so int|grad V|^4 <= 16 int|Hess V|^2 <= 16 int|Lap V|^2 + C int|grad V|^2 (integrated Bochner formula). Integrate in tau and use (H2). QED

## 4. The competitor

Fix s in [s_1,h_0). delta in (0,1/20) and I >= 1 are parameters (chosen in Section 7, they depend only on G), and kappa_* >= I+log(1/delta), so eps <= delta e^{-I} s. Let U = u(.,s) (smooth), V as in Lemma 4 (T_0 = e_T(s)), w_s = w(.,s).
Choice of l. By (H3) int (tau int|grad V|^4 dy) dtau/tau over [(delta e^{-I}s)^2,(delta s)^2] is <= C e_T(s), and this interval has dtau/tau-length 2I. So there is l in [delta e^{-I}s, delta s] with
(4.1)  l^2 int |grad V(y,l^2)|^4 dy <= C e_T(s)/I.
Let V_l = V(.,l^2); eps <= l <= s/20. Let h = h_1 s, h_1 = 2(c_0/M_0)^{1/2} = 2/beta_* = 8/(3 pi) = 0.849.
Maps Q, W on Sigma x (0,s):
  Layer I,   s-l <= t < s:     Q = V(y,(s-t)^2),   W = w_s(y).
  Layer II,  s/2 <= t <= s-l:  Q = F(V_l(y), w_s(y), min(1/2,(s-l-t)/h)),   W = w_s(y).
  Layer III, 0 < t <= s/2:     Q = W = w(y,2t).
At t = s-l both formulas give V_l. At t = s/2 we have (s/2-l)/h >= 0.45/0.849 > 1/2, so Q = w_s = w(y,2t). So Q and W are continuous and locally Lipschitz on Sigma x (0,s), with values in D.
Let r(t) = max(eps, min(l,t,s-t)), rho(t) = c_1 eps/r(t) <= c_1. Then |rho'| <= c_1 eps/r^2 <= c_1/r and rho^2/eps^2 = c_1^2/r^2. Define
  ut = R^rho_{A(W)}(Q) for 0 < t <= s-eps;   ut = (1-xi)Q + xi R^rho_{A(W)}(Q), xi = (s-t)/eps, for s-eps <= t < s.
Admissibility. ut is locally Lipschitz in Sigma x (0,s). (a) t -> s: V is smooth on Sigma x [0,infinity), so ut is Lipschitz up to t = s with ut(.,s) = U = u(.,s). (b) t -> 0: for 0 < t <= eps we have rho = c_1, ut = Psi(w(y,2t)) with Psi(q) = R^{c_1}_{A(q)}(q). Psi: D -> D is Lipschitz and Psi(q) = q for |q| = 1. So ut is in H^1 near t = 0, and ut(y,t) -> Psi(g(y)) = g(y) for a.e. y by (2.2): the trace is g. (c) The expectation of EE(ut;(0,s)) is finite by Section 5. So for a.e. (a,b) the map v = ut in {d<s}, v = u in {d>=s} is in H^1(G;R^2) with trace g, and minimality gives E_eps(u;{d<s}) <= E_eps(ut;{d<s}). Take the expectation and use (2.1):
(4.2)  S(s) <= K E[ EE(ut;(0,s)) ].

## 5. Energy of the competitor

"Cost" of a set = expectation of the EE-energy of ut on this set. I use 1+log(1/rho(t)) <= C k^(t) (because r <= max(eps,t)), k^(s) <= 2k(s), k(s) >= 1, and |rho'|^2 + rho^2/eps^2 <= C/r^2. C_2 denotes a constant C that multiplies a small parameter; like every C it does not depend on delta, I, kappa_1.

By (H2) and (1-|U|)^2 <= (1-|U|^2)^2, for 0 < sig <= l,
(5.1)  int (1-|V(y,sig^2)|)^2 dy <= 2 int(1-|U|)^2 + 2 int|V-U|^2 <= 8 eps^2 e_P(s) + 4 sig^2 e_T(s) <= 8 max(eps,sig)^2 e(s).
With sig = s-t, tau = sig^2 and 0 < lam <= l,
(5.2)  int_{s-lam}^s int |grad Q|^2 dy dt = int_0^lam int (|grad V|^2 + 4 sig^2 |Lap V|^2)(y,sig^2) dy dsig <= 2 lam e_T(s) + 2 lam int_0^infinity int|Lap V|^2 dy dtau <= 4 lam e_T(s).

5.0 Strip s-eps < t < s. Here rho = c_1. The map z -> R_A^{c_1}(z)-z is Lipschitz in (z,A) and vanishes for |z| = 1, so |R_A^{c_1}(Q)-Q| <= C(1-|Q|). Hence |grad ut| <= C(|grad Q|+|grad w_s|)+C(1-|Q|)/eps and 1-|ut| <= C(1-|Q|). By (5.1), (5.2) the cost is <= C eps (e(s)+om(s)) <= C s e(s) + C k(s) s om(s).

5.1 Rest of Layer I (eps < sig < l, r = sig). Lemma 2(i), (5.2) and |{|V(.,sig^2)| < 1-delta_1/4}| <= C sig^2 e(s) (from (5.1)) give
  cost <= C k(s) l (e_T(s)+om(s)) + C int_eps^l sig^{-2} C sig^2 e(s) dsig <= C_2 delta k(s) s e(s) + C s e(s) + C k(s) s om(s).

5.2 Layer II, bad sets. B_U = {|V_l| < 1-delta_1}, B_w = {|w_s| < 7/8}, Gam = Sigma \ (B_U union B_w). By (5.1) (l >= eps) and (4.1),
(5.3)  |B_U| <= C l^2 e(s),   int_{B_U}|grad V_l|^2 <= |B_U|^{1/2} (int|grad V_l|^4)^{1/2} <= C I^{-1/2} e(s).
On B_w we have |w_s-g| >= 1/8 a.e., so by (2.2) and Minkowski
(5.4)  |B_w| <= 64 int|w_s-g|^2 dy <= 64 int (int_0^s |d_t w| dt)^2 dy <= 64 Y(s).
In Layer II r = l, rho' = 0, |grad_y Q| <= C(|grad V_l|+|grad w_s|), |d_t Q| <= C/h <= C/s. By Lemma 2(i):
  cost(B_U) <= C k(s) s int_{B_U}(|grad V_l|^2+|grad w_s|^2+s^{-2}) dy + C s l^{-2}|B_U| <= C_2 (I^{-1/2}+delta^2) k(s) s e(s) + C k(s) s om(s) + C s e(s);
  cost(B_w \ B_U) <= C(delta,I) k(s) |B_w|/s + C k(s) s om(s) <= C(delta,I) k(s) Y(s)/s + C k(s) s om(s), because |grad V_l| <= C/l <= C(delta,I)/s by (H1).

5.3 Layer II, good set Gam (main term). Here |V_l| >= 1-delta_1, |w_s| >= 7/8. Let V_l^ = w_s^ e^{i phi(y)}, x = (s-l-t)/h, Q' = Q conj(w_s^). By (F3), P(Q') = 0 unless |phi| > beta_1 and x < 1/8, and then Q = V_l e^{-x} (near the point), so
  P(Q') = p(e^{i phi}) f(|V_l| e^{-x}),   |grad Q|^2 = e^{-2x}(|grad V_l|^2+|V_l|^2/h^2)   (h does not depend on y).
Substituting R = |V_l| e^{-x} we get int_0^{1/8} f(|V_l|e^{-x}) e^{-2x} dx <= |V_l|^{-2} int f(R) R dR = |V_l|^{-2}. With dt = h dx, (3.1), int|grad V_l|^2 <= 2 e_T(s) and Z(s) := int_Gam beta(e^{i phi})^2 dy:
(5.5)  (pi/2) int_Gam int P(Q')|grad Q|^2 dt dy <= (pi/2) int_Gam p(e^{i phi}) [h |grad V_l|^2/|V_l|^2 + 1/h] dy
         <= (pi/2)[ 2 M_0 h_1 (1-delta_1)^{-2} s e_T(s) + (c_0/h_1) Z(s)/s ] = alpha [ (1-delta_1)^{-2} s e_T(s) + Z(s)/(8s) ],
because 2 M_0 h_1 = 4 (c_0 M_0)^{1/2} and c_0/h_1 = (c_0 M_0)^{1/2}/2.
In Lemma 2(ii) this is multiplied by (1+eta)^2 log(2/rho), and log(2/rho) = log(800 l/eps) <= k(s)+log 800 <= (1+eta) k(s) if kappa_* >= 100 log 800.
The other terms on Gam: C int|grad Q|^2 <= C[s e_T(s)+s om(s)+s^{-1} int|V_l-w_s|^2] by (F2); C k(s) s om(s); and the potential term: by (F4) chi = 0 where |V_l-w_s| <= beta_2, so it is <= C s l^{-2} |{|V_l-w_s| > beta_2}| <= C(delta,I) s^{-1} int|V_l-w_s|^2 dy. Moreover, by (H2), (2.2) and Minkowski,
(5.6)  int|V_l-w_s|^2 dy <= 3 int|V_l-U|^2+3 int|U-g|^2+3 int|g-w_s|^2 <= 6 l^2 e_T(s) + 3 H(s)^2 + 3 Y(s).
So cost(Gam) <= (1+eta)^3 alpha k(s)[(1-delta_1)^{-2} s e_T(s)+Z(s)/(8s)] + C(delta,I)[s e(s)+(H(s)^2+Y(s))/s] + C k(s) s om(s).

5.4 Layer III, Q = W = w(y,2t). Where |w(y,2t)| >= 7/8 we have Q' = |w| in [7/8,1]; by (3.2) and Lemma 2(iii) the energy density is <= C|grad W|^2. Where |w(y,2t)| < 7/8, Lemma 2(i) gives E(density) <= C k^(t)|grad W|^2 + C r(t)^{-2}; there |w(y,2t)-g(y)| >= 1/8, and r(t) >= min(l,t) >= delta e^{-I} t for t <= s/2. Since |grad W(y,t)| <= 2|grad w|(y,2t),
  cost <= C int_0^s k^(t) om(t) dt + C(delta,I) int_0^s t^{-2} int|w(y,t)-g(y)|^2 dy dt <= C(delta,I) int_0^s k^ om dt (Hardy for a.e. y, by (2.2)).

5.5 Sum.
(5.7)  E EE(ut;(0,s)) <= (1+eta)^3 alpha k(s)[(1-delta_1)^{-2} s e_T(s)+Z(s)/(8s)] + C_2(delta+I^{-1/2}) k(s) s e(s)
          + C(delta,I){ s e(s)+(H(s)^2+Y(s))/s + k(s) s om(s)+k(s)Y(s)/s+int_0^s k^ om dt }.
The right side is finite for each s (H(s)^2 <= 2s S(s), Y(s) <= s int_0^s om), as needed in Section 4(c).

## 6. The relative phase on the slice (Hardy step with constant 1)

LEMMA 5. Z(s) <= (1+eta)(1-2 delta_1)^{-2} H(s)^2 + C_3 [ eps S(s) + l^2 e_T(s) + Y(s) ], C_3 = a constant C.
Proof. Let B_0: D -> [0,pi], B_0(z) = beta(z^) for |z| >= 1-2 delta_1, B_0(z) = beta(z^)|z|/(1-2 delta_1) for |z| < 1-2 delta_1. B_0 is Lipschitz. On Gam beta(e^{i phi}) = B_0(V_l conj(w_s^)), and |V_l conj(w_s^) - U conj(g)| <= |V_l-U|+|w_s^-g| <= |V_l-U|+2|w_s-g|, since |w_s^-w_s| = 1-|w_s| <= |g-w_s|. By (H2) and (5.4),
  Z(s)^{1/2} <= ||B_0(U conj(g))||_{L^2(Sigma)} + C (l^2 e_T(s))^{1/2} + C Y(s)^{1/2}.
For a.e. y let b(t) = B_0(u(y,t) conj(g(y))). It is absolutely continuous on [0,s] and b(0) = B_0(1) = 0. On the open set {t: |u(y,t)| > 1-2 delta_1} b = beta(u^ conj(g)) and |b'| <= |d_t u|/|u| <= (1-2 delta_1)^{-1}|d_t u| a.e. On J = {t < s: |u(y,t)| <= 1-2 delta_1} |b'| <= C|d_t u| and (1-|u|^2)^2 >= 4 delta_1^2, so |J| <= (eps^2/delta_1^2) int_0^s (1-|u|^2)^2/(4 eps^2) dt, and by Cauchy-Schwarz int_J |d_t u| dt <= |J|^{1/2}(int_0^s|d_t u|^2)^{1/2} <= (eps/delta_1) e*(y), e*(y) = int_0^s [ |d_t u|^2/2+(1-|u|^2)^2/(4 eps^2) ] dt. Since b(s) <= pi,
  b(s) <= (1-2 delta_1)^{-1} int_0^s |d_t u|(y,t) dt + min(pi, C eps e*(y)).
The L^2(Sigma) norm of the first term is <= (1-2 delta_1)^{-1} H(s) (Minkowski). The square of the norm of the second is <= pi C eps int e* dy <= C eps S(s). Now use (x+x')^2 <= (1+eta)x^2+C x'^2. QED

## 7. Proof of Proposition 1

Insert Lemma 5 into (5.7) and (5.7) into (4.2). With C_4 = K(1+eta)^3 (alpha/8) C_3 (independent of delta, I, kappa_1):
  S(s) <= K(1+eta)^4 (1-2 delta_1)^{-2} alpha k(s)[s e_T(s)+H(s)^2/(8s)]
        + [K C_2(delta+I^{-1/2}) + C_4 delta^2] k(s) s e(s) + C_4 k(s)(eps/s) S(s) + (terms of the form C_1[...] in Prop. 1).
Choice of constants, in this order:
 1. h_0 = h_0(G) <= h_* with K(h_0) <= 1.01. The first constant is <= 1.01 * 1.01^4 * 0.98^{-2} * 0.86 < 0.942 < 0.95.
 2. delta small, I large (depending only on G) such that K C_2(delta+I^{-1/2})+C_4 delta^2 <= 0.02.
 3. kappa_* such that kappa_* >= I+log(1/delta), kappa_* >= 100 log 800 and C_4 x e^{-x} <= 0.01 for x >= kappa_*. As k(s) eps/s = x e^{-x} with x = log(s/eps) >= kappa_1 >= kappa_*, the S(s)-term is <= 0.01 S(s).
C_1 is then determined by delta, I, G; it does not depend on kappa_1. This proves Proposition 1, and with Section 2 Theorem B. QED

## 8. Hostile reading

1. Constants. p, f, F, eta, delta_1, ... are absolute. Then h_0(G), then delta, I, then kappa_*, C_1, then kappa_1 = max(kappa_*, 900 C_1), then eps_0. Nothing depends on eps, g, u or s. l depends on s, but only through the fixed window [delta e^{-I}s, delta s].
2. Only g in H^{1/2} is used: |g| = 1 a.e., w in H^1, |w| <= 1, and absolute continuity on a.e. normal line. No smoothing of g, no degree, no number of singularities, no lifting. The bad set of w is paid by Hardy: |w-g| >= 1/8 there.
3. Admissibility: trace g because Psi = id on S^1; trace u(.,s) because the flow starts at tau = 0; the vortices of u(.,s), of w and of the homotopy need no topological matching, since all of them are preimages {Q = A} of one random centre and ut = R_A(Q) is defined for all of them at once.
4. Numbers smaller than 1: alpha = 0.8598; product with all factors < 0.942; total in Section 2: 0.95+0.02+0.01+0.01 = 0.99. The absorption is legitimate because N < infinity.
5. The sharp constant matters: if R_a had a distorted vortex (energy > pi log per unit length) or if P were uniform with chord distance instead of beta, the constant could reach 1 (e.g. p = |e^{i phi}-1|^2/(4 pi) with the chord distance gives exactly 1). R_a here is sharp because its second factor is smooth up to the circle.
6. Test on the critical enemy u = e^{2 i theta}, w = 1: s e_T = pi, H^2/(8s) = pi, S = 2 pi k. Prop. 1 would give 2 pi k <= (0.95+0.02+0.01) 2 pi k + O(1): false for large k, so the enemy is excluded, as it must be.
7. Minimality is used only in (4.2), for each s separately, with competitors that differ from u only in {d<s}. Of the regularity theory only |u| <= 1 and smoothness inside G are used. The background bound is used only for S(h_0), for {d >= h_0} and for eps >= eps_0.
8. Order of integration: in (2.4) the weight 1/k is constant for t < s_1, so energy at heights t < s_1, where Prop. 1 is not available, is included in N and controlled.
9. Numerical checks (Python): alpha = 0.859773; (F3), (F4) on 200000 random samples, no violation; the coefficient (pi/2)P(Q)|grad Q|^2 of log(1/rho) in Lemma 2(ii) by quadrature for rho = 1e-2 ... 1e-8 (difference converges). These are sanity checks only; the proof does not rely on them.
10. By-product, not needed above: the background bound follows from the same tools, even without the "1+". Take ut = R^rho_{A(w)}(w) in all of G with rho = c_1 min(1,eps/d). As in 5.4 its expected energy is <= C int k^(d)|grad w|^2 + C int_{|w|<7/8} max(eps,d)^{-2}; the last integral is <= C||g||^2 by Hardy near dG and, for d >= h_*, by |{|w|<7/8}| <= 64 int_G (1-|w|)^2 <= C||g||^2 (Poincare for w - mean and the trace inequality, |g| = 1). So E_eps(u_eps;G) <= C||g||^2 (1+log(1/eps)), and then the proof gives Theorem B with C_G ||g||^2 on the right.

END OF BLIND.md.
