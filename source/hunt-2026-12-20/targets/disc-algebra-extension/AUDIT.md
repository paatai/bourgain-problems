# AUDIT: P027 (disc-algebra-extension), Theorem 1 of CONSTRUCTOR.md

- Date: 22 December 2026. Auditor: AI referee, separate from the constructor. No git command was run and nothing was sent outside the project.
- **Audited version:** `CONSTRUCTOR.md`, final version of 10:20 UTC (file time 10:23, 385 lines), sha256
  `45c361fa114a164e0f42f2505709eb3020a9b8d4751ce11c8f1ee277ff5da313`. Copy: `audit/CONSTRUCTOR_reviewed_45c361fa.md`. "L. 117" means line 117 of this version.
- My scripts are `audit/check_*.py` and `audit/verify_small_analogue.py`, their outputs `audit/out_*.txt`. Downloads are in `audit/refs/`.

## 0. Summary

**Verdict: VALID WITH MINOR FIXES.** The proof of Theorem 1 is correct and complete as written. I went through every line, constant and sign by hand three times, derived
the lower bound in a second way (Section 3.2), and found no error and no gap. No fix in Section 6 touches this proof. The fixes concern the statements on novelty and
scope, and two side remarks.

**What it settles.** The case X = B(l^2, l^2) of Bourgain's question. The answer is no. The general problem (for which X do all operators from A into X extend?) stays open.

**The three most serious issues.** None is an error in the proof.

1. **Novelty is not established.** I found no earlier answer. But some likely places for one could not be read: Pisier's Lecture Notes in Math. 1618, his CBMS 60, and
   Bourgain's own later paper in Israel J. Math. 77 (1992), which `CONSTRUCTOR.md` does not mention. See Section 5.
2. **Scope, and confusion with Pisier 1997.** Only the target B(l^2) is settled. Nothing follows about polynomially bounded operators or the similarity problem. Automatic
   search summaries already say, wrongly, that Pisier's theorem of 1997 answers the question. The public text must exclude this confusion.
3. **No computation can confirm the growth.** The lower bound says something only for n > 4096, for polynomials of degree about 4^n. So the claim rests on the
   written proof alone. The numerical checks confirm the ingredients and a very small analogue (a failure of 6.8 percent), not the theorem.

## 1. Claim as stated

> **Theorem 1.** There is a bounded linear operator `u : A(D) -> B(l^2)` which has no bounded linear extension `C(T) -> B(l^2)`. More precisely, there are an absolute
> constant `c > 0` and, for every `n >= 1`, an operator `u_n` from `A(D)` into a space of matrices `B(C^N, C^m)` (`N`, `m` depending on `n`) with `||u_n|| <= 1` such that
> every bounded linear extension `U : C(T) -> B(C^N, C^m)` of `u_n` satisfies `||U|| >= c n^{1/4} (1 + log n)^{-1/2} - 2`.

Also claimed: seven consequences (Corollary 2), five equivalent forms (Proposition 3), and a positive result for Foguel-Hankel operators (Theorem 4, Corollary 5).

## 2. Does it answer the question on the sheet?

| Text | Wording |
|---|---|
| Source: Acta Math. 152 (1984), p. 30, Section 2, Remark (4) (read on the scanned page, `audit/refs/acta152_p-30.png`) | "It should be mostly interesting to determine for what spaces X it is true that any operator from A into X can be extended to C(Π). This property is obviously true for X = l^∞ and, by our results, if X has a finite cotype (the extreme case in the other sense). The case X = B(l^2, l^2) is unsettled and a positive solution will have applications in operator theory." |
| Sheet `problems/p027-*/problem.tex` | "Do operators from the disc algebra into B(ℓ²) extend to C(Π)?" |
| Theorem 1 | "There is a bounded linear operator u : A(D) -> B(l^2) which has no bounded linear extension C(T) -> B(l^2)." |

**Yes. It answers the case X = B(l^2, l^2) completely, in the negative.**

- *Plain operator norm.* In the paper B(X, Y) is the space of all (bounded linear) operators from X into Y with the operator norm. See p. 2: "any operator from X into l^2 is
  1-summing, thus B(X, l^2) = Π_1(X, l^2)". So B(l^2, l^2) is what we call B(l^2). Π is the circle.
- *Bounded extension.* The two positive cases in the remark are statements about bounded extensions: X = l^∞ by Hahn-Banach in each coordinate, X of finite cotype by
  Corollary 2.8 and Theorem 2.5 of the paper. Complete boundedness does not occur in the paper. For completely bounded maps an extension always exists.
- *No norm control is asked, and none is needed.* Theorem 1 excludes every bounded extension. By the open mapping theorem (Proposition 3, (1) <=> (2)) the version with a
  uniform constant is equivalent.
- *A larger target does not help.* An extension into B(H) with H containing l^2, or into the bidual of B(l^2), gives one into B(l^2): compress to l^2, or apply the canonical
  projection from the bidual of a dual space.
- *Still open:* the first sentence of the remark, that is, a description of all X. It was known before that the property fails for some X. For X = A the identity map has no
  extension, because A is not complemented in C(T).
- *"Applications in operator theory"* would have needed a positive answer. The negative answer gives no information about them.

## 3. Step-by-step check

### 3.1 Theorem 1

1. **Set-up (l. 37-47). OK.** `u_n^0(f) = diag((rho*f)(s)) G`, where row `s` of `G` is `h -> <h, g_s>`. For fixed n this is a bounded linear map on all of C(T).
   `N` depends only on `n`, `m = nN`, `m > 2D`.
2. **Lemma A, tail bound (l. 54-59). OK.** `|<h, gamma_s>|^2` is exponential with mean 1 and `E exp(X/2) = 1/(1 - 1/2) = 2`. Markov's inequality gives `2^k e^{-lambda/2}`.
3. **Lemma A, net (l. 61-63). OK.** A 1/4-net has at most `(1 + 2/(1/4))^{2N} = 9^{2N} = 81^N` points. `||B|| <= lambda^{1/2} + ||B||/4` gives `||B||^2 <= (16/9) lambda <= 2 lambda`.
4. **Lemma A, union bound over all sets F and all h (l. 63-68). OK.** `lambda_k/2 = k log(2em/k) + 6N`. So the product is
   `(em/k)^k 81^N 2^k (2em/k)^{-k} e^{-6N} = (81 e^{-6})^N = 0.2008^N < e^{-N}`: the number of sets and the factor `2^k` cancel exactly against `(2em/k)^{-k}`. The sum over
   `k <= m` is at most `nN e^{-N}`. The cost of the net goes into the term `12N` of `lambda_k`, so the constant does not depend on N.
5. **Lemma A, normalisation of the rows (l. 68-74). OK.** `P(|gamma_s|^2 < N/4) <= e^{3N/4} 4^{-N} = 0.5293^N` (the exponent 3 is optimal). Both bad events have
   probability below 1/2 for large N, so one matrix is good for all F, all h and all rows. Dividing by `|gamma_s|^2 >= N/4` costs the factor `4/N`.
6. **Lemma A, inequality (2.1) (l. 74-79). OK.** `(4/N) 2 lambda_k = 16 (k/N) log(2em/k) + 96`. The derivative of `k log(2em/k)` is `log(2em/k) - 1 >= 0` for `k <= 2m`.
   Both cases `k <= N` and `k >= N` give `(k/N) log(2em/k) <= (1 + k/N) log(2en)`. So the constant is `L_n = 16 log(2en) + 96`.
7. **Lemma A, from sets to all weights at once (l. 81-83). OK.** After normalising `max c_s = 1`, `c_s = int_0^1 1[c_s > t] dt`. The same matrix serves all weights, because (2.1) holds
   for all F simultaneously. *The order log n cannot be improved, for any choice of unit vectors and large N:* for a random unit vector h the expected number of s with
   `|<h,g_s>|^2 >= (log n)/N` is about `m/n = N`. So for some h there are at least about N such rows, and the constant is at least about `(log n)/2`.
8. **Lemma B, unique representation (l. 89-91). OK.** `sum_{j<J} 2·4^j = (2/3)(4^J - 4) < 4^J`.
9. **Lemma B, coefficients (l. 91-98). OK, all signs checked.** `sin y = -(i/2)e^{iy} + (i/2)e^{-iy}`. So `rhohat(4^j) = kappa/2 - i(-i kappa/2) = kappa/2 - kappa/2 = 0`,
   `rhohat(-4^j) = kappa/2 - i(i kappa/2) = kappa`, `rhohat(0) = (1 - i) - (1 - i) = 0`. For at least two non-zero `e_j` the modulus is at most `2(kappa/2)^2 = kappa^2/2`,
   because `kappa <= 1`. The exact maximum over `k >= 0` is `sqrt(2) kappa^2/4` for n >= 2. `g_1, g_2 >= 0` have mean 1, so `||rho||_1 <= 2 + sqrt(2) <= 4`.
10. **Step 1 (l. 100-104). OK.** `|rho*f|^2` has degree at most `2D < m`, so its mean over the m-th roots of unity is its integral. `(1/N) sum_s = (m/N) · mean = n ||rho*f||_2^2 <=
    n (kappa^2/2)^2 = 1/4`. Only the coefficients at `k >= 0` enter, because f is analytic. `||u_n^0(f)||^2 <= L_n (16 + 1/4)` and `sqrt(16.25) = 4.03 <= 5`.
11. **Step 2 (a), left inverse (l. 110-115). OK.** `E(b)_s = <g_s, b^* e_s>`, so `|E(b)_s| <= |b^* e_s| <= ||b||`. `sum_s |b^* e_s|^2 = ||b||_HS^2 <= N ||b||^2`, because b has at most N
    non-zero singular values. `E(u_n^0(f))_s = (rho*f)(s) |g_s|^2`. So `V = E o U` satisfies (2.3).
12. **Step 2 (b), averaging (l. 117-122). OK.** `(rho * R_{1/t} f)(t) = (rho*f)(1)`. `R_{1/t} R_s = R_{s/t}`, and `t = sr` gives `s/t = 1/r`. The vector `(V(R_{1/r} f)_{sr})_s` is a permutation of
    `V(R_{1/r} f)`, so its l^2 norm is at most `N^{1/2} ||U|| ||f||`. The average over r has the same bound. This is (2.4). The rotations preserve A and the sup norm.
13. **Step 2 (c) (l. 124-131). OK.** `|F|^2 = prod (1 + cos^2(4^j x)/n) <= (1 + 1/n)^n <= e`, `Fhat(-4^j) = i/(2 n^{1/2})`. The characters `s -> s^k`, `|k| <= D`, are different on S.
    `m/(4n) sum_j |Phi(z^{-4^j})|^2 <= e N ||U||^2` and `m = nN` give the constant `2 e^{1/2}`. *F is not needed:* for `f = z^{-4^j}`, (2.4) reads
    `m |Phi(z^{-4^j})|^2 <= N ||U||^2`, that is `|Phi(z^{-4^j})| <= n^{-1/2} ||U||`, and the l^2 sum over j is at most `||U||`.
14. **Step 2 (d), F. and M. Riesz in the right pairing (l. 133-139). OK.** A measure mu with `int z^k dmu = 0` for all `k >= 0` has `muhat(j) = 0` for all `j <= 0`, so `mu = h dm_T` with
    `h in H^1_0` and `||h||_1 = ||mu|| <= ||U|| + ||rho||_1`. `int z^{-4^j} h dm_T = hhat(4^j)` and `(rho * z^{-4^j})(1) = rhohat(-4^j) = kappa`. So `Phi(z^{-4^j}) = kappa + hhat(4^j)`.
    The same functional Phi is used in (c) and (d).
15. **Inequality (2.5), Paley with constant 2 (l. 135-139, 144-148). OK.** `4^{j-1} < 4^j/2`, so the sets B_j are disjoint. In `hhat(4^j) = sum_{a+b=4^j} phat(a) qhat(b)` with `a, b >= 0`, one of a, b lies
    in B_j. Cauchy-Schwarz and the triangle inequality in l^2 give `2 ||p||_2 ||q||_2 = 2 ||h||_1`.
16. **Step 2 (e) (l. 141-142). OK.** `n^{1/4} = kappa n^{1/2} <= 2e^{1/2} ||U|| + 2(||U|| + 4)`, and `2e^{1/2} + 2 = 5.297 <= 6`. This is (2.2). With item 13 the bound improves to `||U|| >= (n^{1/4} - 8)/3`.
17. **Gluing (l. 150-157). OK.** The block sum of the `u_n` maps A into B(l^2) with norm at most 1. Both direct sums, of the spaces C^{N_n} and of the spaces C^{m_n}, are separable and infinite dimensional.
    Compression to block n is a contraction and turns an extension of u into one of u_n. `||U|| >= (n^{1/4} - 8)/(30 L_n^{1/2})` has the stated form with `c = 0.003`
    (`L_n <= 123.1 (1 + log n)`, and `8/(30 L_n^{1/2}) <= 0.025`, far below the subtracted 2).

### 3.2 The lower bound derived again

**The core without matrices.** Fix n and let N tend to infinity. Then the space X_{m,N} (l. 161) becomes C(T) with the norm `max(||g||_∞, n^{1/2} ||g||_2)`, and the operator becomes
`f -> rho*f`. It has norm at most 4 on A. Let W be an extension to C(T). After averaging over the rotations, `W(f) = mu*f` with a measure mu, `||mu|| <= ||W||`. The l^2 part of the norm gives
`|muhat(k)| <= n^{-1/2} ||W||` for every k. The measure `mu - rho` has no Fourier coefficients at `k >= 0`, so the F. and M. Riesz theorem and Paley's inequality give
`(sum_j |muhat(-4^j) - kappa|^2)^{1/2} <= 2(||W|| + 4)`. Hence `n^{1/4} = kappa n^{1/2} <= ||W|| + 2||W|| + 8`. The text does the same for finite N, and Lemma A with step (a) transfers it to matrices.

**A version without the F. and M. Riesz theorem.** By (2.5) and Cauchy-Schwarz the functional `h -> n^{-1/2} sum_{j<=n} hhat(4^j)` on `H^1_0` has norm at most 2. By Hahn-Banach
there is g in L^∞ with `||g||_∞ <= 2`, `ghat(-4^j) = n^{-1/2}` for `j <= n`, and no other negative frequency. Convolution with a de la Vallée-Poussin kernel makes g a trigonometric
polynomial and changes the norm only by a factor `1 + eps`. Then `G_0 = g - n^{-1/2} sum_j z^{-4^j}` is in A, and

    Phi(G_0) = (rho * G_0)(1) = (rho * g)(1) - n^{-1/2} · n · kappa,    so  |Phi(G_0)| >= n^{1/4} - 8(1 + eps).

On the other hand `|Phi(G_0)| <= |Phi(g)| + n^{-1/2} sum_j |Phi(z^{-4^j})| <= 2(1 + eps)||U|| + ||U||`. So `||U|| >= (n^{1/4} - 8)/3` again.

**Upper bound, as a plausibility test.** Convolution with `rho - kappa sum_j z^{-4^j}` is an extension of `f -> ((rho*f)(s))_s` to C(T). Its sup norm part is at most `4 + kappa n^{1/2} = 4 + n^{1/4}`,
its normalised l^2 part at most 1/2. So the smallest norm of an extension into X_{m,N} lies between `(n^{1/4} - 8)/3` and `4 + n^{1/4}`. The proof does not give more than is true.

### 3.3 Attempts to break the proof: cases where extension is known

If the argument did not stop at some line in such a case, or gave a bound above a known one, the proof would be wrong. It stops, or agrees with the known bound, in every case.

- **C1. Target l^∞_m.** *Stops at l. 115:* the l^2 bound in (2.3) holds only with m in place of N. Then (2.4) (l. 122) and (c) (l. 129) lose the factor `n^{-1/2}`: only `|Phi(z^{-4^j})| <= ||U||`.
  So (e) becomes `n^{1/4} <= C n^{1/2} ||U|| + 8`, no contradiction. Convolution with rho is an extension of norm at most 4.
- **C2. Hilbert space as target, or matrices with `N^{-1/2}` times the Hilbert-Schmidt norm.** *Stops at l. 115:* the sup bound in (2.3) is lost, only `|V(f)_s| <= N^{1/2} ||U|| ||f||`. So
  `||Phi|| <= ||U||` (l. 118) and (d) (l. 133) fail. (c) survives. Convolution with the analytic part of rho is an extension of norm at most 1/2.
- **C3. Targets of cotype 2, or of finite cotype.** *Stops at l. 115,* for the same reason. A target in which the argument works contains the spaces X_{m,N} with uniform constants, so it contains l^∞_N uniformly
  (comment 4, l. 174) and has no finite cotype. Example: `N^{-1/p} S_p`, `2 <= p < ∞`, loses the factor `N^{1/p}` in the sup bound, and `N > 4^n/n`. Bourgain's theorem applies to these targets, and the example does not.
- **C4. Operators of rank r, constant `C log r`** (Acta paper, Corollary 2.6). No line fails, and the numbers agree: `u_n^0` has rank at most `3^n` and norm at most `5 L_n^{1/2}` on A, so the known bound is `C L_n^{1/2} n`. The lower bound `(n^{1/4} - 8)/6` is smaller.
- **C5. 2-summing operators, constant `C ||T|| log(π_2(T)/||T||)`** (Acta paper, Theorem 2.5). A sharper test than the rank. Lemma A and the coefficients of rho give `||u_n^0(f)||^2 <= 4 L_n e^{n^{1/2}/2} ||f||_2^2` on A,
  so `π_2(u_n^0) <= 2 L_n^{1/2} e^{n^{1/2}/4}`, and the known bound is `C L_n^{1/2} n^{1/2}`. A lower bound of larger order would be a contradiction. The claimed lower bound is about `n^{1/4}/6`. No line fails.
- **C6. Completely bounded maps.** *Stops at l. 103-104,* the use of Lemma A in Step 1. Lemma A has no version with matrix weights: for `c_s = conj(g_s g_s^*)` the left side is at least `m/N = n` (test with the
  maximally entangled vector), while the right side stays about `L_n`. So `||u_n||_cb` can grow, and it must grow, because completely bounded maps extend. u is bounded and not completely bounded (comment 5, l. 176).
- **C7. Pisier's homomorphism (1997), and weakly compact homomorphisms** (these are 1-summing: Blower's thesis, Chapter 4, Corollary 4). They extend, by Corollary 5 and because 2-summing maps extend.
  This says nothing about u_n, which is not multiplicative (l. 44).
- **C8. A replaced by the functions with even frequencies only,** which are complemented in C(T) by averaging, and the frequencies `-4^j` replaced by odd ones, for example `-3^j`. *Stops at (2.5), l. 137:* Paley's inequality
  fails for the annihilator. The measure `(delta_1 - delta_{-1})/2` annihilates the space, and all its odd coefficients are 1. All operators on this space extend. So the proof really uses `H^1_0`, that is, the disc algebra.
- **C9. A replaced by C(T).** *Stops at l. 102:* the coefficients at `-4^j` enter. The function F shows `||u_n^0|| >= n^{1/4}/(2e^{1/2})` on C(T). This is consistent: the natural extension is large.
- **C10. Simultaneous extension** (Pisier, Interpolation II, main theorem). An operator on H^1 with an extension `L^1 -> L^1` of norm C_1 and an extension `L^∞ -> L^∞` of norm C_∞ has one extension with both norms at most `C C_1` and
  `C C_∞`. No line fails, because the theorem gives no small L^2 bound here: for `f -> rho*f`, averaging over rotations shows C_1 = C_∞, both are the smallest norm of a measure mu with `muhat(k) = rhohat(k)` for all `k >= 0`.
  The spaces X_{m,N} need an L^2 bound of order `n^{-1/2}`. The same theorem for the pair (L^2, L^∞), with only a bound on H^2, would contradict the claim. Section 3.2 shows directly that it is false.

### 3.4 The other statements

18. **Proposition 3 (l. 222-255). OK.** (1) <=> (2): the restriction map is onto, open mapping theorem. (2) <=> (3): duality `(E ⊗_π S_1)^* = B(E, B(l^2))` and Hahn-Banach. (2) <=> (4): `A^* = (L^1/H^1_0) ⊕_1 M_s(T)`;
    if V(s) lifts an element of `L^1/H^1_0`, then V(s) differs from an L^1 function by an element of `H^1_0`, so it is in L^1. (2) <=> (5): the definition of MAX and the
    Arveson-Wittstock-Paulsen theorem. The remark on completely bounded maps (l. 257) is correct.
19. **Corollary 2 (i), (ii), (iii). OK.** Direct from Theorem 1 and Proposition 3.
20. **Corollary 2 (iv), dual Banach lattice. OK.** Steps (b)-(e) use only (2.3), and (2.3) holds for `X_{m,N}` with constant 1. The l^∞-sum is the dual of the l^1-sum of the dual lattices.
21. **Corollary 2 (v), dyadic BMO (l. 186-213). OK; one clarification (fix 4).** I recomputed `||j(x)||^2 <= max|x_s|^2 + N^{-1} sum|x_s|^2` (the levels `i > i_0` give at most `(n/m) sum|x_s|^2 = N^{-1} sum|x_s|^2`),
    `E(j(x)) = x`, `|E(b)_s| <= ||b||` (an average with weights `m|J|/n` of total mass 1), and `sum_s |E(b)_s|^2 <= (m/n) ||b||^2 = N ||b||^2`. The transplantation to
    disjoint intervals and the restriction of Haar coefficients are contractions. Lemma A is not needed here.
22. **Corollary 2 (vi), compact operators. OK.** `||W|| >= 2^{-k} b_{n_k} >= 2^k` for all k. The partial sums have finite rank.
23. **Corollary 2 (vii), H^∞. OK.** The formula and Step 1 hold for f in H^∞. An extension to L^∞(T) restricts to an extension of u to C(T).
24. **Theorem 4 (l. 265-289). OK.** `delta(1) = 0`; `delta(g^n) = n delta(g) pi_2(g^{n-1})` by (a) and (b); `delta(g) = delta(e^g) pi_2(e^{-g})`. For real b with `||b||_∞ <= 1/2` and `g = 2P_+b - bhat(0)`: `Re g = b`,
    `||e^{±g}||_∞ <= e^{1/2}`, `delta(P_+ b) = delta(g)/2`. So `||delta(P_+ b)|| <= e ||delta|| ||pi_2|| ||b||_∞` for real b, and 2e for complex b.
25. **Corollary 5 (l. 291-305). OK; one sentence is missing for Pisier's operators (fix 3).** `T^n = [[X^n, nYZ^{n-1}],[0, Z^n]]`, and `f(X)Y = Yf(Z)` gives (b). The calculi of S and S^* extend to C(T) with norm 1.
26. **Section 3, comments 1-6. OK.** The complementation constant `(2L_n)^{1/2}`, the bounds 4 and 1 for the two separate extensions, the rank bound `3^n`, and the isometric copy of l^∞_N are correct.
27. **Section 6, item 4 (l. 318-331). OK.** `||w_0(x)||^2 <= (n/m) sum|x_s|^2 = N^{-1} sum|x_s|^2` and `||w_1(x)|| <= max|x_s|`. So the extension has norm at most 5.
28. **Section 7, growth in the rank (l. 341-342). OK.** `log r <= n log 3` gives `c (log r)^{1/4} (log log r)^{-1/2}`. It is not claimed to be optimal.
29. **Section 8, literature. The statements that I could check are correct.** The gap named there is real and larger than stated (Section 5, fix 1).

## 4. Computations

The proof uses no computation. All scripts are my own except the first. They ran on one core.

- **`sanity_check.py` of the constructor** (rerun, `out_constructor_sanity.txt`). The output is identical to `sanity_check_output.txt`.
- **`check_lemmaB_exact.py`** (exact arithmetic, all coefficients of rho, n = 1..9, bases 4 and 3). All assertions of Lemma B hold. `max_{k>=0} |rhohat(k)| = sqrt(2) kappa^2/4` for n >= 2.
  `||rho||_1`, computed numerically, lies between 1.00 and 1.56.
- **`check_lemmaA.py`** (best constant in (2.1)). All 2^m subsets for m <= 18: between 1.36 and 2.10. Search for the worst subset, n = 16: 3.21, 3.41, 3.65, 3.68, 3.65 for N = 15, 30, 60, 120, 240, so no growth in N.
  For N = 30 it grows from 2.46 (n = 2) to 5.44 (n = 512), not faster than `1 + log n`. The proved constant `L_n` is 134 to 223, far above.
- **`check_step2.py`** (Step 2 for random extensions `U = u_n^0 + sum_k fhat(-k) B_k` that are not rotation invariant, n = 2, 3). All identities of (a)-(d) and of the second version in Section 3.2 hold with error below 2·10^{-14}, with the signs
  and the pairing of the text. All inequalities hold.
- **`check_operator.py`** (norm of `u_n^0` on A, n = 2..5, with random, lacunary, Blaschke and exponential test functions and an ascent method). The largest values of `||u_n^0(f)||/||f||` found are 0.57, 0.37, 0.34, 0.30.
  The proved bound `(16.25 L_n)^{1/2}` is 46.7 to 49.2.
- **`check_paley.py`** (constant in (2.5) for h with equal coefficients at `4^j`, `j <= n`, by linear programming). The constant must be at least 1.00 (n = 1), 1.13 (n = 2), 1.19 (n = 3). The text uses 2.
- **`check_extension_dual.py`** (lower bound by duality for all extensions of `f -> rho*f` into the spaces X, base 3, n = 2, 3, 4). The lower bounds are only 0.82 to 0.92 times the upper bound for the norm on A. As expected, small n shows nothing.
- **`check_small_analogue.py`, `verify_small_analogue.py`** (search for an operator `w : A -> X` that depends only on the frequencies 0..D, such that every extension to C(T) has a larger norm; X = C^M with the norm
  `max(max|x_s|, N^{-1/2}|x|_2)`). D = 12, M/N = 2.25 (for instance M = 18, N = 8): factor at least **1.0145**. D = 24, M/N = 6.25 (M = 25, N = 4): factor at least **1.0684**.
  The second script checks explicit certificates with error bounds. They are valid up to rounding.

**What the numbers do not show.** (2.2) is larger than 0 only for n > 4096 = 8^4. With the constants of the text the extension constant of `u_n` is larger than 1 only for n above 2.5·10^11. A direct numerical
confirmation of the growth is not possible. The small analogue concerns the target X, not B(l^2).

## 5. Literature check

**Result: I found no earlier answer to the question, positive or negative.** This is not a proof of novelty.

*Read at the relevant places*

- J. Bourgain, Acta Math. 152 (1984), 1-48: Section 2 with Remarks (1)-(4), and Section 6. Remark (2) on p. 30 says that the constant `C log n` for rank n operators is sharp. The reason is the
  spaces of polynomials of degree n, not B(l^2). Section 6, Remark (2): `A ⊗_π A` is closed in `C ⊗_π C`. This is a positive case, and Corollary 2 (i) shows the contrast.
- J. Bourgain, *New Banach space properties of certain spaces of analytic functions*, Proc. ICM Warszawa 1983, vol. 2, 945-951 (read completely): the same positive results. B(l^2) is not mentioned.
- M. Déchamps-Gondim, *Analyse harmonique, analyse complexe et géométrie des espaces de Banach (d'après Jean Bourgain)*, Sém. Bourbaki 623 (1983/84): Section 1 read, the rest by keywords. B(l^2) is not mentioned.
- G. Pisier, *A simple proof of a theorem of Jean Bourgain*, Michigan Math. J. 39 (1992) (arXiv math/9201228); *Interpolation between H^p spaces and non-commutative generalizations* I and II (arXiv math/9201229, math/9212204);
  *Factorization of operator valued analytic functions*, Adv. Math. 93 (1992) (local text in `lit/refs/X2/src/c1/txt/`; introduction and list of open problems read, the rest by keywords). I found no statement on operators from A into B(l^2).
- G. Pisier, *A polynomially bounded operator on Hilbert space which is not similar to a contraction*, J. Amer. Math. Soc. 10 (1997) (arXiv math/9602207). It cites the Acta paper only for another theorem. Nothing on bounded extension to C(T).
- D. P. Blecher, C. Le Merdy, *On quotients of function algebras and operator algebra structures on l_p*, J. Operator Theory 34 (1995), 315-346: Section 5 and the open questions. It studies operator space structures between MIN and MAX on A(D)
  as an approach to the similarity problem. I found no comparison of MAX(A(D)) with MAX(C(T)).
- U. Haagerup, G. Pisier, Canad. J. Math. 41 (1989), Corollary 2.9: operators *into* H^∞. Another question.
- O. Kouba, *H^1-projective Banach spaces* (arXiv math/0401336). With H^1 in place of A the question has an easy negative answer: Paley's map `H^1 -> l^2` does not extend to L^1. This does not settle A, because all operators `A -> l^2` extend.
- G. Blower, *A topic in functional analysis* (thesis, Oxford 1989), Chapter 4: weakly compact homomorphisms from A into B(l^2) are compact and 1-summing. The introduction notes that homomorphisms on A need not extend to
  *homomorphisms* on C(T). I found nothing on bounded linear extensions of general operators into B(l^2).

*Searched by keywords only:* Kislyakov's survey (Algebra i Analiz 3:4, 1991); Paulsen, *The maximal operator space of a normed space* (1996); Oikhberg, *Subspaces of maximal operator spaces* (2004); Pisier, *The similarity
degree of an operator algebra* and his ICM 1998 survey; Badea-Paulsen (arXiv math/0501150). Nothing on the question.

*Databases:* zbMATH Open (95 queries, 376 records looked through by title, the closest ones by review; with author queries for Bourgain, Kislyakov, Pisier, Haagerup, Le Merdy, Xu, Junge, Oikhberg, Paulsen, Pełczyński and others);
the 135 papers that cite the Acta paper according to OpenAlex, by title, and by abstract where there is one (83); the public AI repository AIRR. For Xu, Junge and Le Merdy I found interpolation and factorisation results, and nothing on extension from A to C(T).

*Not read, although an answer or a remark could be there*

- G. Pisier, *Similarity Problems and Completely Bounded Maps*, Lecture Notes in Math. 1618, especially chapters 8 and 9. Only the table of contents was visible.
- J. Bourgain, *Some consequences of Pisier's approach to interpolation*, Israel J. Math. 77 (1992), 165-185. Here the author of the question returns to the same circle of ideas. I saw only the list of references. `CONSTRUCTOR.md` does not mention this paper.
- G. Pisier, *Factorization of Linear Operators and Geometry of Banach Spaces*, CBMS 60 (1986).
- J. Bourgain, *On the similarity problem for polynomially bounded operators on Hilbert space*, Israel J. Math. 54 (1986): abstract, introduction and the start of Section 2 only.
- J. Bourgain, *Bilinear forms on H^∞ and bounded bianalytic functions*, Trans. Amer. Math. Soc. 286 (1984): review only.
- Surveys and books: P. Wojtaszczyk, *Banach Spaces for Analysts* (1991), Chapter III.I; M. Zippin, *Extension of bounded linear operators*, Handbook of the Geometry of Banach Spaces 2 (2003) (review only);
  G. Pisier, *Introduction to Operator Space Theory* (2003), chapters 27 and 28 (contents only). MathSciNet was not available.

*A wrong statement to guard against.* Automatic search summaries told me several times that Pisier's theorem of 1997 answers the question. It does not. His homomorphism is bounded and not completely bounded, but it has a bounded linear
extension to C(T) (Corollary 5). The operator of Theorem 1 has none, and it is not a homomorphism.

## 6. Required fixes

Before any public statement:

1. **Section 8 and the status line.** Say "we found no earlier answer" and name the unread sources: Lecture Notes in Math. 1618, CBMS 60, Bourgain's papers in Israel J. Math. 54 (1986) and 77 (1992) and in
   Trans. Amer. Math. Soc. 286 (1984). The paper of 1992 is missing in the present list. If somebody has library access, chapters 8 and 9 of LNM 1618 and the paper of 1992 should be read first. Replace "Not yet audited".
2. **Scope.** Say that only X = B(l^2, l^2) is settled and that nothing follows for the similarity problem or for the functional calculus of polynomially bounded operators. Add the sentence on Pisier 1997 (Section 7).

In the file:

3. **Corollary 5 (l. 291-305).** Pisier's operator is `[[tS, Gamma],[0, S]]` on `H^2(H)^* ⊕ H^2(H)`, where tS is the transpose. Add one sentence: under the linear isometric identification of `H^2(H)^*` with `H^2(H)` by the bilinear pairing,
   tS becomes S^*, so the corollary applies.
4. **Corollary 2 (v) (l. 186-187).** Say that BMO is taken modulo constants, and that dyadic BMO is the dual of dyadic H^1 up to an equivalent norm, not isometrically. The proof does not change.

Optional:

5. Step 2 (c) can be shortened: use (2.4) for the single functions `z^{-4^j}` and drop F (item 13). Then (2.2) becomes `||U|| >= (n^{1/4} - 8)/3`.
6. The core without matrices (Section 3.2) is worth adding as an explanation. It is five lines long and shows where the obstruction comes from.

## 7. What may be stated in public

| Statement | In public? |
|---|---|
| Theorem 1 | Yes, with the text below |
| Corollary 2 (i)-(iv), (vi), (vii); Proposition 3 | Yes, as consequences. Proposition 3 is standard duality and should be called so |
| Corollary 2 (v) | Yes, with its proof and fix 4 |
| Theorem 4, Corollary 5 | Only as a remark that Pisier's operators are not counterexamples. The proof is correct. For Pisier's own symbols the result is implicit in his paper (l. 307-308); whether the general form is known was not checked |
| Growth `c (log r)^{1/4} (log log r)^{-1/2}` for rank r | Only with "not optimised" |
| "Solves the extension problem for the disc algebra", "first", "optimal", anything on the similarity problem | No |

**The exact public sentence that I accept:**

> There is a bounded linear operator from the disc algebra A(D) into B(l^2) which has no bounded linear extension to C(T). This gives a negative answer to the case X = B(l^2, l^2) of the question in Remark (4), Section 2 (p. 30) of
> J. Bourgain, "New Banach space properties of the disc algebra and H^∞", Acta Math. 152 (1984), 1-48; the general problem, to describe all spaces X for which every operator from A(D) into X extends to C(T), remains open. The proof has
> been checked internally but not refereed. We found no earlier answer, but we could not consult all relevant sources, for example Pisier's Lecture Notes in Math. 1618 and Bourgain's paper in Israel J. Math. 77 (1992).

To be added where there is room:

> This is different from Pisier's theorem of 1997. His homomorphism from A(D) into B(H) is bounded and not completely bounded, but it does have a bounded linear extension to C(T).

If only one line fits:

> The answer is no for X = B(l^2, l^2): some bounded operator from the disc algebra into B(l^2) has no bounded extension to C(T) (proof checked internally, not refereed; literature check incomplete).

## 8. Verdict

**VALID WITH MINOR FIXES** (fixes 1-4 of Section 6). Theorem 1 is proved, and it answers the question on the sheet in the negative. The three most serious issues are those of Section 0: the incomplete literature check, the limited scope
together with the possible confusion with Pisier 1997, and the fact that no computation can confirm the growth, so that everything rests on the written proof.
