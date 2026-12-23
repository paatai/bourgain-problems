# Status batch NT2 (number theory, part 2): 67 problems

Written 2026-12-05 by the status worker (role: prompts/STATUS_BATCH.md; rules: PROTOCOL.md).
Input: /agent/work/status_lists/NT2.md. Problem names and quotes of the original statements are taken from
CATALOG.md. Where a deep-status file exists, its verdict is copied with a pointer.

Conventions.
- arXiv ids are given as arXiv:YYMM.NNNNN. "S2 citers of X" means the Semantic Scholar citations API list
  for X; I read the titles and, where relevant, the abstracts.
- Search strings in backticks are arXiv API `search_query` strings (sorted by submission date).
- Quotation marks contain verbatim text only, from TeX sources, arXiv abstracts or full texts that I read.
  Mathematics inside quotes has been transcribed from TeX to plain text.
- "Unrefereed" marks preprints whose claims I did not verify line by line.
- Attackability (1-5) is given for STILL OPEN and PARTIALLY SOLVED. It rates whether the problem is precise
  and checkable, and whether a genuinely new partial result is plausible in about 30 hours.

Counts: SOLVED 6, PARTIALLY SOLVED 12, STILL OPEN 48, UNCLEAR 1, EXCLUDED-OWNER 0 (total 67).

## Summary table

| Problem # | short name | verdict | key citation | attackability |
|---|---|---|---|---|
| P288 | Minimal spacing of lattice points on S^2 | STILL OPEN | BRS arXiv:1204.0134; Sun-Zhao arXiv:2609.13894 (almost all n) | 1 |
| P289 | Covering radius N^{-1/2+o(1)} on S^2 | STILL OPEN | BRS arXiv:1606.05880; Burrin-Groebner arXiv:2502.17678 | 1 |
| P290 | BRS Poisson number variance in caps | PARTIALLY SOLVED | Humphries-Radziwill arXiv:1910.01360; Lutsko arXiv:2402.12822 | 1 |
| P292 | Uniform resolvent region on T^n | PARTIALLY SOLVED | Hickman arXiv:1907.08131; Germain-Myerson arXiv:2104.13274 | 2 |
| P295 | Kenyon's Hall-type question for rationals | STILL OPEN | targets/kenyon-hall/STATUS.md | 2 |
| P296 | Best exponent of h, shifted algebraic relations | STILL OPEN | BGKS arXiv:1210.6429 | 3 |
| P297 | Which (d, nu) admit relations for every sigma | PARTIALLY SOLVED | Drungilas-Dubickas, Axioms 15 (2026) 765 | 4 |
| P298 | Karatsuba's short Kloosterman claim | STILL OPEN | Bourgain-Garaev arXiv:1211.4184 | 1 |
| P299 | PNT for monotone Boolean functions | STILL OPEN | targets/monotone-pnt/STATUS.md | 5 |
| P301 | Schroedinger observability on T^n, L^infty potential | STILL OPEN; revised 22 December 2026: PARTIALLY SOLVED | Bourgain, LNM 2116 (2014) 97-105 (n = 3); Burq-Zhu arXiv:2509.23965 | 1 |
| P303 | Eigenvalue doubling, 2D quantum walks | STILL OPEN | targets/candidates/qw_doubling/SCOUT.md | 2 |
| P304 | Angular equidistribution vs nodal count on T^2 | STILL OPEN | Buckley-Wigman arXiv:1511.04382 | 2 |
| P305 | Subexponential bound for unit equations | STILL OPEN | Evertse-Gyory-Stewart arXiv:1806.00355 | 1 |
| P306 | Deterministic random wave model beyond tori | STILL OPEN | Abert-Bergeron-Le Masson arXiv:1810.05601 | 1 |
| P310 | Thin hypotenuses: level beyond 7/24, delta_0 | PARTIALLY SOLVED | Ehrman arXiv:1605.05265 | 2 |
| P315 | Nodal intersections with curved curves >> lambda | STILL OPEN | Bourgain-Rudnick arXiv:1308.4247 | 2 |
| P320 | Relax #S h > p^{1/2+delta} in double character sums | STILL OPEN | BKS arXiv:1308.4803 | 1 |
| P321 | Legendre sums of quadratics, root finding below p^{1/2} | STILL OPEN | BKS arXiv:1308.4803 | 1 |
| P326 | McMullen's Arithmetic Chaos | STILL OPEN | BK IV arXiv:1310.7190; Kadyrov et al. arXiv:2610.16530 | 1 |
| P327 | Local-global conjecture for traces | STILL OPEN | Rickards-Stange arXiv:2401.01860 | 3 |
| P328 | Additive energy of SL_2(Z) | STILL OPEN | targets/sl2-energy/STATUS.md | 4 |
| P331 | Bounded partial quotients with small unit, full alpha range | STILL OPEN | Bourgain arXiv:1311.5909 | 2 |
| P332 | Hooley's Pell conjecture, alpha > 1/2 | STILL OPEN | Xi arXiv:1704.04916 | 2 |
| P333 | Short Kloosterman sums, square moduli | STILL OPEN | Bourgain arXiv:1311.5911; Xi arXiv:1704.04916 | 2 |
| P335 | Sum-free multiplicative subgroups: p^{1/3} vs q^{3/4} | STILL OPEN | Alon-Bourgain GAFA 24 (2014) | 2 |
| P336 | Prime divisors of A(xi): 1/phi(d) heuristic | STILL OPEN | Alon-Bourgain GAFA 24 (2014) | 3 |
| P337 | Hamilton cycles in subgroups vs x+y=1 | PARTIALLY SOLVED | Glock-Munha Correia-Sudakov arXiv:2303.05356 | 1 |
| P340 | Niederreiter (A=3) and Hensley (A=2) | STILL OPEN | Zhang arXiv:2605.02518; Shkredov arXiv:2603.14116 | 1 |
| P341 | Selberg's eigenvalue conjecture | STILL OPEN | Kim-Sarnak 2003; Grimmelt-Merikoski arXiv:2505.00493 | 1 |
| P347 | Asymptotic for the 3+3 system of k-th powers | STILL OPEN | Browning-Heath-Brown math/0509152 | 1 |
| P348 | Finitary Hasse principle for general curves | STILL OPEN | Im-Larsen arXiv:1902.04011 | 2 |
| P349 | Infinitely many fundamental Markov geodesics | STILL OPEN | BK III arXiv:1610.07260 | 1 |
| P351 | Average class number of real quadratic fields | STILL OPEN | BK II arXiv:1406.1366; Dousselin arXiv:2408.01401 | 1 |
| P352 | Sharp 8th/10th moments, first spacing problem | STILL OPEN | Bourgain arXiv:1406.7862 | 2 |
| P354 | Second spacing problem behind 13/84 | STILL OPEN | Bourgain arXiv:1408.5794; Tao-Trudgian-Yang arXiv:2501.16779 | 1 |
| P356 | l^2 decoupling for curves up to n(n+1) | SOLVED | Bourgain-Demeter-Guth, Ann. Math. 184 (2016) | n/a |
| P357 | (4n-2,4n-2,1/2,m) decoupling, moment curve | PARTIALLY SOLVED | Jung arXiv:2011.10539; Guth-Maldague arXiv:2206.01574; Glidewell arXiv:2605.27065 | 2 |
| P360 | Random-restriction Claim D above 2^{-n/k} | STILL OPEN | Bourgain-Kahn-Kalai arXiv:1409.3033 | 3 |
| P364 | Bombieri-Bourgain curves: bounded rank, Runge | STILL OPEN | Bombieri-Bourgain IMRN 2015 | 2 |
| P366 | Lubotzky: SU(d) generators with uniform gap | SOLVED | arXiv:2609.01605 (unrefereed); Baer-Haah arXiv:2607.20919 | n/a |
| P373 | First-spacing estimate for the unperturbed cone | PARTIALLY SOLVED | Li-Yang arXiv:2308.14859 | 2 |
| P375 | Markoff strong approximation for every prime | PARTIALLY SOLVED | Chen (Ann. Math. 2024); Eddy et al. arXiv:2308.07579; Brown arXiv:2401.00630 | 2 |
| P376 | Markoff mod-p graphs are expanders | STILL OPEN | Ma-Yang-Yang arXiv:2608.07880 | 1 |
| P377 | Strong approximation for Markoff-type surfaces | STILL OPEN | BGS arXiv:1505.06411 | 2 |
| P378 | Frobenius (Markov) uniqueness | STILL OPEN | Tan-Zhang arXiv:2611.01007 | 1 |
| P379 | Chang-Poonen-type hypothesis | STILL OPEN | BGS arXiv:1505.06411, arXiv:1607.01530 | 1 |
| P383 | BD decoupling conjecture for M_{2,k} | SOLVED | Guo-Zhang arXiv:1804.02488 (Invent. Math. 218 (2019)) | n/a |
| P386 | Asymptotic Waring threshold G~(k) = k+1 | STILL OPEN | Bourgain arXiv:1601.08173 | 1 |
| P387 | Large k (depending on N) in Vinogradov-type estimates | UNCLEAR | Bourgain arXiv:1601.08173 | 1 |
| P388 | Optimal Parsell-Vinogradov mean values | SOLVED | Guo-Zhang arXiv:1804.02488; Guo-Zorin-Kranich arXiv:1811.02207 | n/a |
| P389 | Quantitative Oppenheim, one-parameter diagonal | STILL OPEN | Bourgain arXiv:1604.02087 | 3 |
| P390 | Small gaps for alpha m^2+n^2, all quadratic alpha | SOLVED | Carmon arXiv:1612.00382 (Israel J. Math. 223 (2017)) | n/a |
| P391 | Arbitrarily large gaps for Diophantine alpha | STILL OPEN | Aistleitner-Blomer-Radziwill arXiv:1809.07881; Altman-Chase arXiv:2210.17466 | 2 |
| P393 | Linnik's conjecture for shrinking regions | STILL OPEN | Humphries-Radziwill arXiv:1910.01360; Burrin-Groebner arXiv:2502.17678 | 1 |
| P394 | Gaps between sums of two squares << n^eps | STILL OPEN | Kalmynin-Konyagin arXiv:1906.09100 | 1 |
| P395 | Sharp exponent, Bourgain-Chang nonlinear Roth | STILL OPEN | Lewko arXiv:2604.27501 (delta = 1/4) | 3 |
| P396 | Questions 1 and 1' (general polynomial pairs) | SOLVED | Peluse; Dong-Li-Sawin arXiv:1709.00080 | n/a |
| P406 | BW II Proposition 3 for the perturbed phase | STILL OPEN | Bourgain-Watt arXiv:1709.04340 (withdrawn) | 1 |
| P407 | BW II: regime eta < 1/K | STILL OPEN | Bourgain-Watt arXiv:1709.04340 (withdrawn) | 1 |
| P408 | Dimension-free discrete maximal bounds for B^q | PARTIALLY SOLVED | Mao arXiv:2609.10083; Kosz-Niksinski-Wrobel arXiv:2604.15844 | 2 |
| P414 | Rudin's conjecture and k-th power analogue | STILL OPEN | targets/kth-powers-ap/STATUS.md; Croot-Mao-Yip arXiv:2603.14654 | 1 |
| P415 | Refined Rudin: 24n+1 maximizes squares | STILL OPEN | Bombieri-Granville-Pintz 1992; Gonzalez-Jimenez-Xarles arXiv:1301.5122 | 2 |
| P416 | Lower the exponent of d(q) (Bourgain-Demeter) | PARTIALLY SOLVED | targets/kth-powers-ap/STATUS.md (Konyagin-Steger 1994; Letendre arXiv:1810.11436) | 4 |
| P417 | Siegel-mass cap conjecture, n >= 5 | STILL OPEN | targets/siegel-caps/STATUS.md; Demeter arXiv:2611.29806 | 4 |
| P419 | Multiplier estimates (eq:49) for q-balls | PARTIALLY SOLVED | Mao arXiv:2609.10083; Jin-Su arXiv:2609.08433 | 3 |
| P428 | Partially complete exponential sums, P = m_1^2 m_2 | STILL OPEN | BMSW arXiv:2209.07358 (Forum Math. Pi 11 (2023)) | 2 |
| P429 | Sharp multi-parameter Vinogradov via decoupling | PARTIALLY SOLVED | Guo-Zorin-Kranich arXiv:1811.02207 (Adv. Math. 360 (2020)) | 2 |

## Entries

### P288 Minimal spacing of lattice points on the sphere is N^{-1+o(1)} (AX1-071) -- STATUS: STILL OPEN
- Evidence: Bourgain-Rudnick-Sarnak (BRS), arXiv:1204.0134 (Contemp. Math. 661 (2016)), conjecture conj: minimal
  spacing. The lower bound is trivial. The upper bound follows from Linnik's microsquare conjecture and is known
  only for almost all n:
  - BRS Corollary 1.8.
  - Wooley, IMRN 2014 (arXiv:1302.1454): a microsquare of size (log n)^{1+eps} for almost all n.
  - Sun-Zhao, arXiv:2609.13894 (Sep 2026): almost all n are x^2+y^2+z^2 with 1 <= z < sqrt(log n) Psi(n), for any
    Psi -> infinity, and this scale is optimal.
  No result exists for individual n.
- Searches done: `abs:Linnik AND abs:"three squares"`; `abs:"microsquare" OR abs:"mini-square" OR
  abs:"minisquare"`; `abs:"minimal spacing" AND abs:"lattice points"` (0 hits); S2 citers of arXiv:1204.0134 (45)
  and arXiv:1910.01360 (17).
- Most recent source confirming openness: Sun-Zhao 2026 proves only the almost-all statement. Abstract: "This
  improves Wooley's bound, and we show that the result is best possible." BRS on the individual-n upper bound: "It
  is the upper bound that appears difficult even assuming GRH."
- Attackability: 1. The individual-n case is beyond GRH-level technology.

### P289 Covering radius of lattice points on the sphere is N^{-1/2+o(1)} (AX1-072, AX3-034, LD-020 part, MEM-016 part) -- STATUS: STILL OPEN
- Evidence:
  - BRS, arXiv:1606.05880 (Bull. Iranian Math. Soc. 43 (2017)): covering exponent 2 conditionally on the
    generalized Lindeloef hypothesis (catalog note: Corollary 1.10).
  - Humphries-Radziwill, arXiv:1910.01360 (CPAM 75 (2022)): the abstract lists consequences for "the covering
    radius of the sphere".
  - Burrin-Groebner, arXiv:2502.17678 (v2 Jul 2026): for primitive square-level Linnik sets, "pointwise
    equidistribution down to R >> n^{-1/4+o(1)}", plus applications to covering.
  - The S^3 analogue is conditional (Browning-Kumaraswamy-Steiner, arXiv:1609.06097: twisted Linnik implies the
    optimal covering exponent for S^3).
  - No proof of N^{-1/2+o(1)} exists, even conditionally.
- Searches done: `abs:"covering radius" AND abs:sphere AND abs:lattice`; `abs:"covering exponent"`; S2 citers of
  arXiv:1204.0134 and arXiv:1910.01360.
- Most recent source confirming openness: Burrin-Groebner 2026 (v2) reach only R >> n^{-1/4+o(1)} pointwise. The
  conjecture is BRS's: "Based on this we conjecture the following, though admittedly with much less evidence than
  the previous conjectures."
- Attackability: 1.

### P290 BRS Poisson number variance in shrinking caps/annuli (AX3-033, LD-020, MEM-016) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Humphries-Radziwill, arXiv:1910.01360 (CPAM 2022), asymptotic variance for thin random annuli: "This
    partially resolves a conjecture of Bourgain, Rudnick, and Sarnak."
  - Shubin, arXiv:2108.00726: an upper bound of the conjectured order, under GRH.
  - Lutsko, arXiv:2402.12822 (v2 Jul 2026): an unconditional upper bound of the conjectured order after averaging
    over n.
  - Burrin-Groebner, arXiv:2502.17678: an unconditional variance estimate for primitive square-level Linnik sets.
- What remains: the asymptotic (Poisson) variance for individual n, for caps (balls) over the whole range
  N^{-1+eps} << sigma << N^{-eps}.
- Searches done: `abs:"number variance" AND abs:sphere`; `abs:"small scale equidistribution" AND abs:sphere`; S2
  citers of arXiv:1910.01360 and arXiv:2402.12822; Lutsko's TeX source read.
- Most recent source confirming openness: Lutsko 2026 (v2), introduction: "Although the full conjecture remains out
  of reach", and "The regime sigma(Omega_n) ≍ n^{-eps} remains open and, as they observed, is equivalent to the
  Lindelöf hypothesis for a family of L-functions."
- Attackability: 1.

### P292 Further improvement of the uniform resolvent region on the flat torus (AX1-074) -- STATUS: PARTIALLY SOLVED
- Update of 22 December 2026: the "best known" region below is out of date. Best known: abs(mu) >= lambda^{-1/2+kappa}
  for n = 3 (Germain, Rydin Myerson, Pezzi, arXiv:2508.05573, with the criterion of Bourgain, Shao, Sogge, Yao) and
  abs(mu) >= lambda^{-(3n-4)/(5n-4)+kappa} for n >= 4 (Germain, Rydin Myerson, arXiv:2104.13274); see the sheet.
- Evidence:
  - Bourgain-Shao-Sogge-Yao, arXiv:1204.3927: exponent eps_n -> 0.
  - Hickman, arXiv:1907.08131: uniform resolvent bound on T^n for every n >= 3 in the region
    |mu| >= lambda^{-1/3+eps}, and lambda^{-beta_n+eps} with beta_n = 1/3 + (n/3)/(21n^2-n-24) (checked in the TeX
    source). So the exponent no longer tends to 0.
  - Germain-Myerson, arXiv:2104.13274: "We formulate a conjecture, and partially prove it." This is the spectral
    projector conjecture behind the resolvent problem.
  - Pezzi, arXiv:2405.02746 (J. Geom. Anal. 2025) and arXiv:2603.10927 (2026); Germain-Myerson-Pezzi,
    arXiv:2508.05573 (Ars Inveniendi Analytica 2026): further sharp cases.
- What remains: the optimal exponent (the largest alpha with eps(lambda) = lambda^{-alpha}), which is tied to the
  Germain-Myerson conjecture.
- Searches done: S2 citers of arXiv:1907.08131; S2 citers of arXiv:1204.3927 filtered by torus|tori|resolvent;
  `abs:resolvent AND (abs:torus OR abs:tori) AND abs:uniform`; Hickman's TeX source read.
- Most recent source confirming openness: Germain-Myerson-Pezzi 2026 abstract: "For the three-dimensional torus we
  prove new cases of a previous conjecture of the first two authors concerning the size of these norms".
- Attackability: 2. The problem is precise, but the area is active and competitive, and the natural next steps need
  new lattice-point input.

### P295 Kenyon's question: a Hall-type theorem for rationals (PL-035, AX1-079, AX1-080, ZD-031) -- STATUS: STILL OPEN
- Evidence: verdict copied from targets/kenyon-hall/STATUS.md ("STILL OPEN (every formulation)").
  - No bounded-summand result with bounded partial quotients exists for any infinite family of q.
  - Two 2026 Zaremba claims bear only on single numerators: Shkredov, arXiv:2603.14116, and Zhang,
    arXiv:2605.02518. Both are unrefereed. Neither mentions sums or Kenyon.
  - The Lucas conjecture (ANZIAM J. 45(E) (2004)) is an independent formulation, still open.
- Searches done: see the deep-status file. This batch also ran `abs:Zaremba AND abs:conjecture` (37 hits) and read
  the Zhang TeX source.
- Most recent source confirming openness: Bourgain, MSRI Publ. 61 (2014), p. 19, as quoted in the deep-status file:
  "While we are not able to contribute directly to this question".
- Attackability: 2 (Zaremba-level difficulty for formulation (a)).

### P296 Best possible exponent of h for multiplicative relations among shifted algebraic numbers (AX1-081) -- STATUS: STILL OPEN
- Evidence:
  - Bourgain-Garaev-Konyagin-Shparlinski (BGKS), arXiv:1210.6429 (J. Anal. Math. 124 (2014)), Theorem: M_nu(h,
    sigma) <= h^{nu-d+1} exp(O(log h / log log h)).
  - Lower bounds come from padding one relation of length nu_0 (catalog note).
  - Follow-up work studies lengths and existence, not the counting exponent: Dubickas-Sha, arXiv:1608.05458;
    Andersson, arXiv:1606.02524; Drungilas-Dubickas, Axioms 15 (2026) 765.
  - None of the 31 S2 citers of BGKS addresses the exponent of h.
- Searches done: S2 citers of arXiv:1210.6429 (31); `abs:"multiplicatively dependent" AND abs:shifted`;
  `au:Dubickas AND abs:"multiplicative"`; full text of Drungilas-Dubickas 2026 read.
- Most recent source confirming openness: the original remark (BGKS 2014): "It is certainly interesting to find best
  possible value of the exponent of h in Theorem". No later paper treats it.
- Attackability: 3. The problem is elementary and precise, and d = 2 (factorizations in quadratic orders) is
  numerically testable. A sharp exponent for d = 2, nu = 3 looks plausible.

### P297 For which (d, nu) does every algebraic sigma of degree d admit a nontrivial relation with positive integer shifts? (AX1-082) -- STATUS: PARTIALLY SOLVED
- Evidence: Drungilas-Dubickas, "Multiplicative Dependence of Shifted Quadratic and Cubic Algebraic Numbers",
  Axioms 15 (2026) 765 (published 13 Oct 2026; full text read).
  - Theorem 1: every quadratic algebraic number satisfies (alpha+x_1)(alpha+x_2)(alpha+x_3) =
    (alpha+y_1)(alpha+y_2)(alpha+y_3) with all shifts > P, for every P, with infinitely many such sextuples. So
    for d = 2 the answer is exactly nu >= 3 (nu >= d+1 is necessary).
  - Cubic case: relations of length 8 with rational shifts for every cubic; the integer-shift length of 2^{1/3} is
    exactly eight.
  - Lower bound ell(alpha, Z) >= 2d+2 for non-integral alpha, recorded there from their [1].
- What remains: every d >= 3 with integer shifts, e.g. whether nu = 4 works for every cubic sigma. Also the general
  question whether every algebraic number is Z_0-dependent.
- Searches done: S2 citers of arXiv:1210.6429; `au:Dubickas AND abs:"multiplicative"`; `abs:"multiplicatively
  dependent" AND abs:shifted`; web search for 2025-2026 work on multiplicative dependence of shifted algebraic
  numbers (this found the Axioms paper, whose full text I read).
- Most recent source confirming openness: Drungilas-Dubickas 2026: "Our results address quantitative questions in
  degrees two and three but do not resolve that general question."
- Attackability: 4. The problem is elementary and precise, with cheap numerics (search for split cubic products
  differing by a multiple of the minimal polynomial). A theorem for all cubics (some fixed nu with integer
  shifts), or a local obstruction for nu = 4, is a plausible 30-hour result.

### P298 Karatsuba's claimed short Kloosterman bound N/(log N)^{1-eps} for p^eps < N < p^{4/7} (AX1-083, AX2-026) -- STATUS: STILL OPEN
- Evidence:
  - Bourgain-Garaev, arXiv:1211.4184 (Izv. Math. 78 (2014)): a saving of about (log log p)^3 log p/(log N)^{3/2}.
    They say of the Karatsuba claim (Math. Notes 88 (2010)): "but the proof given there is in doubt."
  - Korolev (Math. Notes 100 (2016); Sb. Math. 2022, "Vinogradov's sieve and an estimate for an incomplete
    Kloosterman sum") refines the method for very short sums. Neither abstract, which I checked on mathnet before
    writing, claims the (log N)^{-1+eps} saving in the stated range.
  - Garaev-Shparlinski, arXiv:2304.07953 (2023): lower bounds showing no saving for N ≍ (log p)^A. These do not
    contradict the claim for N > p^eps.
- Searches done: S2 citers of arXiv:1211.4184 (71) and arXiv:1309.1124; `abs:"short Kloosterman sums"`; mathnet
  pages of Korolev's papers.
- Most recent source confirming openness: no later source states the claim as proved. The latest relevant paper is
  Garaev-Shparlinski 2023 (lower bounds only).
- Attackability: 1.

### P299 Asymptotic formula (PNT) for primes in monotone Boolean functions (AX1-084) -- STATUS: STILL OPEN
- Evidence: verdict copied from targets/monotone-pnt/STATUS.md: "STILL OPEN (lower half solved; see note)".
  - The sharp lower bound is already in the journal version, J. Anal. Math. 124 (2014) 297-307: the sum over
    Lambda(x)f(x) is > 2(1-o(1)) 2^n E[f].
  - The matching upper bound (asymptotic formula) is open in the literature.
  - A candidate argument passed a desk check and is now an active target (targets/monotone-pnt/NOTE.md; claim
    ledger: CONJECTURE until audited).
- Searches done: see the deep-status file.
- Most recent source confirming openness: per the deep-status file, Bourgain's journal version (2014) poses it as
  open, and no later paper proves or disproves it.
- Attackability: 5 (active target; candidate proof under audit).

### P301 Observability for Schroedinger on T^n, n >= 3, with L^infty potential (AX2-001, LD-040) -- STATUS: STILL OPEN; revised 22 December 2026: PARTIALLY SOLVED
- Update of 22 December 2026: partial progress of this project (AI-generated proof; hostile audit and blind
  reconstruction by AI, not checked by a human): observability on the standard torus of every dimension for real
  bounded potentials with some positive fractional smoothness. General bounded potentials stay open for n >= 4. See
  the sheet.
- Evidence:
  - Bourgain-Burq-Zworski (JEMS 2013): T^2 with V in L^2.
  - Added 22 December 2026: n = 3 was solved by J. Bourgain, "On the control problem for Schrödinger operators on
    tori", Lecture Notes in Math. 2116, Springer 2014, 97-105 (abstract: "three dimensional torus with a bounded
    spatially dependent potential"; quoted with these hypotheses in Burq-Zhu, Section 1.5). Open: n >= 4 for general
    bounded V.
  - Burq-Zhu, arXiv:2509.23965 (2025): reduce the conjecture to integrability bounds for free waves and prove it on
    T^1.
  - Le Balc'h-Yu, arXiv:2605.02480, v3 (Sep 2026): the claimed potential result was withdrawn.
- Searches done: S2 citers of arXiv:2509.23965; arXiv abstracts of Burq-Zhu and Le Balc'h-Yu (all versions).
- Most recent source confirming openness:
  - Burq-Zhu 2025 abstract: "Schrödinger propagators with bounded potentials are conjectured to be observable from
    space-time domains of positive Lebesgue measure."
  - Le Balc'h-Yu v3 comment (2026): "we have lost the one about the potential unfortunately".
- Attackability: 1.

### P303 Doubling of eigenvalues of the site return-probability operator for 2D coined quantum walks (AX2-003) -- STATUS: STILL OPEN
- Evidence: verdict copied from targets/candidates/qw_doubling/SCOUT.md. Literature status: STILL OPEN; no paper
  explains or refutes the observation. The scout explains the doubling by a symmetry lemma. The remaining item is
  the simplicity of R for generic coins, which needs a computer-assisted proof.
- Searches done: see the scout file.
- Most recent source confirming openness: the scout file found no paper explaining or refuting the observation (no
  quote available).
- Attackability: 2 (the scout's 2/5 rating).

### P304 Does angular equidistribution of the spectral measure alone give the random-wave nodal count on T^2? (AX2-004) -- STATUS: STILL OPEN
- Evidence:
  - Bourgain, arXiv:1303.2881 (Israel J. Math. 201 (2014)): proved under arithmetic restrictions.
  - Buckley-Wigman, arXiv:1511.04382: "precise asymptotic result for 'generic' eigenfunctions" (a density-one set of
    energies).
  - Xie-Zhang, arXiv:2610.37423 (Oct 2026): the sharp threefold additive energy J_3(P_n) <= C|P_n|^3 and a fixed
    power saving for k >= 4. This is input for de-randomization, but not the general statement.
  - The case where the number of prime factors of E is unbounded and only equidistribution is assumed is untreated.
- Searches done: S2 citers of arXiv:1303.2881 (42); Buckley-Wigman TeX source read; abstract of arXiv:2610.37423.
- Most recent source confirming openness: no paper claims the general statement. The latest related work is
  Xie-Zhang 2026 (additive energies only).
- Attackability: 2.

### P305 Subexponential-in-rank bound for non-degenerate solutions of unit equations (AX2-005) -- STATUS: STILL OPEN
- Evidence:
  - The upper bounds remain exponential in the rank: c^{t+1} for x+y=z in S-units (Lewis-Mahler, Evertse,
    Beukers-Schlickewei).
  - The lower bound is exp(t^{2-sqrt2-eps}) (Konyagin-Soundararajan 2007).
  - Both are surveyed in Evertse-Gyory-Stewart, arXiv:1806.00355 (2018).
- Searches done: `abs:"unit equation" AND abs:"number of solutions" AND abs:rank` (0 hits); `abs:"S-unit equation"
  AND abs:"number of solutions"` (5 hits); TeX source of arXiv:1806.00355 read.
- Most recent source confirming openness: Evertse-Gyory-Stewart 2018: "In 2007 Konyagin and Soundararajan [KS]
  improved the lower bound to exp(t^{2-sqrt2-eps})", with no subexponential upper bound reported.
- Attackability: 1 (famous; even l = 2 is open).

### P306 Deterministic implementation of the random wave model beyond flat tori (AX2-006) -- STATUS: STILL OPEN
- Update of 22 December 2026: solved by this project in the literal reading (both gates passed, not checked by a
  human): on every round sphere of dimension d >= 2 there are deterministic sequences of eigenfunctions, sums of
  slowly growing numbers of zonal harmonics with equidistributed poles, that satisfy the random wave model. Arithmetic
  hyperbolic surfaces, natural bases and manifolds without large multiplicities stay open. See the problem sheet.
- Evidence: the deterministic results are on T^2 or are not eigenfunctions of a compact manifold:
  - Ingremeau, arXiv:1712.03431: deterministic families on T^2.
  - Romaniega-Sartori, arXiv:2011.03467: deterministic Helmholtz solutions on R^m.
  - Ingremeau-Rivera, arXiv:2011.02943: evolved Lagrangian states, not eigenfunctions.
  - Abert-Bergeron-Le Masson, arXiv:1810.05601: weak versions only.
- Searches done: S2 citers of arXiv:1303.2881 (42); abstracts of the four papers above.
- Most recent source confirming openness: Abert-Bergeron-Le Masson (v2 2022): "We prove some weak versions of these
  conjectures."
- Attackability: 1. The problem is vague, and arithmetic hyperbolic cases are beyond QUE-level tools.

### P310 Level of distribution beyond 7/24 for thin Pythagorean hypotenuses; improving delta_0 (AX2-010) -- STATUS: PARTIALLY SOLVED
- Evidence: Ehrman, arXiv:1605.05265 (2016). Verified in the TeX source:
  - a level of distribution of 5/16 - eps for f = x, y, z;
  - for groups without parabolic elements, R_0 <= 4 for hypotenuses with delta_0 = .984, against
    1 - 10^{-17} in Bourgain-Kontorovich.
- What remains: explicit, reasonable delta_0 in general; fewer than 4 prime factors.
- Searches done: S2 citers of arXiv:1307.3535 (21); Ehrman's TeX source read.
- Most recent source confirming openness: Ehrman 2016 is the latest improvement found among the 21 citers. No
  statement of openness was found beyond BK's own remark.
- Attackability: 2 (technical optimization; the authors call it of no application).

### P315 Nodal intersections with curved curves on T^2: N_{F,C} >> lambda (AX2-017) -- STATUS: STILL OPEN
- Evidence: Bourgain-Rudnick, arXiv:1308.4247 (Israel J. Math. 207 (2015)):
  - N >> lambda / B_lambda^{5/2}, so the conjecture holds conditionally on Cilleruelo-Granville (B_lambda = O(1)),
    and for the lambda where B_lambda = O(1) (catalog note);
  - unconditionally N >> lambda^{1-o(1)}.
  Zhang-Zhu, arXiv:2606.08650 (2026), make progress on a different Bourgain-Rudnick conjecture (L^2 restriction),
  not on nodal intersections.
- Searches done: S2 citers of arXiv:1308.4247 (17); `abs:"nodal intersections" AND abs:torus` (9); S2 citers of
  arXiv:1105.0018 filtered by nodal|curve.
- Most recent source confirming openness: no later paper proves N >> lambda unconditionally. The latest related
  paper is Zhang-Zhu 2026 (restriction only).
- Attackability: 2.

### P320 Relaxing #S h > p^{1/2+delta} in the double character-sum bound (AX2-023) -- STATUS: STILL OPEN
- Evidence: Bourgain-Konyagin-Shparlinski (BKS), arXiv:1308.4803 (Math. Comp. 84 (2015)), Lemma 5. No improvement
  was found.
- Searches done: S2 citers of arXiv:1308.4803.
- Most recent source confirming openness: BKS 2015 itself: "proving such a result seems to be presently out of
  reach (even under the standard number theoretic conjectures)." No later paper revisits it.
- Attackability: 1.

### P321 Burgess-range Legendre sums of quadratics; deterministic root finding below p^{1/2} (AX2-024) -- STATUS: STILL OPEN
- Evidence: BKS 2015, Section 4. Deterministic root finding in time p^{1/2-eps} remains a known open problem in
  computational number theory, and no bound in the needed range was found.
- Searches done: S2 citers of arXiv:1308.4803.
- Most recent source confirming openness: BKS 2015: "the only plausible way to reduce the complexity below p^{1/2}
  is to obtain nontrivial bounds of single sums of Legendre sympbols" [sic]. No later paper was found.
- Attackability: 1.

### P326 Low-lying closed geodesics over a fixed real quadratic field (McMullen's Arithmetic Chaos) (AX2-031) -- STATUS: STILL OPEN
- Evidence:
  - Bourgain-Kontorovich IV (BK IV), arXiv:1310.7190 (Discrete Analysis 2018).
  - Kadyrov-Kazin-Orynbassar-Shynarbek, arXiv:2610.16530 (Oct 2026): explicit Mercat families, e.g. in Q(sqrt 127)
    with partial quotients <= 4, and at least X^{delta_m/2-eta} fields with infinitely many periodic expansions
    with partial quotients <= m.
  - No field with exponential growth is known.
- Searches done: `abs:"arithmetic chaos"` (6 hits); `abs:McMullen AND abs:"continued fraction" AND abs:"quadratic
  field"`; S2 citers of arXiv:1310.7190 (13).
- Most recent source confirming openness: BK IV (published version): "but exponential growth is not known in a
  single case." The 2026 paper above gives families, not exponential growth.
- Attackability: 1.

### P327 Local-global conjecture for traces of thin continued-fraction semigroups (AX2-032) -- STATUS: STILL OPEN
- Evidence: Rickards-Stange, arXiv:2401.01860 (Duke Math. J. 174 (2025) 3197-3244), prove reciprocity
  obstructions in thin semigroups from finite alphabets with limit-set dimension > 1/2. Abstract: "Bourgain and
  Kontorovich proposed a generalization of Zaremba's conjecture in the context of semigroups associated to finite
  alphabets. We disprove their conjecture."
  - That disproved conjecture concerns denominators, not traces.
  - The literal trace version (conj:locGlob) is neither proved nor disproved in what I read. The reciprocity
    mechanism makes a disproof plausible.
- Searches done: S2 citers of arXiv:1310.7190 (13); `abs:Zaremba AND abs:conjecture` (37); Rickards-Stange TeX
  source read.
- Most recent source confirming openness: Rickards-Stange 2025 disprove only the denominator analogue. No source
  addresses the trace conjecture after 2025.
- Attackability: 3. Computing trace sets for small alphabets with delta > 1/2 and testing for missing squares or
  other reciprocity classes is cheap and could yield a counterexample.

### P328 Additive energy of SL_2(Z) is minimal: E(S_N) << N^{4+eps} (AX2-033) -- STATUS: STILL OPEN
- Evidence: verdict copied from targets/sl2-energy/STATUS.md ("STILL OPEN").
  - Nothing better than the trivial N^{5+eps} is in print for the full ball. BK Theorem 1.32 gives
    N^{4+2kappa+eps} after excision.
  - The deep-status worker has an unaudited N^{13/3+eps} bound for the full ball.
  - Numerics: E/|S_N|^2 = 9.53 at N = 200.
- Searches done: see the deep-status file.
- Most recent source confirming openness: BK v3 (2018), quoted in the deep-status file: "While we are not able to
  prove this full conjecture".
- Attackability: 4. A new partial result (the full-ball exponent 13/3) is drafted and awaits audit. The full
  conjecture is not plausible in 30 hours.

### P331 Bounded partial quotients in Q(sqrt D) with small fundamental unit: the full range 0 < alpha <= 1/2 (AX2-037) -- STATUS: STILL OPEN
- Evidence: Bourgain, arXiv:1311.5909 (Theorem 1, alpha < c = 1/200). Its 2 S2 citers include no extension. The
  2026 Zaremba claims (Shkredov arXiv:2603.14116; Zhang arXiv:2605.02518) are not level-of-distribution results in
  progressions to moduli u^2, which is what is needed.
- Searches done: S2 citers of arXiv:1311.5909 (2); `abs:Zaremba AND abs:conjecture` (37).
- Most recent source confirming openness: no later source was found. The latest statement is Bourgain's paper
  (2013).
- Attackability: 2.

### P332 Hooley's conjecture on the size of fundamental Pell solutions (alpha > 1/2) (AX2-038) -- STATUS: STILL OPEN
- Evidence:
  - Fouvry's lower bound for 1/2 <= alpha <= 1.
  - Bourgain, arXiv:1311.5911: an improvement near 1/2.
  - Xi, arXiv:1704.04916 (Compositio Math. 154 (2018) 2379-2402): improved lower bounds for alpha in [1/2, 1]. The
    asymptotics are not proved.
  - Dousselin, arXiv:2408.01401 (Trans. AMS, DOI 10.1090/tran/9568): only 0 < alpha < 1/2.
- Searches done: S2 citers of arXiv:1311.5911 (11); `abs:"Pell equation" AND abs:"fundamental solution" AND
  (abs:Hooley OR abs:Fouvry OR abs:size)`.
- Most recent source confirming openness: Xi 2018 abstract, "certain lower bounds are obtained, improving previous
  results of Fouvry". These are lower bounds only.
- Attackability: 2 (a quantitative lower-bound improvement near 1/2 is conceivable).

### P333 Short incomplete Kloosterman sums with square moduli in the range U_1 < U_2 < U_1^{1+eps} (AX2-039) -- STATUS: STILL OPEN
- Evidence:
  - Fouvry needs a modest unproven bound (Bourgain, arXiv:1311.5911, (0.6)-(0.8)).
  - Xi 2018 bypasses it with the q-analogue of van der Corput for smooth moduli. The abstract mentions "algebraic
    exponential sums with smooth moduli".
  - Garaev-Shparlinski, arXiv:2304.07953: lower bounds for very short sums.
  - None of the 11 citers proves the needed bound.
- Searches done: S2 citers of arXiv:1311.5911 (11) and arXiv:1211.4184 (71); `abs:"short Kloosterman sums"`.
- Most recent source confirming openness: no source claims it. The latest related paper is Garaev-Shparlinski 2023.
- Attackability: 2 (averaged over u_1, dispersion methods might give something).

### P335 Sum-free multiplicative subgroups: close the gap between p^{1/3} and q^{3/4} (ZD-032) -- STATUS: STILL OPEN
- Evidence: Alon-Bourgain, GAFA 24 (2014) 721-739, Section 4. Related later work does not narrow the gap:
  - Schoen-Shkredov, arXiv:2004.01884 (sum-free subsets, uniform distribution on cosets);
  - Yip, arXiv:2309.10950 (Can. J. Math. 78 (2026)): restricted sumsets in subgroups.
  The 27 S2 citers of the Glock-Munha Correia-Sudakov paper include no improvement either.
- Searches done: `abs:"sum-free" AND abs:"multiplicative subgroup"`; `abs:"multiplicative subgroups" AND
  abs:"sum-free"`; `abs:"sum-free" AND abs:subgroup AND abs:field`; `abs:"x+y=z" AND abs:subgroup AND
  abs:"finite field"`; `abs:"Cayley sum graph" AND abs:"multiplicative subgroup"`; S2 citers of
  DOI:10.1007/s00039-014-0270-y.
- Most recent source confirming openness: Alon-Bourgain 2014: "It will be interesting to close the gap between the
  upper and lower bounds." No later improvement was found.
- Attackability: 2.

### P336 Prime divisors of A(xi): the 1/phi(d) heuristic (ZD-033) -- STATUS: STILL OPEN
- Evidence: Alon-Bourgain 2014, Section 4. No follow-up was found.
- Searches done: S2 citers of DOI:10.1007/s00039-014-0270-y; `abs:"Fermat" AND abs:"multiplicative subgroup" AND
  abs:"solution"` (0 hits); `abs:"Fermat curve" AND abs:subgroup AND abs:"x+y"` (0 hits).
- Most recent source confirming openness: Alon-Bourgain 2014 (as transcribed in the catalog): "We have not been
  able to prove that this is the case, but if true this would improve the Omega(p^{1/3}) lower bound in Theorem 1.1
  to p^{1/2-o(1)}."
- Attackability: 3. The heuristic is concrete and numerically testable, and partial bounds on the number of
  primes p ≡ 1 mod d dividing A(xi) might be provable.

### P337 Hamilton cycles in subgroups versus a single relation x + y = 1 (ZD-034) -- STATUS: PARTIALLY SOLVED
- Evidence: Glock-Munha Correia-Sudakov, arXiv:2303.05356 (2023), TeX source: "We improve on this result by
  showing that the additional polylog-factor can be avoided." Every subgroup with |A| >= c q^{3/4} has a cyclic
  ordering with consecutive sums in A. This matches, up to a constant, the classical q^{3/4} threshold for
  x + y ∈ A.
- What remains: the true thresholds. The heuristic is q^{1/2} for x + y = 1, and the question is whether
  Hamiltonicity needs comparable size.
- Searches done: `abs:hamiltonian AND abs:"multiplicative subgroup"`; `all:"Alon and Bourgain" AND abs:subgroup`;
  S2 citers of arXiv:2303.05356 (27), including Wu-Ni, arXiv:2608.12758 (2026; polynomial-value variants).
- Most recent source confirming openness: no source claims the true threshold. Wu-Ni 2026 give "lower and upper
  bounds for the optimal threshold" in their variant.
- Attackability: 1 (the remaining part is as hard as P335).

### P340 Niederreiter's (A = 3) and Hensley's (A = 2) conjectures (PL-034, ZD-030 part) -- STATUS: STILL OPEN
- Evidence: the 2026 Zaremba claims give only a large absolute bound:
  - Shkredov, arXiv:2603.14116 (prime denominators; unrefereed);
  - Zhang, arXiv:2605.02518 (all q; unrefereed).
  Huang's density-one result for A = 5 and Kan's positive density for A = 4 predate them.
- Searches done: `abs:Hensley AND abs:"continued fraction"` (7); `abs:Zaremba AND abs:conjecture` (37); Zhang's TeX
  source read.
- Most recent source confirming openness: Zhang, arXiv:2605.02518 (May 2026): "Our method can only produce a large
  but an absolute bound." and "Lowering this bound to 5 or any reasonable magnitude requires a new idea."
- Attackability: 1.

### P341 Selberg's eigenvalue conjecture (PL-036, ZD-028) -- STATUS: STILL OPEN
- Evidence: the best bound is still Kim-Sarnak's 975/4096 = 1/4 - (7/64)^2 (2003).
- Searches done: `abs:"Selberg" AND abs:"eigenvalue conjecture"` (21 hits, 2019-2026).
- Most recent source confirming openness: Grimmelt-Merikoski, arXiv:2505.00493 (2025): "This gives an unconditional
  proof for the range previously known under the Selberg eigenvalue conjecture."
- Attackability: 1.

### P347 Asymptotic for nontrivial solutions of x_1^k+x_2^k+x_3^k = y_1^k+y_2^k+y_3^k, x_1+x_2+x_3 = y_1+y_2+y_3 (AX2-047) -- STATUS: STILL OPEN
- Evidence:
  - Browning-Heath-Brown, math/0509152 (2005): paucity of nontrivial solutions, via Salberger.
  - Bruedern-Wooley, arXiv:1902.05155: an asymptotic for a sliced Segre-cubic hypersurface, i.e. related to k = 3.
  - Wooley's later paucity papers treat other systems: arXiv:2211.10500, arXiv:2601.05121.
  - No asymptotic for U_k(N), k >= 4, was found.
- Searches done: `abs:"equal sums" AND abs:powers AND abs:"three"` (0 hits); `abs:"Segre cubic"` (26);
  `abs:"determinant method" AND abs:"symmetric"`; `abs:"Vinogradov" AND abs:"k=3" AND abs:"symmetric" AND
  abs:"nontrivial solutions"` (0 hits); `abs:"x_1+x_2+x_3=y_1+y_2+y_3" OR (abs:"paucity" AND abs:"diagonal")` (9).
- Most recent source confirming openness: Bourgain-Demeter (Ann. Math. 2015), Section 2.6: "The question here is to
  determine the correct asymptotic for the number U_k(N) of nontrivial solutions." No later paper gives it.
- Attackability: 1.

### P348 Finitary Hasse principle for general curves over fields with finitely generated Galois group (AX2-048) -- STATUS: STILL OPEN
- Evidence: Bourgain-Larsen, arXiv:1404.2849. Its only S2 citer is the Im-Larsen survey, arXiv:1902.04011 (2019).
- Searches done: S2 citers of arXiv:1404.2849 (1).
- Most recent source confirming openness: Im-Larsen 2019 abstract: "the conjecture, still open, that an abelian
  variety over a characteristic 0 field with finitely generated Galois group is always of infinite rank". This is
  the genus-1 case of the "if" direction.
- Attackability: 2. Diagonal or special families via the circle method are conceivable but not cheap.

### P349 Infinitude of fundamental Markov geodesics (AX2-049, AX3-043) -- STATUS: STILL OPEN
- Evidence: Bourgain-Kontorovich III, arXiv:1610.07260 (Duke 168 (2019)), produce infinitely many low-lying
  fundamental reciprocal geodesics, but not Markov ones. Recent Markov-number papers (2024-2026; 56 arXiv hits)
  concern combinatorics, orderings and q-analogues, not squarefreeness of 9m^2-4.
- Searches done: `(abs:Markov OR abs:Markoff) AND (abs:squarefree OR abs:"square-free" OR abs:"fundamental
  discriminant" OR abs:"prime factors")`; `abs:"Markoff numbers" OR abs:"Markov numbers"` (56); S2 citers of
  arXiv:1610.07260 (12).
- Most recent source confirming openness: BK III (TeX): "But the question of an infinitude of fundamental Markov
  geodesics [...] remains wide open".
- Attackability: 1.

### P351 Average class number of real quadratic fields; individual equidistribution up to h_D < D^{1/2-eps} (AX2-051) -- STATUS: STILL OPEN
- Evidence: Bourgain-Kontorovich II, arXiv:1406.1366 (JEMS 2017).
  - The individual equidistribution exponent is 1/4 under Lindeloef (Popa).
  - Dousselin, arXiv:2408.01401 (2024), gives complex moments of h(d) with fundamental-unit restrictions, which is
    not the full average by discriminant.
- Searches done: `abs:"class number" AND abs:"real quadratic" AND (abs:average OR abs:"on average")` (3);
  `abs:Hooley AND abs:"class number"` (1); `abs:"fundamental unit" AND abs:"class number" AND abs:moments` (2).
- Most recent source confirming openness: BK II: "Meanwhile, it is widely believed that the same individual
  equidistribution holds with eta as large as 1/2-eps". No later proof was found.
- Attackability: 1.

### P352 Sharp eighth/tenth moments in the first spacing problem; the Robert-Sargos mean values (AX2-052) -- STATUS: STILL OPEN
- Evidence:
  - Bourgain, arXiv:1406.7862 (J. Anal. Math. 133 (2017)), (0.12)-(0.13) and Theorem 9 (I_10 << N^{17/3+eps}).
  - Later moment-curve work does not treat the (n^2, n^4) system:
    - Demeter, arXiv:2101.08220 (L^12 for curves in R^4);
    - Fang-Fang-Guo-He, arXiv:2611.39850 (Nov 2026, local quartic Weyl sums);
    - Brandes-Chen-Shparlinski, arXiv:2303.11913.
- Searches done: S2 citers of arXiv:1406.7862 (27); `all:"Robert and Sargos" AND abs:moment` (0 hits);
  `abs:"degrees 2 and 4" AND abs:system`.
- Most recent source confirming openness: Bourgain 2017: "they are not the optimal results for the 8th and 10th
  moment respectively." No later improvement was found.
- Attackability: 2.

### P354 The second spacing problem (sub-optimal bounds) behind the 13/84 bound for zeta (AX2-054) -- STATUS: STILL OPEN
- Evidence:
  - Bourgain, arXiv:1408.5794 (JAMS 30 (2017)): mu(1/2) <= 13/84.
  - Tao-Trudgian-Yang, arXiv:2501.16779 (2025): new exponent pairs and zero-density estimates, but no improvement of
    13/84 found in the abstract.
  - No title among the 349 S2 citers announces an improvement of 13/84.
- Searches done: S2 citers of arXiv:1408.5794 (349, titles); `abs:"Riemann zeta" AND abs:"critical line" AND
  abs:"13/84"`; `abs:"Lindelof" AND abs:"exponent" AND abs:"zeta" AND abs:"improve"` (0 hits).
- Most recent source confirming openness: Bourgain 2017: the bound B "whose evaluation is highly non-trivial and so
  far sub-optim[al]" (catalog transcription). No later optimal treatment was found.
- Attackability: 1.

### P356 l^2 decoupling for nondegenerate curves up to p = n(n+1) with arbitrary coefficients (AX2-056, MEM-036) -- STATUS: SOLVED
- Evidence: Bourgain-Demeter-Guth, "Proof of the main conjecture in Vinogradov's mean value theorem for degrees
  higher than three", Ann. of Math. 184 (2016), arXiv:1512.01565: l^2 decoupling for nondegenerate curves in R^n
  for 2 <= p <= n(n+1), with arbitrary coefficients.
- Searches done: none needed (famous). Confirmed by the S2 citers list of arXiv:1406.7862, which includes
  arXiv:1512.01565.
- Attackability: n/a.

### P357 Multilinear (4n-2, 4n-2, 1/2, m) decoupling for the moment curve at the parabolic scale (AX2-057) -- STATUS: PARTIALLY SOLVED
- Evidence: the definition was checked in the TeX of arXiv:1409.1634: m-linear l^{4n-2}L^{4n-2} decoupling at
  frequency scale N^{-1/2} on N-balls.
  - n = 3 (p = 10): Jung, arXiv:2011.10539 (J. Anal. Math. 149 (2023) 563-609), "a sharp
    l^{10}(L^{10}) decoupling for the moment curve in R^3". This is linear, hence implies every m. The small-cap
    theory for R^3 is in Guth-Maldague, arXiv:2206.01574.
  - n = 4: only partial results. Demeter, arXiv:2101.08220 (L^12 square-root cancellation framework); Glidewell,
    arXiv:2605.27065 (May 2026), new small-cap decouplings in R^4, verifying Demeter's L^12 conjecture. Neither
    gives p = 14.
- What remains: n >= 4 (p = 14 for n = 4), even for m = n.
- Searches done: `abs:"small cap decoupling" AND abs:"moment curve"`; S2 citers of arXiv:1406.7862 (27); TeX sources
  of arXiv:1409.1634, arXiv:2206.01574 and arXiv:2605.27065 read.
- Most recent source confirming openness: Glidewell 2026 abstract: "a continuum of square-root cancellation
  estimates that connects the Vinogradov MVT in R^3 with a result of Bourgain". This reaches L^12, not L^14.
- Attackability: 2.

### P360 Random-restriction claim for sets of density much larger than 2^{-n/k} (AX2-060) -- STATUS: STILL OPEN
- Evidence: Bourgain-Kahn-Kalai, arXiv:1409.3033 (Claim D and the remark after it). None of its 4 S2 citers
  addresses Claim D. One of them is Kopparty-Sha, arXiv:2410.22040 (partitions, KKL-type conjecture), which is
  unrelated.
- Searches done: S2 citers of arXiv:1409.3033 (4); abstract of arXiv:2410.22040.
- Most recent source confirming openness: BKK 2015: "it's natural to guess that it holds if mu(X) is much bigger
  than this." No later source was found.
- Attackability: 3. A precise version (e.g. mu(X) >= 2^{-o(n/k)}) is a small-set-expansion statement that might
  yield to level-k inequalities. The statement first needs a precise formulation.

### P364 The elliptic curves attached to the Bombieri-Bourgain problem: bounded rank? effective Runge? (ZD-038) -- STATUS: STILL OPEN
- Evidence: Bombieri-Bourgain, IMRN 2015 (11) 3343-3407. None of its 63 S2 citers treats the rank or Runge
  question. They are on toral eigenfunctions, incidences and decoupling; Naccarato, arXiv:2105.04032, counts points
  on curves with 2-torsion in general and is unrelated.
- Searches done: S2 citers of DOI:10.1093/imrn/rnu005 (63, titles); abstracts of arXiv:2105.04032 and
  arXiv:2008.08128.
- Most recent source confirming openness: Bombieri-Bourgain 2015: "in our opinion there is no compelling evidence,
  either way, whether the Mordell–Weil rank of our curves is bounded or not." No later source was found.
- Attackability: 2. Numerical rank data is cheap but inconclusive, and an effective Runge bound for this specific
  family is a possible but uncertain target.

### P366 Lubotzky's question: generators of SU(d) with a spectral gap uniform in d (AX3-004) -- STATUS: SOLVED
- Evidence: claimed in arXiv:2609.01605 (Sep 2026; unrefereed; Anshu, Balasubramanian, Haferkamp, Harrow, Tan), TeX
  Corollary cor:unitary-expander: "For all d >= 2 there exists an explicit expander of degree <= 5400 on SU(d) with
  a uniformly bounded spectral gap." The introduction says: "The existence of such a uniformly gapped family of
  generators was conjectured by Lubotzky as communicated by Bourgain".
  - It builds on Baer-Haah, arXiv:2607.20919 (Jul 2026, now v3), constant gaps for random Pauli rotations on
    SU(2^n), and on a KAK-decomposition lemma.
  - Both are recent preprints, and I did not check the proofs.
- Searches done: `abs:"spectral gap" AND abs:"SU(d)" AND abs:uniform` (0 hits); `abs:"spectral gap" AND
  abs:"independent of the dimension" AND abs:unitary` (0 hits); S2 citers of arXiv:1501.01597; TeX source of
  arXiv:2609.01605 read.
- Attackability: n/a. The claim should be audited before the catalog treats it as settled.

### P373 First-spacing (decoupling) estimate for the unperturbed cone (AX3-010) -- STATUS: PARTIALLY SOLVED
- Evidence: Li-Yang, arXiv:2308.14859 (2023), TeX source, Section "Improvement on the first spacing problem":
  - they follow Bourgain-Watt's Hoelder idea with q slightly larger than 4;
  - they bound the unperturbed vector (l, kl, l sqrt k, l/sqrt k) by Guth-Maldague small-cap decoupling for the
    truncated cone;
  - this gives new circle- and divisor-problem exponents.
  This is a decoupling first-spacing estimate for the unperturbed cone, which BW could not obtain.
- What remains: I did not check whether Li-Yang's gain matches what Bourgain-Watt obtain in the perturbed case. An
  optimal first-spacing bound for the cone is open.
- Searches done: S2 citers of arXiv:1505.04161 (22); `abs:"first spacing problem"`; `abs:"second spacing
  problem"`; Li-Yang TeX source read.
- Most recent source confirming openness: Li-Yang 2023 is the latest such improvement found.
- Attackability: 2.

### P375 Markoff strong approximation conjecture (transitivity mod every prime) (AX3-012, LD-048, MEM-019) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Bourgain-Gamburd-Sarnak (giant component; journal version "Strong approximation and Diophantine properties of
    Markoff triples", JAMS 2025, DOI 10.1090/jams/1061) plus Chen's divisibility theorem give all sufficiently
    large p.
  - Eddy-Fuchs-Litman-Martin-Tripeny, arXiv:2308.07579: connectivity "for all p > 3.448·10^{392}".
  - Brown, arXiv:2401.00630: all p < 10^6.
  - Martin, arXiv:2502.15960: a new proof of Chen's corollary.
- What remains: the primes between 10^6 and 3.448·10^{392}.
- Searches done: S2 citers of arXiv:1505.06411 (67) and arXiv:1607.01530; `abs:"Markoff numbers" OR abs:"Markov
  numbers"` (56); abstracts of arXiv:2308.07579, arXiv:2401.00630 and arXiv:2502.15960; Crossref metadata of the
  JAMS paper.
- Most recent source confirming openness: Brown 2024 abstract: "it is conjectured that these graphs are connected
  for all primes."
- Attackability: 2. Lowering the 10^{392} threshold is plausible incremental work, while closing the gap is not.

### P376 Markoff mod-p graphs form an expander family (AX3-013, LD-049) -- STATUS: STILL OPEN
- Evidence: Ma-Yang-Yang, arXiv:2608.07880 (2026): for k ≠ 4, every component of G_{p,k} with at least 3 vertices
  is 2-connected, so connected G_p is 2-connected. Expansion is not proved.
- Searches done: S2 citers of arXiv:1505.06411 (67).
- Most recent source confirming openness: Ma-Yang-Yang 2026: "Bourgain, Gamburd, and Sarnak further asked whether
  the family {G_p: primes p >= 5} forms an expander family. This motivates us to investigate the robustness of
  connectivity".
- Attackability: 1.

### P377 Strong approximation for general Markoff-type cubic surfaces Y (AX3-014) -- STATUS: STILL OPEN
- Evidence: the 2025-2026 work on generalized Markoff surfaces does not prove the one-big-orbit statement:
  - Satake-Yamasaki, arXiv:2512.21963: topology of the graphs;
  - Wei, arXiv:2610.13528: Campana strong approximation over Z, a different notion;
  - Nica, arXiv:2608.03097: vertex counts;
  - Ma-Yang-Yang: 2-connectivity of components.
- Searches done: S2 citers of arXiv:1505.06411 (67); abstracts of the four papers above.
- Most recent source confirming openness: no source claims the general statement. The latest related papers are
  listed above.
- Attackability: 2 (precise for each fixed Y; numerics are easy, proofs are hard).

### P378 Frobenius uniqueness conjecture (AX3-015) -- STATUS: STILL OPEN
- Evidence: Tan-Zhang, arXiv:2611.01007 (Oct 2026): a computational verification for z <= 10^{500000}.
- Searches done: `abs:"uniqueness conjecture" AND abs:Markov` (15); `abs:"uniqueness conjecture" AND abs:Markoff`
  (3).
- Most recent source confirming openness: Tan-Zhang 2026: "We describe a finite computational verification of Markov
  Uniqueness Conjecture for normalized positive integer solutions of x^2+y^2+z^2=3xyz with z <= 10^{500000}."
- Attackability: 1.

### P379 Chang-Poonen-type hypothesis on points of small multiplicative order on curves over F_p (AX3-016) -- STATUS: STILL OPEN
- Evidence: Chen's theorem made it unnecessary for the Markoff application. No proof was found. The closest result
  found is Kerr-Mello-Shparlinski, arXiv:2008.00433, on elements of large order and multiplicatively dependent
  images over finite fields, which is not the hypothesis.
- Searches done: `abs:"multiplicative order" AND abs:curve AND abs:"finite field" AND abs:points` (1); S2 citers of
  arXiv:1505.06411.
- Most recent source confirming openness: BGS, arXiv:1607.01530 (2016), Section 6. No later source was found.
- Attackability: 1.

### P383 Bourgain-Demeter decoupling conjecture for the surfaces M_{2,k} (AX3-019) -- STATUS: SOLVED
- Evidence: Bourgain-Demeter-Guo, arXiv:1608.06346, did k = 3. Guo-Zhang, arXiv:1804.02488 (Invent. Math. 218
  (2019)), did all k: "We prove a sharp upper bound on the number of integer solutions of the Parsell-Vinogradov
  system in every dimension d >= 2". I checked their TeX source before writing.
- Searches done: `abs:"Parsell-Vinogradov"`; TeX source of arXiv:1804.02488.
- Attackability: n/a.

### P386 Asymptotic Waring threshold G~(k) = k+1 (AX3-023) -- STATUS: STILL OPEN
- Evidence: Bourgain, arXiv:1601.08173: G~(k) <= k^2 - k + O(sqrt k). The 2026 linear bounds are for G(k), not for
  the asymptotic formula: Chow-Dietmann, arXiv:2611.29821 ("We show that G(k) ≍ k"), and Davidson, arXiv:2611.38306
  (G(k) < 6.873k).
- Searches done: S2 citers of arXiv:1601.08173 (58); `abs:"Waring" AND abs:"asymptotic formula" AND abs:"G(k)"`
  (0 hits); Chow-Dietmann TeX source grepped for the asymptotic-formula threshold (no statement on G~(k)).
- Most recent source confirming openness: Bourgain 2017: "one expects G~(k) = k+1 for k >= 3, but known results are
  far weaker." No linear bound for G~(k) was found through Nov 2026.
- Attackability: 1.

### P387 Large k (depending on N) in Vinogradov-type estimates for zeta-function applications (AX3-024) -- STATUS: UNCLEAR
- Evidence: the source remark is a vague research direction, not a precise statement. It is unclear what would
  count as a resolution: uniform-in-k decoupling constants, or a new zeta bound. No paper explicitly addressing
  the remark was found among the 58 S2 citers of arXiv:1601.08173.
- Searches done: S2 citers of arXiv:1601.08173 (58, titles).
- Most recent source confirming openness: Bourgain 2017: "we did not explore the effect of large k (possibly
  depending on N) and in the present form is likely very poor."
- Attackability: 1.

### P388 Optimal multidimensional (Parsell-Vinogradov) mean values via decoupling (AX3-025, AX3-041) -- STATUS: SOLVED
- Evidence:
  - Bourgain-Demeter-Guo, arXiv:1608.06346 (Adv. Math. 320 (2017)): d = 2, k = 3.
  - Guo-Zhang, arXiv:1804.02488 (Invent. Math. 2019): all d >= 2.
  - Guo-Zorin-Kranich, arXiv:1811.02207 (Adv. Math. 360 (2020)): "optimal mean value estimates for
    multidimensional Weyl sums of the kind considered by Arkhipov, Chubarikov, and Karatsuba and by Parsell."
- Searches done: `abs:"Parsell-Vinogradov"`; `abs:"Arkhipov" AND abs:"Chubarikov"`.
- Attackability: n/a.

### P389 Unconditional exponent in quantitative Oppenheim for one-parameter diagonal ternary forms (AX3-026) -- STATUS: STILL OPEN
- Evidence: Bourgain, arXiv:1604.02087: N^{-2/5+eps} unconditionally for a.e. alpha_3. No improvement was found
  among its 35 S2 citers:
  - Schindler, arXiv:1801.03735, generalizes to degree k;
  - Kim-Marklof-Welsh, arXiv:2601.03209 (to appear in Invent. Math.), treat signature (3,3) pair correlation;
  - Das-Ghosh, arXiv:2510.22413, is a survey.
- Searches done: S2 citers of arXiv:1604.02087 (35); abstracts of arXiv:1801.03735, arXiv:2601.03209,
  arXiv:2510.22413 and arXiv:1606.06173.
- Most recent source confirming openness: no source claims an improvement. The 2025 survey of Das-Ghosh does not
  list one in its abstract.
- Attackability: 3. The problem is precise, and Bourgain's (1.3) shows the target. A better large-values or
  pair-correlation input could improve 2/5.

### P390 Small gaps for alpha m^2 + n^2 for every quadratic irrational alpha (AX3-027) -- STATUS: SOLVED
- Evidence: Carmon, "Evenly divisible rational approximations of quadratic irrationalities", arXiv:1612.00382,
  Israel J. Math. 223 (2017) 441-448 (Crossref checked). Abstract: "In this note, we extend their results to all
  positive quadratic irrationalities alpha."
- Searches done: S2 citers of arXiv:1604.02413 (26).
- Attackability: n/a.

### P391 Arbitrarily large gaps for Diophantine alpha in the rectangular billiard (AX3-028) -- STATUS: STILL OPEN
- Evidence:
  - Aistleitner-Blomer-Radziwill, arXiv:1809.07881: for almost all flat tori, infinitely many gaps at least 2.006
    times the mean. This is neither arbitrarily large nor for explicit alpha.
  - Lindenstrauss-Mohammadi-Wang, arXiv:2305.18261: Poisson pair correlation with a rate for explicit Diophantine
    tori.
  - Corrected 22 December 2026 (the entry said that pair correlation does not give large gaps): for every Diophantine alpha the values alpha m^2 + n^2 have Poisson pair correlation (Eskin-Margulis-Mozes, Ann. of Math. 161 (2005), 679-725, Theorem 1.7), and this gives infinitely many gaps longer than 3/2 + 10^{-9} times the mean (Altman-Chase, Combin. Probab. Comput. 34 (2025), 283-297, arXiv:2210.17466, Theorem 1). The result 2.006 above is for almost all forms alpha_1 m^2 + alpha_2 mn + alpha_3 n^2 and says nothing about the rectangular forms.
  - Blomer-Radziwill, arXiv:2108.11162: small gaps.
- Searches done: S2 citers of arXiv:1604.02413 (26); abstracts of the three papers above.
- Most recent source confirming openness: no source proves arbitrarily large gaps for any explicit alpha. ABR 2018
  is the best result found.
- Attackability: 2.

### P393 Linnik's conjecture for shrinking regions; sums of two squares plus a mini-square (AX3-032) -- STATUS: STILL OPEN
- Evidence: all known results are almost-all, conditional, or restricted to special sets:
  - Humphries-Radziwill 2022 (consequences for Linnik's conjecture);
  - Burrin-Groebner, arXiv:2502.17678 (pointwise equidistribution down to n^{-1/4+o(1)} for square-level sets; and
    "applications to [...] Linnik's conjecture on sums of two squares and a mini-square");
  - Sun-Zhao, arXiv:2609.13894 (the optimal almost-all microsquare scale).
  The individual-n conjecture down to N_n·area >> n^eps is open.
- Searches done: `abs:"microsquare" OR abs:"mini-square" OR abs:"minisquare"`; `abs:"small scale
  equidistribution" AND abs:sphere`; S2 citers of arXiv:1910.01360 and arXiv:1204.0134.
- Most recent source confirming openness: Sun-Zhao 2026 prove only the almost-all version. BG v2 (Jul 2026) reach
  only R >> n^{-1/4+o(1)} pointwise.
- Attackability: 1.

### P394 Gaps between consecutive sums of two squares are << n^eps (AX3-036) -- STATUS: STILL OPEN
- Evidence: no improvement of the classical n^{1/4} upper bound was found. Recent work concerns lower bounds for the
  largest gaps:
  - Kalmynin-Konyagin, arXiv:1906.09100;
  - Dietmann-Elsholtz, arXiv:1810.03203;
  - Zmija, arXiv:2509.15365 (2025).
- Searches done: `ti:"sums of two squares" AND (abs:gap OR abs:gaps)`; `abs:"gaps between values of binary quadratic
  forms" OR ti:"Longer gaps between values"`.
- Most recent source confirming openness: Kalmynin-Konyagin (v2 2022): "We prove that for X → +∞ the lower bound
  g(X) ≥ (390/449 - o(1)) ln X holds." This is a lower bound, far from n^eps from above.
- Attackability: 1.

### P395 Sharp exponent in the Bourgain-Chang nonlinear Roth inequality over F_p (AX3-037) -- STATUS: STILL OPEN
- Evidence: the exponent has been improved four times, against a conjectured 1/2 - eps:
  - Bourgain-Chang: 1/10;
  - Dong-Li-Sawin: 1/8;
  - Kavrut-Wu, arXiv:2401.07925: 3/16;
  - Lewko, arXiv:2604.27501 (Apr 2026; unrefereed), TeX Theorem thm:bilinear: delta = 1/4 over every F_q of odd
    characteristic, using one-variable Weil-type bounds only.
  Lewko also constructs progression-free sets of size c|F|^{2/3} over certain non-prime fields.
- Searches done: `abs:"quadratic progression" AND abs:"finite field"`; `abs:"x+y^2" AND abs:bilinear`; `abs:"nonlinear
  Roth" AND abs:"finite field"` (0 hits); `abs:"x+y^2" AND abs:"finite field" AND abs:Roth` (0 hits); S2 citers of
  arXiv:2401.07925; Lewko's TeX source read.
- Most recent source confirming openness: Lewko 2026, Theorem: the bound "holds for delta = 1/4". The sharp exponent
  (1/2 - eps, Bourgain-Chang Example 3) is not reached.
- Attackability: 3. The area is active, and a further gain (e.g. delta > 1/4 for prime fields) or sharper examples
  are plausible.

### P396 Questions 1 and 1': general polynomial (and rational-function) pairs (AX3-038, MEM-027, LD-012) -- STATUS: SOLVED
- Evidence: Question 1 has been answered affirmatively. Peluse (power saving for linearly independent polynomials
  over finite fields) and Dong-Li-Sawin, arXiv:1709.00080 (exponent 1/8, plus more general function pairs under
  conditions), as recorded in the catalog's checked status.
- Searches done: S2 citers of arXiv:2401.07925; the queries listed under P395.
- Attackability: n/a.

### P406 Proposition 3 of Bourgain-Watt II for the perturbed phase omega(k, l) (AX3-051) -- STATUS: STILL OPEN
- Evidence: Bourgain-Watt, arXiv:1709.04340, was withdrawn in v2 (16 Jul 2023). The arXiv comment says Propositions
  2 and 3 have a gap, so the question is moot as stated: even the unperturbed Proposition 3 is unproved.
- Searches done: S2 citers of arXiv:1709.04340 (84); arXiv comment read.
- Most recent source confirming openness: the arXiv comment (2023): "Theorems 1, 2 and 3 lose their status as
  theorems".
- Attackability: 1.

### P407 Bourgain-Watt II: the regime eta < 1/K of the four-variable first spacing problem (AX3-052) -- STATUS: STILL OPEN
- Evidence: this rests on the withdrawn paper (see P406). No later treatment was found.
- Searches done: S2 citers of arXiv:1709.04340 (84).
- Most recent source confirming openness: the 2023 withdrawal comment (as in P406).
- Attackability: 1.

### P408 Discrete dimension-free maximal bounds for l^q balls B^q, q in [1, infinity) (AX3-053) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - q = 2 is solved (2026, three concurrent preprints):
    - Mao, arXiv:2609.10083: "bounded on l^p(Z^d), for every 1<p≤∞, with a constant independent of the dimension.
      In particular, this resolves a question of E.M. Stein";
    - Jin-Su, arXiv:2609.08433;
    - Hormozi-Niksinski-Wrobel, arXiv:2609.10763.
  - q = 1 (cross-polytopes): Kosz-Niksinski-Wrobel, arXiv:2604.15844. They prove all l^p for radii R > C d^{3/2},
    the full maximal function on l^2 for R <= d^{1-eps}, and the dyadic maximal function for all radii.
  - General q:
    - Kosz-Mirek-Plewa-Wrobel, arXiv:2010.07379: scales t >= C_q d, q in [2, infinity);
    - Niksinski, arXiv:2410.23993: dyadic, p >= 2, q >= 2;
    - Niksinski, arXiv:2608.17302: dyadic and small-scale bounds for 1-symmetric bodies.
  - The cubes case q = infinity (outside this question) is done for all p > 1: Mirek-Szarek-Wrobel,
    arXiv:2609.24030.
- What remains:
  - full (non-dyadic) maximal bounds for B^q with q not in {2, infinity}, on all l^p, p > 1;
  - for q = 1, intermediate radii d^{1-eps} < R < C d^{3/2} and p ≠ 2 at small radii.
- Searches done: `abs:"dimension-free" AND abs:"discrete" AND abs:"maximal"` (17); TeX sources of arXiv:2609.08433,
  arXiv:2609.10763 and arXiv:2609.10083 grepped.
- Most recent source confirming openness: Hormozi-Niksinski-Wrobel 2026 (TeX introduction): Niksinski "conjectured
  an analogue of Stein's question for 1-symmetric convex bodies". They add: "It seems unlikely that the methods of
  our work, without significant new ideas, can be used towards attacking the aforementioned conjecture".
- Attackability: 2.

### P414 Rudin's conjecture and its k-th power analogue Q_k(N) ≲ N^{1/k} (AX3-059) -- STATUS: STILL OPEN
- Evidence: from targets/kth-powers-ap/STATUS.md, Sections 3.6 and 3.9.
  - Unconditionally, Bombieri-Zannier N^{3/5+o(1)} (k = 2) is the best uniform bound.
  - Conditional on abc:
    - Kravatskiy, arXiv:2611.37753 (Nov 2026): Q_2(N) << sqrt N;
    - Croot-Mao-Yip, arXiv:2603.14654: Q_k(N) <= N^{1/k} exp(C k log N/log log N) for k >= 4;
    - Zenodo preprint 10.5281/zenodo.24711079 (Dec 2026; unrefereed): exact maxima for k >= 4.
  - The deep-status worker's unaudited Theorem A gives Q_2 <= 32(sqrt N + omega(q)).
- Searches done: `abs:"Rudin" AND abs:"squares" AND abs:"arithmetic progression"` (2); S2 citers of
  arXiv:1811.11919; the searches in the deep-status file.
- Most recent source confirming openness: Croot-Mao-Yip 2026, as quoted in the deep-status file: "It is widely
  believed that Q_k(N) ≪ N^{1/k+o(1)} for each fixed k ≥ 2, however this conjecture is widely open."
- Attackability: 1 (Rudin-hard in the residual case omega(q) > c N^{1/k}).

### P415 Refined Rudin conjecture: {24n+1} maximizes the number of squares (AX3-060) -- STATUS: STILL OPEN
- Evidence:
  - Bombieri-Granville-Pintz, Duke 66 (1992): Q(N; q, a) <= sqrt((8/3)N) + o(sqrt N), with the maximum attained
    only by 24n-23, provided q << exp(c log N log log N) and N is large (quoted in the deep-status file).
  - Gonzalez-Jimenez-Xarles, arXiv:1301.5122 (LMS J. Comput. Math. 17 (2014)): verified for 6 <= N <= 52.
  - The Zenodo preprint 10.5281/zenodo.24711079 (Dec 2026; unrefereed) claims the strong and super-strong forms for
    q with at most (1-eta) log_2 N odd prime factors, and for all q under abc (k >= 4 form).
- Searches done: `abs:"Rudin" AND abs:"squares" AND abs:"arithmetic progression"`; deep-status file
  targets/kth-powers-ap/STATUS.md, Section 3.6.
- Most recent source confirming openness: the Zenodo preprint (Dec 2026) lists as its open problem (3): "Show
  unconditionally that Q_k(N;q,a) ≤ ρ_k(q,a)|J_k(N;q,a)| + o(N^{1/k}) also when κ_k(d) ≥ N^{1−o(1)}" (quoted in the
  deep-status file).
- Attackability: 2. The small-N verification can be extended cheaply but is low value, and a proof is Rudin-hard.

### P416 Lower the exponent of d(q) in the Bourgain-Demeter bound for k-th powers in progressions (AX3-061) -- STATUS: PARTIALLY SOLVED
- Evidence: verdict copied from targets/kth-powers-ap/STATUS.md ("PARTIALLY SOLVED").
  - Exponent 0 times log d(q) is already in the literature, which Bourgain-Demeter and later papers missed:
    - Konyagin-Steger, Math. Notes 55 (1994) 596-600, Theorem 1: count <= C_k N^{1/k} + 2k^{omega(q)+1};
    - Letendre, arXiv:1810.11436, Corollary 2.8: count <= C_k N^{1/k} log(2 d(q)).
  - A status check added an additive form, C_k(N^{1/k} + omega(q)), unaudited at the time. Update (Dec 5 2026, this project; passed hostile audit and blind reconstruction): the additive form is proved with explicit C_k (paper kth_powers, Theorem A; at most 4 sqrt N + 8 omega(q) squares when q >= 2, Theorem B).
  - Novakovic, arXiv:2607.15895, is a 2026 variant note.
- What remains: removing omega(q) entirely (BD conjecture (1); for k = 2 this is Rudin's conjecture).
- Searches done: see the deep-status file (arXiv, S2 and OpenAlex citation scans, 12 web searches).
- Most recent source confirming openness: per the deep-status file, the Zenodo preprint 10.5281/zenodo.24711079
  (1 Dec 2026) and Kravatskiy, arXiv:2611.37753 (27 Nov 2026), both treat the 2^{omega(q)} root count or BD as the
  state of the art.
- Attackability: 4. Writing up and auditing the additive bound (deep-status Theorem A) is a quick, citable partial
  result.

### P417 Siegel-mass cap conjecture: (n-1)-tuples of lattice points on spheres in small caps, n >= 5 (AX3-062) -- STATUS: STILL OPEN
- Evidence: verdict copied from targets/siegel-caps/STATUS.md: "STILL OPEN for every n >= 5".
  - n = 3: Bourgain-Rudnick-Sarnak.
  - n = 4: Bourgain-Demeter, arXiv:1811.12828.
  - The literature has no proof or claim for n >= 5. The four S2 citers include Demeter, arXiv:2611.29806.
  - A candidate n = 5 proof by the project is under audit (targets/siegel-caps/NOTE.md, claim C1).
- Searches done: `abs:"Siegel mass formula" AND abs:caps` (1); S2 citers of arXiv:1811.12828 (4); the
  deep-status file's searches.
- Most recent source confirming openness: Demeter, arXiv:2611.29806 (Nov 2026), Remark 1.4, as quoted in the
  deep-status file: the related 5D lattice input "requires substantially more involved number theory".
- Attackability: 4 (active target; precise, with numerics available for moderate lambda).

### P419 Discrete multiplier estimates (eq:49) for q-balls, and the difference estimate for B^2 (AX3-065) -- STATUS: PARTIALLY SOLVED
- Evidence: the goal behind the B^2 difference estimate has been reached by other means. Dimension-free l^p bounds
  for the full B^2 maximal function for all p > 1 are in Mao, arXiv:2609.10083; Jin-Su, arXiv:2609.08433; and
  Hormozi-Niksinski-Wrobel, arXiv:2609.10763.
  - These papers use asymptotic expansions of the multiplier for t ≲ d and finite differences. Grepping their TeX
    sources found no proof of the third inequality of (eq:49), |m_{N+1} - m_N| ≲ 1/N-type, as stated by BMSW.
  - Mirek-Szarek-Wrobel, arXiv:2609.24030, prove dimension-free bounds for differences of cube averages (q =
    infinity).
- What remains: (eq:49) for B^q, q in [1, infinity), including the B^2 difference inequality as stated.
- Searches done: `abs:"dimension-free" AND abs:"discrete" AND abs:"maximal"` (17); TeX sources of the three 2026
  ball papers grepped for difference estimates and for references to BMSW.
- Most recent source confirming openness: no source states (eq:49) for B^q. The 2026 papers bypass it.
- Attackability: 3. The multipliers are explicit, and the new uniform asymptotic expansions (Mao; Jin-Su) might
  directly yield the B^2 difference inequality. This is checkable numerically for d up to about 30.

### P428 Partially complete exponential sums (eq:75); the case P(m_1, m_2) = m_1^2 m_2 (AX3-072) -- STATUS: STILL OPEN
- Evidence: Bourgain-Mirek-Stein-Wright (BMSW), arXiv:2209.07358 v4 (Forum Math. Pi 11 (2023) e23), section "More
  about Conjecture con:3". None of its 22 S2 citers (through 2026) treats m_1^2 m_2. The 2026 survey by Mirek,
  arXiv:2602.11344, keeps the related conjectures open.
- Searches done: S2 citers of arXiv:2209.07358 (22); TeX sources of arXiv:2209.07358v4 and arXiv:2602.11344
  grepped.
- Most recent source confirming openness: BMSW v4 (2023): "A proof of Theorem [main0] for polynomials of this type
  as well as Conjecture [con:1] will require a deeper understanding and substantially new methods."
- Attackability: 2.

### P429 Sharp multi-parameter Vinogradov mean value theorem via decoupling (AX3-073) -- STATUS: PARTIALLY SOLVED
- Evidence: Guo-Zorin-Kranich, arXiv:1811.02207 (Adv. Math. 360 (2020)), prove l^pL^p decoupling for moment
  manifolds of Arkhipov-Chubarikov-Karatsuba systems. Their Corollary gives the sharp J_s(X; D(k, <= k)) ≲
  X^{2s gamma + eps}. This is the sharp ACK-type mean value theorem over cubes [1, X]^d.
  - BMSW (2022/2023) do not cite it.
  - The sharp version for boxes with independent side lengths (M_1, M_2), uniform in their ratio, was not found.
    This is the genuinely multi-parameter setting of BMSW's two-parameter Weyl inequality (their Proposition 22).
- What remains: sharp mean values over anisotropic boxes [M_1] x [M_2], with uniform dependence on both
  parameters.
- Searches done: `abs:"multi-parameter" AND abs:"Vinogradov"` (0 hits); `(abs:multiparameter OR abs:"multi-parameter"
  OR abs:"multi parameter") AND abs:"mean value"` (2 irrelevant hits); `abs:"Arkhipov" AND abs:"Chubarikov"` (3); S2
  citers of arXiv:1811.02207 filtered by multi|parameter|rectang|anisotrop|box; GZK TeX source read.
- Most recent source confirming openness: BMSW v4 (2023): "A multi-parameter Vinogradov's mean value theorem was
  investigated in [ACK], but the bounds are not optimal." This was written without reference to GZK, so its
  remaining content is the anisotropic case.
- Attackability: 2.

## Problems with attackability >= 4

- P299 (5): PNT for monotone Boolean functions. The sharp lower bound is already published (J. Anal. Math. 2014).
  A desk-checked argument for the matching upper bound exists and is an active target
  (targets/monotone-pnt/NOTE.md). Only an audit is needed.
- P297 (4): which (d, nu) admit relations for every algebraic sigma. d = 2 was settled in Oct 2026 (Axioms 15, 765).
  The elementary, precise, numerically testable case d = 3 with integer shifts is open, so a theorem or a local
  obstruction for nu = 4 is plausible.
- P328 (4): additive energy of SL_2(Z). The full conjecture is hard. A new full-ball bound N^{13/3+eps} is drafted
  (targets/sl2-energy) and awaits audit, which would beat the trivial N^5 in print.
- P416 (4): lower the exponent of d(q). The literal question is already answered (Konyagin-Steger 1994, Letendre
  2018). An additive improvement C_k(N^{1/k} + omega(q)) is drafted (targets/kth-powers-ap, Theorem A) and is a
  quick, citable deliverable after audit.
- P417 (4): Siegel-mass cap conjecture for n >= 5. The literature has nothing for n >= 5. A candidate n = 5 proof is
  under audit (targets/siegel-caps), and the problem is precise with cheap numerics.
