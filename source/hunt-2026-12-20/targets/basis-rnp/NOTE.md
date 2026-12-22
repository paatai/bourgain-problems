# NOTE — what is attacked, plan, obstacles (P003)

Question. X fails the RNP (or the PCP). Does some subspace of X with a Schauder basis fail it?

Notation. K bounded subset of X all of whose nonempty relatively weakly open subsets have diameter > 2 delta. For x in K,
D_x = {u : x+u in K, ||u|| >= delta}; 0 is in the weak closure of D_x cap E for every finite-codimensional E (approximately).
A finite set {u_1..u_m} is (k,eps)-null if for all f_1..f_k in B_{X*} some i has |f_j(u_i)| <= eps for all j <= k.

## Sub-case A (first target): X fails the CPCP (K convex)
Claim to prove: then X has a subspace with a basis which fails the PCP (hence the RNP). Plan:
 1. Averages. If D^(s) = {u_1^(s),...,u_d^(s)}, s = 1..M, are finite subsets of K - x of BOUNDED cardinality d with
    probability vectors p^(s) and small barycentres, and J_1,...,J_m are independent random selections, then
    h_i = (1/M) sum_s u^(s)_{J_i(s)} is, for M large, an almost monotone basic sequence (concentration of measure) and
    (k,eps)-null (Bessel). Only the lower bound ||h_i|| >= c is needed.
 2. Reduction to d = 2 by splitting a convex combination into two halves; if every splitting is small the family is null
    in mean.
 3. Dichotomy at every x: either null movements with a lower bound theta (l_1 case), or movements of size c with null
    error theta (Rosenthal's l_1 theorem, quantitative form).
 4. No uniform theta is available; replace it by a ranking (well-foundedness) argument along the tree: small steps with
    zero error until a big step with error 2^-n is possible.
 5. A tree with summable errors and infinitely many big steps on every branch contradicts the PCP
    (boundedly complete skipped blocking, Ghoussoub-Maurey).

## Sub-case B (possible counterexample for PCP and RNP)
JT-like sum over a tree of finite-dimensional spaces F_t with badly behaved bases; l_1^+ behaviour inside F_t, l_2
behaviour between incomparable nodes (so averages lose norm and step A.1 is not available). Needs: F_t such that no
subspace G of the whole space with basis constant <= C comes theta(C)-close to a proportional part of the distinguished
vectors of F_t. Not proved; candidate F_t: sparse Gluskin-type quotients of l_1^N, multi-scale.
