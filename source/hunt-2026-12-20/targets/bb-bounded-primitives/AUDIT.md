# P210 (Bourgain-Brezis, Open Problem 2, bounded primitives): hostile audit of CONSTRUCTOR.md

AI-generated audit, unrefereed, 22 December 2026.

- **Audited file:** `targets/bb-bounded-primitives/CONSTRUCTOR.md`, 491 lines, SHA-256
  `a64911010fda6df91da08eb63fc67a45fe5e09e6b8fb73ae64d66511b77c88d1`.
- **Question:** `problems/p210-bb-jems-open-problem-bounded-primitives-critical/problem.tex`.
- **My files:** scripts and outputs in `audit/`. Downloads are in `audit/refs/`, which git ignores.
- Section and equation numbers without a source are those of CONSTRUCTOR.md. I ran no git command, posted nothing, and
  did not open any `BLIND*.md` file.

**Notation**, as in the audited file: n ≥ 2, 1 ≤ l ≤ n−1, 1 < p < ∞, s = n/p, r = p/(p−1). X is the given l-form, Y the
bounded l-form with dY = dX. H^{s,p} is the Bessel potential space. B^s_{p,p} is the Gagliardo space W^{s,p} if s is not
an integer. **"The new case"** means the case that the file calls new: s not an integer and 2 < p ≤ n−l.

## 0. Result

I checked the proofs line by line and found no gap and no error. What needs correction is the text on novelty and credit.

| Statement | Verdict | Was it known? |
|---|---|---|
| Theorem A (B^{n/p}_{p,q}, 1 < q ≤ p) | **VALID** | For p ≤ 2 (preprint) and for l > n−p: yes. For p > 2, l ≤ n−p I found it stated nowhere, but for q = p it follows from a preprint (Section 4) |
| Theorem B (H^{n/p,p}) | **VALID** | On R^n: yes, Theorem 1.1 of arXiv:2608.07845 (preprint) |
| Corollary (Open Problem 2) | **VALID** | Integer s: as Theorem B. Other s: as Theorem A with q = p |
| The file as a whole | **VALID WITH MINOR FIXES** | The fixes (Section 8) concern novelty, credit and wording. No proof changes |

**The three most serious issues**

1. **The new case follows from an existing preprint, and the file says that it does not.** Section 2 says that Theorem 1.1
   of Dai, Deng, Shi, Wu and Yang (arXiv:2608.07845, 8 August 2026) does not answer the question for non-integer s. In the
   same dimension that is right. But one can extend X to R^{n+1}, apply their theorem there, and restrict the result to
   R^n. By the trace theorem this gives exactly the Gagliardo space, and restriction keeps the bound and the equation
   dY = dX. The argument is half a page (Section 4). So the new case is a short corollary of a preprint. What this project
   adds to it is the explicit statement and a direct proof. The good side: the new case now has two different proofs.
2. **The second novelty claim is not new.** Section 12 lists as new "the observation that in the Besov scale the scales
   decouple". Both preprints of Arsénio use exactly this. The key lemma (Lemma 1) is also not new in substance: the version
   that Theorem A needs on R^n follows from the statement of Lemma 2.2 of Long and Zou (arXiv:2611.41381). New is the
   combination, which removes Arsénio's restriction p ≤ 2.
3. **The support for Theorem B is overstated and references are missing.** The case r > 2 of (6.6), listed as new, is in
   Long-Zou, Proposition 3.1. The "three independent supports" of Section 8 are not independent. Two refereed papers on this
   question are not cited: Maz'ya 2010 (p = 2, l = 1, s = n/2) and Curcă 2025.

## 1. Claim as stated

- **Theorem A.** For 1 < q ≤ p, every X ∈ B^s_{p,q}(G;Λ^l), G = R^n or T^n, has Y ∈ B^s_{p,q} ∩ L^∞ with dY = dX and
  ‖Y‖_∞ + ‖Y‖_{B^s_{p,q}} ≤ C‖X‖_{B^s_{p,q}}, C = C(n,l,p,q).
- **Theorem B.** The same for H^{s,p}, C = C(n,l,p).
- **Corollary.** For 0 < s < n and p = n/s the same holds for W^{s,p} on R^n, on T^n and on bounded Lipschitz domains.

## 2. Does it answer the sheet's question?

| Sheet (and journal, p. 297) | CONSTRUCTOR.md, Corollary |
|---|---|
| "Let 0 < s < n, s ≠ 1, p = n/s and 1 ≤ ℓ ≤ n − 1. Is it true that given X ∈ W^{s,p}(Λ^ℓ), there is Y ∈ (W^{s,p} ∩ L^∞)(Λ^ℓ) such that dX = dY?" | "Let 0 < s < n, p = n/s, 1 ≤ l ≤ n−1, and let Ω be R^n, T^n or a bounded Lipschitz domain. Every X ∈ W^{s,p}(Ω;Λ) has Y ∈ (W^{s,p} ∩ L^∞)(Ω;Λ) with dY = dX and ‖Y‖_{L^∞} + ‖Y‖_{W^{s,p}} ≤ C ‖X‖_{W^{s,p}}." |

**Yes.** The ranges of s, p and l are the same, the spaces are the same, and there is a norm bound in addition.

- **Source.** I read the journal pdf. Remark 11 and Open Problem 2 are on p. 297, and the quotation in Section 1.1 is exact
  up to the omission it marks. The sheet's "p. 291" is wrong.
- **Space.** Bourgain and Brezis write "the fractional Sobolev space W^{s,p}" and do not define it for non-integer s.
  Brezis's own convention is W^{s,p} = F^s_{p,p} = B^s_{p,p} for non-integer s and F^s_{p,2} for integer s
  (Brezis-Mironescu 2018, Proposition 5.3, p. 1374, read). So Theorem A with q = p is the right reading. Somebody who prefers
  the Bessel potential space for all s is served by Theorem B.
- **Domain.** Remark 11 does not name one. Their Theorem 5 is on T^n, Theorem 5' on R^n and (0,1)^n. All are covered. Zero
  boundary values (their Theorem 5'') are not treated, and the file says so.
- **Bound.** Bousquet, Russ, Wang and Yung (2019) have the norm of dX on the right, which looks stronger. On R^n, with
  homogeneous norms, the two are equivalent: replace X by X − dd*(−Δ)^{−1}X.
- **Coverage table (Section 2).** Correct. An integer m satisfies m ≤ κ exactly if m < min(p,n), so l ≥ n−κ means l > n−p.
  Lines 1 and 5 are the sheet's "What remains". The new case forces 1 < s < n/2, l ≤ n−3 and n ≥ 4. The last column is
  incomplete (fix 5).

## 3. Step-by-step check

### 3.1 Lemma 1 (Section 4)

1. **(4.3), Lipschitz bound. OK.** Ψ(0) = 0 by homogeneity. The rest is scaling by m = max(|u|,|w|).
2. **Fubini step (4.4). OK.** ∫|Ψ(H_j∗ω)|dx ≤ Cδ^{−n}M^{r−1}∫b dx = CM^r, so everything converges absolutely. If y ∈ supp μ
   and |x−y| < δ, then B(x,δ) is a neighbourhood of y, so b(x) > 0. What is left out does not matter: the complement of supp μ
   has μ-measure 0, and the sphere |x−y| = δ has Lebesgue measure 0. With closed balls, b and a are upper semicontinuous, so
   there is no measurability problem.
3. **Comparison with a point mass. OK.** On B(y,δ) only sources in B(y,2δ) contribute to U, and ∫Ψ(U_0) = 0 by (4.1) and
   scaling.
4. **First error term. OK.** Powers of δ: −(n/r)(r−1) + n − n/r = 0. Powers of a: −1 + (r−1) = r−2.
5. **Second error term. OK.** As b ≤ a and r > 1, b^{r−1}(a−b)/a ≤ a^{r−2}(a−b). And
   ∫_{B(y,δ)}(a−b)dx = ∫|B(y,δ)∖B(z,δ)|dμ(z) ≤ Cδ^nT. No lower bound on b is used.
6. **Sum over the scales (4.6). OK for r < 2 and for r ≥ 2.** For k ≥ j, a_j^{r−2} ≤ g(a_k): for r < 2 since a_j ≥ a_k, for
   r ≥ 2 since a_j ≤ M. Also Σ_{j≤k}2^{1+j−k} = 4, and g is nonincreasing, so the sum is at most 4∫_0^M g. The constant is
   4/(r−1) or 4. It is finite for every r > 1 and tends to ∞ as r → 1, that is p → ∞, where nothing is claimed.
7. **Vanishing a_j(y), atoms. OK.** Only y ∈ supp μ is used, and there a_j(y) > 0 for all j. If μ has an atom at y, then a_k
   decreases to μ({y}) > 0 and the last sum only gets smaller. The point z = y contributes 0 to T_j.
8. **Torus, j ≥ 3. OK.** x ∈ B(y,δ) and z ∈ B(y,2δ) give |x−z| ≤ 3δ ≤ 3/8 < 1/2. So all differences are Euclidean and H_j is
   its own periodization. The sum over k in (4.6) starts at k = 3, and the bound is the same.

### 3.2 Section 5: profile and dual estimate

9. **(4.1) for Ψ(u,w) = 𝒜(u) − |w|^r. OK.** Exact, by the choice of the factor ‖φ‖_r^{−r} in 𝒜. 𝒜^{1/r} is a seminorm, so Ψ
   is Lipschitz on the unit ball.
10. **Coercivity (5.1). OK for every l ≥ 1.** The mean of ∂_i∂_jψ over a sphere is δ_{ij}Δψ/n, so the mean of Θ(x)a is
    (l/n)φa, and Jensen gives (l/n)^r. I checked (3.1), (3.2) and this mean symbolically for n = 2,…,6. For l = 0 the bound
    is lost, as it must be (Section 5).
11. **(5.2). OK.** n/r − n = −s, so H_j∗g = 2^{−js}(φ_j∗g, Θ_j∗g). All terms are finite for g ∈ L¹.
12. **Proposition 2(a). OK.** 2^{2j}Θ_j∗f = dd*(ψ_j∗f), and d*(g+h) = 0.
13. **Proposition 2(b). OK.** For k ≤ j two derivatives fall on the Littlewood-Paley kernel, with total weight
    2^{−(2+s)(j−k)}. This includes the low frequencies k = 0, 1, 2, because j ≥ 3. For k > j, 2N derivatives fall on Θ_j, with
    weight 2^{−(2N−s)(k−j)}, and 2N > s is assumed. Both are summable.
14. **Proposition 2(c). OK.** ψ̂(0) = 1 gives an m with φ̂ ≠ 0 on 0 < |ξ| ≤ 2^{1−m}. For k ≥ 3 the index k+m is ≥ 3, as
    needed. The frequencies k = 0, 1, 2 are handled by Young's inequality L¹ → L^r.
15. **Proposition 2(d). OK, in the right direction.** q ≤ p means q' ≥ p' = r, so q'/r ≥ 1. This is used twice: for the
    triangle inequality in ℓ^{q'/r} and for ℓ¹ ⊂ ℓ^{q'/r}. For q = p there is equality. For q > p the argument fails, and
    nothing is claimed. No finiteness of ‖g‖ in B^{−s}_{r,q'} is assumed beforehand.

### 3.3 Lemma 3 (duality)

16. **The subspace W and the bound on L. OK.** W is linear because 𝒵 is. By (5.3), ‖g+h‖_𝓑 ≤ C(‖g‖_1 + ‖h‖_𝓑) on W.
17. **(D1), (D2). OK.** (D2) needs 1 < q', r < ∞ for the dual of ℓ^{q'}(L^r), and this holds. ΣΔ_kf_k converges in L^p as s > 0.
18. **Hahn-Banach. OK.** (ζ,−ζ) ∈ W gives Y_1 = Y_2, so one form Y lies in L^∞ and in 𝓧. (d*η,0) ∈ W gives d(Y−X) = 0. No
    density of W is used. (l+1)-forms exist since l ≤ n−1.

### 3.4 Part II (Section 6)

19. **(6.1), (6.2). OK.** Hessian of k, −Δk = |x|^{s−n}, mean of Q equal to (l/n)Id: checked symbolically, also for γ = 0. No
    delta function at 0 appears, because ρ^{n−1}|∇k| ~ ρ^s → 0. As (s−n)r = −n, the radial integral in (6.2) factors out.
20. **Finite sums. OK.** ‖K_i‖_1 ≤ C2^{−is} and g ∈ L^r, so the partial sums converge in L^r, and ∫Ψ converges by (4.3).
21. **(6.3). OK.** The kernel on one annulus satisfies the hypotheses of Lemma 1, and (4.1) for it is (6.2).
22. **(6.4), (6.5). OK.** On E_k we have 2^k ≤ 1/|x|, so 2^{kn/r} ≤ |x|^{−n/r}.
23. **(6.7), (6.8). OK.** D is homogeneous of degree r. If x ∈ y+E_i then x−E_i ⊂ B(y,2^{1−i}), so b_i(x) ≤ a.
24. **(6.9). OK.** |x−z| lies between (R−|z−y|)_+ and R. The integrand is |w|^{−n/r}, the shell integral is that of ρ^{s−1}, and
    the powers of 2^i combine to v^{1/r}2^{−is} = 2^{−i(n−s)−is} = v.
25. **(6.10), r > 2. OK.** n(r−1)/r = s, so the shell integral is that of ρ^{n−1−s}. Minkowski in L^{r−1} is allowed since
    r−1 ≥ 1. Then v^{(r−1)/r}v^{1/r} = v, and Hölder on (P,μ) gives the factor a^{r−2}.
26. **Cases r ≤ 2 and r > 2. OK.** For r ≤ 2, D(b,Z)/b = min(Z^{r−1}, b^{r−2}Z) exactly. If b < a/2, then a ≤ 2(a−b), and (6.8)
    takes over. Together with (4.6) this gives (6.6) in both cases.
27. **Coarse part. OK.** J_3 ∈ L¹ ∩ L^{max(1,r−1)} since n/r < n and s < n. The Hölder exponents 1/(2−r), 1/(r−1) are correct.
28. **(M1), (M2). OK, also on T^n.** κ̂ is a symbol of order −s. (−Δm)^ is elliptic of order −s for |ξ| ≥ R_0. Both
    multipliers are smooth functions of ξ, so restriction to 2πZ^n is allowed. K is supported in |x| ≤ 1/8, so it is its own
    periodization.
29. **From L¹ ∩ L^∞ to L¹ (Proposition 5). OK.** Mollification keeps d*(g+h) = 0 and does not increase the norms. A weak limit
    in H^{−s,r} and the limit in L¹ are both limits of distributions, so they agree.

### 3.5 Section 7

30. **Domains (7.1). OK.** Proposition 2.3 of Brezis-Mironescu (p. 1358, read) covers bounded Lipschitz domains and all s ≥ 0.
31. **Homogeneous norms (7.2). OK.** The scaling by 2^m is exact for the dyadic norm, and C does not depend on m.
32. **W^{s,p} = B^s_{p,p} or H^{s,p} (7.3). OK.** Short, but both inequalities are correct, for s > 1 too.

**No step is marked GAP or ERROR.**

## 4. The new case also follows from Theorem B in dimension n+1

This is an observation of this audit. I have not found it in the literature.

**Claim.** If the statement of Theorem B holds in R^{n+1} for some p and l with 1 ≤ l ≤ n−1, then Theorem A holds on R^n for the
same p and l with q = p.

*Proof.* Put σ = (n+1)/p = s + 1/p, and let i: R^n → R^{n+1} be the inclusion of {x_{n+1} = 0}. By the trace theorem,
restriction maps H^{σ,p}(R^{n+1}) boundedly onto B^s_{p,p}(R^n) and has a bounded linear right inverse 𝓔. (Read in
J. Johnsen, W. Sickel, Math. Nachr. 281 (2008), 669-696, arXiv:1702.00712: Theorem 2.5 with (2.7), and Theorem 2.6 with
(2.10), in the isotropic case.)

1. *Extend.* For X = Σ_I X_I dx_I put X̃ = Σ_I (𝓔X_I) dx_I, without components containing dx_{n+1}. Then X̃ ∈ H^{σ,p} and
   i*X̃ = X.
2. *Solve in R^{n+1}.* Here pσ = n+1 is the critical relation, and l ≤ n−1 is an allowed degree. So there is
   Ỹ ∈ H^{σ,p} ∩ L^∞ with dỸ = dX̃ and a norm bound.
3. *Restrict.* Let Y = i*Ỹ, a form with coefficients in B^s_{p,p}(R^n). If Ỹ_ε are mollifications of Ỹ, then i*Ỹ_ε → Y in
   B^s_{p,p} and ‖i*Ỹ_ε‖_∞ ≤ ‖Ỹ‖_∞. So Y is bounded.
4. *Check dY = dX.* Z = Ỹ − X̃ is closed, so d(i*Z_ε) = i*(dZ_ε) = 0. And i*Z_ε → Y − X. ∎

**The same with Theorem 1.1 of Dai et al. in place of Theorem B.** Their theorem is for homogeneous spaces, taken modulo
polynomials. Let P_0 be a smooth cut-off to low frequencies. P_0X̃ is bounded. Apply their theorem to (1−P_0)X̃ and get u. Let
P_1 be a cut-off to still lower frequencies with P_1(1−P_0) = 0. Then Ỹ = P_0X̃ + (1−P_1)u has all the properties needed in step 2:
1−P_1 removes polynomials, keeps the equation, and puts u into the inhomogeneous space.

**Consequences.**

- The new case follows from arXiv:2608.07845. Example: n = 4, l = 1, s = 3/2, p = 8/3 comes from s = 15/8, p = 8/3 in R^5.
- This is a second proof of the new case. For p ≥ 2 the proof of Theorem 1.1 of Dai et al. has already been checked in this
  project (`lit-checks/P161.md`, Section 14).
- Part II together with the trace theorem would answer Open Problem 2 on R^n without Part I. Part I is still worth keeping: it is
  shorter, direct, and works on T^n at once.
- The argument gives nothing for q < p, because the traces of F^σ_{p,q} are B^s_{p,p} for every q.
- It does not work with the refereed theorem of Bousquet et al. In dimension n+1 that needs l > n+1−p, a smaller range.
- Dai et al. do not mention this. They write: "We use homogeneous Bessel-potential spaces Ẇ^{s,p} = Ḟ^s_{p,2}". Their
  text and the two preprints of Arsénio contain no remark on Gagliardo spaces or traces.

## 5. Consistency with known results

- **l = 0.** The statement is false (Y−X would be constant). The proof breaks exactly at (5.1), because Θ = 0.
- **Linear choice of Y.** A bounded linear choice is impossible: Bourgain-Brezis 2007, Proposition 9, for s = 1, l = 1; Arsénio
  2608.04237, Corollary 8.2 (preprint), for the homogeneous versions on R^n of all spaces used here. No conflict, because Y
  comes from Hahn-Banach.
- **Continuous choice of Y.** It exists, so there is no negative result to contradict. By Theorem A or B the linear map
  Y ↦ [Y] from 𝓧 ∩ L^∞ to 𝓧/ker d is onto. By the Bartle-Graves theorem it has a continuous right inverse. Section 9 lists this
  as unsettled (fix 7).
- **p > 1.** For p = 1 one has W^{n,1} ⊂ L^∞, so Y = X works and there is nothing to prove. The same holds for q = 1 in Theorem A.
  The proof needs r < ∞, that is p > 1, and its constants blow up as p → ∞. Both fit the statement.
- **s = 1.** Theorem B gives Bourgain-Brezis, Theorems 5 and 5'.
- **l > n−p.** Agrees with Bousquet, Russ, Wang, Yung, Theorem 1.2 (statement and their Section 8 read).
- **C. Zhang, arXiv:2610.35882** (4 September 2026, preprint) disproves an estimate of Bourgain-Brezis type for H^{−1/2} + L¹
  in every dimension N ≥ 2. The critical exponent there would be −N/2, so this is a different question and no conflict.

## 6. Computations

**My own scripts.** Let S = Σ_j|∫Ψ(H_j∗ω)dx| / ‖ω‖^r. Lemma 1 says that S is bounded. N is the number of dyadic scales on which ω
lives. As a control I replace 𝒜 by 1.05·𝒜, which destroys (4.1). Then S must grow linearly in N, and it does in every run (with a
small slope for large r).

*(a) Lemma 1 in dimension 1 with a general 2×2 kernel* (`a2_lemma1_1d.py`): cascades of point masses with equal, geometric and random
masses and signs, and a search that maximises S over all masses. (N = 160 was run without the search.)

| r | S, maximised, N = 5 / 20 / 80 | control, N = 5 / 80 / 160 |
|---|---|---|
| 1.02 | 1.06 / 1.53 / 2.39 | 1.17 / 3.26 / 5.18 |
| 1.25 | 0.90 / 1.21 / 1.72 | 1.03 / 2.56 / 4.10 |
| 1.6 | 0.83 / 1.09 / 1.27 | 0.89 / 2.00 / 3.18 |
| 2 | 0.91 / 1.09 / 1.14 | 0.78 / 1.63 / 2.56 |
| 3 | 1.37 / 1.46 / 1.62 | 0.64 / 1.17 / 1.75 |
| 6 | 9.1 / 9.0 / 7.6 | 0.51 / 0.73 / 0.97 |
| 20 | 6.2·10⁴ / 6.3·10⁴ / 6.0·10⁴ | 0.70 / 0.78 / 0.87 |

The slow growth for r near 1 is what (4.6) allows. For equal masses the bound behaves like (1−N^{−(r−1)})/(r−1). From N = 5 to
N = 80 this grows by the factors 2.65, 2.01, 1.50 for r = 1.02, 1.25, 1.6. I measured 2.25, 1.91, 1.52. For r = 1.02 the final value
is out of numerical reach. The large values for r = 20 reflect the size of this kernel (max 𝒜 ≈ 10⁹). For a third kernel
and r = 20, S = 370, 722, 999, 1061, 1095 for N = 5, 40, 160, 320, 640, so it levels off, while the control keeps growing
(2728, 3618, 5369 for N = 160, 320, 640). The left side of (4.6) was always below 0.75 of its explicit bound.

*(b) The kernel of Section 5 itself* (`a3_hodge_kernel_axial.py`), l = 1, dimension n, cascades of parallel forms on an axis:

| n, s, p | S, N = 5 / 20 / 80 | control, N = 5 / 80 |
|---|---|---|
| 4, 1.5, 2.667 (new case) | 0.62 / 0.88 / 0.96 | 1.22 / 2.93 |
| 5, 1.5, 3.333 (new case) | 0.57 / 0.85 / 0.95 | 1.19 / 3.04 |
| 6, 2.5, 2.4 (new case) | 0.79 / 1.03 / 1.09 | 1.39 / 3.00 |
| 10, 1.2, 8.333 (new case) | 0.69 / 0.99 / 1.05 | 1.31 / 3.41 |
| 6, 2, 3 (the sheet's example) | 0.66 / 0.93 / 1.01 | 1.28 / 3.05 |
| 3, 1, 3 (Bourgain-Brezis) | 0.51 / 0.74 / 0.83 | 1.07 / 2.86 |
| 4, 3, 1.333 (r = 4) | 1.33 / 1.34 / 1.34 | 1.81 / 2.51 |
| 3, 2.7, 1.111 (r = 10) | 1.03 / 1.03 / 1.03 | 1.42 / 1.74 |

A search over all masses, up to N = 40, gives at most 1.38.

*(c) (6.6) and (6.8)-(6.10)* (`a4_lemma4_scales.py`), exact in dimension 1, r from 1.05 to 15, N up to 80. The sum in (6.6), divided by
M^r, stays below 8.8 for r = 1.05, 4.7 for r = 1.5, 3.1 for r = 2, 1.9 for r = 4 and 1.0 for r = 15. The constants in (6.8)-(6.10) stay
bounded. The two shell integrals, computed for n = 2, 3, 4, 6, stay bounded as z → y.

*(d) Algebra* (`a1_algebra.py`): (3.1), (3.2), dd* + d*d = −Δ, (6.1), the two spherical means and all exponents. All correct.

**Reruns of the constructor's scripts** (`rerun_t1_output.txt`, `rerun_t2_output.txt`, `rerun_t3_output.txt`). They reproduce the
numbers of Section 11.

- `t1.py`, r = 1.2: sums between 2.7 and 9.2, control 9.0, 10.1, 14.0, 23.8, 45.1. For r = 1.5: sums between 2.8 and 18.8, control
  14.1, 16.0, 23.7, 40.3, 75.9. The script also runs r = 2, 3 and 6, which Section 11 does not report. There, too, the sums stay
  bounded (at most 62, 707 and 1.9·10⁶, each reached for N ≤ 10), while the control grows by a factor between 6 and 7 from N = 5 to
  N = 80.
- `t2.py`: |∫Ψ| is at most 6.2, 2.6, 0.10, 0.004 for r = 1.25, 1.5, 3, 5.
- `t3.py`: all identities hold.

These runs are sanity checks. The verdicts rest on Section 3.

## 7. Literature check

### 7.1 Are the four preprints described correctly?

| Preprint (none is refereed) | Check of the description |
|---|---|
| Dai, Deng, Shi, Wu, Yang, arXiv:2608.07845v1 (8 August 2026) | Theorem 1.1, its range, the spaces Ḟ^{n/p}_{p,2}(R^n) and the AI statement ("assisted by the TARS system") are correct. The conclusion drawn in Section 2 is not (issue 1) |
| Arsénio, arXiv:2609.33876v2 (27 November 2026) | Theorems 1.1 and 1.2 and the quotation about misconduct are correct. Not said: his Besov proof already uses only single scales |
| Arsénio, arXiv:2608.04237v1 (4 August 2026) | Theorem 1.3 and the trace-free operator are correct. Not said: Theorem 1.5 (Besov spaces, 1 ≤ q ≤ p ≤ 2, p' even), and the decoupling |
| Long, Zou, arXiv:2611.41381v1 (30 November 2026) | The cited statements and the AI statement (ChatGPT) are correct. Not said: they hold for every exponent > 1, so the case r > 2 is included |

**Decoupling in the Besov scale, in Arsénio's words.** 2608.04237, Section 5.2: "The Hilbertian identity can be localized to each
dyadic annulus. The L^∞(ℓ¹) estimate from Corollary 4.6 then allows the localized bounds to be summed over all dyadic
blocks." In the proof of Theorem 6.2: "we used that ℓ¹ ⊂ ℓ^{t/r}, for t ≥ r". This is step (d) of Proposition 2. 2609.33876,
p. 3, on the single-scale case of his Proposition 1.3: "This simpler version of the nonlinear cancellation estimate is used in
the Besov setting. The full multiscale estimate (1.3) is needed in the Triebel-Lizorkin setting."

**Lemma 1 and Long-Zou.** Their Lemma 2.1 is (4.6), with the same function g. Their Lemma 2.2, for kernels H_j supported in disjoint
shells, reads |Σ_{j=N}^M ∫Ψ(H_j∗ω)| ≤ C(L_Ψ + V)‖ω‖^r, and V = 0 under (4.1). The lemma also applies if some of the H_j are
replaced by 0. Using it for the j with a positive integral and for the j with a negative one gives (4.2). If ψ is chosen constant for
|x| ≤ 1/2, the kernel of Section 5 lives in the shell 1/2 ≤ |x| < 1, so this covers what Theorem A needs on R^n.

**The case r > 2 of (6.6).** Step 2 of their Proposition 3.1 contains it, with the same split of Δ_p(b,z)/b for p ≥ 2 (their p is our
r).

### 7.2 References that are missing

- **V. Maz'ya, J. Eur. Math. Soc. 12 (2010), 221-240** (refereed; read as arXiv:0808.0414). Proposition 3 is the case l = 1, p = 2,
  s = n/2. From the introduction: "An assertion dual to (3) replies in affirmative to Open Problem 2 on p. 297 in [BB2] for the
  particular case l = 1, p = 2, s = n/2."
- **E. Curcă, "Some Bourgain-Brezis type solutions via complex interpolation", Ann. Sc. Norm. Super. Pisa, DOI
  10.2422/2036-2145.202304_002** (refereed, online 7 March 2025; read as HAL hal-04097900, versions 2 and 4). It is mentioned in
  `lit/X2.md`, but not in CONSTRUCTOR.md. Three places matter. The first two are about the divergence equation, l = n−1:
  - Theorem 3 states the result in Ḃ^{n/p}_{p,q} for all 1 < p, q < ∞, "the proof being technically the same" as for the theorem of
    Bousquet et al. So q > p is not open for l = n−1.
  - Theorem 10 is a weaker statement by interpolation: p ≥ 2, X ∈ Ḃ^{n/p}_{p,q} with 1 < q < 2, Y in L^∞ ∩ Ḃ^{n/p}_{p,2}.
  - The end of Section 1.4 remarks, without proof, that one can obtain an analogue of Theorem 10 for Hodge systems. This includes p > 2
    and small l, but Y is only in the larger space. It does not answer the question for B^s_{p,p}, p > 2.
- **E. Curcă, thesis, Lyon 2020** (HAL tel-04798064), Theorem 5.42: the approximation theorem of Bousquet et al. in Besov spaces, 1 < q ≤ ∞,
  on stratified groups such as R^n. It is stated with the remark that the proof follows "the same lines". The usual iteration
  should then give all B^{n/p}_{p,q}, 1 < q < ∞, for l > n−p. I did not write this out.
- **Bousquet et al. 2019 for p ≤ 2.** Their theorem includes l = n−1 for every p. The table does not say so.

### 7.3 Is the new case in the literature?

I found no source from before 19 December 2026 that states it. I searched the local index of arXiv metadata, the arXiv API, OpenAlex
(works citing the papers of 2007 and 2019 and arXiv:2608.07845), HAL and the open web. I also read or searched these related
papers. None contains the case p > 2, l ≤ n−p for non-integer s: Curcă, arXiv:2604.23158 (its Corollary 13 is conditional);
Stolyarov, arXiv:2608.21135; Long-Zou, arXiv:2609.12755; arXiv:2611.07904 (only W^{1,n}); Zhang, arXiv:2610.35882.

### 7.4 What is new, in my judgement

1. The explicit statement for non-integer s with 2 < p ≤ n−l. For R^n it is a short corollary of arXiv:2608.07845 (Section 4).
2. A direct and nearly self-contained proof of it, about two pages.
3. The Besov spaces B^{n/p}_{p,q} with 1 < q < p in the same range. I see no way to get these from the preprints by traces.
4. The written-out versions on T^n and on bounded Lipschitz domains.

The ingredients come from others: the profile from Dai et al., the summation from Long-Zou (after Stolyarov), the decoupling from
Arsénio, the duality scheme from Bourgain-Brezis and Maz'ya.

## 8. Minor fixes

None of them touches a proof.

1. **Lines 13-14, 79, 87-89, 428** (new case). Replace "do not answer the question for all X ∈ W^{s,p}. Theorem A does." by, for example:
   "do not cover all X ∈ W^{s,p} in dimension n. Applied in R^{n+1} and restricted to a hyperplane they do, by the trace theorem.
   Theorem A gives a direct proof." Add the argument of Section 4 or a pointer to it. The same remark stands in
   `lit-checks/P161.md` (Section 14), `lit/L02.md` and `LITERATURE.md` (row P210). These notes need the same correction; I did not
   touch them.
2. **Lines 481-483** ("New here"). Delete the decoupling and credit it to Arsénio. Say instead that the combination allows p > 2.
3. **Lines 475-483** (Long-Zou). Say that Lemma 1 is a variant of their Lemmas 2.1 and 2.2 for every r > 1, and delete "the case
   r > 2 of (6.6) in this form" from the list of new items.
4. **Lines 407-413.** Replace "Three independent supports". Part II uses the profile of Dai et al. and the estimates of Long-Zou. For p < 2
   it is a second proof next to Arsénio's Theorem 1.2. For p > 2 only Dai et al. and this file are available, and they share the profile.
5. **Lines 79-85** (table). Add: Bousquet et al. 2019 for l = n−1 and all p ≤ 2; Maz'ya 2010 for p = 2, l = 1; Arsénio 2608.04237,
   Theorem 1.5.
6. **Sections 12 and 13.** Add the references of Section 7.2.
7. **Lines 434-437** ("Not settled"). A continuous choice of Y exists (Section 5 above), and a bounded linear one does not. For
   B^s_{p,q} with q > p, add what Section 7.2 says about Curcă's paper and thesis.
8. **Section 11.** The scripts `t1.py`, `t2.py`, `t3.py` are only in an uncommitted folder. Move them next to the claim or say that they are
   not available. The scripts in `audit/` can be committed.

## 9. Suggested sheet text

> **Status: SOLVED (claimed). The answer is yes.** Let n ≥ 2, 0 < s < n, p = n/s and 1 ≤ ℓ ≤ n−1, and let Ω be R^n, the torus T^n or a
> bounded Lipschitz domain. For every ℓ-form X with coefficients in W^{s,p}(Ω) there is Y ∈ (W^{s,p} ∩ L^∞)(Λ^ℓ) with dY = dX
> and ‖Y‖_∞ + ‖Y‖_{W^{s,p}} ≤ C‖X‖_{W^{s,p}}, where C depends only on n, ℓ, p and Ω. Here W^{s,p} is the usual Sobolev space for integer s
> and the Gagliardo space B^s_{p,p} for other s. On R^n and T^n the same holds for the Bessel potential spaces H^{n/p,p}, and for
> the Besov spaces B^{n/p}_{p,q} with 1 < q ≤ p.
>
> **Credit.** Refereed: s = 1, Bourgain and Brezis (2007), Theorem 5; ℓ > n−p, Bousquet, Russ, Wang and Yung (J. Funct. Anal. 276 (2019),
> Theorem 1.2); p = 2, ℓ = 1, Maz'ya (J. Eur. Math. Soc. 12 (2010)). Unrefereed preprints of 2026: p ≤ 2, D. Arsénio, arXiv:2609.33876
> (for p = 2 also arXiv:2608.04237); all p in the scale H^{n/p,p}(R^n), hence all integer s, X. Dai, W. Deng, Y. Shi, T. Wu and Y. Yang,
> arXiv:2608.07845 (AI-assisted). Our direct proof takes its profile from the last paper and its summation estimates from
> Z. Long and W. Zou, arXiv:2611.41381 (AI use declared), who build on D. Stolyarov.
>
> **What is new here.** For non-integer s with 2 < p ≤ n−ℓ (so 1 < s < n/2 and ℓ ≤ n−3; for example n = 4, ℓ = 1, s = 3/2, p = 8/3) we found
> no statement in the literature. This project gives a direct proof, which also covers B^{n/p}_{p,q} with 1 < q < p, the torus and
> bounded Lipschitz domains. On R^n the case W^{s,p} also follows from arXiv:2608.07845, applied in R^{n+1} and restricted to a hyperplane. The
> proof was found and written by AI and audited by AI. No human has checked it.

**Corrections to the sheet.** Location: p. 297, not p. 291. Add arXiv:2608.07845 to the evidence. It is from 8 August 2026 and contains the
sheet's own example s = 2, p = n/2. "What remains": nothing of the printed question.

**Outside the printed question, not settled here:** B^{n/p}_{p,q} with q > p for l ≤ n−p; F^{n/p}_{p,q} with q ≠ 2, p for l ≤ n−p, except
Arsénio's range 1 < p ≤ q ≤ 2; zero boundary values; an explicit construction of Y.

**Label.** "Solved by this project" would overstate our part: integer s and p ≤ 2 are due to others, and on R^n the rest is a corollary
of a preprint. If the coordinator uses the green disk, the credit line should say this.

## 10. Verdict

- **Theorem A: VALID.**
- **Theorem B: VALID.**
- **Corollary (Open Problem 2): VALID.**
- **CONSTRUCTOR.md as a document: VALID WITH MINOR FIXES**, the eight items of Section 8.

**What I did not check.**

- Textbook facts used without fetching a source: Mikhlin-Hörmander, de Leeuw, the Fourier transform of |x|^{s−n}, Bartle-Graves.
- The proofs of the refereed theorems of Bourgain-Brezis and of Bousquet et al.
- The proof of Theorem 1.1 of Dai et al. for p < 2. No one in this project has audited it. The new case does not need it.
- The proofs in Arsénio's preprints, beyond the places quoted.
- E. M. Stein's paper of 1962 on traces of potentials could not be fetched. I cite Johnsen-Sickel instead.
