# BLIND.md

Statement copied on 2026-12-22, 06:45 UTC (task received 06:14 UTC, write-up finished 07:34 UTC). No repository, git, web search or paper was consulted; everything below is derived from scratch from standard facts.

## 0. The statement (word for word)

```text
Notation. Let n >= 2 and 1 <= l <= n-1. Forms on R^n with coefficients in a space Z are written Z(Lambda^l); d is the exterior derivative (in the sense of distributions). For 1 < p < infinity and 1 <= q < infinity let B^{n/p}_{p,q} be the homogeneous Besov space on R^n with smoothness n/p (the critical space, defined modulo constants), with norm ( sum_{j in Z} ( 2^{jn/p} || Delta_j f ||_p )^q )^{1/q}, Delta_j the Littlewood-Paley projections. For non-integer s in (0, n) and p = n/s let W^{s,p}(R^n) be the inhomogeneous Gagliardo space, W^{s,p} = B^s_{p,p} (inhomogeneous).

STATEMENT TO DECIDE (it may be true or false; find out which):
(1) "Let 1 < p < infinity and 1 < q <= p. There is a constant C such that for every X in B^{n/p}_{p,q}(Lambda^l) there is Y in (B^{n/p}_{p,q} cap L^infinity)(Lambda^l) with dY = dX and ||Y||_infinity + ||Y||_{B^{n/p}_{p,q}} <= C ||X||_{B^{n/p}_{p,q}}."
(2) "Consequently, for every non-integer s in (0, n), p = n/s, and every 1 <= l <= n-1: given X in W^{s,p}(R^n; Lambda^l) there is Y in (W^{s,p} cap L^infinity)(R^n; Lambda^l) with dX = dY."

(Background: this is Open Problem 2 of Bourgain and Brezis, p. 291, for non-integer s. For X itself one cannot take Y = X, since W^{s,p} with sp = n does not embed in L^infinity.)
```

## 1. Answer and plan

**Both (1) and (2) are true, in the full stated range of p, q, l, s.**

Plan. By Hahn–Banach, (1) follows from an a priori estimate (Theorem 2): if \(f\in L^1(\Lambda^l)\) and \(d^*f=-d^*h\), then the critical norm \(\dot B^{-n/p}_{p',q'}\) of \(f\) is at most \(C(\|f\|_{L^1}+\|h\|_{\dot B^{-n/p}_{p',q'}})\). This is proved with the heat flow. Put \(\mu_t=e^{t\Delta}|f|\) and \(u=e^{t\Delta}f/\mu_t\), so \(|u|\le1\). The scale-invariant quantity \(t^{n(r-1)/2}\int\mu_t^r\) (\(r=p'\)) is bounded and nondecreasing, and its derivative controls the local variance \(W\) of \(|f|\) at scale \(\sqrt t\); a second functional controls \(\nabla u\). If \(W\) and \(\nabla u\) are small near a point, then \(f\) looks there like one point mass at scale \(\sqrt t\); a point mass is never co-closed when \(l\ge1\), so \(h\) must pay for it.

## 2. Conventions and standard facts

**2.1 Forms.** Forms are real valued (for complex \(X\) treat real and imaginary parts separately). \(\Lambda^l\) carries the Euclidean structure in which the \(e_I\) are orthonormal; \(\iota_e\) is the adjoint of \(e\wedge\cdot\). So \(|e\wedge\omega|\le|e||\omega|\), \(|\iota_e\omega|\le|e||\omega|\). Put
\[ d=\sum_i e_i\wedge\partial_i,\qquad \delta=\sum_i\iota_{e_i}\partial_i=-d^*,\qquad \int\langle dY,\eta\rangle=-\int\langle Y,\delta\eta\rangle,\qquad \delta\delta=0. \]
Two algebraic facts, for \(\omega\in\Lambda^l\) and a symmetric matrix \(S\ge0\):

(2.1) \(\sum_j e_j\wedge\iota_{e_j}\omega=l\,\omega\) (on \(e_I\) the j-th term is \(e_I\) if \(j\in I\) and 0 otherwise);

(2.2) \(|\sum_j e_j\wedge\iota_{Se_j}\omega|\le \mathrm{tr}(S)\,|\omega|\) (if \(S=\sum_k s_k a_k\otimes a_k\) with \((a_k)\) orthonormal, the sum equals \(\sum_k s_k\,a_k\wedge\iota_{a_k}\omega\)).

**2.2 Littlewood–Paley and the space modulo constants.** Fix a real radial \(\varphi\in C_c^\infty(\{1/2<|\xi|<2\})\) with \(\sum_{j\in\mathbb Z}\varphi(2^{-j}\xi)=1\) for \(\xi\ne0\); \(\Delta_j=\varphi(2^{-j}D)\), \(\tilde\Delta_j=\Delta_{j-1}+\Delta_j+\Delta_{j+1}\). Let \(\chi(\xi)=\sum_{j\le0}\varphi(2^{-j}\xi)\), \(\chi(0)=1\); then \(\chi\in C_c^\infty\), \(\chi=1\) on \(|\xi|\le1\), \(\chi=0\) on \(|\xi|\ge2\). Put \(S_m=\chi(2^{-m}D)\), so \(S_M-S_m=\sum_{m<j\le M}\Delta_j\). The kernels are real and even with \(L^1\) norms independent of \(j,m\), so these operators are uniformly bounded on every \(L^a\) and symmetric for \(\langle\cdot,\cdot\rangle\). Also \(\Delta_j\Delta_k=0\) for \(|j-k|\ge2\), \(\tilde\Delta_j\Delta_j=\Delta_j\), and we use Bernstein's inequalities. Write \(\|g\|_{\dot B^s_{a,b}}=(\sum_j(2^{js}\|\Delta_jg\|_a)^b)^{1/b}\).

\(\mathcal S_0\) is the set of real Schwartz functions whose Fourier transform has compact support in \(\mathbb R^n\setminus\{0\}\). For \(\phi\in\mathcal S_0\) only finitely many \(\Delta_j\phi\) are nonzero, \(\phi=\sum_j\Delta_j\phi\), and \(\int\phi=0\). If \(\phi\in\mathcal S\), then \(\Delta_k\phi\in\mathcal S_0\).

\(\dot B:=\dot B^{n/p}_{p,q}\) is the space of tempered distributions \(X\) modulo constants with \(\|X\|_{\dot B}<\infty\) and

(2.3) \(\partial_iX=\sum_{j\in\mathbb Z}\partial_i\Delta_jX\) in \(\mathcal S'\), \(1\le i\le n\).

The series converges as soon as \(\|X\|_{\dot B}<\infty\), because \(\|\partial_i\Delta_jX\|_\infty\le C2^{j}2^{jn/p}\|\Delta_jX\|_p\le C2^j\|X\|_{\dot B}\) (used for \(j\le0\)) and \(\|\Delta_jX\|_p\le2^{-jn/p}\|X\|_{\dot B}\) (used for \(j>0\)). The two sides of (2.3) differ by a polynomial. So (2.3) only removes the nonconstant polynomials, on which the norm vanishes; this is what "modulo constants" means. (Every \(X\) with finite norm satisfies (2.3) after subtracting a polynomial \(P\) unique up to constants: the differences \(P_i\) satisfy \(\partial_kP_i=\partial_iP_k\), so \(P_i=\partial_iP\).)

(2.4) *If \(Z\in L^\infty\) or \(Z\in\dot B\), then \(\|\partial_iS_mZ\|_\infty\le C2^m\|Z\|\) for all \(m\in\mathbb Z\)*, with the respective norm. For \(L^\infty\) this is Bernstein. For \(\dot B\), apply \(S_m\) to (2.3): the terms with \(j\ge m+2\) vanish and the others are at most \(C2^j\|Z\|_{\dot B}\).

Two consequences.

(2.5) *If \(Y\in L^\infty\) and \(\|Y\|_{\dot B}<\infty\), then \(Y\) satisfies (2.3), so \(Y\in\dot B\cap L^\infty\)*: \(\sum_{m<j\le M}\partial_i\Delta_jY=\partial_iS_MY-\partial_iS_mY\to\partial_iY\) as \(M\to\infty\), \(m\to-\infty\), by (2.4).

(2.6) *If \(Z=Z_1-Z_2\) with \(Z_1\in\dot B(\Lambda^l)\), \(Z_2\in L^\infty(\Lambda^l)\) and \(\langle dZ,\eta\rangle=0\) for all \(\eta\in\mathcal S_0(\Lambda^{l+1})\), then \(dZ=0\)*: the Fourier transform of \(dZ\) is supported in \(\{0\}\), so \(dZ\) has polynomial coefficients and \(S_mdZ=dZ\) for every \(m\); by (2.4) \(\|dZ\|_\infty=\|S_mdZ\|_\infty\le C2^m(\|Z_1\|_{\dot B}+\|Z_2\|_\infty)\to0\) as \(m\to-\infty\).

**2.3 Heat kernel.** \(G_t(x)=(4\pi t)^{-n/2}e^{-|x|^2/4t}\), \(g_t:=G_t*g\).

**Lemma 1.** Let \(\sigma>0\), \(1\le r\le\infty\), \(1\le\rho<\infty\). For \(g\in\mathcal S_0\), \(\|g\|_{\dot B^{-\sigma}_{r,\rho}}\) is equivalent to \(\big(\int_0^\infty(t^{\sigma/2}\|g_t\|_r)^\rho\frac{dt}t\big)^{1/\rho}\), with constants depending on \(n,\sigma,\rho\) only.

*Proof.* If \(4^{-j}\le t\le4^{1-j}\), then \(\Delta_jg=m(2^{-j}D)g_t\) with \(m(\xi)=\varphi(\xi)e^{4^jt|\xi|^2}\), and these \(m\) form a bounded set in \(C_c^\infty(\{1/2<|\xi|<2\})\); so \(2^{-j\sigma}\|\Delta_jg\|_r\le Ct^{\sigma/2}\|g_t\|_r\). Take \(\rho\)-th powers, average over \(t\) in this range for \(dt/t\), and sum over \(j\). Conversely \(G_t*\Delta_jg=G_t*\tilde\Delta_j\Delta_jg\), and \(e^{-\tau|\xi|^2}\sum_{|i|\le1}\varphi(2^{-i}\xi)\) has \(C^{n+1}\) norm \(\le C_K(1+\tau)^{-K}\) for every \(K\), so \(\|G_t*\Delta_jg\|_r\le C_K(1+4^jt)^{-K}\|\Delta_jg\|_r\). For \(4^{-k}\le t\le4^{1-k}\) this gives \(t^{\sigma/2}\|g_t\|_r\le C\sum_ja_{j-k}2^{-j\sigma}\|\Delta_jg\|_r\) with \(a_i=2^{i\sigma}(1+4^i)^{-K}\). Since \(\sigma>0\), \((a_i)\in\ell^1(\mathbb Z)\) for \(2K>\sigma\), and Young's inequality for sequences finishes the proof. ∎

## 3. The key estimate

**Theorem 2.** Let \(1\le l\le n\), \(1<r<\infty\), \(r\le\rho<\infty\), \(r'=r/(r-1)\). There is \(C=C(n,r,\rho)\) such that for all \(f,h\in\mathcal S_0(\Lambda^l)\) with \(\delta(f+h)=0\)
\[ \|f\|_{\dot B^{-n/r'}_{r,\rho}}\le C\big(\|f\|_{L^1}+\|h\|_{\dot B^{-n/r'}_{r,\rho}}\big). \]

*Proof.* Let \(f\not\equiv0\). About \(f\) we use only \(f\in L^1\). \(C\) denotes constants depending on \(n,r,\rho\) only.

**Step 0 (set-up).** Let \(\mu=\mu_t(x)=(G_t*|f|)(x)\); it is positive and smooth on \((0,\infty)\times\mathbb R^n\), and so is \(u:=f_t/\mu_t\in\Lambda^l\), with \(|u|\le1\). For fixed \((x,t)\) let \(\mathbb E\) be the expectation for the probability measure \(\mu_t(x)^{-1}G_t(x-y)|f(y)|dy\), let \(\sigma(y)=f(y)/|f(y)|\) (0 where \(f=0\)), and
\[ z=\mathbb E[y],\quad \Sigma=\mathbb E[(y-z)\otimes(y-z)],\quad W=\frac{\mathrm{tr}\,\Sigma}{4t},\quad \lambda=\sqrt t\,|\nabla\log\mu|,\quad \beta=\sqrt t\,|\nabla u|=\sqrt t\Big(\sum_i|\partial_iu|^2\Big)^{1/2}. \]
Clearly \(u=\mathbb E[\sigma]\). For a function \(F(x,t)\) put \(\langle F\rangle_t:=t^{n(r-1)/2}\int_{\mathbb R^n}\mu_t^r\,F\,dx\). Then

(3.1) \(\langle|u|^r\rangle_t=\big(t^{n/(2r')}\|f_t\|_r\big)^r\), and \(\langle1\rangle_t\le t^{n(r-1)/2}\|G_t\|_r^r\|f\|_1^r=c_0\mathsf M\), where \(\mathsf M:=\|f\|_1^r\), \(c_0=(4\pi)^{-n(r-1)/2}r^{-n/2}\).

**Step 1 (formulas).** Since \(\partial_{x_j}G_t(x-y)=\frac{y_j-x_j}{2t}G_t(x-y)\), for every \(F(y)\) of polynomial growth \(\partial_{x_j}\mathbb E[F]=\frac1{2t}\mathbb E[F\,(y_j-z_j)]\). Hence

(3.2) \(\nabla\log\mu=\frac{z-x}{2t}\), \(\ \partial_i\partial_j\log\mu=-\frac{\delta_{ij}}{2t}+\frac{\Sigma_{ij}}{4t^2}\); in particular \(t\Delta\log\mu=W-\frac n2\ge-\frac n2\);

(3.3) \(\partial_iu=\frac1{2t}\mathbb E[(\sigma-u)(y_i-z_i)]\), \(\ \partial_i\partial_ju=\frac1{4t^2}\mathbb E[(\sigma-u)(y_i-z_i)(y_j-z_j)]\).

(For the last one differentiate \(\partial_iu=\frac1{2t}(\mathbb E[\sigma y_i]-uz_i)\), using \(\partial_jz_i=\Sigma_{ij}/2t\).) Since \(\mathbb E|\sigma-u|^2\le\mathbb E|\sigma|^2\le1\) and \(|\sigma-u|\le2\), Cauchy–Schwarz gives

(3.4) \(\beta^2\le W\), \(\quad t|\Delta u|\le2W\), \(\quad t\sum_{i,j}|\partial_i\partial_ju|\le2nW\).

**Step 2 (integrability).** From \(s^2e^{-s^2/4}\le Ce^{-s^2/8}\) we get \(\mu_t(x)\,\mathbb E[1+|x-y|^2/t]\le C\mu_{2t}(x)\). As \(\lambda^2\le\frac1{4t}\mathbb E|x-y|^2\) and \(W\le\frac1{4t}\mathbb E|x-y|^2\),
\[ \mu_t^r\,(1+W+\lambda^2+\beta^2)\le C\mu_t^{r-1}\mu_{2t}\le C\mu_{2t}^r\le C_{a,b}\,\mu_{2b}^r\in L^1(\mathbb R^n)\qquad(0<a\le t\le b). \]
By (3.2), (3.4), all integrands, time derivatives, vector fields and divergences below are bounded by a multiple of \(\mu_{2b}^r\) for \(t\in[a,b]\). (This multiple may depend on \(a,b,\Phi,\epsilon\); it only justifies the calculus and never enters an estimate.) So we may differentiate under the integral sign, and \(\int\mathrm{div}F\,dx=0\) for the vector fields \(F\) that occur (\(F\) and \(\mathrm{div}F\) are smooth and integrable).

**Step 3 (heat flow identity).** For every \(\Phi\in C^\infty(\Lambda^l;\mathbb R)\)
\[ (3.5)\qquad t\frac{d}{dt}\langle\Phi(u)\rangle_t=\Big\langle(r-1)W\,\Phi(u)+\frac{r-1}r\,D\Phi(u)[t\Delta u]-\frac tr\sum_iD^2\Phi(u)[\partial_iu,\partial_iu]\Big\rangle_t. \]
Indeed \(\partial_t\mu=\Delta\mu\) and \(\partial_t(\mu u)=\Delta(\mu u)\) give \(\partial_tu=\Delta u+2\sum_i\partial_i\log\mu\,\partial_iu\). With \(\Delta\mu/\mu=\Delta\log\mu+|\nabla\log\mu|^2\),
\[ \partial_t(\mu^r\Phi(u))=r\mu^r\Phi(u)\big(\Delta\log\mu+|\nabla\log\mu|^2\big)+\mu^rD\Phi(u)[\Delta u]+2\mu^r\nabla\log\mu\cdot\nabla(\Phi(u)). \]
Subtract the two divergences
\[ \mathrm{div}\big(\mu^r\Phi(u)\nabla\log\mu\big)=\mu^r\Phi(u)\big(r|\nabla\log\mu|^2+\Delta\log\mu\big)+\mu^r\nabla\log\mu\cdot\nabla(\Phi(u)), \]
\[ \tfrac1r\mathrm{div}\big(\mu^r\nabla(\Phi(u))\big)=\mu^r\nabla\log\mu\cdot\nabla(\Phi(u))+\tfrac1r\mu^r\Big(D\Phi(u)[\Delta u]+\sum_iD^2\Phi(u)[\partial_iu,\partial_iu]\Big). \]
What remains is \((r-1)\mu^r\Phi\Delta\log\mu+\frac{r-1}r\mu^rD\Phi[\Delta u]-\frac1r\mu^r\sum_iD^2\Phi[\partial_iu,\partial_iu]\). Integrate in \(x\), multiply by \(t^{1+n(r-1)/2}\), add the term \(\frac{n(r-1)}2\langle\Phi(u)\rangle_t\) coming from the prefactor, and use \(t\Delta\log\mu+\frac n2=W\). This is (3.5).

**Step 4 (two space–time bounds).** For \(0<\epsilon\le1\) let \(N:=(\epsilon^2+|u|^2)^{1/2}\le\sqrt2\). Then, with \(C\) independent of \(\epsilon\),

(3.6) \(\displaystyle\int_0^\infty\langle W\rangle_t\frac{dt}t\le\frac{c_0}{r-1}\mathsf M,\qquad\int_0^\infty\langle N^{r-2}\beta^2\rangle_t\frac{dt}t\le C\,\mathsf M.\)

First bound: (3.5) with \(\Phi=1\) reads \(t\frac d{dt}\langle1\rangle_t=(r-1)\langle W\rangle_t\), and \(0\le\langle1\rangle_t\le c_0\mathsf M\). Second bound: if \(r\ge2\), then \(N^{r-2}\beta^2\le2^{(r-2)/2}W\). If \(1<r<2\), take \(\Phi(v)=(\epsilon^2+|v|^2)^{r/2}\), which is smooth. For \(|v|\le1\) we have \(0\le\Phi\le2\), \(|D\Phi|\le C\), and, with \(N=(\epsilon^2+|v|^2)^{1/2}\),
\[ D^2\Phi(v)[a,a]=rN^{r-2}|a|^2-r(2-r)N^{r-4}\langle v,a\rangle^2\ge r(r-1)N^{r-2}|a|^2. \]
So (3.5) and (3.4) give \((r-1)\langle N^{r-2}\beta^2\rangle_t\le-t\frac d{dt}\langle\Phi(u)\rangle_t+C\langle W\rangle_t\). Integrate over \((a,b)\) with respect to \(dt/t\), use \(0\le\langle\Phi(u)\rangle_t\le2c_0\mathsf M\) and the first bound, and let \(a\to0\), \(b\to\infty\).

**Step 5 (the weight \(\lambda\)).** For every \(t>0\)

(3.7) \(\langle N^r\lambda^2\rangle_t\le\frac nr\langle N^r\rangle_t+\langle N^{r-2}\beta^2\rangle_t.\)

Integrate \(\mathrm{div}(\mu^rN^r\nabla\log\mu)\) and multiply by \(t\): \(r\int\mu^rN^r\lambda^2=-\int\mu^rN^r\,t\Delta\log\mu-t\int\mu^r\nabla(N^r)\cdot\nabla\log\mu\). By (3.2) \(-t\Delta\log\mu\le\frac n2\), and \(|\nabla(N^r)|\le rN^{r-1}|\nabla u|\) because \(|\nabla N|\le|\nabla u|\). So \(\langle N^r\lambda^2\rangle_t\le\frac n{2r}\langle N^r\rangle_t+\langle N^{r-1}\lambda\beta\rangle_t\), and \(N^{r-1}\lambda\beta\le\frac12N^r\lambda^2+\frac12N^{r-2}\beta^2\). All terms are finite by Step 2; absorb.

**Step 6 (use of the equation).** Let \(\kappa:=\sqrt t\,|\delta h_t|+t\,|\nabla\delta h_t|\). Then pointwise

(3.8) \(|u|\le(2+4n)\,W+2\sqrt n\,\lambda\beta+2\sqrt n\,(1+\lambda)\,\kappa/\mu.\)

Since \(\delta f_t=-\delta h_t\) and \(\delta(\mu u)=\mu(\iota_{\nabla\log\mu}u+\delta u)\), we have \(\iota_{\nabla\log\mu}u+\delta u=g:=-\delta h_t/\mu\). Apply \(d=\sum_je_j\wedge\partial_j\) and insert (3.2) and (2.1):
\[ -\frac l{2t}u+\frac1{4t^2}\sum_je_j\wedge\iota_{\Sigma e_j}u+\sum_je_j\wedge\iota_{\nabla\log\mu}\partial_ju+d\delta u=dg. \]
Multiply by \(2t\) and use \(l\ge1\), \(|u|\le1\). By (2.2) the \(\Sigma\)-term is at most \(\frac{\mathrm{tr}\Sigma}{2t}|u|\le2W\); the next one is at most \(2\sqrt n\lambda\beta\); by (3.4) \(2t|d\delta u|\le4nW\); and \(dg=-\mu^{-1}(d\delta h_t-\nabla\log\mu\wedge\delta h_t)\) gives \(2t|dg|\le2\mu^{-1}(\sqrt n\,t|\nabla\delta h_t|+\lambda\sqrt t|\delta h_t|)\). This proves (3.8). (For \(l=0\) the main term is absent; this is where \(l\ge1\) enters.)

**Step 7 (estimate at fixed \(t\)).** For every \(t>0\) and \(0<\epsilon\le1\)

(3.9) \(\langle|u|^r\rangle_t\le C\Big(\epsilon^r\langle1\rangle_t+\langle W\rangle_t+\langle N^{r-2}\beta^2\rangle_t+\big(t^{n/(2r')}\|h_{t/2}\|_r\big)^r\Big).\)

Let \(A=(2n/r)^{1/2}\). Where \(\lambda>A\), (3.7) gives
\[ \langle N^r1_{\{\lambda>A\}}\rangle_t\le A^{-2}\langle N^r\lambda^2\rangle_t\le\tfrac12\langle N^r\rangle_t+C\langle N^{r-2}\beta^2\rangle_t. \]
Where \(\lambda\le A\), (3.8) and \(|u|\le1\) give \(|u|\le C(\min\{1,W\}+\min\{1,\beta\}+\kappa/\mu)\), so, as \(N\le\epsilon+|u|\) and \(\min\{1,W\}^r\le W\),
\[ N^r\le C\big(\epsilon^r+W+\min\{1,\beta\}^r+\kappa^r\mu^{-r}\big). \]
If \(r\ge2\), then \(\min\{1,\beta\}^r\le\beta^2\le W\). If \(1<r<2\), Young's inequality with exponents \(\frac2r,\frac2{2-r}\) gives \(\beta^r=(N^{r-2}\beta^2)^{r/2}(N^r)^{(2-r)/2}\le\eta N^r+C_\eta N^{r-2}\beta^2\). Choosing \(\eta\) small we get in both cases, where \(\lambda\le A\), \(N^r\le\frac14N^r+C(\epsilon^r+W+N^{r-2}\beta^2+\kappa^r\mu^{-r})\). Adding the two regions,
\[ \langle N^r\rangle_t\le\tfrac34\langle N^r\rangle_t+C\Big(\epsilon^r\langle1\rangle_t+\langle W\rangle_t+\langle N^{r-2}\beta^2\rangle_t+t^{n(r-1)/2}\|\kappa\|_r^r\Big), \]
and \(\langle N^r\rangle_t<\infty\) can be absorbed. Finally \(|u|\le N\), and \(\|\kappa\|_r\le C\|h_{t/2}\|_r\) because \(h_t=G_{t/2}*h_{t/2}\) and \(\sqrt t\|\partial_iG_{t/2}\|_1+t\|\partial_i\partial_jG_{t/2}\|_1\le C\). As \(n(r-1)/2=nr/(2r')\), this is (3.9).

**Step 8 (conclusion).** Put \(B(t)=\langle W\rangle_t+\langle N^{r-2}\beta^2\rangle_t\) and \(H(t)=(t^{n/(2r')}\|h_{t/2}\|_r)^r\). Since also \(\langle|u|^r\rangle_t\le\langle1\rangle_t\le c_0\mathsf M\), (3.9) gives \(\langle|u|^r\rangle_t\le C(\epsilon^r\mathsf M+\min\{\mathsf M,B(t)\}+H(t))\). As \(\rho/r\ge1\), \(\min\{\mathsf M,B\}^{\rho/r}\le\mathsf M^{\rho/r-1}B\). (This is the only place where \(\rho\ge r\), that is \(q\le p\), is used.) With (3.1) and (3.6), for \(0<a<b<\infty\),
\[ \int_a^b\big(t^{n/(2r')}\|f_t\|_r\big)^\rho\frac{dt}t\le C\Big(\epsilon^\rho\mathsf M^{\rho/r}\log\frac ba+\mathsf M^{\rho/r}+\int_0^\infty\big(t^{n/(2r')}\|h_t\|_r\big)^\rho\frac{dt}t\Big), \]
with \(C\) independent of \(\epsilon,a,b\). Let \(\epsilon\to0\), then \(a\to0\), \(b\to\infty\). Since \(\mathsf M^{\rho/r}=\|f\|_1^\rho\), Lemma 1 with \(\sigma=n/r'\) gives the theorem. ∎

## 4. Proof of (1): duality

Let \(1<q\le p<\infty\), \(r=p'\), \(\rho=q'\). Then \(1<r<\infty\), \(r\le\rho<\infty\), \(n/r'=n/p\), so Theorem 2 applies with the norm \(\|\cdot\|_{\dot B'}:=\|\cdot\|_{\dot B^{-n/p}_{p',q'}}\). Let \(X\in\dot B(\Lambda^l)\).

(4.1) For \(\psi\in\mathcal S_0(\Lambda^l)\) the pairing \(\langle X,\psi\rangle\) is well defined (\(\int\psi=0\)), and \(\langle X,\psi\rangle=\sum_j\langle X,\Delta_j\tilde\Delta_j\psi\rangle=\sum_j\langle\Delta_jX,\tilde\Delta_j\psi\rangle\) (finite sums). By Hölder in \(x\) and in \(j\), \(|\langle X,\psi\rangle|\le C\|X\|_{\dot B}\|\psi\|_{\dot B'}\).

Let \(\mathcal Z=L^1(\mathbb R^n;\Lambda^l)\times\ell\), where \(\ell\) is the space of sequences \((h_j)_{j\in\mathbb Z}\) in \(L^{p'}(\mathbb R^n;\Lambda^l)\) with norm \((\sum_j(2^{-jn/p}\|h_j\|_{p'})^{q'})^{1/q'}\), and let
\[ \mathcal Z_0=\{(f,(\Delta_jh)_j):\ f,h\in\mathcal S_0(\Lambda^l),\ \delta(f+h)=0\}\subset\mathcal Z. \]
The linear functional \(L(f,(\Delta_jh)_j):=\langle X,f+h\rangle\) is well defined on \(\mathcal Z_0\), because \(h=\sum_j\Delta_jh\). By (4.1) and Theorem 2,
\[ |L|\le C\|X\|_{\dot B}\|f+h\|_{\dot B'}\le C\|X\|_{\dot B}\big(\|f\|_{L^1}+\|h\|_{\dot B'}\big)=C\|X\|_{\dot B}\,\|(f,(\Delta_jh)_j)\|_{\mathcal Z}. \]
By Hahn–Banach \(L\) extends to \(\mathcal Z\) with the same bound. Since \(1<p',q'<\infty\), \((L^1)^*=L^\infty\) and \(\ell^{q'}(L^{p'})^*=\ell^q(L^p)\). So there are \(Y\in L^\infty(\Lambda^l)\) and \(g_j\in L^p(\Lambda^l)\) with \(\|Y\|_\infty+(\sum_j(2^{jn/p}\|g_j\|_p)^q)^{1/q}\le C\|X\|_{\dot B}\) and

(4.2) \(\langle X,f+h\rangle=\int\langle Y,f\rangle+\sum_j\int\langle g_j,\Delta_jh\rangle\) for all \(f,h\in\mathcal S_0(\Lambda^l)\) with \(\delta(f+h)=0\).

*\(Y\in\dot B\).* Take \(f=\Delta_k\phi\), \(h=-\Delta_k\phi\) with \(\phi\in\mathcal S(\Lambda^l)\) arbitrary. Then (4.2) gives \(\langle\Delta_kY,\phi\rangle=\sum_{|j-k|\le1}\langle\Delta_k\Delta_jg_j,\phi\rangle\), so \(\Delta_kY=\sum_{|j-k|\le1}\Delta_k\Delta_jg_j\) and \(\|\Delta_kY\|_p\le C\sum_{|j-k|\le1}\|g_j\|_p\). Hence \(\|Y\|_{\dot B}\le C\|X\|_{\dot B}\), and \(Y\in\dot B\cap L^\infty\) by (2.5).

*\(dY=dX\).* Take \(f=\delta\eta\), \(h=0\) with \(\eta\in\mathcal S_0(\Lambda^{l+1})\); this is allowed since \(\delta\delta\eta=0\). Then (4.2) gives \(\langle X,\delta\eta\rangle=\langle Y,\delta\eta\rangle\), that is \(\langle d(X-Y),\eta\rangle=0\) for all \(\eta\in\mathcal S_0(\Lambda^{l+1})\). By (2.6) \(dX=dY\) in \(\mathcal S'\).

So \(\|Y\|_\infty+\|Y\|_{\dot B}\le C\|X\|_{\dot B}\) with \(C=C(n,p,q)\). **This proves (1).** ∎

## 5. Proof of (2): passage to the inhomogeneous space

Let \(s\in(0,n)\) be non-integer, \(p=n/s\in(1,\infty)\), and \(\|X\|_{W^{s,p}}\simeq\|S_0X\|_p+(\sum_{j\ge1}(2^{js}\|\Delta_jX\|_p)^p)^{1/p}\) (inhomogeneous \(B^s_{p,p}\)); in particular \(\|X\|_p\le C\|X\|_{W^{s,p}}\). Let \(X\in W^{s,p}(\Lambda^l)\) and split \(X=S_1X+X_1\).

*Low frequencies.* \(\|S_1X\|_\infty\le C\|X\|_p\) (Young) and \(\|S_1X\|_{W^{s,p}}\le C\|X\|_{W^{s,p}}\).

*High frequencies.* The Fourier transform of \(X_1\) vanishes on \(|\xi|<2\). So \(\Delta_jX_1=0\) and \(S_jX_1=0\) for \(j\le0\), \(\|\Delta_jX_1\|_p\le C\|\Delta_jX\|_p\) for \(j\ge1\), and \(\|X_1\|_{\dot B^{n/p}_{p,p}}\le C\|X\|_{W^{s,p}}\). Also \(\sum_{m<j\le M}\Delta_jX_1=S_MX_1\to X_1\) for \(m\le0\), so (2.3) holds and \(X_1\in\dot B^{n/p}_{p,p}\). By (1) with \(q=p\) there is \(Y_1\in\dot B^{n/p}_{p,p}\cap L^\infty\) with \(dY_1=dX_1\) and \(\|Y_1\|_\infty+\|Y_1\|_{\dot B^{n/p}_{p,p}}\le C\|X\|_{W^{s,p}}\).

\(Y_1\) need not be in \(L^p\), so put \(Y_2:=Y_1-S_0Y_1\).

- \(dY_2=dX_1-S_0dX_1=dX_1\), because \(S_0X_1=0\).
- \(\|Y_2\|_\infty\le C\|Y_1\|_\infty\).
- \(S_{-1}Y_2=0\) and \(\Delta_jY_2=0\) for \(j\le-1\), since \(1-\chi\) vanishes on \(|\xi|\le1\). So \(Y_2=\lim_MS_MY_2=\sum_{j\ge0}\Delta_jY_2\) in \(\mathcal S'\), and as \(s>0\), \(\|Y_2\|_p\le\sum_{j\ge0}\|\Delta_jY_2\|_p\le C\sum_{j\ge0}2^{-js}\|Y_1\|_{\dot B^{n/p}_{p,p}}\le C\|X\|_{W^{s,p}}\).
- \(\|\Delta_jY_2\|_p\le C\|\Delta_jY_1\|_p\). Together with the \(L^p\) bound, \(\|Y_2\|_{W^{s,p}}\le C\|X\|_{W^{s,p}}\).

Then \(Y:=S_1X+Y_2\in(W^{s,p}\cap L^\infty)(\Lambda^l)\), \(dY=dS_1X+dX_1=dX\), and \(\|Y\|_\infty+\|Y\|_{W^{s,p}}\le C\|X\|_{W^{s,p}}\). **This proves (2).** ∎

## 6. Numerical check (not part of the proof)

Set-up: \(T(t)=\langle|u|^r\rangle_t\) and \(K(t)=t^{n(r-1)/2}\,\big\|\sqrt t|\delta f_t|+t|\nabla\delta f_t|\big\|_r^r\), which is the \(h\)-term of Step 7 because \(\delta f=-\delta h\). Python (NumPy/PyTorch); \(n=2\), \(l=1\) unless stated. All maxima come from a local optimiser with several starts. They are lower bounds for the true suprema and fluctuate by several per cent.

**(a) Identities.** For finite sums of weighted point masses every quantity is an explicit finite sum.

- For \(n=2,3,4\) and all \(1\le l\le n\) (200 random configurations each), (3.2), (3.3) and the displayed identity in Step 6 agree with finite differences up to \(10^{-7}\) (normalised error). The first two bounds in (3.4) and \(l|u|\le2W|u|+2\sqrt n\lambda\beta+4nW+2t|dg|\) hold in every case.
- For \(n=2\), \(l=1\), \(r\in\{1.1,1.5,2,3,6\}\), \(\epsilon\in\{1,0.1\}\) (24 random cases per \(r\)), (3.5) holds with relative error at most \(10^{-7}\), and the left side of (3.7) is at most 0.48 times the right side.

**(b) The functionals of the proof when \(N\) dyadic scales are present.** Random fields \(f=\sum v_iG_{\tau_i}(\cdot-x_i)\) on a log-polar lattice covering \(N\) dyadic scales (8 fields per \(N\), including perturbed point masses). Here \(|f|\) is replaced by the explicit majorant \(\sum|v_i|G_{\tau_i}(\cdot-x_i)\), for which the proof is the same. The table gives maxima, divided by (total mass)\(^r\), for \(N=4/8/16/32\). As \(\epsilon\to0\), Step 4 gives the constants \(c_0/(r-1)\) for \(I_W\), and for \(I_\beta\) the constants \(4c_0/(r-1)\) if \(r<2\) and \(c_0/(r-1)\) if \(r=2\).

\[ I_1=\int\langle1\rangle_t\frac{dt}t,\qquad I_W=\int\langle W\rangle_t\frac{dt}t,\qquad I_\beta=\int\langle|u|^{r-2}\beta^2\rangle_t\frac{dt}t. \]

| r | I_1 | I_W | bound for I_W | I_beta | bound for I_beta |
|---|---|---|---|---|---|
| 1.25 | 6.3 / 8.6 / 13.3 / 22.5 | 1.503 / 1.616 / 1.693 / 1.699 | 1.700 | 0.31 / 0.23 / 0.21 / 0.34 | 6.80 |
| 1.5 | 2.6 / 3.6 / 5.6 / 9.7 | 0.371 / 0.375 / 0.376 / 0.376 | 0.376 | 0.069 / 0.053 / 0.046 / 0.066 | 1.50 |
| 2 | 0.50 / 0.72 / 1.15 / 2.01 | 0.0398 for all N | 0.0398 | 0.0040 / 0.0045 / 0.0030 / 0.0035 | 0.0398 |

The naive quantity \(I_1\) grows linearly in \(N\); the two controlled ones do not. The fixed-time ratio \(\sup_tT/(\langle W\rangle_t+\langle|u|^{r-2}\beta^2\rangle_t+K)\), which (3.9) bounds, stayed below 2.3 for every \(N\) and every \(r\in\{1.1,1.25,1.5,2,3\}\).

**(c) The key estimate when \(N\) dyadic scales are present (adversarial search).** Maximise
\[ R=\int T\,\frac{dt}t\Big/\Big(\|f\|_1^r+\Lambda\int K\,\frac{dt}t\Big)\qquad(q'=p'=r) \]
over all \(f=\sum v_iG_{\tau_i}(\cdot-x_i)\) with free vectors \(v_i\in\mathbb R^2\), 8 points \(x_i\) on each circle \(|x|=2^{-j/2}\), \(0\le j\le2N\), \(\tau_i=|x_i|^2/16\), plus a blob at the smallest scale.

| r | Lambda | N=4 | N=8 | N=16 | N=32 |
|---|---|---|---|---|---|
| 1.25 | 1 | 1.703 | 1.847 | 1.891 | 1.894 |
| 1.25 | 30 | 1.384 | 1.566 | 1.621 | 1.625 |
| 1.5 | 30 | 0.372 | 0.381 | 0.381 | 0.381 |
| 2 | 300 | 0.0277 | 0.0278 | 0.0278 | 0.0278 |
| 3 | 3000 | 7.57e-4 | 7.58e-4 | 7.58e-4 | 7.58e-4 |
| 1.25 (point mass) | 0 | 5.7 | 8.1 | 12.8 | 22.3 |
| 1.5 (point mass) | 0 | 2.4 | 3.4 | 5.5 | 9.7 |

With the divergence term the values found saturate in \(N\); without it (last two rows) the ratio grows linearly. For \(\Lambda=1\) and \(r=1.5,2,3\) the maximisers found are close to a point mass. For a point mass both integrals grow linearly in \(N\), and \(R\) increases to the finite limit \(T/K=0.95,\ 1.12,\ 1.65\).

**(d) Independent code with genuine Littlewood–Paley norms (FFT on the torus, \(M^n\) grid).** Maximise \(\|f\|_{\dot B^{-n/p}_{p',q'}}\big/\big(\|f\|_1+\|\delta f\|_{\dot B^{-n/p-1}_{p',q'}}\big)\) over all fields on the grid. The grids are \(M=16,32,64,128,256\) for \(n=2\) and \(M=8,16,32,64\) for \(n=3\). The last column is \(\|f\|_{\dot B^{-n/p}_{p',q'}}/\|f\|_1\) for a point mass, that is, without the \(\delta\)-term.

| n, l | p', q' | maxima found, coarse to fine grid | point mass, no delta-term |
|---|---|---|---|
| 2, 1 | 1.25, 1.25 | 2.84, 3.65, 3.81, 4.00, 3.96 | 6.35, 7.83, 9.25, 10.6, 11.9 |
| 2, 1 | 1.5, 1.5 | 2.01, 2.41, 2.28, 2.32, 2.35 | 4.88, 5.75, 6.57, 7.33, 8.06 |
| 2, 1 | 2, 2 | 1.71, 1.76, 1.72, 1.73, 1.71 | 3.82, 4.29, 4.71, 5.10, 5.46 |
| 2, 1 | 3, 3 | 1.47, 1.48, 1.48, 1.48, 1.49 | 3.43, 3.67, 3.89, 4.08, 4.26 |
| 2, 1 | 1.5, 3 (q < p) | 1.39, 1.47, 1.50, 1.50, 1.50 | 3.09, 3.38, 3.63, 3.85, 4.04 |
| 3, 1 | 1.5, 1.5 | 2.38, 2.84, 2.76, 2.95 | 5.49, 6.87, 8.13, 9.30 |
| 3, 2 | 1.5, 1.5 | 1.69, 1.94, 1.90, 1.97 | 5.49, 6.87, 8.13, 9.30 |
| 3, 1 | 3, 3 | 2.40, 2.47, 2.45, 2.54 | 5.07, 5.56, 5.97, 6.34 |
| 3, 2 | 3, 3 | 1.51, 1.50, 1.48, 1.49 | 5.07, 5.56, 5.97, 6.34 |

As scales are added the values found show no systematic growth comparable to the last column. Small drifts remain, from incomplete optimisation and because saturation is slow for \(p'\) near 1; in the 32-scale runs of (c) the values for \(r=1.25\) do saturate. The numerics agree with the theorem for \(p'<2\) (that is \(p>2\)) as well as for \(p'\ge2\), and for \(l=n-1\).

## 7. Hostile reading

Points I attacked on rereading, and what was corrected.

1. *Smoothness of \(\Phi\).* For \(r<2\) the natural choice \(|v|^r\) is not \(C^2\) at 0. Corrected by using \((\epsilon^2+|v|^2)^{r/2}\). All constants in (3.6), (3.7), (3.9) are independent of \(\epsilon\), and in Step 8 \(\epsilon\to0\) is taken on a fixed interval \((a,b)\) before \(a\to0\), \(b\to\infty\).
2. *Unbounded weight.* (3.8) contains \(\lambda\), which can grow linearly in \(|x|\), so (3.8) alone is not enough. It is used only where \(\lambda\le A\); the region \(\lambda>A\) is handled by (3.7), which uses \(\Delta\log\mu\ge-n/2t\).
3. *First-order terms.* By (3.4) alone, \(\beta^r\le W^{r/2}\), and for \(r<2\) (that is \(p>2\)) \(\int\langle W^{r/2}\rangle_t\,dt/t\) is not controlled by the first bound in (3.6). This is why the second bound in (3.6) is needed. With it there is no restriction to \(p\le2\).
4. *Hidden finiteness assumptions.* None. Absorption happens at fixed \(t\), where every term is finite by Step 2; no finiteness of the \(dt/t\)-integral of \(\langle|u|^r\rangle_t\) is assumed.
5. *Where the hypotheses enter.* \(q\le p\): only in Step 8. \(q>1\): \(\rho=q'<\infty\) and the dual of \(\ell^{q'}(L^{p'})\). \(p<\infty\): \(r>1\), since (3.6) degenerates like \(1/(r-1)\). \(p>1\): \(r<\infty\). \(l\ge1\): the coefficient \(l\) in Step 6. For \(l=0\) the statement is false (\(dY=dX\) forces \(Y=X+\) const), and the proof indeed breaks there. No condition linking \(l\), \(n\), \(p\) appears.
6. *Constants and polynomials.* The functional \(L\) is defined and tested only on \(\mathcal S_0\), where constants and polynomials are invisible. The possible polynomial error in \(dX-dY\) is excluded by (2.6). Convention (2.3) is needed: a linear \(X\) has zero norm but may have \(dX\ne0\).
7. *Is \(Y\) one object?* Hahn–Banach gives \(Y\in L^\infty\) and a separate sequence \((g_j)\). Testing (4.2) with \((\Delta_k\phi,-\Delta_k\phi)\) shows that \((g_j)\) represents the same \(Y\), so \(Y\) is in both spaces.
8. *(2).* The \(Y_1\) produced by (1) need not be in \(L^p\). Corrected by removing \(S_0Y_1\), which does not change \(dY_1\) because \(dX_1\) has no frequencies below 2.
9. *Consistency.* For \(n=p=q=2\), \(l=1\), (1) is the known Bourgain–Brezis theorem for \(W^{1,2}(\mathbb R^2)\). For \(h=0\), Theorem 2 is the known type of \(L^1\) estimate for co-closed forms.
10. *Not claimed.* Nothing is claimed for \(q>p\), nor for integer \(s\), where \(W^{s,p}\) is not \(B^s_{p,p}\) (except for \(p=2\)).

I found no remaining gap.

## 8. Verdict

**VERDICT: RECONSTRUCTED.** Statements (1) and (2) are both true and are proved above in the full stated range: all \(1<p<\infty\), \(1<q\le p\), all \(1\le l\le n-1\), and all non-integer \(s\in(0,n)\).