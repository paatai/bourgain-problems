# P027: extension of operators from the disc algebra into B(l^2)

Constructor file. The status line is the current one.

**STATUS: SOLVED CLAIM (negative answer for the target `X = B(l^2, l^2)` only). There is a bounded operator `u : A(D) -> B(l^2)` which has
no extension to a bounded operator `C(T) -> B(l^2)`. Full proof in Section 2 (one page, elementary). Hostile audit of 22 December 2026
(`AUDIT.md`): VALID WITH MINOR FIXES, no error in the proof of Theorem 1. Blind reconstruction (`BLIND.md`): RECONSTRUCTED. We found no
earlier answer, but the literature check is incomplete (Section 8). Not refereed, not checked by a human.**

This is the audited text (copy of the audited version: `audit/CONSTRUCTOR_reviewed_45c361fa.md`) with fixes 1 to 4 of `AUDIT.md`, Section 6. The proof of
Theorem 1 is unchanged. The paper `papers/p027-disc-algebra-operators-into-b-l2.tex` has a revised proof with a better bound: for every `d >= 3` an operator `A(D) -> M_d` of
norm at most 1 whose extensions have norm at least `c (log d)^{1/2} (log log d)^{-3/2}`. The changes are listed in `CHANGES-SINCE-AUDIT.md`.

Contents: 1 statement; 2 the counterexample; 3 comments on the proof; 4 equivalent forms and consequences; 5 a positive result
(Foguel--Hankel operators do extend); 6 what failed; 7 what this does and does not settle; 8 literature check; 9 reasons to doubt.

## 1. The statement attacked

Notation. `T` is the unit circle with normalised Lebesgue measure `m_T`, `C = C(T)`, and `A = A(D)` is the closed span of
`1, z, z^2, ...` in `C`. `fhat(k)` are Fourier coefficients. `H^1_0 = {h in L^1(T) : hhat(k) = 0 for all k <= 0}`. "Operator" means
bounded linear operator. For a matrix, `||.||` is the operator norm between Euclidean spaces.

> **Question (P027).** Does every operator `u : A -> B(l^2)` have an extension to an operator `U : C -> B(l^2)`?

Source. J. Bourgain, *New Banach space properties of the disc algebra and H^infinity*, Acta Math. 152 (1984), 1--48, Section 2,
Remark (4): "It should be mostly interesting to determine for what spaces X it is true that any operator from A into X can be
extended to C(Pi). This property is obviously true for X = l^infinity and, by our results, if X has a finite cotype (the extreme
case in the other sense). The case X = B(l^2, l^2) is unsettled and a positive solution will have applications in operator theory."
This is the question of the sheet `problems/p027-operators-b-l2-extend-c-t/problem.tex`, with "extend" in the bounded sense.

Scope. Only the case `X = B(l^2, l^2)` is treated. The general problem of the remark, to determine all `X` for which every operator from `A` into `X` extends,
stays open. Nothing follows for the similarity problem or for the functional calculus of polynomially bounded operators. Theorem 1 is different from Pisier's theorem of 1997:
his homomorphism from `A(D)` into `B(H)` is bounded and not completely bounded, but it does have a bounded linear extension to `C(T)` (Section 5).

## 2. The counterexample

> **Theorem 1.** There is a bounded linear operator `u : A(D) -> B(l^2)` which has no bounded linear extension
> `C(T) -> B(l^2)`. More precisely, there are an absolute constant `c > 0` and, for every `n >= 1`, an operator `u_n` from `A(D)` into
> a space of matrices `B(C^N, C^m)` (`N`, `m` depending on `n`) with `||u_n|| <= 1` such that every bounded linear extension
> `U : C(T) -> B(C^N, C^m)` of `u_n` satisfies `||U|| >= c n^{1/4} (1 + log n)^{-1/2} - 2`.

*Idea.* Multiply the rows of a fixed `m x N` matrix `G` with unit rows by the numbers `(rho*f)(s)`. The norm of the result is, up to a factor
`(1 + log n)^{1/2}`, the maximum of the sup norm of these numbers and of `N^{-1/2}` times their `l^2` norm. For `f` in `A` both are bounded, because
`||rho||_1 <= 4` and the coefficients `rhohat(k)`, `k >= 0`, are small. An extension to `C(T)` must respect both bounds for all `f` in `C(T)`. By the F. and M. Riesz
theorem and Paley's inequality it must keep most of the coefficients `rhohat(-4^j) = kappa`, and these are too large for the `l^2` bound.

**The operator.** Fix `n >= 1` and put `kappa = n^{-1/4}`. Let `x` be the variable on the circle, `z = e^{ix}`, and

    g_1 = prod_{j=1}^n (1 + kappa cos(4^j x)),    g_2 = prod_{j=1}^n (1 + kappa sin(4^j x)),    rho = g_1 - i g_2 - (1 - i).

Let `D = 4 + 4^2 + ... + 4^n`. Choose `N` so large that Lemma A below applies and `nN > 2D`, put `m = nN`, and let `S` be the group of
`m`-th roots of unity, `|S| = m`. Let `g_s` (`s in S`) be the `m` unit vectors of `C^N` given by Lemma A. Define

    u_n^0 : C(T) -> B(C^N, C^S),     (u_n^0(f) h)_s = (rho * f)(s) <h, g_s>       (h in C^N, s in S).

So `u_n^0(f)` is the fixed `m x N` matrix `G` with rows `g_s`, its `s`-th row multiplied by the number `(rho*f)(s)`.
Up to normalisation `u_n` is the restriction of `u_n^0` to `A`.

**Lemma A (a matrix with flat rows).** Let `L_n = 16 log(2en) + 96`. For every `n >= 1` and all `N >= N_0(n)` there are
unit vectors `g_1, ..., g_m` in `C^N`, `m = nN`, with

    sum_s c_s |<h, g_s>|^2 <= L_n ( max_s c_s + (1/N) sum_s c_s ) |h|^2      for all c_s >= 0 and h in C^N.

*Proof.* Let `gamma_1, ..., gamma_m` be independent random vectors in `C^N` with independent standard complex Gaussian coordinates
(`E|gamma_{s,a}|^2 = 1`). For a unit vector `h`, `<h, gamma_s>` is a standard complex Gaussian, so `|<h,gamma_s>|^2` is exponentially
distributed with mean 1 and `E exp(|<h,gamma_s>|^2/2) = 2`. By independence and Markov's inequality, for `F` in `{1,...,m}` with
`|F| = k` and `lambda > 0`,

    P( sum_{s in F} |<h,gamma_s>|^2 >= lambda ) <= 2^k e^{-lambda/2}.

Let `Net` be a `1/4`-net of the unit sphere of `C^N = R^{2N}` with at most `9^{2N} = 81^N` elements. If a linear map `B` satisfies
`|Bh|^2 <= lambda` for `h` in `Net`, then `||B|| <= lambda^{1/2} + ||B||/4`, so `||B||^2 <= 2 lambda`. Put
`lambda_k = 2k log(2em/k) + 12N`. Since there are at most `(em/k)^k` sets `F` with `|F| = k`,

    P( there are F with |F| = k and h in Net with sum_{s in F} |<h,gamma_s>|^2 >= lambda_k )
        <= (em/k)^k 81^N 2^k (2em/k)^{-k} e^{-6N} = (81 e^{-6})^N <= e^{-N}.

The sum over `k = 1, ..., m` is at most `nN e^{-N}`, which is `< 1/2` for `N >= N_0(n)`. Next,
`P(|gamma_s|^2 < N/4) <= e^{3N/4} E e^{-3|gamma_s|^2} = (e^{3/4}/4)^N <= (0.53)^N`, so the probability that this happens for some `s` is
at most `nN (0.53)^N < 1/2` for `N >= N_0(n)`. Hence there is an outcome for which `|gamma_s|^2 >= N/4` for all `s` and
`sum_{s in F} |<h,gamma_s>|^2 <= 2 lambda_{|F|}` for all nonempty `F` and all unit vectors `h`. Put `g_s = gamma_s/|gamma_s|`. Then for
`|F| = k` and `|h| = 1`

    sum_{s in F} |<h,g_s>|^2 <= (4/N) 2 lambda_k = 16 (k/N) log(2em/k) + 96.

The function `k -> k log(2em/k)` is increasing on `(0, 2m]`. So for `k <= N` we have `k log(2em/k) <= N log(2em/N) = N log(2en)`, and for
`k >= N` we have `log(2em/k) <= log(2en)`. In both cases `(k/N) log(2em/k) <= (1 + k/N) log(2en)`. So

    sum_{s in F} |<h,g_s>|^2 <= L_n (1 + |F|/N) |h|^2        for all F and all h in C^N.                         (2.1)

Finally let `c_s >= 0`; by homogeneity assume `max c_s = 1`. Put `F_t = {s : c_s > t}`. Then `c_s = int_0^1 1[s in F_t] dt`, and (2.1)
gives `sum_s c_s |<h,g_s>|^2 = int_0^1 sum_{s in F_t} |<h,g_s>|^2 dt <= L_n int_0^1 (1 + |F_t|/N) dt |h|^2
= L_n (1 + (1/N) sum_s c_s) |h|^2`. []

**Lemma B (the kernel).** `rho` is a trigonometric polynomial of degree at most `D` with

    ||rho||_1 <= 4,    rhohat(4^j) = 0 and rhohat(-4^j) = kappa (j = 1,...,n),    |rhohat(k)| <= kappa^2/2 for every k >= 0.

*Proof.* An integer has at most one representation `k = sum_{j=1}^n e_j 4^j` with `e_j in {-1,0,1}`: if `sum_j d_j 4^j = 0` with
`|d_j| <= 2` and `J` is the largest index with `d_J != 0`, then `4^J <= sum_{j<J} 2 * 4^j < 4^J`, a contradiction. Expanding the products
and using `cos y = (e^{iy} + e^{-iy})/2`, `sin y = -(i/2) e^{iy} + (i/2) e^{-iy}` we get, for `k = sum e_j 4^j`,

    g_1hat(k) = prod_{e_j != 0} (kappa/2),        g_2hat(k) = prod_{e_j != 0} (-i e_j kappa/2),

and both coefficients vanish if `k` is not of this form. The functions `g_1, g_2` are nonnegative with mean 1, so
`||rho||_1 <= 1 + 1 + |1 - i| <= 4`. Also `rhohat(0) = 1 - i - (1 - i) = 0`. For `k = 4^j`:
`rhohat(k) = kappa/2 - i(-i kappa/2) = 0`. For `k = -4^j`: `rhohat(k) = kappa/2 - i(i kappa/2) = kappa`. If `k = sum e_j 4^j` with at
least two nonzero `e_j`, then `|rhohat(k)| <= 2 (kappa/2)^2 = kappa^2/2`. For all other `k`, `rhohat(k) = 0`. []

**Step 1: `||u_n^0(f)|| <= 5 L_n^{1/2} ||f||_infinity` for `f` in `A`.** Let `f in A`, `||f||_infinity <= 1`. Then
`|(rho*f)(s)| <= ||rho||_1 <= 4`. The function `rho * f` is a trigonometric polynomial of degree at most `D`, so `|rho*f|^2` has degree at
most `2D < m` and `(1/m) sum_{s in S} |(rho*f)(s)|^2 = ||rho*f||_2^2`. Since `fhat(k) = 0` for `k < 0`, Lemma B gives
`||rho*f||_2 <= (kappa^2/2) ||f||_2 <= kappa^2/2`. So `(1/N) sum_s |(rho*f)(s)|^2 = n ||rho*f||_2^2 <= n kappa^4/4 = 1/4`. By Lemma A
with `c_s = |(rho*f)(s)|^2`, `||u_n^0(f)||^2 = sup_{|h| <= 1} sum_s c_s |<h,g_s>|^2 <= L_n (16 + 1/4)`.

**Step 2: every extension is large.** Let `U : C(T) -> B(C^N, C^S)` be a bounded linear map with `U(f) = u_n^0(f)` for all `f` in `A`. We show

    ||U|| >= (n^{1/4} - 8)/6.                                                                         (2.2)

(a) *A projection.* For `b in B(C^N, C^S)` put `E(b)_s = (b g_s)_s`, the `s`-th coordinate of the vector `b g_s`. This is linear in
`b`. Since `|g_s| = 1`, `|E(b)_s| <= |b^* e_s| <= ||b||`, where `e_s` is the `s`-th unit vector of `C^S`, and
`sum_s |E(b)_s|^2 <= sum_s |b^* e_s|^2 = ||b||_{HS}^2 <= N ||b||^2`, because `b` is defined on an `N`-dimensional space. For
`f in A`, `E(u_n^0(f))_s = (rho*f)(s) <g_s, g_s> = (rho*f)(s)`. Let `V = E o U : C(T) -> C^S`. So

    |V(f)_s| <= ||U|| ||f||_infinity,    sum_s |V(f)_s|^2 <= N ||U||^2 ||f||_infinity^2   (f in C(T)),    V(f)_s = (rho*f)(s)  (f in A).   (2.3)

(b) *Averaging.* For `t in S` let `(R_t f)(z) = f(tz)`. Define the linear functional
`Phi(f) = (1/m) sum_{t in S} V(R_{1/t} f)_t` on `C(T)`. By (2.3), `|Phi(f)| <= ||U|| ||f||_infinity`. If `f in A`, then `R_{1/t} f in A` and
`V(R_{1/t} f)_t = (rho * R_{1/t} f)(t) = (rho*f)(1)`, so `Phi(f) = (rho*f)(1)` for `f in A`. For `f in C(T)` and `s in S`, substituting
`t = sr`, `Phi(R_s f) = (1/m) sum_{r in S} V(R_{1/r} f)_{sr}`, so by the triangle inequality in `l^2(S)` and (2.3)

    sum_{s in S} |Phi(R_s f)|^2 <= N ||U||^2 ||f||_infinity^2      (f in C(T)).                                    (2.4)

(c) *Upper bound for `Phi(z^{-4^j})`.* Let `F = prod_{j=1}^n (1 + (i/sqrt(n)) cos(4^j x))`. Then
`|F|^2 <= (1 + 1/n)^n <= e`, `Fhat(-4^j) = i/(2 sqrt(n))`, and `F` is a trigonometric polynomial of degree at most `D`. We have
`Phi(R_s F) = sum_k Fhat(k) Phi(z^k) s^k`, and the characters `s -> s^k`, `|k| <= D`, of `S` are different because `2D < m`. So by
orthogonality and (2.4)

    m sum_{j=1}^n (1/(4n)) |Phi(z^{-4^j})|^2 <= sum_s |Phi(R_s F)|^2 <= e N ||U||^2 .

Since `m = nN` this says `( sum_{j=1}^n |Phi(z^{-4^j})|^2 )^{1/2} <= 2 e^{1/2} ||U||`.

(d) *Lower bound for `Phi(z^{-4^j})`.* The functional `f -> Phi(f) - (rho*f)(1)` on `C(T)` has norm at most `||U|| + 4` and vanishes on
`A`. By the F. and M. Riesz theorem it is `f -> int f h dm_T` with `h in H^1_0`, `||h||_1 <= ||U|| + 4`. Evaluating at `z^{-4^j}` and
using Lemma B, `Phi(z^{-4^j}) = kappa + hhat(4^j)`. Paley's inequality, in the form

    ( sum_{j>=1} |hhat(4^j)|^2 )^{1/2} <= 2 ||h||_1      (h in H^1),                                         (2.5)

gives `( sum_{j=1}^n |Phi(z^{-4^j}) - kappa|^2 )^{1/2} <= 2(||U|| + 4)`.

(e) *Conclusion.* By the triangle inequality in `l^2_n`, (c) and (d),
`n^{1/4} = kappa n^{1/2} <= 2 e^{1/2} ||U|| + 2 (||U|| + 4) <= 6 ||U|| + 8`. This is (2.2).

*Proof of (2.5)*, for completeness. Write `h = pq` with `p, q in H^2`, `||p||_2^2 = ||q||_2^2 = ||h||_1` (F. Riesz). Let
`B_j = {l in Z : 4^j/2 <= l <= 4^j}`; these sets are pairwise disjoint. In `hhat(4^j) = sum_{a+b = 4^j} phat(a) qhat(b)` one of `a, b`
belongs to `B_j`, so by Cauchy--Schwarz
`|hhat(4^j)| <= ||p||_2 (sum_{b in B_j} |qhat(b)|^2)^{1/2} + ||q||_2 (sum_{a in B_j} |phat(a)|^2)^{1/2}`. Taking `l^2` norms in `j` gives
(2.5).

**End of the proof of Theorem 1.** Let `u_n = (5 L_n^{1/2})^{-1} u_n^0|_A`. By Step 1, `||u_n|| <= 1`. If `U` extends `u_n`, then
`5 L_n^{1/2} U` extends `u_n^0|_A`, so (2.2) gives `||U|| >= (n^{1/4} - 8)/(30 L_n^{1/2})`, which has the stated form. Now let

    u = (+)_{n >= 1} u_n : A -> (+)_n B(C^{N_n}, C^{m_n})  (l^infinity-sum of blocks)  in  B( (+)_n C^{N_n}, (+)_n C^{m_n} ) = B(l^2, l^2).

This is a bounded operator, `||u|| <= 1`. If `W : C(T) -> B(l^2)` were a bounded extension of `u`, the compression of `W` to the `n`-th block
would be an extension of `u_n` with norm at most `||W||`, so `||W|| >= (n^{1/4} - 8)/(30 L_n^{1/2})` for every `n`. Since
`L_n = 16 log(2en) + 96`, the right-hand side is unbounded, a contradiction. []

## 3. Comments on the proof

1. *Where the obstruction comes from.* Let `X_{m,N} = C^m` with the norm `max( max_s |x_s|, N^{-1/2} (sum_s |x_s|^2)^{1/2} )`. The
   proof has two independent parts.
   - `X_{m,N}`, `m = nN`, is complemented in `B(C^N, C^m)` with constant `(2L_n)^{1/2}`: the embedding `x -> diag(x) G` has norm at
     most `(2L_n)^{1/2}` by Lemma A, and `E` is a left inverse with `||E|| <= 1`.
   - The operators `f -> ((rho*f)(s))_s`, `A -> X_{m,N}`, are bounded by 4 but their extensions `C(T) -> X_{m,N}` have norm at least
     `(n^{1/4} - 8)/6`. As operators into `l^infinity` they extend with norm at most 4 (convolution with `rho`), and as operators into
     `N^{-1/2} l^2` they extend with norm at most 1 (convolution with the Riesz projection of `rho`), but no extension is good for both
     norms.
2. The projection `E` uses the Hilbert--Schmidt norm, that is, the trace on the `N x N` matrices, and only finite dimension of the
   domain. This is the reason for taking `G` with `N` columns and `nN` rows. The factor `log n` in Lemma A comes from the choice of
   rank one blocks and is harmless.
3. The operators `u_n` have rank at most `3^n`, because `rho` has at most `3^n` nonzero coefficients. Bourgain's theorem that rank `r`
   operators on `A` extend with norm `O(log r)` allows growth up to `O(n)`, so there is no conflict.
4. The spaces `X_{m,N}` contain `l^infinity_N` isometrically (vectors supported on `N` coordinates), so they do not have finite cotype
   uniformly. There is no conflict with Bourgain's extension theorem for `X` of finite cotype.
5. `u` is not completely bounded for the operator space structure of `A` in `C(T)`: completely bounded maps extend.
6. No computation enters the proof. Randomness is used only for the existence of `G`.

## 4. Equivalent forms and consequences

**Corollary 2.** (i) The canonical map `A (x)_pi S_1 -> C(T) (x)_pi S_1` (projective tensor products with the trace class) is not an
isomorphic embedding. (ii) There is an operator `v : S_1 -> L^1/H^1_0` which has no lifting `S_1 -> L^1`. (iii) The inclusion
`MAX(A) -> MAX(C(T))` of maximal operator spaces is not a complete isomorphism onto its image. (iv) The dual Banach lattice
`X = ((+)_n X_{m_n,N_n})_infinity` has the property that some operator `A -> X` has no bounded extension `C(T) -> X`.

(v) There is an operator from `A` into dyadic `BMO([0,1])` (functions modulo constants) which has no bounded extension `C(T) -> BMO`. Equivalently, there is an operator
from dyadic `H^1` to `L^1/H^1_0` which does not lift to `L^1`. (Dyadic `BMO` modulo constants is the dual of dyadic `H^1` up to an equivalent norm, not isometrically. Both
statements do not change if a norm is replaced by an equivalent one.)

(vi) There is an operator `u : A -> K(l^2)` into the compact operators, which is a norm limit of finite rank operators and has no bounded extension
`C(T) -> B(l^2)`. (vii) There is an operator `H^infinity -> B(l^2)` which has no bounded extension `L^infinity(T) -> B(l^2)`.

*Proof.* (i)--(iii) follow from Theorem 1 and Proposition 3. For (iv) take the operator `f -> ((rho_n * f)(s))_{s in S_n, n >= 1}`, where
`rho_n, S_n, N_n, m_n = nN_n` are as in Section 2. It is bounded by 4, by Step 1. If `V : C(T) -> X` is an extension, its `n`-th component
satisfies (2.3) with `||V||` in place of `||U||`, and parts (b)--(e) of Step 2 give `||V|| >= (n^{1/4} - 8)/6` for every `n`.

(v) Let `n` and `N` be powers of 2 (with `N` as large as required in Section 2), `m = nN = 2^q`. Write `Delta_l` for the dyadic subintervals of `[0,1]` of length
`2^{-l}`, `h_J` for the `L^2`-normalised Haar functions, and `||b||_{BMO}^2 = sup_I |I|^{-1} sum_{J in I} |<b,h_J>|^2` (`I`, `J` dyadic; here and below `J in I` means that `J` is contained in `I`). For
`J in Delta_{iq}`, `1 <= i <= n`, let `I in Delta_{(i-1)q}` be the interval containing `J`; it has `m` subintervals in `Delta_{iq}`, which we label
by the elements of `S`, and `s_J in S` is the label of `J`. For `x in C^S` put
`j(x) = sum_{i=1}^n sum_{J in Delta_{iq}} |J|^{1/2} x(s_J) h_J`. Let `I in Delta_l`, `(i_0 - 1)q < l <= i_0 q`. The terms with `i = i_0` contribute at
most `|I| max|x_s|^2` to `sum_{J in I} |<j(x),h_J>|^2`. For `i > i_0`, `I` is a union of intervals `I' in Delta_{(i-1)q}`, each of which contributes
`|I'| m^{-1} sum_s |x_s|^2`; so the terms with `i > i_0` contribute at most `n |I| m^{-1} sum_s |x_s|^2 = |I| N^{-1} sum_s |x_s|^2`. (For `l = 0` all
`i >= 1` are of the second kind.) Hence `||j(x)||_{BMO}^2 <= max|x_s|^2 + N^{-1} sum_s |x_s|^2`. In the other direction, for `b in BMO` let
`E(b)_s = (1/n) sum_{i=1}^n m sum_{J in Delta_{iq}, s_J = s} |J|^{1/2} <b,h_J>`. The intervals `J in Delta_{iq}` with `s_J = s` have total length
`1/m`, so this is an average of the numbers `|J|^{-1/2} <b,h_J>` and `E(j(x)) = x`. So `|E(b)_s| <= ||b||_{BMO}`, and by the
Cauchy--Schwarz inequality `N^{-1} sum_s |E(b)_s|^2 <= N^{-1} (m/n) sum_i sum_{J in Delta_{iq}} |<b,h_J>|^2 <= ||b||_{BMO}^2`. Now let
`v_n(f) = j(((rho*f)(s))_s)`, `f in A`. By Step 1, `||v_n(f)||_{BMO}^2 <= 16 + 1/4` for `||f||_infinity <= 1`. If `U : C(T) -> BMO` extends `v_n`, then
`V = E o U` satisfies (2.3), and Step 2 gives `||U|| >= (n^{1/4} - 8)/6`. Finally put copies of the operators `v_n`, `n = 2^a`, on
disjoint dyadic intervals `I_a` of `[0,1]`; the `BMO` norm of a sum of functions `b_a` whose Haar expansions use only `J` contained in `I_a` is at most
`sup_a ||b_a||` for intervals `I` inside some `I_a`, and for larger `I` it is at most `(|I|^{-1} sum_{I_a in I} |I_a| ||b_a||^2)^{1/2} <= sup_a ||b_a||`. So
`f -> sum_a v_{2^a}(f)` (transplanted) is bounded. It has no bounded extension `W`, because keeping only the Haar coefficients with `J` contained in `I_a` is a
contraction on `BMO` and turns `W` into an extension of `v_{2^a}`, so that `||W|| >= (2^{a/4} - 8)/6` for all `a`. The equivalence with the statement on
`H^1` is proved as (2)<=>(4) in Proposition 3, with dyadic `H^1` in place of `S_1`.

(vi) Let `b_n = (n^{1/4} - 8)/(30 L_n^{1/2})`, the lower bound found at the end of Section 2. Choose `n_1 < n_2 < ...` with `b_{n_k} >= 4^k` and let
`u = (+)_k 2^{-k} u_{n_k}`. The partial sums have finite rank and converge to `u` in norm, and the values of `u` are norm limits of finite matrices. An extension
`W : C(T) -> B(l^2)` would give, by compression to the `k`-th block, an extension of `2^{-k} u_{n_k}`, so `||W|| >= 2^{-k} b_{n_k} >= 2^k` for all `k`.

(vii) The formula for `u_n^0(f)` and Step 1 make sense for `f in H^infinity` with the same proof and the same bound. So `u` is the restriction to `A` of a bounded
operator on `H^infinity`. A bounded extension of the latter to `L^infinity(T)`, restricted to `C(T)`, would extend `u`. []

**Proposition 3.** The following are equivalent (so by Theorem 1 all are false).

1. Every operator `u : A -> B(l^2)` extends to an operator `C -> B(l^2)`.
2. There is `K` such that every operator `u : A -> B(l^2)` has an extension `U : C -> B(l^2)` with `||U|| <= K ||u||`.
3. There is `K` such that `||x||_{A (x)_pi S_1} <= K ||x||_{C (x)_pi S_1}` for all `x` in the algebraic tensor product `A (x) S_1`.
4. Every operator `v : S_1 -> L^1/H^1_0` lifts to an operator `V : S_1 -> L^1` (that is, `qV = v` for the quotient map `q`).
5. The inclusion `MAX(A) -> MAX(C)` of maximal operator spaces is a complete isomorphism onto its image.

*Proof.* (1)=>(2). The restriction map `R : B(C, B(l^2)) -> B(A, B(l^2))` is a bounded linear map between Banach spaces, and (1)
says that it is onto. The open mapping theorem gives (2). (2)=>(1) is trivial.

(2)<=>(3). For a Banach space `E`, `(E (x)_pi S_1)^* = B(E, B(l^2))` isometrically, with `<u, e (x) s> = tr(u(e)s)`.
Let `J : A (x)_pi S_1 -> C (x)_pi S_1` be the canonical map; its adjoint is `R`. Assume (2), let `x` be in `A (x) S_1` and
choose `u` with `||u|| = 1` and `<u,x> = ||x||_{A (x)_pi S_1}`. If `U` extends `u` and `||U|| <= K`, then
`||x|| = <U, Jx> <= K ||Jx||`. This is (3). Assume (3) and let `||u|| <= 1`. By (3) the functional `Jx -> <u,x>` is well defined on
`J(A (x) S_1)` and has norm at most `K` there. A Hahn--Banach extension to `C (x)_pi S_1` is an operator `U` with `||U|| <= K`
and `RU = u`.

(2)<=>(4). By the F. and M. Riesz theorem the annihilator of `A` in `M(T) = C^*` (pairing `int f dmu`) is `H^1_0`. So
`A^* = M(T)/H^1_0 = (L^1/H^1_0) (+)_1 M_s(T)`, where `M_s` is the space of singular measures. Operators `u : A -> S_1^*` correspond
isometrically to operators `v : S_1 -> A^*` by `<u(f), s> = <v(s), f>`, and `U` extends `u` iff the operator
`V : S_1 -> M(T)` corresponding to `U` lifts `v`. Assume (2) and let `v : S_1 -> L^1/H^1_0`. Consider `v` as an operator into
`A^*`. It has a lifting `V : S_1 -> M(T)`. For every `s`, `V(s)` differs from an element of `L^1` by an element of `H^1_0`, hence
`V(s)` is in `L^1`. This is (4). Assume (4) and let `v : S_1 -> A^*`. Write `v = (v_a, v_s)` according to the direct sum above. If
`V_a : S_1 -> L^1` lifts `v_a`, then `V_a + v_s : S_1 -> M(T)` lifts `v`. So (1) holds.

(2)<=>(5). By definition `||x||_{M_n(MAX(E))} = sup ||(id (x) w)(x)||_{M_n(B(H))}`, the supremum over all contractions
`w : E -> B(H)`; for separable `E` one may take `H = l^2`, and every bounded `w : E -> B(H)` satisfies
`||w : MAX(E) -> B(H)||_cb = ||w||`. If (2) holds and `x` is in `M_n(A)`, then
`||(id (x) w)(x)|| = ||(id (x) W)(x)|| <= K ||x||_{M_n(MAX(C))}` for every contraction `w : A -> B(l^2)` with extension `W`,
`||W|| <= K`. So the inclusion is completely bounded below. Conversely assume
`||x||_{M_n(MAX(A))} <= K||x||_{M_n(MAX(C))}` for all `n` and `x`, and let `u : A -> B(l^2)` be a contraction. On the subspace `A` of
`MAX(C)` it has cb norm at most `K`, so by the Arveson--Wittstock--Paulsen extension theorem it has an extension
`U : MAX(C) -> B(l^2)` with `||U|| <= ||U||_cb <= K`. []

Remark. Every completely bounded `u : A -> B(l^2)` (for the operator space structure `A` inherits from the C*-algebra `C`)
extends, by the same extension theorem. The question is only about bounded maps that are not completely bounded.

## 5. A positive result: the functional calculus of a Foguel--Hankel operator extends to C(T)

The kickoff proposed `delta(f) = Gamma_F f'(S)` with CAR generators as a candidate counterexample, and the sheet proposed the functional
calculus of Pisier's polynomially bounded operator as a test case. Both extend.

**Theorem 4.** Let `pi_1 : A -> B(H_1)` and `pi_2 : A -> B(H_2)` be bounded unital homomorphisms and let
`delta : A -> B(H_2, H_1)` be a bounded linear map such that for all `f, g` in `A`

    (a)  delta(fg) = pi_1(f) delta(g) + delta(f) pi_2(g),
    (b)  pi_1(f) delta(g) = delta(g) pi_2(f).

Then `||delta(P_+ b)|| <= 2e ||delta|| ||pi_2|| ||b||_infinity` for every trigonometric polynomial `b`, where
`P_+ (sum b_k z^k) = sum_{k >= 0} b_k z^k`. Consequently `delta` extends to an operator `C(T) -> B(H_2, H_1)`, namely to the continuous
extension of `b -> delta(P_+ b)`.

*Proof.* By (a), `delta(1) = 2 delta(1)`, so `delta(1) = 0`. By induction `delta(g^n) = n delta(g) pi_2(g^{n-1})` for `n >= 1`:
if this holds for `n`, then `delta(g^{n+1}) = pi_1(g) delta(g^n) + delta(g) pi_2(g^n) = delta(g^n) pi_2(g) + delta(g) pi_2(g^n) =
(n+1) delta(g) pi_2(g^n)`, by (a) and (b). The series `e^g = sum g^n/n!` converges in `A`, so
`delta(e^g) = sum_{n>=1} delta(g) pi_2(g^{n-1})/(n-1)! = delta(g) pi_2(e^g)`, and since `pi_2` is a unital homomorphism

    delta(g) = delta(e^g) pi_2(e^{-g}),      g in A.                                              (5.1)

Let `b` be a real-valued trigonometric polynomial with `||b||_infinity <= 1/2`, and put `g = 2P_+ b - bhat(0)`. This is an analytic
polynomial and `Re g = P_+ b + conj(P_+ b) - bhat(0) = b` on `T`. So `||e^g||_infinity <= e^{1/2}` and
`||e^{-g}||_infinity <= e^{1/2}`. By (5.1) and `delta(1) = 0`,
`||delta(P_+ b)|| = (1/2)||delta(g)|| <= (1/2) e ||delta|| ||pi_2||`. By homogeneity
`||delta(P_+ b)|| <= e ||delta|| ||pi_2|| ||b||_infinity` for all real `b`, and splitting a complex-valued trigonometric polynomial
into real and imaginary parts gives the stated inequality. Trigonometric polynomials are dense in `C(T)`, so `b -> delta(P_+ b)`
extends to an operator on `C(T)`. If `f` is an analytic polynomial then `P_+ f = f`, so this operator agrees with `delta` on a dense
subspace of `A`, hence on `A`. []

**Corollary 5.** Let `X` in `B(H_1)`, `Z` in `B(H_2)`, `Y` in `B(H_2,H_1)` with `XY = YZ`, and suppose that
`T = [[X, Y],[0, Z]]` is polynomially bounded. If the functional calculi `f -> f(X)` and `f -> f(Z)` extend to operators on
`C(T)`, then so does the functional calculus `f -> f(T)`. In particular this holds for every polynomially bounded
operator-valued Foguel--Hankel operator `T = [[S^*, Gamma],[0, S]]` (`S` a unilateral shift of any multiplicity, `Gamma` a Hankel
operator with operator-valued symbol, that is, `S^* Gamma = Gamma S`), hence for Pisier's polynomially bounded operators which are
not similar to contractions. (Pisier's operator is `[[tS, Gamma],[0, S]]` on `H^2(H)^* (+) H^2(H)`, where `tS` is the transpose of the shift `S` on `H^2(H)`. Under the linear
isometric identification of `H^2(H)^*` with `H^2(H)` by the bilinear pairing, `tS` becomes `S^*`. So the corollary applies.)

*Proof.* `X` and `Z` are polynomially bounded, being a restriction and a compression of `T` to a semi-invariant subspace. Let
`pi_1(f) = f(X)`, `pi_2(f) = f(Z)`; these are bounded unital homomorphisms of `A`. Since `f -> f(T)` is a bounded homomorphism,
`f(T) = [[pi_1(f), delta(f)],[0, pi_2(f)]]` with `delta` bounded and satisfying (a). From `XY = YZ`,
`T^n = [[X^n, nYZ^{n-1}],[0,Z^n]]`, so `delta(f) = Y f'(Z)` for polynomials `f`, and
`pi_1(f)delta(g) = f(X) Y g'(Z) = Y f(Z) g'(Z) = delta(g) pi_2(f)`. So (b) holds on polynomials and by continuity on `A`. Apply
Theorem 4. For the last statement: `f(S)` is the compression to `H^2(H)` of multiplication by `f` on `L^2(H)`, which makes sense
and is contractive for `f` in `C(T)`; and `f(S^*) = (f~(S))^*` with `f~(z) = conj f(conj z)`, where `phi -> (P M_{phi~} | H^2)^*` is
linear and contractive on `C(T)`. []

Remark. For Pisier's own symbols this is implicit in his paper: he proves (arXiv version of JAMS 10 (1997), end of Section 3, inequality
(0.5)') that `||Gamma M_{f'}|| <= C |||f|||` with the Garsia BMO norm. Theorem 4 needs only the boundedness on `A`.

## 6. What was tried and failed on the way

1. *Foguel--Hankel operators with CAR symbols* (the kickoff's candidate): they extend, by Section 5.
2. *Translation-invariant maps into Hankel operators.* The coordinator gave a heuristic argument that these extend (message of 08:47 UTC). I did not check it in
   detail and do not use it.
3. *Uniform copies of `S_1^N` in `L^1/H^1_0`.* They would give a counterexample at once, because `S_1` is not isomorphic to a subspace of an `L^1` space (well
   known; not used here, no source fetched). I expect that there are none. Not pursued, nothing proved.
4. *The paraproduct embedding of dyadic `BMO` into `B(L^2[0,1])`.* One might hope to get P027 from Corollary 2 (v) by composing with the embedding `b -> pi_b`,
   `pi_b g = sum_J <b,h_J> <g>_J h_J` (`<g>_J` is the mean of `g` over `J`). For the operators `v_n = j o w`, `w(f) = ((rho*f)(s))_s`, of Corollary 2 (v) this
   fails: `f -> pi_{v_n(f)}` extends to `C(T)` with norm at most 5. *Proof.* Let `E_l` be the conditional expectation on `Delta_l` and
   `D_i = E_{iq} - E_{(i-1)q}`. For `J in Delta_{iq}`, `<g>_J` is the sum of the value of `E_{(i-1)q} g` on `J` and the value of `D_i g` on `J`. Accordingly
   `pi_{j(x)} = w_0(x) + w_1(x)` with

       ||w_0(x) g||^2 = sum_i sum_{J in Delta_{iq}} |J| |x(s_J)|^2 |(E_{(i-1)q} g)(J)|^2 = sum_i (m^{-1} sum_s |x_s|^2) ||E_{(i-1)q} g||_2^2 <= N^{-1} (sum_s |x_s|^2) ||g||_2^2,
       ||w_1(x) g||^2 = sum_i sum_{J in Delta_{iq}} |J| |x(s_J)|^2 |(D_i g)(J)|^2 <= max_s |x_s|^2 sum_i ||D_i g||_2^2 <= max_s |x_s|^2 ||g||_2^2.

   (`(E g)(J)` is the constant value on `J`; the `h_J` are orthonormal, and every interval of `Delta_{(i-1)q}` contains one `J` with each label `s`.)

   So `w_0` is controlled by the `l^2` norm alone and `w_1` by the sup norm alone. On `A`, `w(f)` agrees with `W_0(f) = ((P_+rho * f)(s))_s` and with
   `W_1(f) = ((rho*f)(s))_s`, and on all of `C(T)` one has `N^{-1/2} ||W_0(f)||_{l^2} <= ||f||_infinity` and `||W_1(f)||_{l^infinity} <= 4 ||f||_infinity`
   (Section 3, 1). Hence `f -> w_0(W_0(f)) + w_1(W_1(f))` is an extension with norm at most 5. []
   This is why Section 2 uses a different embedding of the target space, one with a left inverse that is bounded on all of `B(C^N, C^m)`.

## 7. What this does and does not settle

Settled: the question of the sheet, that is, the case `X = B(l^2, l^2)` of Bourgain's remark, in the negative. The equivalent dual form in the kickoff (projective tensor products with
`S_1`) and the coordinator's test question for dyadic `BMO` and for dual Banach lattices are also answered in the negative (Corollary 2).

Not settled:
- Whether the functional calculus of every polynomially bounded operator on Hilbert space extends to a bounded linear map on `C(T)`. The operator of
  Theorem 1 is not a homomorphism, and Section 5 only covers a special class. This is a different question from P027. Nothing follows for the similarity problem.
- The right order of growth of the extension constant for operators of rank `r` from `A` to `B(l^2)`. Theorem 1 gives at least
  `c (log r)^{1/4} (log log r)^{-1/2}` along a sequence of `r`, Bourgain's Corollary 2.6 gives at most `C log r`. No attempt was made to optimise. (The paper has the
  exponent 1/2 up to powers of `log log`, for operators into `M_d` in terms of `d`. This is not optimised either.)
- A characterisation of the spaces `X` for which all operators `A -> X` extend.

## 8. Literature check

Is P027 already answered? We found no earlier answer, in either direction. The check is incomplete; the sources that could not be read are named at the end of this section. Sources
read at the relevant places (copies or extracts in `refs/`):
- Bourgain, Acta Math. 152 (1984), Section 2: the question, the positive result for finite cotype, and Corollary 2.6 (rank `n`, constant `C log n`).
- Kislyakov, *Absolutely summing operators on the disc algebra* (survey, in Russian), Algebra i Analiz 3:4 (1991), 1--77 (Math-Net.Ru full text). Section 1.5
  (statements 1.5.5--1.5.7) proves extension of `s`-summing operators, the transfer of "all operators are `s`-summing" from `C(T)` to `C_A`, and extension of rank `n`
  operators with constant `C log(1+n)`; Section 2.3 treats `(q,p)`-summing operators; Chapter 4 treats operators *into* `H^infinity`. I read the introduction, these
  extension theorems and the comments to all chapters, and searched the OCR text of the rest by keywords: I found no mention of the target `B(l^2)` or of the question
  for general `X`.
- Gamelin--Kislyakov, *Uniform algebras as Banach spaces* (preprint ESI 710 (1999), later in the Handbook of the Geometry of Banach Spaces), Section 6: extension
  of `p`-summing and `(q,p)`-summing operators (Theorems 6.1 and 6.8), targets of finite cotype. The target `B(l^2)` is not mentioned.
- Pisier, *A simple proof of a theorem of Jean Bourgain* (arXiv math/9201228): extension for targets of cotype 2.
- Pisier, *A polynomially bounded operator on Hilbert space which is not similar to a contraction* (arXiv math/9602207, JAMS 10 (1997)): a bounded
  homomorphism `A -> B(H)` that is not completely bounded. This does not decide P027: a bounded map that is not completely bounded can have a bounded extension, and by
  Section 5 Pisier's homomorphism does have one.
- Davidson--Paulsen, *Polynomially bounded operators* (Crelle 487 (1997), authors' text), McCarthy, *On Pisier's construction of a polynomially bounded operator not
  similar to a contraction* (arXiv math/9603212), Badea, *Operators near completely polynomially dominated ones and similarity problems* (arXiv math/0102160),
  Kislyakov, *Similarity problem for certain martingale uniform algebras* (J. Math. Sci., 2003): homomorphisms; nothing on bounded linear extensions to `C(T)`.
- Pisier, *Grothendieck's theorem, past and present* (arXiv 1101.4195), Section 6: only bilinear forms on `A x A` and `H^infinity x H^infinity`.
- Pisier, *The similarity degree of an operator algebra* (math/9706211), *Similarity problems and length* (math/0005077), and his ICM 1998 survey: complete
  boundedness of homomorphisms only.
- Haagerup--Pisier, Canad. J. Math. 41 (1989), 882--906, Corollary 2.9: norm-preserving extension of operators *into* `H^infinity` from a C*-subalgebra; not our question.
- Oikhberg, *Subspaces of maximal operator spaces* (IEOT 48 (2004)), and the arXiv papers 1212.2315, 1411.5079, 2610.21929, 2612.04769 (preprints, not checked for
  refereed versions): subspaces of maximal operator spaces; the pair `A`, `C(T)` is not discussed.
- arXiv abstract searches ("disc algebra"/"disk algebra" with extend, operators from, Bourgain, projective tensor; lifting with `L^1/H^1`): nothing relevant.

Not read, or read only in part or in a damaged copy, and therefore a gap. In each of the following sources a remark on the question is conceivable.
- G. Pisier, *Similarity Problems and Completely Bounded Maps*, Lecture Notes in Math. 1618, second edition (2001). Seen: the publisher's description, and summary and first two pages
  of Chapters 7, 8 and 9 (`refs/lnm1618-ed2-ch*-preview.pdf`). No mention of bounded extensions to `C(T)` there.
- G. Pisier, *Factorization of Linear Operators and Geometry of Banach Spaces*, CBMS Regional Conf. Ser. in Math. 60 (1986). Nothing seen.
- J. Bourgain, *Some consequences of Pisier's approach to interpolation*, Israel J. Math. 77 (1992), 165--185. Seen: abstract and first two pages (`refs/ijm77-preview.pdf`). They concern
  `H^p` on the ball and the space `L^1(S)/H^1(B)`; the target `B(l^2)` is not mentioned there.
- J. Bourgain, *On the similarity problem for polynomially bounded operators on Hilbert space*, Israel J. Math. 54 (1986), 227--241. Seen: abstract and first pages
  (`refs/ijm54-preview.pdf`). Its results concern similarity to a contraction, with constant `M^4 log(dim H)`.
- J. Bourgain, *Bilinear forms on H^infinity and bounded bianalytic functions*, Trans. Amer. Math. Soc. 286 (1984), 313--337. Read from the first to the last section, but only in a machine-read text with
  damaged formulas (in another folder of this hunt). Corollary 3.9 there concerns operators from `H^infinity` into spaces of cotype `p`. I found no mention of `B(l^2)` as a target.
- Named by the auditor (`AUDIT.md`, Section 5) as not read or seen only in part: P. Wojtaszczyk, *Banach Spaces for Analysts* (1991); M. Zippin, *Extension of bounded linear operators* (Handbook of the
  Geometry of Banach Spaces 2, 2003); G. Pisier, *Introduction to Operator Space Theory* (2003).

MathSciNet was not available. The lists of papers citing Bourgain's paper in OpenAlex and zbMATH Open were searched, but of most of these papers only the title or a review was seen. So a paper
that answers the question may have been missed. The local list used in the hunt (`lit/L14.md`) also reports nothing on P027.

## 9. The strongest reasons to doubt the claim

1. The proof is short and elementary, and the question has been in print since 1984. The points where an error would be fatal are: Lemma A (it must hold for *all*
   weights `c`, equivalently all subsets `F`, with a constant that does not depend on `N`; the union bound over subsets costs only `log n` because `m/N = n`);
   the estimate `sum_s |E(b)_s|^2 <= N ||b||^2`; and the use of the same functional `Phi` in (c) and (d) of Step 2.
2. The two facts that are combined are each known in spirit (Riesz products against Paley's inequality; Rosenthal-type embeddings of `l^infinity` intersected with `l^2`
   as complemented subspaces of matrix spaces). It is possible that an expert has made this remark somewhere that I did not find.

A numerical sanity check of Lemma A (local search for the worst subset), Lemma B and the identity for `E` is in `sanity_check.py`, output in
`sanity_check_output.txt`. It is not used in the proof.
