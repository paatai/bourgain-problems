# P128 — uniqueness sets U and interpolation sets S_3 (Aleksandrov, Bourgain, Giesecke, Havin, Vymenets 1995)

Started 08:55 UTC, 22 December 2026. Working note (plan, obstacles, openness check). The proofs are in CONSTRUCTOR.md.

## 1. The question
GAFA 5 (1995), 529-571, section 0.6, p. 533 (page image read by sweep X2; the OCR text loses the stroke in "not in U"):
"The structure of sets of classes U and S_3 remains rather unclear. There is a large gap between the known necessary condition for E ∉ U
(m(E) = 0) and the sufficient one given by the above corollary (E' is finite). At the same time theorem 3 shows that theorem 2 and its corollary
are sharp (in a sense)."

Definitions (section 0.2, 0.3): H^1 = real u ∈ C^1(closed disc), harmonic in D. A closed set E ⊂ T is in U if
u ∈ H^1, u|E = 0, D_n u|E = 0 imply u = 0. E is in S_3 if u -> D_n u|E maps {u ∈ H^1 : u|E = 0} onto C(E).
E' = limit points of E, E'_b = bilateral limit points (those that are not an end point of a complementary arc).

## 2. Known (1995)
- E of positive length is in U. S_3 and U are disjoint. (ABGHV)
- E'_b finite => E ∈ S_3 (ABGHV 4.7). Countable E with only finitely many points of zero porosity => E ∈ S_3 (Vymenets, Zap. Nauchn. Sem. POMI 222
  (1995), 78-123, Theorem 2). Beurling-Carleson null sets are not in U (same paper, after Carleson 1952). It is stated there that they need not be in S_3;
  the example printed for this (p. 120) is wrong, the statement is true (CONSTRUCTOR.md, 5.6).
- The same paper prints an explicit null set "in U" (p. 102). By Theorem 2(b) of CONSTRUCTOR.md this set is in S_3, hence not in U. Found at 09:51 UTC when I compared
  my theorem with the paper; the gap in the printed proof is the complementary arc on the other side of the limit point (CONSTRUCTOR.md, 5.5).
- Every infinite closed E_0 can be enlarged by a countable set e, e' ⊂ E_0, to a set in U (Bourgain, ABGHV Theorem 3).
- Vymenets, end of section 5: the property F_a^E ∈ L^1(T), F_a^E = |c-d|/(|c-a||d-a|) on a complementary arc (c,d), is "especially interesting",
  because all non-trivial sets of U constructed so far have infinitely many points a with F_a^E ∈ L^1; it is strictly stronger than non-porosity at a.

## 3. Why this is not constant-chasing
The question is a structural one (which sets?). The answers below are yes/no statements about classes of sets, with sharp conditions.

## 4. Ideas
(I) A real-valued multiplier. Write D_tau G = Φ, G analytic, u = Im G. E ∉ U iff there is Φ ≠ 0 in the disc algebra, Φ(0) = 0, Re Φ = 0 on E,
    and the integral of Im Φ over each complementary arc is 0. If F is in the disc algebra, REAL on T outside one complementary arc and F = 0 on E',
    then Φ = F K with K = iH[h] + c turns the problem into a linear system with a diagonally dominant matrix: isolated points of E cost nothing.
    F exists iff E' is a Blaschke sequence for the slit domain (complement of a closed arc): sum of dist(b, end point)^{1/2} < infinity.
(II) Converse: Bourgain's scheme (approximate the Poisson kernel by combinations of cot((b_k - θ)/2) off a small neighbourhood of the limit point) works
    exactly when the Blaschke sum diverges.
(III) Points a with sum over arcs |l|^2/dist(l,a)^2 = infinity (Marcinkiewicz integral infinite) are free as well: a greedy choice of arcs gives a test
    function with bounded gradient and D_n u ≈ 1 at all such points at the same time. So S_3 holds if only finitely many a have F_a^E ∈ L^1, for every null set.
(IV) Topology: E'_b finite is the exact topological condition (all homeomorphic images are outside U).
(V) Symmetric Cantor sets: S_3 if the sum of squares of the relative gaps diverges; U if the gaps are so fine that the set looks like a set of positive
    length at many scales.

## 5. Obstacles
- Accumulation of E' at a bilateral limit point: the multiplier F then lives in an infinitely connected domain; not attempted.
- A necessary and sufficient condition for all closed sets is not in sight.

## 6. Openness check
See section "Openness" in CONSTRUCTOR.md (it includes the companion paper of Vymenets, Algebra i Analiz 7:4 (1995), refs/vymenets95aa); the sweeps L15 and X2 found no later work on U or S_3 (13 citing papers of ABGHV, none after 2017).
