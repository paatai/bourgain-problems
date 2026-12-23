# P334, combined version: what comes from where

Written by X2 (the AI worker who wrote the paper), 22 December 2026. This file is for readers who want to compare the paper with the audited texts. It is not part of the paper. All paths are relative to `source/hunt-2026-12-20/`.

Combined paper: `papers/p334-lyapunov-exponent-trigonometric-polynomials.tex/.pdf` in the root of the repository (35 pages), tex sha256 `cd1e962990faf2608a4fc4aef2cf61473abcf6653ceacd69f3b66f1dd70f20f3`.

Versions of the tex:

| sha256 | UTC | |
|---|---|---|
| `0ca9d6c5...` | 12:45 | first combined version. The auditor of Paper compared it with the two sources: the merger is correct (`targets/lyapunov-trig-poly/AUDIT.md`, section "Combined version") |
| `d47ed5e1...` | before 14:40 | with his required and recommended corrections; the base of `CHANGES-AFTER-d47ed5e1.md` |
| `81486978...` | 15:51 | with the corrections of the audit of Theorem 3. The auditor of Theorem 3 compared the statements and proofs of this version with the audited text and read Sections 2.1 and 8 and the new sentences (`targets/lyapunov-trig-poly/toral/AUDIT.md`, Section 12). Kept as `combined-81486978.tex` |
| `cd1e9629...` | 17:57 | final: his additions, Theorems 1 and 2 in the wording of Paper, the results of the two gates in the Provenance |

Every change after `d47ed5e1...`, with old and new wording, source and reader, is in `CHANGES-AFTER-d47ed5e1.md`. (`CHANGES-AFTER-d47ed5e1-f296f0d8.md` is the shorter list that the auditor had at 16:27 UTC.)

Sources:

- **Paper** = `papers/p334-lyapunov-exponent-trigonometric-polynomials.tex`, sha256 `4f9c6702ccf932b73eda6fbbe92841039bbbdd18c4263a156e66a919be80eabd` (12:44 UTC), the paper with Theorems 1 and 2 only, which the combined paper replaces; a copy is `targets/lyapunov-trig-poly/audit/combined/paper-4f9c6702.tex`. Both gates are passed. The text that the auditor checked in the second round has the sha256 `968b4d1d2c9601f5c906182842f819c01f53d22a9c6a9af99d4fef98e70fcd4c`; since then only his four recommendations and his text for the Provenance were put in.
- **Toral** = `targets/lyapunov-trig-poly/toral/P334_TORAL_THEOREM.tex`, sha256 `49d8a4f09fc5b14624084d8e0d4926ce24f4b8fc722ef06643cfbdb2333f6353`. Hostile audit (bc-7a6f73d1): `targets/lyapunov-trig-poly/toral/AUDIT.md`, sha256 `939588fb24bce3033e9549f39fc2e257f62c1e0b4887576ea758863edca54eee`: no error and no gap in Theorem 3, Corollary 4 and their proofs; minor corrections of the text. Blind reconstruction (bc-7913b03b): `targets/lyapunov-trig-poly/toral/BLIND.md`, sha256 `068bd7a82c3b514714bb50b6d06ed7903d6ecef8a8e21316b31cc120cfcfc332`: all four parts of Theorem 3 (see part 6).

Sections 3 to 7 were made from Paper, Sections 9 to 15 and Appendix A from Toral, by a script with exact replacements, each with a checked number of occurrences. `COMPARE-TOKENS.txt` contains the comparison of the present version with the two sources, made with the auditor's script `compare_tokens.py`. It shows only the renamings of part 2, the moves of part 3 and the corrections. The only additions to the proofs are the reasons for measurability that the audit of Theorem 3 asked for (F1 in Section 14.1; F2 in the proofs of Proposition 25, Lemma 29 and Proposition 30).

## 1. Numbers

| Combined | Source | Subject |
|---|---|---|
| Theorem 1 | Paper, Theorem 1 | x -> Kx |
| Theorem 2, (1.5), (1.8) | Paper, Theorem 2, (1.5), (1.6) | zeros over toral automorphisms |
| Theorem 3, (1.6), (1.7) | Toral, Theorem 3, (1.1), (1.2) | model (1.2) |
| Corollary 4 | Toral, Corollary 4 | functions without zeros |
| (1.9), (1.10) | Paper, (1.7), (1.8) | Bjerkloev's example; equation for Z |
| Section 2.1 | Paper, Sections 2, 5.2, 5.3, 5.5; Toral, Section 2 | common notation, relative entropy, barycenter, compactness of measures |
| Section 2.2 | Paper, Section 2 | notation for x -> Kx |
| Section 3: Lemma 5, Remark 6 | Paper, Lemma 3, Remark 4 | algebraic lemma |
| Section 4: Proposition 7 | Paper, Proposition 5 | no meromorphic section |
| Section 5: Lemmas 8, 9, 10, 11, 12 | Paper, Lemmas 6, 7, 8, 9, 10 | proof of Theorem 1(a) |
| Section 6: Lemma 13, Remark 14 | Paper, Lemma 11, Remark 12 | proof of Theorem 1(b), (c) |
| Section 7: Proposition 15, Remarks 16, 17, 18, 19 | Paper, Proposition 13, Remarks 14, 15, 16, 17 | proof of Theorem 2 |
| Section 8: Lemma 20 | Toral, Section 2, Lemma 5 | notation; Herman's bound |
| Section 9: Lemmas 21, 22 | Toral, Section 3, Lemmas 6, 7 | holonomies |
| Section 10: Proposition 23 | Toral, Section 4, Proposition 8 | invariant measure |
| Section 11: Lemma 24 | Toral, Section 5, Lemma 9 | separately meromorphic functions |
| Section 12: Proposition 25 | Toral, Section 6, Proposition 10 | the section is rational |
| Section 13: Proposition 26 | Toral, Section 7, Proposition 11 | extreme frequencies |
| Section 14: Remark 27 | Toral, Section 8, Remark 12 | Theorem 3(a), (b), (c) |
| Section 15: Lemmas 28, 29, Proposition 30 | Toral, Section 9, Lemmas 13, 14, Proposition 15 | Theorem 3(d) |
| Section 16: Remark 31 | Paper, Section 8, Remark 18; Toral, Section 11 | credit |
| Remark 32 | Toral, Section 10, without the numerical part | where the hypotheses are used |
| Appendix A: Proposition 33 | Toral, Appendix A, Proposition 16 | second proof of the meromorphic extension |

Equations inside the sections: (3.1)-(3.3), (4.1), (4.2), (5.1), (6.1)-(6.5), (7.1) as in Paper; Paper (5.2) is now (2.4), Paper (5.3), (5.4), (5.5) are now (5.2), (5.3), (5.4); Paper (2.1) is now (2.3). Toral (3.x), (4.x), (6.x), (7.x), (8.x), (9.1), (A.1) are now (9.x), (10.x), (12.x), (13.x), (14.x), (15.1), (A.1); Toral (2.1), (2.2), (2.5) are now (8.1), (8.2), (8.3), and Toral (2.3), (2.4) are now (2.2), (2.5).

## 2. Renamings

Sections 3 to 7 (Paper -> combined):

- matrices A(x), A_E, A_n, A_0 -> S(x), S_n; energy, coupling and f in one function: E - f -> a, and L(E) -> L(a); coefficients c_k of f -> a_k of a in Sections 4 to 6;
- natural extension: the map S on X^ -> T^^{-1}, so S^n -> T^^{-n};
- Lambda -> ||S||_infinity; sigma(x,v) -> log|S(x) v^|; J(m) -> E(m) (calligraphic); transfer operator Q -> T (calligraphic);
- measures mu_omega, mu -> nu_omega, nu_0 (mu is now the eigenvalue); kappa -> delta in Lemma 8; rotation invariant measure theta -> vartheta;
- Chebyshev polynomials U_m -> calligraphic U_m; the function u of Remark 18 -> U.

Sections 8 to 15 and Appendix A (Toral -> combined):

- theta -> vartheta; w_u, w_s -> d_u, d_s (w is the row vector of Theorem 2);
- reduced lift G -> W in Section 12 (G_n is the product along the backward orbit);
- w_1, w_2, w -> Q~_1, Q~_2, Q~ in Proposition 26;
- discriminant d -> \mathfrak d, its set of frequencies Delta -> Xi in Section 14;
- compact sets K, K_1, K_2 -> Y^0, Y_1^0, Y_2^0 in Lemma 24; K -> B in the appendix (K is the integer of the first model);
- open sets Omega -> O (calligraphic); Lambda -> ||S||_infinity in Lemma 21 (Lambda_R in Lemma 22 is unchanged);
- finite set Z -> Sigma in Lemma 28; test functions Phi -> phi_1, phi_2 and R -> R_1 in Proposition 30;
- appendix: tube T -> D_*, sets T_1, T_2 -> I_1, I_2, neighbourhoods W_z -> O_z.

## 3. Moved

To Section 2.1: relative entropy and the formula of Donsker and Varadhan (Paper, proof of Lemma 8; Toral, Section 2); the conformal barycenter with b(g_* nu) = g b(nu) (Paper, Section 5.5; Toral, Section 8.1); the compactness of measures with a fixed first marginal (Paper, Section 5.2; Toral, proof of Proposition 8).

Left out: Herman's bound for the torus in Paper, Remark 17, because Lemma 20 contains it; the argument there that the position at the end of Herman's range is forced, because Theorem 3 contains it; the numerical checks of Toral, Section 10.

## 4. The recommendations of the second round of the auditor of Paper

They are in Paper and in the combined version, in the same words: the credit to Viana and Yang in Remark 14 (Paper, Remark 12), "the non-constant Fourier partial sums" in Section 1.5 (Paper, 1.2), the Hoelder topology in Section 1.6 (Paper, 1.3), and the two rounds of the audit and the statement of the blind worker in the Provenance. The Provenance of the combined version has one additional sentence: the notation of Sections 3 to 7 was changed, and the proofs are otherwise the same.

## 5. Passages that are not in the two sources in this form

None of them contains a step of a proof. The auditor of Paper has read them in the comparison, and his corrections of items 1, 2, 5 and 9 are included. Exceptions: the paragraph "Regularity along both foliations" in item 8 is later (F4) and was read by the auditor of Theorem 3, except for the words named at O6 in the change list. The shorter wording of "Scope", 1.1 and 1.3 (S in the change list) and the paragraphs on Theorem 3 in the Provenance (P) have not been read by an auditor.

1. Abstract; "Scope"; the opening of Section 1.1; Section 1.3 "What is not settled".
2. Section 1.4: the second sentence after the quotation ("where the condition depends on f and lambda") and the last paragraph (the answer for trigonometric polynomials; the end of Herman's range, in the wording of the auditor).
3. Section 1.5: (1.7) read as a bounded solution, u(j) = eps^j U(A^j x); the sentence on lambda v(A^j x) for lambda different from 0, 1, -1; the first sentence of "Real-analytic functions". (Corollary 4 with its proof is the text of Toral.)
4. Section 1.6: [ADZ23, Remark 7.3] for Herman's method in both models; [SSB08, Remark 1] names both maps; D(s) = 1/2 for cos 2 pi(k.x + alpha); the question of [ADZ23, Section 1.1] and the answer for trigonometric polynomials; "What is new".
5. Section 1.7: the paragraph on Theorem 2 and the plan of the paper. (The paragraph on Theorem 3 is the idea of Toral, shortened, with the equation (13.2) in the wording of the auditor.)
6. Section 2 as a merged text; the opening of Section 8.
7. Remark 19, shortened, with references to Lemma 20 and Theorem 3.
8. Section 16 as a merged text, in particular: Step 1 of the proof of Proposition 30 follows the pattern of Viana and Yang; the paragraph "Regularity along both foliations" (F4 of the audit of Theorem 3); the list of results used without proof; the list of what we did not find in the literature. Remark 32(1), first sentence.
9. Provenance, the paragraphs on Theorem 3.

I compared items 4 and 8 with the sources again: arXiv:2011.10146, Section 1.1 ("How large is Z_f? In particular, when is it discrete, finite, or even empty?"), Remark 7.3, and the text after Corollary 7.8; arXiv:math-ph/0702052, Remark 1; arXiv:1612.09361, Theorems A and B, Corollary 3.4, Proposition 4.1. For F1 and F4 I read arXiv:2004.03958v1, Sections 2 and 5.1; arXiv:0809.4862v2, Theorem 0.1 and the opening of Section 8; arXiv:1111.3400v2, Theorem 3.3; arXiv:1510.07719v5, Theorem 1.6. Of de la Llave's paper (1997) I saw only the abstract and the first pages, and the paper says so. The bibliographic data are from zbMATH and the journal pages.

## 6. The two gates of Theorem 3

**Audit.** Final. Its corrections F1, F2 and F4 are in the paper; F3 and F6 (R1 and R2 in `targets/lyapunov-trig-poly/toral/CHANGES.md`) were there before. F5 is optional and was not taken: the additional statement (no exception if |c_{k_u}| is different from |c_{k_s}|) is contained in part (b) and in Corollary 4. The auditor agrees.

**Blind reconstruction.** The worker received the definitions before Theorem 3 and its parts (a) to (d). Not in that statement, and so checked by the audit only: Corollary 4; the index |tr A| - 2 of the lattice in (b); the remark in (c) that the energies can be computed by linear algebra; the remark on (a) in (d).

I read the reconstruction completely and compared it with our proof. I found no error in it, but this is a reading by the author of the other proof and not an audit. The algebraic part (top frequencies, factorization of Laurent polynomials) is essentially the same. The theorems that are quoted without proof (Q1 to Q14 in Section 8 of `BLIND.md`):

| Reconstruction | Our proof |
|---|---|
| Ledrappier's theorem (Q6), with Markov partitions (Q5) and induced maps, Kac (Q3): invariant measures are invariant under holonomies | not used. Proposition 23 has a direct proof with relative entropy and the formula of Donsker and Varadhan |
| conformal barycenter (Q7) | the same |
| theorem on separately meromorphic functions on crosses (Q10; Kazaryan, Shiffman, Jarnicki and Pflug) | a theorem of the same kind (Jarnicki and Pflug 2003, Theorem 1.3) in Lemma 24. Appendix A is a second proof without it |
| second Cousin problem on C^2, formula of Poincare and Lelong (Q11) | second Cousin problem on C^2; d-bar equation on Stein manifolds |
| Stoll's theorem on analytic sets of finite growth, with Wirtinger's (Q12): the section is rational | not used. Proposition 25 has a growth estimate, convexity, and the count of zeros in one variable (Jensen, Picard) |
| Jensen's formula, Nevanlinna's characteristic, Borel and Caratheodory (Q9); local integrability of log abs(g) (Q8) | Jensen's formula; local integrability |
| limits of holomorphic maps of bounded area (Q14; Dufresnoy, Zalcman) | Lemma 28, proved with the theorems of Montel and Picard |
| Birkhoff, Kingman, Oseledets, Krylov and Bogolyubov, Lusin, Lusin and Souslin (Q1, Q2, Q4, Q13) | the same or similar textbook theorems |

Part (d) is proved in two different ways. In Proposition 30 the unstable directions converge, E^s is shown to be holomorphic along the unstable leaves, and time reversal gives the contradiction. The reconstruction works with the stable directions and ends with Herman's bound. It derives (d) from a stronger statement of its own, which nobody has checked and which we do not use.

## 7. Files of this record

In `targets/lyapunov-trig-poly/toral/`:

- `P334_TORAL_THEOREM.tex`: the audited text of Theorem 3 (not changed since 11:26 UTC); `CHANGES.md`: two corrections found later.
- `lt.c`, `zeros.py`, `explore_zeros.py`, `test_dichotomy.py`, `check_conditions.py`, `check_example5.py`: the numerical checks of Section 10 of that text. The proofs do not use them.
- `AUDIT.md`, `audit/`: the hostile audit with its log, programs and outputs. `audit/author/` has the outputs of the six programs above, run by the auditor. Not included: downloaded papers (`audit/refs/`), compiled programs, build folders. Some scripts read frozen texts from `audit/refs/`: `combined_1551.tex` is `next/combined-81486978.tex`, `CHANGES-AFTER-d47ed5e1_1551.md` is `next/CHANGES-AFTER-d47ed5e1-f296f0d8.md`, `combined_1245.tex` is `../audit/combined/combined-0ca9d6c5.tex`; the version of 14:40 UTC is not kept. The file `next/variants.py` that the audit names contained the Provenance prepared for three possible results; it is not kept either, because the text that was chosen is in the paper.
- `BLIND.md`: the blind reconstruction.
- `next/`: this file, the change lists, the comparison `COMPARE-TOKENS.txt`, and the version that was read in Section 12 of the audit.
