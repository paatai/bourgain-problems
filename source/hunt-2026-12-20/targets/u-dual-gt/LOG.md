# LOG, P032 (is U* a GT space?), constructor worker, 22 December 2026

All times UTC.

- 05:51 Start. Read ATTACK_PROTOCOL.md, EXTENSION.md, the sheet, ICM 1983 text (pp. 945-951), notes c2.md and L09.md.
- 06:10 Read Kislyakov 1995 (full text extract) and Pisier, Michigan Math. J. 39 (1992) (arXiv:math/9201228v1).
- 07:20-08:35 Openness check closed. Kislyakov-Xu, Algebra i Analiz 8:4 (1996) 75-109 (refs/aa730.pdf, read pp. 75, 88-95):
  section 2.3 contains Proposition 4: for J f = (R_n f)_n (tails R_n f = sum_{k>=n} f^(k) z^k), 1<p<oo, the couple
  (J(H^p), J(U^oo)) is K-closed in (L^p(l^oo;T), L^oo(l^oo;T)). This is the unweighted case (Pietsch measures whose
  marginal on T has bounded density). No statement about GT/cotype of U*. No source read so far answers the question.
  Zlotnikov-Kislyakov 2019: no mention of U.
- Reformulation: U* GT-type statement for l^2-valued operators is equivalent to a truncation property of U-valued
  Gaussian processes (see NOTE.md).
- 09:50 NOTE.md started (sections 0-1: exact form of the question, log-loss lemma, Gaussian K-functional criterion).
  Correction to an earlier line of this log: "l^2-valued operators" is only a necessary condition for (GP) of U*, not
  equivalent to it (X = L^1 shows this for general spaces). See NOTE.md, Remark 1.
  Correction to private notes: Kislyakov 1991, Theorem 4.3.5, gives a complemented l^1 (not l^2) in C_A (x) Z.
- 10:14 NOTE.md, section 2: Theorem 1 (Pietsch measures whose circle marginal has an L^p density, p > 1), Corollary 2 (rotation-invariant
  operators) and Corollary 3 (multipliers U -> L^p, 1 <= p <= 2), with full proofs relative to Kislyakov-Xu Prop. 4.
- 10:40 NOTE.md, sections 3-4: what Theorem 1 leaves open; Proposition B (general unitary constraints: GT* constants ~ sqrt(log L));
  Problem A (the DFT case) and the one-point model, marked heuristic.
- 10:40-11:22 Numerics (scripts/gap_search.py, out/gap_*.txt): lower bounds from local search, no visible growth for n <= 24; not evidence, since a
  growth like (log n)^{1/2} cannot be seen at these sizes. Read Kislyakov 1991 Section 1.4 (disc algebra) and Kislyakov 1988 (p. 177, Theorem 5).
- 11:22 CONSTRUCTOR.md written, sha256 03745a83... (frozen since then at the coordinator's request).
- 11:28-12:10 One-point model (Pietsch measures on N* x {1}): only heuristics, no theorem.
- 12:14 BLIND.md checked line by line: correct, including the logarithmic form. Comparison in NOTE.md, Section 5.
- 12:14 Helper's lemma (lit/refs/X2/notes/c2.md, P032) checked: correct. CONSTRUCTOR-2.md written (U* with (GP) has cotype 2). Re-read at 12:22, no error found.
- 12:20 AUDIT.md read: "valid with minor fixes"; Theorem A is in print up to wording (Kislyakov-Xu 1996, p. 94, Remark; Kislyakov 1988, p. 181).
- 12:41 Numerics stopped at the coordinator's request (U, n = 32, after step 59 of 60; last ratio 1.63). Session u-dual-gap closed.
  From now on: only the question whether U* has cotype 2 (coordinator, 12:40 UTC). New claims until 19:00 UTC, status at 17:00 UTC.
- 13:25 Audit fixes entered in CONSTRUCTOR.md (sha256 2940dd4d...) and CONSTRUCTOR-2.md (sha256 78fd7ea8...). The audited versions are in audit/.
  Theorem A now has the short proof from Vinogradov's inequality. Kwapien-Pelczynski 1978 not accessible (anti-bot page), marked as not read.
