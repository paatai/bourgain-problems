
## 9. The harmonic model, and why the logarithm has to be removed globally

**9.1 The harmonic model.** Let \(u=\operatorname{Re}f\) be harmonic near \(\bar D_{12}\), \(u\not\equiv0\), and let \(n\) be the number of zeros of \(f'\) in \(\bar D_2\), if \(Z\cap D_1\ne\emptyset\). Theorem 3 with \(V=0\) says
\[
\int_{Z_{reg}\cap D_1}|k_0|\,d\ell\le C\big(1+N+n\log(2+n)\big)\le C'(1+N)\log(2+N).
\]
In this case sections 2 to 5 become shorter: \(p=1\), \(w=u\), \(A=q=s=0\), \(F=g=f'\), \(W=f''/f'\), Lemma 3 is Taylor's formula, and estimate (ii) of section 5.4 is void. No separate treatment of a "WKB region", of a "pure power regime" or of U-turns is needed. Everything is contained in the angle function \(\mathcal A(P)\), \(P=f'^2/f''\), and in the functional \(\mathcal Q\). (In the notation of the coordinator's notes \(P=f-c_0\).)

*Test on the pure power.* Let \(f=z^m-a\), \(a>0\). Then \(P=\frac m{m-1}z^m\), \(Y=\frac z{m-1}\), \(Y'=\frac1{m-1}\), and (5.3) reads \(d\arg P=\frac m{m-1}d\arg F\) exactly. On the lines \(\operatorname{Re}z^m=a\) the angle \(\arg P\) runs from \(-\frac\pi2\) to \(\frac\pi2\), so each of the \(m\) lines has total curvature \(\frac{m-1}m\pi\) and the sum is \(\pi(m-1)\), which is the exact value. So the main term of the method loses nothing but the factor \(2\) in \(1+\operatorname{Re}Y'\ge\frac12\).

**9.2 The logarithm in the local bound is necessary.**

**Proposition 13.** There are an absolute \(c>0\) and harmonic functions \(u\) of the form \(u=\operatorname{Re}\big(e^{i\theta}e^{\lambda z}\prod_{j\le n}(z-\xi_j)\big)\), \(n\to\infty\), such that \(\int_{Z_{reg}\cap D_1}|k_0|\,d\ell\ge c\,(1+N)\log(2+N)\) and \(N\to\infty\).

*Proof.* Let \(\xi_1,\dots,\xi_n\) be the points of the grid \(s\mathbb Z^2\) in \(D_{1/4}\), \(s\) small, so \(n\approx s^{-2}\). Let \(f=e^{\lambda z}\prod_j(z-\xi_j)\) with \(\lambda=C_5n\), \(u_\theta=\operatorname{Re}(e^{i\theta}f)\), \(Z_\theta=\{u_\theta=0\}\), \(K_\theta=\int_{Z_\theta\cap D_1}|k_0|d\ell\) over the regular part.

*An identity.* Where \(f\ne0\), \(L=\log f\) is locally holomorphic, and \(Z_\theta\) is given by \(\operatorname{Im}L=\frac\pi2-\theta\) mod \(\pi\). By (5.2) with \(s=0\), the level lines of \(\operatorname{Re}f_1\) have curvature \(|f_1'||\operatorname{Re}(f_1''/f_1'^2)|\). For \(f_1=-iL\) this is \(|L'||\operatorname{Im}(L''/L'^2)|\). The coarea formula for \(\operatorname{Im}L\), \(|\nabla\operatorname{Im}L|=|L'|\), gives
\[
\int_0^\pi K_\theta\,d\theta=\int_{D_1}\Big|\operatorname{Im}\Big(L''\,\frac{\overline{L'}}{L'}\Big)\Big|\,dA,\qquad L'=\lambda+\sum_j\frac1{z-\xi_j},\quad L''=-\sum_j\frac1{(z-\xi_j)^2}.
\]

*Lower bound.* Fix \(j\) and let \(d=|z-\xi_j|\), \(\frac1n<d<c_5(n\log n)^{-1/2}\). For small \(c_5\) this is less than \(s/2\), so \(|z-\xi_k|\ge\frac12|\xi_j-\xi_k|\) for \(k\ne j\), and
\[
\sum_{k\ne j}\frac1{|z-\xi_k|}\le Cn,\qquad\sum_{k\neq j}\frac1{|z-\xi_k|^2}\le Cn\log n .
\]
If \(C_5\) is large and \(c_5\) is small, then \(|L'-\lambda|\le\frac\lambda{100}\) and \(|L''+(z-\xi_j)^{-2}|\le\frac1{100}d^{-2}\). So \(\big|\overline{L'}/L'-1\big|\le0.03\), and with \(z-\xi_j=de^{i\alpha}\)
\[
\Big|\operatorname{Im}\Big(L''\frac{\overline{L'}}{L'}\Big)\Big|\ge\big(|\sin2\alpha|-0.05\big)d^{-2}.
\]
Since \(\int_0^{2\pi}(|\sin2\alpha|-0.05)d\alpha>3\), the integral over this annulus is at least \(3\log\big(c_5n^{1/2}(\log n)^{-1/2}\big)\ge\frac34\log n\) for large \(n\). The \(n\) annuli are disjoint subsets of \(D_1\). So \(\int_0^\pi K_\theta d\theta\ge\frac34n\log n\), and there is \(\theta\) with \(K_\theta\ge\frac3{4\pi}n\log n\).

*Growth.* \(|f|\le e^{8\lambda}9^n\) on \(D_8\). Let \(a=\max_{\bar D_1}|u_\theta|\). By the Borel–Carathéodory inequality \(|f(\frac12)-f(0)|\le4a\). As \(|f(0)|\le1\) and \(|f(\frac12)|\ge e^{\lambda/2}4^{-n}\ge2\), we get \(a\ge\frac14\). So \(N\le8\lambda+n\log9+\log4\le Cn\), and \((1+N)\log(2+N)\le Cn\log n\le CK_\theta\). Since \(K_\theta\to\infty\), also \(N\to\infty\) by Theorem 3. ∎

So a bound \(C(1+N)\) for a single disc is false, and the target \(C(1+N)\log(2+N)\) is the best possible local bound. The logarithm in \(K_\varphi\) can be removed only by an argument that uses the distribution of the critical points over \(M\). This is section 6.

**9.3 The order \(E\) is attained.** On the flat torus \((\mathbb R/2\pi\mathbb Z)^2\) let \(\varphi_\varepsilon=\sin ax\sin(a-1)y+\varepsilon\sin(a-1)x\sin ay\), \(E=a^2+(a-1)^2\). The set \(\{\varphi_0=0\}\) has \(4a(a-1)\) crossing points \(\big(\frac{\pi j}a,\frac{\pi k}{a-1}\big)\). The second function vanishes there only if \(a\mid j\) or \((a-1)\mid k\), that is, at \(O(a)\) of them. At every other crossing point the nodal lines of \(\varphi_\varepsilon\), for \(\varepsilon\to0\), are two arcs that turn by an angle tending to \(\frac\pi2\) each. So \(K_{\varphi_\varepsilon}\ge\pi(4a^2-O(a))\ge cE\) for small \(\varepsilon=\varepsilon(a)\). So the order in Theorem 2 cannot be improved in general. (For special surfaces and eigenfunctions \(K_\varphi\) can of course be much smaller.)
