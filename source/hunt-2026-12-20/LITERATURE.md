# Literature checks, hunt of 20-21 December 2026

Every non-green problem (222 red, 33 half) is checked again for work that answers it.
Raw reports: lit/L01.md ... lit/L15.md (one per batch). Second-reader checks: lit-checks/<id>.md.
A literature resolution is applied to the catalog only after a second reader confirms it.

## Batches

| Batch | Problems |
|---|---|
| L01 | P106 P109 P112 P113 P122 P130 P132 P133 P135 P136 P138 P139 P140 P141 P143 P147 P150 P151 |
| L02 | P152 P156 P161 P162 P163 P165 P178 P181 P183 P189 P190 P191 P192 P210 P212 P213 P216 P218 |
| L03 | P231 P233 P244 P246 P256 P257 P258 P262 P263 P291 P301 P302 P303 P304 P306 P308 P311 P315 P317 |
| L04 | P318 P319 P322 P334 P341 P350 P355 P376 P382 P391 P399 P400 P401 P402 P411 P412 P413 P422 P423 |
| L05 | P101 P102 P103 P105 P126 P158 P202 P203 P215 P224 P225 P232 P235 P237 P238 P240 |
| L06 | P243 P249 P259 P261 P264 P265 P266 P268 P269 P273 P276 P286 P287 P288 P290 P296 |
| L07 | P297 P298 P305 P310 P312 P320 P321 P326 P331 P332 P333 P340 P347 P348 P349 P351 |
| L08 | P352 P354 P357 P363 P364 P373 P374 P377 P378 P379 P386 P393 P394 P414 P415 |
| L09 | P010 P019 P020 P023 P024 P028 P032 P034 P045 P046 P059 P063 P072 P075 P087 P090 P117 P119 P121 P168 P205 |
| L10 | P206 P219 P223 P292 P293 P300 P316 P338 P344 P358 P365 P368 P369 P370 P372 P385 P387 P406 P407 P408 P418 P429 |
| L11 | P056 P086 P145 P146 P169 P171 P175 P197 P295 P324 P335 P336 P345 P395 P403 P307 |
| L12 | P098 P248 P251 P260 P270 P329 P330 P337 P339 P342 P359 P371 P375 P416 P289 |
| L13 | P064 P073 P089 P116 P164 P185 P226 P277 P280 P281 P284 P426 P428 P058 P062 P092 |
| L14 | P041 P049 P050 P054 P061 P067 P068 P069 P070 P110 P404 P027 P060 P018 P076 |
| L15 | P003 P014 P030 P037 P040 P047 P217 P021 P022 P026 P031 P035 P128 |

## Findings

| Problem | Finding | Source | Second reader | Applied |
|---|---|---|---|---|
| P171 | eps = 1/6 holds for N <= p^(3/2): I(P,L) <= 3(mn)^(2/3) + m + n + mn/p | Lewko, arXiv:2609.27023 v3, Thm 1 (4); Miao-Xie, arXiv:2609.35190 (both unrefereed); the project's audit of Lewko's proof (10 Dec 2026, for P252) was VALID | CONFIRMED-SOLVED (lit-checks/P171.md; Lean rebuilt) | yes, 19:41 PT: yellow, SOLVED (claimed) |
| P023 | Sidon decomposition for Z (the last open case, Gamma=Z) | M. Lewko, Lean 4 github.com/mrklwk/sidon-decomposition (Palomar PALOMAR-2026-12-15-000051); OpenAI Codex, no human review | CONFIRMED-SOLVED (reader rebuilt under 6 kernels, lit-checks/P023.md) | yes, 20:12 PT: yellow, SOLVED (claimed) |
| P205 | negative for every p > 3 (Fourier moduli determine the winding number iff p <= 3) | Tao-Zou, arXiv:2612.23661 v1, Thm 1.2 (ii) + Thm 1.1 (human authors responsible; ChatGPT-assisted; unrefereed) | CONFIRMED-SOLVED (lit-checks/P205.md) | yes, 19:52 PT: yellow, SOLVED (negative; claimed; unrefereed) |
| P319 | Poisson statistics Anderson-Bernoulli all small coupling | Yi Han arXiv:2610.21268v2 (human, GPT-6-assisted) Thm1.1 all lambda!=0; Lean REBUILT by reader, 3 std axioms | CONFIRMED-PARTIAL (IDS-unfolded limit proved; Bourgain's linear-scale needs IDS differentiability, not established); lit-checks/P319.md | half-disk at assembly |
| P070 | exponent 2/3 fixed (n^{2/3}/(log)^{5/6} <= R_inf(n) <= 2n^{2/3}); asymptotic order open up to (log n)^{5/6} | Friedland, arXiv:2610.36917 v2, Thm 7.1; Friedland-Naor-Youssef, arXiv:2608.21112 v2, Thm 1 (unrefereed; one step AI-generated then verified) | CONFIRMED-PARTIAL (lit-checks/P070.md) | no disk change; PARTIALLY SOLVED (claimed) + sheet citation upgrade at assembly |
| P020 | exponent 2/3 fixed (m_sin(N) >= cN^{2/3}exp(-...); Bourgain's upper bound cN^{2/3}); order of magnitude (what Bourgain asks, Orsay 83-01 p. III.4) open up to a subpolynomial loss | Hu, arXiv:2612.02554 v2, Thm I.1.1 (AI-assisted, author responsible, unrefereed) | CONFIRMED-PARTIAL (lit-checks/P020.md) | no disk change; citation upgrade to the Orsay source at assembly |
| P152 | conjecture claimed false (disproof of the subpolynomial-growth conjecture) | Chen, Hexagon 2612.00529 v2, Thm 1.2(ii) (partly AI-generated; "some parts checked by a human") | NOT CONFIRMED (lit-checks/P152.md): AI rule not met | no; OPEN, "claimed disproof (not accepted)" note at assembly |
| P030 | H^inf(D) fails AP; A(D) fails UAP | Liu-Shen arXiv:2612.20622 v1; Lean no_ap (15 axioms, 14 textbook + authors' Calkin) | YELLOW APPLIED + DOUBLE-CONFIRMED (reader A bc-55c20e34 + reader B bc-e32dbe81; both audited Calkin-free route; authors DO take responsibility but await independent verification -> audited-by-project route, as P079) | SOLVED (negative; claimed; unrefereed; audited by this project) |
| P112 | L^p bound for toral eigenfunctions on T^2, all p, constant independent of eigenvalue (n=2 FULL; n>=3 open) | Zhang-Zhang arXiv:2612.21341 v1 Thm A via OpenAI Vojta; Lean REBUILT + kernel-checked by this project | CONFIRMED-PARTIAL (lit-checks/P112.md) | half-disk decision at assembly (strong: formal n=2) |
| P175 | k-fold Erdos-Szemeredi sum-product over Z (Bourgain-Chang (ii)) | AAC Lean ErdosSzemeredi.Statement (ManyTerms, F=Q) + Sernau erdos_szemeredi_iterated, both Sutherland-checked | CONFIRMED-SOLVED; reader derived sheet statement in Lean (lit-checks/P175.md) | yes, 20:20 PT: yellow, SOLVED (claimed) |
| P054 | dimension-free maximal bound, all centred/symmetric convex bodies, all n, all p | Z. Wang arXiv:2612.20851 v2 Thm A (AI-assisted; conditional on KLS, Bizeul-Klartag-Lehec arXiv:2610.05474) | CONFIRMED-SOLVED; reader audited full chain, no gap cond. on KLS (lit-checks/P054.md) | yes, 20:12 PT: yellow, SOLVED (claimed; unrefereed) |
| P404 | dimension-free r-variation = Bourgain-Mirek-Stein-Wrobel conjecture | Z. Wang arXiv:2612.20851 v2 Cor 3.24 (conditional on KLS) | CONFIRMED-SOLVED (lit-checks/P404.md) | yes, 20:12 PT: yellow, SOLVED (claimed; unrefereed) |
| P106 | K_p(S_N) bounded for 2 < p < 6 on T^1 (the sheet's stated question); T^d family d>=3 still open | Deng-Fan-Guo-Guo-Luo arXiv:2609.18670 v2, Cor. 1.2 (human authors who verified an LLM proof; unrefereed) | CONFIRMED-SOLVED (lit-checks/P106.md) | yes, 19:58 PT: yellow, SOLVED (claimed; unrefereed) |
| P406 | NEW PARTIAL: part of the range | Cen-Gao-Zhang-Zhang, arXiv:2610.21730, Thm 6.1 (human, unrefereed); the rest only in an unverified AI note | not needed (no disk change) | sheet at assembly |
| P418 | dimension-free weak (1,1) for centred Euclidean-ball maximal operator | Wang-Yu-Zhang-Zhang-Zhao arXiv:2612.15441 v3 Thm B (human, AI-assisted) | CONFIRMED-SOLVED; audited, no error in parts checked (lit-checks/P418.md) | yes, 20:26 PT: yellow, SOLVED (claimed; unrefereed) |
| P338 | NEW PARTIAL: curved Kakeya and Nikodym sets have Hausdorff dimension n under (H) and (B); the L^p conjecture is untouched | He-Jian, arXiv:2612.20861 v1, Thms 1.1-1.2 (AI-developed, author takes responsibility; uses the all-dimension Kakeya maximal estimate of openai/math 079) | not needed (no disk change) | sheet at assembly |
| P232 | Cilleruelo-Granville lattice points on short arcs | Radomskii arXiv:2612.26799 Cor 1.2 (human; input = OpenAI Lean jointRadicalBound) | CONFIRMED-SOLVED (lit-checks/P232.md) | yes, 20:26 PT: yellow, SOLVED (claimed) |
| P315 | N_{F,C} >> lambda, via B_lambda = O(1) and Bourgain-Rudnick Thm 1.1 | Radomskii as for P232; Bourgain-Rudnick, Israel J. Math. 207 (2015) | running (with P232) | no |
| P316 | int_C |F| >> ||F||_2, via B_lambda = O(1), Bourgain-Rudnick Thm 1.3 and the L^2 lower bound | as for P315 | running (with P232) | no |
| P109 | periodic Airy/KdV L^8 Strichartz on T^2 | Davidson-Wooley hexagon:2612.01303 Thm 1.5 (k=(1,3),K=4) conditional on weak Bombieri-Lang = AAC Lean BombieriLang (Sutherland) | CONFIRMED-SOLVED; reader audited the deduction VALID (lit-checks/P109.md) | yes, 20:20 PT: yellow, SOLVED (claimed; unrefereed) |
| P116 | Rokhlin multiple mixing for one transformation | OpenAI family 145 Thm 1.1, Lean OAI.Rokhlin.mixing_all_finite_orders (Toledo/MathVet re-certified, bodies compared) | CONFIRMED-SOLVED (lit-checks/P116.md) | yes, 20:32 PT: yellow, SOLVED (claimed) |
| P277 | Sarnak's Mobius disjointness conjecture (via Chowla-under-GRH + formal GRH + EKLR) | Vojdanovski Palomar PALOMAR-2026-12-18-000089 (Codex); openai/math 384 (Sutherland-checked); EKLR DCDS 2017 (refereed) | CONFIRMED-SOLVED (claimed): reader bc-24ed8710 (lit-checks/P277.md; composed builds Lean Pool @9504d6a, Pouly PALOMAR-2026-12-19-000126) + fresh-VM rebuild audit bc-43a17406 (lit-checks/P277-rebuild.md: full build from source, 3 std axioms by proof-term walk, Lean kernel re-check of all 8,231 non-core modules, GRH statement = Mathlib LFunction nonvanishing, (Ch) derived in Lean)  | YELLOW APPLIED 21 Dec 20:15 PT, SOLVED (claimed) |
| P281 | Mobius orthogonality for rank-one / uniquely ergodic zero-entropy models (corollary of P277) | as P277 | CONFIRMED-SOLVED (claimed) as a corollary of P277 (lit-checks/P281.md; rank-one symbolic model has zero entropy, p(h_m) <= (h_m+1)^2, re-checked by bc-43a17406)  | YELLOW APPLIED 21 Dec 20:15 PT, SOLVED (claimed), with P277 |
| P428 | Bellow-Furstenberg (SHEET ERROR: quoted estimate is false) | Hejna-Lyzwa-Kim-Langowski-Mirek-Song-Wright arXiv:2607.18160 v2 Thms 1.7/1.8 (six human, no AI) = BMSW Conj 1.22 | CONFIRMED-SOLVED (corrected); lit-checks/P428.md | yes, 20:26 PT: yellow, SOLVED (claimed; unrefereed) |
| P062 | NEW PARTIAL: Bishop's b_d=1/(d-1) refuted; D_d <= d-2/3, D_3 < 102/49; exact value open | Colbrook-Sadeghi arXiv:2612.11001 (Lean PALOMAR-2026-12-14-000025); Badger-Jain arXiv:2612.15393 (human) | not needed | sheet at assembly |
| P058 | NEW PARTIAL: dyadic case formal; super-lacunary and two-summand open | openai/math 084 (Comparator-accepted); Iosevich-Yavicoli arXiv:2611.02454 (human exposition); Kovac Hexagon 2610.00176 | not needed | sheet at assembly |
| P073 | NEW PARTIAL: Columbus list item 1 (L^1 along squares) answered negatively (refereed); Salem Q2 open | Buczolich-Mauldin, Ann. of Math. 171 (2010) | not needed | sheet at assembly |
| P426 | NEW PARTIAL: special cases only (linear averages n..kn a.e., incl. primes; two commuting maps) | Qiu Hexagon 2612.03576 (AI); openai/math 154 (unformalized); Lean PALOMAR-2026-10-18-000026 | not needed | sheet at assembly |
| P056 | Chowla's cosine problem (ORDER of M_2(n); Chowla benchmark ~n^{1/2}) | counterexample cosine_counterexample (shengtongz @23b05e1a, Palomar 000032) DISPROVES Chowla's ~n^{1/2} (M_2=o(sqrt n) along a seq); Lean REBUILT by reader (6 kernel checkers, 3 std axioms) | CONFIRMED-PARTIAL -- sheet asks the ORDER (open, exponent in [1/5,1/2)); Chowla CONJECTURE disproved. Disk stays red/half at assembly | sheet: flip Chowla conj to disproved, what-remains=order [1/5,1/2); add Shankar/Bedert |
| P145 | NEW PARTIAL: the 3b constant C_3b in [1.79248, 1.82379] | singletaps Palomar PALOMAR-2026-12-20-000009 (lower, Lean, AI); G. Du Palomar PALOMAR-2026-12-19-000272 (upper 414/227, Lean, AI-assisted) | not needed | sheet at assembly |
| P197 | NEW PARTIAL: incidence bound for degree-d curves over any field (not ST strength) | Makhul-Warren, arXiv:2612.28842, Thm 1.1 (via Lewko) | not needed | sheet at assembly |
| P345 | NEW PARTIAL: paraboloid case of Bourgain-Demeter (17) for all n >= 4 (sphere case open) | X. Hu, Hexagon 2612.03070, Thm 1.1 ("generated primarily by AI", author "yet to fully appreciate"; no formal proof) | not needed | sheet at assembly |
| P403 | NEW PARTIAL: discrete Z^d (d>=3), iid, small delta, sharp kernel decay -3d (continuum/general-mixing form open) | Bhagwati-Lemm, arXiv:2612.20372, Thm 1.1 | not needed | sheet at assembly |
| P092 | (d,2)-Besicovitch sets have positive measure for EVERY d (not only d=5): Oberlin's refereed lift + the Lean Kakeya maximal bound in all dimensions | M2 (lit/M2.md): Oberlin, MRL 14 (2007), Prop 3.1; Lean KakeyaPalomar.sharpMaximalBound (Lewko Palomar) and openai/math 079 kakeya_maximal | CONFIRMED-SOLVED (claimed): reader bc-8440271b (lit-checks/P092.md): Lean Kakeya maximal bound rebuilt from source (1,887 modules, 3 std axioms, Comparator with nanoda + Lean kernels); statement = Oberlin's hypothesis (12), k=2, p=d-1; Oberlin's journal paper states the limiting step; implication also stated by Bell-Fleissner-Kates-Keleti arXiv:2610.37419v2  | YELLOW APPLIED 21 Dec 20:15 PT, SOLVED (claimed); project's own d=5 proof credited in the Solution text |
| P117 | Falconer distance conjecture threshold d/2 (all d) | OpenAI family 073 + TWO human proofs arXiv:2611.14867, arXiv:2611.13789; Comparator-replayed | CONFIRMED-SOLVED (lit-checks/P117.md) | yes, 20:26 PT: yellow, SOLVED (claimed) |
| P072 | Bourgain planar C^inf Zygmund differentiation (L^2) | Z. Long arXiv:2612.22769 v2 Cor 1.2 (AI-assisted, human responsible) | CONFIRMED-SOLVED; scope confirmed planar L^2, audited VALID (lit-checks/P072.md) | yes, 20:26 PT: yellow, SOLVED (claimed; unrefereed, AI-assisted) |
| P087 | Bernoulli convolution at lambda=2/3 has L^2 density | Banthia Palomar PALOMAR-2026-12-14-000027 (Codex, kernel-checked, no human review); OpenAI family 153 Thm 5.1 lead | NEW PARTIAL (specific value) | sheet at assembly |
| P061 | Mahler conjecture / reverse Santalo | OpenAI family 087, Lean symmetric_mahler (= Mahler ineq exactly, sharp, Hanner equality); project REBUILT all 539 modules, leanchecker, 3 std axioms, faithful to Mathlib | YELLOW APPLIED (SOLVED (claimed)); lit-checks/P061.md | DONE |
| P224 | squarefree OR prime in (t0, t0+N^eps]: squarefree half YES (claimed), primes open | Alpoge-Anon-Claude Lean SquarefreeInShortIntervals (Sutherland-checked); Granville IMRN 1998 via abc | CONFIRMED-PARTIAL (lit-checks/P224.md) | half-disk decision at assembly (with P319/P070/P020) |
| P225 | NEW PARTIAL: Pomerance-Shparlinski Thm 3 (conditional on ERH for Dedekind zeta) now unconditional, fixed g | formal ERH: Alpoge-Anonymous-Claude ExtendedRiemannHypothesis; openai/math 384 (math.mit.edu/~drew/erh) | not needed (no disk change) | sheet at assembly |
| P231 | uniform L^2 restriction for eigenfunctions on general C^2/C^inf curves on T^2, constant (L,K)-only | OUR Theorem A (CONSTRUCTOR.md) from Radomskii arXiv:2612.26799 Cor 1.2 | AUDIT VALID WITH MINOR FIXES (bc-552f1a0d) + BLIND RECONSTRUCTED (bc-1b8d4f4b, different route, C_0=91); conditional on Radomskii Cor 1.2  | both green gates passed; disk decision put to the owner, not applied |
| P050 | large dilates of triangles in planar positive-density sets (Bourgain ICM 1986) | Hexagon 2611.00302 v1 (Durcik) + Palomar Lean Auto.triangles_in_the_plane (3 kernels) | CONFIRMED-SOLVED for the stated planar question (lit-checks/P050.md) | yes, 20:32 PT: yellow, SOLVED (claimed) |
| P382 | BKM uniform mixing (Oh-Winter all q coprime to q_0) | arbitrary-q extension CLAIMED (Sarkar Adv.Math.409(2022) remark after Thm1.3 via He-de Saxce; restated arXiv:2606.18674v1 proves only cusped case) but proof NOT WRITTEN OUT | CONFIRMED-PARTIAL, stays OPEN (red); SHEET ERROR; lit-checks/P382.md | sheet fix at assembly |
| P161 | Bourgain-Brezis bounded-primitive estimate in every dimension (claimed; unverified) | Dai-Deng-Shi-Wu-Yang arXiv:2608.07845 Thm 1.1 (AI-assisted "TARS"; Lemma 4.5 unchecked; Arsenio attribution concern) | read and audited by this project on 22 December (lit-checks/P161.md): proof found correct, passage to the torus written out | yellow (claimed) |
| P210 | NEW PARTIAL: all integer s and the full Bessel scale; fractional s, p>2, l<d-kappa not stated anywhere (settled in the extension: targets/bb-bounded-primitives; it also follows by traces from dimension n+1) | Dai-Deng-Shi-Wu-Yang arXiv:2608.07845 Thm 1.1 | not needed | sheet at assembly |
| P189 | NEW PARTIAL (minor): 1D cubic random DNLS second moment bounded to a long time | Mi-Sun-Wang-Zhao arXiv:2612.26818 (human; ChatGPT only for editing) | not needed | sheet at assembly |
| P206 | NEW PARTIAL: pairs with different winding numbers, hat f = hat g off 6Z (not the +- relation at every frequency) | Tao-Zou arXiv:2612.23661 Thm 1.1 | not needed | sheet at assembly |
| P344 | NEW PARTIAL: full n=2 parabola constant-loss decoupling 2<=p<6 (n>=3 open) | J. Du arXiv:2612.14426 v1 Thm 1.1 (AI-generated; Lean on request) | not needed | sheet at assembly |
| P067 | NEW PARTIAL (our unaudited deduction; log-power, not constant): |||t|||_K within log n of |t|_2 | Bizeul arXiv:2607.29458 v3 Thms 1.2, 1.4 via the sheet's CGS identity | not needed (not audited) | sheet at assembly |
| P018 | NEW PARTIAL: dimension-free optimal-order bound d(V,l_inf) <= lambda/(22-21 lambda) for lambda<22/21 | Deregowska-Lewandowska arXiv:2612.13590 (human, unrefereed) | not needed | sheet at assembly |
| P076 | NEW PARTIAL: same Deregowska-Lewandowska bound; main question (lambda bounded from 1) open | Deregowska-Lewandowska arXiv:2612.13590 | not needed | sheet at assembly |
| P355 | NEW PARTIAL: concurrent human prior art for our verified T^2 result | Yang arXiv:2612.30487 (rank-two unit-time exponent); Liang-Shen-Wang arXiv:2609.21069 | not needed (affects our progress note) | sheet at assembly |
| P423 | both items negative in dimension 2: two unforced planar flows with the same datum and vorticity in L^p, every p < infinity; no continuous extension of the solution operator to L^2(R^2) or to L^2(T^d), d >= 2 (our deduction; on R^2 also in Lean); finite-energy flows on R^d, d >= 3: open | Choi arXiv:2610.37653v1 Thm 1.1 (Lean rebuilt by the reader); Hou-Qin-Song-Zhang arXiv:2610.40553v1 Thm 1.2; Tao Tao, Haiqi Zhang (manuscript; Lean PALOMAR-2026-10-28-000008); all unrefereed | CONFIRMED-SOLVED (lit-checks/P423.md) | yes, assembly of 22 Dec: yellow, SOLVED (claimed; negative, dimension 2) |
| P162 | t^eps growth of Sobolev norms for smooth potentials random in time: the remark belongs to a theorem with no condition on the time dependence; it does not ask for logarithmic growth | Bourgain, J. Anal. Math. 77 (1999), Prop. 1; Delort, IMRN 2010, Thm 1.1 (both refereed) | CONFIRMED-SOLVED (lit-checks/P162.md) | yes, assembly of 22 Dec: yellow, SOLVED |
| P415 | Refined Rudin: Q(N;24,1) maximal squares | Cheng alphaXiv 2612.bcg Thm1 large-N (via Sutherland-checked OpenAI sharp_higher_abc; derivation unformalized) + Smith Lean 6..156 & N>=17877; MIDDLE 157..17876 NO checked source | CONFIRMED-PARTIAL (not yellow); lit-checks/P415.md; sheet openness source (GeWu) stale | PARTIALLY SOLVED (claimed) + half-disk at assembly |
| P414 | Rudin's conjecture Q_k(N) << N^{1/k}: k=2 now unconditional | Kravatskiy arXiv:2611.37753 via formal abc (OpenAI ClassicalABC, Sutherland pass); Cushman-Glidewell arXiv:2612.27034 | NEW PARTIAL (k=2; k>=3 open) | sheet at assembly |
| P375 | Markoff strong approximation every prime (SHEET ERROR: stale "what remains") | Martin arXiv:2510.07577 Thm 1.1 (human, all p outside 1/17280); Jiang arXiv:2611.24452 (p>10^180) | SHEET ERROR + NEW PARTIAL | sheet at assembly |
| P373 | G_{9/2} mean value (SHEET ERROR: stale Li-Yang 2023) | Hu Hexagon 2612.00121 Prop 11.1 (4<q<6); Hu Zenodo 22963990 | SHEET ERROR (PARTIALLY SOLVED stands) | sheet at assembly |
| P374 | I(t,t^theta) 2nd moment: RH gives (log t)^{1+o(1)}; sharp O(log t) only asserted | Alpoge ExtendedRiemannHypothesis + Ivic Hardy-Ramanujan J. 32 (2009) Thm 1 | decision: accept remark -> RH-resolved, else NEW PARTIAL | candidate |
| P345 | Bourgain-Demeter energy conjecture, PARABOLOID half, all n>=4, polylog loss | Xiyu Hu Hexagon 2612.03070 v3 (Primarily AI-generated; no priority claim; no Lean; sphere case open) | NEW PARTIAL | sheet at assembly |
| P377 | Markoff-type triple maps: giant orbit for density-one primes + transitivity large p | Kingsbury-Neuschotz arXiv:2603.04096 v4; Mizuno Lean PALOMAR-2026-09-02-000001 | NEW PARTIAL | sheet at assembly |
| P378 | Markoff numbers: uniqueness for all m >= tower M* | Doan Hexagon 2612.00839 v5 via Alpoge Vojta/abc; W.Y.Chen density one | NEW PARTIAL | sheet at assembly |
| P386 | Hypothesis K* all k>=3 (G~(k)<=2k+1) from weak Bombieri-Lang | Davidson-Wooley Hexagon 2612.01182 v2 (Alpoge BombieriLang + OpenAI Thm C; Lean pending) | NEW PARTIAL | sheet at assembly |
| P352 | diagonal Vinogradov main conjecture at lambda=1 from weak Bombieri-Lang | Davidson-Wooley Hexagon 2612.01303 v1 | NEW PARTIAL | sheet at assembly |
| P329 | sparse OSE m=O((d+log 1/delta)/eps^2) for subspaces | Heidary arXiv:2609.02978 + Lean Palomar (Codex); Mai-Rao arXiv:2609.22548 | NEW PARTIAL (general T open) | sheet at assembly |
| P342 | explicit affine extractor, output (1-delta)k | Chattopadhyay arXiv:2612.20055 Thm 3.1 (ChatGPT Astra; no formal proof) | NEW PARTIAL | sheet at assembly |
| P151 | smooth T^2 datum with ||u(t)||_{H^s} -> infinity | X. Chen hexagon:2612.00529 v2 Thms 1.1-1.3 (same paper as P152; AI-assisted, mix/some parts, no Lean) | RESOLVED-PREPRINT claimed (P152 precedent: not accepted without audit) | candidate |
| P040 | BCLT memoir open problems (SHEET ERROR: stale) | Albiac-Ansorena Addendum, Positivity 26 (2022) No. 78 (REFEREED) resolves Problem 11.1 | SHEET ERROR (PARTIALLY SOLVED stands; add Addendum, drop 11.1) | sheet at assembly |
| P028 | converse of Bourgain's sign-sequence theorem | Eriksson AIRR ARR-2026-4ZYPFCET0B93P83H Thm 1.1 (full converse; AI-only, Lean checks only arithmetic) | NOT CONFIRMED (AI claim; not audited by us) | no disk change |
| P122 | polynomial (s-1) Sobolev-growth bound, square T^2 | X. Chen hexagon:2612.00529 v2 Thm 1.3; K. Yang arXiv:2612.30487 | NEW PARTIAL | sheet at assembly |
| P133 | L^2 mass decomposition (atoms >= ||Q||^2), not quantization | Lei Zhang arXiv:2612.14629 Thm 1.1 (Codex); Kwak-Kwon arXiv:2602.21968 | NEW PARTIAL | sheet at assembly |
| P139 | focusing critical Gibbs mass threshold (2022 result sheet missed) | Oh-Sosoe-Tolomeo, Invent. Math. 2022, arXiv:1709.02045 | NEW PARTIAL (add to sheet) | sheet at assembly |
| P147 | quasi-periodic 1/(2k) IDS exponent sharp (general-potential reading false) | Ye-You arXiv:2611.15014 Thm 1.1 | NEW PARTIAL | sheet at assembly |
| P312 | Free parabolic pair / Kim-Koberda | rational case: ALL rational q, 0<|q|<4 give non-free group (covers open 67/17,74/19,75/19); Lean PALOMAR-2026-12-18-000042 / Hexagon 2612.01692v1, std axioms, author CI+6 kernels; L07b read 3-pg proof, NO GAP | NEW PARTIAL (rational case claimed; irrational mu^2 open) | half-disk + sheet 'rational open' outdated, at assembly |
| P101 | large-values improvement in a T-range | Lewko PALOMAR-2026-10-11-000010 (Lean, AI-assisted) improves Guth-Maynard V^-4 term for N^{6/5}<=T<=N^{5/3} | NEW PARTIAL | sheet at assembly |
| P102 | F_K(D) lower bound | Zamir Hexagon 2612.03054 (AI-generated, not formalized) | NEW PARTIAL | sheet at assembly |
| P105 | monomial-curve Vinogradov at p=2K from weak Bombieri-Lang | Davidson-Wooley hexagon:2612.01303 Thm 1.5 (spheres/general open) | NEW PARTIAL | sheet at assembly |
| P225 | unconditional for [7] via formally-proved RH for Dedekind zeta | Pomerance-Shparlinski arXiv:0712.1081 Thms 2,3 + AAC ExtendedRiemannHypothesis / openai family 384 | NEW PARTIAL (fixed g) | sheet at assembly |
| P341 | (L04) Unterberger's claimed proof arXiv:2001.10956 WITHDRAWN 26 Oct 2026 | - | NO CHANGE (sheet note) | sheet at assembly |
| P412 | (L04) PARTIALLY SOLVED rests only on a never-appeared BJK announcement | Bourgain-Kachkovskiy arXiv:1811.09692 (in prep, never posted) | consider reverting to OPEN | assembly decision |
| P399 | (L04) sheet outdated | Z. Tao arXiv:2403.19550 v2; Cohen-Dyatlov arXiv:2609.30261 v2; Khalil JAMS 2026 | NO CHANGE (sheet note) | sheet at assembly |
| P402 | (L04) sheet outdated | same as P399 | NO CHANGE (sheet note) | sheet at assembly |
| P363 | Vinogradov-type J_k(P_n) for lattice points on circles | Zhang-Zhang arXiv:2612.21341 Thm A (a_x=1) gives J_k <= C|P_n|^k for k>=4 (rebuilt Lean); "almost all trivial" part not addressed | NEW PARTIAL candidate (needs its own reader) | sheet at assembly |
| P348 | Finitary Hasse principle for curves | Im-Larsen arXiv:2510.00750 (human, unrefereed): elliptic curves infinite rank over fields w/ f.g. Galois group; settles 'if' for pointed genus-1 | NEW PARTIAL (genus-1 no E-point, genus>=2 open) | half-disk + cite 2510.00750 (2019 survey outdated), at assembly |

### L07b no-change (swept, citations for reference)
P298 (Korolev-Rezvyakova 2021; no (log N)^{1-eps}); P310 (Calderon-Magee JEMS; nothing beyond 7/24 or Ehrman 5/16); P320 (Illarionov-Oganisyan 2612.16339 progressions only); P326 (Kadyrov et al 2610.16530, Guan-Wu-Wu 2611.15685: no uniform A/exp growth); P331 (no extension past Bourgain alpha<1/200); P340 (AI note 2611.00715 disputes independence step; not revised); P347 (Davidson-Wooley 2612.01303 only X^{3+eps}, trivial); P349 (BGS JAMS 2025; nothing on squarefree 9m^2-4).


### M1/M3 formal-map findings (21 Dec) -- GRH-gated and new partials

GATED ON the P277 GRH rebuild audit (bc-43a17406). If the AI formal GRH proof (openai/math 384 / Sernau / Alpoge-Claude) is confirmed axiom-free and faithful:
- P286 (BRS Ripley/Poisson on sphere): GRH-conditional upper bound K_r << N^2 r^2 (BRS arXiv:1204.0134, 1606.05880, Thm poisson) becomes unconditional. PARTIAL -- the asymptotic/lower bounds stay open. Half-disk at assembly at most.
- P287 (BRS nearest-neighbour exponential): GRH-conditional non-rigidity (nu <= c_4 dx, BRS Cor) becomes unconditional. PARTIAL -- the exponential law itself open.
- P225 (pseudopowers equidistribution): ERH-conditional Pomerance-Shparlinski arXiv:0712.1081 Thm equipower becomes unconditional (ERH for Dedekind zeta = openai 384 extended_riemann_hypothesis). PARTIAL -- improving [7] open.
- P416 (Rudin squares, k=2): conditional-now-unconditional via formal abc (abc-implies-Rudin composition not yet compiled). PARTIAL.
All four: partials, NOT full yellows even if GRH confirms.

### M1 new partials (formal/credited, half-disk-or-sheet at assembly)
- P414 Rudin k=2 FULL Lean proof (Kravatskiy arXiv:2611.37753 + OpenAI ClassicalABC, formalConjectures_rudin, author CI only); k>=4 Croot-Mao-Yip arXiv:2603.14654.
- P145 C_3b in [1.79248, 414/227=1.82379], both directions formal (Palomar 000009, 000272).
- P101 Lewko new large-values bound, N(sigma,T) << T^{(39/17)(1-sigma)+eps} (Palomar PALOMAR-2026-10-11-000010).
- P377 one sub-family formal (Palomar 000001 Mizuno); Kingsbury-Neuschotz 2603.04096, Jiang 2611.24452.
- P386 G~(k)<=2k+1 from weak Bombieri-Lang checked (Davidson-Wooley Hexagon 2612.01182v2; Lean build pending).
- P363 J_k<<|P_n|^k all k from Zhang-Zhang 2612.21341 Thm A (author Lean, unchecked) [also via P112 rebuild].
- P352 I_10 << N^{5+eps} from DW 2612.01303v1 (dilated question open).
- P105 p=2K for monomial curves (DW 2612.01303v1 Thm weights).
- P374 I(t,t^theta) << (log t)^{1+o(1)} every theta from Ivic HRJ 32(2009) Thm1 + checked RH (sharp O(log t) only a remark; agrees L08).
- P158 K_p(N) <~ (log N)^{1/2-1/p} for 2<p<4 (Demeter 2612.12411, Lewko 2612.14190, Wang-Xiong 2612.14403); Rudin O(1) open.
- P197 Makhul-Warren arXiv:2612.28842.
- P378 Doan Hexagon 2612.00839v5 (claimed, tower threshold).
- P305 Goel Hexagon 2612.01634v1 (claimed exp(eps r)).
- P345 X. Hu Hexagon 2612.03070v3 (claimed paraboloid, AI unchecked).

### M3 new partials
- P337 Alon-Bourgain Cayley-graph reduction (HUNT-PRODUCED; reader bc-76e62647).
- P067 log n bound (Eldan-Lehec LNM 2116 Thm1 + Bizeul M-bound; our deduction, L14 agrees).
- P219 formal (Palomar PALOMAR-2026-12-19-000297).
- P329 formal (SparseStackV3Submission.sparseStack_main).
- P375 NEW PARTIAL + SHEET ERROR (remaining: primes between 10^6 and 10^180).
- P338 He-Jian arXiv:2612.20861.
- P018/P076 near lambda=1 only.
- P206, P342, P344, P403, P406 (per L10-L12).

### Sheet errors to fix at assembly (M1/M3)
- P040 (Albiac-Ansorena, Positivity 26(2022) No.78); P375 (primes 10^6..10^180); P382 (Sec.7 of lit-checks/P382.md); P112 ("equivalently J_k" not an equivalence).

### Flags (watch / not applied)
- P264 "part claimed": Hexagon 2612.00715v1 (unchecked) argues a gap in Shkredov 2603.14116v2 Prop.35 (also Zhang 2605.02518 Sec.4); not revised. Bears on P264 status.
- Goel Hexagon 2612.05101v1 (21 Dec, NO formal proof) claims GRH for elliptic curves / all Sym^m / unitary Hecke twists over imag. quadratic -- extraordinary, unverified, DO NOT use.
- Zheng Hexagon 2612.02350v1 (unchecked, via AAC uniform BL) claims additive energy O(N^{2+eps}) for N squares (Chang's question; P158 context).
- P415: M1 downgrades to RESOLVED-UNFORMALIZED "record only, not a candidate" (rests on unformalized OpenAI 385); reader bc-0f2be288 authoritative.
| P262 | Abs. continuity A-B Furstenberg measure | Paik-Shmalo Zenodo 25158053 (AI, no proof assistant, paper-mill flag); L03 40-min hostile read found NO error but fails catalog AI rule | NO CHANGE (lead closed; not a candidate) | none |
| P256 | Nodal-arc width (Bourgain-Rudnick) | B-R arXiv:1012.3843 Thm 2 exponent 1 now UNCONDITIONAL via Radomskii 2612.26799 Cor 1.2 (their own remark, reader checked sec 5 rho=1-5delta) | NEW PARTIAL (arcs width>lambda^{-1+eps} have total length<lambda^{1-delta}; Conjecture 1 for EVERY arc open) | sheet at assembly |
| P233 | Uniform L^2 restriction, all curved | d=2 now via P231/Radomskii; d>=3 unchanged | NEW PARTIAL (sheet '(real-analytic, curved)' narrower than B-R conj eq23) | sheet at assembly |
| P246 | Vanishing order / nodal parallels of spherical harmonics | LIT: Nguyen-Dang 2611.35364v2, Greilhuber IMRN 2025. NEW lit: Xie Zenodo (doi:10.5281/zenodo.24433335 v1 / 25076675 v2) Cor 5.5 claims finitely many degrees for EVERY t (answers BR latitude question) -- but PAPER-MILL FLAG (57 Zenodo preprints Sep-Dec, no AI disclosure, no formal proof, unverified; rests on Prop 5.4 Gegenbauer irreducibility). HUNT attack: Thm A rational t0^2 + cone {2,5} (computer-assisted) | Xie NOT applied (fails catalog bar: unrefereed Zenodo, suspected paper mill, key Prop 5.4 for j >= 2 unchecked); hunt PARTIAL-CLAIM final (Thm A rational t0^2, Thm E cone xi=2 = {2,5}), unaudited  | no disk change |

### L03 no-change (swept)
P304 P306 P257 P317 P258 P263 P311 P308 P291 P301 P302 P303 P244 -- no applicable new source (each sheet's own verified bound stands). P315 already SOLVED (claimed) applied.
| P010 | Bourgain 1981 Problem 5: transl-invariant L^1 isomorphs | HUNT attack (targets/ti-l1-complemented): answered YES for every non-quasi-Cohen Lambda + 9 explicit classes (Thms 1-9); reduced to conjecture (*). NO counterexample. Thm1 known-in-substance (Lefevre-Li 2001), several are extensions of Kalton-Pelczynski | PARTIAL-CLAIM (problem stays OPEN/red); unaudited | our_progress sheet note at assembly; half-disk only if audited |

## Extension of 22 December: problems recorded as solved in the literature

These rows replace earlier rows for the same problems. The full solution text is in the Solution column of the README.

| problem | verdict | details |
|---|---|---|
| P045 | SOLVED | `lit-checks/P045.md` |
| P060 | SOLVED (Casazza–Pfander formulation) | `lit-checks/P060.md` |
| P067 | SOLVED (part claimed) | `lit-checks/P067.md` |
| P110 | SOLVED (claimed) | see the links in the Solution column |
| P161 | SOLVED (claimed) | `lit-checks/P161.md` |
| P162 | SOLVED | `lit-checks/P162.md` |
| P368 | SOLVED (part claimed) | see the links in the Solution column |
| P370 | SOLVED (claimed) | see the links in the Solution column |
| P372 | SOLVED (claimed) | see the links in the Solution column |
| P423 | SOLVED (claimed; negative, dimension 2) | `lit-checks/P423.md` |
