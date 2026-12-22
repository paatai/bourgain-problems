# P302 on tori: L^p continuity of V -> exp(it(Delta - V)) is equivalent to Bourgain's eigenfunction conjecture, and fails at the critical exponent p = d/2

scout-dispersive, 22 December 2026. Status (added 22 December, 09:12 UTC): hostile audit VALID WITH MINOR FIXES (AUDIT.md), blind reconstruction of Theorems 1 to 3
RECONSTRUCTED (BLIND.md). The corrections required by the audit are listed at the end of this file ("Corrections after the audit") and take precedence over the text.

## 0. The question and the answer

Bourgain, Burq, Zworski (JEMS 15 (2013) 1597-1628, arXiv:1301.1282, Remark after the "continuity result", Proposition 2.8) prove that V -> e^{-it(-Delta+V)} is
Lipschitz from compact subsets of L^2(T^2), and from bounded subsets of L^p(T^2), p > 2, into L^infty((0,T); L(L^2)), and write: "It would be
interesting to investigate such properties on other manifolds, as they seem to depend strongly on the geometry." Kerdelhue (arXiv:1312.4480,
preprint) shows failure in L^p for p < d/2 on every manifold of dimension d >= 3 and says about T^d: "the problem is open for d >= 3".

Notation. Only the standard torus is treated: T^d = R^d/(2 pi Z)^d with the normalized measure mu; H_0 = -Delta; P_E = orthogonal projection onto the eigenspace
𝓔_E = span{e^{ik.x}: k in Z^d, |k|^2 = E}, E = 0,1,2,...; U_V(t) = e^{-it(H_0+V)} for real V; || || without index is the norm of L^2(T^d)
or of L(L^2(T^d)). For 1 <= p <= infty let p' be the conjugate exponent and

    K_p(d) := sup { ||f||_{L^{2p'}} : f in some 𝓔_E, ||f|| = 1 } = sup_E ||P_E||_{L^2 -> L^{2p'}}   in [1, infty].

K_infty(d) = 1, and K_p(d) is non-increasing in p. Bourgain's conjecture ((0.7) in arXiv:1107.1129 = Israel J. Math. 193 (2013); posed in
IMRN 1993) is: ||f||_q <= C_q ||f||_2 for all eigenfunctions f of T^d and all q < 2d/(d-2). With q = 2p' this says exactly: K_p(d) < infty for all p > d/2
(d >= 2, p > 1 if d = 2).

THEOREM 1 (necessity). Let d >= 1, 1 <= p < infty and K_p(d) = infty. Then there are V_n in C^infty(T^d), V_n >= 0, with ||V_n||_{L^p} -> 0 and
sup_{0<t<T} ||U_{V_n}(t) - U_0(t)|| -> 2 for every T > 0. The same holds at every bounded real background potential V_0:
sup_{0<t<T} ||U_{V_0+V_n}(t) - U_{V_0}(t)|| -> 2. (2 is the largest possible value.)

THEOREM 2 (sufficiency). Let d >= 1, 1 <= p_0 < infty and K_{p_0}(d) < infty. Then for every p > p_0 and all R, T > 0 there is C with
    sup_{0<=t<=T} ||U_{V_1}(t) - U_{V_2}(t)|| <= C ||V_1 - V_2||_{L^p}    for all real V_1, V_2 in L^p with ||V_i||_{L^p} <= R.

THEOREM 3 (arithmetic). (a) K_p(d) = infty if d >= 3 and p < d/2. (b) K_{d/2}(d) = infty if d = 3 and if d >= 4 is even. (c) K_1(2) = infty.

THEOREM 4 (any positive smoothness suffices, every d). Let d >= 1, 0 < s < 1, (d+2)/2 <= r < infty. Then V -> U_V is Lipschitz from bounded subsets
of the Sobolev-Slobodeckij space W^{s,r}(T^d; R) into L^infty((0,T); L(L^2(T^d))), for every T.

COROLLARY 5 (the answer for T^d).
 (i) For d >= 2 the following are equivalent: [A] Bourgain's conjecture (0.7) on T^d; [B] for every p > d/2 the map V -> U_V is Lipschitz on bounded
     subsets of L^p(T^d); [C] for every p > d/2, U_{V_n} -> U_0 in L^infty((0,T); L(L^2)) for all smooth V_n -> 0 in L^p.
 (ii) At the critical exponent p = d/2 (where -Delta + V is still well defined as a form sum for d >= 3) continuity at V = 0, and at every bounded V_0,
     FAILS for d = 3 and for all even d >= 4, with the maximal jump 2. For d = 2 it fails in L^1(T^2).
 (iii) On T^2, for 1 < p < 2, the BBZ property is (up to the endpoint) equivalent to uniform L^{2p'} bounds for eigenfunctions, 2p' > 4;
     according to Bourgain (loc. cit., after (3.8)) no exponent > 4 was known.

So for d >= 3 the BBZ question on T^d is the same question as P112; what does not depend on the conjecture is: failure for p < d/2 (Kerdelhue; also a
special case of Theorems 1 and 3(a)), failure at p = d/2 for d = 3 and even d (new), Lipschitz continuity in W^{s,r}, s > 0 (new).

## 1. Proof of Theorem 1

Step 1 (choice of W). For E and W in C^infty, W >= 0, the operator P_E W P_E is a non-negative symmetric operator on the finite-dimensional space 𝓔_E and
||P_E W P_E|| = sup{ int W|f|^2 dmu : f in 𝓔_E, ||f|| = 1 }. For fixed f, sup{ int W|f|^2 : W in C^infty, W >= 0, ||W||_p <= 1 } = || |f|^2 ||_{p'} =
||f||_{2p'}^2 (duality for the non-negative continuous function |f|^2; an extremal or almost extremal continuous W >= 0 can be mollified). Hence K_p(d) = infty gives for
every M some E and W in C^infty(T^d), W >= 0, ||W||_p <= 1, with a := ||P_E W P_E|| >= M. Let h in 𝓔_E, ||h|| = 1, P_E W h = a h. Note a <= ||W||_infty.

Step 2 (scaling and averaging). Let c > 0, m in N, V(x) := c W(mx). Then V >= 0 is smooth and ||V||_p = c||W||_p <= c, because x -> mx preserves mu.
The map S: g -> g(m .) is an isometry of L^2(T^d) onto the closed subspace of (2 pi/m)Z^d-periodic functions; this subspace is invariant under H_0 and under
multiplication by V, H_0 S = m^2 S H_0 and V S g = S(cWg). Therefore

    U_V(t) S g = S e^{-it(m^2 H_0 + cW)} g,      U_0(t) S h = e^{-itm^2E} S h,
    ||(U_V(t) - U_0(t)) S h|| = || e^{-itL} h - h ||,     L := m^2 (H_0 - E) + cW.                                        (1.1)

Claim: ||e^{-itL}h - e^{-itca}h|| <= (c/m^2) ||W||_infty (2 + 2ct||W||_infty) for t >= 0.
Proof. Let Q = 1 - P_E, w(t) = e^{-itca}h, v(t) = e^{-itL}h. Since (H_0-E)h = 0 and Wh = ah + QWh, one gets (i d_t - L)w = -c e^{-itca} QWh, so
r := v - w satisfies (i d_t - L) r = c e^{-itca}QWh, r(0) = 0, that is r(t) = -i int_0^t e^{-i(t-s)L} e^{-isca} c QWh ds. All eigenvalues of H_0 are integers, so
k := (H_0-E)^{-1}QWh exists, lies in the domain of H_0, and ||k|| <= ||Wh|| <= ||W||_infty. Moreover cQWh = c(H_0-E)k = (c/m^2)(L - cW)k. Integration by
parts, using d/ds [e^{-i(t-s)L}k] = i e^{-i(t-s)L}Lk, gives || int_0^t e^{-i(t-s)L}e^{-isca}Lk ds || <= 2||k|| + cat||k||, and the term with cWk is at most
ct||W||_infty||k||. Since a <= ||W||_infty the claim follows. QED (claim)

Step 3 (conclusion). Given n, take T_n = 1/n, M = n^2, the corresponding E, W, a, h, and c = 2 pi/(a T_n) <= 2 pi/n. At t = T_n/2 one has cat = pi, so
by (1.1) and the claim ||U_V(T_n/2) - U_0(T_n/2)|| >= |e^{-i pi} - 1| - 1/n = 2 - 1/n if m is large enough. Call this potential V_n: ||V_n||_p <= 2 pi/n,
and for every T > 0 and n > 1/T we get sup_{0<t<T}||U_{V_n}(t) - U_0(t)|| >= 2 - 1/n. The difference of two unitary operators has norm at most 2.
Background V_0 in L^infty: by Duhamel ||U_{V_0+V_n}(t) - U_{V_n}(t)|| <= t||V_0||_infty and ||U_{V_0}(t) - U_0(t)|| <= t||V_0||_infty; at t = T_n/2 -> 0 both tend
to 0. QED

Remark. Bounded potentials are dense in L^p. So if K_p(d) = infty, then V -> U_V is discontinuous at every point of L^p at which it is defined: every neighbourhood contains
two potentials whose propagators are at distance >= 2 - epsilon.

## 2. Proof of Theorem 2

Let K = K_{p_0}(d), q_0 = 2p_0', q = 2p', theta = 1 - p_0/p in (0,1]. First let V_1, V_2 be bounded.

Step 1 (resolvent). For z = x + iy, |y| >= 1, and g in L^2:  ||(H_0 - z)^{-1} g||_q <= C_1 |y|^{-theta} ||g||_{q'}, C_1 = C_1(K, theta).
Proof. I_0 = {E: |E-x| < |y|}, I_j = {E: 2^{j-1}|y| <= |E-x| < 2^j|y|}, j >= 1 (E = 0,1,2,... integers). Then #I_j <= 3 . 2^j|y| and |E - z| >= 2^{j-1}|y| for E in I_j, for
all j >= 0. Let R_j = sum_{E in I_j} (E-z)^{-1}P_E. Since P_E = P_E P_E^*, ||P_E||_{q_0' -> q_0} = ||P_E||_{2->q_0}^2 <= K^2. So ||R_j||_{q_0'->q_0} <= 6K^2 and ||R_j||_{2->2} <= 2/(2^j|y|).
Riesz-Thorin with 1/q = (1-theta)/q_0 + theta/2 (this is 1/p = (1-theta)/p_0) gives ||R_j||_{q'->q} <= (6K^2)^{1-theta}(2/(2^j|y|))^theta. Sum over j; for g in L^2 the
series sum_j R_j g converges to (H_0-z)^{-1}g in L^2. QED

Consequently, for bounded real F_1, F_2, by Hoelder (|| |F|^{1/2}g||_{q'} <= ||F||_p^{1/2}||g||, || |F|^{1/2}g|| <= ||F||_p^{1/2}||g||_q),
    || |F_1|^{1/2} (H_0 - z)^{-1} |F_2|^{1/2} || <= C_1 |Im z|^{-theta} ||F_1||_p^{1/2} ||F_2||_p^{1/2},   |Im z| >= 1.            (2.1)

Step 2 (perturbed resolvent). Let V be bounded, ||V||_p <= R, H = H_0 + V, v = |V|^{1/2}, sigma = sgn V, G_0 = (H_0-z)^{-1}, G = (H-z)^{-1}. Let Lambda = max(1, (2C_1R)^{1/theta}).
For |Im z| >= Lambda, ||vG_0v|| <= 1/2, and G = G_0 - G_0 v sigma (1 + vG_0v sigma)^{-1} v G_0 (resolvent identity). With A = |F|^{1/2}, F bounded real, (2.1) gives
    ||A G A|| <= C_1||F||_p + 2 (C_1 Lambda^{-theta})^2 R ||F||_p <= 2C_1||F||_p.                                              (2.2)

Step 3 (Kato smoothing). For phi in L^2, t > 0 let (Phi phi)(t) = e^{-Lambda t}A e^{-itH}phi in L^2(R_+; L^2). Then
(Phi Phi^* g)(t) = int_0^infty e^{-Lambda(t+s)} A e^{-i(t-s)H} A g(s) ds. For s < t write e^{-Lambda(t+s)} = e^{-Lambda(t-s)}e^{-2 Lambda s}, for s > t write e^{-Lambda(s-t)}e^{-2 Lambda t}. So
Phi Phi^* = J M + M J^*, where M is multiplication by e^{-2 Lambda t} (norm <= 1) and J is convolution with k(t) = 1_{t>0}e^{-Lambda t}Ae^{-itH}A, whose Fourier transform
int e^{it lambda}k(t)dt = -i A(H - lambda - i Lambda)^{-1}A is bounded by 2C_1||F||_p by (2.2). Plancherel: ||Phi||^2 <= 4C_1||F||_p, hence
    int_0^T || |F|^{1/2} e^{-itH} phi ||^2 dt <= 4 C_1 e^{2 Lambda T} ||F||_p ||phi||^2.                                      (2.3)
The same holds for e^{+itH} (complex conjugation; V is real).

Step 4. Let F = V_1 - V_2. By Duhamel, for 0 <= t <= T,
|<(U_{V_1}(t) - U_{V_2}(t))phi, psi>| <= int_0^t || |F|^{1/2}U_{V_2}(s)phi || || |F|^{1/2}U_{V_1}(s-t)psi || ds <= 4C_1e^{2 Lambda T}||F||_p ||phi|| ||psi||
by Cauchy-Schwarz and (2.3) for V_1 and V_2. This is the theorem for bounded potentials, with a constant that depends only on K, p_0, p, R, T.

Step 5 (V in L^p). K_{p_0} < infty implies p_0 >= d/2 if d >= 3 (Theorem 3(a)), so p > max(1, d/2) or d = 1, p > 1. Then |int F|u|^2| <= ||F||_p||u||_{2p'}^2 <= C||F||_p||u||_{H^1}^2 and
H_0 + V is a form sum with form domain H^1. If V^{(k)} = V 1_{|V| <= k}, the forms converge in the norm of forms on H^1, so H_0+V^{(k)} -> H_0+V in norm resolvent sense and U_{V^{(k)}}(t) -> U_V(t)
strongly for every t (Reed-Simon I, Theorems VIII.25(c) and VIII.21). Pass to the limit k -> infty in the inequality for V_1^{(k)}, V_2^{(k)}. QED

## 3. Proof of Theorem 3

Let r_d(lambda) = #{k in Z^d: |k|^2 = lambda} and f_lambda = sum_{|k|^2=lambda} e^{ik.x}; ||f_lambda|| = r_d(lambda)^{1/2}. Let omega_d be the volume of the unit ball of R^d.

Lemma 3.1 (averaging). Let d >= 3, let Q >= 1 be an integer, D_Q := Q . #{k in (Z/Q)^d : |k|^2 = 0 mod Q}/Q^d. There are arbitrarily large lambda in QN with
r_d(lambda) >= (1/2) omega_d D_Q lambda^{d/2-1}.
Proof. As X -> infty (Q fixed) the number of k in Z^d with 0 < |k|^2 <= X and Q | |k|^2 is (1+o(1)) omega_d X^{d/2} D_Q/Q. There are at most X/Q values lambda = |k|^2. So some lambda <= X, Q | lambda, has
r_d(lambda) >= (1-o(1)) omega_d D_Q X^{d/2-1} >= (1/2)omega_d D_Q lambda^{d/2-1}; and lambda -> infty with X since r_d(lambda) -> infty. QED

Lemma 3.2 (peak at 0). ||f_lambda||_q >= c_{d,q} r_d(lambda) lambda^{-d/(2q)}, since Re e^{ik.x} >= cos 1 > 1/2 for |x| <= lambda^{-1/2}. Hence
||f_lambda||_q/||f_lambda|| >= c r_d(lambda)^{1/2}lambda^{-d/(2q)}.

(a) Q = 1: r_d(lambda) >= c lambda^{d/2-1} for arbitrarily large lambda, so the ratio is >= c lambda^{(d-2)/4 - d/(2q)}, unbounded if q = 2p' > 2d/(d-2), that is p < d/2.

(c) d = 2, p = 1, q = infty: ||f_lambda||_infty/||f_lambda|| = r_2(lambda)^{1/2}, and r_2 is unbounded (for example r_2(5^j) = 4(j+1)).

(b) for d = 3 and d = 4. Now q = 2d/(d-2), d/(2q) = (d-2)/4, so the ratio in Lemma 3.2 is >= c (r_d(lambda)/lambda^{d/2-1})^{1/2} and it is enough that D_Q is unbounded.
 d = 4: let p be an odd prime. The number of zeros of k_1^2+...+k_4^2 in F_p^4 is p^3 + p^2 - p, so D_p = 1 + 1/p - 1/p^2.
 d = 3: the number of k mod p^2 with |k|^2 = 0 mod p^2 is p^4 + p^3 - p^2: the p^2 - 1 non-zero solutions mod p have p^2 lifts each, and all p^3 vectors k = p k' are solutions. So D_{p^2} = 1 + 1/p - 1/p^2.
 D is multiplicative (Chinese remainder theorem). With Q the product of the odd primes <= y (d = 4) or of their squares (d = 3), D_Q = prod (1 + 1/p - 1/p^2) -> infty as y -> infty.

(b) for even d >= 4 (needed for d >= 6, where r_d(lambda) is of order lambda^{d/2-1} for all lambda and the peak at 0 is not enough). Let 𝒫 = {primes p = 1 mod 4, p <= y}, Q = prod_{p in 𝒫}p, L = sum_{p in 𝒫}1/p.
L -> infty as y -> infty (Dirichlet).

 Lemma 3.3. Let d >= 4 be even, p = 1 mod 4 prime, S_p = {l in F_p^d: |l|^2 = 0}. If k in Z^d, |k|^2 = 0 mod p, then sum_{l in S_p} e^{2 pi i k.l/p} = p^{d/2-1}(p-1) + p^{d-1} 1_{k = 0 mod p}.
 Proof. The sum is (1/p) sum_{a in F_p} sum_{l in F_p^d} e((a|l|^2 + k.l)/p), e(x) = e^{2 pi i x}. The term a = 0 gives p^{d-1}1_{k=0}. For a != 0, completing squares, the inner sum is
 (a/p)^d g_p^d e(-(4a)^{-1}|k|^2/p) with the Gauss sum g_p, g_p^2 = (-1/p)p = p; since d is even and |k|^2 = 0 it equals p^{d/2}. QED
 In particular |S_p| <= 2p^{d-1}, and for S_p^* = S_p \ {0}: sum_{l in S_p^*} e^{2 pi i k.l/p} >= p^{d/2-1}(p-1) - 1 >= p^{d/2}/2 (p >= 5).            (3.1)

 By Lemma 3.1 (D_Q >= 1, since |S_p| >= p^{d-1}) choose lambda in QN with r_d(lambda) >= (omega_d/2) lambda^{d/2-1} and lambda^{1/2} > y^2. Let phi >= 0 be a non-zero even function in C_c^infty(|u| <= 1/2) and
     g(x) = sum_{p in 𝒫} p^{-d/2-1} sum_{l in S_p^*} phi(lambda^{1/2}(x - 2 pi l/p))     on T^d (l in {0,...,p-1}^d).
 The points 2 pi l/p, p in 𝒫, l in S_p^*, are distinct mod 2 pi Z^d and have mutual distance >= 2 pi/y^2, so the bumps have disjoint supports.
 With s = 2d/(d+2) = q', q = 2d/(d-2):  ||g||_s^s = C lambda^{-d/2} sum_p p^{-(d/2+1)s}|S_p^*| <= 2C lambda^{-d/2} sum_p p^{-d}p^{d-1} = 2C lambda^{-d/2} L.
 Let Phi(kappa) = int phi(u)e^{i kappa.u}du, real, and >= (1/2) int phi for |kappa| = 1. For |k|^2 = lambda we have |k|^2 = 0 mod p for all p in 𝒫, so by (3.1)
     int f_lambda g dmu = (2 pi)^{-d} lambda^{-d/2} sum_{|k|^2=lambda} Phi(k/lambda^{1/2}) sum_p p^{-d/2-1} sum_{l in S_p^*} e^{2 pi i k.l/p} >= c lambda^{-d/2} r_d(lambda) sum_p p^{-d/2-1}p^{d/2} = c lambda^{-d/2}r_d(lambda)L.
 Hoelder: ||f_lambda||_q >= c lambda^{-d/2}r_d(lambda)L/(2C lambda^{-d/2}L)^{1/s} = c' r_d(lambda) lambda^{-(d-2)/4} L^{1/q}  (1 - 1/s = 1/q = (d-2)/(2d)). Therefore
     ||f_lambda||_q/||f_lambda|| >= c' (r_d(lambda)/lambda^{d/2-1})^{1/2} L^{1/q} >= c'' L^{(d-2)/(2d)} -> infty   as y -> infty.   QED

Remark (by-product on the eigenfunction side). For even d >= 6 this contradicts the literal form of Conjecture 1.1 in arXiv:2603.10927 (preprint, HTML version read on 22 December 2026), "||e_N||_p <~ N^eps(N^{(d-2)/2-d/p}+1)||e_N||_2 [p >= 2]. The extra factor can be
omitted if d >= 5", at the single exponent p = 2d/(d-2). Bourgain's own formulation (0.7), (0.8) excludes this exponent, so his conjecture is not affected. For odd d >= 5 the mechanism gives a convergent sum (the character
(a/p)^d does not disappear) and I do not know whether K_{d/2}(d) is finite.

## 4. Proof of Theorem 4

||V||_{s,r}^r = ||V||_r^r + iint |V(x)-V(y)|^r |x-y|^{-d-sr} dx dy. Then || |V| ||_{s,r} <= ||V||_{s,r}. Since W^{s,r} is contained in W^{s',r_0}, r_0 := (d+2)/2, for r > r_0 and 0 < s' < s, we may assume r = r_0 = (d+2)/2.
Let q = 2(d+2)/d; then q/2 and r are conjugate, and theta := 1 - 2/q = 2/(d+2) > 0.

Lemma 4.1. There is C = C(d,s) such that for every bounded W >= 0 in W^{s,r}(T^d), every interval I of M >= 1 consecutive integers and every f in Ran 1_I(H_0):  int W|f|^2 dmu <= C M^{1-theta} ||W||_{s,r} ||f||^2.
Proof. (i) Reduction to short time averages. Let x_0 be the midpoint of I, chi >= 0 even in C_c^infty(-1/2,1/2), int chi = 1, chi^(tau) = int chi(t)e^{-it tau}dt >= cos(1/2) > 1/2 for |tau| <= 1. Put g = sum_{E in I} chi^((E-x_0)/M)^{-1}P_Ef, so ||g|| <= 2||f|| and
f = M int chi(Mt) e^{-it(H_0-x_0)} g dt. By Minkowski and Cauchy-Schwarz int W|f|^2 <= C M int_{|t| <= 1/M} int W |u(t)|^2 dmu dt, u(t) = e^{-itH_0}g.
(ii) Littlewood-Paley. Let eta in C_c^infty((-1,1)^d) be even, real, eta = 1 near 0, and K_N the kernel with Fourier coefficients eta(k/N). |K_N(y)| <= C_A N^d(1+N|y|)^{-A}. By Hoelder in y,
||W - K_N*W||_r <= int |K_N(y)| ||W - W(.-y)||_r dy <= ||W||_{s,r} ( int (|K_N(y)| |y|^{s+d/r})^{r'}dy )^{1/r'} <= C N^{-s}||W||_{s,r}. So W = sum_{j>=0}W_j in L^r with W_0 = K_1*W, W_j = K_{2^j}*W - K_{2^{j-1}}*W, spectrum of W_j in (-N,N)^d, N = 2^j,
||W_j||_r <= C2^{-js}||W||_{s,r}.
(iii) One piece. Partition Z^d into cubes q_nu = N nu + [0,N)^d and let g = sum g_nu, u_nu = e^{-itH_0}g_nu. int W_j u_nu conj(u_nu') dmu = 0 unless |nu - nu'|_infty <= 1. So |int W_j|u|^2| <= 3^d sum_nu int |W_j||u_nu|^2. By Hoelder in x and then in t,
int_{|t|<=1/M} int |W_j||u_nu|^2 <= ||W_j||_r int_{|t|<=1/M}||u_nu(t)||_q^2dt <= ||W_j||_r (2/M)^theta ||u_nu||^2_{L^q([0,2pi]xT^d)} (u is 2 pi-periodic in t and 2/M <= 2 pi). By Galilean invariance, if g_nu = e^{iN nu.x}h_nu, then |u_nu(t,x)| = |(e^{-itH_0}h_nu)(x - 2tN nu)|,
and h_nu has spectrum in [0,N)^d. The Strichartz inequality of Bourgain and Demeter (Ann. of Math. 182 (2015), Theorem 2.4 with all theta_i = 1, exponent 2(d+2)/d) gives ||u_nu||_{L^q} <= C_eps N^eps||g_nu||.
Summing over nu (sum_nu ||g_nu||^2 = ||g||^2): int_{|t|<=1/M} |int W_j|u|^2 dmu| dt <= C_eps M^{-theta}2^{2 eps j}2^{-js}||W||_{s,r}||g||^2.
(iv) Take eps = s/4 and sum over j (f and g are trigonometric polynomials, so the sum may be exchanged with the integral). QED

Proof of Theorem 4. Let F_1, F_2 be bounded real functions in W^{s,r}. With I_j, R_j as in Section 2, I_j is the union of at most two intervals of at most 3 . 2^j|y| integers. Lemma 4.1 for W = |F_i| gives || |F_i|^{1/2} 1_{I_j}(H_0) ||^2 <= C(2^j|y|)^{1-theta}||F_i||_{s,r}. So
|| |F_1|^{1/2}R_j|F_2|^{1/2} || <= 2(2^j|y|)^{-1} C (2^j|y|)^{1-theta}||F_1||_{s,r}^{1/2}||F_2||_{s,r}^{1/2}, and summation over j gives (2.1) with ||.||_p replaced by ||.||_{s,r}. Steps 2, 3 and 4 of Section 2 use only (2.1); they give the theorem for bounded
potentials. For general V_i in W^{s,r} (r > d/2, so H_0+V_i is a form sum) use the smooth functions K_N*V_i -> V_i in W^{s,r} (N -> infty; ||K_N*V_i||_{s,r} <= C||V_i||_{s,r}) and the limit argument of Step 5. QED

Consequence (M = 1): the densities |f|^2 of all L^2-normalized eigenfunctions of T^d are bounded in the dual space of W^{s,(d+2)/2}, for every s > 0 and every d.

## 5. Proof of Corollary 5

(i) [A] says K_{p_0}(d) < infty for every p_0 > d/2 (p_0 > 1 if d = 2; this is the same since d/2 = 1). [A] => [B]: Theorem 2 with d/2 < p_0 < p. [B] => [C]: trivial. [C] => [A]: Theorem 1 (contrapositive) gives K_p(d) < infty for every p > d/2.
(ii) Theorems 1 and 3. (iii) Theorems 1 and 2 for d = 2.

## 6. Sources (read at the cited place)

- Bourgain-Burq-Zworski, JEMS 15 (2013), refereed; arXiv TeX read (Prop. on zygmund-type estimates, resolvent estimate, continuity result, Remark). Their proof for T^2 is the model for Section 2 (they use an L^4 estimate for spectral windows instead of the
  interpolation in Step 1, and this is why they also get compact sets in L^2).
- Kerdelhue, arXiv:1312.4480, preprint; read completely (Theorem 2.1, Remark 2.3 "the problem is open for d >= 3", Theorem 4.1 for p < d/2, Remark 4.2).
- Bourgain, arXiv:1107.1129 (Israel J. Math. 193 (2013) 441-458), refereed; (0.5)-(0.8) and the remark with (3.8) read.
- Bourgain-Demeter, Ann. of Math. 182 (2015) 351-389, refereed; Theorem 2.4 read in arXiv:1403.5335 (it is stated for irrational tori with 1/2 < theta_i < 2, which contains theta_i = 1).
- arXiv:2603.10927 (preprint, 2026): Conjecture 1.1 read in the HTML version. Only used in a remark.
- Burq-Zhu, arXiv:2509.23965 (preprint): Theorem 1.11 (L^infty in Y_0 <-> uniform square integrability of eigenfunctions), read; not used.
- N. Burq, P. Germain, M. Sorella, H. Zhu, arXiv:2507.16599 (preprint, July 2025), read (found after the first version of this file): Theorem 8.1 proves the trace inequality int |f|^2 dmu <= C||f||^2 for toral eigenfunctions f and densities in W^{eps,(d+1)/2} by decoupling. The idea "a little smoothness pays for the N^eps loss"
  in Lemma 4.1 is therefore known for eigenfunctions; Lemma 4.1 is the version for spectral windows. Their Proposition 5.3 uses the same irregularity of r_3 and r_4 as our Theorem 3(b), d = 3, 4, to exclude critical measures. They ask (Question (5) of Section 2.2) whether the trace inequality holds for f in L^p, p > d/2; they do not discuss
  the propagator with potential, p = d/2 for d >= 5, or the equivalence with P302.
- Textbook facts: Riesz-Thorin, Gauss sums, Dirichlet's theorem (divergence of sum 1/p over p = 1 mod 4), Reed-Simon I, VIII.21 and VIII.25.

## 7. What was known, what is new, what stays open

Known: Lipschitz on T^2 for p >= 2 (p = 2: compact sets) (BBZ); failure for p < d/2 (Kerdelhue); in this project (bourgain72/bbz-propagator, Cor. B3) and in Burq-Zhu: on L^infty-BOUNDED sets, continuity in measure is equivalent to uniform integrability of |f|^2 for toral eigenfunctions.
New (as far as I can see; searches: arXiv/web for continuity or stability of the propagator in the potential on tori, critical exponent, eigenfunction bounds at 2d/(d-2); citing works of BBZ and of Kerdelhue as recorded in lit/X2):
 the scaling argument with unbounded potentials (Theorem 1), hence the exact equivalence with Bourgain's conjecture in the L^p scale; failure at the critical exponent d/2 for d = 3 and even d; the unboundedness of K_{d/2}(d) for even d >= 6;
 Lipschitz dependence for potentials with any positive smoothness in every dimension.
Open: P112 itself, hence p > d/2, d >= 3; the endpoint p = d/2 for odd d >= 5; the endpoint p = p_0 in Theorem 2 (the sum over windows diverges logarithmically if one uses only K_{p_0} < infty).

## 8. Checks

code/checks.py, output code/checks.out: exact counts of cones and character sums (p = 5, 13, d = 4; p = 5, d = 6), the counts p^4+p^3-p^2 and p^3+p^2-p (p = 3,5,7,11), the O(m^{-2}) error in Step 2 of Section 1 for an explicit example on T^1.
Consistency: on T^2 Theorem 2 with p_0 = 2 (Zygmund, Cooke) reproduces the BBZ statement for p > 2; for d = 1, K_1(1) = 2^{1/2}, Theorem 2 gives all p > 1. Theorem 1 cannot contradict BBZ because K_2(2) < infty.

## Corrections after the audit (22 December 2026)

These points come from Section 7 of AUDIT.md. No proof changes.

1. Title and summary: the failure at the critical exponent p = d/2 is proved for d = 3 and for every even d >= 4 only, on the standard torus. Odd d >= 5 is open.
2. Corollary 5 (iii) and Sections 0, 6, 7: "no exponent > 4 was known" on T^2 is out of date. Since then: q < 6 (Xie, Zhang, arXiv:2610.37423) and all q < infinity (Zhang, Zhang,
   arXiv:2612.21341), both unrefereed. With the second result Theorem 2 gives Lipschitz continuity on bounded subsets of L^p(T^2) for every p > 1, conditional on that preprint; this
   is sharp, because p = 1 fails (Theorem 3(c)).
3. For d >= 3 no finite p_0 with K_{p_0}(d) < infinity is known. So Theorem 2 is conditional for every finite p when d >= 3. Unconditional for d >= 3 are only the failure at
   p = d/2 (d = 3 and even d) and Theorem 4, besides Kerdelhue's result for p < d/2.
4. Theorem 2 needs the integer spectrum of the standard torus; it is false on generic irrational tori of dimension d >= 3.
5. Burq, Germain, Sorella and Zhu is published: Forum Math. Sigma 14 (2026), e47 (arXiv:2507.16599). For d = 3, 4 the arithmetic of Theorem 3(b) is their Theorem 3.3 and
   Proposition 5.3 (see also Remark 5.4). Their Theorem 8.1 is stronger than the "Consequence (M = 1)" of Theorem 4, which is withdrawn.
6. Theorem 3(b) is the same fact as in P291 of this project (targets/scout-analysis/p291-uniform-resolvent), with the same arithmetic and a different analysis. If novelty is claimed,
   quote the sentence of Bourgain after (3.10) in arXiv:1107.1129, which includes this endpoint for n >= 4 without proof.
