
## 3. The functional \(\mathcal Q\)

This section is about one complex variable only. Let \(n\ge0\), let \(\zeta_1,\dots,\zeta_n\in\bar D_2\) (repetitions allowed), let \(H\ge\max(1,n)\), let \(h\) be holomorphic in \(D_{3/2}\) with \(|h|+|h'|\le H\), and put
\[
W(z)=\sum_{j=1}^n\frac1{z-\zeta_j}+h(z),\qquad D^*=D_{3/2}\setminus\{\zeta_1,\dots,\zeta_n\}.
\]
For \(z\in D^*\) put \(a_j=1/(z-\zeta_j)\) and
\[
A_0=\sum_j|a_j|,\quad A_1=A_0+H,\quad S_0=\sum_j|a_j|^2,\quad S=S_0+H,\quad T=\sum_{j,k}|a_j-a_k|\,|a_j|\,|a_k|,
\]
\[
\mathcal Q=\frac{T+HS_0}{A_1}+H .
\]
We have \(W=\sum a_j+h\) and \(W'=-\sum a_j^2+h'\), so
\[
|W|\le A_1,\qquad|W'|\le S,\qquad S_0\le A_0^2 . \tag{3.1}
\]
Since \(a_j-a_k=(\zeta_j-\zeta_k)a_ja_k\), also
\[
T=\sum_{j,k}|\zeta_j-\zeta_k|\,|a_j|^2|a_k|^2 . \tag{3.2}
\]

**Lemma 4 (integral bound).** \(\displaystyle\int_{D_{3/2}}\mathcal Q\,dA\le C\big(n\log(n+H)+H\big)\le C'\big(n\log(2+n)+H\big).\)

*Proof.* Fix \(j\), put \(c=\zeta_j\), and for \(\rho>0\) define
\[
M(\rho)=\sum_k\min\Big(1,\frac\rho{|c-\zeta_k|}\Big)+H\rho,\qquad R(\rho)=\sum_{|c-\zeta_k|>\rho}\frac\rho{|c-\zeta_k|}+H\rho,\qquad B(\rho)=\sum_{|c-\zeta_k|\le\rho}\frac{|c-\zeta_k|}\rho
\]
(the terms with \(\zeta_k=c\) count \(1\) in \(M\) and \(0\) in \(B\)). Put \(\mathcal E_j(\rho)=\big(B(\rho)+R(\rho)\big)/M(\rho)\).

*Step 1: \(\int_0^{7/2}\mathcal E_j(\rho)\frac{d\rho}\rho\le2\log(n+4H)\).* The function \(M\) is continuous and piecewise \(C^1\), and \(\rho M'(\rho)=R(\rho)\) except at finitely many \(\rho\). So
\[
\int_0^{7/2}\frac RM\frac{d\rho}\rho=\int_0^{7/2}\frac{M'}M\,d\rho=\log\frac{M(7/2)}{M(0+)}\le\log(n+4H),
\]
because \(M(0+)=\#\{k:\zeta_k=c\}\ge1\). The function \(m_*(\rho)=\sum_{|c-\zeta_k|\le\rho}\big(1-\frac{|c-\zeta_k|}\rho\big)\) is also continuous and piecewise \(C^1\), \(\rho m_*'(\rho)=B(\rho)\), and \(1\le m_*\le M\), \(m_*\le n\). So
\[
\int_0^{7/2}\frac BM\frac{d\rho}\rho\le\int_0^{7/2}\frac{m_*'}{m_*}\,d\rho\le\log n .
\]

*Step 2: pointwise bound.* Let \(z\in D^*\) and \(\rho=|z-\zeta_j|<\frac72\). Let \(k\) be such that \(|a_k|\le|a_j|\), i.e. \(|z-\zeta_k|\ge\rho\). Then \(|z-\zeta_k|\ge|c-\zeta_k|-\rho\) too, so \(|z-\zeta_k|\ge\frac12\max(\rho,|c-\zeta_k|)\), and
\[
\sum_{k:|a_k|\le|a_j|}|\zeta_j-\zeta_k||a_k|^2\le4\sum_k\frac{|c-\zeta_k|}{\max(\rho,|c-\zeta_k|)^2}\le\frac4\rho\big(B(\rho)+R(\rho)\big).
\]
For all \(k\), \(|z-\zeta_k|\le\rho+|c-\zeta_k|\le2\max(\rho,|c-\zeta_k|)\), so \(A_1\ge\frac1{2\rho}M(\rho)\). Also \(H\le R(\rho)/\rho\). Hence
\[
\frac1{A_1}\Big(2\sum_{k:|a_k|\le|a_j|}|\zeta_j-\zeta_k||a_k|^2+H\Big)\le\frac{2\rho}{M(\rho)}\cdot\frac{8(B+R)+R}{\rho}\le18\,\mathcal E_j(\rho).
\]
By the symmetry of (3.2), \(T\le2\sum_j|a_j|^2\sum_{k:|a_k|\le|a_j|}|\zeta_j-\zeta_k||a_k|^2\). So
\[
\mathcal Q(z)\le18\sum_{j=1}^n\frac{\mathcal E_j(|z-\zeta_j|)}{|z-\zeta_j|^2}+H .
\]

*Step 3.* Integrate in polar coordinates about each \(\zeta_j\):
\[
\int_{D_{3/2}}\mathcal Q\,dA\le18\sum_{j=1}^n2\pi\int_0^{7/2}\mathcal E_j(\rho)\frac{d\rho}\rho+\tfrac94\pi H\le72\pi\,n\log(n+4H)+\tfrac94\pi H .
\]
If \(n\le\sqrt H\), then \(n\log(n+4H)\le\sqrt H\log(5H)\le CH\). If \(n>\sqrt H\), then \(\log(n+4H)\le\log(5n^2)\le C\log(2+n)\). ∎

*Remark.* The number of scales that carry critical points does not enter, only \(\log M(7/2)-\log M(0+)\). This is the "telescoping lemma" of the notes as an identity.

For \(z\in D^*\) with \(W(z)\ne0\) let \(Y=1/W\), so \(Y'=-W'/W^2\). Fix \(\delta=\frac1{100}\).

**Lemma 5 (pointwise dichotomy).** Let \(z\in D^*\).

(a) If \(\mathcal Q(z)<\delta S_0(z)\), then \(|W|\ge\frac12A_1\), \(|W|^2\ge\frac34S\) and \(\operatorname{Re}Y'>0\) at \(z\).

(b) If \(W(z)\ne0\), then \(|W|^2\,|\operatorname{Im}Y'|\le101\,\mathcal Q\) at \(z\).

*Proof.* (a) The hypothesis implies \(n\geq1\) and, by the definition of \(\mathcal Q\),
\[
H<\delta S_0,\qquad H<\delta A_1,\qquad T<\delta S_0A_1 .
\]
So \(A_1<A_0/(1-\delta)\) and \(T<2\delta S_0A_0\). Since \(T=\sum_k|a_k|\big(\sum_j|a_j||a_j-a_k|\big)\), there is an index \(k\) such that \(a:=a_k\) satisfies
\[
\sum_j|a_j||a_j-a|\le\frac T{A_0}<2\delta S_0 . \tag{3.3}
\]
Hence \(S_0\le\sum_j|a_j|(|a|+|a_j-a|)\le A_0|a|+2\delta S_0\), so \(A_0|a|\ge(1-2\delta)S_0\).

Put \(e=a/|a|\), \(e_j=a_j/|a_j|\). Then \(|e_j-e|\le2|a_j-a|/|a|\) and \(|e_j-e|\le2|a_j-a|/|a_j|\). With (3.3),
\[
\sum_j|a_j||e_j-e|\le\frac{4\delta S_0}{|a|}\le\frac{4\delta}{1-2\delta}A_0\le5\delta A_0,\qquad
\sum_j|a_j|^2|e_j^2-e^2|\le4\sum_j|a_j||a_j-a|\le8\delta S_0 .
\]
As \(|h|\le H<\delta A_1\le2\delta A_0\) and \(|h'|\le H<\delta S_0\), we get
\[
W=A_0e(1+\eta_1),\ |\eta_1|\le7\delta,\qquad W'=-S_0e^2(1+\eta_2),\ |\eta_2|\le9\delta .
\]
So \(|W|\ge0.93A_0\ge0.93\cdot0.99A_1\), and \(|W|^2\ge0.86A_0^2\ge0.86S_0\ge\frac{0.86}{1.01}S\ge\frac34S\). Finally \(Y'=\frac{S_0}{A_0^2}\cdot\frac{1+\eta_2}{(1+\eta_1)^2}\), and the argument of the last fraction is at most \(\arcsin(0.09)+2\arcsin(0.07)<\frac\pi2\) in modulus.

(b) We have \(|W|^2|\operatorname{Im}Y'|=|\operatorname{Im}(W'\bar W^2)|/|W|^2\). If \(\mathcal Q\ge\delta S_0\), this is at most \(|W'|\le S_0+H\le(\delta^{-1}+1)\mathcal Q\). Let now \(\mathcal Q<\delta S_0\). Put \(\alpha_j=\operatorname{Re}(a_j\bar W)\). Then
\[
\operatorname{Im}\Big(\sum_ja_j^2\,\bar W^2\Big)=2\sum_j\alpha_j\operatorname{Im}(a_j\bar W)=2\sum_{j,k}\alpha_j\operatorname{Im}(a_j\bar a_k)+2\sum_j\alpha_j\operatorname{Im}(a_j\bar h).
\]
\(\operatorname{Im}(a_j\bar a_k)\) is antisymmetric in \(j,k\), so the first term equals \(\sum_{j,k}(\alpha_j-\alpha_k)\operatorname{Im}(a_j\bar a_k)\), which is at most \(|W|T\) in modulus. The second term is at most \(2|W|HS_0\). With \(|h'|\le H\) and (a),
\[
|W|^2|\operatorname{Im}Y'|\le\frac{T+2HS_0}{|W|}+H\le\frac{2(T+2HS_0)}{A_1}+H\le4\mathcal Q .\qquad∎
\]

**The good set and the bad set.** Put
\[
\mathfrak B=\{z\in D^*:\ \mathcal Q\ge\delta S_0\ \text{ and }\ |W|^2\le2S\},\qquad\mathfrak G=D^*\setminus\mathfrak B .
\]
By Lemma 5(a) and (3.1):
\[
\text{on }\mathfrak G:\quad|W|^2\ge\tfrac34S\quad\text{and}\quad1+\operatorname{Re}Y'\ge\tfrac12;\qquad\text{on }\mathfrak B:\quad|W|^2\le2S,\quad S\le101\,\mathcal Q . \tag{3.4}
\]
Indeed, at a point of \(\mathfrak G\) either \(\mathcal Q<\delta S_0\), and Lemma 5(a) applies, or \(|W|^2>2S\), and then \(|Y'|\le S/|W|^2<\frac12\). On \(\mathfrak B\), \(S=S_0+H\le\delta^{-1}\mathcal Q+\mathcal Q\).

## 4. Cells

Now we return to (S), assume \(Z\cap D_1\ne\emptyset\), and use section 3 with the \(\zeta_j\), \(h\), \(H\) of Lemma 2. So \(W=F'/F\). Put
\[
\rho(z)=\frac1{|W(z)|+\sqrt{S(z)}}\quad(z\in D^*),\qquad\rho(\zeta_j)=0 .
\]

**Lemma 6.** (a) \(\rho\) is \(2\)-Lipschitz on \(D_{3/2}\), \(\rho\le1\), and \(\rho(z)\le|z-\zeta_j|\) for all \(j\).

(b) There is an absolute \(c_1\in(0,\frac18]\) such that for all \(z\in D^*\cap D_{11/8}\) the set \(Z\cap D(z,c_1\rho(z))\) has length at most \(3c_1\rho(z)\).

(c) If \(z\in D_{5/4}\cap D^*\) and \(|z'-z|\le\frac14\rho(z)\), then \(\mathcal Q(z')\ge\frac14\mathcal Q(z)\) and \(\frac12\rho(z)\le\rho(z')\le\frac32\rho(z)\).

(d) For every measurable \(\Psi\ge0\) on \(D_{3/2}\), with \(B(z)=D(z,\tfrac14c_1\rho(z))\),
\[
\int_{Z_{reg}\cap D_{5/4}}\frac1{\rho(z)}\Big(\int_{B(z)}\Psi\,dA\Big)d\ell(z)\le C\int_{D_{3/2}}\Psi\,dA .
\]

*Proof.* (a) \(|W|\) is locally Lipschitz in \(D^*\) with constant \(|W'|\le S\). Also \(|\nabla S_0|\le2\sum_j|a_j|^3\le2S_0^{3/2}\), since \(|a_j|\le S_0^{1/2}\), so \(|\nabla\sqrt S|\le S_0^{3/2}/\sqrt S\le S\). Hence \(|\nabla(1/\rho)|\le2S\le2\rho^{-2}\) and \(|\nabla\rho|\le2\) a.e. in \(D^*\). As \(\rho\) is continuous on \(D_{3/2}\) (it tends to \(0\) at \(\zeta_j\)), it is \(2\)-Lipschitz on the convex set \(D_{3/2}\). \(\rho\le H^{-1/2}\le1\), and \(\rho(z)\le S_0^{-1/2}\le1/|a_j|\).

(b) Let \(B=D(z,c_1\rho(z))\subset D_{3/2}\). By (a), \(B\) contains no \(\zeta_j\) and \(\rho\ge\frac34\rho(z)\) on \(B\), so \(|W|\le\frac4{3\rho(z)}\) on \(B\). So \(\arg F\) has a branch on \(B\) that differs from its value at \(z\) by at most \(\frac43c_1\), and by (2.5) \(\arg g=\operatorname{Im}s+\arg F\) differs from \(\beta:=\arg g(z)\) by at most \(\frac43c_1+B_0c_1^{1/2}\le\frac12\), if \(c_1\) is small. Along every segment in \(B\) with direction \(e^{-i\beta}\) the derivative of \(w\) is \(\operatorname{Re}(ge^{-i\beta})\geq|g|\cos\frac12>0\). So each such segment contains at most one point of \(Z\). \(Z\cap B\) is a \(C^1\) curve (\(g\neq0\) on \(B\)). Its unit tangent \(\tau\) satisfies \(g\tau=\pm i|g|\), so \(\tau\) makes an angle at most \(\frac12\) with the line \(\mathbb Rie^{-i\beta}\). So the orthogonal projection of \(Z\cap B\) to this line is injective, with derivative at least \(\cos\frac12>0.87\), and its image has length at most \(2c_1\rho(z)\).

(c) For \(|z'-z|\le\frac14\rho(z)\le\frac14|z-\zeta_j|\) we have \(\frac45|a_j(z)|\le|a_j(z')|\le\frac43|a_j(z)|\). By (3.2) \(T(z')\ge(\frac45)^4T(z)\), \(S_0(z')\ge(\frac45)^2S_0(z)\), \(A_1(z')\le\frac43A_1(z)\). So \(\mathcal Q(z')\ge(\frac45)^4\frac34\mathcal Q(z)\ge\frac14\mathcal Q(z)\). The claim about \(\rho\) is (a).

(d) If \(z'\in B(z)\), then \(|\rho(z)-\rho(z')|\le\frac12c_1\rho(z)\le\frac1{16}\rho(z)\), so \(|z-z'|<c_1\rho(z')\) and \(\rho(z)\ge\frac12\rho(z')\), and \(z'\in D_{11/8}\). By Tonelli and (b) the left side is at most
\[
\int_{D_{11/8}}\Psi(z')\Big(\int_{Z\cap D(z',c_1\rho(z'))}\frac{2\,d\ell(z)}{\rho(z')}\Big)dA(z')\le6c_1\int_{D_{3/2}}\Psi\,dA .\qquad∎
\]

## 5. Proof of Theorem 3

If \(Z\cap D_1=\emptyset\) there is nothing to prove. Otherwise we are in the situation of section 4, and \(n\le H=C_0(1+N)\).

**5.1 The curvature and the angle \(\arg P\).** On \(Z_{reg}\) we have \(w=0\) and \(\nabla u=p\nabla w\), so \(g\neq0\), \(F\ne0\), \(s\) is \(C^1\) near \(Z_{reg}\), and \(\bar g/|g|\) is the unit normal. So \(|k_0|d\ell=|d\arg g|\), and with \(\arg g=\operatorname{Im}s+\arg F\)
\[
|k_0|\,d\ell\le|d\arg F|+|\nabla s|\,d\ell,\qquad|\nabla s|:=|\partial s|+|\bar\partial s| . \tag{5.1}
\]
Orient each component of \(Z_{reg}\cap D_{5/4}\) so that its unit tangent \(\tau\) satisfies \(g\tau=i|g|\). A dot denotes \(d/d\ell\). At points with \(W\neq0\) put \(P=g/W\). This is a non-zero complex number, and \(|g|/|P|=|W|\). We have
\[
\frac{d}{d\ell}\arg F=\operatorname{Im}(W\tau)=\operatorname{Im}\Big(\frac{i|g|W}g\Big)=|g|\operatorname{Re}\frac1P . \tag{5.2}
\]
From \(\dot g/g=W\tau+\dot s\) and \(\dot W/W=W'\tau/W=-Y'W\tau\),
\[
\frac{\dot P}P=(1+Y')W\tau+\dot s=\frac{i|g|}P(1+Y')+\dot s,
\]
so
\[
\frac d{d\ell}\arg P=|g|(1+\operatorname{Re}Y')\operatorname{Re}\frac1P-|g|\operatorname{Im}Y'\operatorname{Im}\frac1P+\operatorname{Im}\dot s . \tag{5.3}
\]

Define \(\mathcal A:\mathbb C\setminus\{0\}\to[-\frac\pi2,\frac\pi2]\) by \(\mathcal A(P)=\arctan\frac{\operatorname{Im}P}{|\operatorname{Re}P|}\), and \(\mathcal A(P)=\pm\frac\pi2\) if \(\operatorname{Re}P=0\), \(\pm\operatorname{Im}P>0\). As a function of \(\arg P\) it is \(1\)-Lipschitz: it is \(\arg P\) on \([-\frac\pi2,\frac\pi2]\) and \(\pi-\arg P\) on \([\frac\pi2,\frac{3\pi}2]\). So \(\mathcal A(P)\) is locally Lipschitz along \(Z_{reg}\cap\{W\ne0\}\), and where \(\operatorname{Re}P\neq0\) its derivative is \(\operatorname{sgn}(\operatorname{Re}P)\frac{d}{d\ell}\arg P\). As \(\operatorname{sgn}\operatorname{Re}P=\operatorname{sgn}\operatorname{Re}\frac1P\), (5.2) and (5.3) give
\[
\frac d{d\ell}\mathcal A(P)\ge(1+\operatorname{Re}Y')\Big|\frac d{d\ell}\arg F\Big|-|W||\operatorname{Im}Y'|-|\nabla s|\qquad\text{for a.e. }\ell . \tag{5.4}
\]
(On the set of \(\ell\) with \(\operatorname{Re}P=0\) the first term on the right is \(0\) by (5.2), and \(\frac{d}{d\ell}\mathcal A(P)=0\) at almost every point of this set, because \(\mathcal A(P)\) has an extreme value there. So (5.4) holds there too.)

**5.2 Cut-off near the zeros of \(W\).** Let \(\chi_0(x)=0\) for \(x\le\frac14\), \(\chi_0(x)=4x-1\) for \(\frac14\le x\le\frac12\), \(\chi_0(x)=1\) for \(x\ge\frac12\), and \(\chi=\chi_0(|W|^2/S)\) on \(D^*\). By (3.4), \(\{\chi<1\}\subset\mathfrak B\). On \(\{\frac14S\le|W|^2\le\frac12S\}\), by \(|W'|\le S\) and \(|\nabla S|\le2S_0^{3/2}\le2S^{3/2}\),
\[
|\nabla\chi|\le4\Big(\frac{2|W|S}S+\frac{|W|^2\,2S^{3/2}}{S^2}\Big)\le12\sqrt S,
\]
and \(\nabla\chi=0\) a.e. elsewhere. On \(\{\chi>0\}\) we have \(|W|^2>\frac14S\), so \(|Y'|\le4\).

Let \(\mathcal A^\chi=\chi\,\mathcal A(P)\) on \(Z_{reg}\cap D_{5/4}\), \(\mathcal A^\chi=0\) where \(\chi=0\). It is locally Lipschitz along \(Z_{reg}\), \(|\mathcal A^\chi|\le\frac\pi2\). (On \(\{\chi>0\}\) the derivatives of \(\mathcal A(P)\) and \(\chi\) are bounded by \(5|W|+|\nabla s|\) and \(12\sqrt S\), which are locally bounded on \(Z_{reg}\), and \(\mathcal A^\chi\to0\) at the boundary points of \(\{\chi>0\}\).)

*Claim.* For a.e. \(\ell\) along \(Z_{reg}\cap D_{5/4}\)
\[
\tfrac12\Big|\frac{d}{d\ell}\arg F\Big|\le\frac d{d\ell}\mathcal A^\chi+2|\nabla s|+\mathbf 1_{\mathfrak G}|W||\operatorname{Im}Y'|+\mathbf 1_{\mathfrak B}\frac{25}\rho . \tag{5.5}
\]
*Proof.* On \(\mathfrak G\) we have \(\chi=1\), so \(\frac{d}{d\ell}\mathcal A^\chi=\frac d{d\ell}\mathcal A(P)\) a.e., and (5.5) follows from (5.4) and \(1+\operatorname{Re}Y'\ge\frac12\). On \(\mathfrak B\) we have \(|\frac d{d\ell}\arg F|\le|W|\) and \(|\frac d{d\ell}\mathcal A^\chi|\le5|W|+|\nabla s|+\frac\pi2\cdot12\sqrt S\), and \(6|W|+6\pi\sqrt S\le25/\rho\). ∎

**5.3 Integration.** Let \(\Theta\in C_c^\infty(D_{5/4})\), \(0\le\Theta\le1\), \(\Theta=1\) on \(D_1\), \(|\nabla\Theta|\le8\). Multiply (5.5) by \(\Theta\) and use \(\Theta\frac{d}{d\ell}\mathcal A^\chi=\frac d{d\ell}(\Theta\mathcal A^\chi)-\mathcal A^\chi\dot\Theta\).

Let \(\gamma\) be a component of \(Z_{reg}\cap D_{5/4}\). If \(\gamma\) is a closed curve, then \(\int_\gamma d(\Theta\mathcal A^\chi)=0\). Otherwise \(\gamma\) is an open arc. It is a closed subset of \(D_{5/4}\setminus\mathrm{Sing}\), so each of its two ends leaves every compact subset of \(D_{5/4}\setminus\mathrm{Sing}\), and the limit set of an end is a connected subset of \(\partial D_{5/4}\cup\mathrm{Sing}\). \(\mathrm{Sing}\cap D_2\) is finite (Lemma 3), so either the end converges to a singular point, or \(\Theta\to0\) along the end. So the integral of \(d(\Theta\mathcal A^\chi)\) over compact sub-arcs that exhaust \(\gamma\) has upper limit at most \(\frac\pi2\) times the number of ends of \(\gamma\) at singular points. By Lemma 3 the total number of ends at singular points in \(D_{5/4}\) is \(\sum2k_p\le4\sum(k_p-1)\le4n\). All other terms on the right side are \(\ge0\). Summing over \(\gamma\) we get
\[
\tfrac12\int_{Z_{reg}\cap D_1}|d\arg F|\le2\pi n+13\,|Z_{reg}\cap D_{5/4}|+\int_{Z_{reg}\cap D_{5/4}}\Big(2|\nabla s|+\mathbf 1_{\mathfrak G}|W||\operatorname{Im}Y'|+\mathbf 1_{\mathfrak B}\frac{25}\rho\Big)d\ell . \tag{5.6}
\]

**5.4 Four estimates.** \(B(z)\) is the disc of Lemma 6(d). Its area is \(c\rho(z)^2\) with an absolute \(c>0\).

(i) *Length.* \(|Z_{reg}\cap D_{5/4}|\le CH\). Apply Lemma 6(d) with \(\Psi=1/\rho\). By Lemma 6(c) the inner integral is at least \(c\rho(z)\). Since \(1/\rho=|W|+\sqrt S\le2A_1\), and \(\int_{D_{3/2}}|z-\zeta_j|^{-1}dA\le C\), we get \(|Z_{reg}\cap D_{5/4}|\le C\int_{D_{3/2}}A_1dA\le C(n+H)\).

(ii) *The term \(\nabla s\).* \(\int_{Z_{reg}\cap D_{5/4}}|\nabla s|\,d\ell\le CH\). First,
\[
|\partial s(z)|\le C+\frac C{\rho(z)^2}\int_{B(z)}|\partial s|\,dA\qquad(z\in Z_{reg}\cap D_{5/4}). \tag{5.7}
\]
*Proof of (5.7).* Let \(B=B(z)\), and \(\rho=\rho(z)\). For \(\xi\in B\) the proof of Lemma 6(b) gives \(|\arg g(\xi)-\arg g(z)|\le\frac{4|\xi-z|}{3\rho}+B_0|\xi-z|^{1/2}\). Since \(\bar g/g=e^{-2i\arg g}\) and \(A\) is Lipschitz on \(D_2\), \(|q(\xi)-q(z)|\le C\big(|\xi-z|^{1/2}+|\xi-z|/\rho\big)\) on \(B\). Put
\[
s_1(z')=\frac1\pi\int_B\frac{q(\xi)-q(z)}{z'-\xi}\,dA(\xi)+q(z)\,\overline{(z'-z)} .
\]
Then \(\bar\partial s_1=q\) in \(B\), so \(s-s_1\) is holomorphic in \(B\). At the centre, \(|\partial s_1(z)|\le\frac1\pi\int_B\frac{|q(\xi)-q(z)|}{|\xi-z|^2}dA\le C(\rho^{1/2}+1)\le C\). By the \(L^2\) isometry of the Beurling transform and Cauchy–Schwarz, \(\int_B|\partial s_1|dA\le|B|^{1/2}\|(q-q(z))\mathbf 1_B\|_{L^2}\le C|B|\). By the mean value property for \((s-s_1)'\), \(|\partial s(z)|\le|\partial s_1(z)|+|B|^{-1}\int_B(|\partial s|+|\partial s_1|)dA\), which is (5.7).

Now \(|\bar\partial s|=|q|\le C\). By (5.7), (i), Lemma 6(c) and Lemma 6(d) with \(\Psi=|\partial s|/\rho\),
\[
\int_{Z_{reg}\cap D_{5/4}}|\nabla s|d\ell\le CH+C\int_{D_{3/2}}\frac{|\partial s|}\rho dA\le CH+C\,\|\partial s\|_{L^3(D_{3/2})}\,\|A_1\|_{L^{3/2}(D_{3/2})}\le CH,
\]
because \(\||z-\zeta_j|^{-1}\|_{L^{3/2}(D_{3/2})}\le C\) and so \(\|A_1\|_{L^{3/2}}\le C(n+H)\).

(iii) *The good set.* \(\int_{Z_{reg}\cap D_{5/4}\cap\mathfrak G}|W||\operatorname{Im}Y'|d\ell\le C\int_{D_{3/2}}\mathcal Q\,dA\). Let \(z\) be in the domain of integration and \(\rho=\rho(z)\). By (3.4) \(1/\rho\le(1+\frac2{\sqrt3})|W(z)|\le2.2|W(z)|\). On \(B(z)\), \(|W'|\le S\le\rho(\cdot)^{-2}\le4\rho^{-2}\), so \(|W-W(z)|\le\frac{c_1}4\rho\cdot4\rho^{-2}\le\frac1{8\rho}\le\frac12|W(z)|\). So \(W\) has no zeros in \(B(z)\), \(Y\) is holomorphic there and \(\operatorname{Im}Y'\) is harmonic. By the mean value property, Lemma 5(b) and \(|W|\ge\frac12|W(z)|\) on \(B(z)\),
\[
|W(z)||\operatorname{Im}Y'(z)|\le\frac{|W(z)|}{|B(z)|}\int_{B(z)}\frac{101\,\mathcal Q}{|W|^2}dA\le\frac{C}{\rho^2|W(z)|}\int_{B(z)}\mathcal Q\,dA\le\frac C\rho\int_{B(z)}\mathcal Q\,dA .
\]
Apply Lemma 6(d) with \(\Psi=\mathcal Q\).

(iv) *The bad set.* \(\int_{Z_{reg}\cap D_{5/4}\cap\mathfrak B}\rho^{-1}d\ell\le C\int_{D_{3/2}}\mathcal Q\,dA\). By (3.4), on \(\mathfrak B\) we have \(\rho^{-2}\le2|W|^2+2S\le6S\le606\,\mathcal Q\). By Lemma 6(c) \(\mathcal Q(z)\le C\rho(z)^{-2}\int_{B(z)}\mathcal Q\,dA\). So \(\rho(z)^{-1}\le606\,\rho(z)\mathcal Q(z)\le C\rho(z)^{-1}\int_{B(z)}\mathcal Q\,dA\). Apply Lemma 6(d) with \(\Psi=\mathcal Q\).

**5.5 Conclusion.** By (5.1), (5.6), the four estimates, \(n\le H\) and Lemma 4,
\[
\int_{Z_{reg}\cap D_1}|k_0|\,d\ell\le CH+C\int_{D_{3/2}}\mathcal Q\,dA\le C\big(H+n\log(2+n)\big),\qquad H=C_0(1+N).
\]
Since \(n\le H\), this is Theorem 3. ∎
