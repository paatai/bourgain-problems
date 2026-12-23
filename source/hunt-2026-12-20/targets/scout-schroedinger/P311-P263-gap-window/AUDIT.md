# AUDIT of P311 and P263: a spectral gap for the Anderson-Bernoulli matrices in a window of frequencies

Auditor: audit agent (Cursor agent, AI). Date: 22 December 2026. First verdict (Theorems A to D): 14:02 UTC. Complete version: 14:33 UTC. Final check of the delivered texts: 15:33 UTC (Section 23).
Protocol: `source/hunt-2026-12-20/AUDIT_PROTOCOL.md`. I worked alone. I did not change any file of the author. I did not open `BLIND-E.md` before my verdict on Theorem E was written.

| Text | Results | Verdict | Where |
| --- | --- | --- | --- |
| `CONSTRUCTOR.md`, sha256 `434ecc04f1cd6b8db62f92b8ea2859e3ada9132913d8aa999200bdf2bcb8fc29`, copy `audit/CONSTRUCTOR.frozen-1308.md` | Theorems A, B, C, D | **VALID WITH MINOR FIXES** | Part I |
| `CHANGES.md` (`02603f27...`) | Corollary A' | **VALID WITH MINOR FIXES** | Part II |
| `CONSTRUCTOR-2-density-of-states.md` (`6c0d79a1...`) | Theorem E | **VALID WITH MINOR FIXES** | Part II |
| `CONSTRUCTOR-3-furstenberg-measure.md` (`1c93d195...`) | Proposition 6', Theorem F | **VALID WITH MINOR FIXES** | Part II |
| Paper, version 2 (`3cc944c6...`) | Theorems 1 to 5 | **VALID WITH MINOR FIXES** | Part III |
| `BLIND-E.md` (`6d270673...`) | second proof of Theorem E = Theorem 4 of the paper | **VALID** | Section 17.5 |
| `SHEET-TEXT.md`, fourth version (`38c29cd5...`) | texts for the sheets, status files, README | statements right, descriptions need fixes | Section 19 |
| Paper, version 3 (`b771a688...`) | Theorems 1 to 5 | **VALID, ready to record** | Section 23 |
| `SHEET-TEXT.md`, fifth version (`f5716d6b...`) | texts for the sheets, status files, README | ready to record after F1 to F6 | Section 23.5 |

In all these texts there is no gap and no error in a proof. What had to be changed is the description of the results. In the final versions this is done, except for the short list in Section 23.5.

# Part I. Theorems A to D

## Verdict on Theorems A to D: VALID WITH MINOR FIXES

Theorems A, B, C and D are correct as stated. I derived every step again, twice. I found no gap and no error in the proofs. The fixes concern the description of the results (what they give for a fixed coupling) and the credits.

The three most serious issues are these. None of them concerns a proof.

1. **For one fixed coupling the theorems say nothing new about high frequencies, and two sentences hide this.** (a) For a fixed λ the window λ^{-m} ≤ |n| ≤ exp(λ^{-a}) contains only finitely many frequencies. The conjectures are about all frequencies above some K(λ), and K(λ) is not specified. So the conjectures are not proved for a single new λ. (b) The second part of Theorem A gives λ^τ(log N)^{-4} for every dyadic block. This looks like progress for all frequencies "with a logarithmic loss". But there is an elementary bound without any loss: the left side is ≥ c|λ|·‖f‖ for every f in L² ((0.13) of arXiv:1307.6867, from Shubin, Vakilian and Wolff; the author proves it himself later, Lemma E2 of his second text, with λ/36). So the second part of Theorem A is better than the known bound only if (log N)^4 < 36 λ^{-(1-τ)}. For a fixed λ and N → ∞ it is weaker than what is known. The open problem is not "to remove the logarithm". It is to keep the constant λ^τ, which is much larger than λ, for all high frequencies. (Fixes M1, M2, M4.)
2. **Credit.** The text says that spectral gap estimates "with logarithmic losses" are in Dolgopyat (2002), Theorems A.2 and A.3, "not read by me". I read them. The loss there is a power of the frequency, not of the logarithm. (Fix M3.)
3. **Status.** There is one audit by an AI agent, no independent reconstruction of Theorems A to D, and no human has checked the proofs. Every public text must say this. Also, "sufficiently small λ" is extremely small here: the window of Theorem A is empty for every τ < 1 and λ ≤ ½ unless λ < 10^{-50} (Section 5, remark 1).

Label: both problems stay OPEN. The results are **partial progress** on both sheets (Section 8).

## 1. Claims as stated (my words)

Setting. g_± = [[E ± λ, −1],[1, 0]]. ρ is the unitary representation of SL_2(R) on L²(S), S = R/2πZ, by the action on directions. ν is the measure with mass ½ at g_+ and at g_-, and P_ℓ f = Σ_g ν^{(ℓ)}(g) f∘τ_g. The spectrum of f is the set of its frequencies.

*Theorem A.* Let 0 < τ < 1, m = ⌈8/τ⌉ + 3, a = τ/16. For all 0 < λ < λ_0(τ), all real E, and all f with spectrum in λ^{-m} ≤ |n| ≤ exp(λ^{-a}): ‖f − ρ_{g_+}f‖ + ‖f − ρ_{g_-}f‖ ≥ λ^τ‖f‖. For every N ≥ λ^{-m} and every f with spectrum in N ≤ |n| ≤ 4N the left side is ≥ λ^τ(log N)^{-4}‖f‖.

*Theorem B.* Let 0 < δ, τ < 1, k ≥ 1. There are m, a, λ_0 (depending on δ, τ, k) such that for λ < λ_0, |E| ≤ 2 − δ, ℓ = ⌈λ^{-τ}⌉ and f with spectrum in λ^{-m} ≤ |n| ≤ exp(λ^{-a}): ‖P_ℓ f‖ ≤ λ^k‖f‖.

*Theorem C.* With m, a, λ_0 depending on δ, k: every stationary measure ν_E, |E| ≤ 2 − δ, satisfies |\hat ν_E(n)| ≤ |n|^{-k} in the window.

*Theorem D.* (a) For fixed E in (−2,2), ℓ, k, η and all small λ there is f ≠ 0 without frequencies |n| ≤ λ^{-k} and with ‖P_ℓ f − f‖ ≤ η‖f‖. (b) For E = 0, k ≥ 2 and all small λ there is f ≠ 0 without frequencies |n| ≤ λ^{-k+1} and with ‖f − ρ_{g_+}f‖ + ‖f − ρ_{g_-}f‖ ≤ λ^{1/(100k)}‖f‖.

There is no condition on the arithmetic nature of λ. λ_0 is not explicit.

## 2. Do they answer the questions on the two sheets?

### 2.1 Comparison with Bourgain, word for word

I compared the quotations with the TeX sources of arXiv:1307.6867 (published: Geom. Funct. Anal. 24 (2014), 49-62) and arXiv:1101.2148 (J. Anal. Math. 117 (2012), 273-295).

| Place | Text of the source | Text of the author | Result |
| --- | --- | --- | --- |
| (0.12) | "‖f − ρ_{g_+}f‖_2 + ‖f − ρ_{g_-}f‖_2 > (1/8)λ^τ if f ∈ L²(T), ‖f‖_2 = 1, f ∈ V^⊥. Here τ > 0 is arbitrary and fixed, \|λ\| taken sufficiently small depending on τ (for our purpose, τ < ½ will do)." V = [e(nθ); \|n\| < K], "K = K(R) large enough" | the same | OK. Theorem A has λ^τ in place of λ^τ/8, so it is not weaker in the constant |
| Proposition 3 | "There is a finite dimensional space V = [e(nθ); \|n\| < K], where K = K(λ), such that [...] > ¼λ^τ", for algebraic λ with degree < C, height < (1/λ)^C, and a conjugate of modulus ≥ 2 | "proved there for algebraic λ with conditions on degree, height and conjugates" | OK. The size of K(λ) is not estimated in the source |
| Section 4, item 1 | "One could conjecture a restricted spectral gap of the form (0.12) to be valid without arithmetical assumptions on λ." | the same | OK |
| (5.6) | "It seems reasonable to believe that ‖Σ_g ν^{(ℓ)}(g)(f∘τ_g)‖_2 ≤ ½‖f‖_2 for f ∈ L²(T), \hat f(n) = 0 for \|n\| > K(λ) and where ℓ is some positive integer independent of λ, or at least ℓ = o(λ^{-2})." | the same, with the remark that "\|n\| > K(λ)" is a slip | OK. The slip is real: constants are fixed by P_ℓ. The sheet P263 says the same |
| circle | functions on P_1(R) = R/Z | functions on S = R/2πZ; π-periodic functions are the functions on P_1(R) | OK. The frequency n on P_1(R) is 2n on S. This changes constants only |

So for one λ the conjecture P311 is: there is a number K(λ) such that the inequality holds for **all** f without frequencies below K(λ). The conjecture P263 has the same form.

### 2.2 Which part is answered

| Statement | Functions | Constant | Status |
| --- | --- | --- | --- |
| P311 | all frequencies ≥ K(λ) | λ^τ/8 | open for every λ that is not covered by Bourgain's arithmetic conditions |
| Theorem A, first part | λ^{-m} ≤ \|n\| ≤ exp(λ^{-a}) | λ^τ | proved for all small λ |
| Theorem A, second part | one dyadic block at N ≥ λ^{-m} | λ^τ(log N)^{-4} | proved. Better than the known c\|λ\| only for (log N)^4 < 36λ^{-(1-τ)} |
| known, (0.13) | all f | c\|λ\| | Shubin, Vakilian, Wolff 1998 |
| P263, "ℓ = o(λ^{-2})" | all frequencies ≥ K(λ) | ½ | open, as above |
| Theorem B | the window | λ^k, with ℓ = ⌈λ^{-τ}⌉ | proved for all small λ |
| P263, "ℓ independent of λ" | all frequencies ≥ K(λ) | ½ | open. Theorem D(a): then K(λ) grows faster than every power of 1/λ |

So the answer is: **neither conjecture is proved or disproved.** The positive results are uniform statements for λ → 0 in a window that becomes long. Their value is this: the gain (λ^τ in place of λ) is there for every small λ, it starts at a power of 1/λ, and the upper end exp(λ^{-a}) is larger than every power of 1/λ. This is enough for statements at finite scales (Part II). The negative results are new information on K(λ).

What is **not** refuted by Theorem D: the conjecture (0.12) itself, because K(λ) is free there, and the strong form of (5.6), because Bourgain does not say how fast K(λ) may grow. Theorem D(a) refutes only the combination "ℓ independent of λ and K(λ) ≤ λ^{-C}". The author says this correctly.

### 2.3 What remains of the two problems

For one fixed small λ without arithmetic conditions: the gap λ^τ for all frequencies above some K(λ), and the contraction with ℓ = o(λ^{-2}) for all such frequencies. This is the main part of both problems.

## 3. Step-by-step check

Every row was derived again without looking at the author's proof of the step, and then compared. "OK" means that the statement and the proof are right.

### 3.1 Proposition 1 (words; a Solovay-Kitaev algorithm that is uniform in the size s of the generators)

| No. | Step | My derivation | Result |
| --- | --- | --- | --- |
| 1 | (3.1), error | F(P,Q) = log[e^P,e^Q] is analytic near 0 and F(P,0) = F(0,Q) = 0. So every monomial contains P and Q, the part of degree (1,1) is PQ − QP, and the rest is O((‖P‖+‖Q‖)‖P‖‖Q‖). With ‖log w_j‖ ≤ C n_1⋯n_j s^j ≤ C s^{1−τ_1} and ‖Q‖ ≤ Rs ≤ s^{1−τ_1} every step has the relative error O(s^{1−τ_1}) | OK |
| 2 | (3.1), length | b_1 = 1, b_{j+1} = 2b_j + 2 gives b_k = 3·2^{k−1} − 2 ≤ 2^{k+1}, in units of R | OK |
| 3 | The elements Z_k | [X,Y] = H, [H,X] = 2X, [2X,Y] = 2H, [2H,X] = 4X. So Z_k = c_kX (k odd), c_kH (k even), c_k = 2^{⌊(k−1)/2⌋}. With Y first: Y, −H, 2Y, −2H. Signs are repaired by inverse words | OK |
| 4 | Step 2 | n = ⌊t/(c_ks^k)⌋ ≤ R^k/2. d_iR^i = d_i·R⋯R·1⋯1 has k factors from {1,…,R}. The logarithm of the product of ≤ k words is the sum up to O(t²), and t² ≤ C(Rs)^k t ≤ C s^{1−τ_1}t. Rounding costs c_ks^k | OK |
| 5 | Step 3 | k is the smallest odd integer ≥ ρ + ½, so k + 1 < ρ + 7/2. With τ_1ρ ≥ 4: (1−τ_1)(k+1) < ρ + 7/2 − 4 − (7/2)τ_1 < ρ − ½. So 2s^ρ ≤ c_j(Rs)^j/2 for j = k and j = k+1 and small s, with room. Errors: s^k ≤ s^{ρ+1/2}, s^{1−τ_1}s^ρ ≤ s^{ρ+1/2} (here τ_1 ≤ ½ is used), and s^{2ρ} from the product of three exponentials | OK. This step fixes ρ_0 = 4/τ_1 and so the exponent m |
| 6 | Step 4 | Only the finitely many exponents ρ_0 + i/4 ≤ M + 1 occur, so one condition on s is enough. ‖g − w‖ = ‖(g'−1)w‖ ≤ 2s^{M+1} ≤ s^M | OK |
| 7 | Step 5, Δ = [P,Q] | tr D = 0, so ⟨Dx,x⟩ = 0 for some unit vector x; in the basis x, x^⊥ the diagonal of D is 0. [H,(x/2)X − (y/2)Y] = xX + yY. ‖P‖ = ‖D‖^{1/2}, ‖Q‖ ≤ ½‖D‖^{1/2} | OK |
| 8 | Step 5, the elements a_0, b_0 stay in the ball | ‖a_0 − 1‖ ≤ 2(3ε_i)^{1/2} ≤ 4ε_i^{1/2} ≤ 4s^{M/2} = 4s^{ρ_0+1/2} ≤ s^{ρ_0}. This is why M = 2ρ_0 + 1 | OK |
| 9 | Step 5, error and length | ‖[a_0,b_0] − Δ‖ = O(‖D‖^{3/2}) by row 1. The bracket (a−1)(b−1) − (b−1)(a−1) = ab − ba, so the identity for [a,b] − 1 is right. Replacing a_0, b_0 by a, b costs O(ε_i·ε_i^{1/2}). Length 4L_i + L_i | OK |
| 10 | Step 6 | η_i = C_1²ε_i satisfies η_{i+1} = η_i^{3/2}. If i is the smallest index with ε_i ≤ δ, then η_{i−1} ≥ ε_{i−1} > δ, so (3/2)^{i−1}·½log(1/ε_0) ≤ log(1/δ). (3/2)^A = 5 gives 5^i ≤ 5(2log(1/δ)/log(1/s))^A. A = 3.9694 | OK |
| 11 | Constants | C depends only on τ_1, because M and ρ_0 do. The bound holds for all δ ≤ s with the same s_0 | OK |

### 3.2 Lemma 2 (one dyadic block)

| No. | Step | My derivation | Result |
| --- | --- | --- | --- |
| 12 | (i) | On a path g_t from g to g' of length C‖g−g'‖ the derivative of ρ_{g_t}f has norm ≤ C(‖f'‖+‖f‖)·\|g_t'\| | OK |
| 13 | (4.1) | ⟨Xe,e^⊥⟩ = −sin²θ, ⟨Ye,e^⊥⟩ = cos²θ | OK |
| 14 | (ii) | On supp χ_j (length ≤ N^{-1/2}): τ_{exp(−dZ)}θ = θ − η_j + κ, \|κ\| ≤ C(dN^{-1/2} + d²). The error ‖κf'‖ is ≤ C dN^{-1/2}·4N‖f‖ = O(N^{-1/2})‖f‖, the Jacobian costs O(d)‖f‖, the shift of χ_j costs \|η_j\|N^{1/2} ≤ ½N^{-1/2}. All squares are O(1/N), and the overlap is bounded | OK |
| 15 | (iii), vector-valued commutator | ([χ_j,B]f)_j has the kernel k(θ−θ')(χ_j(θ)−χ_j(θ'))_j with ℓ²-norm ≤ \|k(θ−θ')\|·CN^{1/2}\|θ−θ'\|. By Young's inequality in L²(S;ℓ²) its norm is ≤ CN^{1/2}∫\|k(t)\|\|t\|dt ≤ CN^{-1/2} | OK |
| 16 | (iii), phase | \|n\|\|η_j\|/2 is between (N/2)(1/(4N))/2 = 1/16 and 5N·(1/(2N))/2 = 5/4 < π/2, for both signs of n. So \|e^{−inη_j} − 1\| ≥ 2 sin(1/16) | OK |

Without the linearisation the best constant for large N is 8 sin²(1/8) = 0.124. My computation of the best constant for N ≤ 512 decreases to this value (Section 4, row 2).

### 3.3 Theorem A

| No. | Step | My derivation | Result |
| --- | --- | --- | --- |
| 17 | (5.1) | ‖f − ρ_uf‖ = ‖ρ_{g_+}^{-1}f − ρ_{g_-}^{-1}f‖ ≤ ‖f − ρ_{g_+}f‖ + ‖f − ρ_{g_-}f‖, because u = g_+g_-^{-1}; the same for v = g_+^{-1}g_-. E drops out of u and v | OK |
| 18 | One scale | τ_1 = τ/2, ρ_0 = 8/τ. d = 1/(2N) ≤ 2λ^m ≤ (2λ)^{8/τ} because m ≥ 8/τ + 3. ‖exp(dZ) − 1‖ = d exactly. With δ = d^{3/2}: log(1/δ) ≤ 3 log N, \|w_Z\| ≤ Cs^{−τ/2}(log N)^A. So c_1‖f‖² ≤ 2 max\|w_Z\|²D(f)² | OK |
| 19 | Lemma 3 | [δ_Z,χ_j(D)] has entries only from n to n ± 2, of size O(\|n\|)·O(2^{−j}) = O(1), and only for \|n\| ~ 2^j. So Σ_j‖[δ_Z,χ_j]f‖² ≤ C‖f‖². Duhamel and Minkowski in L²(S;ℓ²) | OK. The hypothesis \hat f(0) = 0 is not needed |
| 20 | All scales | D(f_j) ≥ cs^{τ/2}λ^{aA}‖f_j‖, aA ≤ 3.97τ/16 < τ/4. Σ_jD(f_j)² ≤ 8D(f)² + Cs²‖f‖². So 8D(f)² ≥ (c²λ^{3τ/2} − C'λ²)‖f‖² ≥ 32λ^{2τ}‖f‖², because 3τ/2 < 2τ < 2 | OK |
| 21 | Uniformity | λ_0 depends only on τ; E is an arbitrary real number; the bound is for the sum over all blocks, not only for one block | OK |

### 3.4 Theorems B and C

| No. | Step | My derivation | Result |
| --- | --- | --- | --- |
| 22 | (6.0) | Sg_±S^{-1} = rot(κ) ± λ(1,0)^T(1,cot κ). Its norm is ≤ 1 + Cλ, so products of ≤ 1/λ factors are ≤ e^C. ‖S‖, ‖S^{-1}‖ ≤ C(δ). Nothing special happens at E = 0, ±1 | OK |
| 23 | (6.1) | τ_g = τ_S^{-1}τ_{g̃}τ_S and σ = τ_S' give τ_g' = (σ/σ∘τ_g)·τ_{g̃}'∘τ_S, and τ_{g̃}' = 1 + O(λ). The third estimate follows from two applications of the first | OK |
| 24 | Lemma 4 | With a = ρ_{g_+}^{-1}G, b = ρ_{g_-}^{-1}G: ‖(a+b)/2‖² = ‖G‖² − ¼‖a−b‖², ‖a−b‖ = α. G_1 − a has norm α/2, so ‖G_1 − ρ_uG_1‖ ≥ β − α. If β ≤ 2α then α ≥ (α+β)/3; if β > 2α then β − α > (α+β)/3. h = g_+ug_+^{-1} = 1 + s(e,1)^T(−1,e), and k_Ehk_E^{-1} = 1 − sY because k_E(e,1)^T = (0,1)^T and (−1,e)k_E^{-1} = (−1,0) | OK. My numerical minimum of the ratio is 0.082, and 1/36 = 0.028 is claimed |
| 25 | Lemma 5 | \|n'\| ≥ 2B²\|n\| gives \|nτ_g'−n'\| ≥ \|n'\|/2; \|n'\| ≤ \|n\|/(2B²) gives ≥ \|n\|/(2B²). K+2 partial integrations; the Hilbert-Schmidt norm is ≤ CN_1^{−K−1} | OK |
| 26 | Proposition 6, window | N_1/C ≥ λ^{−m+1} = λ^{−m_A} and C exp(λ^{−a}) ≤ exp(λ^{−a_A}) for small λ, a = a_A/2. This holds for all j ≤ 1/λ, because all words of length j have norm ≤ B. So the function does not leave the window | OK |
| 27 | Proposition 6, decay | D(G_j') ≥ λ^{τ/3}‖G_j‖ as long as ‖G_j‖ ≥ N_1^{−K−1}‖f‖. Loss per double step: 1 − λ^{2τ/3}/72 + Cλ, and 2τ/3 < 1. After j ≥ λ^{−τ}log N_1 steps the exponent is (c_3/4)λ^{−τ/3}log N_1 ≥ (K+1)log N_1 | OK |
| 28 | Theorem B | λ^{−τ/2}m log(1/λ) ≤ ⌈λ^{−τ}⌉ ≤ 1/λ for small λ, τ < 1 | OK |
| 29 | Theorem C | j ≤ λ^{−3/4} + 1 ≤ 1/λ. ‖F‖_∞² ≤ C(‖F‖² + ‖F‖‖F'‖) ≤ C\|n\|^{−2k−1}. Stationarity is used j times for continuous π-periodic functions. Uniqueness of ν_E is not needed | OK. The proposition is used for each frequency n by itself |

### 3.5 Theorem D

| No. | Step | My derivation | Result |
| --- | --- | --- | --- |
| 30 | The packet | arctan ½ = 0.4636, so the support has length 0.927 < π/2; φ_N is π-periodic, so all functions live on P_1(R) | OK |
| 31 | Lemma 7(a), (b) | dΦ/dθ = e^t(1+t²) is increasing, its minimum on \|t\| ≤ ½ is 0.758 at t = −½. With τ' = 1 + small the phase derivative is ≥ 0.05N for \|n\| ≤ N/2 | OK |
| 32 | Lemma 7(c), three derivatives | y = Pe^t; y'=y''=y'''=0 means P+P' = 0, P+2P'+P'' = 0, P+3P'+3P'' = 0, so P'' = P' = P = 0. The determinant of this system in (p,q,r) is 4 at every t. My value for the constant: max(\|y'\|,\|y''\|,\|y'''\|) ≥ 0.108 for ‖M‖ = 1, \|t\| ≤ ½ | OK |
| 33 | Lemma 7(c), van der Corput | Ψ = −μ(ξ_MΦ' + O(‖M'‖+μ)) in C⁴. The sets where a fixed derivative is ≥ c/4 can be covered by boundedly many intervals, because the C⁴-norm is bounded | OK |
| 34 | Lemma 7(d) | In t = tan θ the map τ_{h^{-1}} is an increasing Möbius map. If e^{μ_h} − e^t is constant on an interval, it is constant on C minus the pole. A finite pole gives +∞ from one side. In the affine case t → −∞ gives h = ±1. So Ψ_0 is analytic and not constant, and van der Corput with a finite order works on the compact set 𝒮 | OK |
| 35 | (7.1), (7.2) | JXJ^{-1} = −Y, JYJ^{-1} = −X, J² = −1. M_i is a sum of ≤ binom(L,i) products of norm ≤ 1. The number of integer matrices with entries ≤ L^i is ≤ (2L^i+1)^4 ≤ (3L^i)^4, and Σ_{i=j}^{k−1} i ≤ k(k−j) | OK |
| 36 | Parameters | 3L = 15R ≤ λ^{−1/(48k)}, so (3L)^{4k} ≤ λ^{−1/12}. A radius r with \|B_{r+1}\| ≤ (1+ζ)\|B_r\| exists by the product of R quotients; ζ = O(R^{-1}log R) | OK |
| 37 | Near orthogonality | e odd: the supports are disjoint. e even: tr M_j = 0 from the coefficient of λ^j in det W = 1; ‖M_j‖ ≥ 1 because M_j is an integer matrix; the tail is ≤ 2L^kλ·λ^j ≤ λ^{1/2}λ^j. Lemma 7(c): C(Nλ^j)^{−1/3} = Cλ^{(k−j−1/2)/3} ≤ Cλ^{(k−j)/6}. Row sum ≤ CΣ_jλ^{(k−j)/12} | OK |
| 38 | The function | Displacement: boundary terms ≤ (2ζ\|B_r\|)^{1/2} each; inner terms ‖ψ_γ‖ ≤ CN(Lλ)^k = CL^kλ^{1/2} ≤ λ^{1/4}, and they are nearly orthogonal too. Total λ^{1/(96k)}(log(1/λ))^{1/2} ≤ ½λ^{1/(100k)} | OK |
| 39 | Frequencies | ‖f_0‖ ≤ \|B_r\|C_KN^{−K} ≤ λ‖f‖ with \|B_r\| ≤ λ^{−k}; N/2 > λ^{−k+1} | OK |
| 40 | D(a), group | The kernel of x ↦ 0 is nilpotent, the image is cyclic, so the group is solvable and amenable | OK |
| 41 | D(a), limits | Order of the choices: first ε, then the finite set A and the words, then λ → 0. All non-diagonal inner products tend to 0: by Lemma 7(d) if W(0) ≠ ±1, by Lemma 7(c) if W(0) = ±1 and M_j ≠ 0, j ≤ k'−1 | OK |
| 42 | D(a), from ρ to P_ℓ | f_1 = σ^{−1/2}f and (6.1) ℓ times; the factor σ^{−1/2} is smooth and π-periodic, so the low frequencies stay O(N^{−1}) | OK |
| 43 | Consequence for (0.12) | If (0.12) holds with cut-off K at E = 0 and 1/(100k) > τ, then K > λ^{−k+1}. The largest integer k < 1/(100τ) is ≥ 1/(100τ) − 1, so K ≥ λ^{−1/(100τ)+2}; this needs k ≥ 2, that is τ < 1/200 | OK |
| 44 | Consistency of A and D | The function of D(b) lives at N = λ^{−k+1/2} and has displacement λ^{1/(100k)}. Theorem A forbids this only if k − ½ ≥ 8/τ + 3 and 1/(100k) > τ, which is impossible | OK |

### 3.6 Ways to break the theorems that I tried

- *Low frequencies inside the window.* Theorem A is for the sum over all blocks. The commutators with the blocks cost Cλ²‖f‖², and the gain is λ^{3τ/2}‖f‖². So τ < 1 is needed and is enough.
- *The band centre E = 0.* The rotation part has order 2 on P_1(R). The invariant measure is not close to the uniform measure there. This does not matter: the proof uses only the norm of products of ≤ 1/λ factors.
- *Theorem B against Theorem D.* The almost invariant functions at frequencies about λ^{−k} have a displacement λ^{1/(100k)} per step (D(b)). For fixed ℓ this is small after ℓ steps. For ℓ = ⌈λ^{−τ}⌉ and k > 1/(100τ) it is not, because then λ^{1/(100k)} > λ^τ. So Theorem B, whose window starts at a large power λ^{−m}, does not contradict Theorem D.
- *Numerical attempts*: Section 4, rows 3 to 6.

## 4. Computations

All scripts and outputs are in `audit/`. They use one core, floating point (row 1: mpmath). Nothing here is a part of a proof.

| No. | Script | What | Result |
| --- | --- | --- | --- |
| 1 | `prop1_words.py` | Steps 1 to 6 of Proposition 1 with explicit words, s = 10^{-10} to 10^{-40}, τ_1 = ½, ⅓, ¼ | (3.1): error/s^{1−τ_1} stays bounded (≤ 160 for k ≤ 12). Step 2: ≤ 57 for k ≤ 14. Step 3: the smallest gain in the exponent is 0.380 (¼ is needed). Step 5: error/previous^{3/2} is between 0.6 and 12.6. Lengths are as claimed, but the constant is large: 4·10^6 (τ_1 = ½), 1.4·10^9 (⅓), 5·10^{11} (¼), in units of 5^iR |
| 2 | `lemma234.py` | Lemma 2: smallest value of Σ_Z‖f − ρ_{exp(dZ)}f‖²/‖f‖². Lemma 3: norm of Σ_j[ρ,χ_j]*[ρ,χ_j]/s². Lemma 4: 3000 random cases. The matrix identities. (6.1) | Lemma 2: 0.180 (N=4) down to 0.134 (N=512), limit 0.12435. With a perturbation of size 0.05d still ≥ 0.121. Lemma 3: ≤ 20.1, bounded. Lemma 4: ratio ≥ 0.0817 (1/36 is claimed). Identities exact to 10^{-15}. (6.1): constant ≤ 0.45 for \|E\| < 1.5 |
| 3 | `gap_scan.py` | An attempt to disprove Theorems A and D(b): the smallest value of (‖f−ρ_uf‖² + ‖f−ρ_vf‖²)/‖f‖² for spectrum in [N,4N], N ≤ 6400 | On curves N = s^{−p} with fixed p the value goes to 0: p = 1.5: 0.39 → 0.017; p = 2: 0.39 → 0.057; p = 2.5: 0.60 → 0.27; p = 3: 0.72 → 0.34. This supports D(b). For fixed s and N → 6000 there is no decay: s = 0.2: 0.46 to 0.53; s = 0.1: 0.29 to 0.57; s = 0.05: 0.14 → 0.55. This supports A. Reference: 4 − 2√3 = 0.536 for the regular representation of the free group |
| 4 | `packet_ball.py` | A direct test of the function of D(b): k = 2, 3, balls with up to 8871 elements, λ = 10^{-6} to 10^{-10}, exact integer polynomials, inner products by Monte Carlo | ‖f‖²/\|B_r\| = 0.98 to 1.01. ‖ρ_gf − f‖²/‖f‖² agrees with \|gB△B\|/\|B\|: 0.437/0.439, 0.0997/0.0975, 0.487/0.483, 0.325/0.330. So near orthogonality and near invariance are real |
| 5 | `pl_norm.py`, part 1 | Theorem D(a): norm of Q^ℓ (the unitary average) on [N,4N], N = λ^{−1.5} and λ^{−2}, ℓ = 2, 4, 8 | It tends to 1 for λ → 0: for E = 0, N = λ^{−1.5}, ℓ = 8: 0.561 (λ = 0.2) → 0.985 (λ = 0.00625); for E = 1: 0.195 → 0.818; for E = 0.5: 0.214 → 0.647 |
| 6 | `pl_norm.py`, part 2 | Theorem B: fixed λ = 0.1, N = 50, 200, 800 | ℓ = 8: E = 1: 0.300, 0.287, 0.259; E = 0: 0.702, 0.422, 0.466; E = 0.5: 0.225, 0.219, 0.221. ℓ = 16, E = 1: 0.087 (N = 50), 0.056 (N = 200). There is no growth towards 1. This supports Theorem B, and it is what one expects if the conjecture (5.6) is true |
| 7 | `lemma7c_const.py` | The constant in Lemma 7(c) | 0.108; the determinant is 4 |
| 8 | `rerun/` | The author's scripts `check_gap.py`, `check_packet.py`, `check_dos.py` | The outputs are identical to the author's files |
| 9 | `window_size.py` | How small λ must be | see Section 5, remark 1, and Section 18, P7 |
| 10 | `wide_window.py` | An attempt to disprove the sum over many blocks (Theorem A, Corollary A'): the same smallest value as in row 3, but for wide windows [N_1,N_2] with up to 8 octaves, N_2 = 12800 | No decay in the number of blocks. s = 0.4, N_1 = 50: 0.519, 0.509, 0.506, 0.506, 0.505 for N_2 = 800, …, 12800. s = 0.2, N_1 = 50: 0.456 for N_2 = 3200, 6400, 12800. s = 0.1, N_1 = 100 and s = 0.05, N_1 = 400: the value of the wide window is the value of its worst single block (0.253 and 0.163). The function that attains the minimum lives in one block. So the sum over the blocks costs much less than the proof allows |

## 5. Remarks (not needed for the validity)

1. **How small is "small"?** Even without the hidden constants the statements are empty for all λ of practical size. For λ ≤ ½ the window of Theorem A is empty for every τ < 1 unless λ < 10^{−50}; for τ = ½ unless λ < 10^{−118}. The construction in D(b) needs R ≥ 1, so λ ≤ 15^{−96}, about 10^{−113}, for k = 2. (The effect itself is visible already for λ = 10^{−6}, Section 4, row 4.) A paper should say that λ_0 is not explicit and extremely small.
2. **The range where the logarithmic form is useful.** The second part of Theorem A beats the known bound λ/36 as long as (log N)^4 < 36λ^{−(1−τ)}. In other words, for every b < ¼ and every σ with 4b < σ < 1 one gets the gap λ^σ for single blocks up to N = exp(λ^{−b}), above a cut-off λ^{−m(σ,b)}. This is the right way to state the content for higher frequencies.
3. **D(b) for other energies.** The proof uses that the entries of the M_i are integers. This is true also at E = ±1. For E = 2cos(πp/q) the entries are algebraic integers of bounded degree and the group modulo x^k is virtually nilpotent, so the method should work with worse constants. For other E the group modulo x^k has exponential growth in general, and the method gives only D(a). I did not work this out.
4. **D(a) can be made quantitative at E = 0.** If k may grow with λ, the parameters of D(b) allow k of size c log(1/λ)/log log(1/λ). This suggests K(λ) ≥ exp(c (log(1/λ))²/log log(1/λ)) for fixed ℓ. This is a heuristic remark, not a proof.
5. **A better exponent.** G. Kuperberg, arXiv:2306.13158, Theorem 1.2, has words of length O((log(1/ε))^α) for every α > 1.4404 in place of A = 3.97. If this can be made uniform in s, the exponent 4 of the logarithm improves. The cut-off λ^{−m} does not depend on this.

## 6. Literature

I searched arXiv by keywords, and by the citation lists (Semantic Scholar) of arXiv:1307.6867 and arXiv:1101.2148, and I read the places below in the sources.

| Source | What it gives | Relation |
| --- | --- | --- |
| Shubin, Vakilian, Wolff, Geom. Funct. Anal. 8 (1998), 932-964, Theorem 4.1; (0.13) in arXiv:1307.6867 | the displacement is ≥ c\|λ\| for **all** f | The trivial level for every statement of this kind. Bourgain: (0.12) "is considerably stronger than the general inequality" (0.13). Not mentioned in CONSTRUCTOR.md (fix M1, M3) |
| Bourgain and Yehudayoff, Geom. Funct. Anal. 23 (2013), 1-41 (used in arXiv:1307.6867 as Proposition 1) | restricted gap for finite sets near 1 with a non-commutative Diophantine condition | needs algebraic entries |
| Boutonnet, Ioana, Salehi Golsefidy, Invent. Math. 208 (2017), 715-802, arXiv:1503.06473 (Theorems A, B, Corollary C) | local and restricted spectral gap in connected simple Lie groups, also for G/H, for a finite set T near 1 that is chosen in a dense group with algebraic entries | algebraic entries; no small-coupling uniformity; no lower bound for the cut-off |
| Benoist, de Saxcé, arXiv:1405.1808 | compact simple groups: gap if and only if almost Diophantine | the general case is open there too |
| Dolgopyat, Israel J. Math. 130 (2002), 157-205, Appendix A, (60), Theorems A.2, A.3 | compact groups, no Diophantine condition: for every f in the eigenspace with frequency Λ some g in W has ‖(1−π(g))f‖ ≥ C_1Λ^{−α_1}‖f‖ | loss = a **power of the frequency**. The proof is a Solovay-Kitaev argument |
| Varjú, Doc. Math. 18 (2013), 1137-1175, Theorem 6 | gap_r(G,μ) ≥ c·gap_{r_0}(G,μ)·log^{−A}r, A ≤ 2, for every μ; c, r_0, A depend only on G | loss = a power of the logarithm. For generators at distance s from 1 the constant gap_{r_0} is of size s², so the displacement is of size s: this is the trivial level c\|λ\|, not λ^τ |
| Lequen, arXiv:2205.11138 | Bourgain's construction in simple Lie groups, algebraic entries | says that general supports near the identity are open |
| Kittle, arXiv:2305.05757; Kogler (quoted there) | absolute continuity of Furstenberg measures, criterion with entropy | gives no gap and no contraction |
| J. Li, Math. Ann. 372 (2018), 1189-1238, arXiv:1706.07184, and Ann. Sci. Éc. Norm. Supér. 55 (2022), 1613-1686, arXiv:1811.06484 (theorem on the Fourier decay for SL_2(R) and the remark after it) | for every fixed Zariski-dense μ with an exponential moment: \hat ν(k) → 0, and \hat ν(k) = O(\|k\|^{−ε}) with some ε > 0 that depends on μ | So for each fixed λ the coefficients in Theorem C decay for **all** n, but with an exponent that is not given and with no uniformity for λ → 0. Theorem C gives every power, but only in the window. These papers should be quoted (fix M5) |

**Is a uniform statement of this kind already known?** I found none. Two "cheap" ways to get it fail. (i) Approximate λ by an algebraic λ_1 with Bourgain's conditions and use his Proposition 3. The approximation is only as good as a power of λ, so the window would end at a power of 1/λ. And K(λ_1) is not estimated in the source, so not even the lower end is known. (ii) Use Varjú's or Dolgopyat's method for a fixed λ. This gives the trivial constant c|λ|.

**Is a lower bound for the cut-off already known?** I found none, neither for (0.12) nor for (5.6).

New, as far as I found: the constant λ^τ in place of λ for all small λ without arithmetic conditions, above a cut-off that is a power of 1/λ and up to exp(λ^{−a}); the contraction and the decay of \hat ν_E in this window; the lower bounds for the cut-off.

## 7. Required fixes (CONSTRUCTOR.md; the same points in the paper are in Part III)

**M1. Section 2, "What this says about the conjectures", item 3.**
Old: "What is missing for the full conjectures is only the range |n| > exp(λ^{-a}). There the present method gives the factor (log N)^{-4} for each dyadic block. The removal of this factor for a fixed λ is the well-known problem of a spectral gap for non-algebraic generators; nothing is claimed about it."
New: "What is missing for the full conjectures is the range |n| > exp(λ^{-a}), and this is the main part: for a fixed λ the window contains only finitely many frequencies, so neither conjecture is proved for any new λ. For each dyadic block above the window the present method gives λ^τ(log N)^{-4}. This is better than the general inequality (0.13) of arXiv:1307.6867 (Shubin, Vakilian and Wolff: the left side is ≥ c|λ|‖f‖ for all f) only if (log N)^4 < cλ^{-(1-τ)}. For a fixed λ and N → ∞ it says nothing new. The open problem is to keep a constant λ^τ, much larger than λ, for all high frequencies of a fixed λ that is not algebraic; nothing is claimed about it."

**M2. Section 9, "Not settled".**
Old: "Not settled: the frequencies above exp(λ^{-a}) for fixed small λ. So neither conjecture is proved in full, and no smoothness [...]"
New: "Not settled: the frequencies above exp(λ^{-a}) for fixed small λ. For a fixed λ these are all but finitely many frequencies. So neither conjecture is proved for any new λ, and no smoothness [...]"

**M3. Section 2, "Credit".**
Old: "That it gives spectral gap estimates with logarithmic losses, without Diophantine conditions, is known: D. Dolgopyat, [...], Theorems A.2 and A.3 (not read by me; Varjú says about them: "an estimate for the spectral gap which is weaker than poly-logarithmic but his argument would give a poly-log estimate without significant changes. His proof consists of a version of the Solovay-Kitaev argument"), and P. Varjú, [...]"
New: "That such words give lower bounds for spectral gaps without Diophantine conditions is known for compact groups. D. Dolgopyat, [...], Appendix A, Theorems A.2 and A.3, loses a power of the frequency: for a finite set W that generates a dense subgroup, every f in the eigenspace of the Laplacian with frequency Λ ≠ 0 satisfies ‖(1 − π(g))f‖ ≥ C_1Λ^{−α_1}‖f‖ for some g in W. Varjú says that Dolgopyat's argument gives a power of the logarithm "without significant changes". P. Varjú, [...], Theorem 6, proves by another method: [...]"
Old: "For fixed λ, the second part of Theorem A is a (weaker) statement of this type for SL_2(R) acting on the circle. New, as far as we know: the uniformity in λ → 0 (gap λ^τ with a cut-off λ^{-m} and a window up to exp(λ^{-a})), the consequences B and C, and the lower bounds D."
New: "For SL_2(R) acting on the circle there is even a bound without any loss, but with the small constant c|λ|: (0.13) of arXiv:1307.6867, from C. Shubin, R. Vakilian, T. Wolff, Geom. Funct. Anal. 8 (1998), 932-964. New, as far as we know: the constant λ^τ in place of λ, for all small λ, with a cut-off λ^{-m} and a window up to exp(λ^{-a}); the consequences B and C; and the lower bounds D."

**M4. After Theorem A.** Add: "The second part is better than the bound c|λ|‖f‖, which holds for all f, only if (log N)^4 < cλ^{-(1-τ)}. The constant λ_0(τ) is not explicit, and it is extremely small: for λ ≤ ½ the window λ^{-m} ≤ |n| ≤ exp(λ^{-a}) is empty for every τ < 1 unless λ < 10^{-50}."

**M5. Theorem C.**
Old: "the Fourier coefficients of the stationary measure ν_E on P_1(R) of ν_{λ,E} (as a π-periodic measure on S) satisfy"
New: "the Fourier coefficients \hat ν_E(n) = ∫e^{−inθ}dν_E(θ) of every stationary probability measure ν_E on P_1(R) of ν_{λ,E} (as a π-periodic measure on S of total mass 1) satisfy"
Add after Theorem C: "For a fixed λ one knows \hat ν_E(n) = O(|n|^{−ε}) for all n, with some ε = ε(λ,E) > 0 (J. Li, arXiv:1811.06484). The point of Theorem C is the uniformity for λ → 0 and the arbitrary power."

**M6. Bibliography.** arXiv:1307.6867 is published: J. Bourgain, Geom. Funct. Anal. 24 (2014), no. 1, 49-62. Add this where the paper is cited first.

**Optional.** O1: in Lemma 3 delete "with \hat f(0) = 0". O2: in item 2 of "What this says", "So the exponent 1/τ has the right order" should be "So at E = 0 the exponent 1/τ has the right order".

## 8. Labels, public sentences, sentences not accepted

**P311: partial progress.** The status stays OPEN.
Accepted sentence: "For every sufficiently small coupling λ, without arithmetic conditions, Bourgain's gap inequality (0.12) holds for all functions whose frequencies lie between λ^{-m} and exp(λ^{-a}), where m = ⌈8/τ⌉ + 3 and a = τ/16; for each fixed λ these are finitely many frequencies, so the conjecture, which concerns all frequencies above a cut-off, stays open. At the energy 0 the cut-off must be at least λ^{-1/(100τ)+2}."

**P263: partial progress.** The status stays OPEN.
Accepted sentence: "For every sufficiently small coupling λ and |E| ≤ 2 − δ, the averages P_ℓ with ℓ = ⌈λ^{-τ}⌉ contract all functions with frequencies between λ^{-m} and exp(λ^{-a}) by the factor λ^k; for each fixed λ these are finitely many frequencies, so the question stays open. If ℓ must not depend on λ, then the cut-off K(λ) has to grow faster than every power of 1/λ."

Both sentences need the addition: "The proofs are AI-generated. One AI agent checked them in a hostile audit. They were not reconstructed independently, they are not refereed, and no human has checked them." (The same sentences with the constants of the paper: Section 20.)

**Not accepted:** the list of the author in SHEET-TEXT.md, Section 5, is good. Add these:
- "the gap holds for all high frequencies with a logarithmic loss" (or "for all higher frequencies with a loss") without the remark that for a fixed λ and high frequencies this is weaker than the known bound c|λ|;
- "only the frequencies above exp(λ^{-a}) remain", because this is the main part of the problem;
- "only a spectral gap for non-algebraic generators is missing": a spectral gap of size c|λ| is known for all λ. What is missing is a gap that is much larger than λ;
- "passed hostile audit and blind reconstruction" for Theorems A to D.

## 9. What I did not check

- I did not read Bourgain-Yehudayoff, Bourgain-Gamburd, Kogler and Shubin-Vakilian-Wolff in full. I know them through the quotations in arXiv:1307.6867, 1503.06473 and 2305.05757. For the trivial bound c|λ| I checked the author's own proof (Part II).
- The numerical work is floating point, with matrices of finite size. It covers λ ≥ 0.00625 (norms) and λ ≥ 10^{−10} (packets). The theorems themselves are about λ < 10^{−50}.
- The literature search is by keywords and by two citation lists. MathSciNet and zbMATH were not available to me.
- No proof assistant was used.

# Part II. Corollary A', Theorem E, Proposition 6' and Theorem F

| Text | sha256 | Results | Verdict |
| --- | --- | --- | --- |
| `CHANGES.md`, copy `audit/CHANGES-frozen-1335.md` | `02603f271c3b613781b5b509d1332d32859d7d4cec3514c9594ea109fb702dd9` | Corollary A' | **VALID WITH MINOR FIXES** |
| `CONSTRUCTOR-2-density-of-states.md`, copy `audit/CONSTRUCTOR-2-frozen-1335.md` | `6c0d79a1b103e6dab6bbfa1903aa2bd4be23c26e6cdbf764f60c0e6024d4ae8b` | Theorem E | **VALID WITH MINOR FIXES** |
| `CONSTRUCTOR-3-furstenberg-measure.md`, copy `audit/CONSTRUCTOR-3.frozen-1332.md` | `1c93d19581ae6f72cc1361af4c9994f10bf482d5b9a430872d644c8887934580` | Proposition 6', Theorem F | **VALID WITH MINOR FIXES** |

There is no gap and no error in the proofs. The fixes are about the meaning of Corollary A' for a fixed λ, the phrase "at all scales" for k ≥ 2, and the literature. I wrote the verdict on Theorem E without reading `BLIND-E.md`.

## 10. Corollary A'

**Claim.** Let 0 < τ < 1 and m = ⌈8/τ⌉ + 3. For 0 < λ < λ_0(τ), all real E, all N_2 ≥ λ^{-m} and all f with spectrum in λ^{-m} ≤ |n| ≤ N_2 the displacement ‖f − ρ_{g_+}f‖ + ‖f − ρ_{g_-}f‖ is ≥ λ^τ(log N_2)^{-5}‖f‖.

| No. | Step | My derivation | Result |
| --- | --- | --- | --- |
| 45 | Number of blocks | f_l ≠ 0 needs λ^{-m}/4 ≤ 2^l ≤ N_2, so there are ≤ log_2 N_2 + 1 = 1.443 log N_2 + 1 ≤ 2 log N_2 blocks, all with l > 0 | OK |
| 46 | Words for each block | d_l = 2^{-l-1} = 1/(2N) with N = 2^l ≥ λ^{-m}/4, so d_l ≤ 2λ^m ≤ s^{8/τ}: this is exactly the paragraph "One scale" | OK |
| 47 | log w | ‖w − 1‖ ≤ d_l + d_l^{3/2} is small, so w = exp(M), ‖M‖ ≤ 3d_l | OK |
| 48 | Commutator | [δ_M,χ_l] has entries O(‖M‖) from n to n ± 2. Duhamel gives ‖[ρ_w,χ_l]‖ ≤ Cd_l on all of L². One block at a time, so no square function is needed | OK |
| 49 | One block | c_1‖f_l‖² ≤ Σ_Z‖f_l − ρ_{w_Z}f_l‖² ≤ 2Σ_Z‖f − ρ_{w_Z}f‖² + Cd_l²‖f‖², and Σ_Z‖f − ρ_{w_Z}f‖² ≤ 2W²D(f)² | OK |
| 50 | Sum | (c_1 − Cλ^{2m})‖f‖² ≤ 8(log N_2)W²D(f)². So D(f) ≥ cs^{τ/2}(log N_2)^{-A-1/2}‖f‖ with A + ½ = 4.47 < 5 | OK |
| 51 | Constants | The factor c^{-1}s^{-τ/2}·2λ^τ → 0, and (log N_2)^{5−4.47} ≥ 1, so λ_0 does not depend on N_2 and E | OK |
| 52 | Contains Theorem A | a = τ/16: 4.47τ/16 + τ/2 = 0.779τ < τ | OK |

**What it means.** The statement is true for every N_2. But it is better than the known bound c|λ| (Section 2.2) only for (log N_2)^5 < 36λ^{-(1−τ)}. So the content is: for every b < 1/5 and every σ with 5b < σ < 1 there is m(σ,b) such that the gap is ≥ λ^σ for all f with spectrum in λ^{-m} ≤ |n| ≤ exp(λ^{-b}), if λ is small. For a fixed λ and N_2 → ∞ it says nothing new.

*Proof of the last description:* choose τ < σ − 5b in Corollary A'. Then λ^τ(log N_2)^{-5} ≥ λ^{τ+5b} ≥ λ^σ.

## 11. Theorem E (density of states)

### 11.1 Claim and question

**Claim.** Let 0 < δ < 1, k ≥ 1. There are λ_0, C > 0 such that for 0 < λ < λ_0 there are functions 𝒩_λ, L_λ with C^k norms ≤ λ^{-C} on [−2+δ, 2−δ] and |𝒩 − 𝒩_λ| ≤ exp(−λ^{-1/12}), |L − L_λ| ≤ exp(−λ^{-1/12}) there. 𝒩 is the integrated density of states and L the Lyapunov exponent of Δ + λV with independent signs V_n.

**Which question is this?** It is the question of the sheet **P183** ("Lipschitz (or better) regularity of the 1D Anderson-Bernoulli IDS at small disorder"), but only at finite scales. P183 asks for |𝒩(E+h) − 𝒩(E)| ≤ C(λ)h for all h > 0. Theorem E gives this for h ≥ exp(−λ^{-1/12}) with C(λ) = 3λ^{-C}. For a fixed λ this concerns only a bounded range of scales, so P183 is not solved for any new λ. P263 asks for a contraction; Theorem E is a consequence of a contraction in a window, not an answer to P263.

### 11.2 Step-by-step check

| No. | Step | My derivation | Result |
| --- | --- | --- | --- |
| 53 | h_± | Sg_±S^{-1} = rot(κ)(1 ± λM), M = (cos κ, −sin κ)^T(1, cot κ), and (1, cot κ)(cos κ, −sin κ)^T = 0. So M² = 0 and h_± = exp(±λM) exactly | OK |
| 54 | Lemma E1 | The symbol (1+n²)^{s/2} changes by O((1+\|n\|)^{s−1}) from n to n ± 2, and ξ_M∂_θ has coefficients O(\|n\|). So [Λ^s,X] is O((1+\|n\|)^s). Energy estimate with X + X* = −ξ_M'; Duhamel. The translation by κ commutes with Λ^s | OK. Numerically ‖[Λ^s,T]Λ^{−s}‖ ≈ sλ |
| 55 | Lemma E2 | ‖f − ρ_{a^j}f‖ ≤ jnε, a = u^n, t = ns ≥ 2. The sets Ω_1, τ_aΩ_1, τ_{a²}Ω_1 are disjoint (use j = 1, 2 and the difference 1). So 3μ(Ω_1) ≤ 1 + (2+4)nε. The same for Ω_2 with b. 3 ≤ 2 + 12nε | OK. The best constant is about 0.43 to 0.48, 1/36 is claimed |
| 56 | Lemma E3 | ‖UF‖² = ‖F‖² − (1/9)Σ ≤ ‖F‖² − (1/18)D_±². (i) D_± ≥ λ/36. (ii) Lemma 5 for ρ_S^{-1}: f' has spectrum in [N_1/C, CN_2] ⊂ [λ^{−m_A}, CN_2], ‖f''‖ ≤ CN_1^{-1}‖F‖ = Cλ^{356}‖F‖. D_± ≥ cλ^{1/44+5/11}‖F‖. The gain is cλ^{21/22}, and T − U = O(λ) is smaller | OK. This is the only place where the gap is used. With the known gap cλ in place of λ^τ the gain would be λ², which is smaller than the loss Cλ, and the proof would fail |
| 57 | Proposition E4, one step | ‖RF^H‖_s ≤ ‖RΛ^sF^H‖ + C_sλ‖F^H‖_s, and Λ^sF^H has its spectrum in the window, so Lemma E3(ii) applies | OK |
| 58 | Proposition E4, iteration | Geometric series with ratio 1 − (c/2)λ^ϑ. For R = T the L² norms of (ΠT)^iF are bounded by ‖F‖_∞ plus an error with N_2^{−1/2}, because ‖T‖_{∞→∞} = 1. The factor C_sλ^{−ϑ}N_1^sJN_2^{−1/2} is ≤ ½ for λ < λ_0(δ,s) | OK. λ_0 depends on s; only s ≤ k + 2 is used |
| 59 | Proposition E5, ‖U^j1‖_∞ | b = max_{j≤J}‖U^j1‖_∞ is finite and appears on both sides with the factor CJN_2^{−1/2}λ^{−C} ≤ ½. Then ‖v_j‖_∞ ≤ C‖v_j‖^{1/2}‖v_j‖_1^{1/2} and ‖v_j‖ ≤ (1−cλ²)^j | OK |
| 60 | Proposition E5, oscillation | T^jF(θ) = 𝔼F(τ_wθ), U^j1(θ) = 𝔼\|we(θ)\|^{−1} with the same w. \|sin(τ_wθ−τ_wθ')\| = \|sin(θ−θ')\|/(\|we(θ)\|\|we(θ')\|). Cauchy-Schwarz | OK. Numerically the ratio is ≤ 0.667 |
| 61 | (4.1) | The number of factors ≠ 1 is binomial with mean 2j/3, so (1/j)𝔼log‖w‖ → ⅔L. ∫log\|cos θ\|dθ/2π = −log 2 | OK |
| 62 | L_λ | \|⅔L − T^JΦ(0)\| ≤ osc T^JΦ ≤ C(λ^{−C}e^{−c/λ} + N_2^{−1/4}), then T^J → (ΠT)^J with error λ^{−C}N_2^{−1/2} | OK |
| 63 | Derivatives in E | ∂_E^r of (ΠT)^JΦ is a sum of ≤ (J+1)^r products. Each Π∂^{r_i}T loses r_i derivatives, the powers of ΠT are bounded by λ^{−C} on each H^s, 1 ≤ s ≤ 1 + r, and at the end H¹ ⊂ L^∞. S_E is smooth in E with uniform bounds for \|E\| ≤ 2 − δ | OK |
| 64 | Section 5, Step 1 | ℓ(E+iη) − L(E) = ½∫log(1+η²/(E−E')²)d𝒩 ≥ ½ log 2·𝒩([E−η,E+η]) at every E where the Thouless formula holds. The part \|t\| ≤ δ of the Poisson integral uses the second difference λ^{−C}t² + 4ε_1. The part \|t\| > δ uses 0 ≤ L ≤ log(\|E\|+3) a.e. | OK. "First for almost every, then for every E" is right, because 𝒩 is monotone |
| 65 | Step 2 | \|𝒩−𝒩_λ\| ≤ 𝒩([E−h,E+h]) ≤ λ^{−C}h + Cε_1, h = ε_1^{1/(k+2)} | OK |
| 66 | Step 3 | ℒ^{(r)} for r ≤ k+1: ε_1h^{−r} ≤ 1. ℒ' = π𝓗n_h, 𝓗² = −1. 𝓗(χℒ') in C^{k−1} needs k+1 derivatives of ℒ. The tail has \|E−E'\| ≥ δ, integration by parts, ∫\|ℒ\|/(1+E'²) ≤ C | OK |
| 67 | Uniformity at E = 0 and ±1 | No step uses a non-resonance condition. The random walk may have a non-uniform equilibrium at E = 0; it is found by the iteration | OK |

### 11.3 Is the phrase "C^k at all scales above exp(−λ^{-1/12})" fair?

- **For k = 1: yes.** |𝒩(E+h) − 𝒩(E)| ≤ 3λ^{-C}h for h ≥ exp(−λ^{-1/12}).
- **For k ≥ 2: not as stated, but a small change of the statement makes it fair.** The error exp(−λ^{-1/12}) is much larger than h^k at h = exp(−λ^{-1/12}). So with this error the k-th differences are bounded by 2λ^{-C}h^k only for h ≥ 2exp(−λ^{-1/12}/k). But the proof gives more. The error in Step 2 is N_2^{-1/(7(k+2))} = exp(−λ^{-1/11}/(7(k+2))), and λ^{-1/11} = λ^{-1/132}λ^{-1/12}. So for small λ the error is ≤ exp(−(k+1)λ^{-1/12}). With this error the k-th differences with step h are ≤ 2λ^{-C}h^k for **all** h with exp(−λ^{-1/12}) ≤ h ≤ 1, and the phrase is right. (Fix M8.)
- In both cases one must say that the C^k norm is only bounded by a power of 1/λ. For k ≥ 2 this power cannot be dropped: near E = 0, on the scale λ² of the energy, the second derivative has the size λ^{-2} in my numerical test (Section 13, row 5). This is the known anomaly at the band centre.
- "Smooth at small scales" or "smooth for small λ" is not fair.

### 11.4 Comparison with Hart and Virág

Theorem 1 of arXiv:1506.06385 (Comm. Math. Phys. 355 (2017), 839-863) is quoted correctly: for γ < |E| < 2 − γ, 𝒩[E,E+h] ≤ (2/λ³)h^{1−460λ/γ}. For h ≥ e^{-1/λ} this is ≤ 2e^{460/γ}λ^{-3}h. The conclusion of the author is right: **for k = 1 and away from E = 0 Theorem E is weaker than what is known** (the scale e^{-1/λ} is much smaller than exp(−λ^{-1/12}), and the constant λ^{-3} is better). New are k ≥ 2 and, for all k, a neighbourhood of E = 0.

### 11.5 Can Theorem E be obtained more cheaply?

I tried three ways. All fail, so I believe that the result has content.
- *From known Hölder bounds.* If 𝒩 is mollified at scale h, a C^k norm λ^{-C} needs h ≥ λ^{C'}, and the error is then only a power of λ.
- *From perturbation theory.* Sadel and Schulz-Baldes (2010) and the earlier papers quoted there give smooth approximations with an error O(λ^{M+1}) for each fixed M. To get an exponentially small error one would have to let M grow with 1/λ and to control the small denominators e^{2iκn} − 1, |n| ≤ CM, near every rational κ/π with a small denominator. I did not find this in the literature.
- *From Bourgain's theorem for algebraic λ.* The C^k norms are not estimated in arXiv:1307.6867, and an arbitrary λ is close to a suitable algebraic number only up to a power of λ.

## 12. Proposition 6' and Theorem F (Furstenberg measure)

**Claim.** Proposition 6 holds with the explicit window N_1 ≤ |n| ≤ exp(λ^{-τ/12}), N_1 ≥ λ^{-m}, and C_0λ^{-7τ/8}log N_1 ≤ j ≤ 1/λ, for 0 < τ ≤ 1. Theorem F: for |E| ≤ 2 − δ and λ < λ_0(δ,k) every stationary measure ν_E has distance W_1 ≤ exp(−½λ^{-1/12}) from a measure with a density p, ‖p‖_{C^k} ≤ λ^{-C}.

| No. | Step | My derivation | Result |
| --- | --- | --- | --- |
| 68 | Exponent of the gain | τ' = τ/48. Displacement ≥ cλ^{τ'+5τ/12}. Gain per double step: the square, ϑ = 2τ/48 + 10τ/12 = τ/24 + 20τ/24 = 7τ/8 ≤ 7/8 < 1, so Cλ is smaller | OK |
| 69 | Window | For all j ≤ 1/λ the main part of G_j has its spectrum in [N_1/C, C exp(λ^{−τ/12})], and N_1/C ≥ λ^{−m+1} = λ^{−⌈8/τ'⌉−3}. The logarithm of the upper end is ≤ 2λ^{−τ/12} | OK |
| 70 | Range of j | C_0λ^{−7τ/8}log N_1 ≤ C_0λ^{−7τ/8−τ/12} = C_0λ^{−23τ/24}, below 1/λ for τ ≤ 1. For Theorem B: C_0λ^{−7τ/8}m log(1/λ) ≤ λ^{−τ} ≤ ℓ | OK |
| 71 | Theorem C, all frequencies | τ = 1, K = 2k+2. For **each single** n in the window put N_1 = \|n\|, f = e_{−n}. log\|n\| ≤ λ^{−1/12}, so j = ⌈C_0λ^{−7/8}log\|n\|⌉ ≤ C_0λ^{−23/24} + 1 ≤ 1/λ. m, C_0, λ_0 do not depend on n | OK. The number j depends on n; this is allowed, because ν_E is stationary for every j |
| 72 | Low frequencies in p | ≤ 3λ^{−m} frequencies with \|n\| ≤ λ^{−m}, each term ≤ λ^{−mr} | OK |
| 73 | High frequencies in p | \|n\|^r\|n\|^{−k−2} ≤ \|n\|^{−2} for r ≤ k; Theorem C is used for k + 2 | OK |
| 74 | Fejér kernel | 𝔽_N ≤ min(N, π²/(Nt²)) because \|sin(t/2)\| ≥ \|t\|/π. ∫𝔽_N\|t\|dt/2π ≤ (1/π)(1/(2N) + (π²/N)log(πN)) ≤ C log N/N | OK |
| 75 | Final error | C log N/N ≤ ½N^{−1/2}, N = ⌊exp(λ^{−1/12})⌋, so the error is ≤ exp(−½λ^{−1/12}) | OK |

**Remark 6 (recommended addition).** From the W_1 bound alone one gets ν_E(I) ≤ λ^{-C}|I| only for arcs with |I| ≥ exp(−¼λ^{-1/12}). The Fejér kernel gives more. For M = ⌊1/|I|⌋ and the centre θ_0 of I one has 1_I(θ) ≤ (π²/(4M))𝔽_M(θ − θ_0). So ν_E(I) ≤ (π²/(4M))Σ_{|n|<M}|\hat ν_E(n)| ≤ λ^{-C}|I| for every arc with |I| ≥ 2exp(−λ^{-1/12}). This is the natural meaning of "absolutely continuous at finite scales".

**Which question is this?** It is the question of the sheet **P262** (absolute continuity of ν_E at small λ) at finite scales. It does not give absolute continuity for any λ.

## 13. Computations for Part II

`audit/theoremEF_checks.py`, output `audit/theoremEF_checks_out.txt` (23 s, floating point).

| No. | What | Result |
| --- | --- | --- |
| 1 | Lemma E1 | ‖[Λ^s,T]Λ^{−s}‖/λ = 0.99, 1.98, 2.98, 3.97 for s = 1, …, 4, stable for λ = 0.1 to 0.01. ‖T − U‖/λ ≤ 0.50 |
| 2 | Lemma E2 | the best constant is 0.433 (s = 1) to 0.475 (s = 0.02); 0.028 is claimed |
| 3 | L and 𝒩 by the lazy walk (factor 3/2), by the stationary measure of the original walk, and by a simulation with 2·10^8 steps, at four pairs (E,λ) | the first two agree to 8 digits; the simulation agrees to its accuracy: E = 1, λ = 0.4: L = 0.028261 / 0.028278, 𝒩 = 0.666546 / 0.666546 |
| 4 | Proposition E5 | osc(T^jF)/(‖F‖_{C¹}‖U^j1‖_∞) ≤ 0.667 for j < 400 |
| 5 | Difference quotients of L and 𝒩 near E = 0 on the scale λ², λ = 0.2, …, 0.025 | order 1 is bounded; order 2 grows like 0.0094λ^{−2} (L) and 0.0021λ^{−2} (𝒩); order 3 like 0.0116λ^{−4} and 0.0042λ^{−4}. So the C^k norms in Theorem E must grow for k ≥ 2 |
| 6 | \|\hat ν_E(2k)\|, k = 1, …, 128 | fast decay for λ = 0.1 and 0.2 (about 2·10^{−12} for E = 0, λ = 0.1 at k = 128), slow decay for λ = 0.8 and 1.2 |

I also checked by hand a second way to Theorem E for 𝒩. By node counting 𝒩 = 1 − R/π, where R is the rotation number, that is, the mean displacement of the lifted walk. The displacement is a smooth function Ψ_E on the circle. So 𝒩_λ(E) can be defined as a constant plus a multiple of ((ΠT_E)^JΨ_E)(0), with the same estimates as for L_λ. This makes Section 5 (Thouless formula, Hilbert transform) unnecessary and confirms the result for 𝒩. Row 3 uses this formula.

## 14. Literature for Part II

| Source | What it gives | Relation |
| --- | --- | --- |
| Hart, Virág 2017, Theorem 1 | see Section 11.4 | covers k = 1 away from E = 0 |
| Bourgain, arXiv:1307.6867, Theorem and Section 4, item 2 | 𝒩 is C^k, and ν_E has a C^k density, for small algebraic λ with (0.4), (0.5) | all scales, special λ |
| Bourgain, arXiv:1101.2148, Theorems 1 and 2 | for δ_0 < \|E\| < 2 − δ_0: dimension of ν_E and Hölder exponent of 𝒩 tend to 1 for λ → 0 | weaker at finite scales than Hart-Virág |
| Bovier, Klein, J. Stat. Phys. 51 (1988), 501-517 (abstract read) | the formal expansion of the invariant measure in powers of λ is singular at every energy 2cos(πp/q); a modified expansion near these energies has finite coefficients to all orders; from this an expansion of the Lyapunov exponent and of the density of states | expansion in powers of λ, no estimate of an exponentially small error |
| Campanino, Klein, Comm. Math. Phys. 130 (1990), 441-456 (abstract and introduction read) | anomalies in the one-dimensional Anderson model at weak disorder | needs decay of the characteristic function of the potential, so Bernoulli is excluded |
| Sadel, Schulz-Baldes, Ann. Probab. 38 (2010), 2224-2257, Theorems 1 and 2, (8) | averaged Birkhoff sums and stationary measures up to O(λ^{M+1}) with smooth densities (Theorem 1), and up to O(λ) near a fixed rotation (Theorem 2); Lie groups acting on compact homogeneous spaces, Bernoulli allowed | errors are powers of λ; energy fixed; not mentioned in CONSTRUCTOR-2 and -3 (fix M9) |
| Schulz-Baldes, arXiv:math-ph/0607026 | Lyapunov exponents at anomalies of SL(2,R)-actions | the same |
| J. Li (see Section 6) | for a fixed λ: \hat ν_E(n) = O(\|n\|^{−ε}) for all n | no uniformity for λ → 0 |
| Kittle, arXiv:2305.05757, and the results on the sheet P262 | absolute continuity for certain rational and algebraic λ | special λ, no estimate of a density at finite scales that is uniform in λ |

**Is Theorem E, or its part k ≥ 2, already known?** I found no such statement. I looked at the arXiv papers that cite arXiv:1307.6867 and arXiv:1101.2148, and I searched for "smoothness of the integrated density of states", "Anderson-Bernoulli", "weak disorder". I could not get the full citation list of the paper by Hart and Virág.

## 15. Required fixes for Part II

**M7. CHANGES.md, after Corollary A'.**
Old: "So for each fixed small λ there is a lower bound for all frequencies above λ^{-m}, with a loss that depends only on the logarithm of the largest frequency. The constant λ^τ and the cut-off λ^{-m} do not depend on N_2."
New: "The constant λ^τ and the cut-off λ^{-m} do not depend on N_2. The bound is better than the general inequality (0.13) of arXiv:1307.6867 (displacement ≥ c|λ|‖f‖ for all f) as long as (log N_2)^5 < cλ^{-(1−τ)}. For a fixed λ and N_2 → ∞ it says nothing new." [Corrected in Section 23.5, F1: it must be c^{-1}λ^{-(1−τ)}.]

**M8. CONSTRUCTOR-2, Theorem E and the sentence after it.**
Old: "|𝒩(E) − 𝒩_λ(E)| ≤ exp(−λ^{-1/12}), |L(E) − L_λ(E)| ≤ exp(−λ^{-1/12}) for |E| ≤ 2 − δ."
New: "|𝒩(E) − 𝒩_λ(E)| ≤ exp(−(k+1)λ^{-1/12}), |L(E) − L_λ(E)| ≤ exp(−(k+1)λ^{-1/12}) for |E| ≤ 2 − δ."
Old: "𝒩 looks like a C^k function at all scales h ≥ exp(−λ^{-1/12}); for example its k-th differences with step h are at most λ^{-C}h^k + 2^k exp(−λ^{-1/12})."
New: "𝒩 looks like a C^k function with norm at most λ^{-C} at all scales h ≥ exp(−λ^{-1/12}): its k-th differences with step h are at most 2λ^{-C}h^k for exp(−λ^{-1/12}) ≤ h ≤ 1."
Old (end of Step 2): "≤ N_2^{-1/(7(k+2))} ≤ exp(−λ^{-1/12})"
New: "≤ N_2^{-1/(7(k+2))} ≤ exp(−(k+1)λ^{-1/12}), because λ^{-1/11} = λ^{-1/132}λ^{-1/12}". (The same words at the end of Section 4: N_2^{-1/6} ≤ exp(−(k+1)λ^{-1/12}).)
Variant, and my recommendation for the paper (fix P4): keep Theorem E as it is, because this is literally the statement that was reconstructed independently, and give the smaller error only in the sentence after it.

**M9. CONSTRUCTOR-2 and CONSTRUCTOR-3, "What was known".** Add: "Weak disorder expansions (A. Bovier, A. Klein, J. Stat. Phys. 51 (1988), 501-517; C. Sadel, H. Schulz-Baldes, Ann. Probab. 38 (2010), 2224-2257, and the references there) approximate the invariant measure and L by smooth objects with errors that are powers of λ. The new point is an error that is smaller than every power of λ." In CONSTRUCTOR-3 add also: "For a fixed λ, \hat ν_E(n) = O(|n|^{-ε}) for all n (J. Li, arXiv:1811.06484). For certain rational and algebraic λ the measure ν_E is absolutely continuous (sheet P262)."

**M10. CONSTRUCTOR-3, Section 3.**
Old: "the Furstenberg measure looks like a measure with a C^k density at all scales above exp(−½λ^{-1/12})."
New: "the Furstenberg measure is close to a measure with a C^k density: the distance W_1 is at most exp(−½λ^{-1/12}), and ν_E(I) ≤ λ^{-C}|I| for all arcs I with |I| ≥ 2exp(−λ^{-1/12})." (With the proof in Remark 6 above.)

**M11. CONSTRUCTOR-2, wording.** In Sections 3 and 4 the letter E has two meanings (energy and expectation). The author says so in CONSTRUCTOR-3. In a final text use 𝔼 for the expectation. (Done in the paper.)

## 16. Labels and public sentences for Part II

**Theorem E: partial progress on P183** (Lipschitz or better regularity of the density of states). The status of that sheet stays PARTIALLY SOLVED. On **P263** it is not progress on the question itself. It may be mentioned there in one sentence as a consequence of the contraction in the window. My advice is to put the full statement on P183 and not as "Theorem 1" on P263. (The coordinator decided to keep it on P263 with a cross-reference on P183. This is also correct; see Section 19.)

Accepted sentence: "For every sufficiently small coupling λ, without arithmetic conditions, the integrated density of states and the Lyapunov exponent of the Anderson-Bernoulli model on |E| ≤ 2 − δ differ by at most exp(−λ^{-1/12}) from functions whose C^k norm is at most a power of 1/λ. This is a statement at finite scales: it does not show that the integrated density of states is Lipschitz, or C^k, for any new λ. For k = 1 and away from E = 0 a stronger statement was known (Hart and Virág, 2017)."

**Theorem F: remark only on P262** (absolute continuity of the Furstenberg measure). One sentence on P263 is also possible.

Accepted sentence: "For every sufficiently small λ and |E| ≤ 2 − δ, the Furstenberg measure is within exp(−½λ^{-1/12}) (Wasserstein distance) of a measure with a density whose C^k norm is at most a power of 1/λ. This does not show that the Furstenberg measure is absolutely continuous."

**Corollary A'** has no own label. It gives the longer window in the public sentence for P311: with the parameter τ/2 the gap λ^τ holds for λ^{-m} ≤ |n| ≤ exp(λ^{-τ/10}), m = ⌈16/τ⌉ + 3.

Status words: Theorem F and Corollary A' (and Theorems A to D) have this audit only. Theorem E depends on Corollary A'; a reconstruction of Theorem E with the gap as a hypothesis does not confirm the gap itself. So the sentence "Theorem E was reconstructed independently" must always contain "with the gap theorem as a hypothesis".

Not accepted: "the density of states is C^k (or Lipschitz) for all small couplings"; "smooth at all scales"; "up to exponentially small errors 𝒩 is smooth with bounded norms"; "the Furstenberg measure is absolutely continuous at small coupling".

# Part III. The paper, the second proof of Theorem E, and the texts for the sheets

| Text | sha256 | Verdict |
| --- | --- | --- |
| Paper `papers/p311-gap-window-anderson-bernoulli.tex`, version 1 (13:46 UTC, 17 pages), copy `audit/paper-frozen-1352.tex` | `2617fe84471f441cdcef7e774f3d69964a14597431673563321291070bab0d2f` | replaced by version 2 |
| Paper, version 2 (14:00 UTC, 18 pages), copy `audit/paper-frozen-1400.tex` | `3cc944c6e64eed0fbba72b3d767585c31cbeb5ebe3e15849548be4be4ebf97c9` | **VALID WITH MINOR FIXES** (Sections 17 and 18) |
| `BLIND-E.md` (second proof of Theorem E), copy `audit/BLIND-E-frozen-1412.md` | `6d270673034fcd5025813ea7e049c78c5d14ac69de6eda4e58fefc0708271171` | **VALID** (Section 17.5) |
| `SHEET-TEXT.md`, fourth version (14:04 UTC), copy `audit/SHEET-TEXT-frozen-1410.md` | `38c29cd587cfc12b3e32783d4cbd0ba661f3fa8afb805658f1bb825fb45291f9` | the mathematical statements are right; the descriptions need the fixes of Section 19 |

## 17. The paper

### 17.1 Verdict: VALID WITH MINOR FIXES

I read the printed text of version 1 twice and of version 2 twice, line by line. All five theorems are proved. I found **no gap and no error in any proof**. All required fixes are about the title, the description of what is new, one undefined constant, and the credits.

Which theorem is which: Theorem 1 = Corollary A' (with (1.6) it contains Theorem A); Theorem 2 = Theorem B with the window of Proposition 6'; Theorem 3(a) = Theorem C, 3(b) = Theorem F; Theorem 4 = Theorem E; Theorem 5(a), (b) = Theorem D(a), (b).

The most serious points, in this order:

1. **Section 1.3 describes the open problem wrongly** (fixes P1, P2, P3). It says that the bound of Theorem 1 "tends to zero, like (log N)^{-5}" for a fixed λ, and "to remove this loss one would need a spectral gap for non-algebraic generators". But a bound without any loss, c|λ|, is known for all f. It is (0.13) of Bourgain's paper, and it is Lemma 16 of this very paper. So for a fixed λ and N → ∞ Theorem 1 is weaker than Lemma 16. What is open is to keep the much larger constant λ^τ for all high frequencies.
2. **The title is Bourgain's conjecture** (fix P0). Bourgain conjectures "a restricted spectral gap [...] without arithmetical assumptions on λ". "Restricted" means there: for **all** f without low frequencies. The title says "a restricted spectral gap without arithmetic conditions". A reader who knows the source will think that the conjecture is proved.
3. **"At all scales h ≥ exp(−cλ^{-1/12})"** (fix P4). The constant c is not defined there. With an absolute constant c the sentence does not follow from Theorem 4 if k > 1/c. One added sentence repairs this, because the proof gives a smaller error than the theorem states.
4. **Credits** (fix P6): the decay of the Fourier coefficients for a fixed λ (J. Li) is not mentioned; Theorem 2 of Sadel and Schulz-Baldes has more hypotheses than the text says.
5. **Provenance** (fix P5): Theorems 1, 2, 3 and 5 have this audit only.

### 17.2 Item-by-item check of the printed proofs

The numbers in brackets are the rows of Parts I and II where the derivation is written in more detail. Here I list what is printed and what I checked again in the printed form.

**Section 1**

| No. | Item | What I checked | Result |
| --- | --- | --- | --- |
| 76 | Setting, (1.1), (1.2) | τ_g' = \|ge(θ)\|^{-2}; ρ is unitary for dθ/2π; g_± is the transfer matrix of ψ(n+1)+ψ(n−1)+λV_nψ(n) = Eψ(n), with the sign of λ irrelevant by symmetry | OK |
| 77 | Quotations | The three quotations of [Bo14], the one of [Bo12], the arithmetic conditions (0.3) to (0.5), (1.3) = (0.12), and (1.4) = (5.6), compared with the TeX sources word for word. The slip "\|n\| > K(λ)" is really there | OK |
| 78 | (1.6) | Theorem 1 with τ/2 and N = exp(λ^{-τ/10}): λ^{τ/2}(λ^{-τ/10})^{-5} = λ^τ, m = ⌈16/τ⌉ + 3 | OK |
| 79 | (1.7) | 5(b) with the largest integer k < 1/(100τ): then k ≥ 1/(100τ) − 1, k ≥ 2 because τ < 1/200, and 1/(100k) > τ, so λ^{1/(100k)} < λ^τ/8 for small λ. So K > λ^{−k+1} ≥ λ^{2−1/(100τ)} | OK |
| 80 | The three remarks after Theorem 5 | (a): for every power k. "The right order as τ → 0" follows from (1.7) at E = 0 | OK |
| 81 | (1.8) and Halperin's bound | [HV17, Theorem 1] and [Bo14, (0.1)] in the sources. For h ≥ e^{-1/λ}: h^{-460λ/γ} ≤ e^{460/γ} | OK |

**Section 2 (Proposition 6)**

| No. | Item | What I checked | Result |
| --- | --- | --- | --- |
| 82 | Step 1, (2.1) | The bilinear part and the error of log[e^P,e^Q]; ‖P‖ ≤ C_kn_1⋯n_js^j ≤ C_ks^{1−τ_1}; the length: \|w_{j+1}\| ≤ 2\|w_j\| + 2R; the elements X, H, 2X, 2H, 4X and Y, −H, 2Y, −2H, 4Y [1 to 3] | OK |
| 83 | Step 2, (2.2) | n ≤ ½R^k, digits, t² ≤ C_k(Rs)^kt, rounding error c_ks^k [4] | OK |
| 84 | Step 3, (2.3) | (7/2)(1−τ_1) < 4 ≤ τ_1ρ gives (1−τ_1)(k+1) < ρ; Rs ≥ ½s^{1−τ_1}; the errors s^k, s^{k+1}, s^{1−τ_1}s^ρ are ≤ s^{ρ+1/2} because τ_1 ≤ ½ [5] | OK |
| 85 | Step 4 | The order of the factors: g = g'w, w = w_I⋯w_1w_0, ‖g'−1‖ ≤ s^{M+1}, so ‖g−w‖ ≤ 2s^{M+1} ≤ s^M [6] | OK |
| 86 | Step 5 | Zero diagonal in the basis x, x^⊥; [H, (α/2)X − (β/2)Y] = αX + βY; ‖Q‖ ≤ ½‖Z‖^{1/2}; 4ε_i^{1/2} ≤ 4s^{ρ_0+1/2} ≤ s^{ρ_0}; the identity for [a,b] − 1; \|w_{i+1}\| ≤ 5L_i [7 to 9] | OK |
| 87 | Step 6 | C_1²ε_{i+1} = (C_1²ε_i)^{3/2}; ε_{i−1} > ε; (3/2)^A = 5; the case ε ≥ ε_0 [10, 11] | OK |

**Section 3 (Lemma 7) and Section 4 (Theorem 1)**

| No. | Item | What I checked | Result |
| --- | --- | --- | --- |
| 88 | (3.1), (3.2) | The generator of ρ_{exp(tM)} is −(ξ_M∂_θ + ½ξ_M'); ξ_X = −sin²θ, ξ_Y = cos²θ [12, 13] | OK |
| 89 | Lemma 7 (i), (ii), (3.3) | Displacement θ − η_j + O(dN^{-1/2} + d²); the errors r_j; the shift of χ_j [14] | OK |
| 90 | Lemma 7 (iii) | Vector-valued commutator; ½\|nη_j\| between 1/16 and 5/4; the constants c²/2 and c²/4 [15, 16] | OK |
| 91 | (4.1) | ‖f−ρ_uf‖ and ‖f−ρ_vf‖ are both at most the displacement, D(f) is their sum, so the factor ½ is right [17] | OK |
| 92 | Lemma 8 | The matrix coefficient from n to n ± 2: O(‖M‖(1+\|n\|))·O(2^{-l}) for \|n\| ~ 2^l; Duhamel. It holds on all of L² [48] | OK |
| 93 | Proposition 9 | ≤ 2 log N blocks; d_l ≤ 2λ^m ≤ s^{8/τ}; log(d_l^{-3/2}) ≤ 2 log N; ‖f_l−ρ_wf_l‖ ≤ ‖f−ρ_wf‖ + Cd_l‖f‖; 4W²D² per block; 8W²(log N)D² in total; A + ½ = 4.47 < 5; λ_0 depends only on τ, not on N and E [45 to 51] | OK |
| 94 | Remark 10 | With u, v themselves the commutator costs Cλ per block | OK |

**Section 5 (Theorems 2 and 3)**

| No. | Item | What I checked | Result |
| --- | --- | --- | --- |
| 95 | (5.1), (5.2) | S_Eg_0S_E^{-1} = R_κ; the perturbation is ±λ(1,0)^T(1, cot κ); M² = 0; products of ≤ 1/λ factors are bounded [22] | OK |
| 96 | (5.3), (5.4) | P − Q = O(λ) from \|(τ')^{1/2} − 1\| ≤ Cλ; P² − Q² = P(P−Q) + (P−Q)Q; the conjugation by τ_{S_E} [23] | OK |
| 97 | Lemma 11 | In both cases \|n\| and \|n'\| differ by the factor 2B², so \|nτ_g'−n'\| ≥ c(\|n\|+\|n'\|); K+2 partial integrations; Hilbert-Schmidt norm ≤ CN_1^{-K-1}; N_2 = ∞ is allowed [25] | OK |
| 98 | Lemma 12 (new in the paper) | N_1/(2B²) ≥ λ^{−m+1} = λ^{−⌈8/τ⌉−3}, the cut-off of Proposition 9. The factor 2 in Proposition 9 pays for log(2B²N_2) and for ‖f'‖ ≥ (1−Cλ^m)‖F‖. The error 4Cλ^m is small against λ^{τ+5}, because m ≥ 12 | OK |
| 99 | Lemma 13 | Parallelogram law twice; the two cases β ≤ 2α and β > 2α; h = g_+ug_+^{-1} = 1 + s(e,1)^T(−1,e) with e = E+λ; n_Ehn_E^{-1} = 1 − sY = v^{-1}; n_Eun_E^{-1} = u; the constant 1/36 [24] | OK |
| 100 | Proposition 14 (new form) | F_j is an average of functions (f∘τ_q), q = S_E^{-1}w, ‖q‖ ≤ C, so Lemma 11 holds for every j ≤ 1/λ. τ' = τ/48, m − 1 = ⌈8/τ'⌉ + 4 is what Lemma 12 needs. ϑ = 2τ/48 + 10τ/12 = 7τ/8. ‖Q²F_j‖ ≤ (1−cλ^ϑ)‖F_j'‖ + ‖F_j''‖ ≤ (1−cλ^ϑ)‖F_j‖ + 2‖F_j''‖. Even and odd j separately. The sum of the errors is ≤ Cλ^{-ϑ}N_1^{-K-2}‖f‖ [68 to 70] | OK. The linear recursion is simpler than the case distinction of CONSTRUCTOR.md, and it is right |
| 101 | Theorem 2 | C_0λ^{-7τ/8}m log(1/λ) ≤ ⌈λ^{-τ}⌉ ≤ 1/λ for small λ [28] | OK |
| 102 | Theorem 3(a) | 7/8 + 1/12 = 23/24; j depends on n, which is allowed; ‖F‖_∞² ≤ C(‖F‖² + ‖F‖‖F'‖) ≤ C\|n\|^{-2k-1} [29, 71] | OK |
| 103 | Theorem 3(b) | 2λ^{-m} low frequencies with terms ≤ λ^{-mr}; \|n\|^r\|n\|^{-k-2} ≤ \|n\|^{-2}; Fejér kernel ≤ min(N, π²/(Nt²)); C log N/N ≤ exp(−½λ^{-1/12}) [72 to 75] | OK |

**Section 6 (Theorem 4)**

| No. | Item | What I checked | Result |
| --- | --- | --- | --- |
| 104 | Lemma 15 | [Λ^σ,Θ] = O((1+\|n\|)^σ); energy estimate; Duhamel; the translation by κ [53, 54] | OK |
| 105 | Lemma 16 | n = ⌈2/s⌉ ≤ 3/s for s ≤ 1; ping-pong: the sets τ_{a^j}Ω_1, j = 0, 1, 2, are disjoint; 3 ≤ 2 + 12nε; ε ≥ s/36 = λ/18. The two circles \|cos\| = \|sin\| have measure 0 [55] | OK |
| 106 | Lemma 17 | (1/9)(a² + b²) ≥ (1/18)(a+b)²; (4.1) gives 1/72; Lemma 12 with q = S_E^{-1}, τ = 1/44, m = 356: D ≥ λ^{1/44+5/11}‖F‖ = λ^{21/44}‖F‖; T − U = O(λ) ≪ λ^{21/22} [56] | OK |
| 107 | Proposition 18, (6.1), (6.2) | F_j for j ≥ 1 has no frequencies above N_2; Λ^σF_j^♯ has its spectrum in the window; geometric sum λ^{-ϑ}; for T the L² norms are bounded through the sup norm; the coefficient of S_j is ≤ ½ [57, 58] | OK. λ_0 depends on σ; only σ ≤ k + 2 is used |
| 108 | Proposition 19 | β is finite, U is positive, β ≤ 2 max‖v_j‖_∞; \|F(φ)−F(φ')\| ≤ C‖F‖_{C¹}\|sin(φ−φ')\|^{1/2} for π-periodic F; Cauchy-Schwarz [59, 60] | OK |
| 109 | (6.3), (6.4) | The number of factors ≠ 1 is binomial with mean 2j/3; ∫log\|cos θ\|dθ/2π = −log 2; T^i for i ≥ J is an average of T^J; cλ²J ≥ c/λ [61, 62] | OK |
| 110 | Lemma 20 | ≤ (J+1)^r terms; spaces H^{1+r} → H^1; J + 1 ≤ 3λ^{-3} [63] | OK |
| 111 | Step 1, (6.5) | log\|x+iη\| is the Poisson integral of log\|x\|; second differences for \|t\| ≤ δ; C^2 bound of L^♯ (r ≤ k+1, k ≥ 1); "first for almost every E and then for all E" by monotonicity [64] | OK |
| 112 | Step 2 | h = ε_1^{1/(k+2)}; λ^{-C}h + Cε_1 is even ≤ exp(−(k+1)λ^{-1/12}) for small λ, because λ^{-1/11} = λ^{-1/132}λ^{-1/12} [65] | OK. This is used in fix P4 |
| 113 | Step 3 | ℒ^{(r)} for r ≤ k+1; ℒ' = π𝒯n_h; 𝒯² = −1 on L²; the tail has \|E−E'\| ≥ δ; no boundary terms at infinity [66] | OK |

**Section 7 (Theorem 5)**

| No. | Item | What I checked | Result |
| --- | --- | --- | --- |
| 114 | Lemma 22(a), (b) | min of e^t(1+t²) on \|t\| ≤ ½ is 0.758 > 0.6; so \|n\| ≤ N/2 is allowed if τ' is close to 1 [30, 31] | OK |
| 115 | Lemma 22(c) | y = 𝖯e^t; three derivatives cannot vanish at one point; van der Corput with ≤ C intervals [32, 33] | OK |
| 116 | Lemma 22(d) | Real-analytic phase; the pole of the Möbius map; the affine case; compactness [34] | OK |
| 117 | (7.1), (7.2) | g_± = (1±λX)J_0; J_0XJ_0^{-1} = −Y; J_0YJ_0^{-1} = −X; ‖M_i‖ ≤ binom(L,i) ≤ L^i; (2L^i+1)^4 ≤ (3L^i)^4; \|B_L\| ≤ 2(3L)^{4k²} [35] | OK |
| 118 | Parameters | 3L = 15R ≤ λ^{-1/(48k)}, so (3L)^{4k} ≤ λ^{-1/12}; Lλ ≤ λ^{1/2}; the product of R quotients is ≤ \|B_{2R}\| [36] | OK |
| 119 | Near orthogonality, (7.3) | tr M_j = 0; ‖M_j‖ ≥ 1; Nμ ≥ λ^{-1/2} ≥ 1; (k−j−½)/3 ≥ (k−j)/6; row sums ≤ Cλ^{1/12} [37] | OK |
| 120 | The function | Words gw_γ have length ≤ 2R ≤ L/2; ≤ ζ\|B_r\| boundary terms; ‖ψ_γ‖ ≤ CL^kλ^{1/2} ≤ λ^{1/4}; four inner products [38] | OK |
| 121 | Frequencies | \|B_r\| ≤ 2(6R)^{4k²} ≤ 2λ^{-k/12}; N/2 = ½λ^{-k+1/2} > λ^{-k+1} [39] | OK |
| 122 | Remark 23 | u^{±1} = 1 ± sX, v^{±1} = 1 ± sY: the same expansion without J_0, integer matrices, the same count | OK |
| 123 | Theorem 5(a) | The kernel is nilpotent, the image cyclic; order of the limits: ε, A, words, then λ → 0; F = ρ_{S_E}f; f_1 = F∘τ_{S_E}; the constant C(E); the smooth factor does not change the frequency estimate [40 to 42] | OK |

### 17.3 Statements and credits

| Place | Check | Result |
| --- | --- | --- |
| Title | see 17.1, point 2 | **fix P0** |
| Abstract | All claims are right, but "Beyond the window we lose a power of the logarithm of the frequency" suggests that the conjecture is proved up to a logarithm | **fix P1** |
| Section 1.1, last sentence "We also show that the lower end of the window has the right form" | Vague; right for E = 0 and small τ | optional P10 |
| Theorems 1 to 5 | They agree with the proved statements. All dependencies of the constants are stated | OK |
| After Theorem 4 | see 17.1, point 3 | **fix P4** |
| Section 1.3 | see 17.1, point 1. The rest of the section (no smoothness, no Lipschitz bound, no absolute continuity for any λ) is exactly right | **fix P2** |
| Section 1.4, Dolgopyat and Varjú | Theorems A.2, A.3 and Theorem 6, the definition of gap_r and the quotation "without significant changes" agree with the sources | OK |
| Section 1.4, "a statement of the same kind, with a worse exponent" | For SL_2(R) on the circle the known bound has no logarithm at all | **fix P3** |
| Section 1.4, Hart and Virág | Theorem 1 is quoted correctly. "For k = 1 and away from E = 0 [...] follows from (1.8), even at smaller scales" is right | OK |
| Section 1.4, Sadel and Schulz-Baldes | Theorem 1 and (8) are right. Theorem 2 has further hypotheses: a transitivity condition, and either "R and 𝒫 are Diophantine and the manifold is K/H with compact Lie groups" or "f has only low frequencies" | **fix P6(a)** |
| Section 1.4, Bourgain Section 4 and Kittle (new in version 2) | [Bo14, Section 4, item 2]: "the Furstenberg measure is absolutely continuous with C^k-density": right. Kittle's Theorem 1.6 (entropy, Lyapunov exponent, splitting rate) is described correctly, and the number is right | OK |
| Section 1.4, missing | J. Li: for a fixed λ the coefficients \hat ν_E(n) decay like a power for all n | **fix P6(b)** |
| Remark 21, second part (new in version 2) | see 17.5 | OK |
| Provenance | Honest. The audit sentence is missing, as announced | **fix P5** |
| Bibliography | All entries agree with Crossref and arXiv ([SVW98]: only through Bourgain's bibliography) | OK |
| The size of λ_0 | Not mentioned. The window (1.6) is empty for all λ of practical size | **fix P7** |

The pdf of version 2 has the same numbering as the TeX file, no open references, and no visible layout problem.

### 17.4 The changes that the author announced

`PAPER-VERSION.txt` lists six places where version 1 differs from the frozen texts, and four changes in version 2. I compared version 1 and version 2 with `diff`: there are no other changes. No statement and no proof was changed in version 2.

| Place | Result |
| --- | --- |
| 1. Section 5, Lemma 12, Proposition 14, linear recursion | OK (rows 98, 100) |
| 2. Section 4, Proposition 9, factor 2, power 5 | OK (row 93) |
| 3. Lemma 16, short proof | OK (row 105) |
| 4. Section 6, parameters | OK (rows 106 to 113) |
| 5. Section 7, R, L = 5R, J_0; Remark 23 | OK (rows 117 to 122) |
| 6. Section 1.4, credits | OK, except P3 and P6 |
| a, b, c, d (version 2) | OK (17.3 and 17.5) |

### 17.5 The second proof of Theorem 4 (`BLIND-E.md`, Remark 21)

I read `BLIND-E.md` only after the verdict on Theorem E was written. Then I checked it line by line. **It is a complete and correct proof of Theorem 4**, with Theorem 1 as a hypothesis. Its statement and its hypothesis agree word for word with Theorem 4 and Theorem 1. I cannot check that the other agent did not see the first proof; the text looks like it, because the method is different.

| No. | Item | What I checked | Result |
| --- | --- | --- | --- |
| 124 | Lemma 1 | A^{-1}g_±A = u_{±ε}R_φ with ε = λ/sin φ, ‖A‖² ≤ 2/sin φ | OK, also numerically |
| 125 | Lemma 2 | Frequencies of ρ_AF outside [λ^{-m}, N_2]: ≤ CN_1^{-2} and ≤ CN_2^{-2}. γ = λ^{1/24}(λ^{-9/100})^{-5} = λ^{59/120}. Re⟨F−TF,F⟩ = ¼Σ‖F−ρF‖² ≥ γ²/32·‖F‖² | OK |
| 126 | Lemma 3, (6.1) | D^s(σ'·f∘σ) by induction; every monomial of c_{s,i} has a factor D^lσ, l ≥ 2 | OK |
| 127 | Lemma 4 (growth, uniform near E = 0) | (7.2); the sums S_2, S_4; case 1: ≥ (3/32)nε² − Cnε⁴; case 2: χ = cos²2α, χ'' = 8 − 16cos²2α, the variance of ξ_j is in [ε²/2, ε²]. My numbers: the minimum over θ of 𝔼log\|we(θ)\|/(nε²) is 0.1037 to 0.1245 | OK |
| 128 | Lemma 5 | κ = Q^{-2}; 𝔼e^{-t} ≤ 1 − 2κ + κ²Q² = 1 − κ; K_0 = en/κ ≤ Cλ^{-4}; the bounds for \|f^(l)\| | OK |
| 129 | Proposition 6 | The splitting f = f_l + f_h; Cλ ≤ γ²/64; low frequencies through Lemma 5; (1−Π)Pf ≤ 2N^{-s}‖f‖_s | OK |
| 130 | Lemmas 7 and 8 | η − Pη = (1−Π)Pf_E dθ; derivatives in E cost one derivative in θ each, s ≤ k+1−j | OK |
| 131 | Lemma 9 | Furstenberg's formula; sign changes and Jacobi's rule; the two lifts agree at E = 0, λ = 0 and so everywhere | OK |
| 132 | End of the proof, exponents c < 1/10 | λ/γ² = λ^{1−2τ−10b} → 0 | OK |
| 133 | Remark A, exponents c < 1/5 | First order term of P* − Q*: (λ/4)b(θ)(ρ_+F − ρ_-F), b bounded. 𝒟²/8 − Cε𝒟‖F‖ ≥ 𝒟²/16 − C'ε²‖F‖². My numbers: the rest is ≤ 0.44λ²‖F‖ | OK |
| 134 | Remark 21, last sentences | Theorem 3(b) with f_E in place of p: this is Lemma 7 of `BLIND-E.md`, with ‖f_E‖_{C^k} ≤ λ^{-C} from Proposition 6. f_E is smooth in E and may be negative | OK |

My script `audit/blindE_checks.py` (7 s) solves the truncated equation. For E = 1, λ = 0.4 it gives L = 0.02826097 and 𝒩 = 0.66654607. These are the same 8 digits as with the iteration of the lazy walk (Section 13, row 3). It also gives λ²‖(1−ΠP*)^{-1}‖ ≤ 0.5 in the H¹ norm for λ ≤ 0.3, so the inverse is only polynomially large, also at E = 0.

So Theorem 4 now has two different proofs from Theorem 1. **But Theorem 1 itself has only this audit.** If Theorem 1 were wrong, both proofs would fail.

## 18. Fixes for the paper

The old strings are copied from version 2; each of them occurs exactly once. Line numbers refer to `audit/paper-frozen-1400.tex`. I put the new wording of P0 to P8, P10 and P12 into a temporary copy: it compiles without errors and without undefined references, and the paper still has 18 pages. No theorem number changes.

### Required

**P0. Title** (line 39; the same in `pdftitle`, line 5, and on the sheets P263 and P311).
Old:
```latex
{The Anderson--Bernoulli model at small coupling:\\ a restricted spectral gap without arithmetic conditions\\ and the density of states at finite scales}
```
New:
```latex
{The Anderson--Bernoulli model at small coupling:\\ a spectral gap in a window of frequencies\\ and the density of states at finite scales}
```

**P1. Abstract** (line 49).
Old:
```latex
Beyond the window we lose a power of the logarithm of the frequency.
```
New:
```latex
For a fixed $\lambda$ the window contains only finitely many frequencies, so the conjecture itself stays open.
```

**P2. Section 1.3** (line 160, the first four sentences).
Old:
```latex
The two suggestions of Bourgain remain open for frequencies above the window. For a fixed small $\lambda$, Theorem~\ref{thm:gap} gives a lower bound that tends to zero, like $(\log N)^{-5}$, when $N\to\infty$. To remove this loss one would need a spectral gap for non-algebraic generators. Bourgain calls this ``a major problem in this area of group expansion'' \cite[Section~0]{Bo14}, and we have nothing to say about it.
```
New:
```latex
The two suggestions of Bourgain remain open. For a fixed small $\lambda$ the window in \eqref{eq:window} contains only finitely many frequencies, so neither \eqref{eq:gap} nor \eqref{eq:contr} is proved here for any new $\lambda$. Above the window Theorem~\ref{thm:gap} gives little. By a general inequality of Shubin, Vakilian and Wolff \cite{SVW98}, see \cite[(0.13)]{Bo14},
\[
\|f-\rho_{g_+}f\|+\|f-\rho_{g_-}f\|\ge c\lambda\|f\|\qquad\text{for all }f\in L^2(\Ss)
\]
with an absolute constant $c>0$; Lemma~\ref{lem:general} and \eqref{eq:Dg} give $c=\frac1{36}$ for $\lambda\le\frac12$. So \eqref{eq:thmgap} is new only as long as $(\log N)^5<36\lambda^{-(1-\tau)}$. For a fixed $\lambda$ and $N\to\infty$ it is weaker than what is known. The open problem is the lower bound $\lambda^\tau$, which is much larger than $\lambda$, for a fixed $\lambda$ and for all $f$ without frequencies below some $K(\lambda)$. The known proofs need arithmetic information on the generators. Bourgain writes that ``it is a major problem in this area of group expansion to treat non-algebraic generators'' \cite[Section~0]{Bo14}, and we have nothing to say about it.
```
(The rest of Section 1.3, from "Consequently", stays.)

**P3. Section 1.4** (line 167, the last two sentences of the paragraph).
Old:
```latex
For a fixed $\lambda$, \eqref{eq:thmgap} is a statement of the same kind, with a worse exponent, for $\SL_2(\R)$ acting on the circle. What is new here, as far as we know, is the uniformity for $\lambda\to0$, that is, the gap $\lambda^\tau$ above the cut-off $\lambda^{-m}$, together with its consequences and the lower bounds for the cut-off.
```
New:
```latex
For $\SL_2(\R)$ acting on the circle there is even a bound without any logarithm, but only with a constant of the size of $\lambda$; see Section~\ref{subsec:scope}. What is new here, as far as we know, is the constant $\lambda^\tau$ in place of $\lambda$, for all small $\lambda$, above the cut-off $\lambda^{-m}$ and up to $\exp(\lambda^{-\tau/10})$, together with its consequences and the lower bounds for the cut-off.
```

**P4. After Theorem 4** (line 140, the first two sentences).
Old:
```latex
So $\cN$ behaves like a $C^k$ function at all scales $h\ge\exp(-c\lambda^{-1/12})$. For example, the $k$-th differences of $\cN$ with step $h$ on $I$ are at most $\lambda^{-C}h^k+2^k\exp(-\lambda^{-1/12})$ in absolute value.
```
New:
```latex
So $\cN$ behaves like a $C^k$ function with norm at most $\lambda^{-C}$ at all scales $h\ge\exp(-\lambda^{-1/12})$: for $\exp(-\lambda^{-1/12})\le h\le1$ and small $\lambda$ the $k$-th differences of $\cN$ with step $h$ on $I$ are at most $2\lambda^{-C}h^k$ in absolute value. For $k\ge2$ this needs a slightly smaller error than in the theorem. The proof gives $\exp(-(k+1)\lambda^{-1/12})$ in place of $\exp(-\lambda^{-1/12})$, because, up to factors $\lambda^{-C}$, the errors in Section~\ref{sec:dos} are powers of $\exp(-\lambda^{-1/11})$ with positive exponents that depend only on $k$.
```
Why this is right: row 112, and h^k ≥ exp(−kλ^{-1/12}), so 2^k exp(−(k+1)λ^{-1/12}) ≤ 2^k exp(−λ^{-1/12})h^k ≤ λ^{-C}h^k. The second proof gives the same (every c < 1/5, and 1/5 > 1/12). Theorem 4 itself stays as it is, so the statement is still literally the one that was reconstructed. With this sentence the phrase "at all scales above exp(−λ^{-1/12})" is fair everywhere, if "with norm at most a power of 1/λ" is added.

**P5. Provenance** (line 782).
Old:
```latex
\gate{GATE: audit} Theorem~\ref{thm:dos} was also proved independently by another AI agent, which saw only its statement and, as a hypothesis, the statement of Theorem~\ref{thm:gap}; see Remark~\ref{rem:exponents}. There is no independent reconstruction of the other theorems.
```
New:
```latex
Another AI agent checked all proofs of this paper line by line in a hostile audit (22 December 2026) and found no error in them. Theorem~\ref{thm:dos} was also proved independently by a third AI agent, which saw only its statement and, as a hypothesis, the statement of Theorem~\ref{thm:gap}; see Remark~\ref{rem:exponents}. Theorems~\ref{thm:gap}, \ref{thm:contr}, \ref{thm:furst} and~\ref{thm:lower} were not reconstructed independently: for them the audit is the only check.
```
The sentences before and after it ("The proof was generated using Grok Bot using Grok Build." and "The paper is unrefereed, and no human has checked the proof.") are right and must stay.

**P6. Credits** (line 179).
(a) Old:
```latex
For more general $R$ they find the term with $i=0$ \cite[Theorem~2]{SS10}.
```
New:
```latex
For more general $R$ they find the term with $i=0$ under further hypotheses, for instance Diophantine conditions on $R$ \cite[Theorem~2]{SS10}.
```
(b) Add before "For the algebraic couplings of \cite{Bo14}":
```latex
For a fixed $\lambda$ one knows that $\hat\nu_E(n)=O(|n|^{-\eps})$ for all $n\ne0$, with some $\eps>0$ that depends on $\lambda$ and $E$ (J.~Li \cite{Li22}). The point of Theorem~\ref{thm:furst}(a) is the arbitrary power and the uniformity for $\lambda\to0$, but only in a window.
```
and the entry
```latex
\bibitem[Li22]{Li22} J.~Li, \emph{Fourier decay, renewal theorem and spectral gaps for random walks on split semisimple Lie groups}, Ann. Sci. \'Ec. Norm. Sup\'er. (4) \textbf{55} (2022), no.~6, 1613--1686; arXiv:1811.06484.
```

**P7. The size of λ_0.** Add at the end of Section 1.3:
```latex
The numbers $\lambda_0$ in our theorems are not explicit, and they are extremely small. For example, for $\lambda\le\frac12$ and $0<\tau<1$ the window in \eqref{eq:window} is empty unless $\lambda<10^{-31}$.
```
Check: m ≥ 20, so a non-empty window needs 20 log(1/λ) ≤ λ^{-1/10}. For λ ≤ ½ this holds only for log(1/λ) ≥ 72.8, that is λ ≤ 10^{-31.6} (`audit/window_size.py`). The hidden constants make λ_0 much smaller still. For example, Step 2 of Section 6.4 needs λ^{-1/132} ≥ 6(k+2), that is λ ≤ 10^{-165} already for k = 1.

### Optional

- **P8**, abstract, line 49: "its density of states is $C^k$ inside $(-2,2)$" → "its integrated density of states is $C^k$ on $(-2+\delta,2-\delta)$".
- **P9**, after Theorem 3: "The proof also gives $\nu_E(I)\le\lambda^{-C}|I|$ for all arcs $I$ with $|I|\ge2\exp(-\lambda^{-1/12})$." (Proof: Remark 6 in Section 12.)
- **P10**, line 97: "We also show that the lower end of the window has the right form." → "We also show that at $E=0$ the lower end of the window must be a power of $1/\lambda$ whose exponent is of order $1/\tau$." [See also O1 in Section 23.6.]
- **P11**, line 120: give the formula $\hat\nu_E(n)=\int e^{-in\theta}\,d\nu_E(\theta)$.
- **P12**, line 194: "in the window the gap $\lambda^\tau$ beats the growth of the Sobolev norms" → "in the window the contraction, by a factor $1-c\lambda^\vartheta$ with $\vartheta<1$ in each step, beats the growth of the Sobolev norms".
- **P13**, Section 1.4, line 179, after "Such a separation is known for algebraic matrices, but not for general $\lambda$.": one may add "For every rational $E\in(-2,2)$ and $\lambda=1/m$ with $m\ge m_0(E)$ Kittle's condition was verified in this collection (sheet P262)."

## 19. Fixes for `SHEET-TEXT.md` (fourth version, sha256 `38c29cd5...`)

The old strings are copied from the fourth version, and each of them occurs exactly once in the line that is named. The theorems on the sheets agree with the paper. The label "partial progress" for P263 and P311 is right, and both sheets stay OPEN. The decision to give P183 only a cross-reference is fine, and the sentence there is correct. What has to change:

**S1. All places "[AUDIT: ...]".** The audit is final, with the verdict of Section 17.1. For every theorem except the one on the density of states the public text must say "audit only". Exact words:

| Line | Old | New |
| --- | --- | --- |
| 11 | `[AUDIT: Passed one hostile audit.] Theorem 1 was also reconstructed independently; Theorems 2 to 4 have the audit only.` | `Passed one hostile audit (22 December 2026). Theorem 1 was also reconstructed independently, with the gap theorem of P311 as a hypothesis; Theorems 2 to 4 have the audit only.` |
| 35 and 86 | `[AUDIT: Another AI agent checked all proofs in a hostile audit and found no error.]` | `Another AI agent checked all proofs line by line in a hostile audit and found no error in them.` |
| 66 | `[AUDIT: Passed one hostile audit.] Not reconstructed independently.` | `Passed one hostile audit (22 December 2026). Audit only: not reconstructed independently.` |
| 116 | `[AUDIT: passed one hostile audit]; the statement on the density of states was also reconstructed independently (with the gap of P311 as a hypothesis), the others were not` | `passed one hostile audit; the statement on the density of states was also reconstructed independently (with the gap of P311 as a hypothesis), the others have the audit only` |
| 117 | `[AUDIT: passed one hostile audit], not reconstructed independently` | `passed one hostile audit; audit only, not reconstructed independently` |
| 124 | `[AUDIT: passed one hostile audit]; the statement on the density of states also reconstructed independently, the others audit only` | `passed one hostile audit; the statement on the density of states also reconstructed independently, with the gap as a hypothesis; the others audit only` |
| 126 | `[AUDIT: passed one hostile audit]; not reconstructed independently` | `passed one hostile audit; audit only, not reconstructed independently` |
| 148 | `[AUDIT: They passed a hostile audit by another AI agent.] The result on the density of states was also reconstructed independently, with the gap as a hypothesis; the other results were not.` | `They passed a hostile audit by another AI agent. The result on the density of states was also reconstructed independently, with the gap as a hypothesis; the other results have the audit only.` |

**S2. The title of the paper** (lines 35 and 86): as in P0.

**S3. P263, first paragraph (line 13).** Old: "All smaller scales and all higher frequencies stay open." New: "All smaller scales and all higher frequencies stay open. For a fixed \(\lambda\) the window contains only finitely many frequencies, so (5.6) is not proved for any new \(\lambda\)."

**S4. P263, after Theorem 1 (line 19).** Old: "So \(\mathcal N\) behaves like a \(C^k\) function at all scales above \(\exp(-\lambda^{-1/12})\)." New: "So \(\mathcal N\) behaves like a \(C^k\) function with norm at most a power of \(1/\lambda\) at all scales above \(\exp(-\lambda^{-1/12})\)." (Right only together with P4.)

**S5. P263, "What was known" (line 31).** Add: "For a fixed \(\lambda\) the decay \(\hat\nu_E(n)=O(|n|^{-\varepsilon})\) for all \(n\), with some \(\varepsilon>0\) that depends on \(\lambda\) and \(E\), is known (J.~Li, Ann. Sci. \'Ec. Norm. Sup\'er. 55 (2022), 1613--1686)."

**S6. P263, evidence, second item (line 43).**
Old:
```latex
Non-arithmetic spectral gaps in SL$_{2}$(R) without a loss, for all high frequencies, remain unavailable. With a logarithmic loss no arithmetic condition is needed (for compact groups: P.~Varj\'u, Doc. Math. 18 (2013), 1137--1175, Theorem~6; for the matrices \(g_\pm\): see ``Our progress'' on the sheet P311).
```
New:
```latex
For the matrices \(g_\pm\) the lower bound \(c|\lambda|\,\|f\|_2\) for \(\|f-\rho_{g_+}f\|_2+\|f-\rho_{g_-}f\|_2\) holds for all \(f\) ((0.13) of arXiv:1307.6867). A bound \(\lambda^\tau\), much larger than \(\lambda\), for all high frequencies is known only for algebraic \(\lambda\) with further conditions. (In compact groups a bound with a loss of a power of the logarithm of the frequency needs no arithmetic condition: P.~Varj\'u, Doc. Math. 18 (2013), 1137--1175, Theorem~6.)
```

**S7. P263, evidence, added item (line 49).** Old: "Section~2 (preprint, 2013)". New: "Section~2 (refereed: Geom. Funct. Anal. 24 (2014), 49--62)".

**S8. P311, first paragraph (line 68).** Old: "For higher frequencies it holds with a loss, a power of the logarithm of the largest frequency. The conjecture itself, for all high frequencies and without a loss, stays open." New: "For a fixed \(\lambda\) these are finitely many frequencies. So the conjecture, which concerns all high frequencies, is not proved for any new \(\lambda\)."

**S9. P311, after Theorem 1 (line 74).** Add: "For all \(f\) one has \(D(f)\ge c|\lambda|\,\|f\|_2\) ((0.13) of the source). So Theorem~1 is new only as long as \((\log N)^5<c\lambda^{-(1-\tau)}\)." [Corrected in Section 23.5, F1: it must be c^{-1}.]

**S10. P311, "What was known" (line 82).** Old: "As far as we know, the uniformity for \(\lambda\to0\), that is, the constant \(\lambda^\tau\) above the cut-off \(\lambda^{-m}\), and Theorem~2 are new." New: "For the matrices \(g_\pm\) and all \(f\) the constant \(c|\lambda|\) was known (C.~Shubin, R.~Vakilian, T.~Wolff, Geom. Funct. Anal. 8 (1998), 932--964). As far as we know, the constant \(\lambda^\tau\) in place of \(\lambda\), for all small \(\lambda\) and above the cut-off \(\lambda^{-m}\), and Theorem~2 are new."

**S11. P311, "What stays open" (line 84).** Old: "The inequality (0.12) without a loss for frequencies above \(\exp(\lambda^{-\tau/10})\), for a fixed small \(\lambda\) that is not algebraic. This is the usual question of a spectral gap for generators without a Diophantine property." New: "The inequality (0.12) for all functions without frequencies below some \(K(\lambda)\), for a fixed small \(\lambda\) that is not algebraic. The constant \(\lambda^\tau\), much larger than \(\lambda\), has to be kept for all high frequencies. The known methods need arithmetic information on the generators."

**S12. P311, evidence, second bullet (line 98).** Old: "The circle with the action of \(\mathrm{SL}_2(\R)\) is not treated there." New: "The circle with the action of \(\mathrm{SL}_2(\R)\) is not treated there. For the matrices \(g_\pm\) a bound without any loss, but with the small constant \(c|\lambda|\) in place of \(\lambda^\tau\), is (0.13) of the source."

**S13. P311, "What remains" (line 108).** Old: "The inequality (0.12), without a logarithmic loss, for functions with arbitrarily high frequencies and a fixed small \(\lambda\) that is not algebraic." New: "The inequality (0.12), with a constant \(\lambda^\tau\) that is much larger than \(\lambda\), for functions with arbitrarily high frequencies and a fixed small \(\lambda\) that is not algebraic." [See also F2 in Section 23.5.]

**S14. `project_status.yaml` (lines 116, 117).**
P263, old: "the integrated density of states and the Lyapunov exponent are C^k at all scales above exp(-lambda^(-1/12)), the Furstenberg measure is close to a measure with a C^k density at such scales" New: "the integrated density of states and the Lyapunov exponent are, up to an error exp(-lambda^(-1/12)), C^k functions with norm at most a power of 1/lambda, the Furstenberg measure is close to a measure with such a density".
P311, old: "for functions with frequencies between lambda^(-m) and exp(lambda^(-tau/10)), and for all higher frequencies with a loss of a power of the logarithm of the frequency; the cut-off must be a power of 1/lambda with exponent of order 1/tau (lower bound at E = 0); the inequality without a loss for all high frequencies stays open" New: "for functions with frequencies between lambda^(-m) and exp(lambda^(-tau/10)); for a fixed lambda these are finitely many frequencies, so the conjecture is not proved for any new lambda; at E = 0 the exponent m must be of order 1/tau; the inequality for all high frequencies stays open".

**S15. `problems.yaml` (line 126, P311).** Old: "D(f) >= lambda^tau (log N)^(-5) norm(f) for functions with frequencies between lambda^(-m), m = 8/tau + O(1), and N, so the gap inequality (0.12) holds up to the frequency exp(lambda^(-tau/10)); at E = 0 the cut-off must be at least lambda^(2 - 1/(100 tau)). The inequality without a loss for all high frequencies stays open" New: "the gap inequality (0.12) holds for functions with frequencies between lambda^(-m), m = 16/tau + O(1), and exp(lambda^(-tau/10)); at E = 0 the cut-off must be at least lambda^(2 - 1/(100 tau)). For a fixed lambda the window has finitely many frequencies; the inequality for all high frequencies stays open". (Line 124, P263, is right.) [See also F5 in Section 23.5.]

**S16. `recorded_results.yaml` (line 134, P263).** Old: "Smoothness of the density of states of the Anderson-Bernoulli model at small coupling, at all scales above exp(-lambda^(-1/12)), and high-frequency contraction in a long window (partial progress on a question of Bourgain)" New: "The density of states of the Anderson-Bernoulli model at small coupling is within exp(-lambda^(-1/12)) of a C^k function, and contraction in a long window of frequencies (partial progress on a question of Bourgain)". (Line 138, P311, is right.) [Corrected in Section 23.5, F4.]

**S17. README (lines 142, 144, 148).**
P263, old: "for every small coupling the integrated density of states is C^k at all scales above exp(-lambda^(-1/12))" New: "for every small coupling the integrated density of states is within exp(-lambda^(-1/12)) of a C^k function with norm at most a power of 1/lambda".
P311, old: "for frequencies between a power of 1/lambda and exp(lambda^(-tau/10)), and with a logarithmic loss for all higher frequencies; the inequality without a loss stays open" New: "for frequencies between a power of 1/lambda and exp(lambda^(-tau/10)); the inequality for all high frequencies of a fixed coupling stays open".
Paragraph, old: "the gap holds for frequencies between a power of 1/lambda and exp(lambda^(-a)), and with a logarithmic loss above, and the integrated density of states is a C^k function up to an error exp(-lambda^(-1/12)). They do not show that the integrated density of states is Lipschitz for any new lambda." New: "the gap holds for frequencies between a power of 1/lambda and exp(lambda^(-a)), and the integrated density of states is, up to an error exp(-lambda^(-1/12)), a C^k function with norm at most a power of 1/lambda. For a fixed lambda the window has only finitely many frequencies. So neither conjecture is proved for any new lambda, and the results do not show that the integrated density of states is Lipschitz for any new lambda." [See also F7 in Section 23.5.]

**S18. P262 (line 167).** Old: "to a measure with a \(C^k\) density (see P263, Theorem~3)" New: "to a measure with a density whose \(C^k\) norm is at most a power of \(1/\lambda\) (see P263, Theorem~3)". [See also F3 in Section 23.5: the condition on the energy is missing.]

**S19. Forbidden sentences (line 171).** Old: ""spectral gap for all small couplings" without the window or the loss". New: ""spectral gap for all small couplings" without the window; "with a logarithmic loss for all higher frequencies" without the known bound c|lambda|; "only the frequencies above the window remain"". Add the lists at the end of Sections 8 and 16.

*Advice, not required.* (i) The question of P263 is the contraction. It would be better to put the contraction (now Theorem 2) first. (ii) P183: "No progress yet." followed by a theorem on the density of states may confuse a reader. Better: "No progress on the Lipschitz property itself." The rest of the sentence is right. (iii) P263, line 35: the statement "it gives the error exp(−λ^{-c}) for every c < 1/5" is right (rows 132, 133).

## 20. Labels and accepted public sentences in the constants of the paper

These replace the sentences of Section 8, which use the smaller window of Theorem A. Both versions are correct.

| Problem | Label | Status words |
| --- | --- | --- |
| P311 | partial progress; the sheet stays OPEN | audit only |
| P263 | partial progress; the sheet stays OPEN | contraction, Furstenberg measure, lower bound: audit only. Density of states: also reconstructed, with the gap as a hypothesis |
| P183 | cross-reference only; the sheet stays PARTIALLY SOLVED | as for the density of states |
| P262 | remark only | audit only |

**P311.** "For every sufficiently small coupling λ > 0, without arithmetic conditions, and for every energy, Bourgain's gap inequality (0.12) holds for all functions whose frequencies lie between λ^{-m} and exp(λ^{-τ/10}), where m = ⌈16/τ⌉ + 3. For each fixed λ these are finitely many frequencies, so the conjecture, which concerns all frequencies above a cut-off, stays open. At the energy 0 and for τ < 1/200 the cut-off must be at least λ^{2−1/(100τ)}."

**P263.** "For every sufficiently small coupling λ > 0 and |E| ≤ 2 − δ, averages over ⌈λ^{-τ}⌉ steps contract all functions with frequencies between λ^{-m} and exp(λ^{-τ/12}) by the factor λ^k, where m depends on δ, τ and k. For each fixed λ these are finitely many frequencies, so the question stays open. If the number of steps must not depend on λ, then the cut-off K(λ) has to grow faster than every power of 1/λ."

**P183.** The sentence in Section 4a of `SHEET-TEXT.md` is accepted. A longer one is in Section 16.

**P262.** The line in Section 4c of `SHEET-TEXT.md` is accepted with the fixes S18 and F3 (Section 23.5).

Every text needs the addition: "The proofs are AI-generated, not refereed, and not checked by a human."

## 21. What I did not check (Parts II and III)

- I know Bovier-Klein (1988) and Campanino-Klein (1990) only from the abstract and the introduction. I did not get the full citation list of Hart-Virág. MathSciNet and zbMATH were not available to me.
- J. Li: I read the statement of the theorem on the Fourier decay and the remark after it, not the proof. Kittle: only the introduction. Kittle's theorem is not used in any proof here.
- Known facts that the proofs use without proof, and that I accepted: the Thouless formula, van der Corput's lemma, Følner's theorem, existence of the Lyapunov exponent, elementary properties of the Hilbert transform and of the Fejér kernel.
- The numerical work is floating point and covers λ ≥ 0.01. The theorems are about extremely small λ. The numbers support the lemmas; they do not test the theorems themselves.
- I cannot check that the second agent worked "blind". No proof assistant was used. I am an AI agent; no human has checked this audit.

## 22. Files

In `audit/`: the frozen copies named in the tables; the scripts `prop1_words.py`, `lemma234.py`, `gap_scan.py`, `wide_window.py`, `packet_ball.py`, `pl_norm.py`, `lemma7c_const.py`, `window_size.py`, `theoremEF_checks.py`, `blindE_checks.py` with their outputs `*_out.txt`; `rerun/` (outputs of the author's scripts); `refs/` (downloads, ignored by git).

## 23. Final check of the delivered texts (paper version 3, `SHEET-TEXT.md` fifth version)

Request of the coordinator: 22 December 2026, 15:13 UTC. Result: 15:33 UTC.

### 23.1 Result

1. **Paper, version 3: ready to record as it is.** The required fixes P0 to P7 and the optional fixes P8 to P12 are entered word for word. No statement, no proof and no number was changed. The one new sentence is right (23.3). The verdict for the paper is now **VALID**. I recommend one more sentence (O1 in 23.6). It is not a condition.
2. **Texts for the sheets and the yaml files, fifth version: ready to record after the changes F1 to F6 in 23.5.** S1 to S19 are entered, the new order of the theorems is right at every place, and all other sentences are right. F7 concerns the two README texts. It is needed only if these texts are used somewhere.
3. None of these changes concerns a theorem or a proof. F1 and F4 correct my own words in S9 and S16. F5 was missing in S15. F2, F3 and F7 are points that I missed in the fourth version. F6 is a missing link.

The labels stay as in Section 20: P311 and P263 are partial progress, both sheets stay OPEN. The contraction, the Furstenberg measure, the gap and the lower bounds for the cut-off are "audit only". The density of states is also reconstructed, with the gap as a hypothesis.

### 23.2 Files

| File | sha256 | Copy in `audit/` |
| --- | --- | --- |
| `papers/p311-gap-window-anderson-bernoulli.tex`, version 3 | `b771a68800dc097469d6a70ce37d5426ceeae225a8446bc0276e99dc0091862e` | `paper-frozen-1450.tex` |
| `papers/p311-gap-window-anderson-bernoulli.pdf`, 18 pages | `03221d068a5ffd9a5fbd4fd503aa18f4088ae53627a1bf19c884e11d15888bfc` | none |
| `SHEET-TEXT.md`, fifth version | `f5716d6b9149cbb723b050a2a117bd335476e01e61ebbe625f7f56b15c6c14b6` | `SHEET-TEXT-frozen-1452.md` |
| `PAPER-VERSION.txt` | `a28e6de484e6cfe73376420740f1e804f10a5aa4477e98084b35455c738a7ec7` | `PAPER-VERSION-frozen-1453.txt` |
| `CHANGES.md` with the new Section 3 | `32214f2c81201d9ef6f8d6e8dfbec31320025bae91bc30675b151d3aac03b8da` | `CHANGES-frozen-1454.md` |

`CONSTRUCTOR.md`, `CONSTRUCTOR-2-density-of-states.md`, `CONSTRUCTOR-3-furstenberg-measure.md` and `BLIND-E.md` are unchanged. The old versions for the comparison are `audit/paper-frozen-1400.tex` and `audit/SHEET-TEXT-frozen-1410.md`.

### 23.3 The paper

**Comparison.** The differences between version 2 and version 3 are exactly these: P0 to P12 in the words of Section 18; the macro `\gate`, which is no longer used, is deleted; one new sentence. P13 (optional) is not entered, and this is fine.

**The new sentence** (end of the proof of Theorem 3(b)): "Moreover $\Phi_N\ge cN$ on $[-\frac1N,\frac1N]$, so $\nu_E(I)\le\frac CN\|p\|_\infty$ for all arcs $I$ of length $\frac2N$. We cover longer arcs by such arcs and get the bound that is stated after the theorem." It is **right**:

- Φ_N(t) = (1/N)(sin(Nt/2)/sin(t/2))². For |t| ≤ 1/N we have |sin(Nt/2)| ≥ (23/24)N|t|/2 and |sin(t/2)| ≤ |t|/2. So Φ_N(t) ≥ (23/24)²N > 0.91N.
- If I is the arc of length 2/N with centre θ, then p(θ) = ∫Φ_N(θ−s)dν_E(s) ≥ 0.91N·ν_E(I). So ν_E(I) ≤ 1.1‖p‖_∞/N.
- N ≥ ½exp(λ^{-1/12}). So for |I| ≥ 2exp(−λ^{-1/12}) we have N|I| ≥ 1, and I is covered by at most N|I|/2 + 1 ≤ 2N|I| arcs of length 2/N. This gives ν_E(I) ≤ 2.2‖p‖_∞|I| ≤ λ^{-C}|I|, which is P9.
- A small detail: N is rounded down, so 2/N can be a little longer than 2exp(−λ^{-1/12}). An arc with a length between these two numbers is not a "longer arc", but it lies in one arc of length 2/N ≤ 2|I|. So P9 is true for it too. Better words: O2 in 23.6.
- Numerical test: `audit/fejer_cover.py`. For random measures ν_E(I)/(‖p‖_∞|I|) is at most 0.58; the proof gives 2.2.

**One point that I missed in Section 17.3.** The abstract, Section 1.1 (my words, P10) and the text after Theorem 5 speak about "the lower end of the window". Theorem 5 is stated for functions without low frequencies. It does not say that these functions have no frequencies above the window. The proof gives this at once. The functions are sums of at most λ^{-k} wave packets with N ≤ λ^{-k-1/2}. By the integration by parts in the proof of Lemma 22(b), the part of a packet with frequencies above CN is smaller than every power of λ. So all these sentences are true, and one more sentence (O1) would show the reason. Numerical test: `audit/packet_high_freq.py`; for N = 1600 the part of a packet above 3N has relative norm below 10^{-11}.

**Compilation.** My run gives 18 pages, no error, no undefined reference and no overfull box. The text of my pdf and of the delivered pdf is the same. All numbers of theorems and formulas are as in version 2. Every citation has an entry, and every entry is cited. The title in the pdf data is the new one. No gate text is left.

### 23.4 `SHEET-TEXT.md`: comparison

By a script I entered S1 to S19 into the fourth version, exchanged Theorem 1 and Theorem 2 on P263, and compared the result word by word with the fifth version. There are 58 differences. I read all of them. They are: the head of the file and the new list "Correspondence"; the two first paragraphs in the words of Section 20; the new order of the sentences in the yaml and README texts; date, title and keywords; the words "AI-generated, not refereed, not checked by a human"; the new text for P183; the longer list of forbidden sentences. No text "[AUDIT: ...]" is left.

**New order on P263:** Theorem 1 contraction (paper: Theorem 2), Theorem 2 density of states (Theorem 4), Theorem 3 Furstenberg measure (Theorem 3), Theorem 4 lower bound for the cut-off (Theorem 5(a)). On P311: Theorem 1 (Theorem 1), Theorem 2 (Theorem 5(b)). I checked every place where a number occurs: the label, "by Theorem 1" at the end of Theorem 4, the ideas of the proofs, "What was known", the last paragraph, and the references from P183 (to Theorem 2) and P262 (to Theorem 3). All are right.

### 23.5 Required changes

The line numbers are those of the fifth version. Each old string occurs exactly once there. The file `audit/SHEET-TEXT-with-fixes.md` (sha256 `384074e29fadfb6b4b2bcca4dca64ea7f87e5e183ea1fac0035c4bdbf06bb66f`) is the fifth version with F1 to F5, F7, O3, O5 and O6 entered and nothing else. It can be copied over `SHEET-TEXT.md` if the coordinator agrees; F6 and O4 concern other files.

**F1. P311, after Theorem 1 (line 78).** My own mistake in S9: I used the letter c for two different things. The bound λ^τ(log N)^{-5} is larger than c|λ| exactly if (log N)^5 < c^{-1}λ^{-(1−τ)}. With c = 1/36 this is the factor 36 in the paper, which is right.
Old:
```latex
So Theorem~1 is new only as long as \((\log N)^5<c\lambda^{-(1-\tau)}\).
```
New:
```latex
So Theorem~1 is new only as long as \((\log N)^5<c^{-1}\lambda^{-(1-\tau)}\).
```
The same correction in M7 and in the last paragraph of `CHANGES.md` (internal): "(log N_2)^5 < cλ^{-(1−τ)}" → "(log N_2)^5 < c^{-1}λ^{-(1−τ)}".

**F2. P311, "What remains" (line 112).** The upper number 16/τ+4 is proved only in the window. For functions with arbitrarily high frequencies no upper bound for the cut-off is known. In its place, directly after the sentence on arbitrarily high frequencies, the old sentence claims too much.
Old:
```latex
The best power of \(1/\lambda\) in the cut-off is between
```
New:
```latex
For functions with frequencies at most \(\exp(\lambda^{-\tau/10})\) the best power of \(1/\lambda\) in the cut-off is between
```

**F3. P262, the line for "What remains" (line 171).** The condition on the energy is missing, and without it the sentence is false. Example: for E = 10 the two maps x ↦ E ± λ − 1/x contract by a factor of about 1/98 near their fixed points, so ν_E lives on a Cantor set of dimension about 0.15, and its distance from every measure with a density ≤ λ^{-C} is at least a power of λ (which depends on C), and this is much larger than exp(−½λ^{-1/12}). The words "audit only" are missing too.
Old:
```latex
for every small \(\lambda\) the Furstenberg measure is close
```
New:
```latex
for every small \(\lambda\) and \(|E|\le2-\delta\) the Furstenberg measure is close
```
Old:
```latex
(see P263, Theorem~3); this does not give absolute continuity.
```
New:
```latex
(see P263, Theorem~3; AI-generated proof, audit only, not checked by a human); this does not give absolute continuity.
```

**F4. `recorded_results.yaml`, title of P263 (line 138).** My own words in S16 were too short. Every continuous function is as close as we like to a C^k function; the point is the bound for the norm. And the statement is about the integrated density of states.
Old:
```text
the density of states is within exp(-lambda^(-1/12)) of a C^k function (partial progress on a question of Bourgain)
```
New:
```text
the integrated density of states is within exp(-lambda^(-1/12)) of a C^k function with norm at most a power of 1/lambda (partial progress on a question of Bourgain)
```

**F5. `problems.yaml`, `our_progress` (lines 128 and 130).** Section 20 asks for these words in every public text. The README shows this field, and it has no general sentence about AI-generated proofs.
P263, old:
```text
'partial (passed one hostile audit; the statement on the density of states
```
New:
```text
'partial (AI-generated, not refereed, not checked by a human; passed one hostile audit; the statement on the density of states
```
P311, old:
```text
'partial (passed one hostile audit; audit only, not reconstructed independently)
```
New:
```text
'partial (AI-generated, not refereed, not checked by a human; passed one hostile audit; audit only, not reconstructed independently)
```

**F6. `problems.yaml`, record P263: the link to the paper.** The README script finds a paper by its name `papers/p263-*.pdf`. The paper has the name `p311-...`, so the row of P263 would have no link. Add after the line `solution: ''` of the record P263:
```yaml
  links:
  - - paper (PDF)
    - papers/p311-gap-window-anderson-bernoulli.pdf
```

**F7. The two README texts (lines 146 and 152), only if they are used.** `README.md` is generated, and there is no place for them (23.7).
(a) Line 146, old:
```text
partial: for every small coupling the averages over lambda^(-tau) steps
```
New:
```text
partial: for every small coupling and energies inside the band, away from its edges, the averages over lambda^(-tau) steps
```
(b) Line 152, old:
```text
and exp(lambda^(-a)), averages over lambda^(-tau) steps contract functions
```
New:
```text
and exp(lambda^(-a)); for energies inside the band, away from its edges, averages over lambda^(-tau) steps contract functions
```
(c) Line 152; "They" now stands after "(Hart and Virag, 2017)" and can be misunderstood. Old:
```text
They passed a hostile audit by another AI agent.
```
New:
```text
The proofs passed a hostile audit by another AI agent.
```

### 23.6 Recommended and optional changes

**O1. Paper, Section 1.2, after (1.7) (recommended; reason in 23.3).**
Old:
```latex
So the exponent $m=O(1/\tau)$ in Theorem~\ref{thm:gap} has the right order as $\tau\to0$.
```
New:
```latex
The functions $f$ in the proofs of (a) and (b) are sums of at most $\lambda^{-k}$ wave packets, and for small $\lambda$ the parts of these packets with frequencies above $\lambda^{-k-1}$ are smaller than every power of $\lambda$. So $f$ can also be chosen without frequencies above $\lambda^{-k-1}$, and the same lower bounds hold for the lower end of a window. In particular the exponent $m=O(1/\tau)$ in Theorem~\ref{thm:gap} has the right order as $\tau\to0$.
```

**O2. Paper, end of the proof of Theorem 3(b).**
Old:
```latex
We cover longer arcs by such arcs and get the bound that is stated after the theorem.
```
New:
```latex
An arc $I$ with $|I|\ge2\exp(-\lambda^{-1/12})$ is covered by at most $2N|I|$ such arcs, and this gives the bound that is stated after the theorem.
```
With O1 and O2 the paper still has 18 pages, it compiles without a warning about references or boxes, and no number changes (tested). If they are entered, the sha256 of the paper changes; no new audit is needed for these two sentences if they are entered word for word.

**O3. `project_status.yaml`, P263 (line 120).** Old: "and energies away from the band edges: the averages" New: "and energies abs(E) <= 2 - delta: the averages". (The old words are usual for energies inside the band. The new ones are exact.)

**O4. The public sheet P311, an old defect that is not in the writer's text.** In `problems/p311-restricted-spectral-gap-b-transfer-matrices-with/problem.tex` the formula (0.12) is printed as TeX code, in two places (Sections 1.2 and 1.3 of the sheet). Our results are about (0.12), so a reader should be able to read it. Replace in both places:
Old:
```latex
"\textbackslash be \label{0.12} \textbackslash Vert  f- \textbackslash rho $_{g_+}$ f\textbackslash Vert $_{2}$+ \textbackslash Vert  f-\textbackslash rho $_{g_-}$ f\textbackslash Vert $_{2}$>\textbackslash frac  18 \textbackslash lambda \^{}\textbackslash tau  \textbackslash ee  if $f\in L^2(\mathbb T), \Vert f\Vert_2=1, f\in V^\bot$."
```
New:
```latex
"$\Vert f-\rho_{g_+}f\Vert_2+\Vert f-\rho_{g_-}f\Vert_2>\frac18\lambda^\tau$ if $f\in L^2(\mathbb T), \Vert f\Vert_2=1, f\in V^\bot$."
```
Old:
```latex
\begin{pmatrix} E\pm\lambda \&-1\\ 1\&0\end{pmatrix}
```
New:
```latex
\begin{pmatrix} E\pm\lambda&-1\\ 1&0\end{pmatrix}
```
(Tested: the sheet compiles, and both formulas are right. This is (0.12) of the source.)

**O5. README paragraph (line 152), only if it is used.** Bourgain writes "It is believed that" about the density of states and "One could conjecture" about the gap. Old: "Bourgain conjectured that the density of states of the one-dimensional Anderson-Bernoulli model is smooth if the coupling lambda is small, and that a spectral gap" New: "It is believed that the density of states of the one-dimensional Anderson-Bernoulli model is smooth if the coupling lambda is small, and Bourgain suggested that a spectral gap".

**O6. Section 5 of `SHEET-TEXT.md` (line 176, internal).** Old: "for Theorems A to D of the working texts (Theorems 1, 2, 3(a) and 5 of the paper)" New: "for Theorems A to D and F of the working texts (Theorems 1, 2, 3 and 5 of the paper)".

### 23.7 The lines for the yaml files

- All three blocks are correct YAML. The dates '2026-12-22 06:33' are right (14:33 UTC in Pacific time). There are 8 keywords for each problem.
- I ran a copy of the coordinator's script `coord/gates_p311.py` on a copy of the repository, first with the delivered text, then with F1 to F5 and O3, and at the end with all changes (F1 to F7, O3 to O6), which I read by a script out of this section. All runs work, and a repeated run changes nothing. The four sheets compile (P263 4 pages, P311 4, P183 3, P262 3). The only overfull box (1.4 pt, in the catalog heading on P263 and P262) is in the present sheets too. F3 keeps the words "for every small", because the script searches for them.
- The script does not write F6. Add it by hand; a later run of the script keeps it.
- After that `scripts/render_readme.py` runs without an error. Only the records P263 and P311 change; "partial" goes from 44 to 46, "recorded" from 92 to 94; both rows have a link to the paper.
- `README.md` is generated, and its rows use `our_progress`. So the separate README texts of Section 3 have no place in it. For the coordinator: only 5 of the 92 rows with recorded work say that the proof is AI-generated. One general sentence in the head of the README would help for all of them.
- The entries for P263 and P311 in `recorded_results.yaml` are necessary: the README script needs one for every problem whose `our_progress` is not "No progress yet." Results with the audit only are already recorded there (P192, P291).
- P183: the coordinator's script puts the sentence as a remark under "What remains" and leaves "No progress yet." This is right. The field `our_progress` of P183 must also stay "No progress yet."
- The README of the last commit (`b5356a4`) already has a link to the paper in the row P311, together with "No progress yet.", because the README script looks at the files on the disk. The paper itself is not in git yet. The same is true for one paper of P192 and three papers of P218. These files must be committed before the branch is pushed.

### 23.8 What I did not check, new files

I did not read the parts of the paper again that did not change since version 2. I looked at the pages of the sheets P263 and P311 as images, and at P183 and P262 as text. The limits in Section 21 stay the same.

New files in `audit/`: `paper-frozen-1450.tex`, `SHEET-TEXT-frozen-1452.md`, `PAPER-VERSION-frozen-1453.txt`, `CHANGES-frozen-1454.md`, `fejer_cover.py`, `fejer_cover_out.txt`, `packet_high_freq.py`, `packet_high_freq_out.txt`, `SHEET-TEXT-with-fixes.md`.
