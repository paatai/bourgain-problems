# Growth of Sobolev norms for the quintic NLS on the circle: a polynomial bound for the time

Curated by Paata Ivanisvili

**Status: CLAIM. Audited by another AI agent (`AUDIT-GROWTH-2-TIME.md`: valid with minor fixes; no error in the mathematics; the fixes concern the remarks and the literature and are entered here, see section 8). A further AI agent, which saw only the statement, found its own proof (`BLIND-GROWTH-TIME.md`), with the smaller exponent \(\frac{280\sigma-6}{\sigma-3}\) in place of \(b\). Not refereed, not checked by a human.** Written by an AI worker (Grok Build), 22 December 2026. Supplement to `GROWTH.md`; the frozen text `frozen/GROWTH-frozen-1601.md` (sha256 36dbf29a…) is quoted as [G], with its sections, lemmas and formulas. Everything that is not in [G] is proved here. The computations in section 7 are sanity checks and are not used.

*This text replaces the draft of 16:41 UTC. There the polynomial bound was stated under an unproved hypothesis (H). That hypothesis is now Proposition 12.*

## 0. Results

\(\varphi\) is as in [G]: real-valued and real analytic near 0, \(\varphi'(0)=0\ne\varphi''(0)\), \(\mu=\frac12\varphi''(0)\); (NLS) is \(iu_t+u_{xx}=\varphi(|u|^2)u\) on \(\mathbb T=\mathbb R/2\pi\mathbb Z\).

**Theorem 2.** *Let \(\sigma>3\) and \(b=\dfrac{648\,\sigma}{\sigma-3}\). There is a constant \(C\ge1\), depending only on \(\varphi\) and \(\sigma\), such that for all \(0<\delta\le1\) and all \(A\ge1\) there are a trigonometric polynomial \(u_0\) and a time*
\[
0<T\le C\,A^{b}\,\delta^{-4} \tag{0.1}
\]
*such that the solution \(u\) of (NLS) with \(u(0)=u_0\) exists for all times, \(\|u_0\|_{H^\sigma}\le\delta\) and \(\|u(T)\|_{H^\sigma}\ge A\,\delta\). One can choose \(u_0\) odd, and one can also choose \(u_0\) even.*

With \(A=K/\delta\), \(K\ge1\), we have \(\delta^{-1}\le A\), so the norm \(K\) is reached at a time \(T\le C(K/\delta)^{b+4}\). For fixed \(A>1\) and \(\delta\to0\) the power \(\delta^{-4}\) is optimal ([G], remark after Theorem 1). The bound is polynomial only in form: the constant \(C\) that the proof gives is astronomically large. For \(|\mu|=\delta=A=1\) the time \(T\) in section 3 is larger than \(10^{31000}\) in each of the four cases \(\sigma=3.5,4,6,20\) (computed by the auditor; `scripts/growth2_size.py` gives the same numbers).

**Corollary.** *Let \(\sigma>3\), and let \(b,C\) be as in Theorem 2. For \(0<\delta\le1\) and \(T\ge C\delta^{-4}\)*
\[
\sup\big\{\|u(t)\|_{H^\sigma}:\ 0\le t\le T,\ \|u(0)\|_{H^\sigma}\le\delta\big\}\ \ge\ \delta\,\Big(\frac{\delta^4T}{C}\Big)^{1/b},\qquad\frac1b=\frac{\sigma-3}{648\,\sigma},
\]
*where the supremum is taken over the global smooth solutions of (NLS). So, if for one \(\delta\in(0,1]\) there are \(\theta\) and \(C_\delta\) with \(\|u(t)\|_{H^\sigma}\le C_\delta(1+|t|)^\theta\) for all these solutions and all \(t\), then \(\theta\ge1/b\).*

*Proof.* Put \(A=(\delta^4T/C)^{1/b}\ge1\) in Theorem 2. \(\square\)

**Comparison with the upper bounds.** Let \(\varphi(y)=y^2\) (defocusing quintic equation). For integers \(\sigma\ge4\) the supremum in the Corollary is at most \(C_{\sigma,\varepsilon}(1+T)^{\frac{\sigma-1}2+\varepsilon}\) for every \(\varepsilon>0\), and for \(\varepsilon=0\) if 3 does not divide \(\sigma\) (Berti, Planchon, Tzvetkov, Visciglia; for this equation they recover a result of Bourgain). For all real \(\sigma>3\) it is at most \(C_{\sigma,\varepsilon}(1+T)^{2\sigma+\varepsilon}\) for every \(\varepsilon>0\) (Sohinger). The references are in section 5. So for fixed \(\delta\) and \(T\to\infty\) the supremum lies between two positive powers of \(T\).

**What the Corollary does not say.** The solution depends on \(T\). For one fixed solution nothing is said about \(t\to\infty\), and in particular the Corollary does not contradict the conjecture that every single solution grows more slowly than every power of \(t\), with a constant that depends on the solution. (With a constant that is the same for all data in a ball of \(H^\sigma\), such a bound is false for (NLS) by the Corollary.) The two things are really different: for the cubic Szegő equation on the circle there is a family of data, which can be taken arbitrarily small, for which such a supremum grows like a power of \(T\), although every solution of the family is bounded in \(H^\sigma\) for all times (Gérard, Grellier 2010, see section 5). The number \(1/b<1/648\) is very small, and no attempt was made to improve it.

**Idea.** In [G] the time is not controlled for two reasons: the denominator \(d\) of the chain is not bounded, and Gronwall's inequality gives a factor \(\exp(CJ^5)\). (1) We parametrize the chains by polynomials with integer coefficients, so that no denominators occur, and count bad points in a box. (2) We choose the chain such that, in addition to (C1) and (C2), no resonance creates a pair of modes outside the chain (condition (C3)). The main point here is that a polynomial of degree at most four in one variable, which is not a square, is rarely the square of an integer; this has an elementary proof (Lemma 10). (3) Then the part of the solution outside the chain grows only through terms which are cubic in this part, or non-resonant, or of higher order. So the solution stays near the chain for the whole time without a Gronwall factor, and the virial argument of [G, Proposition 6] is applied to the solution itself.

## 1. Integer chains

**1.1 Definitions.** Let \(J\ge1\). Let \(\mathcal P\) be the ring of the real polynomials in the \(2J+1\) variables \(M_0,u_1,t_1,\dots,u_J,t_J\). For \(1\le r\le J\) put
\[
M_r=M_{r-1}+u_r^2,\quad\alpha_r=M_{r-1}+u_r^2-t_r^2,\quad\beta_r=M_{r-1}-t_r^2-2u_rt_r,\quad g_r=M_{r-1}-t_r^2-u_rt_r . \tag{1.1}
\]
With the set \(\mathcal L\) of labels in [G, 1.1], these are \(4J+1\) polynomials \(f_\ell\in\mathcal P\), \(\ell\in\mathcal L\), of degree at most 2. \(f_\ell-M_0\) does not depend on \(M_0\). A direct computation gives
\[
M_r+2g_r=M_{r-1}+\alpha_r+\beta_r,\qquad M_r^2+2g_r^2=M_{r-1}^2+\alpha_r^2+\beta_r^2 . \tag{1.2}
\]
For \(c\in\mathbb R^{\mathcal L}\) let \(s_r,p_r,p_r',p_r''\) be as in [G, 1.1]. As there, (1.2) implies
\[
\sum_\ell c_\ell f_\ell^{\,\kappa}=s_0M_0^\kappa+\sum_r\big(p_r\alpha_r^\kappa+p_r'\beta_r^\kappa+p_r''g_r^\kappa\big)\qquad(\kappa=0,1,2). \tag{1.3}
\]

*Connection with [G].* For real numbers \(M_0,u_r,t_r>0\) let \(\Psi(M_0,u,t)\) be the point with the coordinates \(\xi_r=1+t_r/u_r\) and \(g_r/M_0\) (\(1\le r\le J\)). Let \(f_\ell^{[G]}\) be the functions of [G, (1.1)]. Then
\[
f_\ell=M_0\cdot f_\ell^{[G]}\circ\Psi\qquad(\ell\in\mathcal L). \tag{1.4}
\]
Indeed, if this holds for \(M_{r-1}\), then [G, (1.1)] gives at the point \(\Psi\), multiplied by \(M_0\): \(P_r=M_{r-1}-g_r=t_r(t_r+u_r)\), \(a_r=P_ru_r/t_r=u_r(t_r+u_r)\), \(b_r=-P_ru_r/(u_r+t_r)=-u_rt_r\), and so \(M_{r-1}+a_r+b_r=M_{r-1}+u_r^2\), \(g_r+a_r=\alpha_r\), \(g_r+b_r=\beta_r\). For fixed \(M_0>0\) the map \((u,t)\mapsto\Psi(M_0,u,t)\) is open on \((0,\infty)^{2J}\): its Jacobian matrix is block triangular, and the diagonal blocks have the determinants
\[
\frac{\partial(\xi_r,g_r/M_0)}{\partial(u_r,t_r)}=\Big(-\frac{t_r}{u_r^2}\Big)\Big(-\frac{2t_r+u_r}{M_0}\Big)-\frac1{u_r}\Big(-\frac{t_r}{M_0}\Big)=\frac{2t_r(t_r+u_r)}{M_0u_r^2}>0 .
\]
A rational function that vanishes on a non-empty open set is zero. So a homogeneous polynomial expression in the \(f_\ell\) with real coefficients is zero in \(\mathcal P\) if and only if the same expression in the \(f_\ell^{[G]}\) is identically zero. In particular **[G, Lemmas 1, 2 and 3] hold for the polynomials \(f_\ell\in\mathcal P\).** We also need:

(1.5) *A vector \(c\ne0\) which satisfies [G, (1.6)] has at least five non-zero components.* By [G, proof of Lemma 2] \(c_{\alpha_r}=c_{\beta_r}=-s_r\), \(c_{g_r}=2s_r\), \(c_{M_j}=s_j-s_{j+1}\), \(s_0=s_{J+1}=0\), and not all \(s_r\) vanish. An index with \(s_r\ne0\) gives three components. The sequence \(s_0,\dots,s_{J+1}\) begins and ends with 0 and is not constant, so at least two of its differences are not zero.

So the \(8J+2\) polynomials \(\pm f_\ell\) are pairwise different: \(f_\ell-f_{\ell'}\ne0\) for \(\ell\ne\ell'\) by [G, Lemma 1] and (1.5), and \(f_\ell+f_{\ell'}\ne0\) by [G, Lemma 1], because the sum of its coefficients is 2.

**1.2 The conditions (C1) and (C2).** In the proof of [G, Lemma 4] only the following functions are used, always those which are not identically zero: \(f_\ell-f_{\ell'}\) (\(\ell\ne\ell'\)) and \(f_\ell+f_{\ell'}\); for (C1), \((\sum e_\ell f_\ell)^2-\sum c_\ell f_\ell^2\), where \(c\) and \(e\) are determined by five entries, each with a label and a sign, three on the left and two on the right; for (C2), \(\sum e_\ell f_\ell\) and \(\sum c_\ell f_\ell^2\), where \(c\) and \(e\) are determined by six such entries. Let \(\mathcal F\subset\mathcal P\) be the set of the corresponding polynomials that are not zero. A label with a sign can be chosen in \(8J+2\le10J\) ways. So the elements of \(\mathcal F\) have degree at most 4, and
\[
|\mathcal F|\le(8J+2)^2+(8J+2)^5+2(8J+2)^6\le3\,(10J)^6 . \tag{1.6}
\]

**Lemma 8.** *Consider a point with positive integer coordinates \(M_0,u_r,t_r\) at which no element of \(\mathcal F\) vanishes. Then the \(8J+2\) integers \(\pm f_\ell\) are pairwise different and not zero. Let \(\Lambda=\{f_\ell\}\) (the values at this point) and \(\Lambda_*=\Lambda\) or \(\Lambda_*=\Lambda\cup(-\Lambda)\). Then (C1) and (C2) of [G, Lemma 4] hold, where \(\theta df_\ell\) has to be replaced by \(\theta f_\ell\).*

*Proof.* We apply the proof of [G, Lemma 4] to the rational point \(\Psi(M_0,u,t)\), which has \(\xi_r>1\), with \(d=M_0\). By (1.4) the integers \(df_\ell^{[G]}\) are our \(f_\ell\). A function used in that proof which is not identically zero corresponds to an element of \(\mathcal F\), so it does not vanish at our point. (\(f_\ell\ne0\), because \(f_\ell+f_\ell\in\mathcal F\).) \(\square\)

**1.3 Pair creation.** The third condition on \(\Lambda_*\) is:

(C3) *If exactly two entries of a relation are not in \(\Lambda_*\), then one of them is a left entry and the other one is a right entry.*

We call \((x;y_1,y_2,y_3)\) a *configuration* if \(x,y_1,y_2,y_3\in\{\pm f_\ell\}\subset\mathcal P\) and \(x\notin\{y_1,y_2,y_3\}\). There are at most \((10J)^4\) configurations. For a configuration we put
\[
S=y_1+y_2+y_3-x,\qquad Q=y_1^2+y_2^2+y_3^2-x^2,\qquad F=2Q-S^2 .
\]
\(S,Q,F\in\mathcal P\), and \(F\) has degree at most 4. If \(n+n'=S\) and \(n^2+n'^2=Q\), then \(F=(n-n')^2\).

**Lemma 9.** *(a) Suppose that all four elements of the configuration have the same sign \(\theta\) and that \(F=h^2\) with \(h\in\mathcal P\). Then \(\frac12(S+h)\) and \(\frac12(S-h)\) are elements of \(\{\theta f_\ell:\ell\in\mathcal L\}\).*

*(b) If the four signs are not all equal, then \(F\) is not of the form \(\gamma P^2\) with \(\gamma\ge0\) and \(P\in\mathcal P\).*

*Proof of (a).* We may assume \(\theta=1\). Let \(c\in\mathbb Z^{\mathcal L}\) be the vector with \(S=\sum c_\ell f_\ell\): \(c_\ell\) is the number of the \(y_i\) with label \(\ell\), minus 1 if \(\ell\) is the label of \(x\). Then \(Q=\sum c_\ell f_\ell^2\) and \(\sum c_\ell=2\). Since \(x\notin\{y_i\}\), the sum of the negative components of \(c\) is \(-1\). Let \(n=\frac12(S+h)\), \(n'=\frac12(S-h)\). Then
\[
n+n'=S,\qquad n^2+n'^2=\tfrac12(S^2+h^2)=Q . \tag{1.7}
\]

*(i) It is enough to show that one of \(n,n'\) is some \(f_\ell\).* If \(n=f_\ell\), then \(n'=\sum(c-\delta_\ell)_{\ell'}f_{\ell'}\), \(n'^2=\sum(c-\delta_\ell)_{\ell'}f_{\ell'}^2\), and the sum of the components of \(c-\delta_\ell\) is 1. By [G, Lemma 3] (with \(e=c\)) \(n'\) is one of the \(f_{\ell'}\).

*(ii) Degrees.* For real polynomials the parts of highest degree of \(n^2\) and \(n'^2\) cannot cancel. So by (1.7) \(n\) and \(n'\) have degree at most 2, and they do not depend on a variable on which \(Q\) does not depend.

*(iii) Reduction to the last index.* If \(p_r=p_r'=p_r''=0\) for all \(r\), then by (1.3) \(s_0=2\), \(S=2M_0\), \(Q=2M_0^2\), so \(h^2=F=0\) and \(n=n'=M_0\). Otherwise let \(i\) be the largest index with \((p_i,p_i',p_i'')\ne0\). We write \(p,p',p''\) for these three integers, \(u=u_i\), \(t=t_i\), \(m=M_{i-1}\), and
\[
E_0=u^2,\quad E_1=u^2-t^2,\quad E_2=-t^2-2ut,\quad E_3=-t^2-ut .
\]
So \(M_i=m+E_0\), \(\alpha_i=m+E_1\), \(\beta_i=m+E_2\), \(g_i=m+E_3\). Let \(\mathcal P'\) be the ring of the polynomials in \(M_0\) and the variables with index less than \(i\); so \(m\in\mathcal P'\). By (1.3)
\[
S=S_0+pE_1+p'E_2+p''E_3,\qquad Q=Q_0+2m(pE_1+p'E_2+p''E_3)+pE_1^2+p'E_2^2+p''E_3^2
\]
with \(S_0,Q_0\in\mathcal P'\). By (ii) \(n=n_2+n_1+n_0\) and \(n'=n_2'+n_1'+n_0'\), where \(n_2,n_2'\) are quadratic forms in \((u,t)\) with constant coefficients (because \(n,n'\) have degree at most 2), \(n_1,n_1'\) are linear forms in \((u,t)\) with coefficients in \(\mathcal P'\), and \(n_0,n_0'\in\mathcal P'\). We compare the parts of degree \(4,3,2\) in \((u,t)\) in (1.7). Using \(n_2+n_2'=pE_1+p'E_2+p''E_3\) and \(n_1'=-n_1\), we get
\[
n_2^2+n_2'^2=pE_1^2+p'E_2^2+p''E_3^2, \tag{1.8}
\]
\[
n_1(n_2-n_2')=0,\qquad n_2(n_0-m)+n_2'(n_0'-m)+n_1^2=0 . \tag{1.9}
\]

*(iv) The quadratic parts: \(n_2,n_2'\in\{0,E_0,E_1,E_2,E_3\}\), and they are not both zero.* \(E_1,E_2,E_3\) are a basis of the space of the quadratic forms in \((u,t)\), and
\[
E_0=E_1+E_2-2E_3,\qquad E_1E_2=2E_1E_3+2E_2E_3-3E_3^2 .
\]
The six products \(E_iE_j\) (\(1\le i\le j\le3\)) span the five-dimensional space of the forms of degree 4 in \((u,t)\). So \(E_1^2,E_2^2,E_3^2,E_1E_3,E_2E_3\) are linearly independent. Let \(n_2=\pi E_1+\pi'E_2+\pi''E_3\) and \(n_2'=\pi_1E_1+\pi_1'E_2+\pi_1''E_3\) with real coefficients. Then
\[
\begin{aligned}
&\pi+\pi_1=p=\pi^2+\pi_1^2,\qquad\pi'+\pi_1'=p'=\pi'^2+\pi_1'^2,\\
&\pi''+\pi_1''=p''=\pi''^2-6\pi\pi'+\pi_1''^2-6\pi_1\pi_1',\\
&\pi(\pi''+2\pi')+\pi_1(\pi_1''+2\pi_1')=0,\qquad\pi'(\pi''+2\pi)+\pi_1'(\pi_1''+2\pi_1)=0 .
\end{aligned}
\]
From the first line \(0\le(\pi-\pi_1)^2=2p-p^2\), and \(p\) is an integer; so \(p\in\{0,1,2\}\) and \(\pi,\pi_1\in\{0,1\}\). In the same way \(\pi',\pi_1'\in\{0,1\}\). We go through the cases for \((\pi,\pi')\) and \((\pi_1,\pi_1')\), up to an exchange of \(n\) and \(n'\).

| \((\pi,\pi')\) | \((\pi_1,\pi_1')\) | last two equations | equation for \(p''\) | \(n_2\) | \(n_2'\) |
|---|---|---|---|---|---|
| (0,0) | (0,0) | – | \(\pi''+\pi_1''=\pi''^2+\pi_1''^2\in\mathbb Z\), so \(\pi'',\pi_1''\in\{0,1\}\) | 0 or \(E_3\) | 0 or \(E_3\) |
| (1,0) | (0,0) | \(\pi''=0\) | \(\pi_1''=\pi_1''^2\) | \(E_1\) | 0 or \(E_3\) |
| (0,1) | (0,0) | \(\pi''=0\) | \(\pi_1''=\pi_1''^2\) | \(E_2\) | 0 or \(E_3\) |
| (1,1) | (0,0) | \(\pi''=-2\) | \(\pi_1''=\pi_1''^2\) | \(E_0\) | 0 or \(E_3\) |
| (1,0) | (0,1) | \(\pi''=0,\ \pi_1''=0\) | satisfied | \(E_1\) | \(E_2\) |
| (1,0) | (1,0) | \(\pi''+\pi_1''=0\) | \(\pi''^2+\pi_1''^2=0\) | \(E_1\) | \(E_1\) |
| (0,1) | (0,1) | \(\pi''+\pi_1''=0\) | \(\pi''^2+\pi_1''^2=0\) | \(E_2\) | \(E_2\) |
| (1,1) | (1,0) | \(\pi''=-2,\ \pi_1''=0\) | satisfied | \(E_0\) | \(E_1\) |
| (1,1) | (0,1) | \(\pi''=-2,\ \pi_1''=0\) | satisfied | \(E_0\) | \(E_2\) |
| (1,1) | (1,1) | \(\pi''+\pi_1''=-4\) | \(\pi''^2+\pi_1''^2=8\), so \(\pi''=\pi_1''=-2\) | \(E_0\) | \(E_0\) |

They are not both zero, because \((p,p',p'')\ne0\).

*(v) \(n_2\ne n_2'\).* By (1.9) \(n_1=0\) and \(n_2(n_0-m)+n_2'(n_0'-m)=0\). Two different elements of \(\{E_0,E_1,E_2,E_3\}\) are linearly independent over \(\mathbb R\), and so also over \(\mathcal P'\). So \(n_0=m\) if \(n_2\ne0\), and \(n_0'=m\) if \(n_2'\ne0\). Hence one of \(n,n'\) is \(m+E_j\) for some \(j\), that is, \(M_i,\alpha_i,\beta_i\) or \(g_i\), and we are done by (i).

*(vi) \(n_2=n_2'=E_j\) with \(j\in\{1,2,3\}\).* By (1.9) \(n_1^2=E_jw\) with \(w=2m-n_0-n_0'\in\mathcal P'\). \(E_1=(u-t)(u+t)\), \(E_2=-t(t+2u)\) and \(E_3=-t(t+u)\) are products of two linear forms that are not proportional. If \(w\ne0\), such a linear form divides \(E_jw\) exactly once, and \(E_jw\) is not a square. So \(w=0\), \(n_1=0\), \(n_0+n_0'=2m\), and \(S=n+n'=2(m+E_j)=2f_\ell\) for one of the labels \(\ell=\alpha_i,\beta_i,g_i\). By [G, Lemma 1] \(c-2\delta_\ell\) satisfies [G, (1.6)], so by (1.3) also \(Q=2f_\ell^2\). Hence \(h^2=2Q-S^2=0\) and \(n=n'=f_\ell\).

*(vii) \(n_2=n_2'=E_0\) is impossible.* Here \(p=p'=2\), \(p''=-4\), and \(p_r=p_r'=p_r''=0\) for \(r>i\). So \(c_{\alpha_r}=c_{\beta_r}=-s_r\) and \(c_{g_r}=2s_r\) for \(r>i\), and \(c_{\alpha_i}=c_{\beta_i}=2-s_i\), \(c_{g_i}=2(s_i-2)\). The sum of the negative components of \(c\) is \(-1\). If \(s_r\ne0\) for some \(r>i\), or if \(s_i\ne2\), then the negative ones among these three components have a sum \(\le-2\). So \(s_r=0\) for \(r>i\) and \(s_i=2\). Then \(c_{M_i}=s_i-s_{i+1}=2\), and all other components of \(c\) with labels \(\alpha_r,\beta_r,g_r,M_r\), \(r\ge i\), are zero. So two of the \(y_i\) are \(M_i\), and the third one, \(y\), and \(x\) have smaller indices; \(x,y\in\mathcal P'\) and \(x\ne y\). Therefore
\[
F=2(2M_i^2+y^2-x^2)-(2M_i+y-x)^2=(y-x)(y+3x-4M_i)=-4(y-x)\,u^2+(y-x)(y+3x-4m) .
\]
If \(F=h^2\), then \(h=h_1u+h_0\) with \(h_0,h_1\in\mathcal P'\), \(h_1^2=-4(y-x)\ne0\), \(h_1h_0=0\) and \(h_0^2=(y-x)(y+3x-4m)\). So \(y+3x-4M_{i-1}=0\). By [G, Lemma 1] the coefficient vector of this combination satisfies [G, (1.6)]. It has at most three non-zero components, so by (1.5) it is zero. But then \(x=y=M_{i-1}\), a contradiction. This proves (a).

*Proof of (b).* We write \(f_\ell=M_0+\phi_\ell\), where \(\phi_\ell\) does not depend on \(M_0\). Let \(y_i=\theta_if_i\), \(x=\theta_0f_0\) with signs \(\theta_i\) and certain \(f_i=M_0+\phi_i\in\{f_\ell\}\), and \(\kappa=\theta_1+\theta_2+\theta_3-\theta_0\). The coefficient of \(M_0^2\) in \(F\) is \(4-\kappa^2\). \(F\) does not change if all signs are changed. So there are three cases.

- *\(\kappa=4\).* The coefficient of \(M_0^2\) is \(-12\). If \(F=\gamma P^2\), then \(\gamma<0\).
- *\(\kappa=2\).* Since the signs are not all equal, we may assume \(\theta_1=\theta_2=1\), \(\theta_3=\theta_0=-1\). The coefficient of \(M_0^2\) is 0, and that of \(M_0\) is \(4(\phi_1+\phi_2+\phi_3-\phi_0)-4(\phi_1+\phi_2-\phi_3+\phi_0)=8(\phi_3-\phi_0)=8(f_3-f_0)\). It is not zero because \(y_3\ne x\). So \(F\) has degree 1 in \(M_0\) and is not of the form \(\gamma P^2\).
- *\(\kappa=0\).* We may assume \(\theta_1=\theta_2=\theta_0=1\), \(\theta_3=-1\). Put \(n=f_1+f_2-f_0\) and \(n'=-f_3\). Then \(S=n+n'\) and
\[
F-(n-n')^2=2(Q-n^2-n'^2)=2\big(f_1^2+f_2^2-f_0^2-(f_1+f_2-f_0)^2\big)=-4(f_0-f_1)(f_0-f_2)=:-w .
\]
Here \(w=4(\phi_0-\phi_1)(\phi_0-\phi_2)\) does not depend on \(M_0\), and \(w\ne0\) because \(x\ne y_1,y_2\). Moreover \(n-n'=2M_0+\phi_1+\phi_2+\phi_3-\phi_0\). So \(F=(2M_0+q)^2-w\) with \(q\) and \(w\ne0\) independent of \(M_0\). If \(F=\gamma P^2\), then \(P=\gamma_1M_0+\gamma_0\) with \(\gamma\gamma_1^2=4\), \(2\gamma\gamma_1\gamma_0=4q\), and \(\gamma\gamma_0^2=(2\gamma\gamma_1\gamma_0)^2/(4\gamma\gamma_1^2)=q^2\), so \(w=0\), a contradiction. \(\square\)

**1.4 Square values of polynomials.**

**Lemma 10.** *Let \(F\in\mathbb R[y]\) have degree at most 4, and suppose that \(F\) is not the square of a real polynomial. Let \(I\) be an interval of length at most \(L\), and \(H>0\), \(0<\lambda\le1\) with \(F\le H^2\) on \(I\). Then \(I\) contains at most*
\[
170\,\big((H/\lambda)^{1/3}+L\lambda^{1/6}+1\big)
\]
*integers \(y\) for which \(F(y)\) is the square of an integer. If \(L\ge1\) and \(1\le H\le L^3\), then there are at most \(510\,H^{1/9}L^{2/3}\) such integers.*

*Proof.* Where \(F>0\) let \(h=\sqrt F\). From \(F'=2hh'\), \(F''=2h'^2+2hh''\), \(F'''=6h'h''+2hh'''\)
\[
h'''=\frac{N}{8F^{5/2}},\qquad N=4F^2F'''-6FF'F''+3F'^3 .
\]
\(N\) is a polynomial of degree at most 9. If \(N=0\) identically and \(F>0\) on some interval, then \(h\) is there a polynomial of degree at most 2 and \(F=h^2\), which is excluded. If \(F\le0\) everywhere, then \(F(y)\) can be a square only at the at most 4 zeros of \(F\) (\(F\ne0\), because \(0=0^2\)). So let \(N\ne0\). The polynomial \(N^2-64\lambda^2F^5\) is not zero: if \(F\) has degree \(l\ge1\), then \(F^5\) has degree \(5l\) and \(N^2\) has degree at most \(6l-6<5l\); if \(F\) is constant, then \(N=0\). Its degree is at most 20. So the zeros of \(F\), of \(N\) and of \(N^2-64\lambda^2F^5\) are at most \(4+9+20=33\) points. They divide \(I\) into at most 34 open intervals, and on each of these either \(F<0\), or \(F>0\), \(h'''\ne0\) and \(|h'''|-\lambda\) has a constant sign. Let \(I'\) be one of the intervals with \(F>0\).

- *\(|h'''|>\lambda\) on \(I'\).* For \(y,y+3s\in I'\), \(s>0\), the third difference \(h(y+3s)-3h(y+2s)+3h(y+s)-h(y)\) is \(s^3h'''(\zeta)\) with \(\zeta\in I'\), and its modulus is at most \(4H\) because \(0<h\le H\). So \(s\le(4H/\lambda)^{1/3}\). Hence \(I'\) has length at most \(5(H/\lambda)^{1/3}\) and contains at most \(5(H/\lambda)^{1/3}+1\) integers.
- *\(|h'''|<\lambda\) on \(I'\).* Let \(y_0<y_1<y_2<y_3\) be integers in \(I'\) for which \(h(y_i)\) is an integer. The divided difference
\[
\sum_{i=0}^3h(y_i)\prod_{j\ne i}(y_i-y_j)^{-1}=\tfrac16h'''(\zeta),\qquad\zeta\in I',
\]
is not zero, and its product with \(\prod_{i<j}(y_j-y_i)\) is an integer. So \(1\le\frac\lambda6(y_3-y_0)^6\), that is, \(y_3-y_0\ge\lambda^{-1/6}\). If the integers in \(I'\) with \(h(y)\in\mathbb Z\) are ordered, then the first, the fourth, the seventh, … have distances at least \(\lambda^{-1/6}\). So there are at most \(3(|I'|\lambda^{1/6}+1)\) of them.

Together there are at most \(33+34\big(5(H/\lambda)^{1/3}+1\big)+3L\lambda^{1/6}+3\cdot34\) integers \(y\in I\) for which \(F(y)\) is the square of an integer. This is the first statement. For the second one choose \(\lambda=H^{2/3}L^{-2}\le1\): then \((H/\lambda)^{1/3}=L\lambda^{1/6}=H^{1/9}L^{2/3}\ge1\). \(\square\)

**Lemma 11.** *Let \(F\in\mathcal P\) have degree at most 4, and suppose that \(F\) is not of the form \(\gamma P^2\) with \(\gamma\in\mathbb R\) and \(P\in\mathcal P\). Then there are one of the variables, \(v\), and a polynomial \(\Delta\ne0\) of degree at most 8 in the other variables, such that for all real values of the other variables with \(\Delta\ne0\) the polynomial \(F\) in the variable \(v\) is not the square of a real polynomial.*

*Proof.* \(\mathcal P\) is a unique factorization domain. We write \(F=\gamma\prod_jF_j^{e_j}\) with \(\gamma\in\mathbb R\setminus\{0\}\) and irreducible \(F_j\), no two of them proportional. Since \(F\) is not \(\gamma P^2\), some \(e_j\) is odd. Let \(v\) be a variable on which this \(F_j\) depends, and let \(\mathbb K\) be the field of the rational functions in the other variables. By Gauss's lemma \(F_j\) is irreducible in \(\mathbb K[v]\), and it occurs in \(F\) with the odd multiplicity \(e_j\) also in \(\mathbb K[v]\). So \(F\) is not of the form \(\gamma P^2\) with \(\gamma\in\mathbb K\), \(P\in\mathbb K[v]\). Let \(F=\sum_{j=0}^lc_jv^j\) with \(c_l\ne0\), \(1\le l\le4\); \(c_j\) has degree at most \(4-j\).

- *\(l\in\{1,3\}\).* Put \(\Delta=c_l\). If \(\Delta\ne0\) at a point, then \(F\) has odd degree in \(v\) there.
- *\(l=2\).* \(F=c_2\big(v+\frac{c_1}{2c_2}\big)^2-\frac{c_1^2-4c_0c_2}{4c_2}\), so \(c_1^2-4c_0c_2\ne0\) in \(\mathcal P\). Put \(\Delta=c_2(c_1^2-4c_0c_2)\), of degree at most 8. If \(\Delta\ne0\) at a point, then \(F\) is there a quadratic polynomial in \(v\) with two different roots.
- *\(l=4\).* Here \(c_4\) is a constant. With \(W=8c_4^2v^2+4c_3c_4v+4c_2c_4-c_3^2\)
\[
64c_4^3F=W^2+8c_4N_1v+N_0,\quad N_1=8c_1c_4^2-4c_2c_3c_4+c_3^3,\quad N_0=64c_0c_4^3-(4c_2c_4-c_3^2)^2 .
\]
\(N_1\) and \(N_0\) are not both zero. Let \(\Delta\) be \(N_1\) if \(N_1\ne0\), and \(N_0\) otherwise; the degree is at most 4. Suppose that at a point with \(\Delta\ne0\) \(F\) is the square of a real polynomial in \(v\). Then \(c_4>0\), and \(64c_4^3F=W_1^2\) with a polynomial \(W_1\) of degree 2, whose leading coefficient we may take to be \(8c_4^2\). So \((W_1-W)(W_1+W)=8c_4N_1v+N_0\) has degree at most 1, and therefore \(W_1=W\) and \(N_1=N_0=0\) at this point, a contradiction. \(\square\)

**1.5 Good chains of polynomial size.**

**Proposition 12.** *There is an absolute constant \(C_0\) such that for all integers \(J\ge1\) and \(R\ge3\) there are a number \(M_*\le C_0J^{78}R^2(R^2+J)^2\) and positive integers \(M_0,u_r,t_r\) (\(1\le r\le J\)) with the following properties. The \(8J+2\) integers \(\pm f_\ell\) are pairwise different and not zero. (C1), (C2) and (C3) hold for \(\Lambda_*=\Lambda\) and for \(\Lambda_*=\Lambda\cup(-\Lambda)\). With \(\Theta=1+J/R^2\)*
\[
M_*\le M_0\le1.01M_*,\quad M_j\ge M_*\Big(1+\frac j{R^2}\Big),\quad|\alpha_r|,|\beta_r|,|g_r|\le\frac{3\sqrt\Theta}RM_*,\quad|f_\ell|\le1.2\,\Theta M_* . \tag{1.10}
\]

*Proof.* *The box.* Put
\[
L=10^{66}J^{38}(R^2+J),\qquad u_*=10JL,\qquad M_*=(Ru_*)^2=100J^2R^2L^2,\qquad m_r=M_*+(r-1)u_*^2 .
\]
Let \(\mathfrak B\) be the set of all integer points with
\[
M_*\le M_0<M_*+L,\qquad u_*\le u_r<u_*+L,\qquad\lceil\sqrt{m_r}\,\rceil\le t_r<\lceil\sqrt{m_r}\,\rceil+L\qquad(1\le r\le J).
\]
It is a product of \(2J+1\) sets of \(L\) consecutive integers, so \(|\mathfrak B|=L^{2J+1}\).

*Step 1: (1.10) holds at all points of \(\mathfrak B\), and \(|f_\ell|\le1.2\Theta M_*\) holds for all real points of the product of the intervals \([M_*,M_*+L-1]\), \([u_*,u_*+L-1]\), \([\lceil\sqrt{m_r}\rceil,\lceil\sqrt{m_r}\rceil+L-1]\).* Note \(L=\frac{u_*}{10J}\le\frac{u_*}{10}\) and \(L\le\frac{u_*^2}{10}\). So \(u_*^2\le u_r^2\le u_*^2(1+\frac1{10J})^2\le u_*^2(1+\frac{0.21}J)\), and
\[
M_*+ju_*^2\le M_j\le M_*+L+ju_*^2+0.21u_*^2\le M_*+ju_*^2+0.31u_*^2 .
\]
Since \(u_*^2=M_*/R^2\), this gives the bounds for \(M_0\) (\(L\le M_*/100\)) and \(M_j\), and \(M_j\le M_*(\Theta+\frac{0.31}9)\le1.04\,\Theta M_*\). For \(j=r-1\) it says \(m_r\le M_{r-1}\le m_r+0.31u_*^2\). Moreover \(\sqrt{m_r}\le t_r\le\sqrt{m_r}+L\), and \(u_*\le Ru_*\le\sqrt{m_r}\le\sqrt\Theta Ru_*=:\Gamma_*\). Therefore
\[
-(2L\sqrt{m_r}+L^2)\le M_{r-1}-t_r^2\le0.31u_*^2,\qquad2L\sqrt{m_r}+L^2\le0.21\,u_*\Gamma_*,\qquad u_rt_r\le1.1u_*\cdot1.1\,\Gamma_*=1.21\,u_*\Gamma_*,
\]
and \(u_r^2\le1.21u_*^2\le1.21u_*\Gamma_*\). By (1.1) \(|\alpha_r|\le1.52u_*\Gamma_*\), \(|\beta_r|\le2.63u_*\Gamma_*\), \(|g_r|\le1.42u_*\Gamma_*\), and \(u_*\Gamma_*=\sqrt\Theta Ru_*^2=\sqrt\Theta M_*/R\). Finally \(3\sqrt\Theta/R\le\Theta\).

*Step 2: counting.* A non-zero polynomial of degree at most \(l\) vanishes at no more than \(l\,L^{2J}\) points of \(\mathfrak B\) (Schwartz–Zippel; induction on the number of variables). We say that a configuration is of type I if \(F=\gamma P^2\) with \(\gamma\ge0\), \(P\in\mathcal P\); of type II if \(F=\gamma P^2\) with \(\gamma<0\), \(P\ne0\); and of type III if \(F\) is not of the form \(\gamma P^2\), \(\gamma\in\mathbb R\), \(P\in\mathcal P\). Every configuration has one of these types.

Let \(\mathfrak B_1\) be the set of the points of \(\mathfrak B\) at which one of the following polynomials vanishes: the elements of \(\mathcal F\), the polynomials \(P\) for the configurations of type II, the polynomials \(\Delta\) of Lemma 11 for the configurations of type III. These are at most \(3(10J)^6+(10J)^4\le4\cdot10^6J^6\) non-zero polynomials of degree at most 8. So \(|\mathfrak B_1|\le3.2\cdot10^7J^6L^{2J}\le\frac14L^{2J+1}\).

Let \(\mathfrak B_2\) be the set of the points of \(\mathfrak B\setminus\mathfrak B_1\) at which \(F\) is the square of an integer for some configuration of type III. By step 1, \(F\le2Q\le6(1.2\Theta M_*)^2\le H^2\) with
\[
H=3\,\Theta M_*=300J^2(R^2+J)L^2\le L^3 ,
\]
also for real values of the variables in the intervals of step 1. Fix a configuration of type III, the variable \(v\) of Lemma 11, and values of the other variables with \(\Delta\ne0\) (at most \(L^{2J}\) possibilities). By Lemma 10 there are at most \(510H^{1/9}L^{2/3}\) values of \(v\) for which \(F\) is the square of an integer. So
\[
|\mathfrak B_2|\le(10J)^4\cdot510\,H^{1/9}L^{2/3}\cdot L^{2J}\le\tfrac12L^{2J+1},
\]
because \((1.02\cdot10^7J^4)^9H\le1.2\cdot10^{63}J^{36}\cdot300J^2(R^2+J)L^2\le L^3\).

*Step 3: conclusion.* So there is a point in \(\mathfrak B\setminus(\mathfrak B_1\cup\mathfrak B_2)\). By Lemma 8 the integers \(\pm f_\ell\) are pairwise different and not zero, and (C1), (C2) hold. Suppose that (C3) fails for \(\Lambda_*\). Then there is a relation such that two entries \(n,n'\) on the same side are not in \(\Lambda_*\), and the third entry \(x\) of this side and the three entries \(y_1,y_2,y_3\) of the other side are in \(\Lambda_*\). If \(x=y_3\), say, then \(n+n'=y_1+y_2\) and \(n^2+n'^2=y_1^2+y_2^2\), so \(\{n,n'\}=\{y_1,y_2\}\), a contradiction. So \(x\notin\{y_1,y_2,y_3\}\), and these four integers are the values of the elements of a configuration, which we denote by the same letters; if \(\Lambda_*=\Lambda\), then all signs are \(+\). At our point \(F=(n-n')^2\) is the square of an integer. So the configuration is not of type III. It is not of type II, because then \(F=\gamma P^2<0\) at our point. So it is of type I, and \(F=h^2\) with \(h=\sqrt\gamma P\in\mathcal P\). By Lemma 9 all signs are equal, say \(\theta\), and \(\frac12(S\pm h)\in\{\theta f_\ell\}\). At our point \(\{n,n'\}=\{\frac12(S+h),\frac12(S-h)\}\). So \(n,n'\in\Lambda_*\) (\(\theta=1\) if \(\Lambda_*=\Lambda\)), a contradiction.

The bound for \(M_*=10^{134}J^{78}R^2(R^2+J)^2\) holds with \(C_0=10^{134}\). \(\square\)

## 2. The transport without Gronwall's inequality

**Proposition 13.** *There is a constant \(c_8\in(0,1)\), depending only on \(\varphi\), such that the following holds. Let \(J\ge400\), and let \(M_0,u_r,t_r\) be positive integers for which the integers \(\pm f_\ell\) are pairwise different and not zero and (C1), (C2), (C3) hold for \(\Lambda_*\), where \(\Lambda_*=\Lambda\) (\(\nu=1\)) or \(\Lambda_*=\Lambda\cup(-\Lambda)\) (\(\nu=2\), \(\epsilon=\pm1\)). Let \(W\ge1\) with \(|f_\ell|\le W\) for all \(\ell\), and \(\eta=\frac1{40J}\). Let \(a(0)\) have the values \(1\) at \(\alpha_r,\beta_r,g_r\), \(\eta\) at \(M_0\), \(0\) at \(M_1,\dots,M_J\), let \(a_{-n}(0)=\epsilon a_n(0)\) if \(\nu=2\), and let \(a_n(0)=0\) for \(n\notin\Lambda_*\). Let \(k\ge1\) be an integer and*
\[
0<\varrho\le c_8J^{-16}W^{-1} . \tag{2.1}
\]
*Then the solution \(U\) of [G, (3.1)] with \(U(0)=\varrho\,a(0)\) exists for all times, and at the time \(T=\dfrac J{80|\mu|}\varrho^{-4}\)*
\[
0.99\,\varrho^2\eta^2\le\sum_{j=0}^J|U_{M_j}(T)|^2\le1.01\,\varrho^2\eta^2,\qquad\sum_{j=0}^Jj\,|U_{M_j}(T)|^2\ge\frac J{210}\,\varrho^2\eta^2 . \tag{2.2}
\]

This section contains the proof. \(C,c>0\) denote constants that depend only on \(\varphi\). "If \(\varrho\) is small" means: if (2.1) holds with a sufficiently small \(c_8=c_8(\varphi)\). We use this for finitely many conditions, each of the form \(\varrho\le cJ^{-p}W^{-p'}\) with \(p\le16\), \(p'\le1\). As in [G, section 3] \(\varphi(0)=0\), and \(r_\varphi\in(0,1]\) is as there. \(\|\cdot\|_1,\|\cdot\|_2\) are the norms of \(\ell^1(\mathbb Z),\ell^2(\mathbb Z)\), and \(\|y\|_{h^1}^2=\sum(1+n^2)|y_n|^2\).

**2.1 Conservation laws; bounds for all times.** For every sequence
\[
\|y\|_1\le4\,\big(\|y\|_2\|y\|_{h^1}\big)^{1/2} . \tag{2.3}
\]
(Let \(y\ne0\) and \(l=\|y\|_{h^1}/\|y\|_2\ge1\). The sum over \(|n|\le l\) is at most \((2l+1)^{1/2}\|y\|_2\le(3\|y\|_2\|y\|_{h^1})^{1/2}\). Since \(\sum_{|n|>l}n^{-2}\le2/\lfloor l\rfloor\le4/l\), the sum over \(|n|>l\) is at most \((4/l)^{1/2}\|y\|_{h^1}=2(\|y\|_2\|y\|_{h^1})^{1/2}\).)

As long as \(\|U\|_1<r_\varphi/2\), \(U\) is smooth in \(\theta\) by [G, section 3], and \(\sum|U_m|^2\) and
\[
k^2\sum_mm^2|U_m|^2+\frac1{2\pi}\int_0^{2\pi}\Upsilon(|U|^2)\,d\theta,\qquad\Upsilon(y)=\int_0^y\varphi,
\]
are constant (multiply the equation by \(\overline U\) and take the imaginary part; multiply it by \(\overline{U_t}\) and take the real part). \(|\Upsilon(y)|\le Cy^3\) for \(0\le y\le r_\varphi^2\). Fix \(r_1\in(0,r_\varphi/2]\), depending only on \(\varphi\), with \(2Cr_1^4\le0.1\). As long as \(\|U\|_1\le r_1\), we have \(|\Upsilon(|U|^2)|\le Cr_1^4|U|^2\), and therefore (\(k\ge1\))
\[
\|U(t)\|_{h^1}^2\le\|U(0)\|_{h^1}^2+2Cr_1^4\|U(0)\|_2^2\le1.1\,\|U(0)\|_{h^1}^2 .
\]
Now \(\|a(0)\|_2^2=\nu(3J+\eta^2)\le6.01J\) and \(\|a(0)\|_{h^1}^2\le(1+W^2)\cdot6.01J\le12.02JW^2\). So
\[
\|U(t)\|_2^2=\varrho^2\nu(3J+\eta^2)\le6.01J\varrho^2,\qquad\|U(t)\|_{h^1}\le3.7J^{1/2}W\varrho,\qquad\|U(t)\|_1\le13\,(JW)^{1/2}\varrho . \tag{2.4}
\]
If \(\varrho\) is small, the last number is less than \(r_1/2\). Let \(I\ni0\) be the largest open interval on which the solution exists and \(\|U\|_1<r_1\). On \(I\) (2.4) holds, so \(\|U\|_1<r_1/2\) there. If \(I\) had a finite end point, the solution could be continued beyond it by [G, section 3], with \(\|U\|_1<r_1\) near this point, and \(I\) would not be the largest interval. So \(I=\mathbb R\): the solution exists for all times, and (2.4) holds for all \(t\in\mathbb R\).

**2.2 Normalized variables.** Let \(V_m=e^{ik^2m^2t}U_m\), and
\[
v(\tau)=\varrho^{-1}V(t)\ \text{ if }\mu>0,\qquad v(\tau)=\varrho^{-1}\overline{V(t)}\ \text{ if }\mu<0,\qquad\tau=|\mu|\varrho^4t .
\]
We consider \(0\le\tau\le\tau_1:=\frac J{80}\). The formula for \(iV'\) in [G, proof of Proposition 7] gives in both cases
\[
i\frac{dv}{d\tau}=\mathcal R(v)+\mathcal N(\tau,v)+\mathcal W^\sharp(\tau,v),\qquad\mathcal N(\tau,v)_m=\sum_{\Omega\ne0}e^{i\theta_\Omega\tau}v_{n_1}v_{n_2}v_{n_3}\bar v_{n_1'}\bar v_{n_2'},\qquad|\theta_\Omega|=\frac{k^2|\Omega|}{|\mu|\varrho^4}, \tag{2.5}
\]
with sums over \(n_1+n_2+n_3=n_1'+n_2'+m\), and \(\|\mathcal W^\sharp(\tau,v)\|_1\le C\varrho^2\|v\|_1^7\). (For \(\mu<0\) take the complex conjugate of the equation; \(\overline{\mathcal R(V)}=\mathcal R(\overline V)\).) \(v(0)=a(0)\), and \(v_{-n}=\epsilon v_n\) if \(\nu=2\). Put
\[
\Phi(\tau,v)_m=\sum_{\Omega\ne0}\frac{e^{i\theta_\Omega\tau}}{\theta_\Omega}\,v_{n_1}v_{n_2}v_{n_3}\bar v_{n_1'}\bar v_{n_2'},\qquad z=v+\Phi(\tau,v).
\]
Then \(i\partial_\tau\Phi=-\mathcal N\), so
\[
i\frac{dz}{d\tau}=\mathcal R(z)+e,\qquad e=\mathcal R(v)-\mathcal R(z)+\mathcal W^\sharp(\tau,v)+i\,D_v\Phi(\tau,v)\Big[\frac{dv}{d\tau}\Big] . \tag{2.6}
\]
Since \(|\Omega|,k\ge1\), \(\|\Phi(\tau,v)\|_1\le|\mu|\varrho^4\|v\|_1^5\). Suppose \(\|v\|_1\le10J\) and that \(\varrho\) is small. Then \(\|\Phi\|_1\le C\varrho^4J^5\), \(\|\frac{dv}{d\tau}\|_1\le\|v\|_1^5+C\varrho^2\|v\|_1^7\le CJ^5\), \(\|D_v\Phi[\frac{dv}{d\tau}]\|_1\le5|\mu|\varrho^4\|v\|_1^4\|\frac{dv}{d\tau}\|_1\le C\varrho^4J^9\), \(\|\mathcal R(v)-\mathcal R(z)\|_1\le5\max(\|v\|_1,\|z\|_1)^4\|\Phi\|_1\le C\varrho^4J^9\) and \(\|\mathcal W^\sharp\|_1\le C\varrho^2J^7\). So
\[
\|z-v\|_1\le C\varrho^4J^5,\qquad\|z\|_1\le11J,\qquad\|e\|_1\le C\varrho^2J^7 . \tag{2.7}
\]
The weight \((1+m^2)^{1/2}\) is at most the sum of the weights of \(n_1,n_2,n_3,n_1',n_2'\), so \(\|\Phi\|_{h^1}\le5|\mu|\varrho^4\|v\|_1^4\|v\|_{h^1}\), and by (2.4)
\[
\|z\|_{h^1}\le\mathsf H:=4J^{1/2}W . \tag{2.8}
\]

**2.3 The modes outside \(\Lambda_*\).** Let \(z_{\rm out}=(z_n)_{n\notin\Lambda_*}\) and \(Y=\|z_{\rm out}\|_2^2\).

*Claim. If \(\varrho\) is small, then for \(0\le\tau\le\tau_1\)*
\[
\|v\|_1\le7.5J,\qquad Y\le\varrho^3,\qquad\|z_{\rm out}\|_1\le4\,\mathsf H^{1/2}\varrho^{3/4} . \tag{2.9}
\]

*Proof.* Let \([0,\tau')\) be the maximal interval in \([0,\tau_1]\) on which \(\|v\|_1<10J\) and \(Y<\varrho^3\). It is not empty: \(\|v(0)\|_1\le\nu(3J+\eta)\le6.1J\), and since \(v(0)\) vanishes outside \(\Lambda_*\), \(Y(0)\le\|\Phi(0,v(0))\|_1^2\le C\varrho^8J^{10}\le\frac14\varrho^3\). On \([0,\tau')\) we have (2.7), (2.8), and by (2.3) the third inequality in (2.9).

By (2.6)
\[
\frac{dY}{d\tau}=2\,\mathrm{Im}\sum_{n\notin\Lambda_*}\bar z_n\mathcal R(z)_n+2\,\mathrm{Im}\sum_{n\notin\Lambda_*}\bar z_ne_n .
\]
For a relation \((n_1,n_2,n_3;n_1',n_2',n_3')\) let \(\mathfrak m=z_{n_1}z_{n_2}z_{n_3}\bar z_{n_1'}\bar z_{n_2'}\bar z_{n_3'}\), and let \(l\) and \(l'\) be the numbers of the left and of the right entries that are not in \(\Lambda_*\). A relation stays a relation if the right entries are permuted. So \(\sum_{n\notin\Lambda_*}\bar z_n\mathcal R(z)_n=\frac13\sum l'\,\mathfrak m\), where the sum is over all relations. If we exchange the two triples of a relation, \(\mathfrak m\) becomes \(\bar{\mathfrak m}\), and \(l\) and \(l'\) are exchanged. So
\[
\mathrm{Im}\sum_{n\notin\Lambda_*}\bar z_n\mathcal R(z)_n=\frac1{6i}\sum(l'-l)\,\mathfrak m . \tag{2.10}
\]
By (C1) there are no relations with \(l+l'=1\). By (C3) \(l+l'=2\) implies \(l=l'=1\), and then the coefficient is 0. So only relations with \(l+l'\ge3\) contribute, and \(|l'-l|\le3\). There are 20 ways to choose three positions for entries outside \(\Lambda_*\). If we drop the condition on the squares and use Young's inequality for convolutions (two factors in \(\ell^2\), the others in \(\ell^1\)), we get
\[
\Big|\mathrm{Im}\sum_{n\notin\Lambda_*}\bar z_n\mathcal R(z)_n\Big|\le\tfrac12\cdot20\,\|z\|_1^3\,\|z_{\rm out}\|_1\,\|z_{\rm out}\|_2^2 .
\]
So on \([0,\tau')\), by (2.7) and \(Y<\varrho^3\),
\[
\Big|\frac{dY}{d\tau}\Big|\le20\,\|z\|_1^3\|z_{\rm out}\|_1Y+2Y^{1/2}\|e\|_2\le C\big(J^3\mathsf H^{1/2}\varrho^{3/4}+J^7\varrho^{1/2}\big)\varrho^3 .
\]
Since \(\tau_1\le J\), \(Y\le\frac14\varrho^3+C(J^4\mathsf H^{1/2}\varrho^{3/4}+J^8\varrho^{1/2})\varrho^3\le\frac12\varrho^3\) if \(\varrho\) is small. (The conditions are \(\varrho\le cJ^{-16/3}\mathsf H^{-2/3}\) and \(\varrho\le cJ^{-16}\).)

*The bound for \(v\).* \(\Lambda_*\) has at most \(8J+2\le8.01J\) elements, and \(\|v\|_2^2\le6.01J\) by (2.4). So \(\sum_{n\in\Lambda_*}|v_n|\le(8.01J\cdot6.01J)^{1/2}\le7J\). Outside \(\Lambda_*\), \(\sum_{n\notin\Lambda_*}|v_n|\le\|z_{\rm out}\|_1+\|\Phi\|_1\le1\) if \(\varrho\) is small. So \(\|v\|_1\le7.5J\) on \([0,\tau')\). By continuity \(\tau'=\tau_1\), and (2.9) holds on \([0,\tau_1]\). \(\square\)

**2.4 The modes in \(\Lambda_*\).** Let \(z_{\rm in}\) be the restriction of \(z\) to \(\Lambda_*\) (zero outside), and \(\tilde e_n=e_n+\mathcal R(z)_n-\mathcal R(z_{\rm in})_n\). Then
\[
i\frac{dz_n}{d\tau}=\mathcal R(z_{\rm in})_n+\tilde e_n\qquad(n\in\Lambda_*). \tag{2.11}
\]
\(\mathcal R(z)_n-\mathcal R(z_{\rm in})_n\) is a sum over relations with \(n_3'=n\in\Lambda_*\) that contain an entry outside \(\Lambda_*\); by (C1) they contain at least two. So the sum over \(n\in\Lambda_*\) of its modulus is at most \(10\,\|z_{\rm out}\|_1^2\|z\|_1^3\), and by (2.7), (2.9)
\[
\sum_{n\in\Lambda_*}|\tilde e_n|\le\varepsilon_1:=C\big(\varrho^2J^7+J^3\mathsf H\varrho^{3/2}\big),\qquad\sum_{n\in\Lambda_*}|z_n(0)-a_n(0)|\le\varepsilon_0:=C\varrho^4J^5 . \tag{2.12}
\]
If \(\varrho\) is small, then
\[
\varepsilon_0+J\varepsilon_1\le c_7J^{-2},\qquad c_7:=10^{-10} . \tag{2.13}
\]
(The conditions are \(\varrho\le cJ^{-7/4}\), \(\varrho\le cJ^{-5}\) and \(\varrho\le c(J^6\mathsf H)^{-2/3}\).)

**2.5 Perturbation of [G, Proposition 6].**

**Lemma 14.** *Let \(J\ge400\), \(\eta,\Lambda_*,\nu,\epsilon,a(0)\) as in Proposition 13, \(\tau_1=\frac J{80}\), and let \(z:[0,\tau_1]\to\mathbb C^{\Lambda_*}\) be a \(C^1\) solution of (2.11) (with \(z_{-n}=\epsilon z_n\) if \(\nu=2\)), where \(\sum_{n\in\Lambda_*}|\tilde e_n|\le\varepsilon_1\) on \([0,\tau_1]\), \(\sum_{n\in\Lambda_*}|z_n(0)-a_n(0)|\le\varepsilon_0\), and (2.13) holds. Then at the time \(\tau_1\), with \(z_j=z_{M_j}\),*
\[
\Big|\sum_j|z_j|^2-\eta^2\Big|\le10^{-6}\eta^2,\qquad\sum_jj\,|z_j|^2\ge\frac J{200}\,\eta^2 .
\]

*Proof.* We go through the proof of [G, Proposition 6] with its notation (\(B_r,C_r,D_r,\Gamma_r,T_r,p_1,p_2,\varpi,h,\mathsf S,\mathsf X,\mathsf E,\mathsf K,\mathsf V,\mathsf N\)), now for the function \(z\). By (C2) formula [G, (2.3)] gives \(\mathcal R(z_{\rm in})_n\) for \(n\in\Lambda\). Put \(\mathcal E=3(\varepsilon_0+J\varepsilon_1)\). Since \(J^{-2}=1600\eta^2\),
\[
\varepsilon_0\le1600c_7\eta^2,\qquad J\varepsilon_1\le1600c_7\eta^2,\qquad\mathcal E\le4800c_7\eta^2\le10^{-6}\eta^2 . \tag{2.14}
\]
Recall also \(J^2\eta^2=\frac1{1600}\) and \(J\eta=\frac1{40}\).

*Step 1.* Suppose \(|z_n|\le2\) for all \(n\in\Lambda_*\) up to some time. The errors \(\tilde e_n\) change the derivatives of \(|B_r|^2,|C_r|^2,|D_r|^2\), of \(T_r=\sum_{j\ge r}|z_j|^2\) and of \(\sum_j|z_j|^2\) by at most \(4\varepsilon_1\) each. So the derivatives of
\[
|B_r|^2+T_r,\qquad|C_r|^2+T_r,\qquad|D_r|^2-2T_r,\qquad\textstyle\sum_j|z_j|^2
\]
are at most \(12\varepsilon_1\) in modulus. At \(\tau=0\) these numbers differ from \(1,1,1,\eta^2\) by at most \(3\varepsilon_0\) (\(T_r(0)\le\varepsilon_0^2\) for \(r\ge1\)). Since \(3\varepsilon_0+12\varepsilon_1\tau_1\le\mathcal E\),
\[
\big||B_r|^2-1+T_r\big|,\ \big||C_r|^2-1+T_r\big|,\ \big||D_r|^2-1-2T_r\big|,\ \Big|\sum_j|z_j|^2-\eta^2\Big|\le\mathcal E,\qquad0\le T_r\le\eta^2+\mathcal E . \tag{2.15}
\]
In particular \(|z_n|<2\), so by continuity (2.15) holds on \([0,\tau_1]\). This is the first statement of the lemma. It follows that \(|p_1-\nu(3J+\eta^2)|\le7J\mathcal E\), so \(p_1\le6.001J\), and since \(|\Gamma_r|^2=|B_r|^2|C_r|^2|D_r|^4\),
\[
\big||\Gamma_r|^2-h(T_r)^2\big|\le5\mathcal E,\qquad1-5\mathcal E\le|\Gamma_r|^2,\qquad|\Gamma_r|\le1+\eta^2+4\mathcal E . \tag{2.16}
\]

*Step 2.* As in [G], without using the exact conservation laws,
\[
\dot\Gamma_r=i\big(2\varpi(|D_r|^2)-\varpi(|B_r|^2)-\varpi(|C_r|^2)\big)\Gamma_r+iz_r\bar z_{r-1}\big(24|B_r|^2|C_r|^2|D_r|^2-6|D_r|^4(|B_r|^2+|C_r|^2)\big)+(\text{error}),
\]
where the error is at most \(3\varepsilon_1\) in modulus. By (2.15) \(\big||D_r|^2-|B_r|^2\big|\le3T_r+2\mathcal E\le3\eta^2+5\mathcal E\), and the same with \(C_r\); so the first term is at most \(2\cdot6p_1(3\eta^2+5\mathcal E)|\Gamma_r|\le216.1J\eta^2\). The bracket in the second term is at most \(12.1\), and \(|z_r\bar z_{r-1}|\le\frac12(\eta^2+\mathcal E)\); so the second term is at most \(6.1\eta^2\le0.02J\eta^2\). Hence, as in [G, (2.7)],
\[
|\dot\Gamma_r|\le218J\eta^2 . \tag{2.17}
\]

*Step 3.* \(z=(z_0,\dots,z_J)\) satisfies \(i\dot z=(\omega_c+\mathsf E+\mathsf K)z+\tilde e_z\) with \(\omega_c=6p_1^2-3p_2\), which is real and may depend on \(\tau\), and \(\|\tilde e_z\|\le\varepsilon_1\). So for a \(C^1\) family of Hermitian matrices \(\mathsf B(\tau)\)
\[
\tfrac d{d\tau}\langle z,\mathsf Bz\rangle=\big\langle z,\big(i[\mathsf E+\mathsf K,\mathsf B]+\dot{\mathsf B}\big)z\big\rangle+2\,\mathrm{Im}\langle\mathsf Bz,\tilde e_z\rangle . \tag{2.18}
\]
The bounds of [G, Step 3] remain true: \(\|\mathsf K\|,\|\mathsf V\|\le12.01\), \(\|\dot{\mathsf K}\|,\|\dot{\mathsf V}\|\le2616J\eta^2\), \(\|\mathsf E\|\le6p_1(\eta^2+\mathcal E)\le36.01J\eta^2\). Moreover \(\|z\|^2\le(1+10^{-6})\eta^2\). The formulas for the commutators and [G, (2.9), (2.10)] are algebraic; by (2.16) \(\mathsf V^2+\mathsf K^2\ge72(1-5\mathcal E)\).

*Step 4.* Let \(\mathcal X=\langle z,\mathsf X^2z\rangle\) and \(\mathcal X_1=\langle z,(\mathsf X\mathsf V+\mathsf V\mathsf X)z\rangle\). By (2.18)
\[
\Big|\frac{d\mathcal X}{d\tau}-\mathcal X_1\Big|\le2J^2\|z\|\varepsilon_1\le3J^2\eta\,\varepsilon_1,\qquad\Big|\frac{d\mathcal X_1}{d\tau}-\mathcal Q\Big|\le4J\,\|\mathsf V\|\|z\|\varepsilon_1\le49J\eta\,\varepsilon_1\le10^{-3}\eta^2, \tag{2.19}
\]
where \(\mathcal Q\) is the right-hand side of [G, (2.11)]. We estimate \(\mathcal Q\) from below as in [G].

(a) At \(\tau=0\), \(z=\eta\mathbf e_0+\zeta\) with \(\|\zeta\|\le\varepsilon_0\), so \(\|\mathsf Kz\|\le6\eta(1+\eta^2+4\mathcal E)+12.01\varepsilon_0\). At \(\tau=0\) also \(T_1\le\varepsilon_0^2\), so that \(\eta^2\) can be omitted here, and \(\|\mathsf Kz(0)\|^2\le36\eta^2+10^{-3}\eta^2\). By (2.18) with \(\mathsf B=\mathsf K^2\)
\[
\Big|\tfrac d{d\tau}\|\mathsf Kz\|^2\Big|\le(2\cdot36.01\cdot144.25+2\cdot12.01\cdot2616)J\eta^2\|z\|^2+2\cdot144.25\,\|z\|\varepsilon_1\le73300J\eta^4+300\,\eta\,\varepsilon_1 .
\]
So \(\|\mathsf Kz\|^2\le36\eta^2+917J^2\eta^4+2\cdot10^{-3}\eta^2\) on \([0,\tau_1]\), and
\[
2\langle z,\mathsf V^2z\rangle\ge144(1-5\mathcal E)\|z\|^2-2\|\mathsf Kz\|^2\ge72\eta^2-1834J^2\eta^4-0.01\eta^2 .
\]

(b) For \(1\le j\le J-1\), by (2.16), (2.15) and \(T_j-T_{j+1}=|z_j|^2\), \(\big||\Gamma_{j+1}|^2-|\Gamma_j|^2\big|\le2(1+\eta^2+\mathcal E)|z_j|^2+10\mathcal E\le2.01\eta^2\). So these terms contribute at least \(-144\cdot2.01\,J\eta^2\|z\|^2\ge-290J\eta^4\ge-J^2\eta^4\), because \(J\ge400\). The term \(j=J\) is at least \(-145J|z_J|^2\).

(c) With \(\mathsf U\) and \(\tilde{\mathsf K}\) as in [G], \(y=\mathsf U^{-1}z\) satisfies \(i\dot y=\tilde{\mathsf K}y+\mathsf U^{-1}\tilde e_z\), and the propagator of \(\tilde{\mathsf K}\) is unitary. By Duhamel's formula and the estimate of the Picard series in [G],
\[
|z_J(\tau)|\le\eta\,\frac{0.4081^J}{1-0.4081}+\varepsilon_0+\tau_1\varepsilon_1,\qquad145J|z_J|^2\le290J\big(2.86\cdot0.1666^J\eta^2+(\varepsilon_0+J\varepsilon_1)^2\big)\le10^{-3}\eta^2 .
\]

(d) \(\|\mathsf N\|\le2\|\mathsf E\|\|\mathsf V\|+\|\dot{\mathsf V}\|\le3481J\eta^2\), so the last two terms of \(\mathcal Q\) are at least \(-2J\|\mathsf N\|\|z\|^2\ge-6963J^2\eta^4\).

Together with (2.19) and \(J^2\eta^2=\frac1{1600}\)
\[
\frac{d\mathcal X_1}{d\tau}\ge72\eta^2-(1834+1+6963)J^2\eta^4-0.02\eta^2\ge66\eta^2 .
\]
At \(\tau=0\), \(\mathsf Xz(0)=\mathsf X\zeta\), so \(|\mathcal X_1(0)|\le2J\varepsilon_0\cdot12.01\,\|z(0)\|\le25J\eta\,\varepsilon_0\); and \(\mathcal X(0)\ge0\). We integrate twice:
\[
\mathcal X(\tau_1)\ge33\eta^2\tau_1^2-25J\eta\,\varepsilon_0\tau_1-3J^2\eta\,\varepsilon_1\tau_1\ge\frac{33}{6400}J^2\eta^2-\eta\,(J^2\varepsilon_0+J^3\varepsilon_1)\ge\frac{33}{6400}J^2\eta^2-c_7\eta\ge\frac{J^2\eta^2}{200},
\]
because \(\frac{33}{6400}-\frac1{200}=\frac1{6400}\), and \(J^2\eta^2=\frac J{40}\eta\ge10\,\eta\). Finally \(\sum_jj|z_j|^2\ge\frac1J\mathcal X(\tau_1)\ge\frac{J\eta^2}{200}\). \(\square\)

**2.6 End of the proof of Proposition 13.** By 2.4 the function \(z=v+\Phi\), restricted to \(\Lambda_*\), satisfies the assumptions of Lemma 14. By (2.7) \(\|z-v\|_1\le C\varrho^4J^5\le10^{-3}\eta\) if \(\varrho\) is small. So at \(\tau_1\)
\[
\Big(\sum_j|v_{M_j}|^2\Big)^{1/2}\in\big[(1-0.0011)\eta,(1+0.0011)\eta\big],\qquad\Big(\sum_jj|v_{M_j}|^2\Big)^{1/2}\ge\Big(\frac J{200}\Big)^{1/2}\eta-J^{1/2}10^{-3}\eta\ge\Big(\frac J{210}\Big)^{1/2}\eta .
\]
\(\tau=\tau_1\) is the time \(t=T\), and \(|U_{M_j}(T)|=\varrho|v_{M_j}(\tau_1)|\) for both signs of \(\mu\). This is (2.2). \(\square\)

## 3. Proof of Theorem 2

Let \(\sigma>3\), \(0<\delta\le1\), \(A\ge1\), \(\nu\in\{1,2\}\). In this section \(C\) denotes constants that depend only on \(\varphi\) and \(\sigma\).

**3.1 The parameters.** Let \(N\) be the least integer with \(N^\sigma\ge2^{\sigma+1}A\). Then \(N\ge3\) and \(N\le CA^{1/\sigma}\). For an integer \(R\ge3\) put
\[
J=220NR^2,\qquad\eta=\frac1{40J},\qquad\Theta=1+\frac J{R^2}=1+220N .
\]
Then
\[
\frac{3J}{\eta^2}\Big(\frac{3\sqrt\Theta}R\Big)^{2\sigma}=4800\,J^3\,9^\sigma\Theta^\sigma R^{-2\sigma}\le C\,N^{\sigma+3}R^{6-2\sigma} .
\]
Since \(\sigma>3\), we can choose \(R\ge3\) with
\[
3J\Big(\frac{3\sqrt\Theta}R\Big)^{2\sigma}\le\eta^2\qquad\text{and}\qquad R\le C\,N^{\frac{\sigma+3}{2\sigma-6}} . \tag{3.1}
\]
Then \(J\ge400\), \(R^2\le J\), and
\[
J\le C\,N^{1+\frac{\sigma+3}{\sigma-3}}=C\,N^{\frac{2\sigma}{\sigma-3}}\le C\,A^{\frac2{\sigma-3}} . \tag{3.2}
\]
Fix integers \(M_0,u_r,t_r\) and \(M_*\) as in Proposition 12, and let \(W=1.2\,\Theta M_*\). Since \(R^2\le J\) and \(\Theta\le J\), \(M_*\le CJ^{81}\) and \(W\le CJ^{82}\).

**3.2 The norms.** Let \(k\ge1\) be an integer, \(0<\varrho\le\varrho_*:=c_8J^{-16}W^{-1}\), \(U\) and \(T\) as in Proposition 13, and \(u(t,x)=U(t,kx)\). \(u\) is a global solution of (NLS) by [G, section 3], \(u(0)\) is a trigonometric polynomial, and it is odd or even if \(\nu=2\) and \(\epsilon=-1\) or \(\epsilon=1\). (If \(\varphi(0)\ne0\), we multiply by \(e^{-i\varphi(0)t}\).)

*At the time 0.* The elements \(m\) of \(\Lambda_*\) are not zero, so \(1+k^2m^2\le2k^2m^2\). By (1.10) and (3.1), and since \(1.01^2\le2\),
\[
\|u(0)\|_{H^\sigma}^2\le\nu\,2^\sigma k^{2\sigma}\varrho^2\Big(3J\Big(\frac{3\sqrt\Theta}RM_*\Big)^{2\sigma}+M_0^{2\sigma}\eta^2\Big)\le\nu\,2^\sigma(kM_*)^{2\sigma}\varrho^2\eta^2(1+2^\sigma)\le\varepsilon^2,
\]
\[
\varepsilon:=\kappa_0k^\sigma\varrho,\qquad\kappa_0:=\big(\nu\,2^{2\sigma+1}\big)^{1/2}M_*^\sigma\eta . \tag{3.3}
\]

*At the time \(T\).* Let \(S=\sum_j|U_{M_j}(T)|^2\). By Jensen's inequality for \(y\mapsto y^{2\sigma}\), (1.10) and (2.2)
\[
\sum_jM_j^{2\sigma}|U_{M_j}(T)|^2\ge S\Big(\frac1S\sum_jM_j|U_{M_j}(T)|^2\Big)^{2\sigma}\ge S\,M_*^{2\sigma}\Big(1+\frac{J\varrho^2\eta^2}{210R^2S}\Big)^{2\sigma}\ge0.99\,\varrho^2\eta^2M_*^{2\sigma}(1+N)^{2\sigma},
\]
because \(\frac J{210\cdot1.01R^2}=\frac{220N}{212.1}\ge N\). In the case \(\nu=2\) the modes \(-M_j\) give the same amount. So
\[
\|u(T)\|_{H^\sigma}^2\ge\nu\,k^{2\sigma}\sum_jM_j^{2\sigma}|U_{M_j}(T)|^2\ge\frac{0.99}{2^{2\sigma+1}}(1+N)^{2\sigma}\varepsilon^2\ge A^2\varepsilon^2 . \tag{3.4}
\]

**3.3 The time.** For \(k\ge1\) let \(\varrho_k=\delta/(\kappa_0k^\sigma)\); with \(\varrho=\varrho_k\) we have \(\varepsilon=\delta\) in (3.3). Let \(k\) be the least integer \(\ge1\) with \(\varrho_k\le\varrho_*\), and \(\varrho=\varrho_k\). Then \(\|u(0)\|_{H^\sigma}\le\delta\) and \(\|u(T)\|_{H^\sigma}\ge A\delta\). If \(k\ge2\), then \(\varrho_{k-1}>\varrho_*\) and so \(\varrho_k=(\frac{k-1}k)^\sigma\varrho_{k-1}>2^{-\sigma}\varrho_*\). Therefore
\[
T=\frac J{80|\mu|}\,\varrho_k^{-4}\le\frac J{80|\mu|}\,\max\big(\kappa_0^4\delta^{-4},\,2^{4\sigma}\varrho_*^{-4}\big)\le C\max\big(J^{-3}M_*^{4\sigma}\delta^{-4},\,J^{65}W^4\big)\le C\max\big(J^{324\sigma-3}\delta^{-4},\,J^{393}\big).
\]
Since \(324\sigma>972\) and \(\delta\le1\), \(T\le CJ^{324\sigma}\delta^{-4}\), and by (3.2) \(T\le C\,A^{648\sigma/(\sigma-3)}\delta^{-4}\). This proves Theorem 2. \(\square\)

## 4. A weaker bound with a shorter proof

If one does not use Lemmas 9 to 11 and Proposition 13, one still gets an explicit bound for the time from [G, Proposition 7].

**Theorem 3.** *Let \(\sigma>3\). There is a constant \(C\), depending only on \(\varphi\) and \(\sigma\), such that the statement of Theorem 2 (except the existence for all times) holds with \(T\le\delta^{-4}\exp\big(C\,A^{10/(\sigma-3)}\big)\) instead of (0.1).*

This is weaker than Theorem 2. It is stated because its proof does not depend on the condition (C3).

*Proof.* *The chain.* Let \(N,R,J,\eta,\Theta\) be as in 3.1. We repeat steps 1 and 2 of the proof of Proposition 12 with \(L=2\cdot10^7J^6\) and with the set \(\mathcal F\) only. Step 1 holds for every \(L\ge1\). The elements of \(\mathcal F\) vanish at no more than \(3(10J)^6\cdot4L^{2J}<L^{2J+1}\) points of the box. So there are positive integers \(M_0,u_r,t_r\) with (1.10), (C1), (C2) and with \(M_*=100J^2R^2L^2\le CJ^{15}\), \(f_\ell\ne0\).

*[G, Proposition 7] with explicit constants.* Let \(a\) be the solution of the resonant system [G, (2.2)] in [G, Proposition 6] on the modes \(f_\ell\), with \(\tau_*=\frac J{80|\mu|}\) as in [G, (2.12)], and \(A_0=1+\sup\|a\|_1\). There is \(C_1\ge1\), depending only on \(\varphi\), such that for
\[
G=C_1(1+\tau_*)A_0^9\exp\big(80|\mu|A_0^4\tau_*\big),\qquad0<\varrho\le\min\Big(G^{-1/2},\frac{r_\varphi}{4A_0}\Big)
\]
the solution \(U\) of [G, (3.1)] with \(U(0)=\varrho a(0)\) exists on \([0,\varrho^{-4}\tau_*]\), and \(\|V(t)-\varrho a(\varrho^4t)\|_1\le G\varrho^3\) there. To see this, we go through the proof in [G]. On the maximal interval with \(\|V\|_1<2A_0\varrho\le r_\varphi/2\) the integral of \(\mathcal W\) is at most \(C\varrho^{-4}\tau_*(2A_0\varrho)^7\), that of the non-resonant terms at most \(C\big((2A_0\varrho)^5+\varrho^{-4}\tau_*(2A_0\varrho)^9\big)\), and \(\|\mathcal R(V)-\mathcal R(b)\|_1\le5(2A_0\varrho)^4\|V-b\|_1\) with \(b(t)=\varrho a(\varrho^4t)\). Since \(\varrho\le1\le A_0\), Gronwall's inequality gives \(\|V-b\|_1\le G\varrho^3\le\varrho\), hence \(\|V\|_1\le A_0\varrho\), and the interval is the whole interval \([0,\varrho^{-4}\tau_*]\).

By [G, (2.5)] \(|B_r|,|C_r|\le1\), \(|D_r|^2\le1+2\eta^2\) and \(\sum_j|z_j|\le(J+1)^{1/2}\eta\le1\). So \(\|a\|_1\le7J\), \(A_0\le8J\), \(80|\mu|A_0^4\tau_*\le4096J^5\) and \(G\le\exp(CJ^5)\).

*The norms.* (3.3) holds as before. By [G, (2.4)] \(\sum_jj|z_j(\tau_*)|^2\ge\frac J{200}\eta^2\), and as in 3.2 \(\sum_jM_j^{2\sigma}|z_j(\tau_*)|^2\ge M_*^{2\sigma}(1+\frac J{200R^2})^{2\sigma}\eta^2\ge M_*^{2\sigma}(1+N)^{2\sigma}\eta^2\). By (1.10) and Minkowski's inequality, with \(T=\varrho^{-4}\tau_*\),
\[
\Big(\sum_jM_j^{2\sigma}|U_{M_j}(T)|^2\Big)^{1/2}\ge M_*^\sigma\big((1+N)^\sigma\varrho\eta-(1.2\Theta)^\sigma G\varrho^3\big)\ge2^{-1/2}M_*^\sigma(1+N)^\sigma\varrho\,\eta,
\]
if also \((1.2\Theta)^\sigma G\varrho^2\le\frac\eta4\). All three conditions on \(\varrho\) hold for \(\varrho\le\varrho_*:=\exp(-CJ^5)\) with a suitable \(C\). As in (3.4), \(\|u(T)\|_{H^\sigma}^2\ge2^{-2\sigma-2}(1+N)^{2\sigma}\varepsilon^2\ge A^2\varepsilon^2\). With \(k\) as in 3.3, \(T\le C J\max(\kappa_0^4\delta^{-4},2^{4\sigma}\varrho_*^{-4})\le\delta^{-4}\exp(CJ^5)\), and \(J^5\le CA^{10/(\sigma-3)}\) by (3.2). \(\square\)

## 5. Known, new, open

Sources marked (L) were read by the auditor of this text or by the literature check of this project (`LIT-GROWTH.md`), not by me. The others I read at the cited place, see section 6.

**Known.** See section 5 of `GROWTH.md` (current version). In addition:

- *Bounds for the time of growth in dimension two.* M. Guardia, V. Kaloshin (J. Eur. Math. Soc. 17 (2015), 71–149), cubic defocusing equation on \(\mathbb T^2\), every \(s>1\). Theorem 1: for large \(\mathcal K\) there are a solution and a time \(0<T\le\mathcal K^c\) with \(\|u(T)\|_{H^s}\ge\mathcal K\|u(0)\|_{H^s}\); here the norm of \(u(0)\) in \(L^2\) is small, but not the norm in \(H^s\) (their footnote 3). For small data in \(H^s\) the bound is larger: \(\|u(0)\|_{H^s}\le\mu\), \(\|u(T)\|_{H^s}\ge\mathcal A\) with \(0<T\le e^{(\mathcal A/\mu)^c}\) (Theorem 0.1 of the Erratum, J. Eur. Math. Soc. 19 (2017), 601–602; it replaces a smaller bound in Theorem 7 of the paper). M. Guardia, E. Haus, M. Procesi (Adv. Math. 301 (2016), 615–692, Theorem 1.4) prove the same bound \(e^{(\mathcal A/\mu)^c}\) for all higher powers on \(\mathbb T^2\). They write that it is "reasonable to expect that polynomial time estimates are still true" for the powers of degree five and higher. This remark stands in a discussion of Theorem 1 of Guardia and Kaloshin, that is, of data which are small only in \(L^2\). Two preprints of 2026 on equations on \(\mathbb T^2\) still have exponential bounds: Y. Cacchiò, F. Giuliani, F. Iandoli, R. Scandone (arXiv:2609.37593, Theorem 1.1, a quasilinear equation, small data in \(H^s\)) and D. Bambusi, M. Guardia, B. Langella (arXiv:2612.26677, Theorems 1.1 and 1.2, the cubic equation with a potential). Theorem 2 is not comparable with these results: it concerns other equations, dimension one and \(\sigma>3\). It starts from small data in \(H^\sigma\) and has a polynomial bound.
- *Growth from small data for other equations on the circle, with information on the time.*
  - P. Gérard, S. Grellier (Anal. PDE 5 (2012), 1139–1155, arXiv:1110.5719, Corollary 1 and section 3): half-wave equation \(iu_t-|D|u=|u|^2u\), \(s>1\). For the data \(\varepsilon(e^{ix}+\delta')\) with \(\delta'\ge C/\log\frac1\varepsilon\) the \(H^s\) norm grows by a factor of the order \(\delta'^{-(2s-1)}\) up to the time \(\frac\pi{2\varepsilon^2\delta'}\). So the time is bounded by a power of the factor and of \(1/\varepsilon\), but the data have to be exponentially small in a power of the factor.
  - F. Giuliani (Discrete Contin. Dyn. Syst. 41 (2021), 5057–5085, arXiv:2009.04228, Theorem 2.3): \(iu_t-u_{xx}+V_N*u+\cos(Nx)|u|^2u=0\), growth from \(\delta\) to \(\mathcal K\); if \(\mathcal K=\delta^{-\alpha}\) with \(\alpha>1\), then the time is at most \(C(\mathcal K/\delta)^6\). The potential \(V_N\) and \(N\) depend on \(\delta\) and \(\mathcal K\). His Theorem 2.2 is similar, for wave equations.
  - A. Maspero, F. Murgante (Arch. Ration. Mech. Anal. 250 (2026), paper 3, arXiv:2408.01097, Theorem 1.1): the fixed quasilinear equation \(u_t=-i|D|^\alpha u+|u|^2u_x\), \(0<\alpha<1\), growth from \(\delta\) to \(\mathcal K\) for all \(0<\delta\le1\le\mathcal K\) and all sufficiently large \(s\). The theorem has no bound for the time. But by Lemma 6.8 and the last lines of the proof the \(H^s\) norm is at most \(C\epsilon^\theta\) at the time 0 and at least \(c\,\epsilon^{-\theta}\) at a time \(\le C\epsilon^{-2}\log\frac1\epsilon\), for all small \(\epsilon\) and with a fixed \(\theta>0\). So the time is bounded by a power of \(\mathcal K/\delta\), and an analogue of the Corollary holds for this equation, with solutions that exist on \([0,T]\) instead of global ones. (The auditor noticed this consequence; the authors do not state it.) B. Langella, A. Maspero, F. Murgante, S. Terracina (arXiv:2604.08343, preprint, Theorem 1.2 and the remarks after it) have the same time scale for gravity water waves with constant vorticity.
- *One solution with unbounded norms, equations on the circle without dispersion.* Let \(\Pi\) be the projection to the frequencies \(n\ge0\).
  - P. Gérard, S. Grellier (Astérisque 389 (2017), arXiv:1508.06814, Theorem 1), cubic Szegő equation \(iu_t=\Pi(|u|^2u)\): for a dense \(G_\delta\) set of smooth data there are times \(t_n\to\infty\) with \(\|u(t_n)\|_{H^s}/|t_n|^M\to\infty\) for all \(s>\frac12\) and all \(M\).
  - H. Xu (Anal. PDE 7 (2014), 717–731, arXiv:1307.5284, Theorem 1.3): \(iu_t=\Pi(|u|^2u)+\alpha\langle u\rangle\), \(\alpha>0\), \(\langle u\rangle\) the mean value of \(u\); J. Thirouin (Trans. Amer. Math. Soc. 371 (2019), 3673–3690, arXiv:1710.01512, Theorem 1): a quadratic Szegő equation. In both cases there are solutions whose \(H^s\) norms, \(s>\frac12\), grow exponentially.
  - X. Chen (arXiv:2609.24930v2, unrefereed, abstract) claims exponential growth for the cubic half-wave equation, \(\frac12<s<\frac32\).
- *A supremum that grows although every solution is bounded.* P. Gérard, S. Grellier (Ann. Sci. Éc. Norm. Supér. 43 (2010), 761–810, arXiv:0906.4540, Corollary 5 and Remark 3), cubic Szegő equation: the solutions \(u^\varepsilon\) with the data \(e^{ix}+\varepsilon\) are all bounded in \(H^s\), \(s>\frac12\), for \(t\to\infty\), but \(\|u^\varepsilon(t^\varepsilon)\|_{H^s}\ge K(t^\varepsilon)^{2s-1}\) with \(t^\varepsilon\to\infty\) for \(\varepsilon\to0\). By scaling the same is true for arbitrarily small data.
- *Upper bounds that are uniform on balls.* D. Berti, F. Planchon, N. Tzvetkov, N. Visciglia (J. Differential Equations 430 (2025), 113202, arXiv:2407.17993, Theorem 1.2), \(iu_t+u_{xx}=|u|^{2p}u\) on the circle, integers \(p\ge2\), \(k\ge1\): \(\|u(t)\|_{H^k}\le C\|u(0)\|_{H^k}+Ct^{\frac{k-1}2+\varepsilon}\), where \(C\) depends only on \(k,p,\varepsilon\) and on a bound for \(\|u(0)\|_{H^1}\); if 3 does not divide \(k\), then \(\varepsilon=0\) is allowed. For \(p=2\) they recover with another proof a result of J. Bourgain (Ergodic Theory Dynam. Systems 24 (2004), 1331–1357, appendix; not read). V. Sohinger (Differential Integral Equations 24 (2011), 653–718, arXiv:1003.5705, Theorem 1.1): \(\|u(t)\|_{H^s}\le C(1+|t|)^{2s+}\|u(0)\|_{H^s}\) for \(iu_t+u_{xx}=|u|^{2k}u\), integers \(k\ge2\) and real \(s\ge1\), where \(C\) is a continuous function of the energy and the mass. For the quintic equation these are the upper bounds quoted after the Corollary.

**New, as far as I know:** Theorem 2 and the Corollary. I know no earlier theorem on growth from small data in \(H^\sigma\) for an equation \(iu_t+u_{xx}=f(|u|^2)u\) on the circle with a fixed \(f\) and a bound for the time. For other equations on the circle growth is known. Besides the works above these are J. Bourgain (Geom. Funct. Anal. 5 (1995), 105–140, Corollary 2) (L), one fixed Schrödinger equation and small data, but with a nonlinearity constructed for this purpose and without a bound for the time; and S. Kuksin (Geom. Funct. Anal. 7 (1997), 338–363) (L), large data.

The auditor made a separate literature search for the time bound on 22 December 2026 (`AUDIT-GROWTH-2-TIME.md`, section 6): papers that cite the relevant earlier work and full-text searches in OpenAlex, 23 queries of the arXiv listing (newest hit: 18 December 2026), and web searches. It found no earlier result of the kind just described. A search cannot exclude an unknown source.

The tools are standard: Schwartz–Zippel, divided differences for integer values of smooth functions, normal form of first order, conservation of mass and energy.

**Relation to the recorded questions.** The Corollary concerns bounds that are uniform for all data in a ball of \(H^\sigma\).

- *P152 (subpolynomial growth).* The question concerns every single solution for \(t\to\infty\), and the constant may depend on the datum: so X. Chen (arXiv:2612.24938v2, page 1) reports the display (5.10) of Bourgain's survey of 2000, which we could not read. The question is not decided by the Corollary, and the secondary sources for it speak of dimension two or higher. For the cubic equation on \(\mathbb T^2\) already Theorem 1 of Guardia and Kaloshin excludes a constant that does not depend on the datum; they remark that this does not contradict the conjecture. In the same preprint (an announcement, unrefereed) X. Chen claims for the cubic defocusing equation on \(\mathbb T^2\) one smooth solution with \(\log\|u(t_q)\|_{H^s}/\log t_q\to s-1\) along a sequence \(t_q\to\infty\), for every \(s>1\), and says that this disproves the conjecture. I did not check this claim.
- *P151 (true growth, unbounded orbits).* The sheet quotes a remark of Bourgain (Proc. Natl. Acad. Sci. USA 99 (2002), 15262–15268, section 9) (L) on "possible powerlike growth" for wave equations in dimension one: "No such examples are known for NLSs." I understand this as a remark on one solution for \(t\to\infty\). The Corollary is not such an example, because its solution depends on \(T\). The question on unbounded orbits is not decided either.
- *P122 (exponential growth).* The Corollary says nothing about it.

**Open.** Better exponents (the independent proof in `BLIND-GROWTH-TIME.md` has \(\frac{280\sigma-6}{\sigma-3}\) in place of \(b\)); a bound for the time for the nonlinearities with \(\varphi'(0)=\varphi''(0)=0\) in `GROWTH-3.md`; the range \(1<\sigma\le3\); equations with a cubic term; one solution with unbounded norm; everything else in [G, section 5].

**Remark (without (C3)).** If (C3) fails for a few relations \(n+n'+x\leftrightarrow y_1+y_2+y_3\), these terms are detuned in the resonant system: if \(I_n=|a_n|^2\), then the mode \(n\) rotates with the frequency \(6p_1^2-3p_2-6p_1I_n+4I_n^2\) by [G, (2.3)], so the outside modes and the low modes differ by about \(6p_1\approx18\nu J\). This suggests that such pair creation is not effective. It is not used here.

## 6. Sources

No result from the literature is used in the proofs, except for textbook facts (unique factorization and Gauss's lemma, Young's inequality for convolutions, Jensen's inequality, Gronwall's inequality in section 4). Read by me at the cited place, for sections 0 and 5 only:

- *Refereed; except for the Erratum I read the arXiv versions, not the journal versions.* Guardia–Kaloshin arXiv:1205.5188v1 (introduction, Theorem 1, Appendix C with Theorem 7) and the published Erratum (complete); Guardia–Haus–Procesi arXiv:1503.02468 (section 1.1 with Theorem 1.4); Berti–Planchon–Tzvetkov–Visciglia arXiv:2407.17993v2 (introduction, Theorem 1.2); Gérard–Grellier arXiv:0906.4540v1 (section 6.2 with Corollary 5 and Remark 3), arXiv:1110.5719v1 (introduction, Corollary 1, section 3) and arXiv:1508.06814v1 (Theorem 1 and Remark 1); Xu arXiv:1307.5284v3 (Theorem 1.3 and Remark 1.1); Thirouin arXiv:1710.01512v1 (Theorem 1); Giuliani arXiv:2009.04228 (Theorems 2.2 and 2.3); Maspero–Murgante arXiv:2408.01097 (Theorem 1.1, Lemma 6.8, end of section 6.3); Sohinger arXiv:1003.5705 (abstract, Theorem 1.1, remarks on the result of Bourgain).
- *Not refereed.* Langella–Maspero–Murgante–Terracina arXiv:2604.08343v2 (Theorem 1.2 and the first two comments after it); Cacchiò–Giuliani–Iandoli–Scandone arXiv:2609.37593v1 (abstract, Theorem 1.1); Bambusi–Guardia–Langella arXiv:2612.26677v1 (abstract, Theorems 1.1 and 1.2); X. Chen arXiv:2609.24930v2 (abstract) and arXiv:2612.24938v2 (page 1 and the beginning of page 2).

Not read by any of us: Bourgain 2004 (quoted from Berti–Planchon–Tzvetkov–Visciglia and from Sohinger) and Bourgain's survey of 2000. For the other literature see section 6 of `GROWTH.md`.

## 7. Sanity checks (not used in the proofs)

- `scripts/growth2_lemmaA.py`, `.out` (exact integers): Lemma 9. For \(J\le4\) and all configurations (up to 13 872 with equal signs, up to 222 530 with signs) \(F\) was evaluated at points with independent random coordinates of size \(10^{15}\), at most three points, and the evaluation stopped at the first point where \(F\) is not a perfect square. \(F\) is a perfect square at all three points for exactly \(5J\) configurations with equal signs \(+\), and for \(10J\) of the configurations with signs. In all these cases both roots are in \(\Lambda_*\), and all four signs are equal. For every other configuration \(F\) is not a perfect square already at the first point.
- `scripts/growth2_c3test.py`, `.out` (exact integers): relations at random points with small coordinates, 5 points in each of 12 cases. (C3) can fail at single points: with \(M_0=10^8\) there were 4 bad pairs for \(J=2\) with signs and 1 for \(J=3\) without signs; with \(M_0=10^6\), \(J=3\), 4 and 8; with \(M_0=10^5\), \(J=3\), 5 and 48. (C1) failed twice, for \(M_0=10^5\), \(J=3\), with signs. There was no failure for \(M_0=10^{10}\), \(J=4\). So the conditions are not automatic, and the exceptional points become rare for large \(M_0\), as in the proof of Proposition 12.
- `scripts/growth2_checks.py`, `.out` (46 checks): the identities (1.2), \(E_1E_2=2E_1E_3+2E_2E_3-3E_3^2\), the table in Lemma 9, the formulas in Lemma 9 (b) and (vii), the formula for \(h'''\) and the formula for \(64c_4^3F\) (symbolic); (1.10) and \(F\le H^2\) at random points of the box (exact integers); the numerical inequalities for the constants in Proposition 12, Lemma 14 and section 3 (exact fractions); the inequality \((y_3-y_0)^6\max|h'''|\ge6\) in the proof of Lemma 10 for 13 polynomials and 2316 quadruples of integers; (C1), (C2), (C3) at 139 random points of the box of Proposition 12 with \(R=3\), \(J\le4\) and with \(L=10^5\) instead of the much larger \(L\) there: no failure.

## 8. Changes after the frozen version of 17:09 UTC (sha256 70445884…)

Theorem 2, the Corollary and its proof, and the sections 1 to 4 are unchanged; the auditor found no error in them. Theorem 3 (section 4) is not needed any more, but it stays, so that the audited text remains as it was. The following changes come from `AUDIT-GROWTH-2-TIME.md`, section 8.

1. Head of the text: status after the audit and the independent proof.
2. After Theorem 2: the constant \(C\) is astronomically large (script `growth2_size.py` added).
3. "Comparison with the upper bounds": result of Bourgain mentioned; \(\varepsilon=0\) if 3 does not divide \(\sigma\); Sohinger's bound for all real \(\sigma\).
4. "What the Corollary does not say": example of the cubic Szegő equation (Gérard, Grellier 2010).
5. Section 5, "New": two sentences were wrong or out of date and are deleted. The first said that the searches for [G] found no growth theorem of this kind on the circle at all; but such theorems are known for other equations, and two of them are cited in [G] itself. The second said that there was no separate literature search for the time bound. They are replaced by the exact form of the claim and by the result of the auditor's search.
6. Section 5, "Known": works of Gérard and Grellier (2010, 2012, 2017), Xu, Thirouin, Giuliani, Maspero and Murgante, Langella et al. and Sohinger, and three preprints of 2026 added, with what they say about the time.
7. Section 5: the context of the expectation of Guardia, Haus and Procesi (data small only in \(L^2\)).
8. Section 5, "Relation to the recorded questions": Bourgain's remark of 2002, the constant in P152, Theorem 1 of Guardia and Kaloshin, and the unrefereed claim of X. Chen added.
9. Section 6: list of the sources that I read, brought up to date.
