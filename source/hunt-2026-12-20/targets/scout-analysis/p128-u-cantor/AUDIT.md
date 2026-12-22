# Hostile audit of P128, class U: Theorem E and Theorem D (symmetric Cantor sets)

Auditor: hostile referee (audit agent). 22 December 2026. **State of this file: FINAL REPORT (18:12 UTC).** The first verdict was sent at about 17:45 UTC (copy: `audit/AUDIT-first-verdict-1745.md`); it did not change.
**Added later:** Section 7, the LaTeX version of the paper (Theorem 7, Corollary 8, Section 12, Remark 58): VALID. Section 8, the second proof in `BLIND.md`: complete and correct; it covers Theorem 7(a) (= Theorem E), not Theorem 7(b) (= Theorem D). Section 9, the present state of the paper and of the sheet: the corrections are carried out.

Files audited (both frozen, in `audit/`):
- (E) `THEOREM-E-frozen-1735.md`, sha256 `b7913e17888d46c40888ad7d5fbce3a09b9c0681c16933ed71eae7d0da002c78`;
- (D) `CONSTRUCTOR-D-frozen-1735.md`, sha256 `2aebe89ccdc02ad00e5c5dd1553f4ae63b356526c2b14de6c84c177f6b60096a`.

Both use "the paper" `papers/p128-null-sets-uniqueness-harmonic-functions.tex`, sha256 `ca6efcbc65f7ea795dc391b54a55f625681310196ae02c8161a2f59d67e32da9`
(lem:reform, lem:positive, lem:balanced, thm:cantor, (eq:twelve), Section ss:BC). I hashed the three files; the hashes agree with the instruction.
Before the first verdict I read no other file of the folder `scout-analysis`. After it I opened only: the author's program `check/groups_check.py` and its output, the text of Vymenets' second paper in `scout-analysis/refs/`,
and the lines on the literature in the two older audits of P128. I have not read `paper-draft/` and `critical/`.

**Verdict. Theorem E and its Corollary: VALID WITH MINOR FIXES. Theorem D and its Corollary: VALID WITH MINOR FIXES. I found no gap and no error in either proof.**

## 1. Claim as stated

E is a symmetric Cantor set on the circle T: start with a closed arc E_0 of length L_0 < 2π; step j removes from each of the 2^{j−1} arcs the open middle arc of relative length ε_j ∈ (0,1).
P_k = Π_{j≤k}(1 − ε_j) → 0, so |E| = 0. A closed set E is in U if u harmonic in D, C¹ up to T, u = D_nu = 0 on E imply u = 0.

**Theorem E.** "Let (a_j) be a non-increasing sequence of positive numbers with a_{j+1}/a_j → 1 and Σa_j² < ∞, and let ε_j ≤ a_j for all large j. Put h_k = a_k + Σ_{j>k}a_j².
If limsup_{k→∞} P_k/h_k = ∞, then E ∈ U."

**Corollary.** "(1) If ε_j = O(1/j) and limsup_k kP_k = ∞, then E ∈ U. (2) If limsup_j jε_j < 1, then E ∈ U. If liminf_j jε_j > 1, then E ∉ U. In particular, let ε_j = β/(j+1) (for j > β).
Then E ∈ U for β < 1 and E ∉ U for β > 1."

**Theorem D.** "If Σ_j ε_j² < ∞ and limsup_{k→∞} P_k (η_k + ε̄_k)^{−1/2} = ∞, then E ∈ U." Here η_k = Σ_{j>k}ε_j², ε̄_k = sup_{j>k}ε_j. Corollary: ε_j = β/(j+1) with 0 < β < 1/2 gives E ∈ U.

## 2. Does it answer the sheet's question?

| Sheet P128 (`problems/p128-structure-uniqueness-classes-u-s/problem.tex`) | Theorem E, Corollary |
|---|---|
| "The structure of sets of classes U and S3 remains rather unclear. There is a large gap between the known necessary condition for E ∉ U (m(E) = 0) and the sufficient one given by the above corollary (E′ is finite)." | For symmetric Cantor sets of length zero with ε_j = β/(j+1) for large j: E ∈ U for β < 1, E ∉ U for β > 1. |
| "What remains": "a characterization of U and of S_3 (for example by necessary and sufficient metric conditions); the question is open-ended." | No characterization, not even for all symmetric Cantor sets. |
| "Open is, for example, … a symmetric Cantor set of length zero with Σ_jε_j² < ∞, Σ_kP_k = ∞ and limsup_kP_klog(1/η_k) < ∞." | Decides many of these sets (all with ε_j = O(1/j) and limsup kP_k = ∞), not all. |

**Answer: no, it is a partial result.** The question of the five authors asks for the structure of the class U among all closed sets. The theorem decides a one-parameter model family except for one value of the parameter, and more
generally a part of the symmetric Cantor sets. It is a real step beyond thm:cantor(b) of the paper: for ε_j = β/(j+1) that theorem gives nothing for any β > 0, because P_k log(1/η_k) ~ k^{−β}log k → 0.
The label must stay "partial results; the question stays open".

## 3. Step-by-step check

I derived every step again with pencil and paper, twice before the first verdict and once more after it, from the frozen texts. "OK" means: I have a proof of the step as it is stated, with the stated constant. The numbers in brackets [1]–[12] are the points of my instruction.

### 3.1 Theorem E

| No. | Step | Result |
|---|---|---|
| 1 | Sect. 1, (1.1): \|∂_θκ_w\| = 1/(2\|sin²((w−θ)/2)\|) ≤ (π²/2)\|w−θ\|^{−2}. It holds for all Im w, so the restriction \|Im w\| ≤ 1 is not needed. | OK |
| 2 | iH[h] = −(1/2π)∫hκ_w, because (e^{iθ}+e^{iw})/(e^{iθ}−e^{iw}) = i cot((w−θ)/2). (1.2) from ∫_ℓ g = 0. | OK |
| 3 | Σ_ℓ q_ℓ(b) = Re Φ(b) = 0 over **all** gaps: lem:balanced with G_1 = gaps of generation > N. The hypothesis of the lemma and the limit N → ∞ need only Σ\|ℓ\|²\|b−θ_ℓ\|^{−2} < ∞ (∫_ℓ dist(θ,∂ℓ)dθ = \|ℓ\|²/4). [4] | OK |
| 4 | Generations; ε_0 = 1, L_{−1} = 4π are consistent with L_{j−1} ≤ 2^{−(j−i)}L_{i−1} also for i = 0. | OK, see fix F1 (numbering of the arcs around the circle) |
| 5 | (1.3), (1.4). For i ≥ k_1 they hold with the exponents λ/2 and λ instead of λ and 2λ. For i < k_1 a factor C(E,k_1) appears; it is at most the unused half of the exponential factor if j ≥ k is large. The case i = 0 of (1.3), 1 ≤ 2^{λj}a_j, is true for large j, since a_{j+1}/a_j → 1. [2] | OK |
| 6 | (a)–(c): h_j ≤ (2^λ + a_{j+1})h_{j+1} ≤ 2^{2λ}h_{j+1} if a_{j+1} ≤ 0.0223; the four inequalities in (c). [2] | OK |
| 7 | (d): h_{j−1} − h_j = a_{j−1} − a_j + a_j² ≥ a_j²; Δ_j = (h_{j−1}−h_j)M_jM_{j−1}/c_0; M_{j−1} ≥ M_j/2; e^{Δ}−1 ≥ Δ; the sum telescopes to e^{−M_i} − e^{−M_J}. This gives (1.5) with 2c_0. The s in M_j does not disturb the identity. [2] | OK |
| 8 | (e): s = 2c_0/log(1/η_J) → 0; M_J ≤ ½log(1/η_J), so η_J ≤ e^{−2M_J} and (1.6). η_J > 0 because all ε_j > 0. [2] | OK |
| 9 | Lemma 1(a): n − 0.51 ≤ r/L and n ≥ 1 give n ≤ (1 + 0.51/0.49)r/L ≤ 3r/L on each side. [3] | OK (F1) |
| 10 | Lemma 1(b): along a chain \|μ_{q−1}\| ≤ ρ_{j_q}/100 and r ≤ ρ_{j_q}; 1.01·2.092 ≤ 3. Total length: every gap ≠ ℓ′ that is connected with ℓ′ is connected with some gap attached to ℓ′; so X_j ≤ 1 + 6·7.21·Ac_0·max X_m; downward induction from X_J = 1. [3] | OK |
| 11 | Lemma 1(c): the sets Q(ℓ) are a partition. A gap cannot be connected with two roots of the same generation (6ρ_j + \|μ\| < L_{j−1}/2 against 0.98L_{j−1}). Extra remark: it can also not be connected with two roots of different generations, because the root of the larger generation would lie in 𝒢 of the smaller one. If μ is connected with a root ℓ of generation j, then μ ∉ 𝒢^{(j−1)}: otherwise Lemma 2(a) would give a distance ≥ 0.04L_{j−1} > 3ρ_j. So Q(ℓ) is the set of all gaps connected with ℓ. [3] | OK |
| 12 | Lemma 2, three types: complete (see the argument with the first gap of generation < j in a chain). [3] | OK |
| 13 | Lemma 2, (T0): central gaps by dist > r_{ij} (root!), Σ2^{−(1/2−λ)n} = 2.60 ≤ 3; the others 16.25 ≤ 17, 19.45 ≤ 20. For i = 0 there is only the central gap, and (1.3) with ε_0 = 1 is used. [3] | OK (F1) |
| 14 | Lemma 2, (T1): 8.12 ≤ 9. | OK (F1) |
| 15 | Lemma 2, (T2): D = dist(ℓ,μ″) > r_{ij}; r_{im} ≤ 2^{−3/16}r_{ij} = 0.8781r_{ij} < 0.88D; \|μ′\| + 3ρ_m ≤ 4Ac_0L_{j−1} ≤ 0.01D; for a point p of μ: dist(p,ℓ) ≥ D − dist(p,μ″) ≥ 0.11D. So 0.1D and 0.04L_{j−1} are right. Sums: 86.5 ≤ 90; central μ″: Σ2^{−(3/4)n}; other μ″: Σ2^{−(1/4−2λ)n}·2^{−n}. C_1 is absolute. [3] | OK (F1) |
| 16 | Sect. 3: x ∈ T∖cl G^{(i)} ⇒ x ∈ E_i, d ≤ L_i, V ≤ 2/d, r ≥ d/(2M_i) if M_i ≥ 2. | OK |
| 17 | *Claim* r ≥ c_3Aρ_j for near roots: 𝒢^{(i)} ⊂ 𝒢^{(j−1)} ⊂ ℒ(ℓ), so Lemma 2 applies to all of G^{(i)}; V ≤ (16/9)C_1/(AM_jρ_j); M_i ≤ M_j; r = d/4 is impossible, because d ≥ 0.03L_{j−1} ≥ 12r. [4] | OK |
| 18 | \|X ∩ I\| ≤ r/5: (X1) 1602 ≤ 1700 and N_κ generations; (X2) 4.185 ≤ 4.4; (X4) Markov inequality; (X3) medium: 801N_κa_kr ≤ r/40; (X3) large: at most one gap per generation meets I, j_1 > J, d ≥ 0.4L_{j_1−1}, so the length is ≤ 10a_JM_Jr ≤ 10c_0r. [4] | OK |
| 19 | x′ ∈ E_n: a gap μ of generation ≤ n that contains x′ is not in 𝒢^{(i)} and not late, so it is in a Q(ℓ), ℓ a root of generation j ≤ min(n,J); three cases (medium, near, large and not near). The case n > J is covered by (X3), the case n ≤ J has no late gaps to exclude. [4] | OK |
| 20 | Choice of b by (eq:twelve) (needs ε_j ≤ 1/8 for j > n ≥ k). \|b − x′\| ≤ L_n ≤ κr, b ∈ E, b not an end point. | OK |
| 21 | (3.1)–(3.3): dist(x′,ℓ) ≤ 13dist(b,ℓ); \|b − θ_ℓ\| ≥ \|x′ − θ_ℓ\|/26; near roots ≤ 676/A; others by (3.6) and (1.5). For j > n by (3.5). Near roots exist only for i < j ≤ min(n,J). [4] | OK (F1 for (3.6)) |
| 22 | (3.7): j > n by (3.5); j ≤ n and L_{j−1} ≤ 10d by dist(b,∂Q_0) ≥ L_n/12; j ≤ n and L_{j−1} > 10d: the nearest point e of cl G^{(i)} is an end point of a gap of generation ≤ J ≤ j−1, hence of an arc I′ of generation j−1 on the side of x, b ∈ I′, and ℓ_j(b) has distance L_j from e. [4] | OK |
| 23 | (3.4): all late gaps, also those of generation between J and n and those with n < J; sum ≤ C_κM_J²η_J. So Σ_ℓ\|ℓ\|²\|b−θ_ℓ\|^{−2} converges over **all** gaps, and step 3 applies. [4] | OK |
| 24 | (4.1), (4.2). | OK |
| 25 | Lemma 4, x ∈ T∖cl G^{(i)}: bound at b, then \|∂Φ^{(i)}\| ≤ C/d between b and x. Only absolute constants, since C_κe^{−M_J} ≤ 1. [5] | OK |
| 26 | Lemma 4, x ∈ μ ∈ 𝒢^{(i)}: Φ^{(i)} = Φ − (far fields); dist(ℓ,μ) ≥ 0.04L_{j−1} by Lemma 2(a), so the roots of generation j give ≤ Ca_j², the late gaps ≤ Cε_j² each generation. Here \|Φ\| ≤ 1 is used, and nothing about Φ^{(i)} itself. [5] | OK |
| 27 | Lemma 4, in D: g1_{G^{(i)}} is bounded, so Φ^{(i)} ∈ H²; bounded boundary values a.e. ⇒ bounded (Poisson integral of the boundary values). [5] | OK |
| 28 | Lemma 5(a): log\|Φ^{(i)}\| − M_iω_i is bounded above by log C_4; exceptional set = end points of finitely many gaps, finite; both boundary bounds are ≤ log(C_4B_i), since B_i ≥ e^{−M_i}. [6] | OK |
| 29 | Lemma 5(b): ω_i(w) ≤ C Im w·V in \|w−x\| < r ≤ d/4; M_irV ≤ 1. [6] | OK |
| 30 | Lemma 5(c), harmonic measure on \|ζ−θ_ℓ\| = 4ρ_j: own group (length ≤ 2a_jL_{j−1}, distance ≥ 0.9ρ_j) and the others (Lemma 2(b)); both give ≤ C/(AM_j). So e^{M_jω_j} ≤ e^C. [6] | OK |
| 31 | Lemma 5(c), symmetry: Φ^{(j)}(w̄) = conj Φ^{(j)}(w) and Φ^{(j)} is analytic near 𝒞 ∩ T, because 𝒞 does not meet cl G^{(j)}. Cauchy formula on the cylinder: ½cot((ζ−θ)/2) has the residue 1, κ_y is analytic in \|ζ−θ_ℓ\| < 8ρ_j. [6] | OK |
| 32 | Lemma 5(c), moment: ∮_𝒞 q_{Q(ℓ)} = −2iΣ∫_μ g = 0. The gaps of 𝒢^{(j)} outside Q(ℓ), **also those of generation > j**, have distance ≥ 0.04L_{j−1} ≥ 100ρ_j from ℓ (Lemma 2(a)), so Φ^{(j)} − q_{Q(ℓ)} is analytic inside 𝒞. Late gaps do not occur in Φ^{(j)}. [6] | OK |
| 33 | Lemma 6 (two constants), with the Green potential of Z; c_7 = log 2/(2C_7). | OK |
| 34 | Sect. 6: N = max_i B_ie^{M_i} ≤ C_4e^{M_J} is finite; it may depend on J, but the inequality N ≤ C_8(κ′N + C′_κ) has constants that do not depend on J, k; so N ≤ N_0. The case N = 1 is trivial. [7] | OK |
| 35 | S_J is not a special case: for i = J the sums over j in (i,J] are empty and only the late gaps remain; C·C_κe^{−M_J}. [7] | OK |
| 36 | Order of the constants: see Section 3.2. [1] | OK, no circle |
| 37 | Sect. 7, length: T∖G^{(k)} = E_k without the gaps of 𝒢^{(k)} of generation > k; 63.4 ≤ 72; Σ_i2^{−(k−i)/4}·2^{2λ(k−i+1)} converges; i = 0: 2^{−k/4}L_{−1} ≤ L_0P_k. So \|T∖G^{(k)}\| ≥ ½L_0P_k. [8] | OK |
| 38 | Sect. 7, Jensen for Φ^{(k)} ∈ H^∞: \|Φ^{(k)}\| ≤ N_0e^{−M_k} on T∖cl G^{(k)} and ≤ C_4 on G^{(k)}. [8] | OK |
| 39 | Sect. 7, limits: first k fixed and J → ∞ (allowed: the bound for Φ(α) contains J only through s), then k → ∞ along a subsequence with P_k/h_k → ∞. [8] | OK |
| 40 | Corollary (1): a_j = C/j satisfies all hypotheses (regularity is needed for a_j only, not for ε_j). h_k ≤ C′/k. [9] | OK |
| 41 | Corollary (2), first part: jε_j ≤ β′ < 1 ⇒ P_k ≥ ck^{−β′}. If P_k does not tend to 0, then \|E\| > 0 and lem:positive applies. [9] | OK |
| 42 | Corollary (2), second part: P_k ≤ Ck^{−β′}, β′ > 1, so ΣP_k < ∞; Section ss:BC of the paper (checked: Σ\|ℓ\|log(1/\|ℓ\|) < ∞ iff ΣP_k < ∞); \|E\| = 0 because P_k → 0. Carleson's theorem in the form needed: G ≠ 0 analytic, G′ continuous up to T, G = G′ = 0 on E; u = Re G is C¹ up to T, u = D_nu = 0 on E, u ≠ 0. This is exactly the definition of E ∉ U. [9] | OK |
| 43 | Remark 2: P_n ≥ P_kexp(−2Σa_j), Cauchy–Schwarz. [10] | OK |

### 3.2 Order of the constants in Theorem E [1]

1. Absolute, independent of all parameters: C_1 (Lemma 2), c_3 = 1/(2C_1), C_4, C_5 = C_4e^C, C_6, c_7, C_8 = C_5^{1/c_7}. They need only the side conditions 50Ac_0 ≤ ½, Ac_0 ≤ 0.0004, A²c_0² ≤ 1, AM_k ≥ 100, A ≥ 1352.
   In particular C_4 and C_5 do not depend on A: in Lemma 4 the field of the roots is bounded with (3.3), whose right side is 1, not with (3.2); and M_irV ≤ 1 by the definition of r.
2. κ: κ ≤ 0.1, 2.5κC_5C_8 ≤ 1/8. Then N_κ, κ_3 = 1/(34000N_κ), c_κ = κ/500, C_κ, C′_κ depend only on κ.
3. A: A^{1/2} ≥ 88/c_3, A^{1/2} ≥ 208, A ≥ 1352, 700C_6C_8/A ≤ 1/8.
4. c_0: c_0 ≤ A^{−4}, Ac_0 ≤ κ_3/1000, c_0 ≤ c_κ, c_0 ≤ 1/400, C_κA²c_0C_6C_8 ≤ 1/8.
5. k large, eight conditions: (K1) (1.3) and (1.4); (K2) a_k ≤ 0.02; (K3) M_k ≥ 2 and AM_k ≥ 100; (K4) 801N_κa_k ≤ 1/40; (K5) C_κh_k ≤ ½; (K6) C·C_κe^{−M_k} ≤ 1; (K7) CAc_0a_k ≤ ½ and 2^{−k/4}4π ≤ L_0P_k; (K8) L_k ≤ 1.
6. J large: s = 2c_0/log(1/η_J) ≤ h_k.

N_0 = max(1, 2C_8C′_κ) depends on κ only. So it is independent of A, c_0, k, J, s. There is no circle.

### 3.3 Theorem D

| No. | Step | Result |
|---|---|---|
| D1 | (1.1)–(1.3), Φ = Σq_ℓ. | OK |
| D2 | Lemma 1: \|x − x′\| ≤ 0.021τd ≤ τd/40; L_m ∈ [τd/9, τd/4]; three cases for ℓ_j(b), c_1 = 1/1080; the other gaps Σ2(n−9/16)^{−2} = 12.43 ≤ 16; (2.2). | OK (F1) |
| D3 | Lemma 2. | OK (F1, F2) |
| D4 | Lemma 3 (maximum principle with a finite exceptional set). | OK |
| D5 | Lemma 4: ω_i ≤ C_4Im w/d by reflection; r = d/(2C_4R); \|Φ_i\| ≤ eB_i; τd = r/12, so the change from b to x is ≤ B_i/2; \|b − θ_ℓ\| ≥ 2R\|ℓ\| if 2c_0² ≤ c_1κ. | OK |
| D6 | Lemma 5: circle of radius R\|ℓ\| ≤ L_i/8; Rω_i ≤ C + 3CR²ε̄_k ≤ C; Cauchy formula and vanishing moment. | OK |
| D7 | Closing: 𝒜 ≤ C_5max(C_2e^{−R}, C_3(c_0²+c_0⁴)𝒜). 𝒜 is finite by (1.2), also with infinitely many small gaps, so it can be absorbed. | OK |
| D8 | Jensen; Φ(α) − Φ_k(α) → 0. | OK |
| D9 | Constants: C_2, C_4, c_1 absolute; κ = 1/(24C_4); C_3 = C_3(κ); C_5 independent of c_0; then c_0; then k. No circle. | OK |
| D10 | Corollary (0 < β < ½) and the comparison with thm:cantor(b): ε̄_k ≤ η_k^{1/2}, so (η_k+ε̄_k)^{−1/2} ≥ cη_k^{−1/4}. | OK |

**Does D add something to E?** Yes, for irregular sequences. Example: ε_{2^i} = β/i with 0 < β < ½ and ε_j = 2^{−j} for all other j. Then for 2^i ≤ k < 2^{i+1}: P_k ~ ci^{−β}, η_k ~ β²/i, ε̄_k = β/(i+1), so the expression in
(0.1) of D is ~ i^{1/2−β} → ∞, and E ∈ U by D. Theorem E does not apply: a non-increasing majorant has a_j ≥ β/i on (2^{i−1},2^i], so Σa_j² ≥ Σ2^{i−1}β²/i² = ∞. thm:cantor(b) does not apply either (i^{−β}log i → 0).
For ε_j = O(1/j), D is weaker than E.

### 3.4 Minor fixes

**F1 (both texts; needed for a literal reading).** "The n-th arc to the left (right)" must be counted around the whole circle, also through T∖E_0. If one counts only inside E_0, the bound (n−1)L_{i−1} + L_i for the distance on T is false when T∖E_0 is short:
an arc near the right end of E_0 has a large number n to the right of a point near the left end of E_0, but it is close to it on T. Repair by one sentence in the Conventions (E: Section 1, "Generations"; D: Section 1):
> *Numbering.* When we number the arcs of a generation to the left and to the right of a point, an arc or a gap, we go around the whole circle, also through T∖E_0. So each arc gets one number in each direction, and the lower bounds for its distance hold in the direction of the shorter way. Hence a sum over all arcs is at most the sum over both directions.

It is used in E: Lemma 1(a), Lemma 2 (T0), (T1), (T2), (3.6), the two places on late gaps in (3.4) and Lemma 4; in D: Lemma 1 ("The other gaps") and Lemma 2 ("On T∖E_i"). All constants stay the same, because the factor 2 for two sides is already there.

**F2 (D, Section 1; optional).** In Lemma 2 of D, Lemma 1 is used with τ = 1/4, so 100ε̄_k ≤ 1/4 is needed. The stated condition "ε̄_k ≤ 1/100" does not give this, but R ≥ 100/c_0 and (1.3) give ε̄_k ≤ c_0²/R² ≤ 10^{−4}. Old: "ε̄_k ≤ 1/100". New: "ε̄_k ≤ 1/400" (it follows from R ≥ 100/c_0).

**F3 (E; optional).** (i) (1.1) is true for all w; delete "(|Im w| ≤ 1)" or keep it. (ii) Write the list of the conditions "k large" (Section 3.2 above) once in Section 6, in the paper. (iii) In the Corollary, "ε_j = β/(j+1) (for j > β)": add "the finitely many other ε_j ∈ (0,1) are arbitrary".

### 3.5 Consistency tests [10]

| No. | Known fact | Test | Result |
|---|---|---|---|
| T1 | Beurling–Carleson sets (closed, length zero, Σ\|ℓ\|log(1/\|ℓ\|) < ∞) are never in U. For symmetric Cantor sets this is the case ΣP_k < ∞. | Remark 2 of E. If P_k ≥ Kh_k, then P_n ≥ P_kexp(−2((n−k)h_k)^{1/2}) ≥ e^{−2}P_k for k < n ≤ k + 1/h_k, so the sum of P_n over this block is ≥ cK. So limsup P_k/h_k > 0 already gives ΣP_k = ∞. | no conflict |
| T2 | S_3 ∩ U = ∅; a symmetric Cantor set of length zero is in S_3 iff Σε_j² = ∞ (thm:cantor(a)). | The hypotheses of E and of D contain Σε_j² < ∞. | no conflict |
| T3 | A set for which E_* is finite is never in U. | Σε_j² < ∞ and (eq:twelve) give uncountably many points in E_*. | no conflict |
| T4 | For the smaller class C^s, s > 1, the uniqueness sets are known: the closed sets that are not Beurling–Carleson sets (Vymenets, Algebra i Analiz 7:4, p. 126). | U is contained in this class. By T1 no set of Theorem E is a Beurling–Carleson set. | no conflict |
| T5 | U is stable under larger closed sets; Beurling–Carleson sets and S_3 are stable under closed subsets. | No set of E or D is a subset of a set of the second kind, by T1 and T2. | no conflict |
| T6 | For β > 1 there are functions Φ ≠ 0 (Carleson). The Proposition of Section 6 of E does not use β < 1, so it must be true for them: \|Φ^{(k)}\| must decay on E_k at least like e^{−ck}. | Computation by hand for outer functions and a numerical test, Section 4, item 4. The decay is there, with the predicted rate; the exponent tends to ∞ as β → 1+. This is what the theorem needs. | no conflict; good support |
| T7 | "E ∈ U if and only if E is not a Beurling–Carleson set" is false, also for symmetric Cantor sets (Example ex:S3 of the paper: not Beurling–Carleson, but in S_3). | Theorem E does not claim it. It needs the regular majorant a_j. | no conflict; see the forbidden sentences in Section 6 |
| T8 | β = 1. | ε_j = 1/(j+1) gives P_k = 1/(k+1) and h_k ≥ a_k ≥ 1/(k+1) for every admissible a. So P_k/h_k ≤ 1 and E does not apply. | the text says the same |

## 4. Computations rerun

1. `audit/constants_check.py`, output `audit/constants_check.txt` (interval arithmetic): every numerical inequality of both proofs. No violation.
2. `audit/groups_own.py`, output `audit/groups_own.txt`: own program for Section 2 of E, written before I opened the author's program. All 2^J gaps are listed (J = 16, 17; up to 131072 gaps), all chains are built, with a short arc T∖E_0 (the delicate case for F1). Six parameter sets.
   Lemma 1(a), (b), (c) and Lemma 2(a), (b) hold in all runs that satisfy the side conditions; each gap outside 𝒢^{(k)} is connected with exactly one root; smallest distance in Lemma 2(a) 0.21L_{j−1} (claimed 0.04L_{j−1}); largest value of the constant C_1 is 1.1, and it does not grow with the generation.
   (In the last run Ac_0 = 0.12, which violates 50Ac_0 ≤ ½; there the length in Lemma 1(b) is 1.06 times the claimed bound. This is not a counterexample.)
3. The author's program `check/groups_check.py` (rerun, 14 seconds): the output is identical with `check/groups_check.txt`. (It works on an interval whose outer gap has relative length ½ with a constant a = 0.002. This violates (1.3) for i = 0, and
   therefore it prints values C_1 ≈ 25 there. My program has no such effect. No contradiction with E.)
4. `audit/explicit_function.py`, output `audit/explicit_function.txt` (test T6). Half-plane model, ε_j = β/(j+β) with β > 1, so E is a Beurling–Carleson set. F is the outer function with \|F\| ≈ dist(·,E)^{1+s}, and −iΦ = F′. So Φ ≠ 0, Re Φ = 0 on E
   and ∫_ℓ Im Φ = 0 for every gap. Φ_k is the sum of the fields of the gaps of generation ≤ k. The table gives max\|Φ_k\| on points of E_k:

   | β, s | k = 1 | last k | ratio of consecutive values | ratio predicted by hand, 2^{−(1+sβ)/(β−1)} |
   |---|---|---|---|---|
   | 1.5, 0.2 | 3.1·10^{−3} | 5.6·10^{−7} (k = 6) | 0.17 to 0.20 | 0.165 |
   | 2, 0.2 | 1.2·10^{−2} | 2.2·10^{−5} (k = 7) | 0.33 to 0.36 | 0.379 |
   | 3, 0.1 | 4.5·10^{−2} | 1.7·10^{−3} | 0.53 to 0.61 | 0.637 |
   | 4, 0.02 | 8.5·10^{−2} | 1.5·10^{−2} | 0.66 to 0.91 | 0.779 |

   For β = 2 the field of one single generation stays near 0.027. So the decay comes from cancellation between generations, as the Proposition in Section 6 of E says. The prediction uses that the mean of log(1/dist) over an arc of generation k is
   ≈ k·log 2·β/(β−1). The exponent (1+sβ)/(β−1) tends to ∞ for β → 1+. This is a check of the mechanism, not a proof.
5. Example for fix F1: L_0 = 2π − 0.01, all ε_j = 0.02, i = 6, point = left end of E_0, gap = the gap of generation 6 in the last arc of generation 5. Counting inside E_0 gives n = 31 and the "lower bound" (n−1)L_{i−1} + L_i = 5.40. The true distance on T is 0.097.
6. Not done: the direct extremal problem for finite sets ("smallest sup of \|Re Φ\| on E_J for a normalized Φ"). It cannot show the threshold for small J. Jensen's inequality bounds the infimum from below only by exp(−C/P_J), and this is tiny for all β when J ≤ 12.

## 5. Literature check

### 5.1 Read by me

| Source | What it says on null sets in U and on Cantor sets |
|---|---|
| Aleksandrov, Bourgain, Giesecke, Havin, Vymenets, GAFA 5 (1995) 529–571 (scan, my own OCR `audit/refs/abghv95-ocr.txt`), and the preprint IHES M/94/24 (text layer) | No symmetric Cantor set. "Cantor" occurs only in the title of a reference (Humke, PAMS 1991). The null sets in U given there are the sets e ∪ E_0, where E_0 is any infinite closed null set and e a suitable countable set (Theorem 5.1); some of them are countable. No condition on a given set E is stated. "The gap between the necessary condition (1) and the sufficient condition (2) is immense." Section 1.5.2: Carleson's theorem in the form that Corollary (2) of E needs, "Carl ∩ U = ∅", and U is "only a proper part of the class of uniqueness sets for A¹". |
| Vymenets, Zap. Nauchn. Sem. POMI 222 (1995) 78–123 (local scan with text layer, `lit/refs/X2/src/p128/vym222.pdf`); read: pp. 78–83 and 115–123, and a word search in all pages | No symmetric Cantor set; "Cantor" occurs only in the reference Humke. P. 80: a geometric description of the uniqueness sets for this class "remains unknown". P. 118: all null sets in U constructed so far (Bourgain's and those of Section 3 there) have, by construction, infinitely many points a at which the function F_a^E is integrable. The sets of Theorems D and E have this property, too (T3). Pp. 119–120: Carleson's theorem and "Carl ⊂ N∖U" with proof (u = Re G). Lemma 18 and its corollaries are on S_3, not on U. |
| Vymenets, Algebra i Analiz 7:4 (1995) 123–156 (text); read: pp. 123–130, word search in the rest | P. 124: no description of U is known. P. 126: U is not the class of all non-Carleson sets; for C^s, s > 1, it is. No Cantor sets. |
| Hedenmalm, arXiv:1312.4348 | Boundary data on arcs, not on null sets. |

### 5.2 Searches

* Works that cite the paper in GAFA: 13 in OpenAlex, 11 in Semantic Scholar (lists in `audit/refs/`): Aparicio–Pidcock 1996, Vymenets 1997, Havin–Nikolski 2000, three papers of Marin and others, a paper on Kolmogorov volume and Kahane, van Berkel 2008,
  Ivashkovich–Rosay 2010, Hedenmalm 2015, Baratchart–Bourgeois–Leblond 2015/16, Isakov 2017. By title and abstract none is on null sets in U or on Cantor sets. The paper in Zap. Nauchn. Sem. has no citing work in these data bases.
* 12 queries in arXiv (`audit/refs/arxiv_queries.txt`) and web searches in English and Russian (simultaneous vanishing of a harmonic function and its normal derivative; uniqueness sets; Beurling–Carleson sets; Marcinkiewicz integral; names of the instruction): no result on U for Cantor sets.
* Near, but different questions: Bourgain–Wolff 1990 and Wolff (dimension ≥ 3); Tolsa 2004.10721, 2405.04388 (boundary unique continuation, sets of positive measure); Motta 2604.12997 (discrete sets, fractional Laplacian); Khrushchev 1978, Beliaev–Havin 2001,
  Limani–Malman, Bergqvist–Limani–Malman 2609.24307, Ivrii–Nicolau 2024 (Beurling–Carleson sets, other classes of functions); El-Fallah–Kellay–Ransford (Cantor sets and cyclic functions; their Cantor sets are Beurling–Carleson sets).
* Not seen by me: the thesis of Vymenets (Bordeaux 1994; the abstract speaks of countable uniqueness sets, sufficient conditions for non-uniqueness and quantitative interpolation), and the English translations. I looked at citing works by title and abstract only.
* Warning. A search engine produced the sentence that Vymenets' paper has "Cantor sets of length zero" as uniqueness sets, and another one that "a Cantor set of length zero is not a uniqueness set". Both sentences are false; the first is not in the paper.

### 5.3 Conclusion

As far as I can see, Theorems D and E are new, and so is the part "E ∈ U for β < 1". The part "E ∉ U for β > 1" is Carleson's theorem of 1952 together with the remark u = Re G (GAFA paper, Section 1.5.2; Vymenets, Zap. Nauchn. Sem. 222, p. 120). It must be credited.

## 6. Verdict

- **Theorem E and its Corollary: VALID WITH MINOR FIXES** (F1; F3 is optional).
- **Theorem D and its Corollary: VALID WITH MINOR FIXES** (F1; F2 is optional).
- I found no gap and no error. Every step was derived three times with pencil and paper; every numerical inequality was checked with interval arithmetic; the combinatorial part (Section 2 of E) was checked with an own program.

### 6.1 The three most serious points

1. **Numbering of the arcs (F1).** Read literally, several lower bounds for distances in E and D are false when the arc T∖E_0 is short (example in Section 4, item 5). One sentence repairs all of them. No constant changes.
2. **Scope.** It is a partial result. The question of the five authors (structure of U) stays open. For symmetric Cantor sets β = 1 and irregular sequences stay open (Section 6.4). One half of the "threshold" (β > 1) is Carleson's theorem.
3. **Presentation of the constants.** The proof of E works only in the order κ, A, c_0, k, J (s depends on c_0 and J), with eight conditions "k large". The paper must state this order once and say that N_0 depends on κ only. Without it a reader cannot see that there is no circle.

### 6.2 Label and status

Half disk: audited partial progress, the question stays open. Status line: "one hostile audit by a second AI agent; no blind reconstruction; not checked by a human expert". Because the threshold of Carleson's theorem is reached, I recommend a blind reconstruction of Theorem E before the result is presented as a main theorem.
*Note, 19:15 UTC:* for Theorem E there is now a second proof by another agent, which had a hint. I checked it and found no error. The new status line is in 8.7. For Theorem D there is no second proof.

### 6.3 Sentences

**Accepted for the sheet, "Our progress", new item (6):**
> Let E be a symmetric Cantor set of length zero as in (4). If ε_j = O(1/j) and limsup_k kP_k = ∞, then E ∈ U. In particular, suppose that β = lim jε_j exists in [0,∞]. Then E ∈ U if β < 1, and E ∉ U if β > 1; the second part is a theorem of Carleson. The case β = 1 is not decided, for example ε_j = 1/(j+1). Also E ∈ U if Σ_jε_j² < ∞ and limsup_k P_k(η_k + sup_{j>k}ε_j)^{−1/2} = ∞; this contains the sufficient condition in (4).

**Accepted for the sheet, "What remains" (instead of the present clause on symmetric Cantor sets):**
> for a symmetric Cantor set of length zero with Σ_jε_j² < ∞ and Σ_kP_k = ∞ to which none of the sufficient conditions in (4) and (6) applies, for example ε_j = 1/(j+1), whether E ∈ U.

**Accepted for the abstract:**
> For symmetric Cantor sets of length zero whose j-th step removes the middle part of relative length β/(j+1) for all large j, we prove that E ∈ U if β < 1. If β > 1, then E ∉ U by a theorem of Carleson. We do not decide the case β = 1.

**Not accepted:** "we describe (characterize) U"; "we solve the problem"; "a complete classification of symmetric Cantor sets"; "a symmetric Cantor set is in U if and only if it is not a Beurling–Carleson set" (false, T7); "E ∈ U for all symmetric Cantor sets with Σε_j² < ∞ and ΣP_k = ∞";
"the case β = 1 is settled"; "we prove E ∉ U for β > 1" without credit to Carleson; "independently reconstructed", "refereed", "verified by an expert". The word "threshold" is acceptable only together with "the case β = 1 is open".
*Note, 19:15 UTC:* for Theorem E the word "reconstructed" is now acceptable, but only together with what the other agent had seen (8.7).

### 6.4 The gap that remains for symmetric Cantor sets

| Condition | Result |
|---|---|
| \|E\| > 0 | E ∈ U (classical) |
| \|E\| = 0, Σε_j² = ∞ | E ∈ S_3, so E ∉ U (thm:cantor(a)) |
| \|E\| = 0, ΣP_k < ∞ | Beurling–Carleson set, E ∉ U (Carleson) |
| \|E\| = 0, Σε_j² < ∞, ΣP_k = ∞, and one of thm:cantor(b), D, E applies | E ∈ U |
| \|E\| = 0, Σε_j² < ∞, ΣP_k = ∞, and none of them applies | **open** |

* *Regular sequences.* Let ε_j = 1/j + γ/(j log j) for large j. Then P_k ~ c/(k(log k)^γ). So E ∈ U for γ < 0 (Corollary (1)), E ∉ U for γ > 1 (Carleson), and 0 ≤ γ ≤ 1 is open.
  In general, for ε_j = O(1/j) the open case is exactly: kP_k is bounded and ΣP_k = ∞. (Then thm:cantor(b) and Theorem D do not apply either: P_n ≥ e^{−2}P_k for k < n ≤ k + 1/η_k, so P_k ≤ Cη_k.)
* *Irregular sequences.* Let ε_{2^i} = β/i and ε_j = 2^{−j} for all other j. Then ΣP_k = ∞ for every β, and E ∈ U is proved for β < ½ (Theorem D). For β ≥ ½ it is open. Here the gap is large: P_k is only a power of 1/log k.

**Note of 22 December 2026, 20:15 UTC.** The table and the last point describe the state before Theorems F, G, H (see Sections 10–12). Now:
* For the irregular sequence in the last point E ∈ U is proved for ½ ≤ β ≤ 1, too (Theorem H, with i ≥ 2). For β > 1 this explicit set is still not decided.
* In the table "none of them applies: open" is no longer right for sparse sequences. If the large steps are sufficiently separated, then criterion (S) decides, and some sets with Σε_j² < ∞ and ΣP_k = ∞ are **not** in U (Theorem F).
* The regular sequences are not concerned: 0 ≤ γ ≤ 1 stays open.

---

# Second part (22 December 2026, 18:43 UTC and later): the LaTeX version of the paper

## 7. Comparison with the LaTeX version

### 7.1 Files

| File | sha256 |
|---|---|
| `/home/ubuntu/work/p128-paper/v8-s3/out-U/p128-null-sets-uniqueness-harmonic-functions.tex` (1863 lines; the version that I read) | `91e9a0cf2595237b55572846d9a412ae9a52b0c9504079b8a7478ca3c39c5e6b` |
| the .pdf in the same folder (46 pages) | `676c48437aa0facfeca50e496b3bbf6955bae95ccd2c577f6c7a424cfa87afd8` |
| `/home/ubuntu/work/p128-paper/v8-s3/next-U/p128-null-sets-uniqueness-harmonic-functions.tex` (18:45 UTC). By `diff` it differs from the version above only in the paragraph "Symmetric Cantor sets in U" of the Provenance | `ba5926fc4f87aaced11b64f2f5b1e00f339a14e52c2cc05bcc3fec4f113b8598` |
| `papers/p128-null-sets-uniqueness-harmonic-functions.tex` (the version whose lemmas I used in the first part) | `ca6efcbc65f7ea795dc391b54a55f625681310196ae02c8161a2f59d67e32da9` |
| `/home/ubuntu/work/p128-paper/sheet3/sheet-U.tex` (18:46 UTC) | `6c323e6cdafcc7d2d3c5cf7bbca29f97cfdc4a73435cba78af42c88abc7d5925` |
| `/home/ubuntu/work/p128-paper/sheet3/SHEET-TEXT-3.md` (18:46 UTC), Part 2 | `77fe408c670ce73e2e30cb747ef46fec5b12c08bcc7f7879520e9b1ef906f553` |

In `sheet-U.tex` the texts "Our progress" and "What remains" are the same, letter by letter, as in Part 2 of `SHEET-TEXT-3.md` (compared by a program).

Read line by line: abstract, Section 1, Section 6 (for Example 23), Section 8, Section 12, Remark 58, Provenance; Theorem 7, Corollary 8 and the paragraph after it are in Section 1. By `diff`, the results from the rest of the paper that Section 12 uses (Lemmas 9, 10, 11, Theorem 4, Sections 8.1–8.3 with (8.4)) are the same, word for word, as in the version in `papers/`.

### 7.2 Verdict for the LaTeX version

**VALID. Section 12 proves Theorem 7 and Corollary 8.** The statements are the statements that I audited. The proof is the audited proof with a different notation and in a different order; my fixes F1, F2 and F3 are carried out. I rechecked every step in the new wording and found no gap and no error. The changes in 7.4 are optional, except for the two sentences in the Provenance, which must follow the facts.

### 7.3 What is different, and the result of the check

Notation (notes → paper): κ → γ, κ_3 → γ_1, λ → δ, J → N, q_ℓ → F_ℓ, N → K, N_0 → K_0, C_1 → C_6, c_3 → c_6, C_4 → C_7, C_5 → C_8, C_6 → C_9, c_7 → c_*, C_8 → C_10, κ' → ϰ; in D: R → M.

| Paper | Notes | Difference | Check |
|---|---|---|---|
| Theorem 7(a), (b); Corollary 8 | E; D; Corollary of E | none in content; the proof of the Corollary (a_j = a/j, h_k ≤ (a + a²)/k) is new | correct |
| Paragraph after Corollary 8 | – | "leaves open exactly one case" for ε_j = O(1/j): kP_k bounded and ΣP_k = ∞; ε_j = 1/(j+1) has P_k = 1/(k+1); (b) contains Theorem 4(b), because ε̄_k ≤ η_k^{1/2}; the irregular example is that of 6.4 | correct |
| (12.2) | reflection in E and D | direct bound for the Poisson integral for 0 < Im w ≤ 1 | correct; it needs radii ≤ 1, and this is guaranteed by L_k ≤ 1 (Section 12.3 and (K8)) |
| (12.4) | Lemma 2 of D, Section 1 of E | the hypothesis of Lemma 11 is now explained (gaps of generation > p as the first family) | correct |
| **"Numbering", (12.5)** | my fix F1 | new wording and a formula: dist(x, ℓ) ≥ (m−1)L_{j−1} + L_j in the direction of the shorter way | correct: in this direction there are m − 1 complete arcs and a piece of length L_j between x and ℓ. For a gap ℓ in an arc I that is numbered from I, dist(ℓ,·) ≥ dist(I,·) is used. I checked each use (Lemmas 48, 49, 52(a), 53, 54, 55) |
| Lemma 45 | Lemmas 3, 5 of D; Lemma 5 of E | one lemma for all contour integrals; B = max(sup, e^{−M}) | correct; the hypotheses (𝒬 within 3.1ρ, the rest beyond 5ρ, ρ ≤ 1/10) hold in Lemma 51 (ρ ≤ L_i/100) and in Lemma 56 (ρ_j ≤ Ac_0L_{j−1}) |
| Lemma 46 | Section 6 of D, Section 7 of E | one lemma for both parts | correct with c(α) = pL_0/4π and C(α) = L_0/(π(1−\|α\|)) |
| Lemmas 47–51, end of (b) | Lemma 6 of E; D | 10^{−4} instead of the old constant (F2); C_2, C_3, C_4 are chosen before c_0 | correct |
| (P1)–(P6), Lemmas 52, 53 | (a)–(f), Lemmas 1, 2 of E | the central gap is treated with the distance from I | correct |
| Lemma 54 | Lemma 3 of E | (X3) has a new argument with a point y ∈ ℓ ∩ I; the claim \|x' − θ_ℓ\| > 4ρ_j is now separate | correct: d ≥ 0.49L_{j_1−1} − r/2 ≥ 0.4L_{j_1−1}; 0.01 − 1/800 ≥ 0.008 > 1/200 > γ_1 |
| Lemmas 55, 56, Proposition 57 | Lemmas 4, 5, Proposition of E | the bound inside the disc is in Lemma 45(a) | correct |
| **Section 12.9, (K1)–(K8)** | my list in 3.2 | the order γ, A, c_0, k, N (then s), eight conditions on k | correct: the same order and the same conditions as in 3.2. ϰC_10 ≤ 3/8. K_0 = 2C_10C'_γ depends only on γ. A^{1/2} ≥ 208 gives Ac_0 ≤ A^{−3} ≤ 1.3·10^{−14}. All side conditions of the lemmas follow. One formal point on (K6), see 7.4 |
| **The constant 700 in (K7), Section 12.10** | Section 7 of E (a constant C) | explicit | correct: 72·2^{1/16}·Σ_{n≥0}2^{−3n/16} + 72 = 688.94 ≤ 700. (12.x) P_i ≤ 2^{2δ(k−i)}P_k holds for all 0 ≤ i ≤ k and large k, also for the first generations |
| Section 12.10, N → ∞ | Section 7 of E | the same | correct; k is fixed, Φ_k depends on N, Φ does not |
| **Remark 58, second half** (bounded kP_k) | not in my texts | new | **correct.** Let m_k = min(a_k, τ_k) and n = k + ⌊1/m_k⌋. Then n ≥ 1/m_k (as k ≥ 1), P_k ≤ e²P_n ≤ e²C/n ≤ e²Cm_k ≤ e²Ch_k. For (b): P_k ≤ C' min(ε̄_k, η_k), so P_k(η_k + ε̄_k)^{−1/2} ≤ C'η_k^{1/2} → 0 |
| Section 1.4; Example 23, second half | – | new: the two necessary conditions (not in S_3, not Beurling–Carleson) are not sufficient for U | correct: the same points b_k, but ζ_j = exp(−1/d_j) with d_j = b_j − b_{j+1}. The gaps in (b_{j+1}, b_j) have total length d_j and length ≤ ζ_j each, so they contribute at least d_j log(1/ζ_j) = 1 to Σ\|ℓ\| log(1/\|ℓ\|), for every j. E ∉ U by Theorem 2(a), which holds for every choice of ζ_j, and E ∉ S_3 by Section 6.4, because ζ_j → 0 |

Numbers: `audit/constants_check_paper.py` (output `constants_check_paper.txt`) certifies 46 numerical inequalities of Section 12 with interval arithmetic. This is a check of constants, not of arguments.

### 7.4 Proposed changes (exact text)

All are optional except P1. L = line of the .tex `91e9a0cf…`.

**P1. Provenance** (L 1831; in the version `ba5926fc…` the same sentences). When this comparison is used, two sentences are no longer true.
Old: `The second half of Remark~\ref{rem:Ucarl} (for bounded $kP_k$) was not in the text that it checked.`
New: `The second half of Remark~\ref{rem:Ucarl} (for bounded $kP_k$) was not in that text.`
Old: `\gate{Open: the fifth agent has not yet read Section~\ref{sec:cantorU} in its present wording.}`
New: `The fifth agent then compared Section~\ref{sec:cantorU} in its present wording, with Remark~\ref{rem:Ucarl}, line by line with the text that it had checked, and found no error.`

**P2. (K6)** (L 1768). Section 12.9 says that each condition contains only numbers that were chosen before, but M_k contains s, which is chosen in step 6. (In (K3) this is explained, in (K6) not.)
Old: `(K6)~$C_\gamma e^{-M_k}\le1$;`
New: `(K6)~$C_\gamma e^{-c_0/(2h_k)}\le1$, so that $C_\gamma e^{-M_k}\le1$;`

**P3. Section 12.10** (L 1775). G_k is a finite union of open arcs, and the equality is exact.
Old: `Up to finitely many points $\T\setminus G_k$ is the set $E_k$ without the gaps in $\mathcal G_k$ of generation larger than $k$.`
New: `The set $\T\setminus G_k$ is $E_k$ without the gaps in $\mathcal G_k$ of generation larger than $k$.`

**P4. Remark 58** (L 1788), the reason for e².
Old: `So $P_k\le e^2P_n$ for $k\le n\le k+1/m_k$.`
New: `As $1-t\ge e^{-2t}$ for $0\le t\le\frac12$, we get $P_k\le e^2P_n$ for $k\le n\le k+1/m_k$.`

**P5. Remark 58** (L 1788), the last step for (b).
Old: `we see that $P_k\le C'\min(\bar\eps_k,\eta_k)$ for all large $k$, and (b) does not apply.`
New: `we see that $P_k\le C'\min(\bar\eps_k,\eta_k)$ for all large $k$. So $P_k(\eta_k+\bar\eps_k)^{-1/2}\le C'\eta_k^{1/2}\to0$, and (b) does not apply.`

### 7.5 Sentences on the class U: abstract, Section 1, sheet

* **Abstract and Section 1 of the paper: accepted.** They contain only sentences that I accept. β > 1 is credited to Carleson everywhere; for β = 1 it is said that the case is not decided; "U stays open" is said. The word "threshold" occurs only as an invisible label in the source; I searched the text of the PDF.
* **Sheet, item (6) and "State of the checks" (Part 2 of `SHEET-TEXT-3.md`): accepted.** The new sentence on the reconstruction says exactly what the other agent had seen.
* **Sheet, "What remains": one correction. The mistake is in my own sentence in 6.3.** The sheet has only the special case ε_j = O(1/j) of Theorem 7(a). So "to which none of the sufficient conditions in (5) and (6) applies" also describes sets that are in U by Theorem 7(a), and these are not open. Example: ε_j = β/(j+1) with ½ < β < 1 if j is not a power of 2, and ε_j = (log j)/j if j = 2^i, i ≥ 3. Here ε_j is not O(1/j), P_k is comparable to k^{−β}, and η_k ≥ c/k,
  so the conditions in (5) and (6) fail; but Theorem 7(a) applies with a_j = C(log(j+2))/(j+2), which is decreasing, because h_k ≤ C'(log k)²/k and P_k/h_k → ∞.
  Old: `to which none of the sufficient conditions in (5) and (6) applies, for example \(\varepsilon_j=1/(j+1)\).`
  New: `to which none of the sufficient conditions in (5), in (6) and in Theorem~7 of the paper named there applies, for example \(\varepsilon_j=1/(j+1)\).`

---

# Third part (22 December 2026, 19:15 UTC and later): the second proof in `BLIND.md`

## 8. `BLIND.md` as a second proof of Theorem 7(a)

### 8.1 File, and what its author had seen

| File | sha256 |
|---|---|
| `BLIND.md`, version of 18:42 UTC (312 lines); I read this version completely | `6052cee8cab5bf5cc796f33527ce7e156497cdc21393a09971fec9633249daa6` |
| `BLIND.md`, version of 19:02 UTC. By `diff` only line 2 is different: the comment of the coordinator now names the three facts, and this is right. The proof is the same, byte for byte | `a141d27488a177ac0f1d4fad74dc7559eeab12b3226ddeb020ff9a13292b9a27` |

I read it only after my audits of the notes and of the LaTeX version were finished.

Its author is another AI agent. It had the statement, three earlier facts and one sentence of hint. The facts are (F1) = Lemma 11 of the paper, (F2) = Theorem 4(b) with a sketch of its proof, (F3) = Carleson's theorem.
The hint names three main ideas: the far field of a small gap as a contour integral, the bootstrap with M_j = c/h_j, and the grouping of small gaps near a much larger gap. The last step (Jensen's inequality for Φ_k, then k → ∞) is in the sketch in (F2).
So this is a second proof with its own details. It is not a blind reconstruction, and it is not an independent discovery.

### 8.2 Hypotheses

**They are the hypotheses of Theorem 7(a), without any change:** P_k → 0; (a_j) positive and non-increasing; a_{j+1}/a_j → 1; Σa_j² < ∞; ε_j ≤ a_j for all large j; limsup P_k/h_k = ∞ with h_k = a_k + Σ_{j>k}a_j². "P_k/h_k → ∞ along a sequence" is the same as limsup = ∞. It is used only in the last step. The class U is defined by the same space J_E.

* Theorem 7(a) is proved completely. With a_j = β/j, or a_j = a/j with a large a, one gets Corollary 8(a) and the first half of Corollary 8(b) as in the paper.
* Theorem 7(b) is not covered.
* The proof uses only the representation formula in (F1). It uses neither the estimate of Lemma 11 nor Theorem 4(b). So a mistake there would not touch it.

### 8.3 Verdict

**The proof is complete and correct.** I checked Sections 2–10 line by line, and every step a second time. I found no gap and no error. The three places that I was asked to look at are complete, too:

**Lemma 4 (geometry of the captured gaps): complete.**
1. f* is the first element of generation i* ≤ i in the chain from f to its root. In both cases f* ≠ ℓ, and ℓ is not captured by f*: in case (I) by (4.4), in case (II) because m is a root and f ∉ G(m).
2. If i* < i, then dist(ℓ,f*) > K2^{−(i−i*)/4}r_{i*}. The elements of the chain before f* have generation ≥ i + 1. So by Lemma 2 dist(t,f*) ≤ (2^{−1/4} + θ_*)dist(ℓ,f*) for t ∈ f. This is the reason for the factor 2^{−(i−i')/4} in the capture rule: one generation gives the constant 1 − 2^{−1/4} = 0.159 > 0.15. If i* = i, then dist(t,f*) ≤ 0.01λ_i. If f = f*, there is nothing to prove. This gives (a).
3. (b1): the old gaps can have any length. This does no harm, because one integrates over all points at distance ≥ 0.15K2^{−p/4}r_{j_0} from ℓ: 14·11·2^{−5p/8} ≤ 99.9 for p ≥ 1.
4. (b2): the total length of G(f*) is ≤ (4/3)s_{i*} (Lemma 3), and the gaps f* of one generation are counted on both sides of ℓ. The result is ≤ 1400K^{−2} + 140θ_*² ≤ 1/K. The sum of (b1) and (b2) is ≤ 101/K; the proof needs 200/K.

**Lemma 7 (a priori bound): complete.** It uses only |Φ| ≤ 1, (2.3), (2.5), Lemma 4(a) and Lemma 5(a). It does not use Q, so there is no circle.
1. Step 0 is right: if dist(w,ℓ) ≥ κ_1λ_i for all ℓ ∈ B_j, then the sum of |Φ_ℓ(w)| is ≤ 10.7κ_1^{−2}η_j ≤ 1. On ∪A_j the condition holds by Lemma 4(a).
2. The delicate points are those x ∈ X_j that are close to a small gap of B_j. For them Ψ_j is bounded on the circle with the diameter [p_−,p_+]. The three ranges of generations are complete: i' > n (Lemma 5(a)); i ≤ i' ≤ n (0.00049λ_i ≥ κ_1λ_{i'}); j < i' < i (choice of i as the smallest generation, 0.05λ_{i'} − 0.021λ_i ≥ 0.039λ_{i'}).
3. For w on this circle and real q the nearest of the two points p_± is not farther from q than w. This is right for q inside and outside of [p_−,p_+].
4. The closed disc is contained in D(x,0.042λ_i), and ∪A_j has distance ≥ 0.1λ_i from x. So Ψ_j is analytic there, and the maximum principle applies.
5. Step 2 uses that T ∖ (∪A_j ∪ X_j) is a null set, because |E| = 0.

**Section 8, Case 2 (points near small gaps): complete.**
1. A bad root m_1 of the smallest generation i_1 exists: also for x_0 ∉ E, because x_0 then lies in a gap of B_j, and the root of this gap is bad. Cases 1 and 2 together contain every point of X_j.
2. D = D(x_0,10K_2r_{i_1}) does not meet ∪A_j (factor 0.6), and M_jω_j ≤ 27.8K_2·200/K = 0.56 ≤ 1 in D by Lemma 4(b), case (I), with ℓ = m_1.
3. The set F(I) is contained in D ∩ E ∩ X_j, and the hypotheses of (8.1) hold there. The sum S(x) is split at i_1 and n; for j < i < i_1 the choice of i_1 is used. The result is S(x) ≤ 1602σ + 765K_2^{−2}. So |Ψ_j| ≤ δQe^{−M_j} on F(I) with δ = 3·10^{−6}.
4. Lemma 6 gives the factor e^{1−Λ/8} = e^{−0.7146} = 0.489 < ½. This is the narrowest place of the proof, but it is not critical: δ can be made as small as one likes with a larger K_2.
5. The conclusion Q ≤ Q/2 is a contradiction, because 2 < Q < ∞. Q is finite by Lemma 7, for each s > 0. c_*, j_0 and all other constants do not depend on s.

### 8.4 The other parts

| Part | Result |
|---|---|
| Section 1, test against Carleson | correct: P_k/h_k ≤ e²Σ_{n≥k}P_n for large k |
| (2.1)–(2.5) | correct |
| (3.1)–(3.3) | correct. The two parts of (3.3) are ≤ 18τ and ≤ 20τ, together ≤ 40τ, uniformly in s |
| (4.1)–(4.4), Lemma 1 | correct. (b): two captors of the same gap capture one another; the factor (4/3)·2^{−1} is ≤ 1, because i − i' ≥ 4 |
| Lemma 2 | correct: 3(K⁵θ_*)^{1/4} = 0.0095 ≤ 0.01 |
| Lemma 3 | correct: at most R/λ_i captured gaps on each side; 10.6Kθ_* ≤ ¼; geometric series 4/3 |
| Lemma 5 | correct: distance ≥ 0.11λ_i; the integral in (b) is ≤ log 2 + 3log 4.1 = 4.93 |
| Lemma 6 | correct: 0 ≤ W ≤ 8.72, W(x_0) ≥ log(10/3) = 1.204, 1.2/9 ≥ 1/8 |
| (7.1), Lemma 9 | correct. (7.1) uses Q ≥ 2. ∪G(m) is inside 0.1r_i, the other gaps of A_i are outside 100r_i; M_iω_i ≤ 1.65 + 220/K; π²e⁴ = 538.9 |
| (8.1), (8.2), Case 1 | correct |
| Section 9 | correct: the gaps of A_k in E_k have total length ≤ 370Kθ_*τ\|E_k\|; the constant is c_*L_0/(24π); s = h_k is allowed, because the constants do not depend on s |
| Section 10 | correct |

One convention is not written down: the gaps of one generation must be numbered in the direction of the shorter way around the circle. It is needed in Lemma 3, Lemma 4(b2), Step 0 of Lemma 7 and (8.2). It is my point F1 again. It changes no constant.

### 8.5 How the two proofs differ

The plan is the same (contour integral, bootstrap, grouping, Jensen), because the hint gives it. These points are really different:

| Point | Paper, Section 12 | `BLIND.md` |
|---|---|---|
| finiteness of the absorbed quantity | cut at generation N, "late gaps"; the number s in M_j depends on N | no cut; M_i = b + c_*/(h_i + s) with s > 0, and an a priori bound for all Ψ_j (Lemma 7) |
| radius for the grouping of a small gap (generation j) with a larger one (generation i < j) | AM_ja_j2^{−(j−i)/4}L_{i−1}: it contains a_j of the small gap and the length of the arcs of generation i − 1 | K2^{−(j−i)/4}·3a_iM_iλ_i: it contains only numbers of the larger generation i |
| points close to small gaps | a set Z of length ≥ r/2 of points near good points b ∈ E; the exceptional set has length ≤ r/5 (Lemma 54) | a Cantor subset of E of positive capacity, and Green's function (Lemmas 5 and 6) |
| estimate at the points of E | the balanced estimate of Lemma 11 | absolutely convergent series at the points used (8.1) |
| key sum over the generations | telescoping sum with e^x − 1 ≥ x, (P4) | comparison with the integral of h^{−2}e^{−c/h}, (3.3) |

So an error in the paper's treatment of one of these five points would not be repeated here. This makes `BLIND.md` a real second check of Theorem 7(a), but not of the plan itself.

### 8.6 Computations

They support the check; they are not a part of it.

* `audit/blind_constants.py`, output `blind_constants.txt`: 75 numerical inequalities of Sections 3–9 are certified with interval arithmetic. No violation. (k2), 1 − 0.06/0.15 ≥ 0.6 and 4/κ² + 2 ≤ 1602 hold with equality.
* `audit/blind_geometry.py`, output `blind_geometry.txt`: test of Lemmas 1 and 2 and of Lemma 4(a) with its CLAIM, with exact positions (long integers). The author's own test had ε_i = a_i = const, M_i = const and j_0 = 0. Here a_i, ε_i ≤ a_i and M_i vary, and there are four old generations with large ratios. Most gaps were placed just inside or just outside of a capture radius.
  Parameters (K, θ_*) = (10, 10^{−15}), (10³, 10^{−25}), (10^{10}, 10^{−60}). 30 482 gaps; 16 797 of them are captured, 909 by two or more gaps; 5191 chains with three or more steps; 2.4 million pairs (ℓ, f). **No violation.** The smallest value of dist(f,ℓ)/dist(ℓ,f*) was 0.1593. The proof gives ≥ 1 − 2^{−1/4} − θ_* = 0.1591, and it needs 0.15. So the test reached the critical case.
* Checked by hand only: Lemma 3, Lemma 4(b), and all analytic parts (Lemmas 5–9, Sections 8 and 9).

### 8.7 Consequences for the wording

For Theorem 7(a), with the case ε_j = β/(j+1), β < 1. The label does not change: partial result, the question on U stays open.

* **Accepted (status line):** "one hostile audit; a second proof by another AI agent, which saw only the statement, three earlier facts and one sentence of hint that names the main ideas; this second proof was audited, too; not checked by a human expert".
* **Not accepted:** "blind reconstruction"; "independently discovered"; "independently reconstructed" without the words on the hint; any of these for Theorem 7(b).

Exact text. W1–W3 are optional: the present sentences are true, the new ones say more. The old text of W4 is no longer true.

**W1. Provenance** (`next-U`, `ba5926fc…`, L 1833).
Old: `From this it wrote a complete proof, which the fourth agent read line by line without finding an error.`
New: `From this it wrote a complete proof, which the fourth and the fifth agent read line by line without finding an error.`

**W2. Sheet, "State of the checks"** (Part 2 of `SHEET-TEXT-3.md` and `sheet-U.tex`).
Old: `and one sentence of hint, which names the main ideas; the second was not reconstructed.`
New: `and one sentence of hint, which names the main ideas; the agent that had checked (6) also checked this second proof line by line and found no error; the second condition was not reconstructed.`

**W3. The two yaml texts** (Part 2(d) of `SHEET-TEXT-3.md`; the old text occurs twice). The sheet says that the hint names the main ideas; the yaml texts should say it, too.
Old: `and one sentence of hint; the blind reconstruction of the characterization is running`
New: `and one sentence of hint that names the main ideas; the blind reconstruction of the characterization is running`

**W4. Table of the gates in `SHEET-TEXT-3.md`** (internal).
Old: `The auditor read the earlier text of the proofs, not yet Section 12 of the paper`
New: `The auditor read the earlier text of the proofs, then compared Section 12 of the paper with it line by line (Section 7 of his report): valid`

---

## 9. Final state of the texts (22 December 2026, 19:25 UTC)

While I wrote Section 8, the writer of the paper carried out the corrections. I compared the new files with the versions that I had read (`diff`, and a program that makes my replacements and compares the result).

| File | sha256 | Result |
|---|---|---|
| `/home/ubuntu/work/p128-paper/v8-s3/next-U/p128-null-sets-uniqueness-harmonic-functions.tex` (19:15 UTC) | `c915669082c62a33ad6cb9bde5bd2f39fed61cd447bb13e46d4f32c7c36ca030` | P1–P5 and W1 are carried out, letter by letter. The only other change is in the Provenance, in the paragraph on the sufficiency in Theorem 5 (two gates). It does not concern the class U |
| the .pdf in the same folder (46 pages) | `cdf6c546daf1a6cfa7f936eb449a927d9ab99206f1b093919739a45ef052ae4c` | has the new sentences |
| `/home/ubuntu/work/p128-paper/sheet3/sheet-U.tex` (19:16 UTC) | `a8afb343ebe79ed67fdaded151b5156549ffdcfa19016385c241025c48cba19b` | "What remains" (7.5) and W2 are carried out, letter by letter. The other changes concern only the reconstruction of the characterization of S_3 |
| `/home/ubuntu/work/p128-paper/sheet3/sheet-U.pdf` | `36acff2fbc921bfdcc9a7213b83fa22c03cb7295bd473f77c3a6f5f243e54e95` | has the new sentences |
| `/home/ubuntu/work/p128-paper/sheet3/SHEET-TEXT-3.md` (18:46 UTC, not changed) | `77fe408c670ce73e2e30cb747ef46fec5b12c08bcc7f7879520e9b1ef906f553` | still has the old texts of W2, W3, W4 and of "What remains" in Part 2(c) |

**Final verdict. The LaTeX version `c9156690…` is VALID: Section 12 proves Theorem 7 and Corollary 8, and Remark 58 is correct. On the class U nothing is left to correct in the paper and in `sheet-U.tex`.**

State of the checks for the class U: Theorem 7(a) has one hostile audit and a second proof (by an agent with a hint), which was audited, too. Theorem 7(b) has one hostile audit only. No human has checked these proofs.

I have not read `THEOREM-F.md` and `THEOREM-G.md` in this folder. If one of them goes into the paper, the example of the irregular sequence after Corollary 8, the table in 6.4 and "What remains" must be compared with it.

---

# Fourth part (22 December 2026, 19:45 UTC and later): sparse sequences, Theorems F, G, H (second hostile reading)

I am the second reader, independent of the first one (bc-d8bf68b0). Before my own verdict (Sections 10 and 11) was written and sent, I did not open `AUDIT-F.md`, `AUDIT-GH.md`, `SUMMARY-FGH.md`, `audit-F/` and `audit-GH/`.

Notation. The large steps have the numbers j_1 < j_2 < … and the relative lengths e_i = ε_{j_i} ≤ ½. R_i = Π_{m≤i}(1 − e_m) → 0, τ_i = Σ_{m>i} e_m², f(x) = log cosh x. The other steps are called small steps.

## 10. `BLIND-GH-2.md`, Sections 3–7: Theorem A, Theorems G and H

### 10.1 File, and what its author had seen

`BLIND-GH-2.md`, 157 lines, sha256 `65ebee09d629d5c5412d0eb6cd3ac43f8fa1d916e89da55ebe6f5bc59771b563`; frozen copy in `audit/frozen-sparse/`.

Its author (another AI agent) had the statements of G and H, three facts and one sentence of hint. The hint names the numbers m_i, the comparison of m_{i−1} with m_i in one cell, the gain because Φ is almost real, and the recursion together with Jensen's inequality. So for G and H this is a reconstruction **with a hint**. Theorem A (explicit condition (A3)), the Green function of ℂ∖[−1,1] and the exact factor cosh are the author's own additions. They are not in the hint.
Theorems 1 and 2 of the file are the statements in `THEOREM-G.md` and `THEOREM-H.md`.

### 10.2 Verdict

**Complete and correct.** Theorem A is proved. Theorem G, Theorem H and the example ε_{i³} = β/i follow from it. I read Sections 3–7 twice, line by line. I found no gap and no error.

### 10.3 The steps

| Step | Result |
|---|---|
| Theorem G from Theorem A | correct. s_i ≤ 2ν_i = exp(−8i/R_i), so the terms in (A3) are ≤ e^{−(i−A)} for i ≥ A. n_i and ν_i depend only on (e_m) |
| Example e_i = min(½, β/i) | correct. R_i ≥ 1/(2i), also for β = 1 |
| Theorem H from Theorem A | correct. j_i = 2^{i+1}, e_i = β/(i+1); the steps 1, 2, 3 are small steps; s_i < 3·2^{−2^i} for i ≥ 2, and 1/R_i ≤ i + 1 |
| Example ε_{i³} = β/i, i ≥ 2 | correct. 1/R_i ≤ Ci and (j_i − j_{i−1})/i → ∞, so (A3) holds |
| (4.1) Φ = 0 on E | correct. It uses \|E\| = 0 and that E is perfect |
| (4.2) Poisson kernel | correct for ½ ≤ r < 1 |
| (4.3) (g1), (g2), (g3) | correct. (g3): S² + (1 − a² − b²)S = b², so S ≤ \|b\| |
| Lemma 1 | correct. g(F/m) is subharmonic, also at the points of the slit; then (g1) |
| (5.1), (5.2) | correct |
| (5.3) Jensen | correct. The product over the small steps is positive, because Σs_i < ∞ |
| (5.4) Φ is almost real | correct. The constant is π + (2/π)/4 = 3.30 ≤ 4 |
| Proposition 2, estimate of ω | correct. h_{i−1}/2 ≤ h' ≤ h_{i−1}; the parts are πq_i, (2/π)σ_i/q_i² and e_i + 2q_{i+1} + (4/π)2^{1−n}/q_i²; together ≤ e_i + 2q_{i+1} + 3.46q_i, the text allows 5q_i |
| (6.1) and Σδ_i < ∞ | correct. 0 ≤ f' ≤ 1; the sum is finite by (A3) with A + 1 in place of A |
| Lemma 3, Case A | correct. Y_i ≤ 2(Y_{i−1} + δ_i) ≤ 2ai, then f(e_iY_i) ≤ Y_i/(8i), then Y_i = O(i^{1/4}), then Σf(e_iY_i) < ∞ |
| Lemma 3, Case B | correct. c = 1 − log cosh 1 = 0.566; Σi(R_{i−1} − R_i) = ΣR_{k−1} = ∞ |
| End of the proof | correct. Y_i is bounded by Lemma 3 and unbounded by (5.2) |

### 10.4 Places at which such a proof could fail

1. *The integral condition.* ∫_ℓ Im Φ = 0 is used only in (5.4), for all gaps inside one arc of K_i, of all later steps. The sum over these infinitely many gaps costs nothing, because the total variation of the Poisson kernel is finite. This is the point that a proof by size alone would miss.
2. *Absolute and relative errors.* The error 4q_{i+1} in (5.4) is absolute, but it must be small compared with m_i. This is right, because m_i ≥ exp(−A/R_i) by Jensen, and (A3) holds for every A. The number A depends on Φ; the numbers j_i and ε_j do not.
3. *Points near the end points of the gaps.* There only |Φ| ≤ 1 is used. Their share 2q_{i+1} is multiplied by Y_i ≤ (A+1)/R_i, and this is summable.
4. *Y_i on both sides of (6.1).* The two cases of Lemma 3 treat this correctly, and they are complementary.
5. *Where the hypotheses are used.* (A1) in both cases of Lemma 3; ΣR_i = ∞ only in Case B.

**(A1) cannot be dropped.** Let e_i = ½ for i = 2^m and e_i = 4^{−i} for the other i. Then R_i ≥ c/i, so ΣR_i = ∞. But Σe_i² = ∞, so E ∈ S_3 and E ∉ U by Theorem 4(a). The same happens with Σe_i² < ∞: let e_i = 2/(m+3) for i = 2^m and tiny for the other i. Then R_i ≥ c/log²i and ΣR_i = ∞, but (S) of Section 11 holds, and E ∉ U if the steps are sufficiently separated.
So in the sparse case the sum ΣR_i decides only under (A1). The remark 10(d) of the file is correct, too.

### 10.5 Small points for the printed text (no errors)

1. (A3) implies s_i → 0 and j_i − j_{i−1} → ∞. Finitely many differences j_i − j_{i−1} = 1 are allowed.
2. (5.3) and (5.4) are for i ≥ i_0, Proposition 2 is for i > i_0.
3. s_i, h_i, ρ, A, K_i and the labels (A1)–(A3) have other meanings in `BLIND-F-1.md`, and h_k, η_k have other meanings in Theorem 7. If both proofs are in one section, one set of letters must be changed.

## 11. `BLIND-F-1.md`, Sections 3, 4, 5, 7: the one-step lemma, Theorem F, criterion (S)

### 11.1 File, and what its author had seen

`BLIND-F-1.md`, 365 lines, sha256 `4c0adb1b5880da0875e9fa54ad99988881469550b7789a9350ff588b722d7f3f`; frozen copy in `audit/frozen-sparse/`.

Its author (another AI agent) had only the statement of Theorem F with its corollary, and Carleson's theorem as a fact. There was no hint. So for Theorem F this is a blind reconstruction. Theorem 2 with the criterion (S) is the author's own addition. The sentence "sup i·e_i < ∞ and ΣR_i = ∞ imply that (S) fails" was added later, by the coordinator or the writer.

### 11.2 Verdict

**Complete and correct:** Lemma 1 with the Addendum, Theorem F, the corollary, Theorem 2(a), (b), (c), and the later addition. I read these sections twice, line by line. I found no gap and no error.

### 11.3 The steps

| Step | Result |
|---|---|
| (2.1)–(2.5) | correct |
| Lemma 1, Step 0 | correct. ρ > 0 is used for (b) |
| Claim 1 | correct. f_1 is even about c on the whole circle, because c ∈ I_r and the δ-neighbourhood of c is in F_δ, where the pattern is not cut off. The rest has no singularity, so (2.4) gives O(h) |
| Claim 2 | correct. χ vanishes on both sides near the end points of the arcs of F, so χ is smooth |
| (3.4), (3.5) | correct. Q is real wherever χ = 0 |
| (3.6)–(3.8), order of the choices | correct: δ, then n, then the small ε_j. C_1, C_2, v do not depend on n |
| (3.9), (3.10) | correct. The sum is 3ν/16 < ν/4 |
| (3.11) | correct. \|β_ℓ\| ≤ C_2h\|ℓ\|; the evenness of χ and (3.8) are used |
| Claim 3, (3.12), (3.13) | correct. The factor log(MN) is beaten by h = ℓ2^{−n} |
| Φ⁺ is adapted; (3.1)–(3.3) | correct. Small gaps: Im Ψ = 0 there exactly, for all sizes of the small steps |
| Addendum | correct. All conditions on n hold for all large n |
| 4.1 | correct. R_i ≤ R'_i ≤ eR_i; R'_is_i ≥ a; Λ_i > 0. ΣR_i < ∞ is used in (4.2) and for \|E\| = 0 only |
| 4.2–4.4 | correct. Uniform convergence by 2ρ_{i−1} + 4(i+1)^{−2} + ρ_i; Φ(z_0) ≠ 0 |
| Section 5 | correct. R_i = 6/((i+2)(i+3)), ΣR_i = 2, ΣP_k = ∞, Σε_j² < ∞ |
| Theorem 2(a) | correct. The case Λ_i = 0 is treated. Uniform convergence: first and last step at which the first alternative of (3.2) fails |
| Theorem 2(b), (g1)–(g3), (7.1)–(7.6) | correct. y_i is chosen after step j_i and before n_{i+1}. s_0 < ∞ depends on Φ, but the rules do not |
| (7.7) | correct. 1.3/4 ≤ ⅓ and ⅓ + ¼ ≤ 1; λ_i = −log(3M') − 2^{−i} → ∞ because M_i → 0 |
| Theorem 2(c) | correct |
| Addition: sup i·e_i < ∞ and ΣR_i = ∞ ⇒ (S) fails | correct. For large i we have s_i > 0 and λ_i ≥ 0. So (S) gives cosh(e_is_i) ≥ exp(s_i − s_{i−1}), that is, s_i ≤ s_{i−1} + f(e_is_i). By Lemma 3 of `BLIND-GH-2.md` with δ_i = 0 the numbers s_i are bounded. This contradicts s_i → ∞ |

The addition contains the second statement of Theorem 2(c) (e_i = c/(i+1), c ≤ 1). So the second half of the proof of (c) can be left out in the paper.
Result: **if sup i·e_i < ∞, then (S) holds if and only if ΣR_i < ∞.**

### 11.4 Special question: is there a contradiction with Theorem 7, Corollary 8, Theorem 4 or Carleson's theorem?

**No.** Here is a proof for all sequences, not only for examples.

*Step 1. (S) implies R_i ≤ Cτ_i for all large i.* If τ_i = ∞, this is trivial. Let Σe_m² < ∞. For large i we have s_i > 0, λ_i ≥ 0 and s_i ≤ s_{i−1} + f(e_is_i), as above. Since f(x) ≤ x, (1 − e_i)s_i ≤ s_{i−1}. So R_is_i does not increase, s_i ≤ C_1/R_i, and s_i ≤ 2s_{i−1}. Fix a large i, and let n > i be the first number with s_n > 2s_i. Then s_m ≤ 4s_i for i < m ≤ n. Since f(x) ≤ x²/2, we get 2s_i < s_n ≤ s_i + 8s_i²τ_i. So τ_i > 1/(8s_i) ≥ R_i/(8C_1).

*Step 2. Each condition for E ∈ U in the paper implies limsup R_i/τ_i = ∞.* Let j_i ≤ k < j_{i+1}. Then P_k ≤ R_i and η_k ≥ τ_i. Let i be so large that τ_i ≤ 1. Then
* Theorem 4(b): P_k log(1/η_k) ≤ R_i/τ_i;
* Theorem 7(a): h_k ≥ Σ_{j>k}a_j² ≥ η_k, so P_k/h_k ≤ R_i/τ_i. Corollary 8(a) and the first half of 8(b) are special cases;
* Theorem 7(b): P_k(η_k + ε̄_k)^{−1/2} ≤ R_iτ_i^{−1/2} ≤ R_i/τ_i.

By Step 1 (S) fails in all these cases. So Theorem 2(a) never says E ∉ U for a set that is in U by the paper. (This holds for all small steps, separated or not.)

*Step 3. Each condition for E ∉ U in the paper implies (S), if the sum of the small ε_j is finite.* (For "sufficiently separated steps" it is finite by (7.3).)
* Theorem 4(a): Σε_j² = ∞ means Σe_i² = ∞. Put s_{i_0} = 1, s_i = s_{i−1} + f(e_is_{i−1}/2), λ_i = s_i/2. Then arccosh(exp(s_i − s_{i−1})) = e_is_{i−1}/2 ≤ e_i(s_i − λ_i). And s_i → ∞, because each step adds at least f(e_i/2) ≥ ce_i². So (S) holds.
* Carleson: ΣP_k < ∞ gives ΣP_{j_i} < ∞, and P_{j_i} ≥ cR_i. So ΣR_i < ∞, and (S) holds by Theorem 2(c). The second half of Corollary 8(b) is a case of this.

So Theorem 2(b) never says E ∈ U for a set that is not in U by the paper.

*Step 4. Theorem A.* (A1) and ΣR_i = ∞ imply that (S) fails (the addition), so Theorem A does not contradict Theorem F and Theorem 2(a). By Step 3 (Σs_i < ∞ by (A3)) it does not contradict Theorem 4(a) and Carleson's theorem.

Test with examples (steps sufficiently separated):

| e_i for large i | Paper | Sparse theorems |
|---|---|---|
| β/i, 0 < β < ½ | U, by 7(b) | U (A, 2(b)) |
| β/i, ½ ≤ β ≤ 1 | no answer | U (A, 2(b)) |
| β/i, β > 1 | no answer, i^{−β}·i^{1/2} → 0 | not U (F, 2(a)) |
| 1/i + γ/(i log i), γ real | no answer | U for γ ≤ 1, not U for γ > 1 |
| 1/(i log i) | U, by 7(b) | U |
| i^{−α}, ½ < α < 1 | no answer | not U, ΣR_i < ∞ |
| i^{−1/2} or constant | not U, S_3 by 4(a) | not U, (S) holds |

There is no inner contradiction either: if one calls some more tiny steps "large", then (S) does not change. (Put s_m = s_{m−1} at the new places. In the other direction the new terms f(e_ms_m) have a finite sum if the new steps are small enough, for example e_m ≤ 2^{−m}R_m, and the rules may demand this; then λ_i → ∞ absorbs the sum.) The sum ΣR_i does change; see 10.4.

### 11.5 Small points for the printed text (no errors)

1. "Sufficiently separated": the rules may also depend on L_0 and on the sequence (e_m). In (a) the function Φ_{i−1} must be determined by the data; say that all auxiliary choices in Lemma 1 are made by a fixed rule.
2. In (S) the numbers s_i are needed for i ≥ i_0 − 1.
3. Before (2.2): 0 ≤ cot(s/2), not 0 < cot(s/2), because s = π is allowed.
4. Proof of (c): "x_i ≤ 4v_i² ≤ v_i/4" needs v_i ≤ 1/16. This is true for large i. (This part can be left out, see 11.3.)
5. **No explicit set outside U.** Theorem F and Theorem 2 do not say how large the distances must be. So for β > 1 the explicit set of Theorem H (ε_{2^i} = β/i, ε_j = 2^{−j} otherwise) is **not decided** by these texts. The paper must not say that it is outside U.

### 11.6 Optional: a simpler form of (S)

This is my own remark. (Note, 20:25 UTC: the first reader found the same independently, in a stronger form; see Lemma R in 11.9. Use that form.) The following are equivalent to (S), for e_i ∈ (0,½] and R_i → 0:

* (S') There are numbers s_i → ∞ with s_i ≤ s_{i−1} + log cosh(e_is_i) for all large i.
* (S'') For some i_0 and some start value s_{i_0} > 0 the sequence with s_i = s_{i−1} + log cosh(e_is_i), i > i_0, is unbounded.

Proof. (S) ⇒ (S') is in 11.3. (S') ⇒ (S): if Σe_i² = ∞, use Step 3 above. If Σe_i² < ∞, then e_i → 0. Put x_i = e_is_i and d(x) = 2x − arccosh(cosh²x). Then d(x) ≥ c·min(x,1) with some c > 0, because cosh²x < cosh 2x for x > 0, d(x)/x → 2 − √2 for x → 0 and d(x) → log 2 for x → ∞. The numbers 2s_i and λ_i = d(x_i)/e_i satisfy (S): exp(2(s_i − s_{i−1})^+) ≤ cosh²x_i, so the left side of (S) is ≤ 2x_i − d(x_i) = e_i(2s_i − λ_i); and λ_i ≥ c·min(s_i, 1/e_i) → ∞. (S'') ⇒ (S') is clear. (S') ⇒ (S''): x − f(e_ix) increases, so the solution of the recursion with the same start value is ≥ s_i. ∎

With (S') the link between the two files is short: (S') is the recursion of Lemma 3 with δ_i = 0.

### 11.7 Computations for Sections 10 and 11

They support the reading; they are not a part of it.

* `audit/gh2_check.py`, `gh2_check.txt`: constants; (g1)–(g3) on 10⁶ points; Lemma 1 of Section 10 on 3000 random functions, largest quotient |F|/bound = 0.86; ω and (5.4) in complete cells, largest quotients 0.55 and 0.11. No violation.
* `audit/f1_check.py`, `f1_check.txt`: constants; elementary inequalities; 40 irregular sequences (four types, up to i = 2^{900}): the recursion (S'') is unbounded exactly if ΣR_i < ∞, and then R_i/τ_i is bounded, as in Step 1.
* `audit/f1_onestep.py`, `f1_onestep.txt`: own test of Lemma 1 of Section 11 by FFT (2^{22} points; two pairs (e, Λ), δ from 0.01 to 0.08, Φ not symmetric). |β_ℓ|/(h|ℓ|) stays at 0.034 (e = 0.5, Λ = 4) and 0.083 (e = 0.2, Λ = 9) for N = 2^5,…,2^9. If the pattern is not continued into the old gaps, this quotient grows like N, from 0.14 to 2.8 and from 0.33 to 6.7. So the continuation is really needed, and the test sees the difficulty. max|Φ⁺| on F⁺ tends to ρ/A (0.01773 against 0.01767); Φ⁺(0) = 0; the changes far from F and at z_0 tend to 0 like 1/N.
  (Two earlier runs had a mistake in my test function, which was not adapted to F. It is corrected; the text was not concerned.)
* Checked by hand only: everything else, in particular Theorem 2(b).

### 11.8 Comparison with the first reader

I opened `AUDIT-F.md`, `AUDIT-GH.md` and `SUMMARY-FGH.md` at 20:10 UTC, after my verdict was written and sent.

* **The first reader (bc-d8bf68b0) checked other proofs:** the author's proofs in `THEOREM-F.md`, `THEOREM-G.md` and `THEOREM-H.md`. That reader had not seen the blind reconstructions. So the two reports together cover two different proofs of each of the statements F, G and H. (Correction, 20:25 UTC: the same reader has also audited the two blind files, in `AUDIT-SPARSE.md`; I had not known this file. So the proofs that will be printed, Theorem A, Lemma 1 with the Addendum, Theorem 2, have **two independent hostile audits**, with the same result. See 11.9.)
* The verdicts agree: F, G and H are valid. There is no contradiction with Theorem 4, Theorem 7 or Carleson's theorem (`AUDIT-F.md`, Section 4, item 1, has the estimate R_i ≤ Cτ_i for ΣR_i < ∞; Step 1 above has it for every sequence with (S)).
* Both of us found that sup i·e_i < ∞ cannot be dropped, and that the explicit set with β > 1 is not decided.
* `AUDIT-GH.md`, Section 5, item 2 proves by Abel summation that under sup i·e_i < ∞ the sum ΣR_i does not depend on which tiny steps are called large. I checked this argument; it is correct, and it agrees with the remark at the end of 11.4.
* `SUMMARY-FGH.md`, Section 4, has explicit thresholds for G as a claim without a written proof. **`BLIND-GH-2.md` proves them:** ν_i = ½exp(−8i/R_i), and n_i ≥ 2 the smallest integer with 2^{1−n_i} ≤ ν_i.
* A point that I had not listed: `BLIND-F-1.md` uses the letter e for the relative length of the gap and for Euler's number, for example in (2.5) and in Lemma 1. In the paper one of them must be changed (for example exp(·) for the exponential function).

### 11.9 `AUDIT-SPARSE.md`, II.5 (Lemma R, Consequence 2) and II.7 (shorter version)

Asked by the coordinator at 20:18 UTC. File: `AUDIT-SPARSE.md` of the first reader (bc-d8bf68b0), 213 lines, sha256 `fca7a9e79598dab751ea308aa4eebeebcbc9820f8bc046e9c6a172469c7e179b`; frozen copy `audit/frozen-sparse/AUDIT-SPARSE-frozen-2013.md`. I opened it after my verdicts in 10 and 11.

| No. | Text | Verdict |
|---|---|---|
| 1 | Lemma R | **VALID** |
| 2 | Consequence 2 | **VALID** |
| 3 | "Shorter version" in II.7, with the last remark | **VALID WITH FIXES.** The mathematics is exactly what is proved. The fixes are for the wording (below) |

**1. Lemma R, line by line.**

| Step | Result |
|---|---|
| x ↦ x − f(e_ix) is an increasing bijection of [0,∞) | correct. The derivative is 1 − e_i·tanh(e_ix) ≥ ½. So s_i exists, is unique, and s_i ≥ s_{i−1}. A solution is bounded or tends to ∞ |
| (i) ⇒ (ii) | correct. For large i: λ_i ≥ 0, s_i > 0, s_i ≥ λ_i. Then (S) gives s_i ≤ s_{i−1} + f(e_is_i), and the comparison is an induction |
| (ii) ⇒ (iii) | correct, δ_i = 0 |
| (iii) ⇒ (i), s_i − s_{i−1} ≤ 2f(x_i) + t_i | correct. s_i − s_{i−1} = 2(Y_i − Y_{i−1} − δ_i) + t_i |
| e_i(s_i − λ_i) = 2x_i − 2e_iΔ_i | correct. It is ≥ 0, so the positive part in (S) makes no trouble |
| 2f(x_i) + t_i ≤ f(2x_i − 2e_iΔ_i) | correct. f(2x) − 2f(x) = log(1 + tanh²x); the loss is ≤ 2e_iΔ_i·min(1, 2x_i). Case x_i ≥ 1: 0.45 − ¼ ≥ 1/5, here e_i ≤ ½ is used. Case x_i ≤ 1: 0.45x_i² − x_i²/5 ≥ x_i²/5, here Y_i ≥ 5 and Δ_i ≤ ¼ are used |
| λ_i → ∞, s_i → ∞ | correct. If Σmin(x_i²,1) < ∞, then Σf(x_i) < ∞ and Y_i is bounded |

R_i → 0 is not used. I also checked the inequality in the sixth line with interval arithmetic, and the whole construction for 300 random sequences with errors δ_i (`audit/lemmaR_check.py`, `lemmaR_check.txt`; all checks passed).

*Comparison with 11.6.* (S'') is (ii), and (S') is (iii) with δ_i = 0. Lemma R is stronger, because (iii) allows errors with a finite sum. Exactly this is needed for Consequence 2. The proof in II.5 also has no case distinction Σe_i² = ∞ or < ∞. So print Lemma R, not 11.6.

**2. Consequence 2: where the hypotheses are used in `BLIND-GH-2.md`.**

| Place | Hypotheses that are used |
|---|---|
| (4.1) Φ = 0 on E | R_i → 0, only for \|E\| = 0 |
| (4.2), (4.3), Lemma 1 | none |
| (5.1), (5.2) | none. (5.2) needs l'_i → 0, which is always true, and the continuity of Φ |
| q_i ≤ ¼ for i ≥ i_0, h_i < ½, m_i > 0 | (A3) and Φ ≠ 0 |
| (5.3) Jensen | (A3), only for Σs_i < ∞ (the product over the small steps is positive) |
| (5.4) Φ is almost real | R_i → 0, only for \|E\| = 0 |
| Proposition 2, estimate of ω | e_i ≤ ½ and q_{i+1} ≤ ¼, only for b ≤ 1 |
| Σδ_i < ∞ | (5.3), (A3) with A + 1 in place of A, R_{i+1} ≤ R_i ≤ 1 |
| Lemma 3 | (A1), R_i → 0, ΣR_i = ∞ |

So the answer to the question is:
* **(A1) is not used in Sections 4–6.**
* **ΣR_i = ∞ is not used in Sections 4–6.**
* R_i → 0, the first half of (A2), is used there, but only for |E| = 0.

Now let (A3) hold, R_i → 0 and E ∉ U. Then there is Φ ≠ 0 as in Section 4. (6.1) holds for all i > i_0, Σδ_i < ∞, and Y_i → ∞ by (5.2). This is (iii). By Lemma R the recursion has an unbounded solution. So Consequence 2 is proved.

*The explicit thresholds.* If j_i − j_{i−1} ≥ 2 + 8i/(R_i log 2) and ε_j ≤ ½·2^{j−j_i}·exp(−8i/R_i) for j_{i−1} < j < j_i, then s_i ≤ exp(−8i/R_i), and the terms in (A3) are ≤ exp(−(i−A)/R_i) ≤ exp(−(i−A)) for i ≥ A. This uses only R_i ≤ 1. So these thresholds are right for every sequence e_i ∈ (0,½].

*Theorem 2(b) is contained in this.* If (S) fails, all solutions are bounded by Lemma R, and E ∈ U under (A3). The thresholds are rules of the form "sufficiently separated" (N_i from n_i, and ε'_i = ν_i·2^{−(j_i−j_{i−1})}). So (7.1)–(7.7) and the proof of 2(b) need not be printed.

**3. The shorter version.** All three parts are proved.
* (1) is Consequence 2.
* (2) is Lemma R, (ii) ⇒ (i), and Theorem 2(a).
* (3), first half: Theorem 2(c) and Lemma R. There is a direct proof in two lines: f(x) ≥ x − log 2 gives (1 − a_i)s_i ≥ s_{i−1} − log 2, so R_is_i ≥ s_0 − log 2·Σ_{m≥0}R_m. With s_0 = 1 + log 2·Σ_{m≥0}R_m we get s_i ≥ 1/R_i → ∞.
* (3), converse: let a solution be unbounded. Since f(x) ≤ x, R_is_i does not increase, so R_i → 0. If ΣR_i = ∞, Lemma 3 with δ_i = 0 gives a contradiction.
* Start at i = 0: correct. s_i − f(a_is_i) ≥ (1 − a_i)s_i > 0, so a solution can be continued backwards.
* Last remark (R_i → 0 is not needed): correct. If R_i does not tend to 0, all solutions are bounded, because R_is_i ≤ s_0. Then (2) says nothing, and (3) is true. (A3) gives |E| > 0, and E ∈ U by Lemma `lem:positive`. This case is **not** covered by Sections 4–6, and J_E is defined in the paper only for null sets. So this lemma must be quoted, if the case is included.

Fixes:
* **F1.** "(A3)" contains the number s_i = 2^{1−(j_i−j_{i−1})} + Σε_j. In the theorem s_i is the solution of the recursion. One letter must be changed, and (A3) must be written out.
* **F2.** "Sufficiently separated" must be defined as in II.6, item 1: the rules may depend on L_0 and on the whole sequence (a_m).
* **F3.** In the paper a symmetric Cantor set "as in Theorem 4" has P_k → 0. By (A3) the product over the small steps is positive, so then R_i → 0 is automatic in (1). In (2) it follows from the unbounded solution. So the hypothesis R_i → 0 can be left out without any remark on |E| > 0.
* **F4.** The letters a_j are the majorant in Theorem 7(a). The writer's draft has δ_i for the large steps; this is good.

Exact text with these fixes (letters of the writer's draft; t_i is the solution, σ_i the separation number):

```latex
\begin{theorem}\label{thm:sparse}
Let $\delta_1,\delta_2,\dots\in(0,\frac12]$ and $R_i=\prod_{m\le i}(1-\delta_m)$. Consider the recursion
\begin{equation}\label{eq:rec}
t_i-\log\cosh(\delta_it_i)=t_{i-1}\quad(i\ge1),\qquad t_0>0.
\end{equation}
\begin{enumerate}
\item[(a)] Suppose that all solutions of \eqref{eq:rec} are bounded. Let $E$ be a symmetric Cantor set as in Theorem~\ref{thm:cantor} for which there are integers $0=j_0<j_1<j_2<\cdots$ with $\eps_{j_i}=\delta_i$ $(i\ge1)$ and
\[
\sum_i\sigma_i^{1/8}\exp(A/R_i)<\infty\ \text{ for every }A>0,\qquad\text{where }\ \sigma_i=2^{1-(j_i-j_{i-1})}+\sum_{j_{i-1}<j<j_i}\eps_j .
\]
Then $E\in U$.
\item[(b)] Suppose that \eqref{eq:rec} has an unbounded solution. Then $E\notin U$ for all symmetric Cantor sets $E$ with sufficiently separated steps $\delta_i$.
\item[(c)] If $\sum_iR_i<\infty$, then \eqref{eq:rec} has an unbounded solution. If $\sup_ii\delta_i<\infty$ and $\sum_iR_i=\infty$, then all solutions of \eqref{eq:rec} are bounded.
\end{enumerate}
\end{theorem}
The words in (b) mean: for given $L_0$ and $(\delta_m)$ there are rules that determine integers $N_i$ from $j_1,\dots,j_{i-1}$ and $\eps_1,\dots,\eps_{j_{i-1}}$, and numbers $\eps_i'>0$ from these data and $j_i$, such that $E\notin U$ if $\eps_{j_i}=\delta_i$, $j_i-j_{i-1}\ge N_i$ and $\eps_j\le\eps_i'$ for $j_{i-1}<j<j_i$ $(i\ge1,\ j_0=0)$. The condition in (a) is explicit; it holds if $j_i-j_{i-1}\ge2+8i/(R_i\log2)$ and $\eps_j\le\frac12\,2^{j-j_i}\exp(-8i/R_i)$ for $j_{i-1}<j<j_i$.
```

By (a) and (b): for sufficiently separated steps, E ∈ U if and only if all solutions of the recursion are bounded. Theorem A of `BLIND-GH-2.md` is (a) with (c). Theorem F is (b) with (c). So 4.1 and 4.3 of `BLIND-F-1.md` need not be printed either; only 4.2 (start) and 4.4 (limit) are used in the proof of (b).

**4. Optional: a shorter proof of what is needed from Lemma R.** This is my own. **Somebody else must check it** before it is printed; it has about ten lines. The theorem above does not need (i) ⇒ (ii). It needs only (iii) ⇒ (ii) for part (a) and (ii) ⇒ (i) for part (b). Both are shorter than (iii) ⇒ (i), and they have no numerical constants. In (b) of the lemma the inequality in (S) is even an equality.

```latex
\begin{lemma}\label{lem:rec}
Let $\delta_i\in(0,\frac12]$ and $f(x)=\log\cosh x$.
\begin{enumerate}
\item[(a)] Let $Y_i\ge0$, $\omega_i\ge0$, $Y_i\to\infty$, $\sum_i\omega_i<\infty$ and $Y_i\le Y_{i-1}+f(\delta_iY_i)+\omega_i$ for all large $i$. Then \eqref{eq:rec} has an unbounded solution.
\item[(b)] Let $(t_i)$ be an unbounded solution of \eqref{eq:rec}, $\lambda_i=\sum_{k\le i}\log(1+\tanh^2(\delta_kt_k))$ and $s_i=2t_i+\lambda_i$. Then $\cosh(2\delta_it_i)=\exp(s_i-s_{i-1})$ for $i\ge1$, and $\lambda_i\to\infty$.
\end{enumerate}
\end{lemma}
\begin{proof}
The function $x-f(\delta_ix)$ is increasing on $[0,\infty)$, and it is at least $(1-\delta_i)x$.

(a) Let $T_i=Y_i+\sum_{k>i}\omega_k$. For large $i$ we have $T_i-T_{i-1}=Y_i-Y_{i-1}-\omega_i\le f(\delta_iY_i)\le f(\delta_iT_i)$. Choose $i_0$ such that this holds for $i>i_0$ and $T_{i_0}>0$. Let $t_{i_0}=T_{i_0}$ and define $t_i$ for $i>i_0$ and for $0\le i<i_0$ by \eqref{eq:rec}; all $t_i$ are positive. By induction $T_i-f(\delta_iT_i)\le T_{i-1}\le t_{i-1}=t_i-f(\delta_it_i)$, so $T_i\le t_i$ for $i\ge i_0$. Hence $t_i\to\infty$.

(b) Since $\cosh2x=\cosh^2x\,(1+\tanh^2x)$, we have $f(2\delta_it_i)=2f(\delta_it_i)+\log(1+\tanh^2(\delta_it_i))=2(t_i-t_{i-1})+\lambda_i-\lambda_{i-1}=s_i-s_{i-1}$. Suppose that $(\lambda_i)$ is bounded. Then $\sum_i\tanh^2(\delta_it_i)<\infty$, so $\delta_it_i\to0$ and $\sum_i(\delta_it_i)^2<\infty$. As $f(x)\le x^2/2$, the sum of the differences $t_i-t_{i-1}=f(\delta_it_i)$ is finite, and $(t_i)$ is bounded, a contradiction.
\end{proof}
```

In the proof of Theorem 2(a) one then takes i_0 = 1, Λ_i = 2t_i = s_i − λ_i > 0 and ρ_i = exp(−s_i + Σ_{k≤i}2^{−k}). The line "By (S) Λ_i ≥ 0 and cosh(e_iΛ_i) ≥ exp(s_i − s_{i−1})" becomes an equality, the case Λ_i = 0 does not occur, and the rest stays word for word. Condition (S) and the function arccosh then do not appear in the paper at all. (Tests (5) and (6) in `lemmaR_check.py`: no violation.)

**5. The other parts of `AUDIT-SPARSE.md`, compared with 10 and 11.**
* Same verdicts: both blind files are complete and correct; the addition is right; (A1) cannot be omitted; the explicit set with β > 1 is not decided. The first reader's "minor fix" for "sufficiently separated" is my item 1 in 11.5.
* The formula n_i = 2 + ⌈8i/(R_i log 2)⌉ is right. The "Text that may be printed" in I.6 with its corollary is right (I checked j_i = 2^{i+1} and j_i = (i+1)³ again). The exact form of Remark 10(b) in I.6, item 4, is right. The proof that (A3) fails for ε_j = 1/(j+1) for every choice of (j_i) is right.
* One sentence in II.7 says too much: "Sequences that are not sparse, in particular ε_j = 1/(j+1), stay open." Theorem 7, Corollary 8 and Carleson's theorem decide many sequences that are not sparse. New: "Sequences that are not sparse are not covered by this; for ε_j = 1/(j+1) the question stays open."

## 12. Sentences on the open part, if the section "Sparse sequences" is printed

**Final version (20:55 UTC): the result is in 12.4.** I wrote 12.1–12.3 at 20:15 UTC, before the section was printed, for the paper version `68c9d0e1de22…` (19:23 UTC) and for `sheet-U.tex` `b3bf8835f41f…` (19:44 UTC). They are unchanged. "Theorem S" stands for the new theorem(s) on sparse sequences; these are now Theorem 60 and Corollaries 62 and 63 in Section 14.

### 12.1 What stays true

1. "We do not decide the case β = 1" (abstract and after Corollary 8). This is about ε_j = β/(j+1) for **all** large j. The sparse theorems do not concern it.
2. "If ε_j = O(1/j), these are exactly the sets for which kP_k is bounded and ΣP_k = ∞" (Section 1, list of open cases; the same in the paragraph after Corollary 8). This stays true, because (A3) never holds for such a set; so neither Theorem A nor part (a) of the theorem in 11.9 applies to it. Proof: let kP_k ≤ C. By (A3) Σs_i < ∞, so P_{j_i} ≥ cR_i, and R_i ≤ C'/j_i. By (A3) with A = C' the numbers s_i^{1/8}exp(j_i) tend to 0. But s_i ≥ 2^{1−(j_i−j_{i−1})} ≥ 2^{−j_i}, so s_i^{1/8}exp(j_i) ≥ exp(0.9j_i). This is a contradiction. Theorem F and Theorem 2 do not concern such a set either: "sufficiently separated" may contain the demand j_i ≥ 2^i, and then e_i = O(1/j_i) would give Σe_i < ∞, but R_i → 0.
3. "A null set in U is not in S_3, and it is not a Beurling–Carleson set; together these conditions are not sufficient." True. Theorem F gives new examples, now among the symmetric Cantor sets.

### 12.2 What must be changed

**(a) Paper, Section 1, list of the open cases, third item.**

Old: `\item symmetric Cantor sets with $\sum_j\eps_j^2<\infty$ and $\sum_kP_k=\infty$ that satisfy neither condition of Theorem~\ref{thm:cantorU} (they are not in $S_3$ by Theorem~\ref{thm:cantor}(a)). If $\eps_j=O(1/j)$, these are exactly the sets for which $kP_k$ is bounded and $\sum_kP_k=\infty$, for example $\eps_j=1/(j+1)$.`

This becomes wrong: Theorem F decides some of these sets (E ∉ U).

New: `\item symmetric Cantor sets with $\sum_j\eps_j^2<\infty$ and $\sum_kP_k=\infty$ that are decided neither by Theorem~\ref{thm:cantorU} nor by Theorem~S (they are not in $S_3$ by Theorem~\ref{thm:cantor}(a)). By Theorem~S these two conditions alone do not imply $E\in U$. If $\eps_j=O(1/j)$, the undecided sets are exactly those for which $kP_k$ is bounded and $\sum_kP_k=\infty$, for example $\eps_j=1/(j+1)$.`

**(b) Paper, paragraph after Corollary 8, irregular example.** It is right for 0 < β < ½, but it is no longer the whole truth. Add at the end, after `so $\sum_ja_j^2=\infty$.`:

`If $\frac12\le\beta\le1$ (and $i\ge2$ instead of $i\ge1$), then Theorem~\ref{thm:cantorU} does not apply, but $E\in U$ by Theorem~S.`

**(c) Paper, before Theorem 7.** Old: `The last theorem is about symmetric Cantor sets in $U$.` "Last" is wrong if another theorem follows.

**(d) Paper, Section 1, "As far as we know, … are new".** Theorem S must be added to the list.

**(e) Sheet, "What remains".**

Old: `and for a symmetric Cantor set of length zero with \(\sum_j\varepsilon_j^2<\infty\) and \(\sum_kP_k=\infty\) to which none of the sufficient conditions in (5), in (6) and in Theorem~7 of the paper named there applies, for example \(\varepsilon_j=1/(j+1)\).`

New: `and for a symmetric Cantor set of length zero with \(\sum_j\varepsilon_j^2<\infty\) and \(\sum_kP_k=\infty\) that is not decided by (5), by (6) or by Theorem~7 and the section on sparse sequences of the paper named there, for example \(\varepsilon_j=1/(j+1)\). (These two conditions alone do not imply \(E\in U\).)`

**(f) This report, 6.4.** The last line on irregular sequences ("For β ≥ ½ it is open") and the last row of the table are out of date. See the note there.

### 12.3 What must not be written

* That the explicit set ε_{2^i} = β/i, ε_j = 2^{−j} otherwise, is outside U for β > 1. This is not proved. (It is proved for the same e_i and steps that are sufficiently separated.)
* That the thresholds are explicit in both directions. They are explicit only for E ∈ U (condition (A3), 11.9), not for E ∉ U.
* That for sparse sequences ΣR_i = ∞ is equivalent to E ∈ U. This needs sup i·e_i < ∞ (see 10.4), and for E ∉ U it needs "sufficiently separated".
* That in Theorem 7(a) the condition on limsup cannot be replaced by ΣP_k = ∞. The new sets outside U do not show this, because they have no majorant (a_j) with Σa_j² < ∞. (This is fix F3 in `AUDIT-F.md`.) For Theorem 4(b) and Theorem 7(b) the sentence is right.

### 12.4 Final state, for the printed Section 14

Paper `ef7205b347cd…`, sheet `sheet-US.tex` `3bf5de6e8e05…` (20:32 UTC).

| Point | What is printed now | Result |
|---|---|---|
| 12.1, items 1–3 | "We do not decide the case β = 1" (abstract, l. 195); the sentence on ε_j = O(1/j) (l. 195, 223); "together they are not sufficient" (l. 219) | still true. Item 2 is now Remark 64(iii), with a proof |
| 12.2(a), list of the open cases | the old item is kept (l. 223), with a new sentence after it (l. 224): "Section 14 answers the question for many sets with sparse large steps, but it gives nothing new if ε_j = O(1/j), see Remark 64(iii)." Before the list (l. 219): "This is so for symmetric Cantor sets, too, see Corollary 63." | **right.** The list begins with "we cannot decide in general", so the old item is not wrong. My new text is not needed |
| 12.2(b), irregular example | l. 196: for ½ ≤ β < 1 | right |
| 12.2(c), (d) | l. 173 "The next theorem"; l. 216 "The same is true for the results of Section 14." | done |
| 12.2(e), sheet, "What remains" | my text, word for word | **right.** A shorter form that names item (7) is S2 in 13.6 |
| 12.2(f), this report, 6.4 | note of 20:15 UTC | done |
| 12.3, what must not be written | none of these sentences is in the paper or on the sheet | right |

**Answer to the question which sentence on the open part is right.** In the paper: the third item of the list in Section 1 together with the sentence after it (l. 223–224). On the sheet: the sentence of version 3, "a symmetric Cantor set of length zero with Σε_j² < ∞ and ΣP_k = ∞ that is not decided by (5), by (6) or by Theorem 7 and the section on sparse sequences of the paper named there, for example ε_j = 1/(j+1). (These two conditions alone do not imply E ∈ U.)" The sentence on the sheet that is installed now ("to which none of the sufficient conditions in (5), in (6) and in Theorem 7 … applies") must be replaced at the moment at which (7) is added: some of these sets are decided by (7), in both directions.

One sentence about open cases in the printed Section 14 is false: Remark 64(iv), see 13.3.

# Fifth part (22 December 2026, 20:30 UTC and later): Section 14 of the paper, "Symmetric Cantor sets with sparse large steps"

## 13. The printed Section 14

### 13.1 File

`/home/ubuntu/work/p128-paper/v8-s3/read-S-1/p128-null-sets-uniqueness-harmonic-functions.tex`, 2160 lines, sha256 `ef7205b347cdd868e22793710674eb9e530e9ab01ff295afb34a935613faa51f`; PDF `b01dfb73479d…`, 54 pages. My copy: `/home/ubuntu/work/audit-p128U/readS1/paper-ef7205b3.tex`. Section 14 is l. 1827–2102. The letters here are those of the paper: δ_i (large steps), τ_i (separation), T_i (solution of the recursion (14.3)), f(x) = log cosh x.

### 13.2 The five places that are not in the audited files

| Place | Result |
|---|---|
| 1. "Numbers", l. 2074–2085 | **VALID.** Derived again: u_i ∈ (0,½); f(x) ≤ xf'(x) gives T_i(1 − u_i) ≤ T_{i−1}; so Π(1 − u_m)^{−1} ≥ T_i/T_0 → ∞, Σu_i = ∞ and μ_i → ∞. μ_i − μ_{i−1} = ½u_iμ_i. The tangent of f at δ_iT_i, taken at δ_iM_i = δ_iT_i + ½δ_iμ_i, gives t_i − t_{i−1} < f(δ_iM_i), strictly because ½δ_iμ_i > 0. So δ'_i exists, ρ_{i−1}/Q_i < ρ_i and ν_i > 0. ρ_i cosh M_i ≤ e^{−μ_i/2} → 0. This replaces (S) and Lemma R completely for part (b) |
| 2. End of the proof of (a), l. 1991–1995 | **VALID.** Σγ_i < ∞ by the hypothesis with A + 1. t_i − t_{i−1} = Y_i − Y_{i−1} − γ_i ≤ f(δ_iY_i) ≤ f(δ_it_i). T_{i−1} = T_i − f(δ_iT_i) ≥ (1 − δ_i)T_i > 0 for the first terms. Comparison by induction. Only δ_i ≤ ½, R_i → 0 (for \|E\| = 0) and the condition on τ_i are used |
| 3. Proposition 61(a), l. 1876, and (b), l. 1878–1891 | **VALID.** (a) R_iT_i ≥ T − log 2·ΣR_m, and R_i → 0. (b) is Lemma 3 of `BLIND-GH-2.md` with δ_i = 0. All constants checked: aC_0² ≤ 1/8, (1 + 1/(4i))(i − 1) ≤ i, min(x_i,1) ≥ min(a,1/C_0)·iδ_i |
| 4. Step 5 of the one-step lemma, l. 2063–2067 | **VALID.** \|σ_ℓ\| ≤ Ch² and ψ_ℓ ≤ C/h give ‖b_1‖ ≤ Ch; \|ψ'_ℓ\| ≤ C/h² gives ‖b'_1‖ ≤ C. (14.11) with s = h gives ‖b̃_1‖ ≤ Ch(1 + log(π/h)) → 0. (14.11) itself holds even with the factor 2/π. This is shorter than Claim 3 of the blind file and has the same size |
| 5a. "By a fixed rule", l. 2095 | **VALID.** The rule for the solution can be: T is the smallest integer for which (T_i) is unbounded (by comparison all larger initial values are then possible, too). F⁺ is given by an explicit formula |
| 5b. Remark 64(ii), l. 1918 | **VALID.** R_i ≥ c/log²(i+1), and T_{2^m} ≥ the m-th term of the other solution, by induction with the monotonicity of x − f(δx) |
| 5c. Remark 64(iii), l. 1920 | **VALID.** Same proof as in 12.1, item 2. (1 − j_i)·(log 2)/8 + j_i → ∞ is the contradiction |

Tests: `audit/s14_check.py`, `s14_check.txt`. All checks passed. (The first run had wrong "BAD" lines, because tanh was rounded to 1 in my test; the text was not concerned.)

### 13.3 One false sentence: Remark 64(iv), l. 1922

"If β > 1, we do not know whether the sets in Corollary 62 are in U." This is false for k_i = i³ and β > 3. Then P_k is comparable to i^{−β} for i³ ≤ k < (i+1)³, so ΣP_k is comparable to Σi^{2−β} < ∞. So E is a Beurling–Carleson set and E ∉ U by Carleson's theorem. For k_i = 2^i the sum ΣP_k is infinite for every β, and for k_i = i³ it is infinite exactly for β ≤ 3; there the sentence is right. The final new text is E1 in 13.6. (The new text in my message of 20:38 UTC was right, too, but "k_i = 2^i or 1 < β ≤ 3" was not precise.)

### 13.4 Section 14 line by line

Read twice: once from the LaTeX source, once from the pages 44–51 of the PDF. "Correct" means that I derived the statement myself.

| Place | Result |
|---|---|
| Set-up, l. 1831–1845 | correct. x − f(δx) has the derivative 1 − δ·tanh(δx) > ½; the solution exists, is unique and increases |
| Theorem 60, l. 1847–1853 | (a) and (b) say what is proved. R_i → 0 gives \|E\| = 0. The meaning of "far enough apart" in (b) is defined, with L_0 and the whole sequence (δ_m) (my fix F2) |
| (14.4), l. 1855–1859 | correct. τ_i ≤ ½e^{−8i/R_i} + ½e^{−8i/R_i}. The "if and only if" follows from (a) with (14.4) and from (b) |
| Meaning of the recursion, l. 1861 | correct as a heuristic text |
| Proposition 61, l. 1865–1892 | valid, see 13.2. The two cases in (b) are complementary |
| Example δ_i = min(½, β/i), l. 1873 | correct; wording E2 |
| Corollary 62, l. 1893–1905 | valid. (i_1 − 1)/(i_1 + i − 1) ≥ 1/(i_1 + i) needs i_1 ≥ 2. k_i − k_{i−1} ≥ i² and k_{i−1} ≥ i² hold for i ≥ 7 in both cases |
| Corollary 63, l. 1907–1913 | valid. R_i = 6/((i+2)(i+3)); ½(i+2)²R_{i−1} = 3(i+2)/(i+1) ≥ 3; Σε_j ≤ ½ over the small steps gives P_k ≥ ½R_{i−1} |
| Remark 64(i)–(iii) | correct. (i) says rightly that Theorem 7(a) is not concerned |
| Remark 64(iv) | **false for k_i = i³, β > 3**, see 13.3 |
| (14.5)–(14.7), l. 1928–1935 | correct. The new short proof of (14.7), u² ≤ sinh²u ≤ sinh u·\|sin v\| = \|Im ζ\|, is right |
| Lemma 65, l. 1937–1945 | valid. g ∘ (F/m) is subharmonic, and the bound on the boundary is a bounded Borel function |
| (14.8), (14.9), l. 1950–1960 | correct. With h = 1 − r and r ≥ ½: p_r ≤ 2/h, and 4r·sin²(s/2) ≥ 2s²/π² |
| (1), (2), (3), l. 1967–1974 | correct. (2): Jensen for Ψ, and r^{−k} ≤ 2^k. (3): π + (2/π)/4 = 3.31 ≤ 4. In (3) \|E\| = 0 and ∫_ℓ Im Φ = 0 are used |
| (14.10) and the estimate of ω, l. 1976–1989 | correct. ½h_{i−1} ≤ h' ≤ h_{i−1}; the three sets cover T ∖ Ê_i; b ≤ ½ + ½; π + (6/π)/4 = 3.62 < 4 |
| End of the proof of (a), l. 1991–1995 | valid, see 13.2 |
| (14.11), l. 2001–2004 | correct, even with the factor 2/π |
| Lemma 66, l. 2007–2070 | **valid.** Fixed objects: finitely many old gaps, so v and d exist. Step 1: (14.15) is an integration by parts with a primitive of size ≤ h; the symmetry about c_k needs that the pattern goes on into the old gaps (X_d), and it does. Step 2: the bumps lie in the new gaps; the limit is taken for fixed n. Step 3: Im cosh(x + iy) = sinh x·sin y. Step 4: Σσ_ℓ = 0, because Im(FG) = 0 on the small gaps and on E_{j+n+1}. Step 5: see 13.2. The order of the choices (d, then n, then the ε_j) is right |
| "Numbers", l. 2074–2085 | valid, see 13.2 |
| Construction and limit, l. 2087–2102 | valid. ν_i > 0 by (14.20); Σν_i ≤ ½\|Φ_0(z_0)\|; λ_i → 0. The case distinction with the first and the last bad step is right. Uniform convergence on T gives it on the closed disc |

*Compared with the two proofs in the blind files.* Nothing is lost by the shorter form. (A1) and ΣR_i = ∞ are not used in part (a). Condition (S), the function arccosh and Lemma R are not needed.

### 13.5 The switched passages, the references, the tests

*The list of the changes is complete.* I made the comparison with the installed version (`papers/…tex`, sha256 `2c5d4f5c024f…`) myself; it is equal to `diff-from-installed.txt`. No theorem number before Section 14 changes. There are no undefined references and no missing or unused entries in the list of references.

| Place | Result |
|---|---|
| l. 55 (abstract) | right. "Sufficiently far apart" and "sufficiently small" are said |
| l. 173 | right ("next" for "last", my 12.2(c)) |
| l. 196 | right. For ½ ≤ β < 1 neither part of Theorem 7 applies, and Corollary 62 does. β = 1 is left out rightly, because ε_2 = β < 1 |
| l. 198 | right. It says that the bounds for E ∉ U are not explicit, and that ε_j = 1/(j+1) is not concerned |
| l. 216, 219, 224 | right, see 12 |
| l. 237 | right as an idea of the proof. m_{i−1} ≤ m_i^{1−δ_i} is what harmonic measure gives |
| l. 2117, 2121 | right, as far as I can see it (one addition in 13.8). I checked: what the four agents had seen (from the headers of the four blind files), which proofs are used, that the fifth and the seventh agent audited both files, and that I found the form with the recursion on my own (11.6). I cannot check who found what in the work of the first agent |
| l. 36, 2122 | the open gate must be removed (E5) |

*References.* The data of [DS38], [He44] and [Os86] agree with Crossref, and [Os86] also with mathnet.ru. (I did not check the volume, number and pages of the Russian original of [Os86].) The sentence "The same gain occurs in a theorem of Duffin and Schaeffer" is right: Theorem 2 of [DS38] says \|f(x+iy)\| ≤ cosh(λy) for entire functions of exponential type λ that are real on the real axis and bounded by 1 there. I read a part of the scanned text, and Boas (Math. Scand. 4 (1956), 29–32) quotes the theorem in this form. [He44] is about analytic functions in a disc that are bounded by M and, in a smaller disc, by m; its extremal functions are finite Blaschke products up to a factor. [Os86] is about the same problem with a segment in place of the smaller disc. "Related extremal problems" is right. (ams.org refused my requests; I read these texts through a search service.)

*Tests* (they support the reading; they are not a part of it):
* `audit/s14_check.py`, `s14_check.txt`: the numbers u_i, μ_i, M_i, ρ_i for 120 sequences of six types; (14.11); the correction b_1 with the worst signs; Remark 64(ii); Corollary 62; ΣP_k for k_i = i³; constants. All passed.
* `audit/s14_step.py`, `s14_step.txt`: the printed Lemma 66 from beginning to end by FFT (2^{22} points; j = 1; F not symmetric; M = 4 and 9; d = 0.02 and 0.005; n = 6,…,9), with the printed correction. max\|F⁺\| − ρ/Q, the change far from E_j and the change at z_0 tend to 0; \|σ_ℓ\|/h² ≤ 0.06 on the new gaps; ‖b̃_1‖/(h(1 + log(π/h))) ≤ 0.054; the quotient in (14.17) is ≤ 0.24 with \|χ̃\| up to 1.09; Im F⁺ = 0 on E_{j+n+1} and on the small gaps. The bound in (ii) near E_j holds.
* Both scripts had a mistake in the test in the first run; the text was not concerned. In the second script the quotient in (14.17) grew with n, because the centres were rounded and because my small ε_j were 10^{−3}·2^{−n}. With ε_j ≤ 10^{−3}h² it does not grow. So the words "depending on n" in Lemma 66 are really used.

### 13.6 Exact texts

All texts are also in `audit/s14_fixes.py`. The script checks that every old text occurs exactly once. I applied it to copies in my own folder: the paper compiles to 54 pages and the sheet to 5 pages, without warnings and without overfull boxes.

**Must be changed in the paper**

**E1.** Remark 64(iv), l. 1922.

Old:

```latex
(iv) If $\beta>1$, we do not know whether the sets in Corollary~\ref{cor:sparseU} are in $U$, because the bounds in Theorem~\ref{thm:sparse}(b) are not explicit.
```

New:

```latex
(iv) Now let $\beta>1$ in Corollary~\ref{cor:sparseU}. If $k_i=i^3$ and $\beta>3$, then $P_k$ is comparable to $i^{-\beta}$ for $i^3\le k<(i+1)^3$, so $\sum_kP_k<\infty$, and $E\notin U$ by Carleson's theorem. If $k_i=2^i$, or if $k_i=i^3$ and $1<\beta\le3$, then $\sum_kP_k=\infty$, and we do not know whether $E\in U$, because the bounds in Theorem~\ref{thm:sparse}(b) are not explicit.
```

**E5.** Remove the macro (l. 36) and replace the open gate (l. 2122) by the sentence for the provenance.

Old (l. 36, the whole line): `\newcommand{\gate}[1]{\textbf{[\,#1\,]}}`. New: nothing.

Old:

```latex
\gate{Open: the fifth and the seventh agent compare Section~\ref{sec:sparse} in its present wording with the proofs that they have checked.}
```

New:

```latex
The fifth agent then read Section~\ref{sec:sparse} and the new passages on it in the abstract and in the introduction line by line; it found no error in the proofs, including the arguments that are not in the two proofs it had checked before, and one wrong sentence, in Remark~\ref{rem:sparse}(iv), which is corrected here.
```

The sentence is true for the version `ef7205b3` with the changes E1–E4. If the seventh agent comes to the same result, write "The fifth and the seventh agent then read … it had checked → they had checked".

**Should be changed (wording)**

**E2.** l. 1873. Without the change the sentence seems to contradict (iv): it holds only for steps that are far enough apart.

Old:

```latex
So $E\in U$ if $\beta\le1$, and $E\notin U$ if $\beta>1$.
```

New:

```latex
So for such sets we have $E\in U$ if $\beta\le1$, and $E\notin U$ if $\beta>1$.
```

**E3.** l. 1999. χ is equal to δ', not to 0, away from E_{j_{i−1}}; this is why the factor is close to 1 there. And the factor is not always small: if δ_iT_i is small, it is close to 1.

Old:

```latex
Here $\chi$ is a sum of bumps, one in each gap of generation $j_i$, and $\delta'$ is a little smaller than $\delta_i$. This factor is close to $1$ away from $E_{j_{i-1}}$. On $E_{j_{i-1}}$ it is real and small outside the gaps of generation $j_i$, also in the gaps of the small steps.
```

New:

```latex
Here $\delta'$ is a little smaller than $\delta_i$. On $E_{j_{i-1}}$ the function $\chi$ is a sum of bumps, one in each gap of generation $j_i$, and away from $E_{j_{i-1}}$ it is equal to $\delta'$. So the factor is close to $1$ away from $E_{j_{i-1}}$. On $E_{j_{i-1}}$ outside the gaps of generation $j_i$, and so also in the gaps of the small steps, it is real and at most $1/\cosh(\delta'M)$ in absolute value.
```

**Optional**

**E4.** l. 2095. The rule must also fix the solution (T_i).

Old:

```latex
We make all choices in this construction and in the proof of the lemma by a fixed rule.
```

New:

```latex
We make all choices in this construction and in the proof of the lemma by a fixed rule. (For example, $T$ is the smallest positive integer for which the solution of \eqref{eq:Srec} is unbounded; there is one, because the solutions increase with $T$.)
```

**Sheet, version of 20:32 UTC** (`sheet-US.tex`, `3bf5de6e8e05…`; the same text is in `SHEET-TEXT-3.md`, Part 2)

Item (7), the idea of the proof, the credit, the two yaml texts and "What remains" are right. I compared each clause with Section 14.

**S1.** Must be changed: last clause of "State of the checks".

Old:

```latex
the section of the paper, where the proofs are shorter, has not been compared with them yet.
```

New:

```latex
one of these two agents then read the section of the paper, where the proofs are shorter and in part different, line by line, and found no error in the proofs.
```

If both agents have read the section: `both agents then read the section of the paper, where the proofs are shorter and in part different, line by line, and found no error in the proofs.`

**S2.** Optional: "What remains". Item (7) is now on the sheet, so it can be named.

Old:

```latex
that is not decided by (5), by (6) or by Theorem~7 and the section on sparse sequences of the paper named there, for example
```

New:

```latex
that is not decided by (5), (6) or (7), or by Theorem~7 or Section~14 of the paper named there, for example
```

### 13.7 Verdict on Section 14

**VALID. No error and no gap in the proofs** of Theorem 60, Proposition 61, Corollaries 62 and 63, Lemmas 65 and 66, and Remark 64(i)–(iii). One sentence, Remark 64(iv), is false in a part of its range and must be changed (E1). With E1 and E5 the section can be installed from my side.

What I have read: all of Section 14 (l. 1827–2102), twice, and all other changed lines of the paper. What I have not done: I did not read the other sections of the paper again for this part, except the statements that Section 14 quotes (Lemma 9, (2.1), (2.3), Sections 8.1 and 8.3, Theorems 4 and 7, Corollary 8, Example 23, Remark `rem:Ucarl`). When I wrote 13.1–13.7, I had not seen the report of the seventh agent on the printed section (see 13.8).

### 13.8 Comparison with the report of the seventh agent, and the final text

*Order.* My verdict and all texts in 13.6 were in this file at 20:49 UTC (sha256 `18938d227473…`), and Section 12 was final at 20:52 UTC (`4d4e4e0dc009…`). Only then did I read Part III of `AUDIT-SPARSE.md`. (At 20:51 UTC a search for another word showed me five lines of it by accident. They changed nothing.) So the two readings are independent.

*Result.* Both reports say: valid, no error in the proofs. They agree on all five places of 13.2 and on every step.

*One difference.* The other report marks Remark 64(iv) as "OK" and says that only the gate must be changed. This is an oversight. For ε_{i³} = β/i we have about 3i² numbers P_k of size i^{−β}, so ΣP_k < ∞ for β > 3, and then E ∉ U by Carleson's theorem. So E1 is necessary.

*The changes that only the seventh agent asked for.* I checked them; all are right, and I agree with them:
* R1 is my E3 in other words.
* R2 (l. 2121): the paper must say that the hint contained the main ideas. This is a good point, and I had missed it. The hint in the header of `BLIND-GH-2.md` names the comparison of m_{i−1} and m_i, "Φ is almost REAL", the gain, and the recursion. The hint for E ∉ U is not printed in `BLIND-F-2.md`, but its author says in Section 8 what was used from it: Φ_i real and very small on the arcs, and factors close to the extremal function of the two-constants theorem.
* O1 (l. 1839), O2 (l. 1918: Σδ_i² = Σ4/(m+3)² + Σ16^{−i} < ∞ is right), O3 (l. 2042), O4 (Theorem 2 of [DS38] is the right number).
* The page numbers of the Russian original of [Os86], which I did not check, were confirmed there by Math-Net.Ru.

*The final text of the writer.* `v8-s3/final-S/…tex`, sha256 `1d15494872c869bdea71410dcb51c2a75be7232ae9d2ab45fe330b92f0ca4e9f` (20:53 UTC). I compared it with the version that I had read, `ef7205b3…`. It differs in 13 lines: 36, 198, 1839, 1851, 1873, 1918, 1922, 1946, 1999, 2042, 2095, 2121, 2122 (old numbers). These are E1–E5, R1, R2, O1–O4, the word "positive" in Theorem 60(b), and in l. 198 "the theorem gives explicit conditions …, for E ∉ U it does not" for "there are … there are not". I read each of these lines. **All are right, and nothing of 13.6 is missing.** My own run gives 54 pages without warnings and the same text as the PDF of the writer.

The sentence for the provenance (l. 2121 in the new file) is now:

```latex
The fifth and the seventh agent then read Section~\ref{sec:sparse} and the passages on it in the abstract and in the introduction line by line, independently of each other. They also checked the arguments that are not in the two proofs that they had checked before, and they found no error in the proofs. The fifth agent found one wrong sentence, in Remark~\ref{rem:sparse}(iv). It is corrected here, and the changes of the wording that the two agents asked for are made.
```

This is true for my part.

*The final sheet.* `sheet3/sheet-US.tex`, sha256 `f9f44f1928a4937536ddd04f79be13451d3f86b2d15841bb65f75995df357c36`, and `SHEET-TEXT-3.md`, `5ccb75f8c0bc…` (20:53 UTC). S1 and S2 are made. The hint is described ("which names the main ideas"). I read all differences from the version of 20:32 UTC. They are right.

**Final verdict: Section 14 in the version `1d15494872c8…` is valid. From my side the paper and the sheet can be installed as they are.** This is the opinion of an AI agent; no human has checked it.

`audit/s14_merged.py` is my own merged list of the changes of both auditors. It is only a record: the writer's final text is the one to use.
