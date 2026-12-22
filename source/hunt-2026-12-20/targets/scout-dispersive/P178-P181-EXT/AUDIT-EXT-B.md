# Hostile audit B of the extension of P178 and P181 (all dimensions, weights, limit eps -> 0)

Curated by Paata Ivanisvili

Auditor B, 22 December 2026, begun 18:31 UTC. WORKING VERSION, verdict at the end when it exists.
Object: `audit/CONSTRUCTOR-frozen-1835.md`, sha256 8a6fdcd1250f658be17c4fb267872974aec67f6ab33aff000fe3cc1a9f9d0b23 (checked). "Line n" means a line of this file.
Base texts, hashes checked: P181/audit/CONSTRUCTOR-frozen-1751.md (930e71ab...), P181/audit/ADDENDA-frozen-1800.md (6c8f22be...), P178/audit/CONSTRUCTOR-frozen-1815.md (b159913a...).
The report of auditor A was not opened before the first verdict was written (time of the first verdict: see the log).

## Log

- 18:31-18:45 UTC: first complete reading of the object and of the base texts, first derivation of every step; [BOS] lines 1-900 and appendix; [BBM] Sections 1, 2, 10.
- 18:45-18:52: exact exponents, Poincare's formula, radial vortex, two-dimensional tests of uniformity (scripts a, b, c, e).
- 18:52-19:05: rings in three dimensions (script f); SECOND derivation of every step, from the text, without my first notes; this section of the report written.

## 1. Claim as stated

N >= 2, G in R^N bounded with smooth boundary, g in H^{1/2}(dG;S^1), ||g||^2 = int_G |grad w|^2 (w harmonic extension), u_eps any minimizer of E_eps in H^1_g, V = (1-|u|^2)^2/(4eps^2), zeta = 1-|u|^2.
Theorem 1: (1) int V + int |grad|u||^2 + int |Ju| <= C_G(1+||g||^2); (2) int zeta^al |grad u|^2 <= C_{G,al}(1+||g||^2), al > 0; (3) int_{d>eps} |grad u|^p <= C_{G,p} eps^{2-p}(1+||g||^2), p > 2.
Theorem 2 (g fixed, eps -> 0, Lam(g) = limsup e_eps(g)/log(1/eps)): (a) all limsups are <= C Lam(g), C independent of g; (b) any two of int V, int |grad|u||^2, int zeta^al|grad u|^2 satisfy Q <= CQ' + o(1);
(c) N = 3, dG simply connected: int |Ju_eps| >= pi L_G(g) for every eps, and two-sided bounds by L_G(g); (d) e_eps(g) = o(log 1/eps) <=> int V -> 0 <=> |u_eps| -> 1 in H^1(G) (N = 3, dG simply connected: <=> L_G(g) = 0 <=> int |Ju_eps| -> 0).
Auxiliary results: Theorem B in R^N, Proposition 1, Theorem C in R^N, Lemma 10 (the potential is not thin near a zero, at every scale), Lemma 11, Theorem D.

## 2. Does it answer the question on the sheets?

Sheet P178 (OP 1, [BBM, p. 100]): "Let u^eps be a minimizer of E_eps in H^1_g with g in H^{1/2}(Omega;S^1). Is it true that int_G |u^eps_{x_i} ^ u^eps_{x_j}| <= C for all i, j as eps -> 0?" (Omega = dG, G in R^3.)
Sheet P181 (OP 4, [BBM, p. 101]): "... Is it true that |u^eps| is bounded in H^1(G)?"
Both questions concern N = 3 and g fixed. Theorem 1 (1) for N = 3 answers both with yes, but this is already the content of the two base texts. The extension answers a MORE GENERAL question: all N >= 2, a bound that is uniform in g (linear in 1+||g||^2), all weights zeta^al, all p > 2, and the limit eps -> 0.
Nothing of the original questions is weakened: any minimizer, any g in H^{1/2}, all of G up to the boundary, no smoothness of g. For N = 3 the text gives besides a second proof of the main step of P178 (Lemma 10 in place of Lemma 1 of P178), which does not use that spheres are simply connected.

## 3. Step-by-step check

Every step was derived twice (18:31-18:45 and 18:52-19:05 UTC). OK means: I derived the statement with all exponents and all constants' dependences.

### 3.1 Section 1 of the object: Part I of P181 in R^N

1. Step 1 of P181 (flux). d_i T_ij = 0 in every dimension, because d_j V = (Lap u).(d_j u). T_ij nu_i nu_j = |grad_tau u|^2/2 - |d_nu u|^2/2 + V; |T_ij d_i nu_j| <= C|D^2 d| e. X' - T = int|d_nu u|^2, X' + T = int(|grad_tau u|^2+2V). For N = 2 the S_h are closed curves, nothing changes. OK
2. Lemma 2.1, (2.2)-(2.5). One-dimensional in z for a.e. y. (2.2) is a mean over the target disc: core of measure <= pi kap^2, kap^2/eps^2 <= d^{-2}, |grad kap| = kap/d for d > 8 eps. (2.5) is Fubini. OK
3. The competitor of 3.3. rho lives in the target disc; I_1, I_2 by the substitution t = ss'; Lemma 3.2: the mean over beta of |grad theta_a(W)|^2 is sum_k |d_k W|^2/(2r^2) for any number of variables x_k. Continuity across z = h-eps, trace g on dG, value u on S_h. Layer, core and main terms: the only measure facts are those of S_h x (0,h). OK
4. Step 4. Hardy's inequality with holes: one-dimensional; I <= 4P + 2a_0. (4e): 6/pi^2 + 3/8 = 0.98293 < 1 comes from F alone. Order of choices: eta, th, dl, C_*, h_2; (4.1) holds for every C_* above a threshold. OK
5. Step 5. Ordinary differential inequality in s = log(h/eps). OK
   So THEOREM B holds for every N >= 2 with a constant that depends on G only. Attack 1 fails.
6. Proposition 1, choice of a. Both mean values are taken for the same measure on D_{1/4}; by Markov each bad set (value > 3 times the mean) has measure < 1/3 of the disc, so a good a exists; if a mean is 0 the integral is 0 for a.e. a. a depends on eps; this is allowed. OK
7. kap_eps -> 0. int_G |grad w|^2 < infinity, int_{|w|<1/2} d^{-2} < infinity (Lemma 2.1), dominated convergence. OK
8. int_{s_*}^{T'} Y s^{-2} ds = int_{d<sqrt eps} e(v_0)[1/max(s_*,log(d/eps)) - 1/T'] <= C kap_eps; Y(T') <= log(2+eps^{-1/2}) C kap_eps <= C T kap_eps. (4.1) at s = T': int Y/s ds <= T' int Y s^{-2} ds. So Z(T') <= C(e_eps(g)+T kap_eps). OK
9. (1.2). Z(s_1) >= X(s_*) log(s_1/s_*) = 2C_1 X(s_*), since X is nondecreasing. In (5.1) the term C_1 X(s_*) contributes at most C_1 X(s_*); Yb contributes c s_1^c int r^{-c-1} Yb <= C(s_*) 2 int Y s^{-2} <= C(s_*) kap_eps; (s_1/T')^c Z(T') <= C s_1^c T^{-c}(KT + T kap_eps) -> 0 because c > 1. So X(s_*) -> 0 for each fixed large s_*, which contains {d < A eps} for every A. OK
10. (1.1). Step 5(b) with the new Z(T') and Err; s_* is now a constant that depends on G only, so the constant in front of e_eps(g)/T depends on G only; everything else is o(1) (speed depends on g). d >= sqrt eps: weight <= 2/T. OK
   PROPOSITION 1 is right. Attacks on the order of constants fail.

### 3.2 Section 2.1: upper bounds in a ball

11. Lemma 6. Rays: int_0^infinity min(eps^{-2},d^{-2}) dd = 2/eps; t^{N-1} >= c r^{N-1} for d <= r'/2; |y| < r'/2: int d^{-2} <= C r^{N-2}. Inner ball: int_{dB_r}|f-b|^2 <= rA, |W-b| <= C(r^{2-N}A)^{1/2} on B_{r'/2}; |b| < 5/8; Chebyshev; eps int V(f) >= c r^{N-1}/eps >= c r^{N-2} because r >= 4 eps. Shell of width eps: |P(f)-f| <= C(1-|f|), cost <= C eps int(|grad_tau f|^2+V(f)). All powers of r agree for every N >= 2. OK
12. Lemma 7. |d_s f_s| <= C min(1/s,M) (kernel, resp. Poincare in the cap); int_0^{1/2} min(1/s,M)^2 ds <= 2M; int_S M <= C_q|grad f|_{L^q(S)} needs q > 1; min(1,x^2) <= x for the inner part. S^1 (N = 2) and S^{N-1}, N >= 4: only a rotation invariant kernel and the maximal theorem are used. Scaling: |grad f~|_{L^q(S)} = (r^{q-N+1} int_{dB_r}|grad u|^q)^{1/q}. OK
13. (2.1). Mean over s in (t/2,t), Jensen (1/q <= 1), int_{t/2}^t s^{q-N+1} int_{dB_s} ds <= C t^{q-N+1} int_{B_t}, divided by t. Lemma 6 needs s >= 4 eps, that is t >= 8 eps. OK
14. Lemma 8, (2.2). F' >= cF^2/k^2 or F' >= cF/eps at a.e. r. (2.2): R = 8t/7 <= 8/35 < 1/4, so B_R(x) is in B_1 for x in B_{3/4}; eps/R <= eps_0 gives C_6. OK

### 3.3 Theorem C in R^N

15. E < sqrt(eps) k: (T11). B_{1/2} minus S: (Off) with r = eps^{1/4}/2, Theta <= Ck^2 <= (r/eps)^{a0} for small eps; eps^2/r^4 = 16 eps. OK
16. (i). A_j(x) <= t_j^{-1} k^{-1} Theta(x,t_j); (2.1) with t = 2t_j <= 1/8 (balls in B_{13/16}); error eps k t_j^{-2} <= eps^{3/4} k/4 <= eps^{1/2}. The exponent: (Max f)^{2/q} is integrated, f in L^{2/q}, 2/q = 4/3 > 1. C eps <= CE because E >= sqrt(eps)k. OK
17. (ii). int A_j^2 >= c t_j^{2-2N+N} q_j; int A_iA_j <= C(t_it_j)^{1-N} t_j^N q_{i-1}, sum over j >= i is C t_i^{2-N} q_{i-1} <= C int A_{i-1}^2 (this is why j starts at -1). Q finite, so Q <= C int A^{*2}. The sums converge for every N, because the exponent of t_j is 1, independent of N. OK
18. (iii). B_{t_j}(y) in B_{19/32} in B_{5/8}; t_j >= 2 rho_b; J+1 >= k/8 holds for k >= 106 (script a), so eps_0 has to be small (allowed by line 59, "as small as needed"). OK
19. Choice of r(x): N(x,r) >= (3/4) eta_0 for r >= eps^{1/4}; log(b) <= b; (Mon); N(x,rho_b) <= 2^{N-2} N(y,2rho_b); Besicovitch with balls in B_{9/16}. OK
   THEOREM C holds for every N >= 2.

### 3.4 Lemma 10 (the most important place)

20. Scale. For x in B_{11/16}, r <= 1/32 the map y -> u(x+ry) is a minimizer in B_{(5/16)32} = B_{10}. (2.2) in B_1 for radii (5/2)r <= 5/64 <= 1/5 at x in B_{11/16}: Theta(0,t) <= C i^2 for t <= 5/2. (Gr) on B_2. OK
21. (a) current. j~ = tau^2 j (the term with grad tau drops, u ^ u = 0). |tau^2-1| <= C(1-|u|) <= C zeta. L^2 norm: (C/eps')(4 eps'^2 m)^{1/2} = C m^{1/2}. om = 2 du~ ^ du~ vanishes on the open set |u| > 1-s0; on the rest V >= c eps'^{-2} >= c|om|. OK
22. (a) Poincare's formula. d_k phi_y = j~_k - (b_y)_k exactly (script b, symbolic, N = 2, 3, 4). Mean over y: z = (1-t)y+tx, dy = (1-t)^{-N}dz, |x-y| = |x-z|/(1-t) <= 4, int_{1-t>=|x-z|/4}(1-t)^{-N-1}dt <= (4/|x-z|)^N/N; so kernel C|x-z|^{1-N} (script b: ratios 0.55, 0.33, 0.66 of the bound). In L^q iff q(N-1) < N; q = 1+1/(2(N-1)) satisfies it for every N. OK
23. (a) Hodge part. |F|_{L^q} <= C m^{1/2} (m <= 1, q <= 2); Calderon-Zygmund with q > 1; Lap(phi-phi_1) = div(j~-b) - div(j~-j-b) = div j = 0 in B_2; j = grad H + R; sup_{B_1}|grad H| <= C(int_{B_2}|j| + 1) <= C i. OK
24. (b). Test function zeta eta^2 u: 1/2 int eta^2|grad zeta|^2 <= int zeta eta^2|grad u|^2 + int zeta eta|grad zeta||grad eta| (the right side of the equation has the good sign); absorb 1/4. (int|grad u|^4)^{1/2} <= (C/eps') i. OK
25. (c). |grad|u||^2 <= |grad zeta|^2 where |u| >= 1/2; q <= 2 and t <= 1 for the L^2 bound; the set |u| < 1/2 has measure <= C eps'^2 m; exponent 2/q-1 > 0. OK
26. (d). i^2 t with t = dl_1/i is C_8 dl_1 i, LINEAR in i with a small factor, against the linear lower bound of (CO): this is the point of the lemma. Second term: i^{N/q-1+3/2-C_7/4} = i^{-1/4}. Third term 2^{-i}i^3/dl_1 -> 0. C_8 comes from (2.1) and (a) and does not depend on dl_1; dl_1 is chosen before i_0. (CO) at radius t/2: 0 in V_0 meets B_{t/4}; t/2 >= eps'. eta_0 log 2/2 against eta_0 log 2/8: contradiction for large i. OK
   LEMMA 10 is right, with constants that depend on N only.

### 3.5 Lemma 11 and Theorem D

27. Lemma 11. {|u| <= 1-s0/2} fills at most the part C(log K)^2/K^2 of B_{K eps}(y). Poincare in W^{1,1}, Cauchy-Schwarz: eps^{2(N-1)-N} = eps^{N-2}. grad f lives where zeta >= s0 - s0^2/4 >= s0/2. OK
28. (2.3). (Off) at y with r = 2^i eps <= 1/64, no V_0 in B_r(y), Theta <= C i^2 <= 2^{a0 i} for i >= i_1. V <= C i^4 2^{-4i} eps^{-2}, zeta = 2 eps V^{1/2}. OK
29. (2.4). The x_l are in B_{9/16} (1/2+1/32), the disjoint balls B(x_l,2^{i+1}eps) in B_{19/32}; Lemma 10 with r = 2^i eps (its ball is B_{2r}); radius 6*2^i eps <= 3/32 <= 1/5 in (2.2). L (2^i eps)^{N-2} <= i^{C_7} int_{B_{5/8}}V. OK
30. (D1), (D2). Sums of i^{2al+2+C_7}2^{-2al i} and i^{p+C_7}2^{-(p-2)i} (script a). Y_low: |Y_low| <= C eps^2 int_{B_{5/8}}V. Y_far: zeta <= C(k eps)^2, |grad u| <= Ck. OK
31. (D3). j_0 is chosen from kap; Lemma 11 at the y_l (K eps <= 1/32); Y_far by (Off) with eps^beta. eps_kap from 2^{j_0}eps <= 1/64. OK
   LEMMA 11 and THEOREM D are right.

### 3.6 Section 3

32. Covering: a maximal disjoint family B(x_i,r_i/10) with r_i = d(x_i)/2; if z is in {d >= A eps}, |z-x_i| <= 0.2106 r_i < r_i/2 for some i; bounded overlap because r_i is between d/3 and d on B(x_i,r_i). (The existence of the covering is only asserted in the text, line 144.) OK
33. Scaling. V, zeta^al|grad u|^2, |grad|u||^2, e scale like r^{N-2}; (D2): r^{N-p} eps_i^{2-p} = r^{N-2} eps^{2-p}. (k_ieps_i)^{2al}k_i and (k_ieps_i)^{p-2}k_i are bounded for r_i/eps >= 2. For eps_i > eps_0 the bounds are trivial, k_i <= log(1/eps_0). int_{B(x_i,5r_i/8)}V by Theorem C in finitely many balls of radius 3r_i/8. OK
34. (3.1): constants depend on N, al, p only. {d < 4eps}: weight >= 1/log 6. {eps < d < 4 eps}: (Gr). OK
35. (3.2). zeta is in H^1_0(G) because |u| <= 1 and the trace of |u|^2 is |g|^2 = 1; zeta u is in H^1_0(G;R^2) and bounded; the weak equation is enough, no H^2 regularity up to dG. For N >= 3 the nonlinearity is bounded (|u| <= 1). |grad|u||^2 = |grad zeta|^2/4 + zeta|grad|u||^2, because |grad zeta|^2 = 4(1-zeta)|grad|u||^2. Total 1/2+1 = 3/2. Second inequality: P178 (6.2) is a pointwise inequality in any dimension; (6.3) by testing with (zeta+dl)^{1/2}-dl^{1/2} times u, dl -> 0. OK
36. Theorem 1 for eps in [eps_G,1): e_eps(g) <= E_eps(w) <= C_G(1+||g||^2). OK
37. Theorem 2 (a): (3.1), (3.2), (1.1). The constant depends on G, al, p. OK
38. Theorem 2 (b). For fixed A: limsup <= C dl(A) Lam(g), then A -> infinity; dl(A) = sup_{s>=A/2} s^{-2al}(log s)^{2al+1} -> 0, dl'(A) = sup s^{-beta} log s -> 0. (D3): kap times overlap <= 1/2, then A >= A(kap). int_G V is finite, so it can be absorbed. The constants depend on N, al, al' only; the speed of o(1) depends on g. OK
39. Theorem 2 (c). [BBM, (1.3)] checked: <T(g),phi> = int_G H.grad Phi for every U in H^1_g and every Lipschitz extension Phi; L_G(g) = (1/2pi) sup over |phi(x)-phi(y)| <= d_G(x,y), d_G = geodesic distance in the closure of G. The extension Phi is 1-Lipschitz for d_G, so |grad Phi| <= 1 a.e. |H| = 2|Ju|. OK
40. Theorem 2 (d). (i) => (ii), (iii): Lam = 0 in (a). (iii) => (ii): (b). (ii) => (i): V_eps = 4V_{2eps}, e_eps(g) <= e_{2eps}(g) + 3 int V_{2eps}(u_{2eps}); n dyadic steps give O(1) + sum of n terms that tend to 0, uniformly for the starting value in [1/2,1). N = 3: [BBM, Thm 6] and (c). OK
   THEOREMS 1 AND 2 are right.

Result of the two derivations: no error and no gap. Points of wording and credit: Section 7.

## 4. Quoted theorems against the sources

[BOS] (P181/refs/bos2005.txt; Omega in R^N, N >= 2, first page). All results used are stated AND proved for every N >= 2 with constants that depend on N only:
 Thm 1.1 (C_0 dep. on N) = (T11); Prop 2.2, Prop 2.3 ((2.5), hypothesis dist > sqrt eps); Prop 2.5 and (2.8), where the integrand is (1-|u|^2)^2/(2eps^2) = 2V, so the factor 2 in (Mon) is right; Thm 2.7 ("eta_0 > 0 is some constant depending only on N"); Thm 2.1, Thm A.2, Prop A.4 (al_0, sig_0, be, C dep. only on N).
 (Off) is the scaled form: the hypothesis (H_{al0}) of Thm A.2 becomes Theta(x,r) <= (r/eps)^{a0}. The set V_0 is the same in Thm 2.7 and in Prop 2.3 (their V_eps = {|u| <= 1-sig_0}).
 Two harmless slips in the appendix of [BOS] (they matter only for somebody who checks N = 2 and general N line by line):
  - (A.21) as printed has a factor eps^{(2-al0)(2*-q)/(2*q)} in the bound of grad phi~ in L^q. That cannot be right (grad phi_0 is not small). With |grad phi~|_{L^q} <= C|e|_{L^1}^{1/2} the conclusions (A.23) and Prop A.4 remain true, with be = (2-al0)(q-2)/q, 2 < q <= 4, q < 2*, because int(1-rho^2)^{q/(q-2)} <= C int(1-rho^2)^2 <= 4C eps^2 int V.
  - N = 2 in (A.29): the printed radius r_0 is 0. Take r_0 = eps^{be/N}; 2* = infinity is replaced by a finite exponent.
 (CO) is quoted in [BOS] from earlier papers (their footnote 12: Bethuel-Riviere 1995, Struwe 1994, Riviere 1996, Lin-Riviere 1999 and 2001, Bethuel-Brezis-Orlandi 2001, Bethuel-Orlandi-Smets 2004); it is stated there for all solutions and every N >= 2. For N = 2 it is elementary: some r' in (eps,r) has r' int_{dB_r'} e <= 2E/log(r/eps), and Pohozaev's identity bounds int V.
[BBM] (lit/refs/X2/src/bbm2004): (1.3), (1.4), Thm 2, 3, 6, 9, (5.4), (6.11), Remark 8.1 are quoted correctly; setting G in R^3, dG simply connected. The object does not use Thm 5.
 In Thm 2 (d) "that is, g = e^{i phi} with phi in H^{1/2}+W^{1,1}" is [BBM, Thm 2, 3]. OK
Classical tools (maximal theorem in L^{4/3}, Besicovitch, Calderon-Zygmund, Poincare): hypotheses are satisfied.

## 5. Computations (scripts in audit/B/, outputs .txt)

- a_exponents.py: exact arithmetic, N = 2..60: 1 < q < N/(N-1), q < 2, q(N-1) = N-1/2 < N; second term of Lemma 10 (d) is i^{-1/4}; sums in (D1), (D2); J+1 >= k/8 for k >= 106.
- b_poincare.py: Poincare's formula symbolic in N = 2, 3, 4; kernel bound by quadrature: ratios 0.545, 0.332, 0.664 <= 1.
- c_radial.py: one vortex. int V = pi/2 (1.570796), int|Ju| = pi (3.141592), int|grad|u||^2 = 1.75358; identity (3.2) with error 2e-8; (3.2): 1.7536 <= 1.5*3.837; (6.2)+(6.3): 3.1416 <= 6.735; int zeta^al|grad u|^2 = 31.1, 12.6, 6.73, 3.84, 2.25 for al = .1, .25, .5, 1, 2 (al times the integral -> pi as al -> 0);
  int|grad u|^p = 62.1, 11.8, 5.51, 2.37, 0.85 for p = 2.1, 2.5, 3, 4, 6 ((p-2) times the integral -> 2pi as p -> 2). So the ranges al > 0, p > 2 are sharp, as sanity check 1 says.
- e_tests2d.py (own minimizer gl2d.py, unit disc, N = 2): 30 boundary data at eps = 0.05 and 0.025: exp(i d theta) up to d = 64, steps of width down to 0.06, pairs of steps, random phases with amplitude up to 30, exp(iA cos n theta), directions of Gaussian fields; ||g||^2 up to 654. Largest values of Q/(1+||g||^2):
  int V 0.241, int|grad|u||^2 0.535, int|Ju| 0.518, zeta^{1/4} 1.59, zeta^{1/2} 1.02, zeta 0.650, p = 2.5: 1.45, p = 4: 0.373, Theorem B 0.978. No growth with ||g||. Lemma 8: E(B_{7/8})/k^2 <= 2.12.
- f_rings3d.py (N = 3, solid cylinder, axisymmetric, data exp(i phi(z)) with 1 to 4 full turns, L_G(g) = 0): ||g||^2 between 41 and 162, eps = 0.08, 0.04, 0.02. Largest values of Q/(1+||g||^2): int V 0.186, int|grad|u||^2 0.491, int|Ju| 0.479, zeta^{1/4} 1.08, zeta^{1/2} 0.835, zeta 0.593, eps int|grad u|^3 0.547, Theorem B 0.821.
- g_fixed.py (N = 2, unit disc, g fixed, eps = 0.1, 0.05, 0.025, 0.0125; Prop. 1 and Theorem 2 (a), (b)): for g = exp(i d theta), d = 1, 2, 4, int V = 1.562, 3.122, 6.247 (pi d/2 = 1.571, 3.142, 6.283) and int|Ju| = 3.136, 6.284, 12.576 (pi d) at eps = 0.0125, int|grad|u||^2 = 1.74, 3.45, 6.89.
  E({d < eps}) is halved with eps (d = 1: .374, .182, .090, .045), E({d < 4eps}) -> 0 (1.66, .73, .34, .17), as (1.2) says. The weighted energy of Theorem B decreases slowly (4.28 to 3.79; 11.2 to 9.7), in agreement with (1.1). zeta^{1/4} and p = 2.5 grow to finite limits. The same for a step of width 0.5 and for data of degree 1 with an unbounded phase 6 loglog(1/theta).
- j_degree0.py (data of degree 0, Lam(g) = 0; Theorem 2 (d)): minimizers from two starts (harmonic extension, lifting). g = exp(4i cos theta): for eps = 0.1, 0.05, 0.025 the minimizer has a dipole (int V = 3.13, int|Ju| = 6.30), for eps = 0.0125 it has no zero (energy 25.10 against 27.12) and int V = 0.031, int|grad|u||^2 = 0.0006, int|Ju| = 0.020.
  g = exp(6i loglog(1/theta)) (phase in H^{1/2}, unbounded): int V = .764, .547, .360, .226, int|grad|u||^2 = 3.87, 2.45, 1.27, .62, int|Ju| = 3.57, 2.85, 1.97, 1.22, min|u| = .20, .32, .50, .66 for eps = 0.1, ..., 0.0125: slow convergence to 0, as predicted. Two steps +-2pi of width 0.5: the dipole wins down to eps = 0.0125; on the branch without zeros int V = 2.25, .74, .22.
- h_planewave.py: the plane wave (1-eps^2M^2)^{1/2} exp(iMx_1) against [BOS, (3.11)] and against (D2), see finding F1.

## 6. Attempts to break the statements by examples

1. Many lines close together (N = 2: exp(i d theta), d up to 64; N = 3 by adding a variable). All quotients stay bounded, those of int V and of the L^p integrals even decrease when d eps grows. Lemma 8 (E <= Ck^2 inside) is what limits the number of lines per ball: E(B_{7/8})/k^2 <= 2.12 in all runs.
2. Vortex rings (N = 3, L_G(g) = 0): for moderate eps the minimizer has 1 to 4 rings, int V is about (pi/2) times their length; no contradiction with Theorem 2 (d), because the rings disappear when eps is small enough (their energy grows like pi length log(1/eps), the energy of the map without rings stays bounded). See i_rings_limit.py.
   Lemma 10: a ring of radius rho = 2^j eps alone in B_{2r}(x), r = 2^i eps, would give int V about rho. A ring can only be in equilibrium in an outer flow of speed about log(rho/eps)/rho, and (2.2) allows at most the speed C i/r at scale r; so rho/r >= c j/i. This is compatible with the bound i^{-C_7} r and explains why a power of i has to be lost. For N = 2 the lemma is trivial (int V >= c near a zero, r^{N-2} = 1).
3. Dipoles at all scales on dG (sum l_j < infinity, sum l_j log(1/l_j) = infinity): each dipole adds about l_j to ||g||^2 and (pi/2) l_j to int V; its line stays at distance <= C l_j from dG, so it adds only O(l_j) to the integral in Theorem B, although it adds pi l_j log(l_j/eps) to the energy. The example shows that the weight in Theorem B is needed; no contradiction.
4. L_G(g) = 0 and e_eps(g) unbounded (g = exp(i|x|^{-a}) near a point of dG, 1/2 <= a < 1, N = 3): the zeros of w lie at depth about |x|^{1+a}; int_{|w|<1/2} d^{-2} is about int r^{-a} dr < infinity, and the part from d < A eps tends to 0. In agreement with (1.2) and (d).
5. G not simply connected. Solid torus in R^3 with winding number 1 on the meridians: g is smooth, T(g) = 0, but Lam(g) > 0: a closed line in the class of the core is forced, and Lam(g) = pi times the length of the shortest one, the inner equator of dG [Canevari-Orlandi, ARMA 241 (2021), Theorem A and the example in their Section 2]. The line tends to dG, at a distance of order 1/log(1/eps) (heuristic: gain of length against repulsion by the Dirichlet data), so (1.2) is not contradicted. (a), (b) and the first three statements of (d) are true there; the statements with L_G would be false, and they are claimed only for dG simply connected. Annulus (N = 2): Lam(g) = pi|d_1-d_2|. OK
6. Solutions that are not minimizers: nothing is claimed. The proofs use minimality in Lemma 6 (so in (2.1), (2.2), Theorem C, Lemma 10) and in Part I.
7. al -> 0 and p -> 2: the constants must blow up (script c: like pi/al and 2pi/(p-2)); the text does not claim uniformity. OK

## 7. Findings (all minor; none concerns a proof)

F1 (credit, and an opportunity). [BOS, Lemma 3.1, (3.4), and Remark 3.2, (3.11), pp. 329-331] is not mentioned in the text. For ALL solutions and N >= 2 it says
     int_{B_{3/4}} |grad u|^p <= C_p ( eps^{2-p} int_{B_{4/5}} V + 1 )   for p >= 4,   and: "We conjecture actually that inequality (3.11) is true for every p > 2."
   Consequences.
   (a) "New: ... (3) also for N = 3" (line 175) has to be qualified. For p >= 4 the interior estimate is known, given the bound of int V; in a unit ball the harmonic part w of their proof satisfies |w| <= 1 and sup_{B_{3/4}} |grad w|^2 <= C min(1,E), so the term 1 can be replaced by C E, and since E <= C_p eps^{2-p} E/k, (3) for p >= 4 follows from Theorems B and C alone, without Lemma 10. New is the range 2 < p < 4.
   (b) (D2) settles, for minimizers, the inequality conjectured there, with the additional term k^{p-2}E. Such a term is NECESSARY for 2 < p < 4: the plane wave u = (1-eps^2M^2)^{1/2} exp(iMx_1) is a solution with |u| <= 1, V = eps^2M^4/4, and for fixed M and eps -> 0 the left side of (3.11) tends to c M^p, the right side to C_p.
       The same happens for minimizers with data exp(iMx_1) (they converge to exp(iMx_1) for eps -> 0, int V -> 0). So the conjecture is false as printed for 2 < p < 4, for p >= 4 it is a theorem. Checked in h_planewave.py: with M = k the quotient of (3.11) for p = 3 is 50, 996, 11000 for eps = 1e-2, 1e-4, 1e-8; the quotient of (D2) is 0.25.
   This is worth two sentences in the paper: it is the best motivation for (3) and (D2).
F2 (credit). The weight zeta^1 is [BOS, (3.12)]: int_{B_{3/4}} zeta|grad u|^2 <= C( int_{B_{4/5}} V + eps (int V)^{1/2} ) for all solutions, N >= 2. So for al >= 1 (2) follows from the bound of int V in the interior. New in N >= 3 is 0 < al < 1 (al > 3/8 is P178 for N = 3).
   Also the first inequality of (3.2) (test function zeta u, constant 3/2) is the global form of [BOS, (3.2), (3.3)]; cite it.
F3 (credit). The scheme of Lemma 10 (a) (a new modulus tau(|u|)|u| = 1 off the vorticity set, |J u~| <= CV, current = harmonic gradient + part controlled by the vorticity) is [BOS, Sections 4.1, 4.2, (4.7), (4.11)]. New is its quantitative use at one scale (int V < i^{-C_7}r^{N-2}) against clearing-out. One sentence of credit.
F4 (credit, dimension 2). "So the analogues of OP 1 and OP 4 ... hold in every dimension" (line 18) and the paragraph "Known" say nothing about N = 2, where most of the statements are known for fixed g. See Section 8. The headline should say N >= 3, or give the credits for N = 2.
F5 (wording). Theorem 2 (d): "int_G V -> 0" and "|u_eps| -> 1" have to be read for the whole family eps -> 0, not along one sequence eps_n. The proof of (ii) => (i) sums over dyadic values 2^{-n}eps' and needs all of them. One added phrase. (For N = 3, dG simply connected, one sequence is enough, because liminf int V >= c L_G(g) by (c); in general the same follows with O1.)
F6 (constants). J+1 >= k/8 in Theorem C (i) needs k >= 106, that is eps_0 <= 1e-46. This is allowed ("as small as needed"), but a reader who tests numbers will stop here; J+1 >= k/16 for k >= 60, say, or the remark "for eps small" as in ADDENDA A1 helps.
F7 (constants). In (c) the constants depend on G and, for the weights, on al; "independent of g" is right.
F8 (references). For the misprints in the appendix of [BOS] cite Pigati-Stern, arXiv:2204.06491, footnotes 2 and 3 (they found the first slip of Section 4 independently). The second slip (r_0 = 0 for N = 2) concerns only N = 2.
F9 (notation). N is the dimension and N(x,r) = Theta(x,r)/k in Theorem C. Two letters would be better.

O1 (opportunity, not an error: (c) and the last part of (d) in EVERY dimension and for EVERY G). Canevari-Orlandi, "Topological singular set of vector-valued maps, II", Arch. Ration. Mech. Anal. 241 (2021) 1065-1135, arXiv:2003.01354 (text opened: hypotheses (H1)-(H4), Theorem A, Remark 2, (P2), (P3), Section 2) treat a bounded smooth domain in R^{n+k}, n >= 0, and data in W^{1-1/k,k}(dG).
   With k = 2, n = N-2, target circle S^1, f(y) = (1-|y|^2)^2/4 >= dist(y,S^1)^2/4 their Remark 2 says: for every N >= 2, every G and every g in H^{1/2}(dG;S^1)
        e_eps(g) = pi m_G(g) log(1/eps) + o(log 1/eps),   m_G(g) := minimal mass of an integral (N-2)-chain in the class C(G,g) that g determines in the closure of G.   So Lam(g) = pi m_G(g).
   Lower bound of the Jacobian, for every eps and every u in H^1_g(G;R^2), |u| <= 1, smooth in G: by (P3) the level chain S_y(u) belongs to C(G,g) for a.e. |y| < 1, by (P2) it has no mass on dG, and in G its mass is H^{N-2}(u^{-1}(y)) for a.e. y. The coarea formula (|Ju| is the coarea factor, by Cauchy-Binet) gives
        int_G |Ju| >= int_{|y|<1} H^{N-2}(u^{-1}(y)) dy >= pi m_G(g).
   With (a), (b), (3.2) this proves (c) and all equivalences of (d) for every N >= 2 and every bounded smooth G, with m_G(g) in place of L_G(g); for N = 3, dG simply connected, m_G = L_G. Cost: one more citation and five lines. If the author uses it, these lines have to be audited with the text of the paper at hand; the present verdict concerns the statement of the object only.

## 8. Novelty: what stays new for N = 2, N = 3, N >= 4

Sources opened by me: [BOS], [BBM], Monteil-Rodiac-Van Schaftingen (MRV) arXiv:2008.13512 (Theorems 7.1, 7.3, Remark 7.4), abstracts and theorems of Canevari-Fu-Wang arXiv:2605.04442 and 2606.27691, Bourgain-Brezis 2007 (Thm 21), Bethuel-Bourgain-Brezis-Orlandi 2001, Mironescu 1994 (abstract). P181/LIT.md for the rest. Web searches 18:53-19:05 UTC.
MRV, Theorem 7.3 (iii), checked in the text: for g in W^{1/2,2}(dOmega,N) and minimizers, sup_n int( |D dist(u_n,N)|^2/2 + F(u_n)/eps_n^2 ) + sup_t t^2 |{|Du_n| >= t}| < infinity (for a subsequence of any sequence, hence for the whole family). For S^1 they credit the weak L^2 bound to Serfaty-Tice 2008, Prop. 1.3.

| Statement | N = 2 | N = 3 | N >= 4 |
|---|---|---|---|
| Thm 1 (1), int V + int abs(grad abs(u))^2 | known for each fixed g (MRV 2021, Thm 7.3 (iii); smooth g: BBH 1994, Hong 1997; int V also Laurain-Petrides 2024). NEW: only the bound C_G(1+norm(g)^2), uniform in g and eps | P181 (this project) | NEW (interior bounds for fixed g: BOS 2005, Thm 1.1, Prop. 1.3, Cor. 1.4) |
| Thm 1 (1), int abs(Ju) | known for smooth g (Comte-Mironescu 1995, 1996); fixed g in H^{1/2}: follows from MRV and Comte-Mironescu by localization, not stated anywhere. NEW: uniformity in g | P178 (this project) | NEW, also in the interior |
| Thm 1 (2), weights | known for smooth g (Mironescu 1994, Hong 1997); fixed g in H^{1/2}: by localization. NEW: uniformity in g | al >= 1 interior: BOS (3.12); al > 3/8: P178. NEW: 0 < al <= 3/8 | al >= 1 interior: BOS (3.12). NEW: 0 < al < 1, and all al up to the boundary |
| Thm 1 (3), p > 2 | fixed g: follows at once from the weak L^2 bound of MRV and abs(grad u) <= C/eps. NEW: uniformity in g | p >= 4 interior: BOS (3.11). NEW: 2 < p < 4, and p >= 4 up to the boundary | as for N = 3 |
| Theorem B in R^N, Prop. 1 | fixed g: follows from MRV, Thm 7.3 (i), (vi) (strong convergence up to dG away from finitely many points). NEW: the bound C_G(1+norm(g)^2), uniform in g and eps | Theorem B: P181. NEW: Prop. 1 | NEW |
| Thm 2 (a), (b), (d) | nothing essentially new: for simply connected G Lam(g) = pi abs(deg g), the limits are known (BBH, MRV), and e_eps(g) = o(log) means deg g = 0, e_eps(g) = O(1), u_eps -> u_* in H^1(G) (MRV, Thm 7.3 (i)) | NEW. ((a) for int V and int abs(grad abs(u))^2 in the interior: BOS. (d) for e_eps(g) = O(1): easy and known) | NEW |
| Thm 2 (c) | not claimed (known) | NEW (the lower bound of int abs(Ju) is immediate from [BBM, (1.3)]) | not claimed; true and new with O1 |
| Lemma 10, Theorem D | Lemma 10 is trivial for N = 2 (int V >= c near a zero) | NEW as a statement; Theorem D for al = 1/2 is P178 | NEW |

No source was found that contains one of the entries marked NEW. This is a search of limited depth, not a proof of novelty. Nearest relatives: Canevari-Fu-Wang 2606.27691, Theorem C (N = 3, finite fundamental group, so not S^1); Bethuel-Brezis-Orlandi 2001, Prop. 1 (special data, constants depend on M_0); Stern 2021, (A.14), (A.15) (closed manifolds, all solutions, weight zeta^1).

What stays new, in one line per dimension:
- N = 2: of Theorem 1 only the uniformity in g (one constant C_G for all g and all eps); of Theorem 2 nothing.
- N = 3: of Theorem 1 the weights 0 < al <= 3/8, all weights with a bound up to the boundary, and (3) (2 < p < 4 inside, all p > 2 up to the boundary); Theorem 2 (a)-(d); Proposition 1, Lemma 10. Part (1) is P178 and P181.
- N >= 4: Theorem 1 except the interior cases al >= 1 and p >= 4, which follow from [BOS] once int V is bounded; the bound of int V itself without the logarithm of [BOS, Thm 1.1] and up to the boundary; Theorem 2 (a), (b), (d); Theorem B, Proposition 1, Lemma 10, Theorem D.

## 9. Public sentences

ACCEPTED (no vertical bars, for YAML files and the README):

"Extension (audited, not independently reconstructed). Let N >= 3, let G in R^N be a bounded smooth domain, g in H^{1/2}(dG;S^1), and u_eps any minimizer of the Ginzburg-Landau energy with trace g. For all eps in (0,1) the integrals over G of (1-abs(u_eps)^2)^2/(4 eps^2), abs(grad abs(u_eps))^2, abs(Ju_eps) and (1-abs(u_eps)^2)^alpha abs(grad u_eps)^2 (alpha > 0) are at most C (1+norm(g)^2), where norm(g)^2 is the Dirichlet energy of the harmonic extension of g and C depends only on G and alpha; for p > 2 the integral of eps^{p-2} abs(grad u_eps)^p over the points at distance > eps from dG has a bound of the same kind. For fixed g, abs(u_eps) -> 1 strongly in H^1(G) as eps -> 0 if and only if the minimal energy is o(log 1/eps). For N = 2 and fixed g such bounds were known (Bethuel-Brezis-Helein, Mironescu, Comte-Mironescu for smooth g; Monteil-Rodiac-Van Schaftingen for g in H^{1/2}); there only the uniform dependence on g is new."

Optional addition for N = 3, dG simply connected: "For fixed g the lower and upper limits of these integrals over G, as eps -> 0, lie between c L(g) and C L(g), where L(g) is the length of a minimal connection and 0 < c < C do not depend on g; the integral of abs(Ju_eps) is at least pi L(g) for every eps."

Short form for a list: "The bounds of Open Problems 1 and 4 hold for minimizers in every dimension N >= 3, uniformly in g, with all weights (1-abs(u)^2)^alpha, alpha > 0, and all powers p > 2 (audited, not independently reconstructed)."

NOT to be used:
1. "new in dimension 2", "Open Problems 1 and 4 were open in every dimension" (they were posed for N = 3; for N = 2 and fixed g the statements are known).
2. "(3) is new for all p > 2" (p >= 4 inside is [BOS, (3.11)]); "the weights are new for all alpha" (alpha >= 1 inside is [BOS, (3.12)]).
3. "proves (or: disproves) the conjecture of Bethuel-Orlandi-Smets on L^p norms". Correct is: "for minimizers their inequality (3.11) holds for every p > 2 with an additional term log(1/eps)^{p-2} E; for 2 < p < 4 an additional term is necessary".
4. Anything about all solutions. Minimality is used in Part I, Lemma 6, Lemma 10.
5. "lim int V = (pi/2) L(g)" or "lim int abs(Ju_eps) = pi L(g)" as a result: open.
6. "abs(u_eps) -> 1 uniformly", "u_eps -> u_* in H^1(G)" for L(g) = 0 (false in general when e_eps(g) is unbounded).
7. The statements with L(g) when dG is not simply connected (false there, example 5 of Section 6), unless L(g) is replaced by the minimal mass of O1 and that addition is audited.
8. "int V -> 0 along a sequence implies ..." for N >= 4: the proof of (d) covers the whole family eps -> 0 only (for N = 3, dG simply connected, one sequence is enough, by (c)).
9. "independently verified", "independently reconstructed".

## 10. Verdict

| Statement | Verdict |
|---|---|
| Theorem 1 (1), (2), (3), N >= 2 | VALID |
| Theorem 2 (a) | VALID |
| Theorem 2 (b) | VALID |
| Theorem 2 (c) | VALID |
| Theorem 2 (d) | VALID (add "for the whole family eps -> 0", F5) |
| Proposition 1 | VALID |
| Lemma 10 | VALID |
| Theorem D (D1), (D2), (D3) | VALID |
| Theorem B and Theorem C in R^N, Lemmas 6, 7, 8, 11 | VALID |
| The text as a whole (credit, headline, "Known" and "New") | VALID WITH MINOR FIXES: F1-F5 before publication, F6-F9 optional |

Errors in proofs: none found. Gaps: none found. Label: "audited, not independently reconstructed" (I followed the author's route; every step was recomputed, no second proof of the main steps was found by me).
