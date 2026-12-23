# Log of the second audit of Theorem U and Corollary V (P185)

All times are true `date -u` times of the machine, 22 December 2026.

- 19:54 Start. Order received. Frozen copies made (sha256 checked). The folder `audit-uniform/` (first auditor) is not read.
- 19:55-20:03 First complete reading of the claim (527 lines) and of [D] (297 lines); every formula of Parts A, B, C and D recomputed by hand while reading. Protocol and sheet P185 read.
- 20:03-20:05 u1_weyl_sup.py, u1b_growth.py: global suprema of the single and iterated sums (Part A). Bounded; increments of S2/q per unit of log q go to 0.
- 20:05-20:10 u2_cell.c, u2_run.py: exact cell matrices against the model of the case q = 1. (Two bugs of mine on the way: overflow of llrintl for kappa/pi > 1/2, and an endless loop for q = 1; both repaired before the table u2_s2.5.txt was made.) Relative error about 5 sqrt(eta) for all q from 3 to 1009.
- 20:11-20:18 u3_lyap.c, u3_run.py: L/L_* and density of states for 10 fractions, eta = 1.05e-3, s = 2.5 and 5 (u3_eta1e-3.txt).
- 20:10-20:19 Second reading of Parts A, B, C with all formulas (while the table u3 was running); 20:20-20:26 of Part D.
- 20:20-20:22 u5_counting.py: Fact 1.1, Lemmas 1.2 and 1.3 by brute force (first version mixed the two expansions of p/q; repaired).
- 20:21-20:26 u4_scan.py: 100 random p/q of the class per line, s = 2.5, 5, 10 at eta = 1e-3 (the first run for s = 5 used the wrong range of varrho for q = 1 and was discarded). Large deviations only for varrho near rho/2; followed for eta -> 0 by hand (20:26): they disappear for all q.
- 20:22-20:23 u6_identities.py: Lemma C.4, Lemma C.3 (exact rational phases), Lemma C.5.
- 20:23 u7_block.py: Lemma C.1 with a full grid of x.
- 20:24-20:28 u8_matched.py: comparison of p/q with a partner for q = 1. At eta = 1e-3 no correlation; a self test with q = 1 against q = 1 shows that eta = 1e-3 is too large for this comparison; repeated with eta = 1e-5.
- 20:27 Second reading of [D], Sections 2 to 5, for hidden dependence on q.
- 20:28 u1c_single.py: single sums for q up to 669297. Report started (Section 1, Parts A and B).
- 20:28 First verdict on Parts A and B sent to the coordinator.
- 20:27-20:29 u8_matched.py at eta = 1e-5: correlation 0.98 between p/q and the partner with q = 1.
- 20:29-20:31 Literature search (web), short: nothing found on almost every frequency at small coupling. Read: Han-Schlag arXiv:2309.03423, Theorem 1.7 and the remarks after it; introduction of arXiv:2611.18320.
- 20:29-20:30 u2_run.py for q = 4181 to 98924.
- 20:30-20:31 u9_random_alpha.py: random alpha with a_{k+1} >= 1000.
- 20:35-20:39 Third reading of Parts A to D and of [D] (to write the report with exact references); report: Sections 1 to 4 written.
- 20:38-20:39 Two more web searches: nothing new found.
- 20:37-20:41 u9_random_alpha.py with a_{k+1} >= 30000 (a first run of 20:31 with too many sites was stopped at 20:36 and repeated with a bound for the number of sites).
- 20:41 u10_eta_to_0.py started (large deviations at s = 10 followed for eta -> 0; before only printed by hand at 20:26).
- 20:41-20:43 u10_eta_to_0.py: at s = 10 the deviations go to 0 for eta -> 0 for all q (q up to 987); at eta = 1e-3 there are two groups of values.
- 20:43-20:46 u11_overlap.py, u12_collapse.py: explanation of the two groups. For overlapping resonances the values depend on c = r h/q mod 1 (this is 0 for q = 1), not only on chi'. As functions of c the values for q up to 1000 follow the curve of small q; no growth with q. No consequence for the proof; a remark for Part E.6 of the text.
- 20:47-20:49 Report: Sections 5 to 12 written.
- 20:48 u12_collapse.py for eta = 1e-4 and 3e-5 started.
- 20:49 Message of the coordinator: new task (comparison of the printed paper) after the final verdict.
- 20:50 Report proofread, numbers compared with the output files, status set to FINAL.
- 20:50 Final verdict sent to the coordinator. Comparison of the printed paper started.
- 20:50-21:04 Paper v1 read completely, Sections 1 to 11; compared with 6255fc04, with [D] and with the companion paper (statements that are cited). Sources of two credits opened: Fiedler, Jurkat, Koerner (Theorem 6) and Cellarosi, Selk (abstract, introduction, Section 9).
- 21:05 u12_collapse.py for s = 4.13, u13_paper_outlier.py (the case 8/13).
- 21:07 PAPER-V1-CHECK.md, first form. 21:08 Every OLD text occurs exactly once in version 1 and in [LB].
- 21:08-21:12 Statements compared once more with Theorem U, Lemma 5.1, Corollary V. Working copies of the paper of 21:07 (3c299914), 21:09 (078e11e6) and 21:11:43 (d65c6849) compared with version 1. u14_dos_scan.py, u15 (rerun of the author's test_cell_uniform.py), u16_chi0.py.
- 21:13 State of 21:12:41 (7d7107a0) compared: one sentence more (25/32), confirmed with u3_lyap (u17). PAPER-V1-CHECK.md final.
- 21:14 Result of the comparison (verdict, OLD/NEW texts, sentence for the Provenance) sent to the coordinator.
