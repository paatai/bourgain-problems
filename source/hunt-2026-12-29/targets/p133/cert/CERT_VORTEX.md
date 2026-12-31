# Vortex states W = e^{imθ}R(r) of -ΔW + W = |W|²W in R², m = 1, 2, 3, 4: rigorous masses

*This text and its programs were written by AI agents (Grok Bot using Grok Build). No human has checked them.*

Computer-assisted proof; companion of `CERT.md` (radial states with zeros). The text is self-contained. Files: `certificate_vortex.json` (data),
`verify_vortex_arb.py` (first program, ball arithmetic), `verify_vortex_int.py` (second program, exact integers, other unknown, other error bound),
`out_vortex_arb.txt`, `out_vortex_int.txt` (printed output, copied in Section 8). 30 December 2026.

## 0. Statement

Let m ≥ 0 be an integer. For α ∈ R let v = v_α be the solution of

    (1)   v'' + ((2m+1)/r) v' - v + r^{2m} v³ = 0  (r > 0),    v(0) = α,  v'(0) = 0,

and R = R_α = r^m v_α. Since R'' + R'/r - m²R/r² = r^m (v'' + (2m+1)v'/r), the function R solves

    (2)   R'' + R'/r - (1 + m²/r²) R + R³ = 0  (r > 0),    R(r) = α r^m (1 + O(r²))  as r → 0.

**Theorem.** For m = 0,1,2,3,4 let α_m^- = n_m/10^50, α_m^+ = (n_m+1)/10^50 and r_1 = r_1(m) with

| m | n_m | α_m | r_1 |
|---|---|---|---|
| 0 | 220620086465074607478363406457894019661027452060219 | 2.20620086465074607478... | 24 |
| 1 | 125232234878101658149224154736932139491548710893214 | 1.25232234878101658149... | 26 |
| 2 |  17878259986851820539750716144706833044676434601883 | 0.17878259986851820539... | 28 |
| 3 |   1357894634743185173148588586248420174571831072807 | 0.01357894634743185173... | 28 |
| 4 |     70212199285504744717868271888955512204384620660 | 0.00070212199285504744... | 30 |

For each m there is α_m ∈ (α_m^-, α_m^+) such that R_m := R_{α_m} (the solution for this m) has the following properties.

1. R_m > 0 on (0,∞), R_m' < 0 on [r_1,∞), and R_m(r) ≤ R_m(r_1) e^{-κ(r-r_1)} for r ≥ r_1, where κ = (1 - R_m(r_1)²)^{1/2} > 1 - 10^{-20}. All derivatives of R_m
   decay exponentially.
2. W_m(x) = e^{imθ}R_m(|x|) = (x_1 + i x_2)^m v_{α_m}(|x|) is a Schwartz function on R² and solves -ΔW + W = |W|²W.
3. The mass ||W_m||² = ∫_{R²}|W_m|²dx = 2π∫_0^∞ R_m² r dr satisfies

      11.7008965245596538  <  ||W_0||²  <  11.7008965245596540
    48.298349856168445434  <  ||W_1||²  <  48.298349856168445435
    89.752071711964434433  <  ||W_2||²  <  89.752071711964434434
    132.42338296378647015  <  ||W_3||²  <  132.42338296378647016
    175.50421586763006483  <  ||W_4||²  <  175.50421586763006484

4. The ratios satisfy

    4.127747797341202721  <  ||W_1||²/||W_0||²  <  4.127747797341202722
    7.670529478111261421  <  ||W_2||²/||W_0||²  <  7.670529478111261423
    11.31737065496099072  <  ||W_3||²/||W_0||²  <  11.31737065496099073
    14.99921100056347256  <  ||W_4||²/||W_0||²  <  14.99921100056347257

(The ratio intervals are computed from the unrounded enclosures of the masses, see Section 8.)

W_0 is a positive radial solution of -ΔW + W = W³ in H¹(R²). By uniqueness (Kwong 1989, see Section 7 of `CERT.md`) W_0 = Q is the ground state. Hence
**||W_m||²/||Q||² is not an integer for m = 1, 2, 3, 4.** For m = 4 the ratio is close to 15, but 15 - ||W_4||²/||Q||² > 0.000788.

Each of the two programs alone proves the theorem.

Not claimed: that α_m is the only α for which R_α is positive and decays; that W_m has any minimality property.

## 1. The initial value problem

**Lemma 1.** Let m ≥ 0. For each α ∈ R there is exactly one v = v_α ∈ C²([0,∞)) which satisfies (1). Moreover:

(a) (α,r) ↦ (R_α(r), R_α'(r)) is continuous on R × (0,∞);
(b) if α ≠ 0, then R_α and R_α' have no common zero in (0,∞);
(c) W(x) = (x_1 + i x_2)^m v_α(|x|) is real-analytic on R² and solves -ΔW + W = |W|²W.

The same proof gives uniqueness on every interval [0,ρ), ρ > 0; this is used in Lemmas 3 and 4.

*Proof.* Equation (1) is (r^{2m+1}v')' = r^{2m+1}(v - r^{2m}v³). A function v ∈ C([0,∞)) satisfies

    v(r) = α + ∫_0^r t^{-2m-1} ∫_0^t s^{2m+1} (v(s) - s^{2m}v(s)³) ds dt                                      (3)

if and only if v ∈ C²([0,∞)) and v solves (1). (If (3) holds, then v'(r) = r^{-2m-1}∫\_0^r s^{2m+1}(v - s^{2m}v³)ds, so v'(0) = 0, v'(r)/r has a limit as r → 0, and so has
v'' = v - r^{2m}v³ - (2m+1)v'/r. The converse follows by integrating twice.) We have ∫\_0^r t^{-2m-1}∫\_0^t s^{2m+1}ds dt = r²/(4(m+1)). So for α in a bounded set there is
r_\* ∈ (0,1] such that the right side of (3) maps X = {v ∈ C([0,r_\*]) : |v - α| ≤ 1} into {|v - α| ≤ 1/2} and is a contraction with constant 1/2 on X. Hence there is exactly one
solution in X. Every solution of (3) on [0,r_\*] lies in X: otherwise there is a first ρ < r_\* with |v(ρ) - α| = 1, but |v - α| ≤ 1 on [0,ρ] implies |v(ρ) - α| ≤ 1/2. The fixed point
(for v - α, in a set which does not depend on α) depends continuously on α, and so does v'. This proves existence, uniqueness and continuity on [0,r_\*].

For r ≥ r_* equation (2) is a regular equation with smooth right side, so it is enough to show that R, R' stay bounded on bounded intervals. Let E = R'²/2 + (R² - 1)²/4. By (2)

    E' = R'(R'' - R + R³) = -R'²/r + m²RR'/r² ≤ m²(R² + R'²)/(2r²) ≤ m²(2 + 3E)/(2r_*²)      (r ≥ r_*),

since R² ≤ 1 + |R² - 1| ≤ 2 + (R² - 1)²/4 ≤ 2 + E and R'² ≤ 2E. So E grows at most exponentially. This gives global existence and (a).

(b) If R(ρ) = R'(ρ) = 0 with ρ > 0, then R = 0 on (0,∞) by uniqueness for the regular equation (2), hence v = 0 on (0,∞) and α = v(0) = 0.

(c) By Lemma 3 below (which uses only the uniqueness just proved), v is near r = 0 the sum of a convergent power series in r²; so W is real-analytic near 0. For r > 0 solutions of
the analytic equation (2) are analytic. For x ≠ 0, ΔW = e^{imθ}(R'' + R'/r - m²R/r²) = e^{imθ}(R - R³) = W - |W|²W, and by continuity this holds at x = 0, too. ∎

## 2. Existence of a positive decaying solution and the tail of its mass

The energy R'²/2 - (1 + m²/r²)R²/2 + R⁴/4 is not monotone for m ≥ 1. It is not needed.

**Lemma 2.** Let m ≥ 0, 0 < α_- < α_+, J = [α_-,α_+] and r_1 > 0. Assume

(A) for every α ∈ J: R_α > 0 on (0,r_1], R_α(r_1) < 1, R_α'(r_1) < 0;
(B) there is r_- > r_1 with R_{α_-} > 0 on [r_1,r_-] and R_{α_-}'(r_-) > 0;
(C) there is r_+ > r_1 with R_{α_+}' < 0 on [r_1,r_+] and R_{α_+}(r_+) < 0.

Then there is α* ∈ (α_-,α_+) such that R = R_{α*} satisfies R > 0 on (0,∞), R' < 0 on [r_1,∞) and, with κ = (1 - R(r_1)²)^{1/2} ∈ (0,1),

    R(r) ≤ R(r_1) e^{-κ(r-r_1)}   for r ≥ r_1,                                                               (4)
    0 < ∫_{r_1}^∞ R² r dr ≤ R(r_1)² ( r_1/(2κ) + 1/(4κ²) ).                                                   (5)

All derivatives of R are O(e^{-κr}) as r → ∞, and W(x) = e^{imθ}R(|x|) is a Schwartz function on R².

*Proof.* For α ∈ J let

    T(α) = sup{ ρ > r_1 : R_α > 0 and R_α' < 0 on [r_1,ρ] } ∈ (r_1,∞]

(the set is not empty by (A) and continuity). If T = T(α) < ∞, then R_α(T) ≥ 0, R_α'(T) ≤ 0 and at least one of these numbers is 0; by Lemma 1(b) not both. So J is the disjoint union of

    Z = {T(α) < ∞, R_α(T) = 0, R_α'(T) < 0},   N = {T(α) < ∞, R_α(T) > 0, R_α'(T) = 0},   D = {T(α) = ∞}.

*Step 1: Z is open in J.* Let α_0 ∈ Z and T = T(α_0). There is ε > 0 with R_{α_0}' < 0 on [r_1,T+ε] and R_{α_0}(T+ε) < 0. By Lemma 1(a) (uniform continuity on compact sets) the same two
inequalities hold for all α ∈ J near α_0. For such α the function R_α has a first zero in (r_1,T+ε), and R_α' < 0 up to this zero and at it. So α ∈ Z.

*Step 2: N is open in J.* Let α_0 ∈ N, T = T(α_0), R = R_{α_0}. Then 0 < R(T) < R(r_1) < 1 and R'(T) = 0, so by (2) R''(T) = (1 + m²/T² - R(T)²)R(T) > 0. There is ε > 0 with R > 0 on
[r_1,T+ε] and R'(T+ε) > 0. The same two inequalities hold for all α ∈ J near α_0. For such α the function R_α' has a first zero in (r_1,T+ε), and R_α > 0 up to this zero and at it. So α ∈ N.

*Step 3: α_- ∈ N and α_+ ∈ Z.* By (A) and (B), R_{α_-}' has a first zero in (r_1,r_-), and R_{α_-} > 0 up to it and at it. By (A) and (C), R_{α_+} has a first zero in (r_1,r_+), and
R_{α_+}' < 0 up to it and at it.

*Step 4.* J is connected and Z, N are disjoint, open in J and not empty. So D is not empty. Let α* ∈ D; then α* ≠ α_±. For R = R_{α*} we have R > 0 on (0,r_1] by (A), and R > 0, R' < 0 on
[r_1,∞).

*Step 5: R → 0.* On [r_1,∞) we have 0 < R ≤ R(r_1) < 1, so

    (rR')' = r(1 + m²/r² - R²)R ≥ κ² r R > 0.                                                                (6)

So rR' is increasing and negative, and has a limit c ≤ 0. If c < 0, then R' ≤ c/r and R → -∞, a contradiction. So rR' → 0. Let l = lim R ≥ 0. If l > 0, then (rR')' ≥ κ²l r and
rR' → ∞, a contradiction. So l = 0.

*Step 6: proof of (4) and (5).* Let z(r) = R(r_1)e^{-κ(r-r_1)}. Then (rz')' = κ²rz - κz. So g = R - z satisfies by (6)

    (rg')' - κ²rg ≥ κz > 0   on [r_1,∞),    g(r_1) = 0,    g(r) → 0  as r → ∞.

If g were positive somewhere, it would have a positive maximum at some r_2 > r_1, and there (rg')' = r_2g''(r_2) + g'(r_2) ≤ 0 < κ²r_2g(r_2), a contradiction. So g ≤ 0. This is (4). By (4)
the integral in (5) is at most R(r_1)²∫_0^∞e^{-2κt}(r_1+t)dt = R(r_1)²(r_1/(2κ) + 1/(4κ²)).

*Step 7: derivatives.* As rR' → 0, (6) and (4) give 0 < -rR'(r) = ∫_r^∞s(1 + m²/s² - R²)R ds ≤ (1 + m²/r_1²)∫_r^∞sR ds = O(re^{-κr}). So R' = O(e^{-κr}). By (2) and induction, for n ≥ 2 the
derivative R^{(n)} is a polynomial in R, R', 1/r in which each monomial contains R or R'; so R^{(n)} = O(e^{-κr}). For |x| ≥ r_1 each partial derivative of W is a finite sum of terms
a(x)R^{(n)}(|x|) with bounded a. With Lemma 1(c), W is a Schwartz function. ∎

*Remark on (C).* Without the condition R_{α_+}' < 0 one could not exclude directly that R_{α_+} has first a minimum and later a zero (α_+ ∈ N). The programs verify this condition on every step
from r_1 to r_+.

## 3. First step: the power series at r = 0 (used by `verify_vortex_arb.py`)

For a sequence (a_n) write b_n = Σ_{i=0}^n a_i a_{n-i} and c_n = Σ_{i=0}^n a_i b_{n-i} (coefficients of the square and of the cube), and c_n = 0 for n < 0. If |a_n| ≤ C q^n for all n ≤ n_0, then for n ≤ n_0

    |b_n| ≤ C²(n+1)q^n,    |c_n| ≤ C³ q^n (n+1)(n+2)/2.                                                      (7)

For 0 ≤ x < 1: Σ_{n>N}x^n = x^{N+1}/(1-x) and Σ_{n>N}n x^n = x^{N+1}((N+1) - Nx)/(1-x)².

**Lemma 3.** Let m ≥ 0, α ∈ R, a_0 = α, a_{n+1} = (a_n - c_{n-m})/(4(n+1)(n+1+m)) for n ≥ 0. Let C ≥ |α| and q > 0 with

    1/(4(m+1)) + C²/(4q^m) ≤ q.                                                                              (8)

Then |a_n| ≤ Cq^n for all n ≥ 0, and v_α(r) = Σ_{n≥0}a_n r^{2n} for 0 ≤ r < q^{-1/2}. For h > 0 with x := qh² < 1 and every N ≥ 0:

    |R_α(h) - h^m Σ_{n≤N} a_n h^{2n}|                               ≤  h^m C Σ_{n>N}x^n,
    |R_α'(h) - h^{m-1} Σ_{n≤N} (2n+m) a_n h^{2n}|                   ≤  h^{m-1} C (2Σ_{n>N}n x^n + m Σ_{n>N}x^n),
    |∫_0^h R_α² r dr - h^{2m+2} Σ_{n≤N} b_n h^{2n}/(2n+2m+2)|       ≤  h^{2m+2} (C²/2) Σ_{n>N}x^n.

If α > 0 and x < 1/2, then R_α > 0 on (0,h].

*Proof.* Induction: |a_0| ≤ C. Let |a_i| ≤ Cq^i for i ≤ n. By (7), and since (n-m+1)(n-m+2) ≤ (n+1)(n+2) ≤ 2(n+1)² ≤ 2(n+1)(n+1+m) for n ≥ m,

    |a_{n+1}| ≤ Cq^n/(4(n+1)(n+1+m)) + C³q^{n-m}(n-m+1)(n-m+2)/(8(n+1)(n+1+m)) ≤ Cq^n ( 1/(4(m+1)) + C²/(4q^m) ) ≤ Cq^{n+1}

(the second term is absent for n < m). So the series converges for r < q^{-1/2}. For its sum V we have V'' + (2m+1)V'/r = Σ_{n≥1}4n(n+m)a_n r^{2n-2} = Σ_{n≥0}4(n+1)(n+1+m)a_{n+1}r^{2n}
= Σ_{n≥0}(a_n - c_{n-m})r^{2n} = V - r^{2m}V³, V(0) = α, V'(0) = 0. So V = v_α by uniqueness. As R = r^mv and R² r = r^{2m+1}v², the three remainders are sums over n > N of terms bounded by h^mCx^n,
h^{m-1}(2n+m)Cx^n and h^{2m+2}C²(n+1)x^n/(2n+2m+2) ≤ h^{2m+2}C²x^n/2. For the last claim use the bounds with C = α ((8) holds for it, too): |v_α(r) - α| ≤ αΣ_{n≥1}x^n = αx/(1-x) < α for
0 ≤ r ≤ h. ∎

## 4. Taylor steps with a majorant (used by `verify_vortex_arb.py`)

**Lemma 4.** Let m ≥ 0, ρ > 0, a_0, a_1 ∈ R, and for n ≥ 0, with g_n = a_n - c_n and g_{-1} = g_{-2} = 0,

    a_{n+2} = [ g_n + 2g_{n-1}/ρ + g_{n-2}/ρ² - (n+1)(2n+1)a_{n+1}/ρ - (n²-m²)a_n/ρ² ] / ((n+1)(n+2)).         (9)

Let C, q > 0 satisfy |a_0| ≤ C, |a_1| ≤ Cq and, with y = 1/(ρq),

    2y + max(1, m²/2) y² + (1+y)²(1+C²)/(2q²) ≤ 1.                                                           (10)

Then |a_n| ≤ Cq^n for all n ≥ 0, and the solution R of (2) with R(ρ) = a_0, R'(ρ) = a_1 is R(ρ+t) = Σ_{n≥0}a_nt^n for 0 ≤ t < 1/q. For h > 0 with x := qh < 1, every N ≥ 1 and every t ∈ [0,h]:

    |R(ρ+t) - Σ_{n≤N}a_nt^n|                   ≤  C Σ_{n>N}x^n,
    |R'(ρ+t) - Σ_{1≤n≤N}n a_nt^{n-1}|          ≤  (C/h) Σ_{n>N}n x^n,
    |∫_ρ^{ρ+h}R² r dr - Σ_{n≤N}b_n(ρh^{n+1}/(n+1) + h^{n+2}/(n+2))|  ≤  C²h(ρ+h) Σ_{n>N}x^n.

*Proof.* Induction. Let n ≥ 0 and |a_i| ≤ Cq^i for i ≤ n+1. Put B_n = Cq^n + C³q^n(n+1)(n+2)/2 for n ≥ 0. By (7) |g_n| ≤ B_n; and |g_{n-1}| ≤ B_n/q, |g_{n-2}| ≤ B_n/q². So

    |g_n| + 2|g_{n-1}|/ρ + |g_{n-2}|/ρ² ≤ B_n(1+y)²,     B_n/((n+1)(n+2)) ≤ Cq^n(1/2 + C²/2) = Cq^{n+2}(1+C²)/(2q²).

Moreover (2n+1)/(n+2) ≤ 2, and |n²-m²|/((n+1)(n+2)) ≤ max(1, m²/2) (it is < 1 for n > m and ≤ m²/2 for n ≤ m). So by (9) and (10)

    |a_{n+2}| ≤ Cq^{n+2} { (1+y)²(1+C²)/(2q²) + 2y + max(1, m²/2)y² } ≤ Cq^{n+2}.

So the series converges for |t| < 1/q. Multiply (2) by r² = (ρ+t)²: (ρ+t)²R'' + (ρ+t)R' - m²R = (ρ+t)²(R - R³). For the sum of the series the coefficients of t^n on the two sides are

    ρ²(n+1)(n+2)a_{n+2} + 2ρn(n+1)a_{n+1} + n(n-1)a_n + ρ(n+1)a_{n+1} + na_n - m²a_n = ρ²(n+1)(n+2)a_{n+2} + ρ(n+1)(2n+1)a_{n+1} + (n²-m²)a_n

and ρ²g_n + 2ρg_{n-1} + g_{n-2}; they are equal by (9). So the sum solves (2) on [ρ,ρ+1/q), and it is the solution with the given data by uniqueness. The remainders for R and R' are bounded by
Σ_{n>N}Cq^nh^n and Σ_{n>N}nCq^nh^{n-1}. For the integral use R² = Σb_nt^n, r = ρ+t and |b_n|(ρh^{n+1}/(n+1) + h^{n+2}/(n+2)) ≤ C²(n+1)q^nh^{n+1}(ρ+h)/(n+1) = C²h(ρ+h)x^n. ∎

**Sets of initial data.** If a_0, a_1 are only known to lie in intervals, C and q are chosen such that the hypotheses hold for all points of the intervals, and the finite sums are evaluated in
ball arithmetic. By the inclusion property the results contain the values for all these initial data. The program also evaluates the two Taylor polynomials with t = the whole interval [0,h]; with the
remainder bounds this gives intervals U ∋ R(ρ+t), V ∋ R'(ρ+t) for all t ∈ [0,h] and all initial data. U > 0 proves R > 0 on the step, V < 0 proves R' < 0 on the step.

## 5. A posteriori error bound for v (used by `verify_vortex_int.py`)

The second program computes v instead of R on the whole interval. Let h > 0, s ≥ 0, let v solve (1) on [sh,(s+1)h] (if s = 0: with v'(0) = 0), and put ṽ(τ) = v(h(s+τ)), 0 ≤ τ ≤ 1, x = s+τ. With ' = d/dτ,

    (x^{2m+1}ṽ')' = h²x^{2m+1}(ṽ - (hx)^{2m}ṽ³).                                                              (11)

**Lemma 5.** Let P be a real polynomial, with P'(0) = 0 if s = 0, and let

    Def(τ) = xP'' + (2m+1)P' - h²x(P - (hx)^{2m}P³)

be its defect. Let d ≥ 0 with |Def| ≤ d x on [0,1], A ≥ max_{[0,1]}|P|, e_0 ≥ |ṽ(0) - P(0)|, e_1 ≥ |ṽ'(0) - P'(0)| (e_1 = 0 if s = 0). Let η > 0, X = h(s+1), L ≥ h² max(1, 3X^{2m}(A+η)² - 1), and suppose

    L < 2,    μ := (e_0 + e_1 + d/2)/(1 - L/2) < η.

Then, with G = Lμ + d, for all τ ∈ [0,1]

    |ṽ - P| ≤ μ,   |ṽ' - P'| ≤ e_1 + G,   and at τ = 1:   |ṽ - P| ≤ e_0 + e_1 + G/2,   |ṽ' - P'| ≤ (s/(s+1))^{2m+1}e_1 + G.

*Proof.* Let δ = ṽ - P. The definition of Def gives (x^{2m+1}P')' = x^{2m}(xP'' + (2m+1)P') = h²x^{2m+1}(P - (hx)^{2m}P³) + x^{2m}Def. Subtract this from (11):

    (x^{2m+1}δ')' = h²x^{2m+1}δ[1 - (hx)^{2m}(ṽ² + ṽP + P²)] - x^{2m}Def.                                      (12)

If |δ| ≤ η at a point, then |ṽ|, |P| ≤ A+η there, so 0 ≤ (hx)^{2m}(ṽ² + ṽP + P²) ≤ 3X^{2m}(A+η)², and h² times the absolute value of the bracket is at most L. Let τ* be the largest number in [0,1] with |δ| ≤ η on
[0,τ*] (it exists since |δ(0)| ≤ e_0 ≤ μ < η), and m* = max_{[0,τ*]}|δ|. Integrating (12), for 0 < τ ≤ τ*

    x^{2m+1}|δ'(τ)| ≤ s^{2m+1}e_1 + ∫_0^τ(s+σ)^{2m+1}(Lm* + d)dσ ≤ s^{2m+1}e_1 + τx^{2m+1}(Lm* + d),

so |δ'(τ)| ≤ (s/(s+τ))^{2m+1}e_1 + τ(Lm* + d) and |δ(τ)| ≤ e_0 + τe_1 + (τ²/2)(Lm* + d). Hence m* ≤ e_0 + e_1 + (Lm* + d)/2, that is m* ≤ μ < η. If τ* < 1, then by continuity |δ| ≤ η on a longer interval, a
contradiction. So τ* = 1, m* ≤ μ, and the bounds for δ and δ' just proved give all claims. ∎

**How it is used.** h = 2^{-j}, s is an integer, P(τ) = 2^{-F}Σ_{n≤K}c_nτ^n with integers c_n (c_n = 0 for n > K). With S = 2^{2F+2j+2mj} and the integer polynomial

    Σ g_nτ^n = 2^{2F+2mj}Σc_nτ^n - (s+τ)^{2m}(Σc_nτ^n)³      (g_{-1} = 0)

one has Def(τ) = 2^{-(3F+2j+2mj)}ΣD_nτ^n with the integers D_n = S[s(n+1)(n+2)c_{n+2} + (n+1)(n+2m+1)c_{n+1}] - s g_n - g_{n-1}, 0 ≤ n ≤ 3K+2m+1, which are computed exactly. If s ≥ 1, then |Def|/x ≤ 2^{-F}Σ|D_n|/(Ss). If
s = 0, then D_0 = S(2m+1)c_1 = 0 and |Def|/x ≤ 2^{-F}Σ|D_n|/S. This is d. A is 2^{-F}Σ|c_n|. η is chosen as 2(e_0+e_1+d) + 2·2^{-F} (then μ < η is automatic for L ≤ 1; it is checked). The next step starts at τ = 1 with
P(1), P'(1), which are exact sums of integers. If h is doubled (once, at r = 1, where s = 16 is even), ṽ'(0) and e_1 are multiplied by 2.

*Signs.* On the whole step ṽ ≥ 2^{-F}(c_0 - Σ_{n≥1}|c_n|) - μ; this is used for R > 0. Since R' = r^{m-1}(mv + rv') and r dv/dr = x dṽ/dτ, the sign of R' is the sign of mṽ + xṽ'. The polynomial mP + xP' has the coefficients
2^{-F}T_n, T_n = (m+n)c_n + s(n+1)c_{n+1}, so on the whole step mṽ + xṽ' ≤ 2^{-F}(T_0 + Σ_{n≥1}|T_n|) + mμ + (s+1)(e_1+G); this is used for R' < 0.

*Mass.* ∫R² r dr over the step is h^{2m+2}∫_0^1x^{2m+1}ṽ²dτ; the integral of x^{2m+1}P² is a sum of the terms (integer)/(n+1), and |∫_0^1x^{2m+1}(ṽ² - P²)dτ| ≤ (s+1)^{2m+1}(2Aμ + μ²).

The interval of initial values α is contained in |ṽ(0) - P(0)| ≤ e_0 of the first step, s = 0. The integers c_n are rounded Taylor coefficients, but the proof does not use this.

## 6. What the programs check

For each m = 0,...,4, with α_± = α_m^± and r_1 from the table (`certificate_vortex.json`), each program verifies:

* (A) one integration on (0,r_1] with the initial datum α = the whole interval [α_-,α_+]: R > 0 on every step, R(r_1) < 10^{-10}, R'(r_1) < 0; enclosure of ∫_0^{r_1}R² r dr for all these α;
* (B) with α = α_-: beyond r_1, R > 0 on every step until R'(r_-) > 0 at the end r_- of a step;
* (C) with α = α_+: beyond r_1, R' < 0 on every step until R(r_+) < 0 at the end r_+ of a step.

By Lemma 2 there is α_m ∈ (α_-,α_+) with the properties 1 and 2 of the theorem (κ > 1 - 10^{-20} since κ ≥ κ² = 1 - R(r_1)² and R(r_1) < 10^{-10}), and

    ||W_m||² ∈ 2π( ∫_0^{r_1}R² r dr + [0, tail] ),    tail = R(r_1)²(r_1/(2κ) + 1/(4κ²)),  κ² = 1 - R(r_1)²,

where for all quantities the enclosures of (A) are used. (`verify_vortex_int.py` uses the larger value U²(r_1/2 + 1/4)/(1 - U²), U ≥ R(r_1), which is correct since κ² ≤ κ ≤ 1.) Finally each program checks that its enclosures of the
masses and of the ratios ||W_m||²/||W_0||² lie strictly inside the intervals of the theorem, which are also stored in `certificate_vortex.json`, and that no integer lies in the enclosure of a ratio.

Parameters. `verify_vortex_arb.py`: 400 bits, N = 100, first step h = 1/8 with q = the first of 1, 9/8, (9/8)², ... for which (8) holds (the program checks x < 1/2); then in each step q is the first number of this list for which (10)
holds with C = max(|a_0|, |a_1|/q) (upper bounds over the balls), and h is the largest of 1/8, 1/16, ... with qh ≤ 1/8; the last step before r_1 is shortened to end at r_1. `verify_vortex_int.py`: F = 320, K = 80, h = 1/16 for
r ≤ 1, h = 1/8 afterwards. The proof does not depend on these choices. r and h are dyadic rationals and are represented exactly in both programs.

How the numbers α_m were found (not part of the proof): secant method for R'(ρ) = R(ρ)K_m'(ρ)/K_m(ρ), ρ = 42 + m.

Trust. `verify_vortex_arb.py`: Python 3.12, python-flint 0.9.0, FLINT/Arb 3.6.0. `verify_vortex_int.py`: only the integer arithmetic of Python. All checks are `assert` statements; both programs refuse to run with `python3 -O`.

Tests. (1) For m = 0 the two programs reproduce ||W_0||² of `CERT.md`; there the first step and the existence argument (with the energy) are different. (2) If n_m is replaced by n_m + 1 or n_m - 1, both programs stop with a failed
assertion ((B) or (C) fails), for each m = 0,...,4 (`scratch/neg_vortex.py`, `scratch/out_neg_vortex.txt`).

An independent referee run (30 December 2026) confirmed the statements (A), (B), (C) and the intervals of the theorem for m = 0,...,4 with a third rigorous program (variable ln r, a priori boxes of
Moore-Picard type, own integer arithmetic; `referee_vortex/third_log.py`, `referee_vortex/REPORT.md`).

## 7. The ground state

R_0 > 0 and W_0 = R_0(|x|) is a positive radial H¹ solution of -ΔW + W = W³. By the uniqueness theorem for positive radial solutions (M. K. Kwong, Arch. Rational Mech. Anal. 105 (1989), 243-266) W_0 = Q. See Section 7 of `CERT.md` for
the sources in which we have read this statement. Uniqueness is used only for the name Q: without it the theorem says that ||W_m||²/||W_0||² is not an integer, where W_0 is a positive radial solution.

## 8. Printed output

`python3 verify_vortex_arb.py` (CPU time 28 s):

    m = 0:  alpha* in (220620086465074607478363406457894019661027452060219, 220620086465074607478363406457894019661027452060220) / 10^50
      (A) R > 0 on (0,24];  R(24) in [2.6972026e-11 +/- 4.97e-19],  R'(24) in [-2.7528320e-11 +/- 3.35e-19]
      (B) alpha_-: R > 0 on (0,r_-], R'(r_-) in [1.1180e-28 +/- 2.00e-33] > 0 at r_- = 60
      (C) alpha_+: R' < 0 on [24,r_+], R(r_+) in [-8.1473e-28 +/- 1.06e-33] < 0 at r_+ = 475/8
      mass 2 pi int R^2 r dr in [11.7008965245596538786 +/- 5.52e-20]
    m = 1:  alpha* in (125232234878101658149224154736932139491548710893214, 125232234878101658149224154736932139491548710893215) / 10^50
      (A) R > 0 on (0,26];  R(26) in [1.9470240e-11 +/- 8.38e-20],  R'(26) in [-1.9855073e-11 +/- 1.46e-19]
      (B) alpha_-: R > 0 on (0,r_-], R'(r_-) in [1.3840e-27 +/- 3.17e-32] > 0 at r_- = 489/8
      (C) alpha_+: R' < 0 on [26,r_+], R(r_+) in [-2.5526e-28 +/- 4.17e-34] < 0 at r_+ = 123/2
      mass 2 pi int R^2 r dr in [48.2983498561684454346 +/- 2.15e-20]
    m = 2:  alpha* in (17878259986851820539750716144706833044676434601883, 17878259986851820539750716144706833044676434601884) / 10^50
      (A) R > 0 on (0,28];  R(28) in [9.7316553e-12 +/- 2.59e-20],  R'(28) in [-9.9278951e-12 +/- 2.16e-20]
      (B) alpha_-: R > 0 on (0,r_-], R'(r_-) in [1.7791e-27 +/- 2.33e-32] > 0 at r_- = 249/4
      (C) alpha_+: R' < 0 on [28,r_+], R(r_+) in [-1.5787e-28 +/- 3.10e-33] < 0 at r_+ = 493/8
      mass 2 pi int R^2 r dr in [89.75207171196443443316 +/- 8.30e-21]
    m = 3:  alpha* in (1357894634743185173148588586248420174571831072807, 1357894634743185173148588586248420174571831072808) / 10^50
      (A) R > 0 on (0,28];  R(28) in [3.5692338e-11 +/- 8.53e-20],  R'(28) in [-3.6521637e-11 +/- 1.08e-19]
      (B) alpha_-: R > 0 on (0,r_-], R'(r_-) in [3.7237e-27 +/- 3.77e-32] > 0 at r_- = 499/8
      (C) alpha_+: R' < 0 on [28,r_+], R(r_+) in [-9.4329e-27 +/- 1.47e-32] < 0 at r_+ = 495/8
      mass 2 pi int R^2 r dr in [132.423382963786470155 +/- 5.16e-19]
    m = 4:  alpha* in (70212199285504744717868271888955512204384620660, 70212199285504744717868271888955512204384620661) / 10^50
      (A) R > 0 on (0,30];  R(30) in [1.6855353e-11 +/- 2.69e-19],  R'(30) in [-1.7278510e-11 +/- 3.13e-19]
      (B) alpha_-: R > 0 on (0,r_-], R'(r_-) in [4.6455e-26 +/- 3.89e-31] > 0 at r_- = 247/4
      (C) alpha_+: R' < 0 on [30,r_+], R(r_+) in [-2.0482e-26 +/- 7.35e-32] < 0 at r_+ = 125/2
      mass 2 pi int R^2 r dr in [175.5042158676300648385 +/- 1.69e-20]
    mass(1)/mass(0) in [4.1277477973412027218 +/- 4.03e-20]:  strictly between 4 and 5, not an integer
    mass(2)/mass(0) in [7.6705294781112614221 +/- 6.24e-20]:  strictly between 7 and 8, not an integer
    mass(3)/mass(0) in [11.3173706549609907286 +/- 5.25e-20]:  strictly between 11 and 12, not an integer
    mass(4)/mass(0) in [14.9992110005634725691 +/- 8.27e-20]:  strictly between 14 and 15, not an integer
    ALL CHECKS PASSED  (27.5 s, CPU 27.6 s)

`python3 verify_vortex_int.py` (CPU time 23 s):

    m = 0: (A) R > 0 on (0,24], (B) R'(r_-) > 0 at r_- = 60.0, (C) R(r_+) < 0 at r_+ = 59.375;  mass in [11.7008965245596538785991, 11.7008965245596538786552]
    m = 1: (A) R > 0 on (0,26], (B) R'(r_-) > 0 at r_- = 61.125, (C) R(r_+) < 0 at r_+ = 61.5;  mass in [48.2983498561684454345898, 48.2983498561684454346215]
    m = 2: (A) R > 0 on (0,28], (B) R'(r_-) > 0 at r_- = 62.25, (C) R(r_+) < 0 at r_+ = 61.625;  mass in [89.7520717119644344331598, 89.7520717119644344331683]
    m = 3: (A) R > 0 on (0,28], (B) R'(r_-) > 0 at r_- = 62.375, (C) R(r_+) < 0 at r_+ = 61.875;  mass in [132.4233829637864701544847, 132.4233829637864701545988]
    m = 4: (A) R > 0 on (0,30], (B) R'(r_-) > 0 at r_- = 61.75, (C) R(r_+) < 0 at r_+ = 62.5;  mass in [175.5042158676300648384831, 175.5042158676300648385104]
    mass(1)/mass(0) in [4.12774779734120272181, 4.12774779734120272185]:  strictly between 4 and 5, not an integer
    mass(2)/mass(0) in [7.67052947811126142212, 7.67052947811126142217]:  strictly between 7 and 8, not an integer
    mass(3)/mass(0) in [11.31737065496099072854, 11.31737065496099072862]:  strictly between 11 and 12, not an integer
    mass(4)/mass(0) in [14.99921100056347256910, 14.99921100056347256919]:  strictly between 14 and 15, not an integer
    ALL CHECKS PASSED  (22.8 s, CPU 22.8 s)

In the first output [x +/- e] is a ball which contains the exact value.

## 9. What is not proved here

* Uniqueness of the positive decaying solution R for given m ≥ 1. If there were another one, nothing is said about its mass.
* Nothing is said about m ≥ 5, or about vortex states with zeros of R in (0,∞).
* The theorem depends on the correctness of the programs and of the arithmetic below them. This is why there are two programs with different arithmetic, different unknowns and different error estimates.
