# Hostile audit of P128, class U: Theorem E and Theorem D (symmetric Cantor sets)

Auditor: hostile referee (audit agent). 22 December 2026. **State of this file: FIRST VERDICT (17:50 UTC); literature check and one numerical experiment still to come.**

Files audited (both frozen, in `audit/`):
- (E) `THEOREM-E-frozen-1735.md`, sha256 `b7913e17888d46c40888ad7d5fbce3a09b9c0681c16933ed71eae7d0da002c78`;
- (D) `CONSTRUCTOR-D-frozen-1735.md`, sha256 `2aebe89ccdc02ad00e5c5dd1553f4ae63b356526c2b14de6c84c177f6b60096a`.

Both use "the paper" `papers/p128-null-sets-uniqueness-harmonic-functions.tex`, sha256 `ca6efcbc65f7ea795dc391b54a55f625681310196ae02c8161a2f59d67e32da9`
(lem:reform, lem:positive, lem:balanced, thm:cantor, (eq:twelve), Section ss:BC). I hashed the three files; the hashes agree with the instruction.
Before this first verdict I read no other file of the folder `scout-analysis`.

**First verdict. Theorem E and its Corollary: VALID WITH MINOR FIXES. Theorem D and its Corollary: VALID WITH MINOR FIXES. I found no gap and no error in either proof.**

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

I derived every step again with pencil and paper, twice. "OK" means: I have a proof of the step as it is stated, with the stated constant. The numbers in brackets [1]–[12] are the points of my instruction.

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

## 4. Computations rerun

1. `audit/constants_check.py`, output `audit/constants_check.txt` (interval arithmetic): every numerical inequality of both proofs. No violation.
2. `audit/groups_own.py`, output `audit/groups_own.txt`: own program for Section 2 of E, written before I opened the author's program. All 2^J gaps are listed (J = 16, 17; up to 131072 gaps), all chains are built, with a short arc T∖E_0 (the delicate case for F1). Six parameter sets.
   Lemma 1(a), (b), (c) and Lemma 2(a), (b) hold in all runs that satisfy the side conditions; each gap outside 𝒢^{(k)} is connected with exactly one root; smallest distance in Lemma 2(a) 0.21L_{j−1} (claimed 0.04L_{j−1}); largest value of the constant C_1 is 1.1, and it does not grow with the generation.
   (In the last run Ac_0 = 0.12, which violates 50Ac_0 ≤ ½; there the length in Lemma 1(b) is 1.06 times the claimed bound. This is not a counterexample.)
3. Numerical experiment for finite Cantor sets: to come.

## 5. Literature check

To come.

## 6. Verdict (first)

- **Theorem E and Corollary: VALID WITH MINOR FIXES (F1; F3 optional).**
- **Theorem D and Corollary: VALID WITH MINOR FIXES (F1; F2 optional).**
- Label: partial results; the question of the sheet stays open.
