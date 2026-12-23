# P049 — NOTE (written before the attack)

**Statement (Bourgain, ICM 1986, p. 874; also IHES/M/86/17, Section 8).** Stein–Strömberg covering lemma:
every finite collection of balls {B_α} (translates of dilates of a symmetric convex body B in R^n) has a
subcollection B_1, …, B_N with (2.12) m(∪B_α) ≤ C m(∪B_j) and
(2.13) Σ_j m(I_j)/m(B_j^*) χ_{B_j^*} ≤ C n log n, where I_j = B_j \ (B_1 ∪ … ∪ B_{j−1}) and B_j^* is the ball with
the same centre and n-fold radius. "One might hope to improve the estimate (2.13)."

**Why this is not constant-chasing.** The question is about the order of growth in n (n log n against n, or against
a bound without n), and about whether the covering method loses anything against the maximal inequality.

**Openness check (07:40–07:56 UTC).**
- Read: Bourgain's ICM text (IMU copy), Stein–Strömberg 1983 (Lemma, Theorems 1 and 3), Aldaz arXiv:1605.05596
  (Theorems 4.1, 4.4, 4.5 and the remark after 4.4, which asks the same question), X2's entry (Naor–Tao barrier in
  general metric groups).
- Searches: "Stein–Strömberg covering lemma converse", "weak type (1,1) n log n convex body improvement 2025 2026",
  "covering lemma equivalent to weak type (1,1) linear programming duality".
- Closest: P. Hagelstein, F. Nazarov, B. Radillo-Murguia, arXiv:2610.30327 (21 October 2026): for the *uncentred*
  maximal operator of a basis, weak type (1,1) is equivalent to a covering property (LP duality). Their constants
  (selected part of the union ≥ 1/(256 γ²)) depend on the weak type constant γ, their balls are not dilated and
  there are no increments, so (2.12)–(2.13) with an absolute constant in (2.12) does not follow. The idea of using
  LP duality is theirs and must be credited.
- New bounds for Euclidean balls: Spector–Stockdale arXiv:2609.05377, Theorem 1.1 (√n log(1+n)); Wang–Yu–Zhang–
  Zhang–Zhao arXiv:2612.15441, Theorem B (absolute constant). Both unrefereed; neither says anything about (2.13).
- Nothing found that improves (2.13) for any body, or that derives (2.13) from the weak type inequality.

**Plan.** Show that (2.13) holds with the weak type (1,1) constant C_{1,∞}(B) of the centred maximal operator in
place of n log n. Then it is improved for the Euclidean ball, and for general B it is equivalent to the
improvement of the weak type inequality.
1. LP duality/minimax gives weights θ_β ∈ [0,1] for the disjoint pieces with bounded weighted overlap.
2. Obstacle: the lemma wants a sub*collection* and its true increments, not weights. Every single ball is tiny against
   its n-fold dilate (ratio n^{−n}), so a greedy selection with an exponential potential should round the weights;
   only finitely many test points (n^{O(n)}) are needed after a localization to cells.
3. Obstacle: infinitely many scales. Use the Stein–Strömberg selection rule between bands of radii [n^ℓ, n^{ℓ+1}).
