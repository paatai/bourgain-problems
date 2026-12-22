# LOG — scout-analysis (fresh-eyes scout and constructor), 22 December 2026 (times UTC)

Protocols followed: ../../ATTACK_PROTOCOL.md, ../../EXTENSION.md. Stop time 20:00 UTC.
Writing only in this folder; downloads only in refs/.

- 05:52 Read ATTACK_PROTOCOL.md, EXTENSION.md, ATTEMPTS.md, STATE.md, the P022 example (targets/h-infinity-alpha).
- 05:55-06:05 Read all 46 pool sheets (statement, quotation, previous results, our progress) and the catalog
  entries in problems.yaml. Checked the Dec 5-11 hunt (/home/ubuntu/work/bourgain72: REPORT.md, STATE.md,
  PROGRESS.md, targets/): earlier attacks exist only for P037 (pisier-dichotomy), P068 (projection-stability),
  P178 (bbm-op1), P181 (bbm-op4), P212/P213 (bb-singular), P257 (nodal-curvature), P302 (bbz-propagator),
  P317 (pleijel-constant), P303 (candidates/qw_doubling scout), P062/P049 (lit-audits only).
- 06:05 Read the literature sweeps of this hunt that touch the pool (lit/L02, L03, L09, L10, L13, L14, L15, M2, M3,
  X1, X2). Important: the forward-citation sweep X2 (written today) already reports
  P045 RESOLVED (Kislyakov, PAMS 126 (1998)), P060 RESOLVED (Bownik-Londner 2019 + 2-line deduction),
  P162 RESOLVED (old refereed theorems), P067 RESOLVED in print (Giannopoulos-Pafis-Tziotziou survey 2025),
  P041 q = 2 answered by Pisier 1981 (q > 2 = Pisier's Conjecture 5), P168 SHEET ERROR, P049 barrier (Naor-Tao),
  P069 Q1 polyhedral case, P210 and P257 own-deduction leads. I do not duplicate these.
- 06:52 Coordinator: P014, P035, P046 taken by others. Wrote p014-idea/IDEA.md (reduction, 1 page), told the coordinator.
- 06:54 TRIAGE.md written (46 lines, top 10). Start of step 2 with P291.
- 07:09 Coordinator: P003 and P047 also taken by others (not in my plans).
- 06:55-07:12 P291: read BSSY (arXiv:1204.3927 TeX: (1.1)-(1.5), Thm 1.1-1.3, proof of Thm 1.2), DKS (arXiv:1112.3216, Remark 1.2), Hickman (1907.08131), Germain-Myerson (2104.13274, 2207.02967), Germain-Myerson-Pezzi (2508.05573), Pezzi (2603.10927), Bourgain-Demeter (1310.5244, 1205.2414), Germain survey (2306.16981). Found: DKS region R_opt fails on the square torus T^n for n = 3 and for every even n >= 4 (local mass of the kernel at rational points l/s, s | k). For n >= 6 even BSSY's counting criterion is silent, so this is not a corollary of their Theorem 1.2. Checks: p291-uniform-resolvent/check_sums.py, local_factor.py.
- 07:26 Coordinator message: P302, P168 -> dispersive scout; P408, P064, P300, P223, P062, P075, P059 -> dynamics scout. Mine after P291: P128, P089, P303, P069, P213, P049 (any order), and P018 P019 P021 P034 P037 P070 P090 P206 P317 if I get an idea. X2's remarks on P069 (polyhedral case), P213 (complexity), P041 are audited elsewhere: build on them, do not redo. Report each finished result at once; claims after 19:00 UTC can probably not be audited.
- 07:29 P291 CONSTRUCTOR.md complete (Theorem 1 square tori n = 3 and even n >= 4; Theorem 2 rational tori). Extra reading for it: DKS source (remark after the main theorem), Bourgain 1107.1129 ((0.7), (0.8), (3.8)), Germain-Rydin Myerson-Pezzi Theorem 1.2. check_limit.py confirms the limit identity of Lemma 3 numerically (n = 3, 4). Sent to the coordinator.
- 07:35 P291: added to Section 8 of CONSTRUCTOR.md the relation to Hickman's conjecture (eps = 0 impossible on these tori) and the source of r_n(k) = O(k^{n/2-1}). Proof unchanged. Next: P128.
- 07:37-07:55 P049: read the exact lemma in Bourgain's ICM 1986 text (IMU copy, refs/icm86), Stein-Stromberg 1983 (refs/steinstromberg83), Aldaz 1605.05596, Hagelstein-Nazarov-Radillo-Murguia 2610.30327 (complete), statements of Spector-Stockdale 2609.05377 and Wang-Yu-Zhang-Zhang-Zhao 2612.15441, Naor-Tao Theorem 1.4. Idea: LP duality gives weights with bounded weighted overlap; one ball changes the sum in (2.13) by at most n^{-n}, so a greedy selection with an exponential potential rounds the weights; Stein-Stromberg rule between bands of radii.
- 07:58 P049 CONSTRUCTOR.md complete: (2.13) holds with C_{1,infty}(B) in place of n log n, and this is best possible for each B. Euclidean balls: n log n -> n. General B: equivalent to improving the weak (1,1) constant (open).
- 07:59-08:28 P069: openness check (searches; Bourgain-Lindenstrauss preprint text, Saroglou-Zvavitch, Mielke-Sulz 2609.13517 read completely; Ivaki, Saroglou, Ortega-Moreno, Ortega-Moreno-Schuster searched). Nobody treats question 2 (range of all iterates) for bodies that are not polytopes. First plan (local uniqueness near the ball in the Hausdorff metric, L^p estimates) replaced by a much shorter one: the cylinder is a repelling fixed point in the connected invariant set of bodies of revolution. CONSTRUCTOR.md complete: for every n >= 3 there is a full non-periodic orbit in the range of all iterates, so question 2 has strictly more solutions than question 1 and than Pi^2 K = cK. check_cylinder.py: numerical illustration only. Deleted the two large ICM PDFs in refs/ (v2.txt kept, it is cited by P049).

**08:31–08:51 — P069, second part.** Accurate quadrature showed that √|ΠK| is convex in the slope of the profile (the earlier test that "refuted" convexity had a
quadrature error). Proof found at once: the radius of the section of ΠK at a fixed height is a supremum of linear functions of the slope. Consequences, all written in
`p069-projection-bodies/CONSTRUCTOR-2-revolution.md`: (1) for bodies of revolution in R^n, n ≥ 3, Π²K = cK only for ellipsoids and cylinders; (2) Π^kK → ball for all other
bodies of revolution; (3) question 2 answered for this class in terms of complete orbits from the cylinder to the ball. Openness check repeated for this class (NOTE.md). Checks:
`check_revolution.py/.out` (illustration only). `CONSTRUCTOR.md` (first part, in audit) was not changed. Reported to the coordinator.

**08:55–10:02 — P128 (uniqueness sets U, interpolation sets S_3).** Read ABGHV sections 0, 1.5, 4.4–5.4 (page images), Vymenets POMI 222 (text; page images of pp. 87, 88, 94, 95, 101–104, 115, 120), Vymenets Algebra i Analiz 7:4
(Math-Net.Ru, survey part). Proofs written in `p128-uniqueness-sets/CONSTRUCTOR.md`: (1) null sets in U have infinitely many points of finite Marcinkiewicz integral; (2) for E'' finite and unilateral, Blaschke and Carleson conditions on E_*, both sharp;
(3) "E'_b finite" is the exact topological condition; (4) symmetric Cantor sets. By-product: two printed examples of Vymenets (p. 102, p. 120) are wrong, and his question (p. 115) about the converse of his Theorem 2 has the answer no. `sanity_checks.py/.out`: end-to-end
test of the construction for a truncated set, Lemma 3 on random families. Reported to the coordinator.

**10:05–10:22 — P206 (reading only; stopped at the coordinator's request, P206 and P303 have their own constructors now).** Read Bourgain–Kozma (refs/bk0612192) and the public note refs/eriksson-p206/proof.tex. No result, only an idea:
with u = (f+g)/2, v = (f−g)/2 one needs disjoint spectra, |u|² + |v|² = 1 and Re(u v̄) = 0; signs of the high frequencies kL+m act as arbitrary sign multipliers on the slow variable for each fast harmonic k.

**10:22–10:33 — P128.** Hostile reread of `p128-uniqueness-sets/CONSTRUCTOR.md`: no error in a proof, six corrections of wording. They were put into the file at 10:29:18; the audit had started at 10:27, so the version of 10:00 (sha256 d29c02de…)
was restored at 10:32:02. The corrections are collected in `p128-uniqueness-sets/NOTE.md`, Section 7.

**10:31–10:42 — audit fixes P069 and P291.** Read N108 (refs/n108: paper version 4, first write-up, note G; introduction, "Dynamics", "Open problems", Theorem G2), Saroglou 1409.4347 (statements), Ortega-Moreno–Schuster 2104.11552 and Ortega-Moreno 2112.03729
(introductions), F. Dorrek's page, the Zenodo record of Chen–Feng–Li–Xi–Xu, the first pages of the OpenAI preprint; for P291 the places cited in 1107.1129, 2507.16599, 2104.13274, 2306.16981, 2508.05573v3, 2207.02967v2, 2603.10927v2, 1204.3927 (auditor's copies).
All items of `AUDIT.md` and `AUDIT-2.md` (P069) and of `AUDIT.md` (P291) are in the text, with marks, and listed at the end of each file under "Corrections after the audit". No theorem or proof was changed.
