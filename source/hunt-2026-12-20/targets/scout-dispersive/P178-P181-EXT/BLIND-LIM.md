<!-- Blind reconstruction: extension of P178 and P181: the limit eps -> 0 for fixed boundary data, statements (a)-(d) (Theorem 2 of the extension, N = 3); result: reconstructed; it also proves lower bounds by c Lambda(g) for every smooth G.
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-4eaea8b5-4a51-5933-8e08-30cb31e77f22) that saw only the statement, the facts (K1), (K2), (K3) (the agent had proved the bound of the Jacobian for N = 3 before); no hint, not our proof; last part sent 19:25 UTC, 22 December 2026;
3 part(s), joined here without changes by the coordinator. No human has checked this text. -->

TASK 2 (limit eps -> 0), FINAL REPORT, part 1 of 3 (Sections 0-4). Finished 19:23 UTC on my clock.

VERDICTS: (a) RECONSTRUCTED. (b) RECONSTRUCTED. (c) RECONSTRUCTED. (d) RECONSTRUCTED. No counterexample found.
Used as given: (a) (K1) and (F0); (b) only (K1), and only for the o(1); (c), (d) (K1) and (K3). For (a), (b) the method works in R^N for every N >= 2, given (K1) and (F1)-(F4) there (Section 9, Appendix B).
Not proved, not needed: existence of lim int V; constants in (a), (c) independent of G. Only I have checked the text (two complete readings). The examples (T2), (T4), (T5) and the one in 10.1 are heuristic; no proof uses them.
Parts 2 and 3 follow at once (Sections 5-9; Sections 10, 11 and Appendix B).

====================
# BLIND PROOF, second task (limit eps -> 0) — independent attempt

Time at start: see the first line of the log below. (Message of the coordinator dated 19:16 UTC, 22 December 2026.)

## 0. The statement, word for word

SETTING. G is a bounded domain in R^3 with smooth boundary, d(x) = dist(x,dG), g in H^{1/2}(dG;S^1) is FIXED, u_eps is any minimizer of E_eps(.;G) in H^1(G;R^2) with trace g, e_eps(g) := E_eps(u_eps;G), V_eps(u) = (1-|u|^2)^2/(4 eps^2), zeta = 1-|u_eps|^2, Lam(g) := limsup_{eps -> 0} e_eps(g)/log(1/eps) (finite).
For parts (c), (d): dG is simply connected (a sphere topologically), T(g) is the distribution on dG with <T(g),phi> = int_G H . grad Phi, where u in H^1(G;R^2) is any extension of g, Phi any Lipschitz extension of phi, H = 2(u_y ^ u_z, u_z ^ u_x, u_x ^ u_y) (known: this does not depend on the extensions), and L_G(g) := (1/(2 pi)) sup{ <T(g),phi> : |phi(x)-phi(y)| <= d_G(x,y) }, d_G = geodesic distance in the closure of G.

FACTS that you may use (known or proved by others).
 (K1) limsup_{eps -> 0} int_G e_eps(u_eps)/log(2+d/eps) dx <= C_G Lam(g), with C_G depending only on G; and E_eps(u_eps;{d < A eps}) -> 0 for every A >= 1.
 (K2) your (F0), (F1)-(F4) and (I), (II).
 (K3) (Bourgain-Brezis-Mironescu 2004, dG simply connected) e_eps(g) = pi L_G(g) log(1/eps) + o(log(1/eps)); and L_G(g) = 0 if and only if g = e^{i phi} with phi in H^{1/2}+W^{1,1}.

STATEMENTS.
 (a) limsup_{eps -> 0} Q_eps <= C Lam(g) for each of the quantities Q_eps = int_G V_eps(u_eps), int_G |grad|u_eps||^2, int_G zeta^al |grad u_eps|^2 (al > 0), int_G |Ju_eps|; C depends on G and al, not on g.
 (b) For any two of the three quantities int_G V_eps(u_eps), int_G |grad|u_eps||^2, int_G zeta^al|grad u_eps|^2 (al > 0): Q_eps <= C Q'_eps + o(1) as eps -> 0, where C depends only on the exponents al, al' (not on G, g).
 (c) int_G |Ju_eps| >= pi L_G(g) for every eps in (0,1); and for Q_eps = int_G |Ju_eps| or one of the quantities in (b): c L_G(g) <= liminf Q_eps <= limsup Q_eps <= C L_G(g) with 0 < c < C independent of g.
 (d) The following are equivalent: e_eps(g) = o(log(1/eps)); int_G V_eps(u_eps) -> 0; |u_eps| -> 1 STRONGLY in H^1(G); L_G(g) = 0; int_G |Ju_eps| -> 0.

TASK. (1) Save the statement word for word with the time. (2) First check whether parts could be false (for example (b): potential energy without gradient of the modulus, or the converse; vortex lines at the boundary; al small, al large; data for which e_eps(g) is not O(1) although L_G(g) = 0). (3) Prove everything completely, or prove the strongest version you can and say exactly what is missing. (4) Hostile rereading: which o(1) depend on g; where minimality is used; the layer {d < A eps}; scales between eps and d(x).
Verdict for each of (a), (b), (c), (d): RECONSTRUCTED | PARTLY RECONSTRUCTED (which part) | FAILED (where) | STATEMENT FALSE (with a counterexample). If your method works in R^N, N >= 4 or N = 2, for (a), (b), say so in one paragraph.
Rules: no repository, no web search for the statement or a paper containing it, no git, no other agents. BLIND.md may be quoted by number. Interim state about 20:45 UTC, finish by 22:30 UTC. Text in parts of at most 15000 characters, to the coordinator only.

---
Tue Dec 22 07:00:01 PM UTC 2026
## Plan (saved in the first pass)
Global weight lambda(x) = l(max(1,r(x)/eps)), l(t) = (1+log t)/t, r(x) = min(dist(x,S),d(x)/16), S = {|u_eps| <= 1-s_0}. Then
 Step 1: every quantity Q_eps (V, |grad|u||^2, zeta^al|grad u|^2, |Ju|) is <= C int_G lambda^beta e_eps (exact, no o(1); test the zeta-equation in all of G, zeta has trace 0).
 Step 2: int_G lambda^beta e_eps <= C int_G q + C R_beta for each density q (V, |grad|u||^2, zeta^al|grad u|^2), because Lemma 2 of BLIND.md holds for every q; R_beta = int_G l(max(1,d/(16 eps)))^beta e_eps.
 Step 3: R_beta -> 0 by (K1), for fixed g.
 (a): Step 1, 2 with q = V and (F0) on Whitney balls. (b): Steps 1-3. (c): test T(g) with u_eps; (K3). (d): from (c).

## 1. Could the statements be false?

(T1) Potential energy without gradient of the modulus (the converse is trivially impossible: V = 0 means |u| = 1). u = c e^{ik.x}, 0 < c < 1, |k|^2 = (1-c^2)/eps^2 is a solution with |grad|u|| = 0 and V = (1-c^2)^2/(4eps^2). So (b) is false for solutions. For minimizers this is excluded by (I): the energy density is (1-c^4)/(4eps^2), so the energy in B_{K eps} is ~ K^3 eps, more than C K (log K)^2 eps. This is used in Lemma 5.
(T2) Slowly turning phase, g = e^{ikx_1}, k fixed. Formally zeta = eps^2k^2 in G with a boundary layer of width eps; so int V ~ eps^2, int |grad|u||^2 ~ eps^3, int zeta^al|grad u|^2 ~ eps^{2al}. All tend to 0, but the quotients are unbounded. So the additive o(1) in (b) cannot be dropped, and it is not of the same order for the three quantities. (b) as stated survives.
(T3) al small / large. For a straight vortex line of length h, int zeta^al|grad u|^2 ~ h int_eps^1 (eps/r)^{2al} 2 pi dr/r ~ (pi/al) h, so C must blow up as al -> 0 (al = 0 gives log(1/eps)); for al large the integral is ~ c h/al (only the core counts), still > 0. Consistent with "C depends on al, al'".
(T4) Vortex lines at depth t from dG. Energy ~ h log(t/eps), and V, |grad|u||^2, |Ju| ~ h each. For t >= A eps interior balls of radius ~ t see them; for t < A eps the energy tends to 0 by (K1). The danger for (a): for a line at depth t = eps log(1/eps), say, the ratio energy/log(1/eps) tends to 0 although int V ~ h. (K1) controls exactly this: its weight 1/log(2+t/eps) counts such a line with h, and the sum is <= C_G Lam(g). Consistent.
(T5) e_eps(g) unbounded although L_G(g) = 0. Take disjoint discs D_i in dG with radii h_i, chi_i = 1_{D_i} smoothed at scale s_i << h_i, phi = 2 pi sum chi_i, g = e^{i phi}, with sum h_i < infinity and sum h_i log(h_i/s_i) = infinity. Then g is in H^{1/2} (|g|^2 ~ sum h_i), phi is in W^{1,1} but not in H^{1/2}, L_G(g) = 0, and e_eps(g) ~ sum h_i min(log(h_i/s_i), 1+log^+(s_i/eps)) -> infinity, but it is o(log(1/eps)). At scale eps the discs with s_i^2 < eps h_i carry a vortex ring at depth ~ s_i, of total length sum_{s_i^2 < eps h_i} h_i -> 0. So V -> 0 and |u_eps| -> 1 in H^1 although u_eps is not bounded in H^1. (d) is consistent.
(T6) dG not simply connected. G a solid torus, g smooth with degree 1 on the meridians: T(g) = 0, but there is a vortex line along the core. So (c), (d) need the hypothesis on dG; (a), (b) do not.
No counterexample found.

## 2. Conventions; the known facts inside G

"BLIND n" = number n of BLIND.md. C, c > 0 are absolute; C_al, C(beta,al'), ... depend only on the exponents shown. u = u_eps, 0 < eps < 1, E_eps(A) = E_eps(u;A), Theta(y,r) = r^{-1}E_eps(B_r(y)). s_0 in (0,1/10] is the absolute constant of BLIND 2 (F2 is not used in Sections 2-7). l(t) = (1+log t)/t for t >= 1; l is nonincreasing, l(1) = 1, 1/t <= l(t), |l'(t)| = (log t)/t^2 <= l(t)/t.

(2.1) (BLIND 5(a), P1, P3) |u| <= 1; u is a minimizer in every ball B contained in G; u is smooth in G; and, E_eps being differentiable along psi in H^1_0(G;R^2),
      int_G grad u:grad psi dx = eps^{-2} int_G zeta u.psi dx    for all psi in H^1_0(G;R^2).
(2.2) (BLIND (4.2)) If B_{2r}(y) is in G and r >= 8 eps, then Theta(y,r) <= C_4 log(r/eps)^2.
(2.3) There are absolute K_4 >= 8, C: if r >= K_4 eps, B_{2r}(x) is in G and |u| > 1-s_0 in B_r(x), then zeta(x) <= C l(r/eps)^2.
   Proof. Let K_4 >= 8 be such that C_4 (log t)^2 <= t^{a_0} for t >= K_4. Rescale B_{2r}(x) to B_1: eps' = eps/(2r) <= 1/16, and use (F3) at the centre with r' = 1/2: r' >= eps', dist(0,dB_1) = 1 > sqrt(eps'), Theta' = Theta(x,r) <= C_4 log(r/eps)^2 <= (r/eps)^{a_0} = (r'/eps')^{a_0}. So zeta(x)^2 = 4eps'^2V_{eps'} <= 4C_0 (eps'/r')^4 (1+Theta(x,r))^2 <= 4C_0 (eps/r)^4 (1+C_4 log(r/eps)^2)^2 <= C l(r/eps)^4.
(2.4) (Proof of BLIND Lemma 2) Let S = {x in G : |u(x)| <= 1-s_0}. If y in S, r >= K_2 eps, B_{4r}(y) is in G, M = log(r/eps), rho_0 = r (C_6M^2)^{-4}, then the set of radii rho in (rho_0,r) for which dB_rho(y) meets S has measure >= 2 rho_0.
   (Rescale B_{4r}(y) to B_1; eps' = eps/(4r) <= 1/32, r' = 1/4, B_{2r'}(0) is in B_{7/8}. The statement is what Steps 1-3 of BLIND 4.4 prove, before (4.4) is used. Steps 1-3 use minimality, (F1), (F4), (2.2).)

## 3. Lower bounds near S for all densities

Densities: q_V = V_eps(u), q_M = |grad|u||^2, q_al = zeta^al |grad u|^2 (al > 0). c_q > 0 denotes a constant that is absolute for q_V, q_M and depends only on al for q_al.

Lemma 5. There is an absolute K >= 8, and for each density q a constant c_q > 0, such that: if y in S and B_{2K eps}(y) is in G, then int_{B_{K eps}(y)} q dx >= c_q eps.

Proof. Choose K >= 8 with (pi s_0/3) K^2 > C_4 (log K)^2. w(x) = u(y+eps x) is a minimizer of E_1 in B_{2K}, |w| <= 1, |w(0)| <= 1-s_0, and E_1(w;B_K) <= C_4 K (log K)^2 by (2.2). If no c_q exists, there are such w_n with int_{B_K} q(w_n) -> 0 (q written with eps = 1). -Delta w_n = w_n(1-|w_n|^2), |w_n| <= 1 in B_{2K} bounds w_n in C^{2,1/2}(closure B_K); a subsequence converges in C^2(closure B_K) to w with -Delta w = w(1-|w|^2), |w| <= 1, |w(0)| <= 1-s_0,
   (3.1)   E_1(w;B_K) <= C_4 K (log K)^2 < (s_0/4)|B_K|.
 q = q_V: |w| = 1 in B_K, contradiction at 0.
 q = q_M: |w_n| -> |w| uniformly and grad|w_n| -> 0 in L^2, so |w| = c is constant, c <= 1-s_0. Then 0 = Delta|w|^2/2 = |grad w|^2 + w.Delta w gives |grad w|^2 = c^2(1-c^2), and the energy density is c^2(1-c^2)/2 + (1-c^2)^2/4 = (1-c^4)/4 >= (1-c)/4 >= s_0/4. This contradicts (3.1).
 q = q_al: (1-|w|^2)^al|grad w|^2 = 0, so grad w = 0 on the open set {|w| < 1}. {w = w(0)} is closed in B_K, and open since it is contained in {|w| < 1}. So w = a is constant, |a| <= 1-s_0, and a(1-|a|^2) = 0, a = 0; the energy density is 1/4 >= s_0/4. This contradicts (3.1). QED

Lemma 6. Let K_5 = max(K_2,K). If y in S, r >= K_5 eps and B_{4r}(y) is in G, then for each density q
   int_{B_{2r}(y)} q dx >= c'_q r (log(r/eps))^{-8},   c'_q = c_q/(2K C_6^4).
Proof. Let {rho_1,...,rho_n} be a maximal subset with mutual distances >= 2K eps of the set of bad radii in (2.4) (finite, not empty). The intervals [rho_i-2K eps,rho_i+2K eps] cover this set, so 4K eps n >= 2 rho_0. Choose z_i in S with |z_i-y| = rho_i. Then |z_i-z_j| >= |rho_i-rho_j| >= 2K eps, so the balls B_{K eps}(z_i) are disjoint; they lie in B_{r+K eps}(y), inside B_{2r}(y); and B_{2K eps}(z_i) lies in B_{3r}(y), inside G. By Lemma 5, int_{B_{2r}(y)} q >= n c_q eps >= c_q rho_0/(2K). QED

## 4. The global weight; every quantity is bounded by a weighted energy

For x in G let D(x) = dist(x,S) (= infinity if S is empty) and
   r(x) = min( D(x), d(x)/16 ),   delta(x) = max(1,r(x)/eps),   lambda(x) = l(delta(x)).
r is 1-Lipschitz, so lambda is Lipschitz on G, lambda <= 1, lambda is bounded below by a positive constant on G (eps fixed, G bounded), and as in BLIND (4.7)
   (4.1)   lambda^{-1} <= delta,   |grad lambda| <= lambda/(eps delta)  a.e. in G.
   (4.2)   zeta <= C_5 lambda^2 in G.
((4.2): if r(x) >= K_4 eps, then B_{2r(x)}(x) is in G and |u| > 1-s_0 in B_{r(x)}(x) since r(x) <= D(x); use (2.3). If r(x) < K_4 eps, then zeta <= 1 <= l(K_4)^{-2}lambda(x)^2.)

Proposition 1. For every eps in (0,1) and al > 0 (no error term, absolute C):
   (i)   int_G zeta^al|grad u|^2 <= 2 C_5^al int_G lambda^{2al} e_eps(u);
   (ii)  int_G V_eps(u) + int_G |grad|u||^2 <= C int_G lambda^2 e_eps(u);
   (iii) int_G |Ju| <= C int_G lambda e_eps(u).

Proof. (i) is (4.2). *Test functions.* zeta is in H^1(G) n L^infinity, with trace 1-|g|^2 = 0, so zeta is in H^1_0(G). Let mu = 1 or mu = lambda. 1/mu is bounded and Lipschitz, zeta/mu is in H^1_0 n L^infinity, and psi = u zeta/mu is in H^1_0(G;R^2). As sum_j u.u_{x_j} d_j f = -(1/2) grad zeta.grad f, (2.1) gives
   (4.3)   (1/2) int_G grad zeta.grad(zeta/mu) + eps^{-2} int_G |u|^2 zeta^2/mu = int_G zeta|grad u|^2/mu.
(ii) mu = 1: (1/2)int|grad zeta|^2 + eps^{-2}int|u|^2zeta^2 = int zeta|grad u|^2. On {|u| >= 1/2}: V = zeta^2/(4eps^2) <= eps^{-2}|u|^2zeta^2, and |grad|u||^2 = |grad zeta|^2/(4|u|^2) <= |grad zeta|^2. So int_{|u|>=1/2}(V+|grad|u||^2) <= 3 int_G zeta|grad u|^2 <= 6C_5 int_G lambda^2e_eps by (i). On {|u| < 1/2}: zeta > 3/4, so lambda^2 > 3/(4C_5) by (4.2), and V+|grad|u||^2 <= 2e_eps <= (8C_5/3)lambda^2e_eps.
(iii) mu = lambda: grad(zeta/lambda) = grad zeta/lambda - zeta grad lambda/lambda^2, and |zeta grad zeta.grad lambda|/lambda^2 <= |grad zeta|^2/(2lambda) + zeta^2|grad lambda|^2/(2lambda^3), where by (4.1) zeta^2|grad lambda|^2/lambda^3 <= zeta^2/(eps^2 delta^2 lambda) <= zeta^2/eps^2 = 4V. With zeta/lambda <= C_5 lambda, (4.3) gives
   (4.4)   int_G |grad zeta|^2/lambda <= 4 int_G zeta|grad u|^2/lambda + 4 int_G V <= C int_G lambda e_eps   (by (ii), lambda <= 1).
By BLIND 4.8, |u||Ju| <= |grad zeta||grad u|/2. On {|u| >= 1/2}: |Ju| <= |grad zeta||grad u| <= |grad zeta|^2/(2lambda) + lambda|grad u|^2/2. On {|u| < 1/2}: |Ju| <= |grad u|^2/2 <= e_eps <= C lambda e_eps. Integrate and use (4.4). QED

(End of part 1 of 3.)

TASK 2 (limit eps -> 0), FINAL REPORT, part 2 of 3 (Sections 5-9).
====================
## 5. The weighted energy is bounded by each of the quantities

For beta > 0 put   R_beta(eps) = int_G l( max(1,d(x)/(16 eps)) )^beta e_eps(u_eps) dx.

Proposition 2. Let beta > 0 and q one of q_V, q_M, q_{al'}. There is C = C(beta,al') (C = C(beta) for q_V, q_M) such that for every eps in (0,1)
   (5.1)   int_G lambda^beta e_eps(u) dx <= C int_G q dx + C R_beta(eps).

Proof. Fix an absolute integer k_0 with 2^{k_0} >= 4K_5, and r_k = 2^k eps. Decompose G:
 G_1 = {D >= d/16}: here lambda = l(max(1,d/(16eps))); contribution <= R_beta(eps).
 U_* = {D < d/16, D < r_{k_0}, d < 8r_{k_0}}: here d/(16eps) < 2^{k_0}, so lambda^beta <= 1 <= l(2^{k_0})^{-beta} l(max(1,d/(16eps)))^beta; contribution <= C_beta R_beta(eps).
 U_{k_0} = {D < d/16, D < r_{k_0}, d >= 8r_{k_0}};   U_k = {D < d/16, r_{k-1} <= D < r_k} for k > k_0.
 Let k >= k_0, x in U_k. Then D(x) < r_k and d(x) >= 8r_k (for k > k_0: d > 16D >= 16r_{k-1}). So there is y in S with |x-y| < r_k, and d(y) > 7r_k. Let {y_1,...,y_n} be a maximal subset with mutual distances >= r_k of {y in S : d(y) > 7r_k} (finite, G is bounded). The balls B_{2r_k}(y_i) cover U_k; the balls B_{r_k/2}(y_i) are disjoint. Lemma 6 with r = r_k/4 >= K_5 eps (B_{r_k}(y_i) is in G; log(r/eps) <= k) gives int_{B_{r_k/2}(y_i)} q >= c'_q (r_k/4) k^{-8}, so n r_k <= 4 k^8 (c'_q)^{-1} int_G q. (2.2) with r = 2r_k (B_{4r_k}(y_i) is in G) gives E_eps(B_{2r_k}(y_i)) <= C r_k k^2. Hence
   (5.2)   E_eps(U_k) <= C (c'_q)^{-1} k^{10} int_G q,   k >= k_0.
 On U_k, k > k_0: lambda = l(max(1,D/eps)) <= l(2^{k-1}) <= 2(1+k)2^{-k}. On U_{k_0}: lambda <= 1. So the contribution of the sets U_k, k >= k_0, is at most
   C (c'_q)^{-1} [ k_0^{10} + sum_{k > k_0} (2(1+k)2^{-k})^beta k^{10} ] int_G q = C(beta,al') int_G q.   QED

## 6. The remainder

Lemma 7. For fixed G, g and every beta > 0: R_beta(eps) -> 0 and E_eps({d < A eps}) -> 0 (A >= 1) as eps -> 0.
Proof. The second claim is part of (K1). Let om(A) = sup_{t >= A} l(t/16)^beta log(2+t), A >= 16; om(A) -> 0 as A -> infinity. On {d >= A eps}: l(d/(16eps))^beta <= om(A)/log(2+d/eps); on {d < A eps} the weight is <= 1. So
   R_beta(eps) <= om(A) int_G e_eps(u_eps)/log(2+d/eps) dx + E_eps({d < A eps}),
and by (K1) limsup_{eps->0} R_beta(eps) <= om(A) C_G Lam(g) for every A >= 16. Lam(g) < infinity; let A -> infinity. QED

## 7. Proofs of (a), (b), (c), (d)

(b) Let q, q' be two of the densities q_V, q_M, q_al, q_{al'}. Put beta = 2 for q = q_V, q_M and beta = 2al for q = q_al. Proposition 1 and Proposition 2 (for q') give for every eps in (0,1)
   (7.1)   int_G q dx <= C int_G q' dx + C R_beta(eps),   C = C(al,al'),
and R_beta(eps) -> 0 by Lemma 7. This is (b). In the same way (Proposition 1(iii), beta = 1)
   (7.2)   int_G |Ju_eps| dx <= C int_G q' dx + C R_1(eps).
(F0) is not used here.

(a) First V. Let x_j, d_j = d(x_j) >= 4eps be the covering of BLIND 5(c): {d >= 4eps} is covered by the balls B(x_j,d_j/4), and the balls B(x_j,d_j/2) have overlap <= 33^3. (F0) in B(x_j,d_j/2) (eps <= d_j/4) and log(2+d(x)/eps) <= 3 log(d_j/(2eps)) in B(x_j,d_j/2) (shown there) give int_{B(x_j,d_j/4)} V <= 3C_0 int_{B(x_j,d_j/2)} e_eps/log(2+d/eps). Sum:
   int_G V_eps(u_eps) <= C int_G e_eps(u_eps)/log(2+d/eps) dx + E_eps({d < 4eps}).
By (K1), limsup int_G V_eps(u_eps) <= C C_G Lam(g). The other quantities: (7.1), (7.2) with q' = q_V. This is (a), with C = C_al C_G.

(c) *Lower bound for |Ju|.* Let phi satisfy |phi(x)-phi(y)| <= d_G(x,y) on dG, Phi(x) = inf_{y in dG}( phi(y)+d_G(x,y) ) for x in closure(G). Phi = phi on dG, |Phi(x)-Phi(x')| <= d_G(x,x') <= C_G|x-x'|, and d_G(x,x') = |x-x'| if the segment is in G; so Phi is Lipschitz and |grad Phi| <= 1 a.e. in G. u_eps is an H^1 extension of g and |H| = 2|Ju_eps|. So <T(g),phi> = int_G H.grad Phi <= 2 int_G|Ju_eps|. Take the supremum over phi: 2 pi L_G(g) <= 2 int_G|Ju_eps|, i.e. pi L_G(g) <= int_G|Ju_eps| for every eps in (0,1).
 *Lower bound for the others.* By (7.2), pi L_G(g) <= C int_G q' + C R_1(eps); so liminf int_G q' >= (pi/C) L_G(g), C = C(al') independent even of G.
 *Upper bounds.* By (K3), Lam(g) = pi L_G(g) (dG simply connected). By (a), limsup Q_eps <= C_al C_G pi L_G(g).

(d) (i) e_eps(g) = o(log(1/eps)); (ii) int V -> 0; (iii) |u_eps| -> 1 in H^1(G); (iv) L_G(g) = 0; (v) int|Ju_eps| -> 0.
 (i) <=> (iv): (K3). (iv) => (ii), (v) and int|grad|u_eps||^2 -> 0: upper bounds in (c). (iv) => (iii): moreover int_G(1-|u_eps|)^2 <= int_G zeta^2 = 4eps^2 int_G V_eps(u_eps) <= 4eps^2 e_eps(g) -> 0 (always). (ii) => (iv), (v) => (iv): lower bounds in (c). (iii) => (iv): (iii) implies int|grad|u_eps||^2 -> 0; lower bound in (c) with q' = q_M. QED

## 8. Additions (not requested; (a)-(d) above do not use them)

### 8.1 The Jacobian is comparable with the other three, for every G
Lemma 8. There are absolute K_J >= 8, c_J > 0: if y in S and B_{2K_J eps}(y) is in G, then int_{B_{K_J eps}(y)} |Ju| dx >= c_J eps.
Proof. Otherwise for every integer n >= 8 there is a minimizer w_n of E_1 in B_{2n} with |w_n(0)| <= 1-s_0 and int_{B_n}|Jw_n| <= 1/n. A subsequence converges in C^2_loc(R^3) to w with -Delta w = w(1-|w|^2), |w| <= 1, grad w bounded, |w(0)| <= 1-s_0, Jw = 0 in R^3, and by (2.2) E_1(w;B_R) <= C_4 R (log R)^2 for R >= 8. Let j_k = w ^ w_{x_k}. Then d_i j_k - d_k j_i = 2 w_{x_i} ^ w_{x_k} = 0 and div j = w ^ Delta w = 0. So j_1, j_2, j_3 are harmonic and bounded, hence constant (Liouville), and |j|^2|B_R| <= int_{B_R}|grad w|^2 <= 2C_4 R(log R)^2 forces j = 0. w is not identically 0 (energy |B_R|/4). Near a point with w != 0, |w|^2 d(arg w) = j = 0, so w.nu = 0 there for a fixed unit vector nu; w is real analytic, so w.nu = 0 in R^3 and w = f nu' with nu' orthogonal to nu, f : R^3 -> [-1,1], -Delta f = f(1-f^2), |f(0)| <= 1-s_0. By Modica's gradient bound for bounded entire solutions (Comm. Pure Appl. Math. 38 (1985)), |grad f|^2/2 <= (1-f^2)^2/4, so int_{B_R}|grad f|^2 <= E(R) := E_1(f;B_R). Pohozaev's identity 3E(R) - int_{B_R}|grad f|^2 = R int_{dB_R}(e_1(f)-|d_nu f|^2) gives 2E(R) <= R E'(R), so E(R) >= R^2 E(1) for R >= 1, and E(1) > 0. This contradicts E(R) <= C_4R(log R)^2. QED
Hence Lemma 6 and Proposition 2 hold also for q_J = |Ju| (K replaced by max(K,K_J)), and with (7.2):
   (8.1)  any two of the FOUR quantities int V, int|grad|u_eps||^2, int zeta^al|grad u_eps|^2, int|Ju_eps| satisfy Q_eps <= C Q'_eps + C R_beta(eps) for every eps in (0,1), C depending only on the exponents (dG need not be simply connected).

### 8.2 Lower bounds by Lam(g), and (d), for every G and without (K3)
Lemma 9. There is an absolute C such that for every u in H^1(G;R^2) with |u| <= 1 and trace g
   (8.2)  Lam(g) <= C int_{|u| < 3/4} |grad u|^2 dx.
Proof. For |a| <= 1/2 and 0 < t <= 1/4 let P_a be the map of BLIND 3.1 with t in place of eps: P_a is Lipschitz on the closed disc, |P_a| <= 1, |P_a(z)| = 1 if |z-a| >= t, P_a(z) = z if |z| = 1, lip P_a(z) <= C/max(|z-a|,t). So P_a o u is in H^1(G;R^2) with trace g, and e_t(g) <= E_t(P_a o u). Average over |a| <= 1/2: int max(|z-a|,t)^{-2} da is <= C log(2/t) always and <= C if |z| >= 3/4, and |{a : |z-a| < t}| <= pi t^2. So
   e_t(g) <= C int_G |grad u|^2 + C log(2/t) int_{|u|<3/4} |grad u|^2 + C t^{-2} t^2 |G|.
Divide by log(1/t) and let t -> 0 (u is fixed). QED
Take u = u_eps. On {|u_eps| < 3/4}: zeta > 7/16. So for EVERY eps in (0,1)
   (8.3)  Lam(g) <= C (16/7)^al int_G zeta^al |grad u_eps|^2 dx   (no error term; with (K3): pi L_G(g) <= C (16/7)^al int_G zeta^al|grad u_eps|^2 for every eps in (0,1)),
and with (7.1), (8.1): Lam(g) <= C int_G q' + C R_beta(eps) for q' = V, |grad|u||^2, |Ju|. Together with (a): for every bounded smooth G and each of the four quantities
   (8.4)  c Lam(g) <= liminf Q_eps <= limsup Q_eps <= C Lam(g),   c depends only on the exponent, C on the exponent and G.
Consequence: for EVERY bounded smooth G the following are equivalent: e_eps(g) = o(log(1/eps)); all four quantities tend to 0; |u_eps| -> 1 in H^1(G); one of the four quantities tends to 0 along one sequence eps_n -> 0. Only the condition L_G(g) = 0 needs dG simply connected (T6). If dG is simply connected, (K3) turns (8.4) into (c).

### 8.3 An identity for the potential energy
Let v(eps) = int_G V_eps(u_eps). For 0 < eps < eps_0 < 1
   (8.5)  e_eps(g) - e_{eps_0}(g) = 2 int_eps^{eps_0} v(t) dt/t.
Proof. For s, t in (0,1): e_t(g) <= E_t(u_s) = e_s(g) + (s^2/t^2 - 1)v(s). With t > s: e_s - e_t >= (1-s^2/t^2)v(s) >= 0, so e is nonincreasing; with t < s: 0 <= e_t - e_s <= (s^2/t^2-1)v(s), and v(s) <= e_s, so e is locally Lipschitz in (0,1). Where e is differentiable, t -> s from below and from above gives -e'(s) <= 2v(s)/s <= -e'(s). Integrate. QED
If dG is simply connected, (K3) and (8.5) give for every th > 0: (th log(1/eps))^{-1} int_{eps^{1+th}}^{eps} v(t)dt/t -> (pi/2)L_G(g). So liminf v <= (pi/2)L_G(g) <= limsup v: (pi/2)L_G(g) is the only possible limit of int_G V_eps(u_eps). (I do not prove that the limit exists.)

### 8.4 Where the constant C in (a) and (c) depends on G
Only near dG. The Whitney balls with d_j >= (4/5)eps^{1/2} have log(d_j/(2eps)) >= (1/3)log(1/eps) (eps small), so int_{d >= eps^{1/2}} V_eps(u_eps) <= 3C_0 33^3 e_eps(g)/log(1/eps): this part is <= C Lam(g) + o(1) with an ABSOLUTE C. Hence limsup Q_eps <= C_al [ Lam(g) + limsup int_{d < eps^{1/2}} e_eps(u_eps)/log(2+d/eps) dx ]. If (K1) can be sharpened to "the last integral tends to 0 for fixed g" (plausible, since g is fixed in H^{1/2}; I did not prove it), then C in (a) and (c) depends on al only.

## 9. Other dimensions (one paragraph; details in Appendix B)
The method works in R^N for every N >= 2 for (a) and (b), with C depending also on N, provided (K1) and (F1)-(F4) hold in R^N with Theta(x,r) = r^{2-N}E_eps(u;B_r(x)). The proofs of (I), of (F0) (BLIND Appendix A), of Lemma 5, of Proposition 1 and of Lemma 7 do not depend on N. (For N >= 5, where H^1 is not in L^4: all competitors and test functions used are bounded, so all energies are finite.) The only step that uses N = 3 is the lower bound of Lemma 6. For N = 2 it is trivial (int_{B_{2r}(y)} q >= c_q by Lemma 5, and k^{10} becomes k^2 in (5.2)). For N >= 4 a sphere that meets S need carry only eps^{N-3} of potential energy, and the dichotomy "the sphere meets / does not meet S" of BLIND Lemma 2 must be replaced by "the sphere carries much / little potential energy"; Appendix B does this and gives int_{B_{3r}(y)} q >= c'_q r^{N-2}(log(r/eps))^{-p}, p = p(N). A power of log(r/eps) is harmless in Proposition 2.

(End of part 2 of 3.)

TASK 2 (limit eps -> 0), FINAL REPORT, part 3 of 3 (Sections 10, 11 and Appendix B). The text is complete with this part.
====================
## 10. Hostile rereading

1. *Which o(1) depend on g?* Only two: R_beta(eps) and E_eps({d < A eps}); both tend to 0 by (K1) for fixed g, at a rate that depends on g, G and beta. All other relations (Propositions 1, 2, (7.1), (7.2), (8.1), (8.3), (8.5), pi L_G(g) <= int|Ju_eps|) hold for every eps in (0,1) and every g, with constants that do not depend on g or G. So (b) holds in the quantitative form Q_eps <= C Q'_eps + C R_beta(eps).
   The o(1) cannot be dropped (T2), and it is not uniform for g in bounded sets of H^{1/2} (heuristic example: g_s = exp(i A sin(x_1/s)) on a part of dG of area s, A small, cut off outside; ||g_s|| ~ 1. For eps = s/K' and s -> 0: int V ~ K'^{-2}, int|grad|u||^2 ~ K'^{-3}, so no fixed C works for large K').
2. *Where is minimality used?* (i) |u| <= 1 and the equation; (ii) (2.2), through (I); (iii) (2.4): inequality (4.5) of BLIND Lemma 2; (iv) Lemma 5: (3.1), a consequence of (2.2), excludes the solutions 0 and c e^{ik.x}; Lemma 8: it excludes real valued solutions; (v) (F0) in (a); (vi) (K1), (K3); (vii) (8.5). Lemma 9 is a statement about arbitrary maps u; minimality enters only through e_t(g). For solutions that are not minimizers (b) is false (T1).
3. *The layer {d < A eps}.* No structure of S is claimed there, and no boundary regularity of u is used. In Proposition 1 the test function u zeta/mu vanishes on dG because |g| = 1, so there is no boundary term. In Proposition 2 the layer is in G_1 or U_*, and its energy goes completely into R_beta(eps).
4. *Scales between eps and d(x).* If D(x) >= d(x)/16, the weight is l(d/(16eps)): remainder. If D(x) < d(x)/16, x belongs to a shell U_k with 8 r_k <= d(x), and all balls used (radius <= 4r_k, centres y_i with d(y_i) > 7r_k) are in G. The loss at scale 2^k eps is k^{10}, a power of the log of the RATIO of scales, not of log(1/eps) or log(d/eps); it is beaten by lambda^beta ~ (k 2^{-k})^beta for every beta > 0.
5. *Small and large al.* C(beta,al') contains sum_k k^{10}(2(1+k)2^{-k})^beta, finite for every beta = 2al > 0; it blows up as al -> 0, as it must (T3). Large al' enters only through c_{al'} > 0 in Lemma 5 (compactness, not explicit).
6. *Which hypothesis for which part?* (b), (7.2), (8.1): not (F0), not (K3); (K1) only for R_beta -> 0. (8.3), (8.5): none of (F0), (K1), (K3). (a): (F0), (K1). (c): the lower bounds use only the independence of T(g) of the extension and (7.2); the upper bounds use (a) and (K3). (d): (c) and (K3). Simple connectedness of dG enters only through (K3).
7. *Is lambda admissible as a weight?* It is Lipschitz and bounded below for fixed eps; its lower bound (~ eps) is never used quantitatively.
8. *S empty, or S accumulating at dG.* If S is empty, D = infinity, G = G_1 and all four quantities are <= C R_beta(eps). If S accumulates at dG, only points of S with d > 7r_k are used at scale r_k.
9. *(d), strong convergence.* The L^2 part of |u_eps| -> 1 is automatic (int(1-|u_eps|)^2 <= 4eps^2e_eps(g)); the statement is int|grad|u_eps||^2 -> 0.
10. *Numerical check of the algebra* (radial vortex f(r)e^{i theta} in the unit disc, finite differences, eps from 0.02 to 0.2): (4.3) with mu = 1 at eps = 0.02: left 3.83600, right 3.83595; (8.5) between 0.02 and 0.2: left 7.1856, right 7.1855; at eps = 0.02 int V = 1.5704 (pi/2 = 1.5708), int|Ju| = 3.1416, int|grad|u||^2 = 1.754.

## 11. Verdicts
(a) RECONSTRUCTED (given (K1); (F0) from BLIND Appendix A or as given). (b) RECONSTRUCTED (given (K1)). (c) RECONSTRUCTED (given (K1), (K3)). (d) RECONSTRUCTED (given (K1), (K3)).
Additions, not requested: (b) also with int_G|Ju_eps| as a fourth quantity, for every G (8.1); all four quantities are bounded below by c Lam(g), and (d) without the condition L_G(g) = 0 holds for every G, without (K3), even along one sequence eps_n (8.2); an exact identity for int V (8.3); (a), (b) in R^N, N >= 2 (Section 9, Appendix B), given (K1), (F1)-(F4) in R^N.
Not proved (and not needed): that int V has a limit (8.3); that the constants in (a), (c) can be chosen independent of G (8.4). The examples (T2), (T4), (T5) and the example in Section 10, item 1, are heuristic; no proof uses them. Checked by my own two complete readings only.

## Appendix B. Lemma 6 in R^N, N >= 3

Constants may depend on N; Theta(y,r) = r^{2-N}E_eps(u;B_r(y)); s_0 is small depending on N ((F2) is not used here). (P5) in R^N: int_{B_1}|grad F|^2 <= (N-1)^{-1} int_{S^{N-1}}|grad_T f|^2 for the harmonic extension F of f, since k <= k(k+N-2)/(N-1).

Lemma 6_N. There are p = p(N), K_N and c'_q > 0 (depending on N, and on al for q_al) such that: if u is a minimizer in G, y in S, r >= K_N eps, B_{8r}(y) in G, then int_{B_{3r}(y)} q dx >= c'_q r^{N-2} (log(r/eps))^{-p}.

Step 1 (competitor on spheres with little potential energy). Let y = 0, rho <= r, e = eps/rho <= 1/4, g = u(rho .) on S^{N-1},
   W = int_{S^{N-1}} (1-|g|^2)^2/(4e^2),   F = int_{S^{N-1}} |grad_T g|^2/2 + W.
Claim: for th in (0,1),
   (B.1)   Theta(0,rho) <= (1+th)(1+2s_0)^2 (N-1)^{-1} F + C_th ( e F + log(1/e) W ).
Proof. Let a = 1+2s_0 and f : [0,1] -> [0,1] smooth, concave, f(t) = a t for t <= 1/2, f = 1 on [1-s_0,1] (possible as a(1-s_0) > 1). Then t <= f(t) <= a t, 0 <= f' <= a. Put h_0 = f(|g|)g/|g|, m = |g|/f(|g|) (= 1/a where |g| <= 1/2). h_0, m are smooth, g = m h_0, |g| <= m <= 1, |grad_T h_0| <= a|grad_T g|, |grad_T m| <= C|grad_T g|. Let Sg = {|g| < 1-s_0}; W >= s_0^2|Sg|/(4e^2), so |Sg| <= C e^2 W.
 j = h_0 ^ dh_0 is a smooth 1-form on S^{N-1}, |j| <= |grad_T h_0|; dj = 2 dh_0^1 ^ dh_0^2 vanishes where |h_0| = 1, i.e. off Sg, and |dj| <= C e^{-2} by (F4). So ||dj||_{L^1} <= C W. Hodge decomposition (N-1 >= 2, H^1(S^{N-1}) = 0): j = d psi + b, psi a smooth function, b = d* Delta^{-1} dj, ||d psi||_{L^2} <= ||j||_{L^2}. The kernel of d* Delta^{-1} on exact 2-forms is O(dist^{2-N}) on the (N-1)-dimensional sphere, so ||b||_{L^1} <= C||dj||_{L^1} <= C W.
 h = h_0 e^{-i psi}. Off Sg: dh_0 = i h_0 j, so dh = i h b. On Sg: |dh| <= |dh_0|+|d psi| <= |dh_0|+|j|+|b| <= C/e+|b|. So int|grad_T h| <= C W + C e^{-1}|Sg| <= C W. Also int|grad_T h|^2 <= C F, and int (1-|h|^2)^2/(4e^2) <= |Sg|/(4e^2) <= C W.
 The proof of BLIND Lemma 3 (heat semigroup on S^{N-1}; in the layer keep the term e int|grad_T h|^2 instead of using a bound for |grad_T h|) gives v_h in H^1(B_1;R^2), |v_h| <= 1, v_h = h on S^{N-1}, E_e(v_h;B_1) <= C( log(1/e) int|grad_T h| + e int|grad_T h|^2 + e W ) <= C( log(1/e)W + eF ).
 Let Psi be the harmonic extension of psi, eta(x) = 1-(1-m(x/|x|))(1-(1-|x|)/e)_+, v = eta v_h e^{i Psi}. On S^{N-1}: v = m h e^{i psi} = g. |grad v|^2 <= (1+th)|grad Psi|^2 + C_th(|grad v_h|^2+|grad eta|^2), (1-|v|^2)^2 <= 2(1-eta^2)^2+2(1-|v_h|^2)^2. By (P5), (1/2)int|grad Psi|^2 <= (N-1)^{-1}(1/2)int|j|^2 <= (N-1)^{-1}a^2F. The terms with eta cost <= C e F, because 0 <= 1-m <= 1-|g| (as in BLIND 4.4). MINIMALITY of u in B_rho gives (B.1).

Step 2 (V). Fix th, s_0 and tau > 0, depending on N, with (1+th)(1+2s_0)^2/(N-1) <= (1-2tau)/(N-3/2). Let M = log(r/eps), W(rho) = rho^{3-N}int_{dB_rho}V dsigma, E(rho) = E_eps(u;B_rho), Theta(rho) = Theta(0,rho). For rho >= C eps the term C_th e F is absorbed (tau), and F <= rho^{3-N}E'(rho): Theta(rho) <= (1-tau)(N-3/2)^{-1}rho^{3-N}E'(rho) + C_7 M W(rho). Call rho *bad* if W(rho) > dl := tau c_1/(C_7 M), where Theta(rho) >= c_1 for rho >= eps (BLIND (4.3)). If rho is not bad, C_7MW(rho) <= tau Theta(rho), so rho E'/E >= N-3/2 and (log Theta)' >= 1/(2 rho). Always (log Theta)' >= 0, and c_1 <= Theta <= C_4M^2 by (2.2). As in BLIND 4.4, Step 3, with rho_0 = r(C_6M^2)^{-4} >= C eps (r/eps >= K_N): the bad radii in (rho_0,r) satisfy int_bad drho/rho >= 2. So
   int_{B_r(y)} V >= int_{bad,(rho_0,r)} dl rho^{N-3} drho >= 2 dl rho_0^{N-2} >= c r^{N-2} M^{-p_1},   p_1 = 8(N-2)+1.
Step 3 (the other densities). Let s = eps M^{p_1+2} (<= r/4, >= 2K eps if K_N is large). If x in B_r(y), D(x) >= s: |u| > 1-s_0 in B_s(x), zeta <= kap := C(eps/s)^2(1+log(s/eps))^2 <= 1/2 in B_{s/2}(x) by (2.3); testing the zeta-equation with zeta chi^2 as in BLIND A.4: int_{B_{s/4}(x)}V <= C(kap+(eps/s)^2)E_eps(u;B_{s/2}(x)). Cover with bounded overlap and use (2.2): int_{B_r(y), D >= s}V <= C kap E_eps(u;B_{2r}(y)) <= C r^{N-2} M^2 M^{-2p_1-4}(1+log M)^2 <= (1/2)int_{B_r(y)}V for r/eps >= K_N. So int_{B_r(y), D < s}V >= (c/2) r^{N-2}M^{-p_1}. Let z_1..z_n be a maximal s-separated subset of S n B_{2r}(y). The balls B_{2s}(z_i) cover B_r(y) n {D < s}, and int_{B_{2s}(z_i)}V <= C s^{N-2}(1+log M)^2 by (2.2). So n >= c (r/s)^{N-2}M^{-p_1}(1+log M)^{-2}. The balls B_{K eps}(z_i) are disjoint and lie in B_{3r}(y); by Lemma 5 (in R^N: int_{B_{K eps}(z)}q >= c_q eps^{N-2})
   int_{B_{3r}(y)} q >= n c_q eps^{N-2} >= c'_q r^{N-2}M^{-p},   p = p_1+(p_1+2)(N-2)+1.   QED
In Proposition 2 use this with r = r_k/6 (B_{3r}(y_i) = B_{r_k/2}(y_i) are disjoint, B_{8r}(y_i) is in G since d(y_i) > 7r_k): n r_k^{N-2} <= C k^p int_G q and E_eps(B_{2r_k}(y_i)) <= C r_k^{N-2}k^2, so (5.2) holds with k^{p+2} instead of k^{10}, and the sum over k still converges.

(End of part 3 of 3; end of the text.)
