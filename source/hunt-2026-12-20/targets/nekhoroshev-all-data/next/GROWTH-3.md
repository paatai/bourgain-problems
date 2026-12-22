# Growth of Sobolev norms on the circle for every nonlinearity \(\varphi(|u|^2)u\) with \(\varphi'(0)=0\), \(\varphi\) not constant

Curated by Paata Ivanisvili

**Status: CLAIM. Audited by another AI agent (`AUDIT-GROWTH-3.md`, first verdict: valid with minor fixes; they concern only the text around the proof and are entered here, see section 7). A further AI agent, which saw only the statement, found its own complete proof (`BLIND-GROWTH-3.md`). Not refereed, not checked by a human.** Written by an AI worker (Grok Build), 22 December 2026. This text extends Theorem 1 of `GROWTH.md` (the case \(\varphi''(0)\ne0\)) to nonlinearities of any order. The proof is complete and self-contained; it does not use `GROWTH.md`. It is also shorter: the arithmetic part (section 1) works for all degrees at once, and the transport is proved without explicit constants. No theorem from the literature is used. The computations in section 6 are sanity checks and are not used.

## 0. Result

\(\mathbb T=\mathbb R/2\pi\mathbb Z\), \(u=\sum_nu_ne^{inx}\), \(\|u\|_{H^\sigma}^2=\sum_n(1+n^2)^\sigma|u_n|^2\). Let \(\varphi\) be real-valued and real analytic near \(0\in\mathbb R\), not constant, with \(\varphi'(0)=0\). Let \(q\ge2\) be the smallest integer \(\ge1\) with \(\varphi^{(q)}(0)\neq0\). Consider
\[
iu_t+u_{xx}=\varphi(|u|^2)u,\qquad x\in\mathbb T. \tag{NLS}
\]
Examples: \(\varphi(y)=\pm y^q\), that is \(iu_t+u_{xx}=\pm|u|^{2q}u\), with any integer \(q\ge2\).

**Theorem 1.** *Let \(\sigma>3\).*

(i) *For all \(0<\delta\le1\le K\) there are a trigonometric polynomial \(u_0\) and a time \(T>0\) such that the solution \(u\) of (NLS) with \(u(0)=u_0\) exists on \([0,T]\) and*
\[
\|u_0\|_{H^\sigma}\le\delta,\qquad\|u(T)\|_{H^\sigma}\ge K .
\]

(ii) *For every \(A>1\) there are \(C,\varepsilon_0>0\), depending only on \(\varphi,\sigma,A\), such that for every \(0<\varepsilon<\varepsilon_0\) there are a trigonometric polynomial \(u_0\) with \(\|u_0\|_{H^\sigma}\le\varepsilon\) and a time \(0<T\le C\varepsilon^{-2q}\) such that the solution exists on \([0,T]\) and \(\|u(T)\|_{H^\sigma}\ge A\varepsilon\).*

*In (i) and (ii) one can choose \(u_0\) odd, and one can also choose \(u_0\) even.*

"Solution" means a solution in \(C([0,T];\ell^1)\) (absolutely convergent Fourier series), see section 4. The time \(\varepsilon^{-2q}\) in (ii) is optimal: we may assume \(\varphi(0)=0\); \(H^\sigma\) is an algebra, so \(\|\varphi(|u|^2)u\|_{H^\sigma}\le C\|u\|_{H^\sigma}^{2q+1}\) for small \(u\), and by Duhamel's formula all data with \(\|u_0\|_{H^\sigma}\le\varepsilon\) stay below \(A\varepsilon\) for \(|t|\le c\,\varepsilon^{-2q}\).

If \(\varphi\) is constant, then (NLS) is linear and all norms are constant. So for \(\varphi'(0)=0\) the statement (i) holds if and only if the equation is not linear. As far as I know, the case \(\varphi'(0)\ne0\) stays open, except for affine \(\varphi\): then the equation is the integrable cubic one, and its conservation laws bound the \(H^\sigma\) norms with integers \(\sigma\ge1\).

**Idea.** The same chain of resonances of degree six as in `GROWTH.md`, now with spectators. For \(q>2\) each hop along the chain can use any \(q-2\) of the \(3J\) low modes as spectators, so the hopping rate is \(\gamma\approx J^{q-2}\). The detuning caused by the change of the low modes grows by the same factor. So the condition \(\eta\lesssim1/J\), and with it \(\sigma>3\), is the same for all \(q\). Hops over several links are possible for \(q\ge4\), but their rate is smaller by the factor \(J^{-2}\).

## 1. Chains of resonances

**1.1 Definitions.** Let \(J\ge0\). We use \(2J\) variables \(s_1,t_1,\dots,s_J,t_J\). Put \(M_0=1\) and for \(1\le r\le J\)
\[
M_r=M_{r-1}+(s_r-t_r)^2,\quad\alpha_r=M_{r-1}+s_r^2-2s_rt_r,\quad\beta_r=M_{r-1}+t_r^2-2s_rt_r,\quad g_r=M_{r-1}-s_rt_r . \tag{1.1}
\]
These are polynomials with integer coefficients. The functions with index \(r\) depend only on the variables with index at most \(r\). We have identically
\[
M_r+2g_r=M_{r-1}+\alpha_r+\beta_r,\qquad M_r^2+2g_r^2=M_{r-1}^2+\alpha_r^2+\beta_r^2 . \tag{1.2}
\]
*Proof.* Let \(s=s_r\), \(t=t_r\), \(M=M_{r-1}\). Then
\[
(s-t)^2+2(-st)=s^2+t^2-4st=(s^2-2st)+(t^2-2st),
\]
\[
(s-t)^4+2s^2t^2=s^4-4s^3t+8s^2t^2-4st^3+t^4=(s^2-2st)^2+(t^2-2st)^2 .
\]
The first line gives the first identity. The difference of the two sides of the second identity is \(2M\) times the difference in the first line plus the difference in the second line. \(\square\)

Let \(\mathcal L\) be the set of the \(4J+1\) labels \(M_0,\dots,M_J\), \(\alpha_r,\beta_r,g_r\) (\(1\le r\le J\)), and let \(f_\ell\) be the function with the name \(\ell\in\mathcal L\). The labels \(\alpha_r,\beta_r,g_r\) are called *low*. For \(1\le r\le J\) let \(e^{(r)}\in\mathbb Z^{\mathcal L}\) be the vector with the components \(1\) at \(M_r\), \(2\) at \(g_r\), \(-1\) at \(M_{r-1},\alpha_r,\beta_r\), and \(0\) at all other labels. Let \(\mathcal V_{\mathbb R}\) be the real span of \(e^{(1)},\dots,e^{(J)}\) and \(\mathcal V=\mathcal V_{\mathbb R}\cap\mathbb Z^{\mathcal L}\). The component of \(\sum_rm_re^{(r)}\) at \(\alpha_r\) is \(-m_r\). So \(\mathcal V=\{\sum_rm_re^{(r)}:m_r\in\mathbb Z\}\). By (1.2) \(\sum_\ell v_\ell f_\ell=\sum_\ell v_\ell f_\ell^2=0\) identically for \(v\in\mathcal V_{\mathbb R}\), and \(\sum_\ell v_\ell=0\).

**Lemma 1.** *Let \(v\in\mathbb R^{\mathcal L}\). If \(\sum_\ell v_\ell f_\ell=0\) identically, or if \(\sum_\ell v_\ell f_\ell^2=0\) identically, then \(v\in\mathcal V_{\mathbb R}\). In particular \(\sum_\ell v_\ell=0\).*

*Proof.* Induction on \(J\). For \(J=0\) the only function is \(M_0=1\), so \(v=0\). Let \(J\ge1\), and let \(v_1,v_2,v_3,v_4\) be the components of \(v\) at \(M_J,\alpha_J,\beta_J,g_J\). The functions with the other labels, and \(M_{J-1}\), do not depend on \(s=s_J\) and \(t=t_J\). In the first case the part of degree two in \((s,t)\) vanishes:
\[
v_1(s-t)^2+v_2(s^2-2st)+v_3(t^2-2st)-v_4st=0 .
\]
The coefficients of \(s^2,t^2,st\) give \(v_1+v_2=0\), \(v_1+v_3=0\), \(2v_1+2v_2+2v_3+v_4=0\). In the second case the part of degree four vanishes:
\[
v_1(s-t)^4+v_2(s^2-2st)^2+v_3(t^2-2st)^2+v_4s^2t^2=0 .
\]
The coefficients of \(s^4,t^4,s^2t^2\) give \(v_1+v_2=0\), \(v_1+v_3=0\), \(6v_1+4v_2+4v_3+v_4=0\). In both cases \((v_1,v_2,v_3,v_4)=v_1(1,-1,-1,2)\). So the vector \(v-v_1e^{(J)}\) vanishes at the four labels with index \(J\), and it satisfies the same identity as \(v\). It belongs to the chain with \(J-1\) links, and we use the induction hypothesis. \(\square\)

**Lemma 2.** *Let \(c,e\in\mathbb R^{\mathcal L}\), \(\sum_\ell c_\ell=1\), and suppose that*
\[
\Big(\sum_\ell e_\ell f_\ell\Big)^2=\sum_\ell c_\ell f_\ell^2\quad\text{identically.} \tag{1.3}
\]
*Then \(\sum_\ell e_\ell f_\ell=f_{\ell_*}\) or \(\sum_\ell e_\ell f_\ell=-f_{\ell_*}\) identically, for some \(\ell_*\in\mathcal L\). If \(e=c\), the sign is \(+\).*

*Proof.* *Step 1.* We show, without the hypothesis \(\sum c_\ell=1\), that \(\sum_\ell e_\ell f_\ell=pf_{\ell_*}\) with a real number \(p\) and some \(\ell_*\). Induction on \(J\); for \(J=0\) this is clear. Let \(J\ge1\), \(M=M_{J-1}\), \(s=s_J\), \(t=t_J\), and let \(e_1,\dots,e_4\) and \(c_1,\dots,c_4\) be the components of \(e\) and \(c\) at \(M_J,\alpha_J,\beta_J,g_J\). By (1.1)
\[
\sum_\ell e_\ell f_\ell=N+Q,\qquad\sum_\ell c_\ell f_\ell^2=D+2M\tilde Q+Q_4,
\]
where \(N,D,M\) do not depend on \(s,t\), where
\[
N=\sum_{\ell\ \text{of index}<J}e_\ell f_\ell+(e_1+e_2+e_3+e_4)M,\qquad D=\sum_{\ell\ \text{of index}<J}c_\ell f_\ell^2+(c_1+c_2+c_3+c_4)M^2 ,
\]
and where \(Q=As^2+Bst+Ct^2\), \(\tilde Q=\tilde As^2+\tilde Bst+\tilde Ct^2\) with
\[
A=e_1+e_2,\quad C=e_1+e_3,\quad B=-2(e_1+e_2+e_3)-e_4,\qquad\tilde A=c_1+c_2,\quad\tilde C=c_1+c_3,\quad\tilde B=-2(c_1+c_2+c_3)-c_4,
\]
\[
Q_4=c_1(s-t)^4+c_2(s^2-2st)^2+c_3(t^2-2st)^2+c_4s^2t^2 .
\]
The coefficients of \(s^4,s^3t,s^2t^2,st^3,t^4\) in \(Q_4\) are \(\tilde A\), \(-4\tilde A\), \(6c_1+4c_2+4c_3+c_4=2\tilde A+2\tilde C-\tilde B\), \(-4\tilde C\), \(\tilde C\). The parts of degree 0, 2, 4 in \((s,t)\) of (1.3) are
\[
N^2=D,\qquad NQ=M\tilde Q,\qquad Q^2=Q_4 , \tag{1.4}
\]
and the last equation says
\[
A^2=\tilde A,\quad AB=-2\tilde A,\quad C^2=\tilde C,\quad BC=-2\tilde C,\quad B^2+2AC=2\tilde A+2\tilde C-\tilde B . \tag{1.5}
\]
If \(A\ne0\), then \(B=-2A\); if \(C\ne0\), then \(B=-2C\).

- *\(A\ne0\) and \(C\ne0\).* Then \(A=C=:p\), \(B=-2p\), \(Q=p(s-t)^2\). By (1.5) \(\tilde A=\tilde C=p^2\) and \(\tilde B=4p^2-6p^2=-2p^2\). So \(\tilde Q=pQ\). By (1.4) \(N=pM\), and \(N+Q=pM_J\).
- *\(A\ne0\) and \(C=0\).* Put \(p=A\). Then \(B=-2p\), \(Q=p(s^2-2st)\), \(\tilde A=p^2\), \(\tilde C=0\), \(\tilde B=2p^2-4p^2=-2p^2\), \(\tilde Q=pQ\). So \(N=pM\) and \(N+Q=p\alpha_J\).
- *\(A=0\) and \(C\ne0\).* In the same way \(N+Q=C\beta_J\).
- *\(A=C=0\) and \(B\ne0\).* Put \(p=-B\). Then \(Q=-pst\), \(\tilde A=\tilde C=0\), \(\tilde B=-p^2\), \(\tilde Q=pQ\). So \(N=pM\) and \(N+Q=pg_J\).
- *\(A=B=C=0\).* Then \(Q=0\), \(\sum e_\ell f_\ell=N\) and \(N^2=D\). This is an identity of the form (1.3) for the chain with \(J-1\) links: the coefficients are those of \(e\) and \(c\), where \(\sum_ie_i\) and \(\sum_ic_i\) are added at the label \(M_{J-1}\). By the induction hypothesis \(N=pf_{\ell_*}\).

*Step 2.* So \(\sum c_\ell f_\ell^2=p^2f_{\ell_*}^2\). Lemma 1, applied to \(c-p^2\delta_{\ell_*}\) (\(\delta_{\ell_*}\) is the unit vector), gives \(1=\sum c_\ell=p^2\). If \(e=c\), then \(\sum_\ell c_\ell f_\ell=pf_{\ell_*}\), and Lemma 1, applied to \(c-p\,\delta_{\ell_*}\), gives \(p=\sum c_\ell=1\). \(\square\)

**1.2 Integer modes.** Fix an integer \(q\ge1\). A *relation* consists of two \((q+1)\)-tuples of integers, the left entries \(n_1,\dots,n_{q+1}\) and the right entries \(n_1',\dots,n_{q+1}'\), with
\[
\sum_in_i=\sum_in_i',\qquad\sum_in_i^2=\sum_in_i'^2 . \tag{1.6}
\]

**Lemma 3.** *There are finitely many polynomials in \(s_1,t_1,\dots,s_J,t_J\) (they depend on \(J\) and \(q\)), none of them identically zero, such that the following holds at every rational point at which none of them vanishes. The \(8J+2\) numbers \(\pm f_\ell\) are pairwise different. Let \(d\ge1\) be an integer such that all \(df_\ell\) are integers, let \(\Lambda=\{df_\ell:\ell\in\mathcal L\}\), and let \(\Lambda_*=\Lambda\) or \(\Lambda_*=\Lambda\cup(-\Lambda)\). Then:*

(C1) *If \(2q+1\) of the entries of a relation are in \(\Lambda_*\), then so is the last one.*

(C2) *Let two \((q+1)\)-tuples with entries in \(\Lambda_*\) be given. For \(\theta=\pm1\) let \(v^\theta_\ell\) be the number of left entries equal to \(\theta df_\ell\) minus the number of right entries equal to \(\theta df_\ell\). The two tuples form a relation if and only if \(v^{+}\in\mathcal V\) and \(v^{-}\in\mathcal V\).*

*Proof.* The list consists of the following polynomials, as far as they are not identically zero: \(f_\ell-f_{\ell'}\) and \(f_\ell+f_{\ell'}\); \((\sum e_\ell f_\ell)^2-\sum c_\ell f_\ell^2\) with integers \(c_\ell,e_\ell\), \(\sum c_\ell=1\), \(\sum|c_\ell|\le2q+1\), \(\sum|e_\ell|\le2q+1\); \(\sum e_\ell f_\ell\) and \(\sum c_\ell f_\ell^2\) with integers, \(\sum|e_\ell|\le2q+2\), \(\sum|c_\ell|\le2q+2\). These are finitely many. The functions \(f_\ell-f_{\ell'}\) (\(\ell\ne\ell'\)) and \(f_\ell+f_{\ell'}\) are not identically zero: otherwise by Lemma 1 \(\delta_\ell-\delta_{\ell'}\) or \(\delta_\ell+\delta_{\ell'}\) is in \(\mathcal V_{\mathbb R}\); but a non-zero element of \(\mathcal V_{\mathbb R}\) has at least three non-zero components (at \(\alpha_r,\beta_r,g_r\) for some \(r\)), and the sum of its components is 0, while the sum of the components of \(\delta_\ell+\delta_{\ell'}\) is 2. So at a point as in the lemma the numbers \(\pm f_\ell\) are pairwise different, and every element of \(\Lambda_*\) is \(\theta df_\ell\) with a unique label \(\ell\) and a unique sign \(\theta\).

(C1) By symmetry we may assume that \(n'_{q+1}\) is the last entry. Let \(c_\ell\) be the number of left entries with label \(\ell\) minus the number of entries among \(n_1',\dots,n_q'\) with label \(\ell\), and let \(e_\ell\) be the sum of the signs of these left entries minus the sum of the signs of these right entries. Then \(\sum c_\ell=1\), \(\sum|c_\ell|\le2q+1\), \(\sum|e_\ell|\le2q+1\), \(n_{q+1}'=d\sum e_\ell f_\ell\) and \(n_{q+1}'^2=d^2\sum c_\ell f_\ell^2\). So \((\sum e_\ell f_\ell)^2-\sum c_\ell f_\ell^2\) vanishes at our point. So it is identically zero, and by Lemma 2 \(n_{q+1}'=\pm df_{\ell_*}\). If \(\Lambda_*=\Lambda\), then all signs are \(+\), \(e=c\), and \(n_{q+1}'=df_{\ell_*}\).

(C2) Put \(c=v^{+}+v^{-}\), \(e=v^{+}-v^{-}\). (1.6) says that \(\sum e_\ell f_\ell=0\) and \(\sum c_\ell f_\ell^2=0\) at our point. If \(v^\pm\in\mathcal V\), this is true. Conversely, if (1.6) holds, then these two functions are not on the list, so they vanish identically. By Lemma 1 \(c,e\in\mathcal V_{\mathbb R}\), so \(v^\pm=\frac12(c\pm e)\in\mathcal V_{\mathbb R}\cap\mathbb Z^{\mathcal L}=\mathcal V\). \(\square\)

**Lemma 4.** *For all integers \(J,R\ge1\) there is a rational point as in Lemma 3 with*
\[
|\alpha_r|,|\beta_r|,|g_r|\le\frac2R\quad(1\le r\le J),\qquad M_j>0,\quad M_j^2\ge1+\frac j{2R^2}\quad(0\le j\le J). \tag{1.7}
\]

*Proof.* Consider the real point defined recursively by \(s_r=(M_{r-1}+\frac1R)^{1/2}\), \(t_r=M_{r-1}/s_r\). There \(g_r=0\), \(\alpha_r=s_r^2-M_{r-1}=\frac1R\) and \(\beta_r=t_r^2-M_{r-1}=\frac{M_{r-1}^2}{M_{r-1}+1/R}-M_{r-1}=-\frac{M_{r-1}}{RM_{r-1}+1}\in(-\frac1R,0)\). By (1.1) \(M_r\ge M_{r-1}\ge1\), and by (1.2) \(M_r^2=M_{r-1}^2+\alpha_r^2+\beta_r^2>M_{r-1}^2+\frac1{R^2}\), so \(M_j^2\ge1+\frac j{R^2}\). So at this point all inequalities in (1.7) for \(r,j\ge1\) hold strictly. They hold in a neighbourhood. The zero set of a non-zero polynomial has no interior points, so the neighbourhood contains a rational point at which none of the polynomials of Lemma 3 vanishes. \(\square\)

## 2. The resonant system on a chain

**2.1 The equations.** For \(a\in\ell^1(\mathbb Z)\) let
\[
\mathcal R(a)_n=\sum a_{n_1}\cdots a_{n_{q+1}}\bar a_{n_1'}\cdots\bar a_{n_q'}\qquad(n\in\mathbb Z), \tag{2.1}
\]
where the sum is over all integers such that \((n_1,\dots,n_{q+1};n_1',\dots,n_q',n)\) is a relation. Then \(\|\mathcal R(a)\|_1\le\|a\|_1^{2q+1}\) (norm of \(\ell^1\)). For \(\mu\ne0\) consider the *resonant system*
\[
i\dot a=\mu\,\mathcal R(a). \tag{2.2}
\]
Fix \(J\ge1\), a point as in Lemma 3, \(d\) and \(\Lambda\). We treat three cases at the same time: \(\nu=1\), \(\Lambda_*=\Lambda\) (general data); \(\nu=2\), \(\Lambda_*=\Lambda\cup(-\Lambda)\), \(\epsilon=1\) or \(\epsilon=-1\), and only sequences with \(a_{-n}=\epsilon a_n\) for all \(n\) (even or odd data). If \(a\) has its support in \(\Lambda_*\), then so has \(\mathcal R(a)\), by (C1). The relations are invariant under \(n\mapsto-n\), so \(a_{-n}=\epsilon a_n\) implies \(\mathcal R(a)_{-n}=\epsilon^{2q+1}\mathcal R(a)_n=\epsilon\mathcal R(a)_n\). So (2.2) is an ordinary differential equation for the numbers \(a_\ell:=a_{df_\ell}\), \(\ell\in\mathcal L\). We write \(z_j=a_{M_j}\).

**2.2 Averages.** Let \(\theta_{M_0}\) and \(\theta_\ell\), \(\ell\) low, be \(3J+1\) independent random variables with the uniform distribution on \(\mathbb R/2\pi\mathbb Z\), and let
\[
\theta_{M_j}=\theta_{M_0}+\sum_{r\le j}(\theta_{\alpha_r}+\theta_{\beta_r}-2\theta_{g_r})\qquad(1\le j\le J). \tag{2.3}
\]
For \(k\in\mathbb Z^{\mathcal L}\)
\[
\mathbb E\,e^{i\sum_\ell k_\ell\theta_\ell}=1\ \text{ if }k\in\mathcal V,\qquad=0\ \text{ otherwise.} \tag{2.4}
\]
*Proof.* Let \(S_r=\sum_{j\ge r}k_{M_j}\). Then \(\sum k_\ell\theta_\ell=S_0\theta_{M_0}+\sum_r\big((k_{\alpha_r}+S_r)\theta_{\alpha_r}+(k_{\beta_r}+S_r)\theta_{\beta_r}+(k_{g_r}-2S_r)\theta_{g_r}\big)\). The expectation is 1 if all these integer coefficients vanish, and 0 otherwise. They vanish if and only if \(k=\sum_rS_re^{(r)}\) (the component of this sum at \(M_j\) is \(S_j-S_{j+1}\) for \(j\ge1\), with \(S_{J+1}=0\), and \(-S_1\) for \(j=0\)), and this holds for some integers \(S_r\) if and only if \(k\in\mathcal V\). \(\square\)

If \(\nu=2\), let \(\theta'=(\theta'_\ell)\) be an independent copy of \(\theta=(\theta_\ell)\). For the sequence \(a\) put
\[
w=\sum_{\ell\in\mathcal L}a_\ell e^{i\theta_\ell}\ \ (\nu=1),\qquad w=\sum_{\ell\in\mathcal L}a_\ell\big(e^{i\theta_\ell}+\epsilon e^{i\theta'_\ell}\big)\ \ (\nu=2).
\]
Then
\[
\mathcal R(a)_{df_\ell}=\mathbb E\big[|w|^{2q}w\,e^{-i\theta_\ell}\big]\qquad(\ell\in\mathcal L). \tag{2.5}
\]
Indeed, expand \(w^{q+1}\bar w^qe^{-i\theta_\ell}\). The terms correspond to the choices of \(n_1,\dots,n_{q+1},n_1',\dots,n_q'\in\Lambda_*\), where \(\theta\) belongs to the modes in \(\Lambda\) and \(\theta'\) to those in \(-\Lambda\). By (2.4), and because \(\theta,\theta'\) are independent, the expectation of the exponential is 1 if \(v^{+},v^{-}\in\mathcal V\) for the tuples \((n_1,\dots,n_{q+1})\), \((n_1',\dots,n_q',df_\ell)\), and 0 otherwise. By (C2) these are the relations.

**2.3 Conservation laws.** Let \(\kappa\in\mathbb R^{\mathcal L}\) satisfy \(\kappa_{M_j}=\kappa_{M_0}+\sum_{r\le j}(\kappa_{\alpha_r}+\kappa_{\beta_r}-2\kappa_{g_r})\). If \(\theta\) is replaced by \(\theta+\tau\kappa\) and \(\theta'\) by \(\theta'+\tau\kappa\), the joint distribution does not change. So \(\mathbb E|w_\tau|^{2q+2}\), where \(w_\tau\) is formed with \(a_\ell e^{i\tau\kappa_\ell}\) instead of \(a_\ell\), does not depend on \(\tau\). The derivative at \(\tau=0\) is
\[
0=2(q+1)\,\mathrm{Re}\,\mathbb E\Big[|w|^{2q}\bar w\sum_\ell i\kappa_\ell a_\ell\big(e^{i\theta_\ell}[+\epsilon e^{i\theta'_\ell}]\big)\Big]=2(q+1)\nu\sum_\ell\kappa_\ell\,\mathrm{Im}\big(\bar a_\ell\,\mathbb E[|w|^{2q}we^{-i\theta_\ell}]\big) ;
\]
for \(\nu=2\) we used that the exchange of \(\theta\) and \(\theta'\) replaces \(w\) by \(\epsilon w\), so that both terms in the bracket give the same. By (2.2) and (2.5) \(\frac d{dt}|a_\ell|^2=2\mu\,\mathrm{Im}(\bar a_\ell\mathcal R(a)_{df_\ell})\). So \(\sum_\ell\kappa_\ell|a_\ell|^2\) is constant. The numbers \(\kappa_{M_0},\kappa_{\alpha_r},\kappa_{\beta_r},\kappa_{g_r}\) are arbitrary. With \(T_r=\sum_{j\ge r}|z_j|^2\) this means: the quantities
\[
\sum_{j=0}^J|z_j|^2,\qquad|a_{\alpha_r}|^2+T_r,\qquad|a_{\beta_r}|^2+T_r,\qquad|a_{g_r}|^2-2T_r\qquad(1\le r\le J) \tag{2.6}
\]
are constant.

*The data.* From now on let
\[
a_\ell(0)=1\ (\ell\text{ low}),\qquad z_0(0)=\eta\in(0,\tfrac12],\qquad z_j(0)=0\ (1\le j\le J). \tag{2.7}
\]
Then \(T_r(0)=0\) for \(r\ge1\), and for all times
\[
\sum_j|z_j|^2=\eta^2,\quad|a_{\alpha_r}|^2=|a_{\beta_r}|^2=1-T_r,\quad|a_{g_r}|^2=1+2T_r,\quad0\le T_r\le\eta^2 . \tag{2.8}
\]
In particular the solution is bounded and exists for all times.

## 3. Transport along the chain

**Proposition 5.** *Let \(q\ge2\) and \(\mu=1\). There are \(c_*\in(0,\frac12]\) and \(J_*\ge1\), which depend only on \(q\), and numbers \(\gamma=\gamma(q,\nu,J)>0\), such that for all even \(J\ge J_*\) and all \(0<\eta\le c_*/J\) the solution of (2.2) with the initial values (2.7) satisfies at the time \(t_*=\frac J{40\gamma}\)*
\[
\sum_{j=0}^Jj\,|z_j(t_*)|^2\ge\frac J{160}\,\eta^2 . \tag{3.1}
\]

*Proof.* \(C\) denotes positive constants that depend only on \(q\); they can change from line to line. For vectors in \(\mathbb C^{J+1}\) (indices \(0,\dots,J\)) \(\|\cdot\|\) is the Euclidean norm and \(\langle y,z\rangle=\sum\bar y_jz_j\). We assume \(J\ge100\) and \(J\eta\le\frac12\).

*Step 1: removing the phases of the low modes.* For low \(\ell\) let \(I_\ell=|a_\ell|^2\). By (2.8) \(|I_\ell-1|\le2\eta^2\), so \(\frac12\le I_\ell\le2\), and we can write \(a_\ell=\sqrt{I_\ell}\,e^{i\phi_\ell}\) with a \(C^1\) function \(\phi_\ell\), \(\phi_\ell(0)=0\). Put
\[
\Psi_j=\sum_{r\le j}(\phi_{\alpha_r}+\phi_{\beta_r}-2\phi_{g_r}),\qquad\zeta_j=e^{-i\Psi_j}z_j\qquad(0\le j\le J).
\]
In (2.5) we replace \(\theta_\ell\) by \(\theta_\ell-\phi_\ell\) for low \(\ell\) and leave \(\theta_{M_0}\) unchanged. Then \(\theta_{M_j}\) is replaced by \(\theta_{M_j}-\Psi_j\). We do the same with \(\theta'\). The joint distribution does not change. So with
\[
W=\sum_{\ell\ \text{low}}\sqrt{I_\ell}\,\big(e^{i\theta_\ell}[+\epsilon e^{i\theta'_\ell}]\big),\qquad Z=\sum_{j=0}^J\zeta_j\big(e^{i\theta_{M_j}}[+\epsilon e^{i\theta'_{M_j}}]\big),\qquad w=W+Z
\]
(the terms in brackets only for \(\nu=2\)) the system (2.2) becomes
\[
i\dot\zeta_j=\dot\Psi_j\zeta_j+\mathbb E\big[|w|^{2q}we^{-i\theta_{M_j}}\big],\qquad\dot\phi_\ell=-I_\ell^{-1/2}\,\mathrm{Re}\,\mathbb E\big[|w|^{2q}we^{-i\theta_\ell}\big]\quad(\ell\text{ low}). \tag{3.2}
\]
For the second formula divide \(i\dot a_\ell=e^{i\phi_\ell}\,\mathbb E[|w|^{2q}we^{-i\theta_\ell}]\) by \(e^{i\phi_\ell}\) and take the real part. We have \(|\zeta_j|=|z_j|\).

*Step 2: two facts about the averages.*

(a) *Moments.* Let \(\vartheta_1,\dots,\vartheta_m\) be independent and uniformly distributed, \(x_i\in\mathbb C\) and \(p\ge1\) an integer. Then
\[
\mathbb E\Big|\sum_ix_ie^{i\vartheta_i}\Big|^{2p}=\sum_{|k|=p}\Big(\frac{p!}{k!}\Big)^2\prod_i|x_i|^{2k_i}\le p!\,\Big(\sum_i|x_i|^2\Big)^p
\]
(multi-indices \(k\in\mathbb N^m\)). The low angles are independent. The \(J+1\) angles \(\theta_{M_0},\dots,\theta_{M_J}\) are independent too: \(\theta_{M_j}=\theta_{M_{j-1}}+\theta_{\alpha_j}+\theta_{\beta_j}-2\theta_{g_j}\), and \(\theta_{\alpha_j}\) is uniformly distributed and independent of \(\theta_{\beta_j},\theta_{g_j},\theta_{M_0},\dots,\theta_{M_{j-1}}\). So in \(L^p\) of the probability space, for \(1\le p\le2q+2\),
\[
\|W\|_{L^p}\le CJ^{1/2},\qquad\|Z\|_{L^p}\le C\eta,\qquad\Big\|\sum_jy_je^{i\theta_{M_j}}\Big\|_{L^p}\le C\|y\| . \tag{3.3}
\]
The first bound also holds if some of the terms in \(W\) are omitted.

(b) *Charge.* If \(\theta_{M_0}\) is replaced by \(\theta_{M_0}+\tau\), then all \(e^{i\theta_{M_j}}\) are multiplied by \(e^{i\tau}\), and the low angles do not change. So the expectation of a product of exponentials vanishes unless it contains as many factors \(e^{i\theta_{M_j}}\) (with any \(j\)) as factors \(e^{-i\theta_{M_j}}\). The same holds for \(\theta'\).

*Step 3: the equation for \(\zeta\).* We expand \(|w|^{2q}w=(W+Z)^{q+1}(\bar W+\bar Z)^q\) in the first formula (3.2). By (b) the terms with an even number of factors \(Z,\bar Z\) and the terms with exactly one factor \(\bar Z\) (and no \(Z\)) have expectation zero. So
\[
i\dot\zeta_j=\dot\Psi_j\zeta_j+\sum_l\kappa_{jl}\zeta_l+\mathcal N_j,\qquad\kappa_{jl}=(q+1)\,\mathbb E\big[|W|^{2q}e^{i(\theta_{M_l}-\theta_{M_j})}\big], \tag{3.4}
\]
where \(\mathcal N_j\) contains the terms with at least three factors \(Z,\bar Z\) (for \(\nu=2\) the part of \(Z\) with \(\theta'\) does not contribute to the linear terms, by (b)). For \(y\in\mathbb C^{J+1}\), \(\sum_j\bar y_j\mathcal N_j\) is a sum of expectations of products of \(\sum_j\bar y_je^{-i\theta_{M_j}}\), \(m\ge3\) factors \(Z,\bar Z\) and \(2q+1-m\) factors \(W,\bar W\). By Hölder's inequality and (3.3) each of them is at most \(C\|y\|\eta^mJ^{(2q+1-m)/2}\le C\|y\|\eta^3J^{q-1}\). So
\[
\|\mathcal N\|\le CJ^{q-1}\eta^3 . \tag{3.5}
\]

*The coefficients \(\kappa_{jl}\).* They are real, because the distribution of the angles is invariant under \(\theta\mapsto-\theta\), and symmetric. \(\kappa_{jj}=(q+1)\mathbb E|W|^{2q}=:\kappa_0\) does not depend on \(j\). Let \(j=l+s\) with \(s\ge1\), and let \(\rho=\sum_{r=l+1}^{l+s}(\delta_{\alpha_r}+\delta_{\beta_r})\), \(\rho'=\sum_{r=l+1}^{l+s}2\delta_{g_r}\), two multi-indices of length \(2s\), so that \(\theta_{M_l}-\theta_{M_j}=-\sum_n(\rho-\rho')_n\theta_n\). We expand \(W^q\) and \(\bar W^q\) by the multinomial formula, with multi-indices \(k,k'\) for the \(3J\nu\) low angles. The expectation is not zero only if \(k-k'=\rho-\rho'\). Since \(\rho\) and \(\rho'\) have disjoint supports, this means \(k=m+\rho\), \(k'=m+\rho'\) with a multi-index \(m\), \(|m|=q-2s\). So
\[
\kappa_{jl}=(q+1)\sum_{|m|=q-2s}\frac{(q!)^2}{(m+\rho)!\,(m+\rho')!}\,I^{\,m+\frac12(\rho+\rho')}\quad\text{for }2s\le q,\qquad\kappa_{jl}=0\quad\text{for }2s>q , \tag{3.6}
\]
where \(I^{x}=\prod I_\ell^{x_\ell}\) (for \(\nu=2\) with \(I_\ell\) also for the angle \(\theta'_\ell\); the signs \(\epsilon\) cancel, because \(k\) and \(k'\) have the same part \(m\) at the angles \(\theta'\)). Let \(\gamma\) be the value of \(\kappa_{j,j-1}\) if all \(I_\ell\) are replaced by 1. It does not depend on \(j\), because the sum is symmetric in the low labels. Since \(k!\,k'!\le(q!)^2\), and since there are at least \((3J\nu)^{q-2}/(q-2)!\) and at most \((3J\nu)^{q-2s}\) multi-indices \(m\),
\[
C^{-1}J^{q-2}\le\gamma\le CJ^{q-2},\qquad|\kappa_{j,j-1}-\gamma|\le C\eta^2J^{q-2}\le C\eta^2\gamma,\qquad0\le\kappa_{jl}\le CJ^{q-4}\le CJ^{-2}\gamma\ \ (|j-l|\ge2);
\]
for the second estimate we used that each power \(I^x\) in (3.6) has \(|x|=q\) and \(|I_\ell-1|\le2\eta^2\le\frac12\). So
\[
(\kappa_{jl})=\kappa_0+\gamma\mathsf A+\mathsf L,\qquad\mathsf A_{jl}=1\text{ if }|j-l|=1,\ \mathsf A_{jl}=0\text{ otherwise}, \tag{3.7}
\]
where \(\mathsf L\) is real and symmetric, \(\mathsf L_{jl}=0\) for \(j=l\) and for \(|j-l|>\frac q2\), and \(\sum_l|\mathsf L_{jl}|\le C(\eta^2+J^{-2})\gamma\) for every \(j\). So the norm of the matrix \((|\mathsf L_{jl}|)\) is at most \(C(\eta^2+J^{-2})\gamma\).

*Step 4: the differences of the phases.* We show
\[
|\dot\Psi_j-\dot\Psi_{j-1}|\le CJ^{q-1}\eta^2\le CJ\eta^2\gamma\qquad(1\le j\le J). \tag{3.8}
\]
By definition \(\dot\Psi_j-\dot\Psi_{j-1}=\dot\phi_{\alpha_j}+\dot\phi_{\beta_j}-2\dot\phi_{g_j}\). Let \(n\) be one of the labels \(\alpha_j,\beta_j,g_j\). In the second formula (3.2) we expand in \(Z,\bar Z\). By (b) every contributing term with \(Z\) or \(\bar Z\) contains both, so it has at least two such factors.

(a) *Terms with \(Z,\bar Z\).* Let \(W=W_1+W_2\), where \(W_1\) contains the three terms with the angles \(\theta_{\alpha_j},\theta_{\beta_j},\theta_{g_j}\). So \(|W_1|\le3\sqrt2\). We expand in \(W_1,W_2\) as well. A term without factors \(W_1,\bar W_1\) has expectation zero. To see this, let \(\tau\in\mathbb R\) and replace \((\theta_{\alpha_j},\theta_{\beta_j})\) by \((\theta_{\alpha_j}+\tau,\theta_{\beta_j}-\tau)\) if \(n=\alpha_j\) or \(n=\beta_j\), and \((\theta_{g_j},\theta_{\alpha_j})\) by \((\theta_{g_j}+\tau,\theta_{\alpha_j}+2\tau)\) if \(n=g_j\). All angles \(\theta_{M_i}\) and all low angles in \(W_2\) stay the same, so \(Z\) and \(W_2\) do not change, but \(e^{-i\theta_n}\) is multiplied by \(e^{-i\tau}\) or \(e^{i\tau}\). So every contributing term contains a factor \(W_1\) or \(\bar W_1\), which is bounded, \(m\ge2\) factors \(Z,\bar Z\), and \(2q-m\) further factors. By Hölder's inequality and (3.3) it is at most \(C\eta^mJ^{(2q-m)/2}\le C\eta^2J^{q-1}\).

(b) *Terms without \(Z,\bar Z\).* With multi-indices \(k\) for the \(3J\nu\) low angles
\[
P_n(I):=I_n^{-1/2}\,\mathbb E\big[|W|^{2q}We^{-i\theta_n}\big]=\sum_{|k|=q}\frac{(q+1)!\,q!}{(k+\delta_n)!\,k!}\,I^k .
\]
This is a polynomial of degree \(q\) in the \(3J\) variables \(I_\ell\), with coefficients between 0 and \(C\) times the number of \(k\) with the same \(I^k\). For \(\frac12\le I_\ell\le2\) we have \(|\partial P_n/\partial I_\ell|\le CJ^{q-1}\), because at most \(CJ^{q-1}\) of the multi-indices \(k\) contain the label \(\ell\). If \(n'\) is another low label, then \(P_{n'}\) arises from \(P_n\) by exchange of the variables \(I_n\) and \(I_{n'}\). So \(|P_n(I)-P_{n'}(I)|\le CJ^{q-1}|I_n-I_{n'}|\). By (2.8) \(|P_{\alpha_j}+P_{\beta_j}-2P_{g_j}|\le CJ^{q-1}T_j\le CJ^{q-1}\eta^2\).

(a) and (b) give (3.8).

*Step 5: two observables.* From now on we use the time \(\tau=\gamma t\), and \('\) is the derivative with respect to \(\tau\). By (3.4), (3.5) and (3.7)
\[
i\zeta'=\gamma^{-1}(\dot\Psi+\kappa_0)\zeta+\mathsf A\zeta+\gamma^{-1}\mathsf L\zeta+\gamma^{-1}\mathcal N,\qquad\gamma^{-1}\|\mathcal N\|\le CJ\eta^3, \tag{3.9}
\]
where \(\dot\Psi\) is the diagonal matrix with the entries \(\dot\Psi_j\). Let
\[
\lambda_j=1\ \ (1\le j\le\tfrac J2),\qquad\lambda_j=\tfrac{2(J-j)}J\ \ (\tfrac J2\le j\le J),\qquad f(j)=\sum_{i=1}^j\lambda_i\quad(f(0)=0).
\]
Then \(0\le f(j)\le j\), \(f\) is non-decreasing, \(f(j)=j\) for \(j\le\frac J2\), and \(|f(j)-f(l)|\le|j-l|\). Put \(\zeta_{-1}=\zeta_{J+1}=0\) and
\[
F=\sum_{j=0}^Jf(j)|\zeta_j|^2,\qquad G=\sum_{j=1}^J\lambda_jw_j,\quad w_j=2\,\mathrm{Im}(\bar\zeta_j\zeta_{j-1}).
\]
We have \(G=\langle\zeta,\mathsf B\zeta\rangle\) with the Hermitian matrix \((\mathsf B\zeta)_j=-i\lambda_j\zeta_{j-1}+i\lambda_{j+1}\zeta_{j+1}\) (\(\lambda_0=\lambda_{J+1}=0\)), \(\|\mathsf B\|\le2\), so \(|G|\le2\eta^2\).

*Derivative of \(F\).* \(F'=2\,\mathrm{Im}\sum_jf(j)\bar\zeta_j(i\zeta'_j)\). The real diagonal part of (3.9) gives 0. The part \(\mathsf A\) gives \(\sum_jf(j)(w_j-w_{j+1})=\sum_{j=1}^J(f(j)-f(j-1))w_j=G\) (with \(w_0=w_{J+1}=0\)). The part \(\mathsf L\) gives \(\gamma^{-1}\sum_{j,l}(f(j)-f(l))\mathsf L_{jl}\,\mathrm{Im}(\bar\zeta_j\zeta_l)\), because \(\mathsf L\) is symmetric; since \(|f(j)-f(l)|\le\frac q2\) if \(\mathsf L_{jl}\ne0\), this is at most \(C(\eta^2+J^{-2})\eta^2\). The part \(\mathcal N\) gives at most \(2J\eta\cdot CJ\eta^3\). So
\[
|F'-G|\le C(J^2\eta^2+J^{-2})\eta^2 . \tag{3.10}
\]

*Derivative of \(G\).* \(G'=2\,\mathrm{Im}\langle\mathsf B\zeta,i\zeta'\rangle\). The number \(\kappa_0\) gives 0. The matrix \(\dot\Psi\) gives \(2\gamma^{-1}\sum_{j=1}^J\lambda_j(\dot\Psi_j-\dot\Psi_{j-1})\mathrm{Re}(\bar\zeta_{j-1}\zeta_j)\), and by (3.8) this is at most \(CJ\eta^2\cdot\eta^2\). \(\mathsf L\) gives at most \(C(\eta^2+J^{-2})\eta^2\), and \(\mathcal N\) at most \(4\eta\cdot CJ\eta^3\). The part \(\mathsf A\) is computed with \(\zeta'_j=-i(\zeta_{j-1}+\zeta_{j+1})\):
\[
w_j'=2\,\mathrm{Re}\big(|\zeta_{j-1}|^2-|\zeta_j|^2+\bar\zeta_{j+1}\zeta_{j-1}-\bar\zeta_j\zeta_{j-2}\big)\qquad(1\le j\le J),
\]
and summation by parts gives, with \(\lambda_1=1\) and \(\lambda_J=0\),
\[
\sum_{j=1}^J\lambda_jw_j'=2|\zeta_0|^2-2\sum_{j=1}^{J-1}(\lambda_j-\lambda_{j+1})|\zeta_j|^2+2\sum_{j=1}^{J-1}(\lambda_j-\lambda_{j+1})\mathrm{Re}(\bar\zeta_{j+1}\zeta_{j-1}) .
\]
Here \(\lambda_j-\lambda_{j+1}=0\) for \(j<\frac J2\) and \(\lambda_j-\lambda_{j+1}=\frac2J\) for \(\frac J2\le j\le J-1\). So with \(m=\sum_{j\ge J/2-1}|\zeta_j|^2\)
\[
G'\ge2|\zeta_0|^2-\frac8J\,m-C(J\eta^2+J^{-2})\eta^2 . \tag{3.11}
\]

*Step 6: conclusion.* Let \(0\le\tau\le\frac J{40}\). Put \(\omega=J^2\eta^2+J^{-1}\le c_*^2+J_*^{-1}\). We choose \(c_*\) small and \(J_*\ge100\) large, depending only on \(q\), so that \(C\omega\) is as small as needed in the following finitely many places.

(a) By (3.10) \(|F'|\le2\eta^2+C\omega\eta^2\le3\eta^2\) and \(F(0)=0\). So \(F\le3\tau\eta^2\le\frac{3J}{40}\eta^2\). For \(j\ge\frac J2-1\) we have \(f(j)\ge\frac J2-1\ge\frac J3\), so \(m\le\frac9{40}\eta^2\). Therefore \(\int_0^\tau\frac8Jm\,d\tau'\le\frac J{40}\cdot\frac8J\cdot\frac9{40}\eta^2=\frac{9}{200}\eta^2\).

(b) By (3.9) \((|\zeta_0|^2)'=2\,\mathrm{Im}(\bar\zeta_0\,i\zeta_0')\ge-2|\zeta_0||\zeta_1|-C(\eta^2+J^{-2}+J\eta^2)\eta^2\ge-\frac32\eta^2\), because \(2|\zeta_0||\zeta_1|\le\eta^2\). So \(|\zeta_0(\tau)|^2\ge(1-\frac32\tau)\eta^2\), and \(\int_0^{1/2}2|\zeta_0|^2d\tau\ge2\big(\frac12-\frac3{16}\big)\eta^2=\frac58\eta^2\).

(c) \(G(0)=0\), because \(\zeta_j(0)=0\) for \(j\ge1\). The last term in (3.11), integrated over \([0,\frac J{40}]\), is at most \(C\omega\eta^2\). So
\[
G(\tau)\ge\Big(\frac58-\frac9{200}-C\omega\Big)\eta^2\ge\frac12\eta^2\quad\Big(\frac12\le\tau\le\frac J{40}\Big),\qquad G(\tau)\ge-\Big(\frac9{200}+C\omega\Big)\eta^2\ge-\frac18\eta^2\quad\Big(0\le\tau\le\frac12\Big).
\]

(d) By (3.10) and (c), at \(\tau=\frac J{40}\)
\[
F\ge\frac12\eta^2\Big(\frac J{40}-\frac12\Big)-\frac1{16}\eta^2-\frac J{40}\,C\omega\,\eta^2\ge\Big(\frac J{80}-\frac5{16}-\frac J{320}\Big)\eta^2\ge\frac J{160}\eta^2 ,
\]
because \(\frac5{16}\le\frac J{320}\) for \(J\ge100\). Since \(f(j)\le j\) and \(|\zeta_j|=|z_j|\), this is (3.1). \(\square\)

**Other values of \(\mu\).** Since \(\mathcal R(\bar a)=\overline{\mathcal R(a)}\), the function \(a(\mu\tau)\) for \(\mu>0\), and \(\overline{a(|\mu|\tau)}\) for \(\mu<0\), solves (2.2) with this \(\mu\) and has the same real initial values. So (3.1) holds for it at the time
\[
\tau_*=\frac J{40\,\gamma\,|\mu|} . \tag{3.12}
\]

## 4. Approximation by the resonant system

Replacing \(u\) by \(e^{i\varphi(0)t}u\) we may assume \(\varphi(0)=0\). Then \(\varphi(y)=\mu y^q+\sum_{j>q}\varphi_jy^j\) with \(\mu=\frac1{q!}\varphi^{(q)}(0)\ne0\). Fix \(r_\varphi\in(0,1]\) with \(\sum_{j>q}|\varphi_j|(2r_\varphi)^{2j}<\infty\). \(\|\cdot\|_1\) is the norm of \(\ell^1(\mathbb Z)\), also for the sequence of the Fourier coefficients of a function; \(\|uv\|_1\le\|u\|_1\|v\|_1\).

*Dilation.* Let \(k\ge1\) be an integer. If \(U(t,\theta)\) solves
\[
iU_t+k^2U_{\theta\theta}=\varphi(|U|^2)U, \tag{4.1}
\]
then \(u(t,x)=U(t,kx)\) solves (NLS), \(u_{km}=U_m\), and the other \(u_n\) vanish.

*Local theory.* The linear group of (4.1) is isometric in \(\ell^1\), and the nonlinearity is Lipschitz on \(\{\|U\|_1\le r_\varphi\}\). So for \(\|U(0)\|_1<r_\varphi/2\) there is a unique solution in \(C(I;\ell^1)\), and it can be continued as long as \(\|U(t)\|_1<r_\varphi/2\). If \(U(0)\) is a trigonometric polynomial, then the solution is smooth in \(x\): let \(s>0\), \(H\ge1\) and \(h_m=\min((1+|m|)^s,H)\). Then \(h_{m_1+\dots+m_p}\le p^s\sum_ih_{m_i}\), so \(\sum_mh_m|(\varphi(|U|^2)U)_m|\le\sum_{j\ge q}|\varphi_j|(2j+1)^{s+1}\|U\|_1^{2j}\sum_mh_m|U_m|\le C\sum_mh_m|U_m|\) for \(\|U\|_1\le r_\varphi\) (with \(\varphi_q=\mu\)). Gronwall's inequality gives a bound for \(\sum_mh_m|U_m(t)|\) on compact intervals which does not depend on \(H\), and we let \(H\to\infty\).

**Proposition 6.** *Let \(a:[0,\tau_*]\to\ell^1(\mathbb Z)\) be a \(C^1\) solution of (2.2) with support in a finite set. There are \(\varrho_0,C>0\), which depend only on \(\varphi\), \(\tau_*\) and \(\sup\|a\|_1\), such that for all integers \(k\ge1\) and \(0<\varrho\le\varrho_0\) the solution \(U\) of (4.1) with \(U(0)=\varrho\,a(0)\) exists on \([0,\varrho^{-2q}\tau_*]\) and*
\[
\sum_m\big|U_m(t)-e^{-ik^2m^2t}\varrho\,a_m(\varrho^{2q}t)\big|\le C\varrho^3\qquad(0\le t\le\varrho^{-2q}\tau_*).
\]

*Proof.* In this proof \(C\) depends only on the quantities in the proposition. Put \(V_m(t)=e^{ik^2m^2t}U_m(t)\). Then \(V\) is in \(C^1\) with values in \(\ell^1\), and
\[
iV'=\mu\,\mathcal R(V)+\mu\,\mathcal N(t,V)+\mathcal W(t,V),\qquad\mathcal N(t,V)_m=\sum e^{ik^2\Omega t}V_{n_1}\cdots V_{n_{q+1}}\bar V_{n_1'}\cdots\bar V_{n_q'},
\]
where the sum is over all \(\sum_in_i=\sum_in_i'+m\) with \(\Omega:=m^2+\sum_in_i'^2-\sum_in_i^2\ne0\), and \(\|\mathcal W(t,V)\|_1\le C\|V\|_1^{2q+3}\) for \(\|V\|_1\le r_\varphi\). So \(\|V'\|_1\le C\|V\|_1^{2q+1}\). The function \(b(t)=\varrho a(\varrho^{2q}t)\) satisfies \(ib'=\mu\mathcal R(b)\), because \(\mathcal R\) is homogeneous of degree \(2q+1\). Let \(A_0=1+\sup\|a\|_1\), and let \([0,T')\) be the largest interval in \([0,\varrho^{-2q}\tau_*]\) on which the solution exists and \(\|V\|_1<2A_0\varrho\); we assume \(2A_0\varrho_0<r_\varphi/2\). For \(0\le t<T'\):

- \(\int_0^t\|\mathcal W\|_1dt'\le C\varrho^{-2q}\varrho^{2q+3}=C\varrho^3\).
- In \(\int_0^t\mathcal N\,dt'\) we integrate each term by parts. Since \(|k^2\Omega|\ge1\), the \(\ell^1\) norm of the integral is at most \(2\sup\|V\|_1^{2q+1}+(2q+1)\,t\,\sup\|V\|_1^{2q}\sup\|V'\|_1\le C\varrho^{2q+1}+C\varrho^{-2q}\varrho^{4q+1}\le C\varrho^{2q+1}\le C\varrho^3\).
- \(\|\mathcal R(V)-\mathcal R(b)\|_1\le C\varrho^{2q}\|V-b\|_1\).

So \(\|V(t)-b(t)\|_1\le C\varrho^3+C\varrho^{2q}\int_0^t\|V-b\|_1dt'\), and Gronwall's inequality gives \(\|V(t)-b(t)\|_1\le C\varrho^3\), because \(\varrho^{2q}t\le\tau_*\). For small \(\varrho\) this implies \(\|V\|_1\le(A_0-1)\varrho+C\varrho^3\le A_0\varrho\) on \([0,T')\). So the solution exists on the whole interval \([0,\varrho^{-2q}\tau_*]\), and the estimate holds there. \(\square\)

**Proof of Theorem 1.** Let \(\sigma>3\) and \(A\ge1\). All choices in the next paragraph depend only on \(\varphi,\sigma,A\) (and on the case: general, even, odd).

*The chain.* Choose an integer \(N\ge1\) with \((1+N)^\sigma\ge2^{\sigma+2}A^2\). For an integer \(R\ge1\) put \(J=320NR^2\) and \(\eta=c_*/J\), with \(c_*\) from Proposition 5. Then \(J\) is even, and
\[
\frac{3J(2/R)^{2\sigma}}{\eta^2}=3c_*^{-2}J^3\,4^\sigma R^{-2\sigma}=3c_*^{-2}(320N)^3\,4^\sigma R^{6-2\sigma} .
\]
Since \(\sigma>3\), we can fix \(R\) so large that \(J\ge J_*\) and
\[
3J\Big(\frac2R\Big)^{2\sigma}\le\eta^2 . \tag{4.2}
\]
Fix a rational point as in Lemma 4 for these \(J,R\), and \(d,\Lambda,\Lambda_*,\nu\) as in section 2. Let \(a\) be the solution of (2.2) with \(\mu=\frac1{q!}\varphi^{(q)}(0)\) and the initial values (2.7) (and \(a_{-n}=\epsilon a_n\) if \(\nu=2\)), let \(\tau_*\) be as in (3.12), and let \(z_j=a_{dM_j}(\tau_*)\). By Jensen's inequality for the convex function \(y\mapsto y^\sigma\) and the weights \(|z_j|^2/\eta^2\), whose sum is 1, by (1.7) and by (3.1)
\[
\sum_jM_j^{2\sigma}|z_j|^2\ge\eta^2\Big(\sum_jM_j^2\frac{|z_j|^2}{\eta^2}\Big)^\sigma\ge\eta^2\Big(1+\frac1{2R^2}\sum_jj\frac{|z_j|^2}{\eta^2}\Big)^\sigma\ge\eta^2\Big(1+\frac J{320R^2}\Big)^\sigma=(1+N)^\sigma\eta^2 . \tag{4.3}
\]

*The solution.* Let \(\varrho_0,C\) be as in Proposition 6. For \(k\ge1\) and \(0<\varrho\le\varrho_0\) let \(U\) be the solution in Proposition 6, \(u(t,x)=U(t,kx)\) and \(T=\varrho^{-2q}\tau_*\). \(u(0)\) is a trigonometric polynomial, and it is even (odd) if \(\nu=2\) and \(\epsilon=1\) (\(\epsilon=-1\)).

*The norm at the time 0.* The elements of \(\Lambda_*\) are non-zero integers (Lemma 3), so \(1+k^2m^2\le2k^2m^2\) for \(m\in\Lambda_*\). By (1.7) and (4.2)
\[
\|u(0)\|_{H^\sigma}^2=\varrho^2\sum_{m\in\Lambda_*}(1+k^2m^2)^\sigma|a_m(0)|^2\le\nu\,2^\sigma(kd)^{2\sigma}\varrho^2\Big(\sum_r\big(|\alpha_r|^{2\sigma}+|\beta_r|^{2\sigma}+|g_r|^{2\sigma}\big)+\eta^2\Big)\le\nu\,2^{\sigma+1}(kd)^{2\sigma}\varrho^2\eta^2 .
\]
So \(\|u(0)\|_{H^\sigma}\le\varepsilon\), where
\[
\varepsilon:=\big(\nu\,2^{\sigma+1}\big)^{1/2}(kd)^\sigma\varrho\,\eta . \tag{4.4}
\]

*The norm at the time \(T\).* By Proposition 6, Minkowski's inequality and (4.3)
\[
\Big(\sum_jM_j^{2\sigma}|U_{dM_j}(T)|^2\Big)^{1/2}\ge\varrho\Big(\sum_jM_j^{2\sigma}|z_j|^2\Big)^{1/2}-C'\varrho^3\ge\varrho(1+N)^{\sigma/2}\eta-C'\varrho^3\ge2^{-1/2}(1+N)^{\sigma/2}\varrho\,\eta
\]
for \(0<\varrho\le\varrho_1\), where \(C'\) and \(\varrho_1\in(0,\varrho_0]\) do not depend on \(k\) and \(\varrho\). In the case \(\nu=2\) the same holds for the modes \(-dM_j\). So by the choice of \(N\)
\[
\|u(T)\|_{H^\sigma}^2\ge\nu(kd)^{2\sigma}\,\tfrac12(1+N)^\sigma\varrho^2\eta^2=2^{-\sigma-2}(1+N)^\sigma\varepsilon^2\ge A^2\varepsilon^2 . \tag{4.5}
\]

*Proof of (ii).* Let \(k=1\). For given small \(\varepsilon\) define \(\varrho\) by (4.4). Then \(\varrho\le\varrho_1\), \(\|u(0)\|_{H^\sigma}\le\varepsilon\), \(\|u(T)\|_{H^\sigma}\ge A\varepsilon\) and \(T=\tau_*\varrho^{-2q}=C\varepsilon^{-2q}\).

*Proof of (i).* Let \(A=K/\delta\) and \(\varepsilon=\delta\). For \(k\ge1\) define \(\varrho\) by (4.4). Then \(\varrho\to0\) as \(k\to\infty\). We choose \(k\) with \(\varrho\le\varrho_1\). Then \(\|u(0)\|_{H^\sigma}\le\delta\) and \(\|u(T)\|_{H^\sigma}\ge A\delta=K\). \(\square\)

## 5. What is known, what is new, what stays open

For the literature see section 5 of `GROWTH.md`; the credits there apply here as well. For the general powers one has to add the following. Sources marked (L) were read by the literature check (`LIT-GROWTH.md`) or by the auditor, not by me; the others I read at the cited place.

- *Norms of low order, \(q\ge3\).* For \(q\ge3\) and \(0<s<\frac12-\frac1q\) growth from an arbitrarily small to an arbitrarily large \(H^s\) norm in an arbitrarily short time is known. On the circle and for the defocusing sign it is contained in R. Carles, L. Gassot (Ann. Inst. H. Poincaré C Anal. Non Linéaire 42 (2025), 715–753, arXiv:2304.10958, Theorem 1.2 for \(\mathbb R^d\), and Remark 1.3: "this result is also valid in \(\mathbb T^d\)"). On the line it holds for both signs: M. Christ, J. Colliander, T. Tao (preprint of 2003, arXiv:math/0311048, Theorem 2). This does not contain Theorem 1, and there is no conflict with the optimal time in (ii): the data there are small in \(H^s\) with \(s<\frac12\), but by the local theory their \(H^\sigma\) norms with \(\sigma>3\) must tend to infinity, because the time tends to 0. In Theorem 1 the data are small in the same norm that grows. For \(q=2\) this range of \(s\) is empty.
- *\(\mathbb T^2\).* M. Guardia, E. Haus, M. Procesi (Adv. Math. 301 (2016), 615–692, arXiv:1503.02468, Theorem 1.4): growth from any small to any large \(H^\sigma\) norm for every \(\sigma>1\) and for all defocusing equations with an analytic nonlinearity \(2d|u|^{2(d-1)}u+2G'(|u|^2)u\), \(d\ge2\), where \(G\) has a zero of order at least \(d+1\); Remark 1.5 there treats the other sign of the first term.
- *Negative evidence for the circle.* The same authors consider unions of many resonances of an order \(k>2\) (end of the introduction, before section 1.1) and find, after some reductions, "a small perturbation of an action preserving system, having again two periodic orbits but no heteroclinic connection between them. While clearly this does not in any way constitute a proof, it gives some interesting negative evidence about the possibility of extending these results to the NLS on the circle." This is a remark for every degree. It concerns orbits that carry the mass of one set of modes completely to the next one. Theorem 1 uses no such orbit: only a small amplitude moves on a fixed background of low modes (see section 5 of `GROWTH.md`).
- *Large data.* S. Kuksin (Geom. Funct. Anal. 7 (1997), 338–363) (L): growth by any factor for the nonlinearities \(|u|^{2p}u\) and large data, also on the circle.

**New, as far as I know:** for a fixed equation \(iu_t+u_{xx}=\varphi(|u|^2)u\) on the circle, with \(\varphi'(0)=0\) and \(\varphi\) not constant: growth of a Sobolev norm of order at least \(\frac12\) (here \(\sigma>3\)) by any given factor from data that are small in the same norm, and the time \(C\varepsilon^{-2q}\) in (ii). The case \(q=2\) is Theorem 1 of `GROWTH.md`. For \(q\ge3\) one must not write "growth of a norm of positive order is new", see the first point above. The searches of 22 December 2026 are listed in `LIT-GROWTH.md` (growth on the circle in general) and in section 6 of `AUDIT-GROWTH-3.md` (separate searches for \(q\ge3\)); they found nothing like Theorem 1. This is not a proof of novelty.

**Open.** \(1<\sigma\le3\). Unbounded orbits. The case \(\varphi'(0)\ne0\), \(\varphi\) not affine. For this case there is a heuristic reason why the method fails for small data: the cubic term gives every mode \(n\) a frequency shift \(-\varphi'(0)|u_n|^2\). So on every link the actions of the three low modes \(\alpha_r,\beta_r,g_r\) (the last one counted twice, with the opposite sign) must balance up to the size \(\kappa/|\varphi'(0)|\), where \(\kappa\) is the coupling, and the link can move at most a mass of this size before it is detuned. Because \(M_r^2-M_{r-1}^2\ge2M_{r-1}\) for integers, at least two of these three modes have frequencies \(\gtrsim M_{r-1}^{1/2}\), and one finds that the moved part contributes only \(O(\delta^4)\) to the square of the \(H^\sigma\) norm, if the data have size \(\delta\) in \(H^\sigma\). This is not a proof that there is no growth. A bound for the time in (i), as in `GROWTH-2.md` for \(q=2\), is not proved here for \(q\ge3\).

## 6. Sanity checks (not used in the proof)

`scripts/growth3_checks.py`, output `scripts/growth3_checks.out`. Part A uses exact integers, the other parts floating point numbers.

- *A.* (C1) and (C2) for \(q=2,3,4\), \(J=1,2\), at random integer points, \(\Lambda_*=\Lambda\), and also \(\Lambda_*=\Lambda\cup(-\Lambda)\) for \(q=2\), \(J=1,2\) and \(q=3\), \(J=1\). All relations with \(2q+1\) entries in \(\Lambda_*\) were listed; no exception. The missing case \(\Lambda\cup(-\Lambda)\), \(q=3\), \(J=2\), and more cases up to \(q=6\) were tested by the auditor with his own program, also without an exception (`AUDIT-GROWTH-3.md`, section 5.1).
- *B.* Formula (2.5), evaluated with generating functions, against the sum (2.1) over all relations, \(q=2,3,4\), \(J=1,2\): relative difference below \(10^{-15}\).
- *L.* The conservation laws (2.6), tested for the vector field at random amplitudes of size 1, so without a time step: for the sum over all relations (\(q=2,3,4\), \(J=1,2\)) and for the averages (\((q,J)=(2,40),(3,20),(4,20)\)). Relative defects below \(10^{-15}\).
- *C.* The resonant system in the situation of Proposition 5 with \(\eta=\frac1{10J}\), up to the time \(5t_*\). The sum \(\eta^{-2}\sum_jj|z_j|^2\) at the times \(t_*,\dots,5t_*\):

| \(q\) | \(J\) | \(\gamma\) | bound \(J/160\) at \(t_*\) | \(t_*\) | \(2t_*\) | \(3t_*\) | \(4t_*\) | \(5t_*\) |
|---|---|---|---|---|---|---|---|---|
| 2 | 40 | \(6\) | 0.25 | 0.858 | 2.477 | 4.146 | 5.830 | 7.520 |
| 3 | 20 | \(4200\) | 0.125 | 0.240 | 0.858 | 1.650 | 2.477 | 3.308 |
| 3 | 40 | \(8520\) | 0.25 | 0.858 | 2.477 | 4.146 | 5.830 | 7.520 |
| 4 | 20 | \(2.429\cdot10^6\) | 0.125 | 0.240 | 0.858 | 1.650 | 2.477 | 3.308 |
| 4 | 40 | \(1.004\cdot10^7\) | 0.25 | 0.858 | 2.477 | 4.146 | 5.830 | 7.520 |

The conserved quantities (2.6) changed by less than \(10^{-12}\) in all five runs. The program of the auditor (`audit-growth-3/b6_table_section6.out`) gives the same numbers in all five rows. The rows for different \(q\) agree because for small \(\eta J\) the high modes are close to the free chain \(i\dot z_j=\gamma(z_{j-1}+z_{j+1})\), for which the sum depends only on \(\gamma t\) (up to a tiny error, as long as the wave has not reached \(z_J\)). For the free chain one gets the same numbers, up to one unit in the third decimal. So part C tests the range of the time and the size of the bound, but hardly the terms with \(q\). With \(\eta=2/J\), which is outside the assumptions, the values differ: for \(J=20\) one gets 0.240, 0.836, 1.326, 1.480, 1.513 (\(q=2\)) and 0.240, 0.855, 1.555, 2.090, 2.413 (\(q=3\)); the program of the auditor gives the same up to one unit in the third decimal.

*Two earlier runs of part C were marked as failed by the script* (`scripts/growth3_C_first_run_coarse_step.out` and `scripts/growth3_C_second_run_unfinished.out`, which was stopped). The sum was above the bound in all of them, but the mass \(\sum_j|z_j|^2\) of the high modes, which has to be constant, changed by more than the tolerance \(10^{-6}\). (In the first run two cases, \(J=40\) with \(q=2\) and \(q=3\), also missed the tolerance \(10^{-7}\) for the low modes.) The reason is the time step and not the system. The Runge-Kutta method of order 4 damps a rotation \(e^{-i\omega t}\) by the factor \(1-(\omega h)^6/144\) in each step, and in these runs the high modes turned with a large constant frequency. Part *S* of the script tests this for \(q=3\), \(J=20\): when the step is halved, the loss of mass falls by the factors 31.7 and 31.9 (32 is expected), and it agrees with the predicted damping up to 2 %. In the final run the common frequency of the high modes was removed as well; this changes no \(|a_\ell|\). The tolerances were not changed.

## 7. Changes after the frozen version of 17:46 UTC (sha256 818d700c…)

The statement, the formulas and the proof (sections 1 to 4) are unchanged. The changes follow section 7 of `AUDIT-GROWTH-3.md`.

1. Section 5, novelty: restricted to norms of order at least \(\frac12\) (here \(\sigma>3\)). For \(q\ge3\) growth in norms of order \(0<s<\frac12-\frac1q\) is known; Carles–Gassot (2025) and Christ–Colliander–Tao (2003) are cited.
2. Section 5: the theorem of Guardia, Haus and Procesi is quoted with its full class of nonlinearities, and their remark on the circle, which concerns every degree, is quoted.
3. Section 0: "as far as I know" added to the sentence on the case \(\varphi'(0)\ne0\).
4. Section 5, heuristic paragraph: a link has three low modes, not four; \(g_r\) enters twice.
5. Section 6: the row \(q=4\), \(J=40\) added, and the cases of part A that only the auditor tested are named.
6. Section 5: the sentence "I made no separate search for \(q\ge3\)" replaced by a reference to the searches of the auditor.
7. Section 6, after the final report of the auditor: the version of 18:49 UTC said that the run for the row \(q=4\), \(J=40\) had been stopped and that its values were those of the auditor. This was wrong: `scripts/growth3_checks.out` contains the complete run, with the same values.

The status line at the top was changed as well, and once more at 18:50 UTC, when the independent proof was there.
