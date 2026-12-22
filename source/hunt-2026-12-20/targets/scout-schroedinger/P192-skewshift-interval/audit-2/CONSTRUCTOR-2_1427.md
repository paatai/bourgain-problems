# P192, second result: arbitrarily many gaps at arbitrarily small coupling

22 December 2026. Written by an AI agent; not audited yet; no human has checked it. One step (Proposition 5) uses a computer (ball arithmetic).

"The paper" is `papers/p192-skew-shift-spectral-gaps.tex`, version 3 (audited, unrefereed, AI-generated). Its theorem gives one gap for the couplings \(\lambda=\pi\mu\sqrt q\,|\alpha-p/q|\), \(\mu\approx\frac92\). Here the same method gives \(N\) gaps for every \(N\), for \(\mu\) near each of the values \(2,3,4,\frac92\).

## 0. Statement

For \(\alpha,\lambda,x,y\in\mathbb R\) let
\[
(H\psi)(n)=\psi(n+1)+\psi(n-1)+\lambda\cos\Big(2\pi\big(y+nx+\tfrac{n(n-1)}2\alpha\big)\Big)\psi(n)\qquad\text{on }\ell^2(\mathbb Z).
\]
A *gap* is a bounded connected component of \(\mathbb R\setminus\operatorname{spec}(H)\).

**Theorem 1.** Let \(\mu_0\in\{2,3,4,\frac92\}\). There is an absolute constant \(\kappa>0\), and for every \(N\in\{1,2,\dots\}\) there is an \(\eta_N>0\), with the following property. Let \(p/q\) be a reduced fraction, \(q\ge1\), let \(0<\varepsilon:=|\alpha-\frac pq|\le\eta_N/q^2\), and let \(\lambda=\pi\mu\sqrt q\,\varepsilon\) with \(|\mu-\mu_0|\le\kappa\). Then for every \((x,y)\) the spectrum of \(H\) has at least \(N\) gaps that meet the interval \((-2-5\pi\varepsilon,-2)\). If \(\alpha\) is irrational, then the spectrum has at least \(2N\) gaps, and the integrated density of states takes \(N\) different values of the form \(m|q\alpha-p|\), \(m\in\{1,2,\dots\}\), in the first \(N\) of these gaps.

For irrational \(\alpha\) the spectrum does not depend on \((x,y)\). Let \(\Lambda_N(\alpha)\) be the set of all \(\lambda>0\) for which it has at least \(N\) gaps.

**Corollary 2.** Let \(\alpha\) be irrational. The sets \(\Lambda_N(\alpha)\) are open.

(a) If the partial quotients of \(\alpha\) are unbounded (this is true for almost every \(\alpha\)), then for every \(N\) the set \(\Lambda_N(\alpha)\) contains a sequence of open intervals that converges to \(0\). So the number of gaps is unbounded for \(\lambda\to0\).

(b) For every \(N\) there is a \(c_N>0\) such that for almost every \(\alpha\)
\[
\liminf_{t\to0}\ \frac1{\log(1/t)}\int_{\Lambda_N(\alpha)\cap(t,1)}\frac{d\lambda}\lambda\ \ge\ c_N .
\]

(c) For every \(N\) there are \(c_N',\lambda_N>0\) such that for every fixed \(\lambda\in(0,\lambda_N]\) the set of all irrational \(\alpha\in(0,1)\) with \(\lambda\in\Lambda_N(\alpha)\) has measure at least \(c_N'\).

*Idea.* As in the paper, near the band edge \(-2\) the operator is glued from copies of \(\pi\varepsilon h_{\mu,\varphi}\), where
\[
h_{\mu,\varphi}=-\frac{d^2}{ds^2}+\mu\cos(s^2+\varphi)\qquad\text{on }L^2(\mathbb R),
\]
with all phases \(\varphi\). The potential oscillates fast for large \(|s|\) and acts there like \(-\frac{\mu^2}{8s^2}\). If \(\frac{\mu^2}8>\frac14\), then this is stronger than the critical inverse square potential, so \(h_{\mu,\varphi}\) has infinitely many eigenvalues below \(0\), and they converge to \(0\) geometrically with the ratio \(e^{-2\pi/\nu}\), \(\nu=\sqrt{\mu^2/8-1/4}\). Up to a small error, the position of the small eigenvalues on the logarithmic scale is given by two numbers modulo \(\pi\), the scattering phases of the even and of the odd solution at energy \(0\). If these phases, for all \(\varphi\) together, leave free an arc of \(\mathbb R/\pi\mathbb Z\) that is longer than the error, then all operators \(h_{\mu,\varphi}\) have infinitely many gaps in common. For \(\mu=2,3,4,\frac92\) this is checked by computer. The gluing argument of the paper then gives the gaps of \(H\).

## 1. The equation at energy \(-k^2\) for large \(s\)

Let \(\mu>\sqrt2\) and \(\nu=\sqrt{\frac{\mu^2}8-\frac14}>0\). Put \(\theta=s^2+\varphi\), \(v(s)=\mu\cos\theta\), and
\[
c_1=\tfrac34\mu+\tfrac7{32}\mu^2+\tfrac{\mu^3}{24\sqrt3},\qquad c_2=\tfrac34\mu+\tfrac{\mu^2}{64},\qquad c_3=\Bigl(\tfrac\mu4+\tfrac{\mu^2}{32}\Bigr)^2 .
\]
For \(s>0\) let
\[
w(s)=\frac{\mu\sin\theta}{2s}-\frac{\mu\cos\theta}{4s^3}+\frac{\mu^2\sin2\theta}{32s^3},\qquad \Phi(s)=-\int_s^\infty w(r)\,dr .
\]

**Lemma 3.**
(a) \(w'+w^2-v=\frac{\mu^2}{8s^2}+r\) with \(|r(s)|\le\frac{c_1}{s^4}+\frac{c_3}{s^6}\).
(b) The improper integral converges, and \(\bigl|\Phi(s)+\frac{\mu\cos\theta}{4s^2}\bigr|\le\frac{c_2}{s^4}\).
(c) Let \(k\ge0\) and let \(y\) solve \(y''=(v+k^2)y\) on \((0,\infty)\). Then \(g=e^{-\Phi}y\) and \(P=e^{\Phi}(y'-wy)\) satisfy
\[
g'=e^{-2\Phi}P,\qquad P'=-e^{2\Phi}\Bigl(\frac{\mu^2}{8s^2}+r-k^2\Bigr)g .
\]

*Proof.* (a) Since \(\theta'=2s\),
\[
\Bigl(\frac{\mu\sin\theta}{2s}-\frac{\mu\cos\theta}{4s^3}\Bigr)'=v+\frac{3\mu\cos\theta}{4s^4},\qquad
\Bigl(\frac{\mu^2\sin2\theta}{32s^3}\Bigr)'=\frac{\mu^2\cos2\theta}{8s^2}-\frac{3\mu^2\sin2\theta}{32s^4}.
\]
Let \(m=\bigl(-\frac{\mu\cos\theta}4+\frac{\mu^2\sin2\theta}{32}\bigr)s^{-3}\), so \(w=\frac{\mu\sin\theta}{2s}+m\) and
\[
w^2=\frac{\mu^2}{8s^2}-\frac{\mu^2\cos2\theta}{8s^2}+\Bigl(-\frac{\mu^2\sin2\theta}8+\frac{\mu^3\sin\theta\sin2\theta}{32}\Bigr)\frac1{s^4}+m^2 .
\]
The sum is \(v+\frac{\mu^2}{8s^2}+r\) with
\(r=\bigl(\frac34\mu\cos\theta-\frac7{32}\mu^2\sin2\theta+\frac{\mu^3}{32}\sin\theta\sin2\theta\bigr)s^{-4}+m^2\). Now use \(|\sin\theta\sin2\theta|=2\sin^2\theta|\cos\theta|\le\frac4{3\sqrt3}\).

(b) We have \(w=\bigl(-\frac{\mu\cos\theta}{4s^2}\bigr)'-\frac{3\mu\cos\theta}{4s^3}+\frac{\mu^2\sin2\theta}{32s^3}\). Hence
\(\Phi(s)=-\frac{\mu\cos\theta}{4s^2}+\int_s^\infty\bigl(\frac{3\mu\cos(r^2+\varphi)}{4r^3}-\frac{\mu^2\sin(2r^2+2\varphi)}{32r^3}\bigr)dr\). With \(z=r^2\) and the second mean value theorem,
\[
\Bigl|\int_s^\infty\frac{\cos(r^2+\varphi)}{r^3}dr\Bigr|=\Bigl|\int_{s^2}^\infty\frac{\cos(z+\varphi)}{2z^2}dz\Bigr|\le\frac1{s^4},\qquad
\Bigl|\int_s^\infty\frac{\sin(2r^2+2\varphi)}{r^3}dr\Bigr|\le\frac1{2s^4}.
\]

(c) \(g'=e^{-\Phi}(y'-wy)=e^{-2\Phi}P\), and \(P'=e^{\Phi}\bigl(w(y'-wy)+y''-w'y-wy'\bigr)=-e^{\Phi}(w'+w^2-v-k^2)y\). \(\square\)

*Logarithmic variable.* Let \(t=\log s\) and
\[
x_1=\frac g{\sqrt s},\qquad x_2=\frac{sP-g/2}{\sqrt s}.
\]
Write \(a=e^{2\Phi}\). Since \(\sqrt s\,P=x_2+\frac12x_1\), Lemma 3(c) gives, with derivatives with respect to \(t\),
\[
x_1'=x_2+(a^{-1}-1)(x_2+\tfrac12x_1),
\]
\[
x_2'=-\nu^2x_1-(a-1)\tfrac{\mu^2}8x_1-a\,s^2r\,x_1+a\,k^2s^2x_1-\tfrac12(a^{-1}-1)(x_2+\tfrac12x_1).
\]
(Indeed \(x_1'=(sg'-\frac12g)/\sqrt s=a^{-1}\sqrt sP-\frac12x_1\). And \(x_2'=\sqrt sP+s^{3/2}P'-\frac12\sqrt s\,g'-\frac12x_2\), where \(s^{3/2}P'=-a(\frac{\mu^2}8+s^2r-k^2s^2)x_1\) and \(\sqrt sP-\frac12a^{-1}\sqrt sP-\frac12x_2=\frac14x_1-\frac12(a^{-1}-1)(x_2+\frac12x_1)\); finally \(\frac14-\frac{\mu^2}8=-\nu^2\).)

*The angle.* If \(y\not\equiv0\), then \((x_1,x_2)\ne(0,0)\), and we write \(x_1=\rho\sin\psi\), \(x_2=\nu\rho\cos\psi\) with \(\rho>0\) and a continuous function \(\psi\).

**Lemma 4.** (a) \(\psi'=\nu-\dfrac{k^2s^2e^{2\Phi}}\nu\sin^2\psi+\mathcal R\), where
\(|\mathcal R|\le\overline{\mathcal R}(s):=\frac1\nu\Bigl[(e^{2|\Phi|}-1)\frac{\mu^2}8+e^{2|\Phi|}s^2|r|\Bigr]\).

(b) For \(S>0\) let \(F_S=\frac\mu{4S^2}+\frac{c_2}{S^4}\). Then
\[
\int_{\log S}^\infty\overline{\mathcal R}\,dt\ \le\ E_S:=\frac{e^{2F_S}}\nu\Bigl[\frac{\mu^3/16+c_1}{2S^2}+\frac{c_2\mu^2/4+c_3}{4S^4}\Bigr].
\]

*Proof.* (a) From the definition of \(\psi\) we get \(\nu\rho^2\psi'=x_1'x_2-x_1x_2'\). We insert the two equations. The main terms give \(x_2^2+\nu^2x_1^2=\nu^2\rho^2\), the term with \(k^2\) gives \(-ak^2s^2x_1^2\), and the other terms give
\[
(a^{-1}-1)(x_2+\tfrac12x_1)^2+(a-1)\tfrac{\mu^2}8x_1^2+a\,s^2r\,x_1^2 .
\]
Here \((x_2+\frac12x_1)^2=\rho^2(\nu\cos\psi+\frac12\sin\psi)^2\le(\nu^2+\frac14)\rho^2=\frac{\mu^2}8\rho^2\) and \(x_1^2\le\rho^2\). The first two terms have opposite signs, and each of them is at most \((e^{2|\Phi|}-1)\frac{\mu^2}8\rho^2\) in modulus. So this is also a bound for their sum.

(b) For \(s\ge S\) we have \(|\Phi(s)|\le F(s):=\frac\mu{4s^2}+\frac{c_2}{s^4}\le F_S\) and \(e^{2|\Phi|}-1\le2F(s)e^{2F_S}\). So \(\overline{\mathcal R}\le\frac{e^{2F_S}}\nu\bigl[\frac{\mu^2}4F(s)+\frac{c_1}{s^2}+\frac{c_3}{s^4}\bigr]\). Now \(\int_S^\infty s^{-2}\frac{ds}s=\frac1{2S^2}\) and \(\int_S^\infty s^{-4}\frac{ds}s=\frac1{4S^4}\). \(\square\)

*The angle at \(S\).* Fix \(S>0\). For a solution \(y\not\equiv0\) of \(y''=(v+k^2)y\) let \(\psi(S)\in\mathbb R/\pi\mathbb Z\) be its angle at the point \(s=S\), that is
\[
\tan\psi(S)=\frac{\nu e^{-\Phi}y}{S\,e^{\Phi}(y'-wy)-\frac12e^{-\Phi}y}\qquad\text{at }s=S. \tag{1}
\]
Numerator and denominator are the coordinates of the image of \((y(S),y'(S))\) under a linear map \(\mathcal A=\mathcal A_{\mu,\varphi,S}\) of \(\mathbb R^2\) with determinant \(\nu S>0\). It depends on \(\mu,\varphi,S\), but **not on \(k\)**. So two solutions for the same \(k\) are proportional if and only if their angles at \(S\) are equal modulo \(\pi\).

## 2. The free arc (computer-assisted)

For \(k\ge0\) let \(y_{+}^{(k)},y_-^{(k)}\) be the solutions of \(y''=(v+k^2)y\) on \(\mathbb R\) with
\[
y_+(0)=1,\ y_+'(0)=0;\qquad y_-(0)=0,\ y_-'(0)=1,
\]
and let \(\psi_\pm^{(k)}(S)\) be their angles at \(S\).

**Proposition 5.** Let \((\mu,S,\beta,\gamma)\) be one of the following:

| \(\mu\) | \(S\) | \(\beta\) | \(\gamma\) | \(E_S\) is below |
|---|---|---|---|---|
| 2 | 8 | 1.177 | 1/16 | 0.04898 |
| 3 | 8 | 2.174 | 0.07 | 0.05656 |
| 4 | 10 | 0.189 | 0.05 | 0.04676 |
| 9/2 | 16 | 1.342 | 0.025 | @@E45@@ |

Then \(E_S<\gamma\), and for every \(\varphi\in\mathbb R\) and both signs
\[
\operatorname{dist}\bigl(\psi_\pm^{(0)}(S)-\beta,\ \pi\mathbb Z\bigr)>\gamma. \tag{2}
\]

*Proof.* The program computes \(E_S\) from the formula in Lemma 4(b). For \(\mu=2\) it is easy to do this by hand: \(\nu=\frac12\), \(c_1=\frac{19}8+\frac1{3\sqrt3}<2.5675\), \(c_2=\frac{25}{16}\), \(c_3=\frac{25}{64}\), \(2F_8=\frac1{64}+\frac{25}{32768}<0.0164\), and so
\[
E_8\le2e^{0.0164}\Bigl[\frac{3.0675}{128}+\frac{1.9532}{16384}\Bigr]<0.04898 .
\]

The statement (2) is proved by the program `many-gaps/verify_free_arc.py` as follows. Let \(X=(X_1,X_2)=\mathcal A(y(S),y'(S))\), so \(X\) is a positive multiple of \((\sin\psi,\cos\psi)\). For \(0<\gamma<\frac\pi2\) the condition (2) means that the two numbers
\[
L_\pm(X)=X_1\cos(\beta\pm\gamma)-X_2\sin(\beta\pm\gamma)=|X|\sin(\psi-\beta\mp\gamma)
\]
are both positive or both negative, because \(\sin(\psi-\beta-\gamma)\sin(\psi-\beta+\gamma)=\sin^2(\psi-\beta)-\sin^2\gamma\).

Let \(\varphi_0\in\mathbb R\), \(d>0\), and let \(|\varphi-\varphi_0|\le d\). Then \(|\mu\cos(s^2+\varphi)-\mu\cos(s^2+\varphi_0)|\le\mu d\). Let \(y\) be \(y_+^{(0)}\) or \(y_-^{(0)}\) for the phase \(\varphi\), and let \(y_a,y_b\) be the solutions with the same initial values for the potentials \(\mu\cos(s^2+\varphi_0)+\mu d\) and \(\mu\cos(s^2+\varphi_0)-\mu d\). For the Prüfer angle \(\tau\) (\(y=R\sin\tau\), \(y'=R\cos\tau\), \(\tau'=\cos^2\tau-V\sin^2\tau\) for the potential \(V\)), with the same initial value for the three solutions, the comparison theorem gives \(\tau_a(S)\le\tau(S)\le\tau_b(S)\). Let \(Z_a,Z_b\) be the numbers of zeros of \(y_a,y_b\) in \((0,S)\), and suppose that \(y_a(S)\ne0\ne y_b(S)\). Since \(\tau\) grows through the multiples of \(\pi\), \(\tau_a(S)\in(Z_a\pi,(Z_a+1)\pi)\), and the same holds for \(b\). So \(\tau_b(S)-\tau_a(S)<\pi\) if \(Z_a=Z_b\), and also if \(Z_b=Z_a+1\) and \(y_by_a'-y_b'y_a>0\) at \(S\), because this number is a positive multiple of \(\sin(\tau_b-\tau_a)\). In both cases \((y,y')(S)\) is a combination of \((y_a,y_a')(S)\) and \((y_b,y_b')(S)\) with non-negative coefficients that are not both zero. Since \(L_\pm\circ\mathcal A\) is linear, (2) holds for \(\varphi\) if the four numbers \(L_\pm(\mathcal A(y_a,y_a'))\), \(L_\pm(\mathcal A(y_b,y_b'))\) have the same strict sign. Here \(\mathcal A\) is the map for the phase \(\varphi\). The program uses balls that contain \(w\) and \(\Phi\) at \(S\) for all \(\varphi\) with \(|\varphi-\varphi_0|\le d\), by Lemma 3(b).

The program computes \(y_a,y_a',y_b,y_b'\) with Taylor steps of length \(h=\frac1{16}\) for \(s\le8\) and \(h=\frac1{32}\) for \(s>8\), and order \(K=24\). The remainder is controlled as in Lemma 8 of the paper (*One Taylor step*): if \(V(s_0+x)=\sum V_ix^i\), \(r=6h\), \(\sum|V_i|r^i\le G\) and \(Gr^2\le K(K+1)\), then the Taylor coefficients of the solution satisfy \(|U_n|\le Ar^{-n}\) for all \(n\), with \(A=\max_{n\le K}|U_n|r^n\). Here \(G=\mu e^{2s_0r+r^2}+1\). Zeros are counted through the signs at the grid points. This is correct, because the potentials are \(\ge-\mu(1+d)\), so two zeros have distance at least \(\pi/\sqrt{\mu(1+d)}>\frac75\), and the program checks that consecutive grid points with a decided sign have a distance of at most \(\frac75\). All quantities except the rational numbers \(\varphi_0,d,\beta,\gamma,S,\mu,h\) are balls (Arb, python-flint 0.9.0, 128 bits).

Results (`many-gaps/verify_free_arc_mu2.txt` and so on; one core): \([0,6.283186]\supset[0,2\pi]\) is covered by intervals \([\varphi_0-d,\varphi_0+d]\) for which all checks succeed.

| \(\mu\) | number of intervals | smallest \(d\) | seconds |
|---|---|---|---|
@@TABLE@@
\(\square\)

**Corollary 5'.** Let \((\mu_0,S,\beta,\gamma)\) be a row of the first table. There is a \(\kappa\in(0,\frac14]\) such that for all \(\mu\) with \(|\mu-\mu_0|\le\kappa\), all \(\varphi\) and both signs \(E_S(\mu)<\gamma\) and (2) holds, with the same \(S,\beta,\gamma\).

*Proof.* The function \((\mu,\varphi)\mapsto\operatorname{dist}(\psi_\pm^{(0)}(S)-\beta,\pi\mathbb Z)\) is continuous for \(\mu>\sqrt2\) and \(2\pi\)-periodic in \(\varphi\) (\(w\) and \(\Phi\) at \(S\) are continuous in \((\mu,\varphi)\)), and \(E_S\) is continuous in \(\mu\). At \(\mu=\mu_0\) the function is larger than \(\gamma\). The claim follows by compactness. \(\square\)

## 3. The decaying solution for small \(k\)

For \(k>0\) the *decaying solution* \(u_k\) is the solution of \(y''=(v+k^2)y\) on \([0,\infty)\) that is in \(L^2(0,\infty)\); it is unique up to a factor (paper, Section 2.2).

**Lemma 6.** Let \(\mu>\sqrt2\), \(S>0\) and \(\delta>0\). There are \(k_*>0\) and \(\theta_*\in\mathbb R\), depending on \(\mu,S,\delta\), such that the angle \(\psi_{\rm dec}\) of \(u_k\) at \(S\) satisfies
\[
\operatorname{dist}\bigl(\psi_{\rm dec}-\nu\log k-\theta_*,\ \pi\mathbb Z\bigr)\le E_S+\delta\qquad\text{for all }0<k\le k_*\text{ and all }\varphi\in\mathbb R .
\]

*Proof.* In this proof \(C\) depends on \(\mu\) and \(S\), and \(C_0\) also on the number \(x_0\in(0,1]\), but not on \(k\) and \(\varphi\). Let \(k\le x_0/S\) and \(s_0=x_0/k\ge S\).

*Step 1: from infinity to \(s_0\).* Put \(z=ks\), \(G(z)=g(z/k)\), \(Q(z)=P(z/k)/k\). By Lemma 3(c), \(Y=(G,Q)^T\) solves \(\frac{dY}{dz}=(B(z)+D(z))Y\) on \([x_0,\infty)\) with
\[
B=\begin{pmatrix}0&1\\1-\frac{\mu^2}{8z^2}&0\end{pmatrix},\qquad
D=\begin{pmatrix}0&e^{-2\Phi}-1\\-(e^{2\Phi}-1)\bigl(\frac{\mu^2}{8z^2}-1\bigr)-e^{2\Phi}\frac r{k^2}&0\end{pmatrix}.
\]
At \(s=z/k\) we have \(|\Phi|\le C\frac{k^2}{z^2}\) and \(\frac{|r|}{k^2}\le C\frac{k^2}{z^4}\). So \(|D(z)|\le C_0\frac{k^2}{z^2}\) and \(\int_{x_0}^\infty|D|\,dz\le C_0k^2\).

Let \(T(z,\zeta)\) be the propagator of \(Y'=BY\) from \(\zeta\) to \(z\). In the coordinates \(G\pm Q\) the matrix \(B\) is \(\operatorname{diag}(1,-1)\) plus a matrix of norm at most \(\frac C{z^2}\). By Gronwall's inequality \(|T(z,\zeta)|\le C_0e^{|z-\zeta|}\) for \(z,\zeta\ge x_0\).

The system \(Y'=BY\) has a solution \(Y_0\ne0\) with \(|Y_0(z)|\le C_0e^{-z}\) on \([x_0,\infty)\). (Take \(z_1\) with \(\int_{z_1}^\infty\frac{\mu^2}{8z^2}dz\) small. On \([z_1,\infty)\) the solution is the fixed point of the contraction \(Y\mapsto\binom1{-1}e^{-z}+\int_z^\infty e^{(z-\zeta)\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)}\binom0{\mu^2/(8\zeta^2)}\,(Y(\zeta))_1\,d\zeta\) in the space with the norm \(\sup e^z|Y(z)|\); then continue it to \([x_0,z_1]\).) It does not depend on \(k\) and \(\varphi\).

In the same space of functions on \([x_0,\infty)\) with the norm \(\|Y\|=\sup_{z\ge x_0}e^z|Y(z)|\) consider the map
\[
Y\mapsto Y_0-\int_z^\infty T(z,\zeta)D(\zeta)Y(\zeta)\,d\zeta .
\]
Since \(|T(z,\zeta)|\,|Y(\zeta)|\le C_0e^{\zeta-z}e^{-\zeta}\|Y\|=C_0e^{-z}\|Y\|\) for \(\zeta\ge z\), it is a contraction with constant \(C_0k^2\le\frac12\) if \(k\) is small. Its fixed point \(Y\) solves \(Y'=(B+D)Y\), and \(\|Y-Y_0\|\le C_0k^2\). It decays like \(e^{-z}\), so \(e^{\Phi}g\) belongs to \(L^2\), and \(Y\) belongs to a multiple of \(u_k\). (It is not zero, since \(Y(x_0)\) is close to \(Y_0(x_0)\ne0\).)

At \(s=s_0\) the vector \((\nu x_1,x_2)\) is \(s_0^{-1/2}\bigl(\nu G(x_0),\,x_0Q(x_0)-\frac12G(x_0)\bigr)\). For \(k\to0\) its direction converges, uniformly in \(\varphi\), to the direction of \(\bigl(\nu G_0(x_0),x_0Q_0(x_0)-\frac12G_0(x_0)\bigr)\ne0\). Let \(\psi_0=\psi_0(x_0)\) be the angle of this direction; it does not depend on \(k\) and \(\varphi\). So for \(k\le k_*(x_0,\delta)\) the angle of \(u_k\) at \(s_0\) differs from \(\psi_0\) by at most \(\frac\delta2\) modulo \(\pi\).

*Step 2: from \(s_0\) to \(S\).* By Lemma 4, with \(t=\log s\),
\[
\Bigl|\psi(s_0)-\psi(S)-\nu\log\frac{s_0}S\Bigr|\le E_S+\frac{e^{2F_S}k^2}\nu\int_{\log S}^{\log s_0}s^2dt\le E_S+C\,k^2s_0^2=E_S+Cx_0^2 .
\]
We choose first \(x_0\) with \(Cx_0^2\le\frac\delta2\) and then \(k_*\). The claim holds with \(\theta_*=\psi_0(x_0)-\nu\log x_0+\nu\log S\), because \(\nu\log\frac{s_0}S=\nu\log\frac{x_0}{kS}\). \(\square\)

## 4. Infinitely many common gaps

**Proposition 7.** Let \(\mu>\sqrt2\), and suppose that there are \(S>0\), \(\beta\in\mathbb R\) and \(\gamma\in(E_S,\frac\pi2)\) such that
\[
\operatorname{dist}(\psi_\pm^{(0)}(S)-\beta,\pi\mathbb Z)>\gamma\qquad\text{for all }\varphi\text{ and both signs}. \tag{3}
\]
Then there are numbers \(k_1>k_2>\dots>0\) with \(k_{j+1}=e^{-\pi/\nu}k_j\) and \(\sigma>0\) such that for all \(j\ge1\), with
\[
a_j=-e^{\sigma}k_j^2,\qquad b_j=-e^{-\sigma}k_j^2,
\]
the following holds. The intervals \([a_j,b_j]\) are pairwise disjoint. For every \(\varphi\) the operator \(h_{\mu,\varphi}\) has no spectrum in \([a_j,b_j]\). The number \(n_j\) of its eigenvalues below \(a_j\) is finite and does not depend on \(\varphi\), and \(n_{j+1}=n_j+2\).

*Proof.* The essential spectrum of \(h_{\mu,\varphi}\) is \([0,\infty)\) (paper, Lemma 4). The potential is even. So the eigenfunctions are even or odd, and for \(k>0\) the number \(-k^2\) is an eigenvalue if and only if \(u_k\) is proportional to \(y_+^{(k)}\) or to \(y_-^{(k)}\) on \([0,\infty)\), that is, if and only if
\[
\psi_{\rm dec}=\psi_+^{(k)}(S)\quad\text{or}\quad\psi_{\rm dec}=\psi_-^{(k)}(S)\qquad\text{in }\mathbb R/\pi\mathbb Z. \tag{4}
\]

Let \(\delta=\frac12(\gamma-E_S)>0\), and let \(k_*,\theta_*\) be as in Lemma 6. The angles \(\psi_\pm^{(k)}(S)\) depend continuously on \((k,\varphi)\in[0,1]\times\mathbb R\) and are \(2\pi\)-periodic in \(\varphi\). So by (3) and compactness there is a \(k_{**}\in(0,k_*]\) with
\[
\operatorname{dist}(\psi_\pm^{(k)}(S)-\beta,\pi\mathbb Z)>\gamma\qquad\text{for all }0\le k\le k_{**},\text{ all }\varphi\text{ and both signs}. \tag{5}
\]
Suppose that \(0<k\le k_{**}\) and \(|\nu\log k+\theta_*-\beta+\pi j|\le\delta\) for some \(j\in\mathbb Z\). By Lemma 6, \(\operatorname{dist}(\psi_{\rm dec}-\beta,\pi\mathbb Z)\le E_S+2\delta=\gamma\). With (5) we see that (4) is false for every \(\varphi\). So \(-k^2\) is not an eigenvalue of \(h_{\mu,\varphi}\), for any \(\varphi\).

Let \(j_1\in\mathbb Z\) and \(k_j=\exp\bigl(\frac{\beta-\theta_*-\pi(j+j_1)}\nu\bigr)\), \(\sigma=\min(\frac{2\delta}\nu,\frac{\pi}{2\nu})\), where \(j_1\) is so large that \(e^{\sigma/2}k_1\le k_{**}\). If \(-k^2\in[a_j,b_j]\), then \(|\log\frac k{k_j}|\le\frac\sigma2\le\frac\delta\nu\), so \(-k^2\) is not an eigenvalue. Since \(k_{j+1}^2=e^{-2\pi/\nu}k_j^2\) and \(2\sigma<\frac{2\pi}\nu\), the intervals are disjoint. So \(h_{\mu,\varphi}\) has no spectrum in \([a_j,b_j]\).

The number of eigenvalues below \(a_j<0\) is finite. By the min-max principle the \(m\)-th eigenvalue (or \(0\), if there are fewer than \(m\) negative eigenvalues) is a continuous function of \(\varphi\). It never is in \([a_j,b_j]\). So \(n_j\) does not depend on \(\varphi\).

*Proof of \(n_{j+1}=n_j+2\).* Fix \(\varphi\). The direction of \((u_k(S),u_k'(S))\) is a continuous function of \(k>0\) (Weyl–Titchmarsh theory, as in the paper, proof of Lemma 6). So there is a continuous lift \(\Psi:(0,k_*]\to\mathbb R\) of \(\psi_{\rm dec}\). By Lemma 6, and since \(E_S+\delta<\frac\pi2\), the continuous function \(\Psi(k)-\nu\log k-\theta_*\) stays in one of the disjoint intervals \(m\pi+[-E_S-\delta,E_S+\delta]\), and we may assume that \(m=0\). Since \(\nu\log k_j+\theta_*=\beta-\pi(j+j_1)=:\beta_j\) and \(E_S+\delta<\gamma\), we have
\[
|\Psi(k_j)-\beta_j|<\gamma,\qquad|\Psi(k_{j+1})-\beta_j+\pi|<\gamma .
\]
Let \(\Psi_+\) be a continuous lift of \(k\mapsto\psi_+^{(k)}(S)\) on \([k_{j+1},k_j]\). By (5) it has no values in \(\beta+[-\gamma,\gamma]+\pi\mathbb Z\). So we may choose it with values in \((\beta_j-\pi+\gamma,\ \beta_j-\gamma)\). Then \(\Psi-\Psi_+\) is in \((0,\pi)\) at \(k_j\) and in \((-\pi,0)\) at \(k_{j+1}\). Therefore it has a zero in \((k_{j+1},k_j)\), and this gives an eigenvalue with an even eigenfunction in \((-k_j^2,-k_{j+1}^2)\). There is exactly one, because \(\Psi-\Psi_+\) is strictly increasing in \(k\). (Let \(e=-k^2\). For the decaying solution \(\partial_e\frac{u'(S)}{u(S)}=u(S)^{-2}\int_S^\infty u^2>0\), and for \(y_+\) we have \(\partial_e\frac{y'(S)}{y(S)}=-y(S)^{-2}\int_0^Sy^2<0\). So the Prüfer angle at \(S\) of \(u_k\) increases with \(k\), and the one of \(y_+^{(k)}\) decreases. The map \(\mathcal A\) is linear with positive determinant and does not depend on \(k\), so the same holds for the angles \(\psi\). At points with \(u(S)=0\) or \(y(S)=0\) one uses the reciprocal quotients.) In the same way there is exactly one eigenvalue with an odd eigenfunction in \((-k_j^2,-k_{j+1}^2)\). An eigenvalue is simple, so the two are different. They are not in the intervals \([a_j,b_j]\) and \([a_{j+1},b_{j+1}]\). Hence \(n_{j+1}=n_j+2\). \(\square\)

By Corollary 5', Proposition 7 applies to every \(\mu\) with \(|\mu-\mu_0|\le\kappa\), \(\mu_0\in\{2,3,4,\frac92\}\).

## 5. Gluing

**Lemma 8** (Remark 14 of the paper, with the counting of its Proposition 12). Let \(\mu_0>0\), \(a<b<0\) and \(n\in\{1,2,\dots\}\) be such that for every \(\varphi\) the operator \(h_{\mu_0,\varphi}\) has exactly \(n\) eigenvalues below \(a\) and no spectrum in \([a,b]\). Then there are \(\eta_*,\kappa_*>0\), depending on \(\mu_0,a,b,n\), such that for all reduced fractions \(p/q\), all \(\alpha\) with \(0<\varepsilon=|\alpha-\frac pq|\le\eta_*/q^2\), all \(\mu\) with \(|\mu-\mu_0|\le\kappa_*\), \(\lambda=\pi\mu\sqrt q\,\varepsilon\), and all \(x,y\):

(i) \(\operatorname{spec}(H)\cap\bigl(-2+\pi\varepsilon[a,b]\bigr)=\emptyset\).

(ii) Let \(\mathcal N_M(E)\) be the number of eigenvalues \(\le E\) of the restriction \(H_M\) of \(H\) to \(\ell^2(\{1,\dots,M\})\). For \(E=-2+\pi\varepsilon a\) and for \(E=-2+\pi\varepsilon b\) the difference \(\mathcal N_M(E)-n\,q\varepsilon M\) is bounded for \(M\to\infty\).

*Proof.* This is the proof in Sections 3 to 7.1 of the paper. We list all places where the numbers \(\frac92\), \(E_-=-\frac{77}{1000}\), \(E_+=-\frac{73}{1000}\) and "two eigenvalues" are used, and what replaces them.

1. *Corollary 5 of the paper (robustness).* Let \(e_m(\mu,\varphi)\) be the \(m\)-th min-max value. It is continuous in \((\mu,\varphi)\) and \(2\pi\)-periodic in \(\varphi\), and \(e_n(\mu_0,\varphi)<a\), \(e_{n+1}(\mu_0,\varphi)>b\) for all \(\varphi\). So there is a \(\rho>0\) with \(b+\rho<0\) such that for \(|\mu-\mu_0|\le\kappa_*:=\min(\rho,1,\frac{\mu_0}2)\) and all \(\varphi\) the operator \(h_{\mu,\varphi}\) has exactly \(n\) eigenvalues below \(a-\rho\) and no spectrum in \([a-\rho,b+\rho]\).
2. *Section 3 of the paper.* Instead of \(4\le\mu\le5\) we have \(0<\mu\le\mu_0+1\). The constants \(C\) in Sections 3 to 6 depend now on \(\mu_0,a,b,n\). For \(\mu\) only an upper bound is used there: in \(\lambda\le C\sqrt q\,\varepsilon\) and in \(|V_K|\le C\varepsilon\).
3. *Lemma 11 of the paper (one stationary point).* In (b) and (c) \(I\) is \([a-\rho,b+\rho]\) and \(E_++\rho\) is \(b+\rho<0\); in (c) "at most two" becomes "at most \(n\)". In the proof one takes \(n+1\) orthonormal sequences instead of three. The number \(|E_++\rho|\) enters only through the choice of \(R\) in Step 1.
4. *Section 5.2 of the paper (gluing)*: no change, with \(e\in[a,b]\). This gives (i).
5. *Trial functions, (5.7) and (5.8) of the paper*: \(\mathcal F\) is \(n\)-dimensional.
6. *Proof of Proposition 12 of the paper (label)*: "at most \(2\) linear conditions for each \(K\)" becomes "at most \(n\)". The two bounds for the number of eigenvalues of the restriction to \(\{1,\dots,M\}\) in that proof hold for every \(\alpha\) as in the lemma, rational or not; irrationality is used there only for the existence of the integrated density of states. With \(\frac1\ell=q\varepsilon\) they give \(\mathcal N_M(-2+\pi\varepsilon b)\le nq\varepsilon M+O(1)\) and \(\mathcal N_M(-2+\pi\varepsilon a)\ge nq\varepsilon M+O(1)\). Since \(\mathcal N_M\) is monotone, this is (ii). \(\square\)

## 6. Proof of Theorem 1

Let \(\mu_0\) and \(\kappa\) be as in Corollary 5' and let \(N\ge1\). Let \(\mu_1\in[\mu_0-\kappa,\mu_0+\kappa]\). By Proposition 7 the operators \(h_{\mu_1,\varphi}\) have common gaps \([a_j,b_j]\) with \(n_j\) eigenvalues below, \(n_{j+1}=n_j+2\). We drop the first one and renumber; so \(n_1\ge2\). We apply Lemma 8, with \(\mu_1\) in place of \(\mu_0\), to \([a_j,b_j]\), \(j=1,\dots,N\), and take the smallest of the \(N\) numbers \(\eta_*\) and of the \(N\) numbers \(\kappa_*\). This gives \(\eta(\mu_1),\kappa(\mu_1)>0\) such that (i) and (ii) hold for \(j=1,\dots,N\), if \(\varepsilon\le\eta(\mu_1)/q^2\) and \(|\mu-\mu_1|\le\kappa(\mu_1)\). Finitely many of the intervals \((\mu_1-\kappa(\mu_1),\mu_1+\kappa(\mu_1))\) cover \([\mu_0-\kappa,\mu_0+\kappa]\). Let \(\eta_N\) be the minimum of the corresponding numbers \(\eta(\mu_1)\). We also make \(\eta_N\) so small that \(\eta_N\le\frac1{16}\) and \(2n_N\eta_N<1\) for the finitely many \(\mu_1\).

Let now \(p/q,\alpha,\varepsilon,\mu,\lambda,x,y\) be as in Theorem 1. For one of the finitely many \(\mu_1\) the intervals \(J_j=-2+\pi\varepsilon[a_j,b_j]\), \(j=1,\dots,N\), do not meet the spectrum of \(H\). It remains to show that the spectrum of \(H\) has points between \(J_j\) and \(J_{j+1}\), below \(J_1\) and above \(J_N\).

*Between \(J_j\) and \(J_{j+1}\).* Suppose that this is false. Then \(H\) has no spectrum in \([E_1,E_2]\), \(E_1=-2+\pi\varepsilon a_j\), \(E_2=-2+\pi\varepsilon b_{j+1}\). Let \(H'\) be the operator that we get from \(H\) if we remove the bonds between \(0\) and \(1\) and between \(M\) and \(M+1\). Then \(H'-H\) has rank at most \(4\), and \(H'\) is the direct sum of \(H_M\) and another operator. Suppose that \(H_M\) has more than \(4\) eigenvalues in the open interval \((E_1,E_2)\). Then there is a linear combination \(f\ne0\) of the eigenvectors with \((H'-H)f=0\), and with \(c=\frac{E_1+E_2}2\) we get \(\|(H-c)f\|=\|(H'-c)f\|<\frac{E_2-E_1}2\|f\|\), in contradiction to \(\operatorname{spec}(H)\cap[E_1,E_2]=\emptyset\). So \(\mathcal N_M(E_2)-\mathcal N_M(E_1)\le5\) for all \(M\) (an eigenvalue of \(H_M\) is simple, so at most one eigenvalue is equal to \(E_2\)). But by Lemma 8(ii) this difference is \((n_{j+1}-n_j)q\varepsilon M+O(1)\), and it tends to infinity. This is a contradiction.

*Below \(J_1\).* If \(H\) has no spectrum below \(J_1\), then \(H>-2+\pi\varepsilon b_1\) as a quadratic form, hence also \(H_M\), and \(\mathcal N_M(-2+\pi\varepsilon a_1)=0\) for all \(M\). This contradicts Lemma 8(ii), since \(n_1\ge1\).

*Above \(J_N\).* If \(H\) has no spectrum above \(J_N\), then \(H_M\le-2+\pi\varepsilon a_N\), and \(\mathcal N_M(-2+\pi\varepsilon a_N)=M\). By Lemma 8(ii) this is \(n_Nq\varepsilon M+O(1)\), and \(n_Nq\varepsilon\le n_N\eta_N<\frac12\). This is a contradiction.

So \(J_1,\dots,J_N\) are contained in \(N\) different gaps. Since \(h_{\mu_1,\varphi}\ge-\mu_1\) and \(n_1\ge1\), we have \(a_1>-\mu_1>-5\), so all \(J_j\) are contained in \((-2-5\pi\varepsilon,-2)\).

Let \(\alpha\) be irrational. By Lemma 8(ii) the integrated density of states is equal to \(n_jq\varepsilon=n_j|q\alpha-p|<\frac12\) in the gap that contains \(J_j\), and the \(n_j\) are different. The spectrum is symmetric: conjugation with \(\psi(n)\mapsto(-1)^n\psi(n)\) and the replacement of \(y\) by \(y+\frac12\) transform \(H\) into \(-H\), and the spectrum does not depend on \((x,y)\). So there are \(N\) more gaps, and in these the integrated density of states is \(1-n_j|q\alpha-p|>\frac12\). \(\square\)

## 7. Proof of Corollary 2

We use Theorem 1 with \(\mu_0=2\) and \(\kappa\le\frac14\). (With \(\mu_0=\frac92\) one gets the same statements from the computation in Section 6 of the paper, with \(\eta_N\) in place of \(\eta_0\).)

*Openness.* Let \(\lambda\in\Lambda_N(\alpha)\). There are points \(z_0<m_1<z_1<m_2<\dots<m_N<z_N\) and an \(r>0\) with \(z_i\in\operatorname{spec}(H_\lambda)\) and \(\operatorname{dist}(m_i,\operatorname{spec}(H_\lambda))\ge2r\). If \(|\lambda-\lambda'|<r\), then \(\|H_\lambda-H_{\lambda'}\|<r\). So \(m_i\notin\operatorname{spec}(H_{\lambda'})\), and \(\operatorname{spec}(H_{\lambda'})\) has a point in \((z_i-r,z_i+r)\) for each \(i\), and this point is on the same side of each \(m_l\) as \(z_i\). So \(\lambda'\in\Lambda_N(\alpha)\).

*(a) and (b).* We may assume that \(0<\alpha<1\), because \(H\) depends only on \(\alpha\) modulo \(1\). Let \(a_n\) be the partial quotients, \(p_n/q_n\) the convergents, \(\varepsilon_n=|\alpha-\frac{p_n}{q_n}|\), so \(\frac1{2q_nq_{n+1}}<\varepsilon_n<\frac1{q_nq_{n+1}}\) and \(q_{n+1}\ge a_{n+1}q_n\). Let \(\mathcal N=\{n\ge1:a_{n+1}\ge1/\eta_N\}\). For \(n\in\mathcal N\) we have \(\varepsilon_n<\eta_N/q_n^2\), and by Theorem 1 the interval \(I_n=\{\pi\mu\sqrt{q_n}\,\varepsilon_n:|\mu-2|<\kappa\}\) is contained in \(\Lambda_N(\alpha)\). Since \(I_n\subset(0,\frac94\pi\eta_Nq_n^{-3/2})\), this proves (a).

All elements of \(I_n\) are between \(\frac{7\pi}8\frac1{\sqrt{q_n}q_{n+1}}\) and \(\frac{9\pi}4\frac1{\sqrt{q_n}q_{n+1}}\). Let \(n<m\) be in \(\mathcal N\). Then \(q_m\ge q_{n+1}\) and \(q_{m+1}\ge q_m/\eta_N\ge16q_{n+1}\). So the elements of \(I_m\) are smaller than \(\frac{9\pi}{64}q_{n+1}^{-3/2}\), and those of \(I_n\) are larger than \(\frac{7\pi}8q_{n+1}^{-3/2}\). So the intervals \(I_n\), \(n\in\mathcal N\), are pairwise disjoint. They are contained in \((0,1)\), because \(\frac94\pi\eta_N\le\frac{9\pi}{64}<1\), and in \((t,1)\) if \(q_{n+1}\le t^{-2/3}\). Moreover \(\int_{I_n}\frac{d\lambda}\lambda=\log\frac{2+\kappa}{2-\kappa}\ge\kappa\). So
\[
\int_{\Lambda_N(\alpha)\cap(t,1)}\frac{d\lambda}\lambda\ge\kappa\,\#\{n\in\mathcal N:q_{n+1}\le t^{-2/3}\}.
\]
For almost every \(\alpha\) the set \(\mathcal N\) has a density \(\delta_N>0\) that depends only on \(\eta_N\), and \(\log q_n\le Cn\) for large \(n\) with an absolute constant \(C\) (Birkhoff's theorem for the Gauss map, as in the paper, Section 6.1). This gives (b).

*(c)* Let \(Q=(\frac{3\pi\eta_N}{2\lambda})^{2/3}\), with \(\lambda\) so small that \(Q\) is large. Consider the reduced fractions \(\frac pq\) with \(0<p<q\), \(\frac Q2<q\le Q\), all \(\mu\) with \(|\mu-2|<\kappa\), and \(\alpha=\frac pq\pm\varepsilon\) with \(\varepsilon=\frac\lambda{\pi\mu\sqrt q}\). Then \(q^2\varepsilon\le\frac{\lambda Q^{3/2}}{3\pi/2}=\eta_N\), since \(\mu\ge\frac32\). So \(\lambda\in\Lambda_N(\alpha)\) for the irrational ones among these \(\alpha\). For a fixed \(\frac pq\) they form two intervals of length \(\frac\lambda{\pi\sqrt q}\bigl(\frac1{2-\kappa}-\frac1{2+\kappa}\bigr)\ge\frac{\kappa\lambda}{2\pi\sqrt Q}\), within the distance \(\frac{\eta_N}{q^2}<\frac{4\eta_N}{Q^2}\le\frac1{4Q^2}\) of \(\frac pq\). Different fractions have a distance of at least \(\frac1{Q^2}\), so intervals that belong to different fractions are disjoint. There are at least \(\frac15Q^2\) fractions. So the measure is at least \(\frac{Q^2}5\cdot\frac{\kappa\lambda}{\pi\sqrt Q}=\frac{\kappa\lambda Q^{3/2}}{5\pi}=\frac3{10}\kappa\eta_N=:c_N'\). \(\square\)

## 8. Programs and sanity checks

Folder `many-gaps/`:

- `verify_free_arc.py`: the rigorous program for Proposition 5 (`python3 verify_free_arc.py 2`, and so on); outputs `verify_free_arc_mu2.txt`, `_mu3.txt`, `_mu4.txt`, `_mu9_2.txt`. The last line of each output starts with VERIFIED.
- `ode_check.py` (floating point, not a proof): the angles at \(S\) for 210 phases with another integrator (DOP853). The smallest distance of an angle to \(\beta\) modulo \(\pi\) is 0.177, 0.156, 0.080, 0.041 for \(\mu=2,3,4,\frac92\), larger than \(\gamma\) in each case.
- `arcs.py`, `arcs2.py` (floating point, not a proof): the largest arc that is free of the numbers \(\psi_\pm^{(0)}(S)-\nu\log S\) for all \(\varphi\). Half of its length is 0.177 for \(\mu=2\), 0.179 for \(\mu=2.5\), 0.156 for \(\mu=3\), 0.120 for \(\mu=3.5\), 0.080 for \(\mu=4\), 0.041 for \(\mu=4.5\), 0.006 for \(\mu=5\). The results for \(S=6,8,10,20\) agree up to 0.001, so the true error is much smaller than the bound \(E_S\).
- `check_gaps.py` (floating point): for \(\mu=2\) and \(\mu=4\) the angle of the decaying solution minus \(\nu\log\frac{kS}2+\arg\Gamma(1+i\nu)\) is below 0.0005 modulo \(\pi\) for \(k\le0.003\) and all 48 phases. This agrees with Lemma 6; the limit equation in Step 1 is solved by \(\sqrt z\,K_{i\nu}(z)\).
- `h_eigs2.py` (floating point, 36 phases): for \(\mu=4\) the eigenvalues satisfy \(e_2\le-0.0427\), \(e_3\ge-0.0330\), \(e_4\le-3.67\cdot10^{-4}\), \(e_5\ge-2.85\cdot10^{-4}\) for all these phases. So the first two common gaps are near \(-0.037\) and \(-3.2\cdot10^{-4}\), with 2 and 4 eigenvalues below. The predicted ratio is \(e^{2\pi/\nu}=115.6\).
- `lattice_second_gap.c` (floating point): the operator \(H\) itself with \(\alpha=\frac1N\), \(\lambda=\frac{4\pi}N\), \(N=10^6\), restricted to \(60N\) points. The number of eigenvalues below \(-2+\frac\pi Ne\), divided by \(60\), is \(2.000\) for \(e=-0.042,-0.0375,-0.034\) and \(3.983\) for \(e=-0.00036,-0.00032,-0.00029\) (the error of the count is \(O(1/60)\)), and \(2.40\) and \(3.78\) for \(e=-0.01\) and \(-0.0012\), which are not in a gap.

For \(\mu=2\) the ratio of consecutive gap positions is \(e^{-4\pi}\approx3.5\cdot10^{-6}\), so \(\eta_N\) decreases very fast with \(N\) in this proof. For larger \(\mu\) the gaps are closer to each other.

## 9. What is known, what is new

Sources: only the paper (P192, version 3) is used, at the places that are cited; it is unrefereed and AI-generated, and was audited. Everything else is standard (Prüfer angles, comparison theorem, contraction principle, min-max principle).

As far as we know, no gap at all was known for the cosine skew-shift operator with irrational frequency before the paper; see Section 1.5 of the paper for the literature. The new point here is the number of gaps. It uses that the model operator has infinitely many negative eigenvalues with a geometric law, and that the phases leave a free arc.

## 10. What this does and does not settle

- It strengthens the negative answer to the question of P192 ("no gaps for every \(\lambda\ne0\)"): for almost every \(\alpha\) the number of gaps is not even bounded for small \(\lambda\).
- It gives no gap for a frequency with small partial quotients, no gap for a given pair \((\alpha,\lambda)\), and it does not say that most small couplings have gaps.
- For a fixed pair \((\alpha,\lambda)\) the number of gaps from this construction is finite. Whether the spectrum can have infinitely many gaps, or can be a Cantor set, is open.
- \(\eta_N\) and \(c_N\) are not explicit.
- The computer-assisted step is Proposition 5. It has not been repeated with an independent program.
