# BLIND.md: Open Problem 2 of Bourgain and Brezis, independent decision

**Date and time.** Tuesday 22 December 2026. Work started 06:33 UTC, write-up finished 08:09 UTC, Section 7(c) completed 08:13 UTC (machine clock).

**Rules kept.** Only the statement was used: no look at the repository, no git command, no web search (only numerical Python packages were downloaded). The Bourgain-Brezis paper was not consulted. Textbook facts are listed in Section 2 and quoted from memory.

## 0. The statement, copied word for word

```text
Notation. Let n >= 2 and 1 <= l <= n-1. Forms on R^n with coefficients in a space Z are written
Z(Lambda^l); d is the exterior derivative (in the sense of distributions). W^{s,p}(R^n) for an
integer s >= 1 and 1 < p < infinity is the usual inhomogeneous Sobolev space; more generally let
H^{s,p}(R^n) = (1 - Delta)^{-s/2} L^p for real s.

STATEMENT TO DECIDE (it may be true or false; find out which):
"Let s be an integer with 1 <= s <= n-1, p = n/s and 1 <= l <= n-1. There is a constant C such that
for every X in W^{s,p}(R^n; Lambda^l) there is Y in (W^{s,p} cap L^infinity)(R^n; Lambda^l) with dY
= dX and ||Y||_infinity + ||Y||_{W^{s,p}} <= C ||X||_{W^{s,p}}. More generally the same holds with
H^{s,p}, for every real s in (0, n) and p = n/s."

(Background: this is Open Problem 2 of Bourgain and Brezis, p. 297, for integer s; for s = 1 it is
their theorem. One cannot take Y = X, since W^{s,p} with sp = n does not embed in L^infinity. The
case p < 2 and the case p > 2 may need different arguments; treat both.)
```

## 1. Answer

**The statement is true**, for every real \(s\in(0,n)\) and every \(1\le l\le n-1\). One can even take \(Y\) continuous and vanishing at infinity.

**Theorem.** Let \(n\ge 2\), \(1\le l\le n-1\), \(0<s<n\), \(p=n/s\). There is \(C=C(n,s,l)\) such that every \(X\in H^{s,p}(\mathbb R^n;\Lambda^l)\) can be written \(X=Y+Z\) with \(dZ=0\), \(Y\in H^{s,p}\cap C_0(\mathbb R^n;\Lambda^l)\) and
\[\|Y\|_\infty+\|Y\|_{H^{s,p}}\le C\,\|X\|_{H^{s,p}} .\]

Then \(dY=dX\). For integer \(s\), \(W^{s,p}=H^{s,p}\) with equivalent norms (F1), so this contains the statement.

**Plan.** Put \(r=p'=n/(n-s)\). By duality (Section 5) the Theorem follows from an estimate for \(\Lambda^l\)-valued measures (Theorem 2):
\[\|\mu\|_{H^{-s,r}}\le C\big(\|\mu\|+\|d^*\mu\|_{H^{-s-1,r}}\big).\]
This is a bound from above for an integral \(\int\Phi(K*\mu)\,dx\), with \(K\) homogeneous of degree \(-n/r\) and \(\Phi\) positively homogeneous of degree \(r\). A point mass contributes to it, on every dyadic scale, a positive multiple of a spherical mean which is \(\le 0\). For a general \(\mu\), the error made on one scale by treating \(\mu\) as a family of far apart point masses is bounded by a quantity whose sum over all scales telescopes (Lemmas 1 and 2).

## 2. Conventions and standard facts

Throughout \(r=p'=\frac n{n-s}\in(1,\infty)\), so \(r(n-s)=n\) and \(r-1=\frac s{n-s}\). Note \(p<2\iff r>2\).

Forms are real valued (for complex forms treat real and imaginary parts). \(\Lambda^k\) carries the Euclidean norm for which the \(dx_I\) are orthonormal. For \(\theta\in\mathbb R^n\), \(\theta\lrcorner:\Lambda^k\to\Lambda^{k-1}\) is the adjoint of \(\eta\mapsto(\sum_j\theta_jdx_j)\wedge\eta\). Then \(d=\sum_j dx_j\wedge\partial_j\), and with \(d^*=-\sum_j e_j\lrcorner\partial_j\) we have \(\langle d^*\phi,\zeta\rangle=\langle\phi,d\zeta\rangle\) for distributions \(\phi\) and test forms \(\zeta\).

Since \(\sum_j dx_j\wedge(e_j\lrcorner a)=l\,a\) for \(a\in\Lambda^l\) (check it on \(dx_I\)), \(\sum_j|e_j\lrcorner a|^2=l|a|^2\). With \(\int_{S^{n-1}}\theta_i\theta_j\,d\sigma=\delta_{ij}|S^{n-1}|/n\) this gives
\[\frac1{|S^{n-1}|}\int_{S^{n-1}}|\theta\lrcorner a|^2\,d\sigma(\theta)=\frac ln|a|^2,\qquad a\in\Lambda^l. \tag{2.1}\]

\(\|f\|_{H^{\sigma,q}}=\|(1-\Delta)^{\sigma/2}f\|_{L^q}\) for \(\sigma\in\mathbb R\), \(1<q<\infty\). \(\|\mu\|\) is the total variation of a measure. Facts used:

* (F1) \(W^{s,p}=H^{s,p}\) with equivalent norms for integers \(s\ge0\), \(1<p<\infty\) (Stein, *Singular Integrals*, Ch. V, Thm 3).
* (F2) \((H^{s,p})^*=H^{-s,p'}\) isometrically, for the pairing extending \(\int\langle\phi,X\rangle dx\), because \((1-\Delta)^{s/2}:H^{s,p}\to L^p\) is an isometric isomorphism.
* (F3) \(\partial_j(1-\Delta)^{-1/2}\) is bounded on \(L^q\), \(1<q<\infty\) (Mikhlin). Hence \(\|d^*\phi\|_{H^{-s-1,r}}\le C\|\phi\|_{H^{-s,r}}\).
* (F4) For \(\sigma>0\), \((1-\Delta)^{-\sigma/2}f=G_\sigma*f\), \(G_\sigma(x)=\frac1{(4\pi)^{n/2}\Gamma(\sigma/2)}\int_0^\infty e^{-t-|x|^2/4t}\,t^{(\sigma-n)/2}\frac{dt}t\), and \(\|G_\sigma\|_{L^1}=1\) (Stein, Ch. V, §3).
* (F5) The dual of \(C_0(\mathbb R^n;\Lambda^l)\) is the space of finite \(\Lambda^l\)-valued Borel measures with the norm \(\|\mu\|\) (Riesz).
* (F6) If \(T:A\to B\) is a bounded operator between Banach spaces and \(\|T^*b^*\|\ge c\|b^*\|\) for all \(b^*\in B^*\) with some \(c>0\), then \(T\) is onto, and every \(b\in B\) has a preimage \(a\) with \(\|a\|\le\frac2c\|b\|\) (Rudin, *Functional Analysis*, Thm 4.13; Brezis, Thm 2.20).

## 3. A one-sided inequality for truncated kernels

### 3.1 Statement

Let \(V,W\) be finite-dimensional Euclidean spaces, \(0<s<n\), \(r=n/(n-s)\). Assume:

* \(K\in C^1(\mathbb R^n\setminus\{0\};\mathrm{Hom}(V,W))\) and \(K(tx)=t^{-(n-s)}K(x)\) for \(t>0\).
* (Φ1) \(\Phi:W\to\mathbb R\) satisfies \(\Phi(tw)=t^r\Phi(w)\) for \(t\ge0\).
* (Φ2) \(|\Phi(w)-\Phi(w')|\le L\,|w-w'|\,(|w|+|w'|)^{r-1}\).
* (H) \(\int_{S^{n-1}}\Phi(K(\theta)a)\,d\sigma(\theta)\le0\) for every \(a\in V\).

Fix \(\chi\in C_c^\infty(\mathbb R^n)\), radial and nonincreasing in \(|x|\), \(\chi=1\) for \(|x|\le1\), \(\chi=0\) for \(|x|\ge2\). For integers \(j\ge0\) put \(K_j(x)=\big(\chi(x)-\chi(2^{j+1}x)\big)K(x)\). This is a bounded \(C^1\) function supported in \(2^{-j-1}\le|x|\le2\).

**Proposition 1.** There is \(C\), depending only on \(n,s,K,\Phi,\chi\), such that for every finite \(V\)-valued Borel measure \(\mu\) on \(\mathbb R^n\) and every \(J\ge0\)
\[\int_{\mathbb R^n}\Phi(K_J*\mu)\,dx\le C\,\|\mu\|^r .\]

### 3.2 Notation

\(\nu=|\mu|\) is the total variation measure and \(S\) its support, so \(\nu(\mathbb R^n\setminus S)=0\). Let \(\delta=\min\{1,n-s\}\) and \(c_\delta=\sum_{i\in\mathbb Z}2^{-\delta|i|}=\frac{1+2^{-\delta}}{1-2^{-\delta}}\). For \(y\in\mathbb R^n\), \(i,j\in\mathbb Z\) let
\[m_i(y)=\nu(\overline B(y,2^{-i})),\quad d_i=m_i-m_{i+1}\ge0,\quad M_j=\sum_{i\in\mathbb Z}2^{-\delta|i-j|}m_i,\quad \Delta_j=\sum_{i\in\mathbb Z}2^{-\delta|i-j|}d_i .\]
\(M_j(y)\) is the mass seen from \(y\) on the scale \(2^{-j}\), with tails. \(\Delta_j(y)\) measures how far \(\nu\), seen from \(y\) on that scale, is from a point mass at \(y\). All these are Borel functions of \(y\) (\(m_i\) is upper semicontinuous), \(\Delta_j\le M_j\le c_\delta\|\mu\|\), and \(m_i(y)>0\), \(M_j(y)>0\) for \(y\in S\).

### 3.3 Lemma 1 (summation over the scales)

**Lemma 1.** \(\displaystyle\sum_{j\in\mathbb Z}\int_S\Delta_jM_j^{r-2}\,d\nu\le C(n,s)\,\|\mu\|^r.\)

*Proof.* Let \(\beta=r-1>0\), fix \(y\in S\). It suffices to prove \(\sum_j\Delta_jM_j^{\beta-1}\le C\|\mu\|^\beta\) at \(y\) and to integrate over \(d\nu(y)\). Note \(\sum_id_i\le\|\mu\|\).

*Case \(\beta\ge1\) (\(p\le2\)).* \(M_j\le c_\delta\|\mu\|\), so the sum is at most \((c_\delta\|\mu\|)^{\beta-1}\sum_j\Delta_j=(c_\delta\|\mu\|)^{\beta-1}c_\delta\sum_id_i\le (c_\delta\|\mu\|)^\beta\).

*Case \(0<\beta<1\) (\(p>2\)).* For every \(i\), \(M_j\ge2^{-\delta|i-j|}m_i\), and the exponent \(\beta-1\) is negative, so \(M_j^{\beta-1}\le2^{\delta(1-\beta)|i-j|}m_i^{\beta-1}\). Hence
\[\Delta_jM_j^{\beta-1}\le\sum_i2^{-\delta\beta|i-j|}\,d_i\,m_i^{\beta-1}.\]
By the mean value theorem \(m_i^\beta-m_{i+1}^\beta\ge\beta m_i^{\beta-1}(m_i-m_{i+1})\), that is \(d_im_i^{\beta-1}\le\frac1\beta(m_i^\beta-m_{i+1}^\beta)\). Summing over \(j\), then over \(i\) (telescoping), gives \(\sum_j\Delta_jM_j^{\beta-1}\le\frac{c_{\delta\beta}}\beta\|\mu\|^\beta\). ∎

### 3.4 Lemma 2 (one scale)

**Lemma 2.** Let \(A\ge1\) and let \(k,k'\in C^1(\mathbb R^n;\mathrm{Hom}(V,W))\) satisfy

* (a) \(|k(x)|+|k'(x)|\le A(1+|x|)^{-(n-s)}\),
* (b) \(|\nabla k|+|\nabla k'|\le A\),
* (c) \(k(x)=k'(x)\) for \(|x|\ge2\),
* (d) \(\int_{\mathbb R^n}\big[\Phi(k(x)a)-\Phi(k'(x)a)\big]dx\le0\) for every \(a\in V\).

Then for every finite \(V\)-valued measure \(\mu\), with \(C=C(n,s,A,L)\),
\[\int_{\mathbb R^n}\big[\Phi(k*\mu)-\Phi(k'*\mu)\big]dx\le C\int_S\Delta_0M_0^{r-2}\,d\nu ,\]
and the left integral converges absolutely.

*Proof.* Write \(M=M_0\), \(\Delta=\Delta_0\). \(C,c>0\) depend only on \(n,s,A,L\) and may change from line to line.

**Step 1 (tails).** For all \(y,y'\in\mathbb R^n\):
\[\int_{|z-y|\le1}|z-y|\,d\nu(z)+\int_{|z-y|>1}|z-y|^{-(n-s)}d\nu(z)\le2^n\Delta(y),\tag{3.1}\]
\[\int(1+|z-y|)^{-(n-s)}d\nu(z)\le2^{n+1}M(y),\tag{3.2}\]
\[M(y)\le C\,M(y')\quad\text{if }|y-y'|\le10,\tag{3.3}\]
\[M(y)\le c_\delta\big(m_0(y)+\Delta(y)\big).\tag{3.4}\]
The shell \(\{2^{-i-1}<|z-y|\le2^{-i}\}\) has \(\nu\)-mass \(d_i(y)\). On it \(|z-y|\le2^{-i}\le2^{-\delta|i|}\) if \(i\ge0\), and \(|z-y|^{-(n-s)}\le2^{(i+1)(n-s)}\le2^n2^{-\delta|i|}\) if \(i<0\). This is (3.1). The integral in (3.2) is at most \(m_0+2^n\Delta\le(1+2^n)M\). For (3.3): if \(i\le0\), then \(2^{-i}+10\le2^{-i+4}\), so \(m_i(y)\le m_{i-4}(y')\); if \(i>0\), then \(m_i(y)\le m_0(y)\le m_{-4}(y')\). Multiply by \(2^{-\delta|i|}\) and sum: \(M(y)\le2^{4\delta}(1+c_\delta)M(y')\). For (3.4): \(m_i\le m_0\) if \(i\ge0\), and \(m_i=m_0+\sum_{i\le k<0}d_k\) if \(i<0\); now use \(\sum_{i\le k}2^{-\delta|i|}\le c_\delta2^{-\delta|k|}\) for \(k<0\).

**Step 2 (crude bound).** Let \(D=\Phi(k*\mu)-\Phi(k'*\mu)\). By (a) and (3.2), \(|k*\mu(x)|+|k'*\mu(x)|\le CM(x)\). By (a) and (c), \(|k*\mu(x)-k'*\mu(x)|\le A\,\nu(\overline B(x,2))\). So (Φ2) gives
\[|D(x)|\le C\,\nu(\overline B(x,2))\,M(x)^{r-1}.\tag{3.5}\]
Since \(M\le c_\delta\|\mu\|\) and \(\int\nu(\overline B(x,2))dx=|\overline B(0,2)|\,\|\mu\|\), \(D\) is integrable.

**Step 3 (where \(\nu\) looks like a point mass).** Let \(\epsilon=2^{-13}/c_\delta\) and \(G=\{y\in S:\Delta(y)\le\epsilon M(y)\}\). Let \(y\in G\). By (3.4) \(M(y)\le c_\delta m_0(y)+\frac12M(y)\), so \(M(y)\le2c_\delta m_0(y)\). Moreover
\[m_{-10}(y)-m_{10}(y)=\sum_{i=-10}^{9}d_i(y)\le2^{10}\Delta(y)\le2^{10}\epsilon\cdot2c_\delta m_0(y)=\tfrac14m_0(y)\le\tfrac14m_{-10}(y).\]
Hence
\[m_{10}(y)\ge\tfrac34m_{-10}(y)\ge\tfrac34m_0(y)\ge c\,M(y)\qquad(y\in G).\tag{3.6}\]
*Claim: if \(y,y'\in G\), then \(|y-y'|\le2^{-9}\) or \(|y-y'|>100\).* Otherwise the balls \(\overline B(y,2^{-10})\), \(\overline B(y',2^{-10})\) are disjoint, and both lie in \(\overline B(y,2^{10})\) and in \(\overline B(y',2^{10})\). By symmetry let \(m_{10}(y)\le m_{10}(y')\). Then \(m_{-10}(y)\ge m_{10}(y)+m_{10}(y')\ge2m_{10}(y)\ge\frac32m_{-10}(y)\), which is impossible since \(m_{-10}(y)>0\).

So \(|y-y'|\le2^{-9}\) is an equivalence relation on \(G\) (transitive by the claim, since \(2\cdot2^{-9}<100\)). Its classes \(G_\alpha\) have diameter \(\le2^{-9}\) and mutual distances \(>100\), so there are at most countably many. Fix \(z_\alpha\in G_\alpha\) and \(B_\alpha=\overline B(z_\alpha,2^{-9})\). The \(B_\alpha\) are pairwise disjoint and \(G\cap B_\alpha=G_\alpha\).

**Step 4 (choice of centres).** *There is \(y_\alpha\in G_\alpha\) with*
\[\Delta(y_\alpha)M(y_\alpha)^{r-1}\le C\int_{B_\alpha\cap S}\Delta M^{r-2}\,d\nu .\tag{3.7}\]
Put \(M_\alpha=M(z_\alpha)\). By (3.3), \(cM_\alpha\le M\le CM_\alpha\) on \(B_\alpha\). By (3.6), \(\nu(B_\alpha)=m_9(z_\alpha)\ge m_{10}(z_\alpha)\ge cM_\alpha\).

* If \(\nu(G_\alpha)\ge\frac12\nu(B_\alpha)\), choose \(y_\alpha\in G_\alpha\) where \(\Delta\) is at most its \(\nu\)-average over \(G_\alpha\). The left side of (3.7) is at most \(CM_\alpha^{r-1}\cdot\frac C{M_\alpha}\int_{G_\alpha}\Delta\,d\nu\), which is at most the right side.
* Otherwise \(\nu(B_\alpha\setminus G)\ge\frac12\nu(B_\alpha)\ge cM_\alpha\), and \(\Delta>\epsilon M\) on \((B_\alpha\cap S)\setminus G\), so the integral in (3.7) is at least \(c\,\epsilon M_\alpha^{r}\). Take \(y_\alpha=z_\alpha\): the left side is at most \(\epsilon M_\alpha^r\).

**Step 5 (far from the centres).** The balls \(\overline B(y_\alpha,10)\) are pairwise disjoint; let \(U\) be their union. If \(x\notin U\) and \(z\in S\cap\overline B(x,2)\), then \(z\notin G\), because \(z\in G_\alpha\) would give \(|x-y_\alpha|\le2+2^{-9}\). By (3.5), Fubini, (3.3) and the definition of \(G\),
\[\int_{\mathbb R^n\setminus U}|D|\,dx\le C\int_{S\setminus G}\int_{|x-z|\le2}M(x)^{r-1}dx\,d\nu(z)\le C\int_{S\setminus G}M^{r-1}d\nu\le\frac C\epsilon\int_{S\setminus G}\Delta M^{r-2}d\nu .\]

**Step 6 (near a centre).** Let \(|x-y_\alpha|\le10\), \(a=\mu(\overline B(y_\alpha,1))\in V\), and \(h=k\) or \(h=k'\). Then
\[h*\mu(x)-h(x-y_\alpha)a=\int_{|z-y_\alpha|\le1}\big[h(x-z)-h(x-y_\alpha)\big]d\mu(z)+\int_{|z-y_\alpha|>1}h(x-z)\,d\mu(z).\]
By (b) the first integral is at most \(A\int_{|z-y_\alpha|\le1}|z-y_\alpha|d\nu(z)\). Since \(|z-y_\alpha|\le10+|x-z|\le10(1+|x-z|)\), by (a) the second is at most \(10^nA\int_{|z-y_\alpha|>1}|z-y_\alpha|^{-(n-s)}d\nu(z)\). By (3.1), \(|h*\mu(x)-h(x-y_\alpha)a|\le C\Delta(y_\alpha)\). Both \(|h*\mu(x)|\) and \(|h(x-y_\alpha)a|\) are at most \(CM(y_\alpha)\), by Step 2, (3.3) and \(|a|\le m_0(y_\alpha)\). So (Φ2) gives
\[\big|\Phi(h*\mu(x))-\Phi(h(x-y_\alpha)a)\big|\le C\,\Delta(y_\alpha)M(y_\alpha)^{r-1}\qquad(|x-y_\alpha|\le10).\]
Integrate over the ball, for \(h=k\) and \(h=k'\):
\[\int_{\overline B(y_\alpha,10)}D\,dx\le C\Delta(y_\alpha)M(y_\alpha)^{r-1}+\int_{\overline B(y_\alpha,10)}\big[\Phi(k(x-y_\alpha)a)-\Phi(k'(x-y_\alpha)a)\big]dx .\]
By (c) the last integrand vanishes for \(|x-y_\alpha|\ge2\). So the last integral is the one in (d), and it is \(\le0\).

**Step 7.** Add Step 5 and, over all \(\alpha\), Step 6, and use (3.7) with the disjointness of the \(B_\alpha\). ∎

### 3.5 Proof of Proposition 1

Let \(j\ge1\), let \(\mu^{(j)}\) be the image of \(\mu\) under \(x\mapsto2^jx\), and let (using the homogeneity of \(K\))
\[k(x)=2^{-j(n-s)}K_j(2^{-j}x)=\big(\chi(2^{-j}x)-\chi(2x)\big)K(x),\qquad k'(x)=2^{-j(n-s)}K_{j-1}(2^{-j}x)=\big(\chi(2^{-j}x)-\chi(x)\big)K(x).\]

*The hypotheses of Lemma 2 hold with \(A\) independent of \(j\).* Both functions vanish for \(|x|\le\frac12\), and \(1+|x|\le3|x|\) for \(|x|\ge\frac12\), so (a) follows from \(|K(x)|\le C|x|^{-(n-s)}\). (b) holds because \(K\), \(\nabla K\) are bounded on \(|x|\ge\frac12\) and the gradients of the cut-offs are at most \(3\|\nabla\chi\|_\infty\). (c) is clear. For (d), \(\chi(2^{-j}x)\ge\chi(x)\ge\chi(2x)\), so (Φ1), \(r(n-s)=n\) and polar coordinates give
\[\int\big[\Phi(ka)-\Phi(k'a)\big]dx=\int_0^\infty\Big\{\big(\chi(2^{-j}\rho)-\chi(2\rho)\big)^r-\big(\chi(2^{-j}\rho)-\chi(\rho)\big)^r\Big\}\frac{d\rho}\rho\;\int_{S^{n-1}}\Phi(K(\theta)a)\,d\sigma(\theta).\]
The braces are \(\ge0\) and vanish outside \([\frac12,2]\); the last factor is \(\le0\) by (H).

*Scaling.* \(k*\mu^{(j)}(x)=2^{-j(n-s)}(K_j*\mu)(2^{-j}x)\), so \(\int\Phi(k*\mu^{(j)})dx=2^{-jn}2^{jn}\int\Phi(K_j*\mu)dx\), and likewise for \(k'\) and \(K_{j-1}\). The function \(m_i\) of \(\mu^{(j)}\) at \(2^jy\) is \(m_{i+j}(y)\), so \(\Delta_0,M_0\) of \(\mu^{(j)}\) at \(2^jy\) are \(\Delta_j(y),M_j(y)\). Lemma 2 becomes
\[\int\Phi(K_j*\mu)\,dx-\int\Phi(K_{j-1}*\mu)\,dx\le C\int_S\Delta_jM_j^{r-2}\,d\nu\qquad(j\ge1).\]
All integrals are finite, since \(K_j*\mu\in L^r\) and \(|\Phi(w)|\le L|w|^r\). Sum over \(1\le j\le J\) and use Lemma 1. For \(j=0\), \(\int\Phi(K_0*\mu)\le L\|K_0\|_{L^r}^r\|\mu\|^r\) by Young's inequality. ∎

## 4. The estimate for measures

**Theorem 2.** Let \(0<s<n\), \(r=n/(n-s)\), \(1\le l\le n\). There is \(C\) such that every finite \(\Lambda^l\)-valued Borel measure \(\mu\) on \(\mathbb R^n\) with \(d^*\mu\in H^{-s-1,r}\) lies in \(H^{-s,r}\), and
\[\|\mu\|_{H^{-s,r}}\le C\big(\|\mu\|+\|d^*\mu\|_{H^{-s-1,r}}\big).\]

*Proof.* **Step A (choice of \(K\) and \(\Phi\)).** For \(a\in\Lambda^l\) let \(K^0(x)a=|x|^{s-n}a\) and \(K^1(x)a=|x|^{s-n}\frac x{|x|}\lrcorner a\). Let \(K=(K^0,K^1)\), with values in \(W=\Lambda^l\oplus\Lambda^{l-1}\), and
\[\Phi(w_0,w_1)=|w_0|^r-C_0|w_1|^r,\qquad C_0=(n/l)^{\max\{1,r/2\}} .\]
(Φ1) is clear. (Φ2) follows from \(\big||w|^r-|w'|^r\big|\le r|w-w'|\max(|w|,|w'|)^{r-1}\), which holds for every \(r\ge1\). For (H), let \(|a|=1\) and take means over \(S^{n-1}\). If \(r\ge2\), Jensen and (2.1) give a mean of \(|\theta\lrcorner a|^r\) of at least \((l/n)^{r/2}\). If \(r<2\), then \(|\theta\lrcorner a|\le1\) gives \(|\theta\lrcorner a|^r\ge|\theta\lrcorner a|^2\), with mean \(l/n\). In both cases the mean of \(\Phi(K(\theta)a)=1-C_0|\theta\lrcorner a|^r\) is \(\le0\).

**Step B (removing the truncation).** Let \(f\in L^1\cap L^r(\mathbb R^n;\Lambda^l)\). Proposition 1 with \(\mu=f\,dx\) says
\[\|K^0_J*f\|_{L^r}^r\le C_0\|K^1_J*f\|_{L^r}^r+C\|f\|_{L^1}^r,\qquad K^i_J=(\chi-\chi(2^{J+1}\cdot))K^i .\]
Since \(\|K_J^i-\chi K^i\|_{L^1}\le\int_{|x|\le2^{-J}}|x|^{s-n}dx\to0\) and \(f\in L^r\), we may let \(J\to\infty\):
\[\|(\chi K^0)*f\|_{L^r}\le C\big(\|(\chi K^1)*f\|_{L^r}+\|f\|_{L^1}\big).\tag{4.1}\]

**Step C (Bessel kernels).** *There are \(\gamma,\gamma'>0\) and \(E_0,E_1\in L^r(\mathbb R^n)\) (\(E_1\) vector valued) with*
\[G_s(x)=\gamma\chi(x)|x|^{s-n}+E_0(x),\qquad-\nabla G_{s+1}(x)=\gamma'\chi(x)|x|^{s-n}\tfrac x{|x|}+E_1(x).\]
For \(b>0\), \(x\ne0\) let \(I_b(x)=\int_0^\infty e^{-t-|x|^2/4t}t^{-b}\frac{dt}t\). Without the factor \(e^{-t}\) this integral equals \(4^b\Gamma(b)|x|^{-2b}\). If \(0<\lambda\le1\) and \(\lambda<b\), then \(0\le1-e^{-t}\le t^\lambda\) gives \(|I_b(x)-4^b\Gamma(b)|x|^{-2b}|\le C|x|^{-2b+2\lambda}\). If \(|x|\ge1\), then \(t+|x|^2/4t\ge|x|\) gives \(I_b(x)\le e^{-|x|/2}\int_0^\infty e^{-t/2-1/8t}t^{-b}\frac{dt}t=C_be^{-|x|/2}\). By (F4), with positive constants \(c,c'\),
\[G_s=c\,I_{(n-s)/2},\qquad\nabla G_{s+1}(x)=-c'x\,I_{(n+1-s)/2}(x)\quad(x\ne0).\]
Near \(0\), \(G_{s+1}=O(|x|^{s+1-n}+\log\frac1{|x|}+1)\) and \(\nabla G_{s+1}=O(|x|^{s-n})\) are integrable, and \(\rho^{n-1}\max_{|x|=\rho}G_{s+1}\to0\) as \(\rho\to0\). So the pointwise gradient is the distributional one. Take \(\lambda=\min\{1,\frac{n-s}4\}\). Near \(0\) both remainders are \(O(|x|^{s-n+2\lambda})\), and \(r(s-n+2\lambda)=-n+2\lambda r>-n\), so they are in \(L^r\) near \(0\). For \(|x|\ge1\) everything is \(O((1+|x|)e^{-|x|/2})\).

**Step D (conclusion).** For \(f\in L^1\cap L^r\), \((1-\Delta)^{-s/2}f=G_s*f\) and \((1-\Delta)^{-(s+1)/2}d^*f=-\sum_j\partial_jG_{s+1}*(e_j\lrcorner f)=\gamma'(\chi K^1)*f+E_1\lrcorner*f\). By Young's inequality and (4.1),
\[\|f\|_{H^{-s,r}}\le\gamma\|(\chi K^0)*f\|_{L^r}+C\|f\|_{L^1}\le C\big(\|(\chi K^1)*f\|_{L^r}+\|f\|_{L^1}\big)\le C\big(\|d^*f\|_{H^{-s-1,r}}+\|f\|_{L^1}\big).\]
For a measure \(\mu\) let \(\rho_\eta\) be a standard mollifier and \(f_\eta=\rho_\eta*\mu\in L^1\cap L^\infty\). Then \(\|f_\eta\|_{L^1}\le\|\mu\|\), \(\|d^*f_\eta\|_{H^{-s-1,r}}\le\|d^*\mu\|_{H^{-s-1,r}}\), and \(G_s*f_\eta=\rho_\eta*(G_s*\mu)\to G_s*\mu\) in \(L^1\), so a.e. along a sequence. Fatou's lemma gives the estimate for \(\mu\). ∎

## 5. Duality: proof of the Theorem

Let \(E=H^{s,p}(\mathbb R^n;\Lambda^l)\). Let \(F=E\cap C_0(\mathbb R^n;\Lambda^l)\) with \(\|Y\|_F=\|Y\|_E+\|Y\|_\infty\), and \(N=\{Z\in E:dZ=0\}\). \(F\) is a Banach space, and \(N\) is closed in \(E\) because \(d:E\to\mathcal D'\) is continuous. Let \(T:F\oplus N\to E\), \(T(Y,Z)=Y+Z\). Then \(T^*\phi=(\phi|_F,\phi|_N)\). By (F6) the Theorem follows from
\[\|\phi\|_{E^*}\le C\big(\|\phi|_F\|_{F^*}+\|\phi|_N\|_{N^*}\big)\qquad(\phi\in E^*).\tag{5.1}\]
Let \(\phi\in E^*=H^{-s,r}(\mathbb R^n;\Lambda^l)\) (F2), \(A_1=\|\phi|_F\|_{F^*}\), \(A_2=\|\phi|_N\|_{N^*}\).

1. \(Y\mapsto(Y,Y)\) is an isometry of \(F\) onto a subspace of \(E\oplus C_0\) (sum norm). By Hahn-Banach and (F5) there are \(\phi_1\in E^*\) and a finite measure \(\mu\) with \(\|\phi_1\|_{E^*}\le A_1\), \(\|\mu\|\le A_1\) and \(\phi(Y)=\phi_1(Y)+\int\langle Y,d\mu\rangle\) for \(Y\in F\). Taking \(Y\in C_c^\infty\) we get \(\phi=\phi_1+\mu\) as distributions.
2. By Hahn-Banach there is \(\phi_2\in E^*\) with \(\phi_2=\phi\) on \(N\) and \(\|\phi_2\|_{E^*}=A_2\). For \(\zeta\in C_c^\infty(\mathbb R^n;\Lambda^{l-1})\) we have \(d\zeta\in N\), so \(\langle\phi-\phi_2,d\zeta\rangle=0\). That is, \(d^*\phi=d^*\phi_2\).
3. Hence \(d^*\mu=d^*\phi-d^*\phi_1=d^*(\phi_2-\phi_1)\), and (F3) gives \(\|d^*\mu\|_{H^{-s-1,r}}\le C(A_1+A_2)\). By Theorem 2, \(\|\mu\|_{H^{-s,r}}\le C(A_1+A_2)\). So \(\|\phi\|_{E^*}\le\|\phi_1\|_{H^{-s,r}}+\|\mu\|_{H^{-s,r}}\le C(A_1+A_2)\), which is (5.1). ∎

## 6. Comments

**\(p<2\), \(p=2\), \(p>2\).** One argument covers all cases. The only places where they differ are Lemma 1, where the weight \(M^{r-2}\) is a negative power when \(p>2\), and the value of \(C_0\). The gradient of \(\Phi\), which is only Hölder continuous when \(p>2\), is never used; only (Φ2) is.

**The role of \(l\).** \(l\ge1\) is used in (H): \(\theta\lrcorner a=0\) for all \(\theta\) forces \(a=0\). It is also used for \(d\zeta\in N\). For \(l=0\) the statement is false: \(dY=dX\) and \(X-Y\in L^p\) force \(Y=X\).

**Independent cross-check, including cases with \(p<2\).** Let \(r=2m\) be an even integer, i.e. \(p=\frac{2m}{2m-1}=2,\frac43,\frac65,\dots\), and let \(l\in\{1,n-1\}\) (any \(l\) if \(r=2\)). Then the mean of \(|\theta\lrcorner a|^r\) is a constant times \(|a|^r\) (rotation invariance, or (2.1)). So with a suitable \(C_0\) the function \(\Phi\) is a homogeneous polynomial and (H) is an equality for all \(a\). Let \(\tilde\Phi\) be its symmetric \(r\)-linear form. By polarization \(\int_{S^{n-1}}\tilde\Phi(K(\theta)a_1,\dots,K(\theta)a_r)d\sigma=0\) for all \(a_i\). Now \(\int\Phi(K_J*\mu)dx\) is an \(r\)-fold integral against \(\mu\) of
\[Q_J(z_1,\dots,z_r)=\int_{\mathbb R^n}\tilde\Phi(K_J(x-z_1)\cdot,\dots,K_J(x-z_r)\cdot)\,dx ,\]
and \(|Q_J|\le C\) uniformly in \(J\). To see this let \(R=\max_i|z_i-z_1|\). On \(|x-z_1|>2R\), replacing every \(z_i\) by \(z_1\) costs \(O(R|x-z_1|^{-n-1})\), which is integrable with a bound independent of \(R\), and the main term integrates to \(0\) over every sphere. On \(|x-z_1|\le2R\) the integrand is at most \(C\prod_i|x-z_i|^{-n/r}\). Two of the \(z_i\) are at distance \(R\), so one factor is \(\le CR^{-n/r}\), and Hölder's inequality for the other \(r-1\) factors gives \(CR^{n/r}\). This proves Proposition 1, hence the Theorem, in these cases without Lemmas 1 and 2.

## 7. Numerical check (n = 2, l = 1)

Here all directions \(a\) are equivalent. The smallest constant allowed in (H) is \(C_*=2\pi/\int_0^{2\pi}|\cos\theta|^rd\theta\), with \(C_*(\frac43)=1.7247\), \(C_*(2)=2\), \(C_*(4)=\frac83\). I tested \(s=\frac12,1,\frac32\), i.e. \(p=4,2,\frac43\). One dyadic scale of a unit point mass contributes exactly \(2\pi\log2=4.3552\) to \(\int|K^0*\mu|^r\) (the quadrature reproduces this to 6 digits).

**(a) Many dyadic scales (main test).** Write \(x=e^{-t+i\theta}\), \(\mu(x)dx=m(t,\theta)\,dt\,d\theta\), \(U^i=|x|^{2-s}(K^i*\mu)\). Then \(\int|K^i*\mu|^rdx=\iint|U^i|^rdt\,d\theta\), \(\|\mu\|=\iint|m|\), and \(m\mapsto U^i\) is a convolution on a cylinder, so \(N\) dyadic scales cost only \(O(N\log N)\). I maximised
\[P_\kappa(\mu)=\frac1{2\pi\log2\;\|\mu\|^r}\int_{2^{-N-4}<|x|<2^4}\big(|K^0*\mu|^r-\kappa|K^1*\mu|^r\big)dx\]
over all vector fields \(\mu\) on \(2^{-N}<|x|<1\) (64 angular cells, \(C_*\) computed on that angular grid, square cells in \((t,\theta)\), L-BFGS with exact gradients, 5 different starts each). Largest values found:

| s (p) | κ | N=5 | N=10 | N=20 | N=40 | N=80 | N=160 |
|---|---|---|---|---|---|---|---|
| 1/2 (4) | \(C_*\) | 4.47 | 4.49 | 4.47 | 4.45 | 4.45 | 4.45 |
| 1/2 (4) | 0.7 \(C_*\) | 7.08 | 8.56 | 11.57 | 17.54 | 29.56 | 53.55 |
| 1 (2) | \(C_*\) | 2.708 | 2.710 | 2.713 | 2.714 | 2.714 | 2.714 |
| 1 (2) | 0.7 \(C_*\) | 6.51 | 8.04 | 11.01 | 17.00 | 29.01 | 53.00 |
| 3/2 (4/3) | \(C_*\) | 2.91 | 3.03 | 3.17 | 3.30 | 3.40 | 3.45 |
| 3/2 (4/3) | 0.7 \(C_*\) | 6.30 | 7.82 | 10.79 | 16.77 | 28.78 | 52.75 |

At \(\kappa=C_*\), the smallest constant allowed by (H), the supremum stays bounded as the number of scales grows. For \(s=\frac32\) it still creeps up, by 0.13, 0.14, 0.13, 0.09, 0.06 per doubling of \(N\); there \(r=4\) and \(l=1\), so the cross-check in Section 6 proves boundedness independently. At \(0.7\,C_*\) it grows by 0.30 per scale, exactly the deficit of one point mass. Without the \(d^*\) term one point mass already gives about \(N+6\) (165.8 at \(N=160\), \(s=1\)).

**(b) Lemma 2.** For sums of point masses, with \(C_0=C_*\) and kernels reaching 20 dyadic scales up, hill climbing on the ratio (left side)/(\(\int\Delta M^{r-2}d\nu\)) gave suprema 27.1 (\(s=\frac12\)) and 23.2 (\(s=1\)), the same for 2, 3, 4 and 6 masses, and between 1.15 and 1.28 for \(s=\frac32\), slightly increasing with the number of masses. On 400 random multi-scale configurations of 2 to 15 masses for each \(s\) and each \(J\in\{5,10,20,30,40\}\), \(\int\Phi(K_J*\mu)dx/\|\mu\|^r\) stayed in \([-8,8]\), while \(\int|K^0_J*\mu|^rdx/\|\mu\|^r\) reached 24 at \(J=5\) and more than 170 at \(J=40\).

**(c) Theorem 2 with the true Bessel potentials**, periodic \(2^m\times2^m\) grids, same functional as in (a), unit again one scale of a unit point mass. Largest values for \(m=5,6,7,8\):

| s (p) | 1.5 × critical constant | critical constant |
|---|---|---|
| 1/2 (4) | 3.67, 3.75, 3.82, 3.87 | 3.62, 3.75, 3.94, 4.17 |
| 1 (2) | 0.802, 0.833, 0.851, 0.861 | 1.178, 1.276, 1.342, 1.384 |
| 3/2 (4/3) | 0.022, 0.025, 0.026, 0.027 | 0.042, 0.050, 0.057, 0.063 |

The increments decrease, except in one case: at the critical constant and \(s=\frac12\) they grow. There the sharp spectral cut-off plays a role; with mollified kernels I found 2.96, 3.22, 3.45, 3.69, 3.88 for \(m=5,\dots,9\), which is still not saturated. So for \(s=\frac12\) at the critical constant this grid test is inconclusive. Slow convergence is expected there (fields carried by curves converge like \(2^{-(r-1)m}=2^{-m/3}\)), and test (a), which reaches 160 scales, settles this case.

**(d) The classical example.** Let \(X=\sum_if_i\,dx_i\), where the \(f_i\) are weighted sums of \(N\) Gaussian bumps of sizes \(2^{-1},\dots,2^{-N}\) at the origin. This is the usual reason why \(Y=X\) fails, and here the explicit choice \(Y=X-d(\sum_ix_if_i)=-\sum_ix_i\,df_i\) works. On a \(4096^2\) grid, normalised to \(\|X\|_{H^{s,p}}=1\), from \(N=1\) to \(N=9\):

| s (p) | sup norm of X | sup norm of Y | H-norm of Y |
|---|---|---|---|
| 1/2 (4) | 0.82 → 1.44 | 0.60 → 0.24 | 0.95 → 0.43 |
| 1 (2) | 0.50 → 1.03 | 0.37 → 0.17 | 1.34 → 1.05 |
| 3/2 (4/3) | 0.26 → 0.67 | 0.19 → 0.11 | 1.88 → 2.54 (last increments 0.07, 0.05, 0.04) |

So one tower of scales is easy. The difficulty is many towers at once, which tests (b) and (c) probe on the dual side.

These computations support the proof; the proof does not depend on them.

## 8. Referee pass

Points attacked, and what came out:

1. **First version failed for \(p>2\).** I first compared \(\nabla\Phi(K_j*\mu)\) with its value for a point mass, for each source point \(y\), and integrated over \(d\nu(y)\). For \(r<2\), \(\nabla\Phi\) is only Hölder continuous. When \(\mu\) has strong cancellation (\(|\mu(B)|\ll|\mu|(B)\)) this leaves an error \(\int\Delta_j^{r-1}d\nu\), whose sum over \(j\) is not controlled by \(\|\mu\|^r\). Steps 3 to 6 of Lemma 2 replace this. They use only (Φ2), and \(|a|\) may be much smaller than \(M(y_\alpha)\).
2. **Negative power \(M^{r-2}\) for \(p>2\).** Handled in the second case of Lemma 1. A heavy mass far away makes \(M\) large but then makes \(\Delta\) large too, which is what (3.4) says.
3. **Edges between clusters.** No partition of unity is used. Points \(x\) outside all balls \(\overline B(y_\alpha,10)\) see only masses outside \(G\), and these are paid for by \(\Delta>\epsilon M\).
4. **Long range of the kernels.** \(k,k'\) are not in \(L^r\) uniformly in \(j\), but only the difference \(D\) is integrated, and (3.5) makes it integrable.
5. **Hidden a priori finiteness.** None: \(K_J\) is bounded with compact support, \(J\to\infty\) is taken only for \(f\in L^1\cap L^r\), and measures are reached by mollification and Fatou.
6. **Dual of \(L^\infty\).** Avoided by working with \(C_0\), which gives a slightly stronger result.
7. **Dependence of constants.** \(\epsilon\) depends only on \(\delta\). The constant of Lemma 2 depends only on \(n,s,A,L\), and \(A\) is independent of \(j\).
8. **Two alarms in the numerics.** Some ratios in test (b) were first in the thousands. They came from quadrature error where the denominator was about \(10^{-7}\) and disappeared under refinement. The non-saturating grid values in (c) led to test (a), where the supremum at \(s=\frac12\) is flat up to 160 scales.

I found no remaining gap.

## 9. Verdict

The statement is **true**: for all integers \(1\le s\le n-1\) and all real \(s\in(0,n)\), with \(p=n/s\), and all \(1\le l\le n-1\). The cases \(p<2\), \(p=2\) and \(p>2\) are all covered, and the proof above is complete.

**VERDICT: RECONSTRUCTED**