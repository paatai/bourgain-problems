# LOG, P168 (riesz-bounded-decomposition), constructor, 22 December 2026 (times UTC)

- 10:50 Start. Read ATTACK_PROTOCOL.md, EXTENSION.md, the sheet, the notes on P168 in lit/L09.md, lit/X2.md, and
  targets/bb-bounded-primitives/CONSTRUCTOR.md (P210; its Theorem A with l = d-1 gives the strong form for B^{d/p}_{p,q}, 1 < q <= p).
- 11:20 Literature: read Liu-Xiao arXiv:1904.03994v2 (Theorem 4.4, (1.10)), Cohen-DeVore-Tadmor arXiv:2405.12703 (Section 2:
  L^{d,infty}, Morrey M^d, measures S^d, test on sets (2.2) for locally integrable data), BRWY arXiv:1709.01762v3 (Theorems 1.1, 1.2,
  overview), Bousquet-Mironescu-Russ 2013 (abstract, introduction: 2 <= q <= p, s+1 > 1/2), Curca arXiv:2604.23158v1 (Section 3),
  Phuc-Torres arXiv:1503.06208 (introduction), Schul math/0602675 (statement of Jones' theorem, (1.2)), Qian-Li-Yang
  arXiv:1309.2029v2 (Q_alpha: decomposition WITH the term Y_0). Nothing found on: Besov-Morrey scale, sharp thresholds, a space with
  the weak and without the strong property.
- 11:35 Plan. (A) test on sets, exact norm equality; (B) weak form in the Besov/Triebel-Lizorkin scales with Morrey norms: threshold
  s > 1/p, sharp by functions of one variable; (C) Sobolev spaces over rearrangement-invariant spaces; (D) strong form by a short
  Bourgain-Brezis construction with smooth l^rho majorants; (E) a space with the weak and without the strong property, from one function
  with one bump per scale at generic positions; examples: one variable, jumps, snowflake (Jones), sums of logarithms, balls and cubes.
- 11:49-12:00 CONSTRUCTOR.md: Sections 0-7 written (Theorems A-E, examples). 12:00 first message to the coordinator.
- 12:00-12:05 Literature: Van Schaftingen JFA 2006 (spaces D_k), Arsenio arXiv:2609.33876v2, Zhang arXiv:2610.35882v1, Yuan-Sickel-Yang
  arXiv:1808.09583, Dafni-Xiao 2004, Cohen-Dahmen-Daubechies-DeVore 2003, Baldi-Franchi-Pansu arXiv:1902.10138.
- 12:05-12:31 Hostile reread of Sections 0-7; small corrections (range of tau in (4), "relatively" weak-* compact, torus in Theorem A);
  Proposition 1.2 (relation to D_1). Theorem D improved: F^s_{p,q} for all 1 <= q <= infinity, s > 1/p (activity cut-offs, 6.4).
- 12:31-12:52 Endpoint s = 1/p: first idea for a proof of the strong form failed (gain 2^{-sigma s} = loss 2^{sigma/p}); looked for the
  obstruction: densities on a hyperplane that vary slowly at every scale but concentrate (random walk with small steps). This gives
  Theorem F: B^{1/p}_{p,1} and F^1_{1,q} have the weak form and not the strong form. check_walk.py / check_walk.out: exact recursion for the
  random walk of 8.2 (sanity check of (w2), (w4); not part of the proof).
- 12:53-13:03 Section 8.8, Theorem G (logarithmic smoothness), inserted.
- 13:05 New instructions: enter the fixes of the audit, then the paper, then the text for the sheet. Both gates (AUDIT.md, BLIND.md) are passed.
- 13:05-13:13 Read AUDIT.md, BLIND.md and CONSTRUCTOR.md again, line by line. Section 8 and 8.8: no change of a proof needed.
- 13:13-13:21 Read at the place: Cianchi-Pick 1998 (Theorems 3.1, 6.4), Curca Pisa 2025 (Theorem 3) and thesis (Theorem 5.42), BRWY (3.3)-(3.5) and
  Lemma 4.9, Liu-Xiao (1.10), Spector-Stockdale-Stolyarov Lemma 1.14, Janson 1977 (proof of Theorem 5, p. 150, page image), Phuc-Torres 2017
  introduction. Not available: Uchiyama 1982, Phuc-Torres 2008, Meyers-Ziemer 1977 (cited through other texts, and this is said).
  Fixes F1-F14 of AUDIT.md entered; Theorem G added to Sections 0 and 9. No theorem and no proof changed. sha256 328102ed...
- 13:21-14:04 Paper papers/p168-bounded-riesz-decompositions.tex written and built outside the repository (21 pages). It joins the arguments of
  CONSTRUCTOR.md and of BLIND.md: Section 3 and 4 follow the blind text (with the F scale added), the endpoint uses Riesz products as in the blind
  text, extended to all 1 <= p < infinity and to F^1_{1,q}. New arrangements were listed for the auditor. sha256 37168841... Message B sent.
- 14:04-14:09 SHEET-TEXT.md and NOTE.md written. The LaTeX was compiled in a scratch copy of the sheet (5 pages; the one overfull line, 3.6 pt, is an old
  line of the sheet); all changed pages looked at; the YAML lines read back with PyYAML. Janson 1977 moved to refs/. Message C sent.
- 15:06 Second round of the audit (AUDIT.md, Sections 12-14): CONSTRUCTOR.md version 5 valid; paper of 14:04 valid with minor fixes R1-R7, no mathematical error.
- 15:11-15:15 R1-R7 compared with the sources (Uchiyama 1982, pp. 217-218, page images; Spector-Stockdale-Stolyarov, Lemma 1.14 with proof; Curca 2026,
  Theorem 2; Bourgain-Brezis 2003, (1.1); for R6 the argument in AUDIT.md, 4.10) and entered word for word by a script; no disagreement. The optional
  points O1-O3 were not requested and are not entered. Paper: 22 pages, no warnings, every page looked at; .tex and .pdf installed at 15:14.
  sha256 .tex 76733c34..., .pdf cb44da65.... SHEET-TEXT.md: the two corrections of 13.7 (with p = 1 added, as the coordinator asked), 22 pages in (a),
  Section 0 items 2 and 3 adapted; LaTeX and YAML tested again.
  One slip: `git diff --no-index` was used once to compare two scratch files in /tmp. No repository was read or changed by it.
