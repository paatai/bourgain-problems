*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `RESULT-3.md`, and line numbers refer to it; the corrections F1 to F8 are made in the published version. sha256 of the original report: 646cd2b95252e91c4db48a803e2f0ab833807b33314e8eb529e60822c58cd518.*

# AUDIT of RESULT-3.md (P156, third part: operators on Z² with two phases), Sections 5 to 11

**Object.** `RESULT-3.md`, sha256 `bb96d9aac3db02c5329fbf13d7555ceaa4204f158807380a11fe6305f8cbc5cb`, with [R1] = the first version of `RESULT.md` (`fd7660e2...`) and [R2] = the first version of `RESULT-2.md` (`dcb4515d...`). All three hashes were checked. "Line n" is the line number in `RESULT-3.md`.

**Referee.** An AI agent, 30 December 2026. I did not look for reports of the author's helpers.

**Notation.** λ^(−q²/20) is a power of λ. ε' is the number of 3.1. 𝒦 is the compact set of levels. All other letters are those of the note.

## 1. Result

I found no gap and no error in the proofs of Sections 5 to 10. Theorems 1Z, 2Z and Corollary Z are proved as stated, given Sections 1 to 4 and the quoted lemmas of [R2]. (Those are not my part. I read them too and found no error there, see Section 7.)

One half-sentence is missing in the proof of Lemma 17Z. The other findings concern the wording on the state of the art and the credit, in Sections 0.3 and 11. No theorem, constant or exponent has to be changed.

**The part as a whole (Sections 5 to 11): VALID WITH MINOR FIXES.**

| Statement | Lines | Verdict |
|---|---|---|
| Lemma 9Z (resonant sites) | 430–445 | VALID |
| Lemma 10Z | 447–459 | VALID |
| Proposition AZ | 250, 461–465 | VALID |
| Lemma 11Z | 469–493 | VALID |
| Lemma 12Z | 495–497 | VALID |
| Proposition BZ | 252, 499 | VALID |
| Proposition CZ (extension lemma) | 254, 501–529 | VALID |
| Proposition DZ (base lemma) | 256, 531–561 | VALID |
| Proposition EZ (counting) | 258, 563–587 | VALID |
| Proposition FZ (induction) | 593–601 | VALID |
| Theorem 2Z | 43–46, 603–605 | VALID |
| Equidistribution, existence of the IDS | 609–611 | VALID |
| Lemma 17Z | 613–619 | VALID WITH MINOR FIXES (finding F1) |
| Theorem 1Z | 31–33, 621–625 | VALID |
| Corollary Z | 35–39, 627 | VALID |
| Section 11 (scope, sources, novelty) | 629–678 | VALID WITH MINOR FIXES (findings F2 to F8) |

## 2. Findings

None of them touches the mathematics of a theorem.

### F1. Lemma 17Z: an inequality without a reason (lines 613, 617)

*What is wrong.* The lemma is stated for N ≥ N₀, λ ≥ λ₀ with the numbers of Proposition FZ. The proof uses 64N²λ^(−N/8) ≤ 1/2 and gives no reason. It does not follow from the general convention λ ≥ e: for λ = e it is false for N = 114 and true for all N ≥ 115. In (10.1) the note says "increase N₀ if necessary", here it does not.

*Seriousness.* Formal. The inequality is true for the λ₀ of the proof. Section 5 needs K = λ^(c₀/2) ≥ 100 with c₀ = 1/(16M), so λ₀ ≥ 100^(32M) ≥ 10^64, and then 64N²λ^(−N/8) ≤ 64N²·10^(−8N) ≤ 1/2 for every N ≥ 1. (The other condition, N/2 − 1 ≥ N/4, means N ≥ 4 and follows from (3.1).) One can also increase N₀ with the same λ₀, because C(N) and LDT(N) hold for all larger N; then only the constant C of Theorem 1Z changes. The repair is complete.

*Corrected text*, before Lemma 17Z: "We increase N₀ once more, if necessary, so that (10.1) holds and N₀ ≥ 115. Then 64N²λ^(−N/8) ≤ 1/2 for all N ≥ N₀ and λ ≥ e. λ₀ is not changed."

### F2. State of the art: separable potentials (lines 41 and 670)

*What is wrong.* "I found no exponent larger than 1/16 for a potential on Z² that depends on both phases" is, as a description of the state of the art, not right for v = f(x) + g(y). Such v can satisfy (H), for instance cos 2πx + a cos 2πy with |a| ≠ 0, 1. For them H(z) = H_f ⊗ 1 + 1 ⊗ H_g, so 𝗇 = 𝗇_f ∗ 𝗇_g and

|k(E) − k(E')| ≤ sup_s |k_f(s + E − E') − k_f(s)|.

If f is not constant, ω₁ is Diophantine and λ ≥ λ₀(f), then k_f is Hölder continuous, hence so is k:
* The Lyapunov exponent of H_f is ≥ log λ − c at all energies (theorem of Sorets and Spencer; read as the case d = 1 of P. Duarte, S. Klein, arXiv:1211.4002v3, Theorem 2.3).
* Positive Lyapunov exponent implies local Hölder continuity (Goldstein and Schlag, Ann. of Math. 154 (2001), for strongly Diophantine numbers; for all Diophantine numbers R. Han, W. Schlag, arXiv:2511.07607v2, Theorem 1.1).

The note knows that this case is special (line 27: "not an interesting example"), but lines 41 and 670 do not exclude it.

*Seriousness.* Minor, wording. The novelty of Theorem 1Z for non-separable v is not affected.

*Corrected text* for 11.3: "For separable potentials f(x) + g(y) the IDS is the convolution of two one-dimensional ones, hence Hölder continuous for large λ (Goldstein and Schlag, Ann. of Math. 154 (2001); for all Diophantine ω₁ R. Han, W. Schlag, arXiv:2511.07607v2, Theorem 1.1). Apart from this case I found no exponent larger than 1/16 for a potential on Z² that depends on both phases." In 0.3 add "for non-separable v".

### F3. The comparison of the hypotheses is missing in Section 0.3 (line 41)

*What is wrong.* Section 0.3 compares with Liu's exponent but does not say that his hypothesis on v is weaker for general real analytic v. Section 11.3 (line 670) says it clearly and correctly. A reader who reads only the theorems gets a too favourable picture.

*Seriousness.* Minor, wording.

*Corrected text* for line 41: "The best exponent known before for non-separable v is, as far as I know, 1/16 − ε, for almost every (ω₁,ω₂), if v is not constant on any line segment (Liu; see 11.3). For trigonometric polynomials this hypothesis is the same as (H); for general real analytic v it is weaker than (H)."

### F4. Credit: Bourgain–Kachkovskiy Theorem 5.1, and Liu's "width" (lines 652, 653, 667)

*What is missing.*
* [3, Theorem 5.1] is a counting theorem: for ω₁ = ω₂ = ω with ‖kω‖ ≥ C|k|^(−1−δ), a semialgebraic set that contains no long segment is visited at most (deg)^C C_ω N^(3/4+3δ) times. Liu quotes it as [1, Lemma 8.10] with N^(3ϰ−9/4), ϰ his Diophantine exponent. It is the source of his δ = 13/4 − 3ϰ and so of the exponent 1/16 ([1, Remarks 3.30 and 9.2]). Hence it is the direct predecessor of Proposition KZ. The note only says that [3] "treat ω₁ = ω₂", and in 11.3 "main results read".
* The "width" of a region in [1, Section 2] (every point n of the region lies in an elementary region of size M contained in it, at distance ≥ M/2 from the rest of the region) has the role of the conclusion of Lemma L.

*Seriousness.* Minor, credit. All quotations that are in the note are correct.

*Corrected text* for line 653: "Bourgain and Kachkovskiy [3, Theorem 5.1] prove the bound N^(3/4+3δ) for ω₁ = ω₂ and semialgebraic sets without long segments. Liu [1, Lemma 8.10] uses it for two Diophantine numbers; it is the source of the exponent 1/16." For line 652 add: "The property of regions that is proved in Lemma L replaces the 'width' in [1, Section 2]."

### F5. Section 11.1, item 1: right for even D only (line 637)

*What is wrong.* "The Green's function of a box [0,D)² on this row tends to that of the free Laplacian on [0,D)" is true for even D (entries 0, ±1, no decay). For odd D the free Laplacian on [0,D) has the eigenvalue 0. Then the Green's function has no limit; its norm is at least of order λ, and it does not decay along the row. The conclusion (all these boxes are bad, C(N) is false at the first scales) is right in both cases.

*Seriousness.* Minor, a remark outside the proofs.

*Corrected text*: "... tends for even D to that of the free Laplacian on [0,D), which does not decay; for odd D the free Laplacian has the eigenvalue 0 and the Green's function is of order at least λ on the row. In both cases (G2) fails for large λ ..."

### F6. Section 11.3, Comparison: the hopping term (line 670)

*What is missing.* [1] allows, in place of Δ, every self-adjoint Toeplitz operator with exponentially decaying entries, which may also depend on the phase. The present text treats nearest-neighbour hopping only. In this respect [1] is more general.

*Seriousness.* Minor. *Corrected text*: add "Theorem 3.28 of [1] also allows self-adjoint long-range hopping with exponentially decaying coefficients; here only nearest-neighbour hopping is treated."

### F7. Section 11.3: a missing reference

S. Jitomirskaya, W. Liu, Y. Shi, *Anderson localization for multi-frequency quasi-periodic operators on Z^d*, GAFA 30 (2020), 457–481, arXiv:1908.03805v1, contains the model of this note (Example 0 with d = 2). It proves, for frequencies outside a set of small measure, a large deviation estimate with an unspecified exponent γ ∈ (0,1) (Theorem 4.1) and localization (Theorem 1.1), if v is not constant on any horizontal and on any vertical line. There is no statement on the IDS. It also belongs to item 4 of 11.1 (lattices Z^d).

A related optional remark for item 1 of 11.1: if v is constant on some segment, but on no horizontal and on no vertical line, [2, Proposition 4.6] still gives a large deviation estimate with an unspecified exponent for almost every (ω₁,ω₂). What is open there is the exponent 1 − ε.

*Seriousness.* Minor, completeness.

### F8. Section 11.4, second item (line 678)

The sentence that two internal referees "found no error and no gap" is a statement about the process. A reader cannot check it, and it proves nothing. I recommend leaving it out of a version for publication.

*Seriousness.* A remark.

## 3. Line-by-line check of Sections 5 to 10

I went through these sections eight times, with [R2] open at each "as in [R2]". The list gives the points on which each proof depends, with my own computation.

### 3.1 Order of the constants

ε → ε', β, σ, κ, d₁, d₂, d₃, d. Then (A, ε) → C₃, C₄; (v, 𝒦) → ρ₁, M, C_R; (v, 𝒦, d) → η₁, r₁, C₁; then A₂, C_\*, N₁; then c₀ = 1/(16M), a₀, a' in AZ, and c₀ = 1/(20Mr₁), q_D, λ_D(q_max) in DZ; then the thresholds of BZ, CZ, EZ (that of EZ may depend on a'); then N₀ → q_\* → λ₀.

Every constant depends on earlier ones only. None depends on e, z, N or q. In Section 8 λ_D depends on q_max, and the text says so.

### 3.2 Hypotheses of the quoted lemmas at the places where they are used

| Lemma | Place | Data | Why the hypotheses hold |
|---|---|---|---|
| 5 | AZ | ρ = ½λ^(−2c₀), K = λ^(c₀/2), a = 2N^(ε'/2) log λ, t = ½N^β log λ | \|φ\| ≤ λ^(2\|V\|), \|φ(x₁)\| ≥ 1, t > 2a |
| 5 | BZ | ρ = ½λ^(−5D), K = λ, a = H log λ, t = ½N^β log λ | 2D\|V\| ≤ H, D₁\|V\| ≤ H, H ≤ N^(2ε')/40 |
| 5 | CZ, Step 4 | ρ = r_y/2, K = λ, a = (q²/20) log λ, t = ½q³ log λ | n ≤ q^(1/4), so c_d^n ≤ e^a; the disc lies in \|y−y₀\| < r_y |
| 5 | DZ, Step 4 | ρ = r_y/2, K = λ^(c₀), a = q log λ, t = ½q³ log λ | (d+1)^(2n) ≤ λ for λ ≥ λ_D(q_max) |
| 8 | 9Z, AZ, DZ | second coordinate real | \|Im x\| is 0, ≤ λ^(−3c₀), ≤ λ^(−3c₀), so ≤ ρ₁/2 |
| 13 | 9Z, DZ Step 5 | real centre, real y, complex x | deg ≤ d, norm 1 at the centre, δ = Cδ₁ resp. 5/λ, both ≤ 1 |
| 1Z | 11Z(a), 11Z(c), CZ Step 5 | scales D, D₂, b' | regions are granular with mesh ≥ 2·scale, (3.2); complex potentials are allowed |
| 2Z | 10Z(c) | D = 1, ℓ = g_b, h = 2b^β, γ' = 1 − 2c₀ | 8 ≤ λ^(c₀), Lemma L' |
| 2Z | 11Z(b) | D, ℓ = g_N, h = 2N^β, γ' = γ_D − D^(−3/4) | (6.1), (3.3), Lemma L' |
| 3Z | 10Z, 11Z, CZ Step 5 | g = 1, resp. g ≤ λ^D | ‖G_{Λ'∖V}‖ bounded by 10Z(a), 11Z(a) |
| 7Z | 11Z, CZ Step 2, EZ | scales D, D₁, D | distance ≤ λ^(−5·scale), resp. \|ṽ−v\| ≤ λ^(−10D) |
| KZ | 9Z, EZ | see 3.3 and 3.9 | (K1), (K2), δ ≤ (δ₁/N)^(C₃), deg P ≤ (log N)^60 |

### 3.3 Lemma 9Z

* δ = 3M(3C_Rδ₀)^(1/M) = C N^(−C₃(A₂+1)−1) ≤ (δ₁/N)^(C₃) for large N.
* (K1): the X' in [X, X+δ] with |v(X',s) − e| ≤ 3δ₀ lie in at most M intervals of total length ≤ 2M(3C_Rδ₀)^(1/M) < δ. At any other X' we have |p − e| > 2δ₀, so P(s,X) ≤ 0 < P(s,X'). This gives a zero in [X, X+δ] and P(s,·) ≠ 0.
* (K2): ℓ = η₁t₀/C₄ ≤ t₀/8 fits into I''. Lemma 13 gives ℓ ≤ C₁(Cδ₁)^(1/r₁) = C N^(−A−1), but ℓ = c N^(−A).
* deg P ≤ C log N ≤ (log N)^60. The Fourier and Taylor truncation is correct.

### 3.4 Lemma 10Z

* λ^(−c₀) ≤ b^(−C_*) because b ≤ λ^(a₀), so |V₀| ≤ b^(ε'/2).
* (a) ‖G_{Λ'∖V}‖ ≤ 4λ^(−1+c₀). (b) ‖K‖ ≤ 4 + 64λ^(−1+c₀) ≤ 5. This holds for every region and every position of the resonant sites.
* (c) ϑ ≤ 4b^(−2ε'), 𝒮 + D + 2h ≤ C b^(1−3ε'), so for |m−n| ≥ b/10 the rate is ≥ 7/8 − C b^(−2ε') > γ_b. The assumption on all regions of R_b is applied to the envelopes U_i, which belong to R_b by Lemma L'. The change from the Hilbert–Schmidt to the operator norm costs a factor b.

### 3.5 Proposition AZ

* C(N): a bad box contains a resonant site in [0,2N]². There are ≤ (2N)^(ε'/2) of them, each in D² boxes, and D²(2N)^(ε'/2) ≤ N^(ε').
* LDT(N): the total area of the excluded discs is ≤ π M N^(ε'/2) C_R^(2/M) λ^(−8c₀) < π λ^(−6c₀), so x₁ exists. At x₁ |v(T^k) − e| ≥ λ^(−4Mc₀) = λ^(−1/4), hence |φ_{Λ'}(x₁,y)| ≥ 1 for all Λ' with V ≠ ∅.
* Lemma 5 gives ≤ (16/c₀)N^(ε'/2) discs of radius λ^(−x), x = (c₀/32)N^(β−ε'/2) − c₀/4 ≥ (c₀/64)N^(β−ε'/2).
* Union over ≤ 2^(N^(8ε')) regions: 8ε' ≤ 1/15 < σ = 1 − 9ε' < β − ε'/2 = 1 − 6.5ε'.

### 3.6 Lemmas 11Z, 12Z, Proposition BZ

* |𝒥| ≤ 4N^(ε'), at most 16N^(ε') small cells, |V| ≤ 256N^(ε')D². (6.1) is correct: if m ∉ V, then every D-box that contains m was good at z₀, so it is (D,2)-good at z.
* (a) Λ'∖V is a union of small cells, hence 2D-granular. ‖G_{Λ'∖V}‖ ≤ 4N²λ^(D^β) ≤ λ^D, since N ≤ λ^(D/40) and D^β ≤ D/4.
* (b) ϑ ≤ 4N^(−2ε'), 𝒮 + D + 2h ≤ C N^(1−3ε'). The loss in the rate, D^(−3/4) + C N^(−2ε'), is at most half of γ_D − γ_N = ¼(D^(−1/2) − N^(−1/2)), because D^(1/4) ≥ 16. So (G2) follows with s = ¼. For the last claim D|V| ≤ 256N^(ε')D³ ≪ N^β.
* (c) Lemma 1Z at the scale D₂ ≤ √N ≤ g_N/2, then Lemma 3Z(c).
* 12Z: D(D₁) ≤ D − 1, D₁^σ ≥ 10D, at most 4N² boxes, 4N²λ^(−10D) ≤ λ^(−9D).
* BZ: H = 512N^(ε')D²D₁ ≤ N^(2ε')/40. At most 4H discs of radius λ^(−x), x ≥ N^(β−2ε') = N^(σ+ε'). Union over 2^(N^(8ε')) regions as in AZ.

### 3.7 Proposition CZ (b = b(q), D = D(b), D₁ = D₁(b), q' = 6D₁)

* Step 1: |R_b| ≤ 2^(2q^(2/5)), so one region Λ' carries |ℰ₁| ≥ λ^(−3q/2).
* Step 2: r_x ∈ [ρ'/(8λ), ρ'/(4λ)] is chosen for y₀ only. The bound |φ| ≥ λ^(−D₁|V|) for |x−x₀| = r_x and complex |y−y₀| ≤ r_y = λ^(−5D₁) follows from Lemma 7Z and 11Z(c). So the number n of zeros is constant in y, and Jensen's formula gives n ≤ 2D₁|V| ≤ q^(1/4).
* Step 3: |x − ζ_i(y)| ≤ λ^(−b^β/(4n)) ≤ λ^(−q⁴), as b^β ≥ q^5.7. The case n = 0 is excluded by D₁|V| < b^β/2.
* Step 4: ≤ q²/5 discs of radius λ^(−5q/2+1/2), total length < λ^(−3q/2). A second derivation is in Section 5.
* Step 5: for a given y the same x = ζ_i(y) satisfies |Q(y,x)| ≤ λ^(−q²/(20n)) ≤ λ^(−q^(3/2)) and E ∈ spec H_{Λ'}(x,y). Lemma 1Z (contrapositive) then gives a (b',2)-bad box, which is also (b',¼)-bad. There are at most 4b² boxes.
* Step 6: |ℰ'| ≥ r_y/(8λb²) ≥ λ^(−6D₁) = λ^(−q'), since b ≤ λ^(D/40). ‖Q'‖ = 1 at T^w z₀ and deg Q' ≤ d hold exactly, because T^w is a translation. λ^(−q^(3/2)) ≤ λ^(−q'³), as q' is polylogarithmic in q.

### 3.8 Proposition DZ

* Step 2: on |x−x₀| = r_x, |y−y₀| ≤ r_y = λ^(−5Mc₀) we have λ|v(T^k(x,y)) − e| ≥ λ^(3/4) for all k ∈ V, while ‖K‖ ≤ 5. The homotopy θ ∈ [0,1] is admissible, |φ| ≥ 1, and (8.2) counts zeros with multiplicity: n ≤ M|V| ≤ q^(1/4).
* Step 4: ≤ 4q/c₀ discs of radius ≤ λ^(−(q²/8−1/2)c₀). With q_D ≥ C/c₀ the exponent is ≥ 3q, which contradicts |ℰ₁| ≥ λ^(−q−1).
* Step 5: φ = 0 forces λ|v(T^k) − e| ≤ 5 for some k ∈ V. |I_{0,k}| ≥ λ^(−8Mc₀) = λ^(−0.4/r₁), and Lemma 13 gives ≤ C₁(5/λ)^(1/r₁). This is a contradiction for large λ. The union over k ∈ V costs a factor b²; this is one reason why λ_D depends on q_max, and the text says so.

### 3.9 Proposition EZ

* (9.1): N ≤ λ^q; D^σ ≥ q^5.5, so δ = λ^(−D^σ/2) ≤ λ^(−C₃(2q³+q)) ≤ (δ₁/N)^(C₃).
* deg P ≤ (1 + D⁴)·C D⁴ log λ ≤ C D⁸ log λ ≤ C(log N)^49 ≤ (log N)^60.
* (9.2) holds in both directions by Lemma 7Z (from ṽ to v with ½ → 1, from v to ṽ with ¼ → ½). The case det 𝖬 = 0 is treated correctly.
* (9.3) holds for every real s. It gives P(s,·) ≠ 0 in (K1), which is needed (Remark 2 in 4.6).
* (K2): ℓ₁ = N^(−2A−2)λ^(−q^(1/3)) satisfies λ^(−q) ≤ ℓ₁ ≤ λ^(−q^(1/3)), ℓ₁ ≤ t₀ and ℓ₁C₄/t₀ ≤ λ^(−q^(1/3)). |Q| ≤ Cλ^(−2q³) ≤ λ^(−q³). So a violation of (K2) is a q-datum.
* Union over 2^(D^(8ε')) ≤ 2^(C(log N)^(2/5)) ≤ N^(ε'/2) regions.

### 3.10 Section 10

* FZ: for q ≥ q_\* we have N₀ ≤ D₁(b(q)) < q ≤ b(q) ≤ D(N) < N along the chain q_{i+1} = Φ(q_i), so the induction hypothesis applies. The chain is strictly decreasing and ends in [q_D, q_\*], where DZ with q_max = q_\* applies. λ₀^(a') ≥ N₀, so AZ starts the induction. There is no circle.
* Theorem 2Z: (10.1) is right, 2λ^(5D(N)+2−N^σ) ≤ λ^(−N^σ/2) and σ = 1 − 9ε' ≥ 1 − ¾ε > 1 − ε.
* Equidistribution for every z: for (a,b) ≠ 0 one of the two geometric sums is bounded. Existence of the IDS: the boundary error for a polynomial f is O_f(1/L), uniformly in z.
* 17Z: |m−q| ≥ N/2 − 1; each q' occurs for at most 4N values of m; #{m : Q_m ⊄ [0,L)²} ≤ 2(N−1)L. The bad set is closed (upper bound for its frequency), J_N is open (lower semicontinuity). Both are used in the right direction.
* Theorem 1Z: N maximal with 2h ≤ λ^(−4N) gives N + 1 > log(1/(2h))/(4 log λ). The interval between E and E', with its end points, lies in J_N.
* Corollary Z: (1) from [R2, Prop. 1(i)]; (2) from [R2, Prop. 1(iii) and (i)] and Theorem 1Z with 𝒦 = {|e| ≤ e₀, min|e−e_i| ≥ ϱ}.

## 4. Answers to the points of special care

**(a) First scales and the number N² of sites.** N² enters only through polynomial factors: ‖G‖ ≤ |Λ|·max|G(m,n)|, the Hilbert–Schmidt against the operator norm (a factor N), the factor 4|U_i| in Lemma 2Z, and the number ≤ 4N² of box positions. All of them are absorbed by N ≤ λ^(D/40) or by powers λ^(cN^β). The Schur complement has size |V| ≤ 256N^(ε')D², not N². So no exponent changes for this reason. The parameters β = 1 − 6ε', σ = 1 − 9ε' differ from [R2] (1 − 4ε', 1 − 7ε') because of the mesh g_N = N^(1−4ε') and the 2^(N^(8ε')) regions. The final exponent 1 − ε is the same.

The Schur complement bears 𝖪 ≤ C N^(ε') resonant cells for three reasons:
* the envelopes have total diameter ≤ 36𝖪g_N = O(N^(1−3ε')), which is ≪ N;
* each crossing costs λ^(2N^β), and between two crossings the free steps have total length > g_N − D, so the rate loses O(N^(−2ε'));
* 𝖪D³ ≪ N^β and H = O(N^(2ε')), so the exponent in BZ is β − 2ε' > σ.

**(b) The polynomial, the regions, the steps, the base lemma.**
* In CZ and DZ the region Λ' is fixed by one pigeonhole over R_b, at the cost of a factor 2^(−2q^(2/5)) in the measure of ℰ. φ depends on Λ'. The polynomial Q does not: it is given with the datum and only translated. After Step 5 the region is forgotten.
* Degree ≤ d and norm 1 are preserved exactly, so nothing accumulates along the chain. The number of steps is O(log* N), because Φ(q) is polylogarithmic in q.
* Base lemma: only ‖K‖ ≤ 5 is used. So interior, edge and corner sites, one or several resonant sites, and neighbouring resonant sites need no distinction. At critical levels of v the zeros of v(·,y) − e are counted with multiplicity (≤ M, Lemma 8), and Lemma 13 is uniform in e ∈ 𝒦.

**(c) KZ for each region separately.** Correct. The exceptional sets in Section 9 come from LDT(D) at one scale, whose bad set already contains the bad sets of all regions of R_D. So |bad| < δ = λ^(−D^σ/2) holds for each region without a union. The union over regions is taken for the counts only: 2^(D^(8ε')) N^(ε'/2) ≤ N^(ε'). In LDT(N) itself the union over 2^(N^(8ε')) regions is absorbed because 8ε' < σ.

**(d) From N^ε bad boxes to LDT, and the IDS.** LDT(N) is proved for every real y, every real centre x₀ and every e ∈ 𝒦, uniformly. The boundary terms are 2NL/L² → 0 for fixed N. The limit exists for every z. E' is arbitrary, because J_N is centred at E ∈ λ𝒦 and contains E'. Energies outside the spectrum need no special treatment for E ∈ λ𝒦, and for |E| > λe₀ the interval between E and E' contains no spectrum (λ₀ ≥ 5 is used and stated).

**(e) Corollary Z (2).** Yes. The set {e₁,…,e_J} consists of the levels e for which {v = e} contains a segment. It depends on v only and is finite by [R2, Prop. 1(iii)].

**(f) Section 11.**
* *Is the result new?* As far as I can check, yes, for non-separable v. For separable v see F2. I found no paper with an exponent larger than 1/16 for this model (Section 8). Schlag (2001) and Bourgain (2007) are not openly available. According to the sources I read they give an unspecified exponent.
* *Is it said that the hypothesis is stronger than Liu's for general analytic v?* Clearly in 11.3, not in 0.3 (F3).
* *Is the credit fair?* Yes, with the additions F4, F6, F7.
* *Is a sentence stronger than what is proved?* Only the two sentences in F2 and F5.

## 5. Second derivation of the critical step

I regard the extension step as the most critical one (Step 4 of CZ and of DZ): |R| is tiny on a set ℰ₁ of measure λ^(−O(q)) inside a very short interval, and one concludes that |R| is small on a disc of radius r_y/(4λ), resp. ¼r_yλ^(−c₀). The note uses Lemma 5 (Cartan type). Here is a proof with the two-constants theorem, which does not use Lemma 5.

*Setting.* G = {|y−y₀| < r}, r = r_y. R is holomorphic in G with log|R| ≤ M₀. ℰ₁ is compact and real, and log|R| ≤ −L on ℰ₁. Let

g(y,t) = log |(r² − (y−y₀)·conj(t−y₀)) / (r(y−t))|

be the Green's function of G, μ the equilibrium measure of ℰ₁, and p(y) = ∫ g(y,t) dμ(t).

* p is harmonic and ≥ 0 in G∖ℰ₁, and p → 0 at ∂G.
* By Frostman's theorem and |r² − …| ≤ 2r²: p ≤ W := log(2r/cap ℰ₁) ≤ log(8r/|ℰ₁|), since cap ℰ₁ ≥ |ℰ₁|/4 for real compact sets.
* F = log|R| − M₀ + (L + M₀)p/W is subharmonic in G∖ℰ₁, with lim sup ≤ 0 at ∂G and at ℰ₁. So F ≤ 0, that is

log|R(y)| ≤ M₀ − L·p(y)/W for y ∈ G∖ℰ₁. (On ℰ₁ itself there is nothing to prove.)

*Section 7.* M₀ = n log c_d, L = ½q³ log λ, |ℰ₁| ≥ λ^(−3q/2). Hence W ≤ log(8λ^(−5D₁)λ^(3q/2)) ≤ (3q/2) log λ. For |y₁−y₀| ≤ r/(4λ) and t ∈ ℰ₁ (so |t−y₀| ≤ r/(4λ) by (7.1)) we have g(y₁,t) ≥ log(2λ(1 − 1/(16λ²))) ≥ log λ. So p(y₁)/W ≥ 2/(3q) and

log|R(y₁)| ≤ q^(1/4) log c_d − (q²/3) log λ ≤ −(q²/20) log λ for large q.

*Section 8.* M₀ = log λ, L = ½q³ log λ, |ℰ₁| ≥ λ^(−q−1). Hence W ≤ (q+1) log λ. For |y₁−y₀| ≤ ¼rλ^(−c₀) we have g(y₁,t) ≥ c₀ log λ, so

log|R(y₁)| ≤ log λ − (c₀q³/(2(q+1))) log λ ≤ −q log λ as soon as c₀q³ ≥ 2(q+1)², e.g. for q ≥ 8/c₀.

Both claims of the note are confirmed.

## 6. Attempts to break the statements

These computations are evidence, not proof. The scripts are in `checks/part-3-audit-b`. No violation was found.

| Test | What was tried | Result |
|---|---|---|
| `exponents.py`, `exponents4.py` | all inequalities between exponents in Sections 4 to 10, exact rational arithmetic, ε' = 1/120 and smaller values (to about 10^(−8) for Sections 5 to 10, to 1/5000 for Section 4) | all true |
| `test_regions.py` | Lemma L (3000 random positions, D = 32 to 90), Lemma L' (5000 random unions of cells), small cells | no failure; \|∂Q\| = 4D is attained |
| `test_schur.py` | Lemma 3Z, 3980 random cases, 90 exact identities for (a) | no failure; (c) is attained |
| `test_walk.py` | Lemma 2Z with D = 1, λ = 10^20, 10^60, 10^150, non-convex regions, corners and edges, ball arithmetic, 1.2·10^6 pairs (m,n) | no failure; smallest margin about 4 powers of λ |
| `test_base.py` | Section 8, Steps 2 and 5, λ = 10^60: 114 configurations (arguments `1 24`, `2 45`, `3 45`), 58 with three exactly resonant sites, 23 with neighbouring ones, 33 at critical levels; boxes and L-shapes | (8.2) correct in all cases; ‖K‖ ≤ 2; at each of the 144 computed zeros of φ, λ\|v(T^k) − e\| ≤ 1 (up to O(1/λ)) for some k ∈ V |
| `test_17z.py` | combinatorics of Lemma 17Z for 132 pairs (N,L); 11.1 item 1 for even and odd D | no violation; parity effect of F5 |
| `test_visits.py` | Lemma 9Z: maximum over all levels e of the number of visits with tolerance N^(−4) (2·10^(−12) for N = 1000), special and random starting points z, N ≤ 1000, four potentials with (H), five pairs (ω₁,ω₂) including ω₁ = ω₂ and ω₂ = 1 − ω₁ | at most 8 visits, no growth in N |
| `test_visits.py` | the same for v = cos 2πx + cos 2πy + ½cos 2π(x+y), which is constant on x + y = ½ | N + 1 visits for ω₂ = ω₁ and for ω₂ = 1 − ω₁: a hypothesis on v is needed |
| `test_extra.py` | separable potentials: eigenvalues of boxes are sums; the threshold N = 115 of F1 (interval arithmetic) | confirmed |

I also looked for structural counterexamples:
* *Curves of high degree.* Remark 3 in 4.6 shows N^(1/k) visits to an algebraic curve of degree k. This does not contradict 9Z, because such levels are excluded by (H), and N₁ depends on v and 𝒦.
* *ω₁ = ω₂ with v(x,y) = v(y,x).* The symmetry only doubles the number of visits.
* *Liouville-type effects.* Excluded by (T) for each ω_i. No joint condition is used anywhere in Sections 5 to 10, and none is missing.

## 7. Outside my part

To make the verdict unconditional I also read Sections 0 to 4 line by line: Lemmas L, L', 1Z to 4Z, 7Z, 14b, 15Z, Proposition KZ with Claims 1 to 3 and the final count N^(4κ). I also read the proofs in [R2] of Lemmas 5, 8, 13, 14 and of Proposition 1. I found no error. This does not replace the report of the other referee.

## 8. Literature read for Section 11

* W. Liu, Anal. PDE 15 (2022), no. 8, 2061–2108 (published version) and arXiv:2007.00578v1 (1 July 2020): p. 2063, Section 2, Theorems 3.16, 3.27, 3.28, Corollary 3.29, Remarks 3.30 and 9.2, Lemma 8.10. The quotations in the note are correct, including the numbers of the arXiv version.
* J. Bourgain, I. Kachkovskiy, arXiv:1811.09692v2 (24 December 2018): Theorem 2.2, Remark 2.4(2), Theorem 5.1 with proof.
* J. Bourgain, M. Goldstein, W. Schlag, Acta Math. 188 (2002): Lemmas 3.1 and 3.3, (4.2), Proposition 4.6, Theorem 6.2. Quoted correctly; no statement on the IDS.
* L. Ge, J. You, X. Zhao, arXiv:2009.08004v1 (17 September 2020); H. Cao, Y. Shi, Z. Zhang, arXiv:2603.07180v2 (13 April 2026): the introductions say about Schlag (2001) and Bourgain (2007) what the note says.
* S. Jitomirskaya, W. Liu, Y. Shi, arXiv:1908.03805v1 (10 August 2019; GAFA 30 (2020), 457–481): introduction, Theorems 1.1 and 4.1.
* R. Han, W. Schlag, arXiv:2511.07607v2 (17 November 2025): introduction, Theorem 1.1. P. Duarte, S. Klein, arXiv:1211.4002v3 (5 July 2013): Theorem 2.3.
* Looked at for a larger exponent for this model, without finding one: H. Cao, Y. Shi, Z. Zhang, arXiv:2209.03808v2 (5 October 2022) and arXiv:2303.01071v2 (10 September 2023); Y. Shi, L. Wen, arXiv:2408.01913v2 (5 November 2025); W. Liu, M. Powell, X. Wang, arXiv:2411.00176v1 (31 October 2024); B. Helffer, Q. Liu, Y. Qu, Q. Zhou, arXiv:2506.03577v1 (4 June 2025); W. Liu, M. Powell, Y. M. Tang, X. Wang, R. Zhang, J. Zhou, arXiv:2507.19783v1 (26 July 2025); Y. Shi, https://hexagonmath.org/abs/2612.05306 (v3, 21 December 2026). Searches on 30 December 2026 in the arXiv listings (20 queries, 492 titles, abstracts where relevant) and in Hexagon (8 queries) gave no other paper with an explicit exponent for this model.
* *Not openly available:* W. Schlag, Comm. Math. Phys. 223 (2001), 47–65 (abstract and database reviews only); J. Bourgain, GAFA 17 (2007), 682–706. The note says the same about its own access. Goldstein and Schlag (2001) is quoted here through the introduction of Han and Schlag. A person with library access should look at the first two papers once before a claim of novelty is published.

## 9. Limits of this audit

* The check was made by reading and re-deriving. There is no formal verification.
* The numerical tests concern single steps at small scales. The scales N ≥ N₀ of the proof are out of reach.
* The script `visits3.py` mentioned in 11.4 was not among the files that I received (it is now in `checks/part-3`). I did not reproduce its numbers (41925 cases). My own test of Lemma 9Z is consistent with them.
