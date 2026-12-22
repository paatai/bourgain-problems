# status_PDE.md -- STATUS verification for the PDE / spectral theory / mathematical physics batch

Checked 2026-12-05 (STATUS role, prompts/STATUS_BATCH.md). Input: /agent/work/status_lists/PDE.md (88 problems).
Problem numbers P### and source IDs are those of CATALOG.md.

Conventions.
- Verdicts: SOLVED | PARTIALLY SOLVED | STILL OPEN | UNCLEAR | EXCLUDED-OWNER.
- "(claimed)" marks a result that so far exists only in an unrefereed preprint, mostly from 2025-2026. Verify it before relying on it.
- "Searches done":
  - `arXiv:` = arXiv API query, verbatim (search_query syntax), with the hit count in parentheses.
  - `web:` = general web search; the key terms are listed.
  - `full text:` = a document actually read. Local copies are under /agent/work/status_pde/ (pdf/, ihes/, q/).
- Quotes are verbatim from the full text or the arXiv abstract. Math is transcribed from pdftotext, so symbols may be normalized.
- "Worker's note" = my own derivation, not a literature claim. Audit it before use.
- Attackability (1-5) is given only for STILL OPEN / PARTIALLY SOLVED. It measures how precise, checkable, and plausibly attackable (a genuinely new partial result in about 30 hours) the problem is. It is not a measure of importance.
- Deep-status pointers: P212 and P213 reuse targets/bb-singular/STATUS.md.
- Counts:

| Verdict | Count |
|---|---|
| SOLVED | 30 (several claimed or negative; see table) |
| PARTIALLY SOLVED | 21 |
| STILL OPEN | 31 |
| UNCLEAR | 5 |
| EXCLUDED-OWNER | 1 |
| Total | 88 |

## Summary

| Problem # | short name | verdict | key citation | attackability |
|---|---|---|---|---|
| P104 | Carleson's pointwise convergence problem, n >= 2 | SOLVED (up to the endpoint) | Du-Zhang, Ann. of Math. 189 (2019) (arXiv:1805.02775); Bourgain, J. Anal. Math. 130 (2016) (arXiv:1609.05744) | n/a |
| P107 | L^2 LWP of quadratic NLS (\|u\|^2) on T^2 | SOLVED | Liu-Oh arXiv:2203.15389 (2022) | n/a |
| P108 | Global well-posedness for fractional-s data, periodic NLS | SOLVED | I-method (CKSTT); De Silva-Pavlovic-Staffilani-Tzirakis, DCDS 19 (2007); Herr-Kwak, Forum Math. Pi 12 (2024) e14 | n/a |
| P111 | Large eigenfunctions generic under integrable perturbations of flat T^2 | SOLVED (integrable reading) | Toth-Zelditch, Duke Math. J. 111 (2002) (math-ph/0002038); Ann. Henri Poincare 4 (2003) (math/0208045) | n/a |
| P115 | Rank-one transformations with a.c. spectrum (Banach's problem) | EXCLUDED-OWNER | -- | -- |
| P118 | Negative Sobolev indices for 2D invariant measures | SOLVED | Bourgain, Comm. Math. Phys. 176 (1996) | n/a |
| P120 | Quasi-periodic solutions of NLW in dimension >= 2 | SOLVED | Bourgain, Ann. of Math. Studies 158 (2005); Berti-Bolle, Nonlinearity 25 (2012) | n/a |
| P122 | Exponential H^s growth bound: true behaviour? | PARTIALLY SOLVED | Bourgain, IMRN 1996 (polynomial bounds); CKSTT, Invent. Math. 181 (2010) | 2 |
| P123 | Gibbs measure for 2D focusing cubic NLS | SOLVED (negative) | Brydges-Slade, Comm. Math. Phys. 182 (1996) | n/a |
| P124 | Lyapunov-Schmidt method for the 2D QP problem | SOLVED | Bourgain, Ann. of Math. 148 (1998) | n/a |
| P125 | KAM stability of KdV solutions | SOLVED | Kuksin (2000); Kappeler-Poschel, KdV & KAM (2003) | n/a |
| P129 | Gelfand: local quasi-invariance of the free Gaussian measure, focusing 1D NLS, p > 6 | PARTIALLY SOLVED | Planchon-Tzvetkov-Visciglia, Math. Ann. 378 (2020) (arXiv:1810.00526); Knezevitch arXiv:2502.17094, 2506.12582 | 4 |
| P130 | Almost-periodic solutions / KAM tori under realistic decay | PARTIALLY SOLVED | Biasco-Massetti-Procesi arXiv:2106.00499; Biasco-Corsi-Gentile-Procesi arXiv:2412.02648; Tong-Li arXiv:2610.22072 | 2 |
| P131 | KAM persistence for finitely differentiable nonlinearities | SOLVED | Berti-Bolle, JEMS 15 (2013) (arXiv:1012.1427) | n/a |
| P135 | Problems in the Gross-Pitaevskii paper (JMPA 1997) | UNCLEAR | Oh-Okamoto-Tolomeo arXiv:2009.03251; context: Deng-Nahmod-Yue arXiv:2101.11100 | n/a |
| P136 | Nekhoroshev-type stability for Hamiltonian PDE under convexity | PARTIALLY SOLVED | Bambusi, Math. Z. 230 (1999); Pöschel, Nonlinearity 12 (1999); Faou-Grebert, Anal. PDE 6 (2013); Bernier-Camps-Grebert-Wang arXiv:2310.16476 | 2 |
| P137 | GWP for defocusing energy-critical NLS in 3D and 4D | SOLVED | CKSTT, Ann. of Math. 167 (2008); Ryckman-Visan, Amer. J. Math. 129 (2007) | n/a |
| P138 | Invariant measures on smooth phase spaces | PARTIALLY SOLVED | Kuksin-Shirikyan; Sy arXiv:1905.03866 | 2 |
| P139 | Normalization of the Gibbs measure and dynamics on its support | PARTIALLY SOLVED | Deng-Nahmod-Yue (2D, all odd powers); Bringmann-Deng-Nahmod-Yue (3D cubic NLW); Oh-Sosoe-Tolomeo (1D focusing quintic); 3D cubic NLS open | 1 |
| P141 | Invariant tori filling a set of positive Gibbs measure | STILL OPEN | none found (arXiv:2412.02648 concerns Gevrey data, not Gibbs) | 1 |
| P142 | Quasi-periodic solutions of NLS in D > 2 | SOLVED | Bourgain, Ann. of Math. Studies 158 (2005); Eliasson-Kuksin, Ann. of Math. 172 (2010) | n/a |
| P143 | Open problems in "Global solutions of NLS" (AMS Colloq. 46, 1999) | UNCLEAR | book not accessed | n/a |
| P147 | Bourgain's three comments (LMP 2000) on Holder IDS / Green's functions | PARTIALLY SOLVED | Cao-Shi-Zhang arXiv:2209.03808; Goldstein-Schlag GAFA 18 (2008); Hadj Amor, C. R. Math. 343 (2006); Ge-You-Zhao arXiv:2009.08004 | 2 |
| P150 | Other PDEs via Hamiltonian perturbations of non-resonant linear systems | UNCLEAR | zbMATH review only; vague | n/a |
| P151 | Unbounded H^s orbits / true growth for cubic NLS on T^2 | PARTIALLY SOLVED | CKSTT 2010; Guardia-Kaloshin JEMS 2015; X. Chen arXiv:2611.24906 (claimed) | 1 |
| P152 | Subpolynomial growth conjecture | STILL OPEN | X. Chen arXiv:2611.24906 (2026) | 1 |
| P153 | GWP/scattering for defocusing energy-supercritical NLS and NLW | SOLVED (negative) | Merle-Raphael-Rodnianski-Szeftel arXiv:1912.11005; Buck-Carballeira-Gomez-Serrano-Shi arXiv:2609.23685; Shao-Wei-Zhang arXiv:2405.19674, 2610.19757 | n/a |
| P154 | Improve the self-similar lower bound on the blow-up rate | SOLVED (claimed) | Kwak-Kwon arXiv:2602.21968 (2026) | n/a |
| P155 | Nonperturbative localization for T^d shifts, d arbitrary | SOLVED | Bourgain, Ann. of Math. Studies 158 (2005) (as stated in Goldstein-Schlag-Voda arXiv:1610.00380) | n/a |
| P156 | Better IDS regularity for Z^2 QP / skew-shift models | PARTIALLY SOLVED | Cao-Shi-Zhang arXiv:2303.01071, 2603.07180; W. Liu arXiv:2007.00578; K. Tao arXiv:1712.07900 | 1 |
| P161 | Direct proof of the dual div-estimate for d > 2 | STILL OPEN | Arsenio arXiv:2608.04237 (2026); Van Schaftingen JEMS 15 (2013) | 2 |
| P162 | Subpower growth for smooth potentials random in time | STILL OPEN; revised 22 December 2026: SOLVED | Bourgain, J. Anal. Math. 77 (1999), Proposition 1; Delort, IMRN 2010, Theorem 1.1 | n/a |
| P163 | "Nonlinear analogues?" | UNCLEAR | too vague | n/a |
| P164 | Ergodic properties of Gibbs measures | STILL OPEN | none found; openness stated in Ammari-Rout-Sohinger arXiv:2412.05354; recurrence only (Sy arXiv:1905.03866) | 1 |
| P165 | Invariant measures on the line (infinite volume) | PARTIALLY SOLVED | Bourgain CMP 210 (2000); Tolomeo-Weber arXiv:2306.07697 (focusing); Bringmann-Staffilani arXiv:2505.22478; Forlano-Killip-Visan arXiv:2401.04292 | 2 |
| P178 | BBM IHES Open Problem 1: L^1 bound on Jacobians | STILL OPEN | Bourgain-Brezis-Mironescu, Publ. Math. IHES 99 (2004) | 2 |
| P179 | BBM IHES Open Problem 2: W^{1,3/2} bound and compactness | PARTIALLY SOLVED | Bethuel-Orlandi-Smets, C. R. Acad. Sci. Paris 337 (2003) | 3 |
| P180 | BBM IHES Open Problem 3: weak Jacobian bound | SOLVED | Bethuel-Orlandi-Smets, C. R. Acad. Sci. Paris 337 (2003) 381-385 | n/a |
| P182 | BBM IHES Section 9 conjecture: Proposition 1 for q = 3 | SOLVED | Bethuel-Orlandi-Smets 2003 | n/a |
| P183 | Lipschitz IDS for Anderson-Bernoulli at small disorder | PARTIALLY SOLVED | Bourgain, J. Anal. Math. 117 (2012); Bourgain, GAFA 24 (2014) (arXiv:1307.6867) | 2 |
| P184 | Point spectrum near the edge, lattice Anderson-Bernoulli, every d | SOLVED (d >= 4 claimed) | Ding-Smart, Invent. Math. 219 (2020); Li-Zhang (d = 3); Li-Liu-Zhang arXiv:2609.30209 | n/a |
| P185 | Skew-shift: positive Lyapunov exponent and localization at all couplings | STILL OPEN | Wang-Peng-Piao arXiv:2606.23316 (2026, large coupling only) | 1 |
| P186 | Localization under Gevrey regularity | SOLVED | Klein, J. Funct. Anal. 218 (2005) | n/a |
| P187 | Cantor spectrum for the almost Mathieu operator | SOLVED | Avila-Jitomirskaya, Ann. of Math. 170 (2009) | n/a |
| P188 | Extension of Theorem 3.5 beyond d = 2 (QP localization on Z^d) | SOLVED | Bourgain, GAFA 17 (2007) | n/a |
| P189 | Random discrete NLS: nonlinear localization vs diffusion | STILL OPEN | Liu-Wang arXiv:2201.00173; Shi-Wang arXiv:2405.17513 | 1 |
| P190 | KAM persistence for perturbations of KP-II (D >= 2) | STILL OPEN | none found | 2 |
| P191 | Bourgain's optimal Nekhoroshev-type stability time | PARTIALLY SOLVED | Bernier-Camps-Grebert-Wang arXiv:2310.16476; Yu-Li arXiv:2512.16299 | 2 |
| P192 | Is the spectrum of the Chapter 15 (skew-shift) model an interval? | STILL OPEN | Kruger, MMNP 5 (2010); Damanik-Strungaru arXiv:2608.28917; K. Tao arXiv:1712.07900 | 2 |
| P198 | Full-dimensional KAM tori for NLS | SOLVED | Cong-Wu-Wu arXiv:2106.13160; Tong-Li arXiv:2405.01864 | n/a |
| P199 | Diffusion bound for the nonlinear Anderson model | SOLVED | Cong-Shi arXiv:2008.10171 | n/a |
| P210 | BB JEMS Open Problem 2: bounded primitives in critical W^{s,p} | PARTIALLY SOLVED | Bousquet-Russ-Wang-Yung arXiv:1709.01762; Arsenio arXiv:2609.33876; Dai et al. arXiv:2608.07845 | 2 |
| P211 | BB JEMS Open Problem 1: Lorentz L^{3/2,1} | SOLVED | Hernandez-Spector arXiv:2008.05639; Goodman-Hernandez-Spector arXiv:2606.12891 | n/a |
| P212 | Minimal number r(n) of singular matrices (BB JEMS Open Problem 3) | STILL OPEN | deep status (targets/bb-singular/STATUS.md); Van Schaftingen JEMS 15 (2013) Section 6.3.5 | 5 |
| P213 | When is a matrix subspace generated by its singular elements? (BB JEMS Open Problem 4) | STILL OPEN | deep status; de Seguins Pazzis, Trans. AMS 365 (2013) | 4 |
| P214 | Klainerman's conjecture: wave maps into hyperbolic targets | SOLVED | Sterbenz-Tataru, CMP 298 (2010); Krieger-Schlag (2012); Tao (2008-09) | n/a |
| P218 | Almost-periodic solutions for nonlinear random Schrodinger | STILL OPEN | Liu-Wang arXiv:2201.00173 | 1 |
| P245 | Restriction lower bound on segments of irrational geodesics, T^2 | SOLVED (negative; worker's note) | elementary two-term counterexample (this file) | n/a |
| P246 | Bourgain-Rudnick: a fixed hypersurface on infinitely many nodal sets | PARTIALLY SOLVED | Toth-Zelditch, J. Differential Geom. 117 (2021); Wu-Xiao arXiv:2610.23836 (claimed) | 2 |
| P257 | Total curvature of nodal sets on real-analytic surfaces | STILL OPEN | Bourgain-Rudnick arXiv:1003.1743 (source); nothing later found | 3 |
| P262 | A.c. Furstenberg measure for Anderson-Bernoulli at small lambda | PARTIALLY SOLVED | Bourgain arXiv:1307.6867 (special lambda); Kittle arXiv:2305.05757 (criterion) | 4 |
| P263 | Uniform high-frequency contraction for the A-B cocycle measure | STILL OPEN | Bourgain arXiv:1101.2148 (source) | 1 |
| P271 | SU(d) spectral-gap method for other simple Lie groups | SOLVED | Benoist-de Saxce, Invent. Math. 205 (2016) | n/a |
| P284 | Continuity of the IDS, continuum ergodic operators, d >= 4 | STILL OPEN | Bourgain-Klein, Invent. Math. 194 (2013) | 1 |
| P294 | Varju's bounded-generation constant 10^13 (72 after a check mod 384) | STILL OPEN | appendix to Bourgain-Kontorovich (source) | 4 |
| P302 | Lipschitz dependence of the propagator on rough potentials, other manifolds | STILL OPEN | Bourgain-Burq-Zworski (source); Kerdelhué arXiv:1312.4480 | 4 |
| P308 | Polynomial-in-W lower bound for strip Lyapunov exponents | STILL OPEN | Binder-Goldstein-Voda arXiv:1408.0538 | 1 |
| P309 | Localization length O(W^2) for 1D random band matrices | SOLVED (claimed) | Drogin arXiv:2508.05802; Yau-Yin arXiv:2501.01718; Erdos-Riabov arXiv:2506.06441 | n/a |
| P311 | Restricted spectral gap for A-B transfer matrices without arithmetic assumptions | STILL OPEN | Bourgain arXiv:1307.6867 (source) | 1 |
| P313 | Lifespan of smooth solutions of 3D Euler | SOLVED (claimed, negative) | F. Zheng arXiv:2610.02509 (Oct 2026 exposition of a Sept 2026 manuscript) | n/a |
| P317 | Optimal Pleijel constant 2/pi (Polterovich) | STILL OPEN | Bourgain, IMRN 2015; Steinerberger, Ann. Henri Poincare 15 (2014) | 2 |
| P318 | Faber-Krahn-type improvements for nodal counts of random models | STILL OPEN | Eriksson, 15 December 2026 (upper bound 0.18856, working paper); Beliaev-McAuley-Muirhead 2020 (0.2251, after Swerling 1962) | 1 |
| P319 | Poisson eigenvalue statistics for A-B at all small coupling | STILL OPEN | Bourgain arXiv:1308.4562 (special lambda only) | 1 |
| P322 | Minami-type estimate for 1D A-B at small disorder | STILL OPEN | Bourgain arXiv:1308.4905 (source) | 1 |
| P323 | Optimal L^2 cutoff for focusing mass-critical Gibbs measures | SOLVED | Oh-Sosoe-Tolomeo, Invent. Math. 227 (2022) (arXiv:1709.02045); Xian arXiv:2204.09561 | n/a |
| P334 | Positive Lyapunov exponents at intermediate coupling, expanding base | PARTIALLY SOLVED | Avila-Damanik-Zhang arXiv:2011.10146 | 3 |
| P350 | Thin continued-fraction semigroups: spectral gap uniform in the alphabet | STILL OPEN | Calderon-Magee arXiv:2303.17950 | 2 |
| P355 | Hyperbolic Strichartz on irrational tori: constants and epsilon-removal | PARTIALLY SOLVED | Basakoglu-Wang arXiv:2510.03211 (epsilon-removal); Liu-Zheng arXiv:2604.00403 | 3 |
| P382 | Uniform exponential mixing (Oh-Winter) for arbitrary moduli | STILL OPEN | Sarkar arXiv:1903.00825 | 3 |
| P399 | Zworski's essential spectral gap conjecture | STILL OPEN | Bourgain-Dyatlov, Ann. of Math. 187 (2018); Cohen-Dyatlov arXiv:2609.30261 | 1 |
| P400 | Jakobson-Naud conjecture: gap (1-delta)/2 | STILL OPEN | Calderon-Magee-Naud arXiv:2407.21506 (random surfaces only) | 1 |
| P401 | Resonances near Re s = 1/2 for generic finite-area surfaces | STILL OPEN | Kelmer, IMRN 2015 (average distance); single resonances: source only | 1 |
| P402 | Kleinian-group extension of the Fourier-dimension / gap results | PARTIALLY SOLVED | Backus-Leng-Tao, Anal. PDE 18 (2025); Baker-Khalil-Sahlsten arXiv:2407.16699; Li-Naud-Pan, Duke Math. J. 170 (2021); Cohen arXiv:2305.05022; Jin-Zhang-Zhang arXiv:2601.19663 | 1 |
| P411 | QP analogue of multi-particle decoupling localization | STILL OPEN | source | 1 |
| P412 | FIKS conjecture (interaction-induced delocalization, AMO) | PARTIALLY SOLVED | source paper + BJK companion (as reported there) | 1 |
| P413 | Localization at excluded energies inside the non-interacting spectrum | STILL OPEN | source | 1 |
| P422 | Galilean boost: more examples; functional set-up for singular drifts | UNCLEAR | programmatic | n/a |
| P423 | Euler: L^2 non-continuity and L^p-vorticity well-posedness | PARTIALLY SOLVED; revised 22 December 2026: SOLVED (claimed; negative, dimension 2) | Choi arXiv:2610.37653; Hou-Qin-Song-Zhang arXiv:2610.40553; Bruè-Colombo-Kumar, Duke Math. J. 175 (2026) | n/a |

---

## Entries

### P104 Carleson's problem in dimension n >= 2 (ZB-038, AX1-067, AX3-042) -- STATUS: SOLVED (up to the endpoint)
- Evidence:
  - Necessity: Bourgain, "A note on the Schrodinger maximal function", J. Anal. Math. 130 (2016) (arXiv:1609.05744). Convergence a.e. for all f in H^s fails if s < n/(2(n+1)).
  - Sufficiency: Du-Guth-Li, Ann. of Math. 186 (2017) (arXiv:1612.08946) for n = 2, and Du-Zhang, Ann. of Math. 189 (2019) (arXiv:1805.02775) for all n. Both prove a.e. convergence for s > n/(2(n+1)).
  - So the sharp exponent is n/(2(n+1)).
- What remains: the endpoint s = n/(2(n+1)) (not asked in the sources).
- Searches done:
  - arXiv: `abs:"pointwise convergence" AND (abs:Schrödinger OR abs:Schrodinger) AND (abs:"endpoint" ...)` (17); `ti:"pointwise convergence" AND ti:"Schrodinger"` (1); `abs:"Schrodinger maximal" AND abs:"endpoint"` (0).
  - web: Carleson problem sharp exponent Du-Zhang.
  - Found Fenves-Tan arXiv:2609.32090 (periodic analogue; not the Euclidean question).

### P107 Bourgain's 1993 problem: L^2 LWP of quadratic NLS on T^2 (LD-032) -- STATUS: SOLVED
- Evidence: Liu-Oh, arXiv:2203.15389 (2022), abstract: "we prove local well-posedness of the quadratic NLS in $L^2(\mathbb{T}^2)$, thus resolving an open problem of thirty years since Bourgain (1993). In view of ill-posedness in negative Sobolev spaces, this result is sharp." The nonlinearity is \|u\|^2.
- Searches done: arXiv `id:2203.15389,...` (ids1 batch, abstract checked); catalog attribution LD-032.

### P108 Global wellposedness for fractional-s data, periodic NLS (ZB-045) -- STATUS: SOLVED
- Evidence:
  - The quote (GAFA 1993) is: "no global results are obtained here for initial data φ ∈ H^s with fractional s. To achieve this in one of the main open problems."
  - Global results below the energy space now exist:
    - Bourgain's high-low method (IMRN 1998) and the I-method of Colliander-Keel-Staffilani-Takaoka-Tao (2002 onward).
    - On tori: De Silva-Pavlovic-Staffilani-Tzirakis, DCDS 19 (2007) (1D quintic for s > 4/9, 2D cubic for s > 2/3).
    - Herr-Kwak, Forum Math. Pi 12 (2024) e14 (arXiv:2309.14275): "global existence of solutions to the cubic (mass-critical) nonlinear Schrödinger equation in $H^s(\mathbb{T}^2)$ for any $s>0$ and data which is small in the critical norm."
- What remains (beyond the question asked): large-data GWP for every s > 0 on T^2.
- Searches done: arXiv id lookup 2309.14275 (ids2); web: I-method periodic NLS global well-posedness below energy.

### P111 Genericity of large eigenfunctions under integrable perturbations (ZB-049) -- STATUS: SOLVED (integrable reading)
- Evidence:
  - Source (IHES/M/93/49, read in full text): "The creation of eigenfunctions with larger L∞-norm is probably generic for such perturbations (at least for tori)." "Such perturbations" are revolution-type (integrable) perturbations of the flat T^2.
  - Toth-Zelditch, "Riemannian manifolds with uniformly bounded eigenfunctions", Duke Math. J. 111 (2002) (math-ph/0002038). If a quantum completely integrable Laplacian has a uniformly bounded orthonormal basis of joint eigenfunctions, the manifold is a flat torus. So every non-flat integrable perturbation creates eigenfunctions with unbounded L∞ norms, which is stronger than "generic".
  - Toth-Zelditch, Ann. Henri Poincare 4 (2003) (math/0208045) give quantitative L^p growth.
- What remains: "generic" was never defined. The non-integrable reading (generic metric perturbations) is not settled. It is not clearly Bourgain's question.
- Searches done: arXiv `abs:"uniformly bounded eigenfunctions" OR (au:Toth AND au:Zelditch AND abs:"integrable")` (4); full text of IHES M/93/49.

### P115 Rank-one transformations with absolutely continuous spectrum (ZB-039) -- STATUS: EXCLUDED-OWNER
- This is the parent of the owner-reserved L^1 question from Bourgain, "On the spectral type of Ornstein's class one transformations", Israel J. Math. 84 (1993). Not investigated, per STATUS_BATCH.md.

### P118 Negative Sobolev indices for 2D invariant measures (ZB-050) -- STATUS: SOLVED
- Evidence: Bourgain, "Invariant measures for the 2D-defocusing nonlinear Schrödinger equation", Comm. Math. Phys. 176 (1996) 421-445. It proves well-posedness of the Wick-ordered cubic NLS on T^2 on the support of the Gibbs measure (in H^{0-}, i.e. negative Sobolev indices) and invariance of that measure. Deng-Nahmod-Yue (2D, all odd powers) build on it.
- Searches done: known reference (also cited in arXiv:2101.11100, full text read); web: Bourgain invariant measures 2D defocusing NLS Wick ordered.

### P120 Quasi-periodic solutions of NLW in space dimension >= 2 (ZB-058) -- STATUS: SOLVED
- Evidence:
  - Bourgain, "Green's function estimates for lattice Schrödinger operators and applications", Ann. of Math. Studies 158 (2005). Its chapters on NLW construct quasi-periodic solutions in higher dimension.
  - Berti-Bolle, "Sobolev quasi-periodic solutions of multidimensional wave equations with a multiplicative potential", Nonlinearity 25 (2012).
- Searches done: web: quasi-periodic solutions nonlinear wave equation higher dimension Berti Bolle; known references.

### P122 Is exponential growth of higher Sobolev norms the true behaviour? (PL-011, ZB-051) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - The exponential bound C^{\|t\|} was shown to be crude in many cases. Polynomial bounds hold: Bourgain, IMRN 1996 ("On the growth in time of higher Sobolev norms of smooth solutions of Hamiltonian PDE"); Staffilani, Duke Math. J. 86 (1997); later work, e.g. Planchon-Tzvetkov-Visciglia on T^2.
  - Lower-bound constructions: CKSTT, Invent. Math. 181 (2010) (arbitrarily large finite growth); Guardia-Kaloshin, JEMS 17 (2015).
  - Unbounded orbits are claimed on the square T^2 in X. Chen arXiv:2611.24906 (2026; see P151).
- What remains: the true (optimal) growth rate. The gap between the known polynomial upper bounds and the (arbitrarily slow) known growth is wide.
- Searches done: arXiv `abs:"unbounded" AND abs:"Sobolev" AND abs:"cubic" AND abs:"torus"` (2); `abs:"growth of Sobolev norms" AND abs:"polynomial" AND (abs:"T^2" OR ...)` (2); ids1 batch (2611.24906, 2609.24930).
- Attackability: 2. Improving polynomial exponents for a specific model is precise, but heavily studied.

### P123 Gibbs measure for the 2D focusing cubic NLS (PL-012, ZB-052) -- STATUS: SOLVED (negative)
- Evidence: Brydges-Slade, "Statistical mechanics of the 2-dimensional focusing nonlinear Schrödinger equation", Comm. Math. Phys. 182 (1996). The natural focusing Phi^4_2-type measure with Wick-ordered L^2 cutoff cannot be normalized, which is the obstruction Bourgain anticipated (critical p = 4). Oh-Seong-Tolomeo (2020 preprint, log-correlated fields) revisit the non-normalizability.
- Searches done: full text of the source (IHES M/95/13, lines 250-260 read); web: focusing Gibbs measure two dimensions non-normalizability Brydges Slade.

### P124 Lyapunov-Schmidt method for the 2D quasi-periodic problem (PL-013) -- STATUS: SOLVED
- Evidence: the source's own "Added in Proof" points to Bourgain, "Quasi-periodic solutions of Hamiltonian perturbations of 2D linear Schrödinger equations", Ann. of Math. 148 (1998).
- Searches done: arXiv `abs:"Lyapunov-Schmidt" AND abs:"quasi-periodic" AND (abs:Schrödinger OR ...)` (1, unrelated); source text.

### P125 KAM stability of KdV solutions under Hamiltonian perturbations (ZB-059) -- STATUS: SOLVED
- Evidence: Kuksin, "Analysis of Hamiltonian PDEs" (Oxford, 2000), KAM for finite-gap KdV solutions; Kappeler-Poschel, "KdV & KAM", Ergeb. Math. 45 (2003).
- Searches done: web: KdV KAM perturbation finite-gap tori Kuksin Kappeler Poschel; known references.

### P129 Quasi-invariance of Gaussian measures for focusing supercritical 1D NLS (Gelfand) (ZB-053) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Source (IHES M/95/13, full text): "I. Gelfand proposed th investigate this fact directly ... in 1D, one may consider the focusing equation iu_t + u_xx + u\|u\|^{p−2} = 0 with p > 6 and prove this quasi-invariance local in time." The free (Wiener) measure is mu_1 in the normalization below.
  - Planchon-Tzvetkov-Visciglia, Math. Ann. 378 (2020) (arXiv:1810.00526): "In the defocusing case, we prove global in time quasi-invariance while in the focusing case because of a blow-up obstruction we only get local in time quasi-invariance. Our results extend as well to generic odd power nonlinearities." This covers smoother Gaussian measures, not the free measure.
  - Knezevitch, AIHP C (2025) (arXiv:2502.17094): quintic, measures mu_s with covariance (1-Δ)^{-s}, full range s > 9/10. Quintic is the critical p = 6 in Gelfand's notation.
  - Knezevitch arXiv:2506.12582 (2025): odd powers >= 5, s in (s_p, 3/2], defocusing sign only. Full text checked: the equation is i∂_t u + ∂_x^2 u = \|u\|^{p−1}u.
  - Defocusing (any power) and focusing p < 6: quasi-invariance of mu_1 follows from Bourgain's invariant Gibbs measures (1994).
- What remains: the exact case asked (mu_1, focusing, p > 6, local in time) is not stated in any paper found.
- Worker's note: it plausibly follows from the sigma-finite "Gibbs" density e^{(2/p)∫\|u\|^p} dmu_1. Liouville invariance of e^{-H_N} dL_N for the Galerkin truncations is exact. On H^σ-balls (σ < 1/2, σ > 1/2 − 2/(p−2), where the local flow exists) the density is bounded above and below by e^{±CR^p}. Then pass to the limit N → ∞ using the local well-posedness approximation, as in Bourgain's argument.
- Searches done: arXiv `abs:"quasi-invariance" AND abs:"focusing"` (6); `ti:"transport of gaussian measures"` (4); `abs:"quasi-invariant" AND (abs:Schrödinger OR abs:Schrodinger) AND abs:"Gaussian"` (17); id lookups 1810.00526, 2502.17094, 2506.12582 (full text of the last).
- Attackability: 4. Precise, short, checkable; the risk is that it is folklore.

### P130 Almost-periodic solutions / KAM tori under realistic decay (ZB-062, PL-018, ZC-038, MEM-030 part) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Bourgain, J. Funct. Anal. 229 (2005): almost-periodic solutions with fast (Gevrey-type) decay.
  - Biasco-Massetti-Procesi arXiv:1903.07576, 2009.04312, 2106.00499: almost-periodic solutions with sub-exponential decay.
  - Corsi-Gentile-Procesi arXiv:2309.14276: "for most choices of potentials with polynomially decreasing Fourier coefficients, there exist almost-periodic solutions in the Gevrey class".
  - Biasco-Corsi-Gentile-Procesi arXiv:2412.02648: "an asymptotically full measure set of small-amplitude time almost-periodic solutions" for Gevrey data.
  - Negative direction: Tong-Li arXiv:2610.22072 (2026) construct multipliers for which full-dimensional tori with polynomially decaying actions do not persist near I_j = A⟨j⟩^{-M}.
- What remains: almost-periodic solutions with polynomially decaying actions (Sobolev regularity) for natural NLS. The 2026 nonpersistence result shows this is delicate.
- Searches done: arXiv `abs:"almost periodic solutions" AND (abs:"Sobolev" OR abs:"polynomial decay" OR ...)` (3); id lookups (ids2: 2412.02648, 1903.07576, 2009.04312, 2106.00499, 2309.14276); 2610.22072 abstract.
- Attackability: 2.

### P131 KAM persistence for finitely differentiable nonlinearities (PL-037) -- STATUS: SOLVED
- Evidence: Berti-Bolle, JEMS 15 (2013) (arXiv:1012.1427): "Theorem 1.1 confirms the natural conjecture about the persistence of quasi-periodic solutions for Hamiltonian PDEs into a setting of finitely many derivatives ..., stated for example by Bourgain [9], page 97."
- Searches done: catalog secondary quote verified against arXiv:1012.1427; web: KAM finitely differentiable Hamiltonian PDE Berti Bolle.

### P135 Problems mentioned in the Gross-Pitaevskii paper (ZB-075) -- STATUS: UNCLEAR
- Evidence:
  - The source (Bourgain, "Invariant measures for the Gross-Piatevskii equation", J. Math. Pures Appl. 76 (1997)) was not accessible on 5 December. Corrected 22 December 2026: a machine-read copy of the introduction was read. Its last paragraphs name three subjects: normalizability of focusing Gibbs measures and blow-up; ergodicity of the invariant Gibbs measures (P164); an invariant measure supported by smooth functions (P138).
  - Added 22 December 2026, on the first subject: Oh-Okamoto-Tolomeo, Mem. Amer. Math. Soc. 304 (2024), no. 1529, arXiv:2009.03251, Theorem 1.1, for the focusing Hartree model on T^3: the measure exists for β > 2, not for 1 < β < 2; for β = 2 only for weak coupling.
  - Context: Bourgain proved Gibbs invariance for 3D Hartree with β > 2. Deng-Nahmod-Yue, arXiv:2101.11100 (full text read), improve this to β < 1 close to 1 and write: "the case β = 0, which is the famous Gibbs measure invariance problem for the three-dimensional cubic NLS equation, still remains an outstanding open problem".
  - Bringmann treats the NLW analogue for all β > 0.
- Searches done: arXiv `(abs:"Gross-Pitaevskii" OR abs:"Hartree") AND abs:"Gibbs measure" AND (abs:"three" OR ...)` (4); full text arXiv:2101.11100.

### P136 Nekhoroshev-type stability for Hamiltonian PDE under convexity (ZB-061) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Source: "there do not seem to be satisfactory PDE counterparts of the Nekhoroshev theorem under convexity assumption".
  - Results since:
    - Bambusi-Grebert, Duke Math. J. 135 (2006) (almost global existence).
    - Faou-Grebert, Anal. PDE 6 (2013) (Nekhoroshev-type time for NLS on T^d, analytic data).
    - Bernier-Faou-Grebert (rational normal forms, 2020).
    - Bernier-Camps-Grebert-Wang arXiv:2310.16476 (Schrodinger-Poisson, Gevrey, time exp(α\|log ε\|^2/log\|log ε\|)).
    - Yu-Li arXiv:2512.16299, 2512.16332.
  - The papers in this list use non-resonance/normal forms, not Nekhoroshev convexity (steepness).
  - Corrected 22 December 2026: convexity-based theorems exist since 1999, for data close to finitely many modes: Bambusi, Math. Z. 230 (1999), 345-387, Theorem 1.1 and Pöschel, Nonlinearity 12 (1999), 1587-1600 (small solutions of the 1D NLS); Bambusi-Gérard, Math. Z. 307 (2024), article 54, arXiv:2312.02833, Theorem 2.2 (perturbed Benjamin-Ono near finite-gap tori).
- What remains (revised 22 December 2026): data not concentrated on finitely many modes, and d >= 2. Precise form for large data: Kuksin, Amer. Math. Soc. Transl. (2) 212 (2004), 237-258, Problem 7.5.
- Searches done: arXiv `abs:"Nekhoroshev" AND ((abs:Schrödinger OR abs:Schrodinger) OR abs:"PDE" OR abs:"partial d...")` (4); `abs:"Nekhoroshev" AND (abs:"Schrodinger" OR abs:"PDE" OR abs:"partial differential")` (1).
- Attackability: 2.

### P137 Global existence for defocusing energy-critical NLS in 3D and 4D (PL-014, ZB-063) -- STATUS: SOLVED
- Evidence: Colliander-Keel-Staffilani-Takaoka-Tao, Ann. of Math. 167 (2008) (3D quintic); Ryckman-Visan, Amer. J. Math. 129 (2007) (4D cubic); Visan, Duke Math. J. 138 (2007) (d >= 5). The radial case is Bourgain, JAMS 12 (1999).
- Searches done: famous; known references (web: energy-critical defocusing NLS global well-posedness R^{1+4} Ryckman Visan).

### P138 Existence of invariant measures for NLS on smooth phase spaces (PL-015, ZB-064, PL-023, ZC-034) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Integrable cases: measures on smooth spaces exist for 1D cubic NLS, KdV and Benjamin-Ono (Sy, APDE 2018, for Benjamin-Ono).
  - Non-integrable cases: fluctuation-dissipation (inviscid-limit) measures of Kuksin-Shirikyan type live on H^s with finite s.
  - Sy arXiv:1905.03866: "We construct non-trivial probability measures supported on Sobolev spaces and show that the equations are globally well-posed on the supports of these measures ... these measures are invariant" (energy-supercritical NLS on T^3).
  - Gueye-Longmou-Moffo-Sy arXiv:2502.08812 (s <= d/2 regime).
- What remains (corrected 22 December 2026, the word non-trivial was missing): non-trivial invariant measures concentrated on C^∞ (or Sobolev spaces of every order) for a non-integrable NLS. Kuksin (Proc. ICM Berlin 1998, Doc. Math. Extra Vol. II, 819-829, Section 2.1) states the problem with the clause "this measure should not be supported by a trivial invariant set like a periodic trajectory of the equation".
- Searches done: arXiv `au:Sy AND abs:"invariant measure"` (3); `au:Sy AND (abs:"supercritical" OR abs:"smooth" OR abs:"invariant measures")` (10); `abs:"invariant measure" AND abs:"Schrodinger" AND abs:"smooth" AND (abs:"inviscid" OR ...)` (0).
- Attackability: 2.

### P139 Normalization of the Gibbs measure and dynamics on its support (PL-016) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Done: 1D (Bourgain 1994); 2D defocusing cubic (Bourgain 1996); 2D all odd powers (Deng-Nahmod-Yue, Ann. of Math. 2024); 3D cubic NLW (Bringmann-Deng-Nahmod-Yue, Invent. Math. 2024); 3D Hartree for β near 1 (DNY arXiv:2101.11100).
  - Open: 3D cubic NLS. DNY 2021 (full text): "the case β = 0, which is the famous Gibbs measure invariance problem for the three-dimensional cubic NLS equation, still remains an outstanding open problem as of now. It is probabilistically critical, which presumably would require completely new techniques to solve."
- What remains: invariant dynamics for the Phi^4_3 Gibbs measure under 3D cubic NLS.
  - Corrected 22 December 2026: the focusing critical cases on the torus, listed here before as remaining, are settled. Quintic in 1D: measure and invariant dynamics exactly for K <= ||Q|| (Oh-Sosoe-Tolomeo, Invent. Math. 227 (2022), Theorems 1.1 and 1.4, Corollary 1.6). Cubic in 2D: no measure for any cut-off (Brydges-Slade, CMP 182 (1996); Oh-Seong-Tolomeo, Forum Math. Sigma 12 (2024), e50, Theorem 1.4).
- Searches done: arXiv `abs:"Gibbs measure" AND (abs:"T^3" OR abs:"three dimensions" OR abs:"three-dimensional" OR abs:"3D") AND (abs:Schrödinger OR abs:Schrodinger)` (5, newest 2026, none on 3D cubic NLS); two earlier spelling variants (0).
- Attackability: 1.

### P141 Invariant tori filling a set of positive Gibbs measure (PL-019) -- STATUS: STILL OPEN
- Update of 22 December 2026: the suggestion of the source is carried out by this project for an equation with a
  random Fourier multiplier and a smoothing nonlinearity, in every dimension (AI-generated proof; two hostile audits
  and a blind reconstruction by AI, not checked by a human): invariant tori fill a set of positive Gibbs measure for
  almost every multiplier. The multiplier -Laplacian and the local nonlinearity stay open. See the sheet and
  papers/p141-*.pdf.
- Evidence:
  - No result produces infinite-dimensional invariant tori of positive Gibbs measure.
  - Biasco-Corsi-Gentile-Procesi arXiv:2412.02648 build "an asymptotically full measure set of small-amplitude time almost-periodic solutions" for Gevrey data. Gevrey functions are Gibbs-null (the Gibbs measure lives on H^{1/2-}), so this does not address the question.
- Searches done: arXiv `abs:"Gibbs measure" AND (abs:"almost periodic" OR abs:"invariant tori" OR abs:"quasi-periodic" OR abs:"KAM") AND (abs:Schrödinger OR abs:Schrodinger)` (0); `abs:"Gibbs measure" AND (abs:"invariant tori" OR abs:"KAM" OR abs:"ergodic" OR ...)` (100, scanned, nothing relevant); `abs:"Gibbs" AND abs:"ergodic" AND (abs:"Schrodinger" OR abs:"dispersive")` (1).
- Most recent source confirming openness: none states it explicitly. The latest related work (BCGP 2024, Gevrey-measure statements only) leaves it untouched.
- Attackability: 1.

### P142 Quasi-periodic solutions of NLS in dimension D > 2 (ZB-060) -- STATUS: SOLVED
- Evidence:
  - Bourgain, Ann. of Math. Studies 158 (2005): quasi-periodic solutions of NLS on T^d for arbitrary d.
  - Eliasson-Kuksin, "KAM for the nonlinear Schrödinger equation", Ann. of Math. 172 (2010) (KAM, linear stability).
  - Also Berti-Bolle; Procesi-Procesi.
- Searches done: famous; known references.

### P143 Open problems in "Global solutions of nonlinear Schrödinger equations" (ZB-076) -- STATUS: UNCLEAR
- Evidence: Bourgain, AMS Colloquium Publ. 46 (1999). The book was not accessible, so its list of problems was not extracted. Several of its themes are covered by other entries (P122, P137, P139, P151, P153).
- Searches done: none useful (source inaccessible).

### P147 Bourgain's problem on quantitative Green's function estimates / Holder IDS (MEM-033, LD-037) -- STATUS: PARTIALLY SOLVED
- Evidence: per Cao-Shi-Zhang arXiv:2209.03808, Bourgain made three comments in LMP 51 (2000), p. 89. The original was not read.
  - (1) Recovering localization in the perturbative case, extended to Z^d. Cao-Shi-Zhang 2209.03808 (Sci. China Math. 2023): "This gives an affirmative answer to Bourgain's problem in [Bou00]". Also arXiv:2303.01071 (C^2-cosine-like) and 2603.07180 (any non-constant analytic potential, perturbative).
  - (2) Positive Lyapunov exponent only: Goldstein-Schlag, GAFA 18 (2008): exponent 1/(2k)- for potentials close to a trigonometric polynomial of degree k, so 1/2- for k = 1 (corrected 22 December 2026). For k >= 2 the exponent 1/2 is false in general (Ye-You arXiv:2611.15014, Theorem 1.1, unrefereed).
  - (3) Multi-frequency: Ge-You-Zhao arXiv:2009.08004 prove Holder IDS for multi-frequency operators (via Aubry duality with long-range operators on Z^d) with large trigonometric-polynomial potentials, "which improves, in the perturbative regime, the result obtained by Goldstein and Schlag". Powell arXiv:2310.10472 gives pointwise moduli of continuity.
  - (3), added 22 December 2026: perturbative multi-frequency case: exponent 1/2 for small analytic potentials on T^d (Hadj Amor, C. R. Math. 343 (2006), 423-426, Théorème 1.2; CMP 287 (2009), 565-588); 1/(2m_0)- for large trigonometric polynomials of one angle, 1/2- for the cosine (Ge-You-Zhao, CMP 392 (2022), 347-376, Theorem 1.1).
- What remains (corrected 22 December 2026): several frequencies: large coupling with a potential depending on several angles, and every non-perturbative statement.
- Searches done: arXiv `abs:"density of states" AND (abs:"multi-frequency" OR abs:"multifrequency" OR abs:"several frequencies") AND (abs:"Hölder" OR abs:"Holder")` (1); `abs:"Green's function" AND (abs:"quasi-periodic" OR abs:"quasiperiodic") AND (abs:"multi-f...")` (2); `abs:"integrated density of states" AND (abs:"quasi-periodic" OR ...) AND (abs:"Hölder" OR ...) AND (...)` (3).
- Attackability: 2.

### P150 Other well-posed PDEs via Hamiltonian perturbations of non-resonant linear systems (ZC-039) -- STATUS: UNCLEAR
- Evidence: known only from a zbMATH review: "The author however expects that several other PDEs ... can be attacked via Hamiltonian perturbations of non-resonant linear systems". This is a programme, not a question with a verdict. Since 2000 the long-time-stability literature has realized it for many models (Bambusi-Grebert; Bernier-Faou-Grebert; Berti-Delort; Yu-Li 2025).
- Searches done: catalog source only (zbMATH review); covered indirectly by the P136/P191 searches.

### P151 Growth of Sobolev norms for cubic defocusing NLS on T^2: unbounded orbits? (PL-026, MEM-005, LD-031, ZC-035, PL-020, ZC-031, ZC-032) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Large finite growth: CKSTT, Invent. Math. 181 (2010); Guardia-Kaloshin, JEMS 17 (2015).
  - Unbounded orbits on R x T^2: Hani-Pausader-Tzvetkov-Visciglia, Forum Math. Pi 3 (2015).
  - X. Chen arXiv:2611.24906 (v3, Nov 2026, unrefereed): "For each finite $s>1$ we construct a solution of the defocusing cubic nonlinear Schrödinger equation on the square two-torus with initial data in $H^s$ whose $H^s$ norm tends to infinity as $t\to+\infty$. The growth can be arbitrarily slow."
  - Half-wave analogue: Chen arXiv:2609.24930.
- What remains:
  - Refereeing of Chen's claim.
  - Irrational tori.
  - The "true growth" part (fast growth rates; see P152).
- Searches done: arXiv `abs:"unbounded" AND abs:"Sobolev" AND abs:"cubic" AND abs:"torus"` (2); ids1 batch (2611.24906, 2609.24930); web: unbounded Sobolev orbits cubic NLS two-torus.
- Attackability: 1.

### P152 Subpolynomial growth conjecture (PL-027, MEM-006) -- STATUS: STILL OPEN
- Evidence:
  - Best known upper bounds are polynomial (Bourgain 1996; Sohinger; Planchon-Tzvetkov-Visciglia).
  - Constructions grow arbitrarily slowly or by finite factors, so they are consistent with the conjecture.
- Searches done: arXiv `abs:"growth of Sobolev norms" AND abs:"polynomial" AND (abs:"T^2" OR abs:"two-dimensional"...)` (2); ids1 batch.
- Most recent source confirming openness: X. Chen arXiv:2611.24906 (2026): "Bourgain's conjecture [6, p. 44, (5.10)] asks for an $O(t^{\varepsilon})$ upper bound for every solution and every $\varepsilon>0$." Not resolved there.
- Attackability: 1.

### P153 Global existence and scattering for defocusing energy-supercritical NLS and NLW (PL-028, MEM-004, LD-030) -- STATUS: SOLVED (negative)
- Evidence:
  - NLS:
    - Merle-Raphael-Rodnianski-Szeftel arXiv:1912.11005 (Invent. Math. 2022): blow-up for the defocusing supercritical NLS for d >= 5 (Kenig, Bull. AMS 2021: "this conjecture was disproved for d ≥ 5").
    - Buck-Carballeira-Gomez-Serrano-Shi arXiv:2609.23685 (2026, computer-assisted, unrefereed): blow-up "from smooth, radial, compactly supported initial data ... for $(d,p)\in\{(3,27),(4,9),(5,7)\}$ ... This closes the conjecture of Bourgain ... in dimensions three and four."
  - NLW:
    - Shao-Wei-Zhang arXiv:2405.19674 (Forum Math. Pi 13 (2025)): complex-valued blow-up.
    - Shao-Wei-Zhang arXiv:2610.19757 (2026): real-valued blow-up for d >= 4, odd p >= p_0.
    - Cadiot-Ionescu-Palasek arXiv:2610.06678 (2026): real-valued blow-up for (p,d) = (3, >= 9), (5, >= 7), (7, >= 6).
- What remains: the remaining (d,p) pairs, e.g. 3D NLS with p < 27. The conjecture as stated is false.
- Searches done: arXiv `abs:"defocusing" AND abs:"supercritical" AND abs:"wave" AND abs:"blow"` (5); ids1 batch (2609.23685, 1912.11005, 2405.19674, 2610.19757); web: defocusing energy supercritical wave blow-up real-valued 2026.

### P154 Improving the self-similar lower bounds on the blow-up rate, L^2-critical NLS (PL-030) -- STATUS: SOLVED (claimed)
- Evidence: Kwak-Kwon arXiv:2602.21968 (2026, unrefereed): "First, we show the nonexistence of self-similar rate blow-up solutions. Second, under radial symmetry, we establish the sharp log--log correction to the self-similar bound on the blow-up rate." Their introduction records the question as open "for general data ... as emphasized in survey articles [4, 42, 32]", where [4] is this source.
- What remains: refereeing; a quantitative improvement (beyond excluding the self-similar rate) for non-radial data.
- Searches done: ids1 batch (2602.21968 abstract); web: universal blow-up rate mass-critical NLS self-similar lower bound.

### P155 Nonperturbative Anderson localization for T^d shifts, d arbitrary (AX1-001) -- STATUS: SOLVED
- Evidence: Goldstein-Schlag-Voda arXiv:1610.00380 (full text read): "For d = 2 exponential localization was established in [BG00] almost everywhere in phase space. For d > 2 the same result was developed in [Bou05]." Here [Bou05] = Bourgain, Ann. of Math. Studies 158 (2005), the expectation stated in Bourgain-Goldstein (Ann. of Math. 152 (2000)). GSV add finite-volume localization.
- Searches done: arXiv `abs:"multi-frequency" AND abs:"Anderson localization" AND abs:"arbitrary"` (0); `abs:"localization" AND (abs:"multi-frequency" OR abs:"several frequencies") AND (abs:"nonp..." )` (1); `abs:"multi-frequency" AND abs:"spectrum" AND abs:"interval"` (15, which led to GSV); full text arXiv:1610.00380.

### P156 Better regularity of the IDS for the quasi-periodic Z^2 / skew-shift models (ZC-046) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Source (corrected 22 December 2026: zbMATH review Zbl 1031.82023 of Schlag, CMP 223 (2001), 47-65; "there" is Bourgain-Goldstein-Schlag, Acta Math. 188 (2002), 41-86): "It was expected there that the integrated density of states has better regularity properties than could be proved". No target regularity is stated.
  - Z^d QP: Cao-Shi-Zhang arXiv:2303.01071 (finite-volume (1/2-)-Holder, C^2-cosine-like) and arXiv:2603.07180 (2026): "Anderson localization and Hölder continuity of the integrated density of states for quasiperiodic Schrödinger operators on $\mathbb{Z}^d$ with any non-constant analytic potential and any Diophantine frequency in the perturbative regime".
  - Skew-shift: K. Tao arXiv:1712.07900, non-perturbatively: "the Lyapunov exponent is week Hölder continuous".
  - Added 22 December 2026: explicit moduli of continuity exp(-(log 1/|E_1-E_2|)^{s-eps}) at large coupling, s = 1/16 on Z^2 and s = 1/18 for the skew-shift: W. Liu, Anal. PDE 15 (2022), 2061-2108, arXiv:2007.00578, Corollaries 3.22 and 3.17.
- What remains: Holder IDS for the skew-shift; nonperturbative Holder IDS on Z^2.
- Searches done: arXiv `abs:"integrated density of states" AND (abs:"quasi-periodic" OR abs:"quasiperiodic") AND (abs:"Hölder" OR abs:"Holder") AND (abs:"Z^2" OR ... OR abs:"skew")` (3); `abs:"density of states" AND (abs:"skew-shift" OR abs:"skew shift")` (0); `abs:"skew-shift" AND abs:"Lyapunov"` (16).
- Attackability: 1.

### P161 Direct proof of the dual div-estimate for d > 2 (ZC-007) -- STATUS: STILL OPEN
- Update of 22 December 2026: now listed as SOLVED (claimed) (see the Solution column of README.md). Solved (claimed):
  X. Dai, W. Deng, Y. Shi, T. Wu and Y. Yang, arXiv:2608.07845v1 (2026, unrefereed, AI-assisted), prove (8) on R^d for
  every d ≥ 2 directly, without solving div u = f: display (7.4) with p = n = d and ℓ = d−1, from the graph estimate
  (1.4) and Theorem 4.1. This project audited the proof and wrote out the passage to the torus (our check).
- Evidence:
  - The cataloger's SOLVED is not supported. Bourgain-Brezis say so three times:
    - CRAS 2002: "nous ne connaissons pas de preuve directe de (8) lorsque d > 2".
    - JAMS 2003: "We have no direct proof of (1.7)".
    - JEMS 2007: Theorem 4' "requires a much more involved argument".
  - Van Schaftingen gave elementary proofs of the div-free L^1 estimates, not of the dual (L^∞ selection) statement.
  - Maz'ya proved the Hilbertian cases (2, n-1) and (2, 1) by the dual method.
  - Arsenio arXiv:2608.04237 (Aug 2026, full text) completes the Hilbertian case for all n, l and the case p = 2k/(2k-1). The critical case p = d >= 3 (the one Bourgain-Brezis meant) is not covered.
- Searches done: arXiv `abs:"Bourgain" AND abs:"Brezis" AND (abs:"direct proof" OR abs:"elementary proof" OR ...)` (1); `abs:"Bourgain-Brezis" AND (abs:"divergence" OR abs:"div") AND abs:"L^1"` (2); full texts of Van Schaftingen JEMS 15 (2013) Section 9 and arXiv:2608.04237.
- Most recent source confirming openness:
  - Arsenio arXiv:2608.04237 (2026): "In all known applications, however, the dual method remained confined to the Hilbertian setting p = 2."
  - Van Schaftingen, JEMS 15 (2013), Section 9: "its proof relies on a difficult construction of J. Bourgain and H. Brezis [9] ... the result of J. Bourgain and H. Brezis has not been extended to other critical Sobolev spaces."
- Attackability: 2.

### P162 Slow growth for linear Schrödinger with smooth potentials random in time (PL-021, ZC-033) -- STATUS: STILL OPEN; revised 22 December 2026: SOLVED
- Update of 22 December 2026: solved in the literature. The missing display (10.3) is the bound C_{eps,s} |t|^eps for
  the H^s norm, not a logarithmic bound. It holds for every smooth real potential whose derivatives are all bounded in
  space and time (Bourgain, J. Anal. Math. 77 (1999), 315-348, Proposition 1; Delort, IMRN 2010, 2305-2328, Theorem
  1.1). Nothing else is assumed about the time dependence, so it holds for almost every realization of such a random
  potential. Logarithmic growth holds for analytic and Gevrey potentials (Wang 2008, d = 1; Fang-Zhang 2012, every d)
  and fails for some smooth stationary random potentials (Eriksson 2026, claimed, unrefereed). See
  hunt-2026-12-20/lit-checks/P162.md. The guess "presumably logarithmic growth" below is wrong.
- Evidence:
  - Source (PNAS 2002): the time-periodic and quasi-periodic cases are done; the bound is "conjectured also for smooth potentials with random behavior in time". It is presumably logarithmic growth, as in the quasi-periodic case (Bourgain, CMP 1999; W.-M. Wang 2008).
  - Hannani-Sohinger-Staffilani arXiv:2611.40025 (Nov 2026; full text read) construct random potentials with E\|\|u(t_j)\|\|_{H^1}^2 >= t_j^K. Their potentials have frequency support growing in time, so they are not smooth uniformly in time. Erdogan-Killip-Schlag (Markov in time, not smooth) is also rough in time.
  - Neither contradicts the conjecture, and no log bound for smooth random potentials was found.
- Searches done: arXiv `(abs:Schrödinger OR abs:Schrodinger) AND abs:"time" AND abs:"potential" AND abs:"Sobolev n..."` (11); three narrower variants (0 each); full text arXiv:2611.40025.
- Most recent source confirming openness: HSS 2026 surveys only the deterministic bounds: "In subsequent work [15], Bourgain showed that (1.60) can be improved to a logarithmic bound if one assumes that the potential is analytic in space and quasi-periodic in t." No random-smooth result is listed.
- Attackability: 2.

### P163 Nonlinear analogues of the linear time-dependent results (PL-022, ZC-033 part) -- STATUS: UNCLEAR
- Evidence: the source says only "( iv ) Nonlinear analogues?", which is too vague for a verdict. Related: Bourgain's polynomial bounds for NLS (1996); Duca-Nersesyan (unbounded trajectories for NLS with random potential); the HSS 2026 literature review.
- Searches done: arXiv `(abs:Schrödinger OR abs:Schrodinger) AND abs:"time-dependent" AND abs:"growth" AND abs:"no...` (2).

### P164 Ergodic properties of Gibbs measures (PL-024, ZC-034 part) -- STATUS: STILL OPEN
- Evidence: no ergodicity (or non-ergodicity) theorem was found for the NLS flow on Gibbs measures. Known results give invariance, hence Poincare recurrence: Sy arXiv:1905.03866: "these measures are invariant under the flows ... Therefore, the constructed solutions are recurrent in time"; Sun-Tzvetkov arXiv:1912.07303. Ergodicity results exist only for stochastically forced, damped equations (e.g. Tolomeo arXiv:1811.06294).
- Searches done: arXiv `abs:"Gibbs measure" AND (abs:"mixing" OR abs:"ergodic") AND (abs:"nonlinear Schr" OR ...)` (5); `abs:"Gibbs measure" AND (abs:"recurrence" OR abs:"ergodicity" OR abs:"not ergodic" OR abs:"non-ergodic") AND (...)` (2).
- Most recent source confirming openness (corrected 22 December 2026): Ammari-Rout-Sohinger, PTRF 196 (2026), 1933-2030, arXiv:2412.05354, Introduction: "one of the widely open questions in this topic is the description of the large time statistical behaviour of these flows". The question makes sense only for the measure conditioned on mass and momentum and for p != 4: Oh-Quastel, J. Math. Soc. Japan 65 (2013), 13-35.
- Attackability: 1.

### P165 Invariant measures on the line (infinite volume limit) (PL-025, ZC-034 part) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Bourgain, "Invariant measures for NLS in infinite volume", CMP 210 (2000): defocusing powers p < infinity (weak solutions); uniqueness for p <= 4 (corrected 22 December 2026; the "p >= 4" printed in PNAS is a misprint).
  - Added 22 December 2026, focusing case, 2 < p < 6: the period-to-infinity limit is the point mass at 0 (Tolomeo-Weber, CMP 407 (2026), article 82, arXiv:2306.07697, Theorem 1.1).
  - Bringmann-Staffilani arXiv:2505.22478 (2025): "We prove the invariance of the Gibbs measure for the defocusing quintic nonlinear Schrödinger equation on the real line ... The key new ingredient is a growth estimate for the infinite-volume $Φ^{p+1}_1$-measures".
  - Forlano-Killip-Visan arXiv:2401.04292: mKdV and KdV in infinite volume. Cacciafesta-de Suzzoni arXiv:1405.5107: a related construction.
- What remains: uniqueness of the limit dynamics for defocusing powers above quintic on R; ergodic properties of the limit dynamics.
- Searches done: arXiv `abs:"Gibbs measure" AND (abs:"infinite volume" OR abs:"real line" OR abs:"whole line") AND (...)` (5); `(abs:"white noise" OR abs:"Gibbs measure") AND abs:"invariance" AND (abs:"real line" OR abs:"line") AND (...)` (3).
- Attackability: 2.

### P178 L^1 bound on Jacobians of GL minimizers with H^{1/2} boundary data, BBM IHES Open Problem 1 (ZC-008) -- STATUS: STILL OPEN
- Update of 22 December 2026: Open Problem 1 of Bourgain, Brezis and Mironescu (2004) has a positive answer for all g
  in H^(1/2)(dG;S^1) and all minimizers: int |Ju_eps| <= C_G (1+||g||^2). The paper is the one listed at P181:
  papers/p181-ginzburg-landau-minimizers-modulus-jacobian.pdf (AI-generated; hostile audit and blind reconstruction;
  not checked by a human). Known before: dimension two for smooth data (Comte and Mironescu, 1995/1996; Mironescu,
  1994). For general maps with energy O(log(1/eps)) the bound is false (Alberti, Baldo and Orlandi, 2005).
- Evidence:
  - Source (Bourgain-Brezis-Mironescu, Publ. Math. IHES 99 (2004); full text read): "Is it true that ∫_G \|u_{εxi} ∧ u_{εxj}\| ≤ C ∀ i,j as ε → 0?"
  - BBM's "added in proof" reports only that Bethuel-Orlandi-Smets "have solved our Open Problem 3 (and thereby also the first part of Open Problem 2)".
  - No later paper on Open Problem 1 was found. Fu-Wang-Wang arXiv:2508.01811 is a Landau-de Gennes analogue.
- Searches done: arXiv `abs:"Ginzburg-Landau" AND abs:"Bourgain" AND abs:"Brezis" AND abs:"Mironescu"` (1); `abs:"Ginzburg-Landau" AND (abs:"H^{1/2}" OR abs:"Mironescu")` (11); `abs:"Ginzburg-Landau" AND (abs:"W^{1,p}" OR abs:"W^{1,3/2}" OR abs:"Jacobian") AND abs:"mi..."` (3); `abs:"Ginzburg-Landau" AND abs:"Jacobian" AND abs:"minimizers" AND (...)` (0).
- Most recent source confirming openness: the BBM 2004 "added in proof" (only Open Problems 2 and 3 addressed). No later mention found.
- Attackability: 2.

### P179 W^{1,3/2} bound and compactness of GL minimizers, BBM IHES Open Problem 2 (ZC-009) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Source: "Is it true that ‖u_ε‖_{W^{1,3/2}(G)} ≤ C as ε → 0? Is (u_ε) relatively compact in W^{1,3/2}?"
  - BBM (added in proof 2): BOS (C. R. Acad. Sci. Paris 337 (2003)) "have solved our Open Problem 3 (and thereby also the first part of Open Problem 2)".
  - BBM Section 9.1 b): "The validity of Proposition 1 for q = 3 (which we conjecture) would imply the boundedness in W^{1,3/2}".
- What remains: relative compactness in W^{1,3/2}. No paper found.
- Worker's note: the vortex cores (radius ε, \|∇u\| ~ 1/ε) carry W^{1,3/2}-mass ~ ε^{1/2} → 0, so concentration at the cores is not an obvious obstruction.
- Searches done: as for P178; full text BBM (lines 3940-3985, 4440-4500, 5025-5050).
- Attackability: 3.

### P180 Weak Jacobian bound in (W^{1,3}_0)^*, BBM IHES Open Problem 3 (ZC-010) -- STATUS: SOLVED
- Evidence: BBM 2004, added in proof 2): Bethuel-Orlandi-Smets (C. R. Acad. Sci. Paris 337 (2003) 381-385) "have solved our Open Problem 3".
- Searches done: full text BBM; P178 queries.

### P182 Proposition 1 for q = 3, BBM IHES Section 9 conjecture (ZC-012) -- STATUS: SOLVED
- Evidence: the q = 3 statement is the estimate obtained by Bethuel-Orlandi-Smets (2003), Theorem 1.2; BBM record this in their added-in-proof remark and Section 9.1.
- Searches done: full text BBM; P178 queries.

### P183 Lipschitz (or better) regularity of the 1D Anderson-Bernoulli IDS at small disorder (AX1-041, AX2-011, ZC-045) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Holder exponent tending to 1 as λ → 0: Bourgain, J. Anal. Math. 117 (2012) (arXiv:1101.2148); Hart-Virag, CMP 355 (2017), exponent 1 - cλ-type.
  - C^k-smooth IDS for special algebraic λ: Bourgain, GAFA 24 (2014) (arXiv:1307.6867, full text): "our Theorem applies in particular if λ^{-1} is a sufficiently large Pisot number and in this case the Furstenberg measure is absolutely continuous with C^k-density."
- What remains: Lipschitz IDS for generic small λ. This needs non-arithmetic spectral gaps (P263, P311).
- Searches done: arXiv `abs:"Anderson-Bernoulli"` (16); `abs:"Bernoulli" AND abs:"density of states" AND (abs:"Lipschitz" OR abs:"smooth" OR abs:"r...")` (2); full text arXiv:1307.6867.
- Attackability: 2.

### P184 Point spectrum near the spectral edge for Anderson-Bernoulli in every dimension (ZC-044, LD-038) -- STATUS: SOLVED (d >= 4 claimed)
- Evidence:
  - Continuum, all d: Bourgain-Kenig, Invent. Math. 161 (2005).
  - Lattice: Ding-Smart, Invent. Math. 219 (2020) (d = 2); Li-Zhang (d = 3, Duke 2022).
  - Li-Liu-Zhang arXiv:2609.30209 (Sep 2026, unrefereed): "Solving a problem left open by Bourgain and Kenig, this paper proves Anderson localization near the bottom of the spectrum for the lattice Anderson model with Bernoulli potential, in any dimension $d\ge 2$."
- What remains: refereeing of the d >= 4 claim.
- Searches done: ids1 batch (2609.30209 abstract); web: Anderson Bernoulli localization lattice three dimensions unique continuation.

### P185 Skew-shift Schrödinger operators: positive Lyapunov exponent and localization (MEM-003, ZC-040) -- STATUS: STILL OPEN
- Update of 22 December 2026: added: J. Bourgain, Lecture Notes in Math. 1745 (2000), 37-66, Proposition 5 (small
  coupling and small frequency, most energies; only the abstract was read). A remark of this project: at E = 0 and 0 <
  λ <= 1 the exponent tends to 0 as ω tends to 0, so no positive lower bound depends on λ alone. The status is
  unchanged (open).
- Evidence:
  - Positivity and localization are known only for large coupling, or with frequency/parameter exclusions: Bourgain-Goldstein-Schlag CMP 220 (2001); K. Tao arXiv:1712.07900; Han-Lemm-Schlag (2018); ~~Kruger arXiv:1206.1362 (special examples)~~ (removed on 22 December 2026: Theorem 1.1 of this unpublished preprint is false as stated for r = 2, 0 < g <= 1 and small Diophantine ω; see the sheet).
  - The conjecture that L(E) > 0 for all coupling λ ≠ 0 (and all E) is open.
  - Corrected 22 December 2026: the first item is incomplete. For the cosine potential Herman's argument gives L(E) >= log λ for all energies and all frequencies, so the conjecture concerns 0 < λ <= 1. There are results at small coupling: Bourgain, J. Anal. Math. 87 (2002), 37-75 (point spectrum for a set of frequencies of positive measure); Krüger, J. Anal. Math. 115 (2011), 343-387, Theorem 3.14 (positivity on a torus of large dimension).
- Searches done: arXiv `abs:"skew-shift" AND abs:"Lyapunov"` (16, newest 2026).
- Most recent source confirming openness: Wang-Peng-Piao arXiv:2606.23316 (2026). They obtain positivity only "for frequencies in a fixed vector Diophantine class and sufficiently large coupling".
- Attackability: 1.

### P186 Localization results under Gevrey (non-analytic) regularity (ZC-041) -- STATUS: SOLVED
- Evidence:
  - Source (DCDS 10 (2004), full text): "We do expect that in fact here weaker assumptions (such as a Gevrey class) may suffice as well".
  - Klein, J. Funct. Anal. 218 (2005) (math-ph/0312073): Anderson localization for Gevrey-class potentials with a transversality condition.
  - Klein, J. Spectral Theory (2014) (arXiv:1204.3086): the multivariable case.
- Searches done: arXiv `abs:"Gevrey" AND abs:"localization" AND abs:"quasi-periodic"` (2); full text of the source.

### P187 Cantor spectrum for the almost Mathieu operator (ZC-042) -- STATUS: SOLVED
- Evidence: Avila-Jitomirskaya, "The Ten Martini Problem", Ann. of Math. 170 (2009). The spectrum is a Cantor set for all irrational ω and λ ≠ 0. Source (DCDS 2004): "it is an open problem whether Spec H (ω ∉ Q) is always a Cantor set".
- Searches done: famous; known reference.

### P188 Extension of Theorem 3.5 beyond d = 2 (ZC-043) -- STATUS: SOLVED
- Evidence:
  - Source (DCDS 2004, full text): "Theorem 3.5 was only established for d = 2". This is the Bourgain-Goldstein-Schlag QP localization on Z^2.
  - Bourgain, "Anderson localization for quasi-periodic lattice Schrödinger operators on Z^d, d arbitrary", GAFA 17 (2007).
  - Arithmetic version: Jitomirskaya-Liu-Shi, GAFA 30 (2020).
- Searches done: full text of the source; known references (also cited in arXiv:2405.17513).

### P189 Nonlinear localization and diffusion for the random discrete NLS (AX1-012, ZC-036) -- STATUS: STILL OPEN
- Evidence:
  - Only long-time (not all-time) or partial-measure results are known: Bourgain-Wang, JEMS 10 (2008) (quasi-periodic solutions).
  - Liu-Wang arXiv:2201.00173 (nonlinear Anderson localized states at arbitrary disorder; "a KAM-type persistence result").
  - Shi-Wang arXiv:2405.17513 (localized states, quasi-periodic NLS on Z^d).
  - Cong-Shi arXiv:2008.10171 (power-law diffusion bound, P199).
  - Whether typical localized initial data stay localized for all time, or diffuse, is open.
  - Corrected 22 December 2026: the first item is wrong. There are results for all times: Kopidakis-Komineas-Flach-Aubry, Phys. Rev. Lett. 100 (2008), 084103 (no complete spreading at large amplitude); De Roeck-Giacomin-Hannani-Huveneers, Nonlinearity 39 (2026), 045002, Theorem 1 (a chain without linear hopping).
- Searches done: arXiv `(abs:"nonlinear random Schrodinger" OR abs:"nonlinear Anderson" OR abs:"disordered nonline...")` (17); `(abs:Schrödinger OR abs:Schrodinger) AND abs:"random" AND abs:"nonlinear" AND (abs:"diffus...")` (16).
- Most recent source confirming openness: Shi-Wang arXiv:2405.17513 (2024). They construct "large sets of Anderson localized states" only, not all-time localization of general data.
- Attackability: 1.

### P190 KAM persistence for perturbations of KP-II (D >= 2) (ZC-037) -- STATUS: STILL OPEN
- Evidence: no KAM theorem was found for Hamiltonian perturbations of KP-II on T^2. Hits concern integrable (finite-genus) KP solutions and Whitham modulation theory.
- Corrected 22 December 2026: a first persistence theorem exists, for travelling waves with one phase (Liu-You-Yuan arXiv:2608.20721, Theorem 1.2, August 2026, unrefereed); their theorem for two phases is for KP-I only. The question for two or more phases of KP-II is open.
- Searches done: arXiv `(abs:"KP-II" OR abs:"KP II" OR abs:"Kadomtsev-Petviashvili") AND (abs:"KAM" OR abs:"invariant tori" OR abs:"quasi-periodic solutions" OR abs:"periodic solutions")` (4, irrelevant); `(abs:"Kadomtsev" OR abs:"KP") AND (abs:"KAM" OR abs:"quasi-periodic solutions" OR ...)` (13, none on KP-II perturbations); `abs:"Kadomtsev-Petviashvili" AND (abs:"KAM" OR ...)` (0).
- Most recent source confirming openness: none found (absence of evidence only).
- Attackability: 2.

### P191 Bourgain's conjectured optimal Nekhoroshev-type stability time (MEM-031, LD-035) -- STATUS: PARTIALLY SOLVED
- Update of 22 December 2026: partial result of this project (AI-generated proof; hostile audit and blind
  reconstruction by AI, not checked by a human): for the NLS on the circle with a local analytic nonlinearity and
  without external parameters the long stability times that are known for most data do not hold for all small data.
  The stability time conjectured by Bourgain is not touched. See the sheet.
- Evidence:
  - The time exp(α\|log ε\|^2/log\|log ε\|) has been reached in Gevrey settings. Bernier-Camps-Grebert-Wang arXiv:2310.16476: "for most of the initial data ... the solution ... remains smaller than 2ε for times of order exp(α\|log ε\|^2/log\|log ε\|). We stress out that this is the optimal time expected for PDEs as conjectured by Jean Bourgain".
  - Yu-Li arXiv:2512.16299 ("stability times matching Bourgain's conjectured optimal stability time") and arXiv:2512.16332; Biasco-Massetti-Procesi arXiv:1810.06440.
- What remains: optimality (a matching instability or lower bound); local nonlinearities without external parameters, e.g. the cubic NLS itself; all (not "most") data.
- Corrected 22 December 2026: all small data are covered for equations with a random potential or multiplier (Bernier-Grébert, Ann. Inst. Fourier 75 (2025), 2189-2232, Theorem 1.1); optimality is claimed for a class of equations (Yu-Li arXiv:2610.29307, Theorem 1.1, unrefereed). It remains open for a standard equation such as the cubic NLS.
- Searches done: arXiv `abs:"Bourgain" AND abs:"stability time"` (3); ids1 batch (2310.16476, 2512.16299).
- Attackability: 2.

### P192 Is the spectrum of the Chapter 15 quasi-periodic (skew-shift) model an interval? (PL-045) -- STATUS: STILL OPEN
- Update of 22 December 2026: partial results of this project (AI-generated, partly computer-assisted; one hostile
  audit by AI, no independent reconstruction, not checked by a human): for almost every frequency there are
  arbitrarily small couplings for which the spectrum has a gap, a negative answer to the question as it is stated in
  the book of Bourgain, Chapter 15. Most couplings, positivity of the Lyapunov exponent and localization stay open.
  See the sheet.
- Evidence:
  - Kruger, MMNP 5 (2010): "Showing that the spectrum of this model is actually an interval is an open problem (see Chapter 15 in [4])". Kruger arXiv:1009.0913 shows the skew-shift spectrum "contains larges interval in the semi-classical regime".
  - Bourgain-Chang arXiv:1309.0560: "our numerics establish a small upper bound on the gaps in the spectrum (conjectured to be absent)".
  - The multi-frequency analogue is solved for large coupling: Goldstein-Schlag-Voda arXiv:1708.09711 (Invent. Math. 217 (2019)).
  - Corrected 22 December 2026: the genericity result of Piao, arXiv:2602.07445, cited here before, was withdrawn by its author (v4, 20 October 2026). Added: precise form of the question in Damanik, ETDS 37 (2017), 1681-1764, "Skew-Shift-Problem"; at large coupling the spectrum contains large intervals: Krüger, J. Funct. Anal. 262 (2012), 773-810, Theorem 2.2; K. Tao, J. Differential Equations 266 (2019), 3559-3579, Theorem 2(I).
- What remains: the skew-shift operator at every coupling (P185 is another part of the same problem). The identification of the model is from the papers of Krüger and Damanik.
- Searches done: arXiv `abs:"spectrum" AND abs:"interval" AND (abs:"skew-shift" OR abs:"skew shift")` (2); `(abs:"skew-shift" OR abs:"skew shift") AND abs:"spectrum" AND (abs:"interval" OR abs:"gaps" OR ...)` (4); `abs:"multi-frequency" AND abs:"spectrum" AND abs:"interval"` (15).
- Most recent source confirming openness: Damanik-Strungaru, arXiv:2608.28917 (28 August 2026); before that Bourgain-Chang 2013 (quoted above). No later skew-shift interval result was found (newest skew-shift spectral paper found: Wang-Peng-Piao 2026, Lyapunov exponents only).
- Attackability: 2.

### P198 Full-dimensional KAM tori for NLS; polynomially decaying actions (MEM-030, LD-034) -- STATUS: SOLVED
- Evidence:
  - Cong-Wu-Wu arXiv:2106.13160: full-dimensional tori on T^d with I_n ~ e^{-r ln^σ\|\|n\|\|}, σ > 2: "This result confirms a conjecture by Bourgain [J. Funct. Anal. 229 (2005)...]".
  - Tong-Li arXiv:2405.01864: "we provide a positive answer to Bourgain's conjecture: full-dimensional invariant tori for 1D nonlinear Schrödinger equations do exist".
- What remains: polynomial decay. Tong-Li arXiv:2610.22072 (2026) prove local nonpersistence for some multipliers; see P130.
- Searches done: ids1 batch (2106.13160, 2405.01864, 2610.22072 abstracts).

### P199 Bourgain's diffusion-bound problem for the nonlinear Anderson model (MEM-032, LD-036, ZC-036 part) -- STATUS: SOLVED
- Evidence: Cong-Shi arXiv:2008.10171: "we prove the power-law in time upper bound for the diffusion of a 1D discrete nonlinear Anderson model ... This gives a resolution to the problem of Bourgain (Illinois J. Math. 50: 183--188, 2006.) on diffusion bound for nonlinear disordered systems."
- Searches done: ids1 batch (abstract); P189 queries.

### P210 Bounded primitives dX = dY in critical W^{s,p}, s ≠ 1, BB JEMS Open Problem 2 (ZC-003, LD-043) -- STATUS: PARTIALLY SOLVED
- Update of 22 December 2026: the answer is yes in all cases (this project; verified: passed hostile audit and blind
  reconstruction). Our part is the case of non-integer s with 2 < p <= n - l. On R^n it also follows from the theorem
  of Dai, Deng, Shi, Wu and Yang, arXiv:2608.07845 (unrefereed, AI-assisted), applied in dimension n + 1 and
  restricted to a hyperplane. That preprint covers all integer s; the entry below had missed it. The case p <= 2 is
  due to Arsénio (preprint) and l > n - p to Bousquet, Russ, Wang and Yung. The question stands in Remark 11 on p. 297
  of the journal, not on p. 291.
- Evidence:
  - Bousquet-Russ-Wang-Yung arXiv:1709.01762 give "a positive answer to this question, in the more general context of Triebel-Lizorkin spaces, provided that $d-κ\leq l\leq d-1$, where $κ$ is the largest positive integer such that $κ<\min(p,d)$".
  - Arsenio arXiv:2609.33876 (Sep 2026, unrefereed): selection maps in critical $\dot B^{n/p}_{p,q}$ for $1\le q\le p\le 2$ and $\dot F^{n/p}_{p,q}$ for $1<p\le q\le 2$, all n >= 2 and 1 <= l <= n-1. This covers W^{s,p} = B^s_{p,p} (fractional s) and W^{s,p} = F^s_{p,2} (integer s) whenever p <= 2.
  - Dai-Deng-Shi-Wu-Yang arXiv:2608.07845 (8 Aug 2026, unrefereed, AI-assisted), Theorem 1.1: the statement for the homogeneous Bessel potential spaces H^{n/p,p}(R^n), all 1 < p < ∞ and 1 <= l <= n-1. This covers all integer s, also the example s = 2, p = n/2.
  - Earlier: Maz'ya, J. Eur. Math. Soc. 12 (2010), Proposition 3 (p = 2, l = 1, s = n/2); Bousquet-Mironescu-Russ (2013); Arsenio arXiv:2608.04237 (Hilbertian case).
- What remains (in the literature): non-integer s with 2 < p <= n - l; then n >= 4, l <= n - 3 and 1 < s < n/2. Example: n = 4, l = 1, s = 3/2, p = 8/3. Settled by this project, see the note above.
- Searches done: arXiv `abs:"Bourgain-Brezis" AND (abs:"divergence" OR abs:"div") AND abs:"L^1"` (2); ids1 batch (2608.04237, 2609.33876, 1709.01762); full text arXiv:2608.04237 introduction.
- Attackability: 2.

### P211 Lorentz L(3/2,1) regularity for div-curl with L^1 data, BB JEMS Open Problem 1 (ZC-004, LD-045) -- STATUS: SOLVED
- Evidence:
  - Hernandez-Spector arXiv:2008.05639: "we give an affirmative answer to the Euclidean analogue of a question of Bourgain and Brezis concerning the optimal Lorentz estimate for a Div-Curl system: ... $\| Z\|_{L^{3/2,1}} \leq C\| F\|_{L^{1}}$".
  - Goodman-Hernandez-Spector arXiv:2606.12891 (2026): optimal Lorentz estimates on compact manifolds, which "include as a special case the div--curl system on the $3$-dimensional torus, where we answer an open question originally posed by J. Bourgain and H. Brezis."
  - The second part (Z(x)/\|x - a\| in L^1) follows from L^{3/2,1} by Lorentz duality with 1/\|x - a\| in L^{3,∞}.
- Searches done: ids2 batch (2008.05639, 2606.12891 abstracts).

### P212 Minimal number r(n) of singular matrices in the Bourgain-Brezis L^1 estimate, Open Problem 3 (ZC-001) -- STATUS: STILL OPEN
- Evidence: reused from the deep status, targets/bb-singular/STATUS.md (Section 0 and the ZC-001 entry).
  - Published bounds: n+1 <= r(n) <= 2n-1 (Bourgain-Brezis 2007).
  - Van Schaftingen, JEMS 15 (2013) (6.1): max(n, m+1) <= l*(n,m) <= n+m-1, with r(n) = l*(n,n). This adds nothing for m = n.
  - No other paper addresses it.
  - The deep-status worker's unaudited Theorem A (CLAIM-SKETCH): r(n) = max(n#n, n+1), where n#n is the nonsingular-bilinear-map invariant. Exact certificates (CLAIM-EXACT): r(2..9) = 3, 4, 5, 8, 8, 8, 9, 16.
- What remains: audit of Theorem A. If it is valid, Open Problem 3 reduces to the classical n#n problem (open, e.g., for n = 20 and 25 <= n <= 31).
- Searches done: see targets/bb-singular/STATUS.md (literature and full-text greps there).
- Most recent source confirming openness: Van Schaftingen, JEMS 15 (2013), Section 6.3.5: "One may wonder whether it is possible to use fewer derivatives [9, open problem 3]."
- Attackability: 5. The deep status recommends it as an attack target now.

### P213 When is a matrix subspace generated by its singular elements? Open Problem 4 (ZC-002) -- STATUS: STILL OPEN
- Evidence: reused from targets/bb-singular/STATUS.md (ZC-002 entry). The question is open-ended and no paper addresses it.
  - Van Schaftingen 2013, Proposition 6.2, links "generated by singular elements" with cancellation.
  - The theory of trivial-spectrum spaces applies: Quinlan, Linear Algebra Appl. 434 (2011); de Seguins Pazzis, Trans. AMS 365 (2013).
  - The deep status lists partial answers: a sharp dimension threshold C(n,2)+2, a classification at the threshold, an odd-n structure theorem, a generic answer, and a complete answer for n = 2 (unaudited).
- What remains: a full characterization; n = 3 classification not written.
- Searches done: see targets/bb-singular/STATUS.md.
- Most recent source confirming openness: Van Schaftingen, JEMS 15 (2013), Section 6 (discussion of Open Problems 3 and 4; no answer).
- Attackability: 4. Best done as a companion section to the P212 paper.

### P214 Klainerman's conjecture on wave maps into hyperbolic targets (PL-047) -- STATUS: SOLVED
- Evidence: global regularity of large-energy 2+1 wave maps into hyperbolic targets:
  - Krieger-Schlag, "Concentration compactness for critical wave maps" (EMS Monographs, 2012), target H^2.
  - Sterbenz-Tataru, CMP 298 (2010): energy below that of nontrivial harmonic maps, hence all energies for targets without them.
  - Tao, "Global regularity of wave maps III-VII" (arXiv 2008-2009), target H^n.
- Searches done: famous; known references.

### P218 Almost-periodic solutions for the nonlinear random Schrödinger equation (AX1-013) -- STATUS: STILL OPEN
- Update of 22 December 2026: answered positively for small hopping by this project (AI-generated proof, passed a
  hostile audit and a blind reconstruction, not checked by a human): for small |ε| ≠ 0 and almost every V there are
  arbitrarily small almost-periodic solutions with infinitely many frequencies, localized in space; the proof needs
  only localization, no arithmetic property of the eigenvalues. Also a Diophantine bound for all finite sets of
  eigenvalues (audited). Tori of full dimension (Bourgain 2006), larger hopping and typical data stay open. See the
  sheet and the papers p218-*. The literature verdict is unchanged.
- Evidence:
  - Quasi-periodic (finite-dimensional) solutions exist: Bourgain-Wang, JEMS 10 (2008).
  - Nonlinear localized states at arbitrary disorder: Liu-Wang arXiv:2201.00173: "This paper proves a nonlinear analogue, thereby establishing a KAM-type persistence result for a non-integrable system".
  - Deterministic QP analogue: Shi-Wang arXiv:2405.17513.
  - Infinite-dimensional (almost-periodic) solutions for the random NLS were not found. Corrected 22 December 2026 (the entry said that the obstruction is unaddressed): the obstruction (Diophantine properties of Anderson eigenvalues) has been studied, not removed: Aizenman-Warzel, J. Phys. A 42 (2009), 045201, arXiv:0804.4231, Theorem 3.1, for eigenfunctions with distinct profiles.
- Searches done: arXiv `(abs:Schrödinger OR abs:Schrodinger) AND abs:"random" AND (abs:"almost periodic" OR abs:"q...")` (1); `abs:"almost periodic" AND abs:"random" AND abs:"nonlinear Schrodinger"` (0); P189 queries.
- Most recent source confirming openness: Shi-Wang arXiv:2405.17513 (2024). It extends localized-state constructions only (finite-dimensional tori). Its abstract: "extending Anderson localization from the linear ... to a nonlinear setting, and the random (cf. Bourgain-Wang ...) to a deterministic setting".
- Attackability: 1.

### P245 Restriction lower bound for segments of unbounded (irrational) geodesics on T^2 (AX1-026) -- STATUS: SOLVED (negative; worker's note, needs audit)
- Evidence:
  - Source (Bourgain-Rudnick, arXiv:1003.1743): no eigenfunction vanishes on such a segment, "though we do not know the restriction bound ... in this case, see [Sarnak]". The bound meant is the uniform lower bound c\|\|φ\|\|_2 <= \|\|φ\|_Σ\|\|_2 proved there for curved Σ.
  - Worker's note (elementary counterexample, audit before use):
    - Let ω be an irrational unit direction and Σ = {x_0 + tω : \|t\| < 1/2}.
    - Pick v in (1,1) + 2Z^2 with ⟨v,ω⟩ → 0. This is possible because (1,1)·ω + 2(Zω_1 + Zω_2) is dense.
    - g = gcd(v) is odd and \|v\|^2/2 is divisible by g, so some ξ in Z^2 has 2ξ·v = \|v\|^2, i.e. \|ξ\| = \|ξ - v\|.
    - Take φ = e(ξ·x) - e(v·x_0) e((ξ-v)·x), an eigenfunction with \|\|φ\|\|_2^2 = 2.
    - Then \|φ(x_0 + tω)\| = 2\|sin(πt⟨v,ω⟩)\|, so ∫_Σ \|φ\|^2 ≈ π^2⟨v,ω⟩^2/3 → 0, while the eigenvalue 4π^2\|ξ\|^2 >= π^2\|v\|^2 → ∞.
    - So no uniform lower bound holds, and the "[Sarnak]" pointer presumably concerns the restriction upper bound.
- Searches done: arXiv `abs:"nodal" AND abs:"Bourgain" AND abs:"Rudnick"` (3); `abs:"nodal" AND (abs:"Bourgain-Rudnick" OR abs:"Bourgain and Rudnick")` (2); full text arXiv:1003.1743.

### P246 Bourgain-Rudnick: can a fixed hypersurface lie on nodal sets with arbitrarily large eigenvalue, other manifolds? (LD-019, AX1-027, MEM-015 part) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Positive (no-containment) results: Toth-Zelditch, "Nodal intersections and Geometric Control", J. Differential Geom. 117 (2021) (arXiv:1708.05754). On real-analytic manifolds of any dimension, "good" hypersurfaces have restrictions bounded below by e^{-Cλ}, so they are not nodal for large λ. They give "a dynamical or geometric control condition for `goodness'".
  - Negative examples: Wu-Xiao arXiv:2610.23836 (Oct 2026, unrefereed) "construct a family of real analytic metrics on the two-torus, for which a fixed embedded nongeodesic circle is a nodal component of infinitely many real Laplace eigenfunctions. The examples address a question asked by Bourgain-Rudnick".
- What remains: concrete cases, e.g. the sphere-parallels question ("whether the other parallels (besides the equator) lie on nodal sets of infinitely many eigenfunctions"). This is equivalent to asking whether a fixed t_0 ≠ 0 is a zero of infinitely many associated Legendre functions P_l^m. A complete characterization on general manifolds is also open.
- Searches done: arXiv `abs:"nodal" AND abs:"hypersurface" AND abs:"eigenfunctions" AND (abs:"Bourgain" OR abs:"Ru...")` (5); `abs:"Stieltjes" AND abs:"Legendre" AND abs:"zeros"` (2); `abs:"nodal" AND (abs:"Bourgain-Rudnick" OR abs:"Bourgain and Rudnick")` (2).
- Attackability: 2.

### P257 Total curvature of nodal sets on real-analytic surfaces: K_φ << E, or any explicit K(E) (AX1-039) -- STATUS: STILL OPEN
- Update of 22 December 2026: the stronger form of the question of Bourgain and Rudnick is answered positively by this
  project (AI-generated proof; two hostile audits and a blind reconstruction by AI, not checked by a human): on every
  compact real-analytic surface the total curvature of the nodal lines is at most C_M E, for all three definitions in
  the source. Whether C_M E holds for smooth metrics stays open. See the sheet and papers/p257-*.pdf.
- Evidence: no paper bounding the total curvature of nodal lines on general real-analytic surfaces was found. Hits concern random waves, curvature of level sets of random fields, or nodal intersections. Zelditch's survey arXiv:1808.03342 ("Local and global analysis of nodal sets") was found but not checked for this point.
- Searches done: arXiv `abs:"curvature" AND abs:"nodal" AND (abs:"eigenfunctions" OR abs:"lines")` (138, scanned); `abs:"nodal" AND abs:"curvature" AND abs:"eigenfunctions"` (22); `(abs:"total curvature" OR abs:"curvature") AND abs:"nodal" AND (abs:"real-analytic" OR abs:"analytic" OR abs:"surface")` (84, mostly physics).
- Most recent source confirming openness: the source itself (Bourgain-Rudnick 2010): "it is not clear to us if there is an estimate of the type ... for general real-analytic surfaces, or even, more modestly, any explicit bound $K_\varphi<K(E)$". No later source found.
- Attackability: 3. Total absolute curvature equals π times the average number of tangencies to a direction field. Bounding common zeros of φ and Xφ via Donnelly-Fefferman growth bounds after complexification looks feasible for some explicit K(E).

### P262 Absolute continuity of the Furstenberg measure for Anderson-Bernoulli cocycles at small λ (AX1-042) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Bourgain, GAFA 24 (2014) (arXiv:1307.6867, full text): C^k Furstenberg density for special algebraic λ: "if λ^{-1} is a sufficiently large Pisot number ... the Furstenberg measure is absolutely continuous with C^k-density".
  - Bourgain arXiv:1101.2148: dimension → 1 for generic λ.
  - Kittle arXiv:2305.05757 (full text, Theorem 1.6) gives a general criterion for finitely supported, Zariski-dense, (α_0,t)-non-degenerate μ with M_μ < ∞: if h_RW/χ > C max(1, log(log M_μ / h_RW))^2, then the Furstenberg measure is absolutely continuous. Kittle does not mention Anderson-Bernoulli.
- What remains: a.c. for generic small λ; more algebraic λ.
- Worker's note: for A-B at small λ one has χ ~ cλ^2 (Figotin-Pastur), h_RW <= log 2, and for algebraic (E, λ) log M_μ is controlled by heights. So Kittle's condition plausibly holds for many algebraic (E, λ) with λ small and moderate height. To check: h_RW bounded below, non-degeneracy, and energies away from anomalies.
- Searches done: arXiv `abs:"Furstenberg measure" AND abs:"absolutely continuous"` (3); `abs:"Furstenberg measure" AND (abs:"Anderson" OR abs:"Schrödinger" OR abs:"small disorder")` (1, Dorsch-Schulz-Baldes, perturbative, not a.c.); full texts arXiv:1307.6867 and arXiv:2305.05757.
- Attackability: 4. Precise and checkable; Kittle's criterion is ready-made and unused for A-B; the result would be a.c. (not C^k) for a new class of parameters.

### P263 Uniform contraction on high frequencies for the A-B cocycle measure, ℓ independent of λ or ℓ = o(λ^{-2}) (AX1-043) -- STATUS: STILL OPEN
- Update of 22 December 2026: partial progress of this project (AI-generated proofs, one hostile audit; the statement
  on the density of states was also reconstructed independently, with the gap theorem as a hypothesis): for every
  small coupling lambda and energies |E| <= 2 - delta the averages over lambda^(-tau) steps contract functions with
  frequencies between a power of 1/lambda and exp(lambda^(-a)), and the integrated density of states is within
  exp(-lambda^(-1/12)) of a C^k function with norm at most a power of 1/lambda. The question stays open. See
  papers/p311-gap-window-anderson-bernoulli.pdf.
- Evidence:
  - Source: "available technology to establish spectral gaps (as developed in [BG1]) so far requires algebraic matrix elements of bounded height and hence does not apply".
  - Non-arithmetic spectral gaps in SL_2(R) remain unavailable. Kittle's a.c. criterion (P262) bypasses spectral gaps and gives no contraction estimate (5.6).
- Searches done: P183 and P262 queries (`abs:"Anderson-Bernoulli"` (16); Furstenberg-measure queries).
- Most recent source confirming openness: Kittle arXiv:2305.05757 (2023) still describes Bourgain's spectral-gap examples as needing algebraic entries: "Bourgain [8] gave examples of absolutely continuous Furstenberg measures generated by measures on PSL2 (R) supported on finitely many points" (Section 1, comparison with Kogler's Theorem 1.8, which needs near-identity support).
- Attackability: 1.

### P271 Extending the SU(d) spectral-gap method to other semisimple Lie groups (AX1-053) -- STATUS: SOLVED
- Evidence: Benoist-de Saxce, "A spectral gap theorem in simple Lie groups", Invent. Math. 205 (2016). Spectral gap for algebraic (Diophantine) random walks on any compact simple Lie group, extending Bourgain-Gamburd SU(d).
- Searches done: known reference (web: spectral gap compact simple Lie groups Benoist de Saxce).

### P284 Continuity of the IDS for multidimensional continuum ergodic operators, d >= 4 (AX1-066) -- STATUS: STILL OPEN
- Update of 22 December 2026: partial progress of this project (both gates passed, not checked by a human): in every
  dimension the integrated density of states is continuous for alloy-type potentials with any non-degenerate
  single-site law of bounded support, also with atoms, and for repulsive Poisson potentials; and for every ergodic
  action of R^d it is continuous for all sampling functions outside a meagre and Haar null set. General ergodic
  potentials in d >= 4 stay open. See the problem sheet.
- Evidence:
  - Bourgain-Klein, Invent. Math. 194 (2013) solve Simon's Problem 14 for d = 1, 2, 3. "The restriction to $d=1,2,3$ ... is due to the present form of the quantitative unique continuation principle".
  - No extension to d >= 4 was found. Hits are Wegner estimates for random operators, quasi-periodic IDS, and unique continuation on graphs.
- Searches done: arXiv `abs:"integrated density of states" AND abs:"continuity" AND (abs:"unique continuation" OR abs:"Simon")` (7); `abs:"quantitative unique continuation" AND abs:"dimension" AND abs:"density of states"` (1); `abs:"density of states" AND abs:"continuity" AND (abs:"ergodic" OR abs:"quasi-periodic") A...` (1).
- Most recent source confirming openness: none newer found. The restriction quoted from Bourgain-Klein 2013 still applies (no sharp quantitative unique continuation for d >= 4 is known for this purpose).
- Added 22 December 2026: the exponent 4/3 in the unique continuation estimate of Bourgain and Klein cannot be lowered for bounded real potentials in any dimension n >= 3 (Frank-Ivanisvili arXiv:2608.00802, Theorem 1, unrefereed; short deduction on the sheet). So the route proposed in the source cannot reach any d >= 4. The question itself is open.
- Attackability: 1.

### P294 Varju's bounded-generation lemma: lower 10^13 (to 72 after a finite check at q = 2^7·3) (AX1-078) -- STATUS: STILL OPEN
- Evidence:
  - Source (Varju's appendix): "the argument we present would give 72 if the statement is checked for $q=2^7\cdot3$, e.g. by a computer program".
  - No paper reporting this computation was found. Apollonian spectral-gap and local-global papers do not optimize this constant.
- Searches done: arXiv `abs:"Apollonian" AND (abs:"spectral gap" OR abs:"bounded generation")` (3); `abs:"Apollonian" AND (abs:"strong approximation" OR abs:"congruence" OR abs:"local-global"...)` (11).
- Most recent source confirming openness: none (never addressed in print, as far as found).
- Attackability: 4. A finite computation in the Apollonian group mod 384, precise and checkable; low mathematical value (explicit constants only).

### P302 Lipschitz dependence of the Schrödinger propagator on rough potentials, other manifolds (AX2-002) -- STATUS: STILL OPEN
- Update of 22 December 2026: on the standard torus T^d the map V -> e^{it(Delta-V)} is Lipschitz on bounded subsets
  of L^p for every p > d/2 if and only if Bourgain's conjecture on eigenfunctions (P112) holds; at p = d/2 it is
  discontinuous at V = 0 for d = 3 and every even d (this project; hostile audit and blind reconstruction; see the
  sheet). Open: p > d/2 for d >= 3 (now the same question as P112), p = d/2 for odd d >= 5, other flat tori, other
  manifolds. The label stays PARTIALLY SOLVED.
- Evidence:
  - Source (Bourgain-Burq-Zworski): Lipschitz on compact sets of L^2(T^2) and on bounded sets of L^p, p > 2. "It would be interesting to investigate such properties on other manifolds". The S^2 counterexample is claimed only as "likely" (via Burq-Gerard-Tzvetkov concentration).
  - Corrected 22 December 2026 (the entry said that no paper studies this): Kerdelhué, arXiv:1312.4480 (2013, unrefereed), proves the sphere statement (Theorem 2.1, Section 3), and shows that on every manifold of dimension d >= 3, tori included, continuity fails for p < d/2 (Theorem 4.1). What remains: p >= d/2 on tori of dimension d >= 3. Other hits are observability and propagation papers.
- Worker's note on the S^2 sub-claim:
  - Take zonal V_n = 1 on an M k_n^{-1/2}-neighbourhood of the equator, so \|\|V_n\|\|_p → 0 for every p < ∞.
  - V_n commutes with L_z, so Π_k V_n Π_k is diagonal in {Y_k^m}. The highest-weight Y_k^k is an eigenvector with eigenvalue a ≈ 1.
  - One averaging step against the cluster gaps ~2k gives \|\|(e^{itΔ} - e^{it(Δ-V_n)})Y_k^k\|\| ≈ \|1 - e^{-ita}\| + O(t/k).
  - So the claim seems provable in a few pages.
- Searches done: arXiv `abs:"Bourgain" AND abs:"Burq" AND abs:"Zworski"` (1); `(abs:Schrödinger OR abs:Schrodinger) AND (abs:"rough potential" OR abs:"rough potentials" ...)` (18); `abs:"observability" AND (abs:Schrödinger OR abs:Schrodinger) AND (abs:"sphere" OR abs:"Zoll" OR ...)` (28); `(abs:Schrödinger OR abs:Schrodinger) AND abs:"propagator" AND abs:"potential" AND (abs:"continuity" OR abs:"Lipschitz") AND (...)` (2).
- Most recent source confirming openness: none found (not studied).
- Attackability: 4. The S^2 sub-claim is short and checkable; the T^d (d >= 3) or negatively curved cases are harder.

### P308 Polynomial-in-W lower bound for Lyapunov exponents of the Anderson model on a strip (AX2-008, AX3-003) -- STATUS: STILL OPEN
- Evidence:
  - Bourgain (J. Stat. Phys. 153 (2013), arXiv:1305.0176) proves a bound "roughly exponential in $W$ (while one could again conjecture that a powerlike behavior is the true answer)", for bounded densities only.
  - Binder-Goldstein-Voda arXiv:1408.0538 bound the sum of the non-negative exponents, not the smallest one.
  - Localization-length results for random band matrices (P309) do not cover the strip Anderson model at fixed disorder.
  - The Bernoulli case has no explicit bound.
- Searches done: arXiv `abs:"Lyapunov exponent" AND abs:"strip" AND (abs:"width" OR abs:"localization length")` (10); `abs:"Lyapunov exponent" AND abs:"strip" AND (abs:"width" OR abs:"Anderson")` (13); `abs:"Lyapunov exponent" AND abs:"strip" AND (abs:"lower bound" OR abs:"polynomial")` (1).
- Most recent source confirming openness: none states it explicitly. The newest relevant result found (BGV 2014) concerns sums only.
- Attackability: 1.

### P309 Localization length O(W^2) for 1D random band matrices (AX2-009) -- STATUS: SOLVED (claimed)
- Evidence:
  - Drogin arXiv:2508.05802 (2025, unrefereed): "When $W^2\ll n$, we prove that with high probability the eigenvectors of such matrices are localized and decay exponentially at the sharp scale $W^2$. Combined with the delocalization results of Yau and Yin [arXiv:2501.01718] and of Erdős and Riabov [arXiv:2506.06441], this establishes the conjectured localization-delocalization transition for a large class of random band matrices."
  - Related: Fan-Zou arXiv:2609.23389 (2026) prove Poisson bulk statistics for real Gaussian band matrices "under the (almost) sharp assumption $W^2\ll N/\log N$".
- What remains: refereeing; the general (non-Gaussian, block-free) classes.
- Searches done: arXiv `abs:"random band matrices" AND abs:"localization"` (44); `abs:"band matrices" AND (abs:"localization length" OR abs:"delocalization" OR abs:"localiz...")` (73).

### P311 Restricted spectral gap for A-B transfer matrices without arithmetic assumptions (AX2-012) -- STATUS: STILL OPEN
- Update of 22 December 2026: partial progress of this project (AI-generated proofs, one hostile audit, no independent
  reconstruction): the restricted spectral gap (0.12) holds for every small coupling without arithmetic conditions,
  for functions with frequencies in a long but finite window. The inequality for all high frequencies stays open. See
  papers/p311-gap-window-anderson-bernoulli.pdf.
- Evidence: the conjectured restricted gap (0.12) of arXiv:1307.6867 needs a non-commutative Diophantine property for non-algebraic generators. No technique beyond arithmetic heights was found (see P263).
- Searches done: arXiv `abs:"spectral gap" AND abs:"SL_2" AND abs:"non-algebraic"` (0); P183, P262 queries; full text arXiv:1307.6867 (lines 53, 96-110, 682-708).
- Most recent source confirming openness: none newer than the source (2013). Kittle 2023 (P262) avoids spectral gaps.
- Attackability: 1.

### P313 Lifespan of smooth solutions of 3D Euler (AX2-016) -- STATUS: SOLVED (claimed, negative; unrefereed)
- Evidence:
  - F. Zheng, "Finite-time blowup of the Euler equation without forcing", arXiv:2610.02509 (Oct 2026, 107 pp.; full text read). It is an exposition of a Sept 2026 manuscript cited as [9] there (public PDF, not on arXiv).
  - Theorem 1: "There exists a divergence-free u0 ∈ Cc∞ (R3 ; R3 ) whose unique maximal smooth Euler solution has lifespan T∗ = T∗ (u0 ) with 0 < T∗ ≤ T < ∞", with lim sup ‖∇u(t)‖_{L∞} = ∞.
  - The notes add: "Stability of the blowup under perturbations of the initial datum is not established here."
  - Earlier partial results:
    - Elgindi, Ann. of Math. 194 (2021) (C^{1,α} data).
    - Chen-Hou (smooth data with boundary, computer-assisted).
    - Cordoba-Martinez-Zoroa-Zheng, Ann. PDE 11 (2025) (arXiv:2308.12197; data in C^∞(R^3 \ {0}) ∩ C^{1,α} ∩ L^2).
- What remains: independent verification and refereeing (two months old at the time of checking); periodic T^3; stability and genericity.
- Searches done: arXiv `abs:"Euler" AND (abs:"blow-up" OR abs:"singularity") AND abs:"smooth" AND (abs:"computer-a...")` (17); `abs:"Euler" AND (abs:"finite-time singularity" OR abs:"finite time blow-up" OR abs:"blowup"...)` (10); `au:Martinez_Zoroa OR (au:Cordoba AND au:Zheng AND abs:"Euler")` (1); web: finite-time blowup 3D incompressible Euler smooth compactly supported initial data 2026.

### P317 Optimal Pleijel constant 2/π (Polterovich's conjecture), and better explicit improvements (AX2-020) -- STATUS: STILL OPEN
- Evidence:
  - The best explicit improvements of Pleijel's (2/j)^2 are tiny: Bourgain, IMRN 2015 (arXiv:1308.4422, ~3·10^{-9}); Steinerberger, Ann. Henri Poincare 15 (2014).
  - Polterovich's 2/π conjecture is open.
  - Recent Pleijel papers treat other operators or settings, not the constant: Charron-Lena arXiv:2105.12450; De Ponti-Farinelli-Violo arXiv:2307.13983; Frank-Helffer arXiv:2606.04951 (2026, degenerate elliptic).
- Searches done: arXiv `abs:"Pleijel"` (46, scanned); `abs:"Pleijel" AND (abs:"constant" OR abs:"improvement" OR abs:"improved")` (12).
- Most recent source confirming openness: no 2024-26 paper improves the constant. Source: "Needless to say, one can likely do better, for instance by improving the constants in Lemma 2.1, which are certainly not optimal."
- Attackability: 2 for the 2/π conjecture. Improving Bourgain's explicit ε is precise and checkable but of modest value.

### P318 Faber-Krahn-type rigorous improvements for nodal counts of random models (AX2-021) -- STATUS: STILL OPEN
- Evidence: the Nazarov-Sodin constant for random spherical harmonics / random waves is not explicit. For the random plane wave lim N/n is at most 1/(sqrt(2) pi) = 0.2251 (Swerling 1962, as quoted in Beliaev-McAuley-Muirhead, Probab. Theory Related Fields 178 (2020) 655-698, arXiv:1807.10209, Proposition 1.15; added 22 December 2026). The proof uses the Kac-Rice formula, not Faber-Krahn. A smaller bound: L. Eriksson, "Two-sided bounds for the random plane wave nodal count and a sharp circle criterion", AIRR.SCIENCE ARR-2026-5EYKERMBNP98WVZJ, 15 December 2026 (working paper, AI-assisted, unrefereed): 0.02628 < lim N/n < 0.18856 (this project checked the upper bound only; added 22 December 2026; prediction 0.0624).
- Searches done: arXiv `abs:"nodal domains" AND (abs:"Nazarov-Sodin" OR abs:"Bogomolny-Schmit" OR abs:"random plan...")` (3).
- Most recent source confirming openness: L. Eriksson, 15 December 2026 (working paper, see above): "Neither endpoint of the numerical interval in Theorem 1 is proposed to be optimal." (22 December 2026)
- Attackability: 1.

### P319 Poisson local eigenvalue statistics for Anderson-Bernoulli at all small coupling (AX2-022) -- STATUS: STILL OPEN
- Evidence: Bourgain arXiv:1308.4562 proves Poisson statistics for special algebraic small λ (via the C^k IDS of arXiv:1307.6867). The generic-λ case needs Lipschitz IDS / Minami-type bounds (P183, P322), which are unavailable.
- Searches done: arXiv `(abs:"Minami" OR abs:"Poisson statistics" OR abs:"eigenvalue statistics") AND abs:"Bernoul..."` (8); `abs:"Anderson-Bernoulli"` (16).
- Most recent source confirming openness: none newer than the source (2013/2015).
- Attackability: 1.

### P322 Minami-type two-eigenvalue estimate for 1D Anderson-Bernoulli at small disorder (AX2-025) -- STATUS: STILL OPEN
- Evidence: Bourgain arXiv:1308.4905 conjectures it. arXiv:1308.4562 handles special algebraic λ. No generic-λ result was found.
- Searches done: P319 queries (8 and 16 hits; nothing on generic λ).
- Most recent source confirming openness: none newer than the source.
- Attackability: 1.

### P323 Optimal L^2 cutoff for focusing mass-critical Gibbs measures (AX2-027, MEM-034, LD-033) -- STATUS: SOLVED
- Evidence:
  - Oh-Sosoe-Tolomeo arXiv:1709.02045 (Invent. Math. 2022): "We provide a proof for the optimality of this critical mass threshold. The proof also applies to the two-dimensional radial problem posed on the unit disc. In this case, we answer a question posed by Bourgain and Bulut (2014) on the optimal mass threshold."
  - Xian arXiv:2204.09561: normalizability on the disc "at critical mass threshold", completing the disc case.
- Searches done: arXiv `abs:"Gibbs measure" AND abs:"focusing" AND (abs:"disc" OR abs:"disk" OR abs:"unit ball") A...` (3); ids2 batch.

### P334 Positive Lyapunov exponents at intermediate coupling for weakly expanding deterministic potentials (AX2-040) -- STATUS: PARTIALLY SOLVED
- Update of 22 December 2026: solved by this project for the model x -> Kx (both gates passed, not checked by a
  human): for every integer K >= 2, every non-constant real trigonometric polynomial f and every coupling other than 0
  the Lyapunov exponent is positive at every energy, with a uniform lower bound for large coupling away from 0. For
  hyperbolic toral automorphisms the corresponding statement is false: for every hyperbolic matrix in SL_2(Z) there is
  a trigonometric polynomial with a zero of the exponent. See the problem sheet.
- Evidence:
  - Avila-Damanik-Zhang arXiv:2011.10146: for non-constant Hölder f over a subshift of finite type with a local-product ergodic measure and a fixed point (this includes the doubling map), "the Lyapunov exponent is positive away from a discrete set of energies", for every coupling. It is positive everywhere for a residual set of f, and uniformly positive for an open dense set in the locally constant / fiber-bunched classes.
  - Z. Zhang arXiv:1610.02137: uniform positivity for monotone doubling-map potentials at large coupling.
- What remains: positivity at every energy (uniform positivity) for specific f, e.g. f = cos 2πx over the doubling map, at intermediate λ. The source suggests a numerically verifiable finite-scale condition.
- Searches done: arXiv `abs:"Lyapunov exponent" AND (abs:Schrödinger OR abs:Schrodinger) AND (abs:"doubling map" O...)` (23); an earlier spelling variant (0).
- Attackability: 3. A computer-assisted check of the source's finite-scale criterion for one f at intermediate λ is precise and checkable.

### P350 Spectral gap of thin continued-fraction semigroups as the alphabet grows (AX2-050) -- STATUS: STILL OPEN
- Evidence:
  - Source (Bourgain-Kontorovich, Zaremba): "it is an extremely important open problem to understand its behavior with respect to $\cA$".
  - Calderon-Magee arXiv:2303.17950 "establish a uniform and explicit lower bound of the second eigenvalue ... of congruence coverings of the hyperbolic surface $Γ\backslash \mathbb{H}^2$ provided the limit set of $Γ$ is thick enough". That concerns Schottky groups, not the semigroups Γ_A, and not uniformity as A grows.
  - Oh-Winter and Magee-Oh-Winter give uniformity in q, not in A.
- Searches done: arXiv `abs:"continued fraction" AND abs:"spectral gap"` (7); `(abs:"Zaremba" OR abs:"continued fraction") AND abs:"spectral gap" AND (abs:"uniform" OR a...)` (1); `au:Calderón AND au:Magee` (128, scanned); `abs:"spectral gap" AND (abs:"thin" OR abs:"semigroup") AND abs:"continued fractions" AND (...)` (0).
- Most recent source confirming openness: Calderon-Magee 2023 (explicit gaps only under thickness, groups only). No uniform-in-A result found.
- Attackability: 2.

### P355 Strichartz estimates for the hyperbolic Schrödinger equation on irrational tori (AX2-055) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - ε-removal, solved (claimed). Başakoğlu-Wang arXiv:2510.03211 (2025, full text checked), Theorem 1.4. Fix d ≥ 2 and arbitrary ε_1, ..., ε_d ∈ (0,1], which covers both rational and irrational tori. For p > 2(d+2-δ(j_0))/(d-δ(j_0)),
    ‖e^{itΔ±} P_{≤N} φ‖_{L^p} ≲ N^{d/2-(d+2)/p} ‖P_{≤N}φ‖_2.
    They write: "Bourgain and Demeter [8] conjectured that the loss N^ε in (1.10) could be removed for p > 2(d+2−δ(j0))/(d−δ(j0)). We confirm this". This is exactly the source's "It is possible that the term $N^\epsilon$ is not necessary".
  - Constants on irrational tori, open. Liu-Zheng arXiv:2604.00403 (2026) prove "full range Strichartz estimates on general tori ... sharp for rational tori". No improvement exploiting irrationality was found.
- What remains: beating the rational-sharp bound K^{(2)}_{n,p,υ}(N^{-2}) when υ has rationally independent entries, below the critical exponent.
- Searches done: arXiv `abs:"Strichartz" AND (abs:"irrational" OR abs:"hyperbolic") AND (abs:"tori" OR abs:"torus"...)` (19); full text arXiv:2510.03211.
- Attackability: 3. The 2D L^4 case reduces to counting near-solutions of m_1^2 - θ n_1^2 + ... (lattice points near hyperbolas). It is precise, and badly approximable θ may give a genuine gain.

### P382 Uniform exponential mixing (Oh-Winter) for arbitrary moduli (AX3-018) -- STATUS: STILL OPEN
- Evidence:
  - Source: "We expect analogous arguments will also prove the uniform exponential mixing result in [OhWinter2014, Theorem 1.1] for arbitrary moduli."
  - Oh-Winter (JAMS 2016) and Sarkar arXiv:1903.00825 ("congruence covers ... avoiding finitely many prime ideals") cover square-free-type moduli. The counting (not mixing) analogue for arbitrary moduli is the Bourgain-Kontorovich-Magee appendix to Magee-Oh-Winter (Crelle 2019).
  - No arbitrary-moduli mixing result was found.
- Searches done: arXiv `abs:"uniform exponential mixing"` (5); `abs:"exponential mixing" AND abs:"congruence"` (5); `(abs:"exponential mixing" OR abs:"resonance-free" OR abs:"resonance free") AND (abs:"arbitrary" OR abs:"all moduli" OR abs:"non-squarefree" OR abs:"prime powers")` (20).
- Most recent source confirming openness: Sarkar 2019 (restricted moduli). Nothing later found.
- Attackability: 3. Precise; expected to be routine (expansion for arbitrary q plus Dolgopyat), but long.

### P399 Zworski's essential spectral gap conjecture (AX3-044) -- STATUS: STILL OPEN
- Evidence:
  - Known cases:
    - All convex co-compact hyperbolic surfaces: Bourgain-Dyatlov, Ann. of Math. 187 (2018).
    - Planar obstacle scattering (Vacossin).
    - Higher-dimensional hyperbolic quotients with line-porous limit sets: Cohen arXiv:2305.05022; quasi-Fuchsian: Tao 2025, Jin-Zhang-Zhang arXiv:2601.19663.
    - Complex hyperbolic: Cunningham arXiv:2609.28853.
  - The general conjecture (variable curvature, arbitrary dimension, any compact hyperbolic trapped set) is open.
- Searches done: arXiv `abs:"essential spectral gap"` (22); `(abs:"essential spectral gap" OR abs:"spectral gap") AND (abs:"negatively curved" OR ...)` (42).
- Most recent source confirming openness: Cohen-Dyatlov arXiv:2609.30261 (2026) still prove special cases: "any convex co-compact hyperbolic surface with exponent ... $δ\in (\frac25,\frac{14}{27})$ has an essential spectral gap of size $β=\tfrac78(\tfrac12-δ)+\tfrac{1}{32}δ-ε$". Cunningham 2026 works "under the hypothesis that the limit set does not contain a complex circle".
- Attackability: 1.

### P400 Jakobson-Naud conjecture: essential gap (1-δ)/2 for convex co-compact surfaces (AX3-045) -- STATUS: STILL OPEN
- Evidence: Calderon-Magee-Naud arXiv:2407.21506: "We establish a spectral gap for resonances of the Laplacian of random Schottky surfaces, which is optimal according to a conjecture of Jakobson and Naud". This holds for random surfaces only; the deterministic statement for all surfaces is open.
- Searches done: arXiv `abs:"Jakobson" AND abs:"Naud"` (3); `abs:"spectral gap" AND abs:"Schottky" AND (abs:"optimal" OR abs:"Jakobson")` (1).
- Most recent source confirming openness: Calderon-Magee-Naud 2024 (random model only). Cohen-Dyatlov 2026 gaps are far from (1-δ)/2.
- Attackability: 1.

### P401 How close can resonances lie to Re s = 1/2 for generic finite-area surfaces? (AX3-046) -- STATUS: STILL OPEN
- Evidence: a vague research direction (Phillips-Sarnak, Colin de Verdiere circle). No result on single resonances of a generic surface was found. On average more is known (corrected 22 December 2026): the sum of 1/2 - Re s over the resonances up to height T of a hyperbolic surface with kappa cusps is (kappa/2 pi) T log T + O(T) (Selberg; Kelmer, IMRN 2015, arXiv:1402.4780, Theorem 3); see also Dyatlov, J. Spectral Theory 2 (2012), arXiv:1109.3338, end of the introduction.
- Searches done: arXiv `abs:"resonances" AND (abs:"finite area" OR abs:"cusp" OR abs:"Phillips-Sarnak") AND abs:"s...` (24, scanned).
- Most recent source confirming openness: none explicit.
- Attackability: 1.

### P402 Higher-dimensional (Kleinian) extensions of the Fourier-dimension / spectral-gap results (AX3-047) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Li-Naud-Pan, Duke Math. J. 170 (2021): Fourier decay of Patterson-Sullivan measures and spectral gaps for Zariski-dense Kleinian Schottky groups. This is the Γ\H^3 case the source discusses.
  - Cohen arXiv:2305.05022: "if a fractal set in $\mathbb{R}^d$ avoids lines in a certain quantitative sense ... then it has a fractal uncertainty principle".
  - Jin-Zhang-Zhang arXiv:2601.19663: "explicit essential spectral gap for convex co-compact hyperbolic 3-manifolds arising from quasi-Fuchsian groups".
  - Added 22 December 2026: both statements hold for every Zariski-dense convex cocompact group in every dimension. Gap beyond the Patterson-Sullivan gap (refereed): Backus-Leng-Tao, Anal. PDE 18 (2025), 1769-1804, arXiv:2302.11708, Theorem 1.6. Fourier decay (unrefereed): Baker-Khalil-Sahlsten, arXiv:2407.16699, Theorem 1.9. If the limit set contains no round circle, there is a gap Im λ > -β for all δ < d (unrefereed): Z. Tao, arXiv:2403.19550v2, appendix.
- What remains (corrected 22 December 2026): a gain depending only on δ; the gap Im λ > -β for δ >= d/2 when the limit set contains a round circle.
- Searches done: arXiv `abs:"fractal uncertainty" AND (abs:"higher dimension" OR abs:"higher dimensions" OR abs:"K...")` (4); `au:Cohen AND abs:"fractal uncertainty"` (3).
- Attackability: 1.

### P411 Quasiperiodic analogue of the multi-particle "decoupling" localization result (AX3-056) -- STATUS: STILL OPEN
- Update of 22 December 2026: a negative partial result of this project for special phases of measure zero (hostile
  audit and blind reconstruction): with v = cos and theta_2 = theta_1 + 1/2 arbitrarily small contact interactions
  destroy dynamical localization. The question stays open for almost every pair of phases, for equal phases and for
  localization in the spectral sense. The label stays OPEN.
- Evidence:
  - Source (Bourgain-Kachkovskiy, two interacting quasiperiodic particles): "a similar question in the quasiperiodic case remains largely open".
  - No later paper proves localization for small interaction U throughout the single-particle localization regime for analytic quasiperiodic potentials.
- Searches done: arXiv `au:Kachkovskiy` (23, scanned); `(abs:"interacting" OR abs:"two-particle") AND (abs:"quasiperiodic" OR abs:"quasi-periodic" ...)` (295, scanned by title).
- Most recent source confirming openness: none newer than the source found.
- Attackability: 1.

### P412 FIKS conjecture: interaction-induced delocalization in the almost Mathieu two-particle model (AX3-057) -- STATUS: PARTIALLY SOLVED
- Update of 22 December 2026: second partial result of this project, verified (hostile audit and blind
  reconstruction): for v = cos(2 pi theta), Diophantine omega and |u| > 4 + 2 lambda there is s_0 > 0 such that for
  every theta_1 and every theta_2 with ||theta_2 - theta_1 - 1/2|| < s_0 the operator has absolutely continuous
  spectrum near u and ballistic pairs. A result of this type was announced by Bourgain, Jitomirskaya and Kachkovskiy
  (2018-2019; AMS abstract 1137-47-103, lecture at the IAS on 15 March 2019, item 106 of the CV of S. Jitomirskaya);
  no published proof was found. Equal phases stay open.
- Update of 22 December 2026: partial result of this project (hostile audit and blind reconstruction): for two
  particles in opposite potentials, theta_2 = theta_1 + 1/2, a contact interaction u destroys dynamical localization
  for every u outside a countable set (moments of order p > 1 are unbounded in time), for lambda > 2, Diophantine
  omega and almost every theta_1. Two particles in the same potential, the case of the numerical work, stay open. The
  label stays PARTIALLY SOLVED. The companion paper of Bourgain, Jitomirskaya and Kachkovskiy is only announced (AMS
  abstract 1137-47-103, 2018); no public version was found.
- Evidence: the source reports a companion work (BJK, then in preparation) giving absolutely continuous spectrum in a separated band for strong Hubbard interaction. The companion was not found on arXiv; if it never appeared, this partial confirmation is only announced. General regimes remain conjectural (numerics only).
- Searches done: P411 queries.
- Attackability: 1.

### P413 Localization vs delocalization at excluded energies inside the non-interacting spectrum (AX3-058) -- STATUS: STILL OPEN
- Update of 22 December 2026: partial result of this project (hostile audit and blind reconstruction): for theta_2 =
  theta_1 + 1/2 and v(theta + 1/2) = -v(theta), dynamical localization fails near the excluded energy f(0) for all
  f(0) outside a countable set, also inside the non-interacting spectrum. The type of the spectrum there and almost
  every pair of phases stay open. The label stays OPEN.
- Evidence: source: "In the case where excluded energies belong to the non-interacting spectrum, the question of localization/delocalization remains largely open." Nothing later was found.
- Searches done: P411 queries.
- Most recent source confirming openness: the source.
- Attackability: 1.

### P422 Galilean boost: more examples, and the functional set-up for mild or singular drifts (ZD-039) -- STATUS: UNCLEAR
- Evidence:
  - A programmatic remark ("it would be interesting to find more examples of this kind ... A closely related deeper problem is to investigate the correct functional set up").
  - Non-uniform-continuity results via Galilean or other boosts exist for several fluid models (Himonas-Misiolek for Euler; many later papers). Their relation to "more examples" is a matter of taste.
  - A concrete sub-target (an SQG/Boussinesq boost example in H^s) may already be done; not checked in detail.
  - Corrected 22 December 2026: non-uniform continuity of the solution map is known for both equations for s > 2, by another method: Inci, J. Differential Equations 264 (2018), 2660-2683, Theorem 1.2 (SQG); Inci, Z. Angew. Math. Phys. 69 (2018), Paper 103, Theorem 1.1 (Boussinesq).
- Searches done: arXiv `abs:"Galilean boost" OR (abs:"non-uniform" AND abs:"Euler" AND abs:"data-to-solution")` (60, scanned); `abs:"Euler" AND (abs:"non-uniform" OR abs:"nonuniform") AND (abs:"continuity" OR abs:"depe...")` (0).

### P423 Euler: non-continuity in L^2 and L^p-vorticity (Yudovich-type) well-posedness (ZD-040) -- STATUS: PARTIALLY SOLVED; revised 22 December 2026: SOLVED (claimed; negative, dimension 2)
- Update of 22 December 2026: both items have a negative answer in dimension 2 (claimed; unrefereed preprints, written
  with AI help). Item (2): Choi, arXiv:2610.37653v1, Theorem 1.1 (its Lean proof was compiled and checked by this
  project), and Hou-Qin-Song-Zhang, arXiv:2610.40553v1, Theorem 1.2 (arXiv:2610.40552 below is the companion paper).
  Item (1): by short deductions of this project (AI-generated, not checked by a human) the solution operator has no
  continuous extension to L^2(R^2) (also proved in Lean) or to L^2(T^d), d >= 2 (from a manuscript of Tao Tao and
  Haiqi Zhang). Open: the L^2 question for finite-energy flows on R^d, d >= 3. See hunt-2026-12-20/lit-checks/P423.md.
- Evidence: L^p vorticity non-uniqueness without forcing is now claimed.
  - Bruè-Colombo-Kumar arXiv:2408.07934 (Duke Math. J. 175 (2026)): "nonuniqueness of $L^\infty L^2$ weak solutions with vorticity in $L^\infty L^p$ for some $p>1$".
  - Choi arXiv:2610.37653 (Oct 2026, unrefereed): "two distinct solutions ... with the same initial vorticity in $\bigcap_{1\le p<\infty}L^p(\mathbb R^2)$".
  - Hou-Qin-Song-Zhang arXiv:2610.40552 (Oct 2026, unrefereed): a sharp uniqueness/non-uniqueness dichotomy (Yudovich-type envelopes) for neutral vortex arrays.
  - Forced non-uniqueness: Vishik (2018).
- What remains (revised 22 December 2026): the L^2 question for finite-energy flows on R^d, d >= 3; refereeing of the 2026 preprints.
- Searches done: arXiv `abs:"Yudovich" AND (abs:"non-uniqueness" OR abs:"nonuniqueness")` (4); `abs:"Euler" AND abs:"vorticity" AND (abs:"non-uniqueness" OR abs:"nonuniqueness") AND (abs...)` (10); id lookups 2408.07934, 2610.37653, 2610.40552.
- Attackability: 2.

---

## Problems with attackability >= 4

- **P212 (5)** -- Bourgain-Brezis Open Problem 3, minimal r(n). The deep status holds an unaudited complete reduction (Theorem A: r(n) = max(n#n, n+1)) plus exact certificates for n <= 9. What remains is an audit and write-up of a short argument.
- **P213 (4)** -- Bourgain-Brezis Open Problem 4, subspaces generated by singular elements. Clean partial answers exist (threshold C(n,2)+2, n = 2, generic case); the n = 3 classification is a natural companion to the P212 paper.
- **P129 (4)** -- Gelfand's question: local-in-time quasi-invariance of the free Gaussian measure under focusing 1D NLS with p > 6. Not stated anywhere. It plausibly follows in a few pages from the sigma-finite Gibbs density and Galerkin-Liouville invariance on H^σ-balls. Risk: folklore.
- **P262 (4)** -- a.c. Furstenberg measure for Anderson-Bernoulli at small λ. Kittle's 2023 criterion (Theorem 1.6) has never been applied to A-B cocycles. Checking χ ~ λ^2, the entropy, and the height-controlled splitting rate could give a.c. for many algebraic (E, λ). This is a new class beyond Bourgain's Pisot-type λ, though with no C^k regularity.
- **P294 (4)** -- Varju's constant 10^13 to 72 via a finite computation mod 384 in the Apollonian group. Feasible and checkable, but of low value.
- **P302 (4)** -- Bourgain-Burq-Zworski: non-Lipschitz (indeed non-continuous) dependence of the propagator on L^p-small potentials on S^2. A zonal-tube potential plus highest-weight harmonics (worker's note) seems to settle the "likely" claim in a few pages.

(Next tier, attackability 3: P179, P257, P334, P355, P382.)
