# strong-elton (P371, Bourgain-Lewko Problem 10.5): constructor log

Times are UTC (PT = UTC - 8). Worker: constructor, hunt of 20-21 December 2026.

- 2026-12-21 03:18 UTC: kickoff. Read ATTACK_PROTOCOL.md, sheets P371, P370, P369, deep status
  bourgain72/targets/sidon-union/STATUS.md (read-only), earlier NOTE files of sidon-signs, sidon-ave.
- 2026-12-21 03:58 UTC: folder created. Starting openness check (budget 45 minutes).
- 2026-12-21 04:12 UTC: openness check finished, verdict STILL OPEN.
  - BL statement re-read in arXiv full text (Problem 30 in the HTML numbering = Problem 10.5 published); identical to
    the sheet.
  - OpenAlex citers of BL (W765552506): 14 works, latest Lewko arXiv:2606.06669 (Jun 2026); same list as the Dec 5
    deep status. None addresses 10.5.
  - MathOverflow 220321 (Lewko, decomposition Sauer-Shelah): page fetched, still unanswered (site rev 2026.12.18).
    Left to Solve page mo-220321: only a mis-stated Lean version was "disproved" (degenerate S = empty set); problem
    itself open.
  - Web searches (StrongElton/partition l1; Sauer-Shelah decomposition; Elton decomposition 2026): nothing on 10.5.
    Tangential: Siyuan Li, hexagonmath 2612.04616 (20 Dec 2026, AI-generated, unrefereed) on a log loss in a
    two-parameter Gaussian Elton inequality (Naor's Question 104); not about partitions.
  - arXiv API: HTTP 429 (rate limit, shared address) on most queries; one query (Bourgain AND Lewko AND Sidon) returned
    only the two Pisier papers already known.
- 2026-12-21 04:12-05:15 UTC: first attack pass (paper only, nothing computed). Status of each item: [P] = I believe
  I have a proof, to be written in CONSTRUCTOR.md; [H] = heuristic only.
  - [P] Minimax/selection form (NOTE.md item 2): RS_gamma iff an odd selection T: cube -> K with E[eps_i T_i] >= gamma.
    Hence 10.5 is equivalent to its cube version (functions bounded by 1, degree-one coefficients >= gamma).
  - [P] Slab form (NOTE.md item 3): WLOG K = cube cut by slabs; enlarging K preserves bad certificates.
  - [P] If K = B_inf cap W^perp (W a subspace), A is beta-good iff |w_{A^c}|_1 >= beta |w_A|_1 for all w in W
    (a robust null-space property). F_2-linear (character) systems: positive, via Edmonds' matroid covering (known
    type of argument; not new).
  - [P] L1 with bounded overlap: if s_ij = int min(|x_i|,|x_j|) has sum_j s_ij <= D for every i, then a local search
    gives 4D classes, each 1/2-good. Uses only |sum c_i| >= sum|c_i| - 2 sum_{i<j} min(|c_i|,|c_j|) pointwise.
    Hypothesis is stronger than RS, so this is only a sanity case.
  - [P] Pair-conflict obstruction: if all bad sets had size 2, RS forces bounded clusters and so bounded chromatic
    number. Bad sets must be large.
  - [H] Robust blow-ups (every 1/M sub-union bad) seem incompatible with RS once M > C/gamma (cap computation).
  - [H] Rigid Kneser hypergraphs fail RS (a matching of highly correlated atoms gives a bad average).
  - [H] Entropy heuristic for a positive answer: RS limits the number of spread bad atoms through a point to about
    exp((1-gamma+beta)^2 r/2) < 2^r / r, below the LLL threshold. Clustered (sunflower) families must be handled
    separately; no proof.
