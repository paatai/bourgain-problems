# Arbitrarily large growth of Sobolev norms for the quintic Schrödinger equation on the circle

Curated by Paata Ivanisvili

**Status: CLAIM; not audited, not reconstructed.** Written by an AI worker (Grok Build), 22 December 2026. The proof is self-contained: no theorem from the literature is used. The computations in section 7 are sanity checks and are not used.

## 0. Result

\(\mathbb T=\mathbb R/2\pi\mathbb Z\), \(u=\sum_nu_ne^{inx}\), \(\|u\|_{H^\sigma}^2=\sum_n(1+n^2)^\sigma|u_n|^2\). Let \(\varphi\) be real-valued and real analytic near \(0\in\mathbb R\) with
\[
\varphi'(0)=0,\qquad\varphi''(0)\ne0,
\]
and consider
\[
iu_t+u_{xx}=\varphi(|u|^2)u,\qquad x\in\mathbb T. \tag{NLS}
\]
The main example is \(\varphi(y)=\pm y^2\), the quintic equation \(iu_t+u_{xx}=\pm|u|^4u\).

**Theorem 1.** *Let \(\sigma>3\).*

(i) *For all \(0<\delta\le1\le K\) there are a trigonometric polynomial \(u_0\) and a time \(T>0\) such that the solution \(u\) of (NLS) with \(u(0)=u_0\) exists on \([0,T]\) and*
\[
\|u_0\|_{H^\sigma}\le\delta,\qquad\|u(T)\|_{H^\sigma}\ge K .
\]

(ii) *For every \(A>1\) there are \(C,\varepsilon_0>0\), depending only on \(\varphi,\sigma,A\), such that for every \(0<\varepsilon<\varepsilon_0\) there are a trigonometric polynomial \(u_0\) with \(\|u_0\|_{H^\sigma}\le\varepsilon\) and a time \(0<T\le C\varepsilon^{-4}\) such that the solution exists on \([0,T]\) and \(\|u(T)\|_{H^\sigma}\ge A\varepsilon\).*

*In (i) and (ii) one can choose \(u_0\) odd, and one can also choose \(u_0\) even. So the same holds for (NLS) on \([0,\pi]\) with Dirichlet and with Neumann conditions, if the norms are defined by the sine or cosine coefficients.*

"Solution" means a solution in \(C([0,T];\ell^1)\) (absolutely convergent Fourier series), see section 3; it is unique, and it is smooth in \(x\) because \(u_0\) is a trigonometric polynomial. In both parts \(\sum_n|u_n(t)|\) can be made as small as we like on \([0,T]\). The time \(\varepsilon^{-4}\) in (ii) is optimal: since \(H^\sigma\) is an algebra, for small \(\varepsilon\) the condition \(\|u_0\|_{H^\sigma}\le\varepsilon\) implies \(\|u(t)\|_{H^\sigma}\le A\varepsilon\) for \(|t|\le c\,\varepsilon^{-4}\), \(c=c(\varphi,\sigma,A)>0\) (Duhamel's formula).

**Idea.** The first non-trivial resonance of the circle has degree six: \(M'+g+g\leftrightarrow M+\alpha+\beta\), with equal sums and equal sums of squares. If the modes \(\alpha,\beta,g\) are low and carry the amplitude 1, then a small amplitude at the high frequency \(M\) moves to the higher frequency \(M'\) with a rate of order one. We use a long chain \(M_0<M_1<\dots<M_J\) of such resonances with different low modes. The small amplitude \(\eta\) then moves along the chain like a quantum particle on the path \(\{0,\dots,J\}\) with constant hopping rate: it travels a distance proportional to the time. The frequency at the end of the chain is much larger than at the beginning, and in \(H^\sigma\) with large \(\sigma\) the low modes do not count, because their frequencies are small. The set of modes is chosen so that it is closed under all resonances of degree six; then the resonant system on it is an explicit finite system. Its conservation laws control the low modes for all times, and a virial (positive commutator) identity gives the transport.

## 1. Chains of resonances

**1.1 Definitions.** Let \(J\ge1\). We use \(2J\) variables \(\xi_1,g_1,\dots,\xi_J,g_J\). Put \(M_0=1\) and for \(1\le r\le J\)
\[
P_r=M_{r-1}-g_r,\quad a_r=\frac{P_r}{\xi_r-1},\quad b_r=-\frac{P_r}{\xi_r},\quad M_r=M_{r-1}+a_r+b_r,\quad\alpha_r=g_r+a_r,\quad\beta_r=g_r+b_r . \tag{1.1}
\]
These are rational functions of the variables. The functions with index \(r\) depend only on the variables with index at most \(r\), \(M_{r-1}\) does not depend on \(\xi_r,g_r\), and \(P_r\) is not identically zero. The denominators are products of powers of \(\xi_j\) and \(\xi_j-1\). We have \(a_r+b_r=\frac{P_r}{\xi_r(\xi_r-1)}\), so
\[
a_rb_r=-P_r(a_r+b_r), \tag{1.2}
\]
and therefore
\[
M_r^2-M_{r-1}^2=2M_{r-1}(a_r+b_r)+(a_r+b_r)^2=2(M_{r-1}-P_r)(a_r+b_r)+a_r^2+b_r^2=2g_r(a_r+b_r)+a_r^2+b_r^2=\alpha_r^2+\beta_r^2-2g_r^2 .
\]
So
\[
M_r+2g_r=M_{r-1}+\alpha_r+\beta_r,\qquad M_r^2+2g_r^2=M_{r-1}^2+\alpha_r^2+\beta_r^2\qquad(1\le r\le J), \tag{1.3}
\]
\[
M_j=1+\sum_{r\le j}(\alpha_r+\beta_r-2g_r),\qquad M_j^2=1+\sum_{r\le j}(\alpha_r^2+\beta_r^2-2g_r^2)\qquad(0\le j\le J). \tag{1.4}
\]
Let \(\mathcal L\) be the set of the \(4J+1\) labels \(M_0,\dots,M_J\), \(\alpha_r,\beta_r,g_r\) (\(1\le r\le J\)), and let \(f_\ell\), \(\ell\in\mathcal L\), be the function with this name. For \(c=(c_\ell)\in\mathbb R^{\mathcal L}\) put \(s_r=\sum_{j\ge r}c_{M_j}\) (\(0\le r\le J\)) and
\[
p_r=c_{\alpha_r}+s_r,\qquad p_r'=c_{\beta_r}+s_r,\qquad p_r''=c_{g_r}-2s_r\qquad(1\le r\le J).
\]
We write \(s_r(c)\) etc. if necessary. By (1.4)
\[
\sum_\ell c_\ell f_\ell=s_0+\sum_r(p_r\alpha_r+p_r'\beta_r+p_r''g_r),\quad\sum_\ell c_\ell f_\ell^2=s_0+\sum_r(p_r\alpha_r^2+p_r'\beta_r^2+p_r''g_r^2),\quad\sum_\ell c_\ell=s_0+\sum_r(p_r+p_r'+p_r''). \tag{1.5}
\]

**Lemma 1.** *The \(3J+1\) functions \(1,\alpha_r,\beta_r,g_r\) are linearly independent over \(\mathbb R\), and the \(3J+1\) functions \(1,\alpha_r^2,\beta_r^2,g_r^2\) are linearly independent. So if \(\sum c_\ell f_\ell=0\) identically, or if \(\sum c_\ell f_\ell^2=0\) identically, then*
\[
s_0(c)=0,\quad p_r(c)=p_r'(c)=p_r''(c)=0\ (1\le r\le J),\quad\text{and}\quad\sum_\ell c_\ell=0 . \tag{1.6}
\]

*Proof.* Suppose there is a non-trivial linear relation between the functions of one of the two families. The coefficient of \(1\) cannot be the only non-zero one. Let \(i\) be the largest index that occurs with a non-zero coefficient. As a function of \(\xi_i\), \(\alpha_i=g_i+\frac{P_i}{\xi_i-1}\) has a simple pole at \(1\) and \(\beta_i=g_i-\frac{P_i}{\xi_i}\) has a simple pole at \(0\); \(\alpha_i^2\) and \(\beta_i^2\) have poles of order two there (\(P_i\) does not depend on \(\xi_i\) and is not identically zero); apart from this all functions in the relation are regular at both points. So the coefficients of \(\alpha_i,\beta_i\) (of \(\alpha_i^2,\beta_i^2\)) vanish. Then \(g_i\) (or \(g_i^2\)) is a linear combination of functions that do not depend on the variable \(g_i\), a contradiction. The second statement follows from (1.5). \(\square\)

For \(1\le r\le J\) let \(e^{(r)}\in\mathbb Z^{\mathcal L}\) be the vector with \(e_{M_r}=1\), \(e_{g_r}=2\), \(e_{M_{r-1}}=e_{\alpha_r}=e_{\beta_r}=-1\), and all other components 0. It belongs to the relation (1.3).

**Lemma 2.** *Let \(c\in\mathbb Z^{\mathcal L}\) satisfy (1.6), \(c\ne0\). Then \(\sum_\ell|c_\ell|\ge6\), and equality holds only if \(c=\pm e^{(r)}\) for some \(r\).*

*Proof.* By (1.6) \(c_{\alpha_r}=c_{\beta_r}=-s_r\), \(c_{g_r}=2s_r\) and \(c_{M_j}=s_j-s_{j+1}\) (\(0\le j\le J\)) with \(s_0=s_{J+1}=0\). So the \(s_r\) are integers, not all of them are zero, and
\[
\sum_\ell|c_\ell|=4\sum_{r=1}^J|s_r|+\sum_{j=0}^J|s_j-s_{j+1}|\ge4\sum_r|s_r|+2\max_r|s_r|\ge6 .
\]
Equality is possible only if \(\sum|s_r|=1\). Then \(s_r=\pm1\) for one \(r\), the others vanish, and \(c=\pm e^{(r)}\). \(\square\)

**Lemma 3.** *Let \(c,e\in\mathbb R^{\mathcal L}\), \(\sum_\ell c_\ell=1\), and suppose that*
\[
\Big(\sum_\ell e_\ell f_\ell\Big)^2=\sum_\ell c_\ell f_\ell^2\quad\text{identically.} \tag{1.7}
\]
*Then \(\sum_\ell e_\ell f_\ell=f_{\ell_*}\) or \(\sum_\ell e_\ell f_\ell=-f_{\ell_*}\) identically, for some \(\ell_*\in\mathcal L\). If \(e=c\), the sign is \(+\).*

*Proof.* Let \(S=\sum e_\ell f_\ell\). *Step 1: \(S=pf_{\ell_*}\) with a number \(p\) and some \(\ell_*\).* We write \(p_r,p_r',p_r''\) for the numbers belonging to \(e\), and \(q_r,q_r',q_r''\) for the numbers belonging to \(c\). If all these numbers vanish, then \(S=s_0(e)=s_0(e)M_0\). Otherwise let \(i\) be the largest index for which one of the six numbers is not zero. We omit the index \(i\) in \(p_i,p_i',p_i'',q_i,q_i',q_i'',a_i,b_i,g_i,P_i\). Put
\[
Q=s_0(e)+\sum_{r<i}(p_r\alpha_r+p_r'\beta_r+p_r''g_r),\quad D=s_0(c)+\sum_{r<i}(q_r\alpha_r^2+q_r'\beta_r^2+q_r''g_r^2),\quad L=Q+(p+p'+p'')g .
\]
\(Q\) and \(D\) do not depend on \(\xi_i\) and \(g_i\). Since \(\alpha_i=g+a\) and \(\beta_i=g+b\), (1.7) is the identity
\[
(L+pa+p'b)^2=D+(q+q'+q'')g^2+2g(qa+q'b)+qa^2+q'b^2 .
\]
As functions of \(\xi_i\), \(a\) has only a simple pole at \(1\), \(b\) only a simple pole at \(0\), and \(L,D,g,P\) are constant. The terms of order two at the poles give \(q=p^2\) and \(q'=p'^2\). By (1.2) the rest of the identity is
\[
2p\,(L-p'P-pg)\,a+2p'\,(L-pP-p'g)\,b+L^2-D-(q+q'+q'')g^2=0,
\]
and \(1,a,b\) are linearly independent functions of \(\xi_i\). So
\[
p\,(L-p'P-pg)=0,\qquad p'\,(L-pP-p'g)=0,\qquad L^2=D+(q+q'+q'')g^2 .
\]
- *\(p\ne0\) and \(p'\ne0\).* Then \(L=p'P+pg=pP+p'g\), so \((p'-p)(P-g)=0\). Since \(P-g=M_{i-1}-2g_i\) is not identically zero, \(p'=p\) and \(L=p(P+g)=pM_{i-1}\). Hence \(S=L+p(a+b)=p(M_{i-1}+a_i+b_i)=pM_i\).
- *\(p\ne0\) and \(p'=0\).* Then \(L=pg\) and \(S=L+pa=p\alpha_i\).
- *\(p=0\) and \(p'\ne0\).* In the same way \(S=p'\beta_i\).
- *\(p=p'=0\).* Then \(q=q'=0\), \(L=Q+p''g_i\) and \(L^2=D+q''g_i^2\). Comparing the powers of \(g_i\) we get \(p''^2=q''\) and \(2Qp''=0\). Since \((p'',q'')\ne(0,0)\), \(p''\ne0\), so \(Q=0\) and \(S=p''g_i\).

*Step 2: \(p=\pm1\).* We have \(\sum_\ell c_\ell f_\ell^2=S^2=p^2f_{\ell_*}^2\). By Lemma 1, applied to the vector \(c-p^2\delta_{\ell_*}\), \(\sum c_\ell=p^2\), so \(p^2=1\). If \(e=c\), then \(\sum_\ell c_\ell f_\ell=pf_{\ell_*}\), and Lemma 1, applied to \(c-p\,\delta_{\ell_*}\), gives \(p=\sum c_\ell=1\). \(\square\)

**1.2 Integer modes.** A *relation* consists of two triples of integers, the left entries \(n_1,n_2,n_3\) and the right entries \(n_1',n_2',n_3'\), with
\[
n_1+n_2+n_3=n_1'+n_2'+n_3',\qquad n_1^2+n_2^2+n_3^2=n_1'^2+n_2'^2+n_3'^2 . \tag{1.8}
\]

**Lemma 4.** *There are finitely many polynomials in \(\xi_1,g_1,\dots,\xi_J,g_J\), none of them identically zero, such that the following holds at every rational point with \(\xi_1,\dots,\xi_J>1\) at which none of them vanishes. The \(8J+2\) numbers \(\pm f_\ell\) are pairwise different. Let \(d\ge1\) be an integer such that all \(df_\ell\) are integers, let \(\Lambda=\{df_\ell:\ell\in\mathcal L\}\), and let \(\Lambda_*=\Lambda\) or \(\Lambda_*=\Lambda\cup(-\Lambda)\). Then:*

(C1) *If five of the six entries of a relation are in \(\Lambda_*\), then so is the sixth one.*

(C2) *If all entries of a relation are in \(\Lambda_*\), then either the right entries are a permutation of the left entries, or there are \(r\in\{1,\dots,J\}\) and a sign \(\theta\in\{1,-1\}\) such that one of the two triples is a permutation of \(\theta d\,(M_r,g_r,g_r)\) and the other one is a permutation of \(\theta d\,(M_{r-1},\alpha_r,\beta_r)\); here \(\theta=1\) if \(\Lambda_*=\Lambda\). Conversely, all these are relations.*

*Proof.* "We put a function on the list" means that its numerator is one of the polynomials; the denominators do not vanish for \(\xi_r>1\). We put on the list: the functions \(f_\ell-f_{\ell'}\) (\(\ell\ne\ell'\)) and \(f_\ell+f_{\ell'}\) (all \(\ell,\ell'\)), which are not identically zero (for \(f_\ell-f_{\ell'}\) this follows from Lemmas 1 and 2, because the coefficient vector is not zero and \(\sum|c_\ell|=2<6\); for \(f_\ell+f_{\ell'}\) from Lemma 1, because \(\sum c_\ell=2\ne0\)); all functions \((\sum e_\ell f_\ell)^2-\sum c_\ell f_\ell^2\) with integers \(c_\ell,e_\ell\), \(\sum c_\ell=1\), \(\sum|c_\ell|\le5\), \(\sum|e_\ell|\le5\), which are not identically zero; and all functions \(\sum e_\ell f_\ell\), \(\sum c_\ell f_\ell^2\) with integers, \(\sum|e_\ell|\le6\), \(\sum|c_\ell|\le6\), which are not identically zero. These are finitely many. Fix a point as in the lemma. Then the numbers \(\pm f_\ell\) are pairwise different (\(f_\ell\neq-f_\ell\) because \(2f_\ell\ne0\)), so every element of \(\Lambda_*\) is \(\theta df_\ell\) with a unique label \(\ell\) and a unique sign \(\theta\).

(C1) Relations remain relations if left and right are exchanged and if the entries of a triple are permuted. So we may assume that \(n_3'\) is the sixth entry. Let \(c_\ell\) be the number of left entries with label \(\ell\) minus the number of entries among \(n_1',n_2'\) with label \(\ell\), and let \(e_\ell\) be the sum of the signs of the left entries with label \(\ell\) minus the sum of the signs of the entries among \(n_1',n_2'\) with label \(\ell\). Then \(\sum c_\ell=3-2=1\), \(\sum|c_\ell|\le5\), \(\sum|e_\ell|\le5\), \(n_3'=d\sum e_\ell f_\ell\) and \(n_3'^2=d^2\sum c_\ell f_\ell^2\). So \((\sum e_\ell f_\ell)^2-\sum c_\ell f_\ell^2\) vanishes at our point. It is not on the list, so it is identically zero. By Lemma 3 \(n_3'=\pm df_{\ell_*}\), and if \(\Lambda_*=\Lambda\) then all signs are \(+\), \(e=c\), and \(n_3'=df_{\ell_*}\). So \(n_3'\in\Lambda_*\).

(C2) For \(\theta=\pm1\) let \(v^\theta_\ell\) be the number of left entries equal to \(\theta df_\ell\) minus the number of right entries equal to \(\theta df_\ell\). Put \(c=v^{+}+v^{-}\) and \(e=v^{+}-v^{-}\). By (1.8) \(\sum e_\ell f_\ell=0\) and \(\sum c_\ell f_\ell^2=0\) at our point. These functions are not on the list, so they vanish identically. By Lemma 1 \(c\) and \(e\) satisfy (1.6). (1.6) is a system of linear equations, so \(v^{+}=\frac12(c+e)\) and \(v^{-}=\frac12(c-e)\) satisfy it too. They are integer vectors, and \(\sum|v^{+}_\ell|+\sum|v^{-}_\ell|\le6\). By Lemma 2 there are two cases. If \(v^{+}=v^{-}=0\), then the right entries are a permutation of the left ones. Otherwise exactly one of the two vectors is not zero, say \(v^\theta\), and \(v^\theta=\pm e^{(r)}\). Then \(\sum|v^\theta_\ell|=6\), so no number occurs on both sides, the left triple is given by the positive part of \(v^\theta\) and the right triple by the negative part. This is the assertion. The converse is (1.3). \(\square\)

**Lemma 5.** *For all integers \(J,R\ge1\) there is a rational point as in Lemma 4 with*
\[
|\alpha_r|,|\beta_r|,|g_r|\le\frac2R\quad(1\le r\le J),\qquad M_j>0,\quad M_j^2\ge1+\frac j{2R^2}\quad(0\le j\le J). \tag{1.9}
\]

*Proof.* Consider the point defined recursively by \(g_r=0\), \(\xi_r=1+RM_{r-1}\). There \(P_r=M_{r-1}\), \(\alpha_r=a_r=\frac1R\), \(\beta_r=b_r=-\frac{M_{r-1}}{1+RM_{r-1}}\in(-\frac1R,0)\), \(M_r=M_{r-1}+\frac1{R(1+RM_{r-1})}>M_{r-1}\ge1\), and \(M_r^2=M_{r-1}^2+\alpha_r^2+\beta_r^2>M_{r-1}^2+\frac1{R^2}\). So \(M_j^2\ge1+\frac j{R^2}\), and at this point all inequalities in (1.9) for \(r,j\ge1\) hold strictly, and \(\xi_r>1\). All functions are continuous there, so the inequalities hold in a neighbourhood. The zero set of a non-zero polynomial is closed and has no interior points. So the neighbourhood contains a rational point at which none of the polynomials of Lemma 4 vanishes. \(\square\)

## 2. The resonant system on a chain

**2.1 The equations.** For \(a=(a_n)\in\ell^1(\mathbb Z)\) let
\[
\mathcal R(a)_n=\sum a_{n_1}a_{n_2}a_{n_3}\bar a_{n_1'}\bar a_{n_2'}\qquad(n\in\mathbb Z), \tag{2.1}
\]
where the sum is over all \((n_1,n_2,n_3,n_1',n_2')\in\mathbb Z^5\) such that \((n_1,n_2,n_3;n_1',n_2',n)\) is a relation. Then \(\|\mathcal R(a)\|_1\le\|a\|_1^5\) (norm of \(\ell^1\)). For \(\mu\ne0\) consider the *resonant system*
\[
i\dot a=\mu\,\mathcal R(a). \tag{2.2}
\]

Fix \(J\), a point as in Lemma 4, \(d\) and \(\Lambda\). We treat three cases at the same time.

- *General data:* \(\nu=1\), \(\Lambda_*=\Lambda\).
- *Even and odd data:* \(\nu=2\), \(\Lambda_*=\Lambda\cup(-\Lambda)\), \(\epsilon=1\) or \(\epsilon=-1\), and we consider only sequences with \(a_{-n}=\epsilon a_n\) for all \(n\).

If \(a\) has its support in \(\Lambda_*\), then so has \(\mathcal R(a)\), by (C1). The relations are invariant under \(n\mapsto-n\), so \(a_{-n}=\epsilon a_n\) implies \(\mathcal R(a)_{-n}=\epsilon^5\mathcal R(a)_n=\epsilon\mathcal R(a)_n\). So (2.2) is an ordinary differential equation on the finite-dimensional space of these sequences. We write
\[
z_j=a_{dM_j}\ (0\le j\le J),\qquad B_r=a_{d\alpha_r},\quad C_r=a_{d\beta_r},\quad D_r=a_{dg_r}\ (1\le r\le J),
\]
\[
\Gamma_r=B_rC_r\bar D_r^{\,2}\ (1\le r\le J),\qquad\Gamma_0=\Gamma_{J+1}=0,\quad z_{-1}=z_{J+1}=0,
\]
\(p_1=\sum_{n\in\Lambda_*}|a_n|^2\), \(p_2=\sum_{n\in\Lambda_*}|a_n|^4\). By (C2)
\[
\begin{aligned}
\mathcal R(a)_{dM_j}&=\omega(z_j)z_j+6\,\Gamma_jz_{j-1}+6\,\bar\Gamma_{j+1}z_{j+1},\\
\mathcal R(a)_{d\alpha_r}&=\omega(B_r)B_r+6\,z_r\bar z_{r-1}D_r^2\bar C_r,\\
\mathcal R(a)_{d\beta_r}&=\omega(C_r)C_r+6\,z_r\bar z_{r-1}D_r^2\bar B_r,\\
\mathcal R(a)_{dg_r}&=\omega(D_r)D_r+12\,\bar z_rz_{r-1}B_rC_r\bar D_r,
\end{aligned}
\qquad\omega(y):=6p_1^2-3p_2-6p_1|y|^2+4|y|^4 . \tag{2.3}
\]
*Proof of (2.3).* We count the tuples in (2.1) for \(n\in\Lambda\).

*Non-trivial relations.* Since \(n\in\Lambda\) and \(n\notin-\Lambda\), the sign in (C2) is \(\theta=1\). Let \(n=dM_j\). If the right triple is a permutation of \(d(M_j,g_j,g_j)\) (\(j\ge1\)), then \(n_1'=n_2'=dg_j\), and there are 6 possibilities for the left triple; if it is a permutation of \(d(M_j,\alpha_{j+1},\beta_{j+1})\) (\(j<J\)), there are 2 possibilities for \((n_1',n_2')\) and 3 for the left triple, a permutation of \(d(M_{j+1},g_{j+1},g_{j+1})\). For \(n=d\alpha_r\) there are 2 possibilities for \((n_1',n_2')\), the orderings of \(d(M_{r-1},\beta_r)\), and 3 for the left triple; the same for \(d\beta_r\). For \(n=dg_r\) there are 2 possibilities for \((n_1',n_2')\), the orderings of \(d(M_r,g_r)\), and 6 for the left triple.

*Trivial relations.* The left triple is a permutation of \((n_1',n_2',n)\). Put \(I_m=|a_m|^2\). The multisets \(\{n,m,m'\}\) with different \(n,m,m'\) contribute \(6\cdot2\,I_mI_{m'}\), \(\{n,m,m\}\) with \(m\neq n\) contributes \(3I_m^2\), \(\{n,n,m\}\) with \(m\ne n\) contributes \(3\cdot2\,I_nI_m\), and \(\{n,n,n\}\) contributes \(I_n^2\), each multiplied by \(a_n\). With \(p=p_1-I_n\) and \(p'=p_2-I_n^2\) the sum is \(6(p^2-p')+3p'+6I_np+I_n^2=6p_1^2-3p_2-6p_1I_n+4I_n^2\). \(\square\)

**2.2 Transport along the chain.**

**Proposition 6.** *Let \(\mu=1\), \(J\ge5\) and \(0<\eta\le\frac1{40J}\). Let \(a\) be the solution of (2.2) with*
\[
B_r(0)=C_r(0)=D_r(0)=1\ (1\le r\le J),\qquad z_0(0)=\eta,\qquad z_j(0)=0\ (1\le j\le J).
\]
*It exists for all times, \(\sum_{j=0}^J|z_j(t)|^2=\eta^2\) for all \(t\), and at the time \(t_*=\frac J{80}\)*
\[
\sum_{j=0}^Jj\,|z_j(t_*)|^2\ge\frac J{200}\,\eta^2 . \tag{2.4}
\]

*Proof.* Note that \(\eta^2\le\frac1{40000}\) and \(J^2\eta^2\le\frac1{1600}\).

*Step 1: conservation laws.* If \(i\dot y=\omega y+F\) with real \(\omega\), then \(\frac d{dt}|y|^2=2\,\mathrm{Im}(\bar yF)\). Put \(Y_r=12\,\mathrm{Im}(\Gamma_rz_{r-1}\bar z_r)\) and \(Y_0=Y_{J+1}=0\). By (2.3)
\[
\tfrac d{dt}|z_j|^2=Y_j-Y_{j+1},\qquad\tfrac d{dt}|B_r|^2=\tfrac d{dt}|C_r|^2=-Y_r,\qquad\tfrac d{dt}|D_r|^2=2Y_r .
\]
Let \(T_r=\sum_{j\ge r}|z_j|^2\) for \(1\le r\le J+1\) (so \(T_{J+1}=0\)). Then \(\dot T_r=Y_r\) and \(T_r(0)=0\) for \(1\le r\le J\). So for all times
\[
\sum_j|z_j|^2=\eta^2,\qquad|B_r|^2=|C_r|^2=1-T_r,\qquad|D_r|^2=1+2T_r,\qquad0\le T_r\le\eta^2, \tag{2.5}
\]
and \(p_1=\nu(3J+\eta^2)\) is constant. In particular the solution is bounded and exists for all times. Moreover \(|\Gamma_r|=h(T_r)\) with \(h(T)=(1-T)(1+2T)=1+T-2T^2\). For \(0\le T\le\frac14\) we have \(0\le h'(T)=1-4T\le1\) and \(1\le h(T)\le1+T\). So
\[
1\le|\Gamma_r|\le1+\eta^2 . \tag{2.6}
\]

*Step 2: the variation of \(\Gamma_r\).* Let \(\varpi(I)=4I^2-6p_1I\), so that \(\omega(y)=6p_1^2-3p_2+\varpi(|y|^2)\). From (2.3)
\[
\dot\Gamma_r=2i\big(\varpi(1+2T_r)-\varpi(1-T_r)\big)\Gamma_r+iz_r\bar z_{r-1}\Big(24|B_r|^2|C_r|^2|D_r|^2-6|D_r|^4(|B_r|^2+|C_r|^2)\Big).
\]
Since \(\varpi(I)-\varpi(I')=(I-I')(4(I+I')-6p_1)\) and \(0\le4(2+T_r)\le6p_1\), the modulus of the first term is at most \(2\cdot3T_r\cdot6p_1|\Gamma_r|\). The bracket in the second term is \(h(T_r)\big(24(1-T_r)-12(1+2T_r)\big)=12\,h(T_r)h'(T_r)\), and \(|z_r\bar z_{r-1}|\le\frac12\eta^2\). With \(p_1\le6J+2\eta^2\) and \(J\ge5\)
\[
|\dot\Gamma_r|\le(36p_1+6)(1+\eta^2)\eta^2\le218\,J\eta^2 . \tag{2.7}
\]

*Step 3: operators.* On \(\mathbb C^{J+1}\) with the inner product \(\langle y,z\rangle=\sum_{j=0}^J\bar y_jz_j\) let
\[
(\mathsf Sz)_j=\bar\Gamma_{j+1}z_{j+1},\quad(\mathsf S^*z)_j=\Gamma_jz_{j-1},\quad(\mathsf Xz)_j=jz_j,\quad(\mathsf Ez)_j=\varpi(|z_j|^2)z_j,\quad\mathsf K=6(\mathsf S+\mathsf S^*),\quad\mathsf V=6i(\mathsf S-\mathsf S^*).
\]
(\(\mathsf E\) is the diagonal matrix with the entries \(\varpi(|z_j(t)|^2)\) along our solution.) \(\mathsf S^*\) is the adjoint of \(\mathsf S\), and \(\mathsf K,\mathsf V,\mathsf X,\mathsf E\) are Hermitian. By (2.3) \(z=(z_0,\dots,z_J)\) satisfies
\[
i\dot z=(\omega_c+\mathsf E+\mathsf K)z,\qquad\omega_c=6p_1^2-3p_2\in\mathbb R .
\]
So for every \(C^1\) family of Hermitian matrices \(\mathsf B(t)\)
\[
\tfrac d{dt}\langle z,\mathsf Bz\rangle=\langle z,\big(i[\mathsf E+\mathsf K,\mathsf B]+\dot{\mathsf B}\big)z\rangle . \tag{2.8}
\]
Bounds: by (2.6) \(\|\mathsf S\|=\max|\Gamma_r|\le1+\eta^2\), so \(\|\mathsf K\|,\|\mathsf V\|\le12(1+\eta^2)\le12.01\). By (2.7) \(\|\dot{\mathsf K}\|,\|\dot{\mathsf V}\|\le12\cdot218J\eta^2=2616J\eta^2\). For \(0\le I\le\eta^2\) we have \(|\varpi(I)|\le6p_1I\), so \(\|\mathsf E\|\le6p_1\eta^2\le36.01J\eta^2\).

Commutators: \([\mathsf S,\mathsf X]=\mathsf S\), \([\mathsf S^*,\mathsf X]=-\mathsf S^*\), so \(i[\mathsf K,\mathsf X]=\mathsf V\). \(\mathsf S\mathsf S^*\) and \(\mathsf S^*\mathsf S\) are diagonal with the entries \(|\Gamma_{j+1}|^2\) and \(|\Gamma_j|^2\). So
\[
i[\mathsf K,\mathsf V]=-36[\mathsf S+\mathsf S^*,\mathsf S-\mathsf S^*]=72[\mathsf S,\mathsf S^*]=72\,\mathrm{diag}\big(|\Gamma_{j+1}|^2-|\Gamma_j|^2\big), \tag{2.9}
\]
\[
\mathsf V^2+\mathsf K^2=36\big((\mathsf S+\mathsf S^*)^2-(\mathsf S-\mathsf S^*)^2\big)=72(\mathsf S\mathsf S^*+\mathsf S^*\mathsf S)=72\,\mathrm{diag}\big(|\Gamma_{j+1}|^2+|\Gamma_j|^2\big)\ge72, \tag{2.10}
\]
because for every \(0\le j\le J\) at least one of the numbers \(j,j+1\) is in \(\{1,\dots,J\}\), and by (2.6).

*Step 4: the virial identity.* Let \(\mathcal X(t)=\langle z,\mathsf X^2z\rangle=\sum_jj^2|z_j|^2\). \(\mathsf E\) commutes with \(\mathsf X\), so by (2.8) \(\mathcal X'=\langle z,(\mathsf X\mathsf V+\mathsf V\mathsf X)z\rangle\) and
\[
\mathcal X''=\big\langle z,\big(2\mathsf V^2+\mathsf X\,i[\mathsf K,\mathsf V]+i[\mathsf K,\mathsf V]\,\mathsf X+\mathsf X\mathsf N+\mathsf N\mathsf X\big)z\big\rangle,\qquad\mathsf N=i[\mathsf E,\mathsf V]+\dot{\mathsf V} . \tag{2.11}
\]
We estimate the terms from below for \(0\le t\le t_*=\frac J{80}\).

(a) By (2.10) \(\langle z,\mathsf V^2z\rangle\ge72\eta^2-\|\mathsf Kz\|^2\). At \(t=0\) we have \(\Gamma_1=1\) and \(\mathsf Kz=6\eta\mathbf e_1\) (unit vector), so \(\|\mathsf Kz(0)\|^2=36\eta^2\). By (2.8) with \(\mathsf B=\mathsf K^2\)
\[
\Big|\tfrac d{dt}\|\mathsf Kz\|^2\Big|\le\big(2\|\mathsf E\|\|\mathsf K\|^2+2\|\mathsf K\|\|\dot{\mathsf K}\|\big)\eta^2\le(2\cdot36.01\cdot144.25+2\cdot12.01\cdot2616)J\eta^4\le73300\,J\eta^4 .
\]
So \(\|\mathsf Kz\|^2\le36\eta^2+73300J\eta^4t_*\le36\eta^2+917J^2\eta^4\), and \(2\langle z,\mathsf V^2z\rangle\ge72\eta^2-1834J^2\eta^4\).

(b) By (2.9) the second and the third term together are \(144\sum_jj(|\Gamma_{j+1}|^2-|\Gamma_j|^2)|z_j|^2\). For \(1\le j\le J-1\), \(\big||\Gamma_{j+1}|^2-|\Gamma_j|^2\big|=|h(T_{j+1})^2-h(T_j)^2|\le2(1+\eta^2)|T_{j+1}-T_j|=2(1+\eta^2)|z_j|^2\le2.01\eta^2\). So these terms contribute at least \(-144\cdot2.01\,J\eta^4\ge-290J\eta^4\ge-58J^2\eta^4\). The term \(j=J\) is \(-144J|\Gamma_J|^2|z_J|^2\ge-145J|z_J|^2\).

(c) \(z_J\) is very small. Let \(\mathsf U(t)=\exp(-i\int_0^t(\omega_c+\mathsf E)dt')\), a diagonal unitary matrix, and \(y=\mathsf U^{-1}z\). Then \(i\dot y=\tilde{\mathsf K}y\) with \(\tilde{\mathsf K}=\mathsf U^{-1}\mathsf K\mathsf U\), \(\|\tilde{\mathsf K}\|\le12.01\), and only the entries of \(\tilde{\mathsf K}\) next to the diagonal are not zero. In the Picard series \(y(t)=\sum_{n\ge0}(-i)^n\int_{t>t_1>\dots>t_n>0}\tilde{\mathsf K}(t_1)\cdots\tilde{\mathsf K}(t_n)\,\eta\mathbf e_0\,dt_n\cdots dt_1\) the terms with \(n<J\) have no component with index \(J\). So, with \(n!\ge(n/e)^n\) and \(12.01\,t_*\,e\le0.4081\,J\),
\[
|z_J(t)|=|y_J(t)|\le\eta\sum_{n\ge J}\frac{(12.01\,t_*)^n}{n!}\le\eta\sum_{n\ge J}\Big(\frac{0.4081\,J}n\Big)^n\le\eta\,\frac{0.4081^J}{1-0.4081} .
\]
Hence \(145J|z_J|^2\le145\cdot2.855\cdot J\cdot0.1666^J\,\eta^2\le0.3\,\eta^2\) for \(J\ge5\) (the value at \(J=5\) is less than \(0.27\), and \(J\,0.1666^J\) decreases).

(d) \(\mathsf N\) is Hermitian and \(\|\mathsf N\|\le2\|\mathsf E\|\|\mathsf V\|+\|\dot{\mathsf V}\|\le(2\cdot36.01\cdot12.01+2616)J\eta^2\le3481J\eta^2\). So the last two terms in (2.11) are at least \(-2\|\mathsf Xz\|\|\mathsf N\|\|z\|\ge-2J\eta\cdot3481J\eta^2\cdot\eta=-6962J^2\eta^4\).

Altogether, since \(J^2\eta^2\le\frac1{1600}\),
\[
\mathcal X''\ge72\eta^2-(1834+58+6962)J^2\eta^4-0.3\eta^2\ge72\eta^2-5.6\eta^2-0.3\eta^2\ge64\eta^2\qquad(0\le t\le t_*).
\]
Since \(\mathsf Xz(0)=0\), \(\mathcal X(0)=0\) and \(\mathcal X'(0)=2\,\mathrm{Re}\langle\mathsf Xz(0),\mathsf Vz(0)\rangle=0\). So \(\mathcal X(t_*)\ge32\eta^2t_*^2=\frac{J^2\eta^2}{200}\). Finally \(j^2\le Jj\) gives \(\sum_jj|z_j(t_*)|^2\ge\frac1J\mathcal X(t_*)\ge\frac{J\eta^2}{200}\). \(\square\)

**2.3 Other values of \(\mu\).** Let \(a\) be the solution in Proposition 6. Since \(\mathcal R(\bar a)=\overline{\mathcal R(a)}\), the function \(a^{(\mu)}(\tau)=a(\mu\tau)\) for \(\mu>0\), and \(a^{(\mu)}(\tau)=\overline{a(|\mu|\tau)}\) for \(\mu<0\), solves (2.2) with this \(\mu\) and has the same (real) initial value. So (2.4) holds for \(a^{(\mu)}\) at the time
\[
\tau_*=\frac J{80|\mu|} . \tag{2.12}
\]

## 3. Approximation by the resonant system

Replacing \(u\) by \(e^{i\varphi(0)t}u\) we may assume \(\varphi(0)=0\). Then \(\varphi(y)=\mu y^2+\sum_{j\ge3}\varphi_jy^j\) with \(\mu=\frac12\varphi''(0)\ne0\). Fix \(r_\varphi\in(0,1]\) with \(\sum_{j\ge3}|\varphi_j|(2r_\varphi)^{2j}<\infty\). We write \(\|\cdot\|_1\) for the norm of \(\ell^1(\mathbb Z)\), also for the sequence of the Fourier coefficients of a function; \(\|uv\|_1\le\|u\|_1\|v\|_1\).

*Dilation.* Let \(k\ge1\) be an integer. If \(U(t,\theta)\) solves
\[
iU_t+k^2U_{\theta\theta}=\varphi(|U|^2)U, \tag{3.1}
\]
then \(u(t,x)=U(t,kx)\) solves (NLS), \(u_{km}=U_m\), and the other \(u_n\) vanish.

*Local theory.* The linear group of (3.1) is isometric in \(\ell^1\), and the nonlinearity is Lipschitz on \(\{\|U\|_1\le r_\varphi\}\). So for \(\|U(0)\|_1<r_\varphi/2\) there is a unique solution in \(C(I;\ell^1)\), and it can be continued as long as \(\|U(t)\|_1<r_\varphi/2\). If \(U(0)\) is a trigonometric polynomial, then \(\sum(1+|m|)^\sigma|U_m(t)|\) stays bounded on every compact interval of existence, for every \(\sigma>0\): for \(W\ge1\) the weight \(w_m=\min((1+|m|)^\sigma,W)\) satisfies \(w_{m_1+\dots+m_q}\le q^\sigma\sum_iw_{m_i}\), so Gronwall's inequality gives a bound for \(\sum w_m|U_m(t)|\) that does not depend on \(W\), and \(W\to\infty\). So the solution is smooth in \(x\).

**Proposition 7.** *Let \(a:[0,\tau_*]\to\ell^1(\mathbb Z)\) be a \(C^1\) solution of (2.2) with support in a finite set. There are \(\varrho_0,C>0\), which depend only on \(\varphi\), \(\tau_*\) and \(\sup\|a\|_1\), such that for all integers \(k\ge1\) and \(0<\varrho\le\varrho_0\) the solution \(U\) of (3.1) with \(U(0)=\varrho\,a(0)\) exists on \([0,\varrho^{-4}\tau_*]\) and*
\[
\sum_m\big|U_m(t)-e^{-ik^2m^2t}\varrho\,a_m(\varrho^4t)\big|\le C\varrho^3\qquad(0\le t\le\varrho^{-4}\tau_*).
\]

*Proof.* In this proof \(C\) depends only on the quantities in the proposition. Put \(V_m(t)=e^{ik^2m^2t}U_m(t)\). By Duhamel's formula \(V\) is in \(C^1\) with values in \(\ell^1\), and
\[
iV'=\mu\,\mathcal R(V)+\mu\,\mathcal N(t,V)+\mathcal W(t,V),\qquad\mathcal N(t,V)_m=\sum e^{ik^2\Omega t}V_{n_1}V_{n_2}V_{n_3}\bar V_{n_1'}\bar V_{n_2'},
\]
where the sum is over all \(n_1+n_2+n_3=n_1'+n_2'+m\) with \(\Omega:=m^2+n_1'^2+n_2'^2-n_1^2-n_2^2-n_3^2\ne0\), and \(\|\mathcal W(t,V)\|_1\le C\|V\|_1^7\) for \(\|V\|_1\le r_\varphi\). So \(\|V'\|_1\le C\|V\|_1^5\). The function \(b(t)=\varrho a(\varrho^4t)\) satisfies \(ib'=\mu\mathcal R(b)\), because \(\mathcal R\) is homogeneous of degree 5. Let \(A_0=1+\sup\|a\|_1\), and let \([0,T')\) be the largest interval in \([0,\varrho^{-4}\tau_*]\) on which the solution exists and \(\|V\|_1<2A_0\varrho\); we assume \(2A_0\varrho_0<r_\varphi/2\). For \(0\le t<T'\):

- \(\int_0^t\|\mathcal W\|_1dt'\le C\varrho^{-4}\varrho^7=C\varrho^3\).
- In \(\int_0^t\mathcal N\,dt'\) we integrate each term by parts. Since \(|k^2\Omega|\ge1\), and by the product rule, the \(\ell^1\) norm of the integral is at most \(2\sup\|V\|_1^5+5t\sup\|V\|_1^4\sup\|V'\|_1\le C\varrho^5+C\varrho^{-4}\varrho^{9}\le C\varrho^5\).
- \(\|\mathcal R(V)-\mathcal R(b)\|_1\le C\varrho^4\|V-b\|_1\).

So \(\|V(t)-b(t)\|_1\le C\varrho^3+C\varrho^4\int_0^t\|V-b\|_1dt'\), and Gronwall's inequality gives \(\|V(t)-b(t)\|_1\le C\varrho^3\), because \(\varrho^4t\le\tau_*\). For small \(\varrho\) this implies \(\|V\|_1\le(A_0-1)\varrho+C\varrho^3\le A_0\varrho\) on \([0,T')\). So the solution exists on the whole interval \([0,\varrho^{-4}\tau_*]\), and the estimate holds there. \(\square\)

## 4. Proof of Theorem 1

Let \(\sigma>3\) and \(A\ge1\). All choices in the next paragraph depend only on \(\varphi,\sigma,A\) (and on the case: general, even, odd).

*The chain.* Choose an integer \(N\ge1\) with \((1+N)^\sigma\ge2^{\sigma+2}A^2\). For an integer \(R\ge1\) put
\[
J=400NR^2,\qquad\eta=\frac1{40J} .
\]
Then
\[
\frac{3J(2/R)^{2\sigma}}{\eta^2}=4800\,J^3\,4^\sigma R^{-2\sigma}=4800\,(400N)^3\,4^\sigma R^{6-2\sigma},
\]
and since \(\sigma>3\), we can fix \(R\) so large that
\[
3J\Big(\frac2R\Big)^{2\sigma}\le\eta^2 . \tag{4.1}
\]
Fix a rational point as in Lemma 5 for these \(J,R\), and \(d,\Lambda,\Lambda_*,\nu\) as in section 2. Let \(a\) be the solution of (2.2) with \(\mu=\frac12\varphi''(0)\) and the initial values of Proposition 6 (and \(a_{-n}=\epsilon a_n\) if \(\nu=2\)), and \(\tau_*\) as in (2.12). Let \(z_j=a_{dM_j}(\tau_*)\). By Jensen's inequality for the convex function \(y\mapsto y^\sigma\) and the weights \(|z_j|^2/\eta^2\), whose sum is 1, by (1.9) and by (2.4)
\[
\sum_jM_j^{2\sigma}|z_j|^2\ge\eta^2\Big(\sum_jM_j^2\frac{|z_j|^2}{\eta^2}\Big)^\sigma\ge\eta^2\Big(1+\frac1{2R^2}\sum_jj\frac{|z_j|^2}{\eta^2}\Big)^\sigma\ge\eta^2\Big(1+\frac J{400R^2}\Big)^\sigma=(1+N)^\sigma\eta^2 . \tag{4.2}
\]

*The solution.* Let \(\varrho_0,C\) be as in Proposition 7. For \(k\ge1\) and \(0<\varrho\le\varrho_0\) let \(U\) be the solution in Proposition 7, \(u(t,x)=U(t,kx)\) and \(T=\varrho^{-4}\tau_*\). \(u(0)\) is a trigonometric polynomial, and it is even (odd) if \(\nu=2\) and \(\epsilon=1\) (\(\epsilon=-1\)).

*The norm at the time 0.* The elements of \(\Lambda_*\) are non-zero integers, so \(1+k^2m^2\le2k^2m^2\) for \(m\in\Lambda_*\). By (1.9) and (4.1)
\[
\|u(0)\|_{H^\sigma}^2=\varrho^2\sum_{m\in\Lambda_*}(1+k^2m^2)^\sigma|a_m(0)|^2\le\nu\,2^\sigma(kd)^{2\sigma}\varrho^2\Big(\sum_r\big(|\alpha_r|^{2\sigma}+|\beta_r|^{2\sigma}+|g_r|^{2\sigma}\big)+\eta^2\Big)\le\nu\,2^{\sigma+1}(kd)^{2\sigma}\varrho^2\eta^2 .
\]
So \(\|u(0)\|_{H^\sigma}\le\varepsilon\), where
\[
\varepsilon:=\big(\nu\,2^{\sigma+1}\big)^{1/2}(kd)^\sigma\varrho\,\eta . \tag{4.3}
\]

*The norm at the time \(T\).* By Proposition 7, Minkowski's inequality and (4.2)
\[
\Big(\sum_jM_j^{2\sigma}|U_{dM_j}(T)|^2\Big)^{1/2}\ge\varrho\Big(\sum_jM_j^{2\sigma}|z_j|^2\Big)^{1/2}-C'\varrho^3\ge\varrho(1+N)^{\sigma/2}\eta-C'\varrho^3\ge2^{-1/2}(1+N)^{\sigma/2}\varrho\,\eta
\]
for \(0<\varrho\le\varrho_1\), where \(C'\) and \(\varrho_1\in(0,\varrho_0]\) do not depend on \(k\) and \(\varrho\). In the case \(\nu=2\) the same holds for the modes \(-dM_j\). So by the choice of \(N\)
\[
\|u(T)\|_{H^\sigma}^2\ge\nu(kd)^{2\sigma}\,\tfrac12(1+N)^\sigma\varrho^2\eta^2=2^{-\sigma-2}(1+N)^\sigma\varepsilon^2\ge A^2\varepsilon^2 . \tag{4.4}
\]

*Proof of (ii).* Let \(k=1\). For given small \(\varepsilon\) define \(\varrho\) by (4.3). Then \(\varrho\le\varrho_1\), \(\|u(0)\|_{H^\sigma}\le\varepsilon\), \(\|u(T)\|_{H^\sigma}\ge A\varepsilon\) and \(T=\tau_*\varrho^{-4}=C\varepsilon^{-4}\).

*Proof of (i).* Let \(A=K/\delta\) and \(\varepsilon=\delta\). For \(k\ge1\) define \(\varrho\) by (4.3). Then \(\varrho\to0\) as \(k\to\infty\). We choose \(k\) with \(\varrho\le\varrho_1\). Then \(\|u(0)\|_{H^\sigma}\le\delta\) and \(\|u(T)\|_{H^\sigma}\ge A\delta=K\).

In both cases \(\sum_n|u_n(t)|=\|U(t)\|_1\le C\varrho\) on \([0,T]\), which is as small as we like. An odd \(2\pi\)-periodic function vanishes at \(0\) and \(\pi\), and for an even one \(u_x\) vanishes there. This proves Theorem 1. \(\square\)

## 5. What is known, what is new, what stays open

**Known.**

- For the cubic equation (\(\varphi(y)=\pm y\)) all \(H^\sigma\) norms with integer \(\sigma\ge1\) are bounded in time, by the conservation laws. So a condition like \(\varphi''(0)\ne0\) is necessary.
- *Upper bounds* for the quintic equation on the circle: \(\|u(t)\|_{H^\sigma}\lesssim(1+|t|)^{\frac{\sigma-1}2+}\) for \(\sigma>1\). This is due to Bourgain (Ergodic Theory Dynam. Systems 24 (2004), 1331–1357, appendix; quoted from the next paper, (1.5)); J. Colliander, S. Kwon, T. Oh (J. Anal. Math., 2012, arXiv:1010.2501, Theorem 1.2) and D. Berti, F. Planchon, N. Tzvetkov, N. Visciglia (J. Differential Equations 430 (2025), 113202, arXiv:2407.17993, Theorem 1.2) give other proofs and other powers. These papers contain no lower bound.
- *Growth by any factor in dimension two:* Colliander, Keel, Staffilani, Takaoka, Tao (Invent. Math. 181 (2010)) for the cubic equation; E. Haus, M. Procesi (Anal. PDE 8 (2015), 883–922, arXiv:1405.1538, Theorem 1.1) for the quintic equation, all \(\sigma>1\). Haus and Procesi write about dimension one: "if one were able to prove diffusion in a toy model built with resonant sets of the form \(\mathfrak S^{(2)}\), \(\mathfrak S^{(3)}\) (or other resonant sets that exist already in one dimension), then one could hope to prove the same type of result for some one-dimensional (non-cubic) NLS."
- *Quintic equation on the circle:* exchange of energy between four modes, which changes the \(H^\sigma\) norm by a bounded factor: B. Grébert, L. Thomann (2012); E. Haus, L. Thomann (2013); E. Haus, M. Procesi (2017). J. Bernier, E. Faou and B. Grébert (Rational normal forms, arXiv:1812.11414, introduction) describe the result for the circle with the words "but without arbitrary growth of the high Sobolev norms".
- *Growth by any factor for other equations on the circle:* F. Giuliani (Discrete Contin. Dyn. Syst., 2021, arXiv:2009.04228; equations with potentials and a nonlinearity \(\cos(Nx)|u|^2u\)); A. Maspero, F. Murgante (Arch. Ration. Mech. Anal., published online 12 December 2025, arXiv:2408.01097; the equation \(\partial_tu=-i|D|^\alpha u+|u|^2u_x\), \(0<\alpha<1\); their proof also uses a positive commutator). In their introduction Maspero and Murgante write that the mechanism of Colliander et al. "works for semilinear NLS on \(\mathbb T^d\), \(d\ge2\), and some related models". X. Chen (arXiv:2609.24930, unrefereed) claims unbounded solutions of the cubic half-wave equation on the circle.

**New, as far as I know:** Theorem 1. Nine searches on 22 December 2026 (growth of Sobolev norms, quintic, circle, one dimension, energy cascade, papers after Haus–Procesi) gave no result of this kind for a translation invariant semilinear Schrödinger equation on the circle. The ingredients are not new: resonances of degree six on the circle, closed resonant sets chosen generically (Colliander et al., Haus–Procesi), approximation by the resonant system, positive commutators. New is the combination: a small amplitude moves on a fixed background of low modes, so that the transport is a linear hopping problem, and the exact conservation laws (2.5) control the background.

**Open.**

- \(1<\sigma\le3\). The condition \(\sigma>3\) comes from \(\eta\le c/J\): the change of the actions of the low modes by \(\eta^2\) detunes the resonances, because the twist is of size \(p_1\approx3J\). I do not claim that 3 is a natural limit.
- Unbounded orbits, \(\limsup_t\|u(t)\|_{H^\sigma}=\infty\). Theorem 1 gives growth by any finite factor only.
- \(\varphi'(0)\ne0\) (cubic term present): then the cubic term detunes the resonances and this proof does not work.
- Nonlinearities with \(\varphi'(0)=\varphi''(0)=0\): the same chain works in principle, but the resonant system has more terms.

**What this does not say.** It concerns special data, not generic ones. It says nothing about the behaviour after the time \(T\). The time \(T\) in (i) depends on \(\delta,K\) in a way that is not made explicit here (the denominator \(d\) is not controlled).

## 6. Sources

The proof uses no result from the literature. Read at the cited place, for credit only: Haus–Procesi arXiv:1405.1538 (introduction, Theorem 1.1, section 1.3 with the remark quoted above); Bernier–Faou–Grébert arXiv:1812.11414 (introduction); Giuliani arXiv:2009.04228 (introduction, section 2); Maspero–Murgante arXiv:2408.01097 (introduction, Theorem 1.1); Berti–Planchon–Tzvetkov–Visciglia arXiv:2407.17993 (introduction, Theorems 1.1, 1.2); Colliander–Kwon–Oh arXiv:1010.2501 (introduction); Grébert–Thomann arXiv:1111.6827 (introduction); Haus–Thomann arXiv:1210.7291 (introduction). All of these are refereed. Unrefereed: Chen arXiv:2609.24930 (abstract, introduction). Not read: Colliander–Keel–Staffilani–Takaoka–Tao (quoted from Haus–Procesi) and Bourgain 2004 (quoted from Colliander–Kwon–Oh).

## 7. Sanity checks (not used in the proof)

- `scripts/growth_closure.py` (exact integers): (C1) and (C2) at random rational points, for \(\Lambda_*=\Lambda\) and for \(\Lambda_*=\Lambda\cup(-\Lambda)\), \(J=1,2,3,4\): 212 points, no exception. (With parameters \(g_r\) from a small set of fractions a few exceptional points occur, as they must: for example \(g_1=-3g_2\) in the symmetric case, or \(g_1=g_2\).)
- `scripts/growth_formula.py` (floating point): formula (2.3) against a brute force evaluation of the definition (2.1) for \(J=1,2\), general, even and odd sequences: relative difference at most \(10^{-14}\), and nothing outside \(\Lambda_*\).
- `scripts/growth_ode.py` (floating point): the resonant system in the situation of Proposition 6, \(J=5,\dots,80\), \(\nu=1,2\). The quotient \(\mathcal X(t)/(32\eta^2t^2)\) stays above \(1.12\) on \([0,t_*]\) (proved: at least 1; for \(t\to0\) it tends to \(\frac{36}{32}\)), and \(\sum j|z_j(t_*)|^2\) is 5 to 23 times larger than the bound (2.4). For longer times, \(J=80\) and \(\eta=10^{-3/2}/J\), the mean of \(j\) reaches 66 at \(t=J/12\). For \(\eta=1/J\) the transport is much weaker, so the condition \(\eta\lesssim1/J\) is not an artefact of the proof for this choice of data.
