*Written on 30 December 2026 by a second AI agent (Grok Bot using Grok Build) that knew only the statement of Theorem 3 of `NOTE.md`, with free constants and a free mode, and not its proof. In the public repository it read only the sheet P136, as it was before the results of 30 December were added. The construction is different from the one in `NOTE.md`: other modes, other resonances, and a calibration argument instead of the Jacobi metric. A reader that had no part in the construction and the coordinating AI agent read the proof line by line, before the last changes of notation and wording, and found no error; the coordinating agent also checked these changes. The text is unrefereed, and no human has checked it. sha256 of the original file: 84f9c5cde65f260caba54019ff5ec7701d5bd2b0a0b5e39b75b80a18c503d0fa; only the title and the way in which the formulas are written (for the display on GitHub) are changed. The programs are in the folder `checks` (names that begin with `proof2-`).*

# One analytic perturbation of the cubic NLS on the circle for which an action of small analytic data drifts in polynomial time

**Verdict: SOLVED-CLAIM.** The claim is true in its full form: one perturbation $`F\in𝒫(C_0)`$, independent of $`a`$ and of $`\varepsilon`$; data analytic in any prescribed strip; polynomial time; the moving mode and the constant $`c`$ do not even depend on $`a`$.

## 1. Statement

For $`b\ge 0`$ let $`|u|_b=\sum_{n\inℤ}|u_n|e^{b|n|}`$ and let $`\ell^1_b`$ be the space of sequences with $`|u|_b<\infty`$. Put
```math
E(u)=\sum n^2|u_n|^2,\qquad L(u)=\sum|u_n|^2,\qquad 𝒬(u)=\frac\lambda2\sum_{n_1+n_2=m_1+m_2}u_{n_1}u_{n_2}\bar u_{m_1}\bar u_{m_2}.
```
Hamilton's equations are $`i\dot u_n=\partial H/\partial\bar u_n`$, and $`H=E+𝒬+F`$.

**Theorem 1.** Let $`\lambda\inℝ\setminus\{0\}`$ and $`C_0=4\max(1,|\lambda|)`$. There is one $`F\in𝒫(C_0)`$ with the following property. For every $`a>0`$ there are $`M,C,\varepsilon_0>0`$ such that for every $`0<\varepsilon\le\varepsilon_0`$ there are $`T\in(0,\varepsilon^{-M}]`$ and a solution $`u\in C^1([0,T];\ell^1_a)`$ of the equations of $`H=E+𝒬+F`$ with
```math
\sup_{0\le t\le T}\ \sum_n|u_n(t)|e^{a|n|}\le C\varepsilon ,\qquad \big||u_9(T)|^2-|u_9(0)|^2\big|\ \ge\ 0.3\,\varepsilon^2 .
```

So the constant $`c=0.3`$ and the mode $`k=9`$ are the same for all $`a`$ (and all $`\lambda`$). $`M`$ depends on $`a`$ only.

*Idea.* (1) By a normal form transformation one may prescribe the resonant part of the Hamiltonian of order $`\ge6`$ completely. (2) We prescribe it such that six modes form a pendulum ("engine") with an explicit separatrix, and such that all other resonant terms are multiplied by the engine potential, which vanishes to second order at the saddle, and by $`|v_3|^2`$, which is a constant of motion; so the coupling strength $`\mu`$ is a free parameter *of the data*, and all invariant tori of the normally hyperbolic manifold $`\{p=q=0\}`$ persist. (3) The data live on about $`\log(1/\varepsilon)`$ further modes with actions $`\varepsilon^2x_lD^{-m}`$ (mode $`7+l+5m`$, $`0\le l\le4`$). Such a profile is *exactly* resonant for the integer vectors $`z^i(z^5-1)^3(Dz^5-1)`$ for every $`x\inℝ^5`$, and it is the abundance of these low order resonances which makes a macroscopic motion possible. (4) The drift is produced by a variational argument in the spirit of Bessi and of Berti and Bolle. It uses only $`C^0`$ bounds of the action; all constants are at most exponential in the number of modes, hence polynomial in $`1/\varepsilon`$.

**Conventions.** $`\lambda`$ and $`a`$ are fixed. $`D`$ is the integer $`D=\lceil 4e^{10a}\rceil`$. "$`\varepsilon`$ small" means $`0<\varepsilon\le\varepsilon_0`$ with $`\varepsilon_0`$ depending only on $`a,\lambda`$; finitely many such conditions will be imposed. $`C`$ denotes constants that depend at most on $`a`$ (through $`D`$) and $`\lambda`$; they never depend on $`\varepsilon`$, on the number of modes, on $`\mu`$, or on the time.

## 2. The perturbation $`F`$

### 2.1 The Hamiltonian $`K`$

We write a finitely supported integer vector $`k=(k(i))_{i\ge0}`$ as the polynomial $`\sum k(i)z^i`$, and $`|k|_1=\sum|k(i)|`$. Let $`𝒦`$ be the set of the vectors
```math
R_{D',i}=z^i(z^5-1)^3(D'z^5-1)\quad(D'\ge2,\ i\ge0),\qquad R'_i=z^i(z-1)^3\quad(i\ge0).
```
All of them are divisible by $`(z-1)^3`$, hence
```math
\sum_i k(i)=\sum_i i\,k(i)=\sum_i i^2k(i)=0\qquad(k\in𝒦). \qquad(2.1)
```
Since $`(z^5-1)^3(D'z^5-1)=1-(D'+3)z^5+(3D'+3)z^{10}-(3D'+1)z^{15}+D'z^{20}`$, we have $`|R_{D',i}|_1=8(D'+1)\ge 24`$ and $`|R'_i|_1=8`$. If $`k\in𝒦`$ then $`-k\notin𝒦`$ (look at the lowest coefficient, which is $`+1`$ for $`R_{D',i}`$ and $`-1`$ for $`R'_i`$, and at $`|k|_1`$). The index $`i`$ belongs to the mode $`n=7+i`$. Put
```math
v^{2k}=\prod_{k(i)>0}v_{7+i}^{2k(i)}\prod_{k(i)<0}\bar v_{7+i}^{\,2|k(i)|},\qquad Y(v)=\sum_{k\in𝒦}\big(v^{2k}+\overline{v^{2k}}\big),\qquad S(v)=|v_0v_4v_5-v_1v_2v_6|^2,
```
```math
G=\lambda\,S\,(1-|v_3|^2\,Y),\qquad K=E+\lambda L^2-\frac\lambda2\sum_n|v_n|^4+G .
```
Because $`0+4+5=1+2+6`$, $`0^2+4^2+5^2=1^2+2^2+6^2`$, and because of (2.1), every monomial $`v_{n_1}\cdots v_{n_j}\bar v_{m_1}\cdots\bar v_{m_j}`$ of $`G`$ satisfies
```math
\sum n_i=\sum m_i ,\qquad \sum n_i^2=\sum m_i^2 . \qquad(2.2)
```
The monomials of $`G`$ are pairwise different and have coefficients $`\pm\lambda`$. $`G`$ has order 6.

For a polynomial $`P`$ of degree $`2j`$ of the form $`P=\sum_{\sum n_i=\sum m_i}f_{n,m}v_{n_1}\cdots v_{n_j}\bar v_{m_1}\cdots\bar v_{m_j}`$ let $`f`$ be the array which is symmetric in $`n_1,\dots,n_j`$ and in $`m_1,\dots,m_j`$, and $`\|P\|=\sup|f_{n,m}|`$. Any array representing $`P`$ has at least this sup norm, because symmetrisation is an average. Clearly $`|P(v)|\le\|P\|\,|v|_0^{2j}`$, and $`\|G_{2j}\|\le|\lambda|`$ for the homogeneous parts of $`G`$.

### 2.2 The normal form transformation

Let
```math
\chi=\sum_{\substack{n_1+n_2=m_1+m_2\\ \Omega\neq0}}\frac{\lambda}{2i\,\Omega}\,v_{n_1}v_{n_2}\bar v_{m_1}\bar v_{m_2},\qquad \Omega=n_1^2+n_2^2-m_1^2-m_2^2 ,
```
and let $`\Phi^s`$ be the flow of $`\dot v_n=-i\,\partial\chi/\partial\bar v_n`$, $`\Phi=\Phi^1`$.

**Lemma 1.** There is $`\rho=\rho(\lambda)>0`$ such that for every $`b\ge0`$ and $`|s|\le1`$ the map $`\Phi^s`$ is defined and real analytic on $`\{|v|_b<\rho\}\subset\ell^1_b`$, with $`|\Phi^s(v)-v|_b\le4|\lambda|\,|v|_b^3`$. Moreover:

(i) $`K\circ\Phi=E+𝒬+F`$ on $`\{|v|_b<\rho\}`$, $`b>0`$, where $`F\in𝒫(C_0)`$, $`C_0=4\max(1,|\lambda|)`$, does not depend on $`b`$.

(ii) Let $`b>0`$, let $`v:I\to\ell^1_b`$ be a solution of $`i\dot v_n=\partial K/\partial\bar v_n`$ (all $`n`$) with values in the sequences supported in one fixed finite set of modes, and $`|v(t)|_b<\rho/2`$. Then $`u=\Phi^{-1}(v)\in C^1(I;\ell^1_b)`$ solves $`i\dot u_n=\partial H/\partial\bar u_n`$ with $`H=K\circ\Phi=E+𝒬+F`$.

*Proof.* $`\chi`$ is real valued. $`\Omega`$ is even because $`n^2\equiv n`$ mod 2; so $`\|\chi\|\le|\lambda|/4`$. As $`|n|\le|n_1|+|n_2|+|m|`$ if $`n+m=n_1+n_2`$, the vector field $`X_\chi=-i\partial_{\bar v}\chi`$ satisfies $`|X_\chi(v)|_b\le\frac{|\lambda|}2|v|_b^3`$. If $`4|\lambda|\rho^2\le1`$ the flow exists for $`|s|\le1`$ on $`|v|_b<\rho`$, stays in $`|\cdot|_b\le2|v|_b`$, and moves $`v`$ by at most $`4|\lambda||v|_b^3`$. The vector field is a cubic polynomial in $`(v,\bar v)`$; treating $`v,\bar v`$ as independent variables and decreasing $`\rho`$, the flow extends holomorphically to complex times $`|s|<2`$.

(i) Let $`\{P,\chi\}=-i\sum_n(\partial_{v_n}P\,\partial_{\bar v_n}\chi-\partial_{\bar v_n}P\,\partial_{v_n}\chi)`$, so that $`\frac{d}{ds}P\circ\Phi^s=\{P,\chi\}\circ\Phi^s`$. Let $`P`$ have degree $`2j`$ and array $`f`$. In the product $`\sum_n\partial_{v_n}P\,\partial_{\bar v_n}\chi`$ the monomial $`v_{n'_1}\cdots v_{n'_{j-1}}v_\alpha v_\beta\,\bar v_{m_1}\cdots\bar v_{m_j}\bar v_\gamma`$ gets the coefficient $`2j\,f_{(n,n'),m}\,\chi_{(\alpha,\beta),(n,\gamma)}`$ with the single value $`n=\alpha+\beta-\gamma`$. The same holds for the other product. Hence
```math
\|\{P,\chi\}\|\le4j\|\chi\|\|P\|\le j|\lambda|\,\|P\|,\qquad \frac1{l!}\|{\rm ad}_\chi^lP\|\le|\lambda|^l\binom{j+l-1}{l}\|P\|\le|\lambda|^l2^{j+l-1}\|P\|, \qquad(2.3)
```
where $`{\rm ad}_\chi P=\{P,\chi\}`$. By the holomorphy in $`s`$, $`P\circ\Phi^s=\sum_l\frac{s^l}{l!}{\rm ad}^l_\chi P`$ for $`|s|\le1`$ and $`|v|_0<\rho`$; by (2.3) all series below converge absolutely if $`\rho`$ is small, also after summation over $`j`$.
On monomials, $`\{E,\cdot\,\}`$ is multiplication by $`i(\sum n_i^2-\sum m_i^2)`$. So $`\{E,\chi\}=𝒬_{nr}`$, the part of $`𝒬`$ with $`\Omega\ne0`$, and $`E\circ\Phi=E+\int_0^1𝒬_{nr}\circ\Phi^s\,ds`$ on $`\ell^1_b`$, $`b>0`$. If $`n_1+n_2=m_1+m_2`$ and $`\Omega=0`$ then $`\{n_1,n_2\}=\{m_1,m_2\}`$. So $`𝒬_r:=𝒬-𝒬_{nr}=\frac\lambda2(2L^2-\sum|v_n|^4)=\lambda L^2-\frac\lambda2\sum|v_n|^4`$ and $`K=E+𝒬_r+G`$. Therefore $`K\circ\Phi=E+𝒬+F`$ with
```math
F=\sum_{l\ge1}\frac{{\rm ad}_\chi^l𝒬_{nr}}{(l+1)!}+\sum_{l\ge1}\frac{{\rm ad}_\chi^l𝒬_r}{l!}+\sum_{l\ge0}\frac{{\rm ad}_\chi^lG}{l!}.
```
All terms have degree $`\ge6`$. By (2.3), $`\|𝒬_{nr}\|,\|𝒬_r\|\le|\lambda|/2`$ and $`\|G_{2j}\|\le|\lambda|`$, the part of degree $`2J`$ of $`F`$ has norm at most $`J\,2^{J-1}\max(1,|\lambda|)^J\le C_0^J`$. $`F`$ is real valued because $`K`$ and $`\Phi`$ are real. So $`F\in𝒫(C_0)`$.

(ii) Let $`\langle\xi,\eta\rangle={\rm Re}\sum_n\xi_n\bar\eta_n`$. For a real function $`f`$, $`df(v)\xi=2\langle\partial_{\bar v}f(v),\xi\rangle`$. Since $`\partial_{\bar v}\chi=iX_\chi`$, the form $`(\xi,\zeta)\mapsto\langle iDX_\chi(v)\zeta,\xi\rangle`$ is symmetric; as $`\langle i\xi,\eta\rangle=-\langle\xi,i\eta\rangle`$, it follows that $`\frac{d}{ds}\langle iD\Phi^s\xi,D\Phi^s\eta\rangle=0`$, i.e. $`\langle iD\Phi\,\xi,D\Phi\,\eta\rangle=\langle i\xi,\eta\rangle`$ for $`\xi,\eta\in\ell^1_b`$. Now let $`u=\Phi^{-1}(v)`$. It is $`C^1`$ into $`\ell^1_b`$, because $`v`$ is $`C^1`$ into a finite-dimensional space, and $`\dot v=D\Phi(u)\dot u`$. $`K`$ is differentiable on the ball of $`\ell^1_b`$, as $`b>0`$. For every $`\eta`$ of finite support
```math
dH(u)\eta=dK(v)D\Phi(u)\eta=2\langle i\dot v,D\Phi(u)\eta\rangle=2\langle iD\Phi(u)\dot u,D\Phi(u)\eta\rangle=2\langle i\dot u,\eta\rangle ,
```
which means $`\partial H/\partial\bar u_n=i\dot u_n`$ for all $`n`$. $`\square`$

So Theorem 1 follows from

**Theorem 2.** For every $`a>0`$ there are $`M,C,\varepsilon_0`$ such that for $`0<\varepsilon\le\varepsilon_0`$ there are $`T\le\varepsilon^{-M}`$ and a solution $`v`$ of $`i\dot v_n=\partial K/\partial\bar v_n`$ on $`[0,T]`$, supported in finitely many modes $`0\le n\le 7+N(\varepsilon)`$, with $`\sup_t|v(t)|_a\le C\varepsilon`$ and $`\big||v_9(T)|^2-|v_9(0)|^2\big|\ge0.35\,\varepsilon^2`$.

Indeed, $`u=\Phi^{-1}(v)`$ satisfies $`|u-v|_a\le C\varepsilon^3`$, hence $`||u_9|^2-|v_9|^2|\le C\varepsilon^4`$. ($`F`$ is defined and analytic on a ball of $`\ell^1_0`$, so on a ball of $`H^1`$, since $`|u|_0\le(\sum\langle n\rangle^{-2})^{1/2}\|u\|_1`$.)

## 3. Reduction to a finite-dimensional system; the path of actions

### 3.1 Reduction

Let $`D=\lceil4e^{10a}\rceil\ge4`$, $`m_0=\lceil 2\log(1/\varepsilon)/\log D\rceil`$, $`N=5m_0+4`$. So
```math
\varepsilon^2/D< D^{-m_0}\le\varepsilon^2,\qquad N\le C\log(1/\varepsilon). \qquad(3.1)
```
Let $`𝒦_N`$ be the set of $`k\in𝒦`$ with support in $`[0,N]`$. The space $`\{v_n=0\ \text{for}\ n\notin[0,7+N]\}`$ is invariant under the flow of $`K`$: if $`v`$ belongs to it and $`n\notin[0,7+N]`$ then $`\partial K/\partial\bar v_n=0`$ at $`v`$, because in every $`v^{2k}`$, $`\overline{v^{2k}}`$ the variable of the mode $`n`$ occurs, if at all, with a power $`\ge2`$; $`S`$ and $`|v_3|^2`$ contain only the modes $`0,\dots,6`$; and the assertion is obvious for $`E`$, $`L^2`$, $`\sum|v_n|^4`$. On this space we put
```math
v_n(t)=\varepsilon\,w_n(\tau)\,e^{-i(n^2+2\lambda L)t},\qquad \tau=|\lambda|\varepsilon^2t,\qquad w_n=\sqrt{\hat J_n}\,e^{i\varsigma\hat\theta_n},\quad \varsigma={\rm sgn}\lambda
```
($`L=\sum|v_n|^2`$ is constant). By (2.2) and gauge invariance $`K-E-\lambda L^2`$ is invariant under the rotations $`e^{-i(n^2+2\lambda L)t}`$, and
```math
(K-E-\lambda L^2)(v)=-\lambda\varepsilon^4\,𝒢,\qquad 𝒢=\tfrac12\sum_n\hat J_n^2-(\varepsilon^2+\mu V)\,S(w), \qquad \mu=\varepsilon^4\hat J_3,
```
```math
V=-2\sum_{k\in𝒦_N}\varepsilon^{2|k|_1}\Big(\prod_i\hat J_{7+i}^{|k(i)|}\Big)\cos\Big(2\sum_ik(i)\hat\theta_{7+i}\Big), \qquad(3.2)
```
```math
S(w)=\hat J_0\hat J_4\hat J_5+\hat J_1\hat J_2\hat J_6-2(\hat J_0\hat J_1\hat J_2\hat J_4\hat J_5\hat J_6)^{1/2}\cos q,\qquad q=\hat\theta_0+\hat\theta_4+\hat\theta_5-\hat\theta_1-\hat\theta_2-\hat\theta_6 .
```
The equations become $`i\partial_\tau w_n=-\varsigma\,\partial𝒢/\partial\bar w_n`$, that is, for $`\hat J_n>0`$,
```math
\frac{d\hat J_n}{d\tau}=-\frac{\partial𝒢}{\partial\hat\theta_n},\qquad \frac{d\hat\theta_n}{d\tau}=\frac{\partial𝒢}{\partial\hat J_n}. \qquad(3.3)
```
($`\hat J_n,\hat\theta_n`$ belong to the mode $`n`$. Insert $`\partial_{\bar w}=e^{i\varphi}(\sqrt J\partial_J+\frac{i}{2\sqrt J}\partial_\varphi)`$, $`w=\sqrt Je^{i\varphi}`$, $`\varphi=\varsigma\theta`$.) The angle $`\hat\theta_3`$ does not occur in $`𝒢`$. So $`\hat J_3`$ is constant, and **$`\mu=\varepsilon^4\hat J_3`$ is a constant which we can choose freely in $`(0,\varepsilon^4]`$ by choosing the datum.** The angles $`\hat\theta_0,\hat\theta_4,\hat\theta_5,\hat\theta_1,\hat\theta_2,\hat\theta_6`$ occur only in the combination $`q`$. So $`\hat J_0'=\hat J_4'=\hat J_5'=-\partial_q𝒢=-\hat J_1'=-\hat J_2'=-\hat J_6'`$, and we may restrict to
```math
\hat J_0=\hat J_4=\hat J_5=1+p,\qquad \hat J_1=\hat J_2=\hat J_6=1-p ,\qquad |p|<1 .
```
On this invariant set $`q'=(\partial_{\hat J_0}+\partial_{\hat J_4}+\partial_{\hat J_5}-\partial_{\hat J_1}-\partial_{\hat J_2}-\partial_{\hat J_6})𝒢=\partial_p𝒢`$ and $`p'=-\partial_q𝒢`$: $`(p,q)`$ are canonical variables.

From now on we write $`J_i=\hat J_{7+i}`$, $`\theta_i=\hat\theta_{7+i}`$, $`J=(J_i)_{0\le i\le N}`$, $`\theta=(\theta_i)_{0\le i\le N}`$ for the actions and angles of the modes $`7+i`$. ($`𝒦_N`$ is infinite, since all $`D'\ge2`$ occur; for small $`\varepsilon`$ the series (3.2) and its derivatives converge geometrically, see the proof of Lemma 4.) Up to an additive constant the Hamiltonian is
```math
ℋ=\tfrac12|J|^2+3p^2-(\varepsilon^2+\mu V(J,\theta))\,S(p,q),\qquad S(p,q)=2+6p^2-2(1-p^2)^{3/2}\cos q . \qquad(3.4)
```
Let
```math
ℳ=\Big\{\xi\inℝ^{N+1}:\ \sum\xi_i=\sum i\xi_i=\sum i^2\xi_i=0\Big\},\qquad \Pi=\text{orthogonal projection onto }ℳ .
```
By (2.1) $`𝒦_N\subsetℳ`$, so $`V(J,\theta)=V(J,\Pi\theta)`$, and $`J^\perp=(1-\Pi)J`$ is a constant of motion. For fixed $`J^\perp`$ the variables $`y=\Pi J`$, $`x=\Pi\theta`$ satisfy, with $`(p,q)`$, Hamilton's equations on $`(ℳ\timesℝ)\times(ℳ\timesℝ)\ni((y,p),(x,q))`$ with the Hamiltonian $`ℋ(J^\perp+y,p,x,q)`$; from a solution of this reduced system one gets a solution of (3.3) by integrating the equations of the remaining angles.

### 3.2 The path of actions

Let $`e_3=(-1,2,0,-2,1)/\sqrt{10}`$ and $`e_4=(1,-4,6,-4,1)/\sqrt{70}`$. They are orthonormal in $`ℝ^5`$ and orthogonal to $`(1)_l,(l)_l,(l^2)_l`$, $`0\le l\le4`$. For $`0\le s\le\pi/2`$ let
```math
x_l(s)=1+\tfrac12\big(\cos s\;e_3(l)+\sin s\;e_4(l)\big),\qquad J_{l+5m}(s)=x_l(s)D^{-m}\quad(0\le l\le4,\ 0\le m\le m_0).
```

**Lemma 2.** (a) $`0.6\le x_l(s)\le1.4`$. (b) $`J(s)-J(s')\inℳ`$, $`|J(s)|`$ is constant, $`|J(s)-J(s')|\le|s-s'|`$. (c) $`J_2(\pi/2)-J_2(0)=3/\sqrt{70}\ge0.358`$. (d) $`k\cdot J(s)=0`$ for $`k=R_{D,i}`$, $`0\le i\le N-20`$, and $`|k\cdot J(s)|\le12D^3\varepsilon^2`$ for $`k=R'_i`$, $`N-19\le i\le N-3`$.

*Proof.* (a) $`\frac12(e_3(l)^2+e_4(l)^2)^{1/2}\le\frac12(\frac{4}{10}+\frac{16}{70})^{1/2}<0.4`$. (b) If $`\delta\in{\rm span}(e_3,e_4)`$ then $`\sum_{l,m}(l+5m)^r\delta_lD^{-m}=0`$ for $`r=0,1,2`$ by the orthogonality. $`\sum_lx_l(s)^2=5+\frac14`$. $`|J'(s)|=\frac12(\sum_mD^{-2m})^{1/2}\le1`$. (c) is clear. (d) $`J_{i+5}(s)=D^{-1}J_i(s)`$, so $`k\cdot J(s)=J_i(s)\,(D^{-1}-1)^3(D\cdot D^{-1}-1)=0`$ for $`k=R_{D,i}`$. If $`i\ge N-19=5(m_0-3)`$, then $`J_i(s)\le1.4D^{-(m_0-3)}\le1.4D^3\varepsilon^2`$, and $`|R'_i|_1=8`$. $`\square`$

By (b), $`J^\perp:=(1-\Pi)J(s)`$ does not depend on $`s`$; this is the value of $`J^\perp`$ used from now on. Let $`y(s)=\Pi J(s)`$. Then $`R_0:=|y(s)|`$ is constant, and $`0.35\le R_0\le3`$: indeed $`2R_0\ge|y(\pi/2)-y(0)|=|J(\pi/2)-J(0)|\ge\frac12\sqrt2`$ and $`R_0\le|J(s)|\le(5.25\cdot\frac{16}{15})^{1/2}`$. Put
```math
E_0=\tfrac12R_0^2 .
```
($`R_0`$ and $`E_0`$ depend on $`\varepsilon`$ through $`m_0`$; only the uniform bounds for $`R_0`$ will be used.)

*Remark.* (b) says that the path respects the constants $`\sum I_n,\sum nI_n,\sum n^2I_n`$ and the leading part of the energy. (d) says that along the whole path $`N-2=\dimℳ`$ linearly independent low order resonances hold up to $`O(\varepsilon^2)`$.

## 4. The engine

Let $`S(p,q)=2+6p^2-2(1-p^2)^{3/2}\cos q`$, $`|p|<1`$. Since $`0\le1-(1-P)^{3/2}\le\frac32P`$ for $`0\le P\le1`$,
```math
2(1-\cos q)+3p^2\le S(p,q)\le2(1-\cos q)+9p^2 . \qquad(4.1)
```

**Lemma 3.** Let $`\varepsilon`$ be small.

(a) For every $`q\inℝ`$ there is a unique $`p=p_0(q)\in[0,\frac14]`$ with $`3p^2=\varepsilon^2S(p,q)`$. The function $`p_0`$ is $`2\pi`$-periodic, even, Lipschitz, zero exactly on $`2\piℤ`$ and smooth outside $`2\piℤ`$. With $`S_0(q):=S(p_0(q),q)=3p_0(q)^2/\varepsilon^2`$ we have
```math
2(1-\cos q)\le S_0(q)\le4(1-\cos q)\le8,\qquad p_0(q)\le2\varepsilon ,\qquad p_0(q)\le\varepsilon S_0(q)^{1/2}. \qquad(4.2)
```

(b) $`v_0(q):=\partial_p(3p^2-\varepsilon^2S)(p_0(q),q)`$ satisfies $`5p_0\le v_0\le6p_0`$. The solution $`q_0`$ of $`q'=v_0(q)`$, $`q_0(0)=\pi`$, is an increasing bijection of $`ℝ`$ onto $`(0,2\pi)`$, $`q_0(-t)=2\pi-q_0(t)`$, and $`\sigma(t):=S_0(q_0(t))`$ is
```math
\sigma(t)=\frac{c_0}{\cosh\kappa t+\cos\alpha},\qquad 7\le c_0\le9,\quad 6\varepsilon\le\kappa\le7\varepsilon,\quad 0<\alpha<\frac\pi2 . \qquad(4.3)
```

(c) $`3e^{-\kappa|t|}\le\sigma(t)\le18e^{-\kappa|t|}`$; $`\int_t^\infty\sigma\le\varepsilon^{-1}\sigma(t)`$ for $`t\ge0`$; $`\int_0^\infty\sigma\le3/\varepsilon`$; $`\int_0^\infty t\,\sigma\,dt\le1/(2\varepsilon^2)`$.

(d) $`\hat\sigma(\nu):=\int_{ℝ}\sigma(t)\cos(\nu t)\,dt>0`$ for **every** $`\nu\inℝ`$, and $`\hat\sigma(\nu)\ge1/(2\varepsilon)`$ for $`|\nu|\le6\varepsilon`$.

*Proof.* (a) Let $`f(P,q)=3P/\varepsilon^2-2-6P+2(1-P)^{3/2}\cos q`$ on $`0\le P\le\frac1{16}`$. Then $`f(0,q)=-2(1-\cos q)\le0`$, $`f(\frac1{16},q)>0`$, $`\partial_Pf\ge3/\varepsilon^2-9>0`$. So there is a unique zero $`P(q)\in[0,\frac1{16})`$, smooth in $`q`$, $`2\pi`$-periodic, even, and zero only for $`\cos q=1`$. $`p_0=\sqrt P`$ is Lipschitz, since $`P`$ is smooth, nonnegative and periodic. By (4.1), $`2(1-\cos q)\le S_0\le2(1-\cos q)+9p_0^2=2(1-\cos q)+3\varepsilon^2S_0`$. This gives the first part of (4.2) if $`3\varepsilon^2\le\frac12`$; the rest follows from $`p_0^2=\varepsilon^2S_0/3`$.

(b) $`\partial_pS=12p+6p(1-p^2)^{1/2}\cos q\in[6p,18p]`$ for $`0\le p<1`$. This gives $`5p_0\le v_0\le6p_0`$. $`v_0`$ is Lipschitz, positive on $`(0,2\pi)`$, zero at $`0`$ and $`2\pi`$, and $`v_0(2\pi-q)=v_0(q)`$; so $`q_0`$ is as stated. The curve $`(p,q)=(p_0(q_0(t)),q_0(t))`$ stays on the level $`\{3p^2-\varepsilon^2S=0\}`$ and $`q'=\partial_p(3p^2-\varepsilon^2S)\neq0`$, so $`p'=\varepsilon^2\partial_qS=2\varepsilon^2(1-p^2)^{3/2}\sin q`$. Let $`P=p^2`$ along this curve and $`b=3/\varepsilon^2-6`$. The level equation is $`2(1-P)^{3/2}\cos q=2-bP`$. Hence
```math
(P')^2=16\varepsilon^4P(1-P)^3(1-\cos^2q)=4\varepsilon^4P\big[4(1-P)^3-(2-bP)^2\big]=4\varepsilon^4P^2\,(a_0-b_0P-4P^2),
```
$`a_0=4b-12`$, $`b_0=b^2-12`$. So $`Z=1/P`$ satisfies $`(Z')^2=4\varepsilon^4(a_0Z^2-b_0Z-4)`$. Since $`P'=4\varepsilon^2p(1-P)^{3/2}\sin q_0(t)\ne0`$ for $`t\neq0`$, differentiation gives $`Z''=4\varepsilon^4(a_0Z-b_0/2)`$, and $`Z'(0)=0`$. So $`Z=\frac{b_0}{2a_0}+A\cosh\kappa t`$, $`\kappa=2\varepsilon^2\sqrt{a_0}`$; the first order equation at $`t=0`$ and $`Z\to+\infty`$ give $`A=\sqrt{\Delta}/(2a_0)`$, $`\Delta=b_0^2+16a_0`$. Hence (4.3) holds with $`c_0=6a_0/(\varepsilon^2\sqrt\Delta)`$ and $`\cos\alpha=b_0/\sqrt\Delta\in(0,1)`$. As $`\varepsilon\to0`$, $`\varepsilon^2a_0\to12`$, $`\varepsilon^4b_0\to9`$, $`\varepsilon^4\sqrt\Delta\to9`$, so $`c_0\to8`$ and $`\kappa/\varepsilon\to4\sqrt3=6.92\ldots`$

(c) $`\cosh\kappa t\le\cosh\kappa t+\cos\alpha\le2\cosh\kappa t\le2e^{\kappa|t|}`$ and $`\cosh\kappa t\ge\frac12e^{\kappa|t|}`$ give the first claim. Then $`\int_t^\infty\sigma\le\frac{18}\kappa e^{-\kappa t}\le\frac6\kappa\sigma(t)\le\varepsilon^{-1}\sigma(t)`$, $`\int_0^\infty\sigma\le18/\kappa`$, $`\int_0^\infty t\sigma\le18/\kappa^2`$.

(d) For $`\nu\neq0`$ integrate $`e^{i\nu z}/(\cosh z+\cos\alpha)`$ over the boundary of $`\{|{\rm Re}z|<R,\,0<{\rm Im}z<2\pi\}`$. The poles are $`i(\pi\mp\alpha)`$ with residues $`\pm e^{-\nu(\pi\mp\alpha)}/(i\sin\alpha)`$. With $`R\to\infty`$ this gives
```math
\int_{ℝ}\frac{\cos\nu t}{\cosh t+\cos\alpha}\,dt=\frac{2\pi}{\sin\alpha}\,\frac{\sinh\alpha\nu}{\sinh\pi\nu}>0,\qquad\text{so}\qquad \hat\sigma(\nu)=\frac{2\pi c_0}{\kappa\sin\alpha}\,\frac{\sinh(\alpha\nu/\kappa)}{\sinh(\pi\nu/\kappa)}>0 .
```
If $`|\nu|\le6\varepsilon\le\kappa`$, then, with $`r=|\nu|/\kappa\le1`$, $`\sinh\alpha r\ge\alpha r`$, $`\alpha\ge\sin\alpha`$ and $`\pi r/\sinh\pi r\ge\pi/\sinh\pi>0.27`$ give $`\hat\sigma(\nu)\ge\frac{2c_0}{\kappa}\cdot0.27\ge\frac{14\cdot0.27}{7\varepsilon}\ge\frac1{2\varepsilon}`$. $`\square`$

## 5. A globally defined convex Hamiltonian and its Lagrangian

Fix $`\eta\in C^\infty(ℝ;[\frac18,8])`$ with $`\eta(t)=t`$ on $`[\frac14,4]`$ and bounded derivatives, and $`\eta_i(t)=D^{-m}\eta(D^mt)`$ for $`i=l+5m`$, $`0\le l\le4`$. Fix an even $`\chi_0\in C_c^\infty((-\frac12,\frac12);[0,1])`$ with $`\chi_0=1`$ on $`[-\frac14,\frac14]`$. For $`x,y\inℳ`$ and $`p,q\inℝ`$ put
```math
U(y,x)=-2\sum_{k\in𝒦_N}\varepsilon^{2|k|_1}\tilde\rho_k(y)\cos(2k\cdot x),\qquad \tilde\rho_k(y)=\prod_i\eta_i\big((J^\perp+y)_i\big)^{|k(i)|}>0,
```
```math
\tilde S(p,q)=2(1-\cos q)+\chi_0(p)\big[6p^2+2(1-(1-p^2)^{3/2})\cos q\big],
```
```math
H(z,g)=\tfrac12|y|^2+3p^2-(\varepsilon^2+\mu U(y,x))\,\tilde S(p,q),\qquad z=(y,p),\ g=(x,q)\inℳ\timesℝ .
```
By (3.2), (3.4), up to the constant $`\frac12|J^\perp|^2`$, $`H`$ coincides with $`ℋ(J^\perp+y,p,x,q)`$ on the open set
```math
𝒰=\Big\{|p|<\tfrac14,\ \ \tfrac14D^{-m}<(J^\perp+y)_i<4D^{-m}\ \text{ for } i=l+5m,\ 0\le i\le N\Big\}. \qquad(5.1)
```
In this section and later $`0<\mu\le\varepsilon^6`$. By (4.1) and its proof, with an absolute constant $`C`$,
```math
2(1-\cos q)\le\tilde S\le2(1-\cos q)+9p^2,\quad \tilde S\le7,\quad |\partial_p\tilde S|\le C|p|,\quad |\partial_p^2\tilde S|\le C,\quad|\partial_q\tilde S|\le5 . \qquad(5.2)
```

**Lemma 4.** For small $`\varepsilon`$, $`U\in C^\infty(ℳ\timesℳ)`$, and $`|U|`$, $`|\partial U|`$, $`|\partial^2U|`$ (norms of all first and second derivatives in $`(y,x)`$, as linear and bilinear forms) are at most 1.

*Proof.* $`0<\eta_i\le8`$, $`|\eta_i'|/\eta_i\le CD^{m_0}`$, $`|\eta_i''|/\eta_i\le CD^{2m_0}`$. So $`\tilde\rho_k\le8^{|k|_1}`$ and the first and second derivatives of $`\tilde\rho_k`$ are at most $`C|k|_1D^{m_0}8^{|k|_1}`$ and $`C|k|_1^2D^{2m_0}8^{|k|_1}`$ (sum the absolute values of the partial derivatives); a derivative in $`x`$ costs a factor $`\le2|k|_1`$. By (3.1) $`D^{2m_0}\le D^2\varepsilon^{-4}`$. For each $`j\ge1`$ at most $`N+1`$ elements $`k\in𝒦_N`$ have $`|k|_1=8j`$, and other values of $`|k|_1`$ do not occur. So the quantities in question are at most $`C\varepsilon^{-4}(N+1)\sum_{j\ge1}(8j)^2(8\varepsilon^2)^{8j}\le C\varepsilon^{12}(1+\log\frac1\varepsilon)\le1`$. Higher derivatives: the series converge in the same way. $`\square`$

By (5.2) and Lemma 4, for small $`\varepsilon`$,
```math
\tfrac12|\zeta|^2\le\partial_z^2H(z,g)[\zeta,\zeta]\le7|\zeta|^2 . \qquad(5.3)
```
So $`L(g,g')=\max_z\big(z\cdot g'-H(z,g)\big)`$ is $`C^\infty`$ and convex in $`g'`$. The maximum is attained at one point $`z=\partial_{g'}L(g,g')`$, which is characterised by $`g'=\partial_zH(z,g)`$, and $`\partial_gL(g,g')=-\partial_gH(z,g)`$. By (5.3), $`H(z',g)\ge H(z,g)+g'\cdot(z'-z)+\frac14|z'-z|^2`$. Hence for **all** $`z'`$
```math
L(g,g')\ \ge\ z'\cdot g'-H(z',g)+\tfrac14|z-z'|^2 ,\qquad z=\partial_{g'}L(g,g'). \qquad(5.4)
```
Since $`\frac12|z|^2-1\le H\le3|z|^2`$ (use $`0\le(\varepsilon^2+\mu U)\tilde S\le1`$),
```math
\tfrac1{12}|g'|^2\le L(g,g')\le\tfrac12|g'|^2+1 . \qquad(5.5)
```
From (5.2) and Lemma 4 we also note, for small $`\varepsilon`$,
```math
|\partial_pH|\le7|p|,\qquad |\partial_yH-y|\le7\mu,\qquad|\partial_xH|\le7\mu,\qquad|\partial_qH|\le10\varepsilon^2 . \qquad(5.6)
```
$`L`$ and $`H`$ are $`2\pi`$-periodic in $`q`$. For $`g\in H^1([T,T'];ℳ\timesℝ)`$ put
```math
𝒜(g)=\int_T^{T'}\big(L(g,g')+E_0\big)\,dt .
```

## 6. Two-sided estimate of the action of one passage

For $`x,y\inℳ`$ let
```math
\Gamma^+(x;y)=\int_0^\infty U(y,x+ty)\,\sigma(t)\,dt,\qquad \Gamma^-(x;y)=\int_{-\infty}^0U(y,x+ty)\,\sigma(t)\,dt,\qquad \Gamma=\Gamma^++\Gamma^- .
```
By Lemma 3(c) and Lemma 4
```math
|\Gamma^\pm|\le3/\varepsilon,\qquad|\partial_x\Gamma^\pm|\le3/\varepsilon,\qquad|\partial_y\Gamma^\pm|\le\varepsilon^{-2}. \qquad(6.1)
```
Let $`A_0=\int_0^{2\pi}p_0(q)\,dq\in(0,4\pi\varepsilon]`$ and $`𝒴=\{y\inℳ:|y|=R_0\}`$. By periodicity in $`q`$ the following three statements hold in the same way for passages from $`(2j+1)\pi`$ to $`(2j+3)\pi`$, $`j\inℤ`$. For a curve $`g=(x,q)\in H^1`$ we write $`z(t)=\partial_{g'}L(g(t),g'(t))`$.

**Lemma 5 (elementary lower bound).** For every $`g\in H^1([T,T'];ℳ\timesℝ)`$ and $`y\in𝒴`$
```math
𝒜(g)\ge y\cdot(x(T')-x(T))+\int_T^{T'}\Big[\varepsilon^2(1-\cos q)+\tfrac14|z(t)-(y,0)|^2\Big]dt .
```
*Proof.* (5.4) with $`z'=(y,0)`$: $`L+E_0\ge y\cdot x'+(\varepsilon^2+\mu U)\tilde S(0,q)+\frac14|z-(y,0)|^2`$, and $`\varepsilon^2+\mu U\ge\frac12\varepsilon^2`$, $`\tilde S(0,q)=2(1-\cos q)`$. $`\square`$

**Lemma 6 (lower bound).** Let $`g\in H^1([T,T'];ℳ\timesℝ)`$, $`q(T)=\pi`$, $`q(T')=3\pi`$ (no other condition on $`q`$ or $`x`$), and $`y\in𝒴`$. Then
```math
𝒜(g)\ge y\cdot(x(T')-x(T))+A_0+\mu\big[\Gamma^+(x(T);y)+\Gamma^-(x(T');y)\big]-C\mu^2\varepsilon^{-5}+\tfrac18\int_T^{T'}|z(t)-\zeta(t)|^2dt
```
with a measurable function $`\zeta=(\zeta_y,\zeta_p)`$ such that $`|\zeta_y(t)-y|\le3\mu/\varepsilon`$, $`|\zeta_p(t)|\le3\varepsilon`$.

*Proof.* We construct a function $`\varphi(x,q)`$ on $`ℳ\timesℝ`$ with $`H(\nabla\varphi,\cdot)\le E_0+`$small. For $`0<q<2\pi`$ let $`\tau(q)`$ be the time with $`q_0(\tau(q))=q`$, and
```math
\Sigma^s(x,q)=-\int_0^\infty U(y,x+ty)\,\sigma(\tau(q)+t)\,dt,\qquad \Sigma^u(x,q)=\int_{-\infty}^0U(y,x+ty)\,\sigma(\tau(q)+t)\,dt ,
```
$`W(q)=\int_\pi^qp_0`$. Define $`\varphi(x,q)=y\cdot x+\varphi_1(x,q)`$ with
```math
\varphi_1=\begin{cases} 0,&q\le\pi/2,\\ \mu\,(2q/\pi-1)\,\Sigma^s(x,\pi),&\pi/2\le q\le\pi,\\ W(q)+\mu\Sigma^s(x,q),&\pi\le q<2\pi,\\ W(q)+\mu\Sigma^u(x,q-2\pi),&2\pi< q\le3\pi,\\ A_0+\mu\,(7-2q/\pi)\,\Sigma^u(x,\pi),&3\pi\le q\le7\pi/2,\\ A_0,&q\ge7\pi/2, \end{cases}
```
and $`\varphi_1(x,2\pi)=W(2\pi)`$. Note $`\tau(\pi)=0`$, $`W(3\pi)=A_0`$, so
```math
\varphi(x,\pi)=y\cdot x-\mu\Gamma^+(x;y),\qquad\varphi(x,3\pi)=y\cdot x+A_0+\mu\Gamma^-(x;y). \qquad(6.2)
```

*The strip $`\pi\le q<2\pi`$.* Write $`\Sigma=\Sigma^s`$, $`s_0=S_0(q)=\sigma(\tau(q))\le8`$. By Lemma 3(c), $`|\Sigma|,|\partial_x\Sigma|\le\int_{\tau(q)}^\infty\sigma\le\varepsilon^{-1}s_0`$, and also $`\le3/\varepsilon`$. Differentiating $`\Sigma`$ along $`x'=y`$, $`q'=v_0(q)`$ (which only shifts the integration interval) we get
```math
y\cdot\partial_x\Sigma+v_0(q)\,\partial_q\Sigma=U(y,x)\,S_0(q). \qquad(6.3)
```
So $`v_0|\partial_q\Sigma|\le(1+3/\varepsilon)s_0\le4s_0/\varepsilon`$, and as $`v_0\ge5p_0=5\varepsilon(s_0/3)^{1/2}`$, $`|\partial_q\Sigma|\le2\varepsilon^{-2}s_0^{1/2}`$. In particular $`\Sigma,\nabla\Sigma\to0`$ as $`q\to2\pi`$, uniformly in $`x`$; so $`\varphi`$ is $`C^1`$ on $`ℳ\times[\pi,2\pi]`$, with $`\partial_q\varphi=0`$, $`\partial_x\varphi=y`$ at $`q=2\pi`$. Let $`h=\mu\partial_q\Sigma`$. For small $`\varepsilon`$, $`|p_0+h|\le3\varepsilon`$. With $`H_e(p,q)=3p^2-\varepsilon^2\tilde S(p,q)`$, $`H_e(p_0,q)=0`$, $`\partial_pH_e(p_0,q)=v_0`$, $`|\partial_p^2H_e|\le7`$, we have
```math
\begin{aligned} H(\nabla\varphi,x,q)-E_0={}&\mu\big[y\cdot\partial_x\Sigma+v_0\partial_q\Sigma-U(y,x)s_0\big]\\ &+\tfrac12\mu^2|\partial_x\Sigma|^2+\big[H_e(p_0+h,q)-v_0h\big]-\mu\big[U(y+\mu\partial_x\Sigma,x)\tilde S(p_0+h,q)-U(y,x)\tilde S(p_0,q)\big]. \end{aligned}
```
The first bracket vanishes by (6.3). Next, $`\frac12\mu^2|\partial_x\Sigma|^2\le\frac12\mu^2\varepsilon^{-2}s_0^2\le4\mu^2\varepsilon^{-2}s_0`$; $`|H_e(p_0+h,q)-v_0h|\le4h^2\le16\mu^2\varepsilon^{-4}s_0`$; and by Lemma 4 and (5.2) the last bracket is at most $`7\mu|\partial_x\Sigma|+C(p_0+|h|)|h|\le C\mu\varepsilon^{-1}s_0`$, because $`p_0|h|\le\varepsilon s_0^{1/2}\cdot2\mu\varepsilon^{-2}s_0^{1/2}`$ and $`h^2\le4\mu^2\varepsilon^{-4}s_0\le\mu\varepsilon^{-1}s_0`$. Hence with (4.2)
```math
H(\nabla\varphi,x,q)-E_0\le C_1\mu^2\varepsilon^{-4}(1-\cos q)\qquad(\pi\le q\le2\pi). \qquad(6.4)
```
*The strip* $`2\pi\le q\le3\pi`$ is treated in the same way with $`\Sigma^u`$ (now $`|\Sigma^u|,|\partial_x\Sigma^u|\le\int_{-\infty}^{\tau(q-2\pi)}\sigma\le\varepsilon^{-1}S_0(q)`$, and (6.3) holds again).

*The other strips.* For $`\pi/2\le q\le\pi`$ we have $`\partial_x\varphi=y+\mu(2q/\pi-1)\partial_x\Sigma^s(x,\pi)`$ and $`|\partial_q\varphi|\le\frac{2\mu}\pi|\Sigma^s(x,\pi)|`$, so $`|\partial_x\varphi-y|\le3\mu/\varepsilon`$, $`|\partial_q\varphi|\le2\mu/\varepsilon`$. As $`1-\cos q\ge1`$ there,
```math
H(\nabla\varphi,x,q)-E_0\le9\mu/\varepsilon+5\mu^2/\varepsilon^2+12\mu^2/\varepsilon^2-\tfrac12\varepsilon^2\cdot2\le0
```
for small $`\varepsilon`$. The same holds for $`3\pi\le q\le7\pi/2`$. For $`q\le\pi/2`$ and $`q\ge7\pi/2`$, $`\nabla\varphi=(y,0)`$ and $`H(\nabla\varphi,x,q)-E_0=-(\varepsilon^2+\mu U)\tilde S(0,q)\le0`$. So (6.4) holds in all closed strips, for the gradient of the restriction of $`\varphi`$ to the strip.

*Conclusion.* $`\varphi`$ is continuous, and $`C^1`$ with bounded derivatives in each closed strip, so $`\varphi\circ g`$ is absolutely continuous. For almost every $`t`$, $`(\varphi\circ g)'(t)=\nabla\varphi(g(t))\cdot g'(t)`$, where $`\nabla\varphi`$ is taken from any strip containing $`g(t)`$: this is clear if $`q(t)`$ is not on an interface $`q=c`$; almost every $`t`$ with $`q(t)=c`$ is an accumulation point of $`\{q=c\}`$ at which $`g`$ is differentiable, so $`q'(t)=0`$ and $`(\varphi\circ g)'(t)=\partial_x\varphi(x(t),c)\cdot x'(t)`$, and $`\partial_x\varphi(\cdot,c)`$ is the same from both sides. By (5.4) with $`z'=\zeta(t):=\nabla\varphi(g(t))`$ and (6.4),
```math
𝒜(g)\ge\varphi(g(T'))-\varphi(g(T))-C_1\mu^2\varepsilon^{-4}\int_T^{T'}(1-\cos q)\,dt+\tfrac14\int_T^{T'}|z-\zeta|^2dt .
```
Multiply this by $`1-\delta`$ and the inequality of Lemma 5 by $`\delta=C_1\mu^2\varepsilon^{-6}\le\frac12`$, and add. The terms with $`\int(1-\cos q)`$ sum up to something $`\ge0`$. With (6.2) and $`\delta(A_0+6\mu/\varepsilon)\le C\mu^2\varepsilon^{-5}`$ the lemma follows. The bounds for $`\zeta`$ were shown above. $`\square`$

**Lemma 7 (upper bound).** Let $`x_*,x_{**}\inℳ`$, $`|x_{**}-x_*|=R_0\ell`$ with $`\ell\ge4`$, and $`y=(x_{**}-x_*)/\ell\in𝒴`$. There is a curve $`g\in H^1([0,\ell])`$ from $`(x_*,\pi)`$ to $`(x_{**},3\pi)`$ with
```math
𝒜(g)\le R_0|x_{**}-x_*|+A_0+\mu\big[\Gamma^+(x_*;y)+\Gamma^-(x_{**};y)\big]+C\big(\mu^2\varepsilon^{-1}+e^{-3\varepsilon\ell}\big).
```
*Proof.* Let $`x(t)=x_*+ty`$; $`q(t)=q_0(t)`$ for $`0\le t\le\ell/2-1`$, $`q(t)=2\pi+q_0(t-\ell)`$ for $`\ell/2+1\le t\le\ell`$, and $`q`$ affine in between. For $`0\le t\le\ell/2-1`$ we have $`g'=(y,v_0(q))`$. Let $`z'=(y+\xi,p_0(q)+h)`$ and $`s_0=S_0(q)`$. Since $`\partial_p^2H_e\ge5`$, $`H_e(p_0+h,q)\ge v_0h+\frac52h^2`$. So
```math
\begin{aligned} z'\cdot g'-H(z',g)&=\tfrac12|y|^2-\tfrac12|\xi|^2+p_0v_0+v_0h-H_e(p_0+h,q)+\mu U(y+\xi,x)\tilde S(p_0+h,q)\\ &\le\tfrac12R_0^2+p_0v_0+\mu U(y,x)s_0+\big[\mu|\xi|s_0-\tfrac12|\xi|^2\big]+\big[C\mu(p_0|h|+h^2)-\tfrac52h^2\big]. \end{aligned}
```
The brackets are at most $`\frac12\mu^2s_0^2\le4\mu^2s_0`$ and $`C\mu^2p_0^2\le C\mu^2s_0`$. Taking the maximum over $`z'`$: $`L(g,g')+E_0\le R_0^2+p_0(q)q'+\mu U(y,x)s_0+C\mu^2s_0`$. Integrating, and using $`\int_{\ell/2-1}^\infty\sigma\le\frac3\varepsilon e^{-\kappa(\ell/2-1)}`$ and $`\int_0^\infty\sigma\le3/\varepsilon`$, the part $`[0,\ell/2-1]`$ contributes at most
```math
R_0^2(\tfrac\ell2-1)+\int_\pi^{2\pi}p_0\,dq+\mu\Gamma^+(x_*;y)+\tfrac{3\mu}\varepsilon e^{-\kappa(\ell/2-1)}+C\mu^2/\varepsilon .
```
The part $`[\ell/2+1,\ell]`$ is estimated in the same way (there $`x(t)=x_{**}+(t-\ell)y`$). On the middle interval $`q'=\delta_1:=2\pi-q_0(\ell/2-1)`$ and $`|q-2\pi|\le\delta_1<\pi`$. There $`H(z',g)\ge\frac12|y'|^2+3p^2-2\varepsilon^2\tilde S(p,q)\ge\frac12|y'|^2+2p^2-2\varepsilon^2(q-2\pi)^2`$ for all $`z'=(y',p)`$, so $`L(g,g')+E_0\le R_0^2+\delta_1^2/8+2\varepsilon^2\delta_1^2\le R_0^2+\delta_1^2`$. Finally $`\delta_1^2\le\frac{\pi^2}2(1-\cos\delta_1)\le\frac{\pi^2}4\sigma(\ell/2-1)\le C e^{-\kappa(\ell/2-1)}\le Ce^{-3\varepsilon\ell}`$. Summing up, and with $`R_0^2\ell=R_0|x_{**}-x_*|`$, we get the claim. $`\square`$

## 7. The potential barrier

Let $`ℬ=\{R_{D,i}:0\le i\le N-20\}\cup\{R'_i:N-19\le i\le N-3\}\subset𝒦_N`$, and
```math
B=\{\xi\inℳ:\ |2k\cdot\xi|\le1\ \text{ for all }k\inℬ\},\qquad ℒ=\Pi(\piℤ^{N+1})\subsetℳ .
```

**Lemma 8.** (a) $`ℬ`$ is a basis of $`ℳ`$. (b) There is $`K_1=K_1(D)`$ such that $`|\xi|+2\sqrt{N+1}\le d:=\varepsilon^{-K_1}`$ for all $`\xi\in B`$, if $`\varepsilon`$ is small. (c) $`2k\cdot X\in2\piℤ`$ for all $`k\in𝒦_N`$, $`X\inℒ`$; and every point of $`ℳ`$ has distance $`\le\frac\pi2\sqrt{N+1}`$ from $`ℒ`$.

*Proof.* (a) $`ℬ`$ has $`(N-19)+17=N-2=\dimℳ`$ elements. Suppose $`\sum_{i\le N-20}\alpha_iR_{D,i}+\sum_{i\ge N-19}\beta_iR'_i=0`$. Dividing by $`(z-1)^3`$ we get $`\alpha(z)\,Q(z)+z^{N-19}\beta(z)=0`$ with $`\deg\alpha\le N-20`$ and $`Q=(1+z+\dots+z^4)^3(Dz^5-1)`$, $`Q(0)=-1`$. So $`z^{N-19}`$ divides $`\alpha`$, hence $`\alpha=0`$ and $`\beta=0`$.

(b) Let $`𝐆=(k\cdot k')_{k,k'\inℬ}`$. This is an integer matrix with $`\det𝐆\ge1`$ by (a). The support of the $`i`$-th element of $`ℬ`$ ($`0\le i\le N-3`$) lies in $`[i,i+20]`$, so every row of $`𝐆`$ has at most 41 nonzero entries, each of modulus $`\le64(D+1)^2`$; the Euclidean norm of a row is at most $`C_D:=450(D+1)^2`$. By Cramer's rule and Hadamard's inequality the entries of $`𝐆^{-1}`$ are at most $`C_D^{N}`$. If $`\xi=\sum_{k\inℬ}\gamma_kk\in B`$ then $`𝐆\gamma=(k\cdot\xi)_k`$ has entries $`\le\frac12`$, so $`|\xi|\le\sum|\gamma_k||k|\le N\cdot N C_D^{N}\cdot8(D+1)`$. Since $`N\le C\log(1/\varepsilon)`$, this is at most a power of $`1/\varepsilon`$.

(c) $`2k\cdot\Pi\pi𝐧=2\pi k\cdot𝐧`$ as $`k\inℳ`$. If $`\xi\inℳ`$ choose $`𝐧\inℤ^{N+1}`$ with $`|\xi-\pi𝐧|\le\frac\pi2\sqrt{N+1}`$ and apply $`\Pi`$. $`\square`$

**Lemma 9.** Let $`K_2=32D+33`$, $`M_*=\varepsilon^{K_2}`$, $`r_0=\varepsilon^2M_*`$. For small $`\varepsilon`$: if $`y\in𝒴`$ and $`|y-y(s)|\le\varepsilon^2`$ for some $`s\in[0,\pi/2]`$, if $`X\inℒ`$, $`\xi\in B`$ and $`{\rm dist}(\xi,\partial B)\le r_0`$, then
```math
\Gamma(X+\xi;y)-\Gamma(X;y)\ \ge\ M_* .
```
($`\partial B`$ is the boundary of $`B`$ in $`ℳ`$.)

*Proof.* $`\sigma`$ is even and $`2k\cdot X\in2\piℤ`$, so for all $`\xi\inℳ`$
```math
\Gamma(X+\xi;y)=-2\sum_{k\in𝒦_N}\varepsilon^{2|k|_1}\tilde\rho_k(y)\,\hat\sigma(2k\cdot y)\,\cos(2k\cdot\xi),
```
```math
\Gamma(X+\xi;y)-\Gamma(X;y)=2\sum_{k\in𝒦_N}\varepsilon^{2|k|_1}\tilde\rho_k(y)\,\hat\sigma(2k\cdot y)\,\big(1-\cos(2k\cdot\xi)\big). \qquad(7.1)
```
By Lemma 3(d) **all terms are nonnegative, for resonant and for nonresonant $`k`$**. Let first $`\xi\in\partial B`$. Then $`|2k\cdot\xi|=1`$ for some $`k\inℬ`$. As $`k\inℳ`$, $`k\cdot y=k\cdot J(s)+k\cdot(y-y(s))`$, so by Lemma 2(d) $`|2k\cdot y|\le24D^3\varepsilon^2+16(D+1)\varepsilon^2\le6\varepsilon`$, and $`\hat\sigma(2k\cdot y)\ge1/(2\varepsilon)`$. Moreover $`|k|_1\le8(D+1)`$ and $`\tilde\rho_k\ge(D^{-m_0}/8)^{|k|_1}\ge(\varepsilon^2/(8D))^{|k|_1}`$. So (7.1) is at least $`(1-\cos1)\,\varepsilon^{-1}(\varepsilon^4/(8D))^{8(D+1)}\ge2\varepsilon^{32(D+1)+1}=2M_*`$ for small $`\varepsilon`$. If $`{\rm dist}(\xi,\partial B)\le r_0`$, use $`|\partial_x\Gamma|\le6/\varepsilon`$ and $`6r_0/\varepsilon\le M_*`$. $`\square`$

## 8. The minimisation problem

### 8.1 Parameters

With $`d=\varepsilon^{-K_1}`$, $`M_*=\varepsilon^{K_2}`$, $`r_0=\varepsilon^2M_*`$ from Section 7 let
```math
\mu=\varepsilon^6M_*,\qquad n_p=1+\Big\lceil\frac{8(d+1)}{\mu M_*}\Big\rceil,\qquad \tau_0=\frac{(d+1)^2}{\varepsilon\,\mu M_*}. \qquad(8.1)
```
$`n_p`$ is the number of passages, $`\tau_0`$ is roughly the time between two passages. All these numbers are between two fixed powers of $`\varepsilon`$. Let $`s_j=\frac\pi2\frac j{n_p-1}`$, $`0\le j\le n_p-1`$. By Lemma 8(c) there are $`\Delta_j\inℒ`$ with $`|\Delta_j-\tau_0y(s_j)|\le\frac\pi2\sqrt{N+1}\le d`$. Put
```math
X_0=0,\qquad X_{j+1}=X_j+\Delta_j\inℒ\qquad(0\le j\le n_p-1).
```
If $`\xi,\xi'\in B`$ then $`|\Delta_j+\xi-\xi'-\tau_0y(s_j)|\le3d`$. Since $`|a/|a|-b/|b||\le2|a-b|/|b|`$,
```math
|\Delta_j+\xi-\xi'|\ge\tfrac12R_0\tau_0,\qquad \Big|R_0\frac{\Delta_j+\xi-\xi'}{|\Delta_j+\xi-\xi'|}-y(s_j)\Big|\le\frac{6d}{\tau_0}\le\frac{6\varepsilon\mu M_*}{d+1}\le\varepsilon^4 . \qquad(8.2)
```
Also $`e^{-3\varepsilon\tau_0/2}\le\mu^2`$ for small $`\varepsilon`$, because $`\varepsilon\tau_0\ge1/(\mu M_*)`$; and $`\mu^2\varepsilon^{-5}=\varepsilon\mu M_*`$. Whenever Lemma 7 is applied below, the displacement has the form $`\Delta_j+\xi-\xi'`$ with $`\xi,\xi'\in B`$. By (8.2) then $`\ell\ge\tau_0/2\ge4`$, and the error term of Lemma 7 is at most $`C\mu^2\varepsilon^{-1}`$.

### 8.2 The minimum

Let $`𝒞`$ be the set of all pairs $`(T_{tot},g)`$, $`T_{tot}>0`$, $`g=(x,q)\in H^1([0,T_{tot}];ℳ\timesℝ)`$, with $`g(0)=(X_0,\pi)`$, $`g(T_{tot})=(X_{n_p},(2n_p+1)\pi)`$, for which there are times $`0=T_0<T_1<\dots<T_{n_p}=T_{tot}`$ with
```math
q(T_j)=(2j+1)\pi,\qquad x(T_j)\in X_j+B\qquad(1\le j\le n_p-1).
```
By Lemma 7 $`𝒞\ne\emptyset`$.

**Lemma 10.** $`𝒜`$ attains its minimum on $`𝒞`$.

*Proof.* Let $`(T^\nu,g^\nu)`$ be a minimising sequence with times $`T^\nu_j`$ and $`𝒜(g^\nu)\le A^*`$. By (5.5), $`E_0T^\nu\le A^*`$ and $`\int|(g^\nu)'|^2\le12A^*`$. So $`(2\pi)^2\le(T^\nu_{j+1}-T^\nu_j)\,12A^*`$: the gaps are bounded below. Extend $`g^\nu`$ by a constant to $`[0,A^*/E_0+1]`$. For a subsequence $`T^\nu_j\to T_j`$, $`T_{n_p}=:T`$, $`g^\nu\to g`$ weakly in $`H^1`$ and uniformly. The $`g^\nu`$ are uniformly Hölder continuous, so $`g(T_j)=\lim g^\nu(T_j^\nu)`$, and $`(T,g|_{[0,T]})\in𝒞`$ as $`B`$ is closed. $`L+E_0`$ is nonnegative, continuous and convex in $`g'`$, so by Tonelli's semicontinuity theorem $`\int_0^{T-\delta}(L+E_0)(g,g')\le\liminf\int_0^{T-\delta}(L+E_0)(g^\nu,(g^\nu)')\le\liminf𝒜(g^\nu)`$ for all $`\delta>0`$. Let $`\delta\to0`$. $`\square`$

From now on $`(T_{tot},g)`$ is a minimiser with some fixed admissible times $`T_j`$; $`x_j=x(T_j)`$, $`\xi_j=x_j-X_j\in B`$ ($`\xi_0=\xi_{n_p}=0`$), $`z=\partial_{g'}L(g,g')=(y,p)`$. Since the problem is autonomous and $`T_{tot}`$ is free, *the piece of $`g`$ between $`T_j`$ and $`T_{j'}`$ may be replaced by any curve of any duration with the same end points which satisfies the constraints with the indices strictly between $`j`$ and $`j'`$; the action does not decrease.*

**Lemma 11.** $`{\rm dist}(\xi_j,\partial B)>r_0`$ for $`1\le j\le n_p-1`$.

*Proof.* Suppose $`{\rm dist}(\xi_j,\partial B)\le r_0`$. Let
```math
y^-=R_0\frac{X_j-x_{j-1}}{|X_j-x_{j-1}|},\qquad y^+=R_0\frac{x_{j+1}-X_j}{|x_{j+1}-X_j|}.
```
As $`X_j-x_{j-1}=\Delta_{j-1}-\xi_{j-1}`$ and $`x_{j+1}-X_j=\Delta_j+\xi_{j+1}`$, (8.2) and Lemma 2(b) give
```math
|y^--y^+|\le\frac{2}{n_p-1}+\frac{12d}{\tau_0}\le\frac{\mu M_*}{4(d+1)}+\frac{12\varepsilon\mu M_*}{d+1}\le\frac{\mu M_*}{2(d+1)} . \qquad(8.3)
```
Replace $`g`$ on $`[T_{j-1},T_{j+1}]`$ by the two curves of Lemma 7 from $`x_{j-1}`$ to $`X_j`$ and from $`X_j`$ to $`x_{j+1}`$. This is allowed, since $`0\in B`$. So
```math
\begin{aligned} \int_{T_{j-1}}^{T_{j+1}}(L+E_0)\,dt\le{}&R_0|X_j-x_{j-1}|+R_0|x_{j+1}-X_j|+2A_0+C\mu^2\varepsilon^{-1}\\ &+\mu\big[\Gamma^+(x_{j-1};y^-)+\Gamma^-(X_j;y^-)+\Gamma^+(X_j;y^+)+\Gamma^-(x_{j+1};y^+)\big]. \end{aligned}
```
Lemma 6 on $`[T_{j-1},T_j]`$ with $`y=y^-`$ and on $`[T_j,T_{j+1}]`$ with $`y=y^+`$ gives
```math
\begin{aligned} \int_{T_{j-1}}^{T_{j+1}}(L+E_0)\,dt\ge{}&y^-\cdot(x_j-x_{j-1})+y^+\cdot(x_{j+1}-x_j)+2A_0-C\mu^2\varepsilon^{-5}\\ &+\mu\big[\Gamma^+(x_{j-1};y^-)+\Gamma^-(x_j;y^-)+\Gamma^+(x_j;y^+)+\Gamma^-(x_{j+1};y^+)\big]. \end{aligned}
```
Here $`y^-\cdot(x_j-x_{j-1})=R_0|X_j-x_{j-1}|+y^-\cdot\xi_j`$ and $`y^+\cdot(x_{j+1}-x_j)=R_0|x_{j+1}-X_j|-y^+\cdot\xi_j`$. Subtracting, replacing $`y^+`$ by $`y^-`$ in $`\Gamma^+(x_j;y^+)-\Gamma^+(X_j;y^+)`$ at the cost $`2\varepsilon^{-2}|y^+-y^-|`$ (see (6.1)), and using Lemma 9 (with $`y=y^-`$, $`s=s_{j-1}`$, $`X=X_j`$) and (8.3) we obtain
```math
\begin{aligned} 0&\ge(y^--y^+)\cdot\xi_j+\mu\big[\Gamma(X_j+\xi_j;y^-)-\Gamma(X_j;y^-)\big]-2\mu\varepsilon^{-2}|y^+-y^-|-C\mu^2\varepsilon^{-5}\\ &\ge-(d+1)|y^--y^+|+\mu M_*-C\varepsilon\mu M_*\ \ge\ (\tfrac12-C\varepsilon)\,\mu M_*>0 , \end{aligned}
```
a contradiction. $`\square`$

**Lemma 12.** Let $`1\le j\le n_p-1`$, $`\tilde t\in(T_{j-1},T_{j+1})`$ and $`q(\tilde t)=(2j+1)\pi`$. Then $`|x(\tilde t)-x_j|<r_0`$. In particular $`x(\tilde t)-X_j`$ is an interior point of $`B`$.

*Proof.* Let $`T_j<\tilde t<T_{j+1}`$; the case $`T_{j-1}<\tilde t<T_j`$ is symmetric. Let $`\hat y=R_0(x_{j+1}-x_j)/|x_{j+1}-x_j|`$. By minimality, Lemma 7 and (6.1), $`\int_{T_j}^{T_{j+1}}(L+E_0)\le R_0|x_{j+1}-x_j|+A_0+6\mu/\varepsilon+C\mu^2/\varepsilon`$. Lemma 5 on $`[T_j,\tilde t]`$ and Lemma 6 on $`[\tilde t,T_{j+1}]`$, both with $`y=\hat y`$, bound the same integral from below by $`R_0|x_{j+1}-x_j|+A_0-6\mu/\varepsilon-C\mu^2\varepsilon^{-5}`$ plus the integral in
```math
\int_{T_j}^{\tilde t}\Big[\varepsilon^2(1-\cos q)+\tfrac14|z-(\hat y,0)|^2\Big]dt\le\frac{13\mu}\varepsilon , \qquad(8.4)
```
which therefore holds. Suppose that $`|q-(2j+1)\pi|`$ reaches the value $`\pi/2`$ on $`[T_j,\tilde t]`$, and let $`t_1`$ be the first such time. On $`[T_j,t_1]`$ we have $`1-\cos q\ge1`$, so $`t_1-T_j\le13\mu\varepsilon^{-3}`$, and $`\int_{T_j}^{t_1}p^2\le52\mu/\varepsilon`$. By (5.6), $`\frac\pi2\le\int_{T_j}^{t_1}|q'|\le7\int_{T_j}^{t_1}|p|\le7(13\mu\varepsilon^{-3}\cdot52\mu\varepsilon^{-1})^{1/2}=182\mu\varepsilon^{-2}`$, which is false for small $`\varepsilon`$. So $`1-\cos q\ge1`$ on $`[T_j,\tilde t]`$ and $`\tilde t-T_j\le13\mu\varepsilon^{-3}`$. By (5.6) $`|x'|\le|y|+7\mu\le4+|y-\hat y|`$, hence $`|x(\tilde t)-x_j|\le52\mu\varepsilon^{-3}+26\mu\varepsilon^{-2}\le80\varepsilon^3M_*<r_0`$. The last claim follows from Lemma 11. $`\square`$

**Lemma 13.** $`g`$ is of class $`C^1`$ and $`(z,g)`$ is a solution of Hamilton's equations $`g'=\partial_zH`$, $`z'=-\partial_gH`$ on $`[0,T_{tot}]`$.

*Proof.* Let $`1\le j\le n_p-1`$ and $`\phi=(\phi_x,\phi_q)\in C_c^\infty((T_{j-1},T_{j+1});ℳ\timesℝ)`$. We claim that $`(T_{tot},g+s\phi)\in𝒞`$ if $`|s|`$ is small. Otherwise there is a sequence $`s_\nu\to0`$ with $`g+s_\nu\phi\notin𝒞`$. The function $`q+s_\nu\phi_q`$ has the values $`(2j-1)\pi`$ at $`T_{j-1}`$ and $`(2j+3)\pi`$ at $`T_{j+1}`$, so it takes the value $`(2j+1)\pi`$ at some $`t_\nu\in(T_{j-1},T_{j+1})`$. If $`(x+s_\nu\phi_x)(t_\nu)\in X_j+B`$, then $`g+s_\nu\phi\in𝒞`$ (with the times $`T_i`$, $`i\ne j`$, and $`t_\nu`$). So $`(x+s_\nu\phi_x)(t_\nu)\notin X_j+B`$. Let $`\tilde t`$ be a limit point of $`t_\nu`$. Then $`q(\tilde t)=(2j+1)\pi`$, so $`\tilde t\in(T_{j-1},T_{j+1})`$, and $`x(\tilde t)-X_j`$ is not an interior point of $`B`$. This contradicts Lemma 12.

By Section 5, $`|\partial_gL|=|\partial_gH|\le1`$ and $`|\partial_{g'}L|=|z|\le|g'|+1`$. So $`s\mapsto𝒜(g+s\phi)`$ is differentiable at $`s=0`$, and minimality gives $`\int(z\cdot\phi'-\partial_gH(z,g)\cdot\phi)\,dt=0`$. Hence $`z`$ has the bounded weak derivative $`-\partial_gH(z,g)`$ on $`(T_{j-1},T_{j+1})`$. So $`z`$ is Lipschitz (after a change on a null set), and $`g'=\partial_zH(z,g)`$ almost everywhere, so $`g\in C^1`$, and then $`z\in C^1`$. The intervals $`(T_{j-1},T_{j+1})`$, $`1\le j\le n_p-1`$, cover $`(0,T_{tot})`$. $`\square`$

**Lemma 14.** Let $`0\le j\le n_p-1`$ and $`t\in[T_j,T_{j+1}]`$. Then $`|y(t)-y(s_j)|\le\varepsilon^3`$ and $`|p(t)|\le5\varepsilon`$. The orbit $`(z,g)`$ stays in the set $`𝒰`$ of (5.1).

*Proof.* Let $`\hat y_j=R_0(x_{j+1}-x_j)/|x_{j+1}-x_j|`$. As $`x_{j+1}-x_j=\Delta_j+\xi_{j+1}-\xi_j`$, (8.2) gives $`|\hat y_j-y(s_j)|\le\varepsilon^4`$. Compare the upper bound from minimality and Lemma 7 with the lower bound of Lemma 6 for $`y=\hat y_j`$ on $`[T_j,T_{j+1}]`$. The terms $`R_0|x_{j+1}-x_j|`$, $`A_0`$ and $`\mu[\Gamma^+(x_j;\hat y_j)+\Gamma^-(x_{j+1};\hat y_j)]`$ are the same in both. So
```math
\int_{T_j}^{T_{j+1}}|z-\zeta|^2dt\le C\mu^2\varepsilon^{-5},\qquad|\zeta_y-\hat y_j|\le3\mu/\varepsilon,\quad|\zeta_p|\le3\varepsilon .
```
Let $`\ell_j=T_{j+1}-T_j`$. By (8.2) and (5.6), $`\frac12R_0\tau_0\le|x_{j+1}-x_j|\le\int(|y|+7\mu)\le5\ell_j+(C\ell_j\mu^2\varepsilon^{-5})^{1/2}`$, so $`\ell_j\ge1`$. Let $`I\subset[T_j,T_{j+1}]`$ be an interval of length 1 with $`t\in I`$. There is $`t'\in I`$ with $`|z(t')-\zeta(t')|\le C\mu\varepsilon^{-5/2}`$. Since $`|y'|\le7\mu`$ and $`|p'|\le10\varepsilon^2`$ by (5.6), $`|y(t)-\hat y_j|\le C\mu\varepsilon^{-5/2}+3\mu/\varepsilon+7\mu\le\frac12\varepsilon^3`$ and $`|p(t)|\le3\varepsilon+C\mu\varepsilon^{-5/2}+10\varepsilon^2\le5\varepsilon`$. Finally $`(J^\perp+y(t))_i=J_i(s_j)+O(\varepsilon^3)`$, $`J_i(s_j)\in[0.6D^{-m},1.4D^{-m}]`$ for $`i=l+5m`$, and $`D^{-m}\ge D^{-m_0}\ge\varepsilon^2/D`$. So for small $`\varepsilon`$ all these numbers are in $`[\frac12D^{-m},\frac32D^{-m}]`$. $`\square`$

## 9. End of the proof of Theorem 2

By Lemmas 13, 14 and Section 5, $`(y,p,x,q)`$ is a solution on $`[0,T_{tot}]`$ of the reduced system of Section 3.1 with the constants $`J^\perp`$ and $`\mu`$. It gives a solution $`v`$ of the equations of $`K`$ with the actions $`\hat J_3=\mu\varepsilon^{-4}=\varepsilon^2M_*`$, $`\hat J_0=\hat J_4=\hat J_5=1+p`$, $`\hat J_1=\hat J_2=\hat J_6=1-p`$, $`\hat J_{7+i}=(J^\perp+y)_i`$ for $`0\le i\le N`$, and $`v_n=0`$ for all other $`n`$. (At time $`0`$ choose the angles such that $`\Pi\theta=x(0)=X_0`$ and $`\hat\theta_0+\hat\theta_4+\hat\theta_5-\hat\theta_1-\hat\theta_2-\hat\theta_6=q(0)=\pi`$, and integrate the equations $`\hat\theta_n'=\partial𝒢/\partial\hat J_n`$.)

*Size.* At all times the action of the mode $`7+l+5m`$ is at most $`\frac32\varepsilon^2D^{-m}`$, and $`e^{5a}D^{-1/2}\le\frac12`$. So
```math
|v|_a\le\varepsilon\Big[7\sqrt2\,e^{6a}+\sum_{l=0}^4\sum_{m\ge0}\sqrt{3/2}\,D^{-m/2}e^{a(7+l+5m)}\Big]\le\varepsilon\big[7\sqrt2\,e^{6a}+10\sqrt{3/2}\,e^{11a}\big]=C\varepsilon .
```
*Drift.* The mode 9 has the index $`i=2`$. By Lemma 14 ($`j=0`$, $`s_0=0`$ and $`j=n_p-1`$, $`s_{n_p-1}=\pi/2`$) and Lemma 2(c), $`\varepsilon^{-2}(|v_9|^2(T_{tot})-|v_9|^2(0))\ge0.358-2\varepsilon^3\ge0.35`$.

*Time.* The curve composed of the curves of Lemma 7 from $`X_j`$ to $`X_{j+1}`$ belongs to $`𝒞`$, so $`𝒜(g)\le\sum_j(R_0|\Delta_j|+A_0+1)\le n_p(9\tau_0+3d+2)\le10n_p\tau_0`$. As $`L\ge0`$, $`E_0T_{tot}\le𝒜(g)`$, and $`E_0\ge0.06`$. So $`T_{tot}\le200\,n_p\tau_0`$. By (8.1), $`n_p\tau_0\le C\,d^3\varepsilon^{-1}(\mu M_*)^{-2}=C\varepsilon^{-(3K_1+4K_2+13)}`$. In the original time $`t=\tau/(|\lambda|\varepsilon^2)`$ we get $`T\le\varepsilon^{-M}`$ with $`M=3K_1+4K_2+16`$ for small $`\varepsilon`$. $`K_1,K_2`$ depend only on $`D=\lceil4e^{10a}\rceil`$. This proves Theorem 2, and with Section 2 Theorem 1. $`\blacksquare`$

## 10. Remarks

1. *Open sets of data.* $`𝒬+F`$ has an analytic vector field on a ball of $`\ell^1_a`$ ($`|\partial_{\bar u}F(u)|_a\le\sum_jj\,C_0^j|u|_a^{2j-1}`$), and $`E`$ generates isometries of $`\ell^1_a`$. So the solutions of Theorem 1 depend continuously in $`\ell^1_a`$ on their data on the finite interval $`[0,T]`$. Hence for every $`\varepsilon\le\varepsilon_0`$ the property (with $`0.29`$ in place of $`0.3`$ and $`2C`$ in place of $`C`$) holds for a non-empty open set of data in $`\ell^1_a`$.

2. *Consistency with conservation laws.* Along the solution $`\sum I_n`$, $`\sum nI_n`$ are constant, and $`\sum n^2I_n`$ and $`\sum I_n^2`$ are constant up to higher order. With these four constraints a continuous motion of the actions by a fixed proportion of $`\varepsilon^2`$ must involve at least five modes; in the example the macroscopic motion takes place in the modes $`7,\dots,11`$, and the modes above them follow like a gear train.

3. *Why $`\log(1/\varepsilon)`$ modes.* A resonant monomial of size $`\varepsilon^{O(1)}`$ has a bounded number of factors, so its vector $`k`$ is bounded. If only a fixed number of modes were larger than $`\varepsilon^{\delta}`$ times the largest one, bounded resonances and convexity would confine the actions (Nekhoroshev's geometry). Along the path of Section 3.2 $`\dimℳ\sim10\log(1/\varepsilon)/\log D`$ independent bounded resonances hold simultaneously; they are so badly conditioned ($`𝐆^{-1}`$ is exponentially large in $`N`$) that they do not confine. This is possible for data in $`\ell^1_a`$, i.e. with exponential decay of the Fourier coefficients. The mechanism is not available for data with $`|u_n|\le e^{-|n|^\alpha}`$, $`\alpha>1`$, which have only $`o(\log\frac1\varepsilon)`$ modes of polynomial size; for the equation of Bambusi and Pöschel, Bambusi (Math. Z. 230 (1999), Corollary 1.4, quoted here after the public problem sheet P136, I did not read the paper) proved stability beyond all powers for such data.

4. *Dependence of $`M`$ on $`a`$.* The proof gives $`M=3K_1+4K_2+16`$ with $`K_2=32D+33`$, $`D=\lceil4e^{10a}\rceil`$. It stays bounded for $`a\to0`$ and grows like $`e^{10a}`$. No attempt was made to optimise it. The constants $`\varepsilon_0(a)`$ are extremely small and $`C`$ grows like $`e^{11a}`$; the drift is a fixed proportion of $`\varepsilon^2`$.

## 11. What this does and does not settle

*Settled.* The Claim of the task, in the strongest of the listed forms: one $`F\in𝒫(C_0)`$, independent of $`a`$ and $`\varepsilon`$, analytic data in an arbitrary strip, a fixed mode and an absolute constant. Consequently a theorem of the form "for all $`F\in𝒫(C_0)`$, all $`a`$ and all $`M`$, the actions of all small data in $`\ell^1_a`$ change by $`o(\varepsilon^2)`$ up to the time $`\varepsilon^{-M}`$" is false, although the integrable part $`\sum n^2I_n+\lambda L^2-\frac\lambda2\sum I_n^2`$ has a definite Hessian $`-\lambda\,{\rm Id}`$ on the level sets of the conserved mass $`L=\sum I_n`$. The same holds for data in $`H^s`$, for every $`s`$, since the data of Theorem 1 are analytic. A positive answer to Pöschel's question would have to use more than convexity, analyticity, and the gauge and translation invariance.

*Not settled.* (a) Pöschel's original question, which concerns the specific *local* nonlinearity $`u\varphi(|u|^2)`$ with Dirichlet conditions; the perturbation constructed here is nonlocal and tailored. Nothing is claimed for local $`F`$, e.g. for the cubic-quintic equation. (b) Generic $`F\in𝒫(C_0)`$. (c) Typical data: the solutions constructed here are exceptional. (d) The optimal exponent $`M(a)`$, and whether some fixed $`M>4`$ works for all $`a`$.

## 12. What is new and what is due to others

*Tools from others.* The Birkhoff normal form of order four of the cubic NLS on the circle is standard. An a priori unstable system whose perturbation vanishes on the invariant tori is Arnold's example (1964). The existence of drifting orbits as local minima of an action functional, with chosen lattice points for the angles at the passages, is the method of U. Bessi and of M. Berti, L. Biasco and P. Bolle ("Drift in phase space: a new variational mechanism with optimal diffusion time", arXiv:math/0205307v1, 29 May 2002; I read the introduction, which quotes U. Bessi, Nonlinear Anal. 26 (1996), 1115-1135, and Nonlinearity 10 (1997), 763-781). That exponential stability of quasi-convex systems fails when the number $`n`$ of degrees of freedom is of the order $`\log(1/\varepsilon)`$ was discovered by J. Bourgain and V. Kaloshin (J. Funct. Anal. 229 (2005), 1-61); see also A. Bounemoura, "An example of instability in high-dimensional Hamiltonian systems", arXiv:1006.2296v2, 8 November 2010, whose introduction I read and which describes their result. Those examples are finite-dimensional systems without decay of the actions and without the resonance structure of a PDE.

*New here, to my knowledge.* Theorem 1. The ingredients: the free choice of the complete resonant part through $`H=K\circ\Phi`$; the catalyst mode, which turns the coupling constant into a parameter of the datum; the exactly resonant geometric profiles $`x_lD^{-m}`$ with the vectors $`z^i(z^5-1)^3(Dz^5-1)`$ and the path of Section 3.2 on a circle; the use of the positivity of $`\hat\sigma`$ to control all nonresonant terms at once; a proof of the shadowing step by a glued calibration function which needs only $`C^0`$ estimates and is uniform up to factors $`C^N`$.

*Results from the literature used in the proof.* Only textbook facts: Tonelli's lower semicontinuity theorem for integrands convex in the velocity, Hadamard's determinant inequality, the residue theorem, elementary ODE theory. No step rests on an unrefereed text.

## 13. Steps that deserve the most careful check

(1) Lemma 6: the error of the calibration is $`O(\mu^2\varepsilon^{-4}(1-\cos q))`$, so it does not accumulate during the long stay near the saddle; and the function $`\varphi`$ is a subsolution for *all* $`q`$, so that no condition on $`q`$ between two sections is needed. (2) Formula (7.1): all terms, also the nonresonant ones, have the good sign. This uses $`\hat\sigma>0`$ on the whole line. (3) Lemmas 11-13: the constrained minimiser does not feel the constraints, also at additional crossings of the section. (4) Lemma 8(b): the Gram matrix is banded, therefore the bound is $`C_D^N=\varepsilon^{-O(1)}`$ and not $`N!`$. (5) Lemma 14: the orbit stays where the Hamiltonian was not modified. (6) Lemma 1: the bound $`\|F_{2J}\|\le C_0^J`$.

*Numerical checks (not part of the proof).* The formula for the separatrix and its Fourier transform, the exact reduction of the equations of $`K`$ to (3.4) for both signs of $`\lambda`$, the order of the remainder in Lemma 1, the action expansion of Lemmas 6 and 7 with an error proportional to $`\mu^2`$, and, in a toy model with $`x\inℝ^2`$, a complete drift along a quarter of a circle in 46 passages were confirmed numerically.
