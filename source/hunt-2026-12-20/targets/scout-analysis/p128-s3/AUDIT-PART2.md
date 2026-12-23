# Hostile audit of `PART2.md` (P128, metric characterization of the class S_3)

22 December 2026. Auditor: an AI agent, not the author; the same agent audited Part 1 and the paper.
Text audited: `PART2.md`, sha256 64b11ec318a46d73e2373f937f21097a25f202d58b92b3cae43b46b153858d6b, frozen as `audit-part2/PART2_frozen.md` at 15:42 UTC. The file on disk had not changed at the end of the audit.
Work log, own derivations, scripts and outputs: `audit-part2/`.
Added at 19:20 UTC: Section 9 compares the LaTeX paper (build of 18:24 UTC) with the audited texts. Released; corrections only in its Provenance section.

## 0. Verdict in brief

**VALID WITH MINOR FIXES.** I found no error and no gap in the proof. The fixes (Section 7) concern one remark and the wording.

| Part | Verdict |
|---|---|
| Theorem C, "only if" | known: `lem:positive` and Theorem A(a) (audited in `AUDIT.md`) |
| Section 1: reduction to finite supports, duality | VALID |
| Section 2: m_E, δ_1, the finite family 𝒲, (2.3) | VALID |
| Lemma 1 (kernels k_W) | VALID |
| Lemma 2 (cancellation sums) | VALID |
| Lemma 3 (positive dyadic representation) | VALID |
| Lemma 4 (lower bound of X) | VALID |
| Lemma 5 (choice of the grid) | VALID |
| Lemma 6 (class II) | VALID |
| Lemma 7 (light arcs) | VALID |
| Lemma 8 (cut-offs) | VALID |
| Lemma 9 (compactness, unique continuation) | VALID; its core confirmed by a second proof (`LEMMA9-SECOND-PROOF.md`) |
| Lemma 10 (heavy arcs) | VALID |
| Section 7: order of the parameters, absorption | VALID |
| **Theorem C, "if"** | **VALID** |
| Remarks after the proof, Section 8 | correct, except that the first remark needs the hypothesis Δ(E) > 0 |

Limits of this check. It is the check of a given text by an AI that knew Part 1, not an independent proof of the whole theorem (a blind reconstruction runs elsewhere; I have not seen it). No human has checked it. The numerics support the theorem but do not prove uniformity (Section 5). The thesis of Vymenets (Bordeaux 1994) has not been seen.

## 1. Claim as stated

*Theorem C.* Let E ⊂ T be closed and not empty. Then E ∈ S_3 if and only if |E| = 0 and Δ(E) := inf{D_E(x,y): x, y ∈ E_*, x ≠ y} > 0 (inf ∅ = +∞).

Here f_x(θ) = dist(θ,E)/(2 sin²((x − θ)/2)), E_* = {x ∈ E: f_x ∈ L¹(T)}, D_E(x,y) = ‖f_x − f_y‖_{L¹(T)}, and E ∈ S_3 means: u ↦ D_nu|_E maps {u harmonic in the disc, C¹ up to T, u|_E = 0} onto C(E). (D_E in the paper and on the sheet is twice this number; for the condition this does not matter.)

## 2. Does it answer the question on the sheet?

Side by side:

| Sheet | PART2 |
|---|---|
| Quotation (GAFA 1995, p. 533): "The structure of sets of classes U and S3 remains rather unclear. There is a large gap between the known necessary condition for E ∉ U (m(E) = 0) and the sufficient one given by the above corollary (E′ is finite)." | nothing new on this gap: it concerns U |
| Question: "Structure of the uniqueness classes U and S_3" | S_3: complete description. U: only the necessary condition "a null set in U has points x_n ≠ y_n in E_* with D_E(x_n,y_n) → 0" |
| What remains: "a characterization of U and of S_3 (for example by necessary and sufficient metric conditions) … For S_3 only the sets of length zero for which E_* is countably infinite are left; it is not known whether the necessary condition in (5) is also sufficient. For U there is no such reduction." | Theorem C: the necessary condition in (5) is sufficient for every closed set of length zero; the other closed sets are not in S_3 |

* *The set E_* is not needed in the statement.* If x ≠ y are in E and one of them is not in E_*, then D_E(x,y) = ∞: f_x is not integrable near x, and f_y is bounded there. So Theorem C says: *E ∈ S_3 if and only if |E| = 0 and ‖f_x − f_y‖_{L¹(T)} ≥ c for some c > 0 and all x ≠ y in E* (the value ∞ is allowed). I recommend this form.
* *For S_3: yes.* Theorem C is a necessary and sufficient metric condition for all closed sets, that is, exactly what "What remains" asks for S_3. It is not a weaker or a different statement.
* *For U: no.* The only concrete gap that the quotation names (m(E) = 0 against E′ finite) is about U, and it stays as it was. The text must say this.
* *Is it a description of the "structure"?* The condition is explicit, but an infimum of L¹ distances is not a picture. It has an equivalent geometric form (my remark, with proof, `audit-part2/GEOMETRIC-FORM.md`): with t_R(x) = ∫_{|θ−x|<R} f_x dθ (the amount of gaps that x sees at distances < R) we have Δ(E) > 0 if and only if there are A, c > 0 with

  t_{A|x−y|}(x) + t_{A|x−y|}(y) ≥ c for all x ≠ y in E.  (G)

  In words: *of any two points of E at least one sees a fixed amount of gaps within a distance comparable to their mutual distance.* With Theorem C it follows that S_3 is invariant under bi-Lipschitz homeomorphisms of T. So I regard "S_3 is characterized" as a fair statement. That the authors of 1995 would accept such a condition is a reading of an open-ended question; PART2, Section 8 says this correctly.

## 3. Step-by-step check

Every item was derived again by hand. The constants in brackets are those that I got; they show that the constants C of the text are absolute.

**Section 1**

1. OK. *E_* is countable:* the functions f_x, x ∈ E_*, have mutual distances ≥ Δ(E) > 0 in the separable space L¹(T).
2. OK. *Use of `cor:only`:* it needs ‖λ‖ ≤ γ‖r*λ‖ only for λ with |λ|(E∖E_*) = 0. Such λ are atomic by 1. If λ_N is the restriction to the first N atoms, then ‖r*(λ − λ_N)‖ ≤ ‖λ − λ_N‖ → 0, so (1.1) for finite B gives it for all λ. Points of E∖E_* at which E_* accumulates do no harm, because the approximation is in norm.
3. OK. *(1.2):* Φ ↦ (Re Φ, Im Φ) is a real linear injection of J_E into C(T)² with max(|Re Φ|,|Im Φ|) ≤ |Φ| ≤ √2 max(|Re Φ|,|Im Φ|). The dual norm of the maximum norm is ‖μ‖ + ‖ν‖. The Hahn–Banach extension has norm ≤ √2‖r*λ‖.
4. OK. *(1.3), ‖σ‖ ≤ 2‖λ‖:* direct. If ‖μ‖ > ‖λ‖, then ‖λ‖ < √2‖r*λ‖.

**Section 2**

5. OK. *(2.1):* W = (s + |W|, s + 2|W|) in the first half of its gap; also for the gap of length 2π when E is one point (|W| ≤ π/2).
6. OK. *m_E:* h is lower semicontinuous with values in (0,∞]; it is +∞ at all points outside E_* (also outside E), so m_E < ∞ exactly if E_* ≠ ∅. The case E_* = ∅ is settled by `cor:only` alone.
7. OK. *(2.2):* the arcs of Wh(E) cover T up to a null set, D_E(b,b') ≥ 4δ_1 and h(b) ≥ 4δ_1, and B is finite. 𝒲 depends on B, but it enters below only through m(Q) and disjointness.
8. OK. *(2.3):* even D(Q,W) ≥ |Q| + |θ − c_Q|.
9. OK. *Lemma 1:* D_W(x)/6 ≤ |x − θ| ≤ D_W(x) for x ∉ W, θ ∈ supp v_W. So |W|²D_W^{−2}/π ≤ R_W ≤ 9π|W|²D_W^{−2} off W. The affine piece on cl W has slope ≤ C|W|^{−3} ≤ CD_W^{−3}. (c): on W both |R_W| and |W|²k_W are bounded, and |σ|(W) = |μ|(W), since λ is carried by E.

**Section 3**

10. OK. *X < ∞,* Lemma 2: Ψ_j is non-decreasing and ≤ ‖σ‖; the telescoping sum is at most Σ_{n<j≤n+i}Ψ_j also for n < i − 1.
11. OK. *Lemma 3.* Σ_{Q∋x}q_Q ≤ (10/3)D_W(x)^{−2}. Case D ≤ 8|Q| (it contains Q = T): Q contains a point at distance ≥ |Q|/4 from θ_W, i_{Q^{(1)}} ≥ 0. Case D > 8|Q|: |Q| ≤ π/4, D_W ≥ 11D/16 on Q^{(1)}, oscillation of k_W on Q^{(1)} ≤ Cq_Q, small arcs contribute ≤ 16q_Q. The limit: D(Q_n,W) ≥ |W| > 8|Q_n| for large n and osc f → 0. Fubini: absolutely convergent.
12. OK. *(3.1)* follows by exchange of the two sums.
13. OK. *Lemma 4* (the heart of the lower bound).
    * The balls of radius δ_1 around K_b are disjoint, K_T is in none of them. The Lipschitz constant 1/δ_1 is correct in all cases (same ball; one point in no ball; different balls).
    * |t_Q − t_{Q^{(1)}}| ≤ |Q|, t_{Q^{(1)}} ≥ ½t_Q, t_Q ≥ (2/9)D(Q,W); so ‖K_Q − K_{Q^{(1)}}‖_{L¹(G)} ≤ C m(Q).
    * Summation by parts is exact for half-open arcs, atoms at end points included. For x ∈ Q and |Q| < dist(G,E) we have |t_Q(θ) − max(|x − θ|, dist(θ,E))| ≤ |Q|/2, so U(Q) → U_0(x) uniformly.
    * μ may sit anywhere: only |U_0| ≤ 1 is used. The lemma does not use (1.3); it holds for all measures σ = λ − μ.
14. OK. *Lemma 5.*
    * Q ∈ 𝒟_j(ω_0) with index n has the index k = n − l (mod 2^j) in the grid ω_0 + 2πl2^{−j}, and its position in Q^{(i)} is k mod 2^i. As 2^i divides 2^j, each position occurs 2^{j−i} times. F may depend only on the arc Q; m(Q)|σ(Q)| and m_i(Q')|σ(Q')| do, m(Q'^{(i)}) does not, so the replacement by m_i is necessary, and it is correct (factor (3/2)³).
    * At most 2A positions for Y; at most 2(p + ½) ≤ 3p = 6γ2^i positions for Z, where p = 2γ2^i ≥ 1.
    * Y, Z, X are bounded Borel functions of ω for given 𝒲, σ. One ω serves both, because the mean value is taken of the single sum Y/(A2^{−i_0}) + Z/(gγ) − C_0(X + ‖σ‖). X(ω) stands on the right side with the same ω, as is needed later. 𝒲, λ, μ, ν, σ are chosen before ω.

**Section 4**

15. OK. *Class I and (4.2).* P + N = V, |P − N| < V/2.
16. OK. *Every Q is in at least one of the four sets:* A|Q| < D gives 𝓕; otherwise D ≤ L|W| gives 𝒩; otherwise W ⊂ Q^{(i_0)} gives 𝒢 and W ⊄ Q^{(i_0)} gives 𝓑.
17. OK. *Lemma 6.* gen(Q) ≥ a on 𝓕(W), because D ≤ 7π/2 < 4π; D(Q^{(a)},W) ≤ (5/2)D(Q,W). No Hardy-type inequality is hidden: only the ancestor of order a is used and Lemma 2 with i = a. For 𝓑(W) the point p ∈ W∖Q^{(i_0)} has distance ≤ A|Q| from c_Q.

**Section 5**

18. OK. *(5.1)–(5.3), IVa.* a_Q(W) ≤ C|Q|^{−2} on 𝒢(W), so C_1 = C4^{i_0}(i_0 + 1) depends on i_0 only and not on A or L_1. For Q* = T the i_0 + 1 generations are counted, and Ca_i(T) is non-decreasing in i. Each cancellation Ca_{i_0}(R) is counted once for each W with R ∈ 𝒞(W), with the weight |W|²/|R|², in total at most 1/L_1 times.
19. OK. *(5.4)–(5.7).* S^±(W) > 0, i_+ ≠ i_−; the index s(W) ≤ i_+ exists by the choice of c_0; s(W) = s gives |W| < 2^{−s}|R|/L_1.
20. OK. *5.3 (growth).* s ≤ i_+ < i_−; Q_{i_−} ⊋ R', because σ(Q_{i_−}) < 0; hence Q_l ∈ 𝒞(W') for l ≥ i_−. The chain V(W) ≤ 4C_1C_2V(W') ≤ 4C_1C_2C_32^{s/4}|R'|^{−2}σ(R') and |R|^{−2}σ(R) ≤ C_2V(W) give C_4 = 4C_1C_2²C_3.
21. OK. *5.4 (tops).* Σ_n 2^n4^{−n} converges; two nested tops are separated by a dyadic arc with σ ≤ 0; the sets H(R) are pairwise disjoint. So Σσ(R) over the tops is ≤ ‖σ‖. The sum over s converges like Σ2^{−s/2}.

**Section 6**

22. OK. *Lemma 8.* Both cases checked; the arcs Q' with a nonzero difference have |Q'| < 2γ|Q| and dist(c_{Q'},∂Q) < 2γ|Q|.
23. OK. *Lemma 9, Step 1:* D_W(y_Q) ≥ D(Q,W)/8; both cases give |f(y_Q) − f(y_{Q^{(1)}})| ≤ Cw²|Q|D(Q,W)^{−3} with an absolute C.
24. OK. *Step 3 (w_n → 0).*
    * The limit is taken in the dual of C¹ on compact sets, not in the space of measures; the masses of σ_n need not be bounded near W (small dipoles), and this is allowed for. The limit τ can be 0 only in contradiction to (6.2), since ∫φ_{P_n}dσ_n is tested with a C¹-convergent sequence of functions.
    * Mass that goes to infinity: only test functions v = u' (mean value 0) are used. Their R_v decay like |t|^{−3}, one power better than V_0 controls, so the tails are O(1/M), (6.4). Mass that escapes to infinity acts on W like a constant field, which could cancel the constant part of the near field; testing with v = u' removes constants, and the conclusion P = 0 (third-order poles) is still strong enough to give τ = 0.
    * Mass at the ends of W: (i) and (iii) use only compact subsets of W_0; the function χ_0 is 1 near ±½. A limit carried by the points ±½ is not excluded in advance, but it is excluded by P = 0.
    * Unique continuation: P(z) = ⟨τ,(t − z)^{−3}⟩ extends analytically across (−α,α) and is 0 there, the domain C∖{|t| ≥ α} is connected, so P = 0, τ'' = 0, τ is affine and 0 on W_0. Kernel identities and the convergence p_y*F'' → F'' in 𝒳 checked.
25. OK. *Step 4 (w > 0).* sin^{−2}((x − θ)/2) = −4e^{iθ}e^{ix}(e^{ix} − e^{iθ})^{−2} is correct; P = 0 kills all Fourier coefficients of order ≠ 0, and τ = 0 on W_∞ kills the constant.
26. OK. *E is not fixed in the limit, and need not be:* E does not occur in Lemma 9 at all. The grid is rotated together with W_n.
27. OK. *Lemma 10.* c_* is absolute; (1.3) is applied to v ∈ 𝒱(W), W ∈ Wh(E).

**Section 7**

28. OK. *Order of the parameters:* δ_1 → t → a → i_0 → L_1 → g (→ γ, L, ε_1) → grid. None depends on λ, B, 𝒲 or the grid. X < ∞ by 10. Absorption: X(1 − t/2) ≤ (t/2)‖σ‖ + …, then C_6δ_1^{−1}·2t ≤ ¼.

**Remarks and Section 8**

29. FIX (minor). *Remark "what the proof gives":* the constant depends only on Δ(E) and m_E, but only if Δ(E) > 0. As printed ("for every closed null set E with E_* ≠ ∅") the remark is false: for Δ(E) = 0 the inequality fails.
30. OK. *Remark "known results that are contained":* f_x = f_y only on E and at two points; only finitely many pairs (b_k,b_j) are exceptional; |y − θ| ≥ ½(1 + 1/q)(p + u) for u ≤ p and small p; the last integral is log 2 − ½.
31. OK. *Section 8:* E ∈ U ⇒ E ∉ S_3 (`lem:reform`(d)) ⇒ Δ(E) = 0 for null sets; `ex:neither` shows that Δ(E) = 0 does not imply E ∈ U.

## 4. Answers to the nine points of attack

1. *Duality.* The constant √2 and the real structure are correct (items 2–4). E_* may be infinite and may accumulate at points of E∖E_*: the measures on E_* are atomic, and finite supports suffice by approximation in norm. `cor:only` is used for exactly the measures for which it is stated.
2. *m_E, δ_1, 𝒲.* 𝒲 depends on B and λ, but it is seen only through (2.2), through m(Q) ≤ 8 and through the disjointness of its arcs. No constant depends on it. Items 5–7.
3. *Lemmas 1, 3, 4.* Correct, also for Q = T, arcs of length π, half-open arcs, atoms of σ at end points and for μ anywhere on T (items 9, 11, 13). A useful reformulation: by the extension theorem of McShane on the tree of dyadic arcs with edge lengths m(Q), Lemma 4 for all signs and all supports is equivalent to the two-point statement D_E(b,b′) ≤ C·d_tree(b,b′). This is the reason why a condition on *pairs* suffices.
4. *Lemma 5.* Correct (item 14). X does depend on ω, and it stands on the right side with the same ω; this is used correctly, because the mean value is taken of the difference of the two sides. 𝒲, λ, μ, ν, σ are fixed before ω. The replacement of m(Q′^{(i)}) by m_i(Q′) is necessary for the averaging, and it is correct.
5. *Sections 4 and 5.* The four sets cover 𝒟; class II needs no Hardy inequality, only the ancestor of order a and Lemma 2; Lemma 7 really gives C(i_0)L_1^{−1}‖σ‖ with C(i_0) independent of A, L_1, g; each cancellation Ca_{i_0}(R) is counted with total weight ≤ 1/L_1 (items 15–21). In a dyadic model the corresponding sum levels off when the depth grows, and it grows linearly without the sign condition (5.4) (Section 5.2).
6. *Section 6.* The limit is taken in the dual of C¹ on compact sets, not among measures; small dipoles near W are therefore allowed for. Mass at the ends of W: only compact subsets of W_0 and the cut-off χ_0 are used, and a limit carried by the points ±½ is excluded by P = 0. Mass that goes to infinity: only v = u′ is tested, so the tails are O(1/M). The limit cannot be 0 by (6.2), and it must be 0 by unique continuation. E does not occur in Lemma 9 at all, so it need not be fixed. I have a second proof of "τ = 0" that uses only the theorem of Weierstrass (polynomials in 1/t, respectively in cot(x/2)): `LEMMA9-SECOND-PROOF.md`.
7. *Section 7.* The order δ_1 → t → a → i_0 → L_1 → g → grid is correct, nothing depends on λ, B, 𝒲 or the grid, X < ∞, and the absorption is correct (item 28).
8. *Tests.* No contradiction:
   * E_* finite: Δ(E) > 0, in agreement with `thm:finite`.
   * `ex:lac` (b_k = 2^{−k}): D_E(b_k,b_{k+1}) → 2 log 2 > 0; `ex:neither`: D_E ≈ 1/(4i) → 0 for the i-th close pair.
   * Symmetric Cantor sets: E_* is empty (then S_3) or uncountable (then Δ(E) = 0 by separability), in agreement with `thm:cantor`(a). Porous sets: E_* = ∅.
   * Theorem 2 of Vymenets (countable, finitely many points of zero porosity ⇒ S_3): then E_* is finite. His Lemma 18 (uniformly integrable F_{x_n} ⇒ not S_3): then f_{x_n} converges in L¹ along a subsequence, so Δ(E) = 0.
   * Closed subsets of sets in S_3 are in S_3 by definition; Δ behaves in the same way, because dist(·,F) ≥ dist(·,E) and F_* ⊂ E_* for F ⊂ E. The condition is local (pairs at distance ≥ d_0 have D_E ≥ c(d_0) by Fatou). S_3 is invariant under automorphisms of the disc; D_E is not, but (G) is.
   * Many points can be much worse than two for the same δ (one gap and a geometric sequence, δ = 1: 18 for 2 points, 3·10⁶ for 14 points), but the constant levels off in this family and also for nested cells with large constants, and for dense binary trees I have a bound for every depth and all signs; see Section 5.3. I did not find a set with Δ(E) > 0 for which the constants seem to be unbounded.
9. *Novelty.* See Section 6: new as far as I can see, and a fair answer to the half of the question that concerns S_3.

## 5. Computations

**5.1. Author's script** `check/part2_checks.py`, rerun (`author_checks_rerun.txt`): a_Q(W)/(|Q|D(Q,W)^{−3}) is between 0.40 and 8.1, the representation of Lemma 3 is exact up to 10^{−15}, and the sum over the tops in Section 5.4 is at most 0.911‖σ‖ in 3000 random trials. As claimed.

**5.2. Own tests of single lemmas**

* *Lemma 4* (`lemma4_test.py`, `lemma4_deep.py`): minimum of d_tree(b,b′)/∫_G|f_b − f_{b′}| over all pairs and 10–200 random grids, for binary trees with 7, 15, 31, 63, 127, 255 points: 0.19, 0.15, 0.12, 0.106, 0.094, 0.095. It levels off.
* *Lemma 7* (`lemma7_model.py`): dyadic model with one arc W for each dyadic arc; the largest value of (Σ|W|²V(W) over the arcs with (5.4))/‖σ‖ found by hill climbing for the depths 3, …, 11: 1.30, 1.75, 2.18, 2.45, 2.71, 2.84, 2.90, 2.94, 2.97. It levels off. Without (5.4) it is 6.1, 8.1, …, 22.0.
* *Lemma 9* (`lemma9_density.py`): the distance of φ_P to the closed span of the functions R_v (it contains all y³p(y), y = 1/x, p a polynomial) in the norm dual to V_0 decreases to 0 as the degree grows, slowly. So ε_1 is positive but extremely small. This is harmless.

**5.3. The key inequality ‖λ‖ ≤ C‖r*λ‖** (`lp_*.py`; independent of the proof). Line model, a few basis functions v per gap, linear programme for the interpolation constant 1/s with given signs, heuristic search for the worst signs. For given signs the value is an upper bound (up to an overshoot of the sup norm between the grid points, 3–45 %), because the function space is restricted; the lower bound is 4π/δ, δ = min(D_E, 2‖f_x‖) in the normalization of PART2.

*(a) How large can C be for given δ?* One long gap and points b_k = q^k, k < n, on the other side of its end point (the sets of `thm:onesided`(b); δ = 2 log(1/q)), alternating signs (`lp_onegap.py`):

| δ | n = 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 14 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | 1.1 | 2.9 | 4.7 | 6.3 | 7.6 | 8.6 | 10.0 | 10.8 | 11.7 |
| 4 | 1.1 | 4.3 | 9.4 | 16 | 22 | 28 | 38 | 45 | 54 |
| 2 | 1.1 | 8.6 | 35 | 98 | 217 | 406 | 998 | 1822 | 3624 |
| 1 | 1.2 | 18 | 140 | 750 | 3060 | 1·10⁴ | 7·10⁴ | 3·10⁵ | 3·10⁶ |

For longer sequences it levels off (`onegap_long.py`, both outputs in `onegap_gapconstraint.txt`; n = 14, 20, 30, 45, 60): δ = 6: 11.7, 12.2, 12.5, 12.7, 12.7; δ = 4: 54, 60, 64, 65, 66; δ = 3: 233, 284, 319, 335, 340; δ = 2: 3624, 5745, 7602, 8667, 9075. So C(δ) is huge for small δ, and many points are needed before it levels off. By hand (Fourier transform of the kernel e^{2t}/(1 + e^t)²): for n = ∞ the constant is at least π sinh(π²/h)/(4(1 + π²/h²)^{1/2}) with h = δ/2, that is, of the order δ·exp(2π²/δ). Boundedness for fixed δ is known here (`thm:onesided`(b)), so this is no contradiction; it shows that no bound of the form C ≤ cδ^{−N} can hold. My first adversarial search, in which the geometry of 2 or 3 points and 2–6 gaps was optimized (`lp_adversary.py`, best values 144 and 138 for δ = 1), was therefore weak.

*(b) Do the large constants of single cells compound?* This would be the natural way to break Theorem C: nested cells, each with one gap and a geometric sequence of n points (a configuration with a large constant C_1), and smaller cells of the same kind in all intervals between consecutive points, so that δ stays fixed and C_1^{levels} would be conceivable (`lp_cells.py`, 6 functions per gap, worst signs found):

| cell | δ | level 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| 3 points, q = ¼ | 0.81–0.85 | 347 | 418 | 426 | 412 | 466 | 412 (189 points, search cut) |
| 4 points, q = 0.3 | 0.53 (0.81 at level 1) | 1690 | 3162 | 3083 | 3110 (160 points) | | |
| 3 points, q = 0.4, cells almost touching | 0.09 (0.70 at level 1) | 859 | 2002 | 2247 | 2451 | 2605 (93 points) | |

and for 2 points per cell (a chain, δ = 0.265 from level 4 on): 330, 424, 443, 443, 443 for 2, 4, 8, 12, 16 levels. *There is no compounding* (for the worst signs that the search found). Together with (d) this is the strongest numerical support for the uniformity that I have.

*(c) Dense trees with small constants.* Trees with 3 gaps on each side of each point, the remaining space filled with smaller cells, δ ≈ 1.58:

| functions per gap | 7 points | 13 | 22 | 46 |
|---|---|---|---|---|
| 1 | 35.6 | 35.8 | 48.8 | |
| 2 | 20.3 | 27.7 | 42.6 | 52.1 |
| 3 | 18.4 | 22.3 | 30.8 | 38.8 |
| 4 | 17.3 | 22.2 | 30.0 | |
| 5 | 16.7 | 21.3 | 26.7 | |

Binary trees (one gap on each side of each point, a = η = 0.1 with small random shifts, no gap next to the ends of the largest cell), δ → 0.9:

| functions per gap | 1 level | 2 | 3 | 4 | 5 | 6 | 7 (127 points) |
|---|---|---|---|---|---|---|---|
| 2 | | 24.0 | 31.1 | 35.3 | 40.7 | 40.4 | |
| 3 | 8.9 | 21.0 | 27.8 | 32.4 | 35.2 | 38.8 | 42.0 |
| 4 | | 21.4 | 27.4 | 30.8 | 32.7 | 35.1 | |
| 6 | | 20.4 | 26.0 | 29.2 | 30.6 | 31.9 | |
| 8 | | 19.1 | 24.5 | 27.5 | 30.3 (search cut) | | |

Single branches of the binary tree, up to 14 levels, level off at 27.7 (3 functions) and 25.2 (6 functions); chains of nested cells with 3 gaps per side level off at 15.9 and 12.6 (12 levels, δ = 1.63).

*How to read (c).* These tables alone do not show uniformity. With 3 functions per gap the constants of the binary trees still grow at 7 levels (last increments 3.6 and 3.3). With 6 functions the increments are 5.6, 3.2, 1.4, 1.4 up to 6 levels, and with 8 functions the last one is 2.8. I treated this family as a possible counterexample and settled it separately, see (d).

*(d) Dense binary trees: a bound for every depth and all signs, without PART2.* For the exactly self-similar tree (own gaps at the distance a|I| from the centre of the cell I with the length η|I|, children of length ρ|I|, ρ = ½ − a − η) take one function v for the unit cell and Φ = Σ_I τ_I Φ_{v_I}. If the contraction constant κ of `TREE-ARGUMENT.md` is < 1, the coefficients τ are bounded for every depth and all signs, and so is Φ. A linear programme for v (12–14 functions per gap, `tree_contraction.py`) gives κ < 1. `tree_operator.py` then computes N(J), the norm of this linear interpolation operator for J levels. N(J) is the exact supremum over *all* signs (up to the grid), so no search for bad signs is needed, and C ≤ N(J).

| a, η | δ | N(J), J = 1, …, 9 (511 points) | every depth | LP, best signs found, J = 1, …, 5 |
|---|---|---|---|---|
| 0.1, 0.1 | 1.41 | 44, 100, 119, 131, 140, 145, 147, 148, 149 | ≤ 1013 | 11.2, 18.3, 24.9, 27.4, 31.2 |
| 0.05, 0.2 | 5.86 | 4.3, 9.8, 11.0, 12.9, 13.4, 13.8, 14.0, 14.1, 14.2 | ≤ 42 | 2.6, 3.6, 4.1, 4.1, 4.8 |
| 0.05, 0.05 | 0.90 | 0.9·10⁵, 1.9·10⁵, …, 2.2·10⁵ (J = 8) | ≤ 2.9·10⁶ | 15.7, 17.9, 21.8, 26.9, 27.4 |

So C is bounded in these three families; in the third one my operator is far from optimal and shows only boundedness. The construction was checked independently (`tree_operator_check.py`: Re Φ(x) = σ(x) up to 10^{−4} by direct quadrature, |v′| and |Re Φ| ≤ N for 20 sign patterns). This is floating-point arithmetic, not a proof with error bounds.

*Summary of 5.3.* I found no family with fixed δ for which C seems to be unbounded. The numerics support Theorem C; they do not prove it.

**5.4. Identities and constants.** `identities_check.py`: (0.1), the formula for sin^{−2}((x − θ)/2), G(t), p_y*F'' and the identity in `GEOMETRIC-FORM.md` hold numerically (errors ≤ 10^{−9}). `lemma58_check.py`: the mean values of Y and Z over 300 grids are at most 1.6·A2^{−i_0}(X + 1) and 7.2·gγ(X + 1) in random examples with ‖σ‖ = 1; |σ(Q) − ∫φ_Q dσ|/e(Q) ≤ 0.48 in 4000 random trials.

(All runs on one core and under 20 minutes, except that the first linear programmes, about 2 minutes at 15:57–16:00 UTC, used more than one thread before I pinned them.)

## 6. Literature check

* *Known before:* the criterion with all annihilating pairs of measures ([ABGHV95], (13) in 4.5 and 4.5.2; Vymenets, Zap. Nauchn. Sem. POMI 222 (1995), Lemma 17, p. 116). It is necessary and sufficient, but a condition on measures. Theorem C says that it is enough to test δ_x − δ_y. PART2 gives this credit correctly.
* *Complete data* (u and D_nu prescribed, "solvable" sets): characterized by porosity in [ABGHV95]; similarly for Hölder and Lipschitz classes of analytic functions (Dyn'kin 1980; Bruna; Bruna–Tugores; survey of Noell, arXiv:1905.07441). These are other interpolation problems. A short remark in the paper would help the reader, see fix 6.
* *S_3 after 1995:* nothing found (7 web searches, the papers that cite [ABGHV95] in Crossref and OpenAlex, 8 and 13 entries, and the IHES archive entry M/94/24). In 1995 both [ABGHV95] (quotation above) and Vymenets (p. 115: he does not know whether his sufficient condition is necessary) treat S_3 as not understood. This is after the thesis of 1994, whose published abstract mentions sufficient conditions and quantitative estimates, but no description of S_3. The thesis itself was not seen; this must stay in the text.
* *Is pairwise separation enough elsewhere?* For interpolating sequences of H^∞ it is not (Carleson). So the theorem is not a formal consequence of a general principle, and the point deserves a remark (fix 6).

So "a complete metric description of S_3" is new as far as I can see. This is an absence of evidence, not a proof of novelty.

## 7. Required fixes, label, public sentence

**Fixes in PART2 (all minor; none touches the proof)**

1. Remark after the proof ("what the proof gives"): write "for every closed null set E with E_* ≠ ∅ *and Δ(E) > 0*".
2. Section 1 or 2: say that for E_* = ∅ the theorem is `cor:only` alone, and that E_* ≠ ∅ from now on. Only then m_E < ∞ and δ_1 < ∞.
3. Lemma 9: ε_1 also depends on the function Λ_γ; say that Λ_γ is fixed once for each γ.
4. Notation: N(A,L) in Lemma 9, Step 2, collides with N(W) of Section 4.
5. Section 8 and all texts about the result: say in one sentence that the gap named in the quotation (m(E) = 0 against E′ finite) concerns U and stays open.
6. Add a remark on the context: porosity characterizes the sets for complete data; for S_3 a condition on pairs suffices because the dual norm is of ℓ¹ type and signs on a subset of L¹(G) extend with the Lipschitz constant of the pairs (Lemma 4), in contrast to H^∞.

**Recommended, not required.** 7. State Theorem C without E_* (Section 2), and add the geometric form (G) and the bi-Lipschitz invariance (proof in `GEOMETRIC-FORM.md`; it needs a check by somebody else). 8. Replace step (iii) and the end of Step 4 in Lemma 9 by the shorter argument in `LEMMA9-SECOND-PROOF.md`. 9. Say that the constant C''(δ_1) cannot be bounded by a power of 1/δ_1: the one-sided sets with b_k = q^k and very small gaps between the b_k show a growth of the order Δ·exp(2π²/Δ) (Section 5.3(a)).

**If the result is accepted,** these sentences of the paper and of the sheet become false and must be changed (not by me): "it is not known whether the necessary condition in (5) is also sufficient", "no characterization of U or of S_3 is known", "They … do not characterize U or S_3", "We do not characterize U or S_3", the lists under "What remains" and "What stays open".

**Label that I accept:** "half disk: the class S_3 is characterized, the class U is open", together with the state of the checks (AI-generated proof, hostile audit by a second AI passed, blind reconstruction pending or its result, not checked by a human). I would not accept "solved" or "the structure of U and S_3 is described".

**Public sentence that I accept:** "Of the two classes of sets in the question, one is now completely described: a closed set on the circle belongs to the class S_3 (free interpolation) exactly when it has length zero and the explicit functions that record its gaps as seen from its different points keep a fixed positive distance from each other; the other class, the uniqueness sets, is still not described."

If (G) is added and checked, a more concrete sentence is possible, and I prefer it: "Of the two classes of sets in the question, one is now completely described: a closed set on the circle belongs to the class S_3 (free interpolation) exactly when it has length zero and, of any two of its points, at least one sees a fixed amount of gaps within a distance comparable to the distance between the two points; the other class, the uniqueness sets, is still not described."

## 8. Verdict

**Theorem C ("if"): VALID. Every lemma: VALID. PART2.md as a whole: VALID WITH MINOR FIXES** (fixes 1–6).

The three most serious issues, none of them mathematical: (1) the remark after the proof is false without the hypothesis Δ(E) > 0; (2) the result settles S_3 only, and the one concrete gap named in the quotation concerns U and stays open; this must be said wherever the result is announced; (3) the proof is long, partly by compactness (no explicit constant), checked so far only by AI, and the thesis of Vymenets has not been seen, so novelty is not certain.

## 9. The LaTeX paper, build of 18:24 UTC ("v8", without the section on U), compared with the audited texts

22 December 2026, 18:41–19:20 UTC. Same auditor. Order of the coordinator: 18:43 UTC.

### 9.1 Verdict

**RELEASED: no statement, proof, constant or citation has to be changed.** Missing before publication are only corrections in "Provenance": K1, K2, K3 (exact text in 9.5) and the answer of the writer to K4. If exactly these texts are entered, I do not have to read the paper again.

I read the complete `.tex` line by line, Sections 9.1, 10, 11, the second half of Example 21, the abstract, 1.1–1.5 and Provenance three times. I derived every step of 9.1, 10 and 11 again and compared Section 10 with `PART2.md`. I found no error and no gap. All six fixes of Section 7 are entered. No forbidden sentence occurs.

| Read file | sha256 |
|---|---|
| `/home/ubuntu/work/p128-paper/v8-s3/out-noU/p128-null-sets-uniqueness-harmonic-functions.tex` (1360 lines) | 096c55ee7d58a62f3bce43b9d2e60e5b3d554cfd25f2e7d93df7187ee87542a4 |
| the same, `.pdf` (34 pages) | 1c512d8b6be31778a665883d5b24bb39e9a238bedd272fc1f96eeceae7fdc7a4 |

| Compared with | sha256 |
|---|---|
| `PART2.md` | 64b11ec318a46d73e2373f937f21097a25f202d58b92b3cae43b46b153858d6b |
| `audit-part2/GEOMETRIC-FORM.md` | 870a224ea2003c99cc2d57e6e02cf6f5c4fdfa4504409cec0c23afab1762198d |
| `audit-part2/LEMMA9-SECOND-PROOF.md` | 5a9d69ab5611f2f861d39b335c6da723db0f5eca2ff4c7d363db774961e81425 |
| the last version of the paper that I had read (`papers/p128-….tex`) | ca6efcbc65f7ea795dc391b54a55f625681310196ae02c8161a2f59d67e32da9 |

Frozen copies (`read_v8.tex`, `read_v8.pdf`), the diff to ca6efcbc and the scripts are in `audit-part2/paper-v8/`. My own run of pdflatex gives a PDF with the same text, without a warning and without an undefined or double label. No e-mail address and no affiliation occurs.

**Newer builds.** At 19:15 UTC the writer made two new builds. I compared them with `diff`.
* `next-noU/` (tex 681d9e25b706d2d008b981a6d3e12630d65ba1c7bee4302d43ef9906f1dcfa01): only the first `\gate` sentence is different (K2). The verdict holds for this file.
* `next-U/` (tex c915669082c62a33ad6cb9bde5bd2f39fed61cd447bb13e46d4f32c7c36ca030, with the class U): of the lines of the read version only 54, 135, 188, 195, 205 and 1328 are changed; new lines stand after 171 and 1288. All other lines are the same, so the verdict holds for them. I have not checked the passages on U.

*Rule for later builds.* In `diff read_v8.tex NEW.tex` the changed lines of `read_v8.tex` may only be 1328 (K1–K4, K5b), 1153 and 1220 (K5) and 36 (the macro `\gate`, which is deleted), and in a version with U also those just named. If another line on S_3 is changed, it must be read again.

*Acceptance test.* `audit-part2/paper-v8/apply_corrections.py IN.tex OUT.tex none|hint [K4]` enters K1–K5 in a copy (`none` or `hint`: the two cases of K2; `K4`: the restricted sentence). I ran it on the builds of 18:24 and 19:15 UTC, without and with U: each old text occurs exactly once, no gate is left, and the results compile without a warning (34 and 46 pages). The final file of the writer should agree with OUT.tex up to line breaks: `diff <(tr -s ' \n' '\n' < OUT.tex) <(tr -s ' \n' '\n' < FINAL.tex)` shows nothing, or only K5 if it was not entered.

### 9.2 Place by place

Numbers of v8. "Same" means: the same as the audited text up to notation (D_E without the factor ½, so Δ = 2Δ(PART2); η = γ; i_1 = g).

| Place | Compared with | Result |
|---|---|---|
| Abstract, 1.1–1.5 | Sections 2 and 7 of this report, `GEOMETRIC-FORM.md` | right; see 9.3, 9.4 |
| Theorem 5(a) for all x ≠ y in E; Section 9.1 | Section 2 of this report; ca6efcbc | right. D_E(x,y) > 0 for x ≠ y (the two kernels are equal for two values of θ only); D_E = ∞ if one point is not in E_*; necessity with c = 8π/C |
| Remark 26 (new) | derived | right: ∫_E sin^{−2}((x−θ)/2)dx ≤ 2π²/dist(θ,E), so ∫_E ‖f_x‖dx ≤ 4π³; then separability |
| Remark 27, first paragraph, now "if and only if" | GAFA 5, p. 558 (4.5, (13)) and p. 559 (4.5.2); Vymenets, p. 116 (Lemma 17) | right. 4.5.2 reads: "It is not hard to prove that (13) is not only sufficient, but also necessary for E to belong to S_3." I also derived both directions in the form of the remark: sufficiency by duality; for the necessity μ_s and ν_s are carried by E′ (local theorem of F. and M. Riesz), and Im Φ = 0 there |
| Head of Section 10, 10.1, 10.2, Lemma 30 | PART2, Sections 1, 2, Lemma 1 | same. The case E_* = ∅ is separated. m(Q) ≤ 2 (PART2: 8) is right, because d(Q,W) ≥ \|Q\| + \|θ − c_Q\| for θ ∈ W |
| Lemmas 31–35 | PART2, Lemmas 2–6 | same. The factor 2i in Lemma 31 follows from m ≤ 2. d(Q,W) ≤ 7π/2 in Lemma 35 is right, because \|W\| ≤ π/2 by (3.2) |
| Lemma 36, Steps 1–4 | PART2, 5.1–5.4 | same |
| Lemmas 37, 39 | PART2, Lemmas 8, 10 | same |
| Lemma 38, Steps 1, 2, 3(i), (ii), (iv) | PART2, Lemma 9 | same; Step 1 now for Lipschitz functions, which is all that is used |
| **Lemma 38, Step 3(iii)** | `LEMMA9-SECOND-PROOF.md` | right: sign (−1)^{k+1}, factor (k+2)!/π, convergence in 𝒳, h_1(y) = y^{−3}h(1/y), passage to polynomials |
| **Lemma 38, Step 4** | same | right: 4πR_v(x) = ∫ jρ(jθ)q^{(k)}(x−θ)dθ with the sign +; q^{(k)} = (1+s²)q_k(s), degree exactly k; the last contradiction |
| End of the proof | PART2, Section 7 | same; order a, i_0, L_1, i_1; the absorption is right (≤ ¼); γ depends only on δ |
| Remark 40 (new) | fix 6 | right, also the example for H^∞ (a maximal ½-separated sequence is a ½-net, so ∑(1−\|z_n\|) = ∞) |
| Section 11, proof of Corollary 6 | `GEOMETRIC-FORM.md` | right with all constants: 16π³/A, A = 2 + 32π³/δ, δ/(2π²); ζ = min(¼, c/(16π²)), D_E ≥ cζ/(2(A+1)²); K²A, K^{−4}c |
| Remark 41 (new) | derived | right: 1/16 and ¼; the two conditions are equivalent, with (2A, c/16) in one direction and (A, min(1,4c)) in the other |
| Remark 42 (new) | derived | right: log 2 − ½ ≥ 1/8; also the pairs that contain a b_k with k < k_0 |
| Example 21, second half (new) | derived | right: the gaps in (b_{j+1},b_j) fill this interval and have lengths ≤ ζ_j = exp(−1/d_j), so they contribute at least d_j·(1/d_j) = 1 for each j. E ∉ U by Theorem 2(a), E ∉ S_3 by Section 6.4, because ζ_j → 0 |
| 1.4: "together they are not sufficient for E ∈ U" | Example 21 | right |
| 1.3: complete data, C¹(E), "much more delicate"; Beurling–Carleson sets are not in U | GAFA 5, pp. 530, 532 (0.3.3), 533 (Theorem 1), 540 (1.5.2) | right |
| Provenance | this report, `PART2-RESPONSE.md`, `CHECK-GEOMETRIC-FORM.md`, `PROOF-SOURCES-v8.md` | K1–K4 |

### 9.3 The six fixes of Section 7

| Fix | Entered |
|---|---|
| 1. the remark after the proof needs Δ(E) > 0 | yes: the remark is left out; Δ > 0 is assumed in the first sentence of Section 10 |
| 2. E_* = ∅ separately | yes: first paragraph of Section 10 |
| 3. Λ fixed once for each parameter | yes: first sentence of 10.7 |
| 4. clash N(A,L) / N(W) | yes: N(W) is now V_near(W) |
| 5. the gap of the quotation concerns U and stays open | yes: 1.1, last paragraph; abstract and 1.4 say that the question for U stays open |
| 6. context: complete data, why pairs are enough, contrast to H^∞ | yes: 1.3 and Remark 40 |

Recommendations 7 (all pairs of E; geometric form) and 8 (second proof) are entered, too. Recommendation 9 (growth of the constant) is rightly left out, because it has no written proof.

### 9.4 Forbidden sentences

Searched in the `.tex`, every hit read in its context. None of these occurs: "solved"; "the structure of U and S_3 is described"; "completely described"; "no characterization of U or of S_3 is known"; "do not characterize U or S_3"; "it is not known whether … also sufficient"; "only the sets with countably infinite E_* stay open"; "this paper does not answer it". The hits of "characterize", "stays open", "no characterization of U is known" and "countably infinite" are true sentences.

### 9.5 Corrections, exact text

Each old text occurs exactly once in 096c55ee… (the second old text of K2: in the two builds of 19:15 UTC).

**K1 (necessary; closes the gate on me).** Old:
```latex
\gate{Open: the second agent has not yet read Sections~\ref{sec:suff} and~\ref{sec:geom} and the new passages in their present wording.}
```
New (true now, for the versions with and without U):
```latex
The second agent also read Sections~\ref{sec:suff} and~\ref{sec:geom}, the new parts of Section~\ref{sec:necessary}, the second half of Example~\ref{ex:neither} and the new passages on $S_3$ in the abstract and in the introduction in their present wording, line by line, and found no error.
```

**K2 (necessary; the gate on the reconstruction; the coordinator knows the facts).** Old, 18:24 build (not exact: one of the two agents also had a hint, `kickoffs/p128_S3_hint.txt`; by the coordinator's notes both ended without a result):
```latex
\gate{Open: two reconstructions of Theorem~\ref{thm:necessary}(a) by other agents, which saw only the statement, are running.}
```
Old, 19:15 build (exact):
```latex
\gate{Open: another agent, which saw the statement and one sentence of hint, works on a reconstruction of Theorem~\ref{thm:necessary}(a).}
```
New, if no reconstruction is finished (the text that the writer has prepared; it is right):
```latex
Theorem~\ref{thm:necessary}(a) was not reconstructed by another agent from its statement.
```
New, if the agent with the hint has a complete proof and somebody has read it (this describes `kickoffs/p128_S3_hint.txt`; to be adapted if the agent saw another text):
```latex
Another agent, which had not seen this proof, proved the sufficiency in Theorem~\ref{thm:necessary}(a) again. It saw the statement, the statements of Lemmas~\ref{lem:reform} and~\ref{lem:positive}, Proposition~\ref{prop:lower} and Corollary~\ref{cor:only}, and one sentence of hint, which names the duality argument, the randomly shifted dyadic arcs and the compactness argument for a single Whitney arc.
```

**K3 (necessary; accuracy about my audit: fix 1 was a false remark, not presentation).** Old:
```latex
the changes that it asked for concern only the presentation, and they are made here.
```
New:
```latex
the changes that it asked for concern the presentation and one remark, which is left out here, and they are made.
```

**K4 (question to the writer).** "The fourth agent checked the proof in Section~\ref{sec:suff}, Corollary~\ref{cor:geom} and the second proof line by line and found no error." `CHECK-GEOMETRIC-FORM.md` (17:49 UTC) covers Corollary 6 and the second proof, and it says that it does not cover Theorem C. `PROOF-SOURCES-v8.md` (18:26 UTC), Part A, says that Sections 10.1–10.6 and Lemmas 30–37 were read line by line and that the constants were derived again. For Lemma 38, Steps 1, 2, 3(i), (ii), (iv), for Lemma 39 and for the end of the proof I found no record of a check. If the writer has checked these parts, too, the sentence stays as it is. If not, old:
```latex
The fourth agent checked the proof in Section~\ref{sec:suff}, Corollary~\ref{cor:geom} and the second proof line by line
```
new:
```latex
The fourth agent checked Lemmas~\ref{lem:kW}--\ref{lem:cut}, Corollary~\ref{cor:geom} and the second proof line by line
```

**K5 (optional, wording).**
(a) Lemma 38, end of Step 4: `$|P_n|\ge w/2A$` → `$|P_n|\ge w/(2A)$`.
(b) Provenance: `the uniqueness statement at the end of Lemma~\ref{lem:compact}` → `the uniqueness statement in the proof of Lemma~\ref{lem:compact}`.
(c) Lemma 38 is stated for every open arc W, but d(Q,W) and 𝒬_near(W) were defined for W ∈ 𝓕 only: `let $W\subset\T$ be an open arc with $|W|\le\pi/2$, let $\sigma$` → `let $W\subset\T$ be an open arc with $|W|\le\pi/2$ (we use the notation $d(Q,W)$ and $\mathcal Q_{\mathrm{near}}(W)$ for all such arcs), let $\sigma$`.

*The sheet.* `SHEET-TEXT-3.md` (18:46 UTC) was not part of the order, and I did not check it. One of its gates is closed by this section: "(2), last clause" (second half of Example 21). There `was added by the agent that wrote the paper and has not been audited yet` → `was added by the agent that wrote the paper and passed the hostile audit`. The sentences "the blind reconstruction of (1) by two other agents, which see only the statement, is running" need the same correction as K2.

### 9.6 Computations

`audit-part2/paper-v8/v8_checks.py`, output `v8_checks.txt`, one core, 2 min 15 s; consistency tests, not proofs. No violation.
* Lemma 38: the formula for g in Step 3(iii) for k ≤ 4 (relative error ≤ 1.2·10^{−28}), the formula for 4πR_v in Step 4 for k ≤ 3 (≤ 2.6·10^{−33}), q^{(k)} = (1+s²)q_k(s) for k ≤ 7 (≤ 4.6·10^{−41}).
* Remark 26: largest quotient 0.405 (bound 1). Remark 41: 10⁶ gaps, values 0.118 to 0.248 for |ℓ| ≤ ρ (bounds 1/16 and ¼), at least 0.118 for |ℓ| > ρ (bound 1/16). Remark 42: 0.193 (bound 1/8).
* Section 11(a): 540 combinations of a pair and A on four countable sets of Section 6.1, largest quotients 0.235 and 0.013 (bound 1). Section 11(b): 4·10⁵ single gaps, smallest quotient 1.06 (bound 1).
* Example 21: the contribution of each interval is at least 1.

### 9.7 Limits

I know the audited texts, and Corollary 6 and the second proof in Lemma 38 are my own; for these two I am not an independent reader (the first agent checked Corollary 6, the writer of the paper checked both). Sections 2–8, 9.2 and 12 are the same as in ca6efcbc…, which I had audited, except for the second half of Example 21 and one new label; I read them, but I did not derive them again. The passages on U in the other version, the sheet and the statements in Provenance on the work of other agents beyond the logs named in 9.2 are not checked. No human has checked anything.
