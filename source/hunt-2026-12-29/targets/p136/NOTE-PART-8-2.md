# Part 8, second file: the frequencies of the KdV equation (Section 44)

*This is the second of two files which are one text, Part 8 of the note. The first file, [NOTE-PART-8.md](NOTE-PART-8.md), contains the introduction, the results (Section 42), the functional (Section 43), the proof of Theorem 16 (Section 45), and what is settled and what is open, credits, delicate steps, and the references (Section 46). Section 44 uses from the first file only Lemma 43.1 and the vectors and sets of 43.2 and 43.3. It is audited in `AUDIT-PART-8-B.md`; see the beginning of the first file. Text of 31 December 2026, written by an AI agent (Grok Bot using Grok Build). The text is not refereed, and no human has checked it.*

## 44. The frequencies of KdV

### 44.1 The Hamiltonian near $`I=0`$

By (36.4) $`H_K(I)=\sum(2\pi n)^3I_n-3\sum I_n^2+V_3(I)`$, and $`V_3`$ vanishes at $`I=0`$ to the third order. [KMMT], Theorem 1.1, says that $`H^*(I)=H_K(I)-\sum(2\pi n)^3I_n`$ extends to an analytic function in a complex neighbourhood of the set of nonnegative sequences in $`\ell^2`$, with $`d^2H^*(0)=-6\,\mathrm{Id}`$. (The equation and the bracket in [KMMT] are the same as here. The actions are the same functions of $`u`$: the formula for $`I_n`$ in [HK], 3.2, is [KMMT], (2.6), with the circuit contracted to the gap.) So $`V_3=H^*+3\sum I_n^2`$ is analytic in a ball around $`0`$ in the complex space $`\ell^2`$, and by Cauchy's estimates there are absolute constants $`r_0,C>0`$ with
```math
|V_3(I)|\le C|I|^3,\quad|\partial V_3(I)|\le C|I|^2,\quad\|\partial^2V_3(I)\|\le C|I|\qquad(|I|\le r_0),\qquad(44.1)
```
where $`|\cdot|`$ is the norm of $`\ell^2`$ and $`\|\cdot\|`$ the operator norm on $`\ell^2`$. We need more precise information on $`\partial V_3/\partial I_n`$.

### 44.2 The quasi-momentum

Let $`E`$ be a finite nonempty set of positive integers, $`I_n>0`$ for $`n\in E`$ and $`I_n=0`$ for $`n\notin E`$. Let $`\varphi_n`$ ($`n\in E`$) be any angles and $`u=\Psi^{-1}(v)`$ with $`(v_n,v_{-n})=\sqrt{2I_n}(\cos\varphi_n,\sin\varphi_n)`$. Since $`v`$ has a finite support, $`u\in C^\infty`$. Let $`\lambda_0<\lambda_1^-\le\lambda_1^+<\lambda_2^-\le\lambda_2^+<\dots`$ be the eigenvalues of $`-\partial_x^2+u`$ on the functions of period $`2`$, and $`\Delta(\lambda)`$ the discriminant (the trace of the monodromy matrix of $`-y''+uy=\lambda y`$ over $`[0,1]`$). The $`n`$-th gap $`[\lambda_n^-,\lambda_n^+]`$ is open, i.e. $`\lambda_n^-<\lambda_n^+`$, if and only if $`n\in E`$ ([KMMT], Theorem 2.3(iii)).

Let $`𝖥(\lambda)=\int_{\lambda_0}^\lambda\Delta'(\mu)(\Delta(\mu)^2-4)^{-1/2}d\mu`$ be the function "$`F`$" of [KMMT], (4.3), with the root which is normalized there. It satisfies $`2\cosh𝖥=\Delta`$, because $`\frac12(\Delta+\sqrt{\Delta^2-4})`$ has the logarithmic derivative $`𝖥'`$ and the value $`1`$ at $`\lambda_0`$, so that it is equal to $`e^{𝖥}`$. For $`u=0`$ we have $`𝖥=-i\sqrt\lambda`$. The *quasi-momentum* is $`w=i𝖥`$. So $`2\cos w=\Delta(\lambda)`$. We use the variable
```math
z=\sqrt{\lambda-\lambda_0},\quad\,\mathrm{Re}\,z>0\text{ for }\lambda\notin(-\infty,\lambda_0];\qquad g_n=[\alpha_n,\beta_n],\quad\alpha_n=\sqrt{\lambda_n^--\lambda_0},\ \beta_n=\sqrt{\lambda_n^+-\lambda_0}\quad(n\in E),
```
and $`g_{-n}=-g_n`$. Let $`c_n`$ be the midpoint and $`\delta_n`$ half the length of $`g_n`$ (so $`c_{-n}=-c_n`$, $`\delta_{-n}=\delta_n`$), $`\pm E=E\cup(-E)`$, and $`\Omega=ℂ\setminus\bigcup_{n\in\pm E}g_n`$. Integrals over $`g_n`$ are taken from left to right. We put $`I_{-n}=I_n`$.

* (W1) *$`w`$ is an odd analytic function of $`z\in\Omega`$. On the upper and lower side of $`g_n`$ we have $`w=\pi n\pm iv`$ $`(n\in\pm E)`$ with a continuous function $`v\ge0`$ on $`\bigcup g_n`$, which vanishes at the endpoints and satisfies $`v(-s)=v(s)`$. The function $`(w-\pi n)^2`$, which is $`-v^2`$ on $`g_n`$, is analytic in a neighbourhood of $`g_n`$.*
* (W2) *$`w^2=\lambda+O(\lambda^{-1})`$ for $`\lambda\to\infty`$. So $`w=z+O(z^{-1})`$ and $`w^3=z^3+\frac32\lambda_0z+O(z^{-1})`$ for $`z\to\infty`$.*
* (W3) *$`I_n=\frac2\pi\int_{\lambda_n^-}^{\lambda_n^+}v\,d\lambda=\frac4\pi\int_{g_n}v(s)\,s\,ds`$ for $`n\in E`$.*
* (W4) *$`H_K(I)=\sum_{n\in E}(2\pi n)^3I_n-16\sum_{n\in E}n\int_{\lambda_n^-}^{\lambda_n^+}v^3d\lambda`$.*

*Proof.* (W1): By [KMMT], Lemma 4.2 and the paragraph before it, $`w`$ is analytic in $`\lambda`$ outside of $`(-\infty,\lambda_0]`$ and of the open gaps, it is continuous up to the sides of these sets, and $`w=\pi n`$ at $`\lambda_n^\pm`$. By [KMMT], Lemma 4.3, $`w^2`$ is analytic in a neighbourhood of $`(-\infty,\lambda_0]`$ and $`(w-\pi n)^2`$ in a neighbourhood of the $`n`$-th gap. The proof given there shows that $`w`$ and $`w-\pi n`$ take opposite values at the two sides of $`(-\infty,\lambda_0]`$ and of the $`n`$-th gap. So the function $`w(\lambda_0+z^2)`$, $`\mathrm{Re}\,z>0`$, and its odd extension to $`\mathrm{Re}\,z<0`$ have the same boundary values on the imaginary axis, and $`w`$ is analytic in $`\Omega`$. For $`\lambda`$ in the $`n`$-th gap $`\cos(w-\pi n)=(-1)^n\Delta/2\ge1`$, so $`w-\pi n\in2\piℤ+iℝ`$; since $`w-\pi n`$ is continuous on each side of the gap and vanishes at $`\lambda_n^\pm`$, it is imaginary. For nonreal $`\lambda`$ we have $`\Delta(\lambda)\notin[-2,2]`$, and so $`\mathrm{Im}\,w\ne0`$. Since $`w=z+O(1/z)`$ by (W2), $`\mathrm{Im}\,w>0`$ for $`\mathrm{Re}\,z>0`$, $`\mathrm{Im}\,z>0`$. This gives the sign on the upper side of $`g_n`$, $`n\in E`$, and by $`w(-z)=-w(z)`$ the statement for $`-n`$. (W2): By [KMMT], Lemma 4.4, $`w^4=𝖥^4=\lambda^2-\frac12\int u^2dx-\frac14H(u)\lambda^{-1}+O(\lambda^{-2})`$, and the signs of $`w^2`$ and $`w`$ for large $`\lambda`$ follow from $`w=\pi n>0`$ at $`\lambda_n^\pm`$. (W3): [KMMT], (2.6), is after a partial integration $`I_n=-\frac1\pi\oint(𝖥+in\pi)d\lambda`$ over a small circuit around the gap, counterclockwise ([KMMT], proof of Proposition 4.5). On the two sides of the gap $`𝖥+in\pi=-i(w-\pi n)=\pm v`$. Finally $`d\lambda=2s\,ds`$ for $`\lambda=\lambda_0+s^2`$. (W4) is [KMMT], Proposition 4.5: $`H_K=\sum(2\pi n)^3I_n+\sum8n\pi R_n`$ with $`R_n=\frac1\pi\oint(𝖥+in\pi)^3d\lambda=-\frac2\pi\int v^3d\lambda`$. $`\square`$

*Cauchy integrals.* Let $`f`$ be analytic in $`\Omega`$ with $`f=O(1/z)`$ for $`z\to\infty`$ and with continuous boundary values $`\phi\pm ih`$ on the two sides of the $`g_n`$, where $`\phi`$ and $`h`$ are real. Then
```math
f(z)=\frac1\pi\sum_{n\in\pm E}\int_{g_n}\frac{h(s)}{s-z}\,ds\qquad(z\in\Omega).\qquad(44.2)
```
This is Cauchy's formula: the integral over a circuit around $`g_n`$, counterclockwise, of $`\frac{f(s)}{s-z}`$ is $`\int_{g_n}\frac{-2ih(s)}{s-z}ds`$. In particular
```math
w(z)=z+\frac1\pi\sum_{n\in\pm E}\int_{g_n}\frac{v(s)}{s-z}\,ds.\qquad(44.3)
```

### 44.3 A formula for the frequencies

**Lemma 44.1.** *There are real numbers $`r_n`$ $`(n\in\pm E)`$, $`r_{-n}=-r_n`$, and an odd analytic function $`G`$ in $`\Omega`$ with $`G(z)=O(1/z)`$ for $`z\to\infty`$, such that $`G`$ has continuous boundary values*
```math
G=r_n+3\pi nv^2\pm i\Gamma\qquad\text{on the upper and lower side of }g_n\ (n\in\pm E),\qquad(44.4)
```
*where $`\Gamma`$ is a real function which vanishes at the endpoints of the $`g_n`$, and*
```math
\frac{\partial V_3}{\partial I_n}(I)=8\big(r_n+\tfrac34I_n\big)\qquad(n\in E).\qquad(44.5)
```

*Proof.* *Construction of $`G`$.* Let $`N_E=|E|`$ and $`R(z)=\prod_{n\in E}\sqrt{(z^2-\alpha_n^2)(z^2-\beta_n^2)}`$, analytic in $`\Omega`$ with $`R\sim z^{2N_E}`$ for $`z\to\infty`$. $`R`$ is even, imaginary on the sides of the $`g_n`$, with opposite signs on the two sides, and real on the rest of the real line. There is exactly one polynomial $`Q(x)=3x^{N_E+1}+q_{N_E}x^{N_E}+\dots+q_0`$ with real coefficients such that
```math
\frac{Q(z^2)}{R(z)}=3z^2+\tfrac32\lambda_0+O(z^{-2})\ (z\to\infty),\qquad\int_{g_n}\frac{Q(s^2)}{R(s)}ds=0\ (n\in E).
```
(In the integrals over $`g_n`$ $`R(s)`$ is the value on the upper side.) Indeed the first condition fixes $`q_{N_E}`$, and the second one is a system of $`N_E`$ linear equations for $`q_0,\dots,q_{N_E-1}`$. It has a unique solution, because a polynomial $`Q_0`$ of degree $`\le N_E-1`$ for which all $`\int_{g_n}Q_0(s^2)R(s)^{-1}ds`$ vanish has a zero in the interior of each of the $`N_E`$ intervals $`[\alpha_n^2,\beta_n^2]`$, so $`Q_0=0`$. Let $`ℰ(z)=\int_0^zQ(\xi^2)R(\xi)^{-1}d\xi`$. By the second condition, and since $`Q(z^2)/R(z)`$ is even, the integrals over circuits around all $`g_n`$, $`n\in\pm E`$, vanish. So $`ℰ`$ is a well-defined odd analytic function in $`\Omega`$, and $`ℰ=z^3+\frac32\lambda_0z+O(z^{-1})`$; there is no constant term because $`ℰ`$ is odd. On the sides of $`g_n`$ $`ℰ'`$ is imaginary. So $`\mathrm{Re}\,ℰ`$ is constant on each side. $`ℰ`$ is continuous at the endpoints of $`g_n`$, because $`ℰ'`$ has only singularities $`|z-\alpha_n|^{-1/2}`$, $`|z-\beta_n|^{-1/2}`$ there, and $`ℰ(\bar z)=\overline{ℰ(z)}`$, because $`Q`$ and $`R`$ are real on the real axis outside of the $`g_n`$. Hence $`\mathrm{Re}\,ℰ`$ has the same value $`e_n`$ on both sides, and the imaginary parts on the two sides are opposite and vanish at the endpoints. Let
```math
G=ℰ-w^3,\qquad r_n=e_n-(\pi n)^3 .
```
By (W2) $`G=O(1/z)`$. On the sides of $`g_n`$ $`\mathrm{Re}\,w^3=\mathrm{Re}(\pi n\pm iv)^3=(\pi n)^3-3\pi nv^2`$, and $`\mathrm{Im}\,w^3=\pm(3(\pi n)^2v-v^3)`$. This gives (44.4).

*Variation of the actions.* Now let $`I`$ vary in $`(0,\infty)^E`$ with fixed angles $`\varphi_n`$. Then $`u=u_I`$ is an analytic function of $`I`$ with values in $`H^p`$ for every $`p`$, and $`\Delta(\lambda)`$ is analytic in $`(\lambda,I)`$. Fix $`n\in E`$. A dot denotes the derivative with respect to $`I_n`$ *for fixed* $`\lambda`$. Outside of neighbourhoods of $`(-\infty,\lambda_0]`$ and of the gaps $`w`$ is analytic in $`(\lambda,I)`$ by [KMMT], Lemma 4.2(i). Since $`2\cos w=\Delta`$, and since $`\Delta^2\ne4`$ on every path which avoids these sets, it follows by continuation along such paths that $`w`$ is an analytic function of $`(\lambda,I)`$ at all points with $`\lambda\notin(-\infty,\lambda_0]`$ outside of the gaps. Near a gap $`k\ge1`$ (open or closed) $`(w-\pi k)^2`$ is analytic in $`\lambda`$, and by Cauchy's integral formula over a small circuit around the gap it is analytic in $`(\lambda,I)`$. Near a point of $`(-\infty,\lambda_0)`$ we have $`\Delta>2`$, so the values of $`w`$ on each side of this ray have an analytic continuation in $`(\lambda,I)`$; the two continuations are opposite, and so $`w^2`$ is analytic in $`(\lambda,I)`$ there. By Cauchy's integral formula over a small circuit around $`\lambda_0`$ it is analytic near $`\lambda_0`$, too. Near closed gaps $`w`$ itself is analytic. By (W2) and Cauchy's formula for $`w^2-\lambda`$ over a large circle (it meets the ray at one point, where $`w^2`$ is analytic in $`(\lambda,I)`$ by the above), $`\partial_{I_n}(w^2)=O(\lambda^{-1})`$ for $`\lambda\to\infty`$. This has the following consequences.

* $`\dot w=\partial_{I_n}(w^2)/(2w)`$ is $`O(\lambda^{-3/2})=O(z^{-3})`$ for $`z\to\infty`$. As a function of $`z`$ it is odd and analytic in $`\Omega\setminus\{0\}`$. The only zero of $`w`$ in $`\Omega`$ is $`z=0`$: $`w=0`$ implies $`\Delta=2`$, and at the other zeros of $`\Delta-2`$ $`w=\pm\pi k`$ with an even $`k\ge2`$. By [KMMT], (2.4), $`\Delta^2-4=-4\sin^2w`$ has simple zeros at $`\lambda_0`$ and at the ends of the open gaps. So $`w^2`$ has a simple zero at $`\lambda_0`$, $`w`$ is $`z`$ times an analytic function without zero near $`z=0`$, and $`z\,\dot w`$ is analytic at $`z=0`$.
* On the two sides of $`g_k`$, $`k\in E`$, $`\dot w=\pm i\dot v`$. Since $`(w-\pi k)^2`$ has simple zeros at $`\lambda_k^\pm`$ (as $`-4\sin^2(w-\pi k)=\Delta^2-4`$) and no other zeros near the gap, $`\dot w=\partial_{I_n}((w-\pi k)^2)/(2(w-\pi k))`$ is bounded by $`C|(\lambda-\lambda_k^-)(\lambda-\lambda_k^+)|^{-1/2}`$ near the gap.

By (W3) $`I_k`$ is $`\frac i\pi`$ times the integral of $`w-\pi k`$ over a fixed circuit around the $`k`$-th gap, and $`\int v^3d\lambda`$ over the $`k`$-th gap is $`\frac1{2i}`$ times the integral of $`(w-\pi k)^3`$. We differentiate and contract the circuit to the gap:
```math
\int_{\lambda_k^-}^{\lambda_k^+}\dot v\,d\lambda=\tfrac\pi2\,\delta_{kn},\qquad\partial_{I_n}\int_{\lambda_k^-}^{\lambda_k^+}v^3d\lambda=3\int_{\lambda_k^-}^{\lambda_k^+}v^2\dot v\,d\lambda\qquad(k\in E).\qquad(44.6)
```

Consider $`G\,\dot w\,d\lambda=G\,\dot w\,2z\,dz`$. The function $`2zG\dot w`$ is analytic in $`\Omega`$, including $`z=0`$, and it is $`O(z^{-3})`$ for $`z\to\infty`$. So the sum of its integrals over circuits around all $`g_k`$, $`k\in\pm E`$, is $`0`$. It is odd, so the circuits around $`g_k`$ and $`g_{-k}`$ give the same integral. By (44.4) the integral around $`g_k`$, $`k\in E`$, is
```math
\int_{\lambda_k^-}^{\lambda_k^+}\Big[(r_k+3\pi kv^2-i\Gamma)(-i\dot v)-(r_k+3\pi kv^2+i\Gamma)(i\dot v)\Big]d\lambda=-2i\int_{\lambda_k^-}^{\lambda_k^+}(r_k+3\pi kv^2)\,\dot v\,d\lambda .
```
Hence $`\sum_{k\in E}\int(r_k+3\pi kv^2)\dot v\,d\lambda=0`$, and with (44.6) $`\frac\pi2r_n+3\pi\sum_{k\in E}k\int v^2\dot v\,d\lambda=0`$. By (W4) and (44.6)
```math
\frac\partial{\partial I_n}\Big(-3\sum_kI_k^2+V_3\Big)=-48\sum_{k\in E}k\int_{\lambda_k^-}^{\lambda_k^+}v^2\dot v\,d\lambda=8r_n .\qquad\square
```

So the frequency $`\partial H_K/\partial I_n=(2\pi n)^3-6I_n+\partial V_3/\partial I_n`$ is $`8e_n`$, where $`e_n`$ is the real part of $`ℰ`$ on $`g_n`$; see 46.3.

### 44.4 One gap

For $`n\in\pm E`$ let $`\varrho_n(t)=\sqrt{\delta_n^2-(t-c_n)^2}`$, $`t\in g_n`$, and for a continuous function $`f`$ on $`g_n`$ let
```math
\langle f\rangle_n=\frac1\pi\int_{g_n}\frac{f(s)}{\varrho_n(s)}\,ds ;
```
this is a mean value: $`\langle1\rangle_n=1`$, and $`\langle s-c_n\rangle_n=0`$.

**Lemma 44.2.** *Let $`f`$ be analytic in $`ℂ\setminus g_n`$, $`f=O(1/z)`$ for $`z\to\infty`$, with continuous boundary values $`\phi\pm ih`$ on the upper and lower side of $`g_n`$, where $`\phi`$ is a real $`C^1`$ function on $`g_n`$ and $`h`$ is real. Then*
```math
\langle\phi\rangle_n=0,\qquad h(t)=-\varrho_n(t)\Big\langle\frac{\phi(s)-\phi(t)}{s-t}\Big\rangle_n\quad(t\in g_n;\text{ the mean value is taken in }s).\qquad(44.7)
```

*Proof.* Let $`q(z)=\sqrt{(z-c_n)^2-\delta_n^2}`$, analytic in $`ℂ\setminus g_n`$, $`q\sim z`$ for $`z\to\infty`$; on the two sides of $`g_n`$ $`q=\pm i\varrho_n`$. The function $`f/q`$ is $`O(z^{-2})`$, and on the two sides of $`g_n`$ it is $`\frac h{\varrho_n}\mp\frac{i\phi}{\varrho_n}`$. Its integral over a circuit around $`g_n`$ is $`0`$, i.e. $`2i\int\frac\phi{\varrho_n}ds=0`$. This is the first claim. Cauchy's formula for $`f/q`$ and for $`1/q`$ gives
```math
\frac{f(z)}{q(z)}=-\Big\langle\frac{\phi(s)}{s-z}\Big\rangle_n,\qquad\frac1{q(z)}=-\Big\langle\frac1{s-z}\Big\rangle_n .
```
Hence for $`t`$ in the interior of $`g_n`$ $`\frac{f(z)-\phi(t)}{q(z)}=-\big\langle\frac{\phi(s)-\phi(t)}{s-z}\big\rangle_n`$. Let $`z=t+iy`$, $`y\downarrow0`$. Since $`|\phi(s)-\phi(t)|\le\max|\phi'|\,|s-z|`$, we may pass to the limit under the integral, and we get $`\frac{ih(t)}{i\varrho_n(t)}=-\big\langle\frac{\phi(s)-\phi(t)}{s-t}\big\rangle_n`$. By continuity (44.7) holds at the endpoints, too. $`\square`$

We apply this to the parts of $`w-z`$ and of $`G`$ which belong to one gap. For $`n\in\pm E`$ and $`t\in g_n`$ let
```math
W_{(n)}(t)=\frac1\pi\sum_{k\in\pm E,\,k\ne n}\int_{g_k}\frac{v(s)}{s-t}\,ds,\qquad G_{(n)}(t)=\frac1\pi\sum_{k\in\pm E,\,k\ne n}\int_{g_k}\frac{\Gamma(s)}{s-t}\,ds .
```
By (44.2) and (44.3) the function $`f(z)=\frac1\pi\int_{g_n}\frac{v(s)}{s-z}ds`$ has the boundary values $`\pi n-t-W_{(n)}(t)\pm iv(t)`$, and $`f(z)=\frac1\pi\int_{g_n}\frac{\Gamma(s)}{s-z}ds`$ has the boundary values $`r_n+3\pi nv^2-G_{(n)}\pm i\Gamma`$. By (W1) $`v^2`$ is smooth on $`g_n`$. So Lemma 44.2 gives the following formulas for $`n\in\pm E`$:
```math
\pi n=c_n+\langle W_{(n)}\rangle_n,\qquad(44.8)
```
```math
v=\varrho_n\chi_n,\qquad\chi_n(t)=1+\frac1\pi\sum_{k\ne n}\int_{g_k}v(\sigma)\Big\langle\frac1{(\sigma-s)(\sigma-t)}\Big\rangle_nd\sigma\ \ge1,\qquad(44.9)
```
```math
r_n=-3\pi n\langle v^2\rangle_n+\langle G_{(n)}\rangle_n,\qquad(44.10)
```
```math
|\Gamma|\le\gamma_n\varrho_n\ \text{ on }g_n,\qquad\gamma_n=\max_{g_n}\Big|\frac d{dt}\big(3\pi nv^2-G_{(n)}\big)\Big| .\qquad(44.11)
```
In (44.9) the mean value is taken in $`s\in g_n`$; the integrand is positive, because $`\sigma\notin g_n`$. Finally, by (44.9) $`-3\pi n\langle v^2\rangle_n=-3n\int_{g_n}v\chi_nds`$, and with (W3)
```math
-3\pi n\langle v^2\rangle_n+\tfrac34I_n=\frac3\pi\int_{g_n}v(s)\,\big(s-\pi n\chi_n(s)\big)\,ds\qquad(n\in E).\qquad(44.12)
```

### 44.5 Differences of the frequencies along a chain

Let $`p\ge2`$ be an integer. From now on we use the chain with the number
```math
\nu=p-2,\quad\text{so that}\quad r=r_\nu=2p+1,\quad B=4^{p+1},\quad L=2B+1,\quad\text{and we put}\quad M=2p+3=r+2,\quad\rho_j=\max\big(2^{-j},(j+1)^{-M}\big).\qquad(44.13)
```
Let $`m\ge1`$, and let $`E`$ be the set (43.7). For $`n\in E`$ let $`j(n)`$ be the number of the block which contains $`n`$.

**Proposition 44.3.** *There are $`\kappa_1>0`$ and $`C_1`$, which depend only on $`p`$, such that for all $`m\ge1`$, $`0<\kappa\le\kappa_1`$ and all $`I`$ with*
```math
0< I_n\le9\kappa\rho_{j(n)}\ (n\in E),\qquad I_n=0\ (n\notin E)\qquad(44.14)
```
*we have*
```math
|D_j\cdot\partial V_3(I)|\le C_1\kappa^{3/2}\rho_j\ (0\le j\le m),\qquad|Y_j\cdot\partial V_3(I)|\le C_1\kappa^{3/2}\rho_j\ (0\le j\le m+1).\qquad(44.15)
```

*Proof.* $`C`$ denotes constants which depend only on $`p`$. They may change from line to line. "$`\kappa`$ small" means $`\kappa\le\kappa_1`$ with a suitable $`\kappa_1`$ which depends only on $`p`$. The sums over $`k`$ run over $`k\in\pm E`$. We use two properties of $`\rho_j`$:
```math
\sum_{j\ge0}(j+1)^{2p+1}\rho_j\le C,\qquad\rho_{j'}\le C\rho_j\quad\text{if }j'+1\ge\tfrac13(j+1).\qquad(44.16)
```
(The first one holds because $`2p+1-M=-2`$. For the second one: $`(j'+1)^{-M}\le3^M(j+1)^{-M}`$ and $`2^{-j'}\le2\cdot2^{-(j+1)/3}\le C(j+1)^{-M}`$.)

*Step 1 (position of the gaps).* The modes of the block $`j`$ are $`\le2^{\nu+1}L(j+1)`$. So by (44.16)
```math
|v|_p^2=2\sum_n(2\pi n)^{2p+1}I_n\le C\kappa\sum_j(j+1)^{2p+1}\rho_j\le C\kappa,\qquad\sum_nI_n\le C\kappa .\qquad(44.17)
```
$`\Psi^{-1}:h^p\to H^p`$ is analytic and $`\Psi^{-1}(0)=0`$. Hence $`\|u\|_p\le C\kappa^{1/2}`$ and $`\eta:=2\sup|u|\le C\kappa^{1/2}`$ for small $`\kappa`$, and we may assume $`\eta\le\frac1{10}`$. By the min-max principle $`|\lambda_0|\le\sup|u|`$ and $`|\lambda_n^\pm-(\pi n)^2|\le\sup|u|`$. So $`|s^2-(\pi n)^2|\le\eta`$ for $`s\in g_n`$, and therefore
```math
|s-\pi n|\le\frac\eta{|n|}\quad(s\in g_n),\qquad|s-t|\ge2|k-n|\quad(s\in g_k,\ t\in g_n,\ k\ne n).\qquad(44.18)
```

*Step 2 (the function $`v`$).* On $`g_n`$, $`n\in E`$, we have $`s\ge3n`$. By (W3), (44.9) and $`\int\varrho_nds=\frac\pi2\delta_n^2`$ we get $`I_n\ge\frac4\pi\cdot3n\cdot\frac\pi2\delta_n^2`$. So for $`n\in\pm E`$
```math
\delta_n^2\le\frac{I_n}{6|n|},\qquad\int_{g_n}v\,ds\le\frac{I_n}{3|n|}.\qquad(44.19)
```
From (44.9), (44.18) and (44.19) $`0\le\chi_n-1\le C\sum_{k\ne n}\frac{I_k}{|k|(k-n)^2}`$ and $`|\chi_n'|\le C\sum_{k\ne n}\frac{I_k}{|k|\,|k-n|^3}`$. With $`|n|\le|k|+|k-n|`$ and (44.17) this gives
```math
0\le|n|(\chi_n-1)\le C\kappa,\qquad|\chi_n'|\le C\kappa .\qquad(44.20)
```

*Step 3 (the function $`\Gamma`$).* Let $`g_*`$ be the maximum of $`|G_{(n)}'(t)|`$ over all $`t\in g_n`$, $`n\in\pm E`$. By (44.20) and $`\delta_n\le C\kappa^{1/2}`$ we have $`|\frac d{dt}(\varrho_n^2\chi_n^2)|\le3\delta_n`$ for small $`\kappa`$. So $`\gamma_n\le9\pi|n|\delta_n+g_*`$, and by (44.11), (44.19)
```math
\int_{g_n}|\Gamma|\,ds\le\tfrac\pi2\delta_n^2\gamma_n\le C\Big(\frac{I_n^{3/2}}{|n|^{1/2}}+\frac{I_n}{|n|}\,g_*\Big).\qquad(44.21)
```
By (44.18) $`g_*\le\frac1{4\pi}\sup_n\sum_{k\ne n}(k-n)^{-2}\int_{g_k}|\Gamma|ds\le C\sum_k(I_k^{3/2}+I_kg_*)\le C\kappa^{3/2}+C\kappa g_*`$, where we used $`\sum I_k^{3/2}\le C\kappa^{3/2}\sum_j\rho_j^{3/2}`$. The number $`g_*`$ is finite, so $`g_*\le C\kappa^{3/2}`$ for small $`\kappa`$. With (44.21)
```math
\int_{g_n}|\Gamma|\,ds\le C\Big(\frac{I_n^{3/2}}{|n|^{1/2}}+\kappa^{3/2}\frac{I_n}{|n|}\Big),\qquad\sum_k\int_{g_k}|\Gamma|\,ds\le C\kappa^{3/2}.\qquad(44.22)
```

*Step 4 (the main terms cancel).* By (44.18) and (44.20) $`|s-\pi n\chi_n(s)|\le\frac\eta n+\pi n(\chi_n-1)\le C\kappa^{1/2}`$ on $`g_n`$, $`n\in E`$. With (44.10), (44.12) and (44.19)
```math
r_n+\tfrac34I_n=\langle G_{(n)}\rangle_n+O(\kappa^{1/2}I_n)=\langle G_{(n)}\rangle_n+O(\kappa^{3/2}\rho_{j(n)})\qquad(n\in E).\qquad(44.23)
```
Here and below $`O(\dots)`$ stands for terms which are bounded by $`C|\dots|`$.

*Step 5 (blocks $`j<4`$).* By (44.18) and (44.22) $`|G_{(n)}|\le C\kappa^{3/2}`$ on $`g_n`$. As $`\rho_j\ge\frac18`$ for $`j\le3`$, (44.5) and (44.23) give (44.15) for $`j\le3`$.

*Step 6 (blocks $`j\ge4`$).* Let $`S=D_j`$ or $`S=Y_j`$ with $`j\ge4`$. The support of $`S`$ consists of the modes
```math
n=N+2^{\nu+1}a,\quad0\le a< B,\qquad N\ge2^\nu(2jL+1)\ge2^{\nu+4}B .
```
So $`N\le n\le\frac98N`$. We divide $`\pm E`$ into the sets $`E_<`$ of all $`k`$ with $`|k|<\frac N2`$ and $`E_\ge`$ of all $`k`$ with $`|k|\ge\frac N2`$, and put
```math
q(z)=\frac1\pi\sum_{k\in E_<}\int_{g_k}\frac{v(s)}{s-z}ds,\qquad w_<(z)=z+q(z),\qquad G_<(z)=\frac1\pi\sum_{k\in E_<}\int_{g_k}\frac{\Gamma(s)}{s-z}ds .
```
These functions depend on $`S`$ through $`N`$, but they are the same for all modes of $`\mathrm{supp}\,S`$. Let $`𝒟=\{|z-\pi N|<0.4\pi N\}`$ and $`𝒟'=\{|x-\pi N|<0.3\pi N\}`$. The intervals $`g_k`$ with $`k\in E_<`$ have a distance $`\ge0.1\pi N-0.1\ge\frac N5`$ from $`𝒟`$. So by (44.17), (44.19) and (44.22) in $`𝒟`$
```math
|q|\le\frac{C\kappa}N,\quad|q'|\le\frac{C\kappa}{N^2},\quad|q''|\le\frac{C\kappa}{N^3},\qquad|G_<|\le\frac{C\kappa^{3/2}}N,\quad|G_<'|\le\frac{C\kappa^{3/2}}{N^2},\quad|G_<''|\le\frac{C\kappa^{3/2}}{N^3}.\qquad(44.24)
```
Let $`\kappa`$ be so small that $`|q|\le\frac1{20}`$ and $`|q'|\le\frac12`$ in $`𝒟`$. By Rouché's theorem on the circle $`|z-\pi N|=0.39\pi N`$ the equation $`w_<(z)=x`$ has for every $`x\in𝒟'`$ exactly one solution $`z=\psi(x)`$ in the disc bounded by this circle. $`\psi`$ is analytic in $`𝒟'`$, and $`|\psi'|\le2`$.

*The other modes.* Let $`k\in E_\ge`$, and let $`j'`$ be the block of $`|k|`$. Then $`2^{\nu+1}L(j'+1)>|k|\ge\frac N2>2^\nu jL`$, so $`j'+1>\frac j2\ge\frac13(j+1)`$, and by (44.14) and (44.16) $`I_k\le C\kappa\rho_j`$. Hence for $`n\in\,\mathrm{supp}\,S`$ and $`t\in g_n`$, by (44.18), (44.19) and (44.22),
```math
\Big|\frac1\pi\sum_{k\in E_\ge,k\ne n}\int_{g_k}\frac{v(s)}{s-t}ds\Big|\le C\kappa\rho_j\sum_{k\ne0,n}\frac1{|k|\,|k-n|}\le C\kappa\rho_j,
```
```math
\Big|\frac1\pi\sum_{k\in E_\ge,k\ne n}\int_{g_k}\frac{\Gamma(s)}{s-t}ds\Big|\le C\big((\kappa\rho_j)^{3/2}+\kappa^{5/2}\rho_j\big)\sum_{k\ne0,n}\frac1{|k|^{1/2}|k-n|}\le C\kappa^{3/2}\rho_j .
```
(The two sums over $`k`$ are bounded uniformly in $`n`$, by $`ab\le a^2+b^2`$ and $`ab\le a^3+b^{3/2}`$ for $`a,b\geq0`$.)

*Conclusion for one mode.* Let $`n\in\,\mathrm{supp}\,S`$. As $`\langle s-c_n\rangle_n=0`$, Taylor's formula, (44.24) and $`\delta_n^2\le C\kappa\rho_j`$ give $`\langle q\rangle_n=q(c_n)+O(\kappa\rho_j)`$ and $`\langle G_<\rangle_n=G_<(c_n)+O(\kappa^{3/2}\rho_j)`$. So (44.8) becomes $`\pi n=w_<(c_n)+O(\kappa\rho_j)`$. The points $`\pi n`$ and $`w_<(c_n)`$ lie in $`𝒟'`$, because $`|\pi n-\pi N|\le\frac{\pi N}8`$, and $`|c_n-\pi N|<0.39\pi N`$. Hence $`c_n=\psi(w_<(c_n))=\psi(\pi n)+O(\kappa\rho_j)`$, and
```math
\langle G_{(n)}\rangle_n=G_<(c_n)+O(\kappa^{3/2}\rho_j)=(G_<\circ\psi)(\pi n)+O(\kappa^{3/2}\rho_j).\qquad(44.25)
```

*Sum over the modes.* By (44.5), (44.23) and (44.25)
```math
S\cdot\partial V_3(I)=8\sum_nS_n\big(r_n+\tfrac34I_n\big)=16\sum_{a=0}^{B-1}\tau_a\,(G_<\circ\psi)\big(\pi N+2^{\nu+1}\pi a\big)+O(\kappa^{3/2}\rho_j).
```
The function $`G_<\circ\psi`$ is analytic in $`𝒟'`$ and bounded there by $`C\kappa^{3/2}N^{-1}`$. The points in the sum lie in the interval $`[\pi N,\pi N+\frac{\pi N}8]`$, and the discs of radius $`\varrho=\frac{\pi N}{10}`$ around the points of this interval are contained in $`𝒟'`$. So Lemma 43.1(b) with $`h=2^{\nu+1}\pi`$ shows that the sum is bounded by $`C\,N^{-(r+1)}\cdot\kappa^{3/2}N^{-1}=C\kappa^{3/2}N^{-M}`$. Since $`N\ge j+1`$, this is $`\le C\kappa^{3/2}(j+1)^{-M}\le C\kappa^{3/2}\rho_j`$. $`\square`$

### 44.6 The integral $`𝒥_2`$

**Lemma 44.4.** *Under the hypotheses of Proposition 44.3 we have for all $`u`$ with the actions* $`I`$
```math
𝒥_2(u)=\sum_n(2\pi n)^5I_n+\frac52\Big(\int u^2dx\Big)^2-40\pi^2\sum_nn^2I_n^2+O(\kappa^{5/2}),\qquad(44.26)
```
*with a constant which depends only on $`p`$.*

*Proof.* *Expansion of $`w`$.* We claim that for $`\lambda\to\infty`$
```math
w=\sqrt\lambda-\frac18\int u^2dx\;\lambda^{-3/2}-\frac{H(u)}{16}\,\lambda^{-5/2}-\frac{𝒥_2(u)}{64}\,\lambda^{-7/2}+O(\lambda^{-9/2}).\qquad(44.27)
```
As $`w^2`$ is analytic near $`\lambda=\infty`$ apart from the term $`\lambda`$ (W2), it is enough to prove this for $`\lambda=-K^2`$, $`K\to+\infty`$. There $`\Delta(\lambda)=2\cosh\int_0^1\chi\,dx`$, where $`\chi`$ is the periodic solution with $`\chi\sim K`$ of the Riccati equation $`\chi'+\chi^2=u+K^2`$. (For $`K^2>\sup|u|`$ the interval $`[(K^2-\sup|u|)^{1/2},(K^2+\sup|u|)^{1/2}]`$ is invariant for increasing $`x`$, so the period map has a fixed point in it.) Inserting $`\chi=K+\sum_{l\ge1}\chi_l(2K)^{-l}`$ gives $`\chi_1=u`$ and $`\chi_{l+1}=-\chi_l'-\sum_{i=1}^{l-1}\chi_i\chi_{l-i}`$. The difference $`f`$ of $`\chi`$ and of the partial sum of order $`l`$ satisfies an equation $`f'+af=O(K^{-l})`$, where $`a`$ is the sum of $`\chi`$ and of the partial sum, so $`a\ge K`$ for large $`K`$. At the extrema of $`f`$ we have $`f'=0`$; so $`f=O(K^{-l-1})`$, and the expansion is asymptotic. The recursion gives, up to derivatives of periodic functions, $`\chi_3\simeq-u^2`$, $`\chi_5\simeq u_x^2+2u^3`$ and $`\chi_7\simeq-(u_{xx}^2+10uu_x^2+5u^4)`$. The integrals of $`\chi_1`$ and of the $`\chi_l`$ with even $`l`$ are $`0`$, for $`l=1`$ because $`\int u\,dx=0`$ and for even $`l`$ because $`w/\sqrt\lambda`$ is an analytic function of $`1/\lambda`$ near $`\lambda=\infty`$. Hence
```math
\int_0^1\chi\,dx=K-\frac{\int u^2dx}{(2K)^3}+\frac{2H(u)}{(2K)^5}-\frac{2𝒥_2(u)}{(2K)^7}+O(K^{-9}).
```
With $`w=i\int\chi dx`$ and $`\sqrt\lambda=iK`$ this is (44.27).

*Residues.* By (44.27) the coefficient of $`\lambda^{-1}`$ in $`w^6`$ is $`-\frac6{64}𝒥_2(u)+\frac{15}{64}(\int u^2dx)^2`$. The function $`w^6=(w^2)^3`$ is analytic in $`\lambda`$ outside of the open gaps. So this coefficient is the sum over $`n\in E`$ of
```math
\frac1{2\pi i}\int_{\lambda_n^-}^{\lambda_n^+}\big[(\pi n-iv)^6-(\pi n+iv)^6\big]d\lambda=-\frac1\pi\int_{\lambda_n^-}^{\lambda_n^+}\big[6(\pi n)^5v-20(\pi n)^3v^3+6\pi nv^5\big]d\lambda .
```
With (W3) we get the exact formula
```math
𝒥_2(u)=\sum_n(2\pi n)^5I_n+\frac52\Big(\int u^2dx\Big)^2-\frac{640}3\pi^2\sum_nn^3\int_{\lambda_n^-}^{\lambda_n^+}v^3d\lambda+64\sum_nn\int_{\lambda_n^-}^{\lambda_n^+}v^5d\lambda .\qquad(44.28)
```

*Size of the terms.* By (44.9), (44.18), (44.20) and $`d\lambda=2s\,ds`$ we have $`I_n=2\pi n\,\delta_n^2(1+O(\kappa^{1/2}))`$ and
```math
\int v^3d\lambda=2\pi n\cdot\tfrac{3\pi}8\delta_n^4\,(1+O(\kappa^{1/2}))=\frac3{16}\,\frac{I_n^2}n\,(1+O(\kappa^{1/2})),\qquad\int v^5d\lambda\le Cn\delta_n^6\le C\frac{I_n^3}{n^2}.
```
Since $`\sum n^2I_n^2\le C\kappa^2\sum_j(j+1)^2\rho_j^2\le C\kappa^2`$, this gives (44.26). $`\square`$

---

The text goes on in [NOTE-PART-8.md](NOTE-PART-8.md) with Section 45.
