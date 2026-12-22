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
