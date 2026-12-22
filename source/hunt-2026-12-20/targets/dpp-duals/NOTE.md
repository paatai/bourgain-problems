# NOTE: P014, target dpp-duals

Written 22 December 2026 (after the first proof on paper, so the plan below is the one that worked). Worker-generated (AI).

**Statement attacked: the full question.** J. Bourgain, On the Dunford-Pettis property, Proc. AMS 81 (1981), 265-272, Section 4,
Remark 4 (read on the page image): "Suppose (X_n) a sequence of finite dimensional Banach spaces such that ⊕_∞ X_n is D-P. Does
⊕_∞ X_n^* then have the D-P property?" The aim is a negative answer: one explicit sequence, with a proof that ⊕_∞ X_n has
the property and that ⊕_∞ X_n^* does not.

**Why this is not constant-chasing.** The answer is yes or no. No constant matters.

**Plan.**
1. Failure for the duals: random normalized atoms y_{t_i} ∈ X_n that are weakly null only in the mean, and functionals w_{t_i} that are
   weakly null for every choice of the random points.
2. The property for ⊕_∞ X_n: Bourgain's proof for ⊕_∞ L^1 (control function, martingale differences, Riesz products), with
   near additivity of the norm far from the root of a tree in place of additivity.
3. Both are compatible for the tree norm V_s = ½(V_{s0}+V_{s1}) + ½η_l|V_{s0}−V_{s1}| if Ση_l = ∞ and Ση_l² < ∞.

**Known obstacles.**
- The finite sections of Talagrand's space contain uniformly complemented l_2^k, so both sums fail the property.
- Self-similar constructions (iterated or lexicographic products, constant η_l) seem to give the reversed pair as well: the first
  levels can be copied deep inside, and averaging over many copies removes the randomness.
- Symmetric spaces and random signs give no asymmetry between X_n and X_n^*.
- The convex combinations in the definition of weak convergence may depend on the sequence, not on the index n: every constant in
  the Riesz product argument has to be independent of n.

Result: see CONSTRUCTOR.md (claim: the answer is no).
