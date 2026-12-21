# LOG (coalitions-delta, P358). Times are UTC on 2026-12-21.

Entries up to "Decision" were first written in one batch at 04:04 with estimated time labels, some of which
(03:55-04:40) were later than the actual time. At 04:18 they were relabelled from file modification times (refs/
downloads 03:25-03:57, NOTE.md 04:03, LOG.md 04:04); labels marked ~ are approximate. Mathematical content unchanged.

## ~03:15-03:27 Setup and openness check
- Read ATTACK_PROTOCOL.md, P358/P359/P360 sheets, problems.yaml entries, earlier P359 work (read-only).
- Fetched BKK arXiv v1 source (refs/1409.3033.src.tgz, refs/bkk_arxiv_v1.tex, 03:25) and the ToC 2024 version
  (refs/toc_v020a004.*, 03:26). Question 2.1 in ToC reads "of size at most (1/2 - delta)n"; fixed-beta sentence in
  Section 1.
- Citers of BKK via OpenAlex and arXiv: nothing on Question 2.1 / fixed-beta (details in NOTE.md Section 3).
  Verdict OPEN.
- Normalisation of the fixed-beta question: an upper bound on E f is needed, since f = 1 has I^+_S = 0 for every S.
  I use n^{-beta} <= E f <= 1/2, matching Question 2.1.

## ~03:27-03:43 Transfer of P359 constructions
- J^+_S is monotone in S, so every P359 example is an example for (1/2 - delta)n. Minority products:
  t*(alpha, delta) >= 2^{-(1+o(1))n/(2 log2 n)}; random-lines: exp(-O(n (loglog n)^2/(log n)^2)).
- Compared with BKK's exp(-n^{1-c_delta}) for fixed delta: worse. Transfer is a qualitative improvement only for
  delta(n) -> 0 (crossover near delta ~ loglog n / log n). Not pursued further (would be constant-chasing).

## ~03:27-03:43 Heuristic obstruction analyses (not claims)
- Union bounds over coalitions for DNF-type f: fail (a single term is a cheap coalition).
- Read-once formulas / products / gadgets: the product principle preserves the ratio
  R = log(1/mu) / min_S log(1/J^+_S) of the block, so products cannot turn a block into a qualitatively better example.
- Uniform spread CNFs: by an averaging (Caro-Tuza type) argument the coalition fraction that a random-like k-CNF of
  density exp(-n^gamma) resists is at most ~ 1 - 2^{-gamma}; i.e. gamma >= log2(1/(1-a)) = 1 - log2(1+2delta) for
  a = 1/2 - delta. So random CNFs cannot give exp(-n^eps) for small eps.
- Monotone p-biased comparison (mu_p(F) >= mu_{1/2}(F)^{log2(1/p)} for up-sets, p >= 1/2) shows random coalitions have
  "efficiency" only ~1.44 (definition of efficiency in the Decision entry); subcube-like structure is what matters.

## 03:43-03:57 Literature on isoperimetric stability (fetched into refs/ at 03:43, 03:45, 03:49, 03:57)
- Kahn-Kalai math/0603218 (refs/kahn_kalai_math0603218.*): Conjecture 6(a) = CPC Conjecture 4.1(a): for every C
  there are K, delta > 0 such that every (C log(1/p), p)-optimal monotone F has R, |R| <= K log(1/m(p)),
  mu_p(F | R in S) >= (1+delta) m(p). At p = 1/2 (Russo-Margulis: m'(1/2) = I(f)) this reads:
  I(f) <= 2C mu log2(1/mu) => exists R, |R| <= K log2(1/mu), mu(f_{R->1}) >= (1+delta) mu.
- Falik-Samorodnitsky math/0512636 (refs/falik_samorodnitsky_math0512636.txt): the same conjecture at p = 1/2
  (their Conjecture 1.4, with mu <= 1/2); Prop. 1.5 handles (1+eps)-optimal f conditionally on their Conjecture 1.3.
- Keevash-Long 1703.10122 (refs/keevash_long_edgeiso_stability.txt): state Ellis's Conjecture 3.3 (general sets, any
  subcube) as open; prove the additive-excess theorem (Theorem 4).
- Keller-Lifshitz 1703.10116 (refs/keller_lifshitz_1703.10116.*): additive excess M gives DNF size 2^{2^{O(M/eps)}};
  the DNF-width conjecture (their Conjecture 1.4) is false (subcube cap dual tribes).
- KLLM 1906.05568 + JAMS version (refs/kllm_1906.05568.*, refs/kllm_jams2024_journal_version.txt): "The corresponding
  result with a similar conclusion was open even for C-optimal functions!"; their Theorem 1.5 is effective only for
  small p; concluding remarks: known uniform-measure results "substantially weaker".
- OpenAlex scan of works citing Kahn-Kalai (2019-2026) with "isoperimetric"/"stability": nothing resolves it
  (Eldan-Gross 2022 concerns vertex boundaries; a 2026 SIAM paper proves a Poincare inequality and a sharp biased
  edge-isoperimetric inequality on increasing sets, no stability). arXiv API was rate-limited (HTTP 429).
- Conclusion: the multiplicative-excess stability conjecture at p = 1/2 is open as far as I can check.

## ~03:45-04:03 Reduction idea (main line; worked out alongside the reading above)
- Monotonization (BKK p. 3, lines 410-416 of the TeX: shifting does not increase any J^+_S) reduces NEG to monotone f,
  for which J^+_S(f) = mu(f_{S->1}).
- Greedy: mu(g_{j->1}) = mu(g) + I_j(g)/2 for monotone g. If I(g) >= K mu L (L = log2(1/mu)) some coordinate gains
  >= K L/(2n) bits. Otherwise g is nearly isoperimetric and Kahn-Kalai would give a boost (1+delta) from O(L)
  coordinates. Bits needed: C log2 n. Budget check: greedy part <= (2n/K) ln(C/eta), stability part
  O(C^2 log^2 n). Finish with KKL (BKK Theorem 2.4) once mu >= n^{-eta}.
- So: Kahn-Kalai stability at p = 1/2 implies NEG, hence a negative answer to the fixed-beta question and
  t*(alpha, delta) = n^{-omega(1)}. The proof uses only boosting sets of size o(n/log n), far weaker than O(log(1/mu)).
- BKK (arXiv v1) never mention Kahn-Kalai's stability conjecture (grep: no "optimal"/"stability" hits).

## ~03:50-04:03 Attempts at an unconditional weak stability statement (all failed; recorded as obstacles)
- Needed: every monotone g with n^{-C} <= mu <= n^{-eta}, I(g) <= K mu log2(1/mu) has R with
  log2(mu(g_{R->1})/mu) >= A log2(1/mu) |R| / n (A a large constant). R = [n] achieves A = 1.
- Fourier route: picking R = y cap W (y uniform in F, W q-random) gives E[nu(x_R=1) 2^{|R|}] >= Stab_q(g)/mu^2 >=
  2^{L(1 - (K/4) log2(1/q))} with |R| ~ qn/2: efficiency <= ~2. Same as Sauer-Shelah. No good.
- Falik-Samorodnitsky Thm 1.2 gives max_i I_i >= 2 mu^{1.44 K'}/(K' L) (K' = I/(2 mu L)); single coordinates then have
  efficiency >= A only when C (K' - 1) < 1 (even under their Conjecture 1.3). The gap K' in [1 + 1/C, O(log C / a)]
  is exactly the Kahn-Kalai regime.
- BKK's Sauer-Shelah phase, monotone version: for monotone g the inner coalition only has to handle the single function
  h = g(., 1_{S_1}, 0) on A, so BKK's pigeonhole/uniformity issue disappears, and the set of good restrictions may be
  exponentially small (e^{-c gamma^2 n}) instead of n^{-O(1)}. But the fibre density of a nearly isoperimetric g on a
  random A of density rho is only mu^{Theta(rho K)} (tight for subcubes), and the recursion
  V(C) <= (1-rho)/2 + rho V(Theta(rho K C)) never makes sup_C V(C) < 1/2. Same 1/C barrier as BKK.
- Path-resampling bound: if sum_{j in A} I_j <= 2 mu then fibres over A have density >= 1/4 with probability >= mu/4;
  but this needs |A| = O(n / (K log n)). Useless for delta fixed.

## ~04:03 Decision (NOTE.md written 04:03, this log 04:04)
- Write up the reduction as a rigorous PARTIAL claim, in its sharpest form:
  (a) an unconditional equivalence: NEG at exponent C <=> nearly isoperimetric sparse monotone functions always have
      boosting sets of "efficiency" >= A for every A, where efficiency(R) = [log2(mu(g_{R->1})/mu)/log2(1/mu)] / (|R|/n);
  (b) Kahn-Kalai stability at p = 1/2 => NEG => negative answer to the fixed-beta question, t* = n^{-omega(1)};
  (c) a quantitative Kahn-Kalai form (|R| <= e^{c0 K} log2(1/mu), boost 1 + e^{-c0 K}; the exponential dependence is
      forced by dual tribes) => t*(alpha, delta) <= exp(-n^{theta(delta)}), i.e. BKK's random CNF would be
      qualitatively sharp: log log(1/t*) = Theta_delta(log n).
- Then keep looking for an unconditional piece until the time box.

## 04:04-04:07 CONSTRUCTOR.md written
- Verdict PARTIAL-CLAIM: Theorem 1 (NEG_C <=> EFF_C), Corollary 2 (KK_{1/2} => NEG_C for all C), Theorem 3
  (QKK => t* <= 2^{-n^theta}), Remarks 4-5, Lemmas A-D with proofs, auditor notes.

## 04:07-04:18 Self-audit of CONSTRUCTOR.md, novelty check, sanity script
- Re-derived every step of Lemmas A-D and the three results. Fixes: Remark 4 constant (statement said 2^{K/3-4},
  proof gives 2^{K/3-3}); Remark 4 needs delta_1 <= 1 (no loss); Lemma C cites BKK's normalisation of I_l (same as
  here) and notes that the base of "log n" only changes c.
- Precision: "equivalent for the fixed-beta question" holds for the version with an arbitrary coalition fraction a in
  place of 0.1. Added this as condition (c) of Theorem 1, with proof ((c) => NEG_C: one application of (c) with a/2
  reaches constant density, then Lemma C).
- Added Theorem 3' (any dependence Phi(K) >= K_1/delta_1 in KK_{1/2} gives a bound; doubly exponential Phi still gives
  t* <= exp(-Omega((log n)^{1+a/(8c)})), exponential gives Theorem 3). Same proof as Theorem 3.
- Novelty check (04:09): Kalai's 2014 AMS-IMU slides and blog post (refs/kalai_2014_slides_amsimu21.*,
  refs/kalai_blog_2014_influence_threshold_noise.html) list the inverse edge-isoperimetric problem ("Problem 1") next
  to the projection problems ("Problems 3, 4") without stating an implication; the blog ties Problem 1 to the
  expectation-threshold conjecture only. Recorded in CONSTRUCTOR.md Section 4. Web search found nothing else.
- check_lemmas.py (04:16; output in check_lemmas_output.txt): exact brute-force sanity checks of Lemma A (n <= 5,
  all shift steps, all S), Lemma B(a),(c) (random up-sets, n <= 6) and the dual-tribes identities of Remark 4
  (w <= 3). All pass. Not used in any proof.
- NOTE.md corrections: its time stamp, the c_delta remark, and the source for the sparse junta bound
  (Keller-Lifshitz Theorem 1.5).

## 04:18-04:25 Final checks and stop
- Remark 4 citation fixed: the O(K)-set / e^{-O(K)}-boost form is KLLM Theorem 1.4 (refs/kllm_1906.05568.txt
  l. 186-197); Bourgain's original has e^{-O(K^2)}. Re-read KLLM's description of their Theorem 1.5 (l. 209-212):
  it "applies to C log(1/p)-optimal functions when C is sufficiently small (whereas the conjecture requires an
  arbitrary constant C)". The reduction needs arbitrary C (Theorem 1 needs every factor A), so it does not help.
- Considered further unconditional routes (none worked, none claimed): (1) certificate sets R = P(x) (down-pivotal
  coordinates of a random x in g): showing they boost is the Kahn-Kalai conjecture itself; (2) self-improvement
  NEG_C => NEG_{C(1+c)} via restrictions to a random half or OR-amplification: blocked by the same pigeonhole over
  coalitions as in BKK; (3) greedy with edge-isoperimetry plus KKL: single coordinates have efficiency only
  max(1.44, O(log n / L)), so the cost from density n^{-C} exceeds n; (4) read-once monotone formulas: AND gates
  preserve efficiency, OR gates break the induction on the exponent C.
- Stopping here: the PARTIAL-CLAIM write-up is complete, and I see no route to an unconditional statement within the
  time box. Final report sent.
