# siegel-caps: LOCKED NOTE (coordinator, 2026-12-05 13:50 PT). Workers: do not edit; write your own files.

## 1. Problem (citation)
J. Bourgain, C. Demeter, "Three applications of the Siegel mass formula", GAFA Seminar 2017-2019, LNM 2256 (2020)
99-111, arXiv:1811.12828 (TeX /agent/work/arxiv/txt/1811.12828v2.txt), Sec. 4, eq. (11): "It seems reasonable to
conjecture that for n >= 3
 |{(x^1,...,x^{n-1}) in (Z^n)^{n-1} : |x^i|^2 = lambda, |x^i - x^j| < lambda^{1/(2(n-1))} for i != j}|
     <~_eps lambda^{(n-2)/2 + eps}.  We next prove this conjecture for n = 4."
Known: n = 3 (Bourgain-Rudnick-Sarnak 2017), n = 4 (Bourgain-Demeter 2020). Open for n >= 5 (targets/siegel-caps/
STATUS.md; no paper proves/claims/restates n >= 5 through Dec 5 2026; trivial bound for n = 5: lambda^{7/4+eps}).

## 2. Target claims (CLAIM until audited)
C1 The conjecture holds for n = 5: #{4-tuples on |x|^2 = lambda in Z^5, pairwise within lambda^{1/8}} <~ lambda^{3/2+eps}.
   Candidate proof: STATUS.md Sec. 6 (Gram reduction; Siegel mass formula upper bound; Bourgain-Demeter IMRN 2015
   local-density bound (Prop. 'divisorcasefived' / Props 4.1-4.2) for 4x4 Gram matrices represented by I_5; NEW core
   lemma: away from a bad plane, the gcd summed over the last Gram column is <~ rho^6 g_2(M) d(det M) (dual-lattice
   character count + Banaszczyk transference); row switching; degenerate tuples via Siegel with m = n+2 and a lattice
   volume argument).
C2 Short alternative proof of n = 4 (STATUS.md Sec. 7) -- consistency check of the core lemma.
C3 (stretch) averaged-over-lambda version for all n; n = 6.

## 3. Load-bearing checks
L1 Exact statement and hypotheses of the Siegel mass formula upper bound used (I_n genus vs class; m = n-1, n, n+1,
   n+2 regimes; constants uniform in the Gram matrix); exact statements of BD IMRN 2015 Props 4.1-4.2 including p = 2
   (only sketched there -- if that has a gap it also affects the published n = 4 proof: flag, do not hide).
L2 The core lemma (statement, proof, uniformity; Banaszczyk's transference theorem exact form).
L3 The row-switching argument (bad planes of the three row choices meet only at degenerate configurations).
L4 Degenerate tuples (coincident points, rank-deficient tuples) and the m = n+2 extension.
L5 The final divisor sums and exponent bookkeeping (target lambda^{3/2+eps} = rho^{12+eps}, rho = lambda^{1/8}).

## 4. Forbidden / false routes
- BD's CRT counting for n = 4 transplanted to n = 5 overshoots (rho^16 vs rho^12): do not use it.
- Numerics (exact counts for moderate lambda) are evidence only.

## 5. Claim ledger
- C1: CLAIM (unverified candidate proof; numerics consistent). C2: CLAIM.
