# AUDIT B of P181 (Open Problem 4 of Bourgain, Brezis and Mironescu)

Hostile audit, auditor B, 22 December 2026, begun 17:57 UTC. The report of the other auditor was not read before the first verdict was written.

Objects: `audit/CONSTRUCTOR-frozen-1751.md` (sha256 930e71ab..., checked) and `audit/ADDENDA-frozen-1800.md` (sha256 6c8f22be..., checked). Scripts and outputs: `audit/B/`.

STATE OF THIS FILE: first complete version; two passes by hand complete; numerical tests are being added in section 4.

## 0. Verdict in short

| statement | verdict |
|---|---|
| Theorem B (weighted energy up to the boundary) | VALID |
| Theorem C, proof by A1 (Proposition 9) | VALID |
| Theorem C, first proof (Steps 7-8, Lemma 9) | VALID (it also rests on [BOS, Theorem 1.5]) |
| inequality [OP4] for int abs(grad abs(u))^2 | VALID |
| Main Theorem | VALID |
| A3 (0 <= e_eps - e_{2 eps} <= C_G (1 + norm(g)^2)) | VALID |

No error and no gap was found. The remarks in section 8 are cosmetic.

## 1. Claim as stated

G is a bounded domain in R^3 with smooth boundary, g in H^{1/2}(dG;S^1), 0 < eps < 1, u_eps is any minimizer of E_eps(u) = int_G |grad u|^2/2 + (1-|u|^2)^2/(4 eps^2) in H^1_g(G;R^2), w is the harmonic extension of g, ||g||^2 = int_G |grad w|^2, d(x) = dist(x,dG).

- MAIN THEOREM. int_G |grad |u_eps||^2 + int_G V_eps(u_eps) <= C_G (1 + ||g||^2), with C_G depending only on G, for all g, all eps in (0,1), all minimizers.
- THEOREM B. int_G e_eps(u_eps)/log(2 + d/eps) <= C_G (1 + ||g||^2).
- THEOREM C. If u minimizes E_eps on B_R for its own trace, |u| <= 1 and 0 < eps <= R/2, then int_{B_{R/2}} V_eps(u) <= C E_eps(u;B_R)/log(R/eps), C absolute.
- PROPOSITION 9 (A1). R = 1, k = log(1/eps), E = E_eps(u;B_1) >= eps^{1/2} k, eps small: int_{B_{9/16}} N(y, 2 eps^{1/8}) e_eps(u)(y) dy <= C E, N(y,r) = E_eps(u;B_r(y))/(r k).
- COROLLARY A3. 0 <= e_eps - e_{2 eps} <= 3 int_G V_{2 eps}(u_{2 eps}) <= C_G (1 + ||g||^2) for 0 < eps < 1/2.

## 2. Does it answer the question of the sheet?

| sheet (= [BBM], p. 101) | theorem |
|---|---|
| "OP 4. Let u^eps be a minimizer of E_eps in H^1_g with g in H^{1/2}(Omega;S^1). Is it true that \|u^eps\| is bounded in H^1(G)?" | int_G \|grad \|u_eps\|\|^2 <= C_G (1 + \|\|g\|\|^2) for all eps in (0,1), all g, all minimizers. |

Compared with the paper itself (text of the journal version): Omega = dG, G is a smooth bounded domain of R^3 with simply connected boundary, E_eps(u) = (1/2) int |grad u|^2 + (1/(4 eps^2)) int (|u|^2-1)^2, H^1_g = maps of H^1(G;R^2) equal to g on Omega. These are the objects of the theorem. |u_eps| <= 1 gives the L^2 part of the H^1 norm. So the theorem answers the question as stated, completely and with "yes". It gives more: no topological hypothesis on dG, a bound that is linear in 1 + ||g||^2, and the bound of the potential. "Bounded" in the question means: for fixed g as eps -> 0; the theorem is uniform on bounded sets of g.

## 3. Step-by-step check

Every line was recomputed twice. "OK" means that I can reproduce the statement with the constants as described.

### 3.1 Part I (Theorem B)

1. (1.1), the two halves of the energy. OK. T_ij = e delta_ij - d_i u . d_j u, div T = d_j V - Delta u . d_j u = 0 in the interior. T_nunu = |grad_tau u|^2/2 - |d_nu u|^2/2 + V, so |T_nunu| <= e. T(h') - T(h) = int T_ij d_i d_j d(x), bounded by C int e. A level h' in (h_0/2,h_0) with int_{S_h'} e <= 2E/h_0 exists by Fubini. Then int_{S_h} |d_nu u|^2 = X' - T and int_{S_h} (|grad_tau u|^2 + 2V) = X' + T exactly. Only smoothness of u in the open set G is used; the identity is used on {h < d < h'} with h > 0. The later integration over (0,h_1) uses X(0+) = 0, true because u is in H^1.
2. Lemma 2.1. OK for g only in H^{1/2}: w is in H^1(G), for a.e. y the function z -> w(y,z) is absolutely continuous with limit g(y). The infimum r(y) is positive for a.e. y because |g(y)| = 1. Cauchy-Schwarz gives 1/r(y) <= 4 int |d_z w|^2.
3. The map v_a and (2.2). OK. In the core |w-a| < kap: |grad v_a| <= C|grad w|/kap + |grad kap|/kap. The measure of the core parameters is <= pi kap^2. The four contributions are |grad w|^2, |grad kap|^2 <= (kap/d)^2 <= d^{-2} (zero for d < 8 eps), kap^2/eps^2 <= d^{-2}, and outside the core |grad w|^2 log(1/kap). Here |grad w| <= C/d. For |w| >= 1/2 there is no core and |w-a| >= 1/4. Trace: for d < 8 eps, v_a = Lip(w) with a fixed Lipschitz map that is the identity on S^1; the trace commutes with Lipschitz maps, so it is g.
4. (2.3)-(2.5). OK. The weight 1/log(2+d/eps) removes exactly the logarithm of (2.2). One parameter a works for the whole integral. (2.5) is Fubini with int_{max(s_*,log(d/eps))}^{s_1} s^{-2} ds.
5. The density rho, I_1, I_2, (3.1). OK. da = s(1-cos phi) ds dphi, mass 1; I_1 and I_2 are as stated (recomputed with r = t s'); both vanish for s' <= 1-2th. The replacement of phi' by arg(zeta) costs a factor 1 + O(th) whose constant depends on eta; eta is fixed before th, so this is allowed.
6. Lemma 3.2. OK. The mean of |grad theta_a(W)|^2 over the angle is |grad W|^2/(2 r^2). This gives pi rho(W)|grad W|^2 log(1/kap), and the factor 1/2 of the energy gives (pi/2) rho. The error C|grad W|^2 has no logarithm because rho is Lipschitz.
7. The competitor. OK. It is continuous at z = h-eps (both formulas give Pi(U_h) v_0) and at z = h (gives u). For z -> 0, W -> 1 uniformly and Pi_a^kap is Lipschitz, so the trace is g. It is in H^1 for a.e. parameter a because its mean energy is finite. The parameter a may depend on h: for each h one compares u with one competitor and only the number X(h) survives.
8. The layer h-eps < z < h. OK. U_h v_0 = u |v_0|^2 on S_h, |u - U_h v_0| <= 1-|v_0|^2, |Pi(U_h)-U_h| <= C(1-|U_h|), 1-|U_h| <= (1-|u|)+(1-|v_0|). The only logarithm is in the mean of |grad_tau Pi(U_h)|^2, it is multiplied by the thickness eps, and eps(1+k_h) <= C h. |u~| may be larger than 1 there (at most 3), which only changes a constant in V.
9. (3.2). OK. (pi/2) I_1 <= (1+O(th)) F_1^2 and (pi/2) I_2 <= (1+O(th)) F_1^2/(4 sin^2(phi/2)). I checked every error term for a hidden factor k_h: the core terms (a core at x forces |U_h(y)-1| >= c, cost C m(h)/h), the cross terms with v_0 (C_dl Y(h)), the change of the metric (O(h) times the whole, absorbed in dl' by h_2 small). None has the factor k_h.
10. (4a). OK. Hardy's inequality with constant 4 for U(y,.)-1. The factor 1/k_h <= 1/log C_* makes the terms small; the constant C there does not depend on C_*.
11. (4b), Hardy's inequality with holes. OK. On [z_0,h_1] the function U(y,.) is Lipschitz, so f is Lipschitz. Over a hole J the jump of f is <= C eps int_J (|d_z U|^2 + V(U)), because V(U) >= c/eps^2 there. The boundary term is bounded by int_0^{z_0} |d_z U|^2. The quadratic inequality I <= a_0 + 2 (I P)^{1/2} gives I <= 4P + 2a_0. The main constant 4 sup|F_1'|^2 is multiplied only by the normal derivative.
12. (4d), (4e). OK. (4d) is (1.1) integrated over (0,h_1). Constants: al^2 = 3/(2 pi^2), 4 al^2 + al^2 pi^2/4 = 6/pi^2 + 3/8 = 0.982927 < 1. With eta = 0.005 the sum is 0.98644 (<= 0.9865 as claimed), with eta = 0.01 it is 0.98997 (`b1_constants.txt`).
13. (4.1) and the order of the constants. OK. eta, then th, then dl, then C_*, then h_2, all depending only on G. q = 0.99 does not depend on eps, g, u.
   I also checked that q < 1 is not a numerical accident. The heuristic form of the argument is: put the line of the competitor at height h over a level curve {phi = phi_a}. This costs k_h int F^2 |grad_tau phi|; Cauchy-Schwarz, Hardy's inequality and the arithmetic-geometric mean inequality then give the constants 3/pi = 0.955 (tent) or 8/(3 pi) = 0.849 (truncated tent). This is a heuristic check, not a proof.
14. Step 5. OK. (5.1) recomputed. (a): the term (s_1/T')^c K T <= C K because c = 1/q > 1 and s_1 is a constant; the choice c' = C_1 absorbs C_1 X(s_*). (b): Fubini gives the factors 1/(c-1) and c/(c-1). K = 1+||g||^2 enters linearly everywhere, because every inequality is linear in the energies. Here q < 1 is essential: for q = 1 the integral in (b) would lose a factor log log(1/eps). For d >= eps^{1/2} the weight is <= 2/T and E <= C K T.

Theorem B holds as stated.

### 3.2 Step 6 (Lemmas 6, 7, 8)

15. Lemma 6. OK. The rescaled harmonic extension has int |grad W|^2 = (r'/r) A <= A. The integral of min(eps^{-2},d^{-2}) over {|W| < 1/2} is bounded in three parts. Rays with |f| < 3/4: at most 2 r^2/eps per unit solid angle, paid by eps int V(f). Rays with |f| >= 3/4: first point d_0 with |W| < 1/2, cost <= r^2/d_0 <= C int |d_r W|^2 t^2 dt, where t >= r'/2 is used. Inner ball: cost <= C r. If A > c_0 r this is <= C A. If A <= c_0 r, the Steklov inequality int_{dB_r} |f-b|^2 <= r A and interior estimates show |b| < 5/8, so |f| < 3/4 on at least half of the sphere and eps int V(f) >= c r^2/eps >= c r. The trace on the inner sphere is P(f) with |P(f)-f| <= C(1-|f|), and the layer costs C eps int e. The hypothesis |u| <= 1 is used; |trace| = 1 is not.
16. Lemma 7. OK. |grad f_s| + |d_s f_s| <= C min(1/s, M), int_0^infty min(1/s,M)^2 ds = 2M. The maximal theorem needs p > 1. The scaling r (r^{p-2} int |grad u|^p)^{1/p} is right.
17. Lemma 8. OK. F <= C k F'^{1/2} + C eps F' gives the two alternatives. F(15/16) <= C eps^{-2} by |grad u| <= C/eps. The interval (7/8,15/16) has length 1/16, so one alternative holds on measure >= 1/32.

### 3.3 (7.1) and (7.2)

18. (7.1). OK. If E < eps^{1/2} k, [BOS, Theorem 1.1] gives C_0 (E/k) log 3. If E >= eps^{1/2} k, [BOS, Proposition 2.3] at radius rho_a/2 applies: dist(x,dB_1) >= 1/2 > eps^{1/2}, Theta <= C k^2 <= (r/eps)^{a0} for small eps. It gives V(x) <= C eps (1+C k^2)^2 <= eps^{1/2} <= E/k.
19. (7.2). OK. Clearing-out at r = rho_a = eps^{1/4}: Theta >= eta_0 log(eps^{-3/4}) = (3/4) eta_0 k. Monotonicity in r; B_{3/8}(x) is in B_{7/8}.

### 3.4 A1: the short proof of Theorem C (priority)

Notation: p = 3/2, mu = k^{-1} e 1_{B_{5/8}} dx, t_j = 2^{-j}/32 for j = -1,...,J, t_J >= 2 rho_b = 2 eps^{1/8}, A_j = t_j^{-2} mu(B_{t_j}(x)).

20. Number of scales. OK. J+1 >= k/(8 log 2) - 6 >= k/8 as soon as k >= 109 (`b1_constants.txt`). This only fixes an absolute eps_0.
21. (a), use of Lemmas 6-8. OK. A_j(x) = 0 for |x| >= 5/8 + 1/16 = 11/16. For |x| < 11/16 and t < r < 2t <= 1/8 the closed ball B_r(x) lies in B_{13/16}, and r >= 2 eps^{1/8} >= 4 eps. So Lemma 6 (closed ball in B_1, r >= 4 eps), Lemma 7 and Lemma 8 (B_{2t}(x) in B_{7/8}) are used inside their hypotheses. Mean over r, Jensen for the concave function x^{1/p}, r^{p-2} <= t^{p-2}: E(B_t(x)) <= C k t (t^{p-3} int_{B_{2t}(x)} |grad u|^p)^{1/p} + C (eps/t) k^2. Division by k t^2: t^{-1} t^{(p-3)/p} = t^{-3/p}. The error is C eps k t^{-3} <= C eps^{5/8} k <= C eps^{1/2}.
22. int A^{*2} <= C E. OK. A^{*2} <= C (Max f)^{2/p} + C eps, 2/p = 4/3 > 1, f^{4/3} = |grad u|^2 on B_{7/8}. The remainder: eps <= eps^{1/2} k <= E. This is where E >= eps^{1/2} k is used.
23. (b1). OK with the constant pi/6: for |y-y'| < t the intersection contains a ball of radius t/2, so int A_j^2 >= (pi/6) q_j/t_j.
24. (b2). OK. For i <= j, |B_{t_i}(y) cap B_{t_j}(y')| <= (4 pi/3) t_j^3 and it is empty unless |y-y'| < t_i + t_j <= 2 t_i = t_{i-1}. Sum over j >= i (sum t_j <= 2 t_i): sum_{j>=i} int A_i A_j <= (16 pi/3) q_{i-1}/t_{i-1} <= 32 int A_{i-1}^2. For i = 0 the index is -1, and t_{-1} = 1/16 is in the list. This is exactly why the scale t_{-1} is included in Q and in A^*.
25. Conclusion of (b). OK with explicit constants. int (sum_{j>=0} A_j)^2 <= 64 Q. With a = int A^{*2}: Q <= a + 8 (a Q)^{1/2}, so Q <= (4 + 17^{1/2})^2 a <= 66 a. Q is finite: it is a finite sum and mu has a bounded density. The constant 66 is absolute: it holds for every such measure and does not depend on J. (The term j = -1 of Q is bounded by a; the terms j >= 0 by int A^* A_j.)
26. (c). OK. For y in B_{9/16} and j >= 0: 9/16 + 1/32 = 19/32 < 5/8, so mu(B_{t_j}(y)) = k^{-1} E(B_{t_j}(y)) and mu(B_{t_j}(y))/t_j = N(y,t_j) >= N(y,2 rho_b) by monotonicity. sum_j q_j/t_j <= (6/pi) Q. The left side is >= (J+1)/k >= 1/8 times the integral of Proposition 9.
27. From Proposition 9 to Theorem C. OK. For x in S: int_{rho_a}^{rho_b} (r Theta'/Theta) dr/r = log(N(x,rho_b)/N(x,rho_a)) <= log(N(x,rho_b)/eta_1) <= N(x,rho_b)/eta_1 (log t <= t), and int dr/r = k/8. So a radius r(x) in (rho_a,rho_b) has int_{B_r(x)} V <= (4/(k eta_1)) N(x,rho_b) E(B_r(x)). For |y-x| < rho_b: B_{rho_b}(x) is in B_{2 rho_b}(y), so N(x,rho_b) <= 2 N(y,2 rho_b). Besicovitch's theorem applies (S bounded, radii bounded), and B_{1/2+rho_b} is in B_{9/16}.
28. The idea behind it, as a plausibility check. For N parallel lines in a tube of width w the energy is N k log-weighted inside and N^2 log(1/w) outside. Proposition 9 says that sum over the lines of the number of neighbours within eps^{1/8} is at most C E, that is N^2 k <= C E; this is right because the outer energy is about N^2 log(1/w) >= N^2 k/8. Minimality is used only in Lemma 6 (through Lemmas 7, 8). Lines with alternating orientation have no outer energy; they violate Lemma 6 and are not minimal.

Proposition 9 and Theorem C hold as stated.

### 3.5 The first proof of Theorem C (Steps 7-8), as an independent second proof

29. (7.3). OK, same computation as in 27 with log(N_b/N_a) <= (m+1) log 2.
30. (8.1). OK. (R1) fails at most 4 log(Ck/eta_1)/log 2 times by telescoping. (R2): l_{j-1} - l_j >= -log 4 always; every failure gives a jump > log A_3 = 20 log 4 at least; so the number of failures is <= (J+1)/20 + O(log k). Together >= 0.8 (J+1) regular scales for k large (k > 700 with A_3, C_3 as large as 10^6, `b1_constants.txt`); this fixes eps_0.
31. Lemma 9, volume of Q. OK. The lower bound N(y_l, dl rho/2) >= 2^m eta_1 is used at the radius dl rho/2 >= rho_b. This is admissible because 2^n <= C k/eta_1 and rho >= C_3 k rho_b. Number of balls <= 128 2^n/dl, |Q cap B_{8 rho}| <= C 2^n dl^2 rho^3 <= C c_d^2 rho^3.
32. Lemma 9, lower and upper bounds. OK. (i) is Lemmas 6, 7 with (R1) for the error term. (ii) is [BOS, Theorem 1.5] on B_{2r}(x), scaled. Case A: (R2) first alternative, Hoelder with 1/p - 1/q > 0. Case B: second alternative. In both cases c_d is chosen after A_3 and the constants of (i), (ii).
33. Summation. OK. Disjoint balls B(x_i,4 rho_j) with x_i in X_{j,n}; for fixed n a point lies in at most C(n+1) shells; sum (n+1) 2^{-n} < infinity; every point y of the 2 rho_b neighbourhood of S_m is counted at least k/10 times. So nu_m <= C 2^{-m} E.
34. Dependence on [BOS, Theorem 1.5]. The theorem has no hypothesis on the energy. I read its proof (Section 4.3): E >= |log eps|^2 by Hoelder (p. 323), E <= eta_1 |log eps| by Theorem A.7, the range (4.25) in Section 4.3. There is one misprint on p. 342: "k_0 = k_1 = (1-2/p)^2" cannot be right, because (4.29) and E >= eta_1 |log eps| need k_0 (2/p - 1) >= 1/p. The exponent should be -2 (or take any k_0 >= 1/(2-p)); Proposition 4.4 holds for every k_1 > 0, so the proof is not affected. The proof by A1 does not use this theorem.

### 3.6 Part III

35. Covering. OK. On B(x_i,r_i), r_i = d(x_i)/2: r_i <= d <= 3 r_i and 2 + 3t <= t^3 for t >= 2, so log(2+d/eps) <= 3 log(r_i/eps). eps <= r_i/2 because d(x_i) >= 4 eps. Theorem C applies to u_eps on B(x_i,r_i) (minimizer for its own trace, |u_eps| <= 1).
36. d < 4 eps: V <= e <= log(6) e/log(2+d/eps). OK.
37. eps in [eps_G,1): E <= C(1+||g||^2) from (2.3), and int |grad|u||^2 <= 2E. OK.
38. Last step, inequality [OP4]. OK, see 3.7.

### 3.7 The inequality [OP4] (bbm_op4.tex, Theorem A and Lemma GN)

39. With zeta = 1-|u|^2 in H^1_0, test with zeta u: int zeta |grad u|^2 - (1/2) int |grad zeta|^2 = eps^{-2} int |u|^2 zeta^2. OK.
40. 1 = |u|^2 + zeta gives int |grad|u||^2 = (1/4) int |grad zeta|^2 + int zeta |grad|u||^2 <= (3/2) int zeta |grad u|^2. OK.
41. v = u - w is in H^1_0, -Delta v = eps^{-2} zeta u in L^infinity, so v is in H^2 (Gilbarg-Trudinger, Theorem 8.12, C^2 boundary; g need not be regular, because v has trace zero). ||D^2 v||_2 <= C_G eps^{-2} ||zeta||_2. ||grad v||_4^2 <= (2+3^{1/2}) ||v||_infinity ||D^2 v||_2 (integration by parts of |grad v|^2 grad v, recomputed), ||v||_infinity <= 2. So int zeta |grad v|^2 <= 8 (2+3^{1/2}) C_G int V, and int |grad|u||^2 <= 3 int |grad w|^2 + 24 (2+3^{1/2}) C_G int V. OK. It holds for every solution with |u| <= 1; g in H^{1/2} enters only through w.

### 3.8 A3 and A2

42. A3. OK. V_eps = 4 V_{2 eps}, so e_eps <= E_eps(u_{2 eps}) = e_{2 eps} + 3 int V_{2 eps}(u_{2 eps}); e_eps >= e_{2 eps} is trivial. The Main Theorem at 2 eps in (0,1) gives the last inequality.
43. A2 contains no proof step. The remark on weak point (c) was not checked in detail; it is not needed.

## 4. Computations

(a) Rerun of the author's scripts `checks.py`, `optF.py`, `profile.py` in a temporary folder: output identical to the `.out` files (`audit/B/b5_rerun_author_scripts.txt`). `strip_test.py` (18:13-18:22 UTC, not part of the frozen object) was read, not rerun; its output is consistent with (3.2) and (4.1).

(b) `audit/B/b1_constants.py`, output `b1_constants.txt` (sympy and direct evaluation). The constant of (4e) is 6/pi^2 + 3/8 = 0.9829271 exactly in the limit eta -> 0; admissible positive values of eta, th, dl keep the whole main factor at 0.986-0.988 < 1. The counting J+1 >= k/8 holds for all k >= 109 in A1.

(c) `audit/B/b2_competitor.py`, output `b2_competitor.txt`. The averaged competitor of Step 3 (h = 1, v_0 = 1, one tangential variable, eta = 0.1, th = 0.012) with the true projections Pi_a, integrated in polar coordinates around W, for kap from 10^{-1} to 10^{-6} and three maps U on S_h: e^{iy}; e^{iy} with a dip of the modulus to 0.05; a random trigonometric polynomial of degree 4, retracted to the disc.

| map | slope of the average energy in log(1/kap) | (pi/2) int rho(W) abs(grad W)^2 | main term of (3.2) |
|---|---|---|---|
| e^{iy} | 4.36850 | 4.36850 | 4.87635 |
| with a dip | 3.66180 | 3.66180 | 4.16528 |
| random | 11.56308 | 11.56308 | 15.11142 |

The average energy off the core minus (pi/2) int rho|grad W|^2 log(1/kap) converges when kap -> 0 (63.674, 76.648, 169.950). So the slope is exactly the one of Lemma 3.2, it is below the main term of (3.2), and there is no hidden logarithm.

(d) `audit/B/b4_wolff.py`, output `b4_wolff.txt`. The inequality of A1 (b) for length measures on straight segments in R^3 (one line; a bundle of 20 lines; a hierarchical bundle of 32 lines; 40 parallel lines at random; 40 lines in random directions; 40 lines in a plane), J = 4, 10, 20. Q / int A^{*2} lies between 1.50 and 1.99 (proved: <= 66), and (sum_j q_j/t_j)/Q between 0.12 and 0.31 (proved: <= 6/pi). No dependence on J. For one line the second ratio is (J+1)/(pi (J+2)); the program gives this.

(e) `audit/B/b3_strip.py`, outputs `b3_*.txt`. Numerical minimizers in the translation invariant case. STRIP-TABLE-PLACEHOLDER

## 5. Quoted theorems

| quoted | exact place | quoted correctly? | used inside its hypotheses? |
|---|---|---|---|
| [BOS, Theorem 1.1] int_{B_{1/2}} V <= C_0 (E/k) log(2+E/k), any solution on B_1 | p. 320, (1.1) | yes | yes; only for E < eps^{1/2} k in (7.1) |
| [BOS, Theorem 1.5] L^q gradient bound without logarithm, 1<q<2, any solution on B_1 | p. 322, (1.7) | yes | yes; only in the first proof of Theorem C (Lemma 9). No energy hypothesis (see item 34, with a misprint in the source) |
| [BOS, Theorem 2.1 and Proposition 2.3] sup_{B_{r/2}} V <= C eps^2 r^{-4} (1+Theta)^2 off the vorticity set | pp. 323-324, (2.1), (2.5) | yes | yes: r = rho_a/2 >= eps, dist > eps^{1/2}, Theta <= (r/eps)^{a0} by Lemma 8 |
| [BOS, Proposition 2.5 and (2.8)] Theta' >= r^{-2} int (1-abs(u)^2)^2/(2 eps^2) for N = 3 | p. 325 | yes: the integrand is 2V | yes; I also re-derived it from the Pohozaev identity |
| [BOS, Theorem 2.7] clearing-out: V_0 meets B_{r/2} implies Theta(r) >= eta_0 log(r/eps) | p. 326 | yes | yes: r = rho_a >= eps, B_r(x) in B_1 |
| "it is tempting to believe ... for suitable energy ranges" | p. 323, with footnote 10 | yes | quotation only. [BOS] speaks about all solutions; Theorem C is for minimizers |
| Hardy-Littlewood maximal theorem on L^{4/3}(R^3) and on L^p(S^2), p > 1 | standard | yes | yes |
| Besicovitch's covering theorem (R^3, bounded set of centres, bounded radii) | standard | yes | yes |
| Hardy's inequality on the half-line, constant 4 | standard | yes | yes; the version with holes is proved in the text |
| Steklov inequality on the ball, interior estimates for harmonic functions | standard | yes | yes |
| [OP4] inequality for int abs(grad abs(u))^2 | bbm_op4.tex, Theorem A | yes | yes; the proof was checked line by line (3.7) |
| Gilbarg-Trudinger, Theorem 8.12 (H^2 regularity, C^2 boundary) | used in bbm_op4.tex | yes | yes |
| [BBM], OP 4 | p. 101 | yes | see section 2 |

A1 uses from [BOS] only Theorem 1.1 (trivial range of E), Proposition 2.3, Proposition 2.5 and Theorem 2.7. These are the elementary and classical parts of that paper.

## 6. Attempts to break the statements

1. N parallel lines of length 1 with the same orientation in a bundle of width w. int V is about (pi/2) N; the energy is at least about c N^2 log(1/w) outside of the bundle, plus about N log(1/eps) inside. For w = eps^{1/8} both sides of Proposition 9 are of order N^2 k: the proposition is sharp in order and consistent.
2. Alternating orientations. E is of order N k while int N(y,2 rho_b) e is of order N^2 k, so Proposition 9 fails for such a configuration. Lemma 6 shows that it is not minimal: its trace on a sphere has a harmonic extension of energy about N w << N r. This is where minimality is used, and the proof uses it there.
3. A line at height h_0 above a flat wall with trace 1. X = pi l (2s - s_0) with s_0 = log(h_0/eps). (4.1) with q = 0.99 fails for s/s_0 > 342, so the configuration is excluded, correctly: the wall repels the line (image of the same sign).
4. Data with a loop (winding 2 pi over a width r along a curve in dG). The line sits at height about r, ||g||^2 >= c per unit length, X stops growing at h about r. Consistent with Theorem B.
5. Two singular points on a flat part of dG. The line is pushed to a height of order k^{-1/2}; log(d/eps) is about k there and nothing is lost.
6. Dense dipoles of size r at distance r on a piece of dG: ||g||^2 is about 1/r. E and V are at most of that order times the right factors. Infinitely many dipoles with sum r_i finite: linear superposition, consistent with the linear dependence on ||g||^2.
7. Trace e^{iMx_1} with M large: energy in B_{7/8} stays O(k^2) by Lemma 8, because the harmonic extension decays at depth 1/M and vortices screen the rest. Consistent.
8. Solutions that are not minimal: u = tanh(x_1/(2^{1/2} eps)) has int V of order 1/eps. So no version of the Main Theorem or of Theorem C holds for all solutions. The theorems do not claim it.
9. dG not connected, G not simply connected or not convex: the proof uses no topology and no convexity. Lemma 2.1 and the averaged projection work for every g in H^{1/2}(dG;S^1).
10. eps near 1, eps near eps_0: trivial, checked.
11. Consistency with what was known: for every g the logarithmic mean of int_G V_eps(u_eps) tends to (pi/2) L_G(g) (Corollary C of [OP4], from [BBM, Theorem 6]), and L_G(g) <= C ||g||^2. The Main Theorem is compatible with it, also in the linear dependence on ||g||^2.
12. Dimension 2. Both proofs carry over (translation invariant configurations are a special case of dimension 3 per unit length; A1 needs only other powers of t_j). For fixed g the bound of the potential in dimension 2 is known (Struwe 1993/94, del Pino and Felmer 1998, Laurain and Petrides 2024 for H^{1/2} data). So the analogue of Theorem B in dimension 2 is true, not false.
13. Numerical minimizers in the translation invariant case: section 4 (e).

No counterexample and no tension was found.

## 7. Literature check (short search of my own)

Searches on 22 December 2026: web searches for the open problem, for Theorem B and for Theorem C; the lists of papers that cite [BBM] (127) and [BOS] (20) in Semantic Scholar (all titles read).

- No later answer to OP 4 was found, and no statement like Theorem B or Theorem C.
- What was known about OP 4 itself. For fixed g one has E <= C_g log(1/eps), so [BOS, Theorem 1.1 and Proposition 1.3; (3.13) in Remark 3.3] already bound |u_eps| in H^1(K) for every compact K in G. [BOS, Corollary 1.4] is a global bound with the weight |1+log dist(x,dG)|^{-1}. [BBM, (6.11), p. 63] give int_G |grad|u_eps||^p -> 0 for p < 2. So the open part was the layer at the boundary. The paper has to say this. (I read these places in both papers; the literature worker reports the same.)
- For general g the ratio E(B_r)/(r log(r/eps)) is not bounded in balls close to dG. Theorem B together with [BOS, Theorem 1.1] would therefore leave a factor log(2+E/k) in the sum over the Whitney balls; Theorem C removes it. [BOS, p. 323] call this removal "tempting to believe" in suitable energy ranges. On the same page they say that "it would be interesting to extend our estimates to boundary value problems"; the Main Theorem does this for minimizers with data of modulus 1. Both remarks belong in the introduction of the paper.
- Dimension 2: for smooth data and minimizers the bound of int |grad|u_eps||^2 is due to Bethuel, Brezis and Helein (book of 1994, Section IX.3; quoted from the literature worker, I did not open the book).
- Canevari, Fu and Wang, arXiv:2606.27691 (preprint, June 2026): bound of the potential up to the boundary for minimizers, but for vacuum manifolds with finite fundamental group (S^1 is excluded), data with finitely many singular points and strongly convex domains. For S^1 they cite [BOS] (interior). Same hypothesis on the fundamental group in arXiv:2605.04442.
- Ignat, Nguyen, Slastikov and Zarnescu, arXiv:2606.04615: maximum principle |u| <= 1 and gradient estimates for S^{N-1}-valued limits. It is not an H^1 bound of the modulus for data with singularities.
- Sandier 2001: O(1) energy bounds for special data on strictly convex domains (already on the sheet). Dos Santos 2012, Contreras and Jerrard 2017, Roman, Sandier and Serfaty: energy expansions for special configurations or with magnetic field.
- Laurain and Petrides 2024: dimension 2, data in H^{1/2}. Ignat, Kurzke and Lamy, arXiv:1904.00856: dimension 2, solutions without vortices.
- Pigati and Stern, arXiv:2204.06491: limits of general critical points; densities need not be integers. It confirms that estimates of this kind need minimality for the structure of bundles of lines, and it contains no bound like Theorem C.

The full search belongs to the literature worker. As far as my search goes, Theorem B, Theorem C and the positive answer to OP 4 are new. The tools (averaged projection, stress tensor, clearing-out, monotonicity, Muckenhoupt-Wheeden/Wolff argument) are not new and should be credited.

## 8. Minor remarks (none is an error of the proof)

1. Step 3.2: say that C_* is also chosen so large that kap = eps/h <= 1/C_* < dist(supp rho, S^1)/2 (needed for Pi_a^kap = id on S^1) and that kap is smaller than half of the distance from supp rho to 1 (needed for "a core at x forces |W-1| >= c").
2. Step 3.1: the constant in O(th) depends on eta. Since eta is fixed first this is harmless; it should be said.
3. Step 3.3 (i): |u~| may exceed 1 in the layer (it is at most 3). The bound of V(u~) then has another constant. One line is enough.
4. Step 3.3: say explicitly that the parameter a may depend on h.
5. Lemma 6: state that only |u| <= 1 is used, not |trace| = 1, and define A for the sphere before the statement.
6. A1 (a): "for a.e. r" can be "for every r". The condition r >= 4 eps of Lemma 6 should be mentioned (r >= 2 eps^{1/8}).
7. A1 (b): give the constants (b1) pi/6, (b2) 32 int A_{i-1}^2, Q <= 66 int A^{*2}. They show that nothing depends on J or eps.
8. A1, meaning of Proposition 9: the sentence "N lines that stay together would have energy N^2 k per length" is right for lines within eps^{1/8} up to the factor 1/8.
9. First proof, Step 8: C_3 depends on c_d, c_d on A_3; J+1 >= k/8 holds for k > 700 even if C_3 = 10^6.
10. If the first proof is kept in the paper, mention the misprint in [BOS, p. 342] (exponent of k_0).
11. The confidence line and the "Meaning" remarks should not go into the paper.
12. C_G is finite but not explicit in any useful way (C_* has to be about exp(C/0.01), with C depending on eta, th, dl). Do not advertise the constant. In Step 5 (a) assume C_1 >= 1.
13. The paper has to say that the interior version of OP 4 was known since 2005 for fixed g (section 7). "Smooth boundary" can stay; d of class C^2 near dG and a C^2 boundary for the H^2 estimate are what is used.

## 9. Verdict

- Theorem B: VALID.
- Theorem C, proof A1: VALID. It is short, it uses only classical parts of [BOS], and I recommend it for the paper.
- Theorem C, first proof (Steps 7-8): VALID, as a second proof; it depends in addition on [BOS, Theorem 1.5].
- Proposition 9: VALID.
- Inequality [OP4]: VALID.
- Main Theorem: VALID. It answers Open Problem 4 as stated, positively and for all data.
- A3: VALID.

Errors: none. Gaps: none. Repairs: only the wording points of section 8.

Label. Now: "passed hostile audit". The label "verified (passed hostile audit and blind reconstruction)" needs the blind reconstruction of Theorem B (Steps 1-5) and of Theorem C (Lemmas 6-8 and A1). The two critical ideas that a reconstruction must reproduce are: (i) both halves of the energy on S_h are at most X'(h) + CE, and the sum of the two constants is < 1; (ii) the strong type estimate of Proposition 9.

Public sentence that I would accept:

"We answer Open Problem 4 of Bourgain, Brezis and Mironescu (Publ. Math. IHES 99 (2004), p. 101) positively: for every bounded domain G in R^3 with smooth boundary, every g in H^{1/2}(dG;S^1), every eps in (0,1) and every minimizer u_eps of the Ginzburg-Landau energy with u_eps = g on dG, one has int_G |grad |u_eps||^2 + int_G (1-|u_eps|^2)^2/(4 eps^2) <= C_G (1 + ||g||^2_{H^{1/2}}), where C_G depends only on G. In particular |u_eps| is bounded in H^1(G). The proof was checked internally (hostile audits); it has not been refereed."

Sentences that must not be used:

- "for all solutions" or "for all critical points" (false; only the inequality [OP4] holds for all solutions with |u| <= 1);
- "we prove the conjecture of Bethuel, Orlandi and Smets" (they call the estimate tempting to believe for suitable energy ranges and for all solutions; Theorem C is for minimizers);
- "int_G V_eps(u_eps) converges to (pi/2) L_G(g)" for general g (open; only the logarithmic mean is known);
- "e_eps = pi L_G(g) log(1/eps) + O(1) for all g" (does not follow; A3 bounds only the differences e_eps - e_{2 eps});
- "answers the open problems of the paper of 2004" (only OP 4);
- "verified by experts", "published", or the word "verified" before the blind reconstruction.

## 10. Comparison with audit A

AUDIT-A.md was opened at 18:33 UTC, after my first verdict had been sent (18:30 UTC). A has the same verdict on every statement and the same constants (pi/6, 64, 66, k >= 109, 0.98293). From A I took only the hint C_1 >= 1 and the remark on the regularity of dG (items 12, 13 of section 8). Nothing in A contradicts this report. From LIT.md I took the reference to the book of 1994 for dimension 2; the statement on the interior version of OP 4 I checked myself in [BOS].

## 11. Paper, Section 5

Object: `v1857.tex`/`v1857.pdf` in `/home/ubuntu/work/build/p181/versions/` (sha256 tex 064c09a2f0333cc9..., pdf 62e2a4c77a23...; both checked). Read line by line on 22 December 2026, 19:00-20:00 UTC: Section 2 (tools), Section 5 completely (pp. 17-22 of the PDF). Every line was recomputed. Script `audit/B/b7_section5.py`, output `b7_section5.txt`.

| place | verdict |
|---|---|
| (2) Section 5.3, "Small energy", p. 21 | VALID |
| (3) Lemma 5.2, pp. 18-19 | VALID |
| (4) Section 5.3, "The set S", p. 22 | VALID |
| Lemma 5.1, pp. 17-18 | VALID |
| Lemma 5.3, p. 19 | VALID |
| Proposition 5.4, pp. 20-21, now without a hypothesis on E | VALID |
| Section 5 proves Theorem C with a constant that does not depend on E, eps, R or the trace | VALID |

No error, no gap. No replacement of text is needed. Three optional changes of wording are at the end of this section.

### 11.1 Tools used by Section 5

- Lemma 2.1 and (2.5). OK. 3e - |grad u|^2 = e + 2V. Integration of Theta' from r to r' gives 2(1/r - 1/r') int_{B_r} V.
- Theorem 2.2 is [BOS05, Theorem 2.7] and [BOS05, Proposition 2.3] with N = 3; the hypotheses are quoted completely (r >= eps, dist > eps^{1/2}, Theta <= (r/eps)^{gamma_0}).
- The misprints in [BOS05]. I opened [PS23] = arXiv:2204.06491; footnotes 2 and 3 are on p. 51 and say what the paper says. I checked the effect on Theorem 2.2 myself. Footnote 2 concerns the bound |u| <= 1 + C eps^2/dist^2, which is not needed because |u| <= 1. Footnote 3: the right side of (A.21) has no power of eps. Then (A.23) follows from the last estimate on p. 347 for 2 < q <= 4, because (1-rho^2)^{q/(q-2)} <= (1-rho^2)^2: the power of eps is beta_q = (2-alpha_0)(q-2)/q > 0. (A.25) follows from this and from (A.20) with q = 2 (power 2(2-alpha_0)/3 for N = 3). Step 6 of the proof (scaling with r_0 = c eps^{beta_q/3}) then works for small alpha_0. So Theorem 2.1 and Proposition 2.3 of [BOS05] are correct as stated.
- Lemma 2.3 (averaging). OK. The mean factor 16/pi is one over the area; 2/kappa = max(16, 2 delta/eps); the core terms are kappa^2/delta^2 and kappa^2/eps^2, both at most C min(eps^{-2}, delta^{-2}) where they occur.
- (2.7), (2.12). OK. The covering lemma covers the centres (the set S), not the union of the balls. This is all that is used. The chosen ball that meets B_{r(x)}(x) has the larger or equal radius, because the radii are treated in decreasing order; so |x-x_l| < 2 r(x_l).

### 11.2 Lemma 5.1

(1) 2 (1024/49) = 41.8 <= 42. (2) W is smooth up to the sphere because f is; at delta_0 one has |W| <= 1/2, at delta = 0 one has |W| >= 3/4. t >= r'/2 >= 3r/8 gives the last inequality. (3) W - b is the harmonic extension of f - b; int |f-b|^2 <= r A by (5.3); |b| < 5/8; the set {|f| >= 3/4} has measure <= 64 r A <= 2 pi r^2; eps int V(f) >= c r^2/eps >= c r. Shell: 1-|W_a| <= C(1-|f|), so V(W_a) <= C V(f), and |d_r W_a|^2 <= C eps^{-2} (1-|f|)^2 <= C V(f). The competitor is continuous, in H^1(B_r), with trace f. OK.

### 11.3 (3) Lemma 5.2

- The part of S^2 with |w-w'|^2 < v is a cap of height v/2, so its area is pi v (0 < v <= 4). Hence the kernel s^{-2} beta(|w-w'|^2/s^2) has integral pi int_0^1 beta = 1 for all w and all s <= 1/2 (4/s^2 >= 16 > 1). So its derivatives in s and w have integral 0. They are bounded by C s^{-3} and vanish outside of the cap. OK.
- b = 0: C s^{-3} pi s^2 = C/s. b = mean value: Poincare's inequality in W^{1,1} of a cap with radius <= 1/2 has the constant C s. This gives C m_s. OK.
- (5.6): min(a,b)^2 <= a^{1/2} b^{3/2} with a = 1/s, b = m_s. OK.
- Jensen for the convex function sigma^{3/2} and Fubini: int m_s^{3/2} <= I, because the area of the cap does not depend on the centre and |w-w'| is symmetric. This replaces the maximal theorem. OK.
- (5.7): in the shell |grad W|^2 = |d_s f_s|^2 + (1-s)^{-2} |grad_tau f_s|^2; in {t < 1/2} the energy is at most C int (|f_{1/2}-b_1|^2 + |grad_tau f_{1/2}|^2). W is continuous, in H^1 and has the trace f. OK.
- Choice of s_0: s_0 = I^{-2/3} gives C(2 I^{2/3} + I^{2/3}); in the other case I < 2^{3/2}, so C I <= C I^{2/3}. The last term is <= C min(1,I) <= C I^{2/3}. For I = 0 the map f is constant and both sides are 0. OK.
- Scaling: A(x,r) = r A(unit sphere), int over the unit sphere of |grad_tau f|^{3/2} = r^{-1/2} int over dB_r of |grad_tau u|^{3/2}. OK.
- Test (`b7_section5.txt`): for f = exp(iM w_3), M = 0.1 to 300, the ratio A/I^{2/3} is at most 2.28; for f = tanh(w_3/delta), delta = 0.3 to 0.01, at most 1.88. It stays bounded.

### 11.4 Lemma 5.3

By (5.3) and l <= (l(l+1))^{1/2}: A(0,r) <= sum ||f_l|| (l(l+1))^{1/2} ||f_l||/r <= ||f|| ||grad_tau f||. So Lemma 5.2 is indeed not needed. ||f||^2 <= 4 pi r^2, ||grad_tau f||^2 <= 2 Phi'. The two alternatives follow with C_4 k Phi'^{1/2} >= Phi/2 or C_4 eps Phi' >= Phi/2. The interval has length 1/16. Second alternative: log(Phi(15/16)/Phi(7/8)) >= (1/32)/(2 C_4 eps) = 1/(64 C_4 eps), and Phi(15/16) <= C eps^{-2} because |grad u| <= C/eps in B_{1-eps}. First alternative: 1/Phi(7/8) >= (1/32)/(4 C_4^2 k^2). So Phi(7/8) <= 128 C_4^2 k^2 or <= 1. The bound does not depend on E. OK.

### 11.5 Proposition 5.4

- E < eps^{1/2} k: N(y, 2 eps^{1/8}) <= E/(2 eps^{1/8} k) < eps^{3/8}/2 < 1, and the integral is <= E. So the case is trivial and no hypothesis on E is needed. OK.
- J+1 >= k/8 for all k > 105.4 (computed; the crude inequality in the text gives k >= 109). OK.
- (a) A_j vanishes for |x| >= 5/8 + 1/16 = 11/16. For |x| < 11/16 and r < 2t <= 1/8 the closed ball lies in B_{13/16}; r >= 2 eps^{1/8} >= 4 eps. Mean over r in (t,2t): the first term by Jensen, the second is C (eps/t) E(B_{2t}(x)) <= C (eps/t) k^2 by Lemma 5.3. Division by k t^2: t^{-1} (t^{-3/2})^{2/3} = (t^{-3})^{2/3}. The remainder: eps k t^{-3} <= eps^{5/8} k/8 <= eps^{1/2} if eps^{1/8} k <= 1. Then (max f)^{4/3} and the maximal theorem in L^{4/3}; eps <= eps^{1/2} k <= E. OK.
- (b) Constants pi/6, 4 pi/3, 16 pi/3, 32, 64, (4+17^{1/2})^2 = 65.98 <= 66: all recomputed. The index i-1 = -1 occurs for i = 0, and t_{-1} = 1/16 is in the list. Q is finite: finite sum, mu has a bounded density with bounded support. The constants do not depend on J. OK.
- (c) 9/16 + 1/32 = 19/32 < 5/8. t_j >= 2 eps^{1/8}, monotonicity. OK.

### 11.6 (2) "Small energy", p. 21

- x in B_{3/4}: B_{1/4}(x) lies in B_1, Theta(x,1/4) = 4 E(B_{1/4}(x)) <= 4E < 4 eps^{1/2} k < eta_0 log(1/(4 eps)) for small eps. Theorem 2.2(a) with r = 1/4 gives |u| > 1 - sigma_0 in B_{1/8}(x). OK.
- Theorem 2.2(b) with r = 1/8: dist(x, dB_1) > 1/4 > eps^{1/2} and Theta(x,1/8) <= 8E <= (8 eps)^{-gamma_0}. So V <= C eps^2 8^4 (1+8E)^2 <= C eps^2 in B_{1/16}(x). Hence zeta = 2 eps V^{1/2} <= C eps^2 on B_{3/4}. OK.
- Delta zeta = -2|grad u|^2 - 2 u . Delta u = 2 eps^{-2} |u|^2 zeta - 2|grad u|^2. OK.
- grad zeta . grad(chi^2 zeta) = |grad(chi zeta)|^2 - zeta^2 |grad chi|^2, so the sign of the last step is right. |u|^2 >= 1/4 gives the first inequality. OK.
- Left side >= (2 eps^2)^{-1} int_{B_{1/2}} zeta^2 = 2 int_{B_{1/2}} V. Right side: 2 C eps^2 int |grad u|^2 <= 4 C eps^2 E, and int zeta^2 |grad chi|^2 <= C eps^2 int V <= C eps^2 E. So int_{B_{1/2}} V <= C eps^2 E <= C E/k. OK.
- So [BOS05, Theorem 1.1] is no longer needed. From [BOS05] only Theorem 2.7, Proposition 2.3 and the monotonicity formula (proved in the text) remain.

### 11.7 The set B_{1/2} minus S, p. 21

r = eps^{1/4}/2, |u| > 1 - sigma_0 in B_r(x) by the definition of S. Theta(x,r) <= Theta(x,3/8) <= C k^2 because B_{3/8}(x) lies in B_{7/8}. V(x) <= 16 C eps (1+C k^2)^2 <= C eps k^4 <= eps^{1/2} <= E/k. The last inequality is E >= eps^{1/2} k. OK.

### 11.8 (4) The set S, p. 22

- (5.10): log(eps^{1/4}/eps) = 3k/4. Upper bound by Lemma 5.3, because B_{3/8}(x) lies in B_{7/8}. OK.
- J' = floor(k/(8 log 4)) >= k/12 for all k > 144.2 (computed). Since 4 r_j = r_{j-1}, the sum telescopes to log(Theta(x,rho_b)/Theta(x,r_{J'})). All terms are >= 0, so one of them is at most 1/J' times the sum. By (5.10) this is <= (12/(eta_1 k)) N(x,rho_b) <= C. OK.
- (2.5) with the radii 2r and 4r: 2(1/(2r) - 1/(4r)) = 1/(2r), so int_{B_{2r}} V <= 2r (Theta(x,4r) - Theta(x,2r)) <= 2r (Theta(x,4r) - Theta(x,r)). 4r <= rho_b, so all balls lie in B_1. r Theta(x,r) = int_{B_r(x)} e. OK.
- |y-x| < r <= rho_b: B_{rho_b}(x) is contained in B_{2 rho_b}(y), so N(x,rho_b) <= 2 N(y,2 rho_b). OK.
- Covering: finitely many radii, S bounded and open. The potential is integrated over the balls with radius 2r(x_l), which cover S; the energy is integrated over the balls with radius r(x_l), which are disjoint. This is why the step with 2r and 4r is needed, and it is there. The disjoint balls lie in B_{1/2+rho_b/4}, contained in B_{9/16}. Then Proposition 5.4 with 2 rho_b = 2 eps^{1/8}. Besicovitch's theorem is not needed. OK.

### 11.9 Section 5 as a whole

- Conditions on eps_0, all with absolute constants: k >= 109; k >= 145; 2 eps^{1/8} <= 1/32; eps^{1/8} k <= 1; C k^2 <= (eps^{-3/4}/2)^{gamma_0}; C eps k^4 <= eps^{1/2}; exp(-1/(64 C_4 eps)) C eps^{-2} <= 1; 4 eps^{1/2} k < eta_0 log(1/(4 eps)); 8 eps^{1/2} k <= (8 eps)^{-gamma_0}. There are finitely many. None contains E, R or the trace.
- eps_0 <= eps <= 1/2: int V <= E <= log(1/eps_0) E/log(1/eps). OK.
- Order of the choices: sigma_0, gamma_0, eta_0 (Theorem 2.2), then c_0, C_4, then eps_0. No circle. Lemma 5.3 uses Lemma 5.1 only; Proposition 5.4 uses Lemmas 5.1, 5.2, 5.3; Theorem C uses Lemma 5.3, Proposition 5.4 and Theorem 2.2.
- Minimality enters only through Lemma 5.1. |u| = 1 on the sphere is never used, only |u| <= 1.
- Scaling to R: the factor is R^{-1} on both sides, eps becomes eps/R. OK.
- Citations. [BM01, Corollary 3.2] with s_1 = 0, p_1 = p', s_2 = 1, p_2 = p, theta = 1/2 and [BBM04, (5.36)] are the L^{p'}-W^{1,p} form; the L^infinity form follows on a set of finite measure ("a form of" is right). [Ada86, Proposition 3.1] is the inequality for measures (both places after LIT.md; I read (5.36) myself). Remark 5.5 is right: M_1 mu = sup t^{-2} mu(B_t), I_1 mu = int |x-y|^{-2} dmu, and the Wolff potential for alpha = 1, p = 2, n = 3 is int t^{-1} mu(B_t) dt/t.

### 11.10 Optional wording (not needed for the validity)

1. p. 21, "Small energy". Replace "and part (b) with $r=\frac18$ gives $V(x)\le C\eps^2$" by "and part (b) with $r=\frac18$ gives $V(x)\le C\eps^2$, since $\dist(x,\partial B_1)>\frac14>\sqrt\eps$ and $\Theta(x,\frac18)\le8E\le(8\eps)^{-\gamma_0}$ for small $\eps_0$".
2. p. 22. Replace "Since $e^t-1\le Ct$ for $0\le t\le C$, we get" by "Since $e^t-1\le e^Mt$ for $0\le t\le M$, where $M$ is the constant on the right side of the last inequality, we get" (the two constants C in the sentence are different).
3. p. 22, in the next display. Replace "$\le2r\bigl(\Theta(x,4r)-\Theta(x,2r)\bigr)\le\frac CkN(x,\rho_b)\,r\,\Theta(x,r)$" by "$\le2r\bigl(\Theta(x,4r)-\Theta(x,2r)\bigr)\le2r\bigl(\Theta(x,4r)-\Theta(x,r)\bigr)\le\frac CkN(x,\rho_b)\,r\,\Theta(x,r)$".
