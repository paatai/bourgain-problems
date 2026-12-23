# Note: subspaces of L^1 and of Banach lattices without c_0

22 December 2026. Written by the auditor of Theorem B (AI). **Not part of the audited claim. Not checked by anybody else.** Real scalars.

**Proposition.** Let X be a closed subspace of L^1(μ), or of a Banach lattice that does not contain c_0. If X fails the RNP, then X fails the CPCP.

**Corollary (with Theorem B).** If such an X fails the RNP, then X has a subspace with a Schauder basis that fails the PCP. So the answer to Bourgain's Problem 1 is "yes" for these X.
For these X the RNP, the PCP and the CPCP are the same property (apply the Proposition also to the subspaces of X), and this property is determined by the subspaces with a Schauder basis.

## What is known

The Proposition is known, as far as I can see. It follows from sentences that I read:

- Rosenthal, Adv. Math. 70 (1988), Introduction: "Suppose that X is a Banach space whose (closed bounded convex) PCP subsets have the RNP. Then the SCSP subsets of X also have the RNP. (It is known that L^1[0,1] is a Banach space with such a property.)" The CPCP implies the SCSP (strong regularity).
- Argyros-Petrakis, LMS Lecture Notes 158, p. 20, Remark 4: "Let X be any separable Banach lattice not containing c_0. In [G-M] it is proved that a closed convex bounded subset K of X has the RNP if and only if it has the point of continuity property."
- Argyros-Deliyanni, arXiv:math/9201222, Introduction: the sets "where RNP is equivalent to PCP in their subsets. Typical example for a such structure are the subsets of L^1(0,1)."

The original proofs (Memoirs AMS 378; Ghoussoub-Maurey, Lecture Notes in Math. 1166) were not accessible. So here is a direct proof. I found no source that states the Corollary (two web searches).

## Proof for X in L^1(μ)

The RNP is separably determined, and the CPCP passes to subspaces. So let X be separable and μ a probability measure on a standard space. Let T: L^1[0,1] → X be a bounded operator that is not representable, i.e. there is no φ in L^∞([0,1];X) with Tf = ∫ fφ ds for all f.
Let I_n(s) be the dyadic interval of length 2^{-n} that contains s, and h_n(s) = 2^n T1_{I_n(s)}.

**Step 1: remove the representable part.** Fix representatives of the countably many functions T1_I. For μ-almost every t the functions s → h_n(s)(t) form a scalar martingale. Its L^1[0,1]-norms increase with n, and their integrals over t are ∫ ||h_n(s)||_1 ds ≤ ||T||.
So for almost every t this martingale is bounded in L^1[0,1], and by Doob's theorem it converges for almost every s. By Fubini, for almost every s the functions h_n(s) converge μ-a.e. to a function φ(s), and ||φ(s)||_1 ≤ ||T|| by Fatou. The map φ: [0,1] → L^1(μ) is strongly measurable.

Put Sf = Tf − ∫ fφ ds and k_n(s) = 2^n S1_{I_n(s)}. Since 2^n ∫_{I_n(s)} φ → φ(s) in norm for almost every s, we have

- (1) k_n(s) → 0 in measure, for almost every s.

The numbers ||k_n(s)||_1 form a bounded submartingale in s. So

- (2) ||k_n(s)||_1 → w(s) for almost every s, with 0 ≤ w ≤ 2||T||.

w is not 0 almost everywhere. Otherwise S1_I = ∫_I k_n ds → 0 for every dyadic I, so S = 0 and φ represents T. Then φ(s) = lim h_n(s) in norm for almost every s, so φ has values in X. This contradicts the choice of T.

**Step 2: the convex set.** Choose c > 0 and a Borel set A of positive measure with w ≥ 2c on A. Let P be the set of all f ≥ 0 in L^1[0,1] with ∫ f = 1 and f = 0 outside A. Let C = T(P). This is a bounded convex subset of X.

*Claim.* For f in P, g_1,...,g_m in L^∞[0,1] and θ > 0 there is f' in P with |∫ g_j(f'−f)| ≤ 2θ for all j and ||Tf'−Tf||_1 ≥ 2c − 4θ.

The claim proves the Proposition: let V be weakly open and Tf in V∩C. V contains a neighbourhood of Tf given by x_1*,...,x_m* in X*. Use the claim with g_j = T*x_j* and a small θ ≤ c/4. Then Tf' is in V∩C and ||Tf'−Tf|| ≥ c. So every weakly open set that meets C meets it in a set of diameter ≥ c.

**Step 3: proof of the claim.** Let s_1, s_2, ... be independent points with density f. By the strong law of large numbers (for bounded real random variables, and for bounded random variables in the separable space L^1(μ)), almost surely the averages of g_j(s_i), φ(s_i), w(s_i) over i ≤ M converge to ∫ g_j f, ∫ φf (in norm) and ∫ wf ≥ 2c.
So we can fix M and s_1,...,s_M such that these errors are ≤ θ, and such that every s_i is in A, is a point of density 1 of A, is a Lebesgue point of the g_j and of φ, and satisfies (1) and (2).

Let e_{i,n} be the indicator function of A∩I_n(s_i), divided by the measure of this set. Then e_{i,n} is in P, and ||e_{i,n} − 2^n 1_{I_n(s_i)}||_1 → 0 for n → ∞. So for n → ∞

∫ g_j e_{i,n} → g_j(s_i),  ∫ φe_{i,n} → φ(s_i) in norm,  Se_{i,n} → 0 in measure,  ||Se_{i,n}||_1 → w(s_i).

If u is in L^1(μ) and v_n → 0 in measure, then ||u+v_n||_1 − ||v_n||_1 → ||u||_1, because | |u+v_n| − |u| − |v_n| | ≤ 2 min(|u|,|v_n|). So we can choose n_1,...,n_M one after the other such that f' = (1/M) Σ_i e_{i,n_i} satisfies

- ||Sf' − Sf||_1 ≥ ||Sf||_1 + (1/M) Σ_i w(s_i) − θ ≥ 2c − 2θ,
- |∫ g_j(f'−f)| ≤ 2θ and ||∫ φ(f'−f) ds||_1 ≤ 2θ.

f' is in P because P is convex. Since T = S + ∫ (·)φ ds, we get ||Tf'−Tf||_1 ≥ 2c − 4θ. ∎

## Proof for lattices

Let E be a Banach lattice without c_0, and let X in E fail the RNP. We may assume that X is separable. Let Y be the closed sublattice generated by X; it is separable and does not contain c_0. By the representation theorem for such lattices (Lindenstrauss-Tzafriri, Classical Banach Spaces II, Theorem 1.b.14) we may assume:
Y is an order ideal of L^1(μ), μ is a probability measure, and ||y||_1 ≤ ||y||_Y.

*B_Y is closed in L^1(μ).* Let y_n in B_Y converge to y in L^1(μ), and almost everywhere (subsequence). The functions inf_{k≥n} |y_k| increase to |y| and are bounded by 1 in Y. Since Y does not contain c_0, they converge in Y. So ||y||_Y ≤ 1.

Let T: L^1[0,1] → X be not representable. Then T is not representable as an operator into L^1(μ). Suppose that φ in L^∞([0,1];L^1(μ)) represents T. Then φ(s) = lim h_n(s) in L^1(μ) for almost every s, so φ(s) is in ||T||B_Y.
The inclusion of Y in L^1(μ) is continuous and injective, so φ is also Borel measurable as a map into Y (Lusin-Souslin). So φ represents T in Y, and it has values in X almost everywhere. This is a contradiction.

So Steps 1 to 3 apply to T: L^1[0,1] → L^1(μ). The claim gives ||Tf'−Tf||_Y ≥ ||Tf'−Tf||_1 ≥ 2c − 4θ, and the conclusion follows for C = T(P) in X with the weak topology of X. ∎

## Remarks

- Standard facts used and not looked up: Doob's theorem, the strong law of large numbers in separable Banach spaces, the theorem of Lindenstrauss and Tzafriri, and "X has the RNP if and only if every bounded operator L^1[0,1] → X is representable".
- Test: for X = L^1 and T = identity we get φ = 0, w = 1, and C is the set of densities on A.
- The hypothesis on the ambient lattice is needed: C[0,1] is a lattice, it contains every separable space, and there are spaces with the CPCP and without the RNP (Bourgain 1980, p. 147, note added in proof).
