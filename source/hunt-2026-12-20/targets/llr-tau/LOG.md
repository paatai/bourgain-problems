# LOG: llr-tau (P217)

All times UTC, 22 December 2026. Constructor worker (AI).

- 06:14 Start. Read the kickoff, ATTACK_PROTOCOL.md, EXTENSION.md, the P217 sheet and lit/L15.md.
- 06:15-06:38 Downloaded and read the sources: Long-Lubotzky-Reid (published version and arXiv), Bourgain-Gamburd (CRAS, JEMS II),
  Breuillard-Gamburd, Becker-Breuillard, Salehi Golsefidy-Varjú, Nori (scan, page images), and the classical inputs.
- 06:38-06:48 Literature check (details below). Found Avni-Gelander, arXiv:2510.03492: its Theorem 1.5(3) is the main step needed to
  remove the preprint from Theorem B. Decision: add Theorem C, re-prove that step from refereed inputs, and credit it to them.
- 06:50 OCR restarted with OMP_THREAD_LIMIT=1 (request of the coordinator). Numerical scripts written and started (one thread, niced).
- 06:51-07:10 Proofs written: CONSTRUCTOR.md, first complete version.
- 07:10-07:14 Self-audit of every step. No mathematical error found. Small changes: rank argument in 1.3(c), notation clashes, the
  bound for the heights in Section 7 written out in full.
- 07:14-07:23 Second pass on the facts in Sections 1, 8, 9 and 11. **Corrections:**
  - 8.4 gave wrong numbers for the citing papers in the first version. It gave 23 for Long-Lubotzky-Reid; the list has 24. For five
    other sources it gave the citation counter of OpenAlex, not the number of works in the list that was read. All lists were merged
    (196 works), read again by title, and saved in scripts/citing_lists.txt.
  - 1.3(b) did not credit Super-approximation I, Theorem 2, for number fields. Added.
  - 8.3 quoted the wording of v2 of Avni-Gelander as if it were that of v1. Corrected.
  - 9.6 said that Theorem A does not use the bound for the exceptional set of primes. It uses it; zero density would be enough.
    Corrected.
  - Opened six more papers that cite Long-Lubotzky-Reid (arXiv:0803.4165, 1006.3365, 1102.4281, 1105.2372, 2107.14696, 2306.15370) and
    Breuillard's PCMI lectures. None states the conclusion for groups with transcendental entries.
  - Quotations compared mechanically with the sources (scripts/quotecheck.py); the passages of Nori compared with the page images.
  - Read all proofs again, line by line. No mathematical error found.
- 07:21 Section 10 written from the output files.
- 07:24 Three larger cases of product_gap.py (option "big") were running without output yet. Stopped, because the VM is overloaded and
  they are not needed. Section 10 uses the 12 finished cases only.
- 07:25-07:31 Third reading of Sections 3-7, line by line. No mathematical error found.
- Same time: opened seven of the eight works citing Long-Lubotzky-Reid that had been judged by title only: Lackenby (ICM 2010) and
  arXiv:0804.3984, 0810.5252, 0708.3415, 1301.4369, 2002.00445, 1803.05868. The eighth is a dissertation; its download was refused.
  They do not mention the conjecture, but several discuss towers of covers of hyperbolic 3-manifolds, so [LLR] was read again.
  **Correction to 1.3:** it did not mention [LLR], Theorem 1.2, Propositions 3.1 and 4.1, nor that number-field results cover all
  groups that are *isomorphic* to groups over number fields (for example torsion-free f.g. Kleinian groups). Both added, and the
  description of the open part narrowed accordingly. The theorems and proofs are not affected.

## The paper (22 December, 08:31-09:25 UTC)

- 08:31 Request to write papers/p217-long-lubotzky-reid-property-tau.tex and .pdf while the audits run. All cited places were opened and
  read again. New download: EGA IV_3 (Corollaire 9.5.6, p. 69; Théorème 9.7.7, p. 79; both read on the page images).
- Differences from CONSTRUCTOR.md: a self-contained proof of the subgroup lemma for SL(2,F_p) (Lemma 7 of the paper); Noether
  normalization over Q; EGA as source for the fibre statements; Proposition 14 counts all exceptional φ (at most p^{r-1/2});
  Theorem B only as Remark 15; new Remarks 16-19 (covering group, arbitrary linear groups, algebraic subgroups, an example). These
  are the numbers of the first version; since the revision below they are Remarks 16 and 17-20.
- 09:19 Quotations of the .tex checked mechanically: scripts/quotecheck_tex.py, output scripts/quotecheck_tex.out (20 of 20 OK; the
  Bezout inequality of Cafure-Matera is too short for the script and was compared by eye).
- 09:20 First complete version compiled: 21 pages, no overfull boxes, no undefined references.
- 09:21 Corrections in CONSTRUCTOR.md, all about credit and what was known: Section 12. NOTE.md adapted.

**Concordance CONSTRUCTOR.md -> paper** (numbers of the revised version). Theorem A -> Theorem 1; B -> Remark 16; C -> Theorem 2.
Lemmas 1, 2, 3, 4 -> Lemmas 3, 4, 5, 6. Lemma 5 -> Lemma 7 (new proof). Lemma 6 -> Lemma 10. Lemma 7 -> Lemma 11. Lemma 8 -> Lemma 12.
Proposition 9 -> Proposition 13. Proposition 10 -> Proposition 14 (stronger statement). Section 7, Step 0 -> Step 1; Step 1 -> Step 2;
Step 2 -> Step 3, its part "What goodness gives" -> Step 4; Step 3 -> Section 7.1 (Proposition 15) and Step 5. Section 13.3 -> Lemma
10(F6); 13.4 -> Proposition 15; 13.6 -> Step 1; 13.7 -> Step 5; 13.8 -> Remark 21. Section 4.3 -> Remark 8; Section 4.4 -> Remark 9.
Symbols: N -> m (size of the matrices of the group scheme), m -> M (denominators), M_0 -> delta_0, f_i -> xi_i.

## Revision after AUDIT-C.md (22 December, 09:34-10:20 UTC)

- 09:34 Request of the coordinator: four issues of AUDIT-C.md. AUDIT-C.md opened for the first time. BLIND.md and audit-ab/ not opened.
- *Issue 1 confirmed at the sources.* Salehi Golsefidy-Varjú, pp. 32-33 (their Proposition 26, hence Proposition 8 and Corollary 6, uses
  Varjú's Proposition 14); Longo-Salehi Golsefidy, arXiv:1908.07014v2, pp. 32-33 (acknowledged error; variant in Proposition 33);
  Varjú, arXiv:1001.3664v1, pp. 18-27 (my reading: the error is in the proof of Corollary 19, p. 24).
- *R1 works.* Proposition 15 of the paper: the criterion for symmetric probability measures on H_p, from arXiv:1309.1975v2, Proposition
  A.1 and Theorem 8.1. Simpler than in Breuillard's survey, because (G2) is uniform over all proper subgroups. The missing link, that H_p
  is an almost direct product of quasi-simple groups of Lie type of bounded rank and number, is the new item (F6) of Lemma 10. Source:
  Steinberg's lectures of 1967, downloaded from www.math.utah.edu/~ptrapa/math-library/steinberg/ and read on the page images (notes
  pp. 17, 21, 44-47).
- *R2 works.* Claim 2 in Step 1 of the paper: restriction of scalars, semisimplicity of the closure, Salehi Golsefidy-Varjú, Proposition 7,
  then Proposition 15, then comparison of the two generating sets.
- *Issues 2-4*: comparison with Breuillard's three hypotheses after Proposition 15; citation corrected; introduction and Section 1.5 on the
  approach through p^n. That approach is due to Bourgain and Gamburd, not to Long, Lubotzky and Reid.
- The old route is Remark 21, with the reservation. No proof uses it.
- Bibliography data of the three new entries compared with Crossref.
- 10:04 Compiled: 25 pages, no overfull boxes, no undefined references; 26 of 26 quotations OK (scripts/quotecheck_tex.out). New pages read as
  images.
- 10:10 CONSTRUCTOR.md: Section 13 (the same text). Pointers added in lines 29, 33, 132, 481, 696, 788, 820, 905; no line number changed.
- 10:08-10:12 All new proofs read again line by line, and the statements about the four sources compared with the texts once more. No error
  found. Section 3 of Salehi Golsefidy-Varjú (proof of Proposition 7) does not use the product theorem. One change in the abstract of the
  paper, not about credit: "besides elementary arguments" is now "besides standard facts", because Lemma 6 uses Chebotarev's theorem.
  Compiled again at 10:12: 25 pages, no warnings, 26 of 26 quotations OK.
- *New numbers in the paper:* Proposition 15 is new; Remarks 15-19 became 16-20; Remark 21 is new. Lemmas 1-12, Propositions 13 and 14, and
  formula (6.1) keep their numbers. Formulas in Section 7: (7.2)-(7.8) are new.

## 22 December 2026, 11:07-11:45 UTC: next version of the paper after AUDIT-AB.md

- Task: prepare the changes of AUDIT-AB.md, Section 6.2, in next/; the file in papers/ stays frozen while the second referee reads it.
- Sources fetched and read at the cited places (copies in refs/): Long-Lubotzky-Reid p. 156; Lubotzky-Żuk (2003), Question 1.14; Abért-Elek
  arXiv:1005.3188, Corollary 9; Ferudun, Zenodo 10.5281/zenodo.23137155; Lubotzky-Meiri arXiv:1107.3666, Proposition 3.7;
  Ershov-Jaikin-Zapirain arXiv:0809.4095, Theorem 1.1; Kassabov-Nikolov arXiv:math/0502112, Theorem 5; Salehi Golsefidy-Srinivas (JEMS 2026,
  author's version; Trans. AMS 2025, NSF repository); Sabatini arXiv:2606.03801, Theorem 1.1; Breuillard-Green-Guralnick-Tao pp. 50-51;
  Longo-Salehi Golsefidy p. 4; Salehi Golsefidy-Varjú, Question 4; Lubotzky arXiv:1105.2389, Conjecture 2.25; Varjú arXiv:1001.3664, Theorem 1;
  Becker-Breuillard p. 3, Remark (d); the final version of Breuillard-Gamburd (E. Breuillard's web page).
- Found on the way: Bourgain-Gamburd-Sarnak, Invent. Math. 179 (2010), Theorem 1.2 (p. 565) and pp. 587-589 (induction with "old" and "new"
  representations). The proof of Lemma 2 (Lemma 4 of the paper) has the same structure. Credit added in the paper and in CONSTRUCTOR.md.
- The Ferudun note could not be downloaded from Zenodo (challenge page, 403); it was read from the copy on eulersolve.org.
- A second Zenodo preprint on the same question (10.5281/zenodo.25119368, "Two expanding normal chains whose intersections lose expansion",
  12 December 2026) is known only from a search extract. Not read, not cited.
- next/: tex and pdf (27 pages, no warnings, numbering unchanged, 27 of 27 quotations OK), CHANGES.md, changes.diff, sheet-remark.tex.
- CONSTRUCTOR.md: Section 14 added; pointers in lines 33, 112, 141, 836, 889, 891, 914, 1013; no line number changed.
- scripts/quotecheck_tex.py now takes the file as an optional argument.

## 22 December 2026, 12:13-12:48 UTC: final version of the paper after AUDIT-PAPER.md

- Task: merge R1, R2, R4b, O1, O2, O4, O5, O7 into the version of 11:40 UTC, check the provenance facts, copy to papers/, write SHEET-TEXT.md.
- R2 checked line by line in Salehi Golsefidy-Varjú, arXiv:1108.4900v3, Propositions 7, 16, 17, 20, 21 and Section 3.3, and in Super-approximation I,
  arXiv:1602.00403v2, p. 12. I agree: the published proof of Proposition 17 has the gap, and the referee's repair is correct. Details: CONSTRUCTOR.md, 15.1.
- My first idea for a different repair (Jordan's theorem) has a hole: the invariant line that it gives is not defined over a fixed local field.
  A variant with the theorems of Minkowski and Schur works (CONSTRUCTOR.md, 15.2). Not in the paper.
- Read at the cited places for R4b, O1, O2, O7: Breuillard (2015), pp. 3-4, Theorems 1.4, 5.1 and 7.2; Lubotzky-Meiri, Propositions 2.7 and 5.2;
  Becker-Breuillard, arXiv:2512.15364v1, Theorem 1.3 and Section 1.5.3; Breuillard-Green-Tao, arXiv:1005.1881v1, Theorem 2.3; Pyber-Szabó,
  arXiv:1005.1858v2, Theorem 4.
- 12:36 Final version built and copied to papers/: 28 pages, no warnings, no overfull boxes, no undefined references; all pages viewed; 27 of 27
  quotations OK. Compared with the version that the referee read: theorems, lemmas, propositions, proofs, displayed formulas and all 79 labels are
  identical; among the numbered environments only Remarks 20 and 21 differ. All differences: next/CHANGES.md, next/changes.diff.
- 12:41 SHEET-TEXT.md written and test-compiled with a copy of the sheet in /tmp. The sheet and the status files were not edited.
- Direct argument without Proposition 7 of Salehi Golsefidy-Varjú written down: next/DIRECT-ESCAPE.md (one page, not audited, not in the paper).
- CONSTRUCTOR.md: Section 15 appended. No other line changed.

## Literature check: what was searched

OpenAlex lists of citing works (scripts/openalex_cites.py), 11 sources; see scripts/citing_lists.txt.

Local arXiv metadata index, title and abstract (scripts/litq.py), 19 queries:

1. `expander* AND ("linear groups" OR "zariski" OR "semisimple")`
2. `"property tau"`
3. `tau AND "finite index" AND expander*`
4. `specialization* AND expander*`
5. `specialisation* AND expander*`
6. `"spectral gap" AND specialization*`
7. `"super approximation" OR superapproximation`
8. `"Cayley graphs" AND (expanders OR "expander graphs" OR "expander family") AND ("SL" OR "linear group" OR "Lie type" OR zariski OR congruence OR "finite index")`
9. `(property AND tau) AND (expander* OR congruence OR "3-manifolds" OR "3-manifold" OR "finite index")`
10. `"thin groups" OR "thin group" OR "thin subgroups"`
11. `"uniform expansion" AND (group* OR Cayley)`
12. `"finitely generated" AND linear AND (expanders OR "expander graphs")`
13. `title: (tau AND property)`
14. `abstract: ("property (tau)" AND (nested OR cofinal OR residual*))`
15. `("residually finite" AND expander*)`
16. `(chain* AND "finite index" AND ("spectral gap" OR expander*))`
17. `(profinite AND ("spectral gap" OR "strongly ergodic"))`
18. `("random homomorphism" OR "random specialization" OR "generic specialization" OR "probabilistic super")`
19. `("strong approximation" AND (transcendental OR "finitely generated ring" OR "arbitrary fields" OR specialization*))`

Two web searches at 06:43, on the conjecture and on expanding quotients of linear groups. Their wording was not recorded.

Text search in the downloaded papers: scripts/litcheck.py, output scripts/litcheck.out.
