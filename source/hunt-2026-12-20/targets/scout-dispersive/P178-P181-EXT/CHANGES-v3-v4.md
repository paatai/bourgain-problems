# Paper 2: changes from v3 to v4 (final version), 22 December 2026

v3: `/home/ubuntu/work/build/p181ext/versions/v3.tex`, sha256 f96714eba66bf5887ea7d23875ca803d7da8558561d069b453c146b17ea36873 (26 pages, 1069 lines).
v4: `/home/ubuntu/work/build/p181ext/versions/v4.tex`, sha256 a242d83e5585fe9ceb1139046f406b261e3c73b17f24df39c37f3bbe0e7079f4 (26 pages, 1069 lines).
v4, compiled: `versions/v4.pdf`, sha256 592dfc9a0827d1434bc8bd0ac9f543cf6359d1d748584ac830514f1b7545f863. No warnings.
Line numbers are the same in both files. Everything that is not listed is identical (checked with `diff`: only l. 31, 32, 134 and 981 differ).

No theorem, no lemma, no proof, no formula and no number of a statement was changed.

| Line | Place | Change | Origin |
|---|---|---|---|
| 31 | comment in the source | "The place in brackets is still open." is deleted. | - |
| 32 | Provenance | The placeholder is replaced by the five sentences below. | text of the coordinator; every sentence confirmed by auditors B and C |
| 134 | Section 1.3, "Novelty" | Credits. [BBH94] is quoted after [Bre94, LR96, Mir94] (before: [Bre94, Mir94]). New: [Mod89] is quoted after S. Villegas (arXiv:2003.04400, Theorem 2.2). [Mod89] is deleted from the list of papers of which only the abstract or the first page was seen. | required by B (AUDIT-EXT-B.md, Section 15) and by C (AUDIT-PAPER2-C.md, Part I) |
| 981 | Section 9.4, last sentence | "For N >= 3 we do not know whether this is true" + "for every g". (For some g it is true.) | proposed by C, accepted by the coordinator |

New text in l. 32: "The second version of this paper was read completely by two AI referees who were asked to find errors; one of them had also read the first text. They found no error in the proofs. They corrected two statements in Section 9, one of which was also in the introduction, and proposed changes of the wording and of the credits. Lemma 6.4 for N != 3 was proposed by one of them and checked by the other. Both then compared the third version with the second one."

[Mod89] was not added to the second list in l. 134: the original was not accessible, and I have no record that I saw its abstract or first page.

## Checks of v4

- Built from the parts (three runs of pdflatex); a second build of the frozen file in an empty directory gives the same text. No warnings, no overfull boxes, no undefined references.
- No internal name, no TODO, no @@ and no placeholder in the `.tex` file or in the text of the PDF. Title, author line, date and abstract are as in v3.
- The text of the PDF was compared with v3 page by page. It differs on pages 4, 24 and 25 (the changes above) and on page 26 (two entries of the bibliography moved there from page 25).
- The auditors saw the changes as text, not the frozen file v4. Auditor C compiled v3 with the changes in l. 32, 134 and 981 (26 pages, no warnings).
