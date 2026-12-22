# strong-elton: NOTE (constructor, 2026-12-21 05:15 UTC)

## Target
P371 = Bourgain-Lewko, Ann. Inst. Fourier 67 (2017), arXiv:1504.05290, Problem 10.5 ("StrongElton"), verbatim on the
sheet problems/p371-*/problem.tex. Real scalars unless said otherwise.

Statement attacked (full question). Let x_1..x_n be unit vectors in a Banach space X with
    (RS_gamma)   gamma * sum|l_i| <= E || sum l_i r_i x_i ||   for all scalars l.
Are there M(gamma) < infinity and beta(gamma) > 0, independent of n and X, and a partition [n] = A_1 u ... u A_M with
    beta * sum_{i in A_j} |l_i| <= || sum_{i in A_j} l_i x_i ||   for all l and all j ?
A set A with this property is called beta-good. Either direction counts: a proof, or a family of RS_gamma systems
(gamma fixed) for which every partition into M parts has a part that is beta-bad, with beta -> 0 for each fixed M.

## Why this is not constant-chasing
It is a qualitative question (bounded number of pieces versus a number growing with n). Iterating Elton's theorem gives
O_gamma(log n) pieces (coordinator's note and deep status; Elton's paper not fetched here); I know of nothing better.

## Equivalent forms used in the attack (to be proved in CONSTRUCTOR.md if used)
1. Body form. K = {(f(x_i))_i : ||f|| <= 1} subset of [-1,1]^n (symmetric convex). A is beta-good iff
   P_A K contains beta[-1,1]^A. RS_gamma iff E h_K(l.eps) >= gamma |l|_1 for all l.
2. Selection form (minimax). RS_gamma iff there is an odd map T: {-1,1}^n -> K with E[eps_i T_i(eps)] >= gamma for all i.
   So 10.5 is the statement "every Rademacher-Sidon system of functions bounded by 1 is a finite union of Sidon
   systems", and it suffices to treat functions f_i on the cube with degree-one coefficient hat f_i({i}) >= gamma.
3. Slab form. A counterexample may be assumed to be K = [-1,1]^n cut by slabs |<v,t>| <= beta |v|_1 (v in a family V):
   enlarging K keeps every bad certificate and only helps RS.
4. Analogy. RS_gamma says: worst sign pattern <= (1/gamma) * average, for every coefficient vector. In Hilbert space the
   analogous statement (Bessel bound => finite union of Riesz sequences) is the Feichtinger conjecture, which the
   introduction of Marcus-Spielman-Srivastava, arXiv:1306.3969 (fetched), lists as equivalent to Kadison-Singer
   [their ref. CCLV05]; that paper proves Kadison-Singer. 10.5 is the L1-level analogue. (Background only.)

## Plan
A. Counterexample side: realize a Kneser-type hypergraph (bounded fractional cover number, large chromatic number) as
   the bad sets of an RS system; test slab templates, block blow-ups, Borsuk/Lyusternik-Shnirelman constructions,
   dense-set templates (f_i = eps_i 1_A), subspace templates.
B. Proof side: entropy/LLL route (count bad configurations through a point), matroid route (Edmonds covering, which
   settles F_2-linear structures), and special classes (L1, zonotopes = "linear model").
C. If neither closes: write the obstruction analysis (which constructions are impossible and why) in LOG.md and
   CONSTRUCTOR.md, separating proved lemmas from heuristics.

## Status update (06:27 UTC)
Plan B closed the L1 / zonoid case (CONSTRUCTOR.md, Theorem 1 and Corollary 2; at most ceil(8/gamma^2) pieces, each
gamma^2/4-good, and the order gamma^{-2} is optimal by Proposition 3) and a dense sign-set case (Proposition 9). The
general C(K) case is open; see CONSTRUCTOR.md Section 7 and LOG.md for the obstacle analysis.

## Status update (06:58 UTC)
Inside C(K), CONSTRUCTOR.md now also covers: sign sets of any density delta > 0 with O(log(1/delta)) pieces, which
is the right order (Proposition 9); bodies of volume >= delta 2^n (Proposition 11); every system in which a fixed
fraction of sign patterns is attained with a fixed margin, including common-gate cube systems (Proposition 12);
systems with a Rademacher-Sidon selection of bounded total Lipschitz constant (Proposition 13, added about 07:05 UTC);
and group characters via Rider's theorem (Remark 10, literature). RS_gamma alone forces none of these densities, so the
general case stays open; Section 8 of CONSTRUCTOR.md records the obstacles and the smallest open cases. Nothing
here bears on 10.4. Proposition 9(a) proves the deep status's heuristic that union-bound slab templates split into
two good pieces (CONSTRUCTOR.md Section 7).

## Status update (07:25 UTC)
Remark 14 (complexification): a positive answer for complex scalars gives one for real scalars (gamma -> gamma/2), so
a counterexample over the reals also refutes the complex reading of the sheet. The converse is not known to me.

## Known obstacles (from the deep status and the kickoff, to be checked)
- Pair conflicts force near-duplicate clusters, which RS forbids; so bad sets must be large (size >~ 1/beta^2).
- Union-bound slab templates are killed by the Lovasz Local Lemma (random colourings avoid them).
- Exact (isometric) versions are false (Kneser KG(3k,k)), so any proof must use robustness.
