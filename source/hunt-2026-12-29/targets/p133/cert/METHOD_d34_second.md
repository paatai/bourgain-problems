# Second verification of `certificate_d34.json`: method and complete proofs

*This text and its programs were written by AI agents (Grok Bot using Grok Build). No human has checked them.*

Program: `verify_d34_second.py`. Output: `out_d34_second.txt`.

The method is an *a posteriori* one. Some piecewise polynomial `U` is given (how it was found is
irrelevant). We (i) bound its defect in the differential equation by **exact integer arithmetic**
and (ii) bound the distance between `U` and the true solution by a **weighted energy estimate**
(Gronwall). No interval Taylor integrator, no interval library, and no floating point number occurs
in the trusted part.

## 0. Setting

`d` is 3 or 4, `p = 1 + 4/d` (7/3 or 2), `f(u) = |u|^(p-1) u`. The function `f` is odd and `C^1`, and
`f'(u) = p|u|^(p-1) >= 0` increases with `|u|`. No higher derivative of `f` is ever used at `u = 0`.

    (0.1)   u'' + (d-1)u'/r - u + f(u) = 0  (r > 0),   u(0) = beta,  u'(0) = 0,
    (0.2)   H = u'^2/2 - u^2/2 + |u|^(p+1)/(p+1),      H' = -(d-1)u'^2/r <= 0.

**Fact 0.** For every `beta > 0`, (0.1) has exactly one solution `u = u_beta`; it is in `C^2([0,oo))`.

*Proof.* Put `k(u) = u - f(u)`. A function that is `C^1` on `[0,s0]`, `C^2` on `(0,s0]`, solves (0.1) iff
`(r^(d-1)u')' = r^(d-1)k(u)`, `u(0)=beta`, `u'(0)=0`, i.e. iff it is a fixed point of
`(Tu)(r) = beta + int_0^r s^(1-d) int_0^s x^(d-1) k(u(x)) dx ds`. Since
`int_0^r s^(1-d) int_0^s x^(d-1) dx ds = r^2/(2d)` and `k` is Lipschitz on `[beta-1,beta+1]`, `T` is a
contraction of `{u in C[0,s0] : |u-beta| <= 1}` for small `s0`. Moreover, for small `s0` the map `T` sends this set
into `{|u-beta| <= 1/2}`; so no solution can leave the set before `s0` (at the first point `s1 <= s0` with
`|u(s1)-beta| = 1`, the identity `u = Tu` on `[0,s1]` would give `|u(s1)-beta| <= 1/2`), and therefore uniqueness on
`[0,s0]` holds among all solutions of (0.1), not only among those in the set. For the fixed point,
`u'(r)/r -> k(beta)/d` as `r -> 0`, hence `u'' = k(u) - (d-1)u'/r -> k(beta)/d` and `u` is `C^2` up to 0.
For `r > 0` the equation is regular with a locally Lipschitz right-hand side, so the continuation is unique. By (0.2)
`u'^2/2 <= H(0) + max_x (x^2/2 - |x|^(p+1)/(p+1)) < oo`, so `u'` is bounded, `u` is bounded on bounded
intervals, and the solution exists for all `r`. QED

## 1. The reference function `U`

`S = 2^200`. An integer `x` in the program stands for the real number `x/S`; "one unit" is `1/S`.
The grid is `0 = rho_0 < ... < rho_J = R`. On each closed interval `[a,b] = [rho_(i-1), rho_i]`

    (1.1)   r = c + h t^m  (0 <= t <= 1),   U(r) = t^v g(t),   g(t) = sum_{n=0}^N g_n t^n,   m = max(v,1),

where `c, h, g_n` are integer multiples of `1/S`. If `h > 0` the centre `c = a` is the left end, if `h < 0`
the centre `c = b` is the right end. There are two types of steps.

* **Regular step** (`v = 0, m = 1`): an ordinary polynomial in `r - c`. The first step has `c = 0`, `g_1 = 0`.
* **Zero step** (`U(c) = 0`): `v = m = 1` for `d = 4`; `v = m = 3`, `g_1 = g_2 = 0` for `d = 3`. For `d = 3` this
  is an expansion in powers of `t = (|r-c|/|h|)^(1/3)`, which is adapted to the singularity
  `|r-c|^(7/3)` of `f(u)` at a simple zero of `u`.

Write `A_n = g_(n-v)` (zero for `n < v`), so `U = sum A_n t^n`. As `d/dr = (m h t^(m-1))^(-1) d/dt`,

    (1.2)   U' = (1/(m h)) sum_n n A_n t^(n-m),     U'' = (1/(m^2 h^2)) sum_n n(n-m) A_n t^(n-2m).

In terms of `s = |r-c|/|h| = t^m` the exponents that occur are `0,1,2,...` or (zero step, `d = 3`)
`1, 2, 7/3, 8/3, ...`; so `U` is in `C^2([a,b])` in all cases. `U` and `U'` may jump at grid points.

The defect is `D(r) = U'' + (d-1)U'/r - U + f(U)`, `r in [a,b]`, `r > 0`.

## 2. Lemma 1 (propagation of the error; includes the singular point r = 0)

Let `u` solve (0.1), `e = u - U` on `[a,b]`, `|D| <= Delta` on `[a,b]` (without `r = 0`), and `U'(0) = 0` if `a = 0`.
Let `eta* > 0` and `0 <= q_lo <= q_hi` be such that `q_lo <= f'(xi) <= q_hi` whenever `r in [a,b]` and
`|xi - U(r)| <= eta*`. Let `omega > 0`,

    kappa >= max(|q_lo - 1 - omega^2|, |q_hi - 1 - omega^2|)/(2 omega),    E(r) = (e'(r)^2 + omega^2 e(r)^2)^(1/2),
    E_a >= E(a),        E_b = (E_a + (b-a) Delta) exp(kappa (b-a)).

**If `E_b/omega < eta*`, then `E(r) <= E_b` on `[a,b]`; hence `|e| <= E_b/omega` and `|e'| <= E_b` on the whole step.**

*Proof.* `|e(a)| <= E_a/omega < eta*`. Let `T` be the largest number in `(a,b]` with `|e| <= eta*` on `[a,T]`. For
`r in (a,T]` the mean value theorem gives `f(u) - f(U) = q e` with `q = f'(xi)`, `xi` between `U(r)` and `u(r)`,
so `|xi - U(r)| <= eta*` and `q in [q_lo,q_hi]`. Subtracting the equations of `u` and `U`,

    e'' = -(d-1)e'/r + e - q e - D.

Therefore (the friction term is `<= 0` and is dropped; this is why `r = 0` needs no special care)

    (E^2)'/2 = e'e'' + omega^2 e e' = -(d-1)e'^2/r - (q - 1 - omega^2) e e' - D e'
             <= |q - 1 - omega^2| |e||e'| + Delta |e'| <= 2 kappa omega |e||e'| + Delta E <= kappa E^2 + Delta E.

We used that `|q - 1 - omega^2|` is convex in `q`, hence largest at `q_lo` or `q_hi`, and
`2 omega|e||e'| <= E^2`. For `F = (E^2 + delta^2)^(1/2)`, `delta > 0`, this gives `F' <= kappa F + Delta` on `(a,T]`; `F` is
continuous on `[a,T]` (also if `a = 0`, because `e` is `C^1` up to 0). Gronwall:
`F(r) <= (F(a) + (r-a)Delta) exp(kappa(r-a))`. Let `delta -> 0`: `E <= E_b` on `[a,T]`. In particular
`|e(T)| <= E_b/omega < eta*`, so by continuity `T < b` is impossible. QED

**Passing a grid point / start.** If `E_old` bounds the energy with weight `omega_old` at the end of a step, then
for the next `U`, called `U+`, and the next weight `omega+`, the triangle inequality for the norm gives

    (2.1)   E+(rho) <= max(1, omega+/omega_old) E_old + omega+ |U(rho) - U+(rho)| + |U'(rho) - U+'(rho)|.

At `r = 0`: `e'(0) = 0` and `E(0) = omega |beta - U(0)|`. All these bounds are the same for **every** `beta` of the
given interval; the interval enters only through `|beta - U(0)| <= db`. This is what makes (A) a statement
about all `beta`.

*In the program* (`State.step`): `eta* = ETA = 2^-30`. On a regular step `low <= |U| <= up` (Section 3), so
`q_lo = p max(0, low - ETA)^(p-1)`, `q_hi = p (up + ETA)^(p-1)`; on a zero step `q_lo = 0`. The values `U`, `U'` at
the ends are: `U` exact; `U'` rounded down, error below one unit each, whence the `+ 2` in (2.1). `omega` is
chosen near `(q-1)^(1/2)` or 1, but every `omega > 0` is legitimate. The condition `E_b/omega < eta*` is the check
`eta < ETA`. *Why this does not blow up:* in the core `q - 1` is large and `omega^2` follows it, so
`kappa` is small there (oscillation is not counted as growth); in the far field `q ~ 0`, `omega = 1`, `kappa = 1`,
which is the true growth rate `e^r`.

## 3. Defect bounds

Let `sigma = sgn g_0` and

    low = |g_0| + sum_{n>=1} min(0, sigma g_n),     up = |g_0| + sum_{n>=1} max(0, sigma g_n).

Because `0 <= t^n <= 1`: `low <= sigma g(t) <= up`. The program requires `low > 0`. Hence `U` has the sign `sigma`
for `0 < t <= 1`, `|U| = t^v |g| <= up`, `|U| >= low` on a regular step, and `|U| >= low` at `t = 1` always. So
**on one step `f(U)` is given by one smooth formula**, the sign change of `U` being at the centre `c`:

    (3.1)   f(U) = sigma t^w |g|^p,     w = p v = 0 (regular),  2 (d = 4, zero step),  7 (d = 3, zero step).

Let `G` be a polynomial with `| |g|^p - G | <= theta` on `[0,1]`, `F = sigma t^w G = sum F_n t^n`, `X_n = F_n - A_n`.

**Lemma 2.** Put (indices outside the range give 0)

    R_n = c [ n(n-m)A_n + m^2h^2 X_(n-2m) ] + h [ (n-m)(n+(d-3)m)A_(n-m) + m^2h^2 X_(n-3m) ].

(a) If `c > 0` and `R_n = 0` for `n < 2m`, then `|D| <= sum|R_n| / (m^2 h^2 min(c,c+h)) + theta` on the step.
(b) If `c = 0` (then `v = 0`, `m = 1`, `h > 0`) and `R_n = 0` for `n < 3`, then `U'(0) = 0` and
`|D| <= sum|R_n| / h^3 + theta` for `0 < r <= h`.

*Proof.* Multiply `D` by `m^2h^2 r`, `r = c + h t^m`, and insert (1.2). The coefficient of `t^(n-2m)` gets
`c n(n-m)A_n` and `h(n-m)(n-2m)A_(n-m)` from `r U''`, and `(d-1)m h (n-m)A_(n-m)` from `(d-1)U'`; the last two add up
to `h(n-m)(n-2m+(d-1)m)A_(n-m) = h(n-m)(n+(d-3)m)A_(n-m)`; and `r(F-U)` gives the `X` terms. So

    m^2h^2 r D = sum_n R_n t^(n-2m) + m^2h^2 r (f(U) - F),     |f(U) - F| = t^w | |g|^p - G | <= theta.

This is an identity for `0 < t <= 1`; for `c > 0` it holds at `t = 0` too, since both sides are continuous.
(a) follows from `0 <= t <= 1` and `r >= min(c,c+h) > 0`. In case (b) `R_2 = h(d-1)A_1`, so `A_1 = 0` and `U'(0) = 0`;
the sum is `t sum_{n>=3} R_n t^(n-3)` and `r = h t`, so one factor `t` cancels. QED

For `d = 3` zero steps the conditions `R_4 = R_5 = 0` say `A_4 = A_5 = 0`, i.e. `g_1 = g_2 = 0`, as required in Section 1.
All `R_n` are rational numbers with denominator `S^5`; `defect()` computes them **exactly**, asserts the vanishing
ones, and rounds up only the final quotient.

**Case d = 4.** `|g|^2 = g^2` is a polynomial: `G = g^2` exactly, `theta = 0`.

**Lemma 3 (case d = 3, the power 7/3).** Let `G` be any polynomial with `G_0 = S^(-1) floor(S |g_0|^(7/3))`, and let `eps` be
the sum of the absolute values of the coefficients of the polynomial `P = 3 g G' - 7 g' G`. Then on `[0,1]`

    | |g|^(7/3) - G |  <=  theta := (up/low)^3 ( 1/S + eps/(3 low) ).

*Proof.* `g` has no zero on `[0,1]`. Let `y = G |g|^(-7/3)`. Then
`y' = |g|^(-7/3)(G' - (7/3) G g'/g) = |g|^(-7/3) P/(3g)`, so `|y'| <= eps/(3 low^(10/3))`, and
`|y(0) - 1| <= S^(-1) |g_0|^(-7/3) <= S^(-1) low^(-7/3)`. Hence
`|G - |g|^(7/3)| = |g|^(7/3)|y - 1| <= up^(7/3) (S^(-1) low^(-7/3) + eps/(3 low^(10/3))) = (up/low)^(7/3)(1/S + eps/(3 low))`,
and `up/low >= 1`. QED

**What happens at the three critical places.** *Singular point:* Lemma 2(b) and the sign of the friction term in
Lemma 1. *Fixed sign:* (3.1) with `w = 0`. *Zeros of `u`, where `f` is not smooth:* `U` vanishes exactly at the grid
point `c`, and on either side (3.1) is an exact formula in `t` (`|t^3 g|^(4/3) t^3 g = t^7 |g|^(4/3) g`); that `u`
itself vanishes at a slightly different point does not matter, because Lemma 1 compares `f(u)` and `f(U)` only
through the mean value theorem, which needs `f in C^1` and nothing more.

## 4. Lemma 4 (zeros)

Suppose all steps up to `R` were accepted. **Then for every `beta` of the interval `u_beta` has exactly `zeros`
zeros in `(0,R]`, and `u_beta(R) != 0`.**

*Proof.* Let `eta = E_b/omega`. *Regular step:* `|u| >= |U| - |e| >= low - eta > 0` on the closed step (check `low > eta`).
*Zero step:* by (1.2), `sigma m h U' = sum_{n>=0} (n+m) sigma g_n t^n >= m|g_0| + sum_{n>=1}(n+m)min(0,sigma g_n)`, and
the program checks that the right side exceeds `m|h|E_b`. So `|U'| > E_b >= |e'|`: on the closed step `u'` has no
zero and has the sign `sigma sgn h`. The variable `open` enforces that zero steps come only in consecutive pairs
`[z-|h_1|, z]`, `[z, z+h_2]` with the same sign `s'` of `u'` (first `h < 0`, `open := s'`; the next step must have
`h > 0` and sign `s'`; a regular step, a new pair, and the end of the run (checked in `run`, as is `r = R`) require `open = 0`). So `u` is strictly
monotone on `[z-|h_1|, z+h_2]`. At both outer ends `t = 1` and `|U| >= low > eta >= |e|`, so `u` has the sign of `U`
there, which is `-s'` on the left and `s'` on the right. Hence there is exactly one zero in this interval, and it
is interior. The run ends with a regular step or at the outer end of a pair, so `u(R) != 0`; and `u(0) = beta > 0`.
QED

## 5. Lemma 5 (the integral)

With `r = c + h t^m`, `|dr| = m|h| t^(m-1) dt` and `(g^2)_n` the coefficients of `g^2`,

    int_a^b U^2 r^(d-1) dr = m|h| sum_{i=0}^{d-1} binom(d-1,i) c^(d-1-i) h^i sum_n (g^2)_n / (n + 2v + mi + m).

Every summand is rational; the program adds the summands rounded down to units and counts them (`dI`), so the
integral lies in `[I, I + dI]`. Moreover `|u^2 - U^2| = |e||2U + e| <= eta(2 up + eta)` and `r <= b`, so

    | int_a^b (u^2 - U^2) r^(d-1) dr | <= (b-a) b^(d-1) eta (2 up + eta);     the sum over the steps is `dJ`.

Hence `int_0^R u_beta^2 r^(d-1) dr` is in `[I - dJ, I + dI + dJ]` for every `beta` of the interval. QED

## 6. Lemma 6 (elementary functions)

* `cd` is the ceiling of a quotient. `cbrt(n)` returns `x`, and the program **checks** `x^3 <= n < (x+1)^3`.
* `pw`: for `x >= 0`, `S (x/S)^(4/3) = (x^4/S)^(1/3)`. For an integer `j`, `j^3 <= x^4/S` iff `j^3 <= floor(x^4/S)`; so
  `cbrt(x^4 // S)` is the floor of this number and adding 1 gives an upper bound. In the same way
  `S |g_0|^(7/3) = (|x|^7/S^4)^(1/3)` for `g_0 = x/S`. For `d = 4`, `x^(p-1) = x` is exact.
* `exp_up(x)`, `0 <= x <= 20`: the terms `t_n >= x^n/n!`, `n <= 60`, are computed with upward rounding. The remainder is
  at most `(x^60/60!) sum_{j>=1} (20/61)^j < x^60/60! <= t_60`, which is added once more.
* `pi = 16 atan(1/5) - 4 atan(1/239)`; consecutive partial sums of the alternating series enclose `atan`, computed
  with exact fractions (an even number of terms is a lower bound, an odd number an upper bound).
* `isqrt` (used for a lower bound of `kappa`) is the exact integer square root.

## 7. The statements

For each row there are three runs: `[beta_-,beta_+]` up to 16, the point `beta_-` up to 36, the point `beta_+` up to 36.
At the end `|u - U| <= eta`, `|u' - U'| <= E`, `U = u_int/S`, `v_int/S <= U' < (v_int+1)/S`.

**(A)** `zeros = k` (Lemma 4). The checks `eta < |U| < 1 - eta` and `|v_int| > E + 1` (units) give `0 < |u(16)| < 1`,
`u'(16) != 0`, and the signs of `u(16), u'(16)` are those of `u_int, v_int`, whose product is checked to be negative.
Lemma 5 gives the enclosure of `I`; its relative width is checked to be below `1e-8`.

**(B)** `zeros = k`, and with `|u| <= 1`, `p + 1 >= 3` one has `2|u|^(p+1)/(p+1) <= (2/3)|u|^3`, so
`2H(36) <= (|U'| + E)^2 - (|U| - eta)^2 + (2/3)(|U| + eta)^3`, which is checked to be negative.

**(C)** `zeros >= k + 1` (in fact Lemma 4 gives the exact number, `k + 1`).

**Mass.** `tail` increases with `|u(16)|`; the program inserts `|U| + eta` for `|u(16)|` and a lower bound for `kappa`
(`kappa^2 = 1 - (d/(d+2))|u(16)|^(p-1)`, because `2/(p+1) = d/(d+2)`), and encloses `S_d (I + [0,tail])` with the
bounds for `pi`. The ratios are quotients of these enclosures. All printed decimals are rounded outwards.

**Comparison with the claimed intervals.** If a row of the certificate has the field `mass` or (for `k >= 1`) `ratio`, its
two decimal strings are converted to exact fractions `x, y`, and the program checks `x < lo <= hi < y` for its own
enclosure `[lo, hi]` (exact fractions, before any rounding for printing). If a field is absent, the output says so. The
program also checks that the rows are (3,0), (3,1), (3,2), (4,0), (4,1), (4,2) in this order, that all entries are
integers, `m > 0`, `r1 > 0`, `r_minus >= r1` and `r_plus >= r1`.

**Remark (why this encloses the mass of a bound state; not part of what the program claims).** By (B) and (0.2),
`H < 0` after 36, so `u_(beta_-)` has no zero after 36 (at a zero `H = u'^2/2 >= 0`). The sets
`N = {beta : at least k+1 zeros in (0,oo)}` and `P = {beta : H(r) < 0 for some r, exactly k zeros in (0,r]}` are
disjoint, relatively open in `[beta_-,beta_+]` (zeros are simple; continuous dependence), and non-empty by (C), (B).
So some `beta*` is in neither; `Q = u_(beta*)` has `H >= 0` for all `r` and, by (A), exactly `k` zeros, all in `(0,16]`.
If `Q'` had a first zero `r_1 > 16`, then `0 < |Q(r_1)| < 1` and `H(r_1) = -Q^2(1/2 - |Q|^(p-1)/(p+1)) < 0`, impossible.
So `|Q|` decreases on `[16,oo)`, and `H >= 0` gives `|Q'| >= kappa |Q|`, thus `|Q(r)| <= |Q(16)| e^(-kappa(r-16))` and
`int_16^oo Q^2 r^(d-1) dr <= Q(16)^2 int_0^oo e^(-2 kappa s)(16+s)^(d-1) ds = tail`.

## 8. Where `U` comes from (not part of the proof)

`series` solves `R_n = 0` for the coefficients in rounded fixed point arithmetic (`G` from `3 g G' = 7 g' G`), and stops
when the terms are below `2^-150`. `integrate` chooses the step sizes (floating point heuristics). Near a zero,
`find_zero` determines by Newton's method the centre `z` and the slope such that the expansion at `z`, followed
backwards, meets the current values of `(U,U')`; the remaining mismatch is counted in (2.1). If a choice were bad, a
check would fail or `E` would be large; it cannot make a false statement pass.

Sizes: 32 to 78 steps per run, polynomials of degree at most 146 in `r - c`. Point runs: `E(36)` is between
`4.0e-34` and `1.7e-29`, while `|u(36)|` is between `1.8e-15` and `3.6e-12`. Interval runs: `E(16)` is between
`9.8e-18` and `7.4e-17`, while `|u(16)|` is between `3.1e-8` and `8.5e-6`.

## 9. What has to be trusted

Python's integers, `fractions`, `math.isqrt/comb/factorial`, and Sections 1, 2, 4 of the program (`cd` ... `State.step`,
`run`, and the main part). Of Section 3 one only has to see that it changes the state exclusively by calling `s.step`.
The checks are `assert` statements; the program refuses to run under `python -O`.

## 10. Non-rigorous cross checks that were made (not needed for the proof)

* The bound of `defect()` was compared with `|D|` evaluated directly from its definition with 120 digits at 25 points per
  step, for 438 accepted steps and for 1203 randomly corrupted ones (also corrupted `G`): never violated.
* An unrelated integrator (Gragg-Bulirsch-Stoer extrapolation, 55 digits) reproduces, for all six rows and both
  `beta_-` and `beta_+`, the numbers of zeros up to 16 and up to 36, `u(16)`, `u'(16)`, `I` within the enclosures, and
  `u(36)` up to its own accuracy (`1e-20` or better).
* A run with 330-bit numbers and other step sizes: the differences are below the bounds `eta`, `E` in all 18 runs.
* Corrupted steps were either rejected or enlarged `eta` by more than the effect of the corruption; certificates
  with `m` replaced by `m-1` or `m+1` in any row are rejected.
