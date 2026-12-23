<!-- Blind reconstruction: P181, Theorem B (weighted energy up to the boundary), second reconstruction.
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-9b260025-bbf6-55e9-8f9a-a4518b9bd252) that saw only the statement and one sentence of hint, not our proof; last part sent 18:35 UTC, 22 December 2026;
2 part(s), joined here without changes by the coordinator. No human has checked this text. -->

VERDICT (blind proof of Theorem B): RECONSTRUCTED. The statement is true as stated, for every smooth bounded domain; the proof is complete, nothing is missing. Leading constant pi/4 = 0.785 (0.8505 with all factors) < 1. The stress-energy tensor turns out not to be needed.
Rules kept: repository not opened, no git, no web search, no other agents.
Complete text of BLIND.md in 2 messages. PART 1 of 2 = Sections 0-5. Part 2 (Sections 6-11: slice inequality, conclusion, referee pass, numerics, a remark on the constant of the literal Pi_a) follows at once.

=====================================================

# BLIND proof of Theorem B

Started: Tue Dec 22 2026, 17:57 UTC. (Log at the end.)

## 0. Statement (word for word)

SETTING. G is a bounded domain in R^3 with smooth boundary, d(x) = dist(x,dG). g: dG -> S^1 (the unit circle in R^2 = C) is in H^{1/2}(dG;S^1). w = harmonic extension of g to G (both components), ||g||^2 := int_G |grad w|^2 (equivalent to the squared H^{1/2} seminorm). For 0 < eps < 1 and u in H^1(G;R^2)
   e_eps(u) = |grad u|^2/2 + (1-|u|^2)^2/(4 eps^2),   E_eps(u;A) = int_A e_eps(u) dx.
u_eps is ANY minimizer of E_eps(.;G) among all u in H^1(G;R^2) with trace g on dG.

THEOREM B. There is a constant C_G that depends only on G such that for all g in H^{1/2}(dG;S^1), all eps in (0,1) and all minimizers u_eps
   int_G e_eps(u_eps) / log(2 + d(x)/eps) dx <= C_G (1 + ||g||^2).

BACKGROUND (you may use it without proof). |u_eps| <= 1; u_eps is smooth in G and solves -Delta u = eps^{-2} u (1-|u|^2); |grad u_eps| <= C/eps at distance >= eps from dG. The bound E_eps(u_eps;G) <= C_G (1+||g||^2)(1+log(1/eps)) is known and has the right order for data with point singularities of non-zero degree (for example x'/|x'| on the unit sphere). For general g in H^{1/2} the weight in Theorem B is the point: the energy in the layer {d < h} should be at most of the order log(h/eps), in the averaged sense of the theorem, also when g has infinitely many singularities.

HINT (one sentence): on each surface {d = h} the stress-energy tensor makes the normal and the tangential half of the energy equal up to O(E_eps(u_eps;G)), so compare u in {d < h} with Pi_a(1 + (z/h)(U(y,h)-1)) v_0, where v_0 is an averaged projection of w, U = u conj(v_0), and Pi_a is a projection onto the circle averaged over a with a density adapted to the angle of U, integrate in h with Hardy's inequality, and check that the sum of the two leading constants is less than 1.

## 1. Verdict in short

RECONSTRUCTED. The statement is true for every smooth bounded domain; complete proof in Sections 3-7. The route is that of the hint with two changes: (i) the projection Pi_a is replaced by an explicit map with one vortex whose core has the right anisotropy; (ii) with the density p(alpha) = sin(alpha/2)/4 for the angle alpha of the vortex, the tangential and the normal energy enter with the SAME leading constant pi/4 < 1. Therefore the stress-energy tensor is not needed at all. Of the background only |u_eps| <= 1 and the smoothness of u_eps in G are used.

## 2. Could the statement be false?

Put l(h) = log(2+h/eps), M = 1+||g||^2, F(h) = E_eps(u_eps;{d<h}).
(a) Small dipoles. N dipoles of size rho in g give ||g||^2 ~ N rho, energy ~ N rho log(rho/eps) at heights <~ rho, weighted energy ~ N rho. Summation over many scales is harmless. No counterexample.
(b) Vortex lines along the boundary (heuristics). A line at height h costs about pi log(h/eps) per unit length, so the left side of the theorem sees the length. The total bound F <= C M log(1/eps) alone would allow lines of total length ~ M log(1/eps) at height K eps; then the left side would be ~ M log(1/eps), and the theorem would be false. This is the real danger. It is excluded by a growth estimate: comparison gives, in an averaged sense, F(h) <= kappa h log(h/eps) F'(h) + (good terms), i.e. F grows at least like log(h/eps)^{1/kappa}. If kappa < 1 this is incompatible with much energy at small heights, since F(h_0) <= C M log(1/eps). So everything depends on kappa < 1. We get kappa = pi/4 + small. Hence the statement is true.

## 3. Conventions

eta := 1/100 (fixed). C = constants that depend only on G; C_eta = numerical constants (they depend only on eta). Both may change from line to line. W(f) = (1-|f|^2)^2/(4 eps^2). R^2 = C, conj = complex conjugation.

Boundary layer. nu = inner unit normal, X(y,z) = y + z nu(y). Fix h_0 = h_0(G) in (0,1) such that X is a diffeomorphism from dG x [0,h_0] onto {x in closure(G): d(x) <= h_0}, d(X(y,z)) = z, and (3.1) holds. For f on the layer write f(y,z) for f(X(y,z)); grad_y = gradient on the surface dG, sigma = surface measure of dG,
   |Df|^2 = |grad_y f|^2 + |d_z f|^2,  e~(f) = |Df|^2/2 + W(f),  E~(f;h) = int_0^h int_{dG} e~(f)(y,z) dsigma(y) dz.
dX maps xi in T_y dG to (1 - z B_y) xi (B_y = shape operator) and d_z to nu(y), which is orthogonal to it. So |grad f|^2 = |d_z f|^2 + |(1-zB_y)^{-1} grad_y f|^2 and dx = det(1-zB_y) dsigma dz. If h_0 is small, then 1/1.01 <= det(1-zB_y) <= 1.01, and for all f and all 0 < h <= h_0
   (3.1)  E~(f;h)/1.01 <= E_eps(f;{d<h}) <= 1.01 E~(f;h),
and the same holds for integrals with an additional weight that depends on d only.

Traces. If f in H^1(G), then for sigma-a.e. y the function z -> f(y,z) is absolutely continuous on [0,h_0] with derivative in L^2, and f(y,0) is the trace of f.

(H) Hardy. Let Omega > 0 be bounded, non-increasing and Lipschitz on (0,h_0], phi in H^1(0,h_0), phi(0) = 0. Then int_0^{h_0} Omega phi^2/h^2 dh <= 4 int_0^{h_0} Omega phi'^2 dh.
Proof. phi(h)^2 <= h int_0^h phi'^2, so phi(h)^2/h -> 0 as h -> 0. For 0 < b < h_0 integration by parts gives int_b^{h_0} Omega phi^2/h^2 = [-Omega phi^2/h]_b^{h_0} + int_b^{h_0} (2 Omega phi phi' + Omega' phi^2)/h <= Omega(b) phi(b)^2/b + 2 int_b^{h_0} Omega |phi phi'|/h, because Omega' <= 0. Cauchy-Schwarz and b -> 0. []

## 4. Step 1: the map v_0 (averaged projection of w)

LEMMA 1. There is v_0: G -> {|xi| <= 1}, locally Lipschitz in G, v_0 in H^1(G), with trace g, and
   int_G e_eps(v_0)/l(d) dx <= C M.
Consequently E_eps(u_eps;G) <= E_eps(v_0;G) <= C M log(2 + diam(G)/eps).

Proof. |w| <= 1 (maximum principle) and w is smooth in G. For |a| < 1/4 and xi != a let Pi_a(xi) be the point where the ray from a through xi meets the unit circle. Pi_a(xi) = P_a((xi-a)/|xi-a|) with P_a(e) = a + (-a.e + ((a.e)^2+1-|a|^2)^{1/2}) e. So Pi_a is smooth off a, |grad Pi_a(xi)| <= C/|xi-a| with a numerical C, and Pi_a(xi) = xi if |xi| = 1. Let
   delta_1(x) = (1/4) min(1, eps/d(x)),   v_a(x) = min(1, |w(x)-a|/delta_1(x)) Pi_a(w(x))   (v_a = 0 where w = a).
delta_1 is Lipschitz and |grad delta_1| <= delta_1/d a.e. The map (xi,s) -> min(1,|xi-a|/s) Pi_a(xi) is locally Lipschitz on R^2 x (0,infinity); so v_a is locally Lipschitz in G, |v_a| <= 1. By Fubini the set {|w-a| = delta_1} u {w = a} is a null set for a.e. a; for these a the chain rule holds a.e. in G.
 * Where |w(x)| >= 1/2: |w-a| > 1/4 >= delta_1, so v_a = Pi_a(w) near x, |grad v_a| <= C|grad w|, W(v_a) = 0.
 * Where |w(x)| < 1/2 and |w-a| > delta_1: |grad v_a| <= C|grad w|/|w-a|, W(v_a) = 0.
 * Where |w(x)| < 1/2 and |w-a| < delta_1: |grad v_a| <= C|grad w|/delta_1 + |grad delta_1|/delta_1 <= C|grad w|/delta_1 + 1/d, and W(v_a) <= 1/(4 eps^2). In the a-plane this is a set of area <= pi delta_1^2.
Integration over a gives, if |w(x)| < 1/2,
   int_{|a|<1/4} e_eps(v_a)(x) da <= C|grad w|^2 (1+log(1/delta_1)) + C/d^2 + C delta_1^2/eps^2 <= C l(d)|grad w|^2 + C/d^2,
since delta_1 <= eps/(4d) and log(1/delta_1) = log 4 + max(0,log(d/eps)) <= 3 l(d). If |w(x)| >= 1/2, the integral is <= C|grad w|^2. As l >= log 2,
   int_{|a|<1/4} int_G e_eps(v_a)/l(d) dx da <= C int_G |grad w|^2 + C int_{|w|<1/2} d^{-2} dx.
The part of the last integral over {d >= h_0} is <= |G|/h_0^2. In the layer, |w(y,z)| < 1/2 implies |w(y,z)-g(y)| > 1/2; so by (H) with Omega = 1 the other part is <= 1.01*4 int_{dG} int_0^{h_0} |w(y,z)-g(y)|^2/z^2 dz dsigma <= C int |d_z w|^2 <= C||g||^2. Hence the double integral is <= C M, and we can choose a (outside the null set above) with int_G e_eps(v_a)/l(d) <= C M. Put v_0 = v_a. Since l(d) is bounded on G, v_0 in H^1(G). Trace: for a.e. y, w(y,z) -> g(y) as z -> 0, and |g(y)-a| > 3/4 >= delta_1, so v_0(y,z) = Pi_a(w(y,z)) for small z, which tends to Pi_a(g(y)) = g(y). The consequence follows from minimality and l(d) <= log(2+diam(G)/eps). []

## 5. Step 2: a map with one vortex, averaged over the angle of the vortex

Notation. c_* = sin(eta/2), r_0 = c_*/4. For alpha in [eta, 2pi-eta] let c = c(alpha) = sin(alpha/2) in [c_*,1]. For theta in R/2piZ let s in [-pi,pi) be the representative of theta-alpha. For t in [0,1] let tau = c(alpha)(t-1/2), rho = (s^2+tau^2)^{1/2}, m(t) = min(1,4t,4(1-t)), chi(q) = min(1,max(0,2-q/r_0)). For s != 0 put
   beta = 1/2 + (1/pi) arctan( tau/(|s| m(t)) )   (beta = 0 for t = 0, beta = 1 for t = 1),
   psi_alpha(theta,t) = t(alpha-pi+s) - sgn(s) pi [ (1-chi(|s|)) t + chi(|s|) beta ],
   S_alpha(theta,t) = min(1, rho/delta) exp(i psi_alpha(theta,t)),   0 < delta <= r_0,
extended by continuity to s = 0, see (ii), with S_alpha = 0 at the vortex (theta,t) = (alpha,1/2).
Density: p(alpha) = sin(alpha/2)/(4 cos(eta/2)) on [eta,2pi-eta], int p = 1.

Properties.
(i) S_alpha(theta,0) = 1 and S_alpha(theta,1) = e^{i theta}: for t = 0, psi = 0; for t = 1, psi = alpha-pi+s-sgn(s)pi = theta mod 2pi; and rho >= c/2 > delta for t = 0,1.
(ii) exp(i psi) is continuous on (circle x [0,1]) \ {(alpha,1/2)}: the limits of psi for s -> 0+ and s -> 0- are t(alpha-pi) - pi 1_{t>1/2} and t(alpha-pi) + pi 1_{t>1/2} (t != 1/2); for s -> pi and s = -pi both values are t(alpha-pi), since chi = 0 there.
(iii) In the rectangle Q = {|s| <= r_0, |t-1/2| <= 1/4} we have chi = m = 1, and for both signs of s the definition gives
   S_alpha = -(tau + i s) e^{i t(alpha-pi+s)} / max(rho,delta),   d_theta psi = t + tau/rho^2,   d_t psi = (alpha-pi+s) - c s/rho^2.
Moreover {rho < delta} is contained in Q, because |t-1/2| = |tau|/c < r_0/c_* = 1/4 there.
(iv) Outside Q: |d_theta psi| + |d_t psi| <= C_eta. For |s| >= 2r_0 see (v). Let |s| < 2r_0. If |t-1/2| > 1/4, then |tau| >= c/4 and pi beta = pi 1_{t>1/2} - arctan(|s| m/tau), so |d_s (pi beta)| <= 1/|tau| <= 4/c and |d_t (pi beta)| <= 4|s|/|tau| + c|s|/tau^2 <= 32|s|/c. If |t-1/2| <= 1/4 and r_0 < |s| < 2r_0, the derivatives of pi beta are <= 1/rho <= 1/r_0. And |chi'| <= 1/r_0.
(v) If |s| >= 2r_0, then psi = t theta^, where theta^ in (alpha-2pi, alpha) is the representative of theta in this interval. Since |theta^| <= 2pi-eta and sin(x)/x is decreasing on (0,pi), |e^{i theta}-1| = 2 sin(|theta^|/2) >= (c_*/pi)|theta^|.
(vi) S_alpha is Lipschitz (constant depending on delta), |S_alpha| <= 1; and on {rho < delta}: |d_theta S| + |d_t S| <= C/delta.

LEMMA 2. For 0 < delta <= r_0 and all theta (integrals over alpha in [eta,2pi-eta], t in [0,1])
   Q_theta := int p int |d_theta S_alpha|^2 dt dalpha <= (1+eta) (pi/(4 cos(eta/2))) log(1/delta) + C_eta,
   Q_t := int p int |d_t S_alpha|^2 dt dalpha <= [ (1+eta)^2 (pi/(16 cos(eta/2))) log(1/delta) + C_eta ] |e^{i theta}-1|^2,
   Q_W := int p int (1-|S_alpha|)^2 dt dalpha <= C_eta delta^2 |e^{i theta}-1|^2.

Proof. If |s| < 2r_0 for some alpha in [eta,2pi-eta], then |e^{i theta}-1| = 2|sin((alpha+s)/2)| >= 2c_* - 2r_0 >= c_*. So if |e^{i theta}-1| < c_*, we are in case (v) for all alpha: |S| = 1, |d_theta S| = t <= 1, |d_t S| = |theta^| <= (pi/c_*)|e^{i theta}-1|, and the lemma is trivial.
Let |e^{i theta}-1| >= c_*. Then a bound by C_eta is also a bound by C_eta|e^{i theta}-1|^2. The set outside Q contributes at most C_eta to Q_theta and Q_t, by (iv), (v). For fixed theta we use in Q the variables (s,tau) instead of (alpha,t): alpha = theta-s, t = 1/2+tau/c(alpha), dalpha dt = ds dtau/c(alpha). The point is that
   p(alpha)/c(alpha) = 1/(4 cos(eta/2)) is CONSTANT.
Core {rho < delta}: contribution <= (C/delta^2) (area pi delta^2) <= C to Q_theta, Q_t, and <= C delta^2 to Q_W. For rho >= delta, |S| = 1.
Q and rho >= delta: |d_theta psi|^2 <= (1+eta) tau^2/rho^4 + C_eta, and Q is contained in {rho <= 1}, so
   int int p tau^2/rho^4 dalpha dt <= (1/(4cos(eta/2))) int_{delta<rho<1} tau^2/rho^4 ds dtau = (pi/(4cos(eta/2))) log(1/delta).
|d_t psi|^2 <= (1+eta) c^2 s^2/rho^4 + C_eta, and c(alpha) <= |sin(theta/2)| + |s|/2, so c^2 <= (1+eta) |e^{i theta}-1|^2/4 + C_eta s^2; hence
   int int p c^2 s^2/rho^4 dalpha dt <= (1/(4cos(eta/2))) [ (1+eta)(|e^{i theta}-1|^2/4) pi log(1/delta) + C_eta ]. []

(END OF PART 1)

BLIND proof of Theorem B, PART 2 of 2 = Sections 6-11 of BLIND.md. VERDICT: RECONSTRUCTED (statement true as stated, complete proof, nothing missing).
Notation from part 1: l(h) = log(2+h/eps), M = 1+||g||^2, W(f) = (1-|f|^2)^2/(4 eps^2), eta = 1/100, r_0 = sin(eta/2)/4, |Df|^2 = |grad_y f|^2+|d_z f|^2, e~ and E~ = energy in the product coordinates (y,z) of the boundary layer, C depends only on G, C_eta numerical.

=====================================================

## 6. Step 3: the slice inequality

u = u_eps, v_0 from Lemma 1, U = u conj(v_0) (|U| <= 1), F~(h) = E~(u;h), H~(h) = E~(v_0;h).

PROPOSITION 3. Let kappa_1 = (pi/4)(1+eta)^5 (1.01)^2/cos(eta/2) (= 0.8421). For a.e. h in (eps/r_0, h_0)
   F~(h) <= (kappa_1/2) h log(h/eps) int_{dG} ( |grad_y U|^2 + |U-1|^2/(4h^2) ) dsigma
            + C_eta h int_{dG} ( |grad_y U|^2 + |U-1|^2/h^2 + e~(u) + e~(v_0) ) dsigma + C_eta H~(h),
all integrands taken at (y,h).

Proof. Fix h such that v_0 is differentiable at (y,h) for a.e. y (a.e. h has this property). Let delta = eps/h < r_0. For U = r e^{i theta}, 0 <= r <= 1, 0 <= t <= 1 let
   A_alpha(U,t) = r S_alpha(theta,t) + (1-r)(1-t).
This is Lipschitz on (closed disc) x [0,1], |A_alpha| <= 1, A_alpha(U,0) = 1, A_alpha(U,1) = U. For 0 <= z <= h define
   A(y,z) = A_alpha(U(y,h), z/h),   R(y,z) = (z/h)(1-|v_0(y,h)|^2) u(y,h),   V = A v_0 + R.

(a) V is admissible. u(.,h) and v_0(.,h) are Lipschitz on dG; so A and R are Lipschitz, and V in H^1({d<h}). For z = 0: A = 1, R = 0, so V has trace g. For z = h: V = U v_0 + (1-|v_0|^2)u = |v_0|^2 u + (1-|v_0|^2) u = u. Hence V, continued by u to {d >= h}, is in H^1(G) with trace g; minimality of u gives E_eps(u;{d<h}) <= E_eps(V;{d<h}), and by (3.1) F~(h) <= (1.01)^2 E~(V;h).

(b) From V to A. Since |A|,|v_0| <= 1: |DV|^2 <= (1+eta)|D(A v_0)|^2 + C_eta|DR|^2 <= (1+eta)^2 |DA|^2 + C_eta(|Dv_0|^2 + |DR|^2). Moreover 1-|A v_0|^2 <= (1-|A|^2)+(1-|v_0|^2) and | |V|^2-|A v_0|^2 | <= |R|(2+|R|) <= 3|R|, so W(V) <= C_eta ( W(A) + W(v_0) + |R|^2/eps^2 ). With |R| <= 1-|v_0(y,h)|^2 and eps < h: int_0^h (|DR|^2 + |R|^2/eps^2) dz <= C_eta h ( e~(u) + e~(v_0) )(y,h) [|R|^2/eps^2 <= 4W(v_0)(y,h), |d_z R| <= |R|/z <= (1-|v_0|^2)/eps, |grad_y R| <= 2|grad_y v_0| + |grad_y u|]. So
   E~(V;h) <= (1+eta)^2 int_0^h int |DA|^2/2 + C_eta int_0^h int W(A) + C_eta h int (e~(u)+e~(v_0))(y,h) dsigma + C_eta H~(h).

(c) Energy of A. Write U(y,h) = r e^{i theta} (theta = 0 where U = 0), t = z/h. Where r > 0, grad_y A = (S-(1-t)) grad_y r + r d_theta S grad_y theta and |grad_y U|^2 = |grad_y r|^2 + r^2 |grad_y theta|^2. As |S-(1-t)| <= 2,
   |grad_y A|^2 <= ( (1+eta)|d_theta S|^2 + C_eta ) |grad_y U|^2,   |d_z A|^2 <= h^{-2} ( (1+eta) r^2 |d_t S|^2 + C_eta (1-r)^2 ).
(On {U(.,h) = 0}: grad_y U = 0 a.e. there, so grad_y A = 0 a.e. there. The chain rule for S holds a.e.: S_alpha is C^1 off finitely many curves {t = const}, {rho = delta}, {s = const}; the preimages of the first two under (y,z) -> (theta(y),z/h) are null sets, the preimage of the third is a null set for all but countably many alpha.)
Also 1-|A| <= r(1-|S|) + 2(1-r), so W(A) <= (1-|A|)^2/eps^2 <= 2(1-|S|)^2/eps^2 + 8(1-r)^2/eps^2 <= 2(1-|S|)^2/eps^2 + 32 W(U(y,h)), and W(U) <= 2W(u)+2W(v_0) because 1-|u|^2|v_0|^2 <= (1-|u|^2)+(1-|v_0|^2).

(d) Average over alpha with density p. By |U-1|^2 = (1-r)^2 + r|e^{i theta}-1|^2 we have
   r^2 |e^{i theta}-1|^2 <= |U-1|^2,  (1-r)^2 <= |U-1|^2,  |e^{i theta}-1|^2 <= 16|U-1|^2.
Lemma 2 with delta = eps/h and int_0^h dz = h int_0^1 dt give
   int p [ int_0^h int |DA|^2/2 dsigma dz ] dalpha
     <= (h/2) int ((1+eta)Q_theta + C_eta)|grad_y U|^2 + (1/(2h)) int ((1+eta) r^2 Q_t + C_eta(1-r)^2)
     <= (pi/8) ((1+eta)^3/cos(eta/2)) h log(h/eps) int ( |grad_y U|^2 + |U-1|^2/(4h^2) ) + C_eta h int ( |grad_y U|^2 + |U-1|^2/h^2 )
[normal part: (1/(2h)) (pi/16) = (pi/8) h/(4h^2)], and
   int p [ int_0^h int W(A) ] dalpha <= (2h/eps^2) int Q_W + 64 h int (W(u)+W(v_0)) <= C_eta h int ( |U-1|^2/h^2 + W(u) + W(v_0) ),
because (h/eps^2) delta^2 = 1/h. The left side F~(h) in (a) does not depend on alpha. Averaging (a) with (b), (c), (d) proves the proposition. []

## 7. Step 4: integration in h, Hardy, conclusion

Let K >= 1/r_0 be a numerical constant, to be chosen below.

Case K eps >= h_0. Then eps >= h_0/K, and by Lemma 1 the left side of the theorem is <= E_eps(u;G)/log 2 <= C M log(2+K diam(G)/h_0) <= C M.

Case K eps < h_0. Let Omega(h) = 1/l(max(h,K eps)) for 0 < h <= h_0. Omega is non-increasing, Lipschitz, CONSTANT on (0,K eps], and
   (7.1)  (log 2/log(2+K)) /l(h) <= Omega(h) <= 1/l(h).
For h > K eps let omega = -Omega' = 1/((h+2eps) l(h)^2). Then
   (7.2)  h omega log(h/eps) <= Omega,   h omega <= Omega/log(2+K).
Let I = int_0^{h_0} Omega F~' dh and J = int_0^{h_0} Omega H~' dh. Both are finite, F~'(h) = int_{dG} e~(u)(y,h) dsigma, and J <= 1.01 int_G e_eps(v_0)/l(d) dx <= C M by (7.1) and Lemma 1. Integration by parts, with F~(0) = 0 and Omega constant on (0,K eps]:
   int_{K eps}^{h_0} omega F~ dh = I - Omega(h_0)F~(h_0),    int_{K eps}^{h_0} omega H~ dh <= J.
Multiply Proposition 3 by omega(h), integrate over (K eps,h_0), use (7.2):
   I - Omega(h_0)F~(h_0) <= (kappa_1/2) int_{K eps}^{h_0} Omega int_{dG} ( |grad_y U|^2 + |U-1|^2/(4h^2) ) dsigma dh
        + (C_eta/log(2+K)) int_{K eps}^{h_0} Omega int_{dG} ( |grad_y U|^2 + |U-1|^2/h^2 + e~(u) + e~(v_0) ) dsigma dh + C_eta J.
Hardy. For a.e. y the function phi(h) = |U(y,h)-1| is in H^1(0,h_0), phi(0) = |g conj(g) - 1| = 0, |phi'| <= |d_z U|. By (H), int_0^{h_0} Omega int |U-1|^2/(4h^2) <= int_0^{h_0} Omega int |d_z U|^2. Since |DU|^2 <= (1+eta)|Du|^2 + C_eta|Dv_0|^2,
   int_0^{h_0} Omega int ( |grad_y U|^2 + |U-1|^2/(4h^2) ) dsigma dh <= int_0^{h_0} Omega int |DU|^2 dsigma dh <= 2(1+eta) I + C_eta J.
Therefore
   I <= [ (1+eta) kappa_1 + C_eta/log(2+K) ] I + C_eta J + Omega(h_0) F~(h_0).
Here (1+eta)kappa_1 = (pi/4)(1.01)^8/cos(0.005) = 0.8505 < 0.86. Choose the numerical constant K so large that C_eta/log(2+K) <= 0.04. As I is finite, I <= 10 (C_eta J + Omega(h_0)F~(h_0)). By Lemma 1
   Omega(h_0)F~(h_0) <= C M log(2+diam(G)/eps)/log(2+h_0/eps) <= C M (1 + log(diam(G)/h_0)/log 2) <= C M   for all eps in (0,1).
So I <= C M. Finally, by (3.1), (7.1) and Lemma 1,
   int_{d<h_0} e_eps(u)/l(d) dx <= 1.01 int_0^{h_0} F~'/l dh <= C I <= C M,   int_{d>=h_0} e_eps(u)/l(d) dx <= E_eps(u;G)/l(h_0) <= C M.
This proves Theorem B. []

COROLLARY. E_eps(u_eps;{d<h}) <= C_G (1+||g||^2) log(2+h/eps) for all h > 0 (l is increasing).

## 8. Referee pass (points that I attacked)

1. Constants. eta = 1/100 is a number; r_0, C_eta, K are numbers; h_0 depends on the curvature and the collar width of dG; the C of Lemma 1 depends on G only through |G|/h_0^2 and numbers. Nothing depends on eps, g, u.
2. g only in H^{1/2}. g enters only through w in H^1(G), |g| = 1 a.e. and limits along normals. The slice inequality is never used for h <= K eps: there Omega is constant, omega = 0. So no slice energy near the boundary has to be finite or small. The boundary layer {d < K eps} is nevertheless included in I with the weight 1/log(2+K), which is comparable with 1/l.
3. Hardy starts at h = 0 and needs a non-increasing weight; Omega is non-increasing on all of (0,h_0]. Boundary term at h_0 has the good sign.
4. Absorption is legitimate: I <= F~(h_0)/log 2 < infinity.
5. Competitor: exact boundary values V = g at z = 0 and V = u at z = h, also where |v_0| < 1 or |u| < 1 (this is the role of R and of the term (1-r)(1-t)). a is chosen once, v_0 is the same for all h; the average over alpha is made for each h separately.
6. Leading constant. Tangential: int p int |d_theta S|^2 -> (p/c) pi log = (pi/4) log. Normal: p c pi log = (pi/16)|e^{i theta}-1|^2 log, times Hardy's 4. So both halves of |DU|^2/2 have the constant pi/4 (or: pi/8 + pi/8 after inserting T = N as in the hint). Factors from eta and h_0: (1.01)^8/cos(0.005) = 1.0829. Total 0.8505.
   Plausibility: with theta' = |grad_y theta|, h int(theta'^2 + sin^2(theta/2)/h^2) >= 2 int |sin(theta/2)| theta' = 8 per winding, and (pi/8)*8 log(h/eps) = pi log(h/eps) = exact cost of one vortex line per unit length. So the slice inequality is sharp to leading order and cannot be "too good".
7. Terms without logarithm: factor h omega <= Omega/log(2+K), so arbitrary numerical constants C_eta are harmless. K is chosen after C_eta.
8. |U| < 1: the function |U-1| is 1-Lipschitz on the whole disc, so no separate argument for {|u| < 1} is needed.
9. eps not small (K eps >= h_0) is treated separately. dG may be disconnected; no convexity.
10. Not used: the Euler equation, |grad u| <= C/eps, the stress-energy tensor.

## 9. Numerical checks (python, not part of the proof)

* Lemma 2, eta = 0.5 and 1, derivatives by finite differences, slopes in log(1/delta) for theta in the support of p: Q_theta 0.809-0.813, Q_t/|e^{i theta}-1|^2 0.202-0.204 (predicted (pi/4)/cos(eta/2) = 0.8106, (pi/16)/cos(eta/2) = 0.2026 for eta = 0.5); 0.893-0.898 and 0.223-0.225 for eta = 1 (predicted 0.8950, 0.2237); slope 0 for theta outside the support. S(.,0) = 1, S(.,1) = e^{i theta}, continuity, the closed form in (iii), the bounds (iv), (v): confirmed.
* Full competitor for an explicit pair u, v_0 with |u|,|v_0| < 1 and winding number one: V = g and V = u on the two sides up to 1e-15; slope of the averaged Dirichlet energy 18.2 +- 0.4, 17.8 +- 0.7, predicted 17.66, bound of Prop. 3: 19.15.
* Theorem B in a 2D reduction (translation invariance in one direction, gradient flow from two starts, so only approximate local minimizers), data with 2, 14, 16 kinks of widths 0.015-0.12, eps = 0.08, 0.04, 0.02, 0.01: weighted energy/(1+||g||^2) stays in [0.61,0.70], while E_eps/(1+||g||^2) increases. (Small range of eps, sanity check only.)

## 10. Remarks for the comparison with the hint (not part of the proof)

(a) With the geodesic distance |theta| instead of |U-1| (density p = |theta|/pi^2, c = |theta|/2) the same computation gives 2/pi = 0.637 for circle-valued U, but then {|u| < 1} needs a separate argument.
(b) The LITERAL competitor Pi_a(1+(z/h)(U-1)), with Pi_a = radial projection from a onto the circle and a distributed with a density mu(a), has a core that is not conformal. I minimised numerically over all mu the sum of the two leading constants (with T = N from the stress-energy tensor, Hardy constant 4): minimum about 1.24 (geodesic distance), 1.88 (chordal distance), i.e. > 1. If Pi_a is corrected such that it is the plain angle around a near a, the minimum is about 0.91 (geodesic), 1.26 (chordal). So if the other proof uses the literal radial projection, its constant is the point to check; the map S_alpha above avoids the problem. (Numerical optimisation, not a proof.)

## 11. Verdict

RECONSTRUCTED. Theorem B is true as stated; nothing is missing.

Log: 17:57 start; 18:06 plan with constant pi/4; 18:12 full proof written; 18:14-18:34 numerical checks, referee pass, final text (all times UTC, 22 December 2026).

(END OF PART 2, END OF BLIND.md)
