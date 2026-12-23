# P185, energies inside \((-2,2)\): positive Lyapunov exponent at all energies outside a small explicit set, for couplings \(\lambda=A\sqrt{q\,|\alpha-p/q|}\)

Constructor file, 22 December 2026. AI-generated (Grok Bot using Grok Build), not refereed, no human has checked it. Not audited yet.

Notation: \(e(t)=e^{2\pi it}\), \(\|t\|\) is the distance of \(t\in\mathbb R\) to \(\mathbb Z\), \(\sigma_3=\mathrm{diag}(1,-1)\).
\[
(H\psi)(n)=\psi(n+1)+\psi(n-1)+\lambda\cos(2\pi\theta_n)\psi(n),\qquad \theta_n=y+nx+\tfrac{n(n-1)}2\alpha ,
\]
\(L(E)=L_{\alpha,\lambda}(E)\) is the Lyapunov exponent averaged over \((x,y)\in\mathbb T^2\), and
\[
L_*(E)=\frac{\lambda^2}{4(4-E^2)}\qquad(|E|<2)
\]
is the Figotin–Pastur value (the leading term for random potentials with variance \(\lambda^2/2\)).

## 1. Statements

**Theorem D.** There are absolute constants \(A_0,C_0\) with the following property. Let \(q\ge1\), \(0<\rho\le\frac14\) and \(A_1\ge A_0\). There is an \(\varepsilon_0=\varepsilon_0(q,\rho,A_1)>0\) such that for every reduced fraction \(p/q\), every real \(\alpha\) with \(0<\varepsilon:=|\alpha-\frac pq|\le\varepsilon_0\), every
\[
\lambda=A\sqrt{q\varepsilon},\qquad A_0\le A\le A_1,
\]
and **every** energy \(E=2\cos\kappa\), \(0<\kappa<\pi\), with \(\|2q\kappa/\pi\|\ge\rho\):
\[
\Bigl|\frac{L_{\alpha,\lambda}(E)}{L_*(E)}-1\Bigr|\le C_0\,\frac{\log A}{A}. \tag{1.1}
\]
We take \(A_0\) so large that \(C_0\frac{\log A}A\le\frac12\) for \(A\ge A_0\). So \(L(E)\ge\frac12L_*(E)>0\) at all these energies.

The excluded energies form the set \(\mathcal X_\rho(q)=\{2\cos\kappa:\ 0\le\kappa\le\pi,\ \|2q\kappa/\pi\|<\rho\}\). It is a union of \(2q+1\) intervals around the points \(2\cos\frac{\pi m}{2q}\), \(m=0,\dots,2q\). Its Lebesgue measure is at most \(4\pi\rho\), and its measure for the free density of states \(\frac{d\kappa}\pi\) is \(2\rho\).

**Corollary E.**

(a) (\(q=1\)) Let \(0<\rho\le\frac14\), \(A_1\ge A_0\). There is a \(\lambda_0>0\) such that for every \(\lambda\in(0,\lambda_0]\) and **every** \(\alpha\in[\lambda^2/A_1^2,\lambda^2/A_0^2]\):
\[
L_{\alpha,\lambda}(E)\ge\tfrac12L_*(E)\ge\tfrac{\lambda^2}{32}\qquad\text{for all }E\text{ with }2\sin\tfrac{\pi\rho}2\le|E|\le2\cos\tfrac{\pi\rho}2 .
\]
The part of the spectrum at these energies carries at least the part \(1-3\rho\) of the density of states.

(b) In the situation of Theorem D let \(\alpha\) be irrational. Then for almost every \((x,y)\) the operator has no absolutely continuous spectrum in \([-2,2]\setminus\mathcal X_\rho(q)\).

(c) There is a dense \(G_\delta\) set \(\mathcal G\) of irrational frequencies such that for every \(\alpha\in\mathcal G\) and every \(\delta>0\) there are arbitrarily small \(\lambda>0\) (whole intervals of them) with
\[
L_{\alpha,\lambda}(E)\ge(1-\delta)L_*(E)\qquad\text{for all }E\in[-2,2]\setminus\mathcal X,
\]
where \(\mathcal X\) is a finite union of intervals of total length at most \(\delta\), and its measure for the density of states of \(H\) is at most \(\delta\).

*What is not claimed.* Nothing for almost every \(\alpha\) with arbitrarily small couplings, because \(\varepsilon_0\) depends on \(q\) and we have no bound for it. Nothing for energies in \(\mathcal X_\rho(q)\), in particular at \(E=0\), where the exponent does tend to 0 in this regime (`CONSTRUCTOR.md`). Nothing on localization.

**Idea.** As in `CONSTRUCTOR-2-edges.md` the phase \(y\) is made complex, \(2\pi y\to2\pi y+i\tau\). The exponent \(\mathcal L(\tau)\) is convex in \(\tau\). In the interaction picture the cocycle over a cell of length \(\ell=\frac1{q\varepsilon}\) is, up to a small error, a product of three matrices: a Landau–Zener matrix (resonance of the potential with \(e^{2i\kappa n}\)), a diagonal matrix (resonance at frequency 0), and a second Landau–Zener matrix. All three depend on the *same* phase \(z_K=\Gamma_K+i\tau\). For large \(A\) the product is close to a rank one matrix of norm about \(e^{s^2/4}\), \(s=\frac A{2\sin\kappa}\). The rank one structure degenerates only where a certain entire function \(f_1(z)\) vanishes. Its zeros are isolated points of the \(z\)-plane. So on most horizontal lines \(\operatorname{Im}z=\tau\) there is no zero at all, and the cocycle is uniformly hyperbolic there with rate \(\frac1\ell(\frac{s^2}4-O(s\log s))\). An upper bound at \(\tau=1\) and convexity give the lower bound at \(\tau=0\).

## 2. Preparations

**2.1 Reductions.** \(L\) does not change if \(\alpha\) is replaced by \(-\alpha\) (replace \((x,y)\) by \((-x,-y)\)), nor if \(E\) is replaced by \(-E\) (multiply \(\psi\) by \((-1)^n\) and replace \(y\) by \(y+\frac12\)). So let
\[
\alpha=\tfrac pq+\varepsilon,\quad\varepsilon>0,\qquad \frac{q\kappa}\pi=h+\varrho,\quad h\in\mathbb Z,\qquad \tfrac\rho2\le\varrho\le\tfrac12-\tfrac\rho2 .
\]
Indeed \(\|2q\kappa/\pi\|\ge\rho\) means \(\frac\rho2\le|\varrho|\le\frac12-\frac\rho2\) for the signed distance \(\varrho\) of \(q\kappa/\pi\) to the nearest integer, and \(E\to-E\) changes \(\kappa\) to \(\pi-\kappa\) and \(\varrho\) to \(-\varrho\). Put
\[
\ell=\frac1{q\varepsilon},\qquad \vartheta=\frac\kappa\pi=\frac{h+\varrho}q,\qquad s=\frac A{2\sin\kappa},\qquad\text{so that } \ell L_*(E)=\frac{s^2}4 .
\]
We have \(\frac{A_0}2\le s\le s_1:=A_1/(2\sin\frac{\pi\rho}{2q})\).

*Constants.* \(C,c\) are absolute. \(C_1\) may depend on \(q,\rho,A_1\). \(C_{1,T}\) may also depend on \(T\). They change from line to line. Nothing depends on \(x,y,K\) (below), or on \(\tau\in[-1,1]\).

**2.2 Convexity.** For \(\tau\in\mathbb R\) let \(M_n(x,y;\tau)\) be the transfer matrices of \(\psi(n+1)+\psi(n-1)+V_\tau(n)\psi(n)=E\psi(n)\), \(V_\tau(n)=\lambda\cos(2\pi\theta_n+i\tau)\), and \(\mathcal L(\tau)=\lim\frac1n\iint\log\|M_n\|\,dx\,dy\). The limit exists by subadditivity. For fixed \(x\) the entries of \(M_n\) are trigonometric polynomials in \(y+\frac{i\tau}{2\pi}\). So \(\log\|M_n\|\ge0\) is subharmonic and 1-periodic in \(y\), and its mean over \(y\) is a convex function of \(\tau\). Hence \(\mathcal L\) is convex, and \(\mathcal L(0)=L(E)\).

**2.3 Interaction picture.** Write \(\psi(m)=ae^{i\kappa m}+be^{-i\kappa m}\) for \(m=n,n+1\), \(u_n=(a,b)^T\). The change of variables \((\psi(n+1),\psi(n))\leftrightarrow u_n\) is bounded with bounded inverse, uniformly in \(n\). The equation becomes
\[
u_n=(1+W_n)u_{n-1},\qquad W_n=iv_n\begin{pmatrix}1&e(-\vartheta n)\\-e(\vartheta n)&-1\end{pmatrix},\qquad v_n=\frac{V_\tau(n)}{2\sin\kappa}.
\tag{2.1}
\]
(With \(d=(a_n-a_{n-1})e^{i\kappa n}=-(b_n-b_{n-1})e^{-i\kappa n}\), which expresses that \(\psi(n)\) is the same, the equation gives \(2i\sin\kappa\,d=-V_\tau(n)\psi(n)\).) The matrix in (2.1) has trace and determinant 0, so \(\det(1+W_n)=1\).

**2.4 Gauss sums.** Let \(\xi=qx+\frac{(q-1)p}2\), \(\beta_j=\frac1q\sum_{n=0}^{q-1}e\bigl(\frac{pn(n-q)}{2q}-\frac{nj}q\bigr)\) (periodic in \(j\) with period \(q\); the summand is \(q\)-periodic in \(n\)). Then \(e(nx+\frac{n(n-1)}{2q}p)=\sum_{j\bmod q}\beta_je(\frac{n(\xi+j)}q)\). Put
\[
c_K=\tfrac12-\frac{\xi+K}{q\varepsilon}\ (K\in\mathbb Z),\qquad \psi_j(n)=\tfrac\varepsilon2(n-c_K)^2+\tfrac{nj}q,\qquad J=\{j\in\mathbb Z:-\tfrac q2<j\le\tfrac q2\}.
\]
Completing the square gives for every \(K\) and all \(n\in\mathbb Z\)
\[
e(\theta_n)=e\bigl(y-\tfrac\varepsilon2c_K^2\bigr)\sum_{j\in J}\beta_{K+j}\,e(\psi_j(n)). \tag{2.2}
\]
Replacing \(n\) by \(n+r\) in the definition of \(\beta_j\) gives \(\beta_{j-pr}=\beta_j\,e\bigl(\frac{rj}q-\frac{pr(r-q)}{2q}\bigr)\). Hence all \(|\beta_j|\) are equal, and by Parseval \(|\beta_j|=q^{-1/2}\). Write \(\beta_j=q^{-1/2}e^{ib_j}\). If \(pr\equiv h\) mod \(q\), the same formula at \(j\) and at \(j+h\) gives
\[
b_{j+h}+b_{j-h}-2b_j\equiv-\frac{2\pi rh}q\pmod{2\pi}\qquad\text{for all }j. \tag{2.3}
\]
So this second difference does not depend on \(j\). Let
\[
\Gamma_K=2\pi\bigl(y-\tfrac\varepsilon2c_K^2\bigr)+b_K,\qquad z_K=\Gamma_K+i\tau .
\]
Since \(\frac\lambda{4\sin\kappa}=\frac s2\sqrt{q\varepsilon}\), (2.2) gives
\[
v_n=\frac{s\sqrt\varepsilon}2\sum_{j\in J}\sum_{\sigma=\pm1}e^{i\sigma(z_K+b_{K+j}-b_K)}\,e(\sigma\psi_j(n)). \tag{2.4}
\]

**2.5 Resonances.** The cell \(\mathcal C_K\) is the set of all integers in \((c_K-\frac\ell2,c_K+\frac\ell2]\). Since \(c_{K-1}=c_K+\ell\), the cells are a partition of \(\mathbb Z\), and the right neighbour of \(\mathcal C_K\) is \(\mathcal C_{K-1}\). By (2.4) the entries of \(W_n\) are sums of terms \(\sqrt\varepsilon A_\nu e(\varphi_\nu(n))\), at most \(8q\) in all, with \(|A_\nu|\le C_1\) and
\[
\varphi_\nu(n)=\sigma\psi_j(n)+\varsigma\vartheta n,\qquad \varsigma=0\text{ (diagonal)},\quad \varsigma=-1\text{ (entry 12)},\quad\varsigma=+1\text{ (entry 21)}.
\]
Let \(\dot\varphi_\nu(n)=\varphi_\nu(n)-\varphi_\nu(n-1)=\sigma(f+\frac jq)+\varsigma\frac{h+\varrho}q\), \(f=\varepsilon(n-\frac12-c_K)\). This is an integer only if \(f\in\frac1q\mathbb Z\) (\(\varsigma=0\)) or \(f\in\pm\frac\varrho q+\frac1q\mathbb Z\) (\(\varsigma\neq0\)). So all resonances (real points \(n-\frac12\)) are in the set \(\{c_{K'},c_{K'}\pm\varrho\ell:K'\in\mathbb Z\}\), and \(\|\dot\varphi_\nu(n)\|\) is \(\varepsilon\) times the distance of \(n-\frac12\) to the resonance points of \(\nu\). In the cell \(\mathcal C_K\) there are three of them:
\[
n_+=c_K-\varrho\ell\;<\;n_0=c_K\;<\;n_-=c_K+\varrho\ell .
\]
Their mutual distances, their distances to the ends of the cell, and the distances of the points of the cell to all resonance points outside are at least \(\frac{\rho\ell}2-1\). With \(r(n)=\min_\bullet|n-n_\bullet|\) we get for small \(\varepsilon\)
\[
\|\dot\varphi_\nu(n)\|\ge\tfrac\rho5\,\varepsilon\,r(n)\qquad(n\in\mathcal C_K,\ r(n)\ge\varepsilon^{-1/2},\text{ all }\nu). \tag{2.5}
\]
The terms that are resonant at the three points are the following (use \(0<2\varrho<1\)).

- At \(n_0\): \(\varsigma=0\), \(j=0\), \(\sigma=\pm1\).
- At \(n_+\): \(j=j_+\equiv-h\), with \((\sigma,\varsigma)=(1,1)\) and \((-1,-1)\). For integers \(n\): \(\psi_{j_+}(n)+\vartheta n\equiv\frac\varepsilon2(n-n_+)^2+\frac\varrho qc_K-\frac{\varrho^2\ell}{2q}\) mod 1.
- At \(n_-\): \(j=j_-\equiv h\), with \((\sigma,\varsigma)=(1,-1)\) and \((-1,1)\). For integers \(n\): \(\psi_{j_-}(n)-\vartheta n\equiv\frac\varepsilon2(n-n_-)^2-\frac\varrho qc_K-\frac{\varrho^2\ell}{2q}\) mod 1.

(For \(n_+\): \(\frac{j_+}q+\vartheta\equiv\frac\varrho q\); insert \(n=m+c_K-\varrho\ell\) and use \(\varepsilon\ell=\frac1q\).) Put
\[
z_K^+=z_K+b_{K+j_+}-b_K+2\pi\Bigl(\frac\varrho qc_K-\frac{\varrho^2\ell}{2q}\Bigr),\qquad z_K^-=z_K+b_{K+j_-}-b_K-2\pi\Bigl(\frac\varrho qc_K+\frac{\varrho^2\ell}{2q}\Bigr).
\]
Both have imaginary part \(\tau\), and by (2.3)
\[
z_K^++z_K^-=2z_K+\chi',\qquad \chi'\in\mathbb R\ \text{independent of }K,x,y,\tau. \tag{2.6}
\]
This is the main point. With \(t=\sqrt\varepsilon(n-n_\bullet)\) the resonant part of \(W_n\) near \(n_\bullet\) is \(\sqrt\varepsilon B_\bullet(t)\), where
\[
B_+=\frac{is}2\begin{pmatrix}0&e^{-iz_K^+}e^{-i\pi t^2}\\-e^{iz_K^+}e^{i\pi t^2}&0\end{pmatrix},\quad
B_0=\frac{is}2\bigl(e^{iz_K}e^{i\pi t^2}+e^{-iz_K}e^{-i\pi t^2}\bigr)\sigma_3,\quad
B_-=\frac{is}2\begin{pmatrix}0&e^{iz_K^-}e^{i\pi t^2}\\-e^{-iz_K^-}e^{-i\pi t^2}&0\end{pmatrix}.
\]

## 3. The matrix of one cell

For \(T\ge1\) let \(\mathcal U_\bullet^T\) be the solution operator from \(t=-T\) to \(t=T\) of \(u'=B_\bullet(t)u\).

**Lemma 1.** Let \(T_K^{\rm ex}=\prod_{n\in\mathcal C_K}(1+W_n)\) (larger \(n\) on the left). There are real numbers \(\chi_1,\dots,\chi_4\), which depend on \(\varepsilon,T,q,\kappa,A\) but not on \(K,x,y,\tau\), such that for \(|\tau|\le1\), \(T\ge C_1\) and \(\varepsilon\le\varepsilon_1(T,q,\rho,A_1)\)
\[
\|T_K^{\rm ex}-T_K\|\le\frac{C_1}T+C_{1,T}\sqrt\varepsilon,\qquad T_K=e^{i\chi_4\sigma_3}\,\mathcal U_-^T\,e^{i\chi_3\sigma_3}\,\mathcal U_0^T\,e^{i\chi_2\sigma_3}\,\mathcal U_+^T\,e^{i\chi_1\sigma_3}.
\]

*Proof.* It uses that \(\|\mathcal U_\bullet^T\|\le C_1\) uniformly in \(T\); for \(\bullet=0\) this is clear, for \(\bullet=\pm\) it is part of Lemma 2.

*Two facts on sums.* Let \(g(f)=(1-e(-f))^{-1}=\frac12-\frac i2\cot\pi f\). For a phase \(\varphi\) with \(\dot\varphi(n)=\varphi(n)-\varphi(n-1)\) and \(\ddot\varphi=\pm\varepsilon\), \(\pm2\varepsilon\) or 0,
\[
e(\varphi(n))g(\dot\varphi(n))-e(\varphi(n-1))g(\dot\varphi(n-1))=e(\varphi(n))\bigl[1+O(|g(\dot\varphi(n))-g(\dot\varphi(n-1))|)\bigr],\quad |\Delta g|\le\frac{C\varepsilon}{\|\dot\varphi\|^2}. \tag{3.1}
\]
So sums of \(e(\varphi(n))\) over an interval on which \(\|\dot\varphi\|\ge\omega\), \(\omega\ge4\varepsilon\), and \(\dot\varphi\) is monotone without passing an integer are bounded by \(C/\omega\) (the sum of the \(|\Delta g|\) is at most \(\sum_{k\ge0}C\varepsilon(\omega+k\varepsilon)^{-2}\)). If \(\ddot\varphi=\pm2\varepsilon\), then in an interval of length \(\le\ell+1\) there are at most \(C\) points where \(\dot\varphi\in\mathbb Z\). Remove the \(\varepsilon^{-1/2}\)-neighbourhoods of these points and use the bound with \(\omega=c\varepsilon^{1/2}\). So
\[
\Bigl|\sum_{n\in I}e(\varphi(n))\Bigr|\le C\varepsilon^{-1/2}\qquad(\ddot\varphi=\pm2\varepsilon,\ |I|\le\ell+1). \tag{3.2}
\]

*Step 1: windows.* Let \(I_\bullet=\{n:|n-n_\bullet|\le T/\sqrt\varepsilon\}\). For small \(\varepsilon\) these three windows are disjoint and lie in the cell. In \(I_\bullet\) write \(W_n=\sqrt\varepsilon B_\bullet(t_n)+\sqrt\varepsilon Z_n\), \(t_n=\sqrt\varepsilon(n-n_\bullet)\). For the terms in \(Z_n\) we have \(\|\dot\varphi_\nu\|\ge\frac\rho{5q}\) in \(I_\bullet\) for small \(\varepsilon\). So \(S_n=\sqrt\varepsilon\sum_{m\le n,m\in I_\bullet}Z_m\) satisfies \(|S_n|\le C_1\sqrt\varepsilon\). For \(\tilde u_n=(1-S_n)u_n\)
\[
(1-S_n)(1+W_n)(1-S_{n-1})^{-1}=1+\bigl(\sqrt\varepsilon B_\bullet(t_n)-S_nW_n\bigr)(1-S_{n-1})^{-1}=1+\sqrt\varepsilon B_\bullet(t_n)+O(C_1\varepsilon).
\]
There are at most \(2T/\sqrt\varepsilon+1\) steps of size \(\sqrt\varepsilon\). So \(\prod_{I_\bullet}(1+W_n)=\mathcal U_\bullet^T+O(C_{1,T}\sqrt\varepsilon)\).

*Step 2: between the windows, first transformation.* Outside of the windows \(r(n)\ge T/\sqrt\varepsilon\). Let \(Q_n\) be the matrix that arises from \(W_n\) if every term \(\sqrt\varepsilon A_\nu e(\varphi_\nu(n))\) is multiplied by \(g(\dot\varphi_\nu(n))\). By (2.5) and (3.1)
\[
|Q_n|\le\frac{C_1}{\sqrt\varepsilon\,r(n)}\le\frac{C_1}T,\qquad Q_n-Q_{n-1}=W_n+E_n,\qquad |E_n|\le\frac{C_1}{\sqrt\varepsilon\,r(n)^2}.
\]
Let \(w_n=(1-Q_n)u_n\). Since \((1-Q_n)(1+W_n)=(1-Q_{n-1})-E_n-Q_nW_n\),
\[
w_n=(1-Q_nW_n+E_n')w_{n-1},\qquad |E_n'|\le C(|E_n|+|W_n||Q|^2)\le\frac{C_1}{\sqrt\varepsilon\,r(n)^2},\qquad\sum_n|E_n'|\le\frac{C_1}T .
\]
(Here \(|Q|=\max(|Q_n|,|Q_{n-1}|)\) and \(|W_n|\le C_1\sqrt\varepsilon\).)

*Step 3: the second order term.* We have \(|Q_nW_n|\le C_1/r(n)\). The entries of \(Q_nW_n\) are sums of terms \(\varepsilon A_\nu A_\mu g(\dot\varphi_\nu(n))e(\varphi_\nu(n)+\varphi_\mu(n))\). Call a pair \((\nu,\mu)\) *paired* if \(j=j'\), \(\sigma'=-\sigma\) and \(\varsigma+\varsigma'=0\). Then the phase is 0. Paired terms occur only in the diagonal entries. With \(f_j=f+\frac jq\) and \(g(f)+g(-f)=1\) they are
\[
\text{entry 11: }\ \frac{s^2\varepsilon}4\sum_{j\in J}\Bigl(-\bigl[g(f_j)+g(-f_j)\bigr]+\bigl[g(f_j-\vartheta)+g(-f_j-\vartheta)\bigr]\Bigr)=id_n,\qquad \text{entry 22: }-id_n,
\]
\[
d_n=\frac{s^2\varepsilon}8\sum_{j\in J}\bigl(\cot\pi(\vartheta-f_j)+\cot\pi(\vartheta+f_j)\bigr)\in\mathbb R .
\]
(The factors \(e^{\pm iz_K}\) cancel. The first bracket comes from \(Q_{11}W_{11}\) with \(i\cdot i=-1\), the second from \(Q_{12}W_{21}\) with \(i\cdot(-i)=1\). The real parts \(-1+1\) cancel.) So the paired part is \(D_n=id_n\sigma_3\), it does not depend on \(y,\tau\), and \(|d_n|\le C_1/r(n)\). Let \(U_n=Q_nW_n-D_n\) be the unpaired part. Its terms are of two kinds.

- \(\sigma'=-\sigma\): the frequency \(\dot\varphi_\nu+\dot\varphi_\mu\) is the constant \(\sigma\frac{j-j'}q\), \(j\ne j'\) (diagonal entries), or \(\sigma\frac{j-j'}q\mp\frac{h+\varrho}q\) (off-diagonal entries). It has distance at least \(\frac\rho{2q}\) from \(\mathbb Z\). All partial sums of the exponentials are at most \(C_1\).
- \(\sigma'=\sigma\): \(\ddot\varphi_\nu+\ddot\varphi_\mu=\pm2\varepsilon\), and (3.2) bounds the partial sums by \(C\varepsilon^{-1/2}\).

The coefficients \(\varepsilon A_\nu A_\mu g(\dot\varphi_\nu(n))\) are bounded by \(C_1/r(n)\), and by (3.1) their variation over a set \(\{r\ge r_0\}\) of the kind below is at most \(C_1/r_0\). The complement of the windows in the cell consists of four intervals. Divide the two inner ones at their midpoints. This gives six intervals \(\mathcal H\), each with one end next to a window ("near end") and a far end, and \(r(n)\) is the distance to the centre of this window and monotone in \(\mathcal H\). By partial summation the sum of \(U_m\) over all \(m\in\mathcal H\) between \(n\) and the far end is at most \(\frac{C_1}{\sqrt\varepsilon\,r(n)}\). Let \(R_n\) be this sum over \(m\le n\) if the far end is the left end of \(\mathcal H\), and minus the sum over \(m>n\) if the far end is the right end. Then \(R_n-R_{n-1}=U_n\) and \(|R_n|\le\frac{C_1}{\sqrt\varepsilon\,r(n)}\le\frac{C_1}T\) (for \(R_{n-1}\) at the near end as well). For \(w_n'=(1+R_n)w_n\)
\[
(1+R_n)(1-D_n-U_n+E_n')(1+R_{n-1})^{-1}=1-D_n+E_n'',\qquad |E_n''|\le C\bigl(|R|(|D_n|+|U_n|)+|E_n'|\bigr)\le\frac{C_1}{\sqrt\varepsilon\,r(n)^2},
\]
so \(\sum_{\mathcal H}|E_n''|\le\frac{C_1}T\). Since \(d_n\) is real and \(\sum d_n^2\le C_1\sqrt\varepsilon/T\), we get \(\prod_{\mathcal H}(1-D_n+E_n'')=\exp(-i\sigma_3\sum_{\mathcal H}d_n)+O(C_1/T)\). The transformations \(1-Q\) and \(1+R\) at the ends of \(\mathcal H\) are \(1+O(C_1/T)\). So
\[
\prod_{\mathcal H}(1+W_n)=\exp\Bigl(-i\sigma_3\sum_{\mathcal H}d_n\Bigr)+O(C_1/T).
\]
Finally \(d_n\) is a function of \(n-c_K\) with \(|d_n|\le\frac{C_1}{r(n)}\) and variation at most \(C_1\sqrt\varepsilon/T\) on \(\mathcal H\), and the ends of \(\mathcal H\) have fixed positions relative to \(c_K\) up to rounding. So \(\sum_{\mathcal H}d_n\) differs from an integral that does not depend on \(K,x,y\) by at most \(C_1\sqrt\varepsilon/T\). Steps 1 to 3 give the lemma. \(\square\)

**Lemma 2 (Landau–Zener).** Let \(\mathcal U^T=\begin{pmatrix}a_T&b_T\\\bar b_T&\bar a_T\end{pmatrix}\) be \(\mathcal U_+^T\) for \(z_K^+=0\). Then \(|a_T|^2-|b_T|^2=1\), and \(|a_T|\to e^{s^2/8}\) as \(T\to\infty\), uniformly for \(s\) in compact subsets of \((0,\infty)\). Moreover
\[
\mathcal U_+^T=\begin{pmatrix}a_T&b_Te^{-iz_K^+}\\\bar b_Te^{iz_K^+}&\bar a_T\end{pmatrix},\qquad \mathcal U_-^T=\begin{pmatrix}\bar a_T&-\bar b_Te^{iz_K^-}\\-b_Te^{-iz_K^-}&a_T\end{pmatrix}.
\]

*Proof.* For \(z_K^+=0\) the system is \(w_1'=\frac{is}2e^{-i\pi t^2}w_2\), \(w_2'=-\frac{is}2e^{i\pi t^2}w_1\). It preserves \(|w_1|^2-|w_2|^2\) and commutes with \((w_1,w_2)\to(\bar w_2,\bar w_1)\). This gives the form of \(\mathcal U^T\). The formula for \(\mathcal U_+^T\) follows by conjugation with \(\mathrm{diag}(e^{-iz/2},e^{iz/2})\). For \(z_K^-=0\) the matrix \(B_-\) is \(\sigma_3\overline{B_+}\sigma_3\), so \(\mathcal U_-^T=\sigma_3\overline{\mathcal U^T}\sigma_3\), and again one conjugates.

It remains to find \(|a_T|\). The system gives \(w_1''+2\pi itw_1'-\frac{s^2}4w_1=0\). Let \(\nu=\frac{s^2}{8\pi}\) and
\[
w_1(t)=\int_{\mathcal P}e^{i\xi t+i\xi^2/4\pi}\,\xi^{-1+i\nu}\,d\xi ,
\]
where \(\mathcal P\) comes from \(-e^{i\pi/4}\infty\), passes below 0 and goes to \(e^{i\pi/4}\infty\), and \(\arg\xi\) goes from \(-\frac{3\pi}4\) to \(\frac\pi4\). Differentiation under the integral and one integration by parts show that this is a solution: \(2\pi itw_1'=\int e^{i\xi t+i\xi^2/4\pi}(\xi^2+2\pi\nu)\xi^{-1+i\nu}d\xi\), \(w_1''=-\int e^{i\xi t+i\xi^2/4\pi}\xi^{1+i\nu}d\xi\), and \(2\pi\nu=\frac{s^2}4\). Further \(w_1'(t)=i\int_{\mathcal P}e^{i\xi t+i\xi^2/4\pi}\xi^{i\nu}d\xi\) and \(i\xi t+\frac{i\xi^2}{4\pi}=\frac i{4\pi}(\xi-\xi_0)^2-i\pi t^2\), \(\xi_0=-2\pi t\).

*\(t\to-\infty\).* The line \(\xi_0+e^{i\pi/4}\mathbb R\), \(\xi_0>0\), passes below 0, so \(\mathcal P\) can be moved to it. This gives \(|w_1(t)|\le\frac C{|t|}\) and \(|w_1'(t)|=2\pi+O(\frac1{|t|})\), because \(|\xi_0^{i\nu}|=1\) and \(\int_{\mathbb R}e^{-r^2/4\pi}dr=2\pi\).

*\(t\to+\infty\).* The line \(\xi_0+e^{i\pi/4}\mathbb R\), \(\xi_0<0\), passes above 0. Cut the plane along the positive imaginary axis. Then \(\mathcal P\) can be moved to the line and a loop from \(2\pi it\) around 0 along the cut. At \(\xi_0\) the argument is \(-\pi\), so \(|\xi_0^{i\nu}|=e^{\pi\nu}\). On the loop \(\xi=i\sigma\) the integrand of \(w_1'\) is at most \(Ce^{-\sigma t}\) in modulus, so the loop contributes \(O(\frac1t)\). The part of the line beyond the cut is exponentially small. So \(|w_1'(t)|=2\pi e^{\pi\nu}+O(\frac1t)\).

Since \(|w_2|=\frac2s|w_1'|\): \(|w_1(-T)|\le\frac CT\), \(|w_2(-T)|\to\frac{4\pi}s\), \(|w_2(T)|\to\frac{4\pi}se^{s^2/8}\). From \(w_2(T)=\bar b_Tw_1(-T)+\bar a_Tw_2(-T)\) and \(|b_T|\le|a_T|\) we get first that \(|a_T|\) is bounded and then \(|a_T|\to e^{s^2/8}\). All estimates are uniform for \(s\) in compact sets. \(\square\)

Also \(\mathcal U_0^T=\exp\bigl(i\zeta(z_K)\sigma_3\bigr)\), \(\zeta(z)=\frac s2(e^{iz}F_T+e^{-iz}\bar F_T)=s|F_T|\cos(z+\arg F_T)\), \(F_T=\int_{-T}^Te^{i\pi t^2}dt\to e^{i\pi/4}\).

**Choice of \(T\) and \(\varepsilon_0\).** First fix \(T=T(q,\rho,A_1)\) such that \(\frac12e^{s^2/8}\le|a_T|\le2e^{s^2/8}\) for \(\frac{A_0}2\le s\le s_1\), \(\frac12\le|F_T|\le2\), and \(\frac{C_1}T\le\frac1{200}\) in Lemma 1. Then choose \(\varepsilon_0\) such that Lemma 1 holds for \(\varepsilon\le\varepsilon_0\) with \(\|T_K^{\rm ex}-T_K\|\le\frac1{100}\). From now on \(a=a_T\), \(b=b_T\). We have \(1-\frac{|b|^2}{|a|^2}=|a|^{-2}\le4e^{-s^2/4}\).

## 4. A line without tangencies

Write \(T_K=M_-(z_K^-)\,e^{i\zeta(z_K)\sigma_3}\,M_+(z_K^+)\) with
\[
M_+(w)=\begin{pmatrix}a_1&b_1e^{-iw}\\b_2e^{iw}&a_2\end{pmatrix},\qquad M_-(w)=\begin{pmatrix}a_3&b_3e^{iw}\\b_4e^{-iw}&a_4\end{pmatrix},
\]
where the phases \(\chi_1,\dots,\chi_4\) are included in the constants: \(|a_i|=|a|\), \(|b_i|=|b|\), \(a_1a_2-b_1b_2=1=a_3a_4-b_3b_4\). The constants do not depend on \(K,x,y,\tau\). For \(v=(v_1,v_2)^T\)
\[
M_+(w)v=a_1(\ell_+(w)\cdot v)\begin{pmatrix}1\\\frac{b_2}{a_1}e^{iw}\end{pmatrix}+\begin{pmatrix}0\\v_2/a_1\end{pmatrix},\quad \ell_+(w)=\Bigl(1,\frac{b_1}{a_1}e^{-iw}\Bigr), \tag{4.1}
\]
\[
M_-(w)v=a_3(\ell_-(w)\cdot v)\begin{pmatrix}1\\\frac{b_4}{a_3}e^{-iw}\end{pmatrix}+\begin{pmatrix}0\\v_2/a_3\end{pmatrix},\quad \ell_-(w)=\Bigl(1,\frac{b_3}{a_3}e^{iw}\Bigr). \tag{4.2}
\]
Define, with (2.6),
\[
f_1(z)=\ell_-(z_K^-)\cdot e^{i\zeta\sigma_3}\begin{pmatrix}1\\\frac{b_2}{a_1}e^{iz_K^+}\end{pmatrix}\Big|_{z_K=z}=e^{i\zeta(z)}+\kappa_1e^{2iz}e^{-i\zeta(z)},\qquad \kappa_1=\frac{b_2b_3}{a_1a_3}e^{i\chi'},\quad|\kappa_1|=\frac{|b|^2}{|a|^2}<1 .
\]
This is one entire function of \(z\), with period \(2\pi\), the same for all cells and all \(x,y\).

**Lemma 3.** There is an absolute constant \(C_2\) such that for \(s\ge2\) there is a \(\tau\in[\frac14,\frac12]\) with \(|f_1(\Gamma+i\tau)|\ge e^{-C_2s\log s}\) for all real \(\Gamma\).

*Proof.* Let \(h=e^{-i\zeta}f_1=1+\kappa_1e^{2iz-2i\zeta(z)}\), \(s'=s|F_T|\in[\frac s2,2s]\), \(\phi_0=\arg F_T\). We have \(\operatorname{Im}\zeta(\Gamma+i\tau)=-s'\sin(\Gamma+\phi_0)\sinh\tau\). At \(z_b=\frac\pi2-\phi_0+\frac{3i}8\) this is negative, so \(|\kappa_1e^{2iz_b-2i\zeta(z_b)}|\le e^{-3/4}\) and \(|h(z_b)|\ge\frac12\). In \(|z-z_b|\le13\) we have \(\log|h|\le Cs\). By Jensen's formula the number \(N\) of zeros \(z_j\) of \(h\) in \(|z-z_b|\le R:=6.4\) is at most \(Cs\) (if there are zeros on the circle, change \(R\) a little). Let \(B\) be the finite Blaschke product of the disc \(|z-z_b|<R\) with these zeros, and \(g_1=h/B\). Then \(\log|g_1|\le Cs\) in this disc and \(|g_1(z_b)|\ge\frac12\). Harnack's inequality for the positive harmonic function \(Cs+1-\log|g_1|\) gives \(\log|g_1|\ge-Cs\) for \(|z-z_b|\le\frac R2\). This disc contains all \(\Gamma+i\tau\) with \(|\Gamma-\operatorname{Re}z_b|\le\pi\), \(\frac14\le\tau\le\frac12\). Moreover \(|B(z)|\ge\prod_j\frac{|z-z_j|}{2R}\). There is a \(\tau\in[\frac14,\frac12]\) with \(|\tau-\operatorname{Im}z_j|\ge\frac1{16(N+1)}\) for all \(j\), because the excluded set has measure at most \(\frac N{8(N+1)}<\frac14\). For this \(\tau\): \(\log|h(\Gamma+i\tau)|\ge-Cs-N\log(C(N+1))\ge-Cs\log s\). Finally \(|e^{i\zeta}|\ge e^{-2s\sinh\frac12}\). \(\square\)

**Lemma 4.** There are absolute constants \(s_0,C_3\) such that for \(s\ge s_0\), \(\varepsilon\le\varepsilon_0\), the \(\tau\) of Lemma 3 and all \(x,y\):
\[
\liminf_{n\to\infty}\frac1n\log\|M_n(x,y;\tau)\|\ge\frac1\ell\Bigl(\frac{s^2}4-C_3s\log s\Bigr).
\]

*Proof.* Let \(\mathcal K_K=\{v\in\mathbb C^2:|\ell_+(z_K^+)\cdot v|\ge\frac1{10}\|v\|\}\). We show: if \(v\in\mathcal K_K\), then
\[
T_K^{\rm ex}v\in\mathcal K_{K-1}\qquad\text{and}\qquad\|T_K^{\rm ex}v\|\ge\tfrac1{40}|a|^2e^{-C_2s\log s}\|v\|. \tag{4.3}
\]
Let \(G=a_1\ell_+(z_K^+)\cdot v\), so \(|G|\ge\frac{|a|}{10}\|v\|\). In the following \(|e^{\pm iz}|\le e^{1/2}\) and \(|e^{\pm i\zeta}|\le e^{Cs}\). By (4.1), \(M_+v=G\bigl[(1,\frac{b_2}{a_1}e^{iz_K^+})^T+O(|a|^{-2})\bigr]\). Hence
\[
\ell_-(z_K^-)\cdot e^{i\zeta\sigma_3}M_+v=G\bigl[f_1(z_K)+O(e^{Cs}|a|^{-2})\bigr].
\]
Since \(|a|^{-2}\le4e^{-s^2/4}\) and \(|f_1(z_K)|\ge e^{-C_2s\log s}\), the error is at most \(e^{-s^2/8}|f_1(z_K)|\) for \(s\ge s_0\). By (4.2)
\[
T_Kv=a_3Gf_1(z_K)\Bigl[\begin{pmatrix}1\\\frac{b_4}{a_3}e^{-iz_K^-}\end{pmatrix}+O(e^{-s^2/8})\Bigr].
\]
So \(\|T_Kv\|\ge\frac1{20}|a|^2|f_1(z_K)|\,\|v\|\ge\|v\|\) for \(s\ge s_0\). For the vector \(\mathbf e=(1,\frac{b_4}{a_3}e^{-iz_K^-})^T\) we have \(\|\mathbf e\|\le\sqrt{1+e}<2\) and
\[
|\ell_+(z_{K-1}^+)\cdot\mathbf e|=\Bigl|1+\frac{b_1b_4}{a_1a_3}e^{-i(z_{K-1}^++z_K^-)}\Bigr|\ge\frac{|b|^2}{|a|^2}e^{2\tau}-1\ge(1-4e^{-s^2/4})e^{1/2}-1\ge0.6 .
\]
So \(|\ell_+(z^+_{K-1})\cdot T_Kv|\ge0.29\|T_Kv\|\) for \(s\ge s_0\). Finally \(\|T_K^{\rm ex}v-T_Kv\|\le\frac1{100}\|v\|\le\frac1{100}\|T_Kv\|\), and \(\|\ell_+\|<2\). This gives (4.3).

Start with a \(v\ne0\) in the cone of the first full cell to the right of 0 and use (4.3) in all following cells. The cells are ordered by decreasing \(K\) from left to right. The two incomplete cells at the ends and the change of variables in 2.3 give bounded factors for fixed \(\varepsilon\). Since \(|a|^2\ge\frac14e^{s^2/4}\), the lemma follows. \(\square\)

## 5. Proof of Theorem D

*Upper bounds.* For \(|\tau|\le1\) the norms of \(M_\pm\) are at most \(4|a|\), and \(\|e^{i\zeta\sigma_3}\|\le e^{2s\sinh|\tau|}\). With \(|a|\le2e^{s^2/8}\) and Lemma 1,
\[
\ell\,\mathcal L(1)\le\frac{s^2}4+C(1+s),\qquad \ell\,\mathcal L(0)\le\frac{s^2}4+C. \tag{5.1}
\]
*Lower bound.* Let \(s\ge s_0\) and \(\tau\in[\frac14,\frac12]\) as in Lemma 3. By Lemma 4 and Fatou's lemma (\(\log\|M_n\|\ge0\)), \(\ell\mathcal L(\tau)\ge\frac{s^2}4-C_3s\log s\). By convexity \(\mathcal L(\tau)\le(1-\tau)\mathcal L(0)+\tau\mathcal L(1)\), so
\[
\ell L(E)=\ell\mathcal L(0)\ge\frac{\frac{s^2}4-C_3s\log s-\tau\bigl(\frac{s^2}4+C(1+s)\bigr)}{1-\tau}\ge\frac{s^2}4-Cs\log s .
\]
Since \(\ell L_*(E)=\frac{s^2}4\) and \(s\ge\frac A2\), this and (5.1) give (1.1), if \(A_0\ge\max(2s_0,6)\) is large enough. \(\square\)

## 6. Proof of Corollary E

(a) For \(q=1\) the condition \(\|2\kappa/\pi\|\ge\rho\) means \(2\sin\frac{\pi\rho}2\le|E|\le2\cos\frac{\pi\rho}2\). Apply Theorem D with \(p/q=0\), \(\varepsilon=\alpha\), \(A=\lambda/\sqrt\alpha\in[A_0,A_1]\), and \(\lambda_0=A_0\sqrt{\varepsilon_0}\). Then \(\alpha\le\lambda^2/A_0^2\le\varepsilon_0\). Also \(L_*(E)\ge\frac{\lambda^2}{16}\).
Density of states: let \(N_\lambda\) be the integrated density of states. The potential is at most \(\lambda\) in modulus, so \(N_0(E-\lambda)\le N_\lambda(E)\le N_0(E+\lambda)\). For a union \(X\) of \(m\) intervals this gives \(N_\lambda(X)\le N_0(X)+Cm\sqrt\lambda\), because \(N_0\) is Hölder continuous with exponent \(\frac12\). Here \(N_0(\mathcal X_\rho(1))=2\rho\) and \(m=3\), and the energies outside \([-2,2]\) have measure at most \(C\sqrt\lambda\). So for small \(\lambda_0\) the excluded energies have measure at most \(3\rho\).

(b) This is the theorem of Ishii and Pastur: for irrational \(\alpha\) the skew-shift is ergodic, and for almost every \((x,y)\) the absolutely continuous part of the spectral measures gives no mass to Borel sets on which the exponent is positive.

(c) For \(n\ge1\) let \(\rho_n=\frac1{16n}\), \(A^{(n)}=A_0+n\). Let \(\varepsilon_n(q)\le\varepsilon_0(q,\rho_n,A^{(n)})\) be so small that \(\lambda_n(q):=A^{(n)}\sqrt{q\varepsilon_n(q)}\le\frac1n\) and \(C(2q+3)\sqrt{\lambda_n(q)}\le\frac1{2n}\). The set \(\mathcal O_n=\bigcup_{p/q}\{\alpha:0<|\alpha-\frac pq|<\varepsilon_n(q)\}\) is open and dense, and \(\mathcal G=\bigcap_n\mathcal O_n\setminus\mathbb Q\) is a dense \(G_\delta\) set. For \(\alpha\in\mathcal G\) and each \(n\) there is a fraction \(p/q\) such that Theorem D holds for all \(\lambda=A\sqrt{q|\alpha-p/q|}\le\frac1n\), \(A_0\le A\le A_0+n\), and all \(E\in[-2,2]\setminus\mathcal X_{\rho_n}(q)\). For \(\frac{A_0+n}2\le A\le A_0+n\) the error in (1.1) is at most \(C\frac{\log n}n\) for large \(n\). The length of \(\mathcal X_{\rho_n}(q)\) is at most \(4\pi\rho_n<\frac1n\), and its measure for the density of states of \(H\) is at most \(2\rho_n+\frac1{2n}<\frac1n\) by the estimate in (a). \(\square\)

## 7. Sanity checks

1. *Numerics (floating point, not part of the proof; programs and output in `bulk/`).* (i) By Lemma 1 the norm of the exact cell matrix at \(\tau=0\) must be a function of \(\Gamma_K\) alone. For \(q=1,3,5\), \(\varepsilon\approx10^{-5}\) to \(10^{-4}\) and random \((x,K)\), with \(y\) chosen such that \(\Gamma_K\) takes four given values, the norms agree within 1 to 9 percent, and for different values of \(\Gamma_K\) they differ by factors up to 18. (ii) By uniform hyperbolicity \(\ell\mathcal L(\tau)\) must be affine with integer slopes on the intervals of heights without zeros of \(f_1\) (and not too close to 0). For \(q=1\), \(\alpha=10^{-3}\), \(E=1.2\) the slopes are 2.00, 3.00, 4.00 for \(A=4\) and 3.00, 4.00, 5.00 for \(A=6\), with corners in between. (iii) \(L/L_*\) at \(\tau=0\) for \(q=1\), \(\varepsilon\approx10^{-5}\), 60 energies with \(|E|\le1.5\), \(\rho=0.1\): \(A=5\): between 0.90 and 1.11; \(A=8\): between 0.94 and 1.06; \(A=12\): between 0.97 and 1.03.
2. *Slopes and topology.* For irrational \(\alpha\) uniform hyperbolicity at height \(\tau\) forces the slope of \(\mathcal L\) to be in \(\mathbb Z+\alpha\mathbb Z\) (the unstable bundle over \(\mathbb T^2\) may be non-trivial). The slope \(\frac m\ell=mq\varepsilon=m(q\alpha-p)\) is of this form.
3. *\(E=0\).* Here \(2q\kappa/\pi=q\), so \(E=0\) is excluded for every \(q\). The behaviour there is different: in `CONSTRUCTOR.md` it is proved that for small fixed \(\lambda\) (range given there) \(L(0)\to0\) as \(\alpha\to0\), while \(L_*(0)=\frac{\lambda^2}{16}\).
4. *Rational \(\alpha\).* Theorem D holds for rational \(\alpha\) too, and the proof gives it for each fixed \(x\). For \(\alpha=\frac1Q\) it says that the exponent is positive at these energies for \(\lambda\ge A_0Q^{-1/2}\), \(Q\) large, \(\lambda\sqrt Q\) bounded. R. Han and W. Schlag (Adv. Math. 490 (2026), arXiv:2309.03423, Theorem 1.7) prove \(L=0\) on the spectrum for \(\lambda<\lambda_0(\alpha)\). There is no contradiction: \(\lambda_0(\frac1Q)\) is then at most \(A_0Q^{-1/2}\).
5. *Theorem C* (`CONSTRUCTOR-3-average.md`) gives \(L\approx L_*\) in the mean over small windows of energies. This agrees with (1.1).

## 8. Relation to known results

- J. Bourgain, *Positive Lyapounov exponents for most energies*, LNM 1745 (2000), 37–66 (first two pages read; Proposition 5 as quoted in H. Krüger, arXiv:0905.1791, Theorem 2.6): for small \(\lambda\) and \(|\alpha|<\epsilon(\lambda)\), \(L(E)>0\) for \(E\in[-2,2]\) outside a set whose measure tends to 0 as \(\lambda\to0\). H. Krüger, *On positive Lyapunov exponent for the skew-shift potential*, preprint 2010, unpublished, Theorem 1.1 (Introduction read): for small \(\lambda\) and irrational \(0<\alpha<\alpha_0(\lambda)\), \(L(E)\ge\gamma_0\lambda^2\) for \(E\in[-2+\delta,-\delta]\cup[\delta,2-\delta]\) outside a set of measure at most \(\tau\).
- Compared with these results Theorem D has no exceptional set except the explicit intervals \(\mathcal X_\rho(q)\). So it gives positivity on the spectrum there, not only for most energies in the sense of Lebesgue measure. It gives the asymptotic value, the scale \(\alpha\asymp\lambda^2\), and it works near every rational number. On the other hand Bourgain and Krüger reach all sufficiently small \(\alpha\) for given \(\lambda\); here \(\lambda/\sqrt{\alpha}\) has to stay bounded.
- J. Bourgain, J. Anal. Math. 87 (2002), Theorem 2, and C. Wang, Commun. Math. Res. (2026), Theorem 1.1: localization and positivity near the upper end of the spectrum for a set of small frequencies of positive measure.
- `CONSTRUCTOR-2-edges.md` (this project, audited): positivity near \(\pm2\) at couplings of order \(\sqrt q|\alpha-\frac pq|\), uniformly in \(q\).

**New, as far as I know:** Theorem D and Corollary E. I found no earlier statement of positivity at *all* energies of a non-empty part of the spectrum inside \((-2,2)\) for this operator with small coupling. The tools (complex phase, convexity, Landau–Zener transitions) are standard.

## 9. What this does and does not settle

It gives a positive exponent on most of the spectrum (in the sense of the density of states) for small couplings \(\lambda\) and all frequencies in the interval \([\lambda^2/A_1^2,\lambda^2/A_0^2]\) (and near every other rational number), and for a dense \(G_\delta\) set of fixed frequencies at arbitrarily small couplings.

It does not settle P185. Open: a fixed typical frequency with arbitrarily small couplings (for this one needs Lemma 1 uniformly in \(q\) for small \(q^2\varepsilon\)); all small couplings for one frequency; the energies in \(\mathcal X_\rho(q)\), in particular neighbourhoods of \(0\) and \(\pm2\); localization.
