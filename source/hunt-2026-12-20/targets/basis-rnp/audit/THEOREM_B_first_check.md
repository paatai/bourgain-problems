# First check of Theorem B (not an audit)

Object: `CONSTRUCTOR.md`, version sha256 `a67894e60949a1fc3726c96c858baaa6d8e25504a93974bcdc23fb14dbe2d36f` (22 December 2026, 10:51 UTC), Section 5, lines 174-306.
Copy: `audit/CONSTRUCTOR_later_a67894e6.md`. The same text is in version `dd82c49f…`.

Theorem B was added after my assignment (Theorem A) was fixed. These are my notes from three readings. They do not replace an audit. An auditor of Theorem B should form an own opinion before reading them.
(The folder `audit-B/` of another worker appeared at 11:02 UTC. I did not read it.)

**Statement.** If X fails the CPCP, then X has a subspace with a Schauder basis (constant ≤ 90) which fails the PCP, hence the RNP. (Real scalars; no other hypothesis on X.)

**Result of the three readings: no gap found.**

| Place | What I checked | Result |
|---|---|---|
| (N1) | w*-compactness of (B_{X*})^k; the extra condition \|g(u)\| ≤ r is kept because 0 is in the weak closure of D | OK |
| (N2), (N3) | k_1+k_2 bad functionals; also when I_1 is empty | OK |
| Lemma 5 | Abel summation with z^0 = 0, b^{q+1} = 0; ‖U‖ ≤ 2q‖x‖, ‖V‖ ≤ 3q‖x‖, v ≤ 6q‖x‖; ‖U'‖ ≤ 4q‖x‖+2v ≤ 16q‖x‖; ‖V'‖ ≤ v; total 22. The vectors u_i^t may be linearly dependent, the g_i^t are not | OK |
| (5.1) | negation of the CPCP for a convex set, closure, d < D_0/2 | OK |
| Lemma 6 (A) | Lemma 3 with G ∪ G_t; property (a); passage to subsequences | OK |
| Lemma 6 (B) | negation of (I_p) with q = q_0; R = 2kq; a·k_0 functionals for all q-subsets at once; fewer than 2kq bad indices | OK |
| Lemma 6 (C) | countable tightness of the weak topology, then angelicity in the separable case without ℓ_1 | OK |
| Lemma 6, case 1 | p + r ≤ e; size ≥ d | OK |
| Lemma 6, case 2 | averages stay in K because K is convex; ‖u^‖ ≤ 1+r ≤ 2 because diam K ≤ 1; (c) from the norming set G'; error r+1/q ≤ e/2 | OK |
| [T]_N, rank | the property is stable under intersections, so the smallest set exists; it equals the union of the F_s | OK |
| Lemma 7 | (N2) with k+k_1; a subfamily of a good step keeps (g1) and (g3) | OK |
| Lemma 8 | shift of the budget b; stability of N' | OK |
| Lemma 9 | the negation is written correctly; first coordinates of N_{j+1} are first coordinates of N_j; e = 2w_{j+1} ≤ b_j/4 < a_j; the limit point y is in K and l(y) > 0 gives the contradiction | OK |
| 5.5, tree | c ≤ b_0/4 gives b_n - b_0/2 > c_p; the number e belongs to the state, G and k are chosen afterwards, as the definition of [T]_N allows; ranks decrease, so the tree is finite | OK |
| 5.5, (5.3)-(5.5) | the errors add up to b_0-b_n; the functionals f_1,…,f_p are followed along one branch | OK |
| 5.5, end | ‖z_m-z_n‖ ≥ w-2c ≥ 7w/8; basis constant ≤ 2+22·4 = 90 | OK |

Small points for the text: say that the smallest set [T]_N exists because the property passes to intersections; say that "w ≤ 1" is automatic (w ≤ diam K, since a displacement w can be forced);
in the Corollary, mark the theorem of Ghoussoub-Maurey as quoted from López-Mena, p. 1183, and add that by Girardi-Johnson, Proposition 5, a counterexample to the PCP version is not a Banach lattice.

`audit/check_lemma5_later_version.py`: basis constants of (g_i^t) for small random examples, by linear programs. The largest value was 1.73 (bound of the lemma: 22).

**Literature.** I saw no statement like Theorem B in the sources of Section 7 of `AUDIT.md`. Close results: Hare (1990) gets a subspace with an FDD which fails the CPCP; López-Pérez and Soler Arias (2011) get a subspace with a basis which
fails the CPCP if X does not contain ℓ_1; Girardi-Johnson (1995, p. 213) get a subspace with a basis which fails the RNP if X has their property (*-K). Theorem B needs none of these hypotheses, but it gives only the failure of the PCP and not of the CPCP.

**What an audit should do.** A separate reader should check Lemmas 6, 7 and 9 again, because the quantifiers are delicate there, and should search the literature for Theorem B itself and for the "telescoping" device of Lemma 5.
