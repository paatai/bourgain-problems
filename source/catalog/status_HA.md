# status_HA.md -- STATUS verification for the HA batch (harmonic analysis, restriction/Kakeya, maximal functions, ergodic theory)
Input list: /agent/work/status_lists/HA.md (80 problems, numbered as in the merged catalog). Prepared under prompts/STATUS_BATCH.md and PROTOCOL.md. Web use was read-only. Checked through 2026-12-05.
## Conventions
- Verdicts:
  - SOLVED: answered, in either direction. Qualifiers: "negative" means disproved; "superseded" or "in substance" means the stated question was overtaken by stronger results.
  - SOLVED (claimed; unrefereed): the only proof is an unrefereed recent preprint or manuscript. It should be treated as provisional.
  - PARTIALLY SOLVED, STILL OPEN, UNCLEAR, EXCLUDED-OWNER: as in STATUS_BATCH.md.
- Quote tags give the source of every verbatim quote:
  - [TeX]: arXiv source.
  - [pdf]: pdf text, possibly with extraction artifacts.
  - [abs]: arXiv or journal abstract.
  - [OCR]: scanned text.
  - [review]: zbMATH or MR review (secondary).
  - Text inside quotation marks is verbatim, except "[...]" or "…" for omissions and bracketed editorial insertions. Organization and product names in quoted abstracts are replaced by "[...]".
- "October 2026 manuscript" means the unrefereed manuscript "Local smoothing for the Euclidean wave equation" (dated October 25, 2026; issued without individual authors; local copy /agent/work/bes52/ls_manuscript.txt). It claims the local smoothing, Kakeya and Nikodym maximal, restriction and Bochner–Riesz conjectures. Several verdicts (P091, P093, P094, P100, P254, P343) depend on it and are marked "claimed".
- Searches: "arXiv API `q`" lines are the exact export.arxiv.org search_query strings, sorted newest first. "N hits; first listed: ..." gives the total count and the first identifiers returned; those identifiers are not necessarily relevant. All arXiv queries in this file were re-run and logged on 2026-12-05 (/agent/work/status_HA/searchlog.txt), because the query strings of earlier exploratory web searches in this run were not logged. Famous problems list key sources only.
- Deep-status copies: P358, P367, P368, P370 and P380 copy their verdicts from catalog/status_early.md, with pointers.

## Summary
Counts: SOLVED 28 (of which 15 rest on unrefereed claims), PARTIALLY SOLVED 13, STILL OPEN 30, UNCLEAR 8, EXCLUDED-OWNER 1. Total 80.
Attackability ≥ 4: P024, P083, P145 (details at the end).
| Problem # | short name | verdict | key citation | attackability |
|---|---|---|---|---|
| P010 | Translation-invariant L¹-isomorphs: complemented? | STILL OPEN | Dor, Ann. of Math. 102 (1975) (nearly isometric case); Lefèvre–Li, Colloq. Math. 89 (2001) (necessary condition); Host–Parreau, seminar 1978 and Astérisque 135–136 (1986) (criterion for quasi-Cohen sets); Kalton–Pełczyński, Math. Ann. 309 (1997) (restatement); Speckhofer, arXiv:2609.16735 (Haar levels, unrefereed) | 2 |
| P017 | Type p > 1 and distance to Hilbert space | STILL OPEN | Milman–Wolfson, Israel J. Math. 29 (1978) (qualitative only) | 1 |
| P020 | Sine-sum problem (Bohr; "Bourgain–Konyagin") | PARTIALLY SOLVED | X. Hu, arXiv:2612.02554 (2026): N^{4/7−o(1)}; exact order open | 3 |
| P023 | Sidon sets = finite unions of quasi-independent sets? | PARTIALLY SOLVED | Lewko, arXiv:2606.06669 (2026): bounded torsion; ℤ open | 1 |
| P024 | Worst Hilbert-transform bound in dimension d | STILL OPEN | Bourgain, Publ. Math. Orsay 83-01 (1983), exposé 3 (Hilbert-transform constant at least c d^{1/3}); √d upper bound | 4 |
| P025 | C_Λ failing the Dunford–Pettis property | STILL OPEN | Castillo–González (1994), Question 3 | 2 |
| P028 | Converse of Bourgain's sign-sequence theorem for Sidon sets | STILL OPEN | Pisier review (1984/85); no later work | 3 |
| P032 | Grothendieck property of U* | STILL OPEN | Saccone, JFA 148 (1997); no answer for U* | 2 |
| P034 | Pigno–Saeki problem: A(Λ) = B₀(Λ) forces Sidon? | STILL OPEN | Pigno–Saeki (1975); Graham–McGehee (1979); Bourgain (1984–85); Ramsey (1996) | 1 |
| P036 | Sidon sets in the dual of ∏ℤ(4) | SOLVED (claimed; unrefereed) | Lewko, arXiv:2606.06669 (2026), Thm 1.1 | n/a |
| P045 | Weights Δ₁ admitting the bidisc projection | UNCLEAR | no precise statement; no follow-up found | n/a |
| P046 | ℓ¹-multipliers of A(D³) and the 3-fold Riesz projection | STILL OPEN | Kislyakov, AIF 38 (1988) (open for 𝕋³) | 2 |
| P049 | Improving the n log n covering estimate (weak (1,1) for convex bodies) | STILL OPEN | BMSW arXiv:1812.00153; Spector–Stockdale arXiv:2609.05377 | 2 |
| P050 | Large dilates of triangles / simplices in positive-density sets | PARTIALLY SOLVED (claimed) | unrefereed 2026 note (planar triangles; not on arXiv) | 3 |
| P054 | Dimension-free maximal bounds for all symmetric convex bodies, 1 < p ≤ 3/2 | STILL OPEN | BMSW arXiv:1812.00153; Niksiński arXiv:2608.17302 (2026) | 2 |
| P056 | Chowla's cosine problem | PARTIALLY SOLVED | Bedert arXiv:2509.05260 (n^{1/5}); Yip arXiv:2610.01657 | 2 |
| P059 | Dichotomy conjecture for restriction algebras | STILL OPEN | Kahane–Katznelson, C. R. 345 (2007) | 1 |
| P063 | Nonlinear Roth on the real line: which maps α? | PARTIALLY SOLVED | Joly–Métivier–Rauch, Ann. of Math. 142 (1995); Durcik–Guo–Roos, TAMS 371 (2019); Gaitan–Lie (2020) | 3 |
| P064 | Wiener–Wintner theorem for arithmetic sets (squares) | PARTIALLY SOLVED (claimed for primes; squares open) | Fornal et al., arXiv:2601.10459 (primes); BJT arXiv:2601.03999 | 2 |
| P072 | Differentiation along C^∞ vector fields (Zygmund/Stein problem) | STILL OPEN | L. Zhang, arXiv:2605.04394v3 (2026) | 1 |
| P073 | Open-problem list in "Almost sure convergence in ergodic theory" | UNCLEAR | problem list not obtained | n/a |
| P075 | True Λ(2) sets | STILL OPEN | Queffélec–Queffélec, HAL hal-04431858 (2024) | 1 |
| P078 | Kolmogorov's rearrangement problem and Garsia's conjecture | SOLVED (negative; claimed, unrefereed) | Lewko, arXiv:2609.18491 (2026) | n/a |
| P082 | Ergodic averages along squares in L¹ | SOLVED (negative) | Buczolich–Mauldin, Ann. of Math. 171 (2010) | n/a |
| P083 | Bourgain's multi-frequency lemma: sharp K-dependence | STILL OPEN | Demeter RMI 26 (2010) (log^{1/4} lower bd); JFAA (2026) | 4 |
| P084 | Bourgain–Wolff boundary unique continuation, smooth case | SOLVED (negative; claimed, unrefereed) | Qin–Zhan, arXiv:2608.01683 (2026) | n/a |
| P085 | Double recurrence a.e. for two commuting transformations | SOLVED (claimed; unrefereed) | Guo–Xiao–Zhang, arXiv:2610.26388 (2026) | n/a |
| P087 | Absolute continuity of Bernoulli convolutions | PARTIALLY SOLVED | Solomyak (1995); Kittle–Kogler arXiv:2611.17277 (2026); Cheng–Fang–Ma–Zhang arXiv:2610.12072 and arXiv:2612.33422 (2026) | 1 |
| P090 | General conditions for L²-maximal inequalities for multiplier sequences | UNCLEAR | programmatic (Bourgain entropy criterion, 1988) | n/a |
| P091 | Kakeya conjectures (set and maximal) | SOLVED (claimed; unrefereed in general; R³ set case by Wang–Zahl 2025) | Wang–Zahl arXiv:2502.17655 (R³); Oct 2026 manuscript, Cor 9.1 | n/a |
| P093 | Nikodym sets and the radial multiplier fact | SOLVED (claimed; unrefereed) for the Nikodym conjecture; radial-multiplier fact (5.5) not checked | Oct 2026 manuscript, (9.7) | n/a |
| P094 | Bochner–Riesz square function in d ≥ 3 | SOLVED (claimed; conditional on unrefereed manuscripts; logarithmic loss) | Temur, arXiv:2611.07085 (2026) | n/a |
| P095 | Replacing the factorization measure by Lebesgue measure | SOLVED (in substance; superseded) | Guth–Hickman–Iliopoulou, Acta Math. 223 (2019) | n/a |
| P100 | Stein's restriction conjecture in R³ (μ̂ ∈ L^p, p > 3) | SOLVED (claimed; unrefereed) | Oct 2026 manuscript, Cor 9.3; Wang–Wu arXiv:2411.08871 | n/a |
| P114 | L¹ norms of L²-normalized exponential sums (Israel J. Math. 84, 1993) | EXCLUDED-OWNER | excluded by owner | excluded |
| P116 | Rokhlin's multiple mixing problem | STILL OPEN | Ryzhikov, arXiv:2607.11852v2 (2026) | 1 |
| P117 | Falconer distance set conjecture (n/2 threshold) | STILL OPEN | Gan–Liu–Wu, arXiv:2610.05015 (2026); GIOW (2020) | 1 |
| P119 | "Structure of the space of uniformly convergent Fourier series" (problem book) | UNCLEAR | statement not accessed | n/a |
| P121 | Cone multipliers: for which surfaces is (μ*μ)^∧ ρ in L^p, p < 2? | UNCLEAR (programmatic) | bilinear restriction theory (Tao–Vargas–Vega; Wolff; Tao) | n/a |
| P145 | Sums–differences exponent (Bourgain's arithmetic Kakeya route) | STILL OPEN (optimal exponent) | Farnamfar, arXiv:2611.19594 (2026): ≤ 1.82635; lower ≈ 1.779 | 4 |
| P146 | Topics of the "Frontiers" survey | UNCLEAR | no explicit statement (zbMATH review only) | n/a |
| P149 | Haar/martingale characterization of H^{s,p}: cases left by Proposition F.1 | SOLVED (in substance) | Garrigós–Seeger–Ullrich, arXiv:1907.03738; Seeger–Ullrich (2017) | n/a |
| P159 | √q growth of the smooth Littlewood–Paley square-function constant | UNCLEAR | not located (cf. Chang–Wilson–Wolff 1985) | 3 |
| P167 | H^{1/2}+W^{1,1} control by the H^{−1/2}+L¹ norm of the gradient (JAMS (1.16)) | SOLVED (negative; claimed; unrefereed) | C. Zhang, arXiv:2610.35882 (2026) | n/a |
| P168 | Which spaces X, W^{1,d} ⊂ X ⊂ BMO, admit F = Σ R_j Y_j with Y_j ∈ L^∞ ∩ X? | PARTIALLY SOLVED | Bousquet–Russ–Wang–Yung, arXiv:1709.01762 | 2 |
| P173 | Finite-field Kakeya set conjecture in F_q³ | SOLVED | Dvir, JAMS 22 (2009) | n/a |
| P194 | Phase decomposition in W^{1/p,p} + W^{1,1} for p > 2 (CPAM Open Problem 1) | SOLVED | H.-M. Nguyen, C. R. 346 (2008) (N = 1); P. Mironescu, hal-00747663 (2008) (all N) | n/a |
| P205 | "Hearing the winding number" in W^{1/p,p} for all p | STILL OPEN | Bourgain–Kozma (2007); Frank–Ivanisvili arXiv:2607.25862 | 2 |
| P216 | Spectral gap / non-commutative Diophantine property in SU(2) for generic or non-algebraic generators | STILL OPEN | Pikhurko–Sakamoto, arXiv:2603.17869 (2026) | 1 |
| P220 | Does the BCK constant change when f is restricted to the Schwartz class? | PARTIALLY SOLVED | Gonçalves–Oliveira e Silva–Ramos, arXiv:2003.10765 | 3 |
| P221 | Is (d+2)/(2π) the optimal BCK constant for d ≥ 2? | SOLVED (negative) | Cohn–Gonçalves, Invent. Math. 217 (2019); S. Lee arXiv:2608.15415 | n/a |
| P226 | Furstenberg's ×2 ×3 measure conjecture (context only) | STILL OPEN | Burton–Juschenko, arXiv:2610.04745 (2026) | 1 |
| P242 | Bourgain's 2010 suggestion: power Fourier decay of multiplicative convolutions | SOLVED | Orponen–de Saxcé–Shmerkin, arXiv:2309.03068 | n/a |
| P254 | Bochner–Riesz conjecture | SOLVED (claimed; unrefereed) | Oct 2026 manuscript, Thm 10.1; S. Wu arXiv:2008.13043 | n/a |
| P255 | Expected extensions: Bochner–Riesz in 3D for max(p,p′) ≥ 3 3/10; improving 3 3/10; higher-dimensional analogue | SOLVED (superseded) | S. Wu arXiv:2008.13043; Wang–Wu arXiv:2411.08871 | n/a |
| P278 | Do all mildly mixing rank-one transformations have minimal self-joinings? | SOLVED (negative) | Chaika–Robertson, arXiv:2411.08180 | n/a |
| P300 | Points in thin strips: n points in the unit square, O(1) in every 1/n-strip | STILL OPEN | Demeter–Zhang, arXiv:2403.10678 (2024) | 3 |
| P316 | Uniform lower bound for the restriction L¹ norm of toral eigenfunctions on curved curves | STILL OPEN | Zhang–Zhu, arXiv:2606.08650 (2026) (related) | 2 |
| P325 | ℓ² decoupling for the sphere and paraboloid for p ≥ 2(n+1)/(n−1) | SOLVED | Bourgain–Demeter, Ann. of Math. 182 (2015) | n/a |
| P338 | Main conjectures on oscillatory integral operators (Stein-volume survey) | PARTIALLY SOLVED | Guo–Wang–Zhang arXiv:2210.05851; Nadjimzadah arXiv:2511.10918 | 2 |
| P343 | Square function estimate for the paraboloid/sphere in dimensions n ≥ 3 | SOLVED (claimed; conditional on unrefereed manuscripts; logarithmic loss) | Temur, arXiv:2611.07085 (2026) | n/a |
| P344 | Removing the δ^{−ε} loss in subcritical ℓ² decoupling | STILL OPEN | Guth–Maldague–Wang arXiv:2009.07953 (log losses only) | 2 |
| P345 | Additive energy of finite subsets of S² (and P^{n−1}, S^{n−1}) | PARTIALLY SOLVED (S² case claimed) | Jing–Wu, arXiv:2608.14467 (2026) (S²) | 3 |
| P358 | Influential coalitions: largest density t with no influential (1/2 − δ)n coalition | STILL OPEN | status_early.md (BKK, ToC 20 (2024)) | 2 |
| P365 | Mixing time of random walks on large compact groups ("continuous Babai–Seress") | UNCLEAR | vague (Bourgain arXiv:1501.01597) | n/a |
| P367 | Bourgain–Lewko: a (1−ε)-proportional Sidon subsystem | STILL OPEN | status_early.md (BL Problem 10.1) | 2 |
| P368 | Tensor powers of ψ₂ / Rademacher–Sidon systems | PARTIALLY SOLVED | status_early.md (Pisier MRL 2017; JFAA 2019) | 2 |
| P370 | Is a uniformly bounded ψ₂ orthonormal system a finite union of Sidon systems? | STILL OPEN | status_early.md (Pisier JFAA 25 (2019)) | 3 |
| P380 | Uniformly bounded orthonormal bases of homogeneous polynomials on B_d (Rudin's problem, d ≥ 4) | SOLVED (claimed; two independent unrefereed preprints) | status_early.md (arXiv:2610.14160; arXiv:2610.29946) | n/a |
| P385 | Erdős–Szekeres products: improve the lower bound f(n) ≥ √(2n) | PARTIALLY SOLVED | Q. Tang, Proc. AMS 154 (2026): f(n) ≥ 2√n | 3 |
| P404 | Dimension-free r-variational bounds for general convex bodies outside 3/2 < p < 4 | STILL OPEN | BMSW arXiv:1812.00153; MSZ-K arXiv:1808.09048 | 2 |
| P405 | Dimension-free bounds in the discrete setting (G_t ∩ Z^d) | SOLVED (answered: negative for general bodies, positive for cubes and balls) | BMSW AJM 141 (2019) (counterexample); 2026 ball/cube preprints | n/a |
| P409 | Discrete cubes: extend the dimension-free maximal bound to p ∈ (1, 3/2] | SOLVED (claimed; unrefereed) | Mirek–Szarek–Wróbel, arXiv:2609.24030 (2026) | n/a |
| P410 | Discrete cubes: r-variational bounds for p ∈ (1, 3/2] or p ∈ [4, ∞) | STILL OPEN | BMSW AJM 141 (2019); MSW arXiv:2609.24030 (maximal only) | 3 |
| P418 | Dimension-free weak type (1,1) for the Euclidean-ball maximal function | STILL OPEN (partial progress claimed) | Spector–Stockdale, arXiv:2609.05377 (2026): O(√n log n) | 3 |
| P421 | Small-scale case: can the Krawtchouk-type bound (eq:123) give ℓ^p, p < 2? | SOLVED (superseded; claimed in three independent unrefereed 2026 preprints) | Mao 2609.10083; Jin–Su 2609.08433; HNW 2609.10763 | n/a |
| P424 | Bourgain–Demeter–Kemp Conjecture 9: ℓ⁴ decoupling for arbitrary real-analytic surfaces in R³ | SOLVED | Li–Yang, Amer. J. Math. 147 (2025) | n/a |
| P425 | Decoupling the cone in R³ into square-like caps for 2 ≤ p ≤ 4 | SOLVED | Guth–Maldague, arXiv:2206.01093 (small caps) | n/a |
| P426 | Furstenberg–Bergelson–Leibman conjecture (pointwise convergence of multiple polynomial averages, nilpotent actions) | STILL OPEN (partial progress); revised 22 December 2026: PARTIALLY SOLVED (part claimed) | Ionescu–Magyar–Mirek–Szarek arXiv:2612.30203; Paik–Shmalo, Zenodo 25243773; KMPWW arXiv:2411.09478v4; Guo–Xiao–Zhang arXiv:2610.26388 | 1 |
| P427 | Multi-parameter linear polynomial averages: Conjecture con:1, and characterize the good polynomials | SOLVED (claimed; unrefereed) | Hejna-Łyżwa et al., arXiv:2607.18160 (2026) | n/a |

---

## Entries

### P010 Translation-invariant L¹-isomorphs: complemented? (ZA-007) -- STATUS: STILL OPEN
- Update of 22 December 2026: The closest known result is a criterion of B. Host and F. Parreau for quasi-Cohen sets
  (Séminaire sur la géométrie des espaces de Banach, École Polytechnique, 1977–1978, exposés 21–22, Proposition 5;
  Astérisque 135–136 (1986), p. 158, Lemme 10). Project result of 22 December 2026 (AI-generated proof, audited by AI,
  not refereed, not checked by a human): the answer is yes for every compact abelian group; see the sheet and
  papers/p010-translation-invariant-subspaces-isomorphic-l1.pdf. The status line above is the literature verdict.

- Catalog: J. Bourgain, "A counterexample to a complementation problem", Compositio Math. 43 (1981) 133–144, p. 142: [pdf] "PROBLEM 5: Let G be an uncountable compact abelian group and E a translation invariant subspace of L¹(G), such that E is isomorphic to L¹(G). Must E be complemented?"
- Evidence:
  - N. J. Kalton, A. Pełczyński, "Kernels of surjections from L1-spaces with an application to Sidon sets", Math. Ann. 309 (1997) 135–158 (arXiv:math/9610211). They restate the question: [pdf] "In that paper, he raises the question of whether it is possible to find an uncomplemented translation invariant subspace of L 1(G), where G is a compact abelian group, which is isomorphic to L 1."
  - They answer only Pisier's test case (Bourgain's Problem 6), and negatively: [pdf] "Answering in negative questions (a) and (b), we shall show that if S ⊂ Γ is an infinite Sidon set, then the canonical image of L 1 S˜ (G) is uncomplemented in its second dual and it is not an L1-space (Corollary 5.1)."
  - So the natural candidate (the span of the complement of a Sidon set) is not isomorphic to L¹. It gives no counterexample, and it does not settle Problem 5.
  - Partial results (added 22 December 2026): E is complemented if its Banach–Mazur distance to L¹(G) is less than √2 (L. E. Dor, Ann. of Math. 102 (1975) 463–474, as quoted by Bourgain on p. 133), and if E is isomorphic to L¹(G), then its spectrum Λ is quasi-Cohen, that is, some measure μ with spectrum in Λ has |μ̂| ≥ 1 on Λ (F. Lust-Piquard, Publ. Math. Orsay 81-08 (1981), exposé 6, Théorème IV.1; P. Lefèvre, D. Li, Colloq. Math. 89 (2001) 169–178, Theorem 2.1; for consequences see B. Host, J.-F. Méla, F. Parreau, Astérisque 135–136 (1986)). Two families give no counterexample: spans of Haar levels (T. Speckhofer, arXiv:2609.16735, 2026, unrefereed, AI-assisted), and, on the circle, the sets Λ that contain all primes and only numbers ±n with at most r distinct prime factors (P. Lefèvre, É. Matheron, O. Ramaré, Acta Math. Hungar. 143 (2014) 75–80), and the problem was also stated as open in Publ. Math. Orsay 81-08 (1981), p. II.6, and 89-02 (1989), p. IV.44.
- Searches done: arXiv API `abs:"translation invariant" AND abs:complemented AND abs:L1` (0 hits); arXiv API `abs:Sidon AND abs:uncomplemented AND abs:L1` (0 hits); WebSearch "translation invariant subspace of L^1(G) isomorphic to L^1 uncomplemented Bourgain problem compact abelian group" (finds only Bourgain 1981, Kalton–Pełczyński 1997 and a 1981 Orsay seminar).
- Most recent source confirming openness: Kalton–Pełczyński 1997 (quoted above) is the latest explicit discussion found. No later paper settling Problem 5 was found.
- Attackability: 2. The question is precise, but it needs a new idea in L¹ isomorphic theory; the partial results above do not reach the general case.

### P017 Type p > 1 and distance to Hilbert space (ZA-015) -- STATUS: STILL OPEN

- Catalog: J. Bourgain, "A Hausdorff-Young inequality for B-convex Banach spaces", Pacific J. Math. 101 (1982) 255–262, p. 262, remark 3: "Question. Does there exist for all p > 1 ..." The question asks whether type p > 1 gives d(E, ℓ²(dim E)) ≤ K (dim E)^{1/2−ε}.
- Evidence:
  - The best general result found is qualitative. V. D. Milman, H. Wolfson, "Minkowski spaces with extremal distance from the Euclidean space", Israel J. Math. 29 (1978) 113–131: [abs] "It is proved that if the Banach-Mazur distance between ann-dimensional Minkowski spaceB andl n2 satisfiesd (B 1 l n2 ) ≧c √n (for some constantc>0 and for bign) thenB contains anA(c)-isomorphic copy ofl k1 (fork ∼ log log logn)."
  - Hence nontrivial type gives only d(E, ℓ₂ⁿ) = o(√n). No polynomial gain n^{1/2−ε} was found in the literature.
  - The vector-valued Hausdorff–Young survey (J. García-Cuerva, K. S. Kazarian, V. I. Kolyada, J. L. Torrea, Russian Math. Surveys 53:3 (1998) 435–513) covers Bourgain's theorem but does not discuss the distance question.
- Searches done: arXiv API `abs:"nontrivial type" AND abs:"Banach-Mazur distance"` (0 hits); arXiv API `abs:"B-convex" AND abs:distance AND abs:Euclidean` (0 hits); WebSearch "Banach space nontrivial type Banach-Mazur distance to Hilbert space n^{1/2-ε} open problem Milman-Wolfson polynomial improvement B-convex finite-dimensional" (finds Milman–Wolfson 1978, Pisier's 1979 seminar exposition, and nothing newer on a polynomial bound).
- Most recent source confirming openness: no explicit recent statement was found. The status rests on the absence of any polynomial bound beyond Milman–Wolfson-type o(√n) results. Treat as "open, unverified by an explicit recent quote".
- Attackability: 1. This is a classical local-theory problem, and Bourgain notes it would follow from a Hausdorff–Young inequality for arbitrary orthonormal systems.

### P020 Sine-sum problem (Bohr; "Bourgain–Konyagin") (LD-002, ZA-021) -- STATUS: PARTIALLY SOLVED

- Catalog: X. Hu, arXiv:2612.02554 §I.1: [TeX] "We refer to the problem of determining the order of msin (N ) as the Bourgain–Konyagin sine-sum problem, in recognition of the upper and lower bounds of Bourgain and Konyagin discussed below. The original question is attributed to Harald Bohr".
  - Here msin(N) = inf over N-element sets A of max_t |Σ_{a∈A} sin(2πat)|.
  - Bourgain (Publ. Math. Orsay 83-01, 1983) proved msin(N) ≪ N^{2/3}.
- Evidence:
  - Konyagin (East J. Approx. 1997) proved msin(N) ≫ (N log N / log log N)^{1/2}, as reported in 2612.02554.
  - X. Hu, arXiv:2612.02554 (2026-12-01, unrefereed): [abs] "for every set $A$ of $N$ distinct positive integers, we obtain $\max_{t\in\mathbb R/\mathbb Z}|\sum_{a\in A}\sin(2πat)|\gg N^{4/7}/(\log(2N))^{9/7}$, a fixed power improvement over the square-root bound in the Bourgain--Konyagin sine-sum problem".
- What remains: the exact exponent, between 4/7 (claimed) and 2/3. Hu: [TeX, §I.1, via catalog] "The exact order remains undetermined." The author believes 2/3 may be optimal.
- Searches done: arXiv API `abs:"sine sums" AND abs:minimum` (0 hits); arXiv API `abs:Bourgain AND abs:Konyagin AND abs:sine` (1 hits; first listed: 2612.02554).
- Most recent source confirming openness: Hu, arXiv:2612.02554 (Dec 2026): "The exact order remains undetermined."
- Attackability: 3. The question is precise and numerical, with a fresh unrefereed 4/7 result to check and possibly push. Exact small-N computations of msin(N) are cheap heuristics. Beating 2/3 from above would need a structured (non-random) construction.

### P023 Sidon sets = finite unions of quasi-independent sets? (ZA-018) -- STATUS: PARTIALLY SOLVED

- Catalog: J. Bourgain, "Propriétés de décomposition pour les ensembles de Sidon", Bull. Soc. Math. France 111 (1983) 421–428, p. 422: [pdf] "Le problème de savoir si tout ensemble de Sidon est une réunion finie d'ensembles quasi-indépendants est ouvert."
- Evidence:
  - Bounded torsion, claimed: M. Lewko, "The Sidon Decomposition Problem in Abelian Groups of Bounded Torsion", arXiv:2606.06669 (June 2026, unrefereed), Theorem 1.1: [TeX] "Let \(G\) be a compact abelian group whose dual group \(\Gamma=\widehat G\) has bounded torsion. Then a set \(\Lambda\subseteq\Gamma\setminus\{0\}\) is Sidon if and only if \(\Lambda\) is a finite union of quasi-independent sets."
  - Earlier cases: prime exponent (Malliavin-Brameret–Malliavin 1967) and squarefree exponent (Varopoulos; Bourgain 1983).
- What remains: Γ = ℤ (and general groups with elements of infinite order). Lewko: [TeX] "The analogous problem with \(\Gamma=\Z\) is perhaps the most well-known open problem in the subject and is not addressed by our arguments."
- Searches done: arXiv API `abs:Sidon AND abs:"quasi-independent"` (4 hits; first listed: 2606.06669, 1808.03128, 1003.4600); arXiv API `abs:Sidon AND abs:"finite union" AND abs:dissociate` (0 hits).
- Most recent source confirming openness: Lewko, arXiv:2606.06669 (2026), quoted above.
- Attackability: 1. The ℤ case is the central open problem of the theory. Pisier's proportional quasi-independence is known, but the finite-union upgrade has resisted all attempts.

### P024 Worst Hilbert-transform bound in dimension d (ZA-017) -- STATUS: STILL OPEN

- Catalog: J. Bourgain, "Some remarks on Banach spaces in which martingale difference sequences are unconditional", Ark. Mat. 21 (1983) 163–168, p. 167: [pdf] "It might be interesting to determine the worse bound on the Hilbert transform for dim X=d<∞. In particular, what is $\sup_{\dim X=d}\sup_{\delta>0}(\delta\log N_\delta)$?"
- Evidence:
  - Upper bound: S(d) ≤ ‖H‖_{∞,1} ≤ C d(X, ℓ₂^d) ≤ C√d (John's theorem).
  - Lower bound for the worst Hilbert-transform constant (added 22 December 2026): J. Bourgain, "Sur les sommes de sinus", exposé 3, Publ. Math. Orsay 83-01 (1983), pp. III.1–III.2, proves α_n(H) ≥ c n^{1/3}, where α_n(H) is the largest norm of the Hilbert transform on L²(E) for dim E ≤ n. S(d) is a different, smaller quantity.
  - Sharpness of the UMD/Hilbert-transform comparison: E. Lorist, J. van Neerven, arXiv:2609.10444 (Sept 2026, unrefereed): [abs] "we construct explicit $2^n$-dimensional Banach spaces for which the Hilbert transform constant grows like $n$ and the UMD constant like $\sqrt n$, and a second family with the reverse behaviour."
  - These spaces give Hilbert-transform constants ≳ log d in dimension d, less than Bourgain's bound of 1983. They do not determine the worst constant, nor S(d) itself.
  - The cataloger sketches an unverified lower bound S(d) ≳ d^{1/3} via approximate-rank factorizations of the half-graph matrix.
  - The same question (growth of the worst UMD/Hilbert constant in dimension d) is MathOverflow question 401621, which was unanswered when checked during this run.
- Searches done: arXiv API `abs:"Hilbert transform" AND abs:UMD AND abs:dimensional AND abs:constant` (1 hits; first listed: 2609.10444); arXiv API `abs:UMD AND abs:"finite-dimensional" AND abs:growth` (0 hits); an earlier WebSearch in this run on the worst Hilbert-transform/UMD constant of d-dimensional spaces (query string not logged) located MathOverflow question 401621 and the Lorist–van Neerven preprint.
- Most recent source confirming openness: no paper determining the order of S(d), or of the worst d-dimensional Hilbert-transform constant, was found. The latest related work (Lorist–van Neerven 2026) treats only the β versus ħ comparison.
- Attackability: 4. This is a precise finite-dimensional extremal problem with a √d versus (log d or d^{1/3}) gap. Explicit constructions (half-graph matrices, interpolation spaces) can be checked by computation, and a rigorous polynomial lower bound such as d^{1/3} is plausible in about 30 h.

### P025 C_Λ failing the Dunford–Pettis property (ZA-027) -- STATUS: STILL OPEN

- Catalog: Bourgain (Acta paper, as ZA-022 (b)), end of paper: "Finally, let us notice that apparently no example is known of a subset Λ of ℤ for which $C_\Lambda$ fails Dunford-Pettis property."
- Evidence:
  - J. M. F. Castillo, M. González, "On the Dunford-Pettis property in Banach spaces", Acta Univ. Carolin. Math. Phys. 35 (1994) 5–12: [pdf] "QUESTION 3 [B4, p. 29] Is it possible to find A c= Z so that CA(J) fails the DPP?" (OCR: A = Λ, J = 𝕋.)
  - P. Lefèvre, Bull. Sci. Math. 129 (2005) gives only positive results: by the zbMATH review, for every Λ(1) set E ⊂ ℕ, C_{ℕ∖E}(𝕋) is a rich subspace and so has the DPP.
- Searches done: arXiv API `abs:"Dunford-Pettis" AND abs:Fourier AND abs:spectrum` (0 hits); arXiv API `abs:"Dunford-Pettis property" AND abs:"translation invariant"` (0 hits); WebSearch "C_Lambda Dunford-Pettis property subset of integers translation invariant subspace C(T) fails Dunford-Pettis open question". It returned Castillo–González 1994 and Lefèvre 2005; the search tool's summary claimed the question "has been resolved", which is wrong, since Lefèvre's result is positive DPP.
- Most recent source confirming openness: Castillo–González 1994 (Question 3). No later example was found.
- Attackability: 2. One construction would settle it, but every known class (Sidon, Riesz, Λ(1)-complements, the disc algebra) has the DPP, and there is no candidate.

### P028 Converse of Bourgain's sign-sequence theorem for Sidon sets (ZA-031) -- STATUS: STILL OPEN

- Catalog: zbMATH review (G. Pisier) of J. Bourgain, "ℓ¹ sequences generated by Sidon sets", J. London Math. Soc. (2) 29 (1984) 283–288: [review] "No result seems to be known in the converse direction (2) $\Rightarrow$ (1)."
  - (2) says the sign sequence sign(Im γ_n) is equivalent to the ℓ¹ basis; (1) says Λ is Sidon.
- Evidence: the DOI record returned by the web search shows only 3 citing works. No work addressing the converse was found; the search returns only the paper, its reviews and a bibliography.
- Searches done: arXiv API `abs:Sidon AND abs:sign AND abs:"imaginary part"` (0 hits); arXiv API `abs:Sidon AND abs:"torsion-free" AND abs:characters AND abs:l1` (0 hits); WebSearch "Bourgain \"l^1 sequences generated by Sidon sets\" sign of imaginary part characters converse Sidon" (returns only the paper, its reviews and a bibliography).
- Most recent source confirming openness: Pisier's review (1984/85). No later treatment was found, so this is open by default and little studied.
- Attackability: 3. It is precise and little explored. A counterexample (a non-Sidon set whose sign sequence is still an ℓ¹ basis) could come from random or lacunary-type constructions, which can be tested numerically on finite sets.

### P032 Grothendieck property of U* (PL-004, ZA-024) -- STATUS: STILL OPEN
- Update of 22 December 2026: Project result of 22 December 2026 (AI-generated proof, audited by AI, reconstructed
  twice by other AI agents, not refereed, not checked by a human): the answer is no. U contains uniformly complemented
  copies of the spaces l^1_n, so U* contains the spaces l^infinity_n uniformly, has no finite cotype and does not have
  the Grothendieck property; see the sheet and papers/p032-uniformly-convergent-taylor-series-dual.pdf. We found no
  earlier answer, but the full text of Lefèvre and Rodríguez-Piazza, Math. Ann. 338 (2007), 11–31, was not accessible.
  The status line above is the literature verdict.
- Update of 22 December 2026: the question means the property (GP) defined at the beginning of the same paper (p.
  945): every bounded operator from the space to ℓ² is absolutely summing. So the question asks whether U* is a GT
  space in the sense of Pisier. For the other property of the same name (weak* null sequences in the dual are weakly
  null) the answer is trivially negative. The definition was checked at the source; the question stays open.

- Catalog: J. Bourgain (ICM 1983 paper, PL-001), p. 948: "It is not known whether or not $U^*$ has the Grothendieck property."
- Evidence:
  - S. F. Saccone, "The Pełczyński property for tight subspaces", J. Funct. Anal. 148 (1997), arXiv:math/9612210, Theorem 4.1: [abs/TeX] "(c) $U^{*}$ is weakly sequentially complete. (d) $U$ and $U^{*}$ have the Dunford-Pettis property."
  - S. F. Saccone, Proc. AMS 127 (1999) proves the same properties for the two-sided space U_C.
  - P. Lefèvre, L. Rodríguez-Piazza, Math. Ann. 337 (2007), "On the structure of spaces of uniformly convergent Fourier series".
  - None states the Grothendieck property for U*.
- Searches done: arXiv API `abs:"uniformly convergent Fourier series" AND abs:Banach` (0 hits); arXiv API `abs:"Grothendieck property" AND abs:"disc algebra"` (0 hits); WebSearch "space U uniformly convergent Fourier series dual U* Grothendieck property Bourgain open" (finds Saccone 1997/1999 and Lefèvre–Rodríguez-Piazza 2007, none proving it).
- Most recent source confirming openness: no explicit post-1990 statement was found. The latest structural papers on U (2007) do not settle it.
- Attackability: 2. It is precise, but the standard tools (rich or tight embeddings) give the Pełczyński and DPP properties, not Grothendieck's.

### P034 Pigno–Saeki problem: A(Λ) = B₀(Λ) forces Sidon? (ZA-032) -- STATUS: STILL OPEN

- Catalog: J. Bourgain, "Subspaces of ℓ^∞_N, arithmetical diameter and Sidon sets", LNM 1153 (1985) 96–127 (IHES/M/85/11), last section: [pdf] "In the last section of the paper, some partial results to the A(Λ) = Bo(A) problem are presented. ... This problem may be seen as a strong version of the "tilde problem"".
- Evidence:
  - The question was asked by L. Pigno and S. Saeki, "Fourier-Stieltjes transforms which vanish at infinity", Math. Z. 141 (1975) 83–91, p. 91: "We do not know whether or not property (α) characterizes Sidon sets if G is compact" ((α) is A(E) = B₀(E); every Sidon set has it, p. 90). C. C. Graham, O. C. McGehee, Essays in Commutative Harmonic Analysis (1979), Chapter 13: "Perhaps A(E) = C_o(E) whenever A(E) = B_o(E)." (Corrected 22 December 2026: the sentence quoted here before, on a "curious characterization", concerns another paper of Pigno and Saeki and another class of sets.)
  - Bourgain's partial results (1984, 1985) stand.
  - No later resolution was found.
- Searches done: arXiv API `abs:Sidon AND abs:"Fourier-Stieltjes" AND abs:restriction AND abs:algebra` (0 hits); arXiv API `abs:Pigno AND abs:Saeki` (0 hits); WebSearch "Pigno Saeki problem A(E)=B_0(E) Sidon set open problem Fourier algebra restriction" (finds Pigno–Saeki 1973–74, Graham–McGehee's unsolved problems, and Ramsey 1995 on Sidon versus I₀ sets).
- Most recent source confirming openness: L. T. Ramsey, "Comparisons of Sidon and I₀ sets", Colloq. Math. 70 (1996) 103–132, remark after Proposition 5.
- Attackability: 1. This is a thin-set problem close to the dichotomy and tilde problems, which have resisted for 50 years.

### P036 Sidon sets in the dual of ∏ℤ(4) (ZA-033) -- STATUS: SOLVED (claimed; unrefereed)

- Catalog: J. Bourgain, IHES/M/85/11 (LNM 1153), p. 10: [pdf] "Already for the group $\Pi\mathbb Z(4)$, previous question is unsettled at the time of this writing." Also Bull. SMF 111 (1983) p. 424.
- Evidence: M. Lewko, arXiv:2606.06669 (June 2026), Theorem 1.1 (quoted under P023). The paper states: [TeX] "The special case \( (\Z/4\Z)^I\) was raised as an open problem in Bourgain's 1985 paper \cite{Bourgain1985ArithmeticDiameter} and his 2001 survey \cite{Bourgain2001LambdaP}. Our main result answers this question."
  - Caveat: Bourgain's 1985 wording asks for "dissociated" sets, while Lewko proves finite unions of quasi-independent sets and does not discuss dissociated sets. In exponent 4 the two notions differ, so the deduction for the strict "dissociated" reading should be checked.
- Searches done: arXiv API `abs:Sidon AND abs:dissociated AND abs:"finite union"` (0 hits); arXiv API `au:Lewko AND abs:Sidon` (2 hits; first listed: 2606.06669, 1504.05290).
- Attackability: n/a (claimed solved). Worth a referee-style check of Lewko's prime-power decomposition (Theorem 1.2: at most ⌈s log₂ p / δ⌉ quasi-independent pieces).
### P045 Weights Δ₁ admitting the bidisc projection (ZA-037) -- STATUS: UNCLEAR
- Update of 22 December 2026: now listed as SOLVED (see the Solution column of README.md). for log Δ₁ in L¹ such a
  projection exists if and only if log Δ₁ is in BMO: S. V. Kislyakov, 'Bourgain's analytic projection revisited',
  Proc. Amer. Math. Soc. 126 (1998), 3307–3314, Theorem 2; the necessity is Corollary 2.2 of S. V. Kisliakov and Q.
  Xu, Trans. Amer. Math. Soc. 343 (1994), 1–34. If the integral of log Δ₁ is −∞, then H^p(Δ₁) = L^p(Δ₁) and the
  identity works.

- Catalog: J. Bourgain, "Some results on the bidisc algebra", Astérisque 131 (1985) 279–298, p. 281: [pdf] "It ray [may] be an interesting question to decide for what functions A^ [Δ₁] (if there is any restriction) a projection P verifying these conditions can be found. The proof of Th. 1 does net [not] clarify this point." Also p. 279: "several questions remain unsettled which seem natural."
- Evidence: no follow-up literature addressing which weights Δ₁ (with Δ₁ ≥ Δ, log Δ ∈ L¹) admit a projection onto H^p(Δ₁) bounded on L^p(Δ₁) for 1 < p < ∞ and of weak type (1,1) was found.
- Searches done: arXiv API `abs:bidisc AND abs:projection AND abs:algebra` (4 hits; first listed: 2610.28972, 2604.22284, 2203.05101); arXiv API `abs:bidisc AND abs:"bounded projection"` (0 hits) (no relevant hits).
- Why UNCLEAR: the question is open-ended ("for what functions ..."). No later source states it as open or answers it, so there is no confirmation either way.
- Attackability: n/a (vague). A sharper sub-question, such as whether Δ₁ = Δ always works when Δ ∈ A_p, is close to classical weighted Riesz-projection theory and may already be known.

### P046 ℓ¹-multipliers of A(D³) and the 3-fold Riesz projection (ZA-038) -- STATUS: STILL OPEN
- Update of 22 December 2026: remark of this project (both gates passed, not checked by a human; no answer to (a) or
  (b)): every ℓ¹-multiplier of A(D³) is square summable over the set of all n in which two of the three frequencies
  are positive and comparable. Added to the evidence: Kislyakov, Trudy MIAN 155 (1981), Theorem 6: for every n the ℓ²
  norm over max k_i <= N is at most C K (n log(Nn))^{1/2}.
- Update of 22 December 2026: the quotation of Kislyakov (1988), garbled before, is repaired (it is on p. 157), and
  the two questions are written out. Fournier (1979) with two partial results and newer sources for openness (up to
  2023) are added. The question stays open for all n ≥ 3.

- Catalog: Bourgain, Astérisque 131 (1985), p. 283: "Curiously, the characterization of ℓ¹-multipliers given in Cor. 4 seems unknown for the algebra A(D³). The validity of Prop. 3 for the 3-fold Riesz-projection is not settled."
- Evidence: S. V. Kislyakov, "Fourier coefficients of continuous functions and a class of multipliers", Ann. Inst. Fourier 38 (1988) 147–183, p. 157: "the most natural questions on interpolation inequalities for multipliers in the case of multidimensional tori 𝕋ⁿ are open. It is unknown, for example, whether the inequality" ‖Mf‖_p ≤ C ‖f‖_1^α ‖Mf‖_2^{1−α} "is true for M = M_{(ℤ₊)ⁿ} and n ≥ 3. [...] For n = 2 this inequality was proved by the author [7]." Here M is the Riesz projection onto (ℤ₊)ⁿ.
  - J. J. F. Fournier, Studia Math. 64 (1979) 33–63: the multiplier question stands there already (p. 33). Partial results for every ℓ¹-multiplier of A(D^N): it is square summable on every proper cone (Theorem 5) and on every totally ordered subset of ℤ₊^N (Corollary 2).
- Searches done: arXiv API `abs:polydisc AND abs:"Riesz projection"` (1 hits; first listed: 1107.0175); arXiv API `abs:polydisc AND abs:multipliers AND abs:"disc algebra"` (0 hits).
- Most recent source confirming openness: D. V. Rutsky, Zap. Nauchn. Sem. POMI 527 (2023) 155–182, p. 158 (in Russian): the case of the polydisc n ≥ 3 "remains an open problem"; also O. Bakas, arXiv:2001.09368, Remark 9, and Kislyakov–Zlotnikov, arXiv:1903.09959. No solution was found for n = 3; the polydisc literature found (e.g. Ortega-Cerdà–Seip 2012 on Nehari) does not address it.
- Attackability: 2. It is precise, but the two-dimensional methods (Kislyakov's interpolation, Bourgain's bilinear forms on H^∞) are known not to extend easily.

### P049 Improving the n log n covering estimate (weak (1,1) for convex bodies) (PL-008, ZA-049) -- STATUS: STILL OPEN
- Update of 22 December 2026: partial progress of this project, verified (passed hostile audit and blind
  reconstruction). In the covering estimate (2), which is (2.13) in the ICM lecture, n log n can be replaced by an
  absolute constant times the weak type (1,1) constant of the centred maximal operator of the body, and up to
  constants no smaller bound is possible. So for Euclidean balls it holds with Cn (Stein and Strömberg 1983, Theorem
  3). For general convex bodies an improvement of (2) is equivalent to an improvement of the bound Cn log n for the
  weak type (1,1) constant, and this stays open. The covering estimate is deduced from the maximal inequality, so
  there is no new bound for the maximal operator. AI-generated proof, audited internally, not peer reviewed. Also
  added to the evidence: Hagelstein, Nazarov and Radillo-Murguia, arXiv:2610.30327 (unrefereed). See the sheet.

- Catalog: Bourgain, survey IHES/M/86/17 §8 (also ICM 1986 p. 874): "(2) $\sum_{j=1}^N\frac{m(I_j)}{m(B_j^*)}\chi_{B_j^*}\le C\,n\log n$ ... One could hope to improve the second inequality."
- Evidence:
  - J. Bourgain, M. Mirek, E. M. Stein, B. Wróbel, arXiv:1812.00153 (survey, 2018), §3: [TeX] "In \cite{SteinStro} the third author and Str\"omberg proved that for general symmetric convex bodies $G\subset\RR^d$ one has ... $C_1(d,G)\le Cd\log d$ ... This is the best known result to date".
  - For Euclidean balls, Stein–Strömberg's O(d) has now been improved (claimed) to O(√d log d) by Spector–Stockdale, arXiv:2609.05377 (Sept 2026; see P418). That proof goes through the heat semigroup, not through the covering estimate.
  - For cubes the weak (1,1) constant is ≳ d^{1/4} (Iakovlev–Strömberg, per 1812.00153), so no dimension-free covering bound can hold for all bodies.
- What remains: any o(n log n) bound in (2) for general symmetric convex bodies or for cubes. By our result of 22 December 2026 this is the same problem as an o(n log n) bound for the weak (1,1) constant.
- Searches done: arXiv API `abs:"weak type (1,1)" AND abs:"maximal function" AND abs:dimension AND abs:balls` (1 hits; first listed: 2010.07379); arXiv API `abs:"Stein" AND abs:"Stromberg" AND abs:maximal` (1 hits; first listed: 1502.06836).
- Most recent source confirming openness: Spector–Stockdale, arXiv:2609.05377 (2026): [TeX] "to our knowledge, the order of growth in the general $O(n)$ Euclidean ball weak-type $(1,1)$ upper bound has not previously improved, and no lower bound diverging with the dimension is known." This concerns balls; for general bodies, 1812.00153 (2018) says d log d is "the best known result to date".
- Attackability: 2. It is precise, but the covering inequality is tight for its method, and the cube lower bound d^{1/4} limits what is possible.

### P050 Large dilates of triangles / simplices in positive-density sets (PL-009, MEM-021, ZA-050) -- STATUS: PARTIALLY SOLVED (claimed)

- Catalog: Bourgain, ICM 1986 p. 875: "Some problems arising in this context are open. For instance, does the statement in Theorem 7 hold when $k = 2$ and $V$ is a nondegenerate triangle?" Also K. Falconer, V. Kovač, A. Yavicoli, J. Anal. Math. (2022), arXiv:2007.03493: "It is an open question whether every plane set of positive upper density contains all large copies of every non-degenerate triangle."
- Evidence: a note "Triangles in sets of positive upper density in the plane", attributed to P. Durcik, dated 2026-11-10. It is not on arXiv, is unrefereed, declares machine generation, and comes with a machine-checked formal proof. Its Theorem 1.1: [pdf] "Let ∆ ⊂ R 2 consist of three noncollinear points, and let E ⊂ R 2 be measurable with d∗(E) > 0. There exists λ0 > 0 such that for every λ ≥ λ0 the set E contains a translate of a rotation of λ∆."
- What remains: n-simplices (n+1 points) in Rⁿ for n ≥ 3. Bourgain's theorem covers k points spanning a (k−1)-dimensional hyperplane in R^k, so tetrahedra in R³ are the next open case. Independent verification of the planar note, including that the formal statement matches, is also outstanding.
- Searches done: arXiv API `abs:simplices AND abs:"positive density" AND abs:dilates` (0 hits); arXiv API `abs:triangles AND abs:"positive upper density" AND abs:Bourgain` (0 hits). The note was located earlier in this run (search string not logged); arXiv has no matching preprint.
- Most recent source confirming openness (n ≥ 3): Falconer–Kovač–Yavicoli (2022). No 2023–2026 paper treating simplices in R³ was found.
- Attackability: 3. The planar trilinear-smoothing argument is new and checkable, and testing whether it extends to tetrahedra in R³ is a concrete 30 h question.

### P054 Dimension-free maximal bounds for all symmetric convex bodies, 1 < p ≤ 3/2 (ZA-047, PL-006, AX1-085, AX3-048) -- STATUS: STILL OPEN

- Catalog: J. Bourgain, Israel J. Math. 54 (1986) 257–265, and later restatements (quoted in catalog ZA-047).
- Evidence:
  - Positive: p > 3/2 for all bodies (Bourgain 1986; Carbery 1986); all p > 1 for ℓ^q balls (Müller 1990; cubes by Bourgain 2014).
  - J. Niksiński, arXiv:2608.17302 (Aug 2026), restates this history: [TeX] "Consequently Bourgain \cite{B2} and independently Carbery \cite{Car1} extended this result to $C(p,G) \le C_p$ for all $p>3/2$."
- Searches done: arXiv API `abs:"dimension-free" AND abs:"convex bodies" AND abs:maximal` (3 hits; first listed: 2608.17302, 1908.00240, 1804.07679); arXiv API `abs:"dimension free" AND abs:"symmetric convex" AND abs:"3/2"` (0 hits).
- Most recent source confirming openness: Bourgain–Mirek–Stein–Wróbel, arXiv:1812.00153 (2018): [TeX] "Therefore, new methods will need to be invented to understand the growth of $C_p(d, G)$, as $d\to\infty$, in inequality \eqref{eq:109} for general symmetric convex bodies $G\subset\RR^d$  when $p\in(1, 3/2]$." The 2026 Niksiński paper still lists only the p > 3/2 general result.
- Attackability: 2. This is a major open problem, and the known methods (fractional integration, Pisier's holomorphic semigroup for cubes) do not extend below 3/2.

### P056 Chowla's cosine problem (ZA-043, AX3-022) -- STATUS: PARTIALLY SOLVED

- Catalog: J. Bourgain, "Sur le minimum d'une somme de cosinus", Acta Arith. 45 (1986) 381–389 (lower bound 2^{(log N)^ε}); Chowla conjectured ≫ n^{1/2}.
- Evidence:
  - Polynomial bounds are now known. B. Bedert, arXiv:2509.05260v3 (2025, updated July 2026): [abs] "We prove that $$\min_x f_A(x)\leqslant -n^{ 1/5-o(1)},$$ thereby establishing polynomial bounds for the Chowla cosine problem."
  - Z. Jin, A. Milojević, I. Tomon, S. Zhang, arXiv:2509.03490 (2025) prove an independent polynomial bound.
  - F. Yip, arXiv:2610.01657 (Oct 2026), Theorem: [TeX] "$\mathfrak{m}(n)\geq \Omega(n^{1/6.43})$" (graph-spectral route; weaker than Bedert's 1/5).
- What remains: the exponent 1/2 (Chowla's conjecture), now with the gap [1/5, 1/2].
- Searches done: arXiv API `abs:Chowla AND abs:cosine` (4 hits; first listed: 2610.01657, 2509.05260, 2509.03490); arXiv API `abs:"cosine sums" AND abs:minimum AND abs:integers` (2 hits; first listed: 1709.06612, math/9808061).
- Most recent source confirming openness: Yip, arXiv:2610.01657 (Oct 2026): [TeX] "This problem, stated as Problem~\ref{chowla problem} below, has come to be known as Chowla's cosine problem and culminates in Conjecture~\ref{chowla}, which remains open." (Conjecture: $\mathfrak{m}(n)\gg \sqrt{n}$.)
- Attackability: 2. This is an active and crowded area. Improving 1/5 within 30 h is unlikely without a new idea, though numerical optimisation of the existing arguments could yield small gains (Yip notes a ceiling of 1/8 for one method).

### P059 Dichotomy conjecture for restriction algebras (PL-010, ZA-051) -- STATUS: STILL OPEN

- Catalog: Bourgain, ICM 1986 pp. 875–876: "A still open problem in Harmonic Analysis is the dichotomy conjecture for restriction algebras ... CONJECTURE (*). Either $\Lambda$ is a Sidon set or any function operating on $A(\Lambda)$ is analytic."
- Evidence:
  - J.-P. Kahane, Y. Katznelson, C. R. Acad. Sci. Paris Ser. I 345 (2007) 21–24, prove the dichotomy for random sets: [pdf] "Theorem 1. If nwn = O(1) then Λ is a.s. a Sidon set and is non-dense in B." and "Theorem 2. If limn→∞ nwn = ∞ then Λ is a.s. a set of analyticity dense in B."
  - They also state: [pdf] "Ces résultats sont à comparer aux deux problèmes toujours ouverts : 1) (problème de « dichotomie ») une partie de Z est-elle nécessairement soit un ensemble de Sidon, soit un ensemble d'analyticité ?"
  - Bourgain proved the Banach-space (cotype) version (IHES/M/85/11, Theorem 2) and the tensor-algebra version (Trans. AMS 293 (1986)).
- Searches done: arXiv API `abs:dichotomy AND abs:"restriction algebras"` (0 hits); arXiv API `abs:"operating functions" AND abs:Sidon` (0 hits); WebSearch "dichotomy problem restriction algebras Sidon set functions operating on A(Lambda) analytic Bourgain conjecture status" (no post-2007 resolution found).
- Most recent source confirming openness: Kahane–Katznelson 2007 (quoted). A later problem-collection listing also states it as open; it is not cited here because its provenance is unclear.
- Attackability: 1. This is a classical 60-year-old problem.

### P063 Nonlinear Roth on the real line: which maps α? (ZB-008) -- STATUS: PARTIALLY SOLVED

- Catalog: J. Bourgain, "A nonlinear version of Roth's theorem for sets of positive density in the real line", J. Anal. Math. 50 (1988) 169–181, final remarks (2): "Consider more generally, for α a smooth map from ℜ into itself, the bilinear operator T_α(f,g) = ∫ f(x+α(y)) g(x+y) τ(...)". The question is for which α the compactness (Roth-type) property holds.
- Evidence:
  - Polynomials: P. Durcik, S. Guo, J. Roos, "A polynomial Roth theorem on the real line", Trans. AMS 371 (2019) 6973–6993, arXiv:1704.01546.
  - Non-flat smooth curves: A. Gaitan, V. Lie, "The boundedness of the (sub)bilinear maximal function along 'non-flat' smooth curves", arXiv:1903.11002 (J. Fourier Anal. Appl. 2020).
  - Related smoothing inequalities: M. Christ, P. Durcik, J. Roos, Adv. Math. 390 (2021), arXiv:2008.10140; P. Durcik, J. Roos, "A new proof of an inequality of Bourgain", Math. Res. Lett. 31 (2024), arXiv:2210.01326.
  - Linear α fails (Bourgain's 3-AP counterexample).
  - Smooth α with nonzero web curvature (added 22 December 2026): J.-L. Joly, G. Métivier, J. Rauch, "Trilinear compensated compactness and nonlinear geometric optics", Ann. of Math. 142 (1995) 121–169 (not read; announcement: Séminaire EDP (Polytechnique) 1993–1994, exposé III, Théorème 4.1). With a cut-off and a partition of unity (own remark, unaudited) it gives the compactness for every smooth α with α' ∉ {0, 1} and κ' ≠ 0 almost everywhere, κ = α''/(α'(α'−1)); for real-analytic α this answers the question.
- What remains: a characterization of the admissible smooth α (the open case is that κ' vanishes on a set of positive measure), and sharp quantitative forms.
- Searches done: arXiv API `abs:"nonlinear Roth" AND abs:"positive density"` (0 hits); arXiv API `abs:Roth AND abs:curves AND abs:"positive density" AND abs:real` (0 hits); arXiv `ti:"Roth" AND ti:"real line"` (1 hit: 1704.01546); arXiv `au:Durcik AND au:Roos`.
- Most recent source confirming openness: no source states a full characterization for smooth α.
- Attackability: 3. Specific borderline classes (for example α(y) = y log y-type, or curves with a single flat point) are concrete and checkable with the existing smoothing-inequality machinery.

### P064 Wiener–Wintner theorem for arithmetic sets (squares) (ZB-007) -- STATUS: PARTIALLY SOLVED (claimed for primes; squares open)

- Catalog: J. Bourgain, "An approach to pointwise ergodic theorems", LNM 1317 (1988) 204–223, final Remarks (3). The question is the Wiener–Wintner ("strong form" of Birkhoff) theorem along arithmetic sets such as squares.
- Evidence:
  - Primes, claimed: J. Fornal, A. Fragkos, B. Krause, M. Lacey, H. Mousavi, Y.-C. Sun, "The Wiener Wintner Theorem Along the Primes", arXiv:2601.10459 (Jan 2026, updated July 2026, unrefereed): [abs] "We prove the following Wiener-Wintner Theorem along the sequence of prime times, the first extension of the Wiener-Wintner Theorem to arithmetic sequences: ... \[ \frac{1}{N} \sum_{n \leq N} e^{ 2 πi p_n θ} f(T^{p_n} ω) \] converges for all $θ\in [0,1]$".
  - Polynomial-phase (linear-time) Wiener–Wintner: B. Krause, arXiv:2511.02786 (2025); L. Becker, A. Jamneshan, C. Thiele, arXiv:2601.03999 (2026, flows on nilpotent groups).
- What remains: squares (and general polynomial times) on ℤ. BJT, arXiv:2601.03999v3 (July 2026): [TeX] "On the other hand, already for non-linear polynomials and the lattice $\mathbb{Z}^d$, such transference arguments fail. An easier open problem is the quadratic Carleson theorem on the integers".
- Searches done: arXiv API `abs:"Wiener-Wintner" AND abs:squares` (0 hits); arXiv API `abs:"Wiener-Wintner" AND abs:polynomial AND abs:"return times"` (3 hits; first listed: 2510.19082, 1701.00101, 1302.0794); arXiv `ti:"Wiener-Wintner" AND au:Krause` (finds 2601.10459 and 2511.02786).
- Most recent source confirming openness (squares): BJT 2026 (quoted), and the primes paper's "first extension ... to arithmetic sequences" (Jan 2026).
- Attackability: 2. The squares case needs maximally modulated discrete averages along n², which is harder than the quadratic Carleson theorem on ℤ, itself open.

### P072 Differentiation along C^∞ vector fields (Zygmund/Stein problem) (ZB-014) -- STATUS: STILL OPEN

- Catalog: J. Bourgain, "A remark on the maximal function associated to an analytic vector field", LMS Lecture Notes 137 (1989), intro: "The differentiation problem has been solved affirmatively in the analytic case but is still open for C∞ vector fields."
- Evidence: L. Zhang, arXiv:2605.04394v3 (2026) enlarges Bourgain's L² criterion to logarithmic-polynomial degeneracies. Di Plinio–Parissis, arXiv:2611.15517 and 2610.02483 (2026), treat directional maximal functions along algebraic curves and singular integrals.
- Searches done: arXiv API `abs:"vector field" AND abs:Zygmund AND abs:maximal` (5 hits; first listed: 2611.15517, 2610.40472, 2610.02483); arXiv API `abs:"Lipschitz vector field" AND abs:"Hilbert transform"` (2 hits; first listed: 1902.10577, 1610.05233).
- Most recent source confirming openness: Zhang, arXiv:2605.04394v3 (Sept 2026): [abs] "The Zygmund vector-field maximal function conjecture is a long-standing open problem in harmonic analysis."
- Attackability: 1. This is a famous, decades-old problem.
### P073 Open-problem list in "Almost sure convergence in ergodic theory" (PL-049, ZB-073) -- STATUS: UNCLEAR

- Catalog: J. Bourgain, "Almost sure convergence in ergodic theory", in Almost Everywhere Convergence (Columbus 1988), 1989, 145–151. Text not accessed. zbMATH review: "The paper contains also a list of open problems."
- Evidence: the list itself was not obtained, so its items cannot be matched to later results. Many problems of that period (polynomial averages in L¹, return times, commuting transformations) have since been resolved; see P082, P085, P426 and P427 in this file.
- Searches done: arXiv API `abs:"almost sure convergence" AND abs:Bourgain AND abs:"open problems"` (0 hits); arXiv API `abs:"pointwise ergodic" AND abs:Bourgain AND abs:"open problem"` (0 hits) (no hits).
- Why UNCLEAR: the problem statements are unknown.
- Attackability: n/a. A scan of the paper (library copy) is needed first.

### P075 True Λ(2) sets (ZB-070) -- STATUS: STILL OPEN

- Catalog: zbMATH review (S. Hartman) of H. Queffélec, "Existence de vrais Λ(p) d'après J. Bourgain", Publ. Math. Orsay 89-02 (1989): "The achievement of Bourgain (Theorem 1 in the present paper) consists in proving that, for p>2, the situation is just opposite: there exist true Λ(p) sets for every such p (the case p=2 remains unsolved)."
- Evidence: Bourgain, "Bounded orthogonal systems and the Λ(p)-set problem", Acta Math. 162 (1989) 227–245, settles p > 2. For p = 2, no construction or impossibility proof was found in the literature searched.
- Searches done: arXiv API `abs:"Lambda(p)" AND abs:Bourgain AND abs:sets` (0 hits); arXiv API `abs:"Lambda(2)" AND abs:sets` (27 hits; first listed: 2607.15481, 2605.02955, 2310.04933) (arXiv full-text noise: the token "Lambda(2)" matches physics papers); WebSearch "\"true Lambda(2)\" OR \"true Λ(2)\" set open problem Bourgain Lambda(p) sets Expositiones Mathematicae 2025". It finds H. and M. Queffélec (HAL 2024) and the exposition by H. Jung, B. Langowski, A. Ortiz, T. Vu, Expo. Math. 43 (2025), arXiv:2504.18533. The exposition covers only p > 2 and p ∈ (1, 2) and does not discuss p = 2.
- Most recent source confirming openness: H. Queffélec, M. Queffélec, "Diophantine approximation and coboundary equations", HAL hal-04431858 (2024), §3.2.1: [pdf] "Bourgain ([3]) proved that, for each 2 < p < ∞ , there exists a “true” Λ(p)-set, i.e. a set Λ which is Λ(p), but not Λ(q) for any q > p. Whether there exist “true” Λ(2)-sets is an open question ([3])."
- Attackability: 1. The p = 2 endpoint escapes Bourgain's probabilistic method, and the problem is old and hard.

### P078 Kolmogorov's rearrangement problem and Garsia's conjecture (ZB-068, PL-041, ZC-048) -- STATUS: SOLVED (negative; claimed, unrefereed)

- Catalog: zbMATH review of J. Bourgain, "On Kolmogorov's rearrangement problem for orthogonal systems and Garsia's conjecture", LNM 1376 (1989): "Is there an absolute constant C<∞ such that any finite orthogonal system {φ_1,φ_2,…,φ_n} admits a rearrangement {φ_{π(1)},…,φ_{π(n)}} satisfying ||max_{m≤n}|Σ^m_{k=1} a_k φ_{π(k)}| ||_2 ≤ C(Σ|a_k|²)^{1/2}, for all scalars {a_k}?"
- Evidence: M. Lewko, "On Kolmogorov's rearrangement problem and Garsia's conjecture", arXiv:2609.18491v2 (Sept/Oct 2026): [abs] "We give negative answers to Kolmogorov's rearrangement problem and Garsia's conjecture. We construct a complete uniformly bounded orthonormal system for which every rearrangement admits a square-summable series divergent almost everywhere. ... A Walsh variant gives $N$-term $\{\pm1\}$-valued systems with $L^2$ maximal norm at least $c\log\log N$ in every ordering, matching Bourgain's upper bound."
- Searches done: arXiv API `abs:Kolmogorov AND abs:rearrangement AND abs:orthonormal` (1 hits; first listed: 2609.18491); arXiv API `abs:Garsia AND abs:conjecture AND abs:rearrangement` (2 hits; first listed: 2609.18491, 1106.0871).
- Attackability: n/a (claimed solved). A referee-style check of the Szemerédi-based combinatorial lemma is the natural audit.

### P082 Ergodic averages along squares in L¹ (LD-015, ZB-015) -- STATUS: SOLVED (negative)

- Catalog: J. Bourgain, "Pointwise ergodic theorems for arithmetic sets", Publ. Math. IHES 69 (1989) 5–45, p. 6: "The problem for L^1-functions remains open at the present time."
- Evidence:
  - Z. Buczolich, R. D. Mauldin, "Divergent square averages", Ann. of Math. 171 (2010) 1479–1530, arXiv:math/0504067: [abs] "We answer a question of J. Bourgain. We show that the sequence n^2 is L^1-universally bad."
  - P. LaVictoire, J. Anal. Math. 113 (2011), extends this to n^k.
  - Contrast (random sequences): W. Burstein, L. Catani, B. Krause, arXiv:2610.04106 (Oct 2026): [abs] "we prove that, almost surely, for every measure-preserving system and every integrable function, the ergodic averages formed by sampling along random sequences with quadratic growth converge almost everywhere." This does not affect the deterministic n² case.
- Searches done: arXiv API `abs:squares AND abs:"pointwise ergodic" AND abs:L1` (0 hits); arXiv API `abs:Bourgain AND abs:squares AND abs:"L^1" AND abs:ergodic` (1 hits; first listed: 2610.04106).
- Attackability: n/a.

### P083 Bourgain's multi-frequency lemma: sharp K-dependence (ZB-016) -- STATUS: STILL OPEN

- Catalog: Bourgain, Publ. Math. IHES 69 (1989), §4, Remark after Lemma 4.1: "Remark. — It is an interesting question whether there needs to be a dependence on the number K of base points in (4.3). The logarithmic dependence will suffice for our purpose."
- Evidence:
  - Upper bound O((log K)²) (Bourgain 1989).
  - Some growth is necessary. C. Demeter, "On some maximal multipliers in L^p", Rev. Mat. Iberoam. 26 (2010), arXiv:0901.4084: [pdf] "In [4] it was proved that at least a factor of (log N) 1/4 is needed on the right hand side."
  - B. Krause, arXiv:1402.1804: [pdf] "We further remark that this result is essentially sharp [2], since it has been shown that at least a power of log 1/4 N is needed on the right-hand side."
  - The answer to the first question ("needs to be a dependence?") is yes. The sharp order (exponent between 1/4 and 2) is undetermined.
  - A. Fragkos, B. Krause, N. Miheisi, Y.-C. Sun, arXiv:2607.05560v2 (Nov 2026), use "a variable-coefficient multi-frequency principle in the spirit of Bourgain" for the prime Carleson operator, but do not address the log-power. Hit 2611.29278 in the search below is unrelated.
- What remains: the exact power of log K in the L² multi-frequency maximal inequality.
- Searches done: arXiv API `abs:"multi-frequency" AND abs:Bourgain AND abs:lemma` (1 hits; first listed: 2010.00812); arXiv API `abs:"multi-frequency" AND abs:"maximal" AND abs:frequencies AND abs:sharp` (3 hits; first listed: 2611.29278, 2607.05560, 1211.5218); WebSearch "Bourgain multi-frequency lemma sharp constant log K squared lower bound (log K)^{1/4} maximal multipliers frequencies" (finds Demeter 2010, Krause 2014, Guo–Zorin-Kranich 2020, and a 2026 J. Fourier Anal. Appl. paper).
- Most recent source confirming openness: "Multi-Frequency Oscillation Estimates Arising in Pointwise Ergodic Theory", J. Fourier Anal. Appl. (2026), DOI 10.1007/s00041-026-10297-5. It restates the bound $C \log ^2 N$ and says "Theorem 1.1 is known to be essentially sharp [2]", with "essentially sharp" meaning up to the power of log.
- Attackability: 4. The question is precise and one-dimensional, with a clear exponent gap [1/4, 2]. Improved lower-bound constructions (random or arithmetic frequency sets, with exact L² computations) or a sharper chaining or entropy upper bound are checkable within 30 h. Even raising 1/4 to 1/2 would be new.

### P084 Bourgain–Wolff boundary unique continuation, smooth case (LD-042, ZB-024) -- STATUS: SOLVED (negative; claimed, unrefereed)

- Catalog: J. Bourgain, T. Wolff, Colloq. Math. 60/61 (1990) 253–260: "The main question remains open, that is, whether it is possible to have harmonic functions C^2 of C^∞ smooth up to the boundary whose gradients vanish on sets of positive measure."
- Evidence: G. Qin, W. Zhan, "Smooth Failure of Boundary Unique Continuation for Harmonic Functions", arXiv:2608.01683 (Aug 2026): [abs] "For every $n\geq 3$, we construct a nonconstant real-valued function $U\in C^\infty(\overline{\mathbb R^n_+})$, harmonic in the upper half-space, whose complete boundary jet vanishes on a compact nowhere dense subset of $\partial\mathbb R^n_+$ of positive $(n-1)$-dimensional measure. ... This resolves, in the negative, the smooth case of the boundary unique-continuation problem left open by Bourgain and Wolff in 1990".
- Searches done: arXiv API `abs:"harmonic functions" AND abs:gradient AND abs:"positive measure" AND abs:boundary` (0 hits); arXiv API `abs:"Bourgain-Wolff"` (2 hits; first listed: 1801.08745, math/0502102).
- Attackability: n/a (claimed solved). The real-analytic and C^{1,1}-type variants are separate questions, not treated here.

### P085 Double recurrence a.e. for two commuting transformations (ZB-019) -- STATUS: SOLVED (claimed; unrefereed)

- Catalog: J. Bourgain, "Double recurrence and almost sure convergence", J. Reine Angew. Math. 404 (1990) 140–161, §1 Remarks 1: "There are difficulties in extending the above theorem to the case of a general pair of commuting transformations T1, T2 acting on (Ω, μ)."
- Evidence: Z. Guo, R. Xiao, S. Zhang, "Pointwise convergence of bilinear ergodic averages for commuting transformations", arXiv:2610.26388v2 (Oct 2026): [abs] "Let $S,Q:X\to X$ be commuting probability-preserving transformations. Let $1\leq p,q\leq\infty$ satisfy $1/p+1/q\leq1$. We prove that, for every fixed $F\in L^p(μ)$ and $G\in L^q(μ)$, the averages $$ \frac1N\sum_{n=1}^N F(S^nx)G(Q^nx) $$ converge almost everywhere as $N\to\infty$."
- Searches done: arXiv API `abs:"double recurrence" AND abs:commuting` (4 hits; first listed: 2507.15528, 1506.06730, 1410.5385); arXiv API `abs:"commuting transformations" AND abs:"pointwise convergence" AND abs:bilinear` (0 hits).
- Attackability: n/a (claimed solved). This is very recent and unrefereed, and the claim (a long-standing problem) warrants independent checking. The polynomial-time and three-transformation versions remain open (see P426).

### P087 Absolute continuity of Bernoulli convolutions (ZB-022, AX2-015) -- STATUS: PARTIALLY SOLVED

- Catalog: J. Bourgain, Israel J. Math. 71 (1990), intro: "The problems for which ξ > ½ the measure μ is continuous is unsolved." Here "continuous" in context means absolutely continuous.
- Evidence:
  - Solomyak (Ann. of Math. 1995): L² density for a.e. ξ ∈ (1/2, 1).
  - Erdős: reciprocals of Pisot numbers give singular measures.
  - S. Kittle, C. Kogler, arXiv:2611.17277 (Nov 2026), §1: [TeX] "Another important result is due to Shmerkin \cite{Shm19}*{Theorem~1.3}, who showed that $\nu_\lambda$ has a density in $L^p$ for every finite $p>1$ and all parameters $\lambda\in(1/2,1)$ outside a set of Hausdorff dimension zero."
  - Explicit parameters: Varjú (JAMS 2019) and Kittle–Kogler (2025), as recorded in the same paper: [TeX] "There was no progress on understanding absolute continuity for explicit $\lambda$ until Varjú \cite{Var19} proved in 2019 that $\nu_{\lambda}$ is absolutely continuous if $\lambda > 1 - c\min\{\log M_{\lambda}, (\log M_{\lambda})^{-2}\}$".
  - Kittle–Kogler 2026 give the first explicit non-Garsia examples with continuous density.
  - Claimed since then (added 22 December 2026; all unrefereed): the reciprocals of the two quartic Salem numbers in (1, 2) are singular parameters, so Pisot reciprocals are not the only ones (Cheng–Fang–Ma–Zhang, arXiv:2610.12072v2, Theorem 1.1); every rational ξ ∈ (1/2, 1) gives an absolutely continuous measure (the same authors, arXiv:2612.33422v1, Corollary C); ξ = 3^{-1/2} and ξ = 3^{-1/4} give absolutely continuous measures (Jiang–Xi, arXiv:2612.30267v1, Corollary 3.4).
- What remains: a characterization of the singular parameters, for example Salem numbers of degree at least 6.
- Searches done: none run here; this is a famous problem, and the key citations come from the Kittle–Kogler introduction.
- Most recent source confirming openness: Kittle–Kogler, arXiv:2611.17277 (Nov 2026). It establishes only explicit examples, and its survey of results stops short of a characterization.
- Attackability: 1. This is a famous problem.

### P090 General conditions for L²-maximal inequalities for multiplier sequences (ZB-023) -- STATUS: UNCLEAR

- Catalog: Bourgain, Israel J. Math. 71 (1990), (1.18): "it seems to me a natural problem to seek for rather general conditions on a sequence of multipliers ... for which an L²-maximal inequality holds ... This problem is most likely still too general."
- Evidence: this is a programmatic question. Partial general criteria exist, for example Bourgain's entropy criterion (J. Bourgain, "Almost sure convergence and bounded entropy", Israel J. Math. 63 (1988)) and the oscillation and variational frameworks of Jones–Kaufman–Rosenblatt–Wierdl. Bourgain himself flags the problem as "most likely still too general".
- Searches done: arXiv API `abs:"maximal inequality" AND abs:multipliers AND abs:"probability measures" AND abs:entropy` (0 hits); arXiv API `abs:Bourgain AND abs:"entropy" AND abs:"maximal" AND abs:multipliers` (0 hits).
- Why UNCLEAR: there is no precise statement to verify.
- Attackability: n/a.

### P091 Kakeya conjectures (set and maximal) (ZB-027, ZB-035, PL-039, ZC-049, ZB-077, PL-046, ZD-021, ZB-036 part) -- STATUS: SOLVED (claimed; unrefereed in general; R³ set case by Wang–Zahl 2025)

- Catalog: Bourgain, GAFA 1 (1991) and later: "(1.7) It is a conjecture that K_d(p,δ) = O(δ^{-ε}) for p ≥ d. (1.8) This would imply that a set in R^d containing a line segment in every direction has Hausdorff dimension d. This is an open problem, already for d = 3."
- Evidence:
  - R³ set conjecture: H. Wang, J. Zahl, "Volume estimates for unions of convex sets, and the Kakeya set conjecture in three dimensions", arXiv:2502.17655 (2025): [abs] "As a consequence, we prove that every Kakeya set in $\mathbb{R}^3$ has Minkowski and Hausdorff dimension 3." A streamlined proof is L. Guth, H. Wang, J. Zahl, arXiv:2601.14411v2 (2026).
  - All dimensions, maximal form, claimed: the unrefereed manuscript "Local smoothing for the Euclidean wave equation" (dated October 25, 2026; issued without individual authors; local copy /agent/work/bes52/ls_manuscript.txt). Its abstract: [pdf] "We also prove the Kakeya and Nikodym maximal conjectures; in particular, every Euclidean Kakeya set has full Hausdorff dimension."
  - Its Corollary 9.1 ("Spherical extension and Kakeya"): [pdf] "∥Kδ f ∥Ln (S n−1 ) ≤ Cn [log(2/δ)]4/pc ∥f ∥Ln (Rn ) . Every subset of Rn containing a unit line segment in each direction has Hausdorff dimension n."
  - The same manuscript cites separate (Sept 2026) results: a three-dimensional maximal estimate with δ^{−ε} loss and a four-dimensional Hausdorff-dimension theorem.
  - Corroboration (not verification): N. Kulkarni, arXiv:2611.41538 (Nov 2026): [abs] "A recent manuscript released by [the issuing organization] proves Sogge's local smoothing conjecture in all dimensions. Because local smoothing implies the Kakeya conjecture, that manuscript resolves the Kakeya conjecture in full."
- What remains: independent verification of the October 2026 manuscript. In the refereed record, the d ≥ 4 Hausdorff and maximal versions were open before it.
- Searches done: famous problem. Key sources: arXiv id lookups for 2502.17655, 2601.14411 and 2611.41538, and the local manuscript.
- Attackability: n/a (claimed solved). Auditing Corollary 9.1's deduction from local smoothing (the random-signs argument) is a natural verification task.
### P093 Nikodym sets and the radial multiplier fact (ZB-029) -- STATUS: SOLVED (claimed; unrefereed) for the Nikodym conjecture; radial-multiplier fact (5.5) not checked

- Catalog: Bourgain, GAFA 1 (1991), p. 170: "(5.3) One may again conjecture that a Nikodym set in R^d needs to have Hausdorff dimension d. This fact is correct for d = 2 and open for d ≥ 3." and "(5.4) C. Fefferman's remarkable paper on ball-multipliers ... implies that the dimension conjecture stated in (5.3) is a corollary of the following fact (unknown for d ≥ 3) on radial multipliers".
- Evidence: the unrefereed October 25, 2026 manuscript "Local smoothing for the Euclidean wave equation" (see P091), §9.4: [pdf] "For the Nikodym maximal function Nδ f (x), take the supremum of the same tube averages over all unit segments through x. The estimate just proved gives ∥Nδ f ∥Ln (Rn ) ≲ L(1/δ)2A ∥f ∥Ln (Rn ) . (9.7)". Introduction: [pdf] "A projective change of variables gives the corresponding Nikodym maximal estimate for tubes through a given point (see (9.7))."
- What remains: independent verification. Also, whether the manuscript's Bochner–Riesz and local smoothing results imply Bourgain's radial-multiplier statement (5.5) was not checked.
- Searches done: arXiv API `abs:Nikodym AND abs:"maximal" AND abs:conjecture` (4 hits; first listed: 2610.02483, 2609.39217, 2411.04438); arXiv API `abs:Nikodym AND abs:"Hausdorff dimension"` (11 hits; first listed: 2508.17706, 2210.09955, 2210.08320); grep of the local manuscript for "Nikodym".
- Attackability: n/a for the Nikodym conjecture (claimed). For the radial-multiplier fact (5.5), if it is not implied: 2.

### P094 Bochner–Riesz square function in d ≥ 3 (ZB-030) -- STATUS: SOLVED (claimed; conditional on unrefereed manuscripts; logarithmic loss)

- Catalog: Bourgain, GAFA 1 (1991), §7, p. 184 (verified against the local OCR /agent/work/bes52/gafa1_LOG_0010.ocr.txt): "The first step consists of an estimate by a square function. For d = 2, p = 4 one has equivalence. For d ≥ 3, we don't know the accurate estimate unless p ≥ 2(d+1)/(d−1)."
- Evidence:
  - F. Temur, "The square function estimates for cones in arbitrary dimensions and elliptic quadrics", arXiv:2611.07085 (Nov 2026): [abs] "We demonstrate that the square function estimate for the light cone in $\R^d$, $d\ge3$, at the exponent $p=2(d-1)/(d-2)$, with loss $[\log(2R)]^{5/p}$ can be deduced from local-smoothing and auxiliary-energy statements in the October 25, 2026 [...] manuscript. Exact affine sections preserve these logarithmic bounds and give corresponding estimates for spheres, ellipsoids, elliptic paraboloids, and compact patches of two-sheet elliptic hyperboloids in $\R^{d-1}$." The bracket replaces an organization name.
  - Earlier, for d = 4 (cone) and hence the sphere in R³ at L³: Temur, arXiv:2610.12681 (Oct 2026), conditional on a September 2026 manuscript.
- What remains: verification of the inputs. The estimates carry a logarithmic loss, so a loss-free square function estimate in d ≥ 3 is still not claimed.
- Searches done: arXiv API `abs:"reverse square function"` (8 hits; first listed: 2610.12681, 2610.01567, 2609.13105); arXiv API `abs:"square function" AND abs:sphere AND abs:"Bochner-Riesz"` (0 hits).
- Attackability: n/a (claimed). The loss-free version is a separate question (compare P344).

### P095 Replacing the factorization measure by Lebesgue measure (ZB-031) -- STATUS: SOLVED (in substance; superseded)

- Catalog: J. Bourgain, "L^p-estimates for oscillatory integrals in several variables", GAFA 1 (1991) 321–374, §7(i): "It is a natural to ask when μ may be replaced by the standard measure dy. ... This case is special and a procedure to deal with a general phase function, even assuming linearity in x, seems unclear."
- Evidence: the factorization step was bypassed. Direct Lebesgue-measure L^p bounds for Hörmander-type operators were proved by Bourgain–Guth (GAFA 21 (2011), arXiv:1012.3760) and in sharp form for positive-definite phases by L. Guth, J. Hickman, M. Iliopoulou, "Sharp estimates for oscillatory integral operators via polynomial partitioning", Acta Math. 223 (2019), arXiv:1710.10349: [abs] "The sharp range of $L^p$-estimates for the class of Hörmander-type oscillatory integral operators is established in all dimensions under a positive-definite assumption on the phase."
- What remains: the literal question (for which phases does the factorization measure reduce to dy?) is not addressed as such. For general signature, the sharp ranges are still open (see P338).
- Searches done: arXiv API `abs:"oscillatory integral operators" AND abs:"sharp" AND abs:Hormander` (0 hits); arXiv API `abs:"factorization" AND abs:"oscillatory integral"` (22 hits; first listed: 2609.37300, 2608.06178, 2605.26033).
- Attackability: n/a.

### P100 Stein's restriction conjecture in R³ (μ̂ ∈ L^p, p > 3) (ZB-036, AX1-034, ZD-020) -- STATUS: SOLVED (claimed; unrefereed)

- Catalog: J. Bourgain, "On the restriction and multiplier problems in R³", LNM 1469 (1991) 179–191, §0: "PROBLEM 1. Let μ be a measure carried by the 2-sphere S² such that […] For which p is the Fourier transform μ̂ in L^p(R³)? […] It is a conjecture that one may take in fact p > 3."
- Evidence:
  - Claimed: the October 2026 manuscript (P091), Corollary 9.3 ("Global Fourier extension"): [pdf] "Let 1 < a ≤ ∞ and b < ∞. If b > pc, b > (n+1)/(n−1) a′, then ∥Eg∥Lb(Rn) ≲n,a,b ∥g∥La(Sn−1)" and "These are strong estimates, including when a = ∞." With n = 3 and a = ∞ this gives p > 3.
  - Refereed-level record before that: H. Wang, S. Wu, "Restriction estimates using decoupling theorems and two-ends Furstenberg inequalities", arXiv:2411.08871 (2024), giving p > 22/7 in R³.
  - X. Wang, arXiv:2610.17752v3 (2026), notes: [abs] "In several dimensions, including $n=9$, the resulting exponents were the best known before the recent proof of the local smoothing conjecture by [...]."
- What remains: verification of the manuscript.
- Searches done: famous problem. Key sources: arXiv lookups for 2411.08871 and 2610.17752, and the local manuscript.
- Attackability: n/a (claimed).

### P114 L¹ norms of L²-normalized exponential sums (Israel J. Math. 84, 1993) (ZB-041, MEM-037, LD-052) -- STATUS: EXCLUDED-OWNER

- Catalog: J. Bourgain, "On the spectral type of Ornstein's class one transformations", Israel J. Math. 84 (1993) 53–63, Appendix (3.1): "Is sup_{n>1} β_n < 1?"
- Per PROTOCOL (owner exclusion, including the squares case and direct variants), this was not researched and must not be attacked.
- Attackability: excluded.

### P116 Rokhlin's multiple mixing problem (ZB-040) -- STATUS: STILL OPEN

- Catalog: Bourgain, Israel J. Math. 84 (1993), Remark: "It is a well known open problem whether mixing transformations are mixing of all order. In the case of rank 1 transformations (in general) S. Kalikow [5] proved that 2-mixing implies 3-mixing."
- Evidence: rank-one mixing transformations are mixing of all orders (Kalikow 1984 for order 3; Ryzhikov 1993 for all orders). The general problem is open.
- Searches done: famous problem; arXiv id lookup for 2607.11852.
- Most recent source confirming openness: V. V. Ryzhikov, "Around Kalikow's theorem on multiple mixing", arXiv:2607.11852v2 (July 2026): [TeX] "Over the past 30 years, there has been no progress coserning [sic]  the problem $MSJ(2)=MSJ(3)$? If there is a counterexample with simple  spectrum, then  this example  solves both the Banach simple Lesbegue spectrum  problem  and Rokhlin multiple mixing problem."
- Attackability: 1. This is a famous problem.

### P117 Falconer distance set conjecture (n/2 threshold) (ZB-042, ZC-052) -- STATUS: STILL OPEN

- Catalog: J. Bourgain, "Hausdorff dimension and distance sets", Israel J. Math. 87 (1994) 193–201, footnote: "(*) dim A > n/2 would be the optimal result."
- Evidence: the best planar threshold is 5/4 (Guth–Iosevich–Ou–Wang, Invent. Math. 2020). S. Gan, B. Liu, S. Wu, arXiv:2610.05015 (Oct 2026): [abs] "We give an alternative proof of the $5/4$ result of Guth-Iosevich-Ou-Wang ... Moreover, we are able to beat the $5/4$ barrier if the packing dimension of $E$ is $<2$." In higher dimensions: M. Csörnyei, D. M. Stull, arXiv:2609.38742 (Sept 2026), on pinned distance sets in R³ and R⁴.
- Searches done: famous problem; arXiv id lookups for 2610.05015 and 2609.38742.
- Most recent source confirming openness: Gan–Liu–Wu (Oct 2026). Beating 5/4 only under a packing-dimension hypothesis shows the general planar threshold remains 5/4, above the conjectured 1.
- Attackability: 1. This is a famous problem.

### P119 "Structure of the space of uniformly convergent Fourier series" (problem book) (PL-048) -- STATUS: UNCLEAR

- Catalog: problem book chapter 1 (Banach spaces, ed. S. Kislyakov), Problem 1.2, p. 6. Only the title is known; the text was not accessed.
- Evidence: related known results on U are Bourgain (Pełczyński property, uniform ℓ¹ⁿ copies), S. F. Saccone (J. Funct. Anal. 1997; Proc. AMS 1999), and P. Lefèvre, L. Rodríguez-Piazza (Math. Ann. 337 (2007)). The specific open item P032 (Grothendieck property of U*) is still open.
- Searches done: arXiv API `abs:"uniformly convergent Fourier series"` (5 hits; first listed: 2003.03370, 1611.05398, 1605.08516); arXiv API `abs:"space U" AND abs:"Fourier series"` (2 hits; first listed: 1807.03949, 1203.6703).
- Why UNCLEAR: the problem statement is unavailable.
- Attackability: n/a.

### P121 Cone multipliers: for which surfaces is (μ*μ)^∧ ρ in L^p, p < 2? (ZB-055) -- STATUS: UNCLEAR (programmatic)

- Catalog: J. Bourgain, "Estimates for cone multipliers", Oper. Theory Adv. Appl. 77 (1995) 41–60: "This fact and especially an understanding for what surfaces this phenomenon holds, seems of independent interest."
- Evidence: the phenomenon (L^p bounds for (μ*μ)^∧, p < 2, away from the surface) is what bilinear restriction theory quantifies. Key works: Tao–Vargas–Vega (JAMS 1998); Wolff (Ann. of Math. 2001, cone); Tao (GAFA 2003, paraboloid); Lee and Vargas for general surfaces with transversality. These give sharp bilinear L^p bounds, p > (n+3)/(n+1), for surfaces with suitable curvature and transversality. A sufficient condition for general hypersurfaces (transversality and a condition on the shape operators): I. Bejenaru, IMRN 2017, 7109–7147, arXiv:1601.01000, Theorem 1.1 (added 22 December 2026). In the formula of the question ρ must multiply μ*μ before the Fourier transform is taken.
- Searches done: arXiv API `abs:"cone multipliers" AND abs:convolution` (2 hits; first listed: 2511.05243, 2202.13584); arXiv API `abs:"bilinear restriction" AND abs:cone` (6 hits; first listed: 2208.02911, 2106.15619, 2005.10944).
- Why UNCLEAR: the question is an invitation to understand a phenomenon rather than a precise statement. It is largely answered by bilinear restriction theory for curved and conical surfaces.
- Attackability: n/a.

### P145 Sums–differences exponent (Bourgain's arithmetic Kakeya route) (MEM-007) -- STATUS: STILL OPEN (optimal exponent)

- Catalog: C. Demeter, Bull. AMS 58 (2021) 191–204, §4: "Then there is $\alpha <2$ (independent of $A,B,G$) such that $|\{a-b:\;(a,b)\in G\}|\le N^{\alpha }.$" … "In Reference 16 Bourgain has verified this principle with $\alpha =\frac{25}{13}$" (Bourgain, GAFA 9 (1999)).
- Evidence:
  - Katz–Tao (1999): 11/6.
  - A. Farnamfar, "A New Record for the Katz-Tao Sum-Difference Exponent", arXiv:2611.19594 (Nov 2026, unrefereed, computer-certified): [abs] "We prove the record bound $C_{3b}\le 209357544569848128/114631769327023765=1.8263483657186\ldots$ for the Katz-Tao sum-difference exponent, valid in every abelian group without $2$-torsion."
  - Context for the many-slope route: T. Tao, "Sum-difference exponents for boundedly many slopes, and rational complexity", arXiv:2511.15135 (2025): [abs] "the arithmetic Kakeya conjecture, which implies the Kakeya conjecture in all dimensions, asserts that the infimum of such exponents is $1$. The best upper bound on this infimum currently is $1.67513\dots$." For boundedly many slopes he shows "these exponents converge to $2$ at a rate controlled by the \emph{rational complexity} of $s$ relative to $R$".
  - Lower bound ≈ 1.779. The paper's table (main.tex l.56) reads "Lower (rounded) & Lemm; [2025 computer-search study] & 2015/2025 & $\approx1.779$" (brackets replace a product name). So this unconstrained principle cannot reach α → 1. Demeter's remark concerns versions with added linear constraints.
- What remains: the exact exponent C_{3b} ∈ [≈1.779, 1.82635] (claimed), and the constrained versions relevant to Kakeya.
- Searches done: arXiv API `abs:"sums" AND abs:"differences" AND abs:Kakeya AND abs:exponent` (1 hits; first listed: 2511.15135); arXiv API `abs:"sum-difference" AND abs:Kakeya` (2 hits; first listed: 2511.15135, 2411.13395); arXiv id lookup for 2611.19594.
- Most recent source confirming openness: Farnamfar (Nov 2026). It improves the upper bound, so the exact value is not known.
- Attackability: 4. The gap is numerical, and upper bounds come from entropy-inequality (Shannon) certificates that can be checked exactly. A new certificate or a better extremal distribution is a plausible 30 h computational-mathematical result.
### P146 Topics of the "Frontiers" survey (PL-043) -- STATUS: UNCLEAR

- Catalog: J. Bourgain, "Harmonic analysis and combinatorics: how much may they contribute to each other?", in Mathematics: Frontiers and Perspectives, AMS (2000) 13–32. Only the zbMATH review is available: [review] "Topics discussed include: (i) The dimension conjecture for Besicovitch sets and its relation to oscillatory integrals and Dirichlet series, (ii) Problems related to arithmetic progressions, (iii) Sharp threshold of monotone random properties."
- Evidence: no explicit problem statement was accessed. The topics map onto entries already in this batch or in other batches: Kakeya dimension (claimed solved; see P100/P093), sum-difference exponents (P145), and sharp thresholds.
- Searches done: arXiv API `abs:Bourgain AND abs:"harmonic analysis and combinatorics"` (0 hits); arXiv API `abs:Besicovitch AND abs:"Dirichlet series" AND abs:Bourgain` (0 hits).
- Why UNCLEAR: there is no precise statement to assign a status to.
- Attackability: n/a.

### P149 Haar/martingale characterization of H^{s,p}: cases left by Proposition F.1 (ZC-018) -- STATUS: SOLVED (in substance)

- Catalog: J. Bourgain, H. Brezis, P. Mironescu, "Lifting in Sobolev spaces", J. Anal. Math. 80 (2000), App. F, p. 79: [OCR] "Proposition F.1 leaves some cases unanswered; they will possibly be addressed elsewhere. Again, Proposition F.1 is relevant to the question of Triebel [34] concerning the representation of Besov and Sobolev spaces in the Haar system."
- Evidence: Triebel's question on the Haar system in Sobolev, Triebel–Lizorkin and Besov spaces has been settled.
  - A. Seeger, T. Ullrich: unconditional basis property and its failure (Math. Z. 285 (2017); Constr. Approx. 2017).
  - G. Garrigós, A. Seeger, T. Ullrich, arXiv:1609.08225 (JFAA 24 (2018)): [abs] "the multivariate Haar system is a Schauder basis in the classical Sobolev spaces on $\mathbb R^d$ with integrability $1<p<\infty$ and smoothness $1/p-1<s<1/p$".
  - Garrigós–Seeger–Ullrich, arXiv:1907.03738: [abs] "Together with the earlier results in [10], [4], this completes the picture for such properties in the Triebel-Lizorkin scale, and complements a similar study for the Besov spaces given in [5]."
- What remains: I did not verify that each specific case left open by Proposition F.1 (a square-function characterization) is covered by these results.
- Searches done: arXiv API `abs:Haar AND abs:"Triebel-Lizorkin" AND abs:basis` (8 hits; first listed: 2504.12783, 2209.02630, 1912.08034); arXiv API `abs:"Haar system" AND abs:"Sobolev spaces" AND abs:unconditional` (3 hits; first listed: 2301.11906, 2209.02630, 1507.01211).
- Attackability: n/a.

### P159 √q growth of the smooth Littlewood–Paley square-function constant (ZC-020) -- STATUS: UNCLEAR

- Catalog: J. Bourgain, H. Brezis, P. Mironescu, J. Anal. Math. 87 (2002), §4, Remark 2: [OCR] "Remark 2. One should expect (3) also to hold if [Δ̃_j] is replaced by [Δ_j] above, but we do not need this fact." Here (3) is ‖f‖_q ≤ C√q ‖(Σ|Δ̃_j f|²)^{1/2}‖_q (q > 2) for dyadic martingale differences, and Δ_j is the smooth Littlewood–Paley decomposition.
- Evidence: no paper found that states the √q bound for the smooth discrete Littlewood–Paley square function. For the Lusin area function, the analogous √q growth follows from the Chang–Wilson–Wolff good-λ inequality with Gaussian decay (Comment. Math. Helv. 60 (1985)). The standard duality argument gives only O(q).
- Not checked: M. Wilson's monograph on weighted Littlewood–Paley theory and exponential-square integrability (LNM 1924, 2008) may contain the discrete smooth case.
- Searches done: arXiv API `abs:"Littlewood-Paley" AND abs:"square function" AND abs:"sqrt" AND abs:constant` (0 hits); arXiv API `abs:"square function" AND abs:"growth" AND abs:"Littlewood-Paley" AND abs:"L^p"` (3 hits; first listed: 1805.06060, 1505.02185, 1103.1715).
- Why UNCLEAR: it is plausibly known to experts but not located.
- Attackability: 3. The statement is precise and checkable. If unproved, a proof by transferring the Chang–Wilson–Wolff good-λ argument to the discrete smooth square function is a realistic 30 h project. Search the literature first.

### P167 H^{1/2}+W^{1,1} control by the H^{−1/2}+L¹ norm of the gradient (JAMS (1.16)) (ZC-005, LD-044, MEM-025) -- STATUS: SOLVED (negative; claimed; unrefereed)

- Catalog: J. Bourgain, H. Brezis, J. Amer. Math. Soc. 16 (2003), p. 397: "After duality the required statement would be (1.16) ‖u − ⨍u‖_{H^{1/2}+W^{1,1}} ≤ C‖grad u‖_{H^{−1/2}+L^1} but we do not know whether (1.16) holds."
- Evidence: C. Zhang, "A Counterexample to a Bourgain-Brezis Sum-Space Estimate", arXiv:2610.35882 (2026): [abs] "A question of Bourgain and Brezis, later restated as Open Problem 7.1 by Brezis, asks whether the $H^{1/2}+W^{1,1}$ norm of a mean-zero scalar function is controlled by the ambient $H^{-1/2}+L^1$ sum norm of its gradient. We show that this estimate fails in every dimension $N\geq 2$."
- What remains: refereeing and verification.
- Searches done: arXiv API `abs:"H^{1/2}" AND abs:"W^{1,1}" AND abs:gradient` (1 hits; first listed: 2610.35882); arXiv API `abs:Bourgain AND abs:Brezis AND abs:divergence` (8 hits; first listed: 2610.37078, 2208.07806, 2010.14079).
- Attackability: n/a (claimed answered).

### P168 Which spaces X, W^{1,d} ⊂ X ⊂ BMO, admit F = Σ R_j Y_j with Y_j ∈ L^∞ ∩ X? (ZC-006, LD-046) -- STATUS: PARTIALLY SOLVED
- Update of 22 December 2026: Partial progress of this project (AI-generated proofs, audited by AI, the main part
  reconstructed independently by a second AI agent, not refereed, not checked by a human), 22 December 2026: for the
  critical Besov and Triebel–Lizorkin spaces with Morrey norms (among them Q_α) and for Sobolev spaces over
  rearrangement-invariant spaces it is decided which of them have the weak and which have the strong form; see the
  sheet and papers/p168-bounded-riesz-decompositions.pdf. Close earlier sources: Van Schaftingen (J. Funct. Anal. 236
  (2006); Proc. AMS 138 (2010)), Cohen–DeVore–Tadmor (arXiv:2405.12703), Curcă (Ann. Sc. Norm. Super. Pisa 2025;
  arXiv:2604.23158), Zhang (arXiv:2610.35882). A condition on a general X is not known.

- Catalog: Bourgain–Brezis, JAMS 16 (2003), pp. 395–396: "This raises the question what are the function spaces X, W^{1,d} ⊂ X ⊂ BMO, such that every F ∈ X has a decomposition (1.10) F = Σ_{j=1}^d R_j Y_j where Y_j ∈ L^∞ or (assuming the Riesz transforms bounded on X) the stronger property Y_j ∈ L^∞ ∩ X."
- Evidence:
  - The weak form (Y_j ∈ L^∞) does not hold for all of BMO (corrected 22 December 2026). The Fefferman–Stein decomposition has an extra bounded term Y_0 (Bourgain–Brezis, p. 395, (1.9)), and for BMO it cannot be dropped: Uchiyama, Acta Math. 148 (1982) 215–241, Theorem 1 and Remark 1.2 (after Janson, Math. Scand. 41 (1977) 140–152); the symbols of the Riesz transforms are odd, so his rank condition fails without the identity.
  - Weak form, description by duality: Liu–Xiao, Appl. Comput. Harmon. Anal. 51 (2021) 17–55 (arXiv:1904.03994v2, Theorem 4.4).
  - The strong form for X = W^{1,d} is Bourgain–Brezis (2003, 2007).
  - Critical fractional and Triebel–Lizorkin spaces: P. Bousquet, E. Russ, Y. Wang, P.-L. Yung, arXiv:1709.01762: [abs] "Bourgain and Brezis also asked whether this result can be extended to differential forms with coefficients in the fractional Sobolev space $\dot{W}^{s,p}$ with $sp=d$. We give a positive answer to this question, in the more general context of Triebel-Lizorkin spaces, provided that $d-κ\leq l\leq d-1$".
  - A. Cohen, R. DeVore, E. Tadmor, arXiv:2405.12703 (2024): constructive bounded solutions of div u = f in critical spaces.
  - Strong form, new examples by real interpolation: E. Curcă, arXiv:2604.23158v1 (2026, unrefereed), Theorem 2.
- What remains: there is no characterization of the admissible X.
- Searches done: arXiv API `abs:"div Y" AND abs:Bourgain AND abs:Brezis` (1 hits; first listed: 2405.12703); arXiv API `abs:"Riesz transforms" AND abs:"L^\infty" AND abs:BMO AND abs:decomposition` (3 hits; first listed: 2611.36081, 1904.03994, 1505.04375).
- Attackability: 2. The question is programmatic. A specific new X (for example a Lorentz–Sobolev or Besov space) might be checkable, but no such target has been identified.

### P173 Finite-field Kakeya set conjecture in F_q³ (AX1-006) -- STATUS: SOLVED

- Catalog: Bourgain–Katz–Tao, GAFA 14 (2004), §8: "The \emph{Kakeya set conjecture for finite fields}\footnote{...} asserts that for every Besicovitch set $P$, one has the estimate $|P| \geq C_\eps |F|^{3-\eps}$ for every $\eps > 0$".
- Evidence: Z. Dvir, "On the size of Kakeya sets in finite fields", J. Amer. Math. Soc. 22 (2009) 1093–1097, proves |P| ≥ c_n |F|^n in all dimensions. Ellenberg–Oberlin–Tao (Mathematika 56 (2010)) prove the maximal-function version.
- Searches done: famous result.
- Attackability: n/a.

### P194 Phase decomposition in W^{1/p,p} + W^{1,1} for p > 2 (CPAM Open Problem 1) (ZC-013) -- STATUS: SOLVED

- Catalog: J. Bourgain, H. Brezis, P. Mironescu, Comm. Pure Appl. Math. 58 (2005), p. 530: "OPEN PROBLEM 1 Let ϕ ∈ C^∞(Ī; R), g = e^{iϕ}, and p > 2. Does there exist a decomposition ϕ = ϕ_1 + ϕ_2, with (0.3′) |ϕ_1|_{1/p,p} ≤ C|g|_{1/p,p} and (0.4′) |ϕ_2|_{W^{1,1}} ≤ C|g|^p_{1/p,p}? We are also interested in the same question when I is replaced by (0, 1)^N."
- Evidence:
  - H.-M. Nguyen, "Inequalities related to liftings and applications", C. R. Math. Acad. Sci. Paris 346 (2008) 957–962. Abstract: "Using these inequalities, we answer a question of J. Bourgain, H. Brezis, and P. Mironescu in [...]"; the body says "The main goal of this Note is to give an affirmative answer to this question in the case d = 1."
  - All dimensions: P. Mironescu, "Lifting of S¹-valued maps in sums of Sobolev spaces", HAL hal-00747663 (2008 preprint; related notes in C. R. Math. Acad. Sci. Paris 346 (2008) 1039–1044 and 348 (2010) 743–746). Abstract [abs]: "let $0$<$s$<$1$, $\varphi\in C^\infty ([-1,1]^N ; {\mathbb R})$ and set $u=e^{\imath\varphi}$. Then we may split $\varphi=\varphi_1+\varphi_2$, where the smooth maps $\varphi_1$ and $\varphi_2$ satisfy (*) $|\varphi_1|_{W^{s,p}}\le C\, |u|_{W^{s,p}}$ and $\|\nabla\varphi_2\|_{L^{sp}}\le C\, |u|_{W^{s,p}}^{1/s}$." and "Estimate (∗) answers (and generalizes) a question of Bourgain, Brezis and the author (Comm. Pure Appl. Math. 2005)." At s = 1/p this is exactly (0.3′)–(0.4′) on (0,1)^N.
  - J. Van Schaftingen (arXiv:2301.07663, Theorem 1.1) records the related lifting characterization Ẇ^{s,p} + Ẇ^{1,sp} for simply connected compact manifolds with sp ≥ 2, citing "a sequence of works by Bourgain, Brezis, Mironescu and Nguyen". That regime does not include s = 1/p.
- Searches done: arXiv API `abs:lifting AND abs:"fractional Sobolev" AND abs:phase` (0 hits); arXiv API `abs:Mironescu AND abs:lifting AND abs:decomposition` (0 hits); WebSearch "Bourgain Brezis Mironescu "open problem 1" decomposition phase W^{1/p,p} + W^{1,1} p>2 solved Nguyen Mironescu lifting"; HAL record hal-00747663 (abstract read).
- Attackability: n/a.

### P205 "Hearing the winding number" in W^{1/p,p} for all p (AX1-010) -- STATUS: STILL OPEN

- Catalog: J. Bourgain, G. Kozma, "One cannot hear the winding number", JEMS 9 (2007), §1: "In particular Kahane's argument shows that in $W^{1/3,3}$ the absolute values of the Fourier transform determine the winding number, which can be picturesquely described as {}``hearing the winding number''. It is conjectured that one can hear the winding number in the class $W^{1/p,p}$ for any $p$."
- Evidence:
  - The Bourgain–Kozma counterexample consists of continuous maps that are not in these classes: [TeX] "The constructed $f$ and $g$ are highly singular."
  - R. L. Frank, P. Ivanisvili, arXiv:2607.25862 (July 2026): [abs] "We show that no summation process satisfying Brezis's natural axioms can recover the degree universally for $α=1/3$, thereby resolving an open problem by Brezis." This rules out the linear-summation route at the Hölder endpoint 1/3, but does not decide whether |f̂| determines the degree there.
- Searches done: arXiv API `abs:"winding number" AND abs:Fourier` (25 hits; first listed: 2611.04530, 2610.09673, 2609.27714); arXiv API `abs:"hearing the winding number"` (0 hits); local reading of the Bourgain–Kozma TeX (arXiv:math/0612192).
- Most recent source confirming openness: Frank–Ivanisvili (2026) treats only universal summation at α = 1/3. No result determining the degree from |f̂| in W^{1/p,p}, p > 3, or a counterexample in such a class, was found.
- Attackability: 2. The question is precise. The natural (linear) method is blocked at the endpoint, and a counterexample would require upgrading the highly singular Bourgain–Kozma construction to W^{1/p,p}.

### P216 Spectral gap / non-commutative Diophantine property in SU(2) for generic or non-algebraic generators (MEM-018, ZD-001, ZC-053, AX2-013, AX3-001) -- STATUS: STILL OPEN

- Catalog: Bourgain–Gamburd, Invent. Math. 171 (2008); openness per A. Gamburd, Notices AMS 67 (2020): "A major open question is whether [symbol lost] generic in measure in SU(2) satisfies NDP."
- Evidence: Bourgain–Gamburd proved the spectral gap for algebraic entries. O. Pikhurko, K. Sakamoto, "A zero-one law for the spectral gap property of pairs in SU(2)", arXiv:2603.17869v2 (Mar 2026, revised Oct 2026): [abs] "For $n \ge 2$, Gamburd, Jakobson, and Sarnak [...] conjectured that almost every $n$-tuple in $\mathrm{SU}(2)$ has a spectral gap. Toward this conjecture, Fisher [...] established a zero-one law for $n \ge 3$, but obtained only a partial result for $n=2$. In this paper, we prove that the zero-one law also holds for $n=2$." The bracketed ellipses replace bibliographic data.
- Searches done: famous problem; arXiv id lookup for 2603.17869.
- Most recent source confirming openness: Pikhurko–Sakamoto (2026). A zero-one law is proved and the conjecture remains "conjectured".
- Attackability: 1. This is a famous problem.

### P220 Does the BCK constant change when f is restricted to the Schwartz class? (AX1-015) -- STATUS: PARTIALLY SOLVED

- Catalog: Bourgain–Clozel–Kahane, Ann. Inst. Fourier 60 (2010), §1: "Il n'est point \'evident que la borne $A$ d\'efinie par (1.1), quand on impose de surcro\^{i}t \`a $f$ d'appartenir \`a $\Ss$, co\"{i}ncide avec celle d\'efinie pour $f$ parcourant $L^1$."
- Evidence: F. Gonçalves, D. Oliveira e Silva, J. P. G. Ramos, "On regularity and mass concentration phenomena for the sign uncertainty principle", arXiv:2003.10765 (2020).
  - They prove A₊(1) = A₊^S(1): [TeX] "Proof of $\mathbb{A}_+(1) = \mathbb{A}_+^{\mathcal{S}}(1)$".
  - Known cases: [TeX] "The identities $\mathbb{A}_-(8)=\mathbb{A}_-^{\mathcal{S}}(8)$, $\mathbb{A}_-(24)=\mathbb{A}_-^{\mathcal{S}}(24)$, and $\mathbb{A}_+(12)=\mathbb{A}_+^{\mathcal{S}}(12)$ are known, simply because the corresponding minimizers in $\mathcal S(\R^d)$ have been explicitly constructed."
  - In general d: A₊^S(d) ≤ (2 − δ_d) A₊(d).
- What remains: [TeX] "the following conjecture  remains open in its full generality" (equality A_s(d) = A_s^S(d)). The authors add: "This is the main reason why our methods do not seem sufficient to establish Conjecture \ref{conj1} for the Schwartz class" for (s,d) ≠ (+,1).
- Searches done: arXiv API `abs:"sign uncertainty"` (13 hits; first listed: 2611.08224, 2609.03736, 2608.23691); arXiv API `abs:"Bourgain, Clozel" AND abs:Kahane` (10 hits; first listed: 2611.08224, 2608.15415, 2505.15994); arXiv id lookups for the 2026 sign-uncertainty papers 2608.15415, 2611.08224 and 2606.02299, none of which treats the Schwartz-class question.
- Most recent source confirming openness: GOSR (arXiv:2003.10765v2, 2020), quoted above. No 2021–2026 paper resolving it was found.
- Attackability: 3. The statement is precise. Plausible partial targets are improving δ_d or proving equality for radial functions in d = 2 or 3 by adapting the d = 1 argument, but the authors note their method does not extend directly.
### P221 Is (d+2)/(2π) the optimal BCK constant for d ≥ 2? (AX1-016) -- STATUS: SOLVED (negative)

- Catalog: Bourgain–Clozel–Kahane, Ann. Inst. Fourier 60 (2010), §3: "Il est donc possible que la valeur (3.4) soit optimale. Pour $d=1$, ce n'est pas le cas, comme on l'a vu au~\S 2." and, for d = 2: "L\`a encore, il est possible que la borne donn\'ee par (3.4) soit optimale." Here (3.4)/(3.10) give A₊(d)² ≤ (d+2)/(2π), i.e. A₊(d) ≤ √((d+2)/(2π)).
- Evidence:
  - H. Cohn, F. Gonçalves, "An optimal uncertainty principle in twelve dimensions via modular forms", Invent. Math. 217 (2019), arXiv:1712.04438.
    - They prove A₊(12) = √2 < √(14/(2π)) ≈ 1.4927.
    - Table 6.1 lists upper bounds for A₊(d), 1 ≤ d ≤ 32, all below √((d+2)/(2π)). Examples: d = 2: 0.756207 vs 0.79788; d = 3: 0.887864 vs 0.89206; d = 32: 2.099965 vs 2.32621.
    - These bounds are rigorous: [TeX] "we have used exact rational arithmetic to prove all the numerical upper bounds for $\bA_s(d)$ we report in this paper. ... Thus, they are genuine theorems".
  - S. Lee, "Positive quasimodular forms and the sign uncertainty principle", arXiv:2608.15415 (Aug 2026): [abs] "For every positive integer $d$ divisible by $4$, we prove the following new upper bound for the Bourgain-Clozel-Kahane sign uncertainty constant: \[ \mathrm{A}_+(d) \le \sqrt{2 \left\lfloor \frac{d}{16} \right\rfloor + 2}. \] It recovers the optimal bound $\mathrm{A}_+(12) \le \sqrt{2}$ in dimension $12$ and improves the previously best known bound $\sqrt{(d+2)/(2π)}$ for all $d \ge 52$ divisible by $4$."
- What remains: (3.4) is not optimal for every d ≤ 32 (including the d = 2 case BCK singled out) and for every d ≥ 52 divisible by 4. No rigorous certificate was located for the remaining dimensions; the Cohn–Gonçalves numerical optimization ran up to d = 128. The exact value of A₊(d) is known only for d = 12. The asymptotic constant lim A₊(d)/√d is open (Cohn–Gonçalves Conjecture). R. Edwin, arXiv:2505.15994 (Proc. AMS 154 (2026)): [abs] "we present an improvement on the lower bound for the sign uncertainty principle of Bourgain, Clozel and Kahane in high dimensions."
- Searches done: arXiv API `abs:"sign uncertainty" AND abs:"dimension 12"` (1 hits; first listed: 2608.15415); arXiv API `abs:"sign uncertainty" AND abs:"optimal" AND abs:constant` (1 hits; first listed: 2608.15415); arXiv id lookups for 2608.15415, 2611.08224 and 2606.02299; local reading of the Cohn–Gonçalves TeX.
- Attackability: n/a for the question as posed. A related open target is the asymptotics of A₊(d)/√d, attackability 2.

### P226 Furstenberg's ×2 ×3 measure conjecture (context only) (ZD-008) -- STATUS: STILL OPEN

- Catalog: Bourgain–Lindenstrauss–Michel–Venkatesh, ETDS 29 (2009), §1.1: "Furstenberg raised the question of what are the t_a, t_b invariant measures on R/Z, conjecturing that the only nonatomic such measure(1) is the Lebesgue measure λ."
- Evidence: the positive-entropy case is due to Rudolph and Johnson. The zero-entropy case is open.
- Searches done: famous problem; arXiv id lookup for 2610.04745.
- Most recent source confirming openness: P. Burton, K. Juschenko, "Entropic rates from eigenfunction structure for ×2×3", arXiv:2610.04745 (Oct 2026): [abs] "Here we read that bound in the other direction, as a constraint on eigenfunction behavior in potential counterexamples to Furstenberg's $\times 2 \times 3$ conjecture."
- Attackability: 1. This is a famous problem.

### P242 Bourgain's 2010 suggestion: power Fourier decay of multiplicative convolutions (MEM-028) -- STATUS: SOLVED

- Catalog: as quoted by T. Orponen, N. de Saxcé, P. Shmerkin, arXiv:2309.03068: "Then, the multiplicative convolution of the measures $μ_{1},\ldots,μ_{n}$ has power Fourier decay … This verifies a suggestion of Bourgain from 2010."
- Evidence: Orponen–de Saxcé–Shmerkin, "On the Fourier decay of multiplicative convolutions", arXiv:2309.03068 (2023; v2 2024). The abstract contains the sentence quoted above.
- Searches done: arXiv API `abs:"multiplicative convolution" AND abs:"Fourier decay"` (2 hits; first listed: 2611.20639, 2309.03068); arXiv API `abs:"power Fourier decay" AND abs:Bourgain` (2 hits; first listed: 2505.15468, 2309.03068).
- Attackability: n/a.

### P254 Bochner–Riesz conjecture (AX1-035, ZB-036 part) -- STATUS: SOLVED (claimed; unrefereed)

- Catalog: Bourgain–Guth, GAFA 21 (2011), §1: "In view of (1.12), the condition $$ \delta>\max \Big(0, \Big|\frac 12 -\frac 1p\Big| n -\frac 12\Big)\tag 1.14 $$ is clearly necessary. It is conjectured that (1.14) also suffices for (1.13) to hold and  this was proven for $n=2$ in [C-S] and, independently, in [Hor]."
- Evidence:
  - Claimed in the October 25, 2026 manuscript (see P091), Introduction: [pdf] "Bochner–Riesz means ... uniformly bounded on Lp for 1 ≤ p ≤ ∞ and every α > max{0, n|1/p−1/2|−1/2}, as conjectured." This is Theorem 10.1 there; it also covers the maximal operator for p ≥ 2, α > s₊(p).
  - Refereed record before that: S. Wu, arXiv:2008.13043, [abs] "We improve the Bochner-Riesz conjecture in $\mathbb{R}^3$ to $\max\{p,p/(p-1)\}\geq3.25$". Higher dimensions: Guo–Wang–Zhang, arXiv:2210.05851, among others.
- What remains: verification of the manuscript.
- Searches done: famous problem; arXiv id lookups for 2008.13043 and 2210.05851; local manuscript.
- Attackability: n/a (claimed).

### P255 Expected extensions: Bochner–Riesz in 3D for max(p,p′) ≥ 3 3/10; improving 3 3/10; higher-dimensional analogue (AX1-036) -- STATUS: SOLVED (superseded)

- Catalog: Bourgain–Guth, GAFA 21 (2011): "Thus in principle, one could expect the proof of Theorem 2 to carry over and lead to the validity of the Bochner-Riesz conjecture for $\max (p, p')\geq 3 \frac 3{10}$, if $n=3$. ... In fact, it is well-possible that the exponent $3\frac 3{10}$ from Theorem 2 may be improved further, by reorganizing and refining the method."
- Evidence: all three expectations have been realized and surpassed.
  - Bochner–Riesz in R³ for max(p,p′) ≥ 3.25 (S. Wu, arXiv:2008.13043).
  - The R³ restriction exponent was improved from 3.3 to 3.25 (Guth, JAMS 2016), then 3.25 − δ (H. Wang), then p > 22/7 (H. Wang, S. Wu, arXiv:2411.08871: [abs] "we use this planar result to prove a restriction estimate for $p>22/7$ in three dimensions").
  - Higher-dimensional improvements over Bourgain–Guth's Theorem 1 by polynomial partitioning: Guth (Acta 2018), Hickman–Rogers, Hickman–Zahl, Guo–Wang–Zhang.
  - The full conjectures are claimed by the October 2026 manuscript (P100, P254).
- Searches done: arXiv API `abs:"Bochner-Riesz" AND abs:"three dimensions"` (0 hits); arXiv API `abs:"Bochner-Riesz" AND abs:"polynomial partitioning"` (0 hits); arXiv id lookups for 2008.13043 and 2411.08871.
- Attackability: n/a.

### P278 Do all mildly mixing rank-one transformations have minimal self-joinings? (AX1-060) -- STATUS: SOLVED (negative)

- Catalog: Bourgain–Sarnak–Ziegler, "Disjointness of Moebius from horocycle flows" (2013), §5: "While it seems presently unknown whether any mildly mixing rank-one transformation has MSJ, this property was established in certain other cases, such as Chacon's transformation [D-R-S] (which is mildly but not partially mixing)." Mixing rank-one maps have MSJ (King), so the open question is whether every mildly mixing one does.
- Evidence: J. Chaika, D. Robertson, "A rank one mild mixing system without minimal self joinings", arXiv:2411.08180 (2024): [abs] "We show that there is a rank 1 transformation that is mildly mixing but does not have minimal self-joinings, answering a question of Thouvenot." Confirmed by V. V. Ryzhikov, arXiv:2607.11852v2 (2026): [TeX] "Mild mixing (no rigid factors) with rank 1 together do not imply minimal self-joinings."
- Searches done: arXiv API `abs:"rank-one" AND abs:"minimal self-joinings" AND abs:"mildly mixing"` (0 hits); arXiv API `abs:"minimal self-joinings" AND abs:"rank one"` (6 hits; first listed: 2609.36397, 1902.03215, 1601.04119).
- Attackability: n/a.

### P300 Points in thin strips: n points in the unit square, O(1) in every 1/n-strip (MEM-001) -- STATUS: STILL OPEN

- Catalog: oral problem, reported by P. Varjú, Notices AMS 68 (2021), p. 957 (secondary; symbols lost in extraction): "Is it possible to find [n] points in the unit square such that the 1/[n]-neighborhood of any line contains no more than [C] of them for some absolute constant [C]?" Formal version: C. Demeter, R. Zhang, arXiv:2403.10678, Question 1.2.
- Evidence:
  - Best upper bound O(log N / log log N), by random choice (A. Carbery, J. LMS 79 (2009)).
  - Demeter–Zhang (2024) show that AD-regular sets must put ≳ log N points in some tube.
  - Spherical analogue: X. Han, arXiv:2209.03403.
  - Semantic Scholar lists 4 citing works of Demeter–Zhang (2209.03403, 2411.08146, 2502.06137, 2506.05624). None addresses Question 1.2 directly; 2506.05624 concerns random weights for Mizohata–Takeuchi estimates.
- Searches done: arXiv API `abs:"thin strips" AND abs:points` (12 hits; first listed: 2205.13737, 2202.12355, 2011.06905); arXiv API `abs:Bourgain AND abs:strips AND abs:"unit square"` (0 hits); arXiv API `abs:occupancy AND abs:tubes` (27 hits, none relevant); Semantic Scholar citations of arXiv:2403.10678.
- Most recent source confirming openness: Demeter–Zhang, arXiv:2403.10678v2 (2024): [abs] "We explore variants of the following open question: Split $[0,1]^2$ into $N^2$ squares with side length $1/N$. Is there a way to select $N$ such squares such that each line intersects only $O(1)$ of them?"
- Attackability: 3. The problem is elementary, precise and numerically testable for small N. Improving Carbery's bound or proving lower bounds for structured classes (algebraic or lattice-like sets) are plausible partial targets. A full answer looks hard.

### P316 Uniform lower bound for the restriction L¹ norm of toral eigenfunctions on curved curves (AX2-018) -- STATUS: STILL OPEN

- Catalog: J. Bourgain, Z. Rudnick, arXiv:1308.4247 (2013), §1.2: "If $\curve$ is smooth with non-zero curvature then \begin{equation} N_{F,\curve} \gg  \lambda \cdot  \left( \frac 1{||F||_2} \int_\curve |F|\right)^5 \end{equation} \end{theorem} We conjecture a uniform lower bound for the restriction $L^1$-norm, which will imply \eqref{conj N}."
- Evidence: L² lower bounds on curved curves are known (Bourgain–Rudnick). The L¹ bound would follow from an ε-free L^p (p > 2) restriction upper bound. The best upper bounds still carry λ^ε losses.
- Searches done: arXiv API `abs:"toral eigenfunctions" AND abs:restriction AND abs:curves` (0 hits); arXiv API `abs:"nodal intersections" AND abs:torus` (9 hits; first listed: 2110.08218, 2004.04990, 1907.09223); Semantic Scholar citations of arXiv:1308.4247 (17 citing works, none claiming the L¹ lower bound).
- Most recent source confirming openness: C. Zhang, Z. Zhu, arXiv:2606.08650 (June 2026), on the related L² restriction upper-bound conjecture: [abs] "In particular, they provide new progress toward a conjecture of Bourgain-Rudnick." There is no direct 2024–2026 statement about the L¹ lower bound.
- Attackability: 2. The statement is precise but tied to ε-removal in lattice-point restriction bounds, which is hard.

### P325 ℓ² decoupling for the sphere and paraboloid for p ≥ 2(n+1)/(n−1) (AX2-030) -- STATUS: SOLVED

- Catalog: Bourgain–Demeter, arXiv:1310.5244, §7: "It seems natural to conjecture that for $p\ge \frac{2(n+1)}{n-1}$ \begin{equation} \label{Snew26} \|\sum_kf_k\|_p\lesssim_\epsilon \delta^{-\frac{n-1}{4}+\frac{n+1}{2p}-\epsilon}(\sum_k\|f_k\|_p^2)^{1/2}, \end{equation}".
- Evidence: J. Bourgain, C. Demeter, "The proof of the $l^2$ Decoupling Conjecture", Ann. of Math. 182 (2015), arXiv:1403.5335.
- Searches done: arXiv API `abs:decoupling AND abs:paraboloid AND abs:Bourgain AND abs:Demeter` (3 hits; first listed: 2402.14756, 2212.01805, 2112.04111); arXiv API `abs:"l^2 decoupling" AND abs:sphere` (1 hits; first listed: 1403.5335).
- Attackability: n/a.

### P338 Main conjectures on oscillatory integral operators (Stein-volume survey) (ZD-022) -- STATUS: PARTIALLY SOLVED

- Catalog: J. Bourgain, "On oscillatory integral operators in higher dimensions", in Advances in Analysis (Princeton, 2014), 47–62. The chapter text was not read; the zbMATH review (secondary) says "The main conjectures (fully solved only in dimension \(n=2\)) and known results are stated, mostly with brief comments only."
- Evidence:
  - The sharp range for positive-definite Hörmander phases is due to Guth–Hickman–Iliopoulou (Acta Math. 2019, arXiv:1710.10349).
  - S. Guo, H. Wang, R. Zhang, arXiv:2210.05851: [abs] "We conjecture that for Hörmander-type oscillatory integral operators satisfying Bourgain's condition, they satisfy the same $L^p$ bounds as in the Fourier Restriction Conjecture."
  - A. Nadjimzadah, arXiv:2511.10918v4 (Aug 2026): [abs] "This suggests that a general to sticky reduction in the spirit of Wang--Zahl needs substantial new ideas".
  - The Euclidean restriction and Bochner–Riesz cases are claimed by the October 2026 manuscript (P100, P254), which does not treat variable-coefficient phases.
- What remains: the Guo–Wang–Zhang conjecture for phases satisfying Bourgain's condition (n ≥ 3), and the curved Kakeya and Nikodym problems.
- Searches done: arXiv API `abs:"Hormander-type" AND abs:"oscillatory integral"` (1 hits; first listed: 1012.3760); arXiv API `abs:"oscillatory integral operators" AND abs:"Bourgain's condition"` (3 hits; first listed: 2511.10918, 2310.20122, 2210.05851).
- Attackability: 2.
### P343 Square function estimate for the paraboloid/sphere in dimensions n ≥ 3 (AX2-042) -- STATUS: SOLVED (claimed; conditional on unrefereed manuscripts; logarithmic loss)

- Catalog: Bourgain–Demeter, arXiv:1403.5335 (Ann. of Math. 182 (2015)), §1: "there is a stronger form of decoupling, sometimes referred to as {\em square function estimate}, which predicts that \begin{equation} ... \|f\|_p\lesssim_\epsilon \delta^{-\epsilon}\|(\sum_{\theta\in \P_\delta}|f_\theta|^2)^{1/2}\|_p, \end{equation} in the slightly smaller range $2\le p\le \frac{2n}{n-1}$. ... This  is also confirmed by the lack of any results for \eqref{...} when $n\ge 3$."
- Evidence: F. Temur, arXiv:2611.07085 (Nov 2026). It deduces the cone square function estimate in R^d at p = 2(d−1)/(d−2) with loss [log(2R)]^{5/p} from statements in the October 25, 2026 local-smoothing manuscript, and then: [abs] "Exact affine sections preserve these logarithmic bounds and give corresponding estimates for spheres, ellipsoids, elliptic paraboloids, and compact patches of two-sheet elliptic hyperboloids in $\R^{d-1}$." With n = d − 1 this is the endpoint p = 2n/(n−1), and interpolation with p = 2 covers the whole range. See also P094.
- What remains: verification of the manuscript inputs and of Temur's deduction.
- Searches done: arXiv API `abs:"square function" AND abs:paraboloid AND abs:"higher dimensions"` (0 hits); arXiv API `abs:"square function estimate" AND abs:sphere AND abs:conditional` (1 hits; first listed: 2402.15785); arXiv id lookups for 2611.07085 and 2610.12681.
- Attackability: n/a (claimed).

### P344 Removing the δ^{−ε} loss in subcritical ℓ² decoupling (AX2-043) -- STATUS: STILL OPEN

- Catalog: Bourgain–Demeter, arXiv:1403.5335, §1: "It is reasonable to hope that in the subcritical regime ... one may be able to replace  $\delta^{-\epsilon}$  by a constant $C_{p,n}$ independent of $\delta$. This is indeed known  when $n=2$ and $p\le 4$, but seems to be in general an extremely difficult question. To the authors' knowledge, no other examples of $2<p<\frac{2(n+1)}{n-1}$ are known for when this holds."
- Evidence: the best results replace δ^{−ε} by powers of log(1/δ), not by constants.
  - L. Guth, D. Maldague, H. Wang, arXiv:2009.07953: [abs] "We prove an $(l^2, l^6)$ decoupling inequality for the parabola with constant $(\log R)^c$."
  - B. Johnsrude, arXiv:2305.00125v2 (2025), for small caps.
  - Temur's conditional square function estimates (P343) would give log-power losses for 2 ≤ p ≤ 2n/(n−1) in all n.
- Searches done: arXiv API `abs:decoupling AND abs:subcritical AND abs:"epsilon loss"` (0 hits); arXiv API `abs:decoupling AND abs:"without epsilon loss"` (0 hits); arXiv API `abs:decoupling AND abs:"logarithmic" AND abs:"constant" AND abs:paraboloid` (0 hits); arXiv id lookups for 2009.07953 and 2305.00125.
- Most recent source confirming openness: no explicit 2024–2026 statement found. The most recent related results (Johnsrude 2025; Temur 2026) still carry logarithmic losses.
- Attackability: 2. In Bourgain–Demeter's words it "seems to be in general an extremely difficult question".

### P345 Additive energy of finite subsets of S² (and P^{n−1}, S^{n−1}) (AX2-044, MEM-014, LD-008 part) -- STATUS: PARTIALLY SOLVED (S² case claimed)

- Catalog: Bourgain–Demeter, arXiv:1403.5335, §2.4: "We thus ask \begin{question} Is it true that $\E_2(\Lambda)\lesssim_\epsilon|\Lambda|^{2+\epsilon}$ for each finite $\Lambda\subset S^2$? \end{question} One can ask the same question for $P^{n-1}$ and $S^{n-1}$ when $n\ge 4$. The right conjecture seems to be \begin{equation} \label{EEE4} \E_2(\Lambda)\lesssim_\epsilon|\Lambda|^{\frac{3n-5}{n-1}+\epsilon}. \end{equation}"
- Evidence:
  - Y. Jing, S. Wu, arXiv:2608.14467v2 (Aug 2026, unrefereed): [abs] "We prove that, for any finite $X\subset Z(F)$ that does not concentrate on affine lines, \[ E(X)=\#\{(a,b,c,d)\in X^4: a+b=c+d\}\ll_{\text{deg} F,\,ε}(\# X)^{2+ε}. \] In particular, this answers a question of Bourgain and Demeter concerning finite subsets of the unit sphere."
  - For P³, Bourgain–Demeter note the bound follows from Apfelbaum–Sharir.
  - For lattice points on spheres in Z⁴: A. Mudgal, arXiv:2105.06925: [abs] "we show that there are at most $O_ε(m^ε|A|^{2 + 1/3 - 1/1392})$ solutions ... This improves upon a result of Bourgain and Demeter, and makes progress towards one of their conjectures."
- What remains:
  - (EEE4) for arbitrary finite subsets of S³ (exponent 7/3) and for P^{n−1}, S^{n−1}, n ≥ 5.
  - The "softer proof" question in the same paragraph.
- Searches done: arXiv API `abs:"additive energy" AND abs:sphere` (11 hits; first listed: 2603.10927, 2601.07105, 2510.26364); arXiv API `abs:"additive energy" AND abs:paraboloid AND abs:"lattice points"` (1 hits; first listed: 2105.06925); arXiv id lookups for 2608.14467 and 2105.06925.
- Attackability: 3. (EEE4) on S³ for arbitrary point sets is precise. A partial bound below the trivial exponent via incidence theory is a plausible target, but the right-angle structure used on S² is not available.

### P358 Influential coalitions: largest density t with no influential (1/2 − δ)n coalition (AX2-058, E3-prop4, E3-q01) -- STATUS: STILL OPEN

- Copied from `catalog/status_early.md`, entries E3-prop4 and E3-q01 (both STILL OPEN, attackability 2). Key citation: Bourgain–Kahn–Kalai, "Influential Coalitions for Boolean Functions I: Constructions", Theory of Computing 20 (2024), art. 4, Question 2.1 and §1.
- Catalog: [TeX] "\begin{question}\label{prop4} For fixed $\alpha,\delta >0$, what is the largest $t\in (0,1/2)$ for which one can find Boolean functions $f$ with $\mathbb E f=t$ and $I^+_S(f)<\ga$ for every $S\sub [n]$ of size $(1/2-\gd)n$? \end{question}"
- Searches done: see status_early.md.
- Most recent source confirming openness: the 2024 journal version (status_early.md).
- Searches re-run in this batch: arXiv API `abs:"influential coalitions"` (0 hits); arXiv API `abs:"coalitions" AND abs:influence AND abs:Boolean` (7 hits; first listed: 2609.16401, 2406.19467, 2404.00084).
- Attackability: 2 (from status_early.md).

### P365 Mixing time of random walks on large compact groups ("continuous Babai–Seress") (AX3-002) -- STATUS: UNCLEAR

- Catalog: J. Bourgain, arXiv:1501.01597 (2015), §1: "Basically, one could expect a more general phenomenon (though some additional assumptions are clearly needed). In some sense, it would give a continuous version of the conjecture of Babai and Seress \cite{B-S} predicting poly-logarithmic diameter for the family of non-Abelian finite simple groups (independently of the choice of generators)."
- Evidence: the statement is not precise; the author says "additional assumptions are clearly needed". The paper itself treats the specific walk (1.3). The finite-group Babai conjecture remains open; the best general bounds are due to Helfgott–Seress for symmetric groups.
- Searches done: arXiv API `abs:"random walks" AND abs:"compact Lie groups" AND abs:mixing` (1 hits; first listed: 2110.00295); arXiv API `abs:"spectral gap" AND abs:"compact groups" AND abs:"random walk" AND abs:diameter` (0 hits).
- Why UNCLEAR: there is no precise conjecture to verify.
- Attackability: n/a.

### P367 Bourgain–Lewko: a (1−ε)-proportional Sidon subsystem (AX3-005, E2-proportion) -- STATUS: STILL OPEN

- Copied from `catalog/status_early.md`, entry E2-proportion (STILL OPEN, attackability 2). Key citation: Bourgain–Lewko, Ann. Inst. Fourier 67 (2017), Problem 10.1.
- Catalog: [TeX] "Does there exists a constant $\gamma := \gamma(M,C,\epsilon)$ such that for any OS of size $n$, uniformly bounded by $M$, and satisfying the $\psi_2(C)$ condition, there exists a subset $A \subseteq [n]$ with $|A| \geq (1-\epsilon) n$ such that $$|| \sum_{j \in A} a_j \phi_j ||_{L^{\infty}} \geq \gamma \sum_{j \in A}|a_j|?$$"
- Searches done and most recent source: see status_early.md.
- Searches re-run in this batch: arXiv API `abs:Sidon AND abs:"orthonormal systems" AND abs:proportional` (1 hits; first listed: 1504.05290); arXiv API `abs:"Kaczmarz" AND abs:Sidon` (1 hits; first listed: 1504.05290).
- Attackability: 2.

### P368 Tensor powers of ψ₂ / Rademacher–Sidon systems (AX3-006, LD-011, E2-2f) -- STATUS: PARTIALLY SOLVED
- Update of 22 December 2026: now listed as SOLVED (part claimed) (see the Solution column of README.md). the two-fold
  tensor of a uniformly bounded ψ₂ orthonormal system is Sidon: G. Pisier, Math. Res. Lett. 24 (2017), 893–932,
  Theorem 1.1. For Rademacher–Sidon systems (the note added in the source) the four-fold tensor is Sidon by the same
  paper; the three-fold tensor is Sidon and the two-fold tensor need not be, by L. Eriksson, AIRR working paper
  ARR-2026-7PS6KN0T34826TC6, 15 December 2026 (claimed, unrefereed), with a second proof by this project (see P372).

- Copied from `catalog/status_early.md`:
  - E2-2f is SOLVED: G. Pisier, Math. Res. Lett. 24 (2017) 893–932, arXiv:1602.02430, Thm 1.1 (the two-fold tensor of a ψ₂ orthonormal system is Sidon).
  - E2-NoteRS (does Rademacher–Sidon imply that the two- or three-fold tensor is Sidon?) is STILL OPEN, attackability 2. Pisier, JFAA 2019: "we cannot decide this for k = 2 or k = 3".
- Catalog: [TeX] "Is the two, three, or four-fold tensor of a uniformly bounded $\psi_2(C)$ orthonormal system Sidon?" [...] "This raises the problem of deciding if Rademacher-Sidonicty implies that the three or two-fold tensor is Sidon."
- Searches re-run in this batch: arXiv API `abs:"tensor" AND abs:Sidon AND abs:"orthonormal"` (2 hits; first listed: 1602.02430, 1504.05290); arXiv API `abs:"Rademacher-Sidon"` (1 hits; first listed: 1504.05290).
- Attackability: 2.

### P370 Is a uniformly bounded ψ₂ orthonormal system a finite union of Sidon systems? (AX3-008, E2-Decomp) -- STATUS: STILL OPEN
- Update of 22 December 2026: now listed as SOLVED (claimed) (see the Solution column of README.md). Solved (claimed),
  negative answer: L. Eriksson, AIRR working paper ARR-2026-2BW50K12FP9PRBJT, version 1, 15 December 2026 (unrefereed,
  AI-developed), Theorem 1, constructs a real orthonormal system bounded by √2 and ψ₂ with constant at most 4/√3 that
  is not a finite union of Sidon systems. This project audited the proof (our audit) and proved the statement a second
  time from the statement alone (blind reconstruction). The Lean files of the author cover only a finite combinatorial
  core, not the theorem.

- Copied from `catalog/status_early.md`, entry E2-Decomp (STILL OPEN, attackability 3). Key citation: Pisier, J. Fourier Anal. Appl. 25 (2019) 995–1007 ("Problem" paragraph).
- Catalog: [TeX] "Is a uniformly bounded $\psi_2(C)$ OS a finite union of Sidon systems?"
- What remains: the whole problem. For characters, the analogue (Sidon sets are finite unions of quasi-independent sets) is still open over ℤ; Lewko (2026) proves it only for bounded-torsion groups (see P023).
- Searches re-run in this batch: arXiv API `abs:"psi_2" AND abs:Sidon` (0 hits); arXiv API `abs:"subgaussian" AND abs:"orthonormal system" AND abs:Sidon` (2 hits; first listed: 1607.01053, 1602.02430).
- Most recent source confirming openness: G. Pisier, "A note on Sidon sets in bounded orthonormal systems", J. Fourier Anal. Appl. 25 (2019) 995–1007, arXiv:1704.02969 [pdf, quoted in status_early.md]: "They ask whether any such system is actually the union of k(β, C) Sidon sequences with Sidon constant at most f (β, C). [...] we believe that a more involved one with values in {−1, 0, 1} as in (4) but with a more subtle choice of the predictable sets An−1 , should yield a counterexample." No 2019–2026 resolution was found.
- Attackability: 3 (as in status_early.md). Pisier names a concrete route to a negative answer: martingale-difference systems with values in {−1, 0, 1} and well-chosen predictable sets. Building such a system and checking that it is not a bounded union of Sidon systems is finite and checkable.

### P380 Uniformly bounded orthonormal bases of homogeneous polynomials on B_d (Rudin's problem, d ≥ 4) (AX3-017, MEM-029, E1a) -- STATUS: SOLVED (claimed; two independent unrefereed preprints)

- Copied from `catalog/status_early.md`, entry E1a (SOLVED):
  - F. Gonçalves, J. P. Ferreira, M. Radziwiłł, arXiv:2610.14160 (Oct 2026).
  - P. Wang, F. Zhang, Z. Zhu, arXiv:2610.29946 (Oct 2026): [abs] "For $d=2$ and $d=3$ the answer is due to Bourgain, but the general-dimensional case has remained open. This paper gives an affirmative answer to Rudin's problem in every fixed dimension."
- Searches re-run in this batch: arXiv API `abs:"uniformly bounded orthonormal basis" AND abs:"homogeneous polynomials"` (1 hits; first listed: 2610.29946); arXiv API `abs:Rudin AND abs:"orthonormal basis" AND abs:"unit ball"` (1 hits; first listed: 2610.29946).
- Attackability: n/a.

### P385 Erdős–Szekeres products: improve the lower bound f(n) ≥ √(2n) (AX3-021) -- STATUS: PARTIALLY SOLVED

- Catalog: M.-C. Chang, J. Bourgain, arXiv:1509.08411, §1: "It was proven in \cite{E-S} that $$ f(n) \geq \sqrt{2n}.\eqno{(1.3)} $$ This lower bound remains presently still unimproved."
- Evidence: Q. Tang, "An improved lower bound for Erdős--Szekeres products", arXiv:2509.14182, Proc. Amer. Math. Soc. 154 (2026) 3381–3388: [abs] "In this paper, we obtain the new bound $$ f(n) \ge 2\sqrt{n}. $$This gives the first improvement of the classical lower bound for the Erdős--Szekeres problem in the general case since 1959."
- What remains: whether f(n)/√n → ∞, and the true growth rate. Upper bounds such as Belov–Konyagin's log f(n) = O((log n)⁴) are far from the lower bound.
- Searches done: arXiv API `abs:"Erdos-Szekeres" AND abs:products` (0 hits); arXiv API `abs:"Erdos" AND abs:"Szekeres" AND abs:"maximum modulus"` (0 hits); arXiv API `ti:"Erdos" AND ti:"Szekeres" AND abs:product` (0 hits); `abs:"Erdos-Szekeres" AND abs:"unit circle" AND abs:product` (0 hits); arXiv id lookup for 2509.14182.
- Most recent source confirming openness: Tang (2026), quoted above. A constant-factor improvement leaves the growth question open.
- Attackability: 3. The problem is precise and numerically testable for small n. Improving the constant 2 is plausible; √n·ω(n) is harder. The problem is widely watched.
### P404 Dimension-free r-variational bounds for general convex bodies outside 3/2 < p < 4 (AX3-049) -- STATUS: STILL OPEN

- Catalog: Bourgain–Mirek–Stein–Wróbel, GAFA 28 (2018), §1: "A question which we are unable to answer is what happens not only when $p\in(1, 3/2]$, but also for $p\in[4, \infty)$ in the case of general symmetric convex bodies." [...] "the conjecture which asserts that for all $p\in(1, \infty)$ and $r\in(2, \infty)$ and for every general symmetric convex body $G\subset\RR^d$ the left-hand side of \eqref{eq:107} can be controlled by a constant independent of the dimension".
- Evidence:
  - The jump endpoint r = 2 is due to Mirek–Stein–Zorin-Kranich (Anal. PDE 13 (2020), arXiv:1808.09048), still only for 3/2 < p < 4.
  - For p ≤ 3/2 even the maximal function for general bodies is open: [TeX, arXiv:1812.00153] "new methods will need to be invented to understand the growth of $C_p(d, G)$, as $d\to\infty$, in inequality \eqref{eq:109} for general symmetric convex bodies $G\subset\RR^d$  when $p\in(1, 3/2]$."
  - Related 2026 discrete result: R. Łyżwa, arXiv:2605.18713, [abs] "the $\ell^2 \to \ell^2$ norm of the $r$-variation seminorm of spherical means on the hypercube admits no dimension-free bounds for any $r \in [1, \infty)$ when the variation is taken over all possible radii".
- Searches done: arXiv API `abs:"dimension-free" AND abs:variational AND abs:"convex bodies"` (2 hits; first listed: 1804.07679, 1708.04639); arXiv API `abs:"r-variational" AND abs:"dimension-free"` (5 hits; first listed: 2605.18713, 2503.11259, 1808.09048).
- Most recent source confirming openness: no 2024–2026 claim found. The latest explicit statement located is BMSW, arXiv:1812.00153 (quoted above), and the September 2026 cube paper (P409) treats only cubes.
- Attackability: 2. The p ≥ 4 range lacks an endpoint estimate, and the p ≤ 3/2 range contains the famous open maximal problem.

### P405 Dimension-free bounds in the discrete setting (G_t ∩ Z^d) (AX3-050) -- STATUS: SOLVED (answered: negative for general bodies, positive for cubes and balls)

- Catalog: BMSW, GAFA 28 (2018), §1: "However, nothing is known in the discrete setup, even the dimension free estimates for the maximal functions $\mathcal M_{\star}^Gf(x)=\sup_{t>0}|\mathcal M_t^Gf(x)|$ are unknown."
- Evidence:
  - Negative for general bodies: BMSW, arXiv:1804.07679 (Amer. J. Math. 141 (2019)): [abs] "We will also construct an example of a symmetric convex body in $\mathbb Z^d$ for which maximal dimension-free bounds fail on $\ell^p(\mathbb Z^d)$ for all $p\in(1, \infty)$."
  - Cubes: p > 3/2 (BMSW 2019), and all p > 1 claimed by M. Mirek, T. Z. Szarek, B. Wróbel, arXiv:2609.24030 (Sept 2026).
  - Euclidean balls, all 1 < p ≤ ∞, three independent September 2026 preprints:
    - S.-C. Mao, arXiv:2609.10083: [abs] "In particular, this resolves a question of E.M. Stein from the mid 1990s."
    - K. Jin, Q. Su, arXiv:2609.08433.
    - M. Hormozi, J. Niksiński, B. Wróbel, arXiv:2609.10763.
  - Earlier: J. Niksiński, B. Wróbel, arXiv:2503.16952 (small radii, p ≥ 2).
  - Cross-polytopes (partial): D. Kosz, J. Niksiński, B. Wróbel, arXiv:2604.15844 (radii R > C d^{3/2}, and ℓ² for small radii).
- What remains: which bodies admit discrete dimension-free bounds (for example ℓ^q balls at all scales, and cross-polytopes at intermediate radii).
- Searches done: arXiv API `abs:"dimension-free" AND abs:discrete AND abs:maximal AND abs:"Z^d"` (10 hits; first listed: 2609.24030, 2609.10763, 2609.08433); arXiv API `abs:"discrete" AND abs:"Hardy-Littlewood" AND abs:"dimension-free" AND abs:balls` (6 hits; first listed: 2609.10763, 2508.05392, 2503.16952).
- Attackability: n/a for the question as stated. A residual target is cross-polytopes at intermediate radii, attackability 2.

### P409 Discrete cubes: extend the dimension-free maximal bound to p ∈ (1, 3/2] (AX3-054, LD-010) -- STATUS: SOLVED (claimed; unrefereed)

- Catalog: BMSW, Amer. J. Math. 141 (2019), §1: "Is it possible to extend the range of $p$'s in Theorem \ref{thm:1} to $p\in(1,3/2]$? ... However, how to do this for $p\in(1,3/2]$ in the discrete case is not obvious."
- Evidence: M. Mirek, T. Z. Szarek, B. Wróbel, "Dimension-free estimates for discrete maximal functions over cubes in $\mathbb Z^d$", arXiv:2609.24030 (Sept 2026): [abs] "we establish dimension-free $\ell^p(\mathbb Z^d)$ bounds, for all $p\in(1,\infty]$, for the discrete Hardy--Littlewood maximal functions associated with cubes in $\mathbb Z^d$, answering a question that had been open for a while."
- Searches done: arXiv API `abs:"discrete cubes" AND abs:"dimension-free"` (2 hits; first listed: 2609.32666, 2003.06345); arXiv API `abs:cubes AND abs:"Z^d" AND abs:"dimension-free" AND abs:maximal` (3 hits; first listed: 2609.24030, 2010.07379, 1804.07679).
- Attackability: n/a.

### P410 Discrete cubes: r-variational bounds for p ∈ (1, 3/2] or p ∈ [4, ∞) (AX3-055) -- STATUS: STILL OPEN

- Catalog: BMSW, Amer. J. Math. 141 (2019), §1: "A similar question concerns the estimates of $r$-variations for the operators $\mathcal M_t^Q$. We would like to know whether inequality \eqref{eq:119} can be extended to $p\in(1,3/2]$ or $p\in[4, \infty)$."
- Evidence:
  - The jump endpoint for discrete cubes is due to Mirek–Stein–Zorin-Kranich (arXiv:1808.09048, Thm 1.18), only for 3/2 < p < 4.
  - The September 2026 Mirek–Szarek–Wróbel note (P409) proves the maximal bound for all p via [abs] "dimension-free bounds for the $\ell^p(\mathbb Z^d)$ norms of the differences of the corresponding averages". It does not claim r-variational bounds; a grep of its TeX finds no variational statement.
- Searches done: arXiv API `abs:"dimension-free" AND abs:"variational" AND abs:cubes` (3 hits; first listed: 2609.12238, 2301.13354, 1804.07679); arXiv API `abs:"jump inequalities" AND abs:"dimension-free"` (1 hits; first listed: 1808.09048); local grep of the arXiv:2609.24030 source.
- Most recent source confirming openness: the 2026 note settles only the maximal function, so the variational question remains as stated in BMSW (2019).
- Attackability: 3. The question is precise, and a fresh technique (bounds on differences of averages, fractional integration and complex interpolation) appeared in September 2026. Testing whether it gives r-variation for p ∈ (1, 3/2] is a concrete 30 h project with a checkable outcome.

### P418 Dimension-free weak type (1,1) for the Euclidean-ball maximal function (AX3-064) -- STATUS: STILL OPEN (partial progress claimed)

- Catalog: BMSW, arXiv:1812.00153, §3: "The case of the cube is the only one where we have a definitive answer on the size of $C_1(d,G)$ in \eqref{eq:weak11}. Remarkably even in the case of the Euclidean ball $B^2$ it is unknown whether the weak type $(1,1)$ constant is dimension-free."
- Evidence: previously C₁(d,B²) ≤ Cd (Stein–Strömberg). D. Spector, C. B. Stockdale, "The weak-type (1,1) bound for the Hardy--Littlewood maximal function is $O(\sqrt{n} \log n)$", arXiv:2609.05377v2 (Sept 2026, revised Nov 2026): [abs] "We prove a weak-type $(1,1)$ estimate for the centered Hardy--Littlewood maximal function with respect to Euclidean balls with dimensional dependence $O(\sqrt{n} \log n)$. This improves the order of growth in the classical $O(n)$ estimate of Stein and Strömberg."
- What remains: dimension-freeness itself, or any lower bound tending to infinity (as Aldaz proved for cubes).
- Searches done: arXiv API `abs:"weak type (1,1)" AND abs:"Euclidean ball" AND abs:dimension` (1 hits; first listed: 1811.10478); arXiv API `abs:"weak type" AND abs:"dimension-free" AND abs:"maximal function" AND abs:ball` (1 hits; first listed: 2010.07379); arXiv id lookup for 2609.05377.
- Most recent source confirming openness: Spector–Stockdale (Nov 2026 revision). Its O(√n log n) bound is not dimension-free.
- Attackability: 3. The question is precise. The new route (a pointwise bound by the heat maximal operator with √n loss, and a weak-type O(log n) bound for the heat maximal operator) has an identifiable bottleneck, the √n loss. Improving the exponent 1/2 is checkable, though a full answer is a famous problem.

### P421 Small-scale case: can the Krawtchouk-type bound (eq:123) give ℓ^p, p < 2? (AX3-067) -- STATUS: SOLVED (superseded; claimed in three independent unrefereed 2026 preprints)

- Catalog: BMSW, "On discrete Hardy-Littlewood maximal functions over the balls in Z^d: dimension-free estimates", arXiv:1812.00154, §2: "However, it is not clear at this moment whether \eqref{eq:123} can be used to give an extension of \eqref{eq:90} for some $p\in(1, 2)$ in the small-scale case."
- Evidence: the target estimate (dimension-free ℓ^p bounds for the discrete ball maximal function at small scales, p < 2) now follows from the September 2026 full-range results of Mao (arXiv:2609.10083), Jin–Su (arXiv:2609.08433) and Hormozi–Niksiński–Wróbel (arXiv:2609.10763); see P405. Jin–Su: [abs] "For $1<p<2$, we combine higher-order residual estimates with dimension-uniform $\ell^1$ bounds for the residuals and levelwise interpolation to obtain the full range."
- What remains: only the method-specific question of whether the Krawtchouk bound itself suffices, which is moot.
- Searches done: arXiv API `abs:"discrete balls" AND abs:"dimension-free"` (0 hits); arXiv API `abs:"Krawtchouk" AND abs:maximal` (2 hits; first listed: 2608.12909, 1709.07825).
- Attackability: n/a.

### P424 Bourgain–Demeter–Kemp Conjecture 9: ℓ⁴ decoupling for arbitrary real-analytic surfaces in R³ (AX3-068, MEM-026, LD-009) -- STATUS: SOLVED

- Catalog: Bourgain–Demeter–Kemp, arXiv:1908.07053, Conjecture 9: "If $S$ is the graph of a nonconstant real analytic function $g:[-1,1]^2\to\R$ then for each $0<\delta\le 1$ there is a partition $\Pc_\delta(S)$ of $\Nc_\delta(S)$ into essentially flat boxes ... $$ \|f\|_{L^4(\R^3)}\lesssim_{\epsilon}\delta^{-\epsilon}|\Pc_{\delta}(S)|^{\frac14}(\sum_{\tau\in\Pc_\delta(S)}\|f_\tau\|^4_{L^4(\R^3)})^{1/4},$$".
- Evidence: J. Li, T. Yang, "Decoupling for smooth surfaces in $\mathbb{R}^3$", Amer. J. Math. 147 (2025) 1213–1249, arXiv:2110.08441: [abs] "As a consequence, we prove a decoupling inequality for (a compact piece of) every smooth surface in $\mathbb{R}^3$, which in particular solves a conjecture of Bourgain, Demeter and Kemp."
- Searches done: arXiv API `abs:decoupling AND abs:"real analytic" AND abs:surfaces` (3 hits; first listed: 2608.04938, 1908.07053, gr-qc/0003055); arXiv API `abs:decoupling AND abs:"surfaces of revolution"` (2 hits; first listed: 2504.17100, 1908.07053); arXiv API `au:Yang_Tongou AND abs:decoupling` (8 hits, including 2110.08441, 2507.02134 for R⁴, and 2504.17100).
- Attackability: n/a.

### P425 Decoupling the cone in R³ into square-like caps for 2 ≤ p ≤ 4 (AX3-069) -- STATUS: SOLVED

- Catalog: Bourgain–Demeter–Kemp, arXiv:1908.07053, "Further comments": "one of the most interesting open  questions about surfaces in $\R^3$ is whether the cone can be decoupled into square-like caps. We conjecture the following. ... for $2\le p\le 4$ we have $$ \|f\|_{L^p(\R^3)}\lesssim_{\epsilon}(\delta^{-1})^{\frac12-\frac1p+\epsilon}(\sum_{\tau\in\Pc_\delta(\Cc^2)}\|f_\tau\|^p_{L^p(\R^3)})^{1/p}. $$ ... The only range where this is known to hold is $2\le p\le 3$".
- Evidence: L. Guth, D. Maldague, "Amplitude dependent wave envelope estimates for the cone in $\mathbb{R}^3$", arXiv:2206.01093 (2022), small cap theorem: [TeX] "Let $\b_1\in[\frac{1}{2},1]$ and $\b_2\in[0,1]$. For $p\ge 2$, \[ \int_{\R^3}|f|^p\le C_\e R^\e(R^{(\b_1+\b_2)(\frac{p}{2}-1)}+R^{(\b_1+\b_2)(p-2)-1}+R^{(\b_1+\b_2-\frac{1}{2})(p-2)})\sum_\g\|f_\g\|_{L^p(\R^3)}^p\]". Square-like caps δ^{1/2}×δ^{1/2}×δ correspond to R = δ^{−1} and β₁ = β₂ = 1/2. For 2 ≤ p ≤ 4 the bound becomes R^{p/2−1+ε}, which is exactly the conjectured (δ^{−1})^{1/2−1/p+ε} after taking p-th roots. (Specialization checked by hand.)
- Searches done: arXiv API `abs:"small cap decoupling" AND abs:cone` (3 hits; first listed: 2305.00125, 2206.01093, 1908.09166); arXiv API `abs:decoupling AND abs:cone AND abs:"square-like"` (1 hits; first listed: 1908.09166); local reading of the Guth–Maldague TeX.
- Attackability: n/a.

### P426 Furstenberg–Bergelson–Leibman conjecture (pointwise convergence of multiple polynomial averages, nilpotent actions) (AX3-070) -- STATUS: STILL OPEN (partial progress); revised 22 December 2026: PARTIALLY SOLVED (part claimed)

- Catalog: Bourgain–Mirek–Stein–Wright, Forum Math. Pi 11 (2023), Conjecture con:3 ("Furstenberg--Bergelson--Leibman conjecture"), with the comment "Conjecture \ref{con:3} is one of the major open problems in pointwise ergodic theory, which seems to be very difficult due to its multilinear nature."
- Evidence:
  - D. Kosz, M. Mirek, S. Peluse, R. Wan, J. Wright, arXiv:2411.09478v4 (rev. Sept 2026): pointwise convergence for commuting T₁,…,T_k and polynomials of distinct degrees; [abs] "This answers a question of Bergelson from 1996 in the affirmative for any polynomials with distinct degrees, and makes progress on the Furstenberg--Bergelson--Leibman conjecture."
  - Z. Guo, R. Xiao, S. Zhang, arXiv:2610.26388 (Oct 2026, unrefereed): [abs] "We prove that, for every fixed $F\in L^p(μ)$ and $G\in L^q(μ)$, the averages $$ \frac1N\sum_{n=1}^N F(S^nx)G(Q^nx) $$ converge almost everywhere as $N\to\infty$." This is the linear bilinear case for two commuting maps.
  - Added 22 December 2026: one function and one parameter. Nilpotent groups of step two: Ionescu–Magyar–Mirek–Szarek, Invent. Math. 231 (2023), 1023–1140, arXiv:2112.03322 (refereed). Every step (claimed, unrefereed): Paik–Shmalo, Zenodo, doi:10.5281/zenodo.25243773 (15 Dec 2026, AI-generated, proof written out), Theorem 1; Ionescu–Magyar–Mirek–Szarek, arXiv:2612.30203 (16 Dec 2026, announcement without proof).
- What remains: the general multilinear polynomial and nilpotent case.
- Searches done: arXiv API `abs:"Furstenberg-Bergelson-Leibman"` (3 hits; first listed: 2411.09478, 2112.03322, 2008.00857); arXiv API `abs:"polynomial ergodic averages" AND abs:"pointwise convergence" AND abs:nilpotent` (0 hits); arXiv id lookups for 2411.09478 and 2610.26388.
- Most recent source confirming openness: KMPWW v4 (Sept 2026), "makes progress on" the conjecture.
- Attackability: 1. This is a major problem.

### P427 Multi-parameter linear polynomial averages: Conjecture con:1, and characterize the good polynomials (AX3-071) -- STATUS: SOLVED (claimed; unrefereed)

- Catalog: BMSW (Forum Math. Pi 2023): "\begin{conjecture} \label{con:1} ... Then for any $f\in L^{\infty}(X)$ the multi-parameter linear polynomial averages ... converge for $\mu$-almost every $x\in X$, as  $\min\{M_1,\ldots, M_k\}\to\infty$. \end{conjecture} Even though we prove Conjecture \ref{con:0} here, it is not clear whether Conjecture \ref{con:1} is true for all polynomials. If it is not true for all polynomials, it would be interesting ... to characterize the class of those polynomials for which Conjecture \ref{con:1} holds."
- Evidence: A. Hejna-Łyżwa, J. Kim, B. Langowski, M. Mirek, H. Son, "Discrete analogues in harmonic analysis: Multi-parameter Radon averages", arXiv:2607.18160v2 (July 2026).
  - [abs] "As a consequence, we completely resolve in the affirmative the multi-parameter Bellow--Furstenberg problem in pointwise ergodic theory."
  - [TeX] "The multi-parameter Bellow--Furstenberg problem is true for all $d, k \in\ZZ_+$."
  - The problem as formulated there (commuting T₁,…,T_d, polynomial mapping Z^k → Z^d, f ∈ L^∞) is exactly Conjecture con:1, so every polynomial is "good" and the characterization question is moot.
- Searches done: arXiv API `abs:"Bellow-Furstenberg" AND abs:"multi-parameter"` (2 hits; first listed: 2607.18160, 2209.07358); arXiv API `abs:"multi-parameter" AND abs:"polynomial" AND abs:"pointwise ergodic"` (0 hits); local reading of the arXiv:2607.18160 TeX.
- Attackability: n/a.

---

## Problems with attackability ≥ 4

- **P024 (worst Hilbert-transform / UMD-type bound in dimension d), attackability 4.** The problem is a precise finite-dimensional extremal question with a wide gap: √d upper bound (John) versus log d lower bound (Lorist–van Neerven 2026; a d^{1/3} sketch is unverified). Candidate extremal spaces (half-graph and approximate-rank constructions, interpolation spaces) can be tested and certified by computation.
- **P083 (sharp log K dependence in Bourgain's multi-frequency lemma), attackability 4.** The question is one-dimensional and L²-based, with exponent gap [1/4, 2]. Lower-bound constructions (random or arithmetic frequency sets with exact L² computations) and sharper entropy or chaining upper bounds are both checkable, and even raising 1/4 to 1/2 would be new.
- **P145 (optimal Katz–Tao / Bourgain sum-difference exponent C_{3b}), attackability 4.** The gap is purely numerical, [≈1.779, 1.82635]. Upper bounds are exact entropy-inequality certificates and lower bounds are explicit distributions, so a new certificate or construction is mechanically verifiable.

Near misses: all 12 problems with attackability 3. Each is precise and has a concrete partial target, but a new result in about 30 h is less likely than for the three above.

| Problem | Question | Why it is a near miss |
|---|---|---|
| P410 | r-variation for discrete cubes, p ∈ (1, 3/2] | A difference-of-averages technique (Mirek–Szarek–Wróbel) appeared in September 2026; whether it reaches p ≤ 3/2 is a checkable test. |
| P418 | dimension-free weak (1,1) for balls | The new O(√n log n) route (Spector–Stockdale, claimed) has one identifiable bottleneck, the √n loss. |
| P020 | sine-sum problem | Fresh unrefereed N^{4/7−o(1)} bound to check and push; exact small-N computations are cheap. |
| P050 | large dilates of simplices | The new planar trilinear-smoothing argument (claimed) is checkable; extending it to tetrahedra in R³ is concrete. |
| P063 | nonlinear Roth on ℝ: which maps α? | Borderline classes (y log y-type, single flat point) fit the existing smoothing-inequality machinery. |
| P370 | ψ₂ systems as finite unions of Sidon systems | Pisier names a concrete martingale-difference route to a counterexample. |
| P028 | converse of Bourgain's sign-sequence theorem | Little explored; candidate counterexamples can be tested on finite sets. |
| P300 | points in thin strips | Elementary and numerically testable for small N; improving Carbery's bound is a partial target. |
| P220 | BCK constant on the Schwartz class | Improving δ_d, or radial equality in d = 2, 3, is precise, but the d = 1 method does not extend directly. |
| P345 | (EEE4) on S³ | Any bound below the trivial exponent is new, but the right-angle structure used on S² is unavailable. |
| P385 | Erdős–Szekeres constant | Numerically testable; improving the constant 2 is plausible, √n·ω(n) harder; widely watched. |
| P159 | √q smooth Littlewood–Paley constant | Possibly already known: check the literature, then try a discrete Chang–Wilson–Wolff good-λ argument. |
