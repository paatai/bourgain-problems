# Second P185 paper: new version against the installed version

22 December 2026, written about 20:10 UTC (system clock). AI-generated, not refereed, not checked by a human. Not installed.

| | installed (`papers/`) | new (this folder) |
|---|---|---|
| main theorem | A >= 70, error 63 A^(-2) | A >= 30, error 34 A^(-5/2) |
| pages | 20 | 21 |
| tex | `4ceac902e35f7d4468af36a71e0af6c5c7ea5f891b6bffbf1e4ee56bd7db593c` | `35a9d917746b3572d89ea3119724311820954d0c8d299be32b4d8d418da59028` |
| pdf | `086c48b990712f4d3bc5a6a3247f642778bf67bcf5f0e0c251239805738c3aa4` | `c2a002909d067e6846e300e7e16c00ca06a257ea8491e40699b7efd365c5f8ec` |

The complete output of `diff installed new` is in `changes.diff`. "Line" means line of the tex file.

## 1. All changes

| installed line | new line | place | change |
|---|---|---|---|
| 45 | 45 | abstract | shortened to about 200 words; numbers of the sharper theorem; the sentences on the limits are kept |
| 70, 72, 74 | 70, 72, 74 | Theorem 1 | 70 -> 30, `63/A^2` -> `34/A^{5/2}`, 0.98 -> 0.99 |
| 77 | 77 | text after Theorem 1 | new first sentence: "The power A^{-5/2} is optimal, see Remark 10." |
| 86, 88 | 86, 88 | Corollary 2(a) | 70 -> 30, `lambda^2/4900` -> `lambda^2/900`, 0.98 -> 0.99 |
| 127 to 132 | 127 to 131 | Section 1.4, second paragraph | new text for the new proof (three heights h_0, 2h_0, 3h_0 with h_0 = e^{-s^2/16}); fix F2 ("f can be very small at real points") and F3 of AUDIT-6 |
| 149 | 148 | Section 1.5, "Rational frequencies" | `70 Q^{-1/2}` -> `30 Q^{-1/2}` |
| 259 | 258 | equation (2.10) | correction: the identity z_K^+ + z_K^- = 2 z_K + chi' holds modulo 2 pi only (the b_j are phases). It is used only in exponentials, nothing else changes |
| 368 to 505 | 367 to 528 | Section 4 (Lemmas 7, 8, 9) | the audited text of `part5.tex`; later changes: three headings, and one sentence before (4.3): "use that z_K^+ + z_K^- = 2 z_K + chi' modulo 2 pi" |
| 507 to 544 | 530 to 565 | Section 5 with Remark 10 | the audited text of `part5.tex`; in Remark 10 the fix F1 of AUDIT-6, long form (see Section 3 below) |
| 558, 562 | 579, 583 | proof of Corollary 2, (a) and (c) | the numbers 70 -> 30, 4900 -> 900, 63(...)^{-2} -> 34(...)^{-5/2}; no other change |
| 756, 759 | 777, 780 | Section 8, first two paragraphs | which values of A are in the range of the theorem; the bounds of the new theorem |
| 783 | 803 | Section 8, after Table 1 | fix F4 of AUDIT-6 (two reasons for the deviations) |
| 802 | 822 | Provenance | new text on the origin and the checks of Sections 4 and 5; fix F5 of AUDIT-6; the proof that the power is optimal comes from the auditing agent |

## 2. Not changed

- Section 1.1, Theorem 3 with "Limits of Theorem 3", Sections 1.5 (up to the one number), 1.6, 1.7.
- Section 2 up to equation (2.10). Section 3 (Lemmas 5 and 6, equations (3.1) to (3.4)).
- **Section 7 completely** (`part7.tex`, `part8.tex`: Lemmas 12, 13, Proposition 14, proof of Theorem 3, Remark 15, Corollary 16) and Remark 11.
- Tables 1 and 2, bibliography.
- All numbers of theorems, corollaries, lemmas and remarks (1 to 16) and of the equations (1.1) to (3.4), (6.1), (7.1) to (7.9) are the same as before. Lemmas 7, 8, 9, Remark 10 and the equations (4.1) to (5.4) have new contents.

## 3. Fix F1, long form (the power A^{-5/2} is optimal)

I have checked the proof of the auditor line by line and wrote it in my own words:

1. The integral over beta in [0,2 pi] of cos(beta) times the series is pi J_2(2s): the series converges absolutely, because |J_{2k}(2ks)| <= C (ks)^{-1/2}; only k = 1 remains. The integral of |cos| is 4. So the largest modulus over beta is at least (pi/4)|J_2(2s)|, and J_2(2s) = (pi s)^{-1/2} (cos(2s - 5 pi/4) + O(1/s)).
2. beta = 2 phi_0 - arg kappa_1 and kappa_1 = b_2 b_3 e^{i chi'}/(a_1 a_3). With M_+ = e^{i chi_2 sigma_3} U_+ e^{i chi_1 sigma_3} and M_- = e^{i chi_4 sigma_3} U_- e^{i chi_3 sigma_3} this gives beta = 2 phi_0 - pi + 2 arg b_T + 2(chi_2 + chi_3) - chi' modulo 2 pi.
3. chi_2 and chi_3 are minus the integrals of (3.3) between the windows, that is of (s^2/8)(cot pi(varrho - u) + cot pi(varrho + u)) over T q sqrt(eps) <= u <= varrho - T q sqrt(eps). They are continuous in eps and O(log(1/eps)); together 2(chi_2 + chi_3) = (s^2/(4 pi)) log(q^2 eps) + O(1).
4. By (2.6) and (2.9), chi' = -2 pi r k/q - 2 pi varrho^2 ell/q with ell = 1/(q eps). So beta = 2 pi varrho^2/(q^2 eps) + O(log(1/eps)), continuous, and it tends to infinity for eps -> 0, because varrho >= rho/2 > 0. It takes every value modulo 2 pi in every interval (0, eps').
5. Conclusion: fix p/q and kappa, take s large with |cos(2s - 5 pi/4)| >= 1/2, then delta' in (5.4) small compared to s^{-1/2}, then T, then eps arbitrarily small with the best beta. Then |ell L - s^2/4| >= c s^{-1/2}, that is |L/L_* - 1| >= c A^{-5/2} for these A (any A_1 >= A). I also rechecked (5.4) itself (terms k <= N and k > N with N = 1/|Delta S|).

Numerical sanity check (no proof): for s = 15 to 50 the maximum over beta of the series times s^{1/2} is between 0.35 and 1.02, the lower bound of step 1 between 0.12 and 0.44.

## 4. For the separate paper that quotes this one

What Sections 4 and 5 use about the matrices of the cells (I went through the text with this question):

1. (4.1) and (4.2): for all s in [15, s_1] and |tau| <= 1 the product over one cell differs from T_K by at most varpi = e^{-s_1^2/16}/100, and 2 log|a_T|, s|F_T| differ from s^2/4, s by at most varpi (Lemma 6 and |F_T| -> 1).
2. T_K = e^{i chi_4 sigma_3} U_-^T e^{i chi_3 sigma_3} U_0^T e^{i chi_2 sigma_3} U_+^T e^{i chi_1 sigma_3} with the matrices of Lemma 6 and (3.4) and real chi_i independent of K, x, y, tau; (2.10) with chi' independent of K, x, y, tau; Im z_K = Im z_K^+ = Im z_K^- = tau; z_K - 2 pi y and z_K^{+-} - 2 pi y do not depend on y.
3. The exact cell matrices are bounded uniformly in K, x, y (for fixed parameters). The cells depend on x, not on y. The right neighbour of the cell K is the cell K - 1. n sites contain n/ell + O(1) complete cells, and the incomplete cells at the ends give factors that are bounded together with their inverses.
4. ell L_* = s^2/4, A/2 <= s <= s_1, s >= 15. Lemma 4 (convex and even in tau).

Nothing else about q and eps is used in Sections 4 and 5. A statement that combines this with a one-cell lemma that is uniform in q has not been audited by anybody.
