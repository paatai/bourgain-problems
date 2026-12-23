<!-- Blind reconstruction: continuation of P191 (stability and instability of small data, affine and non-affine nonlinearity).
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-f787e552-bd94-5808-a92e-a70323a16da3) that saw only the statement and one line of hint, not our proof; last part sent 17:04 UTC, 22 December 2026;
5 part(s), joined here without changes by the coordinator. No human has checked this text. -->

BLIND-B, message 1 of 5. Verdicts: (A) RECONSTRUCTED, (B1) RECONSTRUCTED, (B2) RECONSTRUCTED, (B3) RECONSTRUCTED. The statement is true as it stands, and I know of no gap. The complete text of BLIND-B.md follows in five messages. This one contains the statement, the outline and Section 1. It also replaces the interim state of 18:20.

```text
# BLIND-B: long time stability and norm inflation for i u_t + u_xx = φ(|u|²)u on the circle

Statement of 16:15 UTC, 22 December 2026; saved here at 16:11:37 UTC by the clock of this machine.  Finished: 16:59 UTC.
Blind: no repository, no git, no web search; only the statement, the hint, my own BLIND.md and textbooks were used
(the paper named in the hint was read, but nothing of it is used).

## Statement (word for word)

SETTING as before: T = R/2πZ, φ real-valued and real analytic near 0, (NLS) i u_t + u_xx = φ(|u|^2) u, ||u||_{a,s,p} = ||(e^{a|n|^s} u_n)_n||_{l^p(Z)}, a > 0, 0 < s ≤ 1, 1 ≤ p ≤ ∞; solutions in C([0,T]; l^1). φ is called affine if φ(y) = φ(0) + φ'(0) y near 0. If φ is not affine, let q = min{ j ≥ 2 : φ^(j)(0) ≠ 0 }.

THEOREM. (A) Let φ be affine. For every A > 1 there is ε_0 > 0, depending only on φ and A, such that for all a > 0, 0 < s ≤ 1, 0 < ε ≤ ε_0: if ||u_0||_{a,s,1} ≤ ε, then the solution is global and ||u(t)||_{a,s,1} ≤ Aε for all real t.
(B) Let φ be not affine.
(B1) For every A > 1 there are c, ε_0 > 0, depending only on φ and A, such that for all a > 0, 0 < s ≤ 1, 0 < ε ≤ ε_0: if ||u_0||_{a,s,1} ≤ ε, then ||u(t)||_{a,s,1} ≤ Aε for |t| ≤ c ε^{-2q}.
(B2) For all a > 0, 0 < s ≤ 1, 0 < ϑ < 1, B > 0, δ > 0 there is ε_1 > 0 such that for every 0 < ε < ε_1 there are a trigonometric polynomial u_0 with ||u_0||_{a,s,1} ≤ ε and a time 0 < T ≤ ε^{-2q-δ} such that the solution exists on [0,T], Σ_n |u_n(t)| ≤ ε for 0 ≤ t ≤ T, and ||u(T)||_{ϑa,s,∞} ≥ ε^{-B}.
(B3) Let in addition φ'(0) = 0. For all a > 0, 0 < s ≤ 1, 0 < ϑ < 1, A > 1 there are C, ε_2 > 0 such that for every 0 < ε < ε_2 there are a trigonometric polynomial u_0 with ||u_0||_{a,s,1} ≤ ε and a time 0 < T ≤ C ε^{-2q} such that the solution exists on [0,T], Σ_n |u_n(t)| ≤ ε there, and ||u(T)||_{ϑa,s,∞} ≥ Aε.
(You proved the case q = 2 of a similar statement; the new cases are (A), (B1) in this form, and (B2), (B3) for q ≥ 3 with φ'(0) ≠ 0 or φ'(0) = 0.)

HINT (one line): use the Birkhoff coordinates of the cubic equation near 0 in l^1 spaces with weights as a black box (A. Maspero, Nonlinearity 31 (2018), 1981-2030, arXiv:1707.01668, Theorems 1.1 and 1.2; you may read this paper), so that the cubic term gives only frequencies that are functions of the actions, and tune the amplitudes of the low modes so that the frequency combinations of the resonances of the chain vanish.

## 0. Verdict and outline

(A) RECONSTRUCTED.   (B1) RECONSTRUCTED.   (B2) RECONSTRUCTED.   (B3) RECONSTRUCTED.
The statement is true as it stands; the proof below is complete and uses only textbook facts.

(A): The Zakharov-Shabat system with potential u has near n/2 a pair of periodic eigenvalues μ_n^±.  A Lyapunov-Schmidt reduction to a
2×2 matrix shows |μ_n^+-μ_n^-|² = 2|g| |u_n+(cubic terms)|²(1+O(||u||²)), with estimates that hold in every weighted l^1 norm with a submultiplicative
weight, with the same constants.  As μ_n^± are conserved, ||u(t)||_wt stays close to ||u(0)||_wt for all times, for both signs of g.
(B1): F^(n) := (μ_n^+-μ_n^-)²/(2g) = |u_n|²+... are commuting integrals of the cubic equation.  The operators ad I_n have integer eigenvalues, so the
F^(n) can be brought to normal form simultaneously, up to any finite order, with bounded coefficients.  So the cubic part contributes only
functions of the actions up to degree q; the remainder of (NLS) is O(||w||^{2q+1}) in all weighted norms.
(B2), (B3): A finite chain of resonances ν_j+a_j+b_j = ν_{j+1}+c_j+d_j with low modes |a_j|,...,|d_j| ≤ ρν_0 of amplitude η and high modes of amplitude
γ << η moves a fixed part of the amplitude γ from the mode kν_0 to the mode kν_K ≥ Rkν_0 in a time ≤ η^{-2q}, for every scale k.  The coupling
comes from the term φ_q|u|^{2q}u.  If g ≠ 0, the amplitudes of the low modes are tuned such that the frequency combinations of the chain vanish.
Since e^{ϑa(kν_K)^s} is a high power of e^{a(kν_0)^s}, this gives norm inflation.  Section 5 constructs chains without other resonances.


## 1. Conventions and elementary facts

Constants.  Near 0 write φ(y) = Σ_{l≥0} φ_l y^l, |φ_l| ≤ m_φ^{l+1} with m_φ ≥ 1, and put g := φ_1 = φ'(0).
In part (B): φ_2 = ... = φ_{q-1} = 0, φ_q ≠ 0, q ≥ 2.  C denotes constants ≥ 1 that depend ONLY ON φ
(hence on g, q); they may grow from line to line.  They never depend on a weight, on a, s, p, ε, on
frequencies or on time.  z* is the complex conjugate of z, e_n(x) = e^{inx}, I_n = |u_n|².

Gauge.  v = e^{iφ_0t}u solves (NLS) with φ-φ_0 instead of φ, and |v_n(t)| = |u_n(t)|, v(0) = u(0).  So we
ASSUME φ_0 = 0.  If u(t,x) is a solution, so is u*(-t,x); so we consider t ≥ 0 only.

Weights.  𝒲 is the set of all wt: Z -> [1,∞) with wt(-n) = wt(n), wt(m+n) ≤ wt(m)wt(n).  It contains
1 and e^{a|n|^s} for a > 0, 0 < s ≤ 1, because |m+n|^s ≤ |m|^s+|n|^s.  For wt ∈ 𝒲 let
||u||_wt = Σ wt(n)|u_n|, X_wt = {||u||_wt < ∞}; for wt = 1 write ||u|| = Σ|u_n| and W = X_1.  Always
||u|| ≤ ||u||_wt.  Further ||u||_(2) := Σ(1+|n|)²|u_n|, W_2 := {||u||_(2) < ∞}.
X_wt is an algebra: ||uv||_wt ≤ ||u||_wt ||v||_wt, ||u*||_wt = ||u||_wt.

Solutions.  F(u) := φ(|u|²)u = Σ_{l≥1} φ_l u^{l+1}(u*)^l, ρ_* := (4m_φ)^{-1/2}.  For ||u||_wt, ||v||_wt ≤ ρ_*:
||F(u)||_wt ≤ C||u||_wt³, ||F(u)-F(v)||_wt ≤ C||u-v||_wt, and ||F(u)||_(2) ≤ C||u||_(2) if ||u|| ≤ ρ_*
(because (1+|n|)² ≤ m Σ_i (1+|n_i|)² if n = ±n_1±...±n_m).  By the contraction principle for Duhamel's
formula, for ||u_0||_wt < ρ_* there is a unique maximal solution u ∈ C([0,T_max);X_wt), ||u(t)||_wt < ρ_*, and

(1.1)  T_max < ∞  implies  limsup_{t→T_max}||u(t)||_wt = ρ_*.

It is the unique solution in C(·;W).  If u_0 ∈ W_2, then (wt = 1; Gronwall for ||.||_(2)) u(t) ∈ W_2 for
t < T_max, u ∈ C([0,T_max);W_2) ∩ C¹([0,T_max);W).  This applies to trigonometric polynomials, and to all
u_0 ∈ X_wt, wt = e^{a|n|^s}, a > 0; in the latter case u, u_x, u_xx, u_t are continuous functions of (t,x).

Polynomials.  For α,β ∈ Z^l put u_α = Πu_{α_i}, u*_β = Πu*_{β_i}, ψ(α,β) = Σα_i²-Σβ_i², and
d_n(α,β) = #{i: α_i = n} - #{i: β_i = n}.  β ~ α means: β is a permutation of α, i.e. all d_n(α,β) = 0.
𝒫_l is the set of the P(u) = Σ P_{α,β}u_αu*_β, sum over α,β ∈ Z^l with Σα_i = Σβ_i, where P_{α,β} is symmetric
in the α_i and in the β_i, |P| := sup|P_{α,β}| < ∞, and P_{β,α} = (P_{α,β})*, i.e. P is real valued on W.
𝒜_l is the set of the P ∈ 𝒫_l with P_{α,β} = 0 unless β ~ α; these are the polynomials of degree l in the
actions I_n; their coefficients are real.  𝒫_l^# is the set of the P ∈ 𝒫_l with sup|ψ(α,β)P_{α,β}| < ∞, and

    𝓛P := Σ iψ(α,β)P_{α,β}u_αu*_β ∈ 𝒫_l      for P ∈ 𝒫_l^#.

For a real function G put X_G(u)_n = -i ∂G/∂u*_n and {G_1,G_2} = dG_1(X_{G_2}) = -iΣ_n(∂_{u_n}G_1 ∂_{u*_n}G_2 -
∂_{u*_n}G_1 ∂_{u_n}G_2) (the same formula for complex valued G_i).  By symmetry, for P ∈ 𝒫_l,

(1.2)  ∂P/∂u*_n = l Σ P_{α,(β',n)}u_αu*_{β'},     α ∈ Z^l, β' ∈ Z^{l-1}, Σα_i = Σβ'_i+n.

(NLS) is u' = X_{H_2}(u)+X_P(u), X_{H_2}(u) := (-in²u_n)_n, P = Σ_{l≥2}P_l, P_l := (φ_{l-1}/l)(1/2π)∫|u|^{2l}dx ∈ 𝒫_l;
X_P(u) = -iF(u), and ALL coefficients of P_l are equal to φ_{l-1}/l.  Formally H_2 = Σn²|u_n|².

Lemma 1.1.  Let P ∈ 𝒫_l, Q ∈ 𝒫_m, wt ∈ 𝒲.
(a) ||X_P(u)||_wt ≤ l|P| ||u||_wt^{2l-1}, ||DX_P(u)v||_wt ≤ l(2l-1)|P| ||u||_wt^{2l-2}||v||_wt, and
    ||X_P(u)||_(2) ≤ l(2l-1)²|P| ||u||^{2l-2}||u||_(2).
(b) {P,Q} ∈ 𝒫_{l+m-1}, |{P,Q}| ≤ 2lm|P||Q|;   PQ ∈ 𝒫_{l+m}, |PQ| ≤ |P||Q|.
(c) {I_n,P} = Σ i d_n(α,β)P_{α,β}u_αu*_β.   (d) X_{H_2}(X_P(u)) - DX_P(u)X_{H_2}(u) = X_{𝓛P}(u) if P ∈ 𝒫_l^#, u ∈ W_2.
Proof. (a) In (1.2) each (α,β') occurs for one n only, and wt(n) ≤ Πwt(α_i)Πwt(β'_i).  (b) First half of the bracket:
-iΣ_n ∂_{u_n}P ∂_{u*_n}Q = -i lm Σ P_{(α',n),β}Q_{ξ,(ζ',n)}u_{α'}u_ξu*_βu*_{ζ'}, where n = Σβ_i-Σα'_i is determined by
(α',β); averaging over the permutations of (α',ξ) and of (β,ζ') gives symmetric coefficients bounded by
lm|P||Q|, and Σα'+Σξ = Σβ+Σζ'.  The other half and PQ are similar.  (c) X_{I_n}(u)_j = -iδ_{jn}u_n, so
{I_n,P} = -dP(X_{I_n}), and u_αu*_β is multiplied by +i d_n(α,β).  (d) The n-th component of the left side is
-il Σ P_{α,(β',n)}[-in²+i(Σα_i²-Σβ'_i²)]u_αu*_{β'}, and [...] = iψ(α,(β',n)).                                QED

Lemma 1.2 (flows).  Let K_1 ≥ 1, let r_1 ∈ (0,1/2] satisfy 8q²K_1(2r_1)² ≤ 1/2, and let χ ∈ 𝒫_l, 2 ≤ l ≤ 2q,
|χ| ≤ K_1.  The flow Φ^t = Φ^t_χ of w' = X_χ(w) is defined for |t| ≤ 1 on {||w|| ≤ r_1}.  For every wt ∈ 𝒲 and
||w||_wt ≤ r_1:  ||Φ^t(w)||_wt ≤ 2||w||_wt, ||Φ^t(w)-w||_wt ≤ C(K_1)||w||_wt³, and DΦ^t(w) is invertible in X_wt,
DΦ^t(w) and its inverse have norm ≤ 2, ||DΦ^t(w)-1|| ≤ C(K_1)||w||_wt².  Moreover:
(a) Φ^t maps {w ∈ W_2: ||w|| ≤ r_1} continuously into W_2, and t -> Φ^t(w) is C¹ in W_2.
(b) If G is a real C¹ function with X_G(u) ∈ X_wt for ||u||_wt ≤ 2r_1, then X_{G∘Φ^t}(w) = DΦ^t(w)^{-1}X_G(Φ^t(w))
    for ||w||_wt ≤ r_1;  and d/dt G∘Φ^t = {G,χ}∘Φ^t.
(c) If χ ∈ 𝒫_l^# and w ∈ W_2, ||w|| ≤ r_1, then DΦ¹(w)^{-1}X_{H_2}(Φ¹(w)) = X_{H_2}(w)+X_G(w), G := ∫_0^1(𝓛χ)∘Φ^t dt.
Proof. For ||u||_wt ≤ 2r_1 ≤ 1 Lemma 1.1(a) gives ||X_χ(u)||_wt ≤ ||u||_wt/2 and ||DX_χ(u)|| ≤ 1/2; so the flow
stays in the ball, grows at most by e^{1/2}, and the variational equation gives the bounds for DΦ^t.
(a) By Lemma 1.1(a) ||X_χ(u)||_(2) ≤ C||u||_(2) on the ball, and X_χ is a polynomial map of W_2.
(b) With ω(v,z) = 2ImΣv_nz*_n (bounded on W, ω(v,z) = 0 for all v only if z = 0) one has dG(u)v = ω(v,X_G(u)).  So
D²χ(u)(v,z) = ω(v,DX_χ(u)z) is symmetric, hence d/dt ω(V_1,V_2) = 0 for solutions of V' = DX_χ(Φ^t(w))V, i.e.
ω(DΦ^tv,DΦ^tz) = ω(v,z).  Then d(G∘Φ^t)(w)v = ω(DΦ^tv,X_G(Φ^t(w))) = ω(v,(DΦ^t)^{-1}X_G(Φ^t(w))).
(c) Let u(t) = Φ^t(w), Y(t) = DΦ^t(w)^{-1}X_{H_2}(u(t)) ∈ W.  By (a), and as X_{H_2}: W_2 -> W is linear and bounded, Y is C¹
and Y' = DΦ^t(w)^{-1}[X_{H_2}(X_χ(u))-DX_χ(u)X_{H_2}(u)] = DΦ^t(w)^{-1}X_{𝓛χ}(u) = X_{(𝓛χ)∘Φ^t}(w), by Lemma 1.1(d) and (b). QED
```

BLIND-B, message 2 of 5: Section 2 (proof of (A)) and Section 3 (integrable normal form of the cubic Hamiltonian, both signs of g).

```text
## 2. The cubic equation: conserved quantities, and proof of (A)

In this section φ(y) = gy, g ∈ R, g ≠ 0 (both signs), and v := (g/2)u*, so (NLS) reads i u_t+u_xx = 2u²v and
its conjugate -i v_t+v_xx = 2uv².  C depends only on g.

2.1 The spectrum.  For u ∈ W let Spec(u) be the set of the μ ∈ C such that the linear system

(2.1)  f_1' = iμf_1+iuf_2,     f_2' = -iμf_2-ivf_1

has a solution f ≠ 0 of period 4π.

Lemma 2.1.  If u solves the cubic equation for 0 ≤ t ≤ t_1 and u,u_x,u_xx,u_t are continuous, then Spec(u(t)) is
independent of t.
Proof.  (2.1) is f_x = Xf with X = (iμ, iu; -iv, -iμ).  Let T = (-2iμ²-iuv, -2iμu-u_x; 2iμv-v_x, 2iμ²+iuv).
Direct computation gives X_t-T_x+XT-TX = 0; e.g. the entry (1,2) is
  iu_t + (2iμu_x+u_xx) + (-2iμu_x-2u²v) = iu_t+u_xx-2u²v = 0,
the entry (2,1) is -iv_t+v_xx-2uv² = 0, the diagonal entries are ±(i(uv)_x-iuv_x-iu_xv) = 0.  Let Y(x,t) be the
matrix with Y_x = XY, Y(0,t) = 1.  Then Z = Y_t-TY satisfies Z_x = XZ, Z(0,t) = -T(0,t), so Z = -YT(0,t), i.e.
Y_t = TY-YT(0,t).  At x = 2π, by periodicity of T, S(t) := Y(2π,t) satisfies S_t = T(0,t)S-ST(0,t); so tr S is
constant.  As det S = 1, (2.1) has a 4π-periodic solution ≠ 0 iff S has an eigenvalue 1 or -1, iff tr S = ±2. QED

2.2 Reduction.  Let u ∈ W, r := ||u||, n ∈ Z, D_n := {|μ-n/2| ≤ 1/4}, D_n^+ := {|μ-n/2| ≤ 1/2}.  All sums over
m_1,m_2,... run over the m_i ≡ n mod 2, m_i ≠ n; then |μ-m_i/2| ≥ 1/2 on D_n^+.  Put

(2.2)  A_n(μ;u) = Σ_{k≥1}(g/2)^k Σ u_{(n+m_1)/2}u*_{(m_1+m_2)/2}u_{(m_2+m_3)/2}...u*_{(m_{2k-1}+n)/2} Π_{i=1}^{2k-1}(μ-m_i/2)^{-1},
       B_n(μ;u) = u_n + Σ_{k≥1}(g/2)^k Σ u_{(n+m_1)/2}u*_{(m_1+m_2)/2}...u_{(m_{2k}+n)/2} Π_{i=1}^{2k}(μ-m_i/2)^{-1},

with u and u* alternating (k factors u and k factors u* in A_n; k+1 factors u and k factors u* in B_n).  Let
α_1,β_1,α_2,β_2,... be the indices of the successive factors.  The alternating sum α_1-β_1+α_2-... telescopes: it
is 0 in A_n and n in B_n.  Conversely the m_i are determined by n and α_1,β_1,... successively.  So a given
sequence (α_1,β_1,α_2,...) occurs at most once in A_n, and in B_n for one n only, and there at most once.
Hence, if wt ∈ 𝒲 and 2|g| ||u||_wt² ≤ 1/2, all series converge on D_n^+ and

(2.3)  sup_{D_n^+}|A_n| ≤ 2|g|r²,       Σ_n wt(n) sup_{μ∈D_n^+}|B_n(μ;u)-u_n| ≤ 4|g| ||u||_wt³,

since the k-th terms are bounded by (|g|/2)^k 2^{2k-1}r^{2k} and (|g|/2)^k 2^{2k}||u||_wt^{2k+1}.  THE CONSTANTS DO NOT
DEPEND ON wt.  Let B_n^*(μ) := (B_n(μ*))*.  Reversing the order of the m_i we see that (A_n(μ*))* = A_n(μ).

Lemma 2.2.  There is ρ_2 = ρ_2(g) > 0, 4|g|ρ_2² ≤ 1, such that for ||u|| ≤ ρ_2 and all n ∈ Z:
(a) μ ∈ D_n belongs to Spec(u) iff F_n(μ;u) := (μ-n/2-A_n(μ;u))² - (g/2)B_n(μ;u)B_n^*(μ;u) = 0.
(b) F_n has exactly two zeros μ_n^+, μ_n^- in D_n (counted with multiplicity), and |μ_n^±-n/2| ≤ 1/8.
    τ_n := (μ_n^+ + μ_n^-)/2 and σ_n² := (μ_n^+ - μ_n^-)²/4 are real.
(c) (1-C||u||²)|B_n(τ_n;u)| ≤ (2/|g|)^{1/2}|σ_n| ≤ (1+C||u||²)|B_n(τ_n;u)|.
Proof.  (a) Write f_1 = Σ_m p_m e^{imx/2}, f_2 = -Σ_m q_m e^{-imx/2}.  For a 4π-periodic solution f ∈ C¹, so p,q ∈ l^1, and
(2.1) is equivalent to the equations (j ∈ Z; sums over m ≡ j mod 2)

(2.4)  (μ-j/2)p_j = Σ_m u_{(j+m)/2}q_m,       (μ-j/2)q_j = (g/2)Σ_m u*_{(j+m)/2}p_m ;

conversely every solution p,q ∈ l^1 of (2.4) gives a C¹ solution of (2.1).  Let μ ∈ D_n.  If j ≢ n mod 2, then
|μ-j/2| ≥ 1/4, so the l^1-norms p',q' of the parts of p,q with these indices satisfy p' ≤ 4rq', q' ≤ 2|g|rp'; so
they vanish if 8|g|r² < 1.  For j ≡ n, j ≠ n, |μ-j/2| ≥ 3/4, and in the same way (2.4) determines the (p_j,q_j),
j ≠ n, uniquely by (p_n,q_n), as a Neumann series; inserting it into (2.4) for j = n gives

(2.5)  (μ-n/2)p_n = A_np_n+B_nq_n,       (μ-n/2)q_n = (g/2)B_n^*p_n+A_nq_n.

(In the second line the coefficient of q_n is A_n with u,u* exchanged, i.e. with the order of the m_i reversed.)
So a solution f ≠ 0 exists iff the determinant F_n(μ) vanishes.
(b) By (2.3), on |μ-n/2| = 1/4:  |F_n(μ)-(μ-n/2)²| ≤ |g|r²+4g²r⁴+2|g|r² ≤ 4|g|r² < 1/16 for small r; use Rouche's
theorem.  A zero in D_n satisfies |μ-n/2|² ≤ 4|g|r² ≤ 1/64.  Since (F_n(μ*))* = F_n(μ), the pair of the zeros is
symmetric with respect to R; so τ_n and σ_n² are real.
(c) Fix n, omit it, and let σ be a root of σ_n², μ^± = τ±σ, b = B(τ); B^*(τ) = b* as τ is real.  By (2.3) and Cauchy's
estimates |A'|, |B'|, |(B^*)'| ≤ Cr² on D_n.  Put Z(μ) = μ-n/2-A(μ), Z^± = Z(μ^±), and E^± = (g/2)[(BB^*)(μ^±)-|b|²].  Then
  Z^+-Z^- = 2σ(1+O(r²)),   (Z^±)² = (g/2)|b|²+E^±,   |E^±| ≤ Cr²|σ|(|b|+|σ|).
If σ ≠ 0, then |Z^++Z^-| = |E^+-E^-|/|Z^+-Z^-| ≤ Cr²(|b|+|σ|).  So
  4σ²(1+O(r²)) = (Z^+-Z^-)² = 2(Z^+)²+2(Z^-)²-(Z^++Z^-)² = 2g|b|²+O(r²(|b|²+|σ|²)),
that is |σ²-(g/2)|b|²| ≤ Cr²(|b|²+|σ|²), which gives (c) for small r.  If σ = 0, then F(τ) = F'(τ) = 0, so
Z(τ)² = (g/2)|b|² and |2Z(τ)(1-A'(τ))| = |(g/2)(BB^*)'(τ)| ≤ Cr²|b|; hence |g||b|²/2 ≤ Cr⁴|b|², b = 0 for small r. QED

2.3 Proof of (A).  Let φ be affine, φ(y) = gy (after the gauge).  If g = 0, then |u_n(t)| = |u_n(0)|.  Let g ≠ 0,
wt(n) = e^{a|n|^s}, ||u_0||_wt ≤ ε, u the maximal X_wt-solution; Lemma 2.1 applies to it (Section 1).  Let ||u(t)||_wt ≤ Aε on
[0,t_1], where Aε ≤ min(ρ_2,ρ_*/2) and 4|g|A²ε² ≤ 1.  By Lemma 2.1 and 2.2(a),(b) the set {μ_n^+,μ_n^-} = Spec(u(t)) ∩ D_n
does not depend on t; since the total multiplicity is 2, τ_n and σ_n² do not depend on t.  Let b_n(t) = B_n(τ_n;u(t)).
By (2.3) and Lemma 2.2(c), for t ≤ t_1, with C = C(g),

  ||u(t)||_wt ≤ Σwt(n)|b_n(t)|+C(Aε)³,     Σwt(n)|b_n(t)| ≤ (1+CA²ε²)(2/|g|)^{1/2}Σwt(n)|σ_n| ≤ (1+CA²ε²)²Σwt(n)|b_n(0)|,
  Σwt(n)|b_n(0)| ≤ ||u_0||_wt+Cε³ ≤ ε+Cε³.

So ||u(t)||_wt ≤ ε(1+C_Aε²), C_A = C(g,A), and this is < Aε if ε ≤ ε_0(g,A).  By continuity and (1.1) T_max = ∞ and
||u(t)||_wt ≤ Aε for all t ≥ 0; t < 0 by time reversal.  ε_0 depends only on φ and A.                        QED (A)


## 3. The integrable normal form of the cubic Hamiltonian

Still φ(y) = gy, g ≠ 0.  H_c := H_2+P_2 denotes the cubic Hamiltonian, P_2 = (g/2)(1/2π)∫|u|⁴dx.  For ||u|| ≤ ρ_2 let

    F^(n)(u) := (2/g)σ_n(u)²,   n ∈ Z.

Lemma 3.1.  There is ρ_3 ∈ (0,ρ_2] such that for ||u|| ≤ ρ_3:  F^(n) = Σ_{k≥1}F^(n)_k with F^(n)_k ∈ 𝒫_k,
|F^(n)_k| ≤ C^k for all n,k (C = C(g)), and F^(n)_1 = I_n = |u_n|².
Proof.  Write ζ = μ-n/2, ζ^± = μ_n^±-n/2, s_j = (ζ^+)^j+(ζ^-)^j; then σ_n² = (2s_2-s_1²)/4.  On |ζ| = 1/4 we have
F_n = ζ²(1+R_n), R_n = (-2ζA_n+A_n²-(g/2)B_nB_n^*)/ζ², |R_n| < 1 (proof of Lemma 2.2(b)), so

(3.1)  s_j = (1/2πi)∮ζ^j(F_n'/F_n)dζ = (1/2πi)∮ζ^j(log(1+R_n))'dζ = -(j/2πi)∮ζ^{j-1}log(1+R_n)dζ    (j = 1,2).

For fixed ζ, A_n is a sum of terms A_{n,k} = Σ(coefficient)u_αu*_β, α,β ∈ Z^k, Σα_i = Σβ_i, with coefficients bounded by
C^k, and the same is true for B_nB_n^* (there Σα_i-Σβ_i = n-n = 0).  Sums and products of such series, and hence
R_n = Σ_{k≥1}R_{n,k}, log(1+R_n) = Σ_m(-1)^{m-1}R_n^m/m, s_1, s_2, σ_n², are again of this form, with other C (for a product the
coefficients are multiplied; then we symmetrize).  The coefficients of σ_n² satisfy P_{β,α} = (P_{α,β})* as σ_n² is real.
Finally R_{n,1} = -2A_{n,1}/ζ-(g/2)|u_n|²/ζ², where A_{n,1} is analytic in |ζ| ≤ 1/4; so the part of degree 1 of s_2 is
-(1/πi)∮ζR_{n,1}dζ = g|u_n|², while s_1² has no such part.  So σ_n² = g|u_n|²/2+(terms with k ≥ 2).                QED

Lemma 3.2.  (a) {F^(n),F^(m)} = 0 for ||u|| < ρ_3, for all n,m.  So Σ_{k+k'=j}{F^(n)_k,F^(m)_{k'}} = 0 for each j.
(b) F^(n)_k ∈ 𝒫_k^#, and 𝓛F^(n)_k = {F^(n)_{k-1},P_2} for k ≥ 2.   (Formally: {F^(n),H_c} = 0.)
Proof.  (a) Let n ≠ m and let first u_0 be such that σ_n(u_0) ≠ 0, σ_m(u_0) ≠ 0.  Let μ_* be one of the two (simple) zeros of
F_n(.;u_0) in D_n.  Near u_0 there is an analytic function μ(u) with F_n(μ(u);u) = 0, μ(u_0) = μ_*.  The matrix
M = (ζ-A_n, -B_n; -(g/2)B_n^*, ζ-A_n) is not 0 at (μ_*,u_0), since otherwise F_n = det M would have a double zero.  So a column
of its adjugate is a vector (p_n,q_n)(u) ≠ 0 in the kernel of M(μ(u),u), analytic in u; as in the proof of Lemma 2.2(a) it
extends to a solution p,q ∈ l^1 of (2.4), with p_j = q_j = 0 for j ≢ n mod 2, so to a solution f(u) of (2.1), analytic in u,
with f(x+2π) = (-1)^n f(x).  Write (2.1) as 𝒟f = μf, 𝒟f = (-if_1'-uf_2, if_2'-vf_1).  Let δ be the derivative in a direction
δu = h ∈ W, δv = (g/2)h*.  Then (𝒟-μ)δf = (δμ)f+(hf_2, δv f_1).  Multiply by (f_2,f_1) and integrate over [0,4π].  Integrating
by parts, ∫(f_2,f_1)·(𝒟-μ)δf = ∫[δf_1(if_2'-vf_1-μf_2)+δf_2(-if_1'-uf_2-μf_1)] = 0, so

(3.2)  N_f δμ = -∫_0^{4π}(f_2²h+(g/2)f_1²h*)dx,     N_f = 2∫_0^{4π}f_1f_2dx.

N_f ≠ 0, since otherwise (h and ih) f_1² = f_2² = 0.  So ∂_{u_j}μ = -N_f^{-1}∫f_2²e_jdx, ∂_{u*_j}μ = -(g/2)N_f^{-1}∫f_1²e_{-j}dx.
Let μ~ be one of the two zeros in D_m, with solution f~.  The functions f_i², f~_i² are 2π-periodic, so by Parseval
  {μ,μ~} = const·∫_0^{4π}(f_2²f~_1²-f_1²f~_2²)dx.
By (2.1) w := f_1f~_2-f_2f~_1 satisfies w' = i(μ-μ~)(f_1f~_2+f_2f~_1), so (w²)' = 2i(μ-μ~)(f_1²f~_2²-f_2²f~_1²), and w² is 2π-periodic.
As |μ-n/2|, |μ~-m/2| ≤ 1/8, μ ≠ μ~; so {μ,μ~} = 0.  Since F^(n) = (1/2g)(μ_n^+-μ_n^-)², {F^(n),F^(m)}(u_0) = 0.
F^(n) is real analytic and F^(n) = |u_n|²+..., so {F^(n) = 0} and {F^(m) = 0} are closed sets without interior; by continuity
{F^(n),F^(m)} = 0 on the ball.  Replacing u by zu, z ∈ (0,1), and comparing powers of z we get the last claim.
(b) Let u be a trigonometric polynomial, ||u|| < ρ_3.  By Lemmas 2.1, 2.2 (for the smooth solution with initial value u),
dF^(n)(u)[X_{H_2}(u)+X_{P_2}(u)] = 0.  Comparing powers of z as before, dF^(n)_k(u)[X_{H_2}(u)]+{F^(n)_{k-1},P_2}(u) = 0.  Now
X_{H_2}(u) = (-in²u_n), so dF^(n)_k(u)[X_{H_2}(u)] = -Σiψ(α,β)(F^(n)_k)_{α,β}u_αu*_β.  Comparing coefficients, iψ(α,β)(F^(n)_k)_{α,β} is
the coefficient of {F^(n)_{k-1},P_2} at (α,β), which is bounded.                                              QED

Formal series.  Let 𝒮 be the set of the formal series G = Σ_{l≥1}G_l, G_l ∈ 𝒫_l.  For χ ∈ 𝒫_m, m ≥ 2, let ad_χG := {G,χ};
it raises the degree l by m-1 ≥ 1, so e^{ad_χ}G = Σ_j(1/j!)ad_χ^jG ∈ 𝒮 is defined.  If χ ∈ 𝒫_m^#, put ad_χH_2 := 𝓛χ ("= {H_2,χ}")
and e^{ad_χ}H_2 := H_2+Σ_{j≥1}(1/j!)ad_χ^{j-1}(𝓛χ).  For polynomials of our classes the Jacobi identity holds, since
{{G_1,G_2},G_3} = D²G_1(X_{G_2},X_{G_3})-D²G_2(X_{G_1},X_{G_3}).  So ad_χ is a derivation of the bracket, and
e^{ad_χ}{G,G'} = {e^{ad_χ}G,e^{ad_χ}G'}.  If χ ∈ 𝒫_m^#, G' ∈ 𝒫_l^#, then {G',χ} ∈ 𝒫_{l+m-1}^# and 𝓛{G',χ} = {𝓛G',χ}+{G',𝓛χ},
because ψ is additive: ψ((α',ξ),(β,ζ')) = ψ((α',n),β)+ψ(ξ,(ζ',n)).  With {H_2,G'} := 𝓛G' this says that ad_χ is a
derivation also for brackets with H_2, and so e^{ad_χ}{H_2,G'} = {e^{ad_χ}H_2,e^{ad_χ}G'} for G' ∈ 𝒮 with components in the 𝒫_l^#.

Proposition 3.3.  For every L ≥ 1 there are χ_l ∈ 𝒫_l^#, 2 ≤ l ≤ L, such that T_L := e^{ad χ_L}...e^{ad χ_2} (T_1 := 1) satisfies
(i)  for all n, the components of degree l ≤ L of T_LF^(n) are in 𝒜_l;  the component of degree 1 is I_n;
(ii) T_LH_c = H_2+N_2+...+N_L+(components of degree > L), with N_l ∈ 𝒜_l.
|χ_l|, |𝓛χ_l|, and for every l the norms of the components of degree l of T_LF^(n), T_LH_c-H_2, are bounded by constants
depending only on g, l, L (not on n).
Proof.  Induction on L.  For L = 1 there is nothing to prove.  Let L ≥ 2 and let T = T_{L-1} be constructed.  Let G^(n), K ∈ 𝒫_L
be the components of degree L of TF^(n), TH_c.  Note {𝒜_l,𝒜_m} = 0 and 𝓛𝒜_l = 0.  Since T preserves brackets, the components
of degree L of {TF^(n),TF^(m)} = 0 and of {TH_c,TF^(n)} = 0 are {I_n,G^(m)}+{G^(n),I_m} = 0 and 𝓛G^(n)+{K,I_n} = 0 (all other terms
are brackets of elements of the 𝒜_l).  By Lemma 1.1(c) this means, for all α,β ∈ Z^L with Σα_i = Σβ_i and all n,m,

(3.3)  d_n(α,β)G^(m)_{α,β} = d_m(α,β)G^(n)_{α,β},          (3.4)  ψ(α,β)G^(n)_{α,β} = d_n(α,β)K_{α,β}.

If β is not a permutation of α choose n with d_n(α,β) ≠ 0 and put χ_{α,β} := iG^(n)_{α,β}/d_n(α,β); by (3.3) this does not depend on
the choice of n.  If β ~ α put χ_{α,β} := 0.  Let χ_L = χ be the polynomial with these coefficients.  As d_n ∈ Z, |χ| ≤ sup_n|G^(n)|;
d_n(β,α) = -d_n(α,β) gives χ_{β,α} = (χ_{α,β})*.  By (3.4) iψχ_{α,β} = -ψG^(n)_{α,β}/d_n = -K_{α,β} for β ≁ α;
so χ ∈ 𝒫_L^# and K+𝓛χ is the part of K in 𝒜_L.  By (3.3), for every m and β ≁ α, G^(m)_{α,β} = d_mG^(n)_{α,β}/d_n = -i d_mχ_{α,β},
so by Lemma 1.1(c) {I_m,χ} = -(G^(m) minus its part in 𝒜_L).  Now e^{ad χ} does not change the components of degree < L, and it
changes those of degree L into G^(m)+{I_m,χ} ∈ 𝒜_L and K+𝓛χ ∈ 𝒜_L.  The bounds follow by induction from Lemma 1.1(b).                         QED

For L ≥ 2:  N_2 is the part of P_2 in 𝒜_2, that is N_2 = (g/2)(2m²-Σ_nI_n²), m := Σ_nI_n, because α_1+α_2 = β_1+β_2,
β ~ α leaves for the set {n,n'}, n ≠ n', four pairs (α,β), and one for α = β = (n,n).  So ∂N_2/∂I_n = g(2m-I_n).
```

BLIND-B, message 3 of 5: Section 4 (normal form of (NLS), proof of (B1)) and Section 5 (clean chains of resonances).

```text
## 4. Normal form of (NLS), and proof of (B1)

Let φ be not affine: φ(y) = gy+φ_qy^q+..., q ≥ 2, φ_q ≠ 0, g ∈ R (g = 0 allowed).

Proposition 4.1.  Let M ∈ {q,2q}.  There are r_0 ∈ (0,1/16], C_0 ≥ 1, depending only on φ, polynomials N_l ∈ 𝒜_l
(2 ≤ l ≤ q), Z_l ∈ 𝒫_l (q+1 ≤ l ≤ 2q; Z_l := 0 if M = q), with |N_l|, |Z_l| ≤ C_0, and maps Φ, Φ⁻ on {u ∈ W: ||u|| ≤ 2r_0}
with the following properties.
(a) For all wt ∈ 𝒲 and ||w||_wt, ||w'||_wt ≤ 2r_0:  ||Φ(w)-w||_wt ≤ C_0||w||_wt³,
    ||(Φ(w)-w)-(Φ(w')-w')||_wt ≤ C_0(||w||_wt+||w'||_wt)²||w-w'||_wt ≤ ||w-w'||_wt, and the same for Φ⁻.
    Φ(Φ⁻(u)) = Φ⁻(Φ(u)) = u if ||u|| ≤ r_0.
(b) If u ∈ C([0,T];W_2) ∩ C¹([0,T];W) solves (NLS) and ||u(t)|| ≤ r_0, then w := Φ⁻(u) is in the same space and
      i w_n' = n²w_n + Σ_{l=2}^q ∂N_l/∂w*_n + Σ_{l=q+1}^{2q} ∂Z_l/∂w*_n + E_n(w),   Σ_n wt(n)|E_n(w)| ≤ C_0||w||_wt^{2M+1}
    for every wt ∈ 𝒲 with ||w||_wt ≤ 2r_0.
(c) Let M = 2q.  (Z_l)_{α,β} = 0 if ψ(α,β) ≠ 0.  If ψ(α,β) = 0 and β ≁ α, then (Z_{q+1})_{α,β} = φ_q/(q+1).
(d) If g = 0, then N_l = 0 for 2 ≤ l ≤ q.  If g ≠ 0, then N_2 = (g/2)(2m²-Σ_nI_n²), m = Σ_nI_n.
Proof.  Formal part.  H = H_2+Σ_{l≥2}P_l, with P_2 = 0 if g = 0, P_l = 0 for 3 ≤ l ≤ q.  If g ≠ 0 let χ_2,...,χ_L be as in
Proposition 3.3 with L = M if M = q, and L = q+1 if M = 2q.  If g = 0 no such step is needed (T_L := 1).  Then

    T_LH = H_2+N_2+...+N_q+Q_{q+1}+Q_{q+2}+...,     Q_{q+1} = N_{q+1}+P_{q+1} if M = 2q   (N_{q+1} := 0 if g = 0),

because T_LP_{q+1} = P_{q+1}+(degree > q+1), T_LP_l has degree ≥ l, and T_LH_c is given by Proposition 3.3.  If M = 2q, we do
q further steps, l = q+1,...,2q.  Before step l the Hamiltonian is H_2+N_2+...+N_q+Z_{q+1}+...+Z_{l-1}+Q_l+(degree > l) with
some Q_l ∈ 𝒫_l; let Z_l be the part of Q_l with ψ(α,β) = 0, χ'_l the polynomial with the coefficients i(Q_l)_{α,β}/ψ(α,β) if
ψ(α,β) ≠ 0, and 0 otherwise (it is real valued, as ψ(β,α) = -ψ(α,β)).  As |ψ| ≥ 1, |χ'_l| ≤ |Q_l|, 𝓛χ'_l = -(Q_l-Z_l), χ'_l ∈ 𝒫_l^#; e^{ad χ'_l} changes Q_l into Z_l and
does not change the components of degree < l.  (c) and (d) follow (Q_{q+1} is not changed by the later steps).
Analytic part.  Let χ_(1),...,χ_(J) be the polynomials used, in this order, K_1 ≥ 1 a common bound for |χ_(i)|, |𝓛χ_(i)|, r_1 as in
Lemma 1.2 and r_1 ≤ ρ_*/2.  Put Φ_(i) = Φ¹_{χ_(i)}, Φ = Φ_(1)∘...∘Φ_(J), Φ⁻ = Φ_(J)^{-1}∘...∘Φ_(1)^{-1} (flows at time -1),
r_0 ≤ 2^{-J-3}r_1, so that all the flows are applied inside {||.|| ≤ r_1}; r_0 is fixed at the end, so small that all estimates below hold for
||w||_wt ≤ 2r_0.  (a) follows from Lemma 1.2.  Let 𝒪 be the class of the real functions G such that, for all wt ∈ 𝒲,
||X_G(w)||_wt ≤ C||w||_wt^{2M+1} on a ball {||w||_wt ≤ r}, with C, r > 0 depending only on φ.  By Lemma 1.2(b), G ∈ 𝒪 implies
G∘Φ^t_χ ∈ 𝒪 uniformly in |t| ≤ 1 (half the radius, C replaced by 2^{2M+2}C); by Lemma 1.1(a), 𝒫_l ⊂ 𝒪 for l > M; and
Σ_{l>M}P_l ∈ 𝒪, since its vector field is -iΣ_{l≥M}φ_l|u|^{2l}u.  For G ∈ 𝒫_l and χ = χ_(i) ∈ 𝒫_m Taylor's formula

    G∘Φ¹_χ = Σ_{j<J'}(1/j!)ad_χ^jG+∫_0^1((1-t)^{J'-1}/(J'-1)!)(ad_χ^{J'}G)∘Φ^t_χ dt

with J' ≥ M shows G∘Φ¹_χ = (part of degree ≤ M of e^{ad_χ}G)+𝒪; by Lemma 1.2(c) and the same formula for 𝓛χ instead of G the vector
field X_{H_2} is transformed into X_{H_2}+X_{G'}, G' = (part of degree ≤ M of e^{ad_χ}H_2-H_2)+𝒪.  So after the J steps the vector field
X_H is transformed, for w ∈ W_2, into DΦ(w)^{-1}X_H(Φ(w)) = X_{H_2}(w)+Σ_{l≤q}X_{N_l}(w)+ΣX_{Z_l}(w)+X_R(w), R ∈ 𝒪.
If u is as in (b), then w = Φ⁻(u) ∈ C([0,T];W_2) ∩ C¹([0,T];W) by Lemma 1.2(a), and w' = DΦ(w)^{-1}u' because u = Φ(w).  QED

Proof of (B1).  Let wt(n) = e^{a|n|^s}, ||u_0||_wt ≤ ε, u the maximal X_wt-solution, and let ||u(t)||_wt ≤ Aε on [0,t_1], where
2Aε ≤ min(r_0,ρ_*/2).  Use Proposition 4.1 with M = q, w = Φ⁻(u).  Then ||w||_wt ≤ 2Aε.  As ∂N_l/∂w*_n = (∂N_l/∂I_n)w_n with real
∂N_l/∂I_n, (b) gives |w_n(t)| ≤ |w_n(0)|+∫_0^t|E_n|, so ||w(t)||_wt ≤ ||w(0)||_wt+tC_0(2Aε)^{2q+1} and

    ||u(t)||_wt ≤ ||w(t)||_wt+C_0(2Aε)³ ≤ ε+C_0ε³+C_0(2Aε)³+tC_0(2Aε)^{2q+1}     (t ≤ t_1).

Let c := (A-1)/(4C_0(2A)^{2q+1}) and choose ε_0(φ,A) such that C_0ε_0²(1+8A³) ≤ (A-1)/4.  Then the right side is < Aε for
t ≤ cε^{-2q}, ε ≤ ε_0; by continuity and (1.1) the solution exists and ||u(t)||_wt ≤ Aε for 0 ≤ t ≤ cε^{-2q}; for t < 0 use time
reversal.  C_0, r_0, ρ_* depend only on φ, not on a, s.                                             QED (B1)


## 5. Clean chains of resonances

A chain of length K ≥ 1 consists of positive integers ν_0 < ν_1 < ... < ν_K and integers a_j,b_j,c_j,d_j (0 ≤ j < K) with

(5.1)  ν_j+a_j+b_j = ν_{j+1}+c_j+d_j,       ν_j²+a_j²+b_j² = ν_{j+1}²+c_j²+d_j²      (0 ≤ j < K).

Λ := {a_j,b_j,c_j,d_j: 0 ≤ j < K} ("low modes"), V := {ν_0,...,ν_K}.  For a tuple α let #α ∈ Z^Λ count its entries in Λ, i.e.
(#α)_λ = #{i: α_i = λ}.  For i ≤ i' let [i,i'] := Σ_{i≤j<i'}(δ_{a_j}+δ_{b_j}-δ_{c_j}-δ_{d_j}) ∈ Z^Λ, and [i',i] := -[i,i'].
Let L ≥ 1.  The chain is called L-clean if the 4K numbers a_j,b_j,c_j,d_j are distinct, Λ ∩ V = ∅, and if for all 1 ≤ l ≤ L and
all α,β ∈ R^l with Σα_i = Σβ_i, Σα_i² = Σβ_i² the following holds:
(N1) If all entries of α and β are in Λ, then β ~ α.
(N2) It is impossible that exactly one of the 2l entries of α,β is outside Λ.
(N3) If exactly two of the 2l entries are outside Λ and at least one of these two is in V, then one of them is an entry
     ν_i of α, the other one is an entry ν_{i'} of β, and #α-#β = [i,i'].
These conditions are homogeneous: if (ν;a,b,c,d) is an L-clean chain, so is (kν;ka,kb,kc,kd) for every k ∈ N.
(In (N3) i = i' is allowed; then β ~ α.  For |i-i'| ≥ 2 these are "jumps", combinations of several relations (5.1).)

Lemma 5.1.  For all L ≥ 1, R > 1, 0 < ρ ≤ 1/(2L^{1/2}) there is an L-clean chain with |λ| < ρν_0 for all λ ∈ Λ, and ν_K > Rν_0.

Proof.  Step 1: parameters.  Let ν_0 = 1, and let P = (ν_1,...,ν_K; p_0,r_0,...,p_{K-1},r_{K-1}) ∈ R^{3K} be such that
h_j := ν_{j+1}-ν_j ≠ 0.  Put X_j := p_jr_j/h_j and

(5.2)  a_j = ν_{j+1}-X_j,   b_j = ν_j-p_j-r_j-X_j,   c_j = ν_j-p_j-X_j,   d_j = ν_j-r_j-X_j.

Then (5.1) holds: the first equation is clear, and with y = ν_j-X_j, (y-p-r)²-(y-p)²-(y-r)² = -y²+2pr, so
ν_j²+a_j²+b_j²-ν_{j+1}²-c_j²-d_j² = ν_j²-ν_{j+1}²+(ν_{j+1}-X_j)²-(ν_j-X_j)²+2p_jr_j = -2X_jh_j+2p_jr_j = 0.
Step 2: an open set.  Let h = ρ²/(48R), K the least integer with Kh > R, ν_j = 1+jh, p_j = r_j = (hν_{j+1})^{1/2}.  Then X_j = ν_{j+1},
a_j = 0, c_j = d_j = -h-p_j, b_j = -h-2p_j, ν_{j+1} ≤ 1+R+h ≤ 3R, p_j ≤ (3Rh)^{1/2} = ρ/4, so |a_j|,|b_j|,|c_j|,|d_j| ≤ h+ρ/2 < ρ.
Hence the set 𝒰 ⊂ R^{3K} of the parameters with 1 = ν_0 < ν_1 < ... < ν_K, ν_K > R, |a_j|,|b_j|,|c_j|,|d_j| < ρ is open and not empty.
Step 3: identities.  Now a_j,b_j,c_j,d_j are rational functions of P, with denominators h_j.  Let y ∈ Z^{4K} be a vector with the
components y_λ, λ ∈ {a_0,b_0,...,d_{K-1}} (symbols), y^{(j)} := (y_{a_j},y_{b_j},y_{c_j},y_{d_j}), E := (1,1,-1,-1), and e ∈ Z^{K+1}.  Put

    S_1 = Σy_λλ+Σ_{i=0}^K e_iν_i,      S_2 = Σy_λλ²+Σ_{i=0}^K e_iν_i²     (rational functions of P).

Lemma 5.2.  (a) If e = 0 and S_1 ≡ 0, then y = 0.
(b) If S_1² ≡ S_2, then there are κ_j ∈ Z (0 ≤ j < K; κ_{-1} := κ_K := 0) such that, with e'_i := e_i+κ_{i-1}-κ_i, one of the following
holds:  (I) y^{(j)} = κ_jE for all j, and e' = 0 or e' is a unit vector;  (II) for one index j_0, y^{(j_0)} = κ_{j_0}E+(a unit vector of Z⁴),
y^{(j)} = κ_jE for j ≠ j_0, and e' = 0.
Proof.  Let f_j = Σ y_λλ, g_j = Σ y_λλ², sums over λ ∈ {a_j,b_j,c_j,d_j}.  With (y_1,y_2,y_3,y_4) = y^{(j)} and (5.2)

(5.3)  f_j = y_1ν_{j+1}+(y_2+y_3+y_4)ν_j-S X_j-m p_j-n r_j,     S = y_1+y_2+y_3+y_4,  m = y_2+y_3,  n = y_2+y_4.

So f_j does not depend on (p_j,r_j) iff S = m = n = 0, i.e. iff y^{(j)} is a multiple κ_jE.  In this case f_j = κ_j(ν_{j+1}-ν_j) and
g_j = κ_j(ν_{j+1}²-ν_j²) by (5.1).  If this is the case for all j, then S_1 = Σe'_iν_i, S_2 = Σe'_iν_i².
(a) If S_1 ≡ 0, then all f_j are independent of (p_j,r_j), so y^{(j)} = κ_jE and Σ_i(κ_{i-1}-κ_i)ν_i ≡ 0 with ν_0 = 1 and free
variables ν_1,...,ν_K; so κ_{i-1} = κ_i for all i, and κ_j = κ_{-1} = 0.
(b) If f_i and f_j depend on (p_i,r_i), (p_j,r_j), i ≠ j, then a mixed derivative of S_1²-S_2 is 2∂f_i∂f_j ≢ 0; so there is at most
one such index.  If there is none, (Σe'_iν_i)² ≡ Σe'_iν_i², ν_0 = 1; comparing the coefficients of ν_i², ν_iν_j, ν_i, 1 we get
e'_i² = e'_i and e'_ie'_j = 0 for i ≠ j, which is (I).  Let now j be the only such index; omit the index j, write ν = ν_j, ν' = ν_{j+1},
h = ν'-ν.  Then S_1 = f+c_0, S_2 = g+c_1, where c_0, c_1 depend only on ν_1,...,ν_K.  Fix the ν_i and compare in (f+c_0)² ≡ g+c_1 the
coefficients of the polynomials in (p,r), X = pr/h, where
  g = y_1(ν'-X)²+y_2(ν-p-r-X)²+y_3(ν-p-X)²+y_4(ν-r-X)²,   f = f(0)-SX-mp-nr,   f(0) = y_1ν'+(y_2+y_3+y_4)ν.
  p²r²: S² = S.    p²r, pr²: Sm = m, Sn = n.  If S = 0 then m = n = 0, which is excluded; so S = 1.
  p², r²: m² = m, n² = n.
As S = 1, y^{(j)} = (1+y_2-m-n, y_2, m-y_2, n-y_2) = y_2E+(1-m-n,0,m,n), and m,n ∈ {0,1}.  For (m,n) = (0,0),(1,0),(0,1) this is
y_2E+(1,0,0,0), y_2E+(0,0,1,0), y_2E+(0,0,0,1), and for (1,1) it is (y_2-1)E+(0,1,0,0).  So y^{(j)} = κE+(unit vector), i.e. f = κh+λ,
g = κ(ν'²-ν²)+λ² with one λ ∈ {a_j,b_j,c_j,d_j}.  Now (λ+κh+c_0)² ≡ λ²+κ(ν'²-ν²)+c_1, and λ is not constant in (p,r); so κh+c_0 = 0.
This holds for all ν_1,...,ν_K; but κh+c_0 = Σe'_iν_i, so e' = 0, which is (II).                                QED

Step 4: choice of the parameters.  Let 𝒴 be the finite set of all (y,e), y ∈ Z^{4K}, Σ|y_λ| ≤ 2L, e = 0 or e a unit vector.  A rational
function that is not identically 0 vanishes only on a closed subset of 𝒰 without interior.  So there is a non-empty open subset
of 𝒰 on which S_1 ≠ 0 for all (y,0) ∈ 𝒴 with y ≠ 0, and S_1² ≠ S_2 for all (y,e) ∈ 𝒴 with S_1² ≢ S_2.  Choose P with rational components
in it.  We verify (N1)-(N3) for this chain.  The numbers in Λ are distinct (y = δ_λ-δ_λ'), and Λ ∩ V = ∅ as |λ| < ρ < 1 ≤ ν_i.
(N1) y = #α-#β satisfies Σ|y_λ| ≤ 2L, S_1(y,0) = Σα_i-Σβ_i = 0; by Lemma 5.2(a) and the choice of P, y = 0, i.e. β ~ α.
(N2) Let x ∉ Λ be the only entry outside Λ; by symmetry let it be an entry of α.  For y = #β-#α we have Σ_λy_λ = 1, x = S_1(y,0) and
x² = S_2(y,0).  By the choice of P, S_1² ≡ S_2 for (y,0).  Case (I) gives Σ_λy_λ = 0, a contradiction.  In case (II) with e = 0,
κ_{i-1} = κ_i for all i, so all κ_j = 0, y is a unit vector δ_λ, and x = λ ∈ Λ, a contradiction.
(N3) Let ν_i ∈ V be one of the two entries outside Λ, x the other one.  By symmetry let ν_i be an entry of α.  If x is also an entry
of α, then ν_i² ≤ Σβ_j² < Lρ² < 1, a contradiction.  So x is an entry of β.  For y = #α-#β, e = δ_i we have Σ_λy_λ = 0, x = S_1(y,e),
x² = S_2(y,e), hence S_1² ≡ S_2 for (y,e).  In case (II) Σ_λy_λ = 1, a contradiction.  So (I) holds.  As Σ_i e'_i = Σ_i e_i = 1, e' = δ_{i'} for some
i', and x = S_1 = ν_{i'}.  From κ_{j-1}-κ_j = δ_{j,i'}-δ_{j,i} and κ_{-1} = 0 we get κ_j = 1 for i ≤ j < i', κ_j = -1 for i' ≤ j < i, and
κ_j = 0 otherwise; so y = #α-#β = [i,i'].
Finally multiply all ν_i,a_j,b_j,c_j,d_j by a common denominator; this does not change (5.1), (N1)-(N3) or the ratios.      QED
```

BLIND-B, message 4 of 5: Section 6 (tuning and the transfer proposition).

```text
## 6. The transfer proposition

Let φ be not affine.  In this section we fix a 2q-clean chain with |λ| < ρν_0 for λ ∈ Λ, where ρ ≤ 1/(2q+2).  C now denotes
constants that depend ONLY ON φ AND ON THIS CHAIN, in particular not on the scale k ∈ N, on η, γ, t.  The modes used are
kΛ ∪ kV.  For λ ∈ Λ ∪ V we write w[λ] := w_{kλ}, I[λ] := |w_{kλ}|², etc.  Φ, Φ⁻, N_l, Z_l, r_0, C_0 are those of Proposition
4.1 for M = 2q.

6.1 Frequencies and tuning.  For a summable sequence J = (J_n), ||J|| := Σ|J_n| ≤ 1, let Ω_n^0(J) := n²+Σ_{l=2}^q (∂N_l/∂I_n)(J).
As N_l = Σ_{α∈Z^l}c_αI_{α_1}...I_{α_l} with |c_α| ≤ l!C_0,

(6.1)  |(∂N_l/∂I_n)(J)| ≤ C||J||^{l-1},     |Ω_n^0(J)-Ω_n^0(J')| ≤ C||J-J'||     (and Ω_n^0 = n² if g = 0).

Let Δ_j^0(J) := Ω^0[ν_j]+Ω^0[a_j]+Ω^0[b_j]-Ω^0[ν_{j+1}]-Ω^0[c_j]-Ω^0[d_j], 0 ≤ j < K, where Ω^0[λ] := Ω^0_{kλ}(J).

Lemma 6.1 (tuning).  There is η_0 ∈ (0,1) such that for all 0 < η ≤ η_0, k ∈ N there is a sequence J^0 ≥ 0, supported in kΛ,
with |J^0[λ]-η²| ≤ Cη⁴ for λ ∈ Λ, and Δ_j^0(J^0) = 0 for 0 ≤ j < K.
Proof.  If g = 0, Δ_j^0 = k²(ν_j²+a_j²+b_j²-ν_{j+1}²-c_j²-d_j²) = 0; put J^0[λ] = η².  Let g ≠ 0.  For J supported in kΛ, by
Proposition 4.1(d), the terms n² and 2gm cancel in Δ_j^0 and

    Δ_j^0(J) = -g(J[a_j]+J[b_j]-J[c_j]-J[d_j])+G_j(J),

where G_j comes from N_3,...,N_q: a polynomial in the J[λ] with terms of degree 2,...,q-1 only, and coefficients bounded by C.
Put J[b_j] = J[c_j] = J[d_j] = η², J[a_j] = η²(1+ζ_j) (the 4K modes are distinct).  The equations become ζ_j = G_j(J)/(gη²).  For
|ζ|_∞ ≤ 1, |G_j| ≤ Cη⁴ and |∂G_j/∂ζ_i| ≤ Cη⁴; so for small η the right side is a contraction of {|ζ|_∞ ≤ C'η²}.         QED

6.2 Proposition 6.2.  There are ϖ ∈ (0,1], c_2 ∈ (0,1), depending only on φ and on the chain, with the following property.  Let
k ∈ N and let η, γ > 0 satisfy

(6.2)  η+γ/η+η^{2q+1}/γ+|g|γ²η^{-2q} ≤ ϖ.

Let w^0 := Σ_{λ∈Λ}J^0[λ]^{1/2}e_{kλ}+γe_{kν_0}, and let u_0 be a trigonometric polynomial with ||u_0-Φ(w^0)|| ≤ η^{2q+1}.  Then the
solution u of (NLS) with u(0) = u_0 exists on [0,η^{-2q}], Σ_n|u_n(t)| ≤ 8Kη there, and |u_{kν_K}(t_*)| ≥ c_2γ for some
t_* ∈ (0,η^{-2q}].

Proof.  "ϖ small" means: smaller than a positive number depending only on φ and the chain; there are finitely many such
conditions.  Note η ≤ ϖ, γ ≤ ϖη, η^{2q+1} ≤ ϖγ.  Put T_0 := η^{-2q}, D(w) := Σ_{n∉kΛ}|w_n|, Q(w) := Σ_{n∉k(Λ∪V)}|w_n|.

Step 1: the equations.  Claim: for ||w|| ≤ r_0 the system of Proposition 4.1(b) has the form, with I = (|w_n|²)_n,

(6.3)  i w_n' = (Ω_n^0(I)+U_n)w_n+E_n                                        (n ∈ kΛ),
(6.4)  i w[ν_i]' = (Ω^0[ν_i]+U[ν_i])w[ν_i]+Σ_{i'≠i}J_{ii'}w[ν_{i'}]+E[ν_i]      (0 ≤ i ≤ K),
(6.5)  i w_n' = Ω_n^0(I)w_n+E_n                                              (n ∉ k(Λ∪V)),

where |E_n| ≤ C(||w||^{2q-1}D²+||w||^{4q+1}) in (6.3), (6.4), and Σ|E_n| ≤ C(||w||^{2q}Q+||w||^{2q-1}D²+||w||^{4q+1}) in (6.5);  the U_n are
real polynomials in the I[λ], λ ∈ Λ, with terms of degree q,...,2q-1 only and coefficients bounded by C;  (J_{ii'}) is hermitian, and

(6.6)  J_{ii'} = φ_q Σ_{(α,β')∈𝒯_{ii'}} Π_{s: α_s∈Λ}w[α_s] Π_s w[β'_s]* + O(||w||^{2q+2})      (i ≠ i'),

where 𝒯_{ii'} is the set of the pairs (α,β'), β' ∈ Λ^q, α ∈ (Λ∪{ν_{i'}})^{q+1} with exactly one entry ν_{i'}, and #α-#β' = [i',i].
Indeed, ∂N_l/∂w*_n = (∂N_l/∂I_n)w_n.  By (1.2) ∂Z_l/∂w*_n (q+1 ≤ l ≤ 2q) is l times the sum of the terms (Z_l)_{α,(β',n)}w_αw*_{β'} with
Σα_i = Σβ'_i+n, ψ(α,(β',n)) = 0.  Sort them by the number m of the 2l-1 factors with index outside kΛ.
 m ≥ 2: the sum over all n of these terms is ≤ C||w||^{2l-3}D².
 m = 0: by (N2) n ∈ kΛ, by (N1) α ~ (β',n).  So w_αw*_{β'} = Π_s|w_{β'_s}|²·w_n, and the coefficient is real, because
   (Z_l)_{α,β} = (Z_l)_{β,α} = ((Z_l)_{α,β})* if β ~ α.  These terms give U_nw_n.
 m = 1: by (N2) n ∉ kΛ.  Let n' be the index outside kΛ of a factor.  If n = kν_i, then by (N3) n' = kν_{i'} is an entry of α and
   #α-#β' = [i',i].  For i' = i, α ~ (β',n) and we get U_nw_n as before; for i' ≠ i we get the terms J_{ii'}w[ν_{i'}].  Conversely, by
   (5.1) every (α,β') ∈ 𝒯_{ii'}, multiplied by k, satisfies the two sum conditions; for l = q+1 the coefficient is φ_q/(q+1) by
   Proposition 4.1(c), and the factor l = q+1 cancels.  If n ∉ k(Λ∪V), then n' ∉ kV by (N3), so the sum of these terms over
   such n is ≤ C||w||^{2l-2}Q.
 By (N3) the terms of the real function Σ_lZ_l with exactly two factors outside kΛ, at least one of them in kV, have the sum
 Σ_{i,i'}J_{ii'}w[ν_i]*w[ν_{i'}], J_{ii} := U[ν_i]; so (J_{ii'}) is hermitian.  The term E_n of 4.1(b) is ≤ C_0||w||^{4q+1}.

Step 2: a priori bounds.  ||w^0|| ≤ 5Kη ≤ r_0/4 for ϖ small.  Let u be the maximal W-solution, w := Φ⁻(u).  By Proposition 4.1(a)
Φ⁻(Φ(w^0)) = w^0 and

(6.7)  ||w(0)-w^0|| ≤ 2||u_0-Φ(w^0)|| ≤ 2η^{2q+1}.

Also ||u_0|| ≤ ||Φ(w^0)||+η^{2q+1} ≤ 6Kη.  Let T_1 ∈ (0,T_0] be maximal such that u exists on [0,T_1) and ||u|| < 8Kη (≤ r_0),
D(w) < 3(K+1)^{1/2}γ there (true at t = 0).  On
[0,T_1) we have ||w|| ≤ 9Kη, and, as T_0η^{2q} = 1:
(i) By (6.3) |w_n| changes at most by CT_0(η^{2q-1}γ²+η^{4q+1}) = C(γ²/η+η^{2q+1}), n ∈ kΛ.  With (6.7) and Lemma 6.1
(6.8)  |I[λ](t)-J^0[λ]| ≤ C(γ²+η^{2q+2}),     |I[λ](t)-η²| ≤ Cϖη²     (λ ∈ Λ).
(ii) By (6.5) and (6.7) Q(t) ≤ 2η^{2q+1}+C∫_0^t(η^{2q}Q+η^{2q-1}γ²+η^{4q+1})dτ, so by Gronwall Q ≤ C(η^{2q+1}+γ²/η) ≤ Cϖγ.
(iii) The matrix in (6.4) is hermitian, so the Euclidean length |w_V| of w_V := (w[ν_0],...,w[ν_K]) satisfies
     |w_V(t)| ≤ |w_V(0)|+C(γ²/η+η^{2q+1}) ≤ γ(1+Cϖ).
Hence D ≤ (K+1)^{1/2}γ(1+Cϖ)+Cϖγ < 2(K+1)^{1/2}γ, ||w|| ≤ 4Kη(1+Cϖ)+D ≤ 5Kη, ||u|| ≤ ||w||+C_0||w||³ ≤ 6Kη for ϖ small.  By continuity
and (1.1) T_1 = T_0, u exists on [0,T_0], and these bounds hold there.

Step 3: the linear system for the high modes.  By (6.8) |w[λ]| ≥ η/2.  Write w[λ] = |w[λ]|e^{-iϑ_λ}, λ ∈ Λ, with C¹ functions ϑ_λ; by
(6.3) ϑ_λ' = Ω^0[λ]+U[λ]+O(η^{-1}|E[λ]|).  Put Θ_j := ϑ_{a_j}+ϑ_{b_j}-ϑ_{c_j}-ϑ_{d_j}, ξ_0(t) := ∫_0^t(Ω^0[ν_0]+U[ν_0])dτ, ξ_i := ξ_0+Σ_{j<i}Θ_j,
x_i := e^{iξ_i}w[ν_i], x = (x_0,...,x_K).  Then |x| = |w_V| ≤ 2γ and, by (6.4),

(6.9)  i x_i' = (Ω^0[ν_i]+U[ν_i]-ξ_i')x_i+Σ_{i'≠i}J_{ii'}e^{i(ξ_i-ξ_{i'})}x_{i'}+e^{iξ_i}E[ν_i].

Diagonal terms.  By the definitions Ω^0[ν_i]+U[ν_i]-ξ_i' = -Σ_{j<i}(Δ_j^0(I)+Δ_j^U)+O(η^{-1}max_λ|E[λ]|), where Δ_j^U is the same
combination of the U[.] as Δ_j^0 of the Ω^0[.].  By Lemma 6.1, (6.1), (6.8): if g ≠ 0,
  |Δ_j^0(I(t))| = |Δ_j^0(I(t))-Δ_j^0(J^0)| ≤ C||I(t)-J^0|| ≤ C(γ²+η^{2q+2}+D²) ≤ Cϖη^{2q}     by (6.2);
if g = 0, Δ_j^0 = 0.  By (6.8) U[λ] = η^{2q}(U^0_λ+O(ϖ)) for λ ∈ Λ∪V, where U^0_λ = U^0_λ(k) is the value of the part of degree q of U[λ] at the
point I[.] = 1; |U^0_λ| ≤ C.  Finally η^{-1}|E[λ]| ≤ C(η^{2q-2}γ²+η^{4q}) ≤ Cϖη^{2q}.
Off-diagonal terms.  In (6.6) the product has the modulus η^{2q}(1+O(ϖ)) and the phase exp(-i(Σ_{α_s∈Λ}ϑ_{α_s}-Σϑ_{β'_s})); since #α-#β' = [i',i],
the bracket is Σ_{i'≤j<i}Θ_j for i' < i and -Σ_{i≤j<i'}Θ_j for i' > i, i.e. it is ξ_i-ξ_{i'} in both cases.  So the phases cancel in (6.9):
  J_{ii'}e^{i(ξ_i-ξ_{i'})} = η^{2q}(φ_q𝓜_{ii'}+O(ϖ)),     𝓜_{ii'} := number of elements of 𝒯_{ii'},  𝓜_{ii} := 0.
Altogether

(6.10)  i x' = η^{2q}(𝒥+𝒥'(t))x+E',   𝒥 := diag(δ_0,...,δ_K)+φ_q𝓜,   |𝒥'(t)| ≤ Cϖ,   |E'| ≤ C(η^{2q-1}γ²+η^{4q+1}),

where the δ_i = δ_i(k) = -Σ_{j<i}(U^0_{ν_j}+U^0_{a_j}+U^0_{b_j}-U^0_{ν_{j+1}}-U^0_{c_j}-U^0_{d_j}) are real, |δ_i| ≤ C_5 = C_5(φ,chain).
Lower bound for the model.  𝓜 is a symmetric matrix of integers ≥ 0, independent of k, and 𝓜_{j+1,j} ≥ 1: as q ≥ 2, the pair
α = (ν_j,a_j,b_j,λ,...,λ), β' = (c_j,d_j,λ,...,λ) with q-2 entries λ ∈ Λ is in 𝒯_{j+1,j}.  Let r ∈ {1,...,K} be the least number of steps in
which K can be reached from 0 by steps i' -> i with 𝓜_{ii'} > 0.  For δ ∈ [-C_5,C_5]^{K+1} let 𝒥_δ = diag(δ)+φ_q𝓜.  Then (𝒥_δ^m)_{K0} = 0 for
m < r, and (𝒥_δ^r)_{K0} = φ_q^r(𝓜^r)_{K0} ≠ 0: a product with a diagonal factor would belong to a path with less than r steps, and all
other products have the same sign.  So the entire function s -> (e^{-is𝒥_δ})_{K0} is not identically 0, and by compactness

    c_* := min_{δ∈[-C_5,C_5]^{K+1}} max_{0≤s≤1}|(e^{-is𝒥_δ})_{K0}| > 0,     c_* = c_*(φ,chain).

Comparison.  Let s_* ∈ (0,1] be such that |(e^{-is_*𝒥})_{K0}| ≥ c_*, t_* := s_*η^{-2q}, x^0(t) := γexp(-iη^{2q}t𝒥)e_0, e_0 = (1,0,...,0).  By (6.7)
|x(0)-γe_0| ≤ 2η^{2q+1} (ξ_0(0) = 0).  As exp(-iη^{2q}t𝒥) is unitary, by (6.10)
  |x(t)-x^0(t)| ≤ 2η^{2q+1}+∫_0^{T_0}(η^{2q}Cϖ·2γ+|E'|)dτ ≤ C(η^{2q+1}+ϖγ+γ²/η) ≤ Cϖγ      (0 ≤ t ≤ T_0),
so |w[ν_K](t_*)| = |x_K(t_*)| ≥ (c_*-Cϖ)γ.

Step 4: back to u.  Let w = w(t_*), w^low := Σ_{λ∈Λ}w[λ]e_{kλ}.  By Proposition 4.1(a) (with wt = 1)
  |u_{kν_K}(t_*)-w[ν_K]| ≤ |Φ(w^low)_{kν_K}|+C_0(2||w||)²||w-w^low|| ≤ |Φ(w^low)_{kν_K}|+Cη²γ.
Let wt(n) = e^{b|n|}, b ≥ 0 determined by e^{bkρν_0} = r_0/(5Kη) ≥ 1.  Then ||w^low||_wt ≤ r_0, so ||Φ(w^low)||_wt ≤ 2r_0 by 4.1(a) and
  |Φ(w^low)_{kν_K}| ≤ 2r_0e^{-bkν_K} = 2r_0(5Kη/r_0)^{ν_K/(ρν_0)} ≤ Cη^{2q+2} ≤ Cϖγ,     as ν_K/(ρν_0) ≥ 1/ρ ≥ 2q+2.
So |u_{kν_K}(t_*)| ≥ (c_*-Cϖ)γ ≥ c_2γ with c_2 := c_*/2, if ϖ is small.  Now ϖ is fixed.                             QED
```

BLIND-B, message 5 of 5: result, and Sections 7 and 8. Messages 1 to 5 together are the complete text of BLIND-B.md.

VERDICTS
- (A): RECONSTRUCTED
- (B1): RECONSTRUCTED
- (B2): RECONSTRUCTED
- (B3): RECONSTRUCTED

The statement is true as it stands. I reread the whole proof as a hostile referee and found no remaining gap. Nobody else has checked it. The repository was not opened, no git was used, and I did not search the web for the statement. From the hinted paper I read the statements, but nothing in the proof depends on them.

Points to compare with your own proof:
1. **Black box:** Maspero's Theorems 1.1 and 1.2 are stated for the defocusing equation. Theorem 1.2 covers the weights <j>^s e^{a|j|} with 1 ≤ p ≤ 2. The weights e^{a|n|^s} with s < 1 appear only among the examples for his condition (W)_p. So a proof that quotes him needs an extra argument for φ'(0) < 0 and for s < 1. My proof avoids this: (A) uses the gap lengths of the Zakharov-Shabat system, and (B) uses a finite-order normal form built from their commuting squares.
2. **Which actions are tuned:** the actions of w = Φ⁻(u) must be tuned, not those of u. The data therefore have to be u_0 = Π_NΦ(w^0). The choice u_0 = w^0 is not covered by the argument, because Φ(w^0)-w^0 = O(η³) is not small against γ = η^{q+1}.
3. **Size of the high modes:** the window is η^{2q+1} << γ and |g|γ² << η^{2q}. The normal form has to go to degree 2q, so that its remainder is O(η^{4q+1}).
4. **Resonances over several links:** jumps ν_i → ν_{i'} are true resonances of length 2|i-i'|+1. For 2|i-i'| ≤ q they enter at leading order. They are harmless because all entries of the hopping matrix φ_q𝓜 have the same sign.

```text
## 7. Proof of (B2) and (B3)

Let wt(n) = e^{a|n|^s}.  In both proofs a chain is fixed first, then ϖ, c_2 of Proposition 6.2, then ε is small.  The data are
u_0 := Π_NΦ(w^0), Π_N = projection onto the modes |n| ≤ N, with N so large that ||(1-Π_N)Φ(w^0)|| ≤ η^{2q+1}; u_0 is a trigonometric
polynomial, and by Proposition 4.1(a), if ||w^0||_wt ≤ ε/2 and ε is small (ε ≤ 2r_0),

(7.1)  ||u_0||_{a,s,1} ≤ ||Φ(w^0)||_wt ≤ 2||w^0||_wt ≤ ε.

By Lemma 6.1 J^0[λ]^{1/2} ≤ 2η, and |kλ| ≤ ρkν_0 for λ ∈ Λ.  So with Γ := wt(kν_0) = e^{a(kν_0)^s}

(7.2)  ||w^0||_wt ≤ 8KηΓ^{ρ^s}+γΓ,     ||u(t_*)||_{ϑa,s,∞} ≥ |u_{kν_K}(t_*)|e^{ϑa(kν_K)^s} ≥ c_2γΓ^{ϑR^s}     if ν_K ≥ Rν_0.

Proof of (B2).  Let a, s, ϑ, B, δ be given.  Let δ' := min{1,δ/(2q)}, let R > 1 satisfy ϑR^s ≥ B+2q+3, and let ρ > 0 satisfy
ρ^s ≤ δ'/2 and ρ ≤ 1/(2q+2) (then ρ ≤ 1/(2(2q)^{1/2}) too).  Take a 2q-clean chain with |λ| < ρν_0 (λ ∈ Λ), ν_K > Rν_0 (Lemma 5.1,
L = 2q).  Then K, ν_0, ϖ, c_2 are fixed.  For 0 < ε < 1 let

    η := ε^{1+δ'},   γ := η^{q+1},   k := the largest integer with a(kν_0)^s ≤ log(1/ε).

For small ε: η ≤ η_0, and (6.2) holds because its left side is η+η^q+η^q+|g|η².  Also k ≥ 1, Γ ≤ 1/ε, and by the maximality of k and
(k+1)^s ≤ k^s+1, Γ ≥ e^{-aν_0^s}/ε.  By (7.2)
  ||w^0||_wt ≤ 8Kε^{1+δ'-ρ^s}+ε^{(1+δ')(q+1)-1} ≤ 8Kε^{1+δ'/2}+ε^{q+δ'(q+1)} ≤ ε/2     for small ε, as q ≥ 2,
so (7.1) holds.  By Proposition 6.2 the solution exists on [0,η^{-2q}], Σ|u_n(t)| ≤ 8Kη = 8Kε^{1+δ'} ≤ ε there, and T := t_* satisfies
0 < T ≤ η^{-2q} = ε^{-2q-2qδ'} ≤ ε^{-2q-δ}, and since γ = ε^{(1+δ')(q+1)} ≥ ε^{2q+2}
  ||u(T)||_{ϑa,s,∞} ≥ c_2ε^{2q+2}(e^{-aν_0^s}/ε)^{ϑR^s} ≥ c_2e^{-aν_0^sϑR^s}ε^{-B-1} ≥ ε^{-B}     for small ε.
"Small" depends only on φ, a, s, ϑ, B, δ.                                                             QED (B2)

Proof of (B3).  Let φ'(0) = g = 0 and let a, s, ϑ, A be given.  Let ρ := 1/(2q+2), let R > 1 satisfy ϑR^s ≥ 2, take a 2q-clean
chain with |λ| < ρν_0, ν_K > Rν_0; so K, ν_0, ϖ, c_2 are fixed.  Let c_3 := ϖ/4 and let k be the least positive integer such that
Γ = e^{a(kν_0)^s} ≥ 18KA/(c_2c_3).  k and Γ do not depend on ε.  For ε > 0 put

    η := ε/(18KΓ),   γ := c_3η.

For small ε (6.2) holds, since its left side is η+c_3+η^{2q}/c_3 ≤ ϖ, and η ≤ η_0.  By (7.2) ||w^0||_wt ≤ 9KηΓ = ε/2, so (7.1) holds.  By
Proposition 6.2 Σ|u_n(t)| ≤ 8Kη ≤ ε on [0,η^{-2q}], T := t_* ≤ η^{-2q} = Cε^{-2q} with C := (18KΓ)^{2q} = C(φ,a,s,ϑ,A), and
  ||u(T)||_{ϑa,s,∞} ≥ c_2c_3ηΓ² = c_2c_3Γε/(18K) ≥ Aε.                                                    QED (B3)

## 8. The referee's list

Cited theorems.  Only textbook facts are used: the contraction principle, Gronwall's inequality, Cauchy's estimates, Rouche's
theorem, the implicit function theorem for analytic functions on a Banach space, Parseval's formula.  No theorem on (NLS) is quoted.
The black box of the hint is NOT used.  Maspero's Theorems 1.1 and 1.2 are stated for the defocusing cubic equation, and Theorem 1.2 for the
weights <j>^s e^{a|j|}, 1 ≤ p ≤ 2.  Weights e^{a|n|^s} with s < 1 appear there only in the examples for his condition (W)_p (with constants
independent of a, s), and the focusing sign g < 0 is not covered by the statements.  So whoever quotes the theorem has to add an argument for
these two points.  Here Section 2 replaces it in (A), and Proposition 3.3 (a normal form of finite order, obtained from the commuting
functionals F^(n)) replaces it in (B); both hold for g > 0 and g < 0 and for all weights in 𝒲.

Normalisation and sign.  With v = (g/2)u* the compatibility condition of (2.1) is exactly i u_t+u_xx = g|u|²u on R/2πZ.  The sign of g
enters only through σ_n² = (g/2)|b_n|²(1+O(||u||²)): for g > 0 the two zeros μ_n^± are real, for g < 0 they are complex conjugate.  All
arguments use only that σ_n², τ_n are real and conserved, and |σ_n|.  In Section 6 g enters through |g| and through 1/g in Lemma 6.1.

Constants.  (A), (B1): φ -> g, q, ρ_*, ρ_2, ρ_3 -> χ_l, K_1, r_1, r_0, C_0 -> (A) -> c, ε_0.  The weight enters only through wt(m+n) ≤ wt(m)wt(n),
wt(-n) = wt(n), wt ≥ 1; so the constants are the same for all a > 0, 0 < s ≤ 1.  (B2): φ; a,s,ϑ,B,δ -> δ' -> R, ρ -> chain -> C, C_5, c_*, η_0 ->
c_2, ϖ -> ε_1 -> ε -> η, γ, k -> J^0 -> N.  (B3): φ; a,s,ϑ,A -> R, ρ -> chain -> c_2, ϖ -> c_3 -> k, Γ -> C, ε_2 -> ε -> η, γ -> N.  No constant of
Section 6 depends on k; the numbers U^0_λ(k), δ_i(k) may depend on k, but they stay in a fixed compact set.

Resonances.  All (α,β) ∈ Z^l×Z^l, l ≤ 2q, are controlled by (N1)-(N3).  The jumps over several links of the chain, which are resonances of
length l = 2|i-i'|+1, cannot be avoided; for 2|i-i'| ≤ q they enter in the leading order.  They do no harm, because all coefficients of
P_{q+1} are equal, so that all entries of φ_q𝓜 have the same sign, and because all phases are cancelled by the same ξ_i.

High modes against tuning.  The tuning is destroyed by changes of the actions of size >> η^{2q}.  The actions of the low modes change by
O(γ²+η^{2q+2}): γ² comes from the exchange with the high modes, η^{2q+2} from the remainder O(η^{4q+1}) during the time η^{-2q}; this is why the
normal form is carried to degree 2q.  The high modes themselves contribute O(γ²).  So |g|γ² << η^{2q} suffices.  On the other hand γ >> η^{2q+1} is
needed because of the remainder and of the choice of u_0.  γ = η^{q+1} satisfies both.  The choice u_0 = Π_NΦ(w^0) (and not u_0 = w^0) is
necessary in this argument: the actions of w = Φ⁻(u) have to be tuned, not those of u, and Φ(w^0)-w^0 = O(η³) is not small against γ.

Exponents.  Time: η^{-2q} = ε^{-2q-2qδ'}, 2qδ' ≤ δ.  Data: 8KηΓ^{ρ^s} ≤ 8Kε^{1+δ'-δ'/2}, γΓ ≤ ε^{(1+δ')(q+1)-1}.
Final size: γΓ^{ϑR^s} ≥ const·ε^{2q+2-(B+2q+3)}.
For g = 0 no tuning is needed, γ = c_3η is allowed, and the loss δ disappears.

Sanity checks by computer (not part of the proof).
(i) Exact arithmetic: for random rational chains (5.2) with (K,L) = (2,4), (2,6), (3,4), (3,5) all solutions of the two sum conditions in
(N1)-(N3) were enumerated: no violation; the only solutions with two high entries were the [i,i'], |i-i'| ≤ (L-1)/2.
(ii) The zero curvature equation, the conservation of τ_n and σ_n², and {F^(n),F^(m)} = 0 hold numerically for g = 1 and g = -1; the quartic
part of F^(n) is the one given by (3.4).
(iii) The non-action coefficients of T_2H_c at 180 resonances with l = 3 vanish exactly, as Proposition 3.3 predicts; ∂N_3/∂I_n and ∂N_4/∂I_n
agree with the expansion of the Bogoliubov frequencies of a plane wave.
(iv) PDE runs for q = 3 with the chain (ν_0,ν_1;a,b,c,d) = (2,3;-3,-11,-10,-5), where 𝓜_{10} = 288.  φ(y) = y³: complete transfer from ν_0 to ν_1 at
t = 88.2, 493, 1819 for η = 0.2, 0.15, 0.12; predicted π/(2·288η⁶) = 85.2, 479, 1827.  φ(y) = gy+0.02y³, g = 2 and g = -2, η = 0.12, γ = 10^{-5},
u_0 = Φ(w^0) (steps χ_2, χ_3): maximal |u_{ν_1}|/γ = 0.53 and 0.58 with equal amplitudes (predicted 0.52 and 0.57), and 1.000 in both cases with
the tuned amplitude of the mode a (relative change of I_a about 0.2 percent).  With u_0 = w^0 instead of Φ(w^0) it is only 0.96 and 0.95.
```
