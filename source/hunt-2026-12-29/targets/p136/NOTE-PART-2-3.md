# Part 2, third file: end of the proof of Theorem 6 (Sections 10.5 to 10.10)

*This is the third of three files which are one text, Part 2 of the note. The first file, [`NOTE-PART-2.md`](NOTE-PART-2.md), contains the introduction, the results (Section 7), the proof of Theorem 4 (Section 8) and Sections 11 to 13: what is settled and what is open, credits, references. The second file, [`NOTE-PART-2-2.md`](NOTE-PART-2-2.md), contains the proof of Theorem 5 (Section 9) and Sections 10.1 to 10.4: the blocks, linear algebra, the perturbation, the slow system and the parameters. Section 10 is audited in `AUDIT-PART-2-B.md`; see the beginning of the first file. Text of 30 December 2026, written by an AI agent (Grok Bot using Grok Build). The text is unrefereed, and no human has checked it.*

## 10. Proof of Theorem 6 (end: 10.5 to 10.10)

### 10.5 Reduction and truncation

On $`S_{-1}`$ let $`J^0=1`$. Let $`ℍ=V\oplus U\oplusℝk_P`$. By Lemma 10.1(a) and $`k_P\cdot J^0=0`$ we have $`J^0\perpℍ`$, and the three summands are pairwise orthogonal. In (10.9) $`\vartheta`$ enters only through $`k\cdot\vartheta`$ with vectors $`k\inℍ`$; here we use $`Y_1,Y_2\in V\oplus U`$. So $`dJ/d\sigma\inℍ`$, and $`J^0+ℍ`$ is invariant. Write $`J=J^0+p`$, $`p\inℍ`$, and let $`x`$ be the orthogonal projection of $`\vartheta`$ to $`ℍ`$. Then $`\frac12|J|^2=\frac12|J^0|^2+\frac12|p|^2`$ and
```math
\frac{dx}{d\sigma}=\partial_p\mathsf H,\qquad\frac{dp}{d\sigma}=-\partial_x\mathsf H,\qquad\mathsf H(p,x)=\tfrac12|p|^2-\mathsf W(J^0+p,x)\quad\text{on }ℍ\timesℍ.\qquad(10.12)
```
We use the coordinates
```math
x=Q+X+\tfrac q{20}k_P,\qquad p=p_V+p_U+\varpi k_P,\qquad Q,p_V\in V,\ X,p_U\in U,\ q,\varpi\inℝ.
```
So $`q=k_P\cdot x`$, $`|p|^2=|p_V|^2+|p_U|^2+20\varpi^2`$, and for $`v=(\dot Q,\dot X,\dot q)`$ we have $`p\cdot v=p_V\cdot\dot Q+p_U\cdot\dot X+\varpi\dot q`$ and $`|v|^2=|\dot Q|^2+|\dot X|^2+\dot q^2/20`$. On $`S_{-1}`$ $`J=(1-\varpi,1+3\varpi,1-3\varpi,1+\varpi)`$, hence $`m_P=(1-\varpi^2)(1-9\varpi^2)^3`$.

*Truncation.* For $`\nu\in𝒜\setminus\{s\}`$ let $`\Upsilon_\nu\in C^\infty(ℝ)`$ be a function with values in $`[\frac14J_\nu^-,4J_\nu^+]`$ and with
```math
\Upsilon_\nu(y)=y\ \text{ for }\ \tfrac12J_\nu^-\le y\le2J_\nu^+,\qquad|\Upsilon_\nu'|\le C,\qquad|\Upsilon_\nu\Upsilon_\nu''|\le C.
```
In (10.9) we replace $`J_\nu`$ by $`J_\nu^{tr}=\Upsilon_\nu(J_\nu)`$ and keep the names $`\mathsf W,\mathsf H`$. We shall see in 10.10 that the orbit which we construct stays in the region where the truncation has no effect. We write
```math
\mathsf W=\mathsf W_P+\mathsf W_L,\qquad\mathsf W_P=\mu\,m_P(\varpi)\Big(1+\varsigma\sum_{b=1,2}A_b(p)\cos\varphi_b(x)\Big)\sin^2q,\qquad\mathsf W_L=\sum_{k\in𝒦}w_k(p)\sin^2(2k\cdot Q),\qquad(10.13)
```
```math
A_b(p)=\frac{m_b(J^{tr})}{m_b(J^0+Re(\alpha_1))},\qquad\varphi_b(x)=4Y_b\cdot(Q+X),\qquad w_k(p)=\mathsf j\,\varepsilon^{4|k|_1-2}m_k(J^{tr}).
```
$`A_b`$ and $`w_k`$ depend only on $`p_V+p_U`$, and $`m_P`$ only on $`\varpi`$. Note $`k\cdot x=k\cdot Q`$ for $`k\in𝒦`$, since $`𝒦\subset V`$.

All exponents in $`m_b`$ and $`m_k`$ are $`\ge2`$. If $`n_\nu\ge2`$ and $`\sum n_\nu\le CB`$, then $`\prod(J_\nu^{tr})^{n_\nu}`$ and its derivatives with respect to $`J`$ of order one and two are bounded by $`C_B`$; this follows from $`J_\nu^{tr}\le12`$ and the properties of $`\Upsilon_\nu`$. (For $`m_P`$ the same holds, because $`J^\pm_\nu=1`$ on $`S_{-1}`$.) This gives the following bounds for $`m\ge m_0`$.

* (W1) $`c\le m_P\le C`$; $`A_b\ge0`$; $`A_b,|\partial_pA_b|,|\partial_p^2A_b|\le\kappa^{-C}`$; and $`\varsigma\sum_bA_b\le\frac12`$ if $`\beta_0`$ is large. So $`c\mu\sin^2q\le\mathsf W_P\le C\mu\sin^2q`$ and $`\mathsf W\ge0`$.
* (W2) $`\sum_{k\in𝒦}(w_k+|\partial_pw_k|+|\partial^2_pw_k|)\le\kappa^{1/20}\mu`$. Indeed $`|k|_1\ge6`$, so the sum is at most $`Cm\,C_B\,\mathsf j\,\varepsilon^{22}=CmC_B\,\varepsilon^8\mu`$, and $`\varepsilon^8\le\kappa^{1/10}`$.
* (W3) Consequently $`\mathsf W,|\partial_p\mathsf W|,|\partial^2_p\mathsf W|\le C\mu`$, and $`\frac12\le\partial_p^2\mathsf H\le\frac32`$ as quadratic forms. Also $`\mathsf W_L\le4\max_{𝒦}|k|^2\sum_kw_k|Q|^2\le\mu|Q|^2`$, and $`|\partial_x\mathsf W|\le1`$.
* (W4) By (10.11) $`w_k\ge\mathsf j\,\varepsilon^{4|k|_1}(\frac14\kappa^{2r+1})^{2|k|_1}\ge\kappa^D`$. Let $`r_1=c/B`$ with $`2|k|r_1\le\frac\pi2`$ for all $`k\in𝒦`$. For $`|Q|\le r_1`$ we have $`\sin^2(2k\cdot Q)\ge\frac4{\pi^2}(2k\cdot Q)^2`$, so Lemma 10.1(d) gives, with $`c_*=\kappa^{D_*}`$,
```math
\mathsf W_L(p,x)\ge c_*^2|Q|^2\qquad(|Q|\le r_1,\ p\inℍ)\qquad(10.14)
```
if $`D_*=D`$ is large enough.

*The coupling on the arc.* For $`e=e(\alpha)\in𝔈`$ the truncation is inactive at $`p=Re`$. By (10.10), and since $`Y_2`$ is supported in $`S_m\cup\{\nu_m\}`$ and has the entry $`1`$ at $`\nu_m`$, we have
```math
A_1(Re)\in[c,C],\qquad A_2(Re)=\Big(\frac{\sin\alpha}{\sin\alpha_1}\Big)^2=2\sin^2\alpha.\qquad(10.15)
```
Put
```math
a_*(e)=\min\big(A_1(Re),A_2(Re)\big),\qquad a_{**}=\min_{𝔈}a_*,\qquad f_e=-\sum_bA_b(Re),\qquad f_{\max}=4+\max_{e\in𝔈}|f_e| .
```
So $`f_{\max}\le C`$, $`c\sin^2\alpha\le a_*(e)\le C`$, $`A_2(Re)\le Ca_*(e)`$ and $`a_{**}\ge\kappa^{4r}`$ for $`m\ge m_0`$. For $`Q=0`$ and $`X=X_1\hat e_1+X_2\hat e_2`$ we have by Lemma 10.1(b)
```math
\varphi_b(0,X)=\kappa_bX_b,\qquad\kappa_1=\frac{4B^{-(2mr-1)}}{|E_1|}\in[c\kappa^{2r},CB\kappa^{2r}],\qquad\kappa_2=\frac{4B^{-(m-1)}}{|E_2|}\in[c\kappa,CB\kappa].\qquad(10.16)
```

*Parameters, third part.* First $`D_*`$ is chosen such that (10.14) holds and such that
```math
|A_b(p')-A_b(p)|\le\kappa^{-C}|p'-p|\ \text{ implies }\ |A_b(p')-A_b(p)|\le10^{-4}a_{**}\ \text{ for }|p'-p|\le c_* .
```
Then let $`\rho_Q>0`$ be given by $`\rho_Q^2=8f_{\max}\,\varsigma\sqrt\mu/c_*`$. Here $`\varsigma\le\kappa^\beta`$. So, given any finite number of constants $`C`$ and numbers $`D`$, we can choose $`\beta_0`$ (depending only on $`r`$) such that for every $`B\ge4`$ and all $`m\ge m_0`$
```math
\varsigma\kappa^{-C}\le1,\qquad\rho_Q\le\kappa^{D}c_* .\qquad(10.17)
```
In particular we use: $`\beta_b\le1`$, $`\varsigma\sum_bA_b\le\frac12`$, $`\varsigma\mu\,\kappa^{-C}\le a_{**}`$, $`\varsigma\sqrt\mu\le\rho_Q^2\le\kappa^{10}c_*`$, and $`C\rho_Q^{2/3}\le\frac12\kappa^{2r+1}`$. The remaining parameters are
```math
\ell=\kappa^{-M_1},\qquad N_0=\Big\lceil\big(c_6\,\kappa_1a_{**}\,\varsigma\sqrt\mu\big)^{-1}\Big\rceil,\qquad\delta_e=\frac{\alpha_1-\alpha_0}{N_0},\qquad(10.18)
```
with $`c_6=c`$ and $`M_1=D`$, which are fixed in 10.9 in this order. The order of all choices is: $`r`$; $`R`$; the function $`D_*=D_*(B)\le CB`$; the integer $`\beta_0`$ (one number for all $`B`$; then $`F`$ is fixed); $`a`$ and with it $`B`$; $`c_4`$ (Lemma 10.8), $`c_6`$, $`M_1=M_1(B)\le CB`$; $`m_0`$, which may also depend on $`\lambda`$. This is possible because all numbers $`D`$ are bounded by $`CB`$ with $`C=C(r)`$. It is the reason why $`F`$ does not depend on $`a`$, and it gives the bound for $`M`$ in 10.10.

### 10.6 The Jacobi metric

Let $`\mathsf E=\frac12R^2`$. For $`x,v\inℍ`$ let
```math
D_x=\{p\inℍ:\mathsf H(p,x)\le\mathsf E\},\qquadℒ(x,v)=\max_{p\in D_x}p\cdot v .
```
$`D_x`$ is compact and strictly convex by (W3), and contains $`0`$ in its interior. For $`m\ge m_0`$
```math
\{|p|^2\le R^2+2\inf_{p'}\mathsf W(p',x)\}\subset D_x\subset\{|p|^2\le R^2+2\sup_{p'}\mathsf W(p',x)\}\subset\{|p|\le2R\},\qquad R|v|\leℒ(x,v)\le2R|v|.\qquad(10.19)
```
For a Lipschitz curve $`\gamma:[t_1,t_2]\toℍ`$ let $`ℒ(\gamma)=\intℒ(\gamma,\dot\gamma)dt`$; it does not depend on the (oriented) parametrization. Let $`\mathsf d(x,x')`$ be the infimum of $`ℒ(\gamma)`$ over the curves from $`x`$ to $`x'`$. "Curve" always means Lipschitz curve, "length" without addition means Euclidean length. $`ℒ`$ and $`\mathsf d`$ are in general not symmetric.

**Lemma 10.2.** *(i) For all $`x,x'`$ there is a curve from $`x`$ to $`x'`$ with $`ℒ(\gamma)=\mathsf d(x,x')`$ ("minimal curve"). (ii) If a curve which is not constant on any interval is locally minimizing (every interior point has a neighbouring arc around it which is minimal between its end points), then with a suitable parametrization it is smooth and it is the $`x`$-component of a solution $`(p,x)(\sigma)`$ of (10.12) with $`\mathsf H=\mathsf E`$, and $`p\cdot x'=ℒ(x,x')`$.* (Addition of 31 December 2026: the words "which is not constant on any interval" were missing. Without them the statement is false for a curve which stops at a corner. We apply it only to curves parametrized by the arc length, which do not stop.)

*Proof.* This is the Maupertuis–Jacobi principle. $`\partial D_x=\{\mathsf H(\cdot,x)=\mathsf E\}`$ is a smooth hypersurface with positive curvature, depending smoothly on $`x`$, and $`0`$ is an interior point of $`D_x`$. So $`ℒ`$ is a smooth Finsler metric with strongly convex indicatrices, complete by (10.19); this gives (i) and the smoothness in (ii). The geodesics are the projections of the orbits of the dual norm $`ℒ^*(x,p)=\inf\{\tau>0:p/\tau\in D_x\}`$ on $`\{ℒ^*=1\}=\{\mathsf H=\mathsf E\}`$. Two Hamiltonians which have the same regular energy surface have the same orbits on it up to parametrization, and here $`\partial_pℒ^*`$ and $`\partial_p\mathsf H`$ are both outer normals of $`D_x`$. $`\square`$

*Excess.* For a unit vector $`e\in U`$ we have $`|Re|=R`$, so $`Re\in D_x`$ for all $`x`$ and $`ℒ(x,v)\ge Re\cdot v`$. For a curve $`\gamma`$ from $`x`$ to $`x'`$ let
```math
ℰ_e(\gamma)=ℒ(\gamma)-R\,e\cdot(X(x')-X(x))\ \ge\ 0 .
```
The excess is additive under concatenation. Let $`\Pi_j=\{Q=0,\ q=\pi j\}`$, $`j\inℤ`$. For $`x\in\Pi_j`$ we have $`\mathsf W(\cdot,x)=0`$ and $`ℒ(x,v)=R|v|`$.

For $`Q\in V`$, $`v^\circ\in V\oplus U`$ let $`\Phi_Q(p_\perp)=\frac12|p_\perp|^2-\mathsf W_L(p_\perp,Q)`$ on $`V\oplus U`$ and $`ℒ^\circ(Q,v^\circ)=\max\{p_\perp\cdot v^\circ:\Phi_Q(p_\perp)\le\mathsf E\}`$. As $`\mathsf W_L`$ does not depend on $`\varpi`$, this is $`ℒ(x^\circ,v^\circ)`$ for all $`x^\circ=(Q,X,\pi j)`$.

**Lemma 10.3.** *Let $`m\ge m_0`$, $`x=(Q,X,q)`$, $`v=(v^\circ,\dot q)`$ with $`v^\circ=(\dot Q,\dot X)`$, and let $`e\in U`$ be a unit vector.*

*(a) $`ℒ(x,v)-Re\cdot v\ge c\mu\sin^2q\,|v|`$, and if $`|Q|\le r_1`$, then $`ℒ(x,v)-Re\cdot v\ge c\,c_*^2(|Q|^2+\sin^2q)|v|`$.*

*(b) If $`|Q|+|q-\pi j|\le\delta\le2`$, there are a curve from $`x`$ to $`\Pi_j`$ and a curve from $`\Pi_j`$ to $`x`$ with excess $`ℰ_e\le C\delta^2`$ and with displacement of $`X`$ equal to $`e`$.*

*(c) $`ℒ(x,v)\geℒ^\circ(Q,v^\circ)+c\mu\sin^2q\,|v^\circ|`$.*

*(d) If $`v^\circ\ne0`$, then $`ℒ(x,v)\leℒ^\circ(Q,v^\circ)+C\big(\mu\sin^2q\,|v^\circ|+\dot q^2/|v^\circ|\big)`$.*

*Proof.* (a) By (10.19) $`ℒ(x,v)\ge(R^2+2\inf_p\mathsf W)^{1/2}|v|\ge(R+c\inf_p\mathsf W)|v|`$, and $`Re\cdot v\le R|v|`$. We use (W1), (10.14) and $`c_*^2\le\mu`$; the last inequality follows from (10.14) and (W3), which give $`c_*^2|Q|^2\le\mathsf W_L\le\mu|Q|^2`$ for $`0<|Q|\le r_1`$.

(b) Take the straight path from $`x`$ to $`(0,X+e,\pi j)`$, parametrized by $`[0,1]`$. On it $`\mathsf W\le C\mu\delta^2`$ by (W1), (W3), and $`|v|^2\le1+2\delta^2`$. By (10.19) $`ℒ(x,v)\le(R^2+C\mu\delta^2)^{1/2}|v|\le R+C\delta^2`$, while $`Re\cdot v=R`$. The other curve is the straight path from $`(0,X-e,\pi j)`$ to $`x`$.

(c) For $`v^\circ=0`$ this is trivial. Let $`v^\circ\ne0`$ and let $`p^\circ`$ be the maximizer for $`ℒ^\circ(Q,v^\circ)`$; $`\Phi_Q(p^\circ)=\mathsf E`$, $`|p^\circ|\le2R`$. Let $`\tau=c'\mu\sin^2q`$ and $`p=(1+\tau)p^\circ`$. Then $`\mathsf H(p,x)=\Phi_Q(p)-\mathsf W_P(p,x)\le\mathsf E+C\tau-c\mu\sin^2q\le\mathsf E`$ if $`c'`$ is small. So $`ℒ(x,v)\ge p\cdot v=(1+\tau)ℒ^\circ(Q,v^\circ)`$, and $`ℒ^\circ(Q,v^\circ)\ge R|v^\circ|`$.

(d) Let $`p=p_\perp+\varpi k_P\in D_x`$. Then $`\Phi_Q(p_\perp)+10\varpi^2\le\mathsf E+C\mu\sin^2q`$. The function $`\Phi_Q`$ is convex, and at the maximizer $`p^\circ`$ we have $`\nabla\Phi_Q(p^\circ)=\frac{|\nabla\Phi_Q(p^\circ)|}{|v^\circ|}v^\circ`$. Here $`|\nabla\Phi_Q(p^\circ)|\ge R/4`$, because $`\mathsf E\le\Phi_Q(p^\circ)-\Phi_Q(0)\le\nabla\Phi_Q(p^\circ)\cdot p^\circ`$ and $`|p^\circ|\le2R`$; also $`|\nabla\Phi_Q(p^\circ)|\le3R`$. So $`v^\circ\cdot(p_\perp-p^\circ)\le\frac{|v^\circ|}{|\nabla\Phi_Q(p^\circ)|}(\Phi_Q(p_\perp)-\mathsf E)\le C|v^\circ|\mu\sin^2q-c|v^\circ|\varpi^2`$, and
```math
p\cdot v=p_\perp\cdot v^\circ+\varpi\dot q\leℒ^\circ(Q,v^\circ)+C|v^\circ|\mu\sin^2q-c|v^\circ|\varpi^2+\varpi\dot q,
```
which gives (d). $`\square`$

### 10.7 Subsolutions and test curves

*The pendulum function.* For $`|f|\le f_{\max}`$ let $`\varpi_f(q)\ge0`$ be the solution of
```math
10\,\varpi^2=\mu\,m_P(\varpi)(1+\varsigma f)\sin^2q,\qquad0\le\varpi\le\tfrac16.\qquad(10.20)
```
On $`[0,\frac16]`$ the truncation is inactive and $`m_P(\varpi)=(1-\varpi^2)(1-9\varpi^2)^3`$ is decreasing, so for $`m\ge m_0`$ the solution exists and is unique. With the smooth inverse function $`\varrho(z)=z/\sqrt{10}+O(z^3)`$ of $`\varpi\mapsto\sqrt{10}\,\varpi\,m_P(\varpi)^{-1/2}`$ we have $`\varpi_f(q)=\varrho\big(\sqrt{(1+\varsigma f)\mu}\,|\sin q|\big)`$. Let
```math
𝒮_f(q)=\int_0^q\varpi_f,\qquad S(f)=\int_0^\pi\varpi_f=2\int_{\pi/2}^\pi\varpi_f .
```
$`𝒮_f`$ is $`C^1`$ and increasing, and for $`m\ge m_0`$
```math
c\sqrt\mu|\sin q|\le\varpi_f(q)\le C\sqrt\mu|\sin q|,\qquad0.3\,\varsigma\sqrt\mu\,(f'-f)\le S(f')-S(f)\le0.35\,\varsigma\sqrt\mu\,(f'-f)\quad(f\le f'),\qquad(10.21)
```
because $`\frac{dS}{df}=\int_0^\pi\varrho'(\cdot)\frac{\varsigma\sqrt\mu\sin q}{2\sqrt{1+\varsigma f}}dq=\frac{\varsigma\sqrt\mu}{\sqrt{10}}(1+O(\mu+\varsigma))`$.

*The lock function.* $`𝒞_*(Q)=\frac12c_*\min(|Q|,r_1)^2`$; it is Lipschitz, and $`|\nabla𝒞_*|=c_*|Q|1_{|Q|<r_1}\le c_*`$ almost everywhere.

**Lemma 10.4.** *Let $`m\ge m_0`$, $`e\in𝔈`$, and let $`\gamma:[t_1,t_2]\toℍ`$ be a curve. Let $`f\in[-f_{\max},f_{\max}]`$ be such that $`f=-f_{\max}`$, or*
```math
\sum_bA_b(Re)\cos\varphi_b\ge f+10^{-3}a_*(e)\quad\text{along }\gamma .
```
*Then $`ℰ_e(\gamma)\ge|𝒮_f(q(t_2))-𝒮_f(q(t_1))|+|𝒞_*(Q(t_2))-𝒞_*(Q(t_1))|`$.*

*Proof.* Let $`\iota,\iota'\in\{\pm1\}`$ be the signs of the two differences. At a point $`x`$ of $`\gamma`$ with $`|Q|\ne r_1`$ let $`p=Re+\iota\varpi_f(q)k_P+\iota'\nabla𝒞_*(Q)`$. The three terms are orthogonal, and $`m_P(-\varpi)=m_P(\varpi)`$. By the choice of $`D_*`$ we have $`|A_b(p)-A_b(Re)|\le10^{-4}a_*(e)`$. So $`\sum_bA_b(p)\cos\varphi_b\ge f`$; for $`f=-f_{\max}`$ this holds because $`\sum_bA_b(Re)\le f_{\max}-4`$. By (10.20) and (10.14)
```math
\mathsf W(p,x)\ge\mu m_P(\varpi_f)(1+\varsigma f)\sin^2q+c_*^2|Q|^21_{|Q|< r_1}\ge10\varpi_f^2+\tfrac12|\nabla𝒞_*(Q)|^2,
```
so $`\mathsf H(p,x)\le\frac12R^2=\mathsf E`$, i.e. $`p\in D_x`$. Therefore $`ℒ(\gamma,\dot\gamma)\ge p\cdot\dot\gamma=Re\cdot\dot X+\iota\frac d{dt}𝒮_f(q)+\iota'\frac d{dt}𝒞_*(Q)`$ at almost all such times. At almost all times with $`|Q|=r_1`$ we have $`\frac d{dt}|Q|^2=0`$, and the same inequality holds with $`p=Re+\iota\varpi_fk_P`$. Integrate. $`\square`$

*Upper bounds.* For a point $`\mathsf g=(Q_0,X_0,\pi(l+\frac12))`$, $`l\inℤ`$, and a unit vector $`e\in U`$ let
```math
S_e^+(\mathsf g)=\inf\{ℰ_e(\gamma):\gamma\text{ from }\mathsf g\text{ to }\Pi_{l+1}\},\qquad S_e^-(\mathsf g)=\inf\{ℰ_e(\gamma):\gamma\text{ from }\Pi_l\text{ to }\mathsf g\}.
```

**Lemma 10.5.** *Let $`m\ge m_0`$, $`e\in𝔈`$, $`|Q_0|\le\rho_Q`$, $`f^*\in[-f_{\max},f_{\max}]`$ and $`\varrho_*\ge R`$ be such that*
```math
\sum_bA_b(Re)\cos\varphi_b\le f^*-10^{-3}a_*(e)\quad\text{at all points with }|Q|\le|Q_0|,\ X=X_0+\tau e,\ 0\le\tau\le\varrho_* .\qquad(10.22)
```
*Then $`S_e^+(\mathsf g)\le\frac12S(f^*)+C|Q_0|^2+Ce^{-c\sqrt\mu\varrho_*}`$. The same holds for $`S_e^-(\mathsf g)`$ if (10.22) holds for $`-\varrho_*\le\tau\le0`$. In particular*
```math
S_e^\pm(\mathsf g)\le\tfrac12S(f_{\max})+C|Q_0|^2 .\qquad(10.23)
```

*Proof.* Let $`q(\sigma)`$, $`\sigma\ge0`$, be the solution of $`q'=20\varpi-\mu m_P'(\varpi)(1+\varsigma f^*)\sin^2q`$ with $`\varpi=\varpi_{f^*}(q)`$, $`q(0)=\pi(l+\frac12)`$. As $`m_P'\le0`$ on $`[0,\frac16]`$, $`q'\ge20\varpi_{f^*}(q)\ge c\sqrt\mu|\sin q|`$; so $`q`$ increases to $`\pi(l+1)`$ and $`\pi(l+1)-q(\sigma)\le2e^{-c\sqrt\mu\sigma}`$. Consider the curve
```math
x(\sigma)=\big((1-\sigma)_+Q_0,\ X_0+R\sigma e,\ q(\sigma)\big),\qquad0\le\sigma\le\varrho_*/R .
```
Let $`p^*=Re+\varpi_{f^*}(q)k_P`$ and $`v_0=(0,Re,q')`$. Then $`v_0`$ is the gradient at $`p^*`$ of $`\mathsf H_*(p)=\frac12|p|^2-\mu m_P(\varpi)(1+\varsigma f^*)\sin^2q`$, and $`\mathsf H_*(p^*)=\mathsf E`$ by (10.20). We claim
```math
ℒ(x,x')\le p^*\cdot v_0+3|Q_0|^21_{\sigma\le1}.\qquad(10.24)
```
Let $`p\in D_x`$ and $`\mathsf H_1(p)=\frac12|p|^2-\mathsf W_P(p,x)`$. Then $`\mathsf H_1(p)\le\mathsf E+\mathsf W_L(p,x)\le\mathsf E+\mu|Q|^2`$. Moreover
```math
\mathsf H_1-\mathsf H_*=\mu m_P(\varpi)\varsigma\Big[f^*-\sum_bA_b(p)\cos\varphi_b(x)\Big]\sin^2q .
```
As $`A_b(p^*)=A_b(Re)`$, (10.22) gives $`\mathsf H_1(p^*)=\mathsf E+\Delta`$ with $`\Delta\ge c\,a_*(e)\mu\varsigma\sin^2q`$, and by (W1) $`\partial_p\mathsf H_1(p^*)=v_0+\zeta`$ with $`|\zeta|\le\kappa^{-C}\mu\varsigma\sin^2q`$. The Hessian of $`\mathsf H_1`$ is $`\ge\frac12`$. Hence
```math
v_0\cdot(p-p^*)\le\mathsf H_1(p)-\mathsf H_1(p^*)-\tfrac14|p-p^*|^2+|\zeta||p-p^*|\le\mu|Q|^2-\Delta-\tfrac14|p-p^*|^2+|\zeta||p-p^*| .
```
Since $`p^*\perp V`$, also $`p\cdot Q'\le|Q'||p-p^*|`$. Adding, and using $`(|\zeta|+|Q'|)y-\frac14y^2\le2|\zeta|^2+2|Q'|^2`$, we get $`p\cdot x'\le p^*\cdot v_0+\mu|Q|^2-\Delta+2|\zeta|^2+2|Q'|^2`$. Here $`2|\zeta|^2\le\kappa^{-C}\mu\varsigma\cdot\mu\varsigma\sin^2q\le\Delta`$ by (10.17), and $`|Q|,|Q'|\le|Q_0|1_{\sigma\le1}`$. This proves (10.24).

By (10.24) the excess of the curve is at most $`\int\varpi_{f^*}(q)q'd\sigma+3|Q_0|^2\le\frac12S(f^*)+3|Q_0|^2`$. Its end point has $`Q=0`$ and distance $`\le2e^{-c\sqrt\mu\varrho_*/R}`$ from $`\Pi_{l+1}`$, and we use Lemma 10.3(b). For $`S_e^-`$ we use the curve $`\big((1+\sigma)_+Q_0,X_0+R\sigma e,q(\sigma)\big)`$, $`-\varrho_*/R\le\sigma\le0`$, with the same differential equation for $`q`$; now $`q(\sigma)\to\pi l`$ as $`\sigma\to-\infty`$. Finally (10.22) holds for $`f^*=f_{\max}`$ and all $`\varrho_*`$, because $`\sum_bA_b(Re)\le f_{\max}-4`$ and $`a_*(e)\le A_2(Re)\le2`$. $`\square`$

### 10.8 The minimal excess functions

Let $`C_3=2C+1`$, where $`C`$ is the constant of (10.23).

**Lemma 10.6 (confinement).** *Let $`m\ge m_0`$ and $`e\in𝔈`$. Let $`\gamma`$ be a curve from $`x_1`$ to $`x_2`$ such that one of the following holds:*

*(A) $`q(x_1)=\pi(l+\frac12)`$, $`|Q(x_1)|\le\rho_Q`$, $`x_2\in\Pi_{l+1}`$ and $`ℰ_e(\gamma)\le\frac12S(f_{\max})+C_3\rho_Q^2`$;*

*(A') $`x_1\in\Pi_l`$, $`q(x_2)=\pi(l+\frac12)`$, $`|Q(x_2)|\le\rho_Q`$ and $`ℰ_e(\gamma)\le\frac12S(f_{\max})+C_3\rho_Q^2`$;*

*(B) $`q(x_1)=\pi(l+\frac12)`$, $`q(x_2)=\pi(l+\frac32)`$, $`|Q(x_1)|,|Q(x_2)|\le\rho_Q`$ and $`ℰ_e(\gamma)\le S(f_{\max})+C_3\rho_Q^2`$.*

*Then along $`\gamma`$ we have $`|Q|\le\kappa^4<r_1`$, and $`q`$ stays in the interval between $`q(x_1)`$ and $`q(x_2)`$ enlarged by $`0.1`$ on both sides.*

*Proof.* Let $`x`$ be a point of $`\gamma`$. We apply Lemma 10.4 with $`f=-f_{\max}`$ to the two arcs of $`\gamma`$ before and after $`x`$. Let $`h=𝒮_{-f_{\max}}(q(x))`$, $`h_i=𝒮_{-f_{\max}}(q(x_i))`$; in the cases (A), (A') $`h_2-h_1=\frac12S(-f_{\max})`$, in the case (B) $`h_2-h_1=S(-f_{\max})`$. We have $`|h-h_1|+|h_2-h|=h_2-h_1+2\mathrm{dist}(h,[h_1,h_2])`$, and $`𝒞_*(Q(x_i))\le\frac12c_*\rho_Q^2`$. By (10.21) $`S(f_{\max})-S(-f_{\max})\le C\varsigma\sqrt\mu\le C\rho_Q^2`$. So
```math
2\mathrm{dist}(h,[h_1,h_2])+2\,𝒞_*(Q(x))\le C\rho_Q^2 .
```
Hence $`\min(|Q(x)|,r_1)^2\le C\rho_Q^2/c_*\le C\kappa^{10}`$, i.e. $`|Q(x)|\le\kappa^4`$. If $`q(x)`$ were at distance $`>0.1`$ from the interval, then $`\mathrm{dist}(h,[h_1,h_2])\ge c\sqrt\mu\ge c\kappa^{1/5}`$ by (10.21), a contradiction to $`\rho_Q^2\le\kappa^{10}`$. $`\square`$

In particular, under (A) or (B) a point $`x`$ of $`\gamma`$ with $`|\sin q|\le\frac12`$ satisfies $`|q-\pi(l+1)|\le2|\sin q|`$; under (A') $`|q-\pi l|\le2|\sin q|`$.

**Lemma 10.7.** *Let $`D_1=2D_*+1`$ and $`m\ge m_0`$. Let $`\mathsf g,\mathsf g'`$ be points with $`q(\mathsf g)=\pi(l+\frac12)`$, $`q(\mathsf g')=\pi(l+\frac32)`$, $`|Q(\mathsf g)|,|Q(\mathsf g')|\le\rho_Q`$, and let $`e,e'\in𝔈`$.*

*(a) For every $`\varrho\ge\kappa^{-D_1}`$ there is a curve from $`\mathsf g`$ to $`\Pi_{l+1}`$ with $`ℰ_e\le S^+_e(\mathsf g)+\kappa^{-D_1}/\varrho`$ and with displacement of $`X`$ at most $`\varrho`$. The same holds for $`S_e^-(\mathsf g)`$ and curves from $`\Pi_l`$ to $`\mathsf g`$.*

*(b) If $`|e-e'|\le\kappa^{2D_1}`$, then $`|S^\pm_e(\mathsf g)-S^\pm_{e'}(\mathsf g)|\le2\kappa^{-D_1}|e-e'|^{1/2}`$.*

*(c) Let $`X(\mathsf g')-X(\mathsf g)=\ell'e`$ with $`\frac12\ell\le\ell'\le2\ell`$, where $`\ell=\kappa^{-M_1}`$, $`M_1\ge3D_1`$ and $`\kappa^{-D_1-1}\ell^{-1/3}\le\rho_Q^2`$. Then*
```math
|\mathsf d(\mathsf g,\mathsf g')-R\ell'-S_e^+(\mathsf g)-S_e^-(\mathsf g')|\le\kappa^{-D_1-1}\ell^{-1/3},
```
*and every minimal curve $`\gamma`$ from $`\mathsf g`$ to $`\mathsf g'`$ satisfies $`ℰ_e(\gamma)\le S(f_{\max})+C_3\rho_Q^2`$.*

*Proof.* (a) Let $`0<\delta'\le\rho_Q^2`$ and let $`\gamma`$ be a curve from $`\mathsf g`$ to $`\Pi_{l+1}`$ with $`ℰ_e(\gamma)\le S_e^+(\mathsf g)+\delta'`$. By (10.23) it is of type (A), so Lemma 10.6 applies. Let $`\delta_1\le\frac12`$ and let $`x`$ be the first point on $`\gamma`$ with $`|Q|^2+\sin^2q\le\delta_1^2`$. By Lemma 10.3(a) the arc before $`x`$ has length at most $`ℰ_e(\gamma)/(c\,c_*^2\delta_1^2)\le c_*^{-2}\delta_1^{-2}`$, since $`ℰ_e(\gamma)\le C\sqrt\mu`$. At $`x`$ we have $`|Q|+|q-\pi(l+1)|\le3\delta_1`$. We replace the rest of $`\gamma`$ by the curve of Lemma 10.3(b). The new curve has excess $`\le S_e^+(\mathsf g)+\delta'+C\delta_1^2`$ and displacement at most $`c_*^{-2}\delta_1^{-2}+1`$. Take $`\delta_1^2=2c_*^{-2}/\varrho`$ and $`\delta'`$ small.

(b) For the curve $`\gamma`$ of (a) we have $`S^+_{e'}(\mathsf g)\leℰ_{e'}(\gamma)\leℰ_e(\gamma)+R|e-e'|\varrho\le S_e^+(\mathsf g)+\kappa^{-D_1}/\varrho+|e-e'|\varrho`$. Take $`\varrho=|e-e'|^{-1/2}`$ and exchange $`e`$ and $`e'`$.

(c) *Upper bound.* Let $`\varrho=\ell^{1/3}`$. Take the curves of (a) for $`S_e^+(\mathsf g)`$ and $`S_e^-(\mathsf g')`$, with end point $`(0,X(\mathsf g)+\Delta_1,\pi(l+1))`$ and initial point $`(0,X(\mathsf g')+\Delta_2,\pi(l+1))`$, $`|\Delta_i|\le\varrho`$, and join these points by a straight segment in $`\Pi_{l+1}`$. On $`\Pi_{l+1}`$ the metric is $`R|v|`$. With $`\Delta=\Delta_2-\Delta_1`$ the excess of the segment is $`R\big(|\ell'e+\Delta|-e\cdot(\ell'e+\Delta)\big)\le R|\Delta|^2/\ell'\le\varrho^2/\ell`$. In total $`ℰ_e\le S^+_e(\mathsf g)+S_e^-(\mathsf g')+2\kappa^{-D_1}/\varrho+\varrho^2/\ell`$. With (10.23) we get the bound for $`ℰ_e(\gamma)`$ of a minimal curve.

*Lower bound.* Let $`\gamma`$ be a minimal curve from $`\mathsf g`$ to $`\mathsf g'`$. It is of type (B), its length is at least $`\ell'`$, and $`ℰ_e(\gamma)\le1`$. By Lemma 10.3(a) there is a point $`x`$ on $`\gamma`$ with $`|Q|^2+\sin^2q\le\kappa^{-D_1}/\ell`$, and there $`|Q|+|q-\pi(l+1)|\le3(\kappa^{-D_1}/\ell)^{1/2}`$. By Lemma 10.3(b) we can go from $`x`$ to $`\Pi_{l+1}`$ and from $`\Pi_{l+1}`$ to $`x`$ with excess $`\le C\kappa^{-D_1}/\ell`$. So $`S_e^+(\mathsf g)+S^-_e(\mathsf g')\leℰ_e(\gamma)+C\kappa^{-D_1}/\ell`$. $`\square`$

The next lemma is the heart of the matter: the cost of crossing from $`\Pi_l`$ to $`\Pi_{l+1}`$ depends on the place $`X`$ of the crossing. The dependence comes from the coupling, and its amplitude is at least of the order $`a_*(e)\,\varsigma\sqrt\mu`$. Let
```math
𝒳=\{X\in U:\ \varphi_1(0,X),\varphi_2(0,X)\in\pi+2\piℤ\}.
```
By (10.16) $`𝒳`$ is a translate of the rectangular lattice $`\frac{2\pi}{\kappa_1}ℤ\,\hat e_1+\frac{2\pi}{\kappa_2}ℤ\,\hat e_2`$.

**Lemma 10.8.** *There is an absolute constant $`c_4>0`$ such that for $`m\ge m_0`$ the following holds. Let $`e\in𝔈`$, $`X^\circ\in𝒳`$, $`\mathsf g^\circ=(0,X^\circ,\pi(l+\frac12))`$, and $`\mathsf g=(Q_0,X_0,\pi(l+\frac12))`$ with $`|Q_0|\le\rho_Q`$ and*
```math
|Q_0|\ge\tfrac12\rho_Q\qquad\text{or}\qquad\max_{b=1,2}\big(1+\cos\varphi_b(0,X_0)\big)\ge0.05 .
```
*Then $`S_e^\pm(\mathsf g)\ge S_e^\pm(\mathsf g^\circ)+c_4\,a_*(e)\,\varsigma\sqrt\mu`$.*

*Proof.* We treat $`S_e^+`$; the changes for $`S_e^-`$ are given at the end.

*Upper bound for $`\mathsf g^\circ`$.* Let $`\varrho_*=\kappa^{-1/2}`$. On the ray $`Q=0`$, $`X=X^\circ+\tau e`$, $`0\le\tau\le\varrho_*`$, we have $`|\varphi_b-\varphi_b(0,X^\circ)|\le\kappa_b\varrho_*`$, so $`1+\cos\varphi_b\le\frac12\kappa_b^2\varrho_*^2`$. By (10.16) $`\kappa_1^2\varrho_*^2\le CB^2\kappa^{4r-1}\le CB^2\kappa\,\sin^2\alpha`$ for $`e=e(\alpha)\in𝔈`$, and $`\kappa_2^2\varrho_*^2\le CB^2\kappa`$. With $`A_1(Re)\le C`$, $`\sin^2\alpha\le Ca_*(e)`$ and $`A_2(Re)\le Ca_*(e)`$ we get
```math
\sum_bA_b(Re)\cos\varphi_b=f_e+\sum_bA_b(Re)(1+\cos\varphi_b)\le f_e+CB^2\kappa\,a_*(e)\le f_e+10^{-3}a_*(e).
```
Lemma 10.5 with $`f^*=f_e+2\cdot10^{-3}a_*(e)`$ gives
```math
S^+_e(\mathsf g^\circ)\le\tfrac12S\big(f_e+0.002\,a_*(e)\big)+Ce^{-c\sqrt\mu\,\kappa^{-1/2}} .\qquad(10.25)
```

*Case 1: $`|Q_0|\ge\frac12\rho_Q`$.* Lemma 10.4 with $`f=-f_{\max}`$ gives
```math
S_e^+(\mathsf g)\ge\tfrac12S(-f_{\max})+𝒞_*(Q_0)\ge\tfrac12S(-f_{\max})+\tfrac18c_*\rho_Q^2=\tfrac12S(-f_{\max})+f_{\max}\,\varsigma\sqrt\mu .
```
By (10.23) and (10.21) $`S_e^+(\mathsf g^\circ)\le\frac12S(f_{\max})\le\frac12S(-f_{\max})+0.35f_{\max}\,\varsigma\sqrt\mu`$. As $`f_{\max}\ge4`$ and $`a_*(e)\le2`$, the claim follows.

*Case 2: $`1+\cos\varphi_b(0,X_0)\ge0.05`$ for one $`b`$.* Let $`0<\delta'\le\rho_Q^2`$ and let $`\gamma=(y,q)`$, $`y=(Q,X)`$, be a curve from $`\mathsf g`$ to $`\Pi_{l+1}`$ with $`ℰ_e(\gamma)\le S_e^+(\mathsf g)+\delta'`$. It is of type (A) in Lemma 10.6. Let $`\mathsf l(t)=\int_0^t|\dot y|`$ and $`\omega(t)=|q(t)-\pi(l+1)|\le\frac\pi2+0.1`$, so $`|\sin q|\ge\frac12\omega`$ along $`\gamma`$.

*Claim.* Let $`t_1`$ be a time with $`\omega(t_1)^2\ge\delta'`$, and let $`t_2>t_1`$ be the first time with $`\omega(t_2)=\frac12\omega(t_1)`$. Then $`\mathsf l(t_2)-\mathsf l(t_1)\le C_5/\mu`$, with $`C_5=C`$.

Suppose that this is false. Define $`\tilde\gamma`$ as follows. It agrees with $`\gamma`$ up to $`t_1`$. For $`t\ge t_1`$ it has the same component $`y(t)`$, while $`\tilde q`$ is an affine function of $`\mathsf l`$ which goes from $`q(t_1)`$ to $`\pi(l+1)`$ while $`\mathsf l`$ increases by $`1`$ (note $`C_5/\mu>1`$), and $`\tilde q=\pi(l+1)`$ afterwards. Then $`\tilde\gamma`$ is also a curve from $`\mathsf g`$ to $`\Pi_{l+1}`$ with the same end point. By Lemma 10.3(d), with $`\delta=\omega(t_1)`$,
```math
\int_{t\ge t_1}ℒ(\tilde\gamma,\dot{\tilde\gamma})\le\int_{t\ge t_1}ℒ^\circ(Q,\dot y)\,dt+C\delta^2 .
```
(At times with $`\dot y=0`$ also $`\dot{\tilde q}=0`$.) On the other hand $`\omega\ge\frac12\delta`$ on $`[t_1,t_2]`$, and Lemma 10.3(c) gives
```math
\int_{t\ge t_1}ℒ(\gamma,\dot\gamma)\ge\int_{t\ge t_1}ℒ^\circ(Q,\dot y)\,dt+c\mu\,\frac{\delta^2}{16}\,\frac{C_5}\mu .
```
So $`ℰ_e(\tilde\gamma)\leℰ_e(\gamma)-(cC_5/16-C)\delta^2\leℰ_e(\gamma)-2\delta^2`$ if $`C_5`$ is large. But $`ℰ_e(\tilde\gamma)\ge S_e^+(\mathsf g)\geℰ_e(\gamma)-\delta'\geℰ_e(\gamma)-\delta^2`$, a contradiction. This proves the claim.

Let $`n=\lfloor c_8\mu/(B\kappa)\rfloor`$ with a small $`c_8=c`$. Applying the claim at most $`n`$ times we find a time $`t^*`$ with
```math
\mathsf l(t^*)\le nC_5/\mu\le\frac{c_8C_5}{B\kappa},\qquad\omega(t^*)\le\max(2^{1-n},\sqrt{\delta'}) .
```
By (10.16) $`\kappa_1,\kappa_2\le CB\kappa`$. So for $`t\le t^*`$ we have $`|\varphi_b(0,X(t))-\varphi_b(0,X_0)|\le\kappa_b\,\mathsf l(t^*)\le Cc_8C_5\le0.01`$ if $`c_8`$ is small, and $`|4Y_b\cdot Q(t)|\le C\kappa^4\le0.001`$ by Lemma 10.6. Hence $`1+\cos\varphi_b\ge0.05-0.011`$ and
```math
\sum_{b'}A_{b'}(Re)\cos\varphi_{b'}\ge f_e+0.03\,A_b(Re)\ge f_e+0.03\,a_*(e)\qquad(t\le t^*).
```
Lemma 10.4 on $`[0,t^*]`$ with $`f=f_e+0.029\,a_*(e)`$, and $`ℰ_e\ge0`$ on the rest, give
```math
ℰ_e(\gamma)\ge𝒮_f(q(t^*))-𝒮_f(\pi(l+\tfrac12))\ge\tfrac12S(f)-C\sqrt\mu\,\omega(t^*)^2 .
```
Let $`\delta'\to0`$: $`S_e^+(\mathsf g)\ge\frac12S\big(f_e+0.029\,a_*(e)\big)-C\sqrt\mu\,4^{-n}`$. With (10.25) and (10.21)
```math
S_e^+(\mathsf g)-S_e^+(\mathsf g^\circ)\ge\tfrac12\cdot0.3\cdot0.027\,a_*(e)\,\varsigma\sqrt\mu-C\sqrt\mu\,4^{-n}-Ce^{-c\sqrt\mu\,\kappa^{-1/2}}\ge0.003\,a_*(e)\,\varsigma\sqrt\mu .
```
The last step holds for $`m\ge m_0`$, because $`\mu/\kappa\ge\kappa^{-3/5}`$ and $`\sqrt\mu\,\kappa^{-1/2}\ge\kappa^{-3/10}`$, whereas $`a_*(e)\varsigma\sqrt\mu\ge\kappa^{\beta+C}`$: here we use that the pendulum is much faster than the phases $`\varphi_b`$.

*The function $`S_e^-`$.* The upper bound for $`\mathsf g^\circ`$ and Case 1 are the same. In Case 2 let $`\gamma`$ be a curve from $`\Pi_l`$ to $`\mathsf g`$ with $`ℰ_e(\gamma)\le S_e^-(\mathsf g)+\delta'`$, $`\omega=|q-\pi l|`$, $`t_1`$ a time with $`\omega(t_1)^2\ge\delta'`$, and $`t_2<t_1`$ the last time before $`t_1`$ with $`\omega(t_2)=\frac12\omega(t_1)`$. If $`\mathsf l(t_1)-\mathsf l(t_2)>C_5/\mu`$, let $`\tilde q=\pi l`$ as long as $`\mathsf l\le\mathsf l(t_1)-1`$ and let $`\tilde q`$ be affine in $`\mathsf l`$ from there to $`q(t_1)`$. Lemma 10.3(c),(d) are pointwise in $`v`$ and do not use a symmetry of $`ℒ`$, so the same estimates result. $`\square`$

### 10.9 A chain of crossings

*Directions and gates.* For $`0\le l\le N_0`$ let $`e(\alpha_{(l)})`$ be the direction with the angle $`\alpha_{(l)}=\alpha_0+l\delta_e`$; so $`\alpha_{(0)}=\alpha_0`$ and $`\alpha_{(N_0)}=\alpha_1`$. By (10.16) every point of $`U`$ has distance $`\le C/\kappa_1`$ from $`𝒳`$. Choose $`X_0^\circ\in𝒳`$, let $`\hat X_0=X_0^\circ`$, $`\hat X_{l+1}=\hat X_l+\ell e(\alpha_{(l)})`$, and let $`X_l^\circ\in𝒳`$ with $`|X_l^\circ-\hat X_l|\le C/\kappa_1`$. Let $`\mathsf g_l^\circ=(0,X_l^\circ,\pi(l+\frac12))`$, $`0\le l\le N_0`$, and
```math
G_l=\big\{(Q,X,\pi(l+\tfrac12)):|Q|\le\rho_Q,\ |\varphi_b(0,X)-\varphi_b(0,X_l^\circ)|\le1\ (b=1,2)\big\}\ (1\le l\le N_0-1),\quad G_0=\{\mathsf g_0^\circ\},\ G_{N_0}=\{\mathsf g_{N_0}^\circ\}.
```
For $`\mathsf g_l\in G_l`$ we have $`|X(\mathsf g_l)-X_l^\circ|\le C/\kappa_1`$. So, if $`\kappa_1\ell`$ is large,
```math
X(\mathsf g_{l+1})-X(\mathsf g_l)=\ell_le_l,\quad\ell_l\in[\tfrac12\ell,2\ell],\quad|e_l-e(\alpha_{(l)})|\le\frac C{\kappa_1\ell},\quad|e_l-e_{l-1}|\le\delta_e+\frac C{\kappa_1\ell},\qquad(10.26)
```
with unit vectors $`e_l`$; and $`e_l\in𝔈`$ if $`C/(\kappa_1\ell)\le\frac14\alpha_0`$. Let $`(\mathsf g_l)`$ be a minimum of the continuous function $`ℱ_*(\mathsf g_1,\dots,\mathsf g_{N_0-1})=\sum_{l=0}^{N_0-1}\mathsf d(\mathsf g_l,\mathsf g_{l+1})`$ on the compact set $`\prod G_l`$, with $`\mathsf g_0=\mathsf g_0^\circ`$, $`\mathsf g_{N_0}=\mathsf g_{N_0}^\circ`$, and let $`\gamma_l`$ be a minimal curve from $`\mathsf g_l`$ to $`\mathsf g_{l+1}`$.

*The choice of $`M_1`$.* Let $`M_1=D`$ be so large that for $`m\ge m_0`$: (i) $`M_1\ge3D_1`$; (ii) $`C/(\kappa_1\ell)\le\min(\kappa^{2D_1},\frac14\alpha_0)`$ and $`\kappa_1\ell\geq C`$; (iii) $`\kappa^{-D_1-1}\ell^{-1/3}\le\rho_Q^2`$; (iv) $`C\kappa^{-D_1-1}\ell^{-1/3}+C\kappa^{-D_1}(\kappa_1\ell)^{-1/2}+C/(\kappa_1^2\ell)\le\frac12c_4a_{**}\varsigma\sqrt\mu`$. This is possible, because $`\kappa_1`$, $`\alpha_0`$, $`\rho_Q^2`$ and $`a_{**}\varsigma\sqrt\mu`$ are $`\ge\kappa^{\beta+C}`$, and $`\beta=D`$.

**Step 1: the minimum is attained in the interior.** *For $`1\le l\le N_0-1`$ we have $`|Q(\mathsf g_l)|<\frac12\rho_Q`$ and $`|\varphi_b(0,X(\mathsf g_l))-\varphi_b(0,X_l^\circ)|<\frac12`$ for $`b=1,2`$.*

Suppose that this fails for some $`l`$. Then either $`|Q(\mathsf g_l)|\ge\frac12\rho_Q`$, or $`|\varphi_b(0,X(\mathsf g_l))-\varphi_b(0,X_l^\circ)|\in[\frac12,1]`$ for one $`b`$ and then $`1+\cos\varphi_b(0,X(\mathsf g_l))\ge1-\cos\frac12>0.05`$. In both cases Lemma 10.8 applies to $`\mathsf g=\mathsf g_l`$ and $`\mathsf g^\circ=\mathsf g_l^\circ`$. We replace $`\mathsf g_l`$ by $`\mathsf g_l^\circ`$. The directions $`e_{l-1},e_l`$ change by at most $`C/(\kappa_1\ell)`$, and the new directions are in $`𝔈`$. By Lemma 10.7(c),(b) the sum $`ℱ_*`$ decreases by at least
```math
\big[S_{e_{l-1}}^-(\mathsf g_l)-S_{e_{l-1}}^-(\mathsf g_l^\circ)\big]+\big[S_{e_l}^+(\mathsf g_l)-S_{e_l}^+(\mathsf g_l^\circ)\big]-R\,|\Delta𝔩|-\mathrm{err},\qquad\mathrm{err}\le C\kappa^{-D_1-1}\ell^{-1/3}+C\kappa^{-D_1}(\kappa_1\ell)^{-1/2},
```
where $`\Delta𝔩`$ is the difference of the values of $`𝔩(X)=|X-X(\mathsf g_{l-1})|+|X(\mathsf g_{l+1})-X|`$ at $`X(\mathsf g_l)`$ and $`X_l^\circ`$. The conditions on $`X`$ in the definition of $`G_l`$ are convex, so the segment between these points satisfies them, and the gradient of $`𝔩`$ on it is a difference of two unit vectors as in (10.26). So by (10.18)
```math
|\Delta𝔩|\le\Big(\delta_e+\frac C{\kappa_1\ell}\Big)\frac C{\kappa_1}\le C'c_6\,a_{**}\varsigma\sqrt\mu+\frac{C'}{\kappa_1^2\ell} .
```
By Lemma 10.8 each of the two brackets is $`\ge c_4a_{**}\varsigma\sqrt\mu`$. We choose $`c_6=c`$ such that $`RC'c_6\le\frac12c_4`$. By (iv) the terms with negative powers of $`\ell`$ together are $`\le\frac12c_4a_{**}\varsigma\sqrt\mu`$. So $`ℱ_*`$ decreases, a contradiction.

**Step 2: crossing points.** *Let $`1\le l\le N_0-1`$. All points of $`\gamma_{l-1}`$ and of $`\gamma_l`$ with $`q=\pi(l+\frac12)`$ are in the relative interior of $`G_l`$.*

Let $`\mathsf g'`$ be such a point on $`\gamma_l`$ (for $`\gamma_{l-1}`$ the argument is symmetric). Let $`\gamma'`$ be the arc of $`\gamma_l`$ from $`\mathsf g_l`$ to $`\mathsf g'`$. By Lemma 10.7(c) $`ℰ_{e_l}(\gamma_l)\le S(f_{\max})+C_3\rho_Q^2`$, and by Lemma 10.4 with $`f=-f_{\max}`$ the excess of the arc from $`\mathsf g'`$ to $`\mathsf g_{l+1}`$ is at least $`S(-f_{\max})`$. So $`ℰ_{e_l}(\gamma')\le C\rho_Q^2`$. By Lemma 10.4, applied to the parts of $`\gamma'`$, $`|𝒮_{-f_{\max}}(q)-𝒮_{-f_{\max}}(\pi(l+\frac12))|\le C\rho_Q^2`$ along $`\gamma'`$. By (10.21) and $`\rho_Q^2\le\kappa^{10}`$ this implies $`|q-\pi(l+\frac12)|\le0.1`$ along $`\gamma'`$, so $`\sin^2q\ge\frac12`$. Now Lemma 10.3(a) shows that the length of $`\gamma'`$ is at most $`C\rho_Q^2/\mu\le\frac14\rho_Q`$, since $`\rho_Q\le\kappa^5`$ and $`\mu\ge\kappa^{2/5}`$. With Step 1 we get $`|Q(\mathsf g')|<\rho_Q`$ and $`|\varphi_b(0,X(\mathsf g'))-\varphi_b(0,X_l^\circ)|<\frac12+C\rho_Q<1`$.

**Step 3: the concatenation is an orbit.** Let $`1\le l\le N_0-1`$ and let $`\hat\gamma`$ be the concatenation of $`\gamma_{l-1}`$ and $`\gamma_l`$. Let $`\gamma'`$ be a curve from $`\mathsf g_{l-1}`$ to $`\mathsf g_{l+1}`$ which is uniformly close to $`\hat\gamma`$. As $`q(\mathsf g_{l-1})<\pi(l+\frac12)<q(\mathsf g_{l+1})`$, there is a point $`\mathsf g''`$ on $`\gamma'`$ with $`q(\mathsf g'')=\pi(l+\frac12)`$. By Step 2 and compactness $`\mathsf g''\in G_l`$ if $`\gamma'`$ is close enough to $`\hat\gamma`$. Hence
```math
ℒ(\gamma')\ge\mathsf d(\mathsf g_{l-1},\mathsf g'')+\mathsf d(\mathsf g'',\mathsf g_{l+1})\ge\mathsf d(\mathsf g_{l-1},\mathsf g_l)+\mathsf d(\mathsf g_l,\mathsf g_{l+1})=ℒ(\hat\gamma),
```
because $`(\mathsf g_l)`$ is a minimum of $`ℱ_*`$. So $`\hat\gamma`$ is minimal among all nearby curves with the same end points. In particular every sufficiently short arc of $`\hat\gamma`$ is minimal between its end points: by (10.19) a curve between the end points of an arc of length $`\delta'`$ on which $`ℒ`$ has a smaller value than on this arc has Euclidean length at most $`2\delta'`$; if the arc is replaced by this curve, the new curve is uniformly close to $`\hat\gamma`$ for small $`\delta'`$. Therefore the concatenation $`\Gamma`$ of $`\gamma_0,\dots,\gamma_{N_0-1}`$ is locally minimizing. By Lemma 10.2, $`\Gamma`$ is the $`x`$-component of a solution $`(p(\sigma),x(\sigma))`$, $`0\le\sigma\le\sigma_1`$, of the truncated system (10.12) with $`\mathsf H=\mathsf E`$.

### 10.10 Conclusion

*Bounds along the orbit.* Let $`0\le l\le N_0-1`$ and consider the arc $`\gamma_l`$ of $`\Gamma`$. Let $`\hat p=Re_l+\varpi_{-f_{\max}}(q)k_P`$; by the proof of Lemma 10.4 $`\hat p\in D_x`$, i.e. $`\mathsf H(\hat p,x)\le\mathsf E=\mathsf H(p,x)`$. Since $`x'=\partial_p\mathsf H(p,x)`$ and the Hessian of $`\mathsf H(\cdot,x)`$ is $`\ge\frac12`$, we have $`(p-\hat p)\cdot x'\ge\frac14|p-\hat p|^2`$. As $`p\cdot x'=ℒ(x,x')`$, integration over $`\gamma_l`$ gives, with Lemma 10.7(c) and (10.21),
```math
\tfrac14\int_{\gamma_l}|p-\hat p|^2d\sigma\leℒ(\gamma_l)-Re_l\cdot\big(X(\mathsf g_{l+1})-X(\mathsf g_l)\big)-S(-f_{\max})=ℰ_{e_l}(\gamma_l)-S(-f_{\max})\le C\rho_Q^2 .
```
The function $`\Delta(\sigma)=(|p_V|^2+|p_U-Re_l|^2)^{1/2}\le|p-\hat p|`$ is $`\le1`$ and has Lipschitz constant $`\le1`$ in $`\sigma`$, because $`|p'|=|\partial_x\mathsf W|\le1`$. The $`\sigma`$-length of $`\gamma_l`$ is at least $`1`$, since $`|x'|\le1`$ and the length of $`\gamma_l`$ is at least $`\frac12\ell`$. Hence $`(\max\Delta)^3\le C\int\Delta^2\le C\rho_Q^2`$, and so by (10.17)
```math
|p_V|+|p_U-Re_l|\le C\rho_Q^{2/3}\le\tfrac12\kappa^{2r+1}\qquad\text{on }\gamma_l.\qquad(10.27)
```
From $`\mathsf H=\mathsf E`$ we get $`10\varpi^2=\frac12R^2-\frac12|p_U|^2-\frac12|p_V|^2+\mathsf W\le C\kappa^{2r+1}+C\mu`$, so $`|\varpi|\le0.1`$.

*The truncation is inactive.* On $`\gamma_l`$ we have $`J=J^0+Re_l+(p-Re_l)`$ with $`e_l\in𝔈`$. So for $`\nu\in𝒞`$ the definition of $`J_\nu^\pm`$, (10.27) and (10.11) give $`\frac12J_\nu^-\le J_\nu\le2J_\nu^+`$; and on $`S_{-1}`$ the components of $`J`$ are in $`[0.7,1.3]`$. Hence $`(p,x)`$ is a solution of the original system (10.12), without truncation, and all $`J_\nu`$ are positive. Adding the constants and solving the trivial equations for the remaining angles, we obtain a solution of (10.8), $`0\le\sigma\le\sigma_1`$.

*The direction of time.* $`\mathsf H`$ is an even function of $`x`$. So with $`(p,x)(\sigma)`$ also $`(p(-\sigma),-x(-\sigma))`$, $`-\sigma_1\le\sigma\le0`$, is a solution. As $`\sigma=-\lambda\varepsilon^2t`$, we use the first solution if $`\lambda<0`$ and the second one if $`\lambda>0`$. In both cases we get a solution $`w(t)`$, $`0\le t\le T=\sigma_1/(|\lambda|\varepsilon^2)`$, of the system with Hamiltonian $`\Lambda+Z_4+P`$ with $`|w_\nu|^2=\varepsilon^2J_\nu`$ for $`\nu\in𝒜\setminus\{s\}`$, $`|w_s|^2=\varepsilon^2\mathsf j`$, $`w_\nu=0`$ otherwise, *which starts with $`J`$ near $`J^0+Re(\alpha_0)`$ and ends with $`J`$ near $`J^0+Re(\alpha_1)`$.*

*Change of the action of the mode $`\nu_1`$.* $`\nu_1=2r+16`$. By (10.10), (10.26), (10.27) and (ii), at $`t=0`$ $`J_{\nu_1}\le R\sin(2\alpha_0)\,\xi_3/|E_2|+\kappa^{2r+1}\leq C\alpha_0`$, and at $`t=T`$ $`J_{\nu_1}\ge R\sin(\tfrac{\pi}{5})\,\xi_3/|E_2|-\kappa^{2r+1}\ge2c_r`$ with some $`c_r>0`$ depending only on $`r`$. So $`J_{\nu_1}(T)-J_{\nu_1}(0)\ge c_r`$ for $`m\ge m_0`$.

*Time.* By convexity $`\mathsf E\le\mathsf H(p,x)-\mathsf H(0,x)\le x'\cdot p`$ and $`|p|\le2R`$, so $`|x'|\ge R/4`$. The length of $`\gamma_l`$ is at most $`ℒ(\gamma_l)/R\le(R\ell_l+1)/R\le3\ell`$. So $`\sigma_1\le12N_0\ell/R`$. By (10.18) $`N_0\le2(c_6\kappa_1a_{**}\varsigma\sqrt\mu)^{-1}\le\kappa^{-\beta-C}`$. As $`\kappa^{-1}\le\varepsilon^{-80}`$, we get
```math
T=\frac{\sigma_1}{|\lambda|\varepsilon^2}\le\varepsilon^{-M},\qquad M=80(\beta+M_1+C)+3 .
```
$`\beta`$ and $`M_1`$ are bounded by a constant which depends only on $`r`$ times $`B\le e^{ad/r}+4`$, so $`M\le C_re^{ad/r}=C_re^{(1+9/r)a}`$.

*Data.* At $`t=0`$ we have $`J_\nu\le C(J^0+Re(\alpha_0))_\nu`$ for all $`\nu\in𝒜\setminus\{s\}`$, by (10.10), (10.27), (10.11) and since the angle of $`e_0`$ is at most $`2\alpha_0`$. We claim
```math
J_\nu\le C_B\,e^{-2a'|\nu|}=C_BB^{-2r|\nu|/d}\qquad(\nu\in𝒜,\ t=0).\qquad(10.28)
```
For $`\nu=s`$ this is the definition of $`\mathsf j`$, and on $`S_{-1}`$ it is trivial. *Cells:* in the cell number $`u`$ we have $`|\nu|\le(u+1)\frac d2`$ (for odd $`u`$ it is $`I_t`$ with $`t=\frac{u-1}2`$ and $`|\nu|\le(t+1)d`$; for even $`u`$ it is $`I_{-u/2}`$ and $`|\nu|\le\frac{ud}2`$). So $`B^{-2r|\nu|/d}\ge B^{-(u+1)r}=B^{-2r}B^{-(u-1)r}`$. *Stations:* on $`S_t`$, $`0\le t\le m`$, $`|\nu|\le(t+1)d`$ and $`B^{-2r|\nu|/d}\ge B^{-2r}B^{-2rt}`$. *Nodes:* here the smallness of $`\alpha_0`$ is used. $`J_{\nu_t}\le C\alpha_0B^{-(t-1)}=CB^{-(2r-1)m-t+1}`$ and $`B^{-2r|\nu_t|/d}\ge B^{-2r(t+1)}`$. The quotient of these two numbers is at most
```math
C\,B^{-(2r-1)m-t+1+2rt+2r}=C\,B^{2r+1-(2r-1)(m-t)}\le C\,B^{2r+1}\qquad(1\le t\le m).
```
This proves (10.28). Hence $`|w_\nu(0)|\le C_B\,\varepsilon\,e^{-a'|\nu|}`$ and $`|w(0)|_a:=\sum|w_\nu(0)|e^{a|\nu|}\le C(a)\varepsilon`$, because $`a<a'`$.

*Return to $`u`$.* For $`0\le t\le T`$ we have $`J_\nu\le2J_\nu^+`$ on $`𝒞`$, as we have seen above. By (10.10) and (10.2) this is $`\le3B^{-(u-1)r}`$ on the cell number $`u`$, $`\le6B^{-2rt'}`$ on $`S_{t'}`$ and $`\le CB^{-(t'-1)}`$ at $`\nu_{t'}`$. Moreover $`J_\nu\le1.3`$ on $`S_{-1}`$ and $`J_s=\mathsf j=B^{-2r|s|/d}`$. The frequencies in the cell number $`u`$, in $`S_{t'}`$ and $`\nu_{t'}`$ are $`\le C(u+1)`$ and $`\le C(t'+1)`$ in modulus. So $`\sum_\nu\langle\nu\rangle^2|w_\nu(t)|^2\le C(a)\varepsilon^2`$, i.e. $`w(t)`$ stays in a ball of radius $`C(a)\varepsilon`$ of $`H^1`$ (although it leaves the strip class). Let $`u=\Phi(w)`$; this is therefore a solution for the Hamiltonian $`H_\lambda+F`$ on $`[0,T]`$. $`\Phi`$ is the time one map of $`\chi\in𝒫_2`$, and by (1.1) $`|X_\chi(w)|_a\le C|w|_a^3`$; so $`|u(0)|_a\le2C(a)\varepsilon`$. Finally $`\big||u_{\nu_1}|^2-|w_{\nu_1}|^2\big|\le C(a)\varepsilon^4`$ at the times $`0`$ and $`T`$, and $`|w_{\nu_1}(T)|^2-|w_{\nu_1}(0)|^2\ge(2c_r-C\alpha_0)\varepsilon^2\ge\frac32c_r\varepsilon^2`$ for $`m\ge m_0`$, by the two bounds for $`J_{\nu_1}`$ above. So (7.7) holds with $`c_1=c_r`$ for small $`\varepsilon`$. This proves Theorem 6 for all $`\varepsilon\le\varepsilon_0(a)`$, with $`r=\lceil9/\delta\rceil`$. $`\square`$
