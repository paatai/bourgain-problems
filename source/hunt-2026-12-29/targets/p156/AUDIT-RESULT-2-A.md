*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `RESULT-2.md`; its editorial remarks E1 to E6 are taken into account in the published version. sha256 of the original report: 3d3fa7dd90bf234ef383e2f7112aa5934f789ecc8f23f621e097a3409cdf041d.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# P156, second part: audit A (Sections 0 to 3 and 5 to 7)

Object: the first version of `RESULT-2.md`, sha256 `dcb4515d82daebd112c6230e90d5aa9329ff699a9c55d1866a377d3e66565293` (checked).
30 December 2026.

## 1. Verdict

**My part as a whole (Sections 0–3 and 5–7): VALID.**

I read my part line by line four times and re-derived every statement. I found no error and no gap. There are six editorial remarks (Section 2). No fix is needed for correctness.

One dependence remains. Lemma 9 is deduced from Proposition K (Section 4 of the note), and Lemma 10 and Proposition A use Lemma 9. Proposition K belongs to the other referee. I read its proof with all computations and saw no error, but the verdict on it is not mine.

| Statement | Verdict | Remark |
|---|---|---|
| 0.1, (0.2), conventions 0.6 | VALID | |
| Definition of "algebraic at the level $`e`$", comments on it, example $`\cos2\pi x+a\cos2\pi y`$ | VALID | the complex branches are really needed, see 3(b) |
| Proposition 1 (i), (ii), (iii), Claim 1 | VALID | only standard facts are used |
| Theorem 1, Theorem 2 | VALID | given Propositions K, D, E and Section 10 (other referee) |
| Corollary | VALID | same condition; follows from Theorem 1 and Proposition 1 |
| (1.1), Lemmas 1, 2, 3, 4 | VALID | |
| Lemmas 5, 6 | VALID | |
| Lemma 8 | VALID | |
| Lemma 13 | VALID | |
| 3.1 with (3.1), 3.2, Lemma 7, the statements in 3.3 | VALID | |
| Lemma 9 | VALID | given Proposition K |
| Lemma 10 | VALID | given Lemma 9 (used only for the number of resonant sites) |
| Proposition A | VALID | given Proposition K |
| Lemma 11, Lemma 12, Proposition B | VALID | |
| (7.1)–(7.3), Proposition C | VALID | nothing is lost from step to step |

The status table 0.5 (unchanged / changed / new) is correct for my part. I compared the texts word by word with the first part.

## 2. Findings (all editorial)

* **E1. Lemma 4.** The points $`T^kz,T^kz'`$, $`k\in Q`$, must lie in the strip on which $`v`$ is defined. This is said only in 0.6. Text: "Let $`z,z'\inℂ^2`$, $`Q\subset[0,B]`$, with $`T^kz,T^kz'`$ in the strip of 0.6 for $`k\in Q`$."
* **E2. Lemma 8.** "$`M\inℕ`$" should be "$`M\ge1`$", because $`1/M`$ and $`\frac1{16M}`$ are used later. If $`v-e`$ has no zeros for all $`e\in𝒦`$, take $`M=1`$.
* **E3. Lemma 13, Case 2.** "Choose $`r\in(0,\min(1,\rho_v))`$" comes after "all radii below are chosen $`\le\frac12\min(1,\rho_v,\rho_1)`$". Delete the first bound.
* **E4. Notation.** $`K`$ is the number in Lemma 5, the field in Claim 1 and the matrix in Lemma 10, next to $`𝒦`$. $`Q`$ is an interval and a polynomial. Rename the field and the matrix.
* **E5. The constant $`c_0`$** is $`\frac1{16M}`$ in Section 5 and $`\frac1{20Mr_1}`$ in Section 8. Add to Lemma 10: "The lower bound for $`b`$ does not depend on $`c_0,\lambda,e,z_0`$." This is true: the proof uses only $`1-2c_0\ge\frac78`$ and the threshold $`N_1`$ of Lemma 9.
* **E6. The statement P(q) in 3.3.** The first part said that P(q) is false for small $`q`$. This sentence is gone, but it shows why $`q_D`$ must grow with $`d`$. Optional text: "For small $`q`$ this is false: if $`q^{8/3}\le d`$, take $`Q=(y-y_0)^d`$. For $`\lambda`$ large it is false even for $`q^{8/3}<\frac12(d^2+3d)`$, because some $`Q`$ of degree $`\le d`$ vanishes on a regular piece of the curve of bad points to the order $`\frac12(d^2+3d)`$." (The second sentence is also in audit A of the first part.) There is no contradiction to Proposition D: for the same reason $`r_1\ge\frac12(d^2+3d)`$ in Lemma 13, and Step 4 of Section 8 needs about $`q_D\ge24/c_0=480Mr_1`$.

## 3. The points of special care

### (a) Proposition 1

**(ii) Irrational slope.** A line that is not of the form $`ax+by=c`$ with integers $`(a,b)\ne0`$ is dense in $`𝕋^2`$, so $`v`$ would be constant. Correct.

**(iii) Finiteness.** For primitive $`(a,b)`$ the level $`e`$ is taken on all lines $`ax+by=c+n`$, and neighbouring lines have distance $`1/|(a,b)|`$. So $`\max v-\min v\le\mathrm{Lip}(v)/|(a,b)|`$, and only finitely many $`(a,b)`$ occur. For fixed $`(a,b)`$ the coordinates $`x'=a'x+b'y`$, $`y'=ax+by`$ have determinant $`1`$, and $`v=\sum g_n(y')𝐞(nx')`$ is constant on $`y'=c`$ iff $`g_n(c)=0`$ for all $`n\ne0`$. Some $`g_n\not\equiv0`$, $`n\ne0`$, has finitely many zeros. This works for every real analytic $`v`$.

**(i) Complex branches.** No theorem on algebraic subgroups or on exponential sums is quoted. The proof uses only that $`𝒪_{z_*}`$ is factorial, Puiseux parametrizations, and the compact Riemann surface of a function field.

1. The irreducible common factor divides an irreducible factor of $`Q`$, so $`Q`$ may be taken irreducible. $`\gamma`$ parametrizes an arbitrary complex branch at the real point $`z_*`$.
2. If $`\gamma_1`$ is not constant, then $`\deg_yQ\ge1`$ and $`\partial_yQ(\gamma)\not\equiv0`$. So $`\partial=\frac1{\gamma_1'}\frac d{dt}`$ maps $`ℂ(\gamma_1,\gamma_2)`$ to itself.
3. (2.1) is a nontrivial linear relation between exponentials over this field, because $`v`$ is not constant. Take a shortest relation, divide by its first term and differentiate. All coefficients vanish, so $`dh/h=-dG`$ on the Riemann surface.
4. $`dh/h`$ has simple poles at the zeros and poles of $`h`$, and $`dG`$ has no simple poles. So $`h`$ and $`G`$ are constant, and $`a\gamma_1+b\gamma_2`$ is constant. The constant is real because $`\gamma(0)=z_*`$ is real. As $`v`$ is entire, $`v=e`$ on the whole line.

**Tests.**

* $`\sin2\pi x\sin2\pi y`$: only the level $`0`$ is exceptional. On a line that is not parallel to an axis the two terms of $`\frac12[\cos2\pi(x-y)-\cos2\pi(x+y)]`$ have frequencies of different modulus.
* $`(2+\cos2\pi x)(2+\cos2\pi y)`$ satisfies (H). On a line with direction $`(u_1,u_2)`$, $`u_1u_2\ne0`$, the term of frequency $`|u_1|+|u_2|`$ is not cancelled.
* $`\cos2\pi x+\cos2\pi y+\cos2\pi(x+y)`$: at the level $`-1`$ one has $`v+1=4\cos\pi x\cos\pi y\cos\pi(x+y)`$, three families of lines.
* One-dimensional critical set, $`v=f^2`$: an irreducible common factor of $`f^2`$ and $`Q`$ divides $`f`$. So the level $`0`$ of $`v`$ is algebraic iff the level $`0`$ of $`f`$ is.
* Degenerate minimum, $`(1-\cos2\pi x)^2+(1-\cos2\pi y)^2`$ at the level $`0`$: isolated points, so no segment, and only non-real branches. An exact computation finds no polynomial relation of degree $`\le5`$ on them, as the proposition predicts.

### (b) Lemma 13

**Compactness and uniformity.** With the coefficients taken at the base point, the parameter $`p=(z_0,e,\hat Q)`$ runs through $`[0,1]^2\times𝒦\times\{\text{largest coefficient}=1\}`$, which is compact. The number $`n`$, the power sums, $`R_p`$ and its derivatives are constant or continuous near $`p_*`$. So each $`p_*`$ has a neighbourhood with fixed constants, and finitely many of them suffice. The smallest $`\eta_1`$ and the largest $`r_1,C_1`$ work because $`\delta\le1`$.

**The main step, $`R_{p_*}\not\equiv0`$.** $`R_{p_*}=\pm\mathrm{Res}_X(W,\hat Q_*)`$ with the monic Weierstrass polynomial $`W`$. If it vanished identically, $`W`$ and $`\hat Q_*`$ would have a common monic factor $`W_1`$ over $`ℂ\{Y\}`$ (Gauss' lemma). $`W_1(X,0)`$ divides $`X^n`$, so $`W_1`$ is not a unit, and the level $`e_*`$ would be algebraic. If $`\hat Q_*`$ depends on $`Y`$ only, then $`R_{p_*}=\hat Q_*^n\not\equiv0`$. Correct.

**Smallness.** $`|v_p|\ge c(2r)^{-n}\prod|X-\zeta_i|`$ by the minimum principle. So some $`\zeta_i`$ has distance $`\le C\delta^{1/n}`$ from $`X`$, and $`|R_p(Y)|\le C\delta^{1/n}`$. Lemma 6 gives $`r_1=nr_0`$. Correct.

**Critical points of $`v`$.** Only the order $`n`$ of the zero of $`v(\cdot,y_*)-e_*`$ is used. It is finite because this function is not identically zero. Smoothness of the level curve is not used.

**Levels with isolated points.** The lemma allows complex $`x`$, so the complex branches at the point matter, and the hypothesis includes them.

* Example: $`v=2-\cos2\pi x-\cos2\pi y`$, $`e=0`$, $`Q=x^2+y^2`$. On the branches $`x\approx\pm iy`$ one finds $`Q=\frac{2\pi^2}3y^4+O(y^6)`$, so the set has measure of order $`\delta^{1/4}`$.
* For the function $`v_0`$ of 11.1 and the same $`Q`$ the set is the whole interval for every $`\delta`$, because $`v_0=Q=0`$ on $`x=iy`$. So the lemma would be false without the complex branches in the definition.
* Levels slightly below a minimum have no real points but nearby complex ones. They lie in the neighbourhood of $`p_*`$ and are covered.

### (c) Lemma 8

If $`v(\cdot,y_*)\equiv e_*`$, then $`y-y_*`$ divides the germ of $`v-e_*`$, so $`e_*`$ is an algebraic level and does not belong to $`𝒦`$. For $`e\in𝒦`$ the bounds $`M,C_R`$ are uniform by compactness of $`𝒦\timesℝ/ℤ`$. They blow up when $`𝒦`$ approaches such a level, as they must. In the lower bound $`m\le M`$ holds: $`x_*`$ lies in $`|\mathrm{Im}\,x|\le\rho_1/2`$, so its $`m`$ zeros are counted in $`|\mathrm{Im}\,x|\le\rho_1`$. Both uses of Hurwitz' theorem are correct.

### (d) Lemma 9, Lemma 10, Proposition A

**Lemma 9.** $`\delta=3M(3C_R\delta_0)^{1/M}=CN^{-(C_3+A_2+1)}\le N^{-C_3}\delta_1`$. $`P=(p-e)^2-4\delta_0^2`$ has degree $`O(\log N)\le𝒟`$, and $`P\not\equiv0`$ since $`v`$ is not constant.

* (K1): on $`[X,X+\delta]`$ the points with $`|v-e|\le3\delta_0`$ have total length $`\le2M(3C_R\delta_0)^{1/M}<\delta`$, so $`P(s,\cdot)`$ changes its sign.
* (K2): on a piece of length $`\ell=\eta_1t_0/C_4`$ the point $`x=\xi(y)`$ stays within $`\eta_1`$ of $`x_0`$. Lemma 13 gives $`\ell\le C\delta_1^{1/r_1}=CN^{-A-1}`$, against $`\ell\ge cN^{-A}`$.

These are exactly the hypotheses of Proposition K.

**Lemma 10.** $`|V_0|\le b^{\varepsilon'/2}`$ because $`\lambda^{-c_0}\le b^{-C_*}`$. The norms are correct: $`\|G_{\Lambda'\setminus V}\|\le4\lambda^{-1+c_0}`$, $`\|K\|\le2+16\lambda^{-1+c_0}\le3`$, $`\|S\|\le\lambda^2`$, $`|\varphi|\le\lambda^{2|V|}`$. In (c) all crossings in Lemma 2 together cost $`\le Cb^{\varepsilon'/2}b^{\beta+\varepsilon'}=Cb^{1-5\varepsilon'/2}`$, which is small against $`|m-n|\ge b/10`$. The rate is $`\ge\frac78-Cb^{-\varepsilon'}>\frac12\ge\gamma_b`$. Lemma 3(d) with $`g=1`$ gives $`|\varphi|\le144\,b^{3/2}\lambda^{2b^{\varepsilon'/2}-b^\beta}\le\lambda^{-b^\beta/2}`$.

**How many resonant sites are allowed.** Let the bound be $`b^\theta`$.

* Decay in (c): $`\theta+\beta+\varepsilon'<1`$, i.e. $`\theta<3\varepsilon'`$.
* Determinant: $`\theta<\beta`$.
* Sum of the radii in LDT(N): $`\beta-\theta>\sigma`$, i.e. $`\theta<3\varepsilon'`$.
* C(N): $`D(N)(2N)^\theta\le N^{\varepsilon'}`$, i.e. $`\theta<\varepsilon'`$.

The note has $`\theta=\varepsilon'/2`$, so all four hold.

**Proposition A.**

* C(N): a block without a site with $`|v-e|\le\lambda^{-c_0}`$ is good by the Neumann series, and each such site spoils at most $`D(N)`$ blocks.
* LDT(N): at most $`MN^{\varepsilon'/2}`$ discs of radius $`C_R^{1/M}\lambda^{-4c_0}`$ do not cover a disc of radius $`\lambda^{-3c_0}`$. At the free point $`x_1`$ all $`|v-e|\ge\lambda^{-4Mc_0}=\lambda^{-1/4}`$, so $`|\varphi|\ge1`$ for all $`\Lambda'`$ at the same $`x_1`$. Lemma 5 gives $`\le16N^{\varepsilon'/2}/c_0`$ discs with the exponent $`\frac{c_0}{64}N^{\beta-\varepsilon'/2}`$, and $`\beta-\frac{\varepsilon'}2=\sigma+\frac52\varepsilon'`$. The union over $`\le N^2`$ intervals is harmless.
* It is a true start of the induction: no C or LDT is assumed.

### (e) Proposition B: the structure near a real centre

There is no polynomial approximation in this section. $`\varphi_{\Lambda'}`$ is exactly holomorphic for $`|z-z_0|<\lambda^{-5D(N)}`$, with $`|\varphi|\le\lambda^{2D|V|}`$. The number of zeros ($`\le4H`$, $`H=6N^{\varepsilon'}DD_1`$) plays the role of the degree. So there is no approximation error.

**Long blocks.** The shift $`|\tau|k|y-y_0|`$, $`k<N`$, is $`\le\tau_+N\lambda^{-5D}\le\lambda^{-4.95D}`$, because $`\tau_+N\le\lambda^{D/20}`$ by (3.1). Lemma 7 at the block length $`D`$ allows even $`j\le\lambda^{D/10}`$. This works at every scale because $`D(N)`$ grows like $`(\log N)^6`$. In Proposition B itself $`y`$ is fixed.

**The estimate.** $`|\varphi(x_1,y)|\ge\lambda^{-H}`$ and $`|\varphi|\le\lambda^H`$. The exponent of the radii is $`\frac{N^\beta}{8H}-\frac12\ge5N^{\beta-2\varepsilon'}-\frac12\ge2N^\sigma`$, as $`H\le\frac1{40}N^{2\varepsilon'}`$ and $`\beta-2\varepsilon'=\sigma+\varepsilon'`$. Correct for every real $`y`$ and every $`e\in𝒦`$.

### (f) Proposition C: the extension

With $`b=b(q)`$, $`D_1=D_1(b)`$, $`q'=6D_1`$ the data change as follows.

| | at $`q`$ | on the way | at $`q'`$ |
|---|---|---|---|
| length of the piece in $`y`$ | $`\ge\lambda^{-q}`$ | $`\frac12\lambda^{-5D_1-1}`$ | $`\ge\lambda^{-6D_1}=\lambda^{-q'}`$ |
| smallness | $`\lambda^{-q^3}`$ | $`R`$: $`\lambda^{-q^3/2}`$ on $`ℰ_1`$, then $`\lambda^{-q^2/20}`$ on the disc; one factor: $`\lambda^{-q^{3/2}}`$ | needed: $`\lambda^{-q'^3}`$ |
| degree | $`\le d`$ | $`T^k`$ is affine | $`\le d`$ |
| norm | $`1`$ | loss $`C(1+\lvert\tau\rvert b)^d`$, polynomial in $`q`$ | normalized to $`1`$ |

**Change of scale.** $`q'`$ is polylogarithmic in $`q`$. So $`\lambda^{-q^{3/2}}`$ times a power of $`q`$ is far below $`\lambda^{-q'^3}`$.

**Analytic continuation.** On $`|x-x_0|=r_x`$ all blocks of length $`D_1`$ are good at $`y=y_0`$ (Lemma 12), and by Lemma 7 also for complex $`|y-y_0|\le r_y=\lambda^{-5D_1}`$. So $`\varphi`$ has no zero there, and $`n`$ is constant. Jensen's formula gives $`n\le2D_1|V|\le q^{1/4}`$. Only symmetric functions of the $`\zeta_i(y)`$ are continued, so collisions of zeros do no harm. In Step 4 at most $`\frac{q^2}5`$ discs of radius $`\le\lambda^{-\frac52q+\frac12}`$ cannot cover a set of measure $`b^{-2}\lambda^{-q}`$.

**Second proof of Step 4.** The harmonic measure of $`ℰ_1`$, seen from $`y_1`$ in the disc $`|y-y_1|<r_y/2`$, is $`\ge\frac1{2q}`$, because the capacity of $`ℰ_1`$ is $`\ge|ℰ_1|/4`$. The two-constants theorem gives $`|R(y_1)|\le c_d^{\,n}\lambda^{-q^2/4}`$. This is stronger than the claim.

**Loss and number of steps.** P(q) is a yes/no statement, and each step produces a datum with the full normalization (D1)–(D3). So nothing accumulates. The values $`q_{i+1}=\Phi(q_i)<q_i`$ are integers, so there are finitely many steps, and their number does not matter.

### (g) Parameters, order, uniformity

The order is $`\varepsilon\to\varepsilon',\beta,\sigma,\kappa\to d_1\to d`$; $`(v,𝒦)\to\rho_v,C_v,\rho_1,M,C_R`$; $`(v,𝒦,d)\to\eta_1,r_1,C_1`$; $`\varepsilon\to C_3,C_4`$; $`A\to A_1,A_2`$; then $`C_*`$, $`c_0`$, $`a_0=c_0/C_*`$, $`a'=a_0/2`$; then the thresholds for $`N,b,q`$; then $`q_*`$; and $`\lambda_0`$ at the very end.

* No constant is used before it is chosen.
* No threshold for $`N,b,q`$ depends on $`\lambda,e,z_0`$ or $`Q`$. The only constants that depend on a scale are those of Section 8 (on $`q_{\max}`$), and the note says so.
* $`\omega_1,\omega_2`$ enter only through $`A,c_\omega`$, so the uniformity claimed after Theorem 1 is right.
* All statements are uniform in $`e\in𝒦`$. In Proposition C the energy does not change.

## 4. The unchanged parts, decisive points only

* **Lemma 1.** $`\lceil D/2\rceil-1\ge D/4`$ holds for all integers $`D\ge3`$, so for $`D\ge4`$. The boundary terms are $`\le4\lambda^{-D/16}\le\frac12`$.
* **Lemma 2.** After a crossing the distance to $`V`$ is $`>\ell`$. So two crossings are never consecutive, and $`(\nu-1)(\ell-D)\le g`$. The hulls of the components with their neighbours have total length $`\le|V^+|+p`$. Correct also for $`V=\emptyset`$ and for components at the ends of $`\Lambda`$.
* **Lemma 3.** $`\|G_\Lambda\|\le g+(1+2g)^2\|S^{-1}\|\le9g^2(1+\|S^{-1}\|)`$. Correct for complex $`z`$, $`V=\Lambda`$, $`|V|=1`$, $`\|G_\Lambda\|=\infty`$.
* **Lemma 5.** $`n\le4a/\log K`$ (Jensen), $`\frac{11}9\cdot2a\le3a`$ (Harnack), $`2\rho'\le\rho`$.
* **Lemma 6.** Greedy points, divided differences for the real and the imaginary part.
* **Lemma 7.** The perturbation is $`\le\lambda^{-4N}`$, and $`2\lambda^{-2N}<\frac14\lambda^{-N}`$.
* **Lemma 11.** At most $`2|𝒥|+1`$ intervals; $`|V^+|\le20N^{1-2\varepsilon'}`$; the margin $`\gamma_D-\gamma_N\approx\frac14D^{-1/2}`$ beats $`\frac8D+504N^{-\varepsilon'}`$, because $`D`$ is polylogarithmic.
* **Lemma 12.** $`D(D_1)\le D-1`$ and $`D_1^\sigma\ge10D`$.

## 5. General points

* **Sentences stronger than what is proved.** I found none in my part.
* **Attempts to break the lemmas.** Nothing broke. I tried critical levels and levels near them; levels outside the range of $`v`$; $`V=\emptyset`$; exactly algebraic levels (there Lemma 8 or Lemma 13 fails, as it should); $`\tau=0`$, $`\omega_1=0`$, where every orbit stays on a vertical circle; frequencies with large $`A`$, where many near returns of the orbit lie on a short segment (harmless because $`C_*`$ grows with $`A`$); contact of high order between the curve of bad points and $`Q`$ (E6).
* **Use in Section 10.** Propositions A, B, C are used there with the hypotheses and in the ranges in which they are proved. Proposition C is never used below $`q_*`$.

## 6. Numerical and exact tests

They are not part of a proof. Scripts and logs are in `checks/part-2-audit-a`.

* (0.2) for $`k\le11`$, the map of Step 6, the example in 0.2 and the product formulas in 3(a): symbolic, correct.
* Lemma 1: 84418 cases. Lemma 2 (40 digits): 8843 parameter sets. Lemma 3 (a)–(d): 3826 complex cases. Lemma 5: 7542 functions with clustered zeros. Lemma 6 with the constant of the proof. No violation.
* The inequalities "for $`N`$ (or $`q`$) large" of Sections 3, 5, 6, 7 in logarithmic variables, $`\varepsilon'=\frac1{40},\frac1{400}`$, $`A=1,10`$: each holds from some point on ($`\log N`$ between $`6\cdot10^3`$ and $`4\cdot10^5`$, $`\log q`$ between $`630`$ and $`2000`$) and does not fail again in the tested range.
* Lemma 8 for five functions, with critical curves and a degenerate minimum: bounded number of zeros, positive lower constant.
* Lemma 13 with 70 digits, $`v=\cos2\pi x+a\cos2\pi y`$, $`a=0.5,0.9`$, $`d=1,2,3`$, random base points, critical points and complex branches included: the smallest possible size of $`Q`$ on a branch over $`|Y|\le l`$ behaves like $`l^2,l^5,l^9`$. These are the orders $`\frac12(d^2+3d)`$ of E6. At single points the local exponent reached $`3.7,6.9,11.5`$.
* Proposition 1(i) on real and complex branches at critical points, exact arithmetic (partly modulo a prime): no relation of degree $`\le5`$ for $`\cos+a\cos`$ ($`a=\frac14,\frac9{16},1,4`$), for the products at their maximum and for the degenerate minimum. The only relation found is the line at the exceptional level of $`a=1`$.
* Toy version of Section 7, Steps 2–6, on $`𝕋^2`$ with $`\tau=0,1,2,-1`$ (12 sites, two resonances): $`n`$ is constant, the mean value defect of $`R`$ is below $`10^{-33}`$, $`E`$ is an eigenvalue at the zeros, the change of variables and the degree are correct.

## 7. Literature quoted in 0.3

I read W. Liu, arXiv:2007.00578v1 (Theorems 3.2, 3.3, 3.15, Corollary 3.17, Remark 4) and Goldstein–Schlag, preprint ESI 845 (Corollary 9.2, Proposition 10.2). The exponents $`\frac1{18}-\varepsilon`$ and "every number $`<\frac13`$", each for almost every frequency, are quoted correctly.

## 8. Comparison with the first part and its two audits

I read the two audits after I had formed my opinion. The texts of Lemmas 1, 2, 3, 5, 6, 11, 12 and of Propositions B and C differ from the first part only in the ways the note declares. Both audits call these parts VALID, and I agree. Their remarks on $`\eta_0\le\frac12`$, finite sets $`\Lambda`$, $`\Phi(q)`$ for $`q>1`$ and Theorem 2 for $`\varepsilon>\frac12`$ are taken into account in the new text.

## 9. Limits

* Propositions K, D, E, F, Lemma 17 and Section 11 are not my part. I read Sections 4 and 8–10 with the computations and saw no error.
* I did not look for the reports of the author's helpers.
* The scales $`N\ge N_0`$ of the proof are out of reach of any computation, so the tests concern single lemmas only. Nothing was formalized in a proof assistant.
