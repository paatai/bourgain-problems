# AUDIT B of P181 (Open Problem 4 of Bourgain, Brezis and Mironescu)

Hostile audit, auditor B, 22 December 2026, begun 17:57 UTC. The report of the other auditor was not read before the first verdict was written.

Objects: `audit/CONSTRUCTOR-frozen-1751.md` (sha256 930e71ab..., checked) and `audit/ADDENDA-frozen-1800.md` (sha256 6c8f22be..., checked). Scripts and outputs: `audit/B/`.

STATE OF THIS FILE: closed, 22 December 2026, 20:57 UTC. The final verdict refers to v4, tex sha256 425143c1... (section 15). Sections 1-10: the frozen proof. Section 11: Section 5 of the paper (v1857). Section 12: comparison of the complete paper (v-install-1). Section 13: the six blind reconstructions. Section 14: v-install-3, printed sheets, verdict. Section 15: v4, released.

## 0. Verdict in short

| statement | verdict |
|---|---|
| Theorem B (weighted energy up to the boundary) | VALID |
| Theorem C, proof by A1 (Proposition 9) | VALID |
| Theorem C, first proof (Steps 7-8, Lemma 9) | VALID (it also rests on [BOS, Theorem 1.5]) |
| inequality [OP4] for int abs(grad abs(u))^2 | VALID |
| Main Theorem (answers OP 4) | VALID |
| A3 (0 <= e_eps - e_{2 eps} <= C_G (1 + norm(g)^2)) | VALID |
| Theorem D and the bound of the Jacobian (answers OP 1), as in Section 6 of the paper | VALID (section 12) |
| the paper, v-install-1 (all sections) and all changes up to v4 | all theorems, corollaries and proofs VALID, no gap; the one false clause in a remark (Section 8.4, question 1; section 12.6, W7) is corrected since v-install-3b |
| the blind reconstructions B-1, B-2, C-1, C-2, D-1, D-2 | all VALID and complete (section 13) |

No error and no gap was found in the theorems and proofs. The remarks in section 8 are cosmetic. In v-install-3 the attribution of the two-dimensional result (W1) and the description of the hints (W5) are corrected; the false clause in Section 8.4 (W7) and the ambiguous sentence after Corollary 1.1 (W8) are corrected in v-install-3b (13679659...) and in v4.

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
| (sheet P178, [BBM], p. 100) "OP 1. Let u^eps be a minimizer of E_eps in H^1_g with g in H^{1/2}(Omega;S^1). Is it true that int_G \|u^eps_{x_i} ^ u^eps_{x_j}\| <= C for all i, j as eps -> 0?" | int_G \|Ju_eps\| <= C_G (1 + \|\|g\|\|^2), Theorem A of the paper; checked in section 12. |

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

(e) `audit/B/b3_strip.py`, outputs `b3_single.txt`, `b3_dipole.txt`, `b3_nested.txt`, `b3_random.txt`. Numerical minimizers (L-BFGS, several starting maps, 3 grid points per eps) in the translation invariant case: cross-section (R/Z) x (0,1/2), data with loops (products of Blaschke factors and their conjugates) on the lower side, 1 on the upper side. K_0 is the Dirichlet integral of the harmonic extension, V the potential, WB the weighted energy of Theorem B, M = int abs(grad abs(u))^2, all per unit length. The four numbers in a cell belong to 1/eps = 32, 64, 128, 256.

| data | V/(1+K_0) | WB/(1+K_0) | M/(1+K_0) |
|---|---|---|---|
| one loop of scale 2^-2 | .165 .182 .183 .183 | .675 .689 .658 .616 | .228 .206 .204 .199 |
| one loop of scale 2^-4 | .107 .157 .196 .208 | .584 .662 .721 .724 | .333 .286 .251 .226 |
| one loop of scale 2^-6 | .035 .067 .111 .162 | .423 .511 .593 .674 | .340 .370 .335 .295 |
| dipole, scales .05/.2 | .142 .200 .254 .274 | .700 .811 .901 .924 | .434 .373 .321 .305 |
| dipole, scales .02/.1 | .070 .110 .166 .225 | .535 .645 .748 .844 | .404 .406 .384 .334 |
| dipole, scales .01/.03 (the minimizer has no vortices) | .033 .063 .061 .028 | .392 .503 .568 .545 | .342 .312 .113 .023 |
| 3 nested loops | .125 .169 .201 .215 | .698 .791 .841 .837 | .370 .320 .268 .244 |
| 5 nested loops | .089 .125 .160 .190 | .560 .688 .784 .836 | .363 .375 .348 .314 |
| 7 nested loops (1/256 not finished in 20 minutes) | .097 .106 .124 | .580 .600 .658 | .388 .362 .348 |
| 6 random loops | .042 .074 .116 .163 | .439 .552 .665 .761 | .316 .378 .383 .358 |
| 12 random loops | .065 .060 .072 .085 | .546 .594 .638 .654 | .351 .231 .198 .147 |
| 24 random loops | .040 .053 .070 .074 | .438 .536 .614 .652 | .298 .302 .276 .181 |

All ratios stay below 1, while E itself grows like log(1/eps) and K_0 goes up to 54. Where the ratios still increase, the smallest loops are not yet resolved by eps; for one loop V tends to pi/2 per unit length. This is what Theorem B and the Main Theorem say. It is a plausibility test only: local minimizers of a discrete problem, dimension 2 times a line.

(f) `audit/B/b7_section5.py`, output `b7_section5.txt`: constants and thresholds of Section 5 of the paper, see 11.3-11.8.

(g) `audit/B/b6_flux.py`, output `b6_flux.txt`: the flux T(h) of Step 1 must be constant in h when both walls are flat. For one loop of scale 1/4 the oscillation of T, divided by max X'(h), is 0.0118, 0.0034, 0.0009 for 3, 6, 12 grid points per eps (1/eps = 32), and 0.0087, 0.0022 for 3, 6 points (1/eps = 64). It goes to 0 like the square of the grid size. So the larger oscillations of T that `b3_random.txt` shows for 3 points per eps are grid errors, and (1.1) is confirmed.

(h) `audit/B/b8_torus.py`, output `b8_torus.txt`: solid torus with tube radius 1 and axis radius 3, g = e^{i theta} (degree 1 in each cross-section, L_G(g) = 0). Energy of the best map with one vortex circle, eps = 10^-1 to 10^-6: E/log(1/eps) falls from 67.4 to 49.5 and stays above the lower bound 2 pi^2 (b-a) = 39.5 of its limit; the circle moves to the inner wall. Used for 12.6, W7.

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
- Dimension 2: for smooth data and minimizers the bound of int |grad|u_eps||^2 is due to Bethuel, Brezis and Helein (book of 1994, Section IX.3; quoted from the literature worker, I did not open the book), for star-shaped domains; Struwe removed this restriction. For all data in H^{1/2}: Monteil, Rodiac and Van Schaftingen 2021, Theorem 7.3 (iii) (opened).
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

- Theorem D and the bound of the Jacobian (paper, Section 6): VALID. It answers Open Problem 1 as stated, positively and for all data (section 12).

Errors in theorems and proofs: none. Gaps: none. Repairs: the wording points of section 8, and 12.6 (one of them, W7, corrects a false clause in a remark of the paper).

Label. "verified (passed hostile audit and blind reconstruction)" is supported for both open problems.
- Hostile audit: OP 4 by A and B; OP 1 by C and, with the comparison of the paper, by B.
- Blind reconstruction: each of Theorems B, C, D has a valid and complete proof by a worker that had only the statement and quoted facts, without any hint (B-1, C-1, D-1). The label rests on these. The second runs (B-2, C-2, D-2) had an outline of our proof as a hint; they count as further checks, not as blind reconstructions in the strict sense (section 13).
- The label does not mean more: authors, auditors and reconstructing workers use the same AI model; no human has checked the proofs; the paper is not refereed.

Public sentence that I would accept:

"We answer Open Problem 4 of Bourgain, Brezis and Mironescu (Publ. Math. IHES 99 (2004), p. 101) positively: for every bounded domain G in R^3 with smooth boundary, every g in H^{1/2}(dG;S^1), every eps in (0,1) and every minimizer u_eps of the Ginzburg-Landau energy with u_eps = g on dG, one has int_G |grad |u_eps||^2 + int_G (1-|u_eps|^2)^2/(4 eps^2) <= C_G (1 + ||g||^2_{H^{1/2}}), where C_G depends only on G. In particular |u_eps| is bounded in H^1(G). In the interior of G this was known (Bethuel, Orlandi and Smets 2005). The proof is AI-generated; it was checked by AI agents only and has not been refereed."

For Open Problem 1: "We also answer Open Problem 1 of the same paper positively: int_G |Ju_eps| <= C_G (1 + ||g||^2_{H^{1/2}}) under the same hypotheses, where Ju is the vector of the 2 x 2 minors of the gradient. As far as we know this is new in dimension three, also in the interior of G." (with the same last sentence)

Sentences that must not be used:

- "for all solutions" or "for all critical points" (false; only the inequality [OP4] holds for all solutions with |u| <= 1);
- "we prove the conjecture of Bethuel, Orlandi and Smets" (they call the estimate tempting to believe for suitable energy ranges and for all solutions; Theorem C is for minimizers);
- "int_G V_eps(u_eps) converges to (pi/2) L_G(g)" for general g (open; only the logarithmic mean is known, and only for simply connected dG);
- any statement with L_G(g) and the energy without the hypothesis "dG simply connected" (false for a solid torus, 12.6, W7);
- "e_eps = pi L_G(g) log(1/eps) + O(1) for all g" (does not follow; A3 bounds only the differences e_eps - e_{2 eps});
- "answers all open problems of the paper of 2004" (only OP 1 and OP 4; OP 3 and the first part of OP 2 are due to Bethuel, Orlandi and Smets);
- "verified by experts", "published", or "verified" without the words in brackets;
- "proved again independently, twice" without saying that one run of each pair had an outline of our proof.

## 10. Comparison with audit A

AUDIT-A.md was opened at 18:33 UTC, after my first verdict had been sent (18:30 UTC). A has the same verdict on every statement and the same constants (pi/6, 64, 66, k >= 109, 0.98293). From A I took only the hint C_1 >= 1 and the remark on the regularity of dG (items 12, 13 of section 8). Nothing in A contradicts this report. From LIT.md I took the reference to the book of 1994 for dimension 2; the statement on the interior version of OP 4 I checked myself in [BOS].

## 11. Paper, Section 5

Object: `v1857.tex`/`v1857.pdf` in `/home/ubuntu/work/build/p181/versions/` (sha256 tex 064c09a2f0333cc9..., pdf 62e2a4c77a23...; both checked). Read line by line on 22 December 2026, 18:58-19:08 UTC: Section 2 (tools), Section 5 completely (pp. 17-22 of the PDF). Every line was recomputed. Script `audit/B/b7_section5.py`, output `b7_section5.txt`.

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

## 12. Paper, complete comparison (v-install-1)

Object: `/home/ubuntu/work/build/p181/versions/v-install-1.tex/.pdf` (30 pages; sha256 tex cf3c200d34bc814f..., pdf 00c1406141f01f4a..., both checked). The installed files `papers/p181-ginzburg-landau-minimizers-modulus-jacobian.tex/.pdf` have the same sums. Read on 22 December 2026, 19:17-19:33 UTC: abstract, Sections 1-8, Tables 1 and 2, provenance, all 34 references. Every formula of Sections 2, 3, 4, 6, 7, 8 was recomputed; Section 5 was recomputed for v1857 (section 11) and here only its changed lines. Compared with `P181/CONSTRUCTOR.md` (930e71ab...), `P181/ADDENDA.md`, `P178/CONSTRUCTOR.md` and `P181/LIT.md`.

**Result. All theorems, corollaries and proofs of the paper are right and complete; no forbidden sentence. One clause in a remark (Section 8.4, question 1) is false without the hypothesis "dG simply connected" (W7). Outside of the mathematics one attribution (W1) and the description of the hints in the provenance (W5) should be corrected.**

### 12.1 Statement by statement

| paper | audited source | verdict |
|---|---|---|
| Theorem A, (1.3) | P181 Main Theorem; P178 Main Theorem | VALID |
| Theorem B, (1.4) | P181 Theorem B | VALID |
| Theorem C, (1.5) | P181 Theorem C; proof of Section 5, see section 11 | VALID |
| Theorem D, (1.6), first integral | P178 Theorem D | VALID |
| Theorem D, (1.6), second integral (local bound of abs(Ju)) | not in the source; from Lemma 6.1 (c) | VALID |
| Corollary 1.1 | A3 is the case eps' = 2 eps; here all eps < eps', factor 2 C_G log(eps'/eps) | VALID |
| Lemma 2.1, Theorem 2.2, Lemma 2.3, Section 2.5 | P181 Steps 2, 6, 7; [BOS05] | VALID; Theorem 2.2 is quoted with all hypotheses |
| Proposition 3.1, Lemma 3.2 | [OP4], Theorem A and Lemma GN | VALID |
| Lemmas 4.1-4.4, Steps 1-6, large eps | P181 Steps 1-5 | VALID |
| Remark 4.6, homogeneous form | new | VALID (12.2) |
| Lemmas 5.1-5.3, Proposition 5.4, Section 5.3 | section 11; the changed lines of v1913 and v-install-1 | VALID |
| Lemma 6.1 (a), (b) | P178 (6.2), (6.3) | VALID |
| Lemma 6.1 (c) | new | VALID |
| (6.6), (6.7), Lemma 6.2, (6.8)-(6.12), Section 6.6 | P178 Steps 1-5 | VALID |
| Remark 6.3 (both lower bounds) | new | VALID |
| (7.1), Remark 7.1, Section 7.3 | P181 Part III; P178 Step 6; A3 | VALID |
| (8.1), (8.2), data g_N, tanh | partly [OP4], Corollary C; partly new | VALID |
| Tables 1 and 2, list of conditions for eps_0 (Section 6.5) | new | complete, and the order of the choices has no circle |

### 12.2 Section 4 and the homogeneous form (special interest 1)

Section 4 has the structure of Part I of the source. All constants were recomputed once more:

- (4.2): X' - T and X' + T are exactly the two integrals; abs(T_ij) <= 3e; T(h') <= 2E/h_0 at one level.
- (4.5): 1/max(s_*, log(d/eps)) <= 2/log(2 + d/eps), because log(2+t) <= 2 max(1, log t).
- Lemma 4.2: alpha^2 = 3 pi/(2 (pi-eta)^3); eta = 1/200 gives 0.6111 + 0.3757 < 0.987.
- Lemma 4.3: I_1 = (2/pi) F^2 s' int psi(t)/t dt and I_2 = F^2/(pi (1-cos)) s'^{-3} int psi(t) t dt are right; C_2 depends on eta only.
- Lemma 4.4: mean of abs(grad beta_a(W))^2 over the angle = abs(grad W)^2/(2 r^2); the factor (pi/2) rho log(1/kappa) is right.
- (4.16)-(4.19): the only logarithm outside of the main term is in the thin layer, and eps (1+k_h) <= h removes it. The cores cost C m(h)/h. a may depend on h; abs(u~_a) <= 2. Both points are now in the text (remarks 3 and 4 of section 8).
- (4.23), (4.24): I <= a_0 + 2 (I P)^{1/2} gives I <= 4P + 2 a_0; on a hole V_eps(U) >= 4 theta^2/eps^2.
- (4.28)-(4.34): gamma = 100/99, factor gamma/(gamma-1) = 100; s_1 = s_* e^{2 C_1}, C_1 >= 1.

Remark 4.6 is right. The number 1 in K = 1 + norm(g)^2 is used at one place only, in Lemma 4.1 for the set {d >= h_0}. There abs(w) < 1/2 gives 1 - abs(w) > 1/2, the function 1 - abs(w) is in H^1_0(G), and Poincare's inequality gives abs({abs(w) < 1/2}) <= 4 int (1-abs(w))^2 <= C norm(g)^2. I went through all estimates of Sections 3, 4 and 7 with the question whether another additive constant occurs: (2.8), (3.3), (4.2)-(4.5), (4.16)-(4.34), (7.1) and Section 7.3 are linear in X, Y, E, norm(g)^2. None occurs. Theorems C and D have none by their form. BLIND-B-1 (item 10) found the same form independently. For constant g both sides are 0, as it must be.

### 12.3 Section 6 against P178/CONSTRUCTOR.md

- Lemma 6.1. (a): the right side of (6.1) equals (1/2)(zeta+tau)^{1/2} b^2 + (1/2)(1+tau)(zeta+tau)^{-1/2} a^2 >= (1+tau)^{1/2} ab. (b): the identity (6.5) was derived again; the limit tau -> 0 is monotone. (c): H <= zeta^2/(4 tau^{1/2}) = eps^2 V/tau^{1/2}; tau = eps^2 gives the constants 1/2 and 1/4 of (6.4).
- (6.6): t_1 = 8t/7 <= 8/35, B_{t_1}(x) in B_1. Lemma 5.3 has no hypothesis on the energy or the trace, so it may be used at every scale. This is weak point (a) of the source; it is in order.
- Lemma 6.2. (a): 50/81 = 0.6173, plus 0.04 for the shell, is less than 2/3. (b): log-derivative >= 1/(2t) on G; int_B dt/t >= (i/2) log 2; the part below 2^{i/4} eps has at most (i/4) log 2; (6/4) log 2 > 1. (c): M intervals of length 4 eps, so M >= 2^{i/4}/4; z_l in B_{7/8} because 11/16 + 1/32 < 7/8.
- (6.8): Theorem 2.2 (b) is used with sigma_1 <= sigma_0, r = 2^i eps >= eps, dist > eps^{1/2}, C i^2 <= 2^{gamma_0 i}.
- (6.9)-(6.12): the balls are centred in the vorticity set; radius 6 * 2^i eps <= 6/64 < 1/5; the disjoint balls lie in B_{19/32}, inside B_{5/8}; the sum of i^3 2^{-i/4} is finite; 2^{-I} <= 128 eps.
- Section 6.6: the first half of (1.6) is used in the balls B_{3/8}(x_l) also for eps between (3/8) eps_0 and eps_0, where it is trivial. In order.
- Remark 6.3: c i^{-4} 2^i eps follows from the proof with m log 2 >= 4 log i + C + 1. The second lower bound follows from [BBO01, Theorem 3, p. 447] and [BBO01, Theorem 2, p. 445] (both opened): with delta = delta_1 i^{-1/2} one gets P >= c i^{-9/2}. It confirms Lemma 6.2 by a different route, which uses minimality only through (6.6).

The local bound of abs(Ju) in Theorem D is stronger than what the source states (the source has the Jacobian only in the global theorem). Its proof, (6.4) with a cut-off function between B_{1/2} and B_{5/8}, is right.

### 12.4 Sections 3, 7 and 8

- Section 3: (3.3) with 3 norm(g)^2 + 90 C_0 int V; 4 (2+3^{1/2}) = 14.93 < 15. The approximation in Lemma 3.2 is in W^{1,6} against L^{6/5}. In order.
- Section 7.1: abs(x-x_i) <= (4/19) r_i; overlap at most 33^3; t^3-3t-2 = (t-2)(t+1)^2.
- Section 7.3: with n steps the factor is n((eps'/eps)^{2/n} - 1) -> 2 log(eps'/eps). Contains A3 (with another constant).
- Section 8.1: pi L_G(g) <= int abs(Ju) for every map with trace g. [BBM04, pp. 2-3 and Lemma 3] opened: L_G is defined with the geodesic distance of the closure of G, and the integral depends only on g and on Phi on dG. The replacement of Phi by min_y (Phi(y) + d_G(x,y)) is right. (8.2): f' = 2 int V from the two one-sided inequalities; the limit is [BBM04, Theorem 6]. Data g_N: norm(g_N)^2 <= C N and L_G = 2N. In order.
- Section 8.2: "four places" is complete: (4.4), (4.15), Lemma 5.1, part (a) of Lemma 6.2. The solution tanh(x_1/(2^{1/2} eps)) is in [BOS05, p. 320, footnote 1]; the range eps^{-gamma} is their footnote 10.
- Section 8.4: the three questions are open also after the audits. "The limit could only be (pi/2) L_G(g)" follows from (8.2) only for simply connected dG; Section 8.1 has this hypothesis, Section 8.4 does not repeat it. See W7. (In the first version of this section I had called the sentence right.)

### 12.5 The introduction against LIT.md, Section 5 (special interest 2)

| sentence of the paper | evidence | verdict |
|---|---|---|
| OP 1-4, quotation | [BBM04, pp. 100-101] | right |
| minimal energy, compactness for p < 3/2, interior bounds for p < 2 | [BBM04, Theorems 6, 7', 8] | right |
| OP 3 and the first part of OP 2 solved by [BOS03, BOS04]; note added in proof, p. 114 | text of p. 114, item 2) | right |
| second part of OP 2 "is answered in another unrefereed AI-generated note" (P179) | sheet of P179: compactness up to the boundary, 15 pages | right |
| dimension 2, smooth data: [BBH94, IX.3], [CM95, CM96], [Mir94], [Hon97], [Bre94, p. 234 and Theorem 7] | [Bre94] opened (pp. 229-236); LIT.md 1.2 | right, except that BBH94 needs star-shaped G: W1 below |
| dimension 2, data in H^{1/2}: [MRV21, Theorem 7.3(iii)], [LP24, (3.2)] | MRV21 opened (Prop. 6.2, Theorem 7.3) | right |
| int abs(grad abs(u))^p -> 0 for p < 2 | [BBM04, (6.11)] | right |
| interior answer to OP 4 follows from [BOS05, Theorem 1.1, Proposition 1.3] and [BBM04, (5.4)] | opened | right; it says clearly that this part was known |
| closed manifolds: [Ste21, (A.14), (A.15)] | LIT.md 1.1 | as in LIT.md |
| weight abs(1+log dist)^{-1}: [BOS05, Corollary 1.4] | (1.5), p. 321 | right |
| "it is tempting to believe", "for suitable energy ranges" | [BOS05, p. 323] | exact quotation; the paper adds "for minimizers" |
| not possible for all solutions without a restriction on the energy | [BOS05, p. 320] | right |
| bound along a sequence, idea of [Str93], factor 4/3 | recomputed; LIT.md 3I | right |
| Jacobians of general maps are not bounded in L^1 | [BOS03, p. 382], [ABO05, Remark (iv)] | as in LIT.md 5B |
| weight 1-abs(u)^2: [BOS05, (3.12), p. 332] | opened | right |
| special data: [Riv96, LR99, San01, BBO01, Chi05, CFW26] | LIT.md 1.1 | as in LIT.md |
| "as far as we know ... have not been answered before"; "Theorems B, C and D are new"; "our search was limited"; book of 2021, Section 13.6 not read | LIT.md 0, 5A, 5B, 5D | right, and as careful as LIT.md asks |
| list of the papers of which only abstracts or first pages were seen | LIT.md 5D, 3I | right |
| averaging: [FF60] after [BBM04, p. 53], [HKL86, Lemma 2.3], [HKL88, Lemma A.1] | p. 53 opened; LIT.md 3A | right |
| Muckenhoupt-Wheeden, Adams, Hedberg-Wolff | LIT.md 3F | right |

References: 34 items; every item is cited, and every citation has an item (script). Volume, year and pages of the 28 items with page ranges agree with LIT.md (script, all three on the same line of LIT.md). Of the other six, [BBH94], [BM21], [CFW26] agree with LIT.md; [GT01], [Ste70], [PS23] are NOT in LIT.md, and I compared them with Crossref and arXiv (arXiv:2204.06491 gives "Ars Inveniendi Analytica (2023), Paper No. 3"): right. Not checked: the number of pages of [PS23], and the second entries (errata, companion notes) except [BBO01], [CM95], [LR99].

### 12.6 Does the text say more than the audits allow? (special interest 3)

No, with two exceptions: a missing hypothesis in Section 8.4 (W7) and a phrase in the provenance (W5). In detail:

- "all solutions": used only for Proposition 3.1, Lemma 6.1, Lemma 2.1, Theorem 2.2 and for quotations of [BOS05]. Section 8.2 says that Theorem C and the first half of (1.6) are false for general solutions, and that Theorem C says nothing about them.
- The remark of [BOS05, p. 323] is quoted as a suggestion for all solutions. The paper does not claim to prove it.
- Convergence of the potential or of the Jacobian is called open (Sections 8.1, 8.4). Only the logarithmic mean is stated.
- No expansion with O(1) error is claimed; Corollary 1.1 is about increments.
- OP 2 and OP 3 are not claimed; OP 1 and OP 4 are.
- Provenance and abstract: AI-generated, unrefereed, not checked by a human: right. The number of audits and reconstructions is right (`P178/BLIND-D-2.md` is of 19:23 UTC and therefore not in v-install-1). The part on OP 1 has now been read by two auditors (C, and B in this section). One phrase is literally true but too favourable: "one sentence of hint", see W5.

Changes that I recommend:

- **W1 (attribution, should be done).** Section 1.3, "Dimension two". G is there any smooth bounded simply connected domain. The results of [BBH94] are for star-shaped domains; Struwe removed this restriction ([Bre94, pp. 229-230]; [MRV21, after Remark 7.5]; [Hon97, introduction]). Replace "proved that $\int_G|\nabla|u_\eps||^2$ is bounded. For every" by "proved that $\int_G|\nabla|u_\eps||^2$ is bounded. (The results of \cite{BBH94} are for star-shaped $G$; Struwe removed this restriction, see \cite[pp.~229--230]{Bre94}.) For every".
- W2 (optional). Section 1.3, "Dimension three, the modulus", after the first sentence: "For the potential term the bound $o(\log(1/\eps))$ was known for all $g$ \cite[Corollary~5.6]{ABO05}." (LIT.md 5A.)
- W3 (optional). Remark 4.5. "The minimality of $u$ is used only in" -> "Apart from $|u|\le1$ and the equation \eqref{eq:GL}, which gives \eqref{eq:halves}, the minimality of $u$ is used only in"; "is essential:" -> "is essential in this proof:". BLIND-B-2 proves Theorem B with another density; there both halves have the constant pi/4, and (4.2) is not needed.
- W4 (optional). Section 1.4, Theorem D: "decreases faster than $2^{-ci}$" -> "decreases at least like $2^{-ci}$, with some $c>0$,".
- **W5 (provenance, should be done; also on the sheet of P181).** "in one of the two cases together with one sentence of hint". The three hints are single sentences, but each is an outline of our proof; the one for Theorem B contains the competitor as a formula, Hardy's inequality and the instruction to check that the sum of the constants is less than 1. Replace \CHECKTEXT by (fitted to the first sentence of v-install-2): "The parts on Open Problem~4 and on Open Problem~1 were each read by two AI referees who were asked to find errors; one of these referees read the complete paper. Theorems~\ref{thm:B}, \ref{thm:C} and~\ref{thm:D} were each proved again twice by AI workers that had not seen our proof: once from the statement and known facts from the literature (for Theorem~\ref{thm:D} also Theorems~\ref{thm:B} and~\ref{thm:C}), and once with one additional sentence that outlines our proof. All these workers use the same AI model, so common blind spots are possible." At 19:32 UTC I had called this phrase right, after reading only the heads of the files; I corrected this at 19:42 UTC.
- W6 (optional). Abstract of the working copy: "were known in dimension two and, for the modulus and the potential term, in the interior of $G$, by a theorem of Bethuel, Orlandi and Smets" can be read as if the result in dimension two were also theirs. Clearer: "were known in dimension two. For the modulus and the potential term they were also known in the interior of $G$, by a theorem of Bethuel, Orlandi and Smets."
- **W7 (a false clause in a remark; must be done).** Section 8.4, question 1: "By (8.2) the limit of the first integral could only be $\frac\pi2L_G(g)$." (8.2) is proved for simply connected dG. Without this hypothesis the clause is false. Example: G = solid torus (tube radius a, axis radius b > a), g = e^{i theta}, theta = angle in the cross-section. g is smooth with values in S^1, so T(g) = 0 and L_G(g) = 0. Every cross-section carries the degree 1, so e_eps >= 2 pi (b-a) (pi log(1/eps) - C). As f' = 2 int V, the mean of int V over log(1/eps) tends to at least pi^2 (b-a) > 0. (`audit/B/b8_torus.txt`: a = 1, b = 3.) Replace the two sentences after the question by: "If $\partial G$ is simply connected, then by \eqref{eq:meanV} the limit of the first integral could only be $\frac\pi2L_G(g)$, and for the second one \eqref{eq:lowerJ} suggests $\pi L_G(g)$."
- **W8 (v-install-2 only, should be done).** The new sentence after Corollary 1.1, "... and the leading term $\pi L_G(g)\log(1/\eps)$ were known \cite[(5.4) and Theorem~6]{BBM04}; for general $\partial G$ see \cite[Corollary~5.6]{ABO05}", can be read as if the leading term were the same for every G. I opened [ABO05] (version of 10 October 2005): the constant in Corollary 5.6 is the least mass of a current in a prescribed cobordism class (beta_2 = pi). Replace the last clause by: ". For general $\partial G$ and fixed $g$ the leading term is $\pi M\log(1/\eps)$, where $M$ is the least mass of a rectifiable one-dimensional current in $\overline G$ in a homology class determined by $g$ \cite[Corollary~5.6]{ABO05}; here $M>L_G(g)$ is possible, for instance if $G$ is a solid torus and $g$ is smooth and has degree one on the meridians."
- W9 (optional, v-install-2). After (4.4): [ABO05, (5.5)] is O(log(1/eps)) for fixed g, without the dependence on g. "(This bound for $E$ is known for simply connected $\partial G$ \cite[(5.4)]{BBM04}; for general $\partial G$ and fixed $g$ see \cite[(5.5)]{ABO05}.)"

W1-W3 were sent to the coordinator at about 19:32 UTC, W5 and W6 at about 19:42 UTC, W7-W9 at about 19:46 UTC.

### 12.7 Changes against v1857, and changes after v-install-1

- v1857 -> v1913: my three wordings of 11.10 (all entered as proposed), Remark 4.6, the first part of Remark 6.3, the list for eps_0, Table 2, the footnote on [PS23]. All right.
- v1913 -> v-install-1: "and z_l in B_{7/8}" (needed for (6.7)); "with abs(u) <= 1" in the quotation of [BBO01, Theorem 3]; the function min_y(Phi(y) + d_G(x,y)) in Section 8.1; the one-sided argument for f' in Section 8.1. All right.
- v-install-2 (draft), sha256 bff6e69ee367..., the 11 changes listed in `CHANGES-after-v-install-1.txt`: all compared; right, except W5 and the ambiguity W6. I opened the sources of the new sentences: [MRV21, Proposition 6.2 and Theorem 7.3 (iii), (vi)], and the erratum of Sandier 1998 (J. Funct. Anal. 171 (2000) 233), which says that for g in H^{1/2} the energy of the extension cannot be controlled by the H^{1/2} norm.
- v-install-2, frozen at 19:42 UTC, tex sha256 a3be8753389b..., pdf 49cdf1170a95..., 31 pages: compared with v-install-1 word by word (15 places). W1-W4 are entered as proposed. New provenance sentence "one of these referees read the complete paper": right. The [ABO05] sentence on the potential term (o(log(1/eps)) for all g) is right: Corollary 5.6 with (1.5), k = 2, opened. The sentence on the companion paper (switched off) is right. Still to change: W5, W7, W8; optional W6, W9.

- v-install-3, frozen at 19:50 UTC, installed: see section 14.

## 13. Blind reconstructions

Files: `P181/BLIND-B-1.md`, `BLIND-B-2.md`, `BLIND-C-1.md`, `BLIND-C-2.md`, `P178/BLIND-D-1.md`, `BLIND-D-2.md`. I recomputed every step of all six, in one pass each, before 19:40 UTC on 22 December 2026 (exception: Section 8 of D-2, a weaker result that is not used, was only read). Their authors are AI agents. What they were given I compared with the kickoff files (`coord/kickoffs/p181_blind_*.txt`, `p178_blind_*.txt`). The three files without hint contain the statements, known facts, a list of possible counterexamples and a list of points for the final check, but no outline of our proofs. They do give away the decomposition into Theorems B, C, D; for D the bound (I), E(B_{7/8}) <= C log(1/eps)^2, as a first statement to prove; and in the list of points for B the words "admissibility of competitors; numerical constants that must be smaller than 1". I cannot check that the workers kept the rule not to open the repository.

**Result: all six are VALID and complete. They contain more than was asked: BLIND-D-1 proves Theorem C as well, and BLIND-D-2 proves Theorems B and C as well.**

| theorem | file | hint | uses | verdict |
|---|---|---|---|---|
| B | BLIND-B-1 | none | minimality, abs(u) <= 1, smoothness in G | VALID |
| B | BLIND-B-2 | outline of our proof (one sentence) | the same | VALID |
| B | BLIND-D-2, Section 10 | none for this part | minimality, (F4), Theorem C | VALID |
| C | BLIND-C-1 | none | [BOS05, Theorems 1.1, 1.5 (q = 5/4)], monotonicity, (F4) | VALID |
| C | BLIND-C-2 | outline of our first proof (one sentence) | [BOS05, Theorems 1.1, 1.5 (q = 4/3)], monotonicity, (F4) | VALID |
| C | BLIND-D-1, Appendix A | none | monotonicity, clearing-out, bound off the vorticity set, (F4) | VALID |
| C | BLIND-D-2, Section 9 | none for this part | bound off the vorticity set, (F4) | VALID |
| D and the Jacobian | BLIND-D-1, Sections 3-5 | none | Theorems B, C, and the facts of [BOS05] | VALID |
| D and the Jacobian | BLIND-D-2, Sections 4-7 | outline of Lemma 6.2 and of the summation (one sentence) | Theorems B, C, and the facts of [BOS05] | VALID |

(F4) = the gradient bound abs(grad u) <= C/eps.

**The hints.** B-2: "on each surface {d = h} the stress-energy tensor makes the normal and the tangential half of the energy equal up to O(E), so compare u in {d < h} with Pi_a(1 + (z/h)(U(y,h)-1)) v_0, ... averaged over a with a density adapted to the angle of U, integrate in h with Hardy's inequality, and check that the sum of the two leading constants is less than 1". C-2 and D-2 are of the same kind. So B-2, C-2 and D-2 (Sections 4-7) show that the outline can be completed to a proof; they are not evidence that the idea was found independently. (B-2 leaves the outline in two points: another projection, and no stress-energy tensor.) This evidence comes from B-1, C-1, D-1, and from the parts of D-1 and D-2 that nobody had asked for.

**How the proofs differ.** This matters more than their number, because all workers use the same AI model.

- B-1: heat flow of the boundary values on the slice instead of the harmonic extension, a homotopy with one random centre. Constant 0.8598 for the main term, 0.942 with all factors; it also gives the homogeneous form C_G norm(g)^2.
- B-2: explicit map with an anisotropic core; both halves of the energy have the constant pi/4 (total 0.8505). No stress-energy tensor, no Euler equation.
- D-2, Section 10: normal and tangential energy are not compared by the stress-energy tensor but by the weight (s/t)^{1/2}: int_0^infinity 2 e^{-x/2} dx = 4 fits the choice Lambda = 3 pi/8; constant 8/(3 pi) = 0.849. The cores on the slice are summed with Theorem C in Whitney balls.
- C-1 and C-2 are near to the first proof (good scales, L^q estimates).
- D-1, Appendix A: a competitor whose energy is linear in the L^1 norm of the tangential gradient on the sphere (BV phase, heat flow on S^2). From this: the energy near the set {Theta(x, eps^{1/2}) >= A L/2} is at most C 2^{-cA} E. Different from all other proofs.
- D-2, Section 9: monotonicity at two centres controls the derivative along the line through them; filling two small caps gives a lower bound for the excess; summation with the exponent 4/3. Different from all other proofs.
- D-1 and D-2 prove Theorem D by the same idea as P178 and the paper: spheres that miss the vorticity set make Theta grow like a power, against the bound C log^2. The bound of the Jacobian is obtained in two other ways: Caccioppoli's inequality for zeta with the weight 1/lambda (D-1), and in balls at distance 2^j eps (D-2). The lower bounds for int V in the ball of radius r are c r (log(r/eps))^{-8} and c r (log(r/eps))^{-10/3}; the paper has 2^{i/4} eps in Lemma 6.2 and i^{-4} 2^i eps in Remark 6.3.

**Steps that I checked with most care.**

- D-1: (3.1) and the differential inequality E'/E^2 >= 1/(4 C_1^2 L^2); (4.5) with 50/81 + 8/162 = 2/3; the choice rho_0 = r (C_6 M^2)^{-4}; (4.8); the test function zeta chi^2/lambda in (4.11); overlap 33^3 in (III). Appendix A: (A.2), (A.3); layer energy C(eW + N); volume of Z_j in B_{4 rho}(x_i); the doubling argument (sum over m gives H+1 <= C L/A); (A.7); the balls B_{r_j}(x_j) cover the rho_0/2-neighbourhood because 5/12 + 1/2 < 1.
- D-2: (5.4) to (5.2) (logarithmic measure to Lebesgue measure, right direction); (5.3) by Fubini; Step 2 of Section 6 (2.85 r_j < 3 r_j). Section 9: Lemma 5; the identity for Y = f(r') g(x_3) (x_1, x_2, 0); C_20 does not depend on rho_1; (9.4) in both cases with kappa_k = c_11 2^{-k/3}; the interchange of x and x'; the constant C_17 does not depend on K_0. Section 10: int min(theta^2/r_0^2, 1) = pi; pi Lambda M r^2/r_0^2 = (1/4)(8/3) M r^2; degree -1 on the boundary of Q_0; (10.4); int e^{-(k-j)/2}/2 = 1; partial summation in 10.4 (ii) (the terms at the lower end are negative).

**Consequences.** (1) Theorems B, C and D and the bound of the Jacobian have been reconstructed at least twice each, at least once without hint: Theorem B twice without hint, Theorem C three times, Theorem D once. Two of the proofs of Theorem C use neither [BOS05, Theorem 1.1] nor [BOS05, Theorem 1.5]. (2) Theorem D is reconstructed without conditions: both workers prove Theorem C on their own, and BLIND-D-2 proves Theorem B on its own. So the clause "for Theorem D also Theorems B and C" in the provenance of v-install-2 is right as a description of the task, and the result is stronger. (3) The conclusion [BOS05, Theorem 1.1] is not needed for minimizers.

**Limits.** Same AI model for all authors and auditors; common blind spots are possible. No human has checked any of these texts.

## 14. Installed version, printed sheets, final verdict

22 December 2026, 19:53-19:58 UTC.

### 14.1 Objects

| file | sha256 |
|---|---|
| `papers/p181-ginzburg-landau-minimizers-modulus-jacobian.tex` = `versions/v-install-3.tex` | 47f6c0ddfa2ba6d1ea2a63f7527fa2d9a558f1dd08c4a37250991675ecd5e218 |
| `papers/p181-ginzburg-landau-minimizers-modulus-jacobian.pdf` = `versions/v-install-3.pdf` (31 pages) | d0ef3968dc944c00470e23be90c65043cd0e8abd118be792aa7326ebf562bf8b |
| `problems/p181-h-bound-abs-u-eps-up-boundary-ihes-op/problem.pdf` (3 pages) | 2b63c37974e68eafea81a7bc3a31f7b1d062ebb2dc55ee86111ba2ad57d7bdcd |
| `problems/p178-bbm-ihes-open-problem-l-bound-jacobians/problem.pdf` (3 pages) | a827fcf56645836b5b15281d7891525c7acf0665b94ca8760ed19d3f7021b9fb |

### 14.2 v-install-1 -> v-install-3

Compared word by word: 15 places. Thirteen of them are unchanged since v-install-2 (12.7). Against v-install-2 only two places changed:

- \CHECKTEXT (W5): now "once from the statement and known facts from the literature alone (for Theorem D also Theorems B and C as given facts, and Lemma 5.3 as a first step to be proved), and once with one additional sentence that outlines our proof". Right, except for the word "alone", see W10.
- Abstract (W6): entered as proposed. Right.

No displayed formula, no statement and no proof changed after v-install-1. No unresolved reference in the PDF.

NOT entered (my message of 19:46 UTC came four minutes before the version was frozen):

- **W7: the false clause in Section 8.4, question 1 (p. 30, line 1386) is still in the installed paper.** "By (8.2) the limit of the first integral could only be (pi/2) L_G(g)" is false for a solid torus; the hypothesis "dG simply connected" is missing.
- **W8: the sentence after Corollary 1.1 (p. 3, line 151)** can be read as if the leading term were pi L_G(g) log(1/eps) for every G.
- W9 (optional): the bracket after (4.4), line 449.
- W10 (optional, new): line 44, "known facts from the literature alone". The three task files without a hint also contained a short list of points to check. For Theorem B it names "admissibility of competitors" and "numerical constants that must be smaller than 1". Exact wording: "once from the statement, known facts from the literature and a short list of points to check (for Theorem D also ...)".

`audit/B/w7-w10.patch.txt` contains the four replacements as a patch for v-install-3 (`patch -p1`). The result has the sha256 136796598cba3be17a1b9e947e8ea62ada79bc29a3bca40dcb7a77092884b375. I compiled it: 31 pages, no unresolved reference, no overfull line.

### 14.3 The two sheets as printed

P181, "Our progress": statement, (1) (= Proposition 3.1), (2) (= Theorem B, constant 6/pi^2 + 3/8 = 0.983), (3) (= Theorem C) and (4) agree with the paper. The known estimate for all solutions, with log(2 + E/log(1/eps)), is written for the unit ball. "What was known": right; the star-shaped domains are now mentioned. Label and description of the checks: right.

P178, "Our progress": statement (= Theorem A and (6.3), constant 1 in the first inequality), pointwise bound (recomputed), (2) (= Theorem D) and (3) agree with the paper. "What was known": right. "read this part and found none; one of them read the complete paper": right for this part; in the complete paper I found W7. "An estimate conjectured by Bethuel, Orlandi and Smets fails for 2 < p < 4": right. It is [BOS05, (3.11)] with the remark on p > 2 after it. For u = (1-l^2)^{1/2} exp(i l x_1/eps) the left side is of order (l/eps)^p and the right side of order l^4 eps^{-p} + 1; with l = eps^{p/4} the quotient tends to infinity for p < 4.

Not checked by me: the other statements in the two paragraphs "Earlier partial results" (among them the number 214), and the lines on Sandier 2001 in Section 2 of the sheets.

Optional: (a) P181, title and "Evidence": "u_e ps", "E_e ps" are printed instead of u_eps, E_eps. (b) P181, "What was known": "Proposition 6.2 of the same paper" stands after the names of Bethuel, Brezis, Helein and Struwe; clearer "Proposition 6.2 of the paper of Monteil, Rodiac and Van Schaftingen". (c) Both sheets, "saw only the statement ...": the same addition as in W10. (d) P178: the quotation of OP 1 is printed with "[greek-small-letter-epsilon]" etc. and is hard to read.

### 14.4 Final verdict

For v-install-3 (tex 47f6c0dd..., pdf d0ef3968...):

- Theorems A, B, C, D, Corollary 1.1, Proposition 3.1, Remark 4.6 and all lemmas: VALID. No error and no gap in any proof.
- Open Problems 4 and 1 of [BBM04] are answered as stated, positively and for all data g in H^{1/2}(dG;S^1).
- One false clause in a remark (W7) and one ambiguous sentence (W8). They touch no theorem and no proof.
- Label "verified (passed hostile audit and blind reconstruction)": supported for P181 and P178, with the meaning given in section 9: AI agents only, one AI model, no human, not refereed.
- The two sheets say nothing that is wrong, as far as I checked them (14.3).

The verdict carries over, without any exception, to the version that differs from v-install-3 only by the patch of 14.2 (sha256 13679659...), or by its parts W7 and W8. Any other change needs a new comparison.

## 15. v4, the version for installation

22 December 2026, 20:50-20:57 UTC. Objects: `prepared-v4/v4.tex`, sha256 425143c1a5f2243c252df3a57bbbf673b1a9ee585e4e701e0c57df926df731f0, and `prepared-v4/v4.pdf`, sha256 ef26b4076214b360ab3ba4257df836c3bfb09c9dd99fde280ebb68ac8b4cc048. The installed version (v-install-3b, 13679659...) is v-install-3 with my patch of 14.2, so W7-W10 are entered. Against it v4 has exactly four changed lines.

| line | compared with | result |
|---|---|---|
| 41, switch \EXTtrue | Compiled once: 31 pages, no unresolved reference, no overfull line, text equal to the prepared PDF. Sections 8.3 and 8.4 keep their numbers. The title in [GL2] is that of the companion paper, which is in `papers/` (a242d83e..., its version 4). | right |
| 160, Stern | Text of the published article (text extract, not the PDF of the journal). On a closed manifold and for ALL solutions (A.14) bounds int V and (A.15) bounds int abs(grad abs(u)^2)^2 + (1-abs(u)^2) abs(grad u)^2 by C (E/log(1/eps)) log(2+E/log(1/eps)). For E = O(log(1/eps)) both are bounded, and so is int abs(grad abs(u))^2: use abs(grad abs(u)) <= abs(grad abs(u)^2) where abs(u) >= 1/2, and abs(grad u)^2 <= (4/3)(1-abs(u)^2) abs(grad u)^2 where abs(u) < 1/2. | right; it is a special case of what Stern states, and line 162 has the general form of (A.15) |
| 160, weight | [BOS05, (1.5)] prints abs(1+log dist)^{-1}. This weight is not integrable at dist = 1/e. The proof, (3.15), gives the factor 1+abs(log r). Since abs(1+log d) <= 1+abs(log d), the new sentence also follows from the printed one. | right, better than before |
| 166 | arXiv:1612.00544v3: (5.7) is int abs(grad abs(u))^2 + W/eps^2 <= C, (5.11) is int (1-abs(u)^2) abs(grad u)^2 <= C, both for energies <= C log(1/eps). It is an earlier version: Remark A.6 of the article takes back an assertion of "an earlier version of this paper", and Remark 5.3 of the preprint contains it. | right |
| 1380 | Companion paper, version 3 (f96714eb...): Theorem 1, Theorem 2 (b), (c), l. 910, Sections 9.4-9.6. The limit exists for all N >= 2 ([ABO05, Corollary 5.6] for N >= 3, [MRV21, Theorem 7.3] for N = 2). In (c) c depends on N and alpha, C on G and alpha, neither on g. N = 3 and dG simply connected: [BBM04, Theorem 6]. Last sentence: the companion paper lists the convergence for N >= 3 and the solutions that are not minimizers as open and says nothing on best constants in Theorems C and D; for N = 2 it shows that the potential energy converges, but Section 8.4 is about G in R^3. | right |

In the companion paper I read the proofs of the two lower bounds and of l. 910: right. For Theorem 1 and for Theorem 2 (a), (b) I rely on its two auditors. Its version 4 differs from version 3 in three places (l. 31-32, 134, 981), not in two; none of them touches Theorem 1, Theorem 2 or l. 910.

**Verdict: v4 (425143c1...) is RELEASED. No change is needed. The verdict of 14.4 holds for it without exception.**
