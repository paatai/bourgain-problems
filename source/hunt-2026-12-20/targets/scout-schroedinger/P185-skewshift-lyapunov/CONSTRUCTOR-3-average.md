# P185, third result: the Figotin–Pastur formula holds on average over short energy windows, for almost every frequency \(\alpha\) and every coupling \(0<\lambda\le\lambda_0(\alpha,\delta)\)

22 December 2026. AI-generated, not refereed, not checked by a human. One hostile audit by another AI agent (`AUDIT-3-average.md`: valid with minor fixes), no independent reconstruction. New file; `CONSTRUCTOR.md` and `CONSTRUCTOR-2-edges.md` are not changed. No result of these two files is used here.

## 0. Statement

Write \(e(t)=e^{2\pi it}\), and \(\|t\|\) for the distance of \(t\) to the nearest integer. For \((x,y)\in\mathbb T^2\), \(\alpha\) irrational and \(\lambda>0\) let
\[
(H\psi)(n)=\psi(n+1)+\psi(n-1)+V(n)\psi(n),\qquad V(n)=V_{x,y}(n)=\lambda\cos\Big(2\pi\big(y+nx+\tfrac{n(n-1)}2\alpha\big)\Big).
\]
For \(z\in\mathbb C\) let \(L(z)=\lim_{n\to\infty}\frac1n\int_{\mathbb T^2}\log\|M_n^z(x,y)\|\,dxdy\) be the Lyapunov exponent, \(M^z_n=\prod_{j=n-1}^{0}\begin{pmatrix}z-V(j)&-1\\1&0\end{pmatrix}\). Let \(L_0(z)\) be the exponent for \(\lambda=0\). Put
\[
L_*(E)=\frac{\lambda^2}{4(4-E^2)}\quad(|E|<2),\qquad \Lambda=\log\frac1\lambda .
\]
\(L_*\) is the leading term of the exponent of an i.i.d. potential with the same variance \(\sigma^2=\lambda^2/2\), namely \(\frac{\sigma^2}{2(4-E^2)}\) (Figotin–Pastur, Thouless).

Condition (D): there is \(c_\alpha>0\) with \(\|h\alpha\|\ge\dfrac{c_\alpha}{h\log^2(h+1)}\) for all integers \(h\ge1\). By Khinchin's theorem (D) holds for almost every \(\alpha\), because \(\sum_h\frac1{h\log^2(h+1)}<\infty\).

**Theorem C.** Let \(\alpha\) satisfy (D) and let \(0<\delta<1\). There are \(C\ge1\) and \(\lambda_0>0\), which depend only on \(c_\alpha\) and \(\delta\), such that the following holds for all \(0<\lambda\le\lambda_0\).

1. (Average.) For every interval \(I\subset[-2+\delta,2-\delta]\) with \(|I|\ge\lambda^2\Lambda^{15}\)
\[
\Big|\int_IL(E)\,dE-\int_IL_*(E)\,dE\Big|\le\frac{C}{\sqrt{\Lambda}}\int_IL_*(E)\,dE .
\]
2. (Upper bound for every energy.) \(L(E)\le C\lambda^2\Lambda^4\) for all \(E\in[-2+\delta,2-\delta]\).
3. (Many energies with positive exponent.) For every \(I\) as in 1 the set \(\{E\in I:\ L(E)\ge\frac12L_*(E)\}\) has measure at least \(\frac{|I|}{C\Lambda^4}\).
4. (Complex energies.) For \(|E|\le2-\frac\delta2\) and \(C\lambda^2\Lambda^4\le t\le1\): \(\ \big|L(E+it)-L_0(E+it)-L_*(E)\big|\le C\big(\lambda^3\Lambda^6t^{-1/2}+\lambda^2t\big)\).

**What this does not say.** It does not say that \(L>0\) at a point of the spectrum. If \(L=0\) on almost all of the spectrum in \(I\), then by 3 the gaps in \(I\) have total length at least \(|I|/(C\Lambda^4)\). So for almost every \(\alpha\), every small \(\lambda\) and every such window \(I\) one of two things is true: either \(L>0\) on a subset of \(\Sigma\cap I\) of positive measure, or the gaps fill at least the part \(1/(C\Lambda^4)\) of \(I\). In particular, if \(I\subset\Sigma\), then \(L>0\) on a subset of the spectrum of positive measure. (Whether \(\Sigma\) has gaps in the interior of \([-2,2]\) for small \(\lambda\) is open as far as I know. Near \(\pm2\) it has gaps for some small couplings, see P192.) The exponents 4 and 15 are not optimized. \(C\) and \(\lambda_0\) are not computed. For \(\lambda\le0.2\) a window as in part 1 exists only if \(\lambda<1.4\cdot10^{-10}\). The example \(\alpha=0\) shows how little the mean value says about the spectrum: there the potential has the same pair correlations, and for a fixed window \(I\) and \(\lambda\to0\) the mean of \(L\) (also over \(x\)) is again \((1+o(1))\) times the mean of \(L_*\), but for irrational \(x\) the exponent of this almost Mathieu operator is 0 on the whole spectrum. So there the mean value comes only from the gaps.

## 1. Weyl's inequality

Let \(W(M)=\sup_{\xi\in\mathbb R}\max_{1\le M'\le M}\Big|\sum_{n=0}^{M'-1}e\big(\tfrac{n(n-1)}2\alpha+n\xi\big)\Big|\).

**Lemma 1.** Under (D), \(W(M)\le C\,M^{1/2}\log^{3/2}(M+2)\) for all \(M\ge1\), \(C=C(c_\alpha)\).

*Proof.* Let \(f(n)=\frac{n(n-1)}2\alpha+n\xi\). Then \(f(n+h)-f(n)=hn\alpha+\mathrm{const}(h)\), so
\[
\Big|\sum_{n=0}^{M'-1}e(f(n))\Big|^2\le M'+2\sum_{h=1}^{M'-1}\Big|\sum_{n=0}^{M'-1-h}e(hn\alpha)\Big|\le M'+2\sum_{h=1}^{M'-1}\frac1{2\|h\alpha\|} .
\]
Put \(d=\frac{c_\alpha}{M\log^2(M+1)}\). By (D) the points \(h\alpha\) mod 1, \(1\le h<M\), have distance at least \(d\) from 0 and from each other. So for every integer \(j\ge1\) at most two of them satisfy \(jd\le\|h\alpha\|<(j+1)d\). Hence \(\sum_{h<M}\frac1{2\|h\alpha\|}\le\sum_{j=1}^{M}\frac{1}{jd}\le\frac{1+\log M}d\). \(\square\)

A shift \(n\to n+m\) only changes \(\xi\) and a constant phase. So \(W(M)\) bounds the sums over all intervals of length \(\le M\).

## 2. A rotating frame

Let \(z=E+it\), \(|E|\le2-\frac\delta2\), \(0\le t\le1\). Write \(z=2\cos\theta\), \(\theta=\theta_0-i\varsigma\), \(\theta_0\in(0,\pi)\), \(\varsigma\ge0\):
\[
E=2\cos\theta_0\cosh\varsigma,\qquad t=2\sin\theta_0\sinh\varsigma .
\]
The free transfer matrix has the eigenvalues \(e^{\pm i\theta}\), \(|e^{\pm i\theta}|=e^{\pm\varsigma}\), so \(L_0(z)=\varsigma\). We have \(4|\sin\theta|^2=|2-z||2+z|\ge\delta\). Also \(|\cos\theta_0|\le\frac{|E|}2\le1-\frac\delta4\), hence \(\sin\theta_0\ge\frac{\sqrt\delta}2\), and
\[
0.48\,t\le\varsigma\le\frac t{\sqrt\delta}\qquad(0\le t\le1), \tag{2.1}
\]
because \(\varsigma\ge\operatorname{arsinh}\frac t2\ge t\operatorname{arsinh}\frac12\) and \(\varsigma\le\sinh\varsigma\).

Let \(\psi(n+1)+\psi(n-1)+V(n)\psi(n)=z\psi(n)\). Define \(a_n,b_n\) by \(\psi(n)=a_n+b_n\), \(\psi(n-1)=e^{-i\theta}a_n+e^{i\theta}b_n\). A short calculation gives, with \(v_n=\dfrac{V(n)}{2\sin\theta}\),
\[
a_{n+1}=e^{i\theta}\big(a_n+iv_n(a_n+b_n)\big),\qquad b_{n+1}=e^{-i\theta}\big(b_n-iv_n(a_n+b_n)\big).
\]
[Check: \(a_{n+1}+b_{n+1}=e^{i\theta}a_n+e^{-i\theta}b_n+iv_n(e^{i\theta}-e^{-i\theta})(a_n+b_n)=(z-V(n))\psi(n)-\psi(n-1)\), and \(e^{-i\theta}a_{n+1}+e^{i\theta}b_{n+1}=a_n+b_n\).] For \(A_n=e^{-i\theta n}a_n\), \(B_n=e^{i\theta n}b_n\) and \(X_n=(A_n,B_n)^T\) this is
\[
X_{n+1}=(1+U_n)X_n,\qquad U_n=iv_n\begin{pmatrix}1&e^{-2i\theta n}\\-e^{2i\theta n}&-1\end{pmatrix}. \tag{2.2}
\]
For \(0\le m<n\) put \(\Pi_{m,n}=(1+U_{n-1})\cdots(1+U_m)\), \(S_{m,n}=\sum_{m\le i<n}U_i\) and \(\mathbb S_{m,n}=\sum_{m\le i<j<n}U_jU_i\).

**Lemma 2.** Let \(1\le N\le3\lambda^{-2}\), and \(N\le\frac2t+1\) if \(t>0\). For \(M\ge1\) put \(\kappa_M=\lambda M^{1/2}\Lambda^2\). There are \(C_1\ge1\) and \(c_1>0\), depending only on \(c_\alpha\) and \(\delta\), such that for \(0<\lambda\le e^{-1}\), all \((x,y)\) and all \(0\le m<n\le N\), \(M=n-m\):
\[
\|S_{m,n}\|\le C_1\kappa_M,\qquad\|\mathbb S_{m,n}\|\le C_1\kappa_M^2,\qquad
\|\Pi_{m,n}-1-S_{m,n}-\mathbb S_{m,n}\|\le C_1\kappa_M^3\ \text{ if }\kappa_M\le c_1 .
\]

*Proof.* (i) The entries of \(S_{m,n}\) are \(\frac{\pm i}{2\sin\theta}\sum_iV(i)w(i)\) with \(w(i)\in\{1,e^{\pm2i\theta i}\}\), and \(e^{\pm2i\theta i}=e^{\pm2i\theta_0i}e^{\pm2\varsigma i}\). Here \(V(i)=\frac\lambda2(e(\varphi_i)+e(-\varphi_i))\), \(\varphi_i=y+ix+\frac{i(i-1)}2\alpha\). The factor \(e^{\pm2\varsigma i}\) is monotone in \(i\) and lies between two positive constants for \(0\le i\le N\), by (2.1) and \(\varsigma N\le C\). Partial summation and Lemma 1 give \(\|S_{m,n}\|\le C\lambda W(M)\le C'\lambda M^{1/2}\Lambda^{3/2}\), because \(\log(M+2)\le C\Lambda\) for \(M\le3\lambda^{-2}\).

(ii) For \(m<k<n\)
\[
\mathbb S_{m,n}=\mathbb S_{m,k}+\mathbb S_{k,n}+S_{k,n}S_{m,k}. \tag{2.3}
\]
Let \(T(M)\) be the supremum of \(\|\mathbb S_{m,n}\|\) over all windows of length \(M\) in \([0,N]\) and over \((x,y)\). Then \(T(1)=0\). With \(k-m=\lfloor M/2\rfloor\), (i) and \(\sqrt{ab}\le\frac{a+b}2\) we get \(T(M)\le T(\lfloor\frac M2\rfloor)+T(\lceil\frac M2\rceil)+\frac b2M\), \(b=C\lambda^2\Lambda^3\). By induction \(T(M)\le\frac b2M\lceil\log_2M\rceil\le C\lambda^2M\Lambda^4\).

(iii) Let \(D_{m,n}=\Pi_{m,n}-1-S_{m,n}-\mathbb S_{m,n}\). For \(M=1\) it is 0. Let \(M\ge2\), \(k\) as before, write \({}'\) for \((m,k)\) and \({}''\) for \((k,n)\). Multiplying out \(\Pi_{m,n}=\Pi''\Pi'\) and using (2.3),
\[
D_{m,n}=D'+D''+\big(S''\mathbb S'+\mathbb S''S'+\mathbb S''\mathbb S'\big)+D''(S'+\mathbb S'+D')+(S''+\mathbb S'')D'.
\]
Let \(C\) be the constant of (i), (ii), \(\kappa=\kappa_M\le1\), and suppose \(\|D'\|\le K\kappa_{k-m}^3\), \(\|D''\|\le K\kappa_{n-k}^3\). Then
\[
\|D_{m,n}\|\le\kappa^3\Big(K\big(\rho^{3/2}+(1-\rho)^{3/2}\big)+3C^2+4CK\kappa+K^2\kappa^3\Big),\qquad\rho=\tfrac{\lfloor M/2\rfloor}M\in[\tfrac13,\tfrac12].
\]
The function \(\rho^{3/2}+(1-\rho)^{3/2}\) is at most \(0.737\) on \([\frac13,\frac12]\). With \(K=30C^2\) and \(\kappa\le c_1\), \(c_1\) so small that \(4Cc_1+Kc_1^3\le0.1\), the bracket is at most \(0.94K\). \(\square\)

**Proof of part 2 of Theorem C.** Let \(t=0\), \(N=\lfloor c\lambda^{-2}\Lambda^{-4}\rfloor\) with a small \(c=c(c_\alpha,\delta)\). Then \(\kappa_N\le\sqrt c\) and \(\|\Pi_{0,N}\|\le2\) for all \((x,y)\). In the coordinates \((a,b)\) the transfer matrix over \(N\) steps is \(\operatorname{diag}(e^{i\theta N},e^{-i\theta N})\Pi_{0,N}\) with real \(\theta\). So its norm is at most 2 for all \((x,y)\), and \(L(E)\le\frac{\log2}N\le C\lambda^2\Lambda^4\). (The change from \((\psi(n),\psi(n-1))\) to \((a_n,b_n)\) does not depend on \(n\) and is invertible.) \(\square\)

## 3. Complex energies: proof of part 4

Let \(C_2\lambda^2\Lambda^4\le t\le1\), \(N=\lceil\frac1t\rceil\), \(\kappa=\kappa_N\). Then \(\kappa\le\sqrt{2/C_2}\) is as small as we like, if \(C_2\) is large, and Lemma 2 applies (\(N\le\frac2t\le2\lambda^{-2}\)). Write \(\Pi=\Pi_{0,N}(x,y)\), \(S=S_{0,N}\), \(\mathbb S=\mathbb S_{0,N}\), and let \(\tau\) be the \(N\)-th power of the map \((x,y)\mapsto(x+\alpha,y+x)\). It preserves the measure and \(V_{\tau(x,y)}(n)=V_{x,y}(n+N)\).

**Invariant direction.** In the coordinates \((a,b)\) the transfer matrix over \(N\) steps is \(T=\operatorname{diag}(e^{i\theta N},e^{-i\theta N})\Pi\). On \(r=b/a\) it acts by
\[
g_{x,y}(r)=e^{-2i\theta N}\frac{\Pi_{21}+\Pi_{22}r}{\Pi_{11}+\Pi_{12}r},\qquad|e^{-2i\theta N}|=e^{-2\varsigma N}\le e^{-0.96}<0.39 ,
\]
by (2.1). By Lemma 2 all entries of \(\Pi-1\) are \(O(\kappa)\). So for small \(\kappa\) and a suitable constant \(C_3\) the map \(g_{x,y}\) sends the disk \(\{|r|\le C_3\kappa\}\) into itself, and its derivative there, \(e^{-2i\theta N}\det\Pi\,(\Pi_{11}+\Pi_{12}r)^{-2}\), is at most \(0.4\) in modulus. By Banach's fixed point theorem in the space of continuous functions there is a unique continuous \(R:\mathbb T^2\to\{|r|\le C_3\kappa\}\) with \(R(\tau p)=g_p(R(p))\), \(p=(x,y)\). Then \(T(p)(1,R(p))^T=e^{i\theta N}(\Pi_{11}+\Pi_{12}R)(p)\,(1,R(\tau p))^T\).

The vector \((1,R)\) grows with the exponent \(L(z)\): take a second vector \((1,r)\) in the disk. The points \(r_j\) of its orbit satisfy \(|r_j-R(\tau^jp)|\le2C_3\kappa\,0.4^j\), so the two growth factors over \(k\) blocks differ by a factor that is bounded above and below uniformly in \(k\) and \(p\). For every \(p\) there is such an \(r\) with \(|r-R(p)|\ge C_3\kappa\), and then the two vectors form a basis of \(\mathbb C^2\) with constants that do not depend on \(p\). So \(\|T(\tau^{k-1}p)\cdots T(p)\|\) is comparable to the growth of \((1,R(p))\), with constants that do not depend on \(k\) and \(p\). Hence
\[
N L(z)=N\varsigma+\int_{\mathbb T^2}\log|\Pi_{11}+\Pi_{12}R|\,dxdy . \tag{3.1}
\]

**Second order.** From Lemma 2 and \(R=O(\kappa)\): \(R(\tau p)=e^{-2i\theta N}\big(R(p)+S_{21}(p)\big)+O(\kappa^2)\). We iterate this backwards. Since \(|e^{-2i\theta N}|<0.39\), \(R=R^{(1)}+O(\kappa^2)\) with
\[
R^{(1)}(p)=\sum_{j\ge1}e^{-2i\theta Nj}S_{21}(\tau^{-j}p)=-i\sum_{m<0}v_m\,e^{2i\theta m},\qquad R^{(1)}=O(\kappa).
\]
The last series converges absolutely (\(|e^{2i\theta m}|=e^{-2\varsigma|m|}\)). So \(\Pi_{11}+\Pi_{12}R=1+\zeta\), \(\zeta=S_{11}+\mathbb S_{11}+S_{12}R^{(1)}+O(\kappa^3)\), and
\[
\log|\Pi_{11}+\Pi_{12}R|=\operatorname{Re}\Big(S_{11}+\mathbb S_{11}+S_{12}R^{(1)}-\tfrac12S_{11}^2\Big)+O(\kappa^3).
\]

**Mean values.** Let \(\langle\cdot\rangle\) be the integral over \((x,y)\). Then \(\langle V(n)\rangle=0\) and
\[
\langle V(n)V(m)\rangle=\tfrac{\lambda^2}2\langle\cos2\pi(\varphi_n-\varphi_m)+\cos2\pi(\varphi_n+\varphi_m)\rangle=\tfrac{\lambda^2}2\,\mathbf 1_{n=m}, \tag{3.2}
\]
since \(\varphi_n+\varphi_m\) contains \(2y\) and \(\varphi_n-\varphi_m\) contains \((n-m)x\). Therefore \(\langle S_{11}\rangle=0\); \(\langle\mathbb S_{11}\rangle=0\) (pairs \(i<j\)); \(\langle S_{12}R^{(1)}\rangle=0\) (pairs \(m<0\le n\)); and
\[
-\tfrac12\langle S_{11}^2\rangle=\tfrac12\Big\langle\Big(\sum_{n<N}v_n\Big)^2\Big\rangle=\frac{N\lambda^2}{16\sin^2\theta}=\frac{N\lambda^2}{4(4-z^2)} .
\]
With (3.1) and \(\kappa^3/N\le C\lambda^3\Lambda^6N^{1/2}\le C\lambda^3\Lambda^6t^{-1/2}\),
\[
\Big|L(z)-\varsigma-\operatorname{Re}\frac{\lambda^2}{4(4-z^2)}\Big|\le C\lambda^3\Lambda^6t^{-1/2}.
\]
Finally \(|(4-z^2)^{-1}-(4-E^2)^{-1}|\le C_\delta t\). This is part 4. \(\square\)

*Remark.* For a fixed \(t>0\) and \(\lambda\to0\) the formula holds for every irrational \(\alpha\), with the trivial bound in place of Lemma 1. This is ordinary perturbation theory and contains little information. The point is the scale \(t\approx\lambda^2\) up to logarithms, which is the scale of \(L_*\) itself. There the condition (D) and the quadratic phase are used. For \(V(n)=\lambda\cos2\pi(n\alpha+x)\) the sums \(S_{12}\) are of size \(\lambda N\) for energies with \(2\theta\approx\pm2\pi\alpha\), and the argument fails there.

## 4. Real energies: proof of parts 1 and 3

**The Poisson formula.** The skew-shift with irrational \(\alpha\) is ergodic. Let \(N_\lambda\) be the integrated density of states. The Thouless formula \(L(z)=\int\log|z-u|\,dN_\lambda(u)\) holds for all \(z\in\mathbb C\) (Avron–Simon; Craig–Simon). Let \(P_t(s)=\frac1\pi\frac t{s^2+t^2}\). Since \(P_t*\log|\cdot-u|(E)=\log|E+it-u|\), Fubini gives \(L(E+it)=(P_t*L)(E)\), and the same for \(L_0\).

**Energies near and outside \(\pm2\).** Claim: for \(0<\lambda\le e^{-1}\)
\[
L(E')\le9\sqrt\lambda\ \text{ for }|E'|\le2+\lambda,\qquad|L(E')-L_0(E')|\le9\sqrt\lambda\ \text{ for }|E'|\ge2 . \tag{4.1}
\]
Let \(|E_0|\le2\) and \(|E'-E_0|\le\lambda\). The matrix \(\begin{pmatrix}E_0&-1\\1&0\end{pmatrix}\) has eigenvalues of modulus 1 and norm at most 3. By Schur's theorem it is unitarily equivalent to an upper triangular matrix with diagonal entries of modulus 1 and an off-diagonal entry \(w\), \(|w|\le3\). The transfer matrix at \(E'\) differs from it by at most \(2\lambda\) in norm. After conjugation with \(\operatorname{diag}(1,s)\), \(0<s\le1\), the norm is at most \(1+3s+2\lambda(2+\frac1s)\). With \(s=\sqrt\lambda\) this is at most \(1+9\sqrt\lambda\), and \(L(E')\le\log(1+9\sqrt\lambda)\). This proves the first inequality. For \(2\le|E'|\le2+\lambda\) also \(0\le L_0(E')=\operatorname{arcosh}\frac{|E'|}2\le\sqrt{|E'|-2}\le\sqrt\lambda\), and the second follows there. For \(E'\ge2+\lambda\) we use \(\|V\|\le\lambda\): \(N_0(\cdot-\lambda)\le N_\lambda\le N_0(\cdot+\lambda)\). As \(u\mapsto\log(E'-u)\) is decreasing on the support, \(L_0(E'-\lambda)\le L(E')\le L_0(E'+\lambda)\). Since \(L_0'(s)=(s^2-4)^{-1/2}\le\frac12(s-2)^{-1/2}\), both differences to \(L_0(E')\) are at most \(\sqrt\lambda\). The case \(E'<0\) is the same, because \(L(-E)=L(E)\) (replace \(\psi(n)\) by \((-1)^n\psi(n)\) and \(y\) by \(y+\frac12\)).

**The part inside \([-2,2]\).** Let \(f=L\cdot\mathbf 1_{[-2,2]}\ge0\). Since \(L_0=0\) on \([-2,2]\) and \(\int_{|E'|>2}P_t(E-E')\,dE'\le\frac{4t}{\pi\delta}\) for \(|E|\le2-\frac\delta2\), (4.1) and part 4 give
\[
|(P_t*f)(E)-L_*(E)|\le C\big(\lambda^3\Lambda^6t^{-1/2}+\sqrt\lambda\,t\big),\qquad|E|\le2-\tfrac\delta2,\ C\lambda^2\Lambda^4\le t\le1 .
\]
We now fix \(t=\lambda^2\Lambda^{13}\). For small \(\lambda\)
\[
|(P_t*f)(E)-L_*(E)|\le C\lambda^2\Lambda^{-1/2}\quad(|E|\le2-\tfrac\delta2). \tag{4.2}
\]
Since \(f\ge0\) and \(P_t(s)\ge\frac1{2\pi t}\) for \(|s|\le t\), (4.2) implies
\[
\int_{|E'-E|\le t}f(E')\,dE'\le2\pi t\,(P_t*f)(E)\le C\lambda^2t\quad(|E|\le2-\tfrac\delta2). \tag{4.3}
\]

**The average.** Let \(I\subset[-2+\delta,2-\delta]\) be an interval, \(|I|\ge\lambda^2\Lambda^{15}=t\Lambda^2\). Then \(\int_IP_t*f=\int f\,(P_t*\mathbf 1_I)\), and
\[
|P_t*\mathbf 1_I-\mathbf 1_I|(E')\le\min\Big(1,\frac t{d(E')}\Big),\qquad d(E')=\operatorname{dist}(E',\partial I).
\]
We split \(\int f\,|P_t*\mathbf 1_I-\mathbf 1_I|\). The part with \(|E'|\le2-\frac\delta2\) is covered by intervals of length \(2t\) at distance about \(jt\) from the two end points, \(0\le j\le4/t\). By (4.3) it is at most \(C\lambda^2t\sum_{0\le j\le4/t}\frac1{1+j}\le C\lambda^2t\Lambda\). For \(2-\frac\delta2\le|E'|\le2\) we have \((P_t*\mathbf 1_I)(E')\le\frac{4t|I|}{\pi\delta^2}\) and \(f\le9\sqrt\lambda\), so this part is at most \(C\sqrt\lambda\,t|I|\). Together with (4.2)
\[
\Big|\int_If-\int_IL_*\Big|\le C\lambda^2\Lambda^{-1/2}|I|+C\lambda^2t\Lambda+C\sqrt\lambda\,t|I|\le C'\lambda^2\Lambda^{-1/2}|I| ,
\]
because \(t\Lambda\le|I|\Lambda^{-1}\) and \(\sqrt\lambda\,t\le\lambda^2\Lambda^{-1/2}\) for small \(\lambda\). Since \(L_*\ge\frac{\lambda^2}{16}\), this is part 1.

**Part 3.** Let \(G=\{E\in I:L(E)\ge\frac12L_*(E)\}\). By parts 1 and 2, for small \(\lambda\),
\[
\tfrac34\int_IL_*\le\int_IL\le\tfrac12\int_IL_*+C\lambda^2\Lambda^4|G| ,
\]
so \(|G|\ge\frac{1}{4C\lambda^2\Lambda^4}\int_IL_*\ge\frac{|I|}{64C\Lambda^4}\). \(\square\)

## 5. Known results, what is new, what is open

- *Random potentials.* For i.i.d. potentials \(L(E)=\frac{\sigma^2}{2(4-E^2)}+o(\sigma^2)\) for fixed \(E\) in the interior of the band (outside of the special energies with other second order terms, such as \(E=0\)) is classical (Thouless; Figotin–Pastur). I use it only for the name of \(L_*\).
- *Strongly mixing dynamics.* For \(V(n)=\lambda f(T^nx)\) with an expanding map of the circle or a hyperbolic automorphism of \(\mathbb T^2\) positivity of \(L\) for small \(\lambda\) was proved by Chulaevsky and Spencer with the perturbative method of Figotin and Pastur, and Bourgain and Schlag added Hölder continuity of the density of states and localization; the energies are restricted to \([-2+\delta,-\delta]\cup[\delta,2-\delta]\). In the abstract of Chulaevsky and Spencer (Comm. Math. Phys. 168 (1995), 455–466) the range is \(g^{1/2}\le|E|\le2-g^{1/2}\) for the coupling \(g\). I quote this from J. Bourgain, E. Bourgain-Chang, J. Spectr. Theory 5 (2015), 1–15 (arXiv:1312.6164; Summary and Remark 1 read) and from the abstracts of the two originals. For these potentials the interval \([-2+\delta,2-\delta]\) is contained in the spectrum for small \(\lambda\) (Bourgain and Schlag, Comm. Math. Phys. 215 (2000), 143–175, abstract). For the skew-shift this is not known. See also C. Sadel, H. Schulz-Baldes, Adv. Theor. Math. Phys. 12 (2008), 1377–1399 (small coupling, strongly mixing potentials, all energies), and M. Shamis, T. Spencer, Comm. Math. Phys. 338 (2015), 705–720 (skew-shift at large coupling: lower bounds for \(L\) outside a small set of energies from the Thouless formula). As far as I understand, these methods use the strong mixing of the dynamics. The skew-shift is not mixing, and its potential is not close to white noise in the sense of higher correlations: the mean of \(V(n_1)V(n_2)V(n_3)V(n_4)\) with \(n_1+n_2=n_3+n_4\) contains the oscillating term \(\frac{\lambda^4}8\cos(2\pi\alpha(n_3n_4-n_1n_2))\), also when \(\{n_1,n_2\}\ne\{n_3,n_4\}\). Theorem C uses only the two-point function (3.2), whose form is exact, and the bound of Lemma 1.
- *Physics.* M. Griniasty and S. Fishman, Phys. Rev. Lett. 60 (1988), 1334–1337, study \(V_n=\lambda\cos(\pi\alpha|n|^\nu)\) for small \(\lambda\) and generic \(\alpha\) and \(\nu\) in second order perturbation theory and by computation. For \(\nu\ge2\), so also for the skew-shift \(\nu=2\), they conclude that the localization length is that of the random model, that is \(L=\frac{\lambda^2}{16\sin^2\theta}=L_*(E)\) for \(E=2\cos\theta\). Their reason is the pair correlation of the potential, which is that of white noise, as in (3.2). The argument is not rigorous. Theorem C proves this formula in the mean over the energy. At single energies it is doubtful (see the remark at the end of this section and Section 6). Bourgain refers to the work of Fishman and coauthors for the conjecture of localization at small coupling (Discrete Contin. Dyn. Syst. 10 (2004), p. 80; he cites N. Brenner, S. Fishman, Nonlinearity 5 (1992), 211–235).
- *Skew-shift.* R. Han, M. Lemm, W. Schlag, J. Spectr. Theory 10 (2020), arXiv:1807.00233 (refereed; Introduction and Section 2.1 read). They conjecture \(L(E)>0\) for all \(\lambda>0\), \(E\in\mathbb R\) (Conjecture 1.1), and write: "The Figotin-Pastur asymptotics are expected to hold if Conjecture 1.1 is true." They study the coefficients of \(\lambda^2\) and \(\lambda^4\) of \(\mathbb E\operatorname{Tr}M_n^*M_n\) at \(E=0\). They prove no statement on \(L\) itself for small \(\lambda\). Theorem C is a rigorous form of the asymptotics in the mean over energies.
- *Other results for small \(\lambda\)* are listed in `RELATION-2-edges.md` (Bourgain 2000 and 2002, Krüger 2011, C. Wang 2026, Theorem A of `CONSTRUCTOR-2-edges.md`). All of them have special frequencies or special couplings. Theorem C holds for almost every \(\alpha\) and *every* small \(\lambda\), but it is only a statement on averages.
- *Search.* arXiv, 22 December 2026, abstracts with: "skew-shift" and "small coupling"; "skew-shift" and "averaged"; "Lyapunov exponent" and "small coupling" and "deterministic"; "Lyapunov exponent" and "averaged" and "quasi-periodic"; "Figotin-Pastur"; "kinetic limit" and "quasi-periodic"; "theta sums" and "Schrodinger". No result of this kind was found. The value \(L_*\) was predicted in 1988 (see above). As far as I know the proof of Theorem C, the short windows and the upper bound in part 2 are new. For windows of fixed length part 1 is ordinary perturbation theory (AUDIT-3-average.md, Section 6). The method is elementary: Weyl's inequality, the second order expansion of a product with the relation (2.3) (as in the theory of rough paths), the Thouless formula. An expert may consider it as an exercise once the question is asked. I do not claim more.
- *Textbook facts that are used without a page reference:* Khinchin's theorem (convergence part, Borel–Cantelli), Thouless formula for ergodic operators, Schur's triangular form.
- *Open:* \(L>0\) on a part of the spectrum in \((-2,2)\) for every small \(\lambda\). Two ways to get it from Theorem C: (i) show that the gaps in some window have total length \(<|I|/(C\Lambda^4)\); (ii) show that the density of states \(dN\) has no concentration below the scale \(t=\lambda^2\Lambda^{13}\). Since \(\int_I(L(E+it)-L(E))\,dN(E)=\pi\int_0^t\int_I(P_s*dN)(E)\,dN(E)\,ds\) and \(L_0(E+it)\approx\pi t\rho_0(E)\) (\(\rho_0\) the free density of states), a bound of the right side by \(\pi t\int_I\rho_0^2\,dE+\frac12\int_IL_*\rho_0\,dE\), together with part 4 and \(dN\approx\rho_0\,dE\) at scales above \(t\), would give \(\int_IL\,dN>0\), hence \(L>0\) at points of \(\Sigma\cap I\). This needs a sharp form of a Wegner estimate at scale \(t\), which I do not have.

**Remark (why an average; not used, and no consequence for \(L\) is proved).** At a real energy the leading order of \(L\) is governed by the sums of \(V(n)e^{\pm2i\theta n}\) over about \(\lambda^{-2}\) steps. Up to phases these are quadratic Weyl sums \(S_N(x)=\sum_{n<N}e(nx+\frac{n(n-1)}2\alpha)\) with random \(x\). Their second moment is \(N\), as for white noise. The fourth moment is
\[
\int_0^1|S_N(x)|^4dx=\sum_{n_1+n_2=n_3+n_4}e\big(\alpha(n_3n_4-n_1n_2)\big)=N^2+\sum_{0<|a|<N}\Big(\frac{\sin\pi(N-|a|)a\alpha}{\sin\pi a\alpha}\Big)^2 ;
\]
put \(n_3=n_1+a\), \(n_4=n_1+b\), so \(n_2=n_1+a+b\), the phase is \(\alpha ab\), and the number of \(n_1\) is \((N-|a|-|b|)_+\). For Gaussian noise the value would be \(2N^2\). For almost every \(\alpha\) (every \(\alpha\) with unbounded partial quotients) \(N^{-2}\int|S_N|^4\) does not converge to 2. Indeed, let \(N=q_k\) and \(a_{k+1}\to\infty\) along a subsequence. For \(0<a<q_k\) we have \(\|a\alpha\|\ge(1-\frac1{a_{k+1}})\|\frac{ap_k}{q_k}\|\), and \(\sum_{0<a<q}\sin^{-2}(\pi ap/q)=\frac{q^2-1}3\). So the value is at most \(\frac53+o(1)\) along this subsequence. For the golden mean (floating point) it stays between \(1.38\) and \(1.52\) for all tested \(N\) between \(10^3\) and \(4\cdot10^5\), and it is nearly periodic in \(\log N\); for \(\sqrt2-1\) between \(1.29\) and \(1.63\). So on the scale \(\lambda^{-2}\) the potential is not close to Brownian motion. For random \(\alpha\) the limit process of quadratic Weyl sums is known to differ from Brownian motion (Cellarosi and Marklof, quoted in Appendix B of Han, Lemm and Schlag; I did not read the original). This is a reason to doubt that \(L(E)=(1+o(1))L_*(E)\) holds at single energies, although Han, Lemm and Schlag write that these asymptotics are expected. It is only a heuristic argument, together with the numbers in Section 6.

## 6. Sanity check (floating point, no proof)

*Part 4*, \(E=0.5\), \(\alpha=\frac{\sqrt5-1}2\), \(4\cdot10^7\) steps, \(\lambda=0.03\): \((L(E+it)-L_0(E+it))/\lambda^2=0.06784,\ 0.06670,\ 0.06658\) for \(t=4\lambda^2,16\lambda^2,64\lambda^2\). The formula gives \(\operatorname{Re}\frac1{4(4-z^2)}=0.06667,0.06666,0.06659\). For \(t=\lambda^2\) and \(t=\lambda^2/4\) the quotient to the formula is \(1.09\) and \(1.20\).

*Part 1*, 60 random energies per window, \(4\cdot10^6\) steps, mean of \(L\) divided by the mean of \(L_*\):

| \(\alpha\) | window | \(\lambda=0.4\) | \(\lambda=0.2\) | \(\lambda=0.1\) |
|---|---|---|---|---|
| \((\sqrt5-1)/2\) | \([0.9,1.1]\) | 0.875 | 0.980 | 0.961 |
| \(\sqrt2-1\) | \([-0.6,-0.4]\) | 1.274 | 1.121 | 0.982 |

These \(\lambda\) are much too large for the theorem (for \(\lambda=0.1\) its shortest window \(\lambda^2\Lambda^{15}\) is longer than \([-2,2]\)), so the table is only an illustration. In the same runs the ratio \(L/L_*\) at single energies varies between about \(0.25\) and \(1.85\), also for \(\lambda=0.1\). This is not a finite-length effect: at \(\lambda=0.1\), \(\alpha=\frac{\sqrt5-1}2\) and fixed energies \(0.95\), \(1\), \(1.05\) the values for 8 random phases (\(4\cdot10^6\) steps) lie in \([0.82,0.88]\), \([0.89,0.96]\), \([0.81,0.88]\). So at these couplings the exponent depends strongly on the energy, and an average over energies is natural. The numbers say nothing about the limit \(\lambda\to0\).

## 7. What this does and does not settle

It settles the size of the exponent in the mean: for almost every frequency \(\alpha\) and every coupling \(0<\lambda\le\lambda_0(\alpha,\delta)\) the average of \(L\) over every energy window of length \(\lambda^2\log^{15}\frac1\lambda\) in the interior of \([-2,2]\) is \((1+o(1))\) times the random value. It shows that \(L>0\) on many energies in every such window, and gives the dichotomy "positive exponent on a part of the spectrum, or gaps of total proportion at least \(\log^{-4}\frac1\lambda\) in every window".

It does not settle the question of P185: it does not exclude that all energies with \(L>0\) in \((-2,2)\) lie in gaps, and it says nothing on localization. The sheet stays OPEN.

## 8. Corrections after the audit (22 December 2026, 19:26 UTC)

`AUDIT-3-average.md`: valid with minor fixes. Entered: F1 (credit for the value: Griniasty and Fishman 1988; "new" restricted to the proof, the short windows and the upper bound), F2 and F3 (sources), F4 (range of \(\lambda\)), F5 (0.25 in place of 0.27), F6 (status; the line on confidence is deleted). The example \(\alpha=0\) of Section 8 of the audit is added in Section 0. The theorem and Sections 1 to 4 (the proof) are unchanged. The proof is written up again in the second P185 paper (`papers/p185-lyapunov-exponent-skew-shift-bulk.tex`, Section 7), together with a corollary on the density of states at small scales whose statement comes from the auditor (Section 10, O1).
