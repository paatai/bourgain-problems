# Audit log: P334_TORAL_THEOREM (hostile referee)

All times UTC, 22 December 2026 (system clock).

- 12:11  Read AUDIT_PROTOCOL.md. Verified sha256 of the tex:
  49d8a4f09fc5b14624084d8e0d4926ce24f4b8fc722ef06643cfbdb2333f6353 (matches the order).
- 12:12  Created audit/, copied tex and pdf, wrote SHA256SUMS.txt. All further reading is of the copy.
- Rule for myself: no reading of check_conditions.py, check_example5.py, explore_zeros.py, lt.c,
  test_dichotomy.py, zeros.py before audit/own-verdict-before-comparison.md is written.
- 12:12-12:18  Read statement, all proofs, Section 10 text and Appendix A. Read the sheet and our paper p334.
- 12:18  Downloaded into audit/refs: arXiv sources of JP03 (math/0209207v2), ADZ I (2011.10146), ADZ II
  (2402.00215), BBC15 (1312.6164), Viana-Yang (1612.09361).
- 12:19  Read JP03 completely: Theorem 1.3, Definition 1.2, Remark 2.1(d) match the quotation in Lemma 9.
- 12:19  Read ADZ I, Sections 1.1, 4.2, 4.3, 7: question on Z_f, invariance principle, barycenter as quoted.
- 12:20  Wrote own-verdict-before-comparison.md. Up to here no script of the author was opened.
- 12:21  crit.py: exact test of (b), (c) (own program; Q(sqrt D), linear algebra over Q). Known cases correct.
- 12:22-12:24  lyap.c, numerics.py: own Lyapunov program (exact orbits modulo the prime 2^62-57). First runs:
  cat map, lambda cos 2 pi x_1, minima over E: 0.0145, 0.0547, 0.1090, 0.2062, 0.3378 (lambda = 0.5, 1, 1.5, 2, 2.5);
  cat map, lambda v: 0.1272, 0.0974, 0.000015, 0.1180, 0.1809 (lambda = 0.9, 0.95, 1, 1.05, 1.1).
- 12:25-12:41  randtest.py (seed 1), out_randtest_1.txt: 9 maps (3 with negative trace), random potentials that satisfy
  ALL conditions in (b). 54 potentials without a predicted zero: minimum over E of L between 0.27 and 1.04.
  19 potentials with a predicted zero: L <= 0.000016 at the predicted energy, and the minimum is there.
- 12:26-12:31  Literature: arXiv API and web searches (list in AUDIT.md). Found Chiem 2502.18628 (ETDS 2026) and Chiem
  2606.10033 (June 2026); both are about monotone discontinuous functions at large coupling.
- 12:28-12:30  Second complete reading of Sections 2-9 and Appendix A against the tex, step by step. No error.
- 12:30  Journal version of ADZ I (Springer HTML): the numbers Prop. 4.8 and Prop. 4.10 in the object are right.
- 12:32-13:03  critf.py (second implementation, floating point, complex coefficients), test_algebra.py,
  out_algebra.txt, out_algebra2.txt:
  T1 360 potentials of Theorem 2 of the paper (180 with negative trace): (b) holds for all; (c) finds E = 0 for 60 of 60.
  T2 exact against floating point: 3000 potentials with (b), 94 with zeros, no mismatch.
  T3 1437 potentials that violate (b), box doubled, all cosets of (1/2)Z^2, (1/3)Z^2, (A-I)^{-1}Z^2, (A+I)^{-1}Z^2:
     no solution of (1.2).
  T4 enlarged box and cosets for 35 potentials with a zero: no further energies.
  T5 96 translates f(x+al), (A-I)al integral, trace < 0: extreme coefficients complex of modulus 1, zero stays.
- 13:04-13:09  randtest2.py, out_randtest2.txt: S1 eight sign patterns of the cat map example (only the known one has a zero,
  the others have min L >= 0.36); S2 unequal moduli of the extreme coefficients (min L >= 0.158); S3 36 potentials with
  coefficients +-1 that violate (b), 12 of each type (inequalities, lattice, sign): min L >= 0.206; S4 six potentials
  with complex phases: min L >= 0.454.
- 13:06-13:09  Journal version of Jarnicki-Pflug 2003 (J-STAGE text): Theorem 1.3 is the same as in arXiv v2; there is a
  further Theorem 1.4 for N = 2, M empty, which applies directly. Pflug-Nguyen (Ann. Polon. Math. 82, 2003) give
  counterexamples only for fibres with empty interior in dimensions p, q >= 2; they do not concern the use made here.
- 13:10-13:12  small_coupling.py, out_small_coupling.txt: spectral density vanishing at the energy, lambda = 0.1 to 1.9,
  three maps: min L is about 0.2 to 0.33 times lambda^4 for small lambda, positive with an error below 3 per cent.
- 13:12  My own tests are complete. Now I open the scripts of the author for the first time.
- 13:13  Corrected the count in the entry 12:25-12:41 (19 potentials with a zero, not 21; recounted from the output file).
- 13:13  Read the six scripts of the author (339 lines). Copied to audit/author/ with hashes. Reran check_example5.py, zeros.py,
  check_conditions.py: same numbers as in Section 10 of the object (2500 pairs, no violation; 895, 179, 8 of about 4000).
- 13:14  Started run_section10.sh: own exact enumeration (enum_small.py) and the author's explore_zeros.py, test_dichotomy.py.
- 13:14  Seen: a folder next/ (files dated 12:42-12:45, not by me) with a new version of the paper. Not part of my object.
- 13:12-13:21  enum_small.py 2 1 1 1 4 3 (exact, own program): 187360 potentials with at most four cosines, coefficients +-1,
  |k_i| <= 3; 35064 satisfy (b); exactly 8 have a zero, the same eight as in the object (w = (1,0), (0,1), (1,-1), (1,-2), both signs).
- 13:14-13:19  Literature, second part: Sadel-Schulz-Baldes (source read: Theorem 1, Remarks 1 and 3), Bourgain-Schlag 2000 (abstract and
  review only), Avila-Damanik 2506.14259 (searched), de la Llave 1997 (abstract only), about 20 more arXiv queries. No overlap found.
- 13:15-13:20  Third reading of Sections 4, 6, 7, 8, 9 line by line against the tex. No error.
- 13:20  Read next/WORD-DIFF.txt, next/SHEET-TEXT.md, next/CORRESPONDENCE.md (proposed public texts). Only for the advice on sentences.
- 13:22  compare_combined.py, out_compare_combined.txt: in next/ (tex 0ca9d6c5...) Theorem 3, Corollary 4, their proofs and Appendix A are the
  audited text up to changes of letters and references. Its Sections 1, 2, 8 and 16 were not audited.
- 13:22  Compiled the audited tex: 19 pages, no warnings, text identical to the pdf.
- 13:21-13:37  enum_small.py -2 -1 -1 -1 4 3 (exact): 187360 potentials, 70128 satisfy (b), exactly 8 have a zero, the same eight as for A.
- 13:30-13:36  Fourth reading, the complete proof and Appendix A, every formula rederived. No error. Reread JP03, Theorem 1.3, Definition 1.2,
  Remark 2.1: hypotheses are met (Sigma_1(S), Sigma_2(S) are empty because the fibres are discrete).
- 13:35  lyap.c printed 8 decimals only. So the error "0.0e+00" in out_small_coupling.txt means "below 5e-9 with two seeds", which is not a reliable
  error estimate. Output format changed, program recompiled (same values), and small_coupling2.py written: 8 seeds.
- 13:37  elliptic_trunc.py: s0 = 0.4 instead of 0.7, so that the power series converges for the t used (0.7 did not, seen in a test of the formulas).
- 13:41  explore_zeros.py of the author, cat map: 35064 satisfy (b), 8 with a zero, the same as enum_small.py. For -A the author's script was interrupted by me
  (order of the runs changed: own tests first); it is repeated later.
- 13:42  check_minima.py: minima 0.3146, 0.3693, 0.4239 and 0.0569, 0.0000066, 0.1414 for A = (2,1;3,2). Object: 0.313, 0.368, 0.423 and 0.057, 0.000004, 0.141. Agrees.
- 13:43  Written: scan2d.py (S8, scan of the (lambda,E) plane for 40 random potentials) and minimize_L.py (S9, minimization of L over coefficients and energy).
- 13:44  Noticed while correcting the draft: (1) the 27 potentials in the second round of T4 are contained in the 35 of the first round; (2) for even f the operators for
  A and -A are the same, so the tests with real coefficients and negative trace are not new information. Check: for -A twice as many potentials satisfy (b) (70128 = 2 x 35064),
  because the condition lambda c_ku = lambda c_ks is stated for tr A > 0 only. For even f it holds for tr A < 0 too (apply (b) to -A). Not an error, optional remark.
- 13:45  Same passages in next/ (combined paper): F1 line 1031, F2 line 909, F3 line 142. Small coupling is already discussed there (line 188); the Livsic theory is not.
- 13:52  small_coupling2.py, 8 seeds, cat map, s0 = 2: L/lambda^4 = 0.256(3), 0.250(2), 0.233(1) for lambda = 0.05, 0.1, 0.2.
- 14:10  elliptic_trunc.py (S6): L > 0 in all 18 cases, of order t^(2M+2), smallest value 2.5e-6 +- 6e-8.
- 14:18  bjerkloev_trunc.py (S7): L > 0 for every N, decreasing in N, but still 0.028 for N = 14 where the truncation error is 1e-16.
- 14:16-14:22  Consequence: a zero can be a cusp of the type 1/log(1/h), which a grid search does not see as a small value. This weakens the evidence from my own grid searches.
  Written: dip_shape.py (calibration), shape_old.py (shape of L at the minima of all earlier potentials without a zero), cusp_scan.py (search for cusps in the (lambda,E) plane);
  scan2d.py now prints the shape too.
- 14:20  dip_shape.py: near the zero of v, L(E = 1+h) = 0.108, 0.047, 0.021 at h = 1e-2, 1e-3, 1e-4 (power law); near Bjerkloev's zero 0.167, 0.133, 0.106 (1/log).
- 14:23  Fifth reading of Section 9 only (part (d)). No error. Two more places where measurability is used without a word (lines 534-535, 560); added to F2.
- 14:23  Corrected in the draft: line numbers of F1, F2 (459, 337); F4 no longer asks for the journal version of Jarnicki-Pflug, the object cites it already.
- 14:33  scan2d.py (S8): 40 random potentials, 0.3 <= lambda <= 2: all refined minima are smooth (D(.002)/L < 0.001), no zero; the four controls have their zero at lambda = 1.
- 14:38  shape_old.py: 110 potentials of the earlier tests without a predicted zero: D(.002)/L <= 0.0006 at every minimum. No cusp.
- 14:46  minimize_L.py (S9): the controls converge to the known zero from a start 40 per cent away (coefficients 1.0000). But most random starts run to the bound for the norm of f
  (L decreases with the size of f), so the random part of S9 has little force. Written: minimize_L2.py (S9b) with a scale-free objective.
- 14:56  minimize_L.py finished: 135 random starts, no end point with L < 0.05. Little force, see 14:46.
- 14:59  cusp_scan.py (S10) finished: 45 random potentials, 29 refined points, largest D(.002)/L = 0.003, L >= 0.58 there. Controls found with index 0.15 and 0.20.
- 15:01  minimize_L2.py (S9b) running. Start 2 (random frequencies (2,0),(2,3),(1,1),(1,-1), A = (2,1;3,2), random coefficients) went by itself to c(1,1) = c(1,-1) = 1.0000, the others 0.0000, E = 0.
- 15:02-15:05  next/ has a new version (14:40, tex 61abe1df...). Copied to refs/combined_1440.tex, token comparison repeated, now with the notation section: the audited parts are unchanged up to letters and
  moved definitions. F3 is already repaired there, small coupling is discussed; F1 and F2 are open. Read SHEET-TEXT.md, VARIANTS.md, CHANGES-AFTER-d47ed5e1.md only for the advice on labels.
- 15:11  Message from the coordinator with CHANGES.md (sha256 2ff82397..., file time 14:37): two mistakes in the introduction, R1 (= my F3, in my draft before) and R2 (Section 1.4, wrong equation in the sketch).
  R2 was not in my draft: I had missed it. Checked both by hand and with a few lines of sympy: both are right, the new wordings are correct, the combined version has them (lines 142, 207).
  Read Sections 1, 8.3 (remark), 10, 11 of the object again for sentences of this kind: no other wrong one. AUDIT.md: rows 33 and 34, F6, issue 1. Section number of F3 corrected (1.3, not 1.4).
- 15:13  First message with the verdict sent to the coordinator. It says that I had read the whole proof four times. That was wrong: at that time it was three complete readings, one reading of Sections 4 and 6-9, and one
  of Section 9. Corrected in the final report.
- 15:13-15:18  Complete reading (the fourth), with Appendix A, every formula derived again. Nothing new.
- 15:15  Read the section "Combined version" in targets/lyapunov-trig-poly/AUDIT.md (other auditor). Nothing on the proof of Theorem 3.
- 15:16-15:18  All runs finished. Author's explore_zeros.py for -A: 70128 and the same 8 zeros. Author's test_dichotomy.py 60: 14 potentials with a predicted zero, minimum at most 0.000015; 286 others, minimum at least 0.260.
  minimize_L2.py (S9b): 166 starts, five end points with L < 0.02. check_s9b.py: all five are zeros predicted by (c), at E = 0. Placeholders in AUDIT.md filled.
- 15:19-15:22  Literature, another round: about 30 arXiv queries and 4 web searches. Added: ADZ II, Damanik-Fillman II, 2610.35583, 2604.02839, 2608.22626, 2406.05449, Nonlinearity 2022. No overlap.
- 15:22-15:28  Complete reading (the fifth), with Appendix A. Nothing new. JP03, Theorem 1.3, read again. Because I had missed F6, I also compared the factual sentences outside of the proofs with their sources
  (quotation from Section 1.5 of our paper, "is not proved" in Section 9.2 of its audit, identity after Theorem 3, statements on Jarnicki-Pflug, Section 10 (1)-(5)). No further wrong one.
- 15:26-15:29  Compared every number in Sections 5 and 6 of AUDIT.md with the output files. Found and corrected:
  (1) my mistake in shape_old.py: for the potentials 4-6 of S4 it used the conjugate of the coefficient at k_s, so it tested other potentials than randtest2.py. Repeated with the right ones (shape_s4.py): smooth minima,
  L = 0.5256, 0.4544, 0.4756, the same conclusion. (2) The values for 2 cos 2 pi x_1 had no output file: computed again (cos_table.py), differences at most 0.0004. (3) v_table.py: output file for the lambda v row.
  (4) S6: 19 or 20 cosines for M = 3, not always 19. (5) S7: cat map only. (6) S9: counts 152 / 76 / 71 and 14 starts that ran away, in place of 156 / 76 / 72 and 10; coefficients 0.50 and 0.49, not 0.49.
- 15:30-15:33  24 more arXiv queries (one-exponent cocycles, cohomological equations, all entries of math.SP for cat map, toral automorphism, doubling map, trigonometric polynomial). No overlap. Added as a remark on credit:
  Kalinin-Sadovskaya 1111.3400 and Butler 1510.07719 (abstracts only).
- 15:33  Hashes checked: object, CHANGES.md and the combined tex are unchanged. F1, F2 and the Livsic part of F4 are still open in the combined tex. I found no file with a blind reconstruction of Theorem 3.
- 15:34  AUDIT.md final. Final report sent to the coordinator after this entry.
- 16:27  Message from the coordinator: read the new sentences F1, F2a-c, F4 in the combined version of 15:51 (tex 81486978...), compare the statements, compile once.
- 16:28  Frozen copies of the tex and of the changes file in refs/. Difference to the version of 14:40: only F1, F2a, F2b, F2c, F4 and five references.
- 16:28-16:31  F1, F2a-c derived again by hand. Sources for F4 fetched into refs/f4/ and read at the quoted places (Wilkinson, Butler, Kalinin-Sadovskaya, Cantarella-Schumacher; de la Llave 1997 at the publisher). Bibliography data at
  Crossref and Numdam. compare_statements_1551.py, compare_combined_1551.py, three runs of pdflatex: statements and proofs unchanged, no warnings.
- 16:32  check_f1_barycenter.py: exactly one zero in the disc for atoms < 1/2, none for an atom > 1/2; a second zero at 1/conj(w) outside of the disc (hence the optional wording "with |w| < 1").
- 16:33-16:38  Credit in F4. De la Llave 1997, p. 651: for analytic foliations the lemma is already in de la Llave-Marco-Moriyon 1986. That is the case of the toral automorphisms. Confirmed by Marco-Moriyon 1987, p. 320, and by
  Laureano 2411.18757, Theorem 3. So F4 needs one more sentence. The announcement of 1985 at the AMS site came as a web page, not as a pdf; deleted, not tried further. Proposed wordings compiled in a copy (compile_f4_wording/).
- 16:35-16:36  Sections 2.1 and 8 of the combined version read: right. check_changes_file_1551.py: all new wordings quoted in the changes file, and the old ones of F1, F2, F4, are the actual ones.
- 16:39  AUDIT.md, Section 12 added at the end; Sections 1-11 not touched. Verdict sent to the coordinator after this entry.
