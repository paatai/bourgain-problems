# P128, class U: an explicit irregular sequence, critical case included (Theorem H)

22 December 2026, begun 19:15 UTC. Status: **claim, not checked by anybody else.** This text uses THEOREM-G.md (Lemma 1, Sections 4 and 5) and its notation. Its new part is a version of Lemma 2 of THEOREM-G.md with explicit errors.

*Reference.* The example ε_{2^i} = β/i, ε_j = 2^{−j} is in AUDIT.md, Section 6.4, "Irregular sequences". (The first versions of THEOREM-F.md and THEOREM-G.md, 19:00 and 19:09 UTC, gave the wrong place "T7"; this was corrected in the two files after 19:14 UTC. Nothing else was changed.)

## 0. Statement

AUDIT.md, Section 6.4: "Let ε_{2^i} = β/i and ε_j = 2^{−j} for all other j. Then ΣP_k = ∞ for every β, and E ∈ U is proved for β < ½ (Theorem D). For β ≥ ½ it is open."

**Theorem H.** Let 0 < β ≤ 1, ε_j = β/i if j = 2^i with i ≥ 2, and ε_j = 2^{−j} for all other j ≥ 1. Then the symmetric Cantor set E is in U.

So the cases ½ ≤ β ≤ 1 are decided, the critical case β = 1 included. For β > 1 this example stays open: Theorem F gives E ∉ U only for sequences whose large steps are sufficiently sparse in a non-explicit sense.

## 1. The cell problem with explicit errors

G is the function in Lemma 1 of THEOREM-G.md. It has Lipschitz constant 2 (4x² ≤ x−c_1min(x,1) only for x ≤ ¼).

**Lemma 1.** There are absolute constants C_2 ≥ 1 and ζ_0 > 0 with the following property. Let 0 < e ≤ ½, 0 < m ≤ e^{−2}, 0 < ζ ≤ ζ_0, h = ζ³, ε = ζlog²(1/ζ), and suppose C_2ε ≤ m. Let p be analytic in ℍ, |p| ≤ 1, and
(1) |p(w+1)−p(w)| ≤ ζ for Im w ≥ h/2;
(2) |p(x+ih)| ≤ m and |Im p(x+ih)| ≤ ζ for all real x with e/2+ζ ≤ |x| ≤ ½;
(3) |∫_{−1/2}^{1/2}Im p(x+i)dx| ≤ ζ.
Then |∫_{−1/2}^{1/2}p(x+i)dx| ≤ m·exp(G(e·log(1/m))) + C_2ε/m.

*Proof.* Let ℓ = log(1/ζ), H = 1+ℓ, Ω = {h/2 < Im w < H}. We may assume that ℓ is large. C is an absolute constant.

*Step 1: periodicity.* Let χ ∈ C_c^∞((−1,1)), χ ≥ 0, Σ_{k∈ℤ}χ(x+k) = 1. The function p_1(w) = Σ_kχ(Re w+k)p(w+k) has period 1 and |p_1| ≤ 1. For |Re w| ≤ 1 only terms with |k| ≤ 1 are different from 0, so |p_1−p| ≤ ζ there by (1). As Σχ′(x+k) = 0,
 ∂̄p_1(w) = ½Σ_kχ′(Re w+k)(p(w+k)−p(w)), so |∂̄p_1| ≤ Cζ in Ω.
Let v(w) = ∫_{Ω, |Re w′|<1/2} cot(π(w−w′))·∂̄p_1(w′)dA(w′). As cot(πw) = 1/(πw)+O(1) near 0, ∂̄v = ∂̄p_1 in Ω. v has period 1, and |v| ≤ Cζ∫(1+|w−w′|^{−1})dA(w′) ≤ Cζℓ. So p_2 = p_1−v is analytic in Ω, has period 1, and |p_2| ≤ 1+Cζℓ ≤ 2.

*Step 2: extension to a half-plane.* p_2 = Σ_{k∈ℤ}a_kq^k with q = e^{2πiw}. Letting Im w → H we see |a_{−k}| ≤ 2e^{−2πkH} for k ≥ 1. So for Im w ≤ 1 the sum of the terms with negative index is at most 2Σ_{k≥1}e^{−2πkℓ} ≤ ζ. Let p_3 = Σ_{k≥0}a_kq^k. It is analytic in {Im w > h/2}, has period 1 and the limit a_0 at i∞, and
 |p_3−p| ≤ Cζℓ for h/2 < Im w ≤ 1, |Re w| ≤ 1.   (1.1)
So |p_3| ≤ 1+Cζℓ for h/2 < Im w ≤ 1, and by the maximum principle in {Im w > h/2}.

*Step 3: real values.* On the line Im w = h we have |p′| ≤ 1/h, and by (1.1) and Cauchy's estimate in discs of radius h/2 also |(p_3−p)′| ≤ C/h. So |p_3′| ≤ C/h there. Let χ_1 have period 1 and Lipschitz constant 1/ζ, 0 ≤ χ_1 ≤ 1, χ_1(x) = 1 if dist(x,ℤ) ≥ e/2+2ζ and χ_1(x) = 0 if dist(x,ℤ) ≤ e/2+ζ. Let g(x) = χ_1(x)Im p_3(x+ih).
By (2) and (1.1) |g| ≤ Cζℓ, and g has a Lipschitz constant ≤ C/h+Cζℓ/ζ ≤ C/h. Let r be the bounded analytic function in {Im w > h} with period 1, Im r = g on the line Im w = h, and Re r(i∞) = 0. On the line, |Re r(x+ih)| = |p.v.∫_{−1/2}^{1/2}g(x−t)cot(πt)dt|. The part |t| ≤ h² gives at most (C/h)·2h² ≤ Cζ³ and the other part at most Cζℓ·log(1/h²) ≤ Cζℓ².
So |r| ≤ C_3ε for Im w ≥ h.
Let p_4 = p_3−r. For Im w = h, dist(Re w,ℤ) ≥ e/2+2ζ we have Im p_4 = 0 and |p_4| ≤ m+C_3′ε; and |p_4| ≤ 1+C_3′ε everywhere in {Im w ≥ h}. Let ε′ = C_3′ε, and C_2 ≥ C_3′, so ε′ ≤ m. Then p_5(w) = p_4(w+ih)/(1+ε′) is in 𝓟(e′,m′) with e′ = e+4ζ ≤ ¾ and m′ = (m+ε′)/(1+ε′). Here m ≤ m′ ≤ m+ε′ ≤ 2m < e^{−1}. Lemma 1 of THEOREM-G.md gives |Re p_5(i∞)| ≤ m′exp(G(e′log(1/m′))).
As 0 ≤ log(m′/m) ≤ ε′/m, |e′log(1/m′)−e·log(1/m)| ≤ 4ζlog(1/m)+ε′/m ≤ Cε/m ≤ C. With x = e·log(1/m) and the Lipschitz constant of G we obtain
 |Re p_5(i∞)| ≤ m(1+ε′/m)exp(G(x)+Cε/m) ≤ m·e^{G(x)}(1+Cε/m) ≤ m·e^{G(x)}+Cε/m,
since m·e^{G(x)} ≤ m·e^{x} ≤ m^{1/2} ≤ 1.

*Step 4.* Let M = ∫_{−1/2}^{1/2}p(x+i)dx. By (1.1) |M−a_0| ≤ Cζℓ, and |Im M| ≤ ζ by (3). Moreover a_0 = p_3(i∞) = (1+ε′)p_5(i∞)+r(i∞). Hence |M| ≤ |Re M|+ζ ≤ |Re a_0|+Cζℓ ≤ (1+ε′)|Re p_5(i∞)|+Cε ≤ m·e^{G(x)}+Cε/m. ∎

## 2. Scales for the example

Let e_i = β/i (i ≥ 2), R_i = Π_{2≤m≤i}(1−β/m), c_E = Π_{j≥1}(1−2^{−j}) > 0. Then c_ER_i ≤ P_{2^i} ≤ R_i, and i^βR_i converges to a positive limit. So |E| = 0, and ΣR_i = ∞ because β ≤ 1. All statements in this section are for large i. Let
 Λ_i = L_{2^i−1} (cells of level i: the arcs of generation 2^i−1), ζ_i = e^{−i³}, N_i = ⌈e^{2i³}⌉, r_i = i⁴, ρ_i = ζ_iΛ_i, y_i = ζ_i³Λ_i, m_i^* = e^{−i²}.
We have r_i < 2^{i−1} and Λ_i ≤ 2^{−2^{i−1}}Λ_{i−1}. *Early gaps of level i* are the gaps of the generations j with 2^{i−1} < j ≤ 2^{i−1}+r_i; *late gaps of level i* those with 2^{i−1}+r_i < j < 2^i. Their lengths are ε_jL_{j−1} = 2^{−j}L_{j−1}.
- An early gap of level i has length at most 2^{−2^{i−1}}Λ_{i−1}, because L_{j−1} ≤ Λ_{i−1}.
- For a late gap L_{j−1} = 2^{2^i−j}Λ_iP_{j−1}/P_{2^i−1} ≤ c_E^{−1}2^{2^i−j}Λ_i, so its length is at most c_E^{−1}2^{2^i−2j}Λ_i ≤ c_E^{−1}4^{−r_i}Λ_i = c_E^{−1}4^{−i⁴}Λ_i.
(For 2^{i−1} < j < 2^i no main step lies between j and 2^i−1, so P_{j−1}/P_{2^i−1} ≤ c_E^{−1}.)

Let A_i be the complement of the union of all gaps of generation ≤ 2^{i−1}+r_i and of all gaps of generation 2^i; 𝒢_i = {x ∈ T: dist(x,T∖A_i) ≥ ρ_i}. Up to end points, A_i is a union of sets S of the following kinds: cells of level i+1, late gaps of level i, early and late gaps of level i+1. All these sets have length
 |S| ≤ C4^{−i⁴}Λ_i.   (2.1)

## 3. Proof of Theorem H

Suppose E ∉ U and let Φ, F be as in Section 4 of THEOREM-G.md: |Φ| ≤ 1, Φ = 0 on E, Φ ≠ 0, and ∫_S Im Φ = 0 for all gaps and all cells S. Let m_i = sup{|F(x+iy_i)|: x ∈ 𝒢_i}, D_i = log(1/m_i), x_i = e_iD_i. We prove for these m_i the three statements of Lemma 3 of THEOREM-G.md:
(a) D_i → ∞; (b) R_iD_i ≤ C_Φ; (c) D_i ≤ D_{i−1}+G(x_i)+2^{−i} for all large i.
Then Section 5 of THEOREM-G.md, which uses only (a), (b), (c), i·e_i ≤ C_1 and ΣR_i = ∞, gives a contradiction.

(a) A point of A_i is in a cell of level i or in a late gap of level i. So its distance from E is at most Λ_i, and Λ_i+y_i → 0.

(b) As in THEOREM-G.md: T∖A_i is a union of at most 2^{2^i} gaps, 2^{2^i}·2ρ_i = 4ζ_iL_0P_{2^i−1} ≤ ½L_0P_{2^i}, so |𝒢_i| ≥ ½L_0P_{2^i} ≥ ½c_EL_0R_i, and Jensen's inequality on |z| = e^{−y_i} gives (b). In particular D_i ≤ Ci^β·C_Φ ≤ i², that is, m_i ≥ m_i^*, for large i.

(c) Write N = N_i, and let Δ ≤ C4^{−i⁴}Λ_i be the largest length of a late gap of level i.
*Windows.* Let I^1 be an arc of generation 2^{i−1}+r_i. It is a union of cells of level i and of late gaps of level i. A window J ⊂ I^1 is the union of N consecutive cells C_1,…,C_N in I^1, of the late gaps between them and of the late gap that follows C_N, such that dist(J,T∖I^1) ≥ ρ_i. Let θ_n, p, M_J be as in THEOREM-G.md, Section 4 (c). We check the hypotheses of Lemma 1 for ζ = ζ_i, h = ζ_i³ = y_i/Λ_i, m = m_i, e = e_i:
- C_2ζ_ilog²(1/ζ_i) = C_2i⁶e^{−i³} ≤ e^{−i²} ≤ m_i, and m_i ≤ e^{−2} by (a).
- (1): |p(w+1)−p(w)| ≤ Δ/(Λ_iIm w)+2/N ≤ 2C4^{−i⁴}e^{3i³}+2e^{−2i³} ≤ ζ_i for Im w ≥ h/2.
- (2): for e_i/2+ζ_i ≤ |x| ≤ ½ the point t = θ_n+Λ_ix has distance ≥ ρ_i from all gaps of generation 2^i, and also from all gaps of generation ≤ 2^{i−1}+r_i, because these are in T∖I^1. So t ∈ 𝒢_i and |p(x+ih)| ≤ m_i. For each t ∈ 𝒢_i the component I′ of A_i with t ∈ I′ contains [t−ρ_i,t+ρ_i]; by (2.1) and ∫_S Im Φ = 0
 |Im F(t+iy_i)| ≤ max_S|S|·C/y_i+Cy_i/ρ_i ≤ C4^{−i⁴}e^{3i³}+Ce^{−2i³} ≤ ζ_i.
- (3): as in THEOREM-G.md, |∫_{−1/2}^{1/2}Im p(x+i)dx| ≤ C(1+log N)/N+Δ/Λ_i ≤ Ci³e^{−2i³}+C4^{−i⁴} ≤ ζ_i.
So |M_J| ≤ m_ie^{G(x_i)}+C_2i⁶e^{−i³+i²} ≤ m_ie^{G(x_i)}+2^{−i−1}e^{−i²} for each window J.

*From y_{i−1} down to Λ_i.* Let x_0 ∈ 𝒢_{i−1}, Y = y_{i−1}−Λ_i ≥ y_{i−1}/2, I_0 = [x_0−½ρ_{i−1},x_0+½ρ_{i−1}]. The interval [x_0−ρ_{i−1},x_0+ρ_{i−1}] does not meet gaps of generation ≤ 2^{i−2}+r_{i−1} or = 2^{i−1}. It is shorter than a cell of level i−1, so it meets at most one late gap t_0 of level i−1 and at most two cells of level i−1.
A cell of level i−1 contains fewer than 2^{r_i+1} early gaps of level i. So if we remove t_0 and the early gaps of level i from I_0, there remain at most 2^{r_i+3} intervals, and each of them is contained in an arc of generation 2^{i−1}+r_i. We fill each of them with consecutive windows, as in THEOREM-G.md; in each interval a part of length at most 6NΛ_i is not covered. The part of I_0 that is not covered has length at most
 C4^{−(i−1)⁴}Λ_{i−1}+2^{r_i+2}2^{−2^{i−1}}Λ_{i−1}+2^{r_i+3}·6NΛ_i ≤ (C4^{−(i−1)⁴}+2^{i⁴+10}e^{2i³}2^{−2^{i−1}})Λ_{i−1}.
We divide by y_{i−1} = e^{−3(i−1)³}Λ_{i−1} and see that its P_Y-mass is at most 2^{−i}e^{−i²}/100 for large i. The P_Y-mass of T∖I_0 is at most Cy_{i−1}/ρ_{i−1} = Ce^{−2(i−1)³}, and the errors from replacing P_Y(x_0−·) by constants on the windows are at most CNΛ_i/y_{i−1} ≤ Ce^{5i³}2^{−2^{i−1}}. Hence
 |F(x_0+iy_{i−1})| ≤ max_J|M_J|+CΔ/Λ_i+2^{−i−2}e^{−i²} ≤ m_ie^{G(x_i)}+2^{−i}e^{−i²} ≤ (1+2^{−i})m_ie^{G(x_i)}.
This is (c). ∎

## 4. What this does and does not settle

- It decides the irregular example of AUDIT.md, Section 6.4, for ½ ≤ β ≤ 1: E ∈ U. For β > 1 the example stays open (E ∉ U is to be expected from Theorem F).
- The regular sequence ε_j = 1/(j+1) stays open.
- The same proof works for other sequences with separated large steps, but I state only the example.
- Checks: nobody except me has read this proof.
