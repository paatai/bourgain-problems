# P069 — NOTE (plan of the attack)

**Statement (Bourgain–Lindenstrauss, *Projection bodies*, LNM 1317 (1988), Section 1, Remark (v)).**
Z(K) = projection body (written ΠK below).
Question 1: for which X is X isometric to Y with B_Y = Z(B_X)?
Question 2: for which X is, for every k, B_X = Z(Z(⋯Z(K_k)⋯)) [k-fold] for some body K_k?
Context in the paper: for *polytopes* Weil (1971) proved that "Z(Z(K)) = ρK" and "K is in the range of the k-th
iterate for every k" are equivalent, and that both hold exactly for ℓ_∞-sums of planar spaces (and one line);
"This method of proof breaks down if we pass to general convex bodies".

**Why this is not constant-chasing.** The question is qualitative: is the range class of question 2 still the class of
fixed points when the body is not a polytope?

**Openness check (about 07:59–08:25 UTC).**
- Read: the paper (text of the IHES preprint as returned by the search tool; the direct download of the archive gives
  an access page, which I did not try to get around), Saroglou–Zvavitch arXiv:1511.03381, Mielke-Sulz arXiv:2609.13517
  (complete), X2's entry on P069, the end of Milman–Shabelman–Yehudayoff arXiv:2408.08171. Searched in the text of:
  Ivaki arXiv:1610.03796, Saroglou arXiv:1409.4347, Ortega-Moreno arXiv:2112.03729,
  Ortega-Moreno–Schuster arXiv:2104.11552, arXiv:2302.11973.
- Searches: "range of the iterated projection body map for every k", "Weil polytopes iterated … generalization to
  convex bodies", "projection body dynamics Banach–Mazur compactum", "zonoids of infinite order".
- All of this literature is about question 1 / the equation Π²K = cK (open; AIM problem 1.44 of W. Weil) or about
  convergence of Π^mK near the ball. Nothing found on question 2 for bodies that are not polytopes.

**Idea.** Look at Π as a dynamical system on the Banach–Mazur compactum. The class of question 2 is the global
attractor ∩_k φ^k(BM_n), which is connected. Fixed points are isolated in a suitable invariant subsystem ⇒ the attractor
contains points that are not fixed.
1. Work with bodies of revolution in R³. The cylinder C and the ball are fixed, so there is a connected invariant set
   that contains both; C is not isolated in it.
2. Show that C is a repelling fixed point: a suitable functional of the surface area measure grows by a factor
   > 1 at each step near C. (Weil's formula S_{ΠK} = push-forward of S_K⊗S_K under the cross product is exact and
   positive, so lower bounds are cheap.)
3. Petty's product decreases strictly along non-fixed orbits (Schneider), so orbits that leave C never return.
4. n > 3: products with cubes.

**Obstacles.**
- Mass that runs away to the poles or to the equator is invisible in the weak topology: the functional must vanish
  there and still grow. (Solved by a compactly supported approximate eigenfunction of a random walk in log(r/z).)
- The functional must be positive on the invariant set outside C. (Solved: full support after two steps.)

(An earlier plan used the ball instead of the cylinder: local uniqueness of Π²K = cK near the ball in the Hausdorff
metric for bodies of revolution. It needs L^p regularity theory and is much longer; dropped.)

---

## Second part: bodies of revolution (08:31–08:51 UTC, file `CONSTRUCTOR-2-revolution.md`)

**Statement.** The same two questions, for spaces of dimension n ≥ 3 whose unit ball is a linear image of a body of revolution.
Answer to question 1: exactly ℓ_2^n and ℓ_2^{n−1} ⊕_∞ R. Also: Π^kK → ball for every body of revolution that is not a cylinder.

**Why it is not constant-chasing.** It is a classification of the solutions of Π²K = cK in an infinite-dimensional class, without
regularity and without closeness to the ball.

**Idea.** For fixed height t the radius R_K(t) of the horizontal section of ΠK is a supremum of linear functions of the slope of the
profile of K. So |ΠK|^{1/(n−1)} is a convex function of the slope and |K| is a linear one; hence critical points of |ΠK|/|K|^{n−1} are
minimizers. Obstacle: a facet orthogonal to the axis makes the functional non-differentiable (the cylinder is a solution and not a
minimizer). Way out: the equation itself fixes all constants near the facet; the slope distribution N near slope 0 then
satisfies N ≥ qN with q > 1, so N = 0.

**Openness check for this part (08:35–08:47 UTC).** Searches: "Petty bodies of revolution", "Π²K homothetic bodies of revolution ellipsoid
cylinder", "classification Π²K = cK 2026", "iterates of the projection body operator bodies of revolution global convergence",
"second projection body classification 2026", "Volumes of projection bodies of some classes of convex bodies".
- F. Mielke-Sulz, arXiv:2609.13517: Petty's inequality for bodies of revolution, all n ≥ 3, with equality cases (read; it mentions the equation
  Π²K = αK only in the introduction; the author states that ChatGPT was used as a supporting tool). F. Dorrek: the same, with AI help (web page).
- S. Chen, Y. Feng, Y. Li, D. Xi, L. Xu, preprint of August 2026: Petty's conjecture for n = 3 (abstract and introduction read).
- OpenAI, preprint of 24 September 2026 (AI-generated, not refereed; a web page says that there is a Lean formalization): Petty's conjecture for n ≥ 4
  (introduction read, text searched for Π²K = cK: only quoted as background).
- Sihan Chen (hexagonmath.org 2611.00401) and Yiqian Zhang (arXiv:2611.17926), November 2026: the analogous questions for the *polar* projection body; not our equation.
- arXiv:2302.11973: "The global classification of fixed points of Π_i² has only been settled in the polytopal case by Weil and in the 1-homogeneous case by Schneider."
- Saroglou, arXiv:1409.4347 (text searched for "revolution"): lower bounds and Π²K ⊂ 8|K|K for zonoids in R³ with equality for cylinders; no classification.
[Corrected 22 December 2026, 10:38 UTC, after `AUDIT-2.md`, F1.] The first version of this note said here: "Nothing found on solutions of Π²K = cK among bodies of revolution, or on global
convergence of Π^kK." That was wrong: my search had missed problem N108 of the public repository `paatai/nazarov-problems` (AI-generated, not refereed, 9–10 December 2026). It proves for R³ that a body of
revolution with Π²K = cK is strictly convex or a cylinder (Theorem C), that the cylinder is unstable to first order (Proposition D), and that every orbit goes to the ball or to the cylinder if its Lemma S (the strictly
convex case, open there) holds. A comparison is in `CONSTRUCTOR-2-revolution.md`, Section 0.1. Nothing else found on these two points; the auditor's search agrees.
The minimum of Petty's product does not give the classification: solutions are critical points, not only minimizers (the cylinder is one).
