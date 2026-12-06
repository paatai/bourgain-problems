# monotone-pnt: LOCKED NOTE (coordinator, 2026-12-05 12:30 PT). Workers: do not edit; write your own files.

## 1. Problem (citation)
J. Bourgain, "Monotone Boolean functions capture their primes", J. Anal. Math. 124 (2014) 297-307
(arXiv:1211.6760 v1, which has a weaker constant). Identify 0 <= x < 2^n with its binary digit vector
(x_0 least significant). Theorem 1 (journal): for monotone f on {0,1}^n cap [x_0 = 1] with E[f] > c > 0,
  sum_{0<x<2^n} Lambda(x) f(x) > 2(1 - o(1)) 2^n E[f],
where E is the mean over the FULL cube (f extended by 0 to even x). p. 298 (verbatim): "As pointed out earlier,
(1.1) is only a lower bound and does not provide an asymptotic formula. It is, in fact, not obvious that one should
expect an asymptotic formula in this generality, and we leave this as an interesting open problem."
Openness: targets/monotone-pnt/STATUS.md (no proof/disproof through Dec 2026).

## 2. Target theorem (CONJECTURE until audited)
Theorem A. For every monotone f:{0,1}^n -> {0,1} supported on [x_0 = 1], with mu = 2^{-n}|f^{-1}(1)| and total
influence I(f) <= sqrt n,
  | sum_{0<x<2^n} Lambda(x) f(x) - 2^{n+1} mu | << 2^n ( sqrt(I(f)) n^{-2/7} log n + mu sqrt(log n / n)
                                                          + I(f)/n + 1/n )  <<  2^n n^{-1/28} log n,
uniformly in f, no density hypothesis. Corollaries: general monotone f via f * x_0; ratio -> 1 when
mu >= n^{-1/14}(log n)^C (via the level-1 inequality); counting primes instead of Lambda.
(Exponents/terms above are the deep-status worker's proposal; the constructor must derive the exact error term.)

## 3. Inputs (state each with exact hypotheses in any proof)
(A) Bourgain's Prop. 2 (arXiv (2.4)): for n_0 < n^{4/7}(log n)^{-2} and n large,
    sum_{|S| <= n_0, S != {}, {0}} |hat Lambda(S)|^2 < e^{-n^{3/7}}   (Walsh normalization hat g(S) = 2^{-n} sum g w_S,
    w_S = prod_{j in S}(1 - 2x_j)). Only sketched in the paper; a complete proof or a precise reference to a complete
    proof of an equivalent/stronger estimate (e.g. Bourgain, "Prescribing the binary digits of primes I/II",
    Israel J. Math. 194 (2013), 206 (2015)) must be identified. Any result inherits this dependence; say so.
(B) PNT in the form hat Lambda({}) = 1 + O(e^{-c sqrt n}), hat Lambda({0}) = -hat Lambda({}) + O(n 2^{-n}).
(C) Pair sieve: sum_{j != k} sum_{z < 2^n} Lambda(z) Lambda(z + 2^k - 2^j) << n^2 2^n. CAUTION: the per-pair bound
    (arXiv (3.4)) "<< N uniformly" is false as stated (singular series S(2^k - 2^j) unbounded); the summed bound
    needs a Romanoff-type average of the singular series. Prove it or cite precisely.
(D) Bshouty-Tamon: sum_{|S| > m} hat f(S)^2 <= I(f)/(4m), I(f) <= sqrt n for monotone f.
(E) Hoeffding: #{x < 2^n : |x| > n/2 + t} <= 2^n e^{-2t^2/n}; Lambda <= n log 2 on [0, 2^n).

## 4. Mechanism (load-bearing steps; each must be proved in full)
Shadows: D g(y) = sum_{j: y_j = 0} g(y + 2^j) (Bourgain's tilde Lambda), U g(y) = sum_{j: y_j = 1} g(y - 2^j).
S1 Lower comparison (Bourgain (1.5)): <D Lambda, f> <= 2^{-n} sum_x Lambda(x) |x| f(x)  (monotone f).
S2 Reverse comparison (new): <U Lambda, f> >= 2^{-n} sum_x Lambda(x) (n - |x|) f(x)  (monotone f, Lambda >= 0).
S3 Exact Walsh identities for hat(D g)(S), hat(U g)(S); level-<=2 table using (A),(B).
S4 Splitting at level m = K sqrt n with (C),(D): <U Lambda, f> = (n-1) mu - sum_{j>=1} hat f({j}) + O(K^{-1/2} n),
   and the D-analogue (Bourgain (3.17)-(3.18)). Check K sqrt n + 1 <= n_0 (borderline: choose K accordingly).
S5 Hoeffding split of S2 at t = sqrt(n log n): (n/2 - t) <Lambda, f> <= <U Lambda, f> + O(1), giving the upper bound.
S6 Equivalent reflection route x -> 2^n - x on odd x (swaps up/down-sets of the odd subcube). NOT x -> 2^n - 1 - x
   verbatim (breaks parity/monotonicity in x_0).

## 5. Case split / extensions (secondary)
- General monotone f (not supported on [x_0 = 1]); f depending on x_0 or not.
- Unate functions (mixed shadows); functions with k alternations (Markov decomposition) -> circuits with few
  negations. Only after Theorem A is solid.

## 6. Forbidden / false routes
- Direct L^2 pairing <Lambda, f> via Parseval: fails (||Lambda||_2 ~ sqrt n); the shadow is essential.
- Using (3.4) per pair uniformly (false); using Prop. 2 beyond level n_0.
- Claiming novelty of the sharp LOWER bound (already in the journal version).

## 7. Claim ledger (update only in your own role files; coordinator copies verdicts here at audit time)
- Theorem A: CONJECTURE (desk-checked by deep-status worker; numerics n = 18, 22 consistent).
