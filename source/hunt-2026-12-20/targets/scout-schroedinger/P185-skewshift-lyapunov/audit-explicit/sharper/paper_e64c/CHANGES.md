# Second P185 paper: new version 2 against the installed version and against version 1

22 December 2026, written 20:23 UTC (system clock, `date -u`). AI-generated, not refereed, not checked by a human. Not installed.

| | installed (`papers/`) | version 1 (`v1/`, 20:05) | **version 2 (this folder)** |
|---|---|---|---|
| main theorem | A >= 70, error 63 A^(-2) | A >= 30, error 34 A^(-5/2) | the same as version 1 |
| pages | 20 | 21 | 21 |
| tex | `4ceac902e35f7d4468af36a71e0af6c5c7ea5f891b6bffbf1e4ee56bd7db593c` | `35a9d917746b3572d89ea3119724311820954d0c8d299be32b4d8d418da59028` | `e64cec7e24744b0e027c592de6e7ae163a64aaa87ef1240bf70219c320b98423` |
| pdf | `086c48b990712f4d3bc5a6a3247f642778bf67bcf5f0e0c251239805738c3aa4` | `c2a002909d067e6846e300e7e16c00ca06a257ea8491e40699b7efd365c5f8ec` | `57f0e9462596a87f4ba4e58fb5fb70646db65bcdc1b1ff57a3fa961aec959f06` |

`changes.diff` = diff installed -> version 2. `changes_since_v1.diff` = diff version 1 -> version 2. "Line" means line of the tex file.

## 0. Changes from version 1 to version 2 (the findings of `AUDIT-PAPER-BULK.md`, first version, and F6, F7 of `AUDIT-6-sharper.md`, Sections 8 and 9)

Sections 2 to 5 (Lemmas 4 to 9, Remark 11, (2.10)) and Section 7 up to Remark 15 are the same as in version 1, except the last sentence of Remark 10. All numbers are the same.

| line in version 2 | place | change |
|---|---|---|
| 3 | preamble | package `placeins`, so that the tables stand before the Provenance |
| 46 | abstract | "0 < abs(E) < 2"; K3 as a new short sentence (version 1 had no sentence on the dense G_delta set); "no lower bound for L" in place of "nothing" for a typical fixed alpha and for excluded energies |
| 66 | Section 1.1 | "For E not 0 this is the leading term ..."; new sentence: at E = 0 the leading term of the random model is about 0.914 L_*, with a citation (Sadel, Schulz-Baldes, Sections 2 and 8, read; the constant computed from their formulas and confirmed by a simulation); "For nu = 2 and E not 0 this is the prediction" |
| 102 | after Corollary 2 | K1, with the ending "which we do not have in this paper" and a pointer to the proof |
| 105 | Section 1.3, first sentences | L1 |
| 123 | "Limits of Theorem 3" | L2, L3. **Not in the report:** the first sentence "It says nothing about any point of the spectrum" had the same fault as the sentence on typical alpha (Theorem 3(2) is an upper bound at every energy). Now: "Parts (1) and (3) say nothing about any single point of the spectrum." |
| 147 | Section 1.5, "Mixing dynamics" | **Not in the report:** the asymptotics with D(kappa) hold for 0 < abs(E) < 2 only; at E = 0 there is a different constant |
| 154, 156 | Section 1.6 | **Not in the report:** "We have no result on the following points" was false for the same reason. Now: no lower bound for L at single energies in the cases (i) to (iii), no result on (iv) |
| 565 | Remark 10, last sentence | F6 of AUDIT-6: in which sense the power is optimal |
| 584 to 586 | end of the proof of Corollary 2 | K2, with two small additions: O_n has period 1; "for large n" |
| 763 | proof of Corollary 16, beginning | C1 |
| 775 | proof of Corollary 16, end | C2, C3 |
| 824 | before the Provenance | `\FloatBarrier` |
| 826 | Provenance | Corollaries 2 and 16 were checked by another AI agent; this agent found that the set G has measure 0; F7 of AUDIT-6 (the auditor of the sharper version gave the idea of the proof of Corollary 16 and checked the printed proof), without the words "no third agent has done this", because the reader has done it now |
| 864 | bibliography, [SSB08] | which sections we read |

## 1. All changes against the installed version

| installed line | line in version 2 | place | change |
|---|---|---|---|
| 45 | 46 | abstract | shortened to about 220 words; numbers of the sharper theorem; see Section 0 |
| 65 | 66 | Section 1.1 | see Section 0 |
| 70, 72, 74 | 71, 73, 75 | Theorem 1 | 70 -> 30, `63/A^2` -> `34/A^{5/2}`, 0.98 -> 0.99 |
| 77 | 78 | text after Theorem 1 | new first sentence: "The power A^{-5/2} is optimal, see Remark 10." |
| 86, 88 | 87, 89 | Corollary 2(a) | 70 -> 30, `lambda^2/4900` -> `lambda^2/900`, 0.98 -> 0.99 |
| 101, 104, 122 | 102, 105, 123 | after Corollary 2, Section 1.3 | K1, L1, L2, L3; see Section 0 |
| 127 to 132 | 128 to 132 | Section 1.4, second paragraph | new text for the new proof (three heights h_0, 2h_0, 3h_0 with h_0 = e^{-s^2/16}); fixes F2, F3 of AUDIT-6 |
| 147, 154, 156 | 147, 154, 156 | Sections 1.5, 1.6 | see Section 0 |
| 149 | 149 | Section 1.5, "Rational frequencies" | `70 Q^{-1/2}` -> `30 Q^{-1/2}` |
| 259 | 259 | equation (2.10) | correction: the identity z_K^+ + z_K^- = 2 z_K + chi' holds modulo 2 pi only (the b_j are phases). It is used only in exponentials, nothing else changes |
| 368 to 505 | 368 to 529 | Section 4 (Lemmas 7, 8, 9) | the audited text of `part5.tex`; later changes: three headings, and one sentence before (4.3): "use that z_K^+ + z_K^- = 2 z_K + chi' modulo 2 pi" |
| 507 to 544 | 531 to 566 | Section 5 with Remark 10 | the audited text of `part5.tex`; in Remark 10 the fix F1 of AUDIT-6, long form (see Section 3) |
| 558, 562 | 580, 584 to 586 | proof of Corollary 2, (a) and (c) | the numbers 70 -> 30, 4900 -> 900, 63(...)^{-2} -> 34(...)^{-5/2}; K2 |
| 739, 751 | 763, 775 | proof of Corollary 16 | C1, C2, C3 |
| 756, 759 | 780, 783 | Section 8, first two paragraphs | which values of A are in the range of the theorem; the bounds of the new theorem |
| 783 | 806 | Section 8, after Table 1 | fix F4 of AUDIT-6 (two reasons for the deviations) |
| 802 | 826 | Provenance | new text |
| 840 | 864 | [SSB08] | which sections we read |

## 2. Not changed against the installed version

- Theorem 3, Section 1.7, Section 2 except (2.10), Section 3 (Lemmas 5 and 6, equations (3.1) to (3.4)), Remark 11.
- Section 7 up to Remark 15 (Lemmas 12, 13, Proposition 14, proof of Theorem 3, Remark 15) and the statement of Corollary 16.
- Tables 1 and 2.
- All numbers of theorems, corollaries, lemmas and remarks (1 to 16) and of equations. Lemmas 7, 8, 9, Remark 10 and the equations (4.1) to (5.4) have new contents (since version 1).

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
