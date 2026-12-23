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

## 7. Corrections collected while CONSTRUCTOR.md is frozen (audit and blind reconstruction running)

CONSTRUCTOR.md is the version of 10:00 UTC, 22 December 2026 (53022 bytes, sha256 d29c02de17d95446fae78992210e9cd142acf15dac7153cf92ffcd605f69a27c).
*Note on the file:* at 10:29:18 UTC, before I knew that the audit had started, I had put the corrections 1-6 below into the file. At 10:32:02 UTC I restored the version
of 10:00 UTC byte for byte. A reader who opened the file between these two times saw the corrected text.

Reread as a hostile referee, line by line, 10:23-10:29 UTC: Sections 0-7 and the page images (GAFA pp. 533, 561-563; POMI 222 pp. 101-104). No error found in a proof of a theorem.
All corrections concern single words or side remarks. None changes a theorem except number 1, which makes the hypothesis precise (and slightly weaker).

| No. | Found (UTC) | Place in CONSTRUCTOR.md | Correction |
|---|---|---|---|
| 1 | 10:26 | Theorem 2(b), line 48 | "sup_k \|b_{k+1} - a\|/\|b_k - a\| < 1" should be "distinct b_k and limsup_k \|b_{k+1} - a\|/\|b_k - a\| < 1". Reason: \|.\| is the distance on T, so for points b_k in (0,c) with c > π the first few quotients of distances can be ≥ 1 although b_k decreases. The proof (4.4) renumbers the points by their order in I and uses only that all quotients w_{k+1}/w_k are < 1 and that their upper limit is < 1. |
| 2 | 10:26 | 4.4, lines 260-261 | Say why q < 1: w is strictly increasing on I, so all quotients w_{k+1}/w_k are < 1, and their upper limit is < 1 because w(e^{iθ}) ~ const·θ^{1/2}. The sum of the \|b_k\|^{1/2} converges because the b_k decrease geometrically for large k. |
| 3 | 10:27 | 4.3, line 247, choice of the disc V | "V contains no other point of E'" should be "the closure of V contains no other point of E', and V ∩ (D ∪ T) ⊂ Δ_l". Otherwise infinitely many p_j ∈ V ∩ 𝒫_0 could tend to a point of E' on the boundary of V, and (4.3) would not give sup{\|t_j\| : j ≥ J, p_j ∈ V ∩ 𝒫_0} → 0. Such a V exists because y is isolated in E' and Δ_l is a neighbourhood of y. |
| 4 | 10:27 | Remark 2.4, line 161 (not used in any proof) | The comparison with \|ℓ\|²/(δ(δ+\|ℓ\|)) holds for \|ℓ\| ≤ π/2; the at most three longer arcs give a finite contribution. |
| 5 | 10:28 | 5.4, line 326 (remark, Bourgain's case) | Assume δ_m ≤ 1; the estimate over (-δ_m,δ_m) is the same up to a constant factor. |
| 6 | 10:28 | 5.6, line 341 | "d_k ≤ C k^{-5}" should be "d_k is comparable to k^{-5}": the lower bound is used in log(1/d_k) ≤ C log(k+1). (d_k = (k+1)^{-4} - (k+2)^{-4}.) |

## 8. After the audit and the reconstruction (12:15 UTC)

AUDIT.md (12:04 UTC): VALID WITH MINOR FIXES. BLIND.md (12:08 UTC): all parts RECONSTRUCTED. The fixes 1–6 of the audit, its small points and my list in Section 7 are in a *separate* file, `CONSTRUCTOR-corrected.md` (marks [D1]–[D13], list in
its Section 10). CONSTRUCTOR.md is still the frozen version (sha256 d29c02de…). `SECOND-READING.md`: I have checked the auditor's Remarks C and D (what remains true in Vymenets' paper) as a second reader; no gap found.
