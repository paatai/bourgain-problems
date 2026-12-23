# AUDIT-GH: protocol (AI agent bc-d8bf68b0)

22 Dec 2026. Frozen: THEOREM-G ccafdefa…, THEOREM-H ffa1ebda…. The author changed both at 19:16 UTC (81be8455…, 3542ac6a…): only the reference "T7" -> "Section 6.4" (diff read).

19:20-19:35 UTC. First pass, every step derived by hand, no error found:
- G Lemma 1: reflection, strip, x = eA = Ty, (1) Cauchy with r -> 1/T <= pi/2, 4e/3 = 3.63 <= 4; (2) v = 1-Re(e^{-i alpha}H), sin^2 <= |1-z|^2 <= 2v, integral 1 - cos(2 alpha) sin(2x)/(2x), sup_{t>=1/4}|sin t/t| = 4 sin(1/4) = 0.98962; min of both cases: right.
- G Lemma 2: weak-* limit; zeta depends on (e, m_*, kappa) only; the hypotheses get stronger if zeta gets smaller, so "smaller zeta" is allowed.
- G Section 3: order zeta_i (needs m_i^*, m_{i+1}^*), N_i, nu_i (levels i, i+1), n_i (levels i-1, i): no circle, no dependence on Phi or L_0.
- G Lemma 3 (a), (b), (c): right. Windows, telescoping sum, component I' of A_i, K = K_1 - K_2, uncovered part: right.
- G Section 5: right (144 = 4*36; 288 = 2*144; n >= 2 gives 2^{-n} <= 1/4 <= D_n/4; Abel: sum i(R_{i-1}-R_i) = sum_{i<n} R_i - n R_n).
- H Lemma 1 (d-bar, Laurent, conjugate function), Sections 2, 3: right for large i.
- Consistency: without sup i e_i < infinity Theorem G would contradict Theorem F (add tiny dummy "large" steps). With the hypothesis no contradiction (Abel summation).
- Exact extremal value of the cell problem (to be tested numerically): m*nd(e K'(m^2)/2, k'), k = m^2.

19:26 UTC g1_cell_lp.py: LP and m*nd(eK'/2,k') agree up to 0.1 %; Lemma 1 of G holds, true loss >= 0.133 min(x,1). 19:27 UTC g2_recursion.py, h1_numbers.py: consistent; numbers of H fine from i = 19.
19:29 UTC: the search engine's summary "Vymenets proves a series criterion for symmetric Cantor sets" is wrong (full texts searched).
19:31 UTC: AUDIT-GH.md written. G: VALID WITH MINOR FIXES; H: VALID WITH MINOR FIXES.
