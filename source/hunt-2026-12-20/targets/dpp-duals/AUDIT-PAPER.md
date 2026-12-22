# Audit of the paper on P014 (Dunford-Pettis property and duals)

Referee's report, 22 December 2026, 10:05 UTC.

**Version read**

| file | SHA-256 |
|---|---|
| `papers/p014-dunford-pettis-property-duals.tex` (468 lines) | `62299dc73317a7527c7f62aa214084b663b8bf747beceefd6f4067647b756433` |
| `papers/p014-dunford-pettis-property-duals.pdf` (10 pages) | `32b4565e669ec2daa3a627f1e4b805668974afa500dc5601be4f46af8eea69b2` |
| `problems/p014-l-x-n-dpp-l-x-n-dpp/problem.tex` (the sheet) | `1f1da6db363d7ea4b9b27ca37f22fb708ac293be4754e301d553554f709d7190` |

The text of the PDF is the text that I get when I compile this tex file. The compilation gives no warnings.

## 1. Verdict

**VALID WITH MINOR FIXES.** All fixes are changes of wording. No statement, constant or step of the proof has to be changed.

- I derived every step of the paper twice by hand, including the six shortened ones. I found no gap.
- My tests of the finite inequalities pass (section 5).
- Theorem 2 of the paper is exactly the theorem of the sheet (section 2).
- The credit is right, and nothing is claimed beyond what is proved (sections 6 and 7).
- The author has a draft of the next version. I checked its changes too: the verdict also holds for it (section 9).

## 2. Paper against sheet

| | sheet, lines 83-85 | paper |
|---|---|---|
| space | real functions on {0,1}^L, L >= 1, dimension 2^L | the same (lines 87-91) |
| norm | V_s = (V_s0+V_s1)/2 + \|V_s0-V_s1\| / (8(\|s\|+1)) | V_s = F_eta(V_s0,V_s1), eta = 1/(4(\|s\|+1)), F_eta(a,b) = (a+b)/2 + (eta/2)\|a-b\|; the same |
| conclusion | the sum of the X_L has the DPP, the sum of the X_L^* does not | the same (Theorem 2, lines 111-113) |
| complex scalars | true | Remark 16, with proof |

## 3. The six shortened steps

**(1) Lemma 4, lower 2-estimate (lines 136-146). Correct.**
Put c = (1-eta)/(1+eta) and x = b/a in [0,1]. Then (1+cx)^2 - (1+x^2) = x(2c-(1-c^2)x) >= x(2c-1+c^2), which is >= 0 for c >= sqrt2-1. The paper has c >= 3/5. The product of the factors (1+eta_l)/2 is tau_L.
A second proof, by duality: the dual norm satisfies V*_s = max(V*_s0+V*_s1, (2/(1+eta)) max(V*_s0,V*_s1)), and (x+y)^2 <= 2(x^2+y^2) <= (2/(1+eta))^2 (x^2+y^2), since (1+eta)^2 <= 2.
So |b|_2 bounds the norm of sum b_t w_t for every family of pairwise different leaves. Combs are not needed.

**(2) Proposition 6, trees of depth 2N (lines 160-186). Correct.**
- |T_2N| = 4^N, and N^2 4^-N <= 1/4 for all N >= 1. So the probability is even >= 3/4, and the factor 2 in (3.2) is safe.
- (u_i) is the image of the unit vectors of l_2 under a bounded operator. This uses only that the leaves in omega are pairwise different.
- For |F| = n and 4^m <= n, Lemma 5 needs m <= 2N and F inside {1..N}. Both hold for almost all N along the free ultrafilter.
- The weak nullity of (v_i) is tested against the bidual (W')**, as it must be. It follows because all averages over n indices are uniformly small.

**(3) Lemma 7, almost additivity (lines 196-228). Correct.**
- Identity (4.3) and the formulas for D_a, D_b and D_a+D_b hold (by hand, symbolically, and in exact arithmetic).
- r = lambda p + (1-lambda) q is a convex combination of admissible weights. So D_a, D_b >= 0, and the factors 1-delta(1-lambda)^2 and 1-delta lambda^2 may be replaced by 1.
- r_i >= 3/8 gives the factor 8/3. Completing the square gives (16/9) eta^2/delta.
- sum r_i A_i <= a+b <= (4/3) Phi(a,b) needs delta <= 1. This holds, since delta_0 = pi/sqrt24 = 0.641. The constant is 64/27 = 2.37 < 3.
- For l > m we have delta^2 >= 4 eta_l^2, so 3 eta_l^2/delta <= (3/4) delta < 1. The sum over l > m is (3/4) delta.
- (1-(3/4)delta)(1-delta/4) = 1-delta+(3/16)delta^2 >= 1-delta.
- **Uniformity in L:** delta_m is defined by the infinite sum over l > m. The levels are counted from the root. So the constant depends only on m.
- Size of the constant: in my first audit the exact worst loss for L = 12 was at most 0.98 times (sum_{m<l<=12} eta_l^2)^(1/2). The paper allows 2 times the larger number with the infinite sum.

**(4) Lemma 12, counting instead of a Radon measure (lines 301-335). Correct.**
- nu(union) >= sum nu(N_p) - sum_{p<q} nu(N_p and N_q) holds for finitely additive measures. With K kappa >= 2c and kappa' = c/K^2 the right side is >= 2c - c/2 > c.
- The step is repeated with the sets N_{k_1} and N_k and with the new constant kappa' > 0. All finite intersections get positive measure, so an ultrafilter contains all these sets.
- The indices i_k are pairwise different, so (xi^{i_k}) is weakly null and Lemma 9 applies.
- The end is eps/4 + eps/6 = 5eps/12 < eps/2.

**(5) Section 7, a measure for each piece (lines 337-418). Correct.**

Order of the choices:
1. rho, eps = rho/20, nu, kappa (Lemma 10), theta and M_i (Lemma 12), C = ||theta||, and all g^i. These are fixed before the induction.
2. d_j is given, and it does not depend on n. Then m is chosen from j and d_j alone, by (7.3).
3. For all n at once: G_n, the measures Q_I, v_I > 0, l_I, K_n. There are at most d = 2^m d_j pieces, and at most d_j of them in one [s].
4. The operators A and Gamma, with norms at most 2^m and d. They do not depend on i.
5. i = i_{j+1}, by the DPP of l_infinity. The operator K was fixed before, as needed.
6. f^{j+1}, the new partition, and d_{j+1} = floor(d(2C/eps+1)), again independent of n.

Constants:
- l_I(theta_n) = 1 by optimality of Q_I for theta_n 1_I, and |l_I(u)| v_I <= V_s(u 1_I) because Q_I is admissible.
- V_s(K_n u) <= (1-delta)^(-d_j) V_s(u) <= 2 V_s(u). This is (7.4) for h_I = |u| 1_I.
- (7.7) holds because l_I sees only the piece I. So Lemma 8 applies to each piece with its own measure, and (7.4) joins the pieces. This gives (a) with 1+2^(-j-2).
- n < m: every piece in [s] is a point, K_n is the identity and f^{j+1}_n = 0.
- (b): rho - eps - 3eps - 6eps = rho - 10eps = rho/2.
- End: prod(1+2^(-k-1)) <= e^(1/2) < 2, so rho/4 <= (rho/16C) 2C = rho/8, a contradiction.

**(6) Lemma 3, other sequences by complementation (lines 117-123). Correct.**
J and R have norm <= 1, RJ = id and J*R* = id. The index set is countable, so different L'_k >= L_k exist. phi_i(x_i) = (R*phi_i)(J x_i) moves the property from the large sum to the small one. Proposition 6 uses the contrapositive for the sum W', in which the same space occurs many times.

## 4. The rest of the paper

Correct: (F1)-(F3), (2.4), (2.5), Lemma 5, (4.4), Lemma 8 (needs delta_m < 1), Lemma 9 (van Neerven's Theorem 4.2 covers the non-metrizable compact set that is needed), Lemmas 10 and 11 (constant 9/16; the case of a fixed ultrafilter is treated), and Remarks 14-17.

## 5. Tests

My own code: `audit/t6_paper.py`, output `audit/t6_paper.out`. It ran with two seeds, and all 58 checks pass.

| part | what | result |
|---|---|---|
| Lemma 4 | exact fractions L <= 6; dual norm L <= 12 (recursion checked against a linear program) | ratio <= 1, equality for one leaf |
| Lemma 5 | exact for small n; simulation up to L = 16, n = 4^8 | at most 0.71 of the bound (1+2^m n^(-1/2))/Pi_m |
| Prop. 6 | P(pairwise different) exact for N <= 60; (3.2) exact for N = 2, 3 | true |
| (4.2) | every line of the proof exactly at 3000 points; optimizer for the worst constant | worst constant 0.993; proof 64/27; paper 3 |
| Lemma 7 | adversarial climbing, L = 9 | loss/delta_m at most 0.32 |
| (4.4), Lemma 8 | 3000 and 6000 random trees; climbing for Lemma 8 | (4.4) true; growth in Lemma 8 at most 1.45 for m = 0, allowed 4.57 |
| Section 7 | whole induction steps on explicit trees; one step with the true weights and the true m = 46 on trees of depth 55 | every identity and bound true |
| Lemmas 11, 12 | constant 9/16; counting claim | true |

## 6. Credit and citations

I compared every citation with its source; for Talagrand's paper I used two papers that report on it. All page and theorem numbers are right.

| cited | checked against |
|---|---|
| Bo81: definition p. 265, Theorem 1 "our main result", Lemmas 3-5, p. 268, p. 270 (l_2), Remark 4 p. 272 (quote exact) | page images |
| "follows the plan of Section 2" | right: control measure, control function, martingale differences, Riesz products, pp. 266-269 |
| Talagrand 1983: norm on a tree, random nodes, E* Schur, C([0,1],E) and L^1([0,1],E*) fail the DPP | Rodriguez, arXiv 1611.07199, Section 2.1; Gonzalez-Gutierrez, introduction |
| "nodes of level n span a 1-complemented l_2^(2^n)" | checked from the norm |
| CG94: Example 4, Question 1 on p. 7 | page images; one symbol of the quotation differs, see fix 3 |
| "We found no earlier answer" (line 64) | agrees with the search of my first audit (`AUDIT.md`) |
| Gr53: pp. 136-138, Theoreme 1 on p. 139, complex spaces | journal PDF |
| GG01 Corollary 11 (arXiv numbering); van Neerven 4.2, 4.46, 4.53 (arXiv v8, second edition) | sources |
| CM97 pp. 107-109: the DPP is not mentioned | OCR text, found independently |

## 7. Are the claims covered?

Yes, all of them: the converse implication, complex scalars, other sequences and weights, the l_1-sum U, no uniformly complemented l_2^k, and "an unconditional basis is not enough". The paper says openly that it gives no criterion, that Ta83 was read only in part, and that no human has checked the proof.

## 8. Required fixes

1. **Line 38 (abstract).** The abstract computes the norm "from the leaves to the root" with the map "on level l", but it does not say that l is counted **from the root**. Counted from the leaves, it is another norm. For that norm the averages of random leaves do not become small (test part G: 0.66, 0.78, 0.86, 0.89 for L = 8, 12, 16, 20 with n = 256), so the proof of the first half fails. Write: "... and applying the map (a,b) -> ... on level l, counted from the root".
2. **Line 67 (The idea).** By (2.3), the weights (1 +- eta_l)/2 belong to a node of length l-1, not "of level l". In line 70, "level n" means words of length n. Write: "but where a node of length l-1 splits, its two halves get the weights ...".
3. **Line 61 (quotation of CG94).** The source prints l_infinity(l_n^1). The paper has l_infinity(l_1^n). A quotation should keep the notation of the source: `\ell_\infty(\ell_n^1)`. The sheet has the same deviation (lines 42 and 68).
4. **Lines 440-445.** Remove the internal comments (TODO, CONSTRUCTOR.md) before the source is published. In their place, say which version was checked. A sentence that I accept for the version above: "This version was checked line by line by a second AI agent acting as a hostile referee, who found no gap. A longer version of the proof passed the same check and a blind reconstruction by another AI agent." The second sentence relies on the label of the sheet.

## 9. The author's next draft

On 22 December, 09:53 UTC, the author had a draft of the next version in `/tmp/p014/next/`: tex SHA-256 `0b46925fb5a484859170047021a836753e2c065a3f1c54687808b4d48a9d44d2`. I compared it line by line with the version above and read its whole proof again.

- All changes are changes of wording or notation (for example R becomes P in Lemma 3, and K becomes q in Lemma 12). They bring in no error. The statements and the constants are the same.
- Fixes 1 and 2 are made. The internal comments of fix 4 are gone.
- **Fix 3 is still open** (line 61 of the draft).
- **The new Provenance (lines 427-429 of the draft) says more than I can confirm.** It mentions the blind reconstruction and a Lean verification of Theorems 1 and 2 with their complex versions. The coordinator has to confirm both. The paper links to the folder `lean/` of the repository, so this folder must be public when the paper appears.
- The sentence "the shorter proof printed here was then checked again by the auditor" is true for this draft.

## 10. Suggestions (optional)

- **Line 427 (Remark 15).** The argument "the sum has the DPP, so the spaces contain no uniformly complemented Hilbert spaces" is Bourgain's. Add "cf. [Bo81, Remark 2, p. 271]".
- **Line 262 (Lemma 10).** To get i_k > i_{k-1}, choose nu(M_k) so small that |phi_i|(M_k) <= 3^(-k) gamma for all i <= i_{k-1}.
- **Line 386.** Say that (7.4) is used for h_I = |u| 1_I. (The draft of section 9 settles this.)
- **Line 73.** "natural additional assumptions". Trivial ones are known, for example spaces uniformly isomorphic to l_1^k or to l_infinity^k.

## 11. Not checked

- The full text of Talagrand 1983. I know it from its abstract, its list of references and the two papers above.
- The Lean files, `BLIND.md`, and the scripts of the constructor and of the author. I did not read or use them.
- The literature search of my first audit was not repeated in full. A short new web search on 22 December found no earlier answer.
- The infinite steps (weak convergence, ultrafilters, Grothendieck's theorem) were checked by hand only. For j >= 1 the true m in (7.3) is at least 10^32, so there I tested only the general inequalities.
- Any version of the paper other than the two with the hashes given here.
