# bb-singular: KILLER report (hostile audit of NOTE T1–T4 and STATUS §4–§5)

Killer, first pass, 2026-12-05 13:00 PT.

- **Read:** PROTOCOL.md, prompts/ROLES.md, NOTE.md (locked), STATUS.md (all of it, including §4, §5 and Appendix A), code/bb_certify_standalone.py, code/r3certify.py and its output.
- **Not read:** any CONSTRUCTOR*, ALT* or NUMERICS* file.
- **Sources consulted (read-only; local copies under /agent/work/):**
  - Bourgain–Brezis, JEMS 9 (2007), §5, Theorem 25 to Open Problem 4 (zbC/r88.txt).
  - Van Schaftingen, JEMS 15 (2013), §6.2–6.3 (bbsing/vs_jems_published.txt).
  - de Seguins Pazzis, Trans. AMS 365 (2013), arXiv:1102.2493, Theorems 1 and 7 (killer_bb/dsp.txt).
  - Adem 1971, §6 table (bbsing/adem1971.txt).
  - Cassese, arXiv:2512.02784: Proposition 3.3, Theorem 3.5, Table 2.
  - Davis's table of immersions of real projective spaces (bbsing/davis_immtable.txt).
  - Shapiro's 1999 lecture notes (bbsing/shapiro_talca1999.txt).
  - Domínguez–Lam, arXiv:1811.03200.
  - Yiu's [10,10,16] signed intercalate matrix as printed in arXiv:2606.10391 §4.
  - Read-only web lookups, used for attributions only.
- **Code:** code/killer/kv1–kv9 (each `.py` has a matching `.out`). All arithmetic is exact (rationals and sympy) unless marked NUMERICAL. Total runtime is about 10 minutes, mostly kv5 and kv8.

## 0. Verdict list

**Nothing is BROKEN.**

| Claim | Verdict |
|---|---|
| Reformulation r(n) = min{dim V : (N) and (S)}; fewer matrices than dim V, or dependent systems | SURVIVES |
| T1 (i): Bertini, det\|_V irreducible and reduced for general V | SURVIVES |
| T1: passing from complex-generic to real-generic (U ⊄ bad set) | SURVIVES |
| T1 (ii): transversality | SURVIVES |
| T1 (iii): Schur complement and the rank-(n−1) point | SURVIVES. Transversality is genuinely needed (§1.4) |
| T1 (iv): hyperplane step and linear factor | SURVIVES |
| D1, D3, D4, D5 (sandwich, both parities) | SURVIVES |
| **T1 overall:** r(n) = max(n#n, n+1) | SURVIVES as a correct sketch; the write-up points in §6 are needed |
| n = 6: an 8-dim (N)-space spanned by singular elements | SURVIVES (three independent exact constructions). The statement "every 8-dim (N)-space is non-generated" is FALSE, but no project file claims it |
| (b) n#n values in STATUS §4 and their consequences | SURVIVES, with minor attribution fixes |
| n∘n = 2^⌈log₂ n⌉; n#n = n iff n ∈ {1,2,4,8} | SURVIVES |
| T2 / R1: l*(n,m) ≥ n#m ≥ n∘m, hence l*(4,6) = 8 | SURVIVES. l* is first-order, as in NOTE §2 and Van Schaftingen §6.3. Caveat: Van Schaftingen's defining sentence omits "first-order", and for higher-order operators l*(4,6) = 7 (§3) |
| T2 / R2: l*(n,m) = n#m for m < n | SURVIVES |
| T2 / R3: general formula l*(n,m) = max(n#m, m+1) | SURVIVES at sketch level (ingredients checked, not written in full) |
| T3: O1, O2 (with sharpness and the boundary case), O3, O6 | SURVIVES |
| T4: certificate script, r(2..9) = 3,4,5,8,8,8,9,16 and l*(3,4) = 5 | SURVIVES. Rerun gives "ALL VALID"; independent exact recheck gives "ALL OK" |
| New (not claimed in the files) | **r(10) = 16** by an exact certificate (kv5). Also r(5) ≤ 8 and r(6) ≤ 8 without any perturbation (kv2) |

## 1. T1: r(n) = max(n#n, n+1)

### 1.0 Reformulation — SURVIVES

- For a family L, (5.29) depends only on V = span L. Indeed ηᵀLξ = ⟨ηξᵀ, L⟩ under the trace pairing. So (5.29) fails at (ξ, η) iff ηξᵀ ∈ V^⊥, and (N) holds iff V^⊥ contains no rank-one matrix.
- **Fewer matrices than dim V is impossible.** A family spans V, so it has at least dim V members.
- **Dependent systems are never needed.** Any system (5.29)+(5.30) can be pruned to a basis of its span consisting of members of the system. The pruned family is still singular and still satisfies (5.29). So minimal systems are bases, and r(n) = min{dim V : (N), (S)} exactly.
- **D2, r(n) = l*(n,n), survives.** For the first-order operator with symbol u ↦ (uᵀL^(s)ξ)_s:
  - ellipticity is equivalent to (5.29);
  - c ⊥ A(ξ)[V] is equivalent to L_cξ = 0;
  - so cancellation is equivalent to span{c : L_c singular} = ℝˡ.
  - This forces the singular elements to span V. If the L^(s) are dependent, then l > dim V, so dependence never helps the minimum (Van Schaftingen, Proposition 6.2).

### 1.1 Step (i): Bertini — SURVIVES

**Argument checked.**
- det is irreducible, so {det = 0} ⊂ P^{n²−1} is an irreducible hypersurface.
- **Reduced and irreducible, d = 3.** The singular locus {rank ≤ n−2} has codimension 4. A general plane P² misses it and meets the smooth part transversally (Bertini smoothness, characteristic 0). The section is therefore a smooth plane curve of degree n, which is irreducible and reduced: two components would meet, by Bézout, at singular points.
- **d > 3.** If det|_V = g·h or det|_V = g²h, then det|_W is reducible for every 3-dim W ⊂ V. For general V, a general 3-dim W ⊂ V is a general 3-plane of M_n, because the incidence {W ⊂ V} → Gr(3, n²) is surjective with irreducible fibres. This contradicts the d = 3 case.
- **The bad set is Zariski-closed and defined over ℚ.** Reducible forms and forms divisible by a square are images of proper multiplication maps.
- The route through irreducibility of general sections of dimension d−2 ≥ 1 is also correct: Jouanolou, *Théorèmes de Bertini et applications*, Theorem 6.3(4). That route gives irreducibility only; reducedness still needs the plane-section argument above.

**Symbolic tests** (kv3, kv8). Smoothness was tested by a Gröbner basis of the partial derivatives; a smooth plane section implies det|_V is absolutely irreducible and reduced.

| Test | Result |
|---|---|
| Random rational V, (n,d) = (2,3) | 20/20 irreducible and reduced |
| Random rational V, (n,d) = (2,4) | 3/3 |
| Random rational V, (n,d) = (3,3) | 20/20 |
| Random rational V, (n,d) = (3,4) | 20/20 |
| Special: ℝI ⊕ Skew₃ | det = t(t² + a² + b² + c²): real linear factor; (N) holds; not generated |
| Special: quaternion hyperplane restriction U = ⟨1,i,j⟩, W = ⟨i,j,k⟩ | det\|_V = t₃·\|t\|²: linear factor |
| Special: generic V through a rank-one matrix | Surface singular at that matrix, but irreducible (smooth plane section), 5/5 |
| Special: n = 2, d = 3, (N)-spaces | det\|_V nondegenerate in 175/175 |
| Script's perturbed n = 3 space | Smooth cubic surface; irreducible over ℚ |
| Script's perturbed n = 5, 6, 7 spaces | Smooth plane section, so absolutely irreducible and reduced (kv8) |

The n = 2 result has a one-line proof. V^⊥ = ℝM with M invertible. If X ∈ V were in the radical of det|_V, then adj(X)ᵀ ∝ M, so X = λ·adj(Mᵀ). But then ⟨M, X⟩ = 2λ det M ≠ 0, contradicting X ∈ V.

**Contrast: structured spaces are Bertini-bad** (kv7, exact factorization over ℚ). For octonion restrictions to coordinate subspaces:

| Space | det\|_V |
|---|---|
| n = 7, hyperplanes | c₇·(\|c\|²)³ |
| n = 6, U = W = ⟨e₀..e₅⟩ (not generated) | −(c₀² + c₂²)·(\|c\|²)² |
| n = 6, U = ⟨e₀..e₅⟩, W = ⟨e₀,e₁,e₃,e₄,e₅,e₆⟩ (generated) | −(c₀c₇ − c₂c₆)·(\|c\|²)² |
| n = 5, I = (0..4), J = (0,1,2,3,5) (generated) | −(cubic)·\|c\|² |

The pattern is ±(form of degree 8−n)·(|c|²)^{n−4}. These spaces are reducible and non-reduced, so they lie in the bad set of (i). This is no problem for T1, which needs only one good V ∈ U. The script's perturbed spaces are good V (table above).

### 1.2 Complex-generic to real-generic — SURVIVES

- Let Z be the bad set. It is conjugation-invariant and defined over ℚ.
- Z(ℝ) lies in the zero set of a nonzero real polynomial in affine charts (use F·F̄ if needed), so it is closed and nowhere dense in Gr(d, n²)(ℝ).
- U is open (compactness, via min over unit ξ, η of |P_V(ηξᵀ)|) and nonempty. An optimal map has independent components, else its span would be a smaller (N)-space; for g(n) = n, add one matrix.
- Hence U ⊄ Z(ℝ), and U \ Z(ℝ) is open and dense in U. Explicit members of U \ Z(ℝ): the script's n = 3, 5, 6, 7 spaces (§1.1).

### 1.3 Step (ii): transversality — SURVIVES

- F(g, x) = g·x on GL(n²) × (V₀ \ 0) is a submersion in g alone, since A ↦ Ax is onto for x ≠ 0. Parametric transversality applies to the finitely many strata Σ_k.
- "For a.e. g" passes to "for a.e. V" because g ↦ gV₀ is a submersion onto the Grassmannian.
- The codimension of Σ_k is k² (checked). Transversality therefore gives dim(V ∩ {rank ≤ n−2}) ≤ d − 4.

### 1.4 Step (iii): Schur complement — SURVIVES; transversality is genuinely needed

**Argument checked.**
- d > n, so the map V → ℝⁿ, X ↦ Xe₁, has a nonzero kernel element X.
- Near X (rank n−k), normalise to block form with A invertible and set φ(Y) = D − CA⁻¹B ∈ ℝ^{k×k}.
  - rank Y = (n−k) + rank φ(Y).
  - Σ_k = φ⁻¹(0) locally, with T_XΣ_k = ker dφ_X.
  - Transversality is equivalent to dφ_X(V) = ℝ^{k×k}. Then φ|_V is open at X, so V contains Y near X with rank φ(Y) = k−1, i.e. rank Y = n−1.
- D3: adj(Y) = c·v·wᵀ with c ≠ 0, so d(det)_Y(B) = c·wᵀBv. By (N) this is nonzero for some B ∈ V, so {det|_V = 0} is a smooth (d−1)-dimensional piece S near Y.

**Could all singular elements have rank ≤ n−2? Yes, for non-generic V.** So step (ii) cannot be dropped.

Example: n = 6, U = W = ⟨e₀..e₅⟩ (octonion restriction, an 8-dim (N)-space).
- The real zero set of det|_V = −(c₀² + c₂²)|c|⁴ is the 6-dim subspace {c₀ = c₂ = 0}. The gradient of det|_V vanishes identically there.
- So no singular element has rank 5: by D3 and (N), a rank-5 element would be a regular point.
- All 40 sampled singular elements have rank 4 (kv3).
- This V is not transverse to Σ₂: dim(V ∩ Σ_{≥2}) = 6 > 8 − 4.

It does not contradict T1, which picks V generic.

### 1.5 Step (iv): hyperplane and linear factor — SURVIVES

- S is a (d−1)-dimensional submanifold contained in a (d−1)-dimensional hyperplane H, so S is open in H (invariance of domain).
- A polynomial vanishing on an open subset of H vanishes on H, so ℓ_H divides det|_V. Since deg det|_V = n ≥ 2, this makes det|_V reducible, contradicting (i). (Irreducibility in (i) presupposes det|_V ≢ 0.)
- **Odd n.** The STATUS remark that only (i) is needed is correct: O3 applies because det|_V ≢ 0 gives V ∩ GL_n ≠ ∅.
- **Cleaner variant.** O5 shows that (iv) needs only "a rank-(n−1) element exists" plus "det|_V has no real linear factor".

### 1.6 D1, D3, D4, D5 — SURVIVES

- D1 is the definition.
- D3 is checked in §1.4.
- **D4.** If A ∈ V \ 0 has Av = 0 with v ≠ 0, then dim{Bv : B ∈ V} ≤ n − 1, which gives w ≠ 0 violating (N). Hence r(n) ≥ n + 1.
- **D5, even n.** The top coefficient of t ↦ det(A + tM) is c·wᵀAv. It is not identically zero on V by D3.
- **D5, odd n.** M has rank n−2. The top coefficient is the determinant of the 2×2 compression of A. The compressed 2×2 space inherits (N). A subspace of M₂ made of singular matrices has a common kernel or cokernel, which would violate (N). So the compressed space contains an invertible matrix, and the coefficient is not identically zero.
- In both cases t ↦ det(A + tM) has odd degree for generic A ∈ V, so it has a real root, and V ⊕ ℝM is spanned by singular elements. STATUS D5 adds a rank-(n−2) matrix for odd n, not an invertible one, which matches the NOTE audit point.

### 1.7 The n = 6 question — SURVIVES (generated 8-dim (N)-spaces exist); the "every one fails" reading is FALSE

**Three independent exact certificates of r(6) ≤ 8:**
1. The script's perturbed system: rechecked exactly in kv1.
2. **With no perturbation:** octonion multiplication restricted to U = ⟨e₀..e₅⟩, W = ⟨e₀,e₁,e₃,e₄,e₅,e₆⟩. This uses my own Fano-plane octonion table (composition identity checked) and gives 12 exactly singular L_c with explicit kernel vectors, of coefficient rank 8 (kv2).
3. Random rational 6-dim U, W: coefficient rank 8 (kv2).

**Non-generated 8-dim (N)-spaces also exist.** Example: U = W = ⟨e₀..e₅⟩. Its exact singular span is 6, structurally and over 60 random ξ, and det|_V = −(c₀² + c₂²)|c|⁴. By O1 it is ℝA₀ ⊕ H with A₀ = L_{e₀} = diag(1,−1,…,−1) and H = {c₀ = 0}.

**So both kinds occur at the critical dimension.** ℝI ⊕ Skew₆ itself has dimension 16, not 8; it is the extremal non-generated space of O2.

**Exact criterion for coordinate restrictions** (convention-free; proof checked; matches the exhaustive scan in kv2). Write e_ae_b = ±e_{a∗b}, where ∗ is the index group ≅ (ℤ/2)³. By alternativity, L_c is singular iff c ∈ U·W^⊥, and span(U·W^⊥) is spanned by the basis products e_ue_j.

| n | U^⊥, W^⊥ | Generated iff | Exhaustive scan (kv2) |
|---|---|---|---|
| 6 | ⟨e_a, e_b⟩, ⟨e_j, e_k⟩ | a∗b ≠ j∗k | 112 of 784 pairs fail, each with span 6 |
| 5 | I^c, J^c | J^c is not a translate x∗I^c | 448 of 3136 fail, each with span 7 |
| 7 | hyperplanes | never generated (STATUS claim confirmed) | — |

In the script's Cayley–Dickson labelling, a∗b = a XOR b. All three of the script's coordinate choices are failing pairs, which is why it must perturb. kv9 confirms this exactly:

| Script choice | Singular span without perturbation |
|---|---|
| n = 5: I = {0..4}, J = {3..7} | 7 |
| n = 6: I = {0..5}, J = {2..7} (6 XOR 7 = 0 XOR 1) | 6 |
| n = 7: hyperplanes | 7 |
| Non-failing n = 6 pair, J = {0,1,2,3,4,6}, same labelling | 8 (generated with no perturbation) |

### 1.8 T1 overall — SURVIVES

No step failed under attack.
- The lower bound d ≥ n#n comes from (N) via D1; d ≥ n+1 comes from D4.
- The upper bound comes from a generic V ∈ U through (i)–(iv).
- The only genuine requirements are those of §6.

## 2. (b) Values of n#n and Hopf–Stiefel — SURVIVES

**Hopf–Stiefel** (kv4, exact).
- r∘s = min{k : C(k, i) even for k−s < i < r}, computed two ways (binomials and (1+x)^k mod 2); the two agree for r, s < 40, and ∘ is symmetric.
- n∘n = 2^⌈log₂ n⌉ for all n < 200.
- 4∘6 = 8: at k = 7, C(7,2) = 21 is odd; at k = 8, C(8,3) = 56 is even. Also 3∘4 = 4 and 8∘7 = 8.

**Lower bounds** come from the immersion bound g(n) ≥ Imm(RP^{n−1}) + 1 (valid for g(n) > n; stated in Cassese §3.2) and Davis's table:

| m | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Imm(RP^m) | 3 | 4 | 7 | 7 | 7 | 8 | 15 | 15 | 16 | 16 | 18 | 22 | 22 | 22 |

Further values: Imm(RP¹⁸) = Imm(RP¹⁹) = 32, Imm(RP²⁰) = 34, Imm(RP²¹⁻²³) = 38, Imm(RP³¹) = 53, Imm(RP³²) = 63.

**Upper bounds**, cross-checked in at least two sources per value:
- Adem's 1971 table (unstarred entries are stated best possible) and Cassese's Table 2;
- Shapiro's notes ("K. Y. Lam (1972), (1985) proved that 16 # 16 = 23"; a normed [10,10,16]);
- Smith–Yiu (10 ∗_ℤ 10 = 16, credited to Lam, which gives 10#10 ≤ 16);
- Domínguez–Lam (Lam's thesis map [13,13,19]; Milgram's [32,32,54]);
- Davis's table entry giving Lam's 1967 immersion of RP¹² in ℝ¹⁸.

**Every value in STATUS §4 and its consequences is confirmed:**
- 10#10 = 16, 11#11 = 12#12 = 17, 13#13 = 19, 14#14 = 15#15 = 16#16 = 23.
- 17, 18 → 32; 19 → 33; 21 → 35; 22–24 → 39; 32 → 54; 33 → 64.
- 33 ≤ g(20) ≤ 35.
- r(n) = n+1 exactly for n ∈ {2,3,4,7,8} among n ≤ 16.
- 2n−1 is attained only at n = 2.
- No cited value violates n∘n ≤ n#n ≤ 2n−2 (kv4).

**10#10 = 16 verified independently.** Yiu's signed intercalate [10,10,16] satisfies the composition identity exactly (kv5), and 10∘10 = 16.

**n#n = n iff n ∈ {1,2,4,8}:** correct. The right attribution is Hopf 1940 (n is a power of 2) plus Bott–Milnor and Kervaire 1958; Adams 1960 gives another proof via Hopf invariant one.

**n#n ≤ 2n−2 for n ≥ 2** (NOTE §2): this is Cassese's Proposition 3.3, citing Lam 1968, Theorem 5.5. The even case is elementary: complex polynomial multiplication ℂ^{n/2} × ℂ^{n/2} → ℂ^{n−1}. I did not check the odd case against the primary source, and no proof step uses it.

**Minor attribution issue (harmless).** STATUS §4 writes "Imm(RP¹⁰) = 16 (Baum–Browder 1965)". Baum–Browder prove only the nonimmersions RP¹⁰, RP¹¹ ⊄ ℝ¹⁵; the immersion in ℝ¹⁶ is due to others (Sanderson). The other rows are similar:
- Gitler: RP¹² ⊄ ℝ¹⁷ and RP¹³, RP¹⁴ ⊄ ℝ²¹.
- James: RP¹⁵ ⊄ ℝ²¹.

Only the nonimmersions are used, so it is better to write the column as "RP^{n−1} does not immerse in ℝ^{g(n)−2}".

## 3. T2: Van Schaftingen's l*(n,m)

**Definition check** (journal text, §6.3, "First-order canceling operators").
- V = ℝᵐ is the source and E = ℝˡ the target; ξ ∈ ℝⁿ.
- The symbol of a first-order operator, (ξ, v) ↦ A(ξ)v, is a bilinear map ℝⁿ × ℝᵐ → ℝˡ.
- Ellipticity (A(ξ) injective for ξ ≠ 0) is exactly nonsingularity of that map.

**R1: l*(n,m) ≥ n#m ≥ n∘m, hence l*(4,6) = 8. SURVIVES under the first-order reading.**
- Lower bound: 4∘6 = 8.
- Upper bound: Van Schaftingen's own Hodge-type operator (d, d*) on 2-forms on ℝ⁴, with dim V = 6 and dim E = 4 + 4 = 8.

**Caveat on wording: "first-order" must be stated.** Van Schaftingen's defining sentence for l* omits the order; it is implicit only from §6.3 and Proposition 6.9. Under an all-orders reading the claim would be false:
- A(ξ)v = (|ξ|²v, a(ξ)·v) with a(ξ) = (ξ₁², ξ₂², ξ₃², ξ₁ξ₂, ξ₁ξ₃, ξ₂ξ₃) is second-order, elliptic, and canceling: A(ξ)[V] = (−a(ξ), |ξ|²)^⊥, and the seven quadratic forms are independent. Here l = 7, so l*(4,6) would be 7.
- Van Schaftingen's (6.1) bound l* ≥ n also fails at order 2: A(ξ)v = (|ξ|²v, ξ₁²v) with m = 1 gives l = 2.

So the first-order reading is the only consistent one. NOTE §2 does say "first-order"; every write-up must keep it.

**R2: l*(n,m) = n#m for m < n. SURVIVES.** For m < n every M_c ∈ ℝ^{n×m} has rank ≤ m < n, so every c lies in some A(ξ)[V]^⊥. Every elliptic operator is therefore canceling, and the minimal l is n#m (attained with independent components).

**R3: general formula. SURVIVES at sketch level.** I checked each ingredient for m ≥ n; I did not write the argument out in full.
- D = {rank < n} ⊂ ℂ^{n×m} is irreducible of codimension m−n+1, with smooth locus the rank-(n−1) stratum.
- For general W, the section D ∩ P(W) has dimension l − m + n − 2 ≥ 1. By Bertini and the general position lemma it is irreducible and nondegenerate.
- Real nonzero points of rank < n exist: the kernel of M ↦ ξ₀ᵀM on W has dimension ≥ l − m ≥ 1. Schur complement plus transversality then gives a real smooth point.
- So the real points are Zariski-dense in D ∩ P(W) and span W.
- It is consistent with every value Van Schaftingen states.

**R4: l*(3,4) = 5. SURVIVES.** The lower bound 5 > dim V = 4 is Proposition 6.9. The upper bound is the script's certificate, rechecked in kv1: the perpendicular lines span ℚ⁵ after 5 random ξ, and the composition identity holds exactly.

## 4. T3: Open Problem 4 partial answers

**O1 — SURVIVES.**
- If V is not generated, the singular cone lies in a hyperplane H, and every affine translate A₀ + H with A₀ ∉ H consists of invertible matrices.
- Conversely, if V ⊇ A₀ + H with that affine hyperplane made of invertible matrices, then any singular X = sA₀ + h must have s = 0, so X ∈ H.
- A₀ + h is invertible for all h ∈ H iff A₀⁻¹H has no nonzero real eigenvalue (scale h).

**O2 — SURVIVES.**
- **Threshold.** Suppose V is not generated and dim V ≥ C(n,2) + 2. Then A₀⁻¹H ∩ Sym_n = 0, because nonzero symmetric matrices have a nonzero real eigenvalue. So dim H ≤ n² − C(n+1, 2) = C(n,2), a contradiction.
- **Sharpness.** ℝI ⊕ Skew_n satisfies (N): V^⊥ is the traceless symmetric matrices, and a rank-one symmetric ±vvᵀ has trace ±|v|² ≠ 0. It is not generated, since skew matrices have imaginary spectrum.
- **Boundary case.** I verified the wording of de Seguins Pazzis Theorems 1 and 7 (field with at least 3 elements; classification up to equivalence W ↦ PWQ). I also checked the step span(I + W) = ℝI ⊕ W (since I ∉ W), and the converse: I + PS is invertible when P has definite symmetric part, because y = Sx gives yᵀx = 0, hence yᵀPy = 0, hence y = 0.

**O3 — SURVIVES.** Let n be odd and suppose the singular elements lie in a hyperplane H. Pick an invertible A ∈ V \ H; the invertible elements are Zariski-dense in V, so this is possible. For h ∈ H, t ↦ det(h + tA) has odd degree n and leading coefficient det A ≠ 0, so it has a real root t₀. Then h + t₀A ∈ H, so t₀ = 0 and h is singular. Hence the singular set equals H, and det|_V has the linear factor ℓ_H.

**O6 — SURVIVES.** For a quadratic form on V ⊆ M₂:
- If it is indefinite, its null cone spans V.
- If it is a nonzero semidefinite form, its real null cone is its radical, a proper subspace.
- If it is zero, every element is singular.
- Every 3-dim (N)-space has det|_V nondegenerate (§1.1), with signature (2,1) or (1,2), so it is generated. This is consistent with r(2) = 3.

## 5. T4 and the certificate script — SURVIVES

- **Rerun:** code/bb_certify_standalone.py prints "ALL VALID". It produces systems for (n, r) = (2,3), (3,4), (4,5), (5,8), (6,8), (7,8), (8,9), (9,16) and the rectangular (3,4,5) case. The q² margins are 169 > 122, 900 > 810, 1225 > 1106 and 1681 > 1554.
- **Logic review:**
  - `composition_ok` compares symmetrised coefficients of ξ_iξ_jη_kη_l. This is a complete test of the biquadratic identity Σ_s B_s² = |ξ|²|η|².
  - The convention L[s][i][j] = A[s][j][i] + R[s][i][j]/q gives ηᵀL^(s)ξ = B_s(ξ,η) + ηᵀR^(s)ξ/q, which is consistent.
  - The perturbation bound is valid: Σ_s(ηᵀR_sξ)² ≤ Σ_s‖R_s‖²_op|ξ|²|η|² ≤ Σ_s‖R_s‖²_F|ξ|²|η|². Then |B + R/q| ≥ |ξ||η|(1 − √(Σ‖R_s‖²_F)/q) > 0.
  - Singular elements are exact nullspace solutions of L_cξ = 0 for integer ξ ≠ 0, and det is also computed exactly.
  - rank(c₁..c_r) = r implies span{L_{c_k}} = span{L^(s)}. Independence of the L^(s) is not asserted by the script, but it is not needed, since (5.29) depends only on the span. kv1 confirms rank L = r anyway.
  - `rect_3_4_5` returns True unconditionally. Its loop runs until the perpendicular lines span ℚ⁵, so termination is the certificate; kv1 checks this independently.
- **Independent exact recheck (kv1, sympy):**
  - composition identity by full polynomial expansion;
  - Σ‖L − L₀‖²_F < 1: 0, 0.7219, 0, 0.9000, 0.9029, 0.9244, 0, 0 for n = 2..9;
  - det S_k = 0 by Bareiss elimination;
  - rank S = rank L = rank [S; L] = r;
  - every S_k has rank exactly n−1, for all n = 2..9.
  - NUMERICAL sanity: min σ_min of [L^(s)ξ] over sampled unit ξ is at least 0.58.
  - Final line: "INDEPENDENT RECHECK: ALL OK".
- **Lower bounds for T4:**
  - n + 1 from D4;
  - n∘n from Hopf–Stiefel (kv4);
  - l*(3,4) ≥ 5 from Van Schaftingen's Proposition 6.9.
  - Together these give r(2..9) = 3, 4, 5, 8, 8, 8, 9, 16 exactly, independently of T1.
- **New exact certificate: r(10) = 16** (kv5, about 4.5 min).
  - Yiu's [10,10,16] signed intercalate formula: composition identity exact; the 16 matrices are independent.
  - The unperturbed space is not generated: the singular span is 14 over 80 random integer ξ (exact). NUMERICAL (kv6): projection onto the complement is at most 5·10⁻¹⁶ over 20000 random kernels.
  - Perturbation D/60 with D ∈ {−1,0,1} entries: Σ‖D/60‖²_F = 1064/3600 < 1.
  - Result: 16 independent, exactly singular, rational matrices (each of rank 9) spanning a (5.29)-space.
  - With 10∘10 = 16 this gives r(10) = 16 without Theorem A.

## 6. Requirements for the write-up (not breaks)

1. Define l* explicitly as first-order (Van Schaftingen §6.3), and note that (6.1) and l*(4,6) = 8 are false for higher-order operators (§3).
2. In (i), prove irreducible and reduced via the smooth plane section, including the step "a general W inside a general V is a general 3-plane". Alternatively cite a precise Bertini theorem and add reducedness separately.
3. In the passage from complex to real, say explicitly that Z(ℝ) lies in the zero set of a nonzero real polynomial. Then U \ Z(ℝ) is open and dense in U, with explicit members (§1.1).
4. State that genericity is essential and give examples:
   - octonion and quaternion restrictions and Yiu's map give critical-dimension (N)-spaces that are Bertini-bad, often not generated;
   - the n = 6 example shows (iii) needs (ii), since all singular elements there have rank ≤ 4.
5. Fix the attributions in STATUS §4 (nonimmersion only) and for n#n = n (Hopf; Bott–Milnor; Kervaire; Adams).
6. Optional additions to T4: r(10) = 16 (kv5), and the perturbation-free r(5), r(6) ≤ 8 together with the coordinate criterion (§1.7).
7. Cosmetic changes to the script: assert rank L = r, and return the actual test result from `rect_3_4_5`.

## 7. Files (code/killer/)

| File | Content |
|---|---|
| kv1_recheck_script | Independent sympy recheck of every script system and the (3,4,5) case |
| kv2_own_constructions | Own Fano-table octonions; exhaustive coordinate scan for n = 5, 6; generated and non-generated n = 6 spaces; perturbation-free r(5), r(6) ≤ 8 |
| kv3_bertini_tests | Smoothness and irreducibility tests for n = 2, 3 and d = 3, 4; special subspaces; ranks of singular elements for n = 6 |
| kv4_hopf_stiefel | n∘n and r∘s; table consistency checks |
| kv5_n10_certificate | Exact r(10) = 16 |
| kv6_n10_unperturbed_numeric | NUMERICAL: the unperturbed Yiu space is not generated |
| kv7_n6_detfactor | Exact factorization of det\|_V for octonion restrictions, n = 5, 6, 7 |
| kv8_perturbed_irreducible | The script's perturbed n = 5, 6, 7 spaces have absolutely irreducible, reduced det\|_V |
| kv9_script_choices_unperturbed | The script's coordinate choices for n = 5, 6, 7 fail without perturbation (spans 7, 6, 7); a non-failing n = 6 pair spans 8 |
