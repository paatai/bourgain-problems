# P192, second result: many gaps at small coupling

22 December 2026, second version (the first one, saved at 14:27 UTC, had the statement "at least \(N\) gaps for every \(N\)" without a rate, and used the compactness argument of [P, Lemma 11]). Written by an AI agent; not audited yet; no human has checked it. One step (Proposition 5) uses a computer (ball arithmetic).

**[P]** is the paper `papers/p192-skew-shift-spectral-gaps.tex` (sha256 8f99dddb…, 16 pages; audited, unrefereed, AI-generated). Its theorem gives one gap for the couplings \(\lambda=\pi\mu\sqrt q\,|\alpha-p/q|\), \(\mu\approx\frac92\). Here we get at least \(c\log\frac1\eta-C\) gaps, \(\eta=q^2|\alpha-\frac pq|\), for \(\mu\) near each of the values \(2,3,4,\frac92\). Section 9 lists all places of [P] that are used.

## 0. Statement

For \(\alpha,\lambda,x,y\in\mathbb R\) let
\[
(H\psi)(n)=\psi(n+1)+\psi(n-1)+\lambda\cos\Big(2\pi\big(y+nx+\tfrac{n(n-1)}2\alpha\big)\Big)\psi(n)\qquad\text{on }\ell^2(\mathbb Z).
\]
A *gap* is a bounded connected component of \(\mathbb R\setminus\operatorname{spec}(H)\).

**Theorem 1.** Let \(\mu_0\in\{2,3,4,\frac92\}\). There are absolute constants \(\kappa\in(0,\frac14]\), \(c>0\) and \(C\) with the following property. Let \(\frac pq\) be a reduced fraction, \(q\ge1\), let \(0<\eta:=q^2|\alpha-\frac pq|<1\), and let \(\lambda=\pi\mu\sqrt q\,|\alpha-\frac pq|\) with \(|\mu-\mu_0|\le\kappa\). Then for every \((x,y)\) the spectrum of \(H\) has at least
\[
c\log\frac1\eta-C
\]
gaps that meet the interval \((-2-5\pi|\alpha-\frac pq|,\,-2)\). If \(\alpha\) is irrational, then these gaps can be chosen such that the integrated density of states takes the values \(n_j|q\alpha-p|\) in them, with integers \(n_1<n_2<\dots\), \(n_{j+1}=n_j+2\); and there are as many gaps near \(+2\).

In particular, for every \(N\) there is an \(\eta_N>0\) such that there are at least \(N\) gaps if \(\eta\le\eta_N\).

For irrational \(\alpha\) the spectrum does not depend on \((x,y)\). Let \(G(\alpha,\lambda)\in\{0,1,\dots,\infty\}\) be the number of its gaps, and \(\Lambda_N(\alpha)=\{\lambda>0:G(\alpha,\lambda)\ge N\}\).

**Corollary 2.** Let \(\alpha\) be irrational. The sets \(\Lambda_N(\alpha)\) are open.

(a) If the partial quotients of \(\alpha\) are unbounded, then for every \(N\) the set \(\Lambda_N(\alpha)\) contains a sequence of open intervals that converges to \(0\). So \(G(\alpha,\lambda)\) is unbounded for \(\lambda\to0\). This is true for almost every \(\alpha\).

(b) For every \(N\) there is a \(c_N>0\), and there is an absolute constant \(c'>0\), such that for almost every \(\alpha\)
\[
\liminf_{t\to0}\ \frac1{\log(1/t)}\int_{\Lambda_N(\alpha)\cap(t,1)}\frac{d\lambda}\lambda\ \ge\ c_N\qquad\text{and}\qquad
\limsup_{\lambda\to0}\frac{G(\alpha,\lambda)}{\log\log(1/\lambda)}\ \ge\ c' .
\]

(c) There is an absolute constant \(c''>0\) such that \(\limsup_{\lambda\to0}\frac{G(\alpha,\lambda)}{\log(1/\lambda)}\ge c''\) for all \(\alpha\) in a dense \(G_\delta\) set, namely for all \(\alpha\) with \(q_{n+1}\ge q_n^2\) for infinitely many denominators \(q_n\) of convergents.

(d) For every \(N\) there are \(c_N',\lambda_N>0\) such that for every fixed \(\lambda\in(0,\lambda_N]\) the set of all irrational \(\alpha\in(0,1)\) with \(G(\alpha,\lambda)\ge N\) has measure at least \(c_N'\).

*Idea.* As in [P], near the band edge \(-2\) the operator is glued from copies of \(\pi\varepsilon h_{\mu,\varphi}\), \(\varepsilon=|\alpha-\frac pq|\), where
\[
h_{\mu,\varphi}=-\frac{d^2}{ds^2}+\mu\cos(s^2+\varphi)\qquad\text{on }L^2(\mathbb R),
\]
with all phases \(\varphi\). The potential oscillates fast for large \(|s|\) and acts there like \(-\frac{\mu^2}{8s^2}\). If \(\frac{\mu^2}8>\frac14\), then this is stronger than the critical inverse square potential, so \(h_{\mu,\varphi}\) has infinitely many eigenvalues below \(0\), and they converge to \(0\) geometrically with the ratio \(e^{-2\pi/\nu}\), \(\nu=\sqrt{\mu^2/8-1/4}\). Up to a small error, the position of the small eigenvalues on the logarithmic scale is given by two numbers modulo \(\pi\), the phases of the even and of the odd solution at energy \(0\). If these phases, for all \(\varphi\) together, leave free an arc of \(\mathbb R/\pi\mathbb Z\) that is longer than the error, then all operators \(h_{\mu,\varphi}\) have infinitely many gaps in common. For \(\mu=2,3,4,\frac92\) this is checked by computer. A quantitative version of the gluing argument of [P] shows that \(H\) has the gaps at the distance \(\pi\varepsilon k^2\) from \(-2\) as long as \(k^2\) is larger than a constant times \(\eta^{1/5}\).

## 1. The equation at energy \(-k^2\) for large \(s\)

Let \(\mu>\sqrt2\) and \(\nu=\nu(\mu)=\sqrt{\frac{\mu^2}8-\frac14}>0\). Put \(\theta=s^2+\varphi\), \(v(s)=v_{\mu,\varphi}(s)=\mu\cos\theta\), and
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
Write \(A=e^{2\Phi}\). Since \(\sqrt s\,P=x_2+\frac12x_1\), Lemma 3(c) gives, with derivatives with respect to \(t\),
\[
x_1'=x_2+(A^{-1}-1)(x_2+\tfrac12x_1),
\]
\[
x_2'=-\nu^2x_1-(A-1)\tfrac{\mu^2}8x_1-A\,s^2r\,x_1+A\,k^2s^2x_1-\tfrac12(A^{-1}-1)(x_2+\tfrac12x_1).
\]
(Indeed \(x_1'=(sg'-\frac12g)/\sqrt s=A^{-1}\sqrt sP-\frac12x_1\). And \(x_2'=\sqrt sP+s^{3/2}P'-\frac12\sqrt s\,g'-\frac12x_2\), where \(s^{3/2}P'=-A(\frac{\mu^2}8+s^2r-k^2s^2)x_1\) and \(\sqrt sP-\frac12A^{-1}\sqrt sP-\frac12x_2=\frac14x_1-\frac12(A^{-1}-1)(x_2+\frac12x_1)\); finally \(\frac14-\frac{\mu^2}8=-\nu^2\).)

*The angle.* If \(y\not\equiv0\), then \((x_1,x_2)\ne(0,0)\), and we write \(x_1=\rho\sin\psi\), \(x_2=\nu\rho\cos\psi\) with \(\rho>0\) and a continuous function \(\psi\).

**Lemma 4.** (a) \(\psi'=\nu-\dfrac{k^2s^2e^{2\Phi}}\nu\sin^2\psi+\mathcal R\), where
\(|\mathcal R|\le\overline{\mathcal R}(s):=\frac1\nu\Bigl[(e^{2|\Phi|}-1)\frac{\mu^2}8+e^{2|\Phi|}s^2|r|\Bigr]\). The function \(\overline{\mathcal R}\) does not depend on \(k\) and on the solution.

(b) For \(S>0\) let \(F_S=\frac\mu{4S^2}+\frac{c_2}{S^4}\). Then the integral of \(\overline{\mathcal R}\) over the whole half-line satisfies
\[
\int_{\log S}^\infty\overline{\mathcal R}\,dt\ \le\ E_S:=\frac{e^{2F_S}}\nu\Bigl[\frac{\mu^3/16+c_1}{2S^2}+\frac{c_2\mu^2/4+c_3}{4S^4}\Bigr].
\]

*Proof.* (a) From the definition of \(\psi\) we get \(\nu\rho^2\psi'=x_1'x_2-x_1x_2'\). We insert the two equations. The main terms give \(x_2^2+\nu^2x_1^2=\nu^2\rho^2\), the term with \(k^2\) gives \(-Ak^2s^2x_1^2\), and the other terms give
\[
(A^{-1}-1)(x_2+\tfrac12x_1)^2+(A-1)\tfrac{\mu^2}8x_1^2+A\,s^2r\,x_1^2 .
\]
Here \((x_2+\frac12x_1)^2=\rho^2(\nu\cos\psi+\frac12\sin\psi)^2\le(\nu^2+\frac14)\rho^2=\frac{\mu^2}8\rho^2\) and \(x_1^2\le\rho^2\). The first two terms have opposite signs, and each of them is at most \((e^{2|\Phi|}-1)\frac{\mu^2}8\rho^2\) in modulus. So this is also a bound for their sum.

(b) For \(s\ge S\) we have \(|\Phi(s)|\le F(s):=\frac\mu{4s^2}+\frac{c_2}{s^4}\le F_S\) and \(e^{2|\Phi|}-1\le2F(s)e^{2F_S}\). So \(\overline{\mathcal R}\le\frac{e^{2F_S}}\nu\bigl[\frac{\mu^2}4F(s)+\frac{c_1}{s^2}+\frac{c_3}{s^4}\bigr]\). Now \(\int_S^\infty s^{-2}\frac{ds}s=\frac1{2S^2}\) and \(\int_S^\infty s^{-4}\frac{ds}s=\frac1{4S^4}\). \(\square\)

*The angle at \(S\).* Fix \(S>0\). For a solution \(y\not\equiv0\) of \(y''=(v+k^2)y\) let \(\psi(S)\in\mathbb R/\pi\mathbb Z\) be its angle at the point \(s=S\), that is
\[
\tan\psi(S)=\frac{\nu e^{-\Phi}y}{S\,e^{\Phi}(y'-wy)-\frac12e^{-\Phi}y}\qquad\text{at }s=S. \tag{1}
\]
Numerator and denominator are the coordinates of the image of \((y(S),y'(S))\) under a linear map \(\mathcal A=\mathcal A_{\mu,\varphi,S}\) of \(\mathbb R^2\) with determinant \(\nu S>0\). It depends continuously on \((\mu,\varphi)\), and it does **not** depend on \(k\). So two solutions for the same \(k\) are proportional if and only if their angles at \(S\) are equal modulo \(\pi\).

## 2. The free arc (computer-assisted)

For \(k\ge0\) let \(y_{+}^{(k)},y_-^{(k)}\) be the solutions of \(y''=(v+k^2)y\) on \(\mathbb R\) with
\[
y_+(0)=1,\ y_+'(0)=0;\qquad y_-(0)=0,\ y_-'(0)=1,
\]
and let \(\psi_\pm^{(k)}(S)\) be their angles at \(S\).

*Continuity.* The angle \(\psi_\pm^{(k)}(S)\in\mathbb R/\pi\mathbb Z\) is a continuous function of \((k,\varphi,\mu)\in[0,\infty)\times\mathbb R\times(\sqrt2,\infty)\), also at \(k=0\). Indeed \((y_\pm,y_\pm')(S)\) is the value at \(S\) of the solution of a linear initial value problem on the *compact* interval \([0,S]\), with fixed initial values and with a coefficient \(\mu\cos(s^2+\varphi)+k^2\) that is continuous in all variables; and \(\mathcal A\) is continuous in \((\mu,\varphi)\) and does not depend on \(k\). Nothing happens at \(k=0\), because the behaviour of the solutions for \(s\to\infty\) does not enter in the definition of the angle at \(S\).

**Proposition 5.** Let \((\mu,S,\beta,\gamma)\) be one of the following:

| \(\mu\) | \(S\) | \(\beta\) | \(\gamma\) | \(E_S\) is below |
|---|---|---|---|---|
| 2 | 8 | 1.177 | 1/16 | 0.04898 |
| 3 | 8 | 2.174 | 0.07 | 0.05656 |
| 4 | 10 | 0.189 | 0.05 | 0.04676 |
| 9/2 | 16 | 1.342 | 0.025 | 0.02054 |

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

The program computes \(y_a,y_a',y_b,y_b'\) with Taylor steps of length \(h=\frac1{16}\) for \(s\le8\) and \(h=\frac1{32}\) for \(s>8\), and order \(K=24\). The remainder is controlled as in [P, Lemma 8]: if \(V(s_0+x)=\sum V_ix^i\), \(r=6h\), \(\sum|V_i|r^i\le\mathcal G\) and \(\mathcal Gr^2\le K(K+1)\), then the Taylor coefficients of the solution satisfy \(|U_n|\le Mr^{-n}\) for all \(n\), with \(M=\max_{n\le K}|U_n|r^n\). Here \(\mathcal G=\mu e^{2s_0r+r^2}+1\). (The short proof: \((n+1)(n+2)U_{n+2}=\sum_{i\le n}V_iU_{n-i}\), so \(|U_{n+2}|r^{n+2}\le\frac{r^2\mathcal G}{K(K+1)}M\) by induction if \(n+2>K\); and \(\sum|V_i|r^i\le\mu e^{2s_0r+r^2}+\mu d\), because the power series of \(\cos(a+z)\) in \(z\) has coefficients of modulus at most \(\frac1{n!}\).) Zeros are counted through the signs at the grid points. This is correct, because the potentials are \(\ge-\mu(1+d)\), so two zeros have distance at least \(\pi/\sqrt{\mu(1+d)}>\frac75\), and the program checks that consecutive grid points with a decided sign have a distance of at most \(\frac75\). All quantities except the rational numbers \(\varphi_0,d,\beta,\gamma,S,\mu,h\) are balls (Arb, python-flint 0.9.0, 128 bits).

Results (`many-gaps/verify_free_arc_mu2.txt` and so on; one core): \([0,6.283186]\supset[0,2\pi]\) is covered by intervals \([\varphi_0-d,\varphi_0+d]\) for which all checks succeed.

| \(\mu\) | number of intervals | smallest \(d\) | seconds |
|---|---|---|---|
| 2 | 1230 | 0.000794 | 76 |
| 3 | 1064 | 0.000656 | 67 |
| 4 | 767 | 0.000517 | 65 |
| 9/2 | 7156 | 0.000025 | 1315 |

\(\square\)

**Corollary 5'.** Let \((\mu_0,S,\beta,\gamma)\) be a row of the first table. There is a \(\kappa\in(0,\frac14]\) such that for all \(\mu\) with \(|\mu-\mu_0|\le\kappa\), all \(\varphi\) and both signs \(E_S(\mu)<\gamma\) and (2) holds, with the same \(S,\beta,\gamma\).

*Proof.* The function \((\mu,\varphi)\mapsto\operatorname{dist}(\psi_\pm^{(0)}(S)-\beta,\pi\mathbb Z)\) is continuous and \(2\pi\)-periodic in \(\varphi\), and \(E_S\) is continuous in \(\mu\). At \(\mu=\mu_0\) the function is larger than \(\gamma>E_S\). The claim follows by compactness. \(\square\)

From now on \(\mu_0,S,\beta,\gamma,\kappa\) are fixed, and \(\mathcal M=[\mu_0-\kappa,\mu_0+\kappa]\). So \(\mathcal M\subset[\frac74,\frac{19}4]\).

## 3. The decaying solution for small \(k\)

For \(k>0\) the *decaying solution* \(u_k\) is the solution of \(y''=(v+k^2)y\) on \([0,\infty)\) that is in \(L^2(0,\infty)\); it is unique up to a factor [P, Section 2.2].

**Lemma 6.** For every \(\delta>0\) there are a \(k_*\in(0,1]\) and a function \(\theta_*:\mathcal M\to\mathbb R\) such that the angle \(\psi_{\rm dec}\) of \(u_k\) at \(S\) satisfies
\[
\operatorname{dist}\bigl(\psi_{\rm dec}-\nu\log k-\theta_*(\mu),\ \pi\mathbb Z\bigr)\le E_S(\mu)+\delta\qquad\text{for all }0<k\le k_*,\ \mu\in\mathcal M,\ \varphi\in\mathbb R .
\]

*Proof.* In this proof \(C\) depends only on \(\mathcal M\) and \(S\), and \(C_0\) also on the number \(x_0\in(0,1]\), but not on \(k,\varphi,\mu\). Let \(k\le x_0/S\) and \(s_0=x_0/k\ge S\).

*Step 1: from infinity to \(s_0\).* Put \(z=ks\), \(G(z)=g(z/k)\), \(Q(z)=P(z/k)/k\). By Lemma 3(c), \(Y=(G,Q)^T\) solves \(\frac{dY}{dz}=(B(z)+D(z))Y\) on \([x_0,\infty)\) with
\[
B=\begin{pmatrix}0&1\\1-\frac{\mu^2}{8z^2}&0\end{pmatrix},\qquad
D=\begin{pmatrix}0&e^{-2\Phi}-1\\-(e^{2\Phi}-1)\bigl(\frac{\mu^2}{8z^2}-1\bigr)-e^{2\Phi}\frac r{k^2}&0\end{pmatrix}.
\]
At \(s=z/k\) we have \(|\Phi|\le C\frac{k^2}{z^2}\) and \(\frac{|r|}{k^2}\le C\frac{k^2}{z^4}\). So \(|D(z)|\le C_0\frac{k^2}{z^2}\) and \(\int_{x_0}^\infty|D|\,dz\le C_0k^2\).

Let \(T(z,\zeta)\) be the propagator of \(Y'=BY\) from \(\zeta\) to \(z\). In the coordinates \(G\pm Q\) the matrix \(B\) is \(\operatorname{diag}(1,-1)\) plus a matrix of norm at most \(\frac C{z^2}\). By Gronwall's inequality \(|T(z,\zeta)|\le C_0e^{|z-\zeta|}\) for \(z,\zeta\ge x_0\).

The system \(Y'=BY\) has a solution \(Y_0\) with \(|Y_0(z)|\le C_0e^{-z}\) on \([x_0,\infty)\) and \(|Y_0(x_0)|\ge C_0^{-1}\). (Take \(z_1\ge1\) with \(\int_{z_1}^\infty\frac{\mu^2}{8z^2}dz\le\frac14\) for all \(\mu\in\mathcal M\). On \([z_1,\infty)\) let \(Y_0\) be the fixed point of the contraction \(Y\mapsto\binom1{-1}e^{-z}+\int_z^\infty e^{(z-\zeta)\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)}\binom0{\mu^2/(8\zeta^2)}\,(Y(\zeta))_1\,d\zeta\) in the space with the norm \(\sup_{z\ge z_1}e^z|Y(z)|\). The contraction constant is \(\frac14\), so this norm of \(Y_0\) is at most \(\frac43\sqrt2\), and \(|Y_0(z)|\ge\sqrt2e^{-z}-\frac14\cdot\frac43\sqrt2e^{-z}=\frac23\sqrt2e^{-z}\). Then continue \(Y_0\) to \([x_0,z_1]\).) It depends on \(\mu\), but not on \(k\) and \(\varphi\).

In the space of continuous functions on \([x_0,\infty)\) with the norm \(\|Y\|=\sup_{z\ge x_0}e^z|Y(z)|\) consider the map
\[
Y\mapsto Y_0-\int_z^\infty T(z,\zeta)D(\zeta)Y(\zeta)\,d\zeta .
\]
Since \(|T(z,\zeta)|\,|Y(\zeta)|\le C_0e^{\zeta-z}e^{-\zeta}\|Y\|=C_0e^{-z}\|Y\|\) for \(\zeta\ge z\), it is a contraction with constant \(C_0k^2\le\frac12\) if \(k\) is small. Its fixed point \(Y\) solves \(Y'=(B+D)Y\), and \(\|Y-Y_0\|\le C_0k^2\). It decays like \(e^{-z}\), so \(e^{\Phi}g\) belongs to \(L^2\), and \(Y\) belongs to a multiple of \(u_k\). (It is not zero, since \(Y(x_0)\) is close to \(Y_0(x_0)\).)

At \(s=s_0\) the vector \((\nu x_1,x_2)\) is \(s_0^{-1/2}\bigl(\nu G(x_0),\,x_0Q(x_0)-\frac12G(x_0)\bigr)\). For \(k\to0\) its direction converges, uniformly in \(\varphi\) and \(\mu\), to the direction of \(\bigl(\nu G_0(x_0),x_0Q_0(x_0)-\frac12G_0(x_0)\bigr)\), where \(Y_0=(G_0,Q_0)^T\); the length of this vector is at least \(C_0^{-1}\). Let \(\psi_0=\psi_0(x_0,\mu)\) be the angle of this direction. So for \(k\le k_*(x_0,\delta)\) the angle of \(u_k\) at \(s_0\) differs from \(\psi_0\) by at most \(\frac\delta2\) modulo \(\pi\).

*Step 2: from \(s_0\) to \(S\).* By Lemma 4, with \(t=\log s\),
\[
\Bigl|\psi(s_0)-\psi(S)-\nu\log\frac{s_0}S\Bigr|\le\int_{\log S}^{\log s_0}\overline{\mathcal R}\,dt+\frac{e^{2F_S}k^2}\nu\int_{\log S}^{\log s_0}s^2dt\le E_S+C\,k^2s_0^2=E_S+Cx_0^2 .
\]
(The number \(E_S\) contains the integral of \(\overline{\mathcal R}\) up to infinity, so the bound is the same for all \(s_0\), that is, for all \(k\). The second term has a sign: it makes \(\psi(s_0)-\psi(S)\) smaller. We do not use this.)
We choose first \(x_0\) with \(Cx_0^2\le\frac\delta2\) and then \(k_*\). The claim holds with \(\theta_*(\mu)=\psi_0(x_0,\mu)-\nu\log x_0+\nu\log S\), because \(\nu\log\frac{s_0}S=\nu\log\frac{x_0}{kS}\). \(\square\)

## 4. Infinitely many common gaps

**Proposition 7.** There are \(\sigma\in(0,1]\) and \(\kappa_0\in(0,1]\), and for every \(\mu\in\mathcal M\) there is a \(k_1=k_1(\mu)\in[\kappa_0,1]\), with the following property. Let
\[
k_j=k_1e^{-\pi(j-1)/\nu},\qquad a_j=-e^{\sigma}k_j^2,\qquad b_j=-e^{-\sigma}k_j^2\qquad(j=1,2,\dots).
\]
The intervals \([a_j,b_j]\) are pairwise disjoint. For every \(\varphi\) and every \(j\) the operator \(h_{\mu,\varphi}\) has no spectrum in \([a_j,b_j]\). The number \(n_j\) of its eigenvalues below \(a_j\) is finite and does not depend on \(\varphi\), and \(n_{j+1}=n_j+2\).

*Proof.* The essential spectrum of \(h_{\mu,\varphi}\) is \([0,\infty)\) [P, Lemma 4]. The potential is even. So the eigenfunctions are even or odd, and for \(k>0\) the number \(-k^2\) is an eigenvalue if and only if \(u_k\) is proportional to \(y_+^{(k)}\) or to \(y_-^{(k)}\) on \([0,\infty)\), that is, if and only if
\[
\psi_{\rm dec}=\psi_+^{(k)}(S)\quad\text{or}\quad\psi_{\rm dec}=\psi_-^{(k)}(S)\qquad\text{in }\mathbb R/\pi\mathbb Z. \tag{3}
\]

Let \(\delta=\frac12\min_{\mu\in\mathcal M}(\gamma-E_S(\mu))>0\), and let \(k_*,\theta_*\) be as in Lemma 6. The angles \(\psi_\pm^{(k)}(S)\) depend continuously on \((k,\varphi,\mu)\in[0,1]\times\mathbb R\times\mathcal M\), also at \(k=0\) (Section 2), and are \(2\pi\)-periodic in \(\varphi\). So by Corollary 5' and compactness there is a \(k_{**}\in(0,k_*]\) with
\[
\operatorname{dist}(\psi_\pm^{(k)}(S)-\beta,\pi\mathbb Z)>\gamma\qquad\text{for all }0\le k\le k_{**},\ \mu\in\mathcal M,\ \varphi\in\mathbb R\text{ and both signs}. \tag{4}
\]
Suppose that \(0<k\le k_{**}\) and \(|\nu\log k+\theta_*-\beta+\pi i|\le\delta\) for some \(i\in\mathbb Z\). By Lemma 6, \(\operatorname{dist}(\psi_{\rm dec}-\beta,\pi\mathbb Z)\le E_S+2\delta\le\gamma\). With (4) we see that (3) is false for every \(\varphi\). So \(-k^2\) is not an eigenvalue of \(h_{\mu,\varphi}\), for any \(\varphi\).

Let \(\sigma=\min\bigl(1,\min_{\mathcal M}\frac{2\delta}\nu,\min_{\mathcal M}\frac\pi{2\nu}\bigr)\). The numbers \(\exp\frac{\beta-\theta_*-\pi i}\nu\), \(i\in\mathbb Z\), form a geometric progression with the ratio \(e^{-\pi/\nu}\). Let \(k_1\) be the largest of them with \(e^{\sigma/2}k_1\le k_{**}\). Then \(k_1\ge e^{-\sigma/2-\pi/\nu}k_{**}\ge\kappa_0\) with \(\kappa_0>0\) independent of \(\mu\in\mathcal M\), and the \(k_j\) are the smaller elements of the progression; let \(i_1\) be the index of \(k_1\). If \(-k^2\in[a_j,b_j]\), then \(|\log\frac k{k_j}|\le\frac\sigma2\le\frac\delta\nu\) and \(k\le k_{**}\), so \(-k^2\) is not an eigenvalue. Since \(k_{j+1}^2=e^{-2\pi/\nu}k_j^2\) and \(2\sigma<\frac{2\pi}\nu\), the intervals are disjoint. So \(h_{\mu,\varphi}\) has no spectrum in \([a_j,b_j]\).

The number of eigenvalues below \(a_j<0\) is finite. By the min-max principle the \(m\)-th eigenvalue (or \(0\), if there are fewer than \(m\) negative eigenvalues) is a continuous function of \(\varphi\). It never is in \([a_j,b_j]\). So \(n_j\) does not depend on \(\varphi\).

*Proof of \(n_{j+1}=n_j+2\).* Fix \(\varphi\). The direction of \((u_k(S),u_k'(S))\) is a continuous function of \(k>0\) (Weyl–Titchmarsh theory, as in [P, proof of Lemma 6]). So there is a continuous lift \(\Psi:(0,k_*]\to\mathbb R\) of \(\psi_{\rm dec}\). By Lemma 6, and since \(E_S+\delta<\frac\pi2\), the continuous function \(\Psi(k)-\nu\log k-\theta_*\) stays in one of the disjoint intervals \(m\pi+[-E_S-\delta,E_S+\delta]\), and we may assume that \(m=0\). Since \(\nu\log k_j+\theta_*=\beta-\pi(i_1+j-1)=:\beta_j\) and \(E_S+\delta<\gamma\), we have
\[
|\Psi(k_j)-\beta_j|<\gamma,\qquad|\Psi(k_{j+1})-\beta_j+\pi|<\gamma .
\]
Let \(\Psi_+\) be a continuous lift of \(k\mapsto\psi_+^{(k)}(S)\) on \([k_{j+1},k_j]\). By (4) it has no values in \(\beta+[-\gamma,\gamma]+\pi\mathbb Z\). So we may choose it with values in \((\beta_j-\pi+\gamma,\ \beta_j-\gamma)\). Then \(\Psi-\Psi_+\) is in \((0,\pi)\) at \(k_j\) and in \((-\pi,0)\) at \(k_{j+1}\). Therefore it has a zero in \((k_{j+1},k_j)\), and this gives an eigenvalue with an even eigenfunction in \((-k_j^2,-k_{j+1}^2)\). There is exactly one, because \(\Psi-\Psi_+\) is strictly increasing in \(k\). (Let \(e=-k^2\). For the decaying solution \(\partial_e\frac{u'(S)}{u(S)}=u(S)^{-2}\int_S^\infty u^2>0\), and for \(y_+\) we have \(\partial_e\frac{y'(S)}{y(S)}=-y(S)^{-2}\int_0^Sy^2<0\). So the Prüfer angle at \(S\) of \(u_k\) increases with \(k\), and the one of \(y_+^{(k)}\) decreases. The map \(\mathcal A\) is linear with positive determinant and does not depend on \(k\), so the same holds for the angles \(\psi\). At points with \(u(S)=0\) or \(y(S)=0\) one uses the reciprocal quotients.) In the same way there is exactly one eigenvalue with an odd eigenfunction in \((-k_j^2,-k_{j+1}^2)\). An eigenvalue is simple, so the two are different. They are not in the intervals \([a_j,b_j]\) and \([a_{j+1},b_{j+1}]\), and by (3) there are no other eigenvalues in \((-k_j^2,-k_{j+1}^2)\). Hence \(n_{j+1}=n_j+2\). \(\square\)

## 5. Comparison of the lattice operator with \(h\), with a rate

*Setting of [P, Sections 3 and 4].* We may assume that \(\alpha=\frac pq+\varepsilon\) with \(\varepsilon>0\), because \(H\) does not change if \((\alpha,x,y)\) is replaced by \((-\alpha,-x,-y)\). Let \(\eta=q^2\varepsilon\le\frac1{16}\), \(0<\mu\le5\), \(\lambda=\pi\mu\sqrt q\,\varepsilon\). The unitary map \(\psi(n)\mapsto(-1)^n\psi(n)\) transforms \(H+2\) into \(L+V\), where \(L=D^*D\), \((D\psi)(n)=\psi(n+1)-\psi(n)\), \(V(n)=\lambda\cos(2\pi\theta_n)\). For \(K\in\mathbb Z\) there are a point \(c_K\in\mathbb R\) and a phase \(\varphi_K\in\mathbb R\) such that \(V=V_K+V_K'\),
\[
V_K(n)=\pi\varepsilon\,\mu\cos(s_n^2+\varphi_K),\qquad s_n=\sqrt{\pi\varepsilon}\,(n-c_K). \tag{5}
\]
The \(c_K\) form an arithmetic progression with the step \(\ell=\frac1{q\varepsilon}=\frac q\eta\ge16\). \(\zeta_K\) is a cut-off function with \(0\le\zeta_K\le1\), \(\zeta_K(n)=1\) for \(|n-c_K|\le\frac23\ell\), and \(\zeta_K(n)=0\) for \(|n-c_K|\ge\frac34\ell\). \(A_K=L+\zeta_KV\). Two estimates are proved in [P, Section 4], with absolute constants \(C\) for \(0<\mu\le5\):

- [P, Lemma 9]: \(\bigl|\sum_n\zeta_KV_K'fg\bigr|\le C\sqrt\eta\,(\|Df\|+\sqrt\varepsilon\|f\|)(\|Dg\|+\sqrt\varepsilon\|g\|)\) for all \(f,g\in\ell^2(\mathbb Z)\).
- [P, Lemma 10]: if \(R\ge1\), \(\eta\le\frac1{600}\), and \(f\) is supported in \(\{n:|s_n|\ge R\}\), then \(\bigl|\sum_n\zeta_KV_K|f|^2\bigr|\le\frac CR(\|Df\|^2+\varepsilon\|f\|^2)\).

From \(|V_K|\le C\varepsilon\) and the first estimate we get for small \(\eta\) and all \(f\)
\[
\langle f,A_Kf\rangle\ge\tfrac12\|Df\|^2-C\varepsilon\|f\|^2 . \tag{6}
\]

For a self-adjoint operator \(X\) and \(t\in\mathbb R\) let \(N(X,t)\in\{0,1,\dots,\infty\}\) be the dimension of the range of its spectral projection for \((-\infty,t)\). By the min-max principle \(N(X,t)\ge m\) if there is an \(m\)-dimensional space in the form domain on which \(\langle u,Xu\rangle<t\|u\|^2\) for \(u\ne0\).

**Lemma 8.** There is an absolute constant \(\eta_1\in(0,\frac1{600}]\) such that for \(0<\eta\le\eta_1\), \(\delta:=\eta^{1/5}\), all \(0<\mu\le5\), all \(\frac pq,x,y,K\) and all \(e<-\delta\)
\[
N(h_{\mu,\varphi_K},e-\delta)\ \le\ N(A_K,\pi\varepsilon e)\ \le\ N(h_{\mu,\varphi_K},e+\delta).
\]
For the first inequality there is a space \(\mathcal W_K\) of functions with \(\dim\mathcal W_K=N(h_{\mu,\varphi_K},e-\delta)\) and \(\langle g,A_Kg\rangle<\pi\varepsilon e\|g\|^2\) for \(0\ne g\in\mathcal W_K\), whose elements are supported in \(\{n:|n-c_K|\le2\eta^{1/4}\ell\}\).

*Proof.* We write \(h=h_{\mu,\varphi_K}\), \(v=v_{\mu,\varphi_K}\), \(h_*=\sqrt{\pi\varepsilon}\), and \(\mathfrak h[u]=\|u'\|^2+\int v|u|^2\) for \(u\in H^1(\mathbb R)\). Let \(R=\eta^{-1/4}\ge1\). Then \(\varepsilon\le\eta\), \(\frac1R=\eta^{1/4}\), \(\sqrt\varepsilon R\le\eta^{1/4}\). If \(|s_n|\le2R\), then \(|n-c_K|\le\frac{2R}{\sqrt{\pi\varepsilon}}=\frac2{\sqrt\pi}\eta^{1/4}\ell\le2\eta^{1/4}\ell\), because \(\ell\sqrt\varepsilon=\frac1{q\sqrt\varepsilon}=\eta^{-1/2}\). For \(\eta\le\frac1{600}\) this is less than \(\frac23\ell\), so \(\zeta_K=1\) there. We use two simple facts.

(α) *If \(\tau:\mathbb R\to[0,1]\) is Lipschitz, \(\tau=0\) on \([-R,R]\) and \(|\tau'|\le\frac2R\), then \(\bigl|\int v\tau|u|^2ds\bigr|\le\frac CR\|u\|_{H^1}^2\) for \(u\in H^1(\mathbb R)\).* On \((0,\infty)\) we have \(v=w_0'\) with \(w_0(s)=-\int_s^\infty v\,dr\), and \(|w_0(s)|\le\frac\mu{2s}+\frac\mu{2s^3}\le\frac CR\) for \(s\ge R\) by [P, (2.1)]. So \(\int_R^\infty v\tau|u|^2ds=-\int_R^\infty w_0(\tau|u|^2)'ds\). Since \(v\) is even, the same holds on \((-\infty,-R)\).

(β) *If \(F\) is absolutely continuous with compact support, then \(\bigl|h_*\sum_nF(s_n)-\int F\,ds\bigr|\le h_*\int|F'|ds\).* This is clear on each interval \([s_n,s_{n+1}]\).

*Second inequality.* Let \(\mathcal U\) be the range of the spectral projection of \(A_K\) for \((-\infty,\pi\varepsilon e)\), and let \(\psi\in\mathcal U\), \(\|\psi\|=1\). Then \(\langle\psi,A_K\psi\rangle<\pi\varepsilon e<0\), and (6) gives \(\|D\psi\|^2\le C\varepsilon\). Let \(u\) be the continuous function that is linear between neighbouring points \(s_n\) and satisfies \(u(s_n)=(\pi\varepsilon)^{-1/4}\psi(n)\). Then
\[
\|u'\|^2=\frac{\|D\psi\|^2}{\pi\varepsilon}\le C,\qquad\|u\|^2=1-\tfrac16\|D\psi\|^2\in[1-C\varepsilon,1].
\]
Let \(\vartheta(s)=\min(1,\max(0,\frac{|s|}R-1))\). We split \(1=(1-\vartheta^2)+\vartheta^2\) in the sum with \(V_K\):
\[
\frac1{\pi\varepsilon}\sum_n\zeta_KV|\psi|^2=\underbrace{h_*\sum_nF(s_n)}_{F=v(1-\vartheta^2)|u|^2}+\frac1{\pi\varepsilon}\sum_n\zeta_KV_K|\vartheta(s_n)\psi(n)|^2+\frac1{\pi\varepsilon}\sum_n\zeta_KV_K'|\psi|^2 .
\]
- First term: \(F\) is supported in \([-2R,2R]\), and \(\int|F'|\le CR\), because \(|v'|\le CR\) there. By (β) the term differs from \(\int v(1-\vartheta^2)|u|^2\) by at most \(C\sqrt\varepsilon R\).
- Second term: \(f(n)=\vartheta(s_n)\psi(n)\) satisfies \(\|Df\|\le\|D\psi\|+\frac{h_*}R\|\psi\|\le C\sqrt\varepsilon\). By [P, Lemma 10] the term is at most \(\frac CR\). By (α) also \(|\int v\vartheta^2|u|^2|\le\frac CR\).
- Third term: at most \(C\sqrt\eta\) by [P, Lemma 9].

Together, \(\bigl|\mathfrak h[u]-\frac1{\pi\varepsilon}\langle\psi,A_K\psi\rangle\bigr|\le C(\frac1R+\sqrt\varepsilon R+\sqrt\eta)\le C\eta^{1/4}\). For small \(\eta\) this is at most \(\delta=\eta^{1/5}\). So \(\mathfrak h[u]<e+\delta\le(e+\delta)\|u\|^2\), since \(e+\delta<0\) and \(\|u\|\le1\). The map \(\psi\mapsto u\) is linear and injective. By homogeneity the inequality holds on the whole image of \(\mathcal U\setminus\{0\}\), and \(N(h,e+\delta)\ge\dim\mathcal U\).

*First inequality.* If \(e<-6\), then \(N(h,e-\delta)=0\), because \(h\ge-5\). Let \(-6\le e<-\delta\), let \(\mathcal W\) be the range of the spectral projection of \(h\) for \((-\infty,e-\delta)\), and let \(g\in\mathcal W\), \(\|g\|=1\). Then \(\mathfrak h[g]<e-\delta<0\), and so \(\|g'\|^2\le5\). Let \(\omega(s)=\min(1,\max(0,2-\frac{|s|}R))\) and \(g_R=\omega g\). Since \(|\omega'|\le\frac1R\), we have \(\|g_R'\|^2\le\|g'\|^2+\frac CR\), and by (α) with \(\tau=1-\omega^2\) we have \(\int v|g_R|^2\le\int v|g|^2+\frac CR\). So \(\mathfrak h[g_R]<e-\delta+\frac CR\). Let \(g_*(n)=(\pi\varepsilon)^{1/4}g_R(s_n)\). By Cauchy's inequality and by (β)
\[
\|Dg_*\|^2\le\pi\varepsilon\|g_R'\|^2,\qquad\|g_*\|^2\le\|g_R\|^2+C\sqrt\varepsilon\le1+C\sqrt\varepsilon ,
\]
\[
\frac1{\pi\varepsilon}\sum_n\zeta_KV_K|g_*|^2=h_*\sum_nv(s_n)|g_R(s_n)|^2\le\int v|g_R|^2ds+C\sqrt\varepsilon R,\qquad
\frac1{\pi\varepsilon}\Bigl|\sum_n\zeta_KV_K'|g_*|^2\Bigr|\le C\sqrt\eta .
\]
Hence \(\frac1{\pi\varepsilon}\langle g_*,A_Kg_*\rangle<e-\delta+C\eta^{1/4}\), and \(e\|g_*\|^2\ge e-C\sqrt\varepsilon\). For small \(\eta\) we get \(\langle g_*,A_Kg_*\rangle<\pi\varepsilon e\|g_*\|^2\); in particular \(g_*\ne0\), because for \(g_*=0\) the first inequality would give \(0<e-\delta+C\eta^{1/4}<0\). So \(g\mapsto g_*\) is injective on \(\mathcal W\), and we take \(\mathcal W_K\) as its image. The support of \(g_*\) is contained in \(\{|s_n|\le2R\}\). \(\square\)

## 6. Gluing, with a rate

**Lemma 9.** Let \(\sigma\in(0,1]\). There is a constant \(C_\sigma\ge1\) with the following property. Let \(0<\mu\le5\), \(k\in(0,1]\), \(n\in\{1,2,\dots\}\), and suppose that for every \(\varphi\) the operator \(h_{\mu,\varphi}\) has exactly \(n\) eigenvalues below \(a=-e^\sigma k^2\) and no spectrum in \([a,b]\), \(b=-e^{-\sigma}k^2\). Let \(\frac pq,\alpha,\varepsilon,\eta,\lambda\) be as in Section 5, and suppose that
\[
C_\sigma\,\eta^{1/5}\le k^2 .
\]
Put \(a'=-e^{\sigma/2}k^2\), \(b'=-e^{-\sigma/2}k^2\). Then for all \(x,y\):

(i) \(\operatorname{spec}(H)\cap(-2+\pi\varepsilon[a',b'])=\emptyset\).

(ii) Let \(\mathcal N_M(E)\) be the number of eigenvalues \(\le E\) of the restriction \(H_M\) of \(H\) to \(\ell^2(\{1,\dots,M\})\). For \(E=-2+\pi\varepsilon a'\) and for \(E=-2+\pi\varepsilon b'\) the difference \(\mathcal N_M(E)-n\,q\varepsilon M\) is bounded for \(M\to\infty\).

*Proof.* Constants \(C\) depend only on \(\sigma\). We have \(a<a'<b'<b<0\), and \(d:=\min(a'-a,b-b')=e^{-\sigma}(e^{\sigma/2}-1)k^2\). Let \(\delta=\eta^{1/5}\). If \(C_\sigma\) is large, then \(\eta\le\eta_1\), \(\delta\le\frac d4\), and \(\eta\) is as small as we need.

*The operators \(A_K\).* Let \(e\in[a+\delta,b-\delta]\). Then \(e<-\delta\), \(e-\delta\ge a\) and \(e+\delta\le b\). By Lemma 8, \(n\le N(A_K,\pi\varepsilon e)\le n\). So \(A_K\) has no spectrum in \(\pi\varepsilon[a+\delta,b-\delta)\), and for \(e\in[a',b']\)
\[
\operatorname{dist}(\pi\varepsilon e,\operatorname{spec}A_K)\ge\pi\varepsilon(d-\delta)\ge\frac{\varepsilon k^2}C\qquad\text{for all }K. \tag{7}
\]

(i) This is [P, Section 5.2] with the factor \(k^2\). Let \(E=\pi\varepsilon e\), \(e\in[a',b']\), \(R_K=(A_K-E)^{-1}\); so \(\|R_K\|\le\frac C{\varepsilon k^2}\). Let \(\chi:\mathbb R\to[0,1]\) be smooth with support in \([-\frac23,\frac23]\) and \(\sum_K\chi(t-K)^2=1\), and \(\chi_K(m)=\chi(\frac{m-c_K}\ell)\). So \(\sum_K\chi_K^2=1\), \(\zeta_K=1\) on \(\operatorname{supp}\chi_K\), \(|D\chi_K|\le Cq\varepsilon\), and the second differences of \(\chi_K\) are at most \(C(q\varepsilon)^2\). Let \(\psi=R_K\chi_Kf\). By (6), and since \(E<0\) and \(k\le1\),
\[
\tfrac12\|D\psi\|^2\le\langle\psi,(A_K-E)\psi\rangle+C\varepsilon\|\psi\|^2\le\frac C{\varepsilon k^4}\|\chi_Kf\|^2 .
\]
Let \(\mathcal G=\sum_K\chi_KR_K\chi_K\). Then \((L+V-E)\mathcal G=1+T\), \(T=\sum_KT_K\), \(T_K=[L,\chi_K]R_K\chi_K\), where
\[
([L,\chi_K]\psi)(m)=-(D\chi_K)(m)(D\psi)(m)-(D\chi_K)(m-1)(D\psi)(m-1)-\bigl((D\chi_K)(m)-(D\chi_K)(m-1)\bigr)\psi(m).
\]
So
\[
\|T_Kf\|\le C\Bigl(\frac{q\varepsilon}{\sqrt\varepsilon\,k^2}+\frac{(q\varepsilon)^2}{\varepsilon k^2}\Bigr)\|\chi_Kf\|=\frac{C(\sqrt\eta+\eta)}{k^2}\|\chi_Kf\| .
\]
For each \(m\) at most two of the numbers \((T_Kf)(m)\) are not zero, hence \(\|T\|\le\frac{C\sqrt\eta}{k^2}\le\frac{C\eta^{3/10}}{C_\sigma}<1\), if \(C_\sigma\) is large. So \(L+V-E\) is onto, and since it is self-adjoint and bounded, it is invertible.

(ii) This is the counting of [P, proof of Proposition 12]. *Upper bound.* Let \(\Phi\in\ell^2(\mathbb Z)\) be supported in \(B_M=\{1,\dots,M\}\). Then
\[
\sum_K\langle\chi_K\Phi,A_K\chi_K\Phi\rangle=\sum_K\langle\chi_K\Phi,(L+V)\chi_K\Phi\rangle=\langle\Phi,(L+V)\Phi\rangle+\sum_{K,m}\bigl(\chi_K(m+1)-\chi_K(m)\bigr)^2\operatorname{Re}\bigl(\Phi(m+1)\overline{\Phi(m)}\bigr),
\]
and the last sum is at most \(C(q\varepsilon)^2\|\Phi\|^2=C\eta\varepsilon\|\Phi\|^2\). Suppose that for each \(K\) with \(\operatorname{supp}\chi_K\cap B_M\ne\emptyset\) the function \(\chi_K\Phi\) is orthogonal to the range of the spectral projection of \(A_K\) for \((-\infty,\pi\varepsilon(b-\delta))\), which has dimension \(n\). Then
\[
\langle\Phi,(L+V)\Phi\rangle\ge\bigl(\pi\varepsilon(b-\delta)-C\eta\varepsilon\bigr)\|\Phi\|^2>\pi\varepsilon b'\|\Phi\|^2\qquad(\Phi\ne0),
\]
because \(b-\delta-b'\ge3\delta\) and \(\delta=\eta^{1/5}\) is larger than \(C\eta\). These are at most \(n(\frac M\ell+C)\) linear conditions. So \(\mathcal N_M(-2+\pi\varepsilon b')\le n(\frac M\ell+C)\).

*Lower bound.* For each \(K\) with \([c_K-\frac\ell4,c_K+\frac\ell4]\subset[1,M]\) we take the space \(\mathcal W_K\) of Lemma 8 with \(e=a'\). Its dimension is \(N(h_{\mu,\varphi_K},a'-\delta)\ge n\), since \(a'-\delta\ge a\). If \(2\eta^{1/4}<\frac14\), then the elements of \(\mathcal W_K\) are supported in \((c_K-\frac\ell4,c_K+\frac\ell4)\cap B_M\), where \(\zeta_K=1\). For different \(K\) the supports have a distance of at least \(\frac\ell2\ge8\), so the spaces are orthogonal to each other, also with respect to \(L+V\). So \(\langle g,(L+V)g\rangle<\pi\varepsilon a'\|g\|^2\) on the direct sum, without \(0\), and \(\mathcal N_M(-2+\pi\varepsilon a')\ge n(\frac M\ell-C)\).

Since \(\frac1\ell=q\varepsilon\) and \(\mathcal N_M\) is monotone, (ii) follows. \(\square\)

## 7. Proof of Theorem 1

Let \(\mu\in\mathcal M\), and let \(\sigma,\kappa_0,k_j,a_j,b_j,n_j\) be as in Proposition 7. Let \(\eta<1\), and let \(J\) be the largest integer with \(k_J^2\ge C_\sigma\eta^{1/5}\); if there is none, put \(J=0\). Since \(k_j^2\ge\kappa_0^2e^{-2\pi(j-1)/\nu}\), we have
\[
J\ge\frac\nu{10\pi}\log\frac1\eta-C,
\]
where \(C\) depends only on \(\mathcal M\). We may assume that \(J\ge2\), and that \(\eta\) is so small that \(\lambda=\pi\mu\eta q^{-3/2}<1\); otherwise the claim is trivial for a suitable \(C\).

For \(2\le j\le J\) we have \(n_j\ge2(j-1)\ge2\), and Lemma 9 applies with \(k=k_j\) and \(n=n_j\). So the intervals
\[
I_j=-2+\pi\varepsilon[a_j',b_j'],\qquad a_j'=-e^{\sigma/2}k_j^2,\quad b_j'=-e^{-\sigma/2}k_j^2\qquad(2\le j\le J)
\]
do not meet the spectrum of \(H\). We show that they are in \(J-1\) different gaps.

*Between \(I_j\) and \(I_{j+1}\).* Suppose that \(H\) has no spectrum between \(I_j\) and \(I_{j+1}\). Then \(H\) has no spectrum in \([E_1,E_2]\), \(E_1=-2+\pi\varepsilon a_j'\), \(E_2=-2+\pi\varepsilon b_{j+1}'\). Let \(H'\) be the operator that we get from \(H\) if we remove the bonds between \(0\) and \(1\) and between \(M\) and \(M+1\). Then \(H'-H\) has rank at most \(4\), and \(H'\) is the direct sum of \(H_M\) and another operator. Suppose that \(H_M\) has more than \(4\) eigenvalues in the open interval \((E_1,E_2)\). Then there is a linear combination \(f\ne0\) of the eigenvectors with \((H'-H)f=0\), and with \(E=\frac{E_1+E_2}2\) we get \(\|(H-E)f\|=\|(H'-E)f\|<\frac{E_2-E_1}2\|f\|\), in contradiction to \(\operatorname{spec}(H)\cap[E_1,E_2]=\emptyset\). So \(\mathcal N_M(E_2)-\mathcal N_M(E_1)\le5\) for all \(M\) (the eigenvalues of \(H_M\) are simple, so at most one of them is equal to \(E_2\)). But by Lemma 9(ii) this difference is \((n_{j+1}-n_j)q\varepsilon M+O(1)=2q\varepsilon M+O(1)\), and it tends to infinity. This is a contradiction.

*Below \(I_2\).* If \(H\) has no spectrum below \(I_2\), then \(H>-2+\pi\varepsilon b_2'\) as a quadratic form, hence also \(H_M\), and \(\mathcal N_M(-2+\pi\varepsilon a_2')=0\) for all \(M\). This contradicts Lemma 9(ii), since \(n_2\ge2\).

*Above \(I_J\).* The spectrum of \(\psi\mapsto\psi(\cdot+1)+\psi(\cdot-1)\) is \([-2,2]\), and \(\|V\|_\infty\le\lambda<1\). So \(H\) has spectrum in \([-\lambda,\lambda]\subset(-1,1)\), and this is above \(I_J\).

This proves the first claim, with \(J-1\) gaps: since \(h_{\mu,\varphi}\ge-\mu\) and \(n_2\ge1\), some eigenvalue is below \(a_2\), and we have \(a_2'>a_2>-\mu>-5\), so all \(I_j\) are contained in \((-2-5\pi\varepsilon,-2)\).

Let \(\alpha\) be irrational. By Lemma 9(ii) the integrated density of states is equal to \(n_jq\varepsilon=n_j|q\alpha-p|\) on \(I_j\). The spectrum is symmetric: conjugation with \(\psi(n)\mapsto(-1)^n\psi(n)\) and the replacement of \(y\) by \(y+\frac12\) transform \(H\) into \(-H\), and the spectrum does not depend on \((x,y)\). So there are \(J-1\) different gaps that contain the intervals \(-I_j\). They are above the point of the spectrum in \([-\lambda,\lambda]\), and those that contain the \(I_j\) are below it. \(\square\)

## 8. Proof of Corollary 2

We use Theorem 1 with \(\mu_0=2\), so \(\frac74\le\mu\le\frac94\) for \(|\mu-2|\le\kappa\). Let \(\eta_N\in(0,\frac1{16}]\) be such that Theorem 1 gives at least \(N\) gaps for \(\eta\le\eta_N\).

*Openness.* Let \(\lambda\in\Lambda_N(\alpha)\). There are points \(z_0<m_1<z_1<m_2<\dots<m_N<z_N\) and an \(r>0\) with \(z_i\in\operatorname{spec}(H_\lambda)\) and \(\operatorname{dist}(m_i,\operatorname{spec}(H_\lambda))\ge2r\). If \(|\lambda-\lambda'|<r\), then \(\|H_\lambda-H_{\lambda'}\|<r\). So \(m_i\notin\operatorname{spec}(H_{\lambda'})\), and \(\operatorname{spec}(H_{\lambda'})\) has a point in \((z_i-r,z_i+r)\) for each \(i\), and this point is on the same side of each \(m_l\) as \(z_i\). So \(\lambda'\in\Lambda_N(\alpha)\).

*Notation.* \(H\) depends only on \(\alpha\) modulo \(1\), so let \(0<\alpha<1\). Let \(a_n\) be the partial quotients, \(\frac{p_n}{q_n}\) the convergents, \(\varepsilon_n=|\alpha-\frac{p_n}{q_n}|\), \(\eta_n^*=q_n^2\varepsilon_n\). Then \(\frac1{2q_nq_{n+1}}<\varepsilon_n<\frac1{q_nq_{n+1}}\), \(a_{n+1}q_n\le q_{n+1}\le(a_{n+1}+1)q_n\), and so \(\eta_n^*<\frac{q_n}{q_{n+1}}\le\frac1{a_{n+1}}\).

*(a), and the first part of (b).* Let \(\mathcal N=\{n\ge1:a_{n+1}\ge1/\eta_N\}\). For \(n\in\mathcal N\) the interval \(I_n^*=\{\pi\mu\sqrt{q_n}\,\varepsilon_n:|\mu-2|<\kappa\}\) is contained in \(\Lambda_N(\alpha)\) by Theorem 1, and \(I_n^*\subset(0,\frac94\pi\eta_Nq_n^{-3/2})\). This proves (a); almost every \(\alpha\) has unbounded partial quotients.

All elements of \(I_n^*\) are between \(\frac{7\pi}8\frac1{\sqrt{q_n}q_{n+1}}\) and \(\frac{9\pi}4\frac1{\sqrt{q_n}q_{n+1}}\). Let \(n<m\) be in \(\mathcal N\). Then \(q_m\ge q_{n+1}\) and \(q_{m+1}\ge q_m/\eta_N\ge16q_{n+1}\). So the elements of \(I_m^*\) are smaller than \(\frac{9\pi}{64}q_{n+1}^{-3/2}\), and those of \(I_n^*\) are larger than \(\frac{7\pi}8q_{n+1}^{-3/2}\). So the intervals \(I_n^*\), \(n\in\mathcal N\), are pairwise disjoint. They are contained in \((0,1)\), because \(\frac94\pi\eta_N\le\frac{9\pi}{64}<1\), and in \((t,1)\) if \(q_{n+1}\le t^{-2/3}\). Moreover \(\int_{I_n^*}\frac{d\lambda}\lambda=\log\frac{2+\kappa}{2-\kappa}\ge\kappa\). So
\[
\int_{\Lambda_N(\alpha)\cap(t,1)}\frac{d\lambda}\lambda\ge\kappa\,\#\{n\in\mathcal N:q_{n+1}\le t^{-2/3}\}.
\]
For almost every \(\alpha\) the set \(\mathcal N\) has a density \(\delta_N>0\) that depends only on \(\eta_N\), and \(\log q_n\le C_0n\) for large \(n\) with an absolute constant \(C_0\) (Birkhoff's theorem for the Gauss map, as in [P, Section 6.1]). This gives the first part of (b).

*Second part of (b).* By the theorem of Borel and Bernstein, for almost every \(\alpha\) we have \(a_{n+1}\ge n\) for infinitely many \(n\) and \(a_{n+1}\le n^2\) for all large \(n\). For large \(n\) with \(n\le a_{n+1}\le n^2\) let \(\lambda_n=2\pi\sqrt{q_n}\,\varepsilon_n\). Then \(\eta_n^*\le\frac1n\) and \(\lambda_n\ge\frac\pi{\sqrt{q_n}q_{n+1}}\ge\frac1{n^2q_n^{3/2}}\). So \(\log\frac1{\lambda_n}\le(\frac32C_0+1)n\) for large \(n\), and Theorem 1 gives \(G(\alpha,\lambda_n)\ge c\log n-C\ge c\log\log\frac1{\lambda_n}-C'\). Since \(\lambda_n\to0\), the claim holds with \(c'=c\).

*(c)* Let \(q_{n+1}\ge q_n^2\) and \(\lambda_n=2\pi\sqrt{q_n}\,\varepsilon_n\). Then \(\eta_n^*\le\frac{q_n}{q_{n+1}}\le q_{n+1}^{-1/2}\) and \(\lambda_n\ge\frac\pi{\sqrt{q_n}q_{n+1}}\ge q_{n+1}^{-5/4}\). So \(\log\frac1{\eta_n^*}\ge\frac25\log\frac1{\lambda_n}\), and Theorem 1 gives \(G(\alpha,\lambda_n)\ge\frac{2c}5\log\frac1{\lambda_n}-C\). For every \(m\) the set of all irrational \(\alpha\in(0,1)\) that have an \(n\ge m\) with \(q_{n+1}\ge q_n^2\) is open and dense in the set of irrational numbers. So the set in (c) is a dense \(G_\delta\) set.

*(d)* Let \(Q=(\frac{3\pi\eta_N}{2\lambda})^{2/3}\), with \(\lambda\) so small that \(Q\) is large. Consider the reduced fractions \(\frac pq\) with \(0<p<q\), \(\frac Q2<q\le Q\), all \(\mu\) with \(|\mu-2|<\kappa\), and \(\alpha=\frac pq\pm\varepsilon\) with \(\varepsilon=\frac\lambda{\pi\mu\sqrt q}\). Then \(q^2\varepsilon\le\frac{\lambda Q^{3/2}}{3\pi/2}=\eta_N\), since \(\mu\ge\frac32\). So \(\lambda\in\Lambda_N(\alpha)\) for the irrational ones among these \(\alpha\). For a fixed \(\frac pq\) they form two intervals of length \(\frac\lambda{\pi\sqrt q}\bigl(\frac1{2-\kappa}-\frac1{2+\kappa}\bigr)\ge\frac{\kappa\lambda}{2\pi\sqrt Q}\), within the distance \(\frac{\eta_N}{q^2}<\frac{4\eta_N}{Q^2}\le\frac1{4Q^2}\) of \(\frac pq\). Different fractions have a distance of at least \(\frac1{Q^2}\), so intervals that belong to different fractions are disjoint. There are at least \(\frac15Q^2\) fractions. So the measure is at least \(\frac{Q^2}5\cdot\frac{\kappa\lambda}{\pi\sqrt Q}=\frac{\kappa\lambda Q^{3/2}}{5\pi}=\frac3{10}\kappa\eta_N=:c_N'\). \(\square\)

## 9. All places of [P] that are used

| Place in [P] | Used here in | Dependence on \(\mu\) |
|---|---|---|
| (2.1) in the proof of Lemma 4: \(\lvert\int_s^\infty v\rvert\le\frac\mu{2s}+\frac\mu{2s^3}\) | fact (α) in the proof of Lemma 8 | upper bound |
| Lemma 4: \(\sigma_{\rm ess}(h_{\mu,\varphi})=[0,\infty)\) | Proposition 7 | all \(\mu\ge0\) |
| Section 2.2: the decaying solution, unique, continuous in the energy (Weyl–Titchmarsh theory in the proof of Lemma 6) | Sections 3 and 4 | all \(\mu\) |
| Lemma 8 (one Taylor step) | program for Proposition 5; the proof is repeated above | in the constant \(\mathcal G\), checked by the program |
| Section 3: Gauss sums, stationary points, \(V=V_K+V_K'\), (3.1) to (3.5) | Section 5 | algebra; \(\lambda q^{-1/2}=\pi\varepsilon\mu\) |
| Lemma 9 (the part \(V_K'\) is small as a form) | (6), Lemma 8 | only through \(\lambda\le5\pi\sqrt q\,\varepsilon\) |
| Lemma 10 (\(V_K\) far from \(c_K\)) | Lemma 8 | only through \(\lvert V_K\rvert\le5\pi\varepsilon\) |
| Section 5.2 (gluing) and proof of Proposition 12 (counting) | the proofs are repeated in Lemma 9 above, with the factor \(k^2\) | none |
| Section 6.1: Birkhoff's theorem for the Gauss map, applied to \(\{a_1\ge1/\eta_N\}\) and to \(\log(1+a_1)\) | Corollary 2(b) | none |
| Section 1 and Section 7.1: for irrational \(\alpha\) the spectrum and the integrated density of states do not depend on \((x,y)\) | Theorem 1, Corollary 2 | none |
| Section 1.5: literature | Section 11 | |

*Answer to the question on \(\mu\).* Sections 3 to 6 of [P] assume \(|\mu-\frac92|\le\kappa\) and note \(4\le\mu\le5\). The lower bound \(\mu\ge4\) is used there only in Section 6 (Section 6.1: the elements of \(J_n\) are at least \(2\pi/(\sqrt{q_n}q_{n+1})\), so the \(J_n\) are disjoint; Section 6.2: the choice of \(Q\)). These two computations are done again in Section 8 above, with \(\mu\ge\frac74\). The upper bound \(\mu\le5\) is used in \(\lambda\le5\pi\sqrt q\,\varepsilon\) (Lemma 9), in \(|V_K|\le5\pi\varepsilon\) (Lemma 10 and Lemma 11(a), which is (6) here), in the upper bound for the elements of \(J_n\) (Section 6.1, done again in Section 8 above), and in \(\lambda\le5\pi\eta<2\) (Section 5.3 of [P], not used here). Here \(\mu\in\mathcal M\subset[\frac74,\frac{19}4]\), so \(0<\mu\le5\), and all constants of [P, Lemmas 9 and 10] are absolute. [P, Lemma 11(b),(c)], [P, Corollary 5] and [P, Section 5.3], where the numbers \(\frac92\), \(E_\pm\), \(\rho\) and "two eigenvalues" and a compactness argument enter, are not used any more: Lemma 8 replaces them.

## 10. Programs and sanity checks

Folder `many-gaps/`:

- `verify_free_arc.py`: the rigorous program for Proposition 5 (`python3 verify_free_arc.py 2`, and so on); outputs `verify_free_arc_mu2.txt`, `_mu3.txt`, `_mu4.txt`, `_mu9_2.txt`. The last line of each output starts with VERIFIED.
- `ode_check.py` (floating point, not a proof): the angles at \(S\) for 210 phases with another integrator (DOP853). The smallest distance of an angle to \(\beta\) modulo \(\pi\) is 0.177, 0.156, 0.080, 0.041 for \(\mu=2,3,4,\frac92\), larger than \(\gamma\) in each case.
- `arcs.py`, `arcs2.py` (floating point, not a proof): the largest arc that is free of the numbers \(\psi_\pm^{(0)}(S)-\nu\log S\) for all \(\varphi\). Half of its length is 0.177 for \(\mu=2\), 0.179 for \(\mu=2.5\), 0.156 for \(\mu=3\), 0.120 for \(\mu=3.5\), 0.080 for \(\mu=4\), 0.041 for \(\mu=4.5\), 0.006 for \(\mu=5\). The results for \(S=6,8,10,20\) agree up to 0.001, so the true error is much smaller than the bound \(E_S\).
- `check_gaps.py` (floating point): for \(\mu=2\) and \(\mu=4\) the angle of the decaying solution minus \(\nu\log\frac{kS}2+\arg\Gamma(1+i\nu)\) is below 0.0005 modulo \(\pi\) for \(k\le0.003\) and all 48 phases. This agrees with Lemma 6; the limit equation in Step 1 is solved by \(\sqrt z\,K_{i\nu}(z)\).
- `h_eigs2.py` (floating point, 36 phases): for \(\mu=4\) the eigenvalues satisfy \(e_2\le-0.0427\), \(e_3\ge-0.0330\), \(e_4\le-3.67\cdot10^{-4}\), \(e_5\ge-2.85\cdot10^{-4}\) for all these phases. So the first two common gaps are near \(-0.037\) and \(-3.2\cdot10^{-4}\), with 2 and 4 eigenvalues below. The predicted ratio is \(e^{2\pi/\nu}=115.6\).
- `lattice_second_gap.c` (floating point): the operator \(H\) itself with \(\alpha=\frac1{N_1}\), \(\lambda=\frac{4\pi}{N_1}\), \(N_1=10^6\), restricted to \(60N_1\) points. The number of eigenvalues below \(-2+\frac\pi{N_1}e\), divided by \(60\), is \(2.000\) for \(e=-0.042,-0.0375,-0.034\) and \(3.983\) for \(e=-0.00036,-0.00032,-0.00029\) (the error of the count is \(O(1/60)\)), and \(2.40\) and \(3.78\) for \(e=-0.01\) and \(-0.0012\), which are not in a gap.

## 11. What is known, what is new

Sources: only [P] is used, at the places in the table; it is unrefereed and AI-generated, and was audited. Everything else is standard (Prüfer angles, comparison theorem, contraction principle, min-max principle, the theorem of Borel and Bernstein, Birkhoff's theorem for the Gauss map).

As far as we know, no gap at all was known for the cosine skew-shift operator with irrational frequency before [P]; see [P, Section 1.5] for the literature. The new points here are the number of gaps and the rate. They use that the model operator has infinitely many negative eigenvalues with a geometric law, that the phases leave a free arc, and that the comparison of the lattice operator with the model operator loses only a power of \(\eta\).

## 12. What this does and does not settle

- It strengthens the negative answer to the question of P192 ("no gaps for every \(\lambda\ne0\)"): for almost every \(\alpha\) the number of gaps is not even bounded for small \(\lambda\), and for generic \(\alpha\) it is at least \(c''\log\frac1\lambda\) along a sequence.
- It gives no gap for a frequency with small partial quotients, no gap for a given pair \((\alpha,\lambda)\), and it does not say that most small couplings have gaps.
- For a fixed pair \((\alpha,\lambda)\) the number of gaps from this construction is finite. Whether the spectrum can have infinitely many gaps, or can be a Cantor set, is open.
- The constants \(\kappa,c,C,c_N\) are not explicit. The power \(\eta^{1/5}\) is not optimal.
- The computer-assisted step is Proposition 5. It has not been repeated with an independent program.
