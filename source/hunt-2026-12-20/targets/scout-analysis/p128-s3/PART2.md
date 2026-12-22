# P128, Part 2 (22 December 2026): a metric characterization of S_3

Status: COMPLETE, PARTIAL-CLAIM for P128 (the class S_3 is characterized, the class U is not). Written by an AI agent; reread twice by its author, 22 December 2026, finished 15:41 UTC. NOT AUDITED: do not use it as a result before an audit.
It uses from earlier, audited texts only: `CONSTRUCTOR.md`, Theorem A(a) (for "only if"), and from the paper the lemmas with the labels `lem:reform`, `lem:positive`, `lem:test` and the corollary `cor:only`. Everything else is proved here. Small numerical sanity checks (not part of the proof): `check/part2_checks.py`.

## 0. Result and conventions

Notation as in `CONSTRUCTOR.md`: T = R/2πZ with the distance |x − y| ∈ [0,π]; κ_x'(θ) = 1/(2 sin²((x − θ)/2)); f_x(θ) = dist(θ,E)κ_x'(θ); E_* = {x ∈ E: f_x ∈ L¹(T)}; D_E(x,y) = ‖f_x − f_y‖_{L¹(T)}; J_E; r. "The paper" is
`papers/p128-null-sets-uniqueness-harmonic-functions.tex`; it is quoted by labels.

**Theorem C.** Let E ⊂ T be closed and not empty. Then E ∈ S_3 if and only if |E| = 0 and

  Δ(E) := inf{D_E(x,y): x, y ∈ E_*, x ≠ y} > 0  (inf ∅ = +∞).

"Only if" is the lemma `lem:positive` of the paper (|E| > 0 ⇒ E ∉ S_3) and Theorem A(a). The rest of this text proves "if". So from now on E is a null set with Δ(E) > 0.

For real v ∈ C^∞(T) with supp v ∩ E = ∅ let Φ_v ∈ J_E be the function with Im Φ_v = v' on T (paper, `lem:reform`(c)) and R_v = Re Φ_v on T. Then R_v = −(v')~ ∈ C^∞(T), where ~ is the conjugate function, and

  R_v(x) = (1/4π)∫ v(θ) sin^{−2}((x − θ)/2) dθ for x ∉ supp v.  (0.1)

C and c are positive absolute constants, which may change from line to line; C(A,…) depends only on the parameters shown. a ≍ b means ca ≤ b ≤ Ca. We use |t|/π ≤ |sin(t/2)| ≤ |t|/2 for |t| ≤ π. For a measure τ, |τ| is its variation and ‖τ‖ = |τ|(T).

*Outline.* By duality, if ‖r*λ‖ is small for a measure λ on E_*, then there are small measures μ, ν such that σ = λ − μ is almost invisible on every Whitney arc W: ∫R_v dσ = ∫v' dν for all v supported by W. Let V(W) be the size that the "field" of σ on W would have without any cancellation. On the one hand Δ(E) > 0 implies that Σ_W|W|²V(W) ≥ cδ_1(‖λ‖ − ‖μ‖)
(Lemma 4: extend the signs of the atoms of λ to a Lipschitz function on L¹). On the other hand Σ_W|W|²V(W) ≤ t‖σ‖ + C(t)(‖μ‖ + ‖ν‖) for every t > 0. To see this one has to exclude that the contributions of different parts of σ to the field cancel each other on many arcs W. If only masses take part that are far from W compared with |W| ("light arcs", Section 5), then σ changes
its sign in the chain of dyadic arcs that contain W, and this is paid by the total variation of σ. If near masses take part ("heavy arcs", Section 6), then the field cannot be small on the whole arc W, by compactness and unique continuation. A random dyadic grid is used in order to compare arcs near W with arcs that contain W.

## 1. Reduction and duality

As L¹(T) is separable and Δ(E) > 0, E_* is countable. By the corollary `cor:only` of the paper E ∈ S_3 follows if there is C_E < ∞ with ‖λ‖ ≤ C_E‖r*λ‖ for all real measures λ on E with |λ|(E∖E_*) = 0. Such a λ is a sum Σ_{b∈E_*} λ_bδ_b, so by
approximation in norm it is enough to prove

  ‖λ‖ ≤ C_E ‖r*λ‖ for every measure λ ≠ 0 with finite support B ⊂ E_*.  (1.1)

Fix such a λ. The functional Φ ↦ ∫ Re Φ dλ on J_E is bounded by ‖r*λ‖ max|Φ| ≤ √2‖r*λ‖ max(max|Re Φ|, max|Im Φ|). By the Hahn–Banach theorem in C(T) × C(T) with the maximum norm there are real measures μ, ν on T with

  ∫ Re Φ dλ = ∫ Re Φ dμ + ∫ Im Φ dν (Φ ∈ J_E),  ‖μ‖ + ‖ν‖ ≤ √2‖r*λ‖.  (1.2)

Let **σ = λ − μ**. For Φ = Φ_v this gives

  ∫ R_v dσ = ∫ v' dν for real v ∈ C^∞(T) with supp v ∩ E = ∅.  (1.3)

If ‖μ‖ > ‖λ‖, then (1.1) holds with the constant √2. So we assume ‖μ‖ ≤ ‖λ‖. Then ‖σ‖ ≤ 2‖λ‖.

## 2. Whitney arcs and kernels

Wh(E) is the family of Whitney arcs of the paper: for each gap (s, s+ℓ) of E the arcs (s + 2^{−j−1}ℓ, s + 2^{−j}ℓ) and (s + ℓ − 2^{−j}ℓ, s + ℓ − 2^{−j−1}ℓ), j ≥ 1. They are pairwise disjoint and cover T∖E up to a countable set, and |W| = dist(W,E) ≤ π/2,

  |W| ≤ dist(θ,E) ≤ 2|W| for θ ∈ W ∈ Wh(E).  (2.1)

*The numbers m_E and δ_1.* For x ∈ T let h(x) = ∫_T dist(θ,E)(κ_x'(θ) − ½) dθ = ½∫_T dist(θ,E) cot²((x − θ)/2) dθ ∈ (0,∞]. By Fatou's lemma h is lower semicontinuous, so m_E := min_T h > 0. Let **δ_1 = ¼ min(Δ(E), m_E)**.

*The finite family 𝒲.* As B is finite and f_b ∈ L¹(T) for b ∈ B, there is a finite family 𝒲 ⊂ Wh(E) such that with G = ∪_{W∈𝒲} W

  ∫_G |f_b − f_{b'}| dθ ≥ 2δ_1 (b, b' ∈ B, b ≠ b'),  ∫_G dist(θ,E)(κ_b'(θ) − ½) dθ ≥ 2δ_1 (b ∈ B).  (2.2)

No constant below depends on 𝒲 or B. Let θ_W be the centre of W, and c_Q the centre of an arc Q. (T itself will be regarded as an arc of length 2π with a centre c_T.) Let

  D_W(x) = |W| + |x − θ_W|,  D(Q,W) = |W| + |Q| + |c_Q − θ_W|,  m(Q) = |Q| Σ_{W∈𝒲} |W|² D(Q,W)^{−3}.

We have

  m(Q) ≤ 8.  (2.3)

Indeed |W| ≤ D(Q,W), and D(Q,W) ≥ ½(|Q| + |θ − c_Q|) for θ ∈ W. So m(Q) ≤ |Q| Σ_W |W| D(Q,W)^{−2} ≤ 4|Q| ∫_T (|Q| + |θ − c_Q|)^{−2} dθ ≤ 8.

**Lemma 1.** For each W ∈ 𝒲 there is a continuous function k_W: T → (0,∞) such that
(a) k_W(x) ≍ D_W(x)^{−2} for x ∈ T;
(b) if I is an arc, |I| ≤ π, and D_W ≥ d > 0 on I, then |k_W(x) − k_W(y)| ≤ C d^{−3}|I| for x, y ∈ I;
(c) |W|² |∫ k_W dσ| ≤ C(|ν|(W) + |μ|(W)).

*Proof.* Let W = (s, s + |W|), and v_W(θ) = |W| ψ((θ − s)/|W|), where ψ ∈ C^∞(R) is fixed, ψ ≥ 0, ∫ψ = 1, supp ψ ⊂ [¼,¾]. So |v_W'| ≤ C and ∫v_W = |W|². Let R_W = R_{v_W}. For x ∉ W and θ ∈ supp v_W we have |x − θ| ≥ |W|/4 and
D_W(x) ≤ |W| + |x − θ| + |W|/4 ≤ 6|x − θ|, and |x − θ| ≤ D_W(x). So (0.1) gives R_W(x) ≍ |W|²D_W(x)^{−2} and |R_W'(x)| ≤ C|W|²D_W(x)^{−3} for x ∉ W. Let k_W = |W|^{−2}R_W on T∖W, and let k_W be affine on cl W. As |W| ≤ D_W ≤ 3|W|/2 on cl W, we get (a), and
the slope of k_W is at most C D_W^{−3} everywhere. This gives (b). For (c), ∫R_W dσ = ∫v_W' dν by (1.3), and this is at most C|ν|(W). The measure λ is carried by E, so |σ|(W) = |μ|(W). On W we have |R_W| ≤ C (paper, `lem:test`; this follows from |v_W'| ≤ C, |v_W''| ≤ C/|W| and v_W' = 0 off W) and |W|²k_W ≤ C. Hence
| |W|²∫k_W dσ − ∫R_W dσ | = |∫_W (|W|²k_W − R_W) dσ| ≤ C|μ|(W). ∎

## 3. Dyadic grids

**3.1. Definitions.** For ω ∈ [0,2π) and j ≥ 0 let 𝒟_j = 𝒟_j(ω) be the set of the 2^j arcs [ω + 2πk2^{−j}, ω + 2π(k+1)2^{−j}), 0 ≤ k < 2^j, and 𝒟 = ∪_j 𝒟_j. So 𝒟_0 = {T}, with c_T = ω + π. The letters Q, Q', Q*, R, … denote elements of 𝒟. If Q ∈ 𝒟_j, we write
gen(Q) = j. For i ≤ gen(Q) let Q^{(i)} be the arc of generation gen(Q) − i that contains Q, and Q^{(i)} = T for i > gen(Q). Let

  X = Σ_{Q∈𝒟} m(Q)|σ(Q)|.

This is finite, because m(Q) ≤ |Q| Σ_{W∈𝒲} |W|^{−1}. For i ≥ 1 let Ca_i(Q*) = Σ |σ(Q)| − |σ(Q*)|, where the sum is over all Q ⊂ Q* with gen(Q) = gen(Q*) + i. Clearly Ca_i(Q*) ≥ 0.

**Lemma 2.** For every i ≥ 1

  Σ_{Q*} Ca_i(Q*) ≤ i‖σ‖,  Σ_{gen(Q)≥i} m(Q^{(i)})|σ(Q)| ≤ X + 8i‖σ‖.

*Proof.* Let Ψ_j = Σ_{Q∈𝒟_j}|σ(Q)| ≤ ‖σ‖. The sum of Ca_i(Q*) over gen(Q*) ≤ n is Σ_{j≤n}(Ψ_{j+i} − Ψ_j) ≤ Σ_{n<j≤n+i} Ψ_j ≤ i‖σ‖. The second sum is Σ_{Q*} m(Q*)(|σ(Q*)| + Ca_i(Q*)). Use (2.3). ∎

**Lemma 3.** For every grid 𝒟 and W ∈ 𝒲 there are numbers a_Q(W), Q ∈ 𝒟, with a_Q(W) ≍ |Q|D(Q,W)^{−3} and k_W(x) = Σ_{Q∋x} a_Q(W) for all x ∈ T. Hence ∫ k_W dσ = Σ_Q a_Q(W)σ(Q).

*Proof.* Let q_Q = |Q|D(Q,W)^{−3}. If x ∈ Q, then |x − c_Q| ≤ |Q|/2, so D(Q,W) ≥ max(|Q|, D_W(x)). Therefore Σ_{Q∋x} q_Q ≤ Σ_{Q∋x} min(|Q|D_W(x)^{−3}, |Q|^{−2}) ≤ C D_W(x)^{−2}, and by Lemma 1(a) there is an absolute constant c_1 > 0 with c_1Σ_{Q∋x}q_Q ≤ ½k_W(x). Let
f(x) = k_W(x) − c_1Σ_{Q∋x}q_Q ≥ ½k_W(x) > 0, i_Q = inf_Q f, and

  a_T = c_1q_T + i_T,  a_Q = c_1q_Q + (i_Q − i_{Q^{(1)}}) for Q ≠ T.

As i_Q ≥ i_{Q^{(1)}}, all a_Q are at least c_1q_Q. *Upper bound, case D(Q,W) ≤ 8|Q|.* Q contains a point x with |x − θ_W| ≥ |Q|/4. So i_Q ≤ k_W(x) ≤ C|Q|^{−2} ≤ Cq_Q. *Case D := D(Q,W) > 8|Q|.* As D(T,W) < 4π, Q ≠ T; also |Q| < D/8 < π/2. For x ∈ Q^{(1)} we have
|x − c_Q| ≤ 3|Q|/2, so D ≤ D_W(x) + 5|Q|/2 and D_W(x) ≥ D/2. By Lemma 1(b) the oscillation of k_W on Q^{(1)} is at most Cq_Q. The arcs Q' ⊇ Q^{(1)} contribute the same number to Σ_{Q'∋x}q_{Q'} for all x ∈ Q^{(1)}, and the arcs Q' ⊊ Q^{(1)} with x ∈ Q' contribute at most
Σ_{l≥0} 2^{−l}|Q|(D/2)^{−3} = 16q_Q. So the oscillation of f on Q^{(1)} is at most Cq_Q, and i_Q − i_{Q^{(1)}} ≤ Cq_Q.
*Representation.* Let x ∈ Q_n ∈ 𝒟_n for n ≥ 0. Then Σ_{j≤n}a_{Q_j} = c_1Σ_{j≤n}q_{Q_j} + i_{Q_n}. For large n the second case applies to Q_n, so |i_{Q_n} − f(x)| ≤ Cq_{Q_n} → 0. In the limit Σ_{Q∋x}a_Q = c_1Σ_{Q∋x}q_Q + f(x) = k_W(x). The last statement follows from
Fubini's theorem, since Σ_Q a_Q|σ|(Q) = ∫k_W d|σ| < ∞. ∎

For W ∈ 𝒲 let **V(W) = Σ_Q a_Q(W)|σ(Q)|**. By Lemma 3 and the definition of m

  cX ≤ Σ_{W∈𝒲} |W|²V(W) ≤ CX.  (3.1)

**Lemma 4.** For every grid ‖λ‖ ≤ ‖μ‖ + Cδ_1^{−1}X.

*Proof.* Let ϰ(t) = 1/(2 sin²(t/2)) for 0 < t ≤ π, so κ_x'(θ) = ϰ(|x − θ|). This function is decreasing, ϰ(π) = ½, and |ϰ'(t)| ≤ Ct^{−3}. For θ ∈ G let

  t_Q(θ) = max(|c_Q − θ|, dist(θ,E), min(|Q|,π)),  K_Q(θ) = dist(θ,E) ϰ(t_Q(θ)),  K_x(θ) = dist(θ,E) ϰ(max(|x − θ|, dist(θ,E))) (x ∈ T).

These are elements of L¹(G). For b ∈ E we have |b − θ| ≥ dist(θ,E), so K_b = f_b on G. Since t_T(θ) = π, K_T(θ) = dist(θ,E)/2. So by (2.2) the distances in L¹(G) between two different points K_b, K_{b'} (b, b' ∈ B), and between K_b and K_T, are at least 2δ_1. For u ∈ L¹(G) let

  𝒰(u) = Σ_{b∈B} ε_b (1 − ‖u − K_b‖/δ_1)_+,  ε_b = sign λ_b.

At most one term is not 0, so |𝒰| ≤ 1. Moreover 𝒰(K_b) = ε_b, 𝒰(K_T) = 0, and 𝒰 is Lipschitz with constant 1/δ_1: this is clear for two points in the same ball {‖u − K_b‖ < δ_1} or if one of them is in no ball; for u, u' in the balls around K_b and K_{b'}, b ≠ b', we have
|𝒰(u) − 𝒰(u')| ≤ 2 − (‖u − K_b‖ + ‖u' − K_{b'}‖)/δ_1 ≤ 2 − (2δ_1 − ‖u − u'‖)/δ_1 = ‖u − u'‖/δ_1.

Let U(Q) = 𝒰(K_Q) and U_0(x) = 𝒰(K_x). As dist(G,E) > 0, ϰ is Lipschitz on the set of values that occur, so U(Q) − U_0(x) → 0 for x ∈ Q, |Q| → 0, uniformly in x. Hence, with summation by parts over the generations,

  ∫U_0 dσ = lim_n Σ_{Q∈𝒟_n} U(Q)σ(Q) = U(T)σ(T) + Σ_{Q≠T} (U(Q) − U(Q^{(1)}))σ(Q),  U(T) = 0.  (3.2)

Let Q ≠ T, so |Q| ≤ π. We have |t_Q − t_{Q^{(1)}}| ≤ |Q|, and t_{Q^{(1)}} ≥ ½t_Q: this is clear if t_Q is dist(θ,E) or |Q|, and if t_Q = |c_Q − θ| ≥ |Q|, then t_{Q^{(1)}} ≥ |c_{Q^{(1)}} − θ| ≥ t_Q − |Q|/2. For θ ∈ W we have t_Q ≥ ⅓(|c_Q − θ| + dist(θ,E) + |Q|) ≥ D(Q,W)/6 by (2.1). So
|K_Q − K_{Q^{(1)}}| ≤ C|W||Q|D(Q,W)^{−3} on W, and |U(Q) − U(Q^{(1)})| ≤ δ_1^{−1}‖K_Q − K_{Q^{(1)}}‖ ≤ Cδ_1^{−1}m(Q). By (3.2) |∫U_0 dσ| ≤ Cδ_1^{−1}X. On the other hand ∫U_0 dσ = ∫U_0 dλ − ∫U_0 dμ ≥ ‖λ‖ − ‖μ‖. ∎

**3.2. Choice of the grid.** Let a, i_0 ≥ 1 and g ≥ 2 be integers, A = 2^a, γ = 2^{−g}. Let 𝓑 be the set of all Q with Q^{(i_0)} ≠ T and dist(c_Q, ∂Q^{(i_0)}) ≤ A|Q|, and

  Y = Σ_{Q∈𝓑} m(Q)|σ(Q)|,  Z = Σ_{Q≠T} m(Q)e(Q),  e(Q) = Σ (|Q'|/(γ|Q|)) |σ(Q')|,

where the last sum is over all Q' ⊂ Q with |Q'| ≤ 2γ|Q| and dist(c_{Q'}, ∂Q) ≤ 2γ|Q|.

**Lemma 5.** There is ω ∈ [0,2π) such that Y ≤ CA2^{−i_0}(X + ‖σ‖) and Z ≤ Cgγ(X + ‖σ‖).

*Proof.* Let **E** denote the mean value over ω ∈ [0,2π). All sums are sums of Borel functions of ω, and they are bounded for the given 𝒲 and σ. Fix j. Write ω = ω_0 + 2πl2^{−j} with 0 ≤ ω_0 < 2π2^{−j} and 0 ≤ l < 2^j. The set 𝒟_j depends only on ω_0. For i ≤ j and Q ∈ 𝒟_j let the *position*
of Q in Q^{(i)} be the number k ∈ {0,…,2^i − 1} of arcs of 𝒟_j in Q^{(i)} that lie before Q. For fixed ω_0 and a fixed arc Q ∈ 𝒟_j(ω_0) each position occurs for the same number of values l. So for every function F ≥ 0 of arcs and every 𝒦 ⊂ {0,…,2^i − 1}

  **E** Σ_{Q∈𝒟_j, position of Q in Q^{(i)} is in 𝒦} F(Q) = 2^{−i}·#𝒦·**E** Σ_{Q∈𝒟_j} F(Q).  (3.3)

If Q has the position k in Q^{(i)} ≠ T, then dist(c_Q, ∂Q^{(i)}) = min(k + ½, 2^i − k − ½)|Q|.

*Y.* At most 2A positions in Q^{(i_0)} give dist(c_Q, ∂Q^{(i_0)}) ≤ A|Q|. By (3.3) with F(Q) = m(Q)|σ(Q)|, summed over j, **E**Y ≤ 2A2^{−i_0}**E**X.

*Z.* We have Z = Σ_{Q'} |σ(Q')| Σ_i (2^{−i}/γ) m(Q'^{(i)}), where the inner sum is over those i with Q'^{(i)} ≠ T, 2^{−i} ≤ 2γ and dist(c_{Q'}, ∂Q'^{(i)}) ≤ 2γ2^i|Q'|. For given i with 2γ2^i ≥ 1 the last condition holds for at most 8γ2^i positions. Moreover
|c_{Q'} − c_{Q'^{(i)}}| ≤ 2^i|Q'|/2, so m(Q'^{(i)}) ≍ m_i(Q') := 2^i|Q'| Σ_W |W|²(|W| + 2^i|Q'| + |c_{Q'} − θ_W|)^{−3}, and m_i(Q') depends only on the arc Q'. So (3.3) and Lemma 2 give

  **E**Z ≤ C Σ_{i≥g−1} (2^{−i}/γ)·8γ·**E** Σ_{gen(Q')≥i} m(Q'^{(i)})|σ(Q')| ≤ C Σ_{i≥g−1} 2^{−i} **E**(X + 8i‖σ‖) ≤ Cgγ **E**(X + ‖σ‖).

So **E**[Y/(A2^{−i_0}) + Z/(gγ)] ≤ C_0 **E**(X + ‖σ‖) with an absolute constant C_0, and there is ω with Y/(A2^{−i_0}) + Z/(gγ) ≤ C_0(X + ‖σ‖). ∎

From now on 𝒟 is a grid as in Lemma 5, for parameters a, i_0, g that are chosen in Section 7.

## 4. Four classes of Whitney arcs

Let L_1 = 2^{l_1}, l_1 ≥ 1, be a further parameter, and L = AL_1. We divide the arcs W ∈ 𝒲 into four classes and estimate Σ|W|²V(W) over each class.

**Class I: |∫k_W dσ| ≥ ½V(W).** By Lemma 1(c) |W|²V(W) ≤ C(|ν|(W) + |μ|(W)). The arcs are pairwise disjoint, so

  Σ_{W∈I} |W|²V(W) ≤ C(‖μ‖ + ‖ν‖).  (4.1)

If W is not in class I, then V(W) > 0. Let x^± = max(±x,0). The numbers Σ_Q a_Qσ(Q)^+ and Σ_Q a_Qσ(Q)^− have the sum V(W), and their difference has absolute value less than ½V(W). So

  Σ_Q a_Q(W)σ(Q)^± > ¼V(W) for both signs.  (4.2)

For W ∈ 𝒲 let

* 𝓕(W) = {Q: A|Q| < D(Q,W)} ("far"), F(W) = Σ_{Q∈𝓕(W)} a_Q(W)|σ(Q)|;
* 𝓑(W) = {Q: A|Q| ≥ D(Q,W), W ⊄ Q^{(i_0)}} ("badly placed"), B(W) = Σ_{Q∈𝓑(W)} a_Q(W)|σ(Q)|;
* 𝒩(W) = {Q: A|Q| ≥ D(Q,W), D(Q,W) ≤ L|W|} ("near"), N(W) = Σ_{Q∈𝒩(W)} a_Q(W)|σ(Q)|;
* 𝒢(W) = {Q: A|Q| ≥ D(Q,W), D(Q,W) > L|W|, W ⊂ Q^{(i_0)}}.

Each Q ∈ 𝒟 belongs to at least one of these four sets.

**Class II: W ∉ I and F(W) + B(W) ≥ V(W)/32.**

**Lemma 6.** Σ_{W∈II} |W|²V(W) ≤ C(a/A + A2^{−i_0})(X + ‖σ‖).

*Proof.* We show Σ_{W∈𝒲}|W|²F(W) ≤ (C/A)(X + a‖σ‖) and Σ_{W∈𝒲}|W|²B(W) ≤ CY; then use Lemma 5.

*F.* Let Q ∈ 𝓕(W). Then gen(Q) ≥ a. Indeed D(Q,W) ≤ |W| + |Q| + π ≤ 7π/2; if gen(Q) < a, then A|Q| = 2^a·2π·2^{−gen(Q)} ≥ 4π > D(Q,W). So Q' = Q^{(a)} has the length A|Q| < D(Q,W), and |c_{Q'} − c_Q| ≤ A|Q|/2. Hence D(Q',W) ≤ D(Q,W) + 3A|Q|/2 ≤ (5/2)D(Q,W), and
a_Q(W) ≤ C|Q|D(Q,W)^{−3} ≤ (C/A)|Q^{(a)}|D(Q^{(a)},W)^{−3}. We multiply by |W|²|σ(Q)| and sum over W and Q: by Lemma 2 Σ_W|W|²F(W) ≤ (C/A) Σ_{gen(Q)≥a} m(Q^{(a)})|σ(Q)| ≤ (C/A)(X + 8a‖σ‖).

*B.* Let Q ∈ 𝓑(W). Then Q^{(i_0)} ≠ T, and there is p ∈ W∖Q^{(i_0)}. We have |p − c_Q| ≤ |c_Q − θ_W| + |W|/2 ≤ D(Q,W) ≤ A|Q|, and the shorter arc between c_Q and p meets ∂Q^{(i_0)}. So Q belongs to the set 𝓑 of Section 3.2. Hence Σ_W|W|²B(W) ≤ C Σ_{Q∈𝓑} m(Q)|σ(Q)| = CY. ∎

**Class III (heavy arcs): W ∉ I ∪ II and N(W) ≥ V(W)/32.** See Section 6.

**Class IV (light arcs): W ∉ I ∪ II and N(W) < V(W)/32.** By (4.2) such an arc satisfies

  Σ_{Q∈𝒢(W)} a_Q(W)σ(Q)^± ≥ V(W)/4 − V(W)/32 − V(W)/32 ≥ V(W)/8 for both signs.  (4.3)

## 5. Light arcs

**Lemma 7.** Σ_{W∈IV} |W|²V(W) ≤ C(i_0)L_1^{−1}‖σ‖.

*Proof.* For W ∈ 𝒲 let 𝒞(W) = {R ∈ 𝒟: W ⊂ R, |R| > L_1|W|}. If R ∈ 𝒞(W) and R ≠ T, then R^{(1)} ∈ 𝒞(W). So, if 𝒞(W) is not empty, 𝒞(W) = {Q_0 ⊊ Q_1 ⊊ … ⊊ Q_n = T} with |Q_l| = 2^l|Q_0|. In particular

  |W| < 2^{−l}|Q_l|/L_1.  (5.1)

**5.1. From 𝒢(W) to 𝒞(W).** Let W ∈ IV, Q ∈ 𝒢(W) and Q* = Q^{(i_0)}. Then |Q*| ≥ |Q| ≥ D(Q,W)/A > L_1|W| and W ⊂ Q*, so Q* ∈ 𝒞(W). Moreover a_Q(W) ≤ C|Q|D(Q,W)^{−3} ≤ C|Q|^{−2} ≤ C4^{i_0}|Q*|^{−2}. For i ≥ 1 and every Q*

  Σ_{Q⊂Q*, gen(Q)=gen(Q*)+i} σ(Q)^± = ½(|σ(Q*)| + Ca_i(Q*)) ± ½σ(Q*) = σ(Q*)^± + ½Ca_i(Q*).

If Q* ≠ T, then Q^{(i_0)} = Q* means that Q ⊂ Q* and gen(Q) = gen(Q*) + i_0; if Q* = T, it means that gen(Q) ≤ i_0. As Ca_i(T) does not decrease when i increases, in both cases the sum of σ(Q)^± over all Q with Q^{(i_0)} = Q* is at most (i_0 + 1)(σ(Q*)^± + Ca_{i_0}(Q*)). So (4.3) gives

  V(W) ≤ C_1 Σ_{R∈𝒞(W)} |R|^{−2}(σ(R)^± + Ca_{i_0}(R)) for both signs,  C_1 = C_1(i_0).  (5.2)

For fixed R ∈ 𝒟 the arcs W with R ∈ 𝒞(W) are disjoint subsets of R with |W| < |R|/L_1. So

  Σ_{W: R∈𝒞(W)} |W|² ≤ |R|²/L_1.  (5.3)

*Subclass IVa: C_1Σ_{R∈𝒞(W)}|R|^{−2}Ca_{i_0}(R) ≥ ½V(W).* By (5.3) and Lemma 2 Σ_{W∈IVa}|W|²V(W) ≤ 2C_1L_1^{−1}Σ_R Ca_{i_0}(R) ≤ 2C_1i_0L_1^{−1}‖σ‖.

**5.2. The other light arcs.** Let W ∈ IV∖IVa and S^±(W) = Σ_{R∈𝒞(W)}|R|^{−2}σ(R)^±. By (5.2)

  V(W) ≤ 2C_1S^±(W) for both signs.  (5.4)

For R ∈ 𝒞(W) we have |W| ≤ |R| and |c_R − θ_W| ≤ |R|/2, so D(R,W) ≤ 3|R| and |R|^{−2} ≤ C_2a_R(W) with an absolute constant C_2. Hence

  Σ_{R∈𝒞(W)} |R|^{−2}|σ(R)| ≤ C_2V(W)  (this holds for every W ∈ 𝒲).  (5.5)

Let 𝒞(W) = {Q_0 ⊊ … ⊊ Q_n = T}, and let i_± be the least index i with Σ_{l≤i}|Q_l|^{−2}σ(Q_l)^± ≥ ½S^±(W). As S^±(W) > 0, we have σ(Q_{i_+}) > 0 and σ(Q_{i_−}) < 0. So i_+ ≠ i_−. If i_+ < i_−, we say that W is of type +, otherwise of type −. We estimate the sum over the
arcs of type +; for type − replace σ by −σ in what follows ((5.4), (5.5), 𝒞(W) and the final bound are not changed by this).

Let W be of type + and c_0 = ½(1 − 2^{−1/4}), so that Σ_{l≥0}c_02^{−l/4} = ½. There is l ≤ i_+ with |Q_l|^{−2}σ(Q_l)^+ ≥ c_02^{−l/4}S^+(W), since otherwise Σ_{l≤i_+}|Q_l|^{−2}σ(Q_l)^+ < ½S^+(W). Let s(W) be the least such l, and R(W) = Q_{s(W)}. By (5.4)

  V(W) ≤ C_3 2^{s/4}|R|^{−2}σ(R), where s = s(W), R = R(W), C_3 = 2C_1/c_0.  (5.6)

Let 𝓡_s be the set of all R(W), where W is of type + with s(W) = s. This is a finite set, and σ(R) > 0 for R ∈ 𝓡_s. For R ∈ 𝓡_s the arcs W with R(W) = R and s(W) = s are disjoint subsets of R with |W| < 2^{−s}|R|/L_1 by (5.1), so the sum of |W|² over them is at most 2^{−s}|R|²/L_1. By (5.6)

  Σ_{W of type +} |W|²V(W) ≤ C_3L_1^{−1} Σ_{s≥0} 2^{−3s/4} Σ_{R∈𝓡_s} σ(R).  (5.7)

**5.3. Growth.** *Let R ⊊ R' be in 𝓡_s, and σ(Q) > 0 for all Q ∈ 𝒟 with R ⊂ Q ⊂ R'. Then σ(R) ≤ C_42^{s/4}(|R|/|R'|)²σ(R'), C_4 = C_4(i_0).*

Let W, W' be arcs of type + with R(W) = R, R(W') = R', s(W) = s(W') = s, and 𝒞(W) = {Q_0 ⊊ … ⊊ Q_n}. So R = Q_s, and s ≤ i_+ < i_−, where i_± belong to W. The arc Q_{i_−} contains R strictly and σ(Q_{i_−}) < 0. As R' and Q_{i_−} contain R, one of them contains the other, and by the assumption Q_{i_−} is not contained in R'. So
Q_{i_−} ⊋ R', and all Q_l with l ≥ i_− contain R' ∈ 𝒞(W'); hence they belong to 𝒞(W'). By the definition of i_− the indices l < i_− contribute less than ½S^−(W) to S^−(W). So with (5.4), (5.5) for W' and (5.6) for W'

  V(W) ≤ 2C_1S^−(W) ≤ 4C_1 Σ_{l≥i_−}|Q_l|^{−2}σ(Q_l)^− ≤ 4C_1C_2V(W') ≤ 4C_1C_2C_32^{s/4}|R'|^{−2}σ(R').

On the other hand |R|^{−2}σ(R) ≤ C_2V(W) by (5.5), because R ∈ 𝒞(W). This proves the claim.

**5.4. Tops.** For R ∈ 𝓡_s let t(R) be the largest R' ∈ 𝓡_s such that R ⊂ R' and σ(Q) > 0 for all Q ∈ 𝒟 with R ⊂ Q ⊂ R'. Let 𝒯 = {t(R): R ∈ 𝓡_s}. For R_0 ∈ 𝒯 there are at most 2^n arcs R ⊂ R_0 of generation gen(R_0) + n, so by 5.3

  Σ_{R: t(R)=R_0} σ(R) ≤ σ(R_0) + Σ_{n≥1} 2^n·C_42^{s/4}4^{−n}σ(R_0) = (1 + C_42^{s/4})σ(R_0).  (5.8)

*We claim that Σ_{R∈𝒯}σ(R) ≤ ‖σ‖.* Let R_1 ⊊ R_2 be in 𝒯, R_1 = t(R). Then there is Q ∈ 𝒟 with R_1 ⊊ Q ⊊ R_2 and σ(Q) ≤ 0; otherwise σ > 0 on all dyadic arcs between R and R_2, and t(R) would contain R_2. For R ∈ 𝒯 let Q_1(R), Q_2(R), … be the maximal elements of the set of all Q ∈ 𝒟 with Q ⊊ R, σ(Q) ≤ 0 that contain an
element of 𝒯. They are pairwise disjoint, and their number is finite because 𝒯 is finite. Let H(R) = R∖∪_kQ_k(R). Then σ(R) = σ(H(R)) + Σ_kσ(Q_k(R)) ≤ σ(H(R)) ≤ |σ|(H(R)). The sets H(R), R ∈ 𝒯, are pairwise disjoint: this is clear for disjoint arcs R, and if R_1 ⊊ R_2 are in 𝒯, then R_1 is contained in some Q_k(R_2) by what we just
proved. So Σ_{R∈𝒯}σ(R) ≤ ‖σ‖.

With (5.8) we get Σ_{R∈𝓡_s}σ(R) ≤ (1 + C_42^{s/4})‖σ‖. As Σ_s 2^{−3s/4}(1 + C_42^{s/4}) < ∞, (5.7) shows that the arcs of type + contribute at most C(i_0)L_1^{−1}‖σ‖. The same holds for type −. Together with IVa this proves the lemma. ∎

## 6. Heavy arcs

**6.1. Smooth cut-off functions.** Fix Λ = Λ_γ ∈ C_c^∞(R) with 0 ≤ Λ ≤ 1, Λ = 0 outside [0,1], Λ = 1 on [γ,1−γ] and |Λ'| ≤ 2/γ. For Q ≠ T, Q = [x_Q, x_Q + |Q|), let φ_Q(x_Q + t) = Λ(t/|Q|) for 0 ≤ t ≤ |Q| and φ_Q = 0 on T∖Q. Let φ_T = 1. Then φ_Q ∈ C^∞(T).

**Lemma 8.** |σ(Q) − ∫φ_Q dσ| ≤ e(Q) for Q ≠ T, with e(Q) as in Section 3.2.

*Proof.* Let χ = 1 − φ_Q on Q. For x ∈ Q and Q' ∋ x, |Q'| → 0, we have χ(c_{Q'}) → χ(x) uniformly. Since χ(c_Q) = 0 (γ ≤ ¼), summation by parts over the generations gives

  σ(Q) − ∫φ_Q dσ = ∫_Q χ dσ = Σ_{Q'⊊Q} (χ(c_{Q'}) − χ(c_{Q'^{(1)}}))σ(Q').

As |c_{Q'} − c_{Q'^{(1)}}| = |Q'|/2, the difference is at most |Q'|/(γ|Q|) in absolute value. If it is not 0, then one of the two points c_{Q'}, c_{Q'^{(1)}} has distance less than γ|Q| to ∂Q. The distances of these points to ∂Q are at least |Q'|/2. So |Q'| < 2γ|Q| in both cases. In the first case dist(c_{Q'},∂Q) < γ|Q|. In the second case even
|Q'| = |Q'^{(1)}|/2 < γ|Q|, and dist(c_{Q'},∂Q) < γ|Q| + |Q'|/2 < 2γ|Q|. So all Q' with nonzero difference occur in the sum e(Q). ∎

**6.2. The main lemma.** For an arc W let 𝒱(W) be the set of all real v ∈ C^∞(T) with supp v ⊂ W (compact support in the open arc), |v'| ≤ 1 and |v''| ≤ |W|^{−1}.

**Lemma 9.** Let c_* > 0. There is ε_1 = ε_1(A, L, γ, c_*) > 0 with the following property. Let 𝒟 = 𝒟(ω) for some ω, let W ⊂ T be an open arc with |W| ≤ π/2 and centre θ_W, let σ be a real measure on T, and

  V_0 = Σ_{Q∈𝒟} |Q|D(Q,W)^{−3}|σ(Q)|.

If V_0 > 0 and Σ_{Q∈𝒩(W)} |Q|D(Q,W)^{−3}|∫φ_Q dσ| ≥ c_*V_0, then

  |σ|(W) + sup_{v∈𝒱(W)} |∫R_v dσ| ≥ ε_1|W|²V_0.

The proof is in 6.3. We first draw the conclusion.

**Lemma 10.** Σ_{W∈III} |W|²V(W) ≤ Cgγ(X + ‖σ‖) + C(A,L,γ)(‖μ‖ + ‖ν‖).

*Proof.* For W ∈ III let Err(W) = Σ_{Q∈𝒩(W), Q≠T} a_Q(W)e(Q). By Lemma 5

  Σ_{W∈𝒲} |W|²Err(W) ≤ C Σ_{Q≠T} m(Q)e(Q) = CZ ≤ Cgγ(X + ‖σ‖).

So the arcs W ∈ III with Err(W) ≥ V(W)/64 contribute at most 64Cgγ(X + ‖σ‖). Let W ∈ III and Err(W) < V(W)/64. By Lemma 8

  Σ_{Q∈𝒩(W)} a_Q(W)|∫φ_Q dσ| ≥ N(W) − Err(W) ≥ V(W)/64.

Since a_Q(W) ≍ |Q|D(Q,W)^{−3}, the assumption of Lemma 9 holds with an absolute constant c_*, and V(W) ≤ CV_0. For v ∈ 𝒱(W) we have |∫R_v dσ| = |∫v' dν| ≤ |ν|(W) by (1.3), and |σ|(W) = |μ|(W). So |W|²V(W) ≤ Cε_1^{−1}(|μ|(W) + |ν|(W)). Sum over the disjoint arcs W. ∎

**6.3. Proof of Lemma 9.** Suppose that the lemma is false for some A, L, γ, c_*. Then there are ω_n, W_n, σ_n (n = 1, 2, …) that satisfy the assumptions, such that with w_n = |W_n|

  w_n²V_0(n) = 1,  |σ_n|(W_n) + sup_{v∈𝒱(W_n)}|∫R_v dσ_n| → 0.  (6.1)

By a rotation we may assume θ_{W_n} = 0. We identify T with (−π,π], so W_n = (−w_n/2, w_n/2) and D_{W_n}(x) = w_n + |x|. We may assume that w_n → w ∈ [0,π/2].

*Step 1 (a bound).* *There is an absolute constant C such that |∫f dσ_n| ≤ C for every n and every f ∈ C(T) with the following two properties: |f(x)| ≤ w_n²D_{W_n}(x)^{−2} for x ∈ T; and |f(x) − f(y)| ≤ w_n²d^{−3}|I| whenever x, y belong to an arc I on which D_{W_n} ≥ d > 0.* (The second property holds if f is Lipschitz and |f'| ≤ w_n²D_{W_n}^{−3} almost everywhere.)

We omit the index n. For Q ∈ 𝒟 let y_Q be a point of cl Q with maximal distance from 0. This distance is at least |Q|/4 and at least |c_Q|. So D_W(y_Q) ≥ D(Q,W)/8, and |f(y_Q)| ≤ 64w²D(Q,W)^{−2}. Summation by parts gives

  ∫f dσ = f(y_T)σ(T) + Σ_{Q≠T} (f(y_Q) − f(y_{Q^{(1)}}))σ(Q).

Since D(T,W) ≤ 4π = 2|T|, |f(y_T)| ≤ Cw²|T|D(T,W)^{−3}. Let Q ≠ T. If D(Q,W) ≤ 8|Q|, then D(Q^{(1)},W) ≥ D(Q,W), because |Q^{(1)}| − |Q| = |Q| ≥ |c_Q − c_{Q^{(1)}}|; so |f(y_Q) − f(y_{Q^{(1)}})| ≤ 128w²D(Q,W)^{−2} ≤ Cw²|Q|D(Q,W)^{−3}. If D(Q,W) > 8|Q|, then D_W ≥ D(Q,W)/2 on Q^{(1)}, as in the proof of Lemma 3, and
|f(y_Q) − f(y_{Q^{(1)}})| ≤ Cw²|Q|D(Q,W)^{−3} by the assumption on f. So |∫f dσ| ≤ Cw²V_0 = C.

*Step 2 (the arcs that see σ_n).* The set 𝒩(W_n) has at most N(A,L) elements, since Q ∈ 𝒩(W_n) implies w_n/A ≤ |Q| ≤ Lw_n and |c_Q| ≤ Lw_n. As |Q|D(Q,W_n)^{−3} ≤ D(Q,W_n)^{−2} ≤ w_n^{−2}, the assumption of the lemma and (6.1) give an arc P_n ∈ 𝒩(W_n) with

  |∫φ_{P_n} dσ_n| ≥ c_*/N(A,L).  (6.2)

*Step 3 (the case w = 0).* Let C_c^1 be the space of real C¹ functions with compact support on R. For G ∈ C_c^1 and large n let ⟨τ_n,G⟩ = ∫G(x/w_n)dσ_n(x) (the integrand is extended by 0 to T). By Step 1

  |⟨τ_n,G⟩| ≤ C‖G‖_*,  ‖G‖_* = sup_t max((1+|t|)²|G(t)|, (1+|t|)³|G'(t)|).  (6.3)

So for each M the functionals τ_n, n ≥ n(M), are uniformly bounded on the separable space of all G ∈ C_c^1 with support in [−M,M] with the C¹ norm. After passing to a subsequence, ⟨τ_n,G⟩ converges to a limit ⟨τ,G⟩ for all G ∈ C_c^1, and (6.3) holds for τ. Let 𝒳 be the space of all G ∈ C¹(R) with (1+|t|)²|G(t)| + (1+|t|)³|G'(t)| → 0 for |t| → ∞, with
the norm ‖·‖_*. C_c^1 is dense in 𝒳: if Θ ∈ C_c^∞(R) is 1 on [−1,1] and Θ_M(t) = Θ(t/M), then ‖(1−Θ_M)G‖_* → 0 for G ∈ 𝒳. So τ extends to a continuous functional on 𝒳, and also to complex functions. We have the following consequence of Step 1.

(6.4) *Let f_n ∈ C¹(T) and G_n(t) = f_n(w_nt), |t| ≤ π/w_n. Suppose that |G_n(t)| ≤ K(1+|t|)^{−3}, |G_n'(t)| ≤ K(1+|t|)^{−4} for |t| ≤ π/w_n with K independent of n, and G_n → G in C¹([−M,M]) for all M. Then G ∈ 𝒳 and ∫f_n dσ_n → ⟨τ,G⟩.*

Indeed ∫f_n(x)Θ_M(x/w_n)dσ_n(x) → ⟨τ,GΘ_M⟩ for fixed M as n → ∞, because G_nΘ_M → GΘ_M in C¹. By Step 1 |∫f_n(x)(1 − Θ_M(x/w_n))dσ_n(x)| ≤ CK/M, and ⟨τ,GΘ_M⟩ → ⟨τ,G⟩ as M → ∞.

(i) *τ vanishes on W_0 = (−½,½)*, that is, ⟨τ,G⟩ = 0 for G ∈ C_c^1 with supp G ⊂ W_0: |⟨τ_n,G⟩| ≤ max|G|·|σ_n|(W_n) → 0.

(ii) Let η ∈ C_c^∞(W_0) be real, u_n(x) = w_n²η(x/w_n) and v_n = u_n'. Then v_n ∈ C^∞(T), supp v_n ⊂ W_n, v_n'(x) = η''(x/w_n) and v_n''(x) = w_n^{−1}η'''(x/w_n). So c_ηv_n ∈ 𝒱(W_n) for some c_η > 0 that does not depend on n, and ∫R_{v_n}dσ_n → 0 by (6.1). For w_n ≤ |x| ≤ π we integrate by parts in (0.1):

  R_{v_n}(x) = (1/4π)∫u_n'(θ) sin^{−2}((x−θ)/2)dθ = −(1/4π)∫u_n(θ) cos((x−θ)/2) sin^{−3}((x−θ)/2)dθ.

So |R_{v_n}(x)| ≤ C_ηw_n³|x|^{−3} and |R_{v_n}'(x)| ≤ C_ηw_n³|x|^{−4}. For |x| ≤ Mw_n, where M is fixed and n is large, write cot(y/2) = 2/y + k(y), where k is real analytic on (−2π,2π). Then R_{v_n} = −(u_n'')~ gives with x = w_nt

  R_{v_n}(w_nt) = −(1/π) p.v.∫η''(s)(t−s)^{−1}ds − (1/2π)∫u_n(θ)k''(w_nt−θ)dθ → G(t) := −(1/π) p.v.∫η''(s)(t−s)^{−1}ds

in C¹([−M,M]). So (6.4) applies to f_n = R_{v_n} and gives ⟨τ,G⟩ = 0. For t ∉ supp η we have G(t) = −(2/π)∫η(s)(t−s)^{−3}ds.

(iii) *τ = 0.* For z ∈ C∖R let P(z) = ⟨τ,(t−z)^{−3}⟩. Let 0 < α < ½, and let χ_0 ∈ C^∞(R) be such that χ_0 = 0 on [−α,α] and χ_0 = 1 outside a compact subset of W_0. By (i) P(z) = ⟨τ,χ_0(t)(t−z)^{−3}⟩. The right side is an analytic function of z in C∖{t ∈ R: |t| ≥ α}, since z ↦ χ_0(t)(t−z)^{−3} is an analytic function with values in the space 𝒳. For
η ∈ C_c^∞((−α,α)) we get from (i) and (ii)

  0 = ⟨τ,χ_0G⟩ = −(2/π)∫η(s)⟨τ,χ_0(t)(t−s)^{−3}⟩ds

(the integral over s is the integral of a continuous 𝒳-valued function). So this analytic function vanishes on (−α,α), hence on the connected set C∖{t ∈ R: |t| ≥ α}, and P = 0 on C∖R. Let F ∈ C_c^∞(R) and let p_y(t) = y/(π(t²+y²)), y > 0. As p_y(t−s) = (1/2πi)[(s−t−iy)^{−1} − (s−t+iy)^{−1}], two integrations by parts give

  (p_y*F'')(t) = (1/πi)∫F(s)[(s−t−iy)^{−3} − (s−t+iy)^{−3}]ds = −(1/πi)∫F(s)[(t−(s−iy))^{−3} − (t−(s+iy))^{−3}]ds.

So ⟨τ,p_y*F''⟩ = −(1/πi)∫F(s)[P(s−iy) − P(s+iy)]ds = 0. As y → 0, p_y*F'' → F'' in 𝒳: the convergence in C¹ on compact sets is clear, and outside a neighbourhood of supp F we have |(p_y*F'')(t)| ≤ C_Fy|t|^{−4}, |(p_y*F'')'(t)| ≤ C_Fy|t|^{−5}. Hence ⟨τ,F''⟩ = 0 for all F ∈ C_c^∞(R), so the distribution τ is an affine function. It is 0 on W_0.
So τ = 0 on C_c^∞(R), and by (6.3) and density on C_c^1.

(iv) *Contradiction.* For large n the arc P_n in (6.2) is not T, since |P_n| ≤ Lw_n. Let P_n = [w_nx_n, w_nx_n + w_nq_n) with q_n ∈ [1/A, L], |x_n| ≤ 2L. We may assume q_n → q > 0 and x_n → x_0. Then φ_{P_n}(w_nt) = Λ((t−x_n)/q_n) → Λ((t−x_0)/q) in C¹, with supports in a fixed compact set. So ∫φ_{P_n}dσ_n → ⟨τ,Λ((·−x_0)/q)⟩ = 0. This contradicts (6.2).

*Step 4 (the case w > 0).* For large n we have w_n ≥ w/2. As D_{W_n} ≤ 2π, Step 1 gives |∫f dσ_n| ≤ C(w)‖f‖_{C¹(T)} for f ∈ C¹(T). After passing to a subsequence, ∫f dσ_n → ⟨τ,f⟩ for all f ∈ C¹(T), where τ is a continuous functional on C¹(T). Let W_∞ = (−w/2,w/2). As in (i), ⟨τ,f⟩ = 0 if supp f ⊂ W_∞. If v ∈ C_c^∞(W_∞) is real, then for some c_v > 0
the function c_vv is in 𝒱(W_n) for all large n, so ⟨τ,R_v⟩ = 0 by (6.1). For z ∈ C, |z| ≠ 1, let P(z) = ⟨τ,e^{ix}(e^{ix}−z)^{−2}⟩. Let 0 < α < w/2, and let χ_0 ∈ C^∞(T) be 0 on [−α,α] and 1 outside a compact subset of W_∞. As in (iii), P extends to an analytic function on C∖{e^{ix}: α ≤ |x| ≤ π}, namely ⟨τ,χ_0(x)e^{ix}(e^{ix}−z)^{−2}⟩. Since
sin^{−2}((x−θ)/2) = −4e^{iθ}e^{ix}(e^{ix}−e^{iθ})^{−2}, we have for v ∈ C_c^∞((−α,α))

  0 = ⟨τ,R_v⟩ = ⟨τ,χ_0R_v⟩ = −(1/π)∫v(θ)e^{iθ}P(e^{iθ})dθ.

So P = 0 on an arc, hence P = 0. For |z| < 1 we have e^{ix}(e^{ix}−z)^{−2} = Σ_{k≥1}kz^{k−1}e^{−ikx} with convergence in C¹(T). So ⟨τ,e^{−ikx}⟩ = 0 for k ≥ 1, and, since τ is real, also for k ≤ −1. Therefore ⟨τ,f⟩ = c∫f dx for a constant c, and c = 0, because τ = 0 on W_∞. So τ = 0. The arcs P_n in (6.2) satisfy |P_n| ≥ w/(2A), and the functions φ_{P_n} are
either 1 or translates of Λ(·/|P_n|). A subsequence converges in C¹(T), so ∫φ_{P_n}dσ_n → 0 for this subsequence, in contradiction to (6.2). ∎

## 7. End of the proof of Theorem C

Every W ∈ 𝒲 is in exactly one of the classes I–IV. So (3.1), (4.1) and Lemmas 6, 7, 10 give

  X ≤ C_5{ (a/A + A2^{−i_0} + gγ)(X + ‖σ‖) + C(i_0)L_1^{−1}‖σ‖ + C(A,L,γ)(‖μ‖ + ‖ν‖) },  A = 2^a, γ = 2^{−g}, L = AL_1,  (7.1)

where C_5 is an absolute constant and ‖σ‖ ≤ 2‖λ‖. Let C_6 be the constant in Lemma 4, ‖λ‖ ≤ ‖μ‖ + C_6δ_1^{−1}X, and

  t = min(1/4, δ_1/(8C_6)).

Choose successively a with C_5a/A ≤ t/8, then i_0 with C_5A2^{−i_0} ≤ t/8, then L_1 with C_5C(i_0)/L_1 ≤ t/8, then g with C_5gγ ≤ t/8. These parameters, and hence C(A,L,γ), depend only on t, that is, only on δ_1. The grid of Lemma 5 is chosen for these a, i_0, g. Since X < ∞, (7.1) gives X ≤ (t/2)(X + ‖σ‖) + C(δ_1)(‖μ‖ + ‖ν‖), so

  X ≤ t‖σ‖ + 2C(δ_1)(‖μ‖ + ‖ν‖) ≤ 2t‖λ‖ + 2C(δ_1)(‖μ‖ + ‖ν‖).

By the choice of t and Lemma 4, ‖λ‖ ≤ ‖μ‖ + ¼‖λ‖ + C'(δ_1)(‖μ‖ + ‖ν‖). With (1.2) this is (1.1): ‖λ‖ ≤ C''(δ_1)‖r*λ‖. The constant depends neither on 𝒲 nor on B. By Section 1 E ∈ S_3. ∎

*Remark (what the proof gives).* For every closed null set E with E_* ≠ ∅ the lower bound ‖λ‖ ≤ C‖r*λ‖ holds for all real measures λ on E_*, with a constant that depends only on Δ(E) and on the number m_E of Section 2.

*Remark (known results that are contained in Theorem C).* If E_* is finite and |E| = 0, then Δ(E) > 0, because f_x ≠ f_y almost everywhere for x ≠ y. So Theorem C contains the theorem `thm:finite` of the paper ("E_* finite ⇒ E ∈ S_3"). It also contains its theorem `thm:onesided`(b): E'' = {o}, where o is an end point of a gap ℓ, and
E_* = {b_1, b_2, …} with limsup_k |b_{k+1} − o|/|b_k − o| < 1. Indeed there are q < 1 and, for each p_0 > 0, only finitely many pairs x ≠ y in E_* that do not satisfy (after exchange of x and y) p := |x − o| ≤ q|y − o| and p ≤ p_0. These finitely many pairs have D_E(x,y) > 0. For the other pairs let θ ∈ ℓ, u = |θ − o| ≤ p. As E_* ∩ ℓ = ∅, for small p_0
(depending on ℓ and q) we have dist(θ,E) = u, |x − θ| = p + u and |y − θ| ≥ min(p/q + u, |ℓ|/2) ≥ ½(1 + 1/q)(p + u). So the difference of the two kernels at θ is at least c(q)(p + u)^{−2}, and D_E(x,y) ≥ c(q)∫_0^p u(p + u)^{−2}du = c'(q) > 0.

## 8. What this does and does not settle

* With `lem:positive` and Theorem A(a) this is a complete characterization of the class S_3 in metric terms: *a closed set E ≠ ∅ is in S_3 if and only if |E| = 0 and the functions f_x = dist(·,E)/(2 sin²((x − ·)/2)), x ∈ E_*, have mutual distances in L¹(T) that are bounded below by a positive constant.*
* It answers the question that Section 5 of `CONSTRUCTOR.md` and the paper leave open for S_3: the necessary condition of Theorem A(a) is also sufficient. This is needed only if E_* is countably infinite; the other cases were settled before.
* For the class U it gives only a necessary condition, because S_3 ∩ U = ∅ (known): *if E is a null set in U, then there are x_n ≠ y_n in E_* with D_E(x_n,y_n) → 0.* This is not sufficient (`ex:neither` in the paper is a null set outside U ∪ S_3, so its Δ is 0). So the question of the GAFA paper about "the structure of sets of classes U and S_3" is answered here only for S_3. That a condition of this kind is what the authors would accept as a description of the structure is our reading; the text asks for no specific form.
* **Credit.** The scheme "lower bound for ‖r*λ‖ ⟺ interpolation" and the reduction to annihilating measures are those of the GAFA paper (4.5–4.7). There, inequality (13) in 4.5 has to be verified for *all* annihilating pairs of measures (sufficient by 4.5, necessary by 4.5.2, see also Vymenets, POMI 222, Lemma 17). Theorem C says that it is enough to verify it for the pairs that belong to the
  measures δ_x − δ_y, x, y ∈ E_*. As far as we know, this is new. The thesis of Vymenets (Bordeaux 1994) has not been seen. The tools of the proof (summation by parts over a random dyadic grid, compactness and unique continuation) are standard.
* The constants are not explicit (Lemma 9 is proved by compactness).
