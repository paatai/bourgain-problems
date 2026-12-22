# Work log of the audit of PART1.md (22 December 2026)

14:34 UTC  frozen copy `PART1_frozen.md`, sha256 1d461515f9bf480b4db1e83a793d9df195227363131b70bf4690625f65511365
14:40      first complete pass by hand: Lemma 1, (a), Lemma 2, (b), Corollary B, remark: no error found.
           * Lemma 1: constant 1/(2π) right and best possible for max|Im Φ| (g = ±1 on the halves of the gaps).
           * (a): inf over the empty set if E_* has at most one point; convention must be said.
           * (b): Egorov is not needed. Countability: E_* = union over m of F_m = {x in E_*: t_{1/m}(x) <= eps}; E_* uncountable => some F_m infinite
             => two different points of F_m arbitrarily close => inf D_E <= 2 eps. No measurability, no semicontinuity, no perfect set.
           * Diagonal form: E_* uncountable => sequence with uniformly integrable F_{a_n}^E => (b) is a corollary of Lemma 18 of [V].
           * Cor. B: (1) and the sum over J right; X has uniformly small tails, so Lemma 2 applies to X directly.
           * Remark after Cor. B right (eps_j = 2/(j+2): P_k = 2/((k+1)(k+2))).
14:45      credit: [V] Lemma 17 (p. 116: E in S_3 => var mu_1s <= gamma (var mu_1a + var mu_2a) on the annihilator of B_E), Lemma 19 (p. 122:
           conjugate of tau = p + q, p step function), proof of Lemma 18 (pp. 120-122: tau = delta_x - delta_y). So (a) = two-point case of 17 + 19.
           [V] says nothing on uncountable sets (pp. 115-123 read again).
14:50      numerics: a1_checks (Lemma 1: identity, sign, constant, sharpness; closed form of the gap integral), a2_cantor (inequality (1), M_E, D_E -> 0
           on X, Examples 18 and 19): no bound violated. Example 18 (in S_3): D_E(b_k,b_{k+1}) -> 2 log 2. Example 19 (not in S_3): D_E(b,b*) ~ 1/(4i).
14:55      literature: [ABGHV95] 4.5 and 4.5.2 (pp. 558-559): var mu_s <= gamma(int|dmu/dm| + int|dnu/dm|) on the annihilator of J is sufficient and
           ("It is not hard to prove") necessary for E in S_3. So (a) is its case of two point masses, too. 4.9: countable sets only. Nothing on uncountable E_*.
           [Vy] of [ABGHV95] = "On the Cauchy problem for the Laplace equation in dimension two, To appear"; thesis Vymenets, Bordeaux 1994: NOT SEEN.
14:50      first full version of AUDIT.md saved. Then found: the writer has already put Theorem A into the paper (version 14:49, sha256 8e417463...), as Theorem 5 and
           Section 9, with a two-line proof of (b) (L^1 is separable). Correct, and shorter than my proof. My replacement script for the paper dropped.
           Frozen: audit/paper-versions/paper_1325_6ff48ad1.tex (audited version), paper_1449_8e417463.tex.
           One comparison of two files in /tmp was made with "git diff --no-index" (no access to the repository); from now on plain diff only.
15:00      new part of the paper checked by hand against Sections 2, 6.4, 8 of the paper: Lemma 24, proof of Theorem 5, Remark 25 (all four paragraphs),
           Proposition 26, Example 27: no error. (7/16)^3 = 0.08374 >= 1/12, 7/192 = 0.03646 >= 1/28, 2*sum (m-9/16)^-2 = 12.4 <= 16.
15:05      sources read again for Remark 25 of the paper: [ABGHV95] pp. 558-559 ((13), 4.5.1, 4.5.2), [Vy95a] pp. 115-116 (Lemma 17), 118-122 (Lemmas 18, 19, proof of 18):
           quoted correctly. [Vy95b]: introduction pp. 123-131 read, text layer of all 34 pages searched: class S (porous sets) and spectral synthesis; nothing on S_3
           with uncountable sets. It has the title of the paper "in preparation" that [Vy95a] cites as [2]. Thesis of 1994: record and abstract on theses.fr read (countable
           uniqueness sets, sufficient conditions for non-uniqueness, quantitative free interpolation; nothing on uncountable sets); the thesis itself NOT SEEN.
           Paper version 14:55 (956457...): differences to 14:49 read (wording, thesis cited, provenance): no error.
15:02      paper version 14:57 (58bfe8a9...) read, all differences to the audited version; P1 and P2 tested on a copy (each string once, 22 pages, no warning).
           SHEET-TEXT.md 6fe9c0bd... read (differences to aadb9bbd...): agrees with AUDIT.md.
           CONSTRUCTOR.md (15:00, 835af25a...) = PART1.md with F1-F5, not a Part 2; read completely: valid, one wrong reference (C1). My item 27 had the same slip, corrected.
