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
O_gamma(log n) pieces; nothing better is known.

## Equivalent forms used in the attack (to be proved in CONSTRUCTOR.md if used)
1. Body form. K = {(f(x_i))_i : ||f|| <= 1} subset of [-1,1]^n (symmetric convex). A is beta-good iff
   P_A K contains beta[-1,1]^A. RS_gamma iff E h_K(l.eps) >= gamma |l|_1 for all l.
2. Selection form (minimax). RS_gamma iff there is an odd map T: {-1,1}^n -> K with E[eps_i T_i(eps)] >= gamma for all i.
   So 10.5 is the statement "every Rademacher-Sidon system of functions bounded by 1 is a finite union of Sidon
   systems", and it suffices to treat functions f_i on the cube with degree-one coefficient hat f_i({i}) >= gamma.
3. Slab form. A counterexample may be assumed to be K = [-1,1]^n cut by slabs |<v,t>| <= beta |v|_1 (v in a family V):
   enlarging K keeps every bad certificate and only helps RS.
4. Analogy. RS_gamma says: worst sign pattern <= (1/gamma) * average, for every coefficient vector. In Hilbert space the
   analogous statement (Bessel bound => finite union of Riesz sequences) is the Feichtinger conjecture, proved by
   Marcus-Spielman-Srivastava. 10.5 is the L1-level analogue.

## Plan
A. Counterexample side: realize a Kneser-type hypergraph (bounded fractional cover number, large chromatic number) as
   the bad sets of an RS system; test slab templates, block blow-ups, Borsuk/Lyusternik-Shnirelman constructions,
   dense-set templates (f_i = eps_i 1_A), subspace templates.
B. Proof side: entropy/LLL route (count bad configurations through a point), matroid route (Edmonds covering, which
   settles F_2-linear structures), and special classes (L1, zonotopes = "linear model").
C. If neither closes: write the obstruction analysis (which constructions are impossible and why) in LOG.md and
   CONSTRUCTOR.md, separating proved lemmas from heuristics.

## Known obstacles (from the deep status and the kickoff, to be checked)
- Pair conflicts force near-duplicate clusters, which RS forbids; so bad sets must be large (size >~ 1/beta^2).
- Union-bound slab templates are killed by the Lovasz Local Lemma (random colourings avoid them).
- Exact (isometric) versions are false (Kneser KG(3k,k)), so any proof must use robustness.
