# P218, note (scout-dispersive, 22 December 2026)

Problem (Bourgain-Wang, JEMS 10 (2008), arXiv:0805.4632, remarks before Section 2): almost-periodic solutions of the non-linear random Schroedinger equation on Z^d. Their text:
"For the random Schroedinger operator H = eps Delta + V (eps << 1), no Diophantine property of the eigenvalues seems to be known at present." and "In order to construct almost-periodic solutions, we will
need more informations on the spectrum of the linear operator H = eps Delta + V."

Target: the first of the two points at the level of non-resonance. Statement: for V with independent absolutely continuous site laws, almost surely the eigenvalues of H in l^2(Z^d) together with 1 are linearly
independent over Q; more precisely the squares |psi_j|^2 of the eigenfunctions of distinct eigenvalues are linearly independent. In finite volume this is trivial (a polynomial in V); the content is infinite volume.
Not aimed at: quantitative lower bounds (what KAM needs), the non-linear equation.

Plan:
 A-D. Rank one perturbation in the direction delta_x: for a.e. value of V_x a relation sum k_j f(E_j) in C (countable) forces sum k_j f'(E_j)|psi_j(x)|^2 = 0 (Aronszajn-Donoghue, Simon-Wolff spectral averaging, and a
      differentiation argument on a set of positive measure).
 E.   All sites x at once by Fubini; sum over x gives sum k_j f'(E_j) = 0.
 F.   Almost surely eigenfunctions vanish nowhere.
 G.   Box lemma: for a.e. V on a large box there are no solutions of the eigenvalue equations with a linear relation among the squares (semialgebraic dimension count, transcendence degree).

UPDATE 10:51-10:58 UTC: Steps A-E are replaced by one lemma (Lemma 1 of CONSTRUCTOR.md: eigenvectors depend continuously on m parameters on a compact set of positive measure; the eigenvalue map is bi-Lipschitz there). It gives the stronger
statement: for every null set B of R^m, almost surely no m-tuple of distinct eigenvalues lies in B. Hence every finite set of eigenvalues is a Diophantine vector, almost surely.
