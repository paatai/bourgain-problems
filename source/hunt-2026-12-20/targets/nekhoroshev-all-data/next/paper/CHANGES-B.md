# P151, version B: list of the drafts and of the changes

Main variant: two theorems (`p151-version-B-draft*`). Variant without Section 6: `p151-version-B-one-draft*`. The variants differ only by the switch (Theorem 2, Corollary 3, Section 6 and the sentences on them).

**Draft (18:35 UTC, 22 December 2026).** This is the text that the readers have.

**Draft 2 (18:45 UTC).** Mathematics, statements and numbering are unchanged. Changed only:
1. Section 7, "Rates": one new sentence, "A second proof, which was not audited (see the section "Provenance"), gives the smaller exponent (280 sigma - 6)/(sigma - 3)."
2. Section 7, "All data in a ball, and single solutions": one new sentence on the preprint [Che26], "The preprint [Che26] announces that it is false." (on Bourgain's conjecture for single solutions on T^2; read in the abstract and on the first pages of arXiv:2612.24938v2).
3. Provenance, "Audits": two sentences reworded; the place marked "[To be completed: check of the printed text of Section 6.]" stays open until the verdict of the reader.
4. Provenance, "Independent proofs": rewritten after the two new reconstructions (all q, and Theorem 2).

**Installed version (19:53 UTC): `papers/p151-growth-sobolev-norms-nls-circle.tex` and `.pdf`, 31 pages.** sha256 of the tex file `c6a8252c3eef4ecf45fc86e66b6d8dc03c41473dad97b7d803fbd8d3387ea050`, of the pdf file `e30a74c08302ccd171aab4099a2aea1d4edbd2e41c63a115438848c478f7bc86`. The variant without Section 6 (20 pages) in the same state is `p151-version-B-one-draft-3.*`.

Statements, proofs and numbering are the same as in draft 2. A plain `diff` against `p151-version-B-draft-2.tex` shows these places and no others. "R" is the report `AUDIT-PAPER-P151.md`, Section 15; "S" is `AUDIT-GROWTH-2-TIME.md`, Section B7.

| line in draft 2 | line now | change | reason |
| --- | --- | --- | --- |
| 58 | 58 | abstract: "in norms of small positive order (Carles and Gassot)" | R, B2 |
| 171 | 171 | Section 1.2: one new sentence on the half-wave equation, with [Che26b], "not refereed" and "we did not check" | R, B4 |
| 765 | 765 | introduction of Section 6: "to the solution itself, after a normal form transformation" | S, 4 |
| 1141 | 1141 | Section 7: "is between 2.8 and 3 times the right-hand side" | R, B5 |
| 1147 | 1147 | Section 7, "Rates": "A second proof, found by another AI agent and checked by one of the auditors but not printed here (see the section "Provenance"), gives the smaller exponent ..." | S, 5, with the words of the coordinator |
| 1149 | 1149 | Section 7: [Che26] "is not refereed and we did not check" it; name of the equation | S, 3 |
| 1157 | 1157 | Section 7: "is stronger than part (i), since it covers all sigma > 1" | R, B1 |
| 1162-1164 | 1162-1165 | Provenance, "Audits": the text of the report, word for word; no open place is left | R, B3 with S, 1 and 2 |
| 1168 | 1169-1170 | Provenance, "Independent proofs": the last two sentences | S, 6 |
| 1174 | 1176 | Provenance, "Sources": [Che26b] is added | R, B4, see below |
| - | 1201-1202 | reference [Che26b] | R, B4 |

One deviation from the report: B4 proposes "For [HPTV15], [Kuk97] and [Che26b] we read only the abstract". The text says "for [Che26] and [Che26b] only the abstract and the first pages", because the introduction with Theorem 1.1 of arXiv:2609.24930v2 was read as well.
