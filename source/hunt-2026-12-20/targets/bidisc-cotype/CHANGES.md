# Changes to the frozen text CONSTRUCTOR.md (sha256 abf176d7..., 13:23 UTC)

CONSTRUCTOR.md itself is not edited. The paper `papers/p047-cotype-dual-bidisc-algebra.tex` and SHEET-TEXT.md use the new wording.
No statement of a theorem, no constant and no proof is affected by the entries below. Entries 1, 2 are from 13:58 UTC; entries 3-12 come from the
final audit (AUDIT.md, 14:49 UTC).

| No. | Place in CONSTRUCTOR.md | Old | New | Reason |
|---|---|---|---|---|
| 1 | Introduction, last paragraph before Section 1 | "... would be a positive answer to (b), because functionals of finite rank are dense." | "... would be a positive answer to (b), because by Fejer means (Section 4.0) it is enough to prove the inequality for functionals of finite rank." | Finite-rank functionals are norm dense in the space of functionals given by L^1 functions, but not in all of A(D^2)^*. What is used (and proved in 4.0) is only that the norms of f^N converge to the norm of f. Section 8.1 already has the correct wording. |
| 2 | Section 8.3, third item | "E = Z_+ u {-2^n : n > 0}" | "E = Z_+ u {-2^n : n >= 0}" | This is the set in the source. The argument is the same for both sets. |
| 3 | End of Section 6 | "Theorem 1 is not contained in Theorem 2, because ..." | "Theorem 1 follows from Theorem 2, except for the explicit dependence of the constant on s." | The old remark is false. By (4.3), (4.4) with n = 1 the integral of \|\|c^x\|\|_E is at most C s (1+log K) \|\|f\|\|, so f^N is (s', C K s (1+log K))-dominated, and this constant enters Theorem 2 only through its logarithm. |
| 4 | Lemma 1 (title and text) | "Bourgain-Davis, Section 2" | Bourgain; proof in Dechamps-Gondim, Asterisque 121-122 (1985), Theoreme 1.9, pp. 177-179; Bourgain-Davis (1986), Section 1, Corollary 1.4. The constant C/(1-q) and the version with spaces X_sigma are proved in the text. | Wrong pointer; earlier source for the scalar case. |
| 5 | Lemma 2 | no source for the proof | The main step (outer function Theta, operator Theta^{1/2} R_-(Theta^{-1/2} .)) is the argument of Dechamps-Gondim, pp. 179-180, and Bourgain-Davis, Section 2. | Missing credit. |
| 6 | Section 4 (scheme of the proof) | no source | The scheme is that of Kislyakov, Zap. Nauchn. Sem. LOMI 157 (1987) 146-150 (again in his survey, 1991, pp. 70-71), for one fixed reflexive subspace. Its first half is due to Bourgain (Dechamps-Gondim, pp. 177-180). New as far as we know: the constant C/(1-q) and the choice of q, the weight w(y)dy with cutoffs for weights without regularity, and Proposition 4. | Missing credit for the method. |
| 7 | Section 8.3, credit for Corollary 1.1 | only multiples of characters (Kislyakov 1981) | add: Bourgain, Trans. AMS 286 (1984), Corollary 6.2 = Asterisque 131 (1985), Proposition 7 (p. 284) = Dechamps-Gondim, Corollaire 1.8: the inequality, with the maximum over the signs, for the tensors e^{-imx} (x) b_m with arbitrary b_m. | Missing credit for a part of the result. |
| 8 | Section 8.3, third item | source: Preprint ESI 711 (1999), Section 11 | first source: Kislyakov, Algebra i Analiz 3:4 (1991) 1-77, Theorem 4.3.5, p. 74 | Earlier source. |
| 9 | everywhere | finite cotype = (a), cotype 2 = (b) | the words "finite cotype" and "cotype 2" | Bourgain's Problem 1 (Trans. AMS 286, p. 333) has the opposite order. |
| 10 | Corollary 1.3 | "c" | "c" with a slightly smaller absolute constant | Audit, Section 3, item 19. The statement does not change. |
| 11 | Section 8.2 | "more than half of the f_j must have rank > ..., and must fail to be ...-dominated" | the same with adjusted constants, if one set of indices is to serve for both conditions | Audit, item 30. The paper states the two consequences separately. |
| 12 | Section 9, item 2 | "the proof gives about 60" (constant in (2.4)) | "about 50" | Audit, Section 4. Not used anywhere. |

## Differences between the paper and the frozen text

Notation only: lifts C_j -> tilde c_j; density in x U_0 -> u; K_j(x) -> tilde k_j(x); index of the dyadic levels m -> l; probability space in Lemma 1 S -> Sigma;
A in Lemma 5 -> Q. Theorem 3 is stated in the paper for all H(eps) in L^p (in the frozen text this is the remark after the proof).

## Changed places in the paper (version of 13:37 UTC -> version after the audit, 17 pages)

1. Abstract: the two public sentences of the audit word for word; credit (Kislyakov 1981; Bourgain 1984 and 1985); the sentence on the idea of the proof word for word.
2. Section 1.1: Dechamps-Gondim (1985), p. 177, and Pisier (1992), Problem 8.5, as further sources of the questions.
3. After Corollary 1.1: pointer to the known special cases.
4. After Theorem 2: Theorem 1 follows from Theorem 2 up to the dependence on s (entry 3).
5. Section 1.5: Bourgain's extension theorem and Kislyakov's proof; Corollary 6.2 = Proposition 7 = Corollaire 1.8; what the method of Kislyakov (1987) gives for elementary tensors
   (stated without proof, not used); Kislyakov's survey for the example; a paragraph on Grothendieck's theorem (Kislyakov 1995, pp. 64-66); the source that was not accessible (Kislyakov 2000).
6. Section 1.6: credit for the scheme and for its first half, and the two differences from Kislyakov (1987).
7. Section 2.2: title, credit for Lemma 1. Section 2.3: credit for the proof of Lemma 2. Section 2.4: Bourgain's Theoreme 1.2 (weights) mentioned.
8. Section 4: paragraph on the scheme at the beginning; new Section 4.6 (one functional: explicit form of the theorem of Bourgain and Kislyakov; domination; entry 3).
9. Section 7: the constant C_r in the example; the order 1/(1-q) in Lemma 1 is sharp (from the audit, item 2 of its Section 3).
10. Provenance: audited, not independently reconstructed; one attempt was stopped by the platform before it gave a result, and it was not repeated (wording of 15:19 UTC).
11. References: Dechamps-Gondim 1985, Kislyakov 1987, 1991, 1995, 2000, Pisier 1992.

The proofs of Theorems 1, 2, 3, of the corollaries, of Lemmas 1, 2, 3, 5 and of Proposition 4 were not changed.
Section 4.6 and the example for the sharpness of Lemma 1 are the largest pieces of new mathematical text; both write out remarks of the audit.
(Corrected on 22 December, 16:16 UTC, after Section 7.7 of AUDIT.md. The following smaller pieces are also new in comparison with the frozen text.)

12. Section 1.5, "A fixed reflexive subspace": the sentences with Bourgain 1985, Proposition 13, and Rosenthal's theorem, and the direct sum argument written out.
13. Before Theorem 3: the corresponding statement for p = 1, with the remark that it would imply cotype 2 and is open.
14. The proof of Corollary 1.3 is written out.
15. First example of the section on obstacles: the condition with ||f_j||.

## Changed places in SHEET-TEXT.md (13:27 UTC -> version after the audit)

1. Section 0: label "audited, not independently reconstructed"; no text for the case of a reconstruction.
2. (a): the two public sentences at the beginning, credit directly after them, idea of the proof with the sentence of the audit and the sources, a paragraph on novelty with the
   source that was not accessible, new last paragraph on the origin and the checks.
3. (b): replacements for three sentences of the sheet (later papers; Kislyakov 1995; most recent source); new items Dechamps-Gondim (1985), Pisier (1992); survey of 1991 as first source
   of the example; Corollary 6.2 of Trans. AMS 286.
4. (d): new YAML lines with the public sentences; new title and keywords.
5. (e): text for the case that the paper is not published.
6. After the first reading by the coordinator (15:18 UTC): in "Novelty" the sentence on Kislyakov's example speaks only about the inequality for elementary tensors (15:19 UTC),
   because the example says nothing about the L^p statement (3); in the last paragraph of (a) the remark on the stopped attempt (15:20 UTC).

## Corrected paper, second form: draft/p047-corrected-2.tex (18 pages), compared with the public file papers/p047-cotype-dual-bidisc-algebra.tex (17 pages)

From Section 7 of AUDIT.md (15:52 UTC):
1. Correction 1 (first example of the section on obstacles): "let 0<delta<1 ... <= C||f_j|| delta^{-1} 1 ...", "(r, C delta^{-1})-dominated". In the public file only f_j = 0 satisfies the printed condition for small delta.
2. Corrections 2-5: a pointer in example (ii) after Definition 2; a sentence on Lemma 3 in 1.6; "for cotype 2 see also [DG85, p. 177]"; "Bourgain gave another proof in [Bo84b, Section 6]; see also [Bo85, Section 2]".
3. Suggestions 3, 4, 5. Suggestions 1 and 2 are optional and were not used.

New, not from the audit (reason and proof: NOTE-BOURGAIN-P9.md):
4. Abstract, one sentence: with an additional factor C_kappa n^kappa the first inequality follows from an inequality of Bourgain (1985).
5. After Corollary 1.1: the same with the reference [Bo85, Proposition 9].
6. Section 1.5: new paragraph "Product densities" with a short proof and the comparison with Theorem 2.

No theorem, corollary, lemma or proof was changed. The first form (17 pages, only items 1-3) is draft/p047-corrected.tex.

## Version with the section on strips: draft/p047-v2.tex (26 pages) = second corrected form plus

1. New Section 7 "Where the logarithm comes from, and strips"; the section "Where the method stops" is now Section 8.
2. One sentence in the abstract, one in 1.4, two in 1.5 (comparison with Proposition 9; "We did not find ... in these sources either"), one in Section 8, two in the Provenance.

Section 7 compared with CONSTRUCTOR-2.md:
- Contains Definition 3, Theorem 4, Corollary 4.1, Lemmas 6 and 7 with complete proofs. Proposition 6 is Proposition 8 in the paper. Theorem 5 and Sections 6.3, 6.4 are omitted (length).
- Notation: P_delta -> script P_delta, R -> script R_delta, sigma -> gamma, "regular" kappa -> "slowly varying" phi, U -> u^sharp, |s|_* -> d(x,t), kappa -> chi and T -> script T and F' -> F^chi in Lemma 7,
  V_N -> script V_N, S -> Gamma, C_3 -> 1/theta with 0<theta<=1, theta_j -> t_j, C_2 -> C_9, k^{(delta)} -> k_delta, c_1 -> c_3.
- The strip has measure at most delta/2, so the pointwise condition gives (7.3) with K itself. ||F_j||_1 <= K||f_j|| follows directly from the Cauchy-Schwarz inequality.
- i_0 <= C(1+log K+log(1/theta)). N is an integer in Proposition 8. The remark on finite rank is precise: k_0 = ceil(2 delta^{-1} log(1/delta)), change at most delta in the supremum norm.
- Small steps are written out: M > 0, truncation of F_j, the estimates of ||chi||_1, "for x != t" at the kernel of (1-P_delta)R_-.

## Final form of version 2: draft/p047-v2-final.tex (27 pages) = draft/p047-v2.tex plus

1. D1-D5, D6 (a)-(d), D7 of Section 9 of AUDIT-CONSTRUCTOR-2.md, word for word.
2. Section 7.5: stronger form of Proposition 8 (no outer function Psi avoids the loss), with a complete proof; simpler remark on finite rank.
3. Small changes in the abstract, in 1.5, in the first paragraph of Section 7, and in the Provenance.
Old and new texts: draft/CHANGES-V2-FINAL.md.

## Fallback: draft/p047-corrected-3.tex (18 pages) = installed paper (9083c297...) plus D3 and D6 (a)-(d), word for word. No strips.

## First source of the inequality in NOTE-BOURGAIN-P9.md

Found by the auditor (AUDIT.md, Section 7.8), checked by me in the text of the paper: Bourgain, Trans. Amer. Math. Soc. 286 (1984), Proposition 4.4, pp. 327-328, with proof. Proposition 9 of the paper of 1985 states it again without proof.
The estimate of ||Phi Q alpha||_1 is in the proof of Proposition 5.4 of the paper of 1984. The note itself is not changed, because AUDIT.md quotes its checksum.

## Result of the comparison (AUDIT-CONSTRUCTOR-2.md, Section 13, 17:50 UTC)

- draft/p047-v2-final.tex (584f2c16...) and .pdf (5943ec5f...): VALID, no correction. These two files are in papers/ (file times 18:25 UTC). The fallback draft/p047-corrected-3 was not used.
- SHEET-TEXT-2.md: W2 has the new text that the audit asks for (abs(...) in place of |...|, because the script for the README replaces "|" by "/"). W1 has the same change, as it was entered. W3 is new: the same text in scripts/target_pages.py.
  New sum: fa2fedfac9ba51876353e61d4386db0b425f81e7473060e2c2f5620e61251870. The compared file (2ed0c75b...) is audit/final-1750/SHEET-TEXT-2.md.
- NOTE.md: addendum with two corrections. The text before it is not changed.
