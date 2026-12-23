# P049, covering estimate (2.13): hostile audit of CONSTRUCTOR.md

Object: `CONSTRUCTOR.md` in this folder (scout-analysis, 22 December 2026), Theorem 1, Corollaries 2 and 3, Remarks 1–4. The claim:
the Stein–Strömberg covering estimate (2.13) in Bourgain's ICM 1986 lecture holds with the weak type (1,1) constant C_{1,∞}(B) of the
centred maximal operator in place of n log n, for every symmetric convex body B, and conversely.
Sheet: `problems/p049-improving-n-log-n-covering-estimate-weak-convex/problem.tex`.

Auditor: independent hostile auditor (AI), 22 December 2026, round 1. No git command was run and nothing was posted. No human referee
has checked this report. Scripts and their outputs are in `audit/`, downloads in `audit/refs/` (not to be committed).

Where the seven points of the audit request are answered: 1 (source) in section 2; 2 (Lemmas 1 and 2) in steps 3–4; 3 (Lemma 3) in
steps 5–12; 4 (section 2.3) in steps 13–16; 5 (converse, Corollary 3) in steps 2 and 18; 6 (examples, numerics) in sections 4 and 5;
7 (novelty) in section 6.

Notation as in the claim: W = C_{1,∞}(B), K_1 = 2e³W, and β^*, β^{**}, β^{***} are the ball β enlarged n, n+1, n+2 times.

---------------------------------------------------------------------------------------------------------------------------------------

## 0. Result

**VALID WITH MINOR FIXES.** I found no gap and no error in the proof. The fixes concern wording, credit and precision. No step of the
proof has to change.

- **Theorem 1 and Corollaries 2 and 3 are correct**, with the constants 13 and 38e³. I checked every step by hand (section 3). Programs
  written from the text tested the complete selection on 148 families of cubes and its main step in 298 further runs, without a
  violation (section 4).
- **It is a partial answer to P049.** For Euclidean balls (2.13) holds with Cn. For general B, improving (2.13) is equivalent to improving
  C_{1,∞}(B) ≤ Cn log n, and that stays open. The sheet must keep the status OPEN.
- **New as far as I can tell.** I found Theorem 1 nowhere. Two of its three ingredients are known (issue 2).

The three most serious issues; none of them affects the truth of Theorem 1:

1. **The scope is overstated in places.** In the lecture the covering lemma *proves* C_{1,∞}(B) ≤ Cn log n for an arbitrary given B, and a
   better (2.13) would improve this bound. Theorem 1 goes the other way: it derives the covering estimate from the maximal inequality. So it
   gives no new bound for C_{1,∞}(B) for any B, and for Euclidean balls it uses the bound Cn known since 1983. The claim says this itself
   (section 4, third bullet), but "Settled: for the Euclidean ball Bourgain's hope is true" and "[Aldaz] asks the same thing" suggest more.
2. **Known ingredients are not credited.** Lemma 2 is the classical dual form of a weak type (1,1) inequality (Uy 1979, Davie–Øksendal
   1982), not an idea of Hagelstein–Nazarov–Radillo-Murguia 2026. The argument between the bands of radii in section 2.3 is in
   Criado–Soria 2013, who are not cited. What I found nowhere is Lemma 3 (weights are turned into a true subcollection with its own
   increments) and the equivalence for (2.12)–(2.13).
3. **Some statements are not precise.** "The best constant in (2.13)" has a meaning only when the constant in (2.12) is fixed, and the proof
   covers only constants ≥ 13 there. Theorem 2 of the ICM lecture is quoted with "<", the page has "≤". The sentence from IHES/M/86/17
   is second-hand. The gain for Euclidean balls is asymptotic: with the printed constants the new bound is smaller than Stein and
   Strömberg's own only for n > 10^22.

The public sentence that I would accept is at the end of section 7.

## 1. Claim as stated

> **Theorem 1.** There are absolute constants C_0, C_1 (C_0 = 13 and C_1 = 38e³ will do) such that for every n ≥ 1 and every symmetric convex
> body B ⊂ R^n the following holds. Every finite collection {B_α} of balls has a subcollection B_1, …, B_N, in a suitable order, with
> (A) m(∪_α B_α) ≤ C_0 m(∪_{j≤N} B_j),
> (B) Σ_{j≤N} (m(I_j)/m(B_j^*)) χ_{B_j^*} ≤ C_1 · C_{1,∞}(B) everywhere, I_j = B_j \ (B_1 ∪ ⋯ ∪ B_{j−1}).
> Conversely […], if every finite collection of balls has a subcollection with (A) and (B), where C_0 is replaced by A_0 and the right
> side of (B) by K, then C_{1,∞}(B) ≤ A_0 K.

**Corollary 2.** For Euclidean balls (2.13) holds with Cn.
**Corollary 3.** For φ : N → [1,∞): Lemma 4 holds with Cφ(n) in (2.13) for all n and all B if and only if C_{1,∞}(B) ≤ C'φ(n) for all n and
all B. The same holds inside every class of bodies.

## 2. Does it answer the sheet's question?

### 2.1 Side by side

| Sheet and source | Claim |
|---|---|
| Sheet: "Improving the n log n covering estimate behind the weak (1,1) bound". "What remains: any o(n log n) bound for general symmetric convex bodies, or an improved covering inequality (2)." | (2.13) holds with 38e³·C_{1,∞}(B) for every B, and up to absolute factors no selection does better. |
| ICM 1986, p. 874: Lemma 4 for "translates of dilates of the given B", with Cn log n in (2.13). "One might hope to improve the estimate (2.13)." | Euclidean balls: Cn. General B: equivalent to improving Theorem 2 of the lecture; open. |

### 2.2 The sources

- **ICM 1986, p. 874** (page image, `audit/refs/icm-010.png`). Theorem 2, Lemma 4, (2.12), (2.13) and the sentence are there as quoted, with
  one slip: Theorem 2 reads "C_{1,∞}(B) ≤ Cn log n", not "<" (an OCR error in the text copy `v2.txt`). By (2.3), p. 872, C_{1,∞}(B) is the
  smallest constant in the weak type inequality, so it is the W of the claim. Bourgain does not mention the bound Cn for Euclidean
  balls here; his hope concerns a general given B.
- **Stein–Strömberg 1983** (page images, `audit/refs/ss83-02.png` to `ss83-07.png`). The Lemma is on pp. 260–263, with c_1 = e²+1 in the first
  inequality. The deduction of Theorem 1 from the Lemma (p. 261) is the converse part of the claim. **Theorem 3, p. 264,
  m{Mf > λ} ≤ (cn/λ)‖f‖_1 for the centred operator of the standard ball, is stated and proved there** (pp. 264–265: comparison with the heat
  semigroup and Hopf's maximal ergodic theorem). The last estimate is written for "n large". This is harmless, see step 17.
- **IHES/M/86/17, section 8.** The direct download was refused (HTTP 403), and I did not work around it. A web search returned an indexed text
  with section 8 and Theorem 8.1, but without the page that has the lemma. So I could **not verify** "One could hope to improve the second
  inequality". It rests on the sheet, which says "image-checked". Nothing depends on it, since the ICM text says the same.

### 2.3 Assessment

- **Answered, two natural parts of the question.** (a) For Euclidean balls the order n log n in (2.13) can be replaced by n. (b) For every
  single B the covering lemma loses nothing against the maximal inequality, up to absolute factors.
- **Open.** Any o(n log n) in (2.13) for all symmetric convex B, or for cubes. By Corollary 3 this is the open problem on C_{1,∞}(B).
- **Direction.** An improved (2.13) was meant to improve C_{1,∞}(B). Theorem 1 cannot do that.
- **Aldaz** (arXiv:1605.05596, after Theorem 4.4) starts from "the big d log d part in the estimates for the maximal operator" and asks "whether
  some additional selection process can lead to an improvement in the bounds". For the covering sum, the claim answers this for Euclidean
  balls. For the maximal operator it answers nothing, because the analysis of the rule in Lemma 3 takes the maximal bound as input. So
  "asks the same thing" is too strong.

## 3. Step-by-step check

1. **Definitions, 1 ≤ W < ∞. OK.** M_B f is lower semicontinuous, so the level sets are open. M_B χ_B ≥ 1 on the open set B gives W ≥ 1. The
   least constant is attained, so strict and non-strict level sets give the same W.
2. **Converse (2.0). OK.** Q is compact, the balls B(x,R(x)/n) cover Q, and B_j^* = B(x_j,R(x_j)) exactly. The proof uses only
   Σm(I_j) = m(∪B_j) and m(B_j^*) ≤ λ^{−1}∫_{B_j^*}|f|.
3. **Lemma 1. OK.** For x ∈ β we have β^{***} ⊂ B(x,(n+3)r), and (n/(n+3))^n > e^{−3} strictly, so ∪P ⊂ {M_B f > e^{−3}λ} for every λ > 0. Only
   ∫f ≤ 1 is used. For P = ∅ the claim is trivial.
4. **Lemma 2. OK.**
   - *Atoms:* m(V) > 0 gives F ≠ ∅, so there is an atom of positive measure. Every g_β is constant on atoms.
   - *Minimax:* T is convex, compact and contains (1,…,1); Δ is a simplex; H is bilinear. Von Neumann's theorem applies.
   - *Choice of θ:* λ = K_1/m(V) > 0. The E_β ⊂ β are disjoint, so Σ_{β∈P} m(E_β) ≤ m(∪P) ≤ m(V)/2. Hence θ = χ_{F∖P} lies in T and
     H(θ,f) ≤ λm(V) = K_1. If P = ∅, take θ = (1,…,1).
   - *From almost everywhere to everywhere:* if G_θ(x) > K_1, the finitely many open balls β^{***} that contain x have an open, nonempty
     intersection, and G_θ ≥ G_θ(x) on it. This is needed, because (2) is used at single grid points.
5. **Lemma 3, scaling and basis. OK.** All quantities are scale invariant. Auerbach's lemma gives max|x_i| ≤ |x| ≤ Σ|x_i|.
6. **Random shift. OK.** For fixed x each coordinate of x−a is uniform modulo L, so P(x not good) ≤ n·2D/L = 1/2. The set of good pairs
   (x,a) is Borel and m(V) < ∞, so Fubini gives a shift for which the good part of V has measure ≥ m(V)/2.
7. **F_k and V_k. OK.** For good x ∈ β ∩ V and z ∈ β^{**}: |z_i−x_i| < (n+2)r < n²+2n = D. This is where r < nR is used. So β^{**} ⊂ τ_k. The V_k
   lie in different cells, hence Σm(V_k) ≥ m(V)/2.
8. **Grid Y and (3). OK.** nL is an integer, so |Y| = (nL)^n, and rounding down stays in the same half-open cell, with |x−z| < 1. With
   η = n^n: ηm(β)g_β ≤ n^n·n^{−n} = 1.
9. **From the weighted average to one ball. OK.** V' ⊂ ∪F_k and m(V') > m(V_k)/2 > 0, so Lemma 2 applies. By (3) the exponents lie in [0,1], so
   e^t−1 ≤ 2t may be used; (2) is used at the points of Y. The result is Σ_β p_β[(Ψ_β−Ψ) − (8ηK_1Ψ/m(V_k))·m(β∩V')] ≤ 0 with p_β ≥ 0, not all zero.
   So the bracket is ≤ 0 for some β with p_β > 0.
   *Can p_β exceed 1?* **No:** E_β ⊂ β∩V' gives p_β ≤ θ_β ≤ 1. Only the sum Σp_β can exceed 1 (it reaches 100 in my tests). **It does not
   matter,** because the p_β are never used as probabilities.
10. **J_j, termination, potential. OK.** β_j∩V ⊂ V_k since β_j ∈ F_k, so J_j = β_j∩V' = (β_j∩V)∖(β_1∪…∪β_{j−1}). The J_j are disjoint subsets of V_k,
    so Σm(J_j) ≤ m(V_k). Every selected ball covers new measure, so no ball is selected twice and there are at most |F_k| steps. The
    potential starts at |Y| and ends at ≤ |Y|e^{8ηK_1}.
11. **Numbers, n = 2. OK.** nL = 4n⁴+8n³ ≤ 8n⁴ for n ≥ 2, with equality at n = 2. n^{1−n}log(8n⁴) = 2.426 for n = 2, 0.719 for n = 3, and it decreases.
    So G ≤ 8K_1+3 ≤ 9K_1. Checked in interval arithmetic.
12. **From Y to all x; step 3. OK.** r_j ≥ 1 gives |z−y_j| < (n+1)r_j+1 ≤ (n+2)r_j. Balls of different F_k lie in different cells, so joining the
    sequences changes no J_j, and at each x only one cell contributes. The factor in (i) is ½·½ = ¼.
13. **n = 1. OK.** A minimal subfamily with the same union covers no point more than twice, B_j^* = B_j, and 2 ≤ 2W.
14. **Bands and I_j = J_j. OK.** The bands are treated from large to small radii. β_j ⊂ ∪F_ℓ gives β_j∖U_{>ℓ} = β_j∩V_ℓ, so the increment in the
    final order is J_j. Inside a band the radii need not decrease; Lemma 4 does not ask for that.
15. **(A) with 13. OK.** For a rejected ball β, y ∈ β_j^{**} and r < n^{ℓ+1} ≤ r_j give β ⊂ β_j^{***}. So the sum with β_j^{***} exceeds 1 on all of β, and
    integration costs ((n+2)/n)^n < e². For accepted balls ∪F_ℓ ⊂ U_{>ℓ}∪V_ℓ and m(V_ℓ) ≤ 4Σ_{S_ℓ}m(I_j). Total: 5+e² = 12.389 < 13.
16. **(B) with 38e³. OK.** Take the *lowest* band ℓ with x ∈ β_k^* for some β_k ∈ S_ℓ. Bands ℓ and ℓ+1 contribute ≤ 9K_1 each, by Lemma 3(ii) and
    β^* ⊂ β^{**}. For the bands i ≥ ℓ+2: nr_k < n^{ℓ+2} ≤ r_j, so y_k ∈ β_j^{**}, and these balls contribute at most Γ_{>ℓ}(y_k) ≤ 1 since β_k ∈ F_ℓ. The
    band ℓ+1 cannot be treated in this second way, and the proof does not try to. Total: 18K_1+1 ≤ 19K_1 = 38e³W.
17. **Corollary 2. OK.** It needs only Theorem 3 of Stein–Strömberg. For small n one can say that W is finite for each n. Their computation also
    works for every n: it gives W ≤ 2.51n for n ≤ 5, W ≤ 2(n−2) for n ≥ 6, and n−2+o(1) for large n (`check_constants.py`). By linear
    invariance the result holds for ellipsoids too.
18. **Corollary 3. OK, uniform in n and B.** (a) ⇒ (b) with C' = C²; (b) ⇒ (a) with C = max(13, 38e³C'). The argument works for each B
    separately, hence inside every class.
19. **Remarks and the sentence after Theorem 1. OK, but not precise.** Let K(B,A) be the best constant in (2.13) when the constant in (2.12)
    is A. Proved are W/A ≤ K(B,A) for every A, and K(B,A) ≤ 38e³W for A ≥ 13. For A < 13 no upper bound is proved. This restriction is easy
    to remove: the construction works for any measurable V ⊂ ∪F in place of ∪F, so it can be repeated on the uncovered set. After t rounds
    the constants are (1−(12/13)^t)^{−1} and t·38e³W. Remark 4 (closed balls) is correct.

## 4. Computations rerun

The constructor gave no scripts, so there was nothing to rerun. I wrote five programs from the text of the proof. Theorem 1 itself cannot fail
in low dimension: 38e³W ≥ 763, and Stein and Strömberg's own selection stays below 763 for n ≤ 29. So the tests put the *actual* value of the
linear program of Lemma 2 in place of K_1. Areas are computed in exact integer arithmetic, potentials in double precision.

| Command in `audit/` | What is tested | Result |
|---|---|---|
| `check_constants.py` | all numerical constants, in interval or rational arithmetic; the constant in Theorem 3 of Stein–Strömberg for all n | all correct |
| `duality_check.py` | Lemma 2 on 54 small systems: exact weak type constant K* of the finite operator (all subfamilies enumerated) against the value of the linear program | value ≤ 2K* always; largest ratio 0.27 |
| `band_lp_greedy.py 8` | Lemma 3, step 2, for squares in R², 256 runs. The linear program is solved at every step, and (1), (2) are re-evaluated in rationals. Also with the worst ball that the claim still admits | averaging inequality, final bound and passage from Y to x hold; the greedy ratio is ≤ 0.51 of its bound |
| `abstract_rounding.py` | the same rounding for 42 abstract set systems built against the greedy rule | (max G − η^{−1}log\|Y\|)/K ≤ 1.45; the proof allows 8 |
| `full_algorithm.py 12 5` | section 2.3 complete with the rule of Remark 1, cubes, n = 2 and 3, up to 22 bands, 148 families | J_j = I_j exactly; (A) ≤ 3.69 (allowed 13); bands ≥ ℓ+2 contribute ≤ 1, attained; rejected balls as claimed |
| `full_algorithm.py control` | the same without the rejection rule | the band estimate fails in 5 of 5 families, so the test can detect an error |

The outputs are in `audit/*_output.txt`. A second run of everything gave the same outputs; it took 15 minutes on one core of the busy machine.

## 5. Attempts to break the statement

- **Equal radii r.** If x ∈ β_j^*, then I_j ⊂ B(x,(n+1)r). The I_j are disjoint, so the sum is ≤ (1+1/n)^n < e without any selection.
- **Geometric radii r_i = (1+1/n)^i, all centres |y| < nr_i.** Taken in increasing order, all balls together give about e−1 at 0 for each i, so
  about (e−1)n log n per band and no bound for many bands. But the balls of the largest radius alone cover everything.
- **Many scales with 0 in every β^*.** Keeping all balls gives a sum that grows with the number of scales (up to 8.35 in the runs). The
  selection stays ≤ 2.03 in all 148 families.
- **Tilings, many tiny balls with a few large ones, clusters, dyadic grids.** No violation.
- **Cubes in high dimension.** W is only known to lie between cn^{1/4} (Iakovlev–Strömberg; the sheet lists an unrefereed claim of c√n) and
  Cn log n. A family of cubes that forces a large sum would therefore be read as a lower bound for W. With the present knowledge of W it
  could not contradict Theorem 1.

## 6. Literature check

**I found no paper that contains Theorem 1 or that improves (2.13) for any body.**

Read for this audit: the ICM and Stein–Strömberg pages above; Hagelstein–Nazarov–Radillo-Murguia arXiv:2610.30327 [HNR], completely; Aldaz
arXiv:1605.05596, section 4; Naor–Tao arXiv:0912.1140, Theorems 1.1 and 1.4; Criado–Soria arXiv:1304.3392, section 2; Davie–Øksendal, Lemma 2;
Tao, Lecture Notes 7 for 247B, Lemma 2.2; Verdera arXiv:2109.06690, section 4; arXiv:2612.15441, Theorems B and D and Lemma 3.56;
arXiv:2609.05377, Theorem 1.1; Young arXiv:cs/0205036, sections 1–3. **Not** read, cited through others: Uy 1979, Córdoba–Fefferman 1975,
Raghavan 1988.

### 6.1 Lemma 2 is classical

According to Verdera, N. X. Uy first dualized a weak type inequality (Ark. Mat. 17 (1979), 19–27), and A. M. Davie and B. Øksendal gave the
convenient form (Acta Math. 149 (1982), 127–152, Lemma 2 on p. 139; they separate convex sets and use the weak type bound). In Verdera's words
the dual statement (0 ≤ h ≤ 1, Λ(K) ≤ 2∫h dΛ, bounded image of h) "is indeed equivalent to" the weak type inequality. Tao's Lemma 2.2 even has the
constants of the claim: mass ≥ ½, bound 2K. Lemma 2 is this statement with K = e³W for the operator f ↦ Σ_β χ_{E_β}∫fg_β.
[HNR] use linear programming duality to select subfamilies. This step seems to be new there: of the direction "weak type ⇒ covering property"
for p = 1 they say that they "could not find it in the literature". But the claim calls the whole idea "theirs", and the dual statement is
much older.

### 6.2 What follows at once from 6.1, and what is new

For every finite family there are disjoint sets E'_β ⊂ β with Σm(E'_β) ≥ ½m(∪β) and Σ(m(E'_β)/m(β^*))χ_{β^*} ≤ 2eW, and conversely. So for disjoint
*pieces* of the balls the equivalence with the weak type inequality takes a few lines, with better constants. Theorem 1 adds that the pieces
can be the increments of a true subcollection, as Lemma 4 demands. That is a real addition. The text should say that the work lies there.

### 6.3 The argument between the bands is known

A. Criado, F. Soria, *Localization and dimension free estimates for maximal functions*, J. Funct. Anal. 265 (2013), 2553–2583, proof of
Theorem 2.1, has the scheme of section 2.3: bands [n^k,n^{k+1}] from the top down; a ball is kept if the sum over the earlier bands is ≤ 1 on it;
rejected balls are controlled by Chebyshev's inequality and slightly larger dilates; the total is at most the lowest band plus 1. Two
differences: they separate odd and even bands where the claim adds a second 9K_1, and their disjoint pieces are fixed before the selection.
They reprove in this way the localization theorem of Naor–Tao (J. Funct. Anal. 259 (2010), 731–779, Theorem 1.1).

### 6.4 Other close work

- **[HNR].** Uncentred operator of a basis; the selected part is ≥ 1/(256γ²) of the union; no dilates, no increments. Apart from the credit
  (6.1), the claim describes this paper correctly, and Theorem 1 does not follow from it.
- **arXiv:2612.15441, Lemma 3.56** (used for its Theorem D). Linear programming duality against the weak type constant and a rule "Z_j ≤ 1" between
  scales, for *weighted* coverings and Gaussian measures. The technique is close and should be named. There is no subcollection and no (2.13).
- **Rounding by an exponential potential.** The rule of Lemma 3 needs neither W nor the solution of the linear program. Such rules are well
  known in combinatorial optimization: P. Raghavan, J. Comput. System Sci. 37 (1988), 130–143; N. E. Young, *Randomized rounding without
  solving the linear program*, SODA 1995, 170–178.
- **p > 1.** Córdoba–Fefferman, Ann. of Math. 102 (1975), 95–100, is the model for "covering property ⇔ weak type".

### 6.5 Other citations in the claim

Correct: Aldaz (the quotation after Theorem 4.4; n^{1/4} for cubes at the end of his section 4), Naor–Tao Theorem 1.4 (constant 81),
arXiv:2609.05377v2 Theorem 1.1, arXiv:2612.15441 Theorem B. The last two are unrefereed, and the claim says so.

## 7. Verdict: VALID WITH MINOR FIXES

Needed before anything is made public:

1. **Scope.** Replace "Settled: for the Euclidean ball Bourgain's hope is true" by "(2.13) holds with Cn for Euclidean balls; for general B an
   improvement is equivalent to an improvement of C_{1,∞}(B) ≤ Cn log n and stays open". Say next to it that the covering estimate is deduced
   from the maximal inequality. Correct "asks the same thing" (section 0) and "in the sense of Aldaz's remark" (Remark 1).
2. **Sheet.** Keep the status OPEN and enter the result as partial progress.
3. **Credit.** Lemma 2: Uy, Davie–Øksendal. Section 2.3: Criado–Soria, Naor–Tao. Name arXiv:2612.15441, Lemma 3.56, and Córdoba–Fefferman. Say
   what is new (6.2).
4. **Precision.** Fix the constant in (2.12) wherever the "best constant in (2.13)" is used (after Theorem 1, Remark 1), or add the iteration of
   step 19.
5. **Quotations.** "≤" in Theorem 2 of the ICM lecture. Mark the IHES sentence as taken from the sheet.

Recommended:

6. Corollary 2: one line on small n (step 17).
7. Say that the gain is one of order only. The proof of Stein and Strömberg gives e²(1+o(1))n log n in (2.13). With W ≤ (½+o(1))n, the best that
   the heat semigroup argument gives, 38e³W is smaller only if log n > 19e, that is n > 10^22.
8. Lemma 3: remark that p_β ≤ 1 holds but is not needed. Refer to Raghavan and Young for the rounding.

**Public sentence that I would accept:**

> For every symmetric convex body B in R^n, the Stein–Strömberg covering lemma (Lemma 4 in Bourgain's 1986 ICM lecture) holds with the bound
> Cn log n in (2.13) replaced by C·C_{1,∞}(B), where C is an absolute constant and C_{1,∞}(B) is the weak type (1,1) constant of the centred
> maximal operator of B, and up to absolute constants no smaller bound is possible; hence n log n can be replaced by n for Euclidean balls, for
> which Stein and Strömberg proved C_{1,∞}(B) ≤ Cn in 1983, whereas for general convex bodies improving (2.13) is equivalent to improving
> C_{1,∞}(B) ≤ Cn log n, and this remains open.

It must carry the label "AI-generated proof, audited internally, not peer reviewed".

Not acceptable: "solves P049", "Bourgain's hope is true" without the restriction to Euclidean balls, or any wording that suggests a new bound for the
maximal operator.
