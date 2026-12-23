# Hostile audit B of the extension of P178 and P181 (all dimensions, weights, limit eps -> 0)

Curated by Paata Ivanisvili

Auditor B, 22 December 2026, begun 18:31 UTC, first verdict 19:27 UTC (Section 10).
Object: `audit/CONSTRUCTOR-frozen-1835.md`, sha256 8a6fdcd1250f658be17c4fb267872974aec67f6ab33aff000fe3cc1a9f9d0b23 (checked). "Line n" means a line of this file.
Base texts, hashes checked: P181/audit/CONSTRUCTOR-frozen-1751.md (930e71ab...), P181/audit/ADDENDA-frozen-1800.md (6c8f22be...), P178/audit/CONSTRUCTOR-frozen-1815.md (b159913a...).
The report of auditor A was not opened before the first verdict was written (time of the first verdict: see the log).
FINAL VERSION, 22 December 2026, 20:21 UTC; Section 15 (version 3 of paper 2) added at 20:39 UTC. Sections 1-10: the extension; Section 11: paper 2 (versions 1 and 2); Section 12: comparison with auditors A and C; Section 13: comparison with the three reconstructions; Section 14: final verdict, label, public sentences; Section 15: version 3 against version 2.
What has changed since the first version (frozen copy: audit/B/AUDIT-EXT-B.first-version.md) is marked "[corrected]". No verdict about a proof has changed.

## Log

- 18:31-18:45 UTC: first complete reading of the object and of the base texts, first derivation of every step; [BOS] lines 1-900 and appendix; [BBM] Sections 1, 2, 10.
- 18:45-18:52: exact exponents, Poincare's formula, radial vortex, two-dimensional tests of uniformity (scripts a, b, c, e).
- 18:52-19:05: rings in three dimensions (script f); SECOND derivation of every step, from the text, without my first notes; this section of the report written.
- 19:05-19:27: third reading of Part I of P181 and of the object against the list of Section 3 (nothing changed); fixed data with eps -> 0 (scripts g, j), rings with eps -> 0 (script i); Canevari-Orlandi 2021 and Monteil-Rodiac-Van Schaftingen 2021 opened again; remark O1; Sections 8-10. FIRST VERDICT, copy in audit/B/AUDIT-EXT-B.first-version.md.
- 19:30-19:56: paper 2, version 1: Prop. 9.1 (source [ABO05] opened), Sections 6, 3, 4, 5 (Section 11.1-11.5); BLIND-LIM.md, Lemma 9. The derivation of Sections 3-5 from the text of the paper is my third one.
- 19:56-20:08: paper 2, version 2: diff and complete reading (11.6-11.9); first part sent 20:08.
- 20:08-20:21: after my verdicts: AUDIT-EXT-A.md, AUDIT-PAPER2-C.md, second reading of BLIND-N.md, BLIND-B2.md, BLIND-LIM.md (Appendix B recomputed), P181/BLIND-B-1.md recomputed; Sections 2-5 of version 2 derived once more; Sections 12-14; corrections in Sections 7-10.
- 20:30-20:39: paper 2, version 3: complete diff against version 2, sources of the new citations ([LR96], [Ste21], [PS23], Villegas) opened, scripts v3_checks.py and fixes_v3.py; Section 15.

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

Every step was derived twice (18:31-18:45 and 18:52-19:05 UTC); a third reading (19:05-19:27) changed nothing. OK means: I derived the statement with all exponents and all constants' dependences.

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
- i_rings_limit.py (N = 3, solid cylinder of height H, data exp(2 pi i z/H) on r = 1, 1 on top and bottom: Lipschitz, L_G(g) = 0, e_eps(g) <= 2 pi^3/H; Theorem 2 (d) for N = 3): H = 1: for eps = 0.2, ..., 0.025 the minimizer has a vortex ring (int V = 3.6, 6.1, 8.1, 8.7), for eps = 0.0125 it has none (energy 61.8 against 68.1 with a ring) and int V drops to 0.18,
  int|grad|u||^2 from 9.7 to 0.007, int|Ju| from 17.7 to 0.12. H = 1.5: ring for eps = 0.2, 0.1 (int V = 6.9), none for eps = 0.05, 0.025 (int V = 0.76, 0.21). H = 2, 3: no ring, int V = 3.1, 1.1, .33, .088 and .96, .34, .098, .026. All quotients to 1+||g||^2 stay below 0.80 across the transition, as Theorem 1 says.
- h_planewave.py: the plane wave (1-eps^2M^2)^{1/2} exp(iMx_1) against [BOS, (3.11)] and against (D2), see finding F1.

## 6. Attempts to break the statements by examples

1. Many lines close together (N = 2: exp(i d theta), d up to 64; N = 3 by adding a variable). All quotients stay bounded, those of int V and of the L^p integrals even decrease when d eps grows. Lemma 8 (E <= Ck^2 inside) is what limits the number of lines per ball: E(B_{7/8})/k^2 <= 2.12 in all runs.
2. Vortex rings (N = 3, L_G(g) = 0): for moderate eps the minimizer has 1 to 4 rings, int V is about (pi/2) times their length; no contradiction with Theorem 2 (d), because the rings disappear when eps is small enough (their energy grows like pi length log(1/eps), the energy of the map without rings stays bounded). Computed in i_rings_limit.py, Section 5.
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
   [corrected: stronger form] The energy may even be O(log 1/eps): with M^2 = log(1/eps) the plane wave has energy about log(1/eps), the left side of (3.11) is about k^{p/2}, and the right side stays bounded for p < 4. Section 3 of [BOS] has no hypothesis on the energy, so this is not excluded there.
F2 (credit). The weight zeta^1 is [BOS, (3.12)]: int_{B_{3/4}} zeta|grad u|^2 <= C( int_{B_{4/5}} V + eps (int V)^{1/2} ) for all solutions, N >= 2. So for al >= 1 (2) follows from the bound of int V in the interior. New in N >= 3 is 0 < al < 1 (for N = 3 the case al >= 1/2 is P178, because zeta <= 1, and the proof of P178 works for al > 3/8).
   Also the first inequality of (3.2) (test function zeta u, constant 3/2) is the global form of [BOS, (3.2), (3.3)]; cite it.
F3 (credit). [corrected; the first version of this report called Lemma 10 new, that was wrong] Lemma 10 is NOT new in substance: for N >= 3 it follows in a few lines from [BBO01, Theorem 3, (III.12)], E(B_dl) <= K( P^{1/3}E + P^{2/3} + dl^N E ), P = int (1-|u|^2)^2/eps^2, together with (2.2) and clearing-out, and with the better exponent 3N/2 (found by auditor A; I read Theorem 3 and derived the exponent again). For N = 2 it is trivial.
   The scheme of the author's first proof (a new modulus tau(|u|)|u| = 1 off the vorticity set, |J u~| <= CV, current = harmonic gradient + part controlled by the vorticity) is [BOS, Sections 4.1, 4.2, (4.7), (4.11)] and [BBO01]. The paper uses the short route and gives the credit.
F4 (credit, dimension 2). "So the analogues of OP 1 and OP 4 ... hold in every dimension" (line 18) and the paragraph "Known" say nothing about N = 2, where most of the statements are known for fixed g. See Section 8. The headline should say N >= 3, or give the credits for N = 2.
F5 (wording). Theorem 2 (d): "int_G V -> 0" and "|u_eps| -> 1" have to be read for the whole family eps -> 0, not along one sequence eps_n. The proof of (ii) => (i) sums over dyadic values 2^{-n}eps' and needs all of them. One added phrase. (For N = 3, dG simply connected, one sequence is enough, because liminf int V >= c L_G(g) by (c); in general the same follows with O1; in version 2 of the paper it is proved for all N >= 2 and all G.)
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
[added] Opened later: Canevari-Orlandi 2021 (arXiv:2003.01354), Alberti-Baldo-Orlandi 2005 (Sections 2.7, 5, 6, 7), Bethuel-Brezis-Orlandi 2001 (Theorem 3, Proposition 1), Stern arXiv:1612.00544 ((5.7), (5.11)), the TeX source of MRV. Second round of web searches (19:11-19:16 UTC) for Theorem 2: nothing found.
MRV, Theorem 7.3 (iii), checked in the text: for g in W^{1/2,2}(dOmega,N) and minimizers, sup_n int( |D dist(u_n,N)|^2/2 + F(u_n)/eps_n^2 ) + sup_t t^2 |{|Du_n| >= t}| < infinity (for a subsequence of any sequence, hence for the whole family). For S^1 they credit the weak L^2 bound to Serfaty-Tice 2008, Prop. 1.3.

| Statement | N = 2 | N = 3 | N >= 4 |
|---|---|---|---|
| Thm 1 (1), int V + int abs(grad abs(u))^2 | known for each fixed g (MRV 2021, Thm 7.3 (iii); smooth g: BBH 1994, Hong 1997; int V also Laurain-Petrides 2024). NEW: only the bound C_G(1+norm(g)^2), uniform in g and eps | P181 (this project) | NEW (interior bounds for fixed g: BOS 2005, Thm 1.1, Prop. 1.3, Cor. 1.4) |
| Thm 1 (1), int abs(Ju) | known for smooth g (Comte-Mironescu 1995, 1996); fixed g in H^{1/2}: follows from MRV and Comte-Mironescu by localization; I did not find it stated. NEW: uniformity in g | P178 (this project) | NEW, also in the interior |
| Thm 1 (2), weights | known for smooth g (Mironescu 1994, Hong 1997); fixed g in H^{1/2}: by localization. NEW: uniformity in g | al >= 1 interior: BOS (3.12); al >= 1/2: P178 (zeta <= 1). NEW: 0 < al < 1/2 (Lemma 10 is needed for al <= 3/8, for 3/8 < al < 1/2 the proof of P178 works) | al >= 1 interior: BOS (3.12). NEW: 0 < al < 1, and all al up to the boundary |
| Thm 1 (3), p > 2 | fixed g: follows at once from the weak L^2 bound of MRV and abs(grad u) <= C/eps. NEW: uniformity in g | p >= 4 interior: BOS (3.11). NEW: 2 < p < 4, and p >= 4 up to the boundary | as for N = 3 |
| Theorem B in R^N, Prop. 1 | fixed g: follows from MRV, Thm 7.3 (i), (vi) (strong convergence up to dG away from finitely many points). NEW: the bound C_G(1+norm(g)^2), uniform in g and eps | Theorem B: P181. NEW: Prop. 1 | NEW |
| Thm 2 (a), (b), (d) | nothing essentially new: for simply connected G Lam(g) = pi abs(deg g), the limits are known (BBH, MRV), and e_eps(g) = o(log) means deg g = 0, e_eps(g) = O(1), u_eps -> u_* in H^1(G) (MRV, Thm 7.3 (i)) | NEW. ((a) for int V and int abs(grad abs(u))^2 in the interior: BOS. (d) for e_eps(g) = O(1): easy and known) | NEW |
| Thm 2 (c), in version 2 for all N and G with Lam(g) | nothing essentially new | NEW (the bound int abs(Ju) >= Lam(g) alone is immediate from [BBM, (1.3)] for simply connected dG, from [ABO05] in general) | [corrected] NEW (the bound int abs(Ju) >= Lam(g) alone follows from [ABO05]) |
| Lemma 10, Theorem D | Lemma 10 is trivial for N = 2 (int V >= c near a zero) | [corrected] Lemma 10: NOT new, a corollary of [BBO01, Theorem 3]. Theorem D: NEW except al = 1/2 (P178) and the known cases al >= 1, p >= 4 | Lemma 10: NOT new. Theorem D: NEW except al >= 1, p >= 4 |

No source was found that contains one of the entries marked NEW. This is a search of limited depth, not a proof of novelty. Nearest relatives: Canevari-Fu-Wang 2606.27691, Theorem C (N = 3, finite fundamental group, so not S^1); Bethuel-Brezis-Orlandi 2001, Prop. 1 (special data, constants depend on M_0); Stern 2021, (A.14), (A.15) (closed manifolds, all solutions, weight zeta^1).

What stays new, in one line per dimension:
- N = 2: of Theorem 1 only the uniformity in g (one constant C_G for all g and all eps); of Theorem 2 nothing.
- N = 3: of Theorem 1 the weights 0 < al < 1/2 and (3) (2 < p < 4 inside, all p > 2 up to the boundary); Theorem 2 (a)-(d); Proposition 1. Part (1) and the weights al >= 1/2 are P178 and P181.
- N >= 4: Theorem 1 except the interior cases al >= 1 and p >= 4, which follow from [BOS] once int V is bounded; the bound of int V itself without the logarithm of [BOS, Thm 1.1] and up to the boundary; Theorem 2 (a)-(d); Theorem B, Proposition 1, Theorem D.

## 9. Public sentences (rewritten for version 2 of paper 2)

ACCEPTED (no vertical bars, for YAML files and the README):

"Second paper (AI-generated, not refereed). Let N >= 3, let G in R^N be a bounded smooth domain, g in H^{1/2}(dG;S^1), and u_eps any minimizer of the Ginzburg-Landau energy with trace g. For all eps in (0,1) the integrals over G of (1-abs(u_eps)^2)^2/(4 eps^2), abs(grad abs(u_eps))^2, abs(Ju_eps) and (1-abs(u_eps)^2)^alpha abs(grad u_eps)^2 (alpha > 0) are at most C (1+norm(g)^2), where norm(g)^2 is the Dirichlet energy of the harmonic extension of g and C depends only on G and alpha; for p > 2 the integral of eps^{p-2} abs(grad u_eps)^p over the points at distance > eps from dG has a bound of the same kind. For fixed g let Lambda(g) be the upper limit of the minimal energy divided by log(1/eps). As eps -> 0 the lower and upper limits of these four integrals lie between c Lambda(g) and C Lambda(g), where 0 < c < C do not depend on g; in particular abs(u_eps) -> 1 strongly in H^1(G) if and only if Lambda(g) = 0. If N = 3 and dG is simply connected, Lambda(g) is pi times the length of a minimal connection. For N = 2 and fixed g bounds of this kind were known (Bethuel-Brezis-Helein, Mironescu, Comte-Mironescu for smooth g; Monteil-Rodiac-Van Schaftingen for g in H^{1/2}); there only the uniform dependence on g is new."

Short form for a list: "The bounds of Open Problems 1 and 4 hold for minimizers in every dimension N >= 3, uniformly in g, with all weights (1-abs(u)^2)^alpha, alpha > 0, and all powers p > 2 (second paper, audited by AI, not refereed)."

The texts of SHEET-TEXT-EXT.md (19:54 UTC): ACCEPTED, with one change in (a), because the constant is not explained there.
  Old: "In bounded smooth domains \(G\subset\R^N\), \(N\ge2\), the integrals over \(G\) of ... are at most \(C(1+\int_G|\nabla w|^2)\)."
  New: "In bounded smooth domains \(G\subset\R^N\), \(N\ge2\), the integrals over \(G\) of ... are at most \(C(1+\int_G|\nabla w|^2)\) for all minimizers and all \(0<\varepsilon<1\), where \(C\) depends only on \(G\) and \(\alpha\)."
  Number of pages (25) and hash: to be checked again for the version that is installed.

NOT to be used:
1. "new in dimension 2" (only the uniform dependence on g is new there), "Theorem 2 is new for N = 2", "Open Problems 1 and 4 were open in every dimension" (they were posed for N = 3).
2. "(3) is new for all p > 2" (p >= 4 inside is [BOS, (3.11)]); "the weights are new for all alpha" (alpha >= 1 inside is [BOS, (3.12)]).
3. "proves the conjecture of Bethuel-Orlandi-Smets on L^p norms". Correct is: "for minimizers their inequality (3.11) holds for every p > 2 with an additional term log(1/eps)^{p-2} E; for 2 < p < 4 plane waves show that it is false without an additional term".
4. Anything about all solutions. Minimality is used in Part I, in the bound for the energy in a ball and, through it, everywhere.
5. "lim int V = Lambda(g)/2" or "lim int abs(Ju_eps) = Lambda(g)" for N >= 3: open. For N = 2 the first one is true (W1), but not to be advertised as new.
6. "abs(u_eps) -> 1 uniformly", "u_eps -> u_* in H^1(G)" for Lambda(g) = 0 (false in general when e_eps(g) is unbounded).
7. Statements with L(g) for N other than 3 or for general dG: only with Lambda(g).
8. "new lemma" for Lemma 10 = Proposition 6.2 (it follows from [BBO01, Theorem 3]); "new inequality" for int abs(Ju_eps) >= Lambda(g) (it follows from [ABO05]).
9. "independently verified", "verified" without the explanation in brackets, "checked by experts". All agents are the same AI model, no human has checked the texts.

## 10. Verdict

| Statement | Verdict |
|---|---|
| Theorem 1 (1), (2), (3), N >= 2 | VALID |
| Theorem 2 (a) | VALID |
| Theorem 2 (b) | VALID |
| Theorem 2 (c) | VALID |
| Theorem 2 (d) | VALID (in version 2 of the paper even with one sequence, F5) |
| Proposition 1 | VALID |
| Lemma 10 | VALID |
| Theorem D (D1), (D2), (D3) | VALID |
| Theorem B and Theorem C in R^N, Lemmas 6, 7, 8, 11 | VALID |
| The text as a whole (credit, headline, "Known" and "New") | VALID WITH MINOR FIXES: F1-F5 before publication, F6-F9 optional |

Errors in proofs: none found. Gaps: none found. Label of the first version of this report: "audited, not independently reconstructed" (I followed the author's route; every step was recomputed, no second proof of the main steps was found by me).
[corrected] After the comparison with the three reconstructions (Section 13) the label is the one of Section 14. F1-F5 and F8 are done in paper 2; F6, F7, F9 have no object any more, because the proofs were rewritten.

## 11. Paper 2 as printed

Object: `p181-ginzburg-landau-minimizers-all-dimensions.tex`, 23 pages, sha256 96436e8d18149a3cc51171db9c2a5ea212120cd6a8c0fcc157f27ac4eb82907f (versions/v1.tex, on the machine since 19:35 UTC; frozen copy audit/B/paper/frozen-v1-96436e8d.tex). At 19:33 I had frozen the state of 19:32 (be229b7b86bb..., audit/B/paper/frozen-1945.tex). The two texts differ only in two sentences of Section 1 (dimension two; "for N=2 the points named above").

### 11.1 Section 9.3, Proposition 9.1 (verdict written 19:36 UTC, before BLIND-LIM.md was opened)

Source: Alberti-Baldo-Orlandi, Indiana Univ. Math. J. 54 (2005) 1411-1472, text of cvgmt.sns.it/paper/1333 (version of 10 October 2005), Sections 2.7, 5, 6, 7 read with the proofs.
- Setting of Section 5: "we assume that n >= 1 and Omega is a bounded Lipschitz domain"; currents on R^{n+k}. With k = 2, n = N-2 this is N >= 3, every bounded smooth domain G, no condition on the topology of G or of dG. F_eps = int |Du|^k/k + W/eps^2 with W = (1-|y|^2)^2/4 (it satisfies (2.2)) is E_eps; beta_2 = alpha_2 = pi; W^{1-1/k,k} = H^{1/2}.
- (2.5): u in W^{1,k}(Omega;R^k), rho bounded and continuous; rho = 1 gives int_G |JU| = int_{R^2} mass(M_y(U)) dy, |JU| = euclidean norm of du_1^du_2 = (1.2) of the paper. OK
- Prop. 5.3: v in W^{1-1/k,k}(dOmega;R^k), u, u' in W^{1,k} with trace v: M_y(u) ~ M_y(u') in the closure of Omega; if v has values in S^{k-1}: M_y(u) ~ M_y'(u) for |y|, |y'| < 1. "Regular" level sets, so for a.e. y. OK
  Own proof of what is needed (a.e. y): (1) extend U, U' by one map of W^{1,2} outside G, h(x,t) = tU+(1-t)U'; Jh is in L^1, so for a.e. y M_y(h) is a rectifiable current of finite mass without boundary in 0 < t < 1; its projection N to R^N satisfies dN = M_y(U)-M_y(U'), and N lives in the closure of G, because outside G the current M_y(h) is a product with the t-axis and projects to 0. (2) Take U' = f(U) with a diffeomorphism f of R^2, f = id for |z| >= 1, f(y) = y': same trace, M_y'(f(U)) = M_y(U).
- Cor. 5.6: for every countable sequence of (almost) minimizers with trace v a subsequence has eps-energy densities / |log eps| -> beta_k |M| as measures on R^{n+k}, M of minimal mass in the class of M_y in the closure of Omega. All these measures live in the compact set closure(G), so e_eps(g)/log(1/eps) -> pi mass(M) = pi m(g) (this is also stated in the proof). The number m(g) does not depend on the subsequence, so the whole family converges. OK
- M_y(U) is itself a competitor in the definition of m(g) (rectifiable, support in the closure of G, no mass on dG), so mass(M_y(U)) >= m(g) for a.e. |y| < 1 and int_G |JU| >= pi m(g) = Lambda(g). OK
Not checked by me: Sections 3, 4 and 9 of [ABO] (Theorem 9.6, maps with prescribed singularities), which the proofs in Sections 6 and 7 use.
VERDICT: Proposition 9.1 VALID. YES: Theorem 2 (c), (d) may be stated for all N >= 3 and all bounded smooth G with Lambda(g) in place of pi L_G(g).

Wording (cosmetic). Old: "all currents $M_y(U)$ with $U\in H^1_g(G;\R^2)$ and $|y|<1$ are cobordant". New: "all currents $M_y(U)$, where $U\in H^1_g(G;\R^2)$ and $y$ is a regular value of $U$ with $|y|<1$, are cobordant" (almost every y is regular in the sense of [ABO, Section 2.7]).
Shorter proof of (9.1), if wanted: [ABO, Theorem 5.5(ii)] with u = U and M = M_y(U) gives, for a.e. |y| < 1, maps with trace g and energy (pi mass(M_y(U))+o(1)) log(1/eps). So Lambda(g) <= pi mass(M_y(U)); integrate over |y| < 1 and use (2.5). This needs neither Proposition 5.3 nor the number m(g). Corollary 5.6 is needed only for the existence of the limit.
N = 2: Lambda(g) = pi |deg g| (total degree) by [MRV21, Theorem 7.3], and int_G |JU| >= |int_G U_{x1}^U_{x2}| = pi |deg g| for all U in H^1_g. So (9.1) holds for N = 2, too.
Consequences printed after Proposition 9.1 (two-sided bounds; one sequence is enough; solid torus; mean value of the potential): checked, right.

### 11.2 Lemma 9 of BLIND-LIM.md (Section 8.2)

Statement: Lambda(g) <= C int_{|u|<3/4} |grad u|^2 for every u in H^1(G;R^2) with |u| <= 1 and trace g; C absolute; every N >= 2 and every bounded smooth G. I had my own derivation (same idea) before I read the text. Line by line:
- Map: P_a(z) = a + min(1,|z-a|/t)(p_a(z)-a), p_a(z) = point of S^1 on the ray from a through z, |a| <= 1/2, 0 < t <= 1/4. |P_a| <= 1; |P_a| = 1 for |z-a| >= t; P_a(z) = z for |z| = 1 (there |z-a| >= 1/2 > t). OK
- Lipschitz constant: with w = (z-a)/|z-a| and s = (1-(a.w^perp)^2)^{1/2} the exact value for |z-a| > t is (s-a.w)/(s|z-a|) <= (1+|a|)/|z-a| <= 3/(2|z-a|), and for |z-a| < t it is at most 2/t. OK, also for |z| near 1 and for z near a. (Numerically the largest value of lip P_a(z) max(|z-a|,t) is 1.593; audit/B/paper/lemma9.py, .txt.)
- Chain rule: P_a is Lipschitz (t fixed), so P_a o u is in H^1, and |grad(P_a o u)| <= lip P_a(u(x)) |grad u(x)| a.e. (absolute continuity on almost every line; no differentiability of P_a is needed). OK
- Trace: F Lipschitz, u_n smooth, u_n -> u in H^1: F o u_n is bounded in H^1 and converges to F o u in L^2, so weakly in H^1; the traces converge in L^2(dG). So the trace of P_a o u is P_a o g = g. OK
- Average over |a| <= 1/2: max(|z-a|,t)^{-2} has mean <= 4+8 log(3/(2t)) for all |z| <= 1 and <= 16 for |z| >= 3/4 (|z-a| >= 1/4 >= t). The potential is 0 for |z-a| >= t and <= 1/(4t^2) for |z-a| < t, a set of a of relative measure <= 4t^2: mean <= |G|. OK
- Measurability in a: the bound (3/2)^2.../max(|u(x)-a|,t)^2 |grad u(x)|^2 + 1_{|u(x)-a|<t}/(4t^2) is a Borel function of (x,a); so for every t there is an a(t) for which its integral is at most the mean. Measurability of a -> E_t(P_a o u) is not needed. OK
- Limit: e_t(g) <= C int_G |grad u|^2 + (C+9 log(5/(4t))) int_{|u|<3/4} |grad u|^2 + |G| for EVERY t in (0,1/4]. Divide by log(1/t), upper limit for t -> 0; u is fixed. No special sequence is needed. Result: Lambda(g) <= 9 int_{|u|<3/4} |grad u|^2. OK
VERDICT: Lemma 9 VALID, with C = 9. With u = u_eps: Lambda(g) <= 9 (16/7)^alpha int_G zeta^alpha |grad u_eps|^2 for every eps in (0,1) and every alpha > 0.
Consequence with Theorem 2 (a), (b), for all N >= 2 and all G: c Lambda(g) <= liminf Q_eps <= limsup Q_eps <= C Lambda(g) for the three quantities of (b), where c depends only on N and the exponent (not on G) and C also on G; and each of (ii), (iii), (iv) along ONE sequence eps_n -> 0 implies Lambda(g) = 0.
What Lemma 9 does not give: a lower bound for int |Ju_eps|. For this one needs Proposition 9.1 (N >= 3), the degree (N = 2), or the next point.

### 11.3 Opportunity O2: the Jacobian as a fourth quantity in Theorem 2 (b)

BLIND-LIM.md, Section 8.1, Lemma 8 (written for N = 3). I checked it in R^N, N >= 2: there are K_J, c_J > 0 (depending on N) with int_{B_{K_J eps}(y)} |Ju| >= c_J eps^{N-2} if u is a minimizer in B_{2K_J eps}(y) and |u(y)| <= 1-sigma_0.
Proof. If not, there are minimizers w_n of E_1 in B_{2n}, |w_n(0)| <= 1-sigma_0, int_{B_n} |Jw_n| <= 1/n. A subsequence converges in C^2_loc to an entire solution w with |w| <= 1, |w(0)| <= 1-sigma_0, Jw = 0 and E_1(w;B_R) <= C R^{N-2} log^2 R by (4.6). j = w ^ grad w is bounded, dj = 2Jw = 0, div j = w ^ Delta w = 0: every component is harmonic, so j is constant, and |j|^2 |B_R| <= 2E_1(w;B_R) gives j = 0. w is not identically 0 (energy |B_R|/4). On a ball where w does not vanish, grad(arg w) = j/|w|^2 = 0, so w.nu = 0 there with a constant unit vector nu, and h = w.nu solves -Delta h = (1-|w|^2)h, so h = 0 everywhere (unique continuation). So w = f nu' with f real, -Delta f = f(1-f^2), |f| <= 1. Modica (1985): |grad f|^2/2 <= W(f) = (1-f^2)^2/4. Pohozaev: R int_{dB_R}(e_1-|d_nu f|^2) = int_{B_R}((N-2)/2 |grad f|^2+N W) >= (N-1) E_1(f;B_R). So R^{1-N} E_1(f;B_R) is nondecreasing, E_1(f;B_R) >= R^{N-1} E_1(f;B_1) with E_1(f;B_1) > 0. This contradicts the bound C R^{N-2} log^2 R. QED
Use: in the proof of (7.3) Lemma 6.3 is used only for L eps^{N-2} <= C int_{B_{5/8}} |grad|u||^2 1_{...}. With the lemma above also L eps^{N-2} <= C int_{B_{5/8}} |Ju|. So (7.3) holds with |Ju| in place of |grad|u||^2 1_{...}, and (8.5) gives int_G V_eps(u_eps) <= C int_G |Ju_eps| + o(1), C = C(N). With (8.3) and (b): any two of the FOUR quantities satisfy Q_eps <= C Q'_eps + o(1), for all N >= 2 and all G, C depending only on N and the exponents. Then (c) (with Lambda(g)) and (d) with (vi) hold for all N >= 2 and all G without [ABO] and [BBM04]; these are needed only for the sharp bound int |Ju_eps| >= Lambda(g) and for (v).

Attribution of 11.2 and 11.3: Lemma 9, Lemma 8 and "four comparable quantities" are by the reconstructing agent (BLIND-LIM.md, Sections 8.1 and 8.2; bc-4eaea8b5). My part: the check; the version of Lemma 8 for all N >= 2; unique continuation in place of analyticity; the place where it enters (7.3) and (8.5); the explicit constant 9 in Lemma 9.

### 11.4 Section 6 (verdict written 19:50 UTC, before I saw anything of the second reader of this section)

Lemma 6.1, line by line.
- P = 0: zeta = 0 and grad u = 0 by (2.2). beta = P^{1/6}/4 <= 1/4. |grad u| <= C/eps in B_{3/2} (distance 1/2 >= eps). OK
- Step 1. f-1 = chi(1-t)/t <= 2 beta/(1-2 beta) <= 4 beta; |f'| <= (2/beta) 4 beta + 4 = 12; f = 1 near t = 0, so f(|u|)u is smooth. (f^2-1) <= 4 beta (2+4 beta) <= 12 beta. omega = 2 d_l u' ^ d_n u'; it vanishes also on {|u| = 1-beta}, since f and f' agree there with 1/t and -1/t^2. On {|u| < 1-beta}: zeta >= 2 beta-beta^2 >= beta, eps^{-2} <= 4 beta^{-2} V. OK
- Step 2. d_n phi + b_n = mean of int_0^1 d/dt( t j'_n(y+t(x-y)) ) dt = j'_n(x). z = (1-t)y+tx lies in B_1 (convex), dz = (1-t)^N dy, |x-y| = |x-z|/(1-t), 1-t >= |x-z|/2: kernel <= C |x-z| (|x-z|/2)^{-N}/N. Square: int |x-z|^{1-N}|x-z'|^{1-N} dx = C|z-z'|^{2-N} converges for N >= 3. (2.9) in B_1(z), which lies in B_2; outside of it the kernel is <= 1 and P <= E. |b|^2_{L^2} <= C (E/beta^2)(P/beta^2). OK
- Step 3. j = grad phi - F, F = j'-j-b; |F|^2_{L^2} <= C(beta^2+beta^{-4}P)E = C P^{1/3}E with beta = P^{1/6}/4 (beta^{-4}P = 256 P^{1/3}). div j = 0, so Lap phi = div F; phi_1 with |grad phi_1|_{L^2} <= |F|_{L^2}; H harmonic, |grad H|^2 subharmonic: factor delta^N. OK
- Step 4. int zeta^2 = 4 eps^2 P <= P; level beta' = P^{1/3}: |{zeta > beta'}| <= 4 eps^2 P/beta'^2; so int zeta|grad u|^2 <= 2P^{1/3}E + C P^{1/3}. (2.3) splits |grad u|^2; on {|u| < 1/2}: |grad u|^2 <= C eps^{-2} <= C V. P <= P^{1/3}. OK
  Only the equation and |u| <= 1 are used, no minimality.
Proposition 6.2. N = 2 trivial. N >= 3: B_{2r}(x) in B_{3/4}; (4.6) at 2r <= 1/16 gives E <= C i^2; (a) of Theorem 2.1 at radius delta r >= eps (x itself is the point with |u| <= 1-sigma_0): Theta >= eta_0 log(delta_1 2^i i^{-1/2}) >= (1/2) eta_0 (log 2) i for i >= i_0(delta_1). Lemma 6.1 with delta <= 1/2: Theta(x,delta r) <= C(delta^2+delta^{2-N}P^{1/3}) i^2 = C delta_1^2 i + C delta_1^{2-N} i^{1+N/2} P^{1/3}. Choice delta_1, then i_0. P >= c i^{-3N/2}. OK
Lemma 6.3. (2.8) with 2K_0 eps <= 1/16; measure of {|u| < 1-sigma_0/2} at most C K_0^{-2} log^2(2K_0)|B|; Poincare in L^1 for a function that vanishes on half of B; Cauchy-Schwarz: >= (c eps^{N-1}/K_0)^2/(C (K_0 eps)^N). OK
VERDICT Section 6: VALID, no fix.

### 11.5 Sections 3, 4, 5

Section 3.
- Proposition 3.1 is quoted from [GL1, (4.28)] (number checked by compiling the first paper; also Sections 4.1-4.6, Lemma 4.4, Lemma 2.3). I read [GL1], Sections 4.1-4.6, once more with N in place of 3 and with an arbitrary admissible v_0: Step 1 (T is divergence free in every dimension); U = u conj(v_0) uses only v_0 in H^1, locally Lipschitz, |v_0| <= 1, trace g; the thin layer uses |u-Ub| <= 1-|b|^2 and V(v_0); Lemma 4.2, 4.3 and the projections live in the target disc; Lemma 4.4 averages sum_j (e.d_jW)^2, any number of variables; Step 4 uses [GL1, (4.1)] for the surfaces; Step 5 is one-dimensional in z. The final coefficient decreases with C_*, so every larger C_* is allowed; the constants C of Steps 4 and 5 do not depend on C_*. The six bullets are right.
- Lemma 3.2, 3.3: OK (the set of a with value <= mean has positive measure, so the a.e. condition can be satisfied as well).
- Proposition 3.4: s = log(h/eps); Z <= s Z'/gamma + R; (3.6); (3.7): log(2+t) <= 2 max(1,log t) (t = e: 1.55 < 2; t >= e: 2+t <= t^2), Fubini with factor 2; Y(T) <= 2T kappa, second term <= 2T kappa; Z(T) <= C(E+T kappa). (3.4): first term C(k^{-gamma}E + T^{1-gamma} kappa); C_1X(s_*) once on the right, twice on the left. (3.5): factor gamma/(gamma-1) for both terms: Z(T)/T (1+1/(gamma-1)) = Z(T)/T gamma/(gamma-1). All recomputed. OK
- Theorem 3.5, Proposition 3.6: OK (E k^{-gamma} <= C(g) k^{1-gamma} -> 0).
Section 4.
- Lemma 4.1: the two definitions agree at |y| = r'; shell energy <= C eps int_{dB_r} e; (4.2): ray integral of min(eps^{-2},delta^{-2}) is 2/eps; (r/t)^{N-1} <= (8/3)^{N-1}; inner part with |b| < 5/8, |f| < 3/4 on half of the sphere. OK
- Lemma 4.2: kernel derivatives C s^{-N}, vanishing integrals; min(a,b)^2 <= a^{2-q}b^q; split at s = 1/M gives M/(q-1)+M. (4.4) OK by Jensen, t/2 < s < t, s >= 4 eps.
- Lemma 4.3: A <= |u|_{L^2}|grad_tau u|_{L^2} (Cauchy-Schwarz in the spherical harmonic expansion, l <= (l(l+N-2))^{1/2}); differential inequality; alternative F > k^2/eps excluded by F(15/16) <= C/eps^2. (4.6) by scaling with R = 8t/7 <= 8/35. OK
Section 5.
- Case E <= c_1 k: 2^{N-2} 2^{-N} = 1/4; (a) at radius 1/2, (b) at radius 1/4, (2.5) at radius 1/8. OK
- Proposition 5.2: (i) t_i >= 2 rho_b, last term C eps k^2/(k eps^{1/4}) <= C eps^{1/2}; maximal theorem in L^{4/3}. (ii) C 2^{i-l}; cubes. (iii) J+1 >= ck. OK
- Proof of Theorem C: outside S: C eps k^4 <= C <= CE/k (E > c_1 k). In S: eta_1 = 3 eta_0/4; telescoping over n >= ck disjoint factors 4; Theta(4r)-Theta(r) <= C s Theta(r); B_{rho_b}(x) in B_{2 rho_b}(y); covering lemma with finitely many radii, no measurability needed. OK
VERDICT Sections 3, 4, 5: VALID, no fix.

From here on the object is VERSION 2: /home/ubuntu/work/build/p181ext/versions/v2.tex, sha256 6a34d45abceb8813ba96755e8462e452f80d38a13155613c7afbeb819dbcfda9, 25 pages (frozen copy audit/B/paper/frozen-v2-6a34d45a.tex; my own build: 0 errors, 0 undefined references, 0 overfull boxes). Numbers (8.4) etc. are those of version 2.
Sections 3, 4, 5 are the same text as in version 1. In Section 6 only "|grad u| <= C/eps in B_{3/2}" has changed (Lemma 6.1). So 11.4 and 11.5 hold for version 2: VALID, no fix.

### 11.6 Section 8 (written 20:10 UTC; every step derived)

- 8.1, covering. |x-x_i| <= (r(x)+r_i)/10 by maximality; r is Lipschitz with constant 1/2, so r(x) <= (21/19) r_i and |x-x_i| <= (4/19) r_i < r_i/2. In B_i: d(x_i) = 2r_i, so r_i < d < 3r_i. Overlap: d(z)/3 < r_i < d(z); disjoint balls of radius >= d(z)/30 in a ball of radius (1+1/10)d(z): at most 33^N. log(2+d/eps) <= log(2+3t) <= 3 log t for t = r_i/eps >= 2 (t = 2: 8 = 8; the derivative of t^3-3t-2 is positive for t > 1). (8.1) OK
- 8.2, Proposition 8.1. {d < A eps}: the weight is >= 1/log(2+A), A depends on N only; eps^{p-2}|grad u|^p <= C_p |grad u|^2 on {d > eps}. Interior: Theorem 5.1 is stated for all eps <= R/2, so it can be used in B_{3/8}(x), |x| <= 5/8; (k eps)^{2 alpha} E and (k eps)^{p-2} E are <= CE/k. Scaling: all integrals scale like r^{N-2}, for (7.2) eps^{p-2}|grad u|^p dx does. (8.2) OK
  (8.3), first inequality: psi u is in H^1_0 (zeta in H^1_0 and bounded, u bounded); test function psi = zeta; |grad zeta|^2 = 4|u|^2|grad|u||^2; 4X <= 2Z, so X <= Z/2, where X = int |u|^2|grad|u||^2, Z = int zeta|grad u|^2; adding int zeta|grad|u||^2 <= Z gives 3/2. OK
  (8.3), second inequality: |grad zeta|^2/(8a) = |u|^2|grad|u||^2/(2a); arithmetic-geometric mean: (1/2)(a X^2+(a+|u|^2/a)Y^2) >= (a^2+|u|^2)^{1/2} XY with X = |j|/|u|, Y = |grad|u||; a^2+|u|^2 = 1+tau >= 1. Test function a-tau^{1/2}, bounded and in H^1_0 (Lipschitz function of zeta for tau > 0), <= zeta^{1/2}. int |grad zeta|^2/(2a) <= 2 int zeta^{1/2}|grad u|^2, a quarter of it is (1/2) int zeta^{1/2}|grad u|^2. OK
- Remark 8.2. 1-|w| is in H^1_0(G); on {|w| < 1/2}: (1-|w|)^2 >= 1/4; Poincare. All later estimates are homogeneous. OK
- 8.3, Theorem 2 (a), (b). The logic for FOUR quantities is complete: every Q' is >= c int V - o(1) by (8.5) (for int|grad|u||^2 and the weights through M_eps, for int|Ju| directly), and every Q is <= C int V + o(1) by (8.4) and (8.3) (int|Ju| with alpha = 1/2, int|grad|u||^2 with alpha = 1). |Ju| scales like V, so (7.3) can be used in B_i with mu = |Ju|. (8.4): (k_i eps_i)^{2 alpha} <= delta_alpha(A)/log t. (8.5): lambda 33^N = 1/2, int_G V is finite and is absorbed. Order: lambda (from N), A, then eps -> 0, then A -> infinity. The constants depend on N and the exponents only; G enters only the o(1). OK
VERDICT Section 8.1-8.3: VALID, no fix.

### 11.7 Section 1 and abstract (every historical sentence compared with the source)

- Theorem 1: the same statement as in the frozen text (constants C_G, C_{G,alpha}, C_{G,p}; all eps in (0,1), all minimizers). Theorem 2: (a) the same; (b) four quantities instead of three (new, proved); (c) Lambda(g) instead of pi L_G(g), all N >= 2, all G, plus int|Ju_eps| >= Lambda(g) for every eps; (d) (iv) and "one sequence is enough" are additions, (vi) only for N = 3 and simply connected dG. Everything that is stated is proved in Section 8.
- Novelty sentence and abstract agree with the table of Section 8 of this report: Theorem 1 new for N >= 4; for N = 3 only (1.5) and alpha < 1/2; for N = 2 only the uniform dependence on g; Theorem 2 new for N >= 3. The abstract claims nothing else as new and names Bethuel-Brezis-Helein, Mironescu, Comte-Mironescu and Monteil-Rodiac-Van Schaftingen for N = 2. It says "answered in a first paper" for the two open problems. OK
- Confirmed in the sources: [BBM04] Section 10, (1.3), pp. 1-2 (example), Theorems 2, 3, 6, 9, (5.4), (6.11), Remark 9.3; [BOS05] Theorem 1.1, Proposition 1.3, Corollary 1.4, (3.3), (3.11), (3.12), p. 320; [ABO05] Corollary 5.6 (also int V = o(log 1/eps)), Remark (iv) after Theorem 1.1 with footnote 3; [BBO01] Theorem 3, Proposition 1, (10); [MRV21] Theorem 7.3, Proposition 6.2, Definition 3.3, the credits to Sandier and to Serfaty-Tice; [LP24] (3.2); [BB07] Theorem 21; [Mod85] Theorem II (the gradient bound; Theorem I is the Liouville theorem; first two pages read, 20:00 UTC).
  Compared with P181/LIT.md only, where the full text is marked as seen: [Hon97] Theorem B, [Bre94] pp. 229-230, 234, Theorem 7. Second hand, and declared as such in the paper: [BBH94], [Str93], [Str94], [San98]. [Mir94], [CM95], [CM96]: first pages and reviews.
- "This energy is not controlled by ||g||" is right: for the boundary values of the Moebius maps (z-a)/(1-az), a -> 1, the seminorm is constant and the energy of the best extension with values in S^1 to a fixed collar tends to infinity (like 2 pi log(1/(1-a))).
- Idea of the proof (Section 1.4): agrees with the proofs.
VERDICT Section 1 and abstract: VALID WITH MINOR FIXES W2-W8 (11.9). No statement about novelty goes beyond what this report allows.

### 11.8 The new parts of version 2

- Lemma 6.4 (lem:coreJ) = my proof of 11.3, written out; no difference in substance. Checked again, line by line: negation with K_1 = n, c_4 = 1/n; 8n eps_n <= 1/4 and 11/16+1/4 < 1; (4.6) is stated for centres in B_{3/4} and C_4 eps <= t <= 1/5 and is used at t = R eps_n <= 1/32, R >= C_4; Theta(y,R eps) = R^{2-N}E_1(w;B_R). |j|^2 <= |grad w|^2 <= 2e_1. w is not 0, because E_1(0;B_R) = |B_R|/4. Unique continuation for -Lap w_2 = (1-|w|^2) w_2 with a bounded smooth potential. Modica with F(t) = (1-t^2)^2/4 >= 0, Lap f = F'(f), f bounded and entire: |grad f|^2 <= 2F(f), that is, |grad f|^2/2 <= V_1. T_ii = N e-|grad w|^2 = (N-2)e+2V >= (N-1)e. For N = 2: E_1(B_R)/R is nondecreasing against C log^2 R. VALID.
  (I am not an independent reader here; bc-9b9f15c2 reads 11.3.)
- Theorem 7.1, (7.3), with two functions mu. The only place where mu enters is L eps^{N-2} <= C int_{B_{5/8}} mu(u). The balls B_{2^{i_2} eps}(x_l) are disjoint, 2^{i_2} >= max(K_0,K_1), so the smaller balls are disjoint, too; x_l in B_{9/16}, radius <= 1/32, so they lie in B_{19/32}. K_0 eps, K_1 eps <= 2^{i_2} eps <= 1/32 as the two lemmas demand. C_lambda depends on N and lambda (through 2^{i_2}). VALID.
- Lemma 8.3 (lem:lower). Lemma 2.2 with A = G, W = U, delta = 1, t for eps, kappa = t: mean of E_t(U_a) <= C int|grad U|^2 + C log(2+1/t) int_{|U|<1/2}|grad U|^2 + C|G|; the potential of pi_a^t lives on {|U-a| < t}, inside {|U| < 1/2} for |a| < 1/4, t <= 1/8. pi_a^t is the identity on S^1 and Lipschitz, so U_a has the trace g. For EVERY t: e_t(g) <= mean. Division by log(1/t), U fixed. VALID. It is shorter than Lemma 9 of BLIND-LIM.md (no measurability question, constants from Lemma 2.2).
- Proposition 8.4 (prop:ABO). N >= 3: see 11.1; the regular values are now mentioned, the wording is right. N = 2: int_G U_{x1}^U_{x2} = pi D for all U in H^1_g(G) (it depends only on the trace, and it is continuous in H^1); so int|JU| >= pi|D|. MRV Theorem 7.3 (ii), (vi) with N = S^1: the coefficient of the logarithm is the infimum of pi sum d_i^2 over sum d_i = D, which is pi|D| (d_i = +-1). It is proved there for bounded Lipschitz domains, not only simply connected ones. VALID. (The arXiv version of [MRV21] prints pi|d|^2 in the example after Definition 3.3; with their own definition it is pi|d|.)
- N = 3, direct proof of pi L_G(g) <= int|JU|: Phi(x) = min_y(phi(y)+d_G(x,y)) extends phi, is 1-Lipschitz for d_G, so |grad Phi| <= 1 a.e.; |H| = 2|JU|. VALID.
- 8.5, proof of (c). On {|u| < 1/2}: 1 <= (4/3) zeta. Lemma 8.3 needs U smooth in G; u_eps is smooth in G. (8.8): Lambda(g) <= C int zeta|grad u|^2 <= C Q_eps+o(1); C from N and alpha. VALID.
- 8.5, proof of (d). (1-|u|)^2 <= zeta^2 = 4 eps^2 V. (iii) along eps_n gives int|grad|u||^2 -> 0 along eps_n, a quantity of (b). (8.8) along eps_n: Lambda(g) <= o(1). This uses (b) for the whole family, which is proved; only the hypothesis is along a sequence. VALID.
- 9.3 (solid torus). T(g) = 0 because g is smooth; almost every meridian disc has the trace g with degree one, so int over the disc of |JU| >= pi; Fubini. VALID, but see W4.
- 9.4 (mean value of the potential). e_t(g) <= e_s(g)+(s^2/t^2-1)v(s): V_t = (s/t)^2 V_s. OK. For t > s: e_t <= e_s. For t < s: 0 <= e_t-e_s <= (s^2/t^2-1)e_s(g): locally Lipschitz. Derivative at s: t up to s gives (e_t-e_s)/(t-s) >= -(s+t)v(s)/t^2 -> -2v(s)/s, t down to s gives <=. So e' = -2v(s)/s wherever e is differentiable, for EVERY minimizer u_s; hence v is measurable up to a null set and (9.1) holds. (9.2) and the two mean values follow by division (the second one needs the existence of the limit, Proposition 8.4). VALID, but the last sentence can be improved: W1.
- Provenance. The statements about the three reconstructing agents agree with the headers of BLIND-N.md, BLIND-B2.md, BLIND-LIM.md and of the three earlier texts (P181/BLIND-B-1.md, P181/BLIND-C-2.md, P178/BLIND-D-1.md), also those about hints. The attribution of Lemmas 8.3 and 6.4 is right. The placeholder "[Sentences on the two audits of this paper: to be inserted.]" has to be replaced before publication.
VERDICT, new parts: VALID; one improvement of substance (W1).

### 11.9 List of fixes for version 2 (exact texts)

All old texts were found exactly once in the frozen file by a script (audit/B/paper/fixes_v2.py, output fixes_v2.txt); the file with all new texts compiles (0 errors, 25 pages). A diff that can be applied directly: audit/B/paper/v2-fixes-B.diff.
W1 is the only point of substance (a statement that is too weak, not wrong). W3, W4, W6 make a sentence literally true. W2, W5, W7 are wording. W8 is a missing credit. W10 is optional. No fix touches a proof.

W1 (end of 9.4, and question 1 of 9.6). For N = 2 the potential energy itself converges.
  Proof. By [MRV21, Theorem 7.3 (vi)] e_eps(g)-Lambda(g)log(1/eps) -> W_min along a subsequence of every sequence, and W_min does not depend on the sequence; so the whole family converges. Put t = (1+h)s in the first inequality of 9.4: -Lambda(g)log(1+h)+o(1) <= ((1+h)^{-2}-1)v(s), so limsup v(s) <= Lambda(g)log(1+h)/(1-(1+h)^{-2}) -> Lambda(g)/2 for h -> 0. Put t = (1-h)s: liminf v(s) >= Lambda(g)log(1/(1-h))/((1-h)^{-2}-1) -> Lambda(g)/2. QED (Numerically, Section 5 above: int V = 1.562, 3.122, 6.247 for degree 1, 2, 4 at eps = 0.0125; pi d/2 = 1.571, 3.142, 6.283.)
  The same argument shows for every N: int V converges if and only if e_eps(g)-e_{t eps}(g) -> Lambda(g)log t for every t > 1.
  Old: "We do not know whether $\int_GV_\eps(u_\eps)$ itself converges."
  New: "If $N=2$, then $\int_GV_\eps(u_\eps)$ itself converges to $\frac12\Lambda(g)$. Indeed, by \cite[Theorem~7.3(vi)]{MRV21} the difference $e_\eps(g)-\Lambda(g)\log(1/\eps)$ converges as $\eps\to0$. We use the first inequality of this section with $t=(1+h)s$ and with $t=(1-h)s$, and let first $s\to0$ and then $h\to0$. For $N\ge3$ we do not know whether $\int_GV_\eps(u_\eps)$ converges."
  Old: "\item Do the integrals $\int_GV_\eps(u_\eps)$, ... For the first one see \eqref{eq:LambdaV}."
  New: "\item Let $N\ge3$. Do the integrals $\int_GV_\eps(u_\eps)$, ... For the first one see Section~\ref{subsec:mean}."
W2 (1.1; for N = 2 there is no set of codimension two in dG).
  Old: "The map $g$ may have singularities of codimension two in $\partial G$. Then $u_\eps$ has vortices,"
  New: "If $N\ge3$, the map $g$ may have singularities of codimension two in $\partial G$; if $N=2$, the degree of $g$ may be different from $0$. Then $u_\eps$ has vortices,"
W3 (after Theorem 2; Lemma 8.3 assumes that U is smooth in G).
  Old: "holds for every single map $U$ with $|U|\le1$ and with the boundary values $g$ (Lemma~\ref{lem:lower})"
  New: "holds for every single map $U$ that is smooth in $G$, satisfies $|U|\le1$ and has the boundary values $g$ (Lemma~\ref{lem:lower})"
W4 (1.2, last sentence, and 9.3). As printed the sentence is false for a shell G = {1 < |x| < 2}: dG is not connected, so not simply connected in the usual sense, but H_1(closure of G) = 0, all currents M_y(U) with the same boundary are homologous, and Lambda(g) = pi L_G(g) holds. (For dG with a component of positive genus the sentence is true for every G; the paper shows one example.)
  Old: "then $\Lambda(g)$ cannot be replaced by a multiple of $L_G(g)$;" New: "then in general $\Lambda(g)$ cannot be replaced by a multiple of $L_G(g)$;"
  Old: "then one cannot replace $\Lambda(g)$" New: "then in general one cannot replace $\Lambda(g)$"
W5 (1.3, The interior). The source prints |1+log dist|^{-1}, which is infinite at d = 1/e; what is meant and proved is the weight below. The same expression stands in [GL1].
  Old: "with the additional weight $|1+\log d(x)|^{-1}$" New: "with the additional weight $(1+|\log d(x)|)^{-1}$"
W6 (1.3, The interior; [BBO01], hypothesis (H2): smooth data g_eps, close to the singular map at the scale eps).
  Old: "For data that are smooth outside of a smooth $(N-3)$-dimensional subset of $\partial G$, Bethuel, Brezis and Orlandi"
  New: "For boundary data $g_\eps$ that are smooth approximations, at the scale $\eps$, of a map with a smooth $(N-3)$-dimensional singular set in $\partial G$, Bethuel, Brezis and Orlandi"
W7 (1.3, The limit; as printed g may jump where the neighbourhood of the point ends; [BBM04, pp. 1-2] has r < 1, and exp(2 pi i) = 1 at r = 1).
  Old: "is $g=\exp(2\pi ir^{-\alpha})$ near a point of $\partial G$ and $g=1$ elsewhere, where $r$ is the distance to the point, $\partial G$ is flat near the point and $\frac12\le\alpha<1$."
  New: "is $g=\exp(2\pi ir^{-\alpha})$ for $r<1$ and $g=1$ elsewhere, where $r$ is the distance to a point of $\partial G$, $\partial G$ is flat for $r\le1$ and $\frac12\le\alpha<1$."
W8 (1.3, The interior; missing credit, it is given in [GL1]; the arXiv version 1612.00544, (5.7) and (5.11), was opened by me, the numbers of the journal version are those of [GL1] and P181/LIT.md). Add after "(On the powers $p<4$ there is a conjecture in \cite{BOS05}; see Remark~\ref{rem:Lp}.)":
  "On closed manifolds, where there is no boundary, Stern \cite[(A.14) and (A.15)]{Ste21} states the bounds of $V_\eps(u)$, $|\nabla|u||^2$ and $(1-|u|^2)|\nabla u|^2$ in $L^1$ explicitly, for all solutions with energy $O(\log(1/\eps))$."
  and the item "\bibitem[Ste21]{Ste21} D.~Stern, \emph{Existence and limiting behavior of min-max solutions of the Ginzburg--Landau equations on compact manifolds}, J. Differential Geom. \textbf{118} (2021), no.~2, 335--371."
W9 (resolved, no change). "[Mod85, Theorem II]" is the right number: Theorem II is the gradient bound, Theorem I the Liouville theorem.
W10 (optional, 1.2). After "... that are determined by $g$ \cite[Corollary~5.6]{ABO05}." add "For $N=2$ the limit exists, too; see Proposition~\ref{prop:ABO}."

## 12. Comparison with the other auditors (read after my own verdicts)

### 12.1 Auditor A (AUDIT-EXT-A.md, first text)

Same result for every statement: VALID, no gap, no error. Both auditors derived all steps separately.
- Only in A, and right (I derived each of them again): E1 (the proof of clearing-out is [BBO01, Theorem 2]); E3 (Theorem D needs 2^{i_1} >= C_6; a missing condition on a constant, harmless); E6 ((T11), that is [BOS, Theorem 1.1], is not needed for Theorem C: for E <= c_1 k clearing-out and (2.5) are enough); E7 (Lemma 10 follows from [BBO01, Theorem 3]); E8 (credits for N = 2). E7 corrects a statement of my first version, which called Lemma 10 new. I had overlooked Theorem 3 of [BBO01].
- Only in B: F1 (credit for p >= 4; the conjecture on (3.11) fails for 2 < p < 4), F2 (credit [BOS, (3.12)]), O1 (Theorem 2 (c), (d) for all N and G), O2 (the Jacobian as fourth quantity).
- All of this is in version 2 of the paper.

### 12.2 Auditor C (AUDIT-PAPER2-C.md, paper 2, versions 1 and 2; read 20:14 UTC)

Same result: no error in a proof, VALID WITH MINOR FIXES. Common to both lists: my W1 = W3 of C (N = 2: int V -> Lambda(g)/2; the two proofs are the same in substance), my W3 = W7 of C, my W4 = W2 of C, my W5 (weight in [BOS05, Corollary 1.4]).
- Only in C, all checked by me now and ACCEPTED:
  C-W1 (Section 9.5). "The inequalities (8.3) ... hold for all solutions with |u| <= 1" is FALSE as printed; |u| = 1 on dG is needed. I missed this: in 11.6 I derived (8.3) only for maps with zeta in H^1_0. Check of the counterexample: u = (tanh(x_1/(eps sqrt 2)),0) in a ball where u > 0.6: zeta < 0.64, |grad|u|| = |grad u|, so (3/2) int zeta|grad u|^2 < 0.96 int|grad|u||^2. The new text of C is right (test functions psi u in H^1_0 and bounded).
  C-W4 (Section 9.1; data with Lambda(g) > 0 exist for every G). Right. My own reason, without [ABO05]: small discs in G whose boundary is a small circle in dG around the (N-3)-sphere fill a set of positive measure (N-3 parameters for the point, one for the radius, two in the disc), on almost every disc the trace has degree one, so int_G|JU| >= c > 0 for all U, and Lambda(g) > 0 by Theorem 2 (a).
  C-W5 (Remark 5.3): the last two sentences are claims without proof; delete them. Agreed.
  C-W6, C-W8, and the wording "by a gradient bound of Modica and Pohozaev's identity": agreed.
- Only in B: W2, W6, W7 (wording), W8 (credit to Stern), W10.
- C is an independent reader of Lemma 6.4 for all N (my proof in 11.3) and found it VALID. C is right that the last remark of 11.3 was too strong ((c) with Lambda(g) needs a lower bound such as Lemma 8.3); version 2 has this lemma.
- The combined list audit/C/v2-fixes-BC.diff contains all fixes of B and C. I applied it to the frozen version 2: sha256 of the result 36f0836c1b8fe1aa..., 0 errors, no undefined references, 25 pages. I read all 14 hunks: every new text is right. RECOMMENDATION: use this file for version 3.
- W12 (optional, Remark 7.2; makes the example relevant for the usual energy bound). After "converges to $|B_{3/4}|M^p$ and the right side to $C_p$." add: "With $M^2=\log(1/\eps)$ one sees that the inequality fails also for solutions with energy $O(\log(1/\eps))$." (Left side of the order k^{p/2}, right side C_p(eps^{4-p}k^2+1), energy of the order k.)

## 13. Comparison with the three reconstructions

I read BLIND-N.md, BLIND-B2.md and BLIND-LIM.md completely, twice, and derived every step, after my own verdicts on the corresponding parts. All three are correct and complete. BLIND-B2.md rests on Proposition 1 of P181/BLIND-B-1.md (N = 3). I recomputed that proof completely, too (20:10-20:20 UTC), above all (3.1), Lemma 2 (ii), Lemma 3 (F3), (F4), (5.5), Lemma 5 and the constants 0.8598 and 0.942: VALID. Auditor B of P181 had the same result (P181/AUDIT-B.md, Section 13). No step of it depends on the dimension except the lemma on the heat flow, which BLIND-B2.md proves for all N.

| Result (paper 2) | Reconstructed in | Range | Hint | Method |
|---|---|---|---|---|
| Theorem 3.5 (Theorem B) | BLIND-B2, (A) | N >= 2 | none | other competitor: heat flow of the slice, one random centre for the whole layer, sharp retraction; constant 8/(3 pi) = 0.849 in place of 0.983 |
| Proposition 3.6 (Proposition 1) | BLIND-B2, (B1), (B2) | N >= 2 | none | one inequality, integrated up to h = eps^{1/2} with the weights k^{-1} and k^{-1-1/200} for the energy |
| Theorem 5.1 (Theorem C) | BLIND-N, (1) | N >= 2 | none for this part (the agent had proved the case N = 3 before with one sentence of hint) | removes the second logarithm of [BOS05, Theorem 1.1] by counting dyadic scales; no maximal function |
| Proposition 6.2 (Lemma 10) | BLIND-N, Lemma 7; BLIND-LIM, Appendix B | N >= 2; N >= 3 | one sentence; none | comparison with an extension of the phase on good spheres; other exponents: 2N-3, resp. p(N), in place of 3N/2 |
| Theorem 7.1: weights, abs(Ju), p > 2, in a ball | BLIND-N, (2), (3) | N >= 2 | one sentence | dyadic shells around the vorticity set, as in the paper |
| Theorem 2 (a) for all quantities but p > 2; (b) for V, abs(grad abs(u))^2 and the weights | BLIND-LIM, Sections 2-7, 9, Appendix B | N = 3 in detail; N >= 2 by Section 9 and Appendix B there | none (Proposition 3.6 and interior estimates given) | one global weight l(max(1,r/eps)), l(t) = (1+log t)/t; every quantity <= C int weight^beta e_eps <= C int (any quantity) + remainder; no covering in (b) |
| Theorem 2 (b) with abs(Ju) as fourth quantity | BLIND-LIM, 8.1 | N = 3 | none (not asked for) | as Lemma 6.4, which comes from there and from my 11.3 |
| Theorem 2 (c), (d) for V, abs(grad abs(u))^2, weights | BLIND-LIM, Section 7 and 8.2 | N = 3: with L_G(g) if dG is simply connected, with Lambda(g) for every G; the proof of Lemma 9 there does not depend on N | none | Lemma 9 there = Lemma 8.3 of the paper |
| int abs(Ju_eps) >= Lambda(g) | BLIND-LIM, Section 7 (c) | N = 3, simply connected dG | none | 1-Lipschitz extension of the test function, as in the paper. Other cases: quotations of [ABO05] and [MRV21], compared with the sources by B and C |
| Identity (9.1) | BLIND-LIM, 8.3 | N = 3; the proof does not depend on N | none (not asked for) | the same |
| Theorem 1 in its global form | not stated in these three texts (for N = 3 and the Jacobian: P178/BLIND-D-1, (III)) | (1), (2) follow from them in two lines for all N >= 2 | | int_G Q <= C int_G V + C int_G e/log(2+d/eps) (BLIND-LIM, Propositions 1, 2); int_G V <= C int_G e/log(2+d/eps) (covering, BLIND-LIM 7 (a)); Theorem B. (3) needs the covering of Section 8.1 of the paper |

Not covered by any reconstruction: Lemma 6.4 for N other than 3 (proof by me, read by C), Proposition 8.4 in general, and the last covering step for Theorem 1 (3) and Theorem 2 (a), p > 2. These parts are short or quotations, and each was derived by two auditors.
Details of the second reading. BLIND-LIM, Appendix B, Step 1: the smoothing of h by the heat semigroup on S^{N-1} costs only one factor log(1/e) with the L^1 norm of the gradient, because Lemma 3 of P178/BLIND-D-1.md writes the phase as a BV function with values in an interval of length 2 pi; keeping the term e int|grad_T h|^2 in the layer is right, so (B.1) holds. Step 3: p = p_1+(p_1+2)(N-2)+1 is right. BLIND-B2: 1.005*0.99 < 1 is all that (B2) needs.
What "no hint" means. The agents saw the statement, known facts, a list of possible counterexamples and a list of points for the last reading (I read the kickoff texts of BLIND-N.md, BLIND-B-1.md and BLIND-D-1.md in work/coord/kickoffs/; for the other two I have only what the texts themselves quote). So the decomposition of the problem into Theorem B, Theorem C and Theorem D was given to them, but no idea of a proof.
How independent are they? They found other proofs of Theorems B and C, of Proposition 6.2 and of Theorem 2 (a), (b). But all agents, the author and the auditors are instances of the same AI model, and each of the three agents had worked on the case N = 3 before. Common errors remain possible.

## 14. Final verdict, label, text for the provenance

| Object | Verdict |
|---|---|
| Extension: Theorem 1 | VALID |
| Extension: Theorem 2 (a), (b), (c), (d) | VALID, VALID, VALID, VALID |
| Extension: Proposition 1, Lemma 10, Theorem D | VALID, VALID (not new), VALID |
| Paper 2, version 2: all theorems, propositions and lemmas | VALID; no error and no gap in a proof |
| Paper 2, version 2: text | VALID WITH MINOR FIXES: two sentences false as printed (W4 = C-W2; C-W1), one statement too weak (W1 = C-W3), wording and one missing credit. All repairs are in audit/C/v2-fixes-BC.diff |
| Novelty claims in abstract and introduction | agree with Section 8 of this report |

LABEL. For Theorem 1, and for Theorem 2 with N = 3 and simply connected dG: the label of this collection "verified (passed hostile audit and blind reconstruction)" is justified, with one remark: for the powers p > 2 (Theorem 1 (3) and its part of Theorem 2 (a)) the estimate in a ball is reconstructed, the last covering step was only audited. For Theorem 2 with other N or G, for the Jacobian in (b), and for Proposition 8.4: "passed hostile audit". Always together with: "AI-generated; the auditors and the reconstructing agents use the same AI model; one sentence of hint for the interior weights; not refereed, not checked by a human". This agrees with SHEET-TEXT-EXT.md, part (d).

TEXT FOR THE PLACE HOLDER in the section "Provenance" (if version 3 = version 2 + v2-fixes-BC.diff):
"The second version of this paper was read completely by two AI agents that were asked to find errors; one of them had also read the first text. They found no error in the proofs. They corrected two statements in the remarks (in Sections~\ref{subsec:torus} and~\ref{subsec:role}), added the convergence of the potential energy for $N=2$ in Section~\ref{subsec:mean}, and proposed changes of the wording and of the credits. The extension of Lemma~\ref{lem:coreJ} to all $N$, which was proposed by one of them, was checked by the other."
(Optional, one more honest detail: after "that saw only the statement and known facts" add "; the decomposition of the proof into these statements was thus given to them".)

Confidence that Theorems 1 and 2 are true as printed in version 2: about 97 %. The main risk is not a single step but a common blind spot of agents of the same model; a human expert should look first at Proposition 3.1 (Sections 4.1-4.6 of the first paper), Proposition 5.2 and Lemma 6.1.

## 15. Version 3 against version 2 (begun 20:30 UTC, 22 December 2026)

Object: versions/v3.tex, sha256 f96714eba66bf5887ea7d23875ca803d7da8558561d069b453c146b17ea36873; frozen copy audit/B/paper/frozen-v3-f96714eb.tex. Compiled by me: 26 pages, no undefined references, text identical with versions/v3.pdf. I read the complete diff v2 -> v3 and a word diff of v2 + v2-fixes-BC.diff against v3. The report of auditor C on version 3 was not opened.

### 15.1 Places that were in no list (line numbers of v3.tex)

- l. 786 (Remark 7.2). RIGHT. M^2 = k, k = log(1/eps): the left side of (7.4) is (1-eps^2 k)^{p/2} k^{p/2} abs(B_{3/4}); on the right eps^{2-p} int V = (1/4) eps^{4-p} k^2 abs(B_{4/5}) -> 0 for p < 4, and E = abs(B_1)(k/2 - eps^2 k^2/4) = O(k). So the right side is O(1) with the summand 1 and O(k) with CE, and k^{p/2}/k -> infinity for p > 2. M < 1/eps holds.
- l. 923 (Prop. 8.4, N = 2). RIGHT. For smooth g: U = W + phi, W smooth, phi in H^1_0; the integral of the Jacobian is continuous in H^1. General g: g_n smooth, g_n -> g in H^{1/2}, U_n = U + (harmonic extension of g_n - g) -> U in H^1, and deg g_n = deg g for large n. The remark on the misprint is right: in the TeX source of arXiv:2008.13512 (v2) the example after Definition 3.3 says "deg(g) = d ... = pi abs(d)^2, and a minimal topological resolution is given by abs(d) maps of degree 1", which gives pi abs(d).
- l. 973-981 (Section 9.4). RIGHT, every step. First inequality with s = eps, t = lambda eps: e_{lambda eps} - e_eps <= (lambda^{-2}-1) v(eps). lambda < 1: lower bound; lambda > 1: the factor is negative, upper bound; both equal to Lambda log(1/lambda)/(lambda^{-2}-1) -> Lambda/2. [MRV21, Theorem 7.3 (vi)] compared with the TeX source: the limit is W_min, an infimum that depends only on g (and F), so it is the same for all sequences. "If and only if": if v converges, then to Lambda/2 by (9.2), and (9.1) gives (9.3) for all lambda; the converse is the argument for N = 2. True for every choice of the minimizers.
- Credit to Lefter-Radulescu: RIGHT. I opened the article (numdam). G smooth, simply connected, star-shaped, g smooth of degree d > 0; Theorem 2: (1-abs(u)^2)^2 w/(4 eps^2) -> (pi/2) sum delta_{a_j} weakly* in C(closure of G), "we now generalize another result from [BBH4]". With w = 1 the total mass is pi d/2 = Lambda/2.
- l. 153, 728 (Modica 1989). RIGHT: Villegas, arXiv:2003.04400, Theorem 2.2, attributes to this article exactly the statement that is used (R^{1-N} E(B_R) nondecreasing, energy >= c R^{N-1} for R >= 1).

### 15.2 The other changes

- l. 46, 58, 84, 117, 119, 122, 594, 958, 984, 988: right. (l. 984: the derivation of (8.3) uses only the equation, abs(u) <= 1 and 1-abs(u)^2 in H^1_0.)
- l. 128, Stern: compared with the text of the published article: (A.14) is the bound of the potential, (A.15) that of abs(d abs(u)^2)^2 + (1-abs(u)^2) abs(du)^2. Right.
- l. 132, Pigati-Stern: compared with the TeX source, Theorem 1.1, (1.4): n >= 3, interior, limit of W(u)/eps^2 at most C(K) times the concentrated part; "C ... possibly on our sequence of solutions" is their own sentence. Right.
- l. 132, example g = exp(2 pi i r^{-alpha}), r < 1: continuous at r = 1. Right.
- l. 948 (data with Lambda > 0 for every G): right. The small half-spheres around the (N-3)-sphere form a family with N-2 parameters and fill a set of positive measure; on almost all of them the trace has degree +-1.
- Bibliography: LR96, Mod89, Ste21 are right.
- l. 960 (new title of 9.4) and l. 32 (sentence on the two referees): right, see 15.4.
- Complete list of the changed lines (diff): 32, 46, 58, 84, 117, 119, 122, 128, 132, 134, 153, 594, 728, 786, 923, 948, 958, 960, 973-981, 984, 988, 1035, 1045, 1060. It agrees with CHANGES-v2-v3.md; nothing else differs.
- Numbers (audit/B/paper/v3_checks.py, .txt): plane waves, N = 2, left side/right side of (7.4) with CE: p = 3: 3.4, 6.8, 13.7, 27.3 for eps = 1e-4, 1e-16, 1e-64, 1e-256 (it grows like k^{p/2-1}); p = 4: bounded by 3.5; p = 5: tends to 0. Unit disc, degree one: v = 1.56860, 1.57047, 1.57072 for eps = 0.05, 0.02, 0.01, pi/2 = 1.57080; all inequalities of l. 979 hold for lambda = 0.5, ..., 2.

### 15.3 The only change that I ask for (credit, no mathematics)

l. 134. [Mod89] was seen only through the paper of Villegas, not in an abstract or on a first page; and what l. 975 says about [BBH94] is taken from [LR96] ("We now generalize another result from [BBH4]").
  Old: "We quote \cite{BBH94} after \cite{Bre94,Mir94}, \cite{Str93,Str94} after \cite{Bre94,GL1}, and \cite{San98} after \cite{MRV21}. We have seen only the abstracts or the first pages of \cite{BBBO01,BOS04,CM95,CM96,Mir94,Mod85,Mod89}."
  New: "We quote \cite{BBH94} after \cite{Bre94,LR96,Mir94}, \cite{Str93,Str94} after \cite{Bre94,GL1}, \cite{San98} after \cite{MRV21}, and \cite{Mod89} after S.~Villegas (arXiv:2003.04400, Theorem~2.2). We have seen only the abstracts or the first pages of \cite{BBBO01,BOS04,CM95,CM96,Mir94,Mod85}."
The old text occurs once. Version 3 with this change and with the text of 15.4 compiles: 26 pages, no warnings (audit/B/paper/fixes_v3.py, .txt).

### 15.4 The sentences for the section "Provenance"

1. "The second version ... was read completely by two AI referees who were asked to find errors; one of them had also read the first text." TRUE; I am the one who had read the first text (frozen copy of 18:35).
2. "They found no error in the proofs." TRUE.
3. "They corrected two statements in Section 9, one of which was also in the introduction, and proposed changes of the wording and of the credits." TRUE: 9.3 and 1.2 (found by both), 9.5 (found by C, checked by me).
4. "Lemma 6.4 for N other than 3 was proposed by one of them and checked by the other." TRUE: proposed by me (11.3), checked by C.
5. "Both then compared the third version with the second one." TRUE for me with this section.
6. Already in version 3: "The proof that the potential energy converges for N = 2 ... is due to the two AI referees of this paper, who found it independently of each other." TRUE for me: my proof (W1) was sent at 20:08, I opened the report of C at 20:14.

### 15.5 Verdict on version 3

DIFF VALID: no error; no theorem, lemma or proof is damaged; the two false sentences of version 2 are repaired; the new statement (N = 2: int V -> Lambda(g)/2; for every N the criterion (9.3)) is proved. One minor fix (15.3). With it the text of paper 2 is VALID WITHOUT FURTHER FIXES from my side. Table of Section 14, label and confidence (about 97 %) are unchanged.
Not opened: the original of [Mod89] (the proof is in the text, l. 724-728) and [BBH94]. Compared with the sources: [MRV21], [PS23], [LR96] (scan), [Ste21] (text of the published article), [BOS05], [BBO01], Villegas.
