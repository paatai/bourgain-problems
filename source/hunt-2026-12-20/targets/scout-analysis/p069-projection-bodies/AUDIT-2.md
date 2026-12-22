# P069, second part (bodies of revolution): hostile audit

AI-generated report by an AI referee, 22 December 2026, about 10:15 UTC. The audited claim is AI-generated too. As far as
I know, no human mathematician has checked either text. Nothing here is peer reviewed.

Audited file: `CONSTRUCTOR-2-revolution.md` (365 lines, md5 `d799c8aa4f697f2be5a50d212c08b098`), with `NOTE.md`,
`check_revolution.py` and `check_revolution.out`. The first part, `CONSTRUCTOR.md`, was not audited. Equation numbers and step
numbers are those of the claim. Line numbers refer to the audited file. My scripts and their outputs are in `audit-2/`.

Section 9 (added at 14:20 UTC) is the audit of the first version of the paper `papers/p069-iterated-projection-bodies.tex`. Section 10 (added at 15:25 UTC)
checks the final version. It also corrects this report: an earlier proof of the classification, [CP26a], had been missed. Sections 0–8 are about the earlier text.

## 0. Result

**Theorems 1, 2 and 3: each VALID WITH MINOR FIXES.** I found no mathematical error. I checked the whole proof by hand, line by
line, and tested its formulas and inequalities with independent code. All fixes concern the text; Section 6 lists them.

The three most serious issues:

1. **Prior work is missing, and one sentence about it is wrong.** Lines 20–21 say that for bodies that are not polytopes only local
   statements near the ball were known for Π²K = cK. Problem N108 in the public repository `paatai/nazarov-problems` (AI-generated, 9–10 December
   2026) already has, for R³: Proposition 5, special cases of Corollary 4, a first-order version of Lemma 6, and a conditional
   version of Theorem 2. It names the strictly convex case as open. New in the claim, as far as I can see: the strictly convex case
   in general, the results for n ≥ 4, the unconditional convergence, and Theorem 3. Details are in Section 5.1.
2. **The result covers one special class.** It says nothing about spaces without rotational symmetry, and the key argument does not
   extend to them (Section 2.3). The general classification asked for on the sheet stays open.
3. **Case (iii) of Theorem 3 is close to a restatement of the question.** Because Π is injective on origin-symmetric bodies, "k-fold
   projection body for every k" means the same as "has a complete backward orbit". The new content is the two limits of the orbit and
   the existence of uncountably many such spaces. No example is explicit. "Both questions answered" (title) and "complete answer"
   (line 4) are too strong for question 2.

Suggested status: **partial progress; the problem stays OPEN.**

## 1. Claim as stated

Π is the projection body operator and n ≥ 3. A body of revolution is a convex body invariant under all rotations about some line. A
cylinder is a right circular cylinder. P(K) = |ΠK|/|K|^{n−1} is Petty's product.

- **Theorem 1.** For a body of revolution K ⊂ R^n these are equivalent: (a) Π²K = cK for some c > 0; (b) Π^iK = AK for some i ≥ 1 and
  some A ∈ GL(n); (c) K is an ellipsoid with centre 0 or a cylinder with centre 0.
- **Theorem 2.** If K is a body of revolution and not a cylinder, then Π^kK → B_2^n in the Banach–Mazur distance.
- **Theorem 3.** Let B_X be a linear image of a body of revolution, dim X = n. Then X has the property of question 2 if and only if
  (i) X = ℓ_2^n, or (ii) X = ℓ_2^{n−1} ⊕_∞ R, or (iii) X = X_0 for a sequence (X_j), j ∈ Z, of such spaces in which X_{j+1} is
  isometric to the space with unit ball Z(B_{X_j}), with X_j → ℓ_2^{n−1} ⊕_∞ R as j → −∞ and X_j → ℓ_2^n as j → +∞. In case (iii) the
  sequence is unique up to isometry and the X_j are pairwise not isometric. Every number strictly between P(B_2^n) and
  P(B_2^{n−1} × [−1,1]) is the value P(B_X) of a space of type (iii), so there are uncountably many of them.

## 2. Does it answer the sheet's question?

### 2.1 Side by side

| Sheet (`problem.tex`) | Claim | Answered? |
|---|---|---|
| "For which Banach space X is the space isometric to Y where B_Y = Z(B_X)?" | Theorem 1, (b) ⇔ (c): "Π^i K = A K for some i ≥ 1 and some A ∈ GL(n)" ⇔ "K is an ellipsoid with centre 0 or a cylinder with centre 0" | Completely, but only for n ≥ 3 and B_X a linear image of a body of revolution |
| "For which Banach space X is B_X = Z(Z(⋯(Z(K_k)))) [k-fold] for some body K_k and every k = 1,2,…?" | Theorem 3: "(i) X = ℓ_2^n; (ii) X = ℓ_2^{n−1} ⊕_∞ R; (iii) there is a sequence (X_j)_{j∈Z} of such spaces with X_0 = X, …" | Same class. Two spaces, and a family described only through the iteration |
| "What remains: the general classification." | Section 7, not settled: "Both questions for spaces without rotational symmetry." | No |

X is isometric to Y exactly when Z(B_X) = T(B_X) with T linear and invertible. By (S1) this property passes from K to every linear
image of K. So Theorem 1 with i = 1 does answer question 1 for the class.

### 2.2 Natural class or trivial special case?

I would not call it trivial.

- N108 studied this class in R³ and left the strictly convex case open, also after a
  [later note](https://github.com/paatai/nazarov-problems/blob/0de484ee5151c1fb75d5f3b1171f60587505924a/targets/projection-body-fixed-points/constructor_G.md)
  devoted to that case.
- Petty's inequality for this class was a separate theorem in 2026 (Mielke-Sulz; Dorrek). Before that, Saroglou had a non-sharp
  bound for it (arXiv:1409.4347, Theorem 1.8).
- The same class is studied for related operators (Alfonseca–Kim for intersection bodies, Stancu for floating bodies).

It is still a special case. Rotational symmetry reduces the body to one function of one variable. Up to linear maps the class
contains only two of the known solutions of Π²K = cK, the ball and the cylinder. The product formula gives many more: in R³ every
C × [−1,1] with C a centrally symmetric planar body, in higher dimensions also B^k × B^{n−k} with 2 ≤ k ≤ n−2, and so on.

### 2.3 Why the argument stops here

Take a body K = {(y,z) : y ∈ D', |z| ≤ f(y)} over a general base D'. The section S_t(K) of ΠK at height t still has a support
function that is a supremum of linear functions of f. The proof of Proposition 3 would then need the upper bound

V(S_t(K)[m−1], S_t(M)) ≤ |S_t(K)|^{(m−1)/m} |S_t(M)|^{1/m}, m = n − 1.

Minkowski's inequality is the opposite inequality, with equality only for homothetic sections. For bodies of revolution all sections
are balls, so equality holds. This is where the symmetry is used, and it cannot simply be dropped.

## 3. Step-by-step check

Notation of the claim: m = n − 1 ≥ 2; D is the unit ball of R^m and κ_m = |D|; p is the slope of the profile f; b is the half-height
of the lateral part ("belt"); F = {p = 0} is the flat top, with radius r_0; U = |ω·e| for ω uniform on S^{m−1}; γ = mκ_m E U;
R = R_K(t) is the radius of the section of ΠK at height t, and R_0 = R(0).

### Section 1 of the claim (preparations)

1. **(S1)–(S5): OK.** Recomputed: Π²(AK) = |det A|^{n−2}AΠ²K. In (S4), n|ΠK| = ∫h_{Π²K}dS_K ≥ n|K|^{(n−1)/n}|Π²K|^{1/n}. The n-th power
   gives P(ΠK) ≤ P(K), with Minkowski's equality case.
2. **Profile, (1.1)–(1.3): OK.** f is continuous at 1: concavity gives f(1) ≤ lim f, closedness of K gives ≥. In (1.1) both integrals
   equal κ_m∫p(s)s^m ds. In (1.2) the upper and the lower half give ½ each and are equal under y → −y; the lateral area element 2b dσ
   times ½ gives b. (1.3) is the image of a weak*-compact convex set under a weak*-continuous linear map, because p(|y|) ∈ L¹(D).
3. **(1.4), (1.5): OK.** The φ part and the ψ part are maximized separately, and the ψ part gives bγ.
4. **Distribution statements: OK, also for m = 2.** The density of U is const·(1−x²)^{(m−3)/2}. For m = 2 it is unbounded at x = 1 but
   integrable. The proof uses only 0 ≤ U ≤ 1, E U² = 1/m, no atoms, and a positive density on (0,1). For fixed |y| with p(|y|) > 0
   the variable p(|y|)|ω·e| has no atoms, so |X| has none in (0,∞). The minimum in the definition of τ(t) exists because t(·) is
   continuous and t(0+) = |F| < t. (1.6) is correct as written, also when t(s) = κ_m. ∫φ^t = t holds in all cases.
5. **Lemma 1: OK, including |F| > 0.** If |t| > |F|, then τ(|t|) > 0 and the exceptional set {|X| = τ(|t|)} is null. If |t| ≤ |F|, then
   τ = 0 and {X = 0} = F has positive measure, but φX = 0 there, so the value t/|F| of φ^t on F is allowed. Hence R is constant on
   [−|F|,|F|]. (ii) and (iii) follow from ∫φ(X+s) ≤ ∫|X+s|.
6. **Lemma 2: OK.**
   - *Null sets.* For fixed t the set {e' : sω·e' = R'(t)} is σ-null because m ≥ 2. At the two poles ν·x = ±1, so they are not in the
     exceptional set, and they do not contribute to the horizontal part.
   - *(1.7).* Adding t and −t gives 2|ω·e'|1{s|ω·e'| > τ(t)}, so both expressions agree. Fubini applies because R is bounded.
   - *ρ(0+), ρ(∞).* The derivative of h_{Π²K} at e_n gives the flat top γ|F|R_0^{m−1}. This uses R' = 0 for |t| < |F| and
     R' ≠ 0 for almost every other t. The base radius is γ∫_0^{κ_m}R^{m−1}dt.
   - *(1.8).* {p'' = s} is null, since an interval with p'' = s would give several boundary points with one normal.
   - *Convention.* Lemma 1(iii) uses the normal (e,s), Lemma 2 uses (sω,1). Both are right, but easy to mix up.

### Section 2 of the claim (normal form)

7. **Reduction to 𝒮 and (b) ⇒ (a): OK.** P(K) ≥ P(ΠK) ≥ … ≥ P(Π^iK) = P(K) forces equality in the first step. The translation is 0
   because K = A^{−1}Π^iK is origin-symmetric. For a cylinder with base radius ρ and half-height h, ΠK has base radius γρ^{m−1}h and
   half-height κ_mρ^m, as stated.

### Section 3 of the claim (no flat top)

8. **Proposition 3: OK.** This is the central step.
   - *Where |F| = 0 is used.* Twice. First, c|y| = ρ(p(|y|)) needs p(|y|) > 0, so it holds for almost every y ∈ D only if |F| = 0.
     Second, sign(X − R'(t)) = φ^t for almost every t needs R'(t) ≠ 0 for almost every t.
   - *Integration.* The integrand is bounded by R(t)^{m−1}q(|y|), which is integrable. It depends on (ω_y,e') only through ω_y·e', so e'
     may be fixed; this gives the factor σ(S^{m−1}) = mκ_m.
   - *(3.2), (3.3) and c: correct.* cK has base radius c, which equals γ∫_0^{κ_m}R^{m−1}dt. The sum
     (2c/(mκ_m))∫_D q(|y|)|y|dy + 2cb' equals (c/κ_m)|M| by (1.1). For M = K one gets |ΠK| = c|K|.
   - *Hölder.* Exponents m and m/(m−1). Equality gives R_M^m = λ^mR_K^m almost everywhere, and then everywhere by continuity.
   - *Where the argument stops.* If K has a flat top, the same computation gives only
     ∫R_MR_K^{m−1}dt ≥ (c/κ_m)(|M| − (2/m)∫_F q(|y|)|y|dy). (3.1) itself is false for K = cylinder: with M = double cone the ratio
     left/right is 3/π (n = 3) and 8/9 (n = 4), both exact (`a4_exact.txt`). So the hypothesis r_0 = 0 cannot be dropped, and Section 4
     of the claim is needed.
   - *Convexity is essential.* (1.4) writes R_K as a maximum, which holds only for convex bodies. This fits N108, which found numerically
     sign-changing solutions of the scalar form of ΠK = cK in R³; they do not come from convex bodies.
9. **Corollary 4: OK, including K = B.** ΠB = κ_mB, Π²B = κ_m^nB, and B has no flat top, so Proposition 3 applies to B. Applied to K and
   to B it gives P(K) = P(B) and R_K = λR_B. Then ΠK is an ellipsoid, and so is K. P(B) < P(C) because R_C is constant and R_B is not.

### Section 4 of the claim (flat top)

10. **Steps 1 and 2, (4.1), (4.2): OK.** (4.1) is cr_0 = ρ(0+) with |F| = κ_mr_0^m. (4.2) is (1.7) minus the part with τ(t) = 0. N is
    continuous since |y| is determined by p(|y|) for almost every y ∈ D'.
11. **Step 3, (4.3): OK.** If τ(t) < su with u ≤ 1, then t ≤ t(s), and R is nonincreasing on [0,κ_m]. E[U; U ≥ U'] = ½E max(U,U'),
    since ties have probability 0.
12. **Step 4, N(s) ≥ q(s)N(s): OK.** N(s) ≥ κ_m(|y|^m − r_0^m) ≥ mκ_mr_0^{m−1}(|y| − r_0) by convexity of r^m. After (4.2), (4.3) and
    (4.1) are inserted, all constants cancel to the stated q(s). The strict inequality holds because E max(U,U') > E U and m/2 ≥ 1.
    Exact values of m E max(U,U')/(2E U): 4/π for m = 2, and 2 for m = 3.
13. **Step 5: OK, with all null sets.** {y ∈ D' : N(p(|y|)) = 0} is null by the argument with s_1. So p ≥ s_0 almost everywhere on D'.
    Letting |y| → r_0 in (4.2) gives Δ(s_0) = 0. This contradicts p < ∞ and the fact that |ω_y·e| is arbitrarily small with positive
    probability.
14. **A second proof of Proposition 5, as a check.** The proof in the claim is complete; this only confirms its result. If Π²K = cK and
    r_0 > 0, compare flat tops and half-heights: cr_0 = γ|F|R_0^{m−1} and cf(0) = κ_mR_0^m. Division gives R_0 = γr_0^{m−1}f(0). Here R_0
    is the volume of the projection of K to e^⊥. Since γ = 2κ_{m−1}, the right side is the volume of the projection of the cylinder
    {|y| ≤ r_0, |z| ≤ f(0)}, which lies in K. So the two projections coincide, and for m ≥ 2 this forces r_0 = 1. N108 uses a comparison
    of this kind in R³.

### Section 5 of the claim (iterates)

15. **5.1: OK.** 𝒥 is compact, since all its bodies lie between the double cone and C. 𝒩 and Φ are continuous there. Φ(𝒩(L)) = 𝒩(ΠL)
    follows from (S1). An ellipsoid or a cylinder in 𝒥 is B or C.
16. **(5.1)–(5.3): OK.** (5.1): R constant gives ∫|X| = 0. (5.2): Aleksandrov's theorem. (5.3): dρ has the same null sets as the law of
    p(|y|)U'/U on {p > 0}, and U'/U has a positive density on (0,∞).
17. **Lemma 6, Step 1, (5.4): OK.** I derived the constant m/E U again. A numerical test confirms it: near C the two sides of (5.4)
    agree to 1e−5 (`a7_lemma6.txt`).
18. **Lemma 6, Step 2: OK.** The limits hold because Π²C and ΠC have only one boundary point with the given normal. For ½ ≤ θ ≤ 2,
    monotonicity gives lower bounds that do not depend on θ.
19. **Lemma 6, Step 3: OK.** Λ_0 ≥ mE U > mE U² = 1. E_Qξ² < ∞ also for m = 2, since √u·log²u is bounded on (0,1]. In the Claim I checked
    both cases, with the order of choice δ, then η, then M. η < 1/8, so |log θ| ≤ η is compatible with ½ ≤ θ ≤ 2.
20. **End of Lemma 6: OK.** The four factors 1−δ come from √θ, from the Claim, and from the two factors in (5.4).
21. **Proof of Theorem 2: OK.** K^s is a body of revolution by uniqueness in Minkowski's theorem. If ΠK is a cylinder, then S_K sits on
    the poles and the equator, is rotation invariant and has centroid 0, so K is a translate of a cylinder. All limit points of (K_j)
    have the same P, and P(B) < P(C), so the orbit converges to B or to C. Convergence to C contradicts I(K_{j_0+2i}) ≥ λ^iI(K_{j_0});
    here I(K_{j_0}) > 0 by (5.3), which is why j_0 ≥ 2 is taken.

### Section 6 of the claim (question 2)

22. **(6.1): OK.** A' = sA^{−T} with s^{n−1} = |det A| gives |det A'|A'^{−T} = A.
23. **The property means K ∈ Ω: OK.** The K_k need not be symmetric or bodies of revolution. The text handles both points, by K_k^s and
    by (S3).
24. **Orbits and their direction: OK.** P is strictly decreasing along the orbit. So the backward limit points have P ≥ P(K) > P(B),
    which leaves C, and the forward limit is B by Theorem 2.
25. **Converse, uniqueness, pairwise non-isometry: OK.** The converse uses only the backward orbit, not the two limits (issue 3).
26. **Existence: OK.** Ω is a decreasing intersection of compact connected sets and contains B and C, so P(Ω) contains [P(B),P(C)]. P is
    a linear invariant, so different values give non-isometric spaces.

### Statements outside the proof

27. **Lines 20–21, "only local statements near the ball were known": ERROR in the text**, not in the proof. See Section 5.1. The
    sentence "Nothing found on solutions of Π²K = cK among bodies of revolution, or on global convergence of Π^kK" near the end of
    `NOTE.md` has to be corrected as well.
28. **Title and line 4: too strong for question 2.** See issue 3.
29. **Remark on credit, lines 49–53: correct but incomplete.** The credit to Mielke-Sulz and Dorrek is right. N108 is missing.

## 4. Computations

All runs used one core. The geometry (`revbody.py`) is computed from the surface area measure and uses none of the claim's formulas. It
covers n = 3 and n = 4. Scripts that test a formula of the claim evaluate that formula separately. Numerical results are evidence only;
the exact results are in `a4_exact.txt` and in Part 2 of `a6_flat_top.txt`.

**Π²K for test bodies** (base radius 1). The last two columns give the maximum divided by the minimum of h_{Π²K}/h_K over 3000
directions. The value 1 means Π²K = cK.

| Body | P, n = 3 | P, n = 4 | max/min, n = 3 | max/min, n = 4 |
|---|---|---|---|---|
| ellipsoid, height 0.37 | 7.40220 | 12.64198 | 1.00001 | 1.00001 |
| cylinder | 8.00000 | 14.80441 | 1.00000 | 1.00000 |
| double cone | 8.99984 (exact 9) | 16.04187 (exact 512π²/315 = 16.04202) | 1.497 | 1.826 |
| truncated double cone, r_0 = 0.5 | 8.26521 | 14.97868 | 1.131 | 1.207 |
| r_0 = 0.5 with belt 0.3 | 7.83537 | 13.71730 | 1.081 | 1.116 |
| small flat top, r_0 = 0.05, belt 0.2 | 7.54926 | 13.08938 | 1.056 | 1.101 |

**Tests of the claim's formulas and inequalities**

| Item | Result | File |
|---|---|---|
| (1.4), Lemma 1(iii) against direct geometry | agree to 2e−13 | `a1_formulas` |
| (1.7) against direct geometry | largest relative difference 1.7e−4 with 3000 normals, 2e−5 with 12000 normals: discretization error | `a1_formulas`, `a1b_convergence` |
| Direct Π²K of four bodies against Weil's determinant formula | agree to 2e−5 (n = 3) and within one Monte Carlo standard error, about 4e−4 (n = 4) | `a1_formulas` |
| (1.1), (1.4), (1.7), ρ(0+) for four bodies in R⁴ | agree exactly (sympy) | `a4_exact` |
| (3.1), three ellipsoids K, 250 random M each, n = 3, 4 | smallest left/right 1.00002, as claimed | `a2_inequalities` |
| (3.1), K = cylinder | smallest left/right 0.904 (n = 3), 0.856 (n = 4): fails, as it must | `a2_inequalities` |
| (4.3), 200 random bodies with a flat top per dimension, from the claim's formulas | smallest left/right 2.01 (n = 3), 2.97 (n = 4) | `a2_inequalities` |
| m E max(U,U')/(2E U) and Λ_0 for m = 2,…,12 | all > 1; for m = 2: 1.273 and 1.828 | `a2_inequalities` |
| Claim in Lemma 6 with explicit constants, m = 2, 3 | holds on a grid of 1501 points | `a2_inequalities` |
| (5.4), 134 random cases | smallest left/right 1.32 | `a7_lemma6` |
| (5.4) near C, with the test function χ of the Claim and M = 6 | left/right → 1. Growth of I per Φ²: measured 1.7937 (n = 3) and 2.6009 (n = 4); theory Λ_0(1 − E_Qξ²/M²) gives 1.7937 and 2.6008 | `a7_lemma6` |
| Flat top divided by half-height, 12 cases, among them r_0 = 0.95 and 0.99 | changes under Π² by the factor γr_0^{m−1}f(0)/R_0 of item 14; the factor is 1 only for the cylinder | `a6_flat_top` |

**Orbits** (`a3_orbits`). P is nonincreasing in all six runs. "Distance" is the largest difference of the support functions after
normalization.

- Cylinder with a chamfer of size 0.001: P falls from 7.999996 to 7.4137 in 32 steps for n = 3 (distance to the ball 0.040), and from
  14.80438 to 12.6419 in 24 steps for n = 4 (distance 0.004).
- Cylinder with a cone of height 0.001 on it: it leaves the cylinder more slowly. After 24 steps the distance to the ball is 0.306
  (n = 3, still moving) and 0.034 (n = 4).
- Final values of P are up to 5e−4 below P(B). This comes from inscribed polygons; it does not contradict Petty's inequality.

**Search for a counterexample to Theorem 1.** The residual is the largest deviation of log(h_{Π²K}/h_K) from its mean; it is 0 for a
solution.

- `a5_search`: 300 least-squares runs, many of them started with a flat top. The inscribed ball has residual 1.4e−3 (n = 3) and 1.7e−3
  (n = 4), the cylinder 0. Runs that ended away from both had residuals of at least 9e−3.
- `a5b_refine`: from a separate set of 60 runs per dimension I took the five such end points with the smallest residual and refined the
  grid. The residual of the ball fell to 1.3e−4. Eight of the ten residuals stayed between 9e−3 and 2.1e−2, and the other two runs moved
  to the ball.
- No third solution was found. This is weak evidence, since not all runs had converged.

**Author's script.** Rerun of `check_revolution.py` (9 s): the output is identical to `check_revolution.out`. It tests (1.5), (1.7),
(3.1) for K = B, and three orbits, for n = 3, 4, 5. It does not test Proposition 5 or Lemma 6; `a2`, `a6` and `a7` do.

## 5. Literature check

Searches until 22 December 2026: web (English and Russian), arXiv, GitHub code search, and the sources of the sheet and of `NOTE.md`.
Apart from N108 I found no result on Π²K = cK for bodies of revolution, no global convergence theorem for Π^kK, and nothing on the
k-fold question outside polytopes. This is the result of a search, not a proof of novelty.

### 5.1 N108: overlapping prior work that has to be cited

"Fixed points of the projection body operator in R³: finitely many atoms, bodies of revolution and a scalar equation", problem N108 of the
public repository `paatai/nazarov-problems`. AI-generated ("done with Grok Bot and Cursor agents"), checked by its own AI audits and
blind reconstructions, not refereed. The
[first write-up](https://github.com/paatai/nazarov-problems/blob/feaf5aa7e7c81c68509f67aed141be4ae1280bb2/targets/projection-body-fixed-points/constructor_A.md)
is from 9 December 2026, version 4 of the paper from 10 December 2026. The links below go to the lines of that version. I read these
statements, the proofs of Theorems B and C and the short proof of Theorem G2. I did not audit the paper.

Its equation (FP), "ΠK = TK for some T ∈ GL(d)", is question 1 of P069. Its (P2) is Π²K = cK. It does not treat question 2.

| N108 | Relation to the claim |
|---|---|
| [Theorem C](https://github.com/paatai/nazarov-problems/blob/16c1e99a676b172d0ed10709de9e114955f986d7/paper/projection-body-fixed-points/main.tex#L137), R³: a body of revolution with Π²K = cK is strictly convex or diag(α,α,β)(B² × [−1,1]) | This is Proposition 5 for n = 3. |
| [Theorem F](https://github.com/paatai/nazarov-problems/blob/16c1e99a676b172d0ed10709de9e114955f986d7/paper/projection-body-fixed-points/main.tex#L169), R³: a zonoid of revolution with ΠZ = TZ and absolutely continuous generating measure is an ellipsoid if its density is a polynomial, or has a monotone running mean, or if the body is close to the ball in a stated sense | Special cases of Corollary 4(i). |
| [Lemma S](https://github.com/paatai/nazarov-problems/blob/16c1e99a676b172d0ed10709de9e114955f986d7/paper/projection-body-fixed-points/main.tex#L1321), **open** there: a strictly convex zonoid of revolution Z ⊂ R³ with ΠZ = diag(a,a,b)Z is an ellipsoid | Follows from Corollary 4(i), which holds for all n ≥ 3 and for Π²Z = cZ, without a density assumption. |
| [Proposition D](https://github.com/paatai/nazarov-problems/blob/16c1e99a676b172d0ed10709de9e114955f986d7/paper/projection-body-fixed-points/main.tex#L143), R³: the cylinder is unstable to first order | Lemma 6 is a nonlinear version, for all n ≥ 3. |
| ["Dynamics"](https://github.com/paatai/nazarov-problems/blob/16c1e99a676b172d0ed10709de9e114955f986d7/paper/projection-body-fixed-points/main.tex#L1229), R³: if Lemma S holds for Π²Z = cZ, every orbit converges to the ball or to the cylinder | First half of the proof of Theorem 2, conditional there. |
| [Proposition](https://github.com/paatai/nazarov-problems/blob/16c1e99a676b172d0ed10709de9e114955f986d7/paper/projection-body-fixed-points/main.tex#L286), all dimensions: ΠK = TK implies Π²K = cK with c = \|ΠK\|/\|K\| | Theorem 1, (b) ⇒ (a) for i = 1. |
| [Conjecture](https://github.com/paatai/nazarov-problems/blob/16c1e99a676b172d0ed10709de9e114955f986d7/paper/projection-body-fixed-points/main.tex#L110): the solutions are exactly the linear images of products of segments, centrally symmetric planar bodies and balls | The claim confirms it for bodies of revolution. |
| [Theorem A](https://github.com/paatai/nazarov-problems/blob/16c1e99a676b172d0ed10709de9e114955f986d7/paper/projection-body-fixed-points/main.tex#L117), R³, no symmetry assumed: if ΠK = TK and the generating measure has finitely many atoms, then K is strictly convex or a linear image of a prism C × [−1,1] | Not in the claim. It is progress on question 1 and belongs on the P069 sheet. |
| [Theorem G2](https://github.com/paatai/nazarov-problems/blob/0de484ee5151c1fb75d5f3b1171f60587505924a/targets/projection-body-fixed-points/constructor_G.md) (later note, recorded there as unaudited), all dimensions ≥ 3: if L ⊂ K, Π²K = cK and Π²L = cL with the same c, then L = K | Not in the claim. By item 14 the inscribed cylinder {\|y\| ≤ r_0, \|z\| ≤ f(0)} solves the equation with the same c as K, so G2 also gives Proposition 5, for all n ≥ 3. |

N108's first write-up says that a solution "is not a critical point of P in any obvious sense". Proposition 3 supplies this step for
bodies without a flat top. If the claim is accepted, the N108 sheet and paper need an update, because Lemma S is then proved.

### 5.2 Petty's inequality

| Source | What it proves | Classifies the solutions of Π²K = cK? |
|---|---|---|
| F. Mielke-Sulz, arXiv:2609.13517 (September 2026; read completely; ChatGPT used as a supporting tool) | Petty's inequality with equality cases for bodies of revolution, n ≥ 3 | No. The equation occurs only in the introduction. |
| F. Dorrek, [web page](https://felixdorrek.com/writing/petty-conjecture) (August 2026; read) | The same inequality, found with AI. The page says "formally verified in Lean" and leaves publication to Mielke-Sulz | No |
| Shibing Chen, Y. Feng, Y. Li, D. Xi, L. Xu, [preprint](https://doi.org/10.5281/zenodo.21828434) (August 2026; GPT-5.6 used for editing, auxiliary calculations and checks) | Petty's inequality with equality cases for n = 3 | No |
| OpenAI, [preprint](https://github.com/openai/math/blob/main/preprints/Pettys-projection-volume-conjecture-in-dimensions-at-least-four-September-24-2026/paper.pdf) (24 September 2026; AI-generated) | Petty's inequality with equality cases for n ≥ 4 | No. The index of that collection of 756 manuscripts lists no paper on this equation. |

None of these implies Theorem 1. A solution of Π²K = cK is an equality case of Schneider's inequality and need not minimize P; the
cylinder does not. Proposition 3 for K = B is Petty's inequality for bodies of revolution, and the claim credits it correctly.

### 5.3 The equation Π²K = cK and the iterates

| Source | What it proves or says |
|---|---|
| Bourgain–Lindenstrauss, Remarks (iv), (v) (IHES text, read) | The questions. Quotes Weil: a symmetric polytope satisfies Z(Z(K)) = ρK exactly if it is the ball of an ℓ_∞-sum of planar spaces (and one line if n is odd), and this is equivalent to the k-fold property. In the plane every symmetric body is a solution. |
| W. Weil, Arch. Math. 22 (1971) | The polytope theorem. **Not opened**; known to me from Bourgain–Lindenstrauss, Saroglou–Zvavitch and Milman et al. |
| R. Schneider, Math. Nachr. 79 (1977) | The analogous theorem for the projection operator of degree 1: only balls. This is another operator. **Not opened**; quoted in arXiv:2104.11552 and arXiv:2302.11973. |
| R. Schneider, *Convex Bodies*, 2nd ed., pp. 570–571 | (S4). **Not opened**; the claim proves (S4) itself. |
| C. Saroglou, A. Zvavitch, arXiv:1511.03381, Theorem 1.1 | Π^mK → ball if the curvature function of a linear image of K is close to 1. The authors find convergence "more plausible" for all K with absolutely continuous surface area measure. They use Schneider's inequality along the orbit, as Theorem 2 does. |
| M. Ivaki, arXiv:1610.03796 and arXiv:1610.07331 | Local uniqueness near the ball in C². The second paper is for the operators of degree 1 < i < n−1. |
| O. Ortega-Moreno, F. Schuster, arXiv:2104.11552; O. Ortega-Moreno, arXiv:2112.03729 | Local results near the ball for Minkowski valuations. The second paper says "there is not much known about the smooth solutions". |
| L. Brauner, O. Ortega-Moreno, arXiv:2302.11973 | The sentence quoted in lines 21–22 is quoted correctly. |
| E. Milman, S. Shabelman, A. Yehudayoff, arXiv:2408.08171, Section 9.2 | Solves the analogue for intersection bodies. Calls the classification for Π² "very interesting" and outside its method. |
| C. Saroglou, arXiv:1409.4347 | Π²K ⊂ 8\|K\|K for zonoids in R³, with equality exactly for cylinders over symmetric planar bodies; a non-sharp Petty bound for bodies of revolution. No classification. |
| AIM list, [Problem 1.44](http://aimpl.org/fourierconvex/1/) (W. Weil) | "If K is an arbitrary convex body and ΠΠK is homothetic to K, what can we conclude about K?" |
| R. Gardner, update 3.0 of *Geometric Tomography* (14 September 2026), Problem 4.4 | Lists only the local results above, Schneider's theorem for degree 1 and Saroglou's inclusions. |
| UnsolvedMath, [record AIM-CONVEX_GEOMETRY-0043](https://www.unsolvedmath.com/problems/AIM-CONVEX_GEOMETRY-0043) (one GPT-5.6 attempt, labelled as unreviewed) | The planar case and the product formula. Nothing on bodies of revolution or iterates. |

### 5.4 Similar titles, different operators

- *Polar* projection bodies: Sihan Chen, Hexagon 2611.00401 (primarily AI-generated); Yiqian Zhang, arXiv:2611.17926 (GPT-6 assisted).
- Γ_pΠ_p^*K = cK: Y. Lin, S. Xing, arXiv:2605.25666. The sheet calls this "L_p versions"; it is not the operator Π.
- Centroid bodies: Sihan Chen, Zenodo 23903158. Floating bodies of revolution: A. Stancu, arXiv:2612.31613. I read only the abstracts.
- Intersection bodies: Fish–Nazarov–Ryabogin–Zvavitch, arXiv:1003.4056; Alfonseca–Kim, arXiv:1304.3359.

## 6. Verdict

- **Theorem 1: VALID WITH MINOR FIXES** (F1, F2).
- **Theorem 2: VALID WITH MINOR FIXES** (F1).
- **Theorem 3: VALID WITH MINOR FIXES** (F3, F4).

No step of a proof has to be changed.

Required:

- **F1.** Cite N108 as in Section 5.1. Correct lines 20–21 and the sentence "Nothing found …" in `NOTE.md`. State what is new: the
  strictly convex case, n ≥ 4, the unconditional convergence, and Theorem 3.
- **F2.** Add to Theorem 1 that Π²K = cK + v has the same solutions with arbitrary centre. Weil's problem in the AIM list says
  "homothetic".
- **F3.** Title and line 4: "both questions answered" and "complete answer" are too strong for question 2. Say that the spaces of type
  (iii) are described only through the iteration.
- **F4.** After Theorem 3, and not only in Section 7, say that no space of type (iii) is known explicitly. Say also that the equivalence
  with a complete backward orbit is just injectivity of Π, and that the content is the two limits and the existence.

Optional:

- **F5.** After Proposition 3, say that (3.1) is false for the cylinder, so r_0 = 0 cannot be dropped.
- **F6.** Point out the two normal conventions, (e,s) in Lemma 1(iii) and (sω,1) in Lemma 2. Rename p'', which is a slope and not a second
  derivative.
- **F7.** Section 4 can be replaced by the comparison in item 14.

**Suggested status of P069: partial progress, label OPEN.**

## 7. Suggested sheet text

(AI-generated result, checked by an AI referee, not peer reviewed.) Let n ≥ 3 and let X be a space whose unit ball is a linear image of a
body of revolution in R^n; then X is isometric to the space with unit ball Z(B_X) if and only if X = ℓ_2^n or X = ℓ_2^{n−1} ⊕_∞ R. More
generally, the bodies of revolution K with Π^iK = AK for some i ≥ 1 and some A ∈ GL(n) are exactly the ellipsoids of revolution and the
right circular cylinders with centre 0, and Π^kK tends to the Euclidean ball in the Banach–Mazur distance for every body of revolution K
that is not a right circular cylinder. For the second question, B_X in this class is a k-fold projection body for every k if and only if X
is one of these two spaces or X = X_0 for a two-sided sequence (X_j), j ∈ Z, of spaces of this class in which X_{j+1} is the space with
unit ball Z(B_{X_j}), X_j → ℓ_2^{n−1} ⊕_∞ R as j → −∞ and X_j → ℓ_2^n as j → +∞. There are uncountably many such X, so the two properties in
the questions, which are equivalent for polytopes by Weil's theorem, are not equivalent for general convex bodies; these X are described
only through the iteration, and we know no explicit example. For K = ball the key inequality is Petty's inequality for bodies of
revolution, due to F. Mielke-Sulz (arXiv:2609.13517) and, independently and with AI, to F. Dorrek. For n = 3, problem N108 of
`paatai/nazarov-problems` (AI-generated, 9–10 December 2026) had already shown that a solution of Π²K = cK in this class is a cylinder or
strictly convex, that the cylinder is unstable to first order, and that the convergence follows from the classification; it left the
strictly convex case open. Both questions stay open without rotational symmetry, in particular the classification of all convex bodies
with Π²K = cK (W. Weil's Problem 1.44 in the AIM list); the only solutions known to us are linear images of products of segments,
centrally symmetric planar bodies and Euclidean balls.

*Note for the coordinator.* The sentence on Weil's equivalence may already be on the sheet from the first part. Theorem A of N108
(question 1 in R³, finitely many atoms, no symmetry) should be added under "Previous results".

## 8. What was not checked

- The sources marked "not opened" in Section 5.3.
- N108, apart from the statements and proofs named in Section 5.1.
- The sentence in lines 6–7 that Theorem 3 contains Theorem 1 of the first part; `CONSTRUCTOR.md` was outside my task. N108 also contains
  the product formula and the first-order instability of the cylinder, so it probably matters for the credit in the first part too.
- Numerics for bodies cover only n = 3 and n = 4 (the author's script also n = 5). For n ≥ 6 the check is by hand.

## 9. Final paper

Added on 22 December 2026, 14:20 UTC. AI-generated report by the same AI referee. The paper is AI-generated too.

Audited: `papers/p069-iterated-projection-bodies.tex` (699 lines, md5 `abf1987898ccfe8444eec260a1a291b9`), the PDF (16 pages, md5
`547945fb1d5dee4737fa6a605a7257a5`), both of 13:39 UTC, and `SHEET-PAPER.md` (md5 `eed48796f173b2f0fb72e51d095d0f49`). Theorem, lemma and
equation numbers in this section are those of the PDF, line numbers those of the tex file. For this section I also read `BLIND.md`,
`BLIND-2-revolution.md`, `AUDIT.md` and the statements in `CONSTRUCTOR.md`.

### 9.0 Verdict

**VALID WITH MINOR FIXES. I found no mathematical error.** I read every proof twice, line by line, and recomputed every formula by hand. The new
proof that no orbit converges to the cylinder (Proposition 14 with Lemma 15) is correct for every n ≥ 3. Theorem 1 follows from Theorem 3. All fixes
concern the text: six are needed (P1–P6), six are optional (O1–O6). The problem stays OPEN; the paper is partial progress.

The three most serious points, none of them in a proof:

1. *Provenance is not exact about the new proof (P3).* It says that only for n ≥ 4 inequality and proof are new. For n = 3 the *inequality* is that
   of `BLIND.md`, but the *proof* printed in the paper is new for n = 3 too. `BLIND.md` proves it with the nearest-point map of a disc and an
   integral over the circle, not with Lemma 15.
2. *The novelty sentence is too wide for n = 3 (P1).* Theorem F of N108 has special cases of the strictly convex case. The paper says so one
   paragraph earlier, but not in the sentence "New here".
3. *"No mathematical error was found" (P5) is not exact for the first part.* `AUDIT.md`, items 27 and 29, found a false remark (n = 1) and a wrong
   fourth decimal. Both were outside the proofs.

### 9.1 Step-by-step check

1. **Section 1, n = 2.** OK. For K = −K ⊂ R², ΠK is K turned by π/2 and doubled.
2. **(1.2) and the equivalence for polytopes.** OK. First arrow: Lemma 5 with i = 1. Second arrow: Π^{2k}(λB_X) = λ^{(n−1)^{2k}}·const·B_X. The third
   property (Π(B_X) is a linear image of B_X) follows from (W2) by (7.1) and n = 2.
3. **Lemma 4.** OK, all determinant factors recomputed. (b) also gives continuity for bodies that do not contain 0, because Π is translation invariant.
4. **Lemma 5.** OK, for every n ≥ 2 and every i ≥ 1. The constant c = |ΠK|/|K| and v = 0 are justified.
5. **Reduction to profiles (Section 3.1).** OK. The ellipsoids in 𝒮 are exactly the bodies Δ_{s,t}B, the cylinders in 𝒮 exactly the bodies Δ_{s,t}C. For m = 2 the group SO(2) has no
   invariant quadratic form on R² other than multiples of |y|², so the statement on ellipsoids holds for n = 3 too. The profile is continuous at the end point a.
6. **(3.1), (3.2), Lemma 6.** OK. For m = 2 the density of U is unbounded, but integrable; (3.1) holds.
7. **Lemma 7.** OK. (a) is duality for the concave function R_K on the open interval |t| < κ_m; the minimum is attained. (c) needs |F| = 0, and says so.
   (d) H'(0±) = ±|F|.
8. **Lemma 8.** OK. (a) needs m ≥ 2 (great subspheres have σ-measure 0). (b) The face with the normal (0,1) has the radius γ|F|(γw_K)^{m−1}.
9. **Proposition 9.** OK. "No flat top" is used twice: p_K > 0 almost everywhere in Step 1, and differentiability of H in Lemma 7(c). Fubini, all constants,
   Hölder and its equality case are right. Remark 11 (32 < 32π/3) is right.
10. **Corollary 10.** OK. There is no circle: Proposition 9 is used first with K = B, then with M = B, then with K = B again.
11. **Proposition 12.** OK. It is the second proof from Section 3, item 14 of this report, with every step written out. m ≥ 2 is used for the point (y,0), y ⊥ e.
12. **Theorem 2(a), (c).** OK, including the last sentence of (a) (translations). The fixed bodies of revolution are exactly ellipsoids and cylinders; this is
    the uniqueness on which the limit argument rests.
13. **Lemma 13.** OK. The integrand in (5.1) is 1-homogeneous in ν, so (2.1) applies and gives q(Δ_{s,t}K) = q(K). q vanishes exactly on the cylinders. The bound q ≤ 1 can be replaced by q ≤ δ < 1 (O1).
14. **Lemma 15.** OK, see 9.2.
15. **Proposition 14.** OK, see 9.2.
16. **Theorem 2(b).** OK. K^s ∈ 𝒮 by uniqueness in Minkowski's theorem. K^s is not a cylinder: S_K ≤ 2S_{K^s}, the part of S_K on {ν_n = 0} is rotation
    invariant, hence even, and the two poles have equal mass. All limit points of the normalized orbit satisfy P(Φ(K_*)) = P(K_*), so they are B or C; P(B) ≠ P(C)
    leaves one of them; q(K_j) → 0 contradicts ψ(x) > x near 0.
17. **Topology of the convergence.** OK. K_j → B in the Hausdorff metric gives (1−ε)B ⊂ K_j ⊂ (1+ε)B, and K_j is a linear image of Π^jK. d(Π^kK, B) is defined for
    k ≥ 1, because Π^kK is origin-symmetric, also when K is not. The theorem does not say that Π^kK itself converges after scaling; without linear maps this would be false
    in general (Π²Δ_{s,t}B is a multiple of Δ_{s,t}B).
18. **Lemma 16, Theorem 3.** OK. Ω is an intersection of a decreasing sequence of compact connected sets, hence connected; Φ(Ω) = Ω uses injectivity. Both limits,
    their direction, uniqueness and existence are right.
19. **Theorem 1 from Theorem 3.** OK. If Π^i(B_X) were a linear image of B_X, then P(B_{X_i}) = P(B_X), but P is strictly decreasing along the orbit. Different values
    of P give non-isometric spaces, and all values of an interval occur; so there are uncountably many. This holds for every n ≥ 3 and needs no product construction.
20. **Section 7.** OK. (7.1) also holds for n_1 = 1 or n_2 = 1 with ΠL = [−1,1] and P(L) = 2. The last statement of Proposition 18 is right: a linear image of a body
    of revolution other than a cylinder would have an orbit that tends to ℓ_2^n, but W_i → ℓ_2^{n_1} ⊕_∞ Y.
21. **(4.5).** OK: for n = 3 it gives 3π²/4 = 7.402… and 8.
22. **PDF.** 16 pages, no undefined reference, no visible layout error.

### 9.2 The new proof for all n ≥ 3

*By hand.* I recomputed each step.

- (5.6): every index lies in m−1 pairs, and (1−x²)(1−y²) = (1−xy)² − (x−y)².
- (5.7): the right side is affine in x_m, the left side is convex in x_m (a product of nonnegative nonincreasing affine functions), so x_m ∈ {0,1} suffices. x_m = 0 is
  the case m−1; for x_m = 1 the right side is ∏_{j<m}(1−x_j), and the left side is this number times a number ≤ 1.
- Step 2 of Lemma 15: G'(T) = E_m(u/T) is right, H(u) = G(u) = 0.
- μ is a probability measure, and the mass b/w at 0 is counted correctly in (5.8) and (5.12). p < ∞ almost everywhere on (0,1).
- (5.9) is the right derivative; (5.10) follows, because r ↦ sr + f_L(r) has its maximum only at ρ_L(s).
- α_L ≤ 2mκ_m²a^{m−1} uses only r^{m−1} ≤ a^{m−1}. τ = mκ_mδ/a = δ/(wEU), and mδ² = EU turns 1/(τsp) into u/s.
- Step 4: the m-th power is the integral over the product measure; Lemma 15 is applied for fixed (u_1,…,u_m).

Nothing depends on n beyond m ≥ 2. mδ = (mEU)^{1/2} > 1 for every m ≥ 2; for large n it grows like (2n/π)^{1/4}.

*Limit cases of the profile.* b = 0 (then μ has no mass at 0), p unbounded at r = 1, a flat top (p = 0 on (0,r_0)), and p/w > mδ on a set of positive measure (then u < 1) are all
covered by the proof.

*The inequality is sharp for every n.* If p is constant and p ≤ mδw_K ("a flat cone on a cylinder"), then q(ΠK) = ψ(q(K)) exactly. Proof: μ has the masses b/w = 1−q(K) at 0
and q(K) at u = mδw/p ≥ 1. So ρ_L(s) = γb for s < 1/p, p_L = 0 on (0,γb) and p_L > 1/p ≥ τ on (γb,a), and Step 3 gives q(L) = δ(1−(γb/a)^m) with γb/a = b/w. So
the factor mδ for small q cannot be improved in this inequality.

### 9.3 Computations (own code, one core)

`audit-2/a8_repelling.py` (output `.txt`) computes ΠK from the definition, by tangent lines whose support numbers come from the exact law of ⟨ω,e⟩, and q from (5.1). It uses none of
(5.8)–(5.12). `audit-2/a9_key_inequality.py` (output `.txt`) tests Section 4.

| test | dimensions | result |
|---|---|---|
| Lemma 15 and (5.6), random and extreme vectors u | m = 2, 3, 4, 5, 6, 8, 11, 16, 25, 50, 100, 300, 1000; up to 1200 vectors each | right side / left side ≥ 1 in every case; equality for m = 2, u_1 = u_2 (difference −1.3e−15, rounding) |
| Proposition 14, random profiles including double cones, flat tops, thin rims, very flat and very steep parts | n = 3, 4, 5, 6, 8, 10, 15, 20, 30, 50, 100, 300, 1000; 1500 bodies (n = 3) to 120 bodies (n = 1000) | smallest q(ΠK)/ψ(q(K)) = 1.0000000; largest q = δ |
| Proposition 14 by direct geometry (`revbody.py`, 32000 normals) | n = 3, 4 | smallest ratio 0.999995 and 0.999997 (discretization, at the equality cases) |
| the family with equality | n = 3, 4, 5, 10, 30, 100, 1000 | ratio − 1 at most 1.1e−11 for p/w ≤ mδ, larger than 0 beyond (n = 3: 0.029 at 1.05mδ, 0.20 at 1.5mδ) |
| orbits that start near the cylinder, q_0 ≈ 1e−4 | n = 3, 4, 5, 6, 10, 20, 50 | q grows in each step by at least the factor mδ, up to grid error, as long as it is small, and tends to q(ball) |
| Lemma 7(a) against boundary points of ΠM | n = 3, 4, 6, 10, 20, 50 | relative difference at most 8.2e−5 |
| (4.1) with K = B, 250 random M | n = 3, 4, 5, 8, 13, 20, 30, 50, 100 | smallest left side / right side 1.0000002; for M = polygon approximation of B it is 1 + 1e−6 or less |
| (4.1) with K = C, M = double cone | n = 3, 4, 6, 10 | 0.95493 = 3/π, 0.88889, 0.82286, 0.77355: (4.1) fails, as Remark 11 says |
| Lemma 8(b) and (4.6), random K with a flat top | n = 3, 4, 6, 10 | face radius / half-height agrees with γr_0^m/a; a > γr_0^{m−1}f(0) in every case |

Values: mδ = 1.128 (n = 3), 1.225 (4), 1.303 (5), 1.569 (10), 2.821 (100), 5.022 (1000).

### 9.4 Quotations and credits

- **Bourgain–Lindenstrauss.** The quotation agrees with the text layer of the preprint; the k-fold display is not readable there, and I compared it with the problem sheet. (W1)–(W3), (1.9), Theorem 1
  and Minkowski's theorem are at the cited places. The preprint calls (i)–(v) "examples", not remarks (O4).
- **Weil.** The paper says that it knows his work only through others. This is honest. The question from the AIM list is quoted correctly.
- **Schneider.** Quoted through Saroglou–Zvavitch, §1, where inequality and equality case are stated. OK.
- **Saroglou–Zvavitch.** Theorem 1.1 and the sentence "It seems more plausible, however, …" are quoted correctly.
- **Ivaki.** His theorem is about a C²(S^{n−1})-neighbourhood of the ball. "Near the ball" should say in which sense (P6).
- **Saroglou 2015, Theorem A; Milman–Shabelman–Yehudayoff, §9.2.** OK.
- **Mielke-Sulz, Dorrek.** The credit for Petty's inequality is right; the proof of Mielke-Sulz does end with Hölder's inequality. Dorrek's page announces the result.
- **N108.** Theorems A, C, F, Proposition D, §§1.3, 3.2, 6.9 are summarized correctly.
- **Bibliography.** Volume, year and pages of BL88, MSY25, OS21, Or23, Sa15 and the DOI of BO24 agree with Crossref; Iv18, SZ17, Sc87, We71 agree with the bibliography of Mielke-Sulz. The DOI of CFLXX26 in the paper (…435) is the one in Gardner's update, version 3.0; the link in Section 5.2 of this report has …434.
- **"As far as we know".** After my search of this morning (Section 5) and two more web searches at 14:15 UTC I know of no earlier source for Theorem 1, Theorem 3, Theorem 2(b), or Theorem 2(a) for n ≥ 4.

### 9.5 Provenance

- "Each part passed two checks": right (`AUDIT.md`, `AUDIT-2.md` Sections 0–8, `BLIND.md`, `BLIND-2-revolution.md`).
- The statements of the two blind reconstructions are described correctly. Theorem 2(c), the last sentence of Theorem 2(a), and uniqueness and monotonicity in Theorem 3 were not part of them.
- The differences from the audited texts are described correctly, with the exception in 9.0, point 1.
- This section is the first check of Proposition 14 for n ≥ 4, of the printed proof for n = 3, and of Lemma 15.

### 9.6 Fixes with exact wording

**P1. Section 1.3, line 133.** Old:

```latex
and Theorem~\ref{thm:rev}(a) for all $n\ge4$ and, for $n=3$, in the strictly convex case.
```

New:

```latex
and Theorem~\ref{thm:rev}(a) for all $n\ge4$ and, for $n=3$, in the strictly convex case, apart from the special cases in \cite[Theorem~F]{N108}.
```

**P2. Provenance, line 653.** The first part had a two-sided orbit of spaces, not uncountably many spaces. Old:

```latex
The first part contained Theorem~\ref{thm:main}, with another proof, and the results of Section~\ref{sec:general};
```

New:

```latex
The first part contained a version of Theorem~\ref{thm:main} (described below), with another proof, and the results of Section~\ref{sec:general};
```

**P3. Provenance, line 659.** Old:

```latex
For $n=3$ the inequality of Proposition~\ref{prop:repel} is the explicit inequality of the blind reconstruction of the first part. For $n\ge4$ the inequality and its proof, with Lemma~\ref{lem:elementary}, were found while this paper was written, and they were not part of the checks described above. Propositions~\ref{prop:min} and~\ref{prop:repel} and Lemma~\ref{lem:elementary} were also tested numerically in low dimensions; the proofs do not depend on this.
```

New:

```latex
For $n=3$ the inequality of Proposition~\ref{prop:repel} is the explicit inequality of the blind reconstruction of the first part, which proves it in another way. The inequality for $n\ge4$ and, for all $n\ge3$, the proof given here, with Lemma~\ref{lem:elementary}, were found while this paper was written, and they were not part of the checks described above. After that the AI agent that had audited the second part checked a first version of the complete paper, including this proof. It found no mathematical error, and the corrections of the text that it asked for are included. Propositions~\ref{prop:min} and~\ref{prop:repel} and Lemma~\ref{lem:elementary} were also tested numerically, the last two in several dimensions up to $1000$; the proofs do not depend on this.
```

**P4. `SHEET-PAPER.md`.** Two changes. (a) Old:

```latex
for \(n\ge4\) it was found while the paper was written, and it has not yet been checked by another agent.
```

New:

```latex
for \(n\ge4\) it was found while the paper was written. The AI agent that had audited the second part then checked the complete paper, including this proof, and found no mathematical error.
```

(b) Theorem 2(c) and some additions to Theorems 2(a) and 3 were not in the statements of the blind reconstructions. Old: `Theorems 1 to 3 passed hostile audits and blind reconstructions by other AI agents.`
New: `The main statements of Theorems 1 to 3 passed hostile audits and blind reconstructions by other AI agents.`

**P5. Provenance, line 655.** Old:

```latex
No mathematical error was found, and the result was in both cases ``valid with minor fixes''. The fixes concern the wording, the scope and the credits, and they are included here.
```

New:

```latex
No error was found in the proofs, and the result was in both cases ``valid with minor fixes''. The fixes concern the wording, the scope, the credits, one false remark on the case $n=1$ and one numerical value. They are included here, or the passage is omitted.
```

**P6. Section 1.3, line 125.** Old:

```latex
Near the ball only ellipsoids occur (Saroglou and Zvavitch \cite{SZ17}, Ivaki \cite{Iv18}).
```

New:

```latex
Near the ball only ellipsoids occur, where ``near'' means that a linear image of $K$ has a surface area measure with a density close to $1$ (Saroglou and Zvavitch \cite[Theorem~1.1]{SZ17}) or a support function close to $1$ in $C^2(S^{n-1})$ (Ivaki \cite{Iv18}).
```

Optional:

**O1. Lemma 13, line 443 and line 450.** Old: `$0\le q\le1$, and` New: `$0\le q\le\delta<1$, and`. In the proof, old:
`Clearly $0\le q(K)\le\int|\nu'|/\alpha_K\,dS_K=1$.` New: `Clearly $0\le q(K)\le\int\delta|\nu_n|/\beta_K\,dS_K=\delta$, and $\delta<1$ because $\delta^2=\EE U/m$.`

**O2. After the proof of Proposition 14, line 544.** New remark (it shifts the numbers of all later statements by one):

```latex
\begin{remark}
Proposition~\ref{prop:repel} is sharp for every $n\ge3$. Let the slope of $K\in\cS_1$ be a constant $p>0$ with $p\le m\delta w_K$. Then $\mu$ has the mass $1-q(K)=b/w_K$ at $0$ and the mass $q(K)$ at a point $u\ge1$. So $\rho_L(s)=\gamma b$ for $s<1/p$, the slope of $L=\Pi K$ is $0$ on $(0,\gamma b)$ and larger than $1/p\ge\tau$ on $(\gamma b,a)$, and we get $q(\Pi K)=\delta\bigl(1-(\gamma b/a)^m\bigr)=\psi(q(K))$.
\end{remark}
```

**O3. Step 2 of the proof of Proposition 14, line 512.** Old: `So $h_L$ is differentiable at $(s\theta,1)$.` New:
`Since $h_L(\eta,1)$ depends only on $|\eta|$ and $h_L$ is $1$-homogeneous, $h_L$ is differentiable at $(s\theta,1)$.`

**O4. Section 1.1, line 66.** Old: `(we quote the preprint IHES/M/88/04, \S1, Remark~(v))` New: `(we quote the preprint IHES/M/88/4, \S1, example~(v))`. The title page has
"IHES/M/88/4", and the preprint itself says "example (iv) above". The same number is in the bibliography, line 665.

**O5. After Corollary 10, line 393.** Old: `Part (a) is Petty's inequality for origin-symmetric bodies of revolution, which is due to Mielke-Sulz \cite{MS26} and Dorrek \cite{Do26}.` New:
`Part (a) is Petty's inequality for origin-symmetric bodies of revolution. It holds for every body of revolution $K$, because $P(K)\ge P(\Pi K)\ge P(B)$ by Lemma~\ref{lem:schneider}. The inequality is due to Mielke-Sulz \cite{MS26} and Dorrek \cite{Do26}.`

**O6. Section 1.4, line 142.** The use of P along the orbits is known. Old: `Since $P$ decreases along the orbit $\Pi^kK$, all limit points of the normalized orbit are solutions, that is, the ball or the cylinder.` New:
`Since $P$ decreases along the orbit $\Pi^kK$, all limit points of the normalized orbit are solutions (this use of $P$ is known, see \cite{SZ17} and \cite[\S6.9]{N108}), that is, the ball or the cylinder.`

### 9.7 What was not checked

- Weil 1971, Schneider 1977/1987 and Schneider's book were not opened. The paper uses from them only what it cites through BL88 and SZ17, and proves Schneider's inequality itself.
- Standard facts were taken as known: Aleksandrov's uniqueness theorem, Minkowski's existence theorem and inequality, Blaschke's selection theorem, weak continuity of S_K.
- I checked the version of 13:39 UTC only. Later changes, including the wording above in its final place, are not checked. (They are checked in Section 10.)

## 10. Final version (comparison with the audited version)

Added at 15:25 UTC, 22 December 2026, by the AI agent that wrote Sections 0–9. AI-generated, like the paper.

| File | State that was checked |
|---|---|
| `papers/p069-iterated-projection-bodies.tex` | 14:53 UTC, 718 lines, sha256 `b35e27dc64f701d33a93793d7ed9584ee2e1206c6ad885c9b0d6f6d58fee100c` |
| `papers/p069-iterated-projection-bodies.pdf` | 17 pages, sha256 `c887e522b53b5e56f785531d581c69114fef55e4a47701ef4a9b9ecc0d516cf1` |
| `SHEET-PAPER.md` | sha256 `8197e77cf9f7b64e8f060111a2c2ae8d898e78d34f5f5122f5c3c3bc1e69b814` |
| version audited in Section 9 | copy `audit-2/refs/paper-v1-copy.tex`, md5 `abf1987898ccfe8444eec260a1a291b9` |

[CP26a], [CP26b] and [N108] are the names used in the bibliography of the paper. All line numbers are those of the final version.

### 10.0 Result

**No mathematical error found.** The sentence "was not checked again" can be replaced; the exact wording is in 10.5.

- I read all changes. The new mathematics (O1, O3, O5, O6, Remark 16) is correct.
- The new sentences on novelty are correct in substance: the classification of the bodies of revolution with Π²K = cK is in [CP26a, Theorem 3], and
  it is earlier than ours. I read that proof line by line and found no error in it.
- One detail of the credit is not exact. For bodies with a flat top our proof (Proposition 12) is the *same* as the one in [CP26a, Lemma 5.3], but the
  paper says that the proofs are different and counts the whole proof of Theorem 2(a) as new. Three short corrections (C1–C3) are in 10.4.
- My own report had missed [CP26a]; see 10.6.

### 10.1 What was changed

A comparison word by word gives 64 changed places in 33 lines. Everything else is identical.

| Lines | Change |
|---|---|
| 66, 680 | O4 (report number, "example (v)") |
| 125, 127, 129, 131, 133, 135, 137, 155 | P6 and the new credits to [CP26a], [CP26b]; Section 1.3 rewritten in part |
| 46, 104, 331, 423 | the same credits in the abstract, after Theorem 2, at the start of Section 4 and after Proposition 12 |
| 146, 150 | O6; q(K) ∈ [0,1); "if K is not a cylinder" |
| 296 | page break only |
| 400 | O5 |
| 450, 457 | O1 |
| 519 | O3 |
| 555–557 | Remark 16 (O2 in an expanded form) |
| 664, 666, 668, 670 | P2, P3, P5 |
| 672, 674 | new: the earlier proof of the classification; the final version |
| 686, 688, 700 | [CP26a], [CP26b]; note on version 4.1 of [N108] |

All fixes P1–P6 and all optional points O1–O6 are included. P1 has another wording, because of [CP26a], and that is right (10.6). P4 is in
`SHEET-PAPER.md`. I built the PDF again from the source: 17 pages, no warnings, the same text, no broken reference.

### 10.2 The new mathematics: all correct

1. **O1, Lemma 13.** q(K) ≤ ∫ δ|ν_n|/β_K dS_K = δ, and δ² = EU/m < 1. The later uses of q are not affected.
2. **O3, Step 2 of Proposition 14.** h_L(η,1) = g(|η|) with g differentiable on (0,∞); by homogeneity h_L is differentiable at (sθ,1) for s > 0.
3. **O5, after Corollary 10.** P(K) ≥ P(ΠK) ≥ P(B) holds for every body of revolution K, since P is invariant under affine maps and ΠK is origin-symmetric.
4. **Remark 16.** I recomputed every step from the text of the paper.
   - b exists and is positive because x ≤ δ < 1; w_K = b + p/m, so p/(m w_K) = x.
   - μ = (1−x)·(unit mass at 0) + x·(unit mass at δ/x), and δ/x ≥ 1, so q(K) = x.
   - ρ_L(s) = γb for s ≤ 1/p, because the positive part in the formula for ρ_L vanishes there. So L = ΠK has the slope 0 on (0,γb) and a slope larger than
     1/p on (γb,a). Here 1/p ≥ τ is the condition δ/x ≥ 1.
   - The minimum in Step 3 is therefore 0 for |y| < γb and δ for |y| > γb, and γb/a = b/w_K = 1−x. This gives q(ΠK) = δ(1−(1−x)^m) = ψ(x).
   - (0,δ] is the full range of q for bodies that are not cylinders, so the remark covers all cases.
5. **Section 1.4.** "q(K) ∈ [0,1)" and "if K is not a cylinder" are correct; the second is needed.
6. **"Only the orbits of cylinders converge to the cylinder"** (lines 133, 670 and the sheet) is correct and more exact than the old wording.

*Computation.* `audit-2/a10_remark16.py` tests Remark 16 without the formulas of the paper: it uses only the surface area measure of K and
h_{ΠK}(u) = ½∫|⟨u,ν⟩| dS_K. For n = 3, 4, 5, 8, 20, 60 and x/δ = 0.05, 0.4, 0.8, 1 the relative error of q(ΠK) = ψ(x) is at most 1.2·10⁻⁹. Part 4 of
`a8_repelling.py` had tested the same family for n up to 1000. These are checks, not proofs.

### 10.3 The new statements on credit and novelty

| Statement in the paper | Source that I opened | Result |
|---|---|---|
| The classification in Theorem 2(a), and with it (c), is [CP26a, Theorem 3], for all n ≥ 3, for Π²K = cK and ΠK = AK | commit d4ac785413, `main.tex`, Theorem 3 and Section 5 | correct |
| It is "some hours" earlier | commit of 22 Dec, 01:26:41 UTC; a first write-up with the strictly convex case for all n ≥ 3 is in commit 76542c5782 of 21 Dec, 23:44:42 UTC. Our second part: 08:31–08:51 UTC (`LOG.md`) | correct |
| "by another method"; "the two proofs are different" | Section 5 there: maximum principle for the squared axis ratio of the tangent ellipsoids | correct for bodies without a flat top; **not for bodies with a flat top** (C1–C3) |
| Our proof was found independently | our logs, both parts, both audits and both blind reconstructions do not mention [CP26a]; it is on a branch that is not merged | nothing speaks against it; the files cannot prove it |
| Π^iK = AK follows from these two equations by Schneider's inequality | Lemma 5 of the paper | correct |
| [CP26a, Theorem 3] and [N108, §6.9] give, for n = 3, convergence to the ball or to the cylinder; it is not shown there that only cylinders converge to the cylinder | N108, "Dynamics", and the proposition on the cylinder (first order only; it says itself that this does not exclude fixed points near the cylinder) | correct |
| All orbits of other bodies in [N108, §7.2] approached the ball | 13 starting bodies there | correct |
| Lemma S; the note in version 4.1 | commit 15a8ccec40, §8 | correct; see C4 |
| [CP26b, Theorem 1 and Theorem 7] | commit 57ef9bd7f2, `main.tex` | quoted correctly; I did not check the proofs, and the paper says that they were not checked |
| None of [N108], [CP26a], [CP26b] treats the second question | full text searched; [CP26b] quotes only the first question, [N108] quotes Bourgain and Lindenstrauss only for Weil's proof | correct |
| New: Theorems 1 and 3, Theorem 2(b) with Proposition 14 | keyword search in all 129 `.md` and `.tex` files on projection bodies and the related Busemann–Petty problems in `paatai/nazarov-problems` (branch head 3514ae4dcc4a, 15:20 UTC; it contains [CP26a], [CP26b] and version 4.1) | nothing earlier found; about the cylinder there is only the first-order statement |
| The maximum principle of our second blind reconstruction is close to the method of [CP26a] | σ in `BLIND-2-revolution.md` is the number κ of [CP26a] | correct |

*The proof in [CP26a, Section 5].* I checked Lemmas 5.1–5.5 and the three cases at the end (supremum of κ attained inside, at 0, at ∞), with the exchange of limits
and the null sets. I found no gap. It uses n ≥ 3 at the right place (Lemma 5.4). So the credit for the classification is deserved, and Lemma S is settled there.

### 10.4 Corrections of credit

None of them concerns the mathematics. I tested the wording in a copy outside the repository: it compiles, and the paper keeps 17 pages.

**C1. Section 1.3, line 133.** [CP26a, Lemma 5.3] and Proposition 12 have the same proof, with the same formula: compare the radius of the flat face and the half-height
of cK and Π²K, then compare K with the inscribed cylinder. Old:

```
The two proofs are different: the one in \cite{CP26a} considers the ellipsoids of revolution that are tangent to $K$ at its boundary points, and the supremum of their axis ratios.
```

New:

```
If $K$ has an $(n-1)$-dimensional face orthogonal to the axis, the argument is the same (Proposition~\ref{prop:top} and \cite[Lemma~5.3]{CP26a}). In the other case the two proofs are different: the one in \cite{CP26a} considers the ellipsoids of revolution that are tangent to $K$ at its boundary points, and the supremum of their axis ratios.
```

**C2. Section 1.3, line 137.** Old:

```
and the proof of Theorem~\ref{thm:rev}(a), but not the classification itself.
```

New:

```
and the main part of the proof of Theorem~\ref{thm:rev}(a), which is Proposition~\ref{prop:min}, but not the classification itself.
```

**C3. After Proposition 12, line 423.** Old:

```
A comparison of this kind is used for $n=3$ in the proof of \cite[Theorem~C]{N108} and for all $n\ge3$ in the proof of \cite[Lemma~5.3]{CP26a}.
```

New:

```
The same argument is in the proof of \cite[Lemma~5.3]{CP26a}, for all $n\ge3$. A similar comparison is used for $n=3$ in the proof of \cite[Theorem~C]{N108}.
```

**C4 (optional). Bibliography, [N108], line 700.** The default branch of the collection still has version 4, so a reader who follows the link does not find the note. Old:

```
A note in \S8 of version~4.1 (22 December 2026) says that Lemma~S is true, by \cite[Theorem~3]{CP26a}.
```

New:

```
A note in \S8 of version~4.1 (22 December 2026, \url{https://github.com/paatai/nazarov-problems/tree/15a8ccec40/paper/projection-body-fixed-points}) says that Lemma~S is true, by \cite[Theorem~3]{CP26a}.
```

The words "by another method" in the abstract, in line 104 and in the sheet, and "earlier and different proof" in line 331, can stay: they describe the proof as a whole.

### 10.5 Replacement for "was not checked again"

**Paper, line 674.** Old:

```
\emph{The final version} was not checked again by another agent. Besides the corrections it contains two additions: Remark~\ref{rem:sharp}, which was proposed and proved by the agent that checked the first version, and the references to \cite{CP26a} and \cite{CP26b}. The paper is unrefereed, and no human has checked the proofs.
```

New:

```
\emph{The final version.} Besides the corrections, the final version contains two additions: Remark~\ref{rem:sharp}, which was proposed and proved by the agent that checked the first version, and the references to \cite{CP26a} and \cite{CP26b}. The same agent compared the final version with the first version word by word. It checked every change, read the proof in \cite[Section~5]{CP26a}, and found no mathematical error; for Remark~\ref{rem:sharp} this is not an independent check. After this comparison only the present paragraph and a few sentences on credits were changed. The paper is unrefereed, and no human has checked the proofs.
```

If C1–C4 are not used, write "only the present paragraph was changed" instead of "only the present paragraph and a few sentences on credits were changed".

**`SHEET-PAPER.md`.** Old:

```
The final version, with small corrections, one more remark and more credits, was not checked again.
```

New:

```
The same agent then compared the final version, which has small corrections, one more remark and more credits, with the first one word by word, and found no mathematical error.
```

Each old text in 10.4 and 10.5 occurs exactly once in its file. The new sentences are true only if nothing else is changed after sha256 `b35e27dc…`.
If the texts are replaced exactly as given, the files have the following sha256, so this can be checked without reading them again:

| File | Replacements | sha256 afterwards |
|---|---|---|
| paper, `.tex` | C1, C2, C3, C4 and the paragraph above | `6f413802f3e418939afff25e4a6c54c3da84c4e468a6f06c5e047f190d702d06` |
| paper, `.tex` | C1, C2, C3 and the paragraph above | `c2ee3fa6304491ddfa89b6e53463b05009d65f96cd51c4832db96f554f4d57af` |
| paper, `.tex` | only the paragraph, with "only the present paragraph was changed" | `b6b6c857b21c61e74c71b925600ced853735f8b348aa4ac6e8d533ed3b307882` |
| `SHEET-PAPER.md` | the sentence above | `9eee255f7ede3f4de38a3f52726adbc5896aee6b7008001b164d4aaa1e4dea36` |

### 10.6 Corrections to this report

- **Section 9.4 is wrong in one point.** It says that I know of no earlier source for Theorem 2(a) for n ≥ 4. [CP26a] existed at that time (commit of 01:26 UTC). My searches
  (Sections 5 and 9.4) covered the web and the default branch of the collection; [CP26a] is on a public branch that is not merged.
- **P1 is superseded.** Its wording claims the classification as new. The writer was right not to use it.
- **Section 5.1** says that N108 needs an update because our result proves Lemma S. The update exists (version 4.1), and it rightly names [CP26a].
- **Section 7, suggested sheet text.** After "it left the strictly convex case open" add: "This case was settled, for all n ≥ 3, in another paper of the same collection
  (22 December 2026, AI-generated), some hours before the proof here."

The status of P069 does not change: partial progress, both questions stay open without rotational symmetry.

### 10.7 What was not checked

- The proofs in [CP26b]; the parts of [CP26a] that do not concern projection bodies; [N108] outside the cited places.
- Remark 16 by an agent other than the one that proposed it and the writer.
- Any change made after the version with the sha256 above, including the wording of 10.4 and 10.5 in its final place.
- I made no new web search for this section; the last one was at 14:15 UTC.
