# PAPER-NOTES: notes on the paper `papers/p003-schauder-bases-radon-nikodym-property.tex`

22 December 2026. Written by the writer of the paper (AI). Real scalars, if nothing else is said.

Title: "The Radon-Nikodym property is determined by subspaces with a Schauder basis".
Theorem 1 of the paper = Theorem C of `CONSTRUCTOR-C.md` (version 2, sha256 679edeff...). Theorem 2 of the paper = Theorem B of `CONSTRUCTOR.md` (sha256 a67894e6...).

**Versions.**

| time (UTC) | .tex | .pdf | remark |
|---|---|---|---|
| 12:46 | e60ef880... | b483bc2e... | first complete version; frozen for the auditors as `audit-C/paper-frozen-1246.tex` |
| 13:00 | ce6f67ea... | 52717e8b... | new paragraph in Section 1.5 on bounded dyadic trees, two more references |
| 13:20 | a179e927... | 439fda3a... | fixes B1-B7 of `AUDIT-C.md`, Section 9.7 |
| 13:30 | 8483a259... | 7a7e3641... | three more references: [Na92], [Pe71], [JRZ71]; page break before Proposition 7 |
| 13:35 | a9c05431... | 199ab478... | fix B9 of `AUDIT-C.md`; two more references: [GU90], [Sc87] |
| 13:50 | 9bd32125... | 847903c9... | Theorem 1 for real or complex spaces; P1-P12 of `AUDIT-C2.md`, Section 7.7; new Provenance with one marked sentence; two more references: [Ja93], [Sc87b] |
| 13:57 | c783e1a3... | 7e7ff9cf... | one more sentence in the Provenance (Section 11 below) |
| 15:06 | 79be2b4c... | 5210366e... | one new paragraph at the end of Section 1.5, on another proof (Section 12 below); nothing else is changed |
| 15:23 | 9d15ef1e... | f267a9bc... | both hints and the state A2, B3 in the marked sentence; the paragraph on other proofs covers both; citation of [Sc87b] (Section 12 below) |
| 17:06 | e6f5773c... | a2f41eb5... | second audit of Theorem 2, formal proof, blind proof of Theorem 2 without a hint, Remark 20 (Section 13 below) |
| 18:24 | b8c399dd... | fd46f882... | four lines: the known facts in the requests for Theorem 2, and the version for sets of the theorem of Ghoussoub and Maurey (Section 14 below) |
| 19:01 | 33e7b22d... | f47ebbd4... | installed by the coordinator: pointer to the note on the CCP; what the requests for Theorem 1 contained (Section 15 below) |
| 20:11 | 300d59f1... | f235ec65... | formal proof of Theorem 1 for real scalars (Section 16 below) |
| 20:50 | e63f5973... | 0715dfcb... | **the version in `papers/`**, made by the coordinator: the last blind attempt has only special cases (Section 17 below) |

The versions of 17:06, 18:24, 19:01, 20:11 and 20:50 UTC have 24 pages, the version of 15:23 UTC has 23, the five versions before it have 22, the others 21.

**State of the audits.** The second auditor compared the versions of 13:50 and 13:57 UTC with the frozen version and checked every changed line. He also read the version of 13:57 UTC once completely, Sections 1-7 with all proofs (`AUDIT-C2.md`, Section 7.8, state of 14:07 UTC, sha256 a8a77b54...). Result: Theorem 1 VALID for real and for complex spaces, Theorem 2 VALID for real spaces; P1-P12 are all done. He has two new small points. P13, the citation of [Sc87b]: the paper has now his form, "Introduction and Theorem 2.1". The label of the sheet after the blind reconstructions, "verified for real scalars": entered in `SHEET-TEXT.md`.

**Changes from 13:35 UTC to 13:50 UTC: Section 10, 25 places.** In Sections 2-7 of the paper there are five changes (numbers 15-19 of Section 10). They are wording, one credit and one page break. No formula, no statement of a lemma or proposition and no argument is changed. Sections 5, 6 and 7 are still identical with the frozen version, byte by byte.

**Changes up to 13:35 UTC: Section 9.** It is the complete list from the frozen version to the version of 13:35 UTC. The auditor of `AUDIT-C.md` compared the version of 13:30 UTC with the frozen version (his Section 9.9). After that only these places changed: number 9 (the exposition [Sc87] is named), number 10 (last sentence), number 12 (credits in Section 3.4) and the references 20 and 23. In the version of 13:35 UTC Sections 2, 5, 6 and 7 are identical with the frozen version, byte by byte. Section 3 has a page break before Proposition 7 and new credits in the first paragraph of Section 3.4 (B9); the rest is identical. Section 4 has two new sentences (B5 in Section 4.2, B6 in Section 4.4(b)). No statement and no argument is changed.

**Result of my own line-by-line check: I found no gap in Theorem 1 and no gap in Theorem 2.** The changes below are simplifications. None of them repairs an error of the sources.

## 1. Where is what?

| Paper | Source |
|---|---|
| (2.1)-(2.4), Lemma 3, Lemma 4 | C: Lemmas 6, 8, 10(c),(d) |
| Lemma 5 (telescoping) | C: Lemma 9; Theorem B: Lemma 5 |
| (2.8), Lemma 6, Lemma 11 | C: Lemma 7, Section 5.1 |
| Section 2.4, Section 3.3 (spaces that fail the PCP) | CHANGES-C, Section 3 (Proposition D) |
| Lemma 8, Lemma 9 (a), (b), (c), Lemma 10 | C: Lemmas 1, 2, 3, 4, 5 |
| Section 3.5, Proposition 7 | C: Section 2 (proposal: CHANGES-C, Section 5) |
| Section 4.1 | C: Section 3 |
| Section 4.2 (all averages converge) | C: Section 4 (Case 1) |
| Section 4.3 (some averages diverge) | C: Section 5 (Case 2) |
| Section 4.4 (complex scalars) | CHANGES-C, Section 4 |
| Lemma 13, Proposition 14 | Theorem B: Sections 5.1-5.3, Lemma 6 |
| Lemmas 15, 16, 17, Proposition 18 | Theorem B: Section 5.4, Lemmas 7, 8, 9; `AUDIT-B.md`, Section 4 |
| Section 7, Remark 19 | Theorem B: Section 5.5 and the Remark after it |

## 2. Theorem 1: differences from `CONSTRUCTOR-C.md`

These are the points in which the paper differs from the text that the auditors of Theorem C got first. All are in Sections 2-4 of the paper. `AUDIT-C.md`, Part B, covers the text of the paper itself.

1. **No use of Theorem 2.** The source uses Theorem B for spaces that fail the CPCP. The paper treats all spaces that fail the PCP directly (Section 3.3), as in CHANGES-C, Section 3. So Theorem 1 does not depend on Theorem 2, and an error in Sections 5-7 would not touch Theorem 1. The other case is "X has the PCP". Only the CPCP is used there, and only in Lemma 9(b).
2. **Separation of the limits, (4.6).** The source uses the convex sets of its (2.9) and points x_s. The paper uses only that the two groups of children are separated at the node itself (T1) and the monotonicity (T3). This is the argument (4.2') of CHANGES-C. It gives delta/2.
3. **Telescoping lemma with the constant 14 instead of 28.** The paper assumes that U_1, ..., U_q, Z together are 2-monotone, and it normalizes the vectors by ||h|| <= eta (source: <= 3 eta). Then the parts are 2 + 6 + 6 = 14. The basis constant becomes 2 + 4*14 = 58 instead of 114. In the case that all averages converge it is 6, as in the source.
4. **One proposition on the tree (Proposition 7).** Everything that Section 4 needs is in (T1)-(T4). The construction (Section 3) and the probabilistic part (Section 4) can be checked separately.
5. **Smaller cells.** In a step the paper makes only the cell of the treated node small for the oscillation of the functionals (item (2)), not all pending cells. This is enough, because only x_c - x_s for children c of this node is corrected.
6. **The two groups of children may have different numbers of elements and different weights.** This is needed in Section 3.3. In Section 3.5 they are equal.
7. **Other letters.** kappa is the number of Lemma 8 or Section 2.4, delta = kappa/8 is the separation in (T1); the sum of all eps_m is at most kappa/16.

Constants to check: (T1) kappa/2 - 2 eps_m and kappa/4 - 2 eps_m are at least kappa/8. (4.3) 4*2^{-(n-|u|)}. Lemma 11: 8C*2^{-(n-|u|)(1-1/p)}. Section 4.3: the sum of 2 eta_l + rho_l is at most 16 + 1 = 17, and ||M_n|| <= 21.

## 3. Theorem 2: differences from `CONSTRUCTOR.md`, Section 5

1. The audited version has the telescoping constant 22 and the basis constant 90. The paper has 14 and 58, because it uses the same telescoping lemma as Theorem 1. For this the admissible systems are 3/2-monotone, and the set Gamma' norms U_1 + ... + U_q up to the factor 4/3; 3/2 * 4/3 = 2.
2. Section 6 is written with negligible sets, as `AUDIT-B.md`, Section 4, recommends.
3. Case 1 of the proof of Proposition 14 uses r = min(eps, kappa)/4 (source: min(e, d)/2). Then r < kappa/2 holds, as the definition of (II) requires.
4. The translation x_0 = 0 is used, so that the first node has z = 0.
5. Kaplansky's theorem is not needed; Lemma 13(a) (compactness) is enough. The sentences "b > c for all states in T passes to [T]_N" and "w <= 1" of the source are not needed.

## 4. The nine fixes of `AUDIT-B.md`, Section 9

| Fix | Where in the paper |
|---|---|
| 1 scope | after Theorem 2; Section 1.6 |
| 2 credits, sources not read | Section 1.4, "Bases" and "Sources" |
| 3 "real" | abstract; Theorem 2; Section 1.3 (last paragraph); Section 1.6; Proposition 7. Theorem 1 is now for real or complex spaces |
| 4 existence of [T]_N, ranks, order of eps and (Gamma, k) | Sections 6.2 and 7.1, (7.2), Table 2 |
| 5 source for (F7), credit for null families | Step C in Section 5.4; Section 5.1 |
| 6 ranges, the space {0} | Sections 2.1, 5.3, 5.4 |
| 7 source for "the converse is false" (CCP and CPCP) | Section 1.4, first item |
| 8 the telescoping lemma needs l_1 | Section 1.5; Case 2 in Section 5.5 |
| 9 Theorem IV.6 of Ghoussoub-Maurey only as quoted; Banach lattices | Sections 1.4 and 1.6; Remark 19 gives a proof |

None of the sentences that `AUDIT-B.md`, Section 10, rejects is in the paper.

## 5. Additions that are not in the sources

- Section 1.4, item on Banach lattices: for them the answer to the question follows from known results. This is remark 1 in `AUDIT-B.md`, Section 11. The theorem of Ghoussoub and Maurey (Lecture Notes in Math. 1166, 1985) is quoted from Argyros and Petrakis (1991), p. 20, Remark 4.
- Table 2 (order of the choices for Theorem 2).
- Section 1.5, paragraph after the list of ideas for Theorem 1, on bounded dyadic trees. The limits in the case "all averages converge" form such a tree.
  - Bourgain, *A nondentable set without the tree property*, Studia Math. 68 (1980), 131-139, Proposition 3(2): a separable space that fails the RNP has a bounded dyadic tree if c_0 is not isomorphic to a quotient of it. The text is in `refs/`; I read the introduction and Proposition 3 with its proof. Type p > 1 passes to quotients, and c_0 has no type p > 1. So the existence of a tree in separable spaces of type p > 1 is **not** new. What Section 4.2 adds is that the tree lies in a subspace with a basis.
  - Bourgain and Rosenthal, Israel J. Math. 37 (1980), 54-75: a subspace of L_1 that fails the RNP and has no bounded dyadic tree. I read only the abstract, and Bourgain's seminar talk of 1978-79 (Séminaire d'analyse fonctionnelle, exposé 29), which states the theorem. So the case "some averages diverge" cannot be avoided.
  - I found no source for the random choice of a dyadic subtree. The reference list of the Bourgain-Rosenthal paper (zbMATH) has no work on type or B-convexity. The paper says "as far as we know".

## 6. What is audited and what is not

- **Theorem 1** (Sections 1.2, 2, 3, 4): two hostile audits by two AI workers who did not exchange messages. `AUDIT-C.md`, Part B: valid with minor fixes. `AUDIT-C2.md`, Section 7: valid. Both read the printed form (the frozen version) and compared later versions with it: the first one the version of 13:30 UTC, the second one the versions of 13:35 and 13:50 UTC. No error, no gap.
- **Section 4.4** (complex scalars): both audits checked the list (a)-(c) item by item. `AUDIT-C.md`, Section 9.6: right; Lemma 9(c) was missing in the list and is added. `AUDIT-C2.md`, Section 7.3: right and complete. So Theorem 1 is now stated for real or complex spaces. A written-out complex proof does not exist. The Provenance says this.
- **Theorem 2** (Sections 2, 5, 6, 7): two audits, by the same two workers. The author of `AUDIT-B.md` and `AUDIT-C2.md` read first the older form in `CONSTRUCTOR.md` (constant 90) and then the printed form. The author of `AUDIT-C.md` read the printed form (`AUDIT-D.md`, final, 16:40 UTC); he knew that the first audit had been positive, but not its details. Both: valid, no error, no gap. **There were two auditors for the whole paper, not three.** The Provenance says this.
- **Formal proofs** in Lean 4 with Mathlib, by the author of `AUDIT-D.md`: Theorem 2 (Section 7 there, and Section 13.5 below) and, since the evening of 22 December, Theorem 1 for real scalars (Section 16 below). No unproved hypothesis, only the three standard axioms. Theorem 1 for complex scalars is not formalized. Another AI worker, who had no part in the proofs, compared the formal statements with the paper: `audit-C2/LEAN-STATEMENTS.md`.
- **Blind reconstructions** (real scalars): three complete proofs. `BLIND-C.md`: Theorem 1 for spaces that have the CPCP, without a hint. `BLIND-B.md`: Theorem 2, without a hint. `BLIND-B2.md`: Theorem 2, with a hint. The first two together give Theorem 1 for all real spaces, without the constant 58. A fourth attempt, `BLIND-C2.md` (Theorem 1 for spaces that have the CPCP, with a hint), has proofs only for special cases (Section 17). The author of `AUDIT-D.md` read all three line by line: no error, no gap. See Section 8. The requests for `BLIND-B.md` and `BLIND-B2.md` also had a list of known facts and a remark on the difficulty. The request for `BLIND-C.md` also had a paragraph on Bourgain's theorem and on tools for its proof, and it named two special cases (Section 15.2). The paper says both since the version of 19:01 UTC.
- **What no auditor had seen** before `AUDIT-D.md` in the version of 15:23 UTC: the last paragraph of Section 1.5, the marked line in the Provenance, and the new citation of [Sc87b]. At that time the two proofs in this paragraph were not audited; the author of `AUDIT-D.md` has now read them. Sections 2-7 are the same as in the version of 13:57 UTC, byte by byte.
- **The changes after the audits**: the second auditor checked all 25 changes in Section 10, also the numbers 15-19, and the statement of Theorem 1 for complex spaces. All are right. The first auditor has not seen them. The second auditor has also seen the sentence of Section 11 (Provenance).
- **The auditor of Theorem 2 and Section 6.1.** The notion "negligible at (x, eps)" and the form of Section 6.1 follow a proposal of this auditor (`AUDIT-B.md`, Section 4, "small sets"). I took it over when I wrote the paper. He had no part in finding the proof, but for this section he is not a completely fresh reader. The paper says so now. The author of `AUDIT-D.md` is a fresh reader of Section 6, and the formal proof contains this section. `BLIND-B2.md` and `BLIND-B.md` prove Theorem 2 without Section 6.1.
- Better constants: the best constant in Lemma 5 is 11, not 14 (`AUDIT-C.md`, Section 6.1; confirmed in `AUDIT-C2.md`, Section 10.2). Then 58 could be 46. The paper does not use this. Both audits refer to the statements with 14 and 58, and Remark 12 says that we did not try to find good constants.

## 7. Sources

Places that I read myself for the fixes B1-B4:

- Diestel and Uhl, Rocky Mountain J. Math. 6 (1976), 1-46: Problem 2, in a text version of the article (`refs/diestel_uhl1976_rmjm_text.txt`). I could not open the scan. So the paper cites the number of the problem and no page.
- Diestel and Uhl, *Vector Measures* (1977), in a text version of the book: the question is on p. 87, in the Notes and Remarks to Chapter III. Also Theorem III.1.5 (R1), Corollary V.2.4 and Theorem V.2.8 (R2, the direction that is used), Theorem V.3.7 (R3).
- Diestel, Séminaire Choquet 17 (1977/78), exp. 23, p. 23-04, in the scan (`refs/diestel1978_choquet.pdf`): (Q2) and the report on dual spaces. "Neither of these results is yet published and neither is easy." I searched for a published proof of the result on dual spaces and found none. López-Pérez and Soler Arias 2013 has a related result for the weak-star PCP, but it does not contain the result on the RNP, and it does not mention Bourgain's result on dual spaces.
- Bourgain, Studia Math. 67 (1980): p. 135 (R2 as an equivalence), p. 136 (Problem 1 and the sentence after it), pp. 147-148 (his references [6] and [7] are the two works of Diestel and Uhl; the paper was received on May 13, 1977). He does not say from whom the question is.

For the fix B9:

- M. Girardi and J. J. Uhl, Bull. Austral. Math. Soc. 41 (1990), 411-415, read in `refs/girardi_uhl1990_bams41.pdf`. P. 411: "the usual approach [3]", where [3] is the memoir [GGMS87], "considers subsets of the form" T(F_A). These are exactly the sets C(A) of the paper. P. 412, Lemma: if S is a slice of the set of averages of T over subsets of A, then there is a smaller set B such that all averages over subsets of B are in S. This is (3.8).
- Diestel and Uhl, *Vector Measures*, p. 135, Lemma V.3.6, read in the text version: a measure has a density if every set of positive measure contains, for every eps, a subset B of positive measure on which the averages have diameter < eps. Lemma 8 is the contraposition, with C(A) in place of the averages, and with one set B below which all diameters are large.

More credits (not asked for in B1-B9):

- Q. Na, *Schauder basis determining properties*, Acta Math. Sci. 12 (1992), 89-97. The auditor found this paper at 13:20 UTC. I read it only in the machine text `refs/na1992_text.txt`, because the server of the journal did not answer. Section 4, Problem 5: "Is the Radon-Nikodym property an SBDP?", where SBDP means that a property is determined by the subspaces with a Schauder basis. So this is one more paper that calls the question open. Theorem 3.14: the Asplund property is an SBDP. "In other words", the author adds, the RNP is an SBDP in a dual space. But his proof gives another statement: X* has the RNP if E* has the RNP for every subspace E of X with a basis. This E* is a quotient of X*, not a subspace. So it does not replace the missing proof of Bourgain's result on dual spaces, and the paper says "a related but different statement".
- A. Pełczyński, Studia Math. 40 (1971), 239-243, Theorem 1, read in the scan (`refs/pelczynski1971_sm40119.pdf`): a separable space has the bounded approximation property if and only if it is a complemented subspace of a space with a basis. By his note "Added in proof", Johnson, Rosenthal and Zippin (Israel J. Math. 9, 1971) found essentially the same result independently. I did not see their paper.

For P4-P12 of `AUDIT-C2.md` (version of 13:50 UTC):

- W. Schachermayer, Trans. Amer. Math. Soc. 303 (1987), 673-687, in a text version (the server of the publisher refused the pdf). P. 673: "the assertion that (KMP) and (CPCP) imply (RNP) (which is an immediate consequence of our theorem)". This is in the introduction, and the paper cites it so (P13 of the second auditor). In the text version this passage is followed directly by the footnotes of the first page ("Received by the editors", copyright line) and by the page number 673, and only then the text goes on. I have not seen an image of the page. Theorem 2.1 is the statement for strongly regular sets.
- H. P. Rosenthal, Adv. Math. 70 (1988), 1-58, in a text version. Theorem 1: "Suppose X fails the RNP but satisfies the CPCP. Then there exists a subspace Y of X so that Y has an FDD but fails the KMP." So P9 with an FDD in place of a basis is Rosenthal's theorem. The paper says so in Section 1.6.
- R. C. James, Rocky Mountain J. Math. 23 (1993), 911-937, in a text version. P. 911: "A Banach space has KMP if it has RNP". Theorem 1.2, p. 914: if X has an unconditionally basic skipped-blocking FDD, then each of RNP, KMP, PCP, CPCP is equivalent to X having no subspace isomorphic to c_0. He calls the theorem "almost known". The paper uses only the case of an unconditional FDD, which is a special case.
- Na 1992, Corollary 3.15: "The Krein-Milman property is a Schauder basis determining property in a dual space". Like Theorem 3.14, the proof gives a statement on X* and on E* for the subspaces E of X. The paper states it in this form. (The second auditor corrected his P4 in the same way.)
- [AP91]: Crossref (22 February 1991) and zbMATH (Zbl 0737.47028) have the year 1991. The pages are 5-23 in zbMATH and 5-24 in Crossref; the paper has 5-23.
- W. Schachermayer, Lecture Notes in Math. 1267 (1987), 96-112: only the abstract.
- Not confirmed, so not cited: A. J. Guirao, V. Montesinos, V. Zizler, *Open Problems in the Geometry and Analysis of Banach Spaces* (2016). A search engine says that the question is in Section 4.9 (p. 86). I could not open this page.

**Literature search of 22 December 2026, 13:41-13:53 UTC.** No work was found that answers the question.

- Hexagon (hexagonmath.org), with the script of the second auditor: 391 entries in functional analysis or with MSC 46B, the same entries as in his run of 13:31 UTC.
- arXiv: queries on the RNP together with bases, on "determined by subspaces", on "Schauder basis determining"; all abstracts since 2025 with these key words.
- zbMATH: "Radon-Nikodym property" with "Schauder basis"; "point of continuity property" with "basis"; "Krein-Milman property" with "basis". Two hits have hidden titles; by their DOI they are F. J. García-Pacheco and B. Zheng, *Geometric properties on non-complete spaces* (2011), and *On norm-attainment in (symmetric) tensor products* (arXiv:2104.06841). Both are on other questions.
- Repeated at 15:11-15:17 UTC, before the version of 15:23 UTC, with the same queries. arXiv and zbMATH gave the same lists. Hexagon has one more entry (2612.06001, on quantum information), which has nothing to do with the question. In both runs two of the zbMATH queries gave the answer "not found". The search should be repeated on the day of publication. If the date changes, change it in Section 1.4 of the paper ("Our last search, on 22 December 2026, ...").

Other sources:

- Only quoted, not read: Bourgain 1979 (course), Ghoussoub-Maurey 1985 and 1988, Johnson-Rosenthal-Zippin 1971, Wessel 1987, and Bourgain's result on dual spaces.
- Only abstract, first pages or review: Bourgain-Rosenthal 1980, López 1999, López-Pérez and Soler Arias 2011 and 2012 (but Theorem 2.4 of the paper of 2012 was read with its proof in the thesis of Soler Arias, Teorema 2.4), Schachermayer's exposition in Lecture Notes in Math. 1267 (1987).
- Not available: Memoirs AMS 378; the manuscript of Ghoussoub, Godefroy and Maurey (1985).
- The paper says this in Section 1.4. No proof uses these works. The proofs use: Diestel-Uhl 1977 (the places above), Pisier 1973, and for Theorem 2 also Rosenthal 1978 / Bourgain-Fremlin-Talagrand 1978.

## 8. The one marked line (gate of the blind reconstructions)

**Closed.** `BLIND-C2.md` ended without a complete proof. So the text for the case A1 is not used, and the comment line is deleted from the paper. The line is now line 846; see Section 17. The rest of this section is the state of 20:12 UTC.

One line of the paper depends on the blind reconstructions. It is in the section "Provenance", in the paragraph "Blind reconstructions", directly after the comment `% GATE (blind reconstruction): ...`. The paper now has the line for **A2 and B1**, with the changes 5(b) and 5(c) of `AUDIT-D.md` and with what the requests contained: for Theorem 2 since the version of 18:24 UTC, for Theorem 1 since the version of 19:01 UTC.

**The four blinds** (real scalars):

| Statement | without a hint | with a hint |
|---|---|---|
| Theorem 1 **for spaces that have the CPCP** | `BLIND-C.md`, complete proof | `BLIND-C2.md`, only special cases (20:34 UTC); the statement is the same as in `BLIND-C.md` |
| Theorem 2 (spaces that fail the CPCP) | `BLIND-B.md`, complete proof (16:24 UTC) | `BLIND-B2.md`, complete proof |

**`BLIND-C.md` alone is not a proof of Theorem 1.** Its statement is: "Let X be a Banach space that has the CPCP and fails the RNP. Then X has a closed infinite-dimensional subspace with a Schauder basis that fails the RNP." Theorem 1 has no hypothesis on the CPCP. The spaces that fail the CPCP are covered by `BLIND-B.md`, without a hint, and by `BLIND-B2.md`, with a hint. So Theorem 1 for real spaces was reconstructed without a hint, but in two halves by two workers. The proofs do not give the constant 58: in `BLIND-C.md` the constant is 2 + 8/c_0, and c_0 depends on X; in `BLIND-B.md` it is 1202.

**The two hints, word for word:**

- Theorem 1 (`BLIND-C2.md`): "Build one large tree with one block of the FDD for each node, where the children of a node come in two separated copies of the same small convex combination, and look at a random dyadic subtree."
- Theorem 2 (`BLIND-B2.md`): "In a convex set the averages of successive far-out moves are again moves, and they are flat; a flat sum h = h^1 + ... + h^q plus a telescoping noise eta(zeta^t - zeta^{t-1}) from a copy of l_1^n is a sum of vectors that form a basic sequence; at points where all such averages become small, use the moves themselves."

How much they give away. The first one names the tree of Proposition 7 and the random subtree of Section 4. The second one names three main ideas of Theorem 2: flat averages of moves, the telescoping sum of Lemma 5, and the use of the moves themselves when the averages are small. It does not say how to get around the missing uniform lower bound (Section 6). The worker found his own way for this.

**What the workers were given besides the statement and the hint.** `BLIND-C.md`: definitions and one paragraph of background (corrected 22 December, 19:15 UTC, after `ccp/AUDIT-CCP.md`, Section 12.2: Bourgain's theorem, the operator T from L_1 to X, the sets C(A), small convex combinations, functionals before points), and the names of two special cases. The request for `BLIND-C2.md` has the same paragraph and the hint. The words are in Section 15.2. `BLIND-B.md` (line 22) and `BLIND-B2.md` (line 21), the same words in both: "Known facts around it that you may use without proof": (1) Bourgain, Studia Math. 67 (1980); (2) Rosenthal's l_1 theorem and the theorem of Bourgain, Fremlin and Talagrand; (3) James' distortion theorem; (4) Pelczynski, and Johnson, Rosenthal and Zippin, on finite-dimensional spaces with a good basis. Then two remarks: decompositions whose summands have good bases give a basis (elementary; the paper does not mention this remark), and where the difficulty is.

The line in the paper at that time (A2 and B1):

```tex
One such worker proved Theorem~\ref{thm:main} for spaces that have the CPCP, without a hint. But the request to this worker quoted Bourgain's theorem \cite{Bo80} and named tools for its proof in this case: an operator $T$ from $L_1$ to $X$, the convex sets $C(A)$ of Section~\ref{subsec:cells}, small convex combinations of such sets, and an order of the choices in which the norming functionals are chosen before the points. Our proof uses these tools, too. The request also said that a decomposition with blocks of growing dimension does not give a basis in general, and it named spaces of type $p>1$ and spaces that contain the spaces $\ell_1^n$ uniformly as examples of special cases. Two others independently proved Theorem~\ref{thm:cpcp}. One of them had no hint. The other one had this hint: ``In a convex set the averages of successive far-out moves are again moves, and they are flat; a flat sum $h=h^1+\dots+h^q$ plus a telescoping noise $\eta(\zeta^t-\zeta^{t-1})$ from a copy of $\ell_1^n$ is a sum of vectors that form a basic sequence; at points where all such averages become small, use the moves themselves.'' The requests to these two workers also listed known facts that may be used: Bourgain's theorem on finite-dimensional decompositions \cite{Bo80}, Rosenthal's $\ell_1$ theorem, the theorem of Bourgain, Fremlin and Talagrand, James' distortion theorem, and the theorem that every finite-dimensional space is well complemented in a finite-dimensional space with a good basis \cite{Pe71,JRZ71}. They also said where the difficulty is: the finite-dimensional spaces in Bourgain's construction may have no good bases. Already the two proofs without a hint together give Theorem~\ref{thm:main} for all real spaces, but not the constant~$58$; see the end of Section~\ref{subsec:ideas}. The three proofs are not printed here. One of the two auditors has read them line by line and found no error and no gap; otherwise only the AI workers who coordinated and wrote this paper have read them. One more attempt, for Theorem~\ref{thm:main} and spaces that have the CPCP, has not led to a complete proof so far. The request to this worker has the same information on Bourgain's theorem and on the tools, and the following hint: ``Build one large tree with one block of the FDD for each node, where the children of a node come in two separated copies of the same small convex combination, and look at a random dyadic subtree.''
```

**If `BLIND-C2.md` gets a proof.** First these checks in the report:

1. The statement. `BLIND-C2.md` has the CPCP as hypothesis, like `BLIND-C.md` (confirmed by the coordinator at 15:52 UTC). So it is not a proof of the whole Theorem 1.
2. The proof is complete, and the hint is the one above. The line below says what else the request contained (Section 15.2). If the worker received more mathematical information later, the line must say so.
3. **If the worker reports an error or a counterexample, or a step that he believes to be wrong, then this is not a question of wording.** Please check it first.
4. The last sentence of the line says that the AI workers who coordinated and wrote the paper have read all four proofs. **So both must read the new proof before the line is used.**

Then replace the marked line by this one (A1 and B1). If somebody has audited the new proof, change the words "three of them":

```tex
Two such workers independently proved Theorem~\ref{thm:main} for spaces that have the CPCP. One of them had no hint. The other one had this hint: ``Build one large tree with one block of the FDD for each node, where the children of a node come in two separated copies of the same small convex combination, and look at a random dyadic subtree.'' The requests to both workers also quoted Bourgain's theorem \cite{Bo80} and named tools for its proof when the space has the CPCP: an operator $T$ from $L_1$ to $X$, the convex sets $C(A)$ of Section~\ref{subsec:cells}, small convex combinations of such sets, and an order of the choices in which the norming functionals are chosen before the points. Our proof uses these tools, too. The requests also said that a decomposition with blocks of growing dimension does not give a basis in general, and they named spaces of type $p>1$ and spaces that contain the spaces $\ell_1^n$ uniformly as examples of special cases. Two others independently proved Theorem~\ref{thm:cpcp}. One of them had no hint. The other one had this hint: ``In a convex set the averages of successive far-out moves are again moves, and they are flat; a flat sum $h=h^1+\dots+h^q$ plus a telescoping noise $\eta(\zeta^t-\zeta^{t-1})$ from a copy of $\ell_1^n$ is a sum of vectors that form a basic sequence; at points where all such averages become small, use the moves themselves.'' The requests to these two workers also listed known facts that may be used: Bourgain's theorem on finite-dimensional decompositions \cite{Bo80}, Rosenthal's $\ell_1$ theorem, the theorem of Bourgain, Fremlin and Talagrand, James' distortion theorem, and the theorem that every finite-dimensional space is well complemented in a finite-dimensional space with a good basis \cite{Pe71,JRZ71}. They also said where the difficulty is: the finite-dimensional spaces in Bourgain's construction may have no good bases. Already two proofs without a hint together give Theorem~\ref{thm:main} for all real spaces, but not the constant~$58$; see the end of Section~\ref{subsec:ideas}. The four proofs are not printed here. One of the two auditors has read three of them line by line and found no error and no gap; otherwise only the AI workers who coordinated and wrote this paper have read them.
```

The words "so far" are true for a worker who is still running and for a worker who ended without a proof. So the paper needs no change if the last worker finds nothing. If he has a proof, the first sentence of the paragraph "Other proofs" at the end of Section 1.5 ("Three AI workers ...") stays true for the three proofs that are described there.

**Building the PDF.** See Section 16.3.

## 9. Changes from the frozen version `audit-C/paper-frozen-1246.tex` to the version of 13:35 UTC

"Line" is the line number in the .tex file. B1-B9 are the fixes of `AUDIT-C.md`, Section 9.7. The list is complete: it was made by a program from the two files.

**1. Abstract.** Frozen line 46, new line 46. Reason: B1.

Old:

```tex
In 1980 Bourgain asked whether a Banach space has the Radon--Nikod\'ym property (RNP) if all its subspaces with a Schauder basis have it.
The version of Bourgain's question for the PCP stays open.
```

New:

```tex
Diestel and Uhl asked in 1976, and Bourgain again in 1980, whether a Banach space has the Radon--Nikod\'ym property (RNP) if all its subspaces with a Schauder basis have it.
The version of the question for the PCP stays open.
```

**2. Section 1.1, first paragraph.** Frozen line 55, new line 55-61. Reason: B1.

Old:

```tex
In 1980 Bourgain proved the following theorem about the Radon--Nikod\'ym property (RNP) \cite[p.~136]{Bo80}. The definitions are recalled in Section~\ref{subsec:def}. In this paper a subspace is always a closed linear subspace.
```

New:

```tex
In 1976 Diestel and Uhl asked the following question about the Radon--Nikod\'ym property (RNP) \cite[Problem~2]{DU76}. The definitions are recalled in Section~\ref{subsec:def}. In this paper a subspace is always a closed linear subspace.

\begin{quote}\small
\textbf{Problem 2.} If every closed subspace of $X$ possessing a Schauder basis possesses the Radon-Nikodym property, then need $X$ also possess it?
\end{quote}

\noindent They repeated the question in their book \cite[p.~87]{DU77}. In 1980 Bourgain proved the following theorem \cite[p.~136]{Bo80}.
```

**3. Section 1.1, after Bourgain's Theorem 2.** Frozen line 61-67, new line 67. Reason: B1.

Old:

```tex
\noindent Then he asks:

\begin{quote}\small
\textbf{Problem 1.} If every subspace of $X$ possessing a Schauder basis possesses the RNP, then need $X$ also possess it?
\end{quote}

\noindent He adds: ``To the best of my knowledge, this problem is still open.'' A space with a finite-dimensional decomposition need not have a basis \cite[Theorem~1.1]{Sz87}. So the theorem does not answer the question.
```

New:

```tex
\noindent Then he states the same question again, as his Problem~1: ``If every subspace of $X$ possessing a Schauder basis possesses the RNP, then need $X$ also possess it? To the best of my knowledge, this problem is still open.'' Both works of Diestel and Uhl are in his list of references. A space with a finite-dimensional decomposition need not have a basis \cite[Theorem~1.1]{Sz87}. So the theorem does not answer the question.
```

**4. Section 1.2, (R2).** Frozen line 77, new line 77. Reason: B4.

Old:

```tex
\item[(R2)] Every uniformly bounded $X$-valued martingale on a probability space converges almost surely \cite[Section~V.2]{DU77}.
```

New:

```tex
\item[(R2)] Every uniformly bounded $X$-valued martingale on a probability space converges almost surely \cite[p.~135]{Bo80}.
We use only that this follows from the RNP; see \cite[Corollary~V.2.4 and Theorem~V.2.8]{DU77}.
```

**5. Section 1.4, "Bases".** Frozen line 106, new line 106. Reason: B2. [Na92] is an addition of the writer (source: Section 7 of these notes).

Old:

```tex
\emph{Bases.} The question is stated as open in \cite[p.~207]{GJ95}, and together with its version for the PCP in \cite[p.~1178]{LM97}, \cite{Lo99} and \cite{LS13}.
```

New:

```tex
\emph{Bases.} The question is stated as open in \cite[p.~23-04]{Di78}, \cite[Section~4]{Na92} and \cite[p.~207]{GJ95}, and together with its version for the PCP in \cite[p.~1178]{LM97}, \cite{Lo99} and \cite{LS13}.
```

**6. Section 1.4, new first item of the list.** Frozen line none, new line 109. Reason: B2. The last sentence, on [Na92], is an addition of the writer.

Old: nothing.

New:

```tex
\item For dual spaces a positive answer is due to Bourgain. Diestel reports \cite[p.~23-04]{Di78}: ``If $X$ is a dual space, then Bourgain has shown $X$ has the RNP provided each subspace of $X$ having Schauder basis has the RNP.'' The proof was not published at that time, and we did not find it in the literature. A related but different statement is \cite[Theorem~3.14]{Na92}: $X^*$ has the RNP if $E^*$ has the RNP for every subspace $E$ of $X$ with a Schauder basis.
```

**7. Section 1.4, item on Banach lattices.** Frozen line 112, new line 113. Reason: B1.

Old:

```tex
\item For Banach lattices a positive answer to Bourgain's question follows from known results.
```

New:

```tex
\item For Banach lattices a positive answer also follows from known results.
```

**8. Section 1.4, "What is new".** Frozen line 116, new line 117. Reason: optional remark in `AUDIT-C.md`, Section 9.7, on Pelczynski and on Johnson, Rosenthal and Zippin.

Old: nothing.

New:

```tex
(after: pcp}, also Proposition~\ref{prop:local} and Section~\ref{sec:uniform}.)
It is an old idea to correct a decomposition by additional finite-dimensional spaces: every space with an FDD is a complemented subspace of a space with a Schauder basis \cite[Theorem~1]{Pe71}, \cite{JRZ71}.
There the space becomes larger.
Here the additional vectors must lie in~$X$.
```

**9. Section 1.4, "Sources".** Frozen line 118, new line 119. Reason: B2 and B9; [BR80] (change 10) and [JRZ71] (change 8) are added to the lists.

Old:

```tex
\emph{Sources.} We know \cite{Bo79,GM85,GM88,We87} only from quotations in other papers.
Of \cite{Lo99,LS11,LS12} we have seen only the abstract, the first pages or a review.
The memoir \cite{GGMS87}, a basic source on these properties, and the manuscript \cite{GGM85} were not available to us.
```

New:

```tex
\emph{Sources.} We know \cite{Bo79,GM85,GM88,JRZ71,We87} only from quotations in other papers, and Bourgain's result on dual spaces only from the report in \cite{Di78}.
Of \cite{BR80,Lo99,LS11,LS12} we have seen only the abstract, the first pages or a review.
The memoir \cite{GGMS87}, a basic source on these properties, the manuscript \cite{GGM85} and the exposition \cite{Sc87} of Bourgain's construction were not available to us.
```

**10. Section 1.5, new paragraph after step (4).** Frozen line none, new line 135. Reason: credit for bounded dyadic trees (own addition, already in the version of 13:00 UTC). The last sentence has the clearer wording of `AUDIT-C.md`, Section 9.9.

Old: nothing.

New:

```tex
\noindent In general the case~(4) cannot be avoided. The limits in~(3) form a \emph{bounded dyadic tree}, that is, a bounded set in which every point is the midpoint of two points of the set whose distance is at least a fixed positive number. Bourgain and Rosenthal \cite{BR80} constructed a subspace of $L_1$ that fails the RNP and contains no bounded dyadic tree. On the other hand, Bourgain \cite[Proposition~3]{Bo80b} proved that a separable space that fails the RNP contains a bounded dyadic tree if no quotient of it is isomorphic to $c_0$. This includes the separable spaces of type $p>1$, because type passes to quotients. For spaces of type $p>1$ only the case~(3) occurs.
```

**11. Section 3.1, before Proposition 7.** Frozen line none, new line 270. Reason: layout only: the statement of Proposition 7 was split between two pages.

Old: nothing.

New:

```tex
\pagebreak
```

**12. Section 3.4, first paragraph.** Frozen line 325, new line 329. Reason: B9: credits for the sets C(A), Lemma 8 and (3.8).

Old:

```tex
He works with slices.
We use the images of densities under an operator.
```

New:

```tex
He works with slices; see also the exposition \cite{Sc87}.
We use the images of the densities on a set under an operator, that is, the sets $C(A)$ of the next lemma.
They are a usual tool \cite{GGMS87}, \cite[p.~411]{GU90}.
The next lemma is a form of \cite[Lemma~V.3.6]{DU77}, and \eqref{eq:push} is a form of the lemma in \cite[p.~412]{GU90}.
```

**13. Section 4.2, first sentences.** Frozen line 527, new line 531. Reason: B5.

Old: nothing.

New:

```tex
For every word $u$ the set on which $(Y_{u,n})_n$ converges is measurable, because every $Y_{u,n}$ has only finitely many values.
```

**14. Section 4.4, item (b).** Frozen line 572, new line 576. Reason: B6.

Old: nothing.

New:

```tex
(after:  to $\re g$ and $\operatorname{Im}g$, with $\eta/2$ instead of $\eta$.)
In the proof of Lemma~\ref{lem:cells}(c) we choose $g\in B_{X^*}$ with $\re g(y_0-x_0)>\kappa/2$ and apply \eqref{eq:push} to $-\re g$ and $\re g$.
```

**15. Provenance, first paragraph.** Frozen line 820, new line 824. Reason: B7.

Old: nothing.

New:

```tex
(after: The proofs were generated by an AI system (Grok Bot using Grok Build).)
No human has checked them.
The paper is unrefereed.
```

**16. Provenance, Theorem 1.** Frozen line 822, new line 826-828. Reason: B7; the gate of the second audit stays open.

Old:

```tex
[GATE: audit of Theorem 1]
```

New:

```tex
\emph{Theorem~\ref{thm:main}.} A separate AI worker read the proof line by line in a hostile audit. The audit covered Sections~\ref{subsec:def}, \ref{sec:prelim}, \ref{sec:tree} and~\ref{sec:random}, including the list of changes for complex scalars in Section~\ref{subsec:complex}, and also an older and longer version of the proof. It found no error and no gap. It asked for corrections of credits, references and wording. These corrections have been made. They did not change the arguments.

[GATE: second audit of Theorem 1]
```

**17. Provenance, Theorem 2.** Frozen line 826, new line 832. Reason: B7; two sentences on the older version of the proof of Theorem 1 are deleted, because the audit now covers the proof in the paper.

Old:

```tex
\noindent The audited version of the proof of Theorem~\ref{thm:main} used Theorem~\ref{thm:cpcp} for the spaces that fail the CPCP.
It had a longer proof of \eqref{eq:separated} and the constant $114$ instead of $58$.
The proof of Theorem~\ref{thm:cpcp} passed a hostile audit by a separate AI worker.
```

New:

```tex
\emph{Theorem~\ref{thm:cpcp}.} The proof passed a hostile audit by a separate AI worker.
```

**18. Provenance, last paragraph.** Frozen line 830, new line none. Reason: B7; the audit covered Section 4.4, and the other two sentences are now in the first paragraph.

Old:

```tex
\noindent Section~\ref{subsec:complex} on complex scalars was not part of the audits. No human has checked the proofs. The paper is unrefereed.
```

New: nothing (deleted).

**19. References.** Frozen line none, new line 846-852. Reason: B3: [Di78], [DU76]. The references [Bo80b], [BR80] belong to the new paragraph in Section 1.5.

Old: nothing.

New:

```tex
\bibitem[Bo80b]{Bo80b} J.~Bourgain, \emph{A nondentable set without the tree property}, Studia Math. \textbf{68} (1980), no.~2, 131--139.

\bibitem[BR80]{BR80} J.~Bourgain and H.~P.~Rosenthal, \emph{Martingales valued in certain subspaces of $L^1$}, Israel J. Math. \textbf{37} (1980), no.~1--2, 54--75.

\bibitem[Di78]{Di78} J.~Diestel, \emph{Some problems arising in connection with the theory of vector measures}, S\'eminaire Choquet, Initiation \`a l'analyse \textbf{17} (1977/78), no.~2, exp.~no.~23, 11~pp.

\bibitem[DU76]{DU76} J.~Diestel and J.~J.~Uhl, Jr., \emph{The Radon--Nikodym theorem for Banach space valued measures}, Rocky Mountain J. Math. \textbf{6} (1976), no.~1, 1--46.
```

**20. References.** Frozen line none, new line 868. Reason: B9.

Old: nothing.

New:

```tex
\bibitem[GU90]{GU90} M.~Girardi and J.~J.~Uhl, Jr., \emph{Slices, RNP, strong regularity, and martingales}, Bull. Austral. Math. Soc. \textbf{41} (1990), no.~3, 411--415.
```

**21. References.** Frozen line none, new line 872. Reason: see "What is new".

Old: nothing.

New:

```tex
\bibitem[JRZ71]{JRZ71} W.~B.~Johnson, H.~P.~Rosenthal and M.~Zippin, \emph{On bases, finite dimensional decompositions and weaker structures in Banach spaces}, Israel J. Math. \textbf{9} (1971), no.~4, 488--506.
```

**22. References.** Frozen line none, new line 888-890. Reason: see "What is new" and "Bases".

Old: nothing.

New:

```tex
\bibitem[Na92]{Na92} Q.~Na, \emph{Schauder basis determining properties}, Acta Math. Sci. (English Ed.) \textbf{12} (1992), no.~1, 89--97.

\bibitem[Pe71]{Pe71} A.~Pe\l czy\'nski, \emph{Any separable Banach space with the bounded approximation property is a complemented subspace of a Banach space with a basis}, Studia Math. \textbf{40} (1971), no.~3, 239--243.
```

**23. References.** Frozen line none, new line 902. Reason: B9.

Old: nothing.

New:

```tex
\bibitem[Sc87]{Sc87} W.~Schachermayer, \emph{On a theorem of J.~Bourgain on finite dimensional decompositions and the Radon--Nikodym property}, Geometrical Aspects of Functional Analysis (1985/86), Lecture Notes in Math., vol.~1267, Springer, Berlin, 1987, 96--112.
```

## 10. Changes from the version of 13:35 UTC to the version of 13:50 UTC

"Line" is the line number in the .tex file. P1-P12 are the points of `AUDIT-C2.md`, Section 7.7; P2, P3 and P8 were done before. The list is complete: it was made by a program from the two files.

**1. Abstract.** 13:35 line 46, new line 46. Reason: "real or complex" (the coordinator's decision after both audits).

Old:

```tex
We give a proof that the answer is yes for real Banach spaces: every real Banach space that fails the RNP has a subspace with a Schauder basis that fails the RNP.
```

New:

```tex
We give a proof that the answer is yes: every real or complex Banach space that fails the RNP has a subspace with a Schauder basis that fails the RNP.
```

**2. Section 1.1, last paragraph.** 13:35 line 69, new line 69. Reason: "real or complex".

Old:

```tex
We give a proof that the answer is yes for real Banach spaces.
```

New:

```tex
We give a proof that the answer is yes, for real and for complex Banach spaces.
```

**3. Section 1.2, first sentences.** 13:35 line 72, new line 72. Reason: "real or complex".

Old:

```tex
Let $X$ be a real Banach space.
```

New:

```tex
Let $X$ be a real or complex Banach space.
If $X$ is complex, then subspaces, linear spans and the coefficients of bases are complex.
```

**4. Section 1.2, (R3).** 13:35 line 78, new line 78. Reason: "real or complex".

Old: nothing.

New:

```tex
(after: $ and $a>0$, of arbitrarily small diameter \cite[Theorem~V.3.7]{DU77}.)
If $X$ is complex, then $x^*$ is replaced by $\re x^*$ here.
```

**5. Section 1.2, "Bases and decompositions".** 13:35 line 87, new line 87. Reason: "real or complex": the coefficients are scalars.

Old:

```tex
\emph{Bases and decompositions.} A finite or infinite sequence $(e_n)$ of nonzero vectors in $X$ is a \emph{basic sequence with constant at most $\beta$} if $\|\sum_{n\le m}a_ne_n\|\le\beta\,\|\sum_{n\le m'}a_ne_n\|$ for all $m\le m'$ and all real numbers $a_n$.
```

New:

```tex
\emph{Bases and decompositions.} A finite or infinite sequence $(e_n)$ of nonzero vectors in $X$ is a \emph{basic sequence with constant at most $\beta$} if $\|\sum_{n\le m}a_ne_n\|\le\beta\,\|\sum_{n\le m'}a_ne_n\|$ for all $m\le m'$ and all scalars $a_n$.
```

**6. Theorem 1.** 13:35 line 92, new line 92. Reason: "real or complex". The proof is in Sections 2-4.3 for real scalars and in Section 4.4 for complex scalars.

Old:

```tex
Let $X$ be a real Banach space.
```

New:

```tex
Let $X$ be a real or complex Banach space.
```

**7. Section 1.3, first paragraph after Theorem 2.** 13:35 line 99, new line 99. Reason: "real or complex".

Old:

```tex
Since the RNP passes to subspaces, Theorem~\ref{thm:main} says that a real Banach space has the RNP if and only if all its subspaces with a Schauder basis have it.
For spaces that fail the CPCP, Theorem~\ref{thm:cpcp} gives more than Theorem~\ref{thm:main}, because the subspace fails the PCP.
```

New:

```tex
Since the RNP passes to subspaces, Theorem~\ref{thm:main} says that a real or complex Banach space has the RNP if and only if all its subspaces with a Schauder basis have it.
For real spaces that fail the CPCP, Theorem~\ref{thm:cpcp} gives more than Theorem~\ref{thm:main}, because the subspace fails the PCP.
```

**8. Section 1.3, second paragraph after Theorem 2.** 13:35 line 101, new line 101. Reason: "real or complex".

Old:

```tex
All Banach spaces are real, except in Section~\ref{subsec:complex}.
```

New:

```tex
In Sections~\ref{sec:prelim}--\ref{sec:proof2} all Banach spaces are real, except in Section~\ref{subsec:complex}.
```

**9. Section 1.4, "Decompositions".** 13:35 line 104, new line 104. Reason: P5.

Old: nothing.

New:

```tex
(after: Hare \cite{Ha90} proved the analogue for the CPCP.)
The more difficult part of Bourgain's proof, the case of spaces with the CPCP, is explained in \cite{Sc87} and \cite{Ro88a}.
```

**10. Section 1.4, "Bases".** 13:35 line 106, new line 106. Reason: P6. The search was repeated today; the result is in Section 7.

Old:

```tex
We found no later work that answers it.
```

New:

```tex
Our last search, on 22 December 2026, found no work that answers it.
```

**11. Section 1.4, item on Banach lattices.** 13:35 line 113, new line 113. Reason: P7 (year of [AP91]) and P11 (unconditional decompositions).

Old:

```tex
A separable Banach lattice that fails the RNP and does not contain $c_0$ also fails the PCP \cite{GM85} (quoted in \cite[p.~20]{AP90}), and then \cite[Proposition~5]{GJ95} applies.
```

New:

```tex
A separable Banach lattice that fails the RNP and does not contain $c_0$ also fails the PCP \cite{GM85} (quoted in \cite[p.~20]{AP91}), and then \cite[Proposition~5]{GJ95} applies.
(after:  the closed sublattice generated by a separable subspace is separable.)
The answer is also positive if $X$ has an FDD for which all expansions $x=\sum_nx_n$ converge unconditionally, because then $X$ fails the RNP only if it contains $c_0$; see \cite[Theorem~1.2]{Ja93}, which treats more general decompositions.
```

**12. Section 1.4, "Sources".** 13:35 line 119, new line 119. Reason: of [Sc87] I have now read the abstract, so it moves to the second list.

Old:

```tex
Of \cite{BR80,Lo99,LS11,LS12} we have seen only the abstract, the first pages or a review.
The memoir \cite{GGMS87}, a basic source on these properties, the manuscript \cite{GGM85} and the exposition \cite{Sc87} of Bourgain's construction were not available to us.
```

New:

```tex
Of \cite{BR80,Lo99,LS11,LS12,Sc87} we have seen only the abstract, the first pages or a review.
The memoir \cite{GGMS87}, a basic source on these properties, and the manuscript \cite{GGM85} were not available to us.
```

**13. Section 1.6, "The PCP".** 13:35 line 140, new line 140. Reason: Theorem 2 is for real spaces only.

Old:

```tex
Let $X$ fail the PCP.
```

New:

```tex
Let $X$ be a real Banach space that fails the PCP.
```

**14. Section 1.6, new last paragraph.** 13:35 line none, new line 146. Reason: P9 and P4.

Old: nothing.

New:

```tex
\emph{The KMP.} A Banach space has the \emph{Krein--Milman property} (KMP) if each of its closed bounded convex subsets is the closed convex hull of its extreme points. The RNP implies the KMP \cite[p.~911]{Ja93}. By a theorem of Schachermayer, the two properties are equivalent for spaces with the CPCP \cite[p.~673 and Theorem~2.1]{Sc87b}. The CPCP passes to subspaces. So, if $X$ has the CPCP and fails the RNP, then the subspace with a Schauder basis in Theorem~\ref{thm:main} fails the KMP. With an FDD in place of a basis this is \cite[Theorem~1]{Ro88a}. Hence, for spaces with the CPCP, the KMP is determined by the subspaces with a Schauder basis. We do not know whether this is true for all Banach spaces. The abstract of \cite{Na92} lists the KMP among the properties that are determined by these subspaces. But the text proves only that $X^*$ has the KMP if $E^*$ has the KMP for every subspace $E$ of $X$ with a Schauder basis \cite[Corollary~3.15]{Na92}.
```

**15. Section 2.1, before (2.1).** 13:35 line 151, new line 153. Reason: P10. **Text of Sections 2-7.** Wording only.

Old:

```tex
Since the unit sphere of $E$ is compact, there is a finite set $\Ga\subset B_{X^*}$ with
```

New:

```tex
Since the unit sphere of $E$ is compact, there is a finite nonempty set $\Ga\subset B_{X^*}$ (if $E=\{0\}$, let $\Ga=\{0\}$) with
```

**16. Section 3.1, before Proposition 7.** 13:35 line 270, new line none. Reason: layout only: the page break from the list in Section 9, number 11, is not needed any more. **Text of Sections 2-7**, but nothing that a reader sees.

Old:

```tex
\pagebreak
```

New: nothing (deleted).

**17. Section 3.4, first paragraph.** 13:35 line 329, new line 330. Reason: P12. **Text of Sections 2-7.** Credit only.

Old:

```tex
They are a usual tool \cite{GGMS87}, \cite[p.~411]{GU90}.
```

New:

```tex
They are a usual tool; see \cite[p.~411]{GU90} and the memoir \cite{GGMS87} quoted there.
```

**18. Section 4.3, last sentence.** 13:35 line 566, new line 567. Reason: "real or complex". **Text of Sections 2-7.** The proof is not changed; the sentence says what is proved at this point.

Old:

```tex
This completes the proof of Theorem~\ref{thm:main}.\qed
```

New:

```tex
This completes the proof of Theorem~\ref{thm:main} for real Banach spaces.\qed
```

**19. Section 4.4, first sentences.** 13:35 line 573, new line 574. Reason: "real or complex". **Text of Sections 2-7.** The list (a)-(c) is not changed.

Old:

```tex
Theorem~\ref{thm:main} also holds for complex Banach spaces, with complex subspaces and complex Schauder bases.
```

New:

```tex
It remains to prove Theorem~\ref{thm:main} for complex Banach spaces.
Here subspaces and Schauder bases are complex.
```

**20. Provenance, first paragraph.** 13:35 line 824, new line 825. Reason: P1.

Old:

```tex
No human has checked them.
The paper is unrefereed.
```

New:

```tex
The paper is unrefereed, and no human has checked the proofs.
```

**21. Provenance, audits.** 13:35 line 826, new line 827. Reason: P1.

Old:

```tex
\emph{Theorem~\ref{thm:main}.} A separate AI worker read the proof line by line in a hostile audit.
The audit covered Sections~\ref{subsec:def}, \ref{sec:prelim}, \ref{sec:tree} and~\ref{sec:random}, including the list of changes for complex scalars in Section~\ref{subsec:complex}, and also an older and longer version of the proof.
It found no error and no gap.
It asked for corrections of credits, references and wording.
```

New:

```tex
\emph{Audits.} In a hostile audit an AI worker who had no part in finding a proof reads it line by line and tries to find an error.
The proof of Theorem~\ref{thm:main} passed two such audits.
The two auditors worked independently of each other, and both checked the proof as it is printed here.
Both also checked the list of changes for complex scalars in Section~\ref{subsec:complex} and found it right.
A complete proof for complex scalars is not written out.
The proof of Theorem~\ref{thm:cpcp} was audited by one of them, first in an older form with other constants and then as it is printed here.
No error and no gap was found in either proof.
The auditors asked for corrections of credits, references and wording, for a sentence on measurability in Section~\ref{subsec:converge}, and for one more entry in the list of Section~\ref{subsec:complex}.
```

**22. Provenance, blind reconstructions.** 13:35 line 828-834, new line 829-831. Reason: P1. The three old placeholders are replaced by one marked sentence (Section 8).

Old:

```tex
[GATE: second audit of Theorem 1]

[GATE: blind reconstruction of Theorem 1]

\emph{Theorem~\ref{thm:cpcp}.} The proof passed a hostile audit by a separate AI worker. The audit found no error and no gap. It asked for corrections of the text: on the scope of the theorem, on credits, and on the definition of the sets $\forced{\cT}{\cN}$. The audited version had a slightly different telescoping lemma and the constant $90$ instead of $58$.

[GATE: blind reconstruction of Theorem 2]
```

New:

```tex
\emph{Blind reconstructions.} In a blind reconstruction an AI worker who has not seen the proof tries to prove the theorem. The reconstructions are for real scalars only.
% GATE (blind reconstruction): only the next line changes when the results are there.
They are not finished.
```

**23. References.** 13:35 line 838, new line 835. Reason: P7.

Old:

```tex
\bibitem[AP90]{AP90} S.~Argyros and M.~Petrakis, \emph{A property of non-strongly regular operators}, Geometry of Banach Spaces (Strobl, 1989), London Math.
Press, Cambridge, 1990, 5--23.
```

New:

```tex
\bibitem[AP91]{AP91} S.~Argyros and M.~Petrakis, \emph{A property of non-strongly regular operators}, Geometry of Banach Spaces (Strobl, 1989), London Math.
Press, Cambridge, 1991, 5--23.
```

**24. References.** 13:35 line none, new line 869. Reason: P11; also for "the RNP implies the KMP".

Old: nothing.

New:

```tex
\bibitem[Ja93]{Ja93} R.~C.~James, \emph{Some interesting Banach spaces}, Rocky Mountain J. Math. \textbf{23} (1993), no.~3, 911--937.
```

**25. References.** 13:35 line none, new line 903. Reason: P9.

Old: nothing.

New:

```tex
\bibitem[Sc87b]{Sc87b} W.~Schachermayer, \emph{The Radon--Nikodym property and the Krein--Milman property are equivalent for strongly regular sets}, Trans. Amer. Math. Soc. \textbf{303} (1987), no.~2, 673--687.
```

## 11. Change from the version of 13:50 UTC to the version of 13:57 UTC

**1. Provenance, paragraph "Audits".** 13:50 line 827, new line 827. Reason: the auditor of Theorem 2 says in his report (`AUDIT-C2.md`, "My own part in the text") that the form of Section 6.1 follows a reformulation which he proposed in `AUDIT-B.md`, Section 4. The reader should know this.

Old: nothing.

New:

```tex
(after:  in an older form with other constants and then as it is printed here.)
The formulation of Section~\ref{subsec:negl} follows a proposal that this auditor made after reading the older form.
```

## 12. Changes from the version of 13:57 UTC to the version of 15:23 UTC

The list is complete; it was made by a program from the two files. The version of 13:57 UTC is the last one that an auditor has read. Sections 2-7 did not change. The version of 15:06 UTC had only an older form of change 1.

**1. Section 1.5, new last paragraph.** 13:57 line none, new line 139. Reason: `BLIND-C.md` and `BLIND-B2.md` are two different proofs. Proposed by the coordinator as an option. The first one also shows that the CPCP is not needed for spaces that do not contain the spaces l_1^n uniformly. It has no number, so the numbers of the lemmas, remarks and formulas do not change.

Old: nothing.

New:

```tex
\emph{Other proofs.} Two AI workers who had not seen our proofs found different ones (see ``Provenance''). The first proof, for Theorem~\ref{thm:main} and real spaces with the CPCP, uses neither random subtrees nor Pisier's theorem. Call cells $A_1,\dots,A_M$ (see Section~\ref{subsec:cells}) \emph{$\rho$-small} if the averages of points $x_i\in C(A_i)$ form a set of diameter at most~$\rho$. If for every $\rho>0$ every cell contains a cell $B$ such that, for some $M$, any $M$ cells in $B$ can be shrunk to $\rho$-small ones, then a binary tree suffices, and the CPCP is not needed. This covers all $X$ that do not contain the spaces $\ell_1^n$ uniformly. Otherwise every node gets two cells: the CPCP gives $\rho$-small families in one of them, the other one makes the block of the node similar to $\ell_1^n$, and the roles alternate from level to level. The second proof, for Theorem~\ref{thm:cpcp}, was found with a hint. It avoids Section~\ref{sec:uniform}: no point of the norm closure $S$ of the constructed set has relatively weakly open neighbourhoods in $S$ of arbitrarily small diameter.
```

**2. Section 1.6, paragraph "The KMP".** 13:57 line 146, new line 148. Reason: fix P13 of `AUDIT-C2.md`: "[Sc87b, Introduction and Theorem 2.1]" in place of the page number.

Old:

```tex
\emph{The KMP.} A Banach space has the \emph{Krein--Milman property} (KMP) if each of its closed bounded convex subsets is the closed convex hull of its extreme points. The RNP implies the KMP \cite[p.~911]{Ja93}. By a theorem of Schachermayer, the two properties are equivalent for spaces with the CPCP \cite[p.~673 and Theorem~2.1]{Sc87b}. The CPCP passes to subspaces. So, if $X$ has the CPCP and fails the RNP, then the subspace with a Schauder basis in Theorem~\ref{thm:main} fails the KMP. With an FDD in place of a basis this is \cite[Theorem~1]{Ro88a}. Hence, for spaces with the CPCP, the KMP is determined by the subspaces with a Schauder basis. We do not know whether this is true for all Banach spaces. The abstract of \cite{Na92} lists the KMP among the properties that are determined by these subspaces. But the text proves only that $X^*$ has the KMP if $E^*$ has the KMP for every subspace $E$ of $X$ with a Schauder basis \cite[Corollary~3.15]{Na92}.
```

New:

```tex
\emph{The KMP.} A Banach space has the \emph{Krein--Milman property} (KMP) if each of its closed bounded convex subsets is the closed convex hull of its extreme points. The RNP implies the KMP \cite[p.~911]{Ja93}. By a theorem of Schachermayer, the two properties are equivalent for spaces with the CPCP \cite[Introduction and Theorem~2.1]{Sc87b}. The CPCP passes to subspaces. So, if $X$ has the CPCP and fails the RNP, then the subspace with a Schauder basis in Theorem~\ref{thm:main} fails the KMP. With an FDD in place of a basis this is \cite[Theorem~1]{Ro88a}. Hence, for spaces with the CPCP, the KMP is determined by the subspaces with a Schauder basis. We do not know whether this is true for all Banach spaces. The abstract of \cite{Na92} lists the KMP among the properties that are determined by these subspaces. But the text proves only that $X^*$ has the KMP if $E^*$ has the KMP for every subspace $E$ of $X$ with a Schauder basis \cite[Corollary~3.15]{Na92}.
```

**3. Provenance, paragraph "Blind reconstructions", the marked line.** 13:57 line 831, new line 833. Reason: state A2, B3, with both hints word for word (Section 8).

Old:

```tex
They are not finished.
```

New:

```tex
One such worker proved Theorem~\ref{thm:main} for spaces that have the CPCP, without a hint. Another one proved Theorem~\ref{thm:cpcp} with this hint: ``In a convex set the averages of successive far-out moves are again moves, and they are flat; a flat sum $h=h^1+\dots+h^q$ plus a telescoping noise $\eta(\zeta^t-\zeta^{t-1})$ from a copy of $\ell_1^n$ is a sum of vectors that form a basic sequence; at points where all such averages become small, use the moves themselves.'' Together these proofs give Theorem~\ref{thm:main} for all real spaces, but not the constant~$58$; see the end of Section~\ref{subsec:ideas}. They are not printed here, and they were not audited; only the AI workers who coordinated and wrote this paper have read them. Two more attempts have not led to a proof so far: one for Theorem~\ref{thm:cpcp} without a hint, and one for Theorem~\ref{thm:main} with this hint: ``Build one large tree with one block of the FDD for each node, where the children of a node come in two separated copies of the same small convex combination, and look at a random dyadic subtree.''
```

**My check of `BLIND-C.md`** (sha256 91fab365..., read on 22 December 2026, 14:57-15:05 UTC). I read Sections 1-9 line by line with all constants. I found no error and no gap. In detail:

- (1), (2), Lemma 1 (the operator), Lemma 2 (small tuples from the CPCP): right.
- (3): (q M_0 rho + 2r)/N <= rho + 2M_0/N <= 2 rho: right.
- Lemma 3: more than delta m/4 terms are at least delta/2; the minimal family; the colours; theta = (psi_sigma - psi_{-sigma})/2: right.
- Lemma 4 (functionals before points), Lemma 5 (7e + 5e^2 <= 2 for e <= 1/16), Proposition 6 (exp(5/8) < 2; constant 2 + 8/c_0): right.
- Case I with c_0 = eps^2/64 (its three subcases) and the stages: right. The CPCP is not used there.
- Case II with c_0 = delta/64 (from 5 delta/256) and the two alternating components: right.
- Section 9 (the increments are at least c_0 at every point): right.
- Section 11, first remark: Case II gives the spaces l_1^n uniformly with constant 16/delta. So every X that fails the RNP and does not contain them uniformly is in Case I: right.

**My check of `BLIND-B2.md`** (sha256 215237ee..., read on 22 December 2026, about 15:10 UTC). I read the whole proof line by line with all constants. I found no error and no gap. The statement is exactly Theorem 2, with the constant 30 in place of 58. What is different from the paper:

- Every point a of the convex set gets a number c(a). It measures how large the averages of far-out moves can be kept. This takes the place of the dichotomy (I), (II) in Section 5.4.
- Section 6 of the paper is not needed. In the norm closure S of the constructed set every point x has a number kappa(x) > 0 such that all relatively weakly open neighbourhoods of x in S have diameter at least kappa(x). If the subspace had the PCP, then some point of S would have such neighbourhoods of arbitrarily small diameter, because S is complete. So a uniform lower bound is not needed.
- The case without l_1 uses weakly null sequences of moves, as in the paper.

These two checks are the work of one AI worker. They are not audits.

## 13. The version of 17:06 UTC (code D1-A2-B1)

State of 17:10 UTC. The files in `papers/` at that time:

- .tex sha256 `e6f5773ccaacd53f8a19a96ca928f7ff4cb081707f0873e5dd44584d25a97aa1`
- .pdf sha256 `a2f41eb5a346c2d21dcf0fecd06691bcdcc5f34c2e20b4c23acdb9aefaa9a0fb`

24 pages, no overfull or underfull boxes, no undefined references. I looked at all changed pages as images. Reasons for the new version: `AUDIT-D.md` is final (16:40 UTC, VALID), and Theorem 2 has a blind proof without a hint (`BLIND-B.md`, 16:24 UTC).

The paper names the folder `papers/ancillary/p003/` (formal proof). The coordinator has put it into the repository. See Section 13.6.

**Decision of the coordinator (15:44 UTC):** the paper gets no section on the PCP. The results of `PCP-PARTIAL.md` and `PCP-PARTIAL-2.md` are not in the paper.

### 13.1. All changes from the version of 15:23 UTC

The list is complete; a program made it from the two files. The numbers of the theorems, lemmas, remarks, sections and formulas do not change; Remark 20 is new and is the last numbered statement. No statement and no proof in Sections 2-7 is changed.

**1. Section 1.3, line 101.** `AUDIT-D.md`, No. 3, and one sentence of mine that points to the formal proof.

Old:

```tex
The two proofs are independent of each other. The proof of Theorem~\ref{thm:main} is contained in Sections~\ref{sec:prelim}--\ref{sec:random}, the proof of Theorem~\ref{thm:cpcp} in Section~\ref{sec:prelim} and Sections~\ref{sec:local}--\ref{sec:proof2}. Besides textbook facts, the first proof uses only (R1), (R2) and a theorem of Pisier on type (see Lemma~\ref{lem:pisier}). The second proof uses Pisier's theorem and a theorem of Rosenthal and of Bourgain, Fremlin and Talagrand (see Section~\ref{subsec:dich}). In Sections~\ref{sec:prelim}--\ref{sec:proof2} all Banach spaces are real, except in Section~\ref{subsec:complex}. There we list the changes that the proof of Theorem~\ref{thm:main} needs for complex spaces. We do not treat Theorem~\ref{thm:cpcp} for complex spaces.
```

New:

```tex
The two proofs are independent of each other. The proof of Theorem~\ref{thm:main} is contained in Sections~\ref{sec:prelim}--\ref{sec:random}, the proof of Theorem~\ref{thm:cpcp} in Section~\ref{sec:prelim} and Sections~\ref{sec:local}--\ref{sec:proof2}. Besides textbook facts, the first proof uses only (R1), (R2) and a theorem of Pisier on type (see Lemma~\ref{lem:pisier}). The second proof uses Pisier's theorem and a theorem of Rosenthal and of Bourgain, Fremlin and Talagrand (see Section~\ref{subsec:dich}); the latter can be avoided, see Remark~\ref{rem:elementary}. There is also a formal proof of Theorem~\ref{thm:cpcp} in Lean~4 (see ``Provenance''). In Sections~\ref{sec:prelim}--\ref{sec:proof2} all Banach spaces are real, except in Section~\ref{subsec:complex}. There we list the changes that the proof of Theorem~\ref{thm:main} needs for complex spaces. We do not treat Theorem~\ref{thm:cpcp} for complex spaces.
```

**2. Section 1.4, paragraph "Sources", line 119.** Mine. This paragraph names the results that we know only from other papers, and the new text of Section 1.6 adds one. The author of `AUDIT-D.md` checked this change (his Section 14).

Old:

```tex
\emph{Sources.} We know \cite{Bo79,GM85,GM88,JRZ71,We87} only from quotations in other papers, and Bourgain's result on dual spaces only from the report in \cite{Di78}. Of \cite{BR80,Lo99,LS11,LS12,Sc87} we have seen only the abstract, the first pages or a review. The memoir \cite{GGMS87}, a basic source on these properties, and the manuscript \cite{GGM85} were not available to us. None of these works is used in the proofs of the two theorems.
```

New:

```tex
\emph{Sources.} We know \cite{Bo79,GM85,GM88,JRZ71,We87} only from quotations in other papers. We know Bourgain's result on dual spaces only from the report in \cite{Di78}, and the result of Bourgain and Rosenthal that is quoted in Section~\ref{subsec:open} only from \cite{MOP05}. Of \cite{BR80,Lo99,LS11,LS12,Sc87} we have seen only the abstract, the first pages or a review. The memoir \cite{GGMS87}, a basic source on these properties, and the manuscript \cite{GGM85} were not available to us. None of these works is used in the proofs of the two theorems.
```

**3. Section 1.5, "Theorem 2", line 137.** `AUDIT-D.md`, No. 2. Only the sentence on the averages of q moves is changed.

Old:

```tex
\emph{Theorem~\ref{thm:cpcp}.} If $X$ fails the CPCP, then there are a closed bounded convex set $K\subset X$ and $\kappa>0$ such that every $x\in K$ lies in the weak closure of $\{y\in K:\|y-x\|\ge\kappa\}$. One starts at a point of $K$, moves from it to finitely many other points of $K$, from each of these again to finitely many points, and so on. To get a set without small relatively weakly open subsets, the moves $y-x$ made at one point $x$ must form a \emph{null family}: for any $k$ functionals of norm at most~$1$, at least one of the moves is almost annihilated by all of them. This argument is known for decompositions; see \cite[Proposition~5]{GJ95}. For a basis the moves made at one point must lie in a space that has a basis with an absolute constant. Averages of $q$ successive moves are flat, and they are again moves, because $K$ is convex. So Lemma~\ref{lem:tel} applies if $X$ contains $\ell_1$. But averages may be small although the moves are not. We show that at every $x\in K$ one of two things happens: there are null families of averages with norms bounded from below, or there are null families of moves that are basic sequences themselves. So at every $x\in K$ there are good moves of size at least some $\ell(x)>0$ (Proposition~\ref{prop:local}). The number $\ell(x)$ may tend to $0$ along the construction. In Section~\ref{sec:uniform} we show that on a suitable part of $K$ one can always reach, by finitely many good moves with a small total error, points at a distance at least $\varrho$, where $\varrho>0$ is fixed.
```

New:

```tex
\emph{Theorem~\ref{thm:cpcp}.} If $X$ fails the CPCP, then there are a closed bounded convex set $K\subset X$ and $\kappa>0$ such that every $x\in K$ lies in the weak closure of $\{y\in K:\|y-x\|\ge\kappa\}$. One starts at a point of $K$, moves from it to finitely many other points of $K$, from each of these again to finitely many points, and so on. To get a set without small relatively weakly open subsets, the moves $y-x$ made at one point $x$ must form a \emph{null family}: for any $k$ functionals of norm at most~$1$, at least one of the moves is almost annihilated by all of them. This argument is known for decompositions; see \cite[Proposition~5]{GJ95}. For a basis the moves made at one point must lie in a space that has a basis with an absolute constant. Averages of $q$ moves that are made at the same point and chosen one after the other are flat, and they are again moves, because $K$ is convex. So Lemma~\ref{lem:tel} applies if $X$ contains $\ell_1$. But averages may be small although the moves are not. We show that at every $x\in K$ one of two things happens: there are null families of averages with norms bounded from below, or there are null families of moves that are basic sequences themselves. So at every $x\in K$ there are good moves of size at least some $\ell(x)>0$ (Proposition~\ref{prop:local}). The number $\ell(x)$ may tend to $0$ along the construction. In Section~\ref{sec:uniform} we show that on a suitable part of $K$ one can always reach, by finitely many good moves with a small total error, points at a distance at least $\varrho$, where $\varrho>0$ is fixed.
```

**4. Section 1.5, "Other proofs", line 139.** `AUDIT-D.md`, No. 6. I wrote "where (e_l) is the unit vector basis of a copy of l_1^n" for "where the vectors e_l form a basis of a copy", and I made two sentences out of the last one.

Old:

```tex
\emph{Other proofs.} Two AI workers who had not seen our proofs found different ones (see ``Provenance''). The first proof, for Theorem~\ref{thm:main} and real spaces with the CPCP, uses neither random subtrees nor Pisier's theorem. Call cells $A_1,\dots,A_M$ (see Section~\ref{subsec:cells}) \emph{$\rho$-small} if the averages of points $x_i\in C(A_i)$ form a set of diameter at most~$\rho$. If for every $\rho>0$ every cell contains a cell $B$ such that, for some $M$, any $M$ cells in $B$ can be shrunk to $\rho$-small ones, then a binary tree suffices, and the CPCP is not needed. This covers all $X$ that do not contain the spaces $\ell_1^n$ uniformly. Otherwise every node gets two cells: the CPCP gives $\rho$-small families in one of them, the other one makes the block of the node similar to $\ell_1^n$, and the roles alternate from level to level. The second proof, for Theorem~\ref{thm:cpcp}, was found with a hint. It avoids Section~\ref{sec:uniform}: no point of the norm closure $S$ of the constructed set has relatively weakly open neighbourhoods in $S$ of arbitrarily small diameter.
```

New:

```tex
\emph{Other proofs.} Three AI workers who had not seen our proofs found different ones (see ``Provenance''). The first proof, for Theorem~\ref{thm:main} and real spaces with the CPCP, uses neither random subtrees nor Pisier's theorem. Call cells $A_1,\dots,A_M$ (see Section~\ref{subsec:cells}) \emph{$\rho$-small} if the averages of points $x_i\in C(A_i)$ form a set of diameter at most~$\rho$. If for every $\rho>0$ every cell contains a cell $B$ such that, for some $M$, any $M$ cells in $B$ can be shrunk to $\rho$-small ones, then a binary tree suffices, and the CPCP is not needed. This covers all $X$ that do not contain the spaces $\ell_1^n$ uniformly. Otherwise every node gets two cells: the CPCP gives $\rho$-small families in one of them, the other one makes the block of the node similar to $\ell_1^n$, and the roles alternate from level to level. The second proof, for Theorem~\ref{thm:cpcp}, was found with a hint. It avoids Section~\ref{sec:uniform}: no point of the norm closure $S$ of the constructed set has relatively weakly open neighbourhoods in $S$ of arbitrarily small diameter. The third proof, also for Theorem~\ref{thm:cpcp}, was found without a hint. To the average of $N$ moves along a branch $l$ of a finite tree it adds $\frac1Ne_l$, where $(e_l)$ is the unit vector basis of a copy of $\ell_1^n$ that is chosen after the tree. It replaces Section~\ref{sec:uniform} by another argument with ranks, which leads to points near which averages of arbitrarily small norm occur. There the moves themselves can be used, and they have a uniform size.
```

**5. Section 1.6, "The PCP", line 142.** From "By the results quoted above" on, this is the text of `AUDIT-PCP.md`, Section 8. Only the last sentence is mine: "`In particular, it is not isomorphic to a Banach lattice, because a space with finite cotype does not contain $c_0$.`" The author of `AUDIT-D.md` checked this change (his Section 14).

Old:

```tex
\emph{The PCP.} Is the PCP determined by the subspaces with a Schauder basis? Let $X$ be a real Banach space that fails the PCP. If $X$ fails the CPCP, then Theorem~\ref{thm:cpcp} gives a subspace with a basis that fails the PCP. If $X$ has the CPCP, then Theorem~\ref{thm:main} gives a subspace with a basis that fails the RNP, but we do not know whether there is one that fails the PCP. By the results quoted above there is one if $X$ does not contain $\ell_1$ (see also Remark~\ref{rem:general}), if $X$ is isomorphic to a Banach lattice, or if $X$ contains the spaces $\ell_\infty^n$ uniformly. The last condition means that $X$ does not have finite cotype \cite[Th\'eor\`eme~1.1]{MP76}. So a counterexample, if there is one, has the CPCP and finite cotype, contains $\ell_1$, and is not isomorphic to a Banach lattice.
```

New:

```tex
\emph{The PCP.} Is the PCP determined by the subspaces with a Schauder basis? Let $X$ be a real Banach space that fails the PCP. If $X$ fails the CPCP, then Theorem~\ref{thm:cpcp} gives a subspace with a basis that fails the PCP. If $X$ has the CPCP, then Theorem~\ref{thm:main} gives a subspace with a basis that fails the RNP, but we do not know whether there is one that fails the PCP. By the results quoted above there is one if $X$ does not contain $\ell_1$ (see also Remark~\ref{rem:general}) or if $X$ contains the spaces $\ell_\infty^n$ uniformly. The last condition means that $X$ does not have finite cotype \cite[Th\'eor\`eme~1.1]{MP76}. There is also one if $X$ is isomorphic to a subspace of a Banach lattice that does not contain $c_0$, for example of $L_1(\mu)$. By a theorem of Ghoussoub and Maurey \cite{GM85} (quoted in \cite[p.~20]{AP91}) a separable subspace of such a lattice has the RNP if and only if it has the PCP, so the subspace in Theorem~\ref{thm:main} fails the PCP. For subspaces of $L_1(\mu)$ this equivalence is due to Bourgain and Rosenthal (quoted in \cite[p.~176]{MOP05}). So a counterexample, if there is one, has the CPCP and finite cotype, contains $\ell_1$, and is not isomorphic to a subspace of a Banach lattice that does not contain $c_0$. In particular, it is not isomorphic to a Banach lattice, because a space with finite cotype does not contain $c_0$.
```

**6. Section 6, first paragraph, line 662.** `AUDIT-D.md`, No. 1.

Old:

```tex
The number $\ell(x)$ in Proposition~\ref{prop:local} depends on $x$. In this section we show that displacements of a fixed size can be reached by finitely many good steps with a small total error. We use only the completeness of $K$ and Proposition~\ref{prop:local}.
```

New:

```tex
The number $\ell(x)$ in Proposition~\ref{prop:local} depends on $x$. In this section we show that displacements of a fixed size can be reached by finitely many good steps with a small total error. We use only Proposition~\ref{prop:local}, the completeness of $K$ and $\diam K\le1$.
```

**7. Section 7, new Remark 20, line 826.** `AUDIT-D.md`, No. 7. Changes of mine: see Section 13.4.

New:

```tex
\begin{remark}\label{rem:elementary}
The theorem of Rosenthal and of Bourgain, Fremlin and Talagrand can be avoided in the proof of Theorem~\ref{thm:cpcp}, but not in Remark~\ref{rem:general}. Instead of Step~C it is enough to show: \emph{if $X$ has type $p$ for some $p>1$, then \textup{(II$_\theta$)} holds for every $\theta\in(0,\kappa/2]$.} Then Lemma~\ref{lem:pisier} applies in Case~2 as before.

This follows from (b) and (c) below. By \eqref{eq:wclosure} there is an ultrafilter $\mathcal U$ on $D_x$ that converges weakly to $0$. We fix $\theta\in(0,\kappa/2]$, and we say that something holds \emph{for most $u$} if the set of these $u$ belongs to $\mathcal U$. For a weak$^*$ compact set $B\subset B_{X^*}$ and an integer $n\ge0$ let $I_n(B)$ be the statement: for most $u_1$, for most $u_2$, \dots, for most $u_n$ there is $f\in B$ with $f(u_i)\ge\theta$ for all $i\le n$. So $I_0(B)$ says that $B\neq\emptyset$, and $I_n(B)$ implies $I_{n-1}(B)$. If $I_n(B\cup B')$ holds, then $I_n(B)$ or $I_n(B')$ holds, because $\mathcal U$ is an ultrafilter.

(a) \emph{If $I_n(B)$ holds, then $I_n(\{f\in B:f(w)\le\theta/2\})$ holds for most $w$.} Otherwise the set $W$ of all $w$ for which it fails belongs to $\mathcal U$. By induction on $m$ the statement $I_n(\{f\in B:f(w_i)\ge\theta/2\text{ for all }i\le m\})$ holds for all $w_1,\dots,w_m\in W$. In particular these sets are not empty. So by compactness there is $f\in B$ with $f(w)\ge\theta/2$ for all $w\in W$. This is impossible, because $\mathcal U$ converges weakly to $0$.

(b) \emph{If $I_n(B_{X^*})$ holds for all $n$, then $X$ does not have type $p$ for any $p>1$.} We claim that for every $n$ there are $v_1,\dots,v_n\in D_x$ such that for every $\sigma\subset\{1,\dots,n\}$ there is $f_\sigma\in B_{X^*}$ with $f_\sigma(v_i)\ge\theta$ for $i\in\sigma$ and $f_\sigma(v_i)\le\theta/2$ for $i\notin\sigma$. To see this, we start with the single set $B_{X^*}$ and choose $v_1,\dots,v_n$ one after the other. After the choice of $v_i$ every set $B$ that we have is replaced by the two sets $\{f\in B:f(v_i)\ge\theta\}$ and $\{f\in B:f(v_i)\le\theta/2\}$, and $v_i$ is chosen such that $I_{n-i}$ holds for all the new sets. This is true for most $v_i$: for the sets of the first kind by the definition of $I_{n-i+1}(B)$, and for those of the second kind by~(a). In the end we have $2^n$ nonempty sets, one for every $\sigma$. This proves the claim. If $\tau$ is the complement of $\sigma=\{i:a_i\ge0\}$, then $2\|\sum_ia_iv_i\|\ge(f_\sigma-f_\tau)(\sum_ia_iv_i)\ge\frac\theta2\sum_i|a_i|$ for all real $a_i$. Since $\|v_i\|\le1$, this contradicts type $p>1$ for large $n$.

(c) \emph{If $I_q(B_{X^*})$ fails for some $q$, then \textup{(II$_\theta$)} holds.} Let $\Ga,k,r$ be given, and put $R=2kq$. We choose $v_1,\dots,v_R\in D_x$ and the vectors $\hat v_t$ one after the other as in Step~A, with $U^t=\{v_t\}$. This needs only that finitely many functionals are small at $v_t$, which is true for most $v_t$. In addition we require for all $t_1<\dots<t_j\le t$ with $j\le q$: for most $u_{j+1}$, \dots, for most $u_q$ there is no $f\in B_{X^*}$ that is at least $\theta$ at all the vectors $v_{t_1},\dots,v_{t_j},u_{j+1},\dots,u_q$. For $t=0$ this is the assumption, and if it holds for $t-1$, then it holds for $t$ for most $v_t$. So in the end no $f\in B_{X^*}$ is at least $\theta$ at $q$ of the vectors $v_1,\dots,v_R$. As at the end of Step~B, $(v_1,\dots,v_R)$ is $(k,\theta)$-null.
\end{remark}
```

**8. Provenance, "Audits", and the new paragraph "Formal proof", line 841.** "Audits": `AUDIT-D.md`, No. 4, word for word. "Formal proof": the auditor's text, shorter, with four additions: the RNP is used in the form (R3); the axioms; Lean does not check that the formal statement has the right meaning; the name of the folder with the files.

Old:

```tex
\emph{Audits.} In a hostile audit an AI worker who had no part in finding a proof reads it line by line and tries to find an error. The proof of Theorem~\ref{thm:main} passed two such audits. The two auditors worked independently of each other, and both checked the proof as it is printed here. Both also checked the list of changes for complex scalars in Section~\ref{subsec:complex} and found it right. A complete proof for complex scalars is not written out. The proof of Theorem~\ref{thm:cpcp} was audited by one of them, first in an older form with other constants and then as it is printed here. The formulation of Section~\ref{subsec:negl} follows a proposal that this auditor made after reading the older form. No error and no gap was found in either proof. The auditors asked for corrections of credits, references and wording, for a sentence on measurability in Section~\ref{subsec:converge}, and for one more entry in the list of Section~\ref{subsec:complex}. These corrections have been made. They did not change the arguments.
```

New:

```tex
\emph{Audits.} In a hostile audit an AI worker who had no part in finding a proof reads it line by line and tries to find an error. The proof of Theorem~\ref{thm:main} passed two such audits. The two auditors worked independently of each other, and both checked the proof as it is printed here. Both also checked the list of changes for complex scalars in Section~\ref{subsec:complex} and found it right. A complete proof for complex scalars is not written out. The same two auditors checked the proof of Theorem~\ref{thm:cpcp}. One of them read it first in an older form with other constants and then as it is printed here. The formulation of Section~\ref{subsec:negl} follows a proposal that this auditor made after reading the older form. The other one read only the printed form, and knew that the first audit of this proof had been positive, but not its details. No error and no gap was found in either proof. The auditors asked for corrections of credits, references and wording, for a sentence on measurability in Section~\ref{subsec:converge}, and for one more entry in the list of Section~\ref{subsec:complex}. These corrections have been made. They did not change the arguments.

\emph{Formal proof.} The auditor who read only the printed form also wrote a formal proof of Theorem~\ref{thm:cpcp} in Lean~4 with Mathlib. The formal statement uses the definitions of Section~\ref{subsec:def}, with the RNP in the form~(R3). It has no additional hypothesis, and the proof uses only the three standard axioms of Lean. The formal proof follows Sections~\ref{sec:local}--\ref{sec:proof2} with small changes: Step~C is replaced by the argument of Remark~\ref{rem:elementary}, which is due to this auditor, Pisier's theorem by an elementary argument, and the ranks and K\"onig's lemma by an induction. Lean checks the proof. That the formal statement has the same meaning as Theorem~\ref{thm:cpcp} was checked only by AI workers. Theorem~\ref{thm:main} has not been formalized. The files are ancillary files of this paper, in the directory \texttt{papers/ancillary/p003/} of the repository that contains it.
```

**9. Provenance, marked line, line 847.** Codes A2 and B1; `AUDIT-D.md`, No. 5.

Old:

```tex
One such worker proved Theorem~\ref{thm:main} for spaces that have the CPCP, without a hint. Another one proved Theorem~\ref{thm:cpcp} with this hint: ``In a convex set the averages of successive far-out moves are again moves, and they are flat; a flat sum $h=h^1+\dots+h^q$ plus a telescoping noise $\eta(\zeta^t-\zeta^{t-1})$ from a copy of $\ell_1^n$ is a sum of vectors that form a basic sequence; at points where all such averages become small, use the moves themselves.'' Together these proofs give Theorem~\ref{thm:main} for all real spaces, but not the constant~$58$; see the end of Section~\ref{subsec:ideas}. They are not printed here, and they were not audited; only the AI workers who coordinated and wrote this paper have read them. Two more attempts have not led to a proof so far: one for Theorem~\ref{thm:cpcp} without a hint, and one for Theorem~\ref{thm:main} with this hint: ``Build one large tree with one block of the FDD for each node, where the children of a node come in two separated copies of the same small convex combination, and look at a random dyadic subtree.''
```

New:

```tex
One such worker proved Theorem~\ref{thm:main} for spaces that have the CPCP, without a hint. Two others independently proved Theorem~\ref{thm:cpcp}. One of them had no hint. The other one had this hint: ``In a convex set the averages of successive far-out moves are again moves, and they are flat; a flat sum $h=h^1+\dots+h^q$ plus a telescoping noise $\eta(\zeta^t-\zeta^{t-1})$ from a copy of $\ell_1^n$ is a sum of vectors that form a basic sequence; at points where all such averages become small, use the moves themselves.'' Already the two proofs without a hint together give Theorem~\ref{thm:main} for all real spaces, but not the constant~$58$; see the end of Section~\ref{subsec:ideas}. The three proofs are not printed here. One of the two auditors has read them line by line and found no error and no gap; otherwise only the AI workers who coordinated and wrote this paper have read them. One more attempt, for Theorem~\ref{thm:main}, has not led to a proof so far. This worker has the following hint: ``Build one large tree with one block of the FDD for each node, where the children of a node come in two separated copies of the same small convex combination, and look at a random dyadic subtree.''
```

**10. References, line 901.** One new reference, for Section 1.6.

New:

```tex
\bibitem[MOP05]{MOP05} A.~Mart\'{\i}nez-Abej\'on, E.~Odell and M.~M.~Popov, \emph{Some open problems on the classical function space $L_1$}, Mat. Stud. \textbf{24} (2005), no.~2, 173--191.
```

**Not audited:** the second sentence of number 1, my changes in number 7, and my additions in the second paragraph of number 8.

### 13.2. Check of the quotations

- **[AP91], p. 20, Remark 4**, in the machine text `audit-B/refs/argyros_petrakis1990_extract.txt`: "Let X be any separable Banach lattice not containing c0. In [G-M] it is proved that a closed convex bounded subset K of X has the RNP if and only if it has the point of continuity property." Their [G-M] is our [GM85]. The paper applies this to the unit ball of a separable subspace Y of the lattice L. Y lies in the closed sublattice that it generates, and this sublattice is separable and does not contain c_0. Y has the RNP (the PCP) if and only if its unit ball has it.
- **[MOP05], p. 176**, in the text of the journal's pdf: "As it was shown by J. Bourgain and H. P. Rosenthal in [13], for subspaces of L1 the RNP and PCP are equivalent". Their [13] is "Geometrical implications of certain finite dimensional decompositions", Bull. Soc. Math. Belg. 32 (1980), 57-82. It is **not** our [BR80], which is their [12]. We have not seen [13]. In [MOP05] L_1 means L_1[0,1]. This is enough: a separable subspace of L_1(mu) is isometric to a subspace of L_1[0,1], and only a separable subspace is needed.
- **[MP76], Théorème 1.1** (not new in this version). I could not open the article, because the server asks for a check that the reader is no robot. The statement itself is in B. Maurey's survey on type and cotype (`refs/maurey_type_cotype_survey.txt`, lines 48-50): the equivalence "between non-trivial cotype for X and the fact that X does not contain" the spaces l_infinity^n uniformly. The survey refers to the first note of Maurey and Pisier (C. R. Acad. Sci. Paris 277 (1973), 687-690); [MP76] is their long paper on the subject. The number "Théorème 1.1" was checked by the second auditor (`AUDIT-C2.md`, line 293), not by me.
- **[GJ95], pp. 211-213** (for the sheet): definition of (*-K), Banach lattices, spaces without finite cotype, Proposition 5. Right.

### 13.3. Does Theorem 1 cover what is used?

Yes.

- *"Isomorphic to a subspace of L".* Theorem 1 is applied to X itself, not to L. It gives a subspace Y of X with a Schauder basis that fails the RNP. Y is separable and isomorphic to a separable subspace of L. The RNP and the PCP do not change under isomorphisms. So Y fails the PCP. X may be nonseparable.
- *Real scalars.* The paragraph in the paper is about real spaces ("Let X be a real Banach space that fails the PCP").
- *Complex scalars* (needed only for the sheet, which does not say "real"). A complex space has the RNP (the PCP) if and only if it has it as a real space; see Section 4.4 of the paper. The complex L_1(mu), as a real space, is the sum of two copies of the real L_1(mu), and this is a real L_1-space. A complex Banach lattice is, as a real space, isomorphic to L + L (direct sum) for a real Banach lattice L. If the complex lattice does not contain c_0, then L does not contain it. Then L + L, which is a real Banach lattice, does not contain it either. So the two quoted theorems on real spaces apply. Theorem 1 for complex spaces has only the two audits, no blind reconstruction.

### 13.4. My check of Remark 20

I read the auditor's proof line by line and found it right. The points where an error could hide:

- *Quantifiers.* For an ultrafilter "not for most u" is "for most u not". So the negation of I_n(B) is: for most u_1, ..., for most u_n there is no f in B with f(u_i) >= theta for all i. (c) uses this for t = 0.
- *I_n of a union.* f in B or f in B' depends on (u_1, ..., u_n). The statement still splits, because "for most u: P(u) or Q(u)" gives "for most u: P(u)" or "for most u: Q(u)"; use this n times.
- *(a).* The induction: if the statement holds for w_1, ..., w_m, divide the set by f(w_{m+1}) <= theta/2 or >= theta/2. The first part is contained in {f in B : f(w_{m+1}) <= theta/2}, for which I_n fails, because w_{m+1} is in W. So I_n holds for the second part. The empty set does not satisfy I_n. Compactness needs that B is weak* compact; the sets in (b) are weak* compact.
- *(b).* From I_{n-i+1}(B) one gets I_{n-i} for the first set by definition, and for the second set by (a) and because I_{n-i+1} implies I_{n-i}.
- *(c).* q >= 1, because I_0(B_{X*}) is true. The new conditions at step t are those with t_j = t; each of them follows for most v_t from the condition at step t-1 for t_1 < ... < t_{j-1}. There are finitely many. With j = q no quantifier is left.
- *Use.* If X has type p > 1, then I_q(B_{X*}) fails for some q by (b), and (II_theta) holds by (c). So if (II_theta) fails, then X does not have type p for any p > 1, and this is the hypothesis of Lemma 6.

My changes of the auditor's text: the sentence that Remark 19 does need the quoted theorem; "This follows from (b) and (c) below" and "We fix theta"; what I_0 says and that I_n implies I_{n-1}; in (b) the choice of the v_i is written out with the condition I_{n-i}; in (c) the words "with U^t = {v_t}". The same argument is a part of the formal proof (`StepC2.lean`).

### 13.5. My check of the formal proof

- I compiled all eleven files again from a copy (Lean 4.36.0, Mathlib v4.36.0, 90 seconds): no errors, two warnings on old names. Lean reports only the axioms propext, Classical.choice and Quot.sound.
- I compared the definitions with Section 1.2 of the paper. `PCP`, `CPCP` and `SmallSlices` (R3) say the same as the paper. `Metric.diam` is the usual diameter for bounded sets, and the sets are bounded. `WeakOpen` is openness for Mathlib's weak topology of the space itself. `SchauderBasis` of Mathlib is the usual one (partial sums over 0, ..., n-1, not unconditional convergence), and `b.proj n` is the n-th partial sum projection. The space Y is a closed linear subspace with the norm of X.
- What was not formalized at that time (for Theorem 1 see now Section 16): Theorem 1; the equivalence of (R3) with the definition of the RNP; Step C, Pisier's theorem, the ranks and Koenig's lemma in the printed form. The paper says this, except the point on (R3), where it says only which form is used.

### 13.6. The folder with the formal proof

(State of 17:06 UTC. The folder has more files now, see Section 16.2.)

The folder `papers/ancillary/p003/` is in the repository. It was made in `/home/ubuntu/work/build/p003-ancillary/p003/`: the eleven .lean files (the same bytes as in `audit-D/lean/`), `README.md`, `check.sh` (tested), `check_out.txt`, `statements.txt` (definitions and final statements, printed by the external checker), `lean-toolchain`.

### 13.7. The four checks before the text D1 is used, and how to build the paper

1. Verdict VALID; No. 1, 2, 4 and 5 are entered, and also the optional No. 3, 6 and 7. No change of an argument. Right.
2. The auditor had no part in finding a proof. He did not open `AUDIT-B.md` and `AUDIT-C2.md` before his first verdict, but he knew the verdict of the first audit. So the paper says "independently of each other" only for Theorem 1. **The text of my earlier version of this section, with "three auditors", was wrong and is deleted.**
3. He read the printed Sections 2, 5, 6 and 7 completely (his Section 0).
4. The sentence "The auditors asked for corrections of credits, references and wording, ..." covers his No. 1 and 2. The formal proof has a paragraph of its own.

`python3 /home/ubuntu/work/p003paper/next/make_next.py D1 A2 B1 --from /home/ubuntu/work/p003paper/next/papers.1523.tex` builds this version from the version of 15:23 UTC. It writes nothing into the repository. With `--ccp` the last paragraph of Section 1.6 points to the note on the complete continuity property; this version (`out/D1-A2-B1-ccp/`, .tex sha256 `0854d63253988d0f...`) is for the time when the note is public. (The program was changed later; see Section 14.4.)

## 14. The version of 18:24 UTC (code D1-A2-B1, four new lines)

State of 18:26 UTC. The files in `papers/` at that time:

- .tex sha256 `b8c399ddce96a4768aba8e7d95676114f8cf8eab85a545d9e4784a4a43e3a54c`
- .pdf sha256 `fd46f882e796ac41896ee523a0005c1121dbb17142dfa8e621ba75a595831d2e`

24 pages, no overfull or underfull boxes, no undefined references. I looked at the changed pages (3, 4, 5, 22) and at page 23 as images. This is part B of the coordinator's order of 18:30 UTC (his clock is about 17 minutes ahead of the clock of this computer, which I use here).

**No statement and no proof is changed.** Sections 2-7 are the same as in the version of 17:06 UTC, byte by byte. At 18:26 UTC no auditor had seen the four new lines. (Since then the auditor of the note on the CCP has read them, `ccp/AUDIT-CCP.md`, Section 12.2: lines 114 and 119 are right; for lines 139 and 847 he asked for the changes in Section 15.) The gate stays at A2-B1: at 18:26 UTC there is no file `BLIND-C2.md` and no formal proof of Theorem 1.

### 14.1. All changes from the version of 17:06 UTC

A program made this list from the two files. The numbers of theorems, sections, formulas and references do not change.

**1. Section 1.4, last item of the list, line 114.** The new text of `AUDIT-PCP-3.md`, Section 8, with two changes of mine. (a) The paper says that the version for sets "follows from a theorem" of Lopez-Perez and Soler Arias, because their Theorem 2.4 is about trees (14.2). (b) One sentence says what it means that a *set* fails the PCP; the paper defines the PCP only for spaces.

Old:

```tex
\item L\'opez and Mena \cite[Corollary~5]{LM97} proved that in spaces with a shrinking FDD the PCP is determined by the subspaces with a basis. L\'opez \cite{Lo99} (for Asplund spaces) and L\'opez-P\'erez and Soler Arias \cite{LS11} (for all spaces that do not contain $\ell_1$) proved that the CPCP is determined by the subspaces with a basis. See also \cite{LS12,SA12} for the PCP in spaces that do not contain $\ell_1$, and \cite{LS13} for a weak-star version of the PCP in dual spaces.
```

New:

```tex
\item L\'opez and Mena \cite[Corollary~5]{LM97} proved that in spaces with a shrinking FDD the PCP is determined by the subspaces with a basis. L\'opez \cite{Lo99} (for Asplund spaces) and L\'opez-P\'erez and Soler Arias \cite{LS11} (for all spaces that do not contain $\ell_1$) proved that the CPCP is determined by the subspaces with a basis. A version for sets of the result of Ghoussoub and Maurey follows from a theorem of L\'opez-P\'erez and Soler Arias \cite[Theorem~2.4]{LS12}, \cite[Teorema~2.4]{SA12}: if a closed bounded subset of $X$ fails the PCP and contains no sequence equivalent to the unit vector basis of $\ell_1$, then $X$ has a subspace with a Schauder basis that fails the PCP. Here a set $C\subset X$ fails the PCP if the condition in the definition of the PCP is violated by a nonempty set $A\subset C$. See also \cite{LS13} for a weak-star version of the PCP in dual spaces.
```

**2. Section 1.4, paragraph "Sources", line 119.** Mine. The paragraph says that we have seen of [LS12] only the abstract, the first pages or a review. Now a theorem of [LS12] is quoted with its number, so the paper says from where we know it.

Old:

```tex
\emph{Sources.} We know \cite{Bo79,GM85,GM88,JRZ71,We87} only from quotations in other papers. We know Bourgain's result on dual spaces only from the report in \cite{Di78}, and the result of Bourgain and Rosenthal that is quoted in Section~\ref{subsec:open} only from \cite{MOP05}. Of \cite{BR80,Lo99,LS11,LS12,Sc87} we have seen only the abstract, the first pages or a review. The memoir \cite{GGMS87}, a basic source on these properties, and the manuscript \cite{GGM85} were not available to us. None of these works is used in the proofs of the two theorems.
```

New:

```tex
\emph{Sources.} We know \cite{Bo79,GM85,GM88,JRZ71,We87} only from quotations in other papers. We know Bourgain's result on dual spaces only from the report in \cite{Di78}, and the result of Bourgain and Rosenthal that is quoted in Section~\ref{subsec:open} only from \cite{MOP05}. Of \cite{BR80,Lo99,LS11,LS12,Sc87} we have seen only the abstract, the first pages or a review; we know \cite[Theorem~2.4]{LS12} from a review and from the thesis \cite{SA12}. The memoir \cite{GGMS87}, a basic source on these properties, and the manuscript \cite{GGM85} were not available to us. None of these works is used in the proofs of the two theorems.
```

**3. Section 1.5, "Other proofs", line 139.** Only the sentence on the third proof is changed. It said "was found without a hint" and nothing about the known facts.

Old:

```tex
\emph{Other proofs.} Three AI workers who had not seen our proofs found different ones (see ``Provenance''). The first proof, for Theorem~\ref{thm:main} and real spaces with the CPCP, uses neither random subtrees nor Pisier's theorem. Call cells $A_1,\dots,A_M$ (see Section~\ref{subsec:cells}) \emph{$\rho$-small} if the averages of points $x_i\in C(A_i)$ form a set of diameter at most~$\rho$. If for every $\rho>0$ every cell contains a cell $B$ such that, for some $M$, any $M$ cells in $B$ can be shrunk to $\rho$-small ones, then a binary tree suffices, and the CPCP is not needed. This covers all $X$ that do not contain the spaces $\ell_1^n$ uniformly. Otherwise every node gets two cells: the CPCP gives $\rho$-small families in one of them, the other one makes the block of the node similar to $\ell_1^n$, and the roles alternate from level to level. The second proof, for Theorem~\ref{thm:cpcp}, was found with a hint. It avoids Section~\ref{sec:uniform}: no point of the norm closure $S$ of the constructed set has relatively weakly open neighbourhoods in $S$ of arbitrarily small diameter. The third proof, also for Theorem~\ref{thm:cpcp}, was found without a hint. To the average of $N$ moves along a branch $l$ of a finite tree it adds $\frac1Ne_l$, where $(e_l)$ is the unit vector basis of a copy of $\ell_1^n$ that is chosen after the tree. It replaces Section~\ref{sec:uniform} by another argument with ranks, which leads to points near which averages of arbitrarily small norm occur. There the moves themselves can be used, and they have a uniform size.
```

New:

```tex
\emph{Other proofs.} Three AI workers who had not seen our proofs found different ones (see ``Provenance''). The first proof, for Theorem~\ref{thm:main} and real spaces with the CPCP, uses neither random subtrees nor Pisier's theorem. Call cells $A_1,\dots,A_M$ (see Section~\ref{subsec:cells}) \emph{$\rho$-small} if the averages of points $x_i\in C(A_i)$ form a set of diameter at most~$\rho$. If for every $\rho>0$ every cell contains a cell $B$ such that, for some $M$, any $M$ cells in $B$ can be shrunk to $\rho$-small ones, then a binary tree suffices, and the CPCP is not needed. This covers all $X$ that do not contain the spaces $\ell_1^n$ uniformly. Otherwise every node gets two cells: the CPCP gives $\rho$-small families in one of them, the other one makes the block of the node similar to $\ell_1^n$, and the roles alternate from level to level. The second proof, for Theorem~\ref{thm:cpcp}, was found with a hint. It avoids Section~\ref{sec:uniform}: no point of the norm closure $S$ of the constructed set has relatively weakly open neighbourhoods in $S$ of arbitrarily small diameter. The third proof, also for Theorem~\ref{thm:cpcp}, was found without a hint, but, like the second one, with a list of known facts that may be used (see ``Provenance''). To the average of $N$ moves along a branch $l$ of a finite tree it adds $\frac1Ne_l$, where $(e_l)$ is the unit vector basis of a copy of $\ell_1^n$ that is chosen after the tree. It replaces Section~\ref{sec:uniform} by another argument with ranks, which leads to points near which averages of arbitrarily small norm occur. There the moves themselves can be used, and they have a uniform size.
```

**4. Provenance, marked line, line 847.** Two new sentences after the hint. The order gave "among them Rosenthal's l_1 theorem, the theorem of Bourgain, Fremlin and Talagrand, and James' distortion theorem". I wrote the complete list, because Bourgain's own theorem on decompositions is in it, too, and I added the remark on the difficulty, because it is help as well.

Old:

```tex
One such worker proved Theorem~\ref{thm:main} for spaces that have the CPCP, without a hint. Two others independently proved Theorem~\ref{thm:cpcp}. One of them had no hint. The other one had this hint: ``In a convex set the averages of successive far-out moves are again moves, and they are flat; a flat sum $h=h^1+\dots+h^q$ plus a telescoping noise $\eta(\zeta^t-\zeta^{t-1})$ from a copy of $\ell_1^n$ is a sum of vectors that form a basic sequence; at points where all such averages become small, use the moves themselves.'' Already the two proofs without a hint together give Theorem~\ref{thm:main} for all real spaces, but not the constant~$58$; see the end of Section~\ref{subsec:ideas}. The three proofs are not printed here. One of the two auditors has read them line by line and found no error and no gap; otherwise only the AI workers who coordinated and wrote this paper have read them. One more attempt, for Theorem~\ref{thm:main}, has not led to a proof so far. This worker has the following hint: ``Build one large tree with one block of the FDD for each node, where the children of a node come in two separated copies of the same small convex combination, and look at a random dyadic subtree.''
```

New:

```tex
One such worker proved Theorem~\ref{thm:main} for spaces that have the CPCP, without a hint. Two others independently proved Theorem~\ref{thm:cpcp}. One of them had no hint. The other one had this hint: ``In a convex set the averages of successive far-out moves are again moves, and they are flat; a flat sum $h=h^1+\dots+h^q$ plus a telescoping noise $\eta(\zeta^t-\zeta^{t-1})$ from a copy of $\ell_1^n$ is a sum of vectors that form a basic sequence; at points where all such averages become small, use the moves themselves.'' The requests to these two workers also listed known facts that may be used: Bourgain's theorem on finite-dimensional decompositions \cite{Bo80}, Rosenthal's $\ell_1$ theorem, the theorem of Bourgain, Fremlin and Talagrand, James' distortion theorem, and the theorem that every finite-dimensional space is well complemented in a finite-dimensional space with a good basis \cite{Pe71,JRZ71}. They also said where the difficulty is: the finite-dimensional spaces in Bourgain's construction may have no good bases. Already the two proofs without a hint together give Theorem~\ref{thm:main} for all real spaces, but not the constant~$58$; see the end of Section~\ref{subsec:ideas}. The three proofs are not printed here. One of the two auditors has read them line by line and found no error and no gap; otherwise only the AI workers who coordinated and wrote this paper have read them. One more attempt, for Theorem~\ref{thm:main}, has not led to a proof so far. This worker has the following hint: ``Build one large tree with one block of the FDD for each node, where the children of a node come in two separated copies of the same small convex combination, and look at a random dyadic subtree.''
```

### 14.2. What I checked

- **The list of known facts.** I compared the new sentences with line 22 of `BLIND-B.md` and line 21 of `BLIND-B2.md`. All four numbered facts are in the paper. The elementary remark on decompositions with good bases is not mentioned. The request of `BLIND-C.md` had a background paragraph instead (Bourgain's theorem and tools for its proof; see `ccp/AUDIT-CCP.md`, Section 12.2). "Without a hint" may stay, but the paper now says what the request contained.
- **[LS12, Theorem 2.4].** The review (Zbl 1258.46006) states it with this number: let C be a closed bounded set that contains no sequence equivalent to the basis of l_1; then C fails the PCP if and only if there is a weakly null seminormalized tree all of whose sums along initial segments of branches lie in C; the tree can be chosen to be a basic sequence for some rearrangement. I read the proof in the thesis, Teorema 2.4 (`audit-PCP-3/READING.md`, Section 4).
- **From trees to the sentence in the paper.** The closed span of such a tree has a Schauder basis. It contains all the sums. Every sum is a weak limit of sums that keep a fixed distance from it. So the set of the sums has no small relatively weakly open subsets, and the span fails the PCP.
- **"A set C fails the PCP".** In the review this means: some closed K in C has no point at which the identity is weak-to-norm continuous. The paper means: some nonempty A in C has no nonempty relatively weakly open subsets of small diameter. For closed bounded C this is the same. If such an A exists, take K = the norm closure of A. Conversely, let every nonempty subset of C have small relatively weakly open subsets, and let K in C be closed. Choose weakly open sets V_1, V_2, ... such that V_n meets K, the diameter of the intersection of V_n and K is < 1/n, and the weak closure of V_(n+1) lies in V_n. The intersections of the V_n with K have a common limit point in K, because K is complete. This point lies in all V_n, so it is a point of continuity.

### 14.3. Other builds that were ready at 18:26 UTC

**Out of date. Do not use these builds.** They do not say what the requests for Theorem 1 contained. For the case A1 see Section 15.3.

All have 24 pages, no overfull or underfull boxes and no undefined references. The folders are in `/home/ubuntu/work/p003paper/next/out/`.

| folder | when | .tex | .pdf |
|---|---|---|---|
| `D1-A2-B1-ccp-facts/` | the note on the CCP is released, and there is no `BLIND-C2.md` | `529889c47c48e05377ea1cc804e2c8549be84e5c1461e427157d9efad7d51fd0` | `3cbc54c11a25c29f6ddfaf4e1dac0350610665af0275a45d4f57d2cbdd0b6bed` |
| `D1-A1-B1-facts/` | `BLIND-C2.md` has a proof and passes the checks in Section 8; the note is not released | `1b6a2a4daad6e504c960f88173c0d2e67cd6170006540bd277db29b11db604a3` | `0d298f3784ebe25de992b7bd2898596b0716a1db3f41d480c63f8664acf7d8e6` |
| `D1-A1-B1-ccp-facts/` | both | `4cbd661ce32f5b6673d13f57617046aa4e12b218f311b7dc0cc9d504a3a6063f` | `90da6b64df713f1c6854e73fc3584c276abfb714206058212cd8a978fd28bd6c` |

With `ccp` the last paragraph of Section 1.6 is: "`Girardi and Johnson asked the same question for the complete continuity property \cite[p.~207]{GJ95}. A separate paper \cite{CCP26} gives a proof that the answer is yes. Like the present paper, it is AI-generated and unrefereed.`" The entry [CCP26] in the references names the file `papers/p003-local-bases-complete-continuity.pdf`, so this file must be there first. Nothing else is different.

With A1 only the marked line is different; it is printed in Section 8.

### 14.4. How to build

`cd /home/ubuntu/work/p003paper/next; python3 make_next.py D1 A2 B1 --facts --from papers.1523.tex` builds this version. `A1` instead of `A2` gives the line for A1, and `--ccp` the pointer to the note. The program writes nothing into the repository. This section and the changed places of these notes were written by `make_notes2.py` in the same folder.

## 15. The version of 19:01 UTC (installed by the coordinator)

State of 19:21 UTC. The files in `papers/` at that time:

- .tex sha256 `33e7b22daf52f1683ab21a1d0b113628f5f10de5516700646e1bc3220315a4a8`
- .pdf sha256 `f47ebbd4f64893340bca3d99b6d882019702e8b96349ac06b82fd7e102fd2e56`

The coordinator made this version from my build `D1-A2-B1-ccp-facts` (Section 14.3) and the three replacements of `ccp/AUDIT-CCP.md`, Section 12.3. The auditor released the version of 18:24 UTC with exactly these replacements (places 1 and 3 below). The pointer to the note on the CCP (places 2 and 4) is not part of that release, and no audit file mentions it. I checked it: the title, the file name and the label of the note are right, the note proves the statement for real and complex spaces, and the question is on p. 207 of [GJ95]. I compiled the installed .tex file again: 24 pages, the same text as the installed .pdf file, no overfull or underfull boxes, no undefined references. No statement and no proof is changed.

### 15.1. All changes from the version of 18:24 UTC

A program compared the two files. There are four places.

**1. Section 1.5, line 139.** Old:

```tex
The third proof, also for Theorem~\ref{thm:cpcp}, was found without a hint, but, like the second one, with a list of known facts that may be used (see ``Provenance'').
```

New:

```tex
The third proof, also for Theorem~\ref{thm:cpcp}, was found without a hint. The requests to all three workers also named known facts that may be used (see ``Provenance'').
```

**2. Section 1.6, line 146.** Old:

```tex
\emph{The CCP.} We do not treat the analogous question for the complete continuity property \cite[p.~207]{GJ95}.
```

New:

```tex
\emph{The CCP.} Girardi and Johnson asked the same question for the complete continuity property \cite[p.~207]{GJ95}. A separate paper \cite{CCP26} gives a proof that the answer is yes. Like the present paper, it is AI-generated and unrefereed.
```

**3. Provenance, marked line, line 847.** Two passages. The first one, old:

```tex
One such worker proved Theorem~\ref{thm:main} for spaces that have the CPCP, without a hint. Two others independently proved Theorem~\ref{thm:cpcp}.
```

New:

```tex
One such worker proved Theorem~\ref{thm:main} for spaces that have the CPCP, without a hint. But the request to this worker quoted Bourgain's theorem \cite{Bo80} and named tools for its proof in this case: an operator $T$ from $L_1$ to $X$, the convex sets $C(A)$ of Section~\ref{subsec:cells}, small convex combinations of such sets, and an order of the choices in which the norming functionals are chosen before the points. Our proof uses these tools, too. The request also said that a decomposition with blocks of growing dimension does not give a basis in general, and it named spaces of type $p>1$ and spaces that contain the spaces $\ell_1^n$ uniformly as examples of special cases. Two others independently proved Theorem~\ref{thm:cpcp}.
```

The second one, old:

```tex
One more attempt, for Theorem~\ref{thm:main}, has not led to a proof so far. This worker has the following hint:
```

New:

```tex
One more attempt, for Theorem~\ref{thm:main} and spaces that have the CPCP, has not led to a complete proof so far. The request to this worker has the same information on Bourgain's theorem and on the tools, and the following hint:
```

**4. References, line 863.** New entry:

```tex
\bibitem[CCP26]{CCP26} \emph{Local bases far out in Banach spaces, and the complete continuity property}, curated by P.~Ivanisvili, 2026; file \nolinkurl{papers/p003-local-bases-complete-continuity.pdf} in the repository \url{https://github.com/paatai/bourgain-problems}. AI-generated, not refereed.
```

### 15.2. A mistake of mine, and what the requests for Theorem 1 contained

In the version of 18:24 UTC I wrote as if the first worker had received nothing but the statement, and my notes said so. This was wrong. For this claim I had looked only at the file `BLIND-C.md`. It repeats the definitions and the statement, but not the rest of the request. The auditor of the note on the CCP found this. I have now read the texts of both requests for Theorem 1. Besides the definitions, the statement and rules for the work, both contain the following, word for word the same:

> BACKGROUND (published, may be used). J. Bourgain, Dentability and finite-dimensional decompositions, Studia Math. 67 (1980), 135-148: every Banach space that fails the RNP has a closed subspace that has a finite-dimensional decomposition (FDD) and fails the RNP. The construction in that paper (case II) uses an operator T from L_1 to X, the convex sets C(A) = {Tf : f a probability density that vanishes off A}, small convex combinations of such sets, and an order of the choices in which the norming functionals are chosen before the points. An FDD with blocks of growing dimension does not give a basis in general.

> If you can prove only a part (for example for spaces with non-trivial type, or for spaces that contain l_1^n uniformly)

The rules allow textbook facts, classical papers and published theorems, and they forbid the repository and a search for this statement. The first worker could have asked for a hint after 15:30 UTC; he was finished at 14:44 UTC. The request for `BLIND-C2.md` also has the hint that is printed in Section 8. Up to 18:38 UTC this worker received one more message. It is about the length of the working steps and has no mathematics.

### 15.3. The build for the case that `BLIND-C2.md` gets a proof

The build of 19:21 UTC (.tex sha256 `828a5162...`, .pdf sha256 `48ac0faf...`) is out of date. **Do not use it.** The new build is in Section 16.3.

## 16. The version of 20:11 UTC (formal proof of Theorem 1 for real scalars)

State of 20:12 UTC. The files in `papers/` at that time:

- .tex sha256 `300d59f192ab2668b9cfa1847718eef564a451c851eb0cc9082322d2f191f535`
- .pdf sha256 `f235ec6555c220beff1b395b537e88d0aa0f5c46e1633446ccd25856f7061b65`

The coordinator asked for this change at 20:09 UTC and allowed me to install the two files. 24 pages, no overfull or underfull boxes, no undefined references. I looked at pages 2, 22, 23 and 24 as images. No statement and no proof is changed.

### 16.1. All changes from the version of 19:01 UTC

A program compared the two files. Two lines are different. The new texts are those of `audit-D/lean-t1/TEXTS-FOR-THE-WRITER.md` (1b and Section 2), word for word, with one more sentence, which the coordinator ordered: "Another AI worker, who had no part in the proofs, compared the formal statements with the statements in this paper."

**1. Section 1.3, line 101.** Old:

```tex
The two proofs are independent of each other. The proof of Theorem~\ref{thm:main} is contained in Sections~\ref{sec:prelim}--\ref{sec:random}, the proof of Theorem~\ref{thm:cpcp} in Section~\ref{sec:prelim} and Sections~\ref{sec:local}--\ref{sec:proof2}. Besides textbook facts, the first proof uses only (R1), (R2) and a theorem of Pisier on type (see Lemma~\ref{lem:pisier}). The second proof uses Pisier's theorem and a theorem of Rosenthal and of Bourgain, Fremlin and Talagrand (see Section~\ref{subsec:dich}); the latter can be avoided, see Remark~\ref{rem:elementary}. There is also a formal proof of Theorem~\ref{thm:cpcp} in Lean~4 (see ``Provenance''). In Sections~\ref{sec:prelim}--\ref{sec:proof2} all Banach spaces are real, except in Section~\ref{subsec:complex}. There we list the changes that the proof of Theorem~\ref{thm:main} needs for complex spaces. We do not treat Theorem~\ref{thm:cpcp} for complex spaces.
```

New:

```tex
The two proofs are independent of each other. The proof of Theorem~\ref{thm:main} is contained in Sections~\ref{sec:prelim}--\ref{sec:random}, the proof of Theorem~\ref{thm:cpcp} in Section~\ref{sec:prelim} and Sections~\ref{sec:local}--\ref{sec:proof2}. Besides textbook facts, the first proof uses only (R1), (R2) and a theorem of Pisier on type (see Lemma~\ref{lem:pisier}). The second proof uses Pisier's theorem and a theorem of Rosenthal and of Bourgain, Fremlin and Talagrand (see Section~\ref{subsec:dich}); the latter can be avoided, see Remark~\ref{rem:elementary}. There are also formal proofs of Theorem~\ref{thm:main} for real spaces and of Theorem~\ref{thm:cpcp} in Lean~4 (see ``Provenance''). In Sections~\ref{sec:prelim}--\ref{sec:proof2} all Banach spaces are real, except in Section~\ref{subsec:complex}. There we list the changes that the proof of Theorem~\ref{thm:main} needs for complex spaces. We do not treat Theorem~\ref{thm:cpcp} for complex spaces.
```

**2. Provenance, line 843.** Old:

```tex
\emph{Formal proof.} The auditor who read only the printed form also wrote a formal proof of Theorem~\ref{thm:cpcp} in Lean~4 with Mathlib. The formal statement uses the definitions of Section~\ref{subsec:def}, with the RNP in the form~(R3). It has no additional hypothesis, and the proof uses only the three standard axioms of Lean. The formal proof follows Sections~\ref{sec:local}--\ref{sec:proof2} with small changes: Step~C is replaced by the argument of Remark~\ref{rem:elementary}, which is due to this auditor, Pisier's theorem by an elementary argument, and the ranks and K\"onig's lemma by an induction. Lean checks the proof. That the formal statement has the same meaning as Theorem~\ref{thm:cpcp} was checked only by AI workers. Theorem~\ref{thm:main} has not been formalized. The files are ancillary files of this paper, in the directory \texttt{papers/ancillary/p003/} of the repository that contains it.
```

New:

```tex
\emph{Formal proofs.} The auditor who read only the printed form also wrote formal proofs of Theorem~\ref{thm:main} for real scalars and of Theorem~\ref{thm:cpcp} in Lean~4 with Mathlib. The formal statements use the definitions of Section~\ref{subsec:def}; in particular, the RNP is defined by vector measures. They have no additional hypothesis, and the proofs use only the three standard axioms of Lean. The formal proof of Theorem~\ref{thm:main} follows Sections~\ref{subsec:cells}--\ref{subsec:diverge}. The main changes are: the spaces that fail the CPCP are treated by Theorem~\ref{thm:cpcp}, vector measures replace the operators on $L_1$, an elementary argument replaces type and Pisier's theorem, and convergence in $L_1$ replaces almost sure convergence. The formal proof of Theorem~\ref{thm:cpcp} follows Sections~\ref{sec:local}--\ref{sec:proof2} with small changes: Step~C is replaced by the argument of Remark~\ref{rem:elementary}, which is due to this auditor, Pisier's theorem by an elementary argument, and the ranks and K\"onig's lemma by an induction. Lean checks the proofs. That the formal statements have the same meaning as Theorem~\ref{thm:main} for real scalars and Theorem~\ref{thm:cpcp} was checked only by AI workers. Another AI worker, who had no part in the proofs, compared the formal statements with the statements in this paper. For complex scalars Theorem~\ref{thm:main} has not been formalized. The files are ancillary files of this paper, in the directory \texttt{papers/ancillary/p003/} of the repository that contains it.
```

No other place in the paper mentions a formal proof. The sentence that Theorem 1 has not been formalized was only in line 843; now it says "For complex scalars". The note on the CCP does not mention the formal proofs, so it is not changed.

### 16.2. What I checked, and what I did not check

- I compared the new texts with the README and with `statements.txt` in `papers/ancillary/p003/` and with `audit-C2/LEAN-STATEMENTS.md`. They agree.
- The author of `audit-C2/LEAN-STATEMENTS.md` is the auditor of the note on the CCP. He says there that he had no part in the proofs of the paper or in the Lean files. So the added sentence is true.
- The folder has 30 files, 25 of them .lean files. They have the same names and the same sha256 as the files in the coordinator's check (`audit-D/lean-t1/coordinator-check.out.txt`): no errors, only the axioms propext, Classical.choice and Quot.sound, and no errors from leanchecker, nanoda and con-ron.
- **I did not compile the new Lean files myself.** For Theorem 1 I rely on the coordinator's check.
- Not formalized: Theorem 1 for complex scalars.

### 16.3. The build for the case that `BLIND-C2.md` gets a proof

**Not used** (Section 17).

`/home/ubuntu/work/p003paper/next/out/A1-installed/`:

- .tex sha256 `bb558f8d9b694f0a82258962b89189621582ab4fe54df5d44b41e71a0f6ffa71`
- .pdf sha256 `872029938df972a72afe00d9eae41d5099af7c62f64de517bc61c0a1d500c265`

24 pages, no overfull or underfull boxes, no undefined references. It differs from the installed version only in line 847, which is printed in Section 8. Before it is used, the checks in Section 8 are necessary. No auditor has read this line.

`python3 /home/ubuntu/work/p003paper/next/make_a1.py` builds it from the installed .tex file. The program stops if the installed file is another version. It writes nothing into the repository.

## 17. The version of 20:50 UTC (made by the coordinator)

State of 20:52 UTC. The files in `papers/`:

- .tex sha256 `e63f5973199e77ed72c41e5235d24d69c312c762290a5ef21832e7dc273b33a5`
- .pdf sha256 `0715dfcbd82b45e60d989d9135405e8a58ed048b131d767f9a619250bfa59792`

`BLIND-C2.md` (Theorem 1 for spaces that have the CPCP, with a hint) ended without a complete proof. The coordinator changed the sentences on this attempt and deleted the comment line `% GATE ...` before them. A program compared the version with the one of 20:11 UTC: nothing else is different. Old:

```tex
One more attempt, for Theorem~\ref{thm:main} and spaces that have the CPCP, has not led to a complete proof so far. The request to this worker has the same information on Bourgain's theorem and on the tools, and the following hint:
```

New (line 846):

```tex
One more attempt, for Theorem~\ref{thm:main} and spaces that have the CPCP, did not lead to a complete proof; it treats only special cases. The request to this worker had the same information on Bourgain's theorem and on the tools, and the following hint:
```

I compared the new sentences with `BLIND-C2.md`. They are right: the file has the heading "PARTLY RECONSTRUCTED" and a paragraph "NOT DECIDED HERE". It has proofs for special cases, for example for spaces with non-trivial type, for spaces without finite cotype and for spaces with local unconditional structure. **I did not check these proofs.** The paper does not use them.

I compiled the installed .tex file in a temporary folder: 24 pages, the same text as the installed .pdf file, no overfull or underfull boxes, no undefined references.
