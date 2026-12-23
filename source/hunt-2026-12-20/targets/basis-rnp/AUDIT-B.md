# AUDIT-B: P003 (basis-rnp), Theorem B and the Corollary of CONSTRUCTOR.md

- Date: 22 December 2026. Auditor: AI referee, separate from the constructor and from the referee of Theorem A. No git command was run and nothing was sent to anybody outside the project.
- **Audited version:** `CONSTRUCTOR.md`, file time 10:51 UTC, 315 lines, sha256 `a67894e60949a1fc3726c96c858baaa6d8e25504a93974bcdc23fb14dbe2d36f`. Copy: `audit-B/CONSTRUCTOR.copy.md`.
  Line numbers below refer to this copy. The hash of the current file was the same at 12:03 UTC.
- Object: Section 5 (lines 174-307), the statement of Theorem B (line 11), the Corollary (line 13), the credits (lines 24-27), Section 6 (lines 309-315).
- My files: `audit-B/check_telescoping_adversarial.py`, `audit-B/check_counting_and_budgets.py` (each with `.out`), `audit-B/zbmath_reviews.py`, `audit-B/openalex_citing.py`, downloads in `audit-B/refs/`;
  `audit-B/note-subspaces-of-L1.md` (a side result of mine, not part of the verdict, see Section 11).
- I also read `AUDIT.md`, `BLIND.md` (both on Theorem A), `LOG.md` and `audit/THEOREM_B_first_check.md`. The check in Sections 3 and 4 is my own.
- Notation: K is the closed bounded convex set of Section 5.3, D_x = {y-x : y in K, ||y-x|| ≥ d}, u^ is the corrected vector of u.

## 0. Summary

**Verdict: VALID WITH MINOR FIXES.** I went through Section 5 four times, line by line, and derived Section 5.4 a second time in another language (Section 4). I found no error and no gap.
Theorem B is correct for real scalars, for separable and non-separable X. The Corollary is correct, given Theorem A. The fixes concern scope, credits and the text.

**What it settles.** Theorem B answers Bourgain's Problem 1 with "yes" for the real Banach spaces that fail the CPCP. This is case I of Bourgain's proof of the decomposition theorem. P003 stays open.

**The three most serious points.** None is an error in the proof.

1. **Scope.** The subspace is shown to fail the PCP, not the CPCP. So the theorem does **not** say that the CPCP, the PCP or the RNP is determined by the subspaces with a basis. The text says this only in line 313.
   Theorem B says nothing about spaces with the CPCP.
2. **Credits and novelty.** Girardi and Johnson (1995, p. 213) state the same conclusion for the spaces that fail the CPCP and have their property (*-K). This is the closest known result and the text does not mention it.
   The cases "X does not contain ℓ_1" and "X fails the CCP" were known too. Four relevant sources could not be opened (Section 8). So "we found no earlier proof" is the most that can be said.
3. **Text and label.** The definition of [T]_N needs three more half-sentences (existence, ranks, order of e and (G,k)), fact (F7) needs a source for its exact statement, and "real" is missing in the statements that will be copied.
   I have not seen a blind reconstruction of Section 5. Until there is one, Theorem B must not carry the label of Theorem A.

## 1. Claim as stated

> **Theorem B.** Let X be a Banach space which fails the convex point of continuity property (CPCP; this is Bourgain's property (*)). Then X has a subspace with a Schauder basis (with basis constant <= 90) which fails the PCP, and hence fails the RNP.
>
> **Corollary.** Suppose that X is a counterexample to P003, i.e. every subspace of X with a Schauder basis has the RNP, but X fails the RNP. Then X has the CPCP and finite cotype. Suppose that X is a counterexample to the PCP version of P003.
> Then X has the CPCP and finite cotype (and X contains l_1, by a theorem of Ghoussoub and Maurey, J. Funct. Anal. 78 (1988), Thm IV.6).

Real scalars (line 3).

## 2. Does it answer the sheet's question?

| Sheet P003 = Bourgain, Studia Math. 67 (1980), p. 136 | Theorem B |
|---|---|
| "PROBLEM 1. If every subspace of X possessing a Schauder basis possesses the RNP, then need X also possess it?" | If X **fails the CPCP** (so it fails the RNP), then X has a subspace with a Schauder basis which fails the PCP (so it fails the RNP). |
| every Banach space X | only spaces that fail the CPCP, real scalars |

- **Answered:** the question for all real X that fail the CPCP. The answer is "yes" there. The conclusion is a little stronger than the question asks: the subspace fails the PCP.
- **Not answered:** all X that have the CPCP and fail the RNP. Such spaces exist (Bourgain, p. 147, note added in proof). With Theorem A the open case is: CPCP, finite cotype, no RNP.
- Bourgain's proof of the theorem on finite-dimensional decompositions has two cases (p. 140-141): I. X fails (*); II. X has (*) and fails the RNP. Theorem B is case I with "basis" in place of "finite-dimensional decomposition".
- For the PCP version of the question Theorem B gives the same: "yes" if X fails the CPCP.

**Suggested label.** Literature status: stays **OPEN**. Project disk: **partial**, as now. Sentences: Section 10.

## 3. Step-by-step check

### Definition of the CPCP and null families (lines 15, 178-186)

1. **CPCP, OK.** The definition of line 15 is Bourgain's property (*) (p. 138-139). It makes no difference whether one takes all bounded convex sets or only the closed ones: if A is convex and K is its norm closure, a weakly open U that meets K also meets A.
2. **(N1), OK.** For each k-tuple F one vector u_F works for a w*-neighbourhood of F in (B_{X*})^k. Compactness gives a finite set. The extra condition |g(u)| ≤ r is allowed because 0 is in the weak closure of D.
   Without G this is Lemme 5.5 of Bourgain's course of 1979 = Lemma 4.5 of Rosenthal, J. Funct. Anal. 76 (1988), who gives this credit.
3. **(N2), (N3), OK.** (N2) also holds if one part is empty, because an empty family is not null.

### Lemma 5, the telescoping lemma (lines 190-202)

4. **Abel summation, OK.** qx = U+V with z_i^0 = 0 and b_i^{q+1} = 0.
5. **Constants, OK.** In units of q||x||: ||U|| ≤ 2 by (c); ||V|| ≤ 3; v ≤ 6 by the lower bound in (b); Σ_i |b_i^t| ≤ v for each t; ||U'|| ≤ 2·2 + 2·6 = 16 by (a) and ||u_i^s|| ≤ 2; ||V'|| ≤ v ≤ 6 by the upper bound in (b). Total 22.
6. **Partial sums, OK.** The cut may lie inside a block t = s. Then (a) is used for the first s-1 blocks and the triangle inequality for the rest. The truncated coefficient sequence of each i has variation ≤ v_i.
7. **Independence and order, OK.** x = 0 gives v = 0, so all b_i^t = 0. The vectors u_i^t may be zero, equal or linearly dependent; the g_i^t are independent all the same. The order inside I plays no role.
8. **The case q = 1, OK.** g_i^1 = u_i^1 + z_i^1. The first sum in ||U'|| is empty. The error 1/q = 1 is useless then, but the lemma is true.
9. **Formula for h_i, OK.** The z-terms telescope to z_i^q/q, of norm ≤ 1/q by (b).

### Lemma 6, the local lemma (lines 206-247)

10. **(5.1), OK.** A weakly open set that meets K has an intersection of diameter ≥ D_0 with A, hence with K. A set of diameter > 2d is not contained in B(x,d).
11. **Good steps, OK.** I is nonempty by (g2). The case H = {0} is allowed by the definition (then all h_i = 0 and all y_i are within e of x); it does no harm.
12. **(A), OK.** Order of the choices: G_t norms U_1+...+U_{t-1}; F and d' from Lemma 3 for G ∪ G_t; then the null set U^t ⊂ D_x; then the corrections u^. All u^ in U_t are killed by G_t. This gives the projections, and Π(1+e_t) ≤ 2 gives (a).
    Condition (a) passes to a subsequence of the U^t: put w_t = 0 for the other t.
13. **(I_p), (II_p), OK.** I read "for all r" as r in (0,d/2), as in the definition of an admissible system.
14. **(B), OK. This is the central step.**
    - Order of the quantifiers: the failure of (I_p) gives G_0, k_0, e_0, q, r_0 before anything is built. Then R = 2kq and a = C(R,q) are fixed. Then U^1,...,U^R are chosen, each (a·k_0,e_0)-null. Only then come the functionals f^S_j, and at the end v_t.
      The f^S_j may depend on all U^t. This is harmless, because the nullity of U^t holds for all k-tuples of functionals.
    - (U^t)_{t in S} is admissible over (G_0,r_0) for each S with q elements, so the failure of (I_p) applies to it. If no average over S has norm ≥ p, any f^S will do.
    - Counting: if q indices t had f(v_t) ≥ p, the average over these q indices would have norm ≥ p. But all q-averages have norm **< p**. So there are at most q-1 such indices, and at most q-1 with f(v_t) ≤ -p.
      For k functionals at most 2k(q-1) < R indices are bad. The number 2k(q-1) alone would not be enough (example in my script).
    - The same vector may occur in several U^t. This does not matter: the U^t are used as separate factors, and u^ may depend on t.
    - ||v_t^|| > d/2 > 0, so (a) makes (v_t^) a basic sequence with constant ≤ 2.
15. **(C) and (F7), OK.** The exact statement is in the literature: *if A is a bounded subset of a Banach space X, A contains no sequence equivalent to the unit basis of ℓ_1, and a is in the weak closure of A, then a sequence in A converges weakly to a.*
    This is Proposition 1.6 (p. 7) of the thesis of Soler Arias (2012), for arbitrary X, with reference to Bourgain-Fremlin-Talagrand and Rosenthal. So non-separable X are covered.
    The reduction in line 246 is also correct: 0 is in the weak closure of a countable subset (Kaplansky; Rosenthal, J. Funct. Anal. 76, after Lemma 4.5), and then one works in its separable closed span.
    One needs v_t^ ≠ 0, so take r < d; for larger r this is even more than (II_p) asks.
16. **Case 1, OK.** p + r ≤ min(e,d) ≤ e, size ≥ d, H = span{v_t^} with constant 2.
17. **Case 2, OK.**
    - y_i = (1/q) Σ_t (x+u_t) is in K because K is convex. **This is the only place where convexity is used.** Its distance from x is ||w_i|| ≥ p.
    - I is finite and nonempty (null families are nonempty). First come U^1,...,U^q, then I, then G', which norms U_1+...+U_q, then the |I|·q vectors z_i^t in the common kernel of G ∪ G'. So the z_i^t are chosen after I is known, and (c) follows from G'.
    - ||u_i^t|| ≤ 1+r ≤ 2, because diam K ≤ 1.
    - Lemma 5 gives a basis of H for every finite I, with the constant 22 independent of |I|, q and the geometry of the spaces U_t. G vanishes on H, because it vanishes on all u^ and z.
    - The error is r + 1/q ≤ e/4 + e/4.
18. **(F6), OK.** James' theorem, applied in the finite-codimensional subspace, which contains ℓ_1.
19. **l(x) does not depend on (G,k,e), OK.** It is d in Case 1 and the fixed p in Case 2. It has no lower bound that is uniform in x. Section 5.4 is needed for this reason.

### Section 5.4 (lines 249-278)

20. **Stable sets, OK.** The set of all states is stable (take G_0 = G, k_0 = k; b-e > 0).
21. **[T]_N and the ranks, OK, but the text is too short.** The smallest set exists: N has the property, and the property passes to intersections. The union of the sets F_s has the property, so it is [T]_N.
    For a state of rank > 0 there is **one** e, and for this e there are steps for **all** (G,k). So in Section 5.5 the pair (G,k) may be chosen after e. This is the order that is needed.
22. **Lemma 7, OK.** (g1) and (g3) pass to subfamilies: H stays the same. For (g2) one uses (N2) with k+k_1: if the "bad" part were (k_1,e)-null, it would be a good (G_1,k_1,e)-step into [T]_N, which was excluded. So the rest is (k,e)-null, and in particular nonempty.
23. **Lemma 8, OK.** The shift b → b_1-c+b keeps e < b, and b-e stays positive. (x_1,c) in N' uses exactly the assumption that w cannot be c-forced. States of N' at distance ≥ w from x_1 would lie in T.
24. **Lemma 9, OK.**
    - The negation is formed correctly. Lemma 8 needs b_{j+1} < a_j; this holds.
    - First coordinates of N_{j+1} are first coordinates of N_j. So all later x_m lie in the ball of radius w_j around x_j. K is norm closed, so the limit y is in K. The state (y,·) is **not** needed in N_j; only y in K and l(y) > 0 are used.
    - e = 2w_{j+1} ≤ b_j/4 < b_j/2 < a_j, so stability may be used at (x_{j+1},a_j) with this e.
    - A good step from y with error w_{j+1} is a good step from x_{j+1} with error ≤ ||x_{j+1}-y|| + w_{j+1} ≤ 2w_{j+1}. The families (h_i), and so (g2) and (g3), are the same.
    - The contradiction l(y) ≤ 2w_j < l(y) is correct.

### Section 5.5 (lines 280-304)

25. **Constants, OK.** c ≤ b_0/4 and c ≤ w/16. b_n - b_0/2 ≥ b_0/4 + c_p > c_p, so Lemma 9 applies to every node with c = c_p. "w ≤ 1" is automatic: T is not empty, so w ≤ diam K.
26. **The trees, OK.** At a node (x,b,z) of rank > 0 one takes the number e of this state, then k = p and a finite G that norms S_{r-1}, then the step. Each step has finitely many successors. If the construction did not stop,
    König's lemma would give an infinite branch with strictly decreasing ordinals. So the tree is finite, and all final nodes are in T.
27. **(5.2)-(5.5), OK.** ||z-x|| grows by at most e in each step, and b falls by exactly e. So ||z_n-x_n|| ≤ b_0-b_n ≤ c. In (5.5) the p functionals are given first, and the branch is then followed step by step, since each family (h_i) is (p,e)-null. The errors add up to b_n-b_m < c_p.
28. **The basis, OK.** P_r has norm ≤ 2, P_r-P_{r-1} has norm ≤ 4, so the partial sums have norm ≤ 2+22·4 = 90. X_0 is infinite-dimensional because it fails the PCP.
29. **X_0 fails the PCP, OK.** Weak neighbourhoods in X_0 are given by functionals in B_{X_0*}; they are extended to X by Hahn-Banach. M_p increases, so every node is treated again at all later stages. ||z_m-z_n|| ≥ w-2c ≥ 7w/8. With (F4), X_0 fails the RNP.
30. **The Remark (lines 306-307), OK.** Sections 5.4 and 5.5 use only that K is closed and bounded and that Lemma 6 holds at its points.

### Text outside the proof

31. **Line 26, incomplete.** "whatever the finite-dimensional structure of the single moves is" is right, but the lemma needs ℓ_1 in X (more exactly: the systems z_i^t in finite-codimensional subspaces).
32. **Line 25, correct but without a source:** "the converse is false" (CCP does not imply CPCP). See Section 8.
33. **Line 312, incomplete:** the open case of the PCP version is also restricted to spaces that are not Banach lattices (Girardi-Johnson, Proposition 5). The referee of Theorem A made the same remark.

## 4. Section 5.4 a second time, in other words

This is my own derivation. It confirms Lemmas 7-9 and may be useful for the final text.

For x in K and e > 0 call a set Y ⊂ K **small at (x,e)** if for some G and k no good (G,k,e)-step from x has all its points y_i in Y.

- (S1) Subsets and finite unions of small sets are small. [If Y_1, Y_2 are small with (G_1,k_1), (G_2,k_2), then Y_1 ∪ Y_2 is small with (G_1 ∪ G_2, k_1+k_2), by (N2).]
- (S2) If ||x-x'|| ≤ δ, then a set that is small at (x,e+δ) is small at (x',e). [A good (G,k,e)-step from x' is a good (G,k,e+δ)-step from x.]
- (S3) Lemma 6: {y in K : ||y-x|| ≥ l(x)} is not small at (x,e), for any e > 0.

Then: N is stable if and only if for all (x,b) in N and 0 < e < b the set {y : (y,b-e) not in N} is small at (x,e). And if (x,b) in N is not in [T]_N, then for all e < b the set {y : (y,b-e) in [T]_N} is small at (x,e).

- **Lemma 7** says that the union of these two small sets is small.
- **Lemma 9.** In the proof by contradiction all first coordinates of N_j lie in B(x_j,w_j). So {y' : ||y'-x_j|| > w_j} is small at (x_{j+1},2w_{j+1}), and by (S2) at (y,e') for some e' ≥ w_{j+1}.
  If 2w_j < l(y), this set contains {y' : ||y'-y|| ≥ l(y)}. This contradicts (S3).

So Section 5.4 uses only (S1)-(S3), the completeness of K and its boundedness. Property (S1), i.e. (N2), is what makes the argument possible.

## 5. Attempts to break it

| Test | Result |
|---|---|
| X = L_1, K = the probability densities (scaled) | For a density x take independent signs ε_n = ±1 for the measure x dt, with ∫ x ε_n = 0. Then x + xε_n is in K, xε_n has norm 1 and tends weakly to 0. So (II_p) holds for all p, and Case 1 applies. The conclusion is trivial (Haar basis). |
| X = c_0 | No ℓ_1, so (C) and Case 1. The conclusion is trivial. |
| ℓ_1-sums of finite-dimensional spaces, also of Szarek or Gluskin type | They have the RNP, so there is no K. The proof stops at its first line (206). c_0-sums contain c_0. |
| finite-dimensional pieces without good bases inside a space that fails the CPCP | Lemma 5 needs only (a), i.e. good projections between the pieces, and never a basis inside a piece. This is the reason why these spaces are no obstacle here. |
| X has the CPCP | Every closed convex bounded K has a point of continuity x. There (5.1) is false, so (A) and Lemma 6 fail **at this x**. It does not help to have Lemma 6 at many other points: in Lemma 9 the limit y may be such a point. |
| K not convex (X has the CPCP and fails the PCP) | One line fails: "y_i = (1/q) Σ(x+u_t) is in K" (line 241). The successive sums x+u_1+...+u_q can be kept in K, but they are q times larger than the averages, and the error 1/q becomes 1. |
| K not convex, but X does not contain ℓ_1 | By (C), Case 1 holds everywhere with l(x) = d, and convexity is not used. So the text contains a proof of the theorem of Ghoussoub and Maurey for ℓ_1-free spaces. This is a good consistency check. |
| RNP instead of PCP, X with the CPCP | One would need "0 is almost a convex combination of the moves" in place of (g2). This property does not pass to one of two parts (example: {v,-v}). So (N2), (S1) and Lemma 7 have no analogue. |
| complex scalars | Only the counting in (B) changes (four directions, constant √2 in p). I see no obstacle, but it is not written, so the statement must say "real". |

I also looked for a known theorem that would contradict Theorem B, and found none. The known spaces with the CPCP and without the PCP (for example the space B_∞ of Ghoussoub, Maurey and Schachermayer, which has a basis) are not affected.

## 6. The Corollary and Section 6

- **RNP version, correct.** If X failed the CPCP, Theorem B would give a subspace with a basis that fails the RNP. If X had no finite cotype, Theorem A(b) would give one. For Theorem A I rely on `AUDIT.md` (valid with minor fixes) and `BLIND.md`.
- **PCP version, correct.** The same with Theorem A(a) (= special case of Girardi-Johnson, Proposition 5). "X contains ℓ_1" is Ghoussoub-Maurey, Theorem IV.6, which we know only as quoted by López and Mena (1997, p. 1183) and by Bossard and López.
  It also follows from the claim itself, by (C) and the Remark (Section 5 above, seventh row). One can add "X is not a Banach lattice".
- These are necessary conditions for a counterexample. No counterexample is known, and the text does not claim one.
- **Section 6, correct.** The CPCP implies strong regularity, and this implies the CCP; so X fails the Krein-Milman property by Schachermayer's theorem (Trans. AMS 303 (1987), Theorem 2.1). A counterexample cannot contain c_0, because c_0 has a basis.
- Line 313 is important and correct: it is not claimed that the subspace fails the CPCP.

## 7. Computations

The claim contains no scripts. My checks support the reading by hand; the verdict rests on Sections 3 and 4.

- `audit-B/check_telescoping_adversarial.py` (74 s, one core): a search for large basis constants in Lemma 5. The norms are polyhedral, U_1+...+U_q and Z are *not* in a direct-sum position, and (a), (b), (c) hold with the constant 2.
  Largest values found: 13.00 for |I| = 2, q = 2; 9.5 for q = 1; 8.0 for |I| = 1, q = 4. The best examples were recomputed in rational arithmetic (12.99 for the rounded data). The lemma says 22.
  The search of the first check (`audit/check_lemma5_later_version.py`) used tame norms and found only 1.73.
- `audit-B/check_counting_and_budgets.py` (4 s, rational arithmetic): the identities of Lemma 5 (300 random cases); the counting step of (B) (510 cases) and examples that show that R = 2k(q-1) is not enough;
  the budgets of Lemma 9 and of 5.5 (2000 random runs); (N2) for all 1024 splittings of one null family. All correct.

## 8. Literature check

### What was known

| If X fails ... | subspace with a finite-dimensional decomposition | subspace with a basis |
|---|---|---|
| the RNP | fails the RNP (Bourgain 1980, Theorem 2) | open in general |
| the PCP | fails the PCP (Bourgain 1979, Prop. 5.4, as quoted; Rosenthal, J. Funct. Anal. 76) | fails the PCP if X does not contain ℓ_1 (Ghoussoub-Maurey 1988, as quoted), or if X has (*-K), e.g. no finite cotype or a Banach lattice (Girardi-Johnson 1995, Prop. 5). Otherwise open |
| the CPCP | fails the CPCP (Hare 1990); fails the RNP (Bourgain 1980, case I) | fails the CPCP if X is an Asplund space (López 1999) or does not contain ℓ_1 (López-Pérez and Soler-Arias 2011); fails the RNP if X has (*-K) (Girardi-Johnson, p. 213). **Theorem B: fails the PCP, for all X** |
| the CCP | fails the CCP (Girardi-Johnson 1995) | fails the RNP (Wessel 1987, as quoted); fails the CCP if X has (**-K) (Girardi-Johnson, Cor. 4) |

Implications: RNP ⇒ PCP ⇒ CPCP ⇒ strongly regular ⇒ CCP. None can be reversed.

### The closest statements

- **Girardi-Johnson**, Canad. Math. Bull. 38 (1995), p. 213: "In the first case, Bourgain shows that a space failing not only the RNP but also the CPCP has a subspace with a finite dimensional decomposition which fails the RNP.
  It immediately follows from the last proposition that if such a space also enjoys the (*-K)-property, then it has a subspace with a basis which fails the RNP." **Theorem B removes the hypothesis (*-K).**
  P. 211: "We do not know any example of a space which fails the (**-K)-property for all K." For (*-K) they say only that it is strictly stronger; so (*-K) is a real hypothesis.
- **Wessel**, Publ. Math. Univ. Paris VII 28 (1987), 17-32 (Zbl 0664.46017; I read only the review): for a non-Dunford-Pettis operator T from L^1 to X the image of the positive part of the ball contains "a dyadic δ-tree spanned by a basic sequence",
  so X has "a non-RNP subspace of X with a basis, a result which also has been proved by N. Ghoussoub, G. Godefroy and B. Maurey". Theorem B contains this result, because the CPCP implies the CCP, and it adds that the subspace fails the PCP.
- **Hare**, J. Math. Anal. Appl. 147 (1990), 599-603: "Let X be a Banach space which does not have CPCP. Then X has a subspace Y such that Y also does not have CPCP, but Y has an FDD." No bases.

### Is this case called open somewhere?

I found no sentence that isolates exactly "X fails the CPCP ⇒ X has a subspace with a basis that fails the PCP (or the RNP)" as an open problem. The nearest sentences are:

- Girardi-Johnson 1995, p. 207: "It is open whether a space has the RNP (respectively, CCP) if every subspace with a basis has the RNP (respectively, CCP)."
- López, J. Math. Anal. Appl. 239 (1999), 264-271 (first page): "The long-standing question of whether the RNP (resp. PCP, CPCP) is determined on subspaces with bases is still open."
- López-Pérez and Soler-Arias, Extracta Math. 26 (2011), Remark 2: "It is unknown if PCP is basically determined, that is, it is a well known open problem if every Banach space failing PCP has a subspace with a Schauder basis and failing PCP".
- Soler Arias, thesis, Granada 2012 (hdl 10481/21726), p. 55: "también es un problema abierto si la CPCP está determinada por subespacios con base". This question is **not** answered by Theorem B.
- López-Pérez and Soler-Arias, Studia Math. 219 (2013) (arXiv:1309.3862): "It is a well known open problem [1] if PCP (resp. RNP) is determined by subspaces with a Schauder basis."

### Does Theorem B follow quickly from known results?

No. The new territory is: X fails the CPCP, contains ℓ_1, has finite cotype, and (*-K) is not known. If X fails the CCP, only the failure of the PCP is new. A test case is the Bourgain-Rosenthal subspace E of L_1 (Israel J. Math. 37 (1980), 54-75; I read only the abstract).
E fails the RNP and has the strong Schur property. So it has the CCP and contains ℓ_1, and it has cotype 2 as a subspace of L_1. As far as I can see, none of the older theorems applies to E directly. E fails the CPCP (Section 11, remark 2), so Theorem B applies.
(E may have a basis itself; I did not check this. The point is only which general theorem applies.)
The telescoping device of Lemma 5 is short, but I found no precursor (web searches with several formulations; I did not look through the literature on bases systematically).

### What I read, and what I could not read

- Read in full or at the cited places: Bourgain 1980; Girardi-Johnson 1995; Rosenthal, Adv. Math. 70 (1988) and J. Funct. Anal. 76 (1988); Rosenthal-Wessel, Pacific J. Math. 136 (1989); Schachermayer, Trans. AMS 303 (1987);
  Ghoussoub-Maurey-Schachermayer, Trans. AMS 317 (1990); Hare 1990 and his thesis; López-Mena 1997; Bossard-López; López-Pérez, arXiv:0902.3422; López-Pérez and Soler-Arias 2011 (Extracta) and 2013; the thesis of Soler Arias; Girardi's thesis (1990);
  Argyros-Petrakis (Strobl 1989, LMS Lecture Notes 158, pp. 5-23); Argyros-Deliyanni, Pacific J. Math. 155 (1992) and arXiv:math/9201222; Pavlakos-Petrakis, arXiv:1103.0366; Petrakis 1996; Bellenot 2006; Deville-Godefroy-Hare-Zizler 1988.
  Argyros and Deliyanni treat sets that fail the PCP (their Section 2), but only with a convex version of a finite-dimensional decomposition, not with a basis.
- Only first page, abstract or review: López 1999; López-Pérez and Soler-Arias, J. Math. Anal. Appl. 378 (2011) and Israel J. Math. 191 (2012) (the thesis contains these results); Wessel 1987; Ghoussoub-Maurey, Lecture Notes in Math. 1166 (1985), and Illinois J. Math. 34 (1990);
  Ghoussoub-Maurey, J. Funct. Anal. 78 (1988) (abstract; it does not mention bases).
- **Not accessible:** Ghoussoub-Godefroy-Maurey-Schachermayer, Memoirs AMS 378 (1987); the manuscript of Ghoussoub-Godefroy-Maurey (1985); the text of Ghoussoub-Maurey, J. Funct. Anal. 78 (1988); Bourgain's course of 1979; Wessel's paper itself.
  The Memoir and the 1985 manuscript are the places where an earlier proof could most easily hide. The table of contents of the Memoir (AMS page) has no chapter on bases or decompositions.
  None of the later papers that quote these sources (López-Mena, Girardi-Johnson, Hare, López-Pérez and Soler-Arias) credits them with such a result, and these authors call the general question open.
- Also searched: 66 records of zbMATH on the point of continuity property, strong regularity and the RNP (reviews read); the titles of the 261 works that cite one of 23 of the papers above (OpenAlex, list in `refs/`), with a look into those that seemed relevant; arXiv papers of 2023-2026 on these properties. No statement like Theorem B.
- The web search tool sometimes adds a machine summary which asserts the statement as known. It names no source, and the papers it links do not contain it. I ignored it.

**Conclusion.** I found no earlier proof of Theorem B, and no sentence that claims it. The word "new" rests on this search only.

## 9. Required fixes

Line numbers of the copy. None changes the mathematics.

1. **Scope (lines 11-13, 24-27).** Say next to the theorem that the subspace is shown to fail the PCP only, and that it stays open whether the CPCP is determined by the subspaces with a basis (known if X does not contain ℓ_1).
2. **Credits (lines 24-27).** Add Girardi-Johnson, p. 213 (the same conclusion under (*-K)); Hare 1990; López 1999 and López-Pérez and Soler-Arias 2011; the full reference of Wessel, with the remark that the review also credits Ghoussoub, Godefroy and Maurey.
   State that the paper of Wessel and Theorem IV.6 of Ghoussoub-Maurey are quoted from other sources and were not read, and that Memoir 378 was not available to us.
3. **"Real"** in Theorem B and in the Corollary, not only in line 3.
4. **[T]_N (lines 256-257 and 289-290).** Add: the property passes to intersections and N has it, so [T]_N exists; [T]_N is the union of the F_s; the number e belongs to the state, and G and k are chosen after it.
5. **(F7) (line 246)** needs a source for the exact statement: arbitrary Banach space, bounded set, weak closure (for example the thesis of Soler Arias, Prop. 1.6). **(N1) (line 180):** credit Bourgain's Lemme 5.5 (1979), as quoted by Rosenthal.
6. **Ranges.** (I_p): r in (0,d/2). (C): r < d, so that v_t^ ≠ 0. Case 1 uses (II_p) with r = min(e,d)/2, which can be d/2; this is fine, because (B) works with min(r,r_0) < d/2.
   The space {0} counts as a space with a basis. "w ≤ 1" in line 282 is automatic; say why.
7. **Line 25:** source for "the converse is false": Ghoussoub-Maurey-Schachermayer 1990, Section VI ("A strongly regular Banach space failing the C.P.C.P.").
8. **Line 26:** the telescoping lemma needs ℓ_1 in X.
9. **Line 13 and Section 6:** mark Theorem IV.6 of Ghoussoub-Maurey as quoted, or use (C) and the Remark instead; add "not a Banach lattice" for the PCP version.

Recommended, not required: use the language of small sets (Section 4 above) for Section 5.4. It makes the order of the quantifiers visible.

## 10. Label and public sentences

**Label.** Partial result; the proof was generated by an AI system; it passed one hostile audit by another AI worker; not checked by a human. `LOG.md` says that a blind reconstruction is running; I have not seen a result.
The words "passed hostile audit and blind reconstruction" may be used for Theorem B only after that reconstruction is finished and agrees.

**Public sentence that I accept for the sheet (at most four lines):**

> Every real Banach space that fails the convex point of continuity property (CPCP, Bourgain's property (*)) has a subspace with a Schauder basis that fails the point of continuity property, and hence the RNP.
> So a counterexample to Problem 1 must have the CPCP and finite cotype; the problem stays open.
> (For spaces that fail the complete continuity property, a subspace with a basis that fails the RNP was found by Wessel (1987) and by Ghoussoub, Godefroy and Maurey. We found no earlier proof of the general statement.)

If the sheet has room for one more sentence of credit: "Girardi and Johnson (1995, p. 213) had the same conclusion under an additional local condition, their property (*-K)."

**Sentences that I do not accept:**

- "The CPCP is determined by the subspaces with a basis." Not proved: the subspace fails the PCP only.
- "The PCP (or the RNP) is determined by the subspaces with a basis." Open for spaces with the CPCP.
- "X has the CPCP if and only if every subspace with a Schauder basis has the PCP." The part "only if" is false: B_∞ has the CPCP and a basis and fails the PCP.
- "Problem 1 is solved", "solved in Bourgain's first case" or "solved for a large class of spaces", without the hypothesis "X fails the CPCP" in the same sentence.
- "The first positive result on Problem 1", "the known technique fails here", or "new theorem" without "we found no earlier proof".
- Any version without "real", without a credit for the known special cases, or without the note that no human has checked the proof.

## 11. Side remarks (not part of the verdict)

1. **Banach lattices.** For a Banach lattice X the answer to Problem 1 is "yes" by published results. If X contains c_0, this is trivial. If not, take a separable closed sublattice Y that fails the RNP. Then Y fails the PCP,
   because the two properties agree for closed bounded convex subsets of lattices without c_0 (Ghoussoub-Maurey, Lecture Notes in Math. 1166 (1985), 65-71; I know it from the zbMATH review and from Argyros-Petrakis, p. 20, Remark 4). Now apply Girardi-Johnson, Prop. 5.
   So in the sheet, "What remains", the words "If it is a Banach lattice ... then it also has the PCP" can become "It is not a Banach lattice".
2. **Subspaces of L_1.** Theorem B seems to answer Problem 1 with "yes" for every closed subspace X of L_1, and for every closed subspace of a Banach lattice without c_0. Reason: if such an X fails the RNP, then it fails the CPCP, and Theorem B applies.
   This step follows from two quoted facts: (i) in these spaces every closed bounded convex set with the PCP has the RNP (Rosenthal, Adv. Math. 70 (1988), Introduction, for L^1[0,1]; Argyros-Petrakis, p. 20, Remark 4, for separable lattices without c_0);
   (ii) if X has property (i), then the strongly regular sets in X have the RNP (Rosenthal, same place, Corollary after Theorem 2). The CPCP implies strong regularity.
   The original proofs of (i) were not accessible. So I wrote a direct proof: `audit-B/note-subspaces-of-L1.md`. **It is my own text, nobody has checked it, and it is not part of the verdict.** I found no such statement about bases in the literature.
   It would be a clean second corollary for the constructor's text, after its own check.
3. **The sheet after Theorem B.** The paragraph on a possible counterexample could read: "It has the CPCP, so it is strongly regular and has the CCP; it has finite cotype; it is not a Banach lattice; if it does not contain ℓ^1, then it also has the PCP."
   (If remark 2 is confirmed: "it is not a subspace of L^1 or of a Banach lattice without c_0" can be added.)

## 12. Verdict

**VALID WITH MINOR FIXES** (list in Section 9). Theorem B is correct as stated, for real scalars, and the Corollary follows from Theorems A and B. The result is partial: it settles Problem 1 for the spaces that fail the CPCP and for no other class. I found no earlier proof.
