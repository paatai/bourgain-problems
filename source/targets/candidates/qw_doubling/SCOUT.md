# qw_doubling (AX2-003): scout report on the "doubling effect" of the 2D site return operator R

Written 2026-12-05 by the status + computation scout. This is triage, not a proof attack.
- Catalog ID: AX2-003 (`catalog/arxiv_part2.md`).
- Source, cited below as [BGVW]: J. Bourgain, F. A. Grünbaum, L. Velázquez, J. Wilkening, "Quantum recurrence of a subspace and operator-valued Schur functions", Comm. Math. Phys. 329 (2014) 1031–1067, arXiv:1302.7286, DOI 10.1007/s00220-014-1929-9. I read the full TeX of arXiv v1. Equation numbers are those of the arXiv v1 rendering; TeX labels are given in brackets.
- Scripts: `code/` (Python 3 with numpy, scipy and finufft). Raw outputs and downloaded texts: `/agent/work/qw_doubling/` (not committed).

Tags:
- **PROVED (unaudited)**: a short argument written out here and checked by me only. PROTOCOL requires an audit before the tag PROVED.
- **NUMERICAL**: a computation; evidence only.
- **CONJECTURE**.

## 0. Verdict

- **Literature status: STILL OPEN.** No paper explains or refutes the observation (§1). At the level of a scout the question is nonetheless answered, as follows.
- **The table is reproduced (§3.1).** All 14 printed numbers are recovered by partial sums truncated at N ≈ 60–100 return steps. The converged values are higher in the 4th digit for 11 of the 14 entries.
- **Doubling is not a general property (§3.2, §3.3).**
  - All 120 Haar-random coins tested at M = 256 (60 square, 60 triangular) have simple spectrum. The smallest gaps are 7.0e-3 (square) and 3.8e-3 (triangular), and they are confirmed at M = 1024.
  - Gap statistics of 3000 more coins show level repulsion and no accumulation at zero.
  - The Fourier matrix itself has simple spectrum for 16 of its 24 assignments of basis vectors to the directions E, N, W, S. This includes the tensor-product convention used elsewhere for the "2-D Fourier walk": eigenvalues 0.575631, 0.361383, 0.354157, 0.270756.
- **Every doubling observed has one of two elementary mechanisms (§4).**
  - **Mechanism (I): symmetry.** Take an operator W, unitary or antiunitary, with W V_0 = V_0 and W U W⁻¹ = λU. W may carry coin phases and a lattice gauge e^{iθ·x}. Then R commutes with W restricted to V_0, and a 2-dimensional irreducible block forces a double eigenvalue.
    - This covers C_G^4 (D4), C_G^3 (S3) and the untabulated C_F^3 (projective S3).
    - It covers C_F^4 through a *magnetic* D4: rotation by 90° combined with the coin phases (1, −i, −1, i) (up to a global phase) and the gauge (−1)^{x_1}, sending U to iU.
  - **Mechanism (II): reduction to 1D.** A conserved charge splits the walk into 1D slices. A 1D "excursion lemma" proved here (Lemma B) says the following. For a nearest-neighbour walk on Z with one right-moving channel, one left-moving channel and any number of lazy channels, R = C†(Π_lazy + P·Π_moving)C, so the moving pair always carries a double eigenvalue.
    - This covers C_0^3, which belongs to the quasi-1D coin class of Kollár et al. on the triangular lattice: R = (2/π)·I_2 ⊕ s.
    - Numerically s = 0.5464791, which matches 8/π − 2 to 3e-10.
- **The proposed group-action theorem explains three of the four rows (§4.5).**
  - For C_F^4 it works only in its projective (magnetic) form.
  - It does not explain C_0^3. There, no symmetry of type (I) forces anything, and the double eigenvalue survives every first-order perturbation: the splitting grows like ε².
- **Why the Fourier coin is the delicate case (§3.4).** The coins with a doubled eigenvalue form a codimension-3 set, and much of it has no symmetry (accidental degeneracies in the sense of von Neumann and Wigner).
  - Near C_F^4 the degenerate set has dimension 13, and its magnetic-symmetric part only 8. All 6 Newton-projected degenerate coins near C_F^4 have no symmetry.
  - Near C_F^3 the degenerate set coincides with the 6-dimensional symmetric family.
  - So symmetry explains every tabulated row, but "doubling if and only if symmetry" is false.
- **Rating as a 48-hour proof target: 2/5 (§6).** The explanation is a one-line symmetry lemma plus a half-page 1D lemma. The only unproved item of substance is that R is simple for generic coins. Proving that needs a computer-assisted proof with rigorous 2D tail bounds; it is technical and has little conceptual payoff.

## 1. Status entry (PROTOCOL format)

### AX2-003  "doubling effect" of the 2D site return operator R  -- STATUS: STILL OPEN

No explanation or disproof has been published. Section 4 resolves it here at scout level: the doubling is non-generic and is induced by symmetry or by a quasi-1D structure.

- **Evidence.**
  - [BGVW] §4.2: "The computation of its eigenvalues reveals a curious doubling effect: there is always an eigenvalue with multiplicity two." … "This points to a general property whose explanation and implications deserve future research."
  - The citation graph lists 26 works citing [BGVW], dated 2019–2026 (queried under both the arXiv id and the DOI). By title and abstract they concern:
    - first-detection and first-hitting times, mostly in 1D or with rank-one detection;
    - splitting probabilities with two targets (2026);
    - recurrence of 1D quantum stochastic walks (2025);
    - mean return times under weak rank-K measurements (2026);
    - a revival protocol on d-dimensional lattices (2022);
    - a single-photon experiment on the line (PRA 110 012219, 2024).

    None of them mentions the 2D multiplicity. The graph misses several directly relevant papers, which I found by author and keyword queries and checked separately (next item).
  - Related work. I grepped these full texts for "doubl", "multiplicit", "degenera", "two-dimensional", "hexagonal" and "square lattice". None treats the multiplicity of the 2D site operator R.
    - Grünbaum, Velázquez, Adv. Math. 326 (2018), arXiv:1702.04032.
    - Cedzich, Geib, Grünbaum, Velázquez, Werner, Werner, CMP 389 (2022), arXiv:1903.07494: topological classification of recurrence, 1D.
    - Grünbaum, Lardizabal, Velázquez, Ann. Henri Poincaré 21 (2020), arXiv:1907.01310: quantum Markov chains.
    - Štefaňák et al., Phys. Scr. (2023), arXiv:2212.00540: 1D three-state walks.
    - Štefaňák, Kiss, Jex, PRA 78 032306 (2008), arXiv:0805.1322.
    - Kollár, Štefaňák, Kiss, Jex, PRA 82 012303 (2010), arXiv:1005.0688.
    - Thiel, Mualem, Kessler, Barkai, arXiv:1909.02114 and arXiv:1906.08112.
    - The trapping-coin classification, PRA 102 012207 (2020).
  - Closest known facts:
    1. [BGVW] §4.1.3: for a constant coin on the line, R_x = ‖f_{2x+1}‖² I_2. In 1D the operator R is scalar.
    2. Štefaňák et al., arXiv:2212.00540v2, Sec. 3, for a one-parameter family of 1D three-state walks: "Numerical simulations indicate that for all coin states in the orthogonal complement to |α1⟩ the Polya number has the same value, which is less than unity." This is a 1D doubling. Lemma B below explains it for every coin.
    3. Thiel et al., arXiv:1909.02114, use the stabilizer subgroup of the detection state to bound total detection probabilities. This is the principle behind Lemma A, but applied to rank-one detection, not to multiplicities of R.
    4. Kollár et al., arXiv:1005.0688, Sec. IV, identify the quasi-1D coin class on the triangular lattice; C_0^3 is a member.
- **What remains.**
  - A rigorous proof that R is simple for generic coins (Conjecture G, §6).
  - The closed form s = 8/π − 2 for C_0^3 (a routine residue computation).
  - Why the two scalar 2×2 blocks of the bipartite square class have the same value, so that R = r·I_4 (§4.4(d)).
- **Searches done.**
  - Citation-graph API: the citation lists of arXiv:1302.7286 and of DOI 10.1007/s00220-014-1929-9, with titles and abstracts scanned for keywords. The saved file is `/agent/work/qw_doubling/citations_abstracts.json`.
  - Scholar-engine web queries, cited-by style:
    - "doubling effect" quantum walk site return probability;
    - "eigenvalue with multiplicity two" return probability operator quantum walk;
    - "subspace recurrence" quantum walk two-dimensional / hexagonal / triangular / Grover / Fourier;
    - monitored recurrence quantum walk plane 2020–2025;
    - author queries for Grünbaum, Velázquez, Cedzich, Werner, Štefaňák, Jex, Kiss and Konno on recurrence and Schur functions.
  - Full-text greps of the papers listed above.
  - Talk slides grepped for the same terms; none mentions the doubling:
    - two talks by F. A. Grünbaum showing the same 2D examples;
    - a seminar talk by M. Štefaňák on recurrence.

  Only [BGVW] itself mentions the doubling.
- **Most recent source confirming openness.** Štefaňák et al., arXiv:2212.00540v2 (27 Nov 2023), Sec. 5: "The same applies to both site and state recurrence for quantum walks on higher dimensional lattices, since in such cases already the evaluation of the Stieltjes operator through multidimensional Fourier transform cannot be easily reduced to calculation of residues as in the one-dimensional case. Nevertheless, the formulas allow to obtain approximations through numerical evaluation." So there is no analytic 2D theory of R, and the doubling is not discussed. The scan of the citation list, which includes items dated 2026, finds nothing more recent on the point.

## 2. Exact definitions ([BGVW], quoted)

### 2.1 Monitored subspace recurrence (Sec. 2)

The measurement protocol:

> "starting at ψ=ψ_0, any step ψ_n → Uψ_n is followed by a measurement of the orthogonal projection P=P_V onto V. When this projective measurement succeeds, the experiment ends. Otherwise the system is projected to V^⊥ …"

The surviving evolution is "Ũ = (I−P)U".

- **Eq. (1)** [eq:an:def]:
  - a_n = P U Ũ^{n−1} P, the "n-step first V-return amplitude operator";
  - μ_n = P U^n P, the "n-step V-return amplitude operator".
- **Eq. (2)** [eq:R:def]:
  - R(ψ) = Σ_{n≥1} ‖a_n ψ‖², the "V-return probability of ψ";
  - Prob(ψ,φ) = Σ_{n≥1} |⟨φ|a_n ψ⟩|².
- **Eq. (3)** [eq:an-sn]: ‖a_nψ‖² = ‖Ũ^{n−1}ψ‖² − ‖Ũ^nψ‖² for ψ ∈ V. Hence "R(ψ) = 1 − lim_{n→∞}‖Ũ^nψ‖²".

### 2.2 Generating functions (Sec. 2.1)

These are unnumbered displays unless a number is given.
- μ̂(z) = Σ_{n≥0} μ_n z^n and â(z) = Σ_{n≥1} a_n z^n.
- μ̂(z) = P G(z) P and â(z) = z P U G̃(z) P, where G(z) = (I − zU)⁻¹ and G̃(z) = (I − zŨ)⁻¹.
- Renewal equations: "(I_V − â(z)) μ̂(z) = I_V", that is, "μ̂(z) = (I_V − â(z))⁻¹ and â(z) = I_V − μ̂(z)⁻¹". In coefficients: μ_n = a_n + Σ_{k=1}^{n−1} μ_k a_{n−k}.
- **Eq. (4)** [eq:STIELTJES]: μ̂(z) = ∫ μ(dλ)/(1 − λz), with μ(dλ) = P E(dλ) P.
- **Eq. (5)** [eq:herglotz]: F(z) = ∫ (λ+z)/(λ−z) μ(dλ) and f(z) = z⁻¹(F(z) − I_V)(F(z) + I_V)⁻¹.
- **Eq. (6)** [eq:reF-|f|], first line: (I_V − z f(z))(F(z) + I_V) = 2 I_V. The paper deduces "â(z) = z f^†(z)", where f^†(z) = f(z̄)^†.

### 2.3 The operator R (Sec. 2.2, unnumbered)

"R(ψ) = ∫_0^{2π} ‖â(e^{iθ})ψ‖² dθ/2π = ⟨ψ|Rψ⟩, R ≡ ∫_0^{2π} f(e^{iθ}) f(e^{iθ})^† dθ/2π", with "0 ≤ R ≤ I_V". Equivalently R = Σ_{n≥1} a_n^† a_n, and this is the form computed below.

### 2.4 Section 4: site recurrence

**1D, eq. (16)** [eq:CC]: the coin is C = [[ρ, −γ], [γ̄, ρ]] with ρ = √(1−|γ|²), "which yields ‖f_{2x+1}‖² = ‖f^{2x−1}‖² = (2/(π|γ|²)){ρ|γ| + (1−2ρ²) arcsin|γ|}". By Sec. 4.1.3, "for a constant coin on the line, all the qubits of all the sites have the same site return probability", so R_x = ‖f_{2x+1}‖² I_2.

**2D square lattice.** The shift is "S|x,→⟩ = |x+e_1,→⟩, S|x,↑⟩ = |x+e_2,↑⟩, S|x,←⟩ = |x−e_1,←⟩, S|x,↓⟩ = |x−e_2,↓⟩" and U = SC. In the basis order (→, ↑, ←, ↓), written below as (E, N, W, S):
- C_G^4 = ½[[−1,1,1,1],[1,−1,1,1],[1,1,−1,1],[1,1,1,−1]];
- C_F^4 = ½[[1,1,1,1],[1,i,−1,−i],[1,−1,1,−1],[1,−i,−1,i]].

**2D "hexagonal" lattice**, taken from [KOLLAR] = Kollár, Štefaňák, Kiss, Jex: "each site has three internal degrees of freedom that control a conditional shift S to the three nearest neighbors". With ω = e^{2πi/3}:
- C_G^3 = ⅓[[−1,2,2],[2,−1,2],[2,2,−1]];
- C_F^3 = (1/√3)[[1,1,1],[1,ω,ω̄],[1,ω̄,ω]];
- C_0^3 = (1/√2)[[0,0,√2],[1,1,0],[1,−1,0]].

**The observation, verbatim:** "Each of these two-dimensional coined walks has a constant coin and no boundary conditions; thus, the site return probability operator R = R_x is independent of the site x. The computation of its eigenvalues reveals a curious doubling effect: there is always an eigenvalue with multiplicity two."

| Lattice | Coin | Printed eigenvalues of R |
|---|---|---|
| Square | C_G^4 | 0.6593, 0.4069, 0.4069, 0.2878 |
| Square | C_F^4 | 0.5517, 0.3882, 0.3882, 0.2880 |
| Hexagonal | C_G^3 | 0.8017, 0.2411, 0.2411 |
| Hexagonal | C_0^3 | 0.6365, 0.6365, 0.5462 |

The paper ends: "This points to a general property whose explanation and implications deserve future research."

**Lattice convention.** The paper does not list the three hexagonal shift vectors. I use the oriented triangular lattice of [KOLLAR]: in lattice coordinates v_0 = e_1, v_1 = e_2, v_2 = −e_1 − e_2, which are three unit vectors at 120°. This choice reproduces the C_G^3 and C_0^3 rows, so it is the intended one.

## 3. Computation (all NUMERICAL)

### 3.0 Method and validation

- **Return amplitudes.** In momentum space U(k) = diag(e^{−ik·v_j}) C and μ_n = (2π)^{−2}∫ U(k)^n dk. U(k)^n is a trigonometric polynomial of degree at most n in each k_i. So on an M×M grid the trapezoid rule is exact for n < M, and μ_0, …, μ_{M−1} are exact up to rounding. They are computed from the eigen-decomposition of U(k) at the grid points (biorthogonal projectors) and a type-1 nonuniform FFT of the band phases. The finufft tolerance is max(1e-12, 4e-16·(2N+1)).
- **First-return amplitudes.** a_n comes from the renewal relation â = I − μ̂⁻¹. The inversion uses a Newton iteration for matrix power series with FFT products, cross-checked against the triangular recursion.
- **Partial sums.** R_N = Σ_{n≤N} a_n^† a_n with N = M − 1. R_N increases to R. The slowest entry is C_F^4's smallest eigenvalue: its increments are 2.1e-4, 7.2e-5 and 2.4e-5 between N = 128, 256, 512 and 1023, so the tail behaves like N^{−1.6}. I report R_1023 (M = 1024) and a geometric extrapolation from N = 255, 511, 1023.
- **Why not Abel means.** The sums R(r) = Σ r^{2n} a_n†a_n converge far too slowly: r = 0.998 gives 0.6506 instead of 0.6594 for C_G^4.
- **Validation.**
  1. The momentum method reproduces the literal monitored walk to 2.3e-12 for N = 40, which is the level of the transform tolerance 1e-12 (`test_validate.py`, six coins). The literal walk is simulated in position space: apply U, record Pψ, delete the origin component, repeat.
  2. 1D versions reproduce R ∝ I_2 and eq. (16).
  3. All symmetry predictions hold to 1e-15.

### 3.1 The table is reproduced

| lattice | coin | printed in [BGVW] | R_N, N = 80 | R_N, N = 1023 | extrapolated |
|---|---|---|---|---|---|
| square | C_G^4 | 0.6593, 0.4069, 0.4069, 0.2878 | 0.6593, 0.4069 ×2, 0.2879 | 0.6594108, 0.4069485 ×2, 0.2878894 | 0.65941, 0.40695 ×2, 0.28789 |
| square | C_F^4 | 0.5517, 0.3882, 0.3882, 0.2880 | 0.5517, 0.3882 ×2, 0.2879 | 0.5518409, 0.3883387 ×2, 0.2885089 | 0.55184, 0.38834 ×2, 0.28852 |
| triangular | C_G^3 | 0.8017, 0.2411, 0.2411 | 0.8017, 0.2412 ×2 | 0.8017249, 0.2411969 ×2 | 0.80173, 0.24120 ×2 |
| triangular | C_0^3 | 0.6365, 0.6365, 0.5462 | 0.6365 ×2, 0.5460 | 0.6366191 ×2, 0.5464764 | 0.63662 ×2 (= 2/π), 0.546479 (= 8/π − 2) |
| triangular | C_F^3 (not in table) | – | – | 0.5086349, 0.1895293 ×2 | 0.50864, 0.18953 ×2 |

Every printed number is matched at some truncation between N = 60 and N = 100:
- C_G^4 and C_G^3 at N = 60;
- C_F^4 at N = 80–90;
- C_0^3 at N = 100.

This is consistent with the finite "transfer matrix" computation the paper describes. Only 0.8017 and 0.4069 (×2) coincide with the converged values to the printed digits. The other 11 printed numbers are 1–5 units low in the 4th digit, which is a truncation effect. At every N the doubled pairs agree to 1e-15, because the degeneracy is exact (§4).

### 3.2 Haar-random coins

- **60 + 60 Haar coins at M = 256** (seed 7, `run_random.py`): every spectrum is simple.

  | lattice | smallest gap | 10% quantile | median | max drift, N = 127 → 255 | min gap/drift |
  |---|---|---|---|---|---|
  | square (U(4)) | 0.00700 | 0.0196 | 0.0483 | 1.8e-3 | 39 |
  | triangular (U(3)) | 0.00377 | 0.0136 | 0.0811 | 3.9e-4 | 16 |

- **Recheck at M = 1024.** The four smallest-gap coins of each lattice keep their gaps (`recheck_small_gaps.py`): square 0.00700, 0.00990, 0.01238, 0.01320; triangular 0.00380, 0.00439, 0.00579, 0.00576.
- **Gap statistics for 1500 + 1500 more coins at M = 128** (seed 31, `run_spacing.py`). "Width" is the spread between the largest and smallest eigenvalue.

  | | square | triangular |
  |---|---|---|
  | smallest gap/width | 0.0147 | 0.0089 |
  | fraction with gap < 0.02·width | 0.27% | 0.20% |
  | fraction with gap < 0.05·width | 3.4% | 1.2% |
  | fraction with gap < 0.1·width | 19.5% | 4.3% |

  Small gaps are suppressed (level repulsion), and the gaps do not accumulate at zero.
- **Conclusion: doubling is not a property of 2D coined walks.** It is non-generic.

### 3.3 Coins with partial symmetry

M = 256 and 3–8 random coins per family, from `run_partial_symmetry.py`, `run_reducible.py`, `run_mechanism2.py`, `run_relabeled_fourier.py` and `check_suspicious.py`. "Always" and "never" refer to the coins sampled.

**Square lattice:**

| family | result | reason |
|---|---|---|
| D4-invariant: commutes with all D4 direction permutations | always doubled, pattern (2,1,1) | D4 has a 2-dimensional irrep |
| random coins sharing the full magnetic-D4 group of C_F^4 (invariant coin space of complex dimension 3) | always (2,1,1), 6/6, gap ≤ 1e-15 | Lemma A |
| C4-circulant, complex | never; median smallest gap 6.7e-3 | C4 is abelian |
| C4-circulant, real orthogonal | always doubled | C4 together with complex conjugation K pairs the characters ±i |
| V4 = {1, s_x, s_y, r²}-invariant | never; median 2.3e-3, maximum 6.6e-2 | the smallest gaps were rechecked at M = 1024 |
| Z2 = {1, s_x}-invariant | never | |
| Kramers class: Θ = D Π_{r²} K with D = diag(1,1,−1,−1), Θ² = −1 | all eigenvalues paired, (2,2) | Kramers |
| decoupled: C = C_x ⊕ C_y on {E,W} ⊕ {N,S} | two doubled pairs | two independent 1D walks |
| one-transit: C\|W⟩ = e^{iφ}\|E⟩ and C maps span{E,N,S} onto span{W,N,S} | always {1, P, P, r}, 8/8 | §4.4(b) |
| bipartite: C maps {E,N} → {W,S} and {W,S} → {E,N} | always r·I_4, 8/8 | §4.4(d) |
| diagonal × C_F^4, generic diagonal | never; median 2.7e-2 | |
| diagonal × C_F^4, momentum-type diagonal diag(e^{it_1}, e^{it_2}, e^{−it_1}, e^{−it_2}) | same R as C_F^4 | a gauge transform |
| the Fourier matrix with its basis assigned to (E,N,W,S) in all 24 ways | 8 doubled, 16 simple | see below |

Of the 24 assignments of the Fourier basis:
- **8 are doubled**, with spectrum 0.5518, 0.3883 ×2, 0.2884. These are exactly the assignments where opposite directions receive Fourier indices that differ by 2, as in [BGVW]; the rule matches the computed status for all 24 (`check_quoted_numbers.py`).
- **16 are simple**, with spectrum 0.575631, 0.361383, 0.354157, 0.270756 at M = 1024, gap 0.00723 and drift 3.8e-6.

The simple class contains the tensor-product convention: directions (1,1), (1,−1), (−1,1), (−1,−1) in the order of D(k_1)⊗D(k_2), which Štefaňák–Kiss–Jex use for their "2-D Fourier walk" (arXiv:0805.1322, Eq. (60)). For that walk the 2-dimensional family ψ_F = (a,b,a,−b) singled out in their Eq. (67) spans an R-invariant subspace (invariance residual 1e-16), but it carries two different eigenvalues, 0.354157 and 0.270756 at M = 1024 (`check_quoted_numbers.py`). Their notion of recurrence differs from monitored recurrence: ψ_F is "transient" in their sense because p_0(t) decays like t^{−2}.

**Triangular lattice:**

| family | result | reason |
|---|---|---|
| S3-invariant | always (2,1) | S3 has a 2-dimensional irrep |
| random coins sharing the projective-S3 group of C_F^3 | always (2,1), 6/6 | Lemma A |
| C3-circulant, complex | never; median 4.6e-2 | C3 is abelian |
| C3-circulant, real orthogonal | always doubled | C3 together with K pairs ω and ω̄ |
| Z2-invariant (swap of two directions) | never; median 1.1e-1 | |
| Kollár class, zero pattern [[0,0,*],[*,*,0],[*,*,0]] | always (2,1) | §4.4(a) |
| diagonal × C_F^3 | always; same R as C_F^3 | every diagonal coin phase is a gauge here: φ_j = α + θ·v_j is solvable |

**1D walks** (`run_1d.py`, M = 8192, 4 Haar coins per pattern), listed by displacement vector:
- (+1,−1): R = P·I_2.
- (+1,0,−1): spectrum {1, P, P}.
- (+1,0,0,−1): spectrum {1, 1, P, P}.
- Simple in every case: (+2,−1), (+1,+1,−1), (+2,−1,−1), (+1,−1,−1), (+1,+1,−1,−1), (+2,+1,−1,−2), and (0,+1,0,−1) monitored on a 3-dimensional subspace with a generic coin.

### 3.4 Local structure near the tabulated coins

- **Splitting under C ↦ C e^{iεH}**, for a fixed random Hermitian H with ‖H‖ = 1 (M = 512):
  - C_G^4, C_F^4 and C_G^3 split linearly: gap ≈ 0.037ε, 0.12ε and 0.028ε respectively.
  - C_0^3 splits quadratically: gaps 1.7e-6, 1.8e-5, 1.4e-4 and 1.2e-3 at ε = 0.003, 0.01, 0.03 and 0.1.
- **First-order splitting map.** J sends a Hermitian direction H to the traceless part of Y†(dR)Y in R³, where Y spans the doubled eigenspace. It is evaluated over all d² Hermitian directions (M = 256, `run_jacobian.py`).

  | coin | singular values of J | rank |
  |---|---|---|
  | C_F^4 | 0.203, 0.131, 0.042 | 3 |
  | C_F^3 | 0.354, 0.152, 0.152 | 3 |
  | C_G^3 | 0.172, 0.172, 7e-15 | 2 |
  | C_G^4 | 0.148, 1e-13, 5e-14 | 1 |
  | C_0^3 | 9e-12, 4e-12, 3e-13 | 0 |

- **Reading.** Assume C ↦ R(C) is C¹, which holds numerically but is not proved. Where J has rank 3, the coins with a doubled eigenvalue form a smooth set of codimension 3 near the base coin: dimension 13 in U(4) and 6 in U(3).
  - At the real coins C_G^4 and C_G^3, J has rank 1 and 2. There the degenerate set is not a smooth set of codimension 3, because the reality of the coin together with D4 or S3 removes first-order splitting channels.
  - At C_0^3, J = 0: the degeneracy survives every first-order perturbation, as §4.4(a) predicts.
- **Are the degenerate coins near the Fourier coins symmetric?** Two checks: the tangent dimension of the symmetric family (`symmetric_family_dim.py`), and Newton projection of random nearby coins onto the degenerate set followed by a symmetry search of Lemma A type (`run_degenerate_search.py`). The symmetric family means coins that carry a conjugate of the base coin's symmetry group, i.e. the same symmetries after a gauge, a global phase and a diagonal change of coin basis, all of which preserve the spectrum of R.

  | base coin | symmetric family (tangent dimension) | degenerate set (dimension) | projected coins at distance 0.05 (M = 256) and 0.15 (M = 128) |
  |---|---|---|---|
  | C_F^4 | 8 | 13 | 6 of 6 doubled (gap ≤ 3e-12) with **no** symmetry; the best candidate fails by 6e-3 to 4e-2 |
  | C_F^3 | 6 | 6 | 6 of 6 doubled, all with the full projective-S3 symmetry to 1e-12 |

  - So C_F^4 lies on a smooth codimension-3 sheet of accidental degeneracies, in the sense of von Neumann and Wigner. Its symmetric family is an 8-dimensional part of that sheet. The magnetic-D4 symmetry explains why C_F^4 itself doubles, but along the 5 remaining directions of the sheet the doubling survives while the symmetry is lost. In this precise sense the Fourier coin is the delicate case.
  - Near C_F^3 the degenerate set coincides locally with the symmetric family.
- **Accidental degeneracies far from the tabulated coins** (`run_degenerate_random.py`, M = 96). I projected the smallest-gap Haar coins onto the degenerate set.
  - Square lattice: 2 of 2 projected coins are doubled with no symmetry.
  - Triangular lattice, 8 projected coins:
    - 6 are doubled with no symmetry (best candidates fail by 0.18–0.27);
    - 1 has only a projective C3 symmetry;
    - 1 has only an antiunitary symmetry with trivial permutation.

    Neither of the last two symmetries forces a multiplicity, so those two are accidental crossings inside a symmetric family.
  - Re-projecting at M = 256 moves these coins by at most 1e-3 and leaves their symmetry status unchanged (checked for 3 triangular coins and 2 square coins). The degenerate coins converge as the truncation is removed, so the accidental doublings are not a truncation artefact.
- **Consequence.** "Doubling if and only if symmetry" is false on both lattices: the doubled coins form a codimension-3 set, and much of it consists of coins without symmetry. In U(4) this is a dimension count (13 against 8 near C_F^4). In U(3) it rests on the sampled projections (6 of 8 without symmetry). The symmetric families explain the tabulated coins, not the whole degenerate set.
- **Side check.** R and R′ = Σ a_n a_n^† have different spectra for random coins; only their traces agree. So no hidden equivalence between R and R′ is at work.

## 4. Mechanisms

### 4.1 Symmetry lemma (PROVED, unaudited)

**Lemma A.** Let W be unitary or antiunitary on H, with W V = V and W U W⁻¹ = λU for some |λ| = 1. Then:
- W P = P W and W Ũ W⁻¹ = λŨ;
- W a_n W⁻¹ = λ^n a_n for every n;
- R(Wψ) = R(ψ) for ψ ∈ V, that is, Q⁻¹ R Q = R for Q = W|_V. If Q = Q_0 K is antiunitary, this reads Q_0 R̄ Q_0⁻¹ = R.

*Proof.* W preserves V and V^⊥, so it commutes with P. Conjugating the products in eq. (1) gives W a_n W⁻¹ = λ^n a_n. Since |λ| = 1, ‖a_n Wψ‖ = ‖W⁻¹ a_n W ψ‖ = ‖a_n ψ‖. Sum over n using eq. (2). ∎

**Corollary.** Let G be the group generated by such operators W. Every eigenspace of R is G-invariant. Its dimension is therefore a sum of dimensions of irreducible (co-)representations of G restricted to V; projective representations are allowed, because λ and the gauge factors contribute only phases.
- If one irreducible constituent has dimension at least 2, R has an eigenvalue of multiplicity at least 2.
- An antiunitary Θ with Θ² = −1 on V makes every multiplicity even (Kramers).

**The operators used.** All of them fix V_0 and have the form W = Q̂ G_θ Π_g, optionally followed by K:
- Π_g is a lattice automorphism g that permutes the directions, v_{p(j)} = g v_j;
- G_θ is multiplication by e^{iθ·x}, which is the identity on V_0;
- Q̂ applies a diagonal coin phase at every site.

Write Q = (coin phases)·(permutation p) and D_θ = diag(e^{iθ·v_j}). Then W U W⁻¹ = λU holds exactly when
- Q D_θ C Q⁻¹ = λC (unitary case), or
- Q D_θ C̄ Q⁻¹ = λC (antiunitary case).

The restriction of W to V_0 is Q. `code/symmetries.py` searches every g, in both cases, by solving these phase equations.

### 4.2 The tabulated rows (and C_F^3)

Every identity below is checked in `code/verify_symmetries.py`; the residuals are 0 up to 5e-16.

**(a) C_G^4 (PROVED, unaudited).** C_G^4 = 2|s⟩⟨s| − I commutes with all permutations of (E, N, W, S). The point group D4 acts on V_0 as A1 ⊕ B1 ⊕ E, with
- A1 spanned by (1,1,1,1)/2,
- B1 spanned by (1,−1,1,−1)/2,
- E = span{E−W, N−S}.

So R = r_{A1}|A1⟩⟨A1| + r_{B1}|B1⟩⟨B1| + r_E Π_E. Numerically r_{A1} = 0.6594108, r_E = 0.4069485 (double) and r_{B1} = 0.2878894.

The same symmetry explains a remark in the caption of [BGVW] Fig. 3 [fig:SQUARE]. The figure plots return probabilities of ψ_x(t) = cos t|x,→⟩ + sin t|x,←⟩, and the caption says: "Curiously, the change φ_x^3 = (1/√2)(|x,↑⟩+|x,↓⟩) yields a 3-dimensional subspace with the same return probability plot as the whole site." The text repeats it as the observation that "the return probability to the four-dimensional site subspace coincides with the return probability to one of its three-dimensional subspaces".

Take the reflection s: x_2 ↦ −x_2 together with N ↔ S, which commutes with U. The plotted states are even under s, so the walker's state stays even under s, both in the free and in the monitored evolution. On V_0 the even part of s is exactly span{|→⟩, |←⟩, (|↑⟩+|↓⟩)/√2}. So for s-even states, projecting onto this subspace and projecting onto the whole site give the same result, and the two monitored experiments coincide. For the original choice (|↑⟩ + i|↓⟩)/√2 the subspace is not the even part of s, and the argument does not apply.

**(b) C_G^3 (PROVED, unaudited).** C_G^3 commutes with all permutations. The oriented triangular lattice realizes all of S3: the 3-cycle is a rotation by 120°, and the swap v_1 ↔ v_2 is the integer matrix [[1,−1],[0,−1]]. V_0 decomposes as A1 ⊕ E, where E is the space of vectors with coordinate sum zero. So R = 0.8017249 |A1⟩⟨A1| + 0.2411969 Π_E.

**(c) C_F^4 (PROVED, unaudited).** Two symmetries:
- the reflection x_2 ↦ −x_2 with the coin permutation N ↔ S. Exactly, Q_s C_F Q_s⁻¹ = C_F;
- the rotation by +90° with coin phases and a gauge: Q_r|E⟩ = −i|N⟩, Q_r|N⟩ = −|W⟩, Q_r|W⟩ = i|S⟩, Q_r|S⟩ = |E⟩, with θ = (π, 0) (the gauge (−1)^{x_1}) and λ = i. Then Q_r D_{(π,0)} C_F Q_r⁻¹ = i C_F, where D_{(π,0)} = diag(−1, 1, −1, 1).

How these act on V_0:
- On span{E+W, N−S}, with orthonormal basis (E+W)/√2 and (N−S)/√2: Q_r = [[0, −1], [−i, 0]] and Q_s = diag(1, −1). They have no common eigenvector, so the block is irreducible and R = r·I_2 on it, with r = 0.3883387.
- On span{E−W, N+S}: Q_s = I and Q_r = [[0, 1], [−i, 0]], whose eigenvalues ±e^{−iπ/4} are distinct. This gives two simple eigenvalues, 0.5518409 and 0.2885089, with eigenvectors ∓e^{iπ/4}(E−W) + (N+S).

For the symmetry explanation this row is delicate because the symmetry is projective. The plain permutations commuting with C_F^4 are just {1, s}, which force nothing. The relabeling experiment of §3.3 (16 of 24 assignments simple) shows that the doubling is tied to this particular magnetic symmetry. §3.4 adds a second sense: C_F^4 also lies on a larger sheet of accidental degeneracies.

**(d) C_F^3, not in the table (PROVED, unaudited).**
- The transposition v_1 ↔ v_2 is a lattice reflection, and Q_t C_F^3 Q_t⁻¹ = C_F^3 exactly.
- The 3-cycle v_0 → v_1 → v_2 → v_0 acts by Q_c|0⟩ = ω̄|1⟩, Q_c|1⟩ = ω|2⟩, Q_c|2⟩ = |0⟩, with θ = (−2π/3, 2π/3) and λ = ω. Then Q_c D_θ C_F^3 Q_c⁻¹ = ω C_F^3.

Q_t and Q_c do not commute on V_0, and the orthogonal complement of (ω̄, 1, 1) is irreducible under them. So R = 0.5086349 on (ω̄,1,1)/√3, plus 0.1895293·I_2 on the complement.

**(e) C_0^3.** No symmetry of the Lemma A type forces a multiplicity. The exhaustive search over point group × coin phases × gauge × antiunitary gives the pattern (1,1,1). The mechanism is the reduction to 1D in §4.4(a).

### 4.3 The 1D excursion lemma (PROVED, unaudited)

**Setting.** U = S C acts on ℓ²(Z) ⊗ C^d, with S|x, j⟩ = |x + s_j, j⟩. Exactly one index j₊ has s = +1 and exactly one index j₋ has s = −1. The remaining indices form the set L of lazy channels, with s_j = 0 and |L| = d − 2 ≥ 0. Take V = V_0, the site 0.

**Lemma B.** R = C† (Π_L + P (Π_{j₊} + Π_{j₋})) C for a single number P ∈ [0, 1]. Hence R has eigenvalue 1 with multiplicity d − 2 and eigenvalue P with multiplicity 2.

*Proof.*
1. **Structure of a_n.** Lazy channels do not move and the moving channels move by ±1, so a_1 = Π_L C. A walker that leaves site 0 through j₊ is at site 1 in state j₊. It cannot reach site −1 without visiting 0, and it can enter 0 only from site 1 through j₋. Hence, for n ≥ 2,

   a_n = ρ_{n−1}|j₋⟩⟨j₊|C + λ_{n−1}|j₊⟩⟨j₋|C.

   Here ρ_k is the amplitude that a walker that has just arrived at site 1 in state j₊ first enters site 0 exactly k steps later; λ_k is the same amplitude for a walker that has just arrived at site −1 in state j₋. The cross terms vanish in a_n†a_n. Eq. (2) then gives R = C†(Π_L + P_+ Π_{j₊} + P_− Π_{j₋})C, with P_+ = Σ|ρ_k|² and P_− = Σ|λ_k|².
2. **Local scattering matrix.** Let m = {j₊, j₋} and use the blocks of C to define

   T(z) = C_{mm} + z C_{mL}(I − z C_{LL})⁻¹ C_{Lm}.

   T is the transfer function of the unitary colligation C. It is analytic and contractive in the disc: T†T = I − (1−|z|²)X†X with X = (I − zC_{LL})⁻¹C_{Lm}. It is unitary a.e. on the circle. The generating function of "arrive at a site in channel α, then leave it for the first time through channel β" is z T(z)_{βα}. Write a = T_{++}, b = T_{+−}, c = T_{−+}, d = T_{−−} (the row is the exit channel) and Δ = ad − bc.
3. **Excursion equations.** Let g(z) = Σ ρ_k z^k, and let h be the corresponding generating function for "just arrived at site 1 in j₋, first entry into 0". From site 1 the walker either exits through j₋ into 0, or exits through j₊ to site 2; from site 2 it must come back to site 1 in state j₋, with amplitude g by translation invariance. This gives
   - g = zc + z a g h,
   - h = zd + z b g h.

   Eliminating h gives g·D = zc, with D := 1 − z²Δ − z b g.

   The mirror quantities satisfy g′ = zb + z d g′ h′ and h′ = za + z c g′ h′, so g′(1 − z²Δ − z c g′) = zb. The power series g̃ := zb/D satisfies z c g̃ = z b g. Hence 1 − z²Δ − z c g̃ = D, so g̃ solves the mirror equation. The mirror equation has a unique power-series solution with zero constant term (solve for the coefficients one at a time), so g′ = zb/D.
4. **Boundary values.** g and g′ lie in H², since Σ|ρ_k|² ≤ 1. D also lies in H² and D(0) = 1, so D ≠ 0 a.e. on the circle. Hence |g| = |c|/|D| and |g′| = |b|/|D| a.e. A 2×2 unitary matrix has |b| = |c|, so |g′| = |g| a.e. and P_− = ‖g′‖²_{H²} = ‖g‖²_{H²} = P_+. ∎

**Remarks.**
1. For d = 2 this is [BGVW] §4.1.3: R_x is scalar for every constant coin on the line. In that case it is also Kramers' theorem for Θ = σ_y Π K, where Π is the parity x ↦ −x. Θ² = −1 and Θ U Θ⁻¹ = (det C)⁻¹ U.
2. For d ≥ 3, V_0 is odd-dimensional, so it carries no Kramers pairing. The mechanism is the identity |T_{+−}| = |T_{−+}| for the lossless 2×2 local scattering matrix, not a symmetry of U.
3. The proof only uses that the scattering between the two moving channels is a 2×2 inner function. It therefore applies unchanged when lazy loops pass through unmonitored states, and when one kind of move takes several steps, because delays are unimodular factors on the circle. §4.4 relies on this.
4. Numerical check (`run_mechanism2.py`): ‖R − C†(Π_L + P Π_m)C‖ ≤ 2.2e-7 for d = 2, 3, 4, with 3 Haar coins each. Here P = ∫|g|² dθ/2π is computed from the closed-form root of the quadratic.
5. Lemma B covers the doubling that Štefaňák et al. (arXiv:2212.00540) observe numerically for their three-state walks on the line, which have displacements (−1, 0, +1).

### 4.4 Quasi-1D classes in 2D (PROVED, unaudited, given Lemma B)

A conserved charge q(x, j) = ℓ(x) + c_j, with ℓ linear and integer offsets c_j, exists exactly when C_{kj} ≠ 0 implies ℓ(v_k) = c_j − c_k. In that case U preserves every slice {q = const}. R is block-diagonal along the charge decomposition of V_0, and each slice is a 1D walk to which Lemma B (with Remark 3) applies.

**(a) Triangular lattice, Kollár class** (C_{00} = C_{01} = C_{12} = C_{22} = 0, as for C_0^3).
- **Charge and slices.** The charge is q = a + [j = 2], where x = a e_1 + b e_2. V_0 splits into span{|0⟩, |1⟩} (q = 0) and span{|2⟩} (q = 1).
- **The q = 0 slice is a 1D walk in b.** Output channel 1 moves b by +1 and stays in the column a = 0. A left move is output channel 2: it goes to (a − 1, b − 1), which is off the monitored site, and the next step is the forced transit 2 → 0 back to (0, b − 1). So the slice is a two-state walk on the line whose left moves take two steps and carry the phase of the entry C_{02}.
- **The q = 0 block is scalar.** Every excursion has as many left moves as right moves. A 1D excursion of length 2m therefore becomes a slice excursion of length 3m, and it picks up the phase C_{02}^m, which depends only on m. So Σ‖a_nψ‖² is unchanged and the q = 0 block of R equals the R of a constant-coin two-state walk on the line, which is scalar by [BGVW] §4.1.3 (or Lemma B with d = 2). Hence R = P·I_2 ⊕ s.
- **Value of P for C_0^3.** The 1D walk is the one with coin (1/√2)[[1, 1], [−1, 1]] in the basis (arrived by a right move, arrived by a left move), for which |γ|² = 1/2. Eq. (16) gives P = (2/(π·½))·½ = 2/π.
- **The third eigenvalue s for C_0^3.** s is the monitored return probability of a single state of the same 1D walk, namely the transit state.
  - NUMERICAL: the 1D computation gives 0.5464790892 at N = 65535, with a remaining tail of about 3e-10. For comparison, 8/π − 2 = 0.5464790895.
  - A residue computation should prove this value.
- **Splitting.** Split a perturbation direction C ↦ C + εE into the part of E on the allowed entries and the rest.
  - The allowed part is tangent to the class: C†E restricted to the block-diagonal part is still anti-Hermitian. Along the class the 2×2 block stays scalar.
  - The pattern-breaking part changes the charge on a single step. To first order it changes a_n only between different charge sectors. Because a_n is block-diagonal, this cannot change the q = 0 block of R to first order. It only creates off-diagonal entries between the pair and the third eigenvector, which split the pair at order ε².
  - This matches the rank-0 Jacobian and the ε² splitting of §3.4.

**(b) Square lattice, one-transit class** (C|W⟩ = e^{iφ}|E⟩, and C maps span{E,N,S} onto span{W,N,S} by a 3×3 block B).
- The charge is q = x_1 + [j = W].
- R = B†(Π_W + P(Π_N + Π_S))B ⊕ r_W, so the spectrum is {1, P, P, r_W}.
- The eigenvalue 1 belongs to the state B⁻¹|W⟩, which returns at step 2 with certainty.
- Checked on 8 of 8 coins. P from the 1D slice computation agrees with the 2D value to within 5e-5; the 2D value is the N = 511 partial sum.

**(c) Square lattice, decoupled class** C = C_x ⊕ C_y: R = P_x I_2 ⊕ P_y I_2.

**(d) Square lattice, bipartite class** C = [[0, B_2], [B_1, 0]] with respect to {E,N} ⊕ {W,S}, with charge q = x_1 + x_2 + [j ∈ {W,S}].
- NUMERICAL: R = r·I_4 for 8 of 8 coins, with and without extra symmetry.
- **Each 2×2 block is scalar (PROVED, unaudited).** The q = 0 slice is the pair of antidiagonals x_1 + x_2 ∈ {0, −1}. With t = x_1 − x_2 it is a nearest-neighbour two-state walk on the line with a 2-periodic coin: B_1 at even t and B_2 at odd t.
  - E and S are the arrival states of +1 moves; N and W are the arrival states of −1 moves.
  - Every return path of length n spends exactly n/2 steps at odd t. So a phase on B_2 multiplies a_n by a phase depending only on n, and we may assume det B_1 = det B_2 =: δ.
  - Then Θ = σ_y Π K, with Π: t ↦ −t, satisfies Θ U Θ⁻¹ = δ⁻¹U. The parity Π preserves the 2-periodic coin pattern, Θ fixes V_0, and Θ² = −1. Kramers forces the block to be scalar.
  - The q = 1 slice is handled the same way.
- Why the two blocks have the same value is not explained here. In the 1D picture it says that the return probability is the same whether the monitored site carries the coin B_1 or B_2.

**(e) Triangular lattice: there are no other classes (PROVED, unaudited).** Suppose a charge with ℓ ≠ 0 exists. Then C maps span{j : c_j = t} onto span{k : ℓ(v_k) + c_k = t} for each t, so the multisets {c_j} and {ℓ(v_k) + c_k} coincide.
- If all c_j are distinct, C is a phase-permutation matrix and the walk is deterministic.
- Otherwise the multiset is {t_1, t_1, t_2} with t_1 ≠ t_2, sitting at labels A, B (value t_1) and C (value t_2). The identity ℓ ≡ 0 is excluded, so the value t_2 must move to another label, say A. Then ℓ = (t_2 − t_1)(e_A − e_C) on the directions, and C maps span{A, B} onto span{B, C} and |C⟩ to |A⟩.

That is class (a) after relabeling, and every relabeling of the three directions is a lattice symmetry of the oriented triangular lattice. So every quasi-1D triangular coin with a 2-dimensional block doubles.

### 4.5 What the proposed group-action theorem explains

The proposal reads: "if a group G acts on the coin space, commutes with the walk and fixes the origin, then R commutes with G". This is Lemma A.
- **With G = plain direction permutations**, it explains C_G^4 and C_G^3.
- **C_F^4 (and C_F^3)** are explained only once W may carry coin phases and a lattice gauge e^{iθ·x}, and may send U to λU, i.e. a projective (magnetic) action. With plain permutations C_F^4 has only {1, s}, which forces nothing.
- **C_0^3 is not explained.** It needs §4.4. The charge alone gives a U(1) block decomposition, and U(1) has only 1-dimensional irreps. The doubling inside the 2-dimensional block comes from Lemma B.

## 5. Claims ledger

| # | claim | tag |
|---|---|---|
| 1 | No published explanation or disproof of the doubling (searches in §1) | literature status as of 2026-12 |
| 2 | The table is reproduced; the printed values are truncations at N ≈ 60–100; converged values in §3.1 | NUMERICAL |
| 3 | Lemma A (a symmetry implies that R commutes with it) and its corollary | PROVED (unaudited) |
| 4 | The explicit symmetries of C_G^4, C_G^3, C_F^4, C_F^3 force the double eigenvalue | PROVED (unaudited; exact algebraic identities) |
| 5 | Lemma B (1D excursion lemma) | PROVED (unaudited; routine H² details) |
| 6 | Quasi-1D classes (a)–(c) always double; for C_0^3, R = (2/π)·I_2 ⊕ s; on the triangular lattice (a) is the only nontrivial quasi-1D class | PROVED (unaudited) |
| 7 | s = 8/π − 2 for C_0^3 | NUMERICAL (to 3e-10) |
| 8 | The bipartite square class: each 2×2 block is scalar (Kramers) | PROVED (unaudited) |
| 8′ | The bipartite square class: the two blocks are equal, so R = r·I_4 | NUMERICAL |
| 9 | For Haar-almost every coin, R has simple spectrum | CONJECTURE (strong numerical evidence, §3.2) |
| 10 | The doubled coins form a codimension-3 set. Near C_F^4 most of them have no symmetry, and on both lattices accidental doublings without symmetry exist far from symmetric coins; near C_F^3 the degenerate set is the symmetric family | NUMERICAL (assumes C ↦ R(C) is C¹; Newton projections in §3.4) |
| 11 | Of the 24 assignments of the Fourier basis to the directions, 8 double (exactly those where opposite directions get Fourier indices differing by 2) and 16 are simple | NUMERICAL (all 24 at M = 128 and 256; one simple representative at M = 1024) |

## 6. Assessment and rating

**The smallest precise conjecture.** This is what is left of "a general property".

> **Conjecture G.** For Haar-almost every C ∈ U(4) (square lattice, shifts ±e_1, ±e_2) and for Haar-almost every C ∈ U(3) (oriented triangular lattice), the site return operator R has simple spectrum.

Two weaker statements already refute "there is always an eigenvalue with multiplicity two":
- (G1) some coin has simple R, certified rigorously;
- (G2) R is simple on a nonempty open set of coins. This follows from G1 once continuity of C ↦ R(C) is proved.

The numerics suggest a sharper picture, also unproved. The coins with a multiple eigenvalue form a set of codimension 3, as for a generic family of Hermitian matrices (von Neumann–Wigner). Symmetric coins form lower-dimensional parts of that set, except near C_F^3, where they fill it locally (§3.4).

**The true statement that explains the table** is Lemma A together with §4.2, Lemma B and §4.4. It would fill 2–3 pages, mostly bookkeeping.

**Rating: 2/5 as a 48-hour proof target.** The question was whether there is a nontrivial theorem to prove or whether the answer is a one-line symmetry remark.
- **Three rows: a one-line symmetry remark.** For the Fourier row one has to find the right projective symmetry, which the authors appear to have missed.
- **The C_0^3 row: a half-page 1D lemma**, proved above.
- **The only unproved item, G1: a computer-assisted 2D tail estimate.** R_N is exactly computable, but a rigorous bound on R − R_N = Σ_{n>N} a_n†a_n needs explicit dispersive decay of μ_n carried through the renewal inversion.
  - The tail decays roughly like N^{−1.6} for the slowest case.
  - For a Haar coin with gap about 0.05, accuracy ±0.01 suffices, so the analysis is feasible.
  - It is technical and conceptually unrewarding. A short note is the natural by-product. I do not recommend this as a main target.

**False or forbidden routes:**
- "doubling if and only if symmetry": the degenerate set contains many coins without symmetry (§3.4);
- R and R′ being isospectral (they are not, §3.4);
- Abel-summation numerics (too slow, §3.0);
- trusting the 4th printed digit of the table (§3.1).

## 7. Reproduction

Run everything from `code/`. Outputs go to `/agent/work/qw_doubling/`.

- **Library:**
  - `qwR.py`: return moments in 2D and 1D, series inversion, R;
  - `symmetries.py`: symmetry search and forced multiplicities.
- **Table and validation:**
  - `python3 test_validate.py`: momentum method against the literal monitored walk.
  - `python3 run_table.py 1024`: the table coins and C_F^3; saves `a_*_M1024.npy`.
- **Random coins:**
  - `python3 run_random.py 256 60 7`, then `python3 recheck_small_gaps.py`: Haar coins and the M = 1024 rechecks.
  - `python3 run_spacing.py 128 1500`: gap statistics.
- **Symmetries:**
  - `python3 run_symmetries.py` and `python3 look_eigvecs.py`: symmetry search and eigenvectors.
  - `python3 verify_symmetries.py`: exact checks of §4.2.
- **Partial-symmetry families (§3.3):**
  - `python3 run_partial_symmetry.py 256 8` and `python3 check_suspicious.py`.
  - `python3 run_reducible.py 512`: random coins with magnetic or projective symmetry; the one-transit class.
  - `python3 run_relabeled_fourier.py`: the 24 Fourier assignments.
  - `python3 check_quoted_numbers.py 1024`: the tensor-product Fourier walk and its ψ_F subspace; the Abel-mean figures of §3.0; the index-difference rule for the 24 Fourier assignments.
- **1D and quasi-1D:**
  - `python3 run_1d.py 8192 4`: 1D survey.
  - `python3 run_mechanism2.py`: check of Lemma B; the bipartite class.
  - `python3 c03_reduction.py` and `python3 run_extra.py`: the C_0^3 reduction, perturbation splitting, high-precision 1D values and the truncation table.
- **Local structure:**
  - `python3 run_jacobian.py 256`: splitting Jacobians.
  - `python3 symmetric_family_dim.py`: tangent dimension of the symmetric families.
  - `python3 run_degenerate_search.py 256 3 0.05` and `python3 run_degenerate_search.py 128 3 0.15`: Newton projection onto the degenerate set near C_F^4 and C_F^3, with a symmetry search on each projected coin.
  - Arguments of `run_degenerate_random.py`: M, number of Haar coins, number projected, lattices, seed, and the refinement M. It applies the same projection to the smallest-gap Haar coins.
    - `python3 run_degenerate_random.py 96 40 2 square 23 256`: 2 square coins, refined at M = 256.
    - `python3 run_degenerate_random.py 96 120 8 tri 29`: 8 triangular coins.
    - `python3 run_degenerate_random.py 96 120 3 tri 29 256`: refinement of the first 3 triangular coins.
