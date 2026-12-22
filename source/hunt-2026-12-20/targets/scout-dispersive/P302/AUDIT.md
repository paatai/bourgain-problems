# P302 on tori: hostile audit, round 1

Referee report, 22 December 2026 (UTC). Protocol: `source/hunt-2026-12-20/AUDIT_PROTOCOL.md`.
Audited file: `CONSTRUCTOR.md`, md5 `b00a7164bcb4a1925ac04a1d75ba1413` (state of 08:37 UTC). The first version (md5 `e62b3033...`)
had the same theorems and proofs; only Section 6 was changed during this audit. A copy of the audited state is in `audit/versions/`.

**Verdict: VALID WITH MINOR FIXES.** Theorems 1, 2, 3, 4, Lemma 4.1 and Corollary 5 are correct as stated. I found no gap in the proofs.
The fixes concern the literature on T^2, the attribution, the title and the scope. They change what may be said in public.

The three most serious issues:

1. **T^2 is out of date, and the result is stronger than the author says.** "No exponent > 4 was known" (Corollary 5 (iii)) was true in
   2011. Since then: q < 6 (Xie-Zhang, arXiv:2610.37423) and all q < infinity (Zhang-Zhang, arXiv:2612.21341), both unrefereed. With
   the second preprint, Theorem 2 gives Lipschitz continuity on bounded sets of L^p(T^2) for every p > 1, and Theorems 1 and 3(c) give failure for p = 1.
2. **For d >= 3 and p > d/2 this is a reduction to an open conjecture, not an answer.** No p_0 < infinity with K_{p_0}(d) < infinity is
   known for any d >= 3, so Theorem 2 gives no unconditional L^p statement there. Only the standard torus is covered; Theorem 2 is
   false on generic irrational tori of dimension d >= 3 (Section 2).
3. **Attribution and title.** For d = 3, 4 the arithmetic in Theorem 3(b) is classical and in print (Burq-Germain-Sorella-Zhu, Forum Math. Sigma
   14 (2026), e47: Theorem 3.3 and Proposition 5.3). For d = 3 and all even d >= 4 it is also proved in this project's P291. The same published
   paper has a better exponent than the "Consequence" of Theorem 4. The title omits "for d = 3 and even d".

## 1. Claim as stated

T^d = R^d/(2 pi Z)^d, normalized measure, H_0 = -Delta, U_V(t) = e^{-it(H_0+V)}, K_p(d) = sup_E ||P_E||_{L^2 -> L^{2p'}} (P_E = projection to the
eigenspace of the integer E).

- **Theorem 1.** 1 <= p < infinity, K_p(d) = infinity: there are smooth V_n >= 0, V_n -> 0 in L^p, with sup_{0<t<T} ||U_{V_n}(t) - U_0(t)|| -> 2 for
  every T > 0; also at every bounded background V_0.
- **Theorem 2.** K_{p_0}(d) < infinity: for every p > p_0, V -> U_V is Lipschitz from bounded sets of L^p into L^infinity((0,T); L(L^2)).
- **Theorem 3.** K_p(d) = infinity for d >= 3, p < d/2; K_{d/2}(d) = infinity for d = 3 and even d >= 4; K_1(2) = infinity.
- **Theorem 4.** V -> U_V is Lipschitz on bounded sets of W^{s,r}(T^d), 0 < s < 1, (d+2)/2 <= r < infinity, every d >= 1.
- **Corollary 5.** (i) For d >= 2: [A] Bourgain's (0.7) <=> [B] Lipschitz on bounded sets of L^p for all p > d/2 <=> [C] continuity at 0 along smooth
  sequences for all p > d/2. (ii) Failure at p = d/2 for d = 3 and even d >= 4, and in L^1(T^2). (iii) T^2, 1 < p < 2.

## 2. Does it answer the sheet's question?

| Sheet P302 | Claim | Relation |
|---|---|---|
| BBZ, JEMS 15 (2013), p. 1607: "It would be interesting to investigate such properties on other manifolds, as they seem to depend strongly on the geometry." | Theorems 1 and 2 on the standard torus T^d | One family of manifolds. The answer is a characterization by eigenfunction bounds. |
| What remains: "the range d/2 <= p < infinity on tori of dimension d >= 3 (for p = infinity continuity is clear from Duhamel's formula)" | p = d/2: **no** for d = 3 and even d >= 4 (Theorems 1, 3(b)). p > d/2: equivalent to (0.7) | p = d/2 answered except for odd d >= 5. p > d/2 reduced to sheet P112. |
| "and on other manifolds to which Theorem 2.1 of Kerdelhue does not apply" | nothing | open |

The text in BBZ (checked in the published version and in arXiv:1301.1282): Proposition 2.8 says that for V_n -> V in L^2(T^2) the difference of the
propagators is at most C||V - V_n||_{L^2}. The Remark says that this can be stated "for a compact subset" of L^2(T^2) "and is equivalent to the Lipschitz
continuity of the map", and: "A slight modification of the proof presented here shows that it is in fact also Lipschitz on bounded subsets of L^p, p > 2."
Then come the sentence in the table and the sphere S^2 ("is likely to give"). The assertion for p > 2 is not proved there in detail; Theorem 2 with
p_0 = 2 is a complete proof of it on the standard T^2. BBZ also allow irrational tori R^2/(AZ x BZ); the claim does not.

Kerdelhue (arXiv:1312.4480v1, unrefereed): Theorem 2.1 (instability from quasimodes that concentrate on a singular measure), Remark 2.3: that hypothesis "is
not satisfied in the case of the Laplacian on tori. The stability is proved in dimension 2 in [3], the problem is open for d >= 3." Theorem 4.1:
failure with limit 2 for all p < d/2 on every manifold of dimension d >= 3. So on T^d, d >= 3, only p >= d/2 was open; p < d/2 is his result. On T^2 the
range 1 <= p < 2 was not treated before.

**What stays open after the claim:** p > d/2 for d >= 3 (equivalent to P112); p = d/2 for odd d >= 5; p = p_0 in Theorem 2; irrational tori; all
other manifolds without concentrating quasimodes. The sheet stays PARTIALLY SOLVED.

**Scope warning.** Theorem 2 uses the integrality of the spectrum (Step 1: an interval of length M >= 1 contains O(M) eigenvalues). On generic irrational tori of
dimension d >= 3 its statement is false: if the numbers beta_j in the eigenvalues sum_j beta_j k_j^2 are linearly independent over Q, every eigenspace has dimension
<= 2^d, so ||f||_infinity <= 2^{d/2}||f||_2 for all eigenfunctions and K_1 < infinity; but by Kerdelhue's Theorem 4.1 the map is discontinuous in L^p for all p < d/2. So
"continuity is equivalent to eigenfunction bounds" is not a statement about all flat tori. The public text must say "standard torus" (rational tori should
work in the same way; not claimed, not audited).

## 3. Step-by-step check

### Theorem 1

1. **Duality, Step 1. OK.** sup{int W|f|^2 : W >= 0 smooth, ||W||_p <= 1} = ||f||_{2p'}^2 for 1 <= p < infinity (for p = 1: approximate point mass at a maximum).
   So K_p = infinity gives W with a = ||P_E W P_E|| arbitrarily large; a <= ||W||_infinity.
2. **Scaling, (1.1). OK.** V(x) = cW(mx) has ||V||_p = c||W||_p. H_0 S = m^2 S H_0 and VS = S(cW), so the evolution on S L^2 is that of m^2 H_0 + cW.
3. **Averaging claim. OK, constants included.** (i d_t - L)w = -c e^{-itca} QWh; k = (H_0 - E)^{-1}QWh has ||k|| <= ||W||_infinity because the gap
   is >= 1; cQWh = (c/m^2)(L - cW)k; integration by parts gives 2||k|| + cat||k||, the other term ct||W||_infinity ||k||. Total (c/m^2)||W||_infinity(2 + 2ct||W||_infinity).
4. **Conclusion, Step 3. OK.** T_n = 1/n, a >= n^2, c = 2 pi/(aT_n) <= 2 pi/n, cat = pi at t = T_n/2, so the norm is >= 2 - 1/n for m large. V_n does not depend on T.
   m depends on n, W and E; this is allowed.
5. **Background V_0 in L^infinity. OK.** Duhamel costs 2t||V_0||_infinity -> 0 at t = 1/(2n). The proof does not give unbounded V_0 directly; the Remark
   (oscillation >= 2 - epsilon in every neighbourhood, by density of bounded potentials) covers these and is correct.
6. For d = 1 the hypothesis never holds (K_p(1) <= 2^{1/2}). The statement is then empty, not wrong.

### Theorem 2

7. **Step 1 (resolvent). OK.** #I_j <= 3 * 2^j|y| and |E - z| >= 2^{j-1}|y| for all j >= 0; ||R_j||_{q_0' -> q_0} <= 6K^2; ||R_j||_{2->2} <= 2/(2^j|y|);
   Riesz-Thorin with 1/p = (1-theta)/p_0, that is theta = 1 - p_0/p. The sum over j is 2^theta (6K^2)^{1-theta}|y|^{-theta}/(1 - 2^{-theta}).
   It converges only for theta > 0. This is where p > p_0 is needed.
8. **(2.1). OK** (Hoelder with ||F||_p and q = 2p').
9. **Step 2 (perturbation). OK.** ||vG_0v|| <= C_1 Lambda^{-theta} R <= 1/2; the formula for G is right; (2.2) has the constant 2C_1.
10. **Step 3 (Kato smoothing). OK.** Phi Phi^* = JM + MJ^*; the Fourier transform of k is -iA(H - lambda - i Lambda)^{-1}A; ||Phi||^2 <= 4C_1||F||_p.
11. **Step 4 (Duhamel). OK.** The Lipschitz constant is 4C_1 e^{2 Lambda T} with Lambda = max(1, (2C_1R)^{1/theta}). It depends only on K, p_0, p, R, T.
    For p_0 = d/2 the size Lambda ~ R^{p/(p-d/2)} is the one given by scaling.
12. **Step 5 (V in L^p). OK.** For d >= 3, p > p_0 >= d/2 by Theorem 3(a); for d = 1, 2, p > 1. Then V is form-bounded with bound 0, H_0 + V is the form sum with
    form domain H^1, V 1_{|V|<=k} -> V in L^p, the forms converge in norm on H^1 with a uniform lower bound, and Reed-Simon VIII.25(c), VIII.21 give strong
    convergence of U. The bound for ||V^{(k)}||_p <= R passes to the limit.
13. **At p = p_0** nothing is proved and nothing is claimed. BBZ get compact sets in L^2(T^2) at the endpoint from an L^4 estimate for spectral windows, which
    is more than K_2(2) < infinity. The author says this correctly.

### Theorem 3

14. **Lemma 3.1. OK.** D_Q = N_Q/Q^{d-1} with N_Q = #{k mod Q : |k|^2 = 0}; average over the at most X/Q multiples of Q up to X; lambda -> infinity since d >= 3.
15. **Lemma 3.2 and (a), (c). OK.** (d-2)/4 > d/(2q) <=> q > 2d/(d-2) <=> p < d/2. r_2(5^j) = 4(j+1).
16. **(b), d = 3 and 4. OK.** N_p = p^3 + p^2 - p for d = 4 (every odd p); N_{p^2} = p^4 + p^3 - p^2 for d = 3; the factor is 1 + 1/p - 1/p^2 in both cases; the product diverges.
17. **Lemma 3.3 and (3.1). OK.** Completing the square gives (a/p)^d g_p^d e(-(4a)^{-1}|k|^2/p). For even d the symbol disappears, for p = 1 mod 4 g_p^d = p^{d/2}.
    (3.1) needs 0.3 p^{d/2} >= 1, true for p >= 5.
18. **(b), even d. OK.** The points 2 pi l/p (p in P, l in S_p^*) are distinct and 2 pi/y^2-separated; the bumps have radius (1/2)lambda^{-1/2} with lambda^{1/2} > y^2.
    (d/2+1)s = d, so ||g||_s^s <= 2C lambda^{-d/2}L. All summands of int f_lambda g are positive because Phi(k/lambda^{1/2}) > 0 and (3.1) holds for every k.
    1 - 1/s = 1/q and d/(2q) = (d-2)/4 give the ratio >= c L^{(d-2)/(2d)}. L depends on y only, and lambda is chosen after y.
19. **Remark on odd d >= 5. OK.** The sum over the cone is 0 for |k|^2 = 0, k != 0; the other points give sum_p p^{-1-2/(d-2)} < infinity.

### Theorem 4 and Lemma 4.1

20. **Reduction to r_0 = (d+2)/2, || |V| ||_{s,r} <= ||V||_{s,r}. OK.** (W^{s,r} is contained in W^{s',r_0}, s' < s, r > r_0.)
21. **(i) Short time average. OK.** |E - x_0| < M/2 on I, chi^ >= cos(1/2), ||g|| <= 2||f||, Cauchy-Schwarz with the probability density M chi(Mt); W >= 0 is used here.
22. **(ii) Littlewood-Paley. OK.** int K_N dmu = eta(0) = 1; Minkowski, then Hoelder against |y|^{-s-d/r}; the power is N^{d - s - d/r - d/r'} = N^{-s}. The spectrum of W_j is in
    (-N,N)^d, N = 2^j; W_0 is the mean of W.
23. **(iii) One piece. OK.** Interaction only for |nu - nu'|_infinity <= 1, so the factor is 3^d. 2r' = q, and Hoelder in t gives (2/M)^{1-2/q} = (2/M)^theta, 2/M <= 2 pi.
    The Galilean formula |u_nu(t,x)| = |(e^{-itH_0}h_nu)(x - 2tN nu)| is right on the standard torus and keeps the L^q norm in x.
24. **Strichartz with N^eps loss. OK.** Bourgain-Demeter, Ann. of Math. 182 (2015), Theorem 2.4: 1/2 < theta_i < 2, p >= 2(n+1)/(n-1), |I| >~ 1. With n - 1 = d, p = 2(d+2)/d and all
    theta_i = 1 the exponent of N is 0 + eps. (I compiled the arXiv source to confirm the number of the theorem.)
25. **(iv) Sum over j. OK.** 2^{2 eps j - js} = 2^{-js/2} for eps = s/4. W_j is signed; only |int W_j|u|^2| is used, after W >= 0 was used in (i).
26. **Passage to the theorem. OK.** I_j is a union of at most two intervals (constant 2), TT^* gives (2.1) with ||.||_{s,r}. Steps 2, 3, 4 of Section 2 use only (2.1), with
    F_1, F_2 in {V_1, V_2, V_1 - V_2}; I checked this line by line. For general V the functions K_N*V are bounded by C||V||_{s,r} and converge, and r > d/2.
27. **Content.** For d <= 2 the theorem is weaker than the L^p results; for sr > d it is trivial (W^{s,r} is in L^infinity). The new range is d >= 3, sr <= d.

### Corollary 5 and the conjecture

28. **Bourgain's conjecture. OK.** arXiv:1107.1129, (0.7): "||f||_{L^q(T^n)} <= C_q||f||_{L^2(T^n)} if q < 2n/(n-2)" for -Delta f = Ef; (0.8) is for q > 2n/(n-2). The exponent
    q = 2n/(n-2) is in neither. With q = 2p': q < 2d/(d-2) <=> p > d/2.
29. **(i). OK.** [A] => [B] uses p_0 in (d/2, p); [C] => [A] is the contrapositive of Theorem 1. Only the family of all p > d/2 is equivalent; for a single p there is a loss at the endpoint.
30. **(ii). OK.** For p = d/2, d >= 3, V in L^{d/2} has form bound 0, so the operators are defined.
31. **(iii). Mathematically OK, literature outdated. FIX.** The sentence of Bourgain after (3.8) is quoted correctly: "If n=2, (3.8) is known to hold for p <= 4 (due to
    Zygmund-Cook) but for no exponent p > 4." It is not the state of December 2026 (Section 6).
32. **"So for d >= 3 the BBZ question on T^d is the same question as P112." FIX (wording).** Correct for "all p > d/2 on the standard torus". One must add that no single p_0 < infinity is known for d >= 3.
33. **Remark on arXiv:2603.10927, Conjecture 1.1. OK.** Version 2 says: "The extra C_eps N^eps factor can be omitted if d >= 5." Theorem 3(b) contradicts this at p = 2d/(d-2)
    for even d >= 6 only. This also holds if N must be an integer, because r_d(lambda) ~ lambda^{d/2-1} for all lambda when d >= 5, so lambda may be a square divisible by Q.

No step is marked GAP or ERROR.

## 4. Comparison with P291 (`targets/scout-analysis/p291-uniform-resolvent/CONSTRUCTOR.md`)

Both prove sup_E ||P_E||_{L^2 -> L^{2d/(d-2)}} = infinity for d = 3 and even d >= 4. **The arithmetic is the same, the analysis is different.**

| | P302 | P291 |
|---|---|---|
| Source of divergence, d = 3, 4 | N_Q/Q^{d-1} = prod(1 + 1/p - 1/p^2) | the same factor N_M/M^{n-1} |
| Source of divergence, even d >= 6 | peaks of f_lambda at 2 pi l/p, \|l\|^2 = 0 mod p, relative size p^{-(d-2)/2}; contribution 1/p per prime | the same peaks; first factor of Lambda(s) >= 1 + c/s |
| Character sum | Lemma 3.3: sum over l in the cone, k fixed | (4.2): sum over b in the cone, l fixed; the same function of the free variable |
| Eigenvalue | one good lambda, from Lemma 3.1 | average over all k in MN, Cauchy-Schwarz |
| Lower bound | explicit test function g, positivity, Hoelder | Poisson summation, contradiction with a finite B |
| Denominators | primes only, sum L = sum 1/p | all divisors of M, product prod(1 + c/s) |
| Growth | power of sum_{p<=y} 1/p, ~ log log y | power of log y: better |
| Scope | standard torus | all rational flat tori (its Theorem 2; I did not audit P291 beyond this comparison) |

- **Constants agree.** For p = 1 mod 4 and |k|^2 = 0 mod p Lemma 3.3 is (4.2) with chi = 1; |S_p| = N_s = s^{d-1} + chi(s-1)s^{d/2-1}. I checked both exactly for d = 4, 6, 8 (Section 5).
- **Parity.** chi = (-1/p)^{d/2}. For d = 0 mod 4 every odd p can be used. For d = 2 mod 4 and p = 3 mod 4 the sums are negative (d = 6: -19 for p = 3, -295 for p = 7), so P302's
  positivity argument needs p = 1 mod 4 (or a sign chi_p in front of the p-th bump). P291 uses |S_s| only, so it takes all odd s. For odd d the sum is 0 in both files, and both leave odd d >= 5 open. Consistent.
- So the two proofs confirm each other's formulas and exponents, but they are not independent ideas. P302 should cite P291 for this fact, or the project should keep one proof.

## 5. Computations rerun

1. **Author's script.** `code/checks.py` rerun: output identical to `code/checks.out` (`audit/scout_checks_rerun.out`).
2. **Theorem 1** (`audit/thm1_scaling.py`, `.out`), on T^2 with p = 1 (the author's example is on T^1).
   - Fourier side, exact diagonalization, E = 25 (12 lattice points, a = 2.70, T = 0.1): norm of the difference 1.390, 1.959, 1.9974, 1.9997, 1.99999 for m = 8, 16, 32, 64, 128.
     The averaging error times m^2 stays bounded for m >= 8 (between 92 and 141; for E = 65 between 38 and 88), and the bound of the Claim holds for all m.
   - Original variables, Strang splitting: 0.812, 1.086, 1.667 for m = 2, 4, 8. With a bounded discontinuous V_0 the values change by less than 10^{-4}.
3. **Theorem 3** (`audit/thm3_exact.py`, `.out`), exact integers, all assertions passed.
   - Lemma 3.3 and P291 (4.2) for d = 4, 6 (p = 3, 5, 7, 11, 13) and d = 8 (p = 3, 5, 7); zero sums for d = 3, 5 (p = 3, 5, 7, 13).
   - sum_{l in S_p^*} f_lambda(2 pi l/p) = r_d(lambda)(chi p^{d/2-1}(p-1) - 1) + p^{d-1}#{k : p | k} for six pairs (d, lambda), including d = 6, lambda = 65, p = 5, 13.
   - N_p, N_{p^2}, the products for Q = 15, 105, 225, and the averages of r_3 (up to 6 * 10^6) and r_4 (up to 2 * 10^6) over multiples of Q: agreement to 0.5 per cent or better.
4. **Theorem 2** (`audit/thm2_thm4_numerics.py`, `.out`). Random matrices: Step 3 and Step 4 inequalities hold (largest ratio left/right 0.35 and 0.16), resolvent formula to 10^{-14}.
   (2.1) on T^2 with p_0 = 2, K^4 = 3: the computed lower bounds for the norm times |Im z|^theta are at most 1.58, 1.44, 1.30, 1.13 for p = 2.5, 3, 4, 8; the constants C_1 are 57.7, 29.1, 15.6, 7.5.
5. **Lemma 4.1**, dual form without smoothness: ||f||_q^2/||f||^2 divided by M^{d/(d+2)}, M = 1, 4, 16, 64: between 0.45 and 1.84 (d = 2), between 0.63 and 1.82 (d = 3), no growth in M.

Numerics are only sanity checks. The proofs do not use them.

## 6. Literature check

**Not found:** the statements of Theorem 1, Theorem 2 beyond BBZ, Theorem 4, the equivalence in Corollary 5, or K_{d/2}(d) = infinity for even d >= 6. Searches: the titles of the 77 works citing BBZ in
OpenAlex (which lists no work citing Kerdelhue), about 25 arXiv queries, three web searches, full-text search of the papers below. "I found no prior statement" is acceptable; "new" is not proved by this.
I read the statements in these papers. I did not check the proofs of Xie-Zhang and Zhang-Zhang.

**Needed corrections and credits:**

- **T^2.** G. Xie, C. Zhang, arXiv:2610.37423v2 (unrefereed), Theorem 1.2: weak L^6 and ||F||_q <= C_q||F||_2 for q < 6; with Theorem 2 this gives p > 3/2. L. Zhang, W. Zhang, arXiv:2612.21341v1 (14 December
  2026, unrefereed, AI tools used), Theorem A: every q < infinity; this project rebuilt and kernel-checked its Lean proof (`lit-checks/P112.md`). With Theorem 2 this gives every p > 1, and p = 1 fails. Neither paper
  considers propagators with a potential, so this consequence belongs to the claim.
- **d >= 3, nothing unconditional.** N. Burq, P. Germain, M. Sorella, H. Zhu (BGSZ), "Trace and observability inequalities for Laplace eigenfunctions on the torus", Forum Math. Sigma 14 (2026), e47,
  doi:10.1017/fms.2026.10199 (refereed; the author cites the preprint arXiv:2507.16599). Question (4) of Section 2.2, d >= 3: is there any strict Young function F with int F(|u|^2) <~ 1 for all normalized eigenfunctions? Open. So no
  K_{p_0}(d), p_0 < infinity, is known to be finite. Question (5) (trace inequality for all densities in L^p, p > d/2, "conjectured in [5, 8]") is the dual form of [A].
- **d = 3, 4.** BGSZ Theorem 3.3 (lim sup N_3/(lambda log log lambda) > 0, lim sup of N_4 with log log lambda), Proposition 5.3 and Remark 5.4 contain the mechanism of Theorem 3(b) for d = 3, 4. It is also one line
  from the classical irregularity of r_3, r_4 and Lemma 3.2 (compare Bourgain-Shao-Sogge-Yao, arXiv:1204.3927, Theorem 1.2). Only the propagator statement can be called new here.
- **Even d >= 6.** Bourgain, arXiv:1107.1129, after (3.10), n >= 4: the lattice points on spheres are "an `almost' Lambda_p-set which is not a Lambda_q-set for q >= 2n/(n-2)". Read literally this includes the endpoint. No proof is given,
  and his reason (3.10) (the number of points) proves it only for q > 2n/(n-2). This sentence should be quoted if novelty is claimed.
- **Theorem 4.** BGSZ Theorem 8.1 (d >= 3): int|u|^2 g <= C||g||_{W^{eps,(d+1)/2}}||u||^2 for all eigenfunctions; for d = 2, W^{eps,p}, any p >= 1 (Theorem 1.5, Remark 4.3). So the "Consequence (M = 1)" at
  the end of Section 4 is weaker than published results. Theorem 4 itself (propagator, windows) I did not find.
- **L^infinity-bounded sets.** Burq-Zhu, arXiv:2509.23965v2, Theorem 1.11 (uniform square integrability), and this project's own earlier criterion. Correctly credited. Burq-Zhu do not consider the map V -> U_V.
- **p < d/2** is Kerdelhue's. Correctly credited.

**Is it an immediate corollary of known work?** The methods are standard: Theorem 2 is the BBZ scheme plus interpolation, Theorem 1 is a one-page averaging argument. The combination is short, but I found it nowhere.

## 7. Verdict

**VALID WITH MINOR FIXES.** All theorems are proved. No repair of a proof is needed.

Required before anything is made public:

- **M1.** Corollary 5 (iii), Sections 0, 6, 7: replace "no exponent > 4 was known" by the present state of T^2 (Section 6 above), state the consequence p > 1 as conditional on arXiv:2612.21341, and add that it is sharp (p = 1 fails).
- **M2.** Title and summary: "fails at p = d/2 **for d = 3 and every even d >= 4**"; "on the **standard** torus".
- **M3.** Say that for d >= 3 no p_0 < infinity with K_{p_0}(d) < infinity is known, so Theorem 2 is conditional for every finite p. Unconditional for d >= 3 are only the failure at p = d/2 (d = 3, even d) and Theorem 4, besides Kerdelhue's p < d/2.
- **M4.** Add the scope warning on irrational tori (Section 2): Theorem 2 needs the integer spectrum.
- **M5.** Cite BGSZ as published (Forum Math. Sigma 14 (2026), e47), with Theorem 3.3, Proposition 5.3 and Remark 5.4 for d = 3, 4. Delete the "Consequence (M = 1)" or say that BGSZ Theorem 8.1 is stronger.
- **M6.** Cite P291 for Theorem 3(b), and quote Bourgain's sentence after (3.10).

Optional (suggestions, not audited):

- **O1.** Theorem 4 should hold for all r > (d+1)/2, d >= 3. Interpolate G -> 1_I G 1_I, for G with spectrum in (-N,N)^d, between L^infinity (norm 1) and L^{(d+1)/2} (norm <= C M N^eps by BGSZ Theorem 8.1 applied to |G|,
  and Cauchy-Schwarz over the M eigenvalues). This gives M^{1-theta}N^eps with theta = 1 - (d+1)/(2r) > 0, and the sum over dyadic N as in (iv).
- **O2.** Theorem 1 works on every flat torus with the exact eigenspaces (replace the gap 1 by the distance of E to the rest of the spectrum). On irrational tori the natural hypothesis for Theorem 2 is a bound for unit spectral windows.
- **O3.** In the remark on arXiv:2603.10927, P291 lists a second formulation that includes the endpoint (arXiv:2207.02967, Section 1).

**Public sentence that I accept:**

> On the standard torus T^d = (R/2 pi Z)^d, d >= 2, the map V -> e^{it(Delta - V)} into L^infinity((0,T); L(L^2)) is Lipschitz on bounded subsets of L^p for every p > d/2 if and only if Bourgain's conjectured uniform bounds
> ||f||_q <= C_q ||f||_2, q < 2d/(d-2), hold for the Laplace eigenfunctions of T^d (open for d >= 3; claimed for d = 2 in the unrefereed preprint arXiv:2612.21341, which would give all p > 1 on T^2); at the critical exponent
> p = d/2 continuity at V = 0 fails, with the largest possible jump 2, for d = 3, for every even d >= 4, and in L^1(T^2), while odd d >= 5 is open and the failure for p < d/2, d >= 3, is due to Kerdelhue (arXiv:1312.4480).

If a second sentence is wanted: "In every dimension d the map is Lipschitz on bounded subsets of W^{s,r}(T^d) for 0 < s < 1 and (d+2)/2 <= r < infinity; irrational tori and other manifolds are not covered."

Not acceptable: "the BBZ question is solved", "solved on tori", "fails at the critical exponent" without the dimensions, "new" for the case p < d/2 or for the eigenfunction fact in d = 3, 4.
