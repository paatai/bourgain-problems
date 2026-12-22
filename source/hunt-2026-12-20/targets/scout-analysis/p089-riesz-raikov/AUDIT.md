# AUDIT of CONSTRUCTOR.md (P089: Riesz–Raikov averages for every real θ > 1)

Hostile audit by an AI worker, 22 December 2026 (UTC times). The audited text is AI-generated too. No human has checked either of them.

*Version read.* `CONSTRUCTOR.md` of 11:55, 22115 bytes, SHA-256
`650a52c0ef1ae3e9c5c9b4f74866850a5839c3db3424de4df8b2157666adb3fd`; same hash at the end of the audit (12:49). `audit/CONSTRUCTOR.copy.md` is an identical copy.
Also read: `NOTE.md` (version of 12:10, SHA-256 `b1b83f9b0750304b5d599d218b00195b8956ef71024d25a524f5bacb68478a7a`), `check_lemma.py` (`ab36f023…`) and
`check_lemma.out` (`f6d01e2a…`). My scripts (`a1_…py` to `a6_…py`) and their outputs (`*_out.txt`) are in `audit/`. Downloads and page images are in `audit/refs/` (not for the repository).

**Verdicts**

| Part | Verdict |
|---|---|
| Lemma 1 – Lemma 5 | **VALID** |
| Lemma 6 (the condition passes from f to \|f\|) | **VALID** |
| Theorem 1 (a.e. convergence and maximal inequality under condition (1), every real θ > 1) | **VALID** |
| Theorem 1, last sentence (Fourier tail O((log log log n)^{−c}), c > 1) | **VALID** |
| Theorem 2 (bound C log log M with C independent of θ; averages o(log log N)) | **VALID** |
| Proposition 3 (square function, covering by balls) | **VALID** |
| Comparison with the literature (Sections 0 and 5) | **NOT CORRECT AS WRITTEN** (fixes 1–7) |
| The whole text | **VALID WITH MINOR FIXES** (Section 7) |

No step of a proof is wrong. No theorem has to be changed. Bourgain's question on the sheet stays **OPEN**.

**The three most serious issues** (none of them concerns a proof)

1. **The baseline for real θ is wrong.** The text says that for real θ the best earlier condition is a power of log n. In fact a power of log log n was already stated for real
   sequences: Izumi 1951 (Theorem 1 with footnote 1). Fukuyama quotes Erdős's log log condition for real sequences (2001, p. 295) and names Erdős and Izumi for non-integer θ
   (2000, p. 70). It also follows in a few lines from Lemmas 1, 5 and 6 of the claim (Section 6.2). So the gain of Theorem 1 is from log log|k| to (log log log|k|)², not from log.
2. **Missing credit.** For *stationary* sequences the criterion behind Theorem 1 and the bound o(log log N) are classical, and there they are best possible (Gaposhkin 1977,
   Theorem 4A, Corollaries 4 and 5). For *contractions* both parts of Proposition 3 are known too. None of this is cited. What is new is that f(θ^n x) is not stationary, and that
   monotone correlations are enough (Lemmas 2 and 3), together with Lemma 6.
3. **Scope and wording.** The result needs a condition on f, and this condition must stand in the same sentence as the result. One sentence in Section 6 has a wrong quantifier (fix 8).
   The numbers of the theorems in Ho's paper changed in its third version (fix 5).

*Sources.*

- [E49] Erdős, Trans. AMS 67 (1949) 51–56, scan at users.renyi.hu/~p_erdos/1949-09.pdf. Read.
- [E64] Erdős, Compositio Math. 16 (1964) 52–65, pp. 57–58. Read.
- [I51] Izumi, Tôhoku Math. J. 3 (1951) 89–103, pp. 89–90. Page images read.
- [M66] Matsuyama, Tôhoku Math. J. 18 (1966) 259–269, pp. 259–260. Page images read.
- [F01] Fukuyama, Colloq. Math. 90 (2001) 295–298, pp. 295–296. Read.
- [F00] Fukuyama, RIMS Kôkyûroku 1127 (2000) 67–79, in Japanese, p. 70. Page image read; the translation is mine.
- [H] Ho, arXiv:2604.18535, versions 2 (21 April 2026) and 3 (23 October 2026). Introduction and last section read. Unrefereed, written with help of an AI model.
- [G77] Gaposhkin, Teor. Veroyatn. Primen. 22:2 (1977) 295–319, in Russian (English: Theory Probab. Appl. 22 (1978) 286–310). Page images of pp. 295–306 and 316–319 read.
- [RE79] Rousseau-Egèle, Ann. Inst. H. Poincaré B 15 (1979) 175–186 (Numdam). Statements read.
- [LW] Lifshits, Weber, *Spectral regularization inequalities*, Math. Scand. 86 (2000), doi 10.7146/math.scand.a-14282. Only the extracted text was read; its formulas are damaged.
- [R00] Rio, Probab. Theory Relat. Fields 118 (2000) 342–348, introduction, extracted text. Others are named in Section 6.

---

## 1. Claim as stated

A_N f(x) = (1/N) Σ_{n=1}^N f(θ^n x), f is 1-periodic, w(x) = exp(−πx²), ‖·‖_w is the norm of L²(R, w dx), ‖·‖_2 is the norm of L²(0,1).

> "**Theorem 1.** Let θ > 1 be any real number, and let f ∈ L²(T) satisfy ‖f‖_*² := Σ_{k∈Z} |f̂(k)|² (1 + log⁺log⁺log⁺|k|)² < ∞. (1) Then A_N f(x) → ∫_0^1 f for almost every x ∈ R,
> and ‖ sup_{N≥1} |A_N f| ‖_w ≤ C_θ ‖f‖_*. (2) In particular a.e. convergence holds if ‖f − s_n f‖_2 = O((log log log n)^{−c}) for some c > 1."

> "**Theorem 2.** There is an absolute constant C such that for every real θ > 1, every f ∈ L²(T) and every M ≥ 16 ‖ max_{1≤N≤M} |A_N f| ‖_w ≤ C · log log M · ‖f‖_2, (3) and
> A_N f(x) = o(log log N) for almost every x ∈ R."

> "**Proposition 3.** There is an absolute constant C such that for every θ > 1 and f ∈ L²(T) Σ_{j≥0} ‖A_{2^j} f − A_{2^{j+1}} f‖_w² ≤ C ‖f‖_2², (4) and for every δ > 0 the set
> {A_{2^j} f : j ≥ 0} is covered by at most 1 + C‖f‖_2²/δ² balls of radius δ of L²(R, w dx)."

Status proposed by the author: "PARTIAL-CLAIM. The question for all f ∈ L² and transcendental θ stays open." This is honest and correct.

## 2. Does it answer the sheet's question

| Sheet (Bourgain 1990, after Theorem 1.3) | Claim |
|---|---|
| "Let f be a 1-periodic measurable function on the real line R satisfying ∫_0^1 \|f\|² dx < ∞. If θ > 1 is an algebraic number, then (1/N) Σ_1^N f(θ^n x) → ∫_0^1 f (1.4) at almost every point x ∈ R. At present, I don't know whether the restriction θ algebraic is needed here." | "Let θ > 1 be any real number, and let f ∈ L²(T) satisfy (1). Then A_N f(x) → ∫_0^1 f for almost every x ∈ R." |

**No.** Theorem 1 allows every θ but asks more of f. Theorem 2 allows every f ∈ L² and every θ, but it proves a bound on the growth, not convergence. For no single transcendental θ do they
decide (1.4) for all f ∈ L². The claim says this itself (status line and Section 6). The quotation in the claim agrees with the sheet.

For algebraic θ Bourgain's theorem is stronger than Theorem 1. So Theorem 1 gives new information only for transcendental θ. In Theorem 2 the constant does not depend on θ; this is information also for algebraic θ.

## 3. Step-by-step check

I derived each step again by hand. G(n,m) = ⟨V_n f, V_m f⟩_w. Result: **every step is OK; no GAP, no ERROR.**
The ten points of attack from the task are answered here: [A1] step 2; [A2] steps 3–7; [A3] step 8; [A4] step 9; [A5] steps 10 and 11; [A6] step 12; [A7] steps 15–18; [A8] Section 4; [A9] Section 6; [A10] Section 9.

**1. Lemma 1 — OK.** Let λ = θ^n ≥ 1 and g = |f|² ≥ 0. By Tonelli ∫ g(λx)w(x)dx = ∫_0^1 g(y)p(y)dy with p(y) = λ^{−1} Σ_k w((y+k)/λ). Poisson summation gives p(y) = Σ_m exp(−πλ²m²)e(my),
so 0 ≤ p ≤ C_1 = Σ_m exp(−πm²) = π^{1/4}/Γ(3/4) = 1.08643… < 1.09. The case n = 0 (λ = 1) is included. V_n f is well defined, because x ↦ θ^n x preserves null sets.

**2. Lemma 2 — OK.** [A1] For polynomials G(n,m) = Σ_{k,l} f̂(k)f̂(l) exp(−π(kθ^n − lθ^m)²), because f̂(l) ≥ 0 is real. All terms are ≥ 0. Under (n,m) → (n+t, m+t) the exponent is multiplied by
θ^{2t} ≥ 1. So no term grows. The term k = l = 0 stays constant, which is harmless. In the general case s_K f has coefficients f̂(k) or 0, so they are ≥ 0; V_n s_K f → V_n f in L²(w) by
Lemma 1; the inner product is continuous. The function f may be complex, unbounded, and Σf̂(k) may be infinite. Only f̂ ≥ 0 is used. The sign condition is really needed: see 5.1.

**3. Inequality (6) — OK.** [A2] Put t = rN. Then B_r is the mean of V_{n+t} f and B_s is the mean of V_{m+(s−r)N+t} f, 1 ≤ n, m ≤ N. Use Lemma 2 for each pair (n, m+(s−r)N) with the shift t, and
take the mean over n and m. This gives G_{rs} ≤ G_{0,s−r} for r ≤ s.

**4. The numbers e_{rs} and (7) — OK.** G_{rr} ≤ G_{00} = a, so |G_{rs}| ≤ a by Cauchy–Schwarz and e_{rs} ≥ 0. Also R^{−2}Σe_{rs} = a − ‖X‖² = Δ. From (6), e_{rs} ≥ e_{0,s−r}. (7) is
G_{rr} + G_{ss} − 2G_{rs} ≤ 2a − 2G_{rs}. The signs G_{rs} ≥ 0 are not needed for Lemma 3.

**5. Step 1 of Lemma 3 — OK.** There are exactly R − d pairs with s − r = d. If d < h = ⌈R/2⌉, then d ≤ (R−1)/2 for odd R and d ≤ R/2 − 1 for even R. So R − d > R/2, hence
Σ_{d<h} e_{0d} ≤ 2RΔ, and (8) follows from (7).

**6. Step 2 — OK, also for odd and small R.** The number of d with h ≤ d < R is R − h = ⌊R/2⌋ ≤ h. The first part is at most 2·((R−h)/h)·4RΔ ≤ 8RΔ. The second part is at most
(2/h)Σ_{q<h≤d} 2e_{qd} ≤ (4/h)R²Δ ≤ 8RΔ, because the pairs q < d are among all pairs and h ≥ R/2. R = 1: both sides of (5) are 0. R = 2: h = 1 and d = 1. R = 3: h = 2, d = 2, q ∈ {0,1}. The
argument is the same in these cases.

**7. Step 3 and the constant 20 — OK.** ‖B_0 − X‖² ≤ R^{−1}Σ_d ‖B_0 − B_d‖² ≤ (4 + 16)Δ. For R = 2 the parallelogram law gives the constant 1.

*My own version, with 9 instead of 20.* Exactly, ‖B_0 − X‖² = (2/R)Σ_d e_{0d} − Δ. The pairs r < s count twice in R²Δ, so 2Σ_{d≥1}(R−d)e_{0d} ≤ R²Δ and Σ_{d<h} e_{0d} ≤ RΔ. We have
‖B_0 − B_d‖² = 2e_{0d} − e_{dd}, ‖B_0 − B_q‖² = 2e_{0q} − e_{qq}, ‖B_q − B_d‖² = 2e_{qd} − e_{qq} − e_{dd}. With ‖u+v‖² ≤ 2‖u‖² + 2‖v‖² this gives e_{0d} ≤ 2e_{0q} + 2e_{qd}. Take the mean over q < h
and the sum over h ≤ d < R: Σ_{d≥h} e_{0d} ≤ 2RΔ + (2/h)(R²Δ/2) ≤ 4RΔ. Hence ‖B_0 − X‖² ≤ 10Δ − Δ = 9Δ.

*Lower bound.* If e_{rs} is close to ε(s−r)², the same identity gives the ratio 3(R−1)/(R+1). This happens for θ = 2 and f = Σ_j c_j e(2^j x) with slowly varying c_j ≥ 0 (5.4(d)). So no constant
below 3 is possible in (5). A semidefinite program (5.3) suggests that 3(R−1)/(R+1) is the best constant for each R. I did not prove this.

**8. Lemma 4 — OK.** [A3] L ≤ 2^κ − 1. After the constant extension the hypothesis holds for all indices up to 2^κ. For p < 2^κ let p_i be p with its last κ − i binary digits replaced by 0. Then
p_0 = 0, p_κ = p, p_{i−1} = m·2^{κ−i} with 0 ≤ m < 2^i, and p_i is p_{i−1} or p_{i−1} + 2^{κ−i}. So |Z_{p_i} − Z_{p_{i−1}}| ≤ D_i. Telescoping gives
‖D_i‖² ≤ C_0 Σ_m (b_{m2^{κ−i}} − b_{(m+1)2^{κ−i}}) = C_0(b_0 − b_{2^κ}) = C_0(b_0 − b_L). The sum over i gives the factor κ. L + 1 need not be a power of two.

**9. Lemma 5 — OK.** [A4] *Far pairs*, θ^d ≥ 2K: |kθ^n − lθ^{n+d}| ≥ θ^{n+d} − Kθ^n ≥ Kθ^n. There are at most 2K integers k with 0 < |k| ≤ K, so (Σ|f̂(k)|)² ≤ 2K‖f‖_2². Moreover
2K exp(−πK²) ≤ 2e^{−π} < 0.09 for K ≥ 1. So one pair gives at most exp(−π(θ^{2n} − 1))‖f‖_2², where n ≥ 1 is the smaller index, and all far pairs give at most 2N c_θ‖f‖_2².
*Near pairs*: for fixed n there are at most 1 + 2log(2K)/log θ values of m, and each pair gives at most C_1‖f‖_2². Explicitly

    ‖A_N f‖_w² ≤ (2/N)[2c_θ + C_1(1 + 2log(2K)/log θ)]‖f‖_2² + 2C_1 Σ_{|k|>K}|f̂(k)|²,   c_θ ≤ 1/(θ^{2π} − 1).

So C_θ is O(1/log θ) when θ → 1. This is allowed in Theorem 1. Lemma 5 is not used for Theorem 2 or Proposition 3.

**10. Lemma 6(a) — OK.** [A5] K_i < |k| means i − 1 < log₂log₂log|k|. So T_k = ⌈log₂log₂log|k|⌉ if log|k| > 2, and T_k = 0 otherwise. In the second case log⁺log|k| ≤ log 2 < 1, so the triple log⁺
is 0. The weight 1 + T(T+1)/2 is comparable with (1 + log⁺log⁺log⁺|k|)²; the ratio lies between 0.94 and 2.28 (5.2). So (10) and (1) are equivalent.

**11. Lemma 6(b) — OK.** This is the step that makes the passage from dyadic N to all N possible, and it is correct.
- M_K(f) = Σ|f̂(k)|²·2(1 − S(2π|k|/K)) is Parseval and an elementary integral. For |k| > K the factor lies between 2(1 − 1/(2π)) = 1.68 and 2(1 + 1/(2π)) = 2.32. So 1.6 and 4 are safe.
- For |k| ≤ K^{1/2} and 0 ≤ h ≤ 1/K: 4sin²(πkh) ≤ 4π²k²/K² ≤ 4π²/K. So (11) holds.
- | |f(x+h)| − |f(x)| | ≤ |f(x+h) − f(x)| gives M_K(|f|) ≤ M_K(f). The constants after division by 1.6 are 2.5 and 24.7 ≤ 25.
- K_i^{1/2} ≥ K_{i−1} means 2^{i−1} − 1 ≥ 2^{i−2}. This is true for i ≥ 2, with equality for i = 2.
- Σ_{i≥2} i·Σ_{|k|>K_{i−1}}|f̂(k)|² ≤ 2Σ_{i≥2}(i−1)Σ_{|k|>K_{i−1}}|f̂(k)|², and Σ i/K_i = 0.172. The term i = 1 is at most (2.5 + 25/K_1)‖f‖_2².

**12. The decomposition (12) and the order of operations — OK.** [A6] The order in the text is: first |A_N f| ≤ A_N|f| (positivity), then (12) for g = |f|, and only for dyadic N. The averages are
linear, so sup_j |A_{2^j} g| ≤ |ĝ(0)| + Σ_ν sup_j |A_{2^j} g_ν|. The g_ν need not be positive, real or bounded. After this point only ĝ_ν ≥ 0, ĝ_ν(0) = 0 and |ĝ_ν| ≤ |ĝ| are used, and the last one gives
‖g_ν‖_• ≤ ‖g‖_•. The coefficients of |f| need not be ≥ 0, and the text does not claim this.

**13. (13)–(16) — OK.** (13) is Lemma 3 with N = 2^p, R = 2^{q−p}. In (14), L + 1 = 2^i, so κ = i, and a_{2^{i+1}−1} ≥ a_{2^{i+1}}. Summation by parts:
Σ_{i≤n} i²(x_i − x_{i+1}) = Σ_{i≤n}(2i−1)x_i − n²x_{n+1} ≤ Σ(2i−1)x_i. In (15), (1 + log K_i)/N_i = (1 + N_i^{1/2})/N_i ≤ 2N_i^{−1/2}. The sets {0}, {1}, I_1 = {2,3}, I_2 = {4,…,7}, … cover all j ≥ 0.
So (16) holds with a constant that depends only on θ.

**14. All N, (17) — OK.** If 2^j ≤ N < 2^{j+1}, then |A_N f| ≤ N^{−1}Σ_{n≤2^{j+1}} g(θ^n x) = (2^{j+1}/N)A_{2^{j+1}}g ≤ 2A_{2^{j+1}}g with g = |f|. With Lemma 6(b) and Step 2 this gives (2).

**15. Convergence almost everywhere — OK.** [A7] For a polynomial P with P̂(0) = 0, (9) with K = deg P gives ‖A_N P‖² ≤ C(θ,P)/N. So A_{m²}P → 0 a.e., and the gaps between squares cost O(1/m)‖P‖_∞. For
P = s_n f we have P̂(0) = f̂(0) and ‖f − s_n f‖_* → 0, because (1) is a convergent series. With (2) this gives limsup_N |A_N f − f̂(0)| = 0 a.e.

**16. Last sentence of Theorem 1 — OK.** log log log K_i = (i−1)log 2 + log log 2 ≥ i/2 for i ≥ 6. With n = ⌊K_i⌋ the tail beyond K_i is O(i^{−2c}), and Σ i^{1−2c} < ∞ exactly for c > 1.

**17. Theorem 2, inequality (3) — OK, with a constant independent of θ, also for θ close to 1.** [A7] Only Lemmas 1, 3, 4, (12) and (17) are used. Their constants are absolute. For ĝ ≥ 0:
‖max_{j≤J}|Y_j|‖ ≤ ‖Y_0‖ + κ(20a_0)^{1/2} with κ = ⌈log₂(J+1)⌉ and (20C_1)^{1/2} = 4.67 ≤ 6. For g = |f| the four parts cost at most a factor 2, because Σ_ν‖g_ν‖ ≤ 2(Σ_ν‖g_ν‖²)^{1/2}, and the constant ĝ(0) costs at most ‖f‖_2. If N ≤ M and
2^j ≤ N < 2^{j+1}, then j + 1 ≤ J = ⌊log₂M⌋ + 1. For M ≥ 16 we have log log M > 1, so 1 + ⌈log₂(J+1)⌉ ≤ 2 + log₂(2 + log₂M) ≤ C log log M. (The quotient (1 + ⌈log₂(J+1)⌉)/log log M is 3.92 at M = 16; its limit is 1/log 2.)

**18. o(log log N) — OK.** (14) uses only Lemmas 3 and 4, so it holds without condition (1). Σ i^{−2}‖P_i‖² ≤ 20Σ(a_{2^i} − a_{2^{i+1}}) ≤ 20a_2, and Σ i^{−2}‖Y_{2^i}‖² < ∞. So (P_i + |Y_{2^i}|)/i → 0 a.e.
For j ∈ I_i this is |Y_j| = o(i) = o(log j). Then (12) for g = |f| and (17).

**19. Proposition 3 — OK.** With constant 1 for R = 2 the sum telescopes to at most a_0 ≤ C_1‖f‖_2². The four parts give the factor 4. For the covering, some part moves by more than δ/4 between two
consecutive points, so by (13) its a_j drops by more than δ²/320. The sum of all drops is at most C_1‖f‖_2², so m ≤ 320C_1‖f‖_2²/δ² = 347.7‖f‖_2²/δ² ≤ 350‖f‖_2²/δ².

**20. Section 6, "Where the triple logarithm comes from" — OK.** Tails of orthogonal series satisfy (13) with equality and constant 1. For them the Rademacher–Menshov factor cannot be improved in general
(Menshov). So (13) alone cannot give more. This says that the *method* is exhausted. It does not say that condition (1) is necessary.

## 4. No conflict with counterexamples; why the proof stops at geometric sequences [A8]

### 4.1 Where the proof fails for general lacunary sequences

Lemma 2 uses λ_{n+t} = θ^t λ_n, that is, the ratios λ_{m+t}/λ_{n+t} do not depend on t. Take n_j = 2^{m_j} and f = J^{−1/2}Σ_{j≤J} e(2^j x). Then the correlation of the terms i and j is (1 − |m_i − m_j|/J)⁺. It is
small where the exponents m_j are far apart and close to 1 where they are consecutive. So the correlations can grow along a common shift, and then ‖A_{2N}f‖ can be much larger than ‖A_N f‖. Example with
N = 128 (5.4(c)): ‖A_N f‖² = 0.0078 and ‖A_{2N}f‖² = 0.2552. So already the consequence ‖A_{RN}f‖ ≤ ‖A_N f‖ of Lemma 3 is false there.

### 4.2 My own proof that both theorems fail for general lacunary integer sequences

This does not depend on the unrefereed paper [H]. The idea (independent spike blocks) is the same as there.

*One stage.* Let h = 2^a, ℓ = h², H = 2^b, p = H^{−2}, L = H²/h², φ = H·1_{[0,p)} − Hp on T, D = 2b, and F(x) = L^{−1/2}Σ_{q=1}^L φ(2^{qD}x). The function φ(2^{qD}x) depends only on the binary digits of x with
numbers qD+1, …, (q+1)D. So the summands are independent with mean 0, and ‖F‖_2² = 1 − p ≤ 1. Also F ≥ −L^{1/2}Hp = −1/h.
Take the exponents M_0 + rD, 1 ≤ r ≤ N, with N ≤ L/2. The mean of F(2^{M_0+rD}x) over r is L^{−1/2}Σ_s w_s φ(2^{M_0+sD}x) with 0 ≤ w_s ≤ 1, Σ_s w_s = L, and w_s = 1 for N+1 ≤ s ≤ L+1. So it is always ≥ −1/h. It is
≥ h − 1/h if 2^{M_0+sD}x mod 1 lies in [0,p) for at least one of these s ("success"). There are more than L/2 such s, so the probability of success is at least 1 − exp(−pL/2) = 1 − exp(−1/(2h²)) ≥ 1/(4h²).
Now take ℓ = h² blocks with N_i = 2^i and disjoint sets of digits, and b so large that L ≥ 2·2^ℓ. The blocks are independent. With probability at least 1 − e^{−1/4} > 1/5 some block is a success. The block i
contains more than half of all exponents up to its end, so there A_N F ≥ h/2 − 1/h. With M = 2^{h²+1} we get

    ‖ max_{N≤M} |A_N F| ‖_2 ≥ 5^{−1/2}(h/2 − 1/h) ≥ c(log M)^{1/2},   ‖F‖_2 ≤ 1.

So (3) is false for general lacunary integer sequences. (There (log M)^{1/2} is the true order: the upper bound follows from (17) and Lemma 1.)

*Many stages.* Let h_u = 2^u, ε_u = 2^{−√u}, f = Σ_{u≥1} ε_u F_u. Then ‖f‖_2 ≤ Σε_u < ∞ and f ≥ −Σε_u/h_u ≥ −1. Let P_u be the number of exponents used before stage u. In stage u use h_u² blocks with
N_{u,i} = 2^i(P_u + 1), and the smallest b_u with L_u ≥ 2·2^{h_u²}(P_u + 1). Keep all sets of digits disjoint, also between stages. After a success A_N f ≥ ½ε_u(h_u − 1/h_u) − 1, and this tends to infinity with u.
The stages are independent and each has probability > 1/5. By Borel–Cantelli limsup_N A_N f = +∞ a.e.
*Fourier tail.* ‖F_u − s_n F_u‖_2² ≤ L_uH_u²2^{L_uD_u}/n. Put κ_u = 4^uL_uH_u²2^{L_uD_u}. For κ_u ≤ n < κ_{u+1} we get ‖f − s_n f‖_2 ≤ u2^{−u} + Σ_{v>u}ε_v = O(√u·2^{−√u}), while log log log κ_{u+1} = O(u). So
‖f − s_n f‖_2 = O((log log log n)^{−A}) for every A. Hence Theorem 1 is false for general lacunary integer sequences, for every power of log log log in (1).

This agrees with [E49] ((5) and (6), p. 52) and with [H] (Theorem 1.1, and Theorem 1.2 in version 3). All these counterexamples have n_j = 2^{m_j} with very irregular gaps m_{j+1} − m_j. They do not
concern θ^n.

### 4.3 The other known results

- θ ≥ 2 an integer: convergence holds for all f ∈ L¹ (Raikov, Riesz). No conflict.
- θ algebraic: convergence holds for all f ∈ L² (Bourgain). No conflict; Theorem 1 says less.
- [E49] Theorem 2, [I51], [M66]: positive results with log log for *all* lacunary sequences. No conflict: the claim has a weaker condition, but only for θ^n.
- Erdős's guess that a power of log log log n suffices ([E49] p. 52, [E64] p. 58) concerns general lacunary sequences and is false there. The claim proves the analogue for the special sequences θ^n. It does
  not prove Erdős's conjecture.
- [E64] p. 58 asks about the integer sequence [a^k]. The claim does not treat it, and says so.
- Bourgain's companion theorem (Israel J. Math. 71 (1990), abstract; it is also on the sheet): let ξ = 1/θ and μ_j = ∗_{k≤j}(½δ_{−ξ^k} + ½δ_{ξ^k}), with limit μ. Then f∗μ_j → f∗μ a.e. for all f ∈ L^∞(T) if and only if θ is algebraic.
  So there *every transcendental θ fails*. No conflict: these operators are averages of translations by ±ξ^k, not of dilations, and the analogue of Lemma 3 is false for them. The multiplier Π_{k≤j}cos(2πnξ^k) can change its sign and keep
  its modulus. Example (5.6(a)): θ = π, f = e(nx), n = 16553212, step from j = 2 to j = 3: ‖f∗μ_2 − f∗μ_3‖² = 3.70, but ‖f∗μ_2‖² − ‖f∗μ_3‖² = 0.006. For A_N Lemma 3 excludes exactly this.
  By the abstract, that theorem depends on Bourgain's entropy criterion (Israel J. Math. 63 (1988)): convergence would bound the covering numbers. For A_N they are bounded, by Proposition 3 for N = 2^j. My remark: for ‖f‖_2 ≤ 1
  and 0 < δ ≤ 1 they are ≤ Cδ^{−3} for all N ≥ 1 together, because every N ≥ 1/δ is within a factor 1 + δ of some M·2^j with 1/δ ≤ M ≤ 1 + 2/δ, and the proof of Proposition 3 works for each fixed M. So this criterion cannot give a counterexample to (1.4). This is not evidence that (1.4) is true.

## 5. Computations rerun

All runs used one core. The numbers are checks, not parts of a proof.

- **Author's script.** `check_lemma.py` reproduces its output exactly: 0 violations, worst ratio 1.4230759490985267. It tests only random polynomials, and these are far from extremal (5.3, 5.4(d)).
- **5.1 `a1_lemma23.py`.** (i) The formula for G(n,m) agrees with quadrature (error 9·10^{−10}). (ii) Lemma 2: 0 violations in 4000 random cases, θ also close to 1. Control with a negative coefficient: for
  f = e(x) − e(3x), θ = 1.5, G(0,3) = −0.643 and G(4,7) = −1.2·10^{−5}, so G grows under a shift; for f = e(x) − e(2x), θ = 1.05, ‖V_0f‖² = 1.914 < ‖V_{40}f‖² = 2.000. So f̂ ≥ 0 is needed.
  (iii) Lemma 3: 2495 cases with R = 1, …, 9; (6), (7), (8) and Steps 1–3 were tested separately; 0 violations.
- **5.2 `a2_lemma456.py`.** Constants of Lemmas 1, 4, 5, 6 and of Theorem 2 and Proposition 3. The chain of Lemma 4 for all L ≤ 300: 0 failures. Lemma 5: count of near pairs for θ down to 1.001, 0 violations;
  the bound (9) with the explicit constant of step 9 above is never violated. Lemma 6: weights, (11) and "tail of |f| ≤ 2.5 tail of f + 25/K", 0 violations.
- **5.3 `a3_sdp.py`** (semidefinite program). It maximizes ‖B_0 − X‖²/Δ over *all* Gram matrices with G ≥ 0 and G_{r+1,s+1} ≤ G_{rs}. This covers all f, θ and N at once for a given R. Result: 1.0000, 1.5000, 1.7999, 1.9997,
  2.1426, 2.2496, 2.3330, 2.3996 for R = 2, …, 9, then 2.538, 2.647, 2.759, 2.817 for R = 12, 16, 24, 32. This is 3(R−1)/(R+1) up to the accuracy of the solver. (For R ≥ 4 the solver reports reduced
  accuracy.) So 20 is safe with a large margin.
- **5.4 `a4_context.py`.** (a) f = e(x), θ = 1.5: ‖V_nf − V_{n+1}f‖² = 1.088, 1.658, 1.963 for n = 0, 1, 2. (b) See 6.3(c). (c) See 4.1. (d) θ = 2, slowly varying c_j: the ratio in (5) is 1.0000, 1.4999,
  1.7997, 2.3321, 2.6437, 2.8104, 2.8903 for R = 2, 3, 4, 8, 16, 32, 64; compare 3(R−1)/(R+1). (e) The one-stage example of 4.2 for h = 2, 4, 8, 16, 32: the norm of the maximum is at least
  0.86, 1.63, 3.20, 6.33, 12.61, that is about 0.4(log₂M)^{1/2}. (Here the limit law for b → ∞ was used.)
- **5.5 `a5_spike_exact.py`.** The same example with its exact finite parameters. h = 2: L = 64, 30 exponents; h = 4: L = 262144, 131070 exponents. The minimum of F is −1/h, the event A_N F ≥ h/2 − 1/h at the end of
  some block has frequency 0.61 in both cases (proved: > 0.2), and the norm of the maximum is 1.20 and at least 1.88 (proved: 0.22 and 0.78).
- **5.6 `a6_companion.py`.** (a) See the last item of 4.3. (b) Random f with f̂ ≥ 0, θ = π, 1.5, 1.1: ‖A_Nf − A_{2N}f‖² ≤ ‖A_Nf‖² − ‖A_{2N}f‖² for all N ≤ 2048. Covering numbers of {A_Nf : N ≤ 4096} (on a grid of N) for
  ‖f‖_2 = 1: at most 4, 8, 17, 33 for δ = 1/2, 1/4, 1/8, 1/16.

## 6. Literature check and novelty [A9]

### 6.1 What the sources say

- **[E49]**, p. 51: "By n_1 < n_2 < … we shall denote an arbitrary sequence satisfying n_{k+1}/n_k > c > 1". The word "integer" does not occur there. Theorem 2: ∫(f − φ_n)² = O((log log n)^{−2−ε}) is sufficient. The proof is a
  sketch that treats integers. Izumi (p. 89), Matsuyama (p. 259) and the review Zbl 0034.07201 quote the theorem for positive integers. P. 52: (5), a counterexample whose tail is bounded by a power of 1/log log log n (I cannot read the exponent in the scan);
  (6), a counterexample with growth (log log N)^{1/2−ε}; (7), for every f ∈ L² the averages are o((log N)^{1/2+ε}) a.e.; and the guess that a power of log log log n suffices.
- **[I51]**, p. 90, Theorem 1: if f has mean zero and (∫_0^1 |f(x+t) − f(x)|² dx)^{1/2} = O((log log(1/t))^{−2−ε}), then Σ f(n_kx)/k converges a.e. for every (n_k) with the Hadamard gap. By Kronecker's lemma the
  averages tend to 0. Footnote 1: "Theorems in this paper were first proved for integral n_k. Mr. G. Sunouchi remarked me that these hold for real n_k with trivial modification of proof."
- **[M66]**: sequences of positive integers; ‖f − s_nf‖_2 = O((log log n)^{−α}) with α > 1/2 is sufficient.
- **[F01]**, p. 295, for real λ_k with λ_{k+1}/λ_k ≥ q > 1: "Erdős [2] relaxed the condition to ‖f − s(n,f)‖_2 = O((log log n)^{−1−ε})."
- **[F00]**, p. 70 (my translation): "If θ is not an integer, then (LLN) can be proved, for functions other than Riemann integrable ones, by putting conditions on the modulus of continuity, as in
  Kac–Salem–Zygmund and its extensions by Erdős and Izumi. To prove it without them is very difficult." And: "It is
  not yet known whether (LLN) holds for all θ and all Lebesgue integrable f."
- **[R00]**: for non-integer a > 1 he refers to Kac–Salem–Zygmund (1948), Erdős (1949) and Izumi (1951) for functions that are not Riemann integrable, and quotes the power of log n.
- **[H]**, version 3: Theorem 1.1, for general lacunary integers O((log log n)^{−1/2}) is not sufficient; Theorem 1.2 with p = 2, the averages need not be O((log N)^{1/2−ε}). Exact geometric sequences are named only for
  integers ("the pure geometric case covered by Raikov's theorem", Section 8).
- **[G77]**, stationary sequences, σ_n = mean of n terms, R_2(n) = ‖σ_n‖². Theorem 4A (p. 303): σ_n → 0 a.s. if Σ_k R_2(k) lg lg k/(k lg k) < ∞. Corollary 4 (p. 305): this holds if R_2(k) = O((lg lg k)^{−2−ε}); for ε = 0
  there are counterexamples. Corollary 5 (p. 305): σ_n = o(lg lg n) a.s. for every stationary sequence, and nothing better is true. Theorem 7 (p. 316), quasi-stationary sequences, where only a
  bound |⟨ξ_k, ξ_{k+n}⟩| ≤ Φ(n), or ‖(ξ_{k+1} + … + ξ_{k+n})/n‖² ≤ Φ(n) for all k, is known: ΣΦ(n)/n < ∞ is sufficient (Erdős, Gál–Koksma), and this is sharp in this class.
  (Chobanyan, Levental, Salehi, Electron. Commun. Probab. 10 (2005) 218–222, extracted text: no monotonicity of Φ is needed. The condition is the same.)

### 6.2 The correct baseline for real sequences (my derivation from the lemmas of the claim)

*Let λ_1 ≥ 1 and λ_{n+1}/λ_n ≥ q > 1 be real numbers and A_Nf(x) = (1/N)Σ_{n≤N} f(λ_nx). If f ∈ L²(T) and Σ_k|f̂(k)|² log⁺log⁺|k| < ∞, then A_Nf → ∫_0^1 f a.e., and there is a maximal inequality.*

Proof. Lemmas 1 and 5 hold with λ_n in place of θ^n: far pairs are those with λ_m/λ_n ≥ 2K, near pairs have |m − n| < log(2K)/log q, and Σ_n exp(−π(λ_n² − 1)) ≤ C_q. Use (9) with N = 2^j and K = κ_j = exp(2^{j/2}), and sum over
j ≥ 0. If ĝ(0) = 0, then Σ_j‖A_{2^j}g‖_w² ≤ C_qΣ_k|ĝ(k)|²(1 + log⁺log⁺|k|). This bounds ‖sup_j|A_{2^j}g|‖_w². Since κ_j^{1/2} = κ_{j−2}, (11) shows that the condition passes from f to |f|. Then use (17) and density as in the
claim. ∎

This contains the exponent α > 1/2 of [M66], now for real sequences. It is also the convergence half of the "natural guess" in Section 8 of [H], version 3. So the honest comparison is:

| Class of sequences | Sufficient condition |
|---|---|
| all real lacunary sequences | Σ\|f̂(k)\|² log⁺log⁺\|k\| < ∞. No power of log log log is enough (4.2) |
| exact geometric sequences θ^n, θ > 1 real (**new, Theorem 1**) | Σ\|f̂(k)\|² (log⁺log⁺log⁺\|k\|)² < ∞ |
| θ^n, θ algebraic (Bourgain) | f ∈ L² |

For Theorem 2 the comparison is better for the author than the text says. For every f ∈ L² the earlier bound for real θ was o((log N)^{1/2+ε}) ([E49], (7); it also follows at once from Lemma 1 and (17)). For general
lacunary sequences this is nearly best possible (4.2, [H]). Theorem 2 replaces it by o(log log N) for θ^n.

### 6.3 Does a known theorem give Theorem 1 or 2 directly? No.

(a) *The sequence V_nf is not stationary* in L²(w dx), and a comparison with a stationary sequence goes in the wrong direction. By Lemma 2, G(n+t, m+t) decreases in t to Σ_{kθ^n=lθ^m} f̂(k)f̂(l). For
transcendental θ, n ≠ m and f̂(0) = 0 this limit is 0. So the stationary limit is an orthogonal sequence, and G is *larger* than its correlations.

(b) *The shift is not a contraction.* The bounds for square functions and covering numbers hold for contractions ([LW]), and the spectral criterion too (Houdré and Lacey, Ann. Probab. 24 (1996), Case 4). But for f = e(x),
‖V_nf − V_{n+1}f‖² = 2 − 2exp(−πθ^{2n}(θ−1)²) *increases* with n. So V_nf ↦ V_{n+1}f does not extend to a contraction, not even for f̂ ≥ 0.

(c) *Harmonizable and V-bounded sequences* ([RE79], Theorem 5; Dehay, Stochastic Process. Appl. 24 (1987); Houdré, Ann. Probab. 20 (1992); Houdré and Lacey, Case 3) do not cover it either. Sketch: if θ is transcendental, Kronecker's theorem gives integers k_j = κθ^j + δ_j, 1 ≤ j ≤ J, with prescribed
small δ_j ≈ θ^{−L}u_j, u_j generic. Let f = J^{−1/2}Σe(k_jx) with J much larger than L, and c_n = 1/(L−n) for 1 ≤ n ≤ 3L, n ≠ L. Then |Σc_ne(nα)| is bounded, but ‖Σ_{n<L}c_nV_nf‖ ≈ log L and ‖Σ_{n>L}c_nV_nf‖ = O(1). Numbers in 5.4(b): the
quotient grows from 0.58 (L = 4) to 1.30 (L = 128). So there is no uniform bound, and by Banach–Steinhaus some f ∈ L² gives a sequence that is not V-bounded. The verdict does not depend on this sketch.

(d) *The theorem on quasi-stationary sequences* ([G77], Theorem 7) applies, but it needs Σ_j a_j < ∞ for a_j = ‖A_{2^j}g‖². With Lemma 5 this gives the log log condition of 6.2, not (1).

(e) *Once Lemma 3 is known*, the rest is standard. (13) is the hypothesis of the abstract criterion of [LW] (Theorem 15), and a.e. convergence of A_{2^j}g follows from Σ_i i²(a_{2^i} − a_{2^{i+1}}) < ∞. For a_j → 0 this is
equivalent to Σ_j a_j(log j)/j < ∞, which is the condition of Gaposhkin's Theorem 4A.

(f) *For unitary operators and contractions Lemma 3 is elementary.* A_{RN} − A_N = (D_R(U^N) − 1)A_N with D_R(z) = (1/R)Σ_{r<R}z^r. By the spectral theorem one needs |1 − ζ|² ≤ C(1 − |ζ|²) for the values ζ = D_R(z), |z| = 1. This is (5) for
the stationary sequence 1, z, …, z^{R−1} in the Hilbert space C (use Re G_{rs} in the proof). The unitary dilation gives the case of contractions. Known consequences: the square function bound (Jones, Ostrovskii, Rosenblatt, Ergodic Theory Dynam. Systems 16
(1996) 267–305; [LW] Corollary 2) and the covering bound (Talagrand, Ann. Inst. H. Poincaré 32 (1996) 779–799; [LW] Corollary 3).

### 6.4 What exactly is new

1. Lemmas 2 and 3: the variance-drop inequality for averages of a sequence that is not stationary. The proof uses only that the correlations do not increase along a common shift. It holds for every real θ > 1 with an absolute constant.
2. Lemma 6: condition (1) passes from f to |f|. The idea is simple (|f| has no larger L² modulus of continuity than f), but it is needed.
3. The consequences for real θ: Theorem 1, Theorem 2, Proposition 3.

Not new: the form of the criterion, the exponents 2 and 1 in (1) and (3), the Rademacher–Menshov argument, the use of positivity.

I found no earlier version of 1–3 for θ^n with θ transcendental, and no theorem that gives them directly. What I looked at, besides the sources above: all 18 entries of zbMATH for "Riesz-Raikov" (titles and reviews: Bourgain, Petit, Fukuyama,
Rio, Fan, Lesigne, Lootgieter and others); Bergelson–Son, arXiv:2612.21300, Remark 5.2 (the question is open); the introduction of Lootgieter (2007); extracts of Rio (2000), Lesigne (1998) and Fukuyama (1994); a word search in the survey of
Aistleitner, Berkes and Tichy (arXiv:2301.05561), in Cuny–Fan (2017) and in Fan–Fan–Queffélec–Queffélec (arXiv:2601.06626, integers only); extracts of Houdré–Lacey (1996) and Móricz (1977). Web searches for strong laws under correlations that do not
increase along a common shift gave nothing. Philipp with Stout (1975) and with Berkes (1979) (abstracts), and Berkes (1976, extracted text, real n_k) prove invariance principles for lacunary series; Berkes assumes f bounded and
‖f − s_nf‖_2 = O(n^{−ε}). This is far stronger than (1). For Furman I found no paper on this question. This is a good search, but it is not a proof of novelty (Section 10).

## 7. Required fixes

Line breaks of the old text are ignored. All old texts are from `CONSTRUCTOR.md`. No theorem and no proof changes.

**Fix 1 (Section 0, baseline).**
- Old: "In short: the best earlier conditions known to me are a power of log n for every real lacunary sequence, so for every real θ > 1 (Kac–Salem–Zygmund 1948), and a power of log log n for lacunary *integer* sequences (Erdős 1949; ‖f − s_n f‖_2 = O((log log n)^{−c}), c > 1/2, Matsuyama 1966). I have not checked whether the last two proofs extend to real sequences such as θ^n. For general lacunary integer sequences a condition with log log log is **not** sufficient (Ho 2026)."
- New: "In short: for every real lacunary sequence, so for every real θ > 1, two kinds of conditions were known: a power of log n (Kac–Salem–Zygmund 1948) and a power of log log n (Erdős 1949, Theorem 2, quoted for real sequences by Fukuyama 2001, p. 295; Izumi 1951, Theorem 1 with footnote 1). For integer sequences ‖f − s_n f‖_2 = O((log log n)^{−c}) with c > 1/2 is sufficient (Matsuyama 1966). Lemmas 1, 5, 6 and (17) give the same for real sequences: Σ|f̂(k)|² log⁺log⁺|k| < ∞ is sufficient (Section 5, item 3). So the gain of Theorem 1 is from log log|k| to (log log log|k|)², and only for exact geometric sequences. For general lacunary integer sequences no power of log log log is sufficient (Ho 2026; stated for some power by Erdős 1949, p. 52)."

**Fix 2 (Section 0, credit).**
- Old: "|A_N f| ≤ A_N|f|, which is compatible with condition (1) (Lemma 6)."
- New: "|A_N f| ≤ A_N|f|, which is compatible with condition (1) (Lemma 6). For weakly stationary sequences the results that correspond to Theorems 1 and 2 are classical and best possible (Gaposhkin 1977, Theorem 4A, Corollaries 4 and 5). The sequence f(θ^n x) is not stationary in L²(w dx), and V_n f ↦ V_{n+1} f is not a contraction, already for f = e(x). New here is that monotone correlations can replace stationarity (Lemmas 2 and 3), and that condition (1) passes from f to |f| (Lemma 6)."

**Fix 3 (Section 5, item 2).**
- Old: "‖f − s_n f‖_2² = O((log log n)^{−2−ε}) is sufficient, for lacunary integer sequences. Quoted from Theorem A of item 3 and from Erdős, *Problems and results on diophantine approximations*, Compositio Math. 16 (1964) 52–65, pp. 57–58 (read)."
- New: "‖f − s_n f‖_2² = O((log log n)^{−2−ε}) is sufficient (Theorem 2). The definition says "an arbitrary sequence satisfying n_{k+1}/n_k > c > 1", without the word "integer"; but the proof is a sketch for integers, and Izumi and Matsuyama quote the theorem for integers. On p. 52 Erdős also states that in general some power of log log log n is not sufficient, and that for every f ∈ L² the averages are o((log N)^{1/2+ε}) a.e. See also Erdős, *Problems and results on diophantine approximations*, Compositio Math. 16 (1964) 52–65, pp. 57–58 (read)."

**Fix 4 (Section 5, item 3).**
- Old: "(Izumi, Tôhoku Math. J. 3 (1951) 89–103, p. 90, footnote (read), says that his own theorems of this kind hold for real n_k "with trivial modification of proof". I have not checked this for the theorems of Erdős and Matsuyama.)"
- New: "*Izumi*, Tôhoku Math. J. 3 (1951) 89–103, p. 90 (read), Theorem 1: if f has mean zero and (∫_0^1 |f(x+t) − f(x)|² dx)^{1/2} = O((log log(1/t))^{−2−ε}), then Σ f(n_k x)/k converges a.e.; footnote 1 says that this holds for real n_k "with trivial modification of proof". *Fukuyama*, Colloq. Math. 90 (2001), p. 295, quotes Erdős's condition for real λ_k, and in RIMS Kôkyûroku 1127 (2000), p. 70, he names Erdős and Izumi for non-integer θ. In fact, let λ_1 ≥ 1 and λ_{n+1}/λ_n ≥ q > 1 be real. The proofs of Lemmas 1 and 5 work for λ_n in place of θ^n. Take N = 2^j and K = κ_j = exp(2^{j/2}) in (9), and sum over j. For ĝ(0) = 0 this gives Σ_j ‖A_{2^j} g‖_w² ≤ C_q Σ_k |ĝ(k)|²(1 + log⁺log⁺|k|). By (11) and κ_j^{1/2} = κ_{j−2} the condition Σ|f̂(k)|² log⁺log⁺|k| < ∞ passes from f to |f|. With (17) it gives a.e. convergence for every such sequence. This contains Matsuyama's exponent c > 1/2."

**Fix 5 (Section 5, item 4).** After "that is, for integers.)" add: "In version 3 (23 October 2026) Corollary 1.4 is a remark after Theorem 1.1, Theorem 1.6 is Theorem 1.2, and Section 9 is Section 8."

**Fix 6 (Section 5, new item 7).** Add: "7. *Stationary sequences and contractions.* Gaposhkin, Teor. Veroyatn. Primen. 22 (1977) 295–319 (Theory Probab. Appl. 22 (1978) 286–310), for weakly stationary sequences with averages σ_n: Theorem 4A, a.e. convergence if Σ_k ‖σ_k‖² log log k/(k log k) < ∞; Corollary 4, ‖σ_k‖² = O((log log k)^{−2−ε}) is sufficient, and ε = 0 is not; Corollary 5, σ_n = o(log log n) a.e., and this is best possible. Theorem 7, for quasi-stationary sequences, where only a bound |⟨ξ_k, ξ_{k+n}⟩| ≤ Φ(n) is known: ΣΦ(n)/n < ∞ is sufficient (Erdős; Gál and Koksma 1950), and this is sharp. For averages of contractions the bounds of Proposition 3 are known: Jones, Ostrovskii, Rosenblatt, Ergodic Theory Dynam. Systems 16 (1996) 267–305 (square function); Talagrand, Ann. Inst. H. Poincaré 32 (1996) 779–799 (covering numbers); Lifshits, Weber, Math. Scand. 86 (2000) (both, and an a.e. criterion under an inequality like (13)). These theorems do not apply directly to f(θ^n x), see Section 0."

**Fix 7 (Section 5, last paragraph).**
- Old: "I found no earlier paper with a condition weaker than a power of log log n for non-algebraic θ, and no earlier version of Lemma 3."
- New: "I found no earlier paper with a condition weaker than a power of log log n that holds for every non-algebraic θ, and no earlier version of Lemma 3 for sequences that are not stationary. For stationary sequences and contractions the inequality is elementary, and its consequences are known (item 7)."

**Fix 8 (Section 6, first item, quantifier).**
- Old: "needs an f whose Fourier tail decays more slowly than every power (log log log n)^{−c} with c > 1."
- New: "needs an f for which ‖f − s_n f‖_2 = O((log log log n)^{−c}) fails for every c > 1."
- Reason: the tail may be small for many n and large for others. "Decays more slowly than every power" says more than what is proved.

**Fix 9 (Section 7).**
- Old: "largest ratio of the two sides without the constant 20 is 1.42."
- New: "largest ratio of the two sides without the constant 20 is 1.42. Random polynomials are far from extremal: for θ = 2 and f = Σ c_j e(2^j x) with slowly varying c_j ≥ 0 the ratio is close to 3(R−1)/(R+1), so the best constant in (5) is at least 3."

*Optional.* (i) The constant 20 can be replaced by 9 (step 7). (ii) Say next to Theorem 2 that the earlier bound for all f ∈ L² was o((log N)^{1/2+ε}) (Erdős 1949, (7)). This shows the strength of Theorem 2. (iii) Lemma 3 does not need
G_{rs} ≥ 0. (iv) Git ignores `*.out`. If `check_lemma.out` is to be kept, it needs another name.

## 8. NOTE.md and the sheet

`NOTE.md` (version `b1b83f9b…`) is correct in its mathematics. I checked Section 4: C(a^{1/r}) ≤ C log log(r+16) is right (for N ≥ r, r⌈N/r⌉ < 2N; for N < r use Theorem 2 with M = max(r,16)), and so is the lower semicontinuity of C(θ). Corrections:

1. "I read this only as quoted in the next two items": a free scan of [E49] is at users.renyi.hu/~p_erdos/1949-09.pdf.
2. "These theorems are stated for integer sequences." This is not exact for [E49], whose definition does not say "integer" (see 6.1).
3. The Izumi item should say that his Theorem 1 is a log log condition, and that the footnote extends it to real n_k.
4. The Fukuyama 2001 item: confirmed at the source, p. 295. It must be cited. Add Fukuyama 2000, p. 70.
5. "For real sequences the sheet already has Kac–Salem–Zygmund." This is not enough. See the next paragraph.
6. Ho: cite version 3. Add Gaposhkin 1977 and the other items of fix 6.
7. The sentence from Fukuyama's survey of 2012 ("transcendental case is still open") is confirmed in the extracted text.

*Sheet, "Evidence".* It gives only the condition of Kac, Salem and Zygmund for real θ. Whatever happens with the claim, one sentence should be added: "A power of log log n in place of log n is also known: P. Erdős, Trans. AMS 67 (1949) 51–56,
Theorem 2 (∫|f − s_n|² = O((log log n)^{−2−ε}); quoted for real sequences by Fukuyama 2001, p. 295), and S. Izumi, Tôhoku Math. J. 3 (1951) 89–103, Theorem 1 with footnote 1 (real n_k)."
In "What remains" the words "with the weak condition of Kac, Salem and Zygmund" should become "with the weak conditions of Kac, Salem and Zygmund, of Erdős, or of Izumi".

## 9. Label and public sentences [A10]

**"Partial progress" is a fair label**, if the condition on f stands in the same sentence. Reasons: the result holds for *every* transcendental θ, which is the case Bourgain asks about; the condition is weaker than what was known for these θ;
Theorem 2 holds for all f ∈ L², the class of the question. But Bourgain's question is not decided for a single transcendental θ, and the method cannot decide it (step 20). The status on the sheet stays "PARTIALLY SOLVED", question open.

**Accepted public sentence:**

> "For every real θ > 1, algebraic or not, the averages (1/N)Σ_{n≤N} f(θ^n x) converge almost everywhere to ∫_0^1 f for every 1-periodic f ∈ L² with Σ|f̂(k)|²(1 + log⁺log⁺log⁺|k|)² < ∞, and for every f ∈ L² they are o(log log N) almost everywhere;
> Bourgain's question, whether they converge for all f ∈ L² when θ is transcendental, remains open."

With the usual label: generated by AI, checked by a second AI agent as a hostile referee, not checked by a human. Allowed addition: "Earlier conditions for real θ had a power of log n (Kac, Salem and Zygmund 1948) or of log log n (Erdős 1949, Izumi 1951) in place of log log log."

**Sentences that are not accepted:**

1. "The question is solved" or "nearly solved", or "Bourgain's restriction to algebraic θ is not needed."
2. "The Riesz–Raikov theorem holds for every real θ > 1", without the condition on f.
3. "The first convergence result for transcendental θ" or "for all real θ". (Earlier: Kac–Salem–Zygmund, Erdős, Izumi; for almost every θ Rio and Fukuyama.)
4. "The condition is improved from log n to log log log n."
5. "A conjecture of Erdős is proved", "Erdős problem 996 is solved", or anything about the sequence [a^k].
6. "The condition is optimal" or "sharp". (Only the method is exhausted. For θ^n nothing is known about necessity.)
7. "The maximal function is bounded on L²", or "Bourgain's maximal inequality holds for all θ".
8. "Convergence holds for all bounded f" or "for all measurable sets".
9. "A new criterion for the strong law of large numbers." (The criterion is Gaposhkin's. New is the class of sequences.)
10. "Evidence for a positive answer to Bourgain's question."

## 10. What I did not check

- The proofs of [H], [M66], of Bourgain's and Lootgieter's theorems, and Gaposhkin's proofs. I read statements only. My verdict on Theorems 1 and 2 and Proposition 3 does not use any of them.
- Kac–Salem–Zygmund 1948 (quoted from the sheet and from [E49], [F01]); Gál–Koksma 1950, Jones–Ostrovskii–Rosenblatt 1996, Talagrand 1996 (only as quoted in [G77], [RE79], [LW]).
- [LW], Houdré–Lacey and Móricz (Z. Wahrsch. 38 (1977) 223–236): only extracted text. M. Weber's book *Dynamical Systems and Processes* (2009), a likely place for related results: not seen. The later papers of Gaposhkin: not seen.
- Bourgain's papers of 1990: the IHES server asks for an access check, so I compared the quotation with the sheet only. The companion theorem is known to me only from the abstract. I did not read the papers of Philipp, Berkes and Furman in full, nor the discussion pages of erdosproblems.com.
- In `NOTE.md`: the Takahashi item only at its statement; the sentence of the Fukuyama 2012 survey only in extracted text (it is there).
- Berkes and Weber, *On the convergence of Σc_kf(n_kx)*, Memoirs AMS 943 (2009): not seen (abstract only; it treats integers n_k and series).
- The optimal constant 3(R−1)/(R+1) in Lemma 3 is numerical. The remark 6.3(c) is a sketch.

## 11. Verdict

**VALID WITH MINOR FIXES** (fixes 1–9). Theorem 1, Theorem 2 and Proposition 3 are proved for every real θ > 1. The fixes concern the literature, credit and wording. Bourgain's question for all f ∈ L² and transcendental θ stays **OPEN**.
