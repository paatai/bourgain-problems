# Hostile audit A of P178-P181-EXT: all dimensions, weights, and the limit eps -> 0

Curated by Paata Ivanisvili

Auditor A (the auditor A of P181). Object: `audit/CONSTRUCTOR-frozen-1835.md`, sha256 8a6fdcd1250f658be17c4fb267872974aec67f6ab33aff000fe3cc1a9f9d0b23 (checked 18:40 UTC, 22 December 2026).
Independent audit: `AUDIT-EXT-B.md` and `audit/B/` were not opened before the first verdict below was written.
STATE 18:50 UTC: WORKING VERSION. First complete pass done, no error found. Second pass, computations and literature in progress.

## 0. Verdict (preliminary, after the first pass)

| Statement | Verdict |
|---|---|
| Theorem B in R^N, N >= 2 | VALID |
| Proposition 1 | VALID |
| Lemmas 6, 7, 8, (2.1), (2.2), Theorem C in R^N | VALID |
| Lemma 10 | VALID |
| Lemma 11, Theorem D (D1)-(D3) | VALID |
| Theorem 1 | VALID |
| Theorem 2 (a), (b), (c), (d) | VALID |

## 1. Results of the first pass (every line recomputed by hand)

Section 1.
- Theorem B in R^N, N >= 2 (N = 2 included). Every step of Part I of P181 is free of the dimension: T_ij is divergence free in R^N; |grad w| <= C(N)/d; Lemma 2.1, Hardy's inequality and (4b) are one-dimensional in z; (2.2), Lemma 3.2 and the competitor are pointwise; rho lives in the target disc; the parallel surfaces have dimension N-1; Step 5 is an ordinary differential inequality.
- Proposition 1. One a for two mean values: each bad event has probability < 1/3. kap_eps -> 0 by Lemma 2.1 and dominated convergence. int Y s^{-2} <= C kap_eps, Y(T') <= C T kap_eps, Z(T') <= C(e_eps(g)+T kap_eps). (5.1) at the fixed s_1: (s_1/T')^c Z(T') -> 0 since c > 1; so X(s_*) -> 0 for every large fixed s_*, which is (1.2). Step 5(b) with s_* fixed gives (1.1); its constant comes from Part I only (q, C_1, s_*), g enters only the o(1).

Section 2.
- Lemma 6: factor (r'/r)^{N-2} <= 1; rays <= 2 r^{N-1}/eps; r^{N-1}/d_0 with t >= r'/2 >= 3r/8; inner ball C r^{N-2}; Steklov int_{dB_r}|f-b|^2 <= r int|grad W_1|^2; |W-b| <= C(r^{2-N}A)^{1/2}. Correct for all N >= 2.
- Lemma 7: correct on S^{N-1} for N >= 2 (arcs for N = 2). The scaling r^{N-2}(r^{q-N+1} int)^{1/q} is right.
- (2.1), Lemma 8, (2.2): correct; R = 8t/7 <= 8/35 < 1/4.
- Theorem C: (i) the error is C eps k t_j^{-2} <= eps^{1/2}, because (2.2) is used for Theta(x,2t_j); (ii) int A_j^2 >= c t_j^{2-N} q_j, int A_iA_j <= C t_i^{1-N} t_j q_{i-1}; (iii) correct; N(x,rho_b) <= 2^{N-2} N(y,2rho_b).
- Lemma 10: see Section 2 below.
- Lemma 11: Poincare in B_{K eps} and Cauchy-Schwarz; zeta < s0/2 implies |u| > 1-s0/2, so f is constant there.
- Theorem D: (2.3), (2.4) recomputed. Balls B(x_l,2^{i+1}eps) lie in B_{19/32}, inside B_{5/8}; covering radius 6*2^i eps <= 6/64 < 1/5. Sums: (D1) i^{2al+2+C_7}2^{-2al i}; (D2) i^{p+C_7}2^{-(p-2)i}; (D3) i^{4+C_7}2^{-2i}. Y_low, Y_far and the case of empty V_0 are correct.

Section 3.
- Covering: maximal family with disjoint balls B(x_i,r_i/10); then |y-x_i| < 0.211 r_i < r_i/2; bounded overlap. (D2) keeps its form after scaling. (3.1): C depends on N, al, p only. (3.2): both inequalities rederived for every N.
- Theorem 2 (b): first eps -> 0 with A fixed, by (1.1) and (1.2), then A -> infinity. (c): |H| = 2|Ju|, |grad Phi| <= 1. (d): all implications checked.

## 2. Lemma 10, line by line (first pass)

- Scaling m = r^{2-N} int_{B_{2r}(x)} V_eps. After scaling u is a minimizer in B_{5/2}: 11/16+(5/2)/32 = 0.766 < 1. (2.2) is used at the unscaled radius <= 5/64 < 1/5.
- (a) |j~-j|_{L^2} <= C m^{1/2}; om = 0 where |u| > 1-s0; int|om| <= C m. The formula d_k phi_y = j~_k + int_0^1 t om_kl(z)(x-y)_l dt is verified (also exactly by computer algebra, `audit/A/e1_identities.py`). Kernel: int_{1-t >= |x-z|/4}(1-t)^{-N-1} dt |x-z| <= C|x-z|^{1-N}; |b|_{L^q} <= C m since q(N-1) < N. Calderon-Zygmund for F, 1 < q < infinity; H harmonic; j = grad H + R.
- (b), (c), (d): correct; exponents: second term i^{N/q+1/2} m^{1/4}, and C_7 = 4(N/q+1/2)+1 gives i^{-1/4}. C_8 does not depend on dl_1; dl_1 is chosen before i_0.

(to be continued)
