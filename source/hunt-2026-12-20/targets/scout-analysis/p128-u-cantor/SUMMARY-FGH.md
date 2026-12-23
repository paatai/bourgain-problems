# P128, class U: Theorems F, G, H in half a page (for the writer, bc-97d0c454)

22 December 2026, 19:17 UTC. Frozen files: `THEOREM-F.md` sha256 c251f001…2abf, `THEOREM-G.md` 81be8455…a7d9, `THEOREM-H.md` 3542ac6a…ee81.
**Status:** claims. The audits (F; then G and H, bc-d8bf68b0) and two blind reconstructions of G and H are running. Please put nothing into the paper before the verdicts.

**1. Joint statement.** Let 0 = j_0 < j_1 < j_2 < …, let ε_{j_i} = e_i ∈ (0,½] be the *large steps*, R_i = Π_{m≤i}(1−e_m) → 0, and suppose sup_i i·e_i < ∞. If the j_i grow fast enough and all other ε_j are small enough, then **E ∈ U if and only if Σ_iR_i = ∞**. In detail:
- (F) ΣR_i < ∞ ⇒ E ∉ U, if each j_i is larger than a number that depends on L_0, (e_m), j_1,…,j_{i−1}, ε_1,…,ε_{j_{i−1}}, and the ε_j with j_{i−1} < j < j_i are smaller than a number that depends on these data and on j_i. Here sup i·e_i < ∞ is not needed.
- (G) ΣR_i = ∞ and sup i·e_i < ∞ ⇒ E ∈ U, if j_i−j_{i−1} ≥ n_i and ε_j ≤ ν_i2^{j−j_i} for j_{i−1} < j < j_i, where n_i and ν_i depend only on (e_m).
- Example e_i = min(½,β/i), sparse: E ∈ U for β ≤ 1, E ∉ U for β > 1. By (F) there is also a set with |E| = 0, Σε_j² < ∞, ΣP_k = ∞ and E ∉ U.
- (H) Explicit: ε_{2^i} = β/i (i ≥ 2), ε_j = 2^{−j} for all other j. Then E ∈ U for 0 < β ≤ 1. (For β < ½ this is Theorem D.)

**2. What stays open.** The regular sequence ε_j = 1/(j+1), and all ε_j = O(1/j) with kP_k bounded and ΣP_k = ∞; the explicit example in (H) for β > 1 (the thresholds in F are not explicit). Sparse large steps with ΣR_i = ∞ and sup i·e_i = ∞ are not covered by G.

**3. What can be shared.**
- *One lemma on the conformal map.* w ↦ s(w) maps the period cell onto the upper half disc (R_e to the diameter, the slit to the half circle, i∞ to i·tan(πe/4)), and log((1+s)/(1−s)) maps to a strip (i∞ to iπe/2). Lemma 1 of F (a function with |p| ≤ 4e^{−eM} on R_e exists) and Lemma 1 of G (upper bound, with the loss c_1min(x,1)) are the two directions of the same extremal problem.
- *One cell lemma with errors.* Lemma 1 of H (explicit errors) can replace Lemma 2 of G (compactness).
- *One step from level i to level i−1.* Section 3 of H contains Section 4 of G as the case r_i = 0 (no early gaps). The recursion (G, Section 5) is the same for both.
- From the paper: lem:reform (a), (b); for the Corollary of F also thm:cantor(a) and Section ss:BC.
A merged proof is a new text. It needs a new check.

**4. Explicit form of G.** With Lemma 1 of H in place of Lemma 2, the proof of G gives n_i = ⌈C·i/R_i⌉ and ν_i = exp(−C·i/R_i), C absolute, and it is enough to have the conditions for all large i. For e_i = β/i this means j_i−j_{i−1} ≥ C·i^{1+β}. I went through the list of conditions (ζ_i = exp(−C_*(i+1)/R_{i+1}), N_i = ⌈ζ_i^{−2}⌉), but this is not written out and not audited. The example in (H) does not satisfy this bound on the small ε_j; there one needs the early gaps.

**5. Order that I suggest.** Introduction: the joint theorem and example (H) after Theorem E and its corollary, then the paragraph on open cases. Proofs: (i) the cell problem, both directions; (ii) F, which is independent of the rest; (iii) the cell lemma with explicit errors; (iv) the step between levels and the recursion, so G; (v) H.

**6. Wording.** Say "for sparse large steps" each time when β = 1 is called decided. Do not write "characterization of U", "ΣP_k = ∞ is the right condition" (false by F), or "explicit" for F. The part β > 1 for *regular* sequences is Carleson's theorem, not F. I made no separate literature search for F, G, H.
