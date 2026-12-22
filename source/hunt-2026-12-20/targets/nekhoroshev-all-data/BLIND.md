<!-- Blind reconstruction for P191 (instability of small data). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-f787e552-bd94-5808-a92e-a70323a16da3) that saw only
the statement, not our proof; final message of 12:36 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

VERDICT: RECONSTRUCTED

All parts of the statement - Theorem 1 (i)-(iv), Theorem 2, Theorem 3 - are true.  A complete proof follows.

Output of `date -u` at the start: Tue Dec 22 12:07:16 PM UTC 2026

## 0. The statement (verbatim copy)

Notation. T = R/2piZ. phi is a real-valued function, real analytic in a neighbourhood of 0 in R, and we consider

   (NLS)   i u_t + u_xx = phi(|u|^2) u,   x in T.

u_n = (1/2pi) * integral over T of u e^{-inx} dx are the Fourier coefficients. For a > 0, 0 < s <= 1, 1 <= p <= infinity let

   ||u||_{a,s,p} = || ( e^{a|n|^s} u_n )_{n in Z} ||_{l^p(Z)}.

All data below are small in the norm sum_n |u_n|, and "the solution" is the unique solution that is continuous in time with values in the space of functions with sum_n |u_n| < infinity (as long as this sum stays small). If a norm is infinite, a lower bound for it is regarded as true.

Theorem 1. Let phi''(0) != 0, a > 0, 0 < s <= 1, 1 <= p <= infinity, and let ||.|| = ||.||_{a,s,p}.
(i) For every A > 1 and delta > 0 there is eps_0 > 0 such that for every 0 < eps <= eps_0 there is a trigonometric polynomial u_0 with ||u_0|| <= eps whose solution satisfies ||u(t)|| >= A eps for some 0 < t <= eps^{-4-delta}.
(ii) For every B > 0 there are C, eps_0 > 0 such that for every 0 < eps <= eps_0 there is a trigonometric polynomial u_0 with ||u_0|| <= eps whose solution satisfies ||u(t)|| >= eps^{-B} for some 0 < t <= eps^{-C}.
(iii) If phi'(0) = 0, then in (i) the time eps^{-4-delta} can be replaced by C eps^{-4}, with C = C(A,a,s,phi).
(iv) There is a number theta_s < 1, depending only on s (for s = 1 one can take 6/7), such that for every theta in (theta_s, 1) statement (ii) holds with ||u_0||_{a,s,p} <= eps and ||u(t)||_{theta a,s,p} >= eps^{-B}.

Theorem 2. Let phi be real analytic near 0, a > 0, 0 < s <= 1, ||.|| = ||.||_{a,s,1}. For every A > 1 there are c, eps_0 > 0, depending only on phi and A, such that every u_0 with ||u_0|| <= eps <= eps_0 has a solution with ||u(t)|| <= A eps for all |t| <= c eps^{-4}.

Theorem 3. Theorem 1 remains true if u_0 is required to be odd, and also if u_0 is required to be even.

## Outline

Theorem 2 is one normal form step: the divisors are non-zero integers, and the resonant part of the
cubic term does not change |u_n|.  For Theorems 1 and 3 we take data with large low modes ±κ, ±λ of
size η and a small source ±ν of size γ.  The quintic resonance (λ,-λ,ν) <-> (-κ,-κ,μ) couples the
source linearly to a higher mode μ, with coupling 6hη⁴, h = phi''(0)/2.  The cubic term only shifts
frequencies; if ±κ and ±λ have equal size and γ ≤ const·η², the resulting detuning is O(η⁴), i.e. at
most comparable with the coupling.  So after a time ~ η^{-4} a fixed fraction of γ has moved to the
mode μ > ν, whose weight is much larger.  This is Proposition 5.1 (dynamics, no weights); Section 6
only inserts the weights.  The configuration is symmetric under n -> -n, so the data can be odd or
even, and Theorems 1 and 3 are proved together.  The proof uses only textbook tools (contraction
principle, Gronwall, Taylor's formula, Hamiltonian flows); everything else is proved here.

Below φ = phi; the parameters eps, delta, theta, A, B, a, s, p of the statement keep their names.


## 1. Conventions and elementary facts

Constants.  Near 0 write φ(r) = Σ_{l≥0} φ_l r^l and fix K ≥ 1, depending only on φ, such that
|φ_l| ≤ K^{l+1} for all l.  Put

    g := φ_1 = φ'(0),        h := φ_2 = φ''(0)/2.

C denotes constants ≥ 1 that depend ONLY ON φ and may grow from line to line.  They never depend
on a, s, p, A, eps, on the frequencies κ,λ,ν,μ, the amplitudes η,γ, the sign σ, or the Galerkin
cut-off N used below.  z* is the complex conjugate of z.  e_n(x) = e^{inx}.

Gauge.  If u solves (NLS), then v = e^{iφ_0 t}u solves (NLS) with φ-φ_0 in place of φ, v(0) = u(0),
|v_n(t)| = |u_n(t)|, and φ', φ'' are unchanged.  The theorems involve only u(0) and the |u_n(t)|.
Hence WE ASSUME φ(0) = φ_0 = 0 from now on.

Algebras.  For a ≥ 0, 0 < s ≤ 1 let wt(n) = e^{a|n|^s} ≥ 1 and ||u||_X = Σ_n wt(n)|u_n| (this is
||u||_{a,s,1}), X = {||u||_X < ∞}.  Since |m+n|^s ≤ |m|^s+|n|^s we have wt(m+n) ≤ wt(m)wt(n), so
||uv||_X ≤ ||u||_X ||v||_X and ||u*||_X = ||u||_X.  For a = 0 this is the space W of the statement,
||u||_W = Σ|u_n| ≤ ||u||_X.  Let F(u) = φ(|u|²)u = Σ_{l≥1} φ_l u^{l+1}(u*)^l and ρ_* = (4K)^{-1/2}.
As Σ_l (2l+1)K^{l+1}ρ_*^{2l} < ∞, we get for ||u||_X, ||v||_X ≤ ρ_*, with C independent of a, s:

(1.1)  ||F(u)||_X ≤ C||u||_X³,  ||F(u)-g|u|²u||_X ≤ C||u||_X⁵,  ||F(u)-F(v)||_X ≤ C||u-v||_X.

Solutions.  (e^{it∂²})_{t∈R} is a strongly continuous group of isometries of X.  The contraction
principle for u(t) = e^{it∂²}u_0 - i∫_0^t e^{i(t-τ)∂²}F(u(τ))dτ gives for ||u_0||_X < ρ_* a unique
maximal solution u ∈ C([0,T_max);X) with ||u(t)||_X < ρ_*; the local existence time is bounded below
as long as ||u(t)||_X stays below some ρ' < ρ_*, hence

(1.2)  T_max < ∞  implies  limsup_{t→T_max} ||u(t)||_X = ρ_*.

A solution in X is a solution in W, so by uniqueness in W it is "the solution" of the statement.
If u(t,x) is a solution, so is u*(-t,x) (φ is real), with the same norms.  Finally, for all p,

(1.3)  wt(n)|u_n| ≤ ||u||_{a,s,p} ≤ ||u||_{a,s,1}    (n ∈ Z).


## 2. Proof of Theorem 2

Let X be as above with the given a, s; ||.|| = ||.||_X.  By time reversal we consider t ≥ 0.  Let
||u_0|| ≤ eps, A·eps ≤ ρ_*/2, let u be the maximal X-solution, and let t_1 < T_max be such that
||u(t)|| ≤ A·eps on [0,t_1].  Put v_n(t) = e^{in²t}u_n(t).  Then ||v(t)|| = ||u(t)||,
v ∈ C¹([0,t_1];X), and v_n' = -i e^{in²t}F(u)_n, that is, by (1.1),

(2.1)  v_n' = -ig Σ_{n1-n2+n3=n} e^{-iψt} v_{n1}v*_{n2}v_{n3} + f_n,   ||f|| ≤ C||v||⁵, ||v'|| ≤ C||v||³,
       ψ := n1²-n2²+n3²-n² = -2(n2-n1)(n2-n3).

The terms with ψ = 0 are those with n2 = n1 (then n3 = n) or n2 = n3 (then n1 = n); their sum is
(2M-|v_n|²)v_n, M = Σ_k|v_k|².  All other terms have |ψ| ≥ 2.  Define

    G_n(t) = g Σ_{ψ≠0} ψ^{-1}e^{-iψt} v_{n1}v*_{n2}v_{n3},    y = v - G,     so  ||G|| ≤ C||v||³.

Since (ψ^{-1}e^{-iψt})' = -i e^{-iψt}, integration by parts in every term gives

    y_n' = -iω_n v_n + f_n - g Σ_{ψ≠0} ψ^{-1}e^{-iψt}(v_{n1}v*_{n2}v_{n3})',     ω_n = g(2M-|v_n|²) ∈ R.

(This is done in integrated form on [0,t]; all sums converge absolutely because v ∈ C¹([0,t_1];X), so
sums and integrals may be exchanged.)  Hence y_n' = -iω_n y_n + q_n, where
q_n = -iω_n G_n + f_n - g Σ_{ψ≠0}(...)', and ||q|| ≤ C||v||⁵, because |ω_n| ≤ 2|g| ||v||².  As ω_n is
real, |y_n(t)| ≤ |y_n(0)| + ∫_0^t|q_n|dτ.  Multiplying by wt(n) and summing we get, for t ≤ t_1,

(2.2)  ||u(t)|| = ||v(t)|| ≤ ||v(0)|| + ||G(0)|| + ||G(t)|| + ∫_0^t||q||dτ
                          ≤ eps + C_1(A eps)³ + C_1 t (A eps)⁵,         C_1 = C_1(φ).

Let c = (A-1)/(4C_1A⁵) and eps_0 = min{ρ_*/(2A), ((A-1)/(4C_1A³))^{1/2}}; they depend only on φ, A.
If eps ≤ eps_0 and t ≤ min(t_1, c eps^{-4}), the right side of (2.2) is ≤ eps(1+(A-1)/2) < A eps.
Since ||u_0|| ≤ eps < A eps, the usual continuity argument together with (1.2) shows that
T_max > c eps^{-4} and ||u(t)|| ≤ A eps on [0, c eps^{-4}].                                      QED


## 3. A normal form for the Galerkin systems

3.1 Galerkin systems.  Fix N ≥ 1.  E = E_N = {u = Σ_{|n|≤N} u_n e_n} = C^{2N+1}, ||u|| = Σ|u_n|, Π_N is
the projection onto the modes |n| ≤ N.  In this section all indices run through [-N,N].  For a real
C¹ function G on an open subset of E put

    X_G(u)_n = -i ∂G/∂u*_n,
    {G1,G2} = dG1(X_{G2}) = -i Σ_n (∂G1/∂u_n ∂G2/∂u*_n - ∂G1/∂u*_n ∂G2/∂u_n).

The Galerkin system

(3.1)  i u_t + u_xx = Π_N F(u),   u(t) ∈ E,

is u' = X_H(u) with H = H_2 + Σ_{l≥2} P_{2l},  H_2 = Σ n²|u_n|²,  P_{2l} = (φ_{l-1}/l)(1/2π)∫|u|^{2l}dx.

With ω(v,z) = 2 Im Σ v_n z*_n we have dG(v) = ω(v,X_G).  Differentiating this once more, D²G(v,z) =
ω(v,DX_G z), and D²G is symmetric.  So along the flow Φ^t_χ of X_χ, for two solutions V_1,V_2 of
V' = DX_χ V, d/dt ω(V_1,V_2) = -D²χ(V_2,V_1) + D²χ(V_1,V_2) = 0: the maps Φ^t_χ are symplectic.  Hence,
for Φ a composition of such maps,

(3.2)  X_{G∘Φ}(w) = DΦ(w)^{-1} X_G(Φ(w)),      d/dt (G∘Φ^t_χ) = {G,χ}∘Φ^t_χ.

3.2 The classes 𝒫_l.  For α,β ∈ [-N,N]^l let u_α = Π u_{α_i}, u*_β = Π u*_{β_i}, ψ(α,β) = Σα_i² - Σβ_i² ∈ Z.
𝒫_l is the set of the polynomials P(u) = Σ P_{α,β} u_α u*_β, summed over the (α,β) with Σα_i = Σβ_i,
such that (S1) P_{α,β} is symmetric in the α_i and in the β_i; (S2) (P_{α,β})* = P_{β,α}, i.e. P is
real; (S3) P_{-α,-β} = P_{α,β}, i.e. P(Su) = P(u), (Su)_n := u_{-n}.  |P| := max|P_{α,β}|.
By (S1) the polynomial P determines its coefficients P_{α,β}.
P_{2l} ∈ 𝒫_l, all its coefficients are φ_{l-1}/l; so they are g/2 for P_4 and h/3 for P_6.  By (S1)

(3.3)  ∂P/∂u*_n = l Σ P_{α,(β',n)} u_α u*_{β'},   sum over α ∈ [-N,N]^l, β' ∈ [-N,N]^{l-1}, Σα_i = Σβ'_i + n.

Lemma 3.1. Let P ∈ 𝒫_l, Q ∈ 𝒫_m.
(a) ||X_P(u)|| ≤ l|P| ||u||^{2l-1},   ||DX_P(u)v|| ≤ l(2l-1)|P| ||u||^{2l-2}||v||.
(b) {P,Q} ∈ 𝒫_{l+m-1} and |{P,Q}| ≤ 2lm|P||Q|.
(c) {H_2,P} = Σ iψ(α,β)P_{α,β} u_α u*_β.
Proof. (a) In (3.3) every (α,β') occurs for at most one n; so Σ_n|∂P/∂u*_n| ≤ l|P| ||u||^{2l-1}; for the
derivative apply the product rule.  (b) -iΣ_n ∂P/∂u_n ∂Q/∂u*_n = -i lm Σ P_{(α',n),β} Q_{ξ,(ζ',n)}
u_{α'}u_ξ u*_β u*_{ζ'}, where n = Σβ_i - Σα'_i is determined by (α',β) (the coefficient is 0 if |n| > N).
Averaging the coefficients over the permutations of (α',ξ) and of (β,ζ') gives symmetric coefficients
bounded by lm|P||Q|, and Σα'+Σξ = Σβ+Σζ'.  The other half is similar.  {P,Q} is real, and S-invariant
since P and Q are.
(c) Along u_n' = -in²u_n one has (u_αu*_β)' = -iψ(α,β)u_αu*_β; so {P,H_2} = -Σ iψ P_{α,β}u_αu*_β.   QED

Homological equation.  For P ∈ 𝒫_l let P^res be the part of P with ψ(α,β) = 0, and let χ(P) have the
coefficients iP_{α,β}/ψ(α,β) if ψ ≠ 0, and 0 if ψ = 0.  Then χ(P) ∈ 𝒫_l, |χ(P)| ≤ |P| since |ψ| ≥ 1, and

(3.4)  {H_2,χ(P)} = P^res - P.

Lemma 3.2. Let K_1 ≥ 1, let ρ_1 ∈ (0,1/2] satisfy 28K_1(2ρ_1)² ≤ 1/2, and χ ∈ 𝒫_l, 2 ≤ l ≤ 4, |χ| ≤ K_1.
For ||w|| ≤ ρ_1, |t| ≤ 1, Φ^t_χ(w) exists, ||Φ^t_χ(w)|| ≤ 2||w||, ||Φ^t_χ(w)-w|| ≤ 32K_1||w||³, and the
operators DΦ^t_χ(w), DΦ^t_χ(w)^{-1} have norm ≤ 2.  Φ^t_χ commutes with S and with w -> -w.
Proof. For ||u|| ≤ 2ρ_1 ≤ 1 Lemma 3.1(a) gives ||X_χ(u)|| ≤ 4K_1||u||³ ≤ ||u||/2 and ||DX_χ(u)|| ≤ 1/2.  So
||Φ^t_χ(w)|| ≤ e^{1/2}||w|| < 2ρ_1 (the solution cannot leave the ball), the variational equation gives
the bound e^{1/2} ≤ 2 forward and backward, and ||Φ^t_χ(w)-w|| ≤ 4K_1(2||w||)³.  χ is invariant under S
and under u -> -u, so X_χ commutes with these two linear maps.                                  QED

Proposition 3.3. There are ρ_0 ∈ (0,1/16] and C_0 ≥ 1, depending only on φ (not on N), and real
analytic maps Φ: {||w|| ≤ 8ρ_0} -> {||u|| ≤ ρ_*}, Φ⁻: {||u|| ≤ ρ_0} -> {||w|| ≤ 8ρ_0} such that:
(a) Φ(Φ⁻(u)) = u;  ||Φ(w)-w|| ≤ C_0||w||³,  ||Φ⁻(u)-u|| ≤ C_0||u||³;  Φ, Φ⁻ commute with S and with
    -1.  If w(t) solves w' = X_{H∘Φ}(w) in {||w|| < 8ρ_0}, then u(t) = Φ(w(t)) solves (3.1).
(b) H∘Φ = H_2 + Z_4 + Z_6 + Z_8 + R, where Z_{2l} ∈ 𝒫_l, |Z_{2l}| ≤ C_0, the coefficients of Z_{2l} at
    (α,β) vanish unless ψ(α,β) = 0, and ||X_R(w)|| ≤ C_0||w||⁹ for ||w|| ≤ 8ρ_0.
(c) Z_4 = gM² - (g/2)Σ|w_n|⁴, M = Σ|w_n|²;  so ∂Z_4/∂w*_n = g(2M-|w_n|²)w_n.
(d) Let α,β ∈ Z³, Σα_i = Σβ_i, Σα_i² = Σβ_i², α_i ≠ β_j for all i,j, and N ≥ 3max(|α_i|,|β_j|).  Then the
    coefficient of Z_6 at (α,β) is exactly h/3.
Proof. Say that a real function G on a ball around 0 is O_9 if ||X_G(w)|| ≤ C||w||⁹ there.
By Lemma 3.1(a), P ∈ 𝒫_l with l ≥ 5, |P| ≤ C is O_9 on the unit ball.  By (3.2) and Lemma 3.2, if G is
O_9 on {||u|| ≤ 2ρ}, ρ ≤ ρ_1, then G∘Φ^t_χ is O_9 on {||w|| ≤ ρ}, uniformly in |t| ≤ 1.  So each of the
three steps below halves the radius of the ball on which the remainder is O_9.
P_{≥10} := Σ_{l≥5}P_{2l} is O_9 on {||u|| ≤ ρ_*}: X_{P≥10}(u) = -iΠ_N Σ_{l≥4} φ_l|u|^{2l}u.
Taylor's formula for a polynomial G and ad_χ G := {G,χ} reads, by (3.2),

    G∘Φ^1_χ = Σ_{j<J} (1/j!) ad_χ^j G + ∫_0^1 ((1-t)^{J-1}/(J-1)!) (ad_χ^J G)∘Φ^t_χ dt.

If χ ∈ 𝒫_m, ad_χ maps 𝒫_l into 𝒫_{l+m-1}; so for G ∈ 𝒫_l the integral is O_9 as soon as l+J(m-1) ≥ 5.  For
G = H_2 and χ = χ(P), P ∈ 𝒫_m, one has ad_χ H_2 = P^res-P ∈ 𝒫_m by (3.4), so 1+J(m-1) ≥ 5 suffices.

Step 1: χ_4 = χ(P_4), Z_4 = P_4^res, Φ_1 = Φ^1_{χ_4}.  By (3.4) ad H_2 = Z_4-P_4, and with ad = ad_{χ_4}
  H_2∘Φ_1 = H_2 + (Z_4-P_4) + (1/2)ad(Z_4-P_4) + (1/6)ad²(Z_4-P_4) + O_9,
  P_4∘Φ_1 = P_4 + ad P_4 + (1/2)ad²P_4 + O_9,  P_6∘Φ_1 = P_6 + ad P_6 + O_9,  P_8∘Φ_1 = P_8 + O_9,
  P_{≥10}∘Φ_1 = O_9.
Sum:  H∘Φ_1 = H_2 + Z_4 + Q_6 + Q_8 + O_9,  Q_6 = P_6 + (1/2){P_4+Z_4,χ_4} ∈ 𝒫_3,  Q_8 ∈ 𝒫_4.
Step 2: χ_6 = χ(Q_6), Z_6 = Q_6^res, Φ_2 = Φ^1_{χ_6} (ad_{χ_6} raises l by 2).
  H_2∘Φ_2 = H_2 + (Z_6-Q_6) + O_9,  Z_4∘Φ_2 = Z_4 + {Z_4,χ_6} + O_9,  Q_6∘Φ_2 = Q_6 + O_9,
  Q_8∘Φ_2 = Q_8 + O_9.  Sum:  H∘Φ_1∘Φ_2 = H_2 + Z_4 + Z_6 + Q'_8 + O_9,  Q'_8 = Q_8 + {Z_4,χ_6} ∈ 𝒫_4.
Step 3: χ_8 = χ(Q'_8), Z_8 = (Q'_8)^res, Φ_3 = Φ^1_{χ_8} (ad_{χ_8} raises l by 3).  In the same way
  H∘Φ_1∘Φ_2∘Φ_3 = H_2 + Z_4 + Z_6 + Z_8 + O_9.
By Lemma 3.1(b) and |χ(P)| ≤ |P| all polynomials here have |.| ≤ C, independently of N.  Let K_1 be a
common bound for |χ_4|,|χ_6|,|χ_8|, take ρ_1 ≤ ρ_* as in Lemma 3.2, ρ_0 = ρ_1/64, Φ = Φ_1∘Φ_2∘Φ_3 and
Φ⁻ = Φ_3^{-1}∘Φ_2^{-1}∘Φ_1^{-1} (flows at time -1).  Each factor at most doubles the norm; so Φ⁻ is defined on
{||u|| ≤ ρ_0} with values in {||w|| ≤ 8ρ_0}, and Φ on {||w|| ≤ 8ρ_0} = {||w|| ≤ ρ_1/8} with values in
{||u|| ≤ ρ_1}.  This gives (b) and the first statements of (a).  The last statement of (a) is (3.2):
u' = DΦ(w)w' = X_H(Φ(w)).
(c) α_1+α_2 = β_1+β_2 and α_1²+α_2² = β_1²+β_2² hold iff {α_1,α_2} = {β_1,β_2}; hence
Z_4 = (g/2)(2M² - Σ|w_n|⁴).
(d) Write P_4 = Z_4 + P_4^nr.  Then Q_6 = P_6 + {Z_4,χ_4} + (1/2){P_4^nr,χ_4}.  P_6 contributes h/3.
Along the flow of X_{Z_4}: w_n' = -iω_n w_n with ω_n = g(2M-|w_n|²).  So {Z_4,χ_4} is a linear combination
of monomials w_αw*_β|w_n|² with ψ(α,β) ≠ 0: no resonant monomial occurs.  Now consider
(1/2){P_4^nr,χ_4} at (α,β).  For i,j ∈ {1,2,3} let α_{i'},α_{i''} be the two other entries of α and

    n_ij = α_{i'}+α_{i''}-β_j,   ψ_ij = α_{i'}²+α_{i''}²-β_j²-n_ij² = -2(β_j-α_{i'})(β_j-α_{i''}) ≠ 0.

|n_ij| ≤ N by assumption.  By resonance, the quadruple formed by α_i, n_ij and the two other β's has
α_i²+n_ij²-β_{j'}²-β_{j''}² = -ψ_ij ≠ 0.  P_4^nr has coefficients g/2, χ_4 has ig/(2ψ).  Hence (formula in
the proof of Lemma 3.1(b) with l = m = 2; averaging over permutations = averaging over the 9 pairs
(i,j)) the coefficient of (1/2){P_4^nr,χ_4} at (α,β) is

    (1/2)(-i)(4/9)Σ_{i,j} (g/2)(ig/2)[1/ψ_ij - 1/(-ψ_ij)] = (g²/9)Σ_{i,j} 1/ψ_ij
        = -(g²/18) Σ_j Σ_i 1/((β_j-α_{i'})(β_j-α_{i''})) = -(g²/18) Σ_j (3β_j-Σ_iα_i)/A(β_j),

where A(x) = (x-α_1)(x-α_2)(x-α_3).  Let B(x) = (x-β_1)(x-β_2)(x-β_3).  Since Σα_i = Σβ_i and Σα_i² = Σβ_i²,
A-B is a constant c_0, so A(β_j) = c_0 for j = 1,2,3, and c_0 ≠ 0 because α_i ≠ β_j.  The sum is
(1/c_0)(3Σβ_j - 3Σα_i) = 0.                                                                    QED


## 4. The resonances

Definition.  A quadruple of positive integers (κ,λ,ν,μ) is admissible if, for r = 9/2 or for an odd
integer r ≥ 7,

    λ = rκ,   ν = (r²-3)κ/2,   μ = (r²+1)κ/2 = ν + 2κ.

Then κ < λ < ν < μ and

(4.1)  λ + (-λ) + ν = (-κ) + (-κ) + μ,        λ² + λ² + ν² = κ² + κ² + μ².

Examples: (κ, 7κ, 23κ, 25κ) for κ ≥ 1 (r = 7);  (8k, 36k, 69k, 85k) for k ≥ 1 (r = 9/2).
Put L = {±κ,±λ} ("low modes") and V = {±ν,±μ}.  L and V are disjoint.

Lemma 4.1. Let (κ,λ,ν,μ) be admissible, l ∈ {3,4}, α,β ∈ Z^l, Σα_i = Σβ_i, Σα_i² = Σβ_i².
(1) If all entries of α and β are in L, then β is a permutation of α.
(2) If l = 3, it is impossible that exactly one of the six entries is outside L.
(3) Let l = 3, let exactly two of the six entries be outside L, and at least one of these two in V.
    Then β is a permutation of α, or, up to the order inside α and inside β and up to exchanging α
    and β,  α = (ελ,-ελ,εν), β = (-εκ,-εκ,εμ) with ε = 1 or ε = -1.  In all cases both exceptional
    entries are in V.
Proof.  Divide all entries by κ.  Then L = {±1,±r}, V = {±ν_1,±μ_1}, 2ν_1 = r²-3, 2μ_1 = r²+1, and the
entries outside L are real numbers.  Note r ≥ 9/2.
(1) Let m be the number of entries ±r of α.  Then Σα_i² = l + m(r²-1), so β has as many entries ±r.
Let m_+, k_+ be the numbers of entries +r, +1 of α, and m'_+, k'_+ those of β.  Then Σα_i =
r(2m_+-m) + 2k_+-(l-m), so r(m_+-m'_+) = k'_+-k_+.  If m_+ ≠ m'_+, then m ≥ 1 and |k'_+-k_+| ≤ l-m ≤ 3 < r, a
contradiction.  So m_+ = m'_+ and k_+ = k'_+.
(2) Suppose α = (x,α_2,α_3), x ∉ L, all other entries in L (the case of β is the same).  Let d be the
number of entries ±r of β minus that of (α_2,α_3).  Then x² = 1+d(r²-1).  d < 0 gives x² < 0; d = 0 gives
x = ±1, d = 1 gives x = ±r, which are in L.  So d ∈ {2,3}.  Write x = Σβ_j-α_2-α_3 = Ur+W, where Ur
collects the entries ±r; after a change of all signs U ≥ 0.
d = 3: β has three entries ±r, α_2,α_3 = ±1, so U ∈ {1,3}, |W| ≤ 2, and x² = 3r²-2.  If U = 1, then
x² ≤ (r+2)² < 3r²-2, because 3r²-2-(r+2)² = 2(r-3)(r+1) > 0.  If U = 3, then x² ≥ (3r-2)² =
3r²-2+6(r-1)² > 3r²-2.  Contradiction.
d = 2: x² = 2r²-1.  Either β has two entries ±r and α_2,α_3 = ±1 (U ∈ {0,2}, W ∈ {±1,±3}), or β has three
and (α_2,α_3) has one (U ∈ {0,2,4}, W = ±1).  U = 0: x² ≤ 9 < 2r²-1.  U = 4: x² ≥ (4r-1)² > 2r²-1.
U = 2: (2r+W)² = 2r²-1 means r²+2Wr+(W²+1)/2 = 0, so W < 0, and (r-1)² = 0 for W = -1,
(r-1)(r-5) = 0 for W = -3.  Since r ≠ 1, 5, contradiction.
(3) Let x ∈ V be one exceptional entry and y the other.  Exchanging α,β and changing all signs we may
assume that x is an entry of α and x > 0; so 2x = r²-3 or 2x = r²+1.
Case A: y is an entry of α.  Then x² ≤ Σβ_j²-1 ≤ 3r²-1.  But 4x² ≥ (r²-3)² and (r²-3)²-4(3r²-1) =
r²(r²-18)+13 > 0 since r² ≥ 81/4.  Contradiction.
Case B: α = (x,α_2,α_3), β = (y,β_2,β_3) with α_2,α_3,β_2,β_3 ∈ L.  Put q = y-x = α_2+α_3-β_2-β_3 and let d
be the number of entries ±r in (α_2,α_3) minus that in (β_2,β_3).  Then

(4.2)  q(2x+q) = y²-x² = α_2²+α_3²-β_2²-β_3² = d(r²-1),     d ∈ {-2,-1,0,1,2}.

If q = 0, then (4.2) is 0, and {α_2,α_3}, {β_2,β_3} have equal sums and equal sums of squares; so they
coincide, y = x, and β is a permutation of α.  Let now q ≠ 0.
 d = 0:  By (4.2) |q| = 2x ∈ {r²-3, r²+1}.  Since (|α_2|,|α_3|) is a permutation of (|β_2|,|β_3|), |q| is one
of 0, 2, 4, 2r-2, 2r, 2r+2, 4r.  For r ≥ 7, r²-3 > 4r; for r = 9/2 these numbers are 0,2,4,7,9,11,18, but
2x ∈ {17.25, 21.25}.  Contradiction.
 d = ±1:  up to exchange {|α_2|,|α_3|} = {r,c}, {|β_2|,|β_3|} = {1,c}, c ∈ {1,r}; so q = ±r±1+q' with
q' ∈ {0,±2c}, and |q| ∈ {r-3,r-1,r+1,r+3,3r-1,3r+1}.
 If r ≥ 7, then |2x+q| ≥ r²-3-(3r+1) = (r-4)(r+1) > 0, so |q(2x+q)| ≥ (r-3)(r-4)(r+1) > (r-1)(r+1),
since (r-3)(r-4)-(r-1) = r²-8r+13 > 0.  This contradicts (4.2).
 If r = 9/2, multiply all entries by 8: L = {±8,±36}, x ∈ {69,85}, q = ±36±8+q', q' ∈ {0,±16,±72}; so
q = 4q_1 with q_1 odd.  (4.2) becomes 8q_1(x+2q_1) = ±(36²-8²) = ±8·154, but q_1(x+2q_1) is odd and 154 is
even.  Contradiction.
 d = ±2:  |α_2| = |α_3| = r, |β_2| = |β_3| = 1 (d = 2) or conversely (d = -2).  So |q| ∈ {2,2r-2,2r,2r+2}.
 If |q| ≥ 2r-2, then |2x+q| ≥ r²-3-(2r+2) = r²-2r-5 > 0 and |q(2x+q)| ≥ 2(r-1)(r²-2r-5) > 2(r-1)(r+1),
since r²-3r-6 > 0 for r ≥ 9/2.  This contradicts (4.2).
 If q = 2, (4.2) reads 2(2x+2) = d(r²-1); so d = 2, 2x = r²-3, x = ν_1, y = μ_1; since α_2+α_3 ∈ {0,±2r}
and β_2+β_3 ∈ {0,±2}, q = 2 forces α_2+α_3 = 0 and β_2 = β_3 = -1.
 If q = -2, (4.2) reads -2(2x-2) = d(r²-1); d = 2 would give 2x = 3-r² < 0, so d = -2, 2x = r²+1,
x = μ_1, y = ν_1, and in the same way α_2 = α_3 = -1, β_2+β_3 = 0.
These are the exceptional resonances with ε = 1; undoing the change of signs gives also ε = -1.  QED


## 5. The transfer proposition

Let h ≠ 0 and T_0 := π/(12|h|).

Proposition 5.1. There are ϖ ∈ (0,1] and c_2 ∈ (0,1), depending only on φ, such that the following
holds.  Let (κ,λ,ν,μ) be admissible, σ ∈ {1,-1}, and let η, γ > 0 satisfy

(5.1)  η + γ/η + η³/γ + |g|γ²/η⁴ ≤ ϖ.

Then the solution u of (NLS) with the initial value

(5.2)  u_0 = η(e_κ + σe_{-κ} + e_λ + σe_{-λ}) + γ(e_ν + σe_{-ν})

exists on [0,T], T := T_0η^{-4}, ||u(t)||_W ≤ 6η there, and |u_μ(t_*)| ≥ c_2γ for some t_* ∈ (0,T].
(u_0 is an even trigonometric polynomial if σ = 1, and an odd one if σ = -1.)

Proof.  Step 0.  Fix N ≥ 3μ and Φ, Φ⁻, Z_{2l}, R from Proposition 3.3.  By the invariance under S and -1
the flow of H∘Φ preserves E^σ = {w ∈ E_N : w_{-n} = σw_n for all n}.  For w ∈ E^σ put
D = Σ_{n∉L}|w_n|, Q = Σ_{n∉L∪V}|w_n|; so ||w|| = 2|w_κ|+2|w_λ|+D and D = 2|w_ν|+2|w_μ|+Q.

Step 1: the equations.  Claim: on E^σ ∩ {||w|| ≤ 8ρ_0} the system w' = X_{H∘Φ}(w) has the form

(5.3)  i w_n' = Ω_n w_n + E_n   (n = κ,λ),         |E_n| ≤ C(||w||³D² + ||w||⁶D + ||w||⁹),
(5.4)  i w_ν' = Ω_ν w_ν + 6hσ w_κ²(w_λ*)² w_μ + E_ν,
       i w_μ' = Ω_μ w_μ + 6hσ (w_κ*)²w_λ² w_ν + E_μ,       |E_ν|+|E_μ| ≤ C(||w||³D² + ||w||⁷),
(5.5)  i w_n' = Ω_n w_n + E_n   (n ∉ L∪V),        Σ_{n∉L∪V}|E_n| ≤ C(||w||⁴Q + ||w||³D² + ||w||⁷),
(5.6)  Ω_n = n² + g(2M-|w_n|²) + U_n(|w_κ|²,|w_λ|²) + V_n,     M = Σ_k|w_k|²,

where U_n is a real quadratic form with coefficients bounded by C and V_n is real, |V_n| ≤ C||w||⁶, for
n = κ,λ,ν,μ; U_n = V_n = 0 for n ∉ L∪V.
Indeed, i w_n' = n²w_n + ∂(Z_4+Z_6+Z_8+R)/∂w*_n.  Z_4 gives g(2M-|w_n|²)w_n, and R contributes at most
C_0||w||⁹ in total.  By (3.3) ∂Z_6/∂w*_n is 3 times the sum of (coefficient)·w_αw*_{β'} over the resonant
(α,(β',n)), α ∈ Z³, β' ∈ Z².  Sort the terms by the number m of the 5 factors with index outside L.
 m ≥ 2: the sum over all n of these terms is at most 3C_0·10·||w||³D².
 m = 0: by Lemma 4.1(1),(2) n ∈ L and α is a permutation of (β',n).  Then w_αw*_{β'} =
   |w_{β'_1}|²|w_{β'_2}|²w_n, and the coefficient is real, since Z_{α,β} = Z_{β,α} = (Z_{α,β})* if β is a
   permutation of α.  These terms form U_n w_n (recall |w_{-k}| = |w_k|).
 m = 1: by Lemma 4.1(2) n ∉ L.  If n ∈ V, Lemma 4.1(3) leaves the terms where α is a permutation of
   (β',n), β' ∈ L²; they form U_n w_n as before; and the exceptional resonances.  For n = μ the latter have
   β' = (-κ,-κ) and α one of the 6 permutations of (λ,-λ,ν); by Prop. 3.3(d) they give
   3·6·(h/3)w_λw_{-λ}w_ν(w*_{-κ})² = 6hσ w_λ²w_ν(w_κ*)².  For n = ν, β' is one of the 2 permutations of
   (λ,-λ) and α one of the 3 permutations of (-κ,-κ,μ); they give 3·2·3·(h/3)w_{-κ}²w_μ w*_λw*_{-λ} =
   6hσ w_κ²w_μ(w_λ*)².  If n ∉ L∪V, then by Lemma 4.1(3) the factor with index outside L does not
   have its index in V; so the sum of these terms over n ∉ L∪V is at most 3C_0·5·||w||⁴Q.
∂Z_8/∂w*_n consists of 4·(coefficient)·(7 factors).  The sum over n is ≤ 4C_0||w||⁷; this suffices for
n ∉ L.  For n ∈ L the terms with a factor outside L are at most 4C_0·7||w||⁶D, and by Lemma 4.1(1)
the others are of the form (real)·w_n, and form V_n w_n.  This proves the claim.

Step 2: a priori bounds.  In Steps 2-4 "ϖ small" means: smaller than a positive number depending only
on φ; there will be finitely many such conditions, and ϖ is fixed at the end so that all of them hold.
Note γ ≤ ϖη, η³ ≤ ϖγ, η ≤ ϖ.  We have ||u_0|| = 4η+2γ ≤ 6η ≤ ρ_0.  Let w(t) be the solution of
w' = X_{H∘Φ}(w) with w(0) = Φ⁻(u_0) ∈ E^σ.  Then

(5.7)  ||w(0)-u_0|| ≤ C_0(6η)³ ≤ Cη³ ≤ Cϖγ.

Let T_1 ∈ (0,T] be maximal such that w exists and ||w|| < 7η (≤ 8ρ_0), D < 5γ on [0,T_1); at t = 0 this
holds by (5.7), for ϖ small.  Recall Tη⁴ = T_0 ≤ C.  On [0,T_1) we get:
(i) By (5.3), since Ω_n is real, | |w_n(t)|-|w_n(0)| | ≤ ∫|E_n| ≤ CT(η³γ²+η⁶γ+η⁹) for n = κ,λ.  So

(5.8)  | |w_n(t)|²-|w_n(0)|² | ≤ C(γ²+η³γ+η⁶),    | |w_n(t)|²-η² | ≤ C(γ²+η⁴)     (n = κ,λ),

    because | |w_n(0)|²-η² | ≤ Cη⁴ by (5.7), η³γ ≤ η⁴ and η⁶ ≤ η⁴.  In particular | |w_n(t)|-η | ≤ Cϖη.
(ii) By (5.5), Q(t) ≤ Q(0)+∫_0^t C(η⁴Q+η³γ²+η⁷)dτ, so by Gronwall Q(t) ≤ e^{CT_0}(Cη³+CT(η³γ²+η⁷)) ≤
    C(η³+γ²/η) ≤ Cϖγ.
(iii) In d/dt(|w_ν|²+|w_μ|²) = 2Im(w_ν* iw_ν' + w_μ* iw_μ') the two coupling terms of (5.4) are complex
    conjugates of each other and cancel.  So the Euclidean length of (w_ν,w_μ) grows at most at the rate
    |E_ν|+|E_μ|, and (|w_ν|²+|w_μ|²)^{1/2} ≤ γ+Cη³+CT(η³γ²+η⁷) ≤ γ(1+Cϖ).
Hence D ≤ 2√2·γ(1+Cϖ)+Cϖγ < 4γ and ||w|| ≤ 4η(1+Cϖ)+4γ < 5η for ϖ small.  By continuity T_1 = T, and
on [0,T]: ||w|| ≤ 5η, D ≤ 4γ, η/2 ≤ |w_κ|,|w_λ| ≤ 2η, (5.8), and |E_ν|+|E_μ| ≤ C(η³γ²+η⁷).
By Prop. 3.3(a), u^N(t) := Φ(w(t)) is the solution of (3.1) with u^N(0) = u_0, and

(5.9)  ||u^N(t)-w(t)|| ≤ Cη³ ≤ Cϖγ,     ||u^N(t)|| ≤ 6η      (0 ≤ t ≤ T).

Step 3: the two-level system.  Write w_κ = |w_κ|e^{-iϑ_κ}, w_λ = |w_λ|e^{-iϑ_λ} with C¹ functions ϑ_κ, ϑ_λ.
(5.3) gives ϑ_n' = Ω_n + Re(E_n e^{iϑ_n})/|w_n| (n = κ,λ).  Put x = w_ν exp(i∫_0^tΩ_ν), y = w_μ exp(i∫_0^tΩ_μ).
Then (5.4) becomes

(5.10)  i x' = J y + E'_ν,   i y' = J* x + E'_μ,    J = 6hσ|w_κ|²|w_λ|² e^{iΘ},  |E'_ν| = |E_ν|, |E'_μ| = |E_μ|,
        Θ = 2ϑ_λ - 2ϑ_κ + ∫_0^t(Ω_ν-Ω_μ)dτ.

We compute Θ' = 2Ω_λ-2Ω_κ+Ω_ν-Ω_μ + O(η^{-1}(|E_κ|+|E_λ|)) from (5.6).  The terms n² cancel by (4.1), the
terms 2gM cancel, and with the real quadratic form U := 2U_λ-2U_κ+U_ν-U_μ,

    Θ' = 2g(|w_κ|²-|w_λ|²) + g(|w_μ|²-|w_ν|²) + U(|w_κ|²,|w_λ|²) + O(η⁶+η²γ²+η⁵γ+η⁸).

Let Δ_0 := 2g(|w_κ(0)|²-|w_λ(0)|²) + U(η²,η²).  By (5.7), |Δ_0| ≤ C_2η⁴ with C_2 = C_2(φ).  By (5.8),

    |Θ'-Δ_0| ≤ C|g|(γ²+η³γ+η⁶) + C|g|γ² + Cη²(γ²+η⁴) + C(η⁶+η²γ²+η⁵γ+η⁸) ≤ Cϖη⁴,

since |g|γ² ≤ ϖη⁴, η³γ ≤ ϖη⁴, η²γ² ≤ ϖη⁴, η⁶ ≤ ϖη⁴.  So |Θ(t)-Θ(0)-Δ_0t| ≤ Cϖη⁴T ≤ Cϖ on [0,T].  With
(5.8) also ||w_κ|²|w_λ|²-η⁴| ≤ Cη²(γ²+η⁴) ≤ Cϖη⁴.  Hence

(5.11)  |J(t)-J_0(t)| ≤ Cϖη⁴,    J_0(t) := b_0 e^{i(Θ(0)+Δ_0t)},   b_0 := 6hση⁴      (0 ≤ t ≤ T).

Let (x_0,y_0) solve i x_0' = J_0y_0, i y_0' = (J_0)* x_0, x_0(0) = γ, y_0(0) = 0.  Then |x_0|²+|y_0|² = γ².  Putting
x_0 = e^{i(Θ(0)+Δ_0t)/2}X, y_0 = e^{-i(Θ(0)+Δ_0t)/2}Y we get iX' = (Δ_0/2)X+b_0Y, iY' = b_0X-(Δ_0/2)Y.  The
square of this matrix is ω²·Id, ω := (b_0²+Δ_0²/4)^{1/2}; so Y(t) = -i(b_0/ω)sin(ωt)X(0) and

    |y_0(t_N)| = γ|b_0|/ω ≥ 4c_2γ  at t_N := π/(2ω) ≤ π/(2|b_0|) = T,    4c_2 := 6|h|/(36h²+C_2²/4)^{1/2}.

The difference (x-x_0,y-y_0) satisfies (5.10) with E'_ν, E'_μ replaced by E'_ν+(J-J_0)y_0, E'_μ+(J-J_0)* x_0.
The homogeneous system is Hermitian, so its evolution is unitary, and by (5.7), (5.11), for t ≤ T,

    |y-y_0| ≤ |x(0)-γ|+|y(0)| + ∫_0^T(|E_ν|+|E_μ|+2|J-J_0|γ)dτ ≤ Cη³+CT(η³γ²+η⁷)+CTϖη⁴γ ≤ Cϖγ.

So |w_μ(t_N)| = |y(t_N)| ≥ (4c_2-Cϖ)γ, and by (5.9) |u^N_μ(t_N)| ≥ (4c_2-Cϖ)γ ≥ c_2γ for ϖ small.

Step 4: N -> ∞.  Now fix ϖ so that all conditions above hold and 7ϖ < ρ_*; so 7η < ρ_*.  This ϖ
depends only on φ, since the constants C in Steps 1-3 do.  Let u be the maximal
W-solution of (NLS) with u(0) = u_0 (Section 1), and let T' ≤ min(T,T_max) be maximal such that ||u|| < 7η
on [0,T').  By Duhamel's formula and (1.1), for t < T' and N ≥ 3μ,

    ||u(t)-u^N(t)|| ≤ ∫_0^{T'}||(1-Π_N)F(u(τ))||dτ + C∫_0^t||u-u^N||dτ.

The first integral tends to 0 as N -> ∞ (dominated convergence).  By Gronwall u^N -> u uniformly on
[0,T'), so ||u|| ≤ 6η on [0,T') by (5.9).  By continuity and (1.2), T' = T < T_max, and u^N -> u uniformly
on [0,T].  If t_* ∈ [0,T] is a limit point of the t_N, then |u_μ(t_*)| ≥ c_2γ > 0.  As u_μ(0) = 0, t_* > 0. QED


## 6. Proof of Theorem 1 and Theorem 3

6.1 Preparations.  Let φ''(0) ≠ 0, i.e. h ≠ 0, and let ϖ, c_2, T_0 be as in Proposition 5.1; they depend
only on φ.  We use two choices of γ.
(6.1)  γ = c_1η²,  c_1 := min{1,(ϖ/(2|g|))^{1/2}} (c_1 = 1 if g = 0),  0 < η ≤ η_1 := c_1ϖ/6.
       Then (5.1) holds: η+γ/η+η³/γ = η+c_1η+η/c_1 ≤ 3η/c_1 ≤ ϖ/2 and |g|γ²/η⁴ = |g|c_1² ≤ ϖ/2.
(6.2)  If g = φ'(0) = 0:  γ = c_3η, c_3 := ϖ/3, 0 < η ≤ ϖ/3.  Then (5.1) holds:
       η+γ/η+η³/γ = η+ϖ/3+3η²/ϖ ≤ ϖ.
Let wt(n) = e^{a|n|^s}.  By (1.3), for the data (5.2), all p ∈ [1,∞] and all b > 0,

(6.3)  ||u_0||_{a,s,p} ≤ 4η wt(λ) + 2γ wt(ν),    ||u(t_*)||_{b,s,p} ≥ c_2γ e^{bμ^s},    0 < t_* ≤ T_0η^{-4}.

σ ∈ {1,-1} is free, so u_0 can be taken even, and can be taken odd.  Hence what follows proves
Theorem 1 and Theorem 3 at the same time.  We write Λ = log(1/eps).

6.2 Proof of (iii).  Let g = 0.  Use r = 7, the quadruple (k,7k,23k,25k), and (6.2).  As λ < ν and
4+2c_3 ≤ 6, ||u_0||_{a,s,p} ≤ 6η wt(23k).  Given A > 1 let k ≥ 1 be the least integer with
c_2c_3 exp(ak^s(25^s-23^s)) ≥ 6A;  k = k(A,a,s,φ).  For 0 < eps ≤ eps_0 := ϖ/3 let η = eps/(6wt(23k)).
Then ||u_0||_{a,s,p} ≤ eps, ||u(t_*)||_{a,s,p} ≥ c_2c_3η wt(25k) = (c_2c_3/6) eps wt(25k)/wt(23k) ≥ A eps, and
t_* ≤ T_0(6wt(23k))⁴ eps^{-4} = C(A,a,s,φ) eps^{-4}.

6.3 Proof of (i), for every value of g.  Let A > 1, delta > 0.  Fix an odd integer r ≥ 7, depending on
delta and s, such that with ν_1 = (r²-3)/2, μ_1 = (r²+1)/2

(6.4)  (r/ν_1)^s (1+delta/4) ≤ delta/16.

Use the quadruples (k,kr,kν_1,kμ_1), k ≥ 1, and (6.1) with η = eps^{1+delta/8} (≤ η_1 for small eps).
Let k = k(eps) be the largest integer with 4c_1η² wt(kν_1) ≤ eps, that is, with
a(kν_1)^s ≤ (1+delta/4)Λ - log(4c_1).  For small eps we have k ≥ 1, and k -> ∞ as eps -> 0.
Upper bound for u_0: 2γ wt(ν) = 2c_1η²wt(kν_1) ≤ eps/2.  By (6.4), a(kr)^s = (r/ν_1)^s a(kν_1)^s ≤
(delta/16)Λ + |log(4c_1)|, so 4η wt(kr) ≤ C eps^{1+delta/8-delta/16} ≤ eps/2 for small eps.  So
||u_0||_{a,s,p} ≤ eps.
Lower bound: by the maximality of k, 4c_1η²wt((k+1)ν_1) > eps, hence
    ||u(t_*)||_{a,s,p} ≥ c_2c_1η²wt(kμ_1) ≥ (c_2/4) eps exp(a[(kμ_1)^s-((k+1)ν_1)^s]),
and [...] = k^s[μ_1^s-(1+1/k)^sν_1^s] -> ∞ as k -> ∞, because μ_1 > ν_1.  So this is ≥ A eps for small eps.
Time: t_* ≤ T_0η^{-4} = T_0 eps^{-4-delta/2} ≤ eps^{-4-delta} for small eps.  Here "small" depends on
A, delta, a, s, φ only.

6.4 Proof of (iv).  Choice of theta_s.  For s = 1 let (κ_0,λ_0,ν_0,μ_0) = (8,36,69,85).  For s < 1 let r be
the least odd integer ≥ 7 with (r²+1)/(2r) > 2^{1/s} and (κ_0,λ_0,ν_0,μ_0) = (1,r,(r²-3)/2,(r²+1)/2).  Put

    theta_s := max{ 2(λ_0/μ_0)^s, (ν_0/μ_0)^s }.

theta_s depends only on s.  theta_1 = max{72/85, 69/85} = 72/85 < 6/7 (since 504 < 510), so for s = 1 one
can take 6/7.  For s < 1, λ_0/μ_0 = 2r/(r²+1) < 2^{-1/s}, so theta_s < 1.
Let theta ∈ (theta_s,1), B > 0 and d := min{theta μ_0^s-2λ_0^s, theta μ_0^s-ν_0^s} > 0.  Use the admissible
quadruples k·(κ_0,λ_0,ν_0,μ_0), k ≥ 1, and (6.1) (g arbitrary).  Let 0 < eps ≤ 1, let k be the least
integer ≥ 1 with a d k^s ≥ (B+3)Λ, and Γ := e^{ak^s}.  So wt(kn) = Γ^{n^s} for n ≥ 0, Γ^d ≥ eps^{-B-3}, and since
k^s ≤ (k-1)^s+1 ≤ (B+3)Λ/(ad)+1 (or k = 1), Γ ≤ e^a eps^{-(B+3)/d}.  Let

    η := (eps/8) min{Γ^{-λ_0^s}, Γ^{-ν_0^s/2}}   (≤ η_1 for small eps),      γ = c_1η².

Then by (6.3), as c_1 ≤ 1,
  ||u_0||_{a,s,p} ≤ 4ηΓ^{λ_0^s} + 2c_1η²Γ^{ν_0^s} ≤ eps/2 + eps²/32 ≤ eps,
  ||u(t_*)||_{theta a,s,p} ≥ c_2c_1η²Γ^{theta μ_0^s} = (c_1c_2/64)eps² min{Γ^{theta μ_0^s-2λ_0^s}, Γ^{theta μ_0^s-ν_0^s}}
      ≥ (c_1c_2/64) eps² Γ^d ≥ (c_1c_2/64) eps^{-1} eps^{-B} ≥ eps^{-B}     if eps ≤ c_1c_2/64,
  t_* ≤ T_0η^{-4} ≤ T_0 (8/eps)⁴ Γ^{4λ_0^s+2ν_0^s} ≤ eps^{-C'}   for small eps, if
      C' > 4+(B+3)(4λ_0^s+2ν_0^s)/d.

6.5 Proof of (ii).  Take any theta ∈ (theta_s,1) in (iv).  Since e^{a|n|^s} ≥ e^{theta a|n|^s}, we have
||u(t)||_{a,s,p} ≥ ||u(t)||_{theta a,s,p} ≥ eps^{-B}.  This proves Theorems 1 and 3.                       QED


## 7. Order of the constants, remarks, numerical sanity check

Order of the choices.  φ -> K,g,h -> ρ_*, C_0, ρ_0, C_1, C_2, T_0 and all constants C -> c_2 -> ϖ (Prop. 5.1) -> c_1, η_1,
c_3 -> given a, s and A, delta, B, theta: the ratio r -> eps_0 -> eps -> k, η, γ.  In Prop. 5.1 the
cut-off N goes to infinity for fixed (κ,λ,ν,μ,η,γ), and no constant depends on N.

Why the powers: with a cubic term the frequencies of the modes depend on |w_n|², and the resonance
survives only if |g|γ² is small compared with the coupling 6|h|η⁴; hence γ ~ η².  The source ν must then
carry a weight ~ 1/eps, which forces large frequencies and costs the factor eps^{-delta} in (i).

The proof gives a little more than the statement:
- the data are explicit and, after multiplication by a constant phase, real:
  2η(cos κx + cos λx) + 2γ cos νx, or the same with sines;
- in (i) the growth factor A can be replaced by eps^{-c}, c = c(delta,s) > 0, since the bracket in 6.3 is
  ((μ_1/ν_1)^s-1)(1+delta/4)Λ(1+o(1))/a;
- for s = 1, theta_1 = 72/85 = 0.847.. works, also for odd and for even data;
- Theorem 2 (with (i)) shows that the exponent -4 is optimal for p = 1.

Numerical sanity check (not part of the proof).
(a) Lemma 4.1 was confirmed by exhaustive integer arithmetic for r = 9/2 and all odd r from 7 to 401.
    It fails for r = 3, 4, 5; for r = 5, e.g., 7+1+1 = 5+5-1 and 49+1+1 = 25+25+1.
    The inequalities in its proof and the choices of k, η, γ in 6.3, 6.4 were also tested by computer.
(b) The vanishing of the g²-part of Z_6 at non-trivial resonances was confirmed in exact rational
    arithmetic for all such resonances whose intermediate modes satisfy |n| ≤ 5.
(c) (NLS) with φ(ρ) = gρ+hρ² was integrated by Strang splitting (128 to 512 modes) with the data (5.2).
    Maximum of |u_μ(t)|/γ, predicted time T_0η^{-4} = π/(12|h|η⁴) for the maximum:
      (κ,λ,ν,μ)     σ    g   h   η     γ        max    at t      T_0η^{-4}
      (1,7,23,25)   +1   1   1   0.1   0.001    0.998  2617      2618
      (1,7,23,25)   -1   1   1   0.1   0.001    0.998  2617      2618
      (1,7,23,25)   -1   1   1   0.06  0.00036  0.998  20194     20201
      (1,7,23,25)   -1  -1   1   0.1   0.001    1.000  2610      2618
      (1,7,23,25)   +1   0   1   0.1   0.01     0.998  2609      2618
      (1,9,39,41)   +1   2   1   0.1   0.001    0.970  2556      2618
      (8,36,69,85)  -1   1   1   0.15  0.00225  1.000  516.3     517.1
      (8,36,69,85)  +1  -2  -1   0.15  0.00225  1.000  516.3     517.1
      (1,7,23,25)   +1   1   0   0.1   0.001    0.0004 (control: φ''(0) = 0, no transfer up to t = 3927)
```
