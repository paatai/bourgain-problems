<!-- Blind reconstruction: P128, Theorem G (sparse symmetric Cantor sets with e_i = O(1/i) and divergent sum of the R_i are in the class U) and Theorem H (explicit example with 0 < beta <= 1); result: reconstructed; both follow from one explicit criterion (Theorem A there).
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-8c59bc06-e79e-5293-abeb-ba35e8534232) that saw only the statement, the facts (F1), (F2), (F3), and no hint except the remark that Jensen inequality and harmonic measure alone do not seem to be enough in the critical case, not our proof; last part sent 19:37 UTC, 22 December 2026;
2 part(s), joined here without changes by the coordinator. No human has checked this text. -->

Blind check of the Cantor set / class U statement (Theorems 1 and 2).
VERDICTS.
- THEOREM 1: RECONSTRUCTED.
- EXAMPLE with β=1 (and all 0<β≤1): RECONSTRUCTED.
- THEOREM 2: RECONSTRUCTED.
Nothing is missing. Of your facts only (F1) is used, and it is proved in two lines. There is no compactness argument: both theorems follow from one explicit criterion (Theorem A), with n_i about 2+(2/log 2)·i/R_i and ν_i=½exp(−2i/R_i).
The further property of Φ that is needed: ∫_ℓ Im Φ=0 for all gaps makes Φ almost REAL slightly above the arcs of every step j_i. This improves the harmonic-measure factor e^τ to cosh τ, with τ=e_{i+1}s_{i+1}, and that is enough for β=1.
This is part 1 of 2 of the complete BLIND.md: Sections 0-2 and Section 3 up to Step 2. Part 2 has the Main Lemma, Steps 4-5, the referee check, remarks and log.

----- BLIND.md, part 1 of 2 -----

# BLIND.md (blind-g)

Started Tue 22 Dec 2026, 19:14 UTC (date -u). Proof found 19:23, written up and checked until 19:36 UTC.
Rules kept: repository not opened, no web search, no git, no other agents.

## 0. Statement (word for word as received)

SETTING. T = R/2piZ is the unit circle; points are given by their angles; |A| is the length of a set A. Let L_0 in (0,2pi) and let eps_j in (0,1) for j >= 1. Let E be the symmetric Cantor set that is obtained from a closed arc E_0 of length L_0 if in step j = 1, 2, ... one removes from each of the 2^{j-1} remaining arcs the open middle arc of relative length eps_j. Let P_k = prod_{j<=k}(1-eps_j). The gaps of E are the components of T \ E (the arc T \ E_0 and the arcs that were removed). Let J_E be the space of all functions Phi, continuous on the closed unit disc and analytic inside, with Phi(0) = 0 and integral_l Im Phi dtheta = 0 for every gap l of E. For |E| = 0 we say that E is in the class U if Phi = 0 is the only function in J_E with Re Phi = 0 on E. (Background: this holds if and only if every real function u that is harmonic in the disc, C^1 up to the circle, and satisfies u = 0 and D_n u = 0 on E vanishes identically; Phi = z(u_x - i u_y).)

THEOREM 1. Let e_1, e_2, ... in (0,1/2] with sup_i i e_i < infinity, let R_i = prod_{m<=i}(1-e_m) -> 0 and sum_i R_i = infinity. Then there are integers n_i >= 2 and numbers nu_i > 0, which depend only on the sequence (e_m), with the following property. Let 0 = j_0 < j_1 < j_2 < ... with j_i - j_{i-1} >= n_i, let eps_{j_i} = e_i, and let 0 < eps_j <= nu_i 2^{j-j_i} for j_{i-1} < j < j_i. Then |E| = 0 and E IS in the class U.
EXAMPLE. e_i = min(1/2, beta/i) with 0 < beta <= 1, in particular the critical case beta = 1.

THEOREM 2 (an explicit set). Let 0 < beta <= 1, let eps_j = beta/i if j = 2^i with an integer i >= 2, and eps_j = 2^{-j} for all other j >= 1. Then |E| = 0 and E is in the class U.

FACTS that you may use without proof. (F1) If |E| = 0 and E is not in U, then there is a function Phi in J_E, Phi not 0, with Phi = 0 on E (real and imaginary part; E is perfect). (F2) For the converse direction it is known that for sum_i R_i < infinity (and j_i that grow fast enough, other eps_j small enough) E is NOT in U; so the condition sum R_i = infinity cannot be dropped, and for beta > 1 the example is false. (F3) sum_k P_k = infinity alone does not imply that E is in U.

## 1. Verdicts and idea

THEOREM 1: RECONSTRUCTED. EXAMPLE, including β=1: RECONSTRUCTED. THEOREM 2: RECONSTRUCTED.
Both theorems follow from one explicit criterion (Theorem A in 3.1); no compactness argument is used. The only tools are the Poisson formula and Jensen's inequality. Of the facts only (F1) is used (two-line proof in 3.2).

Idea. Suppose Φ≠0, Φ=0 on E, |Φ|≤1. Let e^{−s_i} be the maximum of |Φ| slightly above the arcs of step j_i, away from their end points. Then s_i→∞.
(i) Further property of Φ: ∫_ℓ Im Φ=0 for all gaps ℓ makes Im Φ almost 0 slightly above the arcs of every step j_i. So on all these scales Φ is almost REAL.
(ii) If F is real on A⊂∂D, |F|≤e^{−s} on A, |F|≤1 on B=∂D∖A, and B has harmonic measure ω at z_0, then harmonic measure alone gives |F(z_0)|≤e^{−s}·e^{sω}. Reality improves this to |Re F(z_0)|≤e^{−s}(cosh(sω)+O(ω)sinh(sω)) (Main Lemma; compare the theorem of Duffin and Schaeffer on real entire functions of exponential type).
(iii) Hence s_{i+1} ≤ s_i+log cosh(e_{i+1}s_{i+1})+small, instead of s_{i+1} ≤ s_i+e_{i+1}s_{i+1}. As log cosh τ≤τ²/2, the divergence s_i→∞ forces s_i≥ci. As log cosh τ≤τ−½min(1,τ), the quantity R_is_i loses at least cR_i·min(1,e_{i+1}s_{i+1}) in each step, so Σ_i(i+1)(R_i−R_{i+1})<∞, that is ΣR_i<∞. Contradiction.
(iv) All errors are ≤exp(−ci/R_i), fixed before Φ is known; Jensen gives s_i≤C_Φ/R_i, so the errors are negligible for i≥i_0(Φ).

## 2. Could the statement be false? (checked first)

* Jensen's inequality and harmonic measure only give s_{i+1}≤s_i+e_{i+1}s_{i+1}, i.e. R_is_i is nonincreasing. The choice s_i=c/R_i satisfies this for every sequence (e_m) (for β=1: s_i=ci), so these tools alone give no contradiction.
* With the reality of Φ: for e_i=β/i put s_i=iy_i. Then i(y_{i+1}−y_i)≈log cosh(βy_{i+1})−y_{i+1}. For β≤1 the right side is negative for y>0, so y_i→0 and then s_i stays bounded. For β=1 and large y it is ≈−log 2: slow (y_i drops by log 2 when i grows by the factor e), but it is enough. For β>1 the equation y=log cosh(βy) has a solution y>0, and s_i=iy is unbounded. This agrees with (F2). So β=1 is exactly the last case in which the statement can hold, and it does hold.
* If ΣR_i<∞, then s_i=R_i^{-1}(1+log 2·Σ_{k≥i}R_k) satisfies s_{i+1}≤s_i+log cosh(e_{i+1}s_{i+1}). So the inequality in (iii) does not exclude more than (F2) allows.

## 3. Proof

### 3.1 The criterion, and how the theorems follow
For a sequence 0=j_0<j_1<j_2<… of integers let e_i=ε_{j_i}, R_i=Π_{m≤i}(1−e_m), R_0=1, and
   g_i = 2^{1−(j_{i+1}−j_i)} + Σ_{j_i<j<j_{i+1}} ε_j.
THEOREM A. Assume (A1) e_i≤1/2, Q:=sup_i i·e_i<∞, R_i→0, Σ_iR_i=∞;  (A2) g_i ≤ exp(−2(i+1)/R_{i+1}) for all large i. Then |E|=0 and E is in U.

Theorem A ⇒ Theorem 1. Given (e_m), let ν_i=½exp(−2i/R_i) and let n_i≥2 be the smallest integer with 2^{1−n_i}≤½exp(−2i/R_i). These numbers depend only on (e_m). If (j_i), (ε_j) are as in Theorem 1, then Σ_{j_{i−1}<j<j_i}ε_j≤ν_iΣ_{p≥1}2^{−p}=ν_i, so g_{i−1}≤exp(−2i/R_i) for all i≥1. This is (A2).
Example. i·e_i≤1. R_i→0 because Σe_i=∞. R_i≥½Π_{m=2}^{i}(1−1/m)=1/(2i), so ΣR_i=∞. (For β=1: R_i=1/(2i), ν_i=½e^{−4i²}, and n_i=⌈2+4i²/log 2⌉.)
Theorem A ⇒ Theorem 2. Let j_0=0 and j_i=2^i for i≥1. Then e_1=ε_2=1/4 and e_i=β/i≤1/2 for i≥2; so Q≤1, R_i→0 and R_i≥(3/4)Π_{m=2}^{i}(1−1/m)=3/(4i), ΣR_i=∞. For i≥1, g_i≤2^{1−2^i}+Σ_{j>2^i}2^{−j}=3·2^{−2^i}, and exp(−2(i+1)/R_{i+1})≥exp(−(8/3)(i+1)²). For i≥9 we have 2^i log 2−log 3≥(8/3)(i+1)² (i=9: 353.8≥266.7; then the left side at least doubles and the right side grows by a factor ≤1.21 in each step). So (A2) holds for i≥9.

### 3.2 Set-up
Let (A1), (A2) hold. |E|=lim L_0P_k≤lim L_0R_i=0. Suppose E is not in U. By (F1) there is Φ∈J_E, Φ≢0, with Φ=0 on E. [Proof of (F1): let Φ∈J_E, Φ≢0, Re Φ=0 on E, a∈E. As |E|=0, the C¹ function θ↦∫_a^θ Im Φ vanishes on E; E is perfect, so its derivative Im Φ vanishes on E.] We may assume |Φ|≤1 on the closed disc.
Notation. ι is the imaginary unit (i is an index). E_j is the union of the 2^j arcs after step j. λ_i is the length of the components of E_{j_i}; so λ_{i+1}≤λ_i/2. C_Φ denotes constants that may depend on E and Φ but not on i. Put
   x_i=exp(−(i+1)/(4R_{i+1})),   δ_i=x_i⁴λ_i,   r_i=x_i²λ_i.
x_i is nonincreasing, x_i≤e^{−(i+1)/4}, and (A2) says g_i≤x_i⁸. All statements below are for i≥i_0. Here i_0 may depend on E and Φ and is increased finitely many times; at the start let (A2) hold and x_i≤1/4 for i≥i_0. Let
   A_i={(1−δ_i)e^{ιθ} : θ in a component I of E_{j_i}, dist(θ,∂I)≥r_i},   V_i=max_{A_i}|Φ|,   s_i=log(1/V_i).

(3.1) V_i→0, i.e. s_i→∞. Indeed the end points of I belong to E, so each point of A_i has distance ≤δ_i+λ_i from a zero of Φ on the circle, and Φ is uniformly continuous.
(3.2) s_i≤C_Φ/R_i. Indeed let Φ=z^NΨ, Ψ(0)≠0. By Jensen's inequality, for ρ=1−δ_i≥1/2, (1/2π)∫log|Φ(ρe^{ιθ})|dθ≥log|Ψ(0)|−N log 2. The integrand is ≤0, and it is ≤−s_i on the angles of A_i. These have measure 2^{j_i}(λ_i−2r_i)≥½L_0P_{j_i}≥c_E·R_i with c_E=½L_0Π'(1−ε_j)>0, where Π' is over all j∉{j_1,j_2,…} (Σ'ε_j<∞ by (A2)).

Poisson kernel. Let p(t)=(1/2π)(1−a²)/((1−a)²+4a sin²(t/2)), |t|≤π, with 1/2≤a<1, d=1−a. Then
   p≤1/(πd);   ∫|p'|dt≤2/(πd);   ∫_{r≤|t|≤π}p dt≤3d/r;   |(log p)'|≤1/d.          (3.3)
(First: maximum at t=0. Second: ∫|p'|=2(max p−min p). Third: |sin(t/2)|≥|t|/π gives p≤(3π/8)d/t². Fourth: with X=2a^{1/2}|sin(t/2)| we have |(log p)'|=2a|sin t|/(d²+X²)≤2a^{1/2}X/(2dX).)

### 3.3 Step 1: Φ is almost real on A_i
CLAIM. |Im Φ|≤4x_i² on A_i.
Proof. Let z_0=(1−δ_i)e^{ιθ_0}∈A_i, θ_0∈I, and let P be the Poisson kernel of the unit disc at z_0: (3.3) with a=1−δ_i, d=δ_i. Since |E|=0, Im Φ(z_0)=∫_{T∖I}P·Im Φ dθ+Σ_{gaps ℓ⊂I}∫_ℓP·Im Φ dθ.
As dist(θ_0,∂I)≥r_i, the first term is ≤3δ_i/r_i=3x_i². For a gap ℓ⊂I with centre c, ∫_ℓIm Φ=0 gives |∫_ℓP·Im Φ|=|∫_ℓ(P−P(c))Im Φ|≤|ℓ|∫_ℓ|P'|. So the sum over ℓ⊂I is ≤max_{ℓ⊂I}|ℓ|·2/(πδ_i). A gap ℓ⊂I is removed in some step j>j_i. If j<j_{i+1}, then |ℓ|≤ε_jλ_i≤g_iλ_i. If j≥j_{i+1}, then |ℓ| is at most the length of a component of E_{j_{i+1}−1}, so |ℓ|≤2^{−(j_{i+1}−1−j_i)}λ_i≤g_iλ_i. Hence the sum is ≤(2/π)g_iλ_i/δ_i≤(2/π)x_i⁴≤x_i². ∎

### 3.4 Step 2: harmonic measure of the enlarged gaps of the next level
CLAIM. Let D'={|z|<1−δ_{i+1}}, B=∂D'∖A_{i+1}, z_0∈A_i. The harmonic measure ω of B at z_0 with respect to D' satisfies ω≤e_{i+1}+6x_i².
Proof. Let z_0=(1−δ_i)e^{ιθ_0}, θ_0∈I. In the angle θ, harmonic measure at z_0 has the density p(θ−θ_0) with a=(1−δ_i)/(1−δ_{i+1})≥1/2 and d=1−a. Since δ_{i+1}≤δ_i/2, we have δ_i/2≤d≤δ_i. The angles of B lie in T∖I or in one of the following two sets.
(α) Gaps in I that are removed in the steps j_i<j<j_{i+1}. Total length ≤Σε_jλ_i≤g_iλ_i, so the measure is ≤(2/(πδ_i))g_iλ_i≤x_i⁴.
(β) For each component ("cell") q of E_{j_{i+1}−1} in I: its middle gap, of length e_{i+1}|q|, and four intervals of length r_{i+1} at the end points of the two components of E_{j_{i+1}} in q. As |q|≥2λ_{i+1}, their total length is ≤(e_{i+1}+2x_{i+1}²)|q|. As |q|≤2^{1−(j_{i+1}−j_i)}λ_i≤x_i⁸λ_i=x_i⁴δ_i, (3.3) shows that p varies on q at most by the factor exp(2|q|/δ_i)≤exp(2x_i⁴)≤1+4x_i⁴. So the measure is ≤(1+4x_i⁴)(e_{i+1}+2x_{i+1}²)∫_qp. Sum over q: ≤(1+4x_i⁴)(e_{i+1}+2x_i²)≤e_{i+1}+2x_i²+4x_i⁴.
T∖I has measure ≤3d/r_i≤3x_i². Altogether ω≤e_{i+1}+5x_i²+5x_i⁴≤e_{i+1}+6x_i². ∎

----- end of part 1 of 2; part 2 follows -----

Blind check of the Cantor set / class U statement (Theorems 1 and 2).
VERDICTS. THEOREM 1: RECONSTRUCTED. EXAMPLE with β=1 (and all 0<β≤1): RECONSTRUCTED. THEOREM 2: RECONSTRUCTED. Nothing is missing.
This is part 2 of 2 of the complete BLIND.md: Main Lemma, recursion, contradiction, referee check, remarks, log. Part 1 (sent just before) has the statement, Theorem A with the deduction of both theorems, the notation (x_i, δ_i, r_i, A_i, V_i, s_i), (3.1)-(3.3) and Steps 1-2.
By-product (R1): much slower growth is enough. For β=1, (j_{i+1}−j_i)/i→∞ suffices, if the other ε_j are small enough. For example, ε_j=β/i at j=i³ and ε_j=2^{−j} otherwise gives a set in U.

----- BLIND.md, part 2 of 2 -----

### 3.5 Step 3: the Main Lemma
LEMMA. Let D' be a disc, z_0∈D', B⊂∂D' a finite union of arcs, A=∂D'∖B, μ the harmonic measure of D' at z_0, ω=μ(B). Let F be analytic in D' and continuous on the closed disc, 0<V<1, η≥0, and let
   |F|≤1 on B,   |F|≤V and |Im F|≤η on A.
Let s=log(1/V), 0<κ<1, σ=sω+log(1/κ). Then
   |Re F(z_0)| ≤ V cosh σ + 2 sinh σ·[ωV/(1−V²)+ηκ/(1−κ²)].          (3.4)
(For η=0, κ→1: |Re F(z_0)|≤V cosh(sω)+(2ωV/(1−V²))sinh(sω). Harmonic measure alone gives Ve^{sω}.)
Proof. Let w be the bounded harmonic function in D' with boundary values 1 on B and 0 on A, w~ its conjugate with w~(z_0)=0, and m=exp(−s(w+ιw~)). Then m is analytic, V≤|m|≤1, m(z_0)=e^{−sω}; m is continuous up to ∂D' except at the end points of the arcs of B; |m|=1 on A and |m|=V on B. Put
   k=κm/(1−κ²m²),   H=Re[(1+κ²m²)/(1−κ²m²)].
As |κm|≤κ<1, k is bounded and analytic, and H is bounded, harmonic and positive. Since κm(z_0)=e^{−σ}, k(z_0)=1/(2 sinh σ) and H(z_0)=coth σ.
On A we have |m|=1, so k=(κm−κ³m̄)/|1−κ²m²|² and H=(1−κ⁴)/|1−κ²m²|². Hence |Re k|≤κ(1−κ²)/|1−κ²m²|²=κH/(1+κ²)≤H/2, and |k|≤κ/(1−κ²). On B, |k|≤κV/(1−κ²V²)≤V/(1−V²).
Fk is bounded, analytic, and continuous up to ∂D' except at finitely many points, so F(z_0)k(z_0)=∫Fk dμ. Since k(z_0)>0,
   k(z_0)|Re F(z_0)| = |∫Re(Fk)dμ| ≤ ∫_A(|Re F||Re k|+|Im F||k|)dμ+∫_B|k|dμ ≤ (V/2)∫_AH dμ+ηκ/(1−κ²)+ωV/(1−V²).
As H>0, ∫_AH dμ≤∫H dμ=H(z_0)=coth σ. Multiply by 2 sinh σ. ∎

### 3.6 Step 4: the recursion between the levels
CLAIM. For i≥i_0 and τ_i:=e_{i+1}s_{i+1},
   s_{i+1} ≤ s_i+log cosh τ_i+(9/4)e_{i+1}tanh τ_i+t_i   with 0≤t_i≤(i+1)^{−2}.          (3.5)
Proof. By (3.1) we may assume V_i≤1/3 for i≥i_0. Let z_0∈A_i. Apply the Lemma to F=Φ, D'={|z|<1−δ_{i+1}}, A=A_{i+1}, B=∂D'∖A_{i+1}, V=V_{i+1}, κ=1−2x_i. By Step 1 for i+1 we may take η=4x_{i+1}²≤4x_i². Moreover ω≤e_{i+1}+6x_i²≤1 (Step 2), log(1/κ)≤4x_i, ηκ/(1−κ²)≤η/(2(1−κ))≤x_i and 2/(1−V²)≤9/4. So σ≤τ_i+ξ_i with ξ_i=6x_i²s_{i+1}+4x_i. Since |Φ(z_0)|≤|Re Φ(z_0)|+4x_i² (Step 1),
   V_i ≤ V_{i+1}cosh(τ_i+ξ_i)+[(9/4)ωV_{i+1}+2x_i]sinh(τ_i+ξ_i)+4x_i².
We have cosh(τ+ξ)≤e^ξcosh τ and sinh(τ+ξ)≤e^ξcosh τ·(tanh τ+ξ). Divide by V_{i+1}e^{ξ_i}cosh τ_i and take logarithms (log(1+y)≤y):
   s_{i+1}−s_i ≤ log cosh τ_i+ξ_i+(9/4)ω(tanh τ_i+ξ_i)+[2x_i(1+ξ_i)+4x_i²]/V_{i+1}.
As ω(tanh τ_i+ξ_i)≤e_{i+1}tanh τ_i+6x_i²+ξ_i, this is (3.5) with
   t_i=ξ_i+(9/4)(6x_i²+ξ_i)+[2x_i(1+ξ_i)+4x_i²]e^{s_{i+1}} ≤ 22x_ie^{2s_{i+1}}.
(With s=s_{i+1}, x_i≤1/4: ξ_i≤x_i(1.5s+4) and ξ_i≤0.375s+1, so t_i≤x_ie^s(4.875s+13+3.375+5+0.75s)≤22x_ie^s(1+s), and 1+s≤e^s.)
By (3.2) and the definition of x_i, t_i≤22exp((2C_Φ−(i+1)/4)/R_{i+1})≤22e^{−(i+1)/8} as soon as i+1≥16C_Φ. This is ≤(i+1)^{−2} for i≥i_0. ∎

### 3.7 Step 5: the contradiction
Let h(τ)=τ−log cosh τ=log 2−log(1+e^{−2τ}), τ≥0. h(0)=0, h'=1−tanh τ is positive and decreasing, h(1)=0.566…. So h is increasing and concave, and
   h(τ)≥½min(1,τ);   moreover log cosh τ≤τ²/2 and tanh τ≤min(1,τ).          (3.6)
(a) Let e_{i+1}≤1/9 for i≥i_0 (possible, as e_i≤Q/i). Since s_{i+1}−τ_i=(1−e_{i+1})s_{i+1}, (3.5) and (3.6) give
   (1−e_{i+1})s_{i+1} ≤ s_i−¼min(1,τ_i)+t_i.          (3.7)
Multiply by R_i≤1. The numbers Y_i=R_is_i≥0 satisfy Y_{i+1}≤Y_i−¼R_i min(1,τ_i)+t_i. Hence
   Σ_{i≥i_0}R_i min(1,τ_i) ≤ 4(Y_{i_0}+Σt_i) < ∞.          (3.8)
(b) CLAIM: s_i≥i/K for i≥i_0, where K=(17/4)Q²+1. By (3.1) let s_i≥1 for i≥i_0. By (3.7), s_{i+1}≤2(s_i+t_i)≤4s_i. By (3.5), (3.6) and e_{i+1}≤Q/(i+1),
   s_{i+1}−s_i ≤ (i+1)^{−2}[½Q²s_{i+1}²+(9/4)Q²s_{i+1}+1].
Divide by s_is_{i+1}: 1/s_i−1/s_{i+1}≤K(i+1)^{−2}. Sum over all indices ≥i. As 1/s_n→0, 1/s_i≤KΣ_{n≥i}(n+1)^{−2}≤K/i.
(c) So τ_i≥(i+1)e_{i+1}/K. As (i+1)e_{i+1}≤Q, min(1,τ_i)≥(i+1)e_{i+1}/(K+Q). Since R_ie_{i+1}=R_i−R_{i+1}, (3.8) gives Σ_{i≥i_0}(i+1)(R_i−R_{i+1})<∞. But for n>i_0
   Σ_{i=i_0}^{n−1}(i+1)(R_i−R_{i+1}) ≥ Σ_{k=i_0}^{n−1}Σ_{i=k}^{n−1}(R_i−R_{i+1}) = Σ_{k=i_0}^{n−1}(R_k−R_n).
Let n→∞ (R_n→0): Σ_{k≥i_0}R_k<∞. This contradicts ΣR_i=∞. So E is in U, and Theorem A is proved. ∎

## 4. Reading the proof as a hostile referee

1. Order of the choices. (e_m) → n_i, ν_i (formulas in 3.1) and x_i → the set E → Φ → C_Φ → i_0. The numbers n_i, ν_i, x_i do not depend on L_0, (j_i), (ε_j) or Φ. Only i_0 depends on Φ, and only the levels i≥i_0 are used. This is allowed, because the contradiction comes from the tail i→∞.
2. Why fixed errors are enough although V_i may be very small: Jensen's inequality (3.2) gives V_i≥exp(−C_Φ/R_i), and the errors are ≤exp(−c(i+1)/R_{i+1}).
3. Small gaps (steps j_i<j<j_{i+1}). They enter in Step 1 (each has length ≤g_iλ_i), in Step 2 (α) (total length in I ≤g_iλ_i) and in c_E>0 in (3.2). Their position does not matter, because δ_i=x_i⁴λ_i is much larger than g_iλ_i. In Theorem 2 the first small gaps after step 2^i have length about 2^{−2^i}λ_i, as large as the cells of step 2^{i+1}; this is harmless for the same reason.
4. End points of gaps. |Φ| is estimated only on A_i, at distance r_i≫δ_i from the gaps of the steps ≤j_i, which therefore have harmonic measure ≤3x_i² there. In the next level the pieces of length r_{i+1} at the end points are added to the gaps (set B), where only |Φ|≤1 is used; the cost is 2x_{i+1}² in ω. So no estimate near an end point is needed.
5. Different gaps and arcs. V_i is a maximum over all arcs of step j_i, and z_0∈A_i is arbitrary; no periodicity and no symmetry between the arcs is assumed for Φ.
6. Uniformity in i. The constants in Steps 1–3 are numerical. The Main Lemma holds for all s>0, so there is no restriction on e_{i+1}s_{i+1}.
7. Recursion. (3.5) is not an induction: s_i and s_{i+1} are numbers defined by Φ, and (3.5) compares them. Information goes from the fine level to the coarse level. No monotonicity of V_i is used.
8. Real part and modulus. The Lemma bounds |Re Φ(z_0)|; the difference to |Φ(z_0)| is ≤|Im Φ(z_0)|≤4x_i² by Step 1 at level i. Step 1 is also used at level i+1 (the number η).
9. Singularities. m oscillates infinitely often near the end points of B, and for κ=1 the function k has poles on A. With κ<1, k is bounded, and the price is log(1/κ)≤4x_i.
10. Hypotheses. ΣR_i=∞ and R_i→0 are used in (c) (R_i→0 also for |E|=0), sup i·e_i<∞ in (a), (b) and (c), e_i≤1/2 in Step 2 and (b). ∫_ℓIm Φ=0 is used in Step 1 (and for (F1)); without it the statement cannot be proved in this way, since s_i=c/R_i satisfies the inequality that remains. Φ(0)=0 and the condition for the outer gap T∖E_0 are not needed in Steps 1–5.
11. β=1. s_i≥i/K and s_i≤C_Φ/R_i=2C_Φi are compatible, so (a), i.e. the gain h(τ)≥½min(1,τ) for τ of order 1, is really needed. For β<1 these two bounds already contradict each other (R_i≥c·i^{−β}).

## 5. Remarks

(R1) Slower growth. If R_i·log i is bounded, (A2) can be weakened to g_i≤exp(−M_i/R_{i+1}) with any M_i→∞ (take M_i nondecreasing and x_i=exp(−M_i/(8R_{i+1})); then t_i≤22exp((2C_Φ−M_i/8)/R_{i+1})). For e_i=min(1/2,β/i), 0<β≤1, it is enough that (j_{i+1}−j_i)/i^β→∞ and that i^{−β}·log(1/Σ_{j_i<j<j_{i+1}}ε_j)→∞. Example: ε_j=β/i for j=i³ (i≥2) and ε_j=2^{−j} for all other j gives a set in U.
(R2) The Lemma is sharp up to the term with sinh: F=V(m+1/m)/2 is real on A, |F|≤V on A, |F|≤(1+V²)/2<1 on B, and F(z_0)=V cosh(sω).
(R3) Steps 1–4 use only e_i≤1/2, R_i→0 and (A2). So for every such sequence (e_m), E is in U as soon as no sequence s_i→∞ satisfies (3.5) for all large i.
(R4) (heuristic) sup i·e_i<∞ is natural: if e_m=1/2 for m=2^p and e_m is extremely small for all other m, then ΣR_i=∞, but only the indices 2^p count, and the sum of R over these indices converges.

## 6. Missing
Nothing. (F1) is proved in 3.2; (F2) and (F3) are not used.

## 7. Log
19:14 start. 19:23 plan: almost real values above the arcs, cosh instead of exp, recursion for s_i. 19:23–19:32 numerical checks: (1) exact formula for the extremal function: value/bound ≤0.9999 (a first FFT version gave 1.29; the cause was the discretisation at s up to 8, its values still changed by 15% between grids); (2) linear program for one period with gap e: optimal value/V between cosh(es) and the bound of the Lemma, e.g. e=0.05, s=20: 1.613 (cosh 1.543, bound 1.661, Jensen 2.718); (3) the inequalities (3.3), (3.6), t_i≤22x_ie^{2s}: no violation. 19:33–19:36 text, line-by-line check.

----- end of part 2 of 2; this is my final result -----
