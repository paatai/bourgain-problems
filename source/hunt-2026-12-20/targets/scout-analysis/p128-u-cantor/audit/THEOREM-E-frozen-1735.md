# P128, class U: the threshold for symmetric Cantor sets is ε_j ~ 1/j

Constructor: scout-analysis. 22 December 2026. **NOT AUDITED.** Status: PARTIAL-CLAIM. This file is independent of `CONSTRUCTOR.md` (Theorem D) in the same
folder; it repeats what it needs.

## 0. Statement

"The paper" is `papers/p128-null-sets-uniqueness-harmonic-functions.tex` (sha256 ca6efcbc…32da9). E is a symmetric Cantor set as in its Theorem
`thm:cantor`: start with a closed arc E_0 of length L_0 < 2π; in step j = 1, 2, … remove from each of the 2^{j−1} arcs the open middle arc of relative
length ε_j ∈ (0,1). P_k = Π_{j≤k}(1 − ε_j) → 0, so |E| = 0. "The structure of sets of classes U and S_3 remains rather unclear" (Aleksandrov, Bourgain,
Giesecke, Havin, Vymenets 1995, p. 533, as quoted in the paper).

**Theorem E.** *Let (a_j) be a non-increasing sequence of positive numbers with a_{j+1}/a_j → 1 and Σa_j² < ∞, and let ε_j ≤ a_j for all large j. Put
h_k = a_k + Σ_{j>k}a_j². If limsup_{k→∞} P_k/h_k = ∞, then E ∈ U.*

**Corollary.** *(1) If ε_j = O(1/j) and limsup_k kP_k = ∞, then E ∈ U.*
*(2) If limsup_j jε_j < 1, then E ∈ U. If liminf_j jε_j > 1, then E ∉ U. In particular, let ε_j = β/(j+1) (for j > β). Then E ∈ U for β < 1 and E ∉ U
for β > 1.*

*Proof of the Corollary.* (1) Take a_j = C/j; then h_k ≤ C'/k. (2) If jε_j ≤ β' < 1 for large j, then P_k ≥ ck^{−β'} and (1) applies. (Here P_k → 0 is
assumed as always; if P_k does not tend to 0, then |E| > 0 and E ∈ U by Lemma `lem:positive` of the paper.) If jε_j ≥ β' > 1 for large j, then
P_k ≤ Ck^{−β'}, so ΣP_k < ∞, E is a Beurling–Carleson set (paper, Section `ss:BC`) and E ∉ U by Carleson's theorem. ∎

For ε_j = 1/(j+1), the example named in the paper after Theorem `thm:cantor`, P_k/h_k is bounded, and Theorem E does not decide the question.

**Idea.** Let Φ ∈ J_E, Re Φ = 0 on E, |Φ| ≤ 1. Let Φ^{(j)} be the part of Φ that comes from the gaps of generation ≤ j. The aim is
|Φ^{(j)}| ≤ C exp(−M_j) on most of E_j with M_j = c_0/h_j. The far field of a gap ℓ of generation j is a contour integral of Φ^{(j)} over a circle of radius ~M_j|ℓ|
around ℓ. If no larger gap is near, then Φ^{(j)} is still of size exp(−M_j + O(1)) on this circle, and the field at a distance t is ≤ C(M_j|ℓ|/t)²exp(−M_j).
The sum over all j > i is ≤ Cc_0exp(−M_i) (formula (1.5)). That is what is needed, since at points b ∈ E the fields of all gaps have the sum 0. A small gap that is
too close to a larger gap is put into a group together with the larger one.

## 1. Conventions and parameters

**Conventions.** C, C_1, C_2, … are absolute constants ≥ 1, c, c_3, … absolute constants in (0,1). C_κ depends only on the parameter κ below. |x − y| is the
distance on T; |x| also denotes the length of sets. We use the variable w with z = e^{iw}; D is H = {Im w > 0} modulo 2π. For complex w and real θ,
|w − θ|² = |Re w − θ|² + (Im w)². κ_w(θ) = cot((w − θ)/2). For |Re u| ≤ π/2 we have |sin u|² = sin²(Re u) + sinh²(Im u) ≥ (4/π²)|u|². Hence

    |∂_wκ_w(θ)| = |∂_θκ_w(θ)| ≤ C|w − θ|^{−2}     (|Im w| ≤ 1).                                         (1.1)

Let Φ ∈ J_E, Re Φ = 0 on E, |Φ| ≤ 1, g = Im Φ. By Lemma `lem:reform`(b) of the paper we have to show Φ = 0. For a gap ℓ with centre θ_ℓ let
q_ℓ(w) = −(1/2π)∫_ℓ gκ_w dθ. It is analytic for w ∉ cl ℓ, real for real w, and q_ℓ(w̄) = conj q_ℓ(w). In the variable w the function iH[h] is
−(1/2π)∫hκ_w dθ. As Φ = iH[g] and |E| = 0, Φ = Σ_ℓ q_ℓ in H. As ∫_ℓ g = 0,

    |q_ℓ(y)| ≤ C|ℓ|²|y − θ_ℓ|^{−2}     (y ∈ T, |y − θ_ℓ| ≥ |ℓ|).                                          (1.2)

If b ∈ E is not an end point of a gap and Σ_ℓ|ℓ|²|b − θ_ℓ|^{−2} < ∞, then Σ_ℓ q_ℓ(b) = Re Φ(b) = 0 (Lemma `lem:balanced` of the paper with G_1 = union of the gaps
of generation > N, N → ∞).

**Generations.** E_j, L_j = ½(1 − ε_j)L_{j−1}, arcs and gaps of generation j ≥ 1 are as in the paper. The arc T∖E_0 is called the gap of generation 0. Put ε_0 = 1 and
L_{−1} = 4π. A gap of generation j has length ≤ ε_jL_{j−1}. We have L_{j−1} ≤ 2^{−(j−i)}L_{i−1} for 0 ≤ i ≤ j. Two gaps of the same generation j ≥ 1 lie in the middle of
different arcs of generation j−1. So their centres have distance ≥ L_{j−1}, and the gaps have distance ≥ 2L_j. A gap of generation j ≥ 1 has distance ≥ L_j from all gaps of smaller
generation.

**Parameters.** Let λ = 1/32. We choose absolute constants in the order κ (small), A (large), c_0 (small, c_0 ≤ A^{−4}), see Section 6; κ_3 ∈ (0, 1/200) depends only on κ. Then
we choose k large (depending on E, (a_j) and these constants), so that a_k is as small as we like, and such that for all j ≥ k:

    ε_i ≤ 2^{λ(j−i)}a_j   (0 ≤ i ≤ j),        a_j ≤ 2^λa_{j+1},                                              (1.3)
    L_i ≥ 0.45·2^{−λ(j−i)}L_{i−1}   (1 ≤ i ≤ j),        P_i ≤ 2^{2λ(j−i)}P_j   (0 ≤ i ≤ j).                      (1.4)

This is possible: let k_1 be so large that for i ≥ k_1 we have ε_i ≤ a_i ≤ 0.02 (so 1 − ε_i ≥ 2^{−λ}) and a_i ≤ 2^{λ/2}a_{i+1}. Then (1.3), (1.4) hold for i ≥ k_1, with the
better factor 2^{(λ/2)(j−i)} in the first and 2^{λ(j−i)} in the last inequality. For i < k_1 a constant that depends on E and k_1 comes in; it is absorbed by the remaining
part of the exponential factor if k is large. In particular L_j ≥ 0.49L_{j−1} and ε_j ≤ 0.02 for j > k.

Let J > k and 0 < s ≤ h_k (chosen below), and for k ≤ j ≤ J

    M_j = c_0/(h_j + s),    ρ_j = AM_ja_jL_{j−1},    r_{ij} = AM_ja_j2^{−(j−i)/4}L_{i−1}   (0 ≤ i < j, j > k).

*Properties.* (a) h_j ≥ a_j, so M_ja_j ≤ c_0 and ρ_j ≤ Ac_0L_{j−1}. (b) M_j is non-decreasing, and h_j ≤ 2^{2λ}h_{j+1} if a_k is small, so M_m ≤ 2^{(m−j)/16}M_j for k ≤ j ≤ m. (c) So for
k < j ≤ m and i < j

    ρ_m ≤ 2^{−(15/16)(m−j)}ρ_j,   r_{im} ≤ 2^{−(3/16)(m−j)}r_{ij},   r_{jm} ≤ 2^{−(3/16)(m−j)}ρ_j (m > j),   r_{ij} ≥ 2^{(3/4)(j−i)}ρ_j.

(d) Let Δ_j = M_j − M_{j−1} for k < j ≤ J. As h_{j−1} − h_j = a_{j−1} − a_j + a_j² ≥ a_j², we get Δ_j = (h_{j−1} − h_j)M_jM_{j−1}/c_0 ≥ a_j²M_j²/(2c_0). And
e^{−M_{j−1}} − e^{−M_j} = e^{−M_j}(e^{Δ_j} − 1) ≥ Δ_je^{−M_j}. Hence, for k ≤ i ≤ J,

    Σ_{i<j≤J} (M_ja_j)²e^{−M_j} ≤ 2c_0e^{−M_i}.                                                              (1.5)

(e) Let η_J = Σ_{j>J}ε_j² (> 0, → 0) and s = 2c_0/log(1/η_J). This is ≤ h_k if J is large, and s → 0 as J → ∞. Then M_J ≤ c_0/s = ½log(1/η_J), and since t² ≤ e^t for t ≥ 0

    M_J²η_J ≤ M_J²e^{−2M_J} ≤ e^{−M_J}.                                                                       (1.6)

(f) M_k ≥ c_0/(2h_k) is as large as we like if k is large.

From now on k, J, s are fixed. "Gap" means gap of generation ≤ J; the others are called *late gaps*.

## 2. Groups of gaps

**Definition.** A gap ℓ of generation j > k is *attached* to a gap ℓ' of generation i < j if dist(ℓ,ℓ') ≤ r_{ij}. We call ℓ *connected* with ℓ' if ℓ = ℓ' or there is a chain
ℓ = μ_0, μ_1, …, μ_p = ℓ' in which each μ_q is attached to μ_{q+1}. (So the generations decrease along the chain, and all μ_q with q < p have generation > k.)
For k ≤ j ≤ J let 𝒢^{(j)} be the set of all gaps that are connected with some gap of generation ≤ j, and G^{(j)} the union of the gaps in 𝒢^{(j)}. A gap of generation j > k that is not in
𝒢^{(j−1)} is called a *root*. For a root ℓ of generation j let Q(ℓ) be the set of all gaps in 𝒢^{(j)}∖𝒢^{(j−1)} that are connected with ℓ.

A root of generation j is not attached to any gap of generation i < j, so its distance from such a gap is > r_{ij}.

**Lemma 1.** *Let ℓ' be a gap of generation j and m > max(j,k).*
*(a) At most 6r_{jm}/L_{m−1} gaps of generation m are attached to ℓ'.*
*(b) If j > k, then all gaps connected with ℓ' lie in the 3ρ_j-neighbourhood of ℓ', and their total length (with ℓ') is ≤ 2a_jL_{j−1}.*
*(c) For k ≤ i ≤ J the set of the gaps that are not in 𝒢^{(i)} is the disjoint union of the sets Q(ℓ), ℓ a root of a generation j ∈ (i,J].*

*Proof.* (a) Consider the arcs of generation m−1 on one side of ℓ', numbered n = 1, 2, …, beginning at ℓ'. The gap of generation m in the n-th arc has distance ≥ (n−1)L_{m−1} + L_m ≥ (n − 0.51)L_{m−1}
from ℓ'. If it is attached, then n ≤ r_{jm}/L_{m−1} + 0.51, and r_{jm}/L_{m−1} ≥ 0.49 because n ≥ 1. So n ≤ 3r_{jm}/L_{m−1}.

(b) Let μ_0, …, μ_p = ℓ' be a chain, and let j_q be the generation of μ_q. Each point of μ_{q−1} has distance ≤ r_{j_qj_{q−1}} + |μ_{q−1}| from μ_q. Here r_{j_qj_{q−1}} ≤ ρ_{j_q}, and
|μ_{q−1}| ≤ a_{j_{q−1}}L_{j_{q−1}−1} = ρ_{j_{q−1}}/(AM_{j_{q−1}}) ≤ ρ_{j_q}/100. So each point of μ_0 has distance ≤ 1.01Σ_{n≥0}2^{−(15/16)n}ρ_j ≤ 3ρ_j from ℓ'.
Let X_j be the maximum over the gaps ℓ' of generation j of the total length of the gaps connected with ℓ', divided by a_jL_{j−1}. By (a), a_m ≤ a_j and (c) of Section 1

    X_j ≤ 1 + Σ_{m>j}(6r_{jm}/L_{m−1})·X_ma_mL_{m−1}/(a_jL_{j−1}) ≤ 1 + 6 max_{m>j}X_m · Σ_{m>j}2^{−(3/16)(m−j)}ρ_j/L_{j−1} ≤ 1 + 50Ac_0 max_{m>j}X_m.

As 50Ac_0 ≤ ½, downward induction (X_J ≤ 1) gives X_j ≤ 2.

(c) Let μ ∉ 𝒢^{(i)}. As 𝒢^{(J)} contains all gaps, there is exactly one j ∈ (i,J] with μ ∈ 𝒢^{(j)}∖𝒢^{(j−1)}. So μ is connected with a gap ℓ of generation ≤ j. Since μ ∉ 𝒢^{(j−1)}, ℓ has generation j and
is not in 𝒢^{(j−1)}, so it is a root and μ ∈ Q(ℓ). If μ ∈ Q(ℓ_1) ∩ Q(ℓ_2) with roots ℓ_1 ≠ ℓ_2 of generation j, then by (b) dist(ℓ_1,ℓ_2) ≤ 6ρ_j + |μ| < L_{j−1}/2, but dist(ℓ_1,ℓ_2) ≥ 2L_j ≥ 0.98L_{j−1}. ∎

**Lemma 2.** *Let ℓ be a root of generation j ∈ (k,J] and ℒ = 𝒢^{(j)}∖Q(ℓ). (This set contains 𝒢^{(i)} for all i < j.) Then*

    (a)  dist(ℓ,μ) ≥ 0.04L_{j−1} for μ ∈ ℒ;        (b)  Σ_{μ∈ℒ}|μ| dist(ℓ,μ)^{−2} ≤ C_1/(AM_jρ_j).

*Proof.* *Three types.* Each μ ∈ ℒ has (at least) one of the following types.
(T0) μ has generation i < j.
(T1) μ is connected with a gap μ' ≠ ℓ of generation j.
(T2) μ is connected with a gap μ' of generation m > j that is attached to a gap μ'' of generation i < j.
Indeed, if μ ∈ 𝒢^{(j−1)}, take a chain from μ to a gap of generation < j, and let μ'' be the first gap of generation < j in it. If μ'' = μ, this is (T0). Otherwise let μ' be the gap before μ''. It is
in 𝒢^{(j−1)}, so μ' ≠ ℓ. This is (T1) or (T2). If μ ∉ 𝒢^{(j−1)}, then μ is connected with a gap of generation j, and this is not ℓ, because μ ∉ Q(ℓ). This is (T1).

*Auxiliary.* a_j/L_{j−1} = A(M_ja_j)²/(M_jρ_j) ≤ Ac_0²/(M_jρ_j) ≤ 1/(AM_jρ_j), and a_j/ρ_j = M_ja_j/(M_jρ_j) ≤ 1/(AM_jρ_j).
For 1 ≤ i < j let I be the arc of generation i−1 that contains ℓ. The gap of generation i in the n-th arc of generation i−1 to the left (or right) of I has a distance from ℓ of at least
(n−1)L_{i−1} + L_i ≥ 0.45n2^{−λ(j−i)}L_{i−1}, by (1.4). The gap of generation i in I will be called the *central* gap of generation i; for i = 0 the only gap is called central.

*(T0).* The distance is ≥ L_j ≥ 0.49L_{j−1}. The central gap of generation i < j contributes to the sum in (b) at most ε_iL_{i−1}r_{ij}^{−2}. Since r_{ij} = (ρ_j/L_{j−1})2^{−(j−i)/4}L_{i−1}, L_{j−1}/L_{i−1} ≤ 2^{−(j−i)},
L_{j−1}/ρ_j = 1/(AM_ja_j) and ε_i ≤ 2^{λ(j−i)}a_j, this is

    (ε_iL_{j−1}/ρ_j²)·(L_{j−1}/L_{i−1})·2^{(j−i)/2} ≤ (AM_jρ_j)^{−1}2^{−(1/2−λ)(j−i)}.

The sum over i < j is ≤ 3/(AM_jρ_j). The other gaps of generation i ≥ 1 contribute at most 2Σ_nε_iL_{i−1}(0.45n2^{−λ(j−i)}L_{i−1})^{−2} ≤ 17·2^{2λ(j−i)}ε_i/L_{i−1} ≤ 17·2^{−(1−3λ)(j−i)}a_j/L_{j−1}; the sum over i < j is ≤ 20a_j/L_{j−1}.

*(T1).* The n-th gap μ' of generation j to the left (right) of ℓ has distance ≥ (n−1)L_{j−1} + 2L_j ≥ 0.98nL_{j−1} from ℓ. By Lemma 1(b) the gaps connected with it have distance ≥ 0.9nL_{j−1} from ℓ and
total length ≤ 2a_jL_{j−1}. They contribute at most 2Σ_n2a_jL_{j−1}(0.9nL_{j−1})^{−2} ≤ 9a_j/L_{j−1}.

*(T2).* Let D = dist(ℓ,μ''). Then D > r_{ij} and D ≥ L_j. Each point of μ has distance ≤ r_{im} + |μ'| + 3ρ_m from μ'', and r_{im} ≤ 2^{−3/16}r_{ij} ≤ 0.88D, |μ'| + 3ρ_m ≤ 4ρ_j ≤ 4Ac_0L_{j−1} ≤ 0.01D. So

    dist(ℓ,μ) ≥ 0.1D ≥ 0.04L_{j−1}.

For fixed μ'' the total length of all such μ is, by Lemma 1, at most Σ_{m>j}(6r_{im}/L_{m−1})2a_mL_{m−1} ≤ 12a_jr_{ij}Σ_{n≥1}2^{−(3/16)n} ≤ 90a_jr_{ij}. So they contribute at most 9000a_jr_{ij}D^{−2}. If μ'' is
the central gap of generation i, this is ≤ 9000a_j/r_{ij} ≤ 9000·2^{−(3/4)(j−i)}a_j/ρ_j, and the sum over i < j is ≤ Ca_j/ρ_j. The other μ'' of generation i give at most (with r_{ij} ≤ Ac_02^{−(j−i)/4}L_{i−1})

    2Σ_n9000a_jAc_02^{−(j−i)/4}L_{i−1}(0.45n2^{−λ(j−i)}L_{i−1})^{−2} ≤ CAc_02^{−(1/4−2λ)(j−i)}a_j/L_{i−1},

and the sum over i < j is ≤ CAc_0a_j/L_{j−1}. By the auxiliary estimates all contributions are ≤ C/(AM_jρ_j). ∎

## 3. Good points

For k ≤ i ≤ J and x ∈ T∖cl G^{(i)} let

    d = dist(x,G^{(i)}),   V = ∫_{G^{(i)}}|θ − x|^{−2}dθ,   r = min( d/4, 1/(M_iV) ).

All gaps of generation ≤ i are in 𝒢^{(i)}, so x ∈ E_i and d ≤ L_i. As V ≤ 2/d, and M_i ≥ 2, we have r ≥ d/(2M_i).

**Lemma 3.** *There is a closed set Z ⊂ [x − r/2, x + r/2] with |Z| ≥ r/2 such that for each x' ∈ Z there is a point b ∈ E, not an end point of a gap, with |b − x'| ≤ κr and*

    (3.1)  |b − θ_ℓ| ≥ 8ρ_j for each root ℓ of generation j ∈ (i,J];
    (3.2)  Σ_{j=i+1}^{J} e^{−M_j} Σ_ℓ ρ_j²|b − θ_ℓ|^{−2} ≤ (700A^{−1} + C_κA²c_0) e^{−M_i};
    (3.3)  Σ_{j=i+1}^{J} Σ_ℓ (a_jL_{j−1})²|b − θ_ℓ|^{−2} ≤ 1;
    (3.4)  |b − θ_ℓ| ≥ |ℓ| for all late gaps ℓ, and Σ_{ℓ late}|ℓ|²|b − θ_ℓ|^{−2} ≤ C_κM_J²η_J ≤ C_κe^{−M_J}.

*In (3.2), (3.3) the inner sum is over the roots ℓ of generation j.*

*Proof.* Let I = [x − r/2, x + r/2]. It does not meet G^{(i)}. Let n ≥ i be the smallest integer with L_n ≤ κr. As κr < d ≤ L_i, we have n > i, L_{n−1} > κr and L_n ≥ 0.49κr. For i < j ≤ n
we have L_{j−1} > κr. We call such a generation j *medium* if L_{j−1} < 400r, and *large* if L_{j−1} ≥ 400r. There are at most N_κ = log_2(400/κ) + 1 medium generations. A root ℓ of a large
generation j ≤ J is called *near* if |x − θ_ℓ| ≤ 0.01L_{j−1}. For each j there is at most one near root.

*Claim. If ℓ is a near root of generation j, then r ≥ c_3Aρ_j with c_3 = 1/(2C_1).* Proof: Let μ ∈ 𝒢^{(i)} and θ ∈ μ. By Lemma 2(a), |θ − x| ≥ dist(ℓ,μ) − 0.01L_{j−1} ≥ ¾dist(ℓ,μ) ≥ 0.03L_{j−1}. So
d ≥ 0.03L_{j−1}, and by Lemma 2(b) V ≤ (16/9)C_1/(AM_jρ_j) ≤ 2C_1/(AM_iρ_j). If r = d/4, then r ≥ 0.0075L_{j−1}, which contradicts L_{j−1} ≥ 400r. So r = 1/(M_iV) ≥ Aρ_j/(2C_1).

*The exceptional set X.* It is the union of the following sets.
(X1) {|x' − θ_ℓ| ≤ κ_3L_{j−1}} for the roots ℓ of the medium generations j ≤ J.
(X2) {|x' − θ_ℓ| ≤ A^{1/2}ρ_j} for the near roots ℓ.
(X3) The late gaps of generation j, J < j ≤ n.
(X4) The set of all x' ∈ I outside (X2) with F(x') > A^{−1}, where F(x') = Σ_{ℓ near}ρ_j²|x' − θ_ℓ|^{−2}.

*Measure of X ∩ I.* (X1): for fixed j the centres have mutual distances ≥ L_{j−1}, so at most r/L_{j−1} + 2 of these intervals meet I. Their total length is ≤ 2κ_3(r + 2L_{j−1}) ≤ 1700κ_3r. We choose
κ_3 = 1/(34000N_κ); then (X1) contributes ≤ r/20.
(X2): let j_1 be the smallest generation of a near root (if there is one). By (c) of Section 1 and the claim the total length is ≤ Σ_{j≥j_1}2A^{1/2}ρ_j ≤ 4.4A^{1/2}ρ_{j_1} ≤ 4.4c_3^{−1}A^{−1/2}r ≤ r/20, if A is large.
(X4): outside (X2) the integral of F is ≤ Σ_j2ρ_j²(A^{1/2}ρ_j)^{−1} ≤ 4.4A^{−1/2}ρ_{j_1} ≤ 4.4c_3^{−1}A^{−3/2}r, so |(X4)| ≤ 4.4c_3^{−1}A^{−1/2}r ≤ r/20.
(X3): for a medium j at most r/L_{j−1} + 2 gaps of generation j meet I, with total length ≤ (r + 2L_{j−1})a_j ≤ 801a_kr; all medium generations give ≤ r/40, since a_k is small. For a large j at most
one gap of generation j meets I. Let j_1 > J be the smallest large generation of which a gap ℓ meets I. The gaps in 𝒢^{(i)} have generation ≤ J, so their distance from ℓ is ≥ L_{j_1} ≥ 0.49L_{j_1−1}. So
d ≥ 0.49L_{j_1−1} − r/2 − |ℓ| ≥ 0.4L_{j_1−1} and r ≥ d/(2M_i) ≥ 0.2L_{j_1−1}/M_J. The late gaps of large generation that meet I have the total length ≤ Σ_{j≥j_1}a_jL_{j−1} ≤ 2a_JL_{j_1−1} ≤ 10a_JM_Jr ≤ 10c_0r ≤ r/40.
Together |X ∩ I| ≤ r/5. So there is a closed set Z ⊂ I∖X with |Z| ≥ r/2.

*Choice of b.* Let x' ∈ Z. We show x' ∈ E_n. Suppose that x' is in a gap μ of generation ≤ n. As I ∩ G^{(i)} = ∅, μ ∉ 𝒢^{(i)}. By (X3) μ is not late. So by Lemma 1 there are j with i < j ≤ min(n,J) and a root ℓ of generation j with
μ ∈ Q(ℓ) and |x' − θ_ℓ| ≤ 4ρ_j. If j is medium, this contradicts (X1), since 4ρ_j ≤ 4Ac_0L_{j−1} < κ_3L_{j−1}. If ℓ is near, it contradicts (X2). If j is large and ℓ is not near, then
|x' − θ_ℓ| > 0.01L_{j−1} − r/2 ≥ 0.008L_{j−1} > 4ρ_j, a contradiction. So x' ∈ E_n.
Let Q_0 = I_n(x') be the arc of generation n that contains x', Q_1 the left one of the two arcs of generation n+1 in Q_0, Q_2 the right one of the two arcs of generation n+2 in Q_1, Q_3 the left one in Q_2, and so on, alternately, and {b} = ∩Q_m. By (eq:twelve) of
the paper (its proof uses only ε_j ≤ 1/8 for j > n)

    dist(b,∂Q_m) ≥ |Q_m|/12,     dist(b,ℓ_{n+m+1}(b)) ≥ |Q_m|/12     (m ≥ 0),                                         (3.5)

where ℓ_j(b) is the gap of generation j in the arc of generation j−1 that contains b. So b is not an end point of a gap, and |b − x'| ≤ L_n ≤ κr.

*Proof of (3.1)–(3.3).* Let ℓ be a root of generation j ∈ (i,J].
First let j ≤ n. Then ℓ ∩ Q_0 = ∅, so dist(b,ℓ) ≥ L_n/12, and dist(b,ℓ) ≥ dist(x',ℓ) − L_n. Hence dist(b,ℓ) ≥ dist(x',ℓ)/13. We have just seen that |x' − θ_ℓ| > 4ρ_j ≥ 4|ℓ|, so |b − θ_ℓ| ≥ |x' − θ_ℓ|/26.
– If ℓ is near, then |b − θ_ℓ| ≥ A^{1/2}ρ_j/26 ≥ 8ρ_j for large A, and Σ_{ℓ near}ρ_j²|b − θ_ℓ|^{−2} ≤ 676F(x') ≤ 676A^{−1}.
– If ℓ is not near, then |x' − θ_ℓ| ≥ κ_3L_{j−1}, by (X1) or by the estimate above. So |b − θ_ℓ| ≥ (κ_3/26)L_{j−1} ≥ 8ρ_j, since Ac_0 is small. As the centres of the gaps of generation j have mutual distances ≥ L_{j−1},

    Σ_{ℓ root of generation j, not near} |b − θ_ℓ|^{−2} ≤ C_κL_{j−1}^{−2}.                                                      (3.6)

Now let j > n. By (3.5) |b − θ_ℓ| ≥ L_{j−1}/12 for ℓ = ℓ_j(b). The gap of generation j in the m-th arc of generation j−1 to the left (right) of the arc that contains b has distance ≥ (m−1)L_{j−1} + L_j ≥ (m − 0.51)L_{j−1} from b. So (3.6) holds in this
case, too, and (3.1) is clear.
(3.2): As M_j ≥ M_i, the near roots contribute ≤ 676A^{−1}e^{−M_i}. By (3.6) the others contribute ≤ Σ_jC_κ(ρ_j/L_{j−1})²e^{−M_j} = C_κA²Σ_j(M_ja_j)²e^{−M_j} ≤ 2C_κA²c_0e^{−M_i}, by (1.5).
(3.3): As a_jL_{j−1} = ρ_j/(AM_j) ≤ ρ_j, the near roots contribute ≤ 676A^{−1} ≤ ½. The others contribute ≤ C_κΣ_{j>k}a_j² ≤ C_κh_k ≤ ½, since k is large.

*Proof of (3.4).* Let j > J. The gaps of generation j other than ℓ_j(b) have distance ≥ (m − 0.51)L_{j−1} from b as before. We show that

    dist(b,ℓ_j(b)) ≥ c_κL_{j−1}/M_J     (c_κ = κ/500).                                                              (3.7)

If j > n, this follows from (3.5). Let j ≤ n. Then ℓ_j(b) ∩ Q_0 = ∅ and dist(b,ℓ_j(b)) ≥ L_n/12 ≥ κr/25 ≥ κd/(50M_i). If L_{j−1} ≤ 10d, this gives (3.7). Let L_{j−1} > 10d. Let e be a point of cl G^{(i)} with
|x − e| = d. It is an end point of a gap μ ∈ 𝒢^{(i)}. As μ has generation ≤ J ≤ j−1, e is an end point of an arc I' of generation j−1. Both x and I' lie on the side of e that is opposite to μ, and so does b, because |b − x| ≤ r/2 + κr < 0.3d. As
|b − e| ≤ 1.3d < L_{j−1}, we have b ∈ I'. The gap ℓ_j(b) in I' has distance L_j from e. So dist(b,ℓ_j(b)) ≥ L_j − 1.3d ≥ 0.49L_{j−1} − 0.13L_{j−1}, and (3.7) holds.
By (3.7) |b − θ_ℓ| ≥ |ℓ| for ℓ = ℓ_j(b), because |ℓ| ≤ a_JL_{j−1} and a_JM_J ≤ c_0 ≤ c_κ. The sum over all gaps of generation j is ≤ C_κM_J²ε_j². We sum over j > J and use (1.6). ∎

## 4. Bounds for Φ^{(i)}

For k ≤ i ≤ J let Φ^{(i)} = Σ_{ℓ∈𝒢^{(i)}}q_ℓ. This function is analytic outside cl G^{(i)}, real on T∖cl G^{(i)}, and Φ^{(i)}(w̄) = conj Φ^{(i)}(w).

For a root ℓ let q_{Q(ℓ)} = Σ_{μ∈Q(ℓ)}q_μ. Let y ∈ T, |y − θ_ℓ| ≥ 8ρ_j, where j is the generation of ℓ. By Lemma 1(b) |θ_μ − θ_ℓ| ≤ 4ρ_j for μ ∈ Q(ℓ), so |y − θ_μ| ≥ ½|y − θ_ℓ| ≥ |μ|, and by (1.2) and Lemma 1(b)

    Σ_{μ∈Q(ℓ)}|q_μ(y)| ≤ C|y − θ_ℓ|^{−2}Σ_μ|μ|² ≤ C(a_jL_{j−1})²|y − θ_ℓ|^{−2}.                                             (4.1)

If x, b are as in Lemma 3, then Σ_ℓ|ℓ|²|b − θ_ℓ|^{−2} over all gaps (late or not) is finite, so 0 = Σ_ℓq_ℓ(b), and by Lemma 1(c)

    Φ^{(i)}(b) = −Σ_{j=i+1}^{J} Σ_{ℓ root of generation j} q_{Q(ℓ)}(b) − Σ_{ℓ late} q_ℓ(b).                                   (4.2)

**Lemma 4.** *There is an absolute constant C_4 with |Φ^{(i)}| ≤ C_4 in H and on T∖cl G^{(i)}, for k ≤ i ≤ J.*

*Proof.* Let x ∈ T∖cl G^{(i)}, and take x' ∈ Z and b from Lemma 3. By (4.2), (4.1), (3.3), (1.2) and (3.4) |Φ^{(i)}(b)| ≤ C + CC_κe^{−M_J} ≤ C, because M_J ≥ M_k is large. We have |b − x| ≤ r/2 + κr ≤ d/4, and between b and x
|∂_yΦ^{(i)}(y)| ≤ C∫_{G^{(i)}}|θ − y|^{−2}dθ ≤ C/d. So |Φ^{(i)}(x)| ≤ C.
Let x ∈ μ ∈ 𝒢^{(i)}. For almost every such x, Φ^{(i)}(x) = Φ(x) − Σ_{ℓ∉𝒢^{(i)}}q_ℓ(x), where the sum is over all gaps not in 𝒢^{(i)}, late or not. If ℓ is a root of generation j ∈ (i,J], then |x − θ_ℓ| ≥ 0.04L_{j−1} ≥ 8ρ_j by Lemma 2(a). So by (4.1) and since the centres have mutual distances ≥ L_{j−1}, the sum
of |q_{Q(ℓ)}(x)| over the roots of generation j is ≤ Ca_j². A late gap of generation j lies in the middle of an arc of generation j−1 that does not contain x; so the late gaps contribute ≤ CΣ_{j>J}ε_j². So |Φ^{(i)}(x)| ≤ 1 + C.
Finally, in D, Φ^{(i)} = iH[g1_{G^{(i)}}] is in H²(D), and its boundary values are bounded by C almost everywhere. So it is bounded by C in D. ∎

Let ω_i(w) be the Poisson integral of 1_{G^{(i)}} at w ∈ H, S_i = sup_{T∖cl G^{(i)}}|Φ^{(i)}| and

    B_i = max(S_i, e^{−M_i}).

**Lemma 5.** *(a) |Φ^{(i)}(w)| ≤ C_4B_ie^{M_iω_i(w)} for w ∈ H, k ≤ i ≤ J.*
*(b) If x and r are as in Section 3, then |Φ^{(i)}(w)| ≤ C_5B_i for |w − x| < r.*
*(c) If ℓ is a root of generation j ∈ (k,J] and y ∈ T, |y − θ_ℓ| ≥ 8ρ_j, then |q_{Q(ℓ)}(y)| ≤ C_6B_jρ_j²|y − θ_ℓ|^{−2}.*

*Proof.* (a) We may assume Φ^{(i)} ≠ 0. The function log|Φ^{(i)}| − M_iω_i is subharmonic in D and bounded above. The set G^{(i)} is a finite union of open arcs. At points of T∖cl G^{(i)} the upper limit is ≤ log S_i, at points of G^{(i)} it is
≤ log C_4 − M_i. Both are ≤ log(C_4B_i). The remaining points of T are finitely many, and the maximum principle holds with a finite exceptional set.

(b) For 0 < Im w ≤ 1 we have ω_i(w) ≤ C Im w∫_{G^{(i)}}|w − θ|^{−2}dθ. If |w − x| < r ≤ d/4, then |w − θ| ≥ ¾|x − θ| for θ ∈ G^{(i)}. So M_iω_i(w) ≤ CM_irV ≤ C if Im w > 0. By (a), symmetry and continuity the estimate follows in the whole disc.

(c) By Lemma 1(b) the gaps in Q(ℓ) are contained in |ζ − θ_ℓ| < 3.1ρ_j, and by Lemma 2(a) the other gaps in 𝒢^{(j)} have distance ≥ 0.04L_{j−1} ≥ 100ρ_j from ℓ. Let 𝒞 be the circle |ζ − θ_ℓ| = 4ρ_j. For ζ ∈ 𝒞 ∩ H we have, by Lemma 1(b) and Lemma 2(b),

    ω_j(ζ) ≤ Cρ_j( 2a_jL_{j−1}(0.9ρ_j)^{−2} + 4C_1/(AM_jρ_j) ) ≤ C/(AM_j),

since a_jL_{j−1} = ρ_j/(AM_j). So by (a) |Φ^{(j)}| ≤ CB_j on 𝒞 ∩ H, and by symmetry and continuity on 𝒞. Let |y − θ_ℓ| ≥ 8ρ_j. For θ ∈ μ ∈ Q(ℓ) Cauchy's formula gives κ_y(θ) = (1/2πi)∮_𝒞κ_y(ζ)·½cot((ζ − θ)/2)dζ. We multiply by −g(θ)/2π, integrate over μ and sum over μ:

    q_{Q(ℓ)}(y) = (1/4πi)∮_𝒞 κ_y(ζ)q_{Q(ℓ)}(ζ)dζ,     and in the same way     ∮_𝒞 q_{Q(ℓ)}(ζ)dζ = −2i Σ_μ∫_μ g dθ = 0.

The function Φ^{(j)} − q_{Q(ℓ)} is analytic in |ζ − θ_ℓ| < 50ρ_j. So we may replace q_{Q(ℓ)} by Φ^{(j)} in both integrals, and

    q_{Q(ℓ)}(y) = (1/4πi)∮_𝒞 (κ_y(ζ) − κ_y(θ_ℓ))Φ^{(j)}(ζ)dζ.

By (1.1) |κ_y(ζ) − κ_y(θ_ℓ)| ≤ Cρ_j|y − θ_ℓ|^{−2}. This gives (c). ∎

## 5. Two constants

**Lemma 6.** *There is an absolute constant c_7 ∈ (0,1) with the following property. Let Z ⊂ [x − r/2, x + r/2] be closed, |Z| ≥ r/2, let u be subharmonic in the disc |w − x| < r, u ≤ m_2 there and u ≤ m_1 on Z, where m_1 ≤ m_2. Then u(x) ≤ c_7m_1 + (1 − c_7)m_2.*

*Proof.* We may assume x = 0, r = 1, and 0 ∉ Z. Let v(w) = ∫_Z log|(1 − tw)/(w − t)|dt. This function is continuous in |w| ≤ 1, ≥ 0, harmonic in {|w| < 1}∖Z and 0 for |w| = 1. As |1 − tw| ≤ 3/2 and ∫_{−1/2}^{1/2}log^+(1/|w − t|)dt is bounded, v ≤ C_7.
The function u − m_2 + (m_2 − m_1)v/C_7 is subharmonic in {|w| < 1}∖Z, and its upper limits at the boundary are ≤ 0: for |w| → 1 since v → 0, at Z since u ≤ m_1 there, u is upper semicontinuous and v ≤ C_7. So it is ≤ 0 at the point 0. There
v(0) = ∫_Z log(1/|t|)dt ≥ ½log 2. So c_7 = (log 2)/(2C_7) has the property. ∎

## 6. The main estimate

**Proposition.** *For a suitable choice of κ, A, c_0 there is an absolute constant N_0 such that, for all large k and all large J (depending on k),*

    |Φ^{(i)}| ≤ N_0e^{−M_i} on T∖cl G^{(i)}     (k ≤ i ≤ J).

*Proof.* Let N ≥ 1 be the smallest number with B_i ≤ Ne^{−M_i} for k ≤ i ≤ J. By Lemma 4, N ≤ C_4e^{M_J} < ∞. Let k ≤ i ≤ J and x ∈ T∖cl G^{(i)}, and take r, Z from Section 3.

Let x' ∈ Z and let b be the point of Lemma 3. By (4.2), Lemma 5(c), (3.1), (3.2), B_j ≤ Ne^{−M_j}, (1.2) and (3.4)

    |Φ^{(i)}(b)| ≤ C_6NΣ_{j=i+1}^{J}e^{−M_j}Σ_ℓρ_j²|b − θ_ℓ|^{−2} + C·C_κe^{−M_J} ≤ C_6(700A^{−1} + C_κA²c_0)Ne^{−M_i} + C'_κe^{−M_i}.

By Lemma 5(b) and Cauchy's estimate |∂_wΦ^{(i)}| ≤ C_5B_i/(0.4r) for |w − x| ≤ 0.6r. Both x' and b are in this disc (κ ≤ 0.1), and |b − x'| ≤ κr. So

    |Φ^{(i)}(x')| ≤ (κ'N + C'_κ)e^{−M_i} for x' ∈ Z,     κ' = 2.5κC_5 + C_6(700A^{−1} + C_κA²c_0).

We apply Lemma 6 to u = log|Φ^{(i)}| in |w − x| < r, where Φ^{(i)} is analytic, with e^{m_2} = C_5Ne^{−M_i} and e^{m_1} = (κ'N + C'_κ)e^{−M_i}. If m_1 > m_2, then |Φ^{(i)}(x)| ≤ e^{m_2} < e^{m_1}. Otherwise
|Φ^{(i)}(x)| ≤ (κ'N + C'_κ)^{c_7}(C_5N)^{1−c_7}e^{−M_i}. This holds for all x ∈ T∖cl G^{(i)}, so in both cases

    S_i ≤ max( κ'N + C'_κ, (κ'N + C'_κ)^{c_7}(C_5N)^{1−c_7} )e^{−M_i}     (k ≤ i ≤ J).

If N > 1, then B_i = Ne^{−M_i} for some i, and B_i = S_i for this i. So N is at most the maximum on the right side. In both cases N ≤ C_8(κ'N + C'_κ) with C_8 = C_5^{1/c_7}.

*Choice of the constants.* C_4, C_5, C_6, c_7, C_8 are absolute; they do not depend on κ, A, c_0, k, J if A is larger than an absolute constant. First we choose κ so small that 2.5κC_5C_8 ≤ 1/8. This determines κ_3, C_κ, c_κ, C'_κ. Then we choose A so large that
700A^{−1}C_6C_8 ≤ 1/8 and the conditions "A large" in Section 3 hold. Then we choose c_0 so small that C_κA²c_0C_6C_8 ≤ 1/8, c_0 ≤ A^{−4}, Ac_0 ≤ κ_3/1000 and c_0 ≤ c_κ. Last we choose k, and then J. So κ'C_8 ≤ ½, and N ≤ max(1, 2C_8C'_κ) =: N_0. ∎

## 7. End of the proof of Theorem E

*Length.* T∖G^{(k)} is E_k without the gaps in 𝒢^{(k)} of generation > k. Each of these is connected with a gap of a generation m > k that is attached to a gap of a generation i ≤ k. By Lemma 1, for a fixed gap of generation i ≤ k the total length of the gaps that arise in this way is
≤ Σ_{m>k}12a_mr_{im} ≤ 12a_kAc_0Σ_{m>k}2^{−(m−i)/4}L_{i−1} ≤ 72Ac_0a_k2^{−(k−i)/4}L_{i−1}. There are 2^{i−1} gaps of generation i ≥ 1, and 2^{i−1}L_{i−1} = L_0P_{i−1} ≤ L_02^{2λ(k−i+1)}P_k by (1.4). For i = 0 there is one gap, and 2^{−k/4}L_{−1} ≤ L_0P_k for large k, by (1.4). So the
total length of all these gaps is ≤ CAc_0a_kL_0P_k ≤ ½|E_k|, and

    |T∖G^{(k)}| ≥ ½|E_k| = ½L_0P_k.

*Jensen's inequality.* Let α ∈ D and p = (1 − |α|)/(1 + |α|), so P_α ≥ p for the Poisson kernel. We may assume C_4, N_0 ≥ 1. By the Proposition and Lemma 4

    log|Φ^{(k)}(α)| ≤ (1/2π)∫_T P_α log|Φ^{(k)}|dθ ≤ log(C_4N_0) − (p/2π)·½L_0P_k·c_0/(h_k + s).

On the other hand Φ − Φ^{(k)} is the part of Φ that comes from gaps contained in E_k. So |Φ(α) − Φ^{(k)}(α)| ≤ |E_k|/(π(1 − |α|)). Hence

    |Φ(α)| ≤ C_4N_0 exp( −c(α)P_k/(h_k + s) ) + C(α)P_k

with c(α), C(α) > 0 that depend only on α, L_0, c_0. (Φ^{(k)} depends on J, but Φ does not.) We let J → ∞; then s → 0. So |Φ(α)| ≤ C_4N_0exp(−c(α)P_k/h_k) + C(α)P_k for all large k. Along a sequence of indices k we have P_k/h_k → ∞, and P_k → 0. So Φ(α) = 0 for each α ∈ D,
and E ∈ U by Lemma `lem:reform`(b) of the paper. ∎

## 8. Remarks

1. *Where the length of the gaps enters.* Without the groups the estimate of Lemma 5(c) fails for small gaps near a much larger gap: there the harmonic measure of the large gap on a circle of radius M_j|ℓ| around ℓ is not O(1/M_j). This is why Theorem D (file `CONSTRUCTOR.md`) has the exponent −1/2.
2. *Consistency with Carleson's theorem.* If ΣP_n < ∞, then P_k/h_k is bounded, so the hypothesis of Theorem E is never satisfied by a Beurling–Carleson set, as it must be. Proof: let τ_k = Σ_{j>k}a_j². For n > k and large k,
   P_n ≥ P_k exp(−2Σ_{k<j≤n}a_j). If n − k ≤ 1/a_k, then Σ_{k<j≤n}a_j ≤ 1. If n − k ≤ 1/τ_k, then Σ_{k<j≤n}a_j ≤ ((n−k)τ_k)^{1/2} ≤ 1. So Σ_nP_n ≥ cP_k max(1/a_k, 1/τ_k) ≥ cP_k/h_k.
3. *Check by computer (not part of the proof).* `check/groups_check.py` builds the groups for finite Cantor sets with up to 12 generations and confirms Lemma 1(b), (c) and Lemma 2(a), (b) there (`check/groups_check.txt`).

## 9. What this does and does not settle

**Settled (if the audit confirms it).** For ε_j = β/(j+1) the set E is in U for β < 1 and not in U for β > 1; more generally E ∈ U if limsup jε_j < 1 and E ∉ U if liminf jε_j > 1. Theorem `thm:cantor`(b) of the paper (limsup P_k log(1/η_k) = ∞) gives nothing for these sets. All of them are outside S_3 if Σε_j² < ∞.

**Not settled.**
- The critical case, for example ε_j = 1/(j+1). Here ΣP_k = ∞ (E is not a Beurling–Carleson set), but P_k/h_k is bounded.
- Sequences (ε_j) without a regular majorant (a_j) with limsup P_k/h_k = ∞.
- A description of U for general closed sets.

**Credit.** The scheme (split Φ into parts, balanced points b, (3.5), Jensen's inequality) is that of the proof of Theorem `thm:cantor`(b) in the paper (agent bc-97d0c454). The necessity part (E ∉ U for β > 1) is Carleson's theorem for Beurling–Carleson sets. New here: groups of gaps, the
bound of their far field by a contour integral, the weights e^{−M_j}, and the two-constants argument.
