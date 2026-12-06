# sl2-energy: AUDIT RECORD (coordinator)

Problem: Bourgain-Kontorovich (Discrete Analysis 2018:6, arXiv:1310.7190, Conjecture conj:addEn): E(S_N) << N^{4+eps},
S_N = {gamma in SL_2(Z): ||gamma|| < N}. Literature before this project: only the trivial N^{5+eps} for the full ball.

| Check | Agent | Object | Verdict | Date (PT) |
|---|---|---|---|---|
| Killer | bc-3ef1fd2e-3979-559d-a775-f28c8e210b10 | STATUS claims, numerics to N = 3200 | C1, C2, C3 SURVIVE | 12-05 13:31 |
| Hostile audit 1 | bc-859e561b-f436-5640-ac37-3b53837ecd68 | CONSTRUCTOR.md | C1, C2 VALID WITH FIXES; C3 VALID; serious gap S1 (Lemma 4.2(2), Assumption (A) for the cone) CLOSED by a complete proof with explicit constants in AUDITOR1.md Sec. 2 | 12-05 14:41 |
| Blind reconstruction 1 | bc-4d3d5a90-c4ac-59c9-b716-82fee6a1a2ba | C1, C2 from BK Sec. 6 | VALID (own weighted-inequality proof); written proof VALID | 12-05 14:23 |

## Status: PROVED
- C1: E(S_N) << N^{13/3+eps} for the full ball (any norm).
- C2: N^4 << E(Gamma cap B_N) << N^{4+eps} for Gamma = O^1, O an order in a quaternion division algebra over Q split at
  infinity; extensions to commensurable/conjugate groups and totally real base fields (cocompact arithmetic Fuchsian
  groups). Non-cocompact arithmetic groups: only the upper bound N^{13/3+eps} (M8).
- C3: rational lines on the quadric sections only for det M in {0, 4}; these classes contribute N^{3+o(1)}.
- Cited deep input: Guo-Oh, Math. Proc. Cambridge Philos. Soc. 168 (2020) 249-259, Theorem 1.2 (cone l^4 decoupling,
  n = 3, p = 4, mixed signature allowed); its hypothesis Assumption (A) verified for the determinant cone in
  AUDITOR1.md Sec. 2 (delta <= 1e-4; explicit constants).
- Bonus (BLIND1, not separately audited as a theorem): BK Theorem 1.32 holds for every kappa in (0,1) with exponent
  4 + kappa + eps; weighted inequality E(X) << R^{2+eps} sum_A (1 + R/m(A))^2 -> may appear as a remark.

## Fixes (AUDITOR1.md)
M1 Laba-Pramanik nondegeneracy misquoted (operative: nonvanishing Gaussian curvature). M2 Guo-Oh's (A) not literally
identical to Laba-Pramanik's; mention v2's extra parameter c. M3 A1 read at centres only. M4 '(4.1) <= 0.79' false at
N = 720 (0.7915); use exact identity det(x - y) = det w + u_n u_r (gives 9/16). M5 N_0 must force 5N^{-2} <= delta_0
(N >= 2925) and N >= N_1(Lambda). M6 Prop 7.5 shrink issue (use exact identity). M7 'Takeuchi's characterization' is
the wrong citation: use the definition of arithmetic Fuchsian groups + cocompact iff division algebra. M8 non-cocompact:
only the upper bound. M9 Prop 8.2 needs integer N >= 3 or floor. M10 cosmetic slack.
Also (KILLER/BLIND): BK (6.20)-(6.21) sign errors, typo l.2317, Lemma 6.4/6.6 per dyadic shell, O(N^2 log N) slabs,
Remark 6.1 'around N^4' is N^{3+o(1)}.
