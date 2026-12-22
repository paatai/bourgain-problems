# BLIND.md: independent decision of Statements A and B

**Date and time.** Tuesday 22 December 2026. Statements copied at 06:45 UTC; write-up finished at 07:04 UTC.

## 0. The statements, copied word for word

```text
Notation. T is the unit circle with normalized Lebesgue measure, L^1 = L^1(T) (complex valued), H^1_0 = {f in L^1 : the Fourier coefficients f^(k) vanish for all k <= 0}, q : L^1 -> L^1/H^1_0 the quotient map. For x in L^1/H^1_0 let sigma(x) in L^1 be the unique representative of x with ||sigma(x)||_1 = ||x|| (the minimum-norm lifting; existence and uniqueness are classical; sigma is not linear). eps_1, ..., eps_n are independent uniform random signs and E is the average over them. |.| is the Euclidean norm on C^n, R_+ = [0, infinity), and dist(z, R_+^n) is the Euclidean distance from z in C^n to the cone R_+^n.

STATEMENT A TO DECIDE (it may be true or false; find out which):
"There is an absolute constant C such that for every n and all h_1, ..., h_n in H^1_0, with h = (h_1, ..., h_n),
int_T |h| dt <= C int_T dist(h(t), R_+^n) dt."

STATEMENT B TO DECIDE (it may be true or false; find out which):
"There is an absolute constant C such that for every n and all x_1, ..., x_n in L^1/H^1_0,
E || sum_k eps_k sigma(x_k) ||_{L^1} <= C E || sum_k eps_k x_k ||_{L^1/H^1_0}."
```

## 1. Result

- **Statement A is TRUE**, for example with \(C=2(1+\sqrt2)^4=34+24\sqrt2<68\).
- **Statement B is TRUE.**
- **A implies B** (Section 4.2). The implication uses the lifting theorem quoted in the task. I cite it as allowed, and I also prove it in full in Section 5, so B does not rest on the citation alone. Conversely, B implies A (Section 4.3).

**Idea.** On \(\mathbb C\) the function \(a_0(z)=|z|-\operatorname{Re}z+|\operatorname{Im}z|\) is comparable to \(\operatorname{dist}(z,\mathbb R_+)\), and it is *strictly* subharmonic: \(\Delta a_0\ge 1/|z|\) as a distribution. The \(\ell^2\)-sum \(D_0(z)=(\sum_k a_0(z_k)^2)^{1/2}\) is comparable to \(\operatorname{dist}(z,\mathbb R_+^n)\), and Hölder's inequality shows that the strictness survives with a constant independent of \(n\): with \(\lambda=1+\sqrt2\), the function \(2\lambda^3D_0(z)-|z|\) is plurisubharmonic on \(\mathbb C^n\). It vanishes at \(0\), and \(h(0)=0\), so the sub-mean value property gives A.

## 2. Standard facts

**(F1)** If \(g\in C^2(\mathbb C)\) is real and \(f\) is holomorphic, then \(\Delta(g\circ f)=|f'|^2(\Delta g)\circ f\) and \(|\nabla(g\circ f)|=|f'|\,|(\nabla g)\circ f|\). A \(C^2\) function with nonnegative Laplacian satisfies the sub-mean value inequality on circles.

**(F2)** If \(f\in H^1_0\), then \(f(w)=\sum_{j\ge1}\hat f(j)w^j\) is holomorphic in the disc \(\mathbb D\), \(f(0)=0\), and \(f(\rho\,\cdot)\to f\) in \(L^1(\mathbb T)\) as \(\rho\uparrow1\) (Poisson kernel). If \(\varphi\in H^\infty\) and \(f\in H^1_0\), then \(\varphi f\in H^1_0\): this is clear for trigonometric polynomials \(f\in H^1_0\), and in general the Fejér means \(f_N\to f\) in \(L^1\), so \(\varphi f_N\to\varphi f\) in \(L^1\).

**(F3)** The dual of \(L^1/H^1_0\) for the pairing \(\int\varphi f\) is the annihilator of \(H^1_0\) in \(L^\infty\), and this is \(H^\infty\). Indeed \(e^{ijt}\in H^1_0\) for \(j\ge1\) forces \(\hat\varphi(-j)=0\), and the converse is (F2).

**(F4) Khintchine.** For complex \(c_k\) put \(s=\sum\varepsilon_kc_k\), \(|c|^2=\sum|c_k|^2\). Expanding, \(E|s|^4=2|c|^4+|\sum c_k^2|^2-2\sum|c_k|^4\le3|c|^4\). By Hölder, \(|c|^2=E|s|^2\le(E|s|)^{2/3}(E|s|^4)^{1/3}\), hence \(|c|\le\sqrt3\,E|s|\). By duality, for every function \(Y\) of the signs, \((\sum_k|E[\varepsilon_kY]|^2)^{1/2}\le3^{1/4}(E|Y|^{4/3})^{3/4}\).

Two more standard facts, (F5) and (F6), are used only in Section 5 and are stated there.

## 3. Proof of Statement A

Put \(\lambda:=1+\sqrt2\). Then \(\lambda^2=2\lambda+1\) and \(\lambda^3=2\lambda^2+\lambda\).

### 3.1 The scalar function

For \(\varepsilon>0\) and \(z=x+iy\in\mathbb C\) let

\[
r=\sqrt{x^2+y^2+\varepsilon^2},\qquad m=\sqrt{y^2+\varepsilon^2},\qquad a_\varepsilon(z)=r-x+m,\qquad a_0(z)=|z|-x+|y|.
\]

Note that \(r^2=x^2+m^2\), so \(r>|x|\).

**Lemma 1.** For \(\varepsilon>0\) the function \(a=a_\varepsilon\) is \(C^\infty\) and strictly positive on \(\mathbb C\), and everywhere

- (P1) \(\Delta a\ge 1/r\);
- (P2) \(|\nabla a|\le\lambda\);
- (P3) \(a\,\Delta a+|\nabla a|^2\ge1\);
- (P4) \(a\le\lambda r\).

Moreover

- (P5) \(\operatorname{dist}(z,\mathbb R_+)\le a_0(z)\le\lambda\operatorname{dist}(z,\mathbb R_+)\);
- (P6) \(0\le a_\varepsilon-a_0\le2\varepsilon\).

*Proof.* Smoothness is clear, and \(a>0\) since \(r>|x|\), \(m>0\).

(P1) \(\Delta r=\frac2r-\frac{x^2+y^2}{r^3}=\frac1r+\frac{\varepsilon^2}{r^3}\), \(\Delta x=0\), \(\Delta m=\frac1m-\frac{y^2}{m^3}=\frac{\varepsilon^2}{m^3}\). So \(\Delta a=\frac1r+\frac{\varepsilon^2}{r^3}+\frac{\varepsilon^2}{m^3}\ge\frac1r\).

(P2) \(|\nabla r|=|z|/r\le1\) and \(|\nabla(m-x)|=\sqrt{1+y^2/m^2}\le\sqrt2\).

(P3) Since \(r-x>0\), \(a>m\). Also \(\Delta a\ge\varepsilon^2/m^3\). So \(a\Delta a\ge\varepsilon^2/m^2\). Next, \(\partial_ya=\frac yr+\frac ym\), and both terms have the sign of \(y\), so \(|\nabla a|^2\ge y^2/m^2\). The sum is at least \((\varepsilon^2+y^2)/m^2=1\).

(P4) \(m-x\le\sqrt2\sqrt{m^2+x^2}=\sqrt2\,r\).

(P5) If \(x\ge0\), the distance is \(|y|\), and \(0\le|z|-x\le|y|\) gives \(|y|\le a_0\le2|y|\). If \(x<0\), the distance is \(|z|\), and \(|z|\le a_0=|z|+|x|+|y|\le(1+\sqrt2)|z|\).

(P6) \(0\le r-|z|\le\varepsilon\) and \(0\le m-|y|\le\varepsilon\). \(\square\)

### 3.2 The key lemma

**Lemma 2.** Let \(U\subset\mathbb C\) be open, \(h=(h_1,\dots,h_n):U\to\mathbb C^n\) holomorphic, \(\varepsilon>0\). On \(U\) put

\[
a_k=a_\varepsilon(h_k),\quad r_k=(|h_k|^2+\varepsilon^2)^{1/2},\quad s_k=|h_k'|,\quad D=\Big(\sum a_k^2\Big)^{1/2},\quad R=\Big(\sum r_k^2\Big)^{1/2},\quad S=\Big(\sum s_k^2\Big)^{1/2}.
\]

Then \(\Delta R\le 2S^2/R\le2\lambda^3\Delta D\) on \(U\). In particular \(2\lambda^3D-R\) is subharmonic on \(U\).

*Proof.* All \(a_k,r_k\) are positive, so \(D,R\) are positive and \(C^\infty\). By (F1) and Lemma 1,

- (3.1) \(\Delta a_k\ge s_k^2/r_k\),
- (3.2) \(|\nabla a_k|\le\lambda s_k\),
- (3.3) \(a_k\Delta a_k+|\nabla a_k|^2\ge s_k^2\),
- (3.4) \(a_k\le\lambda r_k\), hence \(D\le\lambda R\).

Let \(v=\nabla D\in\mathbb R^2\). From \(D\nabla D=\frac12\nabla(D^2)\) we get \(v=\sum_k\frac{a_k}D\nabla a_k\). Put

\[
X=\sum_ka_k\Delta a_k\ge0,\qquad Y=\sum_k\Big|\nabla a_k-\frac{a_k}Dv\Big|^2\ge0 .
\]

Expanding the square and using \(\sum\frac{a_k}D\nabla a_k=v\) and \(\sum\frac{a_k^2}{D^2}=1\) gives \(Y=\sum|\nabla a_k|^2-|v|^2\). Since \(D\Delta D+|\nabla D|^2=\frac12\Delta(D^2)=\sum(a_k\Delta a_k+|\nabla a_k|^2)\), we obtain

\[
D\,\Delta D=X+Y. \tag{3.5}
\]

*Step 1: control of \(v\).* By the triangle inequality \(\frac{a_k}D|v|\le|\nabla a_k|+|\nabla a_k-\frac{a_k}Dv|\), so \(\frac{a_k^2}{D^2}|v|^2\le2|\nabla a_k|^2+2|\nabla a_k-\frac{a_k}Dv|^2\). Multiply by \(a_k/r_k\) and sum. In the first term use (3.2) and then (3.1): \(\frac{a_k}{r_k}|\nabla a_k|^2\le\lambda^2\frac{a_k s_k^2}{r_k}\le\lambda^2a_k\Delta a_k\). In the second term use \(a_k/r_k\le\lambda\). This gives

\[
\frac{|v|^2}{D^2}\sum_k\frac{a_k^3}{r_k}\le2\lambda^2X+2\lambda Y .
\]

By Hölder with exponents \(3/2\) and \(3\),

\[
D^2=\sum_k\Big(\frac{a_k^3}{r_k}\Big)^{2/3}(r_k^2)^{1/3}\le\Big(\sum_k\frac{a_k^3}{r_k}\Big)^{2/3}R^{2/3},
\qquad\text{i.e.}\qquad \sum_k\frac{a_k^3}{r_k}\ge\frac{D^3}R .
\]

Hence

\[
\frac DR|v|^2\le2\lambda^2X+2\lambda Y. \tag{3.6}
\]

*Step 2.* Summing (3.3), \(S^2\le X+\sum|\nabla a_k|^2=X+Y+|v|^2\). Multiply by \(D/R\le\lambda\) and use (3.6), \(\lambda\le\lambda^2\) and (3.5):

\[
\frac DRS^2\le\lambda(X+Y)+2\lambda^2X+2\lambda Y\le(\lambda+2\lambda^2)(X+Y)=\lambda^3D\,\Delta D .
\]

Dividing by \(D>0\): \(S^2/R\le\lambda^3\Delta D\).

*Step 3.* \(R^2=|h|^2+n\varepsilon^2\) and \(\Delta|h|^2=4S^2\), so \(R\Delta R+|\nabla R|^2=2S^2\) and \(\Delta R\le2S^2/R\). \(\square\)

No constant in this proof depends on \(n\).

### 3.3 Conclusion

**Theorem A.** For every \(n\) and all \(h_1,\dots,h_n\in H^1_0\),

\[
\int_{\mathbb T}|h|\,dt\le2\lambda^4\int_{\mathbb T}\operatorname{dist}(h(t),\mathbb R_+^n)\,dt,\qquad 2\lambda^4=34+24\sqrt2<68 .
\]

*Proof.* Extend \(h\) holomorphically to \(\mathbb D\) by (F2); then \(h(0)=0\). Fix \(0<\rho<1\) and \(\varepsilon>0\), and form \(D,R\) as in Lemma 2 on \(U=\mathbb D\). At the origin \(D(0)=2\varepsilon\sqrt n\) and \(R(0)=\varepsilon\sqrt n\), so \(2\lambda^3D(0)-R(0)\ge0\). The sub-mean value inequality on \(|w|=\rho\) gives

\[
\int_{\mathbb T}|h(\rho e^{it})|\,dt\le\int_{\mathbb T}R(\rho e^{it})\,dt\le2\lambda^3\int_{\mathbb T}D(\rho e^{it})\,dt .
\]

By (P6) and the triangle inequality in \(\ell^2_n\), \(D\le(\sum_ka_0(h_k)^2)^{1/2}+2\varepsilon\sqrt n\). By (P5) and \(\operatorname{dist}(z,\mathbb R_+^n)^2=\sum_k\operatorname{dist}(z_k,\mathbb R_+)^2\), \((\sum_ka_0(h_k)^2)^{1/2}\le\lambda\operatorname{dist}(h,\mathbb R_+^n)\). Let \(\varepsilon\to0\) with \(n,\rho\) fixed:

\[
\int_{\mathbb T}|h(\rho e^{it})|\,dt\le2\lambda^4\int_{\mathbb T}\operatorname{dist}(h(\rho e^{it}),\mathbb R_+^n)\,dt .
\]

Now let \(\rho\uparrow1\). By (F2) \(h(\rho\,\cdot)\to h\) in \(L^1(\mathbb T;\mathbb C^n)\), and \(z\mapsto|z|\), \(z\mapsto\operatorname{dist}(z,\mathbb R_+^n)\) are 1-Lipschitz, so both sides converge. \(\square\)

### 3.4 Two remarks (not used in the proofs)

1. Applying Lemma 2 to affine maps \(w\mapsto z+w\zeta\) and letting \(\varepsilon\to0\) shows that \(V(z)=2\lambda^3(\sum_ka_0(z_k)^2)^{1/2}-|z|\) is plurisubharmonic on \(\mathbb C^n\), with \(V(0)=0\) and \(V\le2\lambda^4\operatorname{dist}(\cdot,\mathbb R_+^n)-|\cdot|\).
2. The positivity in \(\mathbb R_+^n\) is essential. With \(\mathbb R^n\) in place of \(\mathbb R_+^n\) the inequality fails already for \(n=1\): for \(h(w)=2i\rho w/(1-\rho w)\), \(\operatorname{Im}h=P_\rho-1\) has \(L^1\)-norm at most 2, while \(\operatorname{Re}h\) is, up to sign, the conjugate Poisson kernel, whose \(L^1\)-norm tends to infinity as \(\rho\uparrow1\). The proof respects this. If \(u=\varrho\,\phi(\theta)\) (polar coordinates) vanished on all of \(\mathbb R\) and satisfied \(\Delta u\ge c/|z|\) in the upper half plane, then \(\phi''+\phi\ge c\) on \((0,\pi)\) and \(\phi(0)=\phi(\pi)=0\). Integrating against \(\sin\theta\) gives \(0=\phi(0)+\phi(\pi)\ge2c\), a contradiction. For the half line there is no such obstruction: \(a_0=\varrho(1-\cos\theta+|\sin\theta|)\) has \(\phi''+\phi=1\) off the real axis.

## 4. Statement B, and the relation between A and B

### 4.1 The lifting theorem

**Theorem L.** There is an absolute constant \(C_L\) such that for all \(n\) and \(x_1,\dots,x_n\in L^1/H^1_0\) there are \(g_k\in L^1\) with \(q(g_k)=x_k\) and

\[
\int_{\mathbb T}\Big(\sum_k|g_k|^2\Big)^{1/2}dt\le C_L\,E\Big\|\sum_k\varepsilon_kx_k\Big\| .
\]

This is the known theorem recorded by J. Bourgain, Acta Math. 152 (1984), p. 40, cited as the task allows. There the left side is \(E\|\sum\varepsilon_kg_k\|_1\), and by (F4) \(\int(\sum|g_k|^2)^{1/2}\le\sqrt3\,E\|\sum\varepsilon_kg_k\|_1\). A complete proof is given in Section 5.

### 4.2 A implies B

**Proposition.** Let \(C_A\) be a constant for which A holds. For all \(x_1,\dots,x_n\in L^1/H^1_0\) and *all* lifts \(g_k\in L^1\), \(q(g_k)=x_k\),

\[
\int_{\mathbb T}\Big(\sum_k|\sigma(x_k)|^2\Big)^{1/2}dt\le(C_A+1)\int_{\mathbb T}\Big(\sum_k|g_k|^2\Big)^{1/2}dt . \tag{4.1}
\]

*Proof.* Write \(f_k=\sigma(x_k)\), so \(\|f_k\|_1=\|x_k\|\). By Hahn–Banach and (F3) there is \(\varphi_k\in H^\infty\) with \(\|\varphi_k\|_\infty\le1\) and \(\int\varphi_kf_k=\|x_k\|=\int|f_k|\). Since \(\operatorname{Re}(\varphi_kf_k)\le|\varphi_kf_k|\le|f_k|\) pointwise, equality holds a.e., so \(\varphi_kf_k=|f_k|\) a.e.

Put \(h_k=\varphi_k(f_k-g_k)\). Since \(q(f_k)=q(g_k)\), \(f_k-g_k\in H^1_0\), so \(h_k\in H^1_0\) by (F2). Moreover

\[
h_k=|f_k|-\varphi_kg_k,\qquad |f_k|\in\mathbb R_+ ,
\]

so \(\operatorname{dist}(h(t),\mathbb R_+^n)\le(\sum|\varphi_kg_k|^2)^{1/2}\le\gamma(t):=(\sum|g_k(t)|^2)^{1/2}\). Statement A gives \(\int|h|\le C_A\int\gamma\). Finally \(|f_k|\le|h_k|+|g_k|\) gives \((\sum|f_k|^2)^{1/2}\le|h|+\gamma\). Integrate. \(\square\)

**Theorem B.** Statement B holds, with \(C=(C_A+1)C_L\le69\,C_L\).

*Proof.* Take the \(g_k\) from Theorem L. By Fubini, Cauchy–Schwarz in the signs, (4.1) and Theorem L,

\[
E\Big\|\sum_k\varepsilon_k\sigma(x_k)\Big\|_1\le\int_{\mathbb T}\Big(\sum_k|\sigma(x_k)|^2\Big)^{1/2}dt\le(C_A+1)\int_{\mathbb T}\Big(\sum_k|g_k|^2\Big)^{1/2}dt\le(C_A+1)C_L\,E\Big\|\sum_k\varepsilon_kx_k\Big\| .\qquad\square
\]

### 4.3 B implies A (so the two statements are equivalent)

Not needed for the verdicts. Let \(h\in H^1_0(\mathbb C^n)\) and \(p_k=(\operatorname{Re}h_k)^+\), the nearest point of \(\mathbb R_+\) to \(h_k\), so \(|h-p|=\operatorname{dist}(h,\mathbb R_+^n)\). If \(g\in H^1_0\), then \(\|p_k+g\|_1\ge|\int(p_k+g)|=\int p_k=\|p_k\|_1\). Hence \(\sigma(q(p_k))=p_k\). With \(x_k=q(p_k)=q(p_k-h_k)\), (F4) and B give

\[
\int|p|\le\sqrt3\,E\Big\|\sum\varepsilon_kp_k\Big\|_1\le\sqrt3\,C_B\,E\Big\|\sum\varepsilon_kx_k\Big\|\le\sqrt3\,C_B\,E\Big\|\sum\varepsilon_k(p_k-h_k)\Big\|_1\le\sqrt3\,C_B\int\operatorname{dist}(h,\mathbb R_+^n),
\]

and \(\int|h|\le\int|p|+\int|h-p|\le(\sqrt3\,C_B+1)\int\operatorname{dist}(h,\mathbb R_+^n)\).

## 5. A complete proof of Theorem L (method of Pisier, Michigan Math. J. 39 (1992))

Let \(\Omega=\{-1,1\}^n\) with uniform probability and expectation \(E\). For \(F\) on \(\mathbb T\times\Omega\) let \(\|F\|_{p,s}=\big(\int_{\mathbb T}(E|F|^s)^{p/s}dt\big)^{1/p}\). "\(F\in H^p\)" means \(F(\cdot,\omega)\in H^p\) for each of the finitely many \(\omega\); similarly for \(H^1_0\). Let \(P\) be the Riesz projection onto frequencies \(\ge0\), acting in \(t\) for each fixed \(\omega\).

**(F5)** Each nonzero \(f\in H^1_0\) factors as \(f=Bu^2\) with \(B\) a Blaschke product, \(B(0)=0\), \(u\in H^2\), and \(|B|=1\), \(|u|^2=|f|\) a.e. on \(\mathbb T\) (F. Riesz; Duren, *Theory of \(H^p\) spaces*, Ch. 2; Garnett, *Bounded Analytic Functions*, Ch. II). For \(f=0\) take \(u=0\), \(B(w)=w\).

**(F6)** There is an absolute \(\kappa\ge1\) with \(\|PF\|_{2,4}\le\kappa\|F\|_{2,4}\) and \(\|PF\|_{2,4/3}\le\kappa\|F\|_{2,4/3}\). This is the M. Riesz theorem with values in \(L^4\) and \(L^{4/3}\) (Boas–Bochner, J. London Math. Soc. 14 (1939); García-Cuerva and Rubio de Francia, *Weighted Norm Inequalities and Related Topics*, Ch. V). The second bound is dual to the first.

**Lemma K.** Let \(h=a+b\) on \(\mathbb T\times\Omega\), with \(h\in H^1_0\), \(\|a\|_{1,2}=\alpha<\infty\), \(\|b\|_{1,1}=\beta<\infty\). Then \(h=a'+b'\) with \(a',b'\in H^1_0\), \(\|a'\|_{1,2}\le3\kappa^2\alpha\) and \(\|b'\|_{1,1}\le3\kappa^2\beta\).

*Proof.* If \(\alpha=0\) take \(a'=0\), \(b'=h\); if \(\beta=0\) take \(a'=h\), \(b'=0\). Let \(\alpha,\beta>0\). Factor \(h=Bu^2\) by (F5), for each \(\omega\). On \(\mathbb T\), \(|u|=|a+b|^{1/2}\le|a|^{1/2}+|b|^{1/2}\), so

\[
u=a_1+b_1,\qquad a_1=\frac{|a|^{1/2}}{|a|^{1/2}+|b|^{1/2}}u,\qquad b_1=\frac{|b|^{1/2}}{|a|^{1/2}+|b|^{1/2}}u
\]

(both \(0\) where \(a=b=0\)), with \(|a_1|\le|a|^{1/2}\), \(|b_1|\le|b|^{1/2}\). Hence \(\|a_1\|_{2,4}^2=\int(E|a_1|^4)^{1/2}\le\alpha\) and \(\|b_1\|_{2,2}^2\le\beta\). Let \(U=Pa_1\), \(W=Pb_1\). These lie in \(H^2\), and \(u=Pu=U+W\). By (F6), and since \(P\) is an orthogonal projection on \(L^2\), \(\|U\|_{2,4}\le\kappa\alpha^{1/2}\) and \(\|W\|_{2,2}\le\beta^{1/2}\). Now

\[
h=BU^2+2BUW+BW^2,\qquad\|BU^2\|_{1,2}=\|U\|_{2,4}^2\le\kappa^2\alpha,\qquad\|BW^2\|_{1,1}=\|W\|_{2,2}^2\le\beta .
\]

For the cross term let \(\mu=\alpha/\beta\), \(N(t)=(E|W(t,\cdot)|^2)^{1/2}\), \(W_1=W\mathbf 1_{\{|W|>\mu N\}}\), \(W_2=W\mathbf 1_{\{|W|\le\mu N\}}\). For fixed \(t\) with \(N(t)>0\),

\[
E|W_1|^{4/3}\le(\mu N)^{-2/3}E|W|^2=\mu^{-2/3}N^{4/3},\qquad E|W_2|^4\le(\mu N)^2E|W|^2=\mu^2N^4,
\]

so \(\|W_1(t)\|_{L^{4/3}(\Omega)}\le\mu^{-1/2}N(t)\) and \(\|W_2(t)\|_{L^4(\Omega)}\le\mu^{1/2}N(t)\); both are trivial if \(N(t)=0\). Put \(W'=PW_1\), \(W''=PW_2\). Then \(W'+W''=PW=W\), \(\|W'\|_{2,4/3}\le\kappa\mu^{-1/2}\beta^{1/2}\) and \(\|W''\|_{2,4}\le\kappa\mu^{1/2}\beta^{1/2}\). By Hölder in \(\omega\) and Cauchy–Schwarz in \(t\),

\[
\|2BUW'\|_{1,1}\le2\|U\|_{2,4}\|W'\|_{2,4/3}\le2\kappa^2(\alpha\beta/\mu)^{1/2}=2\kappa^2\beta,\qquad
\|2BUW''\|_{1,2}\le2\|U\|_{2,4}\|W''\|_{2,4}\le2\kappa^2(\alpha\beta\mu)^{1/2}=2\kappa^2\alpha .
\]

Take \(a'=BU^2+2BUW''\) and \(b'=BW^2+2BUW'\). Products of two \(H^2\) functions are in \(H^1\), and \(B(0)=0\), so \(a',b'\in H^1_0\). \(\square\)

*Proof of Theorem L.* Assume not all \(x_k\) are \(0\). Let \(\mathcal R=E\|\sum\varepsilon_kx_k\|\) and let \(\mathcal L\) be the infimum of \(\int(\sum|g_k|^2)^{1/2}\) over all lifts. Then \(\mathcal L<\infty\), \(\mathcal L\ge\max\|x_k\|>0\), and \(\mathcal R\ge\max\|x_k\|>0\) because \(x_k=E[\varepsilon_k\sum_j\varepsilon_jx_j]\).

Choose lifts \(g_k\) with \(\int(\sum|g_k|^2)^{1/2}\le2\mathcal L\), and for each \(\omega\) choose \(h(\cdot,\omega)\in H^1_0\) with \(\|\sum\varepsilon_k(\omega)g_k-h(\cdot,\omega)\|_1\le\|\sum\varepsilon_k(\omega)x_k\|+\mathcal R\). Put \(G=\sum\varepsilon_kg_k\) and \(b=h-G\). Then \(h=G+b\), \(\|G\|_{1,2}=\int(\sum|g_k|^2)^{1/2}\le2\mathcal L\) and \(\|b\|_{1,1}\le2\mathcal R\). Lemma K with \(a=G\) gives \(h=a'+b'\). Let \(Y=G-a'=b'-b\). Then

\[
\|Y\|_{1,2}\le2(1+3\kappa^2)\mathcal L,\qquad\|Y\|_{1,1}\le2(1+3\kappa^2)\mathcal R .
\]

Since \(\frac34=\frac12\cdot1+\frac12\cdot\frac12\), Hölder in \(\omega\) and Cauchy–Schwarz in \(t\) give \(\|Y\|_{1,4/3}\le\|Y\|_{1,1}^{1/2}\|Y\|_{1,2}^{1/2}\le2(1+3\kappa^2)(\mathcal L\mathcal R)^{1/2}\).

Let \(g_k'=E[\varepsilon_kY]=g_k-E[\varepsilon_ka']\). Since \(E[\varepsilon_ka']\in H^1_0\), \(g_k'\) is again a lift of \(x_k\). By (F4),

\[
\mathcal L\le\int\Big(\sum|g_k'|^2\Big)^{1/2}dt\le3^{1/4}\|Y\|_{1,4/3}\le2\cdot3^{1/4}(1+3\kappa^2)(\mathcal L\mathcal R)^{1/2} .
\]

As \(0<\mathcal L<\infty\), \(\mathcal L\le4\sqrt3(1+3\kappa^2)^2\mathcal R\). The lifts \(g_k\) chosen above therefore satisfy Theorem L with \(C_L=8\sqrt3(1+3\kappa^2)^2\). \(\square\)

## 6. Symbolic and numerical checks

All scripts ran in a local scratch folder (numpy, scipy, sympy, mpmath).

1. **Lemma 1, symbolic.** The formulas for \(\Delta a\) and \(\nabla a\), the identity \(2r^2-(m-x)^2=(m+x)^2\) behind (P4), and \(\lambda+2\lambda^2=\lambda^3\) were verified exactly. So was an identity that writes \(a\Delta a+|\nabla a|^2-1\) as a sum of visibly nonnegative terms, namely \((r-x)\Delta a+m\frac{r^2+\varepsilon^2}{r^3}+(1-\frac xr)^2+\frac{y^2}{r^2}+\frac{2y^2}{rm}\).
2. **Every displayed step of Lemmas 1 and 2, numerically.** 85,000 random configurations with \(n\in\{1,2,3,5,10,50,200\}\), many of them close to \(\mathbb R_+^n\) or in the critical direction \(\zeta\approx\operatorname{Im}z\): no violation of any inequality.
3. **Lemma 2 without the formulas.** Finite-difference Laplacians of \(D\) and \(R\) along random polynomial maps \(\mathbb C\to\mathbb C^n\), \(n\le32\), gave \(R\Delta D/S^2\ge0.654\) (claim: \(\ge\lambda^{-3}=0.071\)) and \(R\Delta R/S^2\le2.0003\) (claim: \(\le2\); the excess is discretization error).
4. **Adversarial minimization of \(R\Delta D/S^2\)** over all \((z,\zeta)\in\mathbb C^n\times\mathbb C^n\). The minimum found is \(0.41421=\sqrt2-1\) for every \(n\ge2\) tested (\(n\) up to 30) and \(1\) for \(n=1\). So there is no decay in \(n\), and the proved bound \(0.071\) is safe. Double precision first reported the value 0 at two points. Both were floating-point overflow at \(|z|>e^{289}\); 400-digit arithmetic gives \(1.0\) at both. The smallest value seen in a separate 80-digit run (\(n\le10\)) was \(0.414213564\).
5. **Finite sub-mean value property** of \(V=2\lambda^3D_0-|\cdot|\) (\(\varepsilon=0\), kinks included) on 7,500 random circles in \(\mathbb C^n\), \(n\le100\): never violated. With the constant \(1\) in place of \(2\lambda^3\) the same test does find violations, so the test can detect failure.
6. **Statement A for explicit trigonometric polynomials.** The table shows \(\int|h|\,/\int\operatorname{dist}(h,\mathbb R_+^n)\); the theorem says \(\le67.94\). "Bumps" are analytic parts of \(n\) equally spaced bumps of width about \(1/n\). "Partition" uses Fejér-smoothed Riesz projections of the indicators of a random partition of \(\mathbb T\) into at most \(n\) sets. "Optimized" is the best value found by L-BFGS over all coefficients (degree at most 64 to 128, several starts).

| \(n\) | bumps | partition | optimized | \(\sqrt n\) |
|---|---|---|---|---|
| 1 | 1.208 | n/a | 1.571 | 1.00 |
| 2 | 1.239 | 1.196 | 1.610 | 1.41 |
| 4 | 1.268 | 1.301 | 1.637 | 2.00 |
| 8 | 1.289 | 1.363 | 1.688 | 2.83 |
| 16 | 1.302 | 1.415 | 1.700 | 4.00 |
| 32 | 1.310 | 1.437 | 1.725 | 5.66 |
| 64 | 1.315 | 1.447 | 1.724 | 8.00 |
| 128 | 1.317 | 1.454 | not run | 11.31 |

   A closed-form example: \(h_k(w)=e^{2\pi ik/n}w/\sqrt n\) has ratio \(1/(\frac12+\frac1\pi)=1.2220\) for \(n=1\) and tends to \(2/\sqrt3=1.1547\) as \(n\to\infty\). The numerics agree.

7. **Statement B directly.** \(\sigma(x)\) and the quotient norms were computed by convex minimization, with all sign patterns enumerated. The largest ratio of the two sides was 1.11 for \(n=2,\dots,5\) (random \(x_k\), and \(x_k=q(p_k)\) with \(p_k\ge0\) Poisson bumps). The largest ratio in (4.1), with the infimum over all lifts on the right, was 1.22 for \(n\le32\). The two facts \(\varphi_kf_k=|f_k|\) with \(\varphi_k\in H^\infty\), and \(\sigma(q(p))=p\) for \(p\ge0\), were confirmed to within \(5\cdot10^{-5}\).

The numerics only support the result. The proofs in Sections 3 to 5 do not use them.

## 7. Hostile referee pass

- **Smoothness.** \(\operatorname{dist}\) and \(a_0\) have kinks, and \(h_k\) may vanish or be real on large sets. All differentiation is done for \(\varepsilon>0\), where \(a_k,r_k,D,R>0\) are \(C^\infty\).
- **A mistake corrected on the way.** My first version of Lemma 2 used \(|\nabla a|\ge1\). That holds for \(\varepsilon=0\) off the kinks but is false for \(a_\varepsilon\) near \(\mathbb R_+\) when \(|y|\ll\varepsilon\). It is replaced by (P3), where the Laplacian of \(m\) compensates.
- **Hidden dependence on \(n\).** The only \(n\)-dependent quantity is \(\varepsilon\sqrt n\), which tends to 0 with \(n\) fixed. Lemma 2 uses only scalar bounds and Hölder's inequality for sums.
- **Boundary values.** Only \(L^1\)-convergence of Poisson means and Lipschitz continuity are used, not pointwise radial limits.
- **Too good to be true?** The proof must fail for \(\mathbb R^n\) in place of \(\mathbb R_+^n\). It does, exactly at (P1); see Remark 2 in Section 3.4.
- **Nonlinearity of \(\sigma\).** \(\sigma\) is only applied to single elements \(x_k\), each with its own \(\varphi_k\). No linearity is used.
- **The citation.** I could not open the Acta paper (the publisher's page blocked automated access), so I did not check its wording on p. 40. I rely on the task's quotation, and independently on the proof in Section 5. The only outside source I read was Pisier's paper (arXiv math/9201228). I did not search for the statements and did not use the repository.
- **Section 5.** Each \(F(\cdot,\omega)\) to which \(P\) is applied is dominated by an \(L^2\) function, so \(P\) is well defined. The argument divides by \(\mathcal L^{1/2}\), which is legitimate because \(0<\mathcal L<\infty\) was checked first.

## 8. Verdict

- **A: RECONSTRUCTED.** The statement is true; complete proof with \(C=2(1+\sqrt2)^4<68\), independent of \(n\).
- **B: RECONSTRUCTED.** The statement is true; complete proof by A implies B together with the lifting theorem, which is cited as allowed and also proved in Section 5.