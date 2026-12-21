# sign-converse (P028): NOTE

Curated by Paata Ivanisvili. Constructor worker, hunt of 20-21 December 2026. Started 2026-12-21 03:24 UTC.

## Question attacked
P028 as stated (Pisier's zbMATH review of Bourgain, J. London Math. Soc. 29 (1984) 283-288): G compact connected
abelian (Gamma torsion-free), Lambda subset Gamma. If (2) sum|a_n| <= C' sup_t |sum a_n sign Im gamma_n(t)| for all
finitely supported real (a_n), must Lambda be Sidon?

Known (Dec 2026 project record, verified): equivalent to (R4) "there is delta > 0 such that every finite sign-shattered
F contains a quasi-independent (q.i.) subset with >= delta|F| elements"; proved up to a factor log|F| (Theorem B).

## Sub-targets (in order)
T1. Lewko's combinatorial upper bound |Sigma(A)| <= exp(2an + br) (Sigma(A) = set of subset sums, r = largest q.i.
    subset, b = a^{-2}): own proof, and a sharper clean count.
T2. New reformulations of (R4) in terms of |Sigma(F)| and of the Riesz-product mass
    Q(F) = int prod_{gamma in F} (1 + Re gamma)/2 (collision probability of the lazy random walk sum X_gamma gamma).
T3. The coordinator's remarks: (a) Lewko's lower bound needs a linear margin Re sum eps u gamma(y) >= cn, which
    shattering does not give directly; (b) is #patterns <= poly(n) |Sigma(A)|^C, or a lower bound for |Sigma(A)| from
    K(A), provable; (c) does (2) with constant C' give the margin?
T4. Attack: prove "shattered => |Sigma(F)| >= exp(c|F|)" (which answers P028 positively), or find shattered sets with
    |Sigma(F)| = exp(o(|F|)) (a counterexample).

## Why this is not constant-chasing
T2/T4 are about the qualitative question (linear versus sublinear q.i. subsets); any proof of T4 answers P028.
A partial result counts only if it is a new case (a new class of sets) or removes/changes the log factor of Theorem B.

## Plan
1. Verify Lewko's Section 1 (both counts), write own proofs; record the exact form used (only +-1 coefficients).
2. Reformulate via Sigma and Q; identify exactly what "margin" means and where sign-shattering falls short.
3. Look for a proof of Q(F) <= exp(-c|F|) for shattered F: covering/entropy arguments on the subtorus H_F,
   odd-dilation trick (multiplying t by odd m keeps the sign of near-boundary coordinates), Halasz-type estimates.
4. Numerics with exact arithmetic (small d = 1, 2 examples) to test candidate inequalities between |V(F)|, |Sigma(F)|, Q(F).

## Known obstacles
- Fragility (Lemma LPhi(c) of the project): a counterexample must have, for some coefficient vectors, all
  near-optimal points with a fixed proportion of the l1 mass on characters within eta of the real axis.
- Counting alone is insufficient (random sets in {-1,0,1}^D are shattered up to ~0.6 D ln D elements), so any proof
  must use more than |V(F)| = 2^|F| and the cell count.
