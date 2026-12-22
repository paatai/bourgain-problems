# P047 — NOTE (target bidisc-cotype)

Date: 2026-12-22. AI-generated working note, unrefereed.

## Statement attacked
J. Bourgain, *Some results on the bidisc algebra*, Astérisque 131 (1985), 279–298 (also Problem 1 in Trans. AMS 286 (1984), 313–337, Section 6):
(a) does $A(\mathbb D^2)^*$ have finite cotype? (b) does it have cotype 2?
Equivalent form of (b): if $F(\varepsilon)\in L^1(\mathbb T^2)$ and the projection of $F(\varepsilon)$ onto the frequencies in $-\mathbb Z_+^2$ is $\sum\varepsilon_jf_j$, then $(\sum\|f_j\|_*^2)^{1/2}\le C\,\mathbf E\|F(\varepsilon)\|_1$, where $\|\cdot\|_*$ is the norm in $L^1(\mathbb T^2)/A(\mathbb D^2)^\perp$. Note that $L^1(\mathbb T^2)/A(\mathbb D^2)^\perp$ is isometrically $E\hat\otimes E$, $E=L^1/H^1_0$, so (b) asks whether this projective tensor square has cotype 2.

## Why this is not constant-chasing
The question is qualitative (does some finite constant exist). The results in `CONSTRUCTOR.md` are inequalities with unspecified constants; the only quantitative feature is the logarithm of the tensor rank, and "constant independent of the rank" is exactly the open problem.

## Openness (step 1)
Nothing found that settles (a) or (b). Read: Bourgain (Astérisque 131; Acta 152; TAMS 286), Bourgain–Davis (TAMS 294), Kislyakov 1991 survey §4.3, Kislyakov, Algebra i Analiz 7:1 (1995), p. 64–65 (Grothendieck's theorem for the bidisc algebra called one of the main questions), ESI 710 and 711, Kislyakov–Zlotnikov (Israel J. Math. 239 (2020), Theorem 2.1: K-closedness for $H^p(\mathbb T^2)$), Xu 1993 (a different space, $L^1(\mathbb T^d)/H^1(\mathbb D^d)$), Pisier 1992 (interpolation, factorisation), arXiv:2609.31542 (unrefereed, proofs AI-generated according to its authors: $L_1$ modulo a subsequence of the Haar system has cotype 2). Known partial results: elements $\sum x_\alpha\otimes y_\alpha$ with $y_\alpha$ in one fixed reflexive subspace (Bourgain, TAMS 286, after Problem 1); $\ell^1$-multipliers of $A(\mathbb D^2)$ are $\ell^2$ (Kislyakov; Bourgain).

## Result
See `CONSTRUCTOR.md` (PARTIAL-CLAIM): the cotype-2 inequality for functionals of tensor rank $\le k$ with constant $C(1+\log k)$, absolute constant for elementary tensors; variants for $s$-summing range spaces and for functionals dominated by product densities; the $L^p$ analogue, $1<p<\infty$.

## Obstacles met (what a proof of (b) or (a) has to overcome)
1. **The frozen weight.** After the projection in $x$ one only controls $L^q(\Omega\times\mathbb T_y,w\,dy)$, $q<1$, for a weight $w$ which does not depend on $x$. The true density $v_x(y)=\mathbf E|F(\varepsilon;x,y)|$ depends on $x$. Loss: $\log K$ if $v\le K\,u\otimes V$ (a "mutual information" between $x$ and $y$). Model case: $v=\delta^{-1}1_{|x-y|<\delta}$, loss $\log(1/\delta)$.
2. **Outer majorants.** Multiplication by functions analytic in both variables handles all densities with an outer majorant (Corollary 3.1), but a majorant of the diagonal strip has norm $\ge1/\delta$ (Section 8.4 there). For the same reason there are no $\tau\in H^\infty(\mathbb D^2)$ with $|\tau|\le\frac12$ on a strip $\{|x-y|<\delta\}$, $\|\tau\|_\infty\le C$ and $1-\tau$ small in $L^1$: average over $(x+t,y+t)$; the average is a constant.
3. **K-closedness with weights fails** (Bourgain, TAMS 286, Lemma 6.5), so there is no weighted substitute for the interpolation inequality of Astérisque 131 with arbitrary weights on $\mathbb T^2$.
4. **Passing to a subfamily of frequencies.** For $W=\operatorname{span}\{e^{-iky}:k<D\}$ the bound $C\log D$ is trivial (Dirichlet projection), and boundedness as $D\to\infty$ is the full problem.
5. **Counterexample side.** Excluded: characters ($\ell^1$-multipliers are $\ell^2$), all elementary tensors, functionals of rank $\le\exp(c\sqrt n)$, families with bounded or product-dominated liftings; the linear-part mechanism that puts $\ell_\infty^n$ into $A(\mathbb D^n)^*$ needs $n$ variables; Kislyakov's example for $C_E$ uses the antidiagonal spectrum, which meets $\mathbb Z_+^2$ only at $0$.
6. **No tensor-power trick.** $F(x,y)F(Nx,Ny)$ is not a lift of the product of the functionals, so the logarithm cannot be removed by taking powers.

## Files
`CONSTRUCTOR.md` (statements and proofs), `LOG.md` (dated log, including failed attempts and unproved observations), `num/` (numerical experiments, not used in proofs), `refs/` (downloads).

## Addendum (22 December 2026, 18:35 UTC): corrections to this note

The text above is from the first part of the work (13:20 UTC). Two points are outdated.

1. **Obstacle 1.** In the model case $v=\delta^{-1}1_{|x-y|<\delta}$ the loss $\log(1/\delta)$ is not real: for functionals that are all carried by one strip the cotype 2 inequality holds with the constant $C(1+\log K)$, which does not depend on $\delta$ (`CONSTRUCTOR-2.md` and the paper, Corollary 4.1). The fixed weight is also not the only cause of the logarithm in the method: the projection in $x$ alone loses $c\log(1/\delta)$, for every admissible outer function (paper, Proposition 8). The proof for strips changes both. Couplings of $x$ and $y$ on many scales stay open: each dyadic scale costs at most a constant (Lemma 7), and we have no way to sum these without loss.
2. **Known results.** The inequality for product measures in Bourgain (1985), Proposition 9, has its first source, with proof, in Bourgain, Trans. AMS 286 (1984), Proposition 4.4. It gives the inequality for $n$ elementary tensors with an additional factor $C_\kappa n^\kappa$, $\kappa>0$, and hence the cotype $q$ inequality for elementary tensors for every $q>2$ (`NOTE-BOURGAIN-P9.md`).

Final form of all statements: `papers/p047-cotype-dual-bidisc-algebra.pdf` (27 pages). Label: audited, not independently reconstructed. Both questions of Bourgain stay open.
