# P128 / S_3, Part 2: is the condition of Theorem A(a) sufficient? (working notes, NO CLAIM YET)

Question: E null, inf{D_E(x,y): x ≠ y ∈ E_*} ≥ δ > 0. Does it follow that E ∈ S_3?

Status: complete skeleton of a proof found; the write-up is `PART2.md` (in progress). Until that file says "complete", this is not a claim.

## Skeleton

λ finite on B ⊂ E_*. Want ‖λ‖ ≤ C‖r*λ‖, C = C(δ,E).

0. *Duality.* Measures μ, ν on T, ‖μ‖ + ‖ν‖ ≤ √2‖r*λ‖, with ∫Re Φ dλ = ∫Re Φ dμ + ∫Im Φ dν on J_E. Put σ = λ − μ. For v ∈ C_c^∞(T∖E): ∫Re Φ_v dσ = ∫v' dν. (μ plays the role of an absorbed charge; no bound for M_E is needed.)
1. *Kernels.* 𝒲 = large finite set of Whitney arcs. For each dyadic grid 𝒟 on T: k_W = Σ_{Q∈𝒟} a_Q(W)1_Q with a_Q(W) ≍ |Q|D^{−3}, D = |W| + |Q| + |c_Q − θ_W|, all a_Q > 0. So P(W) := ∫k_W dσ = Σ a_Q σ(Q), |W|²|P(W)| ≤ C(|ν|(W) + |μ|(W)).
   V(W) := Σ a_Q|σ(Q)|, X := Σ_W |W|²V(W) ≍ Σ_Q m(Q)|σ(Q)|, m(Q) = |Q|Σ_W|W|²D^{−3} ≤ C.
2. *Lower bound.* ‖λ‖ − ‖μ‖ ≤ (C/δ_1)X for every grid: Lipschitz extension of the signs in L¹(dist(θ,E)dθ), telescoping over the grid.
3. *Far pairs* (|Q| < D/A): total ≤ (C/A)(X + log A‖σ‖), because Σ_{Q*}(Σ_{Q⊂Q*, gen a}|σ(Q)| − |σ(Q*)|) ≤ a‖σ‖.
4. *Bad pairs* (W not in the i-th ancestor of Q): expectation over the random shift of the grid ≤ CA2^{−i}·E X.
5. *Uncancelled W* (|P(W)| ≥ V(W)/2): total ≤ C(‖μ‖ + ‖ν‖).
6. *Cancelled light W* (scales > L|W| dominate): both signs occur on the chain of dyadic arcs Q ⊃ W. Total ≤ (C(A,i)/L)‖σ‖. (Terminal ones: cancellation functional. Others: marked arcs R with |σ(R)| ≤ C2^{s/4}(|R|/|R'|)²|σ(R')| for nested marked
   arcs of the same sign; tops are separated by arcs of the other sign, so Σ|σ(top)| ≤ ‖σ‖.)
7. *Heavy W* (scales ≤ L|W| matter): replace 1_Q by smooth φ_Q, error in expectation ≤ Cγ(E X + log(1/γ)‖σ‖). Then compactness: if ∫Re Φ_v dσ_n → 0 for v ∈ C_c^∞(W) and |σ_n|(W) → 0, V normalized, then σ_n → 0 as distributions, a contradiction.
8. *Sum.* E X ≤ θ(E X + ‖σ‖) + C(θ)(‖μ‖ + ‖ν‖) with θ as small as we like. With 2: ‖λ‖ ≤ C(‖μ‖ + ‖ν‖).

Order of the parameters: θ → A → i → L → γ → ε_1 (compactness).

If `PART2.md` is not complete and reread by 18:30 UTC, this stays a note without claim.
