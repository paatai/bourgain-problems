# Binary trees: a direct uniform bound (auditor's own argument, sketch)

Purpose: the linear programme (`lp_binary.py`, `growth_1.txt`) shows a slow growth of the interpolation constant C with the number J of levels when only 2 or 3 functions per gap are allowed. Theorem C says that C is bounded, because the separation δ does not go to 0. This note gives an independent reason for this family. It does not use PART2.md.

Setting (line model): the cell I = [u, u + l] has the point x_I in its centre, one own gap on each side at the distance al from x_I with the length ηl, and the two outer pieces are the next cells. Every end of a cell is the end of a gap of an ancestor that is at least as long as the own gaps (or lies in the outer part without points). F_v(θ) = (1/π)∫v(s)(θ − s)^{−2}ds for θ outside supp v.

1. *One cell.* Let 0 < p_0 < 1 and ε > 0. Let K be the closed set of all θ ∈ R ∪ {∞} outside the own gaps and outside short transition intervals, which lie in the ancestors' gaps next to the ends of I. The target G is 1 near x_I (up to the own gaps), p_0 on the rest of I, 0 outside I. It is smooth on K with G' = 0. The functions F_v with v ∈ C_c^∞(own gaps) are dense in the space of C¹ functions on K with the weight |θ|²: a functional that annihilates them has a Cauchy-type transform that is analytic on the connected set C∖K and 0 on an own gap, so it is 0. Hence there is v_I with |v_I'| ≤ C_R, |F_{v_I}| ≤ C_R everywhere, F_{v_I}(x_I) = 1, |F_{v_I} − p_0| ≤ ε and |F_{v_I}'| ≤ ε/l on I outside the core, and |F_{v_I}(θ)| ≤ ε l²/|θ − x_I|² outside I and the transition intervals. By scaling C_R = C_R(a, η, p_0, ε) is the same for all cells.
2. *All cells.* Put v = Σ_I τ_I v_I. The gaps of different cells are disjoint, so |v'| ≤ C_R max|τ|. Let b_J(θ) be the sum of τ_I F_{v_I}(θ) over all cells I that are not contained in J, θ ∈ J. The condition Re Φ(x_J) = σ_J reads τ_J = σ_J − b_J(x_J) − (contributions of the cells inside J), and the last term is ≤ Cε max|τ|, because Σ_{I⊊J}|I|²/|x_I − x_J|² ≤ C.
3. *Contraction along a branch.* If J is a child of I, then b_J(x_J) = b_I(x_I) + p_0τ_I + O(ε max|τ|): the oscillation of b_I on I is ≤ Cε max|τ| by the bound for F' (sum over the ancestors: Σ_k ε|I|/|I_k| ≤ Cε), and the sibling's subtree contributes ≤ Cε max|τ|. With 2. this is b_J(x_J) = (1 − p_0)b_I(x_I) + p_0σ_I + O(ε max|τ|). So |b| ≤ max|σ| + Cε max|τ|/p_0 for every depth, and for small ε |τ| ≤ 3 max|σ|.
4. *Bound of Re Φ.* On a gap of I the cells inside I and outside I contribute ≤ C(1 + C_R)max|τ| in the same way, and the own functions ≤ C_R max|τ|. So ‖Φ‖ ≤ C(a, η) max|σ|, for every J and all signs.

So a growth that continues for ever with J is impossible in this family if all functions are allowed.

## Quantitative version (17:10–17:25 UTC)

For the exactly self-similar tree (children of length ρ|I|, ρ = 1/2 − a − η, centres at the distance d|I|, d = a + η + ρ/2) steps 2 and 3 can be done with explicit numbers. Here v is even and may also live on the end gaps ½ < |t| < ½ + η/ρ of the unit cell; these are gaps of ancestors. With F(0) = 1, p = F(d) ∈ (0,1], T = max|τ|, β_I = b_I(x_I) and

* S_0 = Σ_{K⊊I}|F_K(x_I)|, S_2 = Σ_{K⊆I'}|F_K(x_J)| (J, I' the two children of one cell), S_1 = |J| sup_{θ∈J} Σ_{K⊆I'}|F_K'(θ)|,
* W_k = max|F_K(x_J) − F_K(x_I)| over the cells I at relative level k in K and the children J of I, l_1 = sup|F'| on the child,

one gets: τ_I = σ_I − β_I − D_I with |D_I| ≤ TS_0, and β_J = (1 − p)β_I + pσ_I − pD_I + r with |r| ≤ T(Σ_{k≤5}W_k + d l_1ρ⁶/(1 − ρ) + dS_1/(1 − ρ) + S_2) = Tr_0. Hence |β| ≤ 1 + Tκ_1, κ_1 = S_0 + r_0/p, and T ≤ 2 + Tκ, κ = S_0 + κ_1. **If κ < 1, then T ≤ 2/(1 − κ) for every depth and all signs.** Then ‖Φ‖ ≤ max(TG, 1 + Tκ_1 + TA) with the absolutely convergent sums G = sup_θ Σ_I|v_I'(θ)| and A = sup_θ Σ_I|F_I(θ) − 1_{I⊄K(θ)}F_I(x_{K(θ)})|, K(θ) = the smallest cell that contains θ in itself or in its end gaps.

κ(v) for fixed p is a maximum of linear functionals of v, so a linear programme finds v with κ < 1 and small sup|v'|, sup|F| (`tree_contraction.py`, `tree_operator.py`). Results (`operator_1.txt`, `operator_2.txt`): see Section 5.3(d) of `AUDIT-PART2.md`. For a = η = 0.1: κ = 0.8, T ≤ 10, C ≤ 1013 for every depth and all signs. Floating-point arithmetic, no interval arithmetic.
