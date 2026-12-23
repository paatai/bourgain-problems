# BOURGAIN72: Bourgain-posed problems distilled from the arXiv abstract leads (LD catalog)

Input: `catalog/arxiv_abstract_leads.md` (345 arXiv papers whose abstracts mention Bourgain near question/problem/conjecture/asked; full abstracts in the raw API XML). Every lead whose abstract attributes a question, problem or conjecture to Bourgain (alone or with coauthors) was followed. Where the abstract did not identify the problem, the lead's PDF was opened, and where possible Bourgain's own paper as well.

Result: **51 distinct problems** (LD-001 to LD-051) and **1 EXCLUDED-OWNER** item (LD-052). The appendix lists leads that mention Bourgain but do not concern a problem posed by, or named after, Bourgain; these are not counted.

Conventions
- Text in quotation marks is verbatim from the source named right after it. "abs" means the arXiv abstract as served by the arXiv API, with its TeX markup kept. Otherwise the section of the PDF is given.
- PDF text was extracted with pdftotext, which flattens formulas. Formulas that appear inside PDF quotes are therefore given outside the quotation marks in square brackets `[...]` as our gloss; exponents and indices flattened by extraction (for example "Td" for T^d) are restored. No words are changed. "..." marks an omission.
- Dates are arXiv v1 dates from the API metadata.
- Status signals: OPEN, PARTIAL, SOLVED, DISPROVED (solved in the negative), EXCLUDED-OWNER.
- Attackability tags:
  - **concrete**: a precise, checkable target with a plausible 72-hour line of attack by a strong analyst with computer help.
  - **niche**: precise but specialist; incremental progress is conceivable.
  - **famous/hard**: well known and difficult.
- "(not opened)" means we did not read Bourgain's original; the attribution then rests on the lead paper cited.

## Summary table

| ID | Name | Area | Status signal | Attackability |
|---|---|---|---|---|
| LD-001 | BDFKK sumset exponent in {0,...,m}^d | additive combinatorics | OPEN for m >= 3 (m = 1, 2 solved) | concrete |
| LD-002 | Sine-sum problem (Bohr; named Bourgain–Konyagin) | harmonic analysis | OPEN: N^{4/7-o(1)} <= msin(N) <= C N^{2/3} | niche/hard |
| LD-003 | Bourgain-Clozel-Kahane sign-uncertainty constants | Fourier analysis | OPEN except d = 12 | concrete (rigorous numerics); exact values hard |
| LD-004 | Bourgain's uniform L^p conjecture for eigenfunctions on T^2 | lattice points / spectral | PARTIAL (p < 6, weak L^6, sharp J_3); OPEN p >= 6, J_k for k >= 4 | famous/hard (niche sub-targets) |
| LD-005 | Bourgain's eigenfunction (discrete restriction) conjecture on T^d | lattice points / spectral | PARTIAL; OPEN middle ranges (d = 3, 4, 5) | famous/hard (niche sub-ranges) |
| LD-006 | Bourgain's periodic Strichartz conjecture (incl. 1993 question on T^1) | dispersive PDE / harmonic | SOLVED d = 1; OPEN d >= 2 | niche/hard |
| LD-007 | Threefold additive energy on circles (Bombieri-Bourgain; BD Questions 2.13-2.14) | additive comb. / lattice points | SOLVED | - |
| LD-008 | Bourgain-Demeter additive energy on spheres | additive comb. / incidences | S^2 SOLVED; lattice S^3 OPEN; general S^{n-1}, n >= 4 OPEN (no lead) | concrete / niche |
| LD-009 | Bourgain-Demeter-Kemp decoupling for smooth surfaces in R^3 | decoupling | SOLVED | - |
| LD-010 | BMSW dimension-free discrete cube maximal bounds, p in (1, 3/2] | harmonic analysis | SOLVED | - |
| LD-011 | Bourgain-Lewko question on uniformly bounded psi_2 systems | harmonic analysis | SOLVED | - |
| LD-012 | Bourgain-Chang questions on nonlinear Roth in F_p | additive combinatorics | SOLVED | - |
| LD-013 | Bourgain's point-line incidence conjecture in R^3 | incidence geometry | SOLVED | - |
| LD-014 | Bourgain's 2005 prime-field questions (curve incidences, A(A+1), expanders) | sum-product | PARTIAL / OPEN | niche |
| LD-015 | Bourgain: ergodic averages along squares in L^1 | ergodic theory | SOLVED (negative) | - |
| LD-016 | Bourgain's complete-graph L^1 cutoff for repeated averaging | probability | SOLVED | - |
| LD-017 | Bourgain-Rudnick L^2 restriction conjecture | spectral geometry | PARTIAL; OPEN d >= 4 in general | concrete (S^3 in T^4) / famous/hard |
| LD-018 | Bourgain-Rudnick lattice points in small caps | number theory | PARTIAL | famous/hard |
| LD-019 | Bourgain-Rudnick question on hypersurfaces in nodal sets | spectral geometry | PARTIAL | niche |
| LD-020 | Bourgain-Rudnick-Sarnak conjectures on lattice points on S^2 | number theory | OPEN (conditional / averaged results) | famous/hard |
| LD-021 | Bourgain's slicing problem | convex geometry | SOLVED | - |
| LD-022 | Bourgain's L_infinity-space problem (LNM 889, Problem 4) | Banach spaces | SOLVED (negative) | - |
| LD-023 | Bourgain's universal reflexive space problem | Banach spaces | SOLVED | - |
| LD-024 | BCLT Memoir problem on spreading models | Banach spaces | SOLVED (negative) | - |
| LD-025 | BCLT conjecture on c_0(X) | Banach spaces | DISPROVED | - |
| LD-026 | Bourgain-Tzafriri conjecture (equivalent to Kadison-Singer) | operator theory | SOLVED | - |
| LD-027 | Bourgain-Tzafriri infinite-dimensional restricted invertibility | operator theory | PARTIAL | niche |
| LD-028 | Bourgain's 1985 question on low-dimensional embeddings | metric geometry | SOLVED | - |
| LD-029 | Bourgain-Figiel-Milman metric Ramsey problem | metric geometry | SOLVED | - |
| LD-030 | Bourgain's energy-supercritical GWP/scattering conjecture | dispersive PDE | DISPROVED (NLS, d >= 3) | - |
| LD-031 | Bourgain's weak-turbulence problem on T^2 | dispersive PDE | OPEN | famous/hard |
| LD-032 | Bourgain 1993: quadratic NLS in L^2(T^2) | dispersive PDE | SOLVED | - |
| LD-033 | Bourgain-Bulut optimal mass threshold | dispersive PDE / Gibbs measures | SOLVED | - |
| LD-034 | Bourgain's full-dimensional invariant tori (2D analogue) | KAM for PDE | SOLVED (claimed) | - |
| LD-035 | Bourgain's conjectured optimal stability time | Hamiltonian PDE | PARTIAL | niche |
| LD-036 | Bourgain's diffusion-bound problem for nonlinear Anderson model | disordered systems | SOLVED (claimed) | - |
| LD-037 | Bourgain's IDS Hoelder-regularity problems (Lett. Math. Phys. 2000) | spectral theory | PARTIAL | niche/hard |
| LD-038 | Bourgain-Kenig: lattice Anderson-Bernoulli localization, d >= 2 | spectral theory | SOLVED | - |
| LD-039 | Bourgain-Li: Euler LWP in borderline Besov spaces | fluids | SOLVED (claimed) | - |
| LD-040 | Bourgain-Burq-Zworski observability on T^n, n >= 3, V in L^infinity | control / spectral | OPEN | niche/hard |
| LD-041 | Bourgain-Spencer conjecture | stochastic homogenization | OPEN | niche/hard |
| LD-042 | Bourgain-Wolff boundary unique continuation (smooth case) | harmonic functions | DISPROVED | - |
| LD-043 | Bourgain-Brezis conjecture for Hodge systems | function spaces / PDE | PARTIAL (refereed); the whole range is claimed in arXiv:2608.07845 (corrected 22 December 2026, see P210) | - |
| LD-044 | Bourgain-Brezis sum-space estimate (Brezis Open Problem 7.1) | function spaces | DISPROVED | - |
| LD-045 | Bourgain-Brezis optimal Lorentz estimate for div-curl | function spaces | SOLVED | - |
| LD-046 | Bourgain-Brezis 2003 question on spaces X between W^{1,n} and BMO | function spaces | PARTIAL | niche |
| LD-047 | Ambrosio-Bourgain-Brezis-Figalli Gamma-limit question | calculus of variations | SOLVED | - |
| LD-048 | BGS strong approximation for Markoff triples mod p | number theory | PARTIAL (all p > 3.448*10^392 and p < 10^6) | famous/hard |
| LD-049 | BGS question: Markoff mod-p graphs an expander family? | number theory / graphs | OPEN | famous/hard |
| LD-050 | BGS conjecture on prime points in orbits | number theory | PARTIAL | famous/hard |
| LD-051 | Bourgain-Kontorovich local-global conjecture for restricted continued fractions | number theory | DISPROVED | - |
| LD-052 | Bourgain's L^1-norm problem for normalized exponential sums | harmonic analysis | EXCLUDED-OWNER | EXCLUDED-OWNER |

---

## A. Additive combinatorics, Fourier analysis, lattice points

### LD-001 BDFKK sumset exponent on {0,...,m}^d
- Posed in: J. Bourgain, S. Dilworth, K. Ford, S. Konyagin, D. Kutzarova, "Explicit constructions of RIP matrices and related problems", Duke Math. J. 159 (2011); arXiv:1008.4535, §5, remark after Theorem 5.
- Statement:
  - Bourgain et al.: "Likely, inequality (5.1) holds with τ = τ ′ . This was proved in the case M = 2 by Woodall [47]." (arXiv:1008.4535 §5). [Gloss: (5.1) is |A+B| >= (|A||B|)^τ for A, B ⊂ C = {0,...,M-1}^d; τ′ = log(2M-1)/(2 log M) is the exponent attained at A = B = C.]
  - Lead: "Bourgain, Dilworth, Ford, Konyagin, and Kutzarova [BDF+ 11] proved that" [p_m ≥ τ_m] "and expressed the ... opinion that equality in (1) likely holds for all m ∈ N." (arXiv:2606.07946 §1; the "..." covers formula debris from extraction). [Gloss: p_m is the largest exponent with |A+B| >= (|A||B|)^{p_m} for all A, B ⊂ {0,...,m}^d and all d; (1) is the upper bound p_m <= log(2m+1)/(2 log(m+1)) from A = B = {0,...,m}^d; τ_m solves 1 + (m(m+1))^{τ_m} = (m+1)^{2τ_m}. The question is whether p_m = log(2m+1)/(2 log(m+1)).]
  - Lead abstract: "...implies an affirmative answer to a question of Bourgain, Dilworth, Ford, Konyagin, and Kutzarova \cite{BDFKK} on the sizes of sumsets in product sets." (arXiv:2606.07946 abs)
- Status evidence:
  - SOLVED m = 1: Woodall (1977), as cited in arXiv:1008.4535.
  - SOLVED m = 2: arXiv:2404.04486 (Becker, Ivanisvili, Krachun, Madrid; 2024-04; Combinatorica 2025). They prove [|A+B| >= (|A||B|)^{log 5/(2 log 3)} for all A, B ⊆ {0,1,2}^d] and record: "it was also asked whether we have equality in (1.5) for n = 2". The proof reduces the case to a max-convolution inequality for monotone sequences, then to a "geometric block" case through a max-tie analysis.
  - PARTIAL, all m: arXiv:2606.07946 (Hosle, 2026-06-06) proves the sufficient max-convolution inequality "for all $m \in \mathbb{N}$ via a comparison of Stolarsky means" in the geometric block case, and also "when one sequence has only two non-zero terms" (abs). On the limits of the m = 2 method: "Their m = 2 proof of this case uses Descartes’s rule of signs, and does not extend already to m = 3." (§1)
  - OPEN for every m >= 3. Latest: 2606.07946 (2026-06-06). The general max-tie reduction from arbitrary monotone sequences to block sequences is missing for m >= 3.
- Attackability: **concrete**.
  - BDFKK's tensorization reduces the question to a finite-dimensional max-convolution inequality (with an explicit exponent q_m) for two non-increasing nonnegative sequences of length m+1. The first open case is m = 3.
  - A computer can search for counterexamples (non-smooth optimization over a 7-8 dimensional cone) or certify the inequality on a grid.
  - A proof could combine Hosle's block case with an m = 3 analogue of the BIKM max-tie reduction.

### LD-002 Sine-sum problem (Bohr; named the Bourgain–Konyagin sine-sum problem)
- Posed in: The question is Bohr's, recorded as Problem 54 in Montgomery's 1994 book. The name Bourgain–Konyagin was coined in arXiv:2612.02554 "in recognition of the upper and lower bounds of Bourgain and Konyagin". Bourgain's input is J. Bourgain, "Sur les sommes de sinus", Publ. Math. Orsay 83-01 (1983) (not opened). Attribution caveat: named after Bourgain, not posed by him.
- Statement:
  - "We refer to the problem of determining the order of msin (N ) as the Bourgain–Konyagin sine-sum problem, in recognition of the upper and lower bounds of Bourgain and Konyagin discussed below. The original question is attributed to Harald Bohr" (arXiv:2612.02554 §I.1). [msin(N) = inf over N-element sets A of positive integers of max_t |Σ_{a∈A} sin(2πat)|.]
  - "In 1983, Bourgain used a probabilistic construction to produce sets of positive integer frequencies satisfying" [msin(N) ≪ N^{2/3}] (§I.1).
- Status evidence:
  - PARTIAL: Konyagin (East J. Approx. 1997) proved [msin(N) ≫ (N log N/ log log N)^{1/2}], per 2612.02554.
  - PARTIAL: arXiv:2612.02554 (Hu, 2026-12-01) proves "$\max_{t\in\mathbb R/\mathbb Z}|\sum_{a\in A}\sin(2πat)|\gg N^{4/7}/(\log(2N))^{9/7}$, a fixed power improvement over the square-root bound in the Bourgain--Konyagin sine-sum problem" (abs). This answers the fixed-power question in the comments to Problem 81 of Green's open-problems list.
  - OPEN (2026-12-01): "The exact order remains undetermined." (§I.1). The author's belief: "This has led the author to believe that 2/3 may indeed be the optimal exponent for the general Bourgain–Konyagin sine-sum problem" (§I.1).
- Attackability: **niche/hard**.
  - The gap is 4/7 versus 2/3. Bourgain's Theorem 2 shows 2/3 is a barrier for independent random selection, so beating it needs a structured construction.
  - Exact values of msin(N) for small N are computable and could test the 2/3 prediction, but that is heuristic evidence only.

### LD-003 Bourgain-Clozel-Kahane sign-uncertainty constants
- Posed in: J. Bourgain, L. Clozel, J.-P. Kahane, "Principe d'Heisenberg et fonctions positives", Ann. Inst. Fourier 60 (2010) 1215-1232: abstract, introduction and §§1-3 (opened).
- Statement:
  - Original: "We consider a natural problem concerning Fourier transforms. In one variable, one seeks functions f and fˆ, both positive for | x |⩾ a and vanishing at 0. What is the lowest bound for a ? In higher dimension, the same problem can be posed by replacing the interval by a ball of radius a." (BCK 2010, English abstract)
  - On their own bounds: "Ils sont loin d’être optimaux." (BCK 2010, Introduction)
  - Lead: "No sharp bound is known, or even conjectured, in any other dimension." (arXiv:1712.04438 abs); "A+ (1) remains a mystery." (arXiv:1712.04438 §1)
- Status evidence:
  - PARTIAL: BCK (2010) prove a strictly positive lower bound and upper/lower bounds of order sqrt(d).
  - SOLVED d = 12: arXiv:1712.04438 (Cohn-Gonçalves, 2017-12-12): "We prove an optimal bound in twelve dimensions for the uncertainty principle of Bourgain, Clozel, and Kahane." [r1 r2 >= 2, sharp; that is, A_+(12) = sqrt 2.] The same paper conjectures A_+(28) = 1.985406934891049... from numerics (§2), and states Conjecture 1.5 on the limit of A_±(d)/sqrt d.
  - PARTIAL:
    - arXiv:1904.11328 (2019-04-25): bandlimited analogue.
    - arXiv:2003.10771 (2020-03-24): generalizations and numerics.
    - arXiv:2006.00959 (2020-06-01): "first proposed by Bourgain, Clozel and Kahane in 2010" (abs); sharp constants for some generalized versions.
    - arXiv:2210.01684 (2022-10-04): "asymptotically sharp version ... for polynomials of sublinear degree times a Gaussian" (abs).
  - OPEN for all d ≠ 12, including d = 1. No lead claims another exact value.
- Attackability: **concrete** for rigorous numerics; **famous/hard** for exact values.
  - Rigorous computer-assisted upper bounds are plausible in 72 hours: Gaussian times Hermite/Laguerre polynomials, with sign changes certified by interval arithmetic. Lower bounds need new ideas.
  - Exact values beyond d = 12 need modular-form or Poisson-type summation formulas (cf. the conjectured d = 28 formula).

### LD-004 Bourgain's uniform L^p conjecture for eigenfunctions on T^2 (and J_k on lattice circles)
- Posed in: J. Bourgain, "Eigenfunction bounds for the Laplacian on the n-torus", IMRN 1993 (not opened). Restated in J. Bourgain, "Moment inequalities for trigonometric polynomials with spectrum in curved hypersurfaces", Israel J. Math. 193 (2013), arXiv:1107.1129, remark after Corollary 4 (opened).
- Statement:
  - Bourgain: "It is conjectured that for eigenfunctions of Tn , n ≥ 2, there is a uniform bound" [‖φ‖_p ≤ C(p)‖φ‖_2 for p < 2n/(n−2) (3.8)] "If n = 2, (3.8) is known to hold for p ≤ 4 (due to Zygmund-Cook) but for no exponent p > 4." (arXiv:1107.1129, remark after Cor. 4)
  - Lead: "Bourgain [7] conjectured" [‖F‖_p ≤ C_p‖F‖_2, 1 ≤ p < ∞ (1.10), for eigenfunctions F on T^2] "Theorem 1.2 confirms (1.10) for 1 ≤ p < 6 and reaches p = 6 in weak form." (arXiv:2610.37423 §1). Its abstract: "This extends the classical uniform $L^4$ bounds of Cooke and Zygmund and confirms Bourgain's conjecture in this range."
  - On the additive-energy form [J_k(P_n) ≤ C_k|P_n|^k (1.13)]: "For k = 3, Theorem 1.1 proves (1.13). For k ≥ 4, the conjecture remains open." (arXiv:2610.37423 §1)
- Status evidence:
  - PARTIAL: Li-Yung, [‖F‖_6 ≤ C (log(2+|P_n|))^{1/6}‖F‖_2] (cited in 2610.37423).
  - PARTIAL: arXiv:2610.37423 (Xie-Zhang, 2026-10-27; v2 2026-11-20):
    - uniform bounds for 1 ≤ p < 6, weak-type at p = 6, and the sharp J_3(P_n) ≤ C|P_n|^3;
    - Theorem 5.1: [J_k(P_n) ≤ C|P_n|^{2k−3−δ}] for k ≥ 4, with "For simplicity, we do not attempt to optimize the power-saving exponent. Reaching the conjectured bound (1.13) appears to require new methods." (arXiv:2610.37423, just before Theorem 5.1)
  - OPEN: the strong-type bound for every p >= 6, and J_k ≤ C|P_n|^k for k >= 4. Latest: 2610.37423 (2026-10-27).
- Attackability: **famous/hard** for the full conjecture.
  - Niche sub-targets: an explicit or improved δ for k = 4 in [J_4(P_n) ≤ C|P_n|^{5−δ}]; upgrading weak-type L^6 to strong type for restricted coefficient classes.

### LD-005 Bourgain's eigenfunction (discrete restriction) conjecture on T^d, d >= 3
- Posed in: J. Bourgain, IMRN 1993 [Bou93a] (not opened). Restated as Conjecture 2.6 in J. Bourgain, C. Demeter, "The proof of the l^2 decoupling conjecture", Ann. of Math. 182 (2015), arXiv:1403.5335 §2.3 (opened).
- Statement:
  - Bourgain-Demeter: "In [8], the first author made the following conjecture about the eigenfunctions of the Laplacian on the torus and found some partial results" [Conjecture 2.6: for n ≥ 3, p ≥ 2n/(n−2), ‖Σ_{ξ∈F_{n,N²}} a_ξ e(ξ·x)‖_{L^p(T^n)} ≲_ε N^{(n−2)/2 − n/p + ε}‖a‖_{ℓ²}] (arXiv:1403.5335 §2.3)
  - Lead: "Bourgain in [Bou93a] asked how large such functions can be in" [L^p] (arXiv:2603.10927 §1)
- Status evidence:
  - PARTIAL (2014-15): proved with ε-loss for p ≤ 2(d+1)/(d−1) (decoupling) and for p ≥ 2(d−1)/(d−3), d ≥ 4 (arXiv:1403.5335 Theorem 2.7: "Let n ≥ 4. The inequality (11) holds for p ≥" [2(n−1)/(n−3)]).
  - PARTIAL: arXiv:2603.10927 (Pezzi, 2026-03-11; v2 2026-04-06): "We prove the discrete restriction conjecture holds with no loss when $p>\frac{2d}{d-4}$ and $d\geq 5$." (abs), plus "results with a logarithmic loss that hold in a wider range of $p$" (abs).
  - PARTIAL, d = 3: arXiv:2508.05573 (Germain-Myerson-Pezzi, 2025-08-07): "the cases p = ∞ and p = 4 can be easily settled ... It is difficult to do better than interpolating between these two bounds, but this was achieved recently by Mudgal" (§1). Also new cases of a related spectral-projector conjecture, and removal of ε-losses.
  - OPEN: the middle ranges [2(d+1)/(d−1) < p < 2(d−1)/(d−3)]: d = 3, 4 < p < ∞ (beyond Mudgal-type gains); d = 4, 10/3 < p < 6; d = 5, 3 < p < 4. Also ε-removal outside Pezzi's ranges.
- Attackability: **famous/hard** overall.
  - Niche sub-targets: widen Pezzi's no-loss range (circle method); in d = 3, beat interpolation at specific p using incidence bounds in the style of Mudgal.

### LD-006 Bourgain's periodic Strichartz conjecture (no-loss subcritical range), including the 1993 question on T^1
- Posed in:
  - J. Bourgain, "Fourier transform restriction phenomena for certain lattice subsets and applications to nonlinear evolution equations, Part I", GAFA 3 (1993) [Bou93];
  - J. Bourgain, "Analysis, results and problems related to lattice points on surfaces", Contemp. Math. 208 (1997; Riverside 1995 proceedings), cited as [15] in arXiv:2509.23965.
  - Neither opened.
- Statement:
  - T^1: "Regarding" [p < 6] ", in the same paper [Bou93], Bourgain raised the question of whether" [K_p(N)] "is bounded for" [p < 6] (arXiv:2609.18670 §1; the PDF font renders "(" ")" "<" as "p" "q" "ă"). [K_p(N) is the best constant in ‖Σ_{|n|≤N} a_n e(nx+n²t)‖_{L^p(T²)} ≤ K_p(N)‖a‖_{ℓ²}.]
  - T^d: "Bourgain’s conjectured periodic Strichartz estimate [15], which claim that, if" [0 < p < 2(d+2)/d, then for some C_{d,p} > 0 and for all u_0 ∈ L²(T^d) there holds ‖e^{itΔ}u_0‖_{L^p(T_t×T^d_x)} ≤ C_{d,p}‖u_0‖_{L²(T^d)}] (arXiv:2509.23965 §1.3.2)
- Status evidence:
  - SOLVED d = 1: arXiv:2609.18670 (Deng-Fan-Guo-Guo, 2026-09-16): "we prove the sharp Strichartz estimates for the Schrödinger equation on the one-dimensional torus." ... "The latter answers a question by Bourgain \cite{Bourgain93}." (abs). They obtain K_p(N) ≲_p 1 for p < 6 and the sharp K_6(N) ≲ (log N)^{1/6}, "giving an affirmative answer to the above-mentioned open problem of Bourgain [Bou93]" (§1). Li-Yung obtained this independently.
  - PARTIAL d >= 2: the ε-loss versions follow from Bourgain-Demeter decoupling (2015).
  - OPEN d >= 2, uniform no-loss bound below the critical exponent. Stated as a conjecture in arXiv:2509.23965 (Burq-Zhu, 2025-09-28, v2 2025-10-22): "These bounds are far weaker than Bourgain's conjectured periodic Strichartz estimates, yet remain highly nontrivial." (abs). We did not check whether non-lead literature has settled the d = 2 sub-case.
- Attackability: **niche/hard**. The first open case is d = 2, p < 4. The T^1 method of 2609.18670 is the natural template.

### LD-007 Threefold additive energy on circles and convex curves (Bombieri-Bourgain; Bourgain-Demeter Questions 2.13-2.14)
- Posed in: E. Bombieri, J. Bourgain, "A problem on sums of two squares", IMRN 2015 (not opened). Restated as Questions 2.13-2.14 in Bourgain-Demeter arXiv:1403.5335 §2 (opened).
- Statement: "A positive answer to Question 2.13 would have surprising applications to Number Theory. In particular it would answer the following question posed in [7]. Question 2.14. Let N be a positive integer. Does (18) hold when Λ are the lattice points on the circle" [N^{1/2}S^1]"?" (arXiv:1403.5335 §2). [(18) is E_3(Λ) ≲_ε |Λ|^{3+ε}, asked in Question 2.13 for arbitrary Λ on S^1 or on the parabola P^1.]
- Status evidence:
  - PARTIAL: arXiv:1711.01202 (Li, with an appendix joint with Bourgain; 2017-11-03): "prove the conjectural bound for the sixth-order correlation of the integer solutions of the equation $x^2 + y^2 = m$ in an extremal case" (abs).
  - SOLVED: arXiv:2608.12316 (Cushman-Demeter-Wu, 2026-08-12) prove J_3(γ(X)) ≪_ε |X|^{3+ε} for convex curves, and "settle a conjecture from Krishnapur-Kurlberg-Wigman and Bombieri-Bourgain concerning lattice points on dilates of the unit circle" (abs).
  - SOLVED (sharp): arXiv:2610.37423 (Xie-Zhang, 2026-10-27) prove J_3(P_n) ≤ C|P_n|^3: "This establishes the optimal bound suggested by Krishnapur--Kurlberg--Wigman and Bombieri--Bourgain." (abs)
- Attackability: none (solved). The continuation is J_k for k >= 4; see LD-004.

### LD-008 Bourgain-Demeter additive-energy questions for points on spheres
- Posed in:
  - Bourgain-Demeter, "New bounds for the discrete Fourier restriction to the sphere in 4D and 5D", IMRN 2015, arXiv:1310.5244: §1 and Remark 3.2;
  - Bourgain-Demeter, arXiv:1403.5335 §2: Question 2.12 and display (17).
  - Both opened.
- Statement:
  - Lattice S^3: "Remark 3.2. Note that the expected result is" [E(Λ) ≲_ε N^ε|Λ|² for sets Λ of lattice points on the sphere of radius N in R^4] (arXiv:1310.5244 §3). And: "when n = 4, L4 is precisely the right space to consider; getting the sharp L4 estimate would completely solve Conjecture 1.1." (arXiv:1310.5244 §1)
  - Arbitrary finite sets: "We thus ask Question 2.12. Is it true that" [E_2(Λ) ≲_ε |Λ|^{2+ε} for each finite Λ ⊂ S^2]"? One can ask the same question for" [P^{n−1} and S^{n−1}] "when n ≥ 4. The right conjecture seems to be" [E_2(Λ) ≲_ε |Λ|^{(3n−5)/(n−1)+ε} (17)] (arXiv:1403.5335 §2). The same passage adds that for Λ ⊂ P^3 this "follows from the aforementioned result in [1], and in fact there is no Λǫ loss this time."
- Status evidence:
  - SOLVED, Question 2.12 (S^2): arXiv:2608.14467 (Jing-Wu, 2026-08-14) prove [E(X) ≪ (#X)^{2+ε} for finite X on an algebraic surface Z(F) not concentrating on lines]: "In particular, this answers a question of Bourgain and Demeter concerning finite subsets of the unit sphere." (abs)
  - PARTIAL, lattice S^3: arXiv:2105.06925 (Mudgal, 2021-05-14). The current abstract gives "at most $O_ε(m^ε|A|^{2 + 1/3 - 1/1392})$ solutions to the equation $a_1 + a_2 = a_3 + a_4,$ with $a_1, \dots, a_4 \in A$. This improves upon a result of Bourgain and Demeter, and makes progress towards one of their conjectures." (abs; the v2 PDF had 1/2766). Mudgal's Conjecture 1.1 is [E_{2,2}(A) ≪_ε m^ε|A|² for A ⊂ S_{4,m}].
  - OPEN: the lattice S^3 conjecture (latest lead 2105.06925). Display (17) for S^{n−1}, n >= 4 (and P^{n−1}, n >= 5) is addressed by no lead.
- Attackability: **concrete / niche**.
  - Improving Mudgal's exponent 1/1392 is a concrete numerical target (incidence bounds plus the Siegel mass formula).
  - (17) on S^3 for arbitrary finite sets [|Λ|^{7/3+ε}], by a four-dimensional version of the Jing-Wu partitioning argument, is a plausible research target.

### LD-009 Bourgain-Demeter-Kemp decoupling conjecture for smooth surfaces in R^3
- Posed in: J. Bourgain, C. Demeter, D. Kemp, "Decouplings for real analytic surfaces of revolution", GAFA Seminar Notes, Vol. I (2020) 113-125 (not opened; reference verified in arXiv:2110.08441).
- Statement: "In [5], Bourgain, Demeter and Kemp proposed a conjecture." (arXiv:2110.08441 §1). Abstract: "we prove a decoupling inequality for (a compact piece of) every smooth surface in $\mathbb{R}^3$, which in particular solves a conjecture of Bourgain, Demeter and Kemp."
- Status evidence:
  - PARTIAL: arXiv:2104.00128 (Li-Yang, 2021-03-31), mixed-homogeneous polynomials: "partially answers a conjecture of Bourgain, Demeter and Kemp" (abs).
  - SOLVED: arXiv:2110.08441 (Li-Yang, 2021-10-16).
- Attackability: none (solved).

### LD-010 BMSW: dimension-free discrete cube maximal bounds for p in (1, 3/2]
- Posed in: J. Bourgain, M. Mirek, E. M. Stein, B. Wróbel, "Dimension-free estimates for discrete Hardy-Littlewood averaging operators over the cubes in Z^d", Amer. J. Math. 141 (2019) 857-905 (reference verified in arXiv:2609.24030).
- Statement: "The dimension-free estimate for the discrete Hardy–Littlewood maximal function in Theorem 1.1 was proved by the first and third authors together with Bourgain and Stein in [3] for p ∈ (3/2, ∞], leaving open the dimension-free bounds (1.1) in the remaining" [range p ∈ (1, 3/2]] (arXiv:2609.24030 §1). Abstract: "answering a question that had been open for a while".
- Status evidence: SOLVED. arXiv:2609.24030 (Mirek-Szarek-Wróbel, 2026-09-21) proves dimension-free ℓ^p bounds "for all $p\in(1,\infty]$" (abs).
- Attackability: none (solved).

### LD-011 Bourgain-Lewko question on uniformly bounded psi_2 orthonormal systems
- Posed in: J. Bourgain, M. Lewko, "Sidonicity and variants of Kaczmarz's problem", arXiv preprint (April 2015), cited in arXiv:1602.02430 (not opened).
- Statement: "In answer to a question raised recently by Bourgain and Lewko, we show, with their paper's terminology, that any uniformly bounded $ψ_2 (C)$-orthonormal system ... is 2-fold tensor Sidon." (arXiv:1602.02430 abs)
- Status evidence: SOLVED. arXiv:1602.02430 (Pisier, 2016-02-07).
- Attackability: none (solved).

### LD-012 Bourgain-Chang questions on nonlinear Roth configurations in F_p
- Posed in: J. Bourgain, M.-C. Chang, "Nonlinear Roth type theorems in finite fields", Israel J. Math. 221 (2017) (not opened).
- Statement:
  - "(3) In a different direction, can one replace the polynomials P1 , P2 in the first question (1) by rational functions? The first question (1) is answered by Peluse [18] and independently by Dong, Li and Sawin [5]." (arXiv:2401.01137 §1, listing the Bourgain-Chang questions)
  - "Bourgain and Chang recently showed that any subset of $\mathbb{F}_p$ of density $\gg p^{-1/15}$ contains a nontrivial progression $x,x+y,x+y^2$. We answer a question of theirs by proving that if $P_1,P_2\in\mathbb{Z}[y]$ are linearly independent and satisfy $P_1(0)=P_2(0)=0$, then any subset of $\mathbb{F}_p$ of density $\gg_{P_1,P_2}p^{-1/24}$ contains a nontrivial polynomial progression $x,x+P_1(y),x+P_2(y)$." (arXiv:1707.05977 abs)
- Status evidence:
  - SOLVED question (1): arXiv:1707.05977 (Peluse, 2017-07-19).
  - Extension: arXiv:1709.00080 (Dong-Li-Sawin, 2017-08-31).
  - SOLVED question (3): arXiv:2401.01137 (Hong-Lim, 2024-01-02): "This answers a question of Bourgain and Chang." (abs)
- Attackability: none (the posed questions are answered).

### LD-013 Bourgain's point-line incidence conjecture in R^3
- Posed in: J. Bourgain, an oral or unpublished question around 2006, called "recently posed" in math/0701392. No written Bourgain source was located.
- Statement: "We also prove a conjecture of Bourgain showing that given $N^2$ lines in ${\Bbb R}^3$ so that no $N$ lines lie in the same plane and so that each line intersects a set $P$ of points in at least $N$ points then the cardinality of the set of points is $Ω(N^3)$." (arXiv:0812.1043 abs)
- Status evidence:
  - PARTIAL: math/0701392 (Solymosi-Tóth, 2007-01-14): "first nontrivial answer" (abs).
  - SOLVED: arXiv:0812.1043 (Guth-Katz, 2008-12-04).
  - Other proofs and extensions:
    - arXiv:0905.1583 (Elekes-Kaplan-Sharir, 2009): another proof.
    - arXiv:1311.1479 (Ellenberg-Hablicsek, 2013-11-06): positive characteristic.
    - arXiv:1403.1352 (Zhang, 2014): "we discuss how to generalize Bourgain's conjecture to high dimensions" (abs).
- Attackability: none (solved).

### LD-014 Bourgain's 2005 prime-field questions: incidences for curves, |A(A+1)|, two-variable expanders
- Posed in: J. Bourgain, "More on the sum-product phenomenon in prime fields and its applications", Int. J. Number Theory 1 (2005) 1-32 (reference verified in arXiv:1609.06284; not opened).
- Statement:
  - "Another interesting open problem, first posed by Bourgain [6], is whether similar bounds can be obtained for non-linear objects, like circles, conics, or other algebraic curves." (arXiv:1609.06284 §1)
  - "As a second application, we prove a lower bound on the size of the set A · (A + 1), a question raised by Bourgain [6]." (arXiv:1609.06284 §5)
  - "We give several applications, to sum-product-type problems, an expander problem of Bourgain, the distinct distance problem and Beck's theorem." (abs)
- Status evidence:
  - PARTIAL: arXiv:1609.06284 (Stevens-de Zeeuw, 2016-09-20) prove:
    - [|A(A+1)| ≫ |A|^{6/5} for |A| ≪ p^{5/8}];
    - [|f(A,B)| ≫ N^{5/4} for f(x,y) = x²+xy, |A| = |B| = N], which "improves the exponent for a result of Bourgain [6]" (§1).
  - Hyperbola incidences: J. Bourgain, C. R. Math. 350 (2012), per 1609.06284.
  - OPEN in 2016-17: incidence bounds for general non-linear curves over F_p. Later records outside the leads were not checked.
- Attackability: **niche**. An active area with steady exponent improvements; a 72-hour improvement is unlikely without new input.

### LD-015 Bourgain's question: ergodic averages along squares in L^1
- Posed in: J. Bourgain, "Pointwise ergodic theorems for arithmetic sets", Publ. Math. IHÉS 69 (1989) 5-45, and [8] of math/0504067 (references verified there; not opened).
- Statement: "Bourgain also asked in [4], [8] whether this result is true for L1 functions." (math/0504067 §1). Abstract: "We answer a question of J. Bourgain. We show that the sequence n^2 is L^1-universally bad."
- Status evidence: SOLVED (negative). math/0504067 (Buczolich-Mauldin, 2005-04-05).
- Attackability: none (solved).

### LD-016 Bourgain's complete-graph L^1 cutoff question for repeated averages
- Posed in: J. Bourgain, early 1980s ("a process proposed in the early 1980s by Jean Bourgain", arXiv:2205.04535 abs). No written source was found in the leads.
- Statement: "Its convergence has attracted longstanding interest, from Bourgain's complete-graph $L^1$ cutoff question in the 1980s (answered in recent years by Chatterjee, Diaconis, Sly, and Zhang) to the systematic study of Aldous and Lanoue." (arXiv:2609.25729 abs)
- Status evidence:
  - SOLVED: arXiv:1911.02756 (Chatterjee-Diaconis-Sly-Zhang, 2019-11-07): "establishing a sharp "cutoff" transition, answering a question of Jean Bourgain" (abs). The cutoff is at [(1/(2 log 2)) n log n], per 2205.04535.
  - The general-graph question is described as "still outstanding and widely asked" (2609.25729, 2026-09-22) but is not attributed to Bourgain. Related results: 2205.04535 (2022, general lower bound); 2609.25729 (random regular graphs).
- Attackability: none for Bourgain's version.

## B. Toral eigenfunctions and lattice points on spheres (Bourgain-Rudnick, Bourgain-Rudnick-Sarnak)

### LD-017 Bourgain-Rudnick L^2 restriction conjecture for toral eigenfunctions
- Posed in: J. Bourgain, Z. Rudnick, "Restriction of toral eigenfunctions to hypersurfaces and nodal sets", GAFA 22 (2012), arXiv:1105.0018, Conjecture 1.9 (opened).
- Statement:
  - Original: "Extending the Main Theorem to arbitrary dimension d remains unsettled at this point. We make the following Conjecture 1.9. Let d ≥ 2 be arbitrary and Σ ⊂ T^d a real analytic hypersurface. Then, for some constant CΣ , all eigenfunctions ϕλ of T^d satisfy" [‖φ_λ‖_{L²(Σ)} ≤ C_Σ‖φ_λ‖_2 (1.26)] "If moreover Σ has nowhere vanishing curvature and λ > λΣ , for some cΣ > 0, also" [‖φ_λ‖_{L²(Σ)} ≥ c_Σ‖φ_λ‖_2 (1.27)] (arXiv:1105.0018 §1)
  - Lead: "Conjecture 1.1 (Bourgain–Rudnick). For every n ≥ 2 and every fixed compact real analytic hypersurface Σ ⊂ T^n ..." (arXiv:2611.29806 §1)
- Status evidence:
  - PARTIAL: Bourgain-Rudnick (2012) settle d = 2, 3 for hypersurfaces with nowhere vanishing curvature (Main Theorem).
  - PARTIAL: arXiv:1801.07858 (Hezari-Rivière, 2018-01-24): "verifies the Bourgain-Rudnick's conjecture on $L^2$-restriction estimates for a density one subsequence of eigenfunctions in any dimension" (abs).
  - PARTIAL: arXiv:1902.09019 (Huang-Zhang, 2019-02-24): "we verify the conjecture of Bourgain-Rudnick on $L^2$-restriction estimates for rational hyperplanes" (abs).
  - PARTIAL: arXiv:2606.08650 (Zhang-Zhu, 2026-06-07): "new progress toward a conjecture of Bourgain-Rudnick" (abs). For geodesic segments on T^2 the problem "is closely related to the open problem of whether every arc of length λ^{1/2} on the circle |x| = λ contains only O(1) lattice points." (§1)
  - PARTIAL: arXiv:2611.29806 (Demeter, 2026-11-22): "We prove a uniform upper $L^2$ bound for eigenfunctions of the four-dimensional flat torus on the compact paraboloid $\mathbb{P}^3$." (abs). On the next case: [for Σ = S^3] "the corresponding slices are two-dimensional spheres, for which Kim’s extension [4] supplies the analogous weighted estimate." (§1). On flat hypersurfaces: "The zero curvature case looks to be even more challenging." (§1)
  - Bourgain-Rudnick show that their idealized distributional model fails for d >= 8 (arXiv:1105.0018 §11).
  - OPEN in general for d >= 4. Latest: 2611.29806 (2026-11-22).
- Attackability: **concrete** for S^3 ⊂ T^4; **famous/hard** in general.
  - Demeter's text names the missing ingredients for S^3 ⊂ T^4: his P^3 argument plus Kim's weighted estimate for two-dimensional sphere slices, with variable phases on the positive-definite route.
  - A remark in the same paper also treats P^4 ⊂ T^5.

### LD-018 Bourgain-Rudnick conjecture on lattice points in small spherical caps
- Posed in: Bourgain-Rudnick, GAFA 22 (2012), arXiv:1105.0018 §2.2 (opened).
- Statement:
  - Original: "It is natural to conjecture that" [F_3(R,r) ≪ R^ε(1 + r²/R)] "for r < R1−δ ." (arXiv:1105.0018 §2.2). [F_3(R,r) is the maximal number of lattice points in a cap of size r on the sphere of radius R in R^3.]
  - Lead: "a conjecture of Bourgain and Rudnick on the number of lattice points lying in small balls on the surface of the sphere" (arXiv:1910.01360 abs)
- Status evidence:
  - PARTIAL: Bourgain-Rudnick's own bounds (2.4) and (2.5) in arXiv:1105.0018.
  - PARTIAL: arXiv:1910.01360 (Humphries-Radziwiłł, 2019-10-03; v2 2021): "Theorem 1.6 also establishes for" [R ≫ n^{−1/24+ε}] "a case of a conjecture of Bourgain– Rudnick [BR12]" (§1).
  - OPEN for smaller caps.
- Attackability: **famous/hard**. Smaller caps need stronger automorphic input. Improving the exponent 1/24 is a niche target.

### LD-019 Bourgain-Rudnick question: can a fixed hypersurface lie on nodal sets of eigenfunctions with arbitrarily large eigenvalue?
- Posed in: J. Bourgain, Z. Rudnick, "On the nodal sets of toral eigenfunctions", Invent. Math. 185 (2011), arXiv:1003.1743: abstract and §1.4 (opened).
- Statement:
  - "The question we address is: Can a fixed hypersurface lie on the nodal sets of eigenfunctions with arbitrarily large eigenvalue?" (arXiv:1003.1743 abs)
  - "One may investigate corresponding questions for the nodal sets of eigenfunctions on other manifolds. However even in seemingly simple situations the problem is as yet open." (§1.4)
  - "As a special case, one can conjecture that a parallel (other than the equator) cannot lie within the nodal set of more than one zonal spherical harmonic. This special case is equivalent to the conjecture of Stieltjes [15] that Pm (x) and Pn (x) have no common roots except x = 0 when m, n are both odd." (§1.4)
- Status evidence:
  - Bourgain-Rudnick (2011) answer the question for flat tori under curvature hypotheses.
  - PARTIAL: arXiv:1708.05754 (Toth-Zelditch, 2017-08-18): "This gives a partial answer to a question of Bourgain-Rudnick of characterizing hypersurfaces $H$ on which a sequence of eigenfunctions vanishes." (abs)
  - PARTIAL: arXiv:2610.23836 (Wu-Xiao, 2026-10-16) give an analytic metric on T^2 with a nongeodesic curve shared by infinitely many nodal sets: "The examples address a question asked by Bourgain-Rudnick \cite{BR11}" (abs).
  - OPEN on general manifolds, including the sphere case (equivalent to Stieltjes' conjecture).
- Attackability: **niche**. The sphere special case is Stieltjes' conjecture on common zeros of Legendre polynomials; it is computer-checkable in ranges but classical and hard in general.

### LD-020 Bourgain-Rudnick-Sarnak conjectures for lattice points on S^2 (variance, nearest neighbours, covering radius)
- Posed in: J. Bourgain, Z. Rudnick, P. Sarnak, "Spatial statistics for lattice points on the sphere I: individual results", Bull. Iranian Math. Soc. 43 (2017), arXiv:1606.05880, Conjectures 1.2, 1.4, 1.6, 1.8 (opened). Earlier: BRS, "Local statistics of lattice points on the sphere" (2016).
- Statement:
  - Variance: "Conjecture 1.6. Let Ωn be a sequence of spherical caps, or annuli. If" [N_n^{−1+ε} ≪ σ(Ω_n) ≪ N_n^{−ε}] "as n → ∞, n ≠ 0, 4, 7 mod 8, then" [∫_{SO(3)} (Z(n; gΩ_n) − N_nσ(Ω_n))² dg ∼ N_nσ(Ω_n)] (arXiv:1606.05880 §1.4)
  - Nearest neighbours: "Conjecture 1.4. As n → ∞ along square-free integers, n ≠ 7 mod 8," [μ(Ê(n)) → e^{−x}dx] (§1.3)
  - Covering radius: "Conjecture 1.8." [M(Ê(n)) = N_n^{−1/2+o(1)}] (§1.5). BRS show it implies [G(Y) ≪ Y^ε] for gaps between sums of two squares (§6).
  - Lead: "One expects that K3 = 1 [BRS17, Conjecture 1.9]" (arXiv:1910.01360 §1)
- Status evidence:
  - Conditional: BRS Theorem 1.7 under Lindelöf. arXiv:2108.00726 (Shubin, 2021-08-02), assuming GRH: "we establish the upper bound of the form $cσ(Ω_n) N_n$, where $c$ is an absolute constant. This bound is of the conjectured order of magnitude." (abs)
  - PARTIAL: arXiv:1910.01360 (Humphries-Radziwiłł, 2019): "This partially resolves a conjecture of Bourgain, Rudnick, and Sarnak." (abs). On the covering exponent: under GLH, BRS have "K3 ≤ 2"; "Theorem 1.6 reproves this conditional result via slightly different means and unconditionally shows that K3 ≤ 6." (§1)
  - PARTIAL: arXiv:1302.1454 (Wooley, 2013-02-06): "sharpens a conclusion of Bourgain, Rudnick and Sarnak concerning nearest neighbour distances" (abs).
  - PARTIAL: arXiv:2402.12822 (Lutsko, 2024-02-20): "We prove an unconditional upper bound of the conjectured order of magnitude after averaging over the squared radius $n$" (abs). On the full statement: "Although the full conjecture remains out of reach" (§1).
  - OPEN unconditionally for individual n. Latest: 2402.12822.
- Attackability: **famous/hard**. The conjectures need Lindelöf-strength input; numerics are evidence only.

## C. Convex geometry, Banach spaces, metric geometry

### LD-021 Bourgain's slicing (hyperplane) problem
- Posed in: J. Bourgain, "On high dimensional maximal functions associated to convex bodies", Amer. J. Math. 108 (1986). Standard attribution; not opened.
- Statement: "We provide the final step in the resolution of Bourgain's slicing problem in the affirmative. Thus we establish the following theorem: for any convex body $K \subseteq \mathbb{R}^n$ of volume one, there exists a hyperplane $H \subseteq \mathbb{R}^n$ such that $$ Vol_{n-1}(K \cap H) > c, $$ where $c > 0$ is a universal constant." (arXiv:2412.15044 abs)
- Status evidence:
  - SOLVED: arXiv:2412.15044 (Klartag-Lehec, 2024-12-19), using arXiv:2412.09075 (Guan, 2024-12-12: "$L_n$ is bounded by $C\log(\log n) $").
  - Earlier: arXiv:2203.15551 (2022, polylog), arXiv:2011.13661 (Chen, 2020).
  - Alternative proofs: arXiv:2501.06854 (Bizeul, 2025-01-12); arXiv:2611.41211 (Kipp-Milman, 2026-11-30): "$L_K < \sqrt{2}/e$ for any convex body $K$" (abs).
  - The sharp version stays open beyond dimension 2:
    - arXiv:1710.08084 (Klartag, 2017): "a sharp version of Bourgain's slicing conjecture implies the Mahler conjecture" (abs);
    - arXiv:2401.10992 (2024): "an elementary proof of Bourgain's strong hyperplane conjectures in dimension two" (abs).
    - Attribution of the sharp version to Bourgain is not verified.
- Attackability: none for the solved problem; the sharp version is famous/hard.

### LD-022 Bourgain's L_infinity-space problem (l_1, c_0 or reflexive subspace)
- Posed in: J. Bourgain, *New Classes of L^p-Spaces*, Lecture Notes in Math. 889 (1981), Problem 4, p. 46 (and Problem 3, p. 46, on the point of continuity property). Reference verified in arXiv:1608.01962; not opened.
- Statement: "In 1981 J. Bourgain [B, Problem 4, page 46] suggested the class of L∞ spaces as a possible subclass of Banach spaces where the problem “ℓ1 , c0 , or reflexive subspace” could have a positive answer." (arXiv:1608.01962, Introduction)
- Status evidence: SOLVED (negative). arXiv:1608.01962 (Argyros-Motakis, 2016-08-05) construct "the first known example of a $\mathscr{L}_\infty$-space not containing $c_0$, $\ell_1$, or reflexive subspaces and answers a question posed by J. Bourgain" (abs). The same space "answers in a strong sense a problem posed by J. Bourgain [B, Problem 3, page 46]" (Introduction).
- Attackability: none (solved).

### LD-023 Bourgain's problem: a separable reflexive space universal for uniformly convex spaces
- Posed in: J. Bourgain, around 1980, as cited in math/0507509 (not opened).
- Statement: "We show that there exists a separable reflexive Banach space into which every separable uniformly convex Banach space isomorphically embeds. This solves a problem of J. Bourgain." (math/0507509 abs)
- Status evidence:
  - SOLVED: math/0507509 (Odell-Schlumprecht, 2005-07-25).
  - Earlier claim: math/0206010 (Tokarev, 2002-06-03): "This gives the affirmative answer on one J. Bourgain's question" (abs).
- Attackability: none (solved).

### LD-024 BCLT Memoir problem on spreading models in spaces with a unique unconditional basis
- Posed in: J. Bourgain, P. G. Casazza, J. Lindenstrauss, L. Tzafriri, "Banach spaces with a unique unconditional basis, up to permutation", Mem. Amer. Math. Soc. 54 (1985), no. 322.
- Statement: "This solves in the negative a forty-year-old open problem raised by Bourgain et al. in their 1985 \textit{Memoir}" (arXiv:2603.07324 abs). The negative answer: spaces "each of them with a unique unconditional basis containing block bases whose spreading models are not equivalent to the unit vector basis of $\ell_1$, $\ell_2$, or $c_0$" (abs).
- Status evidence: SOLVED (negative). arXiv:2603.07324 (Albiac-Ansorena, 2026-03-07).
- Attackability: none (solved).

### LD-025 BCLT conjecture: a unique unconditional basis passes from X to c_0(X)
- Posed in: BCLT Memoir (1985), as above.
- Statement: "We give counterexamples to a conjecture of Bourgain, Casazza, Lindenstrauss and Tzafriri that if X has a unique unconditional basis (up to permutation) then so does c_0(X)." (math/9811145 abs)
- Status evidence: DISPROVED. math/9811145 (Casazza-Kalton, 1998-11-24).
- Attackability: none (solved).

### LD-026 Bourgain-Tzafriri conjecture (equivalent to Kadison-Singer)
- Posed in: J. Bourgain, L. Tzafriri, "On a problem of Kadison and Singer", J. Reine Angew. Math. 420 (1991). Standard attribution; not opened.
- Statement: "It is known that the Kadison-Singer Problem (KS) and the Paving Conjecture (PC) are equivalent to the Bourgain-Tzafriri Conjecture (BT)." (arXiv:1006.2677 abs)
- Status evidence:
  - SOLVED through the Marcus-Spielman-Srivastava solution of Kadison-Singer (lead arXiv:1408.4421, 2014-08-19).
  - Related: arXiv:1006.2677 (2010) reductions to vectors with small coefficients; arXiv:1010.6090 (2010) a counterexample to a stronger form, with "summation block orthogonal basis" (abs).
- Attackability: none (solved).

### LD-027 Bourgain-Tzafriri question: infinite-dimensional restricted invertibility
- Posed in: J. Bourgain, L. Tzafriri, "Invertibility of 'large' submatrices with applications to the geometry of Banach spaces and harmonic analysis", Israel J. Math. 57 (1987). Standard attribution; not opened.
- Statement: "The 1987 Bourgain-Tzafriri Restricted Invertibility Theorem is one of the most celebrated theorems in analysis. At the time of their work, the authors raised the question of a possible infinite dimensional version of the theorem." (arXiv:0905.0656 abs)
- Status evidence:
  - PARTIAL: arXiv:0905.0656 (Casazza-Pfander, 2009-05-05): "we prove the strongest possible form of the infinite dimensional restricted invertibility theorem for $\ell_1$-localized operators and for Gabor frames with generating function in the Feichtinger Algebra" (abs).
  - No later lead addresses it; the general status cannot be determined from the leads.
- Attackability: **niche**. The question is not sharply formulated (it depends on the density notion used).

### LD-028 Bourgain's 1985 question on embeddings into low-dimensional normed spaces
- Posed in: J. Bourgain, "On Lipschitz embedding of finite metric spaces in Hilbert space", Israel J. Math. 52 (1985). Not opened; the exact question is not restated in the lead.
- Statement: "strengthens a theorem of Matoušek (1996) which resolved questions of Johnson and Lindenstrauss (1982), Bourgain (1985) and Arias-de-Reyna and Rodr{í}guez-Piazza (1992)" (arXiv:1905.01280 abs)
- Status evidence: SOLVED by Matoušek (1996), per 1905.01280. Strengthened by arXiv:1905.01280 (Naor, 2019-05-03).
- Attackability: none (solved).

### LD-029 Bourgain-Figiel-Milman metric Ramsey problem
- Posed in: J. Bourgain, T. Figiel, V. Milman, "On Hilbertian subsets of finite metric spaces", Israel J. Math. 55 (1986). Standard attribution; not opened.
- Statement: "the existence of good Ramsey partitions implies a solution to the metric Ramsey problem for large distortion (a.k.a. the non-linear version of the isomorphic Dvoretzky theorem, as introduced by Bourgain, Figiel, and Milman)" (cs/0511084 abs)
- Status evidence:
  - SOLVED: Bartal-Linial-Mendel-Naor (2003), per 2104.03484.
  - cs/0511084 (Mendel-Naor, 2005-11-23): "any n-point metric space has a subset of size n^{1-e} which embeds into Hilbert space with distortion O(1/e). This result is best possible" (abs).
  - arXiv:2104.03484 (Bartal, 2021): deterministic constructions.
- Attackability: none (solved).

## D. Dispersive and Hamiltonian PDE, spectral theory, homogenization

### LD-030 Bourgain's conjecture: global well-posedness and scattering for defocusing energy-supercritical NLS/NLW
- Posed in: J. Bourgain, "Problems in Hamiltonian PDE's", GAFA 2000, Special Volume (Visions in Mathematics), Part I (not opened).
- Statement: "Bourgain [6] explicitly conjectured that the defocusing energy supercritical Schrödinger and wave equations are globally well-posed and scatter" (arXiv:2609.23685 §1)
- Status evidence:
  - DISPROVED for NLS: arXiv:2609.23685 (Buck-Carballeira-Gómez-Serrano-Shi, 2026-09-20) prove finite-time blow-up from smooth compactly supported radial data for (d,p) ∈ {(3,27),(4,9),(5,7)}: "This closes the conjecture of Bourgain \cite{Bourgain2000} on global well-posedness and scattering for the defocusing energy supercritical equation in dimensions three and four." (abs) Dimensions d >= 5 were earlier work of Merle-Raphaël-Rodnianski-Szeftel, per 2609.23685.
  - The wave-equation half is not addressed in these leads.
- Attackability: none for NLS (solved negatively).

### LD-031 Bourgain's weak-turbulence problem: unbounded Sobolev growth for cubic defocusing NLS on T^2
- Posed in: J. Bourgain, "Problems in Hamiltonian PDE's", GAFA 2000. Standard attribution; not opened.
- Statement: "It has been conjectured by Bourgain that the 2D defocusing nonlinear Schrödinger equation (NLS) on the torus has this dynamic, and several analytical and numerical studies have worked towards addressing this point." (arXiv:1607.00083 abs). [The abstract's phrase "this dynamic" refers to a weakly turbulent energy cascade, that is, growth of high Sobolev norms.]
- Status evidence: OPEN. Lead arXiv:1607.00083 (2016-07-01) studies numerical integrators for the Colliander-Keel-Staffilani-Takaoka-Tao toy model; no lead claims unbounded growth on T^2.
- Attackability: **famous/hard**.

### LD-032 Bourgain's 1993 problem: L^2 local well-posedness of the quadratic NLS on T^2
- Posed in: J. Bourgain, GAFA 3 (1993), Part I (not opened).
- Statement: "While the relevant $L^3$-Strichartz estimate is known only with a derivative loss, we prove local well-posedness of the quadratic NLS in $L^2(\mathbb{T}^2)$, thus resolving an open problem of thirty years since Bourgain (1993)." (arXiv:2203.15389 abs)
- Status evidence: SOLVED. arXiv:2203.15389 (Liu-Oh, 2022-03-29).
- Attackability: none (solved).

### LD-033 Bourgain-Bulut question on the optimal mass threshold (focusing Gibbs measure, radial problem on the disc)
- Posed in: J. Bourgain, A. Bulut, "Almost sure global well posedness for the radial nonlinear Schrödinger equation on the unit ball I: the 2D case", Ann. Inst. H. Poincaré Anal. Non Linéaire 31 (2014) 1267-1288 (reference verified in arXiv:1709.02045).
- Statement: "The proof also applies to the two-dimensional radial problem posed on the unit disc. In this case, we answer a question posed by Bourgain and Bulut (2014) on the optimal mass threshold." (arXiv:1709.02045 abs)
- Status evidence: SOLVED. arXiv:1709.02045 (Oh-Sosoe-Tolomeo, 2017-09-07).
- Attackability: none (solved).

### LD-034 Bourgain's full-dimensional invariant tori problem (2D analogue)
- Posed in: J. Bourgain, "On invariant tori of full dimension for 1D periodic NLS", J. Funct. Anal. 229 (2005) 62-94 (reference verified in arXiv:2106.13160).
- Statement:
  - Bourgain, as quoted in the lead: "we do not know at this time how to prove a 2D-analogue of Theorem 1, considering for instance the cubic NLS" (quoted in arXiv:2106.13160 §1)
  - Lead: "A problem raised by Bourgain in [12] is that: do there exist the full dimensional tori for 2-dimensional NLS which satisfy the estimate (1.1)?" (arXiv:2106.13160 §1)
- Status evidence:
  - SOLVED (claimed): arXiv:2106.13160 (Cong-Wu-Wu, 2021-06-24) for d-dimensional NLS with a convolution potential, actions [I_n ∼ e^{−r ln^σ‖n‖}], σ > 2: "This result confirms a conjecture by Bourgain [J. Funct. Anal. 229 (2005), no. 1, 62-94]." (abs)
  - arXiv:2405.01864 (Tong-Li, 2024-05-03): "we provide a positive answer to Bourgain's conjecture: full-dimensional invariant tori for 1D nonlinear Schrödinger equations do exist" (abs; frequency-preserving version).
  - Related open problem, not Bourgain's: Kuksin's polynomial-decay problem. arXiv:2610.22072 (Tong-Li, 2026-10-15) proves local nonpersistence for polynomially decaying actions: "This advances the study of the polynomial-decay problem identified by Kuksin as a main open problem in KAM theory for one-dimensional Hamiltonian PDEs" (abs). The same abstract notes: "Bourgain discussed a related question for short-range Hamiltonian systems [Russian Math. Surveys 59 (2004), 231--246, Section 3]."
- Attackability: none for Bourgain's form (claimed solved; we did not verify 2106.13160). The polynomial-decay version is famous/hard.

### LD-035 Bourgain's conjectured optimal stability time for small solutions of Hamiltonian PDEs
- Posed in: J. Bourgain [Bou04], cited in arXiv:2310.16476. We believe this is "Remarks on stability and diffusion in high-dimensional Hamiltonian systems and partial differential equations", Ergodic Theory Dynam. Systems 24 (2004); not opened.
- Statement: "We stress out that this is the optimal time expected for PDEs as conjectured by Jean Bourgain in [Bou04]." (arXiv:2310.16476 abs). [The time is exp(α|log ε|²/log|log ε|) for data of size ε.]
- Status evidence:
  - PARTIAL: arXiv:2310.16476 (Bernier-Camps-Grébert-Wang, 2023-10-25): Schrödinger-Poisson on the circle, Gevrey class, stability up to that time "for most of the initial data" (abs).
  - PARTIAL: arXiv:2512.16299 (Yu-Li, 2025-12-18): "we achieve the stability times matching Bourgain's conjectured optimal stability time" (abs), for non-local semilinear NLS in Gevrey class.
  - Optimality, meaning instability beyond that time, is not addressed in the leads.
- Attackability: **niche**. Extending the result to further models is technical; proving optimality is hard.

### LD-036 Bourgain's problem: diffusion bound for the nonlinear Anderson model
- Posed in: J. Bourgain, Illinois J. Math. 50 (2006) 183-188 (cited in the arXiv:2008.10171 abstract; not opened).
- Statement: "This gives a resolution to the problem of Bourgain (Illinois J. Math. 50: 183--188, 2006.) on diffusion bound for nonlinear disordered systems." (arXiv:2008.10171 abs)
- Status evidence: SOLVED (claimed). arXiv:2008.10171 (Cong-Shi, 2020-08-24): power-law-in-time upper bound for the diffusion in the 1D discrete nonlinear Anderson model, removing the decay condition of Bourgain-Wang.
- Attackability: none (claimed solved).

### LD-037 Bourgain's problems on Hoelder regularity of the integrated density of states
- Posed in: J. Bourgain, "Hölder regularity of integrated density of states for the almost Mathieu operator in a perturbative regime", Lett. Math. Phys. 51 (2000) [Bou00], p. 89 (not opened; page per arXiv:2209.03808).
- Statement: "In fact, in [Bou00] (cf. Page 89), Bourgain made three comments on the possible extensions of his method: (1) In fact, one may also recover the Anderson localization results from [Sin87] and [FSW90] in the perturbative case; (2) One may hope that it may be combined with nonperturbative arguments in the spirit of [BG00, GS01] to establish" [(1/2−)-]"Hölder regularity assuming positivity of the Lyapunov exponent only; (3) It may also allow progress in the multi-frequency case (perturbative or nonperturbative)" (arXiv:2209.03808 §1). Abstract: "This gives an affirmative answer to Bourgain's problem in\cite{Bou00}."
- Status evidence:
  - Item (2): "An extension of (2) has been accomplished by Goldstein-Schlag [GS08]." (arXiv:2209.03808 §1)
  - Item (1), extended to higher dimensions: arXiv:2209.03808 (Cao-Shi-Zhang, 2022-09-08) prove arithmetic Anderson localization and (1/2−)-Hölder continuity of the IDS for some higher-dimensional lattice quasi-periodic operators in the perturbative regime.
  - Item (3), the multi-frequency case: no lead claims it.
- Attackability: **niche/hard**. The comments are open-ended rather than precise conjectures.

### LD-038 Bourgain-Kenig problem: localization for the lattice Anderson-Bernoulli model in d >= 2
- Posed in: J. Bourgain, C. Kenig, "On localization in the continuous Anderson-Bernoulli model in higher dimension", Invent. Math. 161 (2005). Standard attribution; not opened.
- Statement: "Solving a problem left open by Bourgain and Kenig, this paper proves Anderson localization near the bottom of the spectrum for the lattice Anderson model with Bernoulli potential, in any dimension $d\ge 2$." (arXiv:2609.30209 abs)
- Status evidence: SOLVED. arXiv:2609.30209 (Li-Liu-Zhang, 2026-09-24).
- Attackability: none (solved).

### LD-039 Bourgain-Li problem: Euler local well-posedness in borderline Besov spaces
- Posed in: J. Bourgain, D. Li, "Strong ill-posedness of the incompressible Euler equation in borderline Sobolev spaces" (Invent. Math. 2015) and the companion paper on integer C^m spaces (GAFA 2015), cited as [BL, BL1] (not opened).
- Statement: "Our obtained result implies a new result that the Cauchy problem of the Euler equations is locally well-posed in the borderline Besov space $B^{\frac dp+1}_{p,1}(\mathbb{R}^d)$, $1\leq p\leq \infty$, $d\geq 2$, in the sense of Hadmard, which is an open problem left in recent works by Bourgain and Li in \cite{BL,BL1} and by Misiołek and Yoneda" (arXiv:1612.01068 abs)
- Status evidence: SOLVED (claimed). arXiv:1612.01068 (Guo-Li-Yin, 2016-12-04).
- Attackability: none (claimed solved).

### LD-040 Bourgain-Burq-Zworski observability for Schrödinger on T^n, n >= 3, with bounded potentials (cross-reference AX2-001)
- Posed in: J. Bourgain, N. Burq, M. Zworski, "Control for Schrödinger operators on 2-tori: rough potentials", JEMS 15 (2013) 1597-1628 (reference [20] of arXiv:2509.23965, verified).
- Statement: "When V ∈ L∞ (Td ) and Ω is nonempty and open, the observability is conjectured to hold [5, 20, 31]." (arXiv:2509.23965 §1.1). Abstract: "On tori of arbitrary dimensions, Schrödinger propagators with bounded potentials are conjectured to be observable from space-time domains of positive Lebesgue measure."
- Status evidence:
  - PARTIAL: Bourgain-Burq-Zworski (2013) settle d = 2 with V ∈ L^∞.
  - PARTIAL: arXiv:2509.23965 (Burq-Zhu, 2025-09-28; v2 2025-10-22):
    - the positive-measure version on T^1;
    - all d when V and 1_Ω lie in an algebra generated by Riemann-integrable functions and functions of at most two variables;
    - eigenfunction observability for d <= 2.
  - OPEN: d >= 3 with general V ∈ L^∞, per 2509.23965. This is the same problem as AX2-001 in `catalog/arxiv_part2.md`.
- Attackability: **niche/hard**. Burq-Zhu reduce the problem to integrability bounds for free waves that are "far weaker than Bourgain's conjectured periodic Strichartz estimates" (abs), so it is linked to LD-006.

### LD-041 Bourgain-Spencer conjecture (higher-order homogenization of ensemble averages)
- Posed in: Formulated in M. Duerinckx, A. Gloria, M. Lemm, arXiv:1903.05247 (2019), building on J. Bourgain, "On a homogenization problem", J. Stat. Phys. 172 (2018), arXiv:1705.06174. Bourgain's paper (opened) states no conjecture; it thanks "T. Spencer for bringing the problem to his attention". The name records origin, not a statement by Bourgain.
- Statement:
  - "Conjecture 1 (Bourgain, Spencer). Let d > 1. There exists a collection" [{ā_n}_{1≤n≤2d}] "of constant tensors such that" [for all f ∈ C_c^∞(R^d)^d and η > 0, ‖E[∇u_{ε,f}] − ∇Ū^{2d}_ε[f]‖_{L²(R^d)} ≲_{f,η} ε^{2d−η}, where Ū^{2d}_ε is the 2d-th order homogenized proxy] (arXiv:2102.06319 §1)
  - "the Bourgain-Spencer conjecture states that the ensemble-averaged solution of a divergence-form linear elliptic equation with random coefficients admits an intrinsic description in terms of higher-order homogenized equations with an accuracy four times better than the almost sure solution itself" (arXiv:2102.06319 abs)
- Status evidence:
  - PARTIAL, perturbative regime (small ellipticity contrast): Bourgain (2018); arXiv:1903.05247 (2019-03-12) "we state several related conjectures" (abs).
  - PARTIAL: arXiv:1804.10260 (Kim-Lemm, 2018-04-26) improve "the key decay rate from $-2d+ε$ to $-3d+ε$. (The optimal decay rate is conjectured to be $-3d$.)" (abs)
  - PARTIAL: arXiv:2102.06319 (Duerinckx, 2021-02-12; v2 2023), non-perturbative: "establishing half of the conjectured optimal accuracy. The validity of the full conjecture remains an open question and might in fact fail in general." (abs)
  - PARTIAL: arXiv:2406.09909 (Duerinckx-Lemm-Pagano, 2024-06-14): continuum setting, Gaussian coefficients, fluctuations.
  - OPEN.
- Attackability: **niche/hard**. A counterexample in a non-perturbative regime, which the 2021 abstract considers possible, is a well-defined sub-question.

### LD-042 Bourgain-Wolff boundary unique continuation problem (smooth case)
- Posed in: J. Bourgain, T. Wolff, "A remark on gradients of harmonic functions in dimension ≥ 3", Colloq. Math. 60/61 (1990), p. 260 (not opened).
- Statement: "This resolves, in the negative, the smooth case of the boundary unique-continuation problem left open by Bourgain and Wolff in 1990 \cite[p.~260]{BourgainWolff1990}." (arXiv:2608.01683 abs)
- Status evidence: DISPROVED. arXiv:2608.01683 (Qin-Zhan, 2026-08-03).
- Attackability: none (solved).

## E. Bourgain-Brezis problems and related function-space questions

### LD-043 Bourgain-Brezis conjecture for Hodge systems in critical Sobolev spaces
- Posed in: J. Bourgain, H. Brezis, "New estimates for elliptic equations and Hodge type systems", JEMS 9 (2007) [BB07] (not opened).
- Statement:
  - "The general Bourgain–Brezis conjecture asks whether the same phenomenon holds throughout the critical Sobolev scale. Specifically, in [BB07], they conjectured that" [d(Ẇ^{n/p,p}Λ^l) = d((Ẇ^{n/p,p} ∩ L^∞)Λ^l), 1 < p < ∞, 1 ≤ l ≤ n−1 (1.2)] "again with equivalent induced norms." (arXiv:2608.04237 §1)
  - "Bourgain and Brezis also asked whether this result can be extended to differential forms with coefficients in the fractional Sobolev space $\dot{W}^{s,p}$ with $sp=d$." (arXiv:1709.01762 abs)
- Status evidence:
  - SOLVED p = n: Bourgain-Brezis.
  - PARTIAL: Bousquet-Mironescu-Russ (2013) and arXiv:1709.01762 (Bousquet-Russ-Wang-Yung, 2017-09-06): Triebel-Lizorkin spaces under n < p + l.
  - PARTIAL: Maz'ya, the case Ẇ^{n/2,2}Λ^1.
  - PARTIAL: arXiv:2608.04237 (Arsénio, 2026-08-04): "complete the Hilbertian case of the Bourgain--Brezis conjecture in every dimension and for every form degree" and "the Sobolev Bourgain--Brezis conjecture in $\dot W^{\frac np,p}$ holds for $p=\frac{2k}{2k-1}$, $k\geq1$" (abs).
  - PARTIAL: arXiv:2609.33876 (Arsénio, 2026-09-27): selection maps "in Besov spaces $\dot B^{n/p}_{p,q}(\mathbb{R}^n)$ for every $1\leq q\leq p\leq 2$, and in Triebel--Lizorkin spaces $\dot F^{n/p}_{p,q}(\mathbb{R}^n)$ for every $1<p\leq q\leq 2$" (abs). Since 2609.33876 §1 identifies Ẇ^{n/p,p} = Ḟ^{n/p}_{p,2}, this gives the Sobolev case for all 1 < p ≤ 2 (our deduction).
  - CLAIMED in full: X. Dai, W. Deng, Y. Shi, T. Wu, Y. Yang, arXiv:2608.07845 (2026-08-08, unrefereed, AI-assisted), Theorem 1.1: the statement on R^n for the homogeneous Bessel potential spaces Ḣ^{n/p,p} = Ḟ^{n/p}_{p,2}, for all 1 < p < ∞ and 1 ≤ l ≤ n − 1.
  - Corrected 22 December 2026: this entry had missed that preprint and listed the Sobolev case 2 < p ≤ n − l as open. Credit, as on sheet P210 (the same question for W^{s,p}, s = n/p, with the Gagliardo space B^s_{p,p} for non-integer s):
    - integer s, and the scale H^{n/p,p} on R^n: Dai, Deng, Shi, Wu and Yang, arXiv:2608.07845 (unrefereed, AI-assisted);
    - p ≤ 2: Arsénio, arXiv:2609.33876 (preprint);
    - l > n − p: Bousquet, Russ, Wang and Yung (2019);
    - non-integer s with 2 < p ≤ n − l: this project (verified: passed hostile audit and blind reconstruction). On R^n this case also follows from the theorem of Dai et al., applied in R^{n+1} and restricted to a hyperplane.
  - Remarks in arXiv:2608.04237 (4 August 2026, before that preprint):
    - "This complementarity raises a natural interpolation problem. Any such interpolation argument would need to account for the intrinsic nonlinearity of Bourgain–Brezis selections" (arXiv:2608.04237 §1).
    - Bounded selections cannot be linear except at the Besov endpoint (2608.04237 abs).
- Attackability: none (corrected 22 December 2026). No case of the question is left, see P210.

### LD-044 Bourgain-Brezis sum-space estimate (Brezis Open Problem 7.1)
- Posed in: J. Bourgain, H. Brezis, "On the equation div Y = f and application to control of phases", JAMS 16 (2003) 393-426, display (1.16). Restated as Open Problem 7.1 by Brezis. References verified in arXiv:2610.35882.
- Statement: "A question of Bourgain and Brezis, later restated as Open Problem 7.1 by Brezis, asks whether the $H^{1/2}+W^{1,1}$ norm of a mean-zero scalar function is controlled by the ambient $H^{-1/2}+L^1$ sum norm of its gradient." (arXiv:2610.35882 abs)
- Status evidence: DISPROVED. arXiv:2610.35882 (Zhang, v1 dated 2026-09-04): "We show that this estimate fails in every dimension $N\geq 2$." (abs)
- Attackability: none (solved).

### LD-045 Bourgain-Brezis question on the optimal Lorentz estimate for div-curl and Hodge systems with L^1 data
- Posed in: J. Bourgain, H. Brezis, around 2004-2007 (C. R. 2004; JEMS 2007), as cited in the leads (not opened).
- Statement:
  - "In this paper we give an affirmative answer to the Euclidean analogue of a question of Bourgain and Brezis concerning the optimal Lorentz estimate for a Div-Curl system" (arXiv:2008.05639 abs)
  - "These results include as a special case the div--curl system on the $3$-dimensional torus, where we answer an open question originally posed by J. Bourgain and H. Brezis." (arXiv:2606.12891 abs)
- Status evidence: SOLVED. arXiv:2008.05639 (Hernandez-Spector, 2020-08-13) for the Euclidean analogue; arXiv:2606.12891 (Goodman-Hernández-Spector, 2026-06-11) for the torus and compact manifolds.
- Attackability: none (solved).

### LD-046 Bourgain-Brezis 2003 question: function spaces X between W^{1,n} and BMO admitting Riesz decompositions with bounded components
- Posed in: J. Bourgain, H. Brezis, JAMS 16 (2003) (not opened).
- Statement: "``What are the function spaces $X, W^{1,n}\subset X\subset \mathrm{BMO}$, such that every $F\in X$ has a decomposition $F=\sum_{j=1}^n R_j Y_j$ where $Y_j\in L^\infty$?" (posed in their 2003 {\it J." (arXiv:1904.03994 abs)
- Status evidence:
  - PARTIAL: arXiv:1904.03994 (Liu-Xiao, 2019-04-08): the result "indicates that $I_s\big([\mathring{H}^{s,1}_-]^\ast\big)$ is indeed a solution to Bourgain-Brezis' problem under $n\ge 2$" (abs).
  - Related: arXiv:2405.12703 (Cohen-DeVore-Tadmor, 2024-05-21), constructive bounded solutions of div u = f.
  - The question asks for a classification, so a "solution" here exhibits one admissible X.
- Attackability: **niche**. The question is open-ended.

### LD-047 Ambrosio-Bourgain-Brezis-Figalli question: Gamma-limit of BMO-type seminorms
- Posed in: L. Ambrosio, J. Bourgain, H. Brezis, A. Figalli, "BMO-type norms related to the perimeter of sets", Comm. Pure Appl. Math. 69 (2016). Standard attribution; not opened.
- Statement: "We address a question raised by Ambrosio, Bourgain, Brezis, and Figalli, proving that the $Γ$-limit, with respect to the $L^1_{\rm loc}$ topology, of a family of $BMO$-type seminorms is given by $\tfrac14$ times the total variation seminorm." (arXiv:2112.03832 abs)
- Status evidence: SOLVED. arXiv:2112.03832 (Arroyo-Rabasa-Bonicatto-Del Nin, 2021-12-07).
- Attackability: none (solved).

## F. Number theory and thin groups

### LD-048 Bourgain-Gamburd-Sarnak strong approximation for Markoff triples mod p
- Posed in:
  - J. Bourgain, A. Gamburd, P. Sarnak, "Markoff triples and strong approximation", C. R. Math. Acad. Sci. Paris 354 (2016), arXiv:1505.06411, Conjecture 1 (opened);
  - BGS, "Markoff surfaces and strong approximation: 1", arXiv:1607.01530, Conjecture 1.
  - The conjecture was first posed by Baragar (1991), per arXiv:2011.12940.
- Statement:
  - "For p a prime, Γ acts on X(p) := X(Z/pZ) with two orbits: {0} and X ∗ (p) = X(p)\{0}." (arXiv:1505.06411, Conjecture 1)
  - Lead: "With possibly finitely many exceptions, this resolves a conjecture of Bourgain, Gamburd, and Sarnak, first posed by Baragar in 1991." (arXiv:2011.12940 abs)
- Status evidence:
  - PARTIAL: BGS prove it for p outside a small exceptional set.
  - PARTIAL: arXiv:2011.12940 (Chen, 2020-11-25): all but finitely many p. arXiv:2502.15960 (Martin, 2025) gives a new proof of Chen's theorem.
  - PARTIAL: arXiv:2308.07579 (Eddy-Fuchs-Litman-Martin, 2023-08-15): "confirm the conjecture for all $p > 3.448\cdot10^{392}$" (abs).
  - Verified by computation:
    - arXiv:1812.07275 (de Courcy-Ireland-Lee, 2018), p ≤ 3000;
    - arXiv:2401.00630 (Brown, 2024-01-01): "the Markoff graph modulo $p$ is connected for all primes less than one million" (abs).
  - OPEN for 10^6 < p ≤ 3.448·10^392: "Nevertheless, Baragar’s full conjecture remains open." (arXiv:2608.07880 §1, 2026-08-08)
- Attackability: **famous/hard**. Direct computation cannot cover the remaining range. Closing it needs much better effective bounds in the BGS argument; the gap between 10^6 and 10^392 is enormous.

### LD-049 Bourgain-Gamburd-Sarnak question: are the Markoff mod-p graphs an expander family?
- Posed in: BGS, C. R. 2016, arXiv:1505.06411, Remark 1 (opened). Reiterated in BGS, J. Amer. Math. Soc. 39 (2026) 177-204, per arXiv:2608.07880 [3].
- Statement:
  - "Numerical experiments indicate that not only are the Cayley graphs of the action of Γ on X ∗ (p) (with respect to a fixed set of generators of Γ) connected, but that they also form an expander family." (arXiv:1505.06411, Remark 1)
  - Lead: "In the same paper, Bourgain, Gamburd, and Sarnak further asked whether the family $\{G_p\colon \text{primes }p\geq 5\}$ forms an expander family." (arXiv:2608.07880 abs)
- Status evidence:
  - OPEN. Latest: arXiv:2608.07880 (Ma-Yang-Yang, 2026-08-08), which proves only that every connected component with at least 3 vertices is 2-connected, for every p ≥ 5 and k ≠ 4.
  - Related: arXiv:1702.08358 (Meiri-Puder-Carmon, 2017): the induced permutation group is the full symmetric or alternating group for most p.
- Attackability: **famous/hard** for a proof. Spectral-gap numerics for p up to about 10^4 are feasible but are not a theorem. Weaker structural statements (higher connectivity, diameter bounds) are niche targets.

### LD-050 Bourgain-Gamburd-Sarnak conjecture on prime points in orbits (affine sieve saturation)
- Posed in: J. Bourgain, A. Gamburd, P. Sarnak, "Affine linear sieve, expanders, and sum-product", Invent. Math. 179 (2010) (not opened).
- Statement: "Three of these families are instances of a conjecture by Bourgain, Gamburd and Sarnak regarding prime points in orbits of simple algebraic groups." (arXiv:1707.04746 abs)
- Status evidence: PARTIAL. arXiv:1707.04746 (Horesh-Nevo, 2017-07-15) prove Zariski density of prime points for several families. The general conjecture is OPEN.
- Attackability: **famous/hard**.

### LD-051 Bourgain-Kontorovich local-global conjecture for continued fractions with restricted partial quotients
- Posed in: J. Bourgain, A. Kontorovich, "On Zaremba's conjecture", Ann. of Math. 180 (2014). Also [Kon16, Conjecture 6.3.1] and [BK18, Conjecture 1.11], as cited in arXiv:2401.01860 (not opened).
- Statement:
  - "Bourgain and Kontorovich conjectured the following in various forms" ... "Local-Global Conjecture for Continued Fraction Alphabets ([Kon16, Conjecture 6.3.1], [BK18, Conjecture 1.11]]). Let A ⊆ N, and consider a linear functional L. Suppose ΓA is Zariski dense in SL(2), has Hausdorff dimension δA > 1/2, and that L(ΓA v) is infinite." (arXiv:2401.01860 §1; the doubled bracket is in the source). [The conclusion: every admissible n ≍ X has multiplicity X^{2δ_A−1−o(1)}.]
  - "Bourgain and Kontorovich proposed a generalization of Zaremba's conjecture in the context of semigroups associated to finite alphabets. We disprove their conjecture." (abs)
- Status evidence: DISPROVED. arXiv:2401.01860 (Rickards-Stange, 2024-01-03): reciprocity obstructions make certain semigroup orbits avoid squares. Zaremba's own conjecture is not Bourgain's and is not covered here.
- Attackability: none. Corrected, reciprocity-aware versions are not Bourgain-posed.

## G. Excluded

### LD-052 Bourgain's L^1-norm problem for normalized exponential sums [EXCLUDED-OWNER]
- Posed in: J. Bourgain (1993), per the project assignment and arXiv:1211.4640.
- Statement: "Bourgain posed the problem of calculating $$ Σ= \sup_{n \geq 1} ~\sup_{k_1 <... < k_n} \frac{1}{\sqrt{n}}\| \sum_{j=1}^n e^{2 πi k_j θ}\|_{L^1([0,1])}. $$ It is clear that $Σ\leq 1$; beyond that, determining whether $Σ< 1$ or $Σ=1$ would have some interesting implications, for example concerning the problem whether all rank one transformations have singular maximal spectral type." (arXiv:1211.4640 abs)
- Status evidence:
  - arXiv:1211.4640 (Aistleitner, 2012-11-20) proves Σ ≥ sqrt(π)/2.
  - arXiv:1508.06439 (2015) and arXiv:2210.15480 (2022) (el Abdalaoui) claim an "answer to Bourgain's question on the supremum of $L^1$-norm" (2210.15480 abs).
  - Related leads: arXiv:2108.13416, arXiv:2007.03684.
  - Ivanisvili-Stone, arXiv:2407.04835.
- Attackability: **EXCLUDED-OWNER**. Do not attack this problem or its direct variants (PROTOCOL).

---

## Appendix A. Leads that mention Bourgain but concern no Bourgain-posed problem (not counted)

- Rudin's problem on uniformly bounded orthonormal bases of homogeneous polynomials: arXiv:2610.29946 (2026-10-21), arXiv:2610.14160 (2026-10-09). The problem is Rudin's; "For $d=2$ and $d=3$ the answer is due to Bourgain" (2610.29946 abs).
- Kolmogorov rearrangement problem and Garsia's conjecture: arXiv:2609.18491 (2026-09-16). The result matches Bourgain's upper bound.
- Bourgain's constant b_n for the dimension of harmonic measure: arXiv:2205.15101 (2022), arXiv:2610.28037 (2026-10-20), arXiv:2611.16945 (2026-11-12). The constant comes from a Bourgain theorem; the leads attribute no posed question about its value to Bourgain.
- "A Bourgain-Gromov problem" on non-compact Sobolev-Lorentz embeddings: arXiv:2502.05308 (2025). It extends the Bourgain-Gromov (1989) theorem on Bernstein numbers; the text attributes no posed question to them.
- Optimal constants for the Bourgain-Brezis-Nguyen functionals: arXiv:1708.01231 (2017). The functionals are named after them, and the constants were "still unknown"; no question is attributed to Bourgain.
- Brezis' question on the topological degree (open for d = 1): arXiv:1710.02994 (2017). It is posed by Brezis and sharpens a Bourgain-Brezis-Nguyen estimate.
- Spectral gap for SU(2): arXiv:1804.07146 (2018). The question was "first raised by Lubotzky, Philips and Sarnak in 1987" and "reiterated by Bourgain and Gamburd" (abs).
- Johnson-Schechtman 1994 question and the logarithmic factor in the Bourgain-Lindenstrauss-Milman embedding theorem: arXiv:2611.40087 (2026-11-29). The question is attributed to Johnson and Schechtman.
- Larcher's conjecture strengthening a Bourgain pair-correlation result: arXiv:1711.08663 (2017).
- "Bourgain's condition" for curved Kakeya and Hörmander phases: arXiv:2511.10918, arXiv:2609.06299. This is a condition named after Bourgain, not a problem.
- Carleson's problem for the Schrödinger maximal operator: Bourgain's counterexample is used in arXiv:1703.01360, arXiv:2103.15003, arXiv:2309.05872, arXiv:2608.30048 and related leads. The problem is Carleson's.
- Random-potential Sobolev growth: arXiv:2611.40025 (2026). The problem was "first studied by Bourgain"; it is not posed as a question.
- Flat RIP and the square-root bottleneck: arXiv:1909.11561 (2019). Uses the flat RIP of Bourgain et al.; no Bourgain-posed question.
- Uniform Littlewood conjecture: arXiv:2603.12611 (2026). Uses Bourgain-Kontorovich results on Zaremba.
- Others with Bourgain only as a tool or name:
  - Erdős similarity: arXiv:2604.01493;
  - Chowla cosine (Bourgain-Ruzsa type estimates): arXiv:2607.21877;
  - nodal variance: arXiv:2007.12143;
  - SHAI property of Bourgain-Rosenthal-Schechtman spaces (question of Johnson-Phillips-Schechtman): arXiv:2608.21297;
  - nice recurrence (questions of Mountakis and Forrest): arXiv:2611.28496;
  - noncommutative circular maximal function: arXiv:2501.08832;
  - modular restricted-invertibility conjectures, named after the BT theorem: arXiv:2208.05223;
  - quantitative pyjama: arXiv:2510.17744;
  - lower-dimensional Busemann-Petty problem in hyperbolic space: math/0503289;
  - girth-free Bourgain-Gamburd machine: arXiv:2111.05751.

## Appendix B. Shortlist: clearly open and most attackable in 72 hours

1. **LD-001**, BDFKK max-convolution inequality for m = 3. Finite-dimensional, computer-searchable, with a single missing reduction step (Hosle, 2026-06-06).
2. **LD-017**, Bourgain-Rudnick restriction for S^3 ⊂ T^4 (and P^4 ⊂ T^5). Demeter (2026-11-22) proves P^3 ⊂ T^4 and names the missing ingredients.
3. **LD-043**, taken off the list on 22 December 2026: the Bourgain-Brezis Hodge conjecture in the Sobolev range 2 < p ≤ n − l is not open (claimed in arXiv:2608.07845, unrefereed; see the entry and P210).
4. **LD-008**, Bourgain-Demeter energy on lattice points of S^3. Improve Mudgal's exponent 1/1392; and (17) on S^3 for arbitrary finite sets, in the style of Jing-Wu.
5. **LD-004**, Bourgain's uniform bound on T^2. Explicit or improved δ in [J_4(P_n) ≤ C|P_n|^{5−δ}], which Xie-Zhang (2026-10-27) did not optimize, or strong-type L^6 in special cases.
6. **LD-003**, BCK sign-uncertainty constants. Rigorous computer-assisted bounds for A_+(1) and small d; an exact value is known only for d = 12.
7. **LD-005**, Bourgain's discrete restriction conjecture, middle ranges. d = 3 beyond interpolation; widen Pezzi's no-loss range for d ≥ 5.
8. **LD-002**, sine-sum exponent between 4/7 and 2/3 (Hu, 2026-12-01). Hard, but numerics can probe the 2/3 prediction.
9. **LD-041**, Bourgain-Spencer conjecture. Next-order accuracy, or a non-perturbative counterexample (open per Duerinckx 2021).
10. **LD-049**, BGS Markoff expander question. Numerics and partial structure only; proof famous/hard.
