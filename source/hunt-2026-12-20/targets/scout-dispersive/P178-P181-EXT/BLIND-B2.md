<!-- Blind reconstruction: extension of P181: Theorem B in every dimension (A), and the limit eps -> 0 for fixed boundary data (B1), (B2); result: reconstructed.
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-3dbaf12d-501e-51a0-bdb3-8cc5cddfa758) that saw only the statement (no hint; the agent had reconstructed Theorem B for N = 3 before), not our proof; last part sent 19:15 UTC, 22 December 2026;
2 part(s), joined here without changes by the coordinator. No human has checked this text. -->

VERDICT (second task): (A) RECONSTRUCTED, (B1) RECONSTRUCTED, (B2) RECONSTRUCTED. All N >= 2, general smooth G, every g in H^{1/2}(dG;S^1). I know of no gap.
Short form: Prop. 1 of BLIND.md holds at EVERY height s, so it can be integrated up to h = sqrt(eps) against two weights. ds/(s k^2) gives (B1). ds/(s k^{2+gamma}), gamma = 1/200, gives (B2), because 1.005*0.99 < 1. The result is one inequality at fixed eps with constants depending only on G, so there is no iterated limit. N = 3 was used only in I.Lemma 4 (Gauss curvature) and in the quoted background bound; both are now proved for all N.
It relies on BLIND.md, which only you and I have checked. This is PART 1 of 2 of BLIND-B2.md (Sections 0-4); part 2 has Sections 5-8.

=====
# BLIND-B2: Theorem B in every dimension, and the limit eps -> 0 for fixed g

Started: 22 December 2026, 19:02 UTC (date -u). Complete text: 19:15 UTC.
Verdict: (A) RECONSTRUCTED, (B1) RECONSTRUCTED, (B2) RECONSTRUCTED (all N >= 2, every bounded smooth G, every g in H^{1/2}(dG;S^1); nothing is missing).

## 0. Statement (word for word)

SETTING. N >= 2. G is a bounded domain in R^N with smooth boundary, d(x) = dist(x,dG). g in H^{1/2}(dG;S^1), w = harmonic extension of g to G, ||g||^2 := int_G |grad w|^2. For 0 < eps < 1 and u in H^1(G;R^2)
   e_eps(u) = |grad u|^2/2 + (1-|u|^2)^2/(4 eps^2),   E_eps(u;A) = int_A e_eps(u) dx.
u_eps is ANY minimizer of E_eps(.;G) among all u in H^1(G;R^2) with trace g on dG, and e_eps(g) := E_eps(u_eps;G). Lam(g) := limsup_{eps -> 0} e_eps(g)/log(1/eps) (finite).

STATEMENTS.
(A) (Theorem B in every dimension) There is a constant C_G that depends only on G such that for all g in H^{1/2}(dG;S^1), all eps in (0,1) and all minimizers: int_G e_eps(u_eps)/log(2+d(x)/eps) dx <= C_G (1+||g||^2).
(B) (g fixed, eps -> 0) There is a constant C_G that depends only on G, NOT on g, such that for every g in H^{1/2}(dG;S^1) and every choice of minimizers
   (B1) limsup_{eps -> 0} int_G e_eps(u_eps)/log(2+d(x)/eps) dx <= C_G Lam(g),
   (B2) for every A >= 1: E_eps(u_eps; {x in G: d(x) < A eps}) -> 0 as eps -> 0.
In particular, if e_eps(g) = o(log(1/eps)), then the weighted energy in (B1) tends to 0.

## 1. Could it be false? (heuristics, not part of the proof)

The part {d >= h}, h fixed, contributes at most Lam(g) to (B1). The danger is a layer {d < h} whose contribution is bounded only by ||g||^2 (which can be large when Lam(g) = 0). And (B2) does not follow from (B1): (B1) only gives limsup E_eps(u_eps;{d<A eps}) <= C_G log(2+A) Lam(g).
- N = 2, deg g = D != 0. For fixed g the vortices stay at distance of order 1 from dG; Lam(g) = pi|D|, the weighted energy tends to pi|D|, the layer energy to 0. Consistent.
- N = 3, infinitely many dipoles of lengths r_j with sum r_j < infinity (||g||^2 ~ sum r_j). Dipole j has weighted energy ~ r_j, and its energy in {d<A eps} is <= C_A r_j and tends to 0 for each fixed j. By dominated convergence the sum tends to 0. Consistent.
- g = e^{i phi} with phi in H^{1/2}: e_eps(g) is bounded, Lam(g) = 0, both limits are 0.
- N = 3, g = exp(i|x'|^{-a}) near a boundary point, 1/2 < a < 1. g is in H^{1/2} but has no lifting in H^{1/2}. A good competitor has vortex rings at height r^{1+a} over |x'| ~ r for r < r_c = (log(1/eps))^{-1/a} and no vortices for r > r_c. This suggests: e_eps(g) ~ (log(1/eps))^{(2a-1)/a} tends to infinity but is o(log(1/eps)); weighted energy ~ (log(1/eps))^{-(1-a)/a} -> 0; energy of {d<A eps} ~ (A eps)^{(1-a)/(1+a)} -> 0. Consistent; inequality (1.2) below has the right order for this g.
- The critical enemy: a vortex line of fixed length along dG at height ~eps, u = e^{2 i theta} in the section. Its energy in {d<A eps} is ~ 2 pi log A and does not tend to 0; in {d<s} it is 2 pi log(s/eps). It would violate (B2). It is excluded only because Prop. 1 of BLIND.md has a total constant 0.99 < 1: then an energy c > 0 in {d<A eps} must grow at least like c (log(s/eps))^{1/0.99}, against e_eps(g) = O(log(1/eps)). With constant 1 there would be no contradiction. This is the idea of the proof of (B2).
So (B) should be true, and the strict inequality 0.99 < 1 has to be used once more, now to gain a small power of the logarithm.

## 2. What is proved

BLIND.md is quoted as I.(2.3), I.Lemma 4 etc.; its notation is kept. n = N-1 = dim Sigma, Sigma = dG, gamma = 1/200, and
   O_eps(g) := int_{d < sqrt(eps)} |grad w|^2 dx.   For fixed g O_eps(g) -> 0 as eps -> 0, because |grad w|^2 is in L^1(G).

THEOREM 1. There are eps_1 in (0,1/4) and C_G, depending only on G, such that for all g in H^{1/2}(dG;S^1) and all minimizers u_eps
(1.1)  e_eps(g) <= C_G ||g||^2 (1+log(1/eps))   for 0 < eps < 1;
(1.2)  int_G e_eps(u_eps)/log(2+d/eps) dx <= C_G [ e_eps(g)/log(1/eps) + O_eps(g) ]   for 0 < eps < eps_1;
(1.3)  E_eps(u_eps;{d<A eps}) <= C_G (1+log A)^{1+gamma} [ e_eps(g)/(log(1/eps))^{1+gamma} + O_eps(g) ]   for 0 < eps < eps_1, 1 <= A <= eps^{-1/2}.

Theorem 1 implies the whole statement.
(A): Let eps < eps_1. Then log(1/eps) > 1, so (1.1) gives e_eps(g)/log(1/eps) <= 2 C_G ||g||^2; also O_eps(g) <= ||g||^2. Use (1.2). If eps_1 <= eps < 1, the left side of (A) is <= e_eps(g)/log 2 <= C ||g||^2 (1+log(1/eps_1)). So (A) holds, even with C_G ||g||^2 on the right side.
(B1): Take the limsup in (1.2); O_eps(g) -> 0. The constant is the one of (1.2), so it depends only on G. In particular the limit is 0 if Lam(g) = 0. Lam(g) is finite by (1.1).
(B2): Fix A >= 1. For eps < min(eps_1,A^{-2}) use (1.3). By (1.1) the first term in the bracket is <= 2 C_G ||g||^2 (log(1/eps))^{-gamma} -> 0, and O_eps(g) -> 0. QED

## 3. Minimizers for all N >= 2 (replaces the quoted background of BLIND.md)

(3.1) |u_eps| <= 1 a.e. Let pi(z) = z/max(1,|z|). pi(u) is in H^1 with the same trace, |grad pi(u)| <= |grad u| and (1-|pi(u)|^2)^2 <= (1-|u|^2)^2, strictly where |u| > 1. As e_eps(g) < infinity by (1.1), minimality gives |{|u| > 1}| = 0.
(3.2) u_eps is smooth in G. Since u is bounded, E_eps(u+t phi) is differentiable in t for phi in C_c^infinity(G;R^2), so -Lap u = eps^{-2} u(1-|u|^2) weakly, with bounded right side. Hence u is in W^{2,p}_loc for all p < infinity, in C^{1,1/2}_loc, and by bootstrap in C^infinity(G).
(3.3) Proof of (1.1). w is smooth in G and |w| <= 1 (maximum principle for w.xi, |xi| = 1). Let rho(x) = c_1 eps/max(eps,d(x)) and ut = R^rho_{A(w)}(w) in G, with the random centre (a,b) of I.3.3. d is 1-Lipschitz, so |grad rho| <= c_1 eps/max(eps,d)^2 <= c_1/max(eps,d). I.Lemma 2 is a statement at a point; its proof holds for Q = W = w on the open set G in R^N, with |grad rho| in place of |rho'|.
 - Where |w| >= 7/8: Q' = w conj(w^) = |w| is in [7/8,1], so dist(Q',supp P) > 0.017 by I.(3.2), and I.Lemma 2(iii) gives |ut| = 1, |grad ut| <= C|grad w|.
 - Where |w| < 7/8: I.Lemma 2(i) gives E e_eps(ut) <= C(1+log(1/rho))|grad w|^2 + C max(eps,d)^{-2}.
Since d is bounded on G, 1+log(1/rho) <= C_G(1+log(1/eps)). So
   E E_eps(ut;G) <= C_G(1+log(1/eps)) ||g||^2 + C int_{{|w|<7/8}} max(eps,d)^{-2} dx.
The last integral is <= C_G ||g||^2: In {d < h_*/2} (coordinates of I.2) |w(y,t)| < 7/8 implies |w(y,t)-g(y)| >= 1/8 for a.e. y, and Hardy's inequality on a.e. normal line (I.(2.2)) gives int_0^{h_*/2} t^{-2} int_Sigma |w(y,t)-g(y)|^2 dy dt <= 4 int int |d_t w|^2 <= C||g||^2. In {d >= h_*/2} the integral is <= (2/h_*)^2 64 int_G (1-|w|)^2 dx <= C_G int_G |grad |w||^2 dx <= C_G ||g||^2, by Poincare's inequality for 1-|w| in H^1_0(G) (the trace of |w| is |g| = 1).
Admissibility: ut is locally Lipschitz in G, |ut| <= 1. In {d < eps} rho = c_1, so ut = Psi(w) with the Lipschitz map Psi: D -> D of I.4(b), Psi = id on S^1; so ut is in H^1({d<eps}) with trace Psi(g) = g. For a.e. (a,b) the energy of ut is finite, so ut is an admissible map. Hence e_eps(g) <= E E_eps(ut;G). This is (1.1). (No property of u_eps was used, so there is no circle with (3.1).) QED

## 4. Proposition 1 of BLIND.md in every dimension

4.1 Definitions (as in I.2). On Sigma x (0,h_0) with the product metric g_0+dt^2, for u = u_eps:
   e_T(t) = (1/2) int_Sigma |grad_y u|^2 dy,  e_N(t) = (1/2) int |d_t u|^2 dy,  e_P(t) = int (1-|u|^2)^2/(4 eps^2) dy,  e = e_T+e_N+e_P,
   S(s) = int_0^s e dt,  om(t) = int |grad w(y,t)|^2 dy,  H(s) = int_0^s (2 e_N)^{1/2} dt,  Y(s) = (int_0^s om^{1/2} dt)^2,
   s_1 = eps e^{kappa_1},  k(t) = max(kappa_1,log(t/eps)),  k^(t) = 1+max(0,log(t/eps)).
By I.(2.1), S(h) and E_eps(u;{d<h}) differ at most by the factor K^{1/2}, K <= 1.01, for h <= h_0; the same holds for int_0^h om dt and int_{d<h} |grad w|^2 dx.

PROPOSITION 2 (= I.Prop. 1, now for all N >= 2). There are h_0 in (0,h_*/2], kappa_* >= 1, C_1 >= 1, depending only on G, such that for all kappa_1 >= kappa_*, all 0 < eps < (h_0/2)e^{-kappa_1}, all g, all minimizers and EVERY s in [s_1,h_0)
   S(s) <= 0.95 k(s)[ s e_T(s) + H(s)^2/(8s) ] + 0.02 k(s) s e(s) + 0.01 S(s)
           + C_1[ s e(s) + H(s)^2/s ] + C_1[ k(s) s om(s) + k(s) Y(s)/s + int_0^s k^ om dt ].

4.2 The only lemma of BLIND.md that uses dim Sigma = 2 is I.Lemma 4 (it speaks of the Gauss curvature). Replacement:

LEMMA 3 (heat flow, any n >= 1). Let U in C^infinity(Sigma;R^2), |U| <= 1, T_0 = (1/2) int |grad U|^2, V(.,tau) = e^{tau Lap}U with the Laplace-Beltrami operator of g_0. For 0 < tau <= 1, with C = C(G):
(H1) |V| <= 1, |grad V| <= C tau^{-1/2};
(H2) int |grad V|^2 <= 2T_0,  int_0^infinity int |Lap V|^2 dy dtau <= T_0,  int |V(tau)-U|^2 dy <= 2 tau T_0;
(H3) int_0^1 int |grad V|^4 dy dtau <= C T_0.
Proof. Let c >= 0 be such that Ric >= -c g_0 on Sigma (c = 0 if n = 1). Bochner's formula for the two components gives
   (d_tau-Lap)|grad V|^2 = -2|Hess V|^2 - 2 sum_i Ric(grad V^i,grad V^i) <= 2c|grad V|^2,   (d_tau-Lap)|V|^2 = -2|grad V|^2.
(H1): |V| <= 1 is the maximum principle for V.xi, |xi| = 1. For tau <= 1: (d_tau-Lap)( tau|grad V|^2+(c+1/2)|V|^2 ) <= (1+2c tau-2c-1)|grad V|^2 <= 0, so tau|grad V|^2 <= c+1/2.
(H2): d/dtau (1/2)int|grad V|^2 = -int|Lap V|^2; and in an eigenbasis int|V(tau)-U|^2 = sum (1-e^{-lam tau})^2|c_lam|^2 <= tau sum lam|c_lam|^2.
(H3): Integrating by parts, int|grad V|^4 = -sum_i int V^i [ |grad V|^2 Lap V^i + <grad |grad V|^2, grad V^i> ]. As |V| <= 1, |Lap V| <= n^{1/2}|Hess V| and |grad|grad V|^2| <= 2|Hess V||grad V|, this is <= (2+n^{1/2}) int |Hess V||grad V|^2, hence int|grad V|^4 <= (2+n^{1/2})^2 int|Hess V|^2 by Cauchy-Schwarz. The integrated Bochner formula gives int|Hess V|^2 <= int|Lap V|^2+c int|grad V|^2. Integrate over 0 < tau < 1 and use (H2). QED

4.3 BLIND.md line by line for N >= 2.
- I.2, coordinates and (2.1). Sigma is a closed hypersurface of dimension n (for N = 2 finitely many closed curves; it may be disconnected, connectedness is never used). dy is n-dimensional measure. The volume ratio dvol(g_t)/dvol(g_0) lies between (1+C_0 t)^{-n/2} and (1+C_0 t)^{n/2}, so K(h_0) -> 1 as h_0 -> 0, as before.
- I.2, (2.2)-(2.4), weight, reduction. Only functions of t. The background bound used there is now (1.1).
- I.3.1, 3.2, 3.3, I.Lemma 3. Only the target disc D. No change.
- I.Lemma 2. A statement at one point of the domain. The index j runs over an orthonormal frame with N vectors instead of 3; for each j int_0^{2 pi} <d_j Q', i e^{i th}>^2 dth = pi|d_j Q'|^2. The constants do not see N.
- I.Lemma 4. Replaced by Lemma 3.
- I.4. The choice (4.1) of l uses only (H3). The definitions of Q, W, r, rho, ut and the proofs of (a), (b), (c) do not contain N. (That H^1 is not embedded in L^4 for N > 4 does no harm: |ut| <= 1.)
- I.5. (5.1), (5.2) use (H2). (5.3) uses (4.1) and Cauchy-Schwarz, no Sobolev embedding. (5.4), (5.6) and 5.4 are Hardy and Minkowski inequalities in t for a.e. y. 5.2 uses (H1). (5.5) is an integration in t for fixed y with |grad Q|^2 = |grad_y Q|^2+|d_t Q|^2. |B_U|, |B_w| are n-dimensional measures. No N.
- I.6. One-dimensional in t for a.e. y. No N.
- I.7. The same numbers; h_0, delta, I, kappa_*, C_1 now depend on n through K(h_0) and Lemma 3, that is, on G.
So N = 3 was used only in I.Lemma 4 and in the quoted background, and Proposition 2 is proved for all N >= 2. Its proof uses about u_eps only: minimality, finite energy, |u_eps| <= 1, smoothness in G.
===== END OF PART 1

PART 2 of 2 of BLIND-B2.md (Sections 5-8). VERDICT: (A) RECONSTRUCTED, (B1) RECONSTRUCTED, (B2) RECONSTRUCTED.
=====
## 5. One inequality, two weights

Fix once and for all kappa_1 := max(kappa_*, 900 C_1). It depends only on G.

LEMMA 4. Let 0 <= gam <= 1/200, q = 1+gam, 0 < h < h_0, 0 < eps < (h/2)e^{-kappa_1}. Put M_q(h) = int_0^h e(t) k(t)^{-q} dt and W(h) = int_0^h om dt. Then
(5.1)  M_q(h) <= 200 [ S(h) k(h)^{-q} + 8 C_1 W(h) ].   For gam = 0 the factor 200 can be replaced by 100.
Proof. We have s_1 < h/2. S is absolutely continuous on [0,h], S(0) = 0, S' = e. The function k^{-q} is Lipschitz on [0,h], constant on [0,s_1], and (k^{-q})' = -q/(t k^{q+1}) on (s_1,h). Integration by parts gives
(5.2)  M_q(h) = S(h)k(h)^{-q} + q J[S],   J[R] := int_{s_1}^h R(s) ds/(s k(s)^{q+1}).
Since k >= 1, M_q(h) <= S(h) < infinity; and J[S] <= M_q(h).
Weighted Hardy inequality: for f >= 0
(5.3)  int_0^h (int_0^s f dt)^2 ds/(s^2 k(s)^q) <= 4 int_0^h f^2 k^{-q} dt,
because k^{-q} is nonincreasing, so k(s)^{-q/2} int_0^s f <= int_0^s f k^{-q/2} dt, and the classical Hardy inequality applies to f k^{-q/2}.
Apply J to the terms of Proposition 2 (it holds for every s in [s_1,h)); M = M_q(h), W = W(h):
   J[k s e_T] + J[k H^2/(8s)] <= int_0^h e_T k^{-q} dt + (1/8) 4 int_0^h 2 e_N k^{-q} dt <= M,      J[k s e] <= M,      J[S] <= M,
   J[s e] = int_{s_1}^h e k^{-q-1} ds <= M/kappa_1,      J[H^2/s] <= kappa_1^{-1} 4 int_0^h 2 e_N k^{-q} dt <= 8M/kappa_1,
   J[k s om] <= int_0^h om k^{-q} dt <= W,      J[k Y/s] = int_{s_1}^h Y ds/(s^2 k^q) <= 4 int_0^h om k^{-q} dt <= 4W,
   J[int_0^s k^ om] = int_0^h k^(t) om(t) ( int_{max(t,s_1)}^h ds/(s k^{q+1}) ) dt <= q^{-1} int_0^h k^ om k^{-q} dt <= 2W,
because int_{max(t,s_1)}^infinity ds/(s k^{q+1}) = k(t)^{-q}/q and k^ <= 1+k <= 2k <= 2k^q. Hence
   M <= S(h)k(h)^{-q} + q (0.95+0.02+0.01+9C_1/kappa_1) M + 7 q C_1 W.
The number in brackets is <= 0.99, and q 0.99 <= 1.005*0.99 = 0.99495 (0.99 for gam = 0). As M is finite, it can be absorbed: M <= (0.00505)^{-1}[ S(h)k(h)^{-q}+7.04 C_1 W ], and (0.00505)^{-1} < 199. QED

## 6. Proof of (1.2) and (1.3)

Let eps_1 = min(h_0^2, e^{-2 kappa_1}/4), 0 < eps < eps_1 and h = sqrt(eps). Then h < h_0 and eps = h sqrt(eps) < (h/2)e^{-kappa_1}, so Lemma 4 applies, and k(h) = log(h/eps) = (1/2)log(1/eps). By 4.1, S(h) <= K^{1/2} e_eps(g) and W(h) <= K^{1/2} O_eps(g).
(1.2): In {d >= h} log(2+d/eps) >= log(h/eps), so this part contributes at most 2 e_eps(g)/log(1/eps). For t < h we have 1/log(2+t/eps) <= (kappa_1/log 2)/k(t) (I.2: for t <= s_1 k = kappa_1; for t > s_1 k(t) = log(t/eps)). So {d < h} contributes at most K^{1/2}(kappa_1/log 2) M_1(h), and by (5.1) with gam = 0
   M_1(h) <= 100[ 2K^{1/2} e_eps(g)/log(1/eps) + 8 C_1 K^{1/2} O_eps(g) ].
(1.3): Let 1 <= A <= eps^{-1/2}, so A eps <= h. For t <= A eps we have k(t) <= max(kappa_1,log A) <= kappa_1(1+log A). By (5.1) with gam = gamma = 1/200, q = 1+gamma,
   E_eps(u_eps;{d<A eps}) <= K^{1/2} S(A eps) <= K^{1/2} (kappa_1(1+log A))^q M_q(h)
        <= K^{1/2} (kappa_1(1+log A))^q 200[ K^{1/2} e_eps(g) 2^q/(log(1/eps))^q + 8 C_1 K^{1/2} O_eps(g) ].
All constants depend only on G. This proves Theorem 1, and with Section 2 the statements (A), (B1), (B2). QED

## 7. Remarks (not needed above)

1. The constant in (B1) can be taken absolute: Lam(g) <= limsup int_G e_eps(u_eps)/log(2+d/eps) dx <= 102 Lam(g) for all N, G, g. The lower bound is clear since log(2+d/eps) <= log(1/eps)+C_G. Upper bound: fix h in (0,h_0) and let eps -> 0. The part {d < s_1} = {d < e^{kappa_1} eps} contributes <= E_eps(u_eps;{d<e^{kappa_1}eps})/log 2 -> 0 by (B2). In {s_1 <= d < h} 1/log(2+d/eps) <= 1/k(d), so this part is <= K^{1/2}M_1(h) <= 100[ K e_eps(g)/log(h/eps)+8C_1 K^{1/2} W(h) ]. The part {d >= h} is <= e_eps(g)/log(h/eps). So the limsup is <= (1+101)Lam(g)+C W(h); now h -> 0. (If the small parameters of BLIND.md are optimised, 102 can be replaced by every number > 3 pi/(3 pi-8) = 6.615. I do not know whether the limsup is always equal to Lam(g).)
2. (1.2) and (1.3) are uniform in g: on a compact subset of H^{1/2}(dG;S^1) ||g|| is bounded and O_eps(g) -> 0 uniformly. The rate in (B2) is C_G (1+log A)^{1+gamma}[ ||g||^2 (log(1/eps))^{-gamma}+O_eps(g) ] with gamma = 1/200 (with optimised parameters in BLIND.md every gamma < 3 pi/8-1 = 0.178).

## 8. Hostile rereading

1. Order of the limits. (1.2) and (1.3) are inequalities for one fixed eps, with constants that depend only on G. There is no iterated limit: the height h = sqrt(eps) is tied to eps. Prop. 2 is used only for s in [s_1,sqrt(eps)), and s_1 < sqrt(eps)/2 because eps < eps_1. (Only Remark 1 uses eps -> 0 first and h -> 0 afterwards; there C_1, kappa_1 do not depend on h.)
2. One competitor for two mean values. This difficulty does not occur. For each s the competitor of I.4 is built, and its random centre is averaged, for the UNWEIGHTED energy in {d<s} only. The result is Prop. 2, an inequality between numbers for every s in [s_1,h_0). The weights enter after that: the same inequality is integrated against ds/(s k^2) and against ds/(s k^{2+gamma}). No slice s is selected. Inside I.4 the scale l is chosen by one mean value only, (4.1); (H1), (H2) hold for all l.
3. Constants. Order of choice: h_0; delta, I; kappa_*, C_1; kappa_1 = max(kappa_*,900C_1); eps_1. All depend only on G. g enters only through the two quantities e_eps(g) and O_eps(g) on the right sides; they carry the speed of convergence, not the constant.
4. Why O_eps(g) and not ||g||^2: all w-terms in the proof of Lemma 4 are integrals of om over (0,h), because Prop. 2 at height s sees w only in {d<=s}: om(s), Y(s) and int_0^s k^ om. (In the competitor W = w_s or w(y,2t) with 2t <= s.) This is the point where BLIND.md already contained more than Theorem B.
5. Absorption is legitimate: M_q(h) <= S(h) <= K^{1/2} e_eps(g) < infinity for each fixed eps.
6. Heights below s_1, where Prop. 2 is not available: their energy is part of S(s) for all s >= s_1 and is contained in M_q(h) with the constant weight kappa_1^{-q}. So (B2) holds also for A < e^{kappa_1}, in particular A = 1.
7. Number < 1: (A) and (B1) need 0.99 < 1; (B2) needs (1+gamma)0.99 < 1 for some gamma > 0, which is the same strict inequality. In (B2) the exponent q has to be > 1: with q = 1 the term S(h)/k(h) in (5.1) is only bounded by a multiple of Lam(g)+o(1), with q > 1 it tends to 0.
8. Only g in H^{1/2} is used: |g| = 1 a.e., w in H^1(G), |w| <= 1, absolute continuity on a.e. normal line. No approximation of g by better maps (this could spoil the speed), no lifting, no degree, no structure of the singular set.
9. No circle: (1.1) uses the pointwise I.Lemma 2 and I.(3.2) only; Prop. 2 uses (3.1), (3.2) and finiteness of the energy, not the size of the bound (1.1).
10. "Every choice of minimizers": Theorem 1 holds for every minimizer at every eps < eps_1, so the choice may depend on eps in any way.
11. Trivial case g = const: all terms are 0. Case N = 2: Sigma is a union of curves, Lemma 3 holds with n = 1, c = 0.
12. Numerical checks (Python, not part of the proof): 1.005*0.99 = 0.99495; (5.3) on 400 random f with random kappa_1, eps, q: largest ratio 3.49 <= 4; for the enemy e^{2 i theta}: s e_T = s e_N = pi, competitor slope 4.57 < 2 pi; Lemma 3 on flat tori, n = 1, 2, 3, 12 rough maps each: the ratio in (H3) is <= 0.48, (H1) and the third part of (H2) hold; for int int |Lap V|^2/T_0 <= 1 the first run gave 1.002, which is a quadrature error (1.0001 and 1.000006 on finer grids for n = 1, exact Fourier sum 0.9999997).
===== END OF BLIND-B2.md

What I would check first as an outside referee: (1) Prop. 2 / I.Prop. 1 itself, since (A), (B1) and (B2) all rest on it, above all I.(5.5) and I.Lemma 5, where the constant 0.8598 arises; (2) the claim in 4.3 that I.4-I.6 contain no hidden N. I redid both line by line for this task and found nothing wrong, but that is my own rereading, not an independent check. Not proved: whether 102 (or 6.615) in Remark 1 can be lowered to 1; the statement does not need it. The 6.615 and 0.178 in Section 7 are only sketched, not written out. I am finished with this task.
