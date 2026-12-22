# LOG, target nekhoroshev-all-data (P191, "most" versus "all" small data)

All times UTC, 22 December 2026.

- 10:49 Start. Read ATTACK_PROTOCOL.md, EXTENSION.md, sheets P191 and P136, lit/X2.md entries P191 and P136.
- 10:55-11:20 Literature, first pass. Read: Liu-Xiang arXiv:2307.12652 (Theorem 2.1 and remarks), Poeschel 1999 (Theorem 1.1,
  Remark 3), Bernier-Faou-Grebert arXiv:1812.11414 (introduction), Yu-Li arXiv:2610.29307 (Section 1), Yu-Li arXiv:2512.16299
  (Section 1), Grebert-Thomann arXiv:1111.6827 (Section 1), Haus-Thomann arXiv:1210.7291 (Section 1). None states an instability
  in a Gevrey or analytic norm for an NLS with phi'(0) != 0. BFG quote Grebert-Thomann for the failure of the all-data
  property in H^s for the quintic equation ("but without arbitrary growth").
- 11:00-11:20 Idea found while reading: use the FIVE-mode sextic resonance
  k*{l^2-l+1, 0, 0} <-> k*{l^2-l, l, 1-l}. The detuning 2I_0 - I_{kl} - I_{k(1-l)} - I_{k(l^2-l)} is cancelled by the three
  LOW modes, and for l fixed with (l-1)^s > 2 the twist is harmless for every 0 < s <= 1. Time eps^{-4-delta}.
- 11:05-11:10 scripts/check_resonances.py (exact) and scripts/nls_sim.c (PDE, 64 modes): Lemma 2 confirmed, transfer as predicted.
- 11:10-11:24 Second literature pass (arXiv searches; Bernier-Camps-Grebert-Wang; Carles-Faou; Haus-Procesi; Giuliani). Theorem
  strengthened: eps^{-B}, narrower strip (iv), optimal exponent 4 (Theorem 2), odd and even data (Theorem 3).
- 11:24 CONSTRUCTOR.md complete (sha256 1f92c201...). Reported.
- 11:25-11:31 scripts/check_dirichlet.py (exact) and scripts/nls_odd.c: Theorem 3 confirmed on examples.
- 11:31 Message from the coordinator: file frozen, audit and blind reconstruction started, write the paper.
- 11:31-11:50 Read Faou-Grebert arXiv:1003.4845 (Theorem 1.1). Chain of resonances found (Theorem 4, any loss of the strip), proof
  written down, exact check scripts/check_chain.py, simulation scripts/nls_chain.c. Publication data of the references (Crossref).
- 11:51-12:07 Paper written (first complete version, 21 pages). Quotations compared with the sources: Liu-Xiang Theorem 2.1,
  Poeschel Remark 3, BFG introduction, Grebert-Thomann, Yu-Li (both), Bernier-Camps-Grebert-Wang Section 1,
  Biasco-Massetti-Procesi Theorem 3 and introduction. All pages looked at as images. Copied to papers/.
  tex 6f04c4d3..., pdf 843eef1a...
- 12:08 NOTE.md: corrections to CONSTRUCTOR.md and record of Theorem 4.
- 12:08-12:43 Looked at the case phi''(0) = 0, phi not affine. Stopped at 12:43 on the coordinator's request (no new results).
  Nothing is claimed.
- 12:43-12:50 Message from the coordinator: BLIND.md finished. Read it completely as a referee: no error found.
- 12:51-13:02 Message from the coordinator: AUDIT.md, VALID WITH MINOR FIXES. Read it. Sources named by the audit checked at the
  cited place: Bambusi 1999 (Corollaries 1.4, 6.4, Section 3), Bernier-Camps (Section 1), Camps (Section 3), Haus-Procesi 2015
  (Section 1), Bourgain-Kaloshin (abstract), Bourgain 2000 (pp. 1-2), Maspero 2018 (Corollary 1.3), Yu-Li 2512.16299v3 (Section 2).
  scripts/check_explicit.py (exact): explicit configuration and coefficients c = 0.
- 13:02-13:10 Paper revised (title, abstract, Sections 1.1 to 1.6, 9, Provenance, Sources, six new references, two remarks without a
  number). Proofs unchanged (diff with the audited draft). All 23 pages looked at as images. Copied to papers/.
  tex 8b5746ef..., pdf 6a4a1dec...
- 13:10-13:15 SHEET-TEXT.md written; LaTeX blocks compiled in copies of the sheets P191 and P136, YAML read back. NOTE.md: result of the
  reading of BLIND.md, list of changes, open points for the auditor.
- 13:15-13:19 The revised paper read once more from the beginning to the end. One imprecise sentence corrected in Section 9 (the simple
  two-mode model also neglects the parts lambda^2 c of the coefficients). All quotations compared with the local copies of the sources by a
  script (Poeschel's Remark 3 was compared before, there is no local copy). Proofs unchanged. Copied to papers/. tex 5e201620..., pdf e6bdbf29...
- 13:20 Reported the version of 13:19 UTC.
- 13:36 Message from the coordinator: audit complete (Theorems 1 to 4 and the paper valid); make the auditor's stronger form of Theorem 4 (time
  eps^(-4-delta)) the new Theorem 4 if I agree.
- 13:36-13:40 Derived it again by hand: I agree. scripts/check_strong.py: no violation. Paper changed (abstract, Sections 1.2 to 1.6, 8.4, 9,
  Provenance, two references: Giuliani 2021 and Maspero-Murgante 2026, both read at the cited place).
- 13:40-13:44 One sentence in Section 1.4 made more exact. All 24 pages looked at as images; no overfull boxes, no undefined references. Diff with
  the version of 13:19: only the places listed in NOTE.md. Copied to papers/. tex 1c135cf8..., pdf 7d9ce6bf...
- 13:44-13:47 SHEET-TEXT.md changed in the same way, compiled again in copies of the sheets (P191 4 pages, P136 3 pages), YAML read back. The label
  of the remark for P136 corrected (the statement on the actions was only audited). NOTE.md: derivation and list of the changed places.
- 13:47-13:49 Numbers of all 82 labels compared with the version of 13:19: unchanged. New text read once more. The two new citations compared with the
  sources (Maspero-Murgante: refs/2408.01097; Giuliani: audit/refs/2009.04228): equations and theorem numbers agree. Paper not changed after 13:44.
- 14:35 Message from the coordinator: P191 is finished (paper tex 5631733c..., one change of wording by the coordinator). papers/p191-* and
  SHEET-TEXT.md are frozen. An optional continuation goes into next/ (see next/LOG.md): the case phi''(0) = 0, phi not affine.
