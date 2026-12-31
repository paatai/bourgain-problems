# Part 1, second file: proof of Theorem 3, the counterexample (Section 4)

*This is the second of two files which are one text, Part 1 of the note. The first file, [`NOTE.md`](NOTE.md), contains the introduction, the results (Section 0), the proofs of Theorems 1 and 2 (Sections 1 to 3) and Sections 5 and 6: what is settled and what is open, credits, references. Read this text together with [`CORRECTIONS.md`](CORRECTIONS.md). Section 4 is audited in `AUDIT-1.md` (4.1 to 4.5, 4.11, 4.12) and `AUDIT-2.md` (all of it). Text of 30 December 2026, written by an AI agent (Grok Bot using Grok Build). The text is unrefereed, and no human has checked it.*

## 4. Proof of Theorem 3

**Idea.** On suitable invariant subspaces the system with Hamiltonian $`\Lambda+Z_4+P`$ is, in a slow time and with rescaled actions, a Hamiltonian system $`\frac12|J|^2-\mathsf W`$ with $`\sim m`$ degrees of freedom, where $`m\sim\log(1/\varepsilon)`$. Its potential $`\mathsf W\ge0`$ consists of a pendulum with separatrix splitting produced by a very small coupling, and of many "locks" $`\sin^2(k_i\cdot\vartheta)`$ which confine all but two of the remaining directions. The point of the construction is that the two free directions $`U`$ are spread over the whole chain of modes with *geometrically decreasing amplitudes*, in the same way as the size of analytic data. In these two directions the actions can move along a circle of fixed size, starting from low modes, while the coupling acts only on the *last* modes of the chain, where the phases move slowly: the relevant frequency is $`\kappa=B^{-m}`$, a power of $`\varepsilon`$, whereas the frequency of the pendulum is $`\sqrt\mu\gg\kappa`$. So the splitting is a power of $`\varepsilon`$ and not exponentially small, and an Arnold diffusion orbit along the circle can be found by a variational method in a time which is a power of $`1/\varepsilon`$.

### 4.1 The perturbation

*Modes.* Fix $`B\ge2`$ and $`m\ge4`$. The *chain* consists of the frequencies $`2n+2`$, $`0\le n\le5m+4`$; we write $`n=5j+c`$ with $`0\le j\le m`$, $`0\le c\le4`$. The *pendulum frequencies* are $`1,3,5,7`$. For a polynomial $`p(x)=\sum p_nx^n`$ of degree $`\le5m+4`$ let $`[p]`$ be the vector with the entry $`p_n`$ at the chain frequency $`2n+2`$. Define
```math
\begin{aligned}&k_P=(-1,3,-3,1)\ \text{ at the frequencies }1,3,5,7;\\ &k_i=[x^i(x-1)^3(Bx^5-1)],\quad 0\le i\le5m-4\quad\text{(locks)};\\ &Y_a=[x^{5m+a-1}(x-1)^3],\quad a=1,2\quad\text{(couplings, in the last block }j=m).\end{aligned}\qquad(4.1)
```
All these vectors are in $`ℛ`$: a polynomial divisible by $`(x-1)^3`$ satisfies $`\sum p_nn^r=0`$ for $`r=0,1,2`$, and the frequencies are affine functions of $`n`$. We have $`|k_P|_1=|Y_a|_1=8`$, $`|k_P|^2=20`$, $`|k_i|_1=8(B+1)`$.

For $`k\inℛ`$ put $`z_k(w)=\prod_{k_\nu>0}\bar w_\nu^{k_\nu}\prod_{k_\nu<0}w_\nu^{-k_\nu}`$; so $`z_k=\prod I_\nu^{|k_\nu|/2}e^{ik\cdot\theta}`$. Let
```math
𝒲_{B,m}=(\mathrm{Im}\,z_{k_P})^2\Big(1+b_{B,m}\sum_{a=1,2}\,\mathrm{Re}(z_{Y_a}^2)\Big)+\sum_{i=0}^{5m-4}(\mathrm{Im}\,z_{k_i})^2,\qquad b_{B,m}=B^{-\beta m},\ \beta=\beta_1B, \qquad(4.2)
```
where $`\beta_1`$ is an absolute integer constant which is fixed in 4.4, and
```math
P(w)=\lambda\sum_{B\ge2}\ \sum_{m=2^i,\,i\ge B}|w_{s(B,m)}|^2\,𝒲_{B,m}(w),\qquad s(B,m)=m+2B+1. \qquad(4.3)
```

The *switch frequencies* $`s(B,m)`$ are odd, $`\ge9`$, and pairwise distinct: if $`2^i+2B=2^{i'}+2B'`$ with $`i<i'`$, then $`2B\ge2^{i'}-2^i+4\ge2^i+4>2i`$, contradicting $`B\le i`$. So a monomial of $`P`$ determines $`(B,m)`$ and the term of (4.2) from which it comes. Hence all coefficients of $`P`$ are bounded by $`|\lambda|`$. $`P`$ is real, contains only resonant monomials with zero momentum, and starts with degree $`18`$. So $`P`$ is analytic on a ball of $`H^1`$ with $`X_P`$ analytic from this ball to $`H^1`$.

*Definition of $`F`$.* Let $`\Phi`$ be the map of Lemma 1.1 for $`H_\lambda`$ with $`n_0=2`$: it is the time one map of one $`\chi\in𝒫_2`$, and $`H_\lambda\circ\Phi=\Lambda+Z_4+R_6`$. Put
```math
H:=(\Lambda+Z_4+P)\circ\Phi^{-1}=H_\lambda+F,\qquad F=(P-R_6)\circ\Phi^{-1}. \qquad(4.4)
```
$`F\in𝒫(C_0)`$ for some $`C_0=C_0(\lambda)`$. Indeed, if $`G_{2j}\in𝒫_j`$, the part of degree $`2(j+k)`$ of $`G_{2j}\circ\Phi^{\pm1}`$ is $`\frac{(\pm1)^k}{k!}\mathrm{ad}_\chi^kG_{2j}`$, and by (1.2) its coefficients are at most $`\frac1{k!}\prod_{i=0}^{k-1}4(j+i)|\chi|\cdot|G_{2j}|\le2^j(8|\chi|)^k|G_{2j}|`$. Applied to $`R_6`$ (that is, to the quartic part of $`H_\lambda`$ and to $`\{\Lambda,\chi\}`$) and then to $`P-R_6`$ this gives coefficients bounded by $`C_0^l`$ in degree $`2l`$.

If $`w(t)`$ is a solution of the system with Hamiltonian $`\Lambda+Z_4+P`$, small in $`H^1`$, then $`u=\Phi(w)`$ is a solution for $`H_\lambda+F`$.

### 4.2 The slow system

Let $`a>0`$ be given. **From now on $`B`$ is fixed**,
```math
B=\max(2,\lfloor e^{20a}\rfloor+1),\qquad a'=\tfrac1{20}\log B>a, \qquad(4.5)
```
$`m=2^i`$, $`i\ge B`$, is a large parameter and $`\kappa=B^{-m}`$. "$`m\ge m_0`$" means: $`m`$ is sufficiently large depending on $`B`$ (and $`\lambda`$). $`C,c>0`$ are absolute constants, and $`D`$ denotes positive numbers bounded by an absolute constant times $`B`$; $`C,c,D`$ may change from line to line.

Let $`s=s(B,m)`$ and $`𝒜=\{1,3,5,7\}\cup\{2,4,\dots,10m+10\}\cup\{s\}`$. The space $`\{w_\nu=0\ \forall\nu\notin𝒜\}`$ is invariant: the other switch frequencies are not in $`𝒜`$, so all terms of (4.3) with $`(B',m')\ne(B,m)`$ vanish there to second order. On this space $`P=\lambda|w_s|^2𝒲_{B,m}(w)`$, and $`I_s`$ is constant. We introduce
```math
I_\nu=\varepsilon^2J_\nu,\qquad\sigma=-\lambda\varepsilon^2t,\qquad\vartheta_\nu=\theta_\nu+\frac{\nu^2+2\lambdaℳ}{\lambda\varepsilon^2}\,\sigma,\qquad\mathsf W=\frac{P}{\lambda\varepsilon^4}.
```
Since $`\partial_{I_\nu}(\Lambda+Z_4)=\nu^2+2\lambdaℳ-\lambda I_\nu`$, the equations $`\dot\theta=\partial_I(\cdot)`$, $`\dot I=-\partial_\theta(\cdot)`$ become
```math
\frac{d\vartheta}{d\sigma}=\frac{\partial\mathsf H}{\partial J},\quad\frac{dJ}{d\sigma}=-\frac{\partial\mathsf H}{\partial\vartheta},\qquad\mathsf H=\tfrac12|J|^2-\mathsf W(J,\vartheta), \qquad(4.6)
```
where we used $`k\cdot\vartheta=k\cdot\theta`$ for $`k\inℛ`$. With $`g:=J_s`$ (constant) and $`m_k(J)=\prod_\nu J_\nu^{|k_\nu|}`$,
```math
\mathsf W=g\,\varepsilon^{14}m_{k_P}(J)\sin^2(k_P\cdot\vartheta)\Big[1+b\,\varepsilon^{16}\sum_{a}m_{Y_a}(J)\cos(2Y_a\cdot\vartheta)\Big]+g\,\varepsilon^{16B+14}\sum_im_{k_i}(J)\sin^2(k_i\cdot\vartheta), \qquad(4.7)
```
$`b=b_{B,m}`$. For both signs of $`\lambda`$ we have $`\mathsf W\ge0`$ in the relevant region. (For $`\lambda>0`$ the slow time runs backwards; this will not matter.) From now on $`J,\vartheta`$ denote the components with frequencies in $`𝒜\setminus\{s\}`$, and $`g`$ is a parameter.

### 4.3 Linear algebra of the chain

For $`y\inℝ^5`$ let $`E_y`$ be the chain vector $`E_y(5j+c)=B^{-j}y_c`$. Let $`𝒬`$ be the space of chain vectors $`(q(n))_n`$, $`q`$ a polynomial of degree $`\le2`$. Put
```math
y^{(1)}=(-1,3,-3,1,0),\quad y^{(2)}=(0,-1,3,-3,1),\quad V=\mathrm{span}\,\{k_i\},\quad U=\{E_y:\ y\in\,\mathrm{span}(y^{(1)},y^{(2)})\}.
```
Note that $`\mathrm{span}(y^{(1)},y^{(2)})`$ is the orthogonal complement of $`𝒯=\mathrm{span}\,\{(1)_c,(c)_c,(c^2)_c\}`$ in $`ℝ^5`$.

**Lemma 4.1.** *(a) The $`k_i`$ are linearly independent, $`V\perp U`$, and $`V\oplus U`$ is the orthogonal complement of $`𝒬\oplus\{E_y:y\in𝒯\}`$ in the chain space $`ℝ^{5m+5}`$. In particular $`Y_1,Y_2\in V\oplus U`$ and $`E_{(1,1,1,1,1)}\perp V\oplus U`$.*
*(b) $`\kappa^{46}|Q|^2\le\sum_i(k_i\cdot Q)^2\le64(B+1)^2|Q|^2`$ for $`Q\in V`$.*
*(c) For $`X=E_y\in U`$: $`|X|=\sigma_m|y|`$ with $`1\le\sigma_m^2=\sum_{j=0}^mB^{-2j}\le\frac43`$, and $`Y_a\cdot X=\kappa\,y^{(a)}\cdot y`$. The map $`X\mapsto(Y_1\cdot X,Y_2\cdot X)`$ from $`U`$ to $`ℝ^2`$ is bijective, and its inverse has norm $`\le C/\kappa`$.*

*Proof.* (a) With the shift $`(\mathsf Sx)_n=x_{n+1}`$ we have $`[x^ip(x)]\cdot x=(p(\mathsf S)x)_i`$. So $`x\perp V`$ iff $`(\mathsf S-1)^3(B\mathsf S^5-1)x=0`$, a linear recurrence of order $`8`$ on $`5m+5`$ indices, whose solution space has dimension $`8`$. It contains $`𝒬`$ and all $`E_y`$, $`y\inℝ^5`$, because $`B\mathsf S^5E_y=E_y`$; since $`1`$ is not a root of $`Bx^5-1`$, the sum of these spaces is direct and has dimension $`3+5`$. So $`V^\perp=𝒬\oplus\{E_y\}`$, $`\dim V=5m-3`$, and the $`5m-3`$ vectors $`k_i`$ are independent. In particular $`U\subset V^\perp`$. For $`y\perp𝒯`$ we have $`E_y\cdot E_{y'}=\sigma_m^2y\cdot y'=0`$ for $`y'\in𝒯`$, and $`E_y\cdot(q(n))=\sum_jB^{-j}\sum_cy_cq(5j+c)=0`$ for quadratic $`q`$. So $`V\oplus U`$ is orthogonal to $`𝒬\oplus E_{𝒯}`$, and the dimensions add up: $`(5m-3)+2+6=5m+5`$. Finally $`Y_a\perp𝒬`$, and $`Y_a\cdot E_{y'}=\kappa\,y^{(a)}\cdot y'=0`$ for $`y'\in𝒯`$.

(b) The Gram matrix $`\Gamma=(k_i\cdot k_{i'})`$ is an integer positive definite matrix, so $`\det\Gamma\ge1`$. The matrix with rows $`k_i`$ has row and column sums of absolute values $`\le8(B+1)`$, so the eigenvalues of $`\Gamma`$ are $`\le64(B+1)^2`$. The smallest eigenvalue is therefore at least $`(8(B+1))^{-2(5m-4)}\ge(8(B+1))^{-10m}\ge\kappa^{46}`$, since $`\log(8(B+1))/\log B\le4.6`$ for $`B\ge2`$. For $`Q=\sum c_ik_i`$ we have $`\sum(k_i\cdot Q)^2=|\Gamma c|^2`$ and $`|Q|^2=c\cdot\Gamma c`$.

(c) The first claims are immediate. The Gram matrix of $`y^{(1)},y^{(2)}`$ is $`\begin{pmatrix}20&-15\\-15&20\end{pmatrix}`$ with eigenvalues $`5,35`$; so $`\sum_a(y^{(a)}\cdot y)^2\ge5|y|^2`$ on $`\mathrm{span}(y^{(1)},y^{(2)})`$. $`\square`$

### 4.4 Parameters

* $`R=\frac1{16}`$, $`\mathsf E=\frac12R^2`$; $`g=B^{-s/10}=\kappa^{1/10}B^{-(2B+1)/10}`$.
* Given a small $`\varepsilon`$ we choose $`m=2^i`$ with $`m\,\frac{\log B}{80}\le\log\frac1\varepsilon\le m\,\frac{\log B}{40}`$, i.e. $`\kappa^{1/40}\le\varepsilon\le\kappa^{1/80}`$. This is possible because the quotient of the two bounds for $`m`$ is $`2`$; and $`m\to\infty`$ as $`\varepsilon\to0`$.
* $`\mu=g\varepsilon^{14}`$; so $`\kappa^{1/2}\le\mu\le\kappa^{1/4}`$ for $`m\ge m_0`$.
* $`\epsilon_0=b\,\varepsilon^{16}\kappa^8`$ with $`b=\kappa^\beta`$; so $`\kappa^{\beta+9}\le\epsilon_0\le\kappa^{\beta+8}`$.
* $`r_1=\pi/(16(B+1))`$, and $`c_*=\kappa^{D_*}`$, where $`D_*\ge3`$ is an absolute integer times $`B`$, fixed in (4.11).
* $`\beta=\beta_1B`$, where the absolute integer $`\beta_1`$ is so large that $`\beta\ge2D_*+20`$; $`\rho_Q^2=24\,\epsilon_0\sqrt\mu/c_*`$. Then for $`m\ge m_0`$
```math
\epsilon_0\le\kappa^{20},\qquad \rho_Q^2\le\kappa^{20}c_*,\qquad\epsilon_0\sqrt\mu\le\rho_Q^2. \qquad(4.8)
```
* $`\ell=\kappa^{-M_1}`$ with $`M_1=D`$, and $`N_0=\lceil(c_6\kappa\epsilon_0\sqrt\mu)^{-1}\rceil`$, $`\delta_e=\pi/N_0`$; the absolute constant $`c_6`$ and the number $`M_1`$ are fixed in 4.10.

### 4.5 Reduction and truncation

Let $`J^0`$ be equal to $`1`$ at the pendulum frequencies and to $`E_{(1,1,1,1,1)}`$ on the chain, i.e. $`J^0=B^{-j}\in[\kappa,1]`$ at the index $`5j+c`$. Let $`ℍ=V\oplus U\oplusℝk_P`$. By Lemma 4.1 $`J^0\perpℍ`$. In (4.7) $`\vartheta`$ enters only through $`k\cdot\vartheta`$ with $`k\inℍ`$; so $`dJ/d\sigma\inℍ`$, and the affine space $`J^0+ℍ`$ is invariant. Write $`J=J^0+p`$, $`p\inℍ`$, and let $`x`$ be the orthogonal projection of $`\vartheta`$ to $`ℍ`$. Then $`\frac12|J|^2=\frac12|J^0|^2+\frac12|p|^2`$ and
```math
\frac{dx}{d\sigma}=\partial_p\mathsf H,\qquad\frac{dp}{d\sigma}=-\partial_x\mathsf H,\qquad\mathsf H(p,x)=\tfrac12|p|^2-\mathsf W(J^0+p,x)\quad\text{on }ℍ\timesℍ . \qquad(4.9)
```
We use the coordinates
```math
x=Q+X+\tfrac{q}{20}k_P,\quad p=p_V+p_U+\varpi k_P,\qquad Q,p_V\in V,\ X,p_U\in U,\ q,\varpi\inℝ .
```
So $`q=k_P\cdot x`$, $`p\cdot v=p_V\cdot\dot Q+p_U\cdot\dot X+\varpi\dot q`$ for $`v=(\dot Q,\dot X,\dot q)`$, $`|p|^2=|p_V|^2+|p_U|^2+20\varpi^2`$, $`|v|^2=|\dot Q|^2+|\dot X|^2+\dot q^2/20`$. At the pendulum frequencies $`J=(1-\varpi,1+3\varpi,1-3\varpi,1+\varpi)`$, hence $`m_{k_P}(J)=(1-\varpi^2)(1-9\varpi^2)^3`$.

*Truncation.* Let $`\Upsilon\in C^\infty(ℝ,[\frac14,4])`$, $`\Upsilon(r)=r`$ on $`[\frac12,2]`$, with bounded derivatives. In (4.7) we replace $`J_\nu`$ by $`J^0_\nu\Upsilon(J_\nu/J^0_\nu)`$ and keep the names $`\mathsf W,\mathsf H`$. We shall see in 4.11 that the orbit which we construct stays in the region where the truncation has no effect. We write
```math
\mathsf W=\mathsf W_P+\mathsf W_L,\quad \mathsf W_P=\mu\,m_P(\varpi)\Big(1+\epsilon_0\sum_{a}A_a(p)\cos2\psi_a(x)\Big)\sin^2q,\quad \mathsf W_L=\sum_iw_i(p)\sin^2(k_i\cdot Q), \qquad(4.10)
```
where $`m_P=m_{k_P}(J)`$ depends only on $`\varpi`$, $`A_a=\kappa^{-8}m_{Y_a}(J)`$ and $`w_i=g\varepsilon^{16B+14}m_{k_i}(J)`$ depend only on $`p_V+p_U`$, and $`\psi_a=Y_a\cdot(Q+X)`$. For $`m\ge m_0`$ we have the following bounds.

* (W1) $`4^{-8}\le m_P,A_a\le4^8`$, $`|\partial_pA_a|\le C\kappa^{-1}`$, $`|\partial_p^2A_a|\le C\kappa^{-2}`$, $`2\cdot4^8\epsilon_0\le\frac12`$. So $`\frac12 4^{-8}\mu\sin^2q\le\mathsf W_P\le2\cdot4^8\mu\sin^2q`$ and $`\mathsf W\ge0`$.
* (W2) $`\sum_i(w_i+|\partial_pw_i|+|\partial_p^2w_i|)\le\kappa^{1/100}\mu`$. Indeed on the support of $`k_i`$ the numbers $`J^0_\nu`$ differ at most by a factor $`B^2`$, and each derivative costs at most $`C_B/J^0_\nu`$; as $`|k_i|_1\ge24`$, $`m_{k_i}`$ and its derivatives of order $`\le2`$ are bounded by a constant $`C_B`$. So the sum is at most $`5m\,C_B\,g\varepsilon^{46}\le5mC_B\kappa^{32/80}\mu`$.
* (W3) Consequently $`\mathsf W,|\partial_p\mathsf W|,|\partial_p^2\mathsf W|\le C\mu`$, and $`\frac12\le\partial_p^2\mathsf H(\cdot,x)\le\frac32`$ as quadratic forms. Also $`\mathsf W_L\le\mu|Q|^2`$ by Lemma 4.1(b) and (W2), and $`|\partial_x\mathsf W|\le1`$.
* (W4) $`w_i\ge g\varepsilon^{16B+14}(\kappa/4)^{8(B+1)}\ge\kappa^D`$. For $`|Q|\le r_1`$ we have $`|k_i\cdot Q|\le\frac\pi2`$, hence $`\sin^2(k_i\cdot Q)\ge\frac4{\pi^2}(k_i\cdot Q)^2`$, and Lemma 4.1(b) gives
```math
\mathsf W_L(p,x)\ge c_*^2|Q|^2\qquad(|Q|\le r_1) \qquad(4.11)
```
for all $`p`$, if $`D_*`$ is chosen suitably, $`D_*=D`$.

*Values of $`A_a`$ on the circle.* Let $`e\in U`$ be a unit vector, $`Re=E_y`$ with $`\sigma_m|y|=R`$. Then $`J^0+Re`$ has the chain components $`J^0_\nu(1+y_c)`$, $`|y_c|\le\frac1{16}`$. So $`A_a(Re)=\prod_c(1+y_c)^{|y^{(a)}_c|}\in[0.59,1.63]`$, and $`|A_a(Re+p')-A_a(Re)|\le C\kappa^{-1}|p'|`$ for $`p'\in V\oplus U`$. Put
```math
f_e=-\sum_aA_a(Re)\in[-3.26,-1.18].
```

### 4.6 The Jacobi metric

For $`x,v\inℍ`$ let
```math
D_x=\{p\inℍ:\mathsf H(p,x)\le\mathsf E\},\qquadℒ(x,v)=\max_{p\in D_x}p\cdot v.
```
$`D_x`$ is compact and strictly convex by (W3), and contains $`0`$ in its interior. We have
```math
\{|p|\le(R^2+2\inf_{p'}\mathsf W(p',x))^{1/2}\}\subset D_x\subset\{|p|\le2R\},\qquad R|v|\leℒ(x,v)\le2R|v|. \qquad(4.12)
```
For a Lipschitz curve $`\gamma:[t_1,t_2]\toℍ`$ let $`ℒ(\gamma)=\intℒ(\gamma,\dot\gamma)dt`$; it does not depend on the (oriented) parametrization. Let $`d(x,x')`$ be the infimum of $`ℒ(\gamma)`$ over the curves from $`x`$ to $`x'`$. ("Curve" always means Lipschitz curve. $`ℒ`$ and $`d`$ are in general not symmetric.)

**Lemma 4.2.** *(i) For all $`x,x'`$ there is a curve from $`x`$ to $`x'`$ of minimal length. (ii) If a curve which is not constant on any interval is locally minimizing (every interior point has a neighbouring arc around it which is minimal between its end points), then with a suitable parametrization it is smooth and it is the $`x`$-component of a solution $`(p,x)(\sigma)`$ of (4.9) with $`\mathsf H=\mathsf E`$, and $`p\cdot x'=ℒ(x,x')`$.* (Addition of 31 December 2026: the words "which is not constant on any interval" were missing. Without them the statement is false for a curve which stops at a corner. We apply it only to curves parametrized by the arc length, which do not stop.)

*Proof.* This is the Maupertuis–Jacobi principle. $`\partial D_x=\{\mathsf H(\cdot,x)=\mathsf E\}`$ is a smooth hypersurface with positive curvature, depending smoothly on $`x`$, and $`0`$ is an interior point of $`D_x`$. So $`ℒ`$ is a smooth Finsler metric with strongly convex indicatrices, complete by (4.12); this gives (i) and the smoothness in (ii). The geodesics are the projections of the orbits of the dual norm $`ℒ^*(x,p)=\inf\{r>0:p/r\in D_x\}`$ on $`\{ℒ^*=1\}=\{\mathsf H=\mathsf E\}`$. Two Hamiltonians which have the same regular energy surface have the same orbits on it up to parametrization, and here $`\partial_pℒ^*`$ and $`\partial_p\mathsf H`$ are both outer normals of $`D_x`$. $`\square`$

*Excess.* Let $`e\in U`$ be a unit vector. Since $`|Re|=R`$, $`Re\in D_x`$ for all $`x`$ and $`ℒ(x,v)\ge Re\cdot v`$. For a curve $`\gamma`$ from $`x`$ to $`x'`$ let
```math
ℰ_e(\gamma)=ℒ(\gamma)-R\,e\cdot(X(x')-X(x))\ \ge\ 0 .
```
The excess is additive under concatenation. Let $`\Pi_j=\{Q=0,\ q=\pi j\}`$, $`j\inℤ`$. For $`x\in\Pi_j`$ we have $`\mathsf W(\cdot,x)=0`$ and $`ℒ(x,v)=R|v|`$.

For $`Q\in V`$, $`v^\circ\in V\oplus U`$ let $`\varphi_Q(p_\perp)=\frac12|p_\perp|^2-\mathsf W_L(p_\perp,Q)`$ on $`V\oplus U`$ and $`ℒ^\circ(Q,v^\circ)=\max\{p_\perp\cdot v^\circ:\varphi_Q(p_\perp)\le\mathsf E\}`$. As $`\mathsf W_L`$ does not depend on $`\varpi`$, this is $`ℒ(x^\circ,v^\circ)`$ for all $`x^\circ=(Q,X,\pi j)`$.

**Lemma 4.3.** *Let $`m\ge m_0`$, $`x=(Q,X,q)`$, $`v=(v^\circ,\dot q)`$ with $`v^\circ=(\dot Q,\dot X)`$, and let $`e\in U`$ be a unit vector.*

*(a) $`ℒ(x,v)-Re\cdot v\ge c\mu\sin^2q\,|v|`$, and if $`|Q|\le r_1`$, then $`ℒ(x,v)-Re\cdot v\ge c\,c_*^2(|Q|^2+\sin^2q)|v|`$.*

*(b) If $`|Q|+|q-\pi j|\le\delta\le2`$, there are a curve from $`x`$ to $`\Pi_j`$ and a curve from $`\Pi_j`$ to $`x`$ with excess $`ℰ_e\le C\delta^2`$ and with displacement of $`X`$ equal to $`e`$.*

*(c) $`ℒ(x,v)\geℒ^\circ(Q,v^\circ)+c\mu\sin^2q\,|v^\circ|`$.*

*(d) If $`v^\circ\ne0`$, then $`ℒ(x,v)\leℒ^\circ(Q,v^\circ)+C\big(\mu\sin^2q\,|v^\circ|+\dot q^2/|v^\circ|\big)`$.*

*Proof.* (a) By (4.12) $`ℒ(x,v)\ge(R^2+2\inf_p\mathsf W)^{1/2}|v|\ge(R+c\inf_p\mathsf W)|v|`$, and we use (W1), (4.11) and $`c_*^2\le\mu`$.

(b) Take the straight path from $`x`$ to $`(0,X+e,\pi j)`$. On it $`\mathsf W\le C\mu\delta^2`$ by (W1), (W3), and $`|v|^2\le1+2\delta^2`$ for the unit time parametrization. So $`ℒ(x,v)\le(R^2+C\mu\delta^2)^{1/2}|v|\le R+C\delta^2`$, while $`Re\cdot v=R`$. The other curve is the straight path from $`(0,X-e,\pi j)`$ to $`x`$.

(c) Let $`p^\circ`$ be the maximizer for $`ℒ^\circ(Q,v^\circ)`$; $`\varphi_Q(p^\circ)=\mathsf E`$, $`|p^\circ|\le2R`$. Let $`\tau=c'\mu\sin^2q`$ and $`p=(1+\tau)p^\circ`$. Then $`\mathsf H(p,x)=\varphi_Q(p)-\mathsf W_P(p,x)\le\mathsf E+C\tau-\frac124^{-8}\mu\sin^2q\le\mathsf E`$ for a small absolute constant $`c'`$. So $`ℒ(x,v)\ge p\cdot v=(1+\tau)ℒ^\circ(Q,v^\circ)`$, and $`ℒ^\circ(Q,v^\circ)\ge R|v^\circ|`$.

(d) Let $`p=p_\perp+\varpi k_P\in D_x`$. Then $`\varphi_Q(p_\perp)+10\varpi^2\le\mathsf E+C\mu\sin^2q`$. The function $`\varphi_Q`$ is convex, and at the maximizer $`p^\circ`$ we have $`\nabla\varphi_Q(p^\circ)=\frac{|\nabla\varphi_Q(p^\circ)|}{|v^\circ|}v^\circ`$. Here $`|\nabla\varphi_Q(p^\circ)|\le3R`$, and $`\ge R/4`$, because $`\mathsf E\le\varphi_Q(p^\circ)-\varphi_Q(0)\le\nabla\varphi_Q(p^\circ)\cdot p^\circ`$ and $`|p^\circ|\le2R`$. So $`v^\circ\cdot(p_\perp-p^\circ)\le\frac{|v^\circ|}{|\nabla\varphi_Q(p^\circ)|}(\varphi_Q(p_\perp)-\mathsf E)\le C|v^\circ|\mu\sin^2q-c|v^\circ|\varpi^2`$, and
```math
p\cdot v=p_\perp\cdot v^\circ+\varpi\dot q\leℒ^\circ(Q,v^\circ)+C|v^\circ|\mu\sin^2q-c|v^\circ|\varpi^2+\varpi\dot q,
```
which gives (d). $`\square`$

### 4.7 Lower bounds by subsolutions

*The pendulum function.* For $`|f|\le4`$ let $`\varpi_f(q)\ge0`$ be the solution of
```math
10\,\varpi^2=\mu\,m_P(\varpi)(1+\epsilon_0f)\sin^2q,\qquad 0\le\varpi\le\tfrac16 . \qquad(4.13)
```
On $`[0,\frac16]`$ the truncation is inactive and $`m_P(\varpi)=(1-\varpi^2)(1-9\varpi^2)^3`$ is decreasing, so the solution exists and is unique. With the smooth inverse function $`\varrho(z)=z/\sqrt{10}+O(z^3)`$ of $`\varpi\mapsto\sqrt{10}\,\varpi\,m_P(\varpi)^{-1/2}`$ we have $`\varpi_f(q)=\varrho\big(\sqrt{(1+\epsilon_0f)\mu}\,|\sin q|\big)`$. Let
```math
𝒮_f(q)=\int_0^q\varpi_f,\qquad S(f)=\int_0^\pi\varpi_f=2\int_{\pi/2}^\pi\varpi_f .
```
$`𝒮_f`$ is $`C^1`$ and increasing, and for $`m\ge m_0`$
```math
c\sqrt\mu|\sin q|\le\varpi_f(q)\le C\sqrt\mu|\sin q|,\qquad 0.3\,\epsilon_0\sqrt\mu\,(f'-f)\le S(f')-S(f)\le0.35\,\epsilon_0\sqrt\mu\,(f'-f)\quad(f\le f'), \qquad(4.14)
```
because $`\frac{dS}{df}=\int_0^\pi\varrho'(\cdot)\frac{\epsilon_0\sqrt\mu\sin q}{2\sqrt{1+\epsilon_0f}}dq=\frac{\epsilon_0\sqrt\mu}{\sqrt{10}}(1+O(\mu+\epsilon_0))`$.

*The lock function.* $`𝒞(Q)=\frac12c_*\min(|Q|,r_1)^2`$; it is Lipschitz, and $`|\nabla𝒞|\le c_*|Q|1_{|Q|<r_1}\le\kappa^2`$ almost everywhere.

**Lemma 4.4.** *Let $`m\ge m_0`$, let $`e\in U`$ be a unit vector, and let $`\gamma:[t_1,t_2]\toℍ`$ be a curve. Let $`f\in[-4,4]`$ be such that $`f=-4`$, or*
```math
\sum_aA_a(Re)\cos2\psi_a\ge f+10^{-3}\quad\text{along }\gamma .
```
*Then $`ℰ_e(\gamma)\ge|𝒮_f(q(t_2))-𝒮_f(q(t_1))|+|𝒞(Q(t_2))-𝒞(Q(t_1))|`$.*

*Proof.* Let $`\varsigma,\varsigma'\in\{\pm1\}`$ be the signs of the two differences. At a point $`x`$ of $`\gamma`$ with $`|Q|\neq r_1`$ let $`p=Re+\varsigma\varpi_f(q)k_P+\varsigma'\nabla𝒞(Q)`$. The three terms are orthogonal. Since $`|A_a(p)-A_a(Re)|\le C\kappa^{-1}\kappa^2`$, we have $`\sum_aA_a(p)\cos2\psi_a\ge f`$; for $`f=-4`$ this holds because $`A_a(Re)\le1.63`$. By (4.13) and (4.11)
```math
\mathsf W(p,x)\ge\mu m_P(\varpi_f)(1+\epsilon_0f)\sin^2q+c_*^2|Q|^21_{|Q|< r_1}\ge10\varpi_f^2+\tfrac12|\nabla𝒞(Q)|^2,
```
so $`\mathsf H(p,x)\le\frac12R^2=\mathsf E`$, i.e. $`p\in D_x`$. Therefore $`ℒ(\gamma,\dot\gamma)\ge p\cdot\dot\gamma=Re\cdot\dot X+\varsigma\frac d{dt}𝒮_f(q)+\varsigma'\frac d{dt}𝒞(Q)`$ at almost all such times. At almost all times with $`|Q|=r_1`$ we have $`\frac d{dt}|Q|^2=0`$, and the same inequality holds with $`p=Re+\varsigma\varpi_fk_P`$. Integrate. $`\square`$

### 4.8 Upper bounds by test curves

For a point $`g=(Q_0,X_0,\pi(l+\frac12))`$, $`l\inℤ`$, and a unit vector $`e\in U`$ let
```math
S_e^+(g)=\inf\{ℰ_e(\gamma):\gamma\text{ from }g\text{ to }\Pi_{l+1}\},\qquad S^-_e(g)=\inf\{ℰ_e(\gamma):\gamma\text{ from }\Pi_l\text{ to }g\}.
```

**Lemma 4.5.** *Let $`m\ge m_0`$, $`|Q_0|\le\rho_Q`$, $`f^*\in[-4,4]`$ and $`\varrho_*\ge R`$ be such that*
```math
\sum_aA_a(Re)\cos2\psi_a\le f^*-10^{-3}\quad\text{at all points with }|Q|\le|Q_0|,\ X=X_0+\tau e,\ 0\le\tau\le\varrho_*. \qquad(4.15)
```
*Then $`S_e^+(g)\le\frac12S(f^*)+C|Q_0|^2+Ce^{-c\sqrt\mu\varrho_*}`$. The same holds for $`S_e^-(g)`$ if (4.15) holds for $`-\varrho_*\le\tau\le0`$. In particular*
```math
S_e^\pm(g)\le\tfrac12S(4)+C|Q_0|^2 . \qquad(4.16)
```

*Proof.* Let $`q(\sigma)`$, $`\sigma\ge0`$, be the solution of $`q'=20\varpi-\mu m_P'(\varpi)(1+\epsilon_0f^*)\sin^2q`$ with $`\varpi=\varpi_{f^*}(q)`$, $`q(0)=\pi(l+\frac12)`$. As $`m_P'\le0`$ on $`[0,\frac16]`$, $`q'\ge20\varpi_{f^*}(q)\ge c\sqrt\mu|\sin q|`$; so $`q`$ increases to $`\pi(l+1)`$ and $`\pi(l+1)-q(\sigma)\le2e^{-c\sqrt\mu\sigma}`$. Consider the curve
```math
x(\sigma)=\big((1-\sigma)_+Q_0,\ X_0+R\sigma e,\ q(\sigma)\big),\qquad0\le\sigma\le\varrho_*/R .
```
Let $`p^*=Re+\varpi_{f^*}(q)k_P`$, and $`v_0=(0,Re,q')`$. Then $`v_0`$ is the gradient at $`p^*`$ of $`\mathsf H_*(p)=\frac12|p|^2-\mu m_P(\varpi)(1+\epsilon_0f^*)\sin^2q`$, and $`\mathsf H_*(p^*)=\mathsf E`$ by (4.13). We claim
```math
ℒ(x,x')\le p^*\cdot v_0+3|Q_0|^21_{\sigma\le1}. \qquad(4.17)
```
Let $`p\in D_x`$ and $`\mathsf H_1(p)=\frac12|p|^2-\mathsf W_P(p,x)`$. Then $`\mathsf H_1(p)\le\mathsf E+\mathsf W_L(p,x)\le\mathsf E+\mu|Q|^2`$. Moreover
```math
\mathsf H_1-\mathsf H_*=\mu m_P(\varpi)\epsilon_0\Big[f^*-\sum_aA_a(p)\cos2\psi_a(x)\Big]\sin^2q,
```
so by (4.15) $`\mathsf H_1(p^*)=\mathsf E+\Delta`$ with $`\Delta\ge c\mu\epsilon_0\sin^2q`$, and $`\partial_p\mathsf H_1(p^*)=v_0+\zeta`$ with $`|\zeta|\le C\kappa^{-1}\mu\epsilon_0\sin^2q`$. The Hessian of $`\mathsf H_1`$ is $`\ge\frac12`$ by (W1). Hence
```math
v_0\cdot(p-p^*)\le\mathsf H_1(p)-\mathsf H_1(p^*)-\tfrac14|p-p^*|^2+|\zeta||p-p^*|\le\mu|Q|^2-\Delta-\tfrac14|p-p^*|^2+|\zeta||p-p^*| .
```
Since $`p^*\perp V`$, also $`p\cdot Q'\le|Q'||p-p^*|`$. Adding, and using $`(|\zeta|+|Q'|)y-\frac14y^2\le2|\zeta|^2+2|Q'|^2`$, we get $`p\cdot x'\le p^*\cdot v_0+\mu|Q|^2-\Delta+2|\zeta|^2+2|Q'|^2`$. Here $`2|\zeta|^2\le C\kappa^{-2}\mu\epsilon_0\cdot\mu\epsilon_0\sin^2q\le\Delta`$ by (4.8), and $`|Q|,|Q'|\le|Q_0|1_{\sigma\le1}`$. This proves (4.17).

By (4.17) the excess of the curve is at most $`\int\varpi_{f^*}(q)q'd\sigma+3|Q_0|^2\le\frac12S(f^*)+3|Q_0|^2`$. Its end point has $`Q=0`$ and distance $`\le2e^{-c\sqrt\mu\varrho_*/R}`$ from $`\Pi_{l+1}`$, and we use Lemma 4.3(b). For $`S_e^-`$ we use the curve $`\big((1+\sigma)_+Q_0,X_0+R\sigma e,q(\sigma)\big)`$, $`-\varrho_*/R\le\sigma\le0`$, with the same differential equation for $`q`$; now $`q(\sigma)\to\pi l`$ as $`\sigma\to-\infty`$. Finally (4.15) holds for $`f^*=4`$ and all $`\varrho_*`$, because $`2\cdot1.63\le4-10^{-3}`$. $`\square`$

### 4.9 The minimal excess functions

**Lemma 4.6 (confinement).** *Let $`m\ge m_0`$ and let $`C_3`$ be an absolute constant. Let $`\gamma`$ be a curve from $`x_1`$ to $`x_2`$ such that one of the following holds:*

*(A) $`q(x_1)=\pi(l+\frac12)`$, $`|Q(x_1)|\le\rho_Q`$, $`x_2\in\Pi_{l+1}`$ and $`ℰ_e(\gamma)\le\frac12S(4)+C_3\rho_Q^2`$;*

*(A') $`x_1\in\Pi_l`$, $`q(x_2)=\pi(l+\frac12)`$, $`|Q(x_2)|\le\rho_Q`$ and $`ℰ_e(\gamma)\le\frac12S(4)+C_3\rho_Q^2`$;*

*(B) $`q(x_1)=\pi(l+\frac12)`$, $`q(x_2)=\pi(l+\frac32)`$, $`|Q(x_1)|,|Q(x_2)|\le\rho_Q`$ and $`ℰ_e(\gamma)\le S(4)+C_3\rho_Q^2`$.*

*Then along $`\gamma`$ we have $`|Q|\le\kappa^9`$, and $`q`$ stays in the interval between $`q(x_1)`$ and $`q(x_2)`$ enlarged by $`0.1`$ on both sides.*

*Proof.* Let $`x`$ be a point of $`\gamma`$. We apply Lemma 4.4 with $`f=-4`$ to the two arcs of $`\gamma`$ before and after $`x`$. Let $`h=𝒮_{-4}(q(x))`$, $`h_i=𝒮_{-4}(q(x_i))`$; in the cases (A), (A') $`h_2-h_1=\frac12S(-4)`$, in the case (B) $`h_2-h_1=S(-4)`$. We have $`|h-h_1|+|h_2-h|=h_2-h_1+2\mathrm{dist}(h,[h_1,h_2])`$, and $`𝒞(Q(x_i))\le\frac12c_*\rho_Q^2`$. By (4.14) $`S(4)-S(-4)\le2.8\,\epsilon_0\sqrt\mu\le2.8\rho_Q^2`$. So
```math
2\mathrm{dist}(h,[h_1,h_2])+2𝒞(Q(x))\le C\rho_Q^2 .
```
By (4.8) $`\min(|Q(x)|,r_1)^2\le C\rho_Q^2/c_*\le C\kappa^{20}`$, hence $`|Q(x)|\le\kappa^9`$. If $`q(x)`$ were at distance $`>0.1`$ from the interval, then $`\mathrm{dist}(h,[h_1,h_2])\ge c\sqrt\mu\ge c\kappa^{1/4}`$ by (4.14), a contradiction to $`\rho_Q^2\le\kappa^{20}`$. $`\square`$

In particular, under (A) or (B) a point $`x`$ of $`\gamma`$ with $`|\sin q|\le\frac12`$ satisfies $`|q-\pi(l+1)|\le2|\sin q|`$; under (A') $`|q-\pi l|\le2|\sin q|`$.

**Lemma 4.7.** *Let $`m\ge m_0`$. There is $`D`$ such that the following holds for points $`g,g'`$ with $`q(g)=\pi(l+\frac12)`$, $`q(g')=\pi(l+\frac32)`$, $`|Q(g)|,|Q(g')|\le\rho_Q`$.*

*(a) For every $`H\ge\kappa^{-D}`$ there is a curve from $`g`$ to $`\Pi_{l+1}`$ with $`ℰ_e\le S^+_e(g)+\kappa^{-D}/H`$ and with displacement of $`X`$ at most $`H`$. The same holds for $`S_e^-(g)`$ and curves from $`\Pi_l`$ to $`g`$.*

*(b) If $`e,e'\in U`$ are unit vectors and $`|e-e'|\le\kappa^{2D}`$, then $`|S^\pm_e(g)-S^\pm_{e'}(g)|\le2\kappa^{-D}|e-e'|^{1/2}`$.*

*(c) Let $`X(g')-X(g)=\ell'e`$ with $`\frac12\ell\le\ell'\le2\ell`$, $`\ell=\kappa^{-M_1}`$, $`M_1\geq 3D`$. Then*
```math
|d(g,g')-R\ell'-S_e^+(g)-S_e^-(g')|\le\kappa^{-D-1}\ell^{-1/3},
```
*and every curve $`\gamma`$ of minimal length from $`g`$ to $`g'`$ satisfies $`ℰ_e(\gamma)\le S(4)+C_3\rho_Q^2`$ with an absolute constant $`C_3`$, provided that $`M_1`$ is so large that $`\kappa^{-D-1}\ell^{-1/3}\le\rho_Q^2`$.*

*Proof.* (a) Let $`0<\delta'\le\rho_Q^2`$ and let $`\gamma`$ be a curve from $`g`$ to $`\Pi_{l+1}`$ with $`ℰ_e(\gamma)\le S_e^+(g)+\delta'`$. By (4.16) it is of type (A), so Lemma 4.6 applies. Let $`\delta_1\le\frac12`$ and let $`x`$ be the first point on $`\gamma`$ with $`|Q|^2+\sin^2q\le\delta_1^2`$. By Lemma 4.3(a) the arc before $`x`$ has length at most $`ℰ_e(\gamma)/(c\,c_*^2\delta_1^2)\le c_*^{-2}\delta_1^{-2}`$. At $`x`$ we have $`|Q|+|q-\pi(l+1)|\le3\delta_1`$. We replace the rest of $`\gamma`$ by the curve of Lemma 4.3(b). The new curve has excess $`\le S_e^+(g)+\delta'+C\delta_1^2`$ and displacement at most $`c_*^{-2}\delta_1^{-2}+1`$. Take $`\delta_1^2=2c_*^{-2}/H`$ and $`\delta'`$ small.

(b) For the curve $`\gamma`$ of (a) we have $`S^+_{e'}(g)\leℰ_{e'}(\gamma)\leℰ_e(\gamma)+R|e-e'|H\le S_e^+(g)+\kappa^{-D}/H+|e-e'|H`$. Take $`H=|e-e'|^{-1/2}`$ and exchange $`e`$ and $`e'`$.

(c) *Upper bound.* Let $`H=\ell^{1/3}`$. Take the curves of (a) for $`S_e^+(g)`$ and $`S_e^-(g')`$, with end point $`(0,X(g)+\Delta_1,\pi(l+1))`$ and initial point $`(0,X(g')+\Delta_2,\pi(l+1))`$, $`|\Delta_i|\le H`$, and join these points by a straight segment in $`\Pi_{l+1}`$. On $`\Pi_{l+1}`$ the metric is $`R|v|`$. With $`\Delta=\Delta_2-\Delta_1`$ the excess of the segment is $`R\big(|\ell'e+\Delta|-e\cdot(\ell'e+\Delta)\big)\le R|\Delta|^2/\ell'\le H^2/\ell`$. In total $`ℰ_e\le S^+_e(g)+S_e^-(g')+2\kappa^{-D}/H+H^2/\ell`$. With (4.16) we get the bound for $`ℰ_e(\gamma)`$ of a minimal curve.

*Lower bound.* Let $`\gamma`$ be a minimal curve from $`g`$ to $`g'`$. It is of type (B), its length is at least $`\ell'`$, and $`ℰ_e(\gamma)\le1`$. By Lemma 4.3(a) there is a point $`x`$ on $`\gamma`$ with $`|Q|^2+\sin^2q\le\kappa^{-D}/\ell`$, and there $`|Q|+|q-\pi(l+1)|\le3(\kappa^{-D}/\ell)^{1/2}`$. By Lemma 4.3(b) we can go from $`x`$ to $`\Pi_{l+1}`$ and from $`\Pi_{l+1}`$ to $`x`$ with excess $`\le C\kappa^{-D}/\ell`$. So $`S_e^+(g)+S^-_e(g')\leℰ_e(\gamma)+C\kappa^{-D}/\ell`$. $`\square`$

The next lemma is the heart of the matter: the total cost of crossing from $`\Pi_l`$ to $`\Pi_{l+1}`$ depends on the place $`X`$ of the crossing through the coupling, with an amplitude $`\sim\epsilon_0\sqrt\mu`$, although $`X`$ is not constrained. Let
```math
\Theta(X)=\sum_{a=1,2}(1+\cos2\psi_a(0,X)),\qquad𝒳=\{X\in U:\ 2\psi_a(0,X)\in\pi+2\piℤ,\ a=1,2\}=\{\Theta=0\}.
```

**Lemma 4.8.** *There is an absolute constant $`c_4>0`$ such that for $`m\ge m_0`$ the following holds. Let $`X^\circ\in𝒳`$, $`g^\circ=(0,X^\circ,\pi(l+\frac12))`$, and $`g=(Q_0,X_0,\pi(l+\frac12))`$ with $`|Q_0|\le\rho_Q`$ and*
```math
|Q_0|\ge\tfrac12\rho_Q\qquad\text{or}\qquad\Theta(X_0)\ge0.1 .
```
*Then $`S_e^\pm(g)\ge S_e^\pm(g^\circ)+c_4\epsilon_0\sqrt\mu`$ for every unit vector $`e\in U`$.*

*Proof.* We treat $`S^+_e`$; the proof for $`S_e^-`$ is the same with the direction of the curves reversed.

*Upper bound for $`g^\circ`$.* On the ray $`X=X^\circ+\tau e`$, $`Q=0`$, we have $`|2\psi_a-2\psi_a(X^\circ)|=2|Y_a\cdot\tau e|\le2\sqrt{20}\,\kappa\tau`$. So for $`0\le\tau\le\varrho_*:=\kappa^{-1}/500`$ we have $`1+\cos2\psi_a\le2\cdot10^{-4}`$ and $`\sum A_a(Re)\cos2\psi_a\le f_e+10^{-3}`$. Lemma 4.5 with $`f^*=f_e+10^{-2}`$ gives
```math
S^+_e(g^\circ)\le\tfrac12S(f_e+0.01)+Ce^{-c\sqrt\mu/\kappa}. \qquad(4.18)
```

*Case 1: $`|Q_0|\ge\frac12\rho_Q`$.* Lemma 4.4 with $`f=-4`$ gives $`S_e^+(g)\ge\frac12S(-4)+𝒞(Q_0)\ge\frac12S(-4)+\frac18c_*\rho_Q^2=\frac12S(-4)+3\epsilon_0\sqrt\mu`$. By (4.16) $`S^+_e(g^\circ)\le\frac12S(4)\le\frac12S(-4)+1.4\,\epsilon_0\sqrt\mu`$.

*Case 2: $`\Theta(X_0)\ge0.1`$.* Let $`0<\delta'\le\rho_Q^2`$ and let $`\gamma=(y,q)`$, $`y=(Q,X)`$, be a curve from $`g`$ to $`\Pi_{l+1}`$ with $`ℰ_e(\gamma)\le S_e^+(g)+\delta'`$. It is of type (A) in Lemma 4.6. Let $`\Lambda(t)=\int_0^t|\dot y|`$ and $`\mathsf d(t)=|q(t)-\pi(l+1)|\le\frac\pi2+0.1`$, so $`|\sin q|\ge\frac12\mathsf d`$ along $`\gamma`$.

*Claim.* Let $`t_1`$ be a time with $`\mathsf d(t_1)^2\ge\delta'`$, $`\mathsf d(t_1)>0`$, and let $`t_2>t_1`$ be the first time with $`\mathsf d(t_2)=\frac12\mathsf d(t_1)`$. Then $`\Lambda(t_2)-\Lambda(t_1)\le C_5/\mu`$, with an absolute constant $`C_5`$.

Suppose that this is false. Define $`\tilde\gamma`$ as follows. It agrees with $`\gamma`$ up to $`t_1`$. For $`t\ge t_1`$ it has the same component $`y(t)`$, while $`\tilde q`$ is an affine function of $`\Lambda`$ which goes from $`q(t_1)`$ to $`\pi(l+1)`$ while $`\Lambda`$ increases by $`1`$ (note $`C_5/\mu>1`$), and $`\tilde q=\pi(l+1)`$ afterwards. Then $`\tilde\gamma`$ is also a curve from $`g`$ to $`\Pi_{l+1}`$ with the same end point. By Lemma 4.3(d), with $`\delta=\mathsf d(t_1)`$,
```math
\int_{t\ge t_1}ℒ(\tilde\gamma,\dot{\tilde\gamma})\le\int_{t\ge t_1}ℒ^\circ(Q,\dot y)\,dt+C\delta^2 .
```
(At times with $`\dot y=0`$ also $`\dot{\tilde q}=0`$.) On the other hand $`\mathsf d\ge\frac12\delta`$ on $`[t_1,t_2]`$, and Lemma 4.3(c) gives
```math
\int_{t\ge t_1}ℒ(\gamma,\dot\gamma)\ge\int_{t\ge t_1}ℒ^\circ(Q,\dot y)\,dt+c\mu\,\frac{\delta^2}{16}\,\frac{C_5}\mu .
```
So $`ℰ_e(\tilde\gamma)\leℰ_e(\gamma)-(cC_5/16-C)\delta^2\leℰ_e(\gamma)-2\delta^2`$ if $`C_5`$ is large. But $`ℰ_e(\tilde\gamma)\ge S_e^+(g)\geℰ_e(\gamma)-\delta'\geℰ_e(\gamma)-\delta^2`$, a contradiction. This proves the claim.

Let $`n=\lfloor c_8\mu/\kappa\rfloor`$, where $`c_8`$ is a small absolute constant. Applying the claim at most $`n`$ times we find a time $`t^*`$ with
```math
\Lambda(t^*)\le nC_5/\mu\le c_8C_5/\kappa,\qquad\mathsf d(t^*)\le\max(2^{1-n},\sqrt{\delta'}) .
```
For $`t\le t^*`$ we have $`|2Y_a\cdot(X(t)-X_0)|\le2\sqrt{20}\,c_8C_5\le0.005`$ if $`c_8`$ is small, and $`|2Y_a\cdot Q(t)|\le C\kappa^9\le0.001`$ by Lemma 4.6. So $`\sum_a(1+\cos2\psi_a)\ge0.1-0.012`$ and
```math
\sum_aA_a(Re)\cos2\psi_a=f_e+\sum_aA_a(Re)(1+\cos2\psi_a)\ge f_e+0.59\cdot0.088\ge f_e+0.041+10^{-3}\qquad(t\le t^*).
```
Lemma 4.4 on $`[0,t^*]`$ with $`f=f_e+0.04`$, and $`ℰ_e\ge0`$ on the rest, give
```math
ℰ_e(\gamma)\ge𝒮_f(q(t^*))-𝒮_f(\pi(l+\tfrac12))\ge\tfrac12S(f)-C\sqrt\mu\,\mathsf d(t^*)^2 .
```
Let $`\delta'\to0`$: $`S_e^+(g)\ge\frac12S(f_e+0.04)-C\sqrt\mu\,4^{-n}`$. With (4.18) and (4.14)
```math
S_e^+(g)-S_e^+(g^\circ)\ge\tfrac12\cdot0.3\cdot0.03\,\epsilon_0\sqrt\mu-C\sqrt\mu\,4^{-n}-Ce^{-c\sqrt\mu/\kappa}\ge0.004\,\epsilon_0\sqrt\mu .
```
The last step holds for $`m\ge m_0`$, because $`\mu/\kappa\ge\kappa^{-1/2}`$ and $`\sqrt\mu/\kappa\ge\kappa^{-3/4}`$, whereas $`\epsilon_0\sqrt\mu\ge\kappa^{\beta+10}`$: here we use that the pendulum is much faster than the phases $`\psi_a`$. $`\square`$

### 4.10 A chain of crossings

*Directions and gates.* Let $`e_0\in U`$ be a unit vector (fixed in 4.11), $`e_0^\perp\in U`$ a unit vector orthogonal to it, and
```math
e(\alpha)=\cos\alpha\,e_0+\sin\alpha\,e_0^\perp,\qquad\alpha_l=l\delta_e,\ 0\le l\le N_0,\qquad\alpha_{N_0}=\pi .
```
By Lemma 4.1(c) $`𝒳`$ is a translate of a lattice in $`U`$, and every point of $`U`$ has distance $`\le C/\kappa`$ from $`𝒳`$. Choose $`X^\circ_0\in𝒳`$, let $`\hat X_0=X_0^\circ`$, $`\hat X_{l+1}=\hat X_l+\ell e(\alpha_l)`$, and let $`X_l^\circ\in𝒳`$ with $`|X_l^\circ-\hat X_l|\le C/\kappa`$. Let $`g_l^\circ=(0,X_l^\circ,\pi(l+\frac12))`$, $`0\le l\le N_0`$, and
```math
G_l=\big\{(Q,X,\pi(l+\tfrac12)):\ |Q|\le\rho_Q,\ |2Y_a\cdot(X-X_l^\circ)|\le1\ (a=1,2)\big\},\quad1\le l\le N_0-1;\qquad G_0=\{g_0^\circ\},\ G_{N_0}=\{g_{N_0}^\circ\}.
```
For $`g_l\in G_l`$ we have $`|X(g_l)-X_l^\circ|\le C/\kappa`$ by Lemma 4.1(c). So, if $`\kappa\ell`$ is large,
```math
X(g_{l+1})-X(g_l)=\ell_le_l,\quad\ell_l\in[\tfrac12\ell,2\ell],\quad|e_l-e(\alpha_l)|\le\frac C{\kappa\ell},\qquad|e_l-e_{l-1}|\le\delta_e+\frac C{\kappa\ell}. \qquad(4.19)
```
Let $`(g_l)`$ be a minimum of the continuous function $`𝒜(g_1,\dots,g_{N_0-1})=\sum_{l=0}^{N_0-1}d(g_l,g_{l+1})`$ on the compact set $`\prod G_l`$, with $`g_0=g_0^\circ`$, $`g_{N_0}=g_{N_0}^\circ`$, and let $`\gamma_l`$ be a curve of minimal length from $`g_l`$ to $`g_{l+1}`$.

**Step 1: the minimum is attained in the interior.** *For $`1\le l\le N_0-1`$ we have $`|Q(g_l)|<\frac12\rho_Q`$ and $`\Theta(X(g_l))<0.1`$; in particular $`|2Y_a\cdot(X(g_l)-X^\circ_l)|<\frac12`$.*

Suppose that this fails for some $`l`$. We replace $`g_l`$ by $`g_l^\circ`$. By Lemma 4.7(c) and (b), and since the directions $`e_{l-1},e_l`$ change by at most $`C/(\kappa\ell)`$, the sum $`𝒜`$ decreases by at least
```math
\big[S_{e_{l-1}}^-(g_l)-S_{e_{l-1}}^-(g_l^\circ)\big]+\big[S_{e_l}^+(g_l)-S_{e_l}^+(g_l^\circ)\big]-R\,|\Delta𝔩|-\mathrm{err},\qquad\mathrm{err}\le C\kappa^{-D-1}\ell^{-1/3}+C\kappa^{-D}(\kappa\ell)^{-1/2},
```
where $`\Delta𝔩`$ is the difference of the values of $`𝔩(X)=|X-X(g_{l-1})|+|X(g_{l+1})-X|`$ at $`X(g_l)`$ and $`X_l^\circ`$. The gradient of $`𝔩`$ on the segment between these points is a difference of two unit vectors as in (4.19), so $`|\Delta𝔩|\le(\delta_e+\frac C{\kappa\ell})\frac C\kappa\le C'c_6\epsilon_0\sqrt\mu+\frac{C'}{\kappa^2\ell}`$. By Lemma 4.8 the two brackets are $`\ge c_4\epsilon_0\sqrt\mu`$ each. We choose the absolute constant $`c_6`$ such that $`RC'c_6\le\frac12c_4`$, and then $`M_1=D`$ so large that all terms with negative powers of $`\ell`$ together are $`\le\frac12c_4\epsilon_0\sqrt\mu`$ and at the same time the conditions of Lemma 4.7(c) and (4.19) hold; this is possible because $`\epsilon_0\sqrt\mu,\rho_Q^2\ge\kappa^{\beta+10}`$. Then $`𝒜`$ decreases, a contradiction. For the last claim, $`\varphi_a=2Y_a\cdot(X(g_l)-X_l^\circ)\in[-1,1]`$ satisfies $`1-\cos\varphi_a\le\Theta(X(g_l))<0.1`$, so $`|\varphi_a|<\frac12`$.

**Step 2: crossing points.** *Let $`1\le l\le N_0-1`$. All points of $`\gamma_{l-1}`$ and of $`\gamma_l`$ with $`q=\pi(l+\frac12)`$ are in the relative interior of $`G_l`$.*

Let $`g'`$ be such a point on $`\gamma_l`$ (for $`\gamma_{l-1}`$ the argument is symmetric). Let $`\gamma'`$ be the arc of $`\gamma_l`$ from $`g_l`$ to $`g'`$. By Lemma 4.7(c) $`ℰ_{e_l}(\gamma_l)\le S(4)+C_3\rho_Q^2`$, and by Lemma 4.4 the excess of the arc from $`g'`$ to $`g_{l+1}`$ is at least $`S(-4)`$. So $`ℰ_{e_l}(\gamma')\le2.8\,\epsilon_0\sqrt\mu+C_3\rho_Q^2\le C\rho_Q^2`$. By Lemma 4.4, applied to the parts of $`\gamma'`$, $`|𝒮_{-4}(q)-𝒮_{-4}(\pi(l+\frac12))|\le C\rho_Q^2`$ along $`\gamma'`$. By (4.14) and $`\rho_Q^2\le\kappa^{20}`$ this implies $`|q-\pi(l+\frac12)|\le0.1`$ along $`\gamma'`$, so $`\sin^2q\ge\frac12`$. Now Lemma 4.3(a) shows that the length of $`\gamma'`$ is at most $`C\rho_Q^2/\mu\le\frac14\rho_Q`$, since $`\rho_Q\le\kappa^{10}`$, $`\mu\ge\kappa^{1/2}`$. With Step 1 we get $`|Q(g')|<\rho_Q`$ and $`|2Y_a\cdot(X(g')-X_l^\circ)|<\frac12+C\kappa<1`$.

**Step 3: the concatenation is an orbit.** Let $`1\le l\le N_0-1`$ and let $`\hat\gamma`$ be the concatenation of $`\gamma_{l-1}`$ and $`\gamma_l`$. Let $`\gamma'`$ be a curve from $`g_{l-1}`$ to $`g_{l+1}`$ which is uniformly close to $`\hat\gamma`$. As $`q(g_{l-1})<\pi(l+\frac12)<q(g_{l+1})`$, there is a point $`g''`$ on $`\gamma'`$ with $`q(g'')=\pi(l+\frac12)`$. By Step 2 and compactness $`g''\in G_l`$ if $`\gamma'`$ is close enough to $`\hat\gamma`$. Hence
```math
ℒ(\gamma')\ge d(g_{l-1},g'')+d(g'',g_{l+1})\ge d(g_{l-1},g_l)+d(g_l,g_{l+1})=ℒ(\hat\gamma),
```
because $`(g_l)`$ is a minimum of $`𝒜`$. So $`\hat\gamma`$ is minimal among all nearby curves with the same end points, in particular it is minimal between any two of its points which are close to each other. Therefore the concatenation $`\Gamma`$ of $`\gamma_0,\dots,\gamma_{N_0-1}`$ is locally minimizing. By Lemma 4.2, $`\Gamma`$ is the $`x`$-component of a solution $`(p(\sigma),x(\sigma))`$, $`0\le\sigma\le\sigma_1`$, of the truncated system (4.9) with $`\mathsf H=\mathsf E`$.

### 4.11 Conclusion

*Bounds along the orbit.* Let $`0\le l\le N_0-1`$ and consider the arc $`\gamma_l`$ of $`\Gamma`$. Let $`\hat p=Re_l+\varpi_{-4}(q)k_P`$; by the proof of Lemma 4.4 $`\hat p\in D_x`$, i.e. $`\mathsf H(\hat p,x)\le\mathsf E=\mathsf H(p,x)`$. Since $`x'=\partial_p\mathsf H(p,x)`$ and the Hessian of $`\mathsf H(\cdot,x)`$ is $`\ge\frac12`$, we have $`(p-\hat p)\cdot x'\ge\frac14|p-\hat p|^2`$. As $`p\cdot x'=ℒ(x,x')`$, integration over $`\gamma_l`$ gives, with Lemma 4.7(c) and (4.14),
```math
\frac14\int_{\gamma_l}|p-\hat p|^2d\sigma\leℒ(\gamma_l)-Re_l\cdot\big(X(g_{l+1})-X(g_l)\big)-S(-4)=ℰ_{e_l}(\gamma_l)-S(-4)\le C\rho_Q^2\le C\kappa^{20}.
```
The function $`\mathsf h=(|p_V|^2+|p_U-Re_l|^2)^{1/2}\le|p-\hat p|`$ is $`\le1`$ and has Lipschitz constant $`\le1`$ in $`\sigma`$, because $`|\partial_x\mathsf W|\le1`$. The $`\sigma`$-length of $`\gamma_l`$ is at least $`1`$, since $`|x'|\le1`$ and the length of $`\gamma_l`$ is at least $`\frac12\ell`$. Hence $`(\max\mathsf h)^3\le C\int\mathsf h^2\le C\kappa^{20}`$, and so
```math
|p_V|\le\kappa^6,\qquad|p_U-Re_l|\le\kappa^6\qquad\text{on }\gamma_l. \qquad(4.20)
```
From $`\mathsf H=\mathsf E`$ we get $`10\varpi^2=\frac12R^2-\frac12|p_U|^2-\frac12|p_V|^2+\mathsf W\le C\kappa^6+C\mu`$, so $`|\varpi|\le C\sqrt\mu\le0.1`$.

*The truncation is inactive.* On $`\gamma_l`$ the chain components of $`J=J^0+p`$ are $`J^0_\nu(1+y_c)+O(\kappa^6)`$ with $`|y_c|\le\frac1{16}`$ and $`J_\nu^0\ge\kappa`$, and the pendulum components are in $`[0.7,1.3]`$. So $`J_\nu/J_\nu^0\in[\frac12,2]`$ along the whole orbit, and $`(p,x)`$ is a solution of the original system (4.9). Adding the constants and solving the trivial equations for the remaining angles, we obtain a solution of (4.6), i.e. a solution $`w`$ of the system with Hamiltonian $`\Lambda+Z_4+P`$, with $`|w_\nu|^2=\varepsilon^2J_\nu`$ for $`\nu\in𝒜\setminus\{s\}`$, $`|w_s|^2=\varepsilon^2g`$, and $`w_\nu=0`$ otherwise.

*Change of the action of the mode $`4`$.* The frequency $`4=2n+2`$ belongs to $`n=1`$, i.e. $`j=0`$, $`c=1`$. Let $`y^*`$ be the orthogonal projection of $`(0,1,0,0,0)`$ to $`\mathrm{span}(y^{(1)},y^{(2)})=𝒯^\perp`$. With the orthonormal polynomials $`\frac1{\sqrt5},\frac{c-2}{\sqrt{10}},\frac{(c-2)^2-2}{\sqrt{14}}`$ on $`\{0,\dots,4\}`$ we get $`|y^*|^2=1-\frac15-\frac1{10}-\frac1{14}=\frac{22}{35}`$, and $`y^*_1=|y^*|^2`$. We choose $`e_0=E_y`$ with $`y=y^*/(\sigma_m|y^*|)`$, a unit vector; then $`y_1=|y^*|/\sigma_m\ge(\frac{22}{35}\cdot\frac34)^{1/2}\ge0.68`$. By (4.20) and (4.19), $`p_U=Re_0+O(\kappa^6+\frac1{\kappa\ell})`$ at $`\sigma=0`$ and $`p_U=Re(\pi-\delta_e)+O(\kappa^6+\frac1{\kappa\ell})=-Re_0+O(\kappa)`$ at $`\sigma=\sigma_1`$. Therefore
```math
J_4(0)-J_4(\sigma_1)\ge2R\cdot0.68-O(\kappa)\ge0.08 .
```

*Time.* By convexity $`\mathsf E\le\mathsf H(p,x)-\mathsf H(0,x)\le x'\cdot p`$ and $`|p|\le2R`$, so $`|x'|\ge R/4`$. The length of $`\gamma_l`$ is at most $`ℒ(\gamma_l)/R\le(R\ell_l+1)/R\le3\ell`$. So $`\sigma_1\le12N_0\ell/R\le\kappa^{-(\beta+M_1+13)}`$, where we used $`N_0\le2(c_6\kappa\epsilon_0\sqrt\mu)^{-1}\le\kappa^{-\beta-12}`$. As $`\varepsilon\le\kappa^{1/80}`$, i.e. $`\kappa^{-1}\le\varepsilon^{-80}`$, the corresponding time is
```math
T=\frac{\sigma_1}{|\lambda|\varepsilon^2}\le\varepsilon^{-M},\qquad M=80(\beta+M_1+13)+3 .
```
$`\beta`$ and $`M_1`$ are bounded by an absolute constant times $`B\le e^{20a}+2`$, so $`M\le C_1e^{20a}`$.

*Data.* Let $`w(0)`$ be the state of the orbit at $`\sigma=0`$ if $`\lambda<0`$ and at $`\sigma=\sigma_1`$ if $`\lambda>0`$; recall $`\sigma=-\lambda\varepsilon^2t+`$const. In both cases $`J_\nu\le2J_\nu^0`$. For the chain frequencies $`\nu=10j+2c+2\le10j+10`$ we have $`J_\nu^0=B^{-j}\le B\cdot B^{-\nu/10}`$; for $`\nu\le7`$, $`J_\nu^0=1\le B\cdot B^{-\nu/10}`$; and $`J_s=g=B^{-s/10}`$. Since $`B^{-\nu/20}=e^{-a'\nu}`$, we have $`|w_\nu(0)|\le2\sqrt B\,\varepsilon e^{-a'\nu}`$ and $`|w(0)|_a=\sum|w_\nu(0)|e^{a|\nu|}\le C(a)\varepsilon`$, because $`a<a'`$. Let $`u=\Phi(w)`$; this is a solution for the Hamiltonian $`H_\lambda+F`$, since $`w(t)`$ stays in a ball of radius $`C(a)\varepsilon`$ of $`H^1`$. $`\Phi`$ is the time one map of $`\chi\in𝒫_2`$, and by (1.1) $`|X_\chi(w)|_a\le C|w|_a^3`$; so $`|u(0)|_a\le2C(a)\varepsilon`$. Finally $`\big||u_4|^2-|w_4|^2\big|\le C(a)\varepsilon^4`$ at the times $`0`$ and $`T`$, and $`\big||w_4(T)|^2-|w_4(0)|^2\big|\ge0.08\,\varepsilon^2`$. This gives (0.5) for all $`\varepsilon\le\varepsilon_0(a)`$, and Theorem 3 is proved. $`\square`$

### 4.12 Consequence for the abstract framework of Pöschel and Bambusi

Pöschel derives his theorem from a statement on abstract Hamiltonians
```math
ℋ=\tfrac1\epsilon\langle\alpha,I\rangle+\tfrac12\langle AI,I\rangle+\epsilon\,ℱ(z,\epsilon)+S(z,\epsilon)
```
on a space of sequences $`z=(z_k)_{k\ge1}`$ with norm $`\sum k^{2p}|z_k|^2`$ (his "Assumptions A and B": $`\alpha_k\sim k^2`$, $`T_0\alpha\in2\piℤ^\infty`$, $`A`$ diagonal and positive definite with respect to $`|I|_q`$, $`X_{ℱ}`$ real analytic and uniformly bounded on a ball, $`S`$ an integral which commutes with each constituent of $`ℋ`$). His Lemma 3.4 gives exponentially long stability for the data with $`\|z-\pi_Kz\|_q\le\epsilon^{1/4}`$, $`|K|=n`$ fixed.

**Corollary 4.9.** *In this framework stability over all power times fails for general analytic data: take $`p=1`$, $`q=0`$, $`\alpha_k=k^2`$, $`A=-\lambda\,\mathrm{Id}`$ with $`\lambda<0`$, $`S=\lambda(\sum I_k)^2`$ and $`\epsilonℱ(z,\epsilon)=\epsilon^{-2}P(\sqrt\epsilon z)`$ with $`P`$ from (4.3). Then Assumptions A and B hold, $`X_{ℱ}=O(\epsilon^6)`$, and for every $`a>0`$ there are $`M,C`$ such that for all small $`\epsilon`$ there is a solution with $`|z_k(0)|\le Ce^{-ak}`$ and $`|I_4(T)-I_4(0)|\ge0.08`$ for some $`0<T\le\epsilon^{-M}`$.*

This is what was proved in 4.2–4.11 (all modes in $`𝒜`$ are $`\ge1`$, $`P`$ is gauge invariant and has degree $`\ge18`$); the map $`\Phi`$ is not needed here. (Pöschel's actions are $`\frac12|z_k|^2`$; this only changes constants.)
