## 7. A direct proof of Lemma 3 and explicit constants

> **Status.** This section is my own work (auditor A, an AI agent). It is not part of the audited object, and the verdict in Section 0 does not use it. **Nobody else has checked it**, and I cannot be the referee of my own proof. The numerical constants were verified with interval arithmetic (`explicit_iv.py`), the statements were tested numerically (7.8). This does not replace a check of the proof.

### 7.1 Result

**Theorem D′.** Theorem D holds with \(A_0=70\) and with (1.1) replaced by
\[
-\frac{63}{A^2}\le\frac{L_{\alpha,\lambda}(E)}{L_*(E)}-1\le\frac{23}{A^2}. \tag{7.1}
\]
That is: for \(q\ge1\), \(0<\rho\le\frac14\), \(A_1\ge70\) there is \(\varepsilon_0(q,\rho,A_1)>0\) such that (7.1) holds for every reduced \(p/q\), \(0<\varepsilon=|\alpha-\frac pq|\le\varepsilon_0\), \(\lambda=A\sqrt{q\varepsilon}\), \(70\le A\le A_1\), and every \(E=2\cos\kappa\) with \(\|2q\kappa/\pi\|\ge\rho\). In particular \(L(E)\ge0.98\,L_*(E)>0\).

**First version** (weaker, but with the smallest change of the author's text): for \(A\ge70\)
\[
\Bigl|\frac{L_{\alpha,\lambda}(E)}{L_*(E)}-1\Bigr|\le\frac{10.5}A. \tag{7.2}
\]
This contains the values that I announced in my first message (\(A_0=160\), bound \(12/A\)).

Lemma 1 and Lemma 2 of the object are used without change. Lemma 3 is replaced by Lemma 3′ in 7.4. The first version is in 7.5, the second in 7.6. \(\varepsilon_0\) is still not computed.

### 7.2 Notation, choice of \(T\) and \(\varepsilon_0\)

As in the object: \(a=a_T\), \(b=b_T\), \(|a|^2-|b|^2=1\), \(s'=s|F_T|\), \(\phi_0=\arg F_T\), \(\zeta(z)=s'\cos(z+\phi_0)\), \(f_1(z)=e^{i\zeta(z)}+\kappa_1e^{2iz}e^{-i\zeta(z)}\), \(|\kappa_1|=\frac{|b|^2}{|a|^2}=1-|a|^{-2}\). New: \(\iota=-\log|\kappa_1|>0\) and \(\beta=2\phi_0-\arg\kappa_1\).

\(A\ge70\) gives \(s\ge35\). By Lemma 2 (uniform for \(s\in[35,s_1]\)), by \(F_T\to e^{i\pi/4}\), and because \(C_1\) in Lemma 1 does not depend on \(T\), we can fix \(T=T(q,\rho,A_1)\) such that
\[
\bigl|2\log|a|-\tfrac{s^2}4\bigr|\le\tfrac1{100},\qquad\bigl||F_T|-1\bigr|\le\tfrac1{100},\qquad\tfrac{C_1}T\le\tfrac1{200}, \tag{7.3}
\]
and then \(\varepsilon_0\) such that \(\|T_K^{\rm ex}-T_K\|\le\frac1{100}\) for \(\varepsilon\le\varepsilon_0\), \(|\tau|\le1\) and all \(K,x,y\). It follows that
\[
s'\ge34.65>33,\qquad s'\le1.01\,s,\qquad 0<\iota\le2|a|^{-2}\le10^{-132}. \tag{7.4}
\]

### 7.3 The modulus of \(f_1\)

For \(z=\Gamma+i\tau\) with real \(\Gamma\) put \(w=\Gamma+\phi_0\), \(B=s'\sinh\tau\) and
\[
D=2B\sin w+2\tau+\iota,\qquad\theta=2s'\cosh\tau\cos w-2w+\beta .
\]
Then
\[
|f_1(\Gamma+i\tau)|^2=|\kappa_1|\,e^{-2\tau}\,(2\cosh D+2\cos\theta)=e^{-2\tau-\iota}\,(2\cosh D+2\cos\theta). \tag{7.5}
\]

*Proof.* \(i\zeta(z)=is'(\cos w\cosh\tau-i\sin w\sinh\tau)=B\sin w+is'\cosh\tau\cos w\). So \(f_1=P+Q\) with \(|P|=e^{B\sin w}\), \(|Q|=e^{-\iota-2\tau-B\sin w}\) and \(\arg P-\arg Q\equiv2s'\cosh\tau\cos w-\arg\kappa_1-2\Gamma=\theta\), because \(2\Gamma=2w-2\phi_0\). Hence \(|P||Q|=e^{-2\tau-\iota}\), \(|P|/|Q|=e^D\), and \(|P+Q|^2=|P||Q|(e^D+e^{-D}+2\cos\theta)\). \(\square\)

*Idea.* \(f_1\) is small only if \(D\approx0\) and \(\theta\approx\pi\). \(D\approx0\) forces \(\sin w\approx0\), so \(w\) is near \(0\) or near \(\pi\). There \(\theta\approx\pm2s'\cosh\tau+\beta\). Choose \(\tau\) such that \(2s'\cosh\tau\) is \(0\) or \(\pi\) modulo \(2\pi\). Then both signs give the same number, and one of the two choices puts it at distance at least \(\frac\pi2\) from \(\pi\).

### 7.4 The replacement of Lemma 3

**Lemma 3′.** Let \(s'\ge33\) and \(0<\iota\le10^{-6}\).

(a) There is a \(\tau\in[\frac14,\frac12]\) with \(|f_1(\Gamma+i\tau)|\ge\frac35\) for all real \(\Gamma\).

(b) There is a \(\tau\in[s'^{-1/2},\,2.7\,s'^{-1/2}]\subset(0,0.4701]\) with \(|f_1(\Gamma+i\tau)|\ge\frac12\) for all real \(\Gamma\), and with
\[
\tfrac12\log(2\cosh D+2\cos\theta)\ \ge\ \tfrac12|D|-\tfrac54e^{-|D|}\qquad\text{for all real }\Gamma. \tag{7.6}
\]

*Proof. Choice of \(\tau\).* Let \(P^*=0\) if \(\cos\beta\ge0\) and \(P^*=\pi\) if \(\cos\beta<0\). So \(\cos(\beta+P^*)=|\cos\beta|\ge0\). On \([\frac14,\frac12]\) the function \(2s'\cosh\tau\) increases by \(2s'(\cosh\frac12-\cosh\frac14)\ge66\cdot0.0962>6.34>2\pi\). On the interval in (b) it increases by at least \(s'\cdot\frac{2.7^2-1}{s'}=6.29>2\pi\), because \(\cosh\tau-\frac{\tau^2}2\) is increasing for \(\tau\ge0\). So in both cases the interval contains a \(\tau\) with
\[
2s'\cosh\tau\equiv P^*\pmod{2\pi}. \tag{7.7}
\]
We take this \(\tau\).

*Points with \(|D|\ge1\).* By (7.5), \(|f_1|^2\ge e^{-2\tau-\iota}(2\cosh1-2)\). This is at least \(0.399>\frac9{25}\) in (a) and at least \(0.424>\frac14\) in (b). Moreover \(\frac12\log(2\cosh D+2\cos\theta)\ge\frac12\log(2\cosh D-2)=\frac{|D|}2+\log(1-e^{-|D|})\ge\frac{|D|}2-\frac54e^{-|D|}\), because \(-\log(1-x)\le\frac54x\) for \(0\le x\le e^{-1}\) (the quotient \(-\log(1-x)/x\) is increasing, and at \(x=e^{-1}\) it is \(1.2469\)).

*Points with \(|D|<1\).* Then \(2B|\sin w|\le1+2\tau+\iota\), so \(|\sin w|\le t_\tau:=\frac{1+2\tau+\iota}{2s'\sinh\tau}\). Write \(w=m\pi+\delta\) with \(m\in\mathbb Z\), \(|\delta|\le\frac\pi2\). Then \(|\delta|\le\delta_\tau:=\arcsin t_\tau\) and \(\cos w=(-1)^m\cos\delta\). By (7.7), \((-1)^m2s'\cosh\tau\equiv P^*\), because \(P^*\in\{0,\pi\}\). So
\[
\theta\equiv P^*+\beta+r\pmod{2\pi},\qquad r=-(-1)^m2s'\cosh\tau\,(1-\cos\delta)-2\delta,\qquad|r|\le r_\tau:=s'\cosh\tau\;\delta_\tau^2+2\delta_\tau .
\]
If \(r_\tau\le\frac\pi2\), then
\[
\cos\theta=\cos(P^*+\beta)\cos r-\sin(P^*+\beta)\sin r\ge-\sin r_\tau. \tag{7.8}
\]
The number \(t_\tau\) decreases when \(\tau\) increases: the derivative of \(\frac{1+2\tau+\iota}{\sinh\tau}\) has the sign of \(2\sinh\tau-(1+2\tau+\iota)\cosh\tau\), which is negative because \(\tanh\tau\le\tau\).

(a) \(t_\tau\le t_{1/4}\le\frac{2.97}{s'}\le0.09\). So \(\delta_\tau\le\frac{2.975}{s'}\) and \(r_\tau\le\frac{\cosh\frac12\cdot2.975^2+2\cdot2.975}{s'}\le\frac{15.94}{s'}\le0.4831\). By (7.8), \(2\cosh D+2\cos\theta\ge2-2\sin0.4831\ge1.07\), and \(|f_1|^2\ge1.07\,e^{-1-\iota}\ge0.393>\frac9{25}\).

(b) Let \(u=s'^{-1/2}\le33^{-1/2}\). Since \(\sinh u\ge u\), \(t_\tau\le t_u\le(\frac12+u+\frac\iota2)u\). Put \(\delta^*=\arcsin((\frac12+u+\frac\iota2)u)\). Then \(\delta_\tau\le\delta^*\) and \(r_\tau\le\cosh(2.7u)\bigl(\frac{\delta^*}u\bigr)^2+2\delta^*\). This is increasing in \(u\), and at \(u=33^{-1/2}\) one has \(\delta^*\le0.1177\), \(r_\tau\le0.7432\). By (7.8), \(2\cos\theta\ge-2\sin0.7432\ge-1.3535\). So \(|f_1|^2\ge e^{-0.9402-\iota}(2-1.3535)\ge0.252>\frac14\). For (7.6) it remains to see that \(g(D)=\frac12\log(2\cosh D-1.3535)-\frac D2+\frac54e^{-D}\ge0\) for \(0\le D\le1\). For \(D\in[d_1,d_2]\) we have \(g(D)\ge\frac12\log(2\cosh d_1-1.3535)-\frac{d_2}2+\frac54e^{-d_2}\). This is at least \(0.29\), \(0.16\), \(0.06\) for the intervals \([0,\frac12]\), \([\frac12,\frac34]\), \([\frac34,1]\). \(\square\)

### 7.5 First version: error \(10.5/A\)

**Norms.** On the line \(\operatorname{Im}z=\tau\), \(0\le\tau\le1\), the moduli of the entries of \(M_+(z_K^+)\) are at most those of \(|a|\begin{pmatrix}1&e^\tau\\e^{-\tau}&1\end{pmatrix}\), and those of \(M_-(z_K^-)\) at most those of the transposed matrix. This matrix has rank one and norm \(|a|(e^\tau+e^{-\tau})\). And \(\|e^{i\zeta\sigma_3}\|=e^{|\operatorname{Im}\zeta|}\) with \(|\operatorname{Im}\zeta|=s'\sinh\tau\,|\sin(\Gamma_K+\phi_0)|\). So
\[
\|T_K\|\le U_K:=|a|^2(2\cosh\tau)^2\exp\bigl(s'\sinh\tau\,|\sin(\Gamma_K+\phi_0)|\bigr),\qquad\log\|T_K^{\rm ex}\|\le\log U_K+10^{-100}, \tag{7.9}
\]
because \(\log(U+\frac1{100})\le\log U+\frac1{100U}\). With \(1.01\sinh1\le1.187\) this gives
\[
\ell\mathcal L(1)\le\tfrac{s^2}4+2.27+1.187\,s,\qquad\ell\mathcal L(0)\le\tfrac{s^2}4+0.01+2\log2+10^{-100}\le\tfrac{s^2}4+1.397. \tag{7.10}
\]

**Lemma 4 with constants.** Let \(s\ge35\), \(\varepsilon\le\varepsilon_0\), \(\tau\) as in Lemma 3′(a). For all \(x,y\): \(\liminf\frac1n\log\|M_n(x,y;\tau)\|\ge\frac1\ell(\frac{s^2}4-0.98)\).

*Proof.* As in the object, with the cone \(\mathcal K_K=\{v:|\ell_+(z_K^+)\cdot v|\ge0.39\|v\|\}\). Let \(v\in\mathcal K_K\), \(\|v\|=1\), \(G=a_1\ell_+(z_K^+)\cdot v\). Then \(|G|\ge0.39|a|\). On the line \(|e^{\pm i\zeta}|\le e^{s'\sinh\frac12}\le e^{0.53s}\). There are three errors: the second term in (4.1), the second term in (4.2), and \(\|T_K^{\rm ex}-T_K\|\le\frac1{100}\). Divided by \(|a_3Gf_1(z_K)|\ge0.39\cdot0.6\,|a|^2\) they are together at most \(12\,e^{0.53s}|a|^{-2}\le10^{-120}\) (their contributions are \(8.3\), \(1.7\) and \(0.1\) in place of 12). So
\[
T_K^{\rm ex}v=a_3Gf_1(z_K)(\mathbf e+\mathbf r),\quad\|\mathbf r\|\le10^{-120},\quad\mathbf e=\Bigl(1,\tfrac{b_4}{a_3}e^{-iz_K^-}\Bigr)^T,\quad\|\mathbf e\|^2=1+X,\quad X=e^{2\tau-\iota}\ge e^{\frac12-\iota}.
\]
First, \(\|T_K^{\rm ex}v\|\ge0.39\cdot0.6\cdot1.627\,|a|^2\ge e^{s^2/4-0.98}\). Second, \(|\ell_+(z_{K-1}^+)\cdot\mathbf e|\ge X-1\), and \(\frac{X-1}{\sqrt{1+X}}\) is increasing in \(X\) and at least \(0.398\) for \(X\ge e^{\frac12-\iota}\). Since \(\|\ell_+\|\le2\), it follows that \(T_K^{\rm ex}v\in\mathcal K_{K-1}\). The rest is as in the object. \(\square\)

**Proof of (7.2).** Let \(c=\frac{s^2}4=\ell L_*(E)\). By convexity, for \(\tau\le\frac12\),
\[
\ell L(E)\ge\frac{(c-0.98)-\tau(c+2.27+1.187s)}{1-\tau}=c-\frac{0.98+\tau(2.27+1.187s)}{1-\tau}\ge c-4.23-1.187\,s,
\]
because the last quotient increases with \(\tau\). With \(s\ge\frac A2\ge35\):
\[
\frac L{L_*}-1\ge-\frac{4\cdot4.23}{s^2}-\frac{4\cdot1.187}s\ge-\frac1s\Bigl(\frac{16.92}{35}+4.748\Bigr)\ge-\frac{5.24}s\ge-\frac{10.5}A,\qquad\frac L{L_*}-1\le\frac{4\cdot1.397}{s^2}\le\frac{23}{A^2}\le\frac{0.33}A .\qquad\square
\]

### 7.6 Second version: error \(63/A^2\)

Now let \(\tau\) be as in Lemma 3′(b), \(u=s'^{-1/2}\). So \(u\le\tau\le2.7u\le0.4701\) and \(2\tau\le0.9402<1\) (Lemma 1 is needed at the heights \(0,\tau,2\tau\)). Put
\[
m(\tau)=\frac1{2\pi}\int_0^{2\pi}\log|f_1(\Gamma+i\tau)|\,d\Gamma .
\]
The gain compared with the first version comes from two things: the heights are small, and the growth is not estimated by its minimum but averaged over \(y\).

**Step 1 (growth).** \(\ell\mathcal L(\tau)\ge2\log|a|+m(\tau)+2\tau-\iota-10^{-50}\).

*Proof.* Fix \(x\) and \(y\). Let \(\mathbf e_K=(1,\frac{b_4}{a_3}e^{-iz_K^-})^T\), \(\ell_K=\ell_+(z_K^+)\), and
\[
p_K=\ell_K\cdot\mathbf e_{K+1}=1+\frac{b_1b_4}{a_1a_3}e^{-i(z_K^++z_{K+1}^-)} .
\]
(\(\mathcal C_{K+1}\) is the left neighbour of \(\mathcal C_K\).) The second term has modulus \(|\kappa_1|e^{2\tau}=e^{2\tau-\iota}\). So \(|p_K|\ge e^{2\tau-\iota}-1\ge2\tau-\iota\ge\tau\). Let \(\omega=e^{-s^2/8}\). For \(s\ge35\) one has \(\frac{100}\tau e^{0.53s}|a|^{-2}\le\omega\) and \(\frac{100\,\omega}\tau\le10^{-60}\).

*Claim.* If \(v=\mu(\mathbf e_{K+1}+\mathbf r)\) with \(\mu\ne0\), \(\|\mathbf r\|\le\omega\), then
\[
T_K^{\rm ex}v=\mu'(\mathbf e_K+\mathbf r'),\qquad\|\mathbf r'\|\le\omega,\qquad\mu'=a_1a_3\,f_1(z_K)\,p_K(1+\eta_K)\,\mu,\qquad|\eta_K|\le10^{-55}. \tag{7.11}
\]
Indeed \(\ell_K\cdot v=\mu p_K(1+O(\frac{2\omega}\tau))\) and \(\|v\|\le2|\mu|\). Put \(G=a_1\ell_K\cdot v\). By (4.1), \(M_+v=G\bigl[(1,\frac{b_2}{a_1}e^{iz_K^+})^T+(0,\eta')^T\bigr]\) with \(|\eta'|=\frac{|v_2|}{|a||G|}\le\frac{2.1}{\tau|a|^2}\). So \(\ell_-(z_K^-)\cdot e^{i\zeta\sigma_3}M_+v=Gf_1(z_K)(1+\eta'')\) with \(|\eta''|\le2e^{0.53s}|\eta'|\le\omega\), where \(|f_1|\ge\frac12\) was used. The second component of \(e^{i\zeta\sigma_3}M_+v\) is at most \(1.01\,|G|e^{0.53s}\). So by (4.2) the second term there, divided by \(|a_3Gf_1|\), is at most \(2.1\,e^{0.53s}|a|^{-2}\). The error \(\frac1{100}\|v\|\), divided by \(|a_3Gf_1|\ge0.49\,|a|^2\tau|\mu|\), is at most \(\frac{0.05}{\tau|a|^2}\). This proves (7.11).

Start with \(v=\mathbf e_{K_0+1}\) at the first full cell \(\mathcal C_{K_0}\) to the right of 0 and use (7.11) in all following cells. Since \(\|\mathbf e_K+\mathbf r\|\ge\frac12\), the product of the exact cell matrices over \(N\) cells satisfies
\[
\log\|T^{\rm ex}\cdots T^{\rm ex}\|\ge\sum_K\bigl(2\log|a|+\log|f_1(z_K)|+\log|p_K|-10^{-54}\bigr)-2 .
\]
Integrate over \(y\in[0,1]\) for fixed \(x\). The cells depend on \(x\), but not on \(y\). We have \(z_K=2\pi y+i\tau+\text{const}\), so \(\int_0^1\log|f_1(z_K)|dy=m(\tau)\). And \(z_K^++z_{K+1}^-=z_K+z_{K+1}+\text{const}=4\pi y+2i\tau+\text{const}\), all constants real. So by Jensen's formula \(\int_0^1\log|p_K|dy=\max(0,2\tau-\iota)=2\tau-\iota\). The two incomplete cells and the change of variables in 2.3 contribute \(O(1)\), for fixed \(\varepsilon\) uniformly in \(x,y\). Divide by \(n\) and let \(n\to\infty\); \(N/n\to\frac1\ell\). \(\square\)

**Step 2 (lower bound for \(m\)).** \(m(\tau)\ge\frac{2B}\pi-\tau-\frac\iota2-\frac{0.50125}B\), where \(B=s'\sinh\tau\ge s'\tau\ge\frac1u\ge\sqrt{33}\).

*Proof.* By (7.5) and (7.6), \(\log|f_1|\ge-\tau-\frac\iota2+\frac{|D|}2-\frac54e^{-|D|}\). The mean of \(\frac{|D|}2=|B\sin w+\tau+\frac\iota2|\) over \(w\) is at least the mean of \(|B\sin w|\), which is \(\frac{2B}\pi\) (use \(w\to-w\) and \(|X+c|+|-X+c|\ge2|X|\)). For the mean of \(e^{-|D|}\) use that \(t=\sin w\) has the density \(\frac1{\pi\sqrt{1-t^2}}\) on \((-1,1)\). On \(|t|\le\frac12\) the density is at most \(\frac2{\sqrt3\,\pi}\), and \(\int_{\mathbb R}e^{-|2Bt+2\tau+\iota|}dt=\frac1B\). The set \(|t|>\frac12\) has measure \(\frac23\), and there \(|D|\ge B-2\tau-\iota\ge B-1\). Since \(Be^{-B}\) decreases for \(B\ge1\), the mean of \(e^{-|D|}\) is at most
\[
\frac1B\Bigl(\frac2{\sqrt3\,\pi}+\frac23\,e\,\sqrt{33}\,e^{-\sqrt{33}}\Bigr)\le\frac{0.401}B .\qquad\square
\]

**Step 3 (upper bound at height \(2\tau\)).** The mean of \(|\sin|\) is \(\frac2\pi\). Integrating (7.9) over \(y\) for fixed \(x\) gives
\[
\ell\mathcal L(2\tau)\le2\log|a|+2\log(2\cosh2\tau)+\tfrac2\pi s'\sinh2\tau+10^{-100}. \tag{7.12}
\]

**Step 4 (convexity at \(0,\tau,2\tau\)).** \(2\mathcal L(\tau)\le\mathcal L(0)+\mathcal L(2\tau)\). Hence by Steps 1 to 3
\[
\ell L(E)\ge2\log|a|-\tfrac4\pi s'\sinh\tau(\cosh\tau-1)+\bigl[2\tau-2\log\cosh2\tau\bigr]-2\log2-\tfrac{1.0025}B-10^{-49}. \tag{7.13}
\]
Here \(\frac{4B}\pi-\frac2\pi s'\sinh2\tau=-\frac4\pi s'\sinh\tau(\cosh\tau-1)\) was used. Now:

- \(\frac4\pi s'\sinh\tau(\cosh\tau-1)\le\frac4\pi\frac{\sinh(2.7u)(\cosh(2.7u)-1)}{u^2}\le2.305\), because this increases with \(u\) and \(u\le33^{-1/2}\).
- \(\tau-\log\cosh2\tau\ge0\) for \(0\le\tau\le0.4701\): this function vanishes at 0, first increases and then decreases, and is \(\ge0.08\) at \(0.4701\).
- \(\frac{1.0025}B\le1.0025\,u\le0.1746\), and \(2\log|a|\ge\frac{s^2}4-0.01\).

The sum is
\[
\ell L(E)\ge\tfrac{s^2}4-0.01-2.305-1.3863-0.1746-10^{-49}\ge\tfrac{s^2}4-3.88 .
\]
Together with \(\ell L(E)\le\frac{s^2}4+1.397\) from (7.10), \(\ell L_*=\frac{s^2}4\) and \(s\ge\frac A2\): \(-\frac{62.1}{A^2}\le\frac L{L_*}-1\le\frac{22.4}{A^2}\). This is (7.1). \(\square\)

### 7.7 What changes in the text if the author uses it

- Theorem D: "one can take \(A_0=70\)", error \(63/A^2\) in place of \(C_0\frac{\log A}A\). In the introduction "rate \(\frac1\ell(\frac{s^2}4-O(s\log s))\)" becomes "rate \(\frac1\ell(\frac{s^2}4-O(1))\)". In the second version the heights are of order \(s^{-1/2}\), and the average over \(y\) replaces the uniform rate.
- Corollary E (a): \(L\ge0.98\,L_*\ge\frac{\lambda^2}{17}\) for \(\alpha\in[\frac{\lambda^2}{A_1^2},\frac{\lambda^2}{4900}]\). (c): the error is at most \(\frac{252}{n^2}\).
- F3 becomes: "\(\varepsilon_0\) is not computed".
- With the second version Lemma 4 of the object is not needed any more (Step 1 replaces it).

### 7.8 Numerical tests of this section

- `explicit_iv.py`: the constants above in interval arithmetic, 53 inequalities, all true.
- `explicit_mc.py`: (7.5) at 6000 random points, relative error \(2\cdot10^{-14}\). Lemma 3′ with \(\tau\) from the rule (7.7), 6300 random \((s',\phi_0,\kappa_1)\) with \(33\le s'\le3000\): \(\tau\) always exists; \(\min|f_1|\ge0.857\) in (a) (proved \(0.6\)) and \(\ge0.899\) in (b) (proved \(0.5\)); (7.6) (up to rounding for large \(|D|\)) and Step 2 hold in all cases. Step 1: products of 400 matrices \(T_K\) with random phases, \(s=5\) to \(36.5\): the logarithm of the norm agrees with \(\sum(2\log|a|+\log|f_1|+\log|p_K|)\) per cell up to \(2\cdot10^{-3}\) (\(s=5\)), \(10^{-7}\) (\(s=8\)), \(10^{-13}\) (\(s\ge12\)).
- `bigA.py`, `bigA_dev.py`, `bigA_dev2.py`: the exponent of the original operator for \(A=70\) and \(A=110\), inside the range of Theorem D′. Allowed for \(\varepsilon\to0\): \(\ell L-\frac{s^2}4\in[-3.88,1.40]\).

  Table: \(\ell L-\frac{s^2}4\) (standard error).

| \(p/q\), \(h\), \(\varrho\) | \(E\) | \(A=70\), \(\varepsilon=10^{-7}\) | \(A=70\), \(\varepsilon=10^{-8}\) | \(A=110\), \(\varepsilon=10^{-8}\) |
|---|---|---|---|---|
| 0/1, 0, .25 | 1.414 | +.09 (.05) | +.04 (.07) | −.18 (.13) |
| 0/1, 0, .35 | .908 | +.25 (.05) | +.02 (.13) | −.06 (.11) |
| 0/1, 0, .45 | .313 | +.14 (.04) | +.05 (.11) | +.11 (.10) |
| 1/2, 1, .20 | −.618 | +.00 (.06) | −.00 (.11) | −.23 (.11) |
| 1/2, 0, .40 | 1.618 | +.40 (.06) | +.35 (.07) | +.86 (.09) |
| 1/3, 1, .20 | .618 | +.04 (.06) | +.02 (.09) | +.06 (.14) |
| 2/3, 1, .33 | .354 | −.19 (.06) | +.08 (.08) | +.22 (.12) |

  All 21 values lie in the allowed interval. \(L/L_*\) is between \(.9994\) and \(1.0007\); (7.1) allows \([.9871,1.0047]\) for \(A=70\) and \([.9948,1.0019]\) for \(A=110\). The sharper prediction of 4.7 is at most \(.08\) in modulus here (my program for it overflows for \(s>75\)). The line \(1/2,0,.40\) deviates from it significantly, because \(X=s^2\sqrt{q\varepsilon}\) is not small there. The deviation disappears with \(X\): for \(A=70\) it is \(+8.5\), \(+.3\), \(+.6\), \(+.35\), \(-.03\,(.11)\) at \(\varepsilon=10^{-6},10^{-7},3\cdot10^{-8},10^{-8},10^{-9}\), that is \(X=5.0,1.6,.87,.50,.16\). (The first value is outside the allowed interval. This is no contradiction: \(\varepsilon\) is not small enough.)
- `bigA_tau.py`, `bigA_tau2.py`: Steps 1 and 3 for the original operator at complex phase, \(A=70\), \(q=1,2,3,5\), heights \(0,\tau,2\tau\) with \(\tau\) from (7.7). (Average over 16 equidistant \(y\) at fixed \(x\), 8 to 20 cells.) \(\ell\mathcal L\) is always below the upper bound (7.12). It differs from the right side of Step 1, \(2\log|a|+m(\tau)+2\tau\), by at most \(.24\) at \(X=.27\) to \(.41\), with both signs. (So for such \(\varepsilon\) it can be a little below the lower bound of Step 1, which is a limit statement.) For \(q=1\) the difference is \(-.06,+.22,-.09,+.007\,(.014),-.012\,(.007)\) at \(\varepsilon=3\cdot10^{-7},10^{-7},3\cdot10^{-8},10^{-8},3\cdot10^{-9}\). So Step 1 is sharp.
- *Labels in my programs:* the comments in `explicit_iv.py` and `explicit_mc.py` use an older numbering. Their (7.2), (7.3), (7.6) are (7.5), (7.6), (7.9)/(7.12) here.

### 7.9 Points for the check by auditor B

1. (7.5), and that \(\theta\) contains \(-2w\), not \(-2\Gamma\) (the constant \(\beta\)).
2. (7.7) and the step "\((-1)^m2s'\cosh\tau\equiv P^*\)"; the bound for \(r\).
3. Step 1: the averages over \(y\) are taken for fixed \(x\), where the cells do not depend on \(y\); the slopes of \(\Gamma_K\) and of \(z_K^++z_{K+1}^-\) in \(y\) are \(2\pi\) and \(4\pi\).
4. That \(T\) and \(\varepsilon_0\) are chosen after \(q,\rho,A_1\) only, and that \(C_1\) in Lemma 1 does not depend on \(T\).
5. \(2\tau\le1\), so Lemma 1 is available at height \(2\tau\).
6. The constants (`explicit_iv.py`).

### 7.10 Remark (not proved)

If the upper bound (7.12) and the bound at \(\tau=0\) are replaced by the exact growth as in Step 1, one should get \(\ell L(E)=\frac{s^2}4+\frac1{2\pi}\int_0^{2\pi}\log|f_1(\Gamma)|d\Gamma+o(1)\), where the integral is \(O(s^{-1/2})\) and oscillates. Then the true size of the error is \(A^{-5/2}\). This is the prediction that agrees with the numerics in 4.7. I have not written a proof.

\(A_0=70\) is not optimal. It comes from \(s'\ge33\), which makes the interval of heights long enough for (7.7). With larger heights the same method should give a smaller \(A_0\). I have not carried this out.

