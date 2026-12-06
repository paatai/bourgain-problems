# Memorial articles, surveys, and "question of Bourgain" attributions (MEM catalog)

Worker: literature worker (memorials / surveys / attribution phrases). Compiled 2026-12-05.
Scope: problems that Bourgain posed (in his papers, or orally as reported by colleagues) and that surveys, memorial articles, or later papers describe as open, plus a trace of the common attribution phrases ("question of Bourgain", "problem of Bourgain", "Bourgain's conjecture", "Bourgain asked", "Bourgain's question", "posed by Bourgain", "Bourgain raised") back to the original Bourgain paper.

Method: read the full text of every memorial and survey listed in the source table that could be reached legitimately. Ran 23 attribution phrases through the arXiv API (abstract and title search; script and raw hits in `/agent/work/memorial/arxiv_q/`, which yielded about 100 abstract-level hits, of which about 40 were Bourgain-posed problems). Ran targeted web searches for the latest status of each candidate (to Dec 2026).

Status legend: **OPEN**; **PARTIAL** (some cases done, the main statement open); **SOLVED** (refereed or widely accepted); **CLAIMED** (an unrefereed 2026 preprint claims a solution, to be verified); **EXCLUDED-OWNER** (per PROTOCOL).
Quote rule: text in quotation marks is verbatim from the named source. Where PDF text extraction lost symbols, the lost symbol is shown as `[x]`, with my reconstruction inside the brackets, and this is flagged. "Original not read" means the Bourgain paper itself was paywalled or unavailable, so the quote is secondary.

---

## 1. Sources examined

| # | Source | Year | Link | Accessed? | Bourgain-posed problems it flags |
|---|---|---|---|---|---|
| S1 | P. Sarnak, "An appreciation of Jean Bourgain's work", Bull. AMS 58 (2021) no. 2, 151–153 | 2021 | https://doi.org/10.1090/bull/1732 | yes (full text) | none explicit |
| S2 | T. Tao, "Exploring the toolkit of Jean Bourgain", Bull. AMS 58 (2021) 155–171 | 2021 | https://doi.org/10.1090/bull/1716 | yes (full text) | Erdős similarity (MEM-020), context only |
| S3 | C. E. Kenig, "On the work of Jean Bourgain in nonlinear dispersive equations", Bull. AMS 58 (2021) 173–189 | 2021 | https://doi.org/10.1090/bull/1718 (also par.nsf.gov/servlets/purl/10308498) | yes | MEM-004 (and context for MEM-005, MEM-006) |
| S4 | C. Demeter, "Bourgain's work in Fourier restriction", Bull. AMS 58 (2021) 191–204 | 2021 | https://doi.org/10.1090/bull/1717 | yes (LaTeX viewer text) | MEM-007, MEM-008, MEM-009, MEM-010 |
| S5 | K. Ball, "The legacy of Jean Bourgain in geometric functional analysis", Bull. AMS 58 (2021) 205–223 | 2021 | https://doi.org/10.1090/bull/1719 ; author copy warwick.ac.uk/fac/sci/maths/people/staff/keith_ball/bourgain_legacy.pdf | yes | MEM-017 |
| S6 | A. Wigderson, Y. Wigderson, "The uncertainty principle: variations on a theme", Bull. AMS 58 (2021) 225–261 (same issue) | 2021 | https://doi.org/10.1090/bull/1715 (arXiv:2006.11206) | yes | none (not about Bourgain's problems) |
| S7 | "Selected mathematical reviews related to the work of Jean Bourgain", Bull. AMS 58 (2021) 263–276 | 2021 | https://doi.org/10.1090/bull/1737 | **no** (publisher bot-check; not essential) | n/a |
| S8 | "Remembering Jean Bourgain (1954–2018)", Notices AMS 68 (2021) no. 6, 942–957 (contributions by Delbaen, Guth, Jitomirskaya, Kontorovich, Lindenstrauss, Milman, Sarnak, Schlag, Staffilani, Varjú, and others) | 2021 | https://www.ams.org/notices/202106/rnoti-p942.pdf | yes (pdf text; some symbols lost) | **MEM-001** (Varjú), **MEM-003** (Schlag), MEM-009 (Sarnak), MEM-036 (Guth) |
| S9 | A. Gamburd, "Singular Adventures of Baron Bourgain in the Labyrinth of the Continuum", Notices AMS 67 (2020) no. 11, 1716–1733 | 2020 | https://doi.org/10.1090/noti2191 | yes | MEM-018 |
| S10 | *Analysis at Large: Dedicated to the Life and Work of Jean Bourgain*, eds. A. Avila, M. Th. Rassias, Ya. Sinai (2022) | 2022 | https://doi.org/10.1007/978-3-031-05331-3 (open copy in the HSE University repository: publications.hse.ru/pubs/share/direct/809451625.pdf) | yes (full book text) | MEM-017 (Klartag–Milman chapter), MEM-019 (Konyagin–Shparlinski–Vyugin chapter) |
| S11 | S. Dyatlov, S. Jitomirskaya, Z. Rudnick, Introduction to the special collection in memory of Jean Bourgain, J. Math. Phys. 63 (2022) no. 5, 050401 | 2022 | https://doi.org/10.1063/5.0084218 | yes | none explicit |
| S12 | T. Tao, blog obituary "Jean Bourgain" (29 Dec 2018) | 2018 | https://terrytao.wordpress.com/2018/12/29/jean-bourgain/ | yes | none explicit |
| S13 | T. Tao, blog posts mentioning Bourgain (toolkit post 2020-09-15; Bourgain–Gamburd notes 2012; Bourgain–Guth 2010; "Sum-difference exponents for boundedly many slopes, and rational complexity" 2025-11-19) | 2010–2025 | https://terrytao.wordpress.com/2025/11/19/sum-difference-exponents-for-boundedly-many-slopes-and-rational-complexity/ | yes | MEM-007 (status) |
| S14 | MathOverflow 319893, "Jean Bourgain's relatively lesser known significant contributions" | 2019 | https://mathoverflow.net/questions/319893 | yes | none explicit (lists results, not open problems) |
| S15 | L. Caffarelli, "The work of Jean Bourgain", Proc. ICM Zürich 1994, vol. 1, 3–5 (also *Fields Medallists' Lectures*, 537–539) | 1994/95 | https://doi.org/10.1007/978-3-0348-9078-6_1 | **no** (paywalled; an unauthorized copy surfaced in search and was deliberately not used) | n/a |
| S16 | Shaw Prize 2010 citation; Crafoord Prize 2012 citation; Breakthrough Prize 2017 citation; Steele Prize 2018 (Notices AMS 65 (2018) no. 4, 455ff) | 2010–2018 | hklaureateforum.org; crafoordprize.se; breakthroughprize.org; ams.org | yes | none (one-line citations of results) |
| S17 | IAS obituary notice (2018); MacTutor biography; bourgain-pedia.com link list | 2018– | https://www.ias.edu/news/2018/bourgain-obituary-notice | yes | none |
| S18 | L. Guth, "Large value estimates in number theory, harmonic analysis, and computer science", arXiv:2503.07410 (survey; extensive discussion of Bourgain's problems) | 2025 | https://arxiv.org/abs/2503.07410 | yes | MEM-008, MEM-011 |
| S19 | Y. Jung, C.-K. Lai, Y. Mooroogen, "Fifty years of the Erdős similarity conjecture", arXiv:2412.11062 | 2024 | https://arxiv.org/abs/2412.11062 | yes | MEM-020 |
| S20 | arXiv phrase search (23 attribution phrases, abstract and title fields), plus follow-up abstracts | 1998–2026 | export.arxiv.org API; listing in `/agent/work/memorial/arxiv_q/listing.md` | yes | MEM-002, MEM-011–016, MEM-021–035, MEM-037 |

A biographical memoir (Royal Society, Belgian Academy, or US National Academy style) was searched for but not found online. Nothing beyond S8–S11 turned up as a dedicated memorial volume or special issue, apart from GAFA and Israel J. Math. dedications that contain research papers rather than surveys.

---

## 2. Index

| ID | Short name | Bourgain source | Status (Dec 2026) | 72-hour attack? |
|---|---|---|---|---|
| MEM-001 | Points in thin strips (tube occupancy) | oral (Varjú, Notices 2021) | OPEN | **yes, top** |
| MEM-002 | BDFKK sumset-in-product-set exponent | Duke 2011 | PARTIAL (M=2,3 done) | **yes** (owner-adjacent) |
| MEM-003 | Skew-shift: positive Lyapunov exponent at small coupling | Bourgain 2001–2005 | OPEN | no |
| MEM-004 | Global regularity for energy-supercritical defocusing NLS | GAFA 2000 problem list | SOLVED (negative) | no |
| MEM-005 | Unbounded Sobolev growth, cubic NLS on T^2 | GAFA 2000, §5 p.43 | CLAIMED (Nov 2026) | verify only |
| MEM-006 | O(t^ε) growth of Sobolev norms | GAFA 2000, p.44 (5.10) | OPEN | no |
| MEM-007 | Sums–differences exponent (Kakeya) | GAFA 1999 | PARTIAL / active | **yes** (computer-assisted entropy bounds) |
| MEM-008 | Arithmetic Kakeya; "Bourgain–Kakeya" conjecture | LNM 1469 (1991) | OPEN | no |
| MEM-009 | Montgomery's large-values conjecture (Bourgain's modified form) | LNM 1469 (1991) | OPEN | no |
| MEM-010 | Discrete restriction question | GAFA 1993 etc. | PARTIAL | no (too vague) |
| MEM-011 | Periodic Strichartz conjecture; sharp 1D Strichartz | GAFA 1993 | SOLVED | no |
| MEM-012 | Uniform L^p bounds for eigenfunctions on T^2 | Bourgain (1993 onward) | PARTIAL (p<6 done Oct 2026) | low |
| MEM-013 | Bombieri–Bourgain additive energy J_k on lattice circles | IMRN 2015 | PARTIAL (k=3 done) | moderate |
| MEM-014 | Bourgain–Demeter additive energy on the sphere | Bourgain–Demeter | SOLVED (Aug 2026) | no |
| MEM-015 | Bourgain–Rudnick restriction of toral eigenfunctions; nodal question | GAFA 2012 | PARTIAL | moderate |
| MEM-016 | Bourgain–Rudnick–Sarnak local statistics of lattice points on spheres | Contemp. Math. 2016 | PARTIAL | low |
| MEM-017 | Slicing problem; strong (simplex/cube) versions | 1986 | SOLVED; strong version CLAIMED | no |
| MEM-018 | Generic noncommutative Diophantine property / spectral gap in SU(2) | Invent. 2008 | OPEN | no |
| MEM-019 | Markoff triples mod p connectivity | BGS 2016 | PARTIAL (finite range left) | no |
| MEM-020 | Erdős similarity beyond Bourgain's S1+S2+S3 theorem | Israel J. 1987 | PARTIAL / active | moderate |
| MEM-021 | Simplices in positive-density sets of R^n (triangles in R^2) | Israel J. 1986 | n=2 CLAIMED; n≥3 OPEN | moderate-low |
| MEM-022 | Separable reflexive space universal for superreflexive spaces | Proc. AMS 1980 | SOLVED | no |
| MEM-023 | Bourgain's point–line incidence conjecture in R^3 | AIM problem list 2004 | SOLVED | no |
| MEM-024 | BCLT unconditional-basis problems | Mem. AMS 1985 | SOLVED (negative) | no |
| MEM-025 | Bourgain–Brezis sum-space estimate (Open Problem 7.1) | JEMS 2007 / Brezis | SOLVED (negative, Sep 2026) | no |
| MEM-026 | Bourgain–Demeter–Kemp decoupling for smooth surfaces | BDK | SOLVED | no |
| MEM-027 | Bourgain–Chang three-term rational-function progressions | Bourgain–Chang | SOLVED | no |
| MEM-028 | Bourgain's 2010 suggestion: Fourier decay of multiplicative convolutions | J. Anal. Math. 2010 | SOLVED | no |
| MEM-029 | Rudin's problem (Bourgain did d=2,3) | Bourgain | SOLVED (Oct 2026) | no |
| MEM-030 | Full-dimensional KAM tori for NLS; polynomial decay | JFA 2005; RMS 2004 | SOLVED; polynomial decay PARTIAL | no |
| MEM-031 | Bourgain's conjectured optimal Nekhoroshev stability time | [B04] | PARTIAL | no |
| MEM-032 | Diffusion bound for the nonlinear Anderson model | Illinois J. Math. 2006 | SOLVED | no |
| MEM-033 | Bourgain's Green's-function problem for lattice quasi-periodic operators | [Bou00] | SOLVED | no |
| MEM-034 | Bourgain–Bulut optimal mass threshold | 2014 | SOLVED | no |
| MEM-035 | Bourgain–Kontorovich local-global conjecture (thin orbits) | Invent. 2014 / lectures | DISPROVED (Apollonian case) | no |
| MEM-036 | Decoupling for the moment curve (Bourgain–Demeter problem) | 2014–15 | SOLVED (BDG 2016) | no |
| MEM-037 | Bourgain's L^1 question for normalized exponential sums | Israel J. 1993 | **EXCLUDED-OWNER** | do not attack |

37 entries.

---

## 3. Entries

### MEM-001  Points in thin strips: n points in the unit square, O(1) of them in every 1/n-strip (tube occupancy)
- Paper: No Bourgain paper found. The problem was communicated orally (Jerusalem, Dec 2013) and is reported by P. Varjú in "Remembering Jean Bourgain (1954–2018)", Notices AMS 68 (2021) no. 6, p. 957. Link: https://www.ams.org/notices/202106/rnoti-p942.pdf . Formal modern statement: C. Demeter, R. Zhang, "On the N-set occupancy problem", arXiv:2403.10678 (2024), Question 1.2. Link: https://arxiv.org/abs/2403.10678
- Location: Notices 2021, Varjú's contribution (final paragraph), p. 957. Demeter–Zhang §1, Question 1.2.
- Quote (Varjú, secondary; the symbols in [ ] were lost in PDF extraction and are my reconstruction from context): "He told me there the following problem, which to the best of my knowledge, is still open. Is it possible to find [n] points in the unit square such that the 1/[n]-neighborhood of any line contains no more than [C] of them for some absolute constant [C]? The motivation for this problem comes from a possible construction of spherical harmonics as a combination of Gaussian beams, which would have [L]∞ norm bounded by a constant independently of the degree."
  Quote (Demeter–Zhang, verbatim): "The following elegant question is deceivingly easy-looking, but open. Question 1.2. Is it true that $C({\mathcal{T}}_{N})$ is $O(1)$ as $N\to\infty$? If not, what is its asymptotic growth as $N\to\infty$?" They also write: "This connection has been observed earlier by Jean Bourgain, cf. [5], who popularized Question 1.2 as an attractive toy model." Here $[5]$ is Varjú's Notices text and $C(\mathcal{T}_N)=\min_{|S'|=N}\max_{T}|T\cap S'|$ over the $N$-sets $S'$ of the $N^2$ grid squares, with $T$ ranging over the tubes (grid squares meeting a line).
- Type: question
- Area: combinatorial/incidence geometry; motivated by harmonic analysis (uniformly bounded spherical harmonics on S^2)
- Source of text: secondary (Notices pdf text; Demeter–Zhang arXiv HTML full text)
- First impression: **concrete-finite, numerically testable, elementary to state**. A full answer (O(1), or growth to infinity) looks hard. Known: the upper bound $C(\mathcal{T}_N)=O(\log N/\log\log N)$ comes from a random choice (A. Carbery, "Large sets with limited tube occupancy", J. LMS 79 (2009) 529–543, Thm 2), and "To the best of our knowledge, there is no improvement of this estimate in the literature" (Demeter–Zhang 2024). AD-regular sets are forced to put $\gtrsim\log N$ points in some tube (Demeter–Zhang Prop. 5.1), so extremizers must be "spread out". Kronecker- and modular-type permutation constructions fail badly, since rational-slope strips capture about $\sqrt N$ points (my quick heuristic, not from a source). There is an S^2 analogue with great-circle tubes, linked to uniformly bounded spherical harmonics (X. Han, arXiv:2209.03403). Status: **OPEN** (no progress found after Demeter–Zhang in a Dec 2026 arXiv/web search). Realistic 72-hour targets: (a) computer search for explicit permutation configurations for N up to about 10^3, to give evidence for bounded versus $\log N$ growth; (b) lower bounds $\to\infty$ for natural structured classes (algebraic or modular permutations, lattice-like or Kronecker sets, "one point per $N^{-1/2}$-square" sets); (c) any explicit or derandomized construction beating $\log N/\log\log N$, which would be new. **Top candidate.**

### MEM-002  BDFKK: sharp exponent for |A+B| ≥ (|A||B|)^τ in {0,…,M−1}^r
- Paper: J. Bourgain, S. J. Dilworth, K. Ford, S. Konyagin, D. Kutzarova, "Explicit constructions of RIP matrices and related problems", Duke Math. J. 159 (2011) no. 1, 145–185; arXiv:1008.4535. Link: https://arxiv.org/abs/1008.4535
- Location: §5 "A sumset estimate in product sets", Theorem 5 and the remark after (5.2) (arXiv v3, pp. 16–17).
- Quote (arXiv v3 text; the displayed formula layout is reconstructed from PDF extraction): "Theorem 5. Let r, M ∈ N, M ≥ 2 and C = C_{M,r} = {0, . . . , M − 1}^r . Let τ = τ_M be the solution of the equation $(1/M)^{2\tau} + ((M-1)/M)^{\tau} = 1$. Then for any subsets A, B ⊂ C we have (5.1) |A + B| ≥ (|A||B|)^τ ." … "Observe that for A = B = C we have |A + B| = |A|^{τ′} |B|^{τ′} where τ′ = τ′_M = log(2M − 1)/(2 log M)." … "So, the asymptotic behavior of 2τ_M − 1 as M → ∞ is sharp. Likely, inequality (5.1) holds with τ = τ′ . This was proved in the case M = 2 by Woodall [47]."
- Type: conjecture ("Likely …")
- Area: additive combinatorics / discrete inequalities
- Source of text: arXiv full text (v3 PDF)
- First impression: **precise, finite-dimensional, numerically testable**. BDFKK reduce the conjecture to a one-dimensional max-convolution inequality: for nonincreasing $x_0\ge\dots\ge x_m\ge0$ and $y_0\ge\dots\ge y_m\ge0$ (with $m=M-1$), $\sum_{k=0}^{2m}(\max_{i+j=k}x_iy_j)^{q_m}\ge(\sum x_i)^{q_m}(\sum y_j)^{q_m}$, where $q_m=\log(2m+1)/(2\log(m+1))$ (as stated in J. Hosle, arXiv:2606.07946). Status: M=2 (Woodall 1977). M=3 (m=2) by Becker–Ivanisvili–Krachun–Madrid (2025, via a max-tie reduction to geometric blocks). The geometric-block case for all m, and the case where one sequence has two nonzero terms: Hosle, arXiv:2606.07946 (June 2026), who notes that the m=2 argument "does not extend already to $m=3$". Mixed alphabet $\{0,1\}^d$ versus $\{0,\dots,m\}^d$ with sharp exponent $\log4/\log6$: Hosle–Ivanisvili, arXiv:2606.25350. **OPEN for M ≥ 4 (m ≥ 3).** The m=3 case is an inequality in 8 nonnegative variables (6 after scaling), well suited to max-tie case analysis plus a rigorous computer-assisted check (interval arithmetic). **Strong 72-hour candidate.** Note: the project owner coauthored the m=2 proof and the mixed-alphabet paper, so this is owner-adjacent (not excluded by PROTOCOL); coordinate before attacking.

### MEM-003  Skew-shift Schrödinger operators: positive Lyapunov exponent (and localization) at small coupling
- Paper: J. Bourgain, *Green's Function Estimates for Lattice Schrödinger Operators and Applications*, Annals of Math. Studies 158 (2005). J. Bourgain, M. Goldstein, W. Schlag, "Anderson localization for Schrödinger operators on Z with potentials given by the skew-shift", Comm. Math. Phys. 220 (2001) 583–621. J. Bourgain, "On the spectrum of lattice Schrödinger operators with deterministic potential" I, II, J. Anal. Math. 87, 88 (2002). Originals not read.
- Location: original not read.
- Quote (secondary: W. Schlag in "Remembering Jean Bourgain", Notices AMS 68 (2021)): "The key problem of positive Lyapunov exponents for any disorder for the skew shift remains open."
  Secondary (arXiv:2606.23316, 2026): "A central conjecture for this model, as outlined in B1 , posits the positivity of the Lyapunov exponent and the occurrence of Anderson localization for all coupling strengths $\lambda$."
  Secondary (arXiv:1904.08871, Conjecture 1): "Let $\omega$ be irrational. For every $\lambda>0$ and every $E\in\mathbb{R}$, it holds that $L(\lambda,E)>0.$"
- Type: problem / conjecture (as reported)
- Area: spectral theory; ergodic Schrödinger operators
- Source of text: secondary (Notices; arXiv HTML)
- First impression: **famous/hard**. Partial results: for small λ, Bourgain showed positivity for α = α(λ) in a positive-measure set, with α(λ) → 0 (as summarized in H. Krüger, arXiv:0905.1791, Thm 2.6). Krüger handles higher-dimensional skew-shifts. There are finite-size computer criteria at the golden mean (arXiv:1904.08871; one condition was not numerically verifiable). 2026: positivity and localization for every coupling, but only for "analytically convex" f and near the spectral edge (Commun. Math. Res., doi 10.4208/cmr.2026-0041), plus multi-frequency results (arXiv:2606.23316). Status: **OPEN** for the cosine model. 72-hour plausibility: very low.

### MEM-004  Global regularity for the defocusing energy-supercritical NLS
- Paper: J. Bourgain, "Problems in Hamiltonian PDE's", Geom. Funct. Anal., Special Volume GAFA2000 (Tel Aviv 1999), Part I, 32–56; MR1826248; doi 10.1007/978-3-0346-0422-2_2.
- Location: original not read (paywalled).
- Quote (secondary: C. Kenig, Bull. AMS 58 (2021) 173–189, ref. [16] = the paper above): "In [16], Bourgain conjectured the global existence of classical solutions, with smooth, well-localized data for defocusing energy supercritical (NLS). For years, this problem was considered out of reach. Recently, this conjecture was disproved for d ≥ 5 in the spectacular series of papers by Merle, Raphaël, Rodnianski, and Szeftel ( [66] , [67] ), …"
- Type: conjecture
- Area: dispersive PDE
- Source of text: secondary (Kenig, Bull. AMS full text)
- First impression: famous/hard; now settled. Status: **SOLVED (negatively)**. d ≥ 5: Merle–Raphaël–Rodnianski–Szeftel (as cited by Kenig). d = 3, 4 (and d = 5): K. Buck, A. Carballeira, J. Gómez-Serrano, J. Shi, arXiv:2609.23685 (computer-assisted, for (d,p) ∈ {(3,27),(4,9),(5,7)}): "This closes the conjecture of Bourgain \cite{Bourgain2000} on global well-posedness and scattering for the defocusing energy supercritical equation in dimensions three and four." Which other (d,p) blow up is a separate, non-Bourgain question. 72 hours: no.

### MEM-005  Unbounded growth of Sobolev norms for the cubic NLS on T^2
- Paper: J. Bourgain, "Problems in Hamiltonian PDE's", GAFA2000 Special Volume, Part I, 32–56.
- Location: §5, p. 43 (per the secondary sources below; original not read).
- Quote (secondary: Xi Chen, arXiv:2611.24906v3): "In Section 5 of his survey of Hamiltonian PDE, Bourgain asked whether a solution of the periodic equation with data in $H^{s}$ can exhibit unbounded Sobolev growth and how fast the growth can be [6, p. 43]."
  Secondary (M. Guardia, Z. Hani, E. Haus, A. Maspero, M. Procesi, "Strong nonlinear instability and growth of Sobolev norms near quasiperiodic finite-gap tori for the 2D cubic NLS equation", J. Eur. Math. Soc.): "Despite all that, Bourgain's question about solutions exhibiting (1.4) remains open on T d (however a positive answer holds for the cylindrical domain R×T d , [HPTV15] )."
- Type: question
- Area: dispersive PDE / weak turbulence
- Source of text: secondary (arXiv full text; journal page text)
- First impression: famous/hard. Status: **CLAIMED SOLVED** on the square torus. Xi Chen, "Infinite cascades for the defocusing cubic nonlinear Schrödinger equation on the square torus", arXiv:2611.24906 (v3, Nov 2026, unrefereed), gives, for every 1<s<∞, data in H^s with ‖u(t)‖_{H^s}→∞, with arbitrarily slow growth. The same author has a half-wave analogue, arXiv:2609.24930. Irrational tori and higher dimensions are not covered. 72 hours: verification only.

### MEM-006  Bourgain's O(t^ε) conjecture for Sobolev norm growth
- Paper: J. Bourgain, "Problems in Hamiltonian PDE's", GAFA2000 Special Volume, Part I, 32–56.
- Location: p. 44, display (5.10) (per the secondary source; original not read).
- Quote (secondary: Xi Chen, arXiv:2611.24906v3): "Bourgain’s conjecture [6, p. 44, (5.10)] asks for an $O(t^{\varepsilon})$ upper bound for every solution and every $\varepsilon>0$."
- Type: conjecture
- Area: dispersive PDE
- Source of text: secondary (arXiv full text)
- First impression: **famous/hard**. Known general upper bounds are polynomial in t (not re-verified here). Chen's examples (log‖u‖_{H^s} ≍ (log t/log log t)^{1/2} for some solutions) are consistent with the conjecture. Status: **OPEN**. 72-hour plausibility: very low.

### MEM-007  Sums–differences exponent (Bourgain's arithmetic route to Kakeya)
- Paper: J. Bourgain, "On the dimension of Kakeya sets and related maximal inequalities", Geom. Funct. Anal. 9 (1999) 256–282.
- Location: original not read. Statement as in Demeter (S4), §4, "Restricted sums-differences principle", eq. (5).
- Quote (secondary: C. Demeter, Bull. AMS 58 (2021) 191–204): "Assume $A,B$ are subsets of a torsion-free abelian group, and let $G\subset A\times B$ be such that $|A|, \;\;|B|, \;\;|\{a+b:\;(a,b)\in G\}|\le N.$ Then there is $\alpha <2$ (independent of $A,B,G$) such that $|\{a-b:\;(a,b)\in G\}|\le N^{\alpha }.$" … "In Reference 16 Bourgain has verified this principle with $\alpha =\frac{25}{13}$" … "What emerges is that if, subject to as many linear constraints as needed, one managed to lower the value of $\alpha$ in Equation 5 arbitrarily close to 1, this would completely solve the Kakeya conjecture!"
- Type: implicit. Bourgain proved the principle with α = 25/13. The open question is the optimal α (one slope or several), with the arithmetic Kakeya limit α → 1.
- Area: additive combinatorics / Kakeya
- Source of text: secondary (Demeter, Bull. AMS LaTeX text)
- First impression: famous in its limit form (arithmetic Kakeya, MEM-008), but **the single- and few-slope constants are precise numerical targets with recent computer-assisted progress**. Status: the qualitative principle is SOLVED (Bourgain); the optimal exponents are **OPEN**. With one slope, Katz–Tao gave 11/6, improved in Nov 2026 to 1.8263483657… by A. Farnamfar, arXiv:2611.19594 ("A New Record for the Katz-Tao Sum-Difference Exponent", Shannon-entropy certificates checked by exact computation, unrefereed). With many slopes, the infimum is ≤ 1.67513… (T. Tao, arXiv:2511.15135, abstract: "The best upper bound on this infimum currently is $1.67513\dots$"). Tao's blog post (S13) also records that a computer-assisted search only modestly improved lower bounds. 72-hour plausibility: **moderate**. An entropy linear program (LP) search for better single- or two-slope upper bounds, or better lower-bound distributions, is a realistic "improved exponent" target; improving 1.67513 looks hard.

### MEM-008  Arithmetic Kakeya conjecture; the "Bourgain–Kakeya" conjecture for Dirichlet polynomials
- Paper: J. Bourgain, "Remarks on Montgomery's conjectures on Dirichlet sums", in *Geometric Aspects of Functional Analysis (1989–90)*, Lecture Notes in Math. 1469 (1991) 153–165.
- Location: original not read. Statements as in Demeter (S4) §4, Conjecture 4.2, and Guth (S18) §9, Conjecture 9.3.
- Quote (secondary: Demeter, Bull. AMS): "Conjecture 4.2 (Arithmetic Kakeya conjecture (mild form)). Let $k,N$ be positive integers. Write $F_k(N)$ for the size of the smallest set of integers containing, for each $d\in \{1,...,N\}$, a $k$-term arithmetic progression with common difference $d$. Then for each $\eta >0$, $\lim _{N\to \infty }\frac{\log F_{N^\eta }(N)}{\log N}\ge 1.$" … "Essentially, Bourgain proved that Conjecture 4.1 $\implies$ Conjecture 4.2 $\implies$ Conjecture 2.1."
  Secondary (Guth, arXiv:2503.07410, Conjecture 9.3): "Fix $\alpha\in(1,2)$ and suppose that $T=N^{\alpha}$. Divide $\{N+1,...,2N\}$ into intervals $I$ of length $\sim NT^{-1/2}$. Let $I^{*}$ be as above. There is a constant $C(\epsilon,\alpha)$ so that for every $N$ and every $p\geq 1$ and every choice of $t_{I}\in[0,T]$, $\int_{0}^{T}\left(\sum_{I}1_{I^{*}+t_{I}}\right)^{p/2}\leq C(\epsilon)N^{\epsilon}\int_{0}^{T}\left(\sum_{I}1_{I^{*}}\right)^{p/2}.$" … "Because of Bourgain’s work introducing this problem, I propose to call this question the Bourgain-Kakeya problem and to call Conjecture 9.3 the Bourgain-Kakeya conjecture."
- Type: conjecture (as formulated in the surveys; implicit in Bourgain's chain of implications)
- Area: harmonic analysis / analytic number theory / Kakeya
- Source of text: secondary (Demeter; Guth arXiv full text)
- First impression: **famous/hard**. Status: **OPEN**. Kakeya in R^3 was proved by Wang–Zahl (2025; streamlined proof by Guth–Wang–Zahl, arXiv:2601.14411); n ≥ 4 is open. Guth notes it is "not yet clear" how those methods bear on Bourgain–Kakeya. 72 hours: no.

### MEM-009  Montgomery's large-values conjecture (in Bourgain's modified form)
- Paper: J. Bourgain, "Remarks on Montgomery's conjectures on Dirichlet sums", LNM 1469 (1991) 153–165.
- Location: original not read. Demeter (S4) §4, Conjecture 4.1.
- Quote (secondary: Demeter, Bull. AMS): "The following (slight modification of Montgomery’s) conjecture is discussed in Reference 18. … Conjecture 4.1. Let $T\le N^2$ and let $a_n\in \mathbb{C}$ be arbitrary complex coefficients with modulus less than $1$. We consider the associated Dirichlet series $D(t)=\sum _{n=1}^Na_nn^{it}.$ For each $1$-separated set $\mathcal{T}$ in $[0,T]$ and each $\epsilon >0$, we have (uniformly over $a_n)$ $\sum _{t\in \mathcal{T}}|D(t)|^2\lesssim _\epsilon N^{1+\epsilon }(N+|\mathcal{T}|).$" Context (P. Sarnak, Notices 2021): Bourgain "show[ed] that as stated the conjecture was false" (Montgomery's original form) and that the corrected form implies Kakeya.
- Type: conjecture (Montgomery's, as modified after Bourgain's counterexample)
- Area: analytic number theory / harmonic analysis
- Source of text: secondary
- First impression: **famous/hard** (it implies density-hypothesis-type results). Status: **OPEN**. Guth–Maynard (Annals 2026; arXiv:2405.20552) gave the first substantive large-values improvement near V ≈ N^{3/4}. Not Bourgain's own conjecture. 72 hours: no.

### MEM-010  Discrete restriction question (largest p with N^ε loss)
- Paper: J. Bourgain, "Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations I", Geom. Funct. Anal. 3 (1993) 107–156; also Bourgain's 1993 papers on lattice points on spheres.
- Location: original not read. Demeter (S4) §3, Question 3.1.
- Quote (secondary: Demeter, Bull. AMS): "Question 3.1 (Discrete restriction). For each $N\ge 1$, let $S_N\subset \mathbb{Z}^n$ be a finite collection of lattice points with cardinality satisfying $\log |S_N|\sim \log N$. Find the largest $p\ge 2$ such that for each $\epsilon >0$ and each $a_s\in \mathbb{C}$, $\|\sum _{s\in S_N}a_se(s\cdot x)\|_{L^p(\mathbb{T}^n)}\lesssim _\epsilon N^\epsilon \|a_s\|_{l^2(S_N)}.$" (Demeter calls the formulation "somewhat vague".)
- Type: question (survey's formulation)
- Area: harmonic analysis / number theory
- Source of text: secondary
- First impression: a framework rather than a single problem. Status: **PARTIAL**. Paraboloid: resolved up to N^ε by Bourgain–Demeter decoupling (2015). Spheres (toral eigenfunctions): see MEM-012 and MEM-015. 72 hours: no (too vague).

### MEM-011  Bourgain's periodic Strichartz conjecture; sharp 1D Strichartz without loss
- Paper: J. Bourgain, "Fourier transform restriction phenomena for certain lattice subsets …", GAFA 3 (1993) 107–156 ("[B4]" in Guth; "Bourgain93" in arXiv:2609.18670).
- Location: original not read.
- Quote (secondary: Guth, arXiv:2503.07410): "In the early 90s, in[B4], Bourgain studied this problem. He conjectured that $$C(\frac{2(d+1)}{d-1},N)\leq C_{\epsilon}N^{\epsilon}.$$" Secondary (Y. Deng, C. Fan, S. Guo, Z. Guo, Y. Luo, arXiv:2609.18670): "via obtaining a sharp weak $L^{6}$ estimate with no derivative loss, we obtain sharp $L^{6}$ Strichartz estimate, and sharp no loss $L^{p}$ Strichartz estimate for any $2<p<6$. The latter answers a question by Bourgain \cite{Bourgain93}."
- Type: conjecture + question
- Area: dispersive PDE / harmonic analysis
- Source of text: secondary (arXiv)
- First impression: famous; settled. Status: **SOLVED**. The conjecture (with N^ε) follows from Bourgain–Demeter ℓ^2 decoupling (Ann. of Math. 2015). The 1D no-loss question is answered by arXiv:2609.18670 (Sep 2026). 72 hours: no.

### MEM-012  Uniform L^p bounds for Laplace eigenfunctions on T^2 (Bourgain's conjecture)
- Paper: J. Bourgain, "Eigenfunction bounds for the Laplacian on the n-torus", IMRN 1993 no. 3, 61–66, and related papers (the exact formulation used by the secondary source was not checked).
- Location: original not read.
- Quote (secondary: G. Xie, C. Zhang, arXiv:2610.37423v2, abstract): "We also prove a uniform weak $L^6$ estimate for eigenfunctions on $\mathbb{T}^2$, and hence uniform $L^p$ bounds for $1\le p<6$. This extends the classical uniform $L^4$ bounds of Cooke and Zygmund and confirms Bourgain's conjecture in this range."
- Type: conjecture
- Area: spectral theory / harmonic analysis / number theory
- Source of text: secondary (arXiv abstract)
- First impression: famous/hard beyond p = 6. Status: **PARTIAL**, with p < 6 done (Oct 2026, unrefereed) and p ≥ 6 open. The higher-dimensional toral eigenfunction conjecture is partly covered by decoupling (not re-verified here). 72 hours: low (strong L^6 looks hard). Precise and numerically testable on explicit lattice circles.

### MEM-013  Bombieri–Bourgain: additive energy J_k of lattice points on circles
- Paper: E. Bombieri, J. Bourgain, "A problem on sums of two squares", IMRN 2015 no. 11, 3343–3407.
- Location: original not read.
- Quote (secondary: Xie–Zhang, arXiv:2610.37423v2, abstract): "We prove the sharp bound $J_3(P_n)\le C|P_n|^3$ for the threefold additive energy of every lattice circle $P_n=\{z\in\mathbb{Z}^2:|z|^2=n\}$, with an absolute constant. This establishes the optimal bound suggested by Krishnapur--Kurlberg--Wigman and Bombieri--Bourgain. … For all $k\ge4$, we obtain the fixed power saving for the $k$-fold additive energy $J_k(P_n)\le C|P_n|^{2k-3-δ}$, with absolute constants $C,δ>0$."
- Type: conjecture / suggestion (exact wording in Bombieri–Bourgain not read)
- Area: number theory / additive combinatorics
- Source of text: secondary (arXiv abstract)
- First impression: **precise and numerically testable** (J_k can be computed exactly for circles with many lattice points). Status: k = 3 **SOLVED** (Oct 2026, unrefereed); the sharp k ≥ 4 bound is **OPEN**. The conjectured optimal form for k ≥ 4 needs to be read off Bombieri–Bourgain. 72-hour plausibility: moderate for an improved δ at k = 4, or for numerical evidence on the true order.

### MEM-014  Bourgain–Demeter: additive energy of finite subsets of the unit sphere
- Paper: Bourgain–Demeter (the paper raising the question was not identified by me; as cited in arXiv:2608.14467).
- Location: original not read.
- Quote (secondary: Y. Jing, S. Wu, arXiv:2608.14467v2, abstract): "We prove that, for any finite $X\subset Z(F)$ that does not concentrate on affine lines, \[ E(X)=\#\{(a,b,c,d)\in X^4: a+b=c+d\}\ll_{\text{deg} F,\,ε}(\# X)^{2+ε}. \] In particular, this answers a question of Bourgain and Demeter concerning finite subsets of the unit sphere."
- Type: question
- Area: additive combinatorics / restriction
- Source of text: secondary (arXiv abstract)
- First impression: niche-to-mid. Status: **SOLVED** (Aug 2026, unrefereed). 72 hours: no.

### MEM-015  Bourgain–Rudnick: L^2 restriction of toral eigenfunctions to submanifolds; nodal question
- Paper: J. Bourgain, Z. Rudnick, "Restriction of toral eigenfunctions to hypersurfaces and nodal sets", Geom. Funct. Anal. 22 (2012) 878–937 ("BR11").
- Location: original not read.
- Quote (secondary: X. Huang, C. Zhang, arXiv:1902.09019): "In particular, we verify the conjecture of Bourgain-Rudnick on $L^2$-restriction estimates for rational hyperplanes." Secondary (C. Zhang, Z. Zhu, arXiv:2606.08650): "In particular, they provide new progress toward a conjecture of Bourgain-Rudnick." Secondary (X. Wu, X. Xiao, arXiv:2610.23836): "The examples address a question asked by Bourgain-Rudnick \cite{BR11}, …" Secondary (J. Toth, S. Zelditch, arXiv:1708.05754): "This gives a partial answer to a question of Bourgain-Rudnick of characterizing hypersurfaces $H$ on which a sequence of eigenfunctions vanishes."
- Type: conjecture + question
- Area: spectral theory / number theory
- Source of text: secondary (arXiv abstracts)
- First impression: mid-level and technical. Status: **PARTIAL** (rational hyperplanes done; large-codimension progress 2026; curved hypersurfaces open as far as I could tell). 72-hour plausibility: moderate for a new special case, but the exact conjecture must first be extracted from the GAFA paper (paywalled; arXiv version likely exists).

### MEM-016  Bourgain–Rudnick–Sarnak: local statistics of lattice points on spheres
- Paper: J. Bourgain, Z. Rudnick, P. Sarnak, "Local statistics of lattice points on the sphere", in *Modern Trends in Constructive Function Theory*, Contemp. Math. 661 (2016) 269–282 (arXiv:1204.0134).
- Location: original not read.
- Quote (secondary: P. Humphries, M. Radziwiłł, arXiv:1910.01360): "This partially resolves a conjecture of Bourgain, Rudnick, and Sarnak." … "Our results have several consequences: for a conjecture of Linnik on sums of two squares and a "microsquare", a conjecture of Bourgain and Rudnick on the number of lattice points lying in small balls on the surface of the sphere, the covering radius of the sphere, …"
- Type: conjecture
- Area: number theory
- Source of text: secondary (arXiv abstract)
- First impression: hard (needs deep automorphic input). Status: **PARTIAL**. 72 hours: low.

### MEM-017  Bourgain's slicing (hyperplane) problem; strong versions
- Paper: J. Bourgain, "On high-dimensional maximal functions associated to convex bodies", Amer. J. Math. 108 (1986) 1467–1476 (the usual source of the slicing problem; original not read).
- Location: original not read.
- Quote (secondary: K. Ball, Bull. AMS 58 (2021) 205–223): "Conjecture 4 (Bourgain) . There is a constant K independent of d so that for any isotropic convex domain of volume 1, L ≤ K."
  Secondary (B. Klartag, V. Milman, chapter in *Analysis at Large*, 2022): "in the centrally symmetric case, the strong version of Bourgain’s slicing conjecture is that the isotropic constant is maximized for the cube."
- Type: conjecture
- Area: convex geometry / geometric functional analysis
- Source of text: secondary (Ball HTML; Klartag–Milman chapter text)
- First impression: famous; settled. Status: **SOLVED**. Q. Guan, arXiv:2412.09075 (L_n ≤ C log log n), then B. Klartag, J. Lehec, arXiv:2412.15044: "We provide the final step in the resolution of Bourgain's slicing problem in the affirmative." The strong (simplex-maximizer) version is **CLAIMED** by an unrefereed industry-lab preprint of 5 Oct 2026, "A sharp entropy bound and the simplex inequality for isotropic constants" (which would also give the non-symmetric Mahler inequality); this must be verified. The symmetric (cube) strong version is not addressed by that claim; its status was not verified. 72 hours: no.

### MEM-018  Generic noncommutative Diophantine property / spectral gap in SU(2)
- Paper: J. Bourgain, A. Gamburd, "On the spectral gap for finitely-generated subgroups of SU(2)", Invent. Math. 171 (2008) 83–121.
- Location: original not read.
- Quote (secondary: A. Gamburd, Notices AMS 67 (2020); a symbol was lost after "whether"): "A major open question is whether [symbol lost] generic in measure in SU(2) satisfies NDP. The best known result in this direction is due to Kaloshin and Rodnianski: …"
- Type: question (survey). The underlying almost-every-tuple spectral gap conjecture is due to Gamburd–Jakobson–Sarnak (1999).
- Area: group theory / harmonic analysis / dynamics
- Source of text: secondary (Notices text)
- First impression: **famous/hard**. Status: **OPEN**. Zero-one law for pairs: O. Pikhurko, K. Sakamoto, arXiv:2603.17869 (Bull. LMS 2026). 72 hours: no.

### MEM-019  Markoff triples mod p: connectivity / strong approximation for all primes
- Paper: J. Bourgain, A. Gamburd, P. Sarnak, "Markoff triples and strong approximation", C. R. Math. Acad. Sci. Paris 354 (2016) 131–135; "Markoff surfaces and strong approximation: 1", arXiv:1607.01530.
- Location: original not read.
- Quote (secondary: S. V. Konyagin, I. E. Shparlinski, I. V. Vyugin, "Polynomial equations in subgroups and applications", in *Analysis at Large* (2022); subscripts lost in extraction): "Conjecture 1.1 (Baragar [1]; Bourgain, Gamburd, and Sarnak [2, 3]) For every prime p, we have C[_p] = M[_p]."
- Type: conjecture (originally Baragar 1991)
- Area: number theory / expanders
- Source of text: secondary (book text)
- First impression: precise. Status: **PARTIAL**. W. Chen (Annals 2024) proved it for all but finitely many p. Explicit threshold: p > 3.448·10^392 (C. A. Brown, Res. Number Theory 2024, citing Eddy–Fuchs–Litman–Martin–Tripeny, Proc. LMS 2025; D. E. Martin, Invent. Math. 2025, quotes 3.489·10^392). Verified computationally for p < 10^6 (Brown 2024); an unrefereed 2026 student report claims p < 2.43·10^13. 72 hours: no (the remaining range is far beyond computation; it needs a large theoretical improvement).

### MEM-020  Erdős similarity problem beyond Bourgain's three-summand theorem
- Paper: J. Bourgain, "Construction of sets of positive measure not containing an affine image of a given infinite structure", Israel J. Math. 60 (1987) 333–344.
- Location: original not read. Main theorem as presented in Tao (S2) §7 and in Jung–Lai–Mooroogen (S19), Theorem 1.4.
- Quote (secondary: T. Tao, Bull. AMS 58 (2021), §7): "(It is at this point that it is essential that we have at least three summands in the set S1 + S2 + S3.)"
  Secondary (N. Mora Cuellar, A. Iosevich, N. Kulkarni, I. Rojas Aravena, A. Yavicoli, arXiv:2607.03584, abstract): "Bourgain proved non-universality for sums of three arbitrary infinite sets, whereas the two-set regime is one of the principal remaining cases. Crucially, our conclusion applies to $\{2^{-n}\}+A$ for every infinite $A$, even though the non-universality of $\{2^{-n}\}$ itself remains open."
- Type: implicit. The conjecture is Erdős's; Bourgain's paper settles three summands, and whether he explicitly asked about two summands was not verified.
- Area: real analysis / geometric measure theory
- Source of text: secondary (Bull. AMS text; arXiv abstract)
- First impression: famous (Erdős), with fast-moving special cases. Status: **PARTIAL**. {ar^n}+A is not universal for every infinite A (arXiv:2607.03584, Jul 2026). The dyadic sequence {2^{-n}} and all geometric sequences {q^n} are claimed non-universal by an unrefereed Sept–Oct 2026 industry preprint, with a human exposition by A. Iosevich, A. Yavicoli, arXiv:2611.02454. Still open: general two-fold sums S1+S2 (for example both super-lacunary, like {2^{-2^n}}+{2^{-2^n}}, outside the counting criterion of 2607.03584), and single super-lacunary sequences such as {2^{-n^2}}. 72-hour plausibility: moderate for a new special case, since new random-tree methods may extend.

### MEM-021  Large dilates of simplices in positive-density sets: triangles in R^2 (and n-simplices in R^n)
- Paper: J. Bourgain, "A Szemerédi type theorem for sets of positive density in R^k", Israel J. Math. 54 (1986) 307–316.
- Location: original not read. Bourgain proved the result for k-point non-degenerate simplices in R^k (spanning a hyperplane) and gave the 3-AP counterexample.
- Quote (secondary: K. Falconer, V. Kovač, A. Yavicoli, "The density of sets containing large similar copies of finite sets", J. Anal. Math. (2022); arXiv:2007.03493): "It is an open question whether every plane set of positive upper density contains all large copies of every non-degenerate triangle." Secondary (V. Kovač, slides, CMS Winter Meeting 2021): "Open question (Bourgain?): When n ≥ 2, does the same hold for subsets of R n?" (that is, n-simplices in R^n).
- Type: question (attribution to Bourgain marked uncertain by Kovač)
- Area: harmonic analysis / Euclidean Ramsey theory
- Source of text: secondary (journal page text; slides)
- First impression: famous-ish, precise. Status: for n = 2, **CLAIMED SOLVED**. P. Durcik, "Triangles in sets of positive upper density in the plane", preprint (Nov 2026, machine-assisted, unrefereed), comes with a Lean 4 formalization ("lean-trianglesinplane"); checking that the formal statement matches is the key verification step. For n ≥ 3 (tetrahedra in R^3, etc.): **OPEN** as far as found. 72-hour plausibility: moderate-low for extending the new trilinear-oscillatory-integral argument to n = 3.

### MEM-022  Separable reflexive space universal for separable superreflexive spaces
- Paper: J. Bourgain, "On separable Banach spaces, universal for all separable reflexive spaces", Proc. AMS 79 (1980) 241–246.
- Location: original not read.
- Quote (secondary: E. Tokarev, arXiv:math/0206010, "A solution of one J. Bourgain's problem"): "In 1980 J. Bourgain [1] posed a question: Whether there exists a separable reflexive Banach space universal for all separable superreflexive Banach spaces?"
- Type: question
- Area: Banach spaces
- Source of text: secondary (arXiv)
- First impression: classical. Status: **SOLVED** (Tokarev's claim; independently Odell–Schlumprecht, Math. Ann. 2006, "A separable reflexive space universal for the uniformly convex Banach spaces"). 72 hours: no.

### MEM-023  Bourgain's point–line incidence conjecture in R^3
- Paper: not a Bourgain paper. The question appears in E. Croot, V. F. Lev, "Problems presented at the Workshop on Recent Trends in Additive Combinatorics", AIM 2004 (per Solymosi–Tóth).
- Location: as above.
- Quote (secondary: J. Solymosi, Cs. D. Tóth, arXiv:math/0701392; footnote marker omitted): "Recently, Jean Bourgain [11] asked what is the minimum cardinality $s$ of a point set $S$ in three-dimensional Euclidean space, if we are given $n^{2}$ lines, each of which is incident to $n$ points of $S$ but no $n$ lines are coplanar. He conjectured that $s=\Omega(n^{3-\varepsilon})$ for every constant $\varepsilon>0$."
- Type: conjecture
- Area: incidence geometry
- Source of text: secondary (arXiv)
- First impression: settled. Status: **SOLVED**. L. Guth, N. Katz, arXiv:0812.1043: "We also prove a conjecture of Bourgain showing that given $N^2$ lines in ${\Bbb R}^3$ so that no $N$ lines lie in the same plane and so that each line intersects a set $P$ of points in at least $N$ points then the cardinality of the set of points is $Ω(N^3)$." Also Elekes–Kaplan–Sharir (arXiv:0905.1583); positive characteristic by Ellenberg–Hablicsek (arXiv:1311.1479). 72 hours: no.

### MEM-024  Bourgain–Casazza–Lindenstrauss–Tzafriri: unique unconditional bases
- Paper: J. Bourgain, P. G. Casazza, J. Lindenstrauss, L. Tzafriri, "Banach spaces with a unique unconditional basis, up to permutation", Mem. AMS 54 (1985) no. 322.
- Location: original not read.
- Quote (secondary: P. G. Casazza, N. J. Kalton, arXiv:math/9811145): "We give counterexamples to a conjecture of Bourgain, Casazza, Lindenstrauss and Tzafriri that if X has a unique unconditional basis (up to permutation) then so does c_0(X)." Secondary (F. Albiac, J. L. Ansorena, arXiv:2603.07324): "This solves in the negative a forty-year-old open problem raised by Bourgain et al. in their 1985 \textit{Memoir}, …"
- Type: conjecture + problem
- Area: Banach spaces
- Source of text: secondary (arXiv abstracts)
- First impression: niche. Status: **SOLVED (negative)**, 1998 and Mar 2026. Other questions from the Memoir may remain (not checked). 72 hours: no.

### MEM-025  Bourgain–Brezis sum-space estimate (Brezis's Open Problem 7.1)
- Paper: J. Bourgain, H. Brezis, "New estimates for elliptic equations and Hodge type systems", J. Eur. Math. Soc. 9 (2007) 277–315 (the source of the question is likely this or a related Bourgain–Brezis paper; not verified).
- Location: restated as Open Problem 7.1 by Brezis (per the secondary source).
- Quote (secondary: C. Zhang, arXiv:2610.35882, abstract): "A question of Bourgain and Brezis, later restated as Open Problem 7.1 by Brezis, asks whether the $H^{1/2}+W^{1,1}$ norm of a mean-zero scalar function is controlled by the ambient $H^{-1/2}+L^1$ sum norm of its gradient. We show that this estimate fails in every dimension $N\geq 2$."
- Type: question / open problem
- Area: PDE / function spaces
- Source of text: secondary (arXiv abstract)
- First impression: niche. Status: **SOLVED (negative)** (Sep 2026, unrefereed). Related: the Euclidean analogue of a Bourgain–Brezis div–curl Lorentz question was answered positively by F. Hernandez, D. Spector, arXiv:2008.05639. 72 hours: no.

### MEM-026  Bourgain–Demeter–Kemp decoupling conjecture for smooth surfaces in R^3
- Paper: Bourgain–Demeter–Kemp (as cited by Li–Yang; not identified here).
- Location: original not read.
- Quote (secondary: J. Li, T. Yang, arXiv:2110.08441): "As a consequence, we prove a decoupling inequality for (a compact piece of) every smooth surface in $\mathbb{R}^3$, which in particular solves a conjecture of Bourgain, Demeter and Kemp."
- Type: conjecture
- Area: harmonic analysis
- Source of text: secondary
- First impression: settled. Status: **SOLVED** (2021). 72 hours: no.

### MEM-027  Bourgain–Chang: three-term rational-function progressions in F_p
- Paper: J. Bourgain, M.-C. Chang (likely "Nonlinear Roth type theorems in finite fields", Israel J. Math. 2017; not verified).
- Location: original not read.
- Quote (secondary: G.-D. Hong, Z. L. Lim, arXiv:2401.01137): "we prove an asymptotic formula for the number of the three term rational function progressions of the form $x,x+F(y),x+G(y)$ in subsets of $\mathbb{F}_p$. … This answers a question of Bourgain and Chang."
- Type: question
- Area: additive combinatorics
- Source of text: secondary
- First impression: niche. Status: **SOLVED** (2024). 72 hours: no.

### MEM-028  Bourgain's 2010 suggestion: power Fourier decay of multiplicative convolutions
- Paper: J. Bourgain, "The discretized sum-product and projection theorems", J. Anal. Math. 112 (2010) 193–236 (presumably the 2010 source; not verified).
- Location: original not read.
- Quote (secondary: T. Orponen, N. de Saxcé, P. Shmerkin, arXiv:2309.03068): "Then, the multiplicative convolution of the measures $μ_{1},\ldots,μ_{n}$ has power Fourier decay … This verifies a suggestion of Bourgain from 2010."
- Type: "suggestion"
- Area: harmonic analysis / sum-product
- Source of text: secondary
- First impression: settled. Status: **SOLVED** (2023). 72 hours: no.

### MEM-029  Rudin's problem: uniformly bounded homogeneous orthonormal bases of H^2(∂B_d)
- Paper: Rudin's problem; Bourgain answered d = 2, 3 (Bourgain's paper not identified here).
- Location: n/a.
- Quote (secondary: P. Wang, F. Zhang, Z. Zhu, arXiv:2610.29946): "Rudin's problem asks whether, in the unit ball of $\mathbb C^d$ with $d\ge2$ fixed, the Hardy space $H^2(\partial\mathbb B_d)$ admits a uniformly bounded orthonormal basis consisting of homogeneous holomorphic polynomials. For $d=2$ and $d=3$ the answer is due to Bourgain, but the general-dimensional case has remained open."
- Type: problem (Rudin's, not Bourgain's)
- Area: complex analysis
- Source of text: secondary
- First impression: settled. Status: **SOLVED** for every fixed d (Oct 2026, unrefereed). 72 hours: no.

### MEM-030  Full-dimensional KAM tori for NLS; polynomially decaying actions
- Paper: J. Bourgain, "On invariant tori of full dimension for 1D periodic NLS", J. Funct. Anal. 229 (2005) 62–94; J. Bourgain, Russian Math. Surveys 59 (2004) 231–246.
- Location: original not read.
- Quote (secondary: H. Cong, X. Wu, Y. Wu, arXiv:2106.13160): "This result confirms a conjecture by Bourgain [J. Funct. Anal. 229 (2005), no. 1, 62-94]." Secondary (Z. Tong, Y. Li, arXiv:2405.01864): "As a direct application, we provide a positive answer to Bourgain's conjecture: full-dimensional invariant tori for 1D nonlinear Schrödinger equations do exist." Secondary (Tong–Li, arXiv:2610.22072): "This advances the study of the polynomial-decay problem identified by Kuksin as a main open problem in KAM theory for one-dimensional Hamiltonian PDEs …"
- Type: conjecture
- Area: Hamiltonian PDE / KAM
- Source of text: secondary
- First impression: settled for the main conjecture. Status: **SOLVED**. The polynomial-decay problem (Kuksin's; Bourgain discussed a related question) is **PARTIAL** (nonpersistence results, Oct 2026). 72 hours: no.

### MEM-031  Bourgain's conjectured optimal Nekhoroshev-type stability time
- Paper: cited as [B04] in arXiv:2512.16299 (Bourgain 2004; exact paper not identified here).
- Location: original not read.
- Quote (secondary: B. Yu, Y. Li, arXiv:2512.16299): "Under Gevrey class regularity assumptions, we achieve the stability times matching Bourgain's conjectured optimal stability time in \cite{B04}."
- Type: conjecture
- Area: Hamiltonian PDE
- Source of text: secondary
- First impression: niche/technical. Status: **PARTIAL** (matched in a non-local model under Gevrey regularity). 72 hours: no.

### MEM-032  Bourgain's diffusion-bound problem for the nonlinear Anderson model
- Paper: J. Bourgain, Illinois J. Math. 50 (2006) 183–188 (as cited).
- Location: original not read.
- Quote (secondary: H. Cong, Y. Shi, arXiv:2008.10171): "This gives a resolution to the problem of Bourgain (Illinois J. Math. 50: 183--188, 2006.) on diffusion bound for nonlinear disordered systems."
- Type: problem
- Area: mathematical physics
- Source of text: secondary
- First impression: niche. Status: **SOLVED** (2020). 72 hours: no.

### MEM-033  Bourgain's problem on quantitative Green's function estimates for lattice quasi-periodic operators
- Paper: cited as [Bou00] in arXiv:2209.03808 (not identified here).
- Location: original not read.
- Quote (secondary: H. Cao, Y. Shi, Z. Zhang, arXiv:2209.03808): "we prove both the arithmetic version of Anderson localization and the $(\frac 12-)$-Hölder continuity of the integrated density of states (IDS) for such QP Schrödinger operators. This gives an affirmative answer to Bourgain's problem in\cite{Bou00}."
- Type: problem
- Area: spectral theory
- Source of text: secondary
- First impression: niche. Status: **SOLVED** (2022). 72 hours: no.

### MEM-034  Bourgain–Bulut: optimal mass threshold for focusing Gibbs measures on the disc
- Paper: J. Bourgain, A. Bulut (2014; likely "Almost sure global well-posedness for the radial NLS on the unit ball I: the 2D case"; not verified).
- Location: original not read.
- Quote (secondary: T. Oh, P. Sosoe, L. Tolomeo, arXiv:1709.02045): "The proof also applies to the two-dimensional radial problem posed on the unit disc. In this case, we answer a question posed by Bourgain and Bulut (2014) on the optimal mass threshold."
- Type: question
- Area: dispersive PDE / probability
- Source of text: secondary
- First impression: niche. Status: **SOLVED**. 72 hours: no.

### MEM-035  Bourgain–Kontorovich local-global conjecture for thin orbits
- Paper: J. Bourgain, A. Kontorovich, "On the local-global conjecture for integral Apollonian gaskets", Invent. Math. 196 (2014) 589–650; general formulation in A. Kontorovich, "Applications of thin orbits", arXiv:1606.06325.
- Location: original not read.
- Quote (secondary: Kontorovich, arXiv:1606.06325): "The third lecture reformulates these in terms of the aforementioned thin orbits, and shows how all three would follow from a single "Local-Global" Conjecture of Bourgain and the author."
- Type: conjecture
- Area: number theory / thin groups
- Source of text: secondary
- First impression: famous in its area. Status: **DISPROVED** in the Apollonian case (S. Haag, C. Kertzer, J. Rickards, K. Stange, "The local-global conjecture for Apollonian circle packings is false", arXiv:2307.02749, Annals 2024: reciprocity obstructions), so the general form needs reformulation. Bourgain–Kontorovich density-one results stand. 72 hours: no.

### MEM-036  Decoupling for the moment curve (raised by Bourgain and Demeter)
- Paper: Bourgain–Demeter decoupling papers (2014–15).
- Location: n/a.
- Quote (secondary: L. Guth in "Remembering Jean Bourgain", Notices AMS 68 (2021)): "That fall I was thinking about a problem Jean and Ciprian had raised about decoupling for the moment curve, which was connected to Vinogradov’s mean value conjecture in number theory."
- Type: problem
- Area: harmonic analysis / number theory
- Source of text: secondary (Notices)
- First impression: settled. Status: **SOLVED** (Bourgain–Demeter–Guth, Ann. of Math. 2016). 72 hours: no.

### MEM-037  Bourgain's L^1 question for L^2-normalized exponential sums (idempotent polynomials)
- Paper: J. Bourgain, "On the spectral type of Ornstein's class one transformations", Israel J. Math. 84 (1993) 53–63.
- Location: see PROTOCOL.
- Quote: see PROTOCOL (exists ε>0 with ‖ |S|^{-1/2} Σ_{j∈S} e(jθ) ‖_{L^1[0,1]} ≤ 1−ε). Secondary pointer: C. Aistleitner, arXiv:1211.4640, "On a problem of Bourgain concerning the $L^1$-norm of exponential sums" (Math. Z. 2013). Related claims by el H. el Abdalaoui (arXiv:1508.06439, 2210.15480) were noted but not assessed.
- Type: problem
- Area: harmonic analysis / ergodic theory
- Source of text: PROTOCOL plus arXiv abstracts
- First impression: **EXCLUDED-OWNER — do not attack.**

---

## 4. Candidates for a 72-hour attack (plausibly open and attackable)

1. **MEM-001 (points in thin strips).** Bourgain's oral problem: N points in [0,1]^2 with O(1) of them in every 1/N-neighbourhood of a line? It is open (best known O(log N/log log N), Carbery 2009, with no improvement as of Demeter–Zhang 2024). It is elementary, finite, and suited to computer search. Partial results (lower bounds for structured classes, or a construction beating the random bound) are realistic. Caveat: no written Bourgain source; the source is the Varjú memorial text.
2. **MEM-002 (BDFKK, M=4, i.e. m=3).** Prove |A+B| ≥ (|A||B|)^{log7/(2log4)} for A, B ⊂ {0,1,2,3}^d, equivalently the max-convolution inequality for length-4 nonincreasing sequences. It is explicitly conjectured in a Bourgain paper. The geometric-block case is now done for all m (Hosle 2026), and what remains is a finite-dimensional inequality suited to case analysis plus interval arithmetic. Owner-adjacent; coordinate first.
3. **MEM-007 (sums–differences exponents).** Improve the one- or two-slope sum–difference constants (one slope: 1.82635, Farnamfar Nov 2026; Katz–Tao 11/6) or the lower-bound constructions. Bourgain's 1999 principle (α = 25/13) started this. Shannon-entropy LP certificates are checkable, and the area is actively improving through computation, so "an improved exponent" is a realistic 72-hour outcome. The many-slope limit (1.67513) is much harder.
4. **MEM-013 (Bombieri–Bourgain energies).** A power saving for J_4 on lattice circles beyond Xie–Zhang (Oct 2026), or exact numerics on the true order. It is precise and testable; it needs Bombieri–Bourgain's exact conjectured bound first.
5. **MEM-020 (Erdős similarity beyond three summands).** New special cases such as {2^{-2^n}}+{2^{-2^n}} or {2^{-n^2}} may be reachable by the new random-tree constructions. Caveat: the problem is Erdős's; Bourgain's role is the three-summand theorem (implicit).
6. **MEM-021 (simplices in R^3).** If the Nov 2026 planar-triangle claim holds, try tetrahedra in positive-density subsets of R^3. As a lighter task, check that the Lean statement of the planar claim matches Bourgain's question. Attribution to Bourgain is marked "(Bourgain?)" by Kovač.
7. **MEM-015 (Bourgain–Rudnick restriction).** New special cases, for example specific curved hypersurfaces or curves on T^2 and T^3. It needs the exact conjecture from GAFA 2012.

Not recommended for 72 hours despite being open: MEM-003 (skew-shift), MEM-006 (O(t^ε) growth), MEM-008 and MEM-009 (arithmetic Kakeya, Montgomery), MEM-018 (generic SU(2) gap), MEM-019 (Markoff, finite but astronomically large range).

## 5. Could not access

- Caffarelli's Fields laudation (ICM 1994 Proceedings; *Fields Medallists' Lectures*): paywalled. An unauthorized copy appeared in search results and was not used.
- Bull. AMS 58(2) "Selected mathematical reviews" (bull/1737): publisher bot-check blocked direct download; the other Bull. AMS articles were read through doi viewers.
- Original texts of Bourgain's "Problems in Hamiltonian PDE's" (GAFA2000), LNM 1469 (1991), GAFA 1999 Kakeya, Israel J. Math. 1986 and 1987, Amer. J. Math. 1986, Proc. AMS 1980, Mem. AMS 1985, IMRN 1993/2015, GAFA 2012, Invent. Math. 2008: all paywalled or not fetched. Quotes for these are secondary and marked as such. The BDFKK paper was read in full (arXiv).
- MathOverflow site search for the attribution phrases returned nothing usable; the arXiv API and web search were used instead.
- No biographical memoir (academy style) was found online.
