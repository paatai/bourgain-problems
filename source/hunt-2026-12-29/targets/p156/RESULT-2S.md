*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. Supplement to `RESULT-2.md` ([R2]) in this folder. Another AI agent, who had no part in writing it, audited it (`AUDIT-RESULT-2S.md`) and found no error and no gap; three optional remarks of the audit are made in this version. It is not refereed, and no human has checked it. The sha256 of [R2] in the text belongs to the version before the editorial corrections. sha256 of the version of the supplement that was audited: 54434e355e7f976d302df92759ba2709edfaab356ffa6c8ce66bbba00785fcd3.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# P156, supplement to the second part. Trigonometric polynomials that are constant on segments; the potential cos 2πx + cos 2πy

[R1] is `RESULT.md` and [R2] is `RESULT-2.md` (sha256 `dcb4515d82daebd112c6230e90d5aa9329ff699a9c55d1866a377d3e66565293`). Notation, conventions and numbers of lemmas, sections and equations without the letter S are those of [R2]. [R2, Corollary (2)] leaves open the energies near the finitely many levels at which a trigonometric polynomial $`v`$ is constant on a segment. Here they are included, under an explicit condition on $`v`$ and $`T`$, by second order perturbation theory. For $`v=\cos2\pi x\pm\cos2\pi y`$ the condition holds for all Diophantine frequencies.

The hypothesis on $`v`$ enters in [R2] only through Lemmas 8 and 13, that is, in Lemma 9, in the proof of LDT(N) in Proposition A, and in Proposition D. Lemma 8 remains true at all levels (S.1). Lemma 9 and Proposition D are replaced by Lemma 9S and Proposition DS below. Everything else is used without any change, except that for the rotation a change of coordinates is made; its effect on the large deviation estimate is treated in S.3.

## S.0 Results

Let $`v`$ be a real trigonometric polynomial on $`𝕋^2`$ which is not of the form $`u(ax+by)`$ with $`(a,b)\inℤ^2`$. By Proposition 1(ii) and the proof of Proposition 1(iii) there are, modulo $`ℤ^2`$, only finitely many lines in $`ℝ^2`$ on which $`v`$ is constant, and they are of the form $`\{ax+by=c\}`$ with $`(a,b)\inℤ^2`$ primitive, $`c\inℝ`$. Let $`ℒ`$ be a set of representatives, and let $`\Sigma\subsetℝ`$ be the finite set of the values of $`v`$ on these lines. For $`\ell\inℒ`$ let $`e_\ell`$ be the value of $`v`$ on $`\ell`$, and
```math
\ell=\{L_\ell=0\},\qquad L_\ell(x,y)=a_\ell x+b_\ell y-c_\ell,\quad(a_\ell,b_\ell)\inℤ^2\text{ primitive},\ c_\ell\inℝ .
```
Let $`m_\ell\ge1`$ be the order of vanishing of $`v-e_\ell`$ on $`\ell`$, that is
```math
v-e_\ell=L_\ell^{\,m_\ell}\,g_\ell\quad\text{near }\ell,\qquad g_\ell\text{ real analytic near }\ell,\quad g_\ell|_\ell\not\equiv0 .\qquad\text{(S.1)}
```
We need the following conditions on $`(v,T)`$; $`\ell`$ runs through $`ℒ`$.

* **(N0)** Either $`\tau\ne0`$, (T1) holds, and no line in $`ℒ`$ is horizontal ($`a_\ell\ne0`$); or $`\tau=0`$ and $`(\omega_1,\omega_2)`$ is a Diophantine vector, i.e. $`\|n_1\omega_1+n_2\omega_2\|\ge c_\omega|n|^{-A}`$ for $`n\inℤ^2\setminus\{0\}`$.
* **(N1)** For every $`j\inℤ\setminus\{0\}`$ the function $`v\circ T^j`$ is not identically equal to $`e_\ell`$ on $`\ell`$.
* **(N2)** $`g_\ell`$ is not constant on $`\ell`$; $`v\circ T`$ and $`v\circ T^{-1}`$ are not constant on $`\ell`$; $`v\circ T+v\circ T^{-1}`$ is not identically equal to $`2e_\ell`$ on $`\ell`$.

**Theorem 3.** *Let $`v`$ be a real trigonometric polynomial on $`𝕋^2`$, not of the form $`u(ax+by)`$, and let (N0), (N1), (N2) hold. For every $`\varepsilon>0`$ there is $`\lambda_0=\lambda_0(v,T,\varepsilon)`$ such that for every $`\lambda\ge\lambda_0`$ there is $`C=C(v,T,\varepsilon,\lambda)`$ with*
```math
|k(E)-k(E')|\le C\exp\Big(-\Big(\log\frac1{|E-E'|}\Big)^{1-\varepsilon}\Big)\qquad\text{for all }E,E'\inℝ,\ 0<|E-E'|\le\tfrac12 .
```
*Moreover the statements of Theorem 2 hold uniformly in $`E\inℝ`$.*

In contrast to the remark after Theorem 1 of [R2], $`\lambda_0`$ and $`C`$ depend here on $`T`$ itself, through $`C(j)`$ in (S.3) and through the compactness argument in Lemma S2.

**Corollary 3.** *Let $`v=\cos2\pi x+a\cos2\pi y`$ with a real number $`a\ne0`$, and let $`T`$ be the skew-shift $`(x,y)\mapsto(x+y,y+\omega)`$ with a Diophantine $`\omega`$, or the rotation of $`𝕋^2`$ by a Diophantine vector. Then for every $`\varepsilon>0`$ and every $`\lambda\ge\lambda_0(a,T,\varepsilon)`$ the IDS has the modulus of continuity $`C\exp(-(\log\frac1h)^{1-\varepsilon})`$ on $`ℝ`$.*

*Proof of Corollary 3 from Theorem 3.* For $`|a|\ne1`$ this is Corollary (1) of [R2]. Let $`a=\pm1`$. By the example at the end of [R2, 2.2] $`ℒ`$ consists of the two lines $`\ell_\pm=\{x\pm y=c\}`$ with $`c=\frac12`$ if $`a=1`$ and $`c=0`$ if $`a=-1`$, and $`e_\ell=0`$. So $`\cos2\pi c=-a`$ and $`\sin2\pi c=0`$. The lines are not horizontal. As $`\partial_xv=-2\pi\sin2\pi x\not\equiv0`$ on $`\ell_\pm`$, we have $`m_\ell=1`$ and $`g_\ell=-2\pi\sin2\pi x`$ on $`\ell_\pm`$, which is not constant.

*Rotation.* $`v\circ T^j`$ is constant on $`\ell_\pm`$ iff $`v`$ is constant on the parallel line $`\ell_\pm+j(\omega_1,\omega_2)`$, i.e. iff $`j(\omega_1\pm\omega_2)\inℤ`$. This does not happen for $`j\ne0`$. On $`\ell_\pm`$ we have $`\cos2\pi x=-a\cos2\pi y`$, so
```math
v\circ T+v\circ T^{-1}=2\cos2\pi x\cos2\pi\omega_1+2a\cos2\pi y\cos2\pi\omega_2=2a\cos2\pi y\,(\cos2\pi\omega_2-\cos2\pi\omega_1).
```
This vanishes identically only if $`\omega_1+\omega_2\inℤ`$ or $`\omega_1-\omega_2\inℤ`$, which is excluded.

*Skew-shift.* Here $`T^{-1}(x,y)=(x-y+\omega,\,y-\omega)`$, and $`T^j`$ maps the line $`\{x+by=c\}`$ onto $`\{x+(b-j)y=c+(bj-\frac{j(j+1)}2)\omega\}`$. If $`v\circ T^j=0`$ on $`\ell_+`$ or $`\ell_-`$ with $`j\ne0`$, then this line is mapped to one of the lines $`\ell_\pm`$ modulo $`ℤ^2`$; so $`b-j=\pm1`$, i.e. $`(b,j)=(1,2)`$ or $`(b,j)=(-1,-2)`$, and the constant is $`c-\omega`$, resp. $`c+\omega`$. It would have to be $`c`$ modulo $`1`$, but $`\omega\notinℤ`$. This is (N1). On $`\ell_+`$, where $`x=c-y`$,
```math
v\circ T=-a+a\cos2\pi(y+\omega),\qquad v\circ T^{-1}=-a\cos2\pi(2y-\omega)+a\cos2\pi(y-\omega),
```
and on $`\ell_-`$, where $`x=c+y`$,
```math
v\circ T=-a\cos4\pi y+a\cos2\pi(y+\omega),\qquad v\circ T^{-1}=-a\cos2\pi\omega+a\cos2\pi(y-\omega).
```
None of these four functions is constant. In both cases exactly one of the two functions contains the frequency $`2`$ in $`y`$; so $`v\circ T+v\circ T^{-1}`$ is not constant. This is (N2). $`\square`$

*Remark S1 (exceptional frequencies).* Let $`g_\ell`$ be nonconstant on $`\ell`$ for all $`\ell\inℒ`$.

(a) *Skew-shift ($`\tau=1`$, $`\omega_1=0`$), no horizontal line in $`ℒ`$.* $`T^j\ell`$ has the normal vector $`(a_\ell,b_\ell-ja_\ell)`$, so for given $`v`$ only finitely many $`j`$ have to be considered in (N1). Each of the remaining conditions in (N1), (N2) says that a certain function of $`(\omega,Y)`$, which is a trigonometric polynomial in $`\omega`$ for every $`Y`$, does not vanish for all $`Y`$. So for each of them the set of exceptional $`\omega\in𝕋`$ is either finite or all of $`𝕋`$. The second case can occur: for $`v=\sin2\pi x\,\sin2\pi(x+y)`$ the line $`\{x+y=0\}`$ is mapped onto $`\{x=0\}`$ for every $`\omega`$.

(b) *Rotation.* (N1) and the second condition in (N2) fail only on countably many lines $`\{j(a_\ell\omega_1+b_\ell\omega_2)\in c'+ℤ\}`$, $`j\ne0`$, in the plane of $`(\omega_1,\omega_2)`$. The set of all $`\omega=(\omega_1,\omega_2)`$ with $`v(z+\omega)+v(z-\omega)=2e_\ell`$ for all $`z\in\ell`$ is a real analytic subset of $`𝕋^2`$; it is not $`𝕋^2`$, because otherwise $`v-e_\ell`$ would be odd with respect to every point of $`\ell`$, hence invariant under all translations parallel to $`\ell`$, i.e. $`v=u(a_\ell x+b_\ell y)`$. So (N0), (N1), (N2) hold for almost every $`(\omega_1,\omega_2)`$.

**Idea.** Near a level $`e_*\in\Sigma`$ the set $`\{v=e\}`$ is, at first order, close to a union of lines $`\ell`$ and of non-algebraic curves. On $`\ell`$ the site $`k`$ is resonant for *all* $`y`$, and the exact position of the curve of bad points is decided at second order: with $`\nu=e-e_*`$ and $`L=L_\ell`$ the equation for $`Z=T^k(x,y)`$ is
```math
L(Z)^{m}g_\ell(Z)=\nu+\lambda^{-2}\Big(\frac{\chi_+}{v(TZ)-e}+\frac{\chi_-}{v(T^{-1}Z)-e}\Big)+\dots,
```
$`\chi_\pm\in\{0,1\}`$. If $`y`$ is the parameter on $`\ell`$, then $`L^m`$ is proportional to a *periodic* function $`f(y)`$. A periodic meromorphic function which is not constant is not algebraic. (N2) says that $`f`$ is never constant. This is the argument of [R1, Section 7], where the lines are $`x=\mathrm{const}`$ and $`m,g_\ell`$ do not depend on $`y`$; but now two small parameters, $`\nu`$ and $`\lambda^{-2}`$, compete.

## S.1 Preparations

**Coordinates.** If $`\tau=0`$, choose coordinates $`z'=𝖬z`$ on $`𝕋^2`$, $`𝖬\in SL_2(ℤ)`$, such that no line in $`ℒ`$ is horizontal; there are only finitely many directions, and $`𝖬`$ depends on $`v`$ only. The rotation by $`\omega=(\omega_1,\omega_2)`$ becomes the rotation by $`𝖬\omega`$, and $`\|n\cdot𝖬\omega\|=\|(𝖬^{𝖳}n)\cdot\omega\|\ge c_\omega|𝖬^{𝖳}n|^{-A}`$; so $`𝖬\omega`$ is a Diophantine vector with the same $`A`$ and another $`c_\omega`$. The other hypotheses of Theorem 3, the operators $`H(z)`$ and their IDS do not depend on the coordinates. The parameters $`D(N),\beta,\sigma,\gamma_N`$ depend on $`T`$ through $`A`$ only; so the notion "good" and the counting statement C(N) do not depend on the coordinates either. The large deviation estimate does (it concerns the measure in $`x`$ for fixed $`y`$); see S.3. So from now on until the end of S.2 $`a_\ell\ne0`$ for all $`\ell\inℒ`$ in all cases, and (T1), (T2) hold. We put $`𝒦=[-e_0,e_0]`$ throughout.

**Lemma 8 holds for $`𝒦=[-e_0,e_0]`$.** The only property used in its proof is that $`v(\cdot,y)-e`$ does not vanish identically for real $`y`$ and $`e\in𝒦`$. This is true: otherwise $`v`$ would be constant on a horizontal line.

**Lemma 13S (uniform finite intersection with loss).** *Let $`d\inℕ`$ and $`\Sigma\ne\emptyset`$. There are $`\eta_1\in(0,1)`$ with $`\eta_1\le\frac12\min(\rho_v,\rho_1)`$, $`r_1\inℕ`$, $`C_1\ge1`$ depending on $`v,d`$ only such that the following holds for all $`e\in[-e_0,e_0]\setminus\Sigma`$, with $`\varrho_e:=\min(1,\mathrm{dist}(e,\Sigma))`$: for all $`z_0=(x_0,y_0)\inℝ^2`$, all $`Q\inℂ[y,x]`$ with $`\deg Q\le d`$, $`\|Q\|_{z_0}=1`$, and all $`\delta\in(0,1]`$ the set*
```math
\big\{y\inℝ:|y-y_0|\le\eta_1\varrho_e^{C_1},\ \exists x\inℂ:\ |x-x_0|\le\eta_1,\ |v(x,y)-e|\le\delta,\ |Q(y,x)|\le\delta\big\}
```
*has measure at most $`C_1\varrho_e^{-C_1}\delta^{1/r_1}`$.*

*Proof.* We follow the proof of Lemma 13. By compactness it suffices to consider $`p=(z_0,e,\hat Q)`$ in a neighbourhood $`𝒰`$ of a fixed $`p_*=(z_*,e_*,\hat Q_*)`$ in $`𝒫`$, now with $`e_*\in[-e_0,e_0]`$ arbitrary. Case 1 does not change. In Case 2 we choose $`r`$ smaller than a constant $`r_{ℂ}>0`$, which is defined as follows. Claim 1 in the proof of Proposition 1 holds, with the same proof, for points $`z_*\inℂ^2`$, with $`c=ax_*+by_*\inℂ`$ and the complex line $`\{ax+by=c\}`$. *There are only finitely many complex lines $`\{ax+by=c\}`$, $`(a,b)\inℤ^2`$ primitive, $`c\inℂ`$, modulo $`ℤ^2`$, on which $`v`$ is constant.* Indeed, let $`v=\sum_{m\in𝒮}\hat v(m)𝐞(m\cdot z)`$ be constant on such a line, $`p`$ a point on it, and fix $`m_1\in𝒮\setminus\{0\}`$. The function $`\sum_m\hat v(m)𝐞(m\cdot p)\,𝐞(t\,m\cdot(-b,a))`$ is constant in $`t`$; so either $`m_1\cdot(-b,a)=0`$, or the term of $`m_1`$ is cancelled and $`(m-m_1)\cdot(-b,a)=0`$ for some $`m\in𝒮`$, $`m\ne m_1`$. Hence $`(a,b)`$ is parallel to $`m_1`$ or to one of the vectors $`m-m_1`$: finitely many directions. For each of them the functions $`g_n`$ in the proof of Proposition 1(iii) are trigonometric polynomials, and $`g_n\not\equiv0`$ for some $`n\ne0`$ has only finitely many zeros in $`ℂ/ℤ`$. Let $`r_{ℂ}`$ be the minimum of $`1`$ and of the numbers $`|\mathrm{Im}\,c|/(1+|a|)`$ for those of these lines which have $`c\notinℝ`$.

Let $`𝒱`$ be a neighbourhood of $`p_*`$ in the real vector space of all $`(x_0,y_0,e,\hat Q)`$ such that everything in Case 2 (the number $`n`$, $`|v_p|\ge c`$ on $`|X|=r`$, $`|Y|\le\eta`$, and the definition of $`R_p`$) works for $`p\in𝒱`$ and $`\hat Q\ne0`$ there. $`R_p(Y)`$ is a polynomial in $`Y`$, in the coefficients of $`\hat Q`$ and in the power sums of the $`\zeta_i(p,Y)`$, and the power sums are integrals over the circle $`|X|=r`$ of functions that depend analytically on $`p`$ and $`Y`$. So $`R_p(Y)`$ extends to a holomorphic function of $`(p,Y)`$ for $`|Y|<\eta`$ and $`p`$ in a complex neighbourhood $`𝒱_{ℂ}`$ of $`p_*`$ (the real and imaginary parts of the coefficients of $`\hat Q`$ become independent complex variables), and by Cauchy's formula in $`Y`$ all functions $`p\mapsto R_p^{(k)}(0)`$, $`k\ge0`$, are holomorphic on the same set $`𝒱_{ℂ}`$. The decreasing sequence of the analytic sets $`\{p\in𝒱_{ℂ}:R_p^{(j)}(0)=0\text{ for }j\le k\}`$, $`k=0,1,\dots`$, is stationary on every compact subset of $`𝒱_{ℂ}`$. So after shrinking $`𝒱`$ there is $`r_0\ge1`$ such that for $`p\in𝒱`$
```math
\Theta(p):=\sum_{k\le r_0}|R_p^{(k)}(0)|^2=0\quad\Longrightarrow\quad R_p^{(k)}(0)=0\ \text{ for all }k\quad\Longrightarrow\quad R_p\equiv0 .
```

*If $`p\in𝒱`$ and $`R_p\equiv0`$, then $`e\in\Sigma`$.* As in the proof of Lemma 13, $`W_p=\prod_i(X-\zeta_i(p,Y))`$ and $`\hat Q`$ have a common factor $`W_1\inℂ\{Y\}[X]`$ which is monic of positive degree in $`X`$. $`W_1(\cdot,0)`$ divides $`\prod_i(X-\zeta_i(p,0))`$, so it has a zero $`X_1`$ with $`|X_1|<r`$, and the germs of $`v_p`$ and $`\hat Q`$ at $`(X_1,0)`$ have a common factor which is not a unit. By Claim 1 in the proof of Proposition 1 at the complex point $`z_1=(x_0+X_1,y_0)`$, $`v=e`$ on a line $`\{ax+by=c\}`$ with $`c=a(x_0+X_1)+by_0`$, where we may take $`(a,b)`$ primitive. As $`|\mathrm{Im}\,c|\le|a|r<(1+|a|)r_{ℂ}`$, we have $`c\inℝ`$. So $`v=e`$ on a real line, i.e. $`e\in\Sigma`$.

Now we apply Łojasiewicz's inequality to the real analytic function $`\Theta`$ on $`𝒱`$ and a compact neighbourhood $`𝒰'\subset𝒱`$ of $`p_*`$: either $`\Theta\ge c>0`$ on $`𝒰'`$, or $`\Theta(p)\ge c\,\mathrm{dist}(p,\{\Theta=0\})^{C}`$ on $`𝒰'`$; here the distance is at least $`c\,\mathrm{dist}(e,\Sigma)`$. So in all cases, with $`𝒰=𝒰'\cap𝒫`$,
```math
\max_{0\le k\le r_0}|R_p^{(k)}(0)|\ge c\,\varrho_e^{\,C}\qquad(p\in𝒰,\ e\notin\Sigma).
```
The derivatives of $`R_p`$ up to the order $`r_0+1`$ are bounded by $`C`$ on $`\{|Y|\le\eta/2\}`$. The proof of Lemma 6, with $`c'=c\varrho_e^{\,C}`$, requires only $`2C'\eta_0\le c'/2`$ and gives $`c'/2\le C(r_0)\delta'\mu^{-r_0}`$. So there are $`\eta_1>0`$ and $`C_1`$ with
```math
|\{Y\inℝ:|Y|\le\eta_1\varrho_e^{C_1},\ |R_p(Y)|\le\delta'\}|\le C_1\varrho_e^{-C_1}\delta'^{1/r_0}\qquad(p\in𝒰,\ e\notin\Sigma,\ \delta'>0).
```
The last part of the proof of Lemma 13 ("Smallness of $`R_p`$") does not change. $`\square`$

*The two facts used in this proof are standard.* A decreasing sequence of analytic subsets of an open set in $`ℂ^n`$ is stationary on every compact subset: J.-P. Demailly, *Complex Analytic and Differential Geometry* (version of 21 June 2012, on the author's page), Chapter II, Theorem (5.5), p. 103. For a real analytic function $`\Theta`$ on an open set $`𝒱\subsetℝ^n`$ with zero set $`𝒵\ne\emptyset`$ and a compact $`𝒰'\subset𝒱`$ there are $`c,C>0`$ with $`|\Theta(p)|\ge c\,\mathrm{dist}(p,𝒵)^C`$ on $`𝒰'`$ (Łojasiewicz's inequality): E. Bierstone, P. D. Milman, *Semianalytic and subanalytic sets*, Publ. Math. IHES 67 (1988), Theorem 6.4 and Remark 6.5, p. 34 (applied on a finite union of closed cubes in $`𝒱`$ which contains $`𝒰'`$ and a point of $`𝒵`$).

**The function $`G`$.** Let $`e_*\in\Sigma`$, let $`ℒ(e_*)`$ be the set of $`\ell\inℒ`$ with $`e_\ell=e_*`$, and
```math
G(z)=G_{e_*}(z)=(v(z)-e_*)\prod_{\ell\inℒ(e_*)}\big(\sin\pi L_\ell(z)\big)^{-m_\ell},\qquad\bar m=\bar m(e_*)=\sum_{\ell\inℒ(e_*)}m_\ell .\qquad\text{(S.2)}
```
$`\sin\pi L_\ell`$ vanishes, to first order, exactly on the complex lines $`L_\ell=n`$, $`n\inℤ`$; these are the translates of $`\{L_\ell=0\}`$ by integer vectors, so $`v-e_*`$ vanishes on them to the order $`m_\ell`$. Different lines have coprime equations at a common point. Hence $`G`$ is an entire function on $`ℂ^2`$. It is real on $`ℝ^2`$, and $`|G|`$ is invariant under $`ℤ^2`$. As a function of $`𝐞(x/2),𝐞(y/2)`$, $`G`$ is a quotient of two Laurent polynomials which is holomorphic on $`(ℂ\setminus\{0\})^2`$; so it is a Laurent polynomial, i.e. $`G`$ is a trigonometric polynomial with frequencies in $`\frac12ℤ^2`$.

**Lemma S1.** *(i) If $`z_*\inℝ^2`$ and $`Q\inℂ[x,y]`$ is not constant, then the germs of $`G`$ and $`Q`$ at $`z_*`$ have no common factor in $`𝒪_{z_*}`$ except units. (ii) Lemma 8 and Lemma 13 hold with $`G(x,y)`$ in place of $`v(x,y)-e`$ (with constants which depend on $`v`$, $`e_*`$, and $`d`$ only).*

*Proof.* (i) Suppose $`g_1`$ is an irreducible common factor. Then $`g_1`$ divides $`v-e_*`$ and $`v(z_*)=e_*`$. By the proof of Claim 1 in the proof of Proposition 1 the parametrization of $`\{g_1=0\}`$ used there runs through a complex line; so $`\{g_1=0\}`$ is, near $`z_*`$, a line $`\{ax+by=c\}`$, $`c\inℝ`$, on which $`v=e_*`$. This line is $`\{L_\ell=n\}`$ for some $`\ell\inℒ(e_*)`$, $`n\inℤ`$. As $`g_1`$ is irreducible, it is $`L_\ell-n`$ times a unit, and $`L_\ell-n`$ divides $`G`$ in $`𝒪_{z_*}`$. Then $`(L_\ell-n)^{m_\ell+1}`$ divides $`v-e_*`$ in $`𝒪_{z_*}`$, and by (S.1) (translated by an integer vector) $`L_\ell-n`$ divides $`g_\ell`$ near $`z_*`$, i.e. $`g_\ell`$ vanishes on a part of $`\ell`$; so $`g_\ell|_\ell\equiv0`$, a contradiction. (ii) For real $`y`$ the function $`G(\cdot,y)`$ is not identically $`0`$, because otherwise $`v=e_*`$ on a horizontal line. With this and (i) the proofs of Lemmas 8 and 13 apply without change to the single function $`G`$; $`|G|`$ is periodic. (If $`G`$ is constant, it has no zeros; then take $`M=1`$ in Lemma 8. For $`v=\cos2\pi x\pm\cos2\pi y`$ we have $`G=\pm2`$.) $`\square`$

**Lemma 9S (resonant sites, all levels).** *There are $`C_*\ge1`$ and $`N_1`$ depending on $`v,T,\varepsilon`$ only such that*
```math
\#\{0\le j\le N:|v(T^jz)-e|\le N^{-C_*}\}\le N^{\varepsilon'/2}\qquad\text{for all }N\ge N_1,\ z\inℝ^2,\ e\in[-e_0,e_0].
```

*Proof.* If $`\Sigma=\emptyset`$, this is Lemma 9. Let $`\Sigma\ne\emptyset`$. The last line of the proof of Proposition K gives the bound $`N^{3\kappa}𝒟^{31}\le\frac12N^{\varepsilon'/2}`$ for large $`N`$; so we use Proposition K with $`\frac12N^{\varepsilon'/2}`$ in the conclusion. $`C_7,C_8,C_9`$ are constants $`\ge1`$ which depend on $`v,T,\varepsilon`$ only, and $`N`$ is large.

*1. Visits to a neighbourhood of a line.* Let $`\ell\inℒ`$ and $`C_9=3A+2`$. *At most two $`j\in[0,N]`$ satisfy $`\|L_\ell(T^jz)\|\le N^{-C_9}`$.* By (0.2) $`\theta_j:=L_\ell(T^jz)`$ is a polynomial in $`j`$ of degree $`\le2`$, and the coefficient of $`j^2`$ is $`\frac12a_\ell\tau\omega_2`$. If $`\tau\ne0`$ and $`j_1<j_2<j_3`$ are three such $`j`$, then
```math
(j_3-j_2)\theta_{j_1}-(j_3-j_1)\theta_{j_2}+(j_2-j_1)\theta_{j_3}=\tfrac12a_\ell\tau\omega_2\,(j_2-j_1)(j_3-j_2)(j_3-j_1)=n\omega_2,
```
where $`n`$ is an integer, since the product of the three differences is even, and $`0<|n|\le CN^3`$. So $`\|n\omega_2\|\le4N\cdot N^{-C_9}`$, but $`\|n\omega_2\|\ge cN^{-3A}`$ by (T1), a contradiction. If $`\tau=0`$ and $`j_1<j_2`$ are two such $`j`$, then $`\|(j_2-j_1)(a_\ell\omega_1+b_\ell\omega_2)\|\le2N^{-C_9}`$, which contradicts (N0).

*2. Visits to a neighbourhood of $`\{G=0\}`$.* Let $`e_*\in\Sigma`$, $`G=G_{e_*}`$. *There is $`C_8`$ such that $`\#\{0\le j\le N:|G(T^jz)|\le N^{-C_8}\}\le\frac12N^{\varepsilon'/2}`$ for all $`z\inℝ^2`$.* The proof of Lemma 9 applies with $`G`$ in place of $`v-e`$: $`𝔅=\{z\inℝ^2:|G(z)|\le\delta_0\}`$ is invariant under $`ℤ^2`$; $`p`$ is now a polynomial with $`|p(s,w)-G(w,s)|\le\delta_0`$ for $`|s|\le1`$, $`|w|\le3`$, $`P=p^2-4\delta_0^2`$; for large $`N`$ we have $`P\not\equiv0`$, because $`G\not\equiv0`$; and Lemmas 8 and 13 are used for $`G`$, which is allowed by Lemma S1. (If $`G`$ is a constant, then $`𝔅=\emptyset`$ for large $`N`$.)

*3. Levels close to $`\Sigma`$.* Put $`C_7=C_8+\bar mC_9+1`$, with the maximum of $`\bar m(e_*)`$ over $`e_*\in\Sigma`$ and a common $`C_8`$ for all $`e_*`$. Let $`|e-e_*|\le N^{-C_7}`$ and $`|v(T^jz)-e|\le N^{-C_*}`$ with $`C_*\ge C_7`$. Then $`|v(T^jz)-e_*|\le2N^{-C_7}`$. If $`|G(T^jz)|>N^{-C_8}`$, then $`\prod_{\ell\inℒ(e_*)}|\sin\pi L_\ell(T^jz)|^{m_\ell}\le2N^{C_8-C_7}\le N^{-\bar mC_9}`$, so $`\|L_\ell(T^jz)\|\le\frac12|\sin\pi L_\ell(T^jz)|\le N^{-C_9}`$ for some $`\ell\inℒ(e_*)`$. By 1 and 2 the number of these $`j`$ is $`\le\frac12N^{\varepsilon'/2}+2|ℒ|\le N^{\varepsilon'/2}`$.

*4. The other levels.* Let $`\mathrm{dist}(e,\Sigma)>N^{-C_7}`$; so $`\varrho_e\ge N^{-C_7}`$. We repeat the proof of Lemma 9 with the constants $`\eta_1,r_1,C_1`$ of Lemma 13S (for $`d=4d_1^2`$) and
```math
A_2=r_1(A+2C_1C_7+1),\qquad C_*=\max\big(C_7,\ M(C_3+A_2+1)\big).
```
Only the proof of (K2) changes. Let $`\ell_2=\eta_1N^{-C_1C_7}t_0/C_4`$, $`[y_0,y_0+\ell_2]\subset I''`$, and $`x_0,z_0,Q`$ as there. For $`y\in[y_0,y_0+\ell_2]`$ and $`x=\xi(y)`$ we have $`|y-y_0|\le\eta_1\varrho_e^{C_1}`$, $`|x-x_0|\le\eta_1`$, $`|v(x,y)-e|\le3\delta_0\le3\delta_1`$, $`|Q(y,x)|\le C\delta_1`$. So Lemma 13S gives $`cN^{-A-C_1C_7}\le\ell_2\le C_1N^{C_1C_7}(C\delta_1)^{1/r_1}\le CN^{-A-C_1C_7-1}`$, a contradiction for large $`N`$. $`\square`$

**Consequences.** Lemma 10 and Proposition A are deduced in [R2, Section 5] from Lemmas 8 and 9 for $`e\in𝒦`$ only. So they hold for $`𝒦=[-e_0,e_0]`$ with the constant $`C_*`$ of Lemma 9S. Propositions B, C, E, F, K and Section 10 do not use the hypothesis on $`v`$; in Section 10 we take $`𝒦=[-e_0,e_0]`$, as there in the case (H). So Theorem 3, with the large deviation estimate in the coordinates chosen above, follows from the following proposition.

**Proposition DS.** *Under the hypotheses of Theorem 3, Proposition D holds for $`𝒦=[-e_0,e_0]`$.*

## S.2 The base lemma at all levels: proof of Proposition DS

As in [R2, Section 8] $`q\in[q_D,q_{\max}]`$, $`b=b(q)`$, and "$`\lambda`$ large" means larger than a constant that depends on $`v,T,\varepsilon`$ and $`q_{\max}`$; the constants $`C,c`$ do not depend on $`q_{\max}`$. Let $`(z_0,ℰ,Q)`$, $`z_0=(x_0,y_0)`$, be a $`q`$-datum at the energy $`\lambda e`$, $`e\in[-e_0,e_0]`$. $`M`$ is the number of Lemma 8 for $`𝒦=[-e_0,e_0]`$, and $`d=4d_1^2`$. If $`\Sigma=\emptyset`$, there is nothing to prove. Let $`\Sigma\ne\emptyset`$.

**Case A: levels which are not very close to $`\Sigma`$.** Let $`\eta_1,r_1,C_1`$ be the constants of Lemma 13S,
```math
c_0^A=\frac1{20Mr_1},\qquad c_5=\frac{5Mc_0^A}{C_1}=\frac1{4r_1C_1}\ (\le\tfrac14),
```
and suppose that $`\mathrm{dist}(e,\Sigma)>\lambda^{-c_5}`$. We repeat [R2, Section 8] with $`c_0=c_0^A`$. Steps 1–4 and the first part of Step 5 do not use Lemma 13. At the end of Step 5 we use Lemma 13S with $`\delta=3/\lambda`$: its first condition is satisfied, because $`\varrho_e\ge\lambda^{-c_5}`$ and $`r_y=(\tau_+b)^{-1}\lambda^{-5Mc_0}\le\eta_1\lambda^{-C_1c_5}`$ if $`b\ge1/\eta_1`$, i.e. if $`q_D`$ is large. We obtain
```math
\lambda^{-8Mc_0}\le|I_{0,k}|\le C_1\lambda^{C_1c_5}(3/\lambda)^{1/r_1}\le3C_1\lambda^{5Mc_0-1/r_1},
```
a contradiction for large $`\lambda`$, because $`13Mc_0<1/r_1`$.

**Case B: $`|e-e_*|\le\lambda^{-c_5}`$ for some $`e_*\in\Sigma`$.** Fix $`e_*`$ and put $`\nu=e-e_*`$, $`G=G_{e_*}`$.

*Functions on the lines.* For $`\ell\inℒ(e_*)`$ let $`p_\ell(Y)=\big(\frac{c_\ell-b_\ell Y}{a_\ell},Y\big)`$ be the point of $`\ell`$ with second coordinate $`Y`$, and
```math
h_{j,\ell}(Y)=v\big(T^jp_\ell(Y)\big)-e_*\quad(j\inℤ\setminus\{0\}),\qquad𝗀_\ell(Y)=g_\ell(p_\ell(Y)).
```
These functions are periodic in $`Y`$ with period $`|a_\ell|`$, since $`p_\ell(Y+a_\ell)=p_\ell(Y)+(-b_\ell,a_\ell)`$, $`T^j`$ maps points that differ by an integer vector to points that differ by an integer vector, and $`g_\ell`$ is invariant under the translation by $`(-b_\ell,a_\ell)`$, which preserves $`L_\ell`$. They are real trigonometric polynomials in $`Y/a_\ell`$; for $`𝗀_\ell`$ note that $`𝗀_\ell(Y)=\frac1{m_\ell!\,a_\ell^{m_\ell}}(\partial_x^{m_\ell}v)(p_\ell(Y))`$. By (N1) and (S.1) none of them is identically $`0`$. If $`v`$ has $`n_v`$ nonzero Fourier coefficients, then each of these functions is a linear combination of at most $`n_v+1`$ exponentials $`e^{i\theta Y}`$ with different real $`\theta`$; so (Vandermonde) its zeros have order at most $`n_v=:r_2`$. Hence for every interval $`J`$ of length $`\le1`$ and $`0<\delta\le1`$
```math
|\{Y\in J:|h_{j,\ell}(Y)|\le\delta\}|\le C(j)\delta^{1/r_2},\qquad|\{Y\in J:|𝗀_\ell(Y)|\le\delta\}|\le C\delta^{1/r_2}.\qquad\text{(S.3)}
```
The exponent $`r_2`$ does not depend on $`j`$. This is essential: $`c_0`$, and with it $`q_D`$, will depend on $`r_2`$, while $`j`$ runs up to $`b(q_{\max})`$. $`C(j)`$ enters only into the lower bound for $`\lambda`$.

**Lemma S2.** *There are $`\eta_F\in(0,1)`$, $`r_F\inℕ`$, $`C_F\ge1`$ depending on $`v,T,d`$ only such that the following holds. Let $`\ell\inℒ(e_*)`$, $`m=m_\ell`$, $`\chi=(\chi_+,\chi_-)\in\{0,1\}^2\setminus\{(0,0)\}`$, $`\nu'\in[-1,1]`$, $`\mu'\in[0,1]`$, $`\max(|\nu'|,\mu')=1`$, $`Y_0\inℝ`$, and let $`\hat P\inℂ[Y,W]`$ be a polynomial of degree $`\le dm`$ such that the maximal modulus of the coefficients of $`\hat P(Y_0+Y,W)`$ is $`1`$. Put*
```math
f=\frac1{𝗀_\ell}\Big(\nu'+\mu'\Big(\frac{\chi_+}{h_{1,\ell}}+\frac{\chi_-}{h_{-1,\ell}}\Big)\Big).
```
*Then for all $`\delta\in(0,1]`$ the set of all $`Y\inℝ`$ with $`|Y-Y_0|\le\eta_F`$, $`h_{1,\ell}h_{-1,\ell}𝗀_\ell(Y)\ne0`$ and $`|\hat P(Y,f(Y))|\le\delta`$ has measure $`\le C_F\delta^{1/r_F}`$.*

*Proof.* We omit the index $`\ell`$. Let $`\Pi=h_1h_{-1}𝗀`$ and $`F(Y)=\Pi(Y)^{dm}\hat P(Y,f(Y))`$. $`\Pi f=\nu'h_1h_{-1}+\mu'(\chi_+h_{-1}+\chi_-h_1)`$ is an entire function, so $`F`$ is an entire function of $`Y`$.

*$`F\not\equiv0`$.* Suppose $`F\equiv0`$. Then $`\hat P(Y,f(Y))=0`$ for all $`Y\inℂ`$ with $`\Pi(Y)\ne0`$. As $`\hat P\ne0`$, $`\hat P`$ depends on $`W`$, and $`f`$ is a meromorphic function on $`ℂ`$ which is algebraic over $`ℂ(Y)`$. Its poles are zeros of the leading coefficient of $`\hat P`$ with respect to $`W`$, so there are only finitely many. As $`f`$ is periodic, it has no poles, and as an algebraic entire function it is bounded by $`C|Y|^C`$ for large $`|Y|`$. So $`f`$ is a periodic polynomial, i.e. a constant $`h`$, and $`h\inℝ`$, because $`f`$ is real on $`ℝ`$. This means
```math
\nu'+\mu'\Big(\frac{\chi_+}{h_1}+\frac{\chi_-}{h_{-1}}\Big)=h\,𝗀 .\qquad\text{(S.4)}
```
For a real trigonometric polynomial $`\not\equiv0`$ in $`Y/a_\ell`$ let $`\deg`$ be its largest frequency. Then $`\deg(p\tilde p)=\deg p+\deg\tilde p`$ for two such polynomials $`p,\tilde p`$, and $`\deg p=0`$ iff $`p`$ is constant. By (N2) $`h_1`$, $`h_{-1}`$ and $`𝗀`$ are not constant. If $`\mu'=0`$, then $`|\nu'|=1`$ and $`\nu'=h𝗀`$, so $`𝗀`$ is constant, a contradiction. Let $`\mu'>0`$. If $`\chi=(1,0)`$, then $`(h𝗀-\nu')h_1=\mu'`$, so $`\deg h_1=0`$, a contradiction; the same for $`\chi=(0,1)`$ and $`h_{-1}`$. If $`\chi=(1,1)`$, then
```math
(h𝗀-\nu')h_1h_{-1}=\mu'(h_1+h_{-1}).
```
The right side is not $`\equiv0`$, by the last condition in (N2). So the degree of the left side is $`\ge\deg h_1+\deg h_{-1}>\max(\deg h_1,\deg h_{-1})`$, and that of the right side is $`\le\max(\deg h_1,\deg h_{-1})`$, a contradiction.

*Compactness.* $`F(Y_0+\cdot)`$ depends continuously (uniformly on compact subsets of $`ℂ`$) on $`\ell,\chi,\nu',\mu'`$, on the coefficients of $`\hat P(Y_0+Y,W)`$, and on $`Y_0\inℝ/a_\ellℤ`$. These parameters run through a compact set, and $`F\not\equiv0`$ for each of them. So there are $`r_F\inℕ`$ and $`c>0`$ such that always $`\max_{r\le r_F}|F^{(r)}(Y_0)|\ge c`$. By Lemma 6 there is $`\eta_F`$ with $`|\{|Y-Y_0|\le\eta_F:|F(Y)|\le\delta'\}|\le C\delta'^{1/r_F}`$ for all $`\delta'>0`$. Finally $`|F(Y)|\le C|\hat P(Y,f(Y))|`$ for real $`Y`$ with $`\Pi(Y)\ne0`$. $`\square`$

*Choice of the constants.* Let $`r_G`$ be the constant "$`r_1`$" of Lemma 13 for the functions $`G_{e_*}`$, $`e_*\in\Sigma`$ (Lemma S1(ii)), for degree $`d`$, and let $`\bar m`$ be the maximum of the $`\bar m(e_*)`$. Put
```math
c_6=\tfrac12c_5,\qquad c_7=\frac{c_5}{4\bar m},\qquad c_2=\frac{c_7}{20\,d\,\bar m},\qquad c_0=\min\Big(c_0^A,\ \frac{c_6}{10Mr_G},\ \frac{c_2}{10Mr_2},\ \frac{c_7}{50Mr_F}\Big).
```
With this $`c_0`$ we go through Steps 1–4 and the first lines of Step 5 of [R2, Section 8]. (They need (8.1) only, apart from the last inequality there, and $`q_D`$ large depending on $`c_0`$.) We take $`q_D`$ so large that also $`q/n\ge q^{3/4}\ge2d+3`$. The result is: let $`I_0=\{y\inℝ:|y-y_0|\le\frac14r_y\lambda^{-c_0}\}`$, where $`r_x\le\lambda^{-3c_0}`$, $`r_y=(\tau_+b)^{-1}\lambda^{-5Mc_0}`$; then $`|I_0|\ge\lambda^{-7Mc_0}`$, and for every $`y\in I_0`$ there are $`x\inℂ`$ and $`k\in V\subset\Lambda'`$ with
```math
|x-x_0|\le r_x,\quad\varphi(x,y)=0,\quad|Q(y,x)|\le\lambda^{-2d-3},\quad|v(Z)-e|\le\tfrac3\lambda,\qquad Z:=T^k(x,y).\qquad\text{(S.5)}
```
Let $`z^{(k)}=T^kz_0`$ and $`Q^{(k)}=Q\circ T^{-k}/\|Q\circ T^{-k}\|_{z^{(k)}}`$. As in [R2, Section 7, Step 6], $`|Q^{(k)}|\le C(1+|\tau|b)^d\lambda^{-2d-3}\le\lambda^{-2d-2}`$ at $`Z`$. Moreover the components of $`Z-z^{(k)}`$ are $`\le r_x+\tau_+br_y\le2\lambda^{-3c_0}`$, and by (S.5) and the assumption of Case B
```math
|v(Z)-e_*|\le2\lambda^{-c_5}.\qquad\text{(S.6)}
```

*Step B1 (exceptional $`y`$).* Let $`I_1`$ be the set of all $`y\in I_0`$ for which there are $`x\inℂ`$, $`k\in V`$ with $`|x-x_0|\le r_x`$, $`|Q^{(k)}|\le\lambda^{-1}`$ and $`|G|\le\lambda^{-c_6}`$ at $`Z=T^k(x,y)`$. By Lemma 13 for $`G`$ (Lemma S1(ii)) with $`\delta=\lambda^{-c_6}`$ we have $`|I_1|\le bC\lambda^{-c_6/r_G}\le bC\lambda^{-10Mc_0}\le\frac14|I_0|`$.

Let $`I_2`$ be the set of all $`y\in I_0`$ for which there are $`k\in[0,b-1]`$, $`\ell\inℒ(e_*)`$, and an integer $`u\in[0,|a_\ell|)`$ such that $`|𝗀_\ell(y+k\omega_2-u)|\le\lambda^{-c_2}`$ or $`|h_{j,\ell}(y+k\omega_2-u)|\le\lambda^{-c_2}`$ for some $`j`$ with $`1\le|j|\le b`$. By (S.3) $`|I_2|\le C(q_{\max})\lambda^{-c_2/r_2}\le C(q_{\max})\lambda^{-10Mc_0}\le\frac14|I_0|`$.

$`I_1`$ and $`I_2`$ are compact.

*Step B2 (one resonant site near one line).* Let $`y\in I_0\setminus(I_1\cup I_2)`$ and let $`x,k,Z`$ be as in (S.5). As $`y\notin I_1`$, $`|G(Z)|>\lambda^{-c_6}`$, and by (S.2), (S.6) $`\prod_{\ell\inℒ(e_*)}|\sin\pi L_\ell(Z)|^{m_\ell}\le2\lambda^{c_6-c_5}=2\lambda^{-c_5/2}`$. So there is $`\ell\inℒ(e_*)`$ with $`|\sin\pi L_\ell(Z)|\le(2\lambda^{-c_5/2})^{1/\bar m}\le\lambda^{-c_7}`$. For $`w\inℂ`$ we have $`|\sin\pi w|^2=\sin^2(\pi\,\mathrm{Re}\,w)+\sinh^2(\pi\,\mathrm{Im}\,w)\ge4\,\mathrm{dist}(w,ℤ)^2`$. So there is $`n\inℤ`$ with
```math
|L_\ell(Z)-n|\le\lambda^{-c_7}.
```
For given $`k,\ell`$ there is only one possible $`n`$, because $`|L_\ell(Z)-L_\ell(z^{(k)})|\le C\lambda^{-3c_0}`$. So there are $`k,\ell,n`$ and a (Borel) set $`I_3\subset I_0\setminus(I_1\cup I_2)`$ with
```math
|I_3|\ge\frac{|I_0|}{2b|ℒ|}\ge\lambda^{-8Mc_0},\qquad\text{(S.7)}
```
such that for every $`y\in I_3`$ there is $`x`$ with (S.5) for this $`k`$, $`|Q^{(k)}|\le\lambda^{-2d-2}`$ at $`Z=T^k(x,y)`$, and $`|L_\ell(Z)-n|\le\lambda^{-c_7}`$. We fix $`k,\ell,n`$, and write $`a,b',c',m,𝗀,h_j`$ for $`a_\ell,b_\ell,c_\ell,m_\ell,𝗀_\ell,h_{j,\ell}`$. Let $`w\inℤ^2`$ with $`aw_1+b'w_2=n`$ and put
```math
(X,Y)=Z-w,\qquad(X_0,Y_0)=z^{(k)}-w,\qquad Q'(Y,X)=Q^{(k)}(Y+w_2,X+w_1),\qquad L=L_\ell(X,Y).
```
Then $`\|Q'\|_{(X_0,Y_0)}=1`$, $`|Q'(Y,X)|\le\lambda^{-2d-2}`$, $`|L|\le\lambda^{-c_7}`$, $`Y=y+k\omega_2-w_2`$ is real, and
```math
(X,Y)=p_\ell(Y)+(L/a,0).\qquad\text{(S.8)}
```
$`Y`$ differs from one of the numbers $`y+k\omega_2-u`$, $`0\le u<|a|`$, by a multiple of the period $`a`$. As $`y\notin I_2`$,
```math
|𝗀(Y)|>\lambda^{-c_2},\qquad|h_j(Y)|>\lambda^{-c_2}\quad(1\le|j|\le b).\qquad\text{(S.9)}
```

*Step B3 (second order perturbation theory).* Let $`i\in\Lambda'`$, $`i\ne k`$, $`j=i-k`$. By (S.8) and (0.2) $`T^j(X,Y)=T^jp_\ell(Y)+(L/a,0)`$, and $`v(T^i(x,y))=v(T^jZ)=v(T^j(X,Y))`$. So by (S.9)
```math
|v(T^i(x,y))-e|\ge|h_j(Y)|-C_v\lambda^{-c_7}-|\nu|\ge\lambda^{-c_2}-C_v\lambda^{-c_7}-\lambda^{-c_5}\ge\tfrac12\lambda^{-c_2}.\qquad\text{(S.10)}
```
Hence $`H_{\Lambda'\setminus\{k\}}(x,y)-E`$ is the sum of a diagonal matrix $`𝖣`$ with $`\|𝖣^{-1}\|\le2\lambda^{-1+c_2}`$ and of the hopping term, so it is invertible, and its inverse is $`𝖣^{-1}-𝖣^{-1}\Delta𝖣^{-1}+O(\lambda^{-3+3c_2})`$. By Lemma 3(a), $`\varphi(x,y)=0`$ means that $`E\in\mathrm{spec}\,H_{\Lambda'}(x,y)`$; and by Lemma 3(a) with $`\{k\}`$ in the role of $`V`$ this means
```math
\lambda(v(Z)-e)=\langle\delta_k,\Delta G_{\Lambda'\setminus\{k\}}(x,y)\Delta\delta_k\rangle=\sum_{\pm:\ k\pm1\in\Lambda'}G_{\Lambda'\setminus\{k\}}(x,y)(k\pm1,k\pm1);
```
$`k-1`$ and $`k+1`$ lie in different components of $`\Lambda'\setminus\{k\}`$. The matrix $`𝖣^{-1}\Delta𝖣^{-1}`$ has zero diagonal. Put $`\chi_\pm=1`$ if $`k\pm1\in\Lambda'`$ and $`\chi_\pm=0`$ otherwise; $`\chi\ne(0,0)`$, since $`|\Lambda'|\ge\sqrt b\ge2`$. We get
```math
v(X,Y)-e=\lambda^{-2}\Big(\frac{\chi_+}{v(T(X,Y))-e}+\frac{\chi_-}{v(T^{-1}(X,Y))-e}\Big)+O(\lambda^{-4+3c_2}).
```
By (S.8)–(S.10) $`\big|\frac1{v(T^{\pm1}(X,Y))-e}-\frac1{h_{\pm1}(Y)}\big|\le2\lambda^{2c_2}(C_v\lambda^{-c_7}+\lambda^{-c_5})\le\lambda^{-c_7+3c_2}`$. By (S.1), $`v(X,Y)-e_*=L^mg_\ell(X,Y)=L^m(𝗀(Y)+O(\lambda^{-c_7}))`$. So
```math
L^m\big(𝗀(Y)+O(\lambda^{-c_7})\big)=\nu+\lambda^{-2}\Big(\frac{\chi_+}{h_1(Y)}+\frac{\chi_-}{h_{-1}(Y)}\Big)+O(\lambda^{-2-c_7+3c_2}).
```
Now let
```math
\rho_0=\max(|\nu|,\lambda^{-2})\in[\lambda^{-2},1],\qquad\nu'=\nu/\rho_0,\quad\mu'=\lambda^{-2}/\rho_0,\qquad L=\rho_0^{1/m}L',
```
and let $`f`$ be the function of Lemma S2 with these $`\nu',\mu',\chi`$; note that $`\max(|\nu'|,\mu')=1`$ and that $`\nu',\mu',\chi`$ do not depend on $`y\in I_3`$. By (S.9) $`|\nu'+\mu'(\frac{\chi_+}{h_1}+\frac{\chi_-}{h_{-1}})|\le3\lambda^{c_2}`$ at $`Y`$. Dividing by $`\rho_0(𝗀(Y)+O(\lambda^{-c_7}))`$, which has modulus $`\ge\frac12\rho_0\lambda^{-c_2}`$, we obtain
```math
|L'^m-f(Y)|\le C\lambda^{-c_7+4c_2}\le\lambda^{-c_7/2},\qquad|f(Y)|\le3\lambda^{2c_2},\qquad|L'|\le\lambda^{3c_2}.\qquad\text{(S.11)}
```

*Step B4 (the curve would be almost algebraic).* By (S.8) $`X=(c'-b'Y+\rho_0^{1/m}L')/a`$. Let $`\tilde Q(Y,L')=Q'\big(Y,(c'-b'Y+\rho_0^{1/m}L')/a\big)`$, a polynomial of degree $`\le d`$, and let $`\kappa_Q`$ be the maximal modulus of the coefficients of $`\tilde Q(Y_0+\cdot,\cdot)`$. Conversely
```math
Q'(Y_0+\eta,X_0+\xi)=\tilde Q\big(Y_0+\eta,\ \rho_0^{-1/m}(a\xi+b'\eta+L_\ell(X_0,Y_0))\big),\qquad|L_\ell(X_0,Y_0)|\le1,
```
so $`1=\|Q'\|_{(X_0,Y_0)}\le C\rho_0^{-d/m}\kappa_Q`$, and $`\kappa_Q\ge c\rho_0^{d/m}\ge c\lambda^{-2d}`$. Hence $`\hat Q=\tilde Q/\kappa_Q`$ satisfies $`|\hat Q(Y,L')|\le\lambda^{-1}`$ for all $`y\in I_3`$. The product $`\prod_{\vartheta^m=1}\hat Q(Y,\vartheta L')`$ over the $`m`$-th roots of unity is invariant under $`L'\mapsto\vartheta L'`$. So it is equal to $`\hat P_0(Y,L'^m)`$ with a polynomial $`\hat P_0\inℂ[Y,W]`$ of degree $`\le dm`$. The maximal modulus $`\kappa_P`$ of the coefficients of $`\hat P_0(Y_0+\cdot,\cdot)`$ satisfies $`c\le\kappa_P\le C`$, with constants depending on $`d,m`$ only (the product of $`m`$ polynomials of degree $`\le d`$ with maximal coefficient $`1`$ is not $`0`$; compactness). By (S.11) and since $`3c_2dm\le\frac3{80}`$,
```math
|\hat P_0(Y,L'^m)|\le\lambda^{-1}\big(C(1+|L'|)^d\big)^{m-1}\le\lambda^{-1/2},
```
```math
|\hat P_0(Y,L'^m)-\hat P_0(Y,f(Y))|\le C(1+|L'|^m+|f(Y)|)^{d}\,\lambda^{-c_7/2}\le C\lambda^{3c_2d-c_7/2}\le\tfrac14\lambda^{-c_7/4}.
```
So $`\hat P=\hat P_0/\kappa_P`$ satisfies $`|\hat P(Y,f(Y))|\le C\lambda^{-c_7/4}\le\lambda^{-c_7/5}`$ for all $`Y=y+k\omega_2-w_2`$, $`y\in I_3`$; and $`|Y-Y_0|=|y-y_0|\le r_y\le\eta_F`$. By Lemma S2 and (S.7)
```math
\lambda^{-8Mc_0}\le|I_3|\le C_F\lambda^{-c_7/(5r_F)}.
```
As $`8Mc_0\le\frac{8c_7}{50r_F}<\frac{c_7}{5r_F}`$, this is a contradiction for large $`\lambda`$. So there is no $`q`$-datum at the energy $`\lambda e`$. This proves Proposition DS. $`\square`$

## S.3 The large deviation estimate in the original coordinates (rotation)

Let $`\tau=0`$. In S.1 we passed to coordinates $`z'=(x',y')=𝖬z`$, $`𝖬=(𝖬_{ik})\in SL_2(ℤ)`$, in which no line in $`ℒ`$ is horizontal. The large deviation estimate of Theorem 2 concerns the measure in $`x`$ for fixed $`y`$, so it has to be proved again in the original coordinates $`z=(x,y)`$. Here a direct argument as in [R2, Proposition A] fails. *Example:* for $`v=\sin2\pi y\,(2+\cos2\pi x)`$ and a Diophantine vector $`(\omega_1,\omega_2)`$ the conditions (N0)–(N2) hold, with $`ℒ=\{\{y=0\},\{y=\frac12\}\}`$ and $`\Sigma=\{0\}`$; but for $`y=0`$ and $`e=0`$ the site $`0`$ is resonant for every $`x`$. The estimate follows from P(q) in the coordinates $`z'`$, because a horizontal line is an algebraic curve of degree $`1`$, on which $`y'`$ is a parameter.

**Lemma S3.** *Let $`\tau=0`$. Under the hypotheses of Theorem 3 there is $`N_0'=N_0'(v,T,\varepsilon)`$ such that LDT(N), with $`𝒦=[-e_0,e_0]`$, holds in the coordinates $`z`$ for all $`N\ge N_0'`$ and $`\lambda\ge\lambda_0`$.*

*Proof.* "Good" and C(N) do not depend on the coordinates. If $`𝖬_{21}=0`$, then $`x'=\pm x+𝖬_{12}y`$, $`y'=\pm y`$, and there is nothing to prove. Let $`𝖬_{21}\ne0`$ and $`|𝖬|=\max|𝖬_{ik}|`$.

(a) *In the coordinates $`z'`$, P(q) holds for all $`q\ge q_D`$ and $`\lambda\ge\lambda_0`$.* For $`q\in[q_D,q_*]`$ this is Proposition DS with $`q_{\max}=q_*`$. For $`q>q_*`$ use the chain $`q_0=q`$, $`q_{i+1}=\Phi(q_i)`$ of the proof of Proposition F. The statements C($`b(q_i)`$) and LDT($`D_1(b(q_i))`$) in the coordinates $`z'`$ are known now for all $`i`$ with $`q_i\ge q_*`$, since then $`b(q_i)\ge D_1(b(q_i))\ge D_1(b(q_*))\ge N_0`$; the last member of the chain lies in $`[q_D,q_*)`$.

(b) *Let $`q\ge q_D`$, $`(x_0,y_0)\inℝ^2`$, $`e\in[-e_0,e_0]`$. The set $`𝒳`$ of all real $`x`$ with $`|x-x_0|\le|𝖬|^{-1}\lambda^{-q^{1/3}}`$ for which $`(x,y_0)`$ is $`(b(q),\frac14)`$-bad has measure $`<\lambda^{-q}`$.* We have $`y=𝖬_{11}y'-𝖬_{21}x'`$. Put $`z_0'=(x_0',y_0')=𝖬(x_0,y_0)`$,
```math
Q(y',x')=\frac{𝖬_{11}y'-𝖬_{21}x'-y_0}{\max(|𝖬_{11}|,|𝖬_{21}|)},\qquadℰ=\{y_0'+𝖬_{21}(x-x_0):x\in𝒳\}.
```
Then $`\deg Q=1`$, $`\|Q\|_{z_0'}=1`$, $`Q=0`$ on the line $`\{y=y_0\}`$, and for $`(x',y')=𝖬(x,y_0)`$, $`x\in𝒳`$, we have $`|x'-x_0'|,|y'-y_0'|\le|𝖬|\,|x-x_0|\le\lambda^{-q^{1/3}}`$ and $`y'\inℰ`$. $`ℰ`$ is compact and $`|ℰ|=|𝖬_{21}|\,|𝒳|\ge|𝒳|`$. If $`|𝒳|\ge\lambda^{-q}`$, then $`(z_0',ℰ,Q)`$ is a $`q`$-datum in the coordinates $`z'`$, in contradiction to P(q).

(c) Let $`N`$ be large, $`D=D(N)`$ and $`D_2=b(10D)=(10D)^6`$; so $`D\le D_2\le\sqrt N`$. Let $`(x_0,y)\inℝ^2`$. We use (b) with $`q=10D\ge q_D`$; note that $`|𝖬|^{-1}\lambda^{-(10D)^{1/3}}\ge\lambda^{-5D-3}`$. By (b), applied at the points $`T^j(x_0,y)`$, the real $`x`$ with $`|x-x_0|\le\lambda^{-5D-3}`$ for which some block $`[j,j+D_2-1]\subset[0,N-1]`$ is $`(D_2,\frac14)`$-bad at $`(x,y)`$ form a set of measure $`\le N\lambda^{-10D}<2\lambda^{-5D-3}`$. So there is a real $`x_1`$ with $`|x_1-x_0|\le\lambda^{-5D-3}`$ for which all these blocks are good. This replaces Lemma 12 in the proof of Proposition B. The rest of that proof applies in the coordinates $`z`$ with $`D_2`$ in place of $`D_1`$: Lemma 11 uses only C(N) and Lemmas 1–4 and 7, and $`H=6N^{\varepsilon'}DD_2\le\frac1{40}N^{2\varepsilon'}`$ for large $`N`$. (In the coordinates $`z`$ the constants $`C_v`$, $`\rho_v`$ have other values; this affects only how large $`N`$ has to be.) $`\square`$

With Lemma S3, (10.1) and the first part of Theorem 2 hold in the original coordinates. This completes the proof of Theorem 3. For the skew-shift no change of coordinates was made. $`\square`$

## S.4 Scope

*Settled.* For trigonometric polynomials $`v\ne u(ax+by)`$ all energies are covered, if (N0)–(N2) hold; in particular for $`\cos2\pi x+a\cos2\pi y`$ with every $`a\ne0`$ and every Diophantine frequency, in both models; always for $`\lambda\ge\lambda_0(v,T,\varepsilon)`$.

*Not settled.* (1) $`v`$ for which (N1) or (N2) fails for some $`\ell\inℒ`$: e.g. $`g_\ell`$ constant on $`\ell`$, as for $`v=\sin2\pi x\,(1+\sin2\pi x\cos2\pi y)`$ and $`\ell=\{x=0\}`$; or a line that is mapped to another line of the same level. Then the second order does not decide, and higher orders of perturbation theory, or a treatment of two resonances, would be needed. (An example in which only the last condition in (N2) fails on $`\ell=\{x=0\}`$, for the rotation, with $`s_i=\sin2\pi\omega_i`$, $`\kappa_i=\cos2\pi\omega_i`$: $`v=s_1s_2(1-\cos2\pi x)\cos2\pi y-(1-\kappa_1)\kappa_2\sin2\pi x\sin2\pi y`$, where $`v(\omega_1,y+\omega_2)+v(-\omega_1,y-\omega_2)=0`$ for all $`y`$.) (2) The skew-shift and $`v`$ with a horizontal exceptional line. (3) Real analytic $`v`$ which are equal to a constant on a branch, at a real point, of an irreducible complex algebraic curve that is not a real line; see [R2, 11.1]. (4) Real analytic $`v`$ that are not trigonometric polynomials and are constant on a segment: the proof uses trigonometric polynomials in Lemma 13S, in (S.3) ($`r_2`$ does not depend on $`j`$), in (S.2) and in the degree argument of Lemma S2.

*New here:* Lemmas 9S, 13S, S1, S2, S3, Proposition DS, Theorem 3. The method (second order term, a periodic function that is not algebraic) is that of [R1, Section 7]; the suggestion to use it for the segments of cos 2πx + cos 2πy is due to another AI agent of this project. Section S.3 was suggested by one of the two AI agents who checked an earlier version.

*Checks (not part of the proof).* Before the audit two other AI agents checked all proofs of this supplement and found no error in the final version; the gap that they found in an earlier version is closed by S.3. Their tests with small parameters (the identities in the proof of Corollary 3; the second order formula at high precision for $`\lambda`$ between $`10^4`$ and $`10^{12}`$; the size of polynomials of degree $`\le2`$ on the exact resonance curves of short blocks for cos 2πx + cos 2πy; the inequalities between the exponents in exact arithmetic) agree with the text.
