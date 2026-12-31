# Part 6, second file: orbits along a network of lines (Section 34)

*This is the second of two files which are one text, Part 6 of the note. The first file, [`NOTE-PART-6.md`](NOTE-PART-6.md), contains the introduction, the results (Section 33), and Sections 35 to 38: the functional, the proofs of Theorems 12 and 13, what is settled and what is open, credits, delicate steps, and the references. Section 34 can be read alone. It is audited in `AUDIT-PART-6-A.md`; see the beginning of the first file. Text of 31 December 2026, written by an AI agent (Grok Bot using Grok Build). The text is not refereed, and no human has checked it.*

## 34. Orbits along a network of lines

This section treats an abstract Hamiltonian system on $`ℝ^n\timesℝ^n`$. All constants are absolute; in particular they do not depend on the dimension $`n`$.

### 34.1 Hypotheses and statement

Let $`m\ge1`$ be an integer, $`K=m+2`$ and $`n=2m+3`$. We write the points of $`ℝ^n`$ as $`X=(d_0,\dots,d_m,y_0,\dots,y_{m+1})`$ and accordingly $`P=(P_{d_0},\dots,P_{d_m},P_{y_0},\dots,P_{y_{m+1}})`$. Consider the linear forms
```math
e_j=d_j-2d_{j+1}\ (0\le j< m),\quad e_m=y_{m+1},\qquad A_j=y_{j+1}-y_j,\quad B_j=y_{j+1}+y_j-d_j\ (0\le j\le m)\qquad(34.1)
```
and a Hamiltonian
```math
𝖧(P,X)=𝗁(P)-V(P,X),\qquad V=\sum_{j=0}^mU_j(P)(1-\cos e_j)+\sum_{j=0}^mW_j(P)(1-\cos A_j)(1-\cos B_j)\qquad(34.2)
```
with smooth functions $`𝗁,U_j,W_j`$ on $`ℝ^n`$. Let $`0<𝗐\le𝗎`$ and $`\Lambda\ge1`$ be numbers with

* (A1) $`𝗎\le U_j\le\Lambda𝗎`$ and $`𝗐\le W_j\le\Lambda𝗐`$ on $`ℝ^n`$, $`0\le j\le m`$;
* (A2) $`|𝖧-\frac12|P|^2|\le\frac1{100}`$, $`|\partial_P𝖧-P|\le\frac1{100}`$, $`|\partial_P^2𝖧-\mathrm{Id}|\le\frac1{100}`$ (operator norm) for all $`(P,X)`$;
* (A3) $`|\partial_PV|^2\le10^{-4}V`$ for all $`(P,X)`$;
* (A4) $`r_e:=(𝗐/𝗎)^{1/4}\le\frac1{20K}`$, $`K\Lambda𝗎\le10^{-3}`$, $`K\Lambda\sqrt{𝗐}\le10^{-8}`$, and $`2^{-m}\le c_*K^{-15}\Lambda^{-2}\sqrt{𝗐}`$.

Here $`c_*=10^{-9}c_1c_2^2`$ with $`c_1=160^{-4}`$, $`c_2=10^{-4}c_1`$. Since $`V(P,0)=0`$, (A2) contains the corresponding inequalities for $`𝗁`$. (A4) can hold only for $`m\ge303`$. For such $`m`$ the hypotheses are consistent, for example $`𝗁=\frac12|P|^2`$, $`\Lambda=1`$, constant $`U_j=𝗎`$, $`W_j=𝗐`$ with $`\sqrt{𝗐}=2^{-m}K^{15}/c_*`$ and $`𝗎=(20K)^4𝗐`$.

*Directions.* For $`x\in[0,\frac12]`$ let $`\theta_0(x)=x`$ and $`\theta_{j+1}(x)=\min(\theta_j(x),2^{-j}-\theta_j(x))`$. By induction $`0\le\theta_j\le2^{-j}`$, $`\theta_{j+1}\le2^{-j-1}`$, and each $`\theta_j`$ is a $`1`$-Lipschitz function of $`x`$ which maps $`2^{-m}ℤ\cap[0,\frac12]`$ to $`2^{-m}ℤ`$ if $`j\le m+1`$. If $`x\in2^{-m}ℤ`$, then $`\theta_m(x)\in\{0,2^{-m}\}`$ and hence $`\theta_{m+1}(x)=0`$. Let $`N=2^{m-1}`$, $`x_i=i2^{-m}`$ for $`0\le i\le N`$, and let $`v_i\inℝ^n`$ be the vector with
```math
d_j(v_i)=2^{-j}\ (0\le j\le m),\qquad y_j(v_i)=\theta_j(x_i)\ (0\le j\le m+1).
```

* (D1) $`e_j(v_i)=0`$ for $`0\le j\le m`$. For every $`j`$ one of the numbers $`A_j(v_i)=\theta_{j+1}-\theta_j`$, $`B_j(v_i)=\theta_{j+1}+\theta_j-2^{-j}`$ is zero, by the definition of $`\theta_{j+1}`$. Let $`\varsigma_{i,j}\in\{A_j,B_j\}`$ be a form with $`\varsigma_{i,j}(v_i)=0`$ and $`\varsigma'_{i,j}`$ the other one. (If $`\theta_j(x_i)=2^{-j-1}`$, both $`A_j`$ and $`B_j`$ vanish at $`v_i`$, and $`\varsigma_{i,j}`$ is not unique; either choice works.)
* (D2) $`2^mv_i\inℤ^n`$, $`d_0(v_i)=1`$, and $`1\le|v_i|\le1.385`$, since $`|v_i|^2\le\sum_{j\ge0}4^{-j}+\frac14+\sum_{j\ge1}4^{-j}=\frac{23}{12}`$.
* (D3) $`|v_i-v_{i-1}|\le K^{1/2}2^{-m}`$, because $`\theta_j`$ is $`1`$-Lipschitz and $`\theta_{m+1}(x_i)=0`$.

Let $`\hat n_i=v_i/|v_i|`$, and let $`P_i`$ be the point of the set $`\{𝗁\le\frac12\}`$ at which $`P\cdot v_i`$ is maximal. This set is compact and strictly convex by (A2), so $`P_i`$ is unique, $`𝗁(P_i)=\frac12`$ and $`\nabla𝗁(P_i)=\mu_iv_i`$ with $`\mu_i>0`$.

**Proposition 34.1.** *Assume (A1)–(A4). There are numbers $`0=\tau_0<\tau_1<\dots<\tau_{N+1}=\sigma_1\le4\pi4^m`$ and a solution $`(P,X):[0,\sigma_1]\toℝ^n\timesℝ^n`$ of*
```math
P'=-\partial_X𝖧(P,X),\qquad X'=\partial_P𝖧(P,X)\qquad(34.3)
```
*with $`𝖧=\frac12`$ and*
```math
|P(\sigma)-P_i|\le\delta_*:=13\,(K\Lambda\sqrt{𝗐})^{1/3}\qquad\text{for }\tau_i\le\sigma\le\tau_{i+1},\ 0\le i\le N .\qquad(34.4)
```

The rest of the section is the proof. By (A4) $`\delta_*\le0.029`$.

*Lattice points.* Let $`g_0=0`$ and $`g_{i+1}=g_i+2\pi2^mv_i`$ for $`0\le i\le N`$. By (D2) $`g_i\in2\piℤ^n`$, so all forms (34.1) have values in $`2\piℤ`$ at $`g_i`$. With $`z(X):=d_0`$ we have $`z(g_{i+1})-z(g_i)=2\pi2^m`$.

### 34.2 The metric

Let $`𝒟_X=\{P\inℝ^n:𝖧(P,X)\le\frac12\}`$ and $`ℒ(X,v)=\max_{P\in𝒟_X}P\cdot v`$. By (A2) $`𝒟_X`$ is compact and strictly convex, its boundary $`\{𝖧(\cdot,X)=\frac12\}`$ is smooth with positive curvature and lies in $`\{0.98\le|P|^2\le1.02\}`$, and therefore
```math
0.98\,|v|\leℒ(X,v)\le1.02\,|v| .\qquad(34.5)
```
"Curve" means Lipschitz curve. For a curve $`\gamma`$ let $`|\gamma|`$ be its Euclidean length and $`ℒ(\gamma)=\intℒ(\gamma,\dot\gamma)dt`$, which does not depend on the oriented parametrization. Let $`𝖽(X,X')`$ be the infimum of $`ℒ(\gamma)`$ over all curves from $`X`$ to $`X'`$.

**Lemma 34.2.** *(i) For all $`X,X'`$ there is a curve $`\gamma`$ from $`X`$ to $`X'`$ with $`ℒ(\gamma)=𝖽(X,X')`$ ("minimal curve"). (ii) If a curve which is not constant on any interval is locally minimizing (every interior point has a neighbouring arc around it which is minimal between its end points), then with a suitable parametrization it is smooth and it is the $`X`$-component of a solution $`(P,X)(\sigma)`$ of (34.3) with $`𝖧=\frac12`$; here $`P(\sigma)`$ is the point of $`𝒟_{X}`$ at which $`P\cdot X'`$ is maximal, so $`P\cdot X'=ℒ(X,X')`$.* (Addition of 31 December 2026: the words "which is not constant on any interval" were missing. Without them the statement is false for a curve which stops at a corner. We apply it only to curves parametrized by the arc length, which do not stop.)

*Outline of the proof.* This is the Maupertuis–Jacobi principle. The hypersurface $`\partial𝒟_X`$ is smooth with positive curvature and depends smoothly on $`X`$, and $`0`$ is an interior point of $`𝒟_X`$. So $`ℒ`$ is a smooth Finsler metric with strongly convex indicatrices, and it is complete by (34.5). This gives (i) and the smoothness in (ii). The geodesics are the projections of the orbits of the dual norm $`ℒ^*(X,P)=\inf\{\tau>0:P/\tau\in𝒟_X\}`$ on $`\{ℒ^*=1\}=\{𝖧=\frac12\}`$. Two Hamiltonians which have the same regular energy surface have the same orbits on it up to parametrization, and $`\partial_Pℒ^*`$ and $`\partial_P𝖧`$ are both outer normals of $`𝒟_X`$. A complete proof, which uses no theorem about Finsler metrics, is in 34.7.

*The points $`P_i`$.* As $`|P_i|^2\in[0.98,1.02]`$, the number $`a_i:=|\nabla𝗁(P_i)|=\mu_i|v_i|`$ is in $`[0.979,1.02]`$, and $`0.70\le\mu_i\le1.02`$ by (D2). Moreover
```math
|P_i-P_{i-1}|\le1.05\,K^{1/2}2^{-m}\qquad(1\le i\le N).\qquad(34.6)
```
Indeed, let $`\Delta=P_i-P_{i-1}`$. By (A2) $`0=𝗁(P_i)-𝗁(P_{i-1})\ge a_{i-1}\hat n_{i-1}\cdot\Delta+0.495|\Delta|^2`$ and $`0=𝗁(P_{i-1})-𝗁(P_i)\ge-a_i\hat n_i\cdot\Delta+0.495|\Delta|^2`$. Hence $`(\hat n_i-\hat n_{i-1})\cdot\Delta\ge\frac{0.99}{1.02}|\Delta|^2`$, and $`|\Delta|\le1.04\,|\hat n_i-\hat n_{i-1}|\le1.04\,|v_i-v_{i-1}|`$, since $`v\mapsto v/|v|`$ is $`1`$-Lipschitz on $`\{|v|\ge1\}`$.

Let $`G_i(X)=V(P_i,X)`$. By (A1), (A4) and $`(1-\cos A)(1-\cos B)\le4`$
```math
𝗎\sum_{j=0}^m(1-\cos e_j)+𝗐\sum_{j=0}^m(1-\cos A_j)(1-\cos B_j)\ \le\ G_i\ \le\ 6K\Lambda𝗎\ \le\ 0.006 .\qquad(34.7)
```

**Lemma 34.3.** *Let $`v`$ be a unit vector, $`\phi\in[0,\pi]`$ the angle between $`v`$ and $`v_i`$, and $`G=G_i(X)`$.*

*(a) $`ℒ(X,v)\ge P_i\cdot v+\frac1{50}\big[(1-\cos\phi)+G\big]`$.*

*(b) If $`\cos\phi\ge\frac12`$, then $`ℒ(X,v)\le P_i\cdot v+2\big[\sin^2\phi+G\big]`$.*

*Proof.* Let $`a=a_i`$, $`\hat n=\hat n_i`$. By (A3) the function $`\sqrt V`$ has the Lipschitz constant $`0.005`$ with respect to $`P`$. So for all $`\beta\inℝ^n`$
```math
0.995\,G-0.005|\beta|^2\le V(P_i+\beta,X)\le1.01\,G+0.003|\beta|^2 .\qquad(34.8)
```
(For the first inequality: $`V(P_i+\beta,X)\ge G-0.01\sqrt G|\beta|`$. For the second one: $`(\sqrt G+0.005|\beta|)^2\le1.01G+101\cdot0.005^2|\beta|^2`$.)

(a) Let $`\chi=1-\cos\phi\in[0,2]`$, $`Y=0.99G+0.07\chi`$, $`\tau=0.8Y`$ and $`\beta=\frac1{10}(v-\hat n)+\tau\hat n`$. By (34.7) $`Y\le0.146`$ and $`\tau\le0.117`$. We have $`\hat n\cdot\beta=-\frac\chi{10}+\tau`$ and, since $`|v-\hat n|^2=2\chi`$ and $`\hat n\cdot(v-\hat n)=-\chi\le0`$, $`|\beta|^2\le\frac\chi{50}+\tau^2`$. By (A2) and (34.8)
```math
𝖧(P_i+\beta,X)\le\tfrac12+a\,\hat n\cdot\beta+0.505|\beta|^2-0.995G+0.005|\beta|^2\le\tfrac12-0.0979\chi+1.02\tau+0.51\big(\tfrac\chi{50}+\tau^2\big)-0.995G .
```
Here $`1.02\tau+0.51\tau^2\le1.25\tau=Y`$, so the right side is $`\le\frac12-0.0877\chi+0.07\chi+0.99G-0.995G\le\frac12`$. Hence $`P_i+\beta\in𝒟_X`$ and $`ℒ(X,v)\ge P_i\cdot v+\beta\cdot v`$. Finally
```math
\beta\cdot v=\tfrac\chi{10}+\tau(1-\chi)\ge\tfrac\chi{10}+0.792G+0.056\chi-(0.792\cdot0.006+0.056\cdot2)\chi\ge0.79G+0.039\chi .
```

(b) Let $`P=P_i+\beta\in𝒟_X`$. By (A2) and (34.8) $`\frac12\ge𝖧(P,X)\ge\frac12+a\,\hat n\cdot\beta+0.495|\beta|^2-1.01G-0.003|\beta|^2`$, i.e. $`a\,\hat n\cdot\beta\le1.01G-0.492|\beta|^2`$. Write $`v=\cos\phi\,\hat n+\sin\phi\,\hat n'`$ with a unit vector $`\hat n'\perp\hat n`$. As $`\frac12\le\cos\phi\le1`$ and $`0.979\le a\le1.02`$,
```math
\beta\cdot v\le\frac{\cos\phi}a\big(1.01G-0.492|\beta|^2\big)+\sin\phi\,|\beta|\le1.04G-0.24|\beta|^2+\sin\phi|\beta|\le1.04G+1.05\sin^2\phi .\qquad\square
```

*Excess.* For a curve $`\gamma`$ from $`X`$ to $`X'`$ let
```math
ℰ_i(\gamma)=ℒ(\gamma)-P_i\cdot(X'-X),\qquadℐ_i(\gamma)=\int_\gamma\big[(1-\cos\phi)+G_i\big]ds,
```
where $`s`$ is the arc length and $`\phi`$ the angle between the tangent vector of $`\gamma`$ and $`v_i`$. Both are additive under concatenation, and Lemma 34.3 gives
```math
ℰ_i(\gamma)\ge\tfrac1{50}\,ℐ_i(\gamma)\ge0;\qquadℰ_i(\gamma)\le2\int_\gamma\big[\sin^2\phi+G_i\big]ds\quad\text{if }\cos\phi\ge\tfrac12\text{ along }\gamma .\qquad(34.9)
```

### 34.3 The barrier at a lattice point

$`z=d_0`$, $`e=(e_0,\dots,e_m)`$ and $`y=(y_0,\dots,y_m)`$ are linear coordinates on $`ℝ^n`$: we have $`y_{m+1}=e_m`$ and, by induction,
```math
d_j=2^{-j}z-\sum_{i< j}2^{i-j}e_i\qquad(0\le j\le m).\qquad(34.10)
```
If $`z=0`$, then $`|d_j|\le|e|_\infty`$. Let
```math
𝒢=\{\xi\inℝ^n:z=0,\ |y|_\infty\le\tfrac1{10},\ |e|_\infty\le r_e\},\qquad𝒢'=\{\xi\in𝒢:|y|_\infty\le r_1,\ |e|_\infty\le r_1r_e\},\qquad r_1^2=\frac{c_2}{5000\,K^5\Lambda}.
```
For $`\xi\in𝒢`$ we have $`|\xi|^2\le(m+2)r_e^2+\frac{m+1}{100}\le\frac K{25}`$, so $`|\xi|\le\frac15K^{1/2}`$. Let $`\partial𝒢`$ be the boundary of $`𝒢`$ in the hyperplane $`\{z=0\}`$, and
```math
L_1=𝗐^{-1/2},\qquad L_e=𝗎^{-1/2}\le L_1;\qquad\text{note that}\quad\sqrt{𝗎}\,r_e^2=\sqrt{𝗐}.
```

**Lemma 34.4 (barrier).** *Let $`0\le i\le N`$, $`\xi\in𝒢`$, $`g\in\{g_i,g_{i+1}\}`$, and let $`\gamma`$ be a curve of length $`L_1`$ which starts or ends at $`g+\xi`$. Let $`e=e(\xi)`$, $`y=y(\xi)`$.*

*(a) $`ℐ_i(\gamma)\ge\frac1{40}\sqrt{𝗎}\,|e|_\infty^2`$.*

*(b) If $`|y|_\infty\ge2K|e|_\infty`$, then $`ℐ_i(\gamma)\ge c_1K^{-4}\sqrt{𝗐}\,|y|_\infty^4`$.*

*(c) If $`\xi\in\partial𝒢`$, then $`ℐ_i(\gamma)\ge c_2K^{-4}\sqrt{𝗐}`$. If $`\xi\in𝒢\setminus𝒢'`$, then $`ℐ_i(\gamma)\ge c_1K^{-4}r_1^4\sqrt{𝗐}`$.*

*Proof.* Let $`\gamma`$ be parametrized by the arc length $`s\in[0,L_1]`$, measured from the point $`g+\xi`$, and let $`\iota=1`$ if $`\gamma`$ starts there and $`\iota=-1`$ if it ends there. So $`\phi`$ is the angle between $`\iota\gamma'`$ and $`v_i`$. Let $`ℐ=ℐ_i(\gamma)`$. We use $`1-\cos t\ge0.4\,t^2`$ for $`|t|\le1`$ and $`\sin^2\phi\le2(1-\cos\phi)`$.

(a) Let $`|e_j|=|e|_\infty=:e_*`$; $`e_*\le r_e\le\frac1{60}`$. The form $`e_j`$ has norm $`\le\sqrt5`$ and vanishes on $`v_i`$. Hence $`|\frac d{ds}e_j(\gamma)|\le\sqrt5\sin\phi`$. If $`|e_j(\gamma(s))-e_j(\gamma(0))|\le\frac12e_*`$ for all $`s\in[0,L_e]`$, then on $`[0,L_e]`$ the number $`e_j(\gamma(s))`$ has modulo $`2\pi`$ a modulus between $`\frac12e_*`$ and $`\frac32e_*`$, and by (34.7) $`ℐ\ge L_e\,𝗎\cdot0.4\cdot\frac14e_*^2=\frac1{10}\sqrt{𝗎}\,e_*^2`$. Otherwise $`\frac12e_*\le\sqrt5\int_0^{L_e}\sin\phi\,ds\le\sqrt5\,L_e^{1/2}\big(\int_0^{L_e}\sin^2\phi\,ds\big)^{1/2}`$, so $`2ℐ\ge\int_0^{L_e}\sin^2\phi\,ds\ge\frac1{20}\sqrt{𝗎}\,e_*^2`$.

(b) Let $`r=|y|_\infty\le\frac1{10}`$ and $`\eta=ℐ/\sqrt{𝗐}=L_1ℐ`$. We may assume $`\eta\le1`$. Since $`|\iota\gamma'-\hat n_i|^2=2(1-\cos\phi)`$,
```math
|\gamma(s)-(g+\xi+\iota s\hat n_i)|\le\int_0^{L_1}\sqrt{2(1-\cos\phi)}\,ds\le(2L_1ℐ)^{1/2}=(2\eta)^{1/2}\qquad(0\le s\le L_1).
```
Fix $`j\in\{0,\dots,m\}`$, let $`\varsigma=\varsigma_{i,j}`$, $`\varsigma'=\varsigma_{i,j}'`$, $`a=\varsigma(\xi)`$, $`b=\varsigma'(\xi)`$, $`\delta=(6\eta)^{1/2}`$. The norms of the forms $`A_j,B_j`$ are $`\le\sqrt3`$, and $`\varsigma(\hat n_i)=0`$. So modulo $`2\pi`$
```math
\varsigma(\gamma(s))=a+O_1(\delta),\qquad\varsigma'(\gamma(s))=b+sb'+O_1(\delta),\qquad b'=\iota\varsigma'(\hat n_i),
```
where $`O_1(\delta)`$ stands for numbers of modulus $`\le\delta`$. As $`|y_{m+1}|=|e_m|\le r_e`$ and $`|d_j|\le r_e`$, we have $`|a|,|b|\le\frac2{10}+r_e\le\frac14`$. We claim that
```math
\min(|a|,|b|)\le80\,\eta^{1/4}.\qquad(34.11)
```
We use two elementary facts. First, $`1-\cos(t+t')\ge\frac12(1-\cos t)-\frac12\delta^2`$ for $`|t'|\le\delta`$; this follows from $`1-\cos t=2\sin^2\frac t2`$ and $`(\alpha-\alpha')^2\ge\frac12\alpha^2-\alpha'^2`$. Secondly,
```math
\frac1{L_1}\int_0^{L_1}\big(1-\cos(b+sb')\big)ds\ge0.009\,b^2\qquad(|b|\le\tfrac14,\ b'\inℝ).\qquad(34.12)
```
To see this let $`x=\frac12|b'|L_1`$. If $`x\le\frac{|b|}4`$, then $`\frac{|b|}2\le|b+sb'|\le\frac38`$ and the integrand is $`\ge0.1b^2`$. If $`x>\frac{|b|}4`$, then the mean value is $`\ge1-\frac{|\sin x|}x\ge0.15\min(1,x^2)\ge0.15\frac{b^2}{16}`$.

If $`a^2<10\delta^2`$ or $`b^2<1000\delta^2`$, then $`\min(|a|,|b|)\le(6000\eta)^{1/2}\le80\eta^{1/2}\le80\eta^{1/4}`$. Otherwise $`1-\cos\varsigma(\gamma(s))\ge0.2a^2-\frac12\delta^2\ge0.15a^2`$ for all $`s`$, and by (34.12) $`\int_0^{L_1}(1-\cos\varsigma'(\gamma(s)))ds\ge L_1(0.0045b^2-\frac12\delta^2)\ge0.004L_1b^2`$. By (34.7) $`\sqrt{𝗐}\,\eta=ℐ\ge𝗐\cdot0.15a^2\cdot0.004L_1b^2=0.0006\sqrt{𝗐}\,a^2b^2`$, and so $`\min(|a|,|b|)\le(1700\eta)^{1/4}\le7\eta^{1/4}`$. This proves (34.11).

By (34.11) one of the numbers $`|y_{j+1}-y_j|`$, $`|y_{j+1}+y_j-d_j|`$ is $`\le80\eta^{1/4}`$. In both cases $`|y_j|\le|y_{j+1}|+|e|_\infty+80\eta^{1/4}`$. Since $`|y_{m+1}|=|e_m|\le|e|_\infty`$, we get by going down from $`j=m`$ to $`j=0`$
```math
r=\max_{0\le j\le m}|y_j|\le K|e|_\infty+80K\eta^{1/4}\le\tfrac r2+80K\eta^{1/4}.
```
So $`r\le160K\eta^{1/4}`$, i.e. $`\eta\ge160^{-4}K^{-4}r^4`$.

(c) Let $`\xi\in\partial𝒢`$. If $`|e|_\infty=r_e`$, then (a) gives $`ℐ\ge\frac1{40}\sqrt{𝗎}\,r_e^2=\frac1{40}\sqrt{𝗐}`$. Otherwise $`|y|_\infty=\frac1{10}\ge2Kr_e\ge2K|e|_\infty`$ by (A4), and (b) gives $`ℐ\ge10^{-4}c_1K^{-4}\sqrt{𝗐}`$. Let $`\xi\in𝒢\setminus𝒢'`$. If $`|e|_\infty>r_1r_e`$, then (a) gives $`ℐ\ge\frac1{40}r_1^2\sqrt{𝗐}`$. Otherwise $`|y|_\infty>r_1\ge2Kr_1r_e\ge2K|e|_\infty`$, and (b) gives $`ℐ\ge c_1K^{-4}r_1^4\sqrt{𝗐}`$. $`\square`$

### 34.4 Test curves

**Lemma 34.5.** *For $`0\le i\le N`$ and* $`\xi,\xi'\in𝒢`$
```math
𝖽(g_i+\xi,g_{i+1}+\xi')\le P_i\cdot(g_{i+1}+\xi'-g_i-\xi)+E_+(\xi)+E_+(\xi'),\qquad E_+(\xi)=25K\Lambda\big(\sqrt{𝗎}\,|e(\xi)|_\infty^2+\sqrt{𝗐}\,|y(\xi)|_\infty^2\big).
```

*Proof.* Let $`𝗅=|g_{i+1}-g_i|=2\pi2^m|v_i|`$. By (A4) $`𝗅\ge2\pi2^m\ge4L_1`$. Write $`\xi=\xi_e+\xi_y`$, where $`\xi_e`$ has the coordinates $`(z,e,y)=(0,e(\xi),0)`$ and $`\xi_y`$ the coordinates $`(0,0,y(\xi))`$, and in the same way $`\xi'=\xi_e'+\xi_y'`$. By (34.10) $`|\xi_e|^2\le K|e|_\infty^2`$ and $`|\xi_y|^2\le K|y|_\infty^2`$. With $`\eta_e(s)=(1-s/L_e)_+`$, $`\eta_1(s)=(1-s/L_1)_+`$ consider the curve
```math
\gamma(s)=g_i+s\hat n_i+\eta_e(s)\xi_e+\eta_1(s)\xi_y+\eta_e(𝗅-s)\xi'_e+\eta_1(𝗅-s)\xi'_y\qquad(0\le s\le𝗅)
```
from $`g_i+\xi`$ to $`g_{i+1}+\xi'`$. For $`s\le\frac{𝗅}2`$ only the terms with $`\xi`$ are present, for $`s\ge\frac{𝗅}2`$ only those with $`\xi'`$. We estimate the excess of the first half; the second half is similar. Let $`\gamma'=\hat n_i+\tau`$. By (A4)
```math
|\tau|\le K^{1/2}\big(r_e\sqrt{𝗎}+\tfrac1{10}\sqrt{𝗐}\big)\le\tfrac1{100},\qquad\int|\tau|^2ds\le2\Big(\frac{|\xi_e|^2}{L_e}+\frac{|\xi_y|^2}{L_1}\Big)\le2K\big(\sqrt{𝗎}|e|_\infty^2+\sqrt{𝗐}|y|_\infty^2\big).
```
So $`0.99\le|\gamma'|\le1.01`$, $`\cos\phi\ge\frac12`$ and $`\sin^2\phi\,|\gamma'|\le|\tau|^2/0.99`$. Modulo $`2\pi`$ we have $`e_j(\gamma(s))=\eta_e(s)e_j(\xi)`$, because $`e_j`$ vanishes on $`v_i`$ and on $`\xi_y`$, and $`\varsigma_{i,j}(\gamma(s))=\eta_e(s)\varsigma_{i,j}(\xi_e)+\eta_1(s)\varsigma_{i,j}(\xi_y)`$ with $`|\varsigma_{i,j}(\xi_e)|\le2|e|_\infty`$, $`|\varsigma_{i,j}(\xi_y)|\le2|y|_\infty`$. Since $`(1-\cos A_j)(1-\cos B_j)\le2(1-\cos\varsigma_{i,j})\le\varsigma_{i,j}^2`$ and $`m+1\le K`$, (A1) gives
```math
\int G_i(\gamma)ds\le K\Lambda𝗎\cdot\tfrac12|e|_\infty^2\cdot\tfrac{L_e}3+K\Lambda𝗐\cdot8\Big(|e|^2_\infty\tfrac{L_e}3+|y|_\infty^2\tfrac{L_1}3\Big)\le3K\Lambda\big(\sqrt{𝗎}|e|_\infty^2+\sqrt{𝗐}|y|_\infty^2\big),
```
because $`𝗐L_e\le\sqrt{𝗎}`$. By (34.9) the excess of the first half is at most $`2\big(\frac2{0.99}+3\cdot1.01\big)K\Lambda(\dots)\le25K\Lambda(\dots)`$. $`\square`$

On $`𝒢`$ we have $`E_+\le25.3\,K\Lambda\sqrt{𝗐}`$, and on $`𝒢'`$ $`E_+\le50K\Lambda r_1^2\sqrt{𝗐}`$, because $`\sqrt{𝗎}r_e^2=\sqrt{𝗐}`$.

### 34.5 Minimal curves

**Lemma 34.6.** *Let $`0\le i\le N`$, $`\xi,\xi'\in𝒢`$, and let $`\gamma`$ be a minimal curve from $`g_i+\xi`$ to $`g_{i+1}+\xi'`$. Then $`|\gamma|\ge2L_1`$. Let $`(P,X)(\sigma)`$ be the solution of (34.3) with $`𝖧=\frac12`$ whose $`X`$-component is $`\gamma`$ (Lemma 34.2). Along $`\gamma`$ we have $`|P-P_i|\le\delta_*`$ and $`\frac d{d\sigma}z(X)\ge\frac12`$, and the $`\sigma`$-length of $`\gamma`$ is at most $`4\pi2^m`$.*

*Proof.* By (A4) $`2^m\ge\max(L_1,K)`$, so $`|\gamma|\ge2\pi2^m-\frac25K^{1/2}\ge2L_1`$. By Lemma 34.5 $`ℰ_i(\gamma)\le51K\Lambda\sqrt{𝗐}`$. As $`ℒ(\gamma)=\int P\cdot X'd\sigma`$, we have $`ℰ_i(\gamma)=\int(P-P_i)\cdot X'd\sigma`$ with $`X'=\partial_P𝖧(P,X)`$. By (A2) $`𝖧(P_i,X)\ge𝖧(P,X)+X'\cdot(P_i-P)+0.495|P-P_i|^2`$, and $`𝖧(P,X)=\frac12`$, $`𝖧(P_i,X)=\frac12-G_i(X)\le\frac12`$. Hence
```math
0.495\int|P-P_i|^2d\sigma\leℰ_i(\gamma)\le51K\Lambda\sqrt{𝗐}.\qquad(34.13)
```
By (A1), (A4) $`|P'|=|\partial_XV|\le K\big(\sqrt5\Lambda𝗎+2(\sqrt2+\sqrt3)\Lambda𝗐\big)\le9K\Lambda𝗎\le1`$. So $`f=|P-P_i|`$ is $`1`$-Lipschitz in $`\sigma`$. As $`|X'|\le1.02`$, the $`\sigma`$-length of $`\gamma`$ is at least $`L_1\ge10^8`$. If $`M=\max f`$, which is $`\le2.02`$, then $`f\ge\frac M2`$ on an interval of length $`\ge\frac M2`$, and $`\int f^2d\sigma\ge\frac{M^3}8`$. So $`M^3\le825\,K\Lambda\sqrt{𝗐}`$ and $`M\le9.4\,(K\Lambda\sqrt{𝗐})^{1/3}\le\delta_*`$.

By (A2) $`(P_i)_{d_0}\ge(\nabla𝗁(P_i))_{d_0}-0.01=\mu_i-0.01\ge0.69`$ and $`\frac d{d\sigma}z=\partial𝖧/\partial P_{d_0}\ge P_{d_0}-0.01\ge0.69-0.029-0.01\ge\frac12`$. Along $`\gamma`$ $`z`$ grows by $`2\pi2^m`$; this gives the last claim. $`\square`$

### 34.6 The chain

For $`(\xi_1,\dots,\xi_N)\in𝒢^N`$ and $`\xi_0=\xi_{N+1}=0`$ consider $`\Sigma(\xi_1,\dots,\xi_N)=\sum_{i=0}^N𝖽(g_i+\xi_i,g_{i+1}+\xi_{i+1})`$. This is a continuous function on a compact set. Let $`(\xi_i)`$ be a minimum, and let $`\gamma_i`$ be a minimal curve from $`g_i+\xi_i`$ to $`g_{i+1}+\xi_{i+1}`$, $`0\le i\le N`$.

**Step 1.** *$`\xi_i\notin\partial𝒢`$ for $`1\le i\le N`$.* Suppose that $`\xi_{i_0}\in\partial𝒢`$. Call $`i\in\{1,\dots,N\}`$ *bad* if $`\xi_i\notin𝒢'`$. So $`i_0`$ is bad. Let $`\{i_-,\dots,i_+\}`$ be the maximal interval of bad indices which contains $`i_0`$, and $`n_b=i_+-i_-+1`$. Then $`\xi_{i_--1},\xi_{i_++1}\in𝒢'`$ (this includes the cases $`\xi_0=0`$, $`\xi_{N+1}=0`$). Let $`\xi_i^*=0`$ for $`i_-\le i\le i_+`$ and $`\xi_i^*=\xi_i`$ for the other $`i`$. Only the terms $`i_--1\le i\le i_+`$ of the sum change.

*Old sum.* By Lemma 34.6 the curve $`\gamma_i`$ contains two disjoint arcs of length $`L_1`$ at its ends. If $`i`$ is bad, we apply Lemma 34.4(c) to the arc of $`\gamma_i`$ which starts at $`g_i+\xi_i`$, and to the arc of $`\gamma_{i-1}`$ which ends there (with the functional $`ℐ_{i-1}`$ and $`g=g_i`$). With (34.9) this gives
```math
\sum_{i=i_--1}^{i_+}ℰ_i(\gamma_i)\ge\tfrac1{50}\cdot2\big[c_2K^{-4}+(n_b-1)c_1K^{-4}r_1^4\big]\sqrt{𝗐}.
```
*New sum.* By Lemma 34.5 with $`E_+(0)=0`$ the sum of the excesses of minimal curves between the new points is at most $`E_+(\xi_{i_--1})+E_+(\xi_{i_++1})\le100K\Lambda r_1^2\sqrt{𝗐}=\frac{c_2}{50}K^{-4}\sqrt{𝗐}`$.

*Linear terms.* $`\sum_{i=i_--1}^{i_+}P_i\cdot\big[(\xi_{i+1}-\xi^*_{i+1})-(\xi_i-\xi_i^*)\big]=\sum_{i=i_-}^{i_+}(P_{i-1}-P_i)\cdot\xi_i\ge-n_b\cdot1.05K^{1/2}2^{-m}\cdot\frac15K^{1/2}=-0.21\,n_bK2^{-m}`$ by (34.6).

Hence the old sum minus the new sum is at least
```math
\tfrac1{50}c_2K^{-4}\sqrt{𝗐}+(n_b-1)\tfrac1{25}c_1K^{-4}r_1^4\sqrt{𝗐}-0.21\,n_bK2^{-m}.
```
Here $`\frac1{25}c_1K^{-4}r_1^4=\frac{c_1c_2^2}{6.25\cdot10^8}K^{-14}\Lambda^{-2}`$, which is smaller than $`\frac1{50}c_2K^{-4}`$, and by (A4) $`0.21K2^{-m}\le0.21\cdot10^{-9}c_1c_2^2K^{-14}\Lambda^{-2}\sqrt{𝗐}`$. So the difference is positive. This contradicts the choice of $`(\xi_i)`$.

**Step 2.** *The concatenation $`\Gamma`$ of $`\gamma_0,\dots,\gamma_N`$ is locally minimizing.* Only the points $`X_i:=g_i+\xi_i`$, $`1\le i\le N`$, have to be considered. Let $`\varrho>0`$ be small and let $`X_-\in\gamma_{i-1}`$ and $`X_+\in\gamma_i`$ be points different from $`X_i`$ with distance $`\le\varrho`$ from $`X_i`$. By Lemma 34.6 $`z`$ is strictly increasing along $`\gamma_{i-1}`$ and $`\gamma_i`$, so $`z(X_-)<z(X_i)=z(g_i)<z(X_+)`$. A minimal curve from $`X_-`$ to $`X_+`$ has by (34.5) a length $`\le\frac{1.02}{0.98}\cdot2\varrho\le3\varrho`$, and it contains a point $`X^*`$ with $`z(X^*)=z(g_i)`$. So $`|X^*-X_i|\le4\varrho`$, and by Step 1 $`X^*-g_i\in𝒢`$ if $`\varrho`$ is small. As $`(\xi_i)`$ is a minimum,
```math
𝖽(X_{i-1},X_i)+𝖽(X_i,X_{i+1})\le𝖽(X_{i-1},X^*)+𝖽(X^*,X_{i+1})\le𝖽(X_{i-1},X_-)+𝖽(X_-,X_+)+𝖽(X_+,X_{i+1}).
```
Since $`X_-`$ and $`X_+`$ lie on the minimal curves $`\gamma_{i-1}`$ and $`\gamma_i`$, the left side is $`𝖽(X_{i-1},X_-)+ℒ(\Gamma_\pm)+𝖽(X_+,X_{i+1})`$, where $`\Gamma_\pm`$ is the arc of $`\Gamma`$ between $`X_-`$ and $`X_+`$. So $`ℒ(\Gamma_\pm)\le𝖽(X_-,X_+)`$, i.e. $`\Gamma_\pm`$ is minimal.

**Conclusion.** By Lemma 34.2(ii) $`\Gamma`$ is the $`X`$-component of a solution $`(P,X)`$ of (34.3) with $`𝖧=\frac12`$. $`P`$ is determined by $`X`$ and the direction of $`X'`$, so on $`\gamma_i`$ it is the function of Lemma 34.6. This gives (34.4), and $`\sigma_1\le(N+1)4\pi2^m\le4\pi4^m`$. $`\square`$

### 34.7 Complete proof of Lemma 34.2

(This proof is due to the first auditor and is taken from Section 5 of `AUDIT-PART-6-A.md`.)

*Regularity of $`ℒ`$.* Let $`v\ne0`$. The maximum of $`P\cdot v`$ on $`𝒟_X`$ is attained at exactly one point $`p=p(X,v)`$, and $`p`$ is characterized by $`\partial_P𝖧(p,X)=\lambda v`$, $`𝖧(p,X)=\frac12`$, $`\lambda>0`$. The linearization of these equations in $`(p,\lambda)`$ is injective: if $`\partial_P^2𝖧\,\delta=\mu v`$ and $`v\cdot\delta=0`$, then $`\delta\cdot\partial_P^2𝖧\,\delta=0`$, so $`\delta=0`$ and $`\mu=0`$. By the implicit function theorem $`p`$ and $`\lambda`$ are smooth for $`v\ne0`$, and
```math
ℒ=p\cdot v,\qquad\partial_vℒ=p,\qquad\partial_Xℒ=-\lambda^{-1}\partial_X𝖧(p,X).
```

*(i)* Let $`\gamma_k:[0,1]\toℝ^n`$ be a minimizing sequence, parametrized proportionally to the Euclidean arc length. By (34.5) it is equi-Lipschitz. So for a subsequence $`\gamma_k\to\gamma`$ uniformly and $`\dot\gamma_k\to\dot\gamma`$ weakly-* in $`L^\infty`$. Let $`Q=p(\gamma,\dot\gamma)`$ where $`\dot\gamma\ne0`$, and $`Q=0`$ elsewhere. Since $`ℒ`$ is continuous and homogeneous in $`v`$, there are $`\omega_k\to0`$ with $`ℒ(\gamma_k,\dot\gamma_k)\geℒ(\gamma,\dot\gamma_k)-\omega_k|\dot\gamma_k|\ge Q\cdot\dot\gamma_k-\omega_k|\dot\gamma_k|`$. Hence $`𝖽(X,X')=\limℒ(\gamma_k)\ge\int Q\cdot\dot\gamma\,dt=ℒ(\gamma)`$.

*(ii)* Parametrize a minimal arc by $`ℒ(\gamma,\dot\gamma)=1`$. By the Cauchy–Schwarz inequality it minimizes $`\int𝒯(\gamma,\dot\gamma)dt`$, $`𝒯=\frac12ℒ^2`$, among the Lipschitz curves with the same end points on the same interval. $`𝒯`$ is of class $`C^1`$, also at $`v=0`$. By the lemma of du Bois-Reymond $`Q:=\partial_v𝒯(\gamma,\dot\gamma)=p(\gamma,\dot\gamma)`$ is (after a change on a null set) Lipschitz, and $`\dot Q=\partial_X𝒯(\gamma,\dot\gamma)`$. For $`Q\ne0`$ the equation $`Q=\partial_v𝒯(X,v)`$ has the solution
```math
v=\frac{\tau\,\partial_P𝖧(q,X)}{q\cdot\partial_P𝖧(q,X)},\qquad q=Q/\tau\in\partial𝒟_X,\quad\tau=ℒ^*(X,Q),
```
and no other one. Here $`q\cdot\partial_P𝖧(q,X)>0`$, because 0 is an interior point of $`𝒟_X`$. So $`\tau`$, and with it $`v`$, depends smoothly on $`(X,Q)`$, by the implicit function theorem for $`𝖧(Q/\tau,X)=\frac12`$. So $`(\gamma,Q)`$ solves a smooth ordinary differential equation and is smooth. As $`ℒ(\gamma,\dot\gamma)=1`$, we have $`𝖧(Q,\gamma)=\frac12`$ and
```math
\dot\gamma=\kappa\,\partial_P𝖧(Q,\gamma),\qquad\dot Q=-\kappa\,\partial_X𝖧(Q,\gamma),\qquad\kappa=\frac1{Q\cdot\partial_P𝖧(Q,\gamma)}>0 .
```
With $`d\sigma=\kappa\,dt`$ and $`P=Q`$ this is (34.3), and $`P\cdot X'=ℒ(X,X')`$. For a locally minimizing curve the arcs fit together, because $`Q`$ is determined by $`\gamma`$ and the direction of $`\dot\gamma`$. $`\square`$

---

The text goes on in [`NOTE-PART-6.md`](NOTE-PART-6.md) with Section 35.
