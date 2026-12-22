# Working notes: comparison of the LaTeX paper v8 (096c55ee...) with the audited texts
18:40  files pinned: read_v8.tex 096c55ee, read_v8.pdf 1c512d8b, old_ca6efcbc.tex (last version read by me), diff_old_v8.txt
18:55  Section 10 (all) compared with PART2.md and re-derived: Lemmas 30-37, 39, end of proof: OK, constants 2 instead of 8 in m(Q) correct.
       Lemma 38 Step 3(iii), Step 4 = LEMMA9-SECOND-PROOF.md: OK. Remark 40 OK. Section 11, Remarks 41, 42 re-derived: OK. Example 21 second half OK. Remark 26 OK.
       Provenance: (1) "changes ... concern only the presentation" not exact (one remark was false); (2) "at the end of Lemma 38" -> "in the proof of";
       (3) "fourth agent checked the proof in Section 10 line by line": evidence? CHECK-GEOMETRIC-FORM.md excludes Theorem C; (4) two \gate lines still open.
       Open: sources for the new citations (GAFA 1.5.2 p.540, Theorem 1, p.532, 4.5 + 4.5.2 as "if and only if").
19:0x  Sources compared with the page images: GAFA p. 540 (1.5.2: Carl = |E|=0 and sum |l| log(1/|l|) < oo; Corollary Carl cap U = empty) OK;
       p. 530 (C^1(E) = restrictions of real C^1(T) functions; S = pairs (u|E, D_n u|E) fill C^1(E) x C(E)), p. 533 Theorem 1 (S = Por) OK; p. 532 "much more delicate" (0.3.3) OK;
       p. 558 (13), 4.5 and p. 559, 4.5.2: for |E| = 0 the inequality (13) for all pairs in M x M with T_mu - T~_nu in J^perp is sufficient, and (4.5.2) necessary: Remark 27 "if and only if" OK;
       Vymenets p. 116 Lemma 17, (5.6): necessity with proof OK.
       Writer's log PROOF-SOURCES-v8.md: "Sections 10.1-10.6 ... Lemmas 30-37 | S. I read it line by line against P2 and derived the constants again"; for Lemma 38 (rest), Lemma 39 and the end only "S" -> ask for confirmation (K4).
       next-noU/ (built 18:45) has the same tex 096c55ee.
19:05  v8_checks.py (1)-(7): formulas of Step 3(iii) and Step 4 confirmed with 28-40 digits; constants of Remark 26, 41, 42, Section 11(a), (b) and Example 21 confirmed. 2 min 15 s on one core.
       Mechanical: no undefined or multiply defined labels, no warning in the log, 34 pages, no e-mail address or affiliation, no non-ASCII character, two \gate lines (both in Provenance).
       First agent's check of the geometric form: PART2-RESPONSE.md (17:18 UTC): "I have checked GEOMETRIC-FORM.md and found no error" -> the sentence in Provenance is right.
       Draft of the verdict: mathematics right; required: K1 (gate on me), K2 (gate on the reconstructions), K3 (accuracy about my audit), K4 (confirmation by the writer); wording: K5.
       Next: second reading of 10.1-10.5 (lines 866-1150) with fresh eyes, then Section 9 of the report, then the message.
