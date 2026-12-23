<!-- Blind reconstruction for P032, U contains uniformly complemented copies of l^1_n (blind with one-line hint). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-32498f40-65cf-5649-a8a9-73bbde3df149) that saw only
the statement, not our proof; final message of 14:25 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

Output of `date -u` at the start: `Tue Dec 22 01:55:09 PM UTC 2026`

## The statement, word for word

```text
SETTING. U is the Banach space of all power series f(z) = sum_{k>=0} \hat f(k) z^k that converge uniformly on the circle |z| = 1, with the norm ||f||_U = sup_{n>=0} ||S_n f||_infty, S_n f = sum_{k<=n} \hat f(k) z^k. Scalars are complex. l^1_n is C^n with the norm sum |x_j|. A Banach space Y has the Grothendieck property (in the sense of this task) if every bounded linear operator from Y to l^2 is 1-summing (absolutely summing).

THE STATEMENT (it may be true or false; find out which).
(1) There is an absolute constant C such that for every n there are linear operators J : l^1_n -> U and Q : U -> l^1_n with QJ = identity and ||J|| ||Q|| <= C.
(2) The dual space U* has no finite cotype, and U* does not have the Grothendieck property.

HINT (one line): with D_L the Dirichlet kernel and X = ||D_L||_1, the functional f -> int f (D_L/X) g on U has norm at most (2/X) sum_k |\hat g(k)|, because partial sums of f at the point 1 are bounded; combine this with Riesz products of functions Phi_1, ..., Phi_n that have very small Fourier coefficients, while all products of two or more of the Phi_j, conj Phi_j have a much smaller sum of absolute Fourier coefficients (quadratic phases that cancel).
```

## 0. Verdict

- **(1): the statement is TRUE. RECONSTRUCTED** (complete proof in sections 1-8, with \(C=5376\); no attempt to optimise).
- **(2): the statement is TRUE. RECONSTRUCTED** (it follows from (1) by duality, section 9).

*Idea.* \(\Phi_j\) is a product of \(d\) "chirps" \(e(\pm M\psi)\) or \(e(\pm2M\psi)\), one in each of \(d\) widely separated frequency scales, so \(\max_m|\hat\Phi_j(m)|\lesssim_nM^{-d/2}\). In every product of two or more of the \(\Phi_j,\overline{\Phi_j}\) the quadratic phases cancel completely in at least one of the \(d\) scales, so its sum of absolute Fourier coefficients is \(\lesssim_nM^{(d-1)/2}\). For large \(M\) one can choose \(L\) with \(M^{(d-1)/2}\ll_nX=\|D_L\|_1\ll_nM^{d/2}\). The lower bound for \(X\) makes the unwanted terms of the Riesz product harmless as functionals on \(U\). The upper bound for \(X\) makes all partial sums of the test functions \(f_k=z^K\overline{\Phi_k}h\) bounded.

## 1. Notation

- \(e(x)=e^{2\pi ix}\); the circle is \(\mathbb R/\mathbb Z\), \(z=e(\theta)\); \(\int F=\int_0^1F(\theta)\,d\theta\); \(\hat F(k)=\int F(\theta)e(-k\theta)\,d\theta\); \(\|\cdot\|_p\) is the norm of \(L^p[0,1]\).
- \(\|F\|_A=\sum_{k\in\mathbb Z}|\hat F(k)|\). Facts: \(\|FG\|_A\le\|F\|_A\|G\|_A\); \(\|F\|_2\le\|F\|_\infty\le\|F\|_A\); \(\|F\|_A\) does not change if \(F\) is replaced by \(\overline F\), by \(e(m\theta)F(\theta)\), or by \(F(m\theta)\) with an integer \(m\ge1\).
- \(D_L(\theta)=\sum_{|k|\le L}e(k\theta)=\sin((2L+1)\pi\theta)/\sin(\pi\theta)\).
- For \(f\in U\) the coefficients of the power series are the Fourier coefficients; \(\hat f(k)=0\) for \(k<0\), and \(S_rf=0\) for \(r<0\). Since \(S_rf\to f\) uniformly, \(\|f\|_\infty\le\|f\|_U\). Polynomials in \(z\) belong to \(U\).
- An interval of \(\mathbb Z\) is a finite or infinite set of consecutive integers; \(\log\) is the natural logarithm.
- For \(\eta\in\{-1,0,1\}^n\): \(\operatorname{supp}\eta=\{j:\eta_j\ne0\}\), \(|\eta|=\#\operatorname{supp}\eta\), and \(\Phi^\eta=\prod_{\eta_j=1}\Phi_j\prod_{\eta_j=-1}\overline{\Phi_j}\), \(\Phi^0=1\).

## 2. Four lemmas

**Lemma 1 (the hint).** Let \(g\) be a trigonometric polynomial, \(K\in\mathbb Z\), \(L\ge0\), \(X=\|D_L\|_1\). Then for \(f\in U\)
\[\Big|\frac1X\int f(\theta)\,e(-K\theta)\,D_L(\theta)\,g(\theta)\,d\theta\Big|\le\frac2X\,\|g\|_A\,\|f\|_U .\]

*Proof.* We have \(g=\sum_m\hat g(m)e(m\theta)\) and \(\int f\,e((m-K)\theta)\,D_L\,d\theta=\sum_{|l|\le L}\hat f(K-m-l)=(S_{K-m+L}f)(1)-(S_{K-m-L-1}f)(1)\), which has modulus \(\le2\|f\|_U\). Multiply by \(\hat g(m)/X\) and sum over \(m\). ∎

**Lemma 2 (Dirichlet kernel).**
(a) If \(I\subset\mathbb Z\) is an interval with \(m\) elements, \(1\le m<\infty\), then \(\|\sum_{k\in I}e(k\theta)\|_1\le1+\log m\).
(b) \(\|D_0\|_1=1\), \(\|D_{L+1}\|_1\le\|D_L\|_1+2\), \(\|D_L\|_1\ge\max\{1,\frac4{\pi^2}\log(L+1)\}\).
(c) Let \(L\ge1\), \(X=\|D_L\|_1\). There is a trigonometric polynomial \(h\) of degree \(\le2L-1\) with \(\|h\|_\infty\le3\), \(\int hD_L=X\), and \(\|\sum_{k\le l}\hat h(k)e(k\theta)\|_\infty\le15X\) for every \(l\in\mathbb Z\).

*Proof.* (a) For \(|\theta|\le\frac12\) the modulus is \(|\sin(\pi m\theta)/\sin(\pi\theta)|\le\min(m,\frac1{2|\theta|})\), so the norm is \(\le2\int_0^{1/(2m)}m\,d\theta+2\int_{1/(2m)}^{1/2}\frac{d\theta}{2\theta}=1+\log m\).

(b) \(D_{L+1}-D_L=2\cos(2\pi(L+1)\theta)\). \(\|D_L\|_1\ge|\int D_L|=1\). By \(\sin\pi\theta\le\pi\theta\) for \(\theta\in[0,\frac12]\),
\[\|D_L\|_1\ge\frac2\pi\int_0^{1/2}|\sin((2L+1)\pi\theta)|\frac{d\theta}\theta=\frac2\pi\int_0^{(L+\frac12)\pi}\frac{|\sin u|}u\,du\ge\frac2\pi\sum_{k=1}^L\frac1{k\pi}\int_{(k-1)\pi}^{k\pi}|\sin u|\,du=\frac4{\pi^2}\sum_{k=1}^L\frac1k\ge\frac4{\pi^2}\log(L+1).\]

(c) Let \(F_m(\theta)=\sum_{|k|<m}(1-\frac{|k|}m)e(k\theta)\) be the Fejér kernel (\(F_m\ge0\), \(\int F_m=1\)) and \(V=2F_{2L}-F_L\). \(V\) is real and even, \(\|V\|_1\le3\), \(\hat V(k)=1\) for \(|k|\le L\), \(\hat V(k)=0\) for \(|k|\ge2L\). Put \(h=V*\operatorname{sgn}D_L\). Then \(\deg h\le2L-1\), \(\|h\|_\infty\le3\), and, \(V\) being even, \(\int hD_L=\int\operatorname{sgn}(D_L)\,(V*D_L)=\int\operatorname{sgn}(D_L)\,D_L=X\). The partial sum \(\sum_{k\le l}\hat h(k)e(k\theta)\) is either \(0\) or \(h*E\), where \(E\) is a sum of at most \(4L-1\) consecutive exponentials. By (a) and (b) its sup norm is \(\le3(1+\log4L)\le3(1+\log4+\log(L+1))\le3(2.4+\frac{\pi^2}4X)\le3(2.4+2.5)X\le15X\) (we used \(X\ge1\)). ∎

**Lemma 3 (van der Corput; see E. M. Stein, *Harmonic Analysis*, Princeton 1993, Ch. VIII, §1.2, Proposition 2 and its Corollary).** Let \(\varphi\) be a real polynomial of degree \(\le2\), \(\rho>0\), \([\alpha,\beta]\) a bounded interval.
(i) If \(|\varphi'|\ge\rho\) on \([\alpha,\beta]\), then \(|\int_\alpha^\beta e^{i\varphi}|\le3/\rho\).
(ii) If \(|\varphi''|\ge\rho\), then \(|\int_\alpha^\beta e^{i\varphi}|\le8/\sqrt\rho\).
(iii) If moreover \(0\notin[\alpha,\beta]\) and \(r=\min(|\alpha|,|\beta|)\), then \(|\int_\alpha^\beta e^{i\varphi(t)}\frac{dt}t|\) is at most \(3/(\rho r)\) in case (i) and at most \(8/(\sqrt\rho\,r)\) in case (ii).

*Proof.* (i) \(\int_\alpha^\beta e^{i\varphi}=\big[\frac{e^{i\varphi}}{i\varphi'}\big]_\alpha^\beta-\int_\alpha^\beta e^{i\varphi}\big(\frac1{i\varphi'}\big)'\). Since \(\varphi'\) is monotone and has no zero, \(\int_\alpha^\beta|(1/\varphi')'|=|\frac1{\varphi'(\beta)}-\frac1{\varphi'(\alpha)}|\le\frac1\rho\). Total \(\le\frac3\rho\). (ii) \(\{|\varphi'|<\sqrt\rho\}\) is an interval of length \(\le2/\sqrt\rho\); on the at most two remaining intervals use (i) with \(\sqrt\rho\) in place of \(\rho\). (iii) Let \(0<\alpha\) (otherwise substitute \(t\to-t\)), \(G(t)=\int_\alpha^te^{i\varphi}\); \(|G|\le S\), where \(S\) is the bound of (i) or (ii). Then \(|\int_\alpha^\beta e^{i\varphi}\frac{dt}t|=|\frac{G(\beta)}\beta+\int_\alpha^\beta G\frac{dt}{t^2}|\le S\big(\frac1\beta+\frac1\alpha-\frac1\beta\big)=\frac S\alpha\). ∎

**Chirps.** Let \(\psi:\mathbb R\to\mathbb R\) be the 1-periodic function with \(\psi(x)=x^2\) for \(|x|\le\frac14\) and \(\psi(x)=\frac18-(x-\frac12)^2\) for \(\frac14\le x\le\frac34\). At \(x=\pm\frac14\) the values and the first derivatives of the two branches agree. So \(\psi\in C^1\), \(\psi'\) is Lipschitz, \(|\psi'|\le\frac12\), \(\psi''=2\) on \((-\frac14,\frac14)\), \(\psi''=-2\) on \((\frac14,\frac34)\). For \(\lambda\in\mathbb Z\) let \(g_\lambda(x)=e(\lambda\psi(x))\). Then \(|g_\lambda|=1\), \(g_\lambda g_\mu=g_{\lambda+\mu}\), \(\overline{g_\lambda}=g_{-\lambda}\), \(g_0=1\).

**Lemma 4.** Let \(\lambda\in\mathbb Z\setminus\{0\}\).
(a) \(|\hat g_\lambda(k)|\le5|\lambda|^{-1/2}\) for all \(k\in\mathbb Z\).
(b) \(\|g_\lambda\|_A\le7|\lambda|^{1/2}\).
(c) \(\|\sum_{k\in I}\hat g_\lambda(k)e(kx)\|_\infty\le25\) for every finite interval \(I\subset\mathbb Z\).

*Proof.* (a) \(\hat g_\lambda(k)=(\int_{-1/4}^{1/4}+\int_{1/4}^{3/4})e^{i\varphi(x)}dx\) with \(\varphi(x)=2\pi(\lambda\psi(x)-kx)\), which is a quadratic polynomial with \(|\varphi''|=4\pi|\lambda|\) on each of the two intervals. By Lemma 3(ii) \(|\hat g_\lambda(k)|\le2\cdot8\,(4\pi|\lambda|)^{-1/2}\le5|\lambda|^{-1/2}\).

(b) By Cauchy-Schwarz \(\sum_{|k|<|\lambda|}|\hat g_\lambda(k)|\le(2|\lambda|)^{1/2}\|g_\lambda\|_2=(2|\lambda|)^{1/2}\). Let \(|k|\ge|\lambda|\). Then \(|\varphi'|=2\pi|\lambda\psi'-k|\ge2\pi(|k|-\frac{|\lambda|}2)\ge\pi|k|\). The functions \(\varphi'\) and \(e^{i\varphi}\) are 1-periodic and Lipschitz, so partial integration over a period gives \(\hat g_\lambda(k)=\int\frac1{i\varphi'}(e^{i\varphi})'=\int e^{i\varphi}\frac{\varphi''}{i\varphi'^2}\), hence \(|\hat g_\lambda(k)|\le\frac{4\pi|\lambda|}{\pi^2k^2}=\frac{4|\lambda|}{\pi k^2}\). As \(\sum_{k\ge m}k^{-2}\le\frac2m\), the \(k\) with \(|k|\ge|\lambda|\) contribute at most \(2\cdot\frac{4|\lambda|}\pi\cdot\frac2{|\lambda|}=\frac{16}\pi\). Total: \(\le(\sqrt2+\frac{16}\pi)|\lambda|^{1/2}\le7|\lambda|^{1/2}\).

(c) Let \(I=\{k_1,\dots,k_2\}\), \(c_1=k_2+\frac12\), \(c_2=k_1-\frac12\). Then \(\sum_{k\in I}e(kt)=\frac{e(c_1t)-e(c_2t)}{2i\sin\pi t}\). For \(0<|t|\le\frac12\) we have \(|\frac1{\sin\pi t}-\frac1{\pi t}|\le\frac{\pi^2}{24}<0.42\), because for \(u=\pi|t|\in(0,\frac\pi2]\): \(0\le\frac1{\sin u}-\frac1u=\frac{u-\sin u}{u\sin u}\le\frac{u^3/6}{2u^2/\pi}=\frac{\pi u}{12}\). Therefore
\[\Big|\sum_{k\in I}\hat g_\lambda(k)e(kx)\Big|=\Big|\int_{-1/2}^{1/2}g_\lambda(x-t)\sum_{k\in I}e(kt)\,dt\Big|\le\frac{|H(c_1)|+|H(c_2)|}{2\pi}+0.42,\qquad H(c)=\lim_{\epsilon\to0}\int_{\epsilon<|t|<\frac12}g_\lambda(x-t)\,e(ct)\,\frac{dt}t\]
(the limit exists because \(g_\lambda\) is Lipschitz). *Claim:* \(|H(c)|\le73\) for all \(x,c\in\mathbb R\) and \(\lambda\in\mathbb Z\setminus\{0\}\). The claim gives (c), since \(\frac{146}{2\pi}+0.42<25\).

*Proof of the claim.* \(g_\lambda(x-t)e(ct)=e^{i\varphi(t)}\) with \(\varphi(t)=2\pi(\lambda\psi(x-t)+ct)\). Let \(\Lambda=4\pi|\lambda|\ge4\pi\) and \(\omega=\varphi'(0)\). We have \(\varphi''=\pm\Lambda\) except at the points \(t\) with \(x-t\in\frac14+\frac12\mathbb Z\), and at most two of these points are in \((-\frac12,\frac12)\). So \(|\varphi'(t)-\omega|\le\Lambda|t|\) and \(|\varphi(t)-\varphi(0)|\le|\omega||t|+\frac12\Lambda t^2\). Since \(\frac1t\) is odd, we get for \(0<r\le\frac12\)
\[\Big|\lim_{\epsilon\to0}\int_{\epsilon<|t|<r}e^{i\varphi(t)}\frac{dt}t\Big|\le\int_{|t|<r}\frac{|\varphi(t)-\varphi(0)|}{|t|}\,dt\le2|\omega|r+\tfrac12\Lambda r^2.\tag{2.1}\]
For \(0<r<r'\le\frac12\) the set \(\{r<|t|<r'\}\) consists (up to finitely many points) of at most 4 intervals on which \(\varphi\) is a quadratic polynomial with \(|\varphi''|=\Lambda\). By Lemma 3(iii)
\[\Big|\int_{r<|t|<r'}e^{i\varphi(t)}\frac{dt}t\Big|\le\frac{32}{\sqrt\Lambda\,r},\quad\text{and it is}\ \le\frac{12}{\rho r}\ \text{if}\ |\varphi'|\ge\rho\ \text{on}\ \{r<|t|<r'\}.\tag{2.2}\]
*Case 1:* \(|\omega|\le\sqrt{2\Lambda}\). Use (2.1) with \(r=\Lambda^{-1/2}<\frac12\) and (2.2) with this \(r\) and \(r'=\frac12\): \(|H(c)|\le2\sqrt2+\frac12+32<36\).
*Case 2:* \(|\omega|>\sqrt{2\Lambda}\) (which is \(>5\)). Let \(r_1=\frac1{|\omega|}<\frac12\) and \(r_2=\min(\frac{|\omega|}{2\Lambda},\frac12)\); then \(r_1<r_2\). By (2.1) the part \(|t|<r_1\) contributes at most \(2+\frac\Lambda{2\omega^2}\le2.25\). For \(r_1<|t|<r_2\) we have \(|\varphi'(t)|\ge|\omega|-\Lambda|t|\ge\frac{|\omega|}2\), so by (2.2) this part is \(\le12\cdot\frac2{|\omega|}\cdot|\omega|=24\). If \(r_2<\frac12\), then \(r_2=\frac{|\omega|}{2\Lambda}\) and by (2.2) the part \(r_2<|t|<\frac12\) is \(\le\frac{32}{\sqrt\Lambda}\cdot\frac{2\Lambda}{|\omega|}=\frac{64\sqrt\Lambda}{|\omega|}\le\frac{64}{\sqrt2}<45.3\). Total \(<73\). ∎

*Remark (not used).* The simpler chirp \(e(\lambda x^2)\), \(|x|\le\frac12\), is not suitable. Its phase has a corner at \(x=\frac12\), and there the partial sums over frequency intervals grow like \(\log\lambda\). This is why the \(C^{1,1}\) phase \(\psi\) is used.

## 3. Cancellation of the quadratic phases; polynomial chirps

Let \(n\ge2\), \(d=4^n\), and let \(v(1),\dots,v(d)\) be a list of all elements of \(\{-2,-1,1,2\}^n\), \(v(i)=(v_1(i),\dots,v_n(i))\). For \(\eta\in\{-1,0,1\}^n\) put \(w_i(\eta)=\sum_{j=1}^n\eta_jv_j(i)\in\mathbb Z\). Clearly \(|w_i(\eta)|\le2n\).

**Lemma 5.** (a) If \(\eta\ne0\), there is an \(i\) with \(w_i(\eta)\ne0\). (b) If \(|\eta|\ge2\), there is an \(i\) with \(w_i(\eta)=0\).

*Proof.* (a) Take the \(i\) with \(v_j(i)=\eta_j\) for \(j\in\operatorname{supp}\eta\) and \(v_j(i)=1\) otherwise; then \(w_i(\eta)=|\eta|\). (b) There are \(u_j\in\{-2,-1,1,2\}\) (\(j\in\operatorname{supp}\eta\)) with \(\sum_ju_j=0\): if \(|\eta|\) is even take \(1,-1,1,-1,\dots\); if \(|\eta|\ge3\) is odd take \(1,1,-2\) and then \(1,-1,1,-1,\dots\). Take the \(i\) with \(v_j(i)=\eta_ju_j\) for \(j\in\operatorname{supp}\eta\) and \(v_j(i)=1\) otherwise; then \(w_i(\eta)=\sum_j\eta_j^2u_j=0\). ∎

**Lemma 6.** For all integers \(n\ge2\), \(M\ge1\) there is an integer \(R=R(n,M)\ge1\) such that the trigonometric polynomials \(p_v=F_R*g_{vM}\), \(v\in\{\pm1,\pm2\}\) (\(F_R\) the Fejér kernel, so \(\deg p_v\le R-1\)) have the following properties.
(a) \(|p_v|\le1\), \(\overline{p_v}=p_{-v}\), \(|\hat p_v(k)|\le5M^{-1/2}\) for all \(k\), and \(\int|p_v|^2\ge1-2M^{-1/2}\).
(b) \(\|\sum_{k\in I}\hat p_v(k)e(kx)\|_\infty\le25\) for every interval \(I\subset\mathbb Z\), finite or infinite.
(c) Let \(1\le m\le n\), \(u_1,\dots,u_m\in\{\pm1,\pm2\}\), \(w=u_1+\dots+u_m\), \(P=p_{u_1}\cdots p_{u_m}\). If \(w=0\), then \(\|P\|_A\le2\). If \(w\ne0\), then \(\|P\|_A\le8(2nM)^{1/2}\), and \(|\hat P(k)|\le6M^{-1/2}\) for all \(k\).

*Proof.* \(F_R\) is real, \(F_R\ge0\), \(\int F_R=1\), and \(\hat p_v(k)=(1-\frac{|k|}R)_+\hat g_{vM}(k)\). This gives the first two statements of (a) and, with Lemma 4(a), the third. (b) The sum is \(F_R*\sum_{k\in I,|k|<R}\hat g_{vM}(k)e(kx)\); use Lemma 4(c). (c) By Lemma 4(b) \(\|g_{vM}\|_A<\infty\), so \(\|p_v-g_{vM}\|_A=\sum_k\min(1,\frac{|k|}R)|\hat g_{vM}(k)|\to0\) as \(R\to\infty\). Multiplication is continuous in the norm \(\|\cdot\|_A\), hence \(p_{u_1}\cdots p_{u_m}\to g_{u_1M}\cdots g_{u_mM}=g_{wM}\) in this norm for each of the finitely many choices of \(m,u_1,\dots,u_m\). Fix \(R=R(n,M)\) such that all these differences have \(A\)-norm \(\le M^{-1/2}\). If \(w=0\), then \(\|P\|_A\le\|1\|_A+M^{-1/2}\le2\). If \(w\ne0\), then \(1\le|w|\le2n\), and Lemma 4 gives \(\|P\|_A\le7(2nM)^{1/2}+M^{-1/2}\le8(2nM)^{1/2}\) and \(|\hat P(k)|\le5M^{-1/2}+M^{-1/2}\). Finally, by the case \(m=1\), \(\|p_v\|_2\ge\|g_{vM}\|_2-\|p_v-g_{vM}\|_A\ge1-M^{-1/2}\), which gives the last statement of (a). ∎

## 4. The parameters and the order of their choice

For \(n=1\) claim (1) is trivial (\(J(x)=x\cdot1\), \(Q(f)=\hat f(0)=S_0f\)). Let \(n\ge2\) be given; \(d=4^n\) and \(v(1),\dots,v(d)\) are as in section 3. Put
\[a(M)=2^{n+1}\big(8(2nM)^{1/2}\big)^{d-1},\qquad b(M)=\big(M^{1/2}/5\big)^d .\]

1. **\(M\)** (depends only on \(n\)): an integer \(M\ge64d^2\) with \(b(M)\ge a(M)+2\). It exists: \(b(M)/a(M)=c(n)M^{1/2}\) with \(c(n)^{-1}=5^d\,2^{n+1}(8\sqrt{2n})^{d-1}\), \(a(M)\ge1\), and as soon as \(c(n)M^{1/2}\ge3\) we have \(b(M)\ge3a(M)\ge a(M)+2\). From \(M^{-1/2}\le\frac1{8d}=\frac1{8\cdot4^n}\) we get
\[2dM^{-1/2}\le\tfrac14,\qquad2^n\cdot6M^{-1/2}\le1,\qquad(n-1)\cdot6M^{-1/2}\le\tfrac14,\qquad5M^{-1/2}\le\tfrac12.\tag{4.1}\]
2. **\(L\)** (depends only on \(n,M\)): the smallest integer \(L\ge0\) with \(\|D_L\|_1\ge a(M)\). Put \(X=\|D_L\|_1\). Since \(a(M)>1=\|D_0\|_1\), we have \(L\ge1\), and Lemma 2(b) gives
\[a(M)\le X\le a(M)+2\le b(M).\tag{4.2}\]
3. **\(R=R(n,M)\)** from Lemma 6, and \(B=4nR\).
4. **\(N=8(L+1)^2\)**, \(N_i=NB^{i-1}\) for \(1\le i\le d\), and \(K=NB^d\).

These numbers are huge and depend on \(n\), but none of the constants \(25,51,15,168,16,\dots\) below depends on them.

## 5. The functions \(\Phi_j\)

\[\Phi_j(\theta)=\prod_{i=1}^dp_{v_j(i)}(N_i\theta),\qquad j=1,\dots,n .\]

**Digits.** Let \(k,k'\in\mathbb Z^d\), \(|k_i|,|k_i'|\le n(R-1)\), \(k\ne k'\), and let \(s\) be the largest index with \(k_s\ne k_s'\). Then
\[\sum_ik_iN_i-\sum_ik_i'N_i\ \text{ has the sign of }\ k_s-k_s',\tag{5.1}\]
because \(\sum_{i<s}|k_i-k_i'|N_i\le2n(R-1)\sum_{i<s}N_i\le2n(R-1)\frac{N_s}{B-1}<N_s\). So the numbers \(\sum_ik_iN_i\) are different for different \(k\), and they are ordered lexicographically (first compare \(k_d\), then \(k_{d-1}\), and so on). Consequently, if \(P_1,\dots,P_d\) are trigonometric polynomials of degree \(\le n(R-1)\) and \(\Pi(\theta)=\prod_iP_i(N_i\theta)\), then
\[\hat\Pi\Big(\sum_ik_iN_i\Big)=\prod_i\hat P_i(k_i)\quad(|k_i|\le n(R-1)),\qquad\hat\Pi(m)=0\ \text{for all other}\ m.\tag{5.2}\]
By Lemma 6(a), \(\Phi^\eta(\theta)=\prod_{i=1}^dP_{i,\eta}(N_i\theta)\) with \(P_{i,\eta}=\prod_{j\in\operatorname{supp}\eta}p_{\eta_jv_j(i)}\). So \(P_{i,\eta}\) is a product of \(|\eta|\le n\) polynomials \(p_u\) whose indices \(u\) have the sum \(w_i(\eta)\), and \(\deg P_{i,\eta}\le n(R-1)\).

**Lemma 7.**
(i) \(|\Phi_j|\le1\). All frequencies of every \(\Phi^\eta\) are multiples of \(N\). The frequencies \(m\) of \(\Phi_j\) satisfy \(|m|\le K/8\).
(ii) \(|\hat\Phi_j(m)|\le(5M^{-1/2})^d=1/b(M)\le1/X\) for all \(m\).
(iii) \(\|\sum_{m\ge m_0}\hat\Phi_j(m)e(m\theta)\|_\infty\le51\) for every \(m_0\in\mathbb Z\).
(iv) If \(|\eta|\ge2\), then \(\|\Phi^\eta\|_A\le2^{-n}a(M)\le2^{-n}X\).
(v) If \(\eta\ne0\), then \(|\int\Phi^\eta|\le6M^{-1/2}\).
(vi) \(\frac34\le\int|\Phi_j|^2\le1\).

*Proof.* (i) \(|m|\le(R-1)\sum_iN_i\le(R-1)\frac{NB^d}{B-1}\le\frac RBK\le\frac K8\). The rest is clear.

(ii) Use (5.2), \(|\hat p_v(k)|\le5M^{-1/2}\) and (4.2).

(iii) Write \(p_i=p_{v_j(i)}\) and let \(k\) run through the box \(|k_i|\le R-1\) \((1\le i\le d)\). If no \(k\) in the box has \(\sum_ik_iN_i\ge m_0\), the sum in (iii) is \(0\). Otherwise let \(\kappa\) be the one with the smallest value \(\sum_i\kappa_iN_i\ge m_0\). By (5.1) the set of all \(k\) in the box with \(\sum_ik_iN_i\ge m_0\) is the disjoint union of \(\{\kappa\}\) and of the sets \(E_s=\{k:\ k_i=\kappa_i\text{ for }i>s,\ k_s>\kappa_s,\ k_i\text{ arbitrary for }i<s\}\), \(s=1,\dots,d\). So by (5.2) the sum in (iii) equals
\[\prod_{i=1}^d\hat p_i(\kappa_i)e(\kappa_iN_i\theta)+\sum_{s=1}^d\ \Big[\prod_{i>s}\hat p_i(\kappa_i)e(\kappa_iN_i\theta)\Big]\Big[\sum_{k_s>\kappa_s}\hat p_s(k_s)e(k_sN_s\theta)\Big]\Big[\prod_{i<s}p_i(N_i\theta)\Big].\]
By Lemma 6(a),(b) and (4.1) its modulus is at most \(1+\sum_{s=1}^d(5M^{-1/2})^{d-s}\cdot25\cdot1\le1+25\cdot2=51\).

(iv) \(\|\Phi^\eta\|_A\le\prod_i\|P_{i,\eta}\|_A\). By Lemma 6(c) every factor is \(\le8(2nM)^{1/2}\). By Lemma 5(b) there is an \(i\) with \(w_i(\eta)=0\), and for it the factor is \(\le2\). So \(\|\Phi^\eta\|_A\le2\big(8(2nM)^{1/2}\big)^{d-1}=2^{-n}a(M)\); then use (4.2).

(v) By (5.2) \(\int\Phi^\eta=\prod_i\hat P_{i,\eta}(0)\). All factors have modulus \(\le1\), and by Lemma 5(a) and Lemma 6(c) at least one has modulus \(\le6M^{-1/2}\).

(vi) \(|\Phi_j(\theta)|^2=\prod_i|p_{v_j(i)}(N_i\theta)|^2\), and \(|p_v|^2=p_vp_{-v}\) has degree \(\le2(R-1)\le n(R-1)\). By (5.2), Lemma 6(a) and (4.1): \(1\ge\int|\Phi_j|^2=\prod_i\int|p_{v_j(i)}|^2\ge(1-2M^{-1/2})^d\ge1-2dM^{-1/2}\ge\frac34\). ∎

## 6. The operator \(Q_0:U\to\ell^1_n\)

For \(f\in U\) let \(Q_0f=(Q_1(f),\dots,Q_n(f))\), where
\[Q_j(f)=\frac1X\int f(\theta)\,e(-K\theta)\,D_L(\theta)\,\Phi_j(\theta)\,d\theta .\]

**Lemma 8.** \(\sum_{j=1}^n|Q_j(f)|\le16\|f\|_U\) for all \(f\in U\).

*Proof.* Let \(\varepsilon\in\mathbb C^n\) with \(|\varepsilon_j|=1\) for all \(j\), and \(\mathcal R_\varepsilon=\prod_{j=1}^n(1+\operatorname{Re}(\varepsilon_j\Phi_j))\). By \(|\Phi_j|\le1\), \(\mathcal R_\varepsilon\ge0\). From \(\operatorname{Re}w=\frac12(w+\overline w)\) we get
\[\mathcal R_\varepsilon=\sum_{\eta\in\{-1,0,1\}^n}2^{-|\eta|}c_\eta\Phi^\eta,\qquad c_\eta=\prod_{\eta_j=1}\varepsilon_j\prod_{\eta_j=-1}\overline{\varepsilon_j},\quad|c_\eta|=1,\ c_0=1,\qquad\sum_\eta2^{-|\eta|}=(1+\tfrac12+\tfrac12)^n=2^n.\tag{6.1}\]
By Lemma 7(v) and (4.1), \(\int \mathcal R_\varepsilon\le1+2^n\cdot6M^{-1/2}\le2\).

*Step 1: the whole product.* All frequencies of \(\mathcal R_\varepsilon\) are multiples of \(N\), so \(\mathcal R_\varepsilon\) has the period \(\frac1N\). On \(I_q=[\frac qN,\frac{q+1}N]\) the function \(|D_L|\) varies by at most \(\frac1N\|D_L'\|_\infty\le\frac{2\pi L(L+1)}N\le1\), so \(|D_L|\le N\int_{I_q}|D_L|+1\) on \(I_q\). Hence
\[\int|D_L|\mathcal R_\varepsilon\le\sum_{q=0}^{N-1}\Big(N\int_{I_q}|D_L|+1\Big)\int_{I_q}\mathcal R_\varepsilon=\sum_{q=0}^{N-1}\Big(N\int_{I_q}|D_L|+1\Big)\frac1N\int \mathcal R_\varepsilon=(X+1)\int \mathcal R_\varepsilon\le2(X+1)\le4X .\]
So the functional \(\mathcal F_\varepsilon(f)=\frac1X\int f\,e(-K\theta)D_L\mathcal R_\varepsilon\,d\theta\) satisfies \(|\mathcal F_\varepsilon(f)|\le4\|f\|_\infty\le4\|f\|_U\).

*Step 2: removal of the terms with \(|\eta|\ne1\).* Insert (6.1). By Lemma 1 the term \(\eta=0\) gives a functional of norm \(\le\frac2X\le2\) on \(U\). By Lemma 1 and Lemma 7(iv) the terms with \(|\eta|\ge2\) give together a functional of norm \(\le\sum_\eta2^{-|\eta|}\cdot\frac2X\cdot2^{-n}X=2\). The sum of the terms with \(|\eta|=1\) is \(\sum_j\operatorname{Re}(\varepsilon_j\Phi_j)\). So the functional \(\mathcal G_\varepsilon(f)=\frac1X\int f\,e(-K\theta)D_L\sum_j\operatorname{Re}(\varepsilon_j\Phi_j)\,d\theta\) satisfies \(\|\mathcal G_\varepsilon\|_{U^*}\le4+2+2=8\).

*Step 3.* For \(w\in\mathbb C\) we have \(w=\operatorname{Re}w-i\operatorname{Re}(iw)\). Hence \(\sum_j\varepsilon_jQ_j=\mathcal G_\varepsilon-i\mathcal G_{i\varepsilon}\), and \(\|\sum_j\varepsilon_jQ_j\|_{U^*}\le16\) whenever all \(|\varepsilon_j|=1\). For given \(f\) choose \(\varepsilon\) such that \(\varepsilon_jQ_j(f)=|Q_j(f)|\) for all \(j\). ∎

## 7. The functions \(f_k\): all partial sums are bounded

Let \(h\) be the polynomial of Lemma 2(c) and \(f_k(\theta)=e(K\theta)\,\overline{\Phi_k(\theta)}\,h(\theta)\), \(k=1,\dots,n\).

**Lemma 9.** \(f_k\) is a polynomial in \(z\), and \(\|f_k\|_U\le168\).

*Proof.* \(f_k=\sum_{m\in N\mathbb Z}\overline{\hat\Phi_k(m)}\,e((K-m)\theta)\,h(\theta)\). The summand with index \(m\) ("block \(m\)") has its frequencies in \([K-m-(2L-1),\,K-m+(2L-1)]\). If \(\hat\Phi_k(m)\ne0\), then \(|m|\le K/8\) and \(2L\le N\le K/8\), so all frequencies of block \(m\) are \(\ge0\); thus \(f_k\) is a polynomial in \(z\). Since \(N=8(L+1)^2>4L\), the intervals of different blocks are disjoint, and a larger \(m\) means a lower block. Let \(r\ge0\), and let \(m_1\) be the smallest \(m\in N\mathbb Z\) with \(K-m-(2L-1)\le r\). The blocks \(m>m_1\) lie completely in \((-\infty,r]\), because their top is \(\le K-m_1-N+(2L-1)<K-m_1-(2L-1)\le r\). The blocks \(m<m_1\) lie completely in \((r,\infty)\). Only block \(m_1\) can be cut. So
\[S_rf_k=e(K\theta)\,h(\theta)\,\overline{\sum_{m>m_1}\hat\Phi_k(m)e(m\theta)}\;+\;\overline{\hat\Phi_k(m_1)}\,e((K-m_1)\theta)\sum_{l\le r-K+m_1}\hat h(l)e(l\theta).\]
By Lemma 7(iii) the first term has modulus \(\le3\cdot51=153\). By Lemma 7(ii) and Lemma 2(c) the second has modulus \(\le\frac1X\cdot15X=15\). ∎

(Here the smallness of the Fourier coefficients of \(\Phi_k\) is essential: the partial sums of \(h\) alone have size about \(\log L\sim X\).)

## 8. End of the proof of (1)

*Almost biorthogonality.* \(Q_j(f_k)=\frac1X\int\Phi_j\overline{\Phi_k}\cdot hD_L\). The frequencies of \(\Phi_j\overline{\Phi_k}\) are multiples of \(N\), those of \(hD_L\) lie in \([-(3L-1),3L-1]\), and \(3L-1<N\). So only the frequency \(0\) of \(\Phi_j\overline{\Phi_k}\) contributes, and
\[a_{jk}:=Q_j(f_k)=\int\Phi_j\overline{\Phi_k}\cdot\frac1X\int hD_L=\int\Phi_j\overline{\Phi_k}.\]
By Lemma 7(vi) \(\frac34\le a_{kk}\le1\). For \(j\ne k\), \(\Phi_j\overline{\Phi_k}=\Phi^\eta\) with \(\eta_j=1,\eta_k=-1\) and all other \(\eta_i=0\), so \(|a_{jk}|\le6M^{-1/2}\) by Lemma 7(v). With (4.1): \(\sum_j|a_{jk}-\delta_{jk}|\le\frac14+(n-1)\cdot6M^{-1/2}\le\frac12\) for every \(k\).

*The operators.* Let \(J:\ell^1_n\to U\), \(J(x)=\sum_kx_kf_k\). By Lemma 9 \(\|J\|=\max_k\|f_k\|_U\le168\), and by Lemma 8 \(\|Q_0\|\le16\). The matrix of \(T=Q_0J:\ell^1_n\to\ell^1_n\) is \((a_{jk})\), so \(\|T-I\|=\max_k\sum_j|a_{jk}-\delta_{jk}|\le\frac12\). Hence \(T\) is invertible and \(\|T^{-1}\|\le2\). Put \(Q=T^{-1}Q_0\). Then \(QJ=I\), \(\|Q\|\le32\), and
\[\|J\|\,\|Q\|\le168\cdot32=5376\qquad\text{for every }n.\qquad\blacksquare\]

## 9. Proof of (2)

For given \(n\) let \(J,Q\) be the operators of (1), \(\|J\|\|Q\|\le C\). Identify \((\ell^1_n)^*=\ell^\infty_n\). Then \(Q^*:\ell^\infty_n\to U^*\), \(J^*:U^*\to\ell^\infty_n\), \(J^*Q^*=(QJ)^*=I\). Let \(e_1,\dots,e_n\) be the unit vectors of \(\ell^\infty_n\) and \(x_j=Q^*e_j\in U^*\). Then
\[\Big\|\sum_j\varepsilon_jx_j\Big\|_{U^*}\le\|Q\|\ \text{ if all }|\varepsilon_j|\le1,\qquad\|x_j\|_{U^*}\ge\frac{\|J^*x_j\|}{\|J^*\|}=\frac1{\|J\|}.\tag{9.1}\]

*No finite cotype.* Suppose that \(U^*\) has cotype \(q<\infty\), i.e. \((\sum_j\|x_j\|^q)^{1/q}\le c_q(\mathbb E\|\sum_jr_jx_j\|^2)^{1/2}\) for all finite families, with independent random signs \(r_j\). By (9.1) \(n^{1/q}/\|J\|\le c_q\|Q\|\), so \(n^{1/q}\le c_qC\) for all \(n\), a contradiction.

*No Grothendieck property.* Suppose that every bounded operator \(U^*\to\ell^2\) is 1-summing. The space \(\Pi_1(U^*,\ell^2)\) of the 1-summing operators with the norm \(\pi_1\) is a Banach space, and \(\|T\|\le\pi_1(T)\) (J. Diestel, H. Jarchow, A. Tonge, *Absolutely Summing Operators*, Cambridge 1995, Ch. 2). So the inclusion of \(\Pi_1(U^*,\ell^2)\) into the space of all bounded operators is a continuous bijection of Banach spaces, and by the open mapping theorem there is a \(c<\infty\) with \(\pi_1(T)\le c\|T\|\) for all bounded \(T:U^*\to\ell^2\). Let \(T_n=n^{-1/2}\iota_nJ^*\), where \(\iota_n:\ell^\infty_n\to\ell^2_n\subset\ell^2\) is the identity map; \(\|\iota_n\|=n^{1/2}\). Then \(\|T_n\|\le\|J\|\) and \(T_nx_j=n^{-1/2}e_j\). By the definition of \(\pi_1\) and by (9.1)
\[n^{1/2}=\sum_{j=1}^n\|T_nx_j\|\le\pi_1(T_n)\sup_{\xi\in U^{**},\,\|\xi\|\le1}\sum_j|\xi(x_j)|=\pi_1(T_n)\sup_{|\varepsilon_j|=1}\Big\|\sum_j\varepsilon_jx_j\Big\|\le c\,\|J\|\,\|Q\|\le cC\]
for all \(n\), a contradiction. \(\blacksquare\)

## 10. What was checked

**Second reading as a hostile referee (by hand).** Every displayed inequality and every numerical constant was recomputed. Points on which a referee would insist:

1. *Order of the parameters, no circularity.* \(n\to d,v\to M\to L\) (which fixes \(X\)) and \(R\to N\to K\). The bounds of Lemma 7(ii),(iv) depend only on \(n,M\), not on \(R,N,K\) or \(L\), so the window (4.2) can be fixed before \(R,N,K\) are chosen. Lemma 1 does not depend on \(N,K\) either.
2. *Uniformity in \(n\).* The constants that depend on \(n\) (namely \(5^d\), \(2^{n+1}\), \((8\sqrt{2n})^{d-1}\)) occur only in the choice of \(M\). The final constant uses only \(25,51,3,15\) (for \(J\)) and \(4,2,2,2\) and \(\|T^{-1}\|\le2\) (for \(Q\)).
3. *All partial sums, also those that cut a block.* Lemma 9. The logarithmic partial sums of \(h\) occur in one block only and are multiplied by one coefficient \(|\hat\Phi_k(m_1)|\le1/X\). Cuts inside \(\overline{\Phi_k}\) are Lemma 7(iii), and there the factors \((5M^{-1/2})^{d-s}\) give a convergent series, so there is no factor \(d\).
4. *\(|\Phi_j|\le1\) exactly* is needed for \(\mathcal R_\varepsilon\ge0\) and for the products over \(i<s\) in Lemma 7(iii). This is why the positive Fejér kernel is used in Lemma 6.
5. *Products of up to \(n\) factors* have digits up to \(n(R-1)\); \(B=4nR\) is large enough for (5.1).
6. *Single factors are not killed.* \(\|\Phi_j\|_A\ge\int|\Phi_j|^2/\max|\hat\Phi_j|\ge\frac34b(M)\ge\frac34X\), so Lemma 1 gives nothing small for \(|\eta|=1\), in accordance with \(Q_j(f_j)\ge\frac34\).
7. *Second derivation of Lemma 8.* For \(\|f\|_U\le1\) let \(F=f\,e(-K\theta)D_L/X\) and \(W(\theta)=\frac1N\sum_{s=0}^{N-1}F(\theta+\frac sN)\). Then \(|W|\le\frac{X+1}X\le2\), \(|\hat W|\le\frac2X\) (partial sums of \(f\) at \(1\)), and \(\int f\,e(-K\theta)\frac{D_L}X\Phi^\eta=\int W\Phi^\eta\) for all \(\eta\). So \(|\int W\mathcal R_\varepsilon|\le4\) and \(|\int W\Phi^\eta|\le\frac2X\|\Phi^\eta\|_A\), the same bounds as in section 6.
8. *No conflict with the disc algebra*, whose dual has cotype 2 (Bourgain): Lemma 1 is false for the norm \(\|f\|_\infty\) (test \(g=1\), \(f=e(K\theta)h/3\) with large \(K\): the functional has the value \(\frac13\), not \(O(1/X)\)). The proof really uses the norm of \(U\).
9. Complex scalars are treated (complex \(\varepsilon_j\), Step 3 of Lemma 8); \(n=1\) is treated separately.

**Numerical tests** (numpy, double precision, suprema over samples; these are tests, not part of the proof).

| Tested | Range | Found | Proved bound |
|---|---|---|---|
| Lemma 4(a): \(\max_k\lvert\hat g_\lambda(k)\rvert\,\lambda^{1/2}\) | \(\lambda=1,\dots,3000\) (9 values) | \(\le1.46\) | 5 |
| Lemma 4(b): \(\lVert g_\lambda\rVert_A\,\lambda^{-1/2}\) | same | \(\le1.43\) | 7 |
| Lemma 4(c): sums over frequency intervals | same | \(\le1.49\) | 25 |
| Claim in Lemma 4: \(\lvert H(c)\rvert\) | \(\lambda=1,\dots,1000\), 7500 samples | \(\le5.4\) | 73 |
| Lemma 2(b): increments of \(\lVert D_L\rVert_1\); ratio to \(\max(1,\frac4{\pi^2}\log(L+1))\) | \(L=1,\dots,200\) | \(\le0.44\); \(\ge1.43\) | 2; 1 |
| Lemma 2(c): \(\lVert h\rVert_\infty\); partial sums of \(h\) divided by \(X\) | 9 values \(L\le200\) | \(\le1.44\); \(\le1.0\) | 3; 15 |
| Lemma 5 | all \(\eta\), \(n=2,\dots,6\) | true | |
| Lemma 6(c), \(M=100\), products of \(n=2,3,4\) factors: \(w=0\): \(\lVert P\rVert_A\); \(w\ne0\): \(\lVert P\rVert_A(2nM)^{-1/2}\), \(\max\lvert\hat P\rvert M^{1/2}\) | all \(u\) | \(\le1.001\); \(\le0.93\), \(\le1.43\) | 2; 8, 6 |
| Lemma 7(iii), \(d=3\), all \(v\in\{\pm1,\pm2\}^3\), all cuts \(m_0\) | 12 random \(\theta\) each | \(\le1.15\) | 51 |
| Lemma 9, \(n=d=2\), \(M=10,20,40\), all partial sums of \(f_1,f_2\) | 304 points \(\theta\) | \(\le1.74\) | 168 |
| Lemma 8, Step 1, \(n=d=2\), \(M=4,8,12\): \(\min \mathcal R_\varepsilon\); \(\int \mathcal R_\varepsilon\); \(\frac1X\int\lvert D_L\rvert \mathcal R_\varepsilon\) | 8 random \(\varepsilon\) each | \(>0\); \(\le1.33\); \(\le1.33\) | 0; 2; 4 |
| Section 8, \(n=d=2\): \(Q_j(f_j)\); \(\lvert Q_1(f_2)\rvert\) by direct quadrature | \(M=4,8,12\) (with \(R=24,40,48\)) | 0.85, 0.82, 0.78; 0.31, 0.21, 0.17 | \(\to1\) for \(R\to\infty\); \(O(M^{-1/2})\) |
| Lemma 1: quotient of the two sides | 40 random \(f,g,K,L\) | \(\le0.18\) | 1 |

For \(n=2\) two vectors \(v(1),v(2)\) suffice for Lemma 5(b). In the tests of Lemma 8 (Step 1), Lemma 9 and section 8 they were \((1,1),(1,-1)\).

*Window (4.2) with the true norms of the chirps*, i.e. \(2^n\max_{|\eta|\ge2}\prod_i\|g_{w_i(\eta)M}\|_A\le X\le\min_j\prod_i1/\max_k|\hat g_{v_j(i)M}(k)|\). For \(n=2\) with the vectors \((-2,-2),(-2,2)\) it is \([74.4,\,98.4]\) at \(M=100\) and \([723,\,9699]\) at \(M=10^4\). For \(n=3\) with 6 suitable vectors it is empty at \(M=10^4\) and open at \(M=10^5\). So it opens as predicted.

*Unsuitable chirp.* \(e(\lambda x^2)\), \(|x|\le\frac12\), gave suprema of interval sums \(1.43,1.57,1.91,2.02\) for \(\lambda=10,100,1000,3000\): slow growth, as said in the remark after Lemma 4.

*Not tested:* Lemma 8 as a whole. Its bound 16 is better than the trivial bound \(\sum_j|Q_j(f)|\le n\|f\|_U\) only for \(n>16\), and there the parameters are astronomically large. So this lemma rests on the proof only (its single steps were tested as listed, and item 7 above is a second derivation).

## 11. Log

- 13:55 start. 14:02 plan complete. 14:03-14:15 first numerics. 14:15-14:20 write-up of sections 0-9. 14:20-14:25 referee pass, further numerics, sections 10-11.
- Dead end: the chirp \(e(\lambda x^2)\) on \([-\frac12,\frac12]\) (corner, unbounded partial sums); replaced by the \(C^{1,1}\) phase \(\psi\).
- No repository file, no git command, no web search, no other agent was used.
