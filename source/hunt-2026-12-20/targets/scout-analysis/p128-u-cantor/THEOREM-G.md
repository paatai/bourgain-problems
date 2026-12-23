# P128, class U: the converse of Theorem F for sparse sequences (Theorem G)

22 December 2026, begun 19:05 UTC. Status: **claim, not checked by anybody else.** Notation of `THEOREM-F.md` (Sections 0 and 1) and of the paper `papers/p128-null-sets-uniqueness-harmonic-functions.tex`.

## 0. Statement

**Theorem G.** Let e_1, e_2, … ∈ (0,½] with sup_i i·e_i < ∞, let R_i = Π_{m≤i}(1−e_m) → 0 and Σ_iR_i = ∞. Then there are integers n_i ≥ 2 and numbers ν_i > 0, which depend only on the sequence (e_m), with the following property.
Let 0 = j_0 < j_1 < j_2 < … with j_i−j_{i−1} ≥ n_i, let ε_{j_i} = e_i, and 0 < ε_j ≤ ν_i2^{j−j_i} for j_{i−1} < j < j_i. Then the symmetric Cantor set E has length 0 and **E ∈ U**.

**Corollary (with Theorem F).** Let e_i ∈ (0,½], sup i·e_i < ∞, R_i → 0, and let ε_{j_i} = e_i. If the integers j_i grow fast enough and the other ε_j are small enough (in the sense of Theorems F and G), then
 E ∈ U if and only if Σ_iR_i = ∞.
For example, let e_i = min(½,β/i). Then E ∈ U for 0 < β ≤ 1, and E ∉ U for β > 1. For these sparse sequences the critical case β = 1 is decided: E ∈ U.

This does not decide the regular sequence ε_j = 1/(j+1), see Section 6. C, C_0, c, … are absolute positive constants, C may change from line to line.

## 1. The exact cell problem

For 0 < e ≤ ¾ let R_e = {x ∈ ℝ: dist(x,ℤ) ≥ e/2}. For 0 < m < 1 let 𝓟(e,m) be the set of all analytic functions p in ℍ with period 1 and |p| ≤ 1, whose boundary values satisfy Im p = 0 and |p| ≤ m a.e. on R_e. Such a function has a limit p(i∞), and p(i∞) = ∫_0^1p(x+iy)dx for all y > 0.

**Lemma 1.** There is c_1 ∈ (0,½] such that with G(x) = min{4x², x−c_1min(x,1)}, for all e ∈ (0,¾], all m with log(1/m) ≥ 1 and all p ∈ 𝓟(e,m),
 |Re p(i∞)| ≤ m·exp(G(x)), x = e·log(1/m).

*Remark.* Harmonic measure alone gives the exponent x. The point is the loss c_1min(x,1). It comes from the condition that p is real on R_e.

*Proof.* Let s be the function in the proof of Lemma 1 of THEOREM-F.md. As a function of e^{2πiw} it maps the unit disc conformally onto the upper half of the unit disc; R_e goes to the diameter (−1,1), and i∞ to iσ, σ = tan(πe/4). So p = P∘s with P analytic in the half disc and |P| ≤ 1. Im P is bounded and has boundary values 0
a.e. on the diameter. So P extends by reflection to an analytic function in the whole disc with |P| ≤ 1, real and with |P| ≤ m on (−1,1). The map s ↦ ζ = log((1+s)/(1−s)) maps the disc onto the strip S = {|Im ζ| < π/2}, the diameter to ℝ, and iσ to iy with y = 2arctan σ = πe/2 ≤ 3π/8.
Let F(ζ) = P(s). Let A = log(1/m) ≥ 1 and T = 2A/π, so x = eA = Ty. By the two-constants theorem in the strips 0 < ±Im ζ < π/2,
 |F(ζ)| ≤ m·e^{T|Im ζ|} in S.   (1.1)
(1) *The case x ≤ ½.* Let F(ζ) = Σa_kζ^k near 0; a_k is real, |a_0| ≤ m. As 1/T ≤ π/2, Cauchy's estimate on circles |ζ| = r with r → 1/T and (1.1) give |a_k| ≤ emT^k. Hence
 |Re F(iy)| = |Σ_{k even}(−1)^{k/2}a_ky^k| ≤ m + emx²/(1−x²) ≤ m(1+4x²) ≤ m·e^{4x²}.
(2) *The case x ≥ 1/8.* Let H(ζ) = F(ζ)e^{iTζ}/m for 0 ≤ Im ζ < π/2. By (1.1) |H| ≤ 1. Let |H(iy)| = 1−δ and choose α with e^{−iα}H(iy) = 1−δ. The function v = 1−Re(e^{−iα}H) ≥ 0 is harmonic in the half disc {|ζ| < 4y/3, Im ζ > 0} (note 4y/3 ≤ π/2), continuous up to the open segment (−4y/3,4y/3), and v(iy) = δ. The harmonic measure of this half disc at iy has a density ≥ c/y on [−y,y]. So
 (1/y)∫_{−y}^{y}v(ξ)dξ ≤ δ/c. For real ξ the number F(ξ) is real, so e^{−iα}H(ξ) is on the line ℝe^{i(Tξ−α)}, whose distance from 1 is |sin(Tξ−α)|. As |H| ≤ 1, sin²(Tξ−α) ≤ |1−e^{−iα}H(ξ)|² ≤ 2v(ξ). Therefore
 2δ/c ≥ (1/y)∫_{−y}^{y}sin²(Tξ−α)dξ = 1 − cos(2α)·sin(2x)/(2x) ≥ 1−4sin(1/4) > 0,
because |sin(2x)/(2x)| ≤ 4sin(1/4) for x ≥ 1/8. So δ ≥ c_0 with an absolute c_0 > 0, and |F(iy)| = m|H(iy)|e^{x} ≤ m·e^{x−c_0}.
Let c_1 = min(c_0,½). For x ≤ 1/8 we have G(x) = 4x², because 4x² ≤ x/2; for x > ½ we have G(x) = x−c_1min(x,1), because 4x² > x. So (1) and (2) give the lemma in all cases. ∎

G is continuous, and 0 ≤ G(x) ≤ x.

## 2. The cell problem with errors

**Lemma 2.** Let 0 < e ≤ ½, 0 < m_* ≤ e^{−1} and κ > 0. There is ζ ∈ (0,1/16] with the following property. Let p be analytic in ℍ, |p| ≤ 1, m ∈ [m_*,e^{−1}], 0 < h ≤ ζ, and suppose that
(1) |p(w+1)−p(w)| ≤ ζ for Im w ≥ ζ;
(2) |p(x+ih)| ≤ m and |Im p(x+ih)| ≤ ζ for all real x with e/2+ζ ≤ |x| ≤ ½;
(3) |∫_{−1/2}^{1/2}Im p(x+i)dx| ≤ ζ.
Then |∫_{−1/2}^{1/2}p(x+i)dx| ≤ m·exp(G(e·log(1/m))) + κ.

*Proof.* Otherwise there are p_n, m_n, h_n for ζ = 1/n, for which the conclusion fails. Let p̂_n(w) = p_n(w+ih_n) and b_n(x) = p_n(x+ih_n), so p̂_n is the Poisson integral of b_n. For a subsequence m_n → m, b_n → b weak-* in L^∞(ℝ), and p̂_n → p locally uniformly in ℍ, where p is the Poisson integral of b, analytic, |p| ≤ 1. By (1) p has period 1.
By (2) |b| ≤ m and Im b = 0 a.e. on {e/2 < |x| < ½}, and by periodicity a.e. on R_e. So p ∈ 𝓟(e,m). We have ∫_{−1/2}^{1/2}p_n(x+i)dx = ∫_{−1/2}^{1/2}p̂_n(x+i(1−h_n))dx → ∫_{−1/2}^{1/2}p(x+i)dx = p(i∞), and by (3) this number is real. So by Lemma 1 its modulus is at most m·exp(G(e·log(1/m))).
As G is continuous, this contradicts the choice of p_n. ∎

## 3. Scales

Let E be as in Theorem G, with n_i and ν_i to be chosen.
- *Cells of level i*: the arcs of generation j_i−1. Their length is Λ_i = L_{j_i−1}. In the middle of each cell lies a gap of generation j_i, of length e_iΛ_i.
- *Small gaps of level i*: the gaps of the generations j with j_{i−1} < j < j_i. Let Δ_i be the largest length of such a gap.
- A_i: the complement in T of the union of all gaps of generation ≤ j_{i−1} and of all gaps of generation j_i. So the small gaps of level i are in A_i, up to end points A_i is a union of cells of level i+1 and of small gaps of the levels i and i+1, and every arc of generation j_{i−1} is a union of cells of level i and of small gaps of level i.

We require ν_i ≤ 2^{−i−1}. Then the sum of ε_j over all j ∉ {j_1,j_2,…} is at most ½, the product of the corresponding 1−ε_j is at least ½, and ½R_i ≤ P_{j_i} ≤ R_i. So |E| = 0. Moreover L_{j−1} ≤ 2·2^{j_i−j}Λ_i for j_{i−1} < j < j_i, hence
 Δ_i ≤ 2ν_iΛ_i, and Λ_i ≤ 2^{−n_i}Λ_{i−1} (i ≥ 2).   (3.1)

*Choice of the parameters.* Let m_i^* = exp(−i/R_i). Choose ζ_i ∈ (0,1/16] so small that Lemma 2 holds for e = e_i, m_* = m_i^*, κ = 2^{−i−1}m_i^*, and that ζ_i is smaller than a small absolute constant times 2^{−i}m_{i+1}^*. Then choose N_i ∈ ℕ so large that (1+log N_i)/N_i is smaller than a small absolute constant times ζ_i. Let
 ρ_i = ζ_iΛ_i, y_i = ζ_i³Λ_i.
Finally choose ν_i and then n_i so that the ratios (Λ_{i+1}+Δ_i+Δ_{i+1})/y_i and N_iΛ_i/y_{i−1}, Δ_{i−1}/y_{i−1}, Δ_i/(ζ_iΛ_i) are smaller than a small absolute constant times min(ζ_i, 2^{−i}m_i^*). By (3.1) this is possible, and ζ_i, N_i, ν_i, n_i depend only on i and on the sequence (e_m).
(Λ_i/y_{i−1} ≤ 2^{−n_i}ζ_{i−1}^{−3}, Δ_i/y_i ≤ 2ν_iζ_i^{−3}. The number ν_i has to satisfy conditions of the levels i and i+1, and n_i conditions of the levels i−1 and i.)

Let 𝒢_i = {x ∈ T: dist(x,T∖A_i) ≥ ρ_i} ("good points of level i").

## 4. From one level to the previous one

Suppose that E ∉ U. By lem:reform of the paper there is Φ ≠ 0 in the disc algebra with Φ(0) = 0, ∫_ℓ Im Φ dθ = 0 for each gap ℓ of E, and Re Φ = 0 on E; here Φ = Φ_u with u = 0 on E and Im Φ = −D_τu, and D_τu = 0 on E because E is perfect. So Φ = 0 on E. We may assume |Φ| ≤ 1. Let F(w) = Φ(e^{iw}) for Im w ≥ 0. Then
|F′(w)| ≤ 1/Im w. If S is a cell of any level or a gap of E, then ∫_S Im Φ dθ = 0, because S is the union of gaps and of a null set. Let P_y(t) = (2π)^{−1}sinh y/(cosh y−cos t). For 0 < y ≤ 1 we have P_y ≤ C/y, its variation on T is at most C/y, and ∫_{r≤|t|≤π}P_y(t)dt ≤ Cy/r. Let
 m_i = sup{|F(x+iy_i)|: x ∈ 𝒢_i}, D_i = log(1/m_i), x_i = e_iD_i.

**Lemma 3.** (a) D_i → ∞. (b) There is C_Φ with R_iD_i ≤ C_Φ for all large i. (c) For all large i we have D_i ≤ D_{i−1} + G(x_i) + 2^{−i}.

*Proof of (a).* Every point of A_i has distance at most Λ_i+Δ_i from E, and Λ_i, Δ_i, y_i → 0. Now (a) follows from Φ = 0 on E and the uniform continuity of Φ.

*Proof of (b).* |A_i| ≥ |E_{j_i}| = L_0P_{j_i}. There are at most 2^{j_i} gaps of generation ≤ j_i. So |𝒢_i| ≥ L_0P_{j_i}−2^{j_i}·2ρ_i, and 2^{j_i+1}ρ_i = 4ζ_iL_0P_{j_i−1} ≤ 8ζ_iL_0P_{j_i} ≤ ½L_0P_{j_i}. Hence |𝒢_i| ≥ ¼L_0R_i. Fix z_1 ∈ D with Φ(z_1) ≠ 0. We apply Jensen's inequality (subharmonicity of log|Φ|) on the circle |z| = e^{−y_i} at the point z_1.
As log|Φ| ≤ 0 everywhere, and log|Φ| ≤ −D_i at the points e^{−y_i}e^{ix}, x ∈ 𝒢_i, we get log|Φ(z_1)| ≤ −c(z_1)|𝒢_i|D_i for large i, with c(z_1) > 0. This is (b). (In particular m_i > 0.)

*Proof of (c).* Let i be so large that i ≥ C_Φ and D_i ≥ 1. By (b), m_i^* = exp(−i/R_i) ≤ m_i ≤ e^{−1}. Write N = N_i.

*Windows.* Let J be the union of N consecutive cells C_1,…,C_N of level i in an arc I^1 of generation j_{i−1}, of the small gaps between them and of the small gap that follows C_N. We call J a window if its distance from T∖I^1 is at least ρ_i. Then NΛ_i ≤ |J| ≤ N(Λ_i+Δ_i) ≤ 2NΛ_i. Let θ_n be the center of C_n and
 p(w) = (1/N)Σ_{n=1}^N F(θ_n+Λ_iw), M_J = ∫_{−1/2}^{1/2}p(x+i)dx = (NΛ_i)^{−1}Σ_n∫_{C_n}F(t+iΛ_i)dt.
We claim that p satisfies (1), (2), (3) of Lemma 2 with ζ = ζ_i, m = m_i, e = e_i, h = y_i/Λ_i = ζ_i³. Then, by Lemma 2 and the choice of ζ_i,
 |M_J| ≤ m_i·exp(G(x_i)) + 2^{−i−1}m_i^* for each window J.   (4.1)

(1): θ_{n+1} = θ_n+Λ_i+g_n with 0 ≤ g_n ≤ Δ_i. So in N(p(w+1)−p(w)) = Σ_n(F(θ_n+Λ_i+Λ_iw)−F(θ_n+Λ_iw)) the sum telescopes up to N−1 differences of the form F(θ_{n+1}−g_n+Λ_iw)−F(θ_{n+1}+Λ_iw), each of modulus at most Δ_i/(Λ_iIm w). Hence |p(w+1)−p(w)| ≤ Δ_i/(Λ_iζ_i)+2/N ≤ ζ_i for Im w ≥ ζ_i.

(2): Let e_i/2+ζ_i ≤ |x| ≤ ½ and t = θ_n+Λ_ix ∈ C_n. The distance of t from the gap of generation j_i in C_n is at least ζ_iΛ_i = ρ_i; from the other gaps of generation j_i it is at least Λ_i(1−e_i)/2 ≥ Λ_i/4 ≥ ρ_i, and from the gaps of generation ≤ j_{i−1} it is at least ρ_i, because J is a window. So t ∈ 𝒢_i. Therefore |p(x+ih)| ≤ m_i.
Now let t ∈ 𝒢_i be arbitrary, and let I′ be the component of A_i that contains t. It contains [t−ρ_i,t+ρ_i], and up to end points it is a union of sets S that are cells of level i+1 or small gaps of the levels i, i+1. As ∫_S Im Φ = 0,
 |∫_{I′}P_{y_i}(t−θ)Im Φ(θ)dθ| ≤ Σ_S|S|·osc_S P_{y_i}(t−·) ≤ max_S|S|·C/y_i ≤ C(Λ_{i+1}+Δ_i+Δ_{i+1})/y_i,
and the integral over T∖I′ is at most Cy_i/ρ_i = Cζ_i². So |Im F(t+iy_i)| ≤ ζ_i, and |Im p(x+ih)| ≤ ζ_i.

(3): We have ∫_{−1/2}^{1/2}Im p(x+i)dx = ∫_T K(θ)Im Φ(θ)dθ with K = (NΛ_i)^{−1}1_{∪C_n}*P_{Λ_i} = K_1−K_2, K_1 = (NΛ_i)^{−1}1_J*P_{Λ_i}, ‖K_2‖_1 ≤ Δ_i/Λ_i. The variation of K_1 is at most 2/(NΛ_i). The arc I^1 is a union of cells of level i and of small gaps of level i; these sets have length ≤ Λ_i, and the integral of Im Φ over each of them is 0. So
|∫_{I^1}K_1Im Φ| ≤ Λ_i·2/(NΛ_i) = 2/N. Finally ∫_{T∖I^1}K_1 ≤ (NΛ_i)^{−1}∫_J min(1,CΛ_i/dist(s,T∖I^1))ds ≤ C(1+log N)/N. Together: |∫_{−1/2}^{1/2}Im p(x+i)dx| ≤ C(1+log N)/N+Δ_i/Λ_i ≤ ζ_i. This proves (4.1).

*From y_{i−1} down to Λ_i.* Let x_0 ∈ 𝒢_{i−1}, Y = y_{i−1}−Λ_i ≥ y_{i−1}/2. Then F(x_0+iy_{i−1}) = ∫_T P_Y(x_0−t)F(t+iΛ_i)dt. The interval [x_0−ρ_{i−1},x_0+ρ_{i−1}] does not meet a gap of generation ≤ j_{i−2} or = j_{i−1}. It meets at most one small gap t_0 of level i−1, since two different ones are separated by a cell of level i−1, and Λ_{i−1} > 2ρ_{i−1}.
So I_0∖t_0, where I_0 = [x_0−½ρ_{i−1},x_0+½ρ_{i−1}], is the union of at most two intervals, and each of them is contained in an arc of generation j_{i−1}. We fill each of these intervals from left to right with consecutive windows, as long as their distance from the end points of the interval is at least ρ_i. The part of I_0 that is not covered has length at most Δ_{i−1}+12NΛ_i
(in each interval at most 2ρ_i+Λ_i+Δ_i+2NΛ_i ≤ 6NΛ_i). So the P_Y-mass of the complement of all these windows is at most Cy_{i−1}/ρ_{i−1}+C(Δ_{i−1}+NΛ_i)/y_{i−1}. On each window J we replace P_Y(x_0−t) by its value at one point; the sum of all errors is at most 2NΛ_i·C/Y. And |∫_JF(t+iΛ_i)dt−|J|M_J| ≤ 2NΔ_i ≤ 2|J|Δ_i/Λ_i. Hence
 |F(x_0+iy_{i−1})| ≤ max_J|M_J| + C( ζ_{i−1}² + (Δ_{i−1}+NΛ_i)/y_{i−1} + Δ_i/Λ_i ) ≤ max_J|M_J| + 2^{−i−1}m_i^*.
With (4.1) we get m_{i−1} ≤ m_ie^{G(x_i)}+2^{−i}m_i^* ≤ (1+2^{−i})m_ie^{G(x_i)}, and this is (c). ∎

## 5. The recursion: end of the proof of Theorem G

Let i·e_i ≤ C_1 for all i, C_1 ≥ 1, and let i_0 be such that D_i ≥ 1 for i ≥ i_0 and (b), (c) hold for i > i_0. We use G(x) ≤ 4x² and G(x) ≤ x−c_1min(x,1).

*Step 1: there is c_2 > 0 with D_i ≥ c_2i for all large i.* From G(x_i) ≤ x_i = e_iD_i we get (1−e_i)D_i ≤ D_{i−1}+2^{−i}, so D_i ≤ 2D_{i−1}+1 ≤ 3D_{i−1}. Let c_2 = 1/(288C_1²) and suppose that D_n < c_2n for some n ≥ i_0+2. By (a) there is a first index k > n with D_k > 2D_n. For n < i ≤ k we have D_i ≤ 3D_{i−1} ≤ 6D_n and x_i ≤ 6C_1D_n/i. Hence
 D_k ≤ D_n + Σ_{i>n}(4x_i²+2^{−i}) ≤ D_n + 144C_1²D_n²/n + 2^{−n} ≤ D_n+½D_n+¼D_n < 2D_n, a contradiction.

*Step 2.* From G(x) ≤ x−c_1min(x,1) and (c) we get (1−e_i)D_i ≤ D_{i−1}−c_1min(x_i,1)+2^{−i}. We multiply by R_{i−1} ≤ 1. With K_i = R_iD_i this is
 K_i ≤ K_{i−1} − c_1R_{i−1}min(x_i,1) + 2^{−i}.
As K_i ≥ 0, we get Σ_iR_{i−1}min(x_i,1) < ∞. By Step 1, x_i ≥ c_2i·e_i for large i, and i·e_i ≤ C_1. So min(x_i,1) ≥ c_3i·e_i with c_3 = min(c_2,1/C_1), and
 Σ_i i(R_{i−1}−R_i) = Σ_i iR_{i−1}e_i < ∞.
By Step 1 and (b), nR_n ≤ R_nD_n/c_2 ≤ C_Φ/c_2 for large n. Since Σ_{i=1}^n i(R_{i−1}−R_i) = Σ_{i=0}^{n−1}R_i − nR_n, it follows that ΣR_i < ∞. This contradicts the hypothesis. So E ∈ U. ∎

*Proof of the Corollary.* If ΣR_i < ∞, use Theorem F, otherwise Theorem G. For e_i = min(½,β/i) the numbers i^βR_i converge to a positive limit, so ΣR_i = ∞ if and only if β ≤ 1. ∎

## 6. What this does and does not settle

- For sparse sequences (large steps e_i = O(1/i) far apart, all other steps tiny) the class U is described by the divergence of ΣR_i, the sum over the large steps. ΣP_k = ∞ holds for all these sets, if the j_i grow fast, and it does not decide anything. New examples in U: e_i = β/i with ½ ≤ β ≤ 1. (Theorem D gives β < ½. Theorem E does not apply to them, since a non-increasing majorant (a_j) of (ε_j) with Σa_j² < ∞ does not exist if Σ(j_i−j_{i−1})e_i² = ∞.)
- It does not decide the regular sequences ε_j = 1/(j+1) or ε_j = 1/j+γ/(j log j), 0 ≤ γ ≤ 1. In the proof the harmonic extension of Φ at a height between two consecutive scales is almost real above E_{j_i}; so in each step one loses the amount c_1min(x_i,1) compared to Jensen's inequality. If the scales are not separated, this is not true: the phase of Φ above E_k can rotate.
- It does not decide the example ε_{2^i} = β/i, ε_j = 2^{−j} otherwise (AUDIT.md, Section 6.4, "Irregular sequences"), for β ≥ ½, because the numbers n_i and ν_i are not explicit (Lemma 2 is proved by compactness).
- The condition i·e_i = O(1) is used in Section 5 only. Without it one gets a criterion in terms of the recursion D_i = D_{i−1}+G(e_iD_i), up to the constant c_1; I did not work this out.
- Checks: nobody except me has read this proof. No numerical test was made.
