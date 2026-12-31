# Part 3, second file: end of the proof of Theorem 7 (Sections 15.7 to 15.11)

*This is the second of two files which are one text, Part 3 of the note. The first file, [`NOTE-PART-3.md`](NOTE-PART-3.md), contains the introduction, the results (Section 14), Sections 15.1 to 15.6 and Sections 16 to 18: what is settled and what is open, credits, exact claims and delicate steps. Sections 15.7 to 15.10 are audited in `AUDIT-PART-3-B.md`, Section 15.11 in `AUDIT-PART-3-A.md`; see the beginning of the first file. Text of 30 December 2026, written by an AI agent (Grok Bot using Grok Build). The text is unrefereed, and no human has checked it.*

## 15. Proof of Theorem 7 (end: 15.7 to 15.11)

### 15.7 The metric near an edge

Let $`\mathsf E=\frac18`$. For $`x,v\inℍ`$ let $`D_x=\{p\inℍ:\mathsf H(p,x)\le\mathsf E\}`$ and $`ℒ(x,v)=\max_{p\in D_x}p\cdot v`$. By (15.13) $`D_x`$ is compact, strictly convex and contains $`0`$ in its interior, its boundary lies in $`\{0.49\le|p|\le0.51\}`$, and
```math
0.49\,|v|\leℒ(x,v)\le0.51\,|v| .\qquad(15.26)
```
For a Lipschitz curve $`\gamma`$ let $`ℒ(\gamma)=\intℒ(\gamma,\dot\gamma)dt`$, and let $`\mathsf d(x,x')`$ be the infimum of $`ℒ(\gamma)`$ over all curves from $`x`$ to $`x'`$. As in Lemma 10.2 (whose proof uses only that $`\mathsf H`$ is smooth, (15.13) and (15.26)):

*(i) For all $`x,x'`$ there is a curve from $`x`$ to $`x'`$ with $`ℒ(\gamma)=\mathsf d(x,x')`$ ("minimal curve"). (ii) A curve which is not constant on any interval and is locally minimizing (every interior point lies in the interior of an arc of the curve which is minimal between its end points) is, with a suitable parametrization, smooth and the $`x`$-component of a solution $`(p,x)(\sigma)`$ of $`x'=\partial_p\mathsf H`$, $`p'=-\partial_x\mathsf H`$ with $`\mathsf H=\mathsf E`$ and $`p\cdot x'=ℒ(x,x')`$.* (Addition of 31 December 2026: the words "which is not constant on any interval" were missing. Without them the statement is false for a curve which stops at a corner. We apply it only to curves parametrized by the arc length, which do not stop.)

*Slow and fast levels.* Fix $`i\in\{0,\dots,N\}`$. The level $`j`$ is called *slow* if $`\beta_{i,j}<\omega_f`$ and *fast* otherwise. Let
```math
h_i(p)=\tfrac12|p|^2+\sum_{k\in𝒦_{per}}w_k(p)+\sum_{j=0}^mw_{\varsigma_j}(p)+\sum_{j\text{ slow}}\big(w_{\varsigma'_j}+w_{k^P_j}+w_{k_j^M}\big)(p).
```
On the line $`ℝv_i`$ the function $`h_i(p)`$ is the average of $`\mathsf H(p,x)`$ over the fast phases, if the slow phases are $`0`$. By (15.13) (which holds in the same way for $`h_i`$) the set $`\{h_i\le\mathsf E\}`$ is strictly convex. Let $`p_i`$ be its point where $`p\cdot v_i`$ is maximal. So
```math
h_i(p_i)=\mathsf E,\qquad\nabla h_i(p_i)=\mu_iv_i\ \ (\mu_i>0),\qquad|p_i-\mu_iv_i|\le C(m+1)^{1/2}\varepsilon^2,\qquad\big|\mu_i|v_i|-\tfrac12\big|\le C(m+1)\varepsilon^2 .\qquad(15.27)
```
By (D1) $`\mu_i\in[\frac1{11},\frac16]`$. By (D2) and since $`v\mapsto v/|v|`$ is Lipschitz for $`|v|\ge3`$,
```math
|p_i-p_{i-1}|\le C(m+1)^{1/2}2^{-m}+C(m+1)\varepsilon^2 .\qquad(15.28)
```

*Corrector.* Let
```math
\chi_i(x)=-\sum_{j\text{ fast}}\ \sum_{k\in\{\varsigma_j',k_j^P,k_j^M\}}\frac{w_k(p_i)}{\mu_i\,k\cdot v_i}\sin(k\cdot x),\qquad\hat p_i(x)=p_i+\nabla\chi_i(x)\inℍ .
```
Then $`\mu_iv_i\cdot\nabla\chi_i(x)=-\sum_{j\text{ fast}}\sum_kw_k(p_i)\cos(k\cdot x)`$. By (15.11), (15.24), and since vectors of different cells are orthogonal,
```math
|\chi_i|\le C(m+1)\frac{w\Lambda_*^3}{\omega_f}\le w^{1/2}\Lambda_*^{-36},\qquad|\nabla\chi_i|^2\le C(m+1)\frac{w^2\Lambda_*^6}{\omega_f^2}\le w\Lambda_*^{-73},\qquad|D^2\chi_i|\le\tfrac12 .\qquad(15.29)
```

For $`x\inℍ`$ let
```math
\omega_{i,j}(x)=\begin{cases}1-\cos(\varsigma_j\cdot x)&(j\text{ fast})\\(1-\cos(k_j^A\cdot x))(1-\cos(k_j^B\cdot x))&(j\text{ slow})\end{cases},\qquad G_i(x)=\mathsf E-\mathsf H(\hat p_i(x),x).
```

**Lemma 15.2.** *There is $`c_2>0`$ such that for small $`\varepsilon`$, all $`i`$ and all $`x\inℍ`$:*

*(a) if $`|Q(x)|\le\frac14`$, then*
```math
c_2\Big[\langle𝒮Q,Q\rangle+w\sum_{j=0}^m\omega_{i,j}(x)\Big]-e\ \le\ G_i(x)\ \le\ C\Big[\langle𝒮Q,Q\rangle+w\Lambda_*^3\sum_{j=0}^m\omega_{i,j}(x)\Big]+w\Lambda_*^4|Q|+e ;
```
*(b) $`G_i(x)\ge-w\Lambda_*^5`$, $`|G_i(x)|\le10^{-3}`$, and $`|\partial_p\mathsf H(\hat p_i(x),x)-\mu_iv_i|^2\le e`$.*

*Proof.* Let $`f=\mathsf H(\cdot,x)`$ and let $`𝒪`$ be the set of the *oscillating* harmonics $`\varsigma_j',k_j^P,k_j^M`$, $`j`$ fast; the other active harmonics are those which occur in $`h_i`$. Then
```math
f(p_i)=h_i(p_i)-\sum_{k\notin𝒪}w_k(p_i)(1-\cos k\cdot x)+\sum_{k\in𝒪}w_k(p_i)\cos k\cdot x ,
```
```math
\nabla f(p_i)\cdot\nabla\chi_i=\mu_iv_i\cdot\nabla\chi_i-\sum_{k\notin𝒪}(1-\cos k\cdot x)\nabla w_k(p_i)\cdot\nabla\chi_i+\sum_{k\in𝒪}\cos(k\cdot x)\nabla w_k(p_i)\cdot\nabla\chi_i .
```
The sums over $`𝒪`$ of $`w_k(p_i)\cos k\cdot x`$ cancel by the choice of $`\chi_i`$. By (15.12), (15.29) and (15.7) $`|\nabla w_k(p_i)\cdot\nabla\chi_i|\le C\Lambda_*^{101}|w_k(p_i)|\,w^{1/2}\le\varepsilon^{1/2}|w_k(p_i)|`$. Finally $`f(p_i+\nabla\chi_i)=f(p_i)+\nabla f(p_i)\cdot\nabla\chi_i+O(|\nabla\chi_i|^2)`$ by (15.13). So
```math
G_i(x)=\sum_{k\in𝒦_{per}}w_k(p_i)(1-\cos k\cdot x)\big(1+O(\varepsilon^{1/2})\big)+\sum_{j=0}^mT_{i,j}(x)+R,\qquad|R|\le C|\nabla\chi_i|^2+C(m+1)\varepsilon^{1/2}w\Lambda_*^3\le w\Lambda_*^{-70},\qquad(15.30)
```
with $`T_{i,j}=w_{\varsigma_j}(p_i)(1-\cos\varsigma_j\cdot x)`$ for fast $`j`$, and $`T_{i,j}=\sum_kw_k(p_i)(1-\cos k\cdot x)`$, $`k\in\{k_j^A,k_j^B,k_j^P,k_j^M\}`$, for slow $`j`$.

*Slow levels.* If $`j`$ is slow, then at the modes of the four tent harmonics $`|p_{i,\nu}|\le\mu_i\beta_{i,j}+C(m+1)^{1/2}\varepsilon^2`$ by (D3) and (15.27), and even $`|p_{i,\nu}|\le C(m+1)^{1/2}\varepsilon^2`$ at the weak modes and at the modes $`20,12`$ (translated by $`44j`$). At the regular modes $`J^0_\nu\ge\rho`$, at the weak modes $`J_\nu^0\ge g\rho`$. So by (15.7) $`|p_{i,\nu}|/J_\nu^0\le C\Lambda_*\omega_f+C\Lambda_*^{102}\varepsilon^2\le\varepsilon^{1/2}`$ for small $`\varepsilon`$. *Hence the four coefficients are equal up to the factors in (15.2)*: $`w_{k_j^A}(p_i)`$ and $`w_{k_j^B}(p_i)`$ are $`w_j(1+O(\varepsilon^{1/2}))`$, and $`w_{k_j^P}(p_i)`$ and $`w_{k_j^M}(p_i)`$ are $`-\frac12w_j(1+O(\varepsilon^{1/2}))`$. Let $`A=k_j^A\cdot x`$, $`B=k_j^B\cdot x`$. By (15.17) the vectors $`k_j^P-k_j^A-k_j^B`$ and $`k_j^M-k_j^A+k_j^B`$ are orthogonal to $`V_1`$. So, with the restriction $`Q|_{\mathsf C_j}`$ of $`Q`$ to the modes of $`\mathsf C_j`$, $`k_j^P\cdot x=A+B+O(|Q|_{\mathsf C_j}|)`$ and $`k_j^M\cdot x=A-B+O(|Q|_{\mathsf C_j}|)`$. With the identity
```math
(1-\cos A)+(1-\cos B)-\tfrac12(1-\cos(A+B))-\tfrac12(1-\cos(A-B))=(1-\cos A)(1-\cos B)\qquad(15.31)
```
we get
```math
T_{i,j}(x)=w_j\,\omega_{i,j}(x)+O\big(w_j|Q|_{\mathsf C_j}|\big)+O(\varepsilon^{1/2}w_j)\qquad(j\text{ slow}).\qquad(15.32)
```

(a) Let $`|Q|\le\frac14`$. For $`k\in𝒦_{per}`$ we have $`k\cdot x=k\cdot Q`$ by (15.16) and $`|k\cdot Q|\le\frac{\sqrt{10}}4<0.8`$, so $`0.4(k\cdot Q)^2\le1-\cos k\cdot x\le\frac12(k\cdot Q)^2`$. So the first sum in (15.30) is between $`4c_2\langle𝒮Q,Q\rangle`$ and $`C\langle𝒮Q,Q\rangle`$ with some $`c_2>0`$. For fast $`j`$ $`cw_j\omega_{i,j}\le T_{i,j}\le Cw_j\omega_{i,j}`$. The error terms in (15.32) sum up to at most
```math
Cw\Lambda_*^3(m+1)^{1/2}|Q|+w\Lambda_*^{-70},\qquad\text{and}\quad Cw\Lambda_*^3(m+1)^{1/2}|Q|\le c_2\lambda_*|Q|^2+\frac{C(m+1)w^2\Lambda_*^6}{\lambda_*}\le c_2\langle𝒮Q,Q\rangle+w\Lambda_*^{-91}.
```
This gives both inequalities, with $`w\le w_j\le w\Lambda_*^3`$ and $`e=w\Lambda_*^{-64}`$ (and a smaller $`c_2`$).

(b) All terms of $`G_i`$ in (15.30) are $`\ge0`$, except $`R`$ and the contributions of $`k_j^P,k_j^M`$ for slow $`j`$, which are $`\ge-3w_j`$. So $`G_i\ge-C(m+1)w\Lambda_*^3\ge-w\Lambda_*^5`$. The second claim follows from (15.13), (15.27) and (15.29). Finally
```math
|\partial_p\mathsf H(\hat p_i,x)-\mu_iv_i|\le|\partial_p\mathsf H(\hat p_i,x)-\hat p_i|+|\nabla\chi_i|+|p_i-\mu_iv_i|\le C(m+1)^{1/2}\varepsilon^2+|\nabla\chi_i| ,
```
and $`(m+1)\varepsilon^4\le\varepsilon\cdot\varepsilon^2\le\varepsilon w\Lambda_*^{203}\le w\Lambda_*^{-70}`$. $`\square`$

**Lemma 15.3.** *There are $`c_3,C_3>0`$ such that for small $`\varepsilon`$, all $`i`$, $`x\inℍ`$ and all unit vectors $`v\inℍ`$ the following holds. Let $`\phi\in[0,\pi]`$ be the angle between $`v`$ and $`v_i`$, $`G=G_i(x)`$, $`G^\pm=\max(\pm G,0)`$.*

*(a) $`ℒ(x,v)\ge\hat p_i(x)\cdot v+c_3\big[(1-\cos\phi)+G^+\big]-C_3\big[G^-+e\big]`$.*

*(b) If $`\cos\phi\ge\frac12`$, then $`ℒ(x,v)\le\hat p_i(x)\cdot v+C_3\big[\sin^2\phi+G^++e\big]`$.*

*Proof.* Let $`\hat n=\hat n_i`$, $`M=\mu_i|v_i|\in[0.499,0.501]`$ and $`\mathsf r=\partial_p\mathsf H(\hat p_i,x)-\mu_iv_i`$, $`|\mathsf r|^2\le e`$ by Lemma 15.2(b).

(a) Let $`q=1-\cos\phi\in[0,2]`$ and $`d=\frac1{20}(v-\hat n)+\tau\hat n`$ with $`|\tau|\le\frac1{10}`$. Then $`\hat n\cdot d=-\frac q{20}+\tau`$ and $`|d|^2\le\frac2{400}|v-\hat n|^2+2\tau^2=\frac q{100}+2\tau^2`$. By (15.13) and $`|\mathsf r||d|\le50e+0.005|d|^2`$
```math
\mathsf H(\hat p_i+d,x)\le\mathsf E-G+M\,\hat n\cdot d+|\mathsf r||d|+0.505|d|^2\le\mathsf E-G-\tfrac M{20}q+0.0051q+50e+M\tau+1.02\tau^2\le\mathsf E-Y+M\tau+0.102|\tau| ,
```
with $`Y=G+0.019\,q-50e`$. We take $`\tau=Y/0.61`$ if $`Y\ge0`$ and $`\tau=Y/0.39`$ if $`Y<0`$. As $`|G|\le10^{-3}`$, we have $`Y\le0.039`$ and $`\tau\le0.07`$; if $`Y<0`$, then $`|\tau|\leq (G^-+50e)/0.39\le0.01`$. In both cases $`\hat p_i+d\in D_x`$, so $`ℒ(x,v)\ge\hat p_i\cdot v+d\cdot v`$ and
```math
d\cdot v=\tfrac q{20}+\tau\cos\phi=\tfrac q{20}+\tau(1-q).
```
*Case $`Y<0`$:* $`d\cdot v\ge\frac q{20}-|\tau|\ge\frac q{20}-3(G^-+50e)`$, and $`G^+\le50e`$. *Case $`Y\ge0`$, $`q\le\frac12`$:* $`d\cdot v\ge\frac q{20}+\frac12\tau\ge\frac q{20}+\frac12(G-50e)`$. *Case $`Y\ge0`$, $`q\ge\frac12`$:* for $`q\le1`$ $`d\cdot v\ge\frac q{20}`$, and for $`1\le q\le2`$, since $`\tau\le(0.001+0.019q)/0.61\le0.002+0.032q`$, $`d\cdot v\ge0.05q-(0.002+0.032q)(q-1)\ge0.01q`$; and $`G^+\le10^{-3}\le q`$. This proves (a).

(b) Let $`p\in D_x`$ and $`d=p-\hat p_i`$. By convexity (15.13) $`\mathsf E\ge\mathsf H(p,x)\ge\mathsf E-G+(M\hat n+\mathsf r)\cdot d+0.49|d|^2`$, so $`M\hat n\cdot d\le G+25e+0.01|d|^2-0.49|d|^2`$. Write $`v=\cos\phi\,\hat n+\sin\phi\,\hat n'`$ with a unit vector $`\hat n'\perp\hat n`$. Then $`d\cdot v\le\frac{\cos\phi}M\big(G^++25e-0.48|d|^2\big)+\sin\phi|d|\le C(G^++e)-0.4|d|^2+\sin\phi|d|\le C(G^++e+\sin^2\phi)`$. $`\square`$

*Excess.* For a curve $`\gamma`$ from $`a`$ to $`b`$ let
```math
ℰ_i(\gamma)=ℒ(\gamma)-p_i\cdot(b-a)-\chi_i(b)+\chi_i(a)=\int\big[ℒ(\gamma,\dot\gamma)-\hat p_i(\gamma)\cdot\dot\gamma\big]dt,\qquad(15.33)
```
```math
ℐ_i(\gamma)=\int_\gamma\Big[(1-\cos\phi)+\langle𝒮Q,Q\rangle+w\sum_{j=0}^m\omega_{i,j}\Big]ds ,
```
where $`s`$ is the arc length, $`\phi`$ the angle between $`\gamma'`$ and $`v_i`$, and $`Q=Q(\gamma)`$. The excess is additive under concatenation. $`|\gamma|`$ denotes the Euclidean length. Lemmas 15.2 and 15.3 give, with $`c_4,C_4>0`$:
```math
ℰ_i(\gamma)\ge c_4\,ℐ_i(\gamma)-C_4\,e|\gamma|\quad\text{if }|Q|\le\tfrac14\text{ on }\gamma;\qquadℰ_i(\gamma)\ge-C_4\,w\Lambda_*^5|\gamma|\quad\text{always};\qquad(15.34)
```
```math
ℰ_i(\gamma)\le C_4\int_\gamma\Big[\sin^2\phi+\langle𝒮Q,Q\rangle+w\Lambda_*^3\sum_{j=0}^m\omega_{i,j}+w\Lambda_*^4|Q|+e\Big]ds\quad\text{if }|Q|\le\tfrac14\text{ and }\cos\phi\ge\tfrac12\text{ on }\gamma .\qquad(15.35)
```
(For the first inequality: $`G^+\ge G`$ and $`G^-\le e`$ if $`|Q|\le\frac14`$.)

### 15.8 The barrier at a corner, and test curves

Let
```math
𝒢=\big\{\xi\inℍ:\ z(\xi)=0,\ |y(\xi)|_\infty\le\tfrac1{10},\ \mathsf N(Q(\xi))\le w^{1/2}\big\},\qquad𝒢'=\big\{\xi\in𝒢:\ |y(\xi)|_\infty\le\Lambda_*^{-6},\ \mathsf N(Q(\xi))\le w^{1/2}\Lambda_*^{-12}\big\}.
```
$`𝒢`$ is compact, and by (15.22) $`|Q(\xi)|\le\Lambda_*^{-24}`$ on $`𝒢`$; so $`|\xi|\le C(m+1)^{1/2}`$ by (15.15).

**Lemma 15.4 (barrier).** *There is $`c_5>0`$ such that for small $`\varepsilon`$ and $`0\le i\le N`$ the following holds. Let $`\xi=v(0,y)+Q_0\in𝒢`$, let $`\mathsf g\in\{\mathsf g_i,\mathsf g_{i+1}\}`$, and let $`\gamma`$ be a curve of length $`L_1=w^{-1/2}`$ which starts or ends at the point $`\mathsf g+\xi`$. Then*
```math
ℐ_i(\gamma)\ge\tfrac14\mathsf N(Q_0),\qquad\text{and}\qquadℐ_i(\gamma)\ge c_5\,w^{1/2}\Lambda_*^{-2}r^4\ \text{ if }r:=|y|_\infty\ge\Lambda_*^{-6}.
```

*Proof.* We parametrize $`\gamma`$ by arc length $`s\in[0,L_1]`$, measured from the point $`\mathsf g+\xi`$; let $`\iota=1`$ if $`\gamma`$ starts there and $`\iota=-1`$ if it ends there. Then $`\iota\gamma'(s)`$ is the unit tangent vector of $`\gamma`$ in the direction in which $`\gamma`$ is traversed; so $`\phi`$ is the angle between $`\iota\gamma'`$ and $`v_i`$. Let $`ℐ=ℐ_i(\gamma)`$.

*First claim.* As $`v_i\in V_1`$, we have $`|\frac d{ds}Q|\le\sin\phi`$ and $`\sin^2\phi\le2(1-\cos\phi)`$. So
```math
\Big|\frac d{ds}\mathsf N(Q)\Big|=2|\langle𝒮^{1/2}Q,Q'\rangle|\le\langle𝒮Q,Q\rangle+|Q'|^2\le\langle𝒮Q,Q\rangle+2(1-\cos\phi),\qquad(15.36)
```
and $`|\mathsf N(Q(s))-\mathsf N(Q_0)|\le2ℐ`$ (note $`Q(\mathsf g)=0`$). If $`\mathsf N(Q(s))\le\frac12\mathsf N(Q_0)`$ for some $`s`$, then $`ℐ\ge\frac14\mathsf N(Q_0)`$. Otherwise $`ℐ\ge\int\sqrt{\lambda_*}\mathsf N(Q)ds\ge\frac12L_1\sqrt{\lambda_*}\mathsf N(Q_0)\ge\frac12\mathsf N(Q_0)`$ by (15.22), (15.21).

*Second claim.* Suppose that $`ℐ<c_5w^{1/2}\Lambda_*^{-2}r^4`$, and let $`\eta=ℐ/w^{1/2}=ℐL_1\le1`$. Since $`|\iota\gamma'-\hat n_i|^2=2(1-\cos\phi)`$, we have for all $`s\in[0,L_1]`$
```math
|\gamma(s)-(\mathsf g+\xi+\iota s\hat n_i)|\le\int_0^{L_1}\sqrt{2(1-\cos\phi)}\,ds\le(2L_1ℐ)^{1/2}=(2\eta)^{1/2}.
```
Fix a level $`j`$ and put $`a=\varsigma_j\cdot\xi`$, $`b=\varsigma_j'\cdot\xi`$, $`\delta=(20\eta)^{1/2}`$. As $`|\varsigma_j|,|\varsigma_j'|\le\sqrt{10}`$, $`\varsigma_j\cdot\hat n_i=0`$ and $`k\cdot\mathsf g\in2\piℤ`$, we have modulo $`2\pi`$
```math
\varsigma_j\cdot\gamma(s)=a+O_1(\delta),\qquad\varsigma'_j\cdot\gamma(s)=b+sb'+O_1(\delta),\qquad b'=\iota\,\varsigma'_j\cdot\hat n_i ,
```
where $`O_1(\delta)`$ denotes numbers of modulus $`\le\delta`$. By (15.17) with $`z=0`$ $`\{a,b\}`$ consists of $`y_{j+1}\mp y_j`$ up to errors $`\le\sqrt{10}|Q_0|`$; so $`|a|,|b|\le\frac15+4\Lambda_*^{-24}\le\frac14`$. We claim that
```math
\min(|a|,|b|)\le C\eta^{1/4}.\qquad(15.37)
```
We use three elementary facts: $`1-\cos t\ge0.4t^2`$ for $`|t|\le1`$; $`1-\cos(t+\delta')\ge\frac12(1-\cos t)-\frac12\delta^2`$ for $`|\delta'|\le\delta`$ (write $`1-\cos t=2\sin^2\frac t2`$); and
```math
\frac1{L_1}\int_0^{L_1}\big(1-\cos(b+sb')\big)ds\ge0.009\,b^2\qquad(|b|\le\tfrac14,\ b'\inℝ).\qquad(15.38)
```
For (15.38) let $`u=|b'|L_1`$. If $`u\le\frac{|b|}2`$, then $`|b+sb'|\ge\frac{|b|}2`$ is $`\le\frac38`$ and the integrand is $`\ge0.4\frac{b^2}4`$. If $`u>\frac{|b|}2`$, the mean value is $`\ge1-\frac{|\sin(u/2)|}{u/2}\ge0.15\min(1,\frac{u^2}4)\ge0.15\frac{b^2}{16}`$.

*$`j`$ fast.* Then $`\eta w^{1/2}=ℐ\ge w\int(1-\cos\varsigma_j\cdot\gamma)ds\ge w^{1/2}(0.2a^2-\frac12\delta^2)`$, so $`a^2\le C\eta`$. *$`j`$ slow.* Let $`a^2\ge10\delta^2`$ and $`b^2\ge1000\delta^2`$; otherwise (15.37) holds. Then $`1-\cos\varsigma_j\cdot\gamma(s)\ge0.2a^2-\frac12\delta^2\ge0.15a^2`$ for all $`s`$, and by (15.38) $`\int(1-\cos\varsigma'_j\cdot\gamma)ds\ge L_1(0.0045b^2-\frac12\delta^2)\ge0.004L_1b^2`$. So $`\eta w^{1/2}=ℐ\ge c\,w^{1/2}a^2b^2`$, and $`\min(a^2,b^2)\le C\eta^{1/2}`$. This proves (15.37).

By (15.37) $`\big||y_{j+1}|-|y_j|\big|\le\min(|y_{j+1}-y_j|,|y_{j+1}+y_j|)\le C\eta^{1/4}+4\Lambda_*^{-24}`$ for $`0\le j\le m`$. Since $`y_{m+1}=0`$ and $`\eta^{1/4}\le c_5^{1/4}\Lambda_*^{-1/2}r`$, and $`C(m+1)\le\Lambda_*^{1/2}`$ by (15.7) with $`C^2`$ instead of $`C`$,
```math
r=\max_j|y_j|\le(m+1)\big(C\eta^{1/4}+4\Lambda_*^{-24}\big)\le C'c_5^{1/4}r+\Lambda_*^{-23}.
```
If $`c_5`$ is chosen such that $`C'c_5^{1/4}\le\frac12`$, this contradicts $`r\ge\Lambda_*^{-6}`$. $`\square`$

**Lemma 15.5 (test curves).** *For small $`\varepsilon`$, $`0\le i\le N`$ and $`\xi,\xi'\in𝒢`$, with $`\Delta x=\mathsf g_{i+1}+\xi'-\mathsf g_i-\xi`$,*
```math
\mathsf d(\mathsf g_i+\xi,\mathsf g_{i+1}+\xi')\le p_i\cdot\Delta x+\chi_i(\mathsf g_{i+1}+\xi')-\chi_i(\mathsf g_i+\xi)+E_+(\xi)+E_+(\xi')+w^{1/2}\Lambda_*^{-30},
```
*where, with an absolute constant $`C_6`$, $`E_+(\xi)=C_6\big(w^{1/2}\Lambda_*^4|y(\xi)|_\infty^2+\mathsf N(Q(\xi))\big)`$.*

*Proof.* Let $`\xi=v(0,y)+Q_0`$, $`\xi'=v(0,y')+Q_0'`$, $`\mathsf l=|\mathsf g_{i+1}-\mathsf g_i|\ge4L_1`$ and $`\eta(s)=(1-s/L_1)_+`$. Consider for $`0\le s\le\mathsf l`$
```math
\gamma(s)=\mathsf g_i+s\hat n_i+v\big(0,\eta(s)y+\eta(\mathsf l-s)y'\big)+Q(s),\qquad Q(s)=\big(1-\tfrac s{\mathsf l}\big)\exp(-s𝒮^{1/2})Q_0+\tfrac s{\mathsf l}\exp(-(\mathsf l-s)𝒮^{1/2})Q_0' .
```
This is a curve from $`\mathsf g_i+\xi`$ to $`\mathsf g_{i+1}+\xi'`$, and $`|Q(s)|\le2\Lambda_*^{-24}\leq\frac14`$. Let $`\gamma'=\hat n_i+\tau`$. By (15.15) and (15.7)
```math
\int|\tau|^2ds\le C(m+1)\frac{|y|_\infty^2+|y'|_\infty^2}{L_1}+C\int_0^\infty\big(|𝒮^{1/2}\exp(-s𝒮^{1/2})Q_0|^2+|𝒮^{1/2}\exp(-s𝒮^{1/2})Q'_0|^2\big)ds+\frac C{\mathsf l}\big(|Q_0|^2+|Q_0'|^2\big).
```
The second term is $`\frac C2(\mathsf N(Q_0)+\mathsf N(Q_0'))`$. The third is $`\le C(\mathsf N(Q_0)+\mathsf N(Q_0'))`$, because $`|Q_0|^2\le \mathsf N(Q_0)/\sqrt{\lambda_*}`$ and $`\mathsf l\sqrt{\lambda_*}\ge1`$. So $`\int|\tau|^2ds\le w^{1/2}\Lambda_*(|y|^2_\infty+|y'|_\infty^2)+C(\mathsf N(Q_0)+\mathsf N(Q'_0))`$. Moreover $`|\tau|\le\frac1{10}`$ for small $`\varepsilon`$, because $`|v(0,y)|/L_1\le C(m+1)^{1/2}w^{1/2}`$, $`|𝒮^{1/2}|\le C\varepsilon`$ by (15.21), and $`1/\mathsf l\le w^{1/2}`$; so $`\cos\phi\ge\frac12`$, $`\sin\phi\le2|\tau|`$, and the arc length element is $`\le1.1ds`$. The function in (15.35) is estimated term by term.

* $`\int\sin^2\phi\,ds\le4\int|\tau|^2ds`$; $`\int\langle𝒮Q,Q\rangle ds\le2\int_0^\infty\langle𝒮\exp(-2s𝒮^{1/2})Q_0,Q_0\rangle ds+(\text{the same with }Q_0')=\mathsf N(Q_0)+\mathsf N(Q_0')`$.
* For every $`j`$ $`\omega_{i,j}\le2(1-\cos\varsigma_j\cdot x)`$. As $`\varsigma_j\cdot\mathsf g_i\in2\piℤ`$ and $`\varsigma_j\cdot\hat n_i=0`$, $`\varsigma_j\cdot\gamma(s)`$ is modulo $`2\pi`$ equal to $`\varsigma_j\cdot v(0,\eta(s)y+\eta(\mathsf l-s)y')+\varsigma_j\cdot Q(s)`$. So $`\sum_j\omega_{i,j}(\gamma(s))\le C(m+1)(\eta(s)^2|y|_\infty^2+\eta(\mathsf l-s)^2|y'|^2_\infty)+C|Q(s)|^2`$. By (15.22) and (15.21) $`\int|Q|^2ds\le(|Q_0|^2+|Q'_0|^2)/\sqrt{\lambda_*}\le(\mathsf N(Q_0)+\mathsf N(Q_0'))/\lambda_*`$, and $`w\Lambda_*^3/\lambda_*=\Lambda_*^{-95}`$. Hence $`w\Lambda_*^3\int\sum_j\omega_{i,j}ds\le w^{1/2}\Lambda_*^4(|y|_\infty^2+|y'|_\infty^2)+\mathsf N(Q_0)+\mathsf N(Q_0')`$.
* $`w\Lambda_*^4\int|Q|ds\le w\Lambda_*^4\,\frac{|Q_0|+|Q_0'|}{\sqrt{\lambda_*}}\le2w^{1/2}\Lambda_*^{4-49-24}`$, and $`e\,\mathsf l\le C2^me\le2Cw^{1/2}\Lambda_*^{32-64}\le w^{1/2}\Lambda_*^{-31}`$.

With (15.33) and (15.35) we get the lemma. $`\square`$

### 15.9 Minimal curves

**Lemma 15.6.** *Let $`\varepsilon`$ be small, $`0\le i\le N`$, $`\xi,\xi'\in𝒢`$, and let $`\gamma`$ be a minimal curve from $`\mathsf g_i+\xi`$ to $`\mathsf g_{i+1}+\xi'`$. Then*

*(a) $`2L_1\le|\gamma|\le C2^m`$, $`|Q|<\frac14`$ along $`\gamma`$, and $`ℰ_i(\gamma)\ge c_4ℐ_i(\gamma)-w^{1/2}\Lambda_*^{-30}`$;*

*(b) let $`(p,x)(\sigma)`$ be the solution on the energy surface $`\mathsf H=\mathsf E`$ whose $`x`$-component is $`\gamma`$, by 15.7 (ii). Then $`|p-\mu_iv_i|\le\varepsilon^{1/4}`$ and $`\frac{d}{d\sigma}z(x(\sigma))\ge\frac1{12}`$ along $`\gamma`$, and the $`\sigma`$-length of $`\gamma`$ is $`\le C2^m`$.*

*Proof.* (a) By (15.26) $`|\gamma|\le\frac{0.51}{0.49}|\Delta x|\le C2^m`$, and $`|\gamma|\ge|\Delta x|\ge4L_1-C(m+1)^{1/2}\ge2L_1`$. So $`C_4e|\gamma|\le w^{1/2}\Lambda_*^{-31}`$. By Lemma 15.5 and the definition (15.33)
```math
ℰ_i(\gamma)\le E_+(\xi)+E_+(\xi')+w^{1/2}\Lambda_*^{-30}\le w^{1/2}\Lambda_*^5 .\qquad(15.39)
```
Suppose that $`|Q|\ge\frac14`$ somewhere on $`\gamma`$, and let $`x^1`$ be the first such point. Then $`\mathsf N(Q(x^1))\ge\frac1{16}\sqrt{\lambda_*}=\frac1{16}w^{1/2}\Lambda_*^{49}`$. On the arc $`\gamma^1`$ before $`x^1`$ (15.34) and (15.36) give $`ℰ_i(\gamma^1)\ge\frac{c_4}2\big(\mathsf N(Q(x^1))-\mathsf N(Q(\xi))\big)-w^{1/2}\ge c\,w^{1/2}\Lambda_*^{49}`$. The rest of $`\gamma`$ has excess $`\ge-C_4w\Lambda_*^5|\gamma|\ge-Cw\Lambda_*^52^m\ge-w^{1/2}\Lambda_*^{38}`$. This contradicts (15.39). So $`|Q|<\frac14`$, and the last claim is (15.34).

(b) Let $`\hat p=\hat p_i(x)`$. By Lemma 15.2(a) $`\mathsf H(\hat p,x)\le\mathsf E+e=\mathsf H(p,x)+e`$, and by (15.13) $`(p-\hat p)\cdot x'=(p-\hat p)\cdot\partial_p\mathsf H(p,x)\ge\mathsf H(p,x)-\mathsf H(\hat p,x)+0.49|p-\hat p|^2\ge0.49|p-\hat p|^2-e`$. As $`p\cdot x'=ℒ(x,x')`$, integration over $`\gamma`$ gives with (15.33)
```math
0.49\int_\gamma|p-\hat p|^2d\sigma\leℰ_i(\gamma)+e\,\sigma(\gamma),\qquad(15.40)
```
where $`\sigma(\gamma)`$ is the $`\sigma`$-length. By (15.13) $`|p|\in[0.49,0.51]`$ and $`|x'-p|\le\varepsilon^{3/2}`$; so $`|x'|\in[0.48,0.52]`$ and $`\sigma(\gamma)\le3|\gamma|\le C2^m`$, $`\sigma(\gamma)\ge1`$. The right side of (15.40) is therefore $`\le2w^{1/2}\Lambda_*^5`$. The function $`|p-\hat p|`$ is $`\le2`$ and has a Lipschitz constant $`\le1`$ in $`\sigma`$, because $`|p'|=|\partial_x\mathsf H|\le\varepsilon^{3/2}`$ and $`|D^2\chi_i|\le\frac12`$. If a function $`f\ge0`$ has the Lipschitz constant $`1`$ and the maximum $`M\le2`$ on an interval of length $`\ge1`$, then $`f\ge\frac M2`$ on an interval of length $`\ge\frac M4`$, so $`\int f^2\ge\frac{M^3}{16}`$. Hence $`\max|p-\hat p|^3\le16\int|p-\hat p|^2d\sigma\le Cw^{1/2}\Lambda_*^5\le C\varepsilon\Lambda_*^5`$, and with $`|\hat p-\mu_iv_i|\le|\nabla\chi_i|+C(m+1)^{1/2}\varepsilon^2\le2\varepsilon`$ we get $`|p-\mu_iv_i|\le\frac12\varepsilon^{1/4}`$. So $`|x'-\mu_iv_i|\le\varepsilon^{1/4}`$, and as $`z(v_i)=1`$ and $`|z(\cdot)|\le|\cdot|`$, $`\frac d{d\sigma}z(x)\ge\mu_i-\varepsilon^{1/4}\ge\frac1{12}`$, since $`\mu_i\ge\frac1{11}`$. $`\square`$

### 15.10 The chain of edges

For $`(\xi_1,\dots,\xi_N)\in𝒢^N`$ and $`\xi_0=\xi_{N+1}=0`$ let
```math
ℱ_*(\xi_1,\dots,\xi_N)=\sum_{i=0}^N\mathsf d(\mathsf g_i+\xi_i,\mathsf g_{i+1}+\xi_{i+1}).
```
$`ℱ_*`$ is continuous and $`𝒢`$ is compact. Let $`(\xi_i)`$ be a minimum, and let $`\gamma_i`$ be a minimal curve from $`\mathsf g_i+\xi_i`$ to $`\mathsf g_{i+1}+\xi_{i+1}`$, $`0\le i\le N`$.

**Step 1: the minimum is attained in the interior.** *For $`1\le i\le N`$ we have $`|y(\xi_i)|_\infty<\frac1{10}`$ and $`\mathsf N(Q(\xi_i))<w^{1/2}`$.*

Suppose that this fails for some $`i_0`$. Call an index $`i\in\{1,\dots,N\}`$ *bad* if $`\xi_i\notin𝒢'`$. Then $`i_0`$ is bad. Let $`\{i_-,\dots,i_+\}`$ be the maximal interval of bad indices containing $`i_0`$, and $`n=i_+-i_-+1`$. So $`\xi_{i_--1},\xi_{i_++1}\in𝒢'`$ (they may be the end points $`\xi_0=0`$ or $`\xi_{N+1}=0`$). We compare $`(\xi_i)`$ with $`(\xi_i^*)`$, where $`\xi_i^*=0`$ for $`i_-\le i\le i_+`$ and $`\xi_i^*=\xi_i`$ otherwise. Only the edges $`i_--1\le i\le i_+`$ change; their number is $`n+1\le2n`$.

*Lower bound for the old sum.* By Lemma 15.6(a) and (15.33)
```math
\mathsf d(\mathsf g_i+\xi_i,\mathsf g_{i+1}+\xi_{i+1})\ge p_i\cdot(\mathsf g_{i+1}-\mathsf g_i+\xi_{i+1}-\xi_i)-2\sup|\chi_i|+c_4ℐ_i(\gamma_i)-w^{1/2}\Lambda_*^{-30}.
```
By Lemma 15.6(a) $`\gamma_i`$ contains two disjoint arcs of length $`L_1`$ at its ends. If the index $`i`$ (resp. $`i+1`$) is bad, we apply Lemma 15.4, always with the functional $`ℐ_i`$ of this edge, with $`\mathsf g=\mathsf g_i`$ to the arc at the beginning (resp. with $`\mathsf g=\mathsf g_{i+1}`$ to the arc at the end). This gives for the integral $`ℐ_i`$ over this arc the lower bound $`\min(\frac14w^{1/2}\Lambda_*^{-12},c_5w^{1/2}\Lambda_*^{-2-24})`$, and for the index $`i_0`$ the bound $`\min(\frac14w^{1/2},10^{-4}c_5w^{1/2}\Lambda_*^{-2})`$. Every bad index of the interval is an end of two of the edges. So
```math
c_4\sum_{i=i_--1}^{i_+}ℐ_i(\gamma_i)\ge2w^{1/2}\Lambda_*^{-3}+2(n-1)w^{1/2}\Lambda_*^{-27}.
```

*Upper bound for the new sum.* By Lemma 15.5, with $`E_+(\xi_i^*)=0`$ for $`i_-\le i\le i_+`$ and $`E_+(\xi)\le2C_6w^{1/2}\Lambda_*^{4-12}\le w^{1/2}\Lambda_*^{-7}`$ for $`\xi\in𝒢'`$,
```math
\sum_{i=i_--1}^{i_+}\mathsf d(\mathsf g_i+\xi_i^*,\mathsf g_{i+1}+\xi_{i+1}^*)\le\sum_{i=i_--1}^{i_+}\Big[p_i\cdot(\mathsf g_{i+1}-\mathsf g_i+\xi^*_{i+1}-\xi^*_i)+2\sup|\chi_i|\Big]+2w^{1/2}\Lambda_*^{-7}+(n+1)w^{1/2}\Lambda_*^{-30}.
```

*Comparison.* By summation by parts $`\sum_{i=i_--1}^{i_+}p_i\cdot\big[(\xi_{i+1}-\xi_{i+1}^*)-(\xi_i-\xi_i^*)\big]=\sum_{i=i_-}^{i_+}(p_{i-1}-p_i)\cdot\xi_i`$. By (15.28), $`|\xi_i|\le C(m+1)^{1/2}`$ and (15.7)
```math
|(p_{i-1}-p_i)\cdot\xi_i|\le C(m+1)2^{-m}+C(m+1)^{3/2}\varepsilon^2\le\Lambda_*2^{-m}+\Lambda_*\varepsilon^2\le2w^{1/2}\Lambda_*^{-31},
```
since $`2^{-m}\le w^{1/2}\Lambda_*^{-32}`$ and $`\varepsilon^2\le\varepsilon\,w^{1/2}\Lambda_*^{102}\le w^{1/2}\Lambda_*^{-32}`$. With $`\sup|\chi_i|\le w^{1/2}\Lambda_*^{-36}`$ the old sum minus the new sum is at least
```math
w^{1/2}\Big[2\Lambda_*^{-3}+2(n-1)\Lambda_*^{-27}-2\Lambda_*^{-7}-2n\Lambda_*^{-31}-2(n+1)\Lambda_*^{-30}-4(n+1)\Lambda_*^{-36}\Big] >0
```
for small $`\varepsilon`$. This contradicts the choice of $`(\xi_i)`$.

**Step 2: the concatenation is an orbit.** Let $`1\le i\le N`$ and let $`\hat\gamma`$ be the concatenation of $`\gamma_{i-1}`$ and $`\gamma_i`$. By Lemma 15.6(b) the function $`z`$ is strictly increasing along $`\hat\gamma`$ ($`z(\mathsf g_i+\xi_i)=z(\mathsf g_i)=2\pi i2^m`$). So $`\mathsf g_i+\xi_i`$ is the only point of $`\hat\gamma`$ in the section $`\{z=z(\mathsf g_i)\}`$. Let $`\gamma^*`$ be a curve with the same end points which is uniformly close to $`\hat\gamma`$ (that is, for suitable parametrizations on $`[0,1]`$ the distance of $`\gamma^*(t)`$ and $`\hat\gamma(t)`$ is $`\le\delta`$ for all $`t`$, with a small $`\delta>0`$). As $`z(\mathsf g_{i-1})<z(\mathsf g_i)<z(\mathsf g_{i+1})`$, it contains a point $`x^*`$ with $`z(x^*)=z(\mathsf g_i)`$, and by compactness $`x^*`$ is close to $`\mathsf g_i+\xi_i`$. By Step 1 $`x^*-\mathsf g_i\in𝒢`$ if $`\gamma^*`$ is close enough to $`\hat\gamma`$. Since $`(\xi_i)`$ is a minimum of $`ℱ_*`$,
```math
ℒ(\gamma^*)\ge\mathsf d(\mathsf g_{i-1}+\xi_{i-1},x^*)+\mathsf d(x^*,\mathsf g_{i+1}+\xi_{i+1})\geℒ(\gamma_{i-1})+ℒ(\gamma_i)=ℒ(\hat\gamma).
```
So $`\hat\gamma`$ is minimal among all curves with the same end points which are uniformly close to it. In particular it is minimal between any two of its points which are close to each other. Indeed, by Lemma 15.6(b) the arc of $`\hat\gamma`$ between two of its points $`a,b`$ has the $`\sigma`$-length $`\le12|z(a)-z(b)|\le12|a-b|`$, hence, as $`|x'|\le0.52`$, Euclidean length $`\le6.3|a-b|`$; by (15.26) a curve from $`a`$ to $`b`$ on which $`ℒ`$ is smaller than on this arc has Euclidean length $`\le\frac{0.51}{0.49}\cdot6.3|a-b|\le6.6|a-b|`$; so the modified curve is uniformly close to $`\hat\gamma`$ if $`|a-b|`$ is small. Hence the concatenation $`\Gamma`$ of $`\gamma_0,\dots,\gamma_N`$ is locally minimizing, and by 15.7 (ii) it is the $`x`$-component of a solution $`(p,x)(\sigma)`$, $`0\le\sigma\le\sigma_1`$, of $`x'=\partial_p\mathsf H`$, $`p'=-\partial_x\mathsf H`$ with $`\mathsf H=\mathsf E`$. (The momentum $`p`$ is determined by $`x`$ and the direction of $`x'`$; so on $`\gamma_i`$ it is the function of Lemma 15.6(b).)

### 15.11 Conclusion

*The truncation is inactive.* On $`\gamma_i`$ we have $`J=J^0+\mu_iv_i+O(\varepsilon^{1/4})`$ by Lemma 15.6(b). On the regular modes of $`\mathsf C_j`$ $`|\mu_iv_{i,\nu}|\le\frac16\cdot2\cdot2^{-j}\le\frac13J_\nu^0`$ by (D3); on the weak modes and the switch modes $`v_i=0`$. Since $`\varepsilon^{1/4}\le\varepsilon^{1/8}\Lambda_*^{-101}\le\varepsilon^{1/8}J^0_\nu`$ for all $`\nu\in E`$, by (15.7),
```math
0.6\,J_\nu^0\le J_\nu\le1.4\,J_\nu^0\qquad(\nu\in E,\ 0\le\sigma\le\sigma_1).\qquad(15.41)
```
These values lie in the interior of the region where $`\Upsilon(r)=r`$. So the truncated and the original Hamiltonian coincide near the orbit, and $`(p,x)`$ is a solution of the projected system (15.9). Integrating the equation for the component of $`\vartheta`$ in $`𝒩`$, whose right side is a known function of $`\sigma`$, we get a solution of (15.9) on $`[0,\sigma_1]`$ with $`J_\nu>0`$ on $`E`$.

*Direction of time.* $`\mathsf H`$ in (15.9) is an even function of $`\vartheta`$; so $`(J(-\sigma),-\vartheta(-\sigma))`$, $`-\sigma_1\le\sigma\le0`$, is a solution, too. As $`\sigma=-\lambda\varepsilon^2t`$, we use the first solution if $`\lambda<0`$ and the second one if $`\lambda>0`$. In both cases we get a solution $`w(t)`$, $`0\le t\le T:=\sigma_1/(|\lambda|\varepsilon^2)`$, of the system with the Hamiltonian $`\Lambda+Z_4+P`$ with $`|w_\nu|^2=\varepsilon^2J_\nu`$ for $`\nu\in E`$, $`w_\nu=0`$ for $`\nu\notin E`$, whose actions at the time $`t`$ are those of the orbit of 15.10 at the parameter $`|\lambda|\varepsilon^2t`$ (for $`\lambda>0`$ the angles have the opposite sign). So $`J`$ at $`t=0`$ belongs to the initial point of $`\gamma_0`$, and $`J`$ at $`t=T`$ belongs to the end point of $`\gamma_N`$.

*Change of the action.* The mode $`38`$ is a regular mode of $`\mathsf C_0`$ with $`J^0_{38}=1`$. By (D4) $`J_{38}=1+O(\varepsilon^{1/4})`$ at $`t=0`$ and $`J_{38}=1+\mu_N+O(\varepsilon^{1/4})`$ at $`t=T`$, with $`\mu_N\ge\frac1{11}`$. So $`|w_{38}(T)|^2-|w_{38}(0)|^2\ge\frac1{12}\varepsilon^2`$.

*Time.* By Lemma 15.6(b) and (15.7), since $`N+1\le2^m`$,
```math
\sigma_1\le C\,4^m\le4C\,w^{-1}\Lambda_*^{64}=4C\,g^{-2}\rho^{-3}\varepsilon^{-2}\Lambda_*^{64}\le4C\,\varepsilon^{-2}\Lambda_*^{267},\qquad T=\frac{\sigma_1}{|\lambda|\varepsilon^2}\le\varepsilon^{-4}\Lambda_*^{268}\le\varepsilon^{-4}\Omega^{804}.
```

*The weighted norm.* By (15.41) and (15.8) $`|w_\nu(t)|\le1.2\,\varepsilon\,\rho_j^{1/2}\le1.2\,\varepsilon(2^{-j/2}+\rho^{1/2})`$ for $`\nu\in \mathsf C_j\cap E`$, $`0\le t\le T`$. For $`\nu\in \mathsf C_j`$ we have $`\nu\le44(j+1)\leq 44(m+1)\le88\,\ell`$, so by (W1), (W3) $`\omega(\nu)\le K2^{(j+1)/4}`$ and $`\omega(\nu)\le\omega(\lceil88\ell\rceil)=\Omega/\ell`$. Therefore
```math
|w(t)|_\omega\le1.2\,\varepsilon\cdot44\Big[\sum_{j\ge0}K2^{(j+1)/4-j/2}+(m+1)\rho^{1/2}\frac\Omega\ell\Big]\le C(1+K)\,\varepsilon\qquad(0\le t\le T),
```
because $`\rho^{1/2}=\Omega^{-1}`$ and $`m+1\le2\ell`$.

*Return to $`u`$.* Let $`u=\Phi(w)`$. As $`\|w(t)\|_1\le|w(t)|_\omega\le C(1+K)\varepsilon`$, this is a solution for $`H_\lambda+F`$ on $`[0,T]`$ for small $`\varepsilon`$. $`\Phi`$ is the time one map of $`X_\chi`$ with $`\chi\in𝒫_2`$. By (1.1) $`|(X_\chi(w))_n|\le2|\chi|\sum_{n_1+n_2-n_3=n}|w_{n_1}||w_{n_2}||w_{n_3}|`$, and (W1), (W2) give $`|X_\chi(w)|_\omega\le2|\chi||w|_\omega^3`$. So $`|u(t)-w(t)|_\omega\le C(K,\lambda)\varepsilon^3`$ and $`|u(t)|_\omega\le2C(1+K)\varepsilon`$ for small $`\varepsilon`$. Finally $`\big||u_{38}|^2-|w_{38}|^2\big|\le C(K,\lambda)\varepsilon^4`$, and $`|u_{38}(T)|^2-|u_{38}(0)|^2\ge\frac1{12}\varepsilon^2-C(K,\lambda)\varepsilon^4\ge\frac1{13}\varepsilon^2`$. This proves Theorem 7. $`\square`$
