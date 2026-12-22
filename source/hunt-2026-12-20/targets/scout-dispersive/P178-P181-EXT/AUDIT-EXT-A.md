# Hostile audit A of P178-P181-EXT: all dimensions, weights, and the limit eps -> 0

Curated by Paata Ivanisvili

Auditor A (the auditor A of P181), 22 December 2026. Object: `audit/CONSTRUCTOR-frozen-1835.md`, sha256 8a6fdcd1250f658be17c4fb267872974aec67f6ab33aff000fe3cc1a9f9d0b23 (checked 18:40 UTC).
Independent audit: the first verdict (written and sent 18:58 UTC) was written before `AUDIT-EXT-B.md` and `audit/B/` were opened. B's working version was read at 18:58 UTC, directly after my verdict was sent; what I took from it is marked "B".
FINAL REPORT, closed 19:04 UTC. No verdict changed since the first one. Marks: OK / REMARK (wording or citation, no effect on the proof) / GAP / ERROR.
[BBM] = Publ. Math. IHES 99 (2004); [BOS] = Ann. SNS Pisa (5) 4 (2005); [BBO] = Bethuel-Brezis-Orlandi, J. Funct. Anal. 186 (2001) 432-520.

## 0. Verdict

| Statement | Verdict | Worst finding |
|---|---|---|
| Theorem B in R^N, N >= 2 | **VALID** | none (given P181, Part I, audited in `P181/AUDIT-A.md`) |
| Proposition 1, (1.1) and (1.2) | **VALID** | none |
| Lemmas 6, 7, 8, (2.1), (2.2) in R^N | **VALID** | none |
| Theorem C in R^N | **VALID** | none; (T11) is not needed (E6) |
| Lemma 10 | **VALID**, two independent proofs | not new: it follows in six lines from [BBO, Theorem 3] (E7) |
| Lemma 11 | **VALID** | none |
| Theorem D (D1), (D2), (D3) | **VALID** | one condition on i_1 to be written out (E3) |
| Theorem 1 | **VALID** | credits for N = 2 are missing (E8) |
| Theorem 2 (a) | **VALID** | none |
| Theorem 2 (b) | **VALID** | none |
| Theorem 2 (c) | **VALID** | needs N = 3 and dG simply connected, as stated (E4) |
| Theorem 2 (d) | **VALID** | the second half needs dG simply connected, as stated (E4) |

No gap and no error found. Every line was recomputed by hand three times (18:33-18:57 UTC), the last time from the frozen text. Confidence that the text, together with P181 Part I and the quoted theorems, proves Theorems 1 and 2: about 96 %.
The dependence matters: if Theorem B of P181 fell, then Theorem 1, Proposition 1 and Theorem 2 would fall with it. Section 2 of the text (interior estimates) does not depend on P181 Part I.

The three most serious points (none is an error):
 1. **Citations.** Clearing-out for all N is only STATED in [BOS, Thm 2.7]; the proof is [BBO, Theorem 2]. In [BOS, Appendix] the case N = 2 needs a word, and two formulas there are misprinted (E1, E2). The theorems are true for every N >= 2 with constants that depend on N only.
 2. **Novelty.** Lemma 10 must not be advertised as new (E7). For N = 2 most of Theorem 1 is known (E8). "OP 1 and OP 4 were open in every dimension" would be false.
 3. **Scope.** Minimizers only; L_G(g) only for N = 3 with dG simply connected; the limits of int V and int abs(Ju) are open.

## 1. Claim as stated

N >= 2, G in R^N bounded with smooth boundary, g in H^{1/2}(dG;S^1), u_eps any minimizer of E_eps in H^1_g(G;R^2), zeta = 1-abs(u)^2.
Theorem 1: int V + int abs(grad abs(u_eps))^2 + int abs(Ju_eps) <= C_G (1+‖g‖^2); int zeta^al abs(grad u_eps)^2 <= C_{G,al}(1+‖g‖^2) for al > 0; int_{d>eps} abs(grad u_eps)^p <= C_{G,p} eps^{2-p}(1+‖g‖^2) for p > 2.
Theorem 2 (g fixed, eps -> 0): (a) the limsup of each quantity is <= C Lam(g), C independent of g; (b) int V, int abs(grad abs(u_eps))^2, int zeta^al abs(grad u_eps)^2 are comparable up to o(1); (c) N = 3, dG simply connected: two-sided bounds by L_G(g), and int abs(Ju_eps) >= pi L_G(g) for every eps;
(d) e_eps(g) = o(log 1/eps) iff int V -> 0 iff abs(u_eps) -> 1 strongly in H^1(G); for N = 3, dG simply connected, iff L_G(g) = 0 iff int abs(Ju_eps) -> 0.

## 2. Does it answer the question?

[BBM, Section 10] poses OP 1 and OP 4 for N = 3. For N = 3 Theorem 1 (1) contains both answers (positive), with the functional (1.10) of [BBM] and the same constants. For N >= 4 the questions are the natural analogues; they were not posed there. For N = 2 they are older (Bethuel-Brezis-Helein 1994).
Theorem 2 is not an open problem of [BBM]. It sharpens [BBM, (6.11)] (abs(grad abs(u_eps)) -> 0 in L^p for p < 2) at p = 2: the convergence to 0 holds at p = 2 exactly for the g with e_eps(g) = o(log 1/eps), that is, for N = 3, for g in the class Y of [BBM].

## 3. Step-by-step check

### Section 1 of the text
1. OK. Theorem B in R^N, line by line with the question "where is N = 3 used": T_ij is divergence free in R^N, and T_nunu = abs(grad_tau u)^2/2 - abs(d_nu u)^2/2 + V on the parallel surfaces, which have dimension N-1; abs(grad w) <= C(N)/d; Lemma 2.1, Hardy's inequality and (4b) are one-dimensional in z for fixed y;
   (2.2), Lemma 3.2 and the competitor are pointwise (the mean over the angle of abs(grad th_a(W))^2 is abs(grad W)^2/(2 r^2) for any number of derivatives); rho lives in the target disc; (4e) is about F alone; Step 5 is an ordinary differential inequality, and q < 1 is the same number. N = 2 is included. No use of N = 3.
2. OK. Proposition 1, choice of a: two bad events, each of probability <= 1/3. kap_eps -> 0: w in H^1, and 1_{abs(w)<1/2} d^{-2} is integrable by Lemma 2.1, so dominated convergence applies.
3. OK. int_{s_*}^{T'} Y s^{-2} ds = int_{d<sqrt eps} e(v_0) [1/max(s_*, log(d/eps)) - 1/T'] <= C kap_eps; Y(T') <= C T kap_eps; hence Z(T') <= C (e_eps(g) + T kap_eps) from (4.1).
4. OK. (5.1) at the fixed s_1: the terms are (s_1/T')^c Z(T'), C_1 X(s_*), C(s_1) e_eps(g) eps^{1/2}, C(s_1) kap_eps. Since c > 1 and Z(T') <= C(g) T, the first tends to 0. C_1 does not depend on s_*. So X(s_*) -> 0 for every fixed large s_*; this is (1.2).
5. OK. (1.1): Step 5(b) with s_* fixed; the constant depends on G, q, C_1, s_* only. g enters only the o(1).
6. (1.2) is right in the examples: data with one singular point have energy about A eps log(1/eps) in the layer (computed in test e3).

### Section 2 of the text
7. OK. Lemma 6: int_{B_{r'}} abs(grad W)^2 = (r'/r)^{N-2} A <= A. Rays with abs(f) < 3/4: at most 2 r^{N-1}/eps per unit of solid angle. Rays with abs(f) >= 3/4: t >= r'/2 >= 3r/8. Inner ball: C r^{N-2}; Steklov int_{dB_r} abs(f-b)^2 <= r int abs(grad W_1)^2 and abs(W-b) <= C (r^{2-N}A)^{1/2} on B_{r'/2} hold for N >= 2. The layer of width eps costs C eps int (abs(grad_tau f)^2 + V(f)).
8. OK. Lemma 7 on S^{N-1}, N >= 2 (for N = 2 the caps are arcs). Scaling: A ~ r^{N-2}, r^{q-N+1} int_{dB_r} abs(grad u)^q without dimension. q > 1 is needed (W^{1,1} cap L^infinity is not in H^{1/2}), q < 2 is used.
9. OK. (2.1): Jensen for s in (t/2,t). Lemma 8: F <= C k F'^{1/2} + C eps F'; both alternatives recomputed. (2.2): R = 8t/7 <= 8/35 < 1/4, and eps/R <= eps_0 if t >= C_6 eps.
10. OK. Theorem C. On B_{1/2} minus S: V <= C eps (1+C k^2)^2 <= eps^{1/2} <= E/k. (i) supports: t_{-1} = 1/16, 5/8+1/16 = 11/16, 11/16+1/8 < 7/8; error C eps k t_j^{-2} <= eps^{1/2}. (ii) int A_j^2 >= c t_j^{2-N} q_j; int A_i A_j <= C t_i^{1-N} t_j q_{i-1}; the sum over j >= i is geometric. (iii) J+1 >= k/8 (k >= 109).
    In S: int dr/r = k/8, N(x,rho_a) >= eta_1, log(a/b) <= a/b, N(x,rho_b) <= 2^{N-2} N(y,2rho_b); balls B_{r(x)}(x) lie in B_{9/16}. The same rho_b = eps^{1/8} works for all N, because (2.1) and (2.2) carry all powers of t_j.
11. OK. Lemma 10. Scaling: m = r^{2-N} int_{B_{2r}(x)} V_eps, eps' = 2^{-i}; u is a minimizer in B_{5/2}, since 11/16+(5/2)/32 = 0.766 < 1; (2.2) is used at the unscaled radius <= 5/64 < 1/5.
    (a) abs(j~-j)_{L^2(B_2)} <= 2C m^{1/2}. om = 0 where abs(u) > 1-s0, int abs(om) <= C m. d_k phi_y = j~_k + int_0^1 t om_kl(z) (x-y)_l dt: verified by hand and exactly by computer algebra for N = 2, 3, 4 (e1). Kernel: int_{1-t >= abs(x-z)/4} (1-t)^{-N-1} dt abs(x-z) <= C abs(x-z)^{1-N}. q(N-1) = N-1/2 < N.
        F in L^q, 1 < q < 2; H harmonic because div j = 0; j = grad H + R with R = grad phi_1 + b - (j~-j).
    (b) Test function zeta eta^2 u: constant 1/4 right; int zeta^2 = 4 eps'^2 m; int zeta abs(grad u)^2 <= C i m^{1/2}. (c) The set abs(u) < 1/2 contributes C eps'^{2/q-1} m^{1/q} <= C m^{1/2}.
    (d) Powers: C i t^{1-N/q} (C i t^{N/q} + C i^{1/2} m^{1/4}); second term i^{N/q+1/2} m^{1/4}, and C_7 = 4(N/q+1/2)+1 leaves i^{-1/4}. C_8 does not depend on dl_1; dl_1 is chosen first, i_0 afterwards. Final contradiction: (3/8) eta_0 (log 2) i <= 2.
    Second, independent proof: E7 in Section 7.
12. OK. Lemma 11. V >= c eps^{-2} on abs(u) <= 1-s0/2 gives the part C (log K)^2/K^2 of the ball. zeta < s0/2 implies abs(u) > 1-s0/2, so f is constant there. Poincare and Cauchy-Schwarz: c_K eps^{N-1}, then c_K eps^{N-2}.
13. OK. (2.3): (Off) with r = 2^i eps, Theta <= C i^2 <= 2^{a0 i}. (2.4): disjoint balls B(x_l,2^{i+1}eps) in B_{19/32}, inside B_{5/8}; covering radius 6*2^i eps <= 6/64 < 1/5.
14. OK. (D1): sum of i^{2al+2+C_7} 2^{-2al i}; Y_low: measure <= C eps^2 int V; Y_far: zeta <= C (k eps)^2. (D2): sum of i^{p+C_7} 2^{-(p-2)i}; Y_low: eps^{-p} eps^2; Y_far: (Ck)^{p-2}. (D3): sum of i^{4+C_7} 2^{-2i} over i >= j_0 is small; the balls B_{K eps}(y_l) are disjoint and lie in B_{5/8}.
    The case V_0 empty is included (only Y_far).

### Section 3 of the text
15. OK. Covering: a maximal family with disjoint balls B(x_i,r_i/10), r_i = d(x_i)/2, covers with B(x_i,r_i/2) and has bounded overlap for B(x_i,r_i). r_i <= d <= 3r_i. All terms scale like r_i^{N-2}.
16. OK. (3.1): (k_i eps_i)^{2al} k_i and (k_i eps_i)^{p-2} k_i are bounded for r_i >= 2 eps; the constant depends on N, al, p only. For eps_i > eps_0 everything is trivial by (Gr).
17. OK. (3.2). First inequality: zeta in H^1_0(G) because abs(g) = 1; int zeta abs(grad u)^2 - (1/2) int abs(grad zeta)^2 = eps^{-2} int abs(u)^2 zeta^2 >= 0. Second inequality: test with ((zeta+dl)^{1/2} - dl^{1/2}) u and let dl -> 0. Both rederived for every N; no regularity up to the boundary is used.
18. OK. Theorem 1 for eps in [eps_G,1): e_eps(g) <= C_G (1+‖g‖^2) by the competitor of (2.2).
19. OK. Theorem 2 (a). (b): first eps -> 0 with A fixed, by (1.1) and (1.2), then A -> infinity; dl(A) and dl'(A) tend to 0. kap in (D3) is fixed by N alone, before A. The constants depend on N, al only; the speed of the o(1) depends on g.
20. OK. Theorem 2 (c): [BBM, (1.3)] with abs(H) = 2 abs(Ju), a McShane extension with abs(grad Phi) <= 1 for the geodesic distance, so 2 pi L_G(g) <= 2 int abs(Ju) for every u in H^1_g(G;R^2). Upper bounds from (a) and [BBM, Thm 6].
21. OK. Theorem 2 (d). e_eps(g) <= e_{2eps}(g) + 3 int V_{2eps}(u_{2eps}), because V_eps = 4 V_{2eps}; if int V -> 0, the dyadic sum is o(log 1/eps). abs(u_eps) -> 1 in H^1 gives int V -> 0 by (b). All implications present.

## 4. Computations (audit/A/, one core)

- e1_identities.py/.txt. Poincare identity of Lemma 10 (a) exact for N = 2, 3, 4; algebra of (3.2); exponents of (2.1), A1 (i), (ii), Lemma 10 (d), Lemma 11, (D2); 1 < q < 2 and q(N-1) < N for N = 2..8. All true.
- e2_weights2d.py/.txt. N = 2, strip, minimizers computed at eps = 0.04, 0.02, 0.01 for four data. int abs(Ju) = 3.141, 6.289, 9.420 at eps = 0.01 for 1, 2, 3 vortices (pi, 2 pi, 3 pi). Both ratios of (3.2) are <= 0.64. int zeta^al abs(grad u)^2 is nearly constant for al = 1; for al = 0.5, 0.25, 0.1 it still grows at these eps, more slowly for larger al, as it must (limit of size 1/al for each vortex). See e3 for smaller eps.
  A pure phase without vortices: int V = 0.76, 0.30, 0.094 and int abs(grad abs(u))^2 = 0.56, 0.105, 0.016: they tend to 0, in agreement with Theorem 2 (d).
- e3_axis3d.py/.txt, e4_axisNd.py/.txt. N = 3, 4, 5, 6: G = {r < 1} x {rho < 1}, g = (x+iy)/abs(x+iy) on the whole boundary, connection = the ball r = 0 of volume om; Newton's method, eps from 0.16 to 0.0025. (This is the symmetric critical point; minimality was not tested.)
  int abs(Ju)/(pi om) decreases to 1 from above in every dimension (1.003, 1.006, 1.008, 1.011 at eps = 0.0025), as Theorem 2 (c) demands; int V/(pi om/2) tends to 1; int abs(grad abs(u))^2/om decreases towards the value 1.7536 of one straight vortex (B); the weights al = 1 and 0.5 have settled (3.84, 6.73; B: 3.837, 6.73), al = 0.25 is at 12.0 (limit 12.6, B), al = 0.1 at 21.6 (limit 31.1, B); same picture for p = 4, 3 and for p = 2.5, 2.1; ratios of (3.2) <= 0.67.
  Energy in {d < A eps}, A = 1, 4, 16: tends to 0, about halved with each halving of eps, in agreement with (1.2). int e/log(2+d/eps)/(pi om) = 1.38-1.81 at eps = 0.0025 and decreasing, in agreement with (1.1). 2 int V (mean of the values at eps and 2 eps) agrees with the difference quotient of e_eps with respect to log(1/eps) within 1 % for eps <= 0.04, and within 2 % for all eps.
- e5_grid.py/.txt. Grid test, N = 3 and 5, 8, 16 and 32 points per eps at eps = 0.0025: int V/om = 1.5766, 1.5703, 1.5683 (N = 3), below pi/2 on the fine grids; int abs(Ju)/(pi om) = 1.0028, 1.0029, 1.0030; the other values change by less than 0.7 %.
- e6_slab3d.py/.txt. N = 3 without symmetry: periodic slab, four singular points per cell on the boundary, dipoles of length 2 x0 = 0.5, 0.25, 0.125, minimal connection L = 4 x0 lying IN the boundary; approximate minimizers (conjugate gradients, continuation in eps, up to 144^3 cells), eps = 0.16, 0.08, 0.04, 0.02. K0 = int abs(grad w)^2.
  int abs(Ju)/(pi L) is > 1 in all 12 cases and decreases for small eps (1.15, 1.25, 1.38 at eps = 0.02), as Theorem 2 (c) demands. Largest values divided by K0: int V 0.18, int abs(grad abs(u))^2 0.54, int abs(Ju) 0.52, int e/log(2+d/eps) 0.98; at eps = 0.02: 0.18, 0.24, 0.43, 0.90. The energy in {d < A eps} decreases with eps (A = 1: from the first step on; A = 2: from eps = 0.08 on), although L lies in the boundary; this agrees with (1.2).
  Ratios of (3.2) <= 0.57. A stopping tolerance 100 times smaller changes nothing in the printed digits (one case).

## 5. Quoted theorems

| Quotation | Seen | Correct for all N >= 2, constants depend on N only? |
|---|---|---|
| (Mon) = [BOS, Prop. 2.5] | yes | yes; proof is two lines |
| (CO) = [BOS, Thm 2.7] | yes | true, but only stated there. Proof: [BBO, Theorem 2] (N >= 3 in Parts B, C; N = 2 in Part D). Deduction: y in V_0 cap B_{r/2}(x), Theta(x,r) >= 2^{2-N} Theta(y,r/2); for r < 4 eps use (Gr). The erratum J. Funct. Anal. 188 (2002) 548-549 concerns Proposition VI.4 only |
| (Off) = [BOS, Prop. 2.3, Thm A.2, Prop. A.4] | yes, proofs read twice | yes, with two corrections of misprints and a word on N = 2, see E2 |
| (T11) = [BOS, Thm 1.1] | yes | yes; not needed (E6) |
| (Gr) | standard | yes |
| [BBM, (1.3), Thm 6, Thm 9, (6.11), classes X and Y] | yes | quoted correctly; N = 3, dG simply connected ([BBM, p. 1]) |
| C. R. Acad. Sci. Paris 331 (2000): u_eps -> u_* in H^1 for g = e^{i phi}, phi in H^{1/2} | yes | quoted correctly |
| Calderon-Zygmund, Hardy-Littlewood, Besicovitch, McShane | standard | yes |

## 6. Attempts to break (no contradiction found)

- Isolated small vortex rings: excluded by Lemma 10; right for minimizers. For general solutions no such statement is claimed.
- N close parallel lines, N up to order k: int V about N, E about N k + N^2. Bundles of dipoles at all scales, also shorter than eps: int V about (pi/2) sum of the lengths, energy smaller than pi L log(1/eps) by an unbounded amount; (a), (b), (c) hold.
- g = exp(i r^{-al}) near a boundary point, 1/2 <= al < 1 (L_G(g) = 0, e_eps(g) unbounded): rings up to radius rho cost rho^{1-al} log(1/eps), the phase outside costs rho^{1-2al}; so e_eps = o(log 1/eps) and int V about rho^{1-al} -> 0. Agrees with (d).
- N = 2 with several vortices of equal or different sign (e2). Agrees.
- al = 0 or p = 2: fails by a logarithm already for one line. So the ranges al > 0, p > 2 are optimal.
- u = tanh(x_1/(2^{1/2} eps)): a solution, not a minimizer; int V about 1/eps. So "minimizer" (or a bound on the energy) must stay in Theorem C.
- Solid torus, g of degree 1 on the circles that bound a disc: T(g) = 0 but e_eps(g) about log(1/eps). So the statements with L_G(g) are false without "dG simply connected" (E4). The equivalence of the first three items of (d) is true there too.
- Lemma 10 for N = 2: trivial, since int_{B_eps(x)} V >= c by (Gr).

## 7. Remarks for the paper (none is a gap)

E1. Cite [BBO, Theorem 2] (p. 444) for clearing-out, beside [BOS, Thm 2.7].
E2. [BOS, Appendix]: (A.21) should have the right side C (int e)^{1/2} without a power of eps, and then beta_q = (2-al_0)(q-2)/q for 2 < q <= 4, q < 2^*, in (A.23) (noted by Pigati-Stern 2023, reported in `P181/LIT.md`; I recomputed it: with g_0 as in (A.18) and int (1-rho^2)^{q/(q-2)} <= C eps^{2-al_0} the statement (A.33) is right as printed). For N = 2 the choice (A.29) gives r_0 = 0;
    take r_0 = eps^{beta_q/N} and any finite exponent instead of 2^*. Then Theorem A.2 and Proposition A.4 hold for all N >= 2. Alternatively N = 2 follows from N = 3 by a dummy variable. One sentence or footnote is enough.
E3. In the proof of Theorem D, i_1 must also satisfy 2^{i_1} >= C_6 (for (2.2) at the radius 6*2^i eps); in Lemma 10, i_0 must satisfy 8*2^{-i} <= dl_1/i (for (2.1)). Harmless; write it.
E4. Keep "N = 3 and dG simply connected" in (c) and in the second half of (d).
E5. Say in one line that rho_b = eps^{1/8} works for every N.
E6. (T11) can be deleted. If E < eps^{1/2} k, then for x in B_{1/2}: Theta(x,1/2) <= 2^{N-2} E < eta_0 log(1/(2 eps)), so V_0 does not meet B_{1/4}(x) by (CO), and (Off) with r = 1/4 gives int_{B_{3/16}(x)} V <= C eps^beta E <= C E/k. Then Theorem C, and the whole text, needs from [BOS], [BBO] only (Mon), (CO), (Off).
E7. **Lemma 10 follows from a published theorem.** [BBO, Theorem 3], p. 446, (III.12) (N >= 3, every solution on B_1, K = K(N); proof pp. 446-455 read completely, correct):
       E_eps(u;B_dl) <= K ( P^{1/3} E_1 + P^{2/3} + dl^N E_1 ),   0 < dl < 1/8,   P := int_{B_1} (1-abs(u)^2)^2/eps^2,   E_1 := E_eps(u;B_1).
    Let x in B_{11/16}, abs(u(x)) <= 1-s0, r = 2^i eps <= 1/32. Apply it to y -> u(x+ry), eps' = 2^{-i}: P = 4 r^{2-N} int_{B_r(x)} V, E_1 = Theta(x,r) <= C i^2 by (2.2). Put dl := dl_1 i^{-1/2}. By (CO), if P <= 1,
       eta_0 log(dl 2^i) <= Theta(x,dl r) <= K dl^{2-N} ( P^{1/3} C i^2 + P^{2/3} ) + K C dl_1^2 i.
    Fix dl_1 with K C dl_1^2 <= (eta_0 log 2)/8. For i >= i_0 the left side is >= (eta_0 log 2/2) i. Hence c i <= C i^{(N-2)/2} i^2 P^{1/3}, that is
       int_{B_r(x)} V >= c i^{-3N/2} r^{N-2}   (i >= i_0).
    This is Lemma 10 with B_r in place of B_{2r} and the explicit exponent 3N/2 (N = 3: 9/2; the author's C_7 is 63/5). So Lemma 10 is confirmed by an independent route, and the paper could replace about 25 lines by 6; for N = 3 it also replaces Lemma 1 of P178. The author's proof uses the same idea as [BBO] (Hodge decomposition, projection of u to S^1); say so if it is kept.
E8. Credits for N = 2 are missing in "Known". They are in `P181/LIT.md`: Bethuel-Brezis-Helein 1994, Section IX.3 and Open Problem 7; Mironescu 1994 (all weights zeta^al, smooth data); Comte-Mironescu 1995 (int abs(Ju), smooth data); Monteil-Rodiac-Van Schaftingen 2021, Theorem 7.3 (iii) (int V and int abs(grad abs(u))^2, all data in H^{1/2}).
    New for N = 2 can only be: the explicit dependence C_G(1+‖g‖^2), and int abs(Ju), the weights and p > 2 for data in H^{1/2}. For N = 2, (d) follows from Monteil-Rodiac-Van Schaftingen, Theorem 7.3 (i), as quoted in LIT.md (I have not read that paper myself).
    In the sentence on what is new, for N >= 4 name the nearest results: [BBO, Prop. 1, (10)] (potential on the set abs(u) <= 1-beta, up to the boundary, data singular on a smooth (N-3)-dimensional set) and [BOS, Thm 1.1, Cor. 1.4].

## 8. Literature (auditor A; short searches, 22 December 2026)

Nothing found that proves Theorem 1 for N >= 4, or Theorem 2 (b), (c), or (d) for unbounded energies. Nearest: the two results in E8; Lin-Riviere 1999 (any N, data smooth off a smooth (N-3)-set; bounds of the energy density and in W^{1,p}, p < N/(N-1); no bound of the potential for N >= 3);
Alberti-Baldo-Orlandi 2005 and Jerrard-Soner 2002 (flat convergence of Jacobians, no bound in L^1 for the maps themselves); Canevari-Fu-Wang, arXiv:2606.27691 (finite fundamental group, so not S^1); Bourgain-Brezis 2007, Theorem 21 (W^{1,N/(N-1)}).
Not readable for me: Brezis-Mironescu, Sobolev maps to the circle (2021), Section 13.6. So every "new" needs "as far as we know".

## 9. Label and public sentences

Label I recommend now: "AI-generated proof; passed hostile audit A [and B, if B confirms]; not refereed, not checked by a human".

Sentence I accept for Theorem 1: "For every N >= 2 and every smooth bounded domain G in R^N there is a constant C_G such that for all g in H^{1/2}(dG;S^1), all 0 < eps < 1 and all minimizers u_eps of the Ginzburg-Landau energy with trace g:
int_G (1-abs(u_eps)^2)^2/(4 eps^2) + int_G abs(grad abs(u_eps))^2 + int_G abs(Ju_eps) <= C_G (1 + ‖g‖^2_{H^{1/2}}). For N = 3 this answers Open Problems 1 and 4 of Bourgain, Brezis and Mironescu (2004) positively. The proof has been checked internally and has not been refereed."
Sentence I accept for Theorem 2: "For fixed g, abs(u_eps) -> 1 strongly in H^1(G) as eps -> 0 if and only if the minimal energy is o(log 1/eps). If N = 3 and dG is simply connected, this holds if and only if the minimal connection L_G(g) is 0, and in general the three integrals above are bounded from above and below by constant multiples of L_G(g), up to o(1); the constants do not depend on g."

Sentences that must not be used: "for all solutions" or "for critical points"; "int V converges to (pi/2) L_G(g)" or "int abs(Ju_eps) converges to pi L_G(g)" (open); the case al = 0 or p = 2; anything with L_G(g) for N other than 3 or for dG not simply connected; "Open Problems 1 and 4 were open in every dimension"; "new for N = 2" without the credits in E8;
"new lemma" for Lemma 10; "verified", "published", "checked by experts"; "new" without "as far as we know".

## 10. Comparison with auditor B (B's working version of 18:58 UTC, read after my first verdict)

B derived every step twice and reports "no error and no gap"; B's final verdict was not yet written. Agreement on every statement, on the order of all constants, on the two slips in the appendix of [BOS] (E2), and on the exponents of Lemma 10 (d).
B's computations are independent of mine (own minimizer in the disc with 34 data, rings in an axisymmetric solid cylinder with L_G(g) = 0) and show no growth of any quantity of Theorem 1 divided by 1+‖g‖^2. Nothing in B's version contradicts mine.
Only in my report so far: the second proof of Lemma 10 from [BBO, Theorem 3] (E7), the removal of (T11) (E6), the credits for N = 2 (E8), the solid torus (E4).
